"""What stood between the old houses: fences from house to house along the streets, yard gates, beds of vegetables and fruit trees behind them, young trees and telegraph poles.

The views from the basilica tower (z_wiezy.py) show every street of the town closed this way: pickets and blind boards from one house to the next, gates to the yards,
gardens with low trees behind, saplings by the pavement and poles with cross arms along the paved streets. The aerial photographs of October 1944 show the
same dark lines between the plots. Where exactly each fence ran is an estimate: from the corner of a house along the street and square back to its neighbour.
"""
import math
import random

from shapely import STRtree
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import linemerge, unary_union

import na_miejscu
from plan1944 import ROADS, lines, pieces, tags

PAINTS = ["#857c6e", "#766d60", "#92897a", "#6a6156", "#9b9384", "#7d6a55"]
WHITE, SOIL = "#dcd8cb", ["#6e5a48", "#64513f", "#775f4a"]
PAVED = ("3 Maja", "Mostowa", "Wojska Polskiego", "Kościelna", "Sienkiewicza", "Kilińskiego", "Rajgrodzka", "Nowomiejska", "29 Listopada", "Młyńska", "Zygmunta Augusta")
SAPLINGS = ("3 Maja", "Mostowa", "Kościelna", "Wojska Polskiego")
REACH, LONG, STUB = 17, 105, 24          # metres: a house belongs to the street, the widest gap that is closed whole, a fence that runs out


def width(tag):
    try:
        return float(tag.get("width", ""))
    except ValueError:
        return {"trunk": 7, "primary": 7, "secondary": 6.6, "tertiary": 6}.get(tag["highway"], 4.5)


def streets(root):
    """Whole streets in metres: (line, half width, name)."""
    named, out = {}, []
    for way, line in lines(root).values():
        tag = tags(way)
        if tag.get("highway") in ROADS[:7] and len(line) > 1 and "bridge" not in tag and tag.get("area") != "yes":
            named.setdefault((tag.get("name"), width(tag) if "name" not in tag else 0), []).append((LineString(line), width(tag)))
    for (name, _), parts in named.items():
        merged = linemerge([p for p, _ in parts]) if len(parts) > 1 else parts[0][0]
        for line in pieces(merged, "LineString"):
            half = max((w for p, w in parts if p.distance(line) < .1), default=5) / 2
            if line.length > 12:
                out.append((line, half, name or ""))
    return out


def fronts(line, side, half, near):
    """The houses on one side of the street in order: [start, end, distance at the start, distance at the end]."""
    out = []
    for plan in near:
        at = line.project(plan.centroid)
        a, b = line.interpolate(max(0, at - 1)), line.interpolate(min(line.length, at + 1))
        if ((b.x - a.x) * (plan.centroid.y - a.y) - (b.y - a.y) * (plan.centroid.x - a.x)) * side <= 0:
            continue
        gap = line.distance(plan)
        if not half + .4 < gap < REACH:
            continue
        corners = [(line.project(Point(p)), line.distance(Point(p))) for p in plan.exterior.coords[:-1]]
        front = sorted(c for c in corners if c[1] < gap + 3.2)
        if front and front[-1][0] - front[0][0] > 2:               # none: a long wall across the end of a street
            out.append([front[0][0], front[-1][0], front[0][1], front[-1][1]])
    out.sort()
    joined = []
    for f in out:
        if joined and f[0] < joined[-1][1]:
            if f[1] > joined[-1][1]:
                joined[-1][1], joined[-1][3] = f[1], f[3]
        else:
            joined.append(f)
    return joined


def carriageways(root):
    """Every street and walk as the ground it covers."""
    ways = [(tags(w), LineString(l)) for w, l in lines(root).values() if len(l) > 1 and tags(w).get("highway")]
    return [l.buffer(width(t) / 2 + .7, cap_style="flat") if t["highway"] in ROADS[:8] else l.buffer(1.2) for t, l in ways]


def beside(line, side, s0, s1, d0, d1):
    """A line along the street from one distance to another."""
    out, n = [], max(1, round(abs(s1 - s0) / 5))
    for k in range(n + 1):
        s = s0 + (s1 - s0) * k / n
        a, b, p = line.interpolate(max(0, s - 1)), line.interpolate(min(line.length, s + 1)), line.interpolate(s)
        long = math.hypot(b.x - a.x, b.y - a.y) or 1
        d = d0 + (d1 - d0) * k / n
        out.append((p.x - (b.y - a.y) / long * d * side, p.y + (b.x - a.x) / long * d * side))
    return LineString(out).simplify(.25)


def lay(root, plans, water, closed, open_fields, trees):
    """(fences [(line, kind, height, colour)], fruit and street trees [(x, y, height, crown)]) in metres from the basilica.
    `plans`: every building of the old view; `closed`: places kept free (the market, yards known from photographs); `trees`: those that stand already."""
    roads = streets(root)
    index = STRtree(plans)
    every = [LineString(l).buffer(width(tags(w)) / 2 + .8, cap_style="flat") for w, l in lines(root).values() if tags(w).get("highway") in ROADS[:8] and len(l) > 1]
    every += [LineString(l).buffer(1.2) for w, l in lines(root).values() if tags(w).get("highway") in ("track", "footway", "path") and len(l) > 1]
    ways, walls = STRtree(every), [p.buffer(.17) for p in plans]
    standing, fences, green, taken, dug = STRtree([Point(t) for t in trees]), [], [], [], []

    def clear(shape, room=0.0):
        out = shape.difference(closed).difference(water.buffer(2))
        for i in ways.query(shape):
            out = out.difference(every[i])
        for i in index.query(shape.buffer(room) if room else shape):
            out = out.difference(walls[i])
        return out

    def fence(shape, kind, height, colour, least=1.0):
        done = 0
        shape = clear(shape)
        for old in taken:
            if old.intersects(shape):
                shape = shape.difference(old)
        for part in pieces(shape, "LineString"):
            if part.length > least:
                fences.append((part, kind, height, colour))
                taken.append(part.buffer(1.4))
                done += part.length
        return done

    for line, half, name in sorted(roads, key=lambda r: (-r[1], r[2], -r[0].length)):
        near = [plans[i] for i in index.query(line.buffer(REACH + 1), predicate="intersects")]
        paved = any(p in name for p in PAVED)
        for side in (1, -1):
            row = fronts(line, side, half, near)
            gaps = []
            for k, f in enumerate(row):
                if k == 0 and f[0] > 4:
                    gaps.append((max(2, f[0] - STUB), f[0], f[2], f[2], False))
                if k + 1 < len(row):
                    g = row[k + 1]
                    if g[0] - f[1] < LONG:
                        gaps.append((f[1], g[0], f[3], g[2], True))
                    else:
                        gaps += [(f[1], f[1] + STUB, f[3], f[3], False), (g[0] - STUB, g[0], g[2], g[2], False)]
                elif line.length - f[1] > 4:
                    gaps.append((f[1], min(line.length - 2, f[1] + STUB), f[3], f[3], False))
            for s0, s1, d0, d1, whole in gaps:
                long = s1 - s0
                if long < 1.2:
                    continue
                pick = random.Random(f"{s0:.0f} {s1:.0f} {side} {name}")
                colour = WHITE if pick.random() < .09 else pick.choice(PAINTS)
                kind = "boards" if pick.random() < (.75 if long < 12 else .3) else "pickets"
                height = round(pick.uniform(1.6, 1.95) if kind == "boards" else pick.uniform(1.05, 1.35), 2)
                d0, d1 = max(d0, half + 1.6), max(d1, half + 1.6)
                # Two houses at unequal distances from the street: the fence keeps to the street and turns square back to the farther one, it never cuts across the plots.
                step = (d0, d1) if abs(d1 - d0) > 1.2 else None
                if long < 4.2:
                    e0, e1 = (max(step),) * 2 if step else (d0, d1)
                    fence(beside(line, side, s0, s1, e0, e1), "gate", 1.9, colour)
                    continue
                if step:
                    d0 = d1 = min(step)
                d = lambda s: d0 + (d1 - d0) * (s - s0) / long  # noqa: B023, E731
                g = s0 + .8 if pick.random() < .5 else s1 - 4.0                                                      # the gate to the yard beside a house
                gate = beside(line, side, g, g + 3.2, d(g), d(g + 3.2))
                fence(gate, "gate", 1.9 if kind == "boards" else 1.5, colour, 2.4)
                for a, b in ((s0, g), (g + 3.2, s1)):
                    if b - a > .6:
                        taken_before = len(taken)
                        run = list(beside(line, side, a, b, d(a), d(b)).coords)
                        if step and a == s0 and step[0] > d0 + .3:
                            run.insert(0, beside(line, side, s0, s0 + .5, step[0], step[0]).coords[0])
                        if step and b == s1 and step[1] > d1 + .3:
                            run.append(beside(line, side, s1, s1 + .5, step[1], step[1]).coords[0])
                        part = clear(LineString(run))
                        for old in taken[:taken_before]:
                            if old.intersects(part) and not old.buffer(-1.3).intersects(gate):
                                part = part.difference(old)
                        for p in pieces(part, "LineString"):
                            if p.length > .6:
                                fences.append((p, kind, height, colour))
                                taken.append(p.buffer(1.4))
                # the line between two plots, going back from the street
                if long > 9:
                    s = (s0 + s1) / 2 + pick.uniform(-.15, .15) * long if whole else (s0 if s0 < row[0][0] else s1)
                    p, q = (beside(line, side, s, s + .5, x, x).coords[0] for x in (d(s) + .1, d(s) + pick.uniform(17, 30)))
                    fence(LineString([p, q]), "pickets", round(pick.uniform(1.0, 1.25), 2), pick.choice(PAINTS), 3)
                # the back of the plot
                if whole and long > 12 and pick.random() < .6:
                    deep = pick.uniform(24, 32)
                    fence(beside(line, side, s0, s1, d0 + deep, d1 + deep), "pickets", round(pick.uniform(1.0, 1.25), 2), pick.choice(PAINTS), 4)
                # beds of vegetables, each garden in its own place between the trees
                planted = []
                for k in range(int(long // 13)):
                    if pick.random() < .62:
                        wide, deep, far = pick.uniform(6, 9.5), pick.uniform(3.5, 6), pick.uniform(8, 15)
                        s = s0 + 6.5 + 13 * k + pick.uniform(-1, 1)
                        p, q = (beside(line, side, s, s + .5, x, x).coords[0] for x in (d(s) + deep, d(s) + deep + far))
                        plot = LineString([p, q]).buffer(wide / 2, cap_style="flat")
                        if clear(plot, .5).area > .985 * plot.area and not len(standing.query(plot, predicate="intersects")) and not any(b.intersects(plot) for b in dug):
                            fences.append((LineString([p, q]), "beds", .2, pick.choice(SOIL), round(wide, 1)))
                            planted.append(plot.buffer(1.2))
                            dug.append(plot)                   # the gardens of two streets meet: no bed over another
                # low fruit trees in the gardens behind
                if long > 8 and pick.random() < .8:
                    for k in range(int(long / 5.5)):
                        for r in range(pick.choice((2, 3, 4))):
                            if pick.random() < .3:
                                continue
                            s, deep = s0 + 2.5 + 5.5 * k + pick.uniform(-1, 1), d0 + 4 + 5.6 * r + pick.uniform(-1, 1)
                            if 0 < s < line.length:
                                spot = beside(line, side, s, min(line.length, s + .5), deep, deep)
                                if any(b.contains(Point(spot.coords[0])) for b in planted):
                                    continue
                                green.append((*spot.coords[0], round(pick.uniform(3.0, 5.2), 1), round(pick.uniform(2.6, 4.2), 1)))
            # along the paved streets: saplings by the pavement and poles with wires' arms
            if row and any(p in name for p in SAPLINGS):
                s = row[0][0]
                while s < min(row[-1][1], line.length - 3):
                    spot = beside(line, side, s, s + .5, half + 1.5, half + 1.5).coords[0]
                    green.append((*spot, round(random.Random(f"{name}{s:.0f}").uniform(3.4, 5.6), 1), 2.2))
                    s += 14
            if row and paved and side == 1:
                begin, end = max(6, row[0][0] - 20), min(line.length - 6, row[-1][1] + 20)
                stand = [beside(line, side, s, s + .4, half + 1.0, half + 1.0).coords[0] for s in (begin + 38 * k for k in range(int((end - begin) // 38) + 1))]
                stand = [p for p in stand if clear(Point(p).buffer(.3)).area > .2]
                for k in range(0, len(stand) - 1, 2):                                                                # in pairs: the neighbour gives the arm its direction
                    fences.append((LineString(stand[k:k + (3 if k + 3 == len(stand) else 2)]), "poles", 7.2, "#5d5348"))
    fences[:] = _once(fences, index, plans)
    lot, kept = unary_union([p.buffer(2.2) for p in plans]), []
    for x, y, high, crown in green:
        spot = Point(x, y)
        if clear(spot.buffer(.4)).area < .4 or lot.contains(spot) or open_fields.contains(spot) or len(standing.query(spot.buffer(3), predicate="intersects")) or any(math.dist((x, y), k[:2]) < 3 for k in kept[-60:]):
            continue
        kept.append((x, y, high, crown))
    return fences, kept


def _once(fences, index, plans):
    """Two streets meet at a corner, and each fenced the same line: the second fence goes. Nor does a fence run on along a wall, a hand's breadth before it."""
    out, stand = [], []
    for item in fences:
        line = item[0]
        if item[1] in ("poles", "beds"):
            out.append(item)
            continue
        for i in index.query(line.buffer(.4)):
            near = plans[i].buffer(.32)
            if line.intersection(near).length > .3:
                line = line.difference(near)
        for old in stand:
            if old.intersects(line):
                line = line.difference(old) if line.intersection(old).length > .6 else line
        for part in pieces(line, "LineString"):
            if part.length > .3:
                out.append((part, *item[1:]))
                stand.append(part.buffer(.16, cap_style="flat"))
    return out


def _walls(entry, plan):
    """The walls of a house drawn on rectangles of its own, which reach beyond the outline of the map where that has a notch."""
    rects = entry["params"].get("outline_m")
    if not rects or "front" not in (entry.get("anchors") or {}):
        return plan
    frame = na_miejscu.Frame(plan, entry)
    return unary_union([plan, *(frame.rect(r) for r in rects)])


def attach(fences, models, lonlat):
    """Give every fence to the nearest modelled building; `models`: [(entry, plan in metres)]. What would run along a wall of that house goes, as in _once."""
    index, lost = STRtree([p for _, p in models]), 0
    for number, (line, kind, height, colour, *wide) in enumerate(fences):
        if line.is_empty:
            continue
        i = index.nearest(line)
        if kind in ("boards", "pickets") and line.intersection(near := _walls(*models[i]).buffer(.32)).length > .6:
            line = max(pieces(line.difference(near), "LineString"), key=lambda part: part.length, default=None)
            if line is None or line.length < .3:
                continue
        if models[i][1].distance(line) > 70:
            lost += 1
            continue
        models[i][0].setdefault("fences", []).append(dict(line=[[round(v, 7) for v in lonlat(*p)] for p in line.coords], kind=kind, height_m=height, color=colour, seed=number, **({"width_m": wide[0]} if wide else {})))
    print(len(fences), "fences, gates and poles,", round(sum(l.length for l, k, *_ in fences if k not in ("poles", "beds"))), "m;", lost, "with no modelled house near")
