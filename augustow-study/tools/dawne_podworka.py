"""Gardens and yards of the old view (round fifty): what stands around the houses that were there before the war.

The houses are drawn from pictures of today, and with them came their gardens: silver spruces, rows of thujas, clipped hedges, heaps of ornamental shrubs, fences of
welded steel, wire mesh and concrete. One rule for every house shown in colour takes them away and puts back little: plain pickets on the line of the steel fence or of the hedge,
a fruit tree or a lilac for a group of shrubs, a low bed of flowers for shrubs right under the windows. Timber fences, flowers and climbers on the walls stay, and so do
dark spruces that stand by a pine wood. What the rule puts there follows the views from the basilica tower (ploty.py) and is a guess; the entry says so."""
import copy
import math
import random

from shapely import STRtree
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

import dawna_stolarka
import na_miejscu
from ploty import PAINTS

NOTE = {
    "fence": "plain pickets on the line of today's fence",
    "hedge": "plain pickets on the line of today's hedge",
    "gone": "no thujas, spruces and ornamental shrubs of today",
    "bed": "a low bed of flowers under the windows",
    "tree": "a fruit tree or a lilac in their place",
    "off": "no fence of steel, wire or concrete",
    "paint": "the boards of the fence left unpainted",
}
KEPT = {"247400029", "250081598"}                                # the terrace and steps of the Water Board; the pickets of Kwaśna 3 on their bank of field stones
PLANTS = ("bush", "cone")
LEAF = ("#5b7943", "#6a8750", "#527040")
FLOWER = ("#c9b26a", "#b98a94", "#d8d2c0")


def _rgb(color):
    return [int(color[k:k + 2], 16) for k in (1, 3, 5)]


def _leafy(color):
    red, green, blue = _rgb(color)
    return green >= red + 6 and green >= blue + 0x1c and green < 0x9c


def _wooden(color):
    red, green, blue = _rgb(color)
    return red > green >= blue - 3 and red - blue >= 0x0e and red + green + blue < 0x1b0 and (red < 1.75 * green or red < 0x68)


def _on(b):
    """The ground a block covers: a slanting rail names only its first end in `rect_m`."""
    t0, t1, d0, d1 = b["rect_m"]
    if b.get("shape") == "loft" and b.get("ends_m") and b["to_m"] < 2.45:
        low, high = min(min(e[:2]) for e in b["ends_m"]), max(max(e[:2]) for e in b["ends_m"])
        return (t0, t1, min(d0, low), max(d1, high)) if b.get("axis", "t") == "t" else (min(t0, low), max(t1, high), d0, d1)
    return t0, t1, d0, d1


def _plan(b, grow=0.0):
    t0, t1, d0, d1 = _on(b)
    return box(t0 - grow, d0 - grow, t1 + grow + .001, d1 + grow + .001)


def _mid(b):
    t0, t1, d0, d1 = _on(b)
    return Point((t0 + t1) / 2, (d0 + d1) / 2)


def walls(params):
    """The house in its own frame: bodies, wings and the porches that belong to them."""
    rects = [b["rect_m"] for b in params.get("bodies") or []] + [a["rect_m"] for a in params.get("annexes") or [] if "rect_m" in a]
    rects += [r for r in params.get("outline_m") or [] if len(r) == 4 and not isinstance(r[0], list)]
    if not params.get("bodies"):
        parts = [q for q in (params.get("roof") or {}).get("parts") or params.get("roofs") or [] if "rect_m" in q]
        cut = [Polygon(q["plan_m"]).buffer(0) for q in parts if q.get("plan_m")]             # a roof part cut to a piece of the house: its rectangle runs on past the wall
        rects += [q["rect_m"] for q in parts if not q.get("plan_m")]
    else:
        cut = []
    return unary_union([box(r[0], r[2], r[1], r[3]) for r in rects if r[1] > r[0] and r[3] > r[2]] + cut) if rects or cut else None


def groups(blocks, gap):
    """Blocks that stand within `gap` metres of each other on the ground, as lists."""
    if not blocks:
        return []
    shapes = [_plan(b, gap / 2) for b in blocks]
    tree, left, out = STRtree(shapes), set(range(len(blocks))), []
    while left:
        new, group = [min(left)], []
        left.discard(new[0])
        while new:
            k = new.pop()
            group.append(k)
            near = [int(j) for j in tree.query(shapes[k], predicate="intersects") if int(j) in left]
            left.difference_update(near)
            new += near
        out.append([blocks[k] for k in sorted(group)])
    return out


def _extent(group):
    r = [_on(b) for b in group]
    return min(q[0] for q in r), max(q[1] for q in r), min(q[2] for q in r), max(q[3] for q in r)


def _fit(points):
    """The straight line through points: its two ends."""
    n = len(points)
    mt, md = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    a = sum((p[0] - mt) * (p[1] - md) for p in points) / (sum((p[0] - mt) ** 2 for p in points) or 1)
    t0, t1 = min(p[0] for p in points), max(p[0] for p in points)
    return [(t0, md + a * (t0 - mt)), (t1, md + a * (t1 - mt))]


def lines(group):
    """The lines that a fence or a hedge follows: along the street, and back along the plot where it turns."""
    points = []
    for b in group:
        t0, t1, d0, d1 = b["rect_m"]
        if b.get("shape") == "loft" and b.get("ends_m") and b.get("axis", "t") == "t":
            points += [(t, sum(e[:2]) / 2) for t, e in zip((t0, t1), b["ends_m"])]
        elif t1 - t0 > .5 and d1 - d0 > .5 and b.get("shape") in ("panel", "loft"):
            points.append(((t0 + t1) / 2, (d0 + d1) / 2))
        elif t1 - t0 >= d1 - d0:
            points += [(t0, (d0 + d1) / 2), (t1, (d0 + d1) / 2)]
        else:
            points += [((t0 + t1) / 2, d0), ((t0 + t1) / 2, d1)]
    t0, t1, d0, d1 = _extent(group)
    if d1 - d0 < max(1.6, .3 * (t1 - t0)):
        return [_fit(points)]
    if t1 - t0 < max(1.2, .2 * (d1 - d0)):
        return [[(q[1], q[0]) for q in _fit([(d, t) for t, d in points])]]
    front = [p for p in points if p[1] < d0 + .9]
    out = [_fit(front)] if front and max(p[0] for p in front) - min(p[0] for p in front) > 1.5 else []
    for low, high in ((t0, t0 + .9), (t1 - .9, t1)):
        side = [p for p in points if low <= p[0] <= high]
        if side and max(p[1] for p in side) - min(p[1] for p in side) > 1.5:
            out.append([(q[1], q[0]) for q in _fit([(d, t) for t, d in side])])
    return out


def _doors(params):
    out = [s["at_m"] for s in params.get("stacks") or [] if s.get("kind") == "door" and s.get("side") == "front" and "at_m" in s]
    return out + [d["t_m"] for d in (params.get("front") or {}).get("doors") or [] if "t_m" in d]


def _bed(t0, t1, d, seed):
    """Low flowers in a row under the windows."""
    pick, count = random.Random(seed), max(2, min(7, round((t1 - t0) / .9)))
    out = []
    for k in range(count):
        t, wide, high = t0 + (t1 - t0) * (k + .5) / count + pick.uniform(-.12, .12), pick.uniform(.5, .72), pick.uniform(.45, .7)
        leaf = LEAF[k % 3]
        out.append(dict(rect_m=[round(v, 3) for v in (t - wide / 2, t + wide / 2, d - .22, d + .22)], from_m=-.12, to_m=round(high, 3), color=leaf, shape="bush", top=FLOWER[(k // 2) % 3] if k % 2 else leaf))
    return out


def clear(params, seed, wooded=False, outline=None):
    """`outline`: the plan in the frame of the house, for the drawings that name no walls. Returns
    (the drawing without the garden of today, [(what, line in the frame of the house)], [(t, d, height, crown) of trees], what was done)."""
    house, blocks = walls(params) or outline, params.get("blocks") or []
    if house is None or not blocks:
        return params, [], [], set()
    loose = [b for b in blocks if "rect_m" in b]
    pick, gone, new, runs, trees, done = random.Random(seed), set(), [], [], [], set()
    away = lambda b: _mid(b).distance(house)  # noqa: E731

    # plants ------------------------------------------------------------------------------------------------
    def clipped(b):
        t0, t1, d0, d1 = b["rect_m"]
        return b.get("shape", "box") in ("box", "loft", "prism", "panel") and b.get("pattern") in (None, "leaf", "needle") and _leafy(b.get("color", "#000000")) and b["from_m"] < .4 and .6 < b["to_m"] < 2.7 and min(t1 - t0, d1 - d0) > .5 and away(b) > .3
    plants = [b for b in loose if b.get("shape") in PLANTS and len(b.get("color", "")) == 7 or clipped(b)]
    for group in groups(plants, .5):
        t0, t1, d0, d1 = _extent(group)
        low, top = min(b["from_m"] for b in group), max(b["to_m"] for b in group)
        far = sum(away(b) for b in group) / len(group)
        cones, cut = [b for b in group if b.get("shape") == "cone"], [b for b in group if clipped(b)]
        if low > 1.0 and not any(b["from_m"] < 1.0 and _plan(b).intersects(_plan(group[0], 1.5)) and b.get("color") in TRUNKS for b in loose):
            continue                                              # boxes on sills and balconies
        if not cones and not cut and (far < .55 or top < 1.35 and far < 2.8):
            continue                                              # climbers and flowers by the wall
        silver = any(_rgb(b["color"])[2] >= _rgb(b["color"])[0] + 0x0e for b in cones)
        if len(cones) == len(group) and top > 5 and wooded and not silver:
            continue                                              # a dark spruce by the wood
        gone |= {id(b) for b in group}
        done.add("gone")
        room = _plan(dict(rect_m=[t0, t1, d0, d1]), .25)
        gone |= {id(b) for b in loose if b.get("color") in TRUNKS and b.get("shape", "box") == "box" and max(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) < .4 and room.contains(_mid(b)) and away(b) > .3}
        long = max(t1 - t0, d1 - d0)
        if cut and len(cut) == len(group):
            if long > 3 and far > 1.0:
                runs.append(("hedge", lines(group)))
            continue
        if not cones and far < 1.7 and top < 3.2 and t1 - t0 > d1 - d0:                          # shrubs along the front: a bed in their place
            new += _bed(max(t0, 0), t1, min(-.75, d0 + .35) if d1 < .5 else d1 - .35, seed + len(new))
            done.add("bed")
            continue
        if top < 1.5:
            continue
        tall = not cones and top > 4.4 and any(b.get("color") in TRUNKS and b["to_m"] > 1.6 and room.contains(_mid(b)) for b in loose)
        count = 1 if tall or long < 7 else 2
        for k in range(count):
            t, d = (t0 + (t1 - t0) * (2 * k + 1) / (2 * count), (d0 + d1) / 2) if t1 - t0 >= d1 - d0 else ((t0 + t1) / 2, d0 + (d1 - d0) * (2 * k + 1) / (2 * count))
            high = min(top, 9.0) if tall else pick.uniform(2.8, 3.8)
            trees.append((t, d, round(high, 1), round(min(high * .8, 5.5), 1)))

    # fences ------------------------------------------------------------------------------------------------
    roofs = [_plan(b, .4) for b in loose if b["from_m"] > 1.9 and (b["rect_m"][1] - b["rect_m"][0]) * (b["rect_m"][3] - b["rect_m"][2]) > .9 and b.get("shape") not in PLANTS]
    roofs += [box(r["rect_m"][0], r["rect_m"][2], r["rect_m"][1], r["rect_m"][3]).buffer(.1) for r in params.get("roofs") or [] if "rect_m" in r]
    floors = [(_plan(b, .25), b["to_m"]) for b in loose if min(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) > .95 and b["to_m"] < 1.6]
    under, index = unary_union(roofs) if roofs else None, [p for p, _ in floors]

    def rail(b):
        t0, t1, d0, d1 = b["rect_m"] if b.get("shape") == "loft" else _on(b)
        long, thin = max(t1 - t0, d1 - d0), min(t1 - t0, d1 - d0)
        if id(b) in gone or b.get("shape") in (*PLANTS, "gable", "tent", "sphere") or b["from_m"] > 1.75 or b["to_m"] > 2.45 or thin > .55 and b.get("shape") not in ("panel", "loft") or thin > 3 or away(b) < .5:
            return False
        if thin > .24 and .9 < long < 3.6 and b["to_m"] < 1.0 and away(b) < 3:
            return False                                          # a step
        m = _mid(b)
        return not (under and under.contains(m)) and not any(p.contains(m) and b["from_m"] > top - .15 for p, (_, top) in zip(index, floors))
    yard = [b for b in loose if rail(b)]
    plain, new_paint = PAINTS[seed % len(PAINTS)], {}
    foot = lambda b: b["to_m"] < .62 and b["to_m"] - b["from_m"] > .28 and max(_on(b)[1] - _on(b)[0], _on(b)[3] - _on(b)[2]) > 2.5  # noqa: E731
    timber = lambda b: not foot(b) and (_wooden(b.get("color", "#000000")) or b.get("pattern", "").startswith("timber"))  # noqa: E731
    feet = [_plan(b, .35) for b in yard if foot(b)]
    for group in groups([b for b in yard if timber(b)], .9) + groups([b for b in yard if not timber(b)], .9):
        t0, t1, d0, d1 = _extent(group)
        long = math.hypot(t1 - t0, d1 - d0)
        if long < 2.6 or min(b["from_m"] for b in group) > .6 or max(b["to_m"] for b in group) < .75:
            continue
        pales = [b for b in group if .55 < b["to_m"] - b["from_m"] and max(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) < .24]
        boards = [b for b in group if b.get("pattern", "").startswith("timber")]
        shades = [b["color"] for b in (pales if len(pales) > 7 else group) if len(b.get("color", "")) == 7]
        rods = len(pales) > 7 and sorted(max(_on(b)[1] - _on(b)[0], _on(b)[3] - _on(b)[2]) for b in pales)[len(pales) // 2] < .055      # thinner than any pale: painted steel
        wood = sum(map(_wooden, shades)) > .7 * len(shades) and not rods
        masonry = any(f.intersection(_plan(dict(rect_m=[t0, t1, d0, d1]))).area > .2 for f in feet)
        if wood and not masonry and (len(pales) > 1.2 * long or boards):                       # pickets or boards already: only the enamel goes
            continue
        run = lines(group)
        near = unary_union([LineString([(a[0] - (b[0] - a[0]) * .3, a[1] - (b[1] - a[1]) * .3), (b[0] + (b[0] - a[0]) * .3, b[1] + (b[1] - a[1]) * .3)]) for a, b in run if a != b]).buffer(.75)
        gone |= {id(b) for b in group}
        gone |= {id(b) for b in yard if b["from_m"] < .6 and _plan(b).within(near) and away(b) > .6 and (b["color"] in {q["color"] for q in group} or max(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) < 1.6)}   # a post or a gate left over
        runs.append(("fence", run))
        done.add("off")
    for group in groups([b for b in yard if id(b) not in gone], 1.5):     # a gate whose fence is gone, or was never drawn: it would stand alone on the grass
        t0, t1, d0, d1 = _extent(group)
        if .8 < math.hypot(t1 - t0, d1 - d0) < 1.6 and 1.2 < max(b["to_m"] for b in group) < 2.3 and min(away(b) for b in group) > 4:
            gone |= {id(b) for b in group}
            done.add("off")
    for b in yard:                                                # what stays of timber goes without its enamel
        if id(b) not in gone and timber(b) and away(b) > 1.6 and max(_rgb(b["color"])) - min(_rgb(b["color"])) > 0x22:
            new_paint[id(b)] = plain
            done.add("paint")
    if not gone and not new_paint:
        return params, [], [], set()
    out = copy.copy(params)
    out["blocks"] = [dict(b, color=new_paint[id(b)], top=new_paint[id(b)]) if id(b) in new_paint else b for b in blocks if id(b) not in gone] + new
    return out, runs, trees, done


TRUNKS = {"#5a4636", "#6d5a48", "#6a4a38", "#6b5846", "#6a5a50", "#5a4a3a", "#6b5a48"}


class Yards:
    """Clears the gardens of the old view one after another and remembers where new pickets and trees may stand."""

    def __init__(self, plans, roads, closed, trees, fences, metres, lonlat):
        """`plans`: every house in metres; `roads`: the carriageways as areas; `closed`: where nothing may stand; `trees` and `fences`: those that stand already, in metres."""
        self.laid = [f[0].buffer(1.0) for f in fences if f[1] not in ("poles", "beds")]
        self.laid_tree = STRtree(self.laid)
        self.plans, self.house_tree = plans, STRtree(plans)
        self.roads, self.road_tree = roads, STRtree(roads)
        self.closed, self.standing, self.metres, self.lonlat = closed, STRtree([Point(t[:2]) for t in trees]), metres, lonlat
        self.wood = STRtree([Point(t[:2]) for t in trees if t[2] in ("pine", "conifer")])
        self.trees, self.pickets, self.changed = [], [], {}

    def _open(self, shape, room=0.0):
        shape = shape.difference(self.closed) if shape.intersects(self.closed) else shape
        for tree, items in ((self.road_tree, self.roads), (self.house_tree, self.plans)):
            for i in tree.query(shape.buffer(room) if room else shape):
                shape = shape.difference(items[i].buffer(room) if room else items[i])
        return shape

    def tidy(self, entry, plan):
        """The entry without its garden of today; `plan`: its outline in the metres of na_miejscu."""
        way = entry["target"][17:]
        if entry["recipe"] not in ("town_house", "estate_block") or way in dawna_stolarka.KNOWN | KEPT or not entry["params"].get("blocks") or not isinstance((entry.get("anchors") or {}).get(entry["params"].get("front_at", "front")), list):
            return entry
        frame = na_miejscu.Frame(plan, entry)
        at = lambda t, d: self.metres(na_miejscu.LON + frame.world(t, d)[0] / na_miejscu.KX, na_miejscu.LAT + frame.world(t, d)[1] / na_miejscu.KY)  # noqa: E731
        centre = Point(self.metres(na_miejscu.LON + plan.centroid.x / na_miejscu.KX, na_miejscu.LAT + plan.centroid.y / na_miejscu.KY))
        own = Polygon([((x - frame.o[0]) * frame.t[0] + (y - frame.o[1]) * frame.t[1], (x - frame.o[0]) * frame.n[0] + (y - frame.o[1]) * frame.n[1]) for x, y in plan.exterior.coords]).buffer(0)
        params, runs, trees, done = clear(entry["params"], int(way) % 99991, wooded=len(self.wood.query(centre.buffer(30), predicate="intersects")) > 5, outline=own)
        if not done:
            return entry
        pick, doors = random.Random(int(way)), _doors(params)
        colour, high = pick.choice(PAINTS), round(pick.uniform(1.05, 1.25), 2)
        for what, parts in runs:
            for a, b in parts:
                along, new = math.dist(a, b), []
                spans = [(0, 1, "pickets")]
                if along > 5 and abs(b[0] - a[0]) > 2 * abs(b[1] - a[1]):                      # a wicket before the door
                    near = [t for t in doors if a[0] + 1.5 < t < b[0] - 1.5] or [(a[0] + b[0]) / 2]
                    m, w = (near[0] - a[0]) / (b[0] - a[0]), .55 / along
                    spans = [(0, m - w, "pickets"), (m - w, m + w, "gate"), (m + w, 1, "pickets")]
                for s0, s1, kind in spans:
                    new += self._fence([at(a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s) for s in (s0, s1)], kind, high + .15 * (kind == "gate"), colour, way)
                if sum(p[1].length for p in new) > max(2.4, .5 * along):                       # only where most of it can stand
                    self.pickets += new
                    done.add(what)
        for t, d, tall, crown in trees:
            spot = Point(at(t, d))
            if d < 0 and (near := [x for x in doors if abs(x - t) < 1.7]):                             # never before the door
                t = near[0] + (1.9 if t >= near[0] else -1.9)
            for step in (0, .6, 1.2, 1.8):                                                             # a step away from the wall, if need be
                spot = Point(at(t, d - step if d < 1 else d + step))
                if self._open(spot.buffer(.3), .7).area > .27 and spot.distance(centre) < 40:
                    break
            else:
                continue
            if len(self.standing.query(spot.buffer(2.6), predicate="intersects")) or any(spot.distance(p) < 2.6 for p in self.trees_at()):
                continue
            self.trees.append((spot.x, spot.y, tall, crown))
            done.add("tree")
        self.changed[way] = done
        told = ", ".join(NOTE[k] for k in ("gone", "fence", "off", "paint", "hedge", "bed", "tree") if k in done and not (k == "off" and "fence" in done))
        return dict(entry, params=params, evidence=entry["evidence"].rstrip() + (f" The garden of the old view is a guess: {told}." if told else ""))

    def trees_at(self):
        return [Point(t[:2]) for t in self.trees]

    def _fence(self, ends, kind, high, colour, way):
        """What can stand of a length of fence: not on a street, in a wall or beside a fence that runs there already."""
        shape = self._open(LineString(ends))
        for i in self.laid_tree.query(shape):
            shape = shape.difference(self.laid[i])
        return [(way, p, kind, round(high, 2), colour) for p in getattr(shape, "geoms", [shape]) if p.geom_type == "LineString" and p.length > 1.0]

    def fences(self):
        """The new fences of each house."""
        out = {}
        for number, (way, line, kind, high, colour) in enumerate(self.pickets):
            out.setdefault(way, []).append(dict(line=[[round(v, 7) for v in self.lonlat(*q)] for q in line.coords], kind=kind, height_m=high, color=colour, seed=70000 + number))
        return out
