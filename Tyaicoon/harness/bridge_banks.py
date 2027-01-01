# SPDX-License-Identifier: GPL-3.0-or-later
"""Give back the ground that carries a road up to a bridge over water.

A terrain survey measures the bank under a bridge, not its deck, so where the real opening is longer than the mapped
bridge the ground falls away under the last metres of road. The deck then starts too low and the crest behind it comes
through the carriageway. An area opts in with `"bridge_banks": true`: between the mapped end of the bridge and the
crest, the samples under the road are raised to a gentle climb to the crest. Over a narrow channel the survey can do the opposite and measure the road, so that the ground fills
the opening and the water climbs over it: there the bed is cut through under the deck, from one side to the other.
Everything else stays as measured."""

import math

import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from .terrain_crossings import Lattice

REACH_M = 18.0  # the crest is looked for this far behind the end of the bridge
CLIMB = 0.03  # the road may still climb this much towards it
DIP_M = 0.6  # shallower dips are left alone: the road, a third of a metre above the ground, hides them
SIDE_M = 3.6  # beside the carriageway: every sample of a cell that the road touches
JOIN_M = 0.6
OPENING_M, HUMP_M = 20.0, 0.6  # the bed is looked for this far along the channel; lower humps stay
GAP_M = 8.0  # the mapped water may stop on either side of the bridge


def fill(terrain, features):
    """(terrain, report) with the raised samples; `features` is not changed."""
    lat = Lattice(terrain)
    flat = lambda ring: [lat.xy(*p[:2]) for p in ring]  # noqa: E731
    roads, bridges, water, channels = [], [], [], []
    for f in features:
        p, g = f["properties"], f["geometry"]
        if p["kind"] == "water" and g["type"] == "Polygon":
            water.append(Polygon(flat(g["coordinates"][0]), [flat(r) for r in g["coordinates"][1:]]).buffer(0))
        elif p["kind"] == "water" and g["type"] == "LineString" and not p.get("tunnel"):
            channels.append((f, LineString(flat(g["coordinates"]))))
            water.append(channels[-1][1].buffer((p.get("width_m") or 3) / 2))
        elif g["type"] == "LineString" and not p.get("tunnel") and p.get("highway"):
            if p["kind"] == "bridge" or p.get("bridge"):
                bridges.append((f, LineString(flat(g["coordinates"]))))
            elif p["kind"] == "road":
                roads.append((f, LineString(flat(g["coordinates"]))))
    wet = unary_union(water)
    if wet.is_empty:
        return terrain, dict(status="Derived", approaches=[], openings=[])
    out, rows = lat.E.copy(), []
    for bridge, deck in bridges:
        if bridge["properties"].get("highway") in {"footway", "path", "cycleway", "steps"} or deck.distance(wet) > GAP_M:
            continue
        for end in (deck.coords[0], deck.coords[-1]):
            for road, line in roads:
                if math.dist(line.coords[-1], end) < JOIN_M:
                    line = line.reverse()
                if math.dist(line.coords[0], end) >= JOIN_M:
                    continue
                reach = min(REACH_M, line.length)
                ground = [float(lat.at(*line.interpolate(s).coords[0])) for s in range(int(reach) + 1)]
                # The lowest the road may run at each metre: a gentle climb to whatever ground lies behind.
                level = [max(g - CLIMB * k for k, g in enumerate(ground[s:])) for s in range(len(ground))]
                low = [s for s in range(len(ground)) if level[s] - ground[s] > DIP_M]
                if not low:
                    continue
                last = next((s for s in range(low[-1], len(ground)) if level[s] - ground[s] < 0.05), len(ground) - 1)
                part = LineString([line.interpolate(s).coords[0] for s in range(max(1, last) + 1)])
                half, raised = (road["properties"].get("width") or 6) / 2 + SIDE_M, 0
                x0, z0, x1, z1 = part.buffer(half).bounds
                for j in range(max(0, int(z0 / lat.dz)), min(out.shape[0], int(z1 / lat.dz) + 2)):
                    for i in range(max(0, int(x0 / lat.dx)), min(out.shape[1], int(x1 / lat.dx) + 2)):
                        q = Point(i * lat.dx, j * lat.dz)
                        if part.distance(q) > half or wet.distance(q) < 0.5 or _ahead(q, part):
                            continue
                        height = level[min(last, round(part.project(q)))] - 0.03
                        if out[j, i] < height:
                            out[j, i] = height
                            raised += 1
                dip = round(max(a - b for a, b in zip(level, ground)), 2)
                rows.append(dict(bridge=bridge["id"], road=road["id"], dip_m=dip, length_m=last, nodes=raised))
    cuts = []
    for bridge, deck in bridges:
        approaches = [
            line for _, line in roads if any(line.distance(Point(end)) < JOIN_M for end in (deck.coords[0], deck.coords[-1]))
        ]
        for channel, line in channels:
            crossing = line.intersection(deck)
            if crossing.geom_type != "Point":
                continue
            middle, width = line.project(crossing), channel["properties"].get("width_m") or 3
            steps = range(-int(min(OPENING_M, middle)), int(min(OPENING_M, line.length - middle)) + 1)
            ground = {d: float(lat.at(*line.interpolate(middle + d).coords[0])) for d in steps}
            a, b = (min((g, abs(d), d) for d, g in ground.items() if side * d >= 0) for side in (-1, 1))
            if ground[0] - max(a[0], b[0]) < HUMP_M or a[2] == b[2]:
                continue
            part, lowered = LineString([line.interpolate(middle + d).coords[0] for d in range(a[2], b[2] + 1)]), 0
            reach = width / 2 + 2.5
            x0, z0, x1, z1 = part.buffer(reach).bounds
            for j in range(max(0, int(z0 / lat.dz)), min(out.shape[0], int(z1 / lat.dz) + 2)):
                for i in range(max(0, int(x0 / lat.dx)), min(out.shape[1], int(x1 / lat.dx) + 2)):
                    q = Point(i * lat.dx, j * lat.dz)
                    if part.distance(q) > reach or any(road.distance(q) < SIDE_M for road in approaches):
                        continue
                    height = a[0] + (b[0] - a[0]) * part.project(q) / part.length
                    if out[j, i] > height:
                        out[j, i] = height
                        lowered += 1
            cuts.append(dict(bridge=bridge["id"], channel=channel["id"], hump_m=round(ground[0] - max(a[0], b[0]), 2), nodes=lowered))
    return dict(terrain, elevations=np.round(out, 2).ravel().tolist()), dict(status="Derived", approaches=rows, openings=cuts)


def _ahead(q, part):
    """More than a metre past the end of the bridge, under its deck."""
    (ax, az), (bx, bz) = part.coords[0], part.coords[1]
    return (q.x - ax) * (bx - ax) + (q.y - az) * (bz - az) < -1.0 * math.dist((ax, az), (bx, bz))
