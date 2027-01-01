"""The plan of the town in October 1944 in place of today's: streets, shores and ground, read off nine aerial photographs (heritage/plan-1944.json).

Streets that did not run yet go, those that ran on another line are laid again, the Netta gets back its banks and islands without today's port basins,
and the ground between the houses is trodden earth and gardens instead of paving. Where the photographs do not reach, today's plan stays.
"""
import json
import math
import statistics
import xml.etree.ElementTree as ET
from itertools import count
from pathlib import Path

from shapely import STRtree, contains_xy
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import linemerge, polygonize, unary_union

from z_wiezy import KX, KY, O, SQUARE

HERE = Path(__file__).resolve().parents[1]
PLAN = json.loads((HERE / "heritage/plan-1944.json").read_text())
STAMP = dict(version="1", timestamp="2026-12-20T00:00:00Z")
ROADS = ("trunk", "primary", "secondary", "tertiary", "residential", "unclassified", "living_street", "service", "track")
# Where the shore is taken from 1944: the Netta from the lake's mouth to the lock and to the start of Kanal Bystry. The cuts run across the channels.
REACH = Polygon([(-225, -145), (860, -145), (940, -40), (1040, 60), (1040, 230), (860, 330), (400, 1060), (-225, 1060)])
RIVER, BASINS = ("217432127", "r3314863", "198268628"), {"247409691", "299798346", "229425997"}
TOWN = Polygon([(-420, 60), (-130, -190), (60, -110), (270, -150), (330, -60), (230, 150), (330, 330), (150, 480), (-80, 420)])        # closely built: hardly a garden between the houses
CELL = 125
number = count(9_800_000_000)
frange = lambda a, b: [a + CELL * k for k in range(int((b - a) // CELL) + 1)]  # noqa: E731
lonlat = lambda x, y: (O[0] + x / KX, O[1] + y / KY)  # noqa: E731
metres = lambda lon, lat: ((lon - O[0]) * KX, (lat - O[1]) * KY)  # noqa: E731
tags = lambda e: {t.get("k"): t.get("v") for t in e.findall("tag")}  # noqa: E731


def pieces(geometry, kind):
    return [g for g in getattr(geometry, "geoms", [geometry]) if g.geom_type == kind and not g.is_empty]


def add(root, points, tag, closed=False):
    """A new way through points in metres; its nodes go first."""
    refs = []
    for x, y in points:
        lon, lat = lonlat(x, y)
        refs.append(str(next(number)))
        root.append(ET.Element("node", id=refs[-1], lon=f"{lon:.7f}", lat=f"{lat:.7f}", **STAMP))
    way = ET.SubElement(root, "way", id=str(next(number)), **STAMP)
    for ref in refs + refs[:1] * closed:
        ET.SubElement(way, "nd", ref=ref)
    for k, v in tag.items():
        ET.SubElement(way, "tag", k=k, v=str(v))
    return way


def lines(root):
    at = {n.get("id"): metres(float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    return {w.get("id"): (w, [at[n.get("ref")] for n in w.iter("nd") if n.get("ref") in at]) for w in root.iter("way")}


def shores(root):
    """(river of 1944 in metres, what turned from land into water, what turned from water into land); edits the water of the map."""
    ways = lines(root)
    relations = {r.get("id"): r for r in root.iter("relation")}
    def body(key):  # noqa: E306
        if key[0] != "r":
            return Polygon(ways[key][1]).buffer(0)
        rings = {"outer": [], "inner": []}
        for m in relations[key[1:]].findall("member"):
            if m.get("ref") in ways and len(ways[m.get("ref")][1]) > 1:
                rings[m.get("role") or "outer"].append(LineString(ways[m.get("ref")][1]))
        return unary_union(list(polygonize(rings["outer"]))).difference(unary_union(list(polygonize(rings["inner"]))))
    before = {key: body(key) for key in (*RIVER, *BASINS)}
    outer, *holes = PLAN["water"]
    then = Polygon(outer, holes).buffer(0).intersection(REACH)
    canal = before["198268628"].difference(REACH)
    river = unary_union([then, BASIN, unary_union([before["217432127"], before["r3314863"]]).difference(REACH)]).difference(canal).buffer(.05).buffer(-.05)
    for e in list(root):
        if e.tag == "relation" and "r" + e.get("id") in RIVER or e.tag == "way" and (e.get("id") in RIVER or e.get("id") in BASINS):
            root.remove(e)
    for shape, name, kind in ((river, "Netta", "river"), (canal, "Kanał Bystry", "canal")):
        for part in pieces(shape, "Polygon"):
            if part.area < 40:
                continue
            rings = [("outer", add(root, part.exterior.coords[:-1], {}, True)), *(("inner", add(root, r.coords[:-1], {}, True)) for r in part.interiors)]
            relation = ET.SubElement(root, "relation", id=str(next(number)), **STAMP)
            for role, way in rings:
                ET.SubElement(relation, "member", type="way", ref=way.get("id"), role=role)
            for k, v in dict(type="multipolygon", natural="water", water=kind, name=name).items():
                ET.SubElement(relation, "tag", k=k, v=v)
    old = unary_union(list(before.values()))
    now = unary_union([river, canal])
    return now, now.difference(old), old.difference(now)


def joined(points, whole, ends=()):
    """The ends that were cut off at another street run on into it, and as far as its own end (`ends`) where the line was drawn to begin there."""
    for end, inner in ((0, 1), (-1, -2)):
        (x, y), (u, v) = points[end][:2], points[inner][:2]
        if min(math.dist((x, y), whole.coords[0]), math.dist((x, y), whole.coords[-1])) > .5:
            long = math.dist((x, y), (u, v))
            points[end] = (x + (x - u) / long * 5, y + (y - v) / long * 5)
            for tip in (whole.coords[0], whole.coords[-1]):
                if math.dist((x, y), tip) < 8 and any(math.dist(tip, e) < .2 for e in ends):
                    points[end] = tip
    return points


def modern(root):
    """Viaducts, quays, piers, pipes and fences of today along the old shore, and the war memorials of later, go."""
    for way, line in lines(root).values():
        tag = tags(way)
        if tag.get("memorial") == "war_memorial":
            root.remove(way)
        elif len(line) > 1 and "building" not in tag and "highway" not in tag and REACH.contains(LineString(line).centroid) and (
                tag.get("man_made") in ("bridge", "pier", "quay", "pipeline", "embankment") or "barrier" in tag or "bridge:support" in tag or "building:part" in tag
                or tag.get("leisure") in ("marina", "slipway") or tag.get("landuse") in ("industrial", "commercial")):
            root.remove(way)


def streets(root, water):
    """Today's streets cut down to those of 1944, the old lines laid where they ran elsewhere; a road over the water of that time becomes a bridge."""
    square = Polygon(SQUARE).buffer(5)
    ways = lines(root)
    lost, left, highways = [], [], []
    for key, (way, line) in ways.items():
        tag = tags(way)
        if "highway" not in tag or len(line) < 2:
            continue
        shape = LineString(line)
        if shape.intersection(square).length > .5 * shape.length:                               # the market has rules of its own (z_wiezy.pave)
            left.append(shape)
            highways.append(shape)
        elif key in PLAN["streets_part"]:
            lost.append((shape, tag))
            for a, b in PLAN["streets_part"][key]:
                if b > a:
                    left.append(LineString(line[a:b + 1]))
                    highways.append(left[-1])
                    refs = [n.get("ref") for n in way.findall("nd")][a:b + 1]
                    part = ET.SubElement(root, "way", id=str(next(number)), **STAMP)
                    for ref in refs:
                        ET.SubElement(part, "nd", ref=ref)
                    for k, v in tag.items():
                        ET.SubElement(part, "tag", k=k, v=v)
            root.remove(way)
        elif key in GONE:
            lost.append((shape, tag))
            root.remove(way)
        else:
            left.append(shape)
            if tag["highway"] in ROADS:
                highways.append(shape)
    known = [(s, t) for s, t in lost if t.get("highway") in ROADS]
    index = STRtree([s for s, _ in known])
    kept = unary_union([s.buffer(7) for s in left])                                             # a line beside a street that stays is the same street
    ends = [s.coords[i] for s in highways for i in (0, -1)]
    roads = unary_union([s.buffer(7) for s in highways])                                        # a path only crosses: the line runs on through it
    for width, note, line in PLAN["streets_new"]:
        shape = LineString(line)
        if shape.intersection(square).length > .5 * shape.length:
            continue
        near, best = shape.buffer(18), (0, {})
        for i in index.query(near):                                                              # the street that took its place lends the name and the rank
            share = known[i][0].intersection(near).length * (3 if "name" in known[i][1] else 1)
            best = max(best, (share, known[i][1]), key=lambda b: b[0])
        tag = best[1] if best[0] > .4 * shape.length else {}
        kind = tag.get("highway") if tag.get("highway") in ROADS[:7] else "unclassified" if width >= 6 else "residential" if width >= 4.5 else "track"
        if width >= 7 and kind in ROADS[4:]:                                                     # the through roads were as broad as this, and paved
            kind = "secondary"
        gone = shape.intersection(kept)
        crossed = [p for p in pieces(gone, "LineString") if p.length < 20 and not any(p.distance(Point(shape.coords[i])) < .1 for i in (0, -1)) and not p.intersects(roads)]
        for part in pieces(linemerge([*pieces(shape.difference(kept), "LineString"), *crossed]) if crossed else shape.difference(kept), "LineString"):
            if part.length > 15:
                add(root, joined(list(part.coords), shape, ends), dict(highway=kind, width=width, lanes=1, surface="ground", **({"name": tag["name"]} if "name" in tag else {})))
    for key, (way, line) in lines(root).items():                                                # no road runs through the water
        tag = tags(way)
        if tag.get("highway") not in (*ROADS, "footway", "path") or "bridge" in tag or tag.get("area") == "yes" or len(line) < 2 or not water.buffer(-1).intersects(LineString(line)):
            continue
        shape, over = LineString(line), water.buffer(3)
        root.remove(way)
        for part in pieces(shape.difference(over), "LineString"):
            add(root, part.coords, tag)
        if tag["highway"] in ROADS:
            for part in pieces(shape.intersection(over), "LineString"):
                add(root, part.coords, dict(tag, bridge="yes", layer="1"))


THROUGH = {"Rajgrodzka", "Nowomiejska", "Nadrzeczna", "Wojska Polskiego", "Sajenek", "Studzieniczna", "Wojciech", "Przewięź", "Tartaczna", "29 Listopada", "Turystyczna", "Zarzecze"}


ON_THE_MAP = {"39032543", "623116493"}                               # the road over the railway north of the bridge by Lake Sajno: on the maps of 1929 (1:100,000) and 1931 (1:25,000); that it crossed just there is a guess


def suburbs(root, houses, project):
    """Where no photograph of 1944 reaches, a street without a single house of that time left along it was laid out later, and goes; so do its paths and drives.
    `houses`: the middles of the buildings that stay, in the metres of `project`."""
    tree, dropped = STRtree(houses), 0
    nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    for way in list(root.iter("way")):
        tag = tags(way)
        kind = tag.get("highway")
        if way.get("id") in ON_THE_MAP:
            continue
        if kind not in ("residential", "living_street", "service", "unclassified", "footway", "path", "cycleway", "pedestrian", "steps") or tag.get("name") in THROUGH:
            continue
        points = [nodes[n.get("ref")] for n in way.findall("nd")]
        if len(points) < 2 or REACH.buffer(350).contains(LineString([metres(*p) for p in points])):
            continue
        if not len(tree.query(LineString(project(points)).buffer(45), predicate="intersects")):
            root.remove(way)
            dropped += 1
    print(dropped, "streets and paths of later suburbs left out")


def ground(terrain, dug, filled):
    """The survey's heights of today bent to the old shore: a hand's breadth under the river, half a metre above it on land."""
    (w, s, e, n), cols, rows, z = terrain["bbox"], terrain["columns"], terrain["rows"], terrain["elevations"]
    at = lambda r, c: metres(w + (e - w) * c / (cols - 1), n - (n - s) * r / (rows - 1))  # noqa: E731
    near = [(r, c, *at(r, c)) for r in range(rows) for c in range(cols) if REACH.bounds[0] - 50 < at(r, c)[0] < REACH.bounds[2] + 50 and REACH.bounds[1] - 50 < at(r, c)[1] < REACH.bounds[3] + 50]
    level = statistics.median(z[r * cols + c] for r, c, x, y in near if contains_xy(filled, x, y))
    wet, dry = dug.buffer(1.5), filled.buffer(1.5)
    changed = 0
    for r, c, x, y in near:
        k = r * cols + c
        if contains_xy(wet, x, y) and z[k] > level:
            z[k], changed = level, changed + 1
        elif contains_xy(dry, x, y) and not contains_xy(wet, x, y) and z[k] < level + .75:
            z[k], changed = level + .75, changed + 1
    print("water level", round(level, 2), "ground bent to the old shore at", changed, "points")


def treeless():
    """Fields, meadows and sand of 1944, in metres: today's trees there came later."""
    return unary_union([Polygon(outer, holes).buffer(0) for outer, *holes in PLAN["open"]])


def sides(root):
    """The strips along the streets of the old centre, where today's lawns lie and only trodden earth did."""
    roads = [LineString(line) for way, line in lines(root).values() if tags(way).get("highway") in ROADS[:7] and len(line) > 1]
    return unary_union([r.intersection(TOWN).buffer(8.5) for r in roads if r.intersects(TOWN)])


def cover(document, bbox, houses, strip, paths=()):
    """Trodden sandy `paths` [(width, line)], today's lawns, the woods and sands of 1944, trodden yards round the houses and gardens everywhere else."""
    west, south = document["origin"]
    step = document["step"]
    def ring(points):  # noqa: E306
        out, x0, y0 = [], 0, 0
        for lon, lat in points:
            x, y = round((lon - west) / step), round((lat - south) / step)
            out += [x - x0, y - y0]
            x0, y0 = x, y
        return out
    def on_strip(row):  # noqa: E306
        points, x, y = [], 0, 0
        for dx, dy in zip(row[1][::2], row[1][1::2]):
            x, y = x + dx, y + dy
            points.append(metres(west + x * step, south + y * step))
        lawn = Polygon(points).buffer(0)
        return lawn.intersects(TOWN) and lawn.intersection(strip).area > .5 * lawn.area
    flat = lambda rings: [ring([lonlat(*p) for p in r]) for r in rings]  # noqa: E731
    a, b, c, d = bbox
    (x0, y0), (x1, y1) = metres(a, b), metres(c, d)
    cells = [box(x, y, min(x + CELL, x1), min(y + CELL, y1)) for x in frange(x0, x1) for y in frange(y0, y1)]
    index, extra = STRtree(cells), []
    def lay(kind, shape):  # noqa: E306
        """Cut to small cells: every scene tile carries whole the surfaces that touch it."""
        for i in sorted(index.query(shape, predicate="intersects")):
            for part in pieces(shape.intersection(cells[i]), "Polygon"):
                if part.area > 1:
                    extra.append([kind, *flat([part.exterior.coords[:-1], *(r.coords[:-1] for r in part.interiors if Polygon(r).area > 60)])])
    for kind, outer, *holes in PLAN["cover"]:
        lay(kind, Polygon(outer, holes).buffer(0))
    if paths:
        lay("sand", unary_union([LineString(line).buffer(width / 2, cap_style="flat", join_style="mitre") for width, line in paths]))
    lay("earth", unary_union([h.buffer(24, quad_segs=2) for h in houses if TOWN.contains(h.centroid)]).buffer(-20, quad_segs=2).simplify(.6))
    lay("earth", strip)
    lay("earth", unary_union([h.buffer(12, quad_segs=2) for h in houses]).buffer(-9, quad_segs=2).simplify(.6))     # yards between houses that stand close, a narrow strip round one that stands alone
    lay("meadow", box(x0, y0, x1, y1).buffer(1))
    return dict(document, areas=[*(row for row in document["areas"] if not on_strip(row)), *extra])


GONE = set(PLAN["streets_gone"])
BASIN = unary_union([Polygon(b) for b in PLAN["basins"]])              # harbour basins that the photographs show, joined to the river
