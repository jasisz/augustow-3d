"""Print a building's street frame for the town_house recipe: the front anchor (nearest named road), the front width
and depth, the outline in (t, d) metres and the measured height field (NMPT - NMT) on a (d rows, t columns) grid.
Usage: python street_frame.py STUDY SCENE_JSON WAY_ID[:road name part] ..."""
import json, sys, warnings
from math import hypot
from pathlib import Path
import numpy as np
from pyproj import Transformer
from shapely import contains_xy
from shapely.geometry import shape, Point
from shapely.ops import transform, nearest_points
warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).parent))
from gugik_heights import read_window, bilinear

study = Path(sys.argv[1]); scene = json.loads(Path(sys.argv[2]).read_text())
fwd = Transformer.from_crs(4326, 2180, always_xy=True); inv = Transformer.from_crs(2180, 4326, always_xy=True)
feats = {b["id"]: b for b in scene["buildings"]["features"]}
roads = [(f["properties"].get("name") or "", transform(fwd.transform, shape(f["geometry"]))) for f in scene["geography"]["features"]
         if f["properties"].get("kind") == "road" and f["geometry"]["type"] == "LineString" and f["properties"].get("name")]
for arg in sys.argv[3:]:
    way, _, want = arg.partition(":")
    poly = transform(fwd.transform, shape(feats[f"building-osm-way-{way}"]["geometry"]))
    name, road = min((r for r in roads if want.lower() in r[0].lower()), key=lambda r: r[1].distance(poly))
    anchor = nearest_points(road, poly.centroid)[0]
    rect = poly.minimum_rotated_rectangle; corners = list(rect.exterior.coords)[:4]
    sides = [(corners[i], corners[(i + 1) % 4]) for i in range(4)]
    a, b = min(sides, key=lambda s: Point((s[0][0] + s[1][0]) / 2, (s[0][1] + s[1][1]) / 2).distance(anchor))
    c = rect.centroid; mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    half = hypot(c.x - mx, c.y - my); n = np.array([(c.x - mx) / half, (c.y - my) / half])
    # In PL-1992 x is east and y north; "right of a viewer in the street" is n rotated clockwise.
    t = np.array([n[1], -n[0]])
    if np.dot(np.array(b) - np.array(a), t) < 0: a, b = b, a
    W, D = hypot(b[0] - a[0], b[1] - a[1]), 2 * half
    o = np.array(a)
    lon, lat = inv.transform(anchor.x, anchor.y)
    print(f"== way {way} | front to {name} | anchor [{lon:.7f}, {lat:.7f}] | width {W:.1f} m, depth {D:.1f} m | fill {poly.area / (W * D):.2f} | street {anchor.distance(poly):.1f} m away")
    print("  outline (t, d):", " ".join(f"({np.dot(np.array(p) - o, t):.1f},{np.dot(np.array(p) - o, n):.1f})" for p in list(poly.exterior.coords)[:-1]))
    gx, gy, ground, _ = read_window(study / "gugik/nmt.asc", *[v + s for v, s in zip(poly.bounds, (-20, -20, 20, 20))])
    sx, sy, surf, _ = read_window(study / "gugik/nmpt.asc", *[v + s for v, s in zip(poly.bounds, (-20, -20, 20, 20))])
    step_t = max(1.0, W / 16); step_d = max(1.0, D / 10)
    ts = np.arange(step_t / 2, W, step_t); ds = np.arange(step_d / 2, D, step_d)
    print("       t:", " ".join(f"{v:4.0f}" for v in ts))
    for d in ds:
        pts = o[None, :] + ts[:, None] * t[None, :] + d * n[None, :]
        h = bilinear(sx, sy, surf, pts[:, 0], pts[:, 1]) - bilinear(gx, gy, ground, pts[:, 0], pts[:, 1])
        inside = contains_xy(poly, pts[:, 0], pts[:, 1])
        print(f"  d {d:4.1f}:", " ".join(f"{v:4.1f}" if ok else "   ." for v, ok in zip(h, inside)))
