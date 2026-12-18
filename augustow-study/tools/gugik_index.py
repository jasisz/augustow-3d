"""List the newest GUGiK NMT and NMPT sheets covering the city polygon. Usage: python gugik_index.py city.geojson OUT.json"""
import json, re, sys, urllib.parse, urllib.request
import numpy as np
from pyproj import Transformer
from shapely.geometry import shape, Point
from shapely.ops import transform

BASE = "https://mapy.geoportal.gov.pl/wss/service/PZGIK/{svc}/WMS/SkorowidzeUkladEVRF2007"
city = shape(json.load(open(sys.argv[1]))["geometry"])
metric = transform(Transformer.from_crs(4326, 2180, always_xy=True).transform, city)
w, s, e, n = metric.bounds
sheets = {"NMT": {}, "NMPT": {}}
points = [(x, y) for x in np.arange(w + 300, e, 900) for y in np.arange(s + 300, n, 900)
          if metric.buffer(200).contains(Point(x, y))]
print(len(points), "probe points", file=sys.stderr)
for k, (x, y) in enumerate(points):
    for svc in sheets:
        layers = ",".join(f"Skorowidze{svc}{y}" for y in ("2023iStarsze", "2024", "2025", "2026"))
        q = dict(SERVICE="WMS", VERSION="1.1.1", REQUEST="GetFeatureInfo", LAYERS=layers, QUERY_LAYERS=layers, STYLES="",
                 SRS="EPSG:2180", BBOX=f"{x-50},{y-50},{x+50},{y+50}", WIDTH=101, HEIGHT=101, X=50, Y=50,
                 INFO_FORMAT="text/html", FEATURE_COUNT=50)
        try:
            html = urllib.request.urlopen(BASE.format(svc=svc) + "?" + urllib.parse.urlencode(q), timeout=60).read().decode("utf-8", "replace")
        except Exception as error:
            print("fail", svc, x, y, error, file=sys.stderr); continue
        for m in re.findall(r'\{url:"[^{}]*\}', html):
            rec = dict(re.findall(r'(\w+):"([^"]*)"', m))
            best = sheets[svc].get(rec["godlo"])
            laser = rec.get("zrDanych", "Skaning laserowy") == "Skaning laserowy"
            if svc == "NMT" and not laser:
                continue
            if best is None or rec["aktualnosc"] > best["aktualnosc"]:
                sheets[svc][rec["godlo"]] = rec
json.dump(sheets, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
for svc, d in sheets.items():
    print(svc, len(d), sorted({r["aktualnosc"] for r in d.values()}))
