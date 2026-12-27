# SPDX-License-Identifier: GPL-3.0-or-later
"""Small festive lights on ordinary homes (docs/BUILD.md, Festive homes): strings under eaves and up gables, icicles,
door garlands, wreaths, lit trees in gardens, a little tree, a star or candles in a window.

A neighbourhood says how common each thing is and in which colours. Which home has what is invented: it follows from a seed
and the building's id, so it stays the same in every build and says nothing about the people who live there.

The geometry is the building's own: the walls, eaves and window grid of the game's ordinary buildings
(game/src/building-fabric.js, fabric-materials.js) or the outer roof edges, the lit panes and the balcony rails (festive_balconies.py) of a
modelled one. Everything is a
row of 16 bytes that the viewer hands to the graphics card as it is (game/src/festive-homes.js)."""

import hashlib
import math
import struct
from collections import Counter, defaultdict, namedtuple

from shapely import STRtree, constrained_delaunay_triangles, get_parts
from shapely.geometry import LineString, Point, Polygon, shape

from .city_roofs import roof_mesh
from .festive_balconies import Balcony, Rail, model_balconies
from .front_doors import BAY_M, LANDING_M, LOW_M, TREAD_M, door_wall, flight
from .geo import LocalFrame
from .landmark_model import LEAF_PATTERNS
from .roof_parts import LEAST_WALL, measured as measured_roof
from .scene_tiles import elevation

CELL_M = 1000
UNIT_M = 0.02          # a 16-bit number then reaches 655 m
# Row: two points in units from the centre of the cell (east, up, south), kind, palette, size in centimetres, dice.
ROW = struct.Struct("<6h4B")
KINDS = ("string", "icicles", "garland", "halo", "wash", "small-tree", "star", "candles", "frame", "wreath", "swags")
TREES = ("fir", "bush")
FAR = {"string", "icicles", "garland", "halo", "swags"}      # what is still drawn when a whole cell is far away
CODE = {name: i for i, name in enumerate(KINDS)} | {name: i for i, name in enumerate(TREES)}
PALETTES = {
    "warm": ["#ffd08a"] * 4,
    "amber": ["#ffab45"] * 4,
    "cool": ["#cfe2ff"] * 4,
    "mixed": ["#ff4a36", "#ffc23d", "#43d46c", "#5b95ff"],
    "red-white": ["#ff4434", "#ffe9cf", "#ff4434", "#ffe9cf"],
    "blue": ["#5c8dff", "#a9c6ff", "#5c8dff", "#a9c6ff"],
}
# What a home may have, and how often it is picked. A home that cannot carry the thing (no window, no garden) picks again.
OUTSIDE = {"eaves": 5, "gable": 3, "icicles": 3, "door": 3, "wreath": 4, "garden-tree": 4, "window-frames": 2, "path": 1}
INSIDE = {"window-tree": 3, "window-star": 5, "window-candles": 4, "balcony": 5}
DEFAULTS = dict(share=0.4, lavish=0.06, flats_share=0.05, palettes={"warm": 9, "amber": 3, "cool": 2, "mixed": 3, "red-white": 1},
                things={**OUTSIDE, **INSIDE}, uses=["residential"])
# Kinds of OpenStreetMap buildings where nobody hangs lights at home. A church or a school may still have a group of its own.
NOT_HOMES = {
    "church", "chapel", "cathedral", "mosque", "synagogue", "temple", "monastery", "school", "kindergarten", "hospital", "civic",
    "public", "government", "outbuilding", "garage", "garages", "carport", "shed", "roof", "service", "barn", "farm_auxiliary",
    "greenhouse", "industrial", "warehouse", "retail", "commercial", "supermarket", "office", "hotel", "construction", "ruins",
    "transportation", "transformer_tower", "presbytery", "convent", "allotment_house", "summer_house",
}
FLATS = {"apartments", "dormitory"}
MOST_BALCONIES, MOST_WINDOWS = 12, 12                   # of one block of flats
# The window of one bay of the wall texture: width in 128ths of the bay, top and height in 128ths of the storey
# (fabric-materials.js paintFacade). Families with a texture of their own per bay (panel blocks) are left alone for now.
PANES = {
    "plaster": [(60, 28.5, 71)] * 3,
    "brick": [(60, 35.5, 57)] * 3,
    "timber": [(44, 35.5, 57)] * 3,
    "panel": [(60, 35.5, 57)] * 3,
    "rendered": [(66, 37, 56), (66, 37, 56), (94, 21, 80)],
    "shopfront": [(52, 30, 64)] * 3,
}
DOOR_M = 1.65
DOOR_WIDE, DOOR_HIGH = (0.72, 2.0), (1.75, 3.2)         # a board of a model that can be a door or its frame

Window = namedtuple("Window", "left right sill height out floor")       # left and right as seen from outside, at the sill
Edge = namedtuple("Edge", "a b out level")                              # an outer edge of the roof
Home = namedtuple("Home", "id polygon base edges windows doors flats balconies", defaults=((),))


class Dice:
    """Numbers in [0, 1) that depend only on the seed, the building and the name of the question."""

    def __init__(self, seed, target):
        self.key = f"{seed}\n{target}\n"

    def __call__(self, question):
        return int.from_bytes(hashlib.blake2b((self.key + question).encode(), digest_size=6).digest(), "big") / 2**48

    def pick(self, question, weights):
        """One name of {name: weight}; None when nothing has a weight."""
        rows = [(name, weight) for name, weight in weights.items() if weight > 0]
        at = self(question) * sum(weight for _, weight in rows)
        for name, weight in rows:
            at -= weight
            if at < 0:
                return name
        return rows[-1][0] if rows else None


def _outward(polygon, a, b):
    """The unit normal of the wall a-b that points out of the footprint, or None."""
    length = math.dist(a, b)
    if length < 1e-6:
        return None
    n = ((b[1] - a[1]) / length, -(b[0] - a[0]) / length)
    middle = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    inside = [polygon.covers(Point(middle[0] + s * 0.05 * n[0], middle[1] + s * 0.05 * n[1])) for s in (1, -1)]
    if inside[0] == inside[1]:
        return None
    return (-n[0], -n[1]) if inside[0] else n


def _walls(polygon):
    for k, ring in enumerate((polygon.exterior, *polygon.interiors)):
        points = list(ring.coords)
        for a, b in zip(points, points[1:]):
            if out := _outward(polygon, a, b):
                yield a, b, out, k == 0


def _roof_edges(polygon, height, roof, drop, base):
    rings, vertices, _, _ = roof_mesh(polygon, polygon, roof, height)
    high = {(round(x, 3), round(z, 3)): top for x, z, top in vertices}
    edges = []
    for ring in rings:
        for a, b in zip(ring, ring[1:] + ring[:1]):
            out = _outward(polygon, a, b)
            ya, yb = (high.get((round(p[0], 3), round(p[1], 3))) for p in (a, b))
            if out and ya is not None and yb is not None:
                edges.append(Edge((a[0], base + ya - drop, a[1]), (b[0], base + yb - drop, b[1]), out, abs(ya - yb) < 0.05 * math.dist(a, b)))
    return edges


def ordinary_home(feature, polygon, base, flats, terrain=None):
    """Where the game draws the eaves, windows and door of an ordinary building (appendOrdinaryBuilding). `terrain(x, z)` is its
    height, for a door that is not at the floor."""
    props, fabric = feature["properties"], feature["properties"]["fabric"]
    family, roof, height = fabric["family"], fabric["roof"], props["height_m"]
    if family not in PANES:
        return None
    relief = max([0, *(run["rise_m"] for run in (props.get("roof_plan") or {}).get("runs", ()))])
    if not props.get("roof_plan") and roof == "flat" and height > 7 and family in ("panel", "rendered"):
        inner = max((2 * t.area / t.length for t in get_parts(constrained_delaunay_triangles(polygon))), default=0)
        relief = max(relief, 0.8 if inner > 3 else 0)        # room for a unit on the roof
    measured = measured_roof(props, polygon)
    if measured:
        north = lambda p: (p[0], -p[1])  # noqa: E731
        runs = [(run, out, outer) for a, b, out, outer in _walls(polygon) for run in measured.runs(north(a), north(b))]
        edges = [Edge((p[0], base + hp, -p[1]), (q[0], base + hq, -q[1]), out, abs(hp - hq) < 0.05 * math.dist(p, q))
                 for run, out, _ in runs for p, q, hp, hq in run.tops]
        tallest = max(run.low for run, _, _ in runs)
    else:
        edges = _roof_edges(polygon, height, roof, relief, base)
    eave = min(min(e.a[1], e.b[1]) for e in edges) - base if edges else height
    cap = min(0.3 if family == "rendered" else 0.25, height * 0.06)
    sill, top, shop = min(height * 0.08, 0.48), eave - cap, family == "shopfront"
    levels = max(1, props.get("floors") or math.floor((top - sill - (0.8 if shop else 0)) / fabric.get("storey_m", 3.25) + 0.5))
    storey = (top - sill) / levels
    ground = max(storey, min(storey * 1.25, 4.2, top - sill - 2.7 * (levels - 1))) if shop and levels > 1 else storey
    if shop and levels > 1:
        storey = (top - sill - ground) / (levels - 1)
    windows, balconies, fronts = [], [], []
    stretches = [(a, b, out, outer, None) for a, b, out, outer in _walls(polygon)]
    if measured:
        stretches = [((run.a[0], -run.a[1]), (run.b[0], -run.b[1]), out, outer, run.low) for run, out, outer in runs]
    walls = [math.dist(a, b) for a, b, _, outer, _ in stretches if outer]
    for a, b, out, outer, low in stretches:
        length = math.dist(a, b)
        if low is not None:                                  # each stretch has the storeys that fit under its own eave
            top = max(low, sill + cap + 0.1) - cap
            if top - sill < LEAST_WALL:
                continue
            fit = lambda storey: math.floor((top - sill) / storey + 0.5)  # noqa: E731
            levels = max(1, min(props["floors"], fit(2.5)) if props.get("floors") and low > tallest - 1 else fit(fabric.get("storey_m", 3.25)))
            storey = ground = (top - sill) / levels
        if length < 1.4:
            continue
        bays = max(1, math.floor(length / BAY_M[family] + 0.5))
        along = ((b[0] - a[0]) / length, (b[1] - a[1]) / length)
        # Seen from outside the wall runs from left to right when `out` is on the right of its direction.
        flip = along[0] * out[1] - along[1] * out[0] < 0
        door_bay = bays // 2
        if family == "panel" and outer and length >= max(16, 0.7 * max(walls)):
            bay = length / bays
            for k in range(2, bays, 3):
                ends = [(a[0] + along[0] * s + out[0] * 0.88, a[1] + along[1] * s + out[1] * 0.88) for s in ((k + 0.12) * bay, (k + 0.88) * bay)]
                left, right = ends[::-1] if flip else ends
                rail = min(0.78, storey * 0.3)
                balconies += [Window(left, right, base + sill + storey * floor + rail, rail, out, floor) for floor in range(1, levels)]
        if outer:
            fronts.append(((a, b, length), top, (a, along, (door_bay + 0.5) * length / bays, out, flip)))
        for floor in range(1 if shop or fabric.get("apartment_entrances") else 0, levels):
            low = sill + (ground + (floor - 1) * storey if floor else 0)
            tall = storey if floor or not shop else ground
            for bay in range(bays):
                width, upper, high = PANES[family][bay % 3]
                w, at = width / 128 * length / bays, (bay + 0.5) * length / bays
                if w > 2.5 or high / 128 * tall > 2.5:
                    continue
                ends = [(a[0] + along[0] * s, a[1] + along[1] * s) for s in (at - w / 2, at + w / 2)]
                left, right = ends[::-1] if flip else ends
                windows.append(Window(left, right, base + low + tall * (1 - (upper + high) / 128), high / 128 * tall, out, floor))
    door = None
    if (k := door_wall(list(polygon.exterior.coords), fabric.get("door"), [wall for wall, _, _ in fronts])) is not None:
        _, door_top, (a, along, at, out, flip) = fronts[k]
        ends = [(a[0] + along[0] * s, a[1] + along[1] * s) for s in (at - DOOR_M / 2, at + DOOR_M / 2)]
        left, right = ends[::-1] if flip else ends
        middle, high = Point((left[0] + right[0]) / 2, (left[1] + right[1]) / 2), min(door_top, 2.45)
        door = Window(left, right, base, high, out, 0)
        if terrain and fabric.get("steps") and (high < LOW_M or fabric["steps"] == "down"):
            low = terrain(middle.x, middle.y)
            door = Window(left, right, low, min(base + door_top - low, 2.45), out, 0)
        windows = [w for w in windows if w.floor or LineString([w.left, w.right]).distance(middle) > 0.9]
    if shop or fabric.get("apartment_entrances"):
        door = None
    return Home(feature["id"], polygon, base, edges, windows, [door] if door else [], flats, balconies)


def _components(faces):
    parent = {}

    def root(i):
        while parent.setdefault(i, i) != i:
            i = parent[i]
        return i

    for a, b, c in faces:
        parent[root(b)] = root(a)
        parent[root(c)] = root(a)
    groups = defaultdict(set)
    for i in list(parent):
        groups[root(i)].add(i)
    return groups.values()


def _panels(part):
    """(corner, corner, low, high) of the upright boards of a part that have the size of a door, in the model's metres."""
    if part.get("kind") == "box":
        (x, y, z), (w, h, d), yaw = part["center"], part["size"], part.get("yaw", 0)
        if d > w:
            w, d, yaw = d, w, yaw + math.pi / 2
        ux, uz = math.cos(yaw) * w / 2, -math.sin(yaw) * w / 2
        rows = [((x - ux, z - uz), (x + ux, z + uz), y - h / 2, y + h / 2)] if d < 0.35 else []
    elif part.get("kind") == "mesh":
        v, rows = part["vertices"], []
        near = [face for face in part["faces"] if all(-1 < v[i][1] < 5 for i in face)]
        for group in _components(near):
            points = [v[i] for i in group]
            low, high = min(p[1] for p in points), max(p[1] for p in points)
            if not DOOR_HIGH[0] < high - low < DOOR_HIGH[1] or len(points) > 24:
                continue
            a = max(points, key=lambda p: math.hypot(p[0] - points[0][0], p[2] - points[0][2]))
            b = max(points, key=lambda p: math.hypot(p[0] - a[0], p[2] - a[2]))
            wide = math.hypot(b[0] - a[0], b[2] - a[2])
            # Something with a depth of its own is a pier or a porch, not a board on the wall.
            if wide and max(abs((p[0] - a[0]) * (b[2] - a[2]) - (p[2] - a[2]) * (b[0] - a[0])) / wide for p in points) < 0.35:
                rows.append(((a[0], a[2]), (b[0], b[2]), low, high))
    else:
        return []
    return [row for row in rows if DOOR_WIDE[0] < math.dist(row[0], row[1]) < DOOR_WIDE[1] and DOOR_HIGH[0] < row[3] - row[2] < DOOR_HIGH[1]
            and -0.8 < row[2] < 1.6]


def modelled_doors(model, panes, polygon, origin, base):
    """The front doors of a hand-modelled building: a leaf within a frame, on a wall and mostly not of glass."""
    boards = [row for part in model["parts"] if part.get("illumination") != "window" and part.get("pattern") not in LEAF_PATTERNS for row in _panels(part)]
    doors = []
    for a, b, low, high in boards:
        wide = math.dist(a, b)
        u, middle = ((b[0] - a[0]) / wide, (b[1] - a[1]) / wide), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        off = lambda p: ((p[0] - middle[0]) * u[0] + (p[1] - middle[1]) * u[1], (p[0] - middle[0]) * u[1] - (p[1] - middle[1]) * u[0])  # noqa: E731
        framed = False
        for c, d, bottom, top in boards:
            if not (0.02 < math.dist(c, d) - wide < 0.7 and 0.01 < top - high < 0.6 and bottom < low + 0.1):
                continue
            along, before = off(((c[0] + d[0]) / 2, (c[1] + d[1]) / 2))
            framed = framed or (abs(along) < 0.3 and abs(before) < 0.25)
        if not framed:
            continue
        glass = 0
        for points in panes:
            spots = [off((p[0], p[2])) for p in points]
            if max(abs(s[1]) for s in spots) < 0.3:
                shared = min(wide / 2, max(s[0] for s in spots)) - max(-wide / 2, min(s[0] for s in spots))
                glass += max(0, shared) * max(0, min(high, max(p[1] for p in points)) - max(low, min(p[1] for p in points)))
        spot = middle[0] + origin[0], middle[1] + origin[1]
        n = (u[1], -u[0])
        ahead, behind = (polygon.distance(Point(spot[0] + s * n[0], spot[1] + s * n[1])) for s in (0.6, -0.6))
        if glass > 0.5 * wide * (high - low) or ahead == behind or polygon.exterior.distance(Point(spot)) > 2.5:
            continue
        out = n if ahead > behind else (-n[0], -n[1])
        a, b = ((p[0] + origin[0], p[1] + origin[1]) for p in (a, b))
        if (b[0] - a[0]) * out[1] - (b[1] - a[1]) * out[0] < 0:
            a, b = b, a
        doors.append(Window(a, b, base + low, high - low, out, 0))
    return doors


def modelled_home(feature, polygon, base, model, origin, flats):
    """The outer roof edges and the lit panes of a hand-modelled building, from its own triangles."""
    ox, oz = origin
    roofs, panes = defaultdict(list), []
    for part in model["parts"]:
        if part.get("kind") != "mesh" or part.get("pattern") in LEAF_PATTERNS:  # a hedge is no roof, however broad
            continue
        v = part["vertices"]
        if part.get("illumination") == "window":
            panes += [[v[i] for i in group] for group in _components(part["faces"])]
            continue
        for face in part["faces"]:
            a, b, c = (v[i] for i in face)
            u, w = [b[k] - a[k] for k in range(3)], [c[k] - a[k] for k in range(3)]
            n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
            size = math.hypot(*n)
            if size > 0.5 and n[1] > 0.3 * size and min(a[1], b[1], c[1]) > 1.9:
                roofs[part["color"]].append((n[1], (a, b, c)))
    edges, seen, solid = [], Counter(), {}
    # The colour that covers most of the building from above is the roof: not a cornice, a porch or a window sill.
    for _, face in max(roofs.values(), key=lambda rows: sum(size for size, _ in rows), default=()):
        for a, b in zip(face, face[1:] + face[:1]):
            key = tuple(sorted(tuple(round(c, 2) for c in p) for p in (a, b)))
            seen[key] += 1
            solid[key] = (a, b)
    for key, count in seen.items():
        a, b = solid[key]
        flat = math.dist((a[0], a[2]), (b[0], b[2]))
        if count != 1 or flat < 1:
            continue
        a, b = ((p[0] + ox, base + p[1], p[2] + oz) for p in (a, b))
        middle = Point((a[0] + b[0]) / 2, (a[2] + b[2]) / 2)
        n = ((b[2] - a[2]) / flat, -(b[0] - a[0]) / flat)
        inner = polygon.representative_point()
        # Edges well inside the plan are where a chimney or a dormer cuts the roof.
        if polygon.contains(middle) and polygon.exterior.distance(middle) > 0.7:
            continue
        near = polygon.exterior.interpolate(polygon.exterior.project(middle))
        side = (middle.x - near.x, middle.y - near.y) if not polygon.contains(middle) and near.distance(middle) > 0.05 else (
            middle.x - inner.x, middle.y - inner.y)
        out = n if n[0] * side[0] + n[1] * side[1] > 0 else (-n[0], -n[1])
        edges.append(Edge(a, b, out, abs(a[1] - b[1]) < 0.05 * flat))
    windows = []
    for points in panes:
        low, high = min(p[1] for p in points), max(p[1] for p in points)
        a, b = max(((p, q) for p in points for q in points), key=lambda pq: math.dist(pq[0][::2], pq[1][::2]))
        a, b = (a[0] + ox, a[2] + oz), (b[0] + ox, b[2] + oz)
        width = math.dist(a, b)
        if not (0.4 < width < 2.5 and 0.5 < high - low < 2.5):
            continue
        n = ((b[1] - a[1]) / width, -(b[0] - a[0]) / width)
        middle = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        ahead, behind = (polygon.distance(Point(middle[0] + s * n[0], middle[1] + s * n[1])) for s in (0.6, -0.6))
        if ahead == behind or max(abs((p[0] + ox - a[0]) * n[0] + (p[2] + oz - a[1]) * n[1]) for p in points) > 0.1:
            continue
        out = n if ahead > behind else (-n[0], -n[1])
        if (b[0] - a[0]) * out[1] - (b[1] - a[1]) * out[0] < 0:
            a, b = b, a
        windows.append(Window(a, b, base + low, high - low, out, round((low - 0.9) / 3)))
    flats = flats or max((w.floor for w in windows), default=0) > 2         # the map may not say how many floors it has
    return Home(feature["id"], polygon, base, edges, windows, modelled_doors(model, panes, polygon, origin, base), flats)


class Town:
    """The homes of a scene and what stands around them, in metres east (x) and south (z) of the middle of the scene."""

    def __init__(self, scene, recipes=None):
        self.recipes = recipes or {}      # recipe of each hand-modelled building
        west, south, east, north = scene["bbox"]
        self.frame = LocalFrame([(west + east) / 2, (south + north) / 2])
        self.terrain = scene.get("terrain") or {}
        heights = self.terrain.get("elevations") or []
        self.datum = next((z for z in heights if z is not None and math.isfinite(z)), 0) if heights else None
        self.features = scene["buildings"]["features"]
        self.models = {m["target"]: m for m in scene.get("architecture", ())}
        self.polygons = []
        for feature in self.features:
            polygon = shape(feature["geometry"])
            polygon = max(polygon.geoms, key=lambda p: p.area) if polygon.geom_type == "MultiPolygon" else polygon
            self.polygons.append(Polygon([self.frame.project(*c[:2]) for c in polygon.exterior.coords],
                                         [[self.frame.project(*c[:2]) for c in ring.coords] for ring in polygon.interiors]))
        self.built = STRtree(self.polygons)
        self.streets, blocked = [], []
        for f in scene["geography"]["features"]:
            kind, geometry = f["properties"].get("kind"), f.get("geometry")
            if not geometry or geometry["type"] not in ("LineString", "Polygon"):
                continue
            rows = geometry["coordinates"] if geometry["type"] == "LineString" else geometry["coordinates"][0]
            line = LineString([self.frame.project(*c[:2]) for c in rows])
            if kind in ("road", "path"):
                width = f["properties"].get("width_m") or (6 if kind == "road" else 2.5)
                blocked.append(line.buffer(width / 2 + 0.8))
                if kind == "road":
                    self.streets.append(line)
            elif kind in ("water", "rail", "platform", "crossing") and geometry["type"] == "Polygon":
                blocked.append(Polygon(line.coords).buffer(0.8))
        self.street_tree, self.blocked, self.block_tree = STRtree(self.streets), blocked, STRtree(blocked)
        self.trees = [f for f in (scene.get("vegetation") or {}).get("features", ()) if f["geometry"]["type"] == "Point"]
        self.tree_points = [Point(self.frame.project(*f["geometry"]["coordinates"][:2])) for f in self.trees]
        self.tree_tree = STRtree(self.tree_points)

    def ground(self, x, z):
        return elevation(self.terrain, self.datum, *self.frame.unproject(x, z)) if self.datum is not None else 0

    def is_home(self, feature, rules):
        props = feature["properties"]
        if props.get("building_type") in NOT_HOMES or props.get("use") not in rules["uses"]:
            return False
        # A model stands for one particular building. It is left alone unless the study names its recipe or the building.
        return feature["id"] not in self.models or self.recipes.get(feature["id"]) in rules.get("recipes", ())

    def is_flats(self, index):
        """Whether many households share the building, so that no one hangs lights along its eaves."""
        props = self.features[index]["properties"]
        height, floors = props.get("height_m") or 0, props.get("floors") or 0
        return floors > 3 or height > 11 or self.polygons[index].area > 700 or (props.get("building_type") in FLATS and height > 8)

    def home(self, index):
        feature, polygon = self.features[index], self.polygons[index]
        props = feature["properties"]
        height, flats = props.get("height_m") or 0, self.is_flats(index)
        if not polygon.is_valid or polygon.area < 25:
            return None
        if model := self.models.get(feature["id"]):
            origin = self.frame.project(*model["origin"])
            return modelled_home(feature, polygon, self.ground(*origin), model, origin, flats)
        if not props.get("fabric") or height < 2.5:
            return None
        return ordinary_home(feature, polygon, max(self.ground(x, z) for x, z in polygon.exterior.coords), flats, self.ground)

    def balconies(self, index, home):
        """The balconies of a home. Those of a model are read from its triangles, so only a home that may use them asks."""
        if not (model := self.models.get(home.id)):
            return [Balcony([Rail(w.left, w.right, w.sill, w.out, 0.06, True)], w.sill - w.height, None) for w in home.balconies]
        ox, oz = self.frame.project(*model["origin"])
        move = lambda p: (float(p[0]) + ox, float(p[1]) + oz)  # noqa: E731
        return [Balcony([r._replace(left=move(r.left), right=move(r.right), top=home.base + r.top) for r in b.rails],
                        home.base + b.floor, b.spot and move(b.spot)) for b in model_balconies(model)]

    def free(self, x, z, own, reach=0.35):
        """Whether the open air at x, z is not inside another building."""
        spot = Point(x, z).buffer(reach)
        return not any(i != own and self.polygons[i].intersects(spot) for i in self.built.query(spot))

    def street_side(self, x, z):
        if not self.streets:
            return None
        line = self.streets[self.street_tree.nearest(Point(x, z))]
        p = line.interpolate(line.project(Point(x, z)))
        away = math.hypot(p.x - x, p.y - z)
        return ((p.x - x) / away, (p.y - z) / away, away) if 0.5 < away < 80 else None


class Decorator:
    """Hangs the things of one home. Rows are (thing, kind, a, b, palette, size in metres, dice)."""

    def __init__(self, town, index, home, dice):
        self.town, self.index, self.home, self.dice = town, index, home, dice
        self.rows, self.trees = [], []
        middle = home.polygon.centroid
        self.street = town.street_side(middle.x, middle.y)
        # A door that the build has turned to a road shows the street side of the home (front_doors.py), and nothing stands before it.
        self.turned = home.doors[0] if home.doors and town.features[index]["properties"].get("fabric", {}).get("door") else None
        if self.turned:
            self.street = (*self.turned.out, self.street[2] if self.street else 10)
        self.steps = self._steps()
        free = [w for w in home.windows if self._open(w)]
        self.front = sorted((w for w in free if self._faces(w.out)), key=lambda w: (w.floor, w.left))
        self.windows = self.front or free
        self.edges = [e for e in home.edges if math.dist(e.a, e.b) > 1 and town.free(
            (e.a[0] + e.b[0]) / 2 + e.out[0] * 0.5, (e.a[2] + e.b[2]) / 2 + e.out[1] * 0.5, index)]
        # The door to the street, or else one at the side of the house.
        toward = lambda w: w.out[0] * self.street[0] + w.out[1] * self.street[1] if self.street else 0  # noqa: E731
        self.door = max(filter(self._open, home.doors), key=toward, default=None)
        self.taken, self.balconies = set(), Counter()

    def _faces(self, out):
        return not self.street or out[0] * self.street[0] + out[1] * self.street[1] > 0.45

    def _open(self, w):
        return self.town.free((w.left[0] + w.right[0]) / 2 + w.out[0] * 0.8, (w.left[1] + w.right[1]) / 2 + w.out[1] * 0.8, self.index)

    def quad(self, kind, a, b, size, palette, name):
        self.rows.append((kind, a, b, palette, size, int(256 * self.dice(name))))

    def _on_wall(self, w, name, kind, palette, grow=0.0, off=0.09, width=None, height=None, low=None):
        """A flat thing on the wall over an opening; `width` and `height` in metres centre it, else it covers the opening."""
        cx, cz = (w.left[0] + w.right[0]) / 2 + w.out[0] * off, (w.left[1] + w.right[1]) / 2 + w.out[1] * off
        wide = math.dist(w.left, w.right)
        ux, uz = (w.right[0] - w.left[0]) / wide, (w.right[1] - w.left[1]) / wide
        half = (width or wide) / 2 + grow
        y = (w.sill if low is None else low) - grow
        self.quad(kind, (cx - ux * half, y, cz - uz * half), (cx + ux * half, y, cz + uz * half), (height or w.height) + 2 * grow, palette, name)

    def _roof(self, edges, kind, size, palette, wash):
        for e in edges:
            off = 0.13
            a, b = ((p[0] + e.out[0] * off, p[1] - 0.02, p[2] + e.out[1] * off) for p in (e.a, e.b))
            name = f"{kind} {e.a[0]:.1f} {e.a[2]:.1f}"
            self.quad(kind, a, b, size, palette, name)
            if wash and e.level:
                c, d = ((p[0] + e.out[0] * 0.05, p[1] - 0.12, p[2] + e.out[1] * 0.05) for p in (e.a, e.b))
                self.quad("wash", c, d, wash, palette, name)

    def hang(self, thing, palette, everywhere=False):
        """True when the home could carry the thing."""
        dice, home = self.dice, self.home
        if thing in ("eaves", "gable", "icicles"):
            level = [e for e in self.edges if e.level]
            sloped = [e for e in self.edges if not e.level]
            if thing == "gable":
                edges = sloped if everywhere else [e for e in sloped if self._faces(e.out)] or sloped
            else:
                edges = level if everywhere else [e for e in level if self._faces(e.out)]
            if thing in self.taken or not edges or ("eaves" in self.taken and thing == "icicles") or ("icicles" in self.taken and thing == "eaves"):
                return False
            size = 0.35 + 0.45 * dice("drop") if thing == "icicles" else (0.22, 0.34, 0.5)[int(3 * dice("step"))]
            self._roof(edges, "icicles" if thing == "icicles" else "string", size, palette, 1.1 if dice("wash") < 0.8 else 0)
        elif thing in ("door", "wreath", "path"):
            if not (door := self.door):
                return False
            if thing == "wreath":
                self._on_wall(door, thing, "wreath", palette, width=0.6, height=0.6, low=door.sill + 1.3)
            elif thing == "door":
                self._on_wall(door, thing, "frame", palette, grow=0.12, low=door.sill + 0.12)
            else:
                reach = min(6.0, (self.street[2] - 5) if self.street else 4.0)
                if reach < 2.5 or not self._faces(door.out) or (self.steps and not self.steps[1]):
                    return False
                start = self.steps[1] + 0.3 if self.steps else 0.7
                for side in (door.left, door.right):
                    ends = [(side[0] + door.out[0] * s, side[1] + door.out[1] * s) for s in (start, start + reach)]
                    if not self._clear(*ends[1]):
                        return False
                    a, b = ((x, self.town.ground(x, z) + 0.32, z) for x, z in ends)
                    self.quad("string", a, b, 1.1, palette, "path")
        elif thing == "garden-tree":
            return self._garden(palette)
        elif thing == "balcony":
            rows = self.open_balconies() if home.balconies else []
            if not rows:
                return False
            self.on_balcony(rows[int(dice("balcony") * len(rows))], palette)
        elif thing == "window-frames":
            rows = [w for w in self.windows if w not in self.taken][: 6 if everywhere else 2]
            for w in rows:
                self._on_wall(w, "frame", "frame", palette, grow=0.1)
            return bool(rows)
        else:
            rows = [w for w in self.windows if w not in self.taken and w.height > 0.6 and math.dist(w.left, w.right) > 0.5]
            if not rows:
                return False
            want = 1 + int(dice(thing + " count") * (4 if everywhere else 1.7))
            start = int(dice(thing) * len(rows))
            for w in [rows[(start + k * 2) % len(rows)] for k in range(min(want, (len(rows) + 1) // 2))]:
                self.in_window(w, thing, palette)
        self.taken.add(thing)
        return True

    def open_balconies(self):
        return [b for b in self.town.balconies(self.index, self.home) if self._open(b.rails[0])]

    def on_balcony(self, balcony, palette, things=DEFAULTS["things"]):
        """A garland or lights in swags along the rail, a straight string, icicles under it or a little tree on the floor. Where the town asks
        for modest things only, `things` without icicles or garden trees leaves those out here too."""
        front, *others = balcony.rails
        name = f"balcony {front.left[0]:.1f} {front.left[1]:.1f} {front.top:.1f}"
        roll, style = self.dice(name), self.dice(name + " style")
        kind = "garland" if roll < 0.42 else "icicles" if roll < 0.6 else "string" if roll < 0.78 else "swags"
        if kind == "icicles" and not things.get("icicles"):
            kind = "string"
        if self.home.balconies:                            # the game's own panel blocks have a plain board for a rail
            kind, style = "garland" if roll < 0.6 else "string", 0.5
        if balcony.spot and things.get("garden-tree") and (tree := self.dice(name + " tree")) < 0.24:
            # Behind a board it stands on something, and nothing green shows in the gap between the board and the floor.
            (x, z), foot = balcony.spot, balcony.floor + (0 if front.open else 0.35)
            tall = min(balcony.floor + 1.65, front.top + (0.3 if front.open else 0.5) + 0.25 * style) - foot
            wide = math.dist(front.left, front.right)
            dx, dz = (0.33 * tall * (front.right[k] - front.left[k]) / wide for k in (0, 1))
            self.quad("small-tree", (x - dx, foot, z - dz), (x + dx, foot, z + dz), tall, palette, name + " fir")
            self.balconies["tree"] += 1
            if tree < 0.08 and front.open:
                return
        around = self.dice(name + " sides") < 0.75
        for k, rail in enumerate(balcony.rails):
            # The pieces between piers and the faces of a bay go together. The sides of a balcony follow its front, or stay bare.
            if k and not around and rail.out[0] * front.out[0] + rail.out[1] * front.out[1] < 0.5:
                continue
            how = kind if rail.hangs else "string"
            a, b = ((p[0] + rail.out[0] * rail.off, rail.top, p[1] + rail.out[1] * rail.off) for p in (rail.left, rail.right))
            named = name if not k else f"{name} {k}"
            size = {"garland": 0.24, "icicles": 0.3 + 0.18 * style, "swags": 0.2 + 0.08 * style}.get(how) or (0.16, 0.2, 0.26)[int(3 * style)]
            self.quad(how, a, b, size, palette, named)
        self.balconies[kind if front.hangs else "string"] += 1

    def in_window(self, w, thing, palette):
        self.taken.add(w)
        name, wide = f"{w.left[0]:.1f} {w.left[1]:.1f} {w.sill:.1f}", math.dist(w.left, w.right)
        if thing == "window-tree":
            tall = min(w.height * 0.82, 1.15)
            self._on_wall(w, name, "small-tree", palette, width=min(wide, tall * 0.72), height=tall, low=w.sill + 0.04)
        elif thing == "window-star":
            size = min(wide, w.height, 0.85)
            self._on_wall(w, name, "star", palette, width=size, height=size, low=w.sill + w.height * 0.56 - size / 2)
        else:
            size = min(wide * 0.92, 1.0)
            self._on_wall(w, name, "candles", palette, width=size, height=min(size * 0.62, w.height), low=w.sill + 0.03)

    def _clear(self, x, z, reach=0.8):
        spot = Point(x, z)
        around = spot.buffer(reach)
        return not any(self.town.polygons[i].intersects(around) for i in self.town.built.query(around)) and not any(
            self.town.blocked[i].contains(spot) for i in self.town.block_tree.query(spot))

    def _steps(self):
        """(outline on the ground, metres out from the door or None) of the steps at the door of an ordinary home, or None."""
        side = self.town.features[self.index]["properties"].get("fabric", {}).get("steps")
        if side not in ("out", "left", "right") or not self.home.doors or self.home.doors[0].sill < self.home.base:
            return None
        door = self.home.doors[0]
        made = flight(tuple((p + q) / 2 for p, q in zip(door.left, door.right)), door.out, side, self.home.base, self.town.ground)
        return made and (made[0], LANDING_M + (made[1] - 1) * TREAD_M if side == "out" else None)

    def _before_the_door(self, x, z, radius):
        if self.steps and self.steps[0].distance(Point(x, z)) < radius:
            return True
        if not (door := self.turned):
            return False
        x, z = x - (door.left[0] + door.right[0]) / 2, z - (door.left[1] + door.right[1]) / 2
        return x * door.out[0] + z * door.out[1] > 0 and abs(x * door.out[1] - z * door.out[0]) < DOOR_M / 2 + radius

    def _garden(self, palette):
        dice, town, home = self.dice, self.town, self.home
        near = town.tree_tree.query(home.polygon.buffer(7), predicate="intersects") if town.trees else ()
        # Lights on a tree that grows there all year. It must not stand closer to another home.
        for i in near:
            point, props = town.tree_points[i], town.trees[i]["properties"]
            tall, crown = props.get("height_m") or 0, props.get("crown_diameter_m") or 0
            if not (2.5 < tall < 9 and 1.2 < crown < 7) or dice("grown tree") > 0.6:
                continue
            around = [k for k in town.built.query(point.buffer(9)) if k != self.index]
            if any(town.polygons[k].distance(point) < home.polygon.distance(point) for k in around):
                continue
            # Strings from the trunk out along the branches: they are there in winter, when the leaves are not.
            y, twigs = town.ground(point.x, point.y), 7 + int(5 * dice("twigs"))
            for k in range(twigs):
                turn, rise = 2.4 * k + 6.28 * dice("turn"), (k + 0.5) / twigs
                reach = crown * 0.42 * math.sqrt(max(0.05, 1 - (2 * rise - 0.8) ** 2 / 1.6)) * (0.75 + 0.3 * dice(f"twig {k}"))
                self.quad("string", (point.x, y + tall * (0.3 + 0.35 * rise), point.y),
                          (point.x + reach * math.cos(turn), y + tall * (0.42 + 0.53 * rise), point.y + reach * math.sin(turn)), 0.28, palette, f"twig {k}")
            return True
        x0, z0 = home.polygon.centroid.x, home.polygon.centroid.y
        out = self.street or (*(self.door.out if self.door else (0, 1)), 20)
        for k in range(8):
            side = (dice(f"side {k}") - 0.5) * 2.4
            angle = math.atan2(out[1], out[0]) + side
            ray = LineString([(x0, z0), (x0 + 60 * math.cos(angle), z0 + 60 * math.sin(angle))])
            hit = ray.intersection(home.polygon.exterior)
            if hit.is_empty:
                continue
            away = max(Point(x0, z0).distance(Point(p)) for g in get_parts(hit) for p in g.coords) + 1.7 + 1.8 * dice(f"away {k}")
            x, z = x0 + away * math.cos(angle), z0 + away * math.sin(angle)
            bush = dice("bush") < 0.35
            tall = 0.8 + 0.5 * dice("tall") if bush else 1.5 + 1.7 * dice("tall") ** 1.5
            if self._clear(x, z, tall * 0.45 + 0.3) and not self._before_the_door(x, z, tall * 0.4):
                self.tree("bush" if bush else "fir", (x, town.ground(x, z), z), tall, tall * (0.62 if bush else 0.36), palette)
                return True
        return False

    def tree(self, kind, foot, tall, radius, palette):
        top = (foot[0], foot[1] + tall, foot[2])
        roll = int(256 * self.dice("tree"))
        self.trees.append((kind, foot, top, palette, min(radius, 2.55), roll))
        self.rows.append(("halo", foot, top, palette, min(radius * 1.5, 2.55), roll))


def first_choice(dice, rules):
    """(how much, first thing, palette) of a home before it looks at its neighbours; None for a home without lights."""
    if dice("lights") >= rules["share"]:
        return None
    much = dice("much")
    return "lavish" if much < rules["lavish"] else "some" if much < rules["lavish"] + 0.3 else "one", dice.pick("thing", rules["things"]), dice.pick("palette", rules["palettes"])


def decorate_home(town, index, home, dice, rules, neighbours):
    """The rows of one home. `neighbours`: the first choices of the homes next to it that come earlier by their id."""
    much, thing, palette = first_choice(dice, rules)
    # Two homes side by side do not get the same thing in the same colours. The comparison uses first choices only, so a new
    # building changes its own neighbours and nothing further down the street.
    for k in range(4):
        if (thing, palette) not in neighbours:
            break
        thing, palette = dice.pick(f"thing again {k}", rules["things"]), dice.pick(f"palette again {k}", rules["palettes"])
    d = Decorator(town, index, home, dice)
    if much == "lavish":
        for name in ("eaves" if dice("wild") < 0.6 else "icicles", "gable", "garden-tree", "door", "window-frames" if dice("wild frames") < 0.4 else "window-star", "path", "wreath"):
            if rules["things"].get(name):
                other = dice.pick("second palette", rules["palettes"]) if name in ("garden-tree", "window-frames") else palette
                d.hang(name, other, everywhere=name != "window-star")
        decorate_balconies(d, much, palette, rules)
        return d
    left, done = dict(rules["things"]), 0
    for k in range(len(left)):
        if not thing:
            break
        # Lights of the roof edge are one decision: the second thing goes elsewhere.
        done += d.hang(thing, palette)
        if done == (2 if much == "some" else 1):
            break
        for name in (("eaves", "icicles", "gable") if done and thing in ("eaves", "icicles", "gable") else (thing,)):
            left.pop(name, None)
        thing = dice.pick(f"next {k}", left)
    decorate_balconies(d, much, palette, rules)
    return d


def decorate_balconies(d, much, palette, rules):
    """A modelled home with lights may have some on a balcony too. The question is its own and changes nothing else on the home."""
    things, dice = rules["things"], d.dice
    weight, others = things.get("balcony", 0), [w for name, w in things.items() if w > 0 and name != "balcony"]
    # As likely as the balcony is against one other thing of common weight.
    if d.home.id not in d.town.models or not weight or much != "lavish" and dice("on the balcony") >= weight / (weight + (sum(others) / len(others) if others else 0)):
        return
    rows = d.open_balconies()
    if much != "lavish":
        rows = sorted([b for b in rows if d._faces(b.rails[0].out)] or rows, key=lambda b: dice(f"balcony of {b.rails[0].left[0]:.1f} {b.rails[0].left[1]:.1f} {b.rails[0].top:.1f}"))
        rows = rows[: 2 if much == "some" and dice("two balconies") < 0.4 else 1]
    for b in rows:
        d.on_balcony(b, palette, things)


def decorate_flats(town, index, home, dice, rules):
    """A block of flats: a few windows, each with a will of its own. Never the façade."""
    d = Decorator(town, index, home, dice)
    inside = {name: weight for name, weight in rules["things"].items() if name in INSIDE}
    windows = [w for w in home.windows if d._open(w)]
    if not inside or not windows or dice("lights") >= max(rules["share"], 0.6):
        return d
    order = lambda w: dice(f"flat {w.left[0]:.1f} {w.left[1]:.1f} {w.sill:.1f}")
    if inside.pop("balcony", 0):
        # Each flat asks for itself, so one block has five and the next one none. Lights on a balcony are more common than in a window.
        asked = lambda b: dice(f"flat {b.rails[0].left[0]:.1f} {b.rails[0].left[1]:.1f} {b.rails[0].top:.1f}")  # noqa: E731
        rows = sorted(d.open_balconies(), key=asked)
        # The game's own panel blocks, whose balconies stand in regular rows, always have their share.
        least = min(8, round(len(rows) * rules["flats_share"] * 3)) if home.balconies else 0
        for b in [b for k, b in enumerate(rows) if k < least or asked(b) < 3 * rules["flats_share"]][:MOST_BALCONIES]:
            d.on_balcony(b, dice.pick(f"balcony palette {asked(b)}", rules["palettes"]), rules["things"])
    for w in sorted(windows, key=order)[: min(MOST_WINDOWS, max(1, round(len(windows) * rules["flats_share"])))] if inside else ():
        name = f"{w.left[0]:.1f} {w.left[1]:.1f} {w.sill:.1f}"
        d.in_window(w, dice.pick("flat thing " + name, inside), dice.pick("flat palette " + name, rules["palettes"]))
    return d


def rules_of(record, where, inherited=None):
    from .decorations import fields, number

    fields(record, where, optional=(*DEFAULTS, "recipes", "polygon", "note"))
    rules = {**(inherited or DEFAULTS), **{k: v for k, v in record.items() if k not in ("polygon", "note")}}
    for key in ("share", "lavish", "flats_share"):
        if number(rules[key], f"{key} of {where}", 0) > 1:
            raise ValueError(f"{key} of {where} is a share between 0 and 1")
    for key, known in (("things", {**OUTSIDE, **INSIDE}), ("palettes", PALETTES)):
        if unknown := sorted(set(rules[key]) - set(known)):
            raise ValueError(f"{where} has unknown {key}: {', '.join(unknown)}. Choose from {', '.join(known)}")
        for name, weight in rules[key].items():
            number(weight, f"{name} of {where}", 0)
    if not any(rules["palettes"].values()):
        raise ValueError(f"{where} needs a palette")
    return rules


def compile_homes(spec, scene, recipes=None, where="The homes"):
    """(index for the group's file, [bytes of each cell], report)."""
    from .decorations import fields

    fields(spec, where, optional=("seed", "neighbourhoods", "without", *DEFAULTS, "recipes", "note"))
    base = rules_of({k: v for k, v in spec.items() if k not in ("seed", "neighbourhoods", "without")}, where)
    town, seed = Town(scene, recipes), str(spec.get("seed", "homes"))
    zones = []
    for k, row in enumerate(spec.get("neighbourhoods", ())):
        named = f"Neighbourhood {k} of {where}"
        fields(row, named, ("polygon",), (*DEFAULTS, "recipes", "note"))
        zones.append((Polygon([town.frame.project(*p) for p in row["polygon"]]), rules_of(row, named, base)))
    without = set(spec.get("without", ()))
    picked = {}
    for index, feature in enumerate(town.features):
        spot = town.polygons[index].representative_point()
        rules = next((r for zone, r in zones if zone.covers(spot)), base)
        if feature["id"] not in without and town.is_home(feature, rules):
            picked[index] = rules, Dice(seed, feature["id"])
    first = {i: first_choice(dice, rules) for i, (rules, dice) in picked.items()}
    palettes = list(PALETTES)
    cells, report = defaultdict(lambda: ([], [])), Counter()
    for index, (rules, dice) in picked.items():
        report["homes"] += 1
        if first[index] is None and not town.is_flats(index):
            continue
        if not (home := town.home(index)):
            continue
        if home.flats:
            d = decorate_flats(town, index, home, dice, rules)
        elif first[index]:
            around = town.built.query(town.polygons[index].buffer(18), predicate="intersects")
            earlier = {first[i][1:] for i in around if i != index and first.get(i) and town.features[i]["id"] < home.id}
            d = decorate_home(town, index, home, dice, rules, earlier)
        else:
            continue
        if d.rows:
            report["flats" if home.flats else "houses"] += 1
            for row in d.rows:
                report[row[0]] += 1
            for kind, count in d.balconies.items():
                report[f"balcony {kind} on {'flats' if home.flats else 'houses'}"] += count
            report["homes with a lit balcony"] += bool(d.balconies)
            spot = home.polygon.representative_point()
            quads, trees = cells[round(spot.x / CELL_M), round(spot.y / CELL_M)]
            quads += d.rows
            trees += d.trees
    rows, files = [], []
    for (cx, cz), (quads, trees) in sorted(cells.items()):
        x0, z0 = cx * CELL_M, cz * CELL_M      # the middle one is around the middle of the scene
        # In steps, so that a new house does not move the others' numbers.
        y0 = 50 * round(sum(row[1][1] for row in quads) / len(quads) / 50)

        def pack(row):
            kind, a, b, palette, size, roll = row
            at = [round(v / UNIT_M) for p in (a, b) for v in (p[0] - x0, p[1] - y0, p[2] - z0)]
            return ROW.pack(*at, CODE[kind], palettes.index(palette), max(1, min(255, round(100 * size))), roll)

        quads.sort(key=lambda row: (row[0] not in FAR, row[0] != "wash"))
        far = sum(row[0] in FAR for row in quads)
        ys = [p[1] for row in quads for p in row[1:3]]
        lon, lat = town.frame.unproject(x0, z0)
        rows.append(dict(at=[round(lon, 8), round(lat, 8)], y=y0, low=round(min(ys) - 3, 1), high=round(max(ys) + 3, 1),
                         trees=len(trees), far=far, wash=sum(row[0] == "wash" for row in quads), rows=len(quads)))
        files.append(b"".join(map(pack, trees + quads)))
    index = dict(version=1, status="Synthetic", cell_m=CELL_M, palettes=[PALETTES[name] for name in palettes], cells=rows)
    return index, files, dict(report)
