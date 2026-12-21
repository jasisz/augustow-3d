# SPDX-License-Identifier: GPL-3.0-or-later
"""Binary tiles: one compact file per render tile instead of JSON.

The weight of a detailed tile is numbers: mesh vertices, ground parcels, terrain samples and trees. JSON writes each as
decimal text, which is slow to download and to parse. With the area option

    "binary_tiles": true                 # or {"mesh_units_per_m": n}, whole units per metre (10000 = 0.1 mm)

the export writes render files as `tile-<column>-<row>-<hash>.ctb`: a small JSON head with everything irregular, then
streams of whole numbers for the rest. Properties files stay JSON. Readers use `loads(data)`, which takes either form;
the browser reads the same format in game/src/tile-binary.js. docs/TILE-FORMAT.md is the byte-level description.

    "CTIL"  version (1)  number of streams                 the last two as bytes, then two zero bytes
    per stream: tag (4 ASCII bytes), byte length, number of values      both unsigned 32-bit little endian
    the streams, one after the other, to the end of the file

HEAD is UTF-8 JSON (its value count is 0). Every other stream is a run of unsigned LEB128 numbers below 2^32; signed
ones are zigzag coded, and differences wrap at 32 bits. The order of the streams is fixed (STREAMS).

What is exact: a value goes into a stream only if it comes back as the same double, with two exceptions. Coordinates
of mesh parts are rounded to 1 / mesh_units_per_m metres (models are written to 0.1 mm, so the default keeps them
exactly), and ground parcels are rounded to 1e-7 degrees (11 mm north, less east), the grid of the source map. The grid
is the same for every tile, so a border shared by two tiles or two parcels stays shared. Anything that does not fit stays
in the head as it was. `quantise_render` says what a tile gives back for a source record.

Terrain: a tile whose content reaches far beyond its square (a long road, a river) has a window over all of it. Only the
blocks of samples near the square and near the content are written; the others are absent (None here; the game repeats
the nearest sample to the west). `terrain.absent` in a decoded tile says that there are such blocks.
"""

import json
import math
import struct
from pathlib import Path

import numpy as np

from .geo import METRES_PER_DEGREE_LAT, METRES_PER_DEGREE_LON_EQUATOR
from .parcel_trim import rings_of

MAGIC = b"CTIL"
VERSION = 1
SUFFIX = ".ctb"
# 0.1 mm. Models are authored to 0.1 mm, and trims, frames and boards often stand 1 mm proud of a wall: rounding to 1 mm
# moved such faces into the wall on rotated models (speckled pilasters in a test render).
DEFAULT_MESH_UNITS = 10000
DEGREE_UNITS = 10_000_000
LIMIT = 2**31 - 1

# tag -> signed. The fixed order of the streams after the head.
STREAMS = {
    "MESH": False,  # per mesh part: vertices, face code, sample code (and fan sizes)
    "FACE": True,  # face indices that are not fans, each minus the one before
    "VREF": False,  # per vertex: 0 = a new position, n = the n-th last new position of the part
    "VERX": True,  # new positions, minus the predicted one
    "VERY": True,
    "VERZ": True,
    "SREF": False,  # the same for per-vertex samples
    "SAMP": True,  # x, y, z of new sample points, minus the one before
    "TBLK": False,  # runs of absent and present terrain blocks, starting with absent
    "TERR": True,  # terrain samples, minus the predicted one
    "GEOM": False,  # per geometry: type, counts
    "GPOS": True,  # longitude, latitude of its positions, minus the one before
    "LAND": False,  # the same two for ground parcels
    "LPOS": True,
    "TREE": False,  # per tree: template, then one stream per column
    "TNUM": True,
}
HEAD = struct.Struct("<4sBBH")
ENTRY = struct.Struct("<4sII")

TYPES = ("Point", "LineString", "Polygon", "MultiPolygon", "MultiPoint", "MultiLineString")
# Added to the type of a ground parcel with left-out vertices.
TRIMMED = 8
# Sections whose features give their geometry to GEOM/GPOS where it is exact on the 1e-7 degree grid, in stream order.
GEOMETRY_SECTIONS = (
    "buildings",
    "geography",
    "street_lighting",
    "outdoor_advertising",
    "context",
    "street_lighting_context",
)
TERRAIN_SCALES = (100, 1000)
TERRAIN_BLOCK = 16
# Absent blocks lie at least this far from the tile square and from everything the tile draws or looks at.
TERRAIN_REACH_M = 80
# Windows with fewer samples are written whole.
TERRAIN_SPARSE_FROM = 4096


def settings(option):
    """The area option as {mesh_units_per_m}, or None when tiles stay JSON."""
    if not option:
        return None
    if option is True:
        option = {}
    if not isinstance(option, dict) or set(option) - {"mesh_units_per_m"}:
        raise ValueError('binary_tiles: use true or {"mesh_units_per_m": n}')
    units = option.get("mesh_units_per_m", DEFAULT_MESH_UNITS)
    if not isinstance(units, int) or isinstance(units, bool) or not 1 <= units <= 1_000_000:
        raise ValueError("binary_tiles.mesh_units_per_m must be a whole number from 1 to 1000000")
    return dict(mesh_units_per_m=units)


# ---------------------------------------------------------------------------------------------- number streams


def zigzag(values):
    """Signed 32-bit values (differences wrap at 32 bits) as unsigned ones, small magnitudes first."""
    v = np.asarray(values, dtype=np.int64).astype(np.uint32).astype(np.int32).astype(np.int64)
    return (v << 1) ^ (v >> 63)


def unzigzag(values):
    v = np.asarray(values, dtype=np.int64)
    return (v >> 1) ^ -(v & 1)


def wrap(values):
    """The signed 32-bit value of a running sum of wrapped differences."""
    return np.asarray(values, dtype=np.int64).astype(np.uint32).astype(np.int32).astype(np.int64)


def pack_varints(values):
    v = np.asarray(values, dtype=np.int64).ravel()
    if not len(v):
        return b""
    if v.min() < 0 or v.max() >= 2**32:
        raise ValueError("Binary tile: a value does not fit 32 bits")
    size = np.ones(len(v), dtype=np.int64)
    for shift in (7, 14, 21, 28):
        size += v >= (1 << shift)
    out = np.zeros(int(size.sum()), dtype=np.uint8)
    at = np.cumsum(size) - size
    for k in range(5):
        more = size > k
        if not more.any():
            break
        out[at[more] + k] = ((v[more] >> (7 * k)) & 127) | np.where(size[more] > k + 1, 128, 0)
    return out.tobytes()


def unpack_varints(data, count, tag):
    raw = np.frombuffer(data, dtype=np.uint8)
    last = np.flatnonzero(raw < 128)
    if len(last) != count or (len(raw) and raw[-1] >= 128):
        raise ValueError(f"Binary tile: damaged stream {tag}")
    if not count:
        return np.zeros(0, dtype=np.int64)
    first = np.concatenate([[0], last[:-1] + 1])
    size = last - first + 1
    if size.max() > 5:
        raise ValueError(f"Binary tile: damaged stream {tag}")
    out = np.zeros(count, dtype=np.int64)
    for k in range(int(size.max())):
        more = size > k
        out[more] |= (raw[first[more] + k].astype(np.int64) & 127) << (7 * k)
    if out.max() >= 2**32:
        raise ValueError(f"Binary tile: damaged stream {tag}")
    return out


class Writer:
    def __init__(self):
        self.parts = {tag: [] for tag in STREAMS}

    def add(self, tag, values):
        self.parts[tag].append(np.atleast_1d(np.asarray(values, dtype=np.int64)))

    def bytes(self, head):
        text = json.dumps(head, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":")).encode()
        streams = [(b"HEAD", text, 0)]
        for tag, signed in STREAMS.items():
            if self.parts[tag]:
                values = np.concatenate(self.parts[tag])
                if len(values):
                    data = pack_varints(zigzag(values) if signed else values)
                    streams.append((tag.encode(), data, len(values)))
        out = [HEAD.pack(MAGIC, VERSION, len(streams), 0)]
        out += [ENTRY.pack(tag, len(data), count) for tag, data, count in streams]
        out += [data for _, data, _ in streams]
        return b"".join(out)


class Cursor:
    """The decoded streams, each read from front to back."""

    def __init__(self, data):
        if len(data) < HEAD.size:
            raise ValueError("Binary tile: truncated")
        magic, version, count, zero = HEAD.unpack_from(data)
        if magic != MAGIC:
            raise ValueError("Binary tile: not a binary tile")
        if version != VERSION:
            raise ValueError(f"Binary tile: version {version} is not supported (this reader knows {VERSION})")
        offset = HEAD.size + count * ENTRY.size
        if zero or not count or offset > len(data):
            raise ValueError("Binary tile: truncated")
        self.values, self.at, self.head = {}, {}, None
        order = ["HEAD", *STREAMS]
        previous = -1
        for n in range(count):
            tag, size, values = ENTRY.unpack_from(data, HEAD.size + n * ENTRY.size)
            tag = tag.decode("ascii", "replace")
            if tag not in order or order.index(tag) <= previous or offset + size > len(data):
                raise ValueError("Binary tile: truncated or damaged directory")
            previous = order.index(tag)
            body = data[offset : offset + size]
            offset += size
            if tag == "HEAD":
                self.head = json.loads(body)
            else:
                numbers = unpack_varints(body, values, tag)
                self.values[tag] = unzigzag(numbers) if STREAMS[tag] else numbers
        if offset != len(data) or not isinstance(self.head, dict):
            raise ValueError("Binary tile: truncated or damaged directory")

    def take(self, tag, count=1):
        at = self.at.get(tag, 0)
        values = self.values.get(tag)
        if count < 0 or values is None or at + count > len(values):
            if count == 0:
                return np.zeros(0, dtype=np.int64)
            raise ValueError(f"Binary tile: stream {tag} ends early")
        self.at[tag] = at + count
        return values[at : at + count]

    def one(self, tag):
        return int(self.take(tag)[0])

    def finish(self):
        if any(self.at.get(tag, 0) != len(values) for tag, values in self.values.items()):
            raise ValueError("Binary tile: numbers left over")


# ---------------------------------------------------------------------------------------------- meshes


def _points(values, units):
    """`values` ([[x, y, z], ...]) in whole units, or None when it is not a list of finite points that fit."""
    if not isinstance(values, list) or not values:
        return None
    try:
        array = np.asarray(values, dtype=float)
    except (TypeError, ValueError):
        return None
    if array.ndim != 2 or array.shape[1] != 3 or not np.isfinite(array).all():
        return None
    q = np.rint(array * units)
    return None if np.abs(q).max() > LIMIT // 4 else q.astype(np.int64)


def _faces(faces, count):
    if not isinstance(faces, list) or not faces:
        return None
    try:
        array = np.asarray(faces)
    except (TypeError, ValueError):
        return None
    if array.dtype.kind not in "iu" or array.ndim != 2 or array.shape[1] != 3:
        return None
    return array.astype(np.int64) if array.min() >= 0 and array.max() < count else None


def fan_faces(sizes):
    """The triangles of consecutive fans: vertices b, b+1, ... b+n-1 as [b, b+1, b+2], [b, b+2, b+3], ..."""
    sizes = np.asarray(sizes, dtype=np.int64)
    triangles = sizes - 2
    fan = np.repeat(np.arange(len(sizes)), triangles)
    first = (np.cumsum(sizes) - sizes)[fan]
    step = np.arange(len(fan)) - (np.cumsum(triangles) - triangles)[fan]
    return np.stack([first, first + step + 1, first + step + 2], axis=1)


def _fans(faces, count):
    """The sizes of the fans the faces make when they use the vertices once and in order, or None."""
    starts = np.flatnonzero(np.diff(faces[:, 0], prepend=-1))
    first = faces[starts, 0]
    sizes = np.diff(first, append=count)
    if first[0] != 0 or sizes.min() < 3 or int((sizes - 2).sum()) != len(faces):
        return None
    return sizes if np.array_equal(fan_faces(sizes), faces) else None


def _references(points):
    """(reference of every point, indices of the new points): 0 for a position not seen before, else how many new
    positions back it was."""
    _, first, inverse = np.unique(points, axis=0, return_index=True, return_inverse=True)
    inverse = inverse.ravel()
    is_new = np.zeros(len(points), dtype=bool)
    is_new[first] = True
    rank = np.empty(len(first), dtype=np.int64)
    rank[np.argsort(first)] = np.arange(len(first))
    seen = np.cumsum(is_new)
    return np.where(is_new, 0, seen - rank[inverse]), np.flatnonzero(is_new)


def _fourths(sizes):
    """Indices of the fourth vertices of four-vertex fans (their parallelogram is predicted)."""
    start = np.cumsum(sizes) - sizes
    return start[sizes == 4] + 3


def _mesh(part, units):
    """(vertices, faces, samples or None) of a mesh part that fits the streams, else None."""
    if not isinstance(part, dict) or part.get("kind") != "mesh" or "mesh" in part:
        return None
    vertices = _points(part.get("vertices"), units)
    faces = None if vertices is None else _faces(part.get("faces"), len(vertices))
    if faces is None:
        return None
    samples = None
    if "samples" in part:
        samples = _points(part["samples"], units)
        if samples is None or len(samples) != len(vertices):
            return None
    return vertices, faces, samples


def _write_mesh(out, vertices, faces, samples):
    count = len(vertices)
    sizes = _fans(faces, count)
    predicted = np.zeros_like(vertices)
    predicted[1:] = vertices[:-1]
    references, new = _references(vertices)
    if sizes is None:
        code = [len(faces) << 1]
        out.add("FACE", np.diff(faces.ravel(), prepend=0))
    else:
        code = [1] if (sizes == 4).all() else [len(sizes) << 1 | 1, *sizes]
        # A new fan starts from the last new position, the fourth corner of a quad closes a parallelogram.
        starts = np.cumsum(sizes) - sizes
        before = np.cumsum(references == 0) - (references == 0)
        later = starts[1:]
        predicted[later] = vertices[new[before[later] - 1]]
        fourth = _fourths(sizes)
        predicted[fourth] = vertices[fourth - 3] + vertices[fourth - 1] - vertices[fourth - 2]
    out.add("MESH", [count, *code, 0 if samples is None else 1])
    out.add("VREF", references)
    residual = (vertices - predicted)[new]
    for axis, tag in enumerate(("VERX", "VERY", "VERZ")):
        out.add(tag, residual[:, axis])
    if samples is not None:
        references, new = _references(samples)
        out.add("SREF", references)
        out.add("SAMP", np.diff(samples[new], axis=0, prepend=0).ravel())


def _read_mesh(cursor, units):
    count = cursor.one("MESH")
    code = cursor.one("MESH")
    if not count:
        raise ValueError("Binary tile: empty mesh")
    sizes = None
    if code == 1:
        if count % 4:
            raise ValueError("Binary tile: quads need a multiple of 4 vertices")
        sizes = np.full(count // 4, 4, dtype=np.int64)
    elif code & 1:
        sizes = cursor.take("MESH", code >> 1)
        if not len(sizes) or sizes.min() < 3 or sizes.sum() != count:
            raise ValueError("Binary tile: fans do not match the vertices")
    if sizes is None:
        flat = wrap(np.cumsum(cursor.take("FACE", 3 * (code >> 1))))
        if not len(flat) or flat.min() < 0 or flat.max() >= count:
            raise ValueError("Binary tile: faces out of range")
        faces = flat.reshape(-1, 3)
    else:
        faces = fan_faces(sizes)
    samples = cursor.one("MESH")
    if samples not in (0, 1):
        raise ValueError("Binary tile: unknown sample code")
    references = cursor.take("VREF", count).tolist()
    new = references.count(0)
    residual = np.stack([cursor.take(tag, new) for tag in ("VERX", "VERY", "VERZ")], axis=1).tolist()
    start = set() if sizes is None else set((np.cumsum(sizes) - sizes).tolist())
    fourth = set() if sizes is None else set(_fourths(sizes).tolist())
    table, points = [], []
    for i, back in enumerate(references):
        if back:
            if back > len(table):
                raise ValueError("Binary tile: vertex reference out of range")
            points.append(table[-back])
            continue
        if i in fourth:
            a, b, c = points[-3:]
            p = (a[0] + c[0] - b[0], a[1] + c[1] - b[1], a[2] + c[2] - b[2])
        elif i == 0:
            p = (0, 0, 0)
        else:
            p = table[-1] if i in start else points[-1]
        r = residual[len(table)]
        table.append((p[0] + r[0], p[1] + r[1], p[2] + r[2]))
        points.append(table[-1])
    result = dict(vertices=(wrap(points) / units).tolist(), faces=faces.tolist())
    if samples:
        references = cursor.take("SREF", count)
        new = np.flatnonzero(references == 0)
        table = wrap(np.cumsum(cursor.take("SAMP", 3 * len(new)).reshape(-1, 3), axis=0))
        seen = np.cumsum(references == 0)
        at = seen - np.where(references == 0, 1, references)
        if len(at) and (at.min() < 0 or not len(table)):
            raise ValueError("Binary tile: sample reference out of range")
        result["samples"] = (table[at] / units).tolist()
    return result


def _pack_parts(out, parts, units):
    packed = []
    for part in parts:
        if isinstance(part, dict) and isinstance(part.get("parts"), list):  # instances of a small model
            part = dict(part, parts=_pack_parts(out, part["parts"], units))
        elif found := _mesh(part, units):
            _write_mesh(out, *found)
            part = {k: v for k, v in part.items() if k not in ("vertices", "faces", "samples")} | {"mesh": 1}
        packed.append(part)
    return packed


def _unpack_parts(cursor, parts, units):
    for part in parts:
        if isinstance(part.get("parts"), list):
            _unpack_parts(cursor, part["parts"], units)
        elif part.pop("mesh", None):
            part.update(_read_mesh(cursor, units))
    return parts


# ---------------------------------------------------------------------------------------------- geometry


def _lines(geometry):
    """(counts, positions, closed) of a GeoJSON geometry, or None for one the streams do not hold. A ring is written
    without its last position, which repeats the first."""
    kind, value = geometry.get("type"), geometry.get("coordinates")
    if kind not in TYPES or set(geometry) != {"type", "coordinates"} or not isinstance(value, (list, tuple)) or not value:
        return None
    counts, lines, closed = [], [], kind in ("Polygon", "MultiPolygon")
    if kind == "Point":
        lines = [[value]]
    elif kind in ("LineString", "MultiPoint"):
        lines, counts = [value], [len(value)]
    elif kind in ("Polygon", "MultiLineString"):
        lines = value
        counts = [len(value), *(len(v) - closed for v in value)]
    else:
        counts = [len(value)]
        for polygon in value:
            counts.append(len(polygon))
            counts += [len(ring) - 1 for ring in polygon]
            lines = [*lines, *polygon]
    if any(not line or (closed and (len(line) < 2 or line[0] != line[-1])) for line in lines):
        return None
    return counts, [p for line in lines for p in (line[:-1] if closed else line)]


def _runs(total, here):
    """Indices of kept vertices as run lengths: kept, left out, kept, ..., ending with the last kept run."""
    here = np.asarray(here, dtype=np.int64)
    if not len(here) or here[0] != 0 or here[-1] >= total or (np.diff(here) < 1).any():
        raise ValueError("Binary tile: bad list of kept vertices")
    breaks = np.flatnonzero(np.diff(here) > 1)
    takes = np.diff(np.concatenate([[-1], breaks, [len(here) - 1]]))
    skips = here[breaks + 1] - here[breaks] - 1
    out = np.empty(len(takes) + len(skips), dtype=np.int64)
    out[0::2], out[1::2] = takes, skips
    return out.tolist()


def _grid(points, exact):
    """Positions in 1e-7 degrees as an (n, 2) array; None when they are not plain [lon, lat] pairs or, with `exact`,
    when rounding would change one."""
    if not all(isinstance(p, (list, tuple)) and len(p) == 2 for p in points):
        return None
    try:
        array = np.asarray(points, dtype=float)
    except (TypeError, ValueError):
        return None
    if not np.isfinite(array).all() or np.abs(array).max(initial=0) > 200:
        return None
    q = np.rint(array * DEGREE_UNITS)
    if exact and not np.array_equal(q / DEGREE_UNITS, array):
        return None
    return q.astype(np.int64)


class Positions:
    """Writes geometries to a pair of streams; positions run on from one geometry to the next."""

    def __init__(self, out, counts, positions):
        self.out, self.tags, self.last = out, (counts, positions), np.zeros((1, 2), dtype=np.int64)

    def write(self, geometry, exact=True, kept=None):
        """False when the geometry does not fit the streams. `kept`: per ring as harness/parcel_trim.py gives it."""
        found = _lines(geometry) if isinstance(geometry, dict) else None
        grid = None if found is None else _grid(found[1], exact)
        if grid is None:
            return False
        self.out.add(self.tags[0], [TYPES.index(geometry["type"]) | (TRIMMED if kept else 0), *found[0]])
        for ring in kept or ():
            # Per ring: vertices of the whole ring, then the runs; 0 for a whole ring.
            self.out.add(self.tags[0], [0] if ring is None else [ring[0], *_runs(*ring)])
        self.out.add(self.tags[1], np.diff(grid, axis=0, prepend=self.last).ravel())
        self.last = grid[-1:]
        return True


class PositionReader:
    def __init__(self, cursor, counts, positions):
        self.cursor, self.tags = cursor, (counts, positions)
        flat = cursor.values.get(positions, np.zeros(0, dtype=np.int64))
        if len(flat) % 2:
            raise ValueError("Binary tile: odd number of coordinates")
        cursor.take(positions, len(flat))
        self.points = (wrap(np.cumsum(flat.reshape(-1, 2), axis=0)) / DEGREE_UNITS).tolist()
        self.at = 0

    def line(self, count, closed=False):
        if count < 1 or self.at + count > len(self.points):
            raise ValueError("Binary tile: coordinates end early")
        line = self.points[self.at : self.at + count]
        self.at += count
        return line + [list(line[0])] if closed else line

    def read_kept(self, rings):
        """The `kept` lists after a trimmed geometry."""
        kept = []
        for ring in rings:
            total, count = self.cursor.one(self.tags[0]), len(ring) - 1
            if not total:
                kept.append(None)
                continue
            here, at = [], 0
            while True:
                take = self.cursor.one(self.tags[0])
                here.extend(range(at, at + min(take, count - len(here) + 1)))
                if not take or len(here) > count or at + take > total:
                    raise ValueError("Binary tile: bad runs of kept vertices")
                if len(here) == count:
                    break
                at += take + self.cursor.one(self.tags[0])
            kept.append([total, here])
        return kept

    def read_parcel(self):
        """{geometry, kept?} of a ground parcel."""
        trimmed = self.peek() & TRIMMED
        geometry = self.read(TRIMMED)
        if not trimmed:
            return dict(geometry=geometry)
        if geometry["type"] not in ("Polygon", "MultiPolygon"):
            raise ValueError("Binary tile: only areas are trimmed")
        return dict(geometry=geometry, kept=self.read_kept(rings_of(geometry)))

    def peek(self):
        kind = self.cursor.one(self.tags[0])
        self.cursor.at[self.tags[0]] -= 1
        return kind

    def read(self, flags=0):
        one = lambda: self.cursor.one(self.tags[0])
        kind = one() & ~flags
        if kind >= len(TYPES):
            raise ValueError("Binary tile: unknown geometry type")
        kind = TYPES[kind]
        if kind == "Point":
            value = self.line(1)[0]
        elif kind in ("LineString", "MultiPoint"):
            value = self.line(one())
        elif kind == "MultiPolygon":
            value = [[self.line(one(), True) for _ in range(one())] for _ in range(one())]
        else:
            value = [self.line(one(), kind == "Polygon") for _ in range(one())]
        return dict(type=kind, coordinates=value)

    def finish(self):
        if self.at != len(self.points):
            raise ValueError("Binary tile: coordinates left over")


def _without_geometry(feature):
    return {k: v for k, v in feature.items() if k not in ("geometry", "kept")}


# ---------------------------------------------------------------------------------------------- trees


TREE_SCALES = (1, 10, 100, 1000, 10000)


def _tree_id(prefix, lon, lat):
    # The identifiers of surveyed trees (harness/tree_inventory.py) are made from their position.
    return f"{prefix}-{round(lon * 1e6)}-{round(lat * 1e6)}"


def _write_trees(out, trees, positions):
    """Trees (points with a few numbers each) as columns: the head keeps templates of what is not a number and the
    identifiers that do not follow from the position. None when one does not fit; nothing is written then."""
    templates, index, rows, ids = [], {}, [], []
    for tree in trees:
        if set(tree) != {"type", "id", "order", "geometry", "properties"} or not isinstance(tree["id"], str):
            return None
        geometry, properties, order = tree["geometry"], tree["properties"], tree["order"]
        if (geometry or {}).get("type") != "Point" or type(order) is not int or not 0 <= order <= LIMIT:
            return None
        if tree["type"] != "Feature" or _grid([geometry["coordinates"]], True) is None:
            return None
        numbers = sorted(k for k, v in properties.items() if type(v) in (int, float))
        same = {k: v for k, v in properties.items() if k not in numbers}
        lon, lat = geometry["coordinates"]
        prefix = tree["id"].rsplit("-", 2)[0]
        if tree["id"] != _tree_id(prefix, lon, lat):
            prefix = None
            ids.append(tree["id"])
        template = dict(properties=same, numbers=numbers, id=prefix)
        key = json.dumps(template, sort_keys=True)
        if key not in index:
            index[key] = len(templates)
            templates.append(template)
        rows.append((index[key], order, [properties[k] for k in numbers]))
    if len(templates) > 64:
        return None
    columns = []
    for t, template in enumerate(templates):
        values = [row[2] for row in rows if row[0] == t]
        scales = []
        for k in range(len(template["numbers"])):
            column = [v[k] for v in values]
            whole = all(type(v) is int for v in column)
            if not whole and any(type(v) is int for v in column):
                return None  # 5 and 5.0 are different in JSON; a column is one or the other
            array = np.asarray(column, dtype=float)
            for scale in (0,) if whole else TREE_SCALES[1:]:
                q = np.rint(array * (scale or 1))
                if np.abs(q).max() < LIMIT // 4 and np.array_equal(q / (scale or 1), array):
                    break
            else:
                return None
            scales.append(scale)
            columns.append(np.diff(q.astype(np.int64), prepend=0))
        template["scales"] = scales
    if not all(positions.write(tree["geometry"]) for tree in trees):
        raise ValueError("Binary tile: a tree without a position")
    out.add("TREE", [row[0] for row in rows])
    out.add("TNUM", np.diff([row[1] for row in rows], prepend=0))
    for column in columns:
        out.add("TNUM", column)
    return dict(count=len(trees), templates=templates, ids=ids)


def _read_trees(cursor, table, positions):
    count, templates = table["count"], table["templates"]
    kinds = cursor.take("TREE", count).tolist()
    if kinds and max(kinds) >= len(templates):
        raise ValueError("Binary tile: unknown tree template")
    order = np.cumsum(cursor.take("TNUM", count)).tolist()
    columns = []
    for t, template in enumerate(templates):
        members = kinds.count(t)
        rows = []
        for scale in template["scales"]:
            q = np.cumsum(cursor.take("TNUM", members))
            rows.append((q / scale if scale else q).tolist())
        columns.append(iter(list(zip(*rows)) if rows else [()] * members))
    ids = iter(table["ids"])
    trees = []
    for i, kind in enumerate(kinds):
        template, geometry = templates[kind], positions.read()
        if geometry["type"] != "Point":
            raise ValueError("Binary tile: a tree is not a point")
        identifier = _tree_id(template["id"], *geometry["coordinates"]) if template["id"] is not None else next(ids)
        properties = dict(template["properties"], **dict(zip(template["numbers"], next(columns[kind]))))
        trees.append(dict(type="Feature", id=identifier, order=order[i], geometry=geometry, properties=properties))
    return trees


# ---------------------------------------------------------------------------------------------- terrain


def _content_boxes(render):
    """lon/lat boxes [w, s, e, n] of everything of a tile that may ask for a ground height: its square, every segment
    of its features and of the neighbours' it looks at, its models."""
    boxes = [np.asarray([render["bbox"]], dtype=float)]

    def lines(value):
        if value and isinstance(value[0], (int, float)):
            yield [value]
        elif value and value[0] and isinstance(value[0][0], (int, float)):
            yield value
        else:
            for item in value:
                yield from lines(item)

    def add(geometry):
        for line in lines((geometry or {}).get("coordinates") or []):
            p = np.asarray([q[:2] for q in line], dtype=float)
            a, b = (p[:-1], p[1:]) if len(p) > 1 else (p, p)
            boxes.append(np.concatenate([np.minimum(a, b), np.maximum(a, b)], axis=1))

    for section, records in render.items():
        if section == "land_cover" or not isinstance(records, list):
            continue  # parcels are painted on the tile's own ground
        for record in records:
            if isinstance(record, dict) and isinstance(record.get("geometry"), dict):
                add(record["geometry"])
            elif section == "shorelines" and isinstance(record, dict):
                add(record)
            elif section in ("airfield_lights", "airfield_objects"):
                boxes.append(np.asarray([[record[1], record[2], record[1], record[2]]], dtype=float))
    lat = math.radians((render["bbox"][1] + render["bbox"][3]) / 2)
    east, north = 1 / (METRES_PER_DEGREE_LON_EQUATOR * math.cos(lat)), 1 / METRES_PER_DEGREE_LAT

    def model(spec, lon, lat):
        for part in spec.get("parts", []):
            points = [part[k] for k in ("center", "start", "end") if part.get(k)] or [[0, 0, 0]]
            points = np.asarray([p[:3] for p in points] + list(part.get("vertices") or []), dtype=float)
            sizes = [abs(v) for v in part.get("size") or []]
            sizes += [abs(part.get(k) or 0) for k in ("radius", "top", "bottom", "height")]
            reach = max(sizes, default=0)
            x0, z0 = points[:, 0].min() - reach, points[:, 2].min() - reach
            x1, z1 = points[:, 0].max() + reach, points[:, 2].max() + reach
            boxes.append(np.asarray([[lon + x0 * east, lat - z1 * north, lon + x1 * east, lat - z0 * north]]))
            for placement in part.get("placements") or []:
                at = lon + placement[0] * east, lat - placement[1] * north
                boxes.append(np.asarray([[*at, *at]]))

    for spec in render.get("architecture") or []:
        if isinstance(spec.get("origin"), list):
            model(spec, *spec["origin"][:2])
    return np.concatenate(boxes)


def _present_blocks(render):
    """Which TERRAIN_BLOCK x TERRAIN_BLOCK blocks of the terrain window are written, row by row."""
    terrain = render["terrain"]
    rows, columns = terrain["rows"], terrain["columns"]
    shape = -(-rows // TERRAIN_BLOCK), -(-columns // TERRAIN_BLOCK)
    if rows * columns < TERRAIN_SPARSE_FROM:
        return np.ones(shape, dtype=bool)
    west, south, east, north = terrain["bbox"]
    step_x, step_y = (east - west) / (columns - 1), (north - south) / (rows - 1)
    boxes = _content_boxes(render)
    reach_y = TERRAIN_REACH_M / METRES_PER_DEGREE_LAT
    reach_x = TERRAIN_REACH_M / (METRES_PER_DEGREE_LON_EQUATOR * math.cos(math.radians((south + north) / 2)))
    block = lambda v, size: np.clip(np.floor(v / TERRAIN_BLOCK).astype(np.int64), 0, size - 1)
    c0 = block((boxes[:, 0] - reach_x - west) / step_x, shape[1])
    c1 = block((boxes[:, 2] + reach_x - west) / step_x + 1, shape[1])
    r0 = block((north - boxes[:, 3] - reach_y) / step_y, shape[0])
    r1 = block((north - boxes[:, 1] + reach_y) / step_y + 1, shape[0])
    present = np.zeros(shape, dtype=bool)
    for a, b, c, d in np.unique(np.stack([r0, r1, c0, c1], axis=1), axis=0).tolist():
        present[a : b + 1, c : d + 1] = True
    return present


def _spread(present, rows, columns):
    """The block mask as a mask of samples."""
    return np.repeat(np.repeat(present, TERRAIN_BLOCK, axis=0), TERRAIN_BLOCK, axis=1)[:rows, :columns]


def _write_terrain(out, render):
    terrain = render.get("terrain")
    values = (terrain or {}).get("elevations")
    if not isinstance(values, list) or len(values) != terrain["rows"] * terrain["columns"] or len(values) < 4:
        return None
    if not all(type(v) in (int, float) for v in values) or min(terrain["rows"], terrain["columns"]) < 2:
        return None
    rows, columns = terrain["rows"], terrain["columns"]
    array = np.asarray(values, dtype=float).reshape(rows, columns)
    for scale in TERRAIN_SCALES:
        q = np.rint(array * scale)
        if np.abs(q).max() < LIMIT // 16 and np.array_equal(q / scale, array):
            break
    else:
        return None
    q = q.astype(np.int64)
    present = _present_blocks(render)
    head = {k: v for k, v in terrain.items() if k != "elevations"}
    head["scale"] = scale
    if present.all():
        out.add("TERR", (q - _predict(q)).ravel())
        return head
    flat = present.ravel()
    edges = np.flatnonzero(np.diff(flat.astype(np.int8), prepend=0))
    out.add("TBLK", np.diff(np.concatenate([[0], edges, [len(flat)]])))
    head["absent"] = int((~_spread(present, rows, columns)).sum())
    mask = _spread(present, rows, columns)
    _hold(q, mask)
    out.add("TERR", (q - _predict(q))[mask])
    return head


def _hold(q, mask):
    """Absent samples repeat the last present one to the west, else the sample to the north, else 0."""
    for r in range(len(q)):
        if mask[r].all():
            continue
        q[r, 0] = q[r, 0] if mask[r, 0] else (q[r - 1, 0] if r else 0)
        last = np.maximum.accumulate(np.where(mask[r], np.arange(q.shape[1]), 0))
        q[r] = q[r, last]


def _predict(q):
    """The plane through the neighbours to the west, north and north-west, flattened: (3 w + 3 n - 2 nw) / 4."""
    p = np.zeros_like(q)
    p[1:, 1:] = (3 * q[1:, :-1] + 3 * q[:-1, 1:] - 2 * q[:-1, :-1] + 2) >> 2
    p[0, 1:] = q[0, :-1]
    p[1:, 0] = q[:-1, 0]
    return p


def _read_terrain(cursor, terrain):
    rows, columns, scale, absent = (terrain.get(k) for k in ("rows", "columns", "scale", "absent"))
    if not all(type(v) is int and v >= 2 for v in (rows, columns)) or scale not in TERRAIN_SCALES:
        raise ValueError("Binary tile: bad terrain window")
    shape = -(-rows // TERRAIN_BLOCK), -(-columns // TERRAIN_BLOCK)
    if absent:
        runs = cursor.take("TBLK", len(cursor.values.get("TBLK", ())))
        if runs.sum() != shape[0] * shape[1]:
            raise ValueError("Binary tile: bad terrain blocks")
        present = np.repeat(np.arange(len(runs)) % 2 == 1, runs).reshape(shape)
    else:
        present = np.ones(shape, dtype=bool)
    mask = _spread(present, rows, columns)
    residual = cursor.take("TERR", int(mask.sum())).tolist()
    residual.reverse()
    q, above = [], None
    for present_row in mask.tolist():
        row = []
        for c, here in enumerate(present_row):
            if here:
                if above is None:
                    p = row[-1] if c else 0
                elif c:
                    p = (3 * row[-1] + 3 * above[c] - 2 * above[c - 1] + 2) >> 2
                else:
                    p = above[0]
                row.append(p + residual.pop())
            else:
                row.append(row[-1] if c else above[0] if above else 0)
        q.append(row)
        above = row
    out = {k: v for k, v in terrain.items() if k != "scale"}
    if absent:
        out["elevations"] = [v / scale if m else None for r, k in zip(q, mask.tolist()) for v, m in zip(r, k)]
    else:
        out["elevations"] = [v / scale for r in q for v in r]
    return out


# ---------------------------------------------------------------------------------------------- tiles


def encode(render, mesh_units=DEFAULT_MESH_UNITS):
    """The bytes of a render tile record."""
    out, head = Writer(), dict(render)
    if head.get("architecture"):
        head["architecture"] = [
            dict(spec, parts=_pack_parts(out, spec["parts"], mesh_units)) if spec.get("parts") else spec
            for spec in head["architecture"]
        ]
        head["mesh_units_per_m"] = mesh_units
    if (terrain := _write_terrain(out, render)) is not None:
        head["terrain"] = terrain
    positions = Positions(out, "GEOM", "GPOS")
    if head.get("vegetation"):
        table = _write_trees(out, head["vegetation"], positions)
        if table is not None:
            head["vegetation"] = table
    for section in GEOMETRY_SECTIONS:
        if head.get(section):
            head[section] = [
                _without_geometry(f) if positions.write(f.get("geometry")) else f for f in head[section]
            ]
    # Shorelines are bare geometries; 0 stands for one in the streams. Those cut at the tile window stay in the head: the
    # ground is cut along them, and rounding would move its edge.
    if head.get("shorelines"):
        head["shorelines"] = [0 if positions.write(g) else g for g in head["shorelines"]]
    if head.get("land_cover"):
        parcels = Positions(out, "LAND", "LPOS")
        head["land_cover"] = [
            _without_geometry(f) if parcels.write(f.get("geometry"), exact=False, kept=f.get("kept")) else f
            for f in head["land_cover"]
        ]
    return out.bytes(head)


def decode(data):
    """The render tile record of `encode`'s bytes, with everything as in a JSON tile. ValueError when it is damaged."""
    try:
        return _decode(data)
    except (KeyError, TypeError, AttributeError, IndexError, StopIteration, UnicodeDecodeError) as error:
        raise ValueError(f"Binary tile: damaged ({type(error).__name__}: {error})") from error


def _decode(data):
    cursor = Cursor(data)
    render = cursor.head
    units = render.pop("mesh_units_per_m", None)
    for spec in render.get("architecture") or []:
        if spec.get("parts"):
            if type(units) is not int or units < 1:
                raise ValueError("Binary tile: bad mesh unit")
            _unpack_parts(cursor, spec["parts"], units)
    if "scale" in (render.get("terrain") or {}):
        render["terrain"] = _read_terrain(cursor, render["terrain"])
    positions = PositionReader(cursor, "GEOM", "GPOS")
    if isinstance(render.get("vegetation"), dict):
        render["vegetation"] = _read_trees(cursor, render["vegetation"], positions)
    for section in GEOMETRY_SECTIONS:
        for feature in render.get(section) or []:
            if "geometry" not in feature:
                feature["geometry"] = positions.read()
    if render.get("shorelines"):
        render["shorelines"] = [g if isinstance(g, dict) else positions.read() for g in render["shorelines"]]
    positions.finish()
    parcels = PositionReader(cursor, "LAND", "LPOS")
    for feature in render.get("land_cover") or []:
        if "geometry" not in feature:
            feature.update(parcels.read_parcel())
    parcels.finish()
    cursor.finish()
    return render


def is_binary(data):
    return bytes(data[:4]) == MAGIC


def loads(data):
    """A render or properties file of a tile, binary or JSON, as a record."""
    return decode(data) if is_binary(data) else json.loads(data)


def load(path):
    return loads(Path(path).read_bytes())


# ---------------------------------------------------------------------------------------------- the round trip


def _round_geometry(geometry):
    """Rounded one number at a time, on purpose not with the encoder's code."""
    found = _lines(geometry) if isinstance(geometry, dict) else None
    if found is None or _grid(found[1], False) is None:
        return geometry

    def walk(value):
        if isinstance(value, (list, tuple)):
            return [walk(v) for v in value]
        return round(value * DEGREE_UNITS) / DEGREE_UNITS

    return dict(geometry, coordinates=walk(geometry["coordinates"]))


def quantise_feature(section, feature):
    """What a binary tile gives back for a source feature: ground parcels on the 1e-7 degree grid, others as they are."""
    if section != "land_cover" or not feature.get("geometry"):
        return feature
    return dict(feature, geometry=_round_geometry(feature["geometry"]))


def quantise_spec(spec, units):
    """The same for an architecture record: mesh vertices and samples rounded to the nearest unit."""

    def parts_of(parts):
        out = []
        for part in parts:
            if isinstance(part, dict) and isinstance(part.get("parts"), list):
                part = dict(part, parts=parts_of(part["parts"]))
            elif _mesh(part, units) is not None:
                part = dict(part)
                for key in ("vertices", "samples"):
                    if key in part:
                        part[key] = [[round(c * units) / units for c in point] for point in part[key]]
            out.append(part)
        return out

    return dict(spec, parts=parts_of(spec["parts"])) if spec.get("parts") else spec


def quantise_render(render, units=DEFAULT_MESH_UNITS):
    """A whole tile as it comes back, apart from absent terrain samples."""
    out = dict(render)
    if render.get("architecture"):
        out["architecture"] = [quantise_spec(spec, units) for spec in render["architecture"]]
    if render.get("land_cover"):
        out["land_cover"] = [quantise_feature("land_cover", f) for f in render["land_cover"]]
    return out
