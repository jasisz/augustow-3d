"""The Catholic cemetery on ulica 1 Maja before the war: only its western part, up to a fence that crosses today's
cemetery on the aerial photograph of 26 October 1944 (frame 640); beyond it stood pine wood, with a clearing in its north-eastern corner.
The fence line is read off the photograph, good to some 5 m."""

import random
import xml.etree.ElementTree as ET

O, KX, KY = (22.981364, 53.842906), 65660, 111132
WAY = "245181985"
OLD = [[668.8, 770.7], [647.9, 748.9], [480.9, 574.0], [472.1, 573.5], [414.9, 609.8], [307.8, 753.5], [343.2, 788.1], [450.6, 927.7], [487.7, 975.9]]          # metres east and north of the basilica point
# The new Jewish cemetery (1820) beside it to the north, on the east side of ulica Zarzecze by no. 2A, which was its pre-burial house:
# told by a resident; the bounds are the wooded strip between the road, the Catholic cemetery and the forest path on the photograph of 1944,
# good to some 15 m. Today a lower wood stands on it.
JEWISH = [[310.4, 758.4], [506.2, 996.7], [441.6, 1071.1], [253.3, 899.6]]
HOUSE = "247410245"
BEFORE = {HOUSE: (lambda params: params, "Dom przedpogrzebowy przy cmentarzu żydowskim, ul. Zarzecze 2A",
                  "Before the war the pre-burial house (bet tahara) of the new Jewish cemetery, as a resident tells; the house as it stands today. ")}
WOOD = [[487.7, 975.9], [505.3, 998.6], [558.7, 951.1], [588.6, 993.1], [598.9, 1003.5], [615.7, 1050.8], [724.6, 1018.7], [707.2, 956.4], [710.9, 949.5], [715.9, 940.9], [701.1, 885.6], [687.6, 836.4], [670.3, 772.3], [668.8, 770.7]]


def lonlat(x, y):
    return (O[0] + x / KX, O[1] + y / KY)


def shrink(root):
    """The cemetery's way in the old map gets the outline of 1944."""
    way = next((w for w in root.iter("way") if w.get("id") == WAY), None)
    if way is None:
        return
    for nd in way.findall("nd"):
        way.remove(nd)
    place = list(root).index(way)
    for k, (x, y) in enumerate([*OLD, OLD[0]]):
        ref = f"9001{k % len(OLD):04}"
        if k < len(OLD):
            lon, lat = lonlat(x, y)
            root.insert(place, ET.Element("node", id=ref, version="1", timestamp="2026-12-21T00:00:00Z", lat=f"{lat:.7f}", lon=f"{lon:.7f}"))
            place += 1
        ET.SubElement(way, "nd", ref=ref)
    jewish(root)
    paths(root)


def jewish(root):
    """The Jewish cemetery of 1944 as its own way."""
    way = ET.SubElement(root, "way", id="9001900000", version="1", timestamp="2026-12-21T00:00:00Z")
    first = list(root).index(way)
    for k, (x, y) in enumerate([*JEWISH, JEWISH[0]]):
        ref = f"90019{k % len(JEWISH):04}"
        if k < len(JEWISH):
            lon, lat = lonlat(x, y)
            root.insert(first, ET.Element("node", id=ref, version="1", timestamp="2026-12-21T00:00:00Z", lat=f"{lat:.7f}", lon=f"{lon:.7f}"))
            first += 1
        ET.SubElement(way, "nd", ref=ref)
    for k, v in (("landuse", "cemetery"), ("religion", "jewish"), ("name", "Cmentarz żydowski")):
        ET.SubElement(way, "tag", k=k, v=v)


def paths(root):
    """Today's cemetery alleys that run through the wood of 1944 go."""
    from shapely.geometry import LineString, Polygon
    wood = Polygon(WOOD).buffer(-2)
    nodes = {n.get("id"): ((float(n.get("lon")) - O[0]) * KX, (float(n.get("lat")) - O[1]) * KY) for n in root.iter("node")}
    for way in [w for w in root.findall("way") if any(t.get("k") == "highway" and t.get("v") in ("footway", "path", "service") for t in w.findall("tag"))]:
        line = [nodes[n.get("ref")] for n in way.findall("nd") if n.get("ref") in nodes]
        if len(line) > 1 and LineString(line).intersection(wood).length > .5 * LineString(line).length:
            root.remove(way)


def pines():
    """Pine wood on the eastern part, as on the photograph: a jittered grid, trunks 18-26 m."""
    from shapely.geometry import Point, Polygon
    wood, rng, out = Polygon(WOOD), random.Random(1944), []
    x0, y0, x1, y1 = wood.bounds
    y = y0
    while y < y1:
        x = x0
        while x < x1:
            px, py = x + rng.uniform(-2.5, 2.5), y + rng.uniform(-2.5, 2.5)
            if wood.buffer(-3).contains(Point(px, py)) and rng.random() > .12:
                lon, lat = lonlat(px, py)
                out.append([round(lon, 6), round(lat, 6), round(rng.uniform(18, 26), 1), round(rng.uniform(4, 6), 1), "pine"])
            x += 7.4
        y += 7.4
    return out
