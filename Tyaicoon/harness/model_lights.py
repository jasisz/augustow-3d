# SPDX-License-Identifier: GPL-3.0-or-later
"""Parts that shine by themselves at night: neon signs, lamps, and the light they throw on what stands near them.

An architecture part may carry `light` (docs/SCENES.md, "Lit parts"): the colour it sends out after dusk, for the whole part or
for each vertex of a mesh. The viewer adds that colour to the shaded surface, so nothing here is a light source to it. The glow
of a sign on its wall is worked out once, when the model is built: `cast` measures at every vertex what the strokes of the sign
send there, and the wall sends that out itself."""

import re
from math import cos, pi, sin

import numpy as np

MAX_STRENGTH = 20
SOFT_M = 0.2          # nearer than this to a tube the light no longer grows
_BEND = 0.015          # how far the light may be from a straight run between two corners
_STEP_M = 0.1          # strokes are measured in pieces of this length
_HEX = re.compile(r"#[0-9a-fA-F]{6}")


def _is_number(value, low, high):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and low <= value <= high


def check_light(light, vertices=None):
    """ValueError unless `light` is a valid field of a part; `vertices`: the number of a mesh part's vertices, else None."""
    if not isinstance(light, dict) or set(light) - {"color", "strength", "falters"}:
        raise ValueError(f"A light takes color, strength and falters, got {light!r}")

    def each(value, test):
        if isinstance(value, list):
            return vertices is not None and len(value) == vertices and all(map(test, value))
        return test(value)

    if not each(light.get("color"), lambda c: isinstance(c, str) and bool(_HEX.fullmatch(c))):
        raise ValueError("A light needs a six-digit colour, or a list with one for each vertex of a mesh")
    if not _is_number(light.get("strength", 1), 0, MAX_STRENGTH):
        raise ValueError(f"A light's strength lies between 0 and {MAX_STRENGTH}")
    falters = light.get("falters")
    if falters is None:
        return light
    if not isinstance(falters, dict) or set(falters) - {"share", "every_s", "dark_s"}:
        raise ValueError(f"A faltering light takes share, every_s and dark_s, got {falters!r}")
    if not each(falters.get("share", 1), lambda s: _is_number(s, 0, 1)):
        raise ValueError("The share of a light that falters lies between 0 and 1, for the part or for each vertex of a mesh")
    for key in ("every_s", "dark_s"):
        span = falters.get(key, [1, 1])
        if not (isinstance(span, list) and len(span) == 2 and all(_is_number(s, 1, 86400) for s in span) and span[0] <= span[1]):
            raise ValueError(f"{key} of a faltering light is a list of the shortest and the longest time in seconds")
    return light


def linear(color):
    """A hex colour as linear light, the way the viewer reads it."""
    srgb = np.array([int(color[k:k + 2], 16) for k in (1, 3, 5)]) / 255
    return np.where(srgb <= 0.04045, srgb / 12.92, ((srgb + 0.055) / 1.055) ** 2.4)


def _hexes(light):
    srgb = np.where(light <= 0.0031308, light * 12.92, 1.055 * np.maximum(light, 1e-9) ** (1 / 2.4) - 0.055)
    return ["#%02x%02x%02x" % tuple(row) for row in np.round(np.clip(srgb, 0, 1) * 255).astype(int).tolist()]


def curve(points, step=0.08):
    """A smooth line through `points`, as many-sided as `step` metres ask for. A point given twice in a row is a sharp corner."""
    runs, run = [], [points[0]]
    for before, point in zip(points, points[1:]):
        if tuple(before) == tuple(point):
            runs.append(run)
            run = [point]
        else:
            run.append(point)
    runs.append(run)
    result = [tuple(map(float, points[0]))]
    for run in runs:
        p = np.array(run, float)
        if len(p) < 2:
            continue
        p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
        for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):  # centripetal Catmull-Rom: no loops at uneven spacing
            t = np.cumsum([0, *(np.linalg.norm(v - u) ** 0.5 for u, v in ((a, b), (b, c), (c, d)))])
            bend = np.linalg.norm((c - b) / (t[2] - t[1]) - (b - a) / (t[1] - t[0])) + np.linalg.norm((d - c) / (t[3] - t[2]) - (c - b) / (t[2] - t[1]))
            pieces = max(1, int(np.ceil(np.linalg.norm(c - b) / step))) if bend > 0.02 else 1
            for k in range(1, pieces + 1):
                s = t[1] + (t[2] - t[1]) * k / pieces
                ab, bc, cd = ((t[i + 1] - s) / (t[i + 1] - t[i]) * u + (s - t[i]) / (t[i + 1] - t[i]) * v for i, (u, v) in enumerate(((a, b), (b, c), (c, d))))
                abc = (t[2] - s) / (t[2] - t[0]) * ab + (s - t[0]) / (t[2] - t[0]) * bc
                bcd = (t[3] - s) / (t[3] - t[1]) * bc + (s - t[1]) / (t[3] - t[1]) * cd
                result.append(tuple(((t[2] - s) / (t[2] - t[1]) * abc + (s - t[1]) / (t[2] - t[1]) * bcd).tolist()))
    return result


def tube(points, radius, sides=6):
    """(vertices, faces) of a round tube along a line in space, closed at both ends."""
    p = np.array(points, float)
    along = np.gradient(p, axis=0)
    along /= np.linalg.norm(along, axis=1)[:, None]
    # Carry one cross-direction along the line, so that the tube does not twist.
    first = np.cross(along[0], np.eye(3)[np.argmin(np.abs(along[0]))])
    u = first / np.linalg.norm(first)
    vertices = []
    for here, way in zip(p, along):
        u = u - (u @ way) * way
        u /= np.linalg.norm(u)
        v = np.cross(way, u)
        vertices += [here + radius * (cos(2 * pi * k / sides) * u + sin(2 * pi * k / sides) * v) for k in range(sides)]
    faces = []
    for i in range(len(p) - 1):
        for k in range(sides):
            a, b = i * sides + k, i * sides + (k + 1) % sides
            faces += [(a, b, b + sides), (a, b + sides, a + sides)]
    last = (len(p) - 1) * sides
    for k in range(1, sides - 1):
        faces += [(0, k + 1, k), (last, last + k, last + k + 1)]
    return [tuple(v) for v in np.array(vertices).tolist()], faces


def _pieces(line):
    """Middles and lengths of short pieces of a line in space, or of a point (a lamp)."""
    p = np.array(line, float)
    if len(p) == 1:
        return p, np.ones(1)
    middles, lengths = [], []
    for a, b in zip(p, p[1:]):
        size = np.linalg.norm(b - a)
        n = max(1, int(np.ceil(size / _STEP_M)))
        middles += [a + (b - a) * (k + 0.5) / n for k in range(n)]
        lengths += [size / n] * n
    return np.array(middles), np.array(lengths)


class Glow:
    """What a sign or a row of lamps sends out: lines in space (a line of one point is a lamp), their colour, and the light one
    metre of them, or one lamp, gives a facing white surface a metre away."""

    def __init__(self, color, strength, falters=None):
        self.light, self.falters, self.steady, self.weak = linear(color) * float(strength), falters, [], []

    def add(self, line, falters=False):
        (self.weak if falters else self.steady).append(line)

    def at(self, points, normals):
        """The light on surfaces at `points`: (all of it, the part that falters)."""
        total = []
        for lines in (self.steady, self.weak):
            here = np.zeros(len(points))
            for line in lines:
                middles, lengths = _pieces(line)
                way = middles[None] - points[:, None]
                far = np.maximum(np.linalg.norm(way, axis=2), 1e-6)
                facing = np.maximum(np.einsum("ijk,ik->ij", way, normals) / far, 0)
                here += (facing / (far * far + SOFT_M * SOFT_M)) @ lengths
            total.append(here)
        return total[0] + total[1], total[1]


def _outward(vertices, faces, solid):
    """Unit normals of the triangles, turned out of the solid they belong to, and whether they are only a flat sheet."""
    a, b, c = (vertices[faces[:, k]] for k in range(3))
    normals = np.cross(b - a, c - a)
    normals /= np.maximum(np.linalg.norm(normals, axis=1), 1e-12)[:, None]
    height = np.einsum("ij,ij->i", normals, (a + b + c) / 3 - (solid.min(axis=0) + solid.max(axis=0)) / 2)
    flat = bool((np.abs(height) < 0.002).all())
    if not flat:
        normals[height < 0] *= -1
    return normals, flat


def _split(vertices, faces, normals, level, cell):
    """Halve the longest edges of triangles, down to about `cell`, wherever `level(points, normals)` does not run straight between
    their ends. An edge is halved for both its triangles, so no gap opens."""
    for _ in range(40):
        corners = vertices[faces]
        sizes = np.linalg.norm(corners - np.roll(corners, -1, axis=1), axis=2)
        k = np.argmax(np.round(sizes, 6), axis=1)
        rows = np.arange(len(faces))
        a, b, long = faces[rows, k], faces[rows, (k + 1) % 3], sizes[rows, k]
        ask = np.flatnonzero(long > cell)
        if not len(ask):
            break
        p, q, n = vertices[a[ask]], vertices[b[ask]], normals[ask]
        bent = np.abs(level((p + q) / 2, n) - (level(p, n) + level(q, n)) / 2) > _BEND
        ask = ask[bent | (long[ask] > 4 * cell)]
        if not len(ask):
            break
        # A triangle that loses a shorter edge to its neighbour halves its longest as well: so none ever grows thin.
        longest = list(zip(np.minimum(a, b).tolist(), np.maximum(a, b).tolist()))
        marked, grown = {longest[t] for t in ask.tolist()}, True
        edges = [[tuple(sorted(e)) for e in ((x, y), (y, z), (z, x))] for x, y, z in faces.tolist()]
        while grown:
            grown = False
            for own, long_one in zip(edges, longest):
                if long_one not in marked and any(e in marked for e in own):
                    marked.add(long_one)
                    grown = True
        middle, places = {}, vertices.tolist()
        for key in sorted(marked):
            middle[key] = len(places)
            places.append(((vertices[key[0]] + vertices[key[1]]) / 2).tolist())
        result, turned = [], []
        for t, (face, normal) in enumerate(zip(faces.tolist(), normals.tolist())):
            if longest[t] not in middle:
                pieces = [face]
            else:       # from the middle of the longest edge to the corner across, then to the middles of the others
                u, v, w = (face[(int(k[t]) + n) % 3] for n in range(3))
                m, pieces = middle[longest[t]], []
                for x, y, z in ((w, u, m), (v, w, m)):
                    n = middle.get((min(x, y), max(x, y)))
                    pieces += [[x, y, z]] if n is None else [[x, n, z], [n, y, z]]
            result += pieces
            turned += [normal] * len(pieces)
        vertices, faces, normals = np.array(places), np.array(result), np.array(turned)
    return vertices, faces, normals


def cast(vertices, faces, color, glows, cell=0.5, solid=None):
    """A surface with the light that `glows` throw on it: (vertices, faces, light), cut into triangles down to `cell` metres where the
    light fades across it; light is None where none arrives. The faces of a convex solid are lit from outside, whichever way
    their corners run, and a flat sheet from both sides. `solid`: all points of the solid, when these faces are not all of it."""
    solid = np.array(vertices if solid is None else solid, float)
    vertices, faces = np.array(vertices, float), np.array(faces, int)
    ways, flat = _outward(vertices, faces, solid)
    tint = linear(color)

    def level(points, normals):
        both = (normals, -normals) if flat else (normals,)
        return sum(glow.at(points, way)[0] * (glow.light * tint).max() for glow in glows for way in both)

    vertices, faces, ways = _split(vertices, faces, ways, level, cell)
    normals = np.zeros_like(vertices)
    for k in range(3):
        np.add.at(normals, faces[:, k], ways)
    normals /= np.maximum(np.linalg.norm(normals, axis=1), 1e-12)[:, None]
    total, weak = np.zeros((len(vertices), 3)), np.zeros(len(vertices))
    timing = None
    for glow in glows:
        light, falters = glow.at(vertices, normals)
        if flat:
            light, falters = (x + y for x, y in zip((light, falters), glow.at(vertices, -normals)))
        total += light[:, None] * glow.light
        weak += falters * glow.light.max()
        timing = timing or glow.falters
    total *= tint
    vertices, faces = [tuple(v) for v in vertices.tolist()], [tuple(f) for f in faces]
    peak = total.max()
    if peak < 0.002:
        return vertices, faces, None
    strength = round(min(float(peak), MAX_STRENGTH), 3)
    light = dict(color=_hexes(total / strength), strength=strength)
    share = np.round(weak * tint.max() / np.maximum(total.max(axis=1), 1e-9), 2).clip(0, 1)
    if share.max() > 0:
        light["falters"] = dict(share=share.tolist(), **(timing or {}))
    return vertices, faces, light
