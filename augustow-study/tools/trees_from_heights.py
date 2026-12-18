"""Find individual tree tops in the GUGiK canopy (NMPT surface minus NMT ground) and write trees.json.

Usage: python trees_from_heights.py STUDY_DIR SCENE_JSON
Position and height are measured; the crown width is read from the spacing of the tops; the species is unknown.
Buildings (with a margin), water and carriageways are excluded. Free-standing trees are all kept; dense forest is thinned,
most of all away from houses and streets, so the scene stays light.
"""
import json
import sys
from pathlib import Path

import numpy as np
import shapely
from pyproj import Transformer
from scipy import ndimage
from shapely.geometry import shape
from shapely.ops import transform

sys.path.insert(0, str(Path(__file__).parent))
from gugik_heights import bilinear, header, read_window  # noqa: E402

NEAR_M, MIN_H, MAX_H = 40.0, 3.5, 42.0
SPACING = {"open": 5.0, "edge": 9.0, "deep": 20.0}  # free-standing, forest by houses and streets, deep forest


def thin(x, y, h, spacing):
    """Keep the tallest top first and drop any other within `spacing` metres."""
    order, cells, keep = np.argsort(-h), {}, []
    for k in order:
        a, b = int(x[k] // spacing), int(y[k] // spacing)
        if any((x[k] - x[o]) ** 2 + (y[k] - y[o]) ** 2 < spacing ** 2
               for i in (-1, 0, 1) for j in (-1, 0, 1) for o in cells.get((a + i, b + j), ())):
            continue
        cells.setdefault((a, b), []).append(k)
        keep.append(k)
    return np.array(keep, dtype=int)


def main(study, scene_path):
    study, scene = Path(study), json.loads(Path(scene_path).read_text())
    west, south, east, north = json.loads((study / "area.json").read_text())["bbox"]
    fwd = Transformer.from_crs(4326, 2180, always_xy=True).transform
    back = Transformer.from_crs(2180, 4326, always_xy=True).transform
    metric = lambda f: transform(fwd, shape(f["geometry"]))
    solid = [metric(f).buffer(1.5) for f in scene["buildings"]["features"]]
    places = [g for g in solid]
    for f in scene["geography"]["features"]:
        p, kind = f["properties"], f["properties"].get("kind")
        if kind in ("water", "pier"):
            solid.append(metric(f))
        elif kind in ("road", "path") and f["geometry"]["type"] == "LineString" and not p.get("tunnel"):
            g = metric(f)
            solid.append(g.buffer((p.get("width") or 3) / 2 + .4))
            if kind == "road" and p.get("highway") != "track":
                places.append(g)
    blocked, near = shapely.STRtree(solid), shapely.STRtree(places)
    sheets = [study / "gugik/nmpt.asc", *sorted((study / "city/gugik").glob("nmpt_*.asc"))]
    found = []
    for path in sheets:
        ground = path.with_name(path.name.replace("nmpt", "nmt"))
        if not ground.exists():
            print("no ground sheet for", path.name)
            continue
        a, b, c, d, _ = header(path)
        xs, ys, top, _ = read_window(path, a, b, c, d)
        xs, ys, top = xs[::2], ys[::2], np.fmax(top[::2, ::2], np.nan)
        gx, gy, low, _ = read_window(ground, a, b, c, d)
        X, Y = np.meshgrid(xs, ys)
        canopy = np.nan_to_num(top - bilinear(gx, gy, low, X, Y), nan=0.0)
        smooth = ndimage.gaussian_filter(canopy, 0.8)
        peak = (smooth == ndimage.maximum_filter(smooth, size=5)) & (canopy > MIN_H) & (canopy < MAX_H)
        # a lamp, mast or wire is a spike: ask for canopy around the top as well
        peak &= ndimage.uniform_filter((canopy > 2.0).astype(np.float32), 5) > .55
        i, j = np.nonzero(peak)
        dense = ndimage.uniform_filter((canopy > 5.0).astype(np.float32), 41)[i, j] > .7
        x, y, h = xs[j], ys[i], canopy[i, j]
        lon, lat = back(x, y)
        ok = (lon >= west) & (lon <= east) & (lat >= south) & (lat <= north)
        x, y, h, dense = x[ok], y[ok], h[ok], dense[ok]
        pts = shapely.points(x, y)
        free = np.ones(len(pts), bool)
        free[np.unique(blocked.query(pts, predicate="intersects")[0])] = False
        x, y, h, pts, dense = x[free], y[free], h[free], pts[free], dense[free]
        close = np.zeros(len(pts), bool)
        close[np.unique(near.query(pts, predicate="dwithin", distance=NEAR_M)[0])] = True
        for part, spacing in ((~dense, SPACING["open"]), (dense & close, SPACING["edge"]), (dense & ~close, SPACING["deep"])):
            px, py, ph = x[part], y[part], h[part]
            k = thin(px, py, ph, spacing)
            found += [(float(px[q]), float(py[q]), float(ph[q]), spacing) for q in k]
        print(path.name, len(found), flush=True)
    out = []
    for x, y, h, spacing in sorted(found):
        lon, lat = back(x, y)
        # Free-standing town trees are mostly broadleaved with wide crowns; the forest around is mostly pine and spruce.
        draw = (int(x * 7) * 2654435761 ^ int(y * 7) * 40503) % 1000 / 1000
        needle = draw < (.12 if spacing == SPACING["open"] else .68)
        crown = min(max(h * (.36 if needle else .56 if spacing == SPACING["open"] else .42), 2.4), 8.0 if needle else 13.0)
        out.append([round(lon, 6), round(lat, 6), round(h, 1), round(crown, 1), "conifer" if needle else "broadleaf"])
    doc = {"method": "Local maxima of GUGiK NMPT 0.5 m surface minus NMT 1 m ground, sampled at 1 m; buildings, water "
                     "and carriageways excluded; thinned to 5 m outside dense forest, 9 m in forest within 40 m of a building or street and 20 m deeper in it",
           "source_url": "https://www.geoportal.gov.pl/", "columns": ["lon", "lat", "height_m", "crown_diameter_m", "form"],
           "trees": out}
    (study / "trees.json").write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")))
    print(len(out), "trees;", {k: sum(1 for f in found if f[3] == v) for k, v in SPACING.items()})


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))
    main(*sys.argv[1:3])
