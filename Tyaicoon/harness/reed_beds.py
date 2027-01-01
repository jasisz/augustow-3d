# SPDX-License-Identifier: GPL-3.0-or-later
"""Reed beds along a shore, in an area that opts in with `"reed_beds_file": "FILE"` (docs/WATER.md).

A map draws the water up to the solid bank, while a lake looks open only as far as its reeds. The open water then ends at
the beds of the survey and the ground under them, which is the land cover `reed`, lies just above the water. Piers keep the
bank they were mapped to, as this runs after them."""

import json

import numpy as np
from shapely import STRtree, contains_xy, transform, union_all
from shapely.geometry import mapping, shape

from .buildings import projection
from .hydrography import parts

ABOVE_WATER_M = 0.04  # the floor of a bed stands this much over the drawn water, so that no step is seen at its edge
SHORE_M = 6  # a bed on the bank this near to the water stands on the same level
POOL_M2 = 20  # water cut off by a bed and smaller than this belongs to the bed


def read(document, bounds, metres):
    """Beds of a survey file (the format of `surveyed_cover_file`, with the cover `reed` only) in local metres."""
    from .land_cover import surveyed_cover

    found = []
    for _, properties, polygon in surveyed_cover(document):
        if properties["cover"] != "reed":
            raise ValueError(f"A reed bed file holds reeds only, not {properties['cover']}")
        if polygon.intersects(bounds):
            # Beyond the area there is no ground to stand on: the water goes on there.
            found += parts(transform(polygon.intersection(bounds), metres, interleaved=False), "Polygon")
    return found


def plant(document, bbox, features, layer, terrain):
    """Cut the beds out of the open water of `features` and `layer` (the same surfaces, changed in place).

    Returns (terrain with the floor of the beds raised, land cover features of the beds, report)."""
    from shapely.geometry import box

    metres, wgs84 = projection(bbox)
    beds = read(document, box(*bbox), metres)
    if not beds:
        return terrain, [], dict(beds=0)
    index, pools, cut_m2 = STRtree(beds), [], 0.0
    lattice = np.array(terrain["elevations"], float).reshape(terrain["rows"], terrain["columns"])
    w, s, e, n = terrain["bbox"]
    xs, ys = np.linspace(w, e, terrain["columns"]), np.linspace(n, s, terrain["rows"])
    reach = np.hypot(*np.subtract(metres(xs[1], ys[1]), metres(xs[0], ys[0])))
    raised = np.zeros(lattice.shape, bool)
    replaced = {}
    for f in layer["features"]:
        p = f["properties"]
        if p["role"] != "surface" or p.get("underground"):
            continue
        water = transform(shape(f["geometry"]), metres, interleaved=False)
        near = [beds[i] for i in sorted(index.query(water, predicate="dwithin", distance=SHORE_M))]
        if not near:
            continue
        reeds = union_all(near)
        open_parts = sorted(parts(water.difference(reeds), "Polygon"), key=lambda g: -g.area)
        pools += [g for g in open_parts if g.area < POOL_M2]
        open_parts = [g for g in open_parts if g.area >= POOL_M2]
        if not open_parts:
            continue  # a pond all grown over stays water: nothing would tell where it lies
        cut_m2 += water.area - sum(g.area for g in open_parts)
        replaced[f["id"]] = [mapping(transform(g, wgs84, interleaved=False)) for g in open_parts]
        if level := p.get("level"):
            _raise_floor(lattice, raised, xs, ys, metres, reeds, level, reach)
    for collection in (features, layer["features"]):
        out = []
        for f in collection:
            pieces = replaced.get(f["id"]) if f["properties"]["kind"] == "water" else None
            if not pieces:
                out.append(f)
                continue
            out += [dict(f, id=f["id"] if not i else f"{f['id']}-open-{i}", geometry=g, properties=dict(f["properties"]))
                    for i, g in enumerate(pieces)]
        collection[:] = out
    properties = dict(cover="reed", materialStatus="Derived", geometryStatus="Derived",
                      sourceTag=document["method"], sourceUrl=document["source_url"])
    whole = union_all([*beds, *pools]) if pools else None
    shapes = beds if whole is None else list(parts(whole, "Polygon"))
    cover = [dict(type="Feature", id=f"reed-bed-{i}", properties=dict(properties), geometry=mapping(transform(g, wgs84, interleaved=False)))
             for i, g in enumerate(shapes)]
    report = dict(beds=len(beds), areaM2=round(union_all(beds).area, 1), takenFromWaterM2=round(cut_m2, 1),
                  raisedSamples=int(raised.sum()), method=document["method"])
    return dict(terrain, elevations=np.round(lattice, 2).ravel().tolist()), cover, report


def _raise_floor(lattice, raised, xs, ys, metres, reeds, level, reach):
    """Every sample of a terrain cell that a bed touches lies at least a little above the plane of its water."""
    ox, oy = metres(*level["origin"])
    px, _ = metres(xs, np.full(len(xs), ys[0]))
    _, py = metres(np.full(len(ys), xs[0]), ys)
    for bed in parts(reeds, "Polygon"):
        zone = bed.buffer(reach)
        x0, y0, x1, y1 = zone.bounds
        columns, rows = np.flatnonzero((px >= x0) & (px <= x1)), np.flatnonzero((py >= y0) & (py <= y1))
        if not len(columns) or not len(rows):
            continue
        gx, gy = np.meshgrid(px[columns], py[rows])
        floor = level["elevation"] + (gx - ox) * level["east"] + (gy - oy) * level["north"] + ABOVE_WATER_M
        window = np.ix_(rows, columns)
        low = contains_xy(zone, gx, gy) & (lattice[window] < floor)
        lattice[window] = np.where(low, floor, lattice[window])
        raised[window] |= low


def load(context, name):
    return json.loads(context.reference(name).read_text())
