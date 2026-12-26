"""Windows, doors, bands and boards lie on the wall they belong to (round forty-four). They were laid along the straight front line of the smallest rectangle round the
house; where the outline is not quite a rectangle the wall stands up to half a metre farther in, or runs off at a slant, and they hung before it in the air.

A plate that hangs so is laid along the wall behind it, at the same height and place and just as proud of it. Rails, posts, awnings, the glazing of balconies and beams over
an open porch are meant to stand free and stay."""
import math

from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HANGS, FREE = .24, .62                                           # metres before the wall: less is hardly seen, more is a porch or a balcony


# Houses where the measured gap was looked at and is a fault: (from, to) in metres before the wall. Of 382 houses with such a gap only these had one that shows; the rest
# are frames, awnings, porches and glazed balconies.
LAID = {
    "1191273973": (.24, 1.3),                                     # Klubowa 1A: the door stood a metre before the wall
    "229426003": (.24, 1.0),                                      # Portowa 1: the gate of the garage
    "247405255": (.24, 1.75),                                     # Szpitalna 2: the panel beside the door
    "439564940": (.24, .7),                                       # Kalinowa 6
    "440237311": (.24, 1.75),                                     # Wrzosowa 9
    "439594920": (.24, .7),                                       # Sluzowa 4
    "1106005735": (.24, 1.3),                                     # Borki: the door in the recess
    "440049597": (.24, .7),                                       # Wspolna 12
    "1495462495": (.24, .7),                                      # the new house off Rajgrodzka
    "440050021": (.08, .62),                                      # the yacht yard: a front of 56 m that runs off its frame by 40 cm
    "440049857": (.08, .62),                                      # Torfowa 2: 92 m, the same
    "439564690": (.08, .62),                                      # the bakery at Wypusty 9
    "439564957": (.08, .62),                                      # the long house off Lanowa 6
    "229425999": (.08, .62),                                      # the harbour office
}


def _box(r):
    return box(min(r[0], r[1]), min(r[2], r[3]), max(r[0], r[1]), max(r[2], r[3]))


def _solids(entry, plan):
    """What a plate can lie on: (ground shape, from, to) of the walls, the gables under the roofs and every thick block."""
    p, out = entry["params"], []
    if entry["recipe"] == "estate_block":
        if p.get("outline_m"):
            plan = unary_union([_box(r) for r in p["outline_m"]])
        out.append((plan, -9, p.get("base_m", 0)))
        for b in p["bodies"]:
            zone = plan.intersection(_box(b["rect_m"]))
            for n in p.get("niches") or []:
                zone = zone.difference(_box(n))
            out.append((zone, -9, b["height_m"]))
        roofs = p.get("roofs") or []
    else:
        if p.get("square"):
            plan = plan.envelope
        body = plan
        for a in p.get("annexes") or []:
            out.append((plan.intersection(_box(a["rect_m"])), -9, a["height_m"]))
            body = body.difference(_box(a["rect_m"]))
        out.append((body, -9, p["eave_m"]))
        roofs = (p.get("roof") or {}).get("parts") or []
    high = [(_box(r["rect_m"]) if "rect_m" in r else plan, r.get("eave_m", p.get("eave_m", 0)) - .5, r.get("ridge_m", 99)) for r in roofs]
    for b in p.get("blocks") or []:
        if "rect_m" not in b or b.get("shape") in ("bush", "cone") or b["to_m"] - b["from_m"] < .35:
            continue
        if b.get("shape") == "panel":
            if "line_m" in b and abs(b["reach_m"][1] - b["reach_m"][0]) >= .3:
                at, s = _line(b["line_m"]), [q[0] for q in b["outline_m"]]
                out.append((Polygon([at(min(s), b["reach_m"][0]), at(max(s), b["reach_m"][0]), at(max(s), b["reach_m"][1]), at(min(s), b["reach_m"][1])]).buffer(0), b["from_m"], b["to_m"]))
        elif b.get("shape") == "prism" and b.get("plan_m"):
            out.append((Polygon(b["plan_m"]).buffer(0), b["from_m"], b["to_m"]))
        elif min(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) > .3 or b.get("shape") in ("column", "sphere"):
            out.append((_box(b["rect_m"]), b["from_m"], b["to_m"]))
    return out, high


def _line(line):
    """The point s metres along a line and o metres out of it, as the engine draws a panel."""
    (at, ad), (bt, bd) = line
    n = math.hypot(bt - at, bd - ad)
    ut, ud = (bt - at) / n, (bd - ad) / n
    return lambda s, o: (at + ut * s + ud * o, ad + ud * s - ut * o)


def _plate(b):
    """The two ends of an upright plate in the middle of its thickness, or None."""
    if "rect_m" not in b:
        return None
    t0, t1, d0, d1 = b["rect_m"]
    if b.get("shape", "box") == "box":
        if min(t1 - t0, d1 - d0) > .2 or b["to_m"] - b["from_m"] < .02:
            return None
        return ((t0, (d0 + d1) / 2), (t1, (d0 + d1) / 2)) if t1 - t0 >= d1 - d0 else (((t0 + t1) / 2, d0), ((t0 + t1) / 2, d1))
    if b.get("shape") == "panel" and "line_m" in b and "outline_m" in b and "reach_m" in b and abs(b["reach_m"][1] - b["reach_m"][0]) <= .2:
        at, s = _line(b["line_m"]), [q[0] for q in b["outline_m"]]
        middle = sum(b["reach_m"]) / 2
        return at(min(s), middle), at(max(s), middle)
    return None


class _Walls:
    def __init__(self, entry, plan):
        self.solids, self.high = _solids(entry, plan)
        self.cache = {}

    def at(self, y):
        """The walls at one height, and what else might carry a plate there (a gable under a roof)."""
        key = round(y, 1)
        if key not in self.cache:
            shape = unary_union([s for s, low, high in self.solids if low <= y <= high and not s.is_empty])
            self.cache[key] = shape, unary_union([shape, *(s for s, low, high in self.high if low <= y <= high)])
        return self.cache[key]


def _edges(shape):
    for poly in getattr(shape, "geoms", [shape]):
        if poly.geom_type == "Polygon" and poly.area > 3:
            ring = list(Polygon(poly.exterior).simplify(.04).exterior.coords)
            sign = 1 if Polygon(ring).exterior.is_ccw else -1    # with t to the right and d upwards the outside is right of a counter-clockwise ring
            yield from ((a, b) if sign > 0 else (b, a) for a, b in zip(ring, ring[1:]) if math.dist(a, b) > .5)


def _wall(ends, shape):
    """The wall a hanging plate belongs to: the nearest one that looks the same way and that the plate does not run past."""
    (a, b), best = ends, None
    long, mid = math.dist(a, b), ((ends[0][0] + ends[1][0]) / 2, (ends[0][1] + ends[1][1]) / 2)
    for p, q in _edges(shape):
        n = math.dist(p, q)
        u = (q[0] - p[0]) / n, (q[1] - p[1]) / n
        if abs((b[0] - a[0]) * u[0] + (b[1] - a[1]) * u[1]) < .9 * long:
            continue
        s0, s1 = sorted((v[0] - p[0]) * u[0] + (v[1] - p[1]) * u[1] for v in (a, b))
        out = (mid[0] - p[0]) * u[1] - (mid[1] - p[1]) * u[0]
        if out > .05 and s0 > -.25 and s1 < n + .25 and (best is None or out < best[0]):
            best = out, (p, q), max(0.0, s0), min(n, s1)
    return best


def settle(entry, plan, hangs=HANGS, free=FREE):
    """Returns how many plates were laid on their wall. `plan` is the outline in the frame of the entry."""
    blocks = entry["params"].get("blocks") or []
    walls, found = _Walls(entry, plan), {}
    t_min, d_min, t_max, d_max = plan.bounds
    sides = [((t_min, d_min), (t_max, d_min)), ((t_max, d_min), (t_max, d_max)), ((t_max, d_max), (t_min, d_max)), ((t_min, d_max), (t_min, d_min))]
    for k, b in enumerate(blocks):
        ends = _plate(b)
        if not ends or math.dist(*ends) < .45 or b["to_m"] - b["from_m"] < .45 or b["to_m"] < 1.5:
            continue
        wall, any_ = walls.at((b["from_m"] + b["to_m"]) / 2)
        if wall.is_empty:
            continue
        points = [Point(ends[0][0] + (ends[1][0] - ends[0][0]) * u, ends[0][1] + (ends[1][1] - ends[0][1]) * u) for u in (.05, .5, .95)]
        gaps = [any_.distance(q) for q in points]
        if not hangs < max(gaps) < free or sorted(gaps)[1] < hangs / 2:
            continue
        side = next((s for s in sides if all(LineString(s).distance(q) < .16 for q in points)), None)
        if side and (at := _wall(ends, wall)) and at[0] < free:
            found[k] = side, at[1]
    if not found:
        return 0
    # the smaller parts of the same window: its bars, frame, sill and shutters go with it
    for k, b in enumerate(blocks):
        ends = _plate(b)
        if k in found or not ends or b["from_m"] < -.05 and b["to_m"] < .3:
            continue
        for j in list(found):
            o = blocks[j]
            side, edge = found[j]
            if all(LineString(side).distance(Point(q)) < .24 for q in ends) and b["from_m"] > o["from_m"] - .3 and b["to_m"] < o["to_m"] + .3 and _overlap(ends, _plate(o)):
                found[k] = side, edge
                break
    for k, (side, edge) in found.items():
        _lay(blocks[k], side, edge)
    return len(found)


def _overlap(a, b):
    (s0, s1), (o0, o1) = (sorted(q[0] + q[1] for q in ends) for ends in (a, b))
    return s0 > o0 - .3 and s1 < o1 + .3


def _lay(b, side, edge):
    """Turn a plate that lies along the frame into one along the wall, keeping its place, its height and its reach from the line."""
    (p, q), n = edge, math.dist(*edge)
    u = (q[0] - p[0]) / n, (q[1] - p[1]) / n
    along = lambda v: (v[0] - p[0]) * u[0] + (v[1] - p[1]) * u[1]  # noqa: E731
    f, m = side, math.dist(*side)
    out = (f[1][1] - f[0][1]) / m, -(f[1][0] - f[0][0]) / m       # outwards from the side of the frame
    reach = lambda v: (v[0] - f[0][0]) * out[0] + (v[1] - f[0][1]) * out[1]  # noqa: E731
    if b.get("shape") == "panel":
        at = _line(b["line_m"])
        outline = [[round(along(at(s, 0)), 3), y] for s, y in b["outline_m"]]
        near, far = sorted(reach(at(b["outline_m"][0][0], o)) for o in b["reach_m"])
    else:
        t0, t1, d0, d1 = b["rect_m"]
        corners = [(t0, d0), (t1, d0), (t1, d1), (t0, d1)]
        s = [along(v) for v in corners]
        middle = min(s) + max(s)
        half = max(t1 - t0, d1 - d0) / 2
        s0, s1 = round(middle / 2 - half, 3), round(middle / 2 + half, 3)
        outline = [[s0, b["from_m"]], [s1, b["from_m"]], [s1, b["to_m"]], [s0, b["to_m"]]]
        near, far = min(map(reach, corners)), max(map(reach, corners))
    b.update(shape="panel", line_m=[[round(v, 4) for v in p], [round(v, 4) for v in q]], outline_m=outline, reach_m=[round(near, 4), round(far, 4)])
    at, s = _line(b["line_m"]), [v[0] for v in outline]
    c = [at(v, o) for v in (min(s), max(s)) for o in b["reach_m"]]
    b["rect_m"] = [round(v, 3) for v in (min(v[0] for v in c), max(v[0] for v in c), min(v[1] for v in c), max(v[1] for v in c))]


def apply(entries, town, frame, which=None):
    laid, houses = 0, 0
    for e in entries:
        free = (LAID if which is None else which).get(e["target"].removeprefix("building-").removeprefix("osm-way-"))
        if free is None or e["recipe"] not in ("town_house", "estate_block") or e["target"] not in town.at or not e["params"].get("blocks") or e["params"].get("front_at", "front") not in (e.get("anchors") or {}):
            continue
        plan = town.plans[town.at[e["target"]]]
        f = frame(plan, e)
        local = Polygon([((x - f.o[0]) * f.t[0] + (y - f.o[1]) * f.t[1], (x - f.o[0]) * f.n[0] + (y - f.o[1]) * f.n[1]) for x, y in plan.exterior.coords]).buffer(0)
        if n := settle(e, local, *free):
            laid, houses = laid + n, houses + 1
    return laid, houses
