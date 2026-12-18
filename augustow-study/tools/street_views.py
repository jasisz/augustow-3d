"""List one Street View viewpoint per building of a street: camera on the road, looking at the house.
Usage: python street_views.py STUDY "street name part" [--all]   (skips buildings already in architecture.json)"""
import json, sys, xml.etree.ElementTree as ET
from math import atan2, cos, degrees, radians
from pathlib import Path
from shapely.geometry import LineString, Polygon
from shapely.ops import nearest_points, unary_union

study, want = Path(sys.argv[1]), sys.argv[2]
r = ET.parse(study / "district.osm").getroot()
nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in r.findall("node")}
K = cos(radians(53.845))
xy = lambda p: ((p[0] - 22.98) * 111320 * K, (p[1] - 53.845) * 111132)
ll = lambda x, y: (x / (111320 * K) + 22.98, y / 111132 + 53.845)
done = (study / "architecture.json").read_text()
roads, houses = [], []
for e in r.findall("way"):
    t = {x.get("k"): x.get("v") for x in e.findall("tag")}
    pts = [xy(nodes[n.get("ref")]) for n in e.findall("nd") if n.get("ref") in nodes]
    if "highway" in t and want.lower() in t.get("name", "").lower() and len(pts) > 1:
        roads.append(LineString(pts))
    elif "building" in t and want.lower() in t.get("addr:street", "").lower() and len(pts) > 3:
        houses.append((t.get("addr:housenumber", "?"), e.get("id"), Polygon(pts)))
road = unary_union(roads)
for num, way, poly in sorted(houses, key=lambda h: road.project(h[2].centroid) if road.geom_type == "LineString" else h[2].centroid.x):
    if f"way-{way}\"" in done and "--all" not in sys.argv:
        continue
    cam = nearest_points(road, poly.centroid)[0]; c = poly.centroid
    head = (degrees(atan2(c.x - cam.x, c.y - cam.y)) + 360) % 360
    lon, lat = ll(cam.x, cam.y)
    print(f"{num}\t{way}\t{cam.distance(poly):.0f}m\thttps://www.google.com/maps/@?api=1&map_action=pano&viewpoint={lat:.6f},{lon:.6f}&heading={head:.0f}&pitch=12&fov=90")
