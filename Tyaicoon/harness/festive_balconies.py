# SPDX-License-Identifier: GPL-3.0-or-later
"""The balconies and loggias of a hand-modelled building, read from its own triangles (harness/festive_homes.py).

Recipes draw a balcony in many ways: as a balcony, or as loose blocks for its slab, bars, boards and piers. What they share is a
narrow level edge, a hand's breadth thick at most, about a metre over a floor that ends under it, with open air above and in
front and the wall of the house behind. The edge is cut where a pier, a partition or a box of flowers stands in the way."""

import math
from collections import defaultdict, namedtuple

import numpy as np
from shapely import union_all
from shapely.geometry import Polygon

LOWEST_FLOOR_M = 1.9                # a terrace or a porch on the ground has no balcony
RAIL_M = (0.7, 1.4)                 # the top of a rail over its floor
THIN_M = 0.36                       # the widest top of a parapet
FRONT_M, SIDE_M = 1.2, 0.6          # the shortest front and side worth a garland
LANDING_M = 2.4, 2.5                # below this height a front shorter than this is the landing of a flight of steps
DEEP_M = (0.5, 4.2)                 # from the rail to the wall: less is a grille in front of a window, more a roof

# One free stretch of a rail, from left to right as seen from outside: ends (x, z), height of its top, unit normal, how far the
# lights hang before it, whether something may hang down in front of it (a box of flowers leaves room for a string only) and
# whether one sees through it.
Rail = namedtuple("Rail", "left right top out off hangs open", defaults=(True,))
# `rails`: the front first, then the sides that meet it. `spot`: a place for a little tree on the floor, or None.
Balcony = namedtuple("Balcony", "rails floor spot")

_BOX = [(0, 1, 2), (0, 2, 3), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)]


def _prism(ring, low, high):
    n = len(ring)
    v = [(x, y, z) for y in (low, high) for x, z in ring]
    walls = [t for i in range(n) for t in ((i, (i + 1) % n, n + (i + 1) % n), (i, n + (i + 1) % n, n + i))]
    return np.array([[v[i] for i in t] for t in walls + [(k, i, i + 1) for k, top in ((0, 0), (n, n)) for i in range(top + 1, top + n - 1)]])


def _triangles(parts):
    """All faces of a model as an array of (triangle, corner, axis), and the thin level tops among them as polygons by height."""
    out, tops = [np.empty((0, 3, 3))], defaultdict(list)
    for part in parts:
        kind = part.get("kind")
        if kind == "mesh":
            v = np.asarray(part["vertices"], dtype=float)
            faces = np.asarray(part["faces"], dtype=int)
            t = v[faces]
            level = np.ptp(t[:, :, 1], axis=1) < 0.005
            for group in _touching(faces[level]):
                _top(tops, [t2[:, ::2] for t2 in v[group]], float(v[group[0][0]][1]))
        elif kind == "box":
            (x, y, z), (w, h, d), yaw = part["center"], part["size"], part.get("yaw", 0)
            c, s = math.cos(yaw), math.sin(yaw)
            ring = [(x + a * w / 2 * c + b * d / 2 * s, z - a * w / 2 * s + b * d / 2 * c) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            t = _prism(ring, y - h / 2, y + h / 2)
            _top(tops, [np.array(ring)], y + h / 2)
        elif kind == "beam":
            a, b, r = np.array(part["start"], dtype=float), np.array(part["end"], dtype=float), part["radius"]
            flat = math.hypot(b[0] - a[0], b[2] - a[2])
            if flat < 1e-3 or abs(a[1] - b[1]) > 0.02 * flat:
                x, z = a[0], a[2]
                if flat < 0.05:
                    t = _prism([(x - r, z - r), (x + r, z - r), (x + r, z + r), (x - r, z + r)], min(a[1], b[1]), max(a[1], b[1]))
                else:
                    n = np.array([-(b[2] - a[2]), 0, b[0] - a[0]]) / flat * r
                    t = np.array([[a - n, b - n, b + n], [a - n, b + n, a + n]])
            else:
                n = np.array([-(b[2] - a[2]), b[0] - a[0]]) / flat * r
                ring = [a[::2] - n, b[::2] - n, b[::2] + n, a[::2] + n]
                t = _prism([tuple(p) for p in ring], a[1] - r, a[1] + r)
                _top(tops, [np.array(ring)], a[1] + r)
        elif kind in ("cylinder", "sphere"):
            (x, y, z) = part["center"]
            wide, deep, high = (part["size"][0], part["size"][2], part["size"][1]) if kind == "sphere" else (
                2 * max(part["top"], part["bottom"]), 2 * max(part["top"], part["bottom"]), part["height"])
            t = _prism([(x + wide / 2 * math.cos(k * math.pi / 4), z + deep / 2 * math.sin(k * math.pi / 4)) for k in range(8)], y - high / 2, y + high / 2)
        else:
            continue
        out.append(t)
    return np.concatenate(out), tops


def _touching(faces):
    """Triangles grouped by the corners they share."""
    parent = {}

    def root(i):
        while parent.setdefault(i, i) != i:
            parent[i] = i = parent[parent[i]]
        return i

    rows = faces.tolist()
    for a, b, c in rows:
        parent[root(b)] = root(a)
        parent[root(c)] = root(a)
    groups = defaultdict(list)
    for face in rows:
        groups[root(face[0])].append(face)
    return list(groups.values())


def _top(tops, rings, height):
    if height < LOWEST_FLOOR_M + RAIL_M[0]:
        return
    points = np.concatenate(rings)
    if np.ptp(points[:, 0]) + np.ptp(points[:, 1]) < 0.12:
        return
    plan = [p for p in map(Polygon, rings) if p.area > 1e-6]
    if plan:
        plan = plan[0] if len(plan) == 1 else union_all(plan, grid_size=0.001)
        if 2 * plan.area < THIN_M * plan.length:
            tops[round(height * 50)].append(plan)


def _clip(points, axis, limit, sign):
    """The part of a polygon where sign * (axis - limit) >= 0."""
    out = []
    for p, q in zip(points, points[1:] + points[:1]):
        a, b = sign * (p[axis] - limit), sign * (q[axis] - limit)
        if a >= 0:
            out.append(p)
        if (a > 0 > b) or (a < 0 < b):
            k = a / (a - b)
            out.append(tuple(p[i] + k * (q[i] - p[i]) for i in range(3)))
    return out


class _Around:
    """The triangles near one edge in its own axes: along it, up from its top, out of the balcony."""

    def __init__(self, triangles, low, high, a, b, top, out):
        self.length = math.dist(a, b)
        u = ((b[0] - a[0]) / self.length, (b[1] - a[1]) / self.length)
        reach = DEEP_M[1] + 0.3
        near = (low[:, 0] < max(a[0], b[0]) + reach) & (high[:, 0] > min(a[0], b[0]) - reach) & (low[:, 2] < max(a[1], b[1]) + reach) & (
            high[:, 2] > min(a[1], b[1]) - reach) & (low[:, 1] < top + 1) & (high[:, 1] > top - 1.6)
        t = triangles[near]
        x, z = t[:, :, 0] - a[0], t[:, :, 2] - a[1]
        self.t = np.stack([x * u[0] + z * u[1], t[:, :, 1] - top, x * out[0] + z * out[1]], axis=2)
        self.low, self.high = self.t.min(axis=1), self.t.max(axis=1)
        n = np.cross(self.t[:, 1] - self.t[:, 0], self.t[:, 2] - self.t[:, 0])
        self.upright = np.abs(n[:, 1]) < 0.3 * np.linalg.norm(n, axis=1)

    def inside(self, up, out, along=None, level=None, upright=False):
        """The pieces of the triangles in a box given by its limits upward, outward and along the edge."""
        limits = (along or (0, self.length), up, out)
        near = np.all([(self.low[:, k] < limits[k][1]) & (self.high[:, k] > limits[k][0]) for k in range(3)], axis=0)
        if level is not None:
            near &= (self.high[:, 1] - self.low[:, 1] < 0.03) == level
        if upright:
            near &= self.upright
        for t in self.t[near]:
            points = [tuple(p) for p in t]
            for k in range(3):
                for limit, sign in ((limits[k][0], 1), (limits[k][1], -1)):
                    points = _clip(points, k, limit, sign) if points else points
            if points:
                yield points

    def taken(self, up, out, level=None):
        """[(from, to)] along the edge where something is in the box."""
        return _merged((min(p[0] for p in piece), max(p[0] for p in piece)) for piece in self.inside(up, out, level=level))


def _merged(rows, gap=0.02):
    out = []
    for a, b in sorted(rows):
        if out and a <= out[-1][1] + gap:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def _free(taken, a, b, spare=0.03):
    """What is left of a-b."""
    out, at = [], a
    for low, high in taken:
        if low - spare > at:
            out.append((at, min(b, low - spare)))
        at = max(at, high + spare)
    return [(p, q) for p, q in [*out, (at, b)] if q > p]


def _covered(rows, a, b):
    return sum(max(0, min(b, q) - max(a, p)) for p, q in rows) / (b - a)


def _edges(tops):
    """((start, end), height, outward normal, thickness) of the long edges of the thin tops, pieces of one rail joined."""
    for height, plans in tops.items():
        near = plans + tops.get(height + 1, [])      # two rails of one balcony may differ by a rounding
        plan = union_all([p.buffer(0.012, join_style="mitre") for p in near], grid_size=0.001).buffer(-0.012, join_style="mitre")
        for polygon in getattr(plan, "geoms", [plan]):
            if polygon.is_empty or polygon.geom_type != "Polygon":
                continue
            polygon = polygon.simplify(0.012)
            thick = 2 * polygon.area / polygon.length
            for k, ring in enumerate((polygon.exterior, *polygon.interiors)):
                points = list(ring.coords)
                area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(points, points[1:]))
                turn = (1 if area > 0 else -1) * (-1 if k else 1)
                for a, b in zip(points, points[1:]):
                    size = math.dist(a, b)
                    if size > 0.35:
                        # Left to right as seen from outside, where east is x and south is z.
                        out = (turn * (b[1] - a[1]) / size, -turn * (b[0] - a[0]) / size)
                        yield (a, b) if (b[0] - a[0]) * out[1] - (b[1] - a[1]) * out[0] > 0 else (b, a), height / 50, out, thick


def _runs(triangles, low, high, edge, top, out):
    """The free stretches of one edge that stand over the rim of a floor."""
    around = _Around(triangles, low, high, *edge, top, out)
    floors = defaultdict(list)
    for piece in around.inside((-RAIL_M[1], -RAIL_M[0]), (-0.36, -0.28), level=True):
        floors[round(piece[0][1] * 25)].append((min(p[0] for p in piece), max(p[0] for p in piece)))
    size = around.length
    floor = max((k for k, rows in floors.items() if _covered(_merged(rows), 0, size) > 0.6), default=None)
    if floor is None or top + floor / 25 < LOWEST_FLOOR_M:
        return
    under = _merged(floors[floor])
    floor = floor / 25
    if _covered(around.taken((-RAIL_M[1] - 0.2, -RAIL_M[0] + 0.2), (0.3, 0.42), level=True), 0, size) > 0.3:
        return                                       # the floor goes on: this is the inner side, or a parapet on a terrace
    air = around.taken((0.05, 0.62), (-0.1, 0.22))
    front = around.taken((-0.05, 0.09), (0.03, 0.2))
    below = around.taken((-0.42, 0.05), (0.13, 0.26))
    for a, b in _free(air, 0, size):
        if _covered(under, a, b) < 0.6:
            continue
        for p, q in _free(front, a, b):
            if q - p < 0.35:
                continue
            proud = [r[2] for piece in around.inside((-0.42, 0.04), (0.0, 0.13), along=(p, q)) for r in piece]
            line = [r[2] for piece in around.inside((-0.05, 0.06), (0.0, 0.13), along=(p, q)) for r in piece]
            hangs = _covered(below, p, q) < 0.02
            bars = _covered(around.taken((-0.55, -0.35), (-0.15, 0.05)), p, q)
            yield around, p, q, floor, max((proud if hangs else line), default=0) + 0.05, hangs, bars < 0.6


def _depth(around, a, b, floor):
    """Metres from the rail back to the wall of the house, or None."""
    found = []
    for share in (0.2, 0.5, 0.8):
        s = a + share * (b - a)
        hits = [max(p[2] for p in piece) for piece in around.inside((floor + 1.45, floor + 1.75), (-DEEP_M[1], -0.1), along=(s - 0.05, s + 0.05), upright=True)]
        found.append(-max(hits) if hits else None)
    found = [d for d in found if d is not None]
    return min(found) if len(found) > 1 else None


def _spot(around, a, b, floor, depth):
    """A corner of the floor with room for a little tree: along the edge and inward from it."""
    if depth < 0.95:
        return None
    for s in (a + 0.42, b - 0.42):
        if a <= s - 0.4 and s + 0.4 <= b and not any(True for _ in around.inside((floor + 0.06, floor + 1.75), (-0.8, -0.1), along=(s - 0.34, s + 0.34))):
            return s
    return None


def _joined(one, other):
    """Whether two free stretches belong to one balcony."""
    (r, _, _, around, (a, b), _, start, _), (q, *_, (c, d), _, begin, _) = one, other
    gap = min(math.dist(r.left, q.right), math.dist(r.right, q.left))
    if gap < 0.03:
        return True
    if gap > 0.45:
        return False
    if r.out[0] * q.out[0] + r.out[1] * q.out[1] > 0.94:
        # A post in line with the rail goes with the balcony, the end of a partition between two flats does not.
        if start != begin:
            return False
        between = (min(b, d) - 0.04, max(a, c) + 0.04)
        return not any(True for _ in around.inside((-0.5, 0.3), (-1.1, -0.45), along=between))
    # Round an outer corner. In the notch between two bays the flats part.
    middle = [(q.left[k] + q.right[k] - r.left[k] - r.right[k]) / 2 for k in (0, 1)]
    return middle[0] * r.out[0] + middle[1] * r.out[1] < 0


def _on_a_rail(run, runs):
    """Whether this is the top of something thick that stands on part of a longer and thinner rail, such as a box of flowers."""
    rail, around, thick = run[0], run[3], run[-1]
    middle = [(rail.left[k] + rail.right[k]) / 2 for k in (0, 1)]
    if thick < 0.15:
        return False
    return any(0.06 < rail.top - q.top < 0.6 and other.length > around.length + 0.5 and slim < 0.7 * thick
               and rail.out[0] * q.out[0] + rail.out[1] * q.out[1] > 0.94 and abs((middle[0] - q.left[0]) * q.out[0] + (middle[1] - q.left[1]) * q.out[1]) < 0.35
               and math.dist(middle, q.left) < other.length + 0.5 for q, _, _, other, _, _, _, slim in runs)


def _outer(rails):
    """Without the edges that lie behind another one: a cap on a board, the two sides of a thick rail."""
    front, *others = rails
    out = [front]
    for r in sorted(others, key=lambda r: -math.dist(r.left, r.right)):
        middle = [(r.left[k] + r.right[k]) / 2 for k in (0, 1)]
        if not any(r.out[0] * q.out[0] + r.out[1] * q.out[1] > 0.94 and _near(middle, q) < 0.35 for q in out):
            out.append(r)
    return out


def model_balconies(model):
    """[Balcony] in the metres of the model: x east, z south, heights over its origin."""
    triangles, tops = _triangles(model["parts"])
    if not tops:
        return []
    low, high = triangles.min(axis=1), triangles.max(axis=1)
    runs, flat = [], high[:, 1] - low[:, 1] < 0.03
    flat_low, flat_high = low[flat], high[flat]
    for edge, top, out, thick in _edges(tops):
        # Most narrow tops are sills and trims. Those with nothing level under their inner side need no closer look.
        x, z = ((edge[0][k] + edge[1][k]) / 2 - 0.32 * out[k] for k in (0, 1))
        if not np.any((flat_low[:, 1] < top - RAIL_M[0]) & (flat_high[:, 1] > top - RAIL_M[1]) & (flat_low[:, 0] < x + 0.1) & (flat_high[:, 0] > x - 0.1)
                      & (flat_low[:, 2] < z + 0.1) & (flat_high[:, 2] > z - 0.1)):
            continue
        for around, a, b, floor, off, hangs, bars in _runs(triangles, low, high, edge, top, out):
            u = [(edge[1][k] - edge[0][k]) / around.length for k in (0, 1)]
            left, right = ([edge[0][k] + u[k] * s for k in (0, 1)] for s in (a, b))
            depth = _depth(around, a, b, floor)
            runs.append((Rail(left, right, top, out, off, hangs, bars), floor, depth, around, (a, b), u, edge[0], thick))
    runs = [r for r in runs if not _on_a_rail(r, runs)]
    group = list(range(len(runs)))

    def root(i):
        while group[i] != i:
            i = group[i]
        return i

    for i, (r, floor, *_) in enumerate(runs):
        for j, (q, other, *_) in enumerate(runs[:i]):
            if abs(r.top - q.top) > 0.06 or abs(floor - other) > 0.1:
                continue
            if _joined(runs[i], runs[j]):
                group[root(i)] = root(j)
    together = defaultdict(list)
    for i in range(len(runs)):
        together[root(i)].append(runs[i])
    found = []
    for rows in together.values():
        fronts = [r for r in rows if r[2] and DEEP_M[0] <= r[2] <= DEEP_M[1]]
        front = max(fronts, key=lambda r: math.dist(r[0].left, r[0].right), default=None)
        if front is None:
            continue
        whole = sum(math.dist(r[0].left, r[0].right) for r in fronts if r[0].out[0] * front[0].out[0] + r[0].out[1] * front[0].out[1] > 0.8)
        if whole < (LANDING_M[1] if front[0].top + front[1] < LANDING_M[0] else FRONT_M):
            continue
        rail, floor, depth, around, (a, b), u, start, _ = front
        spot = _spot(around, a, b, floor, depth)
        if spot is not None:
            spot = tuple(start[k] + u[k] * spot - rail.out[k] * 0.45 for k in (0, 1))
        others = [r[0] for r in rows if r is not front and math.dist(r[0].left, r[0].right) >= (0.35 if r[2] else SIDE_M)]
        found.append(Balcony(_outer([rail, *others]), rail.top + floor, spot))
    # Two edges of one rail (a board and its cap) are one balcony: the edge that goes further round it, or else the upper one.
    kept, long = [], lambda b: round(sum(math.dist(r.left, r.right) for r in b.rails), 1)
    for b in sorted(found, key=lambda b: (-long(b), -b.rails[0].top, b.rails[0].left)):
        r = b.rails[0]
        middle = [(r.left[k] + r.right[k]) / 2 for k in (0, 1)]
        if not any(abs(o.rails[0].top - r.top) < 0.6 and _near(middle, o.rails[0]) < 0.4 for o in kept):
            kept.append(b)
    return sorted(kept, key=lambda b: (b.floor, b.rails[0].left))


def _near(p, rail):
    a, b = rail.left, rail.right
    size = math.dist(a, b)
    s = max(0, min(size, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / size))
    return math.dist(p, [a[k] + (b[k] - a[k]) * s / size for k in (0, 1)])
