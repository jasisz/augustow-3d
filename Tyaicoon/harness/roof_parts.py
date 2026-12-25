# SPDX-License-Identifier: GPL-3.0-or-later
"""Measured roofs of several simple parts (feature property `roof_parts`, docs/SCENES.md): checks, the file they come from and
the walls under them, for what the harness hangs on eaves and gables.

A row is [form, east, north, length, width, turn, eave, ridge, peak, other, run]. The roof is the highest part at every point,
cut to the footprint. game/src/roof-parts.js draws the same surface: keep the two alike."""

import json
import math
from collections import namedtuple

from shapely.geometry import Polygon

FORMS = ("flat", "shed", "gabled", "gambrel", "hipped", "half-hipped", "around")
MOST_PARTS = 8
LEAST_WALL = 1.5         # a measured wall lower than this above the plinth has no window or door
JUMP_M = 0.35            # roof edges this far apart in height end one stretch of wall and begin another
# What a kind of building says about its use and its walls (`building_kinds_file`).
KINDS = {"outbuilding": ("service", "service"), "dwelling": ("residential", None), "hall": ("industrial", "hall")}

Part = namedtuple("Part", "sides planes eave")           # lines and planes (gx, gy, c): gx x + gy y + c, y towards north
Run = namedtuple("Run", "a b low tops")                  # tops: (a, b, height at a, height at b)


def check(rows, where="roof_parts"):
    """The rows, or a ValueError that says what is wrong with them."""
    if not isinstance(rows, list) or not 0 < len(rows) <= MOST_PARTS:
        raise ValueError(f"{where}: give 1 to {MOST_PARTS} parts")
    for row in rows:
        numbers = row[1:] if isinstance(row, list) else ()
        if not 7 <= len(numbers) <= 10 or row[0] not in FORMS or not all(type(v) in (int, float) and math.isfinite(v) for v in numbers):
            raise ValueError(f"{where}: a part is [form, east, north, length, width, turn, eave, ridge, peak, other, run], got {row!r}")
        form, _, _, length, width, _, eave, ridge, peak, other, run = [*row, *(0, row[6], 0)[len(row) - 8:]]
        if length <= 0 or width <= 0 or eave <= 0 or ridge < eave or not 0 < other <= ridge or abs(peak) >= 1 or run < 0:
            raise ValueError(f"{where}: sizes and heights do not fit together in {row!r}")
        if form in ("hipped", "half-hipped", "around") and run <= 0:
            raise ValueError(f"{where}: a hip needs the length of its run in {row!r}")
        if form == "around" and len(rows) > 1:
            raise ValueError(f"{where}: a roof that falls to every wall is the only part")
    return rows


def apply(context, buildings):
    """Put measured roofs and estimated kinds of `building_roofs_file` and `building_kinds_file` on version 1 features.

    Buildings that the files name and the area does not have are skipped: a file may cover a whole town."""
    counts = {}
    if name := context.config.get("building_roofs_file"):
        document = json.loads(context.reference(name).read_text())
        sources = document["sources"]
        for feature in buildings:
            if not (record := document["buildings"].get(feature["id"])):
                continue
            source = sources[record.get("from", next(iter(sources)))]
            told = f"{source['method']}: mean error {record['error_m']:.2f} m, {record['near']:.0%} within 0.3 m"
            props = feature["properties"]
            props.update(height_m=record["height_m"], height_status="Derived", height_method=told, height_source=source["url"],
                         roof_shape=record["shape"], roof_source=source["url"], roof_status="Derived", roof_method=told)
            if "parts" in record:
                props["roof_parts"] = check(record["parts"], f"{name}: {feature['id']}")
            counts["measured_roofs"] = counts.get("measured_roofs", 0) + 1
    if name := context.config.get("building_kinds_file"):
        document = json.loads(context.reference(name).read_text())
        for feature in buildings:
            if not (kind := document["buildings"].get(feature["id"])):
                continue
            use, family = KINDS[kind]
            props = feature["properties"]
            props.update(use_estimate=dict(kind=kind, use=use, status="Estimated", method=document["method"]))
            if family:
                props["finish"] = dict(props.get("finish") or {}, family=family)
            counts["estimated_kinds"] = counts.get("estimated_kinds", 0) + 1
    return counts


def _part(row, origin):
    form, east, north, length, width, turn, eave, ridge, peak, other, run = [*row, *(0, row[6], 0)[len(row) - 8:]]
    t, x, y = math.radians(turn), origin[0] + east, origin[1] + north
    cos, sin, half, side, rise = math.cos(t), math.sin(t), length / 2, width / 2, ridge - eave

    def plane(k, m, n):
        gx, gy = k * cos - m * sin, k * sin + m * cos
        return gx, gy, n - gx * x - gy * y

    sides = [plane(1, 0, half), plane(-1, 0, half), plane(0, 1, side), plane(0, -1, side)]
    if form == "flat":
        planes = [plane(0, 0, eave)]
    elif form == "shed":
        planes = [plane(0, rise / width, eave + rise / 2)]
    elif form == "gambrel":
        planes = [p for s in (1, -1) for p in (plane(0, s * rise * 0.72 / (0.34 * side), eave + rise * 0.72 / 0.34),
                                               plane(0, s * rise * 0.28 / (0.66 * side), eave + rise))]
    else:
        left, right = rise / (side * (1 + peak)), (ridge - other) / (side * (1 - peak))
        planes = [plane(0, left, eave + left * side), plane(0, -right, other + right * side)]
        if form != "gabled":
            lift = 0 if form == "hipped" else 0.5
            slope = rise * (1 - lift) / run
            planes += [plane(s * slope, 0, eave + rise * lift + slope * half) for s in (1, -1)]
    return Part(sides, planes, min(eave, other))


def _at(plane, x, y):
    return plane[0] * x + plane[1] * y + plane[2]


class Roof:
    """The surface of the rows over a footprint, in metres east (x) and north (y)."""

    def __init__(self, rows, polygon):
        self.polygon, self.around = polygon, None
        west, south, east, north = polygon.bounds
        if rows[0][0] == "around":
            self.around = rows[0][6], rows[0][7], rows[0][10]
        else:
            self.parts = [_part(row, ((west + east) / 2, (south + north) / 2)) for row in rows]

    def plane(self, x, y):
        """The highest roof plane at a point; a strip that no part covers is flat, at the eave of the nearest part."""
        best, away = None, (math.inf, None)
        for part in self.parts:
            outside = -min(_at(s, x, y) for s in part.sides)
            if outside <= 1e-9:
                plane = min(part.planes, key=lambda p: _at(p, x, y))
                if best is None or _at(plane, x, y) > _at(best, x, y) + 1e-6:
                    best = plane
            elif outside < away[0] - 1e-9:
                away = outside, part
        return best or (0, 0, away[1].eave)

    def height(self, x, y):
        if self.around:
            from shapely.geometry import Point

            eave, ridge, run = self.around
            return eave + (ridge - eave) * min(1, self.polygon.exterior.distance(Point(x, y)) / run)
        return _at(self.plane(x, y), x, y)

    def runs(self, a, b):
        """The stretches of the wall from a to b, each under one roof edge without a jump."""
        length = math.dist(a, b)
        if length < 1e-6:
            return []
        if self.around:
            return [Run(a, b, self.around[0], [(a, b, self.around[0], self.around[0])])]
        ux, uy = (b[0] - a[0]) / length, (b[1] - a[1]) / length
        lines = [line for part in self.parts for line in (*part.sides, *part.planes)]
        planes = [plane for part in self.parts for plane in part.planes]
        cuts = {0.0, length}
        lines += [tuple(p - q for p, q in zip(one, two)) for i, one in enumerate(planes) for two in planes[:i]]
        for line in lines:
            slope = line[0] * ux + line[1] * uy
            if abs(slope) > 1e-9 and 1e-3 < (at := -_at(line, *a) / slope) < length - 1e-3:
                cuts.add(at)
        cuts, tops = sorted(cuts), []
        point = lambda t: a if t == 0 else b if t == length else (a[0] + ux * t, a[1] + uy * t)  # noqa: E731
        for s, e in zip(cuts, cuts[1:]):
            if e - s < 1e-3:
                continue
            p, q = point(s), point(e)
            # A hair inside the wall, for the roof ends on it.
            plane = self.plane(a[0] + ux * (s + e) / 2 - uy * 1e-4, a[1] + uy * (s + e) / 2 + ux * 1e-4)
            hp, hq = _at(plane, *p), _at(plane, *q)
            slope = (hq - hp) / (e - s)
            if tops and abs(tops[-1][3] - hp) < 1e-4 and abs(tops[-1][4] - slope) < 1e-4:
                tops[-1] = (tops[-1][0], q, tops[-1][2], hq, slope)
            else:
                tops.append((p, q, hp, hq, slope))
        out = []
        for p, q, hp, hq, _ in tops:
            if not out or abs(out[-1].tops[-1][3] - hp) > JUMP_M:
                out.append(Run(p, q, min(hp, hq), [(p, q, hp, hq)]))
            else:
                last = out[-1]
                out[-1] = Run(last.a, q, min(last.low, hp, hq), [*last.tops, (p, q, hp, hq)])
        return out


def measured(props, polygon):
    """The surface of measured roof parts where the game draws them (building-fabric.js), else None. `polygon` is in metres
    east and south, the surface in metres east and north."""
    fabric = props["fabric"]
    if not props.get("roof_parts") or fabric["family"] == "shopfront" or fabric.get("apartment_entrances") or props.get("roof_plan"):
        return None
    turned = lambda ring: [(x, -z) for x, z in ring.coords]  # noqa: E731
    return Roof(props["roof_parts"], Polygon(turned(polygon.exterior), [turned(r) for r in polygon.interiors]))
