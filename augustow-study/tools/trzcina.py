"""Reed beds along the lakes, the river and the canal, read off GUGiK's open data and written to reeds.json for `reed_beds_file`.

    python tools/trzcina.py STUDY SCENE_JSON CACHE        (after a build of the scene; CACHE is the one of grunt.py, with its infrared sheets)

Sources, as in grunt.py: orthophoto of May 2025, infrared orthophoto of May 2024, surface model minus ground model of May 2025.

In May a reed bed is last year's straw: grey-brown, neither green nor blue, and darker than sand. Open water is dark, bluish and reflects no infrared at all, so the edge of a bed
in the water is sharp on both photographs. On land the same colour may be a yard or a quay: there a bed has to reflect more infrared, to keep away from houses and roads, and to
lie within NEAR_M of the water (MARSH_M where the map has a marsh). Where OpenStreetMap already has a reed bed, its outline counts as a second witness and the rule of the water holds on land too. Only places where both photographs agree are taken; a bed that was cut or had grown in between is left out where they differ.
Trees and their shade over a bed hide it: the edge towards the wood is where the crowns begin.

Nothing here is drawn by hand, except WRONG: places looked at on the photograph where the rules had taken something else for reeds.
"""
import json
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import shapely
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent / "Tyaicoon")]
from grunt import CELL, ORIGIN, STEP, Sources, back, fetch_infrared, forth, outlines, paint, taken  # noqa: E402

PAD, LAND_M, NEAR_M, MARSH_M, PIER_M, HOUSE_M, LEAST_M2, HOLE_M2, TOLERANCE_M, ROUND_M, BED_M2, POOL_M2, CHANNEL_M, CHANNEL_M2 = 40, 130, 25, 80, 1.5, 9, 60, 25, 3, 2, 200, 300, 6, 200
LIGHT, GREEN, WARM = (215, 470), (-.06, .05), (-.05, .075)         # brightness, greenness and warmth of dry reeds
WET_NDVI, LAND_NDVI, BOG_NDVI, BOG_STEPS, RIM_NDVI, RIM_M, SHADE_NDVI, LUSH = -.42, -.12, -.1, 12, -.25, 15, -.27, .5
IN_WATER, ISLAND = .35, .6                                                     # the least share of a bed in the mapped water or reed bed: a verge of a path by the canal has none
# (lon, lat, metres round it): looked at, no reeds there.
WRONG = [
    (22.97847, 53.85154, 45),
    (22.97847, 53.85100, 45),
    (22.97916, 53.85073, 25),
    (22.97916, 53.85042, 25),
    (22.98517, 53.84714, 40),
    (22.99827, 53.86312, 22),
    (22.97958, 53.85102, 14),
    (22.99772, 53.86322, 18),
    (22.99160, 53.84338, 18),
    (22.99749, 53.83356, 14),
    (22.99752, 53.83322, 16),
    (22.93941, 53.85826, 12),
]  # yachts and decks in the harbours of the Netta and of Lake Necko, the verge of the canal in two places, one garden


def of_the_map(study, bbox):
    """(water, reed beds, other marsh) of OpenStreetMap as mapped, before any bed was cut out of the water."""
    root = ET.parse(study / "district.osm").getroot()
    nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    tags = lambda e: {t.get("k"): t.get("v") for t in e.iter("tag")}  # noqa: E731
    ways = {w.get("id"): (tags(w), [nodes[n.get("ref")] for n in w.iter("nd") if n.get("ref") in nodes]) for w in root.iter("way")}
    found = dict(water=[], reedbed=[], marsh=[])
    kind = lambda t: "water" if t.get("natural") == "water" or t.get("waterway") == "riverbank" else "reedbed" if t.get("wetland") == "reedbed" else "marsh" if t.get("natural") == "wetland" and t.get("wetland") in (None, "marsh") else None  # noqa: E731
    for t, line in ways.values():
        if (k := kind(t)) and len(line) > 3 and line[0] == line[-1]:
            found[k].append(shapely.Polygon(line).buffer(0))
    for r in root.iter("relation"):
        if k := kind(tags(r)):
            lines = {role: [ways[m.get("ref")][1] for m in r.iter("member") if m.get("ref") in ways and (m.get("role") or "outer") == role and len(ways[m.get("ref")][1]) > 1] for role in ("outer", "inner")}
            rings = {role: shapely.union_all(list(shapely.get_parts(shapely.polygonize([shapely.union_all([shapely.LineString(p) for p in v])])))) for role, v in lines.items() if v}
            if "outer" in rings:
                found[k].append(rings["outer"].difference(rings.get("inner", shapely.Polygon())))
    window = shapely.box(*bbox)
    return [[shapely.transform(p, forth.transform, interleaved=False) for g in found[k] for p in shapely.get_parts(g.intersection(window)) if p.geom_type == "Polygon"] for k in ("water", "reedbed", "marsh")]


def scene_shapes(scene):
    to2180 = lambda f: shapely.transform(shapely.geometry.shape(f["geometry"]), forth.transform, interleaved=False)  # noqa: E731
    roads = [to2180(f).buffer((f["properties"].get("width") or 2) / 2 + .5) for f in scene["geography"]["features"]
             if f["properties"]["kind"] in ("road", "path", "bridge") and f["geometry"]["type"] == "LineString"]
    piers = [to2180(f).buffer(PIER_M) for f in scene["geography"]["features"] if f["properties"]["kind"] == "pier"]
    return roads, piers


def reeds(rgb, ndvi, tall, wet, mapped, marsh, blocked, yard):
    """Where reeds stand, on a metre grid. `wet`: the water of the map; `mapped`: its reed beds; `marsh`: its other wetland without trees; `blocked`: piers, roads, mapped surfaces; `yard`: close to a house."""
    r, g, b = (ndimage.gaussian_filter(rgb[..., k], .8) for k in range(3))
    light = r + g + b
    green, warm, index = (2 * g - r - b) / (light + 1), (r - b) / (light + 1), ndimage.gaussian_filter(ndvi, .8)
    straw = (light > LIGHT[0]) & (light < LIGHT[1]) & (green > GREEN[0]) & (green < GREEN[1]) & (warm > WARM[0]) & (warm < WARM[1])
    # Water between thin stems makes them darker and bluer, never as blue as open water.
    thin = (light > 185) & (r > g - 11) & (green < GREEN[1]) & (warm < WARM[1])
    in_water = (wet | mapped) & (straw | thin) & (index > WET_NDVI) & (index < LUSH)
    away = ndimage.distance_transform_edt(~(wet | mapped))
    beside = (away <= NEAR_M) | marsh & (away <= MARSH_M)
    on_land = beside & ~wet & ~yard & straw & (index > LAND_NDVI) & (index < LUSH)
    found = (in_water | on_land) & ~tall & ~blocked
    votes = ndimage.gaussian_filter(found.astype(np.float32), 1.6)
    found = ndimage.binary_opening(votes > .5, iterations=1) & ~blocked
    # The strip between a bed and the solid bank is the shade of the trees there, or overgrown too: open water only where the infrared says so.
    # Away from trees a dark gap is a channel and stays open.
    closed = ndimage.binary_closing(np.pad(found | ~wet, 6, mode="edge"), iterations=5)[6:-6, 6:-6]
    strip = closed & ~blocked & ~yard & (~wet | ndimage.binary_dilation(tall, iterations=6)) & ndimage.binary_dilation(found, iterations=5) & (index > SHADE_NDVI) & (wet | ndimage.binary_dilation(wet, iterations=4)) & ~(~wet & (green > GREEN[1]))
    found |= strip
    # The map's water that is plainly no water, next to a bed: bog with shrubs, as far as BOG_STEPS from the reeds. It would show as a pool between the reeds and the wood.
    bog = wet & ~blocked & ~yard & (light > LIGHT[0]) & (index > BOG_NDVI) & (green < .12)
    found |= ndimage.binary_dilation(found, mask=found | ndimage.binary_opening(bog, iterations=1), iterations=BOG_STEPS)
    # The tip of an island that the map draws as land, flooded between the stems: as wet as no meadow is, so only next to a bed.
    rim = ~wet & ~tall & ~blocked & ~yard & straw & (index > RIM_NDVI) & (away <= RIM_M)
    found |= ndimage.binary_dilation(found, mask=found | ndimage.binary_opening(rim, iterations=1), iterations=RIM_M)
    label, count = ndimage.label(found)
    if count:
        size = np.bincount(label.ravel())
        near = ndimage.maximum(ndimage.binary_dilation(wet, iterations=3) | mapped, label, np.arange(count + 1)) > 0
        share = ndimage.mean(wet | mapped, label, np.arange(count + 1))
        rimmed = ndimage.mean(ndimage.binary_dilation(wet, iterations=3), np.where(ndimage.binary_erosion(found), 0, label), np.arange(count + 1))  # an island of reeds that the map draws as land
        found &= (size[label] >= LEAST_M2) & near[label] & ((share[label] > IN_WATER) | (rimmed[label] > ISLAND))
    gaps, count = ndimage.label(~found)
    if count:
        size = np.bincount(gaps.ravel())
        found |= (size[gaps] < HOLE_M2) & ~blocked
    return found


def survey(study, scene, cache):
    sources = Sources(study, cache)
    solid, covers, houses, rails = taken(scene)
    roads, piers = scene_shapes(scene)
    piers += [shapely.transform(shapely.geometry.shape(f["geometry"]), forth.transform, interleaved=False).buffer(PIER_M + 1)
              for f in json.loads((study / "overlays.json").read_text())["features"] if f["properties"]["kind"] == "pier"]
    water, mapped, marsh = of_the_map(study, scene["bbox"])
    water = [p for p in water if p.area > 8000]
    close = [p.buffer(HOUSE_M) for p in houses]
    hard = [*roads, *piers, *covers_hard(scene), *rails]
    trees = {k: shapely.STRtree(v) for k, v in dict(water=water, mapped=mapped, marsh=marsh, hard=hard, close=close).items()}
    window = shapely.transform(shapely.segmentize(shapely.box(*scene["bbox"]), .01), forth.transform, interleaved=False)
    zone = shapely.union_all([p.buffer(LAND_M) for p in water]).intersection(window)
    shapely.prepare(zone)
    x0, y0, x1, y1 = (int(math.floor(v / 1000)) for v in zone.bounds)
    wrong = [shapely.Point(forth.transform(x, y)).buffer(m) for x, y, m in WRONG]
    parts = {}
    for i in range(x0, x1 + 1):
        for j in range(y0, y1 + 1):
            x, y = i * 1000, j * 1000
            if not zone.intersects(shapely.box(x, y, x + 1000, y + 1000)):
                continue
            a, b, n = x - PAD, y - PAD, 1000 + 2 * PAD
            blank = np.zeros((n, n), np.uint8)
            mask = lambda shapes, tree: paint(blank, shapes, tree, 1, a, b, n) > 0  # noqa: E731
            wet = mask(water, trees["water"])
            blocked = mask(hard, trees["hard"]) | ~mask([zone], shapely.STRtree([zone]))
            if wrong:
                blocked |= mask(wrong, shapely.STRtree(wrong))
            parts[i, j] = reeds(sources.colour(a, b, n), sources.ndvi(a, b, n), sources.tall(a, b, n), wet, mask(mapped, trees["mapped"]), mask(marsh, trees["marsh"]), blocked, mask(close, trees["close"]))[PAD:-PAD, PAD:-PAD]
            print(i, j, int(parts[i, j].sum()), "m2", flush=True)
    return parts, water


def covers_hard(scene):
    return [shapely.transform(shapely.geometry.shape(f["geometry"]), forth.transform, interleaved=False) for f in scene["land_cover"]["features"]
            if f["properties"]["cover"] in ("parking", "paving", "asphalt", "concrete", "sand", "turf", "rubber", "setts", "hardstanding") and f["id"].startswith("osm-")]


def beds(parts, water):
    found = []
    for (i, j), part in parts.items():
        for a in range(0, 1000, CELL):
            for b in range(0, 1000, CELL):
                cut = part[1000 - b - CELL:1000 - b, a:a + CELL]
                if cut.any():
                    found += outlines(cut, True, i * 1000 + a, j * 1000 + b)
    seen = shapely.union_all(found)
    # A channel through the reeds or between two beds stays open, as the coarse line below would close it.
    channel = seen.buffer(CHANNEL_M).buffer(-CHANNEL_M).difference(seen).intersection(shapely.union_all(water)).buffer(-1).buffer(1)
    channel = shapely.union_all([p for p in shapely.get_parts(channel) if p.area > CHANNEL_M2]).simplify(1.2)
    # Rounded: a bed has no corners, and the metre squares of the grid would show as steps. The tolerance is the price: every point of the edge
    # is drawn in the water, its bank and the ground, and a finer line made the views of the lakes up to a tenth heavier.
    whole = seen.buffer(ROUND_M, quad_segs=1).buffer(-2 * ROUND_M, quad_segs=1).buffer(ROUND_M, quad_segs=1).simplify(TOLERANCE_M).buffer(0).difference(channel.buffer(0))
    return [shapely.Polygon(p.exterior, [h for h in p.interiors if shapely.Polygon(h).area > POOL_M2])
            for p in shapely.get_parts(whole) if p.area >= BED_M2]


def rows(polygons):
    out = []
    for p in sorted(polygons, key=lambda p: p.bounds):
        rings = []
        for ring in (p.exterior, *p.interiors):
            lon, lat = back.transform(*np.array(ring.coords).T)
            points = np.rint(np.c_[(np.array(lon) - ORIGIN[0]) / STEP, (np.array(lat) - ORIGIN[1]) / STEP]).astype(int)
            points = points[np.r_[True, np.any(np.diff(points, axis=0) != 0, axis=1)]]
            if len(points) > 3:
                rings.append(np.diff(points, axis=0, prepend=[[0, 0]]).ravel().tolist())
            elif ring is p.exterior:
                break
        if rings:
            out.append(["reed", *rings])
    return out


def main(study, scene_path, cache):
    scene = json.loads(scene_path.read_text())
    fetch_infrared(cache, scene["bbox"])
    parts, water = survey(study, scene, cache)
    np.savez_compressed(cache / "reeds.npz", **{f"{i}_{j}": np.packbits(part) for (i, j), part in parts.items()})
    polygons = beds(parts, water)
    areas = rows(polygons)
    (study / "reeds.json").write_text(json.dumps(dict(
        source_url="https://www.geoportal.gov.pl/dane/ortofotomapa", license="GUGiK open data",
        method="GUGiK orthophoto 2025 and infrared 2024", step=STEP, origin=ORIGIN, areas=areas), separators=(",", ":")) + "\n")
    lakes = shapely.union_all(water)
    print(len(areas), "beds,", sum(len(r) // 2 for a in areas for r in a[1:]), "points,", round(sum(p.area for p in polygons) / 1e4, 1), "ha, of it in the water of the map",
          round(sum(p.intersection(lakes).area for p in polygons) / 1e4, 1), "ha;", (study / "reeds.json").stat().st_size, "bytes")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
