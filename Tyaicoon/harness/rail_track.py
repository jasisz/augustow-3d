# SPDX-License-Identifier: GPL-3.0-or-later
"""Lay mapped railway tracks on the ground: one smooth running level over rough terrain samples, flush level
crossings, spans over water and the platforms beside them.

An area opts in with `"rail_track": {"sleepers": "wood"}` (or `"concrete"`). Only `railway=rail` is drawn: a disused, abandoned or razed track has another tag.

`pieces` cuts a way into short features, so each tile owns its own stretch. `lay` runs when the terrain is final. The
running level at any point is a function of its position alone (a weighted mean of the ground along all tracks within
SMOOTH_M), so pieces, ways and neighbouring tracks meet without a step. Everything it writes is derived."""

import math

import numpy as np
from scipy.spatial import cKDTree
from shapely import STRtree
from shapely.geometry import LineString, Point, Polygon, shape
from shapely.ops import unary_union

from .terrain_crossings import Lattice

SLEEPERS = {"wood", "concrete"}
PIECE_M = 110.0  # longest feature; a tile keeps the terrain under everything it owns
STEP_M = 4.0
SMOOTH_M = 12.0
RAIL_M = 0.40  # rail head above the running ground
ROAD_M, PATH_M = 0.38, 0.47  # rail head above the ground inside a level crossing: just over the drawn carriageway or path
CROSSING_BLEND_M = 8.0
CLEAR_M = 4.5  # ground samples this close to a track never rise above its bed
ABUTMENT_M = 15.0  # ground this far beyond a span carries its level
TOLERANCE_M = 0.015
TREE_CLEAR_M = 2.6  # no trunk closer to the middle of a track
SIGNAL_SIDE_M = 2.4
BED_M = 3.8  # half width of the gravel on the ground


def settings(config):
    """The checked `rail_track` block of an area file, or None."""
    block = config.get("rail_track")
    if not block:
        return None
    if (
        not isinstance(block, dict)
        or set(block) != {"sleepers"}
        or block["sleepers"] not in SLEEPERS
    ):
        raise ValueError(f"rail_track needs sleepers, one of {sorted(SLEEPERS)}")
    return block


def pieces(coordinates, metres, limit=PIECE_M):
    """Cut a WGS84 line into equal parts of at most `limit` metres, keeping every mapped vertex."""
    points = [metres(*p) for p in coordinates]
    lengths = [0.0]
    for a, b in zip(points, points[1:]):
        lengths.append(lengths[-1] + math.dist(a, b))
    count = max(1, math.ceil(lengths[-1] / limit))
    cuts = [lengths[-1] * i / count for i in range(1, count)]
    out, part = [], [coordinates[0]]
    for i in range(1, len(points)):
        while cuts and cuts[0] < lengths[i]:
            cut = cuts.pop(0)
            if cut - lengths[i - 1] > 1e-6:
                t = (cut - lengths[i - 1]) / (lengths[i] - lengths[i - 1])
                part.append(tuple(a + (b - a) * t for a, b in zip(coordinates[i - 1], coordinates[i])))
            out.append(part)
            part = [part[-1]]
        part.append(coordinates[i])
    return [p for p in [*out, part] if len(p) > 1]


def signal_post(tags):
    """A mapped light signal; boards and signs on a plain post are left out."""
    for role in ("main", "combined", "shunting"):
        if tags.get(f"railway:signal:{role}:form") == "light":
            return dict(post="signal", low=role == "shunting", forward=tags.get("railway:signal:direction") != "backward")
    return None


def _simplify(points, tolerance):
    """Douglas-Peucker on (x, z, height): indices to keep."""
    keep, stack = {0, len(points) - 1}, [(0, len(points) - 1)]
    points = np.asarray(points)
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        d = points[b] - points[a]
        t = np.clip((points[a + 1 : b] - points[a])[:, :2] @ d[:2] / max(d[:2] @ d[:2], 1e-12), 0, 1)
        miss = np.linalg.norm(points[a + 1 : b] - points[a] - t[:, None] * d, axis=1)
        k = int(miss.argmax())
        if miss[k] > tolerance:
            keep.add(a + 1 + k)
            stack += [(a, a + 1 + k), (a + 1 + k, b)]
    return sorted(keep)


def _is_track(feature):
    return feature["properties"]["kind"] == "rail" and "track" in feature["properties"] and (
        feature["geometry"]["type"] == "LineString"
    )


def _ranks(tracks, lines):
    """Beds that overlap at a turnout lie a centimetre apart. Ways that meet or run together get different ranks."""
    way = [f["properties"]["osmId"] for f in tracks]
    near = {w: set() for w in way}
    for i, j in zip(*STRtree(lines).query(lines, predicate="dwithin", distance=4.0)):
        if way[i] != way[j]:
            near[way[i]].add(way[j])
    ranks = {}
    for w in sorted(near):
        used = {ranks.get(other) for other in near[w]}
        ranks[w] = next(r for r in range(len(near) + 1) if r not in used)
    return [ranks[w] for w in way]


class _Bed:
    """The running ground under all tracks, as a function of position."""

    def __init__(self, lattice, lines, spans):
        points, ground = [], []
        for line in lines:
            n = max(1, math.ceil(line.length / STEP_M))
            for i in range(n + 1):
                p = line.interpolate(i / n, normalized=True)
                points.append((p.x, p.y))
                ground.append(lattice.at(p.x, p.y))
        self.points, self.ground = np.array(points), np.array(ground)
        for a, b in spans:  # over water and its banks the track keeps the grade between the two abutments
            d = np.subtract(b, a)
            length = math.hypot(*d)
            t = (self.points - a) @ d / length**2
            across = np.abs((self.points - a) @ np.array([-d[1], d[0]]) / length)
            ends = []
            for end, sign in ((a, -1), (b, 1)):
                ends.append(np.mean([lattice.at(*(np.array(end) + sign * k * d / length)) for k in (0, 2, 4)]))
            inside = (t >= 0) & (t <= 1) & (across < 3)
            self.ground[inside] = (ends[0] + (ends[1] - ends[0]) * t)[inside]
        self.tree = cKDTree(self.points)

    def __call__(self, x, z):
        near = self.tree.query_ball_point((x, z), SMOOTH_M)
        if not near:
            return float(self.ground[self.tree.query((x, z))[1]])
        w = 1 - (np.hypot(*(self.points[near] - (x, z)).T) / SMOOTH_M) ** 2 + 1e-6
        return float(self.ground[near] @ w / w.sum())


def _rail_only_outlines(features, tracks, lines, flat):
    """Mapped bridge outlines that carry a track and nothing else: the span drawn for the track replaces the slab."""
    spans = [line.interpolate(0.5, normalized=True) for f, line in zip(tracks, lines) if f["properties"]["track"].get("bridge")]
    decks = [
        LineString(flat(f["geometry"]["coordinates"]))
        for f in features
        if f["geometry"]["type"] == "LineString"
        and f["properties"]["kind"] in {"road", "path", "bridge"}
        and (f["properties"]["kind"] == "bridge" or f["properties"].get("bridge"))
    ]
    out = set()
    for f in features:
        if f["properties"]["kind"] != "bridge" or f["geometry"]["type"] != "Polygon":
            continue
        area = Polygon(flat(f["geometry"]["coordinates"][0]))
        if any(area.covers(p) for p in spans) and not any(d.intersection(area).length > d.length / 2 for d in decks):
            out.add(f["id"])
    return out


def _level_crossings(features, tracks, lines):
    """(x, z, half length along the track, rail height) where a street or a path meets a track on the ground."""
    tree, out = STRtree(lines), []
    for f, line in features:
        p = f["properties"]
        height = ROAD_M if p["kind"] == "road" else PATH_M
        half = (p.get("width") or 2) / 2
        for k in tree.query(line, predicate="intersects"):
            if tracks[k]["properties"]["track"].get("bridge"):
                continue
            cut = line.intersection(lines[k])
            for q in getattr(cut, "geoms", [cut]):
                if q.geom_type != "Point":
                    continue
                direction = []
                for g in (line, lines[k]):
                    s = g.project(q)
                    a, b = g.interpolate(max(0, s - 1)), g.interpolate(min(g.length, s + 1))
                    n = a.distance(b) or 1
                    direction.append(((b.x - a.x) / n, (b.y - a.y) / n))
                (ux, uz), (vx, vz) = direction
                sine = max(0.35, abs(ux * vz - uz * vx))
                out.append((q.x, q.y, half / sine + 1.4 / sine, height, (ux, uz), half, p["kind"]))
    return out


def lay(terrain, features):
    """Set the levels of tracks, platforms and lineside posts in place. Returns (terrain, report)."""
    lat = Lattice(terrain)
    west, _, _, north = terrain["bbox"]
    flat = lambda geometry: [lat.xy(*p[:2]) for p in geometry]
    lonlat = lambda x, z: [round(west + x / lat.mx, 8), round(north - z / lat.mz, 8)]
    tracks = [f for f in features if _is_track(f)]
    if not tracks:
        return terrain, dict(pieces=0)
    lines = [LineString(flat(f["geometry"]["coordinates"])) for f in tracks]
    spans = []
    for f, line in zip(tracks, lines):
        if f["properties"]["track"].get("bridge"):
            a, b = np.array(line.coords[0]), np.array(line.coords[-1])
            u = (b - a) / np.linalg.norm(b - a)
            spans.append((a - u * ABUTMENT_M, b + u * ABUTMENT_M))
    outlines = _rail_only_outlines(features, tracks, lines, flat)
    features[:] = [f for f in features if f["id"] not in outlines]
    bed = _Bed(lat, lines, spans)
    original = lat.E.copy()

    # The bed cuts through a platform edge or a bank that the terrain samples smear over it.
    tree = STRtree(lines)
    lowered = 0
    nodes = set()
    for line in lines:
        x0, z0, x1, z1 = line.bounds
        for j in range(max(0, int((z0 - CLEAR_M) / lat.dz)), min(lat.E.shape[0], int((z1 + CLEAR_M) / lat.dz) + 2)):
            for i in range(max(0, int((x0 - CLEAR_M) / lat.dx)), min(lat.E.shape[1], int((x1 + CLEAR_M) / lat.dx) + 2)):
                nodes.add((j, i))
    for j, i in sorted(nodes):
        x, z = i * lat.dx, j * lat.dz
        if len(tree.query(Point(x, z), predicate="dwithin", distance=CLEAR_M)):
            level = bed(x, z)
            if lat.E[j, i] > level:
                lat.E[j, i] = level
                lowered += 1

    ground_ways = [
        (f, LineString(flat(f["geometry"]["coordinates"])))
        for f in features
        if f["properties"].get("kind") in {"road", "path"}
        and f["geometry"]["type"] == "LineString"
        and not any(f["properties"].get(k) for k in ("tunnel", "indoor", "deck_outline_id", "roof_access", "deck_stair"))
    ]
    crossings = _level_crossings(ground_ways, tracks, lines)
    at = cKDTree([c[:2] for c in crossings]) if crossings else None

    def rail_top(x, z):
        top = bed(x, z) + RAIL_M
        best = 0
        for k in at.query_ball_point((x, z), 40) if at else ():
            cx, cz, half, height = crossings[k][:4]
            weight = min(1, max(0, 1 - (math.hypot(x - cx, z - cz) - half) / CROSSING_BLEND_M))
            if (weight, height) > (best, 0) and weight:
                ground = max(lat.at(x + dx, z + dz) for dx, dz in ((0, 0), (0.8, 0), (-0.8, 0), (0, 0.8), (0, -0.8)))
                candidate = (bed(x, z) + RAIL_M) * (1 - weight) + (ground + height) * weight
                top = candidate if weight > best else max(top, candidate)
                best = max(best, weight)
        return top

    for f, line, rank in zip(tracks, lines, _ranks(tracks, lines)):
        track = f["properties"]["track"]
        stops = {0.0, line.length, *(line.project(Point(p)) for p in line.coords)}
        n = max(1, math.ceil(line.length / STEP_M))
        stops |= {line.length * i / n for i in range(n + 1)}
        rows = []
        for s in sorted(stops):
            p = line.interpolate(s)
            if not rows or math.hypot(p.x - rows[-1][0], p.y - rows[-1][1]) > 1e-4:
                rows.append((p.x, p.y, rail_top(p.x, p.y)))
        rows = [rows[i] for i in _simplify(rows, TOLERANCE_M)]
        ends = f["geometry"]["coordinates"][0], f["geometry"]["coordinates"][-1]
        middle = [lonlat(x, z) for x, z, _ in rows[1:-1]]
        f["geometry"] = dict(type="LineString", coordinates=[list(ends[0]), *middle, list(ends[1])])
        track["top"] = [round(h, 3) for _, _, h in rows]
        if rank:
            track["rank"] = rank
        if track.pop("bridge", None):
            # How far the ground gives way beyond each end: that stretch stands on an abutment.
            a, b = np.array(line.coords[0]), np.array(line.coords[-1])
            u = (b - a) / np.linalg.norm(b - a)
            track["abutments_m"] = []
            for end, out in ((a, -u), (b, u)):
                wall = 1.0
                while wall < ABUTMENT_M - 1 and lat.at(*(end + out * wall)) < bed(*(end + out * wall)) - 0.45:
                    wall += 0.5
                track["abutments_m"].append(wall)

    platforms = 0
    before = Lattice(dict(terrain))
    before.E = original
    for f in features:
        p = f["properties"]
        if p["kind"] != "platform" or "track" not in p or f["geometry"]["type"] != "Polygon":
            continue
        rings, tops = [], []
        for ring in f["geometry"]["coordinates"]:
            edge = LineString(flat(ring))
            n = lambda length: max(1, math.ceil(length / 8))
            points = []
            for a, b in zip(edge.coords, edge.coords[1:]):
                k = n(math.dist(a, b))
                points += [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for i in range(k)]
            high = []
            for x, z in points:
                h = max(before.at(x + dx, z + dz) for dx in (-2.5, 0, 2.5) for dz in (-2.5, 0, 2.5))
                if len(tree.query(Point(x, z), predicate="dwithin", distance=12)):
                    h = max(h, bed(x, z) + RAIL_M + 0.25)
                high.append(h)
            xy, high = np.array(points), np.array(high)
            smooth = [high[np.hypot(*(xy - q).T) < 12].mean() + 0.08 for q in xy]
            rings.append([lonlat(*q) for q in [*points, points[0]]])
            tops.append([round(float(h), 2) for h in smooth])
        outline = Polygon([lat.xy(*q) for q in rings[0]])
        xy = np.array(outline.exterior.coords[:-1])
        x0, z0, x1, z1 = outline.bounds
        for j in range(max(0, int(z0 / lat.dz)), min(lat.E.shape[0], int(z1 / lat.dz) + 2)):
            for i in range(max(0, int(x0 / lat.dx)), min(lat.E.shape[1], int(x1 / lat.dx) + 2)):
                x, z = i * lat.dx, j * lat.dz
                if outline.dwithin(Point(x, z), 1):
                    lat.E[j, i] = min(lat.E[j, i], tops[0][int(np.hypot(*(xy - (x, z)).T).argmin())] - 0.1)
        f["geometry"] = dict(type="Polygon", coordinates=rings)
        p["track"]["top"] = tops
        platforms += 1

    posts = _posts(features, lines, crossings, lat, lonlat, bed)
    report = dict(
        status="Derived", pieces=len(tracks), length_m=round(sum(line.length for line in lines)), spans=len(spans),
        bridge_outlines_replaced=sorted(outlines), level_crossings=len(crossings), platforms=platforms, posts=posts, nodes_lowered=lowered,
        max_lowered_m=round(float((original - lat.E).max()), 2),
    )  # fmt: skip
    return dict(terrain, elevations=np.round(lat.E, 2).ravel().tolist()), report


def _posts(features, lines, crossings, lat, lonlat, bed):
    """Stand each mapped signal beside its track and the barriers of a level crossing beside the road."""
    tree, added, gone = STRtree(lines), [], set()
    for f in features:
        track = f["properties"].get("track") or {}
        if "post" not in track:
            continue
        gone.add(f["id"])
        x, z = lat.xy(*f["geometry"]["coordinates"])
        line = lines[int(tree.nearest(Point(x, z)))]
        if line.distance(Point(x, z)) > 3:
            continue
        places = []
        if track["post"] == "signal":
            s = line.project(Point(x, z))
            a, b = line.interpolate(max(0, s - 1)), line.interpolate(min(line.length, s + 1))
            way = 1 if track["forward"] else -1
            ux, uz = [v * way / (a.distance(b) or 1) for v in (b.x - a.x, b.y - a.y)]
            # x east, z south: the right hand of (ux, uz) is (-uz, ux). The lamps face the coming train.
            places.append((x - uz * SIGNAL_SIDE_M, z + ux * SIGNAL_SIDE_M, (-ux, -uz)))
        else:
            roads = [c for c in crossings if c[6] == "road" and math.hypot(c[0] - x, c[1] - z) < 6]
            if not roads:
                continue
            cx, cz, _, _, (ux, uz), half, _ = min(roads, key=lambda c: math.hypot(c[0] - x, c[1] - z))
            for sign in (-1, 1):  # traffic keeps to the right: one barrier on the near side of each approach
                far = next(k for k in range(4, 30) if tree.query(Point(
                    cx - sign * ux * k - sign * uz * half, cz - sign * uz * k + sign * ux * half), "dwithin", distance=3.6).size == 0)
                side = half + 0.9
                places.append((cx - sign * ux * far - sign * uz * side, cz - sign * uz * far + sign * ux * side,
                               (-sign * ux, -sign * uz)))
        for n, (px, pz, (dx, dz)) in enumerate(places):
            post = {k: v for k, v in track.items() if k != "forward"}
            post.update(facing=[round(dx, 3), round(dz, 3)])
            added.append(dict(f, id=f"{f['id']}-{n}", geometry=dict(type="Point", coordinates=lonlat(px, pz)),
                              properties=dict(f["properties"], track=post)))
    features[:] = [f for f in features if f["id"] not in gone] + added
    return len(added)


def bed_cover(geography, metres):
    """Crushed stone on the ground beside the tracks, and between tracks that lie close together as in a station."""
    lines = [
        LineString([metres(*p[:2]) for p in f["geometry"]["coordinates"]])
        for f in geography["features"]
        if _is_track(f) and "abutments_m" not in f["properties"]["track"]
    ]
    if not lines:
        return None
    return unary_union([line.buffer(BED_M + 4, quad_segs=2) for line in lines]).buffer(-4, quad_segs=2).simplify(0.3)


def clear_of_tracks(trees, geography, metres):
    """Leave out trunks that stand on a track."""
    tracks = [f for f in geography["features"] if _is_track(f)]
    if not tracks:
        return trees
    tree = STRtree([LineString([metres(*p[:2]) for p in shape(f["geometry"]).coords]) for f in tracks])
    return [
        t for t in trees
        if not len(tree.query(Point(metres(*t["geometry"]["coordinates"])), predicate="dwithin", distance=TREE_CLEAR_M))
    ]
