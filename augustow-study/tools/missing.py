"""Buildings that stand in the town and are not on the map: finds them, draws them for a pair of eyes, writes outlines.json.

    python -I tools/missing.py find  SCENE.json GRIDS BDOT.xml WORK [LOD2.json]    candidates, with outlines, into WORK/candidates.json
    python -I tools/missing.py look  WORK [FROM]                        contact sheets on the orthophoto, 80 to a sheet
    python -I tools/missing.py write WORK SCENE.json GRIDS              outlines.json, and heights and walls in area.json
    python -I tools/missing.py move                                     only the moved outlines of outlines.json, the parts of houses
                                                                        and the redrawn outlines, from outlines-seen.json
    python -I tools/missing.py parts GRIDS                              the same, and the heights and walls of those parts in area.json

SCENE.json is the built scene; GRIDS as for roofs.py; BDOT.xml the layer OT_BUBD_A of the county (address below). OpenStreetMap was asked
first and had none of them (24 December 2026). The sources, all GUGiK, in this order:

  register   buildings of BDOT10k, most of them with the outline of the land register, which are high in the survey and not in our town;
  survey     surfaces 1.9 m or more above the ground in the scanning of 13 May 2025 that are smooth as roofs are, with a right-angled
             outline fitted to them: sheds, garages and garden houses no register lists. The turn comes from the edges on the photograph;
  models     what both leave out but the 3D building models of 2017 have (LOD2.json of roofs.py) and the scanning of 2025 still finds high;
  orthophoto 2025, 5 cm: every candidate was looked at by eye. outlines-seen.json keeps each verdict by place, east and north in EPSG:2180:
             "" for a building, else why not. What was never looked at is not written, only counted.

The same file holds the outlines that lay beside their walls (`moved`, looked at one by one) and the houses another one replaced (`replaced`).
Where the map holds only a piece of a house, the rest is there as `parts`, outlines of their own beside the mapped one, or the house has a new outline (`redrawn`)."""

import json
import math
import re
import sys
import urllib.request
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np
import shapely
from pyproj import Transformer
from scipy import ndimage as nd
from shapely import STRtree, contains_xy
from shapely.affinity import rotate, translate
from shapely.geometry import Polygon, box, shape

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / "tools"), str(HERE.parent / "Tyaicoon")]
import roof_fit  # noqa: E402
import roofs  # noqa: E402
import typology  # noqa: E402

REGISTER = "https://opendata.geoportal.gov.pl/bdot10k/schemat2021/20/2001_GML.zip"
PHOTO = "https://mapy.geoportal.gov.pl/wss/service/PZGIK/ORTO/WMS/HighResolution"
SOURCES = {
    "register": dict(name="GUGiK BDOT10k, buildings of the county of Augustów", url=REGISTER, license="Open data (Prawo geodezyjne i kartograficzne, art. 40a)",
                     date="2025-10-31", method="outline of the land register in BDOT10k, standing in the GUGiK survey of 2025-05-13 and on the orthophoto of 2025"),
    "survey": dict(name="GUGiK NMPT 0.5 m and NMT 1 m, buildings missing from the map", url="https://opendata.geoportal.gov.pl/NumDaneWys/NMPT/", license="Open data (Prawo geodezyjne i kartograficzne, art. 40a)",
                   date="2025-05-13", method="right-angled outline fitted to the roof in the GUGiK surface model 0.5 m, looked at on the orthophoto of 2025"),
    "models": dict(name="GUGiK 3D building models LoD2 of 2017, buildings missing from the map", url=roofs.MODELS, license="Open data (Prawo geodezyjne i kartograficzne, art. 40a)",
                   date="2017", method="outline of the GUGiK 3D building model of 2017, standing in the GUGiK survey of 2025-05-13 and on the orthophoto of 2025"),
}
KINDS = {                                           # functions of the register as OpenStreetMap would tag them
    "budynek gospodarczy": "outbuilding", "garaż": "garage", "budynek jednorodzinny": "house", "budynek wielorodzinny": "apartments",
    "dom letniskowy": "bungalow", "domek kempingowy": "bungalow", "magazyn": "warehouse", "produkcyjny": "industrial",
    "warsztat remontowo-naprawczy": "industrial", "obiekt handlowo-usługowy": "retail", "siedziba firmy lub firm": "office", "hotel": "hotel",
}
LEAST_M2, LEAST_TOP_M, LEAST_REGISTER_M2 = 20, 2.5, 12
SAME_PLACE_M = 1.5                                  # a verdict holds for a candidate whose middle is this near
ROAD_SHARE = 0.15                                   # a corner on a mapped road is cut off, a building across one is left out
MINE = ("building-bdot-", "building-gugik-")         # ids of the buildings this tool adds
forward = Transformer.from_crs(4326, 2180, always_xy=True)


def plane(geometry):
    """Degrees to metres of EPSG:2180."""
    return shapely.transform(geometry, forward.transform, interleaved=False)


def parts(geometry):
    return [g for g in getattr(geometry, "geoms", [geometry]) if g.geom_type == "Polygon" and not g.is_empty]


# ------------------------------------------------------------------------------------------------------------- what we have
def our_town(scene, meta, size):
    """1 where an outline of ours is, 2 where a model has something high, on a raster of 0.25 m; and the outlines themselves.
    What this tool added is not ours, and what it moved is where the map has it, so that a second run finds the same."""
    from harness.model_overlaps import mesh_of

    raster = np.zeros((size[0] * 2, size[1] * 2), np.uint8)
    cell = lambda e, n: np.c_[(e - meta["x0"]) * 4, (meta["y0"] - n) * 4].round().astype(np.int32)  # noqa: E731
    outlines = {}
    for f in scene["buildings"]["features"]:
        if f["id"].startswith(MINE):
            continue
        whole = shape(f["geometry"])
        if move := f["properties"].get("footprint_moved_m"):
            east, north = move
            whole = translate(whole, -east / (111320 * math.cos(math.radians(whole.centroid.y))), -north / 111132)
        outlines[f["id"]] = parts(plane(whole))
        for p in outlines[f["id"]]:
            cv2.fillPoly(raster, [cell(*np.asarray(p.exterior.coords).T)], 1)
    for model in scene["architecture"]:
        lon, lat = model["origin"]
        east = 111320 * math.cos(math.radians(lat))
        for part in model["parts"]:
            if not (mesh := mesh_of(part)):
                continue
            t = mesh[0][mesh[1]]
            normal = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
            area = np.linalg.norm(normal, axis=1)
            t = t[(np.abs(normal[:, 1]) > 0.15 * area) & (t[:, :, 1].max(1) > 1.7) & (area > 0.3)]
            if not len(t):
                continue
            q = cell(*forward.transform(lon + t[..., 0].ravel() / east, lat - t[..., 2].ravel() / 111132)).reshape(-1, 3, 2)
            x, y, w, h = cv2.boundingRect(q.reshape(-1, 2))
            if x < 0 or y < 0 or x + w >= raster.shape[1] or y + h >= raster.shape[0]:
                continue
            patch = np.zeros((h + 1, w + 1), np.uint8)
            for triangle in q:
                cv2.fillConvexPoly(patch, triangle - [x, y], 2)
            raster[y:y + h + 1, x:x + w + 1] |= patch
    return raster, outlines


def register(path, bbox):
    """Buildings of BDOT10k in the area."""
    rows = []
    for text in Path(path).read_text(encoding="utf-8").split("<ot:OT_BUBD_A ")[1:]:
        rings = [[tuple(map(float, q)) for q in zip(*[iter(p.split())] * 2)] for p in re.findall(r"<gml:posList>([^<]*)", text)]
        lon, lat = forward.transform(*rings[0][0], direction="INVERSE")
        if bbox[0] < lon < bbox[2] and bbox[1] < lat < bbox[3]:
            one = lambda key: (re.search(rf"<ot:{key}[^>]*>([^<]*)", text) or (0, None))[1]  # noqa: E731, B023
            rows.append(dict(id=one("lokalnyId"), function=one("funkcjaSzczegolowaBudynku"), floors=one("liczbaKondygnacji"), drawn=one("zrodloDanychGeometrycznych"), rings=rings))
    return rows


class Ground:
    """The survey round a place, in metres of EPSG:2180."""

    def __init__(self, folder, raster=None):
        self.meta = json.loads((folder / "grid.json").read_text())["nmpt"]
        self.surface, self.bare = (np.load(folder / f"{k}.npy", mmap_mode="r") for k in ("nmpt", "nmt"))
        self.raster = raster

    def window(self, b, margin=5):
        x0, y0 = self.meta["x0"], self.meta["y0"]
        i, j = np.arange(int((y0 - b[3] - margin) * 2), int((y0 - b[1] + margin) * 2) + 1), np.arange(int((b[0] - margin - x0) * 2), int((b[2] + margin - x0) * 2) + 1)
        z = self.surface[i[0]:i[-1] + 1, j[0]:j[-1] + 1].astype(float) / 100
        z[z < -300] = np.nan
        ii, jj = np.meshgrid(i / 2, j / 2, indexing="ij")
        a, c = ii.astype(int), jj.astype(int)
        u, v = ii - a, jj - c
        q = [self.bare[a + p, c + r].astype(float) / 100 for p in (0, 1) for r in (0, 1)]
        ground = (q[0] * (1 - v) + q[1] * v) * (1 - u) + (q[2] * (1 - v) + q[3] * v) * u
        x, y = np.meshgrid(x0 + j / 2, y0 - i / 2)
        ours = (self.raster[i[0] * 2:(i[-1] + 1) * 2:2, j[0] * 2:(j[-1] + 1) * 2:2] & 1) > 0
        return x, y, z, z - ground, ground, ours

    def above(self, polygon):
        """The measured heights inside an outline, a little in from its edge."""
        inner = polygon.buffer(-0.4)
        inner = polygon if inner.is_empty else inner
        b, m = inner.bounds, self.meta
        i, j = np.arange(int((m["y0"] - b[3]) * 2), int((m["y0"] - b[1]) * 2) + 2), np.arange(int((b[0] - m["x0"]) * 2), int((b[2] - m["x0"]) * 2) + 2)
        ii, jj = np.meshgrid(i, j, indexing="ij")
        z, g = self.surface[ii, jj].astype(float) / 100, self.bare[ii // 2, jj // 2].astype(float) / 100
        keep = contains_xy(inner, m["x0"] + jj / 2, m["y0"] - ii / 2) & (z > -300) & (g > -300) & (z - g > 1.2)
        return (z - g)[keep] if keep.any() else np.array([2.5])

    def under(self, ring):
        """Of an outline: the share our town covers, the share that is high, and the median height."""
        a = (np.array(ring) - [self.meta["x0"], self.meta["y0"]]) * [4, -4]
        lo, hi = np.floor(a.min(0)).astype(int), np.ceil(a.max(0)).astype(int) + 1
        m = np.zeros((hi[1] - lo[1], hi[0] - lo[0]), np.uint8)
        cv2.fillPoly(m, [(a - lo).round().astype(np.int32)], 1)
        i, j = np.nonzero(m)
        ours = self.raster[lo[1]:hi[1], lo[0]:hi[0]][m > 0] > 0
        i, j = i + lo[1], j + lo[0]
        z, g = self.surface[np.rint(i / 2).astype(int), np.rint(j / 2).astype(int)].astype(float), self.bare[i // 4, j // 4].astype(float)
        above = np.where((z < -30000) | (g < -30000), np.nan, (z - g) / 100)
        return float(ours.mean()), float((above > 1.6).mean()), float(np.nanmedian(above)) if np.isfinite(above).any() else 0.0


# ------------------------------------------------------------------------------------------------------- roofs in the survey
def smooth_patches(ground, mask, bbox):
    """Patches of 14 m2 or more, high and smooth and not ours: their outlines as cells."""
    meta, out = ground.meta, []
    rows, columns = ground.surface.shape
    step, rim = 2000, 40
    five = np.ones((5, 5))
    across = np.tile(np.arange(-2, 3), (5, 1)).astype(float)
    for r in range(0, rows, step):
        for c in range(0, columns, step):
            a, b, d, e = max(0, r - rim), min(rows, r + step + rim), max(0, c - rim), min(columns, c + step + rim)
            z = np.asarray(ground.surface[a:b, d:e]).astype(np.float32)
            bad = z < -30000
            if bad.mean() > 0.98:
                continue
            g = np.asarray(ground.bare[a // 2:b // 2 + 2, d // 2:e // 2 + 2]).astype(np.float32)
            g[g < -30000] = np.nan
            ii, jj = np.meshgrid(np.arange(a, b) / 2 - a // 2, np.arange(d, e) / 2 - d // 2, indexing="ij")
            g = cv2.remap(g, jj.astype(np.float32), ii.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            z = z / 100
            above = np.nan_to_num(np.where(bad, np.nan, z - g / 100), nan=0)
            level = np.where(bad, 0, z).astype(float)
            level -= np.median(level)
            run = lambda values, k: cv2.filter2D(values, -1, k, borderType=cv2.BORDER_REFLECT)  # noqa: E731
            mean, square, east, north = run(level, five / 25), run(level * level, five / 25), run(level, across / 50), run(level, across.T / 50)
            rough = np.sqrt(np.maximum(square - mean * mean - 2 * east * east - 2 * north * north, 0))     # off the best plane of 2.5 m
            smooth = nd.minimum_filter(np.where(np.hypot(east, north) * 2 < 1.6, rough, 9), 5) < 0.09
            near = cv2.dilate(mask[a:b, d:e], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0
            patches, n = nd.label(nd.binary_opening((above > 1.9) & smooth & ~near, np.ones((4, 4))))
            for k, s in enumerate(nd.find_objects(patches), 1):
                q = patches[s] == k
                if q.sum() < 56:
                    continue
                cy, cx = (v + w.start for v, w in zip(nd.center_of_mass(q), s))
                if not (r <= cy + a < r + step and c <= cx + d < c + step):
                    continue
                e0, n0 = meta["x0"] + (cx + d) / 2, meta["y0"] - (cy + a) / 2
                lon, lat = forward.transform(e0, n0, direction="INVERSE")
                if not (bbox[0] < lon < bbox[2] and bbox[1] < lat < bbox[3]):
                    continue
                edge = max(cv2.findContours(q.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len).reshape(-1, 2) + [s[1].start + d, s[0].start + a]
                if len(edge) >= 4:
                    out.append(dict(e=e0, n=n0, area=q.sum() / 4, top=float(np.percentile(above[s][q], 95)), ring=[[meta["x0"] + x / 2, meta["y0"] - y / 2] for x, y in edge.tolist()]))
    return out


def rectangle(X, Y, m, w, angles):
    """(agreement, polygon, angle) of the rectangle that covers the cells m best; w = 0 where a neighbour stands."""
    middle, best = (X[m].mean(), Y[m].mean()), None
    for angle in angles:
        a = math.radians(angle)
        U = (X - middle[0]) * math.cos(a) + (Y - middle[1]) * math.sin(a)
        V = -(X - middle[0]) * math.sin(a) + (Y - middle[1]) * math.cos(a)

        def score(b):
            i = (U > b[0]) & (U < b[1]) & (V > b[2]) & (V < b[3])  # noqa: B023
            return (w * (i & m)).sum() / max(1e-6, (w * (i | m)).sum())

        b = [v + o for v, o in zip((*np.percentile(U[m], [3, 97]), *np.percentile(V[m], [3, 97])), (-0.25, 0.25, -0.25, 0.25))]
        s = score(b)
        for step in (0.5, 0.25):
            better = True
            while better:
                better = False
                for k in range(4):
                    for d in (-step, step):
                        c = list(b)
                        c[k] += d
                        if min(c[1] - c[0], c[3] - c[2]) >= 2 and (t := score(c)) > s + 1e-9:
                            b, s, better = c, t, True
        if best is None or s > best[0]:
            best = s, b, a
    s, b, a = best
    corners = [(b[0], b[2]), (b[1], b[2]), (b[1], b[3]), (b[0], b[3])]
    return s, Polygon([(middle[0] + u * math.cos(a) - v * math.sin(a), middle[1] + u * math.sin(a) + v * math.cos(a)) for u, v in corners]), math.degrees(a)


def largest_box(q):
    best, height = (0, None), np.zeros(q.shape[1], int)
    for i in range(q.shape[0]):
        height, stack = np.where(q[i], height + 1, 0), []
        for j in range(len(height) + 1):
            c, start = height[j] if j < len(height) else 0, j
            while stack and stack[-1][1] >= c:
                start, h = stack.pop()
                if h * (j - start) > best[0]:
                    best = h * (j - start), (i - h + 1, i + 1, start, j)
            stack.append((start, c))
    return best[1]


def cornered(X, Y, m, w, angle):
    """(agreement, polygon) of an outline of two or three rectangles, for a building with wings."""
    a, c, step = math.radians(angle), (X[m].mean(), Y[m].mean()), 0.25
    u = (np.arange(n := int(2 * max(np.ptp(X[m]), np.ptp(Y[m])) / step) + 20) - n / 2) * step
    U, V = np.meshgrid(u, u)
    x, y = c[0] + U * math.cos(a) - V * math.sin(a), c[1] + U * math.sin(a) + V * math.cos(a)
    q = cv2.remap(m.astype(np.float32), ((x - X[0, 0]) * 2).astype(np.float32), ((Y[0, 0] - y) * 2).astype(np.float32), cv2.INTER_LINEAR) > 0.5
    nine = np.ones((9, 9), np.uint8)
    labels, n = nd.label(cv2.morphologyEx(cv2.morphologyEx(q.astype(np.uint8), cv2.MORPH_CLOSE, nine), cv2.MORPH_OPEN, nine))
    if not n:
        return None
    left, boxes = labels == 1 + np.argmax(nd.sum(labels > 0, labels, range(1, n + 1))), []
    for _ in range(3):
        b = largest_box(left)
        if b is None or (b[1] - b[0]) * (b[3] - b[2]) * step * step < 5:
            break
        i0, i1, j0, j1 = b
        boxes.append(box(u[j0] - step / 2, u[i0] - step / 2, u[j1 - 1] + step / 2, u[i1 - 1] + step / 2).buffer(0.3, join_style="mitre"))
        left[i0:i1, j0:j1] = False
    whole = shapely.union_all(boxes).buffer(-0.3, join_style="mitre") if len(boxes) > 1 else None
    if whole is None or whole.geom_type != "Polygon" or whole.interiors:
        return None
    whole = Polygon([(c[0] + p * math.cos(a) - v * math.sin(a), c[1] + p * math.sin(a) + v * math.cos(a)) for p, v in whole.simplify(0.3).exterior.coords])
    if not whole.is_valid:
        return None
    i = contains_xy(whole, X, Y)
    return (w * (i & m)).sum() / max(1, (w * (i | m)).sum()), whole


def view(ring):
    """The square a photograph shows: its middle and half its side, metres."""
    (a, b), (c, d) = np.min(ring, 0), np.max(ring, 0)
    return (a + c) / 2, (b + d) / 2, max(9, int(max(c - a, d - b) * 0.78 + 1))


def photograph(e, n, r, folder, pixels=360):
    path = folder / f"{e:.0f}_{n:.0f}_{r}_{pixels}.jpg"
    for tried in range(6):
        if path.exists():
            break
        url = (f"{PHOTO}?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=Raster&STYLES=&CRS=EPSG:2180&BBOX={n - r},{e - r},{n + r},{e + r}"
               f"&WIDTH={pixels}&HEIGHT={pixels}&FORMAT=image/jpeg")
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "tyaicoon-study/0.1 (local city study)"}), timeout=30).read()
            if cv2.imdecode(np.frombuffer(data, np.uint8), 1) is not None:
                path.write_bytes(data)
        except OSError:
            if tried == 5:
                raise
    return path


def edges(ring, folder):
    """How strongly the edges on the photograph round a ring run at 0-89 degrees (0-1), and how clear the peak is."""
    e, n, r = view(ring)
    image = cv2.GaussianBlur(cv2.imread(str(photograph(e, n, r, folder)), 0), (0, 0), 2).astype(np.float32)
    gx, gy = cv2.Sobel(image, 5, 1, 0), cv2.Sobel(image, 5, 0, 1)
    strong, s, mask = np.hypot(gx, gy), 360 / (2 * r), np.zeros(image.shape, np.uint8)
    cv2.fillPoly(mask, [np.array([((x - e + r) * s, (n + r - y) * s) for x, y in Polygon(ring).buffer(1.2).exterior.coords]).astype(np.int32)], 1)
    k = (mask > 0) & (strong > np.percentile(strong[mask > 0], 70))
    turn = np.degrees(np.arctan2(-gy[k], gx[k])) % 90
    h = np.bincount(turn.astype(int) % 90, np.minimum(strong[k], np.percentile(strong[k], 80)), 90)
    h = np.convolve(np.r_[h[-6:], h, h[:6]], np.exp(-((np.arange(-6, 7) / 2.5) ** 2)), "valid")
    return h / h.max(), h.max() / np.median(h)


def outlined(patch):
    """The outline of a patch and how it fits, or the reason it is no building worth a look."""
    ring = Polygon(patch["ring"]).buffer(0.25)
    X, Y, z, above, ground, taken = G.window(ring.bounds)
    around = ring.minimum_rotated_rectangle
    inside = contains_xy(around.buffer(-0.3), X, Y) & (above > 1.2)
    if inside.sum() < 20:
        return "few"
    cx, cy = patch["e"], patch["n"]
    local = translate(around, -cx, -cy)
    if not roofs.good(roof_fit.fit(local, X[inside] - cx, Y[inside] - cy, z[inside] - np.median(ground[inside]))):
        return "no simple roof"
    for k in TREE.query(ring.buffer(4)):
        taken |= contains_xy(KNOWN[k], X, Y)
    core = contains_xy(ring, X, Y) & (above > 1.6) & ~taken
    if core.sum() < 30:
        return "few"
    base = float(np.median(ground[core]))
    found = roof_fit.fit(local, X[core] - cx, Y[core] - cy, z[core] - base)
    if not found:
        return "few"
    a = math.radians(found.angle)
    U, V = (X - cx) * math.cos(a) + (Y - cy) * math.sin(a), -(X - cx) * math.sin(a) + (Y - cy) * math.cos(a)
    roof = roof_fit.surface_filled(found.parts, U.ravel(), V.ravel(), rotate(local, -found.angle, origin=(0, 0))).reshape(X.shape)
    on = (np.abs(z - base - roof) < 0.45) & (above > 1.5) & ~taken & (nd.distance_transform_edt(~core) < 7)
    m = nd.binary_opening(on, np.ones((3, 3))) | core
    labels, _ = nd.label(m)
    m = np.isin(labels, np.setdiff1d(np.unique(labels[core]), [0])) & (on | core)
    w = np.where(taken, 0.0, 1.0)
    first = rectangle(X, Y, m, w, [roof_fit.main_angle(around) + d for d in (-6, -3, 0, 3, 6)])
    if first[1].area < LEAST_M2 - 1:
        return "small"
    turned, clear = edges(list(first[1].exterior.coords), PHOTOS)
    best = max((rectangle(X, Y, m, w, (angle - 2, angle, angle + 2)) for angle in range(0, 90, 6)),
               key=lambda r: r[0] + 0.09 * turned[int(r[2]) % 90] * min(1, (clear - 1) / 1.5))
    degree = math.floor(best[2])
    peak = max(range(-7, 8), key=lambda d: turned[(degree + d) % 90])
    exact = rectangle(X, Y, m, w, (degree + peak + 0.5,))
    if exact[0] > best[0] - 0.03:
        best = exact
    agreement, polygon, angle = best
    if polygon.area > 32 and agreement < 0.86 and (wings := cornered(X, Y, m, w, angle)) and wings[0] > agreement + 0.05:
        agreement, polygon = wings
    polygon = polygon.buffer(-0.15, join_style="mitre")
    if polygon.geom_type != "Polygon" or polygon.is_empty:
        return "small"
    inner, ring_out = contains_xy(polygon.buffer(-0.3), X, Y), contains_xy(polygon.buffer(1.4), X, Y) & ~contains_xy(polygon.buffer(0.55), X, Y) & ~taken
    high, top = float((above[inner] > 1.5).mean()), float(np.nanpercentile(above[inner], 95))
    low = float((above[ring_out] < 1.3).mean()) if ring_out.any() else 0
    if polygon.area < LEAST_M2 - 0.5 or top < LEAST_TOP_M:
        return "small"
    if agreement < 0.72 or low < 0.25 or high < 0.8:
        return "no clear shape"
    return dict(source="survey", ring=[[round(v, 2) for v in c] for c in polygon.exterior.coords[:-1]], agreement=round(float(agreement), 2))


def _child(ground, known, photos):
    global G, KNOWN, TREE, PHOTOS
    G, KNOWN, PHOTOS = ground, known, photos
    TREE = STRtree(known)


def find(scene, grids, bdot, work, models=None):
    grids, work = Path(grids), Path(work)
    photos = work / "photos"
    photos.mkdir(parents=True, exist_ok=True)
    scene = json.loads(Path(scene).read_text())
    if not (grids / "grid.json").exists():
        roofs.make_grids(grids, scene["bbox"], HERE)
    ground = Ground(grids)
    ground.raster, _ = our_town(scene, ground.meta, ground.surface.shape)
    rows, found, tally = register(bdot, scene["bbox"]), [], Counter()
    known = [Polygon(r["rings"][0]).buffer(0) for r in rows]
    for row, polygon in zip(rows, known):
        ours, high, middle = ground.under(row["rings"][0])
        if ours < 0.25:
            why = "small" if polygon.area < LEAST_REGISTER_M2 else "not high in the survey" if high <= 0.6 else ""
            tally["register: " + (why or "to look at")] += 1
            if not why:
                found.append(dict(source="register", id=row["id"], function=row["function"], floors=row["floors"], drawn=row["drawn"],
                                  ring=[list(c) for c in row["rings"][0][:-1]], holes=[[list(c) for c in r[:-1]] for r in row["rings"][1:]]))
    mask = (ground.raster[::2, ::2] & 1).astype(np.uint8)
    tree, patches = STRtree(known), []
    for patch in smooth_patches(ground, mask, scene["bbox"]):
        cells = Polygon(patch["ring"]).buffer(0.25)
        if ground.under(patch["ring"])[0] > 0.35:
            tally["survey: ours"] += 1
        elif max((known[k].intersection(cells).area / cells.area for k in tree.query(cells)), default=0) > 0.35:
            tally["survey: in the register"] += 1
        elif patch["area"] < 19:
            tally["survey: small"] += 1
        else:
            patches.append(patch)
    with Pool(8, _child, (ground, known, photos)) as pool:
        for patch, seen in zip(patches, pool.imap(outlined, patches, 4)):
            tally["survey: " + (seen if isinstance(seen, str) else "to look at")] += 1
            if not isinstance(seen, str):
                found.append(seen)
    tree = STRtree(have := [Polygon(c["ring"]).buffer(0) for c in found])
    for row in json.loads(Path(models).read_text()) if models else ():
        ring = [list(p[:2]) for p in max(row["ground"], key=len)]
        polygon, (lon, lat) = Polygon(ring).buffer(0), forward.transform(*ring[0], direction="INVERSE")
        if polygon.area < LEAST_M2 or not (scene["bbox"][0] < lon < scene["bbox"][2] and scene["bbox"][1] < lat < scene["bbox"][3]):
            continue
        ours, high, _ = ground.under(ring)
        if ours <= 0.25 and high > 0.6 and max((polygon.intersection(have[k]).area for k in tree.query(polygon)), default=0) < 0.3 * polygon.area:
            tally["models: to look at"] += 1
            found.append(dict(source="models", ring=ring[:-1] if ring[0] == ring[-1] else ring))
    for c in found:
        c["at"] = [round(v, 1) for v in Polygon(c["ring"]).centroid.coords[0]]
    found.sort(key=lambda c: (list(SOURCES).index(c["source"]), c["at"][1] // 400, c["at"]))
    (work / "candidates.json").write_text(json.dumps(found))
    print(len(rows), "buildings of the register;", len(found), "candidates to look at;", dict(sorted(tally.items())))


def look(work, start=0):
    """Sheets of 80: the outline in red on the photograph."""
    work = Path(work)
    found, seen = json.loads((work / "candidates.json").read_text()), verdicts()
    side, cells = 180, []
    for k, c in enumerate(found[int(start):], int(start)):
        e, n, r = view(c["ring"])
        image = cv2.resize(cv2.imread(str(photograph(e, n, r, work / "photos"))), (side, side), interpolation=cv2.INTER_AREA)
        cv2.polylines(image, [np.array([((x - e + r) * side / (2 * r), (n + r - y) * side / (2 * r)) for x, y in c["ring"]]).round().astype(np.int32)], True, (40, 40, 255), 1)
        image = np.vstack([image, np.full((20, side, 3), 255, np.uint8)])
        verdict = seen(c["at"])
        cv2.putText(image, f"{k} {Polygon(c['ring']).area:.0f}m2 {'?' if verdict is None else verdict}", (3, side + 14), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 0, 0), 1, cv2.LINE_AA)
        cells.append(np.pad(image, ((0, 4), (0, 6), (0, 0)), constant_values=255))
    for s in range(0, len(cells), 80):
        page = cells[s:s + 80] + [np.full_like(cells[0], 255)] * (-len(cells[s:s + 80]) % 10)
        cv2.imwrite(str(work / f"sheet-{int(start) + s:04d}.jpg"), np.vstack([np.hstack(page[i:i + 10]) for i in range(0, len(page), 10)]), [cv2.IMWRITE_JPEG_QUALITY, 85])


# ------------------------------------------------------------------------------------------------------------------ writing
def verdicts():
    rows = json.loads((HERE / "outlines-seen.json").read_text())["seen"]
    tree = STRtree(shapely.points([r[:2] for r in rows]))

    def verdict(at):
        k = tree.query_nearest(shapely.points(at), max_distance=SAME_PLACE_M)
        return rows[int(k[0])][2] if len(k) else None
    return verdict


def clear_of(polygon, others):
    """The outline without what stands on its edge, thin strips gone; None when too little is left."""
    left = polygon
    for other in others:
        if left.intersection(other).area > 0.02:
            left = left.difference(other.buffer(0.04, join_style="mitre"))
    if left is polygon:
        return left
    most = lambda g: max(parts(g), key=lambda p: p.area, default=Polygon())  # noqa: E731
    left = most(left)
    if left.area < LEAST_REGISTER_M2 or left.area < 0.6 * polygon.area:
        return None
    left = most(left.buffer(-0.7, join_style="mitre").buffer(0.7, join_style="mitre")).simplify(0.05)
    for other in others:
        if left.intersection(other).area > 0.02:
            left = most(left.difference(other.buffer(0.02, join_style="mitre")))
    return left if left.area >= LEAST_REGISTER_M2 and left.is_valid else None


def displaced(seen):
    """The records of the outlines that the map draws beside their walls."""
    return {f"building-osm-way-{way}": {"from": source, "move_m": [east, north], "method": f"moved onto its walls {'as the land register has them' if source == 'register' else 'in the GUGiK surface model of 2025'}, looked at on the orthophoto of 2025"}
            for way, (east, north, source) in seen["moved"].items()}


def rest_of(seen):
    """The records of the parts of houses that the map leaves out, and those of the outlines drawn anew."""
    told = {"register": "as the land register has it", "survey": "fitted to the roof in the GUGiK surface model of 2025"}
    parts = {k: {"from": r["from"], "outline": r["outline"], "building": "yes", "part_of": f"building-osm-way-{r['of']}",
                 "method": f"the part of a mapped house that the map leaves out, {told[r['from']]}, standing in the GUGiK survey of 2025-05-13 and on the orthophoto of 2025"} for k, r in seen["parts"].items()}
    redrawn = {f"building-osm-way-{k}": {"from": r["from"], "outline": r["outline"], "method": f"drawn anew {told[r['from']]}, looked at on the orthophoto of 2025"} for k, r in seen["redrawn"].items()}
    return parts, redrawn


def listed(rows):
    """One record a line, by id."""
    return "{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False, separators=(',', ':'))}" for k, v in sorted(rows.items())) + "\n}"


def move():
    """Writes the moved outlines anew and leaves the added buildings as they are."""
    text, seen = (HERE / "outlines.json").read_text(), json.loads((HERE / "outlines-seen.json").read_text())
    moved, (parts, redrawn), buildings = displaced(seen), rest_of(seen), json.loads(text)["buildings"]
    buildings = {k: r for k, r in buildings.items() if "part_of" not in r} | parts
    (HERE / "outlines.json").write_text(text[:text.index(',\n"buildings": ')] + ',\n"buildings": ' + listed(buildings) + ',\n"moved": ' + listed(moved) + ',\n"redrawn": ' + listed(redrawn) + "\n}\n")
    print(len(moved), "outlines moved,", len(parts), "parts of houses added,", len(redrawn), "outlines drawn anew")


def parts(grids):
    """Heights of the parts and of the outlines drawn anew. A part of a house without a model takes the walls and the roof of the rest of it."""
    move()
    seen, area = json.loads((HERE / "outlines-seen.json").read_text()), json.loads((HERE / "area.json").read_text())
    ground, old = Ground(Path(grids), np.zeros((1, 1), np.uint8)), area["building_overrides"]
    for k in [k for k, r in old.items() if r.get("part_of")]:
        del old[k]
    for key, record, owner in [*((k, r, f"building-osm-way-{r['of']}" if r["of"].isdigit() else f"building-{r['of']}") for k, r in sorted(seen["parts"].items())),
                               *((f"building-osm-way-{k}", r, None) for k, r in sorted(seen["redrawn"].items()))]:
        polygon = plane(Polygon(record["outline"]))
        above = ground.above(polygon)
        row = dict(height_m=round(float(np.percentile(above, 90)), 1), height_status="Derived", height_method="90th percentile of GUGiK NMPT 0.5 m surface minus NMT 1 m ground inside the footprint", url=roofs.SURFACE)
        if owner:
            row["part_of"] = owner
            same = old.get(owner, {})
            row.update({k: same[k] for k in ("finish", "roof_shape", "type_method") if k in same})
            old[key] = row
        else:
            old.setdefault(key, {}).update(row)
    for way, (color, where) in sorted(seen["walls"].items()):                          # walls of plain buildings whose colour a picture shows
        old[f"building-osm-way-{way}"].setdefault("finish", {}).update(wall_color=color, wall_color_method=f"read off the picture from {where}")
    (HERE / "area.json").write_text(json.dumps(area, ensure_ascii=False, indent=1))


def write(work, scene, grids):
    work, scene = Path(work), json.loads(Path(scene).read_text())
    seen = json.loads((HERE / "outlines-seen.json").read_text())
    verdict, tally, buildings = verdicts(), Counter(), {}
    ground = Ground(Path(grids))
    ground.raster, ours = our_town(scene, ground.meta, ground.surface.shape)
    moved = displaced(seen)
    for key, record in moved.items():
        east, north = record["move_m"]
        there = [plane(translate(shapely.transform(p, lambda x, y: forward.transform(x, y, direction="INVERSE"), interleaved=False),
                                 east / (111320 * math.cos(math.radians(53.844))), north / 111132)) for p in ours[key]]
        ours[key] = there
    standing = [p for k, ps in ours.items() if k.rsplit("-", 1)[-1] not in seen["replaced"] for p in ps]
    roads = [plane(shape(f["geometry"])).buffer((f["properties"].get("width") or 2) / 2, cap_style="flat") for f in scene["geography"]["features"]
             if f["properties"]["kind"] in ("road", "path") and f["geometry"]["type"] == "LineString" and not f["properties"].get("bridge")]
    water = [plane(shape(f["geometry"])).buffer(0) for f in scene["geography"]["features"] if f["properties"]["kind"] == "water" and f["geometry"]["type"] == "Polygon"]
    gardens = allotments()
    trees = [STRtree(g) for g in (standing, roads, water)]
    placed = []
    found = json.loads((work / "candidates.json").read_text())
    found.sort(key=lambda c: (list(SOURCES).index(c["source"]), -Polygon(c["ring"]).area, c["at"]))
    for c in found:
        polygon, why = Polygon(c["ring"], c.get("holes") or ()).buffer(0), verdict(c["at"])
        if why != "":
            tally["not looked at" if why is None else why] += 1
            continue
        lanes = [roads[k] for k in trees[1].query(polygon, predicate="intersects")]
        if sum(polygon.intersection(r).area for r in lanes) > ROAD_SHARE * polygon.area:
            tally["across a road or path of the map"] += 1
            continue
        if sum(polygon.intersection(water[k]).area for k in trees[2].query(polygon, predicate="intersects")) > 0.5 * polygon.area:
            tally["over water"] += 1
            continue
        beside = [standing[k] for k in trees[0].query(polygon, predicate="intersects")] + [p for p in placed if p.intersects(polygon)]
        polygon = clear_of(polygon, beside + lanes)
        if polygon is None:
            tally["too little left beside its neighbours"] += 1
            continue
        placed.append(polygon)
        tally[c["source"] + ": added"] += 1
        middle = polygon.centroid
        key = f"building-bdot-{c['id'].lower()}" if c["source"] == "register" else f"building-gugik-{middle.x:.0f}-{middle.y:.0f}"
        assert key not in buildings, key
        polygon = polygon.normalize()
        rings = [[[round(v, 7) for v in forward.transform(*p, direction="INVERSE")] for p in ring.coords[:-1]] for ring in (polygon.exterior, *polygon.interiors)]
        garden = c["source"] != "register" and any(g.contains(middle) for g in gardens)
        record = {"from": c["source"], "outline": rings[0]}
        if len(rings) > 1:
            record["holes"] = rings[1:]
        kind = KINDS.get(c.get("function"), "allotment_house" if garden else "yes")
        if kind != "yes":
            record["building"] = kind
        if c.get("floors") and c["floors"].isdigit() and int(c["floors"]):
            record["floors"] = int(c["floors"])
        if c.get("drawn") not in (None, "EGiB"):
            record["method"] = SOURCES["register"]["method"].replace("outline of the land register in BDOT10k", "outline drawn in BDOT10k from an orthophoto or a base map")
        buildings[key] = record, polygon
    head = dict(note="Written by tools/missing.py; do not edit. Verdicts: outlines-seen.json. Fields: Tyaicoon/docs/BUILD.md, building_outlines_file.", sources=SOURCES)
    (HERE / "outlines.json").write_text(json.dumps(head, ensure_ascii=False, indent=1)[:-2] + ',\n"buildings": ' + listed({k: r for k, (r, _) in buildings.items()})
                                        + ',\n"moved": ' + listed(moved) + "\n}\n")
    move()
    finishes(buildings, seen, ground)
    print(len(buildings), "buildings added,", len(moved), "outlines moved,", len(seen["replaced"]), "replaced;", dict(sorted(tally.items())))


def allotments():
    from xml.etree import ElementTree

    root = ElementTree.parse(HERE / "district.osm").getroot()
    nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in root.iter("node")}
    return [plane(Polygon([nodes[n.get("ref")] for n in w.findall("nd") if n.get("ref") in nodes])).buffer(0) for w in root.iter("way")
            if any(t.get("k") == "landuse" and t.get("v") == "allotments" for t in w.findall("tag"))]


def finishes(buildings, seen, ground):
    """Height, type and wall colour of the added buildings in area.json, by the rules of gugik_heights.py and typology.py."""
    area = json.loads((HERE / "area.json").read_text())
    area["building_outlines_file"] = "outlines.json"
    old = area["building_overrides"]
    keep = {k: old.pop(k) for k in list(old) if k.startswith(MINE)}
    for way, evidence in seen["replaced"].items():
        old.setdefault(f"building-osm-way-{way}", {}).update(absent=True, evidence=evidence)
    for key, (record, polygon) in sorted(buildings.items()):
        X, Y, _, above, _, _ = ground.window(polygon.bounds, 1)
        inner = polygon.buffer(-0.5)
        v = above[contains_xy(inner if not inner.is_empty else polygon, X, Y) & np.isfinite(above)]
        v = v[v > 1.5]
        p20, p50, p90 = np.percentile(v, [20, 50, 90])
        kind, area_m2 = record.get("building", "yes"), polygon.area
        method, status, height = "90th percentile of GUGiK NMPT 0.5 m surface minus NMT 1 m ground inside the footprint", "Derived", p90
        most = 4.5 if kind in ("outbuilding", "garage", "allotment_house", "yes") and area_m2 < 60 else 7
        if p90 > 1.8 * p50 + 2 or p50 > most and area_m2 < 120 and p90 - p20 > 3:
            height, status = float(np.clip(p20, 2.5, most)), "Estimated"
            method = "trees over the roof: the lower fifth of the GUGiK heights inside the footprint, held to what such a building has"
        row = dict(height_m=round(float(height), 1), height_status=status, height_method=method, url=roofs.SURFACE)
        name = typology.classify(kind, area_m2, p50, height, 1, key)
        if kind == "allotment_house":
            name = "drewniany" if typology.pick((0, 0, 1), key, "garden") == 0 else "dom"
        if kind in ("house", "bungalow", "apartments", "hotel") and name in (None, "hala"):
            name = "dom" if kind != "bungalow" else "drewniany"
        if name:
            family, roof, walls, _, _ = typology.TYPES[name]
            finish = dict(family=family, type=name)
            if wall := typology.pick(walls, key, "wall"):
                finish["wall_color"] = wall
            row.update(roof_shape=roof, finish=finish, type_method=typology.METHOD if kind != "allotment_house" else "A garden house in an allotment garden: walls of boards or render, estimated; not observed")
        for field, value in keep.get(key, {}).get("finish", {}).items():                 # what roof_colors.py read stays
            if field.startswith("roof_"):
                row.setdefault("finish", {})[field] = value
        old[key] = row
    (HERE / "area.json").write_text(json.dumps(area, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    dict(find=find, look=look, write=write, move=move, parts=parts)[sys.argv[1]](*sys.argv[2:])
