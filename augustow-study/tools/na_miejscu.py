"""Everything a model carries stands where it can stand (round forty-four). Measured on the built scene: trees, hedges and fences that were laid out from one picture
ended on a mapped carriageway or in a neighbour's walls, conifers were drawn wider than any of them grows, and four houses lay across their own outline because their
frame starts at another side of it than their author thought.

The rules look at the map only and move no wall. The engine draws the front garden of a `town_house` back from the carriageway by itself; it does not do so for an
`estate_block`, nor beside a house on a corner."""
import json
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from shapely import STRtree
from shapely.affinity import rotate, translate
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parents[1]
sys.path.append(str(HERE.parent / "Tyaicoon"))
import zywoploty  # noqa: E402
from harness.street_space import CLASS_WIDTH, street_properties  # noqa: E402

LON, LAT = 22.98, 53.845
KX, KY = 111320 * math.cos(math.radians(LAT)), 111132

# Entries whose front is another side of the outline, or whose frame is turned against its smallest rectangle: found by laying the walls of every model on
# its outline in each possible frame, and confirmed by the surveyed heights. (degrees, front)
FRAMES = {
    "246137680": (-31.0, [22.9884164, 53.8359445]),              # Obrońców Westerplatte 15: 540 m2 of roof over open ground before, none after
    "1492635369": (0, [23.0398125, 53.8552277]),                 # the new block at Tartaczna: its three wings follow the outline
    "439564821": (-6.8, [22.9854013, 53.8319129]),               # Ruciana 8: its long wing lay across Miętowa
}

# The outline moved onto its walls (outlines.json) and another side came nearer to the anchor: the anchor goes along with the house.
CARRIED = {
    "439594877": [22.9989385, 53.8395362],  # Kozi Rynek 15
    "440236654": [22.9702700, 53.8525885],  # Borki: the new half of the pair, redrawn where it stands
    "439594685": [22.9993323, 53.8391786],  # Kozi Rynek 21
    "1223695373": [22.9293581, 53.8600881],  # the garages of the palace, Rajgrodzka 186
    "440522082": [23.003973, 53.8373654],                          # the white cottage with grey beams, Wiklinowa
}

SLENDER = ((6.0, .62), (0.0, .8))                                # height of a conifer from, widest crown as a share of its height


def spruce_width(high):
    """The widest crown seen on fifty photographs: .6 of the height for a grown spruce, .8 for a young silver one."""
    return next(share for low, share in SLENDER if high >= low) * high


class Town:
    def __init__(self, keep=()):
        """`keep`: outlines marked as absent that are wanted all the same."""
        root = ET.parse(HERE / "district.osm").getroot()
        nodes = {n.get("id"): ((float(n.get("lon")) - LON) * KX, (float(n.get("lat")) - LAT) * KY) for n in root.iter("node")}
        area, more = json.loads((HERE / "area.json").read_text()), json.loads((HERE / "outlines.json").read_text())
        absent = {k for k, v in area["building_overrides"].items() if v.get("absent") and k.rsplit("-", 1)[1] not in keep}
        self.ids, self.plans, roads, self.main = [], [], [], []
        for way in root.iter("way"):
            tags = {t.get("k"): t.get("v") for t in way.findall("tag")}
            line = [nodes[n.get("ref")] for n in way.findall("nd") if n.get("ref") in nodes]
            name = f"building-osm-way-{way.get('id')}"
            if "building" in tags and name in more.get("redrawn", {}) and name not in absent:
                self._house(name, [((x - LON) * KX, (y - LAT) * KY) for x, y in more["redrawn"][name]["outline"]])
            elif "building" in tags and len(line) > 3 and name not in absent:
                dx, dy = (more["moved"].get(name) or {}).get("move_m", (0, 0))
                self._house(name, [(x + dx, y + dy) for x, y in line])
            elif tags.get("highway") in CLASS_WIDTH and len(line) > 1 and "bridge" not in tags and tags.get("area") != "yes" and tags["highway"] not in ("footway", "path", "steps", "cycleway", "track", "bridleway", "pedestrian"):
                roads.append((LineString(line).buffer(street_properties(tags)["width"] / 2, cap_style="flat"), tags["highway"] != "service"))
        for name, found in more["buildings"].items():
            if name not in absent:
                self._house(name, [((x - LON) * KX, (y - LAT) * KY) for x, y in found["outline"]])
        self.roads, self.streets = [r for r, _ in roads], [r for r, street in roads if street]
        self.at = {name: k for k, name in enumerate(self.ids)}
        self.road_tree, self.street_tree, self.house_tree = STRtree(self.roads), STRtree(self.streets), STRtree(self.plans)

    def _house(self, name, ring):
        plan = Polygon(ring).buffer(0)
        if plan.geom_type == "Polygon" and not plan.is_empty:
            self.ids.append(name)
            self.plans.append(plan)


class Frame:
    """The street frame of the engine (landmark_townhouse._Street), in metres east and north."""

    def __init__(self, plan, entry):
        front = entry["anchors"][entry["params"].get("front_at", "front")]
        f, turn = Point((front[0] - LON) * KX, (front[1] - LAT) * KY), float(entry["params"].get("frame_turn_deg") or 0)
        rect = plan.minimum_rotated_rectangle
        if turn:                                                 # the engine counts the angle with south upwards
            a, b = list(rect.exterior.coords)[:2]
            angle, pivot = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) - turn, plan.centroid
            rect = rotate(rotate(plan, -angle, origin=pivot).envelope, angle, origin=pivot)
        corners = list(rect.exterior.coords)[:4]
        a, b = min(zip(corners, corners[1:] + corners[:1]), key=lambda s: LineString(s).centroid.distance(f))
        mx, my, c = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, rect.centroid
        half = math.hypot(c.x - mx, c.y - my)
        self.n = (c.x - mx) / half, (c.y - my) / half
        self.t = self.n[1], -self.n[0]
        self.o = a if (b[0] - a[0]) * self.t[0] + (b[1] - a[1]) * self.t[1] > 0 else b
        self.kerbs = {}

    def world(self, t, d):
        return self.o[0] + t * self.t[0] + d * self.n[0], self.o[1] + t * self.t[1] + d * self.n[1]

    def rect(self, r, grow=0.0):
        t0, t1, d0, d1 = r[0] - grow, r[1] + grow, r[2] - grow, r[3] + grow
        return Polygon([self.world(*q) for q in ((t0, d0), (t1, d0), (t1, d1), (t0, d1))])

    def kerb(self, t, ways):
        """How far the front garden reaches at t, as in the engine."""
        key = round(t * 2) / 2
        if key not in self.kerbs:
            ray, start = LineString([self.world(key, 0), self.world(key, -40)]), Point(self.world(key, 0))
            self.kerbs[key] = min((start.distance(w.intersection(ray)) for w in ways if w.intersects(ray)), default=40.0) - .9
        return self.kerbs[key]


def _middle(r):
    return (r[0] + r[1]) / 2, (r[2] + r[3]) / 2


def _shift(b, dt, dd):
    b["rect_m"] = [round(b["rect_m"][0] + dt, 3), round(b["rect_m"][1] + dt, 3), round(b["rect_m"][2] + dd, 3), round(b["rect_m"][3] + dd, 3)]


def _plants(blocks):
    """Trees and shrubs with all that belongs to one of them: tiers on one stem, pieces of a crown that touch, the trunk below."""
    pieces = [b for b in blocks if b.get("shape") in ("cone", "bush")]
    boxes = [box(b["rect_m"][0], b["rect_m"][2], b["rect_m"][1], b["rect_m"][3]) for b in pieces]
    left, out = list(range(len(pieces))), []
    while left:
        first = left.pop(0)
        group = [first]
        if pieces[first]["shape"] == "cone":
            group += [k for k in left if pieces[k]["shape"] == "cone" and math.dist(_middle(pieces[k]["rect_m"]), _middle(pieces[first]["rect_m"])) < .35]
        elif pieces[first]["from_m"] > .6:                       # a crown: every piece that hangs together with the first
            new = [first]
            while new:
                new = [k for k in left if k not in group and pieces[k]["shape"] == "bush" and pieces[k]["to_m"] > 1.5 and any(boxes[k].intersects(boxes[j]) for j in new)]
                group += new
        else:                                                    # a hedge is many plants: only pieces that overlap by a third are one
            group += [k for k in left if pieces[k]["shape"] == "bush" and boxes[k].intersection(boxes[first]).area > .3 * min(boxes[k].area, boxes[first].area)]
        left = [k for k in left if k not in group]
        shape = unary_union([boxes[k] for k in group])
        stem = [b for b in blocks if b.get("shape", "box") in ("box", "column") and max(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) < .7 and b["to_m"] - b["from_m"] > .5
                and min(pieces[k]["from_m"] for k in group) > .6 and shape.contains(Point(_middle(b["rect_m"]))) and b["from_m"] < .3]
        out.append(([pieces[k] for k in group], stem))
    return out


def slim(entry):
    """Conifers wider than they grow, drawn in towards the stem."""
    done = 0
    for group, _ in _plants(entry["params"].get("blocks") or []):
        if group[0]["shape"] != "cone":
            continue
        high, wide = max(b["to_m"] for b in group) - min(0, *(b["from_m"] for b in group)), max(b["rect_m"][1] - b["rect_m"][0] for b in group)
        if high >= 2.5 and wide > spruce_width(high) + .05:
            _narrow(group, spruce_width(high) / wide)
            done += 1
    return done


def _narrow(group, share):
    for b in group:
        (t, d), (w, h) = _middle(b["rect_m"]), ((b["rect_m"][1] - b["rect_m"][0]) / 2 * share, (b["rect_m"][3] - b["rect_m"][2]) / 2 * share)
        b["rect_m"] = [round(v, 3) for v in (t - w, t + w, d - h, d + h)]


def _low(group, stem):
    """What of a plant stands on the ground: its trunk, or the lower part of a crown that begins there."""
    parts = stem or [b for b in group if b["from_m"] < 1.6]
    return [[t - w * .4, t + w * .4, d - h * .4, d + h * .4] for b in parts for (t, d), w, h in [(_middle(b["rect_m"]), b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2])]]


def replant(entry, frame, plan, town, hedges=()):
    """Plants on a carriageway or in the walls of a neighbour step aside to the nearest free ground; one that finds none goes. Returns (moved, gone)."""
    blocks = entry["params"].get("blocks") or []
    if not blocks:
        return 0, 0
    around = plan.buffer(45)
    roads = [town.roads[k] for k in town.road_tree.query(around)]
    walls = [town.plans[k] for k in town.house_tree.query(around) if town.plans[k] is not plan]
    moved, gone = 0, set()
    pushed = entry["recipe"] == "town_house"
    held = {id(b) for b in hedges}                               # the rows of zywoploty.py have been put in place as one
    for group, stem in _plants([b for b in blocks if id(b) not in held]):
        foot = _low(group, stem)
        if not foot:
            continue
        t, d = _middle(foot[0])
        back = max(0.0, -d - frame.kerb(t, roads)) if pushed and d < 0 else 0.0
        place = unary_union([frame.rect(r) for r in foot])
        if back:
            place = translate(place, frame.n[0] * back, frame.n[1] * back)
        near = place.buffer(9)
        vine = plan.distance(place) < .35
        stop = [r for r in roads if r.intersects(near)] + ([] if vine else [w for w in walls if w.intersects(near)])
        stop = unary_union(stop) if stop else None
        if stop is None or stop.intersection(place).area < .22 * place.area:
            continue
        stop = unary_union([stop, plan.buffer(.1)])
        home = plan.distance(place)
        rings = [(reach, k) for reach in (0, .5, 1, 1.5, 2, 2.5, 3, 3.5, 4) for k in range(16)]
        for near_home in (True, False):                          # a hedge steps back to its own house as one row; across the street only if nothing else is free
            free = None
            for reach, k in rings:
                dx, dy = reach * math.cos(k * math.pi / 8), reach * math.sin(k * math.pi / 8)
                there = translate(place, dx, dy)
                if near_home and plan.distance(there) > home + .1 or stop.intersection(there).area >= .06 * place.area:
                    continue
                cost = reach - .35 * (home - plan.distance(there))
                if free is None or cost < free[0] - 1e-6:
                    free = cost, dx, dy
                if reach > free[0] + 1.5:
                    break
            if free:
                _, dx, dy = free
                dt, dd = dx * frame.t[0] + dy * frame.t[1], dx * frame.n[0] + dy * frame.n[1] + back
                for b in group + stem:
                    _shift(b, dt, dd)
                moved += 1
                break
        else:
            gone |= {id(b) for b in group + stem}
    if gone:
        entry["params"]["blocks"] = [b for b in blocks if id(b) not in gone]
    return moved, len(gone)


def _greenish(color):
    red, green, blue = (int(color[k:k + 2], 16) for k in (1, 3, 5))
    return green > red + 3 and green > blue + 8


def _fence(b):
    """A bar, a post, a footing or a clipped hedge, laid along the frame or along a line of its own."""
    if "rect_m" not in b or b["from_m"] > 1.9 or not .1 < b["to_m"] <= 2.3:
        return False
    if b.get("shape", "box") == "box":
        thin = min(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2])
        return thin <= .75 or thin <= 1.6 and _greenish(b["color"])
    return _strip(b) or _slant(b)


def _slant(b):
    """A rail or a row of boards drawn as a loft, whose two ends lie at different depths: its true place is in `ends_m`, `rect_m` knows the first end only."""
    ends = b.get("ends_m") or []
    return b.get("shape") == "loft" and len(ends) == 2 and all(e[1] - e[0] <= .3 for e in ends) and max(e[3] for e in ends) <= 2.6


def _slant_plan(b):
    (a0, a1, *_), (e0, e1, *_) = b["ends_m"]
    t0, t1, d0, d1 = b["rect_m"]
    return [(t0, a0), (t1, e0), (t1, e1), (t0, a1)] if b.get("axis") != "d" else [(a0, d0), (e0, d1), (e1, d1), (a1, d0)]


def _strip(b):
    return b.get("shape") == "panel" and "line_m" in b and "reach_m" in b and len(b.get("outline_m") or []) == 4 and abs(b["reach_m"][1] - b["reach_m"][0]) <= .75 and len({q[1] for q in b["outline_m"]}) == 2


def _along(b):
    """A strip's two ends along its line, and a function that gives the ground under a length of it (frame metres)."""
    (at, ad), (bt, bd) = b["line_m"]
    n = math.hypot(bt - at, bd - ad)
    ut, ud = (bt - at) / n, (bd - ad) / n
    near, far = b["reach_m"]
    return min(q[0] for q in b["outline_m"]), max(q[0] for q in b["outline_m"]), lambda s0, s1: [(at + ut * s + ud * o, ad + ud * s - ut * o) for s, o in ((s0, near), (s1, near), (s1, far), (s0, far))]


def _ground(b, frame, push):
    """What the block covers of the ground, where the engine will draw it."""
    if _strip(b):
        s0, s1, plan = _along(b)
        place = Polygon([frame.world(*q) for q in plan(s0, s1)]).buffer(.02)
    elif _slant(b):
        place = Polygon([frame.world(*q) for q in _slant_plan(b)]).buffer(.02)
    else:
        place = frame.rect(b["rect_m"], .02)
    return translate(place, frame.n[0] * push, frame.n[1] * push) if push else place


def _porches(blocks):
    """Where posts and rails belong to a porch or a stair of the house, not to a fence."""
    return [box(b["rect_m"][0] - 1.6, b["rect_m"][2] - 1.6, b["rect_m"][1] + 1.6, b["rect_m"][3] + 1.6) for b in blocks
            if "rect_m" in b and b.get("shape") not in ("bush", "cone") and b["from_m"] < 1.2 and 2.3 < b["to_m"] < 4.5 and max(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) < .5 and b["rect_m"][2] < .3]


def refence(entry, frame, plan, town):
    """Fences and clipped hedges on a street: before an `estate_block` they step back to its edge, elsewhere the part on the street goes. A gate over a private
    drive stays. Returns (stepped back, cut)."""
    blocks = entry["params"].get("blocks") or []
    streets = [town.streets[k] for k in town.street_tree.query(plan.buffer(45))]
    if not blocks or not streets:
        return 0, 0
    engine, land, porch = entry["recipe"] == "town_house", unary_union(streets), None
    out, stepped, cut = [], 0, 0
    for b in blocks:
        if not _fence(b):
            out.append(b)
            continue
        t, d = _spot(b)
        push = max(0.0, -d - frame.kerb(t, streets)) if engine and d < 0 else 0.0
        place = _ground(b, frame, push)
        if land.intersection(place).area < .12 * place.area or plan.distance(place) < .3:
            out.append(b)
            continue
        porch = _porches(blocks) if porch is None else porch
        if any(p.contains(Point(t, d)) for p in porch):
            out.append(b)
            continue
        if not engine and d < 0 and not _strip(b) and not _slant(b) and frame.kerb(t, streets) > .5 and -d - frame.kerb(t, streets) < 7:
            for piece in _lengths(b):
                pt, pd = _middle(piece["rect_m"])
                room = frame.kerb(pt, streets)
                if room > .5:
                    _shift(piece, 0, max(0.0, -pd - room))
                    out.append(piece)
            stepped += 1
            continue
        out += _joined([p for p in _lengths(b, .5) if land.intersection(_ground(p, frame, push)).area < 1e-3])
        cut += 1
    entry["params"]["blocks"] = out
    return stepped, cut


def _spot(b):
    if not _slant(b):
        return _middle(b["rect_m"])
    q = _slant_plan(b)
    return sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4


def _lengths(b, step=2.5):
    if _slant(b):
        lo = 2 if b.get("axis") == "d" else 0
        a, z = b["rect_m"][lo:lo + 2]
        n, out = max(1, math.ceil((z - a) / step - 1e-6)), []
        at = lambda u: [round(p + (q - p) * u, 4) for p, q in zip(*b["ends_m"])]  # noqa: E731
        for k in range(n):
            rect, ends = list(b["rect_m"]), [at(k / n), at((k + 1) / n)]
            rect[lo:lo + 2] = round(a + (z - a) * k / n, 3), round(a + (z - a) * (k + 1) / n, 3)
            rect[2 - lo:4 - lo] = round(ends[0][0], 3), round(ends[0][1], 3)
            out.append(dict(b, rect_m=rect, ends_m=ends, from_m=round(ends[0][2], 3), to_m=round(ends[0][3], 3)))
        return out
    if _strip(b):
        s0, s1, plan = _along(b)
        low, high = min(q[1] for q in b["outline_m"]), max(q[1] for q in b["outline_m"])
        n, out = max(1, math.ceil((s1 - s0) / step - 1e-6)), []
        for k in range(n):
            p, q = round(s0 + (s1 - s0) * k / n, 3), round(s0 + (s1 - s0) * (k + 1) / n, 3)
            out.append(_bounded(dict(b, outline_m=[[p, low], [q, low], [q, high], [p, high]])))
        return out
    t0, t1, d0, d1 = b["rect_m"]
    along = t1 - t0 >= d1 - d0
    n = max(1, math.ceil((t1 - t0 if along else d1 - d0) / step - 1e-6))
    cuts = [(t0 + (t1 - t0) * k / n if along else d0 + (d1 - d0) * k / n) for k in range(n + 1)]
    return [dict(b, rect_m=[round(v, 3) for v in ((p, q, d0, d1) if along else (t0, t1, p, q))]) for p, q in zip(cuts, cuts[1:])]


def _bounded(b):
    s0, s1, plan = _along(b)
    q = plan(s0, s1)
    b["rect_m"] = [round(v, 3) for v in (min(p[0] for p in q), max(p[0] for p in q), min(p[1] for p in q), max(p[1] for p in q))]
    return b


def _joined(pieces):
    """Lengths that follow each other become one block again."""
    out = []
    if pieces and _slant(pieces[0]):
        lo = 2 if pieces[0].get("axis") == "d" else 0
        for p in pieces:
            if out and abs(out[-1]["rect_m"][lo + 1] - p["rect_m"][lo]) < .002:
                out[-1]["rect_m"][lo + 1], out[-1]["ends_m"] = p["rect_m"][lo + 1], [out[-1]["ends_m"][0], p["ends_m"][1]]
            else:
                out.append(p)
        return out
    for p in pieces:
        if out and _strip(p):
            (a0, a1, _), (b0, b1, _) = _along(out[-1]), _along(p)
            if abs(a1 - b0) < .002:
                low, high = min(q[1] for q in p["outline_m"]), max(q[1] for q in p["outline_m"])
                out[-1] = _bounded(dict(p, outline_m=[[a0, low], [b1, low], [b1, high], [a0, high]]))
                continue
        r, last = p["rect_m"], out[-1]["rect_m"] if out else None
        if out and not _strip(p) and (last[2:] == r[2:] and abs(last[1] - r[0]) < .002 or last[:2] == r[:2] and abs(last[3] - r[2]) < .002):
            out[-1]["rect_m"] = [last[0], r[1], last[2], r[3]]
        else:
            out.append(p)
    return out


def reframe(entries):
    """Before anything else reads the frame."""
    done = 0
    for e in entries:
        way = e["target"].rsplit("-", 1)[-1]
        if way in CARRIED:
            e["anchors"] = dict(e["anchors"], **{e["params"].get("front_at", "front"): CARRIED[way]})
            done += 1
        if found := FRAMES.get(way):
            turn, front = found
            e["anchors"] = dict(e["anchors"], **{e["params"].get("front_at", "front"): front})
            e["params"].pop("frame_turn_deg", None)
            if turn:
                e["params"]["frame_turn_deg"] = turn
            done += 1
    return done


def apply(entries, town=None):
    town = town or Town()
    count = dict(slimmed=0, replanted=0, felled=0, fences_back=0, fences_cut=0, hedges=0, hedges_moved=0)
    for e in entries:
        if e["recipe"] not in ("town_house", "estate_block") or e["target"] not in town.at or not e["params"].get("blocks") or e["params"].get("front_at", "front") not in (e.get("anchors") or {}):
            continue
        count["slimmed"] += slim(e)
        plan = town.plans[town.at[e["target"]]]
        frame = Frame(plan, e)
        rows, cores, stepped = zywoploty.settle(e, frame, plan, town)
        a, b = replant(e, frame, plan, town, rows)
        c, d = refence(e, frame, plan, town)
        count["hedges"] += zywoploty.fill(e, cores)
        count["hedges_moved"] += stepped
        for k, v in zip(("replanted", "felled", "fences_back", "fences_cut"), (a, b, c, d)):
            count[k] += v
    return count


# Outlines of a porch or a stair that the map holds beside the building it belongs to, whose model draws it: they stood there a second time as a shed with a
# garage door. Found by laying every model on the outlines that have none; each of these is covered by nine tenths and more.
TWICE = {
    "245272769": ("440236464", "440236604", "440236652", "440236691"),                             # the four entrances of Sucharskiego 3
    "245272715": ("440236518", "440236540", "440236551", "440236577", "440236624"),                # the entrances of Sucharskiego 11
    "245272575": ("439591822", "439591825", "439591829", "439591830"),                             # the stairs at both ends of the barrack at 1 Pulku Ulanow 11
    "252118557": ("439610036",),                                                                   # the garage under the terrace of the row house
}


def twice_grown(entries, town, trees):
    """Surveyed trees that a model draws itself: the same spruce stood there twice, one inside the other. Returns those that remain."""
    index, drop = STRtree([Point((t[0] - LON) * KX, (t[1] - LAT) * KY) for t in trees]), set()
    for e in entries:
        if e["recipe"] not in ("town_house", "estate_block") or e["target"] not in town.at or not e["params"].get("blocks"):
            continue
        frame = Frame(town.plans[town.at[e["target"]]], e)
        for group, _ in _plants(e["params"]["blocks"]):
            if max(b["to_m"] for b in group) < 3.5:
                continue
            r = [min(b["rect_m"][0] for b in group), max(b["rect_m"][1] for b in group), min(b["rect_m"][2] for b in group), max(b["rect_m"][3] for b in group)]
            near = Point(frame.world(*_middle(r))).buffer(min(1.8, .45 * min(r[1] - r[0], r[3] - r[2])))
            drop |= {int(k) for k in index.query(near, "intersects")}
    return [t for k, t in enumerate(trees) if k not in drop]


def under_roofs(trees, town):
    """Where the map drew a house beside its walls, the survey of the trees took the uncovered half of its roof for a crown. Returns the trees that stand clear."""
    more = json.loads((HERE / "outlines.json").read_text())
    moved = {*more["moved"], *more.get("redrawn", {}), *(k for k, r in more["buildings"].items() if "part_of" in r)}
    roofs = STRtree([town.plans[town.at[k]].buffer(.6) for k in sorted(moved) if k in town.at])
    points = [Point((t[0] - LON) * KX, (t[1] - LAT) * KY) for t in trees]
    under = set(roofs.query(points, "intersects")[0].tolist())
    return [t for k, t in enumerate(trees) if k not in under]


if __name__ == "__main__" and "trees" in sys.argv[1:]:           # writes trees.json, after architecture.json
    path = HERE / "trees.json"
    survey = json.loads(path.read_text())
    town = Town()
    stand = twice_grown(json.loads((HERE / "architecture.json").read_text()), town, survey["trees"])
    print(len(survey["trees"]) - len(stand), "surveyed trees that a model draws itself left out")
    free = under_roofs(stand, town)
    print(len(stand) - len(free), "tree tops read off the roofs of moved houses left out")
    stand = free
    path.write_text(json.dumps(dict(survey, trees=stand), ensure_ascii=False, separators=(",", ":")))
elif __name__ == "__main__":                                     # writes area.json
    path = HERE / "area.json"
    study = json.loads(path.read_text())
    for owner, parts in TWICE.items():
        for way in parts:
            study["building_overrides"].setdefault(f"building-osm-way-{way}", {}).update(absent=True, evidence=f"Not a building of its own: a part of way {owner}, whose model draws it.")
    sys.path.insert(0, str(HERE / "tools"))
    from fronty4 import GONE

    for way, why in GONE.items():
        study["building_overrides"].setdefault(way if way.startswith("building-") else f"building-osm-way-{way}", {}).update(absent=True, evidence=why)
    path.write_text(json.dumps(study, ensure_ascii=False, indent=1))
