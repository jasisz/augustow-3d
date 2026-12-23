# SPDX-License-Identifier: GPL-3.0-or-later
"""Compile the missing models of a district, some in other processes, and hand them back in catalogue order.

A worker only gets recipes that its fresh interpreter finds by name and that depend on their code and arguments alone. If
anything goes wrong with a worker, this process compiles all that is missing itself: that costs time, and an error of a recipe
is raised here, in its turn, as in a build without workers.

Each worker has a pipe of its own. The pools of the standard library share one among their workers, and wait for ever if one
of them is killed while it sends a result.
"""

import contextlib
import os
import pickle
import signal
import sys
import types
from collections import deque
from multiprocessing import get_context
from multiprocessing.connection import wait

from .build_cache import ENGINE, STARTED, fingerprint, pack, unpack
from .context import write_bytes
from .landmark_compile import compile_model

START_AFTER = 32  # models compiled in this process first: a small district or one edited house needs no others
AHEAD = 64  # models per worker that may wait for an earlier one


def default_workers():
    """Models compiled at once. CITY_MODEL_WORKERS overrides it; 1 keeps the whole build in one process."""
    if value := os.environ.get("CITY_MODEL_WORKERS"):
        return max(1, int(value))
    return max(1, min(4, (os.cpu_count() or 1) // 2))


def _compile(recipe, frame, may_be_empty, key, path):
    """Compile and publish one model. The caller reads the same bytes that a later build finds."""
    data = pack(key, compile_model(recipe, frame, may_be_empty=may_be_empty))
    if path and not ENGINE.moved(function=recipe):
        write_bytes(path, data)
    return data


def _worker(pipe, started):
    signal.signal(signal.SIGINT, signal.SIG_IGN)  # Ctrl-C reaches the whole group, and the build then stops us
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))  # removes a file that is half written
    with contextlib.suppress(EOFError, OSError):  # the build is gone
        # Load the recipes as the compiler does: they import one another, so the order matters.
        from .architecture import recipe_table

        recipe_table()
        pipe.send(None)
        while True:
            pipe.send(_work(pipe.recv_bytes(), started))


def _work(job, started):
    """(the packed model, None), or (None, what went wrong)."""
    try:
        recipe, frame, may_be_empty, key, path = pickle.loads(job)
        data = pack(key, compile_model(recipe, frame, may_be_empty=may_be_empty))
        # Asked last: all that was loaded until now, late imports too, is then what the build started with.
        if ENGINE.moved(started):
            return None, "a file of the engine changed"
        if path:
            write_bytes(path, data)
        return data, None
    except Exception as error:  # its class may not survive the way back
        return None, f"{type(error).__name__}: {error}"


def _portable(recipe):
    return isinstance(recipe, types.FunctionType) and ENGINE.owns(recipe)


class _Job:
    """One model of the queue: what `_compile` needs, then its bytes, or its value from the cache."""

    def __init__(self, args, key, apply, value=None):
        self.args, self.key, self.apply, self.value = args, key, apply, value


class ModelQueue:
    """`add` may return before the model is ready. `apply(key, parts, ground_cover)` runs in the order of the calls;
    `key` stands for the parts in the keys of what is made from them (None if they are not cached)."""

    def __init__(self, cache=None, workers=None):
        self.cache = cache
        self.workers = default_workers() if workers is None else max(1, workers)
        self.pending = deque()  # jobs in catalogue order
        self.waiting = deque()  # those no worker has yet
        self.busy = {}  # pipe: the job of its worker, None while it starts
        self.idle = []
        self.processes = []
        self.hits = self.misses = 0
        self._steps = None  # code key of what `settled` runs

    def add(self, recipe, spec, feature, frame, apply, *, may_be_empty=False):
        key = path = None
        if self.cache and (key := self.cache.model_key(recipe, spec, feature, frame, "landmark_compile")):
            path = self.cache.model_path(key)
            if (value := self.cache.model(key)) is not None:
                self.hits += 1
                self._wait(_Job(None, key, apply, value))
                return
        job = _Job((recipe, frame, may_be_empty, key, path), key, apply)
        self.misses += 1
        if self.workers > 1 and self.misses > START_AFTER and _portable(recipe):
            self.waiting.append(job)
            self._exchange(0)
        else:
            job.value = _compile(*job.args)
        self._wait(job)

    def _wait(self, job):
        self.pending.append(job)
        while self.pending and self.pending[0].value is not None:
            self._finish()
        while len(self.pending) > AHEAD * self.workers:
            self._finish()

    def _finish(self):
        job = self.pending[0]
        while job.value is None and self.workers > 1:
            self._exchange()
        if job.value is None:
            job.value = _compile(*job.args)
        self.pending.popleft()
        job.apply(job.key, *(unpack(job.value, job.key) if isinstance(job.value, bytes) else job.value))

    def _exchange(self, timeout=None):
        """Take back what is ready within this time, and give every idle worker the next model."""
        try:
            if self.waiting and not self.idle and len(self.processes) < self.workers:
                self._start()
            for pipe in wait(self.busy, timeout):
                answer, job = pipe.recv(), self.busy.pop(pipe)
                self.idle.append(pipe)
                if job:
                    data, fault = answer
                    if fault:
                        raise RuntimeError(fault)
                    job.value = data
            while self.waiting and self.idle:
                job, pipe = self.waiting.popleft(), self.idle.pop()
                self.busy[pipe] = job
                pipe.send_bytes(pickle.dumps(job.args))
        except Exception as error:  # an EOFError without a text: a worker has died
            print(f"Model workers stopped ({str(error) or 'one has died'}). This process compiles the other models.",
                  file=sys.stderr)
            self._stop()

    def _start(self):
        # Fresh interpreters: a fork would copy the whole district, and is not safe beside threads.
        context = get_context("spawn")
        ours, theirs = context.Pipe()
        with theirs:  # closed here, so that the pipe ends with the worker
            process = context.Process(target=_worker, args=(theirs, STARTED), daemon=True)
            process.start()
        self.processes.append(process)
        self.busy[ours] = None

    def _stop(self):
        self.workers = 1
        for process in self.processes:
            process.terminate()
        for process in self.processes:
            process.join(5)
            process.kill()
            process.join()
        self.processes.clear()
        for pipe in (*self.busy, *self.idle):
            pipe.close()
        self.busy.clear()
        self.idle.clear()
        self.waiting.clear()

    def settled(self, inputs, compute):
        """(value, key) of a step between finished models: what an earlier build made of the same inputs, else `compute()`."""
        if self._steps is None:
            self._steps = self.cache.code_key(["model_overlaps"]) or ""
        if not self._steps or None in inputs[:2]:  # one of the two models is not cached
            return compute(), None
        key = fingerprint([self._steps, inputs])
        if (value := self.cache.model(key)) is None:
            data = pack(key, [compute()])
            if not self.cache.engine.moved():
                write_bytes(self.cache.model_path(key), data)
            value = unpack(data, key)
        return value[0], key

    def drain(self):
        """Apply every model so far. Needed before reading what applying a model can change."""
        while self.pending:
            self._finish()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        try:
            if exc_type is None:
                self.drain()
        finally:
            self._stop()
