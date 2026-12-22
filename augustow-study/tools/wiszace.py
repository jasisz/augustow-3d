"""Find windows and doors that hang in the air: thin upright blocks with neither the footprint of their house nor a bigger block behind them.
Usage: python tools/wiszace.py MAP.osm CATALOG.json [metres]"""
import json
import sys
import xml.etree.ElementTree as ET
from math import hypot

from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

KX, KY = 65660, 111132


def outline(ring, front):
    """The footprint in the street frame of the town_house recipe: metres along the front and into the plot."""
    poly = Polygon(ring).buffer(0)
    corners = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
    sides = [(corners[i], corners[(i + 1) % 4]) for i in range(4)]
    a, b = min(sides, key=lambda s: Point((s[0][0] + s[1][0]) / 2, (s[0][1] + s[1][1]) / 2).distance(Point(front)))
    c = poly.minimum_rotated_rectangle.centroid
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    n = hypot(c.x - mx, c.y - my)
    nx, ny = (c.x - mx) / n, (c.y - my) / n
    tx, ty = ny, -nx                                             # to the right of somebody who faces the house, y to the north
    if (b[0] - a[0]) * tx + (b[1] - a[1]) * ty < 0:
        a, b = b, a
    return Polygon([((x - a[0]) * tx + (y - a[1]) * ty, (x - a[0]) * nx + (y - a[1]) * ny) for x, y in ring]).buffer(0)


def hanging(entry, ring, far):
    params = entry["params"]
    house = outline(ring, [entry["anchors"]["front"][0] * KX, entry["anchors"]["front"][1] * KY])
    if entry.get("recipe") == "estate_block":                    # the engine cuts the bodies at the outline
        house = house.intersection(unary_union([box(b["rect_m"][0], b["rect_m"][2], b["rect_m"][1], b["rect_m"][3]) for b in params.get("bodies", [])]).buffer(.05))
    solid, thin = [], []
    for b in params.get("blocks", []):
        t0, t1, d0, d1 = b["rect_m"]
        low, high = b["from_m"], b["to_m"]
        if b.get("shape") == "panel":
            line = b.get("line_m")
            if min(t1 - t0, d1 - d0) > .8 and high - low > 1 and max(b.get("reach_m") or (0, 0)) - min(b.get("reach_m") or (0, 0)) > .8:
                solid.append((box(t0, d0, t1, d1), low, high))    # a body with a drawn cross section: a bay under its own gable
            elif line and high - low >= .7 and low > .7 and max(t1 - t0, d1 - d0) <= 2.6:
                thin.append((box(t0, d0, t1, d1).centroid, low, high, b["color"]))
            continue
        if b.get("shape") not in (None, "prism", "gable", "loft"):
            continue
        if min(t1 - t0, d1 - d0) > .8 and high - low > 1:
            solid.append((box(t0, d0, t1, d1), low, high))
        elif min(t1 - t0, d1 - d0) <= .2 and .5 <= max(t1 - t0, d1 - d0) <= 2.6 and .7 <= high - low <= 3 and low > .7:
            thin.append((box(t0, d0, t1, d1).centroid, low, high, b["color"]))
    solid += [(box(a["rect_m"][0], a["rect_m"][2], a["rect_m"][1], a["rect_m"][3]), 0, a.get("height_m", 3)) for a in params.get("annexes", [])]
    out = []
    for p, low, high, color in thin:
        mid = (low + high) / 2
        near = min([house.distance(p), *(s.distance(p) for s, y0, y1 in solid if y0 - .3 <= mid <= y1 + .3)])
        if near > far:
            out.append((round(p.x, 1), round(p.y, 1), round(low, 1), round(near, 1), color))
    return house, out


def glassy(color):
    r, g, b = (int(color[k:k + 2], 16) for k in (1, 3, 5))
    return b >= r and g >= r - 4 and 40 < r < 115


def settle(entry, ring):
    """Move windows that were drawn in the line of the front to the wall, where the outline stands back there. Returns how many groups moved."""
    house, bad = hanging(entry, ring, .45)
    t_min, d_min, t_max, d_max = house.bounds
    blocks, moved = entry["params"].get("blocks", []), 0
    done = set()
    for k, b in enumerate(blocks):
        if k in done or b.get("shape") or not glassy(b["color"]):
            continue
        t0, t1, d0, d1 = b["rect_m"]
        low, high = b["from_m"], b["to_m"]
        if not any(abs((t0 + t1) / 2 - t) < .11 and abs((d0 + d1) / 2 - d) < .11 and abs(low - y) < .11 for t, d, y, _, _ in bad):
            continue
        flat = t1 - t0 > d1 - d0                                  # a front or back window; else one of the sides
        mid, line = ((t0 + t1) / 2, (d0 + d1) / 2) if flat else ((d0 + d1) / 2, (t0 + t1) / 2)
        small, big = (d_min, d_max) if flat else (t_min, t_max)
        if not small - .2 <= line <= big + .2:                    # before the house: a porch or a bay, not a notch
            continue
        cut = house.intersection(LineString([(mid, -50), (mid, 50)] if flat else [(-50, mid), (50, mid)]))
        if cut.is_empty:
            continue
        at = 1 if flat else 0
        walls = [p[at] for g in getattr(cut, "geoms", [cut]) for p in g.coords]
        wall = min(walls, key=lambda v: abs(v - line))
        way = 1 if wall > line else -1
        shift = wall - line - way * .05
        if not .4 < abs(shift) < 3.4:
            continue
        half = ((t1 - t0) if flat else (d1 - d0)) / 2
        for j, o in enumerate(blocks):
            r = o["rect_m"]
            u0, u1, v0, v1 = (*r[:2], *r[2:]) if flat else (*r[2:], *r[:2])
            if j in done or o.get("shape") or v1 - v0 > .3 or abs((v0 + v1) / 2 - line) > .25 or u0 < mid - half - .6 or u1 > mid + half + .6 or o["from_m"] < low - .7 or o["to_m"] > high + .7:
                continue
            for q in ((2, 3) if flat else (0, 1)):
                r[q] = round(r[q] + shift, 3)
            done.add(j)
        moved += 1
    return moved


def outlines(path):
    root = ET.parse(path).getroot()
    nodes = {e.get("id"): (float(e.get("lon")) * KX, float(e.get("lat")) * KY) for e in root if e.tag == "node"}
    return {e.get("id"): [nodes[n.get("ref")] for n in e.findall("nd") if n.get("ref") in nodes] for e in root if e.tag == "way"}


if __name__ == "__main__":
    far = float(sys.argv[3]) if len(sys.argv) > 3 else .6
    ways = outlines(sys.argv[1])
    for entry in json.loads(open(sys.argv[2]).read()):
        way = entry["target"].split("-")[-1]
        if entry.get("recipe") not in ("town_house", "estate_block") or len(ways.get(way, [])) < 4:
            continue
        house, bad = hanging(entry, ways[way], far)
        if bad:
            print(way, "|", entry.get("name"), "|", len(bad), "|", [round(v, 1) for v in house.bounds], bad[:3])
