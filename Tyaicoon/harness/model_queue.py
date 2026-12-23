# SPDX-License-Identifier: GPL-3.0-or-later
"""Compile the missing models of a district, some in other processes, and hand them back in catalogue order."""

import os
import pickle
import sys
import threading
from collections import deque
from concurrent.futures import Future, ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from multiprocessing import get_context, parent_process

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


def _start():
    """Load the recipes in a worker as the compiler does: they import one another, so the order matters."""
    from .architecture import recipe_table

    # A worker waits for jobs on a pipe that its siblings hold open too, so it would outlive a build that was killed.
    threading.Thread(target=_follow, args=(parent_process(),), daemon=True).start()
    recipe_table()


def _follow(parent):
    parent.join()
    os._exit(1)


def _compile(recipe, frame, may_be_empty, key, path, started):
    """Compile and publish one model. The caller reads the same bytes that a later build finds."""
    data = pack(key, compile_model(recipe, frame, may_be_empty=may_be_empty))
    # A worker loads the engine later than its parent made the key.
    if path and not ENGINE.moved(started):
        write_bytes(path, data)
    return data


def _portable(recipe):
    try:
        pickle.dumps(recipe)
    except (AttributeError, TypeError, pickle.PicklingError):
        return False  # made at run time
    return True


class ModelQueue:
    """`add` may return before the model is ready. `apply(key, parts, ground_cover)` runs in the order of the calls;
    `key` stands for the parts in the keys of what is made from them (None without a cache)."""

    def __init__(self, cache=None, workers=None):
        self.cache = cache
        self.workers = default_workers() if workers is None else max(1, workers)
        self.pending = deque()
        self.pool = None
        self.hits = self.misses = 0
        self._steps = None  # code key of what `settled` runs

    def add(self, recipe, spec, feature, frame, apply, *, may_be_empty=False):
        key = path = None
        if self.cache:
            key = self.cache.model_key(recipe, spec, feature, frame, "landmark_compile")
            path = self.cache.model_path(key)
            if (value := self.cache.model(key)) is not None:
                self.hits += 1
                self._wait(value, None, key, apply)
                return
        job = recipe, frame, may_be_empty, key, path, STARTED
        self.misses += 1
        if self.pool is None and self.workers > 1 and self.misses > START_AFTER:
            # A fresh interpreter for each: forking a process that holds a whole district is neither safe nor small.
            self.pool = ProcessPoolExecutor(self.workers, mp_context=get_context("spawn"), initializer=_start)
        if self.pool and self.workers > 1 and _portable(recipe):
            try:
                self._wait(self.pool.submit(_compile, *job), job, key, apply)
                return
            except BrokenProcessPool:
                self._alone()
        self._wait(_compile(*job), job, key, apply)

    def _wait(self, value, job, key, apply):
        self.pending.append((value, job, key, apply))
        while self.pending and self._ready(self.pending[0][0]):
            self._finish()
        while len(self.pending) > AHEAD * self.workers:
            self._finish()

    @staticmethod
    def _ready(value):
        return not isinstance(value, Future) or value.done()

    def _finish(self):
        value, job, key, apply = self.pending.popleft()
        if isinstance(value, Future):
            try:
                value = value.result()
            except BrokenProcessPool:  # a worker was stopped, by the system when memory is short
                self._alone()
                value = _compile(*job)
        if isinstance(value, bytes):
            value = unpack(value, key)
        apply(key, *value)

    def settled(self, inputs, compute):
        """(value, key) of a step between finished models: what an earlier build made of the same inputs, else `compute()`."""
        if self._steps is None:
            self._steps = self.cache.engine.code_key(["model_overlaps"], pure=True)
        key = fingerprint([self._steps, inputs])
        if (value := self.cache.model(key)) is None:
            data = pack(key, [compute()])
            if not self.cache.engine.moved():
                write_bytes(self.cache.model_path(key), data)
            value = unpack(data, key)
        return value[0], key

    def _alone(self):
        if self.workers > 1:
            print("A model worker stopped. This process compiles the other models alone.", file=sys.stderr)
        self.workers = 1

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
            if self.pool:
                self.pool.shutdown(cancel_futures=True)
