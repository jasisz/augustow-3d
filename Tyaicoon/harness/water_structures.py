# SPDX-License-Identifier: GPL-3.0-or-later
"""Relate mapped decks to open water and their approaches before tile ownership is assigned."""

import math

from shapely import STRtree, transform, union_all
from shapely.geometry import LineString, Point, shape
from shapely.ops import nearest_points

from .footprint_geometry import projection
from .hydrography import parts


def _water_level(props, water, point, metres):
    """Sample the fitted plane in the terrain datum. Channels follow the viewer's terrain."""
    level = props.get("level")
    if not level:
        return None
    x, y = metres(*level["origin"])
    sample = nearest_points(point, water)[1]
    return round(level["elevation"] + (sample.x - x) * level["east"] + (sample.y - y) * level["north"], 3)


def _landing(deck, water, wgs84):
    # Bridge a short mapping gap only. A long extension could connect an offshore pontoon to the wrong bank.
    bank = water.boundary
    if deck.geom_type == "LineString":
        ends = [Point(deck.coords[i]) for i in (0, -1)]
        start = min(ends, key=lambda p: (water.contains(p), bank.distance(p)))
    else:
        # A long edge can lie flush with the bank. Choose its middle over a tied corner.
        near = nearest_points(deck.centroid, bank)[1]
        start = nearest_points(deck.exterior, near)[0]
        if start.distance(bank) > deck.distance(bank) + 0.5:
            start = nearest_points(deck.exterior, bank)[0]
    end = nearest_points(start, bank)[1] if water.contains(start) else start
    gap = start.distance(end)
    if gap > 5:
        return None
    if gap < 0.01:
        # A deck ending exactly at the bank still needs a short overlap with solid ground.
        if deck.geom_type == "LineString":
            inside = Point(deck.coords[1 if start.equals(ends[0]) else -2])
        else:
            inside = deck.representative_point()
        dx, dy = start.x - inside.x, start.y - inside.y
    else:
        dx, dy = end.x - start.x, end.y - start.y
    length = math.hypot(dx, dy)
    if length < 0.01:
        return None
    return [wgs84(start.x, start.y), wgs84(end.x + 1.25 * dx / length, end.y + 1.25 * dy / length)]


def _wet_spans(axis, water):
    spans = []
    for line in parts(axis.intersection(water), "LineString"):
        a, b = sorted(axis.project(Point(line.coords[i]), normalized=True) for i in (0, -1))
        if (b - a) * axis.length >= 0.5:
            spans.append([round(a, 7), round(b, 7)])
    return sorted(spans)


def _section(axis, outline):
    """Distances from the carriageway axis to the left and right fascia, in metres."""
    middle = axis.interpolate(0.5, normalized=True)
    a, b = [axis.interpolate(t, normalized=True) for t in (0.48, 0.52)]
    norm = a.distance(b)
    if not norm:
        return None
    nx, ny = (b.y - a.y) / norm, (a.x - b.x) / norm
    across = LineString([(middle.x + d * nx, middle.y + d * ny) for d in (-100, 100)])
    for cut in parts(across.intersection(outline), "LineString"):
        if cut.distance(middle) < 0.01:
            return [round(middle.distance(Point(cut.coords[i])), 3) for i in (0, -1)]


def _mouths(ends, target, member, axis, left, right, wgs84, side=None):
    """A shared edge lets approaching strips finish exactly on the deck even at a bend."""
    for i, j in ((0, 1), (-1, -2)):
        a, b = axis.coords[i], axis.coords[j]
        dx, dy = b[0] - a[0], b[1] - a[1]
        norm = math.hypot(dx, dy) * (1 if i == 0 else -1)
        if not norm:
            continue
        edge = [wgs84(a[0] + dy * d / norm, a[1] - dx * d / norm) for d in (left, right)]
        point = min(
            (member["geometry"]["coordinates"][k] for k in (0, -1)), key=lambda xy: math.dist(xy, wgs84(*a))
        )
        join = dict(target=target, edge=edge)
        if side:
            join["rise_m"] = 0.12
        ends["path" if side else "road", tuple(point)] = join


def attach_water_structures(features, layer, bbox):
    from .geography_osm import ROADS

    metres, wgs84 = projection(bbox)

    def geometry(feature):
        return transform(shape(feature["geometry"]), metres, interleaved=False)

    open_water = [f for f in layer["features"] if not f["properties"].get("underground")]
    if not open_water:
        return
    waters = []
    for feature in open_water:
        g = geometry(feature)
        if g.geom_type == "LineString":
            g = g.buffer(feature["properties"]["width_m"] / 2, cap_style="flat")
        waters.append(g)
    index = STRtree(waters)

    def wet_area(matches):
        if len(matches) == 1:
            return waters[matches[0]]
        return union_all([waters[k] for k in matches])

    def set_level(props, matches, point):
        # A channel can run through a fitted water plane. The plane takes precedence.
        for k in matches:
            level = _water_level(open_water[k]["properties"], waters[k], point, metres)
            # A fitted plane can hand back a numpy scalar, or nothing finite where its samples ran out.
            if level is not None and math.isfinite(level):
                props["water_level_m"] = float(level)
                return

    lines, outlines = [], []
    for f in features:
        p = f["properties"]
        if p["kind"] == "pier":
            deck = geometry(f)
            matches = sorted(index.query(deck, predicate="intersects"))
            if not matches:
                continue
            set_level(p, matches, deck.centroid)
            if join := _landing(deck, wet_area(matches), wgs84):
                p["shore_join"] = join
            continue
        if p["kind"] != "bridge" or any(
            p.get(key)
            for key in (
                "deck_axis",
                "deck_outline_id",
                "standalone_deck",
                "deck_profile",
                "tunnel",
                "roof_access",
            )
        ):
            continue
        if p.get("structure") == "deck-outline":
            outlines.append((f, geometry(f)))
        elif p.get("structure") == "centerline":
            lines.append((f, geometry(f)))

    # Only infer a common section for an unambiguous single road. Keep divided, multipart
    # and explicitly modelled crossings on their existing independent street profiles.
    ends = {}
    for road, axis in lines:
        rp = road["properties"]
        if rp.get("highway") not in ROADS or axis.is_ring:
            continue
        wet = sorted(index.query(axis, predicate="intersects"))
        if not wet or not (spans := _wet_spans(axis, wet_area(wet))):
            continue
        leader = road
        half = rp["width"] / 2
        middle = axis.interpolate(0.5, normalized=True)

        def same_layer(feature):
            other = feature["properties"].get("layer")
            return other is None or rp.get("layer") is None or other == rp["layer"]

        nearby = [(f, g) for f, g in outlines if same_layer(f) and g.covers(middle)]
        if nearby:
            outline, polygon = min(nearby, key=lambda pair: pair[1].area)
            members = [
                (f, g)
                for f, g in lines
                if same_layer(f) and polygon.covers(g.interpolate(0.5, normalized=True))
            ]
            if sum(f["properties"].get("highway") in ROADS for f, _ in members) != 1:
                continue
            sides = _section(axis, polygon)
            if not sides or not polygon.buffer(1).covers(axis):
                continue
            sides = [max(half, d) for d in sides]
            leader = outline
            leader["properties"].update(deck_axis=road["geometry"]["coordinates"], deck_sides_m=sides)
            # The outline owns the structure while the road owns its wearing surface.
            if "wood" in (rp.get("bridge_material"), leader["properties"].get("bridge_material")):
                rp["bridge_material"] = leader["properties"]["bridge_material"] = "wood"
            rp["deck_outline_id"] = leader["id"]
            used = set()
            for f, path in members:
                if f is road or f["properties"].get("highway") not in {
                    "footway",
                    "path",
                    "pedestrian",
                    "cycleway",
                }:
                    continue
                # A cross path or a short spur is not a sidewalk spanning both banks.
                projections = sorted(axis.project(Point(path.coords[i]), normalized=True) for i in (0, -1))
                if projections[0] > 0.1 or projections[1] < 0.9:
                    continue
                mid = path.interpolate(0.5, normalized=True)
                s = axis.project(mid)
                a, b = axis.interpolate(max(0, s - 1)), axis.interpolate(s + 1)
                left = (b.x - a.x) * (mid.y - a.y) > (b.y - a.y) * (mid.x - a.x)
                side = "left" if left else "right"
                outer = sides[0 if left else 1]
                if side in used or outer - half < 0.5:
                    continue
                used.add(side)
                f["properties"].update(deck_outline_id=leader["id"], deck_side=side)
                lo, hi = (-outer, -half) if left else (half, outer)
                _mouths(ends, leader["id"], f, axis, lo, hi, wgs84, side)
        props = leader["properties"]
        props["water_spans"] = spans
        set_level(props, wet, middle)
        _mouths(ends, leader["id"], road, axis, -half, half, wgs84)

    for f in features:
        p = f["properties"]
        if p["kind"] not in {"road", "path"} or f["geometry"]["type"] != "LineString" or p.get("tunnel"):
            continue
        for prefix, xy in zip(
            ("start", "end"), (f["geometry"]["coordinates"][0], f["geometry"]["coordinates"][-1])
        ):
            if join := ends.get((p["kind"], tuple(xy))):
                p.setdefault(prefix + "_deck_join", join)
