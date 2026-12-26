"""True roofs of the buildings without a model of their own, from measured heights: writes roofs.json.

    python -I tools/roofs.py SCENE.json GRIDS [LOD2.json]        fit and write
    python -I tools/roofs.py --lod2 FOLDER LOD2.json             read GUGiK's CityGML (one county) into one file

SCENE.json is a built scene (generated/augustow-rynek/scene.json); GRIDS a folder outside the repository with nmpt.npy, nmt.npy and
grid.json, made from the sheets of the study when they are missing. Sources, both GUGiK:

  NMPT 0.5 m less NMT 1 m, laser scanning of 13 May 2025: what decides. The outline of the map is first laid over the walls that
      were measured (up to 2.5 m away), then roof_fit.py finds the simplest forms that explain the heights.
  3D building models LoD2, state of 2017 (scanning of 2014): used where trees hide the roof today, and only if the parts that can be
      seen today agree with it. https://opendata.geoportal.gov.pl/InneDane/Budynki3D/LOD2/2001_gml.zip

What cannot be told stays as it was, and says why ("kept"). See REASONS and the numbers a run prints."""

import json
import math
import re
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from shapely import STRtree, contains_xy
from shapely.affinity import rotate, translate
from shapely.geometry import Point, Polygon, shape

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / "tools"), str(HERE.parent / "Tyaicoon")]
import roof_fit  # noqa: E402
from harness.geo import LocalFrame  # noqa: E402

DATUM_M = 0.22                  # the models of 2017 use the older height system: the median difference over 2100 roofs
GOOD_ERROR, GOOD_SHARE = 0.32, 0.62
WORST_PART, LOWEST_ROOF = 0.45, 1.9
FAR_OFF_M = 2.5                 # an outline drawn this far from the measured walls goes on the list `beside`
SURFACE = "https://opendata.geoportal.gov.pl/NumDaneWys/NMPT/82177/82177_1696252_N-34-82-B-d-4-4.asc"
MODELS = "https://opendata.geoportal.gov.pl/InneDane/Budynki3D/LOD2/2001_gml.zip"
REASONS = {
    "gone": "nothing stands there in the survey of 2025",
    "few": "too few measured points for a form",
    "cover": "trees or things on the roof hide its form",
    "beside": "most of the outline lies beside what was measured",
}
# Looked up one by one, for the survey reads no more than a hedge, a car or a pile of wood on them: on the newest orthophoto of GUGiK
# (5 cm, 2025) each is a lawn, a yard, a car park or a heap of rubble. The map drew them before the survey.
GONE = """237779517 237779752 237779788 245272629 247017184 247029933 364436710 364436716 375501003 377719030 377721022 377721067 384184420
439567072 439594791 439594913 439610033 440042684 440049829 440049851 440049866 440049889 440049930 440049942 440049944 440049953
440050093 440050094 440050206 440236257 440236591 440236611 440236617 440236703 440236868 440236904 440236968 440237003 440237401
440237606 440522087 476321638 482065360 783033369 783033372 896758229 896967351 978800716 978800767 978801043 978801539 995272900
1085122150 1085122193 1085122194 1085184691 1104997272 1104997316 1106005597 1106005628 1106006133 1106006180 1106006271
1107489771 1107489913 1135268074 1216593003 1107489315 377721000 440049856 1107489900 439609904 439567159 440237649 439609850 439609905 439609864
1106006176 1106006179 439595237 364436709 1519562620""".split()
GONE_EVIDENCE = ("Not standing: no walls and no roof over the outline in the GUGiK survey of 2025-05-13, and open ground on the GUGiK orthophoto of 2025, "
                 "though the map still has it.")
NODATA = -32768


# ---------------------------------------------------------------------------------------------------------------- the grids
def make_grids(folder, bbox, sheets):
    """Whole centimetres above sea level over the town, from the ASCII sheets."""
    from gugik_heights import header
    from pyproj import Transformer

    forward = Transformer.from_crs(4326, 2180, always_xy=True)
    west, south, east, north = bbox
    corners = [forward.transform(x, y) for x in (west, east) for y in (south, north)]
    w, e = int(min(c[0] for c in corners)) - 60, int(max(c[0] for c in corners)) + 60
    s, n = int(min(c[1] for c in corners)) - 60, int(max(c[1] for c in corners)) + 60
    meta = {}
    for kind, cell in (("nmt", 1.0), ("nmpt", 0.5)):
        grid = np.full((int((n - s) / cell), int((e - w) / cell)), NODATA, np.int16)
        for path in [sheets / f"gugik/{kind}.asc", *sorted((sheets / "city/gugik").glob(f"{kind}_*.asc"))]:
            a, b, c, d, size = header(path)
            if c < w or a > e or d < s or b > n:
                continue
            values = np.loadtxt(path, skiprows=6, dtype=np.float32)
            nothing = float(path.open().read(400).split()[11])
            j, i = math.floor((a - w) / cell + 1e-6), math.floor((n - d) / cell + 1e-6)
            meta[kind] = dict(cell=cell, x0=a - j * cell, y0=d + i * cell)
            values = np.where(values == nothing, NODATA, np.round(values * 100)).astype(np.int32)
            r0, r1 = max(0, i), min(grid.shape[0], i + values.shape[0])
            k0, k1 = max(0, j), min(grid.shape[1], j + values.shape[1])
            block = grid[r0:r1, k0:k1]
            grid[r0:r1, k0:k1] = np.where(block == NODATA, values[r0 - i:r1 - i, k0 - j:k1 - j], block).astype(np.int16)
        np.save(folder / f"{kind}.npy", grid)
    (folder / "grid.json").write_text(json.dumps(meta))


class Survey:
    """The two grids, read in the metres of the scene: x east, y north of its middle."""

    def __init__(self, folder, frame):
        from pyproj import Transformer

        self.meta = json.loads((folder / "grid.json").read_text())
        self.surface = np.load(folder / "nmpt.npy", mmap_mode="r")
        self.bare = np.load(folder / "nmt.npy", mmap_mode="r")
        self.frame, self.forward = frame, Transformer.from_crs(4326, 2180, always_xy=True)

    def cells(self, bounds, margin=3.5):
        """Cells of the surface grid round the bounds: x, y, height above the sea, ground under it."""
        a, b, c, d = bounds
        corners = [self.forward.transform(*self.frame.unproject(x, -y)) for x in (a - margin, c + margin) for y in (b - margin, d + margin)]
        m = self.meta["nmpt"]
        j = np.arange(int((min(p[0] for p in corners) - m["x0"]) / m["cell"]), int((max(p[0] for p in corners) - m["x0"]) / m["cell"]) + 2)
        i = np.arange(int((m["y0"] - max(p[1] for p in corners)) / m["cell"]), int((m["y0"] - min(p[1] for p in corners)) / m["cell"]) + 2)
        i, j = i[(i >= 0) & (i < self.surface.shape[0])], j[(j >= 0) & (j < self.surface.shape[1])]
        if not len(i) or not len(j):
            return (np.empty(0),) * 4
        east, north = np.meshgrid(m["x0"] + j * m["cell"], m["y0"] - i * m["cell"])
        z = np.asarray(self.surface[i[0]:i[-1] + 1, j[0]:j[-1] + 1], dtype=float).ravel()
        g = self._ground(east.ravel(), north.ravel())
        keep = (z != NODATA) & np.isfinite(g)
        lon, lat = self.forward.transform(east.ravel()[keep], north.ravel()[keep], direction="INVERSE")
        return (lon - self.frame.lon0) * self.frame.metres_lon, (lat - self.frame.lat0) * 111132, z[keep] / 100, g[keep]

    def _ground(self, east, north):
        m = self.meta["nmt"]
        u, v = (east - m["x0"]) / m["cell"], (m["y0"] - north) / m["cell"]
        j, i = np.clip(np.floor(u).astype(int), 0, self.bare.shape[1] - 2), np.clip(np.floor(v).astype(int), 0, self.bare.shape[0] - 2)
        u, v = u - j, v - i
        q = [self.bare[i + a, j + b].astype(float) for a in (0, 1) for b in (0, 1)]
        z = (q[0] * (1 - u) + q[1] * u) * (1 - v) + (q[2] * (1 - u) + q[3] * u) * v
        # Open water has no ground returns.
        return np.where(np.min(q, axis=0) == NODATA, np.nan, z / 100)


# ---------------------------------------------------------------------------------------------------------- the models of 2017
def read_lod2(folder, out):
    """Ground outlines and roof faces of every building of the CityGML files, coordinates as published (EPSG:2180)."""
    rows = []
    for path in sorted(Path(folder).glob("**/*.gml")):
        for text in path.read_text(encoding="utf-8", errors="replace").split("<bldg:Building ")[1:]:
            row = {}
            for kind, body in re.findall(r"<bldg:(Ground|Roof)Surface(.*?)</bldg:\1Surface>", text, re.S):
                for ring in re.findall(r"<gml:exterior>\s*<gml:LinearRing>(.*?)</gml:LinearRing>", body, re.S):
                    row.setdefault(kind.lower(), []).append(
                        [[round(float(v), 2) for v in p.split()] for p in re.findall(r"<gml:pos[^>]*>([^<]*)", ring)])
            if len(row) == 2:
                rows.append(row)
    Path(out).write_text(json.dumps(rows))
    print(len(rows), "buildings of the 3D models read")


def model_heights(model, x, y):
    """The roof of a building of 2017 at points, NaN where it has none."""
    z = np.full(len(x), np.nan)
    for face in model["roof"]:
        p = np.asarray(face)
        if len(p) < 4:
            continue
        middle = p[:, :2].mean(0)
        a, b, c = np.linalg.lstsq(np.c_[p[:, :2] - middle, np.ones(len(p))], p[:, 2], rcond=None)[0]
        inside = contains_xy(Polygon(p[:, :2]).buffer(0.01), x, y)
        z[inside] = np.fmax(z[inside], (a * (x - middle[0]) + b * (y - middle[1]) + c)[inside])
    return z + DATUM_M


# --------------------------------------------------------------------------------------------------------------- one building
def lay(outline, x, y, above, others):
    """Where the measured walls are: the move (east, north) of the outline that parts high from low best, and how well it does.

    Neighbours do not count, for what stands beside a shared wall is high as well."""
    tall = np.clip((above - 0.8) / 1.0, 0, 1)
    free = np.ones(len(x), bool)
    for other in others:
        free &= ~contains_xy(other.buffer(0.3), x, y)

    def score(dx, dy):
        q = translate(outline, dx, dy)
        inside = contains_xy(q, x, y)
        round_it = contains_xy(q.buffer(1.0), x, y) & ~contains_xy(q.buffer(0.25), x, y) & free
        return ((tall[inside].mean() if inside.any() else 0) - (tall[round_it].mean() if round_it.sum() > 6 else 0.3)
                - 0.04 * math.hypot(dx, dy))

    here = score(0, 0)
    steps = np.arange(-2.5, 2.51, 0.5)
    # A small outline moved far lands on its neighbour.
    reach = min(3.6, 0.3 * math.sqrt(outline.area) + 0.3)
    best = max((score(dx, dy), -math.hypot(dx, dy), float(dx), float(dy)) for dx in steps for dy in steps if math.hypot(dx, dy) <= reach)
    return (best[2], best[3], best[0], here) if best[0] > here + 0.03 else (0.0, 0.0, here, here)


def good(found):
    """Whether a fit may be drawn: near the measured heights as a whole, and no part of it a crown of a tree."""
    if not found or found.error > GOOD_ERROR or found.inliers < GOOD_SHARE:
        return False
    if max(p.ridge if p.form != "flat" else p.eave for p in found.parts) < LOWEST_ROOF:       # rubble, a car, a stack of boards
        return False
    return len(found.parts) == 1 or found.worst <= WORST_PART


def measure(index):
    """Everything the survey says about one building; T is the town (see `Town`)."""
    outline, base = T.outlines[index]
    x, y, z, ground = T.survey.cells(outline.bounds)
    out = dict(moved=(0.0, 0.0), high=0.0, area=round(outline.area, 1))
    if len(x) < 10:
        return index, dict(out, kept="few")
    above = z - ground
    dx, dy, _, _ = lay(outline, x, y, above, [T.outlines[k][0] for k in T.near(outline.buffer(3), index)])
    inner = translate(outline, dx, dy).buffer(-0.4 if outline.area > 30 else -0.25)
    inside = contains_xy(inner if not inner.is_empty else translate(outline, dx, dy), x, y)
    out.update(moved=(dx, dy), cells=int(inside.sum()))
    if inside.sum() < 8:
        return index, dict(out, kept="few")
    stands = inside & (above > 1.2)
    out.update(high=round(float(stands.sum() / inside.sum()), 2), above=round(float(np.median(above[inside])), 1))
    if out["high"] < 0.2:
        return index, dict(out, kept="gone")
    if out["high"] < 0.55:
        return index, dict(out, kept="beside")
    if stands.sum() < 12:
        return index, dict(out, kept="few")
    ux, uy, h = x[stands] - dx, y[stands] - dy, z[stands] - base
    found = roof_fit.fit(outline, ux, uy, h)
    out["survey"] = found and (round(found.error, 2), round(found.inliers, 2))
    if good(found):
        return index, dict(out, fit=found, source="survey", bumps=chimneys(found, outline, ux, uy, h))
    model = T.models and T.models.get(index)
    if model:
        lon, lat = T.frame.lon0 + x[stands] / T.frame.metres_lon, T.frame.lat0 + y[stands] / 111132
        old = model_heights(model, *T.survey.forward.transform(lon, lat))
        known = np.isfinite(old)
        d = z[stands][known] - old[known]
        # What grew over the roof can only lie above it; a roof that is lower today is another roof.
        if known.sum() >= 12 and known.mean() > 0.6 and (d < -0.5).mean() < 0.12 and (np.abs(d) < 0.4).mean() > 0.2:
            found = roof_fit.fit(outline, ux[known], uy[known], old[known] - base)
            if good(found):
                return index, dict(out, fit=found, source="lod2", bumps=0)
    return index, dict(out, kept="cover")


def chimneys(found, outline, x, y, h):
    """How many small things stand 0.5 to 2.5 m out of the fitted roof, away from its edge."""
    a = math.radians(found.angle)
    u, v = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)
    out = h - roof_fit.surface_filled(found.parts, u, v, rotate(outline, -found.angle, origin=(0, 0)))
    k = (out > 0.5) & (out < 2.5) & contains_xy(outline.buffer(-1.0), x, y)
    if not k.any() or k.mean() > 0.06:
        return 0
    points = [Point(p) for p in zip(x[k], y[k])]
    groups = []
    for p in points:
        near = [g for g in groups if any(p.distance(q) < 0.8 for q in g)]
        groups = [g for g in groups if g not in near] + [[p, *(q for g in near for q in g)]]
    return sum(1 for g in groups if len(g) <= 9)


# ------------------------------------------------------------------------------------------------------------------ the town
class Town:
    def __init__(self, scene, grids, lod2):
        west, south, east, north = scene["bbox"]
        self.frame = LocalFrame([(west + east) / 2, (south + north) / 2])
        ground = json.loads((HERE / "terrain.json").read_text())
        self.terrain = ground, np.asarray(ground["elevations"], float).reshape(ground["rows"], ground["columns"])
        self.features = scene["buildings"]["features"]
        self.modelled = {m["target"] for m in scene["architecture"]}
        self.outlines = [self._outline(f) for f in self.features]
        self.tree = STRtree([p for p, _ in self.outlines])
        self.added = {k for k, f in enumerate(self.features) if f["id"].startswith(("building-bdot-", "building-gugik-"))}
        self.survey = Survey(grids, self.frame)
        self.models = self._models(json.loads(Path(lod2).read_text())) if lod2 else {}

    def near(self, polygon, index):
        """The others that touch a polygon. What a building of the map gets does not hang on those tools/missing.py added: the old view
        has the same houses without them."""
        mine = index in self.added
        return [k for k in self.tree.query(polygon) if k != index and (mine or k not in self.added)]

    def _outline(self, feature):
        polygon = shape(feature["geometry"])
        polygon = max(polygon.geoms, key=lambda p: p.area) if polygon.geom_type == "MultiPolygon" else polygon
        flat = lambda ring: [(x, -z) for x, z in (self.frame.project(*c[:2]) for c in ring.coords)]  # noqa: E731
        return (Polygon(flat(polygon.exterior), [flat(r) for r in polygon.interiors]),
                max(self.elevation(*c[:2]) for c in polygon.exterior.coords))

    def elevation(self, lon, lat):
        """The ground the game stands the building on: the same two triangles per cell (scene_tiles.elevation)."""
        t, e = self.terrain
        left, bottom, right, top = t["bbox"]
        c = min(max((lon - left) / (right - left) * (t["columns"] - 1), 0), t["columns"] - 1)
        r = min(max((top - lat) / (top - bottom) * (t["rows"] - 1), 0), t["rows"] - 1)
        i, j = min(int(r), t["rows"] - 2), min(int(c), t["columns"] - 2)
        h, v = c - j, r - i
        a, b, d, g = e[i, j], e[i, j + 1], e[i + 1, j], e[i + 1, j + 1]
        return a + (b - a) * h + (d - a) * v if h + v <= 1 else g + (d - g) * (1 - h) + (b - g) * (1 - v)

    def _models(self, rows):
        """The building of 2017 on each outline that has one."""
        from pyproj import Transformer

        back = Transformer.from_crs(2180, 4326, always_xy=True)
        plans = []
        for row in rows:
            p = np.asarray(max(row["ground"], key=len))
            lon, lat = back.transform(p[:, 0], p[:, 1])
            plans.append(Polygon(np.c_[(lon - self.frame.lon0) * self.frame.metres_lon, (lat - self.frame.lat0) * 111132]).buffer(0))
        tree, found = STRtree(plans), {}
        for k, (outline, _) in enumerate(self.outlines):
            if self.features[k]["id"] in self.modelled:
                continue
            best = max(((plans[j].intersection(outline).area / plans[j].union(outline).area, int(j)) for j in tree.query(outline, predicate="intersects")), default=(0, 0))
            if best[0] > 0.5:
                found[k] = rows[best[1]]
        return found


def rows_of(found, outline):
    """The parts of a fit as the scene keeps them (docs/SCENES.md, roof_parts)."""
    a = math.radians(found.angle)
    west, south, east, north = outline.bounds
    middle = ((west + east) / 2, (south + north) / 2)
    out = []
    for p in found.parts:
        u0, v0, u1, v1 = p.box
        # Rounded outwards by a centimetre at least, so that no strip of the building is left without a roof.
        u0, v0, u1, v1 = (math.floor(u0 * 10 - 0.1) / 10, math.floor(v0 * 10 - 0.1) / 10, math.ceil(u1 * 10 + 0.1) / 10, math.ceil(v1 * 10 + 0.1) / 10)
        cu, cv = (u0 + u1) / 2, (v0 + v1) / 2
        centre = cu * math.cos(a) - cv * math.sin(a) - middle[0], cu * math.sin(a) + cv * math.cos(a) - middle[1]
        length, width, turn = (u1 - u0, v1 - v0, found.angle) if p.axis == 0 else (v1 - v0, u1 - u0, found.angle + 90)
        ridge, peak = p.ridge, p.peak
        sides = [p.eave, p.ridge if p.form == "shed" else p.eave + p.drop * (p.ridge - p.eave)]
        if p.axis == 1:                                      # across the ridge, +1 is now the other side
            sides, peak = sides[::-1], -peak
        if p.form == "shed":
            if sides[0] > sides[1]:
                sides, turn = sides[::-1], turn + 180
            ridge, sides[1] = sides[1], sides[0]
        if abs(sides[0] - sides[1]) < 0.15:
            sides = [sum(sides) / 2] * 2
        eave, other = sides
        row = [p.form, *(round(v, 2) for v in centre), round(length, 1), round(width, 1), round(turn, 1), round(eave, 1), round(ridge, 1)]
        extra = [round(peak, 2), round(other, 1), round(p.run, 1)]
        if p.form in ("hipped", "half-hipped", "around"):
            row += [0, row[6], extra[2]]
        elif p.form == "gabled" and (abs(extra[0]) > 0.04 or extra[1] != row[6]):
            row += extra[:2]
        out.append([int(v) if isinstance(v, float) and v == int(v) else v for v in row])
    return out


# ------------------------------------------------------------------------------------------------------------- what kind it is
YARD = {"outbuilding", "garage", "garages", "shed", "farm_auxiliary", "barn"}


def kind_of(index, seen, top):
    """An estimate for a building the map calls only "yes": "outbuilding", "dwelling", "hall", or None where it is not plain."""
    f = T.features[index]
    if f["properties"]["building_type"] != "yes" or f["properties"].get("name"):
        return None
    outline, area = T.outlines[index][0], seen["area"]
    parts = seen["fit"].parts if "fit" in seen else ()
    home = f["id"][len("building-osm-way-"):] in T.addressed
    around = [k for k in T.near(outline.buffer(45), index) if T.outlines[k][0].distance(outline) < 45]
    alike = sum(0.8 < T.outlines[k][0].area / area < 1.25 for k in around)
    house = any(T.outlines[k][0].area > max(60, 1.2 * area) and T.tops[k] > top + 0.8 for k in around)
    low = bool(parts) and all(p.form in ("flat", "shed") for p in parts)
    if f["id"].startswith("building-gugik-"):               # found in the survey, on no map and in no register (tools/missing.py)
        if area >= 160:
            return "hall"
        return "dwelling" if area >= 60 and top >= 5.5 and not low else "outbuilding"
    sheds = seen.get("bumps", 0) == 0 and not home
    if area >= 400 and top < 10 and not home and seen.get("bumps", 0) < 4:
        return "hall"
    if home and 45 <= area <= 400 and top >= 4:
        return "dwelling"
    if sheds and house and alike < 4 and (area < 60 and top < 4.6 or area < 160 and top < 4.2 and low):
        return "outbuilding"
    if seen.get("bumps", 0) and 55 <= area <= 300 and top >= 5 and not low:
        return "dwelling"
    return None


def addressed():
    """Outlines with a house number of their own, or with one point of the map with a number inside."""
    from xml.etree import ElementTree

    root = ElementTree.parse(HERE / "district.osm").getroot()
    out, points = set(), []
    for e in root:
        tags = {t.get("k"): t.get("v") for t in e.iterfind("tag")}
        if "addr:housenumber" in tags:
            if e.tag == "way":
                out.add(e.get("id"))
            elif e.tag == "node":
                points.append(Point(*(lambda p: (p[0], -p[1]))(T.frame.project(float(e.get("lon")), float(e.get("lat"))))))
    for p in points:
        for k in T.tree.query(p, predicate="within"):
            out.add(T.features[k]["id"].rsplit("-", 1)[-1])
    return out


def main(scene, grids, lod2=None):
    global T
    grids = Path(grids)
    scene = json.loads(Path(scene).read_text())
    if not (grids / "grid.json").exists():
        make_grids(grids, scene["bbox"], HERE)
    T = Town(scene, grids, lod2)
    T.addressed = addressed()
    todo = [k for k, f in enumerate(T.features) if f["id"] not in T.modelled and f["id"].rsplit("-", 1)[-1] not in GONE]
    with Pool(8, _child, (T,)) as pool:
        seen = dict(pool.imap_unordered(measure, todo, 8))
    # The measured height wins, so that a scene built with these roofs gives the same answers.
    T.tops = [f["properties"].get("height_m") or 0 for f in T.features]
    for k, s in seen.items():
        if "fit" in s:
            T.tops[k] = max(p[7] for p in rows_of(s["fit"], T.outlines[k][0]))
    rows, kept, kinds, beside, tally = {}, {}, {}, {}, Counter()
    for k in todo:
        f, s = T.features[k], seen[k]
        old = T.tops[k]
        record = {}
        if "fit" in s:
            parts = rows_of(s["fit"], T.outlines[k][0])
            main_part = max(parts, key=lambda p: p[3] * p[4])
            top = max(p[7] for p in parts)
            record = dict(height_m=top, shape={"around": "hipped"}.get(main_part[0], main_part[0]), error_m=round(s["fit"].error, 2), near=round(s["fit"].inliers, 2))
            if len(parts) > 1 or parts[0][0] != "flat":
                record["parts"] = parts
            if s["source"] == "lod2":
                record["from"] = "lod2"
            tally[s["source"]] += 1
        else:
            kept[f["id"]] = s["kept"]
            top = old
            tally["kept: " + s["kept"]] += 1
        if kind := kind_of(k, s, top):
            kinds[f["id"]] = kind
            tally[kind] += 1
        if math.hypot(*s["moved"]) >= FAR_OFF_M and "fit" in s:
            beside[f["id"]] = [round(v, 1) for v in s["moved"]]
        if record:
            rows[f["id"]] = record
    line = lambda d: "{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, separators=(',', ':'))}" for k, v in sorted(d.items())) + "\n}"  # noqa: E731
    form = "simplest forms fitted to "
    head = dict(note="Written by tools/roofs.py; do not edit. Rows of `parts`: Tyaicoon/docs/SCENES.md, roof_parts.",
                sources=dict(survey=dict(url=SURFACE, name="GUGiK NMPT 0.5 m and NMT 1 m", method=form + "the GUGiK surface model 0.5 m (laser scanning of 2025)"),
                             lod2=dict(url=MODELS, name="GUGiK 3D building models LoD2", method=form + "the GUGiK 3D building model of 2017, for trees hide the roof in the survey of 2025")),
                reasons=REASONS)
    (HERE / "roofs.json").write_text(
        json.dumps(head, ensure_ascii=False, indent=1)[:-2] + ',\n"buildings": ' + line(rows) + ',\n"kept": ' + line(kept)
        + ',\n"beside": ' + line(beside) + "\n}\n")
    told = "estimated from size, height, roof, chimneys, a house number and what stands near; not observed"
    (HERE / "kinds.json").write_text(json.dumps(dict(note="Written by tools/roofs.py; do not edit.", method=told), indent=1)[:-2] + ',\n"buildings": ' + line(kinds) + "\n}\n")
    area = json.loads((HERE / "area.json").read_text())
    area.update(building_roofs_file="roofs.json", building_kinds_file="kinds.json")
    for way in GONE:
        area["building_overrides"].setdefault(f"building-osm-way-{way}", {}).update(absent=True, evidence=GONE_EVIDENCE)
    (HERE / "area.json").write_text(json.dumps(area, ensure_ascii=False, indent=1))
    print(len(GONE), "marked as gone,", len(beside), f"outlines {FAR_OFF_M} m or more beside the walls")
    print(len(todo), "buildings without a model:", dict(sorted(tally.items())))
    forms = Counter(tuple(sorted(p[0] for p in r["parts"])) if "parts" in r else ("flat",) for r in rows.values() if "shape" in r)
    print("forms:", dict((" + ".join(k), n) for k, n in forms.most_common(24)))
    return seen


def _child(town):
    global T
    T = town


if __name__ == "__main__":
    if sys.argv[1] == "--lod2":
        read_lod2(*sys.argv[2:4])
    else:
        main(*sys.argv[1:4])
