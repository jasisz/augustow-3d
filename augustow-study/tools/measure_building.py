"""Measure buildings from GUGiK NMPT - NMT in their own oriented frame.
Usage: python measure_building.py STUDY SCENE_JSON WAY_ID [WAY_ID ...]
Prints the oriented size, the bearing of the long axis and median height profiles across and along it."""
import json, sys, warnings
from pathlib import Path
import numpy as np
from pyproj import Transformer
from shapely import contains_xy
from shapely.geometry import shape
from shapely.ops import transform
warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).parent))
from gugik_heights import mosaic, bilinear

study = Path(sys.argv[1]); scene = json.loads(Path(sys.argv[2]).read_text())
t = Transformer.from_crs(4326, 2180, always_xy=True)
feats = {b["id"]: b for b in scene["buildings"]["features"]}
polys = {w: transform(t.transform, shape(feats[f"building-osm-way-{w}"]["geometry"])) for w in sys.argv[3:]}
NMT = [study / "gugik/nmt.asc", *sorted((study / "city/gugik").glob("nmt_*.asc"))]
NMPT = [study / "gugik/nmpt.asc", *sorted((study / "city/gugik").glob("nmpt_*.asc"))]
for way, poly in polys.items():
    window = [v + s for v, s in zip(poly.bounds, (-30, -30, 30, 30))]
    gx, gy, ground, _, _ = mosaic(NMT, *window); sx, sy, surf, _, _ = mosaic(NMPT, *window)
    rect = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
    e = [np.array(rect[(i + 1) % 4]) - np.array(rect[i]) for i in range(4)]
    i = int(np.argmax([np.linalg.norm(v) for v in e[:2]]))
    L, W = np.linalg.norm(e[i]), np.linalg.norm(e[(i + 1) % 2])
    u = e[i] / L; v = np.array([-u[1], u[0]]); c0 = np.array(poly.minimum_rotated_rectangle.centroid.coords[0])
    ss = np.arange(-L / 2 + 0.25, L / 2, 0.5); cs = np.arange(-W / 2 + 0.25, W / 2, 0.5)
    S, C = np.meshgrid(ss, cs, indexing="ij")
    X = c0[0] + u[0] * S + v[0] * C; Y = c0[1] + u[1] * S + v[1] * C
    h = (bilinear(sx, sy, surf, X.ravel(), Y.ravel()) - bilinear(gx, gy, ground, X.ravel(), Y.ravel())).reshape(S.shape)
    h[~contains_xy(poly, X, Y)] = np.nan
    cross = np.nanmedian(h, axis=0); along = np.nanmedian(h, axis=1)
    p = feats[f"building-osm-way-{way}"]["properties"]
    step_c = max(1, len(cs) // 14); step_s = max(1, len(ss) // 20)
    print(f"== way {way} {p.get('name') or ''} | {L:.1f} x {W:.1f} m | long axis bearing {np.degrees(np.arctan2(u[0], u[1])) % 180:.0f} deg"
          f" | area {poly.area:.0f} m2 | rect fill {poly.area / (L * W):.2f} | floors {p.get('floors')} | max {np.nanmax(h):.1f} p95 {np.nanpercentile(h, 95):.1f}")
    print("  across (median along the long axis):", " ".join(f"{x:.0f}" if np.isfinite(x) else "." for x in cross[::step_c]))
    print("  along  (median across):             ", " ".join(f"{x:.0f}" if np.isfinite(x) else "." for x in along[::step_s]))
    edge = np.nanmedian(np.concatenate([cross[:3], cross[-3:]])); ends = np.nanmedian(np.concatenate([along[:3], along[-3:]]))
    print(f"  ridge {np.nanmax(cross):.1f} m, long-side eave about {edge:.1f} m, end level about {ends:.1f} m, mid-along {np.nanmedian(along[len(along)//3:2*len(along)//3]):.1f} m")
