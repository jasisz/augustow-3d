"""Lay the German aerial photograph of 30 October 1944 (NARA, RG 373, GX 12391 SD, exposure 639) over today's plan.

The photograph itself is not in the repository; pass its path. Writes a north-up crop with today's outlines for looking at.
python tools/aerial1944.py PHOTO OUT.png west south east north [outline width]
"""
import json
import sys
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image, ImageDraw, ImageOps

# Street crossings seen in both: photograph pixel, longitude and latitude.
POINTS = json.loads(open("heritage/aerial1944.json").read())
LON, LAT = 22.988, 53.845
metres = lambda lon, lat: ((lon - LON) * 65700, (lat - LAT) * 111300)  # noqa: E731


def fit():
    a = np.array([[*metres(*p["place"]), 1] for p in POINTS])
    b = np.array([p["pixel"] for p in POINTS])
    m, *_ = np.linalg.lstsq(a, b, rcond=None)
    return m, np.hypot(*(a @ m - b).T)


if __name__ == "__main__":
    m, error = fit()
    print("residual px", dict(zip([p["name"] for p in POINTS], error.round(1).tolist())), "scale px/m", np.sqrt(abs(np.linalg.det(m[:2]))).round(2))
    photo, out, (w, s, e, n) = sys.argv[1], sys.argv[2], map(float, sys.argv[3:7])
    (x0, y0), (x1, y1) = metres(w, s), metres(e, n)
    k = 1900 / max(x1 - x0, y1 - y0)
    size = (int((x1 - x0) * k), int((y1 - y0) * k))
    to = lambda x, y: np.array([x0 + x / k, y1 - y / k, 1]) @ m  # noqa: E731
    o, ex, ey = to(0, 0), to(1, 0) - to(0, 0), to(0, 1) - to(0, 0)
    image = Image.open(photo).convert("L").transform(size, Image.AFFINE, (ex[0], ey[0], o[0], ex[1], ey[1], o[1]), Image.BICUBIC)
    image = ImageOps.autocontrast(image, 1).convert("RGB")
    draw = ImageDraw.Draw(image)
    root = ET.parse("district.osm").getroot()
    nodes = {v.get("id"): (float(v.get("lon")), float(v.get("lat"))) for v in root.iter("node")}
    for way in root.iter("way"):
        t = {v.get("k"): v.get("v") for v in way.findall("tag")}
        if "building" not in t and t.get("highway") not in ("primary", "secondary", "tertiary", "residential", "living_street"):
            continue
        line = [((x - x0) * k, (y1 - y) * k) for x, y in (metres(*nodes[v.get("ref")]) for v in way.findall("nd") if v.get("ref") in nodes)]
        if len(line) > 1 and any(-50 < x < size[0] + 50 and -50 < y < size[1] + 50 for x, y in line):
            draw.line(line, fill="#ff5030" if "building" in t else "#30c0ff", width=int(sys.argv[7]) if len(sys.argv) > 7 else 1)
            if "building" in t and "addr:housenumber" in t:
                draw.text((sum(x for x, _ in line) / len(line) - 8, sum(y for _, y in line) / len(line) - 5), t["addr:housenumber"], fill="#ffff40")
    image.save(out)
