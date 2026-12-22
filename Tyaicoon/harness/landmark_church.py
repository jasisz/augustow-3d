# SPDX-License-Identifier: GPL-3.0-or-later
"""Generic cross-plan church: a gabled nave, a lower transept, stepped gables, a polygonal chancel, side annexes,
a porch and front towers with a bell helm, an open lantern and a spire.

Every measurement comes from `params`; nothing is specific to one building or city. Lengths are metres in the nave
frame of `landmark_generic._Axis`: s runs along the ridge from the front inwards and c across it, positive to the
right of a viewer facing the front. Heights are above local ground.

    {"front_at": "front",                       # anchor just outside the front, selects the front end
     "colors": {"wall", "trim", "roof", "helm", "glass", "plinth", "metal", "shade", "stone", "stone_alt"},
     "nave": {"start_m", "end_m", "half_width_m", "offset_m"?: 0, "eave_m", "ridge_m",
              "windows": {"at_m": [s, ...], "width_m", "sill_m", "height_m"}?,
              "buttresses": {"at_m": [s, ...], "depth_m"?: 0.9, "width_m"?: 1.1, "top_m"?: eave - 3}?},
     "gables": [{"s_m", "width_m", "offset_m"?: 0, "base_m", "steps_from_m"?: base, "peak_m", "steps"?: 4, "thickness_m"?: 0.7,
                 "cross_m"?: 0, "niches"?: true, "balls_m"?: 0, "rose": {"radius_m", "level_m"}?,
                 "windows": {"across_m": [c, ...], "width_m", "sill_m", "height_m"}?}],      # across the nave
     "transept": {"start_m", "end_m", "half_length_m", "offset_m"?: 0, "eave_m", "ridge_m",
                  "gable": {"peak_m", "steps"?: 4, "cross_m"?: 0}?, "rose": {"radius_m", "level_m"}?,
                  "window": {"width_m", "sill_m", "height_m"}?}?,
     "chancel": {"start_m", "straight_end_m", "end_m", "half_width_m", "end_half_width_m", "offset_m"?: 0,
                 "eave_m", "ridge_m", "ridge_end_m", "window": {"width_m", "sill_m", "height_m"}?}?,
     "annexes": [{"ring": [[s, c], ...], "eave_m", "peak_m"}],               # low polygonal volumes, tent roofs
     "porch": {"start_m", "end_m", "half_width_m", "offset_m"?: 0, "eave_m", "ridge_m"?, "arches"?: 3,
               "side_arches"?: false, "parapet_m"?: 0.7,
               "open"?: false, "floor_m"?: 0.9, "terrace_c_m"?: [c0, c1], "steps"?: 5, "tread_m"?: 0.35, "beam_m"?: 0.9, "column_m"?: 0.5,
               "door": {"width_m", "height_m", "color"?}?,       # open: a columned portico, steps and one door
               "pediment": {"half_width_m", "eave_m", "ridge_m", "medallion_m"?, "medallion_color"?}?,  # flat arcade
               "statues": {"height_m"?: 2.4, "setback_m"?: 1.4, "color"?}?}?,
     "side_porches": [{"start_m", "end_m", "c_m", "half_width_m", "eave_m", "ridge_m",
                       "floor_m"?: 0, "door": {"width_m", "height_m", "color"?}?, "oculus_m"?: 0}],
     "towers": {"s_m", "c_m": [c, ...], "tiers": [{"plan": "square"|"octagon", "width_m", "top_m",
                "openings": {"width_m", "sill_m", "height_m", "count"?: 1, "gap_m"?: 0, "color"?: glass}?,
                "cornice_m"?: 0.5, "balls_m"?: 0}],
                "helm": {"dome_m", "dome_width_m", "lantern_m", "lantern_width_m", "spire_m", "spire_width_m",
                         "cross_m"}},
     "floodlights": {"cell_m"?: 1.5,                                         # after dusk only, see model_lights.flood
                     "lamps": [{"at_m": [[s, c, y], ...], "color", "strength",      # light on a facing white wall 1 m away
                                "aim_m"?: [s, c, y] or one for each lamp, "spread_deg"?: 40}, ...]}?}

The model declares the nave body and each tower for the far city.
"""

from math import atan2, cos, hypot, pi, sin

from shapely.geometry import Polygon

from .landmark_generic import (
    SINK_M,
    _Axis,
    _declare_body,
    _declare_vertical,
    _finial,
    _pitched,
    _prism_radius,
    _require,
    _shell,
)
from .landmark_next import _Side, _Surfaces  # noqa: F401
from .model_lights import Lamp, flood
from .model_overlaps import settle


class _Builder:
    def __init__(self, model, frame, params, where):
        self.model, self.params, self.where = model, params, where
        self.axis = _Axis(frame, {"front": {"at": _require(params, "front_at", where)}}, params, where)
        self.surfaces = _Surfaces()
        colors = _require(params, "colors", where)
        self.wall, self.roof = _require(colors, "wall", where), _require(colors, "roof", where)
        self.trim, self.helm = colors.get("trim", self.wall), colors.get("helm", self.roof)
        self.glass, self.plinth = colors.get("glass", "#2f3437"), colors.get("plinth", self.wall)
        self.metal = colors.get("metal", "#3a3a3a")
        self.shade = colors.get("shade", self.trim)
        self.stone, self.stone_alt = colors.get("stone", self.plinth), colors.get("stone_alt", colors.get("stone", self.plinth))
        # Direction of the front normal as a three.js angle from +z towards +x.
        self.front_angle = atan2(-self.axis.ux, -self.axis.uz)

    def xz(self, s, c):
        return self.axis.xz(s, c)

    def at(self, s, c, y):
        return self.axis.at(s, c, y)

    def outward(self, a, b, inside):
        """The side a-b with its normal pointing away from the point `inside`."""
        side = _Side(a, b)
        mx, mz = side.at(0.5)
        if (inside[0] - mx) * side.nx + (inside[1] - mz) * side.nz > 0:
            side = _Side(b, a)
        return side

    def walls(self, ring, high, eave_trim=True):
        """Closed walls on a ring up to `high`, with a plinth and a cornice band."""
        polygon = Polygon(ring)
        inside = polygon.representative_point().coords[0]
        self.surfaces.prism(ring, -SINK_M, high, self.wall, self.wall)
        for a, b in zip(ring, ring[1:] + ring[:1]):
            if hypot(b[0] - a[0], b[1] - a[1]) < 0.2:
                continue
            side = self.outward(a, b, inside)
            self.surfaces.wall(side, 0, 1, -SINK_M, 0.9, self.plinth, 0.06)
            if eave_trim:
                self.surfaces.wall(side, 0, 1, high - 0.45, high, self.trim, 0.14)

    def window(self, side, along_m, width, sill, height, color=None):
        """A tall opening with a round head on a wall side, centred `along_m` metres from its start."""
        color = color or self.glass
        f0, f1 = (along_m - width / 2) / side.length, (along_m + width / 2) / side.length
        body = max(0.0, height - width / 2)
        self.surfaces.wall(side, f0, f1, sill, sill + body, color, 0.07)
        self.disc(side, along_m, sill + body, width / 2, color, half=True)

    def disc(self, side, along_m, level, radius, color, half=False, offset=0.07, segments=12):
        cx, cz = side.at(along_m / side.length, offset)
        tx, tz = side.dx / side.length, side.dz / side.length
        span = pi if half else 2 * pi
        points = [
            (cx + tx * radius * cos(span * k / segments), level + radius * sin(span * k / segments),
             cz + tz * radius * cos(span * k / segments))
            for k in range(segments + (1 if half else 0))
        ]
        self.surfaces.face(color, points)

    def arcade(self, side, along_m, spec):
        """A band of small blind round-headed arches centred `along_m` metres along a side."""
        count, width = int(spec.get("count", 7)), float(spec.get("width_m", 0.7))
        gap = float(spec.get("spacing_m", width * 1.55))
        for k in range(count):
            self.window(side, along_m + (k - (count - 1) / 2) * gap, width, float(spec["sill_m"]), float(spec["height_m"]),
                        spec.get("color", self.shade))

    def rose(self, side, along_m, level, radius):
        self.disc(side, along_m, level, radius + 0.35, self.trim, offset=0.06)
        self.disc(side, along_m, level, radius, self.glass, offset=0.1)
        self.disc(side, along_m, level, radius * 0.28, self.trim, offset=0.13, segments=8)

    def stepped_gable(self, s, c, width, base, peak, steps, thickness, yaw, cross, steps_from=None):
        """Nested slabs narrowing upwards: a crow-stepped parapet above a roof line. The slabs start at `base`;
        the steps are spread between `steps_from` (default `base`) and `peak`."""
        x, z = self.xz(s, c)
        start = base if steps_from is None else steps_from
        for k in range(steps):
            w = width * (steps - k) / steps
            top = start + (k + 1) * (peak - start) / steps
            self.model.box((x, (base - 1.0 + top) / 2, z), (w, top - base + 1.0, thickness), self.wall, yaw=yaw)
            self.model.box((x, top - 0.12, z), (w + 0.3, 0.24, thickness + 0.3), self.trim, yaw=yaw)
        if cross:
            _finial(self.model, x, z, peak, dict(height_m=cross, color=self.metal, cross=True, radius_m=0.1,
                                                 cross_yaw=yaw))
        return [(width * (steps - k) / steps, start + (k + 1) * (peak - start) / steps) for k in range(steps)]

    def dress_gable(self, side, levels, thickness, niches=True, balls=0.0):
        """Blind niches on each shoulder of a stepped gable and ball finials on its step ends."""
        mid = side.length / 2
        widths = [w for w, _ in levels] + [0.0]
        for k, (w, top) in enumerate(levels):
            shoulder = (w - widths[k + 1]) / 2
            for sign in (-1, 1):
                if niches and shoulder >= 1.2:
                    along = mid + sign * (w + widths[k + 1]) / 4
                    self.window(side, along, min(0.9, shoulder * 0.45), top - 2.7, 2.1, self.shade)
                if balls and k < len(levels) - 1:
                    x, z = side.at((mid + sign * (w / 2 - balls * 0.7)) / side.length, -thickness / 2)
                    self.model.sphere((x, top + balls * 0.55, z), (balls, balls, balls), self.metal, sides=8)

    def tent(self, ring, eave, apex):
        """A roof of triangles from each eave edge to one apex over the ring's centroid."""
        cx, cz = Polygon(ring).centroid.coords[0]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            self.surfaces.face(self.roof, [(a[0], eave, a[1]), (b[0], eave, b[1]), (cx, apex, cz)])


def _nave(b, nave):
    s0, s1 = float(nave["start_m"]), float(nave["end_m"])
    half, off = float(nave["half_width_m"]), float(nave.get("offset_m", 0))
    eave, ridge = float(nave["eave_m"]), float(nave["ridge_m"])
    ring = b.axis.rectangle(s0, s1, off - half, off + half)
    b.walls(ring, eave)
    a, bb, c, d = ring
    _pitched(b.surfaces, a, bb, c, d, eave, ridge, "gable", b.roof, b.wall)
    _declare_body(b.model, eave, dict(kind="gable", height_m=ridge - eave))
    if buttresses := nave.get("buttresses"):
        depth, width = float(buttresses.get("depth_m", 0.9)), float(buttresses.get("width_m", 1.1))
        top = float(buttresses.get("top_m", eave - 3))
        for s in buttresses["at_m"]:
            for sign in (-1, 1):
                x, z = b.xz(float(s), off + sign * (half + depth / 2))
                b.model.box((x, (top - SINK_M) / 2, z), (depth, top + SINK_M, width), b.wall, yaw=b.axis.yaw)
                x, z = b.xz(float(s), off + sign * (half + depth * 0.3))
                b.model.box((x, top + 0.9, z), (depth * 0.6, 1.8, width), b.wall, yaw=b.axis.yaw)
                b.model.box((x, top + 1.9, z), (depth * 0.6 + 0.2, 0.2, width + 0.2), b.roof, yaw=b.axis.yaw)
    if windows := nave.get("windows"):
        inside = b.xz((s0 + s1) / 2, off)
        for sign in (-1, 1):
            side = b.outward(b.xz(s0, off + sign * half), b.xz(s1, off + sign * half), inside)
            start_s = s0 if hypot(side.a[0] - b.xz(s0, off + sign * half)[0],
                                  side.a[1] - b.xz(s0, off + sign * half)[1]) < 1e-6 else s1
            for s in windows["at_m"]:
                b.window(side, abs(float(s) - start_s), float(windows["width_m"]), float(windows["sill_m"]),
                         float(windows["height_m"]))


def _gables(b, gables, nave):
    off = float(nave.get("offset_m", 0))
    for gable in gables:
        s, c = float(gable["s_m"]), float(gable.get("offset_m", off))
        width = float(gable["width_m"])
        thickness = float(gable.get("thickness_m", 0.7))
        levels = b.stepped_gable(s, c, width, float(gable["base_m"]), float(gable["peak_m"]),
                                 int(gable.get("steps", 4)), thickness, b.axis.yaw, float(gable.get("cross_m", 0)),
                                 float(gable["steps_from_m"]) if "steps_from_m" in gable else None)
        inside = b.xz((float(nave["start_m"]) + float(nave["end_m"])) / 2, off)
        near = s - thickness / 2 if s < (float(nave["start_m"]) + float(nave["end_m"])) / 2 else s + thickness / 2
        side = b.outward(b.xz(near, c - width / 2), b.xz(near, c + width / 2), inside)
        b.dress_gable(side, levels, thickness, gable.get("niches", True), float(gable.get("balls_m", 0)))
        if rose := gable.get("rose"):
            b.rose(side, width / 2, float(rose["level_m"]), float(rose["radius_m"]))
        if arcade := gable.get("arcade"):
            b.arcade(side, width / 2, arcade)
        if windows := gable.get("windows"):
            for across in windows["across_m"]:
                b.window(side, width / 2 + float(across), float(windows["width_m"]), float(windows["sill_m"]),
                         float(windows["height_m"]))


def _transept(b, transept, nave):
    s0, s1 = float(transept["start_m"]), float(transept["end_m"])
    half, off = float(transept["half_length_m"]), float(transept.get("offset_m", nave.get("offset_m", 0)))
    eave, ridge = float(transept["eave_m"]), float(transept["ridge_m"])
    ring = b.axis.rectangle(s0, s1, off - half, off + half)
    b.walls(ring, eave)
    p0, p1, p2, p3 = ring  # (s0,c0) (s1,c0) (s1,c1) (s0,c1); the ridge runs across the nave
    _pitched(b.surfaces, p0, p3, p2, p1, eave, ridge, "gable", b.roof, b.wall)
    mid, inside = (s0 + s1) / 2, b.xz((s0 + s1) / 2, off)
    for sign in (-1, 1):
        c = off + sign * half
        side = b.outward(b.xz(s0, c + sign * 0.36), b.xz(s1, c + sign * 0.36), inside)
        if gable := transept.get("gable"):
            levels = b.stepped_gable(mid, c, s1 - s0, eave, float(gable["peak_m"]), int(gable.get("steps", 4)),
                                     0.7, b.axis.yaw + pi / 2, float(gable.get("cross_m", 0)))
            b.dress_gable(side, levels, 0.7, gable.get("niches", True), float(gable.get("balls_m", 0)))
        if rose := transept.get("rose"):
            b.rose(side, side.length / 2, float(rose["level_m"]), float(rose["radius_m"]))
        if arcade := transept.get("arcade"):
            b.arcade(side, side.length / 2, arcade)
        if window := transept.get("window"):
            b.window(side, side.length / 2, float(window["width_m"]), float(window["sill_m"]),
                     float(window["height_m"]))


def _chancel(b, chancel, nave):
    off = float(chancel.get("offset_m", nave.get("offset_m", 0)))
    s0, s1, s2 = float(chancel["start_m"]), float(chancel["straight_end_m"]), float(chancel["end_m"])
    half, tip = float(chancel["half_width_m"]), float(chancel["end_half_width_m"])
    eave, ridge = float(chancel["eave_m"]), float(chancel["ridge_m"])
    ring = [b.xz(s0, off - half), b.xz(s1, off - half), b.xz(s2, off - tip), b.xz(s2, off + tip),
            b.xz(s1, off + half), b.xz(s0, off + half)]
    b.walls(ring, eave)
    r0, r1 = b.at(s0, off, ridge), b.at(float(chancel["ridge_end_m"]), off, ridge)
    low = [(x, eave, z) for x, z in ring]
    b.surfaces.face(b.roof, [low[0], low[1], r1, r0])
    b.surfaces.face(b.roof, [low[4], low[5], r0, r1])
    for i in (1, 2, 3):
        b.surfaces.face(b.roof, [low[i], low[i + 1], r1])
    if window := chancel.get("window"):
        inside = b.xz((s0 + s2) / 2, off)
        for i in (1, 2, 3):
            side = b.outward(ring[i], ring[i + 1], inside)
            if side.length > float(window["width_m"]) + 0.8:
                b.window(side, side.length / 2, float(window["width_m"]), float(window["sill_m"]),
                         float(window["height_m"]))


def _annexes(b, annexes):
    for annex in annexes:
        ring = [b.xz(float(s), float(c)) for s, c in annex["ring"]]
        b.walls(ring, float(annex["eave_m"]))
        b.tent(ring, float(annex["eave_m"]), float(annex["peak_m"]))


def _gabled_box(b, s0, s1, c0, c1, eave, ridge):
    """A small volume with a gable roof whose ridge runs along the nave axis; returns its ring."""
    ring = b.axis.rectangle(s0, s1, c0, c1)
    b.walls(ring, eave)
    a, bb, c, d = ring
    _pitched(b.surfaces, a, bb, c, d, eave, ridge, "gable", b.roof, b.wall)
    return ring


def _figure(b, s, c, base, height, color):
    x, z = b.xz(s, c)
    b.model.box((x, base + height * 0.42, z), (height * 0.3, height * 0.84, height * 0.2), color, yaw=b.axis.yaw)
    b.model.sphere((x, base + height * 0.92, z), (height * 0.2, height * 0.2, height * 0.2), color, sides=8)


def _porch(b, porch, nave):
    off = float(porch.get("offset_m", nave.get("offset_m", 0)))
    s0, s1, half = float(porch["start_m"]), float(porch["end_m"]), float(porch["half_width_m"])
    eave = float(porch["eave_m"])
    inside = b.xz(s1, off)
    pediment = porch.get("pediment")
    if porch.get("open"):
        _open_portico(b, porch, off, s0, s1, half, eave, inside)
        return
    if pediment is None:
        ring = _gabled_box(b, s0, s1, off - half, off + half, eave, float(porch["ridge_m"]))
    else:
        # A flat-roofed arcade with a parapet and a narrower gabled centre.
        ring = b.axis.rectangle(s0, s1, off - half, off + half)
        b.walls(ring, eave)
        b.surfaces.roof(ring, eave + 0.02, b.roof)
        parapet = float(porch.get("parapet_m", 0.7))
        for a, c in ((ring[0], ring[3]), (ring[0], ring[1]), (ring[3], ring[2])):
            b.surfaces.wall(b.outward(a, c, inside), 0, 1, eave, eave + parapet, b.trim, 0.03)
        ph, p_eave, p_ridge = float(pediment["half_width_m"]), float(pediment["eave_m"]), float(pediment["ridge_m"])
        _gabled_box(b, s0 - 0.2, s1, off - ph, off + ph, p_eave, p_ridge)
        face = b.outward(b.xz(s0 - 0.2, off - ph), b.xz(s0 - 0.2, off + ph), inside)
        # The gabled centre stands proud of the arcade, so its own arch is drawn on its face.
        b.window(face, ph, min(2 * half / int(porch.get("arches", 3)) * 0.6, 2 * ph * 0.7), 0.0, eave * 0.8)
        if medallion := float(pediment.get("medallion_m", 0)):
            level = p_eave + (p_ridge - p_eave) * 0.36
            b.disc(face, ph, level, medallion + 0.15, b.trim, offset=0.05)
            b.disc(face, ph, level, medallion, pediment.get("medallion_color", b.metal), offset=0.09)
        if statues := porch.get("statues"):
            color, tall = statues.get("color", b.trim), float(statues.get("height_m", 2.4))
            ss = s0 + float(statues.get("setback_m", 1.4))
            x, z = b.xz(ss, off)
            b.model.box((x, p_ridge - 0.1, z), (2.8, 1.0, 1.0), b.wall, yaw=b.axis.yaw)
            b.model.box((x, p_ridge + 0.75, z), (1.0, 0.7, 0.9), b.wall, yaw=b.axis.yaw)
            _figure(b, ss, off, p_ridge + 1.1, tall, color)
            for sign in (-1, 1):
                _figure(b, ss, off + sign * 1.05, p_ridge + 0.4, tall * 0.62, color)
    arches = int(porch.get("arches", 3))
    front = b.outward(ring[0], ring[3], inside)
    bay = front.length / arches
    for k in range(arches):
        b.window(front, bay * (k + 0.5), bay * 0.6, 0.0, eave * 0.8)
    if porch.get("side_arches"):
        for a, c in ((ring[0], ring[1]), (ring[3], ring[2])):
            side = b.outward(a, c, inside)
            b.window(side, side.length / 2, min(bay * 0.6, side.length * 0.6), 0.0, eave * 0.8)


def _open_portico(b, porch, off, s0, s1, half, eave, inside):
    """An open portico: a stepped platform, columns carrying a flat roof with a parapet and an optional gabled centre,
    and one door in the wall behind it."""
    floor, steps = float(porch.get("floor_m", 0.9)), int(porch.get("steps", 5))
    tread, beam = float(porch.get("tread_m", 0.35)), float(porch.get("beam_m", 0.9))
    stone, yaw = b.stone, b.axis.yaw
    mid = (s0 + s1) / 2
    # The platform and its steps can run past the portico along the front, joining it to the side doorways.
    t0, t1 = [float(v) for v in porch.get("terrace_c_m", (off - half, off + half))]
    wide, centre = t1 - t0, (t0 + t1) / 2
    x, z = b.xz(mid, centre)
    b.model.box((x, (floor - SINK_M) / 2, z), (wide, floor + SINK_M, s1 - s0), stone, yaw=yaw)
    reach = 0.0
    for k in range(steps):
        top = floor * (steps - 1 - k) / steps
        if top <= 0.01:
            break
        tone = b.stone_alt if k % 2 == 0 else stone
        reach = (k + 1) * tread
        x, z = b.xz(s0 - (k + 0.5) * tread, centre)
        b.model.box((x, (top - SINK_M) / 2, z), (wide + 2 * (k + 1) * tread, top + SINK_M, tread), tone, yaw=yaw)
        for end in (t0 - (k + 0.5) * tread, t1 + (k + 0.5) * tread):
            x, z = b.xz(mid, end)
            b.model.box((x, (top - SINK_M) / 2, z), (tread, top + SINK_M, s1 - s0), tone, yaw=yaw)
    cover = getattr(b.model, "ground_cover", None)
    if cover is not None:
        cover.append(b.axis.rectangle(s0 - reach - 0.2, s1 + 0.5, t0 - reach - 0.2, t1 + reach + 0.2))
    arches = int(porch.get("arches", 3))
    radius = float(porch.get("column_m", 0.5)) / 2
    for k in range(arches + 1):
        c = off - half + radius + 0.1 + k * (2 * half - 2 * radius - 0.2) / arches
        for s in (s0 + radius + 0.1, s1 - radius - 0.1):
            if s > s0 + 1 and 0 < k < arches:
                continue  # the rear row keeps only its corner columns, so the door stays visible
            x, z = b.xz(s, c)
            b.model.cylinder((x, (floor + eave - beam) / 2, z), radius, radius, eave - beam - floor, b.wall, sides=10)
            b.model.box((x, eave - beam - 0.12, z), (2 * radius + 0.25, 0.24, 2 * radius + 0.25), b.trim, yaw=yaw)
    x, z = b.xz(mid, off)
    b.model.box((x, eave - beam / 2, z), (2 * half, beam, s1 - s0), b.wall, yaw=yaw)
    b.model.box((x, eave + 0.06, z), (2 * half + 0.3, 0.12, s1 - s0 + 0.15), b.roof, yaw=yaw)
    ring = b.axis.rectangle(s0, s1, off - half, off + half)
    parapet = float(porch.get("parapet_m", 0.7))
    for a, c in ((ring[0], ring[3]), (ring[0], ring[1]), (ring[3], ring[2])):
        b.surfaces.wall(b.outward(a, c, inside), 0, 1, eave + 0.12, eave + 0.12 + parapet, b.trim, 0.02)
    if pediment := porch.get("pediment"):
        ph, p_eave, p_ridge = float(pediment["half_width_m"]), float(pediment["eave_m"]), float(pediment["ridge_m"])
        block = b.axis.rectangle(s0 - 0.2, s1, off - ph, off + ph)
        b.surfaces.prism(block, eave - beam, p_eave, b.wall, b.wall)
        p0, p1, p2, p3 = block
        _pitched(b.surfaces, p0, p1, p2, p3, p_eave, p_ridge, "gable", b.roof, b.wall)
        face = b.outward(block[0], block[3], inside)
        if medallion := float(pediment.get("medallion_m", 0)):
            level = p_eave + (p_ridge - p_eave) * 0.36
            b.disc(face, ph, level, medallion + 0.15, b.trim, offset=0.05)
            b.disc(face, ph, level, medallion, pediment.get("medallion_color", b.metal), offset=0.09)
        if statues := porch.get("statues"):
            color, tall = statues.get("color", b.trim), float(statues.get("height_m", 2.4))
            ss = s0 + float(statues.get("setback_m", 1.4))
            x, z = b.xz(ss, off)
            b.model.box((x, p_ridge - 0.1, z), (2.8, 1.0, 1.0), b.wall, yaw=yaw)
            b.model.box((x, p_ridge + 0.75, z), (1.0, 0.7, 0.9), b.wall, yaw=yaw)
            _figure(b, ss, off, p_ridge + 1.1, tall, color)
            for sign in (-1, 1):
                _figure(b, ss, off + sign * 1.05, p_ridge + 0.4, tall * 0.62, color)
    if door := porch.get("door"):
        wall = b.outward(b.xz(s1, off - half), b.xz(s1, off + half), b.xz(s1 + 5, off))
        w, h = float(door.get("width_m", 2.2)), float(door.get("height_m", 3.6))
        b.window(wall, wall.length / 2, w + 0.5, floor, h + 0.3, b.trim)
        b.surfaces.wall(wall, 0.5 - w / 2 / wall.length, 0.5 + w / 2 / wall.length, floor, floor + h - w / 2,
                        door.get("color", "#3b2f27"), 0.1)
        b.disc(wall, wall.length / 2, floor + h - w / 2, w / 2, door.get("color", "#3b2f27"), half=True, offset=0.1)


def _side_porches(b, porches):
    """Small gabled doorways, for example at the foot of each front tower."""
    for porch in porches:
        s0, s1, c, half = float(porch["start_m"]), float(porch["end_m"]), float(porch["c_m"]), float(porch["half_width_m"])
        eave, ridge = float(porch["eave_m"]), float(porch["ridge_m"])
        ring = _gabled_box(b, s0, s1, c - half, c + half, eave, ridge)
        front = b.outward(ring[0], ring[3], b.xz(s1, c))
        door = porch.get("door", {})
        b.window(front, front.length / 2, float(door.get("width_m", 1.6)), float(porch.get("floor_m", 0)),
                 float(door.get("height_m", 3.2)), door.get("color"))
        if oculus := float(porch.get("oculus_m", 0)):
            level = eave + (ridge - eave) * 0.34
            b.disc(front, front.length / 2, level, oculus + 0.12, b.trim, offset=0.05)
            b.disc(front, front.length / 2, level, oculus, b.glass, offset=0.09)


def _towers(b, towers):
    s = float(_require(towers, "s_m", b.where + " towers"))
    helm = _require(towers, "helm", b.where + " towers")
    for c in towers["c_m"]:
        x, z = b.xz(s, float(c))
        level, first = 0.0, True
        for tier in towers["tiers"]:
            plan, width, top = tier["plan"], float(tier["width_m"]), float(tier["top_m"])
            sides = 4 if plan == "square" else 8
            yaw = b.front_angle - pi / sides
            low = level - SINK_M if first else level
            radius = _prism_radius(plan, width)
            b.model.cylinder((x, (low + top) / 2, z), radius, radius, top - low, b.wall, sides=sides, yaw=yaw)
            cornice = float(tier.get("cornice_m", 0.5))
            if cornice:
                r = _prism_radius(plan, width + 0.6)
                b.model.cylinder((x, top - cornice / 2, z), r, r, cornice, b.trim, sides=sides, yaw=yaw)
            if openings := tier.get("openings"):
                count, gap = int(openings.get("count", 1)), float(openings.get("gap_m", 0))
                w, h, sill = float(openings["width_m"]), float(openings["height_m"]), float(openings["sill_m"])
                color = openings.get("color", b.glass)
                for face in range(4):
                    angle = b.front_angle + face * pi / 2
                    nx, nz, tx, tz = sin(angle), cos(angle), cos(angle), -sin(angle)
                    for k in range(count):
                        t = (k - (count - 1) / 2) * (w + gap)
                        cx, cz = x + nx * (width / 2 + 0.03) + tx * t, z + nz * (width / 2 + 0.03) + tz * t
                        b.model.box((cx, level + sill + (h - w / 2) / 2, cz), (w, h - w / 2, 0.12), color,
                                    yaw=angle)
                        b.model.box((cx, level + sill + h - w / 4, cz), (w * 0.62, w / 2, 0.12), color, yaw=angle)
            if ball := float(tier.get("balls_m", 0)):
                for k in range(4):
                    angle = b.front_angle + pi / 4 + k * pi / 2
                    reach = width / 2 * 2 ** 0.5 - ball * 0.2
                    b.model.sphere((x + sin(angle) * reach, top + ball * 0.55, z + cos(angle) * reach),
                                   (ball, ball, ball), b.metal, sides=8)
            level, first = top, False
        dome_w = float(helm["dome_width_m"])
        _shell(b.model, x, level, z, dome_w, float(helm["dome_m"]), b.helm, 16, True)
        level += float(helm["dome_m"])
        lw, lh = float(helm["lantern_width_m"]), float(helm["lantern_m"])
        yaw8 = b.front_angle - pi / 8
        b.model.cylinder((x, level + lh / 2 - 0.15, z), lw / 2, lw / 2, lh + 0.3, b.helm, sides=8, yaw=yaw8)
        for k in range(8):
            angle = b.front_angle + k * pi / 4
            flat = lw / 2 * cos(pi / 8) + 0.03
            b.model.box((x + sin(angle) * flat, level + lh * 0.5, z + cos(angle) * flat),
                        (lw * 0.2, lh * 0.55, 0.1), "#15191a", yaw=angle)
        level += lh
        sw = float(helm["spire_width_m"])
        b.model.cylinder((x, level + 0.2, z), lw / 2, sw / 2, 0.4, b.helm, sides=8, yaw=yaw8)
        b.model.cylinder((x, level + float(helm["spire_m"]) / 2 + 0.3, z), 0, sw / 2 * 0.82, float(helm["spire_m"]),
                         b.helm, sides=8, yaw=yaw8)
        level += float(helm["spire_m"]) + 0.3
        _declare_vertical(b.model, x=x, z=z, plan="square", width_m=float(towers["tiers"][0]["width_m"]), base_m=0.0,
                          top_m=level, top="spire", yaw=b.front_angle)
        _finial(b.model, x, z, level - 0.2, dict(height_m=float(helm.get("cross_m", 1.6)), color=b.metal,
                                                 cross=True, orb_m=0.35, cross_yaw=b.axis.yaw))


def _floodlights(b, spec):
    """The light of lamps around and on the church, laid on its finished parts."""
    lamps = []
    for row in _require(spec, "lamps", b.where + " floodlights"):
        places, aim = row["at_m"], row.get("aim_m")
        aims = aim if aim and isinstance(aim[0], list) else [aim] * len(places)
        if len(aims) != len(places):
            raise ValueError(f"{b.where}: floodlights need one aim_m, or one for each lamp")
        lamps += [Lamp(b.at(*at), row["color"], row["strength"], b.at(*to) if to else None, float(row.get("spread_deg", 40)))
                  for at, to in zip(places, aims)]
    # Two walls of one colour in one plane never flickered, but their light differs. So the overlaps are settled first, with every
    # part marked as if it had a light of its own.
    marked = settle([dict(part, light={"color": f"#{k:06x}"}) for k, part in enumerate(b.model.parts)])
    b.model.parts = flood([{key: value for key, value in part.items() if key != "light"} for part in marked], lamps,
                          float(spec.get("cell_m", 1.5)))


def cross_church(model, frame):
    """A cross-plan church from measured sections; see the module docstring for `params`."""
    params = frame.get("params") or {}
    where = f"cross_church {frame['id']}"
    b = _Builder(model, frame, params, where)
    nave = _require(params, "nave", where)
    _nave(b, nave)
    if transept := params.get("transept"):
        _transept(b, transept, nave)
    if chancel := params.get("chancel"):
        _chancel(b, chancel, nave)
    _annexes(b, params.get("annexes") or [])
    if porch := params.get("porch"):
        _porch(b, porch, nave)
    _side_porches(b, params.get("side_porches") or [])
    _gables(b, params.get("gables") or [], nave)
    b.surfaces.finish(model)
    if towers := params.get("towers"):
        _towers(b, towers)
    if floodlights := params.get("floodlights"):
        _floodlights(b, floodlights)


RECIPES = {"cross_church": cross_church}
