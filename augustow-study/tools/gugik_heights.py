"""Derive a terrain grid and roof heights for the district from GUGiK NMT (1 m) and NMPT (0.5 m) ASCII grids.

Usage: python gugik_heights.py STUDY_DIR SCENE_JSON
Reads STUDY_DIR/gugik/nmt.asc and nmpt.asc (EPSG:2180, PL-EVRF2007-NH), STUDY_DIR/area.json for the window.
Writes STUDY_DIR/terrain.json, STUDY_DIR/gugik/overrides.json and STUDY_DIR/gugik/coverage.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
from pyproj import Transformer
from shapely import contains_xy
from shapely.geometry import shape
from shapely.ops import transform

NMT_URL = "https://opendata.geoportal.gov.pl/NumDaneWys/NMT/82178/82178_1696285_N-34-82-B-d-4-4.asc"
NMPT_URL = "https://opendata.geoportal.gov.pl/NumDaneWys/NMPT/82177/82177_1696252_N-34-82-B-d-4-4.asc"
SPACING_M = 5.0
MARGIN_M = 60.0


def read_window(path, west, south, east, north):
    """Rows north to south. Returns x centres, y centres (descending) and values inside the window."""
    with open(path) as handle:
        head = {}
        for _ in range(6):
            key, value = handle.readline().split()
            head[key.lower()] = float(value)
        cols, rows, cell = int(head["ncols"]), int(head["nrows"]), head["cellsize"]
        x0 = head["xllcenter"] if "xllcenter" in head else head["xllcorner"] + cell / 2
        y0 = head["yllcenter"] if "yllcenter" in head else head["yllcorner"] + cell / 2
        xs = x0 + cell * np.arange(cols)
        ys = y0 + cell * (rows - 1 - np.arange(rows))
        keep_c = np.nonzero((xs >= west) & (xs <= east))[0]
        keep_r = np.nonzero((ys >= south) & (ys <= north))[0]
        out = np.empty((len(keep_r), len(keep_c)), dtype=np.float32)
        if not out.size:
            return xs[keep_c], ys[keep_r], out, cell
        first, last = keep_r[0], keep_r[-1]
        for r in range(rows):
            line = handle.readline()
            if r < first:
                continue
            if r > last:
                break
            out[r - first] = np.array(line.split(), dtype=np.float32)[keep_c]
    out[out == head["nodata_value"]] = np.nan
    return xs[keep_c], ys[keep_r], out, cell


def header(path):
    with open(path) as handle:
        head = {}
        for _ in range(6):
            key, value = handle.readline().split()
            head[key.lower()] = float(value)
    cell = head["cellsize"]
    x0 = head["xllcenter"] if "xllcenter" in head else head["xllcorner"] + cell / 2
    y0 = head["yllcenter"] if "yllcenter" in head else head["yllcorner"] + cell / 2
    return x0, y0, x0 + cell * (head["ncols"] - 1), y0 + cell * (head["nrows"] - 1), cell


def mosaic(paths, west, south, east, north):
    """One grid over the window from every sheet that touches it (sheets share one lattice)."""
    used, cell, x_min, y_max = [], None, None, None
    for path in paths:
        a, b, c, d, size = header(path)
        if c < west or a > east or d < south or b > north:
            continue
        used.append(path)
        cell = size
        x_min = a if x_min is None else min(x_min, a)
        y_max = d if y_max is None else max(y_max, d)
    if not used:
        raise SystemExit("no sheet covers the window")
    first_x = x_min + cell * np.ceil((west - x_min) / cell)
    first_y = y_max - cell * np.ceil((y_max - north) / cell)
    xs = first_x + cell * np.arange(int((east - first_x) / cell) + 1)
    ys = first_y - cell * np.arange(int((first_y - south) / cell) + 1)
    grid = np.full((len(ys), len(xs)), np.nan, dtype=np.float32)
    for path in used:
        px, py, values, _ = read_window(path, west, south, east, north)
        if not values.size:
            continue
        j, i = int(round((px[0] - xs[0]) / cell)), int(round((ys[0] - py[0]) / cell))
        h, w = min(values.shape[0], len(ys) - i), min(values.shape[1], len(xs) - j)
        block = grid[i:i + h, j:j + w]
        grid[i:i + h, j:j + w] = np.where(np.isnan(block), values[:h, :w], block)
    return xs, ys, grid, cell, [p.name for p in used]


def bilinear(xs, ys, grid, x, y):
    cell = xs[1] - xs[0]
    fx = np.clip((x - xs[0]) / cell, 0, len(xs) - 1.001)
    fy = np.clip((ys[0] - y) / cell, 0, len(ys) - 1.001)
    i, j = fy.astype(int), fx.astype(int)
    u, v = fx - j, fy - i
    return (grid[i, j] * (1 - u) * (1 - v) + grid[i, j + 1] * u * (1 - v)
            + grid[i + 1, j] * (1 - u) * v + grid[i + 1, j + 1] * u * v)


def main(study, scene_path):
    study = Path(study)
    area = json.loads((study / "area.json").read_text())
    west, south, east, north = area["bbox"]
    to_metric = Transformer.from_crs(4326, 2180, always_xy=True)
    corners = [to_metric.transform(x, y) for x in (west, east) for y in (south, north)]
    mw, me = min(c[0] for c in corners) - MARGIN_M, max(c[0] for c in corners) + MARGIN_M
    ms, mn = min(c[1] for c in corners) - MARGIN_M, max(c[1] for c in corners) + MARGIN_M
    city = study / "city" / "gugik"
    gx, gy, ground, _, ground_sheets = mosaic([study / "gugik" / "nmt.asc", *sorted(city.glob("nmt_*.asc"))], mw, ms, me, mn)
    sx, sy, surface, scell, surface_sheets = mosaic([study / "gugik" / "nmpt.asc", *sorted(city.glob("nmpt_*.asc"))],
                                                    mw, ms, me, mn)
    empty = int(np.isnan(ground).sum())
    if empty > 0.2 * ground.size:
        raise SystemExit(f"{empty} empty ground cells in the window")
    if empty:
        # Open water has no ground returns: use the lowest measured level, which is the water's edge.
        ground = np.where(np.isnan(ground), np.nanmin(ground), ground)

    width_m = (east - west) * 111320 * np.cos(np.radians((south + north) / 2))
    depth_m = (north - south) * 111132
    columns, rows = int(round(width_m / SPACING_M)) + 1, int(round(depth_m / SPACING_M)) + 1
    lon, lat = np.meshgrid(np.linspace(west, east, columns), np.linspace(north, south, rows))
    x, y = to_metric.transform(lon.ravel(), lat.ravel())
    z = bilinear(gx, gy, ground, np.asarray(x), np.asarray(y))
    terrain = dict(bbox=area["bbox"], columns=columns, rows=rows, elevations=[round(float(v), 2) for v in z],
                   source=f"GUGiK NMT 1 m, {len(ground_sheets)} sheets around N-34-82-B-d-4-4, laser scanning 2025", datum="PL-EVRF2007-NH")
    (study / "terrain.json").write_text(json.dumps(terrain))

    # Roof heights: surface minus ground on the 0.5 m surface cells inside each footprint shrunk by 0.5 m.
    px, py = np.meshgrid(sx, sy)
    above = surface - bilinear(gx, gy, ground, px.ravel(), py.ravel()).reshape(surface.shape)
    scene = json.loads(Path(scene_path).read_text())
    overrides, report, skipped = {}, {}, []
    for feature in scene["buildings"]["features"]:
        poly = transform(to_metric.transform, shape(feature["geometry"]))
        inner = poly.buffer(-0.5)
        if inner.is_empty:
            inner = poly
        a, b, c, d = inner.bounds
        j0, j1 = np.searchsorted(sx, [a, c])
        i0, i1 = np.searchsorted(-sy, [-d, -b])
        if i1 - i0 < 1 or j1 - j0 < 1:
            skipped.append(feature["id"])
            continue
        block = above[i0:i1, j0:j1]
        mask = contains_xy(inner, px[i0:i1, j0:j1], py[i0:i1, j0:j1]) & np.isfinite(block)
        values = block[mask]
        values = values[values > 1.5]
        if len(values) < 12:
            skipped.append(feature["id"])
            continue
        p90, top = float(np.percentile(values, 90)), float(values.max())
        median = float(np.median(values))
        method = "90th percentile of GUGiK NMPT 0.5 m surface minus NMT 1 m ground inside the footprint"
        height = p90
        if p90 > 1.8 * median + 2:
            # A canopy over a low roof lifts the upper percentiles; fall back to the median surface.
            height, method = median, "Median of GUGiK NMPT 0.5 m surface minus NMT 1 m ground (canopy suspected over the roof)"
        overrides[feature["id"]] = dict(
            height_m=round(height, 1), height_status="Derived", height_method=method, url=NMPT_URL)
        report[feature["id"]] = dict(cells=int(len(values)), p50=round(float(np.median(values)), 1),
                                     p90=round(p90, 1), max=round(top, 1),
                                     was=feature["properties"]["height_m"], name=feature["properties"].get("name"))
    (study / "gugik" / "overrides.json").write_text(json.dumps(overrides, indent=1))
    coverage = dict(ground_url=NMT_URL, surface_url=NMPT_URL, ground_sheets=ground_sheets, surface_sheets=surface_sheets, terrain=dict(columns=columns, rows=rows,
                    min_m=round(float(z.min()), 2), max_m=round(float(z.max()), 2)),
                    measured=len(overrides), skipped=skipped, buildings=report)
    (study / "gugik" / "coverage.json").write_text(json.dumps(coverage, indent=1, ensure_ascii=False))
    print(f"{columns} x {rows} ground samples {z.min():.1f}-{z.max():.1f} m, {len(overrides)} measured, "
          f"{len(skipped)} skipped")


if __name__ == "__main__":
    main(*sys.argv[1:3])
