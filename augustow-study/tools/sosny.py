"""Woods around Augustów are pine woods: the Puszcza Augustowska is mostly Scots pine. Trees found in the canopy model have no species,
so inside every mapped wood (landuse=forest, natural=wood) their form is drawn again: three in four pines, one in ten spruce, the rest broadleaf.
Trees in gardens, parks and streets keep their forms. The draw depends only on the tree's place, so running this twice changes nothing.

Usage: python sosny.py   (rewrites trees.json in the study folder)
"""
import json
import xml.etree.ElementTree as ET
from pathlib import Path

import shapely
from shapely.geometry import Polygon
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent.parent
PINE, SPRUCE = .75, .85


def woods(osm):
    root = ET.parse(osm).getroot()
    nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    ways = {w.get("id"): [nodes[n.get("ref")] for n in w.findall("nd") if n.get("ref") in nodes] for w in root.iter("way")}
    out = []
    for element in root:
        tags = {t.get("k"): t.get("v") for t in element.findall("tag")}
        if tags.get("landuse") != "forest" and tags.get("natural") != "wood":
            continue
        rings = [ways.get(element.get("id"), [])] if element.tag == "way" else [ways.get(m.get("ref"), []) for m in element.findall("member")
                                                                               if m.get("type") == "way" and m.get("role") == "outer"]
        out += [Polygon(r).buffer(0) for r in rings if len(r) > 3]
    return unary_union(out)


def draw(lon, lat):
    return (round(lon * 1e6) * 2654435761 ^ round(lat * 1e6) * 40503) % 1000 / 1000


def main():
    path = HERE / "trees.json"
    doc = json.loads(path.read_text())
    forest = woods(HERE / "district.osm")
    shapely.prepare(forest)
    inside = shapely.contains_xy(forest, [t[0] for t in doc["trees"]], [t[1] for t in doc["trees"]])
    count = {}
    for tree, wood in zip(doc["trees"], inside):
        if not wood:
            continue
        d, h = draw(tree[0], tree[1]), tree[2]
        form = "pine" if d < PINE else "conifer" if d < SPRUCE else "broadleaf"
        tree[3] = round(min(max(h * {"pine": .3, "conifer": .36, "broadleaf": .42}[form], 2.4), {"pine": 7.0, "conifer": 8.0, "broadleaf": 13.0}[form]), 1)
        tree[4] = form
        count[form] = count.get(form, 0) + 1
    doc["method"] = doc["method"].split("; in mapped woods")[0] + "; in mapped woods the form is drawn: 75% pine, 10% spruce, 15% broadleaf"
    path.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")))
    print(sum(inside), "trees in woods", count)


if __name__ == "__main__":
    main()
