"""Read each ordinary building's roof colour off the GUGiK orthophoto (open data, WMS) and write it to area.json.
Usage: python roof_colors.py STUDY SCENE_JSON [new]   (after typology.py; tiles are cached in STUDY/city/orto)
"new" reads only the buildings that have no such colour yet or were moved onto their walls (tools/missing.py)."""
import json, math, sys, urllib.request
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from pyproj import Transformer
from shapely.geometry import shape
import warnings
from shapely.ops import transform
warnings.filterwarnings("ignore")

WMS = "https://mapy.geoportal.gov.pl/wss/service/PZGIK/ORTO/WMS/StandardResolution"
PX, TILE = 0.5, 1000.0   # metres per pixel, tile edge in metres
study = Path(sys.argv[1]); scene = json.loads(Path(sys.argv[2]).read_text())
area_path = study / "area.json"; area = json.loads(area_path.read_text())
cache = study / "city/orto"; cache.mkdir(parents=True, exist_ok=True)
fwd = Transformer.from_crs(4326, 2180, always_xy=True)
landmarks = {e["target"] for e in json.loads((study / "architecture.json").read_text())}
tiles = {}


def tile(i, j):
    if (i, j) not in tiles:
        path = cache / f"orto_{i}_{j}.jpg"
        if not path.exists():
            x0, y0 = i * TILE, j * TILE
            n = int(TILE / PX)
            url = (f"{WMS}?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=Raster&STYLES=&CRS=EPSG:2180"
                   f"&BBOX={y0},{x0},{y0 + TILE},{x0 + TILE}&WIDTH={n}&HEIGHT={n}&FORMAT=image/jpeg")
            request = urllib.request.Request(url, headers={"User-Agent": "tyaicoon-study/0.1 (local city study)"})
            path.write_bytes(urllib.request.urlopen(request, timeout=120).read())
        tiles[(i, j)] = np.asarray(Image.open(path).convert("RGB"), dtype=np.float32)
    return tiles[(i, j)]


overrides, done, skipped = area["building_overrides"], 0, 0
for f in scene["buildings"]["features"]:
    if f["id"] in landmarks or f["geometry"]["type"] != "Polygon":
        continue
    if sys.argv[3:] == ["new"] and "roof_color_method" in overrides.get(f["id"], {}).get("finish", {}) and "footprint_moved_m" not in f["properties"]:
        continue
    poly = transform(fwd.transform, shape(f["geometry"]))
    inner = poly.buffer(-1.2)
    if inner.is_empty or inner.geom_type != "Polygon":
        inner = poly
    c = inner.centroid
    i, j = math.floor(c.x / TILE), math.floor(c.y / TILE)
    image = tile(i, j); n = image.shape[0]
    ring = [((x - i * TILE) / PX, n - (y - j * TILE) / PX) for x, y in inner.exterior.coords]
    mask = Image.new("1", (n, n), 0); ImageDraw.Draw(mask).polygon(ring, fill=1)
    pixels = image[np.asarray(mask, dtype=bool)]
    if len(pixels) < 12:
        skipped += 1; continue
    light = pixels.sum(axis=1)
    pixels = pixels[light >= np.percentile(light, 35)]            # drop the shaded slope and cast shadows
    r, g, b = np.median(pixels, axis=0)
    green = np.mean((pixels[:, 1] > pixels[:, 0] * 1.06) & (pixels[:, 1] > pixels[:, 2] * 1.06))
    if green > 0.45 or (g > r * 1.05 and g > b * 1.08):           # a tree crown over the roof: keep the type's colour
        skipped += 1; continue
    import colorsys
    h, sat, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    # The orthophoto is bright, hazy and slightly blue: deepen real colours, neutralise greys, darken everything.
    if 0.42 < h < 0.78 and sat < 0.34:      # grey sheet and felt read bluish from the air
        sat, v = sat * 0.22, v * 0.72
    elif 0.035 < sat <= 0.13 and v < 0.74 and (h > 0.8 or h < 0.06):    # brown sheet: the blue haze leaves little of its colour
        h, sat, v = 0.045, 0.22 + 1.2 * sat, v * 0.62
    elif sat > 0.13:                        # tile and painted sheet
        sat, v = min(0.8, sat * 1.9), v * 0.66
    else:
        sat, v = sat * 0.45, v * 0.74
    rgb = np.clip(np.array(colorsys.hsv_to_rgb(h, sat, v)) * 255, 35, 205)
    o = overrides.setdefault(f["id"], {})
    o.setdefault("url", WMS)
    finish = o.setdefault("finish", {})
    finish["roof_color"] = "#%02x%02x%02x" % tuple(int(v) for v in rgb)
    finish["roof_color_status"] = "Derived"
    finish["roof_color_method"] = "median of the sunlit roof pixels on the GUGiK orthophoto (WMS StandardResolution, 0.5 m)"
    done += 1
area_path.write_text(json.dumps(area, ensure_ascii=False, indent=1))
print(done, "roof colours read,", skipped, "kept (tree cover or too small),", len(tiles), "orthophoto tiles")
