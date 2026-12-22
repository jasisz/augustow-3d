# SPDX-License-Identifier: GPL-3.0-or-later
"""Parts that shine by themselves at night: neon signs, lamps, and the light they throw on what stands near them.

An architecture part may carry `light` (docs/SCENES.md, "Lit parts"): the colour it sends out after dusk, for the whole part or
for each vertex of a mesh. The viewer adds that colour to the shaded surface, so nothing here is a light source to it. The glow
of a sign on its wall is worked out once, when the model is built: `cast` measures at every vertex what the strokes of the sign
send there, and the wall sends that out itself."""

import re
from math import cos, pi, sin

import numpy as np

from .model_overlaps import mesh_of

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


class Lamp:
    """A floodlight: where it stands, its colour, the light it gives a facing white surface a metre away and, when it is aimed,
    the point in the middle of its beam and the angle from there at which half of the light is left."""

    def __init__(self, at, color, strength, aim=None, spread_deg=40):
        if not 1 <= spread_deg <= 80:
            raise ValueError("The spread of a floodlight lies between 1 and 80 degrees")
        self.at, self.light, self.way = np.array(at, float), linear(color) * float(strength), None
        if aim is not None:
            way = np.array(aim, float) - self.at
            self.way, self.power = way / np.linalg.norm(way), np.log(0.5) / np.log(cos(spread_deg * pi / 180))

    def on(self, points, normal=None):
        """The share of its strength that reaches flat surfaces at `points`, whichever side they turn to it; without a normal, what
        a round thing there gets on average."""
        way = self.at - points
        far = np.maximum(np.linalg.norm(way, axis=1), 1e-6)
        share = (0.5 if normal is None else np.abs(way @ normal) / far) / (far * far + SOFT_M * SOFT_M)
        if self.way is not None:
            share = share * np.maximum(-(way @ self.way) / far, 0) ** self.power
        return share


def _seen(points, lamp, walls):
    """Which of `points` a lamp sees past the triangles `walls` (their first corners and two edges)."""
    corner, along, across = walls
    way = lamp - points
    result = np.ones(len(points), bool)
    for k, (start, ray) in enumerate(zip(points, way)):
        h = np.cross(ray, across)
        size = np.einsum("ij,ij->i", along, h)
        with np.errstate(divide="ignore", invalid="ignore"):
            u = np.einsum("ij,ij->i", start - corner, h) / size
            q = np.cross(start - corner, along)
            v, t = q @ ray / size, np.einsum("ij,ij->i", across, q) / size
            result[k] = not ((np.abs(size) > 1e-9) & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 0) & (t < 1)).any()
    return result


def _flats(vertices, faces):
    """The flat pieces of a mesh, each with corners of its own: (vertices, faces, normal)."""
    a, b, c = (vertices[faces[:, k]] for k in range(3))
    normals = np.cross(b - a, c - a)
    sizes = np.linalg.norm(normals, axis=1)
    normals /= np.maximum(sizes, 1e-12)[:, None]
    root = list(range(len(faces)))

    def find(k):
        while root[k] != k:
            k = root[k]
        return k

    edges = {}
    for t, face in enumerate(faces.tolist()):
        for x, y in zip(face, face[1:] + face[:1]):
            other = edges.setdefault((min(x, y), max(x, y)), t)
            if other != t and abs(normals[t] @ normals[other]) > 0.9999:
                root[find(t)] = find(other)
    groups = {}
    for t in range(len(faces)):
        groups.setdefault(find(t), []).append(t)
    for rows in groups.values():
        used, places = np.unique(faces[rows], return_inverse=True)
        yield vertices[used], places.reshape(-1, 3), normals[max(rows, key=lambda t: sizes[t])]


def _one_wall(flats):
    """The number of the wall each flat piece (color, vertices, normal) belongs to: pieces of one colour that touch in one plane."""
    root, planes = list(range(len(flats))), {}

    def find(k):
        while root[k] != k:
            k = root[k]
        return k

    boxes = [(vertices.min(axis=0) - 0.02, vertices.max(axis=0) + 0.02) for _, vertices, _ in flats]
    for k, (color, vertices, normal) in enumerate(flats):
        normal = normal * (1 if normal[np.argmax(np.abs(normal) > 0.01)] > 0 else -1)
        near = planes.setdefault((color, *np.round(normal, 2).tolist()), [])
        for other, level in near:
            if abs(vertices[0] @ normal - level) < 0.02 and (boxes[k][0] <= boxes[other][1]).all() and (boxes[other][0] <= boxes[k][1]).all():
                root[find(k)] = find(other)
        near.append((k, vertices[0] @ normal))
    return [find(k) for k in range(len(flats))]


def flood(parts, lamps, cell=1.5, clear_m=0.35):
    """The parts of a model with the light that floodlights throw on them.

    Every flat piece takes the light of the lamps it can see: the share of its corners and its middle from which the straight way
    to the lamp, begun `clear_m` off the surface, is free of the model's own walls (their
    triangles of half a square metre or more). Pieces that make one wall
    share it. A shadow so darkens a whole wall and has no edge on it. Boxes and drums become meshes, which are cut down to `cell`
    metres where the light bends; balls and beams get one even light. A part that no lamp reaches stays as it was."""
    solids = [mesh_of(part) for part in parts]
    corners = np.concatenate([vertices[faces] for vertices, faces in filter(None, solids)])
    corners = corners[np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1) > 1]
    walls = corners[:, 0], corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
    open_to = [solid is not None and not {"light", "illumination"} & set(part) for part, solid in zip(parts, solids)]
    pieces = [list(_flats(*solid)) if use else [] for use, solid in zip(open_to, solids)]
    flats = [(part["color"], vertices, normal) for part, some in zip(parts, pieces) for vertices, _, normal in some]
    seen = []
    for color, vertices, normal in flats:
        middle, strongest = vertices.mean(axis=0), linear(color).max()
        looks = np.vstack([middle, middle + (vertices - middle) * 0.8])
        size = 0.5 * np.linalg.norm(np.ptp(vertices, axis=0)) ** 2
        seen.append([None if lamp.on(looks, normal).max() * lamp.light.max() * strongest < 0.002 else size * _seen(
            looks + (normal if (lamp.at - middle) @ normal > 0 else -normal) * clear_m, lamp.at, walls).mean() for lamp in lamps] + [size])
    shares, wall_of = {}, _one_wall(flats)
    for wall, row in zip(wall_of, seen):
        shares.setdefault(wall, []).append(row)
    for wall, rows in shares.items():
        shares[wall] = [sum(row[k] for row in rows if row[k] is not None) / max(sum(row[-1] for row in rows if row[k] is not None), 1e-9)
                        for k in range(len(lamps))]
    wall_of = iter(wall_of)
    result = []
    for part, solid, some in zip(parts, solids, pieces):
        tint = linear(part["color"])
        if "light" in part or "illumination" in part or part["kind"] == "instances":
            result.append(part)
            continue
        if solid is None:
            middle = np.array([part["center"] if "center" in part else (np.array(part["start"]) + part["end"]) / 2], float)
            total = sum(lamp.on(middle)[0] * lamp.light for lamp in lamps
                        if _seen(middle + clear_m * _unit(lamp.at - middle[0]), lamp.at, walls)[0]) * tint
            peak = float(np.max(total))
            if peak >= 0.002:
                strength = round(min(peak, MAX_STRENGTH), 3)
                part = dict(part, light=dict(color=_hexes(np.atleast_2d(total / strength))[0], strength=strength))
            result.append(part)
            continue
        places, triangles, lights = [], [], []
        for vertices, faces, normal in some:
            reach = [(lamp, share) for lamp, share in zip(lamps, shares[next(wall_of)]) if share]
            if reach:
                def level(points, _normals, reach=reach, normal=normal):
                    return sum(share * lamp.on(points, normal) * (lamp.light * tint).max() for lamp, share in reach)
                vertices, faces, _ = _split(vertices, faces, np.repeat(normal[None], len(faces), axis=0), level, cell)
            light = np.zeros((len(vertices), 3))
            for lamp, share in reach:
                light += share * lamp.on(vertices, normal)[:, None] * lamp.light * tint
            triangles.append(faces + sum(map(len, places)))
            places.append(vertices)
            lights.append(light)
        total = np.concatenate(lights)
        peak = float(total.max())
        if peak < 0.002:
            result.append(part)
            continue
        strength = round(min(peak, MAX_STRENGTH), 3)
        kept = {key: part[key] for key in ("pattern", "street_finish") if key in part}
        result.append(dict(kind="mesh", color=part["color"], vertices=np.round(np.concatenate(places), 4).tolist(),
                           faces=np.concatenate(triangles).tolist(), light=dict(color=_hexes(total / strength), strength=strength), **kept))
    return result


def _unit(way):
    return way / max(np.linalg.norm(way), 1e-9)
