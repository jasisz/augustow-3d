"""Find pitched roofs whose ridge runs across the measured one.

Compares every gable or hip roof part in architecture.json with the GUGiK height models (surface minus ground) inside its rectangle and
lists the parts for which the other ridge direction fits clearly better. Usage: python tools/roof_check.py [WAY_ID ...]
"""
import json
import sys
import warnings
from math import hypot
from pathlib import Path

import numpy as np
from pyproj import Transformer
from shapely.geometry import Point, shape
from shapely.ops import transform

warnings.filterwarnings("ignore")
sys.path.insert(0, "tools")
from gugik_heights import bilinear, mosaic  # noqa: E402

forward = Transformer.from_crs(4326, 2180, always_xy=True)
scene = json.loads(Path("../Tyaicoon/generated/augustow-rynek/scene.json").read_text())
plans = {b["id"]: b for b in scene["buildings"]["features"]}
grids = [sorted(Path("city/gugik").glob(f"{kind}_*.asc")) for kind in ("nmt", "nmpt")]


def check(entry):
    poly = transform(forward.transform, shape(plans[entry["target"]]["geometry"]))
    front = Point(*forward.transform(*entry["anchors"]["front"]))
    corners = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
    a, b = min(((corners[i], corners[(i + 1) % 4]) for i in range(4)), key=lambda s: Point((s[0][0] + s[1][0]) / 2, (s[0][1] + s[1][1]) / 2).distance(front))
    c, mx, my = poly.minimum_rotated_rectangle.centroid, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    half = hypot(c.x - mx, c.y - my)
    n = np.array([(c.x - mx) / half, (c.y - my) / half])
    t = np.array([n[1], -n[0]])
    if np.dot(np.array(b) - np.array(a), t) < 0:
        a, b = b, a
    width, depth, o = hypot(b[0] - a[0], b[1] - a[1]), 2 * half, np.array(a)
    window = [v + s for v, s in zip(poly.bounds, (-20, -20, 20, 20))]
    gx, gy, ground, *_ = mosaic([Path("gugik/nmt.asc"), *grids[0]], *window)
    sx, sy, surface, *_ = mosaic([Path("gugik/nmpt.asc"), *grids[1]], *window)
    for part in entry["params"].get("roof", {}).get("parts") or []:
        if part["kind"] not in ("gable", "hip", "half_hip"):
            continue
        t0, t1, d0, d1 = part.get("rect_m") or (0, width, 0, depth)
        along = part.get("ridge", "parallel")
        if min(t1 - t0, d1 - d0) < 5:
            continue
        ts, ds = np.meshgrid(np.arange(t0 + .75, t1 - .5, .5), np.arange(d0 + .75, d1 - .5, .5))
        points = o + ts.reshape(-1, 1) * t + ds.reshape(-1, 1) * n
        h = bilinear(sx, sy, surface, *points.T) - bilinear(gx, gy, ground, *points.T)
        keep = h > 2.5
        if keep.mean() < .8:
            continue
        # The fall from the ridge in the middle to both eaves, for each direction.
        fit = {}
        for name, v, lo, hi in (("parallel", ds, d0, d1), ("perpendicular", ts, t0, t1)):
            x = np.abs(v.reshape(-1)[keep] - (lo + hi) / 2)
            slope, _ = np.polyfit(x, h[keep], 1)
            fit[name] = (-slope * (hi - lo) / 2, np.corrcoef(x, h[keep])[0, 1])
        other = "perpendicular" if along == "parallel" else "parallel"
        if fit[other][0] > 1 and fit[other][1] < -.5 and fit[other][1] < fit[along][1] - .3:
            yield along, fit[along], fit[other], [round(v, 1) for v in (t0, t1, d0, d1)]


if __name__ == "__main__":
    wanted = set(sys.argv[1:])
    for entry in json.loads(Path("architecture.json").read_text()):
        way = entry["target"].rsplit("-", 1)[-1]
        if entry["recipe"] != "town_house" or entry["target"] not in plans or wanted and way not in wanted or "frame_turn_deg" in entry["params"]:
            continue
        for along, mine, other, rect in check(entry):
            print(f"{way} {entry['name']}: ridge {along} in the model, falls {mine[0]:.1f} m (r {mine[1]:.2f}); the other way {other[0]:.1f} m (r {other[1]:.2f}); part {rect}")
