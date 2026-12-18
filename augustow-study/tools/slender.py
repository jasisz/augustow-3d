"""Replace implausible measured heights of small buildings: a tree crown over a shed reads as a tower.
Usage: python slender.py STUDY SCENE_JSON  (after gugik_heights.py, before typology.py)"""
import json, math, sys
from pathlib import Path
from shapely.geometry import shape

study = Path(sys.argv[1]); scene = json.loads(Path(sys.argv[2]).read_text())
area_path = study / "area.json"; area = json.loads(area_path.read_text())
# Landmarks keep their measurement, and so do reviewed slender structures (the railway water tower).
keep = {e["target"] for e in json.loads((study / "architecture.json").read_text())} | {"building-osm-way-289951617"}
overrides, changed = area["building_overrides"], 0
for f in scene["buildings"]["features"]:
    o = overrides.get(f["id"])
    if not o or "height_m" not in o:
        continue
    if f["id"] in keep:
        if "measured_m" in o:
            o["height_m"] = o.pop("measured_m"); o["height_status"] = "Derived"
        continue
    lat = math.radians(f["geometry"]["coordinates"][0][0][1])
    kx, ky = 111320 * math.cos(lat), 111132
    g = shape(f["geometry"]); box = list(g.minimum_rotated_rectangle.exterior.coords)
    side = lambda a, b: math.hypot((a[0] - b[0]) * kx, (a[1] - b[1]) * ky)
    width, m2 = min(side(box[0], box[1]), side(box[1], box[2])), g.area * kx * ky
    h = o.get("measured_m", o["height_m"])
    if (m2 < 90 and h > max(6.5, 1.6 * width)) or (m2 < 120 and h > 14):
        o["measured_m"] = h
        o["height_m"] = 2.8 if m2 < 30 else 3.4 if m2 < 50 else 5.8
        o["height_status"] = "Estimated"
        o["height_method"] = ("default for a small building: the measured surface (GUGiK NMPT minus NMT) is far taller "
                              "than the footprint is wide, which reads as a tree crown over the roof")
        changed += 1
    elif "measured_m" in o:
        o["height_m"] = o.pop("measured_m")
area_path.write_text(json.dumps(area, ensure_ascii=False, indent=1))
print(changed, "slender heights replaced")
