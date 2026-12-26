# SPDX-License-Identifier: GPL-3.0-or-later
"""Settle faces of a model that lie in one plane, or a few millimetres apart, and would flicker.

A depth buffer cannot tell apart two faces that are closer to each other than its step, so where they overlap the picture jumps
between their colours as the camera moves. Recipes and hand-laid blocks produce such pairs all the time: a course of brick
ends level with the window frame beside it, a plinth passes over the foot of a door frame, two boxes share a top. No offset
suits them all, and moving faces would open gaps. Instead `settle` cuts the hidden one away where the other covers it, so
nothing is left to fight and nothing in view moves:

- of two faces up to REACH_M apart the one in front stays, as seen from the side that is open to a camera;
- of two faces in the same plane the smaller stays, for it is the detail laid on the larger; of two alike the later;
- a cut stops a few millimetres short of the edge of the covering face, so that no chink shows at a slant;
- faces of one colour and finish, faces shut inside the model and pairs seen from both sides are left alone.

A face loses area only to a face that is still there, so a spot can never lose its last cover. Boxes that lose something
become meshes; round primitives and surfaces whose light fades cover others but are not cut themselves.
"""

from collections import defaultdict
from math import cos, pi, radians, sin

import numpy as np
import shapely
from shapely import constrained_delaunay_triangles, get_parts
from shapely.geometry import MultiPolygon, Polygon
from shapely.geometry.polygon import orient

REACH_M = 0.0105      # faces farther apart than this are told apart at any ordinary distance (a recipe's centimetre is included)
LEVEL_M = 0.0003      # nearer than this they lie in the same plane: coordinates are rounded to a tenth of a millimetre
# How far a cut face still runs under the one that covers it, by the distance between them: twice that distance, so that no
# chink opens beside a trim that stands off its wall for a camera looking down along it.
MARGINS = ((0.001, 0.002), (0.005, 0.01), (REACH_M, 0.021))
THIN_M = 0.004        # overlaps narrower than this are below a pixel wherever they could be noticed
RIM_M2 = 0.05         # overlaps in one plane from this size are cut even when no spot looked at is in view
SLIT = 0.25           # a side with fewer clear lines of sight than this share of the other's is taken for shut
PARALLEL = cos(radians(1))
_CLEAR_M = 0.003


def _sights():
    """Directions to a camera: it stands above the ground, so nothing looks up from below the horizon."""
    result = []
    for tilt, count in ((25, 8), (55, 4), (5, 4), (90, 1)):
        for k in range(count):
            up, turn = radians(tilt), (k + tilt / 90) * 2 * pi / count
            result.append((cos(up) * cos(turn), sin(up), cos(up) * sin(turn)))
    return np.array(result)


_SIGHTS = _sights()


def _turned(points, yaw, center):
    c, s = cos(yaw), sin(yaw)
    x, y, z = points.T
    return np.stack([x * c + z * s + center[0], y + center[1], z * c - x * s + center[2]], axis=1)


def _box_mesh(part):
    half = np.array(part["size"]) / 2
    corners = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * half
    # corner k = 4 * (x > 0) + 2 * (y > 0) + (z > 0)
    quads = [(4, 6, 7, 5), (0, 1, 3, 2), (2, 3, 7, 6), (0, 4, 5, 1), (1, 5, 7, 3), (0, 2, 6, 4)]
    corners = _turned(corners, part.get("yaw", 0), part["center"])
    vertices = np.concatenate([corners[list(q)] for q in quads])
    faces = np.array([(4 * k + a, 4 * k + b, 4 * k + c) for k in range(6) for a, b, c in ((0, 1, 2), (0, 2, 3))])
    return vertices, faces


def _drum_mesh(part):
    """The two ends of an upright cylinder and its flat sides, enough to see what they cover."""
    n, half = part["sides"], part["height"] / 2
    ring = [(sin(2 * pi * k / n), cos(2 * pi * k / n)) for k in range(n)]
    points = np.array([(part[key] * x, y, part[key] * z) for key, y in (("bottom", -half), ("top", half)) for x, z in ring])
    faces = []
    for k in range(n):
        m = (k + 1) % n
        faces += [(k, m, n + m), (k, n + m, n + k)]
    faces += [(0, k + 1, k) for k in range(1, n - 1)] + [(n, n + k, n + k + 1) for k in range(1, n - 1)]
    return _turned(points, part.get("yaw", 0), part["center"]), np.array(faces)


def mesh_of(part):
    """(vertices, faces) of a mesh, box or drum, or None for another part."""
    if part["kind"] == "mesh":
        return np.array(part["vertices"], float), np.array(part["faces"], int)
    if part["kind"] == "box":
        return _box_mesh(part)
    if part["kind"] == "cylinder" and part["sides"] >= 3:
        return _drum_mesh(part)
    return None


def _finish(part):
    # A lit face beside an unlit one of the same colour flickers at night.
    return (part.get("street_finish"), str(part["light"])) if "light" in part else part.get("street_finish"), part.get("pattern"), tuple(int(part["color"][k:k + 2], 16) for k in (1, 3, 5))


def _alike(a, b):
    return a[:2] == b[:2] and all(abs(p - q) <= 8 for p, q in zip(a[2], b[2]))


class _Facet:
    """One flat face of a part: its triangles, and its outline in its own plane."""

    __slots__ = ("part", "triangles", "origin", "u", "v", "n", "shape", "area", "cut", "order")

    def flat(self, points):
        rel = points - self.origin
        return np.stack([rel @ self.u, rel @ self.v], axis=-1)

    def solid(self, flat):
        return self.origin + flat[:, :1] * self.u + flat[:, 1:] * self.v


def _facets(meshes):
    """Join the triangles of each part that lie in one plane and touch."""
    facets = []
    for index, (vertices, faces) in meshes.items():
        a, b, c = (vertices[faces[:, k]] for k in range(3))
        normal = np.cross(b - a, c - a)
        size = np.linalg.norm(normal, axis=1)
        solid = size > 2e-6
        normal[solid] /= size[solid, None]
        level = np.einsum("ij,ij->i", normal, a)
        parent = list(range(len(faces)))

        def find(i, parent=parent):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        first = {}
        corner_keys = np.round(vertices * 1e4).astype(np.int64).tolist()
        plane_keys = np.concatenate([np.round(normal * 500), np.round(level[:, None] * 2000)], axis=1).astype(np.int64).tolist()
        for t, face in enumerate(faces.tolist()):
            if solid[t]:
                plane = tuple(plane_keys[t])
                for corner in face:
                    parent[find(t)] = find(first.setdefault((plane, *corner_keys[corner]), t))
        groups = defaultdict(list)
        for t in np.flatnonzero(solid).tolist():
            groups[find(t)].append(t)
        for members in groups.values():
            big = max(members, key=lambda t: size[t])
            facet = _Facet()
            facet.part, facet.triangles, facet.origin, facet.n = index, members, a[big], normal[big]
            facet.u = b[big] - a[big]
            facet.u = facet.u / np.linalg.norm(facet.u)
            facet.v = np.cross(facet.n, facet.u)
            facet.shape, facet.cut, facet.order = None, False, len(facets)
            facet.area = float(size[members].sum()) / 2
            facets.append(facet)
    return facets


def _outline(facet, meshes):
    if facet.shape is None:
        vertices, faces = meshes[facet.part]
        flat = facet.flat(vertices[faces[facet.triangles]])
        triangles = shapely.polygons(flat)
        facet.shape = triangles[0] if len(triangles) == 1 else shapely.union_all(triangles, grid_size=1e-5)
    return facet.shape


def _areal(geometry):
    return [g for g in get_parts(geometry) if g.geom_type == "Polygon" and g.area > 0]


def _narrow(polygon, width):
    return 4 * polygon.area < width * polygon.length


class _Sight:
    """Which spots a camera can see: every triangle cast along each of the directions to look from."""

    def __init__(self, meshes):
        self.triangles = np.concatenate([vertices[faces] for vertices, faces in meshes.values()])
        self.views = {}

    def view(self, k):
        if k not in self.views:
            s = _SIGHTS[k]
            u = np.cross(s, (0, 1, 0) if s[1] < 0.9 else (1, 0, 0))
            u /= np.linalg.norm(u)
            v = np.cross(s, u)
            plan = np.stack([self.triangles @ u, self.triangles @ v], axis=-1)
            a, b, c = plan[:, 0], plan[:, 1], plan[:, 2]
            twice = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0])
            keep = np.flatnonzero(np.abs(twice) > 1e-9)
            self.views[k] = s, u, v, plan, twice, self.triangles @ s, keep, shapely.STRtree(shapely.polygons(plan[keep]))
        return self.views[k]

    def open(self, spots, normals, once):
        """For each spot, lifted off its face along its normal, in how many of the directions before that face it is in view
        (for those marked `once`, whether it is in any)."""
        clear = np.zeros(len(spots), int)
        for k in range(len(_SIGHTS)):
            waiting = np.flatnonzero((normals @ _SIGHTS[k] > 0.2) & ~(once & (clear > 0)))
            if not len(waiting):
                continue
            s, u, v, plan, twice, far, keep, tree = self.view(k)
            x, y, depth = spots[waiting] @ u, spots[waiting] @ v, spots[waiting] @ s
            who, hit = tree.query(shapely.points(x, y), predicate="intersects")
            hit = keep[hit]
            a, b, c = plan[hit, 0], plan[hit, 1], plan[hit, 2]
            px, py = x[who], y[who]
            wb = ((px - a[:, 0]) * (c[:, 1] - a[:, 1]) - (py - a[:, 1]) * (c[:, 0] - a[:, 0])) / twice[hit]
            wc = ((b[:, 0] - a[:, 0]) * (py - a[:, 1]) - (b[:, 1] - a[:, 1]) * (px - a[:, 0])) / twice[hit]
            level = far[hit, 0] + wb * (far[hit, 1] - far[hit, 0]) + wc * (far[hit, 2] - far[hit, 0])
            blocked = np.zeros(len(waiting), bool)
            blocked[who[level > depth[who]]] = True
            clear[waiting[~blocked]] += 1
        return clear


def _near_pairs(facets, meshes, finishes):
    """Pairs of facets of different looks, nearly parallel, whose planes run close together where they meet."""
    low, high = np.empty((len(facets), 3)), np.empty((len(facets), 3))
    for i, facet in enumerate(facets):
        vertices, faces = meshes[facet.part]
        points = vertices[faces[facet.triangles]].reshape(-1, 3)
        low[i], high[i] = points.min(axis=0) - REACH_M, points.max(axis=0) + REACH_M
    normals = np.array([f.n for f in facets])
    origins = np.array([f.origin for f in facets])
    tree = shapely.STRtree(shapely.box(low[:, 0], low[:, 2], high[:, 0], high[:, 2]))
    pairs = []
    for start in range(0, len(facets), 512):       # a few at a time: walls stand over one another in plan
        rows = np.arange(start, min(start + 512, len(facets)))
        who, other = tree.query(shapely.box(low[rows, 0], low[rows, 2], high[rows, 0], high[rows, 2]))
        who = rows[who]
        keep = (other > who) & (low[who, 1] <= high[other, 1]) & (low[other, 1] <= high[who, 1])
        who, other = who[keep], other[keep]
        keep = np.abs(np.einsum("ij,ij->i", normals[who], normals[other])) > PARALLEL
        who, other = who[keep], other[keep]
        # At a degree a face of a few metres can still cross the other: let the exact overlap decide unless plainly apart.
        apart = np.abs(np.einsum("ij,ij->i", normals[who], origins[other] - origins[who]))
        reach = np.linalg.norm(high[who] - low[who], axis=1) + np.linalg.norm(high[other] - low[other], axis=1)
        lean = np.sqrt(np.maximum(0, 1 - np.einsum("ij,ij->i", normals[who], normals[other]) ** 2))
        keep = apart < REACH_M + reach * lean + 1e-6
        pairs += [(i, j) for i, j in zip(who[keep].tolist(), other[keep].tolist())
                  if not _alike(finishes[facets[i].part], finishes[facets[j].part])]
    return pairs


def _half_plane(shape, a, b, c):
    """The part of a small shape where a * u + b * v + c >= 0."""
    if shape.is_empty:
        return shape
    if a * a + b * b < 1e-18:
        return shape if c >= 0 else Polygon()
    x, y = shape.centroid.coords[0]
    size = (a * a + b * b) ** 0.5
    a, b, c = a / size, b / size, c / size
    reach = shape.length + 1
    off = a * x + b * y + c
    if abs(off) > reach:
        return shape if off > 0 else Polygon()
    x, y = x - a * off, y - b * off            # the nearest point of the line
    corners = (-reach, 0), (reach, 0), (reach, 3 * reach), (-reach, 3 * reach)
    return shape.intersection(Polygon([(x + b * along + a * deep, y - a * along + b * deep) for along, deep in corners]))


def _overlaps(first, second, meshes):
    """Where two facets run together, in the plane of the first: [(shape, height of the second above the first)]."""
    vertices, faces = meshes[second.part]
    own = _outline(first, meshes)
    other = _outline(second, meshes)
    # The second's outline in the first's plane, and its height as a function of the place there.
    rings = [shapely.get_coordinates(ring) for g in _areal(other) for ring in (g.exterior, *g.interiors)]
    polygons, k = [], 0
    for g in _areal(other):
        count = 1 + len(g.interiors)
        plan = [first.flat(second.solid(r)) for r in rings[k:k + count]]
        polygons.append(Polygon(plan[0], plan[1:]))
        k += count
    if not polygons:
        return []
    shared = own.intersection(MultiPolygon(polygons) if len(polygons) > 1 else polygons[0])
    if shared.is_empty or shared.area < 1e-5:
        return []
    facing = first.n @ second.n
    a, b = -(first.u @ second.n) / facing, -(first.v @ second.n) / facing
    c = ((second.origin - first.origin) @ second.n) / facing
    result = []
    for piece in _areal(shared):
        if _narrow(piece, THIN_M):
            continue
        points = shapely.get_coordinates(piece)
        height = a * points[:, 0] + b * points[:, 1] + c
        if height.min() > REACH_M or height.max() < -REACH_M:
            continue
        if np.abs(height).max() < LEVEL_M:
            result.append((piece, 0.0))
            continue
        for sign in (1, -1):
            if (sign * height).max() <= 0:
                continue
            # Two planes that pass through each other at a slight angle are cut in steps of their distance: near the line where
            # they meet almost nothing needs to run on under the other, or both would stay there side by side and flicker.
            low = 0.0
            for high, _ in MARGINS:
                band = _half_plane(_half_plane(piece, sign * a, sign * b, sign * c - low), -sign * a, -sign * b, high - sign * c)
                result += [(g, sign * min(high, float(np.abs(a * p[:, 0] + b * p[:, 1] + c).max())))
                           for g in _areal(band) if not _narrow(g, THIN_M) for p in [shapely.get_coordinates(g)]]
                low = high
    return result


def _hold(facet):
    """What decides between faces of one plane: the smaller first, in steps, then the later."""
    return -round(np.log(facet.area) / np.log(1.5)), facet.order


def _spots(piece):
    """Places within a shape to look at: one well inside, some near its corners and, on a large one, some between."""
    inner = np.array(piece.representative_point().coords[0])
    ring = shapely.get_coordinates(piece.exterior)[:-1]
    near = 0.15 * inner + 0.85 * ring[::max(1, len(ring) // (6 if piece.area > 0.02 else 3))]
    if piece.area > 0.3:
        x0, y0, x1, y1 = piece.bounds
        nx, ny = (min(6, max(2, round(size / 0.7))) for size in (x1 - x0, y1 - y0))
        near = np.concatenate([near, [(x0 + (x1 - x0) * (i + 0.5) / nx, y0 + (y1 - y0) * (j + 0.5) / ny) for i in range(nx) for j in range(ny)]])
    return np.concatenate([[inner], near[shapely.intersects_xy(piece, near[:, 0], near[:, 1])]])


def _rim(piece):
    """More places on a shape that seemed to be out of sight: along its edge and in a close grid. A frame drawn as one plate
    lies wide behind its pane and shows only a narrow rim beside it, which a few spots miss."""
    x0, y0, x1, y1 = piece.bounds
    step = max(0.09, ((x1 - x0) * (y1 - y0) / 400) ** 0.5)
    near = [(x, y) for x in np.arange(x0 + step / 2, x1, step) for y in np.arange(y0 + step / 2, y1, step)]
    for edge in _areal(piece.buffer(-0.015, join_style="mitre")):
        for ring in (edge.exterior, *edge.interiors):
            near += [ring.interpolate(k, normalized=True).coords[0] for k in np.linspace(0, 1, min(80, int(ring.length / 0.12) + 4), endpoint=False)]
    near = np.array(near).reshape(-1, 2)
    return near[shapely.intersects_xy(piece, near[:, 0], near[:, 1])]


def _without(shape, cover, margin):
    """`shape` less what `cover` hides, run a little way back under it."""
    left = shape.difference(cover)
    left = [g for g in _areal(left) if not _narrow(g, 0.0005)]
    if not left:
        return Polygon()
    with np.errstate(divide="ignore", invalid="ignore"):     # a mitre at a hairpin corner divides by zero before it is limited
        rest = shapely.remove_repeated_points(shapely.union_all(left), 1e-6).buffer(margin, join_style="mitre", mitre_limit=2)
    rest = rest.intersection(shape)
    return shapely.union_all([g for g in _areal(rest) if not _narrow(g, 0.0005)])


def _rebuild(part, mesh, cut):
    """The part with its cut facets drawn anew and the rest as they were."""
    vertices, faces = mesh
    gone = {t for facet in cut for t in facet.triangles}
    samples = part.get("samples")
    new_vertices, new_faces, new_samples, moved = [], [], [], {}
    for t, face in enumerate(faces.tolist()):
        if t in gone:
            continue
        for corner in face:
            if corner not in moved:
                moved[corner] = len(new_vertices)
                new_vertices.append(vertices[corner].tolist())
                if samples:
                    new_samples.append(samples[corner])
        new_faces.append([moved[corner] for corner in face])
    for facet in cut:
        for polygon in _areal(facet.shape):
            place = {}
            for triangle in get_parts(constrained_delaunay_triangles(polygon)):
                ring = list(orient(triangle, 1).exterior.coords)[:3]
                corners = []
                for point in ring:
                    key = round(point[0], 5), round(point[1], 5)
                    if key not in place:
                        place[key] = len(new_vertices)
                        new_vertices.append(facet.solid(np.array([point]))[0].tolist())
                        if samples:
                            new_samples.append(samples[faces[facet.triangles[0]][0]])
                    corners.append(place[key])
                if len(set(corners)) == 3:
                    new_faces.append(corners)
    if not new_faces:
        return None
    kept = {k: v for k, v in part.items() if k in ("color", "pattern", "illumination", "street_finish", "light")}
    result = dict(kind="mesh", **kept, vertices=[[round(c, 4) + 0.0 for c in v] for v in new_vertices], faces=new_faces)
    if samples:
        result["samples"] = new_samples
    elif "illumination" in part and part["kind"] == "box":   # a box has one light for all of it
        result["samples"] = [list(part["center"])] * len(new_vertices)
    return result


def _hide(pairs, facets, meshes, sight, round_parts):
    """Cut one facet of every pair where the other covers it; returns the facets that lost something."""
    found = []
    for i, j in pairs:
        found += [(i, j, piece, height) for piece, height in _overlaps(facets[i], facets[j], meshes)]
    if not found:
        return set()
    seen = defaultdict(int)

    def look(wanted, places):
        """Look at overlaps from both sides of their planes, from just above the upper face."""
        spots, normals, owner = [], [], []
        for index in wanted:
            i, _, piece, height = found[index]
            facet = facets[i]
            solid = facet.solid(places(piece))
            for side in (1, -1):
                spots.append(solid + side * facet.n * (max(0, side * height) + _CLEAR_M))
                normals.append(np.repeat((side * facet.n)[None], len(solid), axis=0))
                owner += [(index, side)] * len(solid)
        if not owner:
            return
        level = np.array([not found[index][3] for index, _ in owner])
        for key, count in zip(owner, sight.open(np.concatenate(spots), np.concatenate(normals), level).tolist()):
            seen[key] += count

    look(range(len(found)), _spots)
    look([k for k, (i, j, piece, height) in enumerate(found) if piece.area >= RIM_M2 and not (seen[k, 1] or seen[k, -1])
          and (height or facets[i].n @ facets[j].n < 0)], _rim)
    covers = defaultdict(set)                      # hidden facet -> {(covering facet, the side it covers, 0 in one plane)}
    for index, (i, j, piece, height) in enumerate(found):
        above, below = seen[index, 1], seen[index, -1]
        if not height:
            # A door may leave no more than a rim of a wide overlap in view, which the spots miss: cut that as well, but not
            # two solids that only touch, back to back.
            if not (above or below) and (piece.area < RIM_M2 or facets[i].n @ facets[j].n < 0):
                continue
            upper, side = max((i, j), key=lambda k: _hold(facets[k])), 0
        elif below < SLIT * above:  # behind trim that stands off its wall there is a slit of daylight: it does not count
            upper, side = j if height > 0 else i, 1
        elif above < SLIT * below:
            upper, side = i if height > 0 else j, -1
        else:
            continue
        hidden = i + j - upper
        covers[hidden].add((upper, side if facets[i].n @ facets[hidden].n > 0 else -side))
    # The largest first; each is measured against what is left of the others, so no spot can lose its last cover.
    lost = set()
    for hidden in sorted(covers, key=lambda k: _hold(facets[k])):
        facet = facets[hidden]
        if facet.part in round_parts:
            continue
        shapes = defaultdict(list)
        for upper, side in sorted(covers[hidden]):
            for shape, height in _overlaps(facet, facets[upper], meshes):
                if side * height > 0 or not (side or height):
                    shapes[next(margin for gap, margin in MARGINS if abs(height) <= gap + 1e-9)].append(shape)
        hiding = []                                # with the wider run-back go the parts that need less, or the seams between them would stay
        for margin, more in sorted(shapes.items()):
            hiding += more
            left = _without(facet.shape, shapely.union_all(hiding, grid_size=1e-5), margin)
            if left.area < facet.shape.area - 1e-5:
                facet.shape, facet.cut = left, True
                lost.add(hidden)
    return lost


def _solids(parts):
    return {k: mesh for k, part in enumerate(parts) if (mesh := mesh_of(part)) is not None}


def _light_fades(part):
    """Whether the light of a part is given for each vertex: a cut would lose it."""
    light = part.get("light") or {}
    return isinstance(light.get("color"), list) or isinstance((light.get("falters") or {}).get("share"), list)


def _round_parts(parts):
    return {k for k, part in enumerate(parts) if part["kind"] == "cylinder" or _light_fades(part)}


def _settle(parts, meshes, facets, pairs):
    """Hide what the pairs hide of each other and return the parts drawn anew."""
    sight = _Sight(meshes)
    for _ in range(3):      # a frame cut away under its pane shows only then what its rim lies on
        lost = _hide(pairs, facets, meshes, sight, _round_parts(parts))
        pairs = [pair for pair in pairs if lost.intersection(pair)]
        if not pairs:
            break
    cut = defaultdict(list)
    for facet in facets:
        if facet.cut:
            cut[facet.part].append(facet)
    return [_rebuild(part, meshes[k], cut[k]) if k in cut else part for k, part in enumerate(parts)] if cut else parts


def _looks(parts, meshes):
    return [_finish(part) if k in meshes else None for k, part in enumerate(parts)]


def settle(parts):
    """The parts of a model without faces that would flicker against each other."""
    meshes = _solids(parts)
    if not meshes:
        return parts
    facets = _facets(meshes)
    pairs = _near_pairs(facets, meshes, _looks(parts, meshes))
    settled = _settle(parts, meshes, facets, pairs) if pairs else parts
    return parts if settled is parts else [part for part in settled if part]


class _Placed:
    """The triangles of a model where it stands, to tell quickly whether a neighbour can touch any."""

    def __init__(self, parts, place):
        self.meshes = _solids(parts)
        corners = [vertices[faces] + place for vertices, faces in self.meshes.values()]
        self.triangles = np.concatenate(corners) if corners else np.empty((0, 3, 3))
        self.low, self.high = self.triangles.min(axis=1), self.triangles.max(axis=1)
        normal = np.cross(self.triangles[:, 1] - self.triangles[:, 0], self.triangles[:, 2] - self.triangles[:, 0])
        size = np.linalg.norm(normal, axis=1)
        self.normal = normal / np.maximum(size, 1e-12)[:, None]
        self.level = np.einsum("ij,ij->i", self.normal, self.triangles[:, 0])
        self.solid = size > 2e-6
        self.look = np.concatenate([np.full(len(faces), k) for k, (_, faces) in self.meshes.items()]) if corners else np.empty(0, int)
        self.finishes = _looks(parts, self.meshes)

    def within(self, low, high):
        return np.flatnonzero(self.solid & (self.low <= high).all(axis=1) & (self.high >= low).all(axis=1))


def _may_touch(first, second):
    low = np.maximum(first.low.min(axis=0), second.low.min(axis=0)) - REACH_M
    high = np.minimum(first.high.max(axis=0), second.high.max(axis=0)) + REACH_M
    if (low > high).any():
        return False
    mine, theirs = first.within(low, high), second.within(low, high)
    for rows in (mine[k:k + 256] for k in range(0, len(mine), 256)):
        turn = first.normal[rows] @ second.normal[theirs].T
        near = (np.abs(turn) > PARALLEL) & (np.abs(first.level[rows, None] - np.sign(turn) * second.level[theirs]) < 0.1)
        i, j = np.nonzero(near)
        i, j = rows[i], theirs[j]
        meet = ((first.low[i] - REACH_M <= second.high[j]) & (second.low[j] - REACH_M <= first.high[i])).all(axis=1)
        for a, b in {(int(a), int(b)) for a, b in zip(first.look[i[meet]], second.look[j[meet]])}:
            if not _alike(first.finishes[a], second.finishes[b]):
                return True
    return False


def _settle_pair(first, second, placed, places):
    """New parts of two models that may touch, or None if neither changes. `placed` and `places` are theirs."""
    # The second is drawn where it stands beside the first, and goes back to its own place afterwards.
    count, shift = len(first), np.array(places[1], float) - np.array(places[0], float)
    parts = first + second
    meshes = dict(placed[0].meshes)
    meshes.update({count + k: (vertices + shift, faces) for k, (vertices, faces) in placed[1].meshes.items()})
    facets = _facets(meshes)
    pairs = [(i, j) for i, j in _near_pairs(facets, meshes, placed[0].finishes + placed[1].finishes)
             if (facets[i].part < count) != (facets[j].part < count)]
    result = _settle(parts, meshes, facets, pairs) if pairs else parts
    if result is parts:
        return None
    for k in range(count, len(parts)):
        if result[k] is not parts[k] and result[k]:
            result[k]["vertices"] = [[round(c - s, 4) + 0.0 for c, s in zip(v, shift.tolist())] for v in result[k]["vertices"]]
            if "samples" in result[k] and parts[k]["kind"] == "box":
                result[k]["samples"] = [list(parts[k]["center"])] * len(result[k]["vertices"])
    return [[part for part in new if part] for new in (result[:count], result[count:])]


def settle_neighbours(models, places, remember=None):
    """The same between models that stand wall to wall, such as houses of a row drawn a little into each other. `models` are
    lists of parts, changed in place; `places` say where each stands, in metres (x east, y up, z south). The result for a
    pair depends on the two models as the pairs before left them and on their places: `remember(a, b, compute)` may return
    an earlier one."""
    placed = [_Placed(parts, np.array(place, float)) for parts, place in zip(models, places)]
    here = [k for k, model in enumerate(placed) if len(model.triangles)]
    if len(here) < 2:
        return 0
    plans = shapely.box(*np.array([[*(placed[k].low.min(axis=0)[[0, 2]] - REACH_M), *placed[k].high.max(axis=0)[[0, 2]]] for k in here]).T)
    touching = sorted((here[a], here[b]) for a, b in shapely.STRtree(plans).query(plans).T.tolist() if a < b)
    settled = 0
    for a, b in touching:
        if not _may_touch(placed[a], placed[b]):
            continue
        def compute():
            return _settle_pair(models[a], models[b], (placed[a], placed[b]), (places[a], places[b]))

        if (result := remember(a, b, compute) if remember else compute()) is None:
            continue
        settled += 1
        for model, new in zip((a, b), result):
            models[model][:] = new
            placed[model] = _Placed(new, np.array(places[model], float))
    return settled
