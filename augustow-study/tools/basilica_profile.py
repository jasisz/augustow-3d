"""Print the basilica's measured height field (NMPT - NMT) in its own axis frame: s from the front, c across."""
import json, sys
from pathlib import Path
import numpy as np
from pyproj import Transformer
from shapely.geometry import shape, Polygon
from shapely.ops import transform
sys.path.insert(0, str(Path(__file__).parent))
from gugik_heights import read_window, bilinear

study = Path(sys.argv[1]); scene = json.loads(Path(sys.argv[2]).read_text()); step = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
f = next(b for b in scene["buildings"]["features"] if b["id"] == "building-osm-way-220584432")
t = Transformer.from_crs(4326, 2180, always_xy=True)
poly = transform(t.transform, shape(f["geometry"]))
w, s, e, n = poly.bounds
gx, gy, ground, _ = read_window(study / "gugik/nmt.asc", w - 40, s - 40, e + 40, n + 40)
sx, sy, surf, _ = read_window(study / "gugik/nmpt.asc", w - 40, s - 40, e + 40, n + 40)
rect = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
sides = sorted(((np.hypot(rect[(i+1)%4][0]-rect[i][0], rect[(i+1)%4][1]-rect[i][1]), i) for i in range(4)), reverse=True)
i = sides[0][1]; a, b = np.array(rect[i]), np.array(rect[(i+1) % 4])
u = (b - a) / np.linalg.norm(b - a)
if u[1] > 0: u = -u            # front is the northern end: s grows southwards
centre = np.array(poly.minimum_rotated_rectangle.centroid.coords[0])
v = np.array([-u[1], u[0]])    # across
if v[0] < 0: v = -v            # c grows eastwards
L = sides[0][0]; W = sides[2][0]
print(f"axis length {L:.1f} m, width {W:.1f} m, u(E,N)=({u[0]:.3f},{u[1]:.3f}), bearing of front {np.degrees(np.arctan2(-u[0], -u[1])) % 360:.1f} deg, ground {np.nanmedian(ground):.1f} m")
ss = np.arange(-L/2 - 4, L/2 + 4 + 1e-6, step); cs = np.arange(-W/2 - 4, W/2 + 4 + 1e-6, step)
S, C = np.meshgrid(ss, cs, indexing="ij")
X = centre[0] + u[0]*S + v[0]*C; Y = centre[1] + u[1]*S + v[1]*C
h = bilinear(sx, sy, surf, X.ravel(), Y.ravel()) - bilinear(gx, gy, ground, X.ravel(), Y.ravel())
h = h.reshape(S.shape)
print("rows: s from front (m); columns: c west->east", [round(float(c)) for c in cs[::4]])
for k, row in enumerate(h):
    print(f"{ss[k]+L/2:5.1f} " + " ".join(f"{int(round(x)):2d}" if np.isfinite(x) else " ." for x in row))
np.save(study / "gugik/basilica_h.npy", h)
json.dump(dict(L=L, W=W, u=u.tolist(), v=v.tolist(), centre=centre.tolist(), step=step, max=float(np.nanmax(h))), open(study / "gugik/basilica_frame.json", "w"))
print("max height", round(float(np.nanmax(h)), 1))
