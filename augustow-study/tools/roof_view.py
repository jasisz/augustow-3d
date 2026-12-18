"""Look at a roof from above: orthophoto crop and height picture of one building, north up.
Usage: python roof_view.py STUDY SCENE WAY OUT.png   (orthophoto tiles must already be in STUDY/city/orto)"""
import json, sys, warnings
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform
warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).parent))
from gugik_heights import mosaic

study, scene, way, out = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text()), sys.argv[3], sys.argv[4]
fwd = Transformer.from_crs(4326, 2180, always_xy=True)
feat = next(b for b in scene["buildings"]["features"] if b["id"] == f"building-osm-way-{way}")
poly = transform(fwd.transform, shape(feat["geometry"]))
w, s, e, n = (v + d for v, d in zip(poly.bounds, (-8, -8, 8, 8)))
K = 16  # pixels per metre in the output
i, j = int(w // 1000), int(s // 1000)
tile = Image.open(study / f"city/orto/orto_{i}_{j}.jpg").convert("RGB")
box = ((w - i * 1000) / 0.5, (1000 - (n - j * 1000)) / 0.5, (e - i * 1000) / 0.5, (1000 - (s - j * 1000)) / 0.5)
size = (int((e - w) * K), int((n - s) * K))
photo = tile.crop(tuple(int(v) for v in box)).resize(size, Image.LANCZOS)
xs, ys, surf, _, _ = mosaic([study / "gugik/nmpt.asc", *sorted((study / "city/gugik").glob("nmpt_*.asc"))], w, s, e, n)
lo, hi = np.nanpercentile(surf, 30), np.nanpercentile(surf, 99.5)
g = np.clip((np.nan_to_num(surf, nan=lo) - lo) / (hi - lo), 0, 1)
gy, gx = np.gradient(np.nan_to_num(surf, nan=lo))
shade = np.clip(0.55 + 0.9 * (gx - gy) / 2, 0, 1)
rgb = np.stack([g * 255 * shade, (0.35 + 0.65 * g) * 200 * shade, (1 - g) * 160 * shade + 40], axis=-1).astype(np.uint8)
height = Image.fromarray(rgb).resize(size, Image.NEAREST)
sheet = Image.new("RGB", (size[0] * 2 + 10, size[1]), "white"); sheet.paste(photo, (0, 0)); sheet.paste(height, (size[0] + 10, 0))
d = ImageDraw.Draw(sheet)
for off in (0, size[0] + 10):
    d.line([(off + (x - w) * K, (n - y) * K) for x, y in poly.exterior.coords], fill=(255, 255, 0), width=2)
sheet.save(out); print(out, sheet.size, f"heights {lo:.1f}..{hi:.1f} m a.s.l.")
