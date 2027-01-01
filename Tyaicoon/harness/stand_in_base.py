# SPDX-License-Identifier: GPL-3.0-or-later
"""A base layer (base_layer.py) painted from the scene itself, for a tiled scene without a municipal inventory.

One light file under the detailed tiles: ground, water, woods, roads and a plain box for every building, in the colour of
its roof. It is there at once and at any distance, so no square is ever empty while its tile loads, and a view from far
above needs no detailed tile at all (game/src/device-profile.js withStandIn). As it is made of the features the tiles are
cut from, a scene of another year gets that year's roads and houses.

    "stand_in_base": true        in the area file

The ground goes on for B.MARGIN_M beyond the survey, where the scene has no features. `"stand_in_surroundings": "FILE"`
paints that strip from a file of its own (docs/BUILD.md): woods, water and main roads, without any trees or tiles.
"""
import gzip
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.ndimage import minimum_filter
from shapely.geometry import shape
from shapely import transform

from . import base_layer as B
from .context import write_json

COVER = {
    "woodland": ("green", "forest"), "scrub": ("green", "scrub"), "lawn": ("green", "park"), "meadow": ("green", "grass"), "reed": ("green", "reed"),
    "parking": ("surfaces", "parking"), "paving": ("surfaces", "paving"), "hardstanding": ("surfaces", "paving"),
    "sand": ("surfaces", "sand"), "earth": ("surfaces", "earth"), "dry_soil": ("surfaces", "dry_soil"), "setts": ("surfaces", "setts"),
    "concrete": ("surfaces", "concrete"), "asphalt": ("surfaces", "asphalt"),
}
BARE = "#939892"  # ground of no known kind, as the detailed tiles draw it (terrain-palette.js)
OVERLAP_M = 10  # the surroundings run on this far under the edge of the scene, so that no seam is seen between the two
SMALLEST_M2 = 60  # a patch of lawn smaller than this is not seen from where this layer shows
TALLEST_M = 16  # a church is as high as its towers in the register: as a plain box it would be a skyscraper


def features(section):
    return section["features"] if isinstance(section, dict) else section or []


def surroundings(document):
    """([(layer, class, polygon)], [(road class or "rail", surface, line)]) in WGS84 of a `stand_in_surroundings` file."""
    from shapely.geometry import LineString, Polygon

    from .land_cover import _ring

    areas, lines = [], []
    for cover, *rings in document.get("areas", []):
        if cover != "water" and cover not in COVER:
            raise ValueError(f"Unknown cover in the surroundings: {cover}")
        shell, *holes = (_ring(ring, document) for ring in rings)
        areas.append((*(("water", "water") if cover == "water" else COVER[cover]), Polygon(shell, holes)))
    for cls, surface, flat in document.get("lines", []):
        if cls != "rail" and cls not in B.ROAD_WIDTH_M:
            raise ValueError(f"Unknown road class in the surroundings: {cls}")
        lines.append((cls, surface, LineString(_ring(flat, document))))
    return areas, lines


def build(scene, bundle, around=None):
    """Write the base file of a version 1 `scene` into its tiled `bundle` and name it in the manifest.

    `around`: the document of `stand_in_surroundings`, for the ground beyond the survey."""
    from .scene_tiles import Frame, layer_index
    from .street_atlas import store

    bundle = Path(bundle)
    manifest = json.loads((bundle / "scene.json").read_text())
    size = manifest["tile_size_m"]
    frame = Frame(manifest["origin"], size)
    to_metres = lambda geometry: transform(shape(geometry), lambda x, y: frame.project(x, y), interleaved=False)
    terrain = scene["terrain"]
    lattice = frame.metric(terrain["bbox"])
    step = B.GRID_STEP_M
    x0, z0 = (math.floor((v - B.MARGIN_M) / step) * step for v in lattice[:2])
    x1, z1 = (math.ceil((v + B.MARGIN_M) / step) * step for v in lattice[2:])
    xs, zs = np.arange(x0, x1 + step / 2, step), np.arange(z0, z1 + step / 2, step)

    # Heights: under the tiles the lowest ground around each node, so that it never shows through them; at the edge of the
    # survey and beyond it the ground of the edge goes on.
    values = np.array([np.nan if v is None else v for v in terrain["elevations"]], float).reshape(terrain["rows"], terrain["columns"])
    datum = (manifest.get("terrain") or {}).get("datum_m") or 0.0
    values = np.where(np.isfinite(values), values, np.nanmedian(values))
    dx, dz = (lattice[2] - lattice[0]) / (values.shape[1] - 1), (lattice[3] - lattice[1]) / (values.shape[0] - 1)
    lowest = minimum_filter(values, size=(2 * math.ceil(step / dz) + 1, 2 * math.ceil(step / dx) + 1), mode="nearest") - B.UNDER_M
    columns = np.clip(np.rint((xs - lattice[0]) / dx), 0, values.shape[1] - 1).astype(int)
    rows = np.clip(np.rint((zs - lattice[1]) / dz), 0, values.shape[0] - 1).astype(int)
    heights = lowest[np.ix_(rows, columns)]
    inside = ((xs > lattice[0] + 1.5 * step) & (xs < lattice[2] - 1.5 * step))[None, :] & \
             ((zs > lattice[1] + 1.5 * step) & (zs < lattice[3] - 1.5 * step))[:, None]
    heights = np.where(inside, heights, values[np.ix_(rows, columns)])
    B.clear_water(heights, xs, zs, manifest.get("hydrography", {}), frame)
    relative = np.round((heights - datum) * 10).astype(int)

    polygons, lines, counts = defaultdict(list), defaultdict(list), Counter()

    def area(layer, cls, geometry, tolerance):
        geometry = geometry.simplify(tolerance).buffer(0)
        for part in getattr(geometry, "geoms", [geometry]):
            if part.geom_type == "Polygon" and part.area >= SMALLEST_M2:
                polygons[(layer, cls)].append(part)
                counts[layer] += 1

    for f in features(scene["land_cover"]):
        if cls := COVER.get(f["properties"].get("cover")):
            area(*cls, to_metres(f["geometry"]), B.SIMPLIFY_M[cls[0]])
    for f in features(scene.get("hydrography")):
        if f["properties"].get("role") == "surface" and not f["properties"].get("underground"):
            area("water", "water", to_metres(f["geometry"]), B.SIMPLIFY_M["water"])
    for f in features(scene["geography"]):
        p, kind = f["properties"], f["geometry"]["type"]
        if p.get("underground") or p.get("tunnel") not in (None, False, "no"):
            continue
        if p["kind"] in ("road", "path", "bridge") and kind == "LineString" and p.get("highway") in B.ROAD_CLASSES:
            cls = B.ROAD_CLASSES[p["highway"]]
            line = to_metres(f["geometry"]).simplify(B.SIMPLIFY_M["road"])
            if line.length > 0:
                lines[("road", cls)].append((line, p.get("surface") if cls != "path" else None))
                counts["road"] += 1
        elif p["kind"] == "rail" and kind == "LineString" and p.get("track") and not p.get("service"):
            lines[("rail", "rail")].append((to_metres(f["geometry"]).simplify(B.SIMPLIFY_M["rail"]), None))
        elif p["kind"] == "water" and kind == "Polygon":
            area("water", "water", to_metres(f["geometry"]), B.SIMPLIFY_M["water"])

    if around:
        from shapely.geometry import box

        beyond = box(x0, z0, x1, z1).difference(box(*lattice).buffer(-OVERLAP_M, join_style="mitre"))
        plane = lambda geometry: transform(geometry, lambda x, y: frame.project(x, y), interleaved=False)
        areas, ways = surroundings(around)
        for layer, cls, polygon in areas:
            area(layer, cls, plane(polygon).buffer(0).intersection(beyond), B.SIMPLIFY_M[layer])
        for cls, surface, line in ways:
            line = plane(line).simplify(B.SIMPLIFY_M["road"]).intersection(beyond)
            for part in getattr(line, "geoms", [line]):
                if part.geom_type == "LineString" and part.length > 0:
                    lines[("rail", "rail") if cls == "rail" else ("road", cls)].append((part, surface if cls != "rail" else None))
                    counts["around"] += 1

    def packed(layer):
        out = []
        for cls, polygon in B.ordered_polygons(polygons, layer):
            rings = [B.encode_line(list(r.coords), x0, z0) for r in [polygon.exterior, *polygon.interiors]]
            if rings[0]:
                out.append([cls, [r for r in rings if r]])
        return out

    # Houses: outline, height, the colour of the roof and the tile.
    boxes = []
    for f in features(scene["buildings"]):
        p = f["properties"]
        outline = to_metres(f["geometry"])
        if outline.is_empty or outline.area < 12:
            continue
        ring = B.encode_line(list(outline.simplify(0.7).exterior.coords)[:-1], x0, z0)
        if not ring or len(ring) < 6:
            continue
        height = min(p.get("height_m") or 5, max(TALLEST_M, 3.2 * (p.get("floors") or 1)))
        colour = (p.get("finish") or {}).get("roof_color")
        # The tile that has the house itself (scene_tiles.py natural_cell): the box goes when that tile is drawn.
        centre = shape(f["geometry"]).centroid
        boxes.append([round(height * (0.85 if height < 14 else 1), 1), [ring], colour, list(frame.cell(centre.x, centre.y))])

    roads, road_surfaces = B.pack_lines(lines, "road", x0, z0)
    rails, _ = B.pack_lines(lines, "rail", x0, z0)
    ground = {}
    for entry in manifest["tiles"]:
        square = frame.square(entry["column"], entry["row"])
        rect = [max(square[0], lattice[0]), max(square[1], lattice[1]), min(square[2], lattice[2]), min(square[3], lattice[3])]
        if rect[0] < rect[2] and rect[1] < rect[3]:
            ground[f"{entry['column']},{entry['row']}"] = [round(v, 1) for v in rect]
    value = dict(
        version=B.VERSION, kind="city-base", title=manifest["title"], origin=manifest["origin"], rect=[x0, z0, x1, z1],
        terrain=dict(step_m=step, columns=len(xs), rows=len(zs), datum_m=datum, unit="decimetre above datum",
                     heights=B.delta_rows(relative)),
        water=packed("water"), rivers={}, green=packed("green"), surfaces=packed("surfaces"), estimated_surfaces=[],
        landuse=[], ground=BARE, roads=roads, road_surfaces=road_surfaces, rails=rails, road_width_m=B.ROAD_WIDTH_M,
        river_width_m=B.RIVER_WIDTH_M, districts=[], tile_ground=ground, backdrop_buildings=boxes,
        attributes=dict(observed="everything as in the detailed tiles of this scene",
                        estimated="road widths by class; houses as plain boxes, the roof in the colour of the scene"),
        sources=manifest["sources"],
    )
    if around:
        value["surroundings"] = True
    stored = store(bundle, "base", value)
    data = (bundle / stored["file"]).read_bytes()
    manifest["base"] = dict(version=B.VERSION, file=stored["file"], sha256=stored["sha256"], bytes=len(data),
                            gzip_bytes=len(gzip.compress(data, 9)), rect=[x0, z0, x1, z1], stand_in=True)
    if around:
        manifest["base"]["surroundings"] = dict(source_url=around["source_url"], license=around["license"])
    manifest["layers"] = layer_index(manifest)
    write_json(bundle / "scene.json", manifest)
    for path in bundle.glob("base-*.json"):
        if path.name != stored["file"]:
            path.unlink()
    print(f"Base layer: {len(boxes)} buildings, {len(data) / 1e6:.2f} MB, {manifest['base']['gzip_bytes'] / 1e6:.2f} MB gzip")
    return manifest
