# SPDX-License-Identifier: GPL-3.0-or-later
"""Local district build receipts. Published JSON files are their own content store.

    <stage cache>/.build/<area>/models/<two digits>/<key>    compiled models, shared by every checkout of the area
                               /outputs/<folder>/            one output folder: tile and fact receipts, models used

A receipt is keyed by the content of everything that can decide it. The code part of a key covers the modules the
code can import, at any depth and inside functions too, every data table of the harness and the versions of the
runtime, so an edit elsewhere in the engine keeps the receipt and an edit within reach drops it. A missing, damaged
or foreign receipt is a miss, which only costs time.
"""

import ast
import contextlib
import hashlib
import inspect
import json
import os
import platform
import re
import sys
import time
import types
import zlib
from collections import defaultdict, deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from stat import S_ISREG

import numpy
import shapely

from .context import ROOT, digest, write_bytes

HARNESS = ROOT / "harness"
STARTED = time.time_ns()
KEEP_RUNS = 2
GRACE_SECONDS = 24 * 3600
DEFAULT_CAP_BYTES = 2 * 1024**3


def write_scene(path, scene):
    """Encode once, hashing the shared tile inputs as we write the canonical v1 scene."""
    encoder = json.JSONEncoder(ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":"))
    raw = bytearray(b"{")
    shared = {}
    for index, name in enumerate(sorted(scene)):
        if index:
            raw.extend(b",")
        raw.extend(encoder.encode(name).encode() + b":")
        data = encoder.encode(scene[name]).encode()
        raw.extend(data)
        # Models and terrain samples are keyed separately for each leaf. No tile reads the search index.
        if name not in ("architecture", "terrain", "search"):
            shared[name] = hashlib.sha256(data).hexdigest()
    raw.extend(b"}\n")
    write_bytes(path, raw)
    return hashlib.sha256(raw).hexdigest(), shared


def fingerprint(value):
    # Preserve insertion order: a recipe can iterate over a parameter mapping.
    raw = json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def runtime():
    """The versions that decide geometry, rounding and compressed sizes."""
    return [
        sys.version,
        platform.platform(),
        numpy.__version__,
        shapely.__version__,
        shapely.geos_version,
        zlib.ZLIB_RUNTIME_VERSION,
    ]


def source_key(folder=HARNESS):
    """The whole engine: every module and data table, and the runtime."""
    # Only the top level: every module and table lives there today. Walk subfolders here if data moves into them.
    files = [(p.name, digest(p)) for p in sorted(folder.iterdir()) if p.suffix in {".py", ".json"}]
    return fingerprint([files, runtime()])


# ---------------------------------------------------------------- the code a result depends on


def harness_imports(tree, module_level=False):
    """Harness modules named by the imports of a syntax tree, including those inside functions."""
    names = set()
    for node in tree.body if module_level else ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            if node.level == 1 and node.module:
                names.add(node.module.split(".")[0])
            elif node.level == 1:
                names.update(alias.name for alias in node.names)
            elif node.level == 0 and node.module and node.module.split(".")[0] == "harness":
                parts = node.module.split(".")
                names.add(parts[1]) if len(parts) > 1 else names.update(a.name for a in node.names)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                parts = alias.name.split(".")
                if parts[0] == "harness" and len(parts) > 1:
                    names.add(parts[1])
    return names


# Names through which code can reach a module or a file that its import statements do not show.
IMPORTERS = {"__import__", "import_module", "exec", "eval", "run_path", "run_module"}
READERS = {"open", "fromfile", "genfromtxt", "loadtxt", "memmap"}
FILE_MODULES = {"glob", "gzip", "importlib", "io", "os", "pathlib", "pickle", "shutil", "socket", "sqlite3",
                "subprocess", "tempfile", "urllib", "zipfile"}


def _escapes(tree):
    """Whether a module can load code (`imports`) or read a file, the environment or the network (`reads`) unseen."""
    imports = reads = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            name = getattr(node.func, "id", getattr(node.func, "attr", None))
            fixed = node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)
            if name in IMPORTERS and not (name == "__import__" and fixed and node.args[0].value != "harness"):
                imports = True
        if isinstance(node, ast.Name) and node.id in READERS | IMPORTERS:
            reads = True
        elif isinstance(node, ast.Attribute) and node.attr in READERS - {"open"}:
            reads = True
        elif isinstance(node, ast.Import):
            reads |= any(alias.name.split(".")[0] in FILE_MODULES for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            reads |= node.level > 1 or (node.level == 0 and node.module.split(".")[0] in FILE_MODULES)
    return imports, reads


class Engine:
    """The harness as it is on disk, read once per process. Tests point it at a folder of their own."""

    def __init__(self, folder=HARNESS):
        self.folder = Path(folder)
        self.since = STARTED if self.folder == HARNESS else time.time_ns()
        self._modules = {}
        self._whole = self._tables = None

    def module(self, name):
        """(digest, imported harness modules, can import unseen, can read unseen), or None for no such module."""
        if name not in self._modules:
            path = self.folder / f"{name}.py"
            record = None
            if path.is_file():
                try:
                    source = path.read_bytes()
                    tree = ast.parse(source)
                    record = (hashlib.sha256(source).hexdigest(), harness_imports(tree), *_escapes(tree))
                except (OSError, SyntaxError, ValueError):
                    if not self.moved():
                        raise
                    record = "half written", set(), True, True  # nothing is looked up or stored any more
            self._modules[name] = record
        return self._modules[name]

    def closure(self, names):
        """These modules and all they can import, at any depth, lazily or not."""
        seen, queue = set(), ["__init__", *names]
        while queue:
            name = queue.pop()
            if name not in seen and self.module(name):
                seen.add(name)
                queue.extend(self.module(name)[1] - seen)
        return sorted(seen)

    def whole(self):
        if self._whole is None:
            self._whole = source_key(self.folder)
        return self._whole

    def code_key(self, names, pure=False):
        """Key of the code reachable from these modules, the data tables of the harness and the runtime.

        `pure` code must only depend on its arguments. If a module within reach could read something else, or any
        could import by a computed name, the key covers the whole engine instead.
        """
        if missing := [name for name in names if not self.module(name)]:
            raise ValueError(f"No such harness module: {missing}")
        modules = self.closure(names)
        records = [self.module(name) for name in modules]
        if any(imports or (pure and reads) for _, _, imports, reads in records):
            return self.whole()
        if self._tables is None:
            self._tables = [(p.name, digest(p)) for p in sorted(self.folder.glob("*.json"))]
        return fingerprint([[(n, r[0]) for n, r in zip(modules, records)], self._tables, runtime()])

    def function_key(self, function, *helpers):
        """Key of a function that depends on its arguments only, called through modules of the harness (`helpers`)."""
        name = function.__qualname__
        if self.owns(function):
            return fingerprint([name, self.code_key([function_file(function).stem, *helpers], pure=True)])
        # From outside the harness, or made at run time: its values cannot be read off the source.
        folder = function_file(function).parent
        around = [(p.name, digest(p)) for p in sorted(folder.iterdir()) if p.suffix in {".py", ".json"}]
        return fingerprint([name, around, self.whole()])

    def owns(self, function):
        """Whether this is a function of the harness that its module and name are enough to find."""
        found = getattr(sys.modules.get(function.__module__), function.__qualname__, None)
        return function_file(function).parent == self.folder and found is function and function.__closure__ is None

    def moved(self, since=None, function=None):
        """Whether a file of the engine, or one beside this `function`, was edited after this process loaded it: its
        results fit no key, and a key made from the files names other code than the process runs."""
        since = since or self.since
        folders = {self.folder} | ({function_file(function).parent} if function else set())
        return any(_changed(folder, since) for folder in folders)


def function_file(function):
    return Path(function.__code__.co_filename).absolute()


def _changed(folder, since):
    if not folder.is_dir():
        return False
    with os.scandir(folder) as entries:
        for entry in entries:
            if entry.name.endswith((".py", ".json")):
                try:
                    stat = entry.stat()
                except FileNotFoundError:  # being replaced
                    return True
                if max(stat.st_mtime_ns, stat.st_ctime_ns) > since:  # a copy can keep the modification time
                    return True
    return False


ENGINE = Engine()


def save(path, key, value):
    data = json.dumps([key, value], ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()
    write_bytes(path, hashlib.sha256(data).digest() + data)


def load(path, key):
    try:
        raw = path.read_bytes()
    except FileNotFoundError:
        return None
    data = raw[32:]
    if hashlib.sha256(data).digest() != raw[:32]:
        return None
    recorded, value = json.loads(data)
    return value if recorded == key else None


def matches(path, checksum):
    return not path.is_symlink() and path.is_file() and digest(path) == checksum


# ---------------------------------------------------------------- models


def pack(key, value):
    """A receipt as bytes. Geometry is mostly digits, so even the fastest compression keeps a quarter of it."""
    text = json.dumps([key, value], ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    data = zlib.compress(text.encode(), 1)
    return hashlib.sha256(data).digest() + data


def unpack(raw, key):
    data = raw[32:]
    if hashlib.sha256(data).digest() != raw[:32]:
        return None
    recorded, value = json.loads(zlib.decompress(data))
    return value if recorded == key else None


class BuildCache:
    """The receipts of one area for one output folder."""

    def __init__(self, root, area, output, engine=None):
        self.root = Path(root)
        self.area = self.root / area
        self.models = self.area / "models"
        self.output = Path(output).absolute()
        self.receipts = self.area / "outputs" / hashlib.sha256(str(self.output).encode()).hexdigest()[:24]
        self.engine = engine or ENGINE
        self.used = {}  # model keys in the order this build asked for them
        self._recipes = {}

    def model_key(self, function, spec, feature, frame, *helpers):
        """None if the model is not to be cached. A callable object also has a state and a class, which may come from
        anywhere. And once a file was edited, a key would name other code than this process runs."""
        if not isinstance(function, types.FunctionType):
            return None
        if function not in self._recipes:
            self._recipes[function] = self._current(lambda: self.engine.function_key(function, *helpers), function)
        code = self._recipes[function]
        return code and fingerprint([code, spec, feature, frame])

    def code_key(self, names):
        """Key of these modules as this process runs them, or None."""
        return self._current(lambda: self.engine.code_key(names, pure=True))

    def _current(self, make, function=None):
        try:
            key = make()
        except (OSError, SyntaxError, ValueError):  # perhaps a file that is being replaced
            if not self.engine.moved(function=function):
                raise
            return None
        # Asked after the files were read, so a key that is kept always names the code that runs.
        return None if self.engine.moved(function=function) else key

    def model_path(self, key):
        return self.models / key[:2] / key

    def model(self, key):
        """A compiled model, or None. Asking for it marks it as used."""
        self.used[key] = True
        path = self.model_path(key)
        try:
            value = unpack(path.read_bytes(), key)
            os.utime(path)
        except FileNotFoundError:
            return None
        return value

    def record_run(self):
        """Remember and return what this output uses. A build that restored its models as a stage keeps the last list."""
        path = self.receipts / "run.json"
        old = _run(path)
        runs = old["models"] if old else []
        if self.used:
            runs = [sorted(self.used), *runs][:KEEP_RUNS]
        write_bytes(path, json.dumps(dict(output=str(self.output), models=runs)).encode())
        return runs[0] if runs else []


def _run(path):
    try:
        run = json.loads(path.read_bytes())
        if isinstance(run["output"], str) and all(isinstance(keys, list) for keys in run["models"]):
            return run
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return None


# The paths this module writes below the folder of the receipts, and those of its earlier versions. Anything else there is
# not ours to delete.
_KEY = "[0-9a-f]{64}"
RECEIPT = re.compile(
    rf"[^/]+/(models/[0-9a-f]{{2}}/{_KEY}|outputs/[0-9a-f]{{24}}/(run\.json|tiles|facts)|homes/[0-9a-f]{{32}}"
    rf"|{_KEY}/(tiles|facts|(models|settled)/{_KEY}))")


def _files(folder, root):
    """(path, size, modification time) of every receipt below a folder that another build may be changing."""
    for parent, _, names in os.walk(folder):
        # A linked folder may lead anywhere, so its files are left alone.
        if Path(parent).resolve() != Path(parent):
            continue
        for name in names:
            path = Path(parent, name)
            if not RECEIPT.fullmatch(path.relative_to(root).as_posix()):
                continue
            try:
                stat = path.lstat()
            except FileNotFoundError:
                continue
            if S_ISREG(stat.st_mode):
                yield path, stat.st_size, stat.st_mtime


def _drop_empty(folder):
    for parent, _, _ in os.walk(folder, topdown=False):
        with contextlib.suppress(OSError):  # something is left in it
            os.rmdir(parent)


def cap_bytes():
    return int(os.environ.get("CITY_BUILD_CACHE_BYTES", DEFAULT_CAP_BYTES))


def prune(root, keep=(), cap=None, grace=GRACE_SECONDS, dry_run=False):
    """Drop receipts no output uses any more, then the oldest models while the rest exceeds the cap.

    Kept: the models of the last builds of every output folder that still exists, whatever was used within `grace`
    (another build may be running), and always the models named in `keep`. Safe beside other builds: they publish
    whole files, and a receipt that disappears is a miss.
    """
    root = Path(root).resolve()
    cap = cap_bytes() if cap is None else cap
    old = time.time() - grace
    keep = set(keep)
    removed = freed = 0
    left = []  # models that may still go: (time, size, path)
    total = 0

    def drop(path, size):
        nonlocal removed, freed
        if not dry_run:
            path.unlink(missing_ok=True)
        removed += 1
        freed += size

    for area in sorted(p for p in root.iterdir() if p.is_dir()) if root.is_dir() else ():
        used = set()
        for folder in sorted(p for p in area.iterdir() if p.is_dir() and p.name != "models"):
            if folder.name == "outputs":
                groups = sorted(p for p in folder.iterdir() if p.is_dir())
            else:
                groups = [folder]  # the receipts of one whole engine version, as earlier versions kept them
            for group in groups:
                files = list(_files(group, root))
                run = _run(group / "run.json")
                live = run and Path(run["output"]).is_dir()
                if live or any(changed > old for _, _, changed in files):
                    used.update(*(run["models"] if run else ()))
                    total += sum(size for _, size, _ in files)
                    continue
                for path, size, _ in files:
                    drop(path, size)
                if not dry_run:
                    _drop_empty(group)
        for path, size, changed in _files(area / "models", root):
            if path.name not in used and path.name not in keep and changed < old:
                drop(path, size)
                continue
            total += size
            if path.name not in keep:
                left.append((changed, size, path))
    for _, size, path in sorted(left):
        if total <= cap:
            break
        drop(path, size)
        total -= size
    return dict(removed=removed, bytes=freed, total=total)


# ---------------------------------------------------------------- tiles


FILE_FIELDS = ("file", "bytes", "gzip_bytes", "memory_bytes", "props", "props_bytes", "props_gzip_bytes")


class TileWriter:
    """Single-scene tile receipts and bounded, ordered publication of independent misses.

    A tile has two keys. The first is known before the export looks at its neighbours: its own records and every shared
    section of the scene. If a section changed anywhere, the export makes the two records of the tile, and the second key
    covers just these: they are all the files are written from.
    """

    def __init__(self, directory, root, shared):
        self.directory = directory
        self.root = root
        self.previous = {}
        self.written = {}  # the previous records by their second key
        self.checked = set()
        self.covered = defaultdict(set)
        self.keys = {}
        self.models = {}
        self.current = {}
        self.hits = self.misses = 0
        self.workers = min(8, os.cpu_count() or 1)
        self.pending = deque()
        self.pool = None
        self.shared = fingerprint(shared)
        self.ground = self.binary = None

    def start(self, origin, size, ground=None, trim=False, binary=None, features=None):
        """`ground`: tile_memory.Ground. `features`: {section: [(scene, feature)]}, what the tiles are made from."""
        self.ground, self.binary = ground, binary
        self.features, self.sources = features or {}, {}
        if self.root:
            # Verified tiles are not verified again, so the checks count as code too.
            code = ENGINE.code_key(["build_cache", "scene_tiles", "validation"])
            window = ground and [ground.x0, ground.z0, ground.width, ground.depth, ground.scale]
            self.key = fingerprint([code, origin, size, trim, binary, window])
            self.previous = load(self.root / "tiles", self.key) or {}
            if ENGINE.moved():  # the key may then name other code than this process runs
                self.previous = {}
            self.written = {record[3]: record for record in self.previous.values()}

    def reuse(self, cell, tile, terrain):
        if not self.root:
            return None
        self.models[cell] = fingerprint([tile["architecture"], tile["props"]["architecture"]])
        # For a single scene the models only affect their owner cell. Include
        # the sampled window (with datum) after expanding it to the model bounds.
        key = fingerprint(
            [self.shared, cell, self.models[cell], tile["bounds"], terrain]
            + ([tile["lights"]] if tile.get("lights") else [])
            + ([tile["objects"]] if tile.get("objects") else [])
            # Which vertices of a trimmed parcel a tile keeps depends on the other tiles too.
            + ([kept] if (kept := [f["kept"] for f in tile["render"].get("land_cover", ()) if "kept" in f]) else [])
        )
        self.keys[cell] = key
        record = self.previous.get(key)
        if not record or not self._intact(record[0], *record[1:3]):
            return None
        for section, features in tile["render"].items():
            self.covered[section].update(f["id"] for f in features)
        self._keep(cell, record, tile["architecture"], tile["unrendered"], tile.get("lights"), tile.get("objects"))
        return record[0]

    def _intact(self, row, render_hash, props_hash):
        return matches(self.directory / row["file"], render_hash) and matches(self.directory / row["props"], props_hash)

    def _keep(self, cell, record, architecture, unrendered, lights, objects):
        # A receipt is published only after a successful round trip. Both files
        # still match it, so their records need no second decode or merge.
        self.checked.add((record[0]["file"], record[0]["props"]))
        for section, features in unrendered.items():
            self.covered[section].update(features)
        self.covered["architecture"].update(m["target"] for m in architecture)
        self.covered["airfield_lights"].update(row[0] for row in lights or ())
        self.covered["airfield_objects"].update(row[0] for row in objects or ())
        self.hits += 1
        self.current[self.keys[cell]] = record

    def _content(self, cell, render, props):
        """Key of what a tile's files are written from, and of the source features they are checked against."""
        from .scene_tiles import FEATURE_SECTIONS, MERGED_SECTIONS

        def others(record):
            return {k: v for k, v in record.items() if k != "architecture"}

        sources = [
            [self._source(section, feature["id"]) for feature in render.get(section) or ()]
            for section in FEATURE_SECTIONS if section not in MERGED_SECTIONS
        ]
        return fingerprint([self.models[cell], others(render), others(props), sources])

    def _source(self, section, identifier):
        if section not in self.sources:
            self.sources[section] = {feature["id"]: feature for _, feature in self.features.get(section, ())}
        value = self.sources[section].get(identifier)
        if isinstance(value, dict):
            value = self.sources[section][identifier] = fingerprint(value)
        return value

    def _written(self, cell, row, render, props, content):
        """Whether an earlier build made the files of this tile from the same two records. Completes the row if so."""
        from .scene_tiles import FEATURE_SECTIONS, MERGED_SECTIONS

        record = self.written.get(content)
        if not record or not self._intact(record[0], *record[1:3]):
            return False
        if any(render.get(section) for section in MERGED_SECTIONS):
            return False  # its members would have to be listed as covered
        row.update({name: record[0][name] for name in FILE_FIELDS if name in record[0]})
        for section in FEATURE_SECTIONS:
            self.covered[section].update(feature["id"] for feature in render.get(section) or ())
        self._keep(cell, [row, *record[1:]], render["architecture"], props.get("unrendered", {}),
                   render.get("airfield_lights"), render.get("airfield_objects"))
        return True

    def write(self, cell, row, render, props):
        from .scene_tiles import store_pair

        content = self._content(cell, render, props) if self.root else None
        if content in self.written and self._written(cell, row, render, props, content):
            return
        # Overlap compression and file I/O without copying large tiles to child processes.
        if self.pool is None and self.workers > 1 and self.misses >= 32:
            self.pool = ThreadPoolExecutor(max_workers=self.workers)
        self.misses += 1
        args = self.directory, cell, row, render, props, self.ground, self.binary
        if self.pool is None:
            self._record(cell, store_pair(*args), content)
        else:
            self.pending.append((cell, self.pool.submit(store_pair, *args), content))
            if len(self.pending) >= 3 * self.workers:
                self._drain()

    def _drain(self):
        cell, job, content = self.pending.popleft()
        self._record(cell, job.result(), content)

    def _record(self, cell, record, content):
        if self.root:
            self.current[self.keys[cell]] = [*record, content]

    def finish(self):
        while self.pending:
            self._drain()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if self.pool:
            self.pool.shutdown(cancel_futures=True)
        if self.root and exc_type is None and not ENGINE.moved():
            save(self.root / "tiles", self.key, self.current)
        if self.root and exc_type is None:
            print(f"{self.hits}/{len(self.current)} tile pairs reused")
