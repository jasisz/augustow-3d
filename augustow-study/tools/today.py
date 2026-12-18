"""Street-by-street entries for the present-day city, kept apart from townhouses.py so that both can be edited at once.

`entries(h)` gets the namespace of townhouses.py (h["entry"], h["_estate"], h["_S"], h["street_view"], ...) and returns a
list of architecture entries. A target already made in townhouses.py wins. Notes per street: heritage/TODAY.md.

Wall lines, storeys and roof planes are fitted to the GUGiK surface model; openings are read off Google Street View by
projecting the footprint corners into the panorama, so they are good to about 0.3 m."""
from math import cos, pi, sin, sqrt


def _street_view(street, date="2024-08"):
    return {"name": f"Google Street View, {street}, August 2024 (looked at in a browser; visual reference only, not copied)",
            "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": date, "status": "Estimated"}


def _gugik(h, lon):
    """The 1:5000 sheet under Tartaczna changes at 23.03125 E."""
    if lon < 23.03125:
        return h["_LIPOWIEC"]
    return dict(h["GUGIK"], name="GUGiK NMPT 0.5 m and NMT 1 m, sheet N-34-83-A-c-3-4",
                url="https://www.geoportal.gov.pl/pl/dane/numeryczny-model-pokrycia-terenu-nmpt/")


class _House:
    """Collects roof parts, joinery and chimneys of one house in its street frame (metres: t along the front, d inwards)."""

    def __init__(self, h, frame="#efece4", glass="#4a555b"):
        self.j, self.parts, self.stacks, self.annexes = h["_Joinery"](), [], [], []
        self.block, self.face = self.j.block, self.j.face
        self.frame, self.glass = frame, glass

    def roof(self, kind, ridge, rect, eave, top, **more):
        self.parts.append(dict(kind=kind, ridge=ridge, rect_m=[round(v, 2) for v in rect], eave_m=round(eave, 2), ridge_m=round(top, 2), **more))

    def window(self, side, line, a, b, low, high, panes=2, transom=0, frame=None, out=0.07):
        self.j.window(side, line, (a + b) / 2, b - a, low, high, frame or self.frame, self.glass, panes=panes, transom=transom, out=out)

    def door(self, side, line, at, width, low, high, color, steps=0, frame=None):
        self.face(side, line, at, width + 0.2, low, high + 0.1, frame or self.frame, 0.07, 0.09)
        self.face(side, line, at, width, low, high, color, 0.1, 0.12)
        sign = -1 if side in ("front", "left") else 1
        for k in range(steps):
            a, b = sorted((line, line + sign * (0.9 + 0.3 * (steps - 1 - k))))
            span = (at - width / 2 - 0.2, at + width / 2 + 0.2)
            rect = (*span, a, b) if side in ("front", "back") else (a, b, *span)
            self.block(*rect, -0.5, low * (k + 1) / steps, "#8d8a83")

    def boards(self, side, line, a, b, low, high, color, pattern=None, out=0.04):
        self.face(side, line, (a + b) / 2, b - a, low, high, color, out, 0.06)
        if pattern:
            self.j.blocks[-1]["pattern"] = pattern

    def shed(self, t0, t1, face, y, pitch, eave, slope, line, wall, color, back=False, ridge=None, cheeks=False):
        """A wide dormer under one slope: its roof rises from height y at d=face until it meets the main roof, whose
        eave plane starts at height `eave` on d=line. The far half of the gable part stays buried in the main roof."""
        sign = -1 if back else 1
        near = sign * (face - line)
        meet = (y - pitch * near - eave) / (slope - pitch)
        if ridge:    # keep the buried half from coming out through the opposite slope
            meet = min(meet, (near + (2 * ridge - eave - y) / slope) / 2)
        top, middle = y + pitch * (meet - near), line + sign * meet
        self.roof("gable", "parallel", (t0, t1, *sorted((face, 2 * middle - face))), y, top, color=color, overhang_m=0.35)
        self.block(t0, t1, *sorted((face, line + sign * max(meet, (y - eave) / slope))), eave + slope * near - 0.5, y, wall, color)
        for k in range(8) if cheeks else ():     # board the ends in the dormer's own colour, the gable part uses the house gable's
            a, b = near + (meet - near) * k / 8, near + (meet - near) * (k + 1) / 8
            for t in (t0 - 0.02, t1 + 0.02):
                self.block(t - 0.03, t + 0.03, *sorted((line + sign * a, line + sign * b)), y - 0.05, y + pitch * (a - near) + 0.06, wall)

    def lean(self, side, wall, out, a, b, high, low, color=None, over=0.25):
        """A lean-to roof falling from height `high` on the wall line to `low` at `out`; its other half lies inside the house."""
        span = sorted((out, 2 * wall - out))
        rect = (a, b, *span) if side in ("front", "back") else (*span, a, b)
        self.roof("gable", "parallel" if side in ("front", "back") else "perpendicular", rect, low, high, overhang_m=over,
                  **({"color": color} if color else {}))

    def skylight(self, side, line, at, low, high, eave, slope, color="#56646d"):
        """A roof window on the slope that starts at height `eave` on `line`; low and high are metres in from that line."""
        sign = 1 if side in ("front", "left") else -1
        outer, inner = line + sign * low, line + sign * high
        span, half = sorted((outer, 2 * inner - outer)), 0.12
        rect = (at - half, at + half, *span) if side in ("front", "back") else (*span, at - half, at + half)
        self.roof("gable", "parallel" if side in ("front", "back") else "perpendicular", rect, eave + slope * low + 0.07,
                  eave + slope * high + 0.07, color=color, overhang_m=0)

    def vent(self, side, line, at, depth, eave, slope, color, rise=0.45, width=0.9):
        """The small triangular roof vent of the old Lipowiec cottages, on a slope facing a side wall."""
        sign = 1 if side == "left" else -1
        outer, inner = line + sign * depth, line + sign * (depth + rise / slope + 0.3)
        low = eave + slope * depth
        self.roof("gable", "parallel", (*sorted((outer, inner)), at - width / 2, at + width / 2), low, low + rise, color=color, overhang_m=0.08)

    def chimney(self, t, d, top, size=(0.6, 0.6), color=None):
        self.stacks.append(dict(t_m=t, d_m=d, top_m=top, size_m=list(size), **({"color": color} if color else {})))

    def params(self, eave, colors, over=0.45, **more):
        # The walls stop 0.2 m below the roof's eave plane, so that the wall trim cannot come through the roof;
        # under a gable that strip is filled up again.
        eave = round(eave - 0.2, 2)
        for part in self.parts:
            if part["kind"] in ("gable", "half_hip") and "overhang_m" not in part and part["eave_m"] > eave:
                t0, t1, d0, d1 = part["rect_m"]
                self.block(t0, t1, d0, d1, eave - 0.05, part["eave_m"], colors["wall"], colors["roof"])
        return dict(dict(eave_m=eave, plinth_m=0.4, colors=dict(dict(glass=self.glass, frame=self.frame, trim=colors["wall"]), **colors),
                         cornice=dict(height_m=0.1), storeys=[], front=dict(bays_t_m=[]), annexes=self.annexes,
                         roof=dict(overhang_m=over, parts=self.parts), blocks=self.j.blocks, chimneys=self.stacks), **more)


def _tartaczna(h):
    E, street = [], "ul. Tartaczna, Augustów"

    def add(way, name, anchor, params, measured, seen):
        E.append(h["entry"](way, name, anchor, params, measured, seen, [_street_view(street)]))
        E[-1]["sources"][0] = _gugik(h, anchor[0])

    # The small cottages of the sawmill estate share one plan: 5.8-6.1 x 10 m, the short side to the street, eaves 3.6-3.9 m,
    # ridge 7.2-7.5 m. Nos. 12, 13 and 17 keep the steep hipped roof; nos. 1, 5, 8 and 9 show a gable to the street.
    # --- 12
    o, E0, S = _House(h), 3.69, 3.68 / 2.9
    o.roof("hip", "perpendicular", (0, 5.8, 0, 10), E0, 7.37)
    o.annexes += [dict(rect_m=[5.8, 9, 3.2, 8.1], height_m=2.75, color="#8f6a32", top="#5d4a3a"),
                  dict(rect_m=[2, 6, 10, 12.4], height_m=2.95, color="#3a2b25", top="#57534f")]
    o.lean("right", 5.8, 8.7, 3.6, 7.7, 3.75, 2.8, "#5d4a3a")
    for k in range(3):                                         # the glazed band of the veranda
        o.window("front", 3.6, 5.95 + 0.9 * k, 6.75 + 0.9 * k, 1.15, 2.35, panes=2)
    for k in range(4):
        if k != 1:
            o.window("right", 8.7, 3.7 + k, 4.6 + k, 1.15, 2.35, panes=2)
    o.door("right", 8.7, 5.15, 0.85, 0.3, 2.35, "#7a5a30", 1)
    o.window("right", 5.8, 2.2, 3.1, 1.1, 2.45, 2, 0.68)
    o.window("left", 0, 2.6, 3.6, 1.05, 2.4, 2, 0.68)
    o.window("left", 0, 6.6, 7.6, 1.05, 2.4, 2, 0.68)
    o.window("front", 0, 2.2, 3.4, 1.1, 2.45, 2, 0.68)
    o.vent("right", 5.8, 4.4, 1.25, E0, S, "#4d4b48")
    o.chimney(3.0, 5.6, 7.75, color="#8a4632")
    add(440042655, "Dom, ul. Tartaczna 12", [23.0293170, 53.8534275], o.params(E0, dict(wall="#3a2b25", roof="#55524f", plinth="#6b665e",
        gable="#3a2b25"), walls="timber"),
        "main body 5.8 x 10.0 m, eaves 3.7 m and ridge 7.4 m under a steep hipped roof, a 2.9 m wide side veranda 3 to 3.9 m high and a low 2.2 m rear addition.",
        "dark brown boards on a log house, a small-slate grey hipped roof with a triangular vent on the side slope, a brick chimney stub, "
        "a yellow-brown glazed veranda towards no. 10 and white windows on both long sides. Two tall thujas hide the street wall: "
        "its single window is an estimate after nos. 13 and 17, as are the rear, the veranda door and the second east window.")
    # --- 13
    o, E0, S = _House(h), 3.82, 3.68 / 2.95
    o.roof("hip", "perpendicular", (0, 5.9, 0, 9.9), E0, 7.5)
    o.annexes += [dict(rect_m=[5.9, 9, 3.0, 8.1], height_m=2.85, color="#3b312c", top="#2f5a3c"),
                  dict(rect_m=[2, 6, 9.9, 12.4], height_m=3.0, color="#3b312c", top="#2f5a3c")]
    o.lean("right", 5.9, 8.1, 3.4, 7.7, 3.85, 2.95)
    o.window("front", 0, 0.9, 2.2, 1.35, 2.5, 2, frame="#e9ebe4")
    for a, b in ((0.78, 0.86), (2.24, 2.32)):                  # green casing
        o.boards("front", 0, a, b, 1.2, 2.65, "#3f6f50", out=0.1)
    o.block(0.95, 2.15, -0.32, -0.08, 1.18, 1.38, "#7d4a35", "#c4473b")
    o.window("front", 3.4, 6.05, 7.75, 1.45, 2.5, 2)
    o.door("right", 8.1, 5.6, 0.9, 0.3, 2.4, "#5a3d2c", 1)
    o.window("left", 0, 2.6, 3.6, 1.3, 2.5, 2)
    o.window("left", 0, 6.3, 7.3, 1.3, 2.5, 2)
    o.skylight("left", 0, 6.0, 1.15, 2.0, E0, S)
    o.chimney(3.0, 5.2, 8.35, color="#9c4b37")
    add(440039647, "Dom, ul. Tartaczna 13", [23.0296318, 53.8534665], o.params(E0, dict(wall="#3b312c", roof="#2f5a3c", plinth="#6b665e",
        gable="#3b312c"), walls="timber"),
        "main body 5.9 x 9.9 m, eaves 3.8 m and ridge 7.5 m, a 2.2 m wide side room 3 to 3.9 m high, a 3 m high rear addition.",
        "nearly black horizontal boards, a hipped roof of green tile-patterned sheet, one green-cased window with a flower box to the "
        "street, a side room with one wide window set back under a lean-to roof, a red brick chimney, a roof window on the west slope. "
        "Openings of the west side and the side room door are estimates.")
    # --- 17
    o, E0, S = _House(h, frame="#e4dcc6"), 3.9, 3.6 / 2.9
    red, ochre = "#6b3027", "#b87a35"
    o.roof("hip", "perpendicular", (0, 5.8, 0, 9.9), E0, 7.5, color="#716e67")
    for side, line, spans in (("front", 0, [(1.4, 2.15)]), ("left", 0, [(2.2, 3.0), (6.8, 7.6)]), ("right", 5.8, [(2.1, 2.9), (7.2, 8.0)])):
        for a, b in spans:
            o.boards(side, line, a - 0.16, b + 0.16, 1.0, 2.52, ochre, out=0.06)
            o.window(side, line, a, b, 1.15, 2.4, 2, 0.68)
    for side, line, wide in (("front", 0, 5.8), ("left", 0, 9.9), ("right", 5.8, 9.9), ("back", 9.9, 5.8)):
        o.boards(side, line, 0, wide, 0.3, 0.98, "#6f362b", "timber_upright")
        for at in (0.08, wide - 0.08):
            o.boards(side, line, at - 0.08, at + 0.08, 0.3, 3.5, ochre, out=0.07)
    o.door("right", 5.8, 5.2, 0.95, 0.4, 2.45, "#7a4a2b", 2, frame=ochre)
    o.vent("left", 0, 4.9, 1.1, E0, S, "#716e67")
    o.chimney(2.9, 5.2, 8.1, color="#4b4642")
    add(440039827, "Dom, ul. Tartaczna 17", [23.0302308, 53.8535406], o.params(E0, dict(wall=red, roof="#716e67", plinth="#918c82", gable=red),
        walls="timber", plinth_m=0.3),
        "5.8 x 9.9 m, eaves 3.9 m, hipped roof with a ridge at 7.5 m.",
        "the best preserved cottage of the row: red-brown horizontal boards over a skirt of upright ones, ochre corner boards and window "
        "casings, narrow two-leaf windows, a grey slate hipped roof with a triangular vent, a dark capped chimney. One front window and "
        "one near each street corner were seen; the door and the rear openings are estimates.")
    # --- 8
    o, E0, S = _House(h), 3.6, 3.64 / 2.9
    amber, brown = "#a3752a", "#5b3a22"
    o.roof("gable", "perpendicular", (0, 5.8, 0, 10), E0, 7.24)
    o.annexes += [dict(rect_m=[5.8, 9, 2.9, 8.2], height_m=2.7, color="#6e3327", top="#4d3b35")]
    o.lean("right", 5.8, 8.4, 3.3, 7.8, 3.6, 2.8)
    o.boards("front", 0, 0, 5.8, 0.35, 1.0, amber, "timber_upright")
    for low in (1.0, 2.5, 3.45):
        o.boards("front", 0, 0, 5.8, low, low + 0.1, brown, out=0.07)
    o.boards("front", 0, 1.0, 4.8, 4.55, 4.63, brown, out=0.06)
    o.window("front", 0, 1.0, 2.4, 1.1, 2.4, 2)
    o.window("front", 0, 2.1, 3.6, 3.95, 5.2, 2)
    o.window("front", 3.3, 6.5, 7.6, 1.2, 2.2, 2)
    o.window("left", 0, 4.6, 5.6, 1.15, 2.35, 2)
    o.window("left", 0, 7.8, 8.8, 1.15, 2.35, 2)
    o.door("right", 8.4, 6.6, 0.9, 0.3, 2.35, "#5a3d2c", 1)
    o.vent("right", 5.8, 6.0, 1.0, E0, S, "#4d3b35", rise=0.8, width=1.3)
    o.chimney(2.9, 5.0, 8.0, color="#9c4b37")
    add(440042796, "Dom, ul. Tartaczna 8", [23.0287133, 53.8533528], o.params(E0, dict(wall=amber, roof="#4d3b35", plinth="#6f6a62", gable=amber,
        trim=brown), walls="timber", blank=["back"]),
        "5.8 x 10.0 m, eaves 3.6 m, a gable to the street with the ridge at 7.2 m, a lean-to porch 2.7 to 3.3 m high on the west side.",
        "amber-stained boards, upright on the base and horizontal above, dark brown belts, one wide window on the ground floor and one in "
        "the gable, a dark brown tile-patterned sheet roof with a small side dormer, a brick chimney, a red-brown side porch. "
        "Rear and west openings are estimates.")
    # --- 5
    o, E0 = _House(h, frame="#4a322b"), 3.52
    siding, maroon = "#dddcd5", "#6d302e"
    o.roof("gable", "perpendicular", (0, 6.1, 0, 10.2), E0, 7.38)
    o.annexes += [dict(rect_m=[6.1, 9, 5.0, 10.6], height_m=2.7, color=siding, top=maroon)]
    o.lean("right", 6.1, 8.65, 5.4, 10.2, 3.5, 2.7)
    o.boards("front", 0, 0, 6.1, 0, 0.85, "#6b4038", out=0.05)
    o.window("front", 0, 0.75, 2.15, 1.25, 2.4, 2)
    o.door("front", 0, 2.2, 0.8, 3.75, 5.75, "#4a555b")
    o.window("front", 0, 2.75, 4.15, 4.3, 5.75, 2)
    o.block(0.95, 5.35, -1.05, 0, 3.4, 3.62, siding)           # attic balcony with its upright board rail
    for k in range(23):
        o.block(0.97 + 0.19 * k, 1.07 + 0.19 * k, -1.05, -0.98, 3.65, 4.6, "#4a322b")
    o.block(0.95, 5.35, -1.07, -0.96, 4.6, 4.7, "#4a322b")
    for t in (0.98, 5.32):
        o.block(t - 0.03, t + 0.03, -1.05, 0, 4.0, 4.7, "#4a322b")
    o.block(0.75, 1.65, -1.2, -1.12, 4.6, 5.5, "#d9d9d6")
    for side, line, spans in (("left", 0, [(2.2, 3.4), (6.6, 7.8)]), ("right", 6.1, [(2.2, 3.4)])):
        for a, b in spans:
            o.window(side, line, a, b, 1.25, 2.4, 2)
    o.door("front", 5.4, 7.4, 0.95, 0.5, 2.5, "#5a3d2c", 3)
    o.chimney(3.0, 5.6, 8.0, color="#9c4b37")
    add(440039884, "Dom, ul. Tartaczna 5", [23.0284069, 53.8533149], o.params(E0, dict(wall=siding, roof=maroon, plinth="#6b4038", gable=siding),
        walls="timber", plinth_m=0.85, blank=["back"]),
        "6.1 x 10.2 m, eaves 3.5 m, a gable to the street with the ridge at 7.4 m, a side porch 2.8 to 3.5 m high at the rear.",
        "an old cottage clad in white horizontal siding on a brown base, a maroon sheet roof, an attic balcony with a dark upright board rail "
        "and a satellite dish, one wide window below. The sides, the rear and the porch door are estimates.")
    # --- 9
    o, E0 = _House(h), 3.53
    mint = "#a5d8bf"
    o.roof("gable", "perpendicular", (0, 6.1, 0, 10.2), E0, 7.36)
    o.annexes += [dict(rect_m=[6.1, 10, 4.4, 10.6], height_m=3.4, color=mint, top=mint)]
    o.block(3.6, 9.1, 4.8, 10.2, 3.4, 6.65, mint, "#84403f")
    o.block(3.7, 9.4, 4.55, 10.4, 6.62, 6.78, "#6d3433", "#84403f")
    o.boards("front", 0, 0, 6.1, 1.02, 1.1, "#86bda2", out=0.07)
    o.boards("front", 0, 0, 6.1, 3.3, 3.42, "#86bda2", out=0.1)
    o.window("front", 0, 0.7, 2.2, 1.3, 2.4, 2)
    o.boards("front", 0, 1.75, 2.9, 3.6, 5.85, "#5f9c7c", out=0.06)
    o.boards("front", 0, 2.8, 4.65, 4.55, 5.85, "#5f9c7c", out=0.06)
    o.window("front", 0, 1.9, 2.75, 3.75, 5.7, 1, 0.5)
    o.window("front", 0, 2.95, 4.5, 4.7, 5.7, 2)
    o.window("right", 6.1, 2.8, 4.0, 1.4, 2.5, 3)
    o.door("front", 4.8, 7.9, 1.0, 0.6, 2.7, "#7a4a2b", 4)
    o.window("left", 0, 2.4, 3.6, 1.3, 2.4, 2)
    o.window("left", 0, 6.4, 7.6, 1.3, 2.4, 2)
    o.chimney(6.2, 7.4, 7.7, color="#9c4b37")
    add(440039864, "Dom, ul. Tartaczna 9", [23.0290285, 53.8533918], o.params(E0, dict(wall=mint, roof="#84403f", plinth="#8fc4aa", gable=mint),
        plinth_m=0.5, blank=["back"]),
        "6.1 x 10.2 m, eaves 3.5 m, a gable to the street with the ridge at 7.4 m; the rear side wing is two storeys high with a top of about 6.6 to 7.2 m.",
        "the cottage type plastered mint green, darker green casings, a wide window below and a balcony door with a side window in the gable, "
        "a red sheet roof, a later two-storey wing at the back with the entrance and steps. The west side and the rear are estimates.")
    # --- 1
    o, E0 = _House(h, frame="#d9d5cb"), 3.78
    oxide = "#6f2b25"
    o.roof("gable", "perpendicular", (5.9, 11.9, 0, 10.2), E0, 7.6)
    o.roof("gable", "parallel", (0, 8.9, 3.6, 10.8), 3.5, 7.4)
    o.annexes += [dict(rect_m=[-1, 5.9, 1.2, 4.0], height_m=0.35, color="#8d8a83", top="#8d8a83"),
                  dict(rect_m=[11.9, 14, 3.6, 10.8], height_m=2.6, color=oxide, top="#a9abac"),
                  dict(rect_m=[-1, 6.5, 10.8, 13.4], height_m=3.4, color=oxide, top="#a9abac")]
    o.lean("right", 11.9, 13.85, 4, 10.3, 3.75, 2.7)
    o.lean("front", 4.0, 1.6, 0, 5.9, 3.55, 3.0, color="#4e4a48", over=0.3)
    for t in (0.15, 3.0, 4.3):
        o.block(t - 0.08, t + 0.08, 1.65, 1.81, 0.3, 3.0, "#8f5a33")
    o.block(0.1, 4.3, 1.65, 1.75, 0.35, 1.15, "#4e4a48")
    o.door("front", 4.0, 5.1, 0.95, 0.35, 2.4, "#4a2f26")
    o.window("front", 4.0, 1.4, 3.0, 1.1, 2.3, 2)
    o.window("front", 0, 6.5, 7.9, 1.2, 2.3, 2)
    o.window("front", 0, 8.0, 9.7, 4.2, 5.5, 2)
    for y in (3.35, 4.0):
        o.boards("front", 0, 5.9, 11.9, y, y + 0.1, "#4e1f1b", out=0.07)
    o.window("left", 0, 6.2, 7.6, 1.2, 2.4, 2)
    o.window("left", 0, 6.6, 7.8, 4.2, 5.4, 2)
    o.chimney(3.9, 8.6, 8.1, color="#8a4632")
    add(440039665, "Dom, ul. Tartaczna 1", [23.0278186, 53.8532421], o.params(E0, dict(wall=oxide, roof="#a3a6a8", plinth="#5c5552", gable=oxide),
        walls="timber", blank=["back"]),
        "the street wing is 6.0 m wide with a gable, eaves 3.8 m and ridge 7.6 m; a cross wing 7.2 m deep reaches west with a ridge at 7.3 m; low parts of 3 to 3.5 m in front, behind and to the east.",
        "dark red boards and battens, a pale sheet roof, one window on each floor of the street gable, a dark porch roof on timber posts to its left "
        "with a brown door. Conifers hide the whole west wing: its openings, the porch length, the rear and the sides are estimates.")

    # The semi-detached houses: one shared roof on two footprints. Nos. 14 and 24/26 keep the timber walls, the hipped
    # roof, shed dormers and glazed verandas; nos. 4/6, 16/18 and 20/22 have been plastered.
    def veranda(o, a, b, wood, panes, posts=True):
        o.block(a, b, 0.12, 1.75, 0.2, 3.5, wood)
        o.j.blocks[-1]["pattern"] = "timber"
        o.boards("front", 0.12, a, b, 0.3, 1.1, wood, "timber_upright")
        wide = (b - a - 0.2) / panes
        for k in range(panes):
            o.window("front", 0.12, a + 0.14 + k * wide, a + 0.06 + (k + 1) * wide, 1.2, 2.75, 2, frame="#5a4030")

    # --- 14
    o, E0, S, bark, cement = _House(h), 4.12, 5.05 / 4.05, "#3a2823", "#5c5a57"
    o.roof("hip", "parallel", (0, 19.1, 1.7, 9.8), E0, 9.17)
    o.lean("front", 1.95, 0, 4.4, 14.6, 4.42, 3.5, over=0.4)
    o.annexes += [dict(rect_m=[4.3, 14.8, -0.5, 1.7], height_m=0.35, color="#7d786f", top="#7d786f")]
    veranda(o, 4.5, 7.9, bark, 4)
    veranda(o, 11.4, 14.6, bark, 3)
    for t in (9.5, 14.45):
        o.block(t - 0.09, t + 0.09, 0.1, 0.28, 0.3, 3.5, bark)
    for a, b in ((7.9, 9.5), (9.5, 11.4)):
        o.block(a, b, 0.14, 0.2, 0.35, 1.1, bark)
    o.door("front", 1.7, 8.8, 0.95, 0.35, 2.4, "#2d2320", frame="#5a4030")
    o.door("front", 1.7, 10.4, 0.95, 0.35, 2.4, "#2d2320", frame="#5a4030")
    for a, b in ((1.3, 3.3), (15.6, 17.75)):
        o.window("front", 1.7, a, b, 1.1, 2.6, 2)
    for a, b in ((0, 4.4), (14.6, 19.1)):
        o.boards("front", 1.7, a, b, 0.3, 1.0, bark, "timber_upright")
    for a, b, wa, wb in ((5.0, 8.3, 6.0, 7.8), (10.9, 14.2, 11.4, 13.2)):
        o.shed(a, b, 1.75, 6.0, 0.48, E0, S, 1.7, "#4a3129", cement, ridge=9.17)
        o.window("front", 1.75, wa, wb, 4.5, 5.65, 2 if wa > 9 else 3)
    o.shed(6.3, 12.9, 9.5, 6.5, 0.45, E0, S, 9.8, "#4a3129", cement, back=True, ridge=9.17)
    for a in (7.0, 9.0, 11.2):
        o.window("back", 9.5, a, a + 1.1, 5.1, 6.2, 2)
    for side, line in (("left", 0), ("right", 19.1)):
        for a in (3.2, 6.6):
            o.window(side, line, a, a + 1.4, 1.15, 2.55, 2)
    for a in (1.5, 4.6, 12.8, 16.0):
        o.window("back", 9.8, a, a + 1.4, 1.15, 2.55, 2)
    for t, top in ((4.2, 10.1), (8.3, 10.3), (10.6, 10.3), (14.9, 10.2)):
        o.chimney(t, 5.0, top, (0.75, 0.65), "#8b8069")
    add(440042813, "Dom dwurodzinny, ul. Tartaczna 14", [23.0297633, 53.8534828], o.params(E0, dict(wall=bark, roof=cement, plinth="#6b665e", gable="#4a3129"),
        over=0.5, walls="timber"),
        "19.1 x 8.1 m under one hipped roof, eaves 4.1 m, ridge 9.2 m, with a 10.2 m wide strip of verandas 1.7 m deep under a flatter skirt roof (3.6 m at its edge), two front dormers and one wide rear dormer.",
        "a 1920s semi-detached timber house: near-black brown boards, upright on the base, two glazed verandas flanking the recessed doors, a wide white "
        "window on each flank, two shed dormers, corrugated grey roofing and four yellow-grey brick chimneys. Seen from the street only: "
        "the east flank window repeats the west one, the gable sides and the rear openings are estimates, climbing plants are left out.")
    # --- 24/26: the pair on ways 440042787 (west half) and 440042781 (east half)
    tiles, coal = "#7c4c3e", "#31231f"
    o, E0, S = _House(h), 3.95, 5.05 / 4.0
    o.roof("hip", "parallel", (0, 8.0, 1.7, 9.7), E0, 9.0)
    o.roof("gable", "parallel", (4.0, 9.2, 1.7, 9.7), E0, 9.0)
    o.lean("front", 1.95, 0, 4.4, 9.2, 4.27, 3.4, over=0.4)
    o.annexes += [dict(rect_m=[4.4, 10, -0.5, 1.7], height_m=0.45, color="#86503f", top="#7d786f")]
    veranda(o, 4.5, 8.1, coal, 4)
    o.block(9.2, 9.4, 0.1, 1.7, 0.4, 3.4, coal)
    o.block(8.1, 9.3, 0.14, 0.2, 0.45, 1.15, coal)
    o.door("front", 1.7, 8.7, 0.9, 0.45, 2.5, "#4a342b", frame="#5a4030")
    o.window("front", 1.7, 1.4, 3.2, 1.2, 2.8, 3)
    o.shed(5.0, 8.3, 1.75, 5.9, 0.48, E0, S, 1.7, "#6d3a2c", tiles, ridge=9.0)
    o.window("front", 1.75, 5.6, 7.4, 4.45, 5.55, 3)
    o.shed(5.9, 9.2, 9.5, 6.2, 0.42, E0, S, 9.7, "#6d3a2c", tiles, back=True, ridge=9.0)
    o.window("back", 9.5, 6.9, 8.2, 4.9, 5.9, 2)
    o.skylight("front", 1.7, 3.1, 1.5, 2.4, E0, S, "#a9bcc6")
    o.skylight("left", 0, 5.2, 1.6, 2.4, E0, S, "#a9bcc6")
    for a in (3.4, 6.8):
        o.window("left", 0, a, a + 1.3, 1.2, 2.6, 2)
    for a in (1.6, 5.4):
        o.window("back", 9.7, a, a + 1.3, 1.2, 2.6, 2)
    o.chimney(4.0, 4.7, 10.0, (0.7, 0.65), "#4c413c")
    o.chimney(8.3, 4.7, 10.2, (0.95, 0.65), "#8f4434")
    add(440042781, "Dom dwurodzinny (wschodnia połowa), ul. Tartaczna 26", [23.0317594, 53.8537298], o.params(E0, dict(wall=coal, roof=tiles, plinth="#86503f",
        gable="#6d3a2c"), over=0.5, walls="timber", blank=["right"]),
        "the east half, 9.4 x 8.0 m plus a 1.7 m deep veranda strip, of a semi-detached house with eaves at 3.9 m and a hipped roof with its ridge at 9.0 m; a shed dormer in front and another behind.",
        "near-black brown boards on a reddish base, a wide white three-leaf window, a dark glazed veranda, a brown tile-patterned sheet roof with "
        "roof windows, tall brick chimneys. Two spruces hide most of the veranda: its glazing bars and door are estimates after no. 14, so are the side and the rear.")
    o, E0, S = _House(h), 4.1, 4.9 / 4.0
    o.roof("hip", "parallel", (1.8, 9.8, 1.7, 9.7), E0, 9.0)
    o.roof("gable", "parallel", (0.2, 5.8, 1.7, 9.7), E0, 9.0)
    o.lean("front", 1.95, 0, 0.2, 5.3, 4.4, 3.5, over=0.4)
    o.annexes += [dict(rect_m=[-1, 5.3, -0.5, 1.7], height_m=0.45, color="#86503f", top="#7d786f")]
    o.block(0.1, 1.2, 0.14, 0.2, 0.45, 1.15, coal)
    veranda(o, 1.2, 5.2, coal, 4)
    o.door("front", 1.7, 0.7, 0.9, 0.45, 2.5, "#4a342b", frame="#5a4030")
    o.window("right", 5.2, 0.5, 1.4, 1.3, 2.7, 2, frame="#6b3a2c")
    o.window("front", 1.7, 6.7, 8.1, 1.25, 2.85, 2)
    o.shed(1.3, 4.8, 1.75, 6.0, 0.48, E0, S, 1.7, "#6d3a2c", tiles, ridge=9.0)
    o.window("front", 1.75, 2.0, 3.9, 4.6, 5.7, 3)
    o.shed(0.2, 3.9, 9.5, 6.2, 0.42, E0, S, 9.7, "#6d3a2c", tiles, back=True, ridge=9.0)
    o.window("back", 9.5, 1.2, 2.5, 4.9, 5.9, 2)
    o.skylight("right", 9.8, 5.0, 1.7, 2.5, E0, S, "#a9bcc6")
    for a in (3.4, 6.8):
        o.window("right", 9.8, a, a + 1.3, 1.2, 2.6, 2)
    for a in (2.8, 6.6):
        o.window("back", 9.7, a, a + 1.3, 1.2, 2.6, 2)
    o.chimney(1.2, 4.7, 10.2, (0.75, 0.65), "#8f4434")
    o.chimney(5.8, 4.9, 10.1, (0.6, 0.6), "#8f4434")
    add(440042787, "Dom dwurodzinny (zachodnia połowa), ul. Tartaczna 24/26", [23.0316177, 53.8537123], o.params(E0, dict(wall=coal, roof=tiles, plinth="#86503f",
        gable="#6d3a2c"), over=0.5, walls="timber", blank=["left"]),
        "the west half, 9.8 x 8.0 m plus a 1.7 m deep veranda strip, with eaves at 4.1 m and a hipped roof with its ridge at 9.0 m; a shed dormer in front and another behind.",
        "the same pair as no. 26: near-black boards, a brown tile-patterned sheet roof, a three-leaf dormer window, red brick chimneys, a white window on the "
        "flank. A thuja and a wall of creepers hide the veranda: its glazing and door are estimates after no. 14, so are the side and the rear. The municipal list "
        "names one house, Tartaczna 24 and 26; OpenStreetMap puts number 24 on the gabled villa next door, which is not a 1920s building.")

    # --- 18 and 16
    o, E0, S = _House(h), 4.1, 4.45 / 4.75
    orange, sheet = "#97592f", "#50423d"
    o.roof("gable", "parallel", (0, 6.65, 0, 9.5), E0, 8.55)
    o.shed(0.7, 6.65, 0.55, 6.3, 0.45, E0, S, 0, orange, sheet, ridge=8.55, cheeks=True)
    o.block(0.1, 6.65, 5.2, 9.45, 4.0, 7.75, "#9d9c9a", sheet)
    o.roof("gable", "parallel", (0.1, 6.65, 5.0, 9.45), 7.75, 8.2, color=sheet, overhang_m=0.3)
    for a in (1.6, 4.55):
        o.window("front", 0, a, a + 1.15, 1.3, 2.6, 2)
    for a in (1.85, 5.0):
        o.window("front", 0.55, a, a + 1.1, 4.65, 5.85, 2)
    for a in (1.2, 4.2):
        o.window("back", 9.5, a, a + 1.3, 1.3, 2.6, 2)
        o.window("back", 9.45, a, a + 1.3, 5.2, 6.5, 2)
    o.door("left", 0, 5.4, 0.95, 0.5, 2.5, "#5a3d2c", 3)
    o.window("left", 0, 2.2, 3.4, 1.3, 2.6, 2)
    o.window("left", 0, 4.2, 5.4, 4.9, 6.1, 2)
    add(440042690, "Dom dwurodzinny (wschodnia połowa), ul. Tartaczna 18", [23.0303736, 53.8535583], o.params(E0, dict(wall="#a7a7a5", roof=sheet, plinth="#8a8885",
        gable="#a7a7a5"), blank=["right"]),
        "6.6 x 9.5 m half of a pair, eaves 4.1 m, ridge 8.5 m; a dormer along the whole front (6.3 m at its edge) and the rear raised to 7.8 m.",
        "light grey plaster, two windows on each floor, an orange-brown boarded dormer above a strip of dark brown sheet roof. The east gable and the rear are estimates.")
    o, E0, S = _House(h), 4.1, 4.45 / 4.75
    pink, rust = "#c8a3a0", "#6f544a"
    o.roof("gable", "parallel", (0.2, 7.3, 0, 9.5), E0, 8.55)
    o.shed(0.6, 3.75, 0.6, 5.95, 0.45, E0, S, 0, "#7d4a33", rust, ridge=8.55, cheeks=True)
    o.window("front", 0.6, 0.85, 3.15, 4.55, 5.6, 3)
    o.shed(0.2, 4.7, 9.4, 7.2, 0.2, E0, S, 9.5, pink, rust, back=True, ridge=8.55)
    for a in (0.8, 4.2):
        o.window("front", 0, a, a + 1.4, 1.15, 2.6, 2)
    o.annexes += [dict(rect_m=[7.3, 9, 2.7, 6.9], height_m=0.6, color="#8d8a83", top="#8d8a83")]
    o.lean("right", 7.3, 8.8, 3.2, 6.4, 3.85, 3.1, over=0.1)   # the canopy over the side door, on two braces
    for d in (3.4, 6.2):
        for k in range(8):
            o.block(7.3 + 0.16 * k, 7.5 + 0.16 * k, d - 0.05, d + 0.05, 2.0 + 0.16 * k, 2.2 + 0.16 * k, "#4a3429")
    o.door("right", 7.3, 4.9, 0.95, 0.6, 2.6, "#6a4632")
    o.window("right", 7.3, 3.5, 4.5, 4.9, 6.2, 2)
    for a in (1.0, 4.2):
        o.window("back", 9.5, a, a + 1.3, 1.3, 2.6, 2)
    o.window("back", 9.4, 1.6, 2.9, 5.4, 6.6, 2)
    o.boards("right", 7.3, 0.1, 0.25, 0.3, 3.7, "#8e959a", out=0.14)
    o.chimney(0.1, 4.5, 9.7, (0.9, 0.65), "#8f4434")
    o.chimney(3.7, 4.2, 9.5, (0.6, 0.6), "#7d4636")
    add(440042792, "Dom dwurodzinny (zachodnia połowa), ul. Tartaczna 16", [23.0302660, 53.8535450], o.params(E0, dict(wall=pink, roof=rust, plinth="#b3a7a3",
        gable=pink), blank=["left"]),
        "7.3 x 9.5 m half of a pair, eaves 4.1 m, ridge 8.5 m, a 3.1 m wide front dormer, a wider rear one 7.2 m high, a side canopy 1.4 m deep.",
        "faded pink plaster, two front windows, a triple dormer window under a rusty standing-seam roof, one attic window in the west gable and a boarded canopy on "
        "braces over the side door. The rear is an estimate and the repaired pale strips of the roof are left out.")
    # --- 22 and 20
    o, E0, S = _House(h), 3.95, 4.4 / 5
    board, umber = "#5a392b", "#55463e"
    o.roof("gable", "parallel", (1.5, 8.05, 0, 10), E0, 8.35)
    o.shed(2.9, 8.05, 0.4, 6.05, 0.45, E0, S, 0, board, umber, ridge=8.35, cheeks=True)
    o.shed(2.7, 8.05, 9.9, 6.3, 0.38, E0, S, 10, board, umber, back=True, ridge=8.35, cheeks=True)
    for a in (3.0, 5.95):
        o.window("front", 0, a, a + 1.4, 1.25, 2.65, 2)
    for a in (3.35, 5.85):
        o.window("front", 0.4, a, a + 1.15, 4.4, 5.75, 2)
    for a in (2.6, 5.6):
        o.window("back", 10, a, a + 1.3, 1.25, 2.6, 2)
        o.window("back", 9.9, a + 0.4, a + 1.6, 4.8, 5.9, 2)
    o.annexes += [dict(rect_m=[-1, 1.5, 2.8, 7.2], height_m=2.6, color="#e2dcae", top=umber)]
    o.lean("left", 1.5, 0, 3.2, 6.8, 3.9, 2.8)
    o.door("front", 3.2, 0.8, 0.85, 0.3, 2.3, "#5a3d2c", 1)
    o.window("left", 1.5, 4.2, 5.4, 4.9, 6.1, 2)
    o.window("left", 1.5, 7.6, 8.8, 1.25, 2.6, 2)
    o.chimney(5.0, 4.7, 9.3, (0.5, 0.5), "#93483a")
    o.chimney(8.0, 4.7, 9.5, (0.9, 0.6), "#93483a")
    add(440042789, "Dom dwurodzinny (wschodnia połowa), ul. Tartaczna 22", [23.0309303, 53.8536272], o.params(E0, dict(wall="#e2dcae", roof=umber, plinth="#b9b394",
        gable="#e2dcae"), blank=["right"]),
        "6.7 x 10.0 m half of a pair, eaves 3.9 m, ridge 8.3 m, dormers in front and behind with edges at about 6 m, a low side porch.",
        "pale yellow plaster, white windows, a dark brown boarded dormer with two windows, a brown sheet roof and slim red chimneys. The side porch, the east gable and the rear are estimates.")
    o, E0, S = _House(h, frame="#5d3a2a"), 3.95, 4.5 / 5
    grey = "#b5b2ad"
    o.roof("gable", "parallel", (0.2, 7.5, 0, 10), E0, 8.45)
    o.shed(0.45, 7.2, 0.4, 6.25, 0.42, E0, S, 0, board, umber, ridge=8.45, cheeks=True)
    o.shed(0.8, 7.2, 9.9, 6.45, 0.4, E0, S, 10, board, umber, back=True, ridge=8.45, cheeks=True)
    for a in (1.0, 4.15):
        o.window("front", 0, a, a + 1.4, 1.2, 2.65, 2)
        o.window("front", 0.4, a + 0.35, a + 1.55, 4.4, 5.9, 2)
        o.window("back", 10, a, a + 1.4, 1.25, 2.6, 2)
        o.window("back", 9.9, a, a + 1.3, 4.9, 6.0, 2)
    # West of the gable a later room carries a roofed terrace on posts.
    o.annexes += [dict(rect_m=[7.5, 11, -1, 8.1], height_m=3.3, color=grey, top="#77716a")]
    o.lean("front", 0.1, -0.45, 7.6, 10.7, 3.6, 3.15, over=0.05)
    o.window("front", 0, 7.95, 9.35, 1.2, 2.65, 2)
    for t in (7.8, 9.2, 10.6):
        for d in (0.15, 3.9, 7.75):
            o.block(t - 0.07, t + 0.07, d - 0.07, d + 0.07, 3.3, 5.8, "#5d4032")
    for y in (3.75, 4.2, 4.4):
        o.block(7.8, 10.6, 0.1, 0.16, y, y + 0.1, "#5d4032")
        o.block(10.55, 10.61, 0.15, 7.75, y, y + 0.1, "#5d4032")
    o.roof("gable", "parallel", (7.6, 10.7, 0, 8), 5.8, 7.2, overhang_m=0.25)
    o.window("right", 10.7, 3.0, 4.3, 1.2, 2.6, 2)
    o.chimney(0.35, 4.8, 9.6, (0.7, 0.6), "#93483a")
    o.chimney(3.9, 4.6, 9.4, (0.6, 0.6), "#93483a")
    add(440042782, "Dom dwurodzinny (zachodnia połowa), ul. Tartaczna 20", [23.0308008, 53.8536112], o.params(E0, dict(wall=grey, roof=umber, plinth="#97938d", gable=grey),
        blank=["left"]),
        "7.5 x 10.0 m half of a pair, eaves 3.9 m, ridge 8.4 m, dormers in front and behind; a 3.2 m wide western addition under its own roof at 5.8 to 7.2 m.",
        "light grey plaster with dark brown windows, a brown boarded dormer, and beside it a ground-floor room with a timber-framed terrace on top. The terrace was "
        "an open frame in August 2024 and the survey of May 2025 shows a roof there. The rear, the west side and the terrace rail are estimates.")
    # --- 6 and 4
    o, E0, S = _House(h), 3.9, 4.4 / 5.05
    peach = "#d49a75"
    o.roof("gable", "parallel", (1.5, 8.4, 0, 10.1), E0, 8.3)
    for a in (3.4, 6.5):
        o.window("front", 0, a, a + 1.25, 1.45, 2.7, 2)
        o.block(a, a + 1.25, -0.3, -0.08, 1.25, 1.42, "#5b4038", "#b03a3a")
    o.boards("front", 0, 1.5, 8.6, 3.5, 3.75, "#e9ece9", out=0.1)
    o.annexes += [dict(rect_m=[-1, 1.5, 3.2, 6.9], height_m=2.6, color=peach, top="#a9acad")]
    o.lean("left", 1.5, 0, 3.3, 6.8, 4.2, 2.9)
    o.door("front", 3.3, 0.75, 0.9, 0.3, 2.35, "#5a3d2c", 1)
    o.window("left", 1.5, 4.2, 5.4, 4.9, 6.1, 2)
    for a in (2.8, 5.8):
        o.window("back", 10.1, a, a + 1.3, 1.35, 2.6, 2)
    o.chimney(5.2, 4.9, 9.2, (0.6, 0.6), "#8d8a86")
    add(440042795, "Dom dwurodzinny (wschodnia połowa), ul. Tartaczna 6", [23.0284004, 53.8533141], o.params(E0, dict(wall=peach, roof="#a9acad", plinth="#b98263",
        gable=peach), blank=["right"]),
        "7.1 x 10.1 m half of a pair, eaves 3.9 m, ridge 8.3 m, a low side porch.",
        "peach plaster, two windows with flower boxes, a plain pale sheet roof without dormers. It keeps the original outline of the pair. The side porch door and the rear are estimates.")
    o, E0, S = _House(h), 3.9, 4.4 / 5.05
    raw, slate = "#a09e98", "#44484c"
    # The mapped outline is 7.3 m wide, but the survey and the street view both show the house 10.3 m wide.
    o.roof("gable", "parallel", (0.2, 10.3, 0, 10.1), E0, 8.3)
    o.block(7.2, 10.3, 0, 10.1, -0.5, 3.9, raw, slate)
    o.block(7.3, 10.36, -0.06, 10.16, -0.5, 0.4, "#8c8a85")
    o.shed(1.4, 9.9, 0.03, 5.65, 0.33, E0, S, 0, raw, slate, ridge=8.3)
    o.shed(0.6, 10.0, 10.0, 5.75, 0.28, E0, S, 10.1, raw, slate, back=True, ridge=8.3)
    o.boards("front", 0, 1.4, 9.9, 3.2, 5.4, raw, out=0.05)
    for a, b in ((1.0, 2.2), (3.7, 5.05)):
        o.window("front", 0, a, b, 1.4, 2.75, 2)
    for a, b, frame in ((2.1, 2.75, "#4a3429"), (4.6, 5.4, "#4a3429"), (7.9, 8.75, "#efece4")):
        o.window("front", 0.03, a, b, 4.3, 5.3, 1, frame=frame)
    o.door("front", 0, 8.1, 1.5, 0.5, 2.6, "#33373b", 3)
    o.lean("front", 0, -0.9, 6.8, 9.5, 3.3, 3.0, over=0.05)
    for t in (6.9, 9.4):
        o.block(t - 0.07, t + 0.07, -0.85, -0.71, 0, 3.0, slate)
    o.window("right", 10.3, 4.4, 5.4, 5.0, 6.4, 1)
    for a in (1.4, 4.6, 7.8):
        o.window("back", 10.1, a, a + 1.3, 1.4, 2.7, 2)
        o.window("back", 10.0, a, a + 1.2, 4.2, 5.3, 2)
    o.chimney(0.4, 4.9, 9.0, (0.9, 0.6), "#4e4a48")
    add(440042802, "Dom dwurodzinny (zachodnia połowa), ul. Tartaczna 4", [23.0282848, 53.8532998], o.params(E0, dict(wall=raw, roof=slate, plinth="#8c8a85", gable=raw),
        blank=["left"]),
        "eaves 3.9 m, ridge 8.3 m, a long dormer flush with the front wall with its edge at 5.7 m. The surface model shows a roof about 10.3 m wide against 7.3 m in OpenStreetMap: the extra part is modelled from the survey.",
        "unpainted grey render, an anthracite sheet roof, a long upper storey with three small windows, two windows and a canopied door with geraniums below, one "
        "tall window in the west gable. The rear is an estimate.")

    # --- 25: the house with the arcaded porch
    o = _House(h, frame="#f0eee8")
    log, gable, post, corr, red = "#8c4130", "#97542f", "#6c2e27", "#6e6d69", "#a2453a"
    S = 4.41 / 4.5
    o.roof("gable", "perpendicular", (9.7, 18.7, 1.5, 11.7), 4.13, 8.54)
    o.roof("gable", "parallel", (0, 13.5, 2, 8.8), 4.04, 7.4)
    o.roof("gable", "parallel", (14.9, 28.4, 8.2, 15.1), 4.1, 7.4)
    # The skirt roof over the porch is the visible foot of a hip that disappears behind the gable wall.
    o.roof("hip", "perpendicular", (9.7, 18.7, 0.5, 11.7), 4.05, 8.4, overhang_m=0.6)
    o.annexes += [dict(rect_m=[9.7, 18.75, -1, 1.9], height_m=0.4, color="#8d8a83", top="#8d8a83"),
                  dict(rect_m=[3.9, 9.7, 8.8, 15.2], height_m=3.2, color=log, top="#8b8a87"),
                  dict(rect_m=[16.6, 29, 15.1, 18], height_m=3.4, color="#c98f55", top="#8b8a87")]
    # The gable wall stands 1.5 m back; the roof runs on over it as a deep verge down to the street line.
    for sign in (-1, 1):
        for k in range(30):
            x = 0.08 + 4.75 * k / 30
            o.block(14.2 + sign * x - 0.09, 14.2 + sign * x + 0.09, 0.05, 1.3, 8.36 - S * x - 0.09, 8.54 - S * x + 0.02, "#4d3a33", corr)
    for sign in (-1, 1):                                       # purlin ends under the verge
        o.block(14.2 + sign * 1.9 - 0.09, 14.2 + sign * 1.9 + 0.09, 0.35, 1.5, 6.15, 6.4, post)
    # Sunburst of battens on the boarded gable.
    for k in range(11):
        a = pi * (k + 0.5) / 11
        reach = 0.4
        while reach < 4.2:
            x, y = reach * cos(a), 5.15 + reach * sin(a)
            if y > 8.2 - S * abs(x):
                break
            o.block(14.2 + x - 0.07, 14.2 + x + 0.07, 1.42, 1.47, y - 0.07, y + 0.07, "#4d2a20")
            reach += 0.17
    o.block(13.95, 14.45, 1.4, 1.47, 5.0, 5.28, "#4d2a20")
    # Porch: five posts carrying four round arches.
    posts = [10.0, 12.1, 14.2, 16.3, 18.4]
    for t in posts:
        o.block(t - 0.13, t + 0.13, 0.12, 0.38, 0.3, 3.3, post)
        o.block(t - 0.19, t + 0.19, 0.06, 0.44, 0.3, 0.85, post)
    for d in (0.25, 1.75):
        o.block(9.8, 18.6, d - 0.1, d + 0.1, 3.28, 3.6, post)
    for a, b in zip(posts, posts[1:]):
        half = (b - a) / 2 - 0.1
        for k in range(12):
            x = half * ((k + 0.5) / 6 - 1)
            o.block((a + b) / 2 + x - half / 12, (a + b) / 2 + x + half / 12, 0.18, 0.32, 2.35 + 0.8 * sqrt(1 - (x / half) ** 2), 3.3, post)
    for a, b in ((11.2, 12.6), (16.3, 17.7)):
        o.boards("front", 1.9, a - 0.14, b + 0.14, 1.1, 2.85, post, out=0.06)
        o.window("front", 1.9, a, b, 1.2, 2.75, 2)
    o.door("front", 1.9, 14.3, 1.0, 0.4, 2.5, "#4a2f26", frame=post)
    for a, b, panes in ((1.6, 3.8, 3), (5.9, 8.1, 3), (8.75, 9.45, 1)):
        o.boards("front", 2, a - 0.14, b + 0.14, 1.1, 2.85, post, out=0.06)
        o.window("front", 2, a, b, 1.2, 2.75, panes)
    ochre, coral = "#d8a35c", "#b04f44"                        # the east wing is plastered in two colours
    for a, b, color in ((18.7, 23.5, ochre), (23.5, 28.4, coral)):
        o.boards("front", 8.2, a, b, 0, 4.0, color)
        o.boards("back", 15.1, a, b, 0, 4.0, color)
    o.boards("right", 18.7, 1.9, 8.2, 0, 4.0, ochre)
    o.boards("right", 28.4, 8.2, 15.1, 0, 4.0, coral)
    for a in (20.5, 24.6):
        o.window("front", 8.2, a, a + 1.7, 1.2, 2.65, 3)
    o.window("right", 18.7, 4.2, 5.6, 1.2, 2.65, 2)
    o.window("right", 28.4, 10.4, 12.0, 1.2, 2.65, 2)
    o.window("left", 0, 4.2, 5.6, 1.2, 2.75, 2)
    o.window("left", 0, 4.6, 5.8, 4.7, 5.8, 2)
    for t, line in ((2.6, 3.43), (7.3, 3.43), (21.0, 9.65), (25.6, 9.65)):
        o.window("front", line, t - 0.3, t + 0.3, 5.72, 6.1, 1, frame="#4a3a33")
    for t, top, d in ((4.9, 8.5, 5.2), (10.0, 8.5, 5.0)):
        o.chimney(t, d, top, (0.75, 0.65), red)
    o.chimney(14.3, 10.8, 9.3, (0.9, 0.7), "#4e4743")
    p = o.params(4.04, dict(wall=log, roof=corr, plinth="#6b4038", gable=gable, trim=post), walls="timber", plinth_m=0.6, blank=["back"])
    p["roof"]["dormers"] = [dict(t_m=t, width_m=1.0, height_m=0.75, up=0.42, part=part, kind="shed", color="#57403a")
                            for t, part in ((2.6, 1), (7.3, 1), (21.0, 2), (25.6, 2))]
    add(440039702, "Dom z arkadowym gankiem, ul. Tartaczna 25", [23.0346271, 53.8540872], p,
        "a 9.0 m wide gabled middle with the ridge at 8.5 m running back from the street line, a west wing 6.8 m deep and an east wing set back 8.2 m, both with eaves at 4.1 m and ridges at 7.4 m, flat parts of 3.1 to 3.5 m behind.",
        "a 1928 timber house: red-brown rounded boards, a full-width porch of five posts and four round arches under its own skirt roof, above it a boarded gable with a sunburst of battens, "
        "set back under a deep verge; three-leaf white windows, grey corrugated roofing with small shed dormers, red chimneys; the east wing is plastered ochre and coral. "
        "The number of arches is read through shrubs. The door behind the porch, the side and rear openings and the exact line between the two plaster colours are estimates.")

    # --- 36: the mapped outline lies about 1 m west and 0.9 m south of the roof in the survey, so the walls are built from the survey.
    o = _House(h, frame="#43362f")
    white, worn = "#e2e2dd", "#7d4a43"
    S = 1.24
    o.annexes += [dict(rect_m=[-2, 12, -2, 12], height_m=0.15, color="#8d8a83", top="#8d8a83")]
    for rect in ((3.3, 8.6, -1.0, 5.3), (0.9, 11.3, 2.9, 7.8)):
        o.block(*rect, -0.5, 3.4, white)
        o.j.blocks[-1]["pattern"] = "timber"
        a, b, c, d = rect
        o.block(a - 0.04, b + 0.04, c - 0.04, d + 0.04, -0.5, 0.35, "#4a4542")
    o.roof("half_hip", "perpendicular", (3.3, 8.6, -0.45, 5.3), 3.45, 6.8, hip_from=0.72, overhang_m=0.5)
    o.roof("half_hip", "parallel", (1.4, 10.8, 2.9, 7.8), 3.45, 6.55, hip_from=0.72, overhang_m=0.5)
    for rect, along, top in (((3.3, 8.6, -1.0, 5.3), "perpendicular", 6.75), ((0.9, 11.3, 2.9, 7.8), "parallel", 6.5)):
        o.roof("hip", along, rect, 3.4, top, overhang_m=0.5)   # its foot shows as the skirt below the clipped gables
    for k in range(6):                                         # rafter ends under the front skirt
        o.block(3.3 + 1.0 * k, 3.42 + 1.0 * k, -1.45, -1.0, 2.72, 2.88, "#4a342b")
    o.boards("front", 2.9, 0.95, 3.25, 0.1, 3.0, "#a98d68", out=0.05)
    o.door("front", 2.9, 1.8, 0.95, 0.3, 2.4, "#23262b", 1)
    o.window("left", 3.3, 0.9, 1.6, 1.3, 2.7, 1)
    o.window("right", 8.6, 0.6, 1.9, 1.3, 2.6, 2)
    o.window("front", 2.9, 9.4, 10.6, 1.3, 2.6, 2)
    o.window("right", 10.8, 4.8, 5.9, 4.25, 5.3, 2)
    for a in (2.0, 5.2, 8.6):
        o.window("back", 7.8, a, a + 1.2, 1.3, 2.6, 2)
    o.chimney(5.95, 1.2, 8.1, (0.35, 0.35), "#b9bcbd")
    add(440042791, "Dom, ul. Tartaczna 36", [23.0343192, 53.8540509], o.params(3.4, dict(wall=white, roof=worn, plinth="#4a4542", gable=white), walls="timber"),
        "two crossing wings 5.3 and 4.9 m wide, eaves about 3.4 m, ridges 6.8 and 6.5 m, clipped gables above narrow skirt roofs. The roof in the survey lies about 1 m away from the mapped outline and the model follows the survey.",
        "an old house clad in white horizontal siding, its blank gable standing right on the pavement, worn maroon sheet roofing, a steel flue, the entrance in the inner corner beside a fence. "
        "The west gable window was seen from a distance; the rear and the wall openings towards no. 38 are estimates.")

    # --- 28, set back behind an orchard
    o, E0, S = _House(h), 3.52, 4.7 / 4.65
    sand, plum = "#c9bfa6", "#6e4a43"
    o.roof("gable", "parallel", (2.2, 15.4, 0, 9.3), E0, 8.22)
    o.shed(3.3, 6.7, 0.5, 6.0, 0.22, E0, S, 0, sand, plum, ridge=8.22)
    o.window("front", 0.5, 4.8, 6.1, 4.55, 5.75, 2)
    for a in (3.2, 6.2, 10.2, 13.0):
        o.window("front", 0, a, a + 1.2, 1.2, 2.5, 2)
    o.door("front", 0, 8.9, 1.0, 0.4, 2.45, "#5a3d2c", 2)
    for a in (3.2, 7.0, 11.0):
        o.window("back", 9.3, a, a + 1.2, 1.2, 2.5, 2)
    o.annexes += [dict(rect_m=[-1, 2.2, 2.2, 6.4], height_m=2.7, color=sand, top=plum), dict(rect_m=[15.4, 18, 2.9, 7.2], height_m=3.0, color=sand, top=plum)]
    o.lean("left", 2.2, 0, 2.6, 6.0, 3.6, 2.8)
    o.lean("right", 15.4, 17.5, 3.3, 6.8, 3.7, 3.0)
    for side, line in (("left", 2.2), ("right", 15.4)):
        o.window(side, line, 4.0, 5.2, 4.5, 5.7, 2)
    o.chimney(5.3, 4.8, 9.1, (0.9, 0.6), "#7d6f66")
    o.chimney(12.6, 4.8, 9.1, (0.7, 0.6), "#5b504b")
    add(440042662, "Dom, ul. Tartaczna 28", [23.0322986, 53.8538002], o.params(E0, dict(wall=sand, roof=plum, plinth="#8d877b", gable="#5b3f36")),
        "main body 13.2 x 9.3 m, eaves 3.5 m, ridge 8.2 m along the street, one front dormer 3.4 m wide, low porches at both ends.",
        "only the roof shows above the orchard: plum-brown sheet, a sand-coloured shed dormer with one white window, two chimneys. The length and the two end porches suggest an old "
        "semi-detached house like nos. 14 and 24/26. All walls, doors and ground-floor windows are estimates.")

    # --- 23: the corner shop
    o = _House(h, frame="#33373a")
    cream, moss, rim = "#dcc99c", "#3c5638", "#55705c"
    o.block(-1.6, 18.3, -1.1, 5.9, 3.2, 3.55, rim, "#6f7172")
    for t, out in ((0, -1), (16.7, 1)):                        # end walls lean outwards towards the eaves
        for k in range(8):
            a, b = sorted((t - out * 0.25, t + out * (0.05 + 0.12 * k)))
            o.block(a, b, -0.15 - 0.09 * k, 5.6, 0.4 * k, 0.4 * (k + 1), cream)
    o.boards("front", 0, 0.25, 16.45, 0, 1.5, moss, "brick", out=0.06)
    o.window("front", 0, 1.5, 4.9, 2.1, 2.75, 3)
    o.window("front", 0, 7.7, 10.1, 1.15, 2.7, 2)
    o.door("front", 0, 11.35, 1.15, 0.1, 2.35, "#dfe3e4", frame="#f0f0ee")
    o.face("front", 0, 11.35, 0.75, 0.9, 2.15, "#4a555b", 0.13, 0.14)
    o.face("front", 0, 11.35, 1.15, 2.4, 2.72, "#4a555b", 0.13, 0.14)
    o.window("front", 0, 12.5, 15.0, 2.1, 2.75, 3)
    for k in range(7):                                         # the empty billboard frame on the roof
        o.block(5.85 + 1.07 * k, 5.93 + 1.07 * k, 0.5, 0.58, 3.5, 5.45, "#6d7376")
    o.block(5.85, 12.35, 0.42, 0.5, 4.1, 5.5, "#9aa3a8")
    o.door("back", 5.6, 4.0, 1.0, 0.1, 2.2, "#55705c")
    add(440039779, "Pawilon handlowy, ul. Tartaczna 23", [23.0337986, 53.8539895], dict(o.params(3.4, dict(wall=cream, roof="#6f7172", plinth=moss)),
        roof=dict(overhang_m=0.3, parts=[dict(kind="flat", ridge_m=3.4)])),
        "16.7 x 5.6 m, flat roof at about 3.5 m.",
        "a single-storey shop pavilion with cream plaster, a band of dark green ceramic tiles below the windows, strip windows under a deep flat canopy with a green edge, end walls that lean outwards, "
        "a white door and an empty billboard on the roof. The canopy depth and the rear are estimates.")
    return E


class _Flats:
    """A four-storey large-panel block of ul. Chreptowicza after insulation. Windows are `estate_block` stacks; balcony
    towers, porches and roof vents are loose blocks. A side wall may run slightly askew: `line` gives its place per side."""
    SILLS = [2.05, 4.75, 7.45, 10.15]
    FLOORS = [1.2, 3.9, 6.6, 9.3]
    WALL, GREY, RIM = "#d4d2ce", "#a5a3a2", "#4b4d50"

    def __init__(self, h, accent, rail, line):
        self.j = h["_Joinery"]()
        self.stacks, self.paint, self.signs, self.accent, self.rail, self.line = [], [], [], accent, rail, line

    def box(self, side, a, b, out0, out1, low, high, color, top=None):
        """A box standing from out0 to out1 before the wall."""
        wall = self.line(side, (a + b) / 2)
        sign = -1 if side in ("front", "left") else 1
        c, d = sorted((wall + sign * out0, wall + sign * out1))
        self.j.block(*((a, b, c, d) if side in ("front", "back") else (c, d, a, b)), low, high, color, top)

    def windows(self, side, *bays, sills=None, height=1.35):
        for at, width in bays:
            self.stacks.append(dict(side=side, kind="window", at_m=round(at, 2), width_m=width, height_m=height, sills_m=sills or self.SILLS))

    def field(self, side, a, b, low, high, color):
        n = max(1, int((b - a) / 1.5 + 0.5))                    # short pieces follow a wall that is not square to the frame
        for k in range(n):
            self.paint.append(dict(side=side, from_m=round(a + (b - a) * k / n - 0.02 * (k > 0), 3), to_m=round(a + (b - a) * (k + 1) / n + 0.02 * (k < n - 1), 3),
                                   low_m=low, high_m=high, color=color, offset_m=0.02))

    def squares(self, side, a, b):
        for low in (9.1, 6.35, 3.6):
            self.field(side, a, b, low, low + 0.88, self.accent)

    def sign(self, side, at, text, base, high=0.5):
        self.signs.append(dict(side=side, at_m=at, base_m=base, height_m=high, text=text, color="#5a5c60"))

    def stairs(self, side, a, window):
        """Three painted squares on the landings with a little window in the lower corner on the viewer's right."""
        for low in (3.8, 6.5, 9.2):
            self.field(side, a, a + 1.7, low, low + 1.8, self.accent)
        self.windows(side, (window, 0.72), sills=[3.83, 6.53, 9.23], height=0.68)

    def porch(self, side, a, b, deep, door):
        """A closed porch: door on the viewer's left, letter boxes on the right, a post and a flat roof with a dark edge."""
        self.box(side, a + 0.3, b - 0.15, 0, deep - 0.55, -0.5, 2.5, "#c9c7c3")
        self.box(side, a, b, 0, deep, 2.5, 2.8, self.RIM, "#77787a")
        self.box(side, a + 0.1, b - 0.1, 0, deep - 0.05, -0.5, 0.2, "#a19e98")
        other = a + b - door
        self.box(side, door - 0.6, door + 0.6, deep - 0.55, deep - 0.5, 0.2, 2.35, "#34373a")
        self.box(side, door - 0.1, door - 0.04, deep - 0.5, deep - 0.46, 0.2, 2.35, "#8d9092")
        self.box(side, other - 0.3, other + 0.3, deep - 0.55, deep - 0.5, 0.95, 1.85, "#e4e3e0")
        for t in (a + 0.2, b - 0.2):
            self.box(side, t - 0.05, t + 0.05, deep - 0.25, deep - 0.15, 0.2, 2.5, "#3b3d40")

    def tower(self, side, a, b, deep, pier, parts, bars=True):
        """Balconies one above another from a to b. `pier` is the end with the painted upright, `parts` the flats on a
        floor: (from, to, window centre, window width, door centre). A board fills the railing, bars its pier end."""
        sign = 1 if pier > a else -1
        self.box(side, *sorted((pier, pier + sign * 0.36)), 0, deep + 0.08, 0.55, 12.4, self.accent)
        self.box(side, a, b, 0, deep, 12.2, 12.4, self.GREY, "#77787a")
        rim = a if sign > 0 else b - 0.12
        self.box(side, rim, rim + 0.12, deep - 0.12, deep, 1.0, 12.2, self.accent)
        for low in self.FLOORS:
            self.box(side, a, b, 0, deep, low - 0.2, low, "#bdbbb7")
        for c, d, window, width, door in parts:
            if c > a + 0.1:
                self.box(side, c - 0.06, c + 0.06, 0, deep - 0.1, 1.0, 12.2, self.WALL)
                self.box(side, c - 0.06, c + 0.06, deep - 0.1, deep + 0.02, 1.0, 12.2, self.accent)
            split = (d - (d - c) * 0.28 if sign > 0 else c + (d - c) * 0.28) if bars else (d if sign > 0 else c)
            board, grid = ((c, split), (split, d)) if sign > 0 else ((split, d), (c, split))
            for low in self.FLOORS:
                self.box(side, *board, deep - 0.05, deep, low + 0.08, low + 0.95, self.rail)
                self.box(side, c, d, deep - 0.06, deep + 0.01, low + 0.99, low + 1.04, "#3b3d40")
                if bars:
                    self.box(side, *grid, deep - 0.04, deep - 0.01, low + 0.08, low + 0.12, "#3b3d40")
                    n = int((grid[1] - grid[0]) / 0.16)
                    for k in range(1, n + 1):
                        t = grid[0] + (grid[1] - grid[0]) * k / (n + 1)
                        self.box(side, t - 0.012, t + 0.012, deep - 0.04, deep - 0.01, low + 0.1, low + 1.0, "#3b3d40")
            self.windows(side, (window, width))
            self.windows(side, (door, 0.8), sills=[v + 0.1 for v in self.FLOORS], height=2.15)

    def holes(self, side, a, b, level=12.35, step=1.35):
        """The row of small vents under the roof."""
        n = int((b - a) / step)
        for k in range(n + 1):
            t = a + (b - a) * k / n
            self.box(side, t - 0.09, t + 0.09, 0, 0.05, level, level + 0.18, "#3f4144")

    def cellar(self, side, *places):
        for t in places:
            self.box(side, t - 0.45, t + 0.45, 0, 0.09, 0.22, 0.66, "#e6e5e1")
            self.box(side, t - 0.37, t + 0.37, 0, 0.11, 0.29, 0.59, "#33383c")

    def entry(self, h, way, name, anchor, rect, vents, measured, seen):
        for t, d in vents:
            self.j.block(t - 0.4, t + 0.4, d - 0.55, d + 0.55, 12.9, 13.6, "#8d8a86", "#6c6e70")
            for k in (-0.25, 0.25):
                self.j.block(t - 0.17, t + 0.17, d + k - 0.17, d + k + 0.17, 13.6, 13.9, "#9a4a3b")
        e = h["entry"](way, name, anchor, dict(
            base_m=0.3, sills_m=self.SILLS, lettering=self.signs,
            colors=dict(wall=self.WALL, trim="#f1f1ee", roof="#6a6b6c", glass="#5d6f7a", sheet="#55575a", plinth="#5b5957", base=self.GREY,
                        frame="#f3f3f1", accent=self.accent, rail=self.rail),
            bodies=[dict(rect_m=rect, height_m=13.2, plinth_m=0.75)], stacks=self.stacks, paint=self.paint, blocks=self.j.blocks), measured, seen, [])
        e["recipe"] = "estate_block"
        e["evidence"] = e["evidence"].replace("Read off the photograph(s) and estimated:", "Seen in street-level panoramas, or estimated where said so:")
        e["sources"][1:1] = [
            dict(_street_view("ul. Chreptowicza and the car parks behind it", "2024-09"),
                 name="Google Street View, ul. Chreptowicza and the car parks behind it, 2024-2026 (looked at in a browser; visual reference only, not copied)"),
            dict(_street_view("", "2019-07"), name="User panoramas of July 2019 in Google Maps, courtyards of nos. 9-13 (looked at in a browser; visual reference only, not copied)",
                 license="(c) the photographer; consulted as reference")]
        return e


def _chreptowicza(h):
    """Nos. 5-13 of 1980s large panels: three long blocks (5, 9, 13) with two staircases and their end to the street, two
    short ones (7, 11) with one. Each colour scheme is its own; the plan of a type is the same."""
    E = []

    def long(way, number, anchor, accent, rail, shift, left, right, west, two_lines, signs, vents, seen):
        def line(side, at):
            if side in ("front", "back"):
                return 0 if side == "front" else 29.3
            near, (a, b) = west if side == "left" else 11.15, left if side == "left" else right
            return near if at < 5 + min(shift, 0) else a + (b - a) * (at - 5) / 24.3
        o = _Flats(h, accent, rail, line)
        s, n = shift, 29.2 + min(shift, 0) / 2
        # Entrance side (west), read off no. 5 where it stands free.
        o.windows("left", (27.7 + s, 1.3), (25.1 + s, 1.0), (19.8 + s, 1.0), (17.1 + s, 1.3), (14.2 + s, 1.3), (11.45 + s, 1.0), (6.15 + s, 1.05))
        for a in (7.9, 21.6):
            o.stairs("left", a + s, a + s + 0.37)
            o.porch("left", a + s - 0.45, a + s + 2.75, 3.0, a + s + 1.75)
            for k in (0.6, 1.15):
                o.box("left", a + s + k - 0.08, a + s + k + 0.08, 0, 0.05, 11.3, 11.46, "#3f4144")
        o.field("left", 5.5, n, 11.65, 12.95, o.GREY)
        o.field("left", n - 0.9, n, 1.7, 11.65, o.GREY)
        o.field("left", 5.5, n, 0.78, 1.7, o.GREY)
        o.holes("left", 6.0, n - 1.2)
        o.cellar("left", 27.6 + s, 25.1 + s, 19.6 + s, 14.2 + s)
        # Garden side (east): one single and one double balcony tower, each with its upright on the north.
        o.windows("right", (6.4 + s / 2, 0.9), (14.1 + s, 0.9), (27.85 + s, 1.2))
        o.tower("right", 7.75 + s, 13.15 + s, 1.25, 13.15 + s, [(7.75 + s, 13.15 + s, 9.85 + s, 1.45, 11.1 + s)])
        o.tower("right", 15.8 + s, 26.7 + s, 1.25, 26.7 + s, [(15.8 + s, 21.1 + s, 17.7 + s, 2.1, 19.35 + s), (21.1 + s, 26.7 + s, 23.3 + s, 2.6, 25.25 + s)])
        o.holes("right", 27.4 + s, 28.6 + s, step=0.9)
        o.cellar("right", 10.5 + s, 18.5 + s, 24.0 + s, 27.9 + s)
        # Street end and the two blank walls beside it, blank north gable.
        o.windows("front", (1.35, 1.3), (4.05, 1.05))
        o.tower("front", 5.3, 10.75, 1.0, 10.75, [(5.3, 10.75, 7.4, 2.4, 9.15)], bars=False)
        o.holes("front", 0.9, 10.2)
        o.cellar("front", 1.7, 4.1, 8.2)
        o.squares("right", 0.25, 1.95)
        o.field("back", 0.9 + left[1] - 1.0, right[1] - 0.05, 0.78, 1.0, o.GREY)
        if two_lines:
            o.sign("right", 2.2, "CHREPTOWICZA", 10.75, 0.42)
            o.sign("right", 3.9, str(number), 10.1, 0.42)
        else:
            o.sign("right", 2.6, f"CHREPTOWICZA {number}", 10.75, 0.38)
        if "west" in signs:
            o.sign("left", 2.35, f"CHREPTOWICZA {number}", 10.8, 0.38)
        if "north" in signs:
            o.sign("back", 3.7, f"CHREPTOWICZA {number}", 8.3, 0.42)
            o.squares("back", 1.35, 3.1)
        if "door" in signs:
            o.sign("left", 27.2, "CHREPTOWICZA", 3.8, 0.24)
            o.sign("left", 26.4, str(number), 3.15, 0.42)
        E.append(o.entry(h, way, f"Blok, ul. Chreptowicza {number}", anchor, [-1, 12, -1, 31], vents,
            "walls 13.2 m high, balcony towers 12.4 m, 1.0-1.3 m deep; porches 2.8 m high and about 3 m deep.", seen))

    def short(way, number, anchor, accent, rail, west_end, seen):
        o = _Flats(h, accent, rail, lambda side, at: dict(front=0, back=9.95, left=0, right=16.55)[side])
        o.windows("back", (1.65, 1.45), (4.45, 1.05), (9.6, 1.0), (12.3, 1.25), (14.95, 1.25))
        o.stairs("back", 6.14, 6.51)
        o.porch("back", 5.5, 8.7, 2.4, 7.75)
        for t in (6.7, 7.25):
            o.box("back", t - 0.08, t + 0.08, 0, 0.05, 11.3, 11.46, "#3f4144")
        o.field("back", 0.05, 16.5, 11.65, 12.95, o.GREY)
        o.field("back", 0.05, 0.9, 1.7, 11.65, o.GREY)
        o.field("back", 0.05, 16.5, 0.78, 1.7, o.GREY)
        o.holes("back", 0.9, 15.8)
        o.cellar("back", 1.5, 3.0, 4.6, 12.3)
        o.windows("front", (1.65, 1.2), (14.85, 1.2))
        o.tower("front", 2.95, 13.3, 1.0, 13.3, [(2.95, 8.1, 5.8, 1.5, 7.2), (8.1, 13.3, 10.9, 1.5, 12.3)])
        o.holes("front", 0.9, 15.7)
        o.cellar("front", 1.6, 5.6, 10.8, 14.9)
        if west_end:
            o.sign("left", 5.6, f"CHREPTOWICZA {number}", 8.3)
            o.squares("left", 0.35, 2.05)
        E.append(o.entry(h, way, f"Blok, ul. Chreptowicza {number}", anchor, [-1, 18, -1, 11], [(5.2, 6.9), (8.6, 6.9)],
            "16.5 x 10 m, walls 13.2 m high, a balcony tower 10.6 m wide and 1 m deep on the street side, porch 2.8 m high.", seen))

    common = ("Four storeys on a half-sunk cellar. West side: two porches, landings marked by painted squares with a small window, seven windows a floor. East side: a single and a double stack of balconies, each "
              "closed on the north by a painted upright. The street end has two windows and a balcony stack with its upright on the right; the wall pieces around the corner and the north gable have no windows. ")
    long(244143004, 5, [22.9742605, 53.8367852], "#8e3848", "#f1f0ec", 0, (1.1, 1.0), (10.7, 10.6), 0.0, True, ("west", "north", "door"), [(3.9, 7.4), (3.9, 11.0), (3.9, 15.7), (3.9, 21.2), (3.9, 24.4), (3.9, 28.9)],
         common + "Light and middle grey plaster, maroon accents, white railing boards. Seen: the whole west side, the east side and the north gable. The street end is mostly behind trees; its window widths are estimates.")
    short(244143002, 7, [22.9747707, 53.8367445], "#d9634e", "#d9dcdd", False,
         "four storeys, one staircase. North side: a porch, three coral squares on the landings, two windows a floor to the viewer's right of them and three to the left (the outermost one mostly behind a birch). "
         "Street side: a double balcony stack with a coral upright on the right and a window at each end, glimpsed between trees; the western window and the glazing behind the balconies are estimates. The two end walls were not "
         "seen; they are left blank and unsigned by analogy with no. 11.")
    long(244143007, 9, [22.9751297, 53.8367159], "#dd5a35", "#a9b4ba", -0.15, (0.8, 1.4), (10.3, 10.9), 0.0, False, ("north",), [(3.9, 7.4), (3.9, 10.9), (3.9, 15.8), (3.9, 21.2), (3.9, 24.3), (3.9, 29.0 - 0.3)],
         common + "Grey plaster, orange accents, blue-grey railing boards. Seen: the east side, the street end and the squares and sign on the north gable; the west side stands behind trees, its porches and ground-floor windows show, "
         "the rest follows no. 5. The west wall piece by the street was not seen and has no sign here.")
    short(244143006, 11, [22.9757129, 53.8366704], "#93ab35", "#e6e7e5", True,
         "four storeys, one staircase. North side: a porch, three green squares on the landings, two windows a floor to the viewer's right and three to the left. West end: blank, with the address and three green squares. "
         "Street side: a double balcony stack with light boards and a pale green upright on the right, a window beyond it. Trees hide most of the street side: its western window and the glazing behind the balconies are estimates. The east end was "
         "not seen and is left blank.")
    long(244143005, 13, [22.9760682, 53.8366434], "#a7bd48", "#d5d9da", -0.6, (0.45, 0.4), (9.9, 9.9), 0.1, True, (), [(3.9, 6.7), (3.9, 10.3), (3.9, 15.2), (3.7, 20.4), (3.9, 23.5), (3.9, 28.3)],
         common + "The survey puts the walls about 0.6 m south and 0.4 m east of the mapped outline. In 2019 the panels were still bare; by September 2024 the block was plastered light grey with lime squares (west side seen). The east side was only "
         "seen in 2019, half behind spruces: the balconies follow it, the present accent on the uprights, the railing boards and the two-line sign there are estimates. The north gable was not seen and is left blank.")
    return E


def _rajgrodzka(h):
    """Both sides from ul. Polna to ul. Kwaśna. Mostly one plan: a storey-high house 9-11 m wide and 7-9 m deep with the ridge
    along the street at 7-8 m and an enclosed porch before the door. Between them stand three cube houses of the 1970s or so."""
    E, street = [], "ul. Rajgrodzka, Augustów"
    view = dict(_street_view(street, "2024-09"), name=f"Google Street View, {street}, September 2024, with July 2012 where trees have grown since (looked at in a browser; visual reference only, not copied)")

    def add(way, name, anchor, params, measured, seen, age):
        E.append(h["entry"](way, name, anchor, params, measured, seen + " Age, estimated from the looks only: " + age, [view]))

    def steps(o, a, b, high, low, n, towards=-1):
        """Outside stairs along the front from height `high` at t=a down to `low` at t=b."""
        for k in range(n):
            p, q = sorted((a + (b - a) * k / n, a + (b - a) * (k + 1) / n))
            o.block(p, q, -1.35, -0.25, -0.5, high - (high - low) * k / n, "#9a958c")

    def rail(o, a, b, d, base, high, color, step=0.14, sides=None):
        """An openwork railing along the front at depth d; `sides` gives the wall line its ends run back to."""
        for y in (base + 0.06, base + high):
            o.block(a, b, d - 0.025, d + 0.025, y - 0.025, y + 0.025, color)
            for t in (a, b) if sides is not None else ():
                o.block(t - 0.025, t + 0.025, d, sides, y - 0.025, y + 0.025, color)
        n = max(2, int((b - a) / step))
        for k in range(n + 1):
            t = a + (b - a) * k / n
            o.block(t - 0.012, t + 0.012, d - 0.012, d + 0.012, base, base + high, color)
        for t in (a, b) if sides is not None else ():
            m = max(1, int((sides - d) / step))
            for k in range(1, m):
                o.block(t - 0.012, t + 0.012, d + (sides - d) * k / m - 0.012, d + (sides - d) * k / m + 0.012, base, base + high, color)

    def cased(o, side, line, a, b, low, high, casing, panes=2, transom=0, wide=0.12):
        """A window in a dark or pale casing board."""
        o.boards(side, line, a - wide, b + wide, low - wide, high + wide, casing, out=0.06)
        o.window(side, line, a, b, low, high, panes, transom, out=0.08)

    def slope(o, t0, t1, d0, d1, low, high, wall, roof, axis="d", n=14):
        """A single-pitch roof as fine steps, rising along d (or falling along t), on its own walls."""
        for k in range(n):
            f, g = k / n, (k + 1) / n
            y = low + (high - low) * (f + g) / 2
            rect = (t0, t1, d0 + (d1 - d0) * f, d0 + (d1 - d0) * g) if axis == "d" else (t0 + (t1 - t0) * f, t0 + (t1 - t0) * g, d0, d1)
            o.block(*rect, -0.5, y, wall, roof)

    def ground(o, width, depth):
        """Hide the mapped outline where the survey puts the house beside it; its walls are then blocks."""
        o.annexes.append(dict(rect_m=[-3, width + 3, -3, depth + 3], height_m=0.12, color="#8d8a83", top="#8f8c80"))

    # --- 2 and 4: one timber house on two footprints, each half with its own roofing and paint
    o, E0, S = _House(h, frame="#f1f0ec"), 4.11, 1.01
    red = "#a3432c"
    o.roof("half_hip", "parallel", (0, 7.4, 0, 8.24), E0, 8.28, hip_from=0.68)
    o.roof("gable", "parallel", (0.15, 4, 0, 8.24), E0, 8.28, overhang_m=0.45)
    o.roof("gable", "perpendicular", (-2.7, 4.1, 6.3, 10.8), 3.4, 5.9, overhang_m=0.25)
    o.annexes.append(dict(rect_m=[-1, 5, 8.1, 11], height_m=3.3, color=red, top="#6a4a42"))
    for a, b, low, high in ((0.6, 1.4, 1.95, 3.1), (2.7, 3.95, 1.75, 3.5), (4.85, 6.1, 1.75, 3.5)):
        cased(o, "front", 0, a, b, low, high, "#f1f0ec", 1 if b - a < 1 else 2, 0.7)
    o.boards("front", 0, 0, 7.4, 0.65, 1.55, red, "timber_upright")
    o.boards("front", 0, 0, 7.4, 1.55, 1.63, "#7c3122", out=0.07)
    o.boards("front", 0, -0.06, 0.06, 0.6, 3.8, "#4a2f28", out=0.09)
    slope(o, 7.4, 11.2, 0.9, 7.9, 3.15, 2.45, red, "#8f4a3c", axis="t", n=10)
    for side, line, spans in (("right", 7.4, [(3.0, 3.9, 5.0, 6.1)]), ("front", 0.9, [(8.6, 9.5, 1.6, 2.1)])):
        for a, b, low, high in spans:
            o.window(side, line, a, b, low, high, 2)
    o.block(7.75, 7.95, 1.6, 1.8, 2.5, 7.9, "#b9bcbe")                     # steel flue
    o.chimney(0.7, 4.25, 9.0, (1.0, 0.6), "#8f897c")
    add(250102552, "Dom dwurodzinny (wschodnia połowa), ul. Rajgrodzka 2", [22.9749411, 53.8432560], o.params(E0, dict(wall=red, roof="#6a4a42", plinth="#8e8b85", gable=red),
        walls="timber", plinth_m=0.6),
        "7.4 x 8.1 m, eaves 4.1 m, ridge 8.3 m, clipped gable to the east, a rear wing shared with no. 4 with its own ridge at 5.9 m, a lean-to on the east 3.8 m wide and 3.1 to 2.5 m high that is not on the map.",
        "the orange-red half of a timber semi-detached house on the corner of ul. Polna: horizontal boards over an upright base, three white-framed windows of different size, brown tile-patterned sheet, "
        "one shared grey chimney, a steel flue, a low boarded lean-to towards the corner. Seen: the street front and the east gable. The rear and the lean-to's far sides are estimates.",
        "pre-war. Log-house proportions, boarding with a belt, a clipped gable and one chimney between the halves.")
    o, E0 = _House(h, frame="#f1f0ec"), 4.13
    bark = "#955643"
    o.roof("half_hip", "parallel", (0, 5.7, 0, 8.24), E0, 8.38, hip_from=0.68)
    o.roof("gable", "parallel", (2, 5.45, 0, 8.24), E0, 8.38, overhang_m=0.45)
    o.annexes += [dict(rect_m=[-1, 3.1, 8.1, 11], height_m=3.4, color=bark, top="#8f3a45"), dict(rect_m=[3.1, 8, 8.1, 11], height_m=3.5, color=bark, top="#6a4a42")]
    for a, b in ((1.5, 2.55), (3.55, 4.7)):
        cased(o, "front", 0, a, b, 1.8, 3.4, "#f1f0ec", 2)
    for a, b, low, high in ((3.1, 4.1, 5.0, 6.3), (2.2, 3.2, 1.8, 3.3), (5.8, 6.6, 1.8, 3.3)):
        cased(o, "left", 0, a, b, low, high, "#f1f0ec", 2)
    for side, line, wide in (("front", 0, 5.7), ("left", 0, 8.1)):
        o.boards(side, line, 0, wide, 0.65, 1.55, bark, "timber_upright")
        o.boards(side, line, 0, wide, 1.55, 1.63, "#6d3c2e", out=0.07)
    o.boards("left", 0, 0, 8.1, 3.95, 4.05, "#6d3c2e", out=0.07)
    add(250102560, "Dom dwurodzinny (zachodnia połowa), ul. Rajgrodzka 4", [22.9748697, 53.8432862], o.params(E0, dict(wall=bark, roof="#8f3a45", plinth="#a9a7a1", gable=bark),
        walls="timber", plinth_m=0.6),
        "5.7 m of the same house front, 8.2 m deep under the main roof, eaves 4.1 m, ridge 8.4 m, clipped gable to the west, a rear wing 2.7 m deep (3.4 m high, and the shared ridge at 5.9 m).",
        "the brown half: horizontal boards over an upright base, two white-framed windows, raspberry tile-patterned sheet that stops at the party line. Seen: the street front and the west gable with an attic window. "
        "The lower windows of the gable wall beyond the first one and the rear are estimates.", "pre-war, as no. 2.")

    # --- the garage beside no. 4
    o = _House(h)
    ground(o, 5.7, 14.8)
    white, tin = "#e8e6e0", "#8a3b3a"
    slope(o, 0.3, 5.75, 0.2, 6.6, 4.1, 3.0, white, tin, axis="t", n=16)
    slope(o, 0.3, 4.2, 6.6, 14.8, 3.75, 3.1, white, tin, axis="t", n=10)
    o.block(0, 0.3, 0, 14.8, -0.5, 4.45, "#bdb9ae", "#a7a399")
    for k in range(16):
        f = 0.3 + 5.45 * k / 16
        o.block(f, f + 0.345, 0.08, 0.2, 3.85 - 1.1 * k / 16, 4.14 - 1.1 * k / 16, tin)
    o.boards("front", 0.2, 0.85, 3.05, 0.1, 2.55, "#b5684a")
    o.boards("front", 0.2, 1.93, 1.97, 0.1, 2.55, "#6d3a28", out=0.06)
    o.boards("front", 0.2, 0.7, 3.2, 2.55, 2.7, "#8a4a34", out=0.1)
    cased(o, "front", 0.2, 0.75, 1.4, 3.2, 3.8, "#a0533a", 2, 0.5, wide=0.06)
    o.block(3.3, 3.7, 5.5, 5.9, 3.0, 4.4, "#d9d6ce")
    add(439610499, "Garaż przy ul. Rajgrodzkiej 4", [22.9747371, 53.8433417], o.params(3.0, dict(wall=white, roof=tin, gable=white), plinth_m=0.1),
        "a single slope falling from 4.2 m on the west to 3.0 m on the east, 5.7 m wide for the first 6.6 m, then 4.2 m wide and slightly lower.",
        "a white plastered garage with rust-red double doors, a small brown attic window, a red sheet roof and a rough wall of the demolished neighbour against its west side. "
        "The sides beyond the front and the rear are estimates. The slope is made of small steps.", "post-war; the rough wall beside it may be older.")

    # --- 1: primary school no. 2
    f = _Flats(h, "#4a4c52", "#4a4c52", lambda side, at: dict(front=0, back=47.8, left=2.15, right=23.85 if at < 12.7 else 21.05)[side])
    low, middle, high = 2.35, 5.95, 9.4
    for t in (5.85, 8.95, 17.65, 20.7):
        f.windows("front", (t, 1.75), sills=[low, middle, high], height=1.95)
    f.windows("front", (13.1, 1.75), sills=[middle, high], height=1.95)
    for d in (9.6, 11.7):
        f.windows("left", (d, 1.5), sills=[4.4, 7.9, 11.1], height=0.9)
    f.windows("right", (6.3, 1.9), (9.7, 1.9), sills=[low, middle, high], height=1.95)
    for k in range(11):
        for side in ("left", "right"):
            f.windows(side, (14.8 + 3.05 * k, 1.8), sills=[low, middle, high], height=1.95)
    for t in (5, 9.5, 14, 18.3):
        f.windows("back", (t, 1.8), sills=[low, middle, high], height=1.95)
    for side, at in (("left", 12.9), ("left", 30.0), ("right", 30.0)):
        f.box(side, at - 0.06, at + 0.06, 0, 0.12, 0.3, 13.6, "#4a4c52")
    f.box("front", 10.9, 16.6, 0, 2.3, 1.25, 1.5, "#8f8c86")                    # entrance platform, flights to both sides, sloping canopy
    f.box("front", 15.6, 16.3, 0.2, 2.1, -0.5, 1.25, "#a5a29b")
    for a, b in ((10.9, 8.3), (16.6, 19.6)):
        for k in range(8):
            p, q = sorted((a + (b - a) * k / 8, a + (b - a) * (k + 1) / 8))
            f.box("front", p, q, 0.5, 2.1, -0.5 if k > 3 else 1.1 - 0.17 * k, 1.5 - 0.175 * k, "#97948d")
        f.box("front", min(a, b), max(a, b), 2.06, 2.1, 2.0, 2.05, "#3c3f43")
    for k in range(6):
        f.box("front", 10.3, 16.3, 2.6 * k / 6, 2.6 * (k + 1) / 6, 4.35 - 0.07 * k, 4.5 - 0.07 * k, "#4a4c52", "#55585e")
    for t in (10.6, 16.0):
        f.box("front", t - 0.09, t + 0.09, 2.1, 2.28, 1.5, 4.1, "#4a4c52")
    for y in (1.65, 2.5):
        f.box("front", 10.9, 16.6, 2.24, 2.28, y - 0.03, y + 0.03, "#3c3f43")
    for k in range(38):
        f.box("front", 10.95 + 0.15 * k, 10.98 + 0.15 * k, 2.24, 2.27, 1.5, 2.5, "#3c3f43")
    f.box("front", 12.1, 14.1, 0, 0.1, 1.5, 4.0, "#3f4247")
    f.box("front", 12.35, 13.75, 0, 0.14, 1.6, 3.5, "#59666d")
    f.box("front", 13.0, 13.1, 0, 0.17, 1.6, 3.5, "#3f4247")
    for y, high_, color in ((2.9, 0.7, "#c0392f"), (2.35, 0.4, "#c0392f"), (1.85, 0.4, "#c0392f")):
        f.box("front", 2.9, 3.5 if high_ > 0.5 else 3.9, 0, 0.06, y, y + high_, color)
    for t, d in ((12, 8.5), (12, 12.8), (14, 21.5), (9, 24), (9, 31.5), (9, 40)):
        f.j.block(t - 0.6, t + 0.6, d - 0.35, d + 0.35, 13.9, 14.9, "#d6d4ce", "#6d6f72")
    e = h["entry"](228291562, "Szkoła Podstawowa nr 2, ul. Rajgrodzka 1", [22.9745335, 53.8434268], dict(
        base_m=0.3, sills_m=[low, middle, high], lettering=[],
        colors=dict(wall="#ecebe7", trim="#f4f4f1", roof="#8a8c8e", glass="#5d6f7a", sheet="#4a4c52", plinth="#4a4c52", base="#4a4c52", frame="#f4f4f1", accent="#4a4c52", rail="#3c3f43"),
        bodies=[dict(rect_m=[-1, 25, -1, 49], height_m=14.0, plinth_m=1.2)], stacks=f.stacks, paint=f.paint, blocks=f.j.blocks),
        "a street block 21.7 x 12.7 m and a rear wing 18.8 m wide reaching 47.8 m from the street, roof at about 14 m, small roof structures up to 15 m.",
        "three high storeys over a dark grey plinth, white after insulation, five window axes to the street with the entrance in the middle one, raised on a platform with flights to both sides under a dark sloping canopy, "
        "red school plates on the left. Seen: the street front, the front part of both sides and the row of windows along the east side. The number and spacing of the windows along the rear wing, the whole west side beyond the first two "
        "axes and the rear are estimates. A new sports hall was being built behind the school in 2024 and is not drawn. Age, estimated from the looks only: post-war, a standard school of the 1950s or 60s.", [view])
    e["recipe"] = "estate_block"
    E.append(e)

    # --- 8 Polna, the tall house on the corner
    o, E0 = _House(h, frame="#4b332a", glass="#3f4a50"), 8.4
    cream, dark, stone, pale = "#dcc380", "#4a3d36", "#63493d", "#eceae3"
    o.roof("gable", "perpendicular", (0, 9.6, 0, 8.0), E0, 11.05, overhang_m=0.7)
    o.roof("gable", "parallel", (0, 9.6, 4.6, 7.8), 8.5, 11.75, overhang_m=0.1)
    o.annexes.append(dict(rect_m=[-1, 11, 7.75, 9], height_m=6.7, color=cream, top=dark))
    o.block(0, 9.6, 7.75, 8.2, 6.5, 7.7, cream, dark)
    o.lean("back", 7.8, 9.3, 0.25, 9.35, 8.5, 5.5, over=0.2)          # the rear slope runs on down past the wall
    for k in range(64):                                        # the steep roof runs out 1.2 m over the balconies and down to the first floor
        d = 4.55 + 4.85 * k / 64
        y = 11.8 - 1.95 * abs(d + 0.038 - 6.2)
        o.block(-1.25, 0.05, d, d + 4.85 / 64, y - 0.3, y, dark)
    for side, line, wide in (("front", 0, 9.6), ("left", 0, 8.7), ("right", 9.6, 8.7), ("back", 8.7, 9.6)):
        o.boards(side, line, 0, wide, -0.4, 2.2, stone, "brick")
    for side, line, a, b, low_, high_ in (("left", 0, 1.1, 2.9, 0.7, 1.9), ("left", 0, 6.6, 7.8, 0.3, 1.9), ("left", 0, 1.1, 2.9, 3.3, 4.8), ("left", 0, 1.1, 2.9, 6.0, 7.4),
                                          ("left", 0, 5.5, 7.4, 2.6, 4.7), ("left", 0, 5.5, 7.4, 5.4, 7.2), ("front", 0, 5.6, 7.2, 2.6, 4.8), ("front", 0, 2.0, 3.6, 3.2, 4.8),
                                          ("front", 0, 5.6, 7.2, 5.6, 7.7), ("front", 0, 2.0, 3.6, 6.0, 7.5), ("front", 0, 3.6, 5.8, 8.6, 10.0)):
        cased(o, side, line, a, b, low_, high_, pale, 2, 0)
    for k in range(6):                                         # the triangular attic light of the gable towards ul. Polna
        o.block(-0.07, 0, 6.2 - 0.5 + 0.083 * k, 6.2 + 0.5 - 0.083 * k, 8.8 + 0.16 * k, 8.96 + 0.16 * k, "#3f4a50" if k < 5 else pale)
        o.block(-0.04, 0, 6.2 - 0.75 + 0.09 * k, 6.2 + 0.75 - 0.09 * k, 8.66 + 0.2 * k, 8.86 + 0.2 * k, pale)
    for base, lines in ((2.2, (2.95, 3.0)), (5.1, (2.95, 3.0))):  # balconies with white balusters
        o.block(-1.15, 0, 4.5, 8.9, base - 0.2, base, cream)
        o.block(0.3, 9.3, -1.2, 0, base, base + 0.2, cream)
        o.block(-1.2, -1.02, 4.5, 8.9, base + 0.85, base + 0.97, "#b9b2a4")
        o.block(0.3, 9.3, -1.25, -1.07, base + 1.05, base + 1.17, "#b9b2a4")
        for k in range(16):
            d = 4.6 + 4.2 * k / 15
            o.block(-1.17, -1.05, d - 0.06, d + 0.06, base, base + 0.85, pale)
        for k in range(30):
            t = 0.4 + 8.8 * k / 29
            o.block(t - 0.06, t + 0.06, -1.22, -1.1, base + 0.2, base + 1.05, pale)
    for k in range(10):                                        # outside stairs from the lower balcony into the garden
        o.block(-1.15, -0.1, 8.9 + 0.27 * k, 9.17 + 0.27 * k, -0.5, 2.0 - 0.2 * k, stone, "#b9b2a4")
        o.block(-1.2, -1.08, 8.95 + 0.27 * k, 9.07 + 0.27 * k, 2.0 - 0.2 * k, 2.9 - 0.2 * k, pale)
    o.block(0.3, 9.3, -1.2, 0, 7.75, 7.95, cream)
    o.block(0.3, 9.3, -1.25, -1.07, 8.75, 8.85, "#b9b2a4")
    for k in range(30):
        t = 0.4 + 8.8 * k / 29
        o.block(t - 0.06, t + 0.06, -1.22, -1.1, 7.95, 8.75, pale)
    o.roof("gable", "parallel", (0.6, 2.6, 2.6, 3.5), 9.0, 10.1, overhang_m=0.1)
    o.chimney(3.5, 4.5, 11.9, (0.9, 0.6), "#4b3a34")
    o.chimney(7.6, 3.5, 12.2, (1.0, 0.6), "#4b3a34")
    add(250102561, "Dom z balkonami, ul. Polna 8 (róg Rajgrodzkiej)", [22.9749661, 53.8432448], o.params(E0, dict(wall=cream, roof=dark, plinth=stone, gable=cream)),
        "9.6 x 8.7 m; a gable towards ul. Rajgrodzka with eaves at 8.4 m and the ridge at 11.0 m, crossed at the back by a steep gable 11.8 m high whose rear slope comes down to about 5.6 m.",
        "a tall yellow house on a brown stone-faced ground floor, dark brown roof, brown windows in pale casings, balconies with white concrete balusters towards both streets, a triangular light in the steep gable. "
        "Seen: the side towards ul. Polna and, between spruces, the upper balconies and gable towards ul. Rajgrodzka. The relief of an eagle in that gable is not drawn. The windows behind those balconies, the lower end of the garden stairs, the right side and the rear are estimates.",
        "not pre-war; a house of the 1980s or 90s.")

    # --- 3
    o, E0, S = _House(h), 3.6, 1.02
    siding, brown = "#d3cebf", "#4a2f2a"
    o.roof("gable", "parallel", (0, 10.2, 0, 6.8), E0, 7.09)
    o.shed(3.2, 6.7, 0.02, 5.8, 0.36, E0, S, 0, siding, "#5d3c39", ridge=7.09, cheeks=True)
    o.roof("gable", "parallel", (2.75, 6.75, -0.55, 0.95), 2.85, 3.62, overhang_m=0.15)
    for a, b, low, high in ((1.3, 2.9, 1.2, 2.75), (7.1, 8.7, 1.2, 2.75), (3.6, 4.55, 4.35, 5.5), (5.45, 6.4, 4.35, 5.5)):
        cased(o, "front", 0.0, a, b, low, high, brown, 2)
    cased(o, "right", 10.2, 2.2, 2.75, 4.7, 5.3, brown, 1)
    cased(o, "left", 0, 3.0, 3.7, 4.7, 5.4, brown, 1)
    for a, b in ((0.0, 0.1), (10.1, 10.2)):
        o.boards("front", 0, a, b, 0.4, 3.3, brown, out=0.06)
    o.chimney(5.0, 3.5, 8.05, (0.9, 0.55), "#5a3a36")
    add(439610008, "Dom, ul. Rajgrodzka 3", [22.9742161, 53.8435594], o.params(E0, dict(wall=siding, roof="#5d3c39", plinth="#6b5a50", gable=siding), walls="timber", plinth_m=0.35),
        "10.2 x 6.6 m, eaves 3.6 m, ridge 7.1 m, a flat-fronted dormer 3.5 m wide from the street wall up to the ridge.",
        "cream siding with brown casings, two windows, a wide two-window dormer standing on the front wall and a strip of roof below it, a brown-red sheet roof. Seen: the street front and the west gable; "
        "its window and everything at the rear are partly estimates.", "probably pre-war under later siding: narrow plan, steep roof and the dormer's place over a former middle door.")

    # --- 3A, 18 and 6: cube houses whose low roof is hipped on one side only (a hip and a gable part over each other)
    o, E0 = _House(h), 7.45
    cement = "#a29b8e"
    o.roof("hip", "parallel", (0, 7.5, 0, 12.2), E0, 9.65, overhang_m=0.3)
    o.roof("gable", "parallel", (3.75, 7.4, 0, 12.2), E0, 9.65)
    o.boards("front", 0, 0, 7.5, 6.75, 7.2, "#e3e0d8", out=0.1)
    for a, b, low, high, n in ((0.75, 2.3, 4.25, 5.85, 2), (4.65, 6.75, 4.3, 5.85, 3), (0.75, 2.25, 1.3, 2.85, 2), (4.7, 6.75, 1.3, 2.85, 3), (1.5, 2.45, 6.45, 7.0, 2), (5.15, 6.1, 6.45, 7.0, 2)):
        cased(o, "front", 0, a, b, low, high, "#e8e6df", n, 0, wide=0.14)
    for low, high in ((3.55, 5.85), (0.65, 2.85)):
        o.door("front", 0, 2.75, 0.85, low, high, "#eceae5")
        o.window("front", 0, 2.43, 3.07, low + 0.95, high - 0.1, 1, out=0.12)
    o.block(0.6, 4.35, -1.1, 0, 3.3, 3.5, "#c4beb2")
    rail(o, 0.7, 4.25, -1.06, 3.5, 1.05, "#4b4a47", sides=0)
    o.block(0.4, 3.6, -1.3, 0, -0.5, 0.6, "#b07a5c", "#b98a6c")
    rail(o, 0.45, 3.5, -1.25, 0.6, 0.9, "#4b4a47", sides=0)
    for side, line, spots in (("left", 0, (3.5, 7.0, 10.0)), ("right", 7.5, (4.0, 8.5))):
        for d in spots:
            for low in (1.4, 4.4):
                o.window(side, line, d - 0.5, d + 0.5, low, low + 1.3, 2)
    for low in (6.5,):
        o.window("left", 0, 3.0, 3.8, low, low + 0.5, 1)
    o.chimney(4.8, 6.9, 10.4, (0.6, 1.0), "#8c4a3c")
    add(439609924, "Dom, ul. Rajgrodzka 3A", [22.9740226, 53.8436398], o.params(E0, dict(wall=cement, roof="#57504c", plinth="#7d776d", gable=cement), over=0.3, plinth_m=0.5),
        "7.5 x 12.2 m, walls about 7.5 m high, a low roof with the ridge along the street at 9.7 m, hipped on the east and cut straight on the west.",
        "a two-storey cube of weathered grey plaster with white-framed windows, a wrought-iron balcony over a tiled terrace and attic lights under a white eaves board. Seen: the street front and a strip of the east side "
        "with one window on each floor; the remaining side openings and the rear are estimates.", "post-war, 1970s or so.")
    o, E0 = _House(h), 7.75
    peach, sand, rust = "#d8a47c", "#cfc0a8", "#8a4f38"
    o.roof("hip", "parallel", (0, 11, 0, 9.1), E0, 9.69, overhang_m=0.3)
    o.roof("gable", "parallel", (0.1, 6.45, 0, 9.1), E0, 9.69)
    for side, line, wide in (("front", 0, 11), ("left", 0, 9.1), ("right", 11, 9.1)):
        for low, high in ((0.5, 1.7), (3.25, 4.65), (6.2, 7.3)):
            o.boards(side, line, 0, wide, low, high, peach, out=0.03)
    for a, b, low, high, n in ((1.6, 3.85, 4.7, 6.1, 3), (7.35, 9.75, 4.7, 6.15, 3), (1.6, 3.85, 1.75, 3.2, 3), (7.4, 9.75, 1.75, 3.2, 3), (2.35, 3.1, 7.0, 7.35, 1), (7.7, 8.5, 7.0, 7.35, 1)):
        o.window("front", 0, a, b, low, high, n)
    for low, high in ((3.85, 6.15), (0.95, 3.2)):
        o.door("front", 0, 6.95, 0.75, low, high, "#eceae5")
        o.window("front", 0, 6.68, 7.22, low + 0.9, high - 0.1, 1, out=0.12)
    o.block(5.05, 10.15, -1.1, 0, 3.55, 3.8, "#d9d2c4")
    rail(o, 5.15, 10.05, -1.06, 3.8, 1.1, rust, step=0.4, sides=0)
    o.block(5.1, 10.2, -1.3, 0, 0.65, 0.9, "#a5755a")
    o.block(5.3, 9.0, -0.5, 0, -0.5, 0.65, "#4b4640")
    rail(o, 5.15, 10.1, -1.26, 0.9, 0.95, rust, step=0.4, sides=0)
    steps(o, 10.2, 11.6, 0.75, 0.15, 4)
    for t in (0.25, 10.75):
        o.block(t - 0.06, t + 0.06, -0.14, -0.02, 0.2, 7.6, "#5d3a2c")
    for side, line in (("right", 11), ("left", 0)):
        for d in (2.2, 6.6):
            for low in (1.85, 4.8):
                o.window(side, line, d - 0.6, d + 0.6, low, low + 1.3, 2)
    o.chimney(4.6, 5.8, 10.4, (0.9, 0.6), "#cfc9bd")
    add(439609953, "Dom, ul. Rajgrodzka 6", [22.9740982, 53.8436084], o.params(E0, dict(wall=sand, roof="#6d4a3e", plinth="#8c6a55", gable=sand), over=0.3, plinth_m=0.5),
        "11.0 x 9.1 m, eaves about 7.8 m, a low roof with the ridge along the street at 9.7 m, hipped towards the side street and straight on the west.",
        "a two-storey cube on a raised cellar painted in peach and sand belts, three-leaf windows on the left, a balcony above a terrace with rust-brown lozenge railings on the right, attic lights, brown downpipes. "
        "Seen: the street front and a strip of the east side. The openings of both sides and the rear are estimates.", "post-war, 1970s or so.")
    o, E0 = _House(h), 7.5
    blush, trim, iron = "#e9dcd2", "#d9ad7f", "#4a4541"
    o.roof("hip", "parallel", (0, 9.1, 1.8, 10.9), E0, 9.14, overhang_m=0.4)
    o.roof("gable", "parallel", (0.1, 4.55, 1.8, 10.9), E0, 9.14)
    o.annexes += [dict(rect_m=[4.0, 9, -0.2, 1.8], height_m=3.3, color=blush, top="#b5afa5"), dict(rect_m=[-0.5, 3.1, 10.9, 13], height_m=4.0, color=blush, top="#4b4648")]
    o.boards("front", 1.8, 0, 9.1, 7.0, 7.3, "#c9897a", out=0.12)
    o.boards("right", 9.1, 1.8, 10.9, 7.0, 7.3, "#c9897a", out=0.12)
    for a, b, low, high in ((1.95, 3.75, 4.7, 5.95), (2.75, 3.4, 6.45, 6.85), (6.5, 7.15, 6.45, 6.85), (1.55, 2.7, 1.75, 3.1)):
        cased(o, "front", 1.8, a, b, low, high, trim, 2 if b - a > 1 else 1, 0, wide=0.35 if b - a > 1 else 0.25)
    cased(o, "front", 1.8, 6.05, 7.3, 3.6, 5.95, trim, 2, 0, wide=0.3)
    o.boards("front", 1.8, 6.1, 6.2, 3.6, 5.95, "#a85f36", out=0.13)
    o.boards("front", 0, 5.1, 7.4, 0.9, 3.1, trim, out=0.04)
    o.window("front", 0, 5.35, 5.8, 1.5, 2.85, 1)
    o.door("front", 0, 6.7, 0.9, 1.0, 3.05, "#dedbd3")
    o.block(5.0, 9.0, -0.3, 1.8, 3.3, 3.5, "#c9c3b8", "#aaa59b")
    for y in (3.7, 3.95, 4.2, 4.45):
        o.block(5.05, 8.95, -0.27, -0.21, y - 0.07, y + 0.07, iron)
        for t in (5.08, 8.92):
            o.block(t - 0.03, t + 0.03, -0.24, 1.8, y - 0.07, y + 0.07, iron)
    for a, b in ((5.9, 4.6), (7.4, 8.7)):                          # a small landing with stairs to both sides
        for k in range(5):
            p, q = sorted((a + (b - a) * k / 5, a + (b - a) * (k + 1) / 5))
            o.block(p, q, -1.15, 0, -0.5, 1.0 - 0.19 * k, "#b98668")
    o.block(5.9, 7.4, -1.15, 0, -0.5, 1.0, "#7a4234", "#b98668")
    rail(o, 5.9, 7.4, -1.1, 1.0, 0.95, iron)
    for d in (4.0, 8.6, 9.9):
        cased(o, "right", 9.1, d - 0.45, d + 0.45, 4.6, 5.95, trim, 1, 0, wide=0.2) if d > 5 else None
        cased(o, "right", 9.1, d - 0.45, d + 0.45, 1.8, 2.9, trim, 1, 0, wide=0.2)
    o.chimney(5.5, 6.4, 9.9, (1.0, 0.7), "#5d4e48")
    add(439609681, "Dom, ul. Rajgrodzka 18 (róg Kwaśnej)", [22.9723666, 53.8443053], o.params(E0, dict(wall=blush, roof="#4b4648", plinth="#7a4234", gable=blush), over=0.4, plinth_m=1.0),
        "9.1 x 9.1 m set back behind a 1.8 m deep porch 3.4 m high, walls about 7.5 m, a low roof with its ridge along the street at 9.1 m, hipped towards ul. Kwaśna.",
        "a two-storey cube on a dark red cellar, pale pink plaster, peach brick-patterned casings, a pink eaves belt, a closed porch that carries a balcony with broad horizontal rails, a landing with stairs to both sides. "
        "Seen: the street front and the side along ul. Kwaśna. The west side and the rear are estimates.", "post-war, 1960s or 70s.")

    # --- 6A
    o, E0, S = _House(h), 3.93, 0.865
    white, zinc = "#e9e8e4", "#a5a7a7"
    o.roof("gable", "parallel", (0, 9.55, 0, 9.1), E0, 7.87)
    o.shed(3.45, 5.7, 0.5, 6.3, 0.2, E0, S, 0, white, "#8d8f90", ridge=7.87, cheeks=True)
    cased(o, "front", 0.5, 3.85, 5.35, 4.75, 5.85, "#4a2f2a", 2)
    o.window("front", 0, 1.45, 3.1, 1.25, 2.8, 2)
    for k in range(7):
        o.boards("front", 0, 1.6 + 0.2 * k, 1.63 + 0.2 * k, 1.25, 2.8, "#f4f4f1", out=0.13)
    o.window("front", 0, 6.3, 7.5, 1.25, 2.85, 2)
    o.door("front", 0, 4.45, 1.0, 0.7, 2.65, "#eceae5", 4, frame="#dcdad4")
    o.boards("front", 0, 4.1, 4.8, 0.95, 2.5, "#4d565b", out=0.13)
    o.boards("front", 0, 5.2, 6.0, 1.4, 2.6, "#77736e", out=0.06)
    o.boards("left", 0, 0, 9.1, 0.3, 3.7, "#b4b5b3", out=0.03)
    o.window("left", 0, 3.4, 4.3, 5.0, 5.95, 2)
    o.window("left", 0, 5.6, 6.1, 5.2, 5.75, 1)
    o.chimney(4.7, 4.7, 8.6, (0.9, 0.6), "#b8744a")
    add(439609913, "Zakład fryzjerski, ul. Rajgrodzka 6A", [22.9739726, 53.8436598], o.params(E0, dict(wall=white, roof=zinc, plinth="#8a4a3c", gable="#b4b5b3"), plinth_m=0.6),
        "9.6 x 9.1 m, eaves 3.9 m, ridge along the street at 7.9 m, a dormer 2.2 m wide, its east end against no. 6.",
        "a low white house with a hairdresser's entrance up a few steps, a barred window on the left, a pale sheet-metal roof with rust streaks, a small dormer with a brown window, a yellow-orange brick chimney, "
        "a grey plastered west gable. Seen: the street front (its right third behind a spruce) and the west gable. The right window and the rear are estimates.",
        "probably pre-war: low walls, steep sheet roof and a middle door; the plaster and the dormer are later.")

    # --- 5
    o, E0, S = _House(h), 3.6, 1.0
    siding, dark = "#d9d4c5", "#463f3d"
    o.roof("gable", "parallel", (0, 8.5, 1.65, 9.2), E0, 7.49)
    o.roof("gable", "perpendicular", (3.7, 6.4, 0, 4.5), 2.75, 3.6, overhang_m=0.25)
    o.roof("gable", "perpendicular", (2.1, 6.3, 7.4, 10.95), 3.6, 5.65, overhang_m=0.25)
    o.annexes.append(dict(rect_m=[3.5, 6.5, -1, 1.7], height_m=2.75, color=siding, top=dark))
    o.block(3.8, 6.3, 0, 0.1, 2.7, 2.95, siding)
    cased(o, "front", 1.7, 1.65, 2.8, 1.2, 2.85, brown, 2)
    cased(o, "front", 1.7, 7.15, 8.0, 1.2, 2.85, brown, 2)
    cased(o, "front", 0, 4.1, 6.0, 1.2, 2.45, brown, 6, 0.5)
    cased(o, "right", 6.3, 0.35, 1.4, 1.2, 2.45, brown, 3, 0.5)
    o.door("left", 3.8, 0.85, 0.85, 0.3, 2.4, brown, 1)
    cased(o, "right", 8.5, 4.6, 5.1, 5.0, 5.6, brown, 1)
    cased(o, "left", 0, 5.0, 5.5, 5.0, 5.6, brown, 1)
    cased(o, "left", 0, 3.0, 4.2, 1.2, 2.6, brown, 2)
    o.chimney(4.75, 5.5, 8.5, (0.85, 0.6), "#6b3230")
    for t in (4.55, 4.95):
        o.block(t - 0.09, t + 0.09, 5.4, 5.6, 8.5, 9.0, "#4b4240")
    add(439609715, "Dom, ul. Rajgrodzka 5", [22.9738968, 53.8436900], o.params(E0, dict(wall=siding, roof=dark, plinth="#6f6a62", gable=siding), walls="timber"),
        "8.5 x 7.5 m, eaves 3.6 m, ridge along the street at 7.5 m, a street porch 2.5 m wide and 1.7 m deep with a small gable 3.5 m high, a rear wing with its ridge at 5.7 m.",
        "cream siding, brown casings, dark sheet roof, a closed porch with a wide small-paned window, one window at each side of it, a dark red chimney with two pots. Seen: the street front, the right side of the porch and the west gable. "
        "The porch door (put on its left), the lower windows of the east side and the rear are estimates.", "probably pre-war timber under siding: the plan with a middle porch is the same as at nos. 10 and 17.")

    # --- 7
    o, E0 = _House(h), 3.77
    siding, roof = "#cdc7b8", "#403d40"
    o.roof("gable", "parallel", (0, 11, 0, 8.05), E0, 7.78)
    o.annexes.append(dict(rect_m=[7.7, 12, 8.0, 11], height_m=3.5, color=siding, top=roof))
    for a, b in ((1.5, 3.05), (7.85, 9.4)):
        cased(o, "front", 0, a, b, 1.3, 2.8, brown, 2)
    cased(o, "front", 0, 4.95, 5.95, 0.45, 2.85, brown, 1)
    o.boards("front", 0, 5.0, 5.9, 0.5, 1.25, "#eceae5", out=0.13)
    for side, line in (("left", 0), ("right", 11)):
        cased(o, side, line, 3.7, 4.3, 4.9, 5.6, brown, 1)
    cased(o, "right", 11, 2.6, 3.9, 1.3, 2.7, brown, 2)
    o.block(4.8, 6.1, -0.9, 0, -0.5, 0.35, "#7a5a4c")
    o.chimney(5.75, 4.4, 8.55, (0.8, 0.6), "#b3935a")
    add(439610263, "Dom, ul. Rajgrodzka 7", [22.9737150, 53.8437630], o.params(E0, dict(wall=siding, roof=roof, plinth="#5d4038", gable=siding), walls="timber", plinth_m=0.45),
        "11.0 x 8.0 m, eaves 3.8 m, ridge along the street at 7.8 m, a low rear wing on the right.",
        "grey-cream siding, two wide windows and a glazed white door between them in brown casings, graphite tile-patterned sheet, a yellow brick chimney. Seen: the street front and both gables (small attic windows). "
        "The lower window of the west side and the rear are estimates.", "probably pre-war behind siding: a plain symmetrical cottage with the door in the middle.")

    # --- 8
    o, E0, S = _House(h), 4.36, 0.82
    white, faded = "#e6e4da", "#a4534d"
    o.roof("half_hip", "parallel", (0, 9.3, 0, 8.4), E0, 7.8, hip_from=0.7)
    o.roof("gable", "perpendicular", (2.65, 6.5, -0.02, 5.0), 6.2, 7.5, overhang_m=0.3)
    o.block(2.65, 6.5, 0, 2.5, 4.0, 6.2, white)
    o.roof("gable", "perpendicular", (0, 4, 7.4, 14.5), 4.0, 5.4, overhang_m=0.25)
    for a, b, low, high in ((0.75, 2.15, 1.75, 3.25), (6.35, 7.95, 1.75, 3.25)):
        o.window("front", 0, a, b, low, high, 2)
        o.boards("front", 0, a - 0.1, b + 0.1, low - 0.14, low - 0.04, "#8a4a38", out=0.12)
    o.window("front", 0, 3.85, 5.3, 4.85, 6.1, 2)
    o.door("front", 0, 4.3, 0.95, 0.95, 3.15, "#f1f1ee")
    o.window("front", 0, 3.95, 4.65, 1.5, 3.0, 1, out=0.12)
    o.block(1.4, 5.0, -1.7, 0, -0.5, 0.9, "#b5b0a5")
    rail(o, 1.45, 4.95, -1.65, 0.9, 0.9, "#8f5a48", step=0.16)
    for k in range(16):
        o.block(1.5 + 0.22 * k, 1.7 + 0.22 * k, -1.85, -1.6, 1.55, 1.8, ("#c9382f", "#4f7a3a", "#d4544a")[k % 3])
    steps(o, 5.0, 6.4, 0.75, 0.15, 4)
    for a, b, low, high in ((3.4, 4.3, 5.0, 6.1), (2.0, 2.5, 1.9, 2.6)):
        o.window("left", 0, a, b, low, high, 2 if b - a > 0.6 else 1)
    o.window("right", 9.3, 3.6, 4.5, 5.0, 6.1, 2)
    for a in (1.8, 5.2):
        o.window("right", 9.3, a, a + 1.1, 1.8, 3.2, 2)
    o.block(9.45, 9.5, 0.1, 0.15, 2.4, 3.6, "#d9d6ce")
    o.chimney(4.4, 4.6, 8.4, (0.95, 0.6), "#a59a82")
    p = o.params(E0, dict(wall=white, roof=faded, plinth="#a9a59c", gable=white), walls="timber", plinth_m=0.6)
    add(439610312, "Dom, ul. Rajgrodzka 8", [22.9737252, 53.8437589], p,
        "9.3 x 8.5 m, eaves 4.4 m, ridge along the street at 7.8 m with clipped gables, a gabled dormer 3.9 m wide with its ridge at 7.5 m, a rear wing 6 m long with its ridge at 5.4 m.",
        "white siding, a wide one-window gabled dormer standing on the front wall, a faded red sheet roof, a raised concrete terrace with flower boxes and side steps before the middle door. Seen: the street front and both gables. "
        "The windows of the east side and the rear wing are partly estimates.", "probably pre-war: timber proportions and clipped gables; the siding and the big dormer look later.")

    # --- 9
    o, E0, S = _House(h), 3.32, 1.0
    olive, sheet = "#a8a47f", "#54464a"
    o.roof("half_hip", "parallel", (0, 9.2, 0, 7.2), E0, 7.0, hip_from=0.64)
    o.lean("back", 5.2, 9.2, 4.4, 9.2, 5.3, 4.05)
    o.block(4.45, 9.15, 7.0, 9.15, 3.0, 4.05, olive)
    for a, b in ((1.5, 2.95), (6.5, 7.85)):
        o.window("front", 0, a, b, 1.2, 2.6, 2)
        o.boards("front", 0, a - 0.12, b + 0.12, 1.0, 1.1, "#4d3a34", out=0.14)
    for a, b, low, high in ((3.4, 4.2, 4.0, 5.0), (4.4, 5.2, 1.1, 2.2)):
        o.window("left", 0, a, b, low, high, 2)
    o.window("right", 9.2, 3.7, 4.2, 4.2, 4.8, 1)
    o.window("right", 9.2, 8.0, 8.4, 1.5, 2.0, 1)
    for side, line in (("left", 0), ("right", 9.2)):
        o.boards(side, line, 0, 7.2, 2.95, 3.05, "#8f8b6b", out=0.07)
    o.chimney(5.2, 3.7, 7.75, (1.0, 0.6), "#8f4536")
    add(439610238, "Dom, ul. Rajgrodzka 9", [22.9735427, 53.8438325], o.params(E0, dict(wall=olive, roof=sheet, plinth="#6f6a5c", gable=olive), plinth_m=0.35),
        "9.2 x 7.2 m, eaves 3.3 m, ridge along the street at 7.0 m with clipped gables, a rear addition under a flatter slope from 5.3 to 4.1 m.",
        "olive-yellow plaster, only two windows to the street and no door, dark sheet with standing seams, a broad red chimney. Seen: the street front and both gables. The rear and its entrance are not seen; no openings are drawn there.",
        "probably pre-war: the timber-house plan with clipped gables, later plastered.")

    # --- 10: the survey puts the house about 1.1 m nearer to the street and 0.6 m west of the mapped outline
    o, E0, S = _House(h), 3.85, 0.93
    amber, teak, tile = "#a5512a", "#4a2f25", "#6b5549"
    ground(o, 9, 11.3)
    o.block(-0.6, 8.4, 0.6, 8.0, -0.5, 3.75, amber)
    o.roof("half_hip", "parallel", (-0.6, 8.4, 0.6, 8.0), E0, 7.35, hip_from=0.66)
    o.block(2.1, 5.25, -1.1, 0.6, -0.5, 3.35, amber)
    o.roof("gable", "parallel", (2.1, 5.25, -1.1, 2.3), 3.4, 3.9, overhang_m=0.25)
    o.roof("gable", "perpendicular", (0.15, 4.85, 7.0, 11.6), 3.1, 5.1, overhang_m=0.25)
    o.block(0.2, 4.8, 7.5, 11.5, -0.5, 3.1, amber)
    for side, line, a, b in (("front", 0.6, -0.6, 8.4), ("left", -0.6, 0.6, 8.0), ("right", 8.4, 0.6, 8.0), ("front", -1.1, 2.1, 5.25), ("left", 2.1, -1.1, 0.6), ("right", 5.25, -1.1, 0.6)):
        o.boards(side, line, a, b, 0.75, 1.6, "#b8602f", "timber_upright")
        o.boards(side, line, a, b, 1.58, 1.68, teak, out=0.08)
        o.boards(side, line, a, b, -0.4, 0.75, "#8e7f76", out=0.08)
    for a, b in ((0.6, 1.75), (5.65, 6.85)):
        cased(o, "front", 0.6, a, b, 1.75, 3.1, teak, 2)
    for a, b in ((2.3, 3.15), (3.28, 4.1), (4.25, 5.08)):
        cased(o, "front", -1.1, a, b, 1.75, 3.05, teak, 2, wide=0.06)
    for side, line in (("right", 5.25), ("left", 2.1)):
        for a in (-0.95, -0.15):
            cased(o, side, line, a, a + 0.6, 1.75, 3.05, teak, 1, wide=0.06)
    for side, line in (("right", 8.4), ("left", -0.6)):
        cased(o, side, line, 5.2, 6.2, 1.75, 3.1, teak, 2)
        cased(o, side, line, 3.9, 4.8, 4.8, 5.8, teak, 2)
    o.chimney(2.6, 4.2, 8.0, (0.75, 0.55), "#6d5548")
    add(439609624, "Dom, ul. Rajgrodzka 10", [22.9735606, 53.8438253], o.params(E0, dict(wall=amber, roof=tile, plinth="#8e7f76", gable=amber), walls="timber"),
        "main body 9.0 x 7.4 m, eaves about 3.9 m, ridge along the street at 7.35 m with clipped gables, a glazed street porch 3.1 m wide and 1.7 m deep, a rear wing with its ridge at 5.1 m. The walls stand about 1.1 m nearer to the street and 0.6 m west of the OpenStreetMap outline and are built from the survey.",
        "a well-kept timber house: orange-brown horizontal boards over a base of upright ones, dark belts and casings, three porch windows in a row, a brown tile-patterned roof. Seen: the street front and a strip of the east side. "
        "The side windows, the porch door and the rear are estimates.", "pre-war: boarding in two directions, clipped gables and a porch on the axis, as in the old wooden cottages of the town.")

    # --- 11
    o, E0 = _House(h), 4.25
    sage, pale_roof = "#c3cac0", "#9b9484"
    ground(o, 11.2, 7.2)
    o.block(0, 11.2, 0, 7.2, -0.5, 4.15, sage)
    o.roof("gable", "parallel", (0, 11.2, 0, 7.2), E0, 6.75, overhang_m=0.25)
    slope(o, 1.2, 10.4, 0, 3.6, 5.6, 6.6, sage, pale_roof, n=10)
    slope(o, 0, 11.2, 3.6, 7.2, 6.65, 7.35, sage, pale_roof, n=8)
    o.block(1.0, 10.6, -0.3, 0, 5.5, 5.72, "#5f6a62", pale_roof)
    for a, b in ((2.15, 3.6), (4.85, 6.3), (7.6, 9.1)):
        o.window("front", 0, a, b, 4.35, 5.4, 2)
    o.boards("front", 0, 0.85, 3.4, 0.1, 2.7, "#eef0ec")
    for k in range(3):
        o.boards("front", 0, 0.98 + 0.82 * k, 1.68 + 0.82 * k, 0.3, 2.1, "#c9bd98", out=0.08)
        o.boards("front", 0, 0.98 + 0.82 * k, 1.68 + 0.82 * k, 2.2, 2.6, "#56646a", out=0.08)
    for a, b in ((4.5, 5.6), (8.0, 9.4)):
        o.window("front", 0, a, b, 1.35, 2.8, 2)
    o.door("front", 0, 6.65, 1.0, 0.3, 2.4, "#e9ebe6", 1)
    o.roof("gable", "parallel", (5.2, 8.1, -1.2, 1.2), 2.45, 3.2, color="#6d7a4b", overhang_m=0.1)
    for t in (5.35, 7.95):
        o.block(t - 0.12, t + 0.12, -1.15, -0.9, 0, 2.5, "#8a8f5e")
    for side, line in (("left", 0), ("right", 11.2)):
        o.window(side, line, 4.6, 5.8, 4.6, 5.8, 2)
    for t in (2.2, 5.6, 9.0):
        for low in (1.3, 4.5):
            o.window("back", 7.2, t - 0.7, t + 0.7, low, low + 1.3, 2)
    o.chimney(6.75, 6.4, 8.4, (0.6, 0.9), "#8c3a3a")
    add(439609919, "Dom, ul. Rajgrodzka 11", [22.9734002, 53.8438900], o.params(E0, dict(wall=sage, roof=pale_roof, plinth="#7f857d", gable=sage), plinth_m=0.3),
        "11.2 x 7.2 m, set back 19 m; a dormer 9.2 m wide makes the front two storeys high (5.6 m), the roof rises gently to 7.3 m at the rear wall.",
        "pale green plaster, three windows upstairs, a garage door on the left, a middle door under a small gabled canopy on posts. A tall thuja hedge now hides the house: the front follows the picture of July 2012, only its left end was seen in 2024. "
        "The sides and the rear are estimates. The gentle slopes are made of small steps.", "not pre-war; it looks like a conversion of about the 1990s or 2000s.")

    # --- 12 and 12A
    o, E0 = _House(h), 3.37
    white, red_roof, buff = "#efede8", "#b0383e", "#c9a86a"
    o.roof("gable", "parallel", (0, 11.2, 0, 8.05), E0, 7.2)
    o.annexes.append(dict(rect_m=[-1, 6.3, 8.1, 12], height_m=2.65, color="#c5c3be", top="#9d6a66"))
    for a, b in ((1.6, 3.15), (7.7, 9.05)):
        o.window("front", 0, a, b, 1.05, 2.45, 2, frame="#f7f6f2")
        o.boards("front", 0, a - 0.1, b + 0.1, 0.86, 0.95, "#a23a3c", out=0.14)
    o.window("front", 0, 4.75, 5.7, 0.35, 2.45, 2, frame="#f7f6f2")
    for side, line in (("left", 0), ("right", 11.2)):
        o.boards(side, line, 0, 8.1, -0.3, 3.2, "#c5c3be", out=0.03)
    for a, b, low, high in ((3.6, 4.3, 4.2, 5.2), (4.7, 5.4, 1.1, 2.2)):
        o.window("right", 11.2, a, b, low, high, 2)
    o.window("left", 0, 3.7, 4.4, 4.2, 5.2, 2)
    o.skylight("front", 0, 3.3, 1.75, 2.75, E0, 0.95)
    o.chimney(5.0, 4.2, 8.0, (0.9, 0.6), buff)
    for t in (0.5, 10.7):
        o.block(t - 0.06, t + 0.06, -0.14, -0.02, 0.2, 3.2, "#a23a3c")
    add(439610343, "Dom, ul. Rajgrodzka 12", [22.9733738, 53.8439006], o.params(E0, dict(wall=white, roof=red_roof, plinth="#b8b4ab", gable="#c5c3be"), plinth_m=0.3),
        "11.2 x 8.1 m, eaves 3.4 m, ridge along the street at 7.2 m, a low addition 2.5 m deep at the rear.",
        "a low white house without a street door, a narrow middle window in its place (drawn down to the ground; a fence hides its lower end), bright red sheet metal, a roof window, a yellow brick chimney, grey gables. "
        "Seen: the street front and the east gable. The west gable and the rear are estimates.", "probably pre-war: the proportions and the former middle door; everything visible has been renewed.")
    o, E0 = _House(h), 5.45
    ecru, umber, bronze = "#ddd8c5", "#6b5542", "#5a4632"
    o.roof("gable", "parallel", (0, 4.3, 0, 9.8), E0, 8.95)           # the middle bay cuts through the eaves
    o.roof("gable", "parallel", (8.15, 10.1, 0, 9.8), E0, 8.95)
    o.roof("gable", "parallel", (4.3, 8.15, 0, 9.8), E0, 8.95, overhang_m=0)
    o.roof("hip", "perpendicular", (2.0, 10.35, 1.2, 13.65), 5.2, 8.3, overhang_m=0.35)
    o.roof("half_hip", "perpendicular", (4.55, 7.9, -0.08, 6.0), 6.95, 8.2, hip_from=0.6, overhang_m=0.35)
    o.block(4.55, 7.9, -0.1, 1.5, -0.5, 6.95, ecru)
    for a, b, low, high in ((1.8, 3.2, 2.35, 3.6), (5.6, 7.0, 4.8, 6.15), (5.6, 7.0, 1.1, 2.55)):
        cased(o, "front", -0.1 if a > 4 else 0, a, b, low, high, bronze, 2)
    o.boards("front", 0, 1.55, 4.0, -0.3, 1.2, "#6a4a33")
    for k in range(5):
        o.boards("front", 0, 1.6 + 0.48 * k, 1.64 + 0.48 * k, -0.3, 1.2, "#4b3424", out=0.07)
    o.lean("front", 0.0, -0.9, 0.5, 4.5, 2.1, 1.4, over=0.1)
    o.block(0.5, 1.2, -0.9, 0, -0.5, 1.4, ecru)
    o.lean("front", 0.0, -1.2, 7.9, 10.4, 3.3, 2.7, over=0.1)
    o.block(10.1, 10.3, -1.15, -0.95, -0.5, 2.7, ecru)
    o.door("front", 0, 9.2, 1.05, 0.4, 2.55, "#e4e2da", 2)
    o.block(-1.2, 0, 1.2, 6.8, 3.1, 3.3, ecru)                        # the balcony in the west gable
    for y in (3.55, 3.8, 4.05, 4.3):
        o.block(-1.2, -1.14, 1.2, 6.8, y - 0.06, y + 0.06, bronze)
    for a, b in ((2.0, 3.2), (4.6, 5.8)):
        cased(o, "left", 0, a, b, 3.35, 5.4, bronze, 2)
    for side, line, a in (("right", 10.1, 2.4), ("right", 10.1, 6.0), ("left", 0, 2.4)):
        o.window(side, line, a, a + 1.3, 1.1, 2.5, 2)
    o.window("right", 10.1, 4.2, 5.5, 5.0, 6.3, 2)
    for t in (4.5, 7.6):
        o.window("back", 13.6, t - 0.7, t + 0.7, 1.2, 2.6, 2)
    o.chimney(4.25, 4.4, 9.55, (0.6, 0.9), "#7d6a4c")
    add(439610482, "Dom, ul. Rajgrodzka 12A", [22.9732466, 53.8439519], o.params(E0, dict(wall=ecru, roof=umber, plinth="#8f8b80", gable=ecru), over=0.75, plinth_m=0.3),
        "10.1 x 9.2 m with a rear part reaching 13.6 m, set back 16 m; eaves about 5.5 m, main ridge along the street at 9.0 m, a cross ridge at 8.2 m over the middle bay and the rear part.",
        "a cream house with a brown tiled roof: a projecting middle bay under a small clipped gable, a garage let into the ground on the left under its own strip of roof, the entrance on the right, a balcony with broad brown rails in the west gable. "
        "Seen: the street front and the west gable. The east side and the rear are estimates.", "not pre-war; 1990s or so.")

    # --- 13, derelict
    o, E0 = _House(h, frame="#b8b2a3", glass="#59605f"), 2.65
    grey, felt = "#77706a", "#3b3a3c"
    ground(o, 9.2, 5.1)
    o.block(0, 7.0, 0, 3.95, -0.5, 2.5, grey)
    o.roof("gable", "parallel", (0.1, 6.95, 0, 3.95), E0, 4.35, overhang_m=0.3)
    o.block(0, 4.2, 3.95, 7.9, -0.5, 2.55, "#645e58", felt)
    o.block(4.25, 7.2, -1.3, 0, -0.5, 1.75, grey, felt)
    o.lean("front", 0.1, -1.4, 4.2, 7.25, 2.55, 1.85, over=0.1)
    for a, b in ((1.15, 2.05), (3.2, 4.1)):
        o.window("front", 0, a, b, 0.95, 2.05, 2, 0.6)
    o.boards("front", -1.3, 4.9, 5.7, 0.05, 1.65, "#5c554e")
    add(439609851, "Opuszczony dom drewniany, ul. Rajgrodzka 13", [22.9732729, 53.8439413], o.params(E0, dict(wall=grey, roof=felt, plinth="#5f5a54", gable=grey), walls="timber_upright", plinth_m=0.1),
        "7.0 x about 4 m under a sagging roof, eaves about 2.6 m and the ridge at 4.4 m, the lowest house of the street; a shed 1.3 m deep before its right end and a low flat one behind.",
        "an abandoned log cottage behind grey upright boards, two small white-framed windows, tar felt on the roof, a collapsing boarded lean-to on the right. Seen: the street front and the west gable, with the same shape in July 2012. "
        "The mapped outline reaches 2.2 m further west, where the survey finds no roof. The shed door and the rear shed's walls are estimates. The sag of the roof is not drawn.",
        "pre-war, possibly the oldest of the group: very low walls, a tiny plan, log construction.")

    # --- 14 and 14A: one brick house on two footprints; the survey puts it about 1 m nearer to the street and 0.6 m west
    brick, wine, honey = "#b5704f", "#6b3b33", "#9a5a2a"
    o, E0 = _House(h), 4.0
    ground(o, 10.6, 9.3)
    o.block(-0.65, 9.95, 0.65, 7.15, -0.5, 3.8, brick)
    o.roof("gable", "parallel", (-0.65, 9.9, 0.65, 7.15), E0 - 0.2, 7.05, overhang_m=0.5)
    o.block(2.0, 4.6, 7.15, 8.9, -0.5, 2.4, brick, wine)
    for a, b in ((1.25, 2.75), (5.7, 7.1)):
        o.window("front", 0.65, a, b, 1.2, 2.7, 2, frame="#a5602a")
        o.boards("front", 0.65, a - 0.15, b + 0.15, 2.78, 3.0, "#8f4a35", out=0.06)
        o.boards("front", 0.65, a - 0.12, b + 0.12, 1.0, 1.1, "#4f2c26", out=0.14)
    o.block(7.3, 10.0, -1.0, 0.65, -0.5, 2.75, honey)
    o.roof("gable", "perpendicular", (7.3, 10.0, -1.0, 1.6), 2.75, 3.4, overhang_m=0.2)
    for side, line, a, b in (("front", -1.0, 7.3, 10.0), ("left", 7.3, -1.0, 0.65), ("right", 10.0, -1.0, 0.65)):
        o.boards(side, line, a, b, 0.35, 1.2, "#a8652f", "timber_upright")
        o.boards(side, line, a, b, 1.18, 1.26, "#6b3d1e", out=0.08)
        o.boards(side, line, a, b, -0.4, 0.35, "#a89a8f", out=0.08)
    for a, b in ((7.5, 8.4), (8.7, 9.6)):
        o.window("front", -1.0, a, b, 1.3, 2.5, 2, 0.65)
    for side, line in (("right", 10.0), ("left", 7.3)):
        o.window(side, line, -0.75, 0.25, 1.3, 2.5, 2, 0.65)
    o.window("left", -0.65, 3.6, 4.3, 4.7, 5.8, 2, frame="#8f7a66")
    o.chimney(0.0, 4.6, 8.0, (0.5, 0.7), "#b04a35")
    o.chimney(8.6, 4.0, 7.95, (0.9, 0.6), "#b04a35")
    p = o.params(E0, dict(wall=brick, roof=wine, plinth="#8f7a6b", gable=brick), walls="brick")
    for b in p["blocks"]:
        if b["color"] == honey:
            b["pattern"] = "timber"
    add(439610539, "Dom dwurodzinny z cegły (zachodnia połowa), ul. Rajgrodzka 14A", [22.9729063, 53.8440891], p,
        "10.6 m of a house front 19.4 m long, 6.5 m deep, eaves about 3.9 m, one ridge along the street at 7.05 m. The walls are built from the survey, about 1 m nearer to the street and 0.6 m west of the OpenStreetMap outline.",
        "bare red brick with flat brick arches over the windows, brown window frames, wine-red tile-patterned sheet, red chimneys, and the boarded, glazed porch of no. 14 at the right end. Seen: the street front and the west gable with an attic window. "
        "The rear is an estimate without openings.", "probably pre-war or just after the war: a long low brick semi-detached house with arched lintels. The brick could equally be of the late 1940s or 50s.")
    o, E0 = _House(h), 4.0
    ground(o, 9.6, 10.6)
    o.block(0.0, 8.85, -0.95, 5.55, -0.5, 3.8, brick)
    o.roof("gable", "parallel", (0.0, 8.85, -0.95, 5.55), E0 - 0.2, 6.95, overhang_m=0.5)
    o.shed(1.4, 6.3, 9.25, 4.0, 0.36, E0 - 0.2, 0.97, 5.55, brick, wine, back=True, ridge=6.95)
    for a, b in ((1.35, 2.05), (5.35, 6.75)):
        o.window("front", -0.95, a, b, 1.2, 2.7, 2)
        o.boards("front", -0.95, a - 0.15, b + 0.15, 2.78, 3.0, "#8f4a35", out=0.06)
        o.boards("front", -0.95, a - 0.12, b + 0.12, 1.0, 1.1, "#4f2c26", out=0.14)
    o.window("right", 8.85, 1.9, 2.7, 4.6, 5.7, 2)
    o.window("right", 8.85, 1.5, 2.8, 1.2, 2.6, 2)
    o.door("right", 6.25, 7.4, 0.95, 0.3, 2.4, "#6a4a38", 1)
    o.chimney(4.0, 2.4, 7.9, (0.5, 0.55), "#b04a35")
    add(439610408, "Dom dwurodzinny z cegły (wschodnia połowa), ul. Rajgrodzka 14", [22.9730261, 53.8440408], o.params(E0, dict(wall=brick, roof=wine, plinth="#8f7a6b", gable=brick), walls="brick"),
        "8.9 m of the same front, 6.5 m deep, ridge at 6.95 m, a rear addition under a flatter slope from 6.4 to 4.0 m. Built from the survey, about 1 m in front of the OpenStreetMap outline.",
        "the other half of the brick house with white window frames: a narrow window beside the porch and a wide one. Seen: the street front. The east gable is mostly behind bushes; its openings and the rear are estimates.",
        "as no. 14A.")

    # --- 15
    o, E0 = _House(h), 3.35
    mustard, frame_, green, maroon = "#ad7d2d", "#eeece4", "#2f5a45", "#7d3640"
    o.roof("gable", "parallel", (0, 14.9, 0, 7.15), E0, 6.85)
    o.lean("back", 7.0, 9.3, 6.5, 10.6, 3.5, 2.9)
    o.annexes.append(dict(rect_m=[6, 11, 7.12, 10], height_m=2.9, color=mustard, top=maroon))
    for a, b in ((1.85, 2.8), (4.25, 5.15), (10.3, 11.2), (12.45, 13.35)):
        cased(o, "front", 0, a, b, 1.0, 2.45, frame_, 2, 0.62)
    o.boards("front", 0, 7.1, 8.4, 0.25, 2.65, frame_, out=0.06)
    for a in (7.22, 7.78):
        o.boards("front", 0, a, a + 0.5, 0.3, 2.2, "#dedbd0", out=0.1)
        for low, high in ((0.45, 1.1), (1.25, 2.05)):
            o.boards("front", 0, a + 0.09, a + 0.41, low, high, "#cfccc0", out=0.12)
    o.boards("front", 0, 7.22, 8.28, 2.28, 2.55, "#59636a", out=0.1)
    o.block(7.1, 8.4, -0.45, 0, -0.5, 0.2, "#8f8b83")
    for t in (0.06, 14.84):
        o.boards("front", 0, t - 0.12, t + 0.12, 0.2, 3.1, green, out=0.07)
    for side, line in (("left", 0), ("right", 14.9)):
        for d in (0.06, 7.0):
            o.boards(side, line, d - 0.12, d + 0.12, 0.2, 3.1, green, out=0.07)
        o.boards(side, line, 0, 7.1, 3.1, 3.2, "#8a6123", out=0.07)
        cased(o, side, line, 3.4, 3.75, 4.6, 5.05, frame_, 1)
    for a, b in ((1.0, 2.1), (4.5, 5.4)):
        cased(o, "left", 0, a, b, 1.0, 2.45, frame_, 2, 0.62)
    cased(o, "right", 14.9, 3.0, 4.0, 1.0, 2.45, frame_, 2, 0.62)
    o.chimney(7.7, 3.7, 7.65, (1.4, 0.65), "#8f4234")
    add(439610383, "Dom drewniany, ul. Rajgrodzka 15", [22.9730353, 53.8440371], o.params(E0, dict(wall=mustard, roof=maroon, plinth="#55504a", gable=mustard), walls="timber", plinth_m=0.25),
        "14.9 x 7.1 m, eaves 3.4 m, ridge along the street at 6.9 m, a low addition 2.1 m deep in the middle of the rear.",
        "the best old timber house of this stretch: mustard horizontal boards, dark green corner boards, two windows on each side of a panelled white double door with a transom light, white casings, a wine-red standing-seam roof, one broad brick chimney in the middle. "
        "Seen: the street front and the east gable. The windows of the west gable wall and the rear are estimates.",
        "pre-war: the symmetrical five-axis wooden town house with a double door and one central chimney.")

    # --- 16: the survey puts it about 1.2 m nearer to the street and 0.8 m west of the mapped outline
    o, E0, S = _House(h), 3.95, 0.87
    render, dark, casing, vine = "#9c9484", "#5b3a38", "#eceae4", "#4f6e35"
    ground(o, 11.1, 10.8)
    o.block(-0.85, 9.95, 0.6, 9.9, -0.5, 3.8, render)
    o.roof("gable", "parallel", (-0.85, 9.95, 0.6, 9.85), E0, 7.85, overhang_m=0.5)
    o.shed(2.45, 6.2, 0.55, 6.15, 0.4, E0, S, 0.6, render, dark, ridge=7.85)
    o.block(2.45, 6.2, -1.1, 0.6, -0.5, 3.5, render, "#857d6e")
    cased(o, "front", 0.55, 3.5, 5.3, 5.0, 5.95, casing, 3)
    for a, b, d in ((7.0, 8.4, 0.6), (0.55, 1.9, 0.6)):
        cased(o, "front", d, a, b, 1.45, 3.0, casing, 2)
    o.door("front", -1.1, 4.25, 0.95, 0.45, 2.95, "#f1f0ec")
    for low, high in ((0.75, 1.3), (1.45, 2.3), (2.45, 2.8)):
        o.boards("front", -1.1, 3.95, 4.55, low, high, "#8b979b", out=0.12)
    cased(o, "front", -1.1, 5.1, 5.75, 1.35, 2.9, casing, 1)
    for k, (low, wide) in enumerate(((0.45, 0.35), (0.27, 0.7), (0.12, 1.05))):
        o.block(3.6 - 0.15 * k, 4.9 + 0.15 * k, -1.1 - wide, -1.1, -0.5, low, "#b5b0a6")
    for a, b, c, d, low, high in ((2.3, 3.5, -1.35, -1.0, 0.3, 3.3), (2.25, 6.3, -1.4, -0.95, 3.05, 3.95), (5.85, 6.4, -1.3, -0.4, 1.2, 3.4), (4.6, 5.1, -1.3, -1.05, 2.5, 3.3), (2.2, 2.6, -1.0, 0.4, 0.4, 3.6),
                                 (2.7, 4.0, -1.5, -1.0, 2.7, 3.6), (3.1, 3.9, -1.3, 0.3, 3.5, 4.5), (5.4, 6.6, -1.2, 0.2, 3.5, 4.3), (6.0, 6.8, -1.1, 0.5, 0.2, 1.9), (1.8, 2.5, -1.2, -0.6, 0.2, 2.2)):
        o.block(a, b, c, d, low, high, vine, "#5d7f3d")
    o.skylight("front", 0.6, 7.6, 1.75, 2.6, E0, S)
    for a, b, low, high in ((4.0, 5.1, 5.0, 6.1), (6.3, 6.8, 5.2, 5.7), (2.6, 3.8, 1.5, 2.9)):
        cased(o, "left", -0.85, a, b, low, high, casing, 2 if b - a > 0.8 else 1)
    cased(o, "right", 9.95, 3.6, 4.1, 5.0, 5.5, casing, 1)
    o.chimney(4.4, 5.4, 8.5, (1.0, 0.6), "#b04a35")
    add(439610478, "Dom z winoroślą, ul. Rajgrodzka 16 (róg Kwaśnej)", [22.9727038, 53.8441708], o.params(E0, dict(wall=render, roof=dark, plinth="#7f786b", gable=render)),
        "main body 10.8 x 9.3 m, eaves about 4 m, ridge along the street at 7.85 m, a shed dormer 3.7 m wide, a closed porch 1.7 m deep and 3.6 m high. Built from the survey, about 1.2 m nearer to the street and 0.8 m west of the OpenStreetMap outline.",
        "raw grey-brown render, white casings, a brown tile-patterned roof, a glazed door at the top of a few steps and a porch almost covered by a vine (drawn as green boxes). Seen: the street front and the gable towards ul. Kwaśna, half behind shrubs. "
        "The lower window of that gable and the rear are estimates.", "uncertain; perhaps a pre-war or 1950s house, rebuilt with the dormer later.")

    # --- 17
    o, E0 = _House(h, frame="#e7e4da", glass="#57615f"), 3.3
    log, rust, pale = "#4a3029", "#70483f", "#e7e4da"
    o.roof("gable", "parallel", (0, 8.8, 1.7, 6.9), E0, 5.78)
    o.roof("gable", "perpendicular", (2.95, 5.65, 0, 3.4), 2.8, 3.45, overhang_m=0.22)
    o.annexes += [dict(rect_m=[2.7, 5.8, -1, 1.7], height_m=2.8, color="#5c332a", top=rust), dict(rect_m=[5.6, 9, 6.85, 9], height_m=3.0, color=log, top=rust)]
    o.lean("back", 6.6, 8.7, 5.7, 8.8, 3.6, 3.0, over=0.15)
    for side, line, a, b in (("front", 1.7, 0, 8.8), ("left", 0, 1.7, 6.8), ("right", 8.8, 1.7, 6.8)):
        o.boards(side, line, a, b, 0.4, 1.15, log, "timber_upright")
        o.boards(side, line, a, b, 1.13, 1.22, pale, out=0.08)
    for side, line, a, b in (("front", 0, 3.0, 5.6), ("left", 3.0, 0, 1.7), ("right", 5.6, 0, 1.7)):
        o.boards(side, line, a, b, -0.4, 0.35, "#7d4b3c")
    for side, line in (("left", 0), ("right", 8.8)):
        o.boards(side, line, 1.7, 6.8, 3.05, 3.15, "#38231e", out=0.07)
    for a, b in ((1.2, 2.45), (6.2, 7.5)):
        cased(o, "front", 1.7, a, b, 1.3, 2.6, pale, 2, 0.62)
    for a, b in ((3.05, 3.8), (4.75, 5.5)):
        cased(o, "front", 0, a, b, 1.2, 2.4, pale, 2, 0.5, wide=0.06)
    o.door("front", 0, 4.28, 0.8, 0.35, 2.4, pale, 2, frame=pale)
    o.window("front", 0, 3.95, 4.6, 1.25, 2.3, 2, 0.5, out=0.12)
    for side, line in (("left", 3.0), ("right", 5.6)):
        cased(o, side, line, 0.25, 1.5, 1.2, 2.4, pale, 3, 0.5, wide=0.06)
    cased(o, "left", 0, 4.6, 5.6, 1.3, 2.6, pale, 2, 0.62)
    o.window("left", 0, 4.1, 4.5, 4.0, 4.5, 1)
    cased(o, "right", 8.8, 4.0, 5.0, 1.3, 2.6, pale, 2, 0.62)
    o.chimney(4.35, 4.4, 6.75, (0.6, 0.5), "#7b7264")
    add(439609599, "Dom drewniany z gankiem, ul. Rajgrodzka 17", [22.9727693, 53.8441443], o.params(E0, dict(wall=log, roof=rust, plinth="#857a6f", gable=log), walls="timber", plinth_m=0.35),
        "8.8 x 5.1 m, eaves 3.3 m, ridge along the street at 5.8 m, a glazed porch 2.6 m wide and 1.7 m deep with a gable 3.4 m high, a small rear addition on the right.",
        "an unrenovated timber cottage: dark red-brown boards, a white belt over the upright base, small-paned white windows, a porch with a weathered white door between two windows, a rusty brown sheet roof, a crumbling grey chimney. "
        "Seen: the street front and the east gable; the west gable shows only in July 2012. Its window and the rear are estimates.", "pre-war: the plan, the small panes, the porch and the boarding are all old.")

    # --- 19
    o, E0 = _House(h), 3.35
    board, patina, steel = "#dfe0dd", "#7f8d70", "#4f6b55"
    o.roof("half_hip", "perpendicular", (0.1, 6.45, 0, 8.6), E0, 6.18, hip_from=0.78)
    o.roof("gable", "perpendicular", (0.1, 3.75, 7.5, 11.6), 3.3, 4.85, overhang_m=0.25)
    o.boards("front", 0, 2.7, 3.75, 0.25, 2.35, steel)
    o.boards("front", 0, 2.85, 3.6, 0.9, 2.2, "#4a555b", out=0.08)
    for a in (2.0, 4.0):
        o.window("front", 0, a, a + 0.5, 0.9, 2.2, 1, frame=steel)
    for k in range(9):                                         # arched sheet canopy over the door
        x, y = -1.6 + 3.2 * k / 8, 2.45 + 0.45 * sin(pi * (k + 0.5) / 9)
        o.block(3.2 + x - 0.21, 3.2 + x + 0.21, -1.3, 0, y - 0.1, y + 0.1, "#8f9d74")
    for t in (1.65, 4.75):
        o.block(t - 0.05, t + 0.05, -1.25, -1.15, 0, 2.5, steel)
    o.boards("front", 0, 2.4, 4.0, 2.5, 2.85, "#d9d2c0", out=0.08)
    for d in (1.3, 5.2):
        o.window("right", 6.4, d, d + 0.9, 1.2, 2.5, 2)
    o.window("left", 0, 4.0, 5.2, 1.2, 2.5, 2)
    cased(o, "back", 8.5, 4.3, 5.3, 1.2, 2.6, "#8a4a3c", 2)
    o.window("back", 8.5, 3.95, 4.55, 4.2, 5.2, 2)
    o.chimney(3.4, 5.2, 6.8, (0.6, 0.6), "#7d4438")
    add(250098892, "Dom, ul. Rajgrodzka 19 (róg Kwaśnej)", [22.9726116, 53.8442078], o.params(E0, dict(wall=board, roof=patina, plinth="#9a978f", gable=board), walls="timber", plinth_m=0.35),
        "6.4 x 8.5 m with its end to the street, eaves 3.3 m, ridge at 6.2 m running back from the street with clipped ends, a rear wing with its ridge at 4.9 m.",
        "a small white-sided house with a worn green sheet roof and a door under an arched canopy in the street gable, once a shop. Thujas hide most of the front now: it follows July 2012, the rear gable was seen from ul. Kwaśna in 2024. "
        "The east side, the windows beside the door and the second window of the long wall are estimates.",
        "possibly pre-war: an end-on cottage with clipped gables and a low steep roof; the siding hides the walls.")
    for e in E:
        if e["recipe"] == "town_house":                       # eaves board and chimney caps in the roof colour
            e["params"]["colors"]["trim"] = e["params"]["colors"]["roof"]
    return E


def entries(h):
    return _tartaczna(h) + _chreptowicza(h) + _rajgrodzka(h)
