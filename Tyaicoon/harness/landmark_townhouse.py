# SPDX-License-Identifier: GPL-3.0-or-later
"""Generic town house with plastered, brick or timber walls on the mapped footprint, a street front composed bay by bay
and one or more pitched roof parts. Details include front gables and risalits,
dormers, balconies, door steps, cornices with dentils, pilasters, window surrounds, parapets with urns and chimneys.

Everything is measured in the street frame of the footprint's oriented rectangle: `t` runs along the street front from
its left corner to its right one as seen from the street, `d` runs from the front line into the plot. The front is the
side of the rectangle nearest the `front_at` anchor. Every value comes from `params`; nothing is city specific:

    {"front_at": "front", "eave_m": 7.2, "blank": ["left"],              # sides without openings (party walls)
     "frame_turn_deg"?: 0,                                               # frame turned from the oriented rectangle
     "square"?: false,                                                   # build on the framing rectangle, not the traced plan
     "lit"?: true,                                  # glass parts glow at night
     "walls"?: "brick" | "timber" | "timber_upright" | "timber_rise" | "timber_fall",  # optional pattern over the wall colours, plain if omitted
     "colors": {"wall", "roof", "trim"?, "plinth"?, "glass"?, "door"?, "ground"?, "surround"?, "chimney"?, "rail"?,
                "gable"?, "stone"?, "side"?, "frame"?},              # side: wall colour away from the street
     "rustication": {"to_m": 4.2, "step_m"?: 0.45, "color"?}?,          # banded joints on the dressed sides
     "back": {"gables": [...]}?,                                         # cross gables on the back wall, as front.gables
     "plinth_m"?: 0.7, "ground_m"?: 0,                                    # a ground floor painted colors.ground; "ground_walls"?: its own
                                                                         # pattern, null for plain plaster under patterned walls
     "cornice": {"height_m"?: 0.4, "dentils"?: false, "under_m"?: 0},   # under_m: how far its top lies below the eave, under a steep roof (painted wall layers end lower in proportion)
     "string_courses_m"?: [3.6],
     "pilasters": {"at_t_m": [0.4, 12.0], "width_m": 0.7, "color"?, "from_m"?: 0}?,
     "storeys": [{"sill_m": 1.0, "height_m": 1.9, "width_m": 1.1, "arched"?: false, "surround"?: false,
                  "pediment"?: false, "apron"?: false, "bays_t_m"?: [...]}, ...],   # from the ground up
                                  # "bars": true divides the glass into casements whatever its size, false leaves it whole; without
                                  # it only windows from 0.8 by 1.2 m on get their bars
     "bay_m"?: 3.2,                                                       # spacing where no bays are listed
     "front": {"bays_t_m": [...] | "bays": 5,
               "doors": [{"t_m", "width_m", "height_m", "steps"?: 0, "arched"?: false, "color"?, "panels"?: false}],   # leaves with fields
               "gate": {"t_m", "width_m", "height_m", "color"?, "panels"?: false}?,   # boarded leaves in the arch
               "balconies": [{"t_m", "width_m", "level_m", "depth_m"?: 1.0}],
               "gables": [{"t0_m", "t1_m", "eave_m", "peak_m", "projection_m"?: 0,
                           "kind"?: "gable" | "arched" | "stepped", "steps"?: 3, "balls"?: false,
                           "finial"?: "ball" | "spike", "quoins"?: false,
                           "window": {"width_m", "height_m", "sill_m", "arched"?, "count"?: 1, "spacing_m"?}?,
                           "roundel_m"?: 0, "trim"?: true, "plain"?: false,   # plain: no storey bays on a risalit
                           "openings": [{"width_m", "height_m", "sill_m", "arched"?, "offset_m"?, "door"?}]?,
                           "oculus": {"level_m", "radius_m"}?}],
               "parapets": [{"t0_m", "t1_m", "height_m", "color"?, "urns"?: true}]},
     "roof": {"color"?, "overhang_m"?: 0.35,
              "parts": [{"rect_m"?: [t0, t1, d0, d1], "kind": "gable" | "hip" | "half_hip" | "barrel" | "flat", "verge_m"?: 0.25 | [first end, second end] (how far the roof runs past its gables),
                         "ridge"?: "parallel" | "perpendicular", "eave_m"?, "ridge_m", "hip_from"?: 0.55,
                         "on_walls"?: true | [[t0, t1, d0, d1], ...],   # gable, hip and half_hip: the roof ends at the traced outline, not at the
                                                                       # rectangle, and the walls rise to it; the rectangles listed stay covered
                         "plan_m"?: [[t, d], ...], "from_m"?,          # with on_walls: this part ends at its own plan and its walls rise from
                                                                       # `from_m`: an upper storey set back on a lower roof
                         "gable_windows": {"count", "width_m", "height_m", "sill_m", "arched"?}?}],
              "dormers": [{"t_m", "width_m", "height_m", "up"?: 0.12, "side"?: "front" | "back", "part"?: 0,
                           "color"?, "kind"?: "gable" | "shed", "bars"?: true}]},
     "facades": {"left" | "right" | "back": {"plain"?: true (no cornice or string courses on this side), "bays_m": [...] | "bays": 3, "storeys"?: [...], "doors"?: [...],
                 "balconies"?: [...], "parapets"?: [...], "color"?: "#...",   # another dressed side; metres from its left end, seen from outside
                 "openings"?: [{"at_m", "width_m", "sill_m", "height_m", "blind"?, "frame"?, "color"?, "steps"?, ...dressings}]}},
                                                           # openings read one by one, also above the eave, in the gable
     "corners": [{"at": "front-left" | "front-right" | "back-left" | "back-right", "kind"?: "chamfer" | "round",
                  "size_m"?: 2.0,                                         # cut or rounded corners of the outline
                  "bays_m"?: [...], "storeys"?: [...], "doors"?: [...], "balconies"?: [...],   # a cut corner's own face,
                  "attic": {"height_m", "kind"?: "arched", "m0_m"?, "m1_m"?, "balls"?: true}?}],  # metres from its left end
     "annexes": [{"rect_m": [t0, t1, d0, d1], "height_m", "color"?}],    # lower parts of the outline (flat roofed); 0 leaves open ground
     "ground_cover_m"?: [[t0, t1, d0, d1], ...],   # ground the model covers itself, steps or paving: mapped paths stop at its edge
     "ground_reach_m": 27,  # how far from the outline garden blocks still follow the ground
     "blocks": [{"rect_m": [t0, t1, d0, d1], "from_m", "to_m", "color"?, "top"?, "pattern"?: as `walls`,
                 "shape"?: "box" | "column" | "sphere" | "gable" | "bush" | "cone" | "prism" | "tent" | "loft" | "panel",
                 "plan_m"?: [[t, d], ...],  # a prism stands on its own convex plan inside rect_m, e.g. an oblique bay;
                 "ridge_m"?: [[t, d], ...],  # a tent rises from such a plan to one point or a ridge of two: a turret, a lean-to;
                 "axis"?: "t" | "d" | "y", "ends_m"?: [[a0, a1, b0, b1], [...]], "caps"?: [true, true],  # a loft runs along
                 "line_m"?: [[t, d], [t, d]], "outline_m"?: [[s, y], ...], "reach_m"?: [back, out]}],  # a panel is upright (a bare sheet when back and out are the same): its convex
                                                           # outline, metres along the line and heights, e.g. a round gable, stands
                                                           # on a wall named by two points, the left one first from outside;
                                                           # a loft runs along
                                                           # its axis between two rectangles in the other two coordinates
                                                           # (t, d, y in this order): a slice of a bowed wall or of an arch;
                                                           # box by default, top colour applies to
                                                           # boxes, gables and bushes; a block of the wall colour takes `walls`,
                                                           # `pattern` sets its own; a bush or cone takes "leaf" (turns and
                                                           # falls with the seasons), "needle" (evergreen) or null (a plain
                                                           # stone); left out, `_foliage` tells them apart by shape and colour;
                                                           # "level" keeps a block at the height of the house (below);
                                                           # "light" makes a block shine at night; "lit_by": ["glow", ...] catches
                                                           # the light of `glows`, fading over triangles of "cell_m" (0.5)
     "signs": [{"line_m": [[t, d], [t, d]],  # lettering and figures on a wall named by two points, the left one first from outside
                "step_m"?: 0.08,    # length of the straight pieces a curve is drawn with
                "strokes_m"?: [[[s, y], ...] | {"points_m": [[s, y], ...], "falters"?: false, "dark"?: false, "square"?: false}],
                                             # centre lines, metres along the line and heights, drawn as smooth curves; a point
                                             # given twice is a corner; `dark` does not light, `square` ends the bar flat
                "outlines_m"?: [[[s, y], ...]],   # closed smooth outlines, filled: a figure
                "width_m"?: 0.1, "depth_m"?: [0, 0.05],   # width of the bars, their back and front in metres before the line
                "color", "side"?, "light"?,       # `light` as in docs/SCENES.md, "Lit parts"
                "tube"?: {"radius_m", "color", "light"?, "sides"?: 6, "out_m"?}}],  # a glass tube along the strokes; alone without "color"
     "glows": {"name": {"color", "strength", "falters"?: {"every_s"?, "dark_s"?},   # light thrown on blocks that name it in `lit_by`:
                        "signs"?: [0], "out_m"?, "points_m"?: [[t, d, y], ...]}},   # from the strokes of signs, taken `out_m` before their line (at
                                                                         # their face; farther out the glow is softer), or from single lamps
     "chimneys": [{"t_m", "d_m", "top_m", "size_m"?: [0.9, 0.6]}]}

Without `roof.parts` one part covers the whole oriented rectangle. Walls follow the mapped outline; a roof part covers
its rectangle. A column is a round vertical shaft inscribed in the block's rectangle. A sphere needs a square plan
and stretches vertically to fill the given height. For example a 3 m column on a square base can be added with
{"rect_m": [0, 0.4, 0, 0.4], "from_m": 0.6, "to_m": 3.6, "shape": "column"}. A gable is a little pitched roof over the rectangle, from its
eaves at `from_m` to its ridge at `to_m`: the ridge runs back from the street, the slopes take `top`, the faces `color`.
A bush is a faceted tuft of leaves filling its
rectangle, lighter above if `top` is given; a cone stands on the rectangle's inscribed ellipse, good for tiers of a spruce:
a broad one has a ragged hem, one much taller than wide is clipped smooth. A cone in the colour of tiles or metal is a plain
roof. Bushes and conifers are drawn with leaves or needles (the surface patterns `leaf` and `needle`); see `_foliage`.
Blocks standing in the garden, clear of the walls, follow the slope of the ground and are drawn back from a carriageway
that they would otherwise stand in. A block with `"level": true` belongs to the house instead, however far out it reaches: it
keeps to the level of the floor, as a deep porch, a lean-to or a gutter does.
`quiet_sides` furnishes the walls the photographs do not show in the manner of the front instead of by an even row of bays:
    {"levels": [{"sill_m", "height_m", "width_m", ...storey dressings}], "small_m"?: [sill, height], "attic"?: true,
     "stairs"?: false, "cellar_m"?: [sill, height], "door"?: false, "frame"?: "#...", "seed"?: 0}
Windows stand one above another, the stairs are lit between the floors, a door opens at one side, a gable has an attic
window; nothing faces a wall of a neighbour closer than a metre and a half. `colors.panes` lists further colours used for glass.
The model declares its body for the far city.
"""

from copy import copy
from math import atan2, cos, hypot, pi, sin

from shapely import constrained_delaunay_triangles, unary_union
from shapely.affinity import rotate
from shapely.geometry import LineString, Point, Polygon
from shapely.geometry.polygon import orient

from .landmark_generic import SINK_M, _declare_body, _require
from .landmark_model import LEAF_PATTERNS, SURFACE_PATTERNS
from .landmark_next import _Side, _Surfaces
from .model_lights import Glow, cast, check_light, curve, tube


class _Street:
    """The street frame of a footprint and the drawing helpers bound to it."""

    def __init__(self, model, frame, params, where):
        self.model, self.params, self.where = model, params, where
        self.polygon = Polygon(frame["ring"]).buffer(0)
        box = self.polygon.minimum_rotated_rectangle
        if turn := float(params.get("frame_turn_deg", 0)):
            # A plan set diagonally in its oriented rectangle (a nave across a square plot): frame it by the
            # bounding box turned by this angle from the oriented rectangle instead.
            first = list(box.exterior.coords)
            angle = atan2(first[1][1] - first[0][1], first[1][0] - first[0][0]) * 180 / pi + turn
            pivot = self.polygon.centroid
            box = rotate(rotate(self.polygon, -angle, origin=pivot).envelope, angle, origin=pivot)
        corners = list(box.exterior.coords)[:4]
        name = _require(params, "front_at", where)
        if name not in frame["anchors"]:
            raise ValueError(f"{where}: unknown anchor '{name}'")
        target = Point(frame["anchors"][name])
        sides = [(corners[i], corners[(i + 1) % 4]) for i in range(4)]
        a, b = min(sides, key=lambda s: Point((s[0][0] + s[1][0]) / 2, (s[0][1] + s[1][1]) / 2).distance(target))
        centre = box.centroid
        mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        length = hypot(centre.x - mx, centre.y - mz)
        self.nx, self.nz = (centre.x - mx) / length, (centre.y - mz) / length  # into the plot
        self.tx, self.tz = -self.nz, self.nx  # to the right of a viewer in the street
        if (b[0] - a[0]) * self.tx + (b[1] - a[1]) * self.tz < 0:
            a, b = b, a
        self.ox, self.oz = a
        self.width, self.depth = hypot(b[0] - a[0], b[1] - a[1]), 2 * length
        self.yaw = atan2(-self.tz, self.tx)
        if params.get("square"):
            # A plan traced a little askew: build on its framing rectangle, so that the side walls stand in the
            # plane of the gables and roof drawn on that rectangle (no sliver of wall top showing between them).
            self.polygon = box
        self.surfaces = _Surfaces()
        yard = frame.get("yard") or {}
        self.grade = yard.get("grade")
        self.ways = [Polygon(ring).buffer(0) for ring in yard.get("ways", [])]
        self.houses = [Polygon(ring).buffer(0) for ring in yard.get("houses", [])]
        self.kerbs = {}
        blocks = params.get("blocks") or []
        self.foliage = {id(blocks[k]): pattern for k, pattern in _foliage(blocks).items()}
        self.pattern = params.get("walls")
        if "walls" in params and self.pattern not in SURFACE_PATTERNS:
            raise ValueError(f"{where}: unknown walls pattern {self.pattern!r}")
        self.ground_pattern = params.get("ground_walls", self.pattern)
        if self.ground_pattern is not None and self.ground_pattern not in SURFACE_PATTERNS:
            raise ValueError(f"{where}: unknown ground_walls pattern {self.ground_pattern!r}")
        colors = _require(params, "colors", where)
        self.wall, self.roof = _require(colors, "wall", where), _require(colors, "roof", where)
        self.trim, self.plinth = colors.get("trim", self.wall), colors.get("plinth", self.wall)
        self.glass, self.door = colors.get("glass", "#39434a"), colors.get("door", "#4a3527")
        self.ground, self.surround = colors.get("ground"), colors.get("surround", self.trim)
        self.chimney, self.rail = colors.get("chimney", "#8b6f5c"), colors.get("rail", "#2e2e2e")
        self.gable, self.stone = colors.get("gable", self.wall), colors.get("stone", "#9a968c")
        self.side, self.frame = colors.get("side"), colors.get("frame", "#f1efe9")
        self.eave = float(_require(params, "eave_m", where))
        # Cut (chamfered) or rounded street corners, common on corner houses: reshape the outline before anything is drawn.
        self.cuts = []
        self.roof_cuts = []   # plan lines the roof must not pass: (point a, point b) per cut or rounded corner
        for corner in params.get("corners") or []:
            size = float(corner.get("size_m", 2.0))
            t = 0.0 if "left" in corner["at"] else self.width
            d = 0.0 if "front" in corner["at"] else self.depth
            st, sd = (1 if t == 0 else -1), (1 if d == 0 else -1)
            if corner.get("kind", "chamfer") == "round":
                square = Polygon([self.xz(t - st, d - sd), self.xz(t + st * size, d - sd), self.xz(t + st * size, d + sd * size),
                                  self.xz(t - st, d + sd * size)])
                disc = Point(self.xz(t + st * size, d + sd * size)).buffer(size, 6)
                self.polygon = self.polygon.difference(square).union(disc.intersection(square).intersection(
                    self.polygon.minimum_rotated_rectangle.buffer(0.01))).buffer(0)
                chord = size * (2 - 2 ** 0.5)   # the 45 degree tangent to the arc
                self.roof_cuts.append((self.xz(t + st * chord, d), self.xz(t, d + sd * chord)))
            else:
                cut = Polygon([self.xz(t - st, d - sd), self.xz(t + st * size, d - sd), self.xz(t - st, d + sd * size)])
                cut = Polygon([self.xz(t - st, d - sd), self.xz(t + st * (size + 1), d - sd), self.xz(t - st, d + sd * (size + 1))])
                self.polygon = self.polygon.difference(cut).buffer(0)
                self.cuts.append((self.xz(t + st * size, d), self.xz(t, d + sd * size), corner))
                self.roof_cuts.append(self.cuts[-1][:2])
        self.body, self.annexes = self.polygon, []
        for annex in params.get("annexes") or []:
            t0, t1, d0, d1 = annex["rect_m"]
            box = Polygon([self.xz(t0, d0), self.xz(t1, d0), self.xz(t1, d1), self.xz(t0, d1)])
            self.annexes.append((self.polygon.intersection(box), annex))
            self.body = self.body.difference(box)

    def xz(self, t, d):
        return (self.ox + self.tx * t + self.nx * d, self.oz + self.tz * t + self.nz * d)

    def p(self, t, d, y):
        x, z = self.xz(t, d)
        return (x, y, z)

    def td(self, point):
        x, z = point[0] - self.ox, point[1] - self.oz
        return (x * self.tx + z * self.tz, x * self.nx + z * self.nz)

    def rise(self, x, z):
        """How much the ground lies above (or below) the level the house stands at."""
        if not self.grade:
            return 0.0
        g = self.grade
        rows = len(g["cm"]) // g["columns"]
        u, v = min(max((x - g["x0"]) / g["step"], 0), g["columns"] - 1.001), min(max((z - g["z0"]) / g["step"], 0), rows - 1.001)
        c, r = int(u), int(v)
        u, v, at = u - c, v - r, r * g["columns"] + c
        cm, below = g["cm"], at + g["columns"]
        return ((cm[at] * (1 - u) + cm[at + 1] * u) * (1 - v) + (cm[below] * (1 - u) + cm[below + 1] * u) * v) / 100

    def kerb(self, t):
        """How far in front of the house its garden can reach at t before it meets a carriageway."""
        if not self.ways:
            return float("inf")
        key = round(t * 2) / 2
        if key not in self.kerbs:
            # Start behind the front line: a house on a corner has a road across its own side garden as well.
            ray = LineString([self.xz(key, 0), self.xz(key, -40)])
            start = Point(self.xz(key, 0))
            hits = [start.distance(way.intersection(ray)) for way in self.ways if way.intersects(ray)]
            self.kerbs[key] = min(hits, default=40.0) - 0.9
        return self.kerbs[key]

    def facing(self, a, b, away_from):
        """The side a-b with its normal pointing away from `away_from`."""
        side = _Side(a, b)
        mx, mz = side.at(0.5)
        if (away_from[0] - mx) * side.nx + (away_from[1] - mz) * side.nz > 0:
            side = _Side(b, a)
        return side

    def front_side(self, t0, t1, d=0.0):
        """A side on the front line facing the street. It starts at t1: a point at t lies `t1 - t` metres along it."""
        return _Side(self.xz(t1, d), self.xz(t0, d))

    def matching_pattern(self, color):
        """Optional blocks and dormers can have a finish of their own."""
        return self.pattern if color.lower() == self.wall.lower() else None

    def box(self, t, d, y0, y1, size_t, size_d, color, *, pattern=None):
        x, z = self.xz(t, d)
        self.model.box((x, (y0 + y1) / 2, z), (size_t, y1 - y0, size_d), color, yaw=self.yaw, pattern=pattern)

    def arch(self, side, along, level, radius, color, offset, *, pattern=None):
        cx, cz = side.at(along / side.length, offset)
        ux, uz = side.dx / side.length, side.dz / side.length
        self.surfaces.face(color, [
            (cx + ux * radius * cos(pi * k / 10), level + radius * sin(pi * k / 10), cz + uz * radius * cos(pi * k / 10))
            for k in range(11)
        ], pattern=pattern)

    def opening(self, side, along, width, sill, height, spec=None, color=None, frame=0.14, offset=0.0, known=False):
        """A window or door on a side, centred `along` metres from its start, with its frame and optional dressing. One that
        comes too close to an end of the side is left out, but a `known` one, which the entry asks for, is moved to fit."""
        spec = spec or {}
        color = color or self.glass
        if along - width / 2 < 0.25 or along + width / 2 > side.length - 0.25:
            if not known or not (place := _fitted(side.length, along, width, 0.28 if spec.get("surround") else frame + 0.02)):
                return
            along, width = place
        f = lambda m: m / side.length  # noqa: E731
        arched = spec.get("arched")
        body = height - width / 2 if arched else height
        trim = self.surround if spec.get("surround") else self.trim
        border = 0.26 if spec.get("surround") else frame
        self.surfaces.wall(side, f(along - width / 2 - border), f(along + width / 2 + border), sill - (0.1 if sill > 0.3 else 0),
                           sill + body + (0 if arched else border), trim, offset + 0.05)
        if arched:
            self.arch(side, along, sill + body, width / 2 + border, trim, offset + 0.05)
        self.surfaces.wall(side, f(along - width / 2), f(along + width / 2), sill, sill + body, color, offset + 0.09)
        if arched:
            self.arch(side, along, sill + body, width / 2, color, offset + 0.09)
        if spec.get("panels"):
            self._leaves(side, along, width, sill, body, color, offset)
        if color == self.glass and spec.get("bars") is True:
            self._casements(side, along, width, sill, body, offset)
        elif color == self.glass and spec.get("bars", True) and width >= 0.8 and body >= 1.2:
            bar = 0.035 / side.length
            if width < 1.9:
                self.surfaces.wall(side, f(along) - bar, f(along) + bar, sill, sill + body, self.frame, offset + 0.11)
            else:
                for k in (-1, 1):
                    self.surfaces.wall(side, f(along + k * width / 6) - bar, f(along + k * width / 6) + bar, sill, sill + body,
                                       self.frame, offset + 0.11)
            self.surfaces.wall(side, f(along - width / 2), f(along + width / 2), sill + body * 0.68, sill + body * 0.68 + 0.07,
                               self.frame, offset + 0.11)
        top = sill + height + border
        if spec.get("pediment"):
            a, b = side.at(f(along - width / 2 - border - 0.1), offset + 0.07), side.at(f(along + width / 2 + border + 0.1), offset + 0.07)
            m = side.at(f(along), offset + 0.07)
            self.surfaces.face(trim, [(a[0], top, a[1]), (b[0], top, b[1]), (m[0], top + width * 0.42, m[1])])
        elif spec.get("lintel"):
            self.surfaces.wall(side, f(along - width / 2 - border - 0.12), f(along + width / 2 + border + 0.12), top, top + 0.18,
                               trim, offset + 0.12)
        if spec.get("apron") and sill > 1.2:
            self.surfaces.wall(side, f(along - width / 2 - border), f(along + width / 2 + border), sill - 0.85, sill - 0.2,
                               trim, offset + 0.05)
        if sill > 0.3 and not spec.get("no_sill"):
            self.surfaces.wall(side, f(along - width / 2 - border - 0.06), f(along + width / 2 + border + 0.06), sill - 0.16,
                               sill - 0.06, self.trim, offset + 0.14)

    def _casements(self, side, along, width, sill, height, offset, frame=None):
        """Bars over a pane: lights of some half a metre, and one level bar at two thirds where it is not too low for one."""
        f = lambda m: (along + m) / side.length  # noqa: E731
        lights = 1 if width < 0.6 else 2 if width < 1.5 else max(3, round(width / 0.65))
        for k in range(1, lights):
            m = (k / lights - 0.5) * width
            self.surfaces.wall(side, f(m - 0.035), f(m + 0.035), sill, sill + height, frame or self.frame, offset + 0.11)
        if height >= 0.7:
            level = sill + height * 0.68
            self.surfaces.wall(side, f(-width / 2), f(width / 2), level, level + 0.06, frame or self.frame, offset + 0.11)

    def _leaves(self, side, along, width, low, height, color, offset):
        """The leaves of a door with two fields each; those of a gate wider than 1.7 m are of upright boards."""
        f = lambda m: (along + m) / side.length  # noqa: E731
        wall, dark, light = self.surfaces.wall, _shade(color, 0.62), _shade(color, 1.22)
        if width > 1.7:
            boards = max(4, 2 * round(width / 0.5))
            for k in range(1, boards):
                m, half = (k / boards - 0.5) * width, 0.025 if 2 * k == boards else 0.012
                wall(side, f(m - half), f(m + half), low, low + height, dark, offset + 0.112)
            return
        leaves = 2 if width >= 1.05 else 1
        if leaves == 2:
            wall(side, f(-0.018), f(0.018), low, low + height, dark, offset + 0.112)
        for k in range(leaves):
            m0, m1 = (k / leaves - 0.5) * width + 0.11, ((k + 1) / leaves - 0.5) * width - 0.11
            for y0, y1 in ((0.08, 0.4), (0.47, 0.92)):
                wall(side, f(m0), f(m1), low + height * y0, low + height * y1, light, offset + 0.112)


def _shade(color, share):
    """A colour darkened or lightened by a factor."""
    return "#" + "".join(f"{min(255, round(int(color[k:k + 2], 16) * share)):02x}" for k in (1, 3, 5))


def _fitted(length, along, width, margin):
    """(along, width) of an opening moved, or narrowed if need be, to stand whole on a wall; None where the wall is too short."""
    room = length - 2 * margin
    if room < max(0.45, width * 0.5):
        return None
    width = min(width, room)
    return min(max(along, margin + width / 2), length - margin - width / 2), width


def _wall_lines(ring):
    """The edges of a closed ring, those that run on in one line joined: a point within a straight wall, such as the corner of
    a neighbour's fence, must not cut the wall in two."""
    points = list(ring)[:-1]
    changed = True
    while changed and len(points) > 3:
        changed = False
        for k, (x, z) in enumerate(points):
            (ax, az), (bx, bz) = points[k - 1], points[(k + 1) % len(points)]
            dx, dz = bx - ax, bz - az
            length = hypot(dx, dz)
            if length > 0.3 and abs(dx * (z - az) - dz * (x - ax)) < 0.03 * length and 0 < (dx * (x - ax) + dz * (z - az)) < length * length:
                del points[k]
                changed = True
                break
    return list(zip(points, points[1:] + points[:1]))


def _edge_class(st, side):
    forward = side.nx * st.nx + side.nz * st.nz
    right = side.nx * st.tx + side.nz * st.tz
    if abs(forward) >= abs(right):
        return "front" if forward < 0 else "back"
    return "right" if right > 0 else "left"


def _bays(spec, default, width):
    bays = spec.get("bays_t_m", default)
    if isinstance(bays, (int, float)):
        bays = [width * (k + 0.5) / int(bays) for k in range(int(bays))]
    return list(bays or [])


def _in_gable(front, t):
    for gable in front.get("gables") or []:
        if gable["t0_m"] <= t <= gable["t1_m"]:
            return gable
    return None


def _walls(st):
    params, surfaces, eave = st.params, st.surfaces, st.eave
    front = params.get("front") or {}
    storeys = params.get("storeys") or []
    blank = set(params.get("blank") or [])
    cornice = params.get("cornice") or {}
    plinth, ground = float(params.get("plinth_m", 0.6)), float(params.get("ground_m", 0))
    doors = front.get("doors") or []
    gate = front.get("gate")
    # (centre, width, top) of the doors and the gate: windows of the ground floor give way to them, those above stay
    taken = [(door["t_m"], door["width_m"], 0.17 * int(door.get("steps", 0)) + door["height_m"]) for door in doors]
    taken += [(gate["t_m"], gate["width_m"], gate["height_m"])] if gate else []
    for piece, annex in st.annexes:
        if float(annex["height_m"]) <= 0:
            continue  # open ground: a slab here would stand out of a slope
        for part in _pieces(piece):
            surfaces.prism(list(part.exterior.coords)[:-1], -SINK_M, float(annex["height_m"]), annex.get("color", st.wall),
                           annex.get("top", st.roof), pattern=st.pattern)
    # A layer that stands out of the wall ends below the eave: the tiles fall there as much as `under_m` says for the cornice, 13 cm out.
    fall = float(cornice.get("under_m", 0)) / 0.13
    edges = []
    for part in _pieces(st.body):
        ring = list(part.exterior.coords)
        surfaces.prism(ring[:-1], -SINK_M, eave, st.wall, st.roof, pattern=st.pattern)
        edges += [(a, b, part) for a, b in _wall_lines(ring)]
    facades = params.get("facades") or {}
    for a, b, part in edges:
        if hypot(b[0] - a[0], b[1] - a[1]) < 0.3:
            continue
        side = _Side(a, b)
        mx, mz = side.at(0.5, 0.2)
        if part.contains(Point(mx, mz)):
            side = _Side(b, a)
        kind = _edge_class(st, side)
        if corner := _cut_corner(st, side):
            _corner_face(st, side, corner, storeys, plinth, ground, cornice)
            continue
        if st.side and kind != "front" and kind not in facades:
            surfaces.wall(side, 0, 1, -SINK_M, eave - 0.02 * fall, st.side, 0.02, pattern=st.pattern)
        elif kind in facades and facades[kind].get("color"):
            surfaces.wall(side, 0, 1, -SINK_M, eave - 0.02 * fall, facades[kind]["color"], 0.02, pattern=st.pattern)
        if kind == "front" or kind in facades:
            _rustication(st, side)
        if ground and st.ground and (kind == "front" or kind in facades or not st.side):
            surfaces.wall(side, 0, 1, 0, min(ground, eave - 0.03 * fall), st.ground, 0.03, pattern=st.ground_pattern)
        surfaces.wall(side, 0, 1, -SINK_M, plinth, st.plinth, 0.06)
        plain = (facades.get(kind) or {}).get("plain")
        band = float(cornice.get("height_m", 0.4))
        under = float(cornice.get("under_m", 0))
        if not plain:
            surfaces.wall(side, 0, 1, eave - band - under, eave - under, st.trim, 0.13)
        if cornice.get("dentils") and kind not in blank and not plain:
            for k in range(int(side.length / 0.7)):
                f0 = (0.2 + k * 0.7) / side.length
                surfaces.wall(side, f0, f0 + 0.32 / side.length, eave - band - under - 0.24, eave - band - under, st.trim, 0.1)
        for level in [] if plain else params.get("string_courses_m") or []:
            surfaces.wall(side, 0, 1, level - 0.12, level + 0.12, st.trim, 0.1)
        if kind in blank:
            continue
        t_a, t_b = st.td(side.a)[0], st.td(side.b)[0]
        for index, storey in enumerate(storeys):
            width, height, sill = storey["width_m"], storey["height_m"], storey["sill_m"]
            if kind == "front":
                for t in _bays(storey, front.get("bays_t_m", front.get("bays")), st.width):
                    if any(abs(t - at) < (w + width) / 2 + 0.15 and sill < top - 0.1 for at, w, top in taken):
                        continue
                    if not min(t_a, t_b) < t < max(t_a, t_b):
                        continue
                    risalit = _in_gable(front, t)
                    if risalit and risalit.get("projection_m"):
                        continue  # drawn on the risalit's own face
                    st.opening(side, abs(t - t_a), width, sill, height, storey, known=True)
            elif kind in facades:
                facade = facades[kind]
                own = (facade.get("storeys") or storeys)[index] if index < len(facade.get("storeys") or storeys) else storey
                for m in _bays(dict(bays_t_m=facade.get("bays_m", facade.get("bays"))), None, _facade_length(st, kind)):
                    if index == 0 and any(abs(m - door["t_m"]) < (door["width_m"] + own["width_m"]) / 2 + 0.15
                                          for door in facade.get("doors") or []):
                        continue
                    if (along := _on_facade(st, side, kind, m)) is not None:
                        st.opening(side, along, own["width_m"], own["sill_m"], own["height_m"], own, known=True)
            elif side.length >= 2.6 and "quiet_sides" not in params:
                count = max(1, round(side.length / float(params.get("bay_m", 3.2))))
                plain = dict(storey, surround=False, pediment=False, apron=False)
                for k in range(count):
                    st.opening(side, side.length * (k + 0.5) / count, min(width, 1.3), sill, min(height, 2.0), plain)
        if params.get("quiet_sides") and kind != "front" and kind not in facades:
            _quiet_side(st, side, kind, params["quiet_sides"], plinth)
        if kind in facades and kind != "front":
            for item in facades[kind].get("openings") or []:
                if item["sill_m"] + item["height_m"] <= eave and (along := _on_facade(st, side, kind, item["at_m"])) is not None:
                    _seen_opening(st, side, along, item)
            for door in facades[kind].get("doors") or []:
                if (along := _on_facade(st, side, kind, door["t_m"])) is not None:
                    _door(st, side, along, door, 0.0, known=True)
            for balcony in facades[kind].get("balconies") or []:
                if (along := _on_facade(st, side, kind, balcony["t_m"])) is not None:
                    _balcony(st, side, along, balcony, 0.0)
            for parapet in facades[kind].get("parapets") or []:
                m0, m1 = _on_facade(st, side, kind, parapet["t0_m"]), _on_facade(st, side, kind, parapet["t1_m"])
                if m0 is None or m1 is None:
                    continue
                high, color = float(parapet["height_m"]), parapet.get("color", st.wall)
                x, z = side.at((m0 + m1) / 2 / side.length, -0.15)
                st.model.box((x, eave + high / 2, z), (abs(m1 - m0), high, 0.35), color, yaw=side.yaw,
                             pattern=st.matching_pattern(color))
                st.model.box((x, eave + high + 0.06, z), (abs(m1 - m0) + 0.2, 0.12, 0.5), st.trim, yaw=side.yaw)
                for m in (min(m0, m1) + 0.3, max(m0, m1) - 0.3) if parapet.get("urns", True) else ():
                    x, z = side.at(m / side.length, -0.15)
                    st.model.box((x, eave + high + 0.22, z), (0.5, 0.45, 0.5), color, yaw=side.yaw)
                    st.model.sphere((x, eave + high + 0.85, z), (0.55, 0.8, 0.55), st.trim, sides=8)
        if kind == "front":
            for door in doors:
                if min(t_a, t_b) < door["t_m"] < max(t_a, t_b) and not (_in_gable(front, door["t_m"]) or {}).get("projection_m"):
                    _door(st, side, abs(door["t_m"] - t_a), door, 0.0, known=True)
            if gate and min(t_a, t_b) < gate["t_m"] < max(t_a, t_b):
                st.opening(side, abs(gate["t_m"] - t_a), gate["width_m"], 0.0, gate["height_m"], dict(arched=True, no_sill=True, panels=gate.get("panels")),
                           color=gate.get("color", "#1d1d1d"), known=True)
            pilasters = params.get("pilasters")
            for t in (pilasters or {}).get("at_t_m", []):
                if min(t_a, t_b) - 0.01 <= t <= max(t_a, t_b) + 0.01:
                    half = pilasters.get("width_m", 0.7) / 2 / side.length
                    centre = min(max(abs(t - t_a) / side.length, half), 1 - half)
                    surfaces.wall(side, centre - half, centre + half, float(pilasters.get("from_m", 0)), eave - band,
                                  pilasters.get("color", st.trim), 0.08)


def _free(st, side, along, width, low, high, reach=1.5):
    """Whether an opening would look out: no neighbour before it and none of the house's own blocks over it."""
    out = Point(side.at(along / side.length, reach * 0.6))
    if any(house.distance(out) < reach * 0.6 for house in st.houses):
        return False
    (ta, da), (tb, db) = (st.td(side.at((along + s * width / 2) / side.length, 0.1)) for s in (-1, 1))
    (tc, dc), (te, de) = (st.td(side.at((along + s * width / 2) / side.length, 0.45)) for s in (-1, 1))
    t0, t1, d0, d1 = min(ta, tb, tc, te), max(ta, tb, tc, te), min(da, db, dc, de), max(da, db, dc, de)
    for block in st.params.get("blocks") or []:
        a, b, c, d = block["rect_m"]
        if block.get("shape") in ("bush", "cone"):
            continue
        if a < t1 and b > t0 and c < d1 and d > d0 and block["from_m"] < high and block["to_m"] > low:
            return False
    for piece, annex in st.annexes:
        if low < float(annex["height_m"]) + 0.3 and piece.distance(Point(side.at(along / side.length, 0.3))) < width / 2:
            return False
    return True


def _plain_window(st, side, along, width, sill, height, spec, offset=0.0, seen=False):
    """A window in the manner of the front: its storey's own dressings, or a flat frame with a bar when it has none.
    One that was `seen` is drawn where it is; an invented one gives way to whatever else stands there."""
    if not seen and (along - width / 2 < 0.35 or along + width / 2 > side.length - 0.35
                     or not _free(st, side, along, width, sill, sill + height)):
        return
    if "frame" not in spec:
        st.opening(side, along, width, sill, height, spec, offset=offset, known=seen)
        return
    f = lambda m: (along + m) / side.length  # noqa: E731
    wall = st.surfaces.wall
    wall(side, f(-width / 2 - 0.07), f(width / 2 + 0.07), sill - 0.07, sill + height + 0.07, spec["frame"], offset + 0.07)
    wall(side, f(-width / 2), f(width / 2), sill, sill + height,
         spec.get("color", (st.params["colors"].get("panes") or [st.glass])[0]), offset + 0.1)
    if "color" in spec:
        return
    if spec.get("bars") is True:
        st._casements(side, along, width, sill, height, offset + 0.01, spec["frame"])
    elif width > 1.15 and height > 0.8:
        wall(side, f(width * 0.14 - 0.035), f(width * 0.14 + 0.035), sill, sill + height, spec["frame"], offset + 0.12)
    if sill > 0.5:
        x, z = side.at(f(0), offset + 0.1)
        st.model.box((x, sill - 0.12, z), (width + 0.3, 0.06, 0.2), st.trim, yaw=side.yaw)


def _seen_opening(st, side, along, item):
    """One opening of a dressed side: a window, a door down to its steps, or (`blind`) a walled-up frame."""
    spec = {k: v for k, v in item.items() if k not in ("at_m", "width_m", "sill_m", "height_m", "blind", "steps")}
    if item.get("blind"):
        spec["color"] = st.side or st.wall
    if "frame" not in spec and "color" in spec:
        color = spec.pop("color")
        st.opening(side, along, item["width_m"], item["sill_m"], item["height_m"], dict(spec, no_sill=item["sill_m"] < 0.9), color=color, known=True)
    else:
        _plain_window(st, side, along, item["width_m"], item["sill_m"], item["height_m"], spec, seen=True)
    for k in range(int(item.get("steps", 0))):
        top = item["sill_m"] * (1 - k / item["steps"])
        x, z = side.at(along / side.length, 0.15 + (k + 0.5) * 0.3)
        st.model.box((x, (top - SINK_M) / 2, z), (item["width_m"] + 0.7, top + SINK_M, 0.3), st.stone, yaw=side.yaw)


def _seen_gables(st):
    """Openings of a dressed side that lie above the eave, in the gable wall."""
    rect = {"left": ((0, 0), (0, st.depth)), "right": ((st.width, 0), (st.width, st.depth)), "back": ((0, st.depth), (st.width, st.depth))}
    for kind, facade in (st.params.get("facades") or {}).items():
        for item in facade.get("openings") or []:
            if kind not in rect or item["sill_m"] + item["height_m"] <= st.eave:
                continue
            a, b = rect[kind]
            side = st.facing(st.xz(*a), st.xz(*b), st.xz(st.width / 2, st.depth / 2))
            if (along := _on_facade(st, side, kind, item["at_m"])) is not None:
                _seen_opening(st, side, along, item)


def _quiet_side(st, side, kind, quiet, plinth):
    """One wall the street does not see. The same house always gets the same wall."""
    length, eave = side.length, st.eave
    if length < 2.4:
        return
    seed = int(quiet.get("seed", 0)) + {"left": 0, "right": 3, "back": 5}[kind]
    door_side = "left" if int(quiet.get("seed", 0)) % 2 else "right"
    levels = [level for level in quiet.get("levels") or [] if level["sill_m"] + level["height_m"] < eave - 0.15]
    slots = {1: [(0.5, 0.36, 0.62)[seed % 3]], 2: [(0.27, 0.74), (0.22, 0.66), (0.33, 0.78)][seed % 3],
             3: [(0.17, 0.5, 0.82), (0.2, 0.46, 0.8)][seed % 2], 4: [0.12, 0.37, 0.63, 0.88]}[
                 1 if length < 4.6 else 2 if length < 9.5 else 3 if length < 14 else 4]
    entrance = None
    if quiet.get("door") and kind == door_side and length >= 4.6:
        entrance = min(slots, key=lambda s: abs(s - 0.55))
        if _free(st, side, entrance * length, 1.3, 0.2, 2.6, reach=2.4):
            steps = min(6, max(1, round(plinth / 0.17)))
            along = entrance * length
            _door(st, side, along, dict(width_m=0.95, height_m=2.05, steps=steps), 0.0)
            x, z = side.at(entrance, 0.55)
            st.model.box((x, 0.17 * steps + 2.45, z), (1.7, 0.1, 1.1), st.roof, yaw=side.yaw)
        else:
            entrance = None
    for at in slots:
        # A bathroom or a pantry needs less of a window than a room does: one stack of small ones to a wall.
        small = len(slots) > 1 and at == slots[seed % len(slots)] and at != entrance
        for n, level in enumerate(levels):
            width, height, sill = min(level["width_m"], 1.5), min(level["height_m"], 1.7), level["sill_m"]
            if at == entrance:
                if n == 0:
                    continue
                if quiet.get("stairs"):  # the landing lies half a floor below the rooms
                    width, height, sill = 0.8, min(height, 1.2), sill - 1.1
            elif small:
                sill, width = sill + height * 0.35, min(width, 0.75)
                height *= 0.65
            _plain_window(st, side, at * length, width, sill, height, level)
        if quiet.get("small_m") and at != entrance:
            low, high = quiet["small_m"]
            if low + high < eave:
                _plain_window(st, side, at * length, 0.6, low, high, dict(frame=quiet.get("frame", st.frame)))
        if quiet.get("cellar_m") and at != entrance:
            low, high = quiet["cellar_m"]
            _plain_window(st, side, at * length, 0.75, low, high, dict(frame=quiet.get("frame", st.frame)))


def _quiet_gables(st, quiet):
    """An attic window in each gable end away from the street, two where the gable is wide."""
    facades, blank = st.params.get("facades") or {}, set(st.params.get("blank") or [])
    level = next(iter(quiet.get("levels") or []), None)
    for part in (st.params.get("roof") or {}).get("parts") or []:
        if part.get("kind") not in ("gable", "half_hip") or not part.get("ridge_m"):
            continue
        t0, t1, d0, d1 = part.get("rect_m", (0.0, st.width, 0.0, st.depth))
        eave, parallel = float(part.get("eave_m", st.eave)), part.get("ridge", "parallel") == "parallel"
        rise, half = part["ridge_m"] - eave, ((d1 - d0) if parallel else (t1 - t0)) / 2
        if part["kind"] == "half_hip":
            rise *= float(part.get("hip_from", 0.55)) + 0.25
        if rise < 2.0:
            continue
        ends = (("left", (t0, d0), (t0, d1)), ("right", (t1, d0), (t1, d1))) if parallel else (("back", (t0, d1), (t1, d1)),)
        for kind, a, b in ends:
            if kind in facades or kind in blank:
                continue
            side = st.facing(st.xz(*a), st.xz(*b), st.xz((t0 + t1) / 2, (d0 + d1) / 2))
            height, sill = min(1.25, rise * 0.36), eave + max(0.35, rise * 0.16)
            room = half * (1 - (sill + height - eave + 0.35) / (part["ridge_m"] - eave))
            if room < 0.5:
                continue
            spec = dict(level or {}, frame=quiet["frame"]) if "frame" in quiet else dict(level or {}, pediment=False, apron=False)
            for at, width in ((-room * 0.5, 0.9), (room * 0.5, 0.9)) if room > 2.1 else ((0, min(1.1, room * 1.3)),):
                _plain_window(st, side, side.length / 2 + at, width, sill, height, spec)


def _pieces(geometry):
    if geometry.is_empty:
        return []
    return [g for g in getattr(geometry, "geoms", [geometry]) if g.geom_type == "Polygon" and g.area > 0.5]


def _cut_corner(st, side):
    """The corner spec whose cut line this edge lies on, if any."""
    mx, mz = side.at(0.5)
    for a, b, corner in st.cuts:
        length = hypot(b[0] - a[0], b[1] - a[1])
        off = abs((b[0] - a[0]) * (mz - a[1]) - (b[1] - a[1]) * (mx - a[0])) / length
        if off < 0.05 and abs(side.dx * (b[1] - a[1]) - side.dz * (b[0] - a[0])) < 0.05 * side.length * length:
            return corner
    return None


def _corner_face(st, side, corner, storeys, plinth, ground, cornice):
    """A cut corner dressed as its own little facade; metres run from its left end as seen from outside."""
    surfaces, eave = st.surfaces, st.eave
    left = lambda m: m if side.dx * side.nz - side.dz * side.nx > 0 else side.length - m  # noqa: E731
    if ground and st.ground:
        surfaces.wall(side, 0, 1, 0, ground, st.ground, 0.03, pattern=st.ground_pattern)
    surfaces.wall(side, 0, 1, -SINK_M, plinth, st.plinth, 0.06)
    band = float(cornice.get("height_m", 0.4))
    surfaces.wall(side, 0, 1, eave - band, eave, st.trim, 0.13)
    _rustication(st, side)
    for level in st.params.get("string_courses_m") or []:
        surfaces.wall(side, 0, 1, level - 0.12, level + 0.12, st.trim, 0.1)
    doors = corner.get("doors") or []
    for index, storey in enumerate(corner.get("storeys") or storeys):
        for m in _bays(dict(bays_t_m=corner.get("bays_m", corner.get("bays"))), None, side.length):
            if index == 0 and any(abs(m - door["t_m"]) < (door["width_m"] + storey["width_m"]) / 2 + 0.15 for door in doors):
                continue
            st.opening(side, left(m), storey["width_m"], storey["sill_m"], storey["height_m"], storey)
    for door in doors:
        _door(st, side, left(door["t_m"]), door, 0.0)
    for balcony in corner.get("balconies") or []:
        _balcony(st, side, left(balcony["t_m"]), balcony, 0.0)
    if attic := corner.get("attic"):
        m0, m1 = attic.get("m0_m", 0.3), attic.get("m1_m", side.length - 0.3)
        high, mid, half = float(attic["height_m"]), left((m0 + m1) / 2), abs(m1 - m0) / 2
        x, z = side.at(mid / side.length, -0.2)
        st.model.box((x, eave + high / 2, z), (2 * half, high, 0.4), st.wall, yaw=side.yaw, pattern=st.pattern)
        st.model.box((x, eave + high + 0.06, z), (2 * half + 0.2, 0.12, 0.55), st.trim, yaw=side.yaw)
        if attic.get("kind") == "arched":
            st.arch(side, mid, eave + high, half * 0.62, st.wall, 0.0, pattern=st.pattern)
            st.arch(side, mid, eave + high, half * 0.62 - 0.25, st.trim, 0.03)
        for m in (min(left(m0), left(m1)) + 0.25, max(left(m0), left(m1)) - 0.25) if attic.get("balls", True) else ():
            x, z = side.at(m / side.length, -0.2)
            st.model.sphere((x, eave + high + 0.42, z), (0.5, 0.5, 0.5), st.trim, sides=8)


def _facade_length(st, kind):
    return st.width if kind == "back" else st.depth


def _on_facade(st, side, kind, metres):
    """Metres from the side's start for a point `metres` from the facade's left end as seen from outside, or None when
    that point is not on this edge (a facade can be several edges, e.g. beside a rounded corner)."""
    def along(point):
        t, d = st.td(point)
        return {"right": d, "left": st.depth - d, "back": st.width - t}[kind]

    a, b = along(side.a), along(side.b)
    if abs(b - a) < 0.5:
        return None
    f = (metres - a) / (b - a)
    return f * side.length if 0.01 < f < 0.99 else None


def _balcony(st, side, along, balcony, offset):
    """A slab on the wall with an open railing: top and bottom rails and thin posts."""
    width, level, deep = balcony["width_m"], float(balcony["level_m"]), float(balcony.get("depth_m", 1.0))
    f = along / side.length
    x, z = side.at(f, offset + deep / 2)
    st.model.box((x, level - 0.09, z), (width, 0.18, deep), st.trim, yaw=side.yaw)
    runs = [(f, offset + deep - 0.03, width, 0.05)]
    runs += [(f + sign * (width / 2 - 0.03) / side.length, offset + deep / 2, 0.05, deep) for sign in (-1, 1)]
    for at, out, along_size, deep_size in runs:
        x, z = side.at(at, out)
        for y in (level + 0.08, level + 0.95):
            st.model.box((x, y, z), (along_size, 0.06, deep_size), st.rail, yaw=side.yaw)
    posts = max(2, round(width / 0.35))
    for k in range(posts + 1):
        x, z = side.at(f + (k / posts - 0.5) * (width - 0.06) / side.length, offset + deep - 0.03)
        st.model.box((x, level + 0.5, z), (0.04, 0.9, 0.04), st.rail, yaw=side.yaw)


def _door(st, side, along, door, offset, known=False):
    width, height = door["width_m"], door["height_m"]
    if known and (place := _fitted(side.length, along, width, 0.16)):
        along, width = place
    rise = 0.17 * int(door.get("steps", 0))
    st.opening(side, along, width, rise, height, dict(arched=door.get("arched"), no_sill=True, panels=door.get("panels")), color=door.get("color", st.door),
               offset=offset, known=known)
    for k in range(int(door.get("steps", 0))):
        x, z = side.at(along / side.length, offset + 0.15 + (k + 0.5) * 0.3)
        top = rise - k * 0.17
        if top < 0.3:
            break  # the lowest treads would lie in the pavement, which is drawn slightly above the model's base
        st.model.box((x, (top - SINK_M) / 2, z), (width + 0.9 + 0.3 * k, top + SINK_M, 0.3), st.stone, yaw=side.yaw)


def _roof_part(st, part, index):
    """One pitched roof over a rectangle of the street frame. Returns its geometry for dormers and front gables."""
    roof = st.params.get("roof") or {}
    color = part.get("color", roof.get("color", st.roof))
    t0, t1, d0, d1 = part.get("rect_m", (0.0, st.width, 0.0, st.depth))
    eave, kind = float(part.get("eave_m", st.eave)), part.get("kind", "gable")
    if kind == "flat":
        return dict(kind=kind, eave=eave, ridge=eave, half=1.0, slope=0.0, rect=(t0, t1, d0, d1), parallel=True)
    ridge = float(_require(part, "ridge_m", st.where))
    parallel = part.get("ridge", "parallel") == "parallel"
    l0, l1, a0, a1 = (t0, t1, d0, d1) if parallel else (d0, d1, t0, t1)
    half, centre = (a1 - a0) / 2, (a0 + a1) / 2
    slope = (ridge - eave) / half
    over = float(part.get("overhang_m", roof.get("overhang_m", 0.35)))
    near, far = part.get("verge_m", (0.25, 0.25)) if not isinstance(part.get("verge_m"), (int, float)) else [part["verge_m"]] * 2
    edge, low = half + over, eave - over * slope

    def at(along, across, y):
        return st.p(along, centre + across, y) if parallel else st.p(centre + across, along, y)

    draw = st.surfaces.face
    if part.get("plan_m"):   # the part stands on a plan of its own, inside the outline
        st = copy(st)
        st.body = Polygon([st.xz(float(t), float(d)) for t, d in part["plan_m"]]).buffer(0)
        st.eave = float(part.get("from_m", st.eave))
    if on_walls := part.get("on_walls"):
        draw = _outline_clipped(st, draw, over, on_walls if isinstance(on_walls, list) else [])
    face = _corner_clipped(st, draw, slope, low, over, color)
    wall, pattern = part.get("gable", st.gable), part["pattern"] if "pattern" in part else None if "gable" in part else st.pattern
    blank = set(st.params.get("blank") or [])
    ends = (("left", "right") if parallel else ("front", "back"))
    if kind == "gable":
        for sign in (-1, 1):
            face(color, [at(l0 - near, sign * edge, low), at(l1 + far, sign * edge, low), at(l1 + far, 0, ridge),
                         at(l0 - near, 0, ridge)])
        for along in (l0, l1):
            if not on_walls:
                face(wall, [at(along, -half, eave), at(along, half, eave), at(along, 0, ridge)], pattern=pattern)
    elif kind == "hip":
        inset = min(half, (l1 - l0) / 2)
        for sign in (-1, 1):
            face(color, [at(l0 - over, sign * edge, low), at(l1 + over, sign * edge, low), at(l1 - inset, 0, ridge),
                         at(l0 + inset, 0, ridge)])
        face(color, [at(l0 - over, -edge, low), at(l0 - over, edge, low), at(l0 + inset, 0, ridge)])
        face(color, [at(l1 + over, -edge, low), at(l1 + over, edge, low), at(l1 - inset, 0, ridge)])
    elif kind == "half_hip":
        share = float(part.get("hip_from", 0.55))
        level, narrow = eave + share * (ridge - eave), half * (1 - share)
        inset = narrow * 0.9
        for sign in (-1, 1):
            face(color, [at(l0 - near, sign * edge, low), at(l1 + far, sign * edge, low), at(l1 + far, sign * narrow, level),
                         at(l1 - inset, 0, ridge), at(l0 + inset, 0, ridge), at(l0 - near, sign * narrow, level)])
        for along, tip, out in ((l0, l0 + inset, l0 - near), (l1, l1 - inset, l1 + far)):
            face(color, [at(out, -narrow, level), at(out, narrow, level), at(tip, 0, ridge)])
            if not on_walls:
                face(wall, [at(along, -half, eave), at(along, half, eave), at(along, narrow, level),
                                at(along, -narrow, level)], pattern=pattern)
    elif kind == "barrel":
        # An arc through both eaves and the crown, in flat strips; the sheet ends at the eaves' overhang on the arc's tangent.
        rise, count = ridge - eave, 14
        radius = (half * half + rise * rise) / (2 * rise)
        turn = atan2(half, radius - rise)
        arc = [(radius * sin(turn * (2 * k / count - 1)), ridge - radius * (1 - cos(turn * (2 * k / count - 1)))) for k in range(count + 1)]
        tail = (over * cos(turn), -over * sin(turn))
        sheet = [(arc[0][0] - tail[0], arc[0][1] + tail[1]), *arc, (arc[-1][0] + tail[0], arc[-1][1] + tail[1])]
        for (u0, y0), (u1, y1) in zip(sheet, sheet[1:]):
            face(color, [at(l0 - near, u0, y0), at(l1 + far, u0, y0), at(l1 + far, u1, y1), at(l0 - near, u1, y1)])
        for along in (l0, l1):
            for (u0, y0), (u1, y1) in zip(arc, arc[1:]):
                points = [at(along, u0, eave), at(along, u1, eave), at(along, u1, y1), at(along, u0, y0)]
                face(wall, [p for p, y in zip(points, (None, None, y1, y0)) if y is None or y - eave > 1e-6], pattern=pattern)
    else:
        raise ValueError(f"{st.where}: unknown roof kind '{kind}'")
    face.close()
    if on_walls:
        share = float(part.get("hip_from", 0.55)) if kind == "half_hip" else 1.0
        _walls_to_roof(st, kind, (l0, l1, a0, a1), parallel, eave, ridge, wall, pattern, share)
    if (windows := part.get("gable_windows")) and kind in ("gable", "half_hip"):
        count, width = int(windows.get("count", 2)), windows["width_m"]
        gap = float(windows.get("spacing_m", width * 2.2))
        for end, along, inner in zip(ends, (l0, l1), (l0 + 1, l1 - 1)):
            if end in blank:
                continue
            a, b = at(along, -half, 0), at(along, half, 0)
            c = at(inner, 0, 0)
            side = st.facing((a[0], a[2]), (b[0], b[2]), (c[0], c[2]))
            for k in range(count):
                st.opening(side, half + (k - (count - 1) / 2) * gap, width, windows["sill_m"], windows["height_m"], windows)
    return dict(kind=kind, eave=eave, ridge=ridge, half=half, slope=slope, rect=(t0, t1, d0, d1), parallel=parallel,
                color=color)


def _outline_clipped(st, face, over, kept):
    """Wrap `face` so roof surfaces end `over` beyond the mapped outline instead of filling the whole rectangle. The
    rectangles in `kept` stay under the roof: a deep porch, a balcony between two wings."""
    room = unary_union([st.body.buffer(over, join_style="mitre"), *(
        Polygon([st.xz(t0, d0), st.xz(t1, d0), st.xz(t1, d1), st.xz(t0, d1)]).buffer(over + 0.05, join_style="mitre")
        for t0, t1, d0, d1 in kept)])

    def clipped(tint, points, *, pattern=None):
        # A ridge shrunk to a point leaves two corners a rounding error apart, which would tie the plan into a knot.
        points = [q for q, before in zip(points, [points[-1], *points]) if hypot(q[0] - before[0], q[2] - before[2]) > 1e-6]
        plan = Polygon([(x, z) for x, _, z in points])
        if room.covers(plan):
            face(tint, points, pattern=pattern)
            return
        (ax, ay, az), (bx, by, bz), (cx, cy, cz) = max(
            ((points[0], points[k], points[k + 1]) for k in range(1, len(points) - 1)),
            key=lambda c: abs((c[1][0] - c[0][0]) * (c[2][2] - c[0][2]) - (c[2][0] - c[0][0]) * (c[1][2] - c[0][2])))
        area = (bx - ax) * (cz - az) - (cx - ax) * (bz - az)

        def lifted(x, z):
            u, v = ((x - ax) * (cz - az) - (cx - ax) * (z - az)) / area, ((bx - ax) * (z - az) - (x - ax) * (bz - az)) / area
            return (x, ay + u * (by - ay) + v * (cy - ay), z)

        for piece in _pieces(plan.intersection(room)):
            for triangle in constrained_delaunay_triangles(piece).geoms:
                face(tint, [lifted(x, z) for x, z in triangle.exterior.coords[:-1]], pattern=pattern)

    return clipped


def _walls_to_roof(st, kind, spread, parallel, eave, ridge, gable, pattern, share=1.0):
    """Carry the walls of the outline up to a roof that is cut at it (`on_walls`): gables stand on the walls they belong
    to, and a wall set back from the edge of the rectangle meets the slope higher than the eave."""
    l0, l1, a0, a1 = spread
    half, centre, slope = (a1 - a0) / 2, (a0 + a1) / 2, (ridge - eave) / ((a1 - a0) / 2)
    base = min(eave, st.eave)   # the top of the walls below: this part of the roof may start higher than they end

    def height(point):
        t, d = st.td(point)
        along, across = (t, d) if parallel else (d, t)
        room = half - abs(across - centre)
        if kind == "hip":
            room = min(room, along - l0, l1 - along)
        if kind == "half_hip":   # the clipped end rises from `share` of the height to the ridge over `inset`
            room = min(room, half * share + max(0.0, min(along - l0, l1 - along)) / 0.9)
        return eave + slope * room

    ground = Polygon([st.xz(*(point if parallel else point[::-1])) for point in ((l0, a0), (l1, a0), (l1, a1), (l0, a1))]).buffer(0.05, join_style=2)
    facades = st.params.get("facades") or {}
    if kind in ("gable", "half_hip"):   # an end over the house itself, above a lower part of it
        for along in (l0, l1):
            line = LineString([st.xz(along, a0), st.xz(along, a1)] if parallel else [st.xz(a0, along), st.xz(a1, along)])
            for piece in getattr(line.intersection(st.body.buffer(-0.35)), "geoms", [line.intersection(st.body.buffer(-0.35))]):
                if piece.length < 0.1:
                    continue
                a, b = piece.coords[0], piece.coords[-1]
                u, v = (st.td(point)[1 if parallel else 0] - centre for point in (a, b))
                bends = [0.0] if kind == "gable" else [-half * (1 - share), half * (1 - share)]
                bends = [w for w in (bends if u < v else bends[::-1]) if min(u, v) < w < max(u, v)]
                tops = [a, *((p.x, p.y) for p in (line.interpolate(half + w) for w in bends)), b]
                st.surfaces.face(gable, [(a[0], base, a[1]), (b[0], base, b[1]), *((x, height((x, z)), z) for x, z in tops[::-1])], pattern=pattern)
    for part in _pieces(st.body):
        for a, b in _wall_lines(list(part.exterior.coords)):
            length = hypot(b[0] - a[0], b[1] - a[1])
            inner = [st.td(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))]
            along, across = (inner[0] if parallel else inner[0][::-1])
            if length < 0.05:
                continue
            if not (l0 - 0.6 < along < l1 + 0.6 and a0 - 0.6 < across < a1 + 0.6):
                # A long wall whose middle lies outside this part still carries it where it runs under it.
                under = LineString([a, b]).intersection(ground)
                if under.geom_type != "LineString" or under.length < 0.5:
                    continue
                (a, b), length = under.coords, under.length
            side = _Side(a, b)
            if part.contains(Point(side.at(0.5, 0.02))):
                side = _Side(b, a)
            across_ridge = _edge_class(st, side) in (("left", "right") if parallel else ("front", "back"))
            facing = _edge_class(st, side)
            tint = gable if across_ridge else facades.get(facing, {}).get("color") or (st.side if st.side and facing != "front" and facing not in facades else st.wall)
            # Flush with the wall below, whose side faces stand a little proud: no slit along the eave.
            proud = 0.02 if (st.side and facing != "front" and facing not in facades) or facades.get(facing, {}).get("color") else 0.0
            (x, z), (ox, oz) = side.at(0.5), side.at(0.5, proud)
            # The height along the wall is made of straight pieces: they meet where the wall passes under a ridge or a hip.
            count = max(1, int(length / 0.05))
            line = [height((a[0] + (b[0] - a[0]) * k / count, a[1] + (b[1] - a[1]) * k / count)) for k in range(count + 1)]
            bends = [0] + [k for k in range(1, count) if abs(line[k + 1] - 2 * line[k] + line[k - 1]) > 1e-4] + [count]
            for k, n in zip(bends, bends[1:]):
                tops = [(k / count, line[k]), (n / count, line[n])]
                if max(tops[0][1], tops[1][1]) < base + 0.03:
                    continue
                if (tops[0][1] < base) != (tops[1][1] < base):   # the wall leaves the roof: only what stands above the walls
                    f = (base - tops[0][1]) / (tops[1][1] - tops[0][1])
                    cut = (tops[0][0] + f * (tops[1][0] - tops[0][0]), base)
                    tops = [cut, tops[1]] if tops[0][1] < base else [tops[0], cut]
                at = [(a[0] + (b[0] - a[0]) * f + ox - x, a[1] + (b[1] - a[1]) * f + oz - z, y) for f, y in tops]
                if proud:   # the roof falls outwards: the top of a face before the wall goes down with it, or it would come through the tiles
                    at = [(px, pz, max(base, min(y, height((px, pz))))) for px, pz, y in at]
                points = [(at[0][0], base, at[0][1]), (at[1][0], base, at[1][1]), (at[1][0], at[1][2], at[1][1]), (at[0][0], at[0][2], at[0][1])]
                points = [p for i, p in enumerate(points) if i < 2 or p[1] - base > 1e-6]
                if len(points) >= 3:
                    st.surfaces.face(tint, points, pattern=pattern if across_ridge else st.pattern)


def _corner_clipped(st, face, slope, low, over, color):
    """Wrap `face` so roof surfaces stop at cut or rounded corners: each corner clips them with a plane that rises from
    its own eave line at the roof's slope, and `close()` fills that plane in as a small hip."""
    centre = st.polygon.centroid
    planes = []
    for a, b in st.roof_cuts:
        length = hypot(b[0] - a[0], b[1] - a[1])
        nx, nz = -(b[1] - a[1]) / length, (b[0] - a[0]) / length
        if nx * (centre.x - a[0]) + nz * (centre.y - a[1]) < 0:
            nx, nz = -nx, -nz
        planes.append((a, nx, nz, []))

    def clipped(tint, points, *, pattern=None):
        for a, nx, nz, cut in planes:
            # Positive inside: the height the hip plane has above this point.
            side = [low + slope * ((x - a[0]) * nx + (z - a[1]) * nz + over) - y for x, y, z in points]
            if min(side) >= -1e-6:
                continue
            kept = []
            for i, point in enumerate(points):
                j = (i + 1) % len(points)
                if side[i] >= 0:
                    kept.append(point)
                if (side[i] >= 0) != (side[j] >= 0):
                    f = side[i] / (side[i] - side[j])
                    kept.append(tuple(point[k] + f * (points[j][k] - point[k]) for k in range(3)))
                    cut.append(kept[-1])
            points = kept
            if len(points) < 3:
                return
        face(tint, points, pattern=pattern)

    def close():
        for _, _, _, cut in planes:
            unique = []
            for point in cut:
                if all(hypot(point[0] - q[0], point[2] - q[2]) + abs(point[1] - q[1]) > 0.02 for q in unique):
                    unique.append(point)
            if len(unique) >= 3:
                cx, cz = sum(q[0] for q in unique) / len(unique), sum(q[2] for q in unique) / len(unique)
                face(color, sorted(unique, key=lambda q: atan2(q[2] - cz, q[0] - cx)))

    clipped.close = close
    return clipped


def _dormers(st, parts):
    roof = st.params.get("roof") or {}
    for dormer in roof.get("dormers") or []:
        part = parts[int(dormer.get("part", 0))]
        if not part["parallel"] or part["slope"] <= 0:
            raise ValueError(f"{st.where}: dormers need a roof part with its ridge parallel to the front")
        t0, t1, d0, d1 = part["rect"]
        back = dormer.get("side", "front") == "back"
        sign, line = (-1, d1) if back else (1, d0)
        width, height, t = dormer["width_m"], dormer["height_m"], dormer["t_m"]
        run = float(dormer.get("up", 0.12)) * part["half"]
        base = part["eave"] + run * part["slope"]
        d = lambda depth: line + sign * depth  # noqa: E731
        color, roof_color = dormer.get("color", st.wall), dormer.get("roof_color", part["color"])
        reach = height / part["slope"]
        pattern = st.matching_pattern(color)
        st.box(t, d(run + reach / 2), base - 0.3, base + height, width, reach, color, pattern=pattern)
        front = st.facing(st.xz(t - width / 2, d(run)), st.xz(t + width / 2, d(run)), st.xz(t, d(run + 1)))  # symmetric
        st.opening(front, width / 2, width * 0.56, base + 0.25, height - 0.4, dict(no_sill=True, **{k: dormer[k] for k in ("bars",) if k in dormer}), frame=0.1)
        if dormer.get("kind", "gable") == "shed":
            far = (height + 0.25) / part["slope"] * 1.6
            st.surfaces.face(roof_color, [st.p(t - width / 2 - 0.15, d(run - 0.2), base + height + 0.05),
                                          st.p(t + width / 2 + 0.15, d(run - 0.2), base + height + 0.05),
                                          st.p(t + width / 2 + 0.15, d(run + far), base + height + 0.3),
                                          st.p(t - width / 2 - 0.15, d(run + far), base + height + 0.3)])
            continue
        rise = width * 0.45
        top = base + height + rise
        deep = (height + rise) / part["slope"]
        st.surfaces.face(color, [st.p(t - width / 2, d(run), base + height), st.p(t + width / 2, d(run), base + height),
                                 st.p(t, d(run), top)], pattern=pattern)
        for side in (-1, 1):
            st.surfaces.face(roof_color, [st.p(t + side * (width / 2 + 0.18), d(run - 0.2), base + height - 0.07),
                                          st.p(t + side * (width / 2 + 0.18), d(run + reach), base + height - 0.07),
                                          st.p(t, d(run + deep), top), st.p(t, d(run - 0.2), top)])


def _gable(st, part, gable, back):
    """A cross gable rising from the front (or back) wall: its wall, head and the roof running back to the main roof."""
    front = {} if back else st.params.get("front") or {}
    t0, t1 = gable["t0_m"], gable["t1_m"]
    eave, peak = float(gable["eave_m"]), float(gable["peak_m"])
    out = float(gable.get("projection_m", 0))
    mid, half = (t0 + t1) / 2, (t1 - t0) / 2
    line, sign = (part["rect"][3], -1) if back else (0.0, 1)
    D = lambda d: line + sign * d  # noqa: E731  depth measured inwards from this wall
    P = lambda t, d, y: st.p(t, D(d), y)  # noqa: E731
    slope = part["slope"] if part["parallel"] and part["slope"] > 0 else 1.0
    base = part["eave"]
    # The main roof falls away again behind its ridge, so nothing of a gable that rises above it can meet it there: the
    # gable's own roof ends over the ridge and is closed by a little wall.
    crest = part["half"] if part["parallel"] and part["slope"] > 0 else float("inf")
    above = part["ridge"] if crest < float("inf") else float("inf")
    meet = lambda y: min(crest, max(0.3, (y - base) / slope))  # noqa: E731  depth where a level meets the main roof
    reach = min(meet(eave) + 0.3, part["half"])
    ring = [st.xz(t0, D(-out)), st.xz(t1, D(-out)), st.xz(t1, D(reach)), st.xz(t0, D(reach))]
    st.surfaces.prism(ring, -SINK_M if out else base - 0.4, eave, st.wall, st.wall, pattern=st.pattern)
    if back:
        face = _Side(st.xz(t0, D(-out)), st.xz(t1, D(-out)))
        along = lambda t: t - t0  # noqa: E731
    else:
        face = st.front_side(t0, t1, -out)
        along = lambda t: t1 - t  # noqa: E731
    if out:
        st.surfaces.wall(face, 0, 1, -SINK_M, float(st.params.get("plinth_m", 0.6)), st.plinth, 0.06)
        if st.params.get("ground_m") and st.ground:
            st.surfaces.wall(face, 0, 1, 0, float(st.params["ground_m"]), st.ground, 0.03, pattern=st.ground_pattern)
        _rustication(st, face)
        for level in st.params.get("string_courses_m") or []:
            st.surfaces.wall(face, 0, 1, level - 0.12, level + 0.12, st.trim, 0.1)
        for index, storey in enumerate([] if gable.get("plain") else st.params.get("storeys") or []):
            for t in _bays(storey, front.get("bays_t_m", front.get("bays")), st.width):
                taken = any(abs(t - door["t_m"]) < (door["width_m"] + storey["width_m"]) / 2 + 0.15 for door in front.get("doors") or [])
                if t0 < t < t1 and not (index == 0 and taken):
                    st.opening(face, along(t), storey["width_m"], storey["sill_m"], storey["height_m"], storey)
        for door in front.get("doors") or []:
            if t0 < door["t_m"] < t1:
                _door(st, face, along(door["t_m"]), door, 0.0)
        for t in gable.get("quoins_t_m") or (t0 + 0.3, t1 - 0.3) if gable.get("quoins") else []:
            f = along(t) / face.length
            for k in range(int(eave / 0.6)):
                st.surfaces.wall(face, f - 0.3 / face.length, f + 0.3 / face.length, k * 0.6 + 0.08, k * 0.6 + 0.52, st.trim, 0.07)
    color = gable.get("roof_color", part.get("color", st.roof))
    kind = gable.get("kind", "gable")
    if kind == "arched":
        # A segmental head: a fan of facets up to the peak and a shallow curved roof behind it.
        steps = 8
        crown = [(mid + half * cos(pi * k / steps), eave + (peak - eave) * sin(pi * k / steps)) for k in range(steps + 1)]
        st.surfaces.face(st.wall, [P(t, -out, y) for t, y in crown], pattern=st.pattern)
        for (ta, ya), (tb, yb) in zip(crown, crown[1:]):
            st.surfaces.face(color, [P(ta, -out - 0.2, ya + 0.05), P(tb, -out - 0.2, yb + 0.05),
                                     P(tb, meet(yb), yb + 0.05), P(ta, meet(ya), ya + 0.05)])
        if peak > above + 1e-6:
            st.surfaces.face(st.wall, [P(t, crest, y + 0.05) for t, y in crown], pattern=st.pattern)
    elif kind == "stepped":
        # Crow steps: nested slabs in front of a lower plain gable roof, with optional ball finials on the shoulders.
        steps = int(gable.get("steps", 3))
        for k in range(steps):
            width, top = 2 * half * (steps - k) / steps, eave + (k + 1) * (peak - eave) / steps
            st.box(mid, D(-out + 0.2), eave - 0.3, top, width, 0.4, st.wall, pattern=st.pattern)
            st.box(mid, D(-out + 0.2), top, top + 0.12, width + 0.2, 0.55, st.trim)
            if gable.get("balls") and k < steps - 1:
                for side in (-1, 1):
                    x, z = st.xz(mid + side * (width / 2 - 0.3), D(-out + 0.2))
                    st.model.sphere((x, top + 0.42, z), (0.5, 0.5, 0.5), st.trim, sides=8)
        low = eave + (peak - eave) * 0.55
        for side in (-1, 1):
            st.surfaces.face(color, [P(mid + side * half, -out + 0.4, eave - 0.1), P(mid + side * half, meet(eave), eave - 0.1),
                                     P(mid, meet(low), low), P(mid, -out + 0.4, low)])
    else:
        st.surfaces.face(st.wall, [P(t0, -out, eave), P(t1, -out, eave), P(mid, -out, peak)], pattern=st.pattern)
        wide, low = half + 0.25, eave - 0.1
        level = max(low, above)  # where the slopes reach the depth of the main ridge
        reaches = wide * (peak - level) / (peak - low) if peak > above + 1e-6 else 0.0
        for side in (-1, 1):
            st.surfaces.face(color, [P(mid + side * wide, -out - 0.25, low), P(mid + side * wide, meet(eave), low),
                                     *([P(mid + side * reaches, crest, level)] if reaches and level > low else []),
                                     P(mid, meet(peak), peak), P(mid, -out - 0.25, peak)])
        if reaches:
            st.surfaces.face(st.wall, [P(mid - reaches, crest, level), P(mid + reaches, crest, level), P(mid, crest, peak)], pattern=st.pattern)
    if finial := gable.get("finial"):
        x, z = st.xz(mid, D(-out + 0.2))
        if finial == "ball":
            st.model.sphere((x, peak + 0.4, z), (0.55, 0.55, 0.55), st.trim, sides=8)
        else:
            st.model.cylinder((x, peak + 0.6, z), 0.03, 0.14, 1.2, st.trim, sides=6)
    if gable.get("trim", True):
        st.surfaces.wall(face, 0, 1, eave - 0.3, eave, st.trim, 0.1)
    if window := gable.get("window"):
        count = int(window.get("count", 1))
        gap = float(window.get("spacing_m", window["width_m"] * 1.6))
        for k in range(count):
            st.opening(face, half + (k - (count - 1) / 2) * gap, window["width_m"], window["sill_m"], window["height_m"], window)
    for opening in gable.get("openings") or []:
        at = half + float(opening.get("offset_m", 0))
        if opening.get("door"):
            _door(st, face, at, opening, 0.0)
        else:
            st.opening(face, at, opening["width_m"], opening["sill_m"], opening["height_m"], opening)
    if oculus := gable.get("oculus"):
        cx, cz = face.at(0.5, 0.06)
        ux, uz = face.dx / face.length, face.dz / face.length
        for radius, color, lift in ((oculus["radius_m"] + 0.22, st.trim, 0.0), (oculus["radius_m"], st.glass, 0.04)):
            st.surfaces.face(color, [(cx + ux * radius * cos(2 * pi * k / 14) + face.nx * lift,
                                      float(oculus["level_m"]) + radius * sin(2 * pi * k / 14),
                                      cz + uz * radius * cos(2 * pi * k / 14) + face.nz * lift) for k in range(14)])
    if roundel := gable.get("roundel_m"):
        cx, cz = face.at(0.5, 0.08)
        ux, uz = face.dx / face.length, face.dz / face.length
        level = eave + (peak - eave) * 0.4
        st.surfaces.face(st.trim, [(cx + ux * roundel * cos(2 * pi * k / 12), level + roundel * sin(2 * pi * k / 12),
                                    cz + uz * roundel * cos(2 * pi * k / 12)) for k in range(12)])


def _rustication(st, side):
    """Horizontal joints of a banded (rusticated) wall."""
    bands = st.params.get("rustication")
    if not bands:
        return
    step, level = float(bands.get("step_m", 0.45)), float(st.params.get("plinth_m", 0.6)) + 0.3
    while level < float(bands["to_m"]):
        st.surfaces.wall(side, 0, 1, level, level + 0.07, bands.get("color", st.plinth), 0.035)
        level += step


def _front_gables(st, parts):
    front = st.params.get("front") or {}
    for gable in front.get("gables") or []:
        _gable(st, parts[0], gable, False)
    for gable in (st.params.get("back") or {}).get("gables") or []:
        _gable(st, parts[0], gable, True)
    for parapet in front.get("parapets") or []:
        t0, t1, high = parapet["t0_m"], parapet["t1_m"], float(parapet["height_m"])
        color = parapet.get("color", st.wall)
        st.box((t0 + t1) / 2, 0.15, st.eave, st.eave + high, t1 - t0, 0.35, color, pattern=st.matching_pattern(color))
        st.box((t0 + t1) / 2, 0.15, st.eave + high, st.eave + high + 0.12, t1 - t0 + 0.2, 0.5, st.trim)
        if parapet.get("urns", True):
            for t in (t0 + 0.3, t1 - 0.3):
                st.box(t, 0.15, st.eave + high, st.eave + high + 0.45, 0.5, 0.5, color)
                x, z = st.xz(t, 0.15)
                st.model.sphere((x, st.eave + high + 0.85, z), (0.55, 0.8, 0.55), st.trim, sides=8)
    for balcony in front.get("balconies") or []:
        out = float((_in_gable(front, balcony["t_m"]) or {}).get("projection_m", 0))
        _balcony(st, st.front_side(0.0, st.width, -out), st.width - balcony["t_m"], balcony, 0.0)


def _little_gable(st, rect, low, high, color, top, pattern):
    """A porch or dormer roof: two slopes with a thin edge, and a wall of its own closing each end just behind the edge."""
    t0, t1, d0, d1 = rect
    if t1 <= t0 or d1 <= d0 or high <= low:
        raise ValueError(f"{st.where}: gable needs positive extents")
    middle, edge = (t0 + t1) / 2, min(0.12, (high - low) / 3)
    for t in (t0, t1):
        st.surfaces.face(top, [st.p(t, d0, low), st.p(t, d1, low), st.p(middle, d1, high), st.p(middle, d0, high)])
        for d in (d0, d1):
            st.surfaces.face(top, [st.p(t, d, low), st.p(middle, d, high), st.p(middle, d, high - edge), st.p(t, d, low - edge)])
    back = min(0.05, (d1 - d0) / 4)
    for d in (d0 + back, d1 - back):
        st.surfaces.face(color, [st.p(t0, d, low - edge), st.p(t1, d, low - edge), st.p(middle, d, high - edge)], pattern=pattern)


_GOLD = (1 + 5 ** 0.5) / 2
_TUFT = [(0, 1, _GOLD), (0, 1, -_GOLD), (0, -1, _GOLD), (0, -1, -_GOLD), (1, _GOLD, 0), (1, -_GOLD, 0), (-1, _GOLD, 0),
         (-1, -_GOLD, 0), (_GOLD, 0, 1), (-_GOLD, 0, 1), (_GOLD, 0, -1), (-_GOLD, 0, -1)]
_TUFT_FACES = [(a, b, c) for a in range(12) for b in range(a + 1, 12) for c in range(b + 1, 12)
               if all(abs(sum((p - q) ** 2 for p, q in zip(_TUFT[i], _TUFT[j])) - 4) < 1e-6 for i, j in ((a, b), (b, c), (a, c)))]


EVERGREEN_BELOW, ONE_HEDGE = 0x60, 0x20  # a green darker than the first is taken for a conifer, box or ivy; the greens of one hedge differ by less than the second


def _grows(red, green, blue):
    """Whether a cone of this colour is a conifer, green, silver-blue or golden, and not the roof of a turret or a heap of sand."""
    return max(red, green, blue) - min(red, green, blue) > 8 and (max(green, blue) > red or green >= red > blue + 0x10
                                                                  or green > 0.8 * red and blue < 0.68 * green)


def _foliage(blocks):
    """The surface pattern of every plant, by its number: its own `pattern`, else needles for a cone and leaves for a bush, or a
    plain face for what is grey or sandy, a boulder or a heap, and for a cone in the colour of a roof. Bushes of much the same
    green that grow into each other are one plant: it is evergreen when one of them is said to be `needle`, or when most are
    dark or stand under a cone. A box in the green of such bushes is the core of their hedge and takes the same leaves."""
    out, bushes, cones = {}, [], []
    for k, block in enumerate(blocks):
        shape = block.get("shape", "box")
        if shape in ("bush", "cone", "box") and len(block.get("color") or "") == 7:
            red, green, blue = (int(block["color"][c:c + 2], 16) for c in (1, 3, 5))
            size = (*block["rect_m"], float(block["from_m"]), float(block["to_m"]))
            if shape == "cone":
                out[k] = "needle" if block.get("pattern") or _grows(red, green, blue) else None
                if out[k]:
                    cones.append(block["rect_m"])
            elif shape == "bush":
                tone = max(red, green, blue) - min(red, green, blue)
                out[k] = None if tone <= 8 or 0xd0 > red >= green >= blue and tone < 0x28 else "leaf"
            solid = min(b - a for a, b in zip(size[::2], size[1::2])) >= 0.2
            leafy = green > red or green > max(0.86 * red, blue)  # greens, and the straw and olive among them
            if leafy and (out.get(k) if shape == "bush" else shape == "box" and solid and "pattern" not in block):
                bushes.append((k, green, size, green > red))
        if shape in ("bush", "cone") and "pattern" in block:
            out[k] = block["pattern"]
    tones = {blocks[k][key].lower() for k, *_ in bushes if k in out for key in ("color", "top") if key in blocks[k]}
    left = [plant for plant in bushes if plant[0] in out or blocks[plant[0]]["color"].lower() in tones]
    while left:
        group, new = [], [left.pop()]
        while new:
            plant = new.pop()
            group.append(plant)
            _, green, (a0, a1, b0, b1, c0, c1), _ = plant
            near = [q for q in left if abs(q[1] - green) < ONE_HEDGE and q[2][0] < a1 and q[2][1] > a0 and q[2][2] < b1
                    and q[2][3] > b0 and q[2][4] < c1 and q[2][5] > c0]
            left = [q for q in left if q not in near]
            new += near
        plants = [q for q in group if q[0] in out]
        said = any(blocks[k].get("pattern") == "needle" for k, *_ in plants)
        votes = sum(pure and green < EVERGREEN_BELOW or any(a < (t0 + t1) / 2 < b and c < (d0 + d1) / 2 < e for a, b, c, e in cones)
                    for _, green, (t0, t1, d0, d1, _, _), pure in plants)
        for k, *_ in group if plants else ():
            if "pattern" not in blocks[k]:
                out[k] = "needle" if said or 2 * votes >= len(plants) else "leaf"
    return out


def _plant(st, shape, rect, low, high, color, top, pattern=None):
    """A leafy tuft of twenty facets or a low cone, each turned a little by its own place so that no two look alike."""
    t0, t1, d0, d1 = rect
    if t1 <= t0 or d1 <= d0 or high <= low:
        raise ValueError(f"{st.where}: {shape} needs positive extents")
    t, d, y, rt, rd, ry = (t0 + t1) / 2, (d0 + d1) / 2, (low + high) / 2, (t1 - t0) / 2, (d1 - d0) / 2, (high - low) / 2
    turn = (t * 7.3 + d * 3.1 + low * 11.7) % (2 * pi)

    middle = st.p(t, d, (2 * low + high) / 3)

    def add(paint, triangles):
        vertices, faces = st.surfaces.batches[paint, pattern]
        first = {}
        for triangle in triangles:
            # Every facet looks outward, so that the light goes round the plant.
            u, v, w = ([q - p for p, q in zip(triangle[0], other)] for other in (*triangle[1:], middle))
            if sum(p * q for p, q in zip(_cross(u, v), w)) > 0:
                triangle = triangle[::-1]
            for point in triangle:
                if point not in first:
                    first[point] = len(vertices)
                    vertices.append(point)
            faces.append(tuple(first[point] for point in triangle))

    if shape == "cone":
        # A broad conifer is one tier of a spruce: its hem is a star of boughs, every other corner drawn in and up. A slim one is
        # clipped. Any other cone, a turret roof for one, is smooth and closed below.
        sides, boughs = 8 if pattern else 7, pattern and 2 * ry < 1.4 * min(2 * rt, 2 * rd)
        ring = []
        for k in range(sides):
            a, reach, lift = turn + 2 * pi * k / sides, *((0.74, 0.14) if boughs and k % 2 else (1, 0))
            ring.append(st.p(t + rt * reach * cos(a), d + rd * reach * sin(a), low + lift * (high - low)))
        tip = st.p(t, d, high)
        # A plant is open below: a floor would darken its hem.
        floor = [] if pattern else [(ring[0], ring[k], ring[k + 1]) for k in range(1, sides - 1)]
        add(color, [(ring[k], ring[(k + 1) % sides], tip) for k in range(sides)] + floor)
        return
    reach, points = hypot(1, _GOLD), []
    for k, (a, b, c) in enumerate(_TUFT):
        swell = (0.92 + 0.22 * ((turn * (k + 3.7)) % 1)) / reach
        u, v = a * cos(turn) - b * sin(turn), a * sin(turn) + b * cos(turn)
        points.append((u * swell, v * swell, c * swell))
    sunny, shaded = [], []
    for face in _TUFT_FACES:
        lit = sum(points[k][2] for k in face) / 3 > 0.35
        (sunny if lit else shaded).append(tuple(st.p(t + rt * points[k][0], d + rd * points[k][1], y + ry * points[k][2]) for k in face))
    add(top, sunny)
    add(color, shaded)


def _in_garden(st, rect, low, shape):
    """The share of the ground's slope a block takes: none on the house, all of it a few steps away from the walls."""
    t0, t1, d0, d1 = rect
    if not (st.grade or st.ways) or (low > 2.8 and shape not in ("bush", "cone")):
        return 0.0
    if d0 > -1.4 and d1 < st.depth + 1.4 and t0 > -1.4 and t1 < st.width + 1.4:
        return 0.0
    away = st.polygon.distance(Point(st.xz((t0 + t1) / 2, (d0 + d1) / 2)))
    return min(1.0, max(0.0, (away - 1.3) / 1.2))


def _draped(st, rect, low, high, color, top, pattern, share):
    """A box on sloping ground, in lengths short enough to follow it."""
    t0, t1, d0, d1 = rect
    along_t = t1 - t0 >= d1 - d0
    n = max(1, round(max(t1 - t0, d1 - d0) / 2.5))
    sink = 0.2 if low <= 0.05 else 0.0
    cuts = []
    for k in range(n + 1):
        ends = ((t0 + (t1 - t0) * k / n, d0), (t0 + (t1 - t0) * k / n, d1)) if along_t else ((t0, d0 + (d1 - d0) * k / n), (t1, d0 + (d1 - d0) * k / n))
        middle = ((ends[0][0] + ends[1][0]) / 2, (ends[0][1] + ends[1][1]) / 2)
        back = max(0.0, -middle[1] - st.kerb(middle[0])) if middle[1] < 0 else 0.0
        lift = share * st.rise(*st.xz(middle[0], middle[1] + back))
        cuts.append([(*st.xz(t, d + back), lift) for t, d in ends] + [back])
    face = st.surfaces.face

    def quad(a, b, ya, yb, paint):  # an upright side between two ground points with their own lifts
        face(paint, [(a[0], ya[0] + a[2], a[1]), (b[0], ya[0] + b[2], b[1]), (b[0], yb + b[2], b[1]), (a[0], yb + a[2], a[1])], pattern=pattern)

    for first, second in zip(cuts, cuts[1:]):
        (a, b, _), (c, d, _) = first, second
        quad(a, c, (low - sink,), high, color)
        quad(d, b, (low - sink,), high, color)
        for level, paint in ((high, top), (low - sink, color)):
            if level == high or low > 0.05:
                face(paint, [(p[0], level + p[2], p[1]) for p in (a, c, d, b)], pattern=pattern if paint == color or pattern in LEAF_PATTERNS else None)
    for a, b, _ in (cuts[0], cuts[-1]):
        quad(a, b, (low - sink,), high, color)


def _loft(st, block, rect, levels, lift, back, color, pattern):
    """A straight-sided solid between two rectangles that stand across the axis."""
    axis, ends = block.get("axis"), block.get("ends_m") or []
    if axis not in ("t", "d", "y") or len(ends) != 2 or any(len(end) != 4 for end in ends):
        raise ValueError(f"{st.where}: a loft needs an axis t, d or y and two ends_m of four numbers")
    span = dict(t=rect[:2], d=rect[2:], y=levels)[axis]
    corners = []
    for at, (a0, a1, b0, b1) in zip(span, ends):
        ring = ((a0, b0), (a1, b0), (a1, b1), (a0, b1))
        corners.append([st.p(*((at, a + back, b + lift) if axis == "t" else (a, at, b + lift) if axis == "d" else (a, b + back, at))) for a, b in ring])
    middle = [sum(point[k] for ring in corners for point in ring) / 8 for k in range(3)]
    caps = block.get("caps", (True, True))
    faces = [list(ring) for ring, shown in zip(corners, caps) if shown]
    faces += [[corners[0][k], corners[0][(k + 1) % 4], corners[1][(k + 1) % 4], corners[1][k]] for k in range(4)]
    for points in faces:
        u, v = ([points[j][k] - points[0][k] for k in range(3)] for j in (1, 2))
        w = [points[3][k] - points[0][k] for k in range(3)]
        normal = [sum(x) for x in zip(_cross(u, v), _cross(v, w))]
        size = sum(n * n for n in normal) ** 0.5
        if size < 1e-9:
            continue
        if sum(n * (sum(p[k] for p in points) / 4 - middle[k]) for k, n in enumerate(normal)) < 0:
            points = points[::-1]
            normal = [-n for n in normal]
        upward = normal[1] / size > 0.35
        st.surfaces.face(block.get("top", color) if upward else color, points, pattern=None if upward else pattern)


def _panel(st, block, lift, back, color, pattern):
    """An upright plate of any convex outline on a wall of any bearing: a round gable, an arch, a pointed head."""
    line, outline = block.get("line_m") or [], [(float(s), float(y)) for s, y in block.get("outline_m") or []]
    turn = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(outline, outline[1:] + outline[:1]))
    if len(line) != 2 or len(outline) < 3 or abs(turn) < 1e-6:
        raise ValueError(f"{st.where}: a panel needs a line_m of two points and an outline_m of at least three with an area")
    (ax, ad), (bx, bd) = line
    length = ((bx - ax) ** 2 + (bd - ad) ** 2) ** 0.5
    ux, ud = (bx - ax) / length, (bd - ad) / length
    near, far = block.get("reach_m", (0.0, 0.05))
    outline = outline if turn > 0 else outline[::-1]
    inner, outer = ([st.p(ax + ux * s + ud * out, ad + back + ud * s - ux * out, y + lift) for s, y in outline] for out in (near, far))
    middle = [sum(point[k] for point in inner + outer) / (2 * len(outline)) for k in range(3)]
    following = [*range(1, len(outline)), 0]
    faces = [(outer, False)] if near == far else [(outer, False), (inner, False)] + [([inner[k], inner[n], outer[n], outer[k]], outline[n][0] < outline[k][0]) for k, n in enumerate(following)]
    for points, over in faces:
        normal = [0.0, 0.0, 0.0]
        for p, q in zip(points, points[1:] + points[:1]):
            normal = [n + c for n, c in zip(normal, _cross(p, q))]
        if sum(n * (sum(p[k] for p in points) / len(points) - middle[k]) for k, n in enumerate(normal)) < 0:
            points = points[::-1]
        st.surfaces.face(block.get("top", color) if over else color, points, pattern=None if over else pattern)


def _cross(u, v):
    return u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]


def _sign_place(st, sign):
    """The point `s` metres along a sign's line, `out` metres before it and at height y."""
    (ax, ad), (bx, bd) = sign["line_m"]
    length = hypot(bx - ax, bd - ad)
    if length < 1e-6:
        raise ValueError(f"{st.where}: a sign needs a line_m of two points")
    ux, ud = (bx - ax) / length, (bd - ad) / length
    return lambda s, out, y: st.p(ax + ux * s + ud * out, ad + ud * s - ux * out, y)


def _strokes(sign):
    """[(centre line, falters, dark, square ends)] of a sign, the lines smooth."""
    result = []
    for stroke in sign.get("strokes_m") or []:
        stroke = stroke if isinstance(stroke, dict) else dict(points_m=stroke)
        result.append((curve(stroke["points_m"], float(sign.get("step_m", 0.08))), bool(stroke.get("falters")), bool(stroke.get("dark")), bool(stroke.get("square"))))
    return result


def _stroke_light(light, falters, dark):
    if not light or dark:
        return None
    light = dict(light)
    timing = light.pop("falters", None)
    return dict(light, falters=timing or {}) if falters else light


def _raised(st, place, shape, back, front, color, side, light):
    """A flat shape in the plane of a sign, raised from `back` to `front`: its face and its rim."""
    top, rim = ([], []), ([], [])
    for polygon in (g.simplify(0.004) for g in getattr(shape, "geoms", [shape]) if g.geom_type == "Polygon" and g.area > 1e-4):
        for triangle in constrained_delaunay_triangles(polygon).geoms:
            first = len(top[0])
            top[0].extend(place(s, front, y) for s, y in list(orient(triangle, 1).exterior.coords)[:3])
            top[1].append((first, first + 1, first + 2))
        for ring in [polygon.exterior, *polygon.interiors]:
            line = list(ring.coords)
            for a, b in zip(line, line[1:]):
                first = len(rim[0])
                rim[0].extend((place(a[0], back, a[1]), place(b[0], back, b[1]), place(b[0], front, b[1]), place(a[0], front, a[1])))
                rim[1].extend(((first, first + 1, first + 2), (first, first + 2, first + 3)))
    if top[1]:
        st.model.mesh(*_joined(*top), color, light=light)
        if front > back:
            st.model.mesh(*rim, side)


def _joined(vertices, faces):
    """The same mesh with one vertex for every place."""
    places, index = {}, []
    for vertex in vertices:
        index.append(places.setdefault(tuple(round(c, 4) for c in vertex), len(places)))
    return list(places), [tuple(index[i] for i in face) for face in faces]


def _signs(st):
    """Lettering and figures of smooth strokes, with neon tubes along them if asked for."""
    for sign in st.params.get("signs") or []:
        place, strokes = _sign_place(st, sign), _strokes(sign)
        back, front = sign.get("depth_m", (0.0, 0.05))
        if color := sign.get("color"):
            half, side = float(sign.get("width_m", 0.1)) / 2, sign.get("side", color)
            groups = {}
            for line, falters, dark, square in strokes:
                groups.setdefault((dark, falters), []).append(
                    LineString(line).buffer(half, quad_segs=3, cap_style="square" if square else "round"))
            taken = Polygon()
            for (dark, falters), shapes in sorted(groups.items()):     # bars that cross keep one face
                shape = unary_union(shapes).difference(taken)
                taken = unary_union([taken, shape])
                _raised(st, place, shape, back, front, color, side, _stroke_light(sign.get("light"), falters, dark))
            for outline in sign.get("outlines_m") or []:
                shape = Polygon(curve([*outline, outline[0]])).buffer(0)
                _raised(st, place, shape, back, front, color, side, _stroke_light(sign.get("light"), False, False))
        if glass := sign.get("tube"):
            radius = float(glass["radius_m"])
            out = float(glass.get("out_m", front + radius))
            for line, falters, dark, _square in strokes:
                st.model.mesh(*tube([place(s, out, y) for s, y in line], radius, int(glass.get("sides", 6))), glass["color"],
                              light=_stroke_light(glass.get("light"), falters, dark))


def _glows(st):
    result = {}
    for name, spec in (st.params.get("glows") or {}).items():
        glow = result[name] = Glow(spec["color"], spec["strength"], spec.get("falters"))
        for t, d, y in spec.get("points_m") or []:
            glow.add([st.p(t, d, y)])
        for number in spec.get("signs") or []:
            sign = st.params["signs"][number]
            place, front = _sign_place(st, sign), float(spec.get("out_m", sign.get("depth_m", (0.0, 0.05))[1]))
            for line, falters, dark, _square in _strokes(sign):
                if not dark:
                    glow.add([place(s, front, y) for s, y in line], falters)
    return result


def _shining(st, block, glows, draw):
    """Draw a block on its own and give what it is made of its light."""
    parts, surfaces = st.model.parts, st.surfaces
    st.model.parts, st.surfaces = [], _Surfaces()
    draw(block)
    st.surfaces.finish(st.model)
    made, st.model.parts, st.surfaces = st.model.parts, parts, surfaces
    if names := block.get("lit_by"):
        if missing := [name for name in names if name not in glows]:
            raise ValueError(f"{st.where}: unknown glow {missing[0]!r}")
        for part in made:
            if part["kind"] != "mesh":
                raise ValueError(f"{st.where}: a round block cannot be lit_by a glow")
        meshes = [(part["vertices"], part["faces"]) for part in made]
        # One solid may have a top of another colour: which way is out, only all of it together says.
        everything = [v for vertices, _ in meshes for v in vertices]
        for part, (vertices, faces) in zip(made, meshes):
            vertices, faces, light = cast(vertices, faces, part["color"], [glows[name] for name in names],
                                          float(block.get("cell_m", 0.5)), solid=everything)
            st.model.mesh(vertices, faces, part["color"], pattern=part.get("pattern"), light=light)
        return
    for part in made:
        check_light(block["light"])
        parts.append(dict(part, light=block["light"]))


def _extras(st):
    st.model.ground_cover += [[st.xz(t0, d0), st.xz(t1, d0), st.xz(t1, d1), st.xz(t0, d1)] for t0, t1, d0, d1 in st.params.get("ground_cover_m") or []]
    glows = _glows(st)
    for block in st.params.get("blocks") or []:
        if block.get("light") or block.get("lit_by"):
            _shining(st, block, glows, lambda spec: _blocks(st, [spec]))
        else:
            _blocks(st, [block])
    _signs(st)
    for chimney in st.params.get("chimneys") or []:
        size = chimney.get("size_m", (0.9, 0.6))
        top = float(chimney["top_m"])
        st.box(chimney["t_m"], chimney["d_m"], st.eave, top, size[0], size[1], chimney.get("color", st.chimney))
        st.box(chimney["t_m"], chimney["d_m"], top, top + 0.12, size[0] + 0.16, size[1] + 0.16, st.trim)


def _blocks(st, blocks):
    for block in blocks:
        t0, t1, d0, d1 = block["rect_m"]
        low, high = float(block["from_m"]), float(block["to_m"])
        share = 0.0 if block.get("level") else _in_garden(st, (t0, t1, d0, d1), low, block.get("shape", "box"))
        if share:
            middle_t, middle_d = (t0 + t1) / 2, (d0 + d1) / 2
            room = st.kerb(middle_t) if middle_d < 0 else 40.0
            if room < 0.4:
                continue  # the carriageway comes up to the wall: there is no garden
            if block.get("shape", "box") == "box":
                color = block.get("color", st.wall)
                _draped(st, (t0, t1, d0, d1), low, high, color, block.get("top", st.roof),
                        block.get("pattern", st.foliage.get(id(block), st.matching_pattern(color))), share)
                continue
            back = max(0.0, -middle_d - room) if middle_d < 0 else 0.0
            lift = share * st.rise(*st.xz(middle_t, middle_d + back))
            d0, d1, low, high = d0 + back, d1 + back, low + lift, high + lift
        color, shape = block.get("color", st.wall), block.get("shape", "box")
        pattern = block.get("pattern", st.foliage.get(id(block), None if shape in ("bush", "cone") else st.matching_pattern(color)))
        if pattern is not None and pattern not in SURFACE_PATTERNS:
            raise ValueError(f"{st.where}: unknown block pattern {pattern!r}")
        if shape == "box":
            ring = [st.xz(t0, d0), st.xz(t1, d0), st.xz(t1, d1), st.xz(t0, d1)]
            st.surfaces.prism(ring, low, high, color, block.get("top", st.roof), pattern=pattern)
        elif shape == "prism":
            plan = [(float(t), float(d)) for t, d in block.get("plan_m") or []]
            turn = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(plan, plan[1:] + plan[:1]))
            if len(plan) < 3 or abs(turn) < 1e-6:
                raise ValueError(f"{st.where}: a prism needs a plan_m of at least three points with an area")
            ring = [st.xz(t, d) for t, d in (plan if turn > 0 else plan[::-1])]
            st.surfaces.prism(ring, low, high, color, block.get("top", st.roof), pattern=pattern)
        elif shape == "tent":
            plan, ridge = ([(float(t), float(d)) for t, d in block.get(key) or []] for key in ("plan_m", "ridge_m"))
            if len(plan) < 3 or len(ridge) not in (1, 2):
                raise ValueError(f"{st.where}: a tent needs a plan_m of at least three points and a ridge_m of one or two")
            tips = [min(ridge, key=lambda r: (r[0] - t) ** 2 + (r[1] - d) ** 2) for t, d in plan]
            middle = [sum(corner[k] for corner in plan) / len(plan) for k in (0, 1)]
            for a, b, above_a, above_b in zip(plan, plan[1:] + plan[:1], tips, tips[1:] + tips[:1]):
                along = b[0] - a[0], b[1] - a[1]
                size = hypot(*along)
                if size and all(abs(along[0] * (r[1] - a[1]) - along[1] * (r[0] - a[0])) < 1e-6 * size for r in (above_a, above_b)):
                    # An upright end closes the roof just behind its edge, not in the plane of a gable wall it may lean on.
                    turn = 0.02 / size * (1 if along[0] * (middle[1] - a[1]) > along[1] * (middle[0] - a[0]) else -1)
                    a, b, above_a, above_b = ((t - turn * along[1], d + turn * along[0]) for t, d in (a, b, above_a, above_b))
                st.surfaces.face(block.get("top", st.roof), [st.p(*a, low), st.p(*b, low), st.p(*above_b, high)]
                                 + ([st.p(*above_a, high)] if above_a != above_b else []), pattern=pattern)
            st.surfaces.face(color, [st.p(*corner, low) for corner in plan])
        elif shape == "loft":
            _loft(st, block, (t0, t1, d0, d1), (low, high), low - float(block["from_m"]), d0 - float(block["rect_m"][2]), color, pattern)
        elif shape == "panel":
            _panel(st, block, low - float(block["from_m"]), d0 - float(block["rect_m"][2]), color, pattern)
        elif shape == "gable":
            _little_gable(st, (t0, t1, d0, d1), low, high, color, block.get("top", st.roof), pattern)
        elif shape in ("bush", "cone"):
            _plant(st, shape, (t0, t1, d0, d1), low, high, color, block.get("top", color), pattern)
        elif shape in ("column", "sphere"):
            width, depth, height = t1 - t0, d1 - d0, high - low
            if min(width, depth, height) <= 0 or (shape == "sphere" and abs(width - depth) > 1e-6):
                raise ValueError(f"{st.where}: {shape} needs positive extents and spheres require a square plan")
            center = st.p((t0 + t1) / 2, (d0 + d1) / 2, (low + high) / 2)
            if shape == "column":
                radius = min(width, depth) / 2
                st.model.cylinder(center, radius, radius, height, color, sides=16, pattern=pattern)
            else:
                st.model.sphere(center, (width, height, depth), color, sides=12, pattern=pattern)
        else:
            raise ValueError(f"{st.where}: unknown block shape '{shape}'")


def _pane_samples(part):
    """One light sample per vertex: the middle of the pane it belongs to, so a window is lit or dark as a whole."""
    vertices = part["vertices"]
    parent = list(range(len(vertices)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    seen = {}
    for i, v in enumerate(vertices):       # panes drawn in several pieces share corner positions
        key = tuple(round(c, 2) for c in v)
        parent[find(i)] = find(seen.setdefault(key, i))
    for face in part["faces"]:
        for i in face[1:]:
            parent[find(i)] = find(face[0])
    groups = {}
    for i in range(len(vertices)):
        groups.setdefault(find(i), []).append(i)
    samples = [None] * len(vertices)
    for members in groups.values():
        middle = [round(sum(vertices[i][axis] for i in members) / len(members), 2) for axis in range(3)]
        for i in members:
            samples[i] = middle
    return samples


def town_house(model, frame):
    params = frame["params"]
    where = f"town_house {frame['id']}"
    st = _Street(model, frame, params, where)
    _walls(st)
    roof = params.get("roof") or {}
    parts = [_roof_part(st, part, index) for index, part in enumerate(roof.get("parts") or [dict(kind="flat")])]
    _dormers(st, parts)
    _front_gables(st, parts)
    if params.get("quiet_sides"):
        _quiet_gables(st, params["quiet_sides"])
    _seen_gables(st)
    _extras(st)
    st.surfaces.finish(model)
    # Glass lights up at night like the windows of ordinary buildings; `lit: false` keeps a house dark.
    if params.get("lit", True):
        panes = {color.lower() for color in [st.glass, *(params["colors"].get("panes") or [])]}
        for part in model.parts:
            if "pattern" not in part and "light" not in part and part.get("color", "").lower() in panes:
                part["illumination"] = "window"
                if part.get("kind") == "mesh":
                    part["samples"] = _pane_samples(part)
    main = parts[0]
    kind = {"half_hip": "gable"}.get(main["kind"], main["kind"])
    _declare_body(model, main["eave"], dict(kind=kind, height_m=main["ridge"] - main["eave"]))


RECIPES = {"town_house": town_house}
