"""What lies on the ground that neither the map nor lawns.json describes: read off GUGiK's open data and written to ground.json for `surveyed_cover_file`.

    python tools/grunt.py STUDY SCENE_JSON CACHE        (after a build of the scene and after lawns.py; fetches into CACHE what is missing there)

SCENE_JSON gives the ground already taken: houses, roads, water, mapped surfaces. Only features of the map are used, so a second run gives the same file. Sources, all open data of GUGiK:
- the orthophoto of May 2025 (WMS, 0.5 m): colour; near-infrared orthophoto of May 2024 (sheets of 0.25 m, read at 0.5 m): plants reflect it, bare ground and paving do not;
- surface model minus ground model, May 2025: roofs and tree crowns.

Rules. Green by the infrared, or by colour where the photograph of 2025 is newer: grass (`lawn` where it is short and dense, `meadow` elsewhere), by the scale of lawns.py. Under a tree: what lies in the
open around it. Dry grass on a verge has lost most of its green but is darker than bare soil
(brightness, red + green + blue, under DRY_LIGHT, and greenness over DRY_GRASS): `meadow`. Bare and warm in colour: `dry_soil`, or `earth` where it is dark (under DARK), or `sand` where it is
bright and no field. Damp ploughland, greyer than dry, counts as soil when it lies among soil and grass and away from houses. Bare ground beside a railway track is `gravel`. Other bare and grey ground is paving, a roof edge or gravel, which this photograph cannot tell apart: it stays without a cover and
is drawn in the neutral grey. lawns.json itself stays as it is, but the areas of both are laid together, so that two lawns side by side have no edge between them; its gaps along the kilometre lines close.
"""
import json
import math
import re
import sys
import urllib.request
from pathlib import Path

import numpy as np
import shapely
from PIL import Image, ImageDraw
from pyproj import Transformer
from scipy import ndimage

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent / "Tyaicoon")]
from gugik_heights import header, read_window  # noqa: E402

WMS = "https://mapy.geoportal.gov.pl/wss/service/PZGIK/ORTO/WMS/StandardResolution"
INDEX = "https://mapy.geoportal.gov.pl/wss/service/PZGIK/ORTO/WMS/SkorowidzeWgAktualnosci"
AGENT = {"User-Agent": "city-study/0.1"}
Image.MAX_IMAGE_PIXELS = None
NONE, LAWN, MEADOW, EARTH, SAND, GRAVEL, DRY_SOIL = range(7)
NAMES = {LAWN: "lawn", MEADOW: "meadow", EARTH: "earth", SAND: "sand", GRAVEL: "gravel", DRY_SOIL: "dry_soil"}
PAD, CELL = 40, 250                                                # metres
GREEN_NDVI, GREENER, WARM, BRIGHT, FIELD_M2 = .16, .035, .018, 540, 2500
CROWN_M, LEAST_M2, TOLERANCE_M, PATCH_M2 = 2.5, 14, 1.3, 40
YARD_M, DAMP, BALLAST_M = 25, .001, 5
DRY_GRASS, DRY_LIGHT, DARK = .018, 475, 390                        # greenness and brightness (red + green + blue)
STEP, ORIGIN = 5e-6, (22.9, 53.8)
forth, back = (Transformer.from_crs(a, b, always_xy=True) for a, b in ((4326, 2180), (2180, 4326)))


class Sources:
    def __init__(self, study, cache):
        self.study, self.cache = study, cache
        self.sheets = {k: [(p, header(p)) for p in [study / f"gugik/{k}.asc", *sorted((study / "city/gugik").glob(f"{k}_*.asc"))] if p.exists()] for k in ("nmt", "nmpt")}
        self.photos, self.infrared = {}, [dict(np.load(p)) for p in sorted((cache / "cir").glob("*.npz"))]

    def heights(self, kind, x0, y0, n):
        out = np.full((n, n), np.nan, dtype=np.float32)
        for path, (w, s, e, t, *_) in self.sheets[kind]:
            if e < x0 or w > x0 + n or t < y0 or s > y0 + n:
                continue
            xs, ys, values, _ = read_window(path, x0, y0, x0 + n, y0 + n)
            if values.size:
                c, r = np.clip((xs - x0).astype(int), 0, n - 1), np.clip((y0 + n - ys).astype(int), 0, n - 1)
                grid = np.full((n, n), np.nan, dtype=np.float32)
                grid[r[:, None], c[None, :]] = values
                out = np.where(np.isnan(out), grid, out)
        return out

    def tall(self, x0, y0, n):
        """Roofs and crowns. Reading the sheets takes long, so the answer is kept."""
        path = self.cache / "tall" / f"{x0}_{y0}_{n}.npz"
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            value = np.nan_to_num(self.heights("nmpt", x0, y0, n) - self.heights("nmt", x0, y0, n)) > CROWN_M
            np.savez_compressed(path, tall=np.packbits(value))
        return np.unpackbits(np.load(path)["tall"])[: n * n].reshape(n, n).astype(bool)

    def photo(self, i, j):
        """A kilometre of the orthophoto, 2000 by 2000 pixels."""
        if (i, j) not in self.photos:
            name = f"orto_{i}_{j}.jpg"
            path = next((p for p in (self.study / "city/orto" / name, self.cache / "orto" / name) if p.exists()), None)
            if path is None:
                path = self.cache / "orto" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                x, y = i * 1000, j * 1000
                url = f"{WMS}?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=Raster&STYLES=&CRS=EPSG:2180&BBOX={y},{x},{y + 1000},{x + 1000}&WIDTH=2000&HEIGHT=2000&FORMAT=image/jpeg"
                path.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120).read())
            while len(self.photos) > 9:
                self.photos.pop(next(iter(self.photos)))
            self.photos[i, j] = np.asarray(Image.open(path).convert("RGB"))
        return self.photos[i, j]

    def colour(self, x0, y0, n):
        """Red, green and blue on a metre grid, north row first."""
        out = np.zeros((2 * n, 2 * n, 3), dtype=np.float32)
        for i in range(math.floor(x0 / 1000), math.floor((x0 + n - 1) / 1000) + 1):
            for j in range(math.floor(y0 / 1000), math.floor((y0 + n - 1) / 1000) + 1):
                a, b = max(x0, i * 1000), min(x0 + n, i * 1000 + 1000)
                c, d = max(y0, j * 1000), min(y0 + n, j * 1000 + 1000)
                out[2 * (y0 + n - d):2 * (y0 + n - c), 2 * (a - x0):2 * (b - x0)] = self.photo(i, j)[2 * (j * 1000 + 1000 - d):2 * (j * 1000 + 1000 - c), 2 * (a - i * 1000):2 * (b - i * 1000)]
        return out.reshape(n, 2, n, 2, 3).mean((1, 3))

    def ndvi(self, x0, y0, n):
        out = np.full((2 * n, 2 * n), np.nan, dtype=np.float32)
        xs, ys = x0 + (np.arange(2 * n) + .5) / 2, y0 + n - (np.arange(2 * n) + .5) / 2
        for sheet in self.infrared:
            values, px = sheet["ndvi"], float(sheet["px"])
            c, r = np.floor((xs - float(sheet["west"])) / px).astype(int), np.floor((float(sheet["north"]) - ys) / px).astype(int)
            cols, rows = (c >= 0) & (c < values.shape[1]), (r >= 0) & (r < values.shape[0])
            if cols.any() and rows.any():
                part = (values[np.ix_(r[rows], c[cols])].astype(np.float32) - 128) / 127
                if sheet["nodata"].any():
                    gone = np.unpackbits(sheet["nodata"])[: values.size].reshape(values.shape).astype(bool)[np.ix_(r[rows], c[cols])]
                    part[gone] = np.nan
                where = np.ix_(rows, cols)
                out[where] = np.where(np.isnan(out[where]), part, out[where])
        return np.nanmean(np.nan_to_num(out, nan=-1).reshape(n, 2, n, 2), axis=(1, 3))


def fetch_infrared(cache, bbox):
    """The newest near-infrared sheet of every part of the area, kept as the vegetation index at half a metre."""
    folder = cache / "cir"
    folder.mkdir(parents=True, exist_ok=True)
    corners = np.array([forth.transform(x, y) for x in bbox[::2] for y in bbox[1::2]])
    (w, s), (e, n) = corners.min(0), corners.max(0)
    index = folder / "index.json"
    best = json.loads(index.read_text()) if index.exists() else {}
    for x in () if best else np.linspace(w + 20, e - 20, int((e - w) / 1100) + 2):
        for y in np.linspace(s + 20, n - 20, int((n - s) / 1000) + 2):
            for year in ("2026", "2025", "2024"):
                layer = "SkorowidzeOrtofotomapy" + year
                url = (f"{INDEX}?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetFeatureInfo&LAYERS={layer}&QUERY_LAYERS={layer}&STYLES=&CRS=EPSG:2180&BBOX={y - 50},{x - 50},{y + 50},{x + 50}"
                       "&WIDTH=101&HEIGHT=101&I=50&J=50&INFO_FORMAT=text/html&FORMAT=image/png&FEATURE_COUNT=30")
                text = urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60).read().decode("utf-8", "replace")
                for m in re.findall(r'\{url:"[^{}]*\}', text):
                    row = dict(re.findall(r'(\w+):"([^"]*)"', m))
                    if row["kolor"] == "CIR" and row["aktualnosc"] > best.get(row["godlo"], row | dict(aktualnosc=""))["aktualnosc"]:
                        best[row["godlo"]] = row
    index.write_text(json.dumps(best))
    for name, row in sorted(best.items()):
        out, part = folder / f"{name}.npz", folder / "part.tif"
        if out.exists():
            continue
        with urllib.request.urlopen(urllib.request.Request(row["url"], headers=AGENT), timeout=300) as source, open(part, "wb") as target:
            while block := source.read(1 << 20):
                target.write(block)
        picture = Image.open(part)
        scale, tie = picture.tag_v2[33550], picture.tag_v2[33922]
        picture = picture.convert("RGB")
        value = np.asarray(picture.resize((picture.width // 2, picture.height // 2), Image.BOX)).astype(np.float32)
        ndvi = (value[..., 0] - value[..., 1]) / (value[..., 0] + value[..., 1] + 1)
        np.savez_compressed(out, ndvi=np.rint(128 + 127 * ndvi).astype(np.uint8), west=tie[3] - tie[0] * scale[0], north=tie[4] + tie[1] * scale[1], px=scale[0] * 2, nodata=np.packbits(value.sum(2) < 3))
        part.unlink()
        print("infrared", name, row["aktualnosc"], flush=True)


def taken(scene):
    """What the map itself puts on the ground, in metres: houses, roads, water; and its surfaces and woods."""
    from harness.buildings import projection
    from harness.land_cover import _occupied

    metres, degrees = projection(scene["bbox"])
    window = shapely.transform(shapely.box(*scene["bbox"]), metres, interleaved=False)
    to2180 = lambda g: shapely.transform(g, lambda x, y: forth.transform(*degrees(x, y)), interleaved=False)  # noqa: E731
    solid = [to2180(g) for g in _occupied(scene["buildings"], scene["geography"], window, metres)]
    # The estimated green of a park or a cemetery yields to a survey (land_cover.py), so it is not taken.
    covers = [shapely.transform(shapely.geometry.shape(f["geometry"]), forth.transform, interleaved=False) for f in scene["land_cover"]["features"]
              if f["id"].startswith("osm-") and f["properties"]["materialStatus"] == "Observed" or f["properties"]["cover"] in ("parking", "reed")]
    degrees_to = lambda f: shapely.transform(shapely.geometry.shape(f["geometry"]), forth.transform, interleaved=False)  # noqa: E731
    houses = [degrees_to(f) for f in scene["buildings"]["features"]]
    rails = [degrees_to(f).buffer(BALLAST_M) for f in scene["geography"]["features"] if f["properties"]["kind"] == "rail"]
    return solid, covers, houses, rails


def paint(grid, shapes, tree, value, x0, y0, n):
    """Draw polygons on a metre grid."""
    picture = Image.fromarray(grid)
    draw = ImageDraw.Draw(picture)
    for k in sorted(tree.query(shapely.box(x0, y0, x0 + n, y0 + n))):
        for p in shapely.get_parts(shapes[k]):
            if p.geom_type != "Polygon":
                continue
            rings = [[(x - x0 - .5, y0 + n - y - .5) for x, y in r.coords] for r in (p.exterior, *p.interiors)]
            if len(rings) == 1:
                draw.polygon(rings[0], fill=value)
                continue
            xs, ys = zip(*rings[0])
            a, b, c, d = max(0, math.floor(min(xs))), max(0, math.floor(min(ys))), min(n, math.ceil(max(xs)) + 1), min(n, math.ceil(max(ys)) + 1)
            if a >= c or b >= d:
                continue
            mask = Image.new("1", (c - a, d - b))
            pen = ImageDraw.Draw(mask)
            for r, ring in enumerate(rings):
                pen.polygon([(x - a, y - b) for x, y in ring], fill=r == 0)
            picture.paste(value, (a, b), mask)
    return np.array(picture)


def near_share(part, whole, sigma):
    """Of the ground in the open round a place: how much of it is `part`."""
    weight = ndimage.gaussian_filter(whole.astype(np.float32), sigma)
    return ndimage.gaussian_filter((part & whole).astype(np.float32), sigma) / np.maximum(weight, 1e-3), weight


def classify(rgb, ndvi, tall, solid, houses, rails):
    """The cover of every square metre, NONE where it is paved or cannot be told."""
    soft = np.stack([ndimage.gaussian_filter(rgb[..., k], .7) for k in range(3)])
    r, g, b = soft
    light = r + g + b
    green, warm = (2 * g - r - b) / (light + 1), (r - b) / (light + 1)
    index = ndimage.gaussian_filter(ndvi, .7)
    plants = (index > GREEN_NDVI) & (green > -.012) | (green > GREENER) & (g > b * 1.04) & (light > 135) | (index > .3)
    plants &= ~((light > 420) & (warm > .008) & (green < .022) & (index < .6))      # a field that was green in 2024 and is ploughed on the newer photograph
    open_ground = ~tall & ~solid
    plants_open = ndimage.binary_opening(plants & open_ground) | plants & open_ground & (index > .25)
    # Shade is dark and blue: it says nothing of the colour, the infrared still does.
    shade = (light < 190) | (light < 330) & (warm < -.04)
    bare = open_ground & ~plants_open & ~shade
    mean = ndimage.gaussian_filter(np.where(bare, warm, 0), 1.5) / np.maximum(ndimage.gaussian_filter(bare.astype(np.float32), 1.5), 1e-3)
    red = ndimage.uniform_filter((r - g) / (light + 1), 3) > .035   # brick, tiles and courts
    bare &= ~red
    soil = bare & (mean > WARM)
    # Dry grass on banks and verges is darker than ploughland and keeps a trace of green.
    tint, glow = (ndimage.gaussian_filter(np.where(bare, v, 0), 1.5) / np.maximum(ndimage.gaussian_filter(bare.astype(np.float32), 1.5), 1e-3) for v in (green, light))
    dry_grass = ndimage.binary_opening(bare & (mean > .012) & (tint > DRY_GRASS) & (glow < DRY_LIGHT))
    plants_open |= dry_grass
    bare &= ~dry_grass
    soil &= bare
    soil = ndimage.binary_opening(soil, iterations=2)
    # Damp ploughland is greyer than dry, but not as blue as asphalt. Only far from houses, among soil and grass: a yard stays as it is.
    far = ndimage.distance_transform_edt(~houses) > YARD_M if houses.any() else True
    for _ in range(4):                                             # from the edge of a wet hollow to its middle
        share, _ = near_share(soil | plants_open, plants_open | bare, 15)
        soil |= bare & (mean > DAMP) & (share > .5) & far
    hard = bare & ~soil
    out = np.zeros(rgb.shape[:2], np.uint8)
    dense, _ = near_share(green > .085, plants_open, 5)
    weight = ndimage.gaussian_filter(plants_open.astype(np.float32), 5)
    smooth = ndimage.gaussian_filter(np.where(plants_open, green, 0), 5) / np.maximum(weight, 1e-3)
    out[plants_open] = np.where(smooth > .085, LAWN, MEADOW)[plants_open]
    out[soil] = SAND
    label, count = ndimage.label(soil)
    if count:
        size = np.bincount(label.ravel())
        bright = ndimage.median(light, label, np.arange(count + 1))
        out[soil & ((size[label] >= FIELD_M2) | (bright[label] < BRIGHT))] = DRY_SOIL
        wide = ndimage.gaussian_filter(np.where(soil, light, 0), 5) / np.maximum(ndimage.gaussian_filter(soil.astype(np.float32), 5), 1e-3)
        out[(out == DRY_SOIL) & (wide < DARK)] = EARTH
    out[(hard | soil) & rails] = GRAVEL                                 # ballast beside the track
    # Crowns and shade: as the open ground around them. Alone over paving they are street trees.
    for sigma in (2.5, 6):
        unknown = (tall | shade) & ~solid & (out == NONE)
        share, weight = near_share(plants_open, plants_open | soil | hard, sigma)
        dirt, _ = near_share(soil, plants_open | soil | hard, sigma)
        out[unknown & (weight > .04) & (share > .5)] = MEADOW
        out[unknown & (weight > .04) & (share <= .5) & (dirt > .5)] = DRY_SOIL
    rest = (tall | shade) & ~solid & (out == NONE)
    share, weight = near_share(plants_open, plants_open | soil | hard, 6)
    out[rest & (weight <= .04) & (index > .2)] = MEADOW                # a closed wood, with no open ground to be seen
    out[tall & ~solid & (out == NONE) & (green > .04) & (index > 0)] = MEADOW
    return out


def settle(cover, free):
    """Patches too small to be drawn join what surrounds them; roads and walls hide the edge of what runs up to them."""
    votes = np.stack([ndimage.gaussian_filter(((cover == kind) & free).astype(np.float32), 1) for kind in range(7)])
    cover = np.where(free, votes.argmax(0), cover).astype(np.uint8)        # a ragged edge costs points and shows nothing
    for _ in range(2):
        for kind in range(7):
            label, count = ndimage.label((cover == kind) & free)
            if not count:
                continue
            small = np.bincount(label.ravel(), minlength=count + 1) < PATCH_M2
            small[0] = False
            spot = small[label]
            if not spot.any():
                continue
            known = free & ~spot
            distance, (row, column) = ndimage.distance_transform_edt(~known, return_indices=True)
            cover = np.where(spot & (distance < 12), cover[row, column], cover)
    return cover


def outlines(cover, kind, x0, y0):
    n = len(cover)
    boxes = []
    for r, row in enumerate(cover == kind):
        edge = np.flatnonzero(np.diff(np.r_[0, row.astype(np.int8), 0]))
        if len(edge):
            boxes.append(shapely.box(x0 + edge[::2], y0 + n - r - 1, x0 + edge[1::2], y0 + n - r))
    if not boxes:
        return []
    whole = shapely.union_all(np.concatenate(boxes))
    return [p for p in shapely.get_parts(whole) if p.area >= LEAST_M2]


def main(study, scene_path, cache):
    scene = json.loads(scene_path.read_text())
    fetch_infrared(cache, scene["bbox"])
    sources = Sources(study, cache)
    solid, covers, houses, rails = taken(scene)
    solid_tree, cover_tree, house_tree, rail_tree = (shapely.STRtree(g) for g in (solid, covers, houses, rails))
    lawns = json.loads((study / "lawns.json").read_text())
    old = {"meadow": [], "lawn": []}
    for cover, *rings in lawns["areas"]:
        ring = [np.cumsum(np.array(r).reshape(-1, 2), axis=0) * lawns["step"] + lawns["origin"] for r in rings]
        ring = [np.c_[forth.transform(*r.T)] for r in ring]
        old[cover].append(shapely.Polygon(ring[0], ring[1:]))
    trees = {k: shapely.STRtree(v) for k, v in old.items()}
    window = shapely.transform(shapely.segmentize(shapely.box(*scene["bbox"]), .01), forth.transform, interleaved=False)
    w, s, e, t = window.bounds
    x0, y0, x1, y1 = (int(math.floor(w / CELL) * CELL), int(math.floor(s / CELL) * CELL), int(math.ceil(e / CELL) * CELL), int(math.ceil(t / CELL) * CELL))
    town = np.zeros((y1 - y0, x1 - x0), np.uint8)
    grey = np.zeros_like(town)
    for x in range(x0 // 1000 * 1000, x1, 1000):
        for y in range(y0 // 1000 * 1000, y1, 1000):
            if not window.intersects(shapely.box(x, y, x + 1000, y + 1000)):
                continue
            a, b, n = x - PAD, y - PAD, 1000 + 2 * PAD
            blank = np.zeros((n, n), np.uint8)
            outside = paint(blank, [window], shapely.STRtree([window]), 1, a, b, n) == 0
            walls = (paint(blank, solid, solid_tree, 1, a, b, n) > 0) | outside
            mapped = paint(blank, covers, cover_tree, 1, a, b, n) > 0
            before = paint(paint(blank, old["meadow"], trees["meadow"], MEADOW, a, b, n), old["lawn"], trees["lawn"], LAWN, a, b, n)
            free = ~walls & ~mapped
            if not (free & (before == NONE))[PAD:-PAD, PAD:-PAD].any():
                result = np.where(free, before, NONE)
            else:
                found = classify(sources.colour(a, b, n), sources.ndvi(a, b, n), sources.tall(a, b, n), walls,
                                 paint(blank, houses, house_tree, 1, a, b, n) > 0, paint(blank, rails, rail_tree, 1, a, b, n) > 0)
                result = settle(np.where(before, before, np.where(free, found, NONE)).astype(np.uint8), free)
            # Run on under what the map draws over it, two metres: no sliver is left at a wall or a kerb.
            distance, (row, column) = ndimage.distance_transform_edt(~free, return_indices=True)
            result = np.where(~free & (distance <= 2.5), result[row, column], np.where(free, result, NONE))[PAD:-PAD, PAD:-PAD]
            k0, k1, h0, h1 = max(x, x0), min(x + 1000, x1), max(y, y0), min(y + 1000, y1)
            where = (slice(y1 - h1, y1 - h0), slice(k0 - x0, k1 - x0))
            inner = (slice(y + 1000 - h1, y + 1000 - h0), slice(k0 - x, k1 - x))
            town[where], grey[where] = result[inner], (free & (before == NONE))[PAD:-PAD, PAD:-PAD][inner]
            print(x // 1000, y // 1000, {NAMES.get(k, "none"): round(float((grey[where] * (town[where] == k)).sum()) / 1e4, 2) for k in range(7)}, flush=True)
    np.savez_compressed(cache / "ground.npz", cover=town, grey=grey, x0=x0, y0=y0, x1=x1, y1=y1)
    areas = []
    for x in range(x0, x1, CELL):
        for y in range(y0, y1, CELL):
            part = town[y1 - y - CELL:y1 - y, x - x0:x - x0 + CELL]
            found = [(kind, p) for kind in NAMES for p in outlines(part, kind, x, y)]
            if not found:
                continue
            # Neighbours are simplified together, so the line between them stays one line.
            shapes = shapely.coverage_simplify([p for _, p in found], TOLERANCE_M)
            for (kind, _), p in zip(found, shapes):
                rings = []
                for ring in (p.exterior, *(h for h in p.interiors if shapely.Polygon(h).area > 6)):
                    lon, lat = back.transform(*np.array(ring.coords).T)
                    points = np.rint(np.c_[(np.array(lon) - ORIGIN[0]) / STEP, (np.array(lat) - ORIGIN[1]) / STEP]).astype(int)
                    points = points[np.r_[True, np.any(np.diff(points, axis=0) != 0, axis=1)]]
                    if len(points) > 3:
                        rings.append(np.diff(points, axis=0, prepend=[[0, 0]]).ravel().tolist())
                    elif ring is p.exterior:
                        break
                if rings:
                    areas.append([NAMES[kind], *rings])
    (study / "ground.json").write_text(json.dumps(dict(
        source_url="https://www.geoportal.gov.pl/dane/ortofotomapa", license="GUGiK open data",
        method="GUGiK orthophoto 2025 and infrared 2024", step=STEP, origin=ORIGIN, areas=areas), separators=(",", ":")) + "\n")
    for name, mask in (("ground without a cover before", grey > 0), ("everywhere", grey >= 0)):
        print(name, {NAMES.get(k, "none"): round(float((mask & (town == k)).sum()) / 1e4, 1) for k in range(7)}, "ha")
    print(len(areas), "areas,", sum(len(r) // 2 for a in areas for r in a[1:]), "points;", (study / "ground.json").stat().st_size, "bytes; lawns.json had", len(lawns["areas"]), "areas,",
          sum(len(r) // 2 for a in lawns["areas"] for r in a[1:]), "points")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
