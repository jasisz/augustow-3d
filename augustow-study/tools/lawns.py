"""Read lawns, meadows and gardens off the GUGiK orthophoto (open data) and write lawns.json for `surveyed_cover_file`.

Usage: python lawns.py STUDY   (uses the pictures cached in STUDY/city/orto by roof_colors.py; fetches nothing)
Green is where the green channel stands out from red and blue. The canopy model (NMPT minus NMT) tells tree crowns from grass:
a small patch that is mostly crown, such as a tree over a pavement, is left out. Short dense grass is `lawn`, the rest `meadow`.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import shapely
from PIL import Image
from pyproj import Transformer
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).parent))
from gugik_heights import header, read_window  # noqa: E402

CROWN_M, SMALL_M2, LEAST_M2, TOLERANCE_M, CELL_M = 2.5, 500, 14, .85, 250
STEP, ORIGIN = 5e-6, (22.9, 53.8)  # about a third of a metre by half a metre
study = Path(sys.argv[1])
back = Transformer.from_crs(2180, 4326, always_xy=True)
sheets = {k: [(p, header(p)) for p in [study / f"gugik/{k}.asc", *sorted((study / "city/gugik").glob(f"{k}_*.asc"))] if p.exists()] for k in ("nmt", "nmpt")}


def heights(kind, x0, y0, n=1000):
    """Metre grid, north row first, NaN where no sheet covers it."""
    out = np.full((n, n), np.nan, dtype=np.float32)
    for path, head in sheets[kind]:
        w, s, e, t = head[:4]
        if e < x0 or w > x0 + n or t < y0 or s > y0 + n:
            continue
        xs, ys, values, _ = read_window(path, x0, y0, x0 + n, y0 + n)
        if not values.size:
            continue
        c, r = np.clip((xs - x0).astype(int), 0, n - 1), np.clip((y0 + n - ys).astype(int), 0, n - 1)
        grid = np.full((n, n), np.nan, dtype=np.float32)
        grid[r[:, None], c[None, :]] = values
        out = np.where(np.isnan(out), grid, out)
    return out


def polygons(mask, x0, y0):
    """Outlines of a metre mask, smoothed, cut into cells so that no outline grows without end."""
    boxes = []
    for r, row in enumerate(mask):
        edge = np.flatnonzero(np.diff(np.r_[0, row.astype(np.int8), 0]))
        if len(edge):
            boxes.append(shapely.box(x0 + edge[::2], y0 + 1000 - r - 1, x0 + edge[1::2], y0 + 1000 - r))
    if not boxes:
        return []
    whole = shapely.make_valid(shapely.simplify(shapely.union_all(np.concatenate(boxes)), TOLERANCE_M))
    cells = [shapely.box(x0 + i, y0 + j, x0 + i + CELL_M, y0 + j + CELL_M) for i in range(0, 1000, CELL_M) for j in range(0, 1000, CELL_M)]
    parts = shapely.get_parts(shapely.intersection(whole, cells))
    return [p for p in shapely.get_parts(parts) if p.geom_type == "Polygon" and p.area >= LEAST_M2]


areas, total = [], {"lawn": 0, "meadow": 0}
for path in sorted((study / "city/orto").glob("orto_*.jpg")):
    i, j = map(int, re.findall(r"\d+", path.stem))
    x0, y0 = i * 1000, j * 1000
    picture = np.asarray(Image.open(path).convert("RGB"), dtype=np.float32)
    r, g, b = (ndimage.gaussian_filter(picture[..., k], 1.2) for k in range(3))
    green = (2 * g - r - b) / (r + g + b + 1)
    mask = (green > .035) & (g > b * 1.04) & (r + g + b > 135)
    mask = ndimage.binary_closing(ndimage.binary_opening(mask), iterations=2)
    mask = mask.reshape(1000, 2, 1000, 2).sum((1, 3)) >= 2
    light = (r + g + b).reshape(1000, 2, 1000, 2).mean((1, 3))
    green = green.reshape(1000, 2, 1000, 2).mean((1, 3))
    tall = np.nan_to_num(heights("nmpt", x0, y0) - heights("nmt", x0, y0)) > CROWN_M
    label, count = ndimage.label(mask)
    if not count:
        continue
    size = np.bincount(label.ravel())
    crown = np.bincount(label.ravel(), tall.ravel()) / np.maximum(size, 1)
    keep = (size >= LEAST_M2) & ~((crown > .55) & (size < SMALL_M2))
    keep[0] = False
    mask = keep[label]
    # Shadows and dark crowns leave holes in a lawn: close the small ones.
    gaps, n = ndimage.label(~mask)
    width, shade = np.bincount(gaps.ravel()), np.bincount(gaps.ravel(), tall.ravel())
    dark = np.bincount(gaps.ravel(), (light < 150).ravel())
    small = ((width < 60) & (shade > .5 * width)) | ((width < 250) & (shade + dark > .6 * width))
    small[0] = False
    mask |= small[gaps]
    weight = ndimage.gaussian_filter(mask.astype(np.float32), 5)
    smooth = ndimage.gaussian_filter(np.where(mask, green, 0), 5) / np.maximum(weight, 1e-3)
    fine = ndimage.binary_opening(mask & (smooth > .085), iterations=2)
    for cover, part in (("meadow", mask), ("lawn", fine)):
        for p in polygons(part, x0, y0):
            total[cover] += p.area
            rings = []
            for ring in (p.exterior, *(h for h in p.interiors if shapely.Polygon(h).area > 6)):
                lon, lat = back.transform(*np.array(ring.coords).T)
                points = np.rint(np.c_[(np.array(lon) - ORIGIN[0]) / STEP, (np.array(lat) - ORIGIN[1]) / STEP]).astype(int)
                points = points[np.r_[True, np.any(np.diff(points, axis=0) != 0, axis=1)]]
                if len(points) > 3:
                    rings.append(np.diff(points, axis=0, prepend=[[0, 0]]).ravel().tolist())
                elif ring is p.exterior:
                    break
            if not rings:
                continue
            areas.append([cover, *rings])
    print(path.stem, len(areas), flush=True)
(study / "lawns.json").write_text(json.dumps(dict(
    source_url="https://www.geoportal.gov.pl/dane/ortofotomapa", license="GUGiK open data",
    method="Green areas derived from the GUGiK orthophoto (0.5 m) and canopy heights", step=STEP, origin=ORIGIN, areas=areas), separators=(",", ":")) + "\n")
print({k: round(v / 1e6, 2) for k, v in total.items()}, "km2", len(areas), "areas", (study / "lawns.json").stat().st_size)
