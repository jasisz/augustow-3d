# SPDX-License-Identifier: GPL-3.0-or-later
"""Timber fences, garden walls, yard gates, paved walks, garden beds and telegraph poles that belong to a modelled place.

A catalog entry of any recipe may carry them beside its own parameters; they follow the ground, not the building:

    "fences": [{"line": [[lon, lat], ...], "kind": "pickets" | "boards" | "gate" | "poles" | "beds" | "wall" | "openwork" | "paving",
                "height_m"?: 1.2, "width_m"?: 8, "color"?: "#8a8172", "seed"?: 7,
                "cap"?: "#9a978e", "pattern"?: "brick", "folds_m"?: 0.75}]       # walls

Pickets stand apart on two rails, boards close up into a blind fence of uneven lengths, a gate is two boarded leaves
between taller posts, poles stand at the points of the line and carry a cross arm. Beds are low ridges of soil
side by side along the line, `width_m` across in all, each planted in its own green or left bare in `color`.
A wall is masonry `width_m` thick under a coping in `cap`, with a SURFACE `pattern` if given; with `folds_m` every other
length of it stands forward by half a brick. Openwork is such a wall laid with gaps between the bricks. Paving is a level strip
`width_m` wide along the line, a hand above the ground, for walks the map lacks; `height_m` is how far it stands up,
and a closed line makes a ring. Everything is drawn as flat faces
of shared surfaces, so a long street of fences stays light. `seed` varies the heights; the same seed gives the same fence.
"""

import random
from math import ceil, hypot

from .landmark_next import _Surfaces

KINDS = {"pickets": 1.2, "boards": 1.75, "gate": 2.0, "poles": 7.0, "beds": 0.22, "wall": 1.5, "openwork": 1.5, "paving": 0.05}
CROPS = ("#5f7a45", "#6f8a4c", "#4f6b3f", "#7d8f55", None, None)
PICKET_M, PITCH_M, BAY_M, SINK_M = 0.09, 0.2, 2.4, 0.25


def _plate(surface, a, b, low_a, low_b, high_a, high_b, colour, pattern=None, thick=0.0):
    """An upright plate between two ground points, seen from both sides; with a thickness its top shows as well."""
    long = hypot(b[0] - a[0], b[1] - a[1])
    nx, nz = (b[1] - a[1]) / long * thick / 2, -(b[0] - a[0]) / long * thick / 2
    front = [(a[0] + nx, low_a, a[1] + nz), (b[0] + nx, low_b, b[1] + nz), (b[0] + nx, high_b, b[1] + nz), (a[0] + nx, high_a, a[1] + nz)]
    back = [(b[0] - nx, low_b, b[1] - nz), (a[0] - nx, low_a, a[1] - nz), (a[0] - nx, high_a, a[1] - nz), (b[0] - nx, high_b, b[1] - nz)]
    surface.face(colour, front[::-1], pattern=pattern)
    surface.face(colour, back[::-1], pattern=pattern)
    if thick > 0.04:
        surface.face(colour, [front[3], front[2], back[3], back[2]][::-1])


def _post(surface, x, z, low, high, width, colour):
    h = width / 2
    ring = [(x - h, z - h), (x + h, z - h), (x + h, z + h), (x - h, z + h)]
    for (ax, az), (bx, bz) in zip(ring, ring[1:] + ring[:1]):
        surface.face(colour, [(ax, high, az), (bx, high, bz), (bx, low, bz), (ax, low, az)])
    surface.face(colour, [(x, high, z) for x, z in ring][::-1])


def _beds(surface, line, width, height, soil, pick, ground):
    """Ridges along each stretch of the line: sloping sides of soil, a planted or bare top."""
    for a, b in zip(line, line[1:]):
        long = hypot(b[0] - a[0], b[1] - a[1])
        if long < 1:
            continue
        ux, uz = (b[0] - a[0]) / long, (b[1] - a[1]) / long
        rows, steps = max(1, round(width / 1.5)), max(1, round(long / 6))
        for k in range(rows):
            side, crop = -width / 2 + width * (k + 0.5) / rows, pick.choice(CROPS)
            rise = height * (1 if crop is None else pick.uniform(1.0, 2.2))
            ends = [pick.uniform(0, 0.8) + (long - 1.6) * n / steps for n in range(steps + 1)]

            def at(s, out, lift):
                x, z = a[0] + ux * s - uz * (side + out), a[1] + uz * s + ux * (side + out)  # noqa: B023
                return x, ground(x, z) + lift, z

            for s, e in zip(ends, ends[1:]):
                low, top = 0.58, 0.4
                for p, q, (lp, lq), colour in ((-low, -top, (-0.05, rise), soil), (-top, top, (rise, rise), crop or soil), (top, low, (rise, -0.05), soil)):
                    surface.face(colour, [at(s, p, lp), at(s, q, lq), at(e, q, lq), at(e, p, lp)])


def _paving(surface, line, width, lift, colour, ground):
    """A strip of paving along a line, mitred at its bends, in lengths short enough to follow the ground."""
    points, step = [line[0]], max(1.5, 0.55 * width)          # shorter steps would fold the inner edge at a sharp bend
    for a, b in zip(line, line[1:]):
        n = max(1, round(hypot(b[0] - a[0], b[1] - a[1]) / step))
        points += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
    points = [p for k, p in enumerate(points) if not k or hypot(p[0] - points[k - 1][0], p[1] - points[k - 1][1]) > 1e-6]
    if len(points) < 2:
        return
    closed = hypot(points[0][0] - points[-1][0], points[0][1] - points[-1][1]) < 1e-6
    ways = []
    for a, b in zip(points, points[1:]):
        long = hypot(b[0] - a[0], b[1] - a[1])
        ways.append(((b[0] - a[0]) / long, (b[1] - a[1]) / long))
    edges, lanes = [], max(1, ceil(width / 1.6))
    for k, (x, z) in enumerate(points):
        before = ways[k - 1] if k or closed else ways[0]
        after = ways[k] if k < len(ways) else ways[0] if closed else ways[-1]
        ux, uz = before[0] + after[0], before[1] + after[1]
        size = hypot(ux, uz) or 1.0
        ux, uz = ux / size, uz / size
        half = width / 2 / max(0.5, ux * after[0] + uz * after[1])
        edges.append([(x - uz * half * way, z + ux * half * way) for way in (2 * n / lanes - 1 for n in range(lanes + 1))])
    at = lambda p, up: (p[0], ground(*p) + up, p[1])  # noqa: E731
    for left, right in zip(edges, edges[1:]):
        for a, b, c, d in zip(left, left[1:], right, right[1:]):
            surface.face(colour, [at(a, lift), at(b, lift), at(d, lift), at(c, lift)])
        a, b, c, d = left[0], left[-1], right[0], right[-1]
        surface.face(colour, [at(a, -SINK_M), at(a, lift), at(c, lift), at(c, -SINK_M)])
        surface.face(colour, [at(b, lift), at(b, -SINK_M), at(d, -SINK_M), at(d, lift)])


def _masonry(surface, line, fence, height, colour, ground):
    """A wall of brick or block under a coping, plain, folded or laid open."""
    thick, cap, folds = float(fence.get("width_m", 0.25)), fence.get("cap", "#9a978e"), float(fence.get("folds_m", 0))
    for a, b in zip(line, line[1:]):
        long = hypot(b[0] - a[0], b[1] - a[1])
        if long < 0.05:
            continue
        ux, uz = (b[0] - a[0]) / long, (b[1] - a[1]) / long
        n = max(1, round(long / (folds or BAY_M)))

        def at(s, out):
            return a[0] + ux * s - uz * out, a[1] + uz * s + ux * out  # noqa: B023

        for k in range(n):
            s, e = long * k / n, long * (k + 1) / n
            out = 0.06 * (-1) ** k if folds else 0.0
            p, q = at(s, out), at(e, out)
            low, high = ground(*p), ground(*q)
            _plate(surface, p, q, low - SINK_M, high - SINK_M, low + height - 0.012, high + height - 0.012, colour, fence.get("pattern"), thick)
            for (x, z), y in ((p, low), (q, high)) if folds or k in (0, n - 1) else ():
                w = thick / 2
                surface.face(colour, [(x + uz * w, y - SINK_M, z - ux * w), (x - uz * w, y - SINK_M, z + ux * w),
                                      (x - uz * w, y + height - 0.012, z + ux * w), (x + uz * w, y + height - 0.012, z - ux * w)])
            _plate(surface, at(s, 0), at(e, 0), low + height, high + height, low + height + 0.09, high + height + 0.09, cap, None, thick + 0.24)
            for w in (-1, 1):                                    # the underside of the coping where it stands out of the wall
                r = [at(s, w * thick / 2), at(e, w * thick / 2), at(e, w * (thick / 2 + 0.12)), at(s, w * (thick / 2 + 0.12))]
                surface.face(cap, [(x, y + height, z) for (x, z), y in zip(r, (low, high, high, low))])
            if fence["kind"] == "openwork":
                gaps, rows = max(1, int((e - s) / 0.3)), max(1, int((height - 0.3) / 0.16))
                for row in range(rows):
                    for j in range(gaps - row % 2):
                        c = s + (j + 0.5 + row % 2 / 2) * (e - s) / gaps
                        level = low + (high - low) * (c - s) / (e - s) + 0.2 + 0.16 * row
                        for w in (-1, 1):
                            (px, pz), (qx, qz) = at(c - 0.065, w * (thick / 2 + 0.012)), at(c + 0.065, w * (thick / 2 + 0.012))
                            surface.face("#4a4b45", [(px, level, pz), (qx, level, qz), (qx, level + 0.075, qz), (px, level + 0.075, pz)][::w])


def bays(points):
    """(start, end, length) of the bays between posts along a line; a short rest joins the last bay."""
    result = []
    for a, b in zip(points, points[1:]):
        long = hypot(b[0] - a[0], b[1] - a[1])
        if long < 0.3:
            continue
        n = max(1, round(long / BAY_M))
        at = [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
        result += [(p, q, long / n) for p, q in zip(at, at[1:])]
    return result


def draw(model, fences, points, ground):
    """Add `fences` to the model. `points` turns a line of lon/lat into local metres, `ground(x, z)` gives the height there."""
    surface = _Surfaces()
    for fence in fences:
        kind = fence.get("kind", "pickets")
        if kind not in KINDS:
            raise ValueError(f"Unknown fence kind {kind!r}. Choose from {sorted(KINDS)}")
        line = points(fence["line"])
        height, colour = float(fence.get("height_m", KINDS[kind])), fence.get("color", "#8a8172")
        pick = random.Random(fence.get("seed", 1))
        if kind == "beds":
            _beds(surface, line, float(fence.get("width_m", 8)), height, colour, pick, ground)
            continue
        if kind == "paving":
            _paving(surface, line, float(fence.get("width_m", 2)), height, colour, ground)
            continue
        if kind in ("wall", "openwork"):
            _masonry(surface, line, fence, height, colour, ground)
            continue
        if kind == "poles":
            for k, (x, z) in enumerate(line):
                (ax, az), (bx, bz) = line[max(0, k - 1)], line[min(len(line) - 1, k + 1)]
                long = hypot(bx - ax, bz - az) or 1
                ux, uz, y = (bz - az) / long or 0.0, -(bx - ax) / long or 0.0, ground(x, z)
                if (ax, az) == (bx, bz):
                    ux, uz = 1.0, 0.0
                _post(surface, x, z, y - SINK_M, y + height, 0.2, colour)
                for level in (height - 0.35, height - 0.8):
                    _plate(surface, (x - ux * 0.75, z - uz * 0.75), (x + ux * 0.75, z + uz * 0.75),
                           *[y + level] * 2, *[y + level + 0.12] * 2, colour, thick=0.1)
                    for s in (-0.62, -0.32, 0.32, 0.62):
                        _post(surface, x + ux * s, z + uz * s, y + level + 0.12, y + level + 0.27, 0.08, "#e4e0d4")
            continue
        for a, b, long in bays(line):
            ya, yb = ground(*a), ground(*b)
            at = lambda s: (a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s)  # noqa: B023, E731
            post = height + (0.25 if kind == "gate" else 0.0)
            for (x, z), y in ((a, ya), (b, yb)) if kind == "gate" else ((a, ya),):
                _post(surface, x, z, y - SINK_M, y + post, 0.2 if kind == "gate" else 0.12, colour)
            if kind == "pickets":
                for level in (0.3, height - 0.35):
                    _plate(surface, a, b, ya + level, yb + level, ya + level + 0.08, yb + level + 0.08, colour)
                n = max(2, round(long / PITCH_M))
                half = PICKET_M / 2 / long
                for k in range(n):
                    s, top = (k + 0.5) / n, height + pick.uniform(-0.06, 0.05)
                    y = ya + (yb - ya) * s
                    (px, pz), (qx, qz), (mx, mz) = at(s - half), at(s + half), at(s)
                    face = [(px, y + 0.06, pz), (qx, y + 0.06, qz), (qx, y + top - 0.08, qz), (mx, y + top, mz), (px, y + top - 0.08, pz)]
                    surface.face(colour, face)
                    surface.face(colour, face[::-1])
            else:
                parts = 2 if kind == "gate" else 3
                for k in range(parts):
                    s, e = k / parts, (k + 1) / parts - (0.012 if kind == "gate" else 0.0)
                    top = height + (0.0 if kind == "gate" else pick.uniform(-0.07, 0.07))
                    ys, ye = ya + (yb - ya) * s, ya + (yb - ya) * e
                    _plate(surface, at(s), at(e), ys - (0.0 if kind == "gate" else SINK_M), ye - (0.0 if kind == "gate" else SINK_M),
                           ys + top, ye + top, colour, "timber_upright", 0.06)
        if kind != "gate" and line:
            x, z = line[-1]
            _post(surface, x, z, ground(x, z) - SINK_M, ground(x, z) + height, 0.12, colour)
    surface.finish(model)
