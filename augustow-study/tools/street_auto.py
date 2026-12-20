"""Whole streets at once: turn short observations of each house into town_house entries.

Usage: python street_auto.py STUDY SCENE
Reads STUDY/heritage/street_obs.json (what was seen on each house: storeys, colours, bays, door, balcony, gables,
dormers) and measures the rest from the GUGiK surface model: front width, depth, eave, ridge and ridge direction.
Writes STUDY/heritage/street_auto.json, a list of architecture entries that tools/townhouses.py appends.
"""
import os
import json, sys, warnings
from math import hypot
from pathlib import Path

import numpy as np
from pyproj import Transformer
from shapely import contains_xy
from shapely.geometry import Point, shape
from shapely.geometry import box, Polygon
from shapely.ops import nearest_points, transform

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).parent))
from gugik_heights import mosaic, bilinear

study = Path(sys.argv[1]); scene = json.loads(Path(sys.argv[2]).read_text())
fwd = Transformer.from_crs(4326, 2180, always_xy=True); inv = Transformer.from_crs(2180, 4326, always_xy=True)
feats = {b["id"]: b for b in scene["buildings"]["features"]}
roads = [(f["properties"].get("name") or "", transform(fwd.transform, shape(f["geometry"]))) for f in scene["geography"]["features"]
         if f["properties"].get("kind") == "road" and f["geometry"]["type"] == "LineString" and f["properties"].get("name")]
NMT = [study / "gugik/nmt.asc", *sorted((study / "city/gugik").glob("nmt_*.asc"))]
NMPT = [study / "gugik/nmpt.asc", *sorted((study / "city/gugik").glob("nmpt_*.asc"))]
GUGIK = {"name": "GUGiK NMPT 0.5 m and NMT 1 m (numerical surface and terrain models)",
         "url": "https://www.geoportal.gov.pl/pl/dane/numeryczny-model-pokrycia-terenu-nmpt/",
         "license": "Open data (Prawo geodezyjne i kartograficzne, art. 40a)", "date": "2025-05-13", "status": "Derived"}
SOURCES = {
    "sv": lambda where: {"name": f"Google Street View, {where}, September 2024 (looked at in a browser; visual reference only, not copied)",
                         "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference",
                         "date": "2024-09", "status": "Estimated"},
    "own": lambda where: {"name": f"Photograph by the project author: {where} (visual reference only, not published)",
                          "url": "https://github.com/jasisz/augustow-3d", "license": "All rights reserved; consulted as reference",
                          "date": "2026-12-18", "status": "Estimated"}}


def measure(way, want):
    poly = transform(fwd.transform, shape(feats[f"building-osm-way-{way}"]["geometry"]))
    name, road = min((r for r in roads if want.lower() in r[0].lower()), key=lambda r: r[1].distance(poly))
    anchor = nearest_points(road, poly.centroid)[0]
    corners = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
    sides = [(corners[i], corners[(i + 1) % 4]) for i in range(4)]
    a, b = min(sides, key=lambda s: Point((s[0][0] + s[1][0]) / 2, (s[0][1] + s[1][1]) / 2).distance(anchor))
    c = poly.minimum_rotated_rectangle.centroid; mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    half = hypot(c.x - mx, c.y - my); n = np.array([(c.x - mx) / half, (c.y - my) / half]); t = np.array([n[1], -n[0]])
    if np.dot(np.array(b) - np.array(a), t) < 0: a, b = b, a
    W, D = hypot(b[0] - a[0], b[1] - a[1]), 2 * half
    window = [v + s for v, s in zip(poly.bounds, (-20, -20, 20, 20))]
    gx, gy, ground, _, _ = mosaic(NMT, *window); sx, sy, surf, _, _ = mosaic(NMPT, *window)
    ts = np.arange(0.5, W, 1.0); ds = np.arange(0.5, D, 1.0); o = np.array(a)
    pts = o[None, None, :] + ts[None, :, None] * t[None, None, :] + ds[:, None, None] * n[None, None, :]
    h = bilinear(sx, sy, surf, pts[..., 0].ravel(), pts[..., 1].ravel()) - bilinear(gx, gy, ground, pts[..., 0].ravel(), pts[..., 1].ravel())
    h = np.where(contains_xy(poly, pts[..., 0].ravel(), pts[..., 1].ravel()), h, np.nan).reshape(len(ds), len(ts))
    lon, lat = inv.transform(anchor.x, anchor.y)
    frame = Polygon([(float(np.dot(np.array(q) - o, t)), float(np.dot(np.array(q) - o, n))) for q in poly.exterior.coords])
    return name, [round(lon, 7), round(lat, 7)], W, D, h, frame


def roof_rects(frame, W, D):
    """Rectangles of the street frame that together cover an L-, T- or U-shaped outline, largest first, so that no
    roof hangs over the empty part of the oriented rectangle. One rectangle when the outline nearly fills it."""
    frame = frame.buffer(0)
    if frame.area >= 0.9 * W * D:
        return [(0.0, W, 0.0, D)]
    def cuts(values, top):
        out = [0.0]
        for v in sorted(min(max(v, 0.0), top) for v in values) + [top]:
            if v - out[-1] > 0.8: out.append(v)
        out[-1] = top
        return out
    ts, ds = cuts([q[0] for q in frame.exterior.coords], W), cuts([q[1] for q in frame.exterior.coords], D)
    inside = np.array([[frame.intersection(box(ts[i], ds[j], ts[i + 1], ds[j + 1])).area >
                        0.6 * (ts[i + 1] - ts[i]) * (ds[j + 1] - ds[j]) for i in range(len(ts) - 1)] for j in range(len(ds) - 1)])
    rects = []
    while inside.any() and len(rects) < 4:
        best = None
        for j0 in range(len(ds) - 1):
            for j1 in range(j0 + 1, len(ds)):
                for i0 in range(len(ts) - 1):
                    for i1 in range(i0 + 1, len(ts)):
                        if inside[j0:j1, i0:i1].all():
                            area = (ts[i1] - ts[i0]) * (ds[j1] - ds[j0])
                            if best is None or area > best[0]: best = (area, i0, i1, j0, j1)
        area, i0, i1, j0, j1 = best
        if rects and (area < 6 or min(ts[i1] - ts[i0], ds[j1] - ds[j0]) < 1.6):
            break
        rects.append((ts[i0], ts[i1], ds[j0], ds[j1])); inside[j0:j1, i0:i1] = False
    return rects


def roof_of(h):
    ok = h[np.isfinite(h) & (h > 2.2)]
    if ok.size < 6:
        return 3.0, 3.0, "flat", "parallel"
    ridge, low = float(np.percentile(ok, 96)), float(np.percentile(ok, 10))
    by_d = np.nanmean(np.where(h > 2.2, h, np.nan), axis=1); by_t = np.nanmean(np.where(h > 2.2, h, np.nan), axis=0)
    spread_d, spread_t = np.nanmax(by_d) - np.nanmin(by_d), np.nanmax(by_t) - np.nanmin(by_t)
    if ridge - low < 1.1:
        return ridge, ridge, "flat", "parallel"
    return low, ridge, "gable", "parallel" if spread_d >= spread_t else "perpendicular"


TYPES = json.load(open("heritage/types.json")) if os.path.exists("heritage/types.json") else {}


def typed(o):
    """An observation may name a building type (heritage/types.json): the type gives the defaults, the observation
    overrides them, and the measurement of the building itself still sets its size and roof."""
    if not o.get("type"):
        return o
    if o["type"] not in TYPES:
        raise SystemExit(f"{o.get('name')}: unknown building type {o['type']!r}")
    return {**TYPES[o["type"]], **o}


def build(o):
    o = typed(o)
    road, anchor, W, D, h, frame = measure(o["way"], o.get("street", ""))
    rects = roof_rects(frame, W, D); m0, m1, n0, n1 = rects[0]
    eave, ridge, kind, along = roof_of(h)
    n = int(o.get("storeys", 1))
    if "eave_m" in o: eave = float(o["eave_m"])
    elif kind != "flat": eave = min(max(eave - 0.3, 2.7 * n + 0.2), 3.9 * n + 0.6, ridge - 0.8)
    if o.get("roof_kind"): kind = o["roof_kind"]
    if o.get("ridge"): along = o["ridge"]
    elif len(rects) > 1: along = "parallel" if m1 - m0 >= n1 - n0 else "perpendicular"   # ridge along the main wing
    if kind == "flat":      # one level: the usual roof height, not the eave of a pitched reading or a tree above it
        ok = h[np.isfinite(h) & (h > 2.2)]
        eave = ridge = float(o.get("eave_m", np.percentile(ok, 60) if ok.size else 3.0 * n + 0.5))
    else:                   # a crown over the roof reads as a ridge: no steeper than about 50 degrees
        ridge = min(float(o.get("ridge_m", ridge)), eave + 0.6 * ((n1 - n0) if along == "parallel" else (m1 - m0)))
        ridge = max(ridge, eave + 0.8)
    plinth = float(o.get("plinth_m", 0.5)); floor = (eave - plinth - 0.25) / n
    win_h = min(1.75, max(1.1, floor - 1.35)); wide = float(o.get("window_m", 1.15))
    bays = int(o.get("bays", max(2, round(W / 3.0)))); at = [round(W * (i + 0.5) / bays, 2) for i in range(bays)]
    door = o.get("door", "middle"); door_t = None
    if door not in (None, "none"):
        door_t = {"left": at[0], "right": at[-1], "middle": at[len(at) // 2]}.get(door) if isinstance(door, str) else round(W * float(door), 2)
    shop = bool(o.get("shop"))
    ground = [v for v in at if door_t is None or abs(v - door_t) > 0.9]
    storeys = [dict(sill_m=round(plinth + (0.45 if shop else 0.95), 2), height_m=round(win_h + (0.5 if shop else 0), 2),
                    width_m=round(min(wide * (1.7 if shop else 1.0), W / bays - 0.5), 2), bays_t_m=ground)]
    for i in range(1, n):
        storeys.append(dict(sill_m=round(plinth + i * floor + 0.95, 2), height_m=round(win_h, 2), width_m=wide,
                            surround=bool(o.get("surround"))))
    wall, roof = o["wall"], o.get("roof", "#6f6f73")
    colors = dict(wall=wall, side=o.get("side", wall), trim=o.get("trim", wall), plinth=o.get("plinth", "#8f8b84"), roof=roof,
                  gable=o.get("gable_color", wall), glass=o.get("glass", "#5c676c"), door=o.get("door_color", "#4d3a30"),
                  frame=o.get("frame", "#f1efe8"), rail="#34302e", chimney=o.get("chimney", "#8a4a3c"), stone="#8f8b84")
    if o.get("ground"): colors["ground"] = o["ground"]
    front = dict(bays_t_m=at)
    if door_t is not None:
        front["doors"] = [dict(t_m=door_t, width_m=1.6 if shop else 1.05, height_m=2.3, steps=int(o.get("steps", 1)))]
    if o.get("balcony") and n > 1:
        b = o["balcony"]; bt = door_t if b is True or door_t is None and b is True else None
        bt = bt if bt is not None else (at[len(at) // 2] if b is True else round(W * float(b), 2))
        front["balconies"] = [dict(t_m=bt, width_m=min(3.2, W * 0.4), level_m=round(plinth + floor - 0.1, 2), depth_m=0.9)]
    g = o.get("gable")
    if g:
        t0, t1 = W * g.get("from", 0.3), W * g.get("to", 0.7)
        peak = float(g.get("peak_m", eave + (t1 - t0) * 0.45))
        gable = dict(t0_m=round(t0, 2), t1_m=round(t1, 2), eave_m=round(eave, 2), peak_m=round(peak, 2), kind=g.get("kind", "gable"))
        if g.get("kind") == "stepped": gable["steps"] = int(g.get("steps", 3))
        if peak - eave > 1.9:
            gable["window"] = dict(width_m=0.9, height_m=1.1, sill_m=round(eave + 0.5, 2), count=int(g.get("windows", 1)),
                                   spacing_m=1.5, arched=bool(g.get("arched")))
        front["gables"] = [gable]
    part = dict(kind=kind, ridge=along, ridge_m=round(ridge, 2))
    parts = [part]
    if len(rects) > 1 and kind != "flat":   # an outline with wings: one roof per wing instead of one over the whole rectangle
        part["rect_m"] = [round(v, 2) for v in rects[0]]
        pitch = (ridge - eave) / (((n1 - n0) if along == "parallel" else (m1 - m0)) / 2)
        for a0, a1, b0, b1 in rects[1:]:
            wing = "parallel" if a1 - a0 >= b1 - b0 else "perpendicular"
            half = min(a1 - a0, b1 - b0) / 2
            parts.append(dict(kind="gable" if kind == "half_hip" else kind, ridge=wing, rect_m=[round(v, 2) for v in (a0, a1, b0, b1)],
                              ridge_m=round(eave + max(0.6, min(pitch, 1.0) * half), 2)))
    roof_d = dict(overhang_m=float(o.get("overhang_m", 0.4)), parts=parts)
    if o.get("dormers") and kind != "flat" and along == "parallel":
        k = int(o["dormers"]); spots = [m0 + (m1 - m0) * (i + 0.5) / k for i in range(k)] if n0 < 1.0 else []
        if g: spots = [s for s in spots if not W * g.get("from", 0.3) - 0.8 < s < W * g.get("to", 0.7) + 0.8]
        roof_d["dormers"] = [dict(t_m=round(s, 2), width_m=1.5, height_m=1.3, up=0.2, kind=o.get("dormer_kind", "gable"),
                                  color=o.get("dormer_color", wall)) for s in spots]
    params = dict(front_at="front", eave_m=round(eave, 2), plinth_m=plinth, colors=colors, cornice=dict(height_m=0.25, dentils=bool(o.get("dentils"))),
                  storeys=storeys, front=front, roof=roof_d)
    if o.get("ground"): params["ground_m"] = round(plinth + floor - 0.2, 2)
    if o.get("blank"): params["blank"] = o["blank"]
    if o.get("walls"): params["walls"] = o["walls"]   # brick or timber cladding, drawn as a pattern
    if n > 1 and o.get("string_course"): params["string_courses_m"] = [round(plinth + floor - 0.15, 2)]
    if o.get("chimney", True) and kind != "flat":
        params["chimneys"] = [dict(t_m=round(W * 0.35, 2), d_m=round(D * 0.5, 2), top_m=round(ridge + 0.9, 2), size_m=[0.7, 0.6])]
    return {"target": f"building-osm-way-{o['way']}", "recipe": "town_house", "name": o["name"], "anchors": {"front": anchor},
            "params": params,
            "evidence": f"Measured from the GUGiK surface model: front {W:.1f} m to {road}, depth {D:.1f} m, eave about {eave:.1f} m, "
                        f"top {ridge:.1f} m, roof {kind} ({along} ridge). Seen and estimated: {o['seen']} Storey heights, evenly "
                        f"spaced bays, opening sizes, the sides and the back are schematic estimates. The outline is the "
                        f"OpenStreetMap footprint.",
            "sources": [GUGIK, SOURCES[o.get("source", "sv")](o.get("where", road)),
                        {"name": "OpenStreetMap contributors", "url": f"https://www.openstreetmap.org/way/{o['way']}",
                         "license": "ODbL 1.0", "date": "2026-12-18", "status": "Observed"}]}


obs = json.loads((study / "heritage/street_obs.json").read_text())
# Measuring a house takes a moment and its result changes only with the observation, the footprint or this file.
import hashlib
cache_file = study / "city/street_auto.cache.json"
cache = json.loads(cache_file.read_text()) if cache_file.exists() else {}
code = hashlib.sha1(Path(__file__).read_bytes() + json.dumps(TYPES, sort_keys=True).encode()
                    + json.dumps(sorted((n, g.wkt) for n, g in roads)).encode()).hexdigest()
out, kept = [], {}
for o in obs:
    if f"building-osm-way-{o['way']}" not in feats:
        print("missing in scene:", o["way"], o["name"]); continue
    key = hashlib.sha1((code + json.dumps(o, sort_keys=True) + json.dumps(feats[f"building-osm-way-{o['way']}"]["geometry"])).encode()).hexdigest()
    e = kept[key] = cache.get(key) or build(o); out.append(e)
    p = e["params"]; print(o["way"], o["name"][:38], "| eave", p["eave_m"], "| roof", p["roof"]["parts"][0])
(study / "heritage/street_auto.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
cache_file.write_text(json.dumps(kept, ensure_ascii=False))
print(len(out), "street entries written")
