"""Print shot.mjs arguments for architecture entries: one street view per entry. Usage: python shoot_entries.py SCENE [name part ...]"""
import json, sys
from math import atan2, cos, degrees, radians
from shapely.geometry import shape
scene = json.load(open(sys.argv[1])); want = [w.lower() for w in sys.argv[2:]]
feats = {b["id"]: b for b in scene["buildings"]["features"]}
out = []
for e in json.load(open("architecture.json")):
    if e["recipe"] != "town_house" or (want and not any(w in e["name"].lower() for w in want)):
        continue
    c = shape(feats[e["target"]]["geometry"]).centroid
    lon, lat = e["anchors"]["front"]
    k = cos(radians(lat))
    heading = (degrees(atan2((c.x - lon) * k, c.y - lat)) + 25) % 360
    slug = e["name"].split(",")[-1].strip().replace(" ", "-").replace(".", "").lower()
    out += [f"views/h-{slug}.png", f"intro=0&hud=0&time=12:30&season=summer&cam={(c.x + lon) / 2:.6f},{(c.y + lat) / 2:.6f},{sys.argv and 36},{heading:.0f},66"]
print("\n".join(out))
