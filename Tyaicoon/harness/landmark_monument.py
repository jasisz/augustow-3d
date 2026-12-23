# SPDX-License-Identifier: GPL-3.0-or-later
"""Small free-standing objects: a monument stacked from simple solids, and a field of graves.

Local metres: x east, z south, heights above local ground. A catalogue can override the recipe defaults.

    stacked_shapes  {"parts": [{"shape": "box"|"cylinder"|"sphere", "from_m", "to_m", "color",
                                "at_m"?: [east, north], "size_m"?: [width, depth],      # box, sphere
                                "radius_m"?, "top_radius_m"?: radius, "sides"?: 16, "turn_deg"?: 0, "pattern"?: "brick"}
                               | {"shape": "beam", "start": [east, north, up], "end": [...], "size_m": [width, height], "color"}
                               | {"shape": "plate", "outline": [[right, up], ...], "thick_m", "color", "at_m"?, "light"? (docs/SCENES.md, "Lit parts"), "from_m"?: 0,
                                  "turn_deg"?: 0, "lean_deg"?: 0}
                               | {"shape": "block", "size_m": [wide, deep], "top_m"?: [wide, deep], "from_m", "to_m", "color", "at_m"?, "turn_deg"?}
                               | {"shape": "repeat", "parts": [...], "placements": [[east, north, turn_deg?, scale?, tint?], ...]}]}   # scale: one number or [wide, deep, high]
                    (a beam is a squared timber or a rail between two points; its width lies level. A plate is an upright slab
                    of any outline without holes, such as a headstone or a cross; unturned its face looks south, the outline is
                    drawn as seen from there, and it leans back around its foot. A repeat draws its parts, laid out around their
                    own point, at many places on the ground: they are kept once, and distant parent tiles leave them out.
                    Optional in a repeat: "tints": [hex, ...], picked by a fifth number of a placement and multiplied with the
                    colours of the parts; "far": {"parts": [...], "beyond_m": 90}, a plainer model for groups of places farther
                    away; "cell_m": 240, the size of such a group; "reach_m": 320, how far it is drawn at all. A block is a box
                    without an underside, tapered if its top has a size of its own.)
    grave_field     {"style"?: "modern"|"old"|"jewish", "yaw_deg"?: along a walk or the longest edge,
                     "row_gap_m"?: 3.0, "spacing_m"?: 1.8, "margin_m"?: 2.0, "fill"?: 0.85,
                     "aisle_every"?: 6,  # every n-th row is left as a walk, 0 to disable
                     "slab_m"?: [1, 2.2, 0.21], "stone_m"?: [0.76, 0.14, 0.86], "colors"?: [hex, ...],
                     "crosses"?: 0.25, "cross_color"?: hex,
                     "scatter_m"?: 0.09, "turn_deg"?: 2.6,  # random offset and turn of each grave in its row
                     "clearing_m"?: 0, "clearings"?: 0}     # empty patches: this share of square cells of that size stays bare

The locations and grave forms are illustrative, not a record of individual burials.
"""

from math import atan2, cos, hypot, pi, sin
from random import Random

from shapely import constrained_delaunay_triangles, get_parts, prepare, union_all
from shapely.affinity import rotate
from shapely.geometry import Polygon, shape
from shapely.geometry.polygon import orient

from .landmark_generic import _require


def stacked_shapes(model, frame):
    where = f"stacked_shapes {frame['id']}"
    for part in _require(frame["params"], "parts", where):
        if part.get("shape") == "beam":
            _beam(model, part, where)
            continue
        if part.get("shape") == "plate":
            _plate(model, part, where)
            continue
        if part.get("shape") == "block":
            _block(model, part, where)
            continue
        if part.get("shape") == "repeat":
            _repeat(model, part, frame, where)
            continue
        low, high = float(part["from_m"]), float(part["to_m"])
        if high <= low:
            raise ValueError(f"{where}: a part needs to_m above from_m")
        east, north = part.get("at_m", (0, 0))
        centre, color = (east, (low + high) / 2, -north), _require(part, "color", where)
        shape, turn = part.get("shape", "box"), -float(part.get("turn_deg", 0)) * pi / 180
        if shape == "box":
            width, depth = _require(part, "size_m", where)
            model.box(centre, (width, high - low, depth), color, turn, pattern=part.get("pattern"))
        elif shape == "cylinder":
            radius = float(_require(part, "radius_m", where))
            model.cylinder(centre, float(part.get("top_radius_m", radius)), radius, high - low, color,
                           sides=int(part.get("sides", 16)), yaw=turn)
        elif shape == "sphere":
            width, depth = _require(part, "size_m", where)
            model.sphere(centre, (width, high - low, depth), color, sides=12)
        else:
            raise ValueError(f"{where}: unknown shape '{shape}'")


def _beam(model, part, where):
    (ax, an, ay), (bx, bn, by) = (map(float, _require(part, key, where)) for key in ("start", "end"))
    width, height = map(float, _require(part, "size_m", where))
    along = (bx - ax, by - ay, an - bn)
    level, length = hypot(along[0], along[2]), hypot(*along)
    if length < 1e-6:
        raise ValueError(f"{where}: a beam needs two different ends")
    side = (-along[2] / level, 0, along[0] / level) if level > 1e-6 else (1, 0, 0)
    up = [side[1] * along[2] - side[2] * along[1], side[2] * along[0] - side[0] * along[2], side[0] * along[1] - side[1] * along[0]]
    up = [value / length for value in up]
    corners = [[x + side[k] * a * width / 2 + up[k] * b * height / 2 for k, x in enumerate(end)]
               for end in ((ax, ay, -an), (bx, by, -bn)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    middle = [(p + q) / 2 for p, q in zip((ax, ay, -an), (bx, by, -bn))]
    vertices, faces = [], []
    for quad in ((0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
        points = [corners[k] for k in quad]
        u, v = ([points[j][k] - points[0][k] for k in range(3)] for j in (1, 2))
        normal = u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]
        centre = [sum(p[k] for p in points) / 4 - middle[k] for k in range(3)]
        if sum(a * b for a, b in zip(normal, centre)) < 0:
            points.reverse()
        first = len(vertices)
        vertices += points
        faces += [[first, first + 1, first + 2], [first, first + 2, first + 3]]
    model.mesh(vertices, faces, _require(part, "color", where))


def _plate(model, part, where):
    outline = Polygon(_require(part, "outline", where))
    if not outline.is_valid or outline.area < 1e-6:
        raise ValueError(f"{where}: a plate needs a simple outline")
    ring = [(float(x), float(y)) for x, y in orient(outline).exterior.coords[:-1]]
    half = float(_require(part, "thick_m", where)) / 2
    east, north = part.get("at_m", (0, 0))
    turn, lean = (-float(part.get(key, 0)) * pi / 180 for key in ("turn_deg", "lean_deg"))
    foot = float(part.get("from_m", 0))

    def at(x, y, z):                                          # lean around the foot, turn, then stand on the spot
        y, z = y * cos(lean) - z * sin(lean), y * sin(lean) + z * cos(lean)
        return [east + x * cos(turn) + z * sin(turn), foot + y, -north + z * cos(turn) - x * sin(turn)]

    n = len(ring)
    vertices = [at(x, y, z) for z in (half, -half) for x, y in ring]
    index, faces = {p: k for k, p in enumerate(ring)}, []
    for triangle in get_parts(constrained_delaunay_triangles(outline)):
        a, b, c = (index[tuple(p)] for p in orient(triangle).exterior.coords[:3])
        faces += [[a, b, c], [n + a, n + c, n + b]]
    for i in range(n):                                        # the edge, with its own flat normals
        j, k = (i + 1) % n, len(vertices)
        vertices.extend([vertices[i], vertices[n + i], vertices[n + j], vertices[j]])
        faces.extend([[k, k + 1, k + 2], [k, k + 2, k + 3]])
    model.mesh(vertices, faces, _require(part, "color", where), pattern=part.get("pattern"), light=part.get("light"))


def _block(model, part, where):
    low, high = float(part["from_m"]), float(part["to_m"])
    if high <= low:
        raise ValueError(f"{where}: a part needs to_m above from_m")
    size = _require(part, "size_m", where)
    (east, north), turn = part.get("at_m", (0, 0)), -float(part.get("turn_deg", 0)) * pi / 180
    rings = []
    for (wide, deep), y in ((size, low), (part.get("top_m", size), high)):
        corners = [(-wide / 2, deep / 2), (wide / 2, deep / 2), (wide / 2, -deep / 2), (-wide / 2, -deep / 2)]
        rings.append([[east + x * cos(turn) + z * sin(turn), y, -north + z * cos(turn) - x * sin(turn)] for x, z in corners])
    bottom, top = rings
    quads = [[bottom[k], bottom[(k + 1) % 4], top[(k + 1) % 4], top[k]] for k in range(4)] + [top]
    vertices = [point for quad in quads for point in quad]
    faces = [face for k in range(0, 20, 4) for face in ([k, k + 1, k + 2], [k, k + 2, k + 3])]
    model.mesh(vertices, faces, _require(part, "color", where), pattern=part.get("pattern"))


def _repeat(model, part, frame, where):
    far = part.get("far")

    def prototype(parts):
        if any(p.get("shape") == "repeat" for p in parts):
            raise ValueError(f"{where}: a repeat cannot hold another one")
        made = type(model)()
        stacked_shapes(made, dict(frame, params=dict(parts=parts)))
        return made.parts

    tints = part.get("tints")
    placements = []
    for east, north, *rest in _require(part, "placements", where):
        turn, scale, tint = (*rest, *(0, 1, 0)[len(rest):])
        if tint and not 0 <= tint < len(tints or ()):
            raise ValueError(f"{where}: a placement picks a tint that is not there")
        wide, deep, high = scale if isinstance(scale, (list, tuple)) else (scale, scale, scale)
        placements.append([round(east, 3), round(-north, 3), round(-turn * pi / 180, 4), wide, high, deep, 0, *([tint] if tints else [])])
    if placements:
        group = dict(kind="instances", parts=prototype(_require(part, "parts", where)), placements=placements)
        if tints:
            group["tints"] = list(tints)
        if far:
            group["far"] = dict(parts=prototype(_require(far, "parts", where)), beyond_m=float(_require(far, "beyond_m", where)))
        model.parts.append(group | {key: float(part[key]) for key in ("cell_m", "reach_m") if key in part})


def _tablet(model, centre, bottom, width, thickness, height, color, arch):
    """Extrude a stone with a rounded crown or clipped shoulders. Each edge has its own flat normal."""
    x, z = centre
    r = width / 2
    rise = min(height * 0.32, r) if arch else min(height * 0.12, r * 0.4)
    profile = [(-r, 0), (r, 0)]
    if arch:
        profile += [(r * cos(i * pi / 6), height - rise + rise * sin(i * pi / 6)) for i in range(7)]
    else:
        profile += [(r, height - rise), (r - rise, height), (rise - r, height), (-r, height - rise)]
    n = len(profile)
    vertices = [[x + dx, bottom + dy, z + dz] for dz in (thickness / 2, -thickness / 2) for dx, dy in profile]
    faces = [[0, i, i + 1] for i in range(1, n - 1)] + [[n, n + i + 1, n + i] for i in range(1, n - 1)]
    for i in range(n):
        j, k = (i + 1) % n, len(vertices)
        vertices.extend([vertices[i], vertices[n + i], vertices[n + j], vertices[j]])
        faces.extend([[k, k + 1, k + 2], [k, k + 2, k + 3]])
    model.mesh(vertices, faces, color)


_GRANITE = ("#53575a", "#bcbab2", "#797d80", "#3b3d40", "#988478", "#a9a9a4")
_LIMESTONE = ("#a29e8f", "#817e75", "#bcb7a6", "#777a73", "#a7a89d", "#929187")


def _grave(model, params, style, form, variant, width, length, height, stone):
    """One reusable model centred on its plot, with the head at positive z."""
    colors = params.get("colors") or (_GRANITE if style == "modern" else _LIMESTONE)
    color = colors[variant % len(colors)]
    w, t, h = stone
    if style == "jewish":
        _tablet(model, (0, 0), -0.12, w, t, h + 0.12, color, variant != 1)
        return

    def block(x, z, bottom, top, across, depth, finish=color):
        model.box((x, (bottom + top) / 2, z), (across, top - bottom, depth), finish)

    # Old plots often have just a low open surround, or a marker rising directly from the turf.
    slab = style != "old" or form in ("family", "slab")
    kerb = min(width * 0.1, 0.095)
    rim = height * (0.76 if slab else 0.55)
    if slab:
        # A closed kerb needs only its outer faces. An inset lid leaves a narrow stone ledge.
        block(0, 0, -0.12, rim, width, length)
        block(0, 0, rim, height, width * 0.94, length * 0.97)
        if form == "family":
            for side in (-1, 1):
                block(side * width * 0.23, -length * 0.08, height, height + 0.045, width * 0.43, length * 0.72)
    elif form != "iron":
        for side in (-1, 1):
            block(side * (width - kerb) / 2, 0, -0.12, rim, kerb, length)
            block(0, side * (length - kerb) / 2, -0.12, rim, width - 2 * kerb, kerb)
    if form == "slab":
        return

    # Seat the monument on a solid plinth inside the head end of the plot.
    head = length / 2 - max(0.21, t / 2 + 0.09)
    base = (height if slab else rim) + 0.095
    block(0, head, height if slab else -0.12, base, width * 0.91, max(0.31, t + 0.08))
    if form in ("cross", "iron"):
        iron = form == "iron"
        finish = params.get("cross_color", "#383734" if iron else "#594638" if style == "old" else "#434549")
        bar = 0.045 if iron else 0.095
        top = base + h * (1.32 if iron else 1.12)
        arm = base + (top - base) * 0.7
        block(0, head, base, top, bar, bar, finish)
        block(0, head, arm - bar / 2, arm + bar / 2, min(width * 0.8, 0.57), bar * 1.1, finish)
        if iron:
            block(0, head, top - 0.07, top, 0.09, 0.07, finish)
    elif form == "spire":
        block(0, head, base, base + 0.27, 0.48, 0.34)
        model.cylinder((0, base + 0.27 + h * 0.65, head), 0.105, 0.22, h * 1.3, color, sides=4, yaw=pi / 4)
        model.cylinder((0, base + 0.36 + h * 1.3, head), 0, 0.105, 0.18, color, sides=4, yaw=pi / 4)
    else:
        _tablet(model, (0, head), base, min(w * (1.85 if form == "family" else 1), width * 0.9),
                t, h, color, variant % 2 == 0)
    if slab and variant in (1, 3):
        x, z = width * 0.29, -length * 0.33
        y = height + (0.045 if form == "family" else 0)
        model.cylinder((x, y + 0.095, z), 0.066, 0.075, 0.19, "#633b32", sides=8)
        model.cylinder((x, y + 0.215, z), 0.035, 0.087, 0.05, "#32302d", sides=8)


def _row_angle(frame, outline, obstacles):
    """Use only the stretch of a walk inside the cemetery. Ignore kinks shorter than a plot."""
    def edges(points):
        for (x, z), (a, b) in zip(points, points[1:]):
            yield hypot(a - x, b - z), atan2(b - z, a - x)

    best = (0, 0)
    for geometry, _ in obstacles:
        if geometry.geom_type.endswith("LineString"):
            for line in get_parts(geometry.intersection(outline)):
                if line.geom_type == "LineString":
                    for edge in edges(list(line.simplify(0.45).coords)):
                        best = max(best, edge)
    if best[0] < 3:
        best = max(edges([*frame["ring"], frame["ring"][0]]))
    return best[1]


def grave_field(model, frame):
    from .landmark_model import Model

    p = frame.get("params") or {}
    style = p.get("style", "modern")
    if style not in ("modern", "old", "jewish"):
        raise ValueError(f"Unknown grave_field style {style!r}")
    jewish = style == "jewish"
    spacing, gap = float(p.get("spacing_m", 1.8)), float(p.get("row_gap_m", 3.0))
    width, length, height = p.get("slab_m", (1.0, 2.2, 0.21))
    stone = p.get("stone_m", (0.55, 0.16, 1.2) if jewish else (0.76, 0.14, 0.86))
    fill, aisle = float(p.get("fill", 0.85)), int(p.get("aisle_every", 6))
    crosses = float(p.get("crosses", 0.68 if style == "old" else 0.25))
    margin = float(p.get("margin_m", 2))
    scatter, turn = float(p.get("scatter_m", 0.09)), float(p.get("turn_deg", 2.6)) * pi / 180
    cell, clearings = float(p.get("clearing_m", 0)), float(p.get("clearings", 0))
    if min(spacing, gap, width, length, height, *stone) <= 0 or margin < 0:
        raise ValueError("Grave dimensions and spacing must be positive and the margin non-negative")
    outline = Polygon(frame["ring"], frame.get("courtyards", [])).buffer(0).buffer(-margin)
    if outline.is_empty or fill == 0:
        return
    obstacles = [(shape(geometry), clearance) for geometry, clearance in frame.get("obstacles", [])]
    angle = -float(p["yaw_deg"]) * pi / 180 if "yaw_deg" in p else _row_angle(frame, outline, obstacles)
    ux, uz = cos(angle), sin(angle)
    x0, z0, x1, z1 = rotate(outline, -angle, origin=(0, 0), use_radians=True).bounds
    free = outline.difference(union_all([g.buffer(r) for g, r in obstacles]))
    prepare(free)

    # One prototype per distinct form. Each placement scales, turns and tilts a complete model as a unit.
    groups = {}
    rows = max(1, int((z1 - z0) / gap))
    columns = max(1, int((x1 - x0) / spacing))
    for row in range(rows):
        if aisle and (row + 1) % aisle == 0:
            continue
        v0 = (z0 + z1 + (2 * row + 1 - rows) * gap) / 2
        skip = False
        for col in range(columns):
            if skip:
                skip = False
                continue
            rng = Random(f"{frame['id']}:{row}:{col}")
            if rng.random() >= fill:
                continue
            if jewish:
                form, variant = "tablet", rng.randrange(4)
            elif rng.random() < crosses:
                form = "iron" if style == "old" and rng.random() < 0.55 else "cross"
                variant = rng.choice((2, 5))
            elif col + 1 < columns and rng.random() < 0.105:
                form, variant = "family", 1
            elif rng.random() < 0.065:
                form, variant = "spire", 4
            elif rng.random() < 0.06:
                form, variant = "slab", 0
            else:
                form, variant = "stone", rng.randrange(6)

            family = form == "family"
            span = width * (2.12 if family else 1)
            u = (x0 + x1 + (2 * col + 1 + family - columns) * spacing) / 2 + rng.uniform(-scatter, scatter)
            v = v0 + rng.uniform(-scatter * 0.95, scatter * 0.95)
            if cell > 0 and clearings > 0 and Random(f"{frame['id']}:clearing:{int(u // cell)}:{int(v // cell)}").random() < clearings:
                continue
            x, z = round(u * ux - v * uz, 3), round(u * uz + v * ux, 3)
            yaw = round(-angle + rng.uniform(-turn, turn), 4)
            sx = round(rng.uniform(0.89, 1.1), 3)
            sy = round(rng.uniform(0.68, 1.33) if jewish else rng.uniform(0.8, 1.15), 3)
            sz = round(rng.uniform(0.93, 1.04), 3)
            lean = round(rng.uniform(-0.135, 0.135), 4) if jewish and rng.random() < 0.27 else 0
            # Test the entire rotated plot, including both places of a family grave and any leaning stone.
            a, b = span * sx / 2, length * sz / 2
            if jewish:
                a = max(a, stone[0] * sx / 2 + stone[2] * sy * abs(sin(lean)))
                b = max(b, stone[1] * sz / 2)
            c, s = cos(yaw), sin(yaw)
            plot = Polygon([(x + i * c + j * s, z - i * s + j * c) for i, j in ((-a, -b), (a, -b), (a, b), (-a, b))])
            if not free.covers(plot):
                continue
            skip = family
            key = form, variant
            if key not in groups:
                prototype = Model()
                _grave(prototype, p, style, form, variant, span, length, height, stone)
                groups[key] = dict(kind="instances", parts=prototype.parts, placements=[])
            groups[key]["placements"].append([x, z, yaw, sx, sy, sz, lean])
    model.parts.extend(groups.values())


MONUMENTS = {"stacked_shapes": stacked_shapes, "grave_field": grave_field}
