# SPDX-License-Identifier: GPL-3.0-or-later
"""Generic stepped block of flats: a ground-floor base, bodies of different heights and facade parts in vertical stacks.

Blocks of the 1980s are rarely one slab: bays step back and forth, staircases sit in recesses and the middle may carry a
mansard floor. The recipe takes the mapped footprint and describes the rest in the street frame of `town_house` (t metres
along the front, d metres into the plot; `frame_turn_deg` squares the frame with the walls).

params = {
  "front_at": anchor, "frame_turn_deg"?: 0,
  "colors": {"wall", "roof", "trim"?, "glass"?, "recess"?, "accent"?, "sheet"?, "rail"?, "plinth"?, "base"?, "door"?},
  "outline_m"?: [[t0, t1, d0, d1], ...],          # measured walls that replace the mapped outline where the map is wrong; the
                                                  # frame still starts at the mapped front left corner
  "base_m": 4.1,                                  # height of the whole outline outside the bodies (shops, porches)
  "canopy"?: [[side, from, to], ...],             # sloping sheet along the top of the base
  "bodies": [{"rect_m": [t0, t1, d0, d1], "height_m", "mansard_m"?: 3.2, "mansard_in_m"?: 1.5, "mansard_shift_m"?: 0,
              "mansard_sides"?: ["front", "back"]}],   # the top floor leans back by mansard_in_m under a steep sheet roof;
                                                  # mansard_shift_m moves that whole floor forward, e.g. as a ceiling over balconies,
                                                  # on every side or {"front": 0.5}
  # "octagon": true cuts the corners of a body to equal sides (its rect should be square); its eight walls are numbered from the
  # front, 0, towards the viewer's right, and take windows as {"kind": "facet", "body": 0, "face": 1, "width_m", "sill_m", "height_m"};
  # "bands": [[low_m, high_m, color, out_m], ...] runs a cornice or string course round all walls of a body
  # "coping": false leaves out the strip of sheet along the top of a body, for one that ends under a pitched roof
  # a body also takes "color"?, "gable"? (its colour under a pitched roof) and "pattern"? as town_house `walls`
  "roofs"?: [...], "blocks"?: [...],              # pitched roofs over rectangles and loose boxes, as town_house `roof.parts`, `blocks`;
  "signs"?: [...], "glows"?: {...},               # smooth lettering, neon tubes and the light they throw, as town_house;
  "ground_reach_m"?: 48,                          # loose boxes this far from the outline follow the slope of the ground;
                                                  # a roof takes "gable"? and "pattern"? for the walls under its ends
  "skylights"?: [{"roof": 0, "at_m", "up"?: 0.3, "side": 1 | -1, "width_m"?: 0.8, "length_m"?: 1.2}],
  "niches"?: [[t0, t1, d0, d1], ...],             # recesses cut into the bodies from the ground up, e.g. for a loggia
  "base_cuts"?: [{"rect_m", "height_m"}],         # parts of the base that are lower, e.g. under a loggia
  "sills_m": [2.9, 5.75, 8.6, 11.4],              # window sills, storey by storey
  "stacks": [{"side": "front" | "back" | "left" | "right", "at_m", "kind"?: "window" | "balcony" | "stair" | "door" |
              "dormer" | "gate" | "fin" | "roundel", "width_m"?, "height_m"?, "levels"?: [0, 1, ...], "sill_m"?, "from_m"?, "out_m"?: 0.6, "wall_m"?, "fins"?: true (an accent frame round a loggia), "rail"?: color,
              "openings"?: [[offset_m, width_m] | [offset_m, width_m, "door"], ...],   # behind a balcony, to the viewer's right
              "pilasters"?: [offset_m, ...], "bracket"?: true, "cover"?: true,          # accent strips, beam below, slab above
              "low_m"?, "high_m"?,                                                      # a fin: an upright accent strip
              "sills_m"?: [...], "steps"?: 4}],      # own sills (staircase landings), steps in front of a door
  # a window also takes "arched"?, "surround"?, "lintel"? and "bars"? as in town_house, a door or a gate "color"? and "panels"?; a roundel is a disc of width_m centred at sill_m
  # ("half"?: true for a semicircle standing on it) in the glass colour or its own "color", with a trim ring of frame_m
  "caps"?: [{"t_m", "d_m", "base_m", "width_m", "height_m", "kind": "onion" | "spire" | "chimney", "color"?, "top_m"?: 0, "overhang_m"?: 0.2, "octagon"?: true,
             "drum_m"?: 2.0, "drum_color"?, "openings"?: {"width_m", "height_m", "color", "sill_m"?}, "finial"?}],                                    # a helm or onion on an optional drum
  # a chimney is a round tapering shaft, width_m wide at the foot and top_m at the head: "pattern"?, "rings_m"?: [heights of iron
  # bands], "gallery_m"?: height of a railed gallery or [[height, colour], ...], "iron"?: colour of both, "bands"?: [colours from
  # the foot up, in equal lengths], "panels_m"?: [heights of rings of aerials], "strake"?: colour of a spiral fin at its head
  "lettering": [{"side", "at_m", "base_m", "height_m", "text", "color"?, "from_m"?, "out_m"?}],   # capitals and digits painted on a wall
  "paint": [{"side", "from_m", "to_m", "low_m", "high_m", "color", "start_m"?}],
}
"wall_m" looks for the wall at another level, for a window in a gable; a window with "out_m" hangs before the wall, on a block.
A stack lands on the first wall met by a ray that enters the frame from its side at `at_m` (t for front and back, d for left
and right). `from_m` starts the ray further in, for a wall behind another wing. Its windows are separate panes, so each is
lit or dark at night as a whole.
"""

from math import cos, hypot, pi, sin

from shapely import unary_union
from shapely.geometry import LineString, Point, Polygon

from .landmark_generic import SINK_M, _declare_body, _finial, _onion, _require, _tier_openings
from .landmark_townhouse import _extras, _pane_samples, _pieces, _roof_part, _Street

SIDES = ("front", "back", "left", "right")

# Strokes on a grid 4 wide and 6 high, enough for addresses: each string is a polyline of "xy" points; y may be negative.
GLYPHS = {
    "A": ["00 26 40", "12 32"], "Ą": ["00 26 40", "12 32", "40 3-1 4-2"], "B": ["00 06 36 45 44 33 03", "33 42 41 30 00"], "C": ["45 36 16 05 01 10 30 41"],
    "D": ["00 06 26 44 42 20 00"], "E": ["40 00 06 46", "03 33"], "F": ["00 06 46", "03 33"], "G": ["45 36 16 05 01 10 30 41 43 23"],
    "H": ["00 06", "40 46", "03 43"], "I": ["20 26"], "J": ["01 10 20 31 36"], "K": ["00 06", "46 03 40"], "L": ["06 00 40"],
    "M": ["00 06 23 46 40"], "N": ["00 06 40 46"], "O": ["10 01 05 16 36 45 41 30 10"], "P": ["00 06 36 45 44 33 03"],
    "R": ["00 06 36 45 44 33 03", "23 40"], "S": ["01 10 30 41 42 33 13 04 05 16 36 45"], "T": ["20 26", "06 46"],
    "U": ["06 01 10 30 41 46"], "W": ["06 10 24 30 46"], "Y": ["06 23 46", "23 20"], "Z": ["06 46 00 40"],
    "0": ["10 01 05 16 36 45 41 30 10"], "1": ["14 26 20"], "2": ["05 16 36 45 44 00 40"], "3": ["05 16 36 45 44 33 42 41 30 10 01", "13 33"],
    "4": ["30 36 02 42"], "5": ["46 06 03 33 42 41 30 00"], "6": ["36 16 05 01 10 30 41 42 33 03"], "7": ["06 46 10"],
    "8": ["13 04 05 16 36 45 44 33 13 02 01 10 30 41 42 33"], "9": ["10 30 41 45 36 16 05 04 13 43"],
}


class _Estate(_Street):
    def __init__(self, model, frame, params, where):
        super().__init__(model, frame, dict(params, eave_m=max(b["height_m"] for b in _require(params, "bodies", where))), where)
        colors = params["colors"]
        self.recess, self.accent = colors.get("recess", "#63666b"), colors.get("accent", "#d8803a")
        self.sheet, self.base = colors.get("sheet", "#4d5964"), colors.get("base", self.wall)
        self.base_m = float(_require(params, "base_m", where))
        self.before = (-1.0, -1.0)
        if rects := params.get("outline_m"):
            self.polygon = unary_union([self.rect(r) for r in rects], grid_size=0.001)
            self.before = min(r[0] for r in rects) - 1, min(r[2] for r in rects) - 1
            self.width, self.depth = max(r[1] for r in rects), max(r[3] for r in rects)
        base, low = self.polygon, []
        for cut in params.get("base_cuts") or []:
            low.append((base.intersection(self.rect(cut["rect_m"])), float(cut["height_m"])))
            base = base.difference(self.rect(cut["rect_m"]))
        self.zones = [(base, self.base_m), *low]
        self.bases = len(self.zones)
        self.owners = [{}] * self.bases         # the body that each zone belongs to
        for body in params["bodies"]:
            top, rise = float(body["height_m"]), float(body.get("mansard_m", 0))
            zone = self.polygon.intersection(Polygon(self.octagon(body)) if body.get("octagon") else self.rect(body["rect_m"]))
            for niche in params.get("niches") or []:
                zone = zone.difference(self.rect(niche))
            self.zones.append((zone, top - rise))
            self.owners.append(body)
            if rise:
                lean = {side: float(body.get("mansard_in_m", 1.5)) - _shift(body, side) for side in SIDES}
                sides = body.get("mansard_sides", ("front", "back"))
                t0, t1, d0, d1 = body["rect_m"]
                inner = (t0 + lean["left"] * ("left" in sides), t1 - lean["right"] * ("right" in sides),
                         d0 + lean["front"] * ("front" in sides), d1 - lean["back"] * ("back" in sides))
                self.zones.append((self.polygon.intersection(self.rect(inner)), top))
                self.owners.append(body)
        self.cache = {}

    def rect(self, rect):
        t0, t1, d0, d1 = rect
        return Polygon([self.xz(t0, d0), self.xz(t1, d0), self.xz(t1, d1), self.xz(t0, d1)])

    def octagon(self, body):
        """The corners of an octagonal body; wall k runs from corner k to k + 1, wall 0 is the front."""
        t0, t1, d0, d1 = body["rect_m"]
        a, b = (t1 - t0) / (2 + 2 ** 0.5), (d1 - d0) / (2 + 2 ** 0.5)
        return [self.xz(t, d) for t, d in ((t0 + a, d0), (t1 - a, d0), (t1, d0 + b), (t1, d1 - b), (t1 - a, d1), (t0 + a, d1),
                                           (t0, d1 - b), (t0, d0 + b))]

    def solid(self, level):
        key = sum(height > level for _, height in self.zones), round(level, 2)
        if key not in self.cache:
            self.cache[key] = unary_union(
                [zone for zone, height in self.zones if height > level], grid_size=0.001)
        return self.cache[key]

    def hit(self, side, at, level, start=None):
        """Frame coordinate where the wall of `side` stands at `at` and this level, or None."""
        far = 2 * (self.width + self.depth)
        begin = start if start is not None else (self.before[1] if side == "front" else
                                                 self.before[0] if side == "left" else self.depth + 1 if side == "back" else self.width + 1)
        end = begin + far if side in ("front", "left") else begin - far
        along = side in ("front", "back")
        point = (lambda v: self.xz(at, v)) if along else (lambda v: self.xz(v, at))
        crossing = self.solid(level).intersection(LineString([point(begin), point(end)]))
        if crossing.is_empty:
            return None
        values = [self.td(p)[1 if along else 0] for line in getattr(crossing, "geoms", [crossing]) for p in line.coords]
        return min(values) if side in ("front", "left") else max(values)

    def panel(self, side, at, wall, width):
        """A straight piece of wall of this width centred at `at`, facing out."""
        low, high = at - width / 2, at + width / 2
        inward = 1 if side in ("front", "left") else -1
        if side in ("front", "back"):
            return self.facing(self.xz(low, wall), self.xz(high, wall), self.xz(at, wall + inward))
        return self.facing(self.xz(wall, low), self.xz(wall, high), self.xz(wall + inward, at))

    def block(self, side, at, wall, out0, out1, width, y0, y1, color):
        """A box standing out of a wall between two distances from it."""
        sign = -1 if side in ("front", "left") else 1
        middle, deep = wall + sign * (out0 + out1) / 2, abs(out1 - out0)
        if side in ("front", "back"):
            self.box(at, middle, y0, y1, width, deep, color)
        else:
            self.box(middle, at, y0, y1, deep, width, color)

    def point(self, side, at, wall, out, y):
        sign = -1 if side in ("front", "left") else 1
        return self.p(at, wall + sign * out, y) if side in ("front", "back") else self.p(wall + sign * out, at, y)


def _shift(body, side):
    shift = body.get("mansard_shift_m", 0)
    return float(shift.get(side, 0) if isinstance(shift, dict) else shift)


def _massing(st):
    bodies = unary_union([zone for zone, _ in st.zones[st.bases:]], grid_size=0.001)
    for index, (zone, height) in enumerate(st.zones):
        if index < st.bases:
            zone = zone.difference(bodies)            # a body brings its own ground floor; two walls in one plane flicker
            zone = zone.buffer(-0.15, join_style="mitre").buffer(0.15, join_style="mitre")    # nor leave slivers in front of it
        body = st.owners[index]
        color = st.base if index < st.bases else body.get("color", st.wall)
        for part in _pieces(zone):
            ring = list(part.exterior.coords)[:-1]
            st.surfaces.prism(ring, -SINK_M, height, color, st.roof, pattern=body.get("pattern"))
            for a, b in zip(ring, ring[1:] + ring[:1]):
                if (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 < 0.09:
                    continue
                middle = part.representative_point()
                side = st.facing(a, b, (middle.x, middle.y))
                for low, high, tint, out in body.get("bands") or []:
                    st.surfaces.wall(side, 0, 1, low, high, tint, out)
                x, z = side.at(0.5, -0.2)
                if body.get("coping", True) and not st.solid(height + 0.1).covers(Point(x, z)):
                    st.surfaces.wall(side, 0, 1, height - 0.22, height + 0.04, st.sheet, 0.05)  # sheet coping
                if height <= st.base_m or zone.intersects(st.polygon.boundary):
                    st.surfaces.wall(side, 0, 1, -SINK_M, min(body.get("plinth_m", 0.7), height), st.plinth, 0.05)


def _mansards(st):
    for body in st.params["bodies"]:
        if not (rise := float(body.get("mansard_m", 0))):
            continue
        t0, t1, d0, d1 = body["rect_m"]
        top, low = float(body["height_m"]), float(body["height_m"]) - rise
        for side in body.get("mansard_sides", ("front", "back")):
            ends = (t0, t1) if side in ("front", "back") else (d0, d1)
            wall = dict(front=d0, back=d1, left=t0, right=t1)[side]
            shift = _shift(body, side)
            lean = float(body.get("mansard_in_m", 1.5)) - shift
            lower = [st.point(side, at, wall, 0.75 + shift, low) for at in ends]
            upper = [st.point(side, at, wall, -lean + 0.1, top + 0.05) for at in ends]
            back = [st.point(side, at, wall, 0.0, low) for at in ends]
            head = [st.point(side, at, wall, -lean, low) for at in ends]
            st.surfaces.face(st.sheet, [lower[0], lower[1], upper[1], upper[0]])
            st.surfaces.face(st.trim, [back[0], back[1], lower[1], lower[0]])
            for k in (0, 1):
                st.surfaces.face(st.sheet, [back[k], lower[k], upper[k], head[k]])


def _roofs(st):
    plain, parts = (st.gable, st.pattern), []
    for index, part in enumerate(st.params.get("roofs") or []):
        st.gable, st.pattern = part.get("gable", plain[0]), part.get("pattern", plain[1])
        parts.append(_roof_part(st, part, index))
    st.gable, st.pattern = plain
    for spec in st.params.get("skylights") or []:
        roof = parts[spec["roof"]]
        t0, t1, d0, d1 = roof["rect"]
        centre, sign = (d0 + d1) / 2 if roof["parallel"] else (t0 + t1) / 2, spec["side"]
        low = roof["half"] * (1 - spec.get("up", 0.3))
        run, half = spec.get("length_m", 1.2) / hypot(1, roof["slope"]), spec.get("width_m", 0.8) / 2

        def at(along, across, lift):
            y = roof["ridge"] - across * roof["slope"] + lift
            return st.p(along, centre + sign * across, y) if roof["parallel"] else st.p(centre + sign * across, along, y)

        for color, grow, lift in ((st.frame, 0.08, 0.06), (st.glass, 0, 0.1)):
            a, b = spec["at_m"] - half - grow, spec["at_m"] + half + grow
            st.surfaces.face(color, [at(a, low + grow, lift), at(b, low + grow, lift), at(b, low - run - grow, lift),
                                     at(a, low - run - grow, lift)])


def _chimney(st, spec, x, z, base, width, color):
    height, head, iron = float(spec["height_m"]), float(spec["top_m"]), spec.get("iron", "#3a3432")
    radius = lambda y: (width + (head - width) * y / height) / 2  # noqa: E731
    foot, crown = min(3.0, height * 0.08), min(1.6, height * 0.04)
    bands = spec.get("bands") or [color]
    shaft = lambda y0, y1, grow, tint: st.model.cylinder(  # noqa: E731
        (x, base + (y0 + y1) / 2, z), radius(y1) + grow, radius(y0) + grow, y1 - y0, tint, sides=20, pattern=spec.get("pattern"))
    cuts = sorted({0, foot, height - crown, height, *(height * k / len(bands) for k in range(len(bands)))})
    for y0, y1 in zip(cuts, cuts[1:]):
        grow = 0.14 if y1 <= foot else 0.12 if y0 >= height - crown else 0
        shaft(y0, y1, grow, bands[min(len(bands) - 1, int((y0 + y1) / 2 / height * len(bands)))])
    st.model.cylinder((x, base + height + 0.02, z), radius(height) - 0.25, radius(height) - 0.25, 0.04, "#1d1a19", sides=20)
    for y in spec.get("rings_m") or []:
        st.model.cylinder((x, base + y, z), radius(y) + 0.05, radius(y) + 0.05, 0.12, iron, sides=20)
    around = lambda reach, turns, count: [  # noqa: E731
        (x + reach * sin(2 * pi * turns * k / count), z + reach * cos(2 * pi * turns * k / count)) for k in range(count + 1)]
    for y in spec.get("panels_m") or []:
        for k, (ax, az) in enumerate(around(radius(y) + 0.7, 1, 6)[:-1]):
            st.model.box((ax, base + y, az), (0.35, 2.0, 0.2), "#d9dbdc", yaw=2 * pi * k / 6)
            st.model.beam((x, base + y, z), (ax, base + y, az), 0.05, iron, sides=4)
    if spec.get("strake"):
        low, steps = height * 0.6, 48
        fin = [(ax, base + low + (height - low) * k / steps, az) for k, (ax, az) in enumerate(around(radius(height) + 0.12, 4, steps))]
        for a, b in zip(fin, fin[1:]):
            st.model.beam(a, b, 0.1, spec["strake"], sides=4)
    galleries = spec.get("gallery_m") or []
    for y, iron in galleries if isinstance(galleries, list) else [(float(galleries), iron)]:
        reach = radius(y) + 0.95
        st.model.cylinder((x, base + y, z), reach, reach, 0.1, iron, sides=20)
        points = [(x + reach * sin(2 * pi * k / 10), z + reach * cos(2 * pi * k / 10)) for k in range(10)]
        for (ax, az), (bx, bz) in zip(points, points[1:] + points[:1]):
            st.model.beam((ax, base + y, az), (ax, base + y + 1.1, az), 0.035, iron, sides=4)
            for rail in (0.55, 1.1):
                st.model.beam((ax, base + y + rail, az), (bx, base + y + rail, bz), 0.03, iron, sides=4)


def _caps(st):
    for spec in st.params.get("caps") or []:
        x, _, z = st.p(spec["t_m"], spec["d_m"], 0)
        base, width, color = float(spec["base_m"]), float(spec["width_m"]), spec.get("color", st.roof)
        if spec["kind"] == "chimney":
            _chimney(st, spec, x, z, base, width, color)
            continue
        sides, turn = (8, pi / 8) if spec.get("octagon") else (4, pi / 4)
        radius = width / 2 / cos(pi / sides)
        if drum := float(spec.get("drum_m", 0)):
            st.model.cylinder((x, base + drum / 2, z), radius, radius, drum, spec.get("drum_color", st.wall), sides=sides,
                              yaw=st.yaw + turn, pattern=spec.get("drum_pattern"))
            if spec.get("openings"):
                _tier_openings(st.model, x, z, base, base + drum, width / 2, sides, turn, st.yaw, spec["openings"])
        top, kind, height = base + drum, spec["kind"], float(spec["height_m"])
        if kind == "onion":
            _onion(st.model, x, z, top, width / 2, height, color, 16)
        elif kind == "spire":
            st.model.cylinder((x, top + height / 2, z), spec.get("top_m", 0) / 2, radius + spec.get("overhang_m", 0.2), height, color,
                              sides=sides, yaw=st.yaw + turn)
        else:
            raise ValueError(f"{st.where}: unknown cap kind {kind!r}")
        _finial(st.model, x, z, top + height, spec.get("finial"))


def _canopies(st):
    for side, start, end in st.params.get("canopy") or []:
        at, step = start, 0.5
        runs = []
        while at < end - 1e-6:                        # follow the steps of the base
            wall = st.hit(side, min(at + step / 2, end), st.base_m - 0.5)
            if wall is not None:
                if runs and abs(runs[-1][2] - wall) < 0.15:
                    runs[-1][1] = min(at + step, end)
                else:
                    runs.append([at, min(at + step, end), wall])
            at += step
        for a, b, wall in runs:
            edge = [st.point(side, at, wall, 0.85, st.base_m - 0.75) for at in (a, b)]
            ridge = [st.point(side, at, wall, -0.1, st.base_m + 0.25) for at in (a, b)]
            foot = [st.point(side, at, wall, 0.0, st.base_m - 0.75) for at in (a, b)]
            st.surfaces.face(st.sheet, [edge[0], edge[1], ridge[1], ridge[0]])
            st.surfaces.face(st.trim, [foot[0], foot[1], edge[1], edge[0]])
            for k in (0, 1):
                st.surfaces.face(st.sheet, [foot[k], edge[k], ridge[k]])


def _paint(st):
    for spec in st.params.get("paint") or []:
        a, b = spec["from_m"], spec["to_m"]
        low, high = float(spec["low_m"]), float(spec["high_m"])
        wall = st.hit(spec["side"], (a + b) / 2, (low + high) / 2, spec.get("start_m"))
        if wall is None:
            raise ValueError(f"{st.where}: paint {spec} meets no wall")
        st.surfaces.wall(st.panel(spec["side"], (a + b) / 2, wall, b - a), 0, 1, low, high, spec["color"],
                         spec.get("offset_m", 0.03), pattern=spec.get("pattern"))


def _lettering(st):
    for spec in st.params.get("lettering") or []:
        side, at, base, high = spec["side"], float(spec["at_m"]), float(spec["base_m"]), float(spec["height_m"])
        wall = st.hit(side, at, base + high / 2, spec.get("from_m"))
        if wall is None:
            raise ValueError(f"{st.where}: lettering {spec['text']!r} meets no wall")
        unit, half = high / 6, high * 0.055
        advance = 5.4 * unit
        right = 1 if side in ("front", "right") else -1        # the reader's right along the frame
        start = at - right * (len(spec["text"]) * advance - 1.4 * unit) / 2
        for index, letter in enumerate(spec["text"]):
            if letter != " " and letter not in GLYPHS:
                raise ValueError(f"{st.where}: no glyph for {letter!r}")
            for line in GLYPHS.get(letter, ()):
                points = [(int(p[0]) * unit, int(p[1:]) * unit) for p in line.split()]
                for (x0, y0), (x1, y1) in zip(points, points[1:]):
                    length = hypot(x1 - x0, y1 - y0)
                    ux, uy = (x1 - x0) / length * half, (y1 - y0) / length * half
                    corners = [(x0 - ux - uy, y0 - uy + ux), (x1 + ux - uy, y1 + uy + ux), (x1 + ux + uy, y1 + uy - ux),
                               (x0 - ux + uy, y0 - uy - ux)]
                    st.surfaces.face(spec.get("color", "#4c5056"), [
                        st.point(side, start + right * (index * advance + x), wall, spec.get("out_m", 0.06), base + y) for x, y in corners])


def _window(st, side, at, wall, width, sill, height, offset=0.03, spec=None):
    _glazing(st, st.panel(side, at, wall, width + 1.0), width, sill, height, offset, spec)


def _glazing(st, panel, width, sill, height, offset=0.03, spec=None):
    st.opening(panel, panel.length / 2, width, sill, height, dict(spec or {}, bars=bool((spec or {}).get("bars"))), frame=0.09, offset=offset)
    if (spec or {}).get("bars"):
        return
    panes = 3 if width >= 2.1 else 2 if width >= 1.1 else 1
    for k in range(1, panes):
        f = 0.5 + (k / panes - 0.5) * width / panel.length
        st.surfaces.wall(panel, f - 0.04 / panel.length, f + 0.04 / panel.length, sill, sill + height, st.frame, offset + 0.11)


def _openings(width):
    """A window with a balcony door beside it; behind a wide balcony a door to one room and a wide window to another."""
    if width >= 3.8:
        return [(-width * 0.24, 0.85, "door"), (width * 0.2, 1.7)]
    return [(-0.4, 0.9), (0.45, 0.75, "door")]


def _stack(st, spec, sills):
    if spec.get("kind") == "facet":
        body = st.params["bodies"][spec["body"]]
        ring, face, (t0, t1, d0, d1) = st.octagon(body), spec["face"], body["rect_m"]
        panel = st.facing(ring[face], ring[(face + 1) % 8], st.xz((t0 + t1) / 2, (d0 + d1) / 2))
        _glazing(st, panel, spec["width_m"], float(spec["sill_m"]), spec["height_m"], spec=spec)
        return
    side, at, kind = spec["side"], float(spec["at_m"]), spec.get("kind", "window")
    if side not in SIDES:
        raise ValueError(f"{st.where}: unknown side {side!r}")
    start = spec.get("from_m")
    sills = spec.get("sills_m", sills)
    rail = spec.get("rail", st.rail)

    def wall_at(level):
        wall = st.hit(side, at, spec.get("wall_m", level), start)
        if wall is None:
            raise ValueError(f"{st.where}: {kind} at {at} on the {side} meets no wall at {level:.1f} m")
        return wall

    if kind in ("door", "gate"):
        width, height = spec.get("width_m", 1.3), spec.get("height_m", 2.3)
        low = float(spec.get("sill_m", 0.15))
        panel = st.panel(side, at, wall_at(low + 1), width + 1.0)
        st.opening(panel, panel.length / 2, width, low, height, dict(no_sill=True, panels=spec.get("panels")), frame=0.1, offset=0.06,
                   color=spec.get("color", "#1b1c1e" if kind == "gate" else st.door))
        count = int(spec.get("steps", 0))
        for k in range(count):
            st.block(side, at, wall_at(low + 1), k * 0.3, (k + 1) * 0.3, width + 0.8, -SINK_M, low * (count - k) / count, st.stone)
        return
    if kind == "dormer":
        width, low, height = spec.get("width_m", 1.7), float(spec["sill_m"]), spec.get("height_m", 1.45)
        wall = wall_at(low - 0.9)      # the storey below, which the sheet starts from
        out = float(spec.get("out_m", 0.6))
        st.block(side, at, wall, out - 2.5, out, width, low, low + height, st.wall)
        peak = low + height + width * 0.42
        f = lambda t, out, y: st.point(side, t, wall, out, y)  # noqa: E731
        st.surfaces.face(st.wall, [f(at - width / 2, out, low + height), f(at + width / 2, out, low + height), f(at, out, peak)])
        for s in (-1, 1):
            st.surfaces.face(st.sheet, [f(at + s * (width / 2 + 0.14), out + 0.14, low + height - 0.1), f(at, out + 0.14, peak + 0.04),
                                        f(at, out - 2.5, peak + 0.04), f(at + s * (width / 2 + 0.14), out - 2.5, low + height - 0.1)])
        panel = st.panel(side, at, wall, width + 0.4)
        st.opening(panel, panel.length / 2, width * 0.66, low + 0.25, height - 0.4, dict(no_sill=True, bars=bool(spec.get("bars"))), frame=0.07,
                   offset=out)
        return
    if kind == "roundel":
        level, radius, out = float(spec["sill_m"]), spec.get("width_m", 1.0) / 2, spec.get("out_m", 0.03)
        wall = wall_at(level)
        for r, color, lift in ((radius + spec.get("frame_m", 0.12), st.trim, 0.05), (radius, spec.get("color", st.glass), 0.09)):
            turn = pi if spec.get("half") else 2 * pi
            st.surfaces.face(color, [st.point(side, at + r * cos(turn * k / 20), wall, out + lift, level + r * sin(turn * k / 20))
                                     for k in range(21 if spec.get("half") else 20)])
        return
    if kind == "fin":
        low, high = float(spec["low_m"]), float(spec["high_m"])
        st.block(side, at, wall_at((low + high) / 2), -0.05, spec.get("out_m", 0.3), spec.get("width_m", 0.22), low, high, st.accent)
        return
    levels = spec.get("levels", range(len(sills)))
    for level in levels:
        sill = float(spec.get("sill_m", sills[level]))
        wall = wall_at(sill + 0.6)
        if kind == "window":
            _window(st, side, at, wall, spec.get("width_m", 1.5), sill, spec.get("height_m", 1.4), spec.get("out_m", 0.03),
                    {k: spec[k] for k in ("arched", "surround", "lintel", "bars") if k in spec})
        elif kind == "stair":
            # A landing: two narrow windows with a painted field between them and a wider one beside, as the viewer reads it.
            unit, right = spec.get("width_m", 2.6) / 26, 1 if side in ("front", "right") else -1
            for offset, width, glass in ((-9.5, 7, True), (-3.5, 5, False), (2.5, 7, True), (9.5, 7, False)):
                place = at + right * offset * unit
                if glass:
                    _window(st, side, place, wall, width * unit, sill, 1.45)
                else:
                    st.surfaces.wall(st.panel(side, place, wall, width * unit), 0, 1, sill - 0.08, sill + 1.53, st.accent, 0.05)
        elif kind == "balcony":
            width, deep = spec.get("width_m", 3.0), spec.get("depth_m", 1.2)
            floor, right = sill - 0.95, 1 if side in ("front", "right") else -1
            for offset, wide, *door in spec.get("openings") or _openings(width):
                low, high = (floor + 0.12, 2.2) if door else (sill, 1.4)
                _window(st, side, at + right * offset, wall, wide, low, high)
            for offset in spec.get("pilasters", ()):
                st.surfaces.wall(st.panel(side, at + right * offset, wall, 0.36), 0, 1, floor, floor + 2.6, st.accent, 0.08)
            st.block(side, at, wall, 0, deep, width, floor - 0.2, floor, st.trim)
            if spec.get("bracket"):
                st.block(side, at, wall, 0, deep - 0.05, 0.28, floor - 0.55, floor - 0.2, st.accent)
            for low, high in ((0.1, 0.68), (0.8, 1.05)):           # a tall and a low board with a gap between them
                st.block(side, at, wall, deep - 0.07, deep, width, floor + low, floor + high, rail)
            for s in (-1, 1):                                       # open bars at the ends
                end = at + s * (width / 2 - 0.035)
                st.block(side, end, wall, 0, deep, 0.05, floor + 0.98, floor + 1.05, rail)
                for k in range(1, 5):
                    st.block(side, end, wall, deep * k / 5 - 0.015, deep * k / 5 + 0.015, 0.03, floor, floor + 0.98, rail)
        else:
            raise ValueError(f"{st.where}: unknown stack kind {kind!r}")
    if kind == "balcony" and spec.get("cover"):
        wall, low = wall_at(sills[max(levels)] + 0.6), sills[max(levels)] + 1.85
        st.block(side, at, wall, 0, spec.get("depth_m", 1.2), spec.get("width_m", 3.0), low, low + 0.2, st.wall)
    if kind == "balcony" and spec.get("fins"):
        width, deep = spec.get("width_m", 3.0), spec.get("depth_m", 1.2)
        low, high = sills[min(levels)] - 1.15, sills[max(levels)] + 2.1
        wall = wall_at(sills[max(levels)] + 0.6)
        for s in (-1, 1):
            st.block(side, at + s * (width / 2 + 0.1), wall, 0, deep + 0.1, 0.2, low, high, st.accent)
        st.block(side, at, wall, deep - 0.15, deep + 0.1, width + 0.4, high - 0.3, high, st.accent)
        st.block(side, at, wall, 0, deep, width + 0.4, high - 0.15, high + 0.15, st.wall)


def estate_block(model, frame):
    params, where = frame["params"], f"estate_block {frame['id']}"
    st = _Estate(model, frame, params, where)
    _massing(st)
    _mansards(st)
    _roofs(st)
    _extras(st)
    _caps(st)
    _canopies(st)
    _paint(st)
    _lettering(st)
    sills = [float(v) for v in params.get("sills_m", (2.9, 5.75, 8.6, 11.4))]
    for spec in params.get("stacks") or []:
        _stack(st, spec, sills)
    st.surfaces.finish(model)
    for part in model.parts:
        if "pattern" not in part and "light" not in part and part.get("color", "").lower() == st.glass.lower():
            part["illumination"] = "window"
            if part.get("kind") == "mesh":
                part["samples"] = _pane_samples(part)
    _declare_body(model, sorted(b["height_m"] for b in params["bodies"])[len(params["bodies"]) // 2], dict(kind="flat", height_m=0))


RECIPES = {"estate_block": estate_block}
