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
    o.boards("left", 0, 0, 9.1, 0.3, 3.7, "#b4b5b3", out=0.03)
    o.window("left", 0, 3.4, 4.3, 5.0, 5.95, 2)
    o.window("left", 0, 5.6, 6.1, 5.2, 5.75, 1)
    o.chimney(4.7, 4.7, 8.6, (0.9, 0.6), "#b8744a")
    add(439609913, "Dom, ul. Rajgrodzka 6A", [22.9739726, 53.8436598], o.params(E0, dict(wall=white, roof=zinc, plinth="#8a4a3c", gable="#b4b5b3"), plinth_m=0.6),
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


class _School:
    """Collects one large building for the `estate_block` recipe in its street frame. Windows and painted fields find their
    wall by themselves; `start` begins the search further in, for a wall behind another wing."""
    MARKS = {"Ó": ("O", "acute"), "Ł": ("L", "bar"), "Ś": ("S", "acute"), "Ż": ("Z", "dot"), "Ę": ("E", "tail"), "Ć": ("C", "acute"),
             "Ń": ("N", "acute"), "Ą": ("A", "tail")}

    def __init__(self, h):
        self.j = h["_Joinery"]()
        self.block = self.j.block
        self.bodies, self.stacks, self.paint, self.roofs, self.letters, self.stacks_up = [], [], [], [], [], []

    def body(self, t0, t1, d0, d1, high, **more):
        self.bodies.append(dict(rect_m=[t0, t1, d0, d1], height_m=high, **more))

    def roof(self, kind, ridge, rect, eave, top, over=0.35, **more):
        self.roofs.append(dict(kind=kind, ridge=ridge, rect_m=[round(v, 2) for v in rect], eave_m=eave, ridge_m=top, overhang_m=over, **more))

    def win(self, side, places, width, height, sills, start=None, **more):
        for at in places:
            self.stacks.append(dict(side=side, kind="window", at_m=round(at, 2), width_m=width, height_m=height, sills_m=list(sills),
                                    **({"from_m": start} if start is not None else {}), **more))

    def door(self, side, at, width, height, sill, color, steps=0, start=None):
        self.stacks.append(dict(side=side, kind="door", at_m=at, width_m=width, height_m=height, sill_m=sill, color=color, steps=steps,
                                **({"from_m": start} if start is not None else {})))

    def field(self, side, a, b, low, high, color, start=None, lift=0.02, pattern=None):
        self.paint.append(dict(side=side, from_m=round(a, 3), to_m=round(b, 3), low_m=low, high_m=high, color=color, offset_m=lift,
                               **({"start_m": start} if start is not None else {}), **({"pattern": pattern} if pattern else {})))

    def box(self, side, line, a, b, out0, out1, low, high, color, top=None, pattern=None):
        """A box from out0 to out1 metres before a wall standing at `line`."""
        sign = -1 if side in ("front", "left") else 1
        c, d = sorted((line + sign * out0, line + sign * out1))
        self.block(*((a, b, c, d) if side in ("front", "back") else (c, d, a, b)), low, high, color, top)
        if pattern:
            self.j.blocks[-1]["pattern"] = pattern

    def shape(self, side, line, points, color, out=0.05, rows=12, back=0.0):
        """A flat figure on a wall from a convex or star-like outline of (along, height) points, cut into level strips."""
        low, high = min(y for _, y in points), max(y for _, y in points)
        for k in range(rows):
            y = low + (high - low) * (k + 0.5) / rows
            cuts = sorted(x0 + (x1 - x0) * (y - y0) / (y1 - y0) for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]) if (y0 > y) != (y1 > y))
            for a, b in zip(cuts[::2], cuts[1::2]):
                self.box(side, line, a, b, back, out, y - (high - low) / rows / 2, y + (high - low) / rows / 2, color)

    def stroke(self, side, line, points, weight, color, back, out):
        """A bent bar of free-standing lettering: one box or a stack of thin strips for every straight piece."""
        half = weight / 2
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            long = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
            ux, uy = (x1 - x0) / long * half, (y1 - y0) / long * half
            if abs(x1 - x0) < 1e-6 or abs(y1 - y0) < 1e-6:
                self.box(side, line, min(x0, x1) - half, max(x0, x1) + half, back, out, min(y0, y1) - half, max(y0, y1) + half, color)
                continue
            corners = [(x0 - ux - uy, y0 - uy + ux), (x1 + ux - uy, y1 + uy + ux), (x1 + ux + uy, y1 + uy - ux), (x0 - ux + uy, y0 - uy - ux)]
            self.shape(side, line, corners, color, out=out, rows=max(4, round((abs(y1 - y0) + weight) / 0.05)), back=back)

    def text(self, side, line, at, base, high, text, color, out=0.06, start=None, bold=1):
        """Capitals with the Polish marks the recipe has no glyphs for; `bold` prints the word several times a hair apart."""
        unit, right = high / 6, 1 if side in ("front", "right") else -1
        plain = "".join(self.MARKS.get(c, (c,))[0] for c in text).replace(".", " ")
        for k in range(bold):
            x, y = ((0, 0), (0.07, 0), (0, 0.05), (0.07, 0.05), (-0.07, 0), (0, -0.05))[k]
            self.letters.append(dict(side=side, at_m=round(at + x * high, 3), base_m=round(base + y * high, 3), height_m=high, text=plain, color=color,
                                     out_m=out, **({"from_m": start} if start is not None else {})))
        first = -(len(text) * 5.4 * unit - 1.4 * unit) / 2
        for k, c in enumerate(text):
            mark = "point" if c == "." else self.MARKS.get(c, (0, None))[1]
            if mark:
                x0, x1, y0, y1 = dict(acute=(1.8, 3.0, 6.5, 7.6), dot=(1.6, 2.4, 6.6, 7.4), bar=(-0.9, 1.4, 2.8, 3.5), tail=(2.8, 3.7, -1.4, 0), point=(0.2, 1.0, 0, 0.8))[mark]
                a, b = sorted(at + right * (first + (k * 5.4 + x) * unit) for x in (x0, x1))
                self.box(side, line, a, b, out - 0.03, out, base + y0 * unit, base + y1 * unit, color)

    def rail(self, side, line, a, b, out, low, color, high=1.0, step=1.5):
        for y in (low + high / 2, low + high):
            self.box(side, line, a, b, out - 0.025, out + 0.025, y - 0.03, y + 0.03, color)
        n = max(1, round((b - a) / step))
        for k in range(n + 1):
            t = a + (b - a) * k / n
            self.box(side, line, t - 0.03, t + 0.03, out - 0.03, out + 0.03, low, low + high, color)

    def vents(self, places, low, high, size=(0.9, 0.6), color="#8f8c86", top="#6d6f72"):
        for t, d in places:
            self.block(t - size[0] / 2, t + size[0] / 2, d - size[1] / 2, d + size[1] / 2, low, high, color, top)

    def entry(self, h, way, name, anchor, colors, base, measured, seen, sources, **more):
        e = h["entry"](way, name, anchor, dict(dict(
            base_m=base, sills_m=[1.0], colors=colors, bodies=self.bodies, stacks=self.stacks, paint=self.paint, roofs=self.roofs,
            lettering=self.letters, blocks=self.j.blocks), **more), measured, seen, sources)
        e["recipe"] = "estate_block"
        return e


def _spread(a, b, n):
    return [a + (b - a) * k / (n - 1) for k in range(n)]


def _szkoly(h):
    """The cinema and the schools: one hand-made entry each, measured in the surface model and read off street pictures."""
    E = []

    def seen_from(what, date):
        return dict(_street_view("", date), name=f"Google Street View, {what} (looked at in a browser; visual reference only, not copied)")

    # --- Kino Iskra
    o = _School(h)
    panel, side_panel, stone, dark, red, blue = "#cdc2bc", "#e2dfda", "#96604c", "#4a3b39", "#d2372c", "#2f4fa3"
    o.body(0, 20.7, 0, 37.6, 9.0)
    for rect in ((-0.45, 21.15, -0.45, 32.2), (5.2, 21.15, 32.2, 38.0)):
        o.block(*rect, 8.98, 9.2, "#8a8a86", "#77797a")
    o.roof("gable", "perpendicular", (5.9, 20.4, 24, 37.4), 9.2, 10.0, over=0.1, color="#77797a")
    for a, b in ((0, 7), (7, 14), (14, 20.7)):
        o.field("front", a, b, 3.2, 8.98, panel)
        o.field("front", a, b, -0.5, 3.2, stone)
    for k in range(8):
        o.field("right", 4.7 * k, 4.7 * (k + 1), -0.5, 3.1, stone)
    for y in (6.35, 4.95):
        o.box("front", 0, 0, 20.7, 0.02, 0.04, y - 0.03, y + 0.03, dark)
    for t in (4.4, 7.55, 10.4, 11.85, 13.45, 14.85, 16.45, 17.95):
        o.box("front", 0, t - 0.025, t + 0.025, 0.02, 0.04, 6.35, 8.95, dark)
    for y in (6.4, 4.65):
        o.box("right", 20.7, 0, 37.6, 0, 0.03, y - 0.03, y + 0.03, dark)
        o.box("back", 37.6, 5.6, 20.7, 0, 0.03, y - 0.03, y + 0.03, "#a9a6a1")
    for d in (2.4, 6.35, 10.3, 14.25, 18.2, 22.1, 26.55, 30.2, 33.85):
        o.box("right", 20.7, d - 0.025, d + 0.025, 0, 0.03, 3.1, 8.95, dark)
    for t in (7.5, 10.8, 13.2, 15.4, 17.3, 19.1):
        o.box("back", 37.6, t - 0.02, t + 0.02, 0, 0.03, 0, 8.95, "#a9a6a1")
    o.win("front", (5.26, 6.96, 11.17, 14.2, 17.13), 1.4, 1.4, [4.9])
    for t in (7.3, 11.5, 14.55, 17.5):                               # red blinds behind the right leaf
        o.box("front", 0, t - 0.28, t + 0.28, 0.1, 0.13, 4.95, 6.25, "#c0532f")
    o.block(-0.3, 20.7, -1.15, 0, 3.28, 3.45, dark, dark)      # the long sloping canopy
    for k in range(4):
        o.block(-0.3, 20.7, -1.15 + 0.29 * k, 0, 3.45 + 0.07 * k, 3.52 + 0.07 * k, dark, dark)
    for t, d in ((-0.25, -0.9),):
        o.block(t, t + 0.12, d, d + 0.12, 2.9, 3.3, dark)
    raised = {"B": ["00 06 36 45 44 33 03", "33 42 41 30 00"], "A": ["00 26 40", "12 32"], "R": ["00 06 36 45 44 33 03", "23 40"], "3": ["06 36 45 44 33 13", "33 42 41 30 00"],
              "D": ["00 06 26 45 41 20 00"], "K": ["00 06", "46 03 40"], "I": ["20 26"], "N": ["00 06 40 46"], "O": ["10 01 05 16 36 45 41 30 10"]}
    for word, color, x0, x1, weight in (("BAR", red, 3.4, 6.3, 0.2), ("3D", blue, 7.5, 9.5, 0.22), ("KINO", red, 10.2, 13.6, 0.2)):
        step = (x1 - x0) / len(word)
        for k, letter in enumerate(word):
            wide = step * (0.3 if letter == "I" else 0.72)
            for stroke in raised[letter]:
                o.stroke("front", 0, [(x0 + step * k + (step - wide) / 2 + wide * int(p[0]) / 4, 3.92 + 0.68 * int(p[1]) / 6) for p in stroke.split()], weight, color, 0.6, 0.78)
        for t in _spread(x0 + 0.3, x1 - 0.3, len(word) + 1):
            o.box("front", 0, t - 0.015, t + 0.015, 0.66, 0.69, 3.5, 3.95, dark)
    script = (((14.35, 4.15), (14.7, 4.5), (14.62, 4.05), (14.9, 3.95), (15.4, 4.55)), ((15.4, 4.55), (15.55, 4.1), (15.35, 3.82), (15.1, 3.95)),
              ((15.55, 4.0), (16.0, 4.1), (16.5, 5.1)), ((16.0, 4.1), (16.15, 4.5)), ((16.75, 4.62), (16.3, 4.4), (16.75, 4.0), (17.05, 4.15)), ((17.05, 4.1), (17.25, 4.62), (17.6, 4.55)),
              ((18.35, 4.7), (17.95, 4.55), (17.8, 4.15), (18.0, 4.02), (18.35, 4.35)), ((18.45, 4.75), (18.4, 4.15), (18.8, 4.35)))
    for points in script:
        o.stroke("front", 0, points, 0.2, red, 0.6, 0.78)
    for t in (14.8, 16.1, 17.3, 18.4):
        o.box("front", 0, t - 0.015, t + 0.015, 0.66, 0.69, 3.5, 4.1, dark)
    o.shape("front", 0, [(14.26, 5.9), (15.0, 5.5), (15.6, 6.05), (15.53, 5.2), (15.85, 4.9), (15.0, 4.85), (14.17, 4.5), (14.42, 5.1), (14.26, 5.35)], "#e5a92f", out=0.8, rows=24, back=0.7)
    for a, b, low, high_ in ((0.55, 2.75, 0.5, 2.7), (8.55, 10.3, 0.5, 2.7), (18.35, 19.95, 0.5, 2.7), (10.45, 18.15, 1.05, 2.2)):
        o.box("front", 0, a - 0.08, b + 0.08, 0, 0.1, low - 0.08, high_ + 0.08, "#b9b9b4")
        o.box("front", 0, a, b, 0, 0.12, low, high_, "#d9c9a0")
    for k, color in enumerate(("#c9c2a5", "#cf7d35", "#3b4046", "#2e3b36", "#6f7f7a", "#3d6f73", "#46494e", "#3f7dc0", "#7a5aa0", "#d8cfae")):
        o.box("front", 0, 10.5 + 0.765 * k, 11.2 + 0.765 * k, 0.1, 0.14, 1.1, 2.15, color)
    o.box("front", 0, 18.45, 19.2, 0.1, 0.14, 1.7, 2.65, "#8e3f4a")
    o.box("front", 0, 3.3, 8.4, 0, 0.06, 0, 2.95, "#e8e8e4")
    for a, b, low, high_, color in ((3.45, 4.55, 0.95, 2.2, "#56636a"), (4.65, 5.75, 0.05, 2.2, "#2e2f31"), (5.85, 6.9, 0.95, 2.2, "#56636a"), (7.0, 8.3, 0.95, 2.2, "#56636a"),
                                    (3.45, 5.75, 2.35, 2.85, "#8d8f7a"), (5.85, 8.3, 2.35, 2.85, "#8d8f7a")):
        o.box("front", 0, a, b, 0, 0.09, low, high_, color)
    o.box("right", 20.7, 8.2, 9.75, 0, 0.06, 0, 2.3, "#3a302c")
    o.box("right", 20.7, 8.6, 9.5, 0, 0.09, 0.9, 2.1, "#59646a")
    o.box("right", 20.7, 14.55, 16.6, 0, 0.06, 0.15, 2.55, "#4f4642")
    o.box("right", 20.7, 15.55, 15.6, 0, 0.08, 0.15, 2.55, "#2f2926")
    o.box("right", 20.7, 13.8, 21.2, 0, 1.0, 2.85, 3.0, "#6a5548", "#6a5548")
    o.box("right", 20.7, 12.4, 24.5, 0, 1.6, -0.5, 0.12, "#a3988c")
    o.rail("right", 20.7, 12.3, 28.8, 1.65, 0.1, "#8d3b32")
    for k in range(5):
        o.box("right", 20.7, 26.6, 30.0, 0.24 * k, 0.24 * (k + 1), 3.0 - 0.09 * k, 3.06 - 0.09 * k, "#7d5244", "#7d5244")
    for a in (30.8, 32.95):
        o.box("right", 20.7, a, a + 1.15, 0, 0.06, 0.45, 2.5, "#33291f")
        o.box("right", 20.7, a + 0.2, a + 0.95, 0, 0.08, 0.9, 2.3, "#2b2f2b")
        for k in range(3):
            o.box("right", 20.7, a - 0.1, a + 1.25, 0.28 * k, 0.28 * (k + 1), -0.5, 0.45 - 0.15 * k, "#9d3d30")
    o.box("right", 20.7, 30.25, 32.35, 0, 0.25, 3.25, 4.2, "#e9e9e6")
    o.text("right", 20.7, 31.3, 3.55, 0.36, "ISKRA", "#c5282b", out=0.27, bold=3)
    o.box("right", 20.7, 30.1, 30.75, 0, 0.06, 4.85, 5.5, "#4a555b")
    o.box("right", 20.7, 30.7, 31.1, 0, 0.8, 4.4, 5.4, "#2f6b49")
    for d in (0.1, 12.6, 26.5, 37.4):
        o.box("right", 20.7, d - 0.06, d + 0.06, 0, 0.14, 0.2, 8.9, "#9ba0a3")
    o.win("back", (18.2, 16.3, 14.4, 11.95, 9.6), 0.8, 1.35, [4.9])
    o.win("back", (18.2, 16.3, 14.4, 11.95, 9.6), 0.8, 1.2, [1.45])
    o.win("left", (4, 9, 14, 19, 24), 1.2, 1.35, [4.9])
    o.door("left", 17, 1.1, 2.1, 0.2, "#6a5548", 1)
    o.vents([(19.2, 29.5)], 9.1, 10.1, (0.8, 0.8), "#6b4a40", "#8a3f31")
    o.vents([(10, 10), (14, 18)], 9.1, 9.7, (0.7, 0.7))
    E.append(o.entry(h, 245150840, "Kino Iskra, ul. 3 Maja 38 (róg Hożej)", [22.9854944, 53.8420573],
        dict(wall=side_panel, trim="#efeeea", roof="#77797a", glass="#47545b", sheet="#8a8a86", plinth=stone, base=side_panel, frame="#f3f2ee", accent=dark), 0.2,
        "20.7 x 37.6 m with a nearly flat roof at 9.0-9.2 m, rising to about 10 m over the rear third.",
        "the cinema with panels of pinkish grey plaster in a grid of dark joints above a ground floor faced with brown stone, a long dark sloping canopy with free-standing letters BAR, 3D, KINO and 'iskra' in script with a yellow star, "
        "a glazed entrance, poster cases and a long band of posters; posters in frames, two side doors with a canopy and a ramp with red rails, and the two doors of the club along ul. Hoża; white panels with two rows of narrow windows at the rear. "
        "Seen: the street front, the side along ul. Hoża and the rear, from the streets. Simplified: the script of 'iskra' is built from straight pieces, the pictures on the posters are plain colours. "
        "Windows and the door of the left side, towards the yard, are estimates, and so are the vents on the roof. Age, estimated from the looks only: post-war.",
        [seen_from("ul. 3 Maja and ul. Hoża, September 2024", "2024-09")]))

    # --- SP 6
    o = _School(h)
    cream, brown, white = "#ece4cc", "#55362f", "#f4f3ee"
    o.body(0, 35.6, 0, 12.4, 11.4)
    o.roof("hip", "parallel", (0, 35.5, 0.15, 12.15), 11.45, 13.5, over=0.45)
    nine = _spread(7.9, 27.9, 9)
    o.win("front", [t for t in nine if abs(t - 17.9) > 1], 1.55, 1.95, [1.35])
    o.win("front", nine, 1.55, 1.95, [5.1, 8.95])
    o.win("front", (3.35, 31.45, 33.35), 1.5, 1.95, [1.35, 5.1, 8.95])
    o.box("front", 0, 16.95, 19.0, 0, 0.1, 0.25, 2.75, white)
    for a, b in ((17.05, 17.45), (17.6, 18.45), (18.6, 18.9)):
        o.box("front", 0, a, b, 0, 0.13, 0.4, 2.6, "#4f5b61")
    o.box("front", 0, 14.0, 22.4, 0, 2.5, 3.45, 3.62, brown, brown)
    for k in range(5):
        o.box("front", 0, 14.0, 22.4, 0, 2.5 - 0.5 * k, 3.62 + 0.07 * k, 3.69 + 0.07 * k, brown, brown)
    for t in (14.3, 16.6, 20.0, 22.1):
        o.box("front", 0, t - 0.06, t + 0.06, 2.25, 2.37, 0, 3.45, brown)
    for k in range(2):
        o.box("front", 0, 15.5, 21.0, 0, 2.8 - 0.35 * k, -0.5, 0.13 + 0.12 * k, "#a39e94")
    o.rail("front", 0, 8.0, 15.3, 2.2, 0.1, "#6a4a42", 0.9)
    o.block(8.0, 15.3, -2.2, -0.9, -0.5, 0.12, "#a39e94")
    for t in (0.1, 6.3, 29.1, 35.4):
        o.box("front", 0.1, t - 0.06, t + 0.06, 0.0, 0.2, 0.2, 11.3, brown)
    o.win("left", (6.5,), 0.65, 0.95, [2.2, 5.4])
    o.win("back", (3.1, 5.4, 8.75, 10.7, 12.8, 16.3, 18.2, 20.4, 24.0, 29.6, 31.7, 33.8), 1.1, 2.0, [4.6, 8.4])
    o.win("back", (3.1, 5.4, 8.75, 10.7, 12.8, 16.3, 18.2, 20.4, 24.0, 29.6, 31.7, 33.8), 1.1, 1.8, [1.2])
    o.block(26.0, 28.4, 12.2, 14.3, -0.8, 10.6, cream, "#e6e4de")
    o.box("back", 14.3, 26.7, 27.7, 0, 0.06, 0.2, 2.3, "#6a4a42")
    for low in (4.6, 8.2):
        o.box("back", 14.3, 26.8, 27.6, 0, 0.06, low, low + 1.2, "#4f5b61")
    o.block(25.8, 28.6, 14.2, 15.2, 2.5, 2.65, brown, brown)
    o.vents([(2.6, 8.3), (13.6, 9.2), (23.6, 9.2)], 12.2, 13.8, (1.7, 0.6), "#4b332e", "#3a2a27")
    o.vents([(7.6, 7.4), (28.9, 6.2)], 12.4, 14.3, (0.7, 2.2), "#4b332e", "#3a2a27")
    o.vents([(7.0, 11.4), (11.2, 7.0), (15.0, 6.6), (21.8, 6.6), (25.6, 7.2)], 12.0, 13.9, (1.2, 0.6), "#4b332e", "#3a2a27")
    grid = [dict(roof=0, at_m=at, side=-1, up=up, width_m=1.45, length_m=1.25) for at in (*_spread(8.7, 13.2, 4), *_spread(15.7, 23.2, 6)) for up in (0.14, 0.36, 0.58)]
    E.append(o.entry(h, 228291563, "Szkoła Podstawowa nr 6, ul. Tartaczna 21", [23.0322509, 53.8537941],
        dict(wall=cream, trim=white, roof=brown, glass="#4f5b61", sheet=brown, plinth="#7d6a5c", base=cream, frame=white, accent=brown, recess="#33414c"), 0.2,
        "35.5 x 12.3 m, the two ends set back by 0.4 m; walls up to about 11.4 m, a low hipped roof with its ridge at 13.5 m.",
        "three storeys in plain cream plaster after insulation, a low brown hipped roof with dark chimneys and solar panels on the street slope, regular white two-leaf windows, the entrance in the middle under a wide brown canopy on posts. "
        "In October 2021 the same front was still beige with salmon bands between the windows. Seen: the front between lime trees, the blank west end with its two small windows, the western half of the rear and the stair tower there; "
        "roof and panels on the orthophoto. Estimates: the windows of the front hidden by trees (filled in on the even spacing), the ground floor and the eastern part of the rear, the east end (left blank). "
        "Age, estimated from the looks only: post-war.",
        [seen_from("ul. Tartaczna and ul. Lipowa, August 2024", "2024-08"),
         {"name": "Wikimedia Commons, 7688 October 2021 in Augustów.jpg (Rakoon)", "url": "https://commons.wikimedia.org/wiki/File:7688_October_2021_in_August%C3%B3w.jpg",
          "license": "CC0", "date": "2021-10-31", "status": "Observed"}], skylights=grid))

    # --- SP 4
    o = _School(h)
    pale, mint, green, teal, deep, roofing, grey = "#f0f6ee", "#e6f4e4", "#abd6a2", "#8fd3ba", "#4fa98a", "#dcdedd", "#8b8c8a"
    o.body(1.6, 11.31, 4.8, 12.5, 11.35, color=pale)
    o.body(6.5, 11.4, -0.1, 4.8, 10.9, color="#c0e6c6")
    o.body(0, 11.31, 12.5, 58.3, 9.3, color=mint)
    o.body(2.7, 16.1, 58.3, 67.1, 9.2, color=pale)
    o.body(11.3, 23.9, 47.6, 67.1, 9.2, color=green)
    o.body(23.9, 33, 49.7, 107, 9.2, color=green)
    o.body(33, 71.2, 58.8, 107, 11.4, color=green)
    o.body(31.8, 40.5, 54, 58.8, 9.0, color=green)
    o.roof("gable", "parallel", (1.6, 11.3, 4.8, 12.5), 11.35, 13.0, color=roofing, gable=pale, verge_m=0.2)
    o.roof("gable", "perpendicular", (0, 11.3, 12.5, 58.3), 9.3, 11.0, color=roofing, gable=green, over=0.4, verge_m=0)
    o.roof("gable", "parallel", (-0.04, 5.6, 30.75, 38.5), 9.5, 11.1, color=roofing, gable=green, over=0.2, verge_m=0.15)
    o.roof("gable", "perpendicular", (2.7, 10.6, 55, 67.1), 9.2, 10.7, color=roofing, gable=green, over=0.2, verge_m=0.1)
    o.roof("gable", "parallel", (6.6, 33.5, 49.8, 67), 9.2, 11.0, color=roofing, gable=pale, verge_m=0.2)
    o.roof("gable", "perpendicular", (23.9, 42.3, 58, 106.95), 9.2, 10.7, color=roofing, gable=green, over=0.4, verge_m=0.1)
    o.roof("gable", "perpendicular", (33, 71.1, 58.8, 106.9), 11.4, 13.2, color=roofing, gable=deep, over=0.3, verge_m=0.2)
    # ul. Sosnowa
    o.field("left", 4.8, 12.5, -0.5, 4.6, teal)
    for y in (4.8, 5.15):
        o.field("left", 4.8, 12.5, y, y + 0.16, teal)
    for at in (6.65, 9.0, 11.3):
        for y in (2.75, 6.05, 9.1):
            o.field("left", at - 1.0, at + 1.0, y - 0.18, y + 1.95, teal if y > 4 else deep, lift=0.03)
    o.win("left", (6.65, 9.0, 11.3), 1.55, 1.65, [2.85, 6.15, 9.2])
    for a, b in ((12.5, 30.75), (38.5, 58.3)):
        for n in range(3):
            x, y = a + (b - a) * n / 3, a + (b - a) * (n + 1) / 3
            o.field("left", x, y, -0.5, 1.7, teal)
            o.field("left", x, y, 1.95, 2.1, teal)
            o.field("left", x, y, 8.95, 9.2, deep)
    for a, b in ((30.75, 34.6), (34.6, 38.5)):
        o.field("left", a, b, -0.5, 2.3, teal)
        o.field("left", a, b, 2.3, 9.45, green)
        o.field("left", a, b, 5.3, 8.1, teal, lift=0.03)
    south = (14.6, 17.0, 19.4, 23.2, 25.6, 28.1, 31.9, 34.4, 36.9, 40.7, 43.2, 45.6, 49.4, 51.9, 54.4)
    o.win("left", south, 1.6, 1.6, [2.75, 6.15])
    o.win("left", (14.0, 19.8, 24.6, 28.2, 32.0, 37.0, 41.0, 44.5, 50, 54), 1.4, 1.0, [0.0])
    o.field("left", 58.3, 62.7, -0.5, 1.7, teal)
    o.field("left", 62.7, 67, -0.5, 1.7, teal)
    o.win("left", (60.0, 62.8, 65.5), 1.6, 1.6, [2.75, 6.15])
    for d in (12.55, 30.7, 38.55, 58.2):
        o.box("left", 0, d - 0.06, d + 0.06, 0, 0.14, 0.2, 9.2, "#e9ebe7")
    # the corner of ul. Konopnickiej: a rounded stair tower and the porch beside it
    for a, b in ((2.8, 4.8),):
        o.win("front", (4.9,), 0.9, 1.5, [5.2, 7.9], start=4)
    o.block(3.4, 6.7, 1.5, 4.85, 3.75, 4.0, "#b9c4b4", "#9aa39a")
    o.block(3.4, 6.7, 1.4, 1.5, 3.8, 4.85, "#8fcf6a")
    o.block(3.3, 3.4, 1.4, 4.85, 3.8, 4.85, "#8fcf6a")
    o.text("front", 1.4, 5.05, 4.1, 0.4, "SP 4", "#24613c", out=0.03, start=None, bold=3)
    o.block(3.6, 4.2, 1.8, 2.4, 0, 3.75, "#9a8377")
    o.block(3.3, 6.7, 1.3, 4.85, -0.5, 0.35, "#a7a39b")
    for k in range(2):
        o.block(3.3, 6.7, 1.3 - 0.3 * (k + 1), 1.3 - 0.3 * k, -0.5, 0.23 - 0.11 * k, "#a7a39b")
    o.box("front", 4.8, 4.3, 6.1, 0, 0.06, 0.35, 2.75, "#f1f1ed")
    o.box("front", 4.8, 4.45, 5.15, 0, 0.09, 0.5, 2.6, "#4a565c")
    o.box("front", 4.8, 5.25, 5.95, 0, 0.09, 0.5, 2.6, "#4a565c")
    o.win("right", (2.2,), 0.8, 3.2, [2.3, 6.4])
    # the schoolyard side of the long wing
    for a in (12.5, 17.6, 22.6, 27.6, 32.6, 37.6, 42.6):
        for y in (2.6, 6.0):
            o.field("right", a, min(a + 5, 47.6), y, y + 1.85, teal)
        o.field("right", a, min(a + 5, 47.6), -0.5, 1.3, deep)
        o.field("right", a, min(a + 5, 47.6), 1.6, 1.8, deep)
    o.win("right", south[:12], 1.6, 1.6, [2.75, 6.15])
    for a, b in ((6.5, 9.2),):
        o.field("right", 4.8, 12.5, 0, 1.3, deep)
    for d in (6.3, 7.4, 10.2):
        o.field("right", d, d + 0.28, 1.3, 10.6, "#cfe3c8")
    # the middle part facing the schoolyard
    for x, y in ((16.2, 20.1), (20.1, 24.1)):
        o.field("front", x, y, 6.2, 8.3, teal)
        o.field("front", x, y, 4.75, 6.2, "#d2d3c8")
        o.field("front", x, y, 2.7, 4.75, teal)
    for x in (11.4,):
        o.field("front", x, 16.1, -0.5, 1.3, deep)
        for y in (1.6, 2.0, 2.4):
            o.field("front", x, 16.1, y, y + 0.18, deep)
    o.win("front", (17.0, 18.9, 21.0, 22.9), 1.5, 1.8, [2.85, 6.4])
    o.box("front", 49.8, 24.0, 27.0, 0, 0.35, -0.5, 8.0, "#d2d3c8")
    o.box("front", 49.8, 24.0, 27.0, 0, 0.4, 8.0, 10.2, deep)
    for k in range(5):
        o.box("front", 49.8, 24.0 + 0.3 * k, 27.0 - 0.3 * k, 0, 0.4, 10.2 + 0.18 * k, 10.38 + 0.18 * k, deep)
    for t in (24.75, 26.25):
        o.box("front", 49.45, t - 0.5, t + 0.5, 0, 0.07, 4.2, 7.9, white)
        for k in range(4):
            o.box("front", 49.45, t - 0.42, t + 0.42, 0, 0.1, 4.28 + 0.92 * k, 5.1 + 0.92 * k, "#4a565c")
        o.box("front", 49.45, t - 0.42, t + 0.42, 0, 0.1, 1.5, 2.2, "#4a565c")
    o.win("front", (27.75, 30.1, 31.1), 0.85, 1.7, [6.4])
    o.win("front", (30.1, 31.1), 0.85, 1.7, [2.85])
    o.door("front", 28.2, 1.1, 2.3, 0.4, "#5f6b70", 3)
    o.box("front", 49.8, 27.5, 28.9, 0, 1.0, 3.2, 3.3, "#6f7472")
    o.field("front", 33.1, 36.6, 3.2, 8.2, "#c9ccc6")
    o.box("front", 54, 33.0, 36.8, 0, 0.12, 3.3, 8.2, white)
    for x in range(4):
        for y in range(5):
            o.box("front", 54, 33.15 + 0.9 * x, 33.95 + 0.9 * x, 0, 0.15, 3.42 + 0.96 * y, 4.3 + 0.96 * y, "#6b7d88")
    for k in range(5):
        o.box("front", 54, 33.0 + 0.38 * k, 36.8 - 0.38 * k, 0, 0.12, 8.2 + 0.22 * k, 8.42 + 0.22 * k, "#b9bdb8")
    # the hall
    for side, a, b in (("front", 40.5, 71.1), ("back", 34.8, 71.1), ("right", 58.8, 107)):
        n = 6 if side == "right" else 5
        for k in range(n):
            x, y = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
            o.field(side, x, y, -0.5, 1.5, deep)
            for level in (1.8, 2.2, 2.6):
                o.field(side, x, y, level, level + 0.18, deep)
            o.field(side, x, y, 8.9, 11.35, deep)
    for t in (37.6, 55.0, 57.0, 66.0):
        o.field("back", t, t + 0.25, -0.5, 11.35, "#dfe6da", lift=0.03)
    for t in (45.0, 52.0, 53.6, 64.0):
        o.field("front", t, t + 0.25, -0.5, 11.35, "#dfe6da", lift=0.03)
    o.box("back", 107, 42.8, 48.3, 0, 0.08, 4.9, 10.6, white)
    for x in range(4):
        for y in range(5):
            o.box("back", 107, 42.95 + 1.33 * x, 44.2 + 1.33 * x, 0, 0.11, 5.02 + 1.11 * y, 6.05 + 1.11 * y, "#7c8c97")
    o.door("back", 69.3, 1.5, 2.4, 0.1, "#c9ced0")
    # the end of the lower part beside the hall, towards ul. Zacisze
    o.field("back", 24, 34.6, -0.5, 1.5, grey)
    o.field("back", 25.2, 31.2, 4.0, 5.9, "#d2d3c8")
    o.field("back", 25.2, 31.2, 1.9, 4.0, "#d2d3c8")
    o.field("back", 25.2, 31.2, 6.3, 8.4, deep)
    o.win("back", (33.3, 29.4, 26.5), 1.75, 1.9, [6.4])
    o.win("back", (33.3,), 1.75, 1.8, [2.8])
    o.win("back", (29.4, 26.5), 1.75, 0.65, [4.0])
    o.win("back", (33.2, 29.4, 26.5), 0.95, 0.7, [0.25])
    # the gable and the rear of the middle part beside the car park
    o.field("back", 2.75, 6.6, 2.3, 9.15, green, lift=0.03)
    o.field("back", 6.6, 10.5, 2.3, 9.15, green, lift=0.03)
    o.field("back", 2.75, 6.6, -0.5, 2.3, teal)
    o.field("back", 6.6, 10.5, -0.5, 2.3, teal)
    for a, b in ((10.7, 17.2), (17.2, 23.8)):
        o.field("back", a, b, 5.2, 9.15, green)
        o.field("back", a, b, 4.8, 5.6, "#f0f1e4", lift=0.03)
        o.field("back", a, b, -0.5, 1.5, grey)
    for a, b in ((12.8, 14.2), (17.4, 17.8)):
        o.field("back", a, b, 5.65, 7.7, teal, lift=0.03)
        o.field("back", a, b, 2.8, 4.75, teal, lift=0.03)
    o.win("back", (11.9, 15.05, 16.75, 18.45), 1.45, 1.95, [5.7])
    o.win("back", (15.05, 16.75, 18.45), 1.45, 1.75, [2.8])
    o.win("back", (11.9,), 1.45, 0.65, [4.0])
    o.box("back", 67.1, 10.55, 10.7, 0, 0.14, 0.2, 9.1, "#f0f1ec")
    o.box("back", 107, 31.9, 32.05, 0, 0.14, 1.5, 9.1, "#f0f1ec")
    # the car park side
    row = (100.5, 98.0, 90.5, 87.3, 84.5, 81.6, 78.1, 74.6, 70.8)
    for a in _spread(67.1, 102.1, 8):
        o.field("left", a, a + 5, 1.5, 9.1, pale, start=20)
        o.field("left", a, a + 5, -0.5, 1.5, "#bdb6aa", start=20)
    o.field("left", 102.1, 107, 1.5, 9.1, pale, start=20)
    for d in (99.2, 88.9, 85.9, 83.1, 76.3):
        o.field("left", d - 0.4, d + 0.4, 6.4, 8.3, teal, start=20, lift=0.03)
        o.field("left", d - 0.4, d + 0.4, 2.8, 4.6, teal, start=20, lift=0.03)
    o.win("left", row, 1.65, 1.9, [6.4], start=20)
    o.win("left", (100.5, 98.0, 90.5, 84.5, 81.6, 78.1), 1.65, 1.8, [2.8], start=20)
    o.win("left", (87.3, 74.6), 1.65, 0.65, [4.0], start=20)
    o.box("left", 23.9, 92.2, 96.2, 0, 0.4, 0, 9.7, teal)
    for k in range(5):
        o.box("left", 23.9, 92.2 + 0.4 * k, 96.2 - 0.4 * k, 0, 0.4, 9.7 + 0.18 * k, 9.88 + 0.18 * k, teal)
    o.box("left", 23.5, 93.2, 95.1, 0, 0.07, 4.5, 8.4, white)
    for k in range(4):
        for x in (93.3, 94.2):
            o.box("left", 23.5, x, x + 0.8, 0, 0.1, 4.6 + 0.95 * k, 5.45 + 0.95 * k, "#4a565c")
    o.box("left", 23.5, 93.2, 95.1, 0, 0.1, 2.2, 2.95, "#4a565c")
    o.box("left", 23.9, 72.0, 107.0, 0, 2.3, -0.5, 1.35, "#c9c2b6", "#a9a49b")
    o.rail("left", 23.9, 72.0, 102.0, 2.25, 1.35, "#5b5f62")
    for k in range(7):
        o.box("left", 23.9, 102.5, 106.8, 2.3 + 0.3 * k, 2.6 + 0.3 * k, -0.5, 1.16 - 0.19 * k, "#b5afa4")
    o.box("left", 23.9, 102.6, 105.6, 0, 1.3, 1.35, 4.5, "#ecd187")
    for k in range(4):
        o.box("left", 23.9, 102.6 + 0.35 * k, 105.6 - 0.35 * k, 0, 1.3, 4.5 + 0.14 * k, 4.64 + 0.14 * k, "#ecd187")
    o.box("left", 22.6, 103.1, 105.1, 0, 0.06, 1.4, 4.0, "#5b6a70")
    o.box("left", 22.6, 104.06, 104.14, 0, 0.09, 1.4, 4.0, white)
    for x, low, high_ in ((18, 11.0, 12.0), (22, 11.0, 12.0), (27, 10.6, 11.6)):
        o.vents([(x, 58.4)], low - 0.8, high_, (1.4, 0.6), "#eef0ec", "#8d9192")
    o.vents([(5.6, d) for d in (17, 24, 28, 41, 48, 55)], 10.2, 11.7, (0.6, 1.5), "#eef0ec", "#8d9192")
    o.vents([(27.5, d) for d in (70, 77, 84, 91, 98)], 9.4, 10.9, (0.6, 1.4), "#eef0ec", "#8d9192")
    E.append(o.entry(h, 228291565, "Szkoła Podstawowa nr 4, ul. Konopnickiej 5", [22.9946702, 53.8483671],
        dict(wall=green, trim=white, roof=roofing, glass="#4f5d66", sheet="#a5d3bd", plinth=teal, base="#a7a39b", frame=white, accent=teal), 0.25,
        "a wing 11.3 m wide and 58 m long beside ul. Sosnowa with eaves at about 9.3 m, its street end three storeys high (11.4 m, gable 13 m) with a rounded tower of 10.9 m; a middle part of the same 9.2 m; "
        "a sports hall 38 x 48 m, eaves 11.4 m, ridge 13.2 m, with a lower strip of rooms along it.",
        "pastel green and white walls with turquoise bands and bases, nearly white sheet roofs. Towards ul. Sosnowa: groups of three windows on two floors over a high basement, a green gabled bay in the middle, the three-storey gable with windows in green surrounds. "
        "At the corner of ul. Konopnickiej the rounded stair tower and a porch with a light green sign. The sports hall in green with a darker gable, white vertical lines and one large square window; towards the car park a yellow portal on a raised terrace, a turquoise stair bay. "
        "Seen: the Sosnowa side, the corner, the schoolyard side from ul. Konopnickiej, the gable and the ends towards ul. Zacisze and the car park. Estimates: the exact places of the windows on the schoolyard side of the long wing, its basement windows behind pines, the far (north) side of the hall. "
        "Simplified: a tablet with text on the tower and the school's name beside the door are not drawn.",
        [seen_from("ul. Sosnowa, ul. Konopnickiej and ul. Zacisze, August 2024", "2024-08")]))

    # --- SP 3 (the frame is turned to stand square with the walls)
    o = _School(h)
    cream, pale, band, edge, rust, slate = "#efede4", "#b4c6a8", "#7fa07f", "#4e7a56", "#7a4a3c", "#66717a"
    o.body(1.5, 26.45, 0, 18.8, 13.2, color=cream)
    o.body(-0.1, 1.65, 6, 9.9, 10.8, color=cream)
    o.body(26.4, 35.2, 2.3, 15.5, 12.6, color=cream)
    o.body(32, 35.7, 0.8, 2.5, 7.6, color=cream)
    o.body(35.2, 60, 2.3, 21.5, 12.9, color=cream)
    o.body(59.9, 69.2, 4.7, 18.3, 12.4, color=cream)
    o.body(65.4, 69.2, 3.1, 4.9, 7.6, color=cream)
    o.body(69.2, 84.5, 4.8, 20.8, 9.3, color=cream)
    o.body(59.4, 74.2, 18.2, 42.9, 5.4, color=pale)
    o.body(56.3, 59.5, 28, 42.9, 5.0, color=pale)
    o.body(59.6, 90.35, 42.3, 51.3, 9.7, color=cream)
    o.body(68.7, 94.9, 51.2, 61.2, 9.4, color=cream)
    o.body(83.7, 92.9, 60.1, 69.7, 9.1, color=cream)
    o.body(92.9, 95.9, 60.1, 64.1, 5.4, color=pale)
    o.body(59.6, 68.8, 50, 55.2, 7.0, color=cream)
    o.body(32.1, 60.2, 49.7, 92.2, 7.9, color=cream)
    o.body(29.7, 46.2, 92.1, 96.7, 4.0, color=cream)
    o.body(46.2, 60, 92.1, 96.7, 7.0, color=cream)
    o.roof("gable", "perpendicular", (32.2, 60.1, 50, 92.1), 8.0, 11.0, over=0.5, color=slate, gable=cream, verge_m=0.3)
    o.block(45.2, 47.1, 52, 90, 10.6, 11.35, slate, slate)
    north = (3.75, 6.65, 9.6, 12.6, 16.0, 19.0, 22.05, 24.9)
    middle = (37.6, 40.8, 44.0, 47.1, 50.2, 53.4, 56.7)
    for places, a, b in ((north, 1.6, 26.4), (middle, 35.8, 60.0)):
        n = 5
        for k in range(n):
            x, y = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
            o.field("front", x, y, 12.2, 13.15 if a < 5 else 12.85, edge)
            o.field("front", x, y, 4.4, 5.1, band)
            o.field("front", x, y, -0.5, 1.1, "#8d8378")
            o.field("front", x, y, 1.1, 4.4, pale)
            for level in (1.5, 1.95, 2.4):
                o.field("front", x, y, level, level + 0.16, "#cfd8c0", lift=0.03)
        o.win("front", places, 2.15, 1.8, [2.45, 5.95, 9.3])
        o.win("front", places, 1.9, 0.7, [0.15])
        for c in (a + 4.2, b - 4.5):                          # the painted gables over the first floor
            o.shape("front", 0 if a < 5 else 2.4, [(c - 3.4, 7.85), (c + 3.4, 7.85), (c + 3.4, 8.15), (c, 9.05), (c - 3.4, 8.15)], band, out=0.04)
    o.win("front", (62.0, 64.2), 1.5, 1.8, [2.45, 5.95, 9.3])
    for a, b, low, line in ((32.0, 35.7, 7.6, 1.0), (65.5, 69.2, 7.6, 3.2)):      # stairs under a rust-brown lean-to roof
        for k in range(6):
            o.block(a - 0.1, b + 0.1, line - 0.2 + 0.28 * k, line + 1.6, low + 0.22 * k, low + 0.22 * (k + 1), rust, rust)
        o.box("front", line, a + 0.9, b - 0.9, 0, 0.06, 4.6, 5.6, "#55636a")
        o.box("front", line, a + 1.1, b - 1.1, 0, 0.06, 0.3, 2.4, "#8b8f8c")
    o.win("left", (8.0,), 1.0, 1.6, [3.5, 6.0])
    o.door("left", 8.0, 1.1, 2.1, 0.2, "#dfe2df")
    for y0, y1, color in ((12.2, 13.1, edge), (4.4, 5.1, band), (-0.5, 1.1, "#8d8378"), (1.1, 4.4, pale)):
        for a, b in ((0, 6), (9.9, 18.7)):
            o.field("left", a, b, y0, y1, color)
    o.win("back", north, 2.0, 1.75, [2.45, 5.95, 9.3])
    o.win("back", (37.6, 40.8, 44.0, 47.1, 50.2, 53.4), 2.0, 1.75, [2.45, 5.95, 9.3], start=30)
    # two-storey part towards ul. Mickiewicza
    for a, b in ((4.9, 12.8), (12.8, 20.7)):
        o.field("right", a, b, -0.5, 4.05, pale)
        o.field("right", a, b, 4.05, 4.65, band)
        o.field("right", a, b, 9.05, 9.3, edge)
    o.field("right", 5.4, 14.0, 4.85, 7.0, pale)
    o.field("right", 14.0, 17.0, 4.85, 7.0, pale)
    o.shape("right", 84.35, [(5.4, 6.95), (13.9, 6.95), (13.9, 7.45), (9.6, 8.45), (5.4, 7.45)], band, out=0.04)
    quad = (6.75, 9.7, 12.7, 15.6)
    o.win("right", quad, 2.15, 1.9, [4.9])
    o.win("right", quad, 2.15, 1.85, [1.45])
    for k, (wide, y) in enumerate(((1.9, 7.35), (1.3, 7.08), (2.1, 6.55), (2.2, 6.28))):    # the school's name, too small to spell here
        o.box("right", 84.35, 18.7 - wide / 2, 18.7 + wide / 2, 0, 0.05, y, y + (0.16 if k % 2 == 0 else 0.1), "#2b3570")
    o.stacks.append(dict(side="right", kind="roundel", at_m=18.7, sill_m=5.3, width_m=1.0, color="#e6ebee"))
    o.text("right", 84.35, 7.2, 4.1, 0.42, "SZKOŁA", "#b5477c", out=0.09, bold=2)
    o.text("right", 84.35, 10.7, 4.15, 0.36, "Z KLASĄ", "#59605c", out=0.09, bold=2)
    for a, b in ((69.3, 76.8), (76.8, 84.3)):
        o.field("back", a, b, -0.5, 4.05, pale)
        o.field("back", a, b, 4.05, 4.65, band)
        o.field("back", a, b, 9.05, 9.3, edge)
    o.win("back", (82.8, 79.8, 76.8), 1.6, 1.8, [1.4, 4.9])
    for a, b in ((69.3, 76.8), (76.8, 84.3)):
        o.field("front", a, b, -0.5, 4.05, pale)
        o.field("front", a, b, 4.05, 4.65, band)
    o.win("front", (71.6, 74.8, 78.0, 81.2), 2.0, 1.85, [1.45, 4.9])
    # the low link with the entrance
    for a, b in ((20.8, 28), (28, 35), (35, 42.3)):
        o.field("right", a, b, 3.75, 4.5, band, start=80)
        o.field("right", a, b, 5.15, 5.4, edge, start=80)
    o.win("right", (29.0, 32.0, 35.1, 38.1, 41.0), 2.15, 1.75, [1.35], start=80)
    o.box("right", 74.1, 22.6, 25.6, 0, 0.1, 0.1, 2.7, "#8a5a45")
    o.box("right", 74.1, 22.9, 25.3, 0, 0.14, 0.2, 2.5, "#4d5a60")
    for k in range(7):
        o.box("right", 74.1, 21.3, 27.0, 0, 4.2 - 0.6 * k, 3.3 + 0.16 * k, 3.46 + 0.16 * k, rust, rust)
    for d in (21.5, 26.8):
        for x in (1.0, 4.0):
            o.box("right", 74.1, d - 0.1, d + 0.1, x - 0.1, x + 0.1, 0, 3.3, rust)
    # the two-storey part on the right
    for a, b in ((74.2, 82.2), (82.2, 90.2)):
        o.field("front", a, b, -0.5, 4.05, pale, start=41)
        o.field("front", a, b, 4.05, 4.65, band, start=41)
        o.field("front", a, b, 9.4, 9.7, edge, start=41)
    o.field("front", 78.2, 86.8, 4.85, 7.0, pale, start=41)
    o.shape("front", 42.35, [(78.0, 6.95), (86.8, 6.95), (86.8, 7.45), (82.4, 8.45), (78.0, 7.45)], band, out=0.04)
    o.win("front", (76.6, 79.6, 82.6, 85.5, 88.6), 1.9, 1.9, [1.4, 4.9], start=41)
    o.field("right", 42.3, 51.2, -0.5, 4.05, pale)
    o.field("right", 42.3, 51.2, 4.05, 4.65, band)
    o.field("right", 43.0, 50.5, 4.85, 7.0, pale)
    o.shape("right", 90.3, [(43.0, 6.95), (50.5, 6.95), (50.5, 7.45), (46.7, 8.45), (43.0, 7.45)], band, out=0.04)
    o.win("right", (44.6, 48.6), 2.15, 1.9, [1.45, 4.95])
    o.field("right", 51.3, 60.1, -0.5, 4.1, pale)
    o.field("right", 51.3, 60.1, 4.1, 4.75, band)
    o.win("right", (52.9, 55.7, 58.4), 1.9, 1.6, [5.5])
    o.win("right", (52.9, 55.7, 58.4), 1.9, 0.85, [2.85])
    o.field("front", 90.4, 94.8, -0.5, 4.1, pale, start=41)
    o.field("front", 90.4, 94.8, 4.1, 4.75, band, start=41)
    for k in range(9):                                        # rust-brown sheet over the stairs beside it
        o.block(92.9, 95.95 - 0.33 * k, 60.2, 64.05, 5.4 + 0.3 * k, 5.4 + 0.3 * (k + 1), rust if k else cream, rust)
    o.field("right", 64.2, 69.6, -0.5, 4.2, pale)
    o.box("right", 92.9, 64.2, 69.7, 0, 1.9, 4.2, 4.4, rust, "#b8b2a6")
    o.rail("right", 92.9, 64.2, 69.6, 1.85, 4.4, rust, 1.05, 0.5)
    for d in (66.9, 69.6):
        o.box("right", 92.9, d - 0.07, d + 0.07, 1.65, 1.79, 0, 4.2, rust)
    o.win("right", (65.5,), 1.2, 1.35, [5.4])
    o.win("right", (68.4,), 1.6, 1.35, [5.4])
    o.box("right", 92.9, 66.8, 67.5, 0, 0.1, 4.45, 6.75, "#5a4034")
    o.win("right", (65.7, 68.2), 1.9, 0.75, [2.8])
    o.field("back", 84, 92.8, 4.1, 4.7, band)
    o.win("back", (80.5, 76.5, 72.5), 1.9, 1.8, [1.4, 4.9])
    # the sports hall
    for k in range(6):
        a, b = 61.2 + 5.1 * k, 61.2 + 5.1 * (k + 1)
        o.field("right", a, min(b, 91.9), 3.4, 3.9, band, start=75)
        o.win("right", (a + 2.55,), 3.9, 1.5, [5.6], start=75)
        o.win("right", (a + 2.55,), 3.9, 1.8, [1.1], start=75)
        o.box("right", 60.15, a - 0.15, a + 0.15, 0, 0.12, 0, 7.8, "#c9c7bd")
        o.win("left", (a + 2.55 - 5,), 3.9, 1.5, [5.2])
    o.win("right", (94.4,), 2.2, 1.4, [4.6, 1.2])
    for at in (36, 41, 52, 57):
        o.win("back", (at,), 2.0, 1.2, [1.6])
    o.vents([(5, 10), (10, 5), (12, 14), (19, 5), (21, 13), (39, 7), (42, 15), (47, 7), (49, 15), (56, 8)], 12.9, 14.0, (2.4, 0.7), "#8d8f8a")
    o.vents([(72, 12), (77, 10), (81, 16), (72, 47), (79, 47), (86, 49), (74, 56), (80, 55), (87, 57)], 9.3, 10.4, (1.6, 0.7), "#8d8f8a")
    E.append(o.entry(h, 228291561, "Szkoła Podstawowa nr 3, ul. Mickiewicza 1", [22.9776083, 53.8406414],
        dict(wall=cream, trim=white, roof="#6f7673", glass="#4f5b62", sheet=edge, plinth="#9aa392", base=pale, frame=white, accent=band), 0.3,
        "two bars of three storeys over a basement along ul. Kościelna, about 13 m high; two-storey parts of 9.3-9.7 m towards ul. Mickiewicza joined by a low link of 5.4 m; a sports hall 28 x 42 m with its ridge at 11 m.",
        "cream and pale green walls with green bands, painted green gables over some windows and dark green roof edges, flat roofs. Towards ul. Mickiewicza: the two-storey block with four three-leaf windows on each floor, the school's name and round emblem; "
        "the low link with the entrance under a rust-brown sheet roof on posts; the second block with a small lean-to over stairs and a balcony on posts. Along ul. Kościelna three rows of three-leaf windows and two projecting stairs with rust-brown roofs. "
        "Grey-blue sheet roof of the sports hall with a raised middle band. Seen: the side of ul. Mickiewicza and, between spruces, the side of ul. Kościelna with its north end. "
        "Estimates: every window towards the inner courtyard and the playing field, the windows of the hall (seen only from far away), the windows hidden by the spruces, the ground floor of the inner link. "
        "Simplified: the roof of the hall is symmetrical here, in the survey its eastern side runs lower; the name on the wall is drawn as plain lines.",
        [seen_from("ul. Mickiewicza and ul. Kościelna, September 2024", "2024-09")], frame_turn_deg=-12.7))

    # --- I LO
    o = _School(h)
    mint, orange, pier, dark, maroon, navy = "#cfe1d2", "#dfae63", "#a9b7aa", "#4c3a36", "#93323c", "#2c355f"
    o.body(24.3, 84.2, 57.1, 70, 12.9, color=mint)
    o.body(-0.1, 24.5, 56.2, 73.7, 12.7, color=mint)
    o.body(9.0, 9.9, 8, 36, 10.5, color=mint)
    o.body(9.9, 24.35, 8, 36, 8.1, color=mint)
    o.body(9.1, 24.35, 36, 44.1, 7.4, color=orange)
    o.body(24.35, 32.5, 8, 57.1, 4.2, color=mint)
    o.body(9.0, 32.5, -0.1, 8, 3.6, color="#dcb95f")
    for k in range(12):                                       # the hall's roof falls from the lettered wall to the corridor
        o.block(9.2 + 1.26 * k, 9.2 + 1.26 * (k + 1), 8, 36, 8.0, 10.6 - 0.2 * k, "#e7ebe6", "#5d6063")
    for k in range(10):                                       # the low front part: a green roof rising towards the hall
        o.block(9.0, 32.4, -0.6 + 0.86 * k, 8.0, 3.5 + 0.28 * k, 3.78 + 0.28 * k, "#4b5a52", "#5f8068")
    for t in (19.3, 21.2):
        o.block(t - 0.35, t + 0.35, 2.2, 6.0, 5.6, 6.15, "#e6d24a", "#e6d24a")
    for t in (9.3, 15.0, 17.6, 24.0, 32.1):                   # slanting concrete frames before the low front
        o.block(t - 0.22, t + 0.22, -1.6, -1.1, -0.5, 3.0, "#d8b75c")
        for k in range(8):
            o.block(t - 0.22, t + 0.22, -1.6 + 0.5 * k, -0.7 + 0.5 * k, 2.8 + 0.42 * k, 3.35 + 0.42 * k, "#b7ac86")
    for a, b in ((9.1, 16.8), (16.8, 24.6), (24.6, 32.3)):
        o.field("front", a, b, -0.5, 0.45, dark)
    o.field("front", 27.5, 32.3, 0.45, 3.5, "#cfdcc0")
    o.win("front", (10.8, 13.0), 1.5, 0.95, [2.1])
    o.door("front", 16.3, 1.6, 2.2, 0.3, "#1f5b41", 2)
    o.win("front", (20.0,), 0.9, 0.95, [2.1])
    o.win("front", (25.5, 30.0), 1.9, 1.7, [1.35])
    o.win("right", (3.6,), 1.6, 1.4, [1.6], start=40)
    # the lettered wall of the sports hall
    for a, b, low, high_ in ((8, 36, 8.45, 10.6), (34.9, 36, 0.2, 8.5), (8, 9.1, 0.2, 8.5), (9.1, 34.9, 1.9, 2.15)):
        o.box("left", 9.1, a, b, 0, 0.35, low, high_, "#f0f1ee")
    for n in range(4):
        o.field("left", 9.1 + 6.45 * n, 9.1 + 6.45 * (n + 1), 0.6, 1.9, "#cfe0cd")
        o.field("left", 9.1 + 6.45 * n, 9.1 + 6.45 * (n + 1), -0.5, 0.6, "#75605a")
    high_windows = _spread(32.15, 11.3, 8)
    for a, b in zip([33.9, *high_windows], [*high_windows, 10.3]):
        if a - b > 1.2:
            o.field("left", (b + 0.5) if b > 10.4 else b, (a - 0.5) if a < 33.8 else a, 5.35, 8.4, orange)
    o.win("left", high_windows, 0.95, 2.95, [5.4])
    o.win("left", _spread(33.6, 10.0, 16), 0.95, 2.5, [2.5])
    for letter, at, color in (("Z", 34.35, "#b3293c"), ("S", 33.55, "#1f6d4c"), ("O", 32.75, navy)):
        o.text("left", 9.1, at, 8.95, 0.95, letter, color, out=0.75, bold=5)
    o.text("left", 9.1, 25.0, 9.0, 0.6, "I LICEUM OGÓLNOKSZTAŁCĄCE", maroon, out=0.4, bold=3)
    o.text("left", 9.1, 12.85, 9.02, 0.5, "IM. G. PIRAMOWICZA", navy, out=0.4, bold=2)
    # the low link behind the courtyard
    o.win("left", (54.3, 50.6, 47.2, 44.9), 2.4, 1.55, [1.6], start=20)
    o.box("left", 24.35, 48.5, 52.8, 0, 0.08, 3.5, 4.15, "#eef0ee")
    o.win("right", _spread(11, 54, 12), 2.2, 1.6, [1.5], start=60)
    # the long bar
    floors = (3.0, 6.45, 9.9)
    tall = _spread(40.8, 71.8, 11)
    o.win("front", tall, 1.9, 2.15, floors)
    for t in (*[t - 1.55 for t in tall], 73.3):
        o.box("front", 57.2, t - 0.35, t + 0.35, 0, 0.12, 2.6, 12.4, pier)
    o.win("front", (76.5, 79.3, 82.1), 1.8, 1.25, (3.4, 6.9, 10.4))
    for a, b in ((24.6, 31.1), (31.1, 37.6)):
        o.field("front", a, b, 5.0, 12.9, orange)
    o.win("front", (27.0, 29.9), 1.7, 2.0, (6.45, 9.9))
    o.win("front", (34.4,), 1.5, 0.9, (7.5, 10.9))
    for a in _spread(24.4, 74.2, 6):
        o.field("front", a, a + 9.9, -0.5, 1.3, dark)
    o.win("front", _spread(41, 82, 14), 0.9, 0.6, [0.45])
    o.win("front", _spread(2.6, 21.8, 7), 2.1, 2.1, floors, start=50)
    for a in (0, 8.1, 16.2):
        o.field("front", a, a + 8.1, -0.5, 1.3, dark, start=50)
    for a, b in ((57.3, 63.6), (63.6, 69.8)):                 # the west end with the address
        o.field("right", a, b, 1.5, 12.9, orange)
        o.field("right", a, b, -0.5, 1.5, dark)
    o.win("right", (62.0,), 2.2, 2.0, (6.0, 9.65))
    o.field("right", 60.9, 63.1, 8.0, 9.6, mint, lift=0.03)
    o.box("right", 84.1, 60.8, 63.2, 0, 0.08, 1.6, 4.5, white)
    for a in (60.95, 61.75, 62.5):
        o.box("right", 84.1, a, a + 0.6, 0, 0.11, 1.75, 4.35, "#55656a")
    o.box("right", 84.1, 59.8, 64.6, 0, 1.7, 4.75, 4.9, "#6d8073", "#6d8073")
    for k in range(8):
        o.box("right", 84.1, 60.0 - 0.16 * k, 64.4 + 0.16 * k, 1.8 + 0.32 * k, 2.12 + 0.32 * k, -0.5, 1.4 - 0.18 * k, "#8d8a84")
    o.box("right", 84.1, 59.9, 64.5, 0, 1.8, -0.5, 1.5, "#8d8a84")
    for d in (59.9, 64.5):
        for k in range(7):
            o.box("right", 84.1, d - 0.03, d + 0.03, 0.6 * k, 0.6 * k + 0.06, 1.4 - 0.3 * max(0, k - 3), 2.5 - 0.32 * max(0, k - 3), "#4f5557")
        o.box("right", 84.1, d - 0.03, d + 0.03, 0, 1.8, 2.42, 2.5, "#4f5557")
    o.text("right", 84.1, 66.75, 7.05, 0.49, "ŚRÓDMIEŚCIE 31", "#4b3d33", out=0.07, bold=3)
    for a in _spread(24.5, 74.2, 6):
        o.field("back", a, min(a + 9.95, 84), 1.3, 12.9, "#eef0ea")
        o.field("back", a, min(a + 9.95, 84), -0.5, 1.3, dark)
    long_side = _spread(26.6, 82.2, 19)
    o.win("back", long_side, 2.0, 2.1, floors)
    for t in [t + 1.54 for t in long_side[:-1]]:
        o.box("back", 69.9, t - 0.4, t + 0.4, 0, 0.12, 2.6, 12.4, pier)
    for a in (0, 8.15, 16.3):
        o.field("back", a, a + 8.1, 1.3, 12.7, "#eef0ea")
        o.field("back", a, a + 8.1, -0.5, 1.3, dark)
    wide = _spread(3.4, 21.8, 6)
    o.win("back", wide, 2.4, 2.15, floors)
    for t in [t + 1.84 for t in wide[:-1]]:
        o.box("back", 73.6, t - 0.5, t + 0.5, 0, 0.12, 2.6, 12.2, pier)
    for a, b in ((56.4, 62.1), (62.1, 67.8), (67.8, 73.5)):
        o.field("left", a, b, -0.5, 12.7, orange)
    o.box("left", 0, 57.3, 61.4, 0, 2.2, -0.5, 3.4, "#d9e6da", "#8c9692")
    o.box("left", -2.2, 58.4, 60.4, 0, 0.06, 0.4, 2.8, "#56656a")
    o.box("left", -2.2, 57.8, 61.0, 0, 0.9, -0.5, 0.3, "#8d8a84")
    o.win("left", (64.6,), 2.0, 1.6, [1.8])
    o.vents([(2.6, 61.5)], 12.5, 14.6, (1.6, 1.0), "#8c8b87")
    o.vents([(t, 63.5 + 1.4 * (k % 2)) for k, t in enumerate((30, 36, 43, 50, 57, 64, 71, 77, 81))], 12.8, 13.8, (0.7, 2.3), "#a3a19c")
    o.vents([(t, d) for t in (6, 10, 14, 18, 21) for d in (62, 67)], 12.6, 13.2, (1.6, 0.6), "#a3a19c")
    o.vents([(19.5, d) for d in (13, 18, 23, 28)], 8.6, 9.9, (0.8, 0.8), "#7a5a50")
    E.append(o.entry(h, 244917846, "I Liceum Ogólnokształcące (ZSO), Śródmieście 31", [22.9866697, 53.8380387],
        dict(wall=mint, trim=white, roof="#5d6063", glass="#4b5a63", sheet="#7d8a86", plinth=dark, base=mint, frame=white, accent=pier), 0.3,
        "a three-storey bar 84 m long and 12.7 m deep (17 m at its eastern end), flat roof at 12.7-12.9 m; a sports hall 15 x 28 m whose roof falls from 10.6 m at the lettered wall to about 8.2 m; corridor 4.2 m; a low front part of 3.6-6.5 m.",
        "pale mint walls with grey-green piers between the windows, orange end walls and an orange strip by the corner of the courtyard, a dark brown plinth. The sports hall with a white frame, eight tall windows between orange panels, a lower row of sixteen narrow windows and the school's name above; "
        "the western end with the words 'Śródmieście 31' and a raised entrance under a canopy; the low front part with slanting concrete frames, a green sheet roof and a green door. Seen: the hall, the courtyard and the south side from ul. Brzostowskiego in May 2013, the west end and north side in October 2023, the low front on a user panorama of March 2020. "
        "Estimates: the number and even spacing of the windows on both long sides (partly hidden by trees), the eastern end behind trees with its porch, the corridor's windows towards the playing field, how the front part's openings are spread. "
        "Simplified: 'im. G. Piramowicza' is written in capitals. The hall and courtyard may have been repainted since 2013.",
        [seen_from("ul. Brzostowskiego (May 2013), ul. Licealna (October 2023) and a user panorama of March 2020", "2013-05"),
         {"name": "Wikimedia Commons, ZSO Augustów.JPG (Gettyng)", "url": "https://commons.wikimedia.org/wiki/File:ZSO_August%C3%B3w.JPG", "license": "CC BY-SA 3.0", "date": "2013", "status": "Observed"}]))

    # --- II LO
    o = _School(h)
    plaster, tile, red, base = "#f0ece0", "#9c3f38", "#7c2f2c", "#8f8378"
    o.body(0, 9.65, 0, 25.3, 8.9)
    o.body(9.6, 44.95, 8.35, 25.3, 8.9)
    o.body(44.9, 54.7, 0, 25.3, 8.9)
    o.roof("hip", "parallel", (0, 54.6, 8.4, 25.2), 8.9, 16.3, over=0.55)
    o.roof("hip", "perpendicular", (0, 9.6, 0, 17.5), 8.9, 12.9, over=0.55)
    o.roof("hip", "perpendicular", (44.9, 54.6, 0, 17.5), 8.9, 12.9, over=0.55)
    for side, line, a, b in (("front", 0, 0, 9.6), ("front", 0, 44.9, 54.6), ("front", 8.4, 9.6, 44.9), ("left", 0, 0, 25.2), ("right", 54.6, 0, 25.2), ("back", 25.2, 0, 54.6),
                             ("right", 9.6, 0, 8.4), ("left", 44.9, 0, 8.4)):
        o.box(side, line, a, b, 0, 0.22, 8.45, 8.75, "#faf7ee", "#faf7ee")
        o.box(side, line, a, b, 0, 0.09, 5.1, 5.22, "#faf7ee")
        o.box(side, line, a, b, 0, 0.1, 0.55 if side != "back" else 1.3, 0.75 if side != "back" else 1.45, red)
    o.win("front", (2.7, 5.4, 8.0, 47.6, 52.4), 1.95, 2.05, [2.5, 5.95])
    small = (11.6, 17.0, 20.6, 24.1, 27.25, 30.4, 33.9, 38.0, 43.4)
    o.win("front", small, 1.45, 2.0, [2.45, 5.9])
    o.win("front", (14.0, 40.7), 1.45, 1.6, [6.3])
    for t in (14.0, 40.7):                                    # the two arched doorways
        o.box("front", 8.4, t - 1.25, t + 1.25, 0, 0.12, 0, 2.7, "#faf7ee")
        o.stacks.append(dict(side="front", kind="roundel", at_m=t, sill_m=2.7, width_m=2.0, frame_m=0.3, half=True, color="#6d2f27", out_m=0.08))
        o.box("front", 8.4, t - 1.0, t + 1.0, 0, 0.17, 0.1, 2.72, "#6d2f27")
        o.box("front", 8.4, t - 0.03, t + 0.03, 0, 0.19, 0.1, 2.72, "#4c1f1b")
        o.box("front", 8.4, t - 1.4, t + 1.4, 0, 1.2, -0.5, 0.1, "#b0aba1")
    o.block(34.3, 39.2, 6.5, 7.6, 0, 0.9, plaster, "#b1362f")
    for k in range(6):
        o.block(34.3 + 0.8 * k, 35.1 + 0.8 * k, 6.5, 7.6, 0.9, 1.7 - 0.14 * k, plaster, "#b1362f")
    frame_, pane_ = red, "#47525a"
    for t in (13.8, 20.5, 27.25, 34.0, 40.6):                 # hipped dormers with three windows
        o.block(t - 1.75, t + 1.75, 10.6, 13.2, 10.2, 12.45, plaster, tile)
        o.roof("hip", "perpendicular", (t - 1.75, t + 1.75, 10.6, 16.5), 12.45, 13.9, over=0.35)
        for k in (-1, 0, 1):
            o.j.window("front", 10.6, t + 1.03 * k, 0.7, 11.05, 12.2, frame_, pane_, panes=2, transom=0.5, out=0.05)
    # towards the park the ground lies about a storey and a half lower
    for a in _spread(0, 47.775, 8):
        o.field("back", a, a + 6.825, -1.0, 1.3, base)
    o.box("back", 25.2, 0, 54.6, -0.1, 0.05, -2.6, 0, base)
    rear = (51.9, 49.1, 45.9, 43.0, 39.8, 37.1, 29.6, 26.7, 23.7, 16.1, 13.2, 10.3, 7.3, 4.7, 1.9)
    o.win("back", rear, 1.75, 2.1, [2.45, 5.8])
    for t in (51.9, 48.2, 45.9, 43.5, 38.7, 29.8, 27.1, 24.0, 16.2, 13.3, 10.2, 6.5, 2.4):
        o.j.window("back", 25.25, t, 1.45, -0.7, 0.75, frame_, pane_, panes=2, transom=0.5, out=0.08)
    for t in (33.4, 19.9):                                    # stair bays carried up into gabled dormers
        o.block(t - 1.65, t + 1.65, 21.0, 25.22, 8.7, 11.4, plaster, tile)
        o.roof("gable", "perpendicular", (t - 1.65, t + 1.65, 17.5, 25.22), 11.4, 13.1, over=0.3, verge_m=0.3)
        o.j.window("back", 25.22, t, 1.15, 9.3, 11.1, frame_, pane_, panes=2, transom=0.5, out=0.08)
        for low in (3.45, 4.95, 6.5):
            o.j.window("back", 25.25, t, 1.1, low, low + 1.25, frame_, pane_, panes=2, transom=0.5, out=0.08)
        for x in (-1.45, 1.45):
            o.box("back", 25.2, t + x - 0.22, t + x + 0.22, 0, 0.12, -1.0, 8.4, "#9a9187")
        o.box("back", 25.2, t - 0.6, t + 0.6, 0, 0.12, -0.9, 2.1, "#7b3a2c")
        o.box("back", 25.2, t - 0.35, t + 0.35, 0, 0.14, 0.3, 1.7, "#4a3029")
        for k in range(3):
            o.box("back", 25.2, t - 0.95 + 0.2 * k, t + 0.95 - 0.2 * k, 0, 1.1, 2.5 + 0.12 * k, 2.62 + 0.12 * k, "#6f665c", "#6f665c")
        for k in range(5):
            o.box("back", 25.2, t - 1.3 - 0.2 * k, t + 1.3 + 0.2 * k, 0.5 * k, 0.5 * (k + 1), -2.6, -0.95 - 0.18 * k, "#8c4436")
    o.block(21.6, 31.7, 20.5, 24.0, 8.9, 11.75, plaster, tile)       # the long dormer between them
    o.block(21.4, 31.9, 17.5, 24.4, 11.75, 11.95, tile, tile)
    for k in range(6):
        o.j.window("back", 24.0, 22.6 + 1.62 * k, 1.0, 10.1, 11.4, frame_, pane_, panes=2, transom=0.5, out=0.06)
    for t in (41.2, 13.9):
        o.block(t - 2.1, t + 2.1, 19.5, 23.4, 9.8, 11.9, plaster, tile)
        o.roof("hip", "perpendicular", (t - 2.1, t + 2.1, 17.0, 23.4), 11.9, 13.3, over=0.35)
        for k in (-1, 0, 1):
            o.j.window("back", 23.4, t + 1.15 * k, 0.85, 10.35, 11.6, frame_, pane_, panes=2, transom=0.5, out=0.06)
    o.win("left", (7.6, 10.1, 12.6, 16.2), 1.4, 2.05, [2.5, 5.95])
    o.box("left", 0, 3.3, 4.1, 0, 0.05, 3.1, 3.8, "#33302e")
    o.box("left", 0, 11.65, 11.77, 0, 0.16, 0.1, 8.6, "#9e3a34")
    o.win("right", (4.0, 9.6, 15.2, 20.8), 1.5, 2.0, [2.45, 5.9])
    for side, line, places in (("front", 0, (0.15, 9.45, 45.05, 54.45)), ("front", 8.4, (22.3, 32.2)), ("back", 25.2, (0.2, 9.2, 22.0, 31.4, 46.9, 54.4))):
        for t in places:
            o.box(side, line, t - 0.06, t + 0.06, 0, 0.16, 0.1, 8.6, "#9e3a34")
    o.vents([(8, 19.4), (22, 17.4), (26.5, 19), (41.5, 17.4), (46.5, 19.2)], 12.2, 17.2, (0.6, 0.9), "#b39a8c", "#7b4a42")
    o.vents([(3.8, 11), (50.8, 11)], 10.5, 13.9, (0.6, 0.9), "#b39a8c", "#7b4a42")
    E.append(o.entry(h, 198312071, "II Liceum Ogólnokształcące, al. Wyszyńskiego 1", [22.9989345, 53.8468125],
        dict(wall=plaster, trim=red, roof=tile, glass="#47525a", sheet=tile, plinth="#e6e1d4", base=plaster, frame=red, accent="#9a9187"), 0.2,
        "a U-shaped plan of 54.6 x 25.2 m with two wings towards ul. 29 Listopada; eaves 8.9 m above the front yard and about 10.5 m above the lower ground at the rear, main ridge about 16.3 m, wing ridges 12.9 m.",
        "cream walls, red sheet roofs with hips, windows in dark red frames, a red line above the plinth and red downpipes; five hipped dormers and two arched doorways towards the street; on the park side a grey-brown basement storey, two stair bays with grey strips carried up into gabled dormers, "
        "a long dormer between them and a hipped one on each side. Seen: the street front from two places in May 2026 (its middle between pines) and the park side on a user panorama of March 2020. "
        "Estimates: the windows of the northern side wall, the rear third of the southern one, some windows of the middle of the front, the ramp by the right door, the level of the ground at the rear. Age: not established from a source; the plan and roof look like the years between the wars or around 1950.",
        [seen_from("ul. 29 Listopada, May 2026, and a user panorama of March 2020 on the park side", "2026-05")]))

    # --- ACE
    o = _School(h)
    beige, terra, sage, brown, stripe, pink = "#dccbb4", "#c4998a", "#bcc3b4", "#5f4542", "#d9c9b0", "#c49a94"
    o.body(60.8, 83, -0.1, 13.15, 7.4, color=beige)
    o.body(62, 77.2, 13.1, 19, 4.5, color=beige)
    o.body(62, 67, 18.9, 43.1, 5.0, color=beige)
    o.body(67, 83, 18.7, 43.9, 9.2, color=beige)
    o.body(57.4, 77, 43, 52.5, 6.2, color=beige)
    o.body(62.6, 77, 52.4, 65.3, 7.2, color=beige)
    o.body(7.1, 62.75, 58.1, 74.5, 15.2, color=beige)
    o.body(61.3, 72.6, 65.2, 84, 3.8, color=beige)
    o.body(72.4, 80.2, 67.7, 74.8, 3.2, color=beige)
    o.body(58, 89.1, 83.8, 110.1, 7.4, color=beige)
    o.body(-0.1, 12.9, 85.2, 119.1, 8.6, color=beige)
    # the front block: its left half stands on posts over the driveway
    o.block(43.25, 60.85, 0.02, 13.08, 2.8, 7.4, beige, "#77797a")
    for a, b, color in ((43.25, 44.1, sage), (49.4, 55.7, sage), (60.8, 66.4, sage), (71.9, 77.5, sage), (82.0, 82.9, sage)):
        o.box("front", 0, a, b, 0, 0.04, 3.1, 6.95, color)
    bays = [45.3 + 2.87 * k for k in range(13)]
    for k, t in enumerate(bays):
        if k % 4 == 2:
            o.box("front", 0, t + 1.1, t + 1.77, 0, 0.06, 4.0, 5.95, pink)
        o.j.window("front", 0, t, 2.15, 4.0, 5.95, white, "#4f5d66", panes=3, transom=0.72, out=0.08)
    o.box("front", 0, 43.25, 82.9, 0, 0.1, 6.95, 7.4, "#f1f0ea")
    o.box("left", 43.25, 0, 13.1, 0, 0.1, 6.95, 7.4, "#f1f0ea")
    o.box("front", 0, 43.25, 82.9, 0, 0.05, 2.8, 3.1, "#e9e6dc")
    for d in (2.2, 5.1, 8.0, 10.9):
        o.j.window("left", 43.25, d, 2.15, 4.0, 5.95, white, "#4f5d66", panes=3, transom=0.72, out=0.08)
    for t in bays[:6]:
        o.j.window("back", 13.08, t, 2.15, 4.0, 5.95, white, "#4f5d66", panes=3, transom=0.72, out=0.08)
    for t in (44.5, 49.9, 55.3, 59.4):
        for d in (0.9, 12.2):
            o.block(t - 0.28, t + 0.28, d - 0.28, d + 0.28, -0.5, 2.8, brown)
    for a, b in ((60.8, 68.2), (68.2, 75.6), (75.6, 82.9)):
        o.field("front", a, b, -0.5, 2.8, brown)
        for y in (0.9, 1.85):
            o.field("front", a, b, y, y + 0.1, stripe, lift=0.03)
    o.win("front", [62.4 + 2.87 * k for k in range(7)], 1.9, 1.5, [1.05])
    for a, b in ((0, 6.5), (6.5, 13.1)):
        o.field("right", a, b, -0.5, 2.8, brown)
        o.box("left", 60.8, a, b, 0, 0.04, -0.5, 2.8, brown)
    o.win("right", (2.2, 5.1, 8.0, 10.9), 2.1, 1.95, [4.0])
    o.box("front", 0, 50.7, 54.6, 0, 0.12, 3.22, 3.75, "#f4f5f3")
    o.text("front", 0, 52.7, 3.48, 0.125, "AUGUSTOWSKIE CENTRUM", "#2b4a6d", out=0.15, bold=2)
    o.text("front", 0, 52.7, 3.28, 0.125, "EDUKACYJNE", "#2b4a6d", out=0.15, bold=2)
    o.box("front", 0, 50.8, 51.1, 0.12, 0.14, 3.3, 3.65, "#4a8f3e")
    o.box("front", 0, 54.2, 54.5, 0.12, 0.14, 3.3, 3.65, "#2d4f8e")
    # the long wing beside the lawn
    for a, b in ((19, 25), (25, 31), (31, 37), (37, 43)):
        o.field("left", a, b, -0.5, 1.4, brown, start=56)
        o.field("left", a, b, 4.2, 5.0, "#e9e6dc", start=56)
    o.win("left", _spread(21, 41.5, 7), 2.3, 1.6, [1.9], start=56)
    for a in (19, 27.3, 35.6):
        o.field("right", a, a + 8.3, 3.9, 4.3, "#f1f0ea")
        o.field("right", a, a + 8.3, -0.5, 1.0, brown)
    o.win("right", _spread(21, 41.8, 8), 2.2, 1.8, [1.5, 5.3])
    for a, b in ((20, 28), (28, 36), (36, 43)):
        o.field("left", a, b, 7.3, 7.9, terra, start=66)
    o.win("left", _spread(21.5, 41.5, 7), 2.3, 1.2, [5.8], start=66)
    # entrance from the lawn
    o.field("left", 43.1, 47.7, -0.5, 4.2, beige, start=50)
    o.box("left", 57.5, 45.6, 50.2, 0, 0.12, 1.1, 4.4, brown)
    for d in (45.9, 47.0, 48.1, 49.2):
        o.box("left", 57.5, d, d + 0.95, 0, 0.15, 1.2, 3.5, "#39474d")
    for d in (46.1, 48.0):
        o.box("left", 57.5, d, d + 1.5, 0, 0.16, 3.65, 4.2, "#b7313a")
    o.box("left", 57.5, 43.2, 52.4, 0, 1.2, 4.5, 4.75, "#5b4a44", "#77797a")
    for k in range(7):
        o.box("left", 57.5, 44.8, 51.0, 1.2 + 0.32 * k, 1.52 + 0.32 * k, -0.5, 1.0 - 0.15 * k, "#a5a199")
    o.box("left", 57.5, 44.8, 51.0, 0, 1.2, -0.5, 1.1, "#a5a199")
    # the four-storey bar
    axes = [20.3 + 2.71 * k for k in range(16)]
    for a in _spread(7.2, 53.5, 6):
        b = a + 9.26
        o.field("front", a, b, -0.5, 3.9, brown, start=56)
        for y in (0.75, 2.2):
            o.field("front", a, b, y, y + 0.12, stripe, start=56, lift=0.03)
        o.field("front", a, b, 3.9, 4.25, "#f1f0ea", start=56)
        o.field("front", a, b, 11.5, 15.2, terra, start=56)
        o.field("front", a, b, 11.25, 11.6, "#f1f0ea", start=56, lift=0.03)
        o.field("back", a, b, -0.5, 3.9, brown)
        o.field("back", a, b, 3.9, 4.25, "#f1f0ea")
        o.field("back", a, b, 11.5, 15.2, terra)
    o.win("front", axes, 1.8, 2.05, [1.2], start=56)
    o.win("front", axes, 1.8, 1.75, [5.0, 8.55, 12.0], start=56)
    for k, t in enumerate(axes[:-1]):
        o.box("front", 58.2, t + 1.1, t + 1.6, 0, 0.1, 1.0 if k % 2 else 4.25, 14.4, "#eceae2" if k % 2 == 0 else terra)
    o.box("front", 58.2, 16.6, 18.8, 0, 0.12, 0.9, 14.4, white)      # the glazed stairs
    for n in range(9):
        for k in range(3):
            o.box("front", 58.2, 16.7 + 0.7 * k, 17.35 + 0.7 * k, 0, 0.15, 1.0 + 1.48 * n, 2.38 + 1.48 * n, "#55656e")
    for a, b in ((58.2, 66.3), (66.3, 74.4)):
        o.field("left", a, b, -0.5, 3.9, brown, start=1)
        for y in (0.75, 2.2):
            o.field("left", a, b, y, y + 0.12, stripe, start=1, lift=0.03)
        o.field("left", a, b, 3.9, 4.25, "#f1f0ea", start=1)
        o.field("left", a, b, 11.5, 15.2, terra, start=1)
        o.field("left", a, b, 11.25, 11.6, "#f1f0ea", start=1, lift=0.03)
    o.field("left", 59.5, 66.5, 4.25, 13.9, terra, start=1, lift=0.04)
    o.win("left", (65.75,), 1.1, 2.0, [1.2], start=1)
    o.win("left", (65.65,), 1.1, 1.55, [5.1, 8.6, 12.1], start=1)
    o.win("left", (62.2,), 4.3, 2.0, [1.2], start=1)
    o.win("left", (62.2,), 4.3, 1.55, [5.1, 8.6, 12.1], start=1)
    for y, high_ in ((1.2, 2.0), (5.1, 1.55), (8.6, 1.55), (12.1, 1.55)):
        for d in (60.9, 61.75, 62.6, 63.45):
            o.box("left", 7.2, d - 0.04, d + 0.04, 0, 0.17, y, y + high_, white)
        o.box("left", 7.2, 60.1, 64.3, 0, 0.17, y + high_ * 0.66, y + high_ * 0.66 + 0.07, white)
    o.box("left", 7.2, 64.65, 65.0, 0, 0.2, 0.9, 13.9, beige)
    o.win("back", _spread(14, 59, 17), 1.8, 1.8, [1.2, 5.0, 8.55, 12.0])
    for a, b, c, d in ((7.0, 62.9, 57.95, 58.25), (7.0, 62.9, 74.35, 74.65), (7.0, 7.3, 57.95, 74.65), (62.6, 62.9, 57.95, 74.65)):
        o.block(a, b, c, d, 14.9, 15.35, "#f1f0ea", "#6f7473")
    # the bridge over the driveway and the wing behind it
    o.block(7.2, 10.8, 74.4, 85.25, 4.0, 8.7, beige, "#77797a")
    o.block(4.4, 10.8, 81.6, 85.25, 4.0, 8.7, beige, "#77797a")
    o.box("left", 7.2, 74.5, 81.6, 0, 0.05, 4.0, 4.3, "#f1f0ea")
    for d in (76.4, 79.7):
        o.j.window("left", 7.2, d, 2.3, 5.5, 7.9, white, "#4f5d66", panes=3, transom=0.75, out=0.08)
        o.j.window("right", 10.8, d, 2.3, 5.5, 7.9, white, "#4f5d66", panes=3, transom=0.75, out=0.08)
    o.j.window("front", 81.6, 5.8, 1.5, 5.5, 7.9, white, "#4f5d66", panes=1, transom=0.75, out=0.08)
    o.j.window("left", 4.4, 83.5, 1.9, 5.5, 7.9, white, "#4f5d66", panes=1, transom=0.75, out=0.08)
    for t, d in ((4.8, 82.0), (7.5, 81.2), (10.4, 81.2), (7.5, 75.2), (4.8, 84.8)):
        o.block(t - 0.3, t + 0.3, d - 0.3, d + 0.3, -0.5, 4.0, brown)
    o.block(1.0, 10.6, 81.9, 85.2, -0.5, 0.7, "#a5a199")
    o.rail("front", 81.9, 1.1, 10.5, 0.0, 0.7, "#6d7274")
    for side, a, b in (("left", 85.3, 119), ("right", 85.3, 119), ("front", 0, 12.6), ("back", 0, 12.6)):
        n = max(1, round((b - a) / 8))
        for k in range(n):
            x, y = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
            extra = dict(start=84) if side == "front" else dict(start=20) if side == "right" else {}
            o.field(side, x, y, -0.5, 4.0, brown, **extra)
            for level in (1.1, 2.5):
                o.field(side, x, y, level, level + 0.12, stripe, lift=0.03, **extra)
            o.field(side, x, y, 4.0, 4.3, "#f1f0ea", **extra)
    o.box("front", 85.2, 5.2, 8.0, 0, 0.06, 0.7, 3.2, "#2f3436")
    o.win("left", _spread(90, 116, 8), 2.2, 1.8, [1.4, 5.4])
    o.win("right", _spread(90, 116, 8), 2.2, 1.8, [1.4, 5.4], start=20)
    o.win("right", _spread(88, 92, 2), 2.0, 1.4, [1.4])
    o.vents([(t, d) for t, d in ((12, 62), (18, 68), (23, 66), (24.5, 70), (29, 66), (35, 67), (40, 65), (44, 64), (45, 67), (48, 63), (50, 67))], 15.1, 16.0, (1.3, 0.6), "#9b9a93")
    E.append(o.entry(h, 256564962, "Augustowskie Centrum Edukacyjne, al. Wyszyńskiego 3", [22.9997346, 53.8484088],
        dict(wall=beige, trim=white, roof="#77797a", glass="#4f5d66", sheet="#8e8f8a", plinth=brown, base="#a5a199", frame=white, accent=terra), 0.12,
        "a street block 39.6 x 13 m, 7.4 m high, lifted on posts over its left half; two-storey links of 5-9 m; a four-storey bar 55.5 x 16.3 m, 15.2 m high; a rear wing 12.6 x 34 m, 8.6 m high, reached by a bridge over the driveway; lower workshops behind.",
        "beige walls with terracotta and sage green fields, white bands and a dark brown ground floor with pale stripes, flat roofs. The street block with an even row of three-leaf windows and the name plate of the centre; the four-storey bar with a glazed stair, vertical strips between the windows and, "
        "at its end, broad windows in a terracotta recess; the bridge on brown posts. Seen: the street block (October 2021 and October 2023), the end and the front of the four-storey bar, the bridge and the entrance from the lawn (July 2012, November 2019). "
        "Estimates: every wall facing the rear yard and the wood, the workshops at the back (left without windows), the side walls of the links, the number of windows on the rear of the four-storey bar. The dormitory next door and the sports hall are separate buildings and are not part of this entry.",
        [seen_from("al. Wyszyńskiego (October 2023) and the school grounds (July 2012), and a user panorama of November 2019", "2023-10"),
         {"name": "Wikimedia Commons, 20211031 123841 October 2021 in Augustów.jpg (Rakoon)", "url": "https://commons.wikimedia.org/wiki/File:20211031_123841_October_2021_in_August%C3%B3w.jpg",
          "license": "CC0", "date": "2021-10-31", "status": "Observed"}], frame_turn_deg=-3.7))

    # --- ZSZ nr 2, the former Technical Schools: a brick barrack and its post-war additions
    o = _School(h)
    brick, shade, tile, plaster, cap = "#bfa56c", "#a58c58", "#9a4b46", "#e3cf9c", "#7d4a44"
    o.body(0, 97.35, 6.2, 26.85, 8.4, color=brick, pattern="brick", plinth_m=0.9)
    o.body(-0.1, 26.1, 26.8, 38.2, 4.9, color=brick, pattern="brick")
    o.body(97.3, 105.15, 6.3, 24.8, 7.8, color=plaster)
    o.body(105.1, 112.5, -0.1, 28.5, 5.2, color=plaster)
    o.body(112.5, 126.6, -0.1, 28.5, 8.6, color=plaster)
    o.roof("gable", "parallel", (0, 97.3, 6.2, 26.8), 8.4, 12.4, over=0.4, color=tile, gable=brick, pattern="brick", verge_m=0.1)
    o.block(-0.15, 26.2, 26.8, 38.3, 4.88, 5.08, cap, tile)
    for t in (25.6, 52.6, 71.2):                              # fire walls showing as low ribs on the roof
        for k in range(14):
            d = 6.2 + 20.6 * k / 14
            y = 8.4 + 4.0 * (1 - abs(d + 0.736 - 16.5) / 10.3)
            o.block(t - 0.14, t + 0.14, d, d + 20.6 / 14, y - 0.5, y + 0.24, cap, cap)

    def mirrored(t):
        return 97.3 - t

    for side, line, sign in (("front", 6.2, 1), ("back", 26.8, 1)):
        if side == "back":
            clear = lambda t: t > 27  # noqa: E731
        else:
            clear = lambda t: True  # noqa: E731
        for a, b, low, high_, out, color in ((0, 97.3, 4.4, 4.62, 0.1, "#9b9688"), (0, 97.3, 4.0, 4.4, 0.05, shade), (0, 97.3, 7.95, 8.15, 0.12, shade), (0, 97.3, 8.15, 8.35, 0.22, brick)):
            o.box(side, line, a if side == "front" or low > 5 else 26.2, b, 0, out, low, high_, color)
        for k in range(150):                                  # the row of small brackets under the eaves
            t = 5.3 + (92 - 5.3) * k / 149
            if not 44.6 < t < 50.7:
                o.box(side, line, t - 0.13, t + 0.13, 0, 0.1, 7.6, 7.95, shade)
        for a, b in ((0, 4.9), (44.9, 50.4), (92.4, 97.3)):   # end and middle projections with stepped parapets
            base_ = 0.0 if clear(a) else 5.0
            o.box(side, line, a, b, 0, 0.35, -0.5 if base_ == 0 else base_, 9.3, brick, cap, "brick")
            o.box(side, line, a - 0.1, b + 0.1, 0, 0.5, 8.85, 9.15, brick, cap)
            for x in (a + 0.05, b - 0.6):
                for y in _spread(1.0, 7.4, 9):
                    if y > base_:
                        o.box(side, line, x, x + 0.55, 0.35, 0.42, y, y + 0.5, shade)
            for k in range(9):
                t = a + 0.5 + (b - a - 1.0) * k / 8
                o.box(side, line, t - 0.12, t + 0.12, 0.35, 0.46, 8.3, 8.85, shade)
            deep = line + (0.35 if side == "back" else -0.35)
            middle_ = (a + b) / 2
            inner = 0.75 if side == "front" else -0.75
            for half, low, high_ in (((b - a) / 2 - 0.05, 9.3, 10.2), ((b - a) / 2 - 1.15, 10.2, 11.1)):
                o.block(middle_ - half, middle_ + half, *sorted((deep, deep + inner)), low, high_, brick, cap)
                o.j.blocks[-1]["pattern"] = "brick"
                o.block(middle_ - half - 0.08, middle_ + half + 0.08, *sorted((deep - 0.08 * sign * (1 if side == "front" else -1), deep + inner)), high_, high_ + 0.12, cap, cap)
            if 40 < middle_ < 60:
                for k in range(5):
                    o.block(middle_ - 1.4 + 0.26 * k, middle_ + 1.4 - 0.26 * k, *sorted((deep, deep + inner)), 11.2 + 0.28 * k, 11.48 + 0.28 * k, brick, cap)
            for low, high_ in ((1.7, 1.6), (5.6, 1.6)):
                if low > base_:
                    o.shape(side, deep, [(middle_ + 1.05 * sin(v * pi / 10), low + high_ - 0.45 + 1.0 * cos(v * pi / 10)) for v in range(-5, 6)], shade, out=0.06)
                    o.shape(side, deep, [(middle_ + 0.75 * sin(v * pi / 10), low + high_ - 0.45 + 0.62 * cos(v * pi / 10)) for v in range(-5, 6)], white, out=0.09)
                    o.shape(side, deep, [(middle_ + 0.62 * sin(v * pi / 10), low + high_ - 0.45 + 0.5 * cos(v * pi / 10)) for v in range(-5, 6)], "#46525a", out=0.11)
                    o.j.window(side, deep, middle_, 1.45, low, low + high_ - 0.45, white, "#46525a", panes=2, out=0.1)
        half_row = [6.6, *[start + step for start in (9.1, 16.3, 23.5, 30.7, 37.9) for step in (0, 1.95, 3.9)]]
        for t in [*half_row, *[mirrored(v) for v in half_row]]:
            arched = abs(t - 6.6) < 0.1 or abs(mirrored(t) - 6.6) < 0.1
            for low, high_ in ((1.45, 2.15), (5.45, 2.05)):
                if clear(t) or low > 5:
                    o.win(side, (t,), 1.3 if arched else 1.02, high_, [low], **(dict(arched=True) if arched else dict(wall_m=low)))
                    o.box(side, line, t - 0.75, t + 0.75, 0, 0.07, low + high_ + (0.22 if not arched else 0.3), low + high_ + (0.42 if not arched else 0.45), shade)
                    o.box(side, line, t - 0.65, t + 0.65, 0, 0.12, low - 0.2, low - 0.08, shade)
        for t in (5.1, 15.2, 29.5, 44.6, 50.7, 67.8, 82.1, 92.2):
            o.box(side, line, t - 0.07, t + 0.07, 0, 0.2, 0.2 if clear(t) else 5.1, 8.3, "#a9adb0")
    o.win("left", (30.0, 34.5), 1.5, 1.3, [1.6])
    o.win("back", (3, 8, 13, 18, 23), 1.6, 1.3, [1.6])
    o.vents([(8, 12), (21, 12), (35, 12.5), (47, 13), (60, 12.5), (74, 12.5), (88, 13)], 10.0, 11.9, (0.5, 0.5), "#8c5a50", tile)
    o.vents([(16, 21), (88.5, 12.5)], 10.6, 13.2, (1.3, 0.7), "#b07058", tile)
    # the entrance and the low annexes at the southern end
    o.field("front", 97.5, 105, -0.5, 3.6, "#e8d7a8")
    o.win("front", (99.6, 103.0), 2.2, 1.6, [5.0])
    o.box("front", 6.3, 97.9, 102.2, 0, 1.6, 0.6, 3.3, "#e0cd9d", "#6d4a40")
    o.box("front", 6.3, 97.6, 104.9, 0, 2.1, 3.3, 3.55, "#5b3d35", "#5b3d35")
    o.box("front", 4.7, 98.1, 102.0, 0, 0.07, 0.65, 3.2, "#4d2f2a")
    for a in (98.3, 99.5, 100.7):
        o.box("front", 4.7, a, a + 1.0, 0, 0.1, 0.8, 3.05, "#4a5358")
    o.win("front", (103.7,), 1.7, 1.4, [1.6])
    for k in range(4):
        o.box("front", 4.7, 97.9, 102.4, 0.35 * k, 0.35 * (k + 1), -0.5, 0.6 - 0.15 * k, "#bdb8ac")
    for a in (97.9, 102.4):
        o.box("front", 4.7, a - 0.03, a + 0.03, 0, 1.4, 1.4, 1.46, "#3f7a56")
    for side, a, b in (("front", 105.2, 112.4), ("front", 112.5, 119.5), ("front", 119.5, 126.5)):
        o.field(side, a, b, -0.5, 1.1, "#5b3a33")
    for a, b in ((0, 9.5), (9.5, 19), (19, 28.3)):
        o.field("right", a, b, -0.5, 1.1, "#5b3a33")
    o.win("front", (106.9, 110.3), 1.1, 0.9, [2.6])
    o.door("front", 123.8, 1.4, 2.2, 0.7, "#8a7b62", 4)
    o.box("front", 0, 122.8, 124.9, 0, 1.2, 3.2, 3.32, "#3f7a56")
    o.win("front", (116.5, 120.5), 1.8, 1.1, [6.6])
    o.win("right", _spread(3.5, 25, 6), 2.6, 2.0, [4.6])
    o.win("back", (108.5,), 1.4, 1.2, [2.4])
    E.append(o.entry(h, 291358448, "Dawny Zespół Szkół Technicznych (ZSZ nr 2), ul. Komunalna / Tytoniowa 6", [23.0069819, 53.8539981],
        dict(wall=brick, trim=white, roof="#62676b", glass="#46525a", sheet="#6b5a50", plinth="#8c8375", base=plaster, frame=white, accent=shade), 0.3,
        "a brick wing 97.3 x 20.6 m with eaves at about 8.4 m and the ridge at 12.4 m, a low annex of 4.9 m behind its northern end; at the southern end a link of 7.8 m and an annex of 5.2 and 8.6 m.",
        "a long two-storey building of yellow brick, formerly barracks and then a school: white windows in threes, brick bands and brackets under the eaves, projections with stepped parapets in the middle and at both ends, a red sheet roof; pale yellow plastered additions with the entrance at the southern end. "
        "Read off four press and web photographs, all taken from the west: a panorama of the southern end, the front from the south, the front from the north and the corner by the entrance. There is no Street View in ul. Komunalna. "
        "Estimates: the exact number of windows and their spacing along the front, the whole rear (drawn like the front) and the annex behind it, the sides of the southern annexes, all levels on the walls. The school was closed; what the building is used for now was not established. "
        "Age: local press calls it historic; readers' comments under the article speak of barracks of the Krechowiecki Uhlans, which is not confirmed by a source here.",
        [{"name": "Dziennik Powiatowy, photograph with the article on the future of the school building", "url": "https://www.dziennikpowiatowy.pl/artykul/14309,jaka-bedzie-przyszlosc-budynku-szkoly", "license": "(c) publisher; consulted as reference", "date": "2025-01", "status": "Estimated"},
         {"name": "Augustow.org, photograph of the Zespół Szkół Technicznych", "url": "https://augustow.org/wp-content/uploads/2020/10/zespol-szkol-technicznych-5.jpg", "license": "(c) publisher; consulted as reference", "date": "2020-10", "status": "Estimated"},
         {"name": "Szkolnictwo.pl, photograph of the Zespół Szkół Technicznych", "url": "https://szkolnictwo.pl/zdj/PB/PB0155.jpg", "license": "(c) publisher; consulted as reference", "date": "undated", "status": "Estimated"}], frame_turn_deg=-3.4))

    # --- the three-storey block at the northern end of the same school
    o = _School(h)
    render = "#c9b9a3"
    o.body(20.1, 30.2, -0.1, 31.9, 11.0, color=render)
    o.body(-0.1, 20.2, -0.1, 31.9, 4.6, color="#cfc2b0")
    o.win("left", _spread(3.2, 28.8, 8), 1.75, 1.5, [5.4, 8.5], start=10)
    o.box("left", 20.1, 4.6, 8.0, 0, 0.06, 6.95, 8.2, "#2f9a4f")
    o.text("left", 20.1, 6.3, 7.65, 0.2, "ZESPÓŁ SZKÓŁ", "#ead75a", out=0.08, bold=2)
    o.text("left", 20.1, 6.3, 7.25, 0.2, "TECHNICZNYCH", "#ead75a", out=0.08, bold=2)
    o.win("front", (22.6, 27.9), 1.0, 1.7, [1.3, 5.2, 8.3])
    o.win("front", (7.2, 10.4, 13.4), 2.2, 1.9, [1.1])
    o.box("front", 0, 15.2, 17.0, 0, 0.08, 0.2, 2.7, "#eceae4")
    o.win("front", (18.8,), 1.4, 1.5, [1.5])
    o.box("front", 0, 25.2, 30.1, 0, 2.0, -0.5, 3.0, render, "#8d9ea3")
    o.box("front", 0, 25.0, 30.2, 0, 2.4, 3.0, 3.25, "#6b7478", "#8d9ea3")
    o.box("front", -2.0, 26.0, 27.9, 0, 0.07, 1.1, 2.5, white)
    for a in (26.08, 27.0):
        o.box("front", -2.0, a, a + 0.82, 0, 0.1, 1.18, 2.42, "#48535a")
    o.box("front", -2.0, 28.8, 29.8, 0, 0.06, 0.1, 2.4, "#38322f")
    o.win("left", _spread(17.5, 29.5, 5), 1.8, 1.4, [1.3])
    o.win("left", (3.0, 7.0, 11.0), 1.8, 1.4, [1.3])
    o.win("back", (22.6, 27.5), 1.6, 1.5, [1.5, 5.2, 8.3])
    o.vents([(25, 8), (25, 20)], 11, 11.9, (1.6, 0.8), "#9a9489")
    E.append(o.entry(h, 291358449, "Dawny Zespół Szkół Technicznych, blok trzypiętrowy, ul. Tytoniowa 6", [23.0072961, 53.8546472],
        dict(wall=render, trim=white, roof="#62676b", glass="#48535a", sheet="#5c5a57", plinth="#b4a999", base=render, frame=white, accent="#8d9ea3"), 0.3,
        "a block 10 x 32 m, 11 m high, with a low part of 4.6 m along its northern side.",
        "a plain three-storey block in greyish beige render with a flat roof joined to the northern end of the brick barracks, a small glazed entrance between them and a green banner with the school's name on the wall towards ul. Tytoniowa. "
        "Seen: the western end and part of the long northern wall on a press photograph, and part of the northern wall from ul. Tytoniowa in September 2024. Estimates: the number of windows, the eastern end, the rear and most of the low part. Post-war, estimated from the looks only.",
        [seen_from("ul. Tytoniowa, September 2024", "2024-09"),
         {"name": "Dziennik Powiatowy, photograph with the article on the future of the school building", "url": "https://www.dziennikpowiatowy.pl/artykul/14309,jaka-bedzie-przyszlosc-budynku-szkoly", "license": "(c) publisher; consulted as reference", "date": "2025-01", "status": "Estimated"}]))
    return E


def _tools(h, street, date="2024-09"):
    """The list of entries of one street and the small helpers that all its houses share."""
    E, month = [], "September" if date.endswith("09") else "August"
    view = dict(_street_view(street, date), name=f"Google Street View, {street}, {month} {date[:4]} (looked at in a browser; visual reference only, not copied)")
    ortho = {"name": "GUGiK orthophoto (StandardResolution)", "url": "https://mapy.geoportal.gov.pl/wss/service/PZGIK/ORTO/WMS/StandardResolution",
             "license": "Open data of GUGiK; used for roof outlines", "date": "2026-12", "status": "Derived"}

    def add(o, way, name, anchor, outline, colors, measured, seen, age, base=0.1, **more):
        for body in o.bodies:            # the sheet edge of a wall top would show through the roof, so the last strip is a plain block
            t0, t1, d0, d1 = body["rect_m"]
            for roof in o.roofs:
                a, b, c, d = roof["rect_m"]
                if abs(roof["eave_m"] - body["height_m"]) < 0.25 and a < t0 + 0.4 and b > t1 - 0.4 and c < d0 + 0.4 and d > d1 - 0.4:
                    body["height_m"] = round(roof["eave_m"] - 0.15, 2)
                    o.block(t0, t1, d0, d1, roof["eave_m"] - 0.2, roof["eave_m"] - 0.01, body.get("color", colors["wall"]))
                    break
        tints = dict(dict(trim=colors["wall"], frame="#f0efeb", glass="#4a555b", sheet=colors["wall"], base=colors["wall"], accent=colors["wall"]), **colors)
        E.append(o.entry(h, way, name, anchor, tints, base, measured, seen + " Age, estimated from the looks only: " + age, [view, ortho],
                         outline_m=[[float(v) for v in rect] for rect in outline], **more))

    def pane(o, side, line, a, b, low, high, frame="#f0efeb", panes=2, transom=0.0, casing=None, wide=0.12, out=0.06, glass="#4a555b"):
        """A window, in a casing board or a plaster surround if a colour is given."""
        if casing:
            o.box(side, line, a - wide, b + wide, -0.02, 0.05, low - wide, high + wide, casing)
        o.j.window(side, line, (a + b) / 2, b - a, low, high, frame, glass, panes, transom, out)

    def leaf(o, side, line, at, width, low, high, color, frame="#f0efeb", steps=0, stone="#9a958c"):
        o.box(side, line, at - width / 2 - 0.1, at + width / 2 + 0.1, -0.02, 0.07, low, high + 0.1, frame)
        o.box(side, line, at - width / 2, at + width / 2, 0, 0.1, low, high, color)
        for k in range(steps):
            o.box(side, line, at - width / 2 - 0.25, at + width / 2 + 0.25, 0, 0.45 + 0.3 * (steps - 1 - k), -0.5, low * (k + 1) / steps, stone)

    def stack(o, t, d, low, high, size=(0.6, 0.6), color="#8f5a45"):
        o.block(t - size[0] / 2, t + size[0] / 2, d - size[1] / 2, d + size[1] / 2, low, high, color)
        o.j.blocks[-1]["pattern"] = "brick"
        o.block(t - size[0] / 2 - 0.06, t + size[0] / 2 + 0.06, d - size[1] / 2 - 0.06, d + size[1] / 2 + 0.06, high, high + 0.1, "#6f675f")

    def lean(o, side, wall, out, a, b, high, low, color, over=0.2, **more):
        """A single slope falling from the wall to `out`; its other half lies inside the house."""
        span = sorted((out, 2 * wall - out))
        rect = (a, b, *span) if side in ("front", "back") else (*span, a, b)
        o.roof("gable", "parallel" if side in ("front", "back") else "perpendicular", rect, low, high, over, color=color, verge_m=0.12, **more)

    def slope(o, t0, t1, d0, d1, y0, y1, wall, roof, floor=None, thick=0.18, n=16):
        """A single slope in fine steps from y0 at d0 to y1 at d1: a slab, or a solid down to `floor`."""
        thick = max(thick, abs(y1 - y0) / n + 0.05)
        for k in range(n):
            y = y0 + (y1 - y0) * (k + 0.5) / n
            o.block(t0, t1, d0 + (d1 - d0) * k / n, d0 + (d1 - d0) * (k + 1) / n, y - thick, y, roof, roof)
            if floor is not None:
                o.block(t0 + 0.12, t1 - 0.12, d0 + (d1 - d0) * k / n, d0 + (d1 - d0) * (k + 1) / n, floor, y - thick, wall, roof)

    def skylight(o, side, line, at, low, high, eave, pitch, color="#56646d", half=0.35):
        """A roof window lying on the slope that rises from `eave` on `line`."""
        sign, n = (1 if side == "front" else -1), 6
        for k in range(n):
            a, b = (line + sign * (low + (high - low) * j / n) for j in (k, k + 1))
            y = eave + pitch * (low + (high - low) * (k + 1) / n) + 0.06
            o.block(at - half, at + half, *sorted((a, b)), y - 0.15, y, color)

    def flight(o, a, b, d0, d1, low, high, n, color="#9a958c", top=None):
        """Steps along the front from height `low` at t=a up to `high` at t=b."""
        for k in range(n):
            p, q = sorted((a + (b - a) * k / n, a + (b - a) * (k + 1) / n))
            o.block(p, q, d0, d1, -0.5, low + (high - low) * (k + 1) / n, color, top)

    return E, add, pane, leaf, stack, lean, slope, skylight, flight


def _kilinskiego(h):
    """Ul. Kilińskiego from ul. 3 Maja to the Netta end. Number 10 and Sienkiewicza 7 are in townhouses.py; number 15 is gone."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight = _tools(h, "ul. Kilińskiego, Augustów")
    old = "pre-1940 looks plausible"

    # --- 2
    o = _School(h)
    grey, smooth, tin, rust = "#bdb9ae", "#c9c6bd", "#b4b8ba", "#6d3630"
    o.body(0, 10.8, 0.3, 8, 4.0, plinth_m=0.6)
    o.roof("gable", "parallel", (0, 10.8, 0.3, 8), 4.0, 6.15, 0.35, color=tin, gable=grey, verge_m=0.15)
    for a, b in ((0.35, 2.15), (2.55, 4.0), (7.25, 8.25), (9.35, 10.25)):           # smooth sunk panels read as paler fields
        o.field("front", a, b, 0.75, 3.35, smooth)
    for t in (0.0, 10.5):
        o.box("front", 0.3, t, t + 0.3, 0, 0.06, 0.6, 3.5, grey)
    o.box("front", 0.3, 0, 10.8, 0, 0.08, 3.4, 3.55, grey)
    for a, b in ((0.8, 1.75), (2.9, 3.85), (8.4, 9.3)):
        pane(o, "front", 0.3, a, b, 1.8, 3.2, transom=0.7)
        o.box("front", 0.3, a - 0.1, b + 0.1, 0, 0.18, 1.55, 1.63, rust)
    leaf(o, "front", 0.3, 6.15, 0.85, 0.9, 3.05, "#4a2b24", frame="#d9d6cd")
    o.block(4.15, 7.0, -1.2, 0.3, -0.5, 0.9, "#d4d0c5", "#9a958c")                  # porch on its whitewashed base
    for t in (4.25, 6.9):
        o.block(t - 0.07, t + 0.07, -1.17, -1.03, 0.9, 3.0, rust)
        o.block(t - 0.06, t + 0.06, -1.12, 0.3, 1.75, 1.85, rust)
        o.block(t - 0.03, t + 0.03, -1.1, 0.3, 0.95, 1.75, "#5a3430")
        for k in range(4):                                                          # scroll-sawn brackets, stepped
            o.block(t - 0.04, t + 0.04, -1.03 + 0.12 * k, -0.91 + 0.12 * k, 2.6 + 0.09 * k, 3.0, rust)
            s = 1 if t < 5 else -1
            o.block(*sorted((t + s * 0.12 * k, t + s * 0.12 * (k + 1))), -1.14, -1.06, 2.6 + 0.09 * k, 3.0, rust)
    o.block(4.25, 5.1, -1.13, -1.07, 0.95, 1.8, "#5a3430")
    o.roof("gable", "perpendicular", (4.0, 7.15, -1.35, 1.2), 3.0, 3.95, 0.2, color="#7a4a40", gable="#6d3a30", pattern="timber_upright", verge_m=0.12)
    flight(o, 5.2, 6.5, -1.75, -1.2, 0.0, 0.9, 1)
    for d0, d1 in ((2.0, 3.0), (5.1, 6.1)):
        pane(o, "left", 0, d0, d1, 1.7, 3.3, transom=0.7)
        o.box("left", 0, d0 - 0.1, d1 + 0.1, 0, 0.15, 1.55, 1.63, rust)
    for side, line in (("left", 0), ("right", 10.8)):
        o.box(side, line, 0.3, 8, 0, 0.08, 3.85, 3.97, "#a39f94")
    pane(o, "right", 10.8, 3.75, 4.55, 4.25, 5.0)
    pane(o, "right", 10.8, 4.9, 5.95, 1.6, 3.3, transom=0.7)
    o.block(10.8, 12.0, 6.2, 8.0, -0.5, 2.5, "#7c3a2e", "#6d3630")                  # boarded lean-to
    o.j.blocks[-1]["pattern"] = "timber_upright"
    o.block(10.7, 12.2, 6.05, 8.15, 2.5, 2.62, "#6d3630")
    pane(o, "front", 6.2, 11.15, 11.7, 1.4, 2.0, panes=1)
    stack(o, 6.1, 3.9, 5.6, 7.0, (0.65, 1.1), "#a08a5c")
    add(o, 245884134, "Dom z gankiem, ul. Kilińskiego 2", [22.9819667, 53.8439084], [[0, 10.8, 0.3, 8]],
        dict(wall=grey, roof=tin, plinth="#aaa79d", sheet="#6d3630"),
        "10.8 x 7.7 m, eaves 4.0 m, ridge 6.2 m along the street, a porch 2.9 m wide standing 1.5 m before the wall.",
        "a low plastered house right on the pavement: rough grey plaster with smooth sunk panels, three tall windows to the street, a porch on red-brown scroll-sawn posts over a whitewashed base, seamed silver sheet, a short yellow-brown brick "
        "chimney, a boarded lean-to on the south-west side. Seen: the front and both gables. The window left of the porch was only seen at a slant, the one inside the porch and the steps are estimates, and so is the whole rear, left blank.",
        old + ". Storey-high house on the old building line, pilaster-and-panel plaster, carved porch posts.")

    # --- 4
    o = _School(h)
    white, tile = "#e4e2db", "#9a4a3d"
    o.body(0.4, 9.1, 0.4, 9.2, 8.0, plinth_m=1.1)
    o.roof("hip", "perpendicular", (0.4, 9.1, 0.4, 9.2), 8.0, 9.15, 0.3, color=tile)
    o.box("front", 0.4, 0.3, 9.2, 0, 0.14, 7.6, 7.95, "#d3d0c8")
    wood = "#6b4030"
    for a, b, low, high in ((5.75, 7.0, 5.2, 6.6), (5.75, 7.05, 2.1, 3.65), (1.4, 2.65, 5.2, 6.6)):
        pane(o, "front", 0.4, a, b, low, high, wood)
    o.block(0.3, 3.5, -1.6, 0.4, -0.5, 1.75, white, tile)
    lean(o, "front", 0.4, -1.75, 0.2, 3.6, 2.2, 1.75, tile, 0.15)
    o.box("front", 0.4, 8.98, 9.1, 0, 0.12, 0.2, 7.7, "#8f3a3a")
    for d, low in ((2.0, 5.2), (2.0, 2.1)):
        pane(o, "right", 9.1, d, d + 1.3, low, low + 1.45, wood)
    o.block(9.1, 10.6, 3.9, 8.0, 4.4, 4.6, "#cfccc3")                               # side balcony under a green cover
    for y in (4.85, 5.1, 5.35, 5.6):
        o.block(10.52, 10.58, 3.95, 7.95, y - 0.02, y + 0.02, "#4f5a54")
    for d in (4.0, 7.9):
        o.block(10.48, 10.58, d - 0.05, d + 0.05, -0.5, 7.1, "#4f5a54")
    o.block(9.1, 10.8, 3.8, 8.1, 7.1, 7.22, "#6fa08e")
    leaf(o, "right", 9.1, 5.2, 0.95, 4.6, 6.7, wood)
    leaf(o, "right", 9.1, 5.2, 0.95, 1.0, 3.1, wood)
    for k in range(6):
        o.block(9.1, 10.5, 2.6 + 0.33 * k, 2.93 + 0.33 * k, -0.5, 0.17 * (k + 1), "#9a958c")
    o.block(9.1, 10.5, 4.58, 6.0, -0.5, 1.0, "#9a958c")
    for d0 in (1.2, 5.6):
        for low in (2.1, 5.2):
            pane(o, "left", 0.4, d0, d0 + 1.3, low, low + 1.4, wood)
    for t, d in ((4.9, 4.2), (6.9, 7.6)):
        stack(o, t, d, 8.2, 9.7, (0.55, 0.9), "#9b6a58")
    add(o, 245884133, "Dom, ul. Kilińskiego 4", [22.9821700, 53.8440825], [[0.4, 9.1, 0.4, 9.2]],
        dict(wall=white, roof=tile, plinth="#5d4a44", frame=wood),
        "8.7 x 8.8 m (2 m deeper than the map), eaves 8.0 m, a low hipped roof up to 9.1 m; a low lean-to before the front.",
        "a two-storey white plastered cube on a dark plinth, low hipped roof of red tile-patterned sheet with a moulded eave, brown windows, a low white lean-to with a red roof, a side balcony under a green cover. "
        "Tall thujas hide the left two thirds of the front. Seen: the two front windows on the right, the cornice, the lean-to, the green cover. The other front window, both sides in detail and the side stairs are estimates; the rear is left blank.",
        "post-war, about the 1960s or 70s.")

    # --- 5
    o = _School(h)
    white, slate, stone = "#e9e8e4", "#3b4148", "#3f4347"
    S5 = 3.9 / 4.6
    o.body(0.8, 10.4, 0, 9.2, 3.85, plinth_m=0.75)
    o.body(3.95, 8.3, -2.6, 0, 4.45, plinth_m=0.75)
    o.roof("gable", "parallel", (0.8, 10.4, 0, 9.2), 3.85, 7.8, 0.35, color=slate, gable=white, verge_m=0.3)
    slope(o, 3.3, 8.75, -2.95, 4.6, 6.0, 7.75, white, slate)
    for a, b in ((3.95, 4.15), (8.1, 8.3)):                                         # cheeks of the dormer behind the terrace
        for k in range(8):
            o.block(a, b, 0.45 * k, 0.45 * (k + 1), 3.8, 6.55 + 0.104 * k, white, slate)
    o.block(3.95, 8.3, 0.6, 0.8, 4.4, 6.75, white)
    slope(o, 2.6, 9.4, 9.3, 4.6, 6.15, 7.7, white, slate, floor=3.8)
    pane(o, "front", 0.6, 4.6, 5.5, 4.45, 6.5, slate, 1)
    pane(o, "front", 0.6, 5.9, 7.7, 4.9, 6.4, slate)
    for t in (4.05, 8.2):
        o.block(t - 0.1, t + 0.1, -2.6, -2.4, 4.4, 6.0, slate)
    boards = "#43474c"
    o.field("front", 3.95, 8.3, 3.4, 4.45, boards, pattern="timber", lift=0.04)
    for side in ("left", "right"):
        o.field(side, -2.6, 0, 3.4, 4.45, boards, pattern="timber", lift=0.04)
    o.box("front", -2.6, 3.85, 8.4, 0, 0.1, 3.3, 3.42, white)
    for a, b in ((4.65, 5.35), (5.65, 6.4), (6.8, 7.5)):                            # flower boxes
        o.box("front", -2.6, a, b, -0.05, 0.2, 4.45, 4.65, "#33373b", "#b84468")
    pane(o, "front", -2.6, 4.75, 6.95, 1.65, 3.1, slate, 2, 0.72)
    for a, b in ((4.8, 5.8), (5.9, 6.9)):
        o.box("front", -2.6, a, b, 0, 0.11, 1.7, 2.65, "#c9d2d2")
    lean(o, "front", 0, -2.75, 1.2, 4.0, 3.95, 3.1, slate, 0.15)
    lean(o, "front", 0, -2.75, 8.25, 10.5, 3.95, 3.1, slate, 0.15)
    for t in (1.6, 3.7, 10.2):
        o.block(t - 0.08, t + 0.08, -2.6, -2.44, 0.0, 3.1, slate)
    o.block(2.6, 3.95, -2.55, 0, -0.5, 0.75, stone, "#8c8f90")
    flight(o, 1.45, 2.6, -2.55, -1.3, 0.0, 0.75, 4, stone)
    for y in (1.0, 1.25, 1.5):
        o.block(2.6, 3.8, -2.56, -2.5, y, y + 0.1, slate)
    leaf(o, "front", 0, 3.35, 0.9, 0.75, 2.85, "#d8dcdc", slate)
    pane(o, "front", 0, 2.1, 2.8, 1.4, 2.8, slate, 1)
    pane(o, "front", 0, 9.0, 9.9, 1.5, 2.8, slate, 1)
    for a, b, low, high in ((1.6, 2.2, 5.0, 5.8), (3.5, 5.2, 4.9, 6.3), (6.4, 7.0, 5.0, 5.8), (1.8, 3.1, 1.5, 2.8), (5.6, 6.9, 1.5, 2.8)):
        pane(o, "left", 0.8, a, b, low, high, slate)
    pane(o, "right", 10.4, 4.2, 4.9, 5.4, 6.2, slate, 1)
    for d in (2.4, 3.6):
        o.box("right", 10.4, d - 0.4, d + 0.4, 0, 0.32, 2.4, 3.0, "#d6d7d4")
    o.block(3.6, 4.4, 4.0, 4.6, 7.3, 8.7, "#54585c")
    add(o, 245936021, "Dom z tarasem, ul. Kilińskiego 5", [22.9828583, 53.8446727], [[0.8, 10.4, 0, 9.2], [3.95, 8.3, -2.6, 0]],
        dict(wall=white, roof=slate, plinth=stone, frame=slate, sheet=slate),
        "main part 9.6 x 9.2 m, eaves 3.9 m, ridge 7.8 m; the shop bay reaches 2.6 m towards the street beyond the mapped outline with a covered terrace on top, its roof 6.0 m high at the edge; low roofs on both sides of it, a wide rear dormer.",
        "white plaster over a black stone plinth, anthracite tile-patterned roof, a covered corner terrace with a dark boarded parapet (its shop sign is left out on purpose), a wide shop window, an entrance porch on dark posts with side steps. "
        "Seen: the front and both gables. The terrace wall behind the parapet, the window under the right porch roof and the exact places of the gable windows are estimates; the rear was only seen from above (survey, orthophoto) and has no windows here.",
        "rebuilt lately; nothing old to see.")

    # --- 6, the crèche
    o = _School(h)
    pale, lime, brown = "#cfd5da", "#c9d07c", "#4a3a36"
    o.body(12.6, 59, 0, 12.5, 7.75, plinth_m=0.45)
    o.body(52.4, 59, 0, 7, 8.4, plinth_m=0.45)
    o.body(0, 12.6, 4.4, 14.8, 4.3, plinth_m=0.45)
    for rect, y in (((12.4, 59.2, -0.25, 12.75), 7.75), ((-0.2, 12.6, 4.2, 15), 4.3), ((52.3, 59.2, -0.25, 7.1), 8.4)):
        o.block(*rect, y, y + 0.16, brown, "#5f5d59")
    o.box("front", 0, 12.6, 59, 0, 0.05, 7.5, 7.75, lime)
    lower = [13.05 + 1.68 * k for k in range(7)]
    right = [30.5 + 1.68 * k for k in range(17)]
    o.win("front", lower + right, 0.95, 1.7, [1.4])
    o.win("front", lower + [25.15 + 1.68 * k for k in range(3)] + right, 0.95, 1.75, [5.0])
    for row, low in ((lower, 1.4), (right, 1.4)):
        for k in range(0, len(row) - 1):
            if row is lower and k in (0, 1, 2, 3) or row is right and k % 4 in (0, 1):
                a, b = row[k] + 0.55, row[k + 1] - 0.55
                o.field("front", a, b, low, low + 1.7, lime)
                for y in (0.4, 0.8, 1.2):
                    o.box("front", 0, a, b, 0.02, 0.04, low + y, low + y + 0.04, "#eef0e6")
    for a, b in ((23.65, 24.6), (31.05, 31.63), (41.13, 41.71), (51.2, 51.8)):
        o.field("front", a, b, 5.0, 6.75, lime)
        for y in (0.4, 0.8, 1.2):
            o.box("front", 0, a, b, 0.02, 0.04, 5.0 + y, 5.04 + y, "#eef0e6")
    o.block(22.7, 29.2, -2.2, 0, 3.7, 4.5, lime, "#8d8f80")
    o.box("front", 0, 22.7, 29.2, 2.2, 2.24, 4.42, 4.52, brown)
    o.box("front", 0, 25.1, 26.8, 2.2, 2.26, 3.9, 4.3, "#b9362f")
    o.text("front", 0, 25.95, 4.0, 0.2, "ŻŁOBEK NR 1", "#f3efe6", out=2.28)
    for t in (22.9, 29.0):
        o.block(t - 0.1, t + 0.1, -2.1, -1.9, 0.6, 3.7, lime)
    o.block(22.4, 29.4, -2.5, 0, -0.5, 0.6, "#b4b2ac", "#a5a29b")
    for k in range(4):
        o.block(24.2, 28.2, -2.5 - 0.3 * (k + 1), -2.5 - 0.3 * k, -0.5, 0.6 - 0.13 * (k + 1), "#a5a29b")
    o.box("front", 0, 24.2, 28.9, 0, 0.08, 0.6, 3.65, lime)
    for a, b in ((24.35, 25.4), (27.6, 28.7)):
        o.box("front", 0, a, b, 0, 0.12, 0.65, 3.0, "#53403c")
        o.box("front", 0, a + 0.12, b - 0.12, 0.1, 0.14, 1.6, 2.9, "#4a555b")
    for a, b in ((25.65, 26.5), (26.55, 27.4)):
        o.box("front", 0, a, b, 0, 0.12, 0.65, 2.9, "#3a3230")
        o.box("front", 0, a + 0.1, b - 0.1, 0.1, 0.14, 0.8, 2.8, "#4a555b")
    for a, b in ((24.35, 25.4), (25.65, 27.4), (27.6, 28.7)):
        o.box("front", 0, a, b, 0.06, 0.12, 3.1, 3.6, "#4a555b")
    for t in (22.3, 44.2):
        o.box("front", 0, t - 0.05, t + 0.05, 0, 0.12, 0.2, 7.6, "#5f3c34")
    o.box("front", 0, 18.7, 19.5, 0, 0.35, 4.2, 4.8, "#dfe0dd")
    o.win("right", (2.5, 5.2, 8.0, 10.7), 1.0, 1.7, [1.4, 5.0])
    o.win("back", _spread(14.5, 57, 20), 1.1, 1.7, [1.4, 5.0])
    o.win("front", (2.5, 5.2, 8.0, 10.5), 1.1, 1.5, [1.4])
    o.vents([(16.5, 5), (20.5, 5), (31, 4), (35, 5), (43, 4), (48, 6)], 7.9, 8.6, (0.9, 0.6), "#b8c08a")
    add(o, 217424483, "Żłobek nr 1, ul. Kilińskiego 6", [22.9826720, 53.8445101], [[12.6, 59, 0, 12.5], [0, 12.6, 4.4, 14.8]],
        dict(wall=pale, roof="#6b6a67", plinth="#6f747a", sheet=brown),
        "main block 46.4 x 12.5 m, about 7.8 m high (8.4 m in the last seven metres), a one-storey wing 12.6 x 10.4 m at the left end, 4.3 m high.",
        "the municipal crèche, set back 35 m behind lawns: two storeys in pale blue-grey plaster, regular single windows with yellow-green fields between some of them, a flat roof with a brown edge, a yellow-green canopy with a red plate over the glazed entrance. "
        "Seen: the left half of the front. The right half stands behind trees (a few ground-floor windows show): its window rhythm and fields are carried on as an estimate. The ends, the rear and the low wing are estimates.",
        "post-war, a standard building of the 1960s-80s, insulated since.", base=0.3)

    # --- 8
    o = _School(h)
    red, green = "#7f3b2c", "#4d6a58"
    timber = dict(pattern="timber")
    o.body(0, 7.3, 0, 8.0, 2.75, plinth_m=0.35, **timber)
    o.body(2.9, 7.3, 8.0, 9.7, 2.55, plinth_m=0.35, **timber)
    o.body(-0.3, 2.3, -1.3, 0, 2.3, plinth_m=0.35, **timber)
    o.roof("gable", "parallel", (0, 7.3, 0, 8.2), 2.75, 6.15, 0.45, color=green, gable=red, verge_m=0.45, **timber)
    o.roof("gable", "perpendicular", (-0.3, 2.3, -1.3, 1.6), 2.3, 3.0, 0.35, color=green, gable=red, verge_m=0.3, **timber)
    lean(o, "back", 8.0, 9.7, 2.9, 7.3, 2.95, 2.5, green, 0.2)
    pane(o, "front", -1.3, 0.35, 1.75, 1.05, 2.0)
    pane(o, "front", 0, 4.3, 5.4, 1.15, 2.2, casing="#8a4a38", wide=0.1)
    pane(o, "front", 0, 2.75, 3.4, 1.15, 2.2, panes=1, casing="#8a4a38", wide=0.1)
    leaf(o, "right", 7.3, 1.6, 0.9, 0.35, 2.3, "#5a2c22", steps=2)
    pane(o, "right", 7.3, 3.4, 4.5, 3.7, 4.75, casing="#8a4a38", wide=0.1)
    pane(o, "right", 7.3, 5.2, 6.3, 1.0, 2.2, casing="#8a4a38", wide=0.1)
    pane(o, "left", 0, 3.4, 4.5, 3.7, 4.75, casing="#8a4a38", wide=0.1)
    pane(o, "left", 0, 4.8, 5.9, 1.0, 2.2, casing="#8a4a38", wide=0.1)
    for side, line in (("left", 0), ("right", 7.3)):
        o.box(side, line, 0, 8, 0, 0.07, 2.72, 2.84, "#5f2b20")
    stack(o, 3.0, 4.4, 5.8, 6.9, (0.65, 0.6), "#a3745a")
    add(o, 245936020, "Dom, ul. Kilińskiego 8", [22.9829373, 53.8447416], [[0, 7.3, 0, 8], [2.9, 7.3, 8, 9.7], [-0.3, 2.3, -1.3, 0]],
        dict(wall=red, roof=green, plinth="#7a4a3c"),
        "7.3 x 8.0 m, eaves 2.8 m, ridge 6.2 m along the street, a front bay about 2.6 m wide and 1.3 m deep with a ridge at 3 m, a rear annex under 3 m.",
        "a small red-brown boarded house under a steep green standing-seam roof, a projecting bay with a wide white window on the left, a brick chimney on the ridge, one window in the gable towards no. 8A. "
        "Seen: the front, half hidden by a spruce, and that gable. The second front window, the door, the other gable and the rear are estimates. The garage behind is another building.",
        old + " for the core, but it is clad and roofed anew, so this is only a guess.")

    # --- 8a
    o = _School(h)
    worn, black, wood = "#80705f", "#46393a", "#5d3a30"
    timber = dict(pattern="timber")
    o.body(0, 10.9, 0, 9.0, 7.0, plinth_m=0.3, color=worn, **timber)
    o.body(10.9, 16.4, -0.1, 9.0, 5.95, plinth_m=0.3, color=black, **timber)
    o.roof("hip", "parallel", (0, 10.9, 0, 9.0), 7.05, 8.05, 0.55, color="#5f6667")
    o.roof("hip", "parallel", (9.0, 16.4, -0.1, 9.0), 6.0, 6.75, 0.3, color="#57504d")
    o.field("front", 0, 5.4, 0.3, 1.6, wood, pattern="timber_upright", lift=0.04)
    for a, b, low, high in ((0.2, 1.1, 1.75, 3.25), (4.25, 5.1, 1.75, 3.25), (0.2, 1.1, 4.75, 6.2), (4.25, 5.1, 4.8, 6.15)):
        pane(o, "front", 0, a, b, low, high, panes=1 if a < 1 else 2, casing="#6d5c4e", wide=0.1)
    for a, b, low, high in ((0.25, 1.1, 1.75, 3.25), (0.25, 1.1, 4.75, 6.2), (3.2, 4.0, 4.9, 6.0)):
        pane(o, "left", 0, a, b, low, high, casing="#6d5c4e", wide=0.1)
    o.field("left", 0, 9.0, 0.3, 1.6, wood, pattern="timber_upright", lift=0.04)
    pane(o, "front", 1.8, 5.9, 7.6, 1.75, 3.3, panes=3)                             # back wall of the loggia
    leaf(o, "front", 1.8, 8.9, 0.95, 0.95, 3.1, "#4b2d27")
    pane(o, "front", 1.8, 5.9, 8.0, 4.9, 6.3, panes=3)
    leaf(o, "front", 1.8, 9.2, 0.9, 4.3, 6.4, "#4b2d27")
    o.box("front", 1.8, 9.6, 10.2, 0, 0.35, 2.7, 3.25, "#d9d9d6")
    o.block(5.4, 10.9, -0.5, 1.8, 4.0, 4.28, wood)
    o.block(5.45, 10.85, -0.45, 1.8, -0.5, 0.9, "#8d877c")
    for t in (5.6, 8.1, 10.6):
        o.block(t - 0.13, t + 0.13, -0.42, -0.16, 0.9, 4.0, "#e3e1da")
    for base in (0.9, 4.28):                                                        # wooden rails with upright boards
        for y in (base + 0.08, base + 0.95):
            o.block(5.45, 10.85, -0.46, -0.38, y, y + 0.08, wood)
        for k in range(34):
            t = 5.5 + 5.3 * k / 33
            if base > 1 or t > 7.0:
                o.block(t - 0.05, t + 0.05, -0.45, -0.41, base + 0.08, base + 0.95, wood)
    flight(o, 4.3, 5.5, -1.5, -0.45, 0.0, 0.9, 5)
    for a, b, low, high, n in ((11.7, 13.5, 4.35, 5.4, 3), (11.8, 13.4, 1.15, 2.55, 3)):
        pane(o, "front", -0.1, a, b, low, high, panes=n, casing="#2f2627", wide=0.1)
    for a, b in ((14.2, 14.8), (14.85, 15.5)):
        pane(o, "front", -0.1, a, b, 0.35, 2.35, panes=1)
    o.box("front", -0.1, 14.2, 15.5, 0.05, 0.13, 1.2, 1.28, "#f0efeb")
    pane(o, "right", 16.4, 2.9, 4.1, 4.3, 5.4, casing="#2f2627", wide=0.1)
    for a in (1.2, 4.0, 7.0, 12.0, 14.2):
        for low in ((1.75, 4.75) if a < 10 else (1.2, 4.2)):
            pane(o, "back", 9.0, a, a + 1.2, low, low + 1.3)
    for t, d in ((3.5, 4.3), (6.8, 4.6)):
        stack(o, t, d, 7.5, 8.7, (0.6, 0.8), "#8d5948")
    add(o, 245936022, "Dom wielorodzinny z loggią, ul. Kilińskiego 8A", [22.9827603, 53.8445872], [[0, 16.4, -0.1, 9]],
        dict(wall=worn, roof="#5f6667", plinth="#57504a", sheet="#4c4340"),
        "left part 10.9 x 9.0 m, eaves 7.0 m under a low hipped roof with its top at 8.1 m; right part 5.5 m wide and a metre lower.",
        "a two-storey house clad in boards: weathered grey-brown horizontal boards over an upright dark base on the left, a loggia with a wooden rail on three white posts in the middle, nearly black boards and a glazed shop door on the right. "
        "Seen: the front, the corner at the left and a part of the right side. Windows and doors inside the loggia are partly, those of the rear wholly an estimate. Shop signs and banners are left out on purpose.",
        "uncertain; a timber-clad block of flats of the 1920s to 1950s would look like this.", niches=[[5.4, 10.9, -1, 1.8]])

    # --- 10a, the kindergarten
    o = _School(h)
    white, slate, blue, violet, mint = "#eceae5", "#7c8087", "#7e9fd8", "#a884c4", "#8fc0a4"
    o.body(6.8, 25.2, 0, 6.9, 8.3, plinth_m=2.0)
    o.body(6, 40.9, 6.9, 12.3, 8.6, plinth_m=2.0)
    o.body(19.7, 40.9, 12.3, 18.9, 8.5, plinth_m=2.0)
    o.body(0, 6, 6.4, 12.3, 1.0, plinth_m=1.0)
    for rect, y in (((6.65, 25.35, -0.15, 7), 8.3), ((5.9, 41.05, 6.8, 12.4), 8.6), ((19.6, 41.05, 12.3, 19.05), 8.5)):
        o.block(*rect, y, y + 0.22, "#3d4248", "#6f7377")
    o.field("front", 12.0, 18.1, 2.0, 2.65, slate)
    for t in (12.95, 14.6, 16.4, 18.0):
        o.win("front", (t,), 0.85, 1.4, [2.8, 6.0])
    o.field("front", 18.5, 19.85, 2.0, 5.0, blue)
    o.field("front", 18.5, 19.85, 5.6, 8.25, blue)
    o.win("front", (20.8,), 1.9, 1.25, [6.1])
    o.box("front", 0, 22.5, 23.5, 0, 0.08, 5.7, 7.6, "#54625a")
    o.field("front", 23.6, 25.2, 5.6, 7.7, violet)
    o.box("front", 0, 19.9, 25.2, 0, 0.04, 4.55, 5.0, "#55585e")
    for a, b in ((19.95, 20.9), (20.95, 21.9)):                                     # the glazed entrance on the terrace
        o.box("front", 0, a, b, 0, 0.1, 2.05, 4.45, "#3d4248")
        o.box("front", 0, a + 0.1, b - 0.1, 0.08, 0.13, 2.15, 4.35, "#4a555b")
    o.field("front", 22.0, 23.9, 2.0, 4.9, "#8a5a36", pattern="timber_upright", lift=0.06)
    o.block(12.9, 25.5, -1.9, 0, 4.85, 5.5, "#a9acae", "#4a4e53")
    o.block(12.8, 25.6, -2.0, 0, 5.5, 5.62, "#3d4248", "#4a4e53")
    o.box("front", 0, 12.95, 13.05, 0.1, 1.8, 4.7, 4.8, "#3d4248")
    o.box("front", 0, 13.6, 13.72, 0, 0.12, 0.3, 4.8, "#3d4248")
    o.block(17.4, 25.4, -2.0, 0, -0.5, 1.95, "#8b8f95", "#7f95b8")
    o.box("front", -2.0, 21.6, 23.2, 0, 0.04, -0.2, 1.6, "#2b2d30")
    flight(o, 12.2, 17.4, -2.0, -0.5, 0.0, 1.95, 13, "#8b8f95", "#5f7fb5")
    for k in range(27):
        t = 12.4 + 5.0 * k / 26
        y = max(0.0, (t - 12.2) / 5.2 * 1.95)
        o.block(t - 0.02, t + 0.02, -1.98, -1.94, y, y + 1.0, "#5c6066")
        o.block(t - 0.1, t + 0.1, -1.99, -1.93, y + 0.97, y + 1.03, "#5c6066")
    for y in (2.4, 2.95):
        o.block(17.4, 23.5, -2.0, -1.95, y, y + 0.06, "#5c6066")
    for k in range(42):
        t = 17.45 + 6.0 * k / 41
        o.block(t - 0.015, t + 0.015, -1.99, -1.96, 1.95, 3.0, "#5c6066")
    o.block(23.5, 25.4, -2.0, -1.94, 1.95, 3.1, "#b9bfc1")
    # The mural is only hinted at with sky, clouds, a meadow and spots of colour: our own plain shapes, not a copy.
    for low, high, tint in ((2.3, 2.75, "#6f9a4a"), (2.75, 3.5, "#e8a35c"), (3.5, 4.3, "#b78fb4"), (4.3, 8.2, "#9cc3e0")):
        o.field("front", 7.15, 11.8, low, high, tint)
    for t, r, y, tint in ((8.4, 0.75, 5.5, "#e9eef0"), (9.6, 0.85, 5.5, "#e9eef0"), (10.8, 0.7, 5.5, "#e9eef0"), (7.95, 0.42, 3.6, "#c23b35"), (9.1, 0.3, 3.1, "#c9603a"), (9.9, 0.34, 3.0, "#6f9a4a"), (10.9, 0.34, 3.1, "#5f8fd0"), (10.1, 0.35, 4.1, "#c23b35")):
        o.shape("front", 0, [(t + r * cos(2 * pi * k / 14), y + r * 0.85 * sin(2 * pi * k / 14)) for k in range(14)], tint, out=0.05)
    for word, y, tints in (("PRZEDSZKOLE", 5.75, ("#c8473f", "#d98a35", "#5a9a55", "#4a78b8", "#8c5aa5")), ("NR 4", 5.1, ("#4a78b8", "#c8473f", "#5a9a55", "#d98a35"))):
        for k, c in enumerate(word):
            if c != " ":
                o.text("front", 0, 9.5 + (k - (len(word) - 1) / 2) * 0.33, y, 0.42, c, tints[k % len(tints)], out=0.07, bold=3)
    for a, b, tint in ((26.05, 26.9, mint), (27.5, 28.55, violet), (33.2, 34.1, violet), (36.5, 37.4, mint)):
        o.field("front", a, b, 6.1, 7.7, tint)
    for a, b, tint in ((27.0, 27.55, blue), (27.55, 29.2, mint), (34.6, 35.6, blue)):
        o.field("front", a, b, 2.85, 4.5, tint)
    for t, w, sill, tall in ((25.65, 0.8, 6.1, 1.5), (27.2, 0.45, 6.1, 1.5), (29.6, 0.95, 6.1, 1.5), (31.6, 0.95, 6.1, 1.5), (35.2, 1.6, 6.1, 1.5), (38.2, 0.95, 6.1, 1.5), (39.9, 0.95, 6.1, 1.5),
                             (26.1, 1.6, 2.9, 1.55), (29.75, 0.85, 2.9, 1.55), (31.8, 0.85, 2.9, 1.55), (33.85, 0.95, 2.9, 1.55), (37.6, 0.85, 2.9, 1.55), (39.6, 0.85, 2.9, 1.55),
                             (27.4, 1.1, 0.6, 0.65), (29.8, 1.1, 0.6, 0.65), (33.5, 1.1, 0.6, 0.65), (38.0, 0.9, 0.6, 0.65)):
        o.win("front", (t,), w, tall, [sill])
    o.win("left", (8.2, 10.6), 1.0, 1.4, [2.8, 6.0])
    for k in range(5):
        o.block(0 - 0.35 * (k + 1), -0.35 * k, 7, 9.5, -0.5, 1.0 - 0.2 * (k + 1), "#5f7fb5")
    for a, b, c, d in ((0, 6, 6.42, 6.47), (0, 6, 12.2, 12.25), (0, 0.05, 9.6, 12.2)):
        for y in (1.5, 2.0):
            o.block(a, b, c, d, y, y + 0.05, "#5c6066")
    o.win("right", (8.5, 11, 14, 17), 1.1, 1.5, [2.9, 6.1])
    o.win("back", _spread(21.5, 39, 8), 1.4, 1.5, [2.9, 6.1])
    o.win("back", _spread(8, 18, 5), 1.1, 1.5, [2.9, 6.1])
    o.vents([(15, 5), (15, 10), (29, 11), (36, 10)], 8.5, 9.1)
    add(o, 245946323, "Przedszkole nr 4, ul. Kilińskiego 10A", [22.9834584, 53.8451652], [[6.8, 25.2, 0, 6.9], [0, 40.9, 6.4, 12.3], [19.7, 40.9, 12.3, 18.9]],
        dict(wall=white, roof="#6f7377", plinth=slate, sheet="#3d4248"),
        "a street block 18.4 x 6.9 m, a wing 34 x 5.4 m behind it and a third block 21 x 6.6 m at the rear right, all 8.3 to 8.6 m high with flat roofs; a raised terrace at the left end.",
        "the municipal kindergarten: white plaster over a grey base, blue, violet and green fields between narrow windows, a long grey canopy, a wide raised entrance terrace with steps rising from the left, a boarded panel beside the glazed doors, a mural with the name at the left end. "
        "Seen: the street block and the near part of the right wing. Spruces hide the rest of that wing (window rhythm carried on as an estimate); the sides, the rear and the solar panels are estimated or left out. The mural is only hinted at.",
        "post-war, about the 1960s or 70s, insulated since.", base=1.0)

    # --- 11
    o = _School(h)
    mint, sheet, brown, blue = "#b5c9c2", "#8f3438", "#5a362c", "#5f86bd"
    K = 3.75 / 4.4
    o.body(0.7, 15.5, 0, 8.5, 4.15, plinth_m=0.95)
    o.body(15.5, 18.2, 0.4, 5.1, 2.9, plinth_m=0.5)
    o.body(0.8, 7.4, 8.5, 11.2, 3.2, plinth_m=0.5)
    o.body(11.4, 15.4, 8.5, 10.6, 2.4, plinth_m=0.5)
    o.roof("gable", "parallel", (0.7, 15.5, 0, 8.6), 4.15, 7.85, 0.5, color=sheet, gable=mint, verge_m=0.35)
    lean(o, "right", 15.5, 18.2, 0.4, 5.1, 3.85, 2.9, sheet, 0.25)
    lean(o, "back", 8.5, 11.2, 0.8, 7.4, 3.75, 3.2, sheet, 0.2)
    lean(o, "back", 8.5, 10.6, 11.4, 15.4, 3.5, 2.4, sheet, 0.2)
    slope(o, 4.7, 11.4, 8.4, 4.4, 5.85, 7.6, mint, sheet, floor=4.1)
    for t in (5.6, 7.4, 9.2):
        pane(o, "back", 8.4, t, t + 1.0, 4.6, 5.5)
    o.box("front", 0, 0.7, 15.5, 0, 0.1, 0.92, 1.0, "#8f918c")
    o.box("front", 0, 0.5, 15.7, 0.35, 0.5, 3.75, 3.9, "#5a3030")
    o.box("front", 0, 0.5, 15.7, -0.65, -0.55, 4.75, 4.9, "#7a2c30")                # snow board above the eaves
    for a, b in ((2.0, 3.35), (5.4, 6.7), (9.85, 11.0), (12.85, 13.95)):
        pane(o, "front", 0, a, b, 1.75, 3.5, transom=0.68, casing="#dcdcd6", wide=0.15)
        o.box("front", 0, a - 0.15, b + 0.15, 0, 0.15, 1.5, 1.58, "#7a6a62")
    leaf(o, "front", 0, 7.75, 1.0, 1.0, 3.1, "#4a2f29", frame=brown)
    o.block(6.75, 9.35, -1.45, 0, -0.5, 0.75, "#c9c6be", "#8d8a83")
    o.j.blocks[-1]["pattern"] = "brick"
    o.block(6.75, 9.35, -1.48, -1.42, 0.75, 2.05, blue)
    o.block(9.3, 9.36, -1.45, 0, 0.75, 2.05, blue)
    for t in (6.85, 8.4, 9.25):
        o.block(t - 0.07, t + 0.07, -1.45, -1.31, 0.75, 3.15, brown)
    for t in (6.85, 9.25):
        o.block(t - 0.06, t + 0.06, -0.14, 0, 0.75, 3.15, brown)
        o.block(t - 0.05, t + 0.05, -1.4, 0, 3.05, 3.15, brown)
    o.roof("gable", "perpendicular", (6.6, 9.5, -1.6, 1.0), 3.15, 4.05, 0.2, color=sheet, gable="#4a332c", pattern="timber_upright", verge_m=0.12)
    o.box("front", -1.6, 7.8, 8.3, 0, 0.06, 3.25, 3.85, "#33479a")
    o.text("front", 0, 8.05, 3.42, 0.28, "11", "#f0f0ee", out=1.69, bold=2)
    flight(o, 5.3, 6.75, -1.4, -0.5, 0.0, 0.75, 4, "#6d4a40")
    o.box("front", 0.4, 16.0, 17.1, 0, 0.06, 0.55, 1.55, "#7d3a30")
    o.box("front", 0.4, 15.5, 18.2, 0, 0.06, 1.55, 1.63, "#8f918c")
    pane(o, "front", 0.4, 17.25, 17.75, 0.7, 1.5, panes=1)
    pane(o, "left", 0.7, 3.6, 4.9, 4.9, 6.1)
    pane(o, "left", 0.7, 3.4, 4.7, 1.75, 3.4, transom=0.68, casing="#dcdcd6", wide=0.15)
    o.box("left", 0.7, 0, 8.5, 0, 0.1, 4.1, 4.22, "#8f918c")
    pane(o, "right", 15.5, 3.7, 4.9, 4.9, 6.1)
    for t in (2.3, 6.0):
        pane(o, "back", 11.2, t, t + 1.0, 1.1, 2.3)
    for t in (4.2, 8.0, 12.2):
        skylight(o, "front", 0, t, 2.6, 3.5, 4.15, K, "#55616a")
    stack(o, 7.2, 4.7, 7.2, 8.8, (0.9, 0.6), "#8a4a3c")
    stack(o, 11.0, 4.9, 7.2, 8.8, (0.7, 0.6), "#8a4a3c")
    add(o, 245272605, "Dom z gankiem, ul. Kilińskiego 11", [22.9831679, 53.8449327], [[0.7, 15.5, 0, 8.5], [15.5, 18.2, 0.4, 5.1], [0.8, 7.4, 8.5, 11.2], [11.4, 15.4, 8.5, 10.6]],
        dict(wall=mint, roof=sheet, plinth="#a3a5a1"),
        "main part 14.8 x 8.5 m, eaves 4.2 m, ridge 7.9 m along the street, a lean-to 2.7 m wide at the right end that reaches 1 m beyond the mapped outline, rear additions 2.4 to 3.8 m high and a wide rear dormer.",
        "a long low house in pale mint plaster on a ledged grey plinth, four tall windows with transoms in white surrounds, a gabled timber porch on brown posts with a blue board parapet, red corrugated sheet, two brick chimneys on the ridge, three roof windows. "
        "Seen: the front and the left gable. The rear windows and the window of the right gable are estimates.",
        old + ". Long storey-high house with tall transomed windows, steep gable roof and a timber porch; the same type as the old houses of ul. Tartaczna.")

    # --- 13
    o = _School(h)
    cement, edge = "#a9a498", "#dedbd2"
    o.body(0, 7.2, 0, 8.8, 7.5, plinth_m=0.0)
    o.body(2.2, 7.2, 8.8, 11.1, 2.9, plinth_m=0.0)
    o.roof("gable", "parallel", (0, 7.2, 0, 8.8), 7.5, 8.75, 0.3, color="#a89a90", gable=cement, verge_m=0.12)
    for a, b in ((2.2, 3.6), (4.95, 6.35)):
        for low, high in ((2.55, 4.1), (5.55, 7.0)):
            o.box("front", 0, a - 0.28, b + 0.28, 0, 0.06, low - 0.28, high + 0.22, edge)
            o.j.blocks[-1]["pattern"] = "brick"
            pane(o, "front", 0, a, b, low, high, out=0.08)
        pane(o, "front", 0, a + 0.2, b - 0.2, 0.55, 1.2)
        o.box("front", 0, a + 0.05, b - 0.05, 0, 0.05, 0.42, 0.5, edge)
    o.box("front", 0, 0, 7.2, 0, 0.05, 1.95, 2.02, "#8f8b80")
    o.box("front", 0, 6.65, 7.05, 0, 0.25, 0.9, 1.6, "#c9cac7")
    for k in range(9):                                                              # ivy on the right-hand corner
        o.block(7.15, 7.3 + 0.05 * (k % 3), 0.1 + 0.05 * (k % 2), 1.2 - 0.09 * k, 0.55 * k, 0.55 * (k + 1), "#4f6a3c", "#4f6a3c")
    for d in (2.2, 5.6):
        for low in (2.55, 5.5):
            pane(o, "left", 0, d, d + 1.2, low, low + 1.35)
    for t in (1.2, 4.3):
        pane(o, "back", 8.8, t, t + 1.3, 5.3, 6.7)
    leaf(o, "back", 11.1, 4.6, 0.95, 0.2, 2.2, "#5a4034")
    stack(o, 2.3, 4.0, 8.2, 9.5, (0.6, 0.6), "#9b6a58")
    add(o, 245274373, "Dom, ul. Kilińskiego 13", [22.9833345, 53.8450661], [[0, 7.2, 0, 8.8], [2.2, 7.2, 8.8, 11.1]],
        dict(wall=cement, roof="#a89a90", plinth=cement),
        "7.2 x 8.8 m, eaves 7.5 m, a low ridge at 8.8 m along the street, a rear addition 3 m high.",
        "a narrow two-storey house over a basement in bare grey cement plaster, two axes of white windows in wide pale surrounds of brick pattern, basement windows below, a thin low gable roof of rusty sheet, a blank right gable with ivy at the corner. "
        "Seen: the front and the right gable. The left side, the rear and the entrance are estimates.",
        "post-war, about the 1950s or 60s; a town house of the 1930s cannot be ruled out.")

    # --- 15 is gone
    o = _School(h)
    gravel = "#b3ada0"
    o.body(0, 6.9, 0, 9.5, 0.06, plinth_m=0.02)
    add(o, 245946319, "Pusta działka, ul. Kilińskiego 15 (dom rozebrany)", [22.9834152, 53.8451306], [[0, 6.9, 0, 9.5]],
        dict(wall=gravel, roof=gravel, plinth=gravel),
        "the surface model shows bare ground on the whole outline.",
        "nothing stands here any more: a fenced gravel lot in September 2024 and level ground in the survey, though the map still has the house. Drawn as a flat patch; the outline should be removed from the map.",
        "not applicable.", base=0.05)

    # --- 16
    o = _School(h)
    lime, asbestos, oxide = "#dcd8cb", "#8d8b86", "#7a3f30"
    o.body(4.3, 14.5, 1.6, 7.8, 3.75, plinth_m=0.4)
    o.body(0.2, 3.9, 8.3, 15.2, 3.0, plinth_m=0.2)
    o.body(3.9, 8.0, 7.8, 15.2, 3.75, plinth_m=0.2)
    o.body(7.1, 9.9, 0, 1.6, 2.75, plinth_m=0.2, color=oxide, pattern="timber_upright")
    o.roof("half_hip", "parallel", (4.3, 14.5, 1.5, 7.9), 3.85, 7.0, 0.45, color=asbestos, gable=oxide, pattern="timber_upright", hip_from=0.62, verge_m=0.35)
    o.roof("gable", "perpendicular", (6.95, 10.05, -0.1, 3.6), 2.75, 3.9, 0.25, color=asbestos, gable=oxide, pattern="timber_upright", verge_m=0.2)
    slope(o, 3.8, 8.1, 7.8, 15.3, 4.15, 4.0, lime, "#8a8580")
    lean(o, "left", 3.9, 0.1, 8.2, 15.3, 3.6, 3.0, "#8a8580", 0.15)
    for a, b in ((5.1, 6.6), (11.1, 12.7)):
        pane(o, "front", 1.6, a, b, 1.25, 2.75, panes=3, casing=oxide, wide=0.12)
    o.field("front", 7.1, 9.9, 0.2, 1.15, "#8a4a38", pattern="timber_upright")
    for k in range(3):
        o.j.window("front", 0, 7.62 + 0.88 * k, 0.78, 1.25, 2.6, "#eceae4", "#4a555b", 3, 0.5, 0.06)
    for side, line in (("left", 7.1),):
        o.j.window(side, line, 0.8, 1.2, 1.25, 2.6, "#eceae4", "#4a555b", 3, 0.5, 0.06)
    leaf(o, "right", 9.9, 0.8, 0.85, 0.35, 2.35, "#9b3a30", steps=1)
    pane(o, "right", 14.5, 3.6, 5.0, 1.25, 2.75, panes=3, casing=oxide, wide=0.12)
    pane(o, "right", 14.5, 4.3, 5.1, 4.5, 5.4, casing="#5f3026", wide=0.1)
    pane(o, "left", 4.3, 4.3, 5.1, 4.5, 5.4, casing="#5f3026", wide=0.1)
    pane(o, "left", 4.3, 3.4, 4.6, 1.25, 2.75, casing=oxide, wide=0.12)
    for t in (9.6, 12.2):
        pane(o, "back", 7.8, t, t + 1.1, 1.25, 2.65, casing=oxide, wide=0.12)
    for d in (9.5, 12.0):
        pane(o, "right", 8.0, d, d + 1.2, 1.1, 2.4)
    for side, at in (("front", 4.35), ("front", 14.45)):
        o.box(side, 1.6, at - 0.05, at + 0.05, 0, 0.12, 0.2, 3.6, "#8f3a32")
    stack(o, 8.4, 4.9, 6.4, 7.9, (0.6, 0.8), "#93523f")
    add(o, 245946331, "Dom z werandą, ul. Kilińskiego 16", [22.9844079, 53.8459095], [[4.3, 14.5, 1.6, 7.8], [7.1, 9.9, 0, 1.6], [0.2, 8.0, 7.8, 15.2]],
        dict(wall=lime, roof=asbestos, plinth="#a5a197"),
        "house 10.2 x 6.2 m, eaves 3.9 m, clipped gables, ridge 7.0 m along the street; a porch 2.8 m wide and 1.6 m deep; a rear wing 7.8 x 7.4 m, 3 to 4.2 m high.",
        "an old white plastered cottage under a grey roof of asbestos-cement tiles, red-brown boarded gables, a glazed veranda with small panes over upright boards and a red side door, windows in red-brown casings, a brick chimney. "
        "Seen: the front and the right gable. The left side, the rear wall and all openings of the rear wing are estimates.",
        old + ". Cottage plan with a central glazed porch, clipped boarded gables, small panes.")

    # --- 17
    o = _School(h)
    raw, pale, roofing, dark = "#a19f9b", "#b1afaa", "#6d5a55", "#55585c"
    o.body(0, 10, 0, 14.4, 4.6, plinth_m=0.0)
    o.body(0, 10, 0.4, 14.4, 11.8, plinth_m=0.0)
    o.block(0, 4.6, 0.4, 12, 11.7, 12.5, raw)
    o.block(4.5, 10, 5.5, 12, 11.7, 12.2, raw)
    o.block(0, 10, 9.9, 14.35, 11.7, 12.3, raw)
    o.block(4.5, 11.3, -1.2, 5.6, 4.4, 12.45, raw)
    for rect, eave, top in (((4.4, 11.4, -1.25, 5.7), 12.45, 13.9), ((0.0, 4.7, -0.6, 12.1), 12.6, 13.9)):
        o.roof("gable", "perpendicular", rect, eave, top, 0.45, color=roofing, gable=raw, verge_m=0.35)
    o.roof("gable", "perpendicular", (4.6, 10.4, 5.0, 12.1), 12.3, 13.9, 0.4, color=roofing, gable=raw, verge_m=0.35)
    o.roof("gable", "parallel", (0, 11.2, 9.8, 14.4), 12.3, 13.95, 0.4, color=roofing, gable=raw, verge_m=0.35)
    o.block(4.5, 11.3, -1.2, 0, 4.3, 4.65, pale, pale)
    for k in range(7):
        for j in range(5):
            o.box("front", 0, 0.05 + 1.12 * k + 0.02, min(8.15, 1.15 + 1.12 * k), 0, 0.03, 0.19 * j, 0.19 * j + 0.17, "#b9b6ae" if (k + j) % 3 else "#a8a59d")
    o.box("front", 0, 0, 8.2, 0, 0.06, 0.94, 1.0, "#6c6b69")
    for a, b in ((1.2, 3.75), (4.75, 7.1)):
        o.box("front", 0, a - 0.1, b + 0.1, 0, 0.05, 1.95, 3.85, "#6f95b5")
        o.box("front", 0, a, b, 0, 0.09, 2.05, 3.75, "#3d474d")
    pane(o, "front", 0, 1.4, 3.5, 0.1, 0.85)
    o.box("front", 0, 0.35, 0.85, 0, 0.18, 1.45, 2.15, "#d7d7d3")
    for t in (3.9, 7.9):
        for k in range(4):
            o.block(t - 0.15, t + 0.15, -0.25 * (k + 1), -0.25 * k, 3.6 + 0.17 * k, 4.4, pale)
    o.block(10.75, 11.0, -0.95, -0.7, -0.5, 4.4, raw)                               # post under the corner
    for low in (5.75, 8.75):
        for a, b in ((5.85, 7.55), (8.2, 9.9)):
            pane(o, "front", -1.2, a, b, low, low + 1.75, out=0.05)
        pane(o, "front", 0.4, 1.6, 2.9, low - 0.9, low + 1.45)
        leaf(o, "front", 0.4, 3.7, 0.75, low - 0.95, low + 1.45, "#4a555b")
        o.block(-0.1, 4.5, -1.35, 0.4, low - 1.3, low - 1.0, pale, pale)
        o.block(-0.15, 4.5, -1.45, -1.3, low - 1.05, low - 0.85, pale, pale)
        o.block(9.6, 12.6, -1.6, 0.4, low - 1.3, low - 1.0, pale, pale)
        o.block(11.3, 12.6, 0.4, 4.5, low - 1.3, low - 1.0, pale, pale)
        o.block(9.6, 12.65, -1.65, -1.5, low - 1.0, low - 0.85, dark, dark)
        leaf(o, "right", 11.3, 1.5, 0.9, low - 0.95, low + 1.3, "#4a555b")
        pane(o, "right", 11.3, 2.8, 4.2, low - 0.1, low + 1.45)
        for d in (7.4, 11.6):
            pane(o, "right", 10, d, d + 1.5, low, low + 1.5)
    pane(o, "front", -1.2, 7.1, 8.7, 11.2, 12.6)
    pane(o, "front", 0.4, 1.8, 3.1, 11.2, 12.5)
    leaf(o, "right", 10, 1.2, 1.0, 1.3, 3.9, "#33383c", frame="#2b2f33")
    o.block(10, 11.9, 0.4, 2.2, 1.05, 1.3, pale, pale)
    o.block(10, 11.2, 0.5, 2.1, -0.5, 1.05, "#8a8782")
    for d in (3.6, 7.4, 11.4):
        pane(o, "right", 10, d, d + 1.9, 2.0, 3.6)
    for t in (1.6, 4.4, 7.4):
        for low in (2.0, 5.75, 8.75):
            pane(o, "back", 14.4, t, t + 1.4, low, low + 1.5)
    stack(o, 3.6, 8.5, 12.8, 14.9, (0.7, 0.7), "#a79a86")
    stack(o, 5.2, 11.4, 13.0, 14.9, (0.7, 0.7), "#a79a86")
    add(o, 245946327, "Niedokończony dom, ul. Kilińskiego 17", [22.9836217, 53.8452960], [[0, 10, 0, 14.4]],
        dict(wall=raw, roof=roofing, plinth="#8d8a84"),
        "10.0 x 14.4 m, wall tops at about 12.4 m and several crossing ridges at about 13.9 m; the upper floors run 1.2 m out over the pavement side.",
        "a four-storey corner house left in bare grey cement since it was built: shop windows on the ground floor over rough blocks, the upper floors jutting out on the right with concrete balcony slabs, paired two-leaf windows, a brown roof of crossing gables. "
        "Seen: the front and the right side at a slant. In reality the ground floor has a cut-off corner with the door under the overhang, carried by a post; here the corner is square and the door is on the side. The third-floor openings, the right side, the rear and the exact roof are estimates. "
        "The finished grey house with the arched dormer on its left is another building.",
        "a house of the 1990s or later, unfinished in 2024.")

    # --- 18
    o = _School(h)
    moss, lilac, graph = "#5f7f5c", "#b9b4bd", "#6b7073"
    timber = dict(pattern="timber")
    o.body(0, 12.9, 0, 7.9, 3.8, plinth_m=0.45, **timber)
    o.body(5.6, 9.6, 7.9, 9.3, 2.8, plinth_m=0.3, **timber)
    o.roof("half_hip", "parallel", (0, 12.9, 0, 7.9), 3.9, 7.1, 0.45, color=graph, gable=moss, hip_from=0.62, verge_m=0.35, **timber)
    lean(o, "back", 7.9, 9.4, 5.5, 9.7, 3.4, 2.8, graph, 0.15)
    for a, b, low, high in ((1.1, 2.0, 1.15, 2.6), (2.9, 3.85, 1.15, 2.6), (5.35, 6.4, 1.95, 2.6), (8.25, 9.0, 1.15, 2.6), (10.35, 11.15, 1.15, 2.6)):
        pane(o, "front", 0, a, b, low, high, transom=0.68 if low < 1.5 else 0, casing=lilac, wide=0.13)
    for side, line, wide in (("front", 0, 12.9), ("back", 7.9, 12.9), ("left", 0, 7.9), ("right", 12.9, 7.9)):
        for a in (0.0, wide - 0.18):
            o.box(side, line, a, a + 0.18, 0, 0.07, 0.45, 3.65, lilac)
    for d in (1.6, 4.8):
        pane(o, "left", 0, d, d + 1.1, 1.15, 2.6, casing=lilac, wide=0.13)
    pane(o, "left", 0, 3.3, 4.5, 4.4, 5.6, casing=lilac, wide=0.13)
    o.box("left", 0, 5.2, 5.5, 0, 0.07, 4.6, 4.9, "#4a555b")
    leaf(o, "right", 12.9, 3.5, 0.9, 3.95, 5.9, "#55626a", frame=lilac)
    pane(o, "right", 12.9, 4.1, 4.9, 4.4, 5.8, panes=1, casing=lilac, wide=0.1)
    o.block(12.9, 14.1, 2.0, 6.0, 3.6, 3.8, "#557052")
    for d in (2.05, 5.95):
        o.block(13.95, 14.07, d - 0.06, d + 0.06, -0.5, 4.8, "#557052")
    for y in (4.0, 4.7):
        o.block(14.0, 14.08, 2.0, 6.0, y, y + 0.08, "#557052")
        for d in (2.0, 5.92):
            o.block(12.9, 14.05, d, d + 0.08, y, y + 0.08, "#557052")
    for k in range(20):
        o.block(14.01, 14.06, 2.1 + 0.2 * k, 2.2 + 0.2 * k, 3.85, 4.75, "#557052")
    for d in (2.4, 4.6):
        pane(o, "right", 12.9, d, d + 1.1, 1.15, 2.6, casing=lilac, wide=0.13)
    for t in (1.2, 3.5, 10.6):
        pane(o, "back", 7.9, t, t + 1.0, 1.15, 2.6, casing=lilac, wide=0.13)
    leaf(o, "back", 9.3, 7.6, 0.95, 0.35, 2.4, "#4a3a34", steps=2)
    for out in (0.5, 1.6):                                                          # two rows of snow guards
        y = 3.9 + out * 0.81
        o.box("front", 0, 0.5, 12.4, -out - 0.04, -out + 0.04, y + 0.04, y + 0.16, "#55595c")
    for t in (4.6, 8.2):
        o.block(t - 0.14, t + 0.14, 4.5, 4.78, 6.3, 7.7, "#5a5f62")
    add(o, 245946322, "Dom drewniany, ul. Kilińskiego 18", [22.9845582, 53.8460255], [[0, 12.9, 0, 7.9], [5.6, 9.6, 7.9, 9.3]],
        dict(wall=moss, roof=graph, plinth="#8f8b84", sheet=lilac),
        "12.9 x 7.9 m, eaves 3.9 m, clipped gables, ridge 7.1 m along the street, a low addition in the middle of the rear.",
        "a long timber house in green horizontal boards with lilac-grey corner boards and casings, four tall windows and a small high one to the street, a dark grey corrugated roof with clipped ends and snow guards, a wooden balcony on the gable towards no. 16. "
        "Seen: the front and both gables. The rear and its addition are estimates.",
        old + ", thoroughly renovated. Long storey-high log-house proportions, clipped gables, tall windows in broad casings.")

    # --- 19a
    o = _School(h)
    bark, tile = "#55382b", "#8c3b35"
    o.body(0, 12.3, 0, 7.1, 3.75, plinth_m=0.6, **timber)
    o.body(6.0, 9.6, 7.1, 10.5, 3.1, plinth_m=0.4, **timber)
    o.roof("gable", "parallel", (0, 12.3, 0, 7.1), 3.95, 6.85, 0.4, color=tile, gable=bark, verge_m=0.15, **timber)
    o.roof("hip", "perpendicular", (5.7, 9.9, 3.6, 10.6), 3.2, 5.1, 0.3, color="#a5403a")
    for side, a, b in (("front", 0, 4.8), ("front", 6.15, 12.3), ("left", 0, 7.1)):
        o.field(side, a, b, 0.6, 1.0, bark, pattern="timber_upright")
        o.box(side, 0, a, b, 0, 0.06, 1.0, 1.1, "#3f281f")
    o.box("left", 0, 0, 7.1, 0, 0.07, 3.75, 3.87, "#3f281f")
    leaf(o, "front", 0, 5.5, 1.05, 0.45, 2.75, "#6a4030", frame="#3f281f", steps=3)
    pane(o, "front", 0, 10.4, 11.9, 1.3, 2.6, panes=3, casing="#3f281f", wide=0.1)
    pane(o, "front", 0, 1.6, 2.9, 1.3, 2.6, casing="#3f281f", wide=0.1)
    pane(o, "left", 0, 3.1, 3.9, 4.6, 5.5, casing="#3f281f", wide=0.1)
    pane(o, "left", 0, 2.6, 4.4, 1.3, 2.6, panes=3, casing="#3f281f", wide=0.1)
    pane(o, "back", 10.5, 7.2, 8.4, 1.2, 2.4)
    pane(o, "back", 7.1, 2.0, 3.2, 1.3, 2.6, casing="#3f281f", wide=0.1)
    pane(o, "back", 7.1, 10.4, 11.5, 1.3, 2.6, casing="#3f281f", wide=0.1)
    skylight(o, "front", 0, 10.6, 1.5, 2.5, 3.95, 0.82)
    stack(o, 5.9, 3.6, 6.4, 7.7, (0.7, 0.6), "#8c3b35")
    add(o, 245946321, "Dom drewniany, ul. Kilińskiego 19A", [22.9839768, 53.8455767], [[0, 12.3, 0, 7.1], [6, 9.6, 7.1, 10.5]],
        dict(wall=bark, roof=tile, plinth="#8a8378", sheet="#3f281f"),
        "12.3 x 7.1 m, eaves 4.0 m, ridge 6.9 m along the street, one roof with no. 19; a rear wing 3.6 m wide with its own hipped roof up to 5.1 m.",
        "the corner half of a long timber house: dark brown boards, upright below a belt and horizontal above, a stone-faced plinth, dark red tile-patterned sheet, a chimney clad in red, steps to a street door, a wide window near the party wall. "
        "Seen: the front and the corner gable. The front window left of the door, the rear and the wing's windows are estimates.",
        old + ", with no. 19 perhaps one house once. Log-house proportions, belt with upright boards, entrance straight from the street.")

    # --- 19
    o = _School(h)
    siding, brown = "#b9c3ca", "#6d5048"
    S19 = 2.8 / 3.8
    o.body(0, 11.1, 0, 7.6, 3.7, plinth_m=0.6, **timber)
    o.body(0, 6.2, 7.6, 10.0, 2.9, plinth_m=0.4)
    o.roof("gable", "parallel", (0, 11.1, 0, 7.6), 3.8, 6.75, 0.4, color=brown, gable=siding, verge_m=[0.0, 0.2], **timber)
    slope(o, 5.6, 11.15, 8.0, 3.9, 4.95, 6.75, siding, brown, floor=3.6)
    lean(o, "back", 7.6, 10.0, 0, 6.2, 3.5, 2.9, "#b4b8ba", 0.15)
    pane(o, "front", 0, 1.7, 3.5, 1.3, 2.75, panes=3)
    o.box("front", 0, 5.0, 5.65, 0, 0.14, 0, 3.7, "#8d5f4c")
    o.j.blocks[-1]["pattern"] = "brick"
    o.text("front", 0, 5.32, 2.3, 0.28, "19", "#efeeea", out=0.17, bold=2)
    pane(o, "right", 11.1, 3.3, 4.4, 4.5, 5.6)
    pane(o, "right", 11.1, 2.4, 3.6, 1.3, 2.7)
    leaf(o, "right", 11.1, 5.9, 0.95, 0.5, 2.55, "#6a4a3a", steps=2)
    for t in (7.0, 9.2):
        pane(o, "back", 7.6, t, t + 1.1, 1.3, 2.7)
    for t in (3.0, 8.2):
        skylight(o, "front", 0, t, 1.5, 2.5, 3.8, 0.78)
    stack(o, 6.6, 3.9, 6.3, 7.5, (0.6, 0.6), "#9b6a50")
    add(o, 245946325, "Dom, ul. Kilińskiego 19", [22.9840814, 53.8456575], [[0, 11.1, 0, 7.6], [0, 6.2, 7.6, 10]],
        dict(wall=siding, roof=brown, plinth="#8a8378"),
        "11.1 x 7.6 m, eaves 3.8 m, ridge 6.8 m, one roof with no. 19A; on the right half the rear slope is raised to about 5 m.",
        "the inner half of the long house it shares with no. 19A, clad in pale grey-blue siding on a stone plinth: one wide window, a brick pillar with the number, then a blank wall; brown corrugated roof with two roof windows and a brick chimney. "
        "Seen: the front and the upper part of the right gable. The other openings of that gable, the entrance and the rear are estimates.",
        old + " under the siding, because it shares its walls and roof line with no. 19A.")

    # --- 20
    o = _School(h)
    board, tile, dim = "#5b4132", "#6f4a40", "#3e2b22"
    o.body(4.1, 18.6, 0, 9.4, 3.8, plinth_m=0.45, **timber)
    o.body(0.4, 7.5, 9.4, 15.2, 2.8, plinth_m=0.3, color="#8d6a58")
    o.body(0.6, 5.4, 15.2, 19.8, 3.4, plinth_m=0.3, color="#9a9184")
    o.roof("gable", "parallel", (4.1, 18.6, 0, 9.4), 3.8, 7.35, 0.4, color=tile, gable=board, verge_m=0.3, **timber)
    for a, b in ((7.6, 11.0), (13.3, 16.8)):                                        # two gabled dormers to the garden
        o.body(a, b, 5.5, 9.4, 5.75, plinth_m=0.3, **timber)
        o.roof("gable", "perpendicular", (a, b, 4.9, 9.5), 5.8, 6.95, 0.3, color=tile, gable=board, verge_m=0.25, **timber)
        pane(o, "back", 9.4, (a + b) / 2 - 0.8, (a + b) / 2 + 0.8, 4.1, 5.6)
        pane(o, "back", 9.4, (a + b) / 2 - 0.7, (a + b) / 2 + 0.7, 1.2, 2.5)
    slope(o, 0.3, 7.6, 9.4, 15.3, 3.6, 2.75, "#8d6a58", "#b3776a")
    o.block(0.5, 5.5, 15.1, 19.9, 3.4, 3.6, "#b9b6b0")
    for a, b, frame in ((6.6, 7.4, "#f0efeb"), (8.5, 9.25, "#f0efeb"), (15.4, 16.5, "#6a4030")):
        pane(o, "front", 0, a, b, 1.2, 2.5, frame, casing=dim, wide=0.1)
    pane(o, "front", 0, 12.55, 13.1, 1.95, 2.45, panes=1, casing=dim, wide=0.08)
    leaf(o, "front", 0, 11.35, 0.9, 0.4, 2.45, "#4a3026", frame=dim, steps=2, stone="#9b3f34")
    o.text("front", 0, 17.6, 2.45, 0.28, "20", "#e8e4da", out=0.07, bold=2)
    o.box("front", 0, 4.1, 18.6, 0, 0.06, 1.0, 1.08, dim)
    for d in (2.4, 5.6):
        pane(o, "right", 18.6, d, d + 1.2, 1.2, 2.55, "#6a4030", casing=dim, wide=0.1)
    pane(o, "right", 18.6, 4.2, 5.1, 4.6, 5.6, "#6a4030", casing=dim, wide=0.1)
    pane(o, "left", 4.1, 3.8, 5.6, 4.2, 6.0, casing=dim, wide=0.1)
    for d in (2.2, 5.8):
        pane(o, "left", 4.1, d, d + 1.2, 1.2, 2.55, casing=dim, wide=0.1)
    o.box("left", 4.1, 7.6, 8.4, 0, 0.32, 2.6, 3.2, "#d9d9d5")
    for side, line in (("left", 4.1), ("right", 18.6)):
        o.box(side, line, 0, 9.4, 0, 0.07, 3.75, 3.87, dim)
    for t in (7.6, 11.2, 15.0):
        skylight(o, "front", 0, t, 2.0, 3.1, 3.8, 0.755)
    for t in (9.3, 13.2):
        o.block(t - 0.1, t + 0.1, 3.6, 3.8, 6.3, 7.1, "#4a3a34")
    stack(o, 12.2, 5.0, 6.8, 8.0, (0.8, 0.6), "#55453f")
    for d in (11.0, 13.4):
        pane(o, "left", 0.4, d, d + 1.2, 1.0, 2.1)
    pane(o, "left", 0.6, 16.6, 18.2, 1.0, 2.2)
    add(o, 245946324, "Dom drewniany, ul. Kilińskiego 20", [22.9847910, 53.8462117], [[4.1, 18.6, 0, 9.4], [0.4, 7.5, 9.4, 15.2], [0.6, 5.4, 15.2, 19.8]],
        dict(wall=board, roof=tile, plinth="#7d766c", sheet=dim, frame="#6a4030"),
        "14.5 x 9.4 m, eaves 3.8 m, ridge 7.4 m along the street, two gabled dormers of 3.4 m width towards the garden, low rear buildings 2.8 to 3.6 m high.",
        "a long dark brown boarded house on the corner, brown tile-patterned roof, windows and a small high one to the street, a door up two red steps in the middle, the number high on the right, three roof windows. "
        "Seen: the front and both gables. The dormers come from the survey and the orthophoto; their windows, the rear and the low buildings' openings are estimates.",
        old + " for the timber core, the dormers and cladding are recent.")

    # --- 21
    o = _School(h)
    buff, plaster, tile = "#c0a98d", "#aba08f", "#a04a42"
    brick = dict(pattern="brick")
    o.body(3.0, 11.6, -9.0, 9.3, 6.4, plinth_m=0.35, **brick)
    o.roof("hip", "perpendicular", (3.0, 11.6, -9.0, 9.3), 6.45, 8.65, 0.75, color=tile)
    for side, line, marks in (("front", -9.0, (3.0, 11.2)), ("back", 9.3, (3.0, 11.2)), ("left", 3.0, (-9.0, 8.9)), ("right", 11.6, (-9.0, 8.9))):
        for a in marks:
            o.box(side, line, a, a + 0.4, 0, 0.05, 0.3, 6.35, plaster)
    for a, b in ((4.1, 4.75), (5.75, 6.4)):
        o.box("front", -9.0, a - 0.28, b + 0.28, 0, 0.05, 3.75, 5.75, plaster)
        pane(o, "front", -9.0, a, b, 3.9, 5.45, panes=1, out=0.08)
    o.box("front", -9.0, 8.1, 10.4, 0, 0.05, 3.75, 5.75, plaster)
    pane(o, "front", -9.0, 8.4, 10.1, 3.9, 5.45, "#8a5a4a", out=0.08)
    o.text("front", -9.0, 3.85, 2.45, 0.28, "21", "#3a3431", out=0.06, bold=2)
    o.roof("hip", "parallel", (4.5, 8.2, -10.9, -7.2), 2.75, 3.85, 0.3, color=tile)
    for t in (4.9, 7.8):
        for k in range(3):                                                          # round columns, from three crossed boxes
            w, v = ((0.16, 0.07), (0.07, 0.16), (0.12, 0.12))[k]
            o.block(t - w, t + w, -10.6 - v, -10.6 + v, 0.2, 2.75, "#b5a996")
    o.block(4.5, 8.2, -10.9, -9.0, -0.5, 0.25, "#9a958c")
    leaf(o, "front", -9.0, 6.6, 1.1, 0.25, 2.45, "#e6e5e1")
    o.box("front", -9.0, 6.25, 6.4, 0.1, 0.12, 0.6, 2.1, "#5b666c")
    o.box("front", -9.0, 8.5, 11.0, 0, 0.07, 0.1, 2.3, "#e6e5e1")
    for y in (0.65, 1.2, 1.75):
        o.box("front", -9.0, 8.5, 11.0, 0.06, 0.08, y, y + 0.04, "#c9c8c3")
    o.box("front", -9.0, 2.9, 3.0, 0, 0.12, 0.2, 6.3, "#8f3f3a")
    for side, line in (("left", 3.0), ("right", 11.6)):
        for d in (-6.5, -2.0, 2.5, 6.6):
            for low in (1.2, 4.0):
                o.box(side, line, d - 0.75, d + 0.75, 0, 0.05, low - 0.18, low + 1.6, plaster)
                pane(o, side, line, d - 0.5, d + 0.5, low, low + 1.4, out=0.08)
    for t in (4.6, 7.0, 9.2):
        for low in (1.2, 4.0):
            pane(o, "back", 9.3, t, t + 1.1, low, low + 1.4)
    o.block(3.0, 11.6, 9.3, 11.1, 2.55, 2.75, "#8a6a60")                            # roofed terrace at the rear
    for t in (3.2, 7.3, 11.4):
        o.block(t - 0.08, t + 0.08, 10.9, 11.06, -0.5, 2.55, "#6d5a52")
    stack(o, 7.6, 1.5, 7.9, 9.2, (0.6, 0.9), "#b09a80")
    add(o, 245946332, "Dom, ul. Kilińskiego 21", [22.9843350, 53.8458532], [[3.0, 11.6, -9.0, 9.3]],
        dict(wall=buff, roof=tile, plinth="#7d7468", sheet="#6d4038", accent=plaster),
        "8.6 x 18.3 m, eaves 6.5 m under a hipped roof with the ridge at 8.7 m running into the plot. The mapped U-shaped outline is out of date: the survey and the photographs show one full house reaching 9 m nearer to the street.",
        "a newer two-storey house in buff clinker brick with grey-beige plaster corners and window surrounds, red tile-patterned hipped roof with broad brown eaves, a porch with its own small hipped roof on round columns, a white door and a white garage door. "
        "Seen: the left half of the front between thujas and a part of the left side. The wide upper window is half hidden; the garage side, both long sides and the rear are estimates.",
        "not old; a house of the 2000s.")

    # --- 22
    o = _School(h)
    white, shingle, trim = "#eceae5", "#7a6357", "#e6e3dc"
    o.body(0.8, 10.2, 0.35, 9.6, 3.35, plinth_m=0.3)
    o.body(2.8, 9.75, 9.6, 12.8, 5.3, plinth_m=0.3)
    o.body(1.5, 8.6, 0.3, 4.6, 4.8, plinth_m=0.3)
    for a, b in ((0.8, 1.45), (8.65, 10.2)):                                        # the steep main roof comes down low only beside the front gable
        o.roof("gable", "parallel", (a, b, 0.4, 9.6), 3.4, 7.55, 0.5, color=shingle, gable=white, verge_m=[0.35, 0.0] if a < 5 else [0.0, 0.35])
    slope(o, 1.4, 8.7, 2.6, 5.0, 5.4, 7.55, white, shingle, floor=3.3)
    slope(o, 1.4, 8.7, 9.95, 5.0, 3.1, 7.55, white, shingle, floor=3.0)
    o.roof("gable", "perpendicular", (1.5, 8.6, 0.3, 5.4), 4.8, 6.5, 0.5, color=shingle, gable=white, verge_m=0.55)
    o.roof("gable", "perpendicular", (2.8, 9.75, 5.0, 12.8), 5.4, 7.75, 0.35, color=shingle, gable=white, verge_m=0.35)
    pane(o, "front", 0.3, 4.4, 5.65, 4.05, 5.1)
    pane(o, "front", 0.3, 2.1, 3.35, 0.95, 2.45)
    for a, b in ((4.35, 5.6), (6.65, 7.85)):
        o.box("front", 0.3, a, b, 0, 0.07, 0.35, 2.5, "#f0efeb")
        for p, q in ((a + 0.08, (a + b) / 2 - 0.05), ((a + b) / 2 + 0.05, b - 0.08)):
            o.box("front", 0.3, p, q, 0.05, 0.1, 0.5, 2.3, "#4a555b")
    for k in range(2):
        o.box("front", 0.3, 4.3, 5.7, 0, 0.9 - 0.35 * k, -0.5, 0.17 * (k + 1), "#9a958c")
    o.text("front", 0.3, 8.95, 2.3, 0.2, "22", "#6a6560", out=0.1)
    o.box("front", 0.3, 8.75, 9.1, 0, 0.2, 1.1, 1.8, "#d6d6d2")
    for t in (0.85, 10.1):
        o.box("front", 0.35, t - 0.05, t + 0.05, 0, 0.12, 0.2, 3.2, "#7d685d")
    for side, line in (("left", 0.8), ("right", 10.2)):
        for d in (2.2, 6.4):
            pane(o, side, line, d, d + 1.2, 1.0, 2.4)
        pane(o, side, line, 4.4, 5.6, 4.4, 5.6)
    for t in (4.0, 7.2):
        pane(o, "back", 12.8, t, t + 1.3, 1.0, 2.4)
    pane(o, "back", 12.8, 5.7, 7.1, 4.6, 5.9)
    for t in (4.6, 5.3):
        stack(o, t, 5.2, 7.0, 8.6, (0.55, 0.55), "#9b5f4c")
    stack(o, 3.6, 10.6, 5.4, 7.6, (0.8, 0.6), "#b5714f")
    add(o, 245946330, "Dom, ul. Kilińskiego 22", [22.9849349, 53.8464101], [[0.8, 10.2, 0.3, 9.6], [2.8, 9.75, 9.6, 12.8]],
        dict(wall=white, roof=shingle, plinth="#8a6a5e"),
        "cross-shaped roofs: a ridge 7.6 m high across the plot, a lower gable towards the end of the street (ridge 6.6 m) and a rear wing with its ridge at 7.8 m; low side eaves at 3.4 m; 9.4 x 12.5 m in all.",
        "a white plastered house closing the north-eastern end of the street: a wide shallow gable with one window (the sign of the apartments is left out on purpose), two glazed doors and a window below, low side roofs of brown shingles at both sides, brick chimneys. "
        "Seen: the front. Tall spruces hide the right side; both sides and the rear are estimates.",
        "uncertain; the roof with low side eaves could be an older house rebuilt.")

    # --- 23
    o = _School(h)
    white, tile, brown = "#e8e6e1", "#5a4a46", "#6b4636"
    o.body(0, 8.8, 0, 9.4, 7.5, plinth_m=0.5)
    o.body(0.2, 5.0, -1.5, 0, 4.7, plinth_m=0.5)
    o.roof("hip", "perpendicular", (0, 8.8, 0, 9.6), 7.55, 9.55, 0.65, color=tile)
    o.box("front", 0, -0.55, 9.35, -0.5, 0.6, 7.2, 7.28, brown)
    o.box("front", -1.5, 0.15, 5.05, 0, 0.05, 4.55, 4.75, "#b9b4ab")
    o.box("front", -1.5, 1.2, 4.0, 0, 0.07, 0.8, 3.15, brown)
    for k in range(4):
        o.box("front", -1.5, 1.3 + 0.67 * k, 1.89 + 0.67 * k, 0.05, 0.1, 0.9, 3.05, "#4a555b")
    o.box("front", 0, 1.6, 4.5, 0, 0.06, 4.75, 7.1, "#d3d0c9")
    leaf(o, "front", 0, 2.4, 0.95, 4.75, 6.85, "#4a555b", frame=brown)
    pane(o, "front", 0, 3.1, 4.3, 5.4, 6.85, brown)
    for low, high in ((4.75, 6.2), (1.75, 3.25)):
        pane(o, "front", 0, 6.3, 7.8, low, high, brown)
    pane(o, "right", 8.8, 3.6, 5.0, 5.0, 6.4, brown)
    for d in (2.4, 5.8):
        pane(o, "right", 8.8, d, d + 0.6, 1.8, 3.2, brown, 1)
        pane(o, "right", 8.8, d - 0.1, d + 0.7, 0.15, 0.45, brown, 1)
    o.block(8.8, 10.0, 7.4, 9.6, 4.1, 4.3, "#cfccc5")
    o.block(9.85, 9.97, 9.4, 9.55, -0.5, 4.1, brown)
    for y in (4.75, 5.2):
        o.block(9.92, 9.97, 7.4, 9.6, y, y + 0.05, "#4d4a47")
    leaf(o, "right", 8.8, 8.4, 0.9, 4.35, 6.4, "#4a555b", frame=brown)
    o.text("front", 0, 8.3, 3.5, 0.28, "23", "#3a3431", out=0.06, bold=2)
    for d in (2.0, 5.8):
        for low in (1.8, 5.0):
            pane(o, "left", 0, d, d + 1.3, low, low + 1.4, brown)
    for t in (1.4, 5.6):
        for low in (1.8, 5.0):
            pane(o, "back", 9.4, t, t + 1.5, low, low + 1.4, brown)
    stack(o, 5.1, 6.0, 8.6, 10.4, (0.6, 0.9), "#b9b0a4")
    add(o, 245946329, "Dom, ul. Kilińskiego 23", [22.9844615, 53.8459509], [[0, 8.8, 0, 9.4], [0.2, 5.0, -1.5, 0]],
        dict(wall=white, roof=tile, plinth=brown, sheet=brown, frame=brown),
        "8.8 x 9.4 m, eaves 7.5 m, a hipped roof with a short ridge at 9.6 m, a one-storey bay 4.8 m wide before the left part of the front.",
        "a white two-storey villa under a low dark hipped roof with broad brown boarded eaves, a projecting bay with a wide brown glazed front and a terrace on its roof, brown windows. "
        "Seen: the front and the right side. The openings behind the terrace, the left side and the rear are estimates.",
        "not old; a house of the 1990s or 2000s, or rebuilt then.")

    # --- 25
    o = _School(h)
    siding, red, edge = "#e6e6e1", "#a8423c", "#8fa0ad"
    o.body(0, 10.8, 1.25, 8.4, 3.7, plinth_m=0.5, **timber)
    o.body(0.4, 10.4, 8.4, 12.2, 3.9, plinth_m=0.4)
    o.body(4.3, 6.8, 0, 1.25, 2.75, plinth_m=0.5)
    o.roof("half_hip", "parallel", (0, 10.8, 1.25, 8.4), 3.75, 7.1, 0.45, color=red, gable=siding, hip_from=0.6, verge_m=0.35, **timber)
    slope(o, 0.3, 10.5, 8.2, 12.3, 4.45, 3.95, siding, "#b5363a")
    o.roof("gable", "perpendicular", (4.2, 6.9, -0.1, 3.2), 2.8, 3.65, 0.2, color=red, gable=siding, verge_m=0.15)
    for a, b in ((0.85, 1.85), (2.75, 3.8), (7.3, 8.35), (9.2, 10.2)):
        pane(o, "front", 1.25, a, b, 1.3, 2.9, transom=0.7, casing=edge, wide=0.1)
    o.box("front", 0, 4.35, 6.75, 0, 0.05, 1.2, 1.28, edge)
    for a, b in ((4.45, 5.0), (6.1, 6.65)):
        o.j.window("front", 0, (a + b) / 2, b - a, 1.35, 2.55, edge, "#4a555b", 1, 0.0, 0.06)
    leaf(o, "front", 0, 5.55, 0.9, 0.45, 2.5, "#eeede9", frame=edge, steps=2)
    o.box("front", 0, 5.3, 5.8, 0.1, 0.12, 1.4, 2.35, "#4a555b")
    for side, line in (("left", 4.3), ("right", 6.8)):
        o.j.window(side, line, 0.62, 0.9, 1.35, 2.55, edge, "#4a555b", 2, 0.0, 0.06)
    o.text("front", 1.25, 7.05, 2.55, 0.22, "25", "#4a4a4a", out=0.06)
    for side, line in (("left", 0), ("right", 10.8)):
        pane(o, side, line, 4.35, 5.15, 4.6, 5.6, casing=edge, wide=0.1)
        pane(o, side, line, 3.0, 4.1, 1.3, 2.9, transom=0.7, casing=edge, wide=0.1)
    for t in (1.6, 4.8, 8.0):
        pane(o, "back", 12.2, t, t + 1.3, 1.3, 2.7)
    stack(o, 5.4, 4.9, 6.5, 8.0, (0.8, 0.6), "#94503f")
    add(o, 245946334, "Dom z gankiem, ul. Kilińskiego 25", [22.9846476, 53.8460945], [[0, 10.8, 1.25, 8.4], [4.3, 6.8, 0, 1.25], [0.4, 10.4, 8.4, 12.2]],
        dict(wall=siding, roof=red, plinth="#7d4a40"),
        "10.8 x 7.2 m, eaves 3.8 m, clipped gables, ridge 7.1 m along the street; a porch 2.5 m wide and 1.25 m deep; behind it a low part 3.8 m deep and about 4.2 m high that the map does not have.",
        "a symmetrical cottage in white siding: two windows in grey-blue casings on either side of a glazed porch with its own small gable, red standing-seam roof with clipped ends, a brick chimney, a red-brown plinth. "
        "Seen: the front and the gables. The low rear part follows the survey and the orthophoto; its windows are estimates.",
        old + " under the siding. Strict symmetry with a central porch, clipped gables, tall windows.")

    # --- 27
    o = _School(h)
    cream, tile, old_wood = "#dcd2b8", "#7a5248", "#5d4a3e"
    o.body(0, 12.3, 0.6, 8.4, 3.85, plinth_m=0.35)
    o.body(0.1, 6.4, 8.4, 13.5, 2.75, plinth_m=0.3)
    o.body(0, 6.2, 13.5, 17.6, 4.2, plinth_m=0.3)
    o.roof("gable", "parallel", (0, 12.3, 0.6, 8.4), 3.85, 7.0, 0.35, color=tile, gable=cream, verge_m=0.15)
    slope(o, 0, 6.5, 8.3, 13.6, 3.35, 2.75, cream, tile)
    o.roof("gable", "perpendicular", (0, 6.2, 13.4, 17.7), 4.25, 6.05, 0.3, color=tile, gable=cream, verge_m=0.2)

    def shutter(side, line, a, b, low, high):
        """One weathered board leaf with three battens."""
        o.box(side, line, a, b, 0.02, 0.09, low, high, old_wood)
        o.j.blocks[-1]["pattern"] = "timber_upright"
        for f in (0.1, 0.48, 0.86):
            o.box(side, line, a + 0.04, b - 0.04, 0.08, 0.12, low + (high - low) * f, low + (high - low) * f + 0.12, "#4a3a31")

    for a, b, closed in ((2.5, 3.7, False), (7.2, 8.4, False), (10.1, 11.7, True)):
        if closed:
            shutter("front", 0.6, a, (a + b) / 2 - 0.02, 0.6, 3.0)
            shutter("front", 0.6, (a + b) / 2 + 0.02, b, 0.6, 3.0)
        else:
            pane(o, "front", 0.6, a, b, 0.75, 2.9, transom=0.7, frame="#e6e1d4")
            shutter("front", 0.6, a - 0.75, a - 0.12, 0.6, 3.0)
            shutter("front", 0.6, b + 0.12, b + 0.75, 0.6, 3.0)
    shutter("right", 12.3, 3.6, 4.2, 0.6, 3.0)
    shutter("right", 12.3, 4.24, 4.84, 0.6, 3.0)
    pane(o, "right", 12.3, 6.0, 6.8, 1.3, 2.6)
    leaf(o, "back", 8.4, 8.2, 1.0, 0.4, 2.45, "#4f3a30", steps=2)
    pane(o, "back", 8.4, 10.0, 11.1, 1.1, 2.6)
    for d in (9.0, 10.7, 12.4):                                                     # the arcade-like yard front of the wing
        o.box("right", 6.4, d - 0.65, d + 0.65, 0, 0.05, 0.2, 2.3, "#6d5040")
        o.box("right", 6.4, d - 0.5, d + 0.5, 0.04, 0.08, 0.3, 2.1, "#4a555b")
    pane(o, "right", 6.2, 14.6, 16.2, 1.0, 2.4)
    pane(o, "back", 17.6, 2.4, 3.8, 1.0, 2.4)
    for t in (4.0, 8.2):
        skylight(o, "front", 0.6, t, 1.7, 2.7, 3.85, 0.81)
    stack(o, 11.2, 4.9, 6.2, 7.9, (0.6, 0.7), "#a19a8e")
    add(o, 245946326, "Dom z okiennicami, ul. Kilińskiego 27", [22.9847825, 53.8462047], [[0, 12.3, 0.6, 8.4], [0, 6.4, 8.4, 17.6]],
        dict(wall=cream, roof=tile, plinth="#a49a86"),
        "12.3 x 7.8 m, eaves 3.9 m, ridge 7.0 m along the street, a rear wing 6.4 m wide and 9.2 m deep, 2.8 to 6 m high.",
        "a long cream-plastered house with tall windows behind weathered board shutters with battens, a brown tile-patterned roof with two roof windows, a grey chimney, blank end towards no. 25 and a low brown-roofed wing running back along the yard of the garden bar. "
        "Seen: the front (the left window only partly), both gables and the wing from a distance. The small window of the right gable, the doors and the rear are estimates; the long shed behind the wing is another building.",
        old + ". Storey-high house on the pavement line with tall windows and old board shutters.")
    # --- 15B, the grey house with the round gable, squeezed between nos. 15 and 17
    o = _School(h)
    pale, mid, sheet, steel, frame = "#b9babc", "#85898d", "#6b7e8d", "#c3c8cb", "#4c5054"
    o.body(0.3, 7.1, 1.3, 10.8, 10.5)
    o.body(0.3, 7.1, 10.8, 15.0, 10.3)
    o.roof("gable", "parallel", (0.3, 7.1, 1.3, 10.8), 10.6, 13.4, 0.1, color=sheet, gable=pale, verge_m=0.0)
    o.block(0.3, 7.1, 10.8, 15.0, 10.3, 10.45, sheet, sheet)
    o.block(0.3, 3.45, 0, 1.3, 6.6, 10.0, pale)                                    # the tower over two open storeys
    o.roof("barrel", "perpendicular", (0.3, 3.45, 0, 4.2), 10.0, 11.6, 0.06, color=sheet, gable=pale, verge_m=[0.05, 0.0])
    for a, b in ((0.3, 0.5), (3.25, 3.45)):
        o.block(a, b, 0, 1.3, 0, 6.6, pale)
    o.block(0.3, 3.45, 0, 1.3, 4.1, 4.35, pale)
    o.block(0.3, 3.45, 0, 1.3, 1.8, 2.0, mid)
    n = 22
    for k in range(n):                                                              # parapet hollowed out in a half circle
        a, b = 0.5 + 2.75 * k / n, 0.5 + 2.75 * (k + 1) / n
        x = ((a + b) / 2 - 1.875) / 1.375
        o.block(a, b, 0, 0.18, 4.35, 6.6 - 1.6 * sqrt(max(0.0, 1 - x * x)), pale)
    pane(o, "front", 1.3, 1.0, 2.9, 4.4, 6.4, frame, panes=2)
    for a, b in ((1.0, 2.0), (2.15, 3.15)):
        _arched(o, "front", 1.3, a, b, 2.0, 3.9, frame, bars=0)
    o.box("front", 1.3, 0.6, 3.2, 0, 0.05, 0.1, 1.7, "#5d6165")
    for y in (5.45, 5.8, 6.15):
        o.block(0.5, 3.25, 0.04, 0.08, y, y + 0.04, steel)
    for y in (2.35, 2.65, 2.95):
        o.block(0.5, 3.25, 0.04, 0.08, y, y + 0.04, steel)
    for a, b in ((0.75, 1.35), (1.8, 2.9)):
        pane(o, "front", 0, a, b, 8.6, 10.2, frame, panes=1)
    o.block(3.45, 7.3, -1.5, 1.3, 5.4, 8.0, pale)                                  # the oversailing bay
    for low, high in ((5.4, 5.65), (6.05, 6.25), (8.0, 8.1)):
        o.block(3.43, 7.32, -1.53, 1.3, low, high, mid)
    pane(o, "front", -1.5, 4.2, 6.5, 6.4, 7.85, frame, panes=3)
    slope(o, 3.4, 7.35, -1.75, 1.3, 7.95, 8.95, pale, "#7d4a3e")
    pane(o, "front", 1.3, 4.4, 6.4, 9.1, 10.2, frame, panes=2)
    o.roof("barrel", "perpendicular", (4.3, 6.3, 2.2, 5.6), 11.6, 12.5, 0.06, color=sheet, gable=pale, verge_m=[0.05, 0.0])
    o.block(4.3, 6.3, 2.2, 5.6, 10.6, 11.6, pale)
    pane(o, "front", 2.2, 4.8, 5.8, 11.15, 11.95, frame, panes=1)
    o.block(3.5, 3.85, -1.5, -1.15, 0, 5.4, mid)                                   # pillar and the curved bracket it grows into
    for k in range(10):
        a = 3.85 + 0.2 * k
        o.block(a, a + 0.2, -1.5, -1.15, 5.4 - 1.5 * (1 - sqrt(max(0.0, 1 - (1 - k / 10) ** 2))), 5.4, mid)
    _arched(o, "front", 1.3, 4.1, 6.7, 2.4, 4.8, frame, rise=0.9, bars=3, beam=(3.5,))
    flight(o, 7.1, 4.4, 0.0, 1.25, 0, 2.0, 11, "#8d8f90")
    o.block(3.45, 4.4, 0.0, 1.3, 0, 2.0, "#8d8f90", "#9d9fa0")
    for k in range(11):
        a = 7.1 - 2.7 * (k + 1) / 11
        o.block(a, a + 2.7 / 11, 0.0, 0.05, 2.0 * (k + 1) / 11 + 0.85, 2.0 * (k + 1) / 11 + 1.05, steel)
    for low in (1.4, 4.4, 7.4):
        for a in (1.2, 4.6):
            pane(o, "back", 15.0, a, a + 1.5, low, low + 1.5, frame)
    stack(o, 0.7, 9.6, 10.8, 13.0, (0.6, 1.0), "#9a9b9c")
    o.text("front", 0, 2.7, 1.45, 0.22, "15B", "#3d4144", out=0.05)
    add(o, 440237090, "Kamienica z półkolistym szczytem, ul. Kilińskiego 15B", [22.9835437, 53.8452336], [[0.3, 7.1, 0, 15.0]],
        dict(wall=pale, roof=sheet, plinth=mid, sheet=sheet, frame=frame),
        "6.8 x 15 m between two neighbours, front eaves about 10.6 m, ridge 13.4 m along the street, a round-topped front gable 3.15 m wide reaching 11.6 m, an upper bay standing 1.5 m before the front.",
        "a tall narrow grey house of the postmodern kind: on the left a tower with a half-round head under a barrel roof, two narrow windows, below them a balcony whose parapet is hollowed out in a half circle and a loggia with two arched doors; "
        "on the right an oversailing bay with a wide window on a pillar with a curved bracket, under it a large arched window and stone steps; a blank party wall towards no. 15. "
        "Seen: the front and the party wall. The depth of the recesses, the second round dormer and the rear are estimates.",
        "built about 1990-2010.")

    return E


def _gablet(o, t0, t1, d0, d1, low, eave, top, wall, roof, over=0.3, back=False, pattern=None, along=False):
    """A dormer or a wing under its own small gable: a box of wall and a roof whose ridge runs into the house (or along it)."""
    o.block(t0, t1, d0, d1, low, eave - 0.01, wall)
    if pattern:
        o.j.blocks[-1]["pattern"] = pattern
    o.roof("gable", "parallel" if along else "perpendicular", (t0, t1, d0, d1), eave, top, over, color=roof, gable=wall, verge_m=[0.0, over] if back else [over, 0.0],
           **({"pattern": pattern} if pattern else {}))


def _arched(o, side, line, a, b, low, high, frame="#f0efeb", glass="#4a555b", rise=None, bars=1, beam=None):
    """A window or a glazed door with a round head; `rise` is the height of its arch."""
    rise = min((b - a) / 2, high - low) if rise is None else rise
    for grow, out, tint in ((0.0, 0.07, frame), (0.07, 0.09, glass)):
        half, mid, foot = (b - a) / 2 - grow, (a + b) / 2, high - rise
        arc = [(mid + half * cos(pi * k / 12), foot + (rise - grow) * sin(pi * k / 12)) for k in range(13)]
        o.shape(side, line, [(mid + half, low + grow), *arc, (mid - half, low + grow)], tint, out=out, rows=18)
    for k in range(bars):
        t = a + (b - a) * (k + 1) / (bars + 1)
        o.box(side, line, t - 0.03, t + 0.03, 0.05, 0.11, low, foot + rise * (0.95 if bars == 1 else 0.8), frame)
    for y in beam or ():
        o.box(side, line, a, b, 0.05, 0.11, y - 0.03, y + 0.03, frame)


def _pair(o, t0, t1, d0, d1, eave, top, color, free, over=0.35):
    """The roof over one half of a semi-detached house: hipped on its free side, running on to the neighbour on the other."""
    half = (d1 - d0) / 2
    mid = t1 - half if free == "right" else t0 + half
    o.roof("hip", "perpendicular", (mid - half, mid + half, d0, d1), eave - 0.02, top - 0.02, over, color=color)
    a, b = (t0, mid) if free == "right" else (mid, t1)
    o.roof("gable", "parallel", (a, b, d0, d1), eave, top, over, color=color, verge_m=0.0)


def _panels(o, t0, t1, d0, d1, eave, line, pitch, back=False, color="#1e2733"):
    """Solar panels lying on a slope that rises from `eave` on `line`."""
    n = 8
    for k in range(n):
        a, b = d0 + (d1 - d0) * k / n, d0 + (d1 - d0) * (k + 1) / n
        y = eave + pitch * ((line - a) if back else (b - line)) + 0.08
        o.block(t0, t1, a, b, y - 0.3, y, color, color)


def _crest(o, d0, d1, points, low, color, step=0.2, top=None, pattern=None):
    """A wall slice whose top follows `points` [(t, height)]: shaped gables, arched parapets, vaulted roofs."""
    for (a, p), (b, q) in zip(points, points[1:]):
        n = max(1, round((b - a) / step)) if abs(p - q) > 0.02 else 1
        for k in range(n):
            o.block(a + (b - a) * k / n, a + (b - a) * (k + 1) / n, d0, d1, low, p + (q - p) * (k + 0.5) / n, color, top or color)
            if pattern:
                o.j.blocks[-1]["pattern"] = pattern


def _pediment(o, t0, t1, d0, d1, foot, low, high, color, roof=None):
    """A straight gable over a wall or a porch: a box up to its eaves and the engine's own little pitched roof above."""
    if low > foot:
        o.block(t0, t1, d0, d1, foot, low, color, roof or color)
    o.block(t0, t1, d0, d1, low, high, color, roof or color)
    o.j.blocks[-1]["shape"] = "gable"


def _bow(a, b, low, high, n=12):
    """Points of a flat arch from (a, low) over the middle at `high` to (b, low)."""
    return [(a + (b - a) * k / n, low + (high - low) * (1 - (2 * k / n - 1) ** 2)) for k in range(n + 1)]


def _arcade(o, spans, d0, d1, spring, crown, high, color):
    """A beam on columns with a flat arch cut into it over each span; between the spans it goes down to `spring`."""
    for a, b in spans:
        n = 12
        for k in range(n):
            x = 2 * (k + 0.5) / n - 1
            o.block(a + (b - a) * k / n, a + (b - a) * (k + 1) / n, d0, d1, spring + (crown - spring) * (1 - x * x), high, color)
    for (_, b), (c, _) in zip(spans, spans[1:]):
        o.block(b, c, d0, d1, spring, high, color)


def _pillar(o, t, d, r, low, high, color):
    """A round column, as two crossed blocks."""
    o.block(t - r, t + r, d - 0.6 * r, d + 0.6 * r, low, high, color)
    o.block(t - 0.6 * r, t + 0.6 * r, d - r, d + r, low, high, color)


def _cut(o, p, q, a, b, low, high, color, out=0.0, deep=0.5, step=0.2, pattern=None):
    """Part of a wall standing at an angle, from `a` to `b` metres along the line p-q, in fine steps; `out` moves it towards the street."""
    (t0, d0), (t1, d1) = p, q
    long = ((t1 - t0) ** 2 + (d1 - d0) ** 2) ** 0.5
    u, v = (t1 - t0) / long, (d1 - d0) / long
    n = max(1, round((b - a) / step))
    for k in range(n):
        s, e = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
        d = d0 + v * (s + e) / 2 - out / max(u, 0.3)
        o.block(t0 + u * s, t0 + u * e, d, d + deep, low, high(s, e) if callable(high) else high, color)
        if pattern:
            o.j.blocks[-1]["pattern"] = pattern


def _cut_pane(o, p, q, a, b, low, high, frame="#f0efeb", glass="#4a555b"):
    _cut(o, p, q, a, b, low, high, frame, 0.04, 0.3, 0.1)
    for x, y in ((a + 0.07, (a + b) / 2 - 0.04), ((a + b) / 2 + 0.04, b - 0.07)):
        _cut(o, p, q, x, y, low + 0.07, high - 0.07, glass, 0.07, 0.3, 0.1)


def _cut_rail(o, p, q, a, b, out, low, color, high=1.05):
    _cut(o, p, q, a, b, low + high - 0.06, low + high, color, out, 0.06, 0.1)
    _cut(o, p, q, a, b, low + 0.08, low + 0.12, color, out, 0.04, 0.1)
    n = round((b - a) / 0.2)
    for k in range(n + 1):
        s = a + (b - a) * k / n
        _cut(o, p, q, s - 0.02, s + 0.02, low, low + high, color, out, 0.04, 0.1)


def _sienkiewicza(h):
    """Ul. Sienkiewicza from ul. Mostowa to the roundabout with ul. Hoża. Number 7 is in townhouses.py."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight = _tools(h, "ul. Sienkiewicza, Augustów")
    old, new = "pre-1940 looks plausible", "post-war"

    # --- 1
    o = _School(h)
    green, tile, brown, peach = "#a9b582", "#5a4340", "#5b3430", "#d0a27c"
    o.body(0.4, 12.7, -0.8, 8.3, 3.85, plinth_m=0.6)
    o.roof("gable", "parallel", (0.4, 12.7, -0.8, 8.3), 3.85, 7.9, 0.4, color=tile, gable=green, verge_m=0.25)
    slope(o, 4.1, 9.2, -0.5, 3.7, 6.05, 7.8, green, tile, floor=3.6)
    slope(o, 3.95, 9.35, -1.1, 3.7, 5.95, 7.9, green, tile)
    o.block(4.1, 9.2, -0.8, -0.5, 3.7, 5.95, green)
    pane(o, "front", -0.8, 6.0, 7.2, 4.6, 5.8)
    for a, b in ((1.65, 3.05), (5.75, 7.25), (9.6, 11.0)):                          # windows under painted pediments
        pane(o, "front", -0.8, a, b, 1.7, 3.15, casing=brown, wide=0.1)
        o.shape("front", -0.8, [(a - 0.4, 3.35), (b + 0.4, 3.35), ((a + b) / 2, 3.8)], brown, out=0.12, rows=10)
        o.shape("front", -0.8, [(a - 0.12, 3.4), (b + 0.12, 3.4), ((a + b) / 2, 3.68)], peach, out=0.14, rows=8)
        o.box("front", -0.8, a - 0.4, b + 0.4, 0, 0.16, 3.28, 3.37, brown)
        for t in (a - 0.28, b + 0.28):
            o.box("front", -0.8, t - 0.07, t + 0.07, 0, 0.1, 1.0, 3.3, brown)
    pane(o, "left", 0.4, 2.8, 3.9, 4.6, 5.8)
    o.shape("left", 0.4, [(4.6 + 1.1 * cos(pi * k / 10), 1.2 + 2.2 * sin(pi * k / 10)) for k in range(11)], peach, out=0.04)
    pane(o, "right", 12.7, 2.4, 3.6, 4.5, 5.7)
    pane(o, "right", 12.7, 1.0, 2.3, 1.7, 3.1)
    for a in (1.6, 4.2, 10.2):
        pane(o, "back", 8.3, a, a + 1.3, 1.7, 3.1)
    _gablet(o, 0.9, 3.2, 8.3, 11.0, 0, 3.0, 4.5, green, tile, back=True)
    o.block(5.6, 9.0, 8.3, 10.6, 0, 3.0, "#8fa3a5", "#5f6d70")
    _panels(o, 4.6, 8.0, 4.4, 7.6, 3.85, 8.3, 0.89, back=True)
    _panels(o, 9.2, 12.2, 4.4, 7.6, 3.85, 8.3, 0.89, back=True)
    stack(o, 5.2, 3.8, 7.5, 8.7, (0.6, 0.6))
    stack(o, 9.0, 3.4, 7.3, 8.7, (0.6, 0.6))
    add(o, 245895957, "Dom z frontonikami nad oknami, ul. Sienkiewicza 1", [22.9834865, 53.8456633], [[0.4, 12.7, -0.8, 8.3]],
        dict(wall=green, roof=tile, plinth="#7d6a5e", sheet=brown),
        "12.3 x 9.1 m (0.8 m nearer to the street than the map), eaves 3.85 m, ridge 7.9 m along the street, a wide box dormer 5.1 m long flush with the front.",
        "a low olive-green plastered house with white windows under small painted pediments on brown boards, a brown tile-patterned roof and a tall flat-topped dormer in the middle of the front. "
        "Seen: the front (its left part between trees) and the left gable. The arch painted on the left gable stands for a mural half hidden by shrubs. The right gable, the rear and the two rear additions (known from the survey only) are estimates.",
        old + ": a low house on the old building line with a steep roof; the dormer is later.")

    # --- 2
    o = _School(h)
    cream, sheet = "#e8dab0", "#55735c"
    o.body(-0.2, 14.9, 0.75, 11.35, 3.95, plinth_m=0.5)
    o.roof("half_hip", "parallel", (-0.2, 14.9, 0.75, 11.35), 3.95, 9.15, 0.4, color=sheet, gable=cream, hip_from=0.5, verge_m=0.3)
    for a, b in ((1.4, 2.75), (4.6, 5.6), (7.1, 8.1), (10.25, 11.25), (12.6, 13.6)):
        pane(o, "front", 0.75, a, b, 1.35, 2.95, casing="#f6f4ee", wide=0.14, transom=0.65)
        o.box("front", 0.75, a - 0.22, b + 0.22, 0, 0.1, 3.05, 3.15, "#f6f4ee")
    for t in (1.9, 5.2, 7.6, 11.9):
        skylight(o, "front", 0.75, t, 2.0, 3.1, 3.95, 0.98, half=0.45)
    for t in (4.6, 8.6, 12.4):
        skylight(o, "back", 11.35, t, 2.0, 3.1, 3.95, 0.98, half=0.4)
    o.box("front", 0.75, -0.2, 14.9, 0, 0.12, 3.35, 3.55, "#dccd9f")
    _arched(o, "right", 14.9, 2.9, 3.6, 4.4, 5.5)
    _arched(o, "right", 14.9, 8.5, 9.2, 4.4, 5.5)
    pane(o, "right", 14.9, 5.3, 6.7, 4.4, 5.8)
    for d in (3.0, 7.6):
        pane(o, "left", -0.2, d, d + 1.1, 1.35, 2.95, casing="#f6f4ee", wide=0.14)
        pane(o, "right", 14.9, d, d + 1.1, 1.35, 2.95, casing="#f6f4ee", wide=0.14)
    pane(o, "left", -0.2, 5.4, 6.6, 4.5, 5.8)
    for a in (2.0, 5.4, 8.6):
        pane(o, "back", 11.35, a, a + 1.1, 1.35, 2.95, casing="#f6f4ee", wide=0.14)
    leaf(o, "back", 11.35, 12.9, 1.1, 0.6, 2.8, "#5d4436", steps=3)
    _gablet(o, 11.8, 14.0, 11.35, 13.0, 2.9, 3.0, 3.7, cream, sheet, back=True)
    for t in (12.0, 13.8):
        o.block(t - 0.08, t + 0.08, 12.75, 12.9, 0, 2.95, "#f6f4ee")
    stack(o, 5.1, 5.9, 8.8, 10.2, (0.65, 0.65), "#b0604a")
    stack(o, 9.7, 5.9, 8.9, 10.3, (0.95, 0.6), "#b0604a")
    o.text("front", 0.75, 0.75, 2.75, 0.28, "2", "#5a4a3a", out=0.05, bold=2)
    add(o, 245895955, "Dom z półszczytami, ul. Sienkiewicza 2 (róg Kilińskiego)", [22.9839983, 53.8454098], [[-0.2, 14.9, 0.75, 11.35]],
        dict(wall=cream, roof=sheet, plinth="#b9a887"),
        "15.1 x 10.6 m, eaves about 3.95 m, ridge 9.15 m along the street with small hips cutting off both gables.",
        "a long low corner house in pale cream plaster with white-framed tall windows, a steep green tile-patterned roof with clipped gables, four roof windows to the street and two red brick chimneys; a clipped hedge hides the wall below the sills. "
        "Seen: the front and the upper part of the right gable with its arched window. The left side towards ul. Kilińskiego, the rest of the right gable and the rear are estimates; the small porch at the rear corner is known from the orthophoto.",
        old + ": the long low body and the clipped gables; a roof of this length stood here on 30 October 1944. Everything visible is renewed.")

    # --- 6, deep in its plot
    o = _School(h)
    board = "#c08c50"
    o.body(0, 14.3, 2.1, 7.8, 3.75, plinth_m=0.2, pattern="timber")
    slope(o, -0.2, 14.5, 1.8, 7.8, 3.75, 4.5, board, "#a3b0ba", floor=3.6)
    for a, b, low, high in ((1.2, 2.5, 0.95, 2.2), (4.2, 5.4, 0.95, 2.2), (6.5, 7.6, 0.95, 2.2), (12.1, 13.1, 0.95, 2.2), (7.7, 8.5, 2.8, 3.1), (10.3, 11.1, 2.8, 3.1)):
        pane(o, "front", 2.1, a, b, low, high)
    pane(o, "front", 2.1, 9.0, 10.2, 0.75, 2.2)
    slope(o, 7.7, 12.2, 0.1, 2.1, 2.45, 2.75, board, "#4d4a4a")
    for t in (7.9, 11.0, 12.0):
        o.block(t - 0.06, t + 0.06, 0.2, 0.32, 0, 2.5, "#5b4636")
    o.block(10.6, 12.0, 1.0, 2.1, 0, 1.0, board)
    stack(o, 10.4, 6.3, 4.2, 6.3, (0.6, 0.6), "#a09c92")
    add(o, 245895963, "Dom w ogrodzie, ul. Sienkiewicza 6", [22.9845099, 53.8451625], [[0, 14.3, 2.1, 7.8]],
        dict(wall=board, roof="#a3b0ba", plinth="#8d877c"),
        "14.3 x 5.7 m, a single slope from 3.75 m at the front to 4.5 m at the back, a porch 2 m deep.",
        "a low flat house 40 m behind the street at the end of a long garden, clad in honey-coloured boards, with a pale sheet-metal roof, a dark porch roof on posts and a whitewashed chimney. Seen: the right half of the front, over the garden, from the street. "
        "The left half stands behind shrubs and is an estimate; sides and rear touch other buildings.",
        new + ", a converted outbuilding by its looks.")

    # --- 8
    o = _School(h)
    logs, slate = "#8a4035", "#4c5459"
    o.body(0, 12.7, 0.5, 10.3, 3.65, plinth_m=0.3, pattern="timber")
    o.roof("gable", "parallel", (0, 12.7, 0.5, 10.3), 3.65, 8.25, 0.4, color=slate, gable=logs, pattern="timber", verge_m=0.25)
    _gablet(o, 3.6, 8.0, 0.5, 5.2, 3.4, 5.95, 8.1, logs, slate, 0.4, pattern="timber")
    for a, b, low, high, n in ((1.35, 2.05, 1.25, 2.7, 1), (5.1, 6.5, 3.8, 5.55, 2), (5.4, 6.25, 2.2, 2.7, 1), (10.35, 11.05, 1.25, 2.7, 1)):
        pane(o, "front", 0.5, a, b, low, high, panes=n, casing=slate, wide=0.16)
        o.box("front", 0.5, a - 0.3, b + 0.3, 0, 0.09, high + 0.16, high + 0.26, slate)
    for t in (5.3, 6.6):                                                            # bare brackets of a balcony never built
        for k in range(4):
            o.block(t - 0.03, t + 0.03, 0.5 - 0.12 * (k + 1), 0.5 - 0.12 * k, 3.15 + 0.12 * k, 3.27 + 0.12 * k, "#7a3a30")
        o.block(t - 0.03, t + 0.03, 0.0, 0.5, 3.6, 3.66, "#7a3a30")
    for t, a, b in ((0.07, 0.4, 3.6), (12.63, 0.4, 3.6), (3.67, 3.9, 5.9), (7.93, 3.9, 5.9)):
        o.box("front", 0.5, t - 0.07, t + 0.07, 0, 0.08, a, b, slate)
    skylight(o, "front", 0.5, 10.3, 1.7, 2.8, 3.65, 0.94)
    skylight(o, "back", 10.3, 4.2, 2.4, 3.5, 3.65, 0.94)
    skylight(o, "back", 10.3, 9.2, 2.4, 3.5, 3.65, 0.94)
    o.field("right", 0.5, 10.3, 0.2, 3.6, "#b9b7b1", lift=0.03)
    for d, low, high in ((2.2, 1.25, 2.6), (6.4, 1.25, 2.6), (3.0, 4.6, 5.9), (6.0, 4.6, 5.9)):
        pane(o, "left", 0, d, d + 1.1, low, high, casing=slate, wide=0.14)
    for a in (1.6, 5.4, 9.2):
        pane(o, "back", 10.3, a, a + 1.6, 1.0, 2.7, casing=slate, wide=0.14)
    stack(o, 3.4, 5.6, 7.9, 9.1, (0.45, 0.45), "#55595c")
    add(o, 245895964, "Dom z czerwonych bali, ul. Sienkiewicza 8", [22.9847491, 53.8450468], [[0, 12.7, 0.5, 10.3]],
        dict(wall=logs, roof=slate, plinth="#56595b", sheet=slate),
        "12.7 x 9.8 m (1.5 m deeper than the map), eaves 3.65 m, ridge 8.25 m along the street, a front gable 4.4 m wide with its ridge at 8.1 m.",
        "a low house clad in rounded red-brown boards with graphite window frames and corner posts, a graphite tile-patterned roof, a wide gable flush with the front and two bare brackets under its window. The right wall towards no. 10 is bare white block. "
        "Seen: the front. The left gable was seen at a slant; its windows and the whole rear are estimates.",
        "a low body of old proportions; the cladding, the gable and the roof are recent. On the aerial photograph of 30 October 1944 no roof stands here, so the house was probably built or put up again after the war.")

    # --- 10
    o = _School(h)
    siding, rust, dark = "#cfcdc8", "#7a4a45", "#4a3634"
    o.body(0.4, 14.7, 1.3, 10.8, 6.35, plinth_m=0.1, pattern="timber")
    o.body(0.4, 14.7, 0.5, 1.3, 4.0, plinth_m=0.3, pattern="timber")
    o.body(4.25, 10.5, 0.5, 1.3, 6.4, plinth_m=0.3, pattern="timber")
    o.roof("half_hip", "parallel", (0.4, 14.7, 1.3, 10.8), 6.35, 10.1, 0.35, color=rust, gable=siding, pattern="timber", hip_from=0.65, verge_m=0.3)
    slope(o, 4.1, 10.65, 0.2, 4.4, 6.35, 8.85, siding, rust, floor=6.2)
    for a, b in ((0.2, 4.3), (10.45, 14.9)):
        lean(o, "front", 1.3, 0.45, a, b, 4.85, 4.05, rust, 0.25)
        o.box("front", 0.5, a, b, 0.2, 0.32, 3.72, 3.82, "#7f8a8c")
    for a, b in ((1.55, 2.9), (12.15, 13.45)):
        pane(o, "front", 0.5, a, b, 1.35, 2.85, casing="#6b4340", wide=0.09)
    for a, b in ((4.95, 5.8), (9.1, 9.95)):
        pane(o, "front", 0.5, a, b, 1.25, 2.85, casing="#6b4340", wide=0.09, panes=1)
    pane(o, "front", 0.5, 5.4, 6.3, 4.7, 6.05, dark, casing=dark, wide=0.06, transom=0.5)
    for a, b in ((7.1, 7.85), (8.8, 9.65)):
        pane(o, "front", 0.5, a, b, 4.75, 6.05, casing=dark, wide=0.08, panes=1)
    for a, b in ((1.95, 3.5), (11.5, 12.95)):
        pane(o, "front", 1.3, a, b, 5.0, 6.25, dark, panes=3, casing=dark, wide=0.06, transom=0.5)
    o.box("front", 0.5, 4.25, 10.5, 0, 0.04, 4.02, 4.08, "#8b5a52")
    for t in (4.3, 10.45):
        o.box("front", 0.5, t - 0.05, t + 0.05, 0, 0.12, 3.9, 6.4, "#7f8a8c")
    for t in (0.45, 14.65):
        o.box("front", 0.5, t - 0.05, t + 0.05, 0, 0.12, 0.1, 3.8, "#7f8a8c")
    for side, line in (("left", 0.4), ("right", 14.7)):
        pane(o, side, line, 3.4, 4.2, 4.8, 6.0, dark, 1)
        pane(o, side, line, 4.6, 5.5, 1.4, 2.8, casing="#6b4340", wide=0.09)
        pane(o, side, line, 7.2, 8.1, 4.8, 6.0, dark)
    for a in (1.8, 11.2):
        for low in (1.4, 4.7):
            pane(o, "back", 10.8, a, a + 1.2, low, low + 1.35)
    o.block(5.6, 9.1, 10.8, 13.2, 0, 3.5, siding, rust)
    slope(o, 5.4, 9.3, 13.4, 10.8, 3.45, 3.95, siding, rust)
    stack(o, 5.1, 6.1, 9.6, 11.0, (0.75, 0.6), "#a7614b")
    stack(o, 10.1, 6.1, 9.6, 11.0, (0.65, 0.6), "#a7614b")
    o.text("front", 0.5, 14.15, 2.5, 0.22, "10", "#4c4440", out=0.06, bold=2)
    add(o, 245895959, "Dom z piętrowym ryzalitem, ul. Sienkiewicza 10", [22.9849064, 53.8449708], [[0.4, 14.7, 0.5, 10.8]],
        dict(wall=siding, roof=rust, plinth="#8f8a84", sheet=rust),
        "14.3 x 10.3 m, upper eaves 6.35 m, ridge 10.1 m along the street, a middle part 6.2 m wide flush with the ground floor and narrow sheet roofs at 4 to 4.9 m on both sides of it.",
        "a symmetrical two-storey house covered with pale grey siding: the upper floor steps back on both sides of a tall middle part, rust-red seamed sheet, four windows below and five above, two brick chimneys. "
        "Seen: the front and the right side at a slant. The left side and the rear are estimates.",
        "the symmetrical body with the raised middle and the six-pane windows look like a wooden house of the 1930s to 50s under the siding. On the aerial photograph of 30 October 1944 no roof stands here, so the house was probably built or put up again after the war.")

    # --- 12
    o = _School(h)
    ochre, umber, tin = "#b98f37", "#573029", "#a9b6bf"
    o.body(0, 3.3, 0, 8.2, 3.3, plinth_m=0.3, color=ochre, pattern="timber")
    o.body(3.3, 12.4, 0, 8.2, 3.3, plinth_m=0.3, color=umber, pattern="timber")
    o.roof("gable", "parallel", (0, 3.3, 0, 8.2), 3.3, 6.95, 0.35, color=tin, gable=ochre, pattern="timber", verge_m=[0.25, 0])
    o.roof("gable", "parallel", (3.3, 12.4, 0, 8.2), 3.3, 6.95, 0.35, color=tin, gable=umber, pattern="timber", verge_m=[0, 0.25])
    for a, b in ((0.85, 1.8), (2.1, 3.0)):
        pane(o, "front", 0, a, b, 1.3, 2.6, casing="#6a4026", wide=0.08)
    o.block(3.3, 6.4, -1.5, 0, -0.3, 2.55, umber)
    o.j.blocks[-1]["pattern"] = "timber"
    o.box("front", -1.5, 3.3, 6.4, 0, 0.04, 0.3, 1.5, "#4d2a24", pattern="timber_upright")
    slope(o, 3.1, 6.6, -1.75, 0.1, 2.55, 3.35, umber, tin)
    pane(o, "front", -1.5, 4.1, 5.6, 1.95, 2.6)
    leaf(o, "front", 0, 6.9, 0.85, 0.45, 2.5, "#4a2320", "#4a2320", steps=2)
    for a, b in ((7.55, 8.25), (9.15, 9.95), (10.65, 11.45)):
        pane(o, "front", 0, a, b, 1.4, 2.85, casing="#322a29", wide=0.14)
    o.box("front", 0, 12.2, 12.4, 0, 0.05, 0.3, 3.2, "#3f2320")
    pane(o, "left", 0, 3.35, 4.25, 4.2, 5.2)
    pane(o, "right", 12.4, 3.7, 4.4, 4.4, 5.2, panes=1)
    for d in (2.45, 5.8):
        o.box("right", 12.4, d - 0.16, d + 0.16, 0, 0.04, 4.65, 4.95, "#d8cdb4")
    for d in (2.0, 5.2):
        pane(o, "left", 0, d, d + 1.0, 1.3, 2.6, casing="#6a4026", wide=0.08)
    o.block(3.3, 7.7, 8.2, 12.4, -0.3, 2.55, umber, tin)
    slope(o, 3.1, 7.9, 12.6, 8.2, 2.5, 3.0, umber, tin)
    pane(o, "back", 12.4, 5.0, 6.2, 1.1, 2.2)
    pane(o, "back", 8.2, 9.0, 10.1, 1.3, 2.7)
    pane(o, "back", 8.2, 1.2, 2.2, 1.3, 2.7)
    stack(o, 4.2, 4.1, 6.4, 8.0, (1.0, 0.6), "#a7664b")
    add(o, 245895958, "Dom drewniany w dwóch kolorach, ul. Sienkiewicza 12", [22.9851373, 53.8448592], [[0, 12.4, 0, 8.2]],
        dict(wall=umber, roof=tin, plinth="#6f665c", sheet=tin),
        "12.4 x 8.2 m, eaves 3.3 m, ridge 6.95 m along the street, a porch standing 1.5 m before the front and a low addition at the rear.",
        "a low wooden house painted in two colours by its two households: ochre yellow on the left, dark brown on the right, silver sheet roof, a closed porch in the middle with a low wide window, window casings, a brick chimney. "
        "Seen: the front between street trees and both gables. The exact place of the colour change behind a tree, the windows of the left side below the gable and the rear are estimates.",
        old + ": boarded timber walls, low eaves, a porch in the middle of the front; a roof of this length stood here on 30 October 1944.")

    # --- 14
    o = _School(h)
    white, brick, sand, tile, red = "#e9e8e6", "#a5503c", "#dcbf90", "#64413d", "#96432f"
    o.body(-1.75, 10.05, 0, 12.2, 10.2)
    o.roof("gable", "parallel", (-1.75, 10.05, 0, 12.2), 10.2, 13.9, 0.45, color=tile, gable=white, verge_m=0.4)
    for a, b in ((-1.75, 2.95), (5.75, 10.05)):
        o.body(a, b, -1.0, 0, 9.8)
        _gablet(o, a, b, -1.0, 5.5, 9.6, 9.8, 12.7, white, tile, 0.5)
        _gablet(o, a, b, 7.0, 13.3, 9.0, 9.8, 12.7, white, tile, 0.5, back=True)
        o.field("front", a, b, 0, 3.0, brick, pattern="brick")
        o.box("front", -1.0, a, b, 0, 0.07, 3.05, 3.2, "#d5d3cf")
        c = (a + b) / 2
        _arched(o, "front", -1.0, c - 0.8, c + 0.8, 9.55, 10.9, red, rise=0.8)
        for low in (3.3, 7.0):
            pane(o, "front", -1.0, c - 0.85, c + 0.85, low, low + 1.35, red)
        for t in (a + 0.06, b - 0.06):
            o.box("front", -1.0, t - 0.05, t + 0.05, 0, 0.1, 0.2, 9.5, "#4a3a36")
    o.field("front", 2.95, 5.75, 0, 10.2, sand)
    o.box("front", -1.0, -0.6, 1.8, 0, 0.12, 0.05, 2.45, "#5c6064")                 # garage door in the left bay
    _arched(o, "front", 0, 3.8, 4.9, 3.9, 8.3, red, rise=0.55, beam=(5.0, 6.3))
    leaf(o, "front", 0, 4.4, 1.3, 1.2, 3.4, red, red)
    o.block(3.4, 5.6, -1.9, 0, -0.3, 1.2, "#b7b3ac", "#a9a59e")
    for k in range(6):
        o.block(3.6, 5.4, -1.9 - 0.35 * (k + 1), -1.9 - 0.35 * k, -0.3, 1.2 - 0.19 * (k + 1), "#b7b3ac")
    for side, line in (("left", -1.75), ("right", 10.05)):
        o.field(side, 0, 12.2, 0, 3.0, brick, pattern="brick")
        for d in (2.0, 5.6, 9.2):
            for low in (3.5, 7.0) if d != 5.6 else (3.5, 7.0, 10.5):
                pane(o, side, line, d, d + 1.2, low, low + 1.35, red)
    for a in (0.0, 4.0, 7.0):
        for low in (3.5, 7.0):
            pane(o, "back", 12.2 if a == 4.0 else 13.3, a, a + 1.5, low, low + 1.35, red)
    skylight(o, "front", 0, 4.4, 2.2, 3.2, 10.2, 0.6)
    stack(o, 5.2, 7.8, 12.6, 14.4, (1.2, 0.5), "#a3604d")
    stack(o, 9.2, 8.4, 12.4, 14.2, (1.2, 0.5), "#a3604d")
    add(o, 245895969, "Kamienica z dwoma szczytami, ul. Sienkiewicza 14", [22.9853627, 53.8447502], [[-1.75, 10.05, -1.0, 13.3]],
        dict(wall=white, roof=tile, plinth=brick, frame=red, sheet="#5b5350"),
        "11.8 x 14.3 m, standing 1.8 m further left than the map shows, eaves 9.8-10.2 m, main ridge 13.9 m along the street, two front and two rear gables with ridges at 12.7 m.",
        "a tall white guest house with twin steep gables, half-round attic windows with red-brown frames, brick-faced ground floor with a garage on the left, and between the gables a sand-coloured recess with one very tall arched staircase window above a red panelled door and broad steps. "
        "Seen: the front and a part of the left side. The side windows, the rear and the ground floor behind the bushes on the right are estimates. The board at the fence is left out on purpose.",
        new + ", about 1990-2010.")

    # --- 16
    o = _School(h)
    plaster, slate = "#dfe0e0", "#4d5964"
    o.body(-0.8, 10.8, 1.8, 26.6, 3.35, plinth_m=0.3)
    o.roof("hip", "perpendicular", (-0.8, 10.8, 1.8, 26.6), 3.4, 6.4, 0.45, color=slate)
    o.body(-1.9, 2.0, 15.4, 19.6, 3.8)
    o.roof("gable", "parallel", (-1.9, 4.0, 15.4, 19.6), 3.8, 5.2, 0.35, color=slate, gable=plaster, verge_m=[0.3, 0])
    o.block(4.0, 11.5, -0.1, 1.9, 0, 3.0, plaster, "#8d9398")
    o.block(3.95, 11.55, -0.15, 1.9, 3.0, 3.08, "#6a7075")
    o.box("front", -0.1, 5.85, 10.6, 0, 0.05, 0.05, 2.25, "#7d4128", pattern="timber")
    for t in (4.85, 11.05):
        o.box("front", -0.1, t - 0.06, t + 0.06, 0, 0.12, 2.0, 2.35, "#2f3336")
    leaf(o, "front", 1.8, 3.3, 1.0, 0.15, 2.4, "#7d4128", "#4b4f52")
    pane(o, "front", 1.8, 0.4, 2.0, 0.7, 2.4, "#4b4f52")
    _panels(o, 2.9, 7.1, 2.7, 5.0, 3.4, 1.8, 0.51)
    n = 8
    for k in range(n):                                                              # panels on the long right-hand slope
        a, b = 6.4 + 3.2 * k / n, 6.4 + 3.2 * (k + 1) / n
        y = 3.4 + 0.517 * (10.8 - a) + 0.07
        o.block(a, b, 7.6, 14.2, y - 0.3, y, "#39434f", "#8f9aa5")
    for d in (4.5, 9.0, 13.5, 18.0, 22.5):
        pane(o, "right", 10.8, d, d + 1.4, 0.9, 2.4, "#4b4f52")
        if not 14 < d < 20:
            pane(o, "left", -0.8, d, d + 1.8, 0.4, 2.4, "#4b4f52")
    pane(o, "back", 26.6, 1.0, 4.0, 0.2, 2.4, "#4b4f52", 3)
    pane(o, "back", 26.6, 6.5, 8.5, 0.7, 2.4, "#4b4f52")
    stack(o, 5.2, 8.5, 5.9, 7.4, (0.7, 0.7), "#5b5552")
    stack(o, 8.0, 20.0, 4.6, 7.2, (0.5, 1.0), "#5b5552")
    add(o, 245895961, "Dom parterowy z garażem, ul. Sienkiewicza 16", [22.9857905, 53.8445434], [[-0.8, 10.8, 1.8, 26.6], [4.0, 11.5, -0.1, 1.9]],
        dict(wall=plaster, roof=slate, plinth="#777b7e", sheet=slate),
        "11.6 x 24.8 m across the depth of the plot, eaves 3.4 m, a hipped roof with its ridge at 6.4 m, a flat-roofed garage block 7.5 m wide before the front.",
        "a long new bungalow with its narrow side to the street: a smooth light grey garage block with one wide wood-coloured door between two small lamps, a low dark blue-grey hipped roof with solar panels. "
        "Seen: the front, partly behind shrubs. The long sides and the rear are estimates.",
        "built after about 2005.")

    # --- 18
    o = _School(h)
    terra, sage, straw, tile = "#b4694c", "#bdc79c", "#e0cb8c", "#8d4d45"
    o.body(0, 6.5, 0.2, 9.9, 4.05, plinth_m=0.4, color=straw)
    o.body(6.5, 13.9, 0.2, 9.9, 4.05, plinth_m=0.4, color=sage)
    o.roof("gable", "parallel", (0, 13.9, 0.2, 9.9), 4.05, 8.6, 0.4, color=tile, gable=sage, verge_m=0.25)
    slope(o, 4.25, 9.6, 0.6, 4.6, 6.6, 8.0, terra, tile, floor=3.9)
    slope(o, 4.1, 9.75, 0.0, 4.6, 6.45, 8.1, sage, tile)
    o.block(4.25, 9.6, 0.15, 0.6, 3.5, 6.45, terra)
    o.j.blocks[-1]["pattern"] = "brick"
    o.block(3.0, 9.4, -1.7, 0.2, -0.3, 3.5, terra, "#8c5a4a")
    o.j.blocks[-1]["pattern"] = "brick"
    o.block(2.85, 9.55, -1.85, 0.2, 3.5, 3.68, "#5e3a30", "#8c5a4a")
    o.rail("front", -1.7, 3.05, 9.35, 0, 3.68, "#6d3c30", 0.9, 1.3)
    for side, line in (("left", 3.05), ("right", 9.35)):
        o.rail(side, line, -1.65, 0.1, 0, 3.68, "#6d3c30", 0.9, 1.7)
    for k in range(40):
        t = 3.1 + 6.2 * k / 39
        o.block(t - 0.012, t + 0.012, -1.72, -1.69, 3.7, 4.55, "#6d3c30")
    for a, b, low, high in ((3.8, 4.9, 1.25, 2.75), (7.5, 8.6, 1.35, 2.75)):
        pane(o, "front", -1.7, a, b, low, high)
    pane(o, "front", 0.15, 6.7, 8.2, 3.75, 5.9, panes=3)
    pane(o, "front", 0.15, 4.8, 5.8, 4.3, 5.9)
    o.box("front", 0.15, 8.5, 9.1, 0, 0.35, 3.75, 4.35, "#d9d9d6")
    for a, b in ((1.7, 2.4), (9.75, 10.5), (11.6, 12.5)):
        pane(o, "front", 0.2, a, b, 1.55, 2.8)
    for side, line, t0, t1 in (("left", 3.0, 1.9, 3.0), ("right", 9.4, 9.4, 10.6)):
        leaf(o, side, line, -0.75, 0.9, 0.3, 2.5, "#5a3327", "#e7e2d6", steps=1)
        slope(o, t0, t1, -1.6, 0.2, 2.75, 3.05, terra, "#7a4a3c", thick=0.06)
    for t in (2.95, 9.45, 0.1, 13.8):
        o.box("front", -1.7 if 2 < t < 10 else 0.2, t - 0.05, t + 0.05, 0, 0.1, 0.1, 3.5, "#5e3a30")
    _panels(o, 10.6, 13.6, 1.8, 4.6, 4.05, 0.2, 0.938)
    _panels(o, 5.2, 8.2, 0.9, 3.4, 6.42, 0.1, 0.355)
    pane(o, "left", 0, 4.3, 5.5, 4.9, 6.2)
    pane(o, "right", 13.9, 4.3, 5.5, 4.9, 6.2)
    for d in (2.0, 6.6):
        pane(o, "left", 0, d, d + 1.1, 1.5, 2.8)
    o.body(6.6, 9.5, 9.9, 15.0, 4.0, color=sage)
    o.roof("gable", "perpendicular", (6.6, 9.5, 9.0, 15.0), 4.0, 5.8, 0.25, color=tile, gable=sage, verge_m=[0, 0.3])
    _gablet(o, 4.2, 9.0, 5.5, 10.2, 4.0, 5.8, 7.4, sage, tile, 0.3, back=True)
    pane(o, "back", 10.2, 5.8, 7.4, 4.4, 5.8)
    for a in (1.6, 11.0):
        pane(o, "back", 9.9, a, a + 1.3, 1.5, 2.8)
    stack(o, 6.9, 5.2, 8.0, 9.8, (0.7, 0.6), "#a7614b")
    stack(o, 9.2, 5.2, 8.0, 10.0, (0.9, 0.8), "#4d4140")
    o.text("front", 0.2, 13.2, 3.0, 0.28, "18", "#4a3a30", out=0.05, bold=2)
    add(o, 245895269, "Dom dwurodzinny z gankiem i tarasem, ul. Sienkiewicza 18", [22.9859649, 53.8444591], [[0, 13.9, 0.2, 9.9], [3.0, 9.4, -1.7, 0.2], [6.6, 9.5, 9.9, 15.0]],
        dict(wall=sage, roof=tile, plinth="#7c6a55", sheet="#5e3a30"),
        "13.9 x 9.7 m, eaves 4.05 m, ridge 8.6 m along the street; a brick-tiled bay 6.4 m wide reaches 1.7 m towards the street, with a terrace and a box dormer above it.",
        "a low house for two households, pale yellow on the left and green on the right, joined by a bay of terracotta brick tiles with a brown-railed terrace on top and a tall dormer in the same tiles; a door under a small canopy at each side of the bay, a red-brown tile-patterned roof with solar panels. "
        "Seen: the front in pieces around a street tree and both gables at a slant. The windows of the gables and the rear are estimates; the rear wings are from the survey.",
        old + " for the low body with the steep roof, and a roof of this length stood here on 30 October 1944; the bay, the dormer and all surfaces are later.")

    # --- 18A
    o = _School(h)
    white, sheet, wood = "#ebebea", "#54705c", "#a5622f"
    o.body(0, 8.6, 0.6, 9.8, 4.4, plinth_m=0.55)
    o.roof("gable", "parallel", (0, 8.6, 0.6, 9.8), 4.4, 8.7, 0.6, color=sheet, gable=white, verge_m=0.45)
    _gablet(o, 1.3, 6.8, 0.6, 5.2, 4.0, 6.75, 8.5, white, sheet, 0.55)
    _gablet(o, 1.3, 6.8, 5.2, 10.6, 4.0, 6.6, 8.1, white, sheet, 0.35, back=True)
    o.body(0, 8.6, 9.8, 13.4, 3.7, plinth_m=0.3)
    slope(o, -0.2, 8.8, 13.7, 9.8, 3.9, 4.75, white, sheet, floor=3.6)
    for a, b, low, high in ((1.45, 2.95, 1.65, 3.3), (5.25, 6.75, 1.65, 3.3), (2.45, 3.65, 4.95, 6.35), (4.5, 5.7, 4.95, 6.35)):
        pane(o, "front", 0.6, a, b, low, high, wood)
        o.box("front", 0.6, a - 0.1, b + 0.1, 0, 0.15, low - 0.1, low, wood)
    o.box("front", 0.6, 3.95, 4.15, 0, 0.05, 7.6, 7.8, "#cfcfcc")
    for t in (0.0, 8.45):
        o.box("front", 0.6, t, t + 0.1, 0, 0.1, 0.1, 4.1, sheet)
    for side, line in (("left", 0), ("right", 8.6)):
        pane(o, side, line, 3.2, 4.5, 4.9, 6.2, wood)
        pane(o, side, line, 6.0, 7.2, 4.9, 6.2, wood)
    for d in (3.0, 7.0, 11.0):
        pane(o, "right", 8.6, d, d + 1.2, 1.65, 3.0, wood)
    leaf(o, "back", 13.4, 2.0, 1.0, 0.4, 2.5, wood, wood, steps=2)
    pane(o, "back", 13.4, 4.6, 6.4, 1.2, 2.7, wood)
    pane(o, "back", 10.6, 3.2, 4.9, 5.0, 6.4, wood)
    stack(o, 5.6, 5.6, 8.0, 9.3, (0.5, 0.5), "#6d7470")
    o.text("front", 0.6, 7.75, 3.45, 0.3, "18A", "#8b8b88", out=0.05, bold=2)
    add(o, 245895262, "Dom z gładkim szczytem, ul. Sienkiewicza 18A", [22.9861248, 53.8443818], [[0, 8.6, 0.6, 13.4]],
        dict(wall=white, roof=sheet, plinth="#9a9aa6", frame=wood, sheet=sheet),
        "8.6 x 9.2 m with a low part 3.6 m deep behind, eaves 4.4 m, ridge 8.7 m along the street, a front gable 5.5 m wide with its ridge at 8.5 m, the same at the rear.",
        "a small white house with a wide gable flush with the front, four large windows in orange-brown frames, a green seamed sheet roof with snow guards and a boarded underside, a grey plinth. Seen: the front and the blank left side. The right side and the rear are estimates.",
        "a low body with later gables and surfaces. On the aerial photograph of 30 October 1944 no roof stands here, so the house was probably built or put up again after the war.")

    # --- 20
    o = _School(h)
    stucco, mocha, slate = "#cbcccb", "#7a655b", "#53606c"
    o.body(0, 9.0, 0.4, 9.8, 7.95, plinth_m=1.3)
    o.roof("hip", "perpendicular", (0, 9.0, 0.4, 9.8), 7.95, 9.9, 0.75, color=slate)
    o.block(-0.75, 9.75, -0.35, 10.55, 7.55, 7.64, "#43484c")
    o.body(-0.3, 4.3, -1.0, 0.4, 4.05, plinth_m=1.3)
    o.block(-0.5, 4.55, -1.25, 0.4, 4.05, 4.25, "#43484c", "#777b7e")
    o.rail("front", -1.0, -0.2, 4.2, 0, 4.25, "#5d6266", 1.0, 1.1)
    for k in range(4):                                                              # crossed bars of the rail
        for p in range(8):
            t = -0.2 + 1.1 * (k + (p + 0.5) / 8)
            for y in (0.2 + 0.6 * p / 7, 0.8 - 0.6 * p / 7):
                o.block(t - 0.07, t + 0.07, -1.02, -0.98, 4.25 + y, 4.29 + y, "#5d6266")
    for a, b in ((0.55, 1.8), (2.15, 3.45)):
        pane(o, "front", -1.0, a, b, 2.2, 3.65)
    pane(o, "front", 0.4, 1.0, 2.15, 5.0, 6.25)
    pane(o, "front", 0.4, 2.45, 3.25, 4.3, 6.25, panes=1)
    pane(o, "front", 0.4, 5.7, 7.4, 5.0, 6.35)
    pane(o, "front", 0.4, 5.7, 7.4, 2.3, 3.6)
    for t in (2.45, 6.55):
        pane(o, "front", 0.4, t - 0.33, t + 0.33, 7.0, 7.35, panes=1)
    for d in (2.6, 5.4):
        for p in (0, 0.75):
            for low in (2.2, 5.0):
                pane(o, "right", 9.0, d + p, d + p + 0.45, low, low + 1.6, panes=1)
    for d in (2.6, 6.0):
        pane(o, "right", 9.0, d, d + 0.9, 0.35, 0.9)
        for low in (2.2, 5.0):
            pane(o, "left", 0, d, d + 1.2, low, low + 1.4)
    for a in (1.2, 5.6):
        for low in (2.2, 5.0):
            pane(o, "back", 9.8, a, a + 1.6, low, low + 1.4)
    o.box("front", 0.4, 8.75, 8.87, 0, 0.12, 0.2, 7.5, "#43484c")
    stack(o, 4.2, 6.8, 9.2, 11.0, (0.6, 1.0), "#8a817a")
    o.text("front", 0.4, 8.2, 3.6, 0.28, "20", "#4b4f52", out=0.05, bold=2)
    add(o, 245895258, "Dom z tarasem, ul. Sienkiewicza 20", [22.9863195, 53.8442877], [[0, 9.0, 0.4, 9.8], [-0.3, 4.3, -1.0, 0.4]],
        dict(wall=stucco, roof=slate, plinth=mocha, sheet="#43484c"),
        "9.0 x 9.4 m, eaves 7.6 m with a wide boarded overhang, a low hipped roof up to 9.9 m; a bay 4.6 m wide with a terrace stands 1.4 m before the front.",
        "a two-storey cube house in light grey stucco on a brown plinth: a closed bay on the left with a terrace and a patterned steel rail on top, white windows, two small attic windows under deep dark eaves. "
        "Seen: the front and the right side. The left side and the rear are estimates; the survey shows the roof running about 1.5 m further back than the map.",
        new + ", about the 1960s or 70s, insulated since.")

    # --- 22
    o = _School(h)
    plank, tile = "#4e342c", "#b1604a"
    o.body(0, 11.2, 0.2, 6.9, 3.2, plinth_m=0.1, pattern="timber_upright")
    o.roof("gable", "parallel", (0, 11.2, 0.2, 6.9), 3.2, 6.5, 0.4, color=tile, gable=plank, pattern="timber_upright", verge_m=0.4)
    for a, b in ((1.0, 1.75), (5.95, 6.75), (8.35, 9.2)):
        pane(o, "front", 0.2, a, b, 0.95, 2.1, casing="#7a4436", wide=0.09)
    leaf(o, "front", 0.2, 3.3, 0.85, 0.1, 2.25, "#5d646b", "#6d3a2e")
    for y in (0.5, 1.0, 1.5, 2.0):
        o.box("front", 0.2, 3.1, 3.5, 0.09, 0.12, y, y + 0.04, "#c9ccce")
    skylight(o, "front", 0.2, 7.25, 1.5, 2.5, 3.2, 0.985)
    skylight(o, "front", 0.2, 8.15, 1.5, 2.5, 3.2, 0.985)
    pane(o, "left", 0, 2.5, 3.9, 3.8, 5.3, casing="#7a4436", wide=0.1)
    o.box("left", 0, 0.2, 6.9, 0, 0.1, 3.1, 3.2, "#6b5a50")
    pane(o, "left", 0, 1.4, 2.2, 1.0, 2.3, casing="#7a4436", wide=0.09)
    pane(o, "left", 0, 4.8, 5.6, 1.0, 2.3, casing="#7a4436", wide=0.09)
    pane(o, "right", 11.2, 3.0, 4.2, 3.9, 5.1, casing="#7a4436", wide=0.1)
    o.block(1.7, 7.2, 6.9, 9.7, 0, 2.5, plank, tile)
    o.j.blocks[-1]["pattern"] = "timber_upright"
    slope(o, 1.5, 7.4, 9.95, 6.9, 2.5, 3.1, plank, tile)
    pane(o, "back", 9.7, 4.6, 5.9, 0.9, 2.1)
    leaf(o, "back", 9.7, 2.8, 0.9, 0.1, 2.1, "#5d4436")
    pane(o, "back", 6.9, 8.6, 9.8, 0.9, 2.1)
    stack(o, 5.2, 3.7, 6.0, 7.4, (0.6, 0.6), "#9a5846")
    add(o, 245895261, "Dom drewniany, ul. Sienkiewicza 22", [22.9865403, 53.8441809], [[0, 11.2, 0.2, 6.9]],
        dict(wall=plank, roof=tile, plinth="#6b635b", sheet="#5a382e"),
        "11.2 x 6.7 m, eaves 3.2 m, ridge 6.5 m along the street, a low lean-to 5.5 m wide behind.",
        "a small wooden house standing on the pavement, clad in dark brown upright boards, with a steep orange-red tile-patterned roof, small white windows in red-brown casings, a modern grey door and two roof windows. "
        "Seen: the front, its left end behind a street tree, and the left gable. The right gable and the rear are estimates.",
        old + ": very low and narrow, right on the building line, steep roof; roof, door and windows are new.")

    # --- 22A, behind
    o = _School(h)
    plaster, tile = "#e6dfcf", "#b8603f"
    o.body(6.4, 13.5, 4.8, 14.3, 5.2, plinth_m=0.4)
    o.body(-0.7, 6.4, 6.6, 14.3, 4.0, plinth_m=0.4)
    o.roof("gable", "parallel", (6.0, 13.5, 5.8, 14.2), 4.5, 8.0, 0.4, color=tile, gable=plaster, verge_m=0.3)
    o.roof("gable", "parallel", (-0.7, 6.2, 7.2, 14.6), 3.9, 6.8, 0.4, color=tile, gable=plaster, verge_m=0.3)
    slope(o, 7.3, 13.7, -0.2, 5.6, 2.35, 3.7, plaster, tile, floor=2.1)
    o.block(7.5, 13.5, 0, 5.6, 0, 2.2, plaster)
    _panels(o, 8.6, 12.4, 1.8, 4.4, 2.35, -0.2, 0.233)
    _gablet(o, 0.4, 3.4, 11.0, 15.0, 0, 5.0, 6.4, plaster, tile, back=True)
    _gablet(o, 9.0, 13.0, 10.5, 14.8, 4.0, 5.8, 7.5, plaster, tile, back=True)
    for t in (2.0, 4.4):
        skylight(o, "front", 7.2, t, 1.6, 2.6, 3.9, 0.78)
    for t in (8.0, 11.4):
        skylight(o, "front", 5.8, t, 1.4, 2.5, 4.5, 0.83)
    for a in (8.2, 10.8):
        pane(o, "front", 0, a, a + 1.5, 0.8, 1.95)
    for a in (0.8, 3.6):
        pane(o, "front", 6.6, a, a + 1.4, 1.0, 2.4)
    for a in (10.2, 1.2):
        pane(o, "back", 14.8 if a > 9 else 15.0, a, a + 1.5, 3.0 if a < 9 else 4.4, 4.3 if a < 9 else 5.7)
    stack(o, 9.8, 9.6, 7.4, 8.9, (0.9, 0.6), "#a7614b")
    add(o, 245948033, "Dom w głębi działki, ul. Sienkiewicza 22A", [22.9865070, 53.8441970], [[-0.7, 6.4, 6.6, 14.3], [6.4, 13.5, 5.6, 14.3], [7.5, 13.5, 0, 5.6]],
        dict(wall=plaster, roof=tile, plinth="#9c8f7c"),
        "about 14 x 14 m: a ridge 8.0 m high on the right, a lower one of 6.8 m on the left, a low wing 5.6 m deep towards the street with solar panels.",
        "a house 38 m behind the street, of which only the orange-red roofs show between trees. The roofs follow the survey and the orthophoto; the walls, their colour and every window are estimates.",
        "unknown; probably late 20th century by its roofs.")

    # --- 24
    o = _School(h)
    ivy, render, shingle, umber = "#4d6a35", "#8b8a84", "#8f9192", "#5a4440"
    o.body(0, 11.3, 0.1, 9.5, 2.9, color=ivy)
    o.body(11.3, 17.6, 0.1, 9.5, 2.87, color=ivy)
    o.body(12.8, 17.1, 9.5, 14.9, 4.1, color="#7d766b")
    o.roof("gable", "parallel", (0, 11.3, 0.1, 9.5), 2.9, 7.05, 0.35, color=shingle, gable=render, verge_m=[0.2, 0])
    o.roof("hip", "parallel", (8.1, 17.6, 0.1, 9.5), 2.87, 7.02, 0.35, color=umber)
    o.roof("gable", "perpendicular", (12.8, 17.1, 6.0, 14.9), 4.2, 6.55, 0.3, color=umber, gable="#7d766b", verge_m=[0, 0.3])
    for k in range(59):                                                             # creeper hanging over the eaves and climbing the left verge
        t = 0.15 + 0.3 * k
        top = 2.95 + 0.16 * sin(1.3 * t) + 0.12 * sin(3.1 * t + 1) + 0.07 * ((k * 5) % 3)
        o.block(t - 0.17, t + 0.17, -0.42 - 0.06 * ((k * 7) % 4), 0.15, 0.06 * ((k * 5) % 4), top, ("#4d6a35", "#557239", "#466130")[(k * 2) % 3], "#5c7a40")
    for k in range(20):
        o.block(-0.2 - 0.05 * (k % 3), 0.3, 0.1 + 0.2 * k, 0.32 + 0.2 * k, 1.2, 2.95 + 0.176 * k + 0.08 * (k % 2), ("#4d6a35", "#557239")[k % 2], "#5c7a40")
    pane(o, "right", 17.1, 11.0, 12.2, 1.2, 2.5)
    pane(o, "back", 9.5, 3.0, 4.2, 1.0, 2.2)
    pane(o, "back", 9.5, 7.5, 8.7, 1.0, 2.2)
    stack(o, 5.5, 5.0, 6.4, 8.0, (1.5, 0.6), "#8d7767")
    stack(o, 11.9, 4.6, 6.4, 8.2, (0.6, 0.6), "#8d6454")
    stack(o, 15.0, 10.5, 6.0, 7.4, (0.6, 0.6), "#a7614b")
    add(o, 245895266, "Dom obrośnięty winobluszczem, ul. Sienkiewicza 24", [22.9867644, 53.8440726], [[0, 17.6, 0.1, 9.5], [12.8, 17.1, 9.5, 14.9]],
        dict(wall=render, roof=shingle, plinth="#6f6b64"),
        "17.6 x 9.4 m, eaves about 2.9 m, ridge 7.05 m along the street, a rear wing 4.3 m wide with its ridge at 6.55 m.",
        "a long low house swallowed by creeper: the whole street wall is a green curtain, above it an old roof of grey diamond-shaped cement tiles on the left two thirds and dark brown seamed sheet on the right, hipped at the far end, with two worn chimneys. "
        "Seen: the roof and the green front, and the bare grey left gable. No window shows; those at the rear and all walls behind the leaves are estimates.",
        old + ": very low eaves, a steep roof with diamond tiles and the old building line; a roof with the same rear wing stood here on 30 October 1944. Apparently empty.")

    # --- 26
    o = _School(h)
    white, slate = "#eceef0", "#555c61"
    o.body(0, 11.6, 0.3, 9.4, 3.2, plinth_m=0.1, pattern="timber")
    o.roof("gable", "parallel", (0, 11.6, 0.3, 9.4), 3.2, 7.75, 0.4, color=slate, gable=white, pattern="timber", verge_m=0.3)
    for a, b in ((1.5, 2.35), (7.1, 7.95), (10.15, 11.0)):
        pane(o, "front", 0.3, a, b, 1.0, 2.45, casing=slate, wide=0.14)
    for a, b, low, high in ((3.35, 4.3, 4.1, 5.1), (5.45, 6.35, 4.1, 5.1), (2.2, 3.15, 1.0, 2.45), (6.55, 7.55, 1.0, 2.45)):
        pane(o, "right", 11.6, a, b, low, high, casing=slate, wide=0.1)
    for d in (2.5, 7.1):
        o.box("right", 11.6, d - 0.4, d + 0.4, 0, 0.04, 4.5, 4.95, "#d9dcde")
    for a, b, low, high in ((3.3, 4.3, 4.1, 5.1), (5.4, 6.4, 4.1, 5.1), (2.4, 3.4, 1.0, 2.45), (6.2, 7.2, 1.0, 2.45)):
        pane(o, "left", 0, a, b, low, high, casing=slate, wide=0.1)
    for t in (0.07, 11.53):
        o.box("front", 0.3, t - 0.06, t + 0.06, 0, 0.11, 0.1, 3.0, slate)
    o.block(0, 8.2, 9.4, 12.5, 0, 3.1, white, slate)
    o.j.blocks[-1]["pattern"] = "timber"
    slope(o, -0.2, 8.4, 12.75, 9.3, 3.1, 3.6, white, slate)
    for a in (1.2, 5.2):
        pane(o, "back", 12.5, a, a + 1.2, 1.0, 2.4, casing=slate, wide=0.1)
    leaf(o, "back", 9.4, 10.0, 0.95, 0.3, 2.4, "#e3e6e8", slate, steps=2)
    stack(o, 5.0, 4.9, 7.2, 8.9, (1.5, 0.6), "#5f6468")
    o.text("front", 0.3, 11.3, 2.75, 0.2, "26", "#2f4f86", out=0.06)
    add(o, 245895260, "Dom, ul. Sienkiewicza 26", [22.9870285, 53.8439421], [[0, 11.6, 0.3, 9.4]],
        dict(wall=white, roof=slate, plinth="#8b8f92", sheet=slate),
        "11.6 x 9.1 m, eaves 3.2 m, ridge 7.75 m along the street, a low part 3.1 m deep behind.",
        "a low house with its long side right on the pavement, covered with white horizontal siding, windows in dark grey casings, a steep grey sheet-metal roof with a wide grey chimney. Seen: the front and the right gable. The left gable behind trees and the rear are estimates.",
        old + ": a low broad house on the old building line, and a roof of this length stood here on 30 October 1944; siding, roof and windows are new.")

    # --- 28
    o = _School(h)
    white, slate, plinth = "#ededee", "#4f565a", "#77736f"
    o.body(0, 9.4, 0.5, 9.7, 4.0, plinth_m=1.0)
    o.roof("gable", "parallel", (0, 9.4, 0.5, 9.7), 4.0, 8.45, 0.55, color=slate, gable=white, verge_m=0.4)
    _gablet(o, 3.2, 6.0, 0.95, 4.6, 4.2, 5.95, 7.1, white, slate, 0.4)
    pane(o, "front", 0.95, 3.9, 5.3, 4.75, 5.85)
    for a, b in ((0.85, 2.05), (3.1, 4.3), (6.2, 7.4)):
        pane(o, "front", 0.5, a, b, 1.95, 3.2)
        o.box("front", 0.5, a - 0.08, b + 0.08, 0, 0.16, 1.85, 1.95, "#63686b")
    for side, line in (("left", 0), ("right", 9.4)):
        pane(o, side, line, 4.2, 5.6, 5.0, 6.3)
        pane(o, side, line, 2.4, 3.7, 1.95, 3.2)
        pane(o, side, line, 6.4, 7.7, 1.95, 3.2)
    _gablet(o, 3.2, 9.4, 8.0, 13.4, 0, 3.6, 5.05, white, slate, 0.3, back=True)
    pane(o, "back", 13.4, 4.4, 5.8, 1.4, 2.8)
    leaf(o, "back", 13.4, 7.6, 1.0, 0.6, 2.7, "#4b5053", steps=3)
    pane(o, "back", 9.7, 1.0, 2.2, 1.95, 3.2)
    o.box("front", 0.5, 0.0, 0.12, 0, 0.12, 0.2, 3.5, slate)
    stack(o, 5.4, 4.6, 8.0, 9.3, (0.55, 0.55), "#5a5f63")
    stack(o, 3.0, 6.1, 7.4, 9.5, (0.6, 0.6), "#5a5f63")
    o.text("front", 0.5, 0.35, 3.05, 0.26, "28", "#3f4346", out=0.05, bold=2)
    add(o, 245895271, "Dom, ul. Sienkiewicza 28 (przy rondzie)", [22.9872283, 53.8438294], [[0, 9.4, 0.5, 9.7]],
        dict(wall=white, roof=slate, plinth=plinth, sheet=slate),
        "9.4 x 9.2 m, eaves 4.0 m, ridge 8.45 m along the street, a small gabled dormer 2.8 m wide with its ridge at 7.1 m, a low rear wing.",
        "a smooth white house on a grey plinth with three windows to the street, a steep graphite seamed sheet roof and a small gabled dormer with one window, two dark chimneys. Seen: the front. Both gables and the rear are estimates.",
        "a low house with a steep roof, fully renewed. On the aerial photograph of 30 October 1944 no roof stands here, so the house was probably built or put up again after the war.")

    # --- 7A
    o = _School(h)
    cream, slate, grey, wood = "#e4dbb9", "#50575d", "#9aa4b8", "#3c302d"
    o.body(0, 9.4, 0, 12.3, 8.5, plinth_m=0.5)
    o.roof("gable", "parallel", (0, 9.4, 0, 12.3), 8.6, 11.0, 0.35, color=slate, gable=cream, verge_m=0.35)
    slope(o, -0.35, 9.75, -1.6, 0.1, 8.0, 8.62, cream, slate)
    o.block(-0.2, 9.6, -1.5, 0, 4.1, 4.3, "#8f9296", "#8f9296")
    o.rail("front", -1.5, -0.15, 9.55, 0, 4.3, "#4b4542", 1.0, 1.6)
    for k in range(64):
        t = -0.1 + 9.6 * k / 63
        o.block(t - 0.012, t + 0.012, -1.52, -1.49, 4.35, 5.25, "#4b4542")
    for t in (0.1, 3.1, 6.1, 9.2):
        o.block(t - 0.1, t + 0.1, -1.5, -1.3, 4.3, 7.95, wood)
        for k in range(4):
            for s in (-1, 1):
                o.block(*sorted((t + s * 0.1 * k, t + s * 0.1 * (k + 1))), -1.47, -1.33, 7.4 + 0.13 * k, 7.95, wood)
    o.block(4.3, 9.4, -1.5, 0, -0.3, 4.1, grey)
    for k in range(9):                                                              # bands of the faced ground floor
        o.block(4.28, 9.42, -1.52, 0, 0.35 + 0.42 * k, 0.39 + 0.42 * k, "#dfe3ea")
    pane(o, "front", -1.5, 7.2, 8.5, 2.2, 3.5)
    pane(o, "front", -1.5, 6.4, 7.8, 0.3, 0.85)
    for a, b in ((1.5, 3.6), (5.8, 7.9)):
        pane(o, "front", 0, a, b, 5.1, 6.5)
    for t in (2.0, 7.0):
        pane(o, "front", 0, t - 0.45, t + 0.45, 7.35, 7.7, panes=1)
    pane(o, "front", 0, 0.9, 2.5, 2.2, 3.6)
    leaf(o, "left", 4.3, -0.75, 0.95, 1.4, 3.5, wood, wood)
    o.block(2.9, 4.3, -1.5, 0, -0.3, 1.4, "#8f9296")
    flight(o, 0.9, 2.9, -1.5, -0.3, 0.0, 1.4, 7, "#8f9296")
    o.block(0, 6.0, 12.3, 14.8, 0, 7.6, cream, slate)
    slope(o, -0.2, 6.2, 15.0, 12.2, 7.9, 8.7, cream, slate, floor=7.5)
    for a in (1.0, 3.6):
        for low in (2.2, 5.0):
            pane(o, "back", 14.8, a, a + 1.5, low, low + 1.4)
    for d in (3.0, 8.0):
        for low in (2.2, 5.0):
            pane(o, "right", 9.4, d, d + 1.2, low, low + 1.4)
    for t in (4.0, 4.7, 5.4):
        stack(o, t, 4.4, 9.6, 11.2, (0.5, 0.5), "#8a817a")
    add(o, 245895960, "Dom z zadaszonym balkonem, ul. Sienkiewicza 7A", [22.9847345, 53.8450539], [[0, 9.4, 0, 12.3], [4.3, 9.4, -1.5, 0], [0, 6.0, 12.3, 14.8]],
        dict(wall=cream, roof=slate, plinth="#6f757c", sheet=slate),
        "9.4 x 12.3 m, eaves 8.6 m, a shallow ridge 11.0 m high along the street; the roof runs 1.6 m beyond the front over a balcony as wide as the house.",
        "a two-storey cream house whose roof reaches out on four brown timber posts with brackets over a balcony along the whole front; below it a closed part in blue-grey banded facing on the right and steps on the left, a shallow graphite roof. "
        "Trimmed spruces hide much of the ground floor. Seen: the front. The door and the steps are partly, the sides and the rear wholly an estimate; the rear part is from the survey.",
        new + ", about the 1970s or 80s, with a later roof.")

    # --- 9
    o = _School(h)
    terra, tile, dark = "#bd8c72", "#a3584f", "#5a4d55"
    o.body(0.4, 9.9, -0.9, 9.6, 8.05, plinth_m=1.35)
    o.roof("hip", "perpendicular", (0.4, 9.9, -0.9, 9.6), 8.1, 9.8, 0.3, color=tile)
    o.box("front", -0.9, 0.4, 9.9, 0, 0.2, 7.95, 8.12, "#4a4143")
    o.box("front", -0.9, 0.4, 4.1, 0, 0.04, 4.35, 4.45, "#e3ddd6")
    o.box("left", 0.4, -0.9, 9.6, 0, 0.04, 4.35, 4.45, "#e3ddd6")
    o.body(4.1, 10.2, -2.3, -0.9, 4.1, plinth_m=1.35)
    o.block(3.85, 10.4, -2.55, -0.9, 4.1, 4.32, "#4a3f40", "#8a7d78")
    o.rail("front", -2.3, 4.5, 10.1, 0, 4.32, "#6b3d33", 0.95, 1.4)
    for k in range(38):
        t = 4.55 + 5.5 * k / 37
        o.block(t - 0.012, t + 0.012, -2.32, -2.29, 4.35, 5.25, "#6b3d33")
    pane(o, "front", -0.9, 2.4, 3.8, 5.15, 6.65)
    pane(o, "front", -0.9, 2.45, 3.8, 2.3, 3.7)
    pane(o, "front", -0.9, 6.4, 8.6, 4.4, 6.65, panes=3)
    pane(o, "front", -2.3, 6.7, 8.8, 2.3, 3.8, panes=3)
    for a, b in ((6.8, 7.55), (7.9, 8.7)):
        pane(o, "front", -2.3, a, b, 0.6, 1.1)
    leaf(o, "left", 4.1, -1.6, 0.95, 1.4, 3.6, "#5a2c28", dark)
    o.block(3.0, 4.1, -2.2, -0.9, -0.3, 1.4, dark)
    flight(o, 1.5, 3.0, -2.2, -1.1, 0.0, 1.4, 7, dark)
    for k in range(7):
        t = 1.6 + 0.22 * k
        o.block(t - 0.015, t + 0.015, -2.2, -2.17, 0.2 * k, 0.2 * k + 1.0, "#4a3533")
    for d0, d1, low, high in ((1.1, 1.6, 6.9, 7.55), (3.9, 4.35, 6.9, 7.5), (3.4, 4.0, 4.95, 6.5), (5.2, 5.8, 2.1, 3.5), (3.3, 4.3, 2.1, 3.5), (1.7, 2.2, 2.4, 3.5), (3.6, 4.5, 0.4, 0.85), (1.1, 1.6, 0.4, 0.85)):
        pane(o, "left", 0.4, d0, d1, low, high, panes=1 if d1 - d0 < 0.8 else 2)
    for d in (2.0, 6.0):
        for low in (2.3, 5.2):
            pane(o, "right", 9.9, d, d + 1.2, low, low + 1.4)
    for a in (1.4, 6.2):
        for low in (2.3, 5.2):
            pane(o, "back", 9.6, a, a + 1.6, low, low + 1.4)
    stack(o, 3.1, 3.2, 9.0, 10.5, (0.9, 0.5), "#9a5846")
    stack(o, 6.0, 2.8, 9.0, 10.4, (0.5, 0.5), "#8a7d70")
    o.text("front", -2.3, 4.6, 3.5, 0.3, "9", "#4a3f40", out=0.05, bold=2)
    add(o, 245895962, "Dom z tarasem, ul. Sienkiewicza 9", [22.9848773, 53.8449848], [[0.4, 9.9, -0.9, 9.6], [4.1, 10.2, -2.3, -0.9]],
        dict(wall=terra, roof=tile, plinth=dark, sheet="#6b3d33"),
        "9.5 x 10.5 m (1 m nearer to the street than the map), eaves 8.1 m, a low hipped roof up to 9.8 m; a bay 6.1 m wide with a terrace stands 1.4 m before the front.",
        "a two-storey cube house in salmon-brown stucco with a thin white band, on a dark plinth; on the right a bay with a wide window and a terrace with a brown rail, side steps up to a dark red door, a low red sheet roof worn pale. "
        "Seen: the front and the left side. The right side and the rear are estimates.",
        new + ", about the 1960s or 70s.")

    # --- 11
    o = _School(h)
    siding, olive, brown = "#e3e7ee", "#6c685b", "#5d3d38"
    o.body(0.7, 9.6, -0.9, 7.1, 7.6, plinth_m=1.1, pattern="timber")
    o.roof("hip", "parallel", (0.7, 9.6, -0.9, 7.1), 7.65, 9.15, 0.35, color=olive)
    o.body(0.7, 5.6, -2.3, -0.9, 3.75, plinth_m=1.1, pattern="timber")
    o.block(0.5, 5.95, -2.55, -0.9, 3.75, 3.95, brown, "#8a8580")
    o.rail("front", -2.3, 0.75, 5.75, 0, 3.95, "#4b3a37", 0.95, 1.0)
    for k in range(34):
        t = 0.8 + 4.9 * k / 33
        o.block(t - 0.012, t + 0.012, -2.36 - 0.05 * (k % 2), -2.28, 3.98, 4.85, "#4b3a37")
    o.field("front", 0.95, 4.9, 3.95, 7.0, "#b9bfc9", lift=0.025)
    pane(o, "front", -0.9, 2.3, 4.6, 4.1, 6.1, panes=3, casing=brown, wide=0.1)
    pane(o, "front", -0.9, 6.4, 7.6, 4.7, 6.2)
    pane(o, "front", -0.9, 6.4, 7.6, 1.95, 3.4)
    for a, low, high in ((6.0, 4.7, 6.2), (6.0, 1.95, 3.4)):
        o.box("front", -0.9, a, a + 0.38, 0, 0.07, low - 0.05, high + 0.05, brown)
    pane(o, "front", -2.3, 1.7, 3.5, 1.7, 3.2, panes=3)
    for a, b in ((1.35, 1.68), (3.52, 3.85)):
        o.box("front", -2.3, a, b, 0, 0.07, 1.65, 3.25, brown)
    leaf(o, "right", 5.6, -1.6, 0.95, 1.2, 3.3, "#dfe3e6", brown)
    o.block(5.6, 6.8, -2.2, -0.9, -0.3, 1.2, "#8c8782")
    flight(o, 8.2, 6.8, -2.2, -1.1, 0.0, 1.2, 6, "#8c8782")
    for d0, d1, low, high in ((5.0, 5.6, 5.0, 6.6), (2.2, 3.4, 2.0, 3.45), (6.2, 6.7, 2.5, 3.5), (2.2, 2.6, 7.0, 7.4), (6.2, 6.6, 7.0, 7.4)):
        pane(o, "right", 9.6, d0, d1, low, high, panes=1 if d1 - d0 < 0.8 else 2)
        o.box("right", 9.6, d0 - 0.3, d0 - 0.04, 0, 0.06, low, high, brown)
    for d in (1.6, 4.6):
        for low in (2.0, 4.8):
            pane(o, "left", 0.7, d, d + 1.2, low, low + 1.4)
    for k in range(9):                                                              # half-round bay at the rear
        t = 3.3 + 0.5 * k
        o.block(t, t + 0.5, 7.1, 7.1 + 2.3 * sin(pi * (k + 0.5) / 9), 0, 4.0, siding, "#cbb9a6")
    pane(o, "back", 7.1, 5.0, 6.8, 4.1, 6.2, panes=3)
    stack(o, 8.2, 3.2, 8.0, 9.7, (0.8, 0.55), "#6b4b40")
    stack(o, 5.0, 4.6, 8.4, 9.8, (0.6, 0.6), "#6f665c")
    add(o, 245895967, "Dom, ul. Sienkiewicza 11", [22.9850903, 53.8448819], [[0.7, 9.6, -0.9, 7.1], [0.7, 5.6, -2.3, -0.9]],
        dict(wall=siding, roof=olive, plinth=brown, sheet="#4b3a37"),
        "8.9 x 8.0 m (1 m nearer to the street than the map), eaves 7.65 m, a low hipped roof up to 9.15 m; a bay 4.9 m wide stands 1.4 m before the front with a balcony on top, a half-round bay at the rear.",
        "a two-storey cube house covered with white siding on a brown plinth, with dark brown boards beside the windows like shutters, a balcony with a curly rail above the bay, steps to a door in its side, an olive-brown sheet roof. "
        "Seen: the right half of the front and the right side; a street tree hides the rest. The window of the bay, the left side and the rear are estimates.",
        new + ", about the 1960s or 70s.")

    # --- 13 and 15, a pair
    def loggia(o, a, b, back, door, small, rail, tiles=None):
        """Two recessed storeys between a thin end wall and the middle of the house."""
        o.box("front", 0.6, a, b, 0, 1.15, 3.7, 3.9, "#d8d6d0")
        o.box("front", 0.6, a, b, 0, 1.1, 6.85, 7.5, back)
        o.block(a, b, -0.55, 0.6, -0.3, 1.0, "#9d9a94", "#8f8c86")
        for y in (1.0, 3.9):
            o.rail("front", -0.5, a, b, 0, y, rail, 0.95, 1.5)
            for k in range(20):
                t = a + (b - a) * (k + 0.5) / 20
                o.block(t - 0.012, t + 0.012, -0.51, -0.48, y, y + 0.9, rail)
        if tiles:
            o.box("front", 0.6, a, b, 0, 0.04, 1.0, 3.7, tiles, pattern="brick")
        leaf(o, "front", 0.6, door, 0.85, 1.0, 3.1, "#e6e7e6")
        leaf(o, "front", 0.6, door, 0.85, 3.9, 6.0, "#e6e7e6")
        o.box("front", 0.6, door - 0.25, door + 0.25, 0.1, 0.12, 4.5, 5.8, "#4a555b")
        pane(o, "front", 0.6, *small, 2.6, 3.3)

    o = _School(h)
    ochre, moss, zinc, rail = "#c3a04f", "#b4bb8f", "#a3a8ab", "#7c4a40"
    o.body(0, 9.7, -0.6, 8.6, 7.5, plinth_m=1.0)
    _pair(o, 0, 9.7, -0.6, 8.6, 7.5, 9.1, zinc, "right")
    loggia(o, 5.1, 9.4, ochre, 8.6, (6.2, 7.6), rail, "#8c4038")
    o.box("front", 0.6, 5.1, 9.4, 0, 0.03, 3.9, 6.85, moss)
    for low in (1.75, 4.85):
        pane(o, "front", -0.6, 1.35, 2.7, low, low + 1.5, casing="#f1f0ea", wide=0.1)
    for k in range(5):
        o.block(9.4 + 0.3 * k, 9.7 + 0.3 * k, -0.6, 0.5, -0.3, 1.0 - 0.2 * k, "#9d9a94")
    o.field("right", 3.1, 6.1, 0.9, 7.5, "#a9b287")
    for d in (3.7, 6.7):
        for low in (1.6, 4.6):
            pane(o, "right", 9.7, d, d + (0.9 if d < 5 else 1.3), low, low + 1.35)
    for a in (1.4, 6.0):
        for low in (1.75, 4.85):
            pane(o, "back", 8.6, a, a + 1.6, low, low + 1.4)
    o.box("front", -0.6, 9.58, 9.7, 0, 0.1, 0.1, 7.3, "#5d4a44")
    stack(o, 7.1, 4.2, 8.4, 9.9, (0.7, 0.7), "#b06a50")
    stack(o, 3.9, 4.0, 8.8, 9.9, (0.9, 0.6), "#5a5654")
    o.text("front", -0.6, 4.85, 3.45, 0.26, "13", "#22342c", out=0.05, bold=2)
    add(o, 245895965, "Dom dwurodzinny (zachodnia połowa), ul. Sienkiewicza 13", [22.9853067, 53.8447773], [[0, 9.7, -0.6, 8.6]],
        dict(wall=ochre, roof=zinc, plinth="#6f5d57", sheet=rail),
        "9.7 x 9.2 m, eaves 7.5 m, a low roof up to 9.1 m hipped at the free end.",
        "the western half of a semi-detached cube house in ochre yellow: two windows one above the other, beside them a recess with a green-backed balcony over an entrance terrace faced with dark red tiles, brown rails, a pale sheet-metal roof. "
        "Seen: the front and the right side. The rear is an estimate.",
        new + ", about the 1970s.", niches=[[5.1, 9.4, -1.6, 0.6]])

    o = _School(h)
    grey, vanilla, tile, rail = "#bab9a8", "#dcd5ae", "#8a5a4c", "#6d4a42"
    o.body(0, 4.8, -0.6, 9.0, 7.5, plinth_m=1.0, color=vanilla)
    o.body(4.8, 8.7, -0.6, 9.0, 7.5, plinth_m=1.0, color=grey)
    _pair(o, 0, 8.7, -0.6, 9.0, 7.5, 9.1, tile, "left")
    loggia(o, 0.5, 4.8, vanilla, 2.9, (0.85, 1.9), rail)
    for low in (1.75, 4.85):
        pane(o, "front", -0.6, 5.9, 7.35, low, low + 1.5, casing="#f1f0ea", wide=0.1)
    for a, b in ((6.1, 6.6), (7.1, 7.6)):
        pane(o, "front", -0.6, a, b, 0.3, 0.75, panes=1)
    for k in range(5):
        o.block(0.6, 1.9, -0.6 - 0.3 * (k + 1), -0.6 - 0.3 * k, -0.3, 1.0 - 0.2 * (k + 1), "#7c7470")
    for d in (3.6, 6.2):
        for low in (1.75, 4.85):
            pane(o, "left", 0, d, d + 0.95, low, low + 1.5)
        pane(o, "left", 0, d, d + 0.6, 0.3, 0.7, panes=1)
    for a in (1.0, 5.4):
        for low in (1.75, 4.85):
            pane(o, "back", 9.0, a, a + 1.6, low, low + 1.4)
    o.box("front", -0.6, 0, 0.12, 0, 0.1, 0.1, 7.3, "#7a4238")
    stack(o, 4.2, 4.4, 8.6, 10.0, (0.7, 0.6), "#8f877b")
    stack(o, 7.1, 6.6, 8.2, 9.8, (0.8, 0.6), "#8f877b")
    o.text("front", -0.6, 5.05, 3.4, 0.24, "15", "#2f5a3c", out=0.05, bold=2)
    add(o, 245895968, "Dom dwurodzinny (wschodnia połowa), ul. Sienkiewicza 15", [22.9854168, 53.8447241], [[0, 8.7, -0.6, 9.0]],
        dict(wall=grey, roof=tile, plinth="#7b6a64", sheet=rail),
        "8.7 x 9.6 m, eaves 7.5 m, a low roof up to 9.1 m hipped at the free end.",
        "the eastern half of the pair, the mirror image of no. 13: grey-green and vanilla stucco, white window surrounds, a recessed balcony over the entrance, a red-brown sheet roof. Seen: the front and the left side. The rear is an estimate.",
        new + ", about the 1970s.", niches=[[0.5, 4.8, -1.6, 0.6]])

    # --- 15A
    o = _School(h)
    smoke, cream, red, slate = "#857a74", "#ddd3c2", "#965246", "#59626a"
    o.body(0, 8.8, 0, 9.7, 7.9, plinth_m=1.2, color=cream)
    o.roof("hip", "perpendicular", (0, 8.8, 0.2, 9.4), 8.0, 10.1, 0.3, color=red)
    slope(o, -0.35, 9.1, -1.6, 0.2, 7.05, 7.75, smoke, slate)
    slope(o, -0.2, 9.0, 11.6, 9.5, 7.4, 8.2, cream, slate)
    o.block(0, 8.8, 9.7, 11.3, 0, 7.4, cream, slate)
    o.box("front", 0, 0, 8.8, 0, 0.04, 1.2, 7.8, smoke)
    o.block(-0.1, 8.8, -1.4, 0, 3.75, 3.95, "#9b938d", "#8c857f")
    o.rail("front", -1.4, 0, 8.7, 0, 3.95, "#9a4a40", 1.0, 1.4)
    for k in range(58):
        t = 0.05 + 8.6 * k / 57
        o.block(t - 0.012, t + 0.012, -1.42, -1.39, 4.0, 4.9, "#9a4a40")
    for t in (0.1, 4.6, 8.7):
        o.block(t - 0.06, t + 0.06, -1.4, -1.28, 3.95, 7.1, "#8c3f36")
    o.block(0, 5.4, -1.4, 0, 0, 3.75, smoke)
    pane(o, "front", -1.4, 1.0, 2.8, 2.2, 3.5, panes=3)
    leaf(o, "front", 0, 6.4, 1.0, 1.25, 3.4, "#7a4630", "#5d4a40")
    o.block(5.4, 8.0, -1.4, 0, -0.3, 1.25, "#9b938d")
    flight(o, 9.6, 8.0, -1.4, -0.3, 0, 1.25, 6, "#9b938d")
    leaf(o, "front", 0, 6.6, 0.9, 3.95, 6.1, "#e6e6e3")
    pane(o, "front", 0, 1.2, 3.0, 4.8, 6.2, panes=3)
    pane(o, "front", 0, 4.2, 5.2, 4.8, 6.2)
    o.box("front", 0, 8.68, 8.82, 0, 0.12, 0.1, 7.6, "#a03a30")
    for d0, d1, low, high in ((3.4, 4.2, 4.8, 6.2), (2.2, 3.0, 1.8, 3.2), (5.4, 6.2, 1.8, 3.2), (7.4, 8.2, 4.8, 6.2), (2.2, 2.9, 0.35, 0.85), (4.4, 5.1, 0.35, 0.85), (6.6, 7.3, 0.35, 0.85)):
        pane(o, "right", 8.8, d0, d1, low, high)
    for d in (2.5, 6.5):
        for low in (1.8, 4.8):
            pane(o, "left", 0, d, d + 1.2, low, low + 1.4)
    for a in (1.4, 5.8):
        for low in (1.8, 4.8):
            pane(o, "back", 11.3, a, a + 1.6, low, low + 1.4)
    stack(o, 3.9, 4.0, 9.4, 10.9, (0.6, 0.6), "#8f877b")
    stack(o, 5.9, 4.9, 9.4, 12.4, (0.7, 0.5), "#8f877b")
    add(o, 245895954, "Dom z szerokim balkonem, ul. Sienkiewicza 15A", [22.9856134, 53.8446290], [[0, 8.8, 0, 11.3], [0, 5.4, -1.4, 0]],
        dict(wall=cream, roof=red, plinth="#8f8984", sheet=slate),
        "8.8 x 9.7 m with strips 1.4-1.6 m deep before and behind, eaves 8.0 m, a low hipped roof up to 10.1 m.",
        "a two-storey house with a smoke-grey front behind a balcony along its whole width, covered by a flat grey roof strip on thin red posts, red rails and downpipes, cream side walls, steps and the door on the right; old conifers hide the left two thirds. "
        "Seen: the right part of the front and the right side. The windows behind the trees, the left side and the rear are estimates.",
        new + ", about the 1970s.")

    # --- 19 and 21, a pair
    o = _School(h)
    steel, worn = "#a6adbd", "#8d7d76"
    o.body(0, 7.75, 0.9, 9.3, 7.6, plinth_m=1.1, pattern="timber")
    _pair(o, 0, 7.75, 0.9, 9.3, 7.65, 9.4, worn, "right", 0.25)
    for a, b, low, high in ((0.85, 2.5, 4.9, 6.25), (5.25, 6.85, 4.9, 6.25), (0.85, 2.5, 2.15, 3.55)):
        pane(o, "front", 0.9, a, b, low, high)
    pane(o, "front", 0.9, 5.05, 5.85, 2.15, 3.55, panes=1)
    leaf(o, "front", 0.9, 6.4, 0.9, 1.3, 3.5, "#eceded")
    o.box("front", 0.9, 6.15, 6.65, 0.1, 0.12, 1.6, 3.3, "#4a555b")
    o.block(5.0, 7.75, -0.4, 0.9, 1.05, 1.3, "#b3b0aa", "#a19e98")
    o.block(5.2, 7.5, -0.2, 0.9, -0.3, 1.05, "#5d5a57")
    o.rail("front", -0.4, 5.0, 7.75, 0, 1.3, "#5b6f8c", 0.95, 0.9)
    flight(o, 9.4, 7.75, -0.3, 0.7, 0, 1.3, 6, "#b3b0aa")
    for low in (2.15, 4.9):
        for d in (2.6, 6.0):
            pane(o, "right", 7.75, d, d + 1.1, low, low + 1.4)
        for a in (1.0, 5.0):
            pane(o, "back", 9.3, a, a + 1.6, low, low + 1.4)
    o.box("front", 0.9, 7.62, 7.74, 0, 0.1, 0.2, 7.4, "#5b4f4a")
    stack(o, 5.2, 4.2, 8.4, 9.9, (0.9, 0.5), "#c4bfb4")
    stack(o, 3.4, 6.0, 8.6, 10.0, (0.6, 0.6), "#6b5f58")
    o.text("front", 0.9, 7.15, 3.75, 0.26, "19", "#4a4e58", out=0.06, bold=2)
    add(o, 245895259, "Dom dwurodzinny (zachodnia połowa), ul. Sienkiewicza 19", [22.9862190, 53.8443363], [[0, 7.75, 0.9, 9.3]],
        dict(wall=steel, roof=worn, plinth="#6f6f72", sheet="#5b6f8c"),
        "7.75 x 8.4 m (0.9 m further back than the map), eaves 7.65 m, a low roof up to 9.4 m hipped at the free end.",
        "the western half of a semi-detached cube house, covered with blue-grey siding, white windows, a raised entrance terrace with a blue rail and steps at the right end, a worn red sheet roof. Seen: the front. The right side and the rear are estimates.",
        new + ", about the 1960s or 70s.")

    o = _School(h)
    mint, frame, coal = "#9fb79b", "#6e3a34", "#5c5a5d"
    o.body(0.2, 8.3, 0.9, 9.4, 7.6, plinth_m=1.1)
    _pair(o, 0.2, 8.3, 0.9, 9.4, 7.65, 9.45, coal, "left", 0.25)
    for a, b, low, high in ((1.4, 3.0, 4.9, 6.3), (4.95, 6.65, 4.9, 6.3), (1.5, 3.0, 2.15, 3.5)):
        pane(o, "front", 0.9, a, b, low, high, frame)
    leaf(o, "front", 0.9, 6.2, 0.95, 1.3, 3.5, "#e3e5e2", frame)
    o.block(5.4, 8.1, -0.4, 0.9, 1.05, 1.3, "#a7a39d", "#98948e")
    o.block(5.6, 7.9, -0.2, 0.9, -0.3, 1.05, "#4f4c4a")
    o.rail("front", -0.4, 5.4, 8.1, 0, 1.3, "#7a7d7c", 0.95, 0.9)
    flight(o, 3.8, 5.4, -0.3, 0.7, 0, 1.3, 6, "#a7a39d")
    o.box("front", 0.9, 7.1, 7.5, 0, 0.15, 2.6, 3.2, "#d6d8d4")
    for d0, d1, low, high in ((2.2, 2.9, 5.0, 6.4), (2.0, 2.5, 2.1, 3.4), (2.8, 3.3, 2.1, 3.4), (1.6, 2.1, 7.0, 7.35), (4.4, 5.1, 7.0, 7.35), (6.4, 7.2, 5.0, 6.4)):
        pane(o, "left", 0.2, d0, d1, low, high, panes=1)
    for low in (2.15, 4.9):
        for a in (1.2, 5.2):
            pane(o, "back", 9.4, a, a + 1.6, low, low + 1.4, frame)
    o.box("front", 0.9, 0.2, 0.32, 0, 0.1, 0.2, 7.4, "#7a5a50")
    stack(o, 4.2, 4.6, 8.7, 10.1, (0.8, 0.6), "#8d8880")
    stack(o, 2.0, 5.0, 8.2, 9.8, (0.6, 1.0), "#a7614b")
    add(o, 245895275, "Dom dwurodzinny (wschodnia połowa), ul. Sienkiewicza 21", [22.9863182, 53.8442883], [[0.2, 8.3, 0.9, 9.4]],
        dict(wall=mint, roof=coal, plinth="#6f7a6c", sheet="#7a7d7c", frame=frame),
        "8.1 x 8.5 m (0.9 m further back than the map), eaves 7.65 m, a low roof up to 9.45 m hipped at the free end.",
        "the eastern half of the pair in mint green stucco with brown window frames, its entrance terrace next to no. 19's, dark sheet roof. Columnar yews hide the middle of the front. Seen: the upper windows, one lower window, the terrace rail and the left side. The door, the steps and the rear are estimates.",
        new + ", about the 1960s or 70s.")

    # --- 23
    o = _School(h)
    white, veneer, slate = "#dcdde0", "#d9d5cb", "#465055"
    o.body(0.5, 11.4, 0.6, 12.4, 7.3, plinth_m=1.4)
    o.roof("gable", "parallel", (0.5, 11.4, 0.6, 12.4), 7.35, 11.5, 0.6, color=slate, gable=white, verge_m=0.5)
    o.block(-0.1, 12.0, -0.1, 0.6, 6.95, 7.05, "#4b5357")
    for c in (3.75, 8.15):
        _gablet(o, c - 1.1, c + 1.1, 1.0, 6.0, 7.3, 9.25, 10.55, white, slate, 0.55)
        pane(o, "front", 1.0, c - 0.5, c + 0.5, 7.75, 9.1, casing="#eceded", wide=0.14)
    for a, b in ((1.75, 5.2), (6.8, 10.2)):
        o.field("front", a, b, 1.4, 6.95, veneer, pattern="brick")
    pane(o, "front", 0.6, 3.35, 4.75, 5.45, 6.8, casing="#eceded", wide=0.12)
    pane(o, "front", 0.6, 7.25, 9.6, 5.45, 6.8, panes=3, casing="#eceded", wide=0.12)
    pane(o, "front", 0.6, 7.25, 9.6, 2.5, 4.0, panes=3, casing="#eceded", wide=0.12)
    pane(o, "front", 0.6, 3.5, 4.8, 2.5, 3.9, casing="#eceded", wide=0.12)
    leaf(o, "front", 0.6, 2.8, 1.0, 1.4, 3.8, "#c9d0d2")
    o.box("front", 0.6, 2.45, 3.15, 0.1, 0.12, 1.7, 3.6, "#59656b")
    o.roof("hip", "parallel", (0.2, 6.2, -1.0, 2.2), 4.05, 5.2, 0.15, color=slate)
    o.block(0.2, 6.2, -1.0, 0.6, 3.95, 4.04, "#4b5357")
    o.block(1.9, 4.2, -1.1, 0.6, -0.3, 1.4, "#8b9094", "#a6abae")
    for k in range(7):
        o.block(2.0, 3.7, -1.1 - 0.32 * (k + 1), -1.1 - 0.32 * k, -0.3, 1.4 - 0.2 * (k + 1), "#b9bec1" if k % 2 else "#4c5054")
    for t in (1.95, 3.75):
        for k in range(8):
            o.block(t - 0.03, t + 0.03, -1.1 - 0.32 * (k + 1), -1.1 - 0.32 * k, 2.2 - 0.2 * k, 2.28 - 0.2 * k, "#aeb4b7")
    _gablet(o, 1.8, 6.6, 11.0, 14.6, 0, 7.9, 9.9, white, slate, 0.4, back=True)
    for d in (2.6, 6.2, 9.4):
        for low in (2.5, 5.4):
            pane(o, "left", 0.5, d, d + 1.1, low, low + 1.4)
            pane(o, "right", 11.4, d, d + 1.1, low, low + 1.4)
    for side, line in (("left", 0.5), ("right", 11.4)):
        pane(o, side, line, 5.0, 6.0, 8.1, 9.4)
        pane(o, side, line, 7.0, 8.0, 8.1, 9.4)
    for a, line in ((3.2, 14.6), (8.2, 12.4)):
        for low in (2.5, 5.4):
            pane(o, "back", line, a, a + 1.8, low, low + 1.4, panes=3)
    _panels(o, 7.2, 11.0, 7.4, 10.8, 7.35, 12.4, 0.703, back=True)
    stack(o, 9.0, 8.2, 10.2, 12.1, (2.4, 0.5), "#c9c5bb")
    o.box("front", 0.6, 11.2, 11.32, 0, 0.12, 0.2, 6.9, "#4b5357")
    o.text("front", 0.6, 10.8, 3.6, 0.28, "23", "#5c6266", out=0.05, bold=2)
    add(o, 245895263, "Dom z dwiema facjatkami, ul. Sienkiewicza 23", [22.9865088, 53.8441962], [[0.5, 11.4, 0.6, 12.4], [1.8, 6.6, 12.4, 14.6]],
        dict(wall=white, roof=slate, plinth="#5b6165", sheet="#4b5357"),
        "10.9 x 11.8 m, eaves 7.35 m, ridge 11.5 m along the street, two gabled dormers with ridges at 10.55 m, a rear wing 4.8 m wide.",
        "a tall light grey house with panels of white brick-like facing around the windows, a dark tile-patterned roof with deep eaves and two pointed dormers like ears, a hipped canopy on the left over the entrance and a broad flight of steps with dark strips. "
        "Seen: the front and a part of the left gable. The right gable, the window places of the sides and the rear are estimates. The boards of the surgery are left out on purpose.",
        new + ", about 1985-2005, refurbished since.")

    # --- 25
    o = _School(h)
    cement, umber = "#8e8f90", "#5a4a48"
    o.body(0.8, 9.6, 0, 14.3, 5.2, plinth_m=0.9)
    o.roof("gable", "perpendicular", (0.8, 9.6, 0, 14.3), 5.2, 9.35, 0.9, color=umber, gable=cement, verge_m=[0.8, 0.5])
    o.body(-1.0, 0.8, 4.0, 10.0, 5.7, plinth_m=0.9)
    o.roof("gable", "parallel", (-1.0, 5.0, 4.0, 10.0), 5.8, 9.0, 0.5, color=umber, gable=cement, verge_m=[0.5, 0])
    pane(o, "front", 0, 3.4, 5.1, 3.95, 6.2, casing="#a2a3a3", wide=0.08)
    pane(o, "front", 0, 5.7, 6.5, 4.85, 6.2, panes=1)
    pane(o, "front", 0, 2.35, 3.2, 1.95, 3.4, panes=1, casing="#4a3330", wide=0.1)
    pane(o, "front", 0, 1.0, 1.9, 1.95, 3.4, panes=1, casing="#4a3330", wide=0.1)
    leaf(o, "front", 0, 6.45, 1.35, 1.1, 3.3, "#3d2522", "#3d2522")
    for t in (5.95, 6.95):
        o.box("front", 0, t - 0.1, t + 0.1, 0.1, 0.12, 1.9, 2.9, "#c6ccc8")
    pane(o, "front", 0, 7.95, 8.75, 2.55, 3.35, panes=1)
    o.block(2.8, 7.6, -1.0, 0, 3.75, 3.9, "#6c6c6c")
    o.block(4.6, 8.8, -1.5, 0, -0.3, 1.05, "#85847f", "#8f8e89")
    flight(o, 3.4, 4.6, -1.4, -0.3, 0, 1.05, 5, "#85847f")
    o.box("front", 0, 3.4, 7.7, 0, 0.35, 6.85, 7.0, "#6a5a52")
    for k in range(6):
        o.box("front", 0, 4.0 + 0.6 * k, 4.12 + 0.6 * k, 0, 0.5, 7.0, 7.1, "#5b4a44")
    pane(o, "left", -1.0, 6.0, 8.0, 3.2, 5.4, panes=3)
    pane(o, "left", -1.0, 6.2, 7.8, 1.6, 2.9)
    for d in (2.6, 7.0, 11.0):
        pane(o, "right", 9.6, d, d + 1.2, 1.9, 3.3)
    pane(o, "back", 14.3, 3.6, 6.4, 1.2, 3.3, panes=3)
    pane(o, "back", 14.3, 4.2, 6.0, 4.6, 6.2)
    n = 8
    for k in range(n):                                                              # panels on the left-hand slope before and behind the cross gable
        a, b = 1.4 + 3.2 * k / n, 1.4 + 3.2 * (k + 1) / n
        y = 5.2 + 0.943 * (b - 0.8) + 0.08
        o.block(a, b, 0.4, 3.6, y - 0.4, y, "#1e2733", "#1e2733")
        o.block(a, b, 10.6, 13.8, y - 0.4, y, "#1e2733", "#1e2733")
    stack(o, 5.2, 4.6, 8.6, 10.4, (0.6, 0.9), "#8d5a4c")
    add(o, 245895267, "Dom w surowym tynku, ul. Sienkiewicza 25", [22.9866954, 53.8441059], [[0.8, 9.6, 0, 14.3], [-1.0, 0.8, 4.0, 10.0]],
        dict(wall=cement, roof=umber, plinth="#7c7d7d", sheet="#4a3330"),
        "8.8 x 14.3 m, eaves 5.2 m, a steep ridge 9.35 m high running away from the street, a cross gable on the left side with its ridge at 9.0 m.",
        "a house set back 16 m with its gable to the street, still in bare grey cement: a balcony door without a balcony, a dark panelled door under a thin slab, small windows at both sides, bare beam ends across the gable, a deep brown roof with solar panels. "
        "Seen: the front. The sides and the rear are estimates.",
        new + ", about 1985-2005, never finished outside.")

    # --- 27
    o = _School(h)
    logs, rose, tile = "#5f3029", "#d6c6c0", "#9c5645"
    o.body(0.1, 10.8, 0.9, 11.1, 4.5, plinth_m=0.5, pattern="timber")
    o.body(10.8, 11.9, 0.9, 11.1, 4.5, plinth_m=0.5, color=rose)
    o.roof("gable", "parallel", (0.1, 10.8, 0.9, 11.1), 4.5, 8.55, 0.4, color=tile, gable=logs, pattern="timber", verge_m=[0.3, 0])
    o.roof("gable", "parallel", (10.8, 11.9, 0.9, 11.1), 4.5, 8.55, 0.4, color=tile, gable=rose, verge_m=[0, 0.4])
    _gablet(o, 3.3, 7.7, 0.9, 5.6, 4.2, 6.15, 8.3, logs, tile, 0.5, pattern="timber")
    for a, b in ((1.5, 3.15), (7.9, 9.6)):
        pane(o, "front", 0.9, a, b, 1.5, 3.0, casing="#4a2520", wide=0.12)
    for a, b, low in ((4.25, 4.7, 4.85), (5.0, 5.75, 4.0), (6.05, 6.5, 4.85)):
        pane(o, "front", 0.9, a, b, low, 6.05, panes=1, casing="#4a2520", wide=0.1)
    o.block(3.9, 6.95, 0.1, 0.9, 3.75, 3.9, "#4a2520")
    for k in range(6):
        o.block(4.0 + 0.55 * k, 4.12 + 0.55 * k, 0.15, 0.9, 3.5, 3.75, "#4a2520")
    for y in (4.1, 4.38, 4.66, 4.9):
        o.block(3.9, 6.95, 0.08, 0.14, y, y + 0.16, "#6b3b2f")
        for t in (3.9, 6.89):
            o.block(t, t + 0.06, 0.1, 0.9, y, y + 0.16, "#6b3b2f")
    for t in (3.95, 6.9):
        o.block(t - 0.07, t + 0.07, 0.08, 0.22, 3.9, 5.15, "#4a2520")
    pane(o, "left", 0.1, 4.2, 5.5, 5.0, 6.5, casing="#4a2520", wide=0.1)
    pane(o, "left", 0.1, 7.0, 8.2, 1.6, 3.1, casing="#4a2520", wide=0.1)
    pane(o, "left", 0.1, 2.8, 4.0, 1.6, 3.1, casing="#4a2520", wide=0.1)
    pane(o, "right", 11.9, 5.4, 6.0, 5.3, 5.95, panes=1)
    pane(o, "right", 11.9, 2.4, 3.7, 1.7, 3.05)
    _gablet(o, 2.4, 9.6, 6.0, 14.0, 0, 5.4, 8.4, rose, tile, 0.4, back=True)
    leaf(o, "back", 14.0, 6.0, 1.6, 2.95, 5.0, "#4a555b", "#4a2520")
    o.block(3.2, 8.8, 14.0, 15.2, 2.7, 2.85, "#4a2520")
    o.rail("back", 15.2, 3.2, 8.8, 0, 2.85, "#6b3b2f", 1.0, 1.4)
    for t in (3.3, 8.7):
        o.block(t - 0.08, t + 0.08, 15.0, 15.16, 0, 5.2, "#4a2520")
    pane(o, "back", 14.0, 3.4, 5.0, 1.0, 2.4)
    leaf(o, "back", 14.0, 6.6, 1.0, 0.4, 2.5, "#5d4436", steps=2)
    stack(o, 5.9, 6.2, 8.1, 9.6, (1.2, 0.6), "#9a4f40")
    o.text("front", 0.9, 0.9, 2.5, 0.28, "27", "#b08a50", out=0.06, bold=2)
    add(o, 245895265, "Dom z drewnianym balkonem, ul. Sienkiewicza 27", [22.9868503, 53.8440310], [[0.1, 11.9, 0.9, 11.1], [2.4, 9.6, 11.1, 14.0]],
        dict(wall=logs, roof=tile, plinth="#6a5a52", sheet="#5a3a32"),
        "11.8 x 10.2 m, eaves 4.5 m, ridge 8.55 m along the street, a front gable 4.4 m wide with its ridge at 8.3 m, a rear wing 7.2 m wide under an equally high roof.",
        "a house clad in red-brown horizontal boards, its right edge and right gable in pinkish plaster; a gable flush with the front carries a glazed door between two narrow windows behind a timber balcony; red-brown tile-patterned roof, red chimney. "
        "Seen: the front and both gables at a slant. The rear wing is from the survey, its balcony was glimpsed from the side; its windows are estimates.",
        old + " for the low body on the old building line; the cladding, the gable and the rear wing are later.")

    # --- 29
    o = _School(h)
    cream, rust, umber = "#e2cfa6", "#7d463c", "#4b332c"
    o.body(0, 10.3, 1.6, 11.3, 3.6, plinth_m=0.55)
    o.roof("gable", "parallel", (0, 10.3, 1.6, 11.3), 3.65, 8.15, 0.35, color=rust, gable=cream, verge_m=0.3)
    o.body(2.85, 6.9, 0, 1.6, 3.35, plinth_m=0.55)
    slope(o, 2.7, 7.05, -0.2, 2.0, 3.35, 4.0, cream, rust)
    for a, b in ((3.4, 4.65), (5.05, 6.35)):
        pane(o, "front", 0, a, b, 1.5, 3.05)
        o.box("front", 0, a - 0.1, b + 0.1, 0, 0.14, 1.4, 1.5, umber)
    pane(o, "front", 1.6, 7.1, 8.5, 1.6, 3.0)
    o.box("front", 1.6, 7.0, 8.6, 0, 0.14, 1.5, 1.6, umber)
    pane(o, "front", 1.6, 1.45, 2.0, 1.6, 3.0, panes=1)
    leaf(o, "left", 2.85, 0.85, 0.85, 0.6, 2.6, "#5c3a30", umber)
    for k in range(3):
        o.block(1.6 - 0.35 * k, 2.85, 0.2, 1.5, -0.3, 0.6 - 0.2 * k, "#8f5547")
    for a, b, low, high in ((5.9, 6.9, 4.5, 6.0), (7.7, 8.6, 1.6, 3.0), (4.1, 5.1, 1.6, 3.0)):
        pane(o, "left", 0, a, b, low, high)
    pane(o, "right", 10.3, 5.4, 5.95, 4.7, 5.35, panes=1)
    _gablet(o, 7.2, 10.2, 11.0, 13.0, 0, 3.2, 3.3, cream, "#a9b3b8", 0.2, back=True)
    for a in (1.2, 4.2):
        pane(o, "back", 11.3, a, a + 1.4, 1.5, 2.9)
    for t in (0.06, 10.24):
        o.box("front", 1.6, t - 0.05, t + 0.05, 0, 0.1, 0.1, 3.4, umber)
    for t in (2.95, 6.8):
        o.box("front", 0, t - 0.05, t + 0.05, 0, 0.1, 0.1, 3.3, umber)
    stack(o, 5.4, 6.4, 7.7, 9.5, (0.95, 0.6), "#a5705a")
    o.text("front", 1.6, 0.45, 2.8, 0.26, "29", "#4b332c", out=0.05, bold=2)
    add(o, 245895264, "Dom z wykuszem, ul. Sienkiewicza 29", [22.9870302, 53.8439412], [[0, 10.3, 1.6, 11.3], [2.85, 6.9, 0, 1.6]],
        dict(wall=cream, roof=rust, plinth=umber, sheet=umber),
        "10.3 x 9.7 m, eaves 3.65 m, ridge 8.15 m along the street, a closed porch 4.05 m wide standing 1.6 m before the front.",
        "a low cream plastered house on a dark brown plinth with a closed porch of two large curtained windows in the middle, steps to a side door on the left, a steep rust-red sheet roof with one brick chimney. "
        "Seen: the front and both gables. The side door in the shade and the rear are estimates.",
        "a low house with a steep sheet roof and a middle porch, old in form. On the aerial photograph of 30 October 1944 no roof stands here, so the house was probably built or put up again after the war.")

    # --- 33, at the corner of ul. Hoża
    o = _School(h)
    white, sand, brick, umber = "#dedbd3", "#c8af90", "#8a5632", "#5b423c"
    o.body(0, 9.7, 0.9, 10.4, 7.2, plinth_m=0.3)
    o.roof("hip", "perpendicular", (0, 9.7, 0.9, 10.4), 7.25, 9.6, 0.65, color=umber)
    o.block(-0.65, 10.35, 0.25, 11.05, 6.9, 6.98, "#4a3a35")
    for side, line, a, b in (("front", 0.9, 0, 9.7), ("left", 0, 0.9, 10.4), ("right", 9.7, 0.9, 10.4)):
        o.field(side, a, b, 6.2, 7.2, sand)
        o.field(side, a, b, 0, 0.75, brick, pattern="brick")
    for side, line, places in (("front", 0.9, ((1.5, 3.2),)), ("left", 0, ((2.7, 4.2), (7.3, 9.0))), ("right", 9.7, ((2.5, 4.1), (7.0, 8.6)))):
        for a, b in places:
            for low, high in ((0.75, 1.75), (3.15, 4.65)):                          # faced panels between the windows
                o.field(side, a - 0.05, b + 0.05, low, high, brick, pattern="brick", lift=0.04)
            for low in (1.75, 4.65):
                pane(o, side, line, a, b, low, low + 1.4, "#4a3028")
    o.block(3.5, 8.9, -1.2, 0.9, -0.3, 0.95, sand, "#a39a8c")
    o.block(3.4, 9.0, -1.3, 0.9, 3.75, 4.0, umber)
    o.block(3.5, 8.9, -1.2, -1.08, 4.0, 4.85, sand)
    for t in (3.5, 8.78):
        o.block(t, t + 0.12, -1.2, 0.9, 4.0, 4.85, sand)
        o.block(t, t + 0.12, -1.2, 0.9, 0.95, 1.7, sand)
    o.block(3.5, 8.9, -1.2, -1.08, 0.95, 1.2, sand)
    for t in (3.75, 4.95, 7.45, 8.65):
        o.block(t - 0.12, t + 0.12, -1.22, -0.98, 0.95, 3.75, "#e8e5dd")
        o.block(t - 0.11, t + 0.11, -1.2, -0.98, 4.85, 6.6, "#e8e5dd")
    o.roof("hip", "parallel", (3.4, 9.0, -1.3, 3.0), 6.6, 7.65, 0.4, color=umber)
    pane(o, "front", 0.9, 5.5, 7.1, 1.1, 3.2, "#4a3028", panes=3)
    pane(o, "front", 0.9, 5.5, 7.1, 4.2, 6.0, "#4a3028", panes=3)
    o.body(1.9, 12.4, 10.4, 14.4, 5.3)
    o.roof("gable", "perpendicular", (1.9, 10.1, 9.8, 14.4), 5.4, 7.5, 0.4, color=umber, gable=white, verge_m=[0, 0.3])
    o.block(10.1, 12.4, 10.4, 14.4, 5.3, 6.3, white, umber)
    pane(o, "left", 1.9, 11.7, 13.2, 3.95, 5.0, "#4a3028")
    for k in range(8):                                                              # pent roof over the garage and the side entrance
        o.block(-0.2 + 0.27 * k, 0.1 + 0.27 * k, 10.4, 14.6, 2.55 + 0.13 * k, 2.72 + 0.13 * k, umber, umber)
    o.block(-0.05, 0.15, 12.0, 12.2, 0, 2.6, "#e8e5dd")
    o.box("left", 1.9, 11.9, 14.1, 0, 0.06, 0.05, 2.3, "#4a3028")
    leaf(o, "left", 1.9, 11.1, 0.95, 0.2, 2.3, "#4a3028", "#4a3028")
    for a in (2.4, 6.4):
        pane(o, "back", 14.4, a, a + 1.6, 1.4, 2.8, "#4a3028")
    stack(o, 4.2, 6.6, 8.8, 10.4, (0.6, 1.0), "#c19a5d")
    stack(o, 5.6, 3.6, 8.8, 10.3, (0.9, 0.6), "#c19a5d")
    for k in range(8):                                                              # solar panels on the slope towards ul. Hoża
        a, b = 1.3 + 2.0 * k / 8, 1.3 + 2.0 * (k + 1) / 8
        o.block(a, b, 4.6, 7.4, 7.2 + 0.485 * b - 0.2, 7.3 + 0.485 * b, "#1e2733", "#1e2733")
    o.text("left", 0, 9.75, 2.75, 0.26, "33", "#8a5632", out=0.05, bold=2)
    add(o, 245893992, "Dom z kolumnowym balkonem, ul. Hoża 33 (róg Sienkiewicza)", [22.9873192, 53.8437388], [[0, 9.7, 0.9, 10.4], [3.5, 8.9, -1.2, 0.9], [1.9, 12.4, 10.4, 14.4]],
        dict(wall=white, roof=umber, plinth=brick, sheet=umber, frame="#4a3028"),
        "9.7 x 9.5 m, eaves 7.25 m, a hipped roof up to 9.6 m; a two-storey porch with columns 5.4 m wide towards ul. Sienkiewicza; a lower link with a garage behind.",
        "a two-storey villa at the roundabout: off-white walls with a sand-coloured band under deep dark eaves, brown windows joined by upright panels of brick-brown facing, a columned porch and a loggia above it under its own hipped roof, yellow brick chimneys. "
        "Seen: the side towards ul. Hoża and the front. The side towards no. 29 and the rear are estimates.",
        new + ", about 1990-2010 in its present look.")

    return E


def _zabia(h):
    """Ul. Żabia, the new houses between ul. Jonkajtysa and ul. Polna. Number 7 is in townhouses.py."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight = _tools(h, "ul. Żabia, Augustów")
    new = "a house of the 1990s or 2000s: an arcade, brick pilasters, deep dormers and plastic windows."
    brick, white, dark = "#c99a55", "#e9e6df", "#3d4145"

    def strip(o, a, b, low, high, out=0.12, line=0.0, d1=None):
        o.block(a, b, line - out, d1 if d1 is not None else line, low, high, brick)
        o.j.blocks[-1]["pattern"] = "brick"

    # --- 1
    o = _School(h)
    olive, moss, slate, base = "#b9b48a", "#8b8d6a", "#59646c", "#4a4d45"
    o.body(-1.2, 9.8, 1.5, 12.8, 10.0, plinth_m=0.3)
    o.field("front", -1.2, 9.8, 0.0, 3.4, base, pattern="brick", lift=0.02)
    o.block(-1.2, 9.8, 0, 1.6, 3.3, 10.0, olive)
    o.roof("gable", "parallel", (-1.2, 9.8, 0, 12.8), 10.0, 16.4, 0.4, color=slate, gable=olive, verge_m=[0.25, 0.0])
    o.block(2.5, 6.4, -0.35, 5.0, 3.5, 12.5, moss)                                  # the raised middle, its ridge runs through to the yard
    o.block(2.5, 6.4, 5.0, 12.85, 9.0, 12.5, olive)
    o.roof("gable", "perpendicular", (2.5, 6.4, 0.0, 12.9), 12.5, 14.5, 0.1, color=slate, gable=moss, verge_m=0.0)
    _crest(o, -0.35, 0.05, _bow(2.5, 6.4, 13.0, 14.6, 16), 12.4, moss)
    _crest(o, -0.47, 0.15, _bow(2.4, 6.5, 13.05, 14.75, 16), 12.95, "#d8d3c4")
    for a, b in ((2.4, 3.0), (5.9, 6.5)):
        strip(o, a, b, 3.5, 13.0, 0.15, -0.35, 0.6)
    strip(o, 9.2, 9.8, 3.5, 10.6, 0.3)
    _arcade(o, [(-1.2, 2.0), (3.0, 5.8)], -0.1, 0.35, 2.75, 3.2, 3.75, white)
    o.block(5.8, 9.8, -0.1, 0.35, 3.1, 3.75, white)
    for k in range(6):                                                              # the quarter arches at both ends
        for a, s in ((-1.2, 1), (9.8, -1)):
            o.block(*sorted((a + s * 0.16 * k, a + s * 0.16 * (k + 1))), -0.1, 0.35, 1.7 + 0.24 * k, 3.4, white)
    for t in (2.25, 2.75, 5.6, 6.1):
        _pillar(o, t, 0.1, 0.17, 0.0, 2.9, white)
    strip(o, -1.1, 7.0, -0.2, 0.75, 1.0, -0.4, -1.1)
    for a, b in ((-0.4, 1.5), (3.1, 5.2)):
        pane(o, "front", 1.5, a, b, 0.85, 2.85, panes=3)
    leaf(o, "front", 1.5, 8.2, 1.0, 0.2, 2.45, "#5a4a3c", "#f0efeb")
    for a, b in ((0.35, 1.85), (7.1, 8.5)):
        for low, high in ((4.2, 5.75), (7.2, 8.5)):
            pane(o, "front", 0, a, b, low, high, casing=white, wide=0.13)
    for low, high in ((4.3, 5.85), (7.4, 8.85), (10.2, 11.45)):
        pane(o, "front", -0.35, 3.55, 5.3, low, high, casing=white, wide=0.13)
    _arched(o, "front", -0.35, 3.7, 5.2, 12.25, 13.0, white, rise=0.6)
    for a, b in ((-0.2, 2.0), (6.8, 9.0)):
        _gablet(o, a, b, 0.5, 4.2, 10.0, 11.3, 12.6, dark, dark, 0.3)
        _arched(o, "front", 0.5, a + 0.45, b - 0.45, 10.15, 11.35, white, rise=0.5)
    strip_side = ((2.6, 3.1), (6.0, 6.5))
    for d0, d1 in strip_side:
        o.box("left", -1.2, d0, d1, 0, 0.15, 0.3, 11.0, brick, pattern="brick")
    for low in (4.3, 7.4):
        pane(o, "left", -1.2, 3.8, 5.2, low, low + 1.4, casing=white, wide=0.13)
        for a in (0.2, 3.6, 7.6):
            pane(o, "back", 12.8, a, a + 1.4, low, low + 1.4, casing=white, wide=0.13)
    stack(o, 2.0, 8.6, 13.5, 16.9, (0.6, 1.4), "#b99a78")
    stack(o, 8.0, 6.4, 15.5, 17.2, (1.3, 0.6), "#b99a78")
    for t in (2.2, 6.75):
        o.box("front", 0, t - 0.05, t + 0.05, 0.2, 0.3, 0.2, 9.8, dark)
    o.text("front", 0, -0.75, 3.42, 0.3, "ŻABIA 1", "#2f3336", out=0.14, bold=2)
    add(o, 250102559, "Dom z podcieniem, ul. Żabia 1", [22.9773841, 53.8427429], [[-1.2, 9.8, 0, 12.8]],
        dict(wall=olive, roof=slate, plinth=base),
        "11 x 12.8 m (1.3 m to the left of the map), eaves 10 m, ridge 16.4 m along the street, the middle part 3.9 m wide with a round top at 14.6 m.",
        "a four-storey house in yellowish olive plaster; the darker middle part between yellow brick pilasters rises to a round gable with an arched window, with a dark dormer with a round-headed window on each side. The ground floor of dark brick stands back behind a white arcade with flat arches on round columns. Shop signs are left out. "
        "Seen: the front, and the left gable from the crossing. The rear is an estimate after the orthophoto and the survey.", new)

    # --- 3
    o = _School(h)
    beige, tile, mauve, wine = "#b5aa92", "#a3402f", "#8a7278", "#5b3230"
    o.body(-2.1, 9.3, 1.5, 12.8, 11.0, plinth_m=0.3)
    o.field("front", -2.1, 9.3, 0.0, 3.2, wine, pattern="brick", lift=0.02)
    o.block(-2.1, 9.3, 0, 1.6, 3.2, 10.4, beige)
    o.roof("gable", "parallel", (-2.1, 9.3, 0, 12.9), 10.9, 17.5, 0.35, color=tile, gable=beige, verge_m=0.0)
    o.block(1.1, 7.1, -0.35, 5.0, 3.3, 13.6, beige)
    o.block(1.1, 7.1, 5.0, 12.85, 9.5, 13.6, beige)
    o.roof("gable", "perpendicular", (1.1, 7.1, 0.0, 12.9), 13.5, 16.5, 0.1, color=tile, gable=beige, verge_m=0.0)
    _crest(o, -0.35, 0.05, [(1.1, 13.7), (1.7, 13.7), (2.9, 15.2), (3.4, 15.9), (4.1, 16.9), (4.8, 15.9), (5.3, 15.2), (6.5, 13.7), (7.1, 13.7)], 13.5, beige)
    for a, b in ((1.05, 1.75), (6.45, 7.15)):
        strip(o, a, b, 3.5, 13.7, 0.1, -0.35, 0.6)
    _crest(o, -0.5, -0.3, [(3.45, 16.1), (3.75, 16.75), (4.1, 16.95), (4.45, 16.75), (4.85, 16.1)], 9.65, "#c0a566")
    _arched(o, "front", -0.5, 3.8, 4.5, 14.9, 15.2, "#8c5a3a", "#8c5a3a", rise=0.3, bars=0)
    for a, b in ((-2.1, -1.1), (8.5, 9.3)):
        strip(o, a, b, 3.5, 10.2, 0.25)
    _arcade(o, [(1.5, 3.9), (4.3, 6.7)], -0.15, 0.35, 2.7, 3.2, 3.6, white)
    for a, b in ((-2.1, 1.5), (6.7, 9.3)):
        o.block(a, b, -0.1, 0.35, 3.1, 3.5, white)
    for k in range(6):
        for a, s in ((-2.1, 1), (9.3, -1)):
            o.block(*sorted((a + s * 0.14 * k, a + s * 0.14 * (k + 1))), -0.1, 0.35, 1.5 + 0.26 * k, 3.3, white)
    for t in (1.0, 1.5, 4.1, 6.6, 7.1):
        _pillar(o, t, 0.05, 0.19, 0.0, 2.9, mauve)
    strip(o, 0.9, 7.2, -0.2, 1.1, 1.5, -0.2, -1.4)
    for t in (1.1, 4.1, 7.0):
        strip(o, t - 0.3, t + 0.3, -0.2, 1.2, 1.6, -0.2, -1.3)
    for a, b in ((2.15, 3.7), (4.6, 6.1)):
        pane(o, "front", 1.5, a, b, 1.05, 2.8, panes=1)
    leaf(o, "front", 1.5, 0.1, 1.0, 0.5, 2.5, "#4a555b")
    leaf(o, "front", 1.5, 7.9, 1.0, 0.5, 2.5, "#4a555b")
    for a, b in ((-2.0, 0.9), (7.2, 9.2)):
        for k in range(3):
            o.block(a, b, -1.5 + 0.4 * k, 1.5, -0.4, 0.15 * (k + 1), "#7a4a44")
    for a, b in ((2.15, 3.75), (4.65, 6.15)):
        for low, high in ((4.5, 5.95), (7.55, 8.95)):
            pane(o, "front", -0.35, a, b, low, high)
            o.box("front", -0.35, a - 0.05, b + 0.05, 0, 0.12, low - 0.1, low - 0.02, "#7a3a30")
    for a, b in ((2.2, 3.4), (4.95, 6.15)):
        pane(o, "front", -0.35, a, b, 10.65, 11.6)
    for a, b in ((0.0, 0.95), (7.3, 8.2)):
        for low, high in ((4.4, 5.75), (7.4, 8.7)):
            pane(o, "front", 0, a, b, low, high)
            o.box("front", 0, a - 0.05, b + 0.05, 0, 0.12, low - 0.1, low - 0.02, "#7a3a30")
    for a, b in ((-0.75, 0.85), (7.3, 8.9)):
        _gablet(o, a, b, 0.4, 3.0, 10.4, 12.1, 13.0, dark, "#8a2f36", 0.15)
        pane(o, "front", 0.4, a + 0.35, b - 0.35, 11.2, 12.1)
    for a in (-1.4, 1.8, 4.8, 7.4):
        for low in (4.5, 7.5):
            pane(o, "back", 12.8, a, a + 1.4, low, low + 1.4)
    stack(o, 8.9, 9.2, 14.0, 18.5, (0.6, 1.5), "#c9a072")
    stack(o, 1.0, 6.5, 16.8, 18.3, (1.2, 0.6), "#c9a072")
    skylight(o, "front", 0, 8.0, 3.4, 4.4, 10.9, 1.02)
    for t in (0.95, 7.3):
        o.box("front", 0, t - 0.05, t + 0.05, 0.25, 0.35, 0.2, 10.2, dark)
    add(o, 250102557, "Dom z podcieniem i falistym szczytem, ul. Żabia 3", [22.9772296, 53.8428012], [[-2.1, 9.3, 0, 12.8]],
        dict(wall=beige, roof=tile, plinth=wine),
        "11.4 x 12.8 m (about 2 m to the left of the map), eaves 10.5 to 11 m, ridge 17.5 m along the street, the middle part 6 m wide with its gable at 16.9 m.",
        "a grey-beige plastered house with yellow brick pilasters: the four-storey middle ends in a curved gable crossed by a yellow vertical panel, with a small red-edged dormer on each side under a red tile-patterned roof. Below runs a white arcade with two flat arches on mauve columns in front of a dark red brick ground floor, behind a yellow brick parapet with steps at both ends. Shop and bank signs are left out. "
        "Seen: the front. The rear is an estimate after the orthophoto and the survey.", new)

    # --- 3A
    o = _School(h)
    sand, wall = "#c3b79d", "#5b3230"
    o.body(-2.9, 9.4, 1.5, 12.4, 7.8, plinth_m=0.3)
    o.field("front", -2.9, 9.4, 0.0, 3.2, wall, pattern="brick", lift=0.02)
    o.block(-2.9, 9.4, 0, 1.6, 3.2, 7.8, sand)
    o.roof("gable", "parallel", (-2.9, 9.4, 0, 12.4), 7.9, 14.0, 0.3, color=tile, gable=sand, verge_m=0.0)
    o.block(-2.9, 9.4, -0.95, 0.1, 7.75, 8.2, dark, tile)                            # the deep eaves carry a low railing
    o.rail("front", -0.9, -2.5, 2.4, 0.0, 8.2, "#2f3336", 0.4, 0.12)
    o.rail("front", -0.9, 4.2, 9.2, 0.0, 8.2, "#2f3336", 0.4, 0.12)
    _gablet(o, 2.3, 4.3, -1.05, 1.6, 8.0, 8.3, 9.4, dark, "#8a2f36", 0.1)
    for a, b in ((-1.5, 0.2), (0.4, 2.1), (4.6, 6.3), (6.5, 8.2)):
        _gablet(o, a, b, -0.1, 3.4, 8.0, 9.75, 10.95, dark, "#8a2f36", 0.25)
        pane(o, "front", -0.1, a + 0.3, b - 0.3, 8.6, 9.65)
    for a, b in ((-2.9, -2.1), (1.95, 2.7), (4.0, 4.6), (8.7, 9.4)):
        strip(o, a, b, 3.5, 7.8, 0.2)
    _arcade(o, [(-2.3, -0.1), (0.4, 2.6), (3.0, 5.4), (5.8, 8.8)], -0.1, 0.35, 2.7, 3.2, 3.55, white)
    for t in (-2.5, 0.0, 0.4, 2.7, 3.1, 5.6, 8.9):
        _pillar(o, t, 0.05, 0.19, 0.0, 2.9, mauve)
    strip(o, -2.9, -0.2, -0.2, 0.95, 1.3, -0.2, -1.2)
    strip(o, 0.6, 9.3, -0.2, 0.95, 1.3, -0.2, -1.2)
    for a, b in ((-1.55, -0.65), (0.1, 1.15)):
        pane(o, "front", 0, a, b, 4.6, 6.3, frame="#e8e6e0", glass="#d5d2ca", panes=1)     # roller shutters, down
    for a, b in ((5.45, 6.35), (7.3, 8.4)):
        pane(o, "front", 0, a, b, 4.6, 6.3)
        o.box("front", 0, a - 0.1, b + 0.1, 0, 0.12, 4.48, 4.56, "#7a3a30")
    for a, b in ((-1.6, 0.6), (6.2, 8.5)):
        pane(o, "front", 1.5, a, b, 0.8, 2.75, panes=2, transom=0.75)
    leaf(o, "front", 1.5, 2.0, 1.1, 0.2, 2.4, "#4a555b")
    leaf(o, "front", 1.5, 4.6, 1.1, 0.2, 2.4, "#4a555b")
    for a in (-2.0, 1.2, 4.2, 7.2):
        pane(o, "back", 12.4, a, a + 1.4, 4.6, 6.1)
        pane(o, "back", 12.4, a, a + 1.4, 1.2, 2.6)
    for t, d in ((0.5, 3.0), (3.4, 3.4), (6.0, 2.6)):
        skylight(o, "front", 0, t, d + 0.6, d + 1.7, 7.9, 0.98)
    for t in (-0.5, 2.0, 4.0):
        skylight(o, "back", 12.4, t, 2.6, 3.7, 7.9, 0.98)
    stack(o, 8.7, 4.6, 12.3, 15.2, (0.6, 1.3), "#c9a072")
    stack(o, -2.2, 4.9, 12.5, 16.5, (0.6, 1.3), "#c9a072")
    add(o, 250102558, "Dom z podcieniem i stromymi lukarnami, ul. Żabia 3A", [22.9770850, 53.8428589], [[-2.9, 9.4, 0, 12.4]],
        dict(wall=sand, roof=tile, plinth=wall),
        "12.3 x 12.4 m (about 2.5 m to the left of the map), eaves 7.8 m with a 0.9 m overhang, ridge 14 m along the street.",
        "two storeys and an attic over an arcade: beige plaster between yellow brick pilasters, two pairs of steep dormers with burgundy edges standing over deep dark eaves with a low railing, a small gable in the eaves between them, flat white arches on mauve columns and a dark red brick ground floor behind a yellow brick parapet. The left pair of windows has its roller shutters down. Shop signs are left out. "
        "Seen: the front, at a slant from both sides, so the places of the columns and doors are approximate. The rear is an estimate after the orthophoto.", new)

    # --- 5
    o = _School(h)
    pale, tin, stone, green = "#c9c3b4", "#5c656b", "#a3a5a2", "#8d9480"
    p, q = (9.7, -0.1), (14.3, 2.9)
    o.body(-2.0, 9.5, 0.6, 11.8, 10.2, plinth_m=0.5)
    o.field("front", -2.0, 9.5, 0.0, 3.2, green, lift=0.02)
    o.block(-2.0, 9.5, 0, 0.7, 3.3, 10.2, pale)
    o.block(-2.0, 9.5, 0.45, 0.6, 0, 1.0, stone)
    _arcade(o, [(-1.7, 3.0), (3.8, 8.9)], 0, 0.5, 3.0, 3.35, 3.5, pale)
    for a, b in ((-2.0, -1.6), (3.0, 3.8), (8.9, 9.6)):
        o.block(a, b, 0, 0.7, 0, 3.3, pale)
        o.block(a - 0.02, b + 0.02, -0.03, 0.7, 0, 2.5, stone)
    for a, b in ((-2.0 + 0.15, -0.7), (-0.2, 1.2), (5.0, 7.0)):
        pane(o, "front", 0.45, a, b, 1.1, 3.05, "#33393b", panes=2)
    o.box("front", 0, -2.0, 9.5, 0, 0.08, 7.75, 7.87, "#d9d4c8")
    for a, b in ((-1.7, 0.6), (1.15, 2.8), (3.45, 5.6)):
        pane(o, "front", 0, a, b, 4.3, 6.9, panes=3 if b - a > 2 else 2, casing="#e6e2d9", wide=0.16)
        pane(o, "front", 0, a, b, 7.95, 9.8, panes=3 if b - a > 2 else 2, casing="#e6e2d9", wide=0.16)
        pane(o, "front", 0, a, b, 10.7, 12.4, panes=3 if b - a > 2 else 2)
    o.block(-1.6, 8.0, 0, 5.0, 10.1, 12.7, pale)
    _crest(o, -1.45, 5.5, _bow(-2.0, 8.4, 12.75, 14.0, 24), 12.55, tin, 0.43)       # the vaulted roof over the top balcony
    for a, b, y in ((-1.7, 5.8, 4.1), (-1.8, 5.8, 7.6), (-1.7, 5.9, 10.5)):
        o.block(a, b, -1.3, 0, y - 0.3, y, "#bdb7a8")
        o.rail("front", 0, a, b, 1.25, y, "#2f3437", 1.15, 0.2)
        for t in (a, b - 0.05):
            o.block(t, t + 0.05, -1.25, 0, y + 1.08, y + 1.15, "#2f3437")
            for k in range(8):
                o.block(t, t + 0.05, -1.2 + 0.15 * k, -1.17 + 0.15 * k, y, y + 1.1, "#2f3437")
    o.roof("gable", "parallel", (-2.0, 9.5, 0, 11.8), 10.2, 15.1, 0.3, color=tin, gable=pale, verge_m=0.1)
    _cut(o, p, q, 0, 5.5, 3.0, 10.7, pale, 0, 9.0 - 2.9)
    o.block(9.5, 14.9, 2.9, 11.8, 3.0, 12.2, pale)
    _crest(o, 2.4, 11.9, [(9.3, 14.2), (10.5, 14.1), (12.5, 13.8), (13.8, 13.3), (14.6, 12.6), (15.1, 11.8)], 12.0, tin, 0.3)
    peak = lambda s, e: 10.7 + 3.1 * max(0.0, 1 - ((s + e) / 2 / 5.6 - 0.35) ** 2 / 0.46)
    _cut(o, p, q, 0, 5.5, 10.6, peak, pale, 0.05, 0.4)
    _cut(o, p, q, 0.0, 5.5, 2.9, 3.4, pale, 0.05, 0.5)
    for a, b in ((0, 0.6), (4.6, 5.5)):
        _cut(o, p, q, a, b, 0, 3.0, pale, 0, 0.5)
        _cut(o, p, q, a, b, 0, 2.4, stone, 0.03, 0.5)
    for d in (5.4, 8.0, 10.9):
        o.block(14.3, 14.9, d, d + 0.6, 0, 3.0, stone)
    for y in (4.0, 7.6):
        for a, b, out in ((0.0, 0.9, 0.5), (0.9, 4.4, 0.85), (4.4, 5.4, 0.5)):
            _cut(o, p, q, a, b, y - 0.3, y, "#bdb7a8", out, 1.6)
            _cut_rail(o, p, q, a, b, out, y, "#2f3437")
        _cut_pane(o, p, q, 1.2, 3.2, y + 0.2, y + 2.4)
    pane(o, "left", 9.5, 1.0, 2.6, 0.2, 2.5, "#33393b")
    for d in (3.6, 5.3, 7.4, 9.2):                                                  # side towards ul. Polna
        for low in (4.3, 7.4):
            pane(o, "right", 14.9, d, d + 0.75, low, low + 1.5)
    o.block(14.9, 16.0, 4.0, 10.4, 10.0, 10.2, "#bdb7a8")
    o.rail("right", 14.9, 4.0, 10.4, 1.05, 10.2, "#5f6f5c", 1.05, 0.2)
    for d in (4.6, 8.2):
        pane(o, "right", 14.9, d, d + 1.6, 10.2, 12.0)
    for a in (-1.2, 2.0, 5.2, 10.4, 12.6):
        for low in (4.4, 7.4):
            pane(o, "back", 11.8, a, a + 1.4, low, low + 1.4)
    for t in (2.2, 4.4, 6.8):
        stack(o, t, 7.4, 13.0, 15.4, (0.9, 0.6), "#7f8588")
    add(o, 250102555, "Dom z balkonami i ściętym narożnikiem, ul. Żabia 5", [22.9769207, 53.8429247], [[-2.0, 9.5, 0, 11.8]],
        dict(wall=pale, roof=tin, plinth=stone),
        "17 x 11.8 m (about 2 m to the left of the map), front eaves 10.2 m, ridge 15.1 m, vaulted roofs at 13.8 to 14 m; the corner is cut at about 33 degrees over 5.5 m.",
        "a large pale grey-beige house: three long balconies with dark rails one above another under a vaulted roof, smooth wall beside them, a corner cut at an angle with two bowed balconies under an arched gable, and an open passage behind stone-clad pillars below. Shop signs are left out. "
        "Seen: the front and the corner; the side towards the garden at a slant. The passage side, the yard side and the windows there are estimates; the lower wing behind belongs to another outline.",
        "a house of the 1990s or 2000s by its vaulted roofs, long balconies and cut corner.")

    # --- 9
    o = _School(h)
    cream, tile, bricks, gravel = "#c6b184", "#7d5148", "#c08f4c", "#a7a59e"
    p, q = (15.4, -0.15), (18.7, 2.95)
    o.body(0.5, 18.7, 3.0, 10.0, 10.2, plinth_m=0.6)
    o.body(4.2, 18.7, 3.0, 14.0, 10.2, plinth_m=0.6)
    o.body(0.5, 15.0, 0, 5.0, 10.2, plinth_m=0.6)
    o.roof("gable", "parallel", (0.5, 14.9, 0, 10.0), 10.2, 16.0, 0.4, color=tile, gable=cream, verge_m=[0.1, 0])
    o.roof("gable", "perpendicular", (4.3, 18.9, 6.4, 14.0), 10.23, 18.55, 0.4, color=tile, gable=tile, verge_m=[0, 0.2])
    _pediment(o, 4.35, 18.85, 13.9, 14.12, 10.0, 10.25, 18.3, cream)
    o.field("front", 4.4, 13.4, 0.1, 3.6, bricks, pattern="brick", lift=0.02)
    o.field("right", 3.0, 14.0, 0.1, 3.6, bricks, pattern="brick", lift=0.02)
    for a in (4.85, 6.17, 7.52, 8.85, 10.22, 11.6):
        pane(o, "front", 0, a, a + 0.93, 1.4, 3.2, panes=1, transom=0.8)
        pane(o, "front", 0, a, a + 0.93, 4.7, 6.2, transom=0.5)
        pane(o, "front", 0, a, a + 0.88, 7.75, 8.85, transom=0.5)
        o.box("front", 0, a - 0.1, a + 1.03, 0, 0.14, 1.28, 1.37, "#5f4038")
    o.box("front", 0, 4.3, 13.6, 0, 0.5, 9.75, 10.15, "#4a3833")
    o.box("right", 18.7, 4.3, 14.0, 0, 0.5, 9.75, 10.15, "#4a3833")
    for a, b in ((4.9, 8.2), (9.4, 12.7)):
        _gablet(o, a, b, 0.4, 5.0, 10.0, 13.2, 14.85, "#d8cfb0", tile, 0.5, pattern="timber")
        pane(o, "front", 0.4, a + 0.85, b - 0.85, 11.0, 12.1)
    for d0, d1 in ((5.4, 8.2), (10.0, 13.0)):                                        # the same dormers to ul. Polna
        o.block(15.0, 18.3, d0, d1, 10.0, 12.8, "#d8cfb0")
        o.j.blocks[-1]["pattern"] = "timber"
        o.roof("gable", "parallel", (14.0, 18.3, d0, d1), 12.8, 14.3, 0.4, color=tile, gable="#d8cfb0", pattern="timber", verge_m=[0, 0.4])
        pane(o, "right", 18.3, d0 + 0.7, d1 - 0.7, 11.0, 12.1)
    # stair tower on columns at the left end
    o.block(0.5, 4.3, -0.35, 3.0, 3.5, 12.9, gravel)
    _crest(o, -0.35, 3.0, [(0.9, 12.9), (1.6, 13.0), (1.9, 13.9), (2.1, 14.4), (2.65, 14.95), (3.2, 14.4), (3.4, 13.9), (3.7, 13.0), (4.2, 12.9)], 12.8, gravel)
    o.box("front", -0.35, 1.9, 3.45, 0, 0.03, 3.7, 14.2, bricks, pattern="brick")
    for low, high in ((4.9, 6.5), (8.1, 9.25), (10.9, 11.85)):
        pane(o, "front", -0.35, 1.95, 3.4, low, high)
    for t in (0.75, 4.0):
        _pillar(o, t, -0.15, 0.18, 0.5, 3.5, "#d9d6cd")
    leaf(o, "front", 0, 2.4, 1.7, 0.6, 2.9, "#4a555b", steps=0)
    o.text("front", -0.35, 3.75, 3.85, 0.3, "9", "#3c4044", out=0.06, bold=2)
    flight(o, 0.6, 4.2, -2.0, 0, 0.5, 0.5, 1)
    for k in range(4):
        o.block(0.8, 4.2, -2.0 - 0.3 * (k + 1), -2.0 - 0.3 * k, -0.4, 0.5 - 0.15 * (k + 1), "#b3b1aa")
    # corner tower, cut at about 43 degrees
    o.block(13.6, 18.6, 3.0, 5.0, 3.6, 13.8, gravel)
    o.block(13.5, 15.5, -0.25, 3.2, 3.6, 13.7, gravel)
    _cut(o, p, q, 0, 4.5, 3.6, 13.7, gravel, 0, 3.0)
    peak = lambda s, e: 13.7 + 1.8 * max(0.0, 1 - abs((s + e) / 2 - 1.85) / 1.9)
    _cut(o, p, q, 0.1, 3.6, 13.6, peak, gravel, 0, 1.0)
    _cut(o, p, q, 0.45, 3.1, 3.8, 14.0, bricks, 0.04, 0.5, pattern="brick")
    for a, b in ((0.55, 1.5), (1.9, 2.95)):
        for low, high in ((4.9, 6.8), (7.9, 9.2), (10.3, 11.3)):
            _cut_pane(o, p, q, a, b, low, high)
    o.block(13.5, 18.0, 1.6, 4.6, 0, 3.6, bricks)
    o.j.blocks[-1]["pattern"] = "brick"
    leaf(o, "front", 1.6, 15.7, 1.8, 0.6, 2.9, "#4a555b")
    for t, d in ((15.5, 0.2), (18.3, 2.8)):
        _pillar(o, t, d, 0.2, 0.4, 3.6, "#d9d6cd")
    _cut(o, p, q, 0, 4.5, -0.4, 0.5, "#b3b1aa", 0, 3.0)
    for k in range(3):
        _cut(o, p, q, 0.1, 4.2, -0.4, 0.35 - 0.15 * k, "#b3b1aa", 0.35 * (k + 1), 1.2)
    o.block(5.0, 13.4, -1.9, -0.5, -0.4, 0.45, "#a7a59e")                            # ramp with steel rails
    for y in (0.9, 1.35):
        o.box("front", -1.85, 5.0, 13.4, 0, 0.05, y, y + 0.05, "#b4b8ba")
    for k in range(9):
        o.block(5.0 + 1.04 * k, 5.05 + 1.04 * k, -1.9, -1.85, 0.4, 1.4, "#b4b8ba")
    for k in range(7):
        d = 5.0 + 1.28 * k
        pane(o, "right", 18.7, d, d + 0.75, 1.5, 3.3, panes=1, transom=0.8)
        pane(o, "right", 18.7, d, d + 0.75, 4.7, 6.3, transom=0.5)
        pane(o, "right", 18.7, d, d + 0.75, 7.8, 8.95, transom=0.5)
    for a in (6.5, 11.5, 15.6):
        pane(o, "back", 14.0, a, a + 1.2, 7.6, 8.9)
    stack(o, 9.6, 8.2, 15.0, 17.6, (0.7, 1.5), "#b98f5a")
    stack(o, 15.8, 6.6, 13.5, 17.0, (1.6, 0.7), "#b98f5a")
    stack(o, 12.4, 9.6, 17.5, 19.2, (1.8, 0.7), "#b98f5a")
    add(o, 250102553, "Dom z dwiema wieżyczkami, ul. Żabia 9 (róg Polnej)", [22.9758299, 53.8433857], [[0.5, 18.7, 3.0, 10.0], [4.2, 18.7, 10.0, 14.0], [0.5, 15.0, 0, 3.0]],
        dict(wall=cream, roof=tile, plinth="#8f8b82", sheet="#4a3833"),
        "18.2 x 14 m, eaves 10.2 m, ridges 16 and 18.5 m, towers with their gables at 14.9 and 15.5 m; the corner tower is cut at about 43 degrees.",
        "a corner house of three storeys and an attic: beige plaster over a yellow brick ground floor, six windows a floor, two large gabled dormers with cream boarded fronts, and at each end a tower of grey grit plaster with a strip of yellow brick, standing on pale columns over an entrance. The corner tower is cut at an angle to face the crossing. Signs, banners and the painted name of the house are left out. "
        "Seen: the front, the corner, and the side to ul. Polna at a slant. The left wall and the rear are estimates.", new)

    # --- 20
    o = _School(h)
    plaster, graphite, granite, pine = "#e4e2db", "#4d555a", "#55585b", "#a0602f"
    o.body(0.7, 10.3, 1.0, 12.0, 10.1, plinth_m=0.3)
    o.field("front", 0.7, 10.3, 0.0, 3.2, granite, lift=0.02)
    for low, high in ((3.2, 6.4), (6.4, 9.6)):
        o.block(3.3, 10.3, -1.0, 1.1, low, high, plaster)
    o.block(3.3, 10.3, -1.0, 4.0, 9.6, 11.9, plaster)
    o.block(0.7, 3.3, 1.0, 4.0, 9.6, 11.9, "#7a4a30")
    for y in (3.2, 6.35, 9.55):                                                     # floor slabs run round the open corner
        o.block(0.6, 10.4, -1.1, 1.2, y, y + 0.35, plaster)
        o.block(0.52, 10.48, -1.18, 1.2, y + 0.02, y + 0.1, "#9aa0a3")
        o.block(0.52, 10.48, -1.18, 1.2, y + 0.26, y + 0.35, "#9aa0a3")
    for y in (3.55, 6.7, 9.9):
        o.block(0.7, 1.1, -1.0, -0.6, y, y + 2.85 if y < 9 else 12.0, plaster)
        o.box("front", -1.0, 1.1, 3.3, 0, 0.04, y + 0.95, y + 1.02, "#8f979b")
        for k in range(3):
            o.box("front", -1.0, 1.1, 3.3, 0, 0.03, y + 0.2 + 0.25 * k, y + 0.24 + 0.25 * k, "#8f979b")
            o.block(0.72, 0.76, -0.6, 1.0, y + 0.2 + 0.25 * k, y + 0.24 + 0.25 * k, "#8f979b")
        o.block(0.72, 0.78, -0.6, 1.0, y + 0.95, y + 1.02, "#8f979b")
        pane(o, "front", 1.0, 1.4, 3.0, y + 0.1, y + 2.3, pine)
        pane(o, "front", -1.0, 4.15, 6.9, y + 0.15, y + 2.3, pine, panes=3)
        o.box("front", -1.0, 4.0, 7.05, 0.1, 0.14, y + 0.95, y + 1.0, "#8f979b")
        for k in range(3):
            o.box("front", -1.0, 4.0, 7.05, 0.1, 0.13, y + 0.2 + 0.22 * k, y + 0.24 + 0.22 * k, "#8f979b")
        pane(o, "front", -1.0, 8.0, 9.3, y + 0.85, y + 2.25, pine)
    o.roof("gable", "perpendicular", (0.7, 10.3, -1.0, 6.2), 11.9, 14.55, 0.25, color=graphite, gable=plaster, verge_m=[0.15, 0])
    o.roof("gable", "parallel", (0.7, 10.3, 1.0, 12.0), 10.6, 14.9, 0.15, color=graphite, gable=plaster, verge_m=0.05)
    o.roof("gable", "perpendicular", (3.2, 8.8, 8.0, 12.0), 11.4, 13.3, 0.15, color=graphite, gable=plaster, verge_m=[0, 0.1])
    o.block(3.2, 8.8, 9.0, 12.0, 10.0, 11.4, plaster)
    for a, b in ((0.7, 1.15), (4.0, 4.55), (7.0, 7.6), (9.8, 10.3)):
        o.block(a, b, -1.0, -0.45, 0, 3.2, granite)
    o.block(0.7, 10.3, -1.0, -0.6, 2.95, 3.2, granite)
    pane(o, "front", 1.0, 4.6, 6.4, 0.6, 2.7, pine)
    leaf(o, "front", 1.0, 8.75, 1.5, 0.2, 2.65, "#4a555b", pine)
    o.field("left", 1.0, 12.0, 0.0, 3.2, granite, lift=0.02)
    leaf(o, "left", 0.7, 2.6, 1.9, 0.2, 2.5, "#4a555b", pine)
    for y in (3.55, 6.7):
        pane(o, "left", 0.7, 3.9, 5.1, y + 0.85, y + 2.2, pine)
        pane(o, "left", 0.7, 9.6, 10.6, y + 0.85, y + 2.2, pine)
        for a in (1.6, 4.4, 7.4):
            pane(o, "back", 12.0, a, a + 1.4, y + 0.85, y + 2.2, pine)
    o.block(0.6, 0.75, 1.2, 6.0, 9.9, 12.3, graphite)                               # the attic is sheathed in dark sheet on this side
    o.box("front", -1.0, 9.95, 10.1, 0, 0.12, 0.2, 9.6, graphite)
    stack(o, 5.8, 4.4, 13.5, 15.7, (1.0, 0.6), "#8a8f92")
    add(o, 440236489, "Dom z podcieniem i loggiami, ul. Żabia 20", [22.9760569, 53.8432885], [[0.7, 10.3, 1.0, 12.0]],
        dict(wall=plaster, roof=graphite, plinth=granite),
        "9.6 x 13 m (1 m nearer to the street than the map), floors at 3.2, 6.4 and 9.6 m, gable to the street 14.6 m, ridge 14.9 m.",
        "a tall narrow white house with grey ledges between the floors: the ground floor of dark granite tiles stands back behind square pillars, loggias open the left corner on every floor, next to them a wide three-part French window and one ordinary window in honey-brown frames; the top floor is a gable under dark sheet. The banner on the first floor is left out. "
        "Seen: the front and the left side at a slant, the blank right wall. The rear is an estimate.",
        "a house of about 2005 to 2015 by its granite tiles, loggias and French windows.")
    return E


def _polna(h):
    """Ul. Polna from the crossing with ul. Żabia to its end. Number 8 is made by an earlier function."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight = _tools(h, "ul. Polna, Augustów")
    old, cube = "pre-1940 looks plausible", "a cube house of the 1970s or 80s by its shape"

    # --- 1
    o = _School(h)
    mauve, lilac, tile = "#b7a4a8", "#a08f97", "#7d5d55"
    o.body(0, 9.9, 1.6, 10.8, 6.4, plinth_m=0.3)
    o.roof("hip", "parallel", (0, 9.9, 1.6, 10.8), 6.4, 8.0, 0.35, color=tile)
    for side, line, a, b in (("front", 1.6, 0, 9.9), ("right", 9.9, 1.6, 10.8), ("left", 0, 1.6, 10.8)):
        o.field(side, a, b, 0.1, 3.5, lilac)
        o.box(side, line, a, b, 0, 0.3, 6.2, 6.4, "#4a3f3c")
    for a, b in ((3.5, 4.83), (6.7, 8.0)):
        pane(o, "front", 1.6, a, b, 1.6, 3.1)
        pane(o, "front", 1.6, a, b, 4.3, 5.75)
    for low in (1.6, 4.3):
        pane(o, "right", 9.9, 3.4, 4.8, low, low + 1.45)
        pane(o, "left", 0, 3.4, 4.6, low, low + 1.4)
        pane(o, "back", 10.8, 2.0, 3.4, low, low + 1.4)
        pane(o, "back", 10.8, 6.4, 7.8, low, low + 1.4)
        pane(o, "right", 9.9, 7.4, 9.6, low - 0.5, low + 1.45, glass="#3b4146")
    o.block(9.9, 10.9, 7.0, 10.0, 3.35, 3.5, "#8f8a86")
    o.rail("right", 9.9, 7.0, 10.0, 0.95, 3.5, "#4c4a48", 0.95, 0.14)
    o.block(-1.3, 0, 3.0, 5.4, 0, 2.7, "#cfd3d4", "#8d9699")
    stack(o, 4.8, 6.4, 7.0, 8.9, (1.2, 0.6), "#7c6a63")
    add(o, 250102556, "Dom, ul. Polna 1 (róg Żabiej)", [22.9757680, 53.8435644], [[0, 9.9, 1.6, 10.8]],
        dict(wall=mauve, roof=tile, plinth="#7e7377"),
        "9.9 x 9.2 m (1.6 m further back than the map), eaves 6.4 m, a low hipped roof up to 8 m.",
        "a plain two-storey block in greyish mauve plaster, a shade darker on the ground floor, with two windows a floor to the right of the middle, a low brown hipped roof and a clipped hedge of creeper in front. Seen: the front (August 2024) and part of the side to ul. Żabia with its recessed balcony. The left side and the rear are estimates.", cube + ".", base=0.2)

    # --- 2
    o = _School(h)
    pink, white, eternit = "#c39a86", "#e9e6e0", "#8f9090"
    o.body(0.3, 17.9, 0.2, 12.8, 4.9, plinth_m=0.8)
    o.roof("gable", "parallel", (0.3, 17.9, 0.2, 12.8), 4.9, 8.85, 0.35, color=eternit, gable=white, verge_m=0.12)
    o.field("left", 0.2, 12.8, 0.0, 4.9, white)
    for a, b in ((2.8, 3.7), (4.87, 5.83), (7.07, 8.05), (9.25, 10.18), (11.23, 12.13), (13.8, 14.6), (16.2, 17.1)):
        pane(o, "front", 0.2, a, b, 1.8, 3.2, transom=0.55)
        o.box("front", 0.2, a - 0.08, b + 0.08, 0, 0.16, 1.68, 1.77, "#4c4743")
    for a, b, y in ((0.3, 6.4, 4.1), (6.4, 13.2, 4.15), (13.2, 17.9, 4.05)):         # a ledge that jumps at the old party lines
        o.box("front", 0.2, a, b, 0, 0.1, y - 0.12, y, "#d2b7a6")
    o.box("front", 0.2, 0.3, 17.9, 0, 0.2, 4.6, 4.85, "#d8c3b4")
    o.box("front", 0.2, 0.3, 17.9, 0.2, 0.36, 4.75, 4.88, "#5d6163")
    o.box("front", 0.2, 8.4, 8.68, 0, 0.04, 2.8, 3.15, "#33356a")
    for a, b, low, high in ((6.35, 6.65, 7.6, 8.3), (7.45, 8.2, 5.8, 6.75), (5.7, 6.45, 5.45, 6.75), (4.25, 5.0, 5.45, 6.75), (2.9, 3.25, 5.5, 6.35), (9.6, 9.95, 5.6, 6.4), (8.1, 8.9, 2.5, 3.85), (2.5, 3.2, 2.6, 3.8)):
        pane(o, "left", 0.3, a, b, low, high, panes=1 if b - a < 0.5 else 2)
        o.box("left", 0.3, a - 0.06, b + 0.06, 0, 0.12, low - 0.1, low - 0.02, "#7a4a38")
    leaf(o, "left", 0.3, 5.4, 0.9, 0.3, 2.4, "#5a4636")
    lean(o, "left", 0.3, -0.6, 4.6, 6.2, 3.0, 2.6, "#7a4a38", 0.1)
    o.box("left", 0.3, 0.2, 12.8, 0, 0.04, 4.6, 4.95, white)
    for a in (2.0, 5.0, 9.0, 12.5, 15.4):
        pane(o, "back", 12.8, a, a + 1.0, 1.8, 3.2, transom=0.55)
    stack(o, 6.9, 6.6, 8.0, 9.7, (1.35, 0.6), "#5b4a42")
    stack(o, 12.5, 6.6, 8.0, 9.7, (1.35, 0.6), "#5b4a42")
    skylight(o, "back", 12.8, 2.6, 3.4, 4.6, 4.9, 0.63)
    add(o, 244874001, "Długi dom z białym szczytem, ul. Polna 2", [22.9761908, 53.8438380], [[0.3, 17.9, 0.2, 12.8]],
        dict(wall=pink, roof=eternit, plinth="#8f8d88"),
        "17.6 x 12.6 m, eaves 4.9 m, ridge 8.85 m along the street.",
        "a long low house standing right on the pavement: faded pink plaster over a grey plinth, seven tall windows, a stepped ledge under the eaves, a shallow roof of grey corrugated sheets with two dark brick chimneys, and a plain white gable to the side with small scattered windows. The creeper that covers the corner is left out. Seen: the front and the left gable. The rear is an estimate.",
        old + ": a long low town house on the old building line, deep under one roof, with small-paned windows.")

    # --- 3
    o = _School(h)
    maroon, boards = "#54292a", "#4a2325"
    o.body(0, 7.2, 1.3, 9.6, 3.0, plinth_m=0.2, pattern="timber")
    o.roof("gable", "parallel", (0, 7.2, 1.3, 7.7), 3.0, 5.9, 0.35, color=eternit, gable=maroon, pattern="timber", verge_m=0.2)
    o.roof("gable", "perpendicular", (0, 7.2, 4.6, 9.6), 3.0, 5.7, 0.35, color=eternit, gable=maroon, pattern="timber", verge_m=[0, 0.2])
    o.box("front", 1.3, 0, 7.2, 0, 0.05, 0.2, 1.1, boards, pattern="timber_upright")
    o.box("front", 1.3, 0, 7.2, 0, 0.08, 1.1, 1.18, boards)
    for a, b in ((0.95, 1.82), (5.05, 5.92)):
        pane(o, "front", 1.3, a, b, 1.2, 2.45, panes=1)
    _gablet(o, 2.1, 4.75, 0, 1.4, 0, 2.4, 2.95, boards, "#7c7a78", 0.15, pattern="timber_upright")
    for a, b in ((2.4, 2.8), (3.95, 4.35)):
        pane(o, "front", 0, a, b, 1.2, 2.1, panes=1)
    leaf(o, "front", 0, 3.35, 0.95, 0.3, 2.25, "#3f1d1f", "#3f1d1f", steps=1)
    pane(o, "right", 7.2, 4.1, 4.8, 3.6, 4.5)
    pane(o, "right", 7.2, 5.6, 6.5, 1.2, 2.4)
    pane(o, "left", 0, 4.4, 5.2, 1.2, 2.4)
    pane(o, "back", 9.6, 2.0, 2.9, 1.2, 2.4)
    stack(o, 3.4, 4.6, 5.0, 6.4, (0.5, 0.5), "#6b5048")
    add(o, 250102551, "Drewniany domek z gankiem, ul. Polna 3", [22.9753483, 53.8432905], [[0, 7.2, 1.3, 9.6], [2.1, 4.75, 0, 1.3]],
        dict(wall=maroon, roof=eternit, plinth="#6d6a66"),
        "7.2 x 8.3 m with a porch 2.65 m wide, eaves 3 m, ridge 5.9 m along the street, a lower wing behind.",
        "a small cottage clad in dark red-brown boards under a steep corrugated roof, with a closed porch under its own little gable in the middle of the front, narrow windows beside its door and one window on each side. Seen: the front (August 2024) and the right gable. The left side and the rear wing are estimates after the orthophoto.",
        old + ": a symmetrical wooden cottage with a middle porch.")

    # --- 3A, sheds
    o = _School(h)
    grey = "#98938a"
    o.body(0.9, 4.9, 0.2, 6.6, 3.2, color=grey)
    o.roof("gable", "perpendicular", (0.9, 4.9, 0.2, 6.6), 3.2, 4.6, 0.2, color=eternit, gable=grey)
    o.block(0.2, 5.2, 6.6, 8.5, 0, 2.6, grey, "#a9b4ba")
    o.block(0.3, 3.8, 8.5, 13.6, 0, 2.7, grey, eternit)
    leaf(o, "right", 4.9, 2.4, 2.0, 0.1, 2.2, "#6e665b", "#6e665b")
    add(o, 1135268086, "Budynek gospodarczy, ul. Polna 3A", [22.9754192, 53.8433368], [[0.9, 4.9, 0.2, 6.6], [0.2, 5.2, 6.6, 8.5], [0.3, 3.8, 8.5, 13.6]],
        dict(wall=grey, roof=eternit, plinth=grey), "three low sheds in a row, 2.6 to 4.6 m high.",
        "a row of grey outbuildings behind number 3. Hardly visible from the street: only their roofs are known, from the orthophoto and the survey. Walls, colour and the door are estimates.", "not estimated; plain sheds.")

    # --- 4
    o = _School(h)
    logs, sheet = "#4d382c", "#7c4a3e"
    o.body(0.15, 8.35, 0, 17.9, 3.2, plinth_m=0.85, pattern="timber")
    o.roof("half_hip", "perpendicular", (0.15, 8.35, 0, 17.9), 3.2, 6.75, 0.3, color=sheet, gable=logs, pattern="timber", hip_from=0.78, verge_m=0.3)
    for a, b in ((1.25, 2.3), (5.6, 6.65)):
        pane(o, "front", 0, a, b, 1.8, 2.85, casing="#d9d6cf", wide=0.13, panes=1)
    pane(o, "front", 0, 3.55, 4.7, 4.4, 4.9, casing="#d9d6cf", wide=0.13, panes=1)
    o.box("front", 0, 0.1, 8.4, 0, 0.12, 3.25, 3.38, "#6b4a3c")
    o.box("front", 0, 0.1, 8.4, 0, 0.14, 0.82, 0.95, "#6b4a3c")
    o.box("front", 0, 0.15, 8.35, 0, 0.04, 0.95, 1.65, logs, pattern="timber_upright")
    for t in (0.25, 8.25):
        o.box("front", 0, t - 0.11, t + 0.11, 0, 0.07, 0.95, 3.2, "#3f2d24")
    for d in (2.6, 6.4, 11.0, 14.6):
        pane(o, "right", 8.35, d, d + 1.0, 1.75, 2.85, casing="#d9d6cf", wide=0.1)
        pane(o, "left", 0.15, d, d + 1.0, 1.75, 2.85, casing="#d9d6cf", wide=0.1)
    leaf(o, "left", 0.15, 9.4, 0.95, 0.85, 2.8, "#5b4030", "#3f2d24", steps=3)
    o.block(8.35, 9.6, 8.4, 10.8, 0, 2.5, logs, sheet)
    stack(o, 4.3, 10.4, 6.0, 7.5, (0.5, 1.5), "#7c6f64")
    add(o, 250102564, "Dom z bali szczytem do ulicy, ul. Polna 4", [22.9754351, 53.8433472], [[0.15, 8.35, 0, 17.9]],
        dict(wall=logs, roof=sheet, plinth="#a3967f"),
        "8.2 x 17.9 m, gable to the street, eaves 3.2 m, ridge 6.75 m with a small clipped end.",
        "an old unpainted wooden house, its boards weathered dark brown, with its clipped gable right on the pavement: two windows and a small attic window in white casings, upright boards below the sills, a foundation of rough plastered stone and a roof of red-brown seamed sheet. Seen: the front (August 2025) and the beginning of both sides. The windows further back, the door and the rear are estimates.",
        old + ": a long narrow wooden house with a clipped gable to the street, never reclad.")

    # --- 9
    o = _School(h)
    chalk, red = "#e3e1dc", "#b5493b"
    o.body(2.8, 12.4, 4.4, 17.3, 7.8, plinth_m=0.5)
    o.body(0.1, 2.8, 10.8, 17.2, 7.8, plinth_m=0.5)
    o.roof("gable", "parallel", (2.8, 12.4, 4.4, 17.3), 7.8, 10.2, 0.3, color=red, gable=chalk, verge_m=0.15)
    slope(o, -0.1, 2.9, 17.5, 10.7, 7.75, 10.2, chalk, red, floor=7.5)
    o.block(5.5, 12.2, 0, 4.4, 0, 4.0, chalk, "#8e9396")
    o.rail("front", 0, 5.5, 12.2, 0.0, 4.0, "#5a5d5f", 1.0, 0.16)
    o.block(6.1, 12.2, 17.3, 20.2, 0, 4.4, chalk, "#7c8083")
    for a, b in ((3.4, 4.8), (6.4, 7.8), (9.4, 11.4)):
        pane(o, "front", 4.4, a, b, 5.0, 6.5)
    for a, b in ((6.4, 7.8), (9.4, 10.8)):
        pane(o, "front", 0, a, b, 1.6, 3.0)
    for d in (9.6, 10.9):
        pane(o, "right", 12.4, d, d + 0.75, 7.4, 8.1, panes=1)
    for d in (6.6, 13.6):
        for low in (1.7, 4.6):
            pane(o, "right", 12.4, d, d + 1.2, low, low + 1.4)
    for a in (1.6, 4.6, 9.4):
        pane(o, "back", 17.3, a, a + 1.3, 4.8, 6.2)
    stack(o, 9.6, 12.8, 9.4, 11.0, (2.2, 0.6), "#c7c2b9")
    stack(o, 3.2, 10.9, 9.6, 11.2, (0.6, 0.6), "#c7c2b9")
    add(o, 250102550, "Biały dom w ogrodzie, ul. Polna 9", [22.9748614, 53.8429484], [[2.8, 12.4, 4.4, 17.3], [0.1, 2.8, 10.8, 17.2], [5.5, 12.2, 0, 4.4], [6.1, 12.2, 17.3, 20.2]],
        dict(wall=chalk, roof=red, plinth="#a5a39d"),
        "9.6 to 12.3 x 12.9 m with low parts 4 m high at the front and 4.4 m at the back, eaves 7.8 m, ridge 10.2 m along the street.",
        "a two-storey house of whitewashed blocks under a low red sheet roof, hidden from the street by an overgrown garden. Seen: only the upper part of its right gable over the hedge of number 11, with two small attic windows and a window on each floor. The front with its terrace, the left side and the rear are estimates after the orthophoto and the survey.",
        "post-war.")

    # --- 10
    o = _School(h)
    lime, slate, shutter = "#e4e2d8", "#4f565b", "#6a3f2e"
    o.body(-0.9, 5.3, 0, 9.4, 7.6, plinth_m=0.6)
    o.body(5.3, 11.0, 1.0, 9.4, 6.6, plinth_m=0.6)
    o.block(5.2, 5.6, 0, 1.0, 0, 7.0, lime)
    o.roof("gable", "parallel", (-2.2, 5.3, 0, 9.4), 7.5, 11.0, 0.45, color=slate, gable=lime, verge_m=[0.1, 0.0])
    slope(o, 5.3, 11.4, 9.8, 4.7, 7.2, 11.0, lime, slate)
    o.roof("gable", "perpendicular", (5.3, 10.7, 1.0, 4.8), 7.1, 10.95, 0.1, color=slate, gable=lime, verge_m=[1.75, 0])
    for k in range(24):                                                             # the long slope running down over the terrace
        t = 10.6 + 0.1 * k
        o.block(t, t + 0.1, -0.75, 6.3, 7.0 - 0.137 * k, 7.35 - 0.137 * k, slate)
    for t in (10.9, 12.6):
        o.block(t - 0.07, t + 0.07, 0.05, 0.2, 0.6, 4.9, "#3f4548")
    o.block(5.3, 11.0, 0, 1.0, 4.75, 5.05, lime)
    o.block(5.3, 12.8, 0, 6.0, 0, 0.9, "#b8b4a9")
    o.block(9.9, 11.0, 0.05, 1.1, 5.05, 7.0, lime)
    o.rail("front", 0, 5.6, 9.9, 0.0, 5.05, "#3f4548", 1.0, 0.13)
    o.rail("front", 0, 5.6, 12.6, 0.0, 0.9, "#3f4548", 1.05, 0.13)
    pane(o, "front", 0, 1.4, 3.55, 3.0, 4.5)
    for a, b in ((0.4, 1.15), (3.6, 4.2)):
        o.box("front", 0, a, b, 0, 0.08, 2.7, 4.6, shutter, pattern="timber")
    pane(o, "front", 1.0, 7.1, 9.1, 5.1, 7.4)
    pane(o, "front", 1.0, 7.05, 7.85, 1.0, 4.4, panes=1)
    pane(o, "front", 1.0, 7.95, 9.15, 3.0, 4.4, panes=1)
    for a, b, low, high in ((6.4, 7.0, 5.4, 7.7), (9.25, 9.85, 5.4, 7.7), (6.4, 6.95, 2.6, 4.6), (9.4, 10.0, 2.6, 4.6)):
        o.box("front", 1.0, a, b, 0, 0.08, low, high, shutter, pattern="timber")
    _arcade(o, [(-3.2, -1.5)], 0, 0.35, 3.4, 4.6, 4.8, lime)                        # arcaded terrace at the left gable
    o.block(-3.9, -3.2, 0, 0.35, 0, 4.6, lime)
    o.block(-1.5, -0.9, 0, 0.35, 0, 5.4, lime)
    o.block(-3.9, -0.9, 8.6, 9.0, 0, 4.6, lime)
    lean(o, "left", -0.9, -4.2, 0, 9.0, 5.6, 4.6, slate, 0.15)
    o.rail("front", 0, -3.2, -1.5, -0.1, 0.9, "#3f4548", 1.0, 0.13)
    o.block(-2.0, -0.9, 0.2, 9.2, 4.95, 5.15, lime)
    o.rail("left", -0.9, 0.2, 9.2, 1.0, 5.15, "#3f4548", 1.0, 0.16)
    pane(o, "left", -0.9, 3.2, 4.3, 5.3, 7.3)
    o.box("left", -0.9, 2.6, 3.1, 0, 0.08, 5.3, 7.3, shutter, pattern="timber")
    o.box("left", -0.9, 4.4, 4.9, 0, 0.08, 5.3, 7.3, shutter, pattern="timber")
    pane(o, "left", -0.9, 2.6, 5.0, 1.0, 3.3, panes=3)
    for a in (0.4, 3.4, 7.2):
        pane(o, "back", 9.4, a, a + 1.4, 5.0, 6.4)
        pane(o, "back", 9.4, a, a + 1.4, 2.2, 3.6)
    stack(o, 5.1, 3.6, 9.5, 12.2, (0.6, 0.6), "#7c776f")
    add(o, 439567092, "Dom z okiennicami i stromym szczytem, ul. Polna 10", [22.9743406, 53.8425659], [[-0.9, 5.3, 0, 9.4], [5.3, 11.0, 1.0, 9.4]],
        dict(wall=lime, roof=slate, plinth="#b8b4a9"),
        "11.9 x 9.4 m (wider to the right than the map), eaves 7.5 m, ridges 11 m; the right slope runs down to 4 m.",
        "a cream villa with brown shutters: a smooth left half under a graphite roof, and a right half with a very steep gable whose long right slope runs far down over the terrace on posts, with a balcony set into it; an arcaded terrace leans against the left gable and the chimney is clad in stone. Seen: the front and the left side over a tall hedge. The rear is an estimate.",
        "a house of the 1980s rebuilt recently, by its shape and fresh finish.")

    # --- 11 and its right half
    ash, umber = "#8b8378", "#6f665c"

    def half(o, flip):
        """Both halves of number 11 share one roof; `flip` gives the right one."""
        w = 7.1 if flip else 6.6
        x = (lambda t: w - t) if flip else (lambda t: t)
        rect = lambda a, b, *rest: (*sorted((x(a), x(b))), *rest)
        o.body(0, w, 0, 10.6, 8.0, plinth_m=1.1)
        t0, t1 = sorted((x(3.2), x(w)))
        o.body(t0, t1, 10.6, 14.6, 6.8, plinth_m=1.1)
        slope(o, t0, t1, 14.8, 10.5, 6.8, 8.1, ash, "#9a9088")
        o.roof("gable", "parallel", (0, w, 0, 10.6), 8.1, 10.0, 0.35, color="#8a7068", gable=ash, verge_m=[0.0, 0.1] if flip else [0.1, 0.0])
        o.box("front", 0, 0, w, 0, 0.2, 7.5, 7.95, "#c9c5bb")
        a, b = rect(0, 0.35)
        o.box("front", 0, a, b, 0, 0.06, 1.1, 7.5, umber)
        o.field("front", *rect(2.9, w), 1.1, 4.0, umber)
        for p, q in ((0.9, 2.75),):
            for low, high in ((2.15, 3.6), (5.0, 6.5)):
                pane(o, "front", 0, *rect(p, q), low, high, "#6a4a34")
        pane(o, "front", 0, *rect(3.9, 5.5), 2.15, 3.6, "#6a4a34")
        pane(o, "front", 0, *rect(3.75, 5.6), 4.35, 6.5, "#6a4a34", panes=3)
        o.block(*rect(2.4, w), -1.1, 0, 3.95, 4.1, "#8f887d")
        o.rail("front", 0, *rect(2.4, w), 1.05, 4.1, "#5b4a3e", 1.0, 0.13)
        pane(o, "front", 0, *rect(4.2, 5.2), 0.35, 0.85, "#6a4a34")
        side, line = ("right", w) if flip else ("left", 0)
        for d in (3.0, 7.0):
            for low in (2.3, 5.1):
                pane(o, side, line, d, d + 0.9, low, low + 1.2, "#6a4a34")
        leaf(o, side, line, 5.4, 1.0, 1.1, 3.1, "#5b4a3e", "#6a4a34", steps=3)
        for low in (2.2, 5.0):
            pane(o, "back", 14.6, (t0 + t1) / 2 - 0.8, (t0 + t1) / 2 + 0.8, low, low + 1.4, "#6a4a34")
            pane(o, "back", 10.6, *rect(0.9, 2.4), low, low + 1.4, "#6a4a34")
        stack(o, x(3.0), 7.9, 8.4, 11.1, (1.0, 0.6), "#8f7a6a")

    for way, anchor, flip, note in ((439567111, [22.9746946, 53.8428259], False, "left"), (439567129, [22.9746350, 53.8427821], True, "right")):
        o = _School(h)
        half(o, flip)
        w = 7.1 if flip else 6.6
        add(o, way, "Dom bliźniaczy, ul. Polna 11" + (" (prawa połowa)" if flip else ""), anchor, [[0, w, 0, 10.6], [0, w - 3.2, 10.6, 14.6] if flip else [3.2, w, 10.6, 14.6]],
            dict(wall=ash, roof="#8a7068", plinth="#5d5750"),
            f"the {note} half of a house 13.7 x 10.6 m, eaves 8.1 m, ridge 10 m along the street, a lower wing 4 m deep behind.",
            ("a two-household block in brownish grey plaster with a darker ground floor, brown windows, a pale band under the eaves and one long balcony across the middle. Seen: the front, its middle and right upper part behind a tall spruce, where the windows repeat the left half. The sides and the rear are estimates. ")
            + ("The map gives this half no address; it shares the front with number 11." if flip else ""), cube + ".")

    # --- 13
    o = _School(h)
    fern, rust = "#7f9181", "#a5604c"
    o.body(0, 10.4, 0, 9.6, 8.1, plinth_m=0.7)
    o.roof("hip", "parallel", (0, 10.4, 0, 9.6), 8.1, 10.0, 0.35, color=rust)
    o.field("left", 0, 9.6, 0.7, 8.1, "#b3b996")
    o.box("front", 0, 0, 10.4, 0, 0.33, 7.95, 8.1, "#5a4038")
    for a, b in ((1.45, 3.35), (7.0, 8.9)):
        for low, high in ((2.1, 3.45), (5.0, 6.3)):
            pane(o, "front", 0, a, b, low, high, transom=0.0)
        pane(o, "front", 0, a + 0.95, b - 0.2, 7.0, 7.5, panes=1)
    for low in (2.3, 5.2):
        pane(o, "left", 0, 5.6, 6.0, low, low + 1.2, panes=1)
        pane(o, "right", 10.4, 3.4, 4.8, low, low + 1.4)
        for a in (1.8, 6.8):
            pane(o, "back", 9.6, a, a + 1.4, low, low + 1.4)
    o.block(3.8, 8.0, 9.6, 12.0, 0, 4.3, fern, "#9b978f")
    _panels(o, 7.6, 9.9, 2.6, 6.4, 8.1, 0, 0.39)
    stack(o, 3.2, 4.6, 9.0, 11.0, (0.9, 0.6), "#c79a5f")
    add(o, 439567084, "Dom, ul. Polna 13", [22.9744816, 53.8426695], [[0, 10.4, 0, 9.6], [3.8, 8.0, 9.6, 12.0]],
        dict(wall=fern, roof=rust, plinth="#5f645c"),
        "10.4 x 9.6 m, eaves 8.1 m, a low hipped roof up to 10 m.",
        "a tall block in grey-green plaster with a paler yellowish side wall, a low red-brown roof and a yellow brick chimney. Seen: the left third of the front and the left side; the rest stands behind two big spruces and repeats the same windows as an estimate, as do the other sides.", cube + ".")

    # --- 12
    o = _School(h)
    milk, rusty, sand, eaves = "#dfdfdc", "#8a4234", "#c8b596", "#8a6446"
    o.body(0, 9.3, 0, 12.2, 4.4, plinth_m=1.8)
    o.body(0, 9.3, 1.0, 12.2, 5.4, plinth_m=0.1)
    o.body(9.3, 10.3, 3.4, 8.0, 7.2, plinth_m=1.8)
    o.block(-0.6, 9.9, 4.2, 8.2, 5.0, 7.2, milk)
    o.roof("half_hip", "perpendicular", (0, 9.3, 1.0, 12.2), 5.3, 9.65, 0.5, color=rusty, gable=milk, hip_from=0.58, verge_m=[0.95, 0.4])
    o.roof("hip", "parallel", (-0.8, 10.3, 3.9, 8.6), 7.2, 9.35, 0.3, color=rusty)
    o.block(4.4, 4.9, 0.1, 1.0, 4.4, 7.8, milk)
    o.block(2.3, 7.0, 0.1, 1.0, 7.75, 7.9, eaves)
    o.block(4.9, 9.2, -0.15, 1.0, 4.3, 4.5, "#b9b5ad")
    o.rail("front", -0.1, 4.9, 9.2, 0.0, 4.5, "#8a4f45", 1.05, 1.0)
    for y in (4.75, 5.15):
        o.box("front", -0.1, 4.9, 9.2, 0, 0.04, y, y + 0.05, "#8a4f45")
    pane(o, "front", 1.0, 5.15, 5.9, 5.4, 6.6, panes=1, transom=0.5)
    pane(o, "front", 1.0, 5.95, 6.5, 4.6, 6.6, panes=1, transom=0.5)
    for a, b in ((2.95, 3.6), (5.05, 5.8)):
        o.box("front", 1.0, a, b, 0, 0.06, 7.3, 7.65, "#5a2c28")
    for a, b in ((2.9, 4.1), (5.43, 6.55)):
        pane(o, "front", 0, a, b, 2.7, 3.9, panes=3, transom=0.5)
        o.box("front", 0, a - 0.08, b + 0.08, 0, 0.14, 2.56, 2.66, "#a3604c")
        pane(o, "front", 0, a, b, 0.8, 1.5, panes=3, transom=0.5, frame="#d8d4c8")
    pane(o, "front", 1.0, 1.6, 3.2, 4.9, 6.2)
    o.box("front", 0, 8.35, 8.65, 0, 0.05, 3.45, 3.75, "#33356a")
    pane(o, "right", 10.3, 4.4, 4.9, 3.2, 4.1, panes=1)
    pane(o, "right", 10.3, 5.6, 6.8, 5.4, 6.6)
    for d in (2.0, 9.6):
        pane(o, "right", 9.3, d, d + 1.1, 2.7, 3.9)
        pane(o, "left", 0, d, d + 1.2, 2.7, 3.9)
    pane(o, "left", -0.6, 5.4, 6.8, 5.4, 6.6)
    for a in (1.6, 6.0):
        pane(o, "back", 12.2, a, a + 1.4, 2.7, 4.0)
    pane(o, "back", 12.2, 3.8, 5.2, 5.4, 6.8)
    stack(o, 7.4, 3.4, 6.8, 10.1, (1.0, 0.6), "#b9b2a5")
    stack(o, 2.0, 9.2, 6.8, 10.2, (1.2, 0.6), "#b9b2a5")
    skylight(o, "front", 3.9, 4.0, 1.2, 1.9, 7.2, 0.91)
    add(o, 439567029, "Dom z naczółkiem i balkonem, ul. Polna 12", [22.9739237, 53.8422597], [[0, 9.3, 0, 12.2], [9.3, 10.3, 3.4, 8.0]],
        dict(wall=milk, roof=rusty, plinth=sand),
        "9.3 x 12.2 m with a bay 1 m deep on the right, gable to the street, ridge 9.65 m, lower eaves 5.3 m, a cross roof with eaves at 7.2 m.",
        "a white house on a tall beige basement with barred windows, under a red tile roof whose clipped gable hangs low over the street side on a boarded soffit; the upper floor steps back behind a balcony with a thin brown rail. Seen: the right half of the front and the right side at a slant. The left half stands behind a fruit tree; its windows, the left side and the rear are estimates.",
        "a house of the 1970s or 80s by its basement, balcony and broken roof.")

    # --- 12A
    o = _School(h)
    vanilla, shingle = "#e2dcc6", "#4d4644"
    o.body(0, 9.6, 0, 8.6, 4.2, plinth_m=0.4)
    o.roof("half_hip", "parallel", (0, 9.6, 0, 8.6), 4.2, 7.8, 0.4, color=shingle, gable=vanilla, hip_from=0.62, verge_m=0.3)
    for d0, d1, face in ((-0.02, 4.0, "front"), (8.62, 4.6, "back")):
        slope(o, 2.9, 6.6, d0, d1, 6.0, 7.3, vanilla, shingle, floor=4.0)
        for x, y in ((3.4, 4.4), (5.1, 6.1)):
            pane(o, face, d0, x, y, 4.75, 5.7)
    for a, b, low, high in ((1.4, 2.9, 1.6, 3.1), (4.4, 5.9, 1.6, 3.1), (7.2, 8.4, 1.6, 3.1)):
        pane(o, "front", 0, a, b, low, high)
        pane(o, "back", 8.6, a, b, low, high)
    for d in (2.6, 4.9):
        pane(o, "left", 0, d, d + 1.0, 4.6, 5.9)
        pane(o, "right", 9.6, d, d + 1.0, 4.6, 5.9)
    leaf(o, "left", 0, 4.2, 1.0, 0.4, 2.5, "#4d4644", steps=2)
    stack(o, 6.9, 5.2, 7.0, 8.7, (0.6, 0.9), "#9c8f80")
    add(o, 439567081, "Dom za lipami, ul. Polna 12A", [22.9736710, 53.8420741], [[0, 9.6, 0, 8.6]],
        dict(wall=vanilla, roof=shingle, plinth="#a39a88"),
        "9.6 x 8.6 m, eaves 4.2 m, ridge 7.8 m along the street, gables clipped, a wide low dormer on both slopes.",
        "a low cream house under a steep dark brown shingle roof with clipped gables, behind a row of clipped limes. Seen: the left end of the front and the left gable with its two attic windows. The rest of the front, the right gable and the rear are estimates; the dormers are known from the orthophoto and the survey.",
        "a house of the 1990s or 2000s by its shingles and shape.")

    # --- 14
    o = _School(h)
    dove, tile = "#b4b4b2", "#6b4e46"
    o.body(-0.4, 9.0, -0.3, 9.7, 7.0, plinth_m=1.0)
    o.roof("hip", "parallel", (-0.4, 9.0, -0.3, 9.7), 7.05, 9.6, 0.4, color=tile)
    o.box("front", -0.3, -0.4, 9.0, 0, 0.36, 6.95, 7.07, "#3f3836")
    for low, high in ((2.2, 3.4), (4.75, 6.05)):
        pane(o, "front", -0.3, 4.7, 6.65, low, high)
        o.box("front", -0.3, 4.65, 6.7, 0, 0.12, low - 0.1, low - 0.03, "#5a5048")
    pane(o, "front", -0.3, 5.28, 6.05, 6.35, 6.8, panes=1)
    o.text("front", -0.3, 8.1, 3.15, 0.28, "14", "#3c3c3c", out=0.05, bold=2)
    lean(o, "left", -0.4, -2.4, 0.8, 9.4, 4.9, 3.9, "#8a8783", 0.15)
    for d in (0.95, 5.0, 9.2):
        o.block(-2.3, -2.2, d, d + 0.1, 0, 3.9, "#e4e2dc")
    leaf(o, "left", -0.4, 4.4, 1.0, 1.0, 3.1, "#5a4636", steps=3)
    for d, low in ((1.6, 2.2), (1.6, 4.75), (6.4, 4.75)):
        pane(o, "left", -0.4, d, d + 1.4, low, low + 1.3)
    for d in (2.0, 6.2):
        for low in (2.2, 4.75):
            pane(o, "right", 9.0, d, d + 1.4, low, low + 1.3)
            pane(o, "back", 9.7, d, d + 1.4, low, low + 1.3)
    _panels(o, 2.2, 6.6, 0.6, 2.8, 7.05, -0.3, 0.51)
    stack(o, 4.0, 7.0, 8.3, 10.4, (0.7, 0.7), "#8a5a48")
    add(o, 439567060, "Dom, ul. Polna 14", [22.9733464, 53.8418379], [[-0.4, 9.0, -0.3, 9.7]],
        dict(wall=dove, roof=tile, plinth="#8f7f78"),
        "9.4 x 10 m, eaves 7.05 m, a hipped roof up to 9.6 m.",
        "a smooth pale grey block with a single window on each floor and a tiny attic window, all right of the middle, a low dark-edged roof with solar panels, a rubble-stone basement and a porch roof on white posts along the left side, behind a row of thujas. Seen: the front. The windows of the other sides and the porch door are estimates.", cube + ", insulated lately.")

    # --- 14A
    o = _School(h)
    custard, brick = "#d9c79b", "#94503f"
    o.body(0, 12.5, 1.2, 8.3, 5.1, plinth_m=0.4)
    o.roof("gable", "parallel", (0, 12.5, 1.2, 8.3), 5.1, 7.1, 0.35, color=brick, gable=custard, verge_m=0.3)
    for a, b in ((0.3, 3.6), (9.0, 12.3)):
        _gablet(o, a, b, 0.9, 4.6, 0, 5.2, 6.65, custard, brick, 0.4)
    o.shape("front", 0.9, [(10.0, 5.45), (11.3, 5.45), (10.65, 6.1)], "#4a555b", out=0.05, rows=8)
    o.block(0.2, 12.4, -0.9, 1.2, 0, 2.3, "#a99d88", "#9a958c")
    o.rail("front", -0.85, 0.2, 12.4, 0.0, 2.3, "#5b4636", 0.95, 0.16)
    o.box("front", -0.85, 0.3, 12.3, 0.03, 0.22, 2.95, 3.3, "#b7392f")               # the geraniums along the terrace
    slope(o, 3.2, 9.2, -0.7, 1.4, 4.4, 5.1, custard, brick)
    for t in (3.4, 6.2, 9.0):
        o.block(t - 0.06, t + 0.06, -0.6, -0.48, 2.3, 4.45, "#5b4636")
    for a, b in ((1.2, 2.5), (10.0, 11.3)):
        pane(o, "front", 0.9, a, b, 3.1, 4.4)
    for a in (4.4, 7.4):
        pane(o, "front", 1.2, a, a + 1.2, 3.1, 4.4)
    leaf(o, "front", 1.2, 6.5, 0.95, 2.3, 4.4, "#5a4030")
    for a in (1.6, 5.4, 9.4):
        pane(o, "back", 8.3, a, a + 1.2, 3.0, 4.3)
    stack(o, 7.1, 4.2, 6.4, 8.0, (1.4, 0.6), "#9a5140")
    add(o, 1135268057, "Dom z tarasem w pelargoniach, ul. Polna 14A", [22.9735156, 53.8419609], [[0, 12.5, 1.2, 8.3], [0.2, 12.4, -0.9, 1.2]],
        dict(wall=custard, roof=brick, plinth="#a99d88"),
        "12.5 x 7.1 m, eaves 5.1 m, ridge 7.1 m along the street, two small front gables, a terrace about 2.3 m up.",
        "a low custard-coloured house behind number 14 with a red-brown sheet roof, a small gable with a triangular window at each end of the front and a long raised terrace under a pent roof, full of red geraniums. Seen: the front from 25 m away between trees. The left gable, the height of the terrace, the sides and the rear are estimates.",
        "post-war by its shape.")

    # --- 17
    o = _School(h)
    siding, clinker, tile = "#d4d2ca", "#6e382f", "#8a6258"
    o.body(0, 9.1, 1.8, 10.6, 7.8, plinth_m=1.1, pattern="timber")
    o.body(0, 9.1, 10.6, 14.1, 6.6, plinth_m=1.1, pattern="timber")
    o.roof("hip", "parallel", (0, 9.1, 1.8, 10.6), 7.85, 9.95, 0.35, color=tile)
    slope(o, -0.2, 9.3, 14.3, 10.4, 6.6, 7.9, siding, tile)
    o.block(3.6, 8.9, 0, 1.8, 0, 3.75, siding)
    o.j.blocks[-1]["pattern"] = "timber"
    for a, b in ((1.0, 2.15), (5.2, 6.8)):
        line = 1.8 if a < 3 else 0
        o.field("front", a - 0.35, b + 0.35, 1.2, 3.75, clinker, pattern="brick", lift=0.03) if line else o.box("front", 0, a - 0.35, b + 0.35, 0, 0.04, 1.2, 3.7, clinker, pattern="brick")
        pane(o, "front", line, a, b, 2.0, 3.35)
    o.box("front", 0, 3.6, 8.9, 0, 0.1, 3.75, 4.05, clinker)
    o.block(3.5, 9.0, -0.1, 1.8, 3.75, 4.05, clinker)
    o.rail("front", -0.05, 3.6, 8.9, 0.0, 4.05, "#4a3f3a", 0.95, 0.14)
    _crest(o, -0.4, 1.8, _bow(3.3, 9.2, 6.45, 6.85, 16), 6.4, "#3f3431", 0.4)
    for t in (3.6, 8.8):
        o.block(t - 0.06, t + 0.06, -0.1, 0.02, 4.05, 6.4, "#3f3431")
    pane(o, "front", 1.8, 1.2, 2.5, 4.9, 6.25)
    pane(o, "front", 1.8, 4.6, 5.5, 4.1, 6.25)
    pane(o, "front", 1.8, 6.4, 7.8, 4.9, 6.25)
    for a, b in ((1.85, 2.45), (6.4, 7.1)):
        pane(o, "front", 1.8, a, b, 7.0, 7.45, panes=1)
    o.text("front", 1.8, 0.35, 3.0, 0.26, "17", "#4a3f3a", out=0.05, bold=2)
    for d in (3.4, 7.2):
        for low in (2.0, 4.9):
            pane(o, "left", 0, d, d + 1.3, low, low + 1.35)
            pane(o, "right", 9.1, d, d + 1.3, low, low + 1.35)
    for a in (1.6, 6.0):
        pane(o, "back", 14.1, a, a + 1.4, 4.4, 5.8)
    _panels(o, 6.0, 8.4, 4.0, 5.8, 7.85, 1.8, 0.48)
    stack(o, 3.4, 5.4, 9.0, 10.8, (0.9, 0.6), "#8a5a48")
    stack(o, 6.8, 8.4, 8.6, 10.6, (0.6, 0.6), "#8a5a48")
    add(o, 439567121, "Dom z balkonem pod łukowym daszkiem, ul. Polna 17", [22.9735082, 53.8419554], [[0, 9.1, 1.8, 14.1], [3.6, 8.9, 0, 1.8]],
        dict(wall=siding, roof=tile, plinth=clinker),
        "9.1 x 12.3 m with a bay 1.8 m deep, eaves 7.85 m, a low hipped roof up to about 10 m.",
        "a block clad in pale siding with dark red-brown panels round the ground-floor windows and a bay at the right carrying a balcony under a bowed dark canopy on posts. Seen: the left part of the front and the canopy; a lime tree hides the middle. The windows behind the balcony, the sides and the rear are estimates.", cube + ", reclad later.")

    # --- 19
    o = _School(h)
    sage, crimson, choc = "#a3b4a3", "#a24a40", "#5d4a42"
    o.body(0.1, 9.1, 1.7, 10.0, 7.65, plinth_m=1.1)
    o.body(0.1, 5.4, 10.0, 13.3, 6.9, plinth_m=1.1)
    o.roof("hip", "parallel", (0.1, 9.1, 1.7, 10.0), 7.7, 10.2, 0.35, color=crimson)
    slope(o, 0.0, 5.6, 13.5, 9.8, 6.9, 7.9, sage, crimson)
    o.block(4.2, 9.1, 0, 1.7, 0, 3.85, sage)
    o.block(4.2, 9.1, -0.03, 1.7, 0, 1.0, choc)
    o.block(3.3, 9.2, -0.1, 1.7, 3.85, 4.05, "#7d766d")
    o.rail("front", -0.05, 3.4, 9.15, 0.0, 4.05, "#6b645c", 1.0, 0.12)
    o.box("front", -0.05, 3.6, 8.9, 0.02, 0.22, 4.95, 5.25, "#8e4a6a")               # flower boxes
    pane(o, "front", 1.7, 5.28, 7.65, 4.4, 6.25, panes=3, casing="#b79a74", wide=0.08)
    pane(o, "front", 1.7, 1.9, 3.1, 4.9, 6.2)
    for a, b in ((6.36, 7.2), (2.1, 2.9)):
        pane(o, "front", 1.7, a, b, 7.0, 7.5, panes=1)
    pane(o, "front", 0, 5.55, 7.38, 2.0, 3.4)
    pane(o, "front", 0, 6.17, 7.0, 0.4, 0.75, panes=1)
    pane(o, "front", 1.7, 1.5, 2.8, 2.0, 3.4)
    leaf(o, "front", 1.7, 3.65, 0.9, 1.1, 3.2, "#4a3a34")
    o.block(2.9, 4.2, 0.3, 1.7, 0, 1.1, "#a7a59e")
    flight(o, 0.9, 2.9, 0.4, 1.6, 0.0, 0.95, 5, "#a7a59e")
    o.rail("front", 0.35, 1.0, 4.2, 0.0, 1.1, "#b4b8ba", 0.95, 0.5)
    for d in (3.0, 6.6):
        for low in (2.1, 4.9):
            pane(o, "left", 0.1, d, d + 0.9, low, low + 1.2)
            pane(o, "right", 9.1, d, d + 1.3, low, low + 1.3)
    for a in (1.2, 3.4):
        pane(o, "back", 13.3, a, a + 1.2, 4.6, 5.9)
    stack(o, 2.2, 4.6, 8.6, 11.0, (0.8, 0.6), "#7a3c34")
    stack(o, 7.0, 6.6, 8.6, 10.9, (0.8, 0.6), "#7a3c34")
    add(o, 439567165, "Dom z kwietnym balkonem, ul. Polna 19", [22.9733464, 53.8418379], [[0.1, 9.1, 1.7, 10.0], [0.1, 5.4, 10.0, 13.3], [4.2, 9.1, 0, 1.7]],
        dict(wall=sage, roof=crimson, plinth=choc),
        "9 x 8.3 m with a bay 1.7 m deep in front and a lower wing behind, eaves 7.7 m, a hipped roof up to 10.2 m.",
        "a block in pale sage-green plaster on a brown basement, with a red sheet roof and brick-red chimneys; the bay at the right carries a long balcony hung with flowers, and steps with a steel rail lead up to the door beside it. Seen: the front from both sides and the left wall. The right side and the rear are estimates.", cube + ".")

    # --- 21
    o = _School(h)
    pale, edge = "#d9dad8", "#5f3a34"
    o.body(0, 6.1, 0, 14.9, 4.7, plinth_m=0.2)
    for k in range(12):
        a = 6.1 * k / 12
        o.block(a, a + 6.1 / 12, 0, 14.9, 4.5, 4.75 + 0.75 * (k + 0.5) / 12, pale, "#7c5950")
    for k in range(12):
        a = -0.15 + 6.4 * k / 12
        y = 4.75 + 0.75 * (k + 0.5) / 12
        o.block(a, a + 6.4 / 12, -0.2, 0.1, y - 0.12, y + 0.14, edge)
    for line, a, b, y in (("left", 0, 14.9, 4.75), ("right", 0, 14.9, 5.5)):
        o.box(line, 0 if line == "left" else 6.1, a, b, 0, 0.12, y - 0.15, y + 0.1, edge)
    o.box("front", 0, 2.85, 3.95, 0, 0.06, 2.7, 4.65, "#7a322a")
    o.box("right", 6.1, 2.6, 11.0, 0, 0.02, 0.2, 2.9, "#b9bbba")
    leaf(o, "left", 0, 6.0, 2.4, 0.1, 2.5, "#8d8f8e", "#8d8f8e")
    for t, d in ((2.2, 9.8), (3.9, 9.0)):
        o.block(t - 0.4, t + 0.4, d, d + 1.1, 5.0, 5.35, "#56646d")
    stack(o, 2.9, 7.6, 5.0, 6.2, (0.5, 0.5), "#8f5a45")
    add(o, 439567087, "Dom o jednospadowym dachu, ul. Polna 21", [22.9731199, 53.8416735], [[0, 6.1, 0, 14.9]],
        dict(wall=pale, roof="#7c5950", plinth="#a3a5a4"),
        "6.1 x 14.9 m, a single slope from 4.75 m at the left up to 5.5 m at the right.",
        "a long narrow flat-looking building with blank white and pale grey walls, a dark red edge and a red panel high in the front. Seen: the right wall and the right part of the front; two large thujas hide the rest, so the opening on the left side is an estimate. The roof windows are known from the orthophoto.",
        "post-war by its flat shape.")

    # --- 23
    o = _School(h)
    mint, buff, plum, tile = "#7fa083", "#c9bfa4", "#6b463f", "#935a4a"
    o.body(0.2, 10.3, 2.1, 11.4, 8.4, plinth_m=1.5)
    o.roof("hip", "parallel", (0.2, 10.3, 2.1, 11.4), 8.45, 10.1, 0.3, color=tile)
    for side, a, b in (("front", 0.2, 10.3), ("left", 2.1, 11.4), ("right", 2.1, 11.4)):
        o.field(side, a, b, 1.5, 5.2, mint)
    o.block(5.2, 10.5, 0, 2.1, 0, 4.6, mint)
    o.block(5.18, 10.52, -0.03, 2.1, 0, 1.5, plum)
    o.block(2.9, 10.8, -0.15, 2.1, 4.6, 4.8, "#7a5a50")
    o.rail("front", -0.1, 2.9, 10.8, 0.0, 4.8, "#6a5348", 0.95, 0.3)
    o.box("front", -0.1, 2.9, 10.8, 0, 0.04, 5.25, 5.3, "#6a5348")
    o.block(3.0, 10.7, -0.2, 2.2, 7.45, 7.6, "#6b5a50")
    for t in (5.4, 7.2, 8.8, 10.5):
        o.block(t - 0.05, t + 0.05, -0.1, 0.0, 4.8, 7.45, "#5b4038")
    for a, b in ((1.87, 3.85),):
        pane(o, "front", 2.1, a, b, 3.1, 4.55, casing=buff, wide=0.2, panes=3)
        pane(o, "front", 2.1, a, b, 5.8, 7.25, casing=mint, wide=0.2, panes=3)
    pane(o, "front", 2.1, 6.8, 8.6, 4.9, 7.15, casing=mint, wide=0.15, panes=3)
    for a, b in ((2.5, 3.3), (7.7, 8.5)):
        pane(o, "front", 2.1, a, b, 7.85, 8.25, panes=1)
    pane(o, "front", 0, 6.8, 8.7, 3.0, 4.5, casing=buff, wide=0.2, panes=3)
    leaf(o, "front", 2.1, 4.65, 0.9, 2.0, 4.2, "#5b4a40")
    o.block(3.9, 5.2, 0.6, 2.1, 0, 2.0, "#8f857a")
    flight(o, 1.4, 3.9, 0.7, 1.9, 0.0, 1.8, 8, "#8f857a")
    o.rail("front", 0.65, 3.9, 5.2, 0.0, 2.0, "#6a5348", 0.95, 0.14)
    pane(o, "left", 0.2, 5.0, 5.9, 5.8, 7.1, casing=mint, wide=0.15)
    for d in (4.6, 6.2):
        pane(o, "left", 0.2, d, d + 0.6, 3.1, 4.4, casing=buff, wide=0.12, panes=1)
    for d in (4.0, 7.6):
        pane(o, "left", 0.2, d, d + 0.9, 0.6, 1.2)
        for low in (3.1, 5.8):
            pane(o, "right", 10.3, d, d + 1.4, low, low + 1.4)
    o.block(2.9, 10.3, 11.4, 16.5, 0, 4.4, mint, "#c9cccd")
    for a in (3.8, 7.4):
        pane(o, "back", 16.5, a, a + 1.8, 2.2, 3.7)
    for a in (1.6, 6.8):
        pane(o, "back", 11.4, a, a + 1.4, 5.8, 7.2)
    _panels(o, 7.2, 9.6, 3.2, 4.6, 8.45, 2.1, 0.35)
    stack(o, 2.6, 6.2, 9.2, 10.8, (1.2, 0.6), "#a8a59c")
    stack(o, 6.0, 7.4, 9.4, 10.9, (1.0, 0.6), "#a8a59c")
    add(o, 439567151, "Zielono-beżowy dom z balkonem, ul. Polna 23", [22.9729901, 53.8415730], [[0.2, 10.3, 2.1, 11.4], [5.2, 10.5, 0, 2.1], [2.9, 10.3, 11.4, 16.5]],
        dict(wall=buff, roof=tile, plinth=plum),
        "10.1 x 9.3 m with a bay 2.1 m deep in front and a flat part 4.4 m high behind, eaves 8.45 m, a low hipped roof up to 10.1 m.",
        "a block painted green below and beige above on a plum-brown basement; a bay at the right carries a long balcony with a curly rail under a flat canopy on thin posts, and steps lead up to the door beside it. Seen: the front and the left side. The right side and the rear are estimates.", cube + ".")

    # --- 25
    o = _School(h)
    peach, taupe, beam, tile = "#b58f78", "#8c8375", "#4d302a", "#6a4d45"
    o.body(0, 8.9, 1.6, 10.4, 8.7, plinth_m=1.2)
    o.body(0, 5.5, 10.4, 12.9, 6.9, plinth_m=1.2)
    o.field("front", 0, 8.9, 1.2, 4.4, taupe)
    o.roof("gable", "perpendicular", (0, 8.9, 1.6, 10.4), 8.8, 12.0, 0.6, color=tile, gable=peach, verge_m=[1.9, 0.3])
    o.block(0, 5.5, 12.7, 12.9, 6.8, 7.0, peach)
    o.block(4.1, 8.6, 0, 1.6, 0, 4.3, taupe)
    o.block(4.08, 8.62, -0.03, 1.6, 0, 1.2, "#8f857b")
    o.block(-0.7, 9.1, -0.1, 1.6, 4.3, 4.55, "#8a8378")
    o.rail("front", -0.05, -0.7, 9.1, 0.0, 4.55, "#a39c90", 0.95, 0.16)
    for t in (-0.5, 3.1):
        o.block(t - 0.07, t + 0.07, -0.02, 0.12, 0, 4.3, "#b08a66")
    for a, b in ((0.9, 2.5), (4.75, 7.0)):
        pane(o, "front", 1.6, a, b, 4.7 if a > 4 else 5.4, 6.7, panes=3, casing="#d3c6b4", wide=0.1)
    pane(o, "front", 1.6, 1.3, 2.7, 2.2, 3.6)
    for a, b, low in ((0.9, 1.9, 8.0), (2.95, 4.6, 7.2), (5.5, 6.6, 8.0)):
        pane(o, "front", 1.6, a, b, low, 9.6, "#5b3a30")
    pane(o, "front", 1.6, 3.1, 4.15, 10.75, 11.25, "#5b3a30", panes=1)
    o.block(0.8, 7.9, 0.2, 1.6, 6.95, 7.15, beam)                                   # timber balcony in the gable
    for y in (7.3, 8.0):
        o.box("front", 0.2, 0.8, 7.9, 0, 0.08, y, y + 0.14, beam)
    for k in range(5):
        a = 0.8 + 1.775 * k
        o.box("front", 0.2, a - 0.06, a + 0.06, 0, 0.1, 6.95, 8.2, beam)
        if k < 4:
            for s in range(8):
                x = a + 1.775 * s / 8
                for low in (7.4 + 0.08 * s, 8.0 - 0.08 * s):
                    o.box("front", 0.2, x, x + 0.23, 0.02, 0.06, low, low + 0.09, beam)
    o.box("front", -0.1, 2.2, 6.7, 0, 0.14, 10.1, 10.28, beam)                      # the bare truss under the verge
    o.box("front", -0.1, 4.35, 4.55, 0, 0.14, 10.1, 11.8, beam)
    for s in range(7):
        for x in (3.0 + 0.2 * s, 5.7 - 0.2 * s):
            o.box("front", -0.1, x, x + 0.22, 0, 0.12, 10.25 + 0.12 * s, 10.42 + 0.12 * s, beam)
    pane(o, "front", 0, 5.0, 7.1, 2.45, 3.95, casing="#d3c6b4", wide=0.1, panes=3)
    pane(o, "front", 0, 5.6, 6.5, 0.6, 1.1)
    leaf(o, "front", 1.6, 3.5, 0.95, 1.4, 3.5, "#6b5a4c")
    o.block(2.9, 4.1, 0.2, 1.6, 0, 1.4, "#9a958c")
    flight(o, 0.6, 2.9, 0.3, 1.5, 0.0, 1.2, 6)
    o.rail("front", 0.25, 2.9, 4.1, 0.0, 1.4, "#a39c90", 0.95, 0.16)
    for d in (3.4, 7.4):
        for low in (2.4, 5.3):
            pane(o, "right", 8.9, d, d + 1.0, low, low + 1.4)
            pane(o, "left", 0, d, d + 0.9, low, low + 1.4)
    for a in (1.0, 3.6, 6.8):
        pane(o, "back", 10.4, a, a + 1.2, 7.4, 8.6)
    stack(o, 2.8, 6.0, 10.0, 13.2, (0.8, 1.0), "#a8a59c")
    stack(o, 6.0, 7.6, 10.0, 12.6, (0.7, 0.7), "#8f5a45")
    add(o, 264420982, "Dom z drewnianym balkonem w szczycie, ul. Polna 25", [22.9728246, 53.8414450], [[0, 8.9, 1.6, 10.4], [0, 5.5, 10.4, 12.9], [4.1, 8.6, 0, 1.6]],
        dict(wall=peach, roof=tile, plinth="#8f857b"),
        "8.9 x 8.8 m with a bay 1.6 m deep, gable to the street, eaves 8.8 m, ridge 12 m; the roof hangs 2 m over the front.",
        "a tall gabled house: peach-brown plaster above a taupe ground floor, a first-floor balcony running across the whole front on a bay and on posts, a heavy brown timber balcony in the gable with crossed braces, and a bare truss under the deep roof edge. Seen: the front and the right wall. The left side and the rear are estimates. The sign in the garden is left out.",
        "a house of the 1980s or 90s by its tall gable and timber work.")

    # --- 27
    o = _School(h)
    apricot, cocoa, tile = "#cc9a5f", "#5d4039", "#5f4a44"
    o.body(0, 9.5, 0, 11.2, 8.0, plinth_m=0.2)
    o.roof("gable", "perpendicular", (0, 9.5, 0, 11.2), 8.0, 10.95, 0.65, color=tile, gable=apricot, verge_m=[0.5, 0.3])
    for side, a, b in (("front", 0, 9.5), ("left", 0, 11.2), ("right", 0, 11.2)):
        o.field(side, a, b, 0.0, 2.75, cocoa)
    o.shape("front", 0, [(0, 2.75), (4.2, 2.75), (4.2, 5.1), (3.4, 5.1)], cocoa, out=0.04, rows=14)
    pane(o, "front", 0, 3.92, 5.13, 9.3, 10.4)
    for a, b, low, high in ((2.67, 3.8, 6.5, 7.8), (6.38, 7.88, 6.5, 7.8), (6.4, 7.83, 3.75, 5.0)):
        pane(o, "front", 0, a, b, low, high)
        o.box("front", 0, a - 0.06, b + 0.06, 0, 0.12, low - 0.1, low - 0.03, "#7a5a44")
    leaf(o, "front", 0, 3.35, 1.05, 2.85, 4.95, "#26282a", "#3a3230")
    leaf(o, "front", 0, 3.45, 0.95, 0.2, 2.4, "#d9d6cd")
    pane(o, "front", 0, 6.4, 8.4, 0.9, 2.1, glass="#33393b")
    o.block(1.0, 9.2, -1.5, 0, 2.6, 2.8, cocoa, "#8a6a5c")
    o.block(-0.5, 1.0, -1.5, 0, 2.6, 2.8, "#8f5244")
    o.rail("front", -1.45, 1.0, 9.2, 0.0, 2.8, "#5b3a32", 0.95, 0.13)
    o.box("front", -1.5, 5.2, 8.8, 0.05, 0.6, 2.3, 2.42, "#e4e2dc")
    for k in range(14):                                                             # outside stairs straight up from the garden
        y = 2.8 - 0.2 * (k + 1)
        o.block(-0.5, 1.0, -1.5 - 0.3 * (k + 1), -1.5 - 0.3 * k, y - 0.2 if k < 13 else -0.3, y, "#8f5244")
        for t in (-0.5, 0.97):
            o.block(t, t + 0.04, -1.5 - 0.3 * (k + 1), -1.5 - 0.3 * k, y + 0.85, y + 1.02, "#7a3c34")
            if k % 3 == 0:
                o.block(t, t + 0.04, -1.5 - 0.3 * (k + 1), -1.46 - 0.3 * (k + 1), y - 0.2, y + 0.95, "#7a3c34")
    for t in (8.9, 5.0):
        o.block(t - 0.08, t + 0.08, -1.45, -1.3, 0, 2.6, cocoa)
    for d, w, low in ((1.4, 0.8, 6.6), (3.8, 0.45, 6.2), (5.6, 0.45, 5.9), (1.4, 0.9, 3.9), (4.0, 0.5, 3.6), (6.0, 0.5, 3.6), (1.6, 0.9, 1.0), (4.6, 0.6, 0.9), (8.4, 0.6, 0.9)):
        pane(o, "left", 0, d, d + w, low, low + 1.0, panes=1 if w < 0.7 else 2)
    for d in (2.6, 7.2):
        for low in (3.8, 6.3):
            pane(o, "right", 9.5, d, d + 1.2, low, low + 1.25)
    for a in (1.4, 6.6):
        for low in (0.9, 3.8, 6.4):
            pane(o, "back", 11.2, a, a + 1.4, low, low + 1.3)
    for k in range(9):                                                              # solar panels on the right slope
        t = 5.6 + 0.4 * k
        o.block(t, t + 0.4, 1.2, 7.4, 10.0 - 0.248 * k, 10.55 - 0.248 * k, "#1e2733")
    stack(o, 1.9, 6.8, 8.8, 11.4, (0.7, 1.1), "#9a4a3a")
    add(o, 439567063, "Dom z zewnętrznymi schodami, ul. Polna 27", [22.9726644, 53.8413210], [[0, 9.5, 0, 11.2]],
        dict(wall=apricot, roof=tile, plinth=cocoa),
        "9.5 x 11.2 m, gable to the street, eaves 8 m, ridge 10.95 m.",
        "a tall gabled house in apricot plaster over a chocolate-brown ground floor; red outside stairs climb to a black first-floor door in a painted brown wedge, next to a terrace on posts along the rest of the front. Seen: the front and the left side with its small scattered windows. The right side and the rear are estimates; solar panels on the right slope are known from the orthophoto.",
        "a house of the 1970s to 90s by its proportions.")

    # --- 29
    o = _School(h)
    plain, felt = "#cfc9ba", "#5f6163"
    o.body(0, 8.4, 0, 7.9, 4.5, plinth_m=0.3)
    o.roof("hip", "parallel", (0, 8.4, 0, 7.9), 4.5, 6.7, 0.35, color=felt)
    _gablet(o, 2.9, 5.3, 0.3, 3.4, 4.4, 5.4, 6.3, plain, felt, 0.25)
    pane(o, "front", 0.3, 3.5, 4.7, 4.75, 5.4)
    for side, line, a in (("front", 0, 1.2), ("front", 0, 5.6), ("back", 7.9, 1.6), ("back", 7.9, 5.4), ("left", 0, 3.2), ("right", 8.4, 3.2)):
        pane(o, side, line, a, a + 1.3, 1.4, 2.8)
    leaf(o, "front", 0, 4.1, 1.0, 0.3, 2.5, "#6b4a38", steps=2)
    stack(o, 5.0, 4.4, 6.2, 7.5, (0.6, 0.6), "#a8a59c")
    add(o, 440236716, "Dom w ogrodzie, ul. Polna 29", [22.9723894, 53.8411082], [[0, 8.4, 0, 7.9]],
        dict(wall=plain, roof=felt, plinth="#9a958c"),
        "8.4 x 7.9 m, eaves about 4.5 m, a grey hipped roof up to 6.7 m.",
        "a low house entirely hidden behind hedges and trees; from the lane only a bit of grey roof with a dormer shows. The roof follows the orthophoto and the survey. The walls, their colour, the windows and the door are estimates.",
        "cannot be told; the shape fits the middle of the 20th century.")

    # --- 31
    o = _School(h)
    bone, tin, vine = "#d8d4c6", "#6e4a42", "#5c4433"
    o.body(0, 10.0, 2.8, 13.8, 4.8, plinth_m=0.4)
    o.body(3.9, 10.0, 0, 2.8, 4.6, plinth_m=0.4)
    o.roof("gable", "parallel", (0, 10.0, 2.8, 14.6), 5.75, 9.0, 0.3, color=tin, gable=bone, verge_m=[1.2, 0.5])
    slope(o, -1.2, 10.5, -0.3, 3.0, 4.35, 5.95, bone, tin)
    o.block(0, 10.0, 2.8, 13.8, 4.6, 5.75, bone)
    for k in range(10):
        o.block(3.9, 10.0, 0.28 * k, 0.28 * (k + 1), 4.4, 4.5 + 0.13 * k, bone)
    for t in (0.1, 3.6):
        o.block(t, t + 0.3, 0.1, 0.4, 0, 4.4, bone)
        o.block(t - 0.08, t + 0.38, 0.02, 0.48, 0, 3.6, vine)
    o.block(0, 3.9, 0, 2.8, 0, 0.5, "#9a958c")
    o.field("left", 2.8, 4.8, 0.4, 5.6, vine)
    pane(o, "left", 0, 6.4, 7.3, 5.1, 6.5, "#5b3a30")
    pane(o, "left", 0, 8.9, 9.3, 5.0, 6.2, "#5b3a30", panes=1)
    for d in (5.6, 9.8):
        pane(o, "left", 0, d, d + 1.4, 1.5, 2.9, "#5b3a30")
        pane(o, "right", 10.0, d, d + 1.4, 1.5, 2.9, "#5b3a30")
    pane(o, "right", 10.0, 7.6, 8.8, 5.2, 6.5, "#5b3a30")
    leaf(o, "front", 2.8, 1.8, 1.0, 0.5, 2.7, "#5b3a30", "#5b3a30")
    for a in (4.8, 7.6):
        pane(o, "front", 0, a, a + 1.5, 1.5, 2.9, "#5b3a30")
    for a in (1.4, 4.4, 7.4):
        pane(o, "back", 13.8, a, a + 1.4, 1.5, 2.9, "#5b3a30")
    stack(o, 8.4, 9.6, 8.2, 9.6, (1.2, 0.6), "#7c7873")
    add(o, 439567027, "Dom pod szerokim dachem, ul. Polna 31", [22.9723894, 53.8411082], [[0, 10.0, 2.8, 13.8], [3.9, 10.0, 0, 2.8]],
        dict(wall=bone, roof=tin, plinth="#a39c90"),
        "10 x 13.8 m, one wide gable roof with its ridge at 9 m and eaves at about 4.5 m; it hangs 1.2 m over the gable.",
        "a pale house almost covered by one large brown sheet roof, with a deep overhang at the gable to the lane, two small brown windows up there, and a corner porch overgrown with a climbing plant. Seen: the upper half of the left gable and the porch over a thuja hedge. The ground-floor windows, the right side and the rear are estimates.",
        "a house of the 1970s to 90s by its wide low roof.")
    return E


def _kit(h, street):
    """More helpers for streets of ordinary houses, on top of `_tools`: rows of windows, balconies, steps and a roof with one slope along the street."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight = _tools(h, street)

    def many(o, side, line, cols, width, lows, high, frame="#f0efeb", panes=2, **more):
        for at in cols:
            for low in lows:
                pane(o, side, line, at - width / 2, at + width / 2, low, low + high, frame, panes, **more)

    def balcony(o, side, line, a, b, out, y, rail="#4a4e52", slab="#8f8b84", high=1.0, step=0.14, solid=None, thick=0.2):
        o.box(side, line, a, b, 0, out, y - thick, y, slab)
        if solid:
            o.box(side, line, a + 0.04, b - 0.04, out - 0.1, out - 0.03, y + 0.06, y + high, solid)
        else:
            o.rail(side, line, a + 0.05, b - 0.05, out - 0.06, y, rail, high, step)
        for at in (a + 0.05, b - 0.05):
            o.box(side, line, at - 0.03, at + 0.03, 0, out - 0.05, y + high - 0.06, y + high, rail)
            if solid:
                o.box(side, line, at - 0.03, at + 0.03, 0, out - 0.05, y + 0.06, y + high, solid)
            else:
                for k in range(1, max(2, round(out / 0.2))):
                    o.box(side, line, at - 0.02, at + 0.02, 0.2 * k - 0.02, 0.2 * k + 0.02, y, y + high, rail)

    def stairs(o, side, line, a, b, out, high, n, stone="#9a958c", top=None):
        """Steps rising towards the wall; the highest one is a landing half as deep as all of them."""
        land = out * 0.45
        for k in range(n):
            o.box(side, line, a, b, 0, land + (out - land) * (n - 1 - k) / max(1, n - 1), -0.5, high * (k + 1) / n, stone, top)

    def tilt(o, t0, t1, d0, d1, y0, y1, wall, roof, floor, n=16, over=0.3):
        """A single slope along the street from y0 at t0 to y1 at t1, down to `floor`."""
        thick = 0.18 + abs(y1 - y0) / n
        for k in range(n):
            a, b, y = t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n, y0 + (y1 - y0) * (k + 0.5) / n
            o.block(a, b, d0, d1, y - thick, y, roof, roof)
            o.block(a, b, d0 + 0.02, d1 - 0.02, floor, y - thick, wall, roof)

    return E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt


def _wierzbna(h):
    """Ul. Wierzbna from the market to the Netta end. All shop and office signs are left out on purpose."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight = _tools(h, "ul. Wierzbna, Augustów")
    cube = "a house of the 1960s to 80s by its shape"

    # --- 1
    o = _School(h)
    cream, sheet, lead = "#d6d0c0", "#5c6873", "#39414a"
    o.body(0.5, 12.6, 0, 10, 4.5, plinth_m=0.6)
    o.roof("gable", "parallel", (0.5, 12.6, 0, 10), 4.5, 8.4, 0.35, color=sheet, gable=cream, verge_m=0.12)
    o.block(3.5, 9.25, 0, 4.0, 4.4, 6.69, cream)
    o.roof("gable", "perpendicular", (3.5, 9.25, 0, 5.0), 6.7, 8.3, 0.12, color=sheet, gable=cream, verge_m=[0.12, 0.0])
    _gablet(o, 3.9, 9.6, 5.5, 11.8, 4.4, 6.3, 7.95, cream, sheet, 0.3, back=True)
    for t0, t1, a, b in ((0.8, 2.75, 1.3, 2.15), (9.75, 11.7, 10.2, 11.15)):
        _gablet(o, t0 + 0.15, t1 - 0.15, 0.55, 4.0, 4.6, 6.05, 6.85, cream, sheet, 0.28)
        pane(o, "front", 0.55, a, b, 4.95, 5.85)
    for a, b in ((0.5, 3.4), (9.35, 12.6)):                                         # the gutter edge of the low slopes, with a snow rail
        o.box("front", 0, a, b, 0, 0.42, 4.38, 4.5, lead)
        o.rail("front", 0.35, a + 0.15, b - 0.15, 0.0, 4.8, lead, 0.3, 0.35)
    o.box("front", 0, 3.5, 9.25, 0, 0.07, 6.5, 6.62, "#e3ded1")
    o.box("front", 0, 0.5, 12.6, 0, 0.05, 3.85, 3.97, "#e3ded1")
    _arched(o, "front", 0, 6.05, 6.6, 6.95, 7.6, "#c4bdab", "#b5ae9c", bars=0)
    for a, b in ((3.9, 4.95), (7.45, 8.45)):
        pane(o, "front", 0, a, b, 4.5, 5.75, transom=0.6)
    for t in (4.42, 6.15, 7.95):
        o.box("front", 0, t - 0.15, t + 0.15, 0, 0.1, 5.95, 6.25, "#e3ded1")
    pane(o, "front", 0, 5.65, 6.6, 3.75, 5.75, transom=0.75)
    o.block(4.6, 7.55, -1.0, 0, 3.4, 3.62, "#6d675d", "#8a857a")
    o.rail("front", 0, 4.7, 7.45, 0.95, 3.62, lead, 1.0, 0.14)
    for t in (4.7, 7.45):
        o.block(t - 0.025, t + 0.025, -0.95, 0, 4.56, 4.62, lead)
        for k in range(6):
            o.block(t - 0.015, t + 0.015, -0.9 + 0.15 * k, -0.87 + 0.15 * k, 3.62, 4.6, lead)
    o.box("front", 0, 5.6, 7.4, 0.8, 1.1, 4.45, 4.75, "#c25a83", "#b84a78")         # flower boxes on the rail
    for a, b, low in ((1.1, 2.2, 0.95), (5.55, 6.7, 1.25), (9.9, 11.2, 0.95)):
        pane(o, "front", 0, a, b, low, 2.95, transom=0.72, panes=1 if low < 1 else 2)
        o.box("front", 0, a - 0.06, b + 0.06, 0, 0.14, low - 0.1, low - 0.02, "#4c4a48")
    for a, b in ((2.85, 4.2), (8.05, 9.4)):
        o.box("front", 0, a, b, 0, 0.06, 0.55, 2.95, "#f0efeb")
        o.box("front", 0, a + 0.1, a + 0.6, 0.05, 0.08, 1.3, 2.85, "#4a555b")
        o.box("front", 0, a + 0.72, b - 0.1, 0.05, 0.08, 1.3, 2.85, "#4a555b")
        for k in range(4):
            o.block(a - 0.1 - 0.12 * (3 - k), b + 0.1 + 0.12 * (3 - k), -0.35 - 0.3 * (3 - k), 0, -0.5, 0.14 * (k + 1), "#b39a78", "#a88f6d")
    for d in (2.6, 6.8):
        pane(o, "left", 0.5, d, d + 1.0, 1.4, 2.9)
    for t in (4.9, 7.5):
        pane(o, "back", 11.8, t, t + 1.0, 4.6, 5.9)
    for t in (2.2, 5.0, 8.0, 10.6):
        pane(o, "back", 10, t, t + 1.0, 1.3, 2.8)
    o.block(5.2, 8.4, 10, 11.8, -0.5, 4.5, cream)
    stack(o, 4.6, 4.9, 7.8, 9.3, (0.9, 0.6), "#a8864f")
    stack(o, 10.2, 4.6, 7.6, 9.5, (1.2, 0.6), "#a8864f")
    add(o, 247012532, "Dom z balkonem i trzema szczytami, ul. Wierzbna 1", [22.9779773, 53.8451594], [[0.5, 12.6, 0, 10]],
        dict(wall=cream, roof=sheet, plinth="#6f6860"),
        "12.1 x 10 m, street eaves 4.5 m, ridge 8.4 m along the street, the middle gable 5.8 m wide and 8.3 m high, a rear wing with a ridge at 7.95 m.",
        "a cream house on a dark stone plinth: in the middle an upper storey under a wide gable with a small blind arched niche, an iron balcony full of pink flowers; on both sides a low edge of dark seamed sheet and a small gabled dormer, two doors up tan stone steps, yellow brick chimneys. "
        "Seen: the front and the blank right gable. The left gable is half covered by a hedge, its windows and the rear are estimates (the rear wing is known from the survey and the orthophoto). Two shop boards are left out on purpose.",
        "the low house with a gabled middle may keep a pre-1940 core, but plaster, dormers and roof look like the 1990s or 2000s.")

    # --- 2
    o = _School(h)
    mint, teal, ochre = "#a6c3b1", "#86aca6", "#b98d4c"
    o.body(5.8, 12.9, 0, 4.8, 4.2, plinth_m=0.7)
    o.body(5.8, 15.2, 4.5, 12, 6.2, plinth_m=0.7)
    o.body(0, 12.5, 12, 17.1, 5.5, plinth_m=0.5, color=ochre)
    o.block(5.8, 6.0, 0, 4.8, 4.2, 4.85, mint, teal)                                # parapets
    o.block(5.8, 9.2, 0, 0.2, 4.2, 4.85, teal)
    o.block(9.2, 12.9, 0, 0.2, 4.2, 4.5, teal)
    o.block(6.0, 12.9, 0.2, 4.8, 4.2, 4.3, "#c9d2d2", "#c9d2d2")
    slope(o, 5.7, 15.3, 4.3, 12.1, 6.35, 6.9, mint, "#c3cdd0", floor=6.1)
    o.block(5.8, 6.0, 4.5, 12, 6.1, 6.95, mint, teal)
    o.box("front", 4.5, 6.0, 15.2, 0, 0.12, 6.1, 6.3, "#2f7a58")
    slope(o, -0.2, 12.7, 17.3, 11.9, 5.55, 6.2, ochre, "#5d4640", floor=5.4)
    o.box("front", 0, 8.1, 12.9, 0, 0.9, 3.2, 3.32, "#3f9a63", "#3f9a63")
    o.box("front", 0, 5.8, 12.9, 0, 0.03, 0.7, 3.2, "#7fbf8f")
    leaf(o, "front", 0, 9.1, 1.0, 0.7, 2.9, "#2f3a36", steps=2)
    pane(o, "front", 0, 10.6, 12.2, 1.4, 2.8)
    pane(o, "front", 4.5, 7.4, 9.0, 5.3, 6.05)
    pane(o, "front", 4.5, 10.6, 12.2, 5.3, 6.05)
    pane(o, "right", 12.9, 1.6, 2.5, 1.2, 2.9, "#3a4440")
    o.box("right", 12.9, 4.2, 4.35, 0, 0.12, 0.1, 4.2, "#2f9a5a")
    for d in (6.0, 9.0):
        pane(o, "right", 15.2, d, d + 1.3, 1.5, 2.9)
        pane(o, "right", 15.2, d, d + 1.3, 4.3, 5.6)
    for t in (1.8, 5.2, 9.0):
        pane(o, "back", 17.1, t, t + 1.4, 1.4, 2.8)
    pane(o, "left", 5.8, 1.4, 2.4, 1.2, 2.7)
    stack(o, 6.5, 6.0, 6.2, 7.9, (0.8, 0.6), "#9a5140")
    add(o, 247011864, "Zielony dom, ul. Wierzbna 2", [22.9800767, 53.8468135], [[5.8, 12.9, 0, 4.8], [5.8, 15.2, 4.5, 12], [0, 12.5, 12, 17.1]],
        dict(wall=mint, roof="#c3cdd0", plinth="#6a3a3a"),
        "a front part 7.1 x 4.8 m with parapets at 4.5 and 4.85 m, a higher part 9.4 x 7.5 m rising to 6.9 m, an ochre rear block 12.5 x 5.1 m, about 6 m high.",
        "an unusual stepped house in pale mint plaster with teal-grey parapets, bright green gutters and a green canopy over the door, a blank left wall on a dark red plinth, pale sheet roofs and a red chimney; behind it stands an ochre block under a brown roof, kept in the same outline on the map. "
        "Seen: the stepped left side and the upper edge of the front above bushes. All windows but the one on the right side of the front part, the door's place and the rear are estimates.",
        "1970s to 90s by its flat and sloping roofs.")

    # --- 3
    o = _School(h)
    ochre, faded, white = "#b8904f", "#9c625a", "#e6e3da"
    o.body(0, 10.7, 0, 9.0, 4.1, plinth_m=0.45)
    o.roof("gable", "parallel", (0, 10.7, 0, 9.0), 4.15, 7.15, 0.3, color=faded, gable=ochre, verge_m=0.12)
    o.box("front", 0, 0, 10.7, 0, 0.22, 3.85, 4.1, white)
    o.box("front", 0, 0, 10.7, 0, 0.12, 3.75, 3.85, "#d5d1c6")
    o.rail("front", -0.1, 0.1, 10.6, 0.0, 4.4, "#6f4640", 0.28, 0.6)
    for a, b in ((1.85, 3.6), (7.35, 9.1)):
        pane(o, "front", 0, a + 0.2, b - 0.2, 1.5, 3.0, casing=white, wide=0.18)
        o.box("front", 0, a, b, 0, 0.14, 1.25, 1.35, white)
    o.box("front", 0, 4.85, 6.2, 0, 0.07, 0.5, 3.2, white)
    o.box("front", 0, 5.0, 6.05, 0.05, 0.09, 0.55, 3.05, "#cfccc3")
    for a, b in ((5.08, 5.48), (5.57, 5.97)):                                       # panelled double door
        for low, high in ((0.75, 1.35), (1.5, 2.1), (2.25, 2.9)):
            o.box("front", 0, a, b, 0.08, 0.11, low, high, "#bdb9af")
    for k in range(3):
        o.block(4.6 - 0.35 * (2 - k), 6.45 + 0.35 * (2 - k), -0.45 - 0.35 * (2 - k), 0, -0.5, 0.17 * (k + 1), "#7d7a73")
    o.box("front", 0, 8.0, 8.8, 0, 0.04, -0.1, 0.35, "#c9c6bc")
    for t in (0.1, 10.6):
        o.box("front", 0, t - 0.06, t + 0.06, 0.03, 0.15, 0, 3.9, "#4a3030")
    for d, low, high in ((1.4, 1.5, 3.0), (6.4, 1.5, 3.0)):
        pane(o, "right", 10.7, d, d + 1.0, low, high, casing=white)
    pane(o, "right", 10.7, 4.0, 5.0, 4.6, 5.7, casing=white)
    for a in (1.6, 5.0, 8.0):
        pane(o, "back", 9.0, a, a + 1.1, 1.5, 2.9)
    o.block(10.7, 14.2, 3.6, 9.0, -0.5, 2.75, "#dcdad3", "#9c5a4e")                 # flat lean-to with a covered terrace before it
    o.block(10.6, 14.4, 3.4, 9.2, 2.75, 2.9, "#a0675c", "#a0675c")
    o.block(10.7, 14.1, 0.9, 3.6, -0.5, 0.3, "#6a6d62", "#55775a")
    o.block(10.7, 14.3, 1.6, 3.6, 2.65, 2.75, "#c8c9c6", "#c8c9c6")
    for t in (10.85, 14.05):
        o.block(t - 0.05, t + 0.05, 1.7, 1.8, 0.3, 2.65, "#4a3a34")
    o.block(11.9, 14.1, 0.9, 0.96, 0.3, 1.15, "#4a3a34")
    o.j.blocks[-1]["pattern"] = "timber_upright"
    o.block(14.04, 14.1, 0.9, 3.6, 0.3, 1.15, "#4a3a34")
    o.j.blocks[-1]["pattern"] = "timber_upright"
    o.box("front", 3.6, 11.4, 13.6, 0, 0.06, 1.0, 2.45, "#3c4246")
    for k in range(2):
        o.block(10.9, 11.8, 0.9 - 0.3 * (2 - k), 0.9, -0.5, 0.12 * (k + 1), "#9a5a4a")
    stack(o, 5.3, 4.9, 6.8, 8.0, (1.0, 0.6), "#6f4136")
    add(o, 247012519, "Parterowy dom, ul. Wierzbna 3", [22.9781200, 53.8452776], [[0, 10.7, 0, 9.0], [10.7, 14.2, 3.6, 9.0]],
        dict(wall=ochre, roof=faded, plinth="#8f8674"),
        "10.7 x 9 m, eaves 4.1 m, ridge 7.15 m along the street, a flat lean-to 3.5 m wide and 2.9 m high on the right.",
        "a low house right on the pavement in weathered ochre plaster, a white moulded eave, two windows in white surrounds and between them a white panelled double door up three worn steps, a seamed faded-red sheet roof with one brick chimney; on the corner of ul. Łazienna a white lean-to with a fenced terrace. "
        "Seen: the front, part of the right side. The right gable stands behind a pear tree, its windows are estimates and so is the rear. Boards on the fence are left out.",
        "pre-1940 looks plausible: a storey-high house on the old building line with a ridge along the street, a middle door and a panelled double leaf.")

    # --- 4
    o = _School(h)
    grey, block, red = "#8a8780", "#9c8566", "#a4443c"
    o.body(0, 9.0, 0.8, 9.2, 8.45, plinth_m=0.1)
    o.roof("hip", "perpendicular", (0, 9.0, 0.8, 9.2), 8.5, 10.3, 0.3, color=red)
    o.roof("gable", "perpendicular", (0, 9.0, 5.3, 9.2), 8.5, 10.3, 0.3, color=red, gable="#d9d2ba", verge_m=[0.0, 0.12])
    for side, a, b in (("front", 0, 9.0), ("left", 0.8, 9.2), ("right", 0.8, 9.2)):
        o.field(side, a, b, 0.0, 2.1, block, pattern="brick", lift=0.04)
    o.field("right", 0.8, 9.2, 2.1, 8.4, "#d9d2ba", lift=0.03)
    o.field("back", 0, 9.0, 0.0, 8.4, "#d9d2ba", lift=0.03)
    o.box("front", 0.8, 0, 9.0, 0, 0.2, 8.3, 8.45, "#9a958a")
    for t in (0.06, 8.94):
        o.box("front", 0.8, t - 0.06, t + 0.06, 0.02, 0.14, 0, 8.4, "#b03c36")
    for low in (3.1, 5.85):
        pane(o, "front", 0.8, 5.5, 7.15, low, low + 1.4)
        o.box("front", 0.8, 5.45, 7.2, 0, 0.12, low - 0.08, low - 0.02, "#b9b5ab")
    for a, b in ((1.65, 3.1), (5.5, 6.9)):
        pane(o, "front", 0.8, a, b, 0.65, 1.65)
        o.box("front", 0.8, a - 0.05, b + 0.05, 0, 0.12, 0.55, 0.63, "#7c3a34")
    leaf(o, "front", 0.8, 8.0, 0.85, 0.05, 1.75, "#e9e8e4")
    o.box("front", 0.8, 7.92, 8.08, 0.08, 0.12, 0.5, 1.5, "#3a4044")
    o.block(9.0, 12.2, 1.9, 8.0, -0.5, 2.15, block, "#6d6a66")                      # garage
    o.block(9.0, 12.4, 1.7, 8.2, 2.15, 2.3, "#55504c", "#6d6a66")
    o.box("front", 1.9, 9.35, 11.6, 0, 0.08, 0.0, 1.95, "#b58a3c", pattern="timber_upright")
    o.box("front", 1.9, 10.45, 10.5, 0.08, 0.1, 0.0, 1.95, "#6b5120")
    o.block(-1.2, 0, 2.9, 6.1, 5.3, 5.5, "#8f8a80")                                  # side balcony over the outside stairs
    for a, b in ((2.95, 6.05),):
        o.rail("left", 0, a, b, 1.15, 5.5, "#4a3a38", 0.95, 0.16)
    for d in (2.95, 6.05):
        o.block(-1.15, 0, d - 0.02, d + 0.02, 6.4, 6.46, "#4a3a38")
        for k in range(5):
            o.block(-1.1 + 0.22 * k, -1.07 + 0.22 * k, d - 0.02, d + 0.02, 5.5, 6.4, "#4a3a38")
    leaf(o, "left", 0, 4.5, 0.9, 5.5, 7.6, "#e9e8e4")
    leaf(o, "left", 0, 5.0, 0.9, 2.35, 4.4, "#6a4a38")
    for k in range(10):
        o.block(-1.4, 0, 1.2 + 0.3 * k, 1.5 + 0.3 * k, -0.5, 0.23 * (k + 1), "#8c8377")
    o.block(-1.4, 0, 4.2, 5.8, -0.5, 2.3, "#8c8377")
    o.block(-1.4, -1.32, 4.2, 5.8, 2.3, 3.3, "#8a4038")
    pane(o, "right", 9.0, 2.0, 2.6, 3.3, 5.2)
    pane(o, "right", 9.0, 6.0, 7.4, 3.1, 4.5)
    pane(o, "right", 9.0, 6.0, 7.4, 5.85, 7.2)
    for d in (1.7, 8.2):
        o.box("right", 9.0, d - 0.25, d + 0.25, 0, 0.06, 7.75, 8.0, "#2f3436")
    for a in (1.4, 5.6):
        for low in (3.1, 5.85):
            pane(o, "back", 9.2, a, a + 1.5, low, low + 1.4)
    stack(o, 5.0, 7.4, 9.6, 11.1, (1.3, 0.55), "#a4503f")
    add(o, 247011862, "Dom, ul. Wierzbna 4", [22.9802371, 53.8469381], [[0, 9.0, 0.8, 9.2]],
        dict(wall=grey, roof=red, plinth=block),
        "9 x 8.4 m, eaves 8.5 m, ridge 10.3 m square to the street, hipped towards it and gabled at the rear, a garage 3.2 m wide beside it.",
        "a tall plain house in unpainted grey plaster over a basement of brown blocks with pale joints, one window on each floor at the right end of the front, red downpipes and a low red sheet roof, a garage with yellow plank doors on the right, a side balcony over outside stairs on the left. "
        "Seen: the front, the left side at a slant and a strip of the right one. The outside stairs are simplified; windows on the right side beyond the first metres and the rear are estimates.",
        cube + ".")

    # --- 5
    o = _School(h)
    board, tin, wood, stone = "#cfc9b6", "#9ba3a6", "#4a3630", "#9c5f55"
    o.body(0, 11, 0.8, 8.2, 3.9, plinth_m=0.5, pattern="timber")
    o.body(7, 11, 8.2, 12.1, 3.9, plinth_m=0.4, pattern="timber")
    o.roof("half_hip", "parallel", (0, 11, 0.8, 8.2), 3.95, 7.4, 0.35, color=tin, gable=board, pattern="timber", hip_from=0.62, verge_m=0.25)
    o.block(6.8, 11.2, 8.2, 12.3, 4.05, 4.25, tin, tin)
    o.block(3.9, 7.9, 1.5, 4.6, 3.8, 6.45, board)
    o.j.blocks[-1]["pattern"] = "timber"
    o.roof("hip", "perpendicular", (3.9, 7.9, 1.5, 6.5), 6.45, 7.35, 0.35, color=tin)
    _gablet(o, 5.3, 6.6, 1.35, 2.6, 6.4, 6.75, 7.4, "#5c6a6c", tin, 0.1)
    for a, b in ((4.25, 5.2), (5.45, 6.4), (6.65, 7.6)):
        pane(o, "front", 1.5, a, b, 5.35, 6.3)
    o.block(3.55, 7.95, -0.6, 0.8, -0.5, 0.75, stone, "#7b4a40")                    # the porch: stone base, dark timber, arched boards
    o.j.blocks[-1]["pattern"] = "brick"
    for k in range(4):
        o.block(5.0, 6.6, -0.6 - 0.28 * (4 - k), -0.6, -0.5, 0.15 * (k + 1), "#a5482f")
    for t in (3.65, 5.0, 6.6, 7.85):
        o.block(t - 0.07, t + 0.07, -0.55, -0.41, 0.75, 3.5, wood)
    for a, b in ((3.7, 4.95), (6.65, 7.8)):
        o.block(a, b, -0.52, -0.46, 0.75, 1.75, wood)
        o.j.blocks[-1]["pattern"] = "timber_upright"
    _arcade(o, [(5.05, 6.55)], -0.54, -0.44, 2.8, 3.35, 3.5, wood)
    for t in (3.65, 7.85):
        o.block(t - 0.04, t + 0.04, -0.5, 0.8, 0.75, 1.75, wood)
        o.block(t - 0.05, t + 0.05, -0.5, 0.8, 3.35, 3.5, wood)
    for k in range(1, 5):                                                           # glazing bars of the right porch window
        o.block(6.65 + 0.23 * k, 6.69 + 0.23 * k, -0.5, -0.46, 1.75, 3.1, wood)
    for y in (2.1, 2.5, 2.9):
        o.block(6.65, 7.8, -0.5, -0.46, y, y + 0.04, wood)
    o.block(3.5, 8.0, -0.65, 1.5, 3.5, 3.7, "#6b5a50", tin)
    o.block(3.55, 7.95, -0.6, -0.5, 3.7, 4.75, board)
    for t in (3.6, 7.9):
        o.block(t - 0.05, t + 0.05, -0.55, 1.5, 3.7, 4.75, board)
    leaf(o, "front", 0.8, 5.8, 1.1, 0.75, 2.9, "#4a2a26")
    for a, b in ((1.65, 3.2), (8.7, 10.2)):
        pane(o, "front", 0.8, a, b, 1.9, 3.35)
    pane(o, "left", 0, 3.7, 4.9, 4.6, 5.8, "#5a4638", casing="#5a4638")
    for d in (2.0, 5.6):
        pane(o, "left", 0, d, d + 1.2, 1.7, 3.0)
        pane(o, "right", 11, d, d + 1.2, 1.7, 3.0)
    pane(o, "right", 11, 3.8, 4.9, 4.6, 5.8)
    pane(o, "back", 8.2, 1.6, 2.9, 1.7, 3.0)
    pane(o, "back", 8.2, 4.2, 5.5, 1.7, 3.0)
    stack(o, 5.0, 4.9, 7.0, 8.3, (0.8, 0.6), "#7d5446")
    add(o, 247012526, "Dom z drewnianym gankiem, ul. Wierzbna 5", [22.9784151, 53.8455200], [[0, 11, 0.8, 8.2], [7, 11, 8.2, 12.1]],
        dict(wall=board, roof=tin, plinth="#75706a"),
        "11 x 7.4 m, eaves 3.9 m, ridge 7.4 m along the street with clipped gables, a dormer 4 m wide, a porch 4.4 m wide 1.4 m before the wall, a rear wing 4 x 3.9 m.",
        "a low house in cream horizontal boarding under an old pale sheet roof with clipped gables; in the middle a porch of dark timber with an arched entrance on a red stone base, a terrace above it and a wide three-window dormer with a tiny gable on its roof. "
        "Seen: the front and the left gable. Advertising covers the parapet of the terrace and parts of the walls; the parapet and the window on the right are drawn plain, as estimates. The right gable stands behind a spruce; it and the rear are estimates.",
        "pre-1940 looks plausible for the body: a low boarded house with clipped gables and a middle porch; the dormer and the boarding may be later.")

    # --- 6
    o = _School(h)
    board, rusty, brown = "#d4d0c2", "#a1897c", "#5a3a30"
    o.body(11.5, 20.9, 0.2, 13.5, 4.1, plinth_m=0.6, pattern="timber")
    o.roof("gable", "perpendicular", (11.5, 20.9, 0.2, 13.5), 4.15, 7.95, 0.35, color=rusty, gable=board, pattern="timber", verge_m=0.25)
    o.body(6.4, 11.5, 8.2, 12.7, 3.3, plinth_m=0.4, color="#8a4436", pattern="timber_upright")
    o.block(6.4, 11.5, 6.0, 8.2, -0.5, 0.6, "#a9a59b")                              # the open porch before the lean-to
    for k in range(12):                                                             # its roof climbs towards the house
        a = 6.2 + 5.3 * k / 12
        o.block(a, a + 5.3 / 12, 5.7, 12.8, 3.15 + 0.08 * k, 3.35 + 0.08 * k, "#9a5a44", "#9a5a44")
    for t in (6.5, 8.15, 9.8, 11.4):
        o.block(t - 0.06, t + 0.06, 6.05, 6.17, 0.6, 3.2, "#7a3a2e")
    for a, b in ((6.5, 8.15), (8.15, 9.8)):
        o.block(a, b, 6.08, 6.14, 0.6, 1.3, "#7a3a2e")
        o.j.blocks[-1]["pattern"] = "timber_upright"
    _arcade(o, [(6.56, 8.09), (8.21, 9.74), (9.86, 11.34)], 6.06, 6.14, 2.75, 3.05, 3.2, "#7a3a2e")
    o.block(6.45, 6.51, 6.1, 8.2, 0.6, 1.3, "#7a3a2e")
    leaf(o, "front", 8.2, 10.6, 0.9, 0.6, 2.6, "#5f2a22", "#7a3a2e")
    pane(o, "front", 8.2, 8.9, 9.8, 1.9, 2.5, panes=1)
    for k in range(3):
        o.block(9.9, 11.3, 6.0 - 0.3 * (3 - k), 6.0, -0.5, 0.2 * (k + 1) - 0.05, "#9a958c")
    o.body(0, 6.4, 8.2, 13.5, 2.9, plinth_m=0.2, color="#dad8d0")                    # garage
    o.block(-0.1, 6.4, 8.0, 13.7, 2.9, 3.05, "#8c9496", "#a9b0b2")
    o.box("front", 8.2, 1.7, 4.2, 0, 0.06, 0.1, 2.6, "#6f4c3c", pattern="timber_upright")
    pane(o, "front", 8.2, 4.9, 5.8, 1.0, 2.4)
    stack(o, 4.6, 12.2, 2.9, 4.2, (0.6, 0.6), "#a08a78")
    for a, b in ((13.5, 14.5), (18.1, 19.1)):
        pane(o, "front", 0.2, a, b, 1.4, 2.8, casing=brown, transom=0.65)
    pane(o, "front", 0.2, 15.7, 16.8, 4.7, 5.9, casing=brown)
    for d in (1.6, 4.4):
        pane(o, "left", 11.5, d, d + 1.0, 1.5, 3.1, casing=brown, transom=0.65)
    for d in (2.0, 5.3):
        pane(o, "right", 20.9, d, d + 1.2, 1.5, 3.3, casing=brown, transom=0.65)
    o.block(20.9, 22.6, 6.6, 9.4, -0.5, 2.9, board)                                 # glazed side porch
    o.j.blocks[-1]["pattern"] = "timber"
    o.roof("gable", "parallel", (19.4, 22.6, 6.6, 9.4), 2.95, 3.7, 0.2, color="#a0604a", gable=board, verge_m=[0.0, 0.15])
    pane(o, "right", 22.6, 7.5, 8.7, 1.5, 2.8, casing=brown, panes=3)
    leaf(o, "front", 6.6, 21.8, 0.85, 0.5, 2.7, "#a5713a", brown, steps=2)
    o.box("right", 20.9, 0.3, 0.42, 0, 0.12, 0.3, 4.0, "#8f8a82")
    pane(o, "back", 13.5, 15.5, 16.7, 4.7, 5.9, casing=brown)
    for a in (13.4, 17.8):
        pane(o, "back", 13.5, a, a + 1.1, 1.5, 2.9, casing=brown)
    stack(o, 16.2, 5.8, 7.6, 8.9, (1.3, 0.7), "#a39a8e")
    add(o, 247011863, "Drewniany dom z gankami, ul. Wierzbna 6", [22.9805472, 53.8471788], [[11.5, 20.9, 0.2, 13.5], [6.4, 11.5, 8.2, 12.7], [0, 6.4, 8.2, 13.5]],
        dict(wall=board, roof=rusty, plinth="#a39e94"),
        "main part 9.4 x 13.3 m, gable to the street, eaves 4.1 m, ridge 7.95 m; a lean-to with an open porch 5.1 m wide and a garage 6.2 m wide on the left, a porch 1.7 x 2.8 m on the right.",
        "a long single-storey house clad in cream boards, gable to the street behind tall thujas, a steep pale sheet roof streaked with rust, windows in brown casings; on the left an open porch of red-brown timber with scalloped boards under a rusty roof, then a white garage; on the right a small glazed porch. "
        "Seen: both long sides and the left annexes. The street gable shows only in gaps between the trees: its two windows are seen in part, the attic window is an estimate, and so is the rear. The rust streaks are averaged into one colour.",
        "pre-1940 looks plausible: a long low timber house set gable to the street, small six-light windows in casings, two porches.")

    # --- 7
    o = _School(h)
    white, dark = "#dfe1e2", "#4a4442"
    o.body(0.5, 10.8, 0.2, 9.8, 9.8, plinth_m=0.3)
    o.roof("gable", "parallel", (0.5, 10.8, 0.2, 9.8), 9.85, 11.75, 0.35, color="#6b615e", gable=white, verge_m=0.2)
    o.rail("front", -0.1, 1.2, 10.4, 0.0, 9.85, dark, 0.3, 0.35)
    o.block(0.9, 6.6, -1.4, 0.2, -0.5, 4.75, white, "#b9bbbb")                      # ground-floor bay with a terrace on top
    for a, b, low, high in ((1.9, 4.95, 1.9, 4.0), (5.6, 6.35, 1.6, 4.0)):
        pane(o, "front", -1.4, a, b, low, high, dark, 1 if b - a < 1 else 3)
    pane(o, "left", 0.9, -0.95, -0.2, 1.8, 4.0, dark, 1)
    pane(o, "front", 0.2, 2.45, 3.65, 8.35, 9.5, dark)
    pane(o, "front", 0.2, 5.75, 6.4, 8.3, 9.5, dark, 1)
    pane(o, "front", 0.2, 1.45, 2.9, 5.5, 6.85, dark, 1)
    pane(o, "front", 0.2, 2.9, 3.6, 4.85, 6.85, dark, 1)
    pane(o, "front", 0.2, 3.6, 5.0, 5.5, 6.85, dark, 1)
    pane(o, "front", 0.2, 5.75, 6.4, 5.45, 6.8, dark, 1)
    for low, high, rows in ((8.2, 9.4, ((1.9, 2.7), (5.6, 6.6))), (5.3, 6.5, ((5.6, 6.6),)), (1.9, 3.1, ((4.2, 5.2),))):
        for a, b in rows:
            pane(o, "left", 0.5, a, b, low, high, dark, 1)
    pane(o, "right", 10.8, 0.9, 2.0, 2.0, 6.3, "#6b4030", 1, 0.66)                  # tall stair window
    pane(o, "right", 10.8, 4.6, 5.3, 4.9, 6.3, dark, 1)
    pane(o, "right", 10.8, 6.3, 7.9, 7.5, 8.9, dark)
    pane(o, "right", 10.8, 4.4, 5.1, 1.7, 2.9, "#6b4030", 1)
    for a in (2.0, 6.6):
        for low in (2.0, 5.2, 8.0):
            pane(o, "back", 9.8, a, a + 1.6, low, low + 1.3, dark)
    stack(o, 8.0, 3.4, 10.9, 12.8, (1.1, 0.7), "#4e4847")
    add(o, 247012525, "Dom w budowie, ul. Wierzbna 7", [22.9787193, 53.8457698], [[0.5, 10.8, 0.2, 9.8]],
        dict(wall=white, roof="#6b615e", plinth=white),
        "10.3 x 9.6 m, eaves 9.85 m, ridge 11.75 m along the street, a ground-floor bay 1.6 m deep and 4.75 m high in front.",
        "a tall plain white house being rebuilt behind a sheet-metal fence: three storeys under a low dark roof, unevenly placed dark windows, a wide glazed opening on the first floor above a projecting ground floor, a tall brown stair window in the right gable. "
        "Seen: the front and both gables above the fence. Anything below about 1.5 m, the exact places of the gable windows and the whole rear are estimates.",
        "new or rebuilt in the 2020s.")

    # --- 9, both gables
    o = _School(h)
    pink, brown, clinker, iron = "#a96a61", "#57443f", "#9c5238", "#33363a"
    o.body(0.9, 8.4, 0.9, 6.3, 7.9, plinth_m=0.1)
    for a, b in ((0.4, 1.1), (4.6, 4.75)):
        slope(o, a, b, 0.3, 0.9, 7.8, 8.05, pink, brown)
    slope(o, 0.9, 8.4, 0.9, 6.3, 8.05, 10.1, pink, brown, floor=7.8)
    for k in range(12):                                                             # overhang of the left verge
        a = 0.9 + 5.4 * k / 12
        o.block(0.4, 0.95, a, a + 0.45, 7.85 + 2.05 * (k + 0.5) / 12, 8.08 + 2.05 * (k + 0.5) / 12, brown, brown)
    for a, b in ((1.1, 4.6), (4.75, 8.25)):
        _gablet(o, a, b, 0.9, 5.6, 7.7, 7.95, 10.35, pink, brown, 0.4)
    o.field("front", 0.9, 8.4, 0.0, 0.95, clinker, pattern="brick", lift=0.05)
    o.field("left", 0.9, 6.3, 0.0, 0.95, clinker, pattern="brick", lift=0.05)
    for t in (1.0, 4.65, 8.3):
        o.box("front", 0.9, t - 0.06, t + 0.06, 0.03, 0.15, 0, 7.9, "#4f403c")
    for a, b in ((2.0, 3.95), (5.15, 7.0)):
        pane(o, "front", 0.9, a, b, 4.05, 5.85, iron)
        o.box("front", 0.9, a - 0.08, b + 0.08, 0, 0.14, 3.94, 4.02, "#6a4038")
    for a, b in ((2.3, 3.2), (5.7, 6.6)):
        pane(o, "front", 0.9, a, b, 6.5 if a < 3 else 6.35, 8.2, iron, 1)
        o.box("front", 0.9, a - 0.1, b + 0.1, 0, 0.3, 6.2, 6.33, "#8d5a50")
    o.rail("front", 0.9, 5.55, 6.75, 0.28, 6.33, iron, 0.95, 0.12)
    pane(o, "front", 0.9, 2.0, 4.0, 0.5, 2.65, iron)
    o.box("front", 0.9, 5.15, 6.95, 0, 0.07, 0.2, 2.65, iron)
    for a, b in ((5.27, 6.0), (6.1, 6.83)):
        o.box("front", 0.9, a, b, 0.06, 0.09, 0.35, 2.1, "#4a555b")
        o.box("front", 0.9, a, b, 0.06, 0.09, 2.2, 2.55, "#4a555b")
    o.block(4.9, 7.9, -0.5, 0.9, -0.5, 0.18, "#9c8f86")
    pane(o, "left", 0.9, 2.9, 3.9, 6.6, 7.9, iron)
    for k in range(5):                                                              # full-height glass strip of the stairs
        pane(o, "left", 0.9, 5.0, 6.0, 0.4 + 1.6 * k, 1.95 + 1.6 * k, iron, 1)
    add(o, 247012531, "Dom o dwóch szczytach, ul. Wierzbna 9", [22.9790149, 53.8459983], [[0.9, 8.4, 0.9, 6.3]],
        dict(wall=pink, roof=brown, plinth=clinker),
        "7.5 m wide, two equal street gables 10.35 m high over eaves at 7.9 m; the front half of a house whose rear half is a separate outline on the map.",
        "a dusty-pink house on the corner of ul. Ragnisa: two steep gables side by side under dark brown roofs, a large dark window on the first floor of each, tall attic windows with small iron rails, a brick plinth and a shop window and glazed door below, a full-height glass strip in the left side. "
        "Seen: the front and the left side; the exact places on the left side are estimates. The large advertising boards are left out on purpose. The rear half (way 247012530) is not part of this entry.",
        "a house of the 1990s or 2000s by its gables and windows.")

    # --- 11
    o = _School(h)
    cloudy, brown = "#adb2b5", "#7d4d42"
    o.body(0.8, 9.0, 0.8, 12, 8.1, plinth_m=0.5)
    o.roof("hip", "perpendicular", (0.8, 9.0, 0.8, 12), 8.15, 9.85, 0.3, color=brown)
    o.roof("gable", "parallel", (0.8, 5.0, 0.8, 12), 8.2, 9.8, 0.3, color=brown, gable=cloudy, verge_m=0.0)
    o.rail("front", 0.7, 1.2, 8.6, 0.0, 8.3, "#4f3a34", 0.3, 0.35)
    for a, b in ((2.6, 4.05), (5.5, 6.95)):
        pane(o, "front", 0.8, a, b, 4.95, 6.6)
        o.box("front", 0.8, a - 0.1, b + 0.1, 0, 0.12, 4.83, 4.92, "#6a6f72")
    for a, b in ((2.6, 3.3), (6.25, 7.0)):
        pane(o, "front", 0.8, a, b, 7.4, 7.9, panes=1)
    pane(o, "front", 0.8, 2.6, 4.05, 1.5, 3.3)
    o.box("front", 0.8, 5.4, 6.9, 0, 0.06, 0.55, 3.2, "#f0efeb")
    o.box("front", 0.8, 5.95, 6.45, 0.05, 0.09, 0.6, 3.05, "#2f3436")
    o.box("front", 0.8, 6.55, 6.8, 0.05, 0.09, 1.4, 3.0, "#4a555b")
    o.block(0.9, 9.0, -1.2, 0.8, -0.5, 0.5, "#8f8d88", "#7f7d79")                   # terrace with a gabled canopy
    o.roof("gable", "perpendicular", (3.5, 8.6, -1.3, 0.8), 2.75, 3.95, 0.3, color="#4f3d38", gable="#5a4640", pattern="timber", verge_m=[0.15, 0.0])
    for t in (3.6, 4.7, 6.2, 7.9, 8.5):
        o.block(t - 0.06, t + 0.06, -1.2, -1.08, 0.5, 2.85 if t in (3.6, 8.5) else 3.0, "#3f302c")
    o.rail("front", -1.1, 4.2, 8.0, 0.0, 0.5, "#4f3a34", 0.95, 0.2)
    for k in range(3):
        o.block(9.0, 9.0 + 0.3 * (3 - k), -1.1, 0.4, -0.5, 0.16 * (k + 1), "#8f8d88")
    for d in (2.4, 6.4, 9.6):
        for low in (1.6, 5.0):
            pane(o, "right", 9.0, d, d + 1.2, low, low + 1.5)
    for a in (1.8, 5.6):
        for low in (1.6, 4.9):
            pane(o, "back", 12, a, a + 1.5, low, low + 1.4)
    stack(o, 1.6, 6.7, 9.4, 10.8, (0.6, 1.2), "#9a5a48")
    stack(o, 5.1, 6.4, 9.4, 10.7, (0.5, 0.5), "#9a5a48")
    add(o, 247012520, "Szary dom z zadaszonym tarasem, ul. Wierzbna 11", [22.9790865, 53.8460532], [[0.8, 9.0, 0.8, 12]],
        dict(wall=cloudy, roof=brown, plinth="#8f9294"),
        "8.2 x 11.2 m, eaves 8.1 m, a low roof up to 9.85 m hipped on the right and joined to the neighbour on the left; a canopy 5.1 m wide over the terrace.",
        "a two-storey block in cloudy blue-grey paint standing against the pink house: two windows on each floor, two attic slots, a raised terrace with a rail and a brown gabled canopy before the door. "
        "Seen: the front. The right side was only seen from far away and the rear not at all: their windows are estimates. Banners on the fence and a blank white board strip on the wall are left out.",
        cube + ".")

    # --- 13
    o = _School(h)
    cement, red, sand = "#a3a49e", "#9a4238", "#a69a84"
    o.body(0, 7.6, 1.6, 11.6, 7.6, plinth_m=1.0)
    o.body(0, 7.6, 11.6, 14.6, 6.5, plinth_m=1.0)
    _pair(o, 0, 7.6, 1.6, 11.6, 7.7, 9.7, red, "left", 0.3)
    slope(o, -0.2, 7.6, 14.8, 11.4, 6.55, 7.75, cement, red, floor=6.4)
    o.box("front", 1.6, -0.2, 7.6, 0, 0.32, 7.55, 7.68, "#3a3230")
    pane(o, "front", 1.6, 1.9, 3.1, 4.05, 6.2, transom=0.72)
    o.block(1.2, 3.6, 0.5, 1.6, 3.75, 3.95, "#b9b6ae")
    o.rail("front", 0.55, 1.25, 3.55, 0.0, 3.95, "#5b4a48", 0.95, 0.14)
    for t in (1.25, 3.55):
        o.block(t - 0.025, t + 0.025, 0.55, 1.6, 4.85, 4.91, "#5b4a48")
        for k in range(5):
            o.block(t - 0.015, t + 0.015, 0.65 + 0.2 * k, 0.68 + 0.2 * k, 3.95, 4.85, "#5b4a48")
    for a, b, low, high in ((4.4, 6.2, 4.75, 6.2), (4.4, 6.2, 2.0, 3.45)):
        pane(o, "front", 1.6, a, b, low, high, panes=3)
        o.box("front", 1.6, a - 0.05, b + 0.05, 0, 0.12, low - 0.1, low - 0.03, "#84827b")
    o.box("front", 1.6, 1.85, 3.1, 0, 0.07, 1.3, 3.45, "#f0efeb")
    for a, b in ((1.97, 2.43), (2.52, 2.98)):
        o.box("front", 1.6, a, b, 0.06, 0.09, 1.95, 3.35, "#4a555b")
    o.block(1.6, 3.5, 0.2, 1.6, -0.5, 1.25, "#9a968c")
    flight(o, -0.2, 1.6, 0.2, 1.5, 0.0, 1.25, 7, "#9a968c")
    o.rail("front", 0.25, 1.65, 3.45, 0.0, 1.25, "#8a4f45", 0.95, 0.14)
    for k in range(7):                                                              # the sloping rail of the steps
        a = -0.2 + 1.8 * k / 7
        o.block(a, a + 0.26, 0.22, 0.27, 0.95 + 1.25 * (k + 1) / 7 - 0.05, 1.0 + 1.25 * (k + 1) / 7, "#8a4f45")
        o.block(a, a + 0.03, 0.22, 0.25, 1.25 * (k + 1) / 7, 0.95 + 1.25 * (k + 1) / 7, "#8a4f45")
    o.text("front", 1.6, 0.75, 3.15, 0.26, "13", "#4a4542", out=0.05, bold=2)
    for d in (4.0, 8.4, 12.2):
        for low in (2.1, 4.8):
            pane(o, "left", 0, d, d + 1.2, low, low + 1.3)
    for a in (1.2, 4.6):
        for low in (2.0, 4.6):
            pane(o, "back", 14.6, a, a + 1.5, low, low + 1.35)
    stack(o, 4.0, 7.2, 9.0, 10.6, (0.5, 1.0), "#9c6a52")
    stack(o, 7.0, 6.0, 9.0, 10.8, (1.2, 0.6), "#b08a58")
    add(o, 247012527, "Dom z balkonem, ul. Wierzbna 13", [22.9792912, 53.8462103], [[0, 7.6, 1.6, 11.6], [0, 7.6, 11.6, 14.6]],
        dict(wall=cement, roof=red, plinth=sand),
        "7.6 x 13 m standing 1.6 m behind the mapped line, eaves 7.6 m, a hipped roof up to 9.7 m running on to the neighbour, the rear 3 m lower.",
        "the left half of a joined pair in bare grey cement plaster: a balcony with a thin rail over the raised door, side steps with a red-brown rail, wide three-light windows on the right, a red sheet roof. "
        "Seen: the front. The left side and the rear are estimates. A banner hung on the balcony is left out.",
        cube + ".")

    # --- 15
    o = _School(h)
    plaster, tile, slate, rim = "#c9c9cb", "#553d38", "#a9a69c", "#b0b1b3"
    o.body(1.2, 16.1, 1.2, 13.4, 7.1, plinth_m=0.1)
    o.roof("gable", "parallel", (1.2, 16.1, 1.2, 12.0), 7.2, 10.7, 0.35, color=tile, gable=plaster, verge_m=0.1)
    _gablet(o, 1.3, 6.9, 6.8, 14.3, 7.0, 8.2, 10.4, plaster, tile, 0.25, back=True)
    _gablet(o, 10.8, 16.05, 6.8, 13.4, 7.0, 8.2, 10.65, plaster, tile, 0.25, back=True)
    o.block(1.4, 6.8, 13.4, 14.3, -0.5, 7.2, plaster)
    for t in (3.05, 6.75, 10.4, 13.7):                                              # four steep dormers standing on the wall
        _gablet(o, t - 0.95, t + 0.95, 1.2, 5.0, 7.0, 8.45, 9.95, plaster, tile, 0.32)
        o.box("front", 1.2, t - 0.75, t + 0.75, 0, 0.05, 7.2, 8.5, rim)
        pane(o, "front", 1.2, t - 0.62, t + 0.62, 7.25, 8.4, out=0.09, glass="#d5d2c8")
    for a, b in ((1.1, 2.1), (4.0, 5.8), (7.7, 9.5), (11.4, 13.05), (14.65, 16.1)):  # the eave between them
        o.box("front", 1.2, a, b, 0, 0.5, 7.02, 7.2, "#4a3531", tile)
    o.field("front", 1.2, 16.1, 0.0, 3.5, slate, pattern="brick", lift=0.05)
    for a, b in ((2.65, 4.4), (9.45, 10.85), (12.95, 14.3)):
        o.box("front", 1.2, a - 0.15, b + 0.15, 0, 0.05, 4.3, 6.0, rim)
        pane(o, "front", 1.2, a, b, 4.45, 5.85, out=0.09)
        o.box("front", 1.2, a - 0.2, b + 0.2, 0, 0.14, 4.2, 4.3, "#8c8d90")
        if a > 9:
            o.box("front", 1.2, a + 0.05, b - 0.05, 0.08, 0.11, 4.95, 5.8, "#b5b2a8")   # half-drawn roller blinds
    o.box("front", 1.2, 5.4, 6.85, 0, 0.05, 3.5, 6.0, rim)
    pane(o, "front", 1.2, 5.55, 6.7, 3.5, 5.85, out=0.09, transom=0.72)
    o.block(4.85, 7.4, 0.0, 1.2, 3.3, 3.5, "#b49c84")
    o.block(4.85, 7.4, 0.0, 0.06, 3.5, 4.45, "#33343a")
    o.j.blocks[-1]["pattern"] = "timber_upright"
    for t in (4.85, 7.34):
        o.block(t, t + 0.06, 0.0, 1.2, 3.5, 4.45, "#33343a")
    pane(o, "front", 1.2, 2.3, 4.4, 1.2, 2.95, frame="#d8d4c8", panes=3, out=0.09)
    o.box("front", 1.2, 5.55, 6.75, 0.04, 0.1, 0.9, 3.0, "#e6e4de")
    o.box("front", 1.2, 5.65, 6.3, 0.09, 0.12, 0.95, 2.9, "#2f3234")
    o.block(5.2, 8.0, -0.1, 1.2, -0.5, 0.85, slate, "#8c8d8b")
    flight(o, 10.2, 8.0, -0.1, 1.1, 0.0, 0.85, 6, "#8c8d8b")
    o.rail("front", -0.05, 5.25, 8.0, 0.0, 0.85, "#6c7074", 0.95, 0.5)
    for k in range(6):
        a = 8.0 + 2.2 * k / 6
        o.block(a, a + 0.37, -0.08, -0.03, 0.85 * (6 - k) / 6 + 0.9, 0.85 * (6 - k) / 6 + 0.95, "#6c7074")
    o.box("front", 1.2, 10.3, 15.1, 0.0, 0.07, 0.0, 2.85, "#34373a")                # the carriage passage, closed by an iron gate
    for a, b in ((10.3, 15.1),):
        o.box("front", 1.2, a - 0.12, b + 0.12, 0.02, 0.1, 2.8, 2.95, "#c6c7c8")
        for k in range(34):
            t = a + 0.08 + (b - a - 0.16) * k / 33
            o.box("front", 1.2, t - 0.02, t + 0.02, 0.1, 0.13, 0.1, 1.9 + 0.35 * abs(k - 16.5) / 16.5, "#15171a")
        for y in (0.15, 1.0, 1.8):
            o.box("front", 1.2, a, b, 0.1, 0.14, y, y + 0.06, "#15171a")
    for t in (1.35, 4.85, 15.95):
        o.box("front", 1.2, t - 0.06, t + 0.06, 0.05, 0.17, 0, 7.0, "#4f3a36")
    for a in (2.4, 4.8):
        for low in (1.4, 4.4):
            pane(o, "back", 14.3, a - 0.2, a + 1.1, low, low + 1.4)
    for a in (8.0, 11.8, 14.4):
        for low in (1.4, 4.4):
            pane(o, "back", 13.4, a, a + 1.3, low, low + 1.4)
    pane(o, "back", 14.3, 3.4, 4.7, 7.6, 8.9)
    pane(o, "back", 13.4, 12.8, 14.1, 7.6, 8.9)
    stack(o, 5.2, 8.2, 9.6, 11.4, (0.7, 0.7), "#b5aa98")
    add(o, 247012529, "Dom z czterema facjatami i bramą przejazdową, ul. Wierzbna 15", [22.9793594, 53.8462626], [[1.2, 16.1, 1.2, 13.4], [1.4, 6.8, 13.4, 14.3]],
        dict(wall=plaster, roof=tile, plinth=slate),
        "14.9 x 12.2 m, eaves 7.2 m, ridge 10.7 m along the street, four dormers 9.95 m high, two rear gables. The map shows only its left 9 m; the survey and the orthophoto show one house up to number 17.",
        "a large pale grey house filling the gap between two neighbours: four steep brown-tiled dormers standing on the front wall, windows in plaster frames, a dark closed balcony, the ground floor faced with layered grey stone, a raised shop door with side steps and a wide carriage passage with an iron gate. "
        "Seen: the front. The depth of the passage is not modelled; it is drawn as a dark gate. The rear is known from the survey and the orthophoto, its windows are estimates. Shop boards are left out on purpose.",
        "rebuilt or built in the 1990s or 2000s by its dormers, stone facing and plaster frames.")

    # --- 17
    o = _School(h)
    dust, clinker, red = "#b5aca2", "#a85f3d", "#8a4a42"
    o.body(0, 11.6, 0, 8.8, 6.7, plinth_m=0.8)
    o.roof("gable", "parallel", (0, 11.6, 0, 8.8), 6.75, 9.1, 0.45, color=red, gable=dust, verge_m=0.0)
    o.box("front", 0, 0, 11.6, 0, 0.5, 6.62, 6.76, "#5d3732")
    o.field("front", 0, 11.6, 0.8, 3.9, clinker, pattern="brick", lift=0.04)
    o.block(3.75, 7.75, -1.0, 0, 3.55, 6.6, dust, "#8f8a82")
    o.roof("gable", "perpendicular", (3.75, 7.75, -1.0, 4.0), 6.6, 8.1, 0.35, color=red, gable=dust, verge_m=[0.25, 0.0])
    for t in (3.9, 7.6):                                                             # curved brackets under the bay
        for k in range(5):
            o.block(t - 0.12, t + 0.12, -0.2 * (k + 1), -0.2 * k, 2.95 + 0.12 * k, 3.55, "#b08a58")
    pane(o, "front", -1.0, 4.75, 6.5, 4.85, 6.25)
    for a, b, low, high in ((1.2, 2.85, 4.8, 6.1), (8.5, 10.2, 4.8, 6.1)):
        pane(o, "front", 0, a, b, low, high)
        o.box("front", 0, a - 0.05, b + 0.05, 0, 0.12, low - 0.1, low - 0.03, "#8f8a82")
    for a, b in ((0.95, 3.15), (8.15, 10.35)):
        pane(o, "front", 0, a, b, 1.6, 3.3, transom=0.75, out=0.1)
        o.box("front", 0, a - 0.05, b + 0.05, 0, 0.16, 1.5, 1.58, "#d8d4ca")
    pane(o, "front", 0, 1.3, 2.4, 0.15, 0.55, panes=1)
    for a, b in ((4.65, 5.6), (6.1, 7.05)):
        o.box("front", 0, a, b, 0, 0.1, 0.9, 3.0, "#2f3234")
        o.box("front", 0, a + 0.12, b - 0.12, 0.09, 0.12, 1.05, 2.85, "#4a555b")
    o.block(3.9, 7.4, -1.3, 0, -0.5, 0.88, "#8f8d88")
    for k in range(5):
        o.block(3.9, 7.4, -1.3 - 0.32 * (5 - k), -1.3 - 0.32 * (4 - k), -0.5, 0.147 * (k + 1), "#8f8d88")
    for t in (3.95, 7.35):
        o.block(t - 0.03, t + 0.03, -1.3, 0, 1.75, 1.81, "#9a9da0")
        for k in range(5):
            o.block(t - 0.03, t + 0.03, -1.3 - 0.32 * (5 - k), -1.3 - 0.32 * (4 - k), 0.147 * (k + 1) + 0.87, 0.147 * (k + 1) + 0.93, "#9a9da0")
        for d, y in ((-2.85, 0.15), (-1.3, 0.88), (-0.1, 0.88)):
            o.block(t - 0.03, t + 0.03, d - 0.03, d + 0.03, y, y + 0.9, "#9a9da0")
    for t in (0.1, 11.5):
        o.box("front", 0, t - 0.06, t + 0.06, 0.05, 0.17, 0, 6.6, "#6a3a36")
    for a in (1.4, 5.0, 8.6):
        for low in (1.6, 4.8):
            pane(o, "back", 8.8, a, a + 1.5, low, low + 1.3)
    stack(o, 5.2, 4.8, 8.6, 10.2, (1.3, 0.6), "#a0503c")
    add(o, 247012521, "Dom z wykuszem, ul. Wierzbna 17", [22.9795200, 53.8463858], [[0, 11.6, 0, 8.8]],
        dict(wall=dust, roof=red, plinth="#5c4642"),
        "11.6 x 8.8 m, eaves 6.7 m, ridge 9.1 m along the street, a bay 4 m wide 1 m before the wall on the upper floor with its own gable, 8.1 m high.",
        "a terraced house with an orange brick-faced ground floor on a dark brown plinth and grey-beige plaster above; in the middle a gabled bay on curved brackets shelters two glazed doors at the top of wide concrete steps with steel rails, a red sheet roof. "
        "Seen: the front. The rear is an estimate. The same brick facing runs on to the corner house next door (way 247012528, not part of this entry). Shop boards are left out on purpose.",
        "a house of the 1970s to 90s, refaced later.")

    # --- 19
    o = _School(h)
    olive, gold, roofing, timber = "#b0a76a", "#c0a256", "#5a4a44", "#4e3630"
    o.body(0.3, 7.7, 0, 8.7, 7.6, plinth_m=0.9, color=olive)
    o.body(7.7, 15.1, 0, 8.7, 7.6, plinth_m=0.9)
    o.roof("hip", "parallel", (0.3, 15.1, 0, 8.7), 7.65, 9.7, 0.45, color=roofing)
    o.box("front", 0, 0.1, 15.3, 0, 0.42, 7.52, 7.66, "#3f302c")
    o.rail("front", -0.2, 1.4, 7.4, 0.0, 7.85, "#3f302c", 0.28, 0.35)
    o.field("front", 0.3, 4.6, 0.0, 0.9, "#8a4234", pattern="brick", lift=0.04)
    o.field("left", 0, 8.7, 0.0, 0.9, "#8a4234", pattern="brick", lift=0.04)
    for a, b, low, high in ((1.6, 4.1, 5.05, 6.45), (1.6, 4.05, 1.9, 3.4), (11.5, 13.5, 5.0, 6.35), (11.2, 13.4, 1.9, 3.35)):
        pane(o, "front", 0, a, b, low, high, panes=3)
        o.box("front", 0, a - 0.08, b + 0.08, 0, 0.14, low - 0.1, low - 0.02, "#6a5a3c")
    for a in (1.65, 3.6, 11.0, 12.95):
        pane(o, "front", 0, a, a + 0.5, 7.05, 7.35, "#3f302c", 1)
    for a, b in ((1.6, 2.35), (3.3, 4.05)):
        pane(o, "front", 0, a, b, 0.2, 0.7, panes=1, out=0.09)
    o.block(4.2, 11.1, -1.4, 0, 3.55, 3.85, gold, "#8c8a84")                        # one long balcony shared by both halves
    o.block(4.2, 7.6, -1.42, 0, 3.5, 3.84, olive, "#8c8a84")
    for y in (4.1, 4.35, 4.6, 4.9):
        o.box("front", 0, 4.25, 7.55, 1.33, 1.38, y, y + 0.1, timber)
        o.block(4.22, 4.27, -1.38, 0, y, y + 0.1, timber)
    for t in (4.25, 5.9, 7.5):
        o.box("front", 0, t - 0.05, t + 0.05, 1.3, 1.4, 3.85, 6.5 if t == 4.25 else 5.0, timber)
    o.block(7.35, 7.6, -1.35, 0, 3.85, 6.7, "#5f463e")                              # boarded screen between the two halves
    lean(o, "front", 0, -1.6, 4.0, 7.65, 6.95, 6.45, "#6b5148", 0.1)
    o.rail("front", 0, 7.65, 11.0, 1.35, 3.85, "#4a4440", 1.0, 0.16)
    o.box("front", 0, 7.75, 10.95, 1.28, 1.33, 3.95, 4.5, "#7b7f86")
    o.block(10.97, 11.02, -1.35, 0, 4.8, 4.86, "#4a4440")
    for a in (6.4, 8.0):
        o.box("front", 0, a, a + 0.95, 0, 0.07, 3.85, 6.3, "#f0efeb")
        o.box("front", 0, a + 0.1, a + 0.85, 0.06, 0.09, 4.0, 6.2, "#4a555b")
    for a, b in ((5.9, 7.45), (7.95, 9.5)):
        o.box("front", 0, a, b, 0, 0.04, 0.9, 3.4, "#5b4a38")                       # deep entrances under the balcony
        o.box("front", 0, a + 0.3, b - 0.3, 0.03, 0.08, 0.9, 3.1, timber)
    for k in range(4):
        o.block(5.8 - 0.1 * (3 - k), 9.6 + 0.1 * (3 - k), -0.5 - 0.3 * (3 - k), 0, -0.5, 0.22 * (k + 1), "#9a5a44")
    for t, c in ((0.36, "#4f403c"), (15.04, "#6a4a42")):
        o.box("front", 0, t - 0.06, t + 0.06, 0.02, 0.14, 0, 7.5, c)
    o.box("front", 0, 0.6, 1.1, 0.0, 0.04, 2.3, 2.6, "#d8d5cc")
    o.text("front", 0, 0.85, 2.35, 0.2, "19", "#3a3632", out=0.07)
    for low in (1.9, 5.05):
        pane(o, "left", 0.3, 5.7, 7.2, low, low + 1.4)
        pane(o, "right", 15.1, 2.6, 4.0, low, low + 1.4)
    for a in (1.6, 5.2, 8.8, 12.2):
        for low in (1.9, 5.05):
            pane(o, "back", 8.7, a, a + 1.7, low, low + 1.4)
    stack(o, 7.8, 4.4, 9.2, 10.8, (1.3, 0.7), "#5f5a58")
    add(o, 247012523, "Dom bliźniaczy ze wspólnym balkonem, ul. Wierzbna 19", [22.9799195, 53.8466915], [[0.3, 15.1, 0, 8.7]],
        dict(wall=gold, roof=roofing, plinth="#8a4234"),
        "14.8 x 8.7 m, eaves 7.6 m, a hipped roof up to 9.7 m, a balcony 6.9 m long and 1.4 m deep.",
        "a semi-detached house whose halves differ in colour, olive on the corner of ul. Nowomiejska and mustard beside it, both with wide three-light windows; one long balcony with brown timber rails and a small roof on the left part and an iron rail on the right, a brick plinth, the plate 19. "
        "Seen: the front and the left side. The entrances behind shrubs, the window places on the left side, the right side and the rear are estimates.",
        cube + ", insulated and painted later.")

    # --- 23
    o = _School(h)
    blush, tin, char = "#c8a995", "#a3b1b7", "#49362a"
    o.body(2.0, 10.2, 0, 12.3, 3.75, plinth_m=0.2)
    o.roof("gable", "perpendicular", (2.0, 10.2, 0, 12.3), 3.8, 6.95, 0.45, color=tin, gable=char, pattern="timber", verge_m=0.35)
    o.box("front", 0, 2.0, 10.2, 0, 0.06, 3.62, 3.74, "#7a4a40")
    for a, b in ((3.75, 4.75), (7.75, 8.7)):
        pane(o, "front", 0, a, b, 1.55, 2.95, glass="#8a978c")
        o.box("front", 0, a - 0.12, b + 0.1, 0, 0.14, 1.43, 1.53, "#8a6a5c")
    pane(o, "front", 0, 5.4, 6.95, 4.7, 5.65, "#3a2a22", casing="#33241c")
    o.text("front", 0, 9.55, 3.2, 0.22, "23", "#6a5a4e", out=0.05)
    for t in (2.15, 10.05):
        o.box("front", 0, t - 0.1, t + 0.1, 0, 0.4, 3.5, 3.72, "#4a3026")
    for d in (2.0, 5.2, 7.6):
        pane(o, "left", 2.0, d, d + 1.1, 1.5, 2.9)
    o.box("right", 10.2, 3.2, 4.4, 0, 0.04, 1.3, 2.7, "#2f2c2a")                    # a window taken out during works in 2024
    leaf(o, "right", 10.2, 7.4, 0.95, 0.3, 2.4, "#4a2a24", steps=1)
    o.box("right", 10.2, 6.7, 8.1, 0, 0.8, 2.65, 2.72, "#8c8f90")
    pane(o, "right", 10.2, 9.6, 10.6, 1.5, 2.8)
    o.block(0, 2.0, 9.3, 12.2, -0.5, 2.9, "#dcdad2")
    o.box("left", 2.0, 9.1, 12.4, 0, 2.1, 2.9, 3.05, tin, tin)
    pane(o, "front", 9.3, 0.5, 1.4, 1.2, 2.4)
    for a in (3.4, 7.4):
        pane(o, "back", 12.3, a, a + 1.2, 1.5, 2.9)
    stack(o, 6.3, 6.0, 6.6, 7.9, (1.3, 0.6), "#7d5a4e")
    add(o, 247012524, "Dom z drewnianym szczytem, ul. Wierzbna 23", [22.9803880, 53.8470553], [[2.0, 10.2, 0, 12.3], [0, 2.0, 9.3, 12.2]],
        dict(wall=blush, roof=tin, plinth="#b59a88"),
        "8.2 x 12.3 m, gable to the street, eaves 3.75 m, ridge 6.95 m, a low annexe 2 m wide at the rear left.",
        "a low house on the pavement, gable to the street: smooth blush-beige plaster below, a gable of dark charred-looking boards with one brown window above, a pale blue-grey corrugated roof. "
        "Seen: the front and both long sides at a slant; a window on the right side was missing in August 2024 because of works. The places of the side windows are estimates, the rear too.",
        "pre-1940 looks plausible: a long low house set gable to the street with a boarded gable, probably timber under the plaster.")

    # --- 23A
    o = _School(h)
    rough, plum, brown, rust = "#c3c3c0", "#6b5555", "#54443f", "#8c4e2c"
    o.body(0, 8.9, 2.1, 10.1, 7.6, plinth_m=1.25)
    o.body(2.85, 6.15, 0, 2.1, 3.95, plinth_m=1.25)
    o.roof("hip", "perpendicular", (0, 8.9, 2.1, 10.1), 7.65, 9.75, 0.3, color=brown)
    o.box("front", 2.1, -0.2, 9.1, 0, 0.3, 7.52, 7.66, "#3f3431")
    o.block(2.6, 6.5, -0.3, 2.1, 3.95, 4.15, "#5f4a44", "#8c8a84")
    for side, line, a, b, out in (("front", 0, 2.75, 6.25, 0.1), ("left", 2.85, 0, 2.1, 0.1), ("right", 6.15, 0, 2.1, 0.1)):
        o.rail(side, line, a, b, out, 4.15, "#5a3c34", 1.0, 0.13)
        for y, w in ((4.35, 0.2), (4.5, 0.26), (4.65, 0.28), (4.8, 0.25)):          # bellied bars, as four thin hoops
            o.box(side, line, a, b, w, w + 0.03, y, y + 0.03, "#5a3c34")
    pane(o, "front", 0, 3.55, 5.4, 2.05, 3.5, rust)
    o.box("front", 0, 3.45, 5.5, 0, 0.14, 1.93, 2.02, rust)
    pane(o, "front", 2.1, 1.15, 2.4, 2.1, 3.4, rust)
    o.box("front", 2.1, 1.05, 2.5, 0, 0.14, 1.98, 2.07, rust)
    pane(o, "front", 2.1, 4.4, 5.1, 4.15, 6.2, rust, 1)
    pane(o, "front", 0, 4.0, 5.0, 0.55, 1.0, rust, 1)
    leaf(o, "right", 6.15, 1.35, 0.9, 1.4, 3.4, "#8a4a2a", rust)
    o.block(6.15, 7.6, 0.6, 2.1, -0.5, 1.35, plum, "#b08a80")
    flight(o, 9.4, 7.6, 0.6, 2.1, 0.0, 1.35, 8, plum, "#c09a90")
    for k in range(8):
        a = 7.6 + 1.8 * k / 8
        o.block(a, a + 0.24, 0.6, 0.65, 2.2 - 1.35 * k / 8, 2.26 - 1.35 * k / 8, "#4a3a36")
    for k in range(14):                                                              # the long metal ramp before the porch
        a = 0.6 + 5.9 * k / 14
        o.block(a, a + 5.9 / 14, -1.5, -0.4, 0.05 + 1.2 * k / 14, 0.12 + 1.2 * (k + 1) / 14, "#8f9698", "#9aa1a3")
        o.block(a, a + 5.9 / 14, -1.5, -1.45, 0.95 + 1.2 * k / 14, 1.02 + 1.2 * (k + 1) / 14, "#6a4038")
    o.block(6.5, 7.6, -1.5, 0.6, 1.2, 1.35, "#8f9698", "#9aa1a3")
    for t in (0.65, 3.4, 6.4, 7.5):
        o.block(t - 0.03, t + 0.03, -1.52, -1.46, -0.5, 1.1 + 0.2 * (t - 0.6) if t < 6.5 else 2.25, "#6a4038")
    o.block(6.6, 7.6, -1.58, -1.4, 1.9, 2.35, "#b8527c", "#c86a90")
    for a, b, low, high, n in ((2.9, 4.0, 5.5, 6.35, 1), (4.75, 5.45, 4.85, 6.25, 1), (7.5, 8.65, 4.8, 6.2, 2), (2.9, 4.0, 3.45, 4.3, 1), (4.85, 5.45, 2.0, 3.5, 1),
                               (7.5, 8.65, 2.2, 3.4, 2), (3.7, 4.5, 0.4, 0.95, 1), (4.85, 5.5, 6.9, 7.25, 1), (7.5, 8.15, 6.9, 7.25, 1)):
        pane(o, "right", 8.9, a, b, low, high, rust, n)
    for d in (3.4, 7.2):
        for low in (2.1, 4.8):
            pane(o, "left", 0, d, d + 1.1, low, low + 1.3, rust)
    for a in (1.2, 5.8):
        for low in (2.1, 4.8):
            pane(o, "back", 10.1, a, a + 1.6, low, low + 1.4, rust)
    stack(o, 6.6, 6.6, 8.3, 10.8, (1.2, 0.7), "#7a7672")
    add(o, 247012522, "Dom z balkonem nad gankiem, ul. Wierzbna 23A", [22.9804958, 53.8471390], [[0, 8.9, 2.1, 10.1], [2.85, 6.15, 0, 2.1]],
        dict(wall=rough, roof=brown, plinth=plum),
        "8.9 x 8 m, eaves 7.6 m, a hipped roof up to 9.75 m, a porch 3.3 x 2.1 m and 4 m high with a balcony on top.",
        "a two-storey cube in rough pale grey plaster on a plum-brown basement, brown windows of many sizes on the right side, a block-like porch with a balcony above it behind bellied iron bars, steps on the right and a long metal ramp with flower boxes along the front. "
        "Seen: the front and the right side. The left side and the rear are estimates. The plate on the porch reads 23; the map calls the house 23A.",
        cube + ".")

    # --- 23B, the pale house at the back and the mustard house before it
    o = _School(h)
    mustard, brown, dull, pale = "#c9a04a", "#6a4c40", "#a9a69e", "#aab4b8"
    o.body(2.5, 11.9, 5.1, 16, 3.6, plinth_m=0.4, color=dull)
    o.roof("gable", "perpendicular", (2.5, 11.9, 5.1, 16), 3.35, 7.8, 0.25, color=pale, gable=dull, verge_m=0.2)
    o.body(0, 4.0, 6.0, 10.2, 3.4, plinth_m=0.4, color=dull)
    o.roof("gable", "parallel", (0, 6.0, 6.0, 10.2), 3.6, 5.85, 0.25, color="#d5d8d8", gable=dull, verge_m=[0.25, 0.0])
    o.body(10.3, 18.8, -1.7, 5.0, 2.55, plinth_m=0.1)
    o.body(11.9, 21.2, 5.0, 11.4, 2.6, plinth_m=0.1)
    _crest(o, -1.7, 5.0, [(10.3, 3.6), (11.3, 5.35)], 2.5, mustard, 0.1, brown)     # the steep sides of the upper floor
    _crest(o, -1.7, 5.0, [(17.8, 5.35), (18.8, 3.6)], 2.5, mustard, 0.1, brown)
    o.block(11.3, 17.8, -1.7, 5.0, 2.5, 5.35, mustard, brown)
    slope(o, 11.0, 18.1, -2.6, 5.0, 5.4, 6.1, mustard, brown, floor=None)
    slope(o, 11.3, 17.8, -1.7, 5.0, 5.4, 6.0, mustard, brown, floor=5.2)
    slope(o, 11.8, 21.4, 11.6, 5.0, 2.85, 5.2, mustard, brown, floor=2.5)
    o.box("front", -1.7, 11.0, 18.1, 0.85, 0.95, 5.2, 5.42, "#5a3f36")
    o.block(10.3, 18.8, -2.7, -1.7, 2.3, 2.55, "#8a4f3c", "#a59a8c")
    o.rail("front", -1.7, 11.3, 18.3, 0.95, 2.55, "#4a3a34", 0.95, 0.13)
    for a, b in ((11.5, 12.9), (13.3, 14.6), (15.2, 17.9)):
        o.box("front", -1.7, a, b, 0.9, 1.2, 3.35, 3.7, "#c877a0", "#d489ae")       # petunias along the rail
    for a, b in ((11.85, 13.2), (13.6, 14.9)):
        pane(o, "front", -1.7, a, b, 3.5, 4.75, rust)
    pane(o, "front", -1.7, 15.7, 16.6, 2.6, 4.75, rust, 1)
    leaf(o, "front", -1.7, 11.05, 0.85, 0.05, 2.1, "#6a3c26", rust)
    pane(o, "front", -1.7, 11.8, 12.95, 0.75, 2.05, rust)
    leaf(o, "front", -1.7, 13.65, 0.85, 0.05, 2.1, "#a5713a", "#8c5c30")
    o.box("front", -1.7, 15.1, 17.5, 0, 0.06, 0.0, 2.1, "#4a3630")
    for k in range(1, 6):
        o.box("front", -1.7, 15.1, 17.5, 0.06, 0.08, 0.35 * k, 0.35 * k + 0.03, "#33241f")
    for t in (10.45, 14.75, 18.5):
        o.block(t - 0.13, t + 0.13, -2.6, -2.34, -0.5, 2.3, "#8a4f3c")
    for d in (6.4, 9.0):
        pane(o, "right", 21.2, d, d + 1.2, 1.0, 2.1, rust)
    pane(o, "right", 18.8, 1.0, 2.2, 1.0, 2.1, rust)
    pane(o, "front", 5.1, 8.6, 9.4, 3.9, 4.9)
    pane(o, "front", 5.1, 5.4, 6.6, 1.2, 2.6)
    for a in (4.0, 8.2):
        pane(o, "back", 16, a, a + 1.6, 1.2, 2.6)
    pane(o, "back", 16, 6.4, 7.9, 4.2, 5.6)
    pane(o, "left", 0, 7.4, 8.8, 1.2, 2.6)
    for d in (11.4, 13.6):
        pane(o, "left", 2.5, d, d + 1.2, 1.2, 2.6)
    stack(o, 9.7, 7.6, 5.4, 7.6, (0.8, 1.2), "#c9c6bf")
    add(o, 439609774, "Dom z ukwieconym balkonem, ul. Wierzbna 23B", [22.9805672, 53.8471944], [[2.5, 11.9, 5.1, 16], [0, 4.0, 6.0, 10.2], [10.3, 18.8, -1.7, 5.0], [11.9, 21.2, 5.0, 11.4]],
        dict(wall=mustard, roof=brown, plinth="#9a8a70"),
        "two joined houses: in front a mustard one 8.5 x 6.7 m, 5.4 to 6.1 m high with low rear rooms; behind it on the left a pale one 9.4 x 10.9 m, gable to the street, ridge 7.8 m, with a side wing.",
        "at the back of the yard of 23A a small mustard house with steep brown roof sides, two doors, a window and a garage below and a balcony along the whole upper floor, full of pink petunias; behind it the bare grey gable and the pale sheet roof of an older-looking house in the same outline on the map. "
        "Seen: the front of the mustard house from 20 m away and a strip of the grey gable. Everything else is known only from the survey and the orthophoto; all side and rear windows are estimates and solar panels on the left slope are left out.",
        "the mustard part 1990s or later by its shape, the grey part 1960s to 80s.", frame_turn_deg=-18.4)

    return E


def _mlynska(h):
    """Ul. Młyńska from Wierzbna to the Netta end. All shop and office signs are left out on purpose, only the house names painted on the blocks stay."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt = _kit(h, "ul. Młyńska, Augustów")
    unseen = " The rear and the side walls that the street does not show are estimates."
    cube = "a house of the 1960s to 80s by its shape."
    low_old = "a low old town house; it may well be older than 1939, but no source says so."
    white = "#f0efeb"

    # --- 1, the corner house with the date
    o = _School(h)
    plaster, sheet, granite = "#d5d3cd", "#3f4649", "#4f4d4d"
    o.body(0.1, 9.0, 0, 11.1, 5.7, plinth_m=0.3)
    o.roof("gable", "parallel", (0.1, 9.0, 0, 11.1), 5.7, 9.7, 0.3, color=sheet, gable=plaster, verge_m=0.08)
    o.block(1.95, 6.6, -0.02, 4.0, 5.5, 7.1, plaster)
    o.roof("gable", "perpendicular", (1.95, 6.6, -0.02, 5.4), 7.1, 9.0, 0.06, color=sheet, gable=plaster, verge_m=[0.05, 0.0])
    tilt(o, 0.2, 8.9, 8.2, 11.1, 8.9, 7.3, plaster, sheet, 5.4)
    o.field("front", 0.1, 2.0, 0.1, 3.0, granite)
    o.field("front", 7.0, 9.0, 0.1, 3.0, granite)
    o.field("right", 0.1, 11.1, 0.1, 3.0, granite)
    for at, bars in ((3.62, [[(0.0, 0.3), (0.1, 0.42), (0.1, 0.0)]]),                  # the date 1950 in raised figures
                     (3.92, [[(0.0, 0.0), (0.22, 0.0), (0.22, 0.42), (0.0, 0.42), (0.0, 0.21), (0.22, 0.21)]]),
                     (4.28, [[(0.0, 0.0), (0.22, 0.0), (0.22, 0.22), (0.0, 0.22), (0.0, 0.42), (0.22, 0.42)]]),
                     (4.64, [[(0.0, 0.0), (0.22, 0.0), (0.22, 0.42), (0.0, 0.42), (0.0, 0.0)]])):
        for bar in bars:
            o.stroke("front", -0.02, [(at + x, 7.75 + y) for x, y in bar], 0.07, "#77746e", 0.0, 0.07)
    pane(o, "front", -0.02, 2.6, 6.0, 5.2, 6.95, "#8d9296", panes=3)
    o.box("front", -0.02, 2.6, 6.0, 0.05, 0.12, 4.75, 5.2, "#c3c1bb")
    pane(o, "front", 0, 2.1, 4.1, 0.35, 2.95, "#d9d9d6", panes=2)
    pane(o, "front", 0, 5.2, 6.9, 0.35, 2.95, "#d9d9d6", panes=2)
    leaf(o, "front", 0, 4.65, 1.0, 0.12, 2.5, "#56636a", "#d9d9d6")
    o.box("front", 0, 2.0, 7.0, 0, 0.12, 3.0, 3.45, "#c3c1bb")
    many(o, "left", 0.1, [3.0, 7.5], 1.0, [6.1], 1.2)
    add(o, 440237286, "Dom z datą 1950, ul. Młyńska 1", [22.9787837, 53.8455995], [[0.1, 9.0, 0, 11.1]],
        dict(wall=plaster, roof=sheet, plinth=granite),
        "8.9 x 11.1 m, street eaves 5.7 m, ridge 9.7 m along Młyńska, the front gable 4.6 m wide and 9 m high; behind it one slope that falls towards Wierzbna.",
        "a pale grey corner house: a middle gable with the raised date 1950 above a wide three-part window, low edges of dark seamed sheet on both sides, a ground floor in dark grey granite with a wide glazed opening; the gable to Wierzbna is blank. Seen: the front and the Wierzbna side." + unseen,
        "the date on the gable says 1950; the cladding, windows and roof are of the 1990s or later.", base=0.0)

    # --- the part along Wierzbna
    o = _School(h)
    o.body(0.1, 8.9, 0, 22.2, 6.9, plinth_m=0.3)
    tilt(o, 0.0, 9.1, 0, 22.2, 8.8, 7.15, plaster, sheet, 6.7)
    for a, b in ((5.5, 9.0), (16.3, 19.8)):
        o.block(5.6, 8.92, a, b, 6.7, 7.2, plaster)
        o.roof("gable", "parallel", (5.2, 8.92, a, b), 7.2, 8.6, 0.05, color=sheet, gable=plaster, verge_m=0.05)
    o.box("right", 8.9, 0, 2.55, 0, 0.35, 0.9, 7.0, "#45484c")
    for y in (2.2, 3.7, 5.2):
        o.box("right", 8.9, 0.15, 2.4, 0.3, 0.4, y - 1.2, y + 0.2, "#4f7f9c")
    o.box("right", 8.9, 0.15, 2.4, 0.3, 0.4, 5.5, 6.75, "#4f7f9c")
    o.box("right", 8.9, 0, 22.2, 0, 0.45, 6.82, 7.0, sheet)
    for a, b in ((3.2, 5.6), (9.2, 12.3), (14.6, 16.6), (18.8, 20.6)):
        pane(o, "right", 8.9, a, b, 4.6, 6.4, "#b9bcbe", panes=3)
        o.rail("right", 8.9, a - 0.1, b + 0.1, 0.12, 4.35, "#9a9da0", 0.85, 0.9)
    o.box("right", 8.9, 2.55, 22.2, 0, 0.7, 2.95, 3.5, "#c9c7c1")                      # the upper floor comes forward over the arcade
    for d in (6.1, 8.2, 10.4, 12.6):
        _pillar(o, 9.4, d, 0.16, 0.5, 2.95, "#cfc8b6")
        for y in (1.1, 1.6, 2.1):
            _pillar(o, 9.4, d, 0.17, y, y + 0.14, "#8d9296")
    o.field("right", 2.55, 22.2, 0.5, 2.95, granite)
    o.box("right", 8.9, 2.8, 22.2, 0, 1.9, -0.5, 0.5, "#77736c", "#a7a39b")
    for k in range(3):
        o.box("right", 8.9, 4.0, 14.5, 1.9, 2.8 - 0.3 * k, -0.5, 0.16 * (k + 1), "#8a857c")
    for a, b in ((3.1, 5.2), (14.4, 18.2), (19.0, 21.6)):
        pane(o, "right", 8.9, a, b, 0.75, 2.85, "#d9d9d6", panes=3, transom=0.6)
    for d in (5.9, 9.2, 18.6):
        leaf(o, "right", 8.9, d, 0.95, 0.5, 2.7, "#9aa0a3", "#d9d9d6")
    many(o, "back", 22.2, [2.2, 4.5, 6.8], 1.2, [1.2, 4.3], 1.4)
    add(o, 245882887, "Dom z podcieniem od ul. Wierzbnej, ul. Młyńska 1", [22.9787778, 53.8456018], [[0.1, 8.9, 0, 22.2]],
        dict(wall=plaster, roof=sheet, plinth=granite),
        "8.8 x 22.2 m, one slope from 8.8 m at the yard down to 7.1 m at Wierzbna, two small gables about 8.6 m high.",
        "the long wing of the corner house: a tall blue glazed bay in a dark frame, two small plain gables between dark sheet roofs, upper windows with steel rails, and below them a shallow arcade on round light columns with steel rings, dark granite walls and a raised pavement with planters. "
        "Seen: the Wierzbna side at an angle; the exact places of its doors and windows are read from that angle and are estimates, as are the rear and the yard side.",
        "1990s or early 2000s by its forms.", base=0.0)

    # --- 2 / 3
    o = _School(h)
    plaster, sheet = "#d8d7d2", "#7d4a40"
    o.body(0.3, 10, 0, 9.1, 4.4, plinth_m=0.7)
    o.body(6.5, 10, 9.0, 11.1, 2.9, plinth_m=0.3)
    slope(o, 6.4, 10.1, 11.2, 9.0, 2.85, 3.75, plaster, sheet, floor=2.7)
    o.roof("gable", "parallel", (0.3, 10, 0, 9.1), 4.4, 7.75, 0.3, color=sheet, gable=plaster, verge_m=0.15)
    stack(o, 4.0, 5.0, 7.2, 8.6, (0.9, 0.55), "#9a5a45")
    pane(o, "front", 0, 1.5, 2.85, 1.65, 3.15)
    pane(o, "front", 0, 7.6, 9.0, 1.85, 3.15, "#d9d9d6", panes=1)
    o.box("front", 0, 7.5, 9.1, 0, 0.18, 3.15, 3.4, "#e4e4e0")
    for a, b in ((3.8, 5.6), (5.95, 6.85)):
        o.box("front", 0, a, b, 0, 0.06, 0.75, 2.95, "#8f9599")
        n = 2 if b - a > 1.2 else 1
        for k in range(n):
            x = a + (b - a) * k / n
            o.box("front", 0, x + 0.1, x + (b - a) / n - 0.1, 0.05, 0.09, 0.95, 2.8, "#4a555b")
    stairs(o, "front", 0, 2.3, 10.2, 1.9, 0.72, 5, "#a19c93")
    o.rail("front", 0, 2.4, 3.5, 1.1, 0.72, "#9aa0a3", 0.95, 0.5)
    o.rail("front", 0, 7.2, 10.1, 1.1, 0.72, "#9aa0a3", 0.95, 0.5)
    many(o, "left", 0.3, [2.4, 6.3], 1.0, [1.5], 1.3)
    many(o, "back", 9.1, [1.8, 4.6], 1.1, [1.4], 1.3)
    add(o, 245882903, "Niski dom z ceglanym kominem, ul. Młyńska 2", [22.9788982, 53.8455534], [[0.3, 10, 0, 9.1], [6.5, 10, 9.0, 11.1]],
        dict(wall=plaster, roof=sheet, plinth="#8d8a84"),
        "9.7 x 9.1 m with a small rear lean-to, eaves 4.4 m, ridge 7.75 m along the street.",
        "a low pale grey plaster house with a red-brown seamed roof, a brick chimney, two glazed doors up wide concrete steps with steel rails. The plate on the house reads 2, the map says 3. Seen: the front. Two shop boards are left out on purpose." + unseen, low_old)

    # --- 4
    o = _School(h)
    brick, sheet = "#c9b27d", "#7f8d97"
    o.body(0, 10, 0, 9.9, 4.4, plinth_m=0.8, pattern="brick")
    o.roof("gable", "parallel", (0, 10, 0, 9.9), 4.4, 8.15, 0.3, color=sheet, gable=brick, pattern="brick", verge_m=0.15)
    for k in range(25):                                                                # a row of dentils under the eave
        o.box("front", 0, 0.15 + 0.4 * k, 0.35 + 0.4 * k, 0, 0.1, 3.85, 4.0, "#b59d68")
    o.box("front", 0, 0, 10, 0, 0.12, 4.0, 4.15, "#b59d68")
    stack(o, 4.7, 5.0, 7.6, 8.9, (0.9, 0.55), "#a5a29b")
    for a, b in ((1.7, 2.95), (6.95, 8.2)):
        pane(o, "front", 0, a, b, 1.75, 3.25)
        o.box("front", 0, a - 0.1, b + 0.1, 0, 0.07, 3.25, 3.45, "#b59d68")
    leaf(o, "front", 0, 4.05, 0.85, 1.1, 3.05, "#5d4636")
    leaf(o, "front", 0, 5.8, 0.95, 1.1, 3.05, "#e8e6e0")
    o.box("front", 0, 0.5, 6.6, 0, 1.6, -0.5, 1.08, "#a9a49a", "#b8b3a9")
    for k in range(5):
        o.box("front", 0, 6.6 + 0.3 * k, 6.9 + 0.3 * k, 0.2, 1.5, -0.5, 1.08 * (5 - k) / 6, "#a9a49a")
    o.box("front", 0, 0.5, 5.0, 1.5, 1.58, 1.1, 2.0, "#8a7356", pattern="timber")
    for d, w in ((2.6, 0.7), (7.0, 0.7)):
        pane(o, "left", 0, d, d + w, 1.9, 2.8, panes=1)
    pane(o, "left", 0, 4.3, 5.4, 5.0, 6.2)
    pane(o, "right", 10, 4.3, 5.4, 5.0, 6.2)
    many(o, "back", 9.9, [2.0, 5.0, 8.0], 1.1, [1.6], 1.3)
    add(o, 245882884, "Dom z żółtej cegły, ul. Młyńska 4", [22.9792453, 53.8454167], [[0, 10, 0, 9.9]],
        dict(wall=brick, roof=sheet, plinth="#8d8a84"),
        "10 x 9.9 m, eaves 4.4 m, ridge 8.15 m along the street.",
        "a low house of bare yellow brick with a toothed cornice, a blue-grey seamed roof, two doors on a raised terrace with a boarded rail. Seen: the front and part of the left gable." + unseen, low_old)

    # --- 5
    o = _School(h)
    wall, shade, sheet = "#dccf9f", "#cfc193", "#a9adb0"
    o.body(0.8, 11.2, 2.8, 11.2, 7.7, plinth_m=0.9)
    o.body(5.2, 9.3, 0, 3.0, 4.2, plinth_m=0.9)
    o.body(0.8, 11.2, 11.1, 15.6, 5.8, plinth_m=0.5)
    o.roof("gable", "parallel", (0.8, 11.2, 2.8, 11.2), 7.7, 10.4, 0.35, color=sheet, gable=wall, verge_m=0.15)
    slope(o, 0.7, 11.3, 15.8, 11.0, 5.7, 7.6, wall, sheet, floor=5.5)
    o.field("front", 0.8, 5.2, 0.9, 7.4, shade, start=2.8)
    o.block(5.0, 9.5, -0.25, 2.9, 4.2, 4.4, "#6a5a4e")
    for a, b in ((2.6, 3.9), (8.4, 9.7)):
        pane(o, "front", 2.8, a, b, 5.45, 6.85)
    pane(o, "front", 2.8, 5.7, 6.5, 5.0, 6.85, panes=1)
    pane(o, "front", 2.8, 2.5, 3.8, 1.9, 3.5)
    pane(o, "front", 0, 6.1, 8.5, 1.8, 3.6, panes=3)
    leaf(o, "left", 5.2, 1.6, 0.95, 0.9, 3.0, "#6b4a33")
    for k in range(5):
        o.block(4.0 - 0.0, 5.2, 0.7 - 0.3 * (4 - k), 2.4, -0.5, 0.18 * (k + 1), "#a19c93")
    stack(o, 3.0, 6.2, 9.4, 11.0, (0.9, 0.55), "#9a5a45")
    stack(o, 9.0, 7.6, 9.6, 11.1, (0.9, 0.55), "#9a5a45")
    pane(o, "left", 0.8, 6.4, 7.5, 8.1, 9.2)
    many(o, "left", 0.8, [5.2, 9.2], 1.1, [1.9, 5.2], 1.4)
    many(o, "back", 15.6, [2.6, 6.0, 9.4], 1.3, [1.7], 1.4)
    add(o, 245882912, "Żółty dom z gankiem, ul. Młyńska 5A", [22.9794360, 53.8453416], [[0.8, 11.2, 2.8, 11.2], [5.2, 9.3, 0, 3.0], [0.8, 11.2, 11.1, 15.6]],
        dict(wall=wall, roof=sheet, plinth="#5a4238"),
        "10.4 x 8.4 m, eaves 7.7 m, ridge 10.4 m, a flat porch 4.2 m high in front and a lower part behind under one slope.",
        "a two-storey pale yellow house on a dark brown plinth, its left half a shade darker, light grey metal roof, two brick chimneys, a closed porch with a three-part window and the door on its side. Seen: the front and the left gable." + unseen,
        "1950s to 1970s by its shape.")

    # --- 6
    o = _School(h)
    cream, sheet, brown = "#e0d8bf", "#4f3a33", "#5a3c2c"
    o.body(0.2, 10, 0, 9.1, 4.6, plinth_m=1.1)
    o.body(1.0, 8.6, 9.0, 11.0, 3.0, plinth_m=0.4)
    slope(o, 0.9, 8.7, 11.1, 9.0, 2.95, 3.9, cream, sheet, floor=2.8)
    o.roof("gable", "parallel", (0.2, 10, 0, 9.1), 4.6, 7.4, 0.35, color=sheet, gable=cream, verge_m=0.2)
    for a, b, low in ((1.2, 2.7, 2.2), (7.4, 9.0, 2.2)):
        pane(o, "front", 0, a, b, low, 3.75, brown, casing=brown, wide=0.1)
        for k in range(6):
            x = a + (b - a) * (k + 0.5) / 6
            o.box("front", 0, x - 0.015, x + 0.015, 0.1, 0.13, low, 3.75, "#2f2a27")
    leaf(o, "front", 0, 3.6, 1.1, 1.2, 3.75, "#6a4329", brown)
    leaf(o, "front", 0, 6.5, 0.95, 1.2, 3.75, "#6a4329", brown)
    stairs(o, "front", 0, 1.0, 7.4, 2.4, 1.2, 6, "#a7a299")
    stack(o, 5.5, 4.6, 6.9, 8.3, (0.8, 0.55), "#a08a70")
    pane(o, "left", 0.2, 4.0, 4.8, 4.9, 6.2, brown, panes=1)
    leaf(o, "left", 0.2, 5.4, 0.8, 4.4, 6.3, brown, brown)
    balcony(o, "left", 0.2, 3.5, 6.1, 0.9, 4.4, "#4a3a30")
    many(o, "back", 11.0, [2.6, 6.8], 1.1, [1.2], 1.2)
    add(o, 245882915, "Kremowy dom ze schodami, ul. Młyńska 6", [22.9796186, 53.8452697], [[0.2, 10, 0, 9.1], [1.0, 8.6, 9.0, 11.0]],
        dict(wall=cream, roof=sheet, plinth="#57493f"),
        "9.8 x 9.1 m, eaves 4.6 m, ridge 7.4 m along the street, a low rear part.",
        "a low cream house on a high dark plinth, brown casings, barred windows and two doors up broad concrete steps that take most of the front, dark seamed roof, a balcony in the left gable. Seen: the front and the left gable; the right gable is bare weathered plaster." + unseen, low_old)

    # --- 7a
    o = _School(h)
    grey = "#85888a"
    o.body(0.3, 9.3, 0, 8.2, 7.2, plinth_m=0.6)
    o.roof("hip", "parallel", (0.3, 9.3, 0, 8.2), 7.2, 8.4, 0.45, color="#3b3f42")
    pane(o, "front", 0, 0.9, 4.4, 5.0, 6.35, panes=3)
    leaf(o, "front", 0, 5.5, 0.9, 4.6, 6.6, "#d9dde0")
    o.block(-0.6, 6.4, -2.4, 0, 4.3, 4.6, "#d7d6d2")
    o.block(-0.6, 6.4, -2.4, -2.25, 4.6, 5.55, "#e2e1dd")
    for t in (-0.6, 6.25):
        o.block(t, t + 0.15, -2.4, 0, 4.6, 5.55, "#e2e1dd")
    for t in (-0.4, 2.8, 6.1):
        o.block(t - 0.12, t + 0.12, -2.35, -2.1, -0.3, 4.3, "#cfcdc8")
    o.block(-0.6, 4.4, -2.4, -2.25, 0, 0.9, "#e2e1dd")
    pane(o, "front", 0, 0.5, 4.0, 1.7, 3.4, panes=3)
    leaf(o, "front", 0, 5.5, 1.0, 0.6, 2.9, "#eceae5", steps=3)
    many(o, "left", 0.3, [2.4, 5.8], 1.2, [1.7, 5.0], 1.35)
    many(o, "right", 9.3, [2.4, 5.8], 1.2, [1.7, 5.0], 1.35)
    many(o, "back", 8.2, [2.2, 4.8, 7.4], 1.2, [1.7, 5.0], 1.35)
    stack(o, 5.8, 4.6, 8.0, 9.2, (0.8, 0.55), "#6d6f72")
    add(o, 245882920, "Szary dom z tarasem, ul. Młyńska 7A", [22.9798295, 53.8451866], [[0.3, 9.3, 0, 8.2]],
        dict(wall=grey, roof="#3b3f42", plinth="#5b5d5f"),
        "9 x 8.2 m, eaves 7.2 m, a low hipped roof to 8.4 m.",
        "a dark grey two-storey cube after a recent renovation, with a deep white terrace on posts in front of the left two thirds. Seen: the front; tall thujas hide its right edge." + unseen, cube)

    # --- 8
    o = _School(h)
    peach, rail = "#dcbb98", "#6b3f31"
    o.body(0.6, 8.9, 1.2, 9.6, 7.1, plinth_m=1.2)
    o.body(4.6, 8.9, 0, 1.4, 4.2, plinth_m=1.2)
    o.body(1.2, 8.4, 9.5, 13.4, 5.9, plinth_m=0.8)
    o.roof("hip", "parallel", (0.6, 8.9, 1.2, 9.6), 7.1, 9.0, 0.5, color="#4d3b36")
    slope(o, 1.1, 8.5, 13.5, 9.4, 5.85, 6.6, peach, "#4d3b36", floor=5.7)
    o.field("front", 5.5, 8.2, 4.2, 6.7, "#cba680", start=1.2)
    pane(o, "front", 1.2, 2.4, 3.7, 5.0, 6.35)
    pane(o, "front", 1.2, 5.9, 7.8, 4.4, 6.35, panes=3)
    pane(o, "front", 1.2, 2.4, 3.75, 2.1, 3.6)
    pane(o, "front", 0, 6.3, 8.7, 2.1, 3.75, panes=3)
    balcony(o, "front", 0, 4.5, 9.0, 0.25, 4.35, rail, "#cfc8ba")
    leaf(o, "left", 4.6, 0.7, 0.85, 1.2, 3.3, "#7a4c34")
    for k in range(6):
        o.block(2.6 + 0.3 * k, 4.6, 0.05, 1.2, -0.5, 0.2 * (k + 1), "#9a4a3f")
    o.rail("front", 0.1, 2.7, 4.5, 0.0, 0.7, rail, 1.0, 0.45)
    many(o, "left", 0.6, [3.4, 7.2], 1.2, [2.1, 5.0], 1.35)
    many(o, "right", 8.9, [3.4, 7.2], 1.2, [2.1, 5.0], 1.35)
    many(o, "back", 13.4, [3.0, 6.4], 1.3, [1.8], 1.4)
    stack(o, 5.4, 5.2, 8.4, 9.7, (0.8, 0.55), "#8f5a45")
    add(o, 245882895, "Brzoskwiniowy dom z balkonem, ul. Młyńska 8", [22.9800029, 53.8451183], [[0.6, 8.9, 1.2, 9.6], [4.6, 8.9, 0, 1.4], [1.2, 8.4, 9.5, 13.4]],
        dict(wall=peach, roof="#4d3b36", plinth="#4f3a33"),
        "8.3 x 8.4 m, eaves 7.1 m, hipped roof to 9 m, a porch block 4.2 m high and a lower rear part.",
        "a peach-coloured two-storey cube on a dark brick plinth: to the right a closed porch with a three-part window and a brown iron balcony on top, red steps with a rail at its side. Seen: the front." + unseen, cube)

    # --- 9
    o = _School(h)
    olive = "#b8a765"
    o.body(0.2, 8.9, 1.2, 10.4, 7.5, plinth_m=1.1)
    o.body(4.4, 8.9, 0, 1.4, 4.3, plinth_m=1.1)
    o.body(1.0, 8.0, 10.3, 13.4, 4.2, plinth_m=0.6)
    o.roof("hip", "parallel", (0.2, 8.9, 1.2, 10.4), 7.5, 9.2, 0.65, color="#6c4238")
    o.block(0.9, 8.1, 10.4, 13.6, 4.2, 4.35, "#6c4238")
    pane(o, "front", 1.2, 1.95, 3.3, 5.2, 6.6)
    pane(o, "front", 1.2, 5.8, 7.6, 4.8, 6.6, panes=3)
    pane(o, "front", 1.2, 1.95, 3.3, 2.1, 3.6)
    pane(o, "front", 0, 5.1, 7.9, 2.1, 3.9, panes=3)
    balcony(o, "front", 0, 4.3, 9.0, 0.25, 4.5, "#6b3f31", "#b3a98d")
    o.box("front", 0, 4.7, 8.6, 0.2, 0.45, 5.05, 5.35, "#c0473c", "#c0473c")
    balcony(o, "left", 0.2, 7.0, 9.4, 1.0, 4.4, "#6b3f31", "#b3a98d")
    many(o, "left", 0.2, [3.4], 1.2, [2.1, 5.2], 1.35)
    leaf(o, "left", 0.2, 8.2, 0.9, 4.4, 6.5, "#e8e6e0")
    leaf(o, "left", 4.4, 0.7, 0.85, 1.1, 3.2, "#6b4a33")
    for k in range(5):
        o.block(2.8 + 0.3 * k, 4.4, 0.05, 1.2, -0.5, 0.22 * (k + 1), "#8a5548")
    many(o, "right", 8.9, [3.4, 7.8], 1.2, [2.1, 5.2], 1.35)
    many(o, "back", 10.4, [2.4, 6.6], 1.3, [5.2], 1.35)
    many(o, "back", 13.4, [3.0, 6.0], 1.2, [1.6], 1.3)
    stack(o, 4.6, 5.8, 8.6, 10.0, (0.9, 0.55), "#8f5a45")
    add(o, 245882924, "Oliwkowy dom z balkonem, ul. Młyńska 9", [22.9801926, 53.8450435], [[0.2, 8.9, 1.2, 10.4], [4.4, 8.9, 0, 1.4], [1.0, 8.0, 10.3, 13.4]],
        dict(wall=olive, roof="#6c4238", plinth="#6a3a30"),
        "8.7 x 9.2 m, eaves 7.5 m, hipped roof to 9.2 m, a porch block 4.3 m high.",
        "a two-storey cube in rough olive-yellow plaster on a brown-red plinth, wide eaves, a closed porch with a three-part window and a balcony full of red geraniums on top. Seen: the front without its left part, which thujas hide; the left side from afar." + unseen, cube)

    # --- 10
    o = _School(h)
    worn, sheet = "#d4d2ca", "#7e8a8f"
    o.body(0.5, 10.8, 0, 9.7, 3.7, plinth_m=0.35)
    o.body(1.4, 7.6, 9.6, 12.8, 2.7, plinth_m=0.2)
    slope(o, 1.3, 7.7, 12.9, 9.6, 2.65, 3.4, worn, sheet, floor=2.5)
    o.roof("gable", "parallel", (0.5, 10.8, 0, 9.7), 3.7, 6.9, 0.35, color=sheet, gable=worn, verge_m=0.15)
    for a, b, c, d in ((1.6, 2.6, 0.6, 2.4), (6.0, 6.7, 1.2, 3.0), (8.4, 9.5, 2.2, 4.0), (3.4, 4.2, 2.6, 4.2)):                      # rust on the old sheet
        for k in range(6):
            x = c + (d - c) * k / 6
            y = 3.7 + 3.2 / 4.85 * (x + (d - c) / 6)
            o.block(a, b, x, x + (d - c) / 6, y - 0.12, y + 0.035, "#96705a", "#96705a")
    stack(o, 5.6, 5.0, 6.4, 7.8, (0.9, 0.6), "#9a5a45")
    green = "#5f7a5c"
    for a, b in ((2.4, 3.9), (7.7, 9.1)):
        pane(o, "front", 0, a, b, 1.1, 2.9, green, transom=0.65)
    leaf(o, "front", 0, 6.2, 1.0, 0.4, 2.6, "#cdd2c6", green, steps=3)
    o.box("front", 0, 5.75, 6.65, 0.1, 0.13, 0.5, 1.3, "#7d9178")
    for a, b, low, high in ((0.5, 1.4, 0.4, 1.2), (4.4, 5.3, 0.4, 0.9), (9.5, 10.6, 0.4, 1.6)):
        o.field("front", a, b, low, high, "#b4aca0")
    o.field("left", 1.0, 4.2, 0.5, 2.6, "#b8b0a4")
    many(o, "back", 12.8, [3.0, 6.0], 0.9, [1.0], 1.1)
    pane(o, "left", 0.5, 4.2, 5.2, 4.2, 5.3, green)
    add(o, 245882882, "Stary biały dom, ul. Młyńska 10", [22.9803686, 53.8449741], [[0.5, 10.8, 0, 9.7], [1.4, 7.6, 9.6, 12.8]],
        dict(wall=worn, roof=sheet, plinth="#a39d92"),
        "10.3 x 9.7 m, eaves 3.7 m, ridge 6.9 m along the street; the lowest house of this row.",
        "a very low, weathered white house with scarred plaster, green window frames, a peeling white and green door, a blue-grey sheet roof with patches of rust and a brick chimney. Seen: the front and part of the left gable." + unseen,
        "by its height, windows and door very likely older than 1939, but no source says so.")

    # --- 11
    o = _School(h)
    lilac, upper, slate = "#b9b6bf", "#e8e7e3", "#4b4d52"
    o.body(0.3, 12.5, 0, 13.2, 8.4, plinth_m=0.9)
    o.body(1.2, 11.4, 13.1, 30.3, 6.1, plinth_m=0.5, color="#cfccd0")
    o.roof("gable", "parallel", (0.3, 12.5, 0, 13.2), 8.4, 11.0, 0.35, color="#3f4347", gable=upper, verge_m=0.15)
    slope(o, 1.0, 11.6, 13.1, 30.5, 7.2, 6.2, "#cfccd0", "#5a5e62", floor=5.9)
    o.field("front", 0.3, 12.5, 7.0, 8.15, upper)
    o.field("left", 0.1, 13.1, 4.6, 8.15, upper)
    frame = "#e9e8e4"
    for t in (1.8, 3.65, 5.35, 7.1, 9.0, 10.95):
        _arched(o, "front", 0, t - 0.48, t + 0.48, 5.45, 6.9, frame, rise=0.22)
    for t in (3.7, 5.6, 7.5, 9.3):
        pane(o, "front", 0, t - 0.45, t + 0.45, 2.0, 3.55, frame, transom=0.45)
    for t in (1.75, 11.5):
        leaf(o, "front", 0, t, 0.95, 1.1, 3.5, "#54606a", frame)
    for a, b, p, q in ((0.3, 3.0, 3.0, 4.8), (10.2, 12.9, 10.2, 8.4)):
        o.block(a, b, -1.5, 0, -0.5, 1.1, slate, "#8d8a86")
        flight(o, q, p, -1.5, -0.2, 0.0, 1.1, 6, "#77757a")
        o.rail("front", 0, a + 0.1, b - 0.1, 1.42, 1.1, "#303336", 1.0, 0.5)
    many(o, "left", 0.3, [4.2, 9.0], 1.0, [8.0], 1.1)
    many(o, "left", 0.3, [3.0, 6.6, 10.2], 1.0, [2.0, 5.3], 1.4)
    many(o, "left", 1.2, [15.5, 19, 22.5, 26], 1.1, [1.6, 4.0], 1.35)
    balcony(o, "left", 1.2, 14.2, 27.0, 1.1, 3.7, "#4a4e52")
    many(o, "back", 30.3, [3.5, 6.3, 9.1], 1.2, [1.6, 4.0], 1.35)
    stack(o, 4.2, 6.8, 10.2, 11.8, (1.0, 0.55), "#8f5a45")
    stack(o, 9.4, 6.8, 10.2, 11.8, (1.0, 0.55), "#8f5a45")
    add(o, 245882889, "Liliowa kamienica, ul. Młyńska 11", [22.9806094, 53.8448789], [[0.3, 12.5, 0, 13.2], [1.2, 11.4, 13.1, 30.3]],
        dict(wall=lilac, roof="#3f4347", plinth=slate),
        "12.2 x 13.2 m, eaves 8.4 m, ridge 11 m along the street, a rear wing 17 m long and 6 to 7 m high.",
        "a pale lilac-grey house of two storeys and a white attic storey: six windows with low arched heads above, four below between two doors, each door on a slate-clad landing with dark rails and steps running along the front. Seen: the front and the left gable, the rear wing with its long balcony only from afar." + unseen,
        "renovated in recent years; the core may be pre-war or of the 1950s.")

    # --- 12
    o = _School(h)
    wall = "#a89d90"
    o.body(0.4, 9.9, 0, 10.2, 7.6, plinth_m=1.0)
    o.roof("hip", "parallel", (0.4, 9.9, 0, 10.2), 7.6, 9.0, 0.4, color="#55504c")
    pane(o, "front", 0, 2.0, 2.95, 5.0, 6.4)
    pane(o, "front", 0, 6.85, 8.1, 5.0, 6.4)
    for a in (2.3, 7.2):
        pane(o, "front", 0, a, a + 0.6, 6.95, 7.25, panes=1)
    for a, b in ((4.6, 5.65), (6.1, 7.15), (7.55, 8.65)):
        pane(o, "front", 0, a, b, 1.9, 3.65)
    leaf(o, "front", 0, 2.3, 0.85, 1.1, 3.4, "#5b4a40")
    for k in range(5):
        o.box("front", 0, 2.3 - 0.35 * (4 - k) - 0.5, 2.95, 0, 1.1, -0.5, 0.22 * (k + 1), "#98938a")
    o.rail("front", 0, 0.6, 2.9, 1.05, 1.1, "#55504c", 0.95, 0.4)
    many(o, "left", 0.4, [3.0, 7.0], 1.1, [1.9, 5.0], 1.4)
    many(o, "back", 10.2, [2.4, 5.2, 8.0], 1.2, [1.9, 5.0], 1.4)
    stack(o, 5.6, 5.4, 8.4, 9.8, (0.9, 0.55), "#8f5a45")
    add(o, 245882922, "Szarobrązowy dom, ul. Młyńska 12", [22.9807520, 53.8448223], [[0.4, 9.9, 0, 10.2]],
        dict(wall=wall, roof="#55504c", plinth="#6f675d"),
        "9.5 x 10.2 m, eaves 7.6 m, hipped roof to 9 m.",
        "a two-storey grey-brown plaster house with small attic slots, a door with a grille up side steps. Seen: the front, partly through trees." + unseen, cube)

    # --- the shop hall behind
    o = _School(h)
    wall = "#d9d8d4"
    o.body(5.3, 38.4, 1.3, 11.4, 4.2, plinth_m=0.4)
    o.body(0.1, 5.4, 5.1, 10.6, 4.2, plinth_m=0.4)
    for a, b in ((12.7, 15.4), (34.5, 37.2)):
        o.body(a, b, 0.05, 1.4, 4.2, plinth_m=0.1)
    o.block(5.2, 38.5, 1.2, 1.5, 4.15, 4.75, "#b9bab8")
    o.block(5.2, 38.5, 11.2, 11.5, 4.15, 4.5, "#b9bab8")
    o.block(0.0, 38.5, 1.6, 11.3, 4.15, 4.3, "#8f8f8c")
    for a, b in ((6.0, 8.4), (9.0, 12.3), (16.2, 19.2), (19.8, 22.8), (23.4, 26.4), (27.0, 30.0), (30.6, 33.8)):
        pane(o, "front", 1.3, a, b, 0.5, 2.9, "#6d7072", panes=3)
    for a, b in ((12.9, 15.2), (34.7, 37.0)):
        pane(o, "front", 0.05, a, b, 0.1, 2.6, "#6d7072", panes=2)
    leaf(o, "back", 11.4, 12.0, 1.2, 0.1, 2.3, "#8d9092")
    leaf(o, "back", 11.4, 30.0, 2.4, 0.1, 2.8, "#8d9092")
    add(o, 247010342, "Pawilon handlowy przy ul. Młyńskiej", [22.9801842, 53.8450468], [[5.3, 38.4, 1.3, 11.4], [0.1, 5.4, 5.1, 10.6]],
        dict(wall=wall, roof="#8f8f8c", plinth="#77787a"),
        "38.4 x 10.1 m, flat roof 4.3 m, two small entrance boxes.",
        "a flat light grey shop hall with a band above the glazing and two glazed entrance boxes. Only partly seen behind kiosks and cars, so the division of the glass, the rear and the sides are estimates. The coloured fascia and the sign of the chain are left out on purpose; the band is neutral grey.",
        "1990s to 2010s by its form.", base=0.0)

    # --- 15, a building left unfinished
    o = _School(h)
    raw = "#a6a196"
    o.body(0.5, 16.6, 12.0, 17.5, 3.45, plinth_m=0)
    o.block(0.2, 16.9, 6.3, 17.7, 3.4, 3.65, raw, "#8e8a81")
    o.block(0.2, 16.9, 6.3, 6.5, 3.1, 3.5, "#a98a63")                                  # the shuttering boards are still on the edge
    for t in (0.8, 4.8, 7.7, 10.8, 13.8, 16.2):
        o.block(t - 0.4, t + 0.4, 6.6, 7.1, -0.3, 3.4, raw)
    for d in (9.2, 11.9):
        for t in (0.8, 16.2):
            o.block(t - 0.25, t + 0.25, d - 0.25, d + 0.25, -0.3, 3.4, raw)
    o.box("front", 12.0, 6.3, 7.2, 0, 0.04, 0.1, 2.2, "#4a4641")
    for t in (1.0, 4.8, 7.7, 10.8, 13.8, 16.0):
        for k in (-0.15, 0.15):
            o.block(t + k - 0.015, t + k + 0.015, 7.0, 7.03, 3.6, 4.3, "#8a5a42")
    add(o, 245882892, "Niedokończona budowa, ul. Młyńska 15", [22.9818424, 53.8443875], [[0.5, 16.6, 12.0, 17.5]],
        dict(wall=raw, roof="#8e8a81", plinth=raw),
        "A concrete frame about 16 x 11 m and 3.6 m high, standing 6.3 m behind the old outline.",
        "a bare concrete frame with thick posts, a flat slab whose shuttering boards are still in place and rusty rods on top, behind a sheet-metal fence. The house of the mapped outline is gone; this frame stands behind its place. Seen: the front above the fence, the length and the rear wall come from the survey.",
        "an unfinished building of the 2000s or 2010s.", base=0.0)

    # --- 17, one log house in two halves
    o = _School(h)
    pale, dark, brown = "#e4e1d8", "#4a3c33", "#6b3527"
    o.body(0.3, 15.5, 0, 10.0, 3.65, plinth_m=0.25)
    o.body(5.2, 9.4, 9.9, 12.9, 3.6, plinth_m=0.2)
    o.roof("gable", "parallel", (0.3, 6.6, 0, 10.0), 3.65, 7.65, 0.35, color="#9b6b58", gable=pale, verge_m=[0.15, 0.0])
    o.roof("gable", "parallel", (6.6, 15.5, 0, 10.0), 3.75, 7.85, 0.35, color="#6e5a4c", gable=dark, verge_m=[0.0, 0.15])
    o.roof("gable", "perpendicular", (5.2, 9.4, 8.6, 12.9), 3.7, 4.7, 0.2, color="#6e5a4c", gable=dark, verge_m=[0.0, 0.15])
    o.field("front", 0.3, 6.15, 0.25, 3.4, pale, pattern="timber")
    o.field("front", 6.15, 15.5, 0.25, 3.4, dark, pattern="timber")
    o.field("right", 0.1, 9.9, 0.25, 3.4, dark, pattern="timber")
    o.field("left", 0.1, 9.9, 0.25, 3.4, pale, pattern="timber")
    for t in (2.05, 4.15):
        pane(o, "front", 0, t - 0.45, t + 0.45, 1.05, 2.75, casing="#dcd9d0", wide=0.1)
        o.box("front", 0, t - 0.6, t + 0.6, 0, 0.14, 0.93, 1.02, brown)
    for t in (9.2, 11.45, 13.7):
        pane(o, "front", 0, t - 0.48, t + 0.48, 1.05, 2.75, casing="#3a2e27", wide=0.16)
        o.box("front", 0, t - 0.6, t + 0.6, 0.03, 0.12, 2.65, 2.9, "#8d9296")
    leaf(o, "front", 0, 6.6, 0.95, 0.25, 2.65, "#7a3f28", "#8a4a30")
    o.box("front", 0, 5.8, 7.4, 0, 0.16, 2.8, 2.95, brown)
    o.box("front", 0, 5.8, 7.4, 0, 0.8, -0.5, 0.2, "#8a5a4c")
    for t in (7.7, 10.1, 12.9):
        skylight(o, "front", 0, t, 2.7, 3.6, 3.75, 4.1 / 5.0)
    _panels(o, 6.9, 13.7, 3.75, 4.75, 3.75, 0, 4.1 / 5.0)
    stack(o, 6.9, 4.6, 7.2, 8.6, (1.2, 0.6), "#c9b9a0")
    pane(o, "left", 0.3, 4.4, 5.4, 4.6, 5.8)
    pane(o, "right", 15.5, 4.4, 5.4, 4.6, 5.8)
    many(o, "left", 0.3, [2.4, 7.4], 0.9, [1.1], 1.6)
    many(o, "right", 15.5, [2.4, 7.4], 0.9, [1.1], 1.6)
    many(o, "back", 10.0, [2.4, 11.2, 13.8], 0.95, [1.1], 1.5)
    pane(o, "back", 12.9, 6.6, 8.0, 1.2, 2.6)
    add(o, 245882917, "Drewniany dom w dwóch barwach, ul. Młyńska 17", [22.9821691, 53.8442540], [[0.3, 15.5, 0, 10.0], [5.2, 9.4, 9.9, 12.9]],
        dict(wall=pale, roof="#6e5a4c", plinth="#8f4f3d"),
        "15.2 x 10 m, eaves 3.7 m, ridge 7.65 to 7.85 m along the street.",
        "a long low wooden house shared by two owners: the left half in white siding under an old rusty seamed roof, the right half in black-brown boards under brown tile sheet with three roof windows and a row of solar panels; one common door in the middle and a wide chimney on the joint. Seen: the front. Two firm boards are left out on purpose." + unseen,
        "a wooden town house, very likely older than 1939, but no source says so.")

    # --- 18
    o = _School(h)
    pale, brown, roofing = "#dcd8c8", "#6d3a2c", "#5e5b57"
    o.body(0.6, 13.1, 0, 8.4, 3.75, plinth_m=0.1)
    o.roof("gable", "parallel", (0.6, 13.1, 0, 8.4), 3.75, 7.9, 0.4, color=roofing, gable=pale, verge_m=0.2)
    o.field("front", 0.6, 13.1, 0.1, 3.5, pale, pattern="timber")
    o.field("left", 0.1, 8.3, 0.1, 3.5, pale, pattern="timber")
    o.field("right", 0.1, 8.3, 0.1, 3.5, pale, pattern="timber")
    for t in (2.55, 4.8, 8.75, 11.0):                                                  # closed shutters with green iron straps
        o.box("front", 0, t - 0.6, t + 0.6, -0.02, 0.06, 0.95, 2.7, "#4f3024")
        for k in (-1, 1):
            o.box("front", 0, t + k * 0.28 - 0.27, t + k * 0.28 + 0.27, 0.05, 0.1, 1.0, 2.65, brown, pattern="timber_upright")
        for y in (1.2, 2.4):
            o.box("front", 0, t - 0.55, t + 0.55, 0.09, 0.12, y - 0.03, y + 0.03, "#4f7a5e")
    o.box("front", 0, 0.6, 6.2, 0, 0.08, 0.82, 0.92, brown)
    o.box("front", 0, 7.7, 13.1, 0, 0.08, 0.82, 0.92, brown)
    leaf(o, "front", 0, 6.85, 1.2, 0.1, 2.05, "#7d2f2c", "#5a2a24")
    pane(o, "front", 0, 6.25, 7.45, 2.12, 2.5, "#5a2a24", panes=4)
    stack(o, 6.9, 4.1, 7.4, 8.9, (1.0, 0.6), "#8f5a45")
    for side, line in (("left", 0.6), ("right", 13.1)):
        pane(o, side, line, 3.7, 4.7, 4.4, 5.6)
        many(o, side, line, [2.2, 6.2], 0.9, [1.0], 1.5)
    many(o, "back", 8.4, [2.6, 5.4, 8.2, 11.0], 0.95, [1.0], 1.5)
    add(o, 245882926, "Drewniany dom z okiennicami, ul. Młyńska 18", [22.9818214, 53.8443961], [[0.6, 13.1, 0, 8.4]],
        dict(wall=pale, roof=roofing, plinth="#6b4a3a"),
        "12.5 x 8.4 m, eaves 3.75 m, ridge 7.9 m along the street.",
        "a long low house in pale horizontal siding with brown boarded shutters on green iron straps, a dark red double door with a small-paned light above it, an old corrugated roof and a brick chimney. Seen: the front and part of the right gable." + unseen,
        "a wooden town house, very likely older than 1939, but no source says so.")

    # --- 20, the corner house
    o = _School(h)
    yellow, grey, light, sheet, brick = "#e0d6a6", "#8e9197", "#c9cbd0", "#5b3c34", "#55534f"
    o.body(3.2, 13.3, 0, 8.9, 12.1, plinth_m=2.0)
    o.body(0.6, 10.6, 3.0, 18.8, 11.7, plinth_m=2.0)
    o.roof("gable", "parallel", (3.1, 13.3, 0, 8.9), 12.1, 16.0, 0.55, color=sheet, gable=yellow, verge_m=0.15)
    o.roof("gable", "perpendicular", (0.6, 10.6, 3.6, 18.8), 11.75, 15.6, 0.55, color=sheet, gable=yellow, verge_m=[0.0, 0.2])
    belt = "#f0efe9"
    for side, a, b in (("front", 3.2, 13.3), ("left", 3.0, 18.7), ("right", 0.1, 8.8), ("back", 0.6, 10.6)):
        o.field(side, a, b, 2.0, 5.8, light)
        line = dict(front=0, left=0.6, right=13.3, back=18.8)[side]
        o.box(side, line, a, b, 0, 0.12, 5.8, 6.02, "#5f4038")
    # front gable with its curved top
    def crown(side, line, mid, half, foot=11.6):
        o.box(side, line, mid - half, mid + half, -2.6, 0.06, foot, 14.2, yellow)
        o.box(side, line, mid - half - 0.15, mid + half + 0.15, -0.5, 0.2, 14.1, 14.3, belt)
        o.shape(side, line, [(mid + half * 0.92, 14.3), *[(mid + half * 0.92 * cos(pi * k / 10), 14.6 + 0.45 * sin(pi * k / 10)) for k in range(11)], (mid - half * 0.92, 14.3)], belt, out=0.1, back=-0.4)
        _arched(o, side, line, mid - 0.75, mid + 0.75, 12.15, 13.3, belt, rise=0.35, bars=2, beam=(12.7,))
    crown("front", 0, 8.3, 1.8)
    for mid in (6.4, 13.2):
        crown("left", 0.6, mid, 1.8)
    for t in (4.8, 11.65):
        many(o, "front", 0, [t], 1.05, [3.35, 6.7, 9.6], 1.5, casing=belt)
    many(o, "front", 0, [7.65, 8.95], 0.8, [9.6], 1.5, casing=belt)
    for side, line, mid in (("front", 0, 8.3), ("left", 0.6, 6.4)):
        sign = 1
        leaf(o, side, line, mid, 0.95, 6.1, 8.2, "#4a555b", belt)
        o.shape(side, line, [(mid + 0.95, 8.35), *[(mid + 0.95 * cos(pi * k / 8), 8.5 + 0.4 * sin(pi * k / 8)) for k in range(9)], (mid - 0.95, 8.35)], belt, out=0.12)
        for k in (-1, 1):
            o.box(side, line, mid + k * 0.75 - 0.13, mid + k * 0.75 + 0.13, 0, 0.1, 6.1, 8.35, belt)
        for k in range(9):                                                             # a balcony with a round front
            x = mid - 2.0 + 4.0 * (k + 0.5) / 9
            out = 1.35 * (1 - ((x - mid) / 2.2) ** 2) ** 0.5
            o.box(side, line, x - 0.225, x + 0.225, 0, out, 5.75, 6.05, "#8a6a5a")
            o.box(side, line, x - 0.225, x + 0.225, out - 0.08, out - 0.03, 6.95, 7.02, "#b9bcbf")
            for z in (-0.11, 0.11):
                o.box(side, line, x + z - 0.015, x + z + 0.015, out - 0.08, out - 0.05, 6.05, 7.0, "#b9bcbf")
        o.box(side, line, mid - 1.25, mid + 1.25, 0, 0.05, 2.1, 5.5, "#b4b6ba")
        leaf(o, side, line, mid, 1.2, 2.2, 4.8, "#8a8f95", belt)
        o.box(side, line, mid - 1.5, mid + 1.5, 0, 1.8, -0.5, 2.05, brick, "#b08a78")
        for k in range(7):
            o.box(side, line, mid + 1.5 + 0.32 * k, mid + 1.82 + 0.32 * k, 0.3, 1.8, -0.5, 2.05 * (7 - k) / 8, brick, "#b08a78")
        o.rail(side, line, mid - 1.45, mid + 1.5, 1.75, 2.05, "#c4c7ca", 1.0, 0.25)
    for d in (9.4, 11.2, 16.4):
        many(o, "left", 0.6, [d], 1.0, [3.35, 6.7, 9.6], 1.5, casing=belt)
    pane(o, "left", 0.6, 12.2, 14.2, 3.2, 4.9, casing=belt, panes=3)
    pane(o, "left", 0.6, 12.2, 14.2, 6.7, 8.2, casing=belt, panes=3)
    many(o, "left", 0.6, [12.65, 13.8], 0.75, [9.6], 1.5, casing=belt)
    many(o, "left", 0.6, [5.85, 6.95], 0.75, [9.6], 1.5, casing=belt)
    # the bay across the corner, on two columns over the ground floor
    p, q = (0.35, 2.75), (2.95, 0.15)
    long = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    _cut(o, p, q, 0, long, 5.6, 15.3, grey, 0.5, 2.0)
    _cut(o, p, q, 0.0, long, 15.3, lambda s, e: 15.55 + 0.5 * sin(pi * (s + e) / 2 / long), belt, 0.56, 0.5)
    _cut(o, p, q, 0.0, long, 14.75, 14.95, belt, 0.58, 0.5)
    _cut(o, p, q, 0, long, -0.3, 5.6, light, -0.9, 2.0)
    for x in (0.35, long - 0.35):
        t, d = p[0] + (q[0] - p[0]) * x / long - 0.15, p[1] + (q[1] - p[1]) * x / long - 0.15
        _pillar(o, t, d, 0.2, 0.0, 5.6, belt)
        _pillar(o, t, d, 0.32, 0.0, 0.35, belt)
    for low, high in ((6.4, 8.5), (9.6, 11.2), (12.4, 13.5)):
        _cut(o, p, q, long / 2 - 0.72, long / 2 + 0.72, low - 0.15, high + 0.18, belt, 0.54, 0.3)
        _cut_pane(o, (p[0] - 0.36, p[1] - 0.36), (q[0] - 0.36, q[1] - 0.36), long / 2 - 0.55, long / 2 + 0.55, low, high)
    many(o, "right", 13.3, [2.6, 6.4], 1.0, [9.6], 1.4)
    many(o, "back", 18.8, [3.2, 8.0], 1.1, [3.35, 6.7, 9.6], 1.4)
    many(o, "right", 10.6, [12.0, 15.5], 1.1, [3.35, 6.7, 9.6], 1.4)
    add(o, 245882900, "Narożna kamienica z wykuszem, ul. Młyńska 20", [22.9821383, 53.8442666], [[3.2, 13.3, 0, 8.9], [0.6, 10.6, 3.0, 18.8]],
        dict(wall=yellow, roof=sheet, plinth=brick),
        "12.7 m along Młyńska and 18.8 m along the side street, eaves about 12 m, ridges 15.6 to 16 m, curved gables to 15 m.",
        "a corner block in old forms: pale yellow above a light grey ground floor and a dark brick plinth, curved white-edged gables with segment windows, round balconies with light iron rails over the two raised entrances, and across the corner a grey bay four storeys high with a curved top that rests on two white columns. "
        "Seen: both street fronts and the corner. The yard side is an estimate. Boards on the walls are left out on purpose.",
        "1990s to 2000s by its forms.")

    # --- 21
    o = _School(h)
    pink, band, wood, sheet = "#cf9f93", "#b06c55", "#5a3526", "#6a4337"
    o.body(1.3, 12.9, 2.0, 13.0, 8.0, plinth_m=0.6)
    o.body(1.3, 4.6, 1.6, 2.3, 8.3, plinth_m=0.6)
    o.roof("hip", "perpendicular", (0.6, 13.3, 0.0, 13.2), 8.0, 10.5, 0.35, color=sheet)
    o.block(8.6, 12.9, -0.1, 2.1, 0, 4.55, pink)
    o.block(4.6, 12.9, -0.2, 2.1, 4.5, 4.75, "#4a3a34")
    o.rail("front", -0.1, 4.7, 12.8, 0.0, 4.75, "#4a3a34", 1.0, 0.16)
    for t in (4.9, 9.0, 12.7):
        o.block(t - 0.09, t + 0.09, -0.1, 0.08, 4.75, 8.0, wood)
        for k in range(4):
            for s in (-1, 1):
                if 4.6 < t + s * 0.2 * (k + 1) < 12.9:
                    x = t + s * (0.1 + 0.2 * k)
                    o.block(min(x, x + s * 0.2), max(x, x + s * 0.2), -0.08, 0.06, 7.2 + 0.18 * k, 7.4 + 0.18 * k, wood)
    o.block(0.8, 13.1, -0.15, 0.05, 7.85, 8.05, wood)
    for y in (4.45, 7.65):
        o.box("front", 1.6, 1.3, 4.6, 0, 0.03, y, y + (0.25 if y < 5 else 0.5), band)
    pane(o, "front", 1.6, 2.4, 3.6, 5.3, 6.5, "#6a4a38")
    pane(o, "front", 1.6, 2.4, 3.6, 2.6, 3.9, "#6a4a38")
    pane(o, "front", 1.6, 2.6, 3.3, 7.35, 7.6, panes=1)
    leaf(o, "front", 2.0, 5.9, 0.0001 + 1.0, 4.75, 6.9, "#e8e6e0")
    pane(o, "front", 2.0, 6.5, 8.2, 5.4, 6.9, "#6a4a38")
    pane(o, "front", 2.0, 5.4, 7.2, 2.5, 3.9, "#6a4a38", panes=3)
    leaf(o, "front", 2.0, 7.9, 0.95, 0.6, 2.8, wood)
    many(o, "left", 1.3, [5.0, 9.5], 1.2, [2.4, 5.2], 1.35)
    many(o, "right", 12.9, [4.5, 9.0], 1.2, [2.4, 5.2], 1.35, "#6a4a38")
    many(o, "back", 13.0, [3.4, 7.1, 10.8], 1.2, [2.4, 5.2], 1.35)
    stack(o, 4.8, 5.0, 9.6, 11.0, (1.3, 0.55), "#8f5a45")
    stack(o, 7.4, 7.0, 10.0, 11.4, (0.55, 0.55), "#a5553f")
    add(o, 245889964, "Różowy dom z tarasem pod dachem, ul. Młyńska 21", [22.9833499, 53.8437737], [[1.3, 12.9, 2.0, 13.0], [1.3, 4.6, 1.6, 2.3]],
        dict(wall=pink, roof=sheet, plinth="#7d5a50"),
        "11.6 x 11 m, eaves about 8 m, a low hipped roof to 10.5 m that also covers the terrace.",
        "a pink two-storey house with darker bands; its roof runs on over a large corner terrace on carved wooden posts with braces. Seen: the front above a high hedge, so doors and the lower part are estimates." + unseen, cube)

    # --- 23
    o = _School(h)
    sand = "#b9ab93"
    o.body(0.9, 9.9, 0, 7.8, 8.2, plinth_m=0.75)
    o.roof("hip", "parallel", (0.9, 9.9, 0, 7.8), 8.2, 9.5, 0.55, color="#4d4f51")
    o.block(1.4, 9.4, 7.7, 10.0, 0, 4.0, "#aea189", "#6d6f72")
    o.box("front", 0, 0.9, 9.9, 0, 0.07, 7.5, 7.62, "#a3967f")
    for low in (2.15, 5.35):
        pane(o, "front", 0, 2.95, 4.65, low, low + 1.5)
        o.box("front", 0, 2.85, 4.75, 0, 0.12, low - 0.1, low - 0.02, "#6b6357")
    for low in (1.1, 4.7):
        o.box("front", 0, 6.8, 8.6, 0, 0.07, low, low + 2.25, white)
        for k in (0, 1):
            o.box("front", 0, 6.9 + 0.85 * k, 7.65 + 0.85 * k, 0.05, 0.1, low + 0.1, low + 2.15, "#4a555b" if low > 2 else "#8d959a")
    balcony(o, "front", 0, 6.15, 8.95, 1.0, 4.6, "#4a4e52", "#8a8072")
    balcony(o, "front", 0, 6.0, 9.0, 0.7, 1.0, "#4a4e52", "#8a8072")
    o.box("front", 0, 5.8, 9.2, 0, 0.9, 7.15, 7.35, "#7d7567")
    for side, line in (("left", 0.9), ("right", 9.9)):
        many(o, side, line, [2.2, 5.6], 1.1, [2.15, 5.35], 1.4)
    many(o, "back", 7.8, [2.6, 5.4, 8.2], 1.2, [5.35], 1.4)
    stack(o, 3.2, 4.0, 8.9, 10.7, (0.9, 0.55), "#8f5a45")
    add(o, 245889949, "Piaskowy dom z dwoma balkonami, ul. Młyńska 23", [22.9835647, 53.8436864], [[0.9, 9.9, 0, 7.8]],
        dict(wall=sand, roof="#4d4f51", plinth="#6d747b"),
        "9 x 7.8 m, eaves 8.2 m, hipped roof to 9.5 m, a low part 4 m high behind.",
        "a sand-coloured two-storey cube on a grey plinth: wide windows on the left, glazed doors with iron balconies on the right on both floors and a plain concrete hood over the upper one. Seen: the front. A banner on the fence is left out on purpose." + unseen, cube)

    # --- 23B and 25A, behind the street
    o = _School(h)
    wall = "#cfc8b8"
    o.body(0.1, 10.1, 0, 6.9, 5.7, plinth_m=0.4)
    o.body(0.7, 8.3, 6.8, 11.9, 4.3, plinth_m=0.3)
    o.roof("gable", "parallel", (0.1, 10.1, 0, 6.9), 5.7, 7.65, 0.3, color="#6d5a50", gable=wall, verge_m=0.15)
    o.roof("gable", "perpendicular", (0.7, 8.3, 5.4, 11.9), 4.35, 5.65, 0.3, color="#6d5a50", gable=wall, verge_m=[0.0, 0.15])
    many(o, "front", 0, [2.0, 5.1, 8.2], 1.2, [1.2, 3.7], 1.3)
    leaf(o, "left", 0.1, 3.4, 0.95, 0.3, 2.4, "#6b4a33")
    many(o, "right", 10.1, [2.2, 4.8], 1.1, [1.2, 3.7], 1.3)
    many(o, "back", 11.9, [2.6, 6.2], 1.1, [1.2], 1.3)
    add(o, 1106006140, "Dom w głębi, ul. Młyńska 23B", [22.9835833, 53.8436789], [[0.1, 10.1, 0, 6.9], [0.7, 8.3, 6.8, 11.9]],
        dict(wall=wall, roof="#6d5a50", plinth="#8d8a84"),
        "10 x 6.9 m, eaves 5.7 m, ridge 7.65 m, a lower wing behind; all from the survey.",
        "a house deep in the plot that no street view shows. Its shape and roofs come from the survey and the orthophoto; colours, doors and windows are estimates.",
        "not known.")
    o = _School(h)
    wall = "#d8d2c4"
    o.body(5.3, 10.5, 0.1, 13.8, 4.6, plinth_m=0.4)
    o.body(0.1, 5.4, 2.1, 10.1, 4.6, plinth_m=0.4)
    o.roof("gable", "perpendicular", (4.6, 10.6, 0.1, 13.8), 5.2, 6.65, 0.3, color="#7a4a3c", gable=wall, verge_m=0.15)
    o.roof("hip", "parallel", (0.1, 10.5, 2.1, 10.1), 4.65, 7.6, 0.3, color="#7a4a3c")
    many(o, "front", 0.1, [7.9], 1.8, [1.0], 1.5, panes=3)
    many(o, "front", 2.1, [1.6, 3.8], 1.1, [1.0], 1.4)
    many(o, "left", 0.1, [4.0, 8.0], 1.1, [1.0], 1.4)
    many(o, "right", 10.5, [3.0, 7.0, 11.0], 1.1, [1.0], 1.4)
    leaf(o, "back", 13.8, 7.9, 1.0, 0.3, 2.4, "#6b4a33")
    add(o, 440237253, "Dom w głębi, ul. Młyńska 25A", [22.9839168, 53.8435475], [[5.3, 10.5, 0.1, 13.8], [0.1, 5.4, 2.1, 10.1]],
        dict(wall=wall, roof="#7a4a3c", plinth="#8d8a84"),
        "10.4 x 13.7 m, eaves about 4.6 m, ridge 7.6 m; all from the survey.",
        "a house deep in the plot that no street view shows. Its shape and roofs come from the survey and the orthophoto; colours, doors and windows are estimates.",
        "not known.")

    # --- 25 and 27, a pair of three-storey town blocks
    def half(way, name, anchor, wall, left, extras, seen):
        o = _School(h)
        o.body(0, 8.6 if left else 9.1, 0, 10.9, 10.55, plinth_m=0.7)
        wide = 8.6 if left else 9.1
        o.roof("gable", "parallel", (0, wide, 0, 10.9), 10.55, 11.9, 0.35, color="#4f5154", gable=wall, verge_m=[0.15, 0.0] if left else [0.0, 0.15])
        o.box("front", 0, 0, wide, 0, 0.14, 10.15, 10.4, "#c9c3b5")
        extras(o)
        many(o, "back", 10.9, [2.0, 4.6, 7.2], 1.2, [1.5, 4.4, 7.3], 1.45)
        add(o, way, name, anchor, [[0, wide, 0, 10.9]], dict(wall=wall, roof="#4f5154", plinth="#77746c"),
            "Half of a block about 17.7 x 10.9 m, eaves 10.55 m, a low roof to 11.9 m.", seen + unseen, "1950s or 1960s by its shape.")

    def old_half(o):
        many(o, "front", 0, [2.5, 5.9], 1.25, [4.4, 7.3], 1.5, casing="#b9b2a2", wide=0.16)
        pane(o, "front", 0, 5.3, 6.55, 1.45, 2.95, casing="#b9b2a2", wide=0.16)
        for a, b, low, high, tint in ((0.3, 3.4, 3.2, 3.55, "#c3b294"), (4.3, 6.2, 3.3, 3.5, "#c3b294"), (2.0, 4.0, 5.0, 5.4, "#9d8f7a")):
            o.field("front", a, b, low, high, tint)
        for k, y in ((0, 1.4), (1, 4.3), (2, 7.2)):
            many(o, "left", 0, [2.6, 8.4], 1.1, [y], 1.45)
        balcony(o, "left", 0, 4.6, 6.6, 0.9, 4.15, "#4a4e52")
        leaf(o, "left", 0, 5.6, 0.85, 4.15, 6.3, "#e8e6e0")
        o.box("left", 0, 4.5, 6.7, 0, 0.9, 6.5, 6.6, "#4a4e52")
        o.block(0.4, 3.0, -3.6, -1.4, 0, 2.2, "#8a5f38")                               # the plank shed by the gate
        o.j.blocks[-1]["pattern"] = "timber"
        slope(o, 0.2, 3.2, -3.9, -1.2, 2.25, 2.65, "#8a5f38", "#8f3c36")
        stack(o, 2.8, 4.6, 11.2, 12.7, (0.7, 0.5), "#8f5a45")
        stack(o, 6.0, 5.2, 11.4, 13.6, (0.9, 0.55), "#8f5a45")

    half(245889960, "Szary blok z szopą, ul. Młyńska 25", [22.9839148, 53.8435482], "#a89c88", True, old_half,
         "the left half of a three-storey town block in worn grey-brown plaster with light patches round its new windows, a plank shed with a sheet roof by the gate. Seen: the front and the left side at an angle.")

    def new_half(o):
        for low, high in ((0.7, 3.4), (6.5, 9.2)):
            o.field("front", 0, 9.1, low, high, "#8fae8b")
            o.field("right", 0, 10.8, low, high, "#8fae8b")
        for t in (4.1, 6.8):
            many(o, "front", 0, [t], 1.25, [1.45, 4.4, 7.3], 1.5)
        leaf(o, "front", 0, 1.15, 0.95, 0.75, 3.1, "#4b4f57", "#5f6469")
        stairs(o, "front", 0, -0.2, 2.3, 1.7, 0.75, 4, "#b5b2ab")
        for y, solid in ((3.95, "#6d7176"), (6.9, None)):
            balcony(o, "front", 0, -0.1, 2.2, 1.0, y, "#3c4044", "#9a978f", solid=solid)
            leaf(o, "front", 0, 1.15, 0.95, y, y + 2.2, "#4a555b")
        many(o, "right", 9.1, [3.0, 7.8], 1.1, [1.45, 4.4, 7.3], 1.45)
        stack(o, 3.2, 7.2, 11.2, 12.6, (0.7, 0.5), "#8f5a45")

    half(245889935, "Zielono-szary blok, ul. Młyńska 27", [22.9840298, 53.8435043], "#a9a9ad", False, new_half,
         "the renovated right half of the same block in broad green and light grey bands, two small balconies with curved dark rails over the door up stone steps. Seen: the front.")

    # --- 26, 28, 30: three blocks of one design
    def three(way, number, anchor, wall, tints, plinth, rail, extra, seen):
        o = _School(h)
        o.body(0, 35, 0, 11.6, 10.5, plinth_m=1.15)
        o.block(-0.25, 35.25, -0.35, 11.95, 10.5, 10.72, "#7c7872", "#8d8d89")
        for a, b, low, high, tint in tints:
            o.field("front", a, b, low, high, tint)
        for a, b in ((3.6, 13.2), (19.9, 29.0)):                                       # the drying lofts with a slanting front
            o.block(a, b, 2.2, 10.6, 10.6, 12.6, wall)
            slope(o, a - 0.2, b + 0.2, 1.9, 10.9, 13.05, 12.55, wall, "#8d8d89", floor=12.3)
            _arched(o, "front", 2.2, a + 4.0, a + 4.8, 11.4, 12.2, white, rise=0.4, bars=0)
            o.block(a + 5.6, a + 6.4, 5.0, 5.7, 12.6, 13.6, "#8f8b84")
        rows = (2.65, 5.6, 8.5)
        for t in (6.0, 21.9, 26.7):
            many(o, "front", 0, [t], 1.2, rows, 1.4)
        for t in (11.4, 14.3, 17.2):
            many(o, "front", 0, [t], 2.15, rows, 1.4, panes=3)
        for t in (8.3, 24.4):
            for k in range(5):
                pane(o, "front", 0, t - 0.95, t + 0.95, 3.7 + 1.42 * k, 4.25 + 1.42 * k, panes=2)
            o.box("front", 0, t - 1.6, t + 1.7, 0, 1.3, 3.15, 3.3, "#5f5a55")
            leaf(o, "front", 0, t + 0.5, 1.0, 1.0, 3.0, "#3f5a5c" if number == 30 else "#4a3f3a")
            _arched(o, "front", 0, t - 1.1, t - 0.5, 2.1, 2.7, "#8d8d89", "#4a555b", rise=0.3, bars=0)
            stairs(o, "front", 0, t - 1.2, t + 1.5, 2.4, 1.0, 5, "#8b8781")
            o.box("front", 0, t + 1.35, t + 1.5, 0, 1.2, 1.0, 3.15, tints[0][4] if tints else wall)
        for t in (20.0, 29.3):
            for y in (1.35, 4.3, 7.25):
                leaf(o, "front", 0, t - 0.35, 0.9, y, y + 2.15, "#4a555b")
                pane(o, "front", 0, t + 0.15, t + 1.0, y + 0.85, y + 2.15, panes=1)
                for k in range(8):                                                     # the balcony widens towards one side, as on all three blocks
                    x = t - 1.35 + 2.7 * k / 8
                    deep = 0.45 + 0.75 * (k + 0.5) / 8
                    o.box("front", 0, x, x + 0.34, 0, deep, y - 0.2, y, "#8b867d")
                    o.box("front", 0, x, x + 0.34, deep - 0.06, deep - 0.02, y + 0.95, y + 1.0, rail)
                    o.box("front", 0, x, x + 0.34, deep - 0.05, deep - 0.03, y + 0.1, y + 0.14, rail)
                    o.box("front", 0, x, x + 0.03, deep - 0.05, deep - 0.02, y, y + 1.0, rail)
                    o.box("front", 0, x + 0.17, x + 0.2, deep - 0.05, deep - 0.02, y, y + 1.0, rail)
                o.box("front", 0, t + 1.3, t + 1.36, 0, 1.15, y, y + 1.9, tints[-1][4] if tints else wall)
        extra(o, rows)
        for t in (2.5, 6.2, 9.9, 13.6, 21.4, 25.1, 28.8, 32.5):
            many(o, "back", 11.6, [t], 1.8, rows, 1.4, panes=3)
        for t in (8.0, 17.5, 27.0):
            for y in (1.35, 4.3, 7.25):
                leaf(o, "back", 11.6, t, 0.9, y, y + 2.15, "#4a555b")
                balcony(o, "back", 11.6, t - 1.3, t + 1.3, 1.1, y, rail, "#8b867d", step=0.3)
        add(o, way, f"Blok przy ul. Młyńskiej {number}", anchor, [[0, 35, 0, 11.6]],
            dict(wall=wall, roof="#8d8d89", plinth=plinth),
            "35 x 11.6 m, three storeys on a high cellar, eaves 10.5 m, two drying lofts on the roof to 13 m.",
            seen + " Seen: the street front and the left end; the garden side with its balconies is an estimate.",
            "1960s by its design; the three blocks 26, 28 and 30 share it.", base=0.0)

    def blue(o, rows):
        o.text("front", 0, 2.6, 8.1, 0.68, "MŁYŃSKA", "#6d5a4c", out=0.05)
        o.text("front", 0, 3.6, 7.0, 0.85, "26", "#6d5a4c", out=0.05)
        for t in (8.3, 24.4):
            for k in range(5):
                o.field("front", t - 1.05, t + 1.05, 4.3 + 1.42 * k, 5.07 + 1.42 * k, "#d3a76c")
        for t in (12.85, 15.75):
            o.field("front", t - 0.35, t + 0.35, 8.5, 9.9, "#d3a76c")

    three(245884377, 26, [22.9833329, 53.8437806], "#dcd7cf", [], "#4d342d", "#b5b9bc", blue,
          "a three-storey block renovated in off-white with ochre panels between the narrow stair windows, a dark brown plinth, steel balconies set at an angle and the house name painted on the blank end bay.")

    def olive_text(o, rows):
        o.text("front", 0, 2.6, 4.9, 0.72, "MŁYŃSKA", "#5d5a4b", out=0.05)
        o.text("front", 0, 2.9, 3.1, 1.4, "28", "#5d5a4b", out=0.05)

    three(245884374, 28, [22.9842764, 53.8434120], "#b7b698", [(9.8, 27.6, 1.2, 10.2, "#bd9a52")], "#b9bcc2", "#7d8a7c", olive_text,
          "the same block in its older paint: grey-green ends and a long ochre middle on a pale plinth, iron balconies set at an angle and the house name in large worn letters on the end bay.")

    def mixed(o, rows):
        many(o, "front", 0, [31.9], 1.9, rows, 1.4, panes=3)
        o.field("front", 0.1, 4.7, 6.1, 7.6, "#b3c1c2")
        o.text("front", 0, 2.45, 6.6, 0.48, "MŁYŃSKA 30", "#4d4a47", out=0.05)

    three(245889955, 30, [22.9848942, 53.8431805], "#cbb697", [(4.7, 12.6, 1.2, 10.2, "#b3c1c2"), (21.0, 28.2, 1.2, 10.2, "#9dbba4")], "#4d342d", "#8d8a70", mixed,
          "the same block painted in fields: beige with a blue-grey stair bay and a green one, a dark brown plinth, iron balconies set at an angle and the house name on a blue-grey band.")

    # --- 29, the office building with brick strips
    o = _School(h)
    wall, brick, sheet, dark = "#eceae4", "#a34f3c", "#8a5446", "#4e2f27"
    o.body(0, 31.2, 3, 15.2, 9.4, plinth_m=0.5)
    o.body(11.2, 20.0, 0, 3.2, 9.4, plinth_m=0.5)
    o.body(0, 31.2, 15.1, 21.4, 6.2, plinth_m=0.5)
    o.roof("hip", "parallel", (0, 31.2, 3, 15.2), 9.4, 13.4, 0.5, color=sheet)
    slope(o, -0.3, 31.5, 21.8, 15.0, 6.1, 8.4, wall, sheet, floor=5.9)
    o.roof("gable", "perpendicular", (12.7, 18.5, 0, 9.0), 9.6, 11.6, 0.45, color=sheet, gable="#6a4a42", verge_m=[0.45, 0.0])
    o.box("front", 0, 10.9, 20.3, 0, 0.45, 9.35, 9.65, dark)
    for a, b in ((0, 11.2), (20.0, 31.2)):
        o.box("front", 3, a, b, 0, 0.5, 9.25, 9.5, dark)
    for t in (2.9, 6.4, 24.8, 28.3):                                                   # windows with a peaked head, each under its own small gable
        pane(o, "front", 3, t - 0.8, t + 0.8, 8.0, 8.85, dark)
        o.shape("front", 3, [(t - 0.8, 8.85), (t, 9.3), (t + 0.8, 8.85)], "#4a555b", out=0.08)
        _gablet(o, t - 1.2, t + 1.2, 2.85, 5.0, 9.2, 9.35, 10.1, "#7a4a3c", sheet, 0.3)
        pane(o, "front", 3, t - 0.85, t + 0.85, 4.9, 6.2, dark, transom=0.4)
    for t in (2.9, 28.3):
        o.field("front", t - 0.85, t + 0.85, 6.3, 7.95, brick, pattern="brick")
        o.field("front", t - 0.85, t + 0.85, 3.2, 4.85, brick, pattern="brick")
        pane(o, "front", 3, t - 0.85, t + 0.85, 1.9, 3.1, dark, transom=0.4)
    for t in (6.4, 24.8):
        o.field("front", t - 0.85, t + 0.85, 6.3, 7.95, brick, pattern="brick")
        o.field("front", t - 0.5, t + 0.5, 4.6, 4.9, brick, pattern="brick")
    o.box("front", 0, 14.4, 16.8, 0, 0.06, 0.5, 8.1, brick, pattern="brick")
    o.box("front", 0, 13.8, 17.4, 0, 0.06, 7.7, 8.2, brick, pattern="brick")
    pane(o, "front", 0.0, 14.5, 16.7, 4.4, 6.6, dark, panes=3, transom=0.9, out=0.12)
    pane(o, "front", 0.0, 14.5, 16.7, 0.4, 2.5, dark, panes=3, transom=0.7, out=0.12)
    for a, b in ((13.3, 15.5), (15.7, 17.9)):
        pane(o, "front", 0, a, b, 8.35, 8.95, dark)
        o.shape("front", 0, [(a, 8.95), ((a + b) / 2, 9.5), (b, 8.95)], "#4a555b", out=0.08)
    for side, a, b, t in ((-1, 7.9, 11.2, 5.9), (1, 20.0, 23.3, 25.3)):
        o.block(a, b, 0.9, 3.0, 0, 3.6, brick)
        o.j.blocks[-1]["pattern"] = "brick"
        o.rail("front", 0.9, a + 0.1, b - 0.1, 0.0, 3.6, "#2f3133", 1.05, 0.22)
        o.block(a if side < 0 else b - 0.35, a + 0.35 if side < 0 else b, 0.9, 1.25, 3.6, 6.1, brick)
        _gablet(o, a, b, 0.85, 3.0, 5.95, 6.1, 7.0, wall, sheet, 0.3)
        leaf(o, "front", 3, (a + b) / 2, 1.2, 3.6, 5.8, "#4a555b", dark)
        pane(o, "front", 0.9, (a + b) / 2 - 0.7, (a + b) / 2 + 0.7, 1.2, 2.5, dark)
        leaf(o, "front", 3, t, 1.5, 0.6, 2.9, "#4a555b", dark)
        _gablet(o, t - 1.9, t + 1.9, 1.0, 3.0, 2.95, 3.05, 3.9, "#7a4a3c", sheet, 0.25)
        for k in (-1, 1):
            o.block(t + k * 1.7 - 0.15, t + k * 1.7 + 0.15, 1.1, 1.4, 0, 3.0, brick)
        stairs(o, "front", 3, t - 1.8, t + 1.8, 2.6, 0.6, 4, "#a5988c")
    for t in (9.3, 12.0, 19.6, 22.3):                                                  # eyebrow roof lights
        o.roof("gable", "perpendicular", (t - 0.9, t + 0.9, 4.6, 7.4), 10.6, 11.2, 0.1, color=sheet, gable="#3f464b", verge_m=[0.1, 0.0])
    for t, d in ((3.6, 10.8), (6.8, 9.6)):
        stack(o, t, d, 11.5, 14.0, (1.2, 0.6), brick)
    for side, line in (("left", 0), ("right", 31.2)):
        many(o, side, line, [6.0, 9.2, 12.4], 1.4, [1.9, 4.9, 8.0], 1.2, dark)
        many(o, side, line, [17.0, 19.6], 1.4, [1.9, 4.4], 1.2, dark)
    for k in range(8):
        many(o, "back", 21.4, [2.4 + 3.75 * k], 1.5, [1.5, 4.2], 1.3, dark)
    add(o, 217424554, "Biały gmach urzędu z ceglanymi pasami, ul. Młyńska 29", [22.9850578, 53.8431193], [[0, 31.2, 3, 15.2], [11.2, 20.0, 0, 3.2], [0, 31.2, 15.1, 21.4]],
        dict(wall=wall, roof=sheet, plinth=brick),
        "31.2 x 12.2 m with a middle part 8.8 m wide that stands 3 m forward, eaves 9.4 m, ridge 13.4 m, a lower rear part 6 m deep.",
        "a symmetrical white office building with red brick strips between dark windows, a projecting middle under a gable, two brick porches with balconies under small roofs, peaked window heads and a brown tiled hipped roof with eyebrow lights. Seen: the whole front. The red office boards are left out." + unseen,
        "late 1980s to 1990s by its forms.")

    # --- 31
    o = _School(h)
    pale, red, old, steel = "#e3dcc0", "#8d2f30", "#85817a", "#8fa4b3"
    o.body(0, 11.2, 0, 8.2, 2.95, plinth_m=0.25)
    o.body(0.1, 3.8, 8.1, 12.8, 4.3, plinth_m=0.2)
    o.body(3.7, 11.1, 8.1, 11.6, 3.5, plinth_m=0.2)
    o.roof("half_hip", "parallel", (0, 11.2, 0, 8.6), 2.95, 7.4, 0.35, color=old, gable=pale, hip_from=0.62, verge_m=0.25)
    slope(o, 5.75, 9.7, -0.35, 4.3, 2.72, 7.46, pale, steel, thick=0.1)                # the right half has new sheet
    slope(o, 5.75, 9.7, 8.95, 4.3, 2.72, 7.46, pale, steel, thick=0.1)
    o.roof("gable", "perpendicular", (0.1, 3.8, 7.0, 12.8), 4.35, 6.3, 0.2, color=old, gable=pale, verge_m=[0.0, 0.15])
    o.block(3.7, 11.2, 8.4, 11.7, 3.5, 3.65, "#6d6f72")
    for side, a, b in (("front", 0, 11.2), ("left", 0.1, 8.1), ("right", 0.1, 8.1)):
        o.field(side, a, b, 0.25, 2.7, pale, pattern="timber")
    for t, tint in ((1.8, "#4f2a25"), (3.75, "#4f2a25"), (7.75, red), (9.7, red)):
        pane(o, "front", 0, t - 0.47, t + 0.47, 1.0, 2.4, casing=tint, wide=0.1)
    leaf(o, "front", 0, 5.7, 0.95, 0.3, 2.45, red, "#e8e6df", steps=2)
    _arched(o, "front", -0.06, 5.4, 6.0, 1.75, 2.1, red, "#3c4448", bars=0)
    stack(o, 6.0, 4.3, 6.9, 8.3, (1.0, 0.6), "#a5553f")
    for side, line in (("left", 0), ("right", 11.2)):
        many(o, side, line, [2.2, 6.0], 0.9, [1.0], 1.4)
    pane(o, "back", 12.8, 1.4, 2.5, 1.2, 2.5)
    many(o, "back", 11.6, [5.6, 8.8], 1.1, [1.1], 1.3)
    add(o, 245889958, "Drewniany dom z dachem w dwóch kolorach, ul. Młyńska 31", [22.9844934, 53.8433307], [[0, 11.2, 0, 8.2], [0.1, 3.8, 8.1, 12.8], [3.7, 11.1, 8.1, 11.6]],
        dict(wall=pale, roof=old, plinth="#8f4f3d"),
        "11.2 x 8.2 m, eaves 2.95 m, half-hipped roof to 7.4 m along the street, rear parts 3.5 to 6.3 m high.",
        "a low house in cream siding shared by two owners: the left half under old grey corrugated sheets, the right half under new blue-grey steel, the red door in the middle below a brick chimney. Seen: the front." + unseen,
        "a wooden town house, very likely older than 1939, but no source says so.")

    # --- 32
    o = _School(h)
    wood, low, carved, tile = "#7c3b2a", "#8d4327", "#2f2724", "#4f3a36"
    o.body(0.1, 15.4, 0, 8.4, 4.15, plinth_m=1.05)
    o.body(5.0, 9.2, 8.3, 10.0, 4.6, plinth_m=0.6)
    o.roof("gable", "parallel", (0.1, 15.4, 0, 8.4), 4.15, 7.2, 0.35, color=tile, gable=wood, verge_m=0.25)
    slope(o, 4.9, 9.3, 10.2, 4.4, 5.0, 7.15, wood, tile, floor=4.4)
    for side, a, b in (("front", 0.1, 15.4), ("left", 0.1, 8.3), ("right", 0.1, 8.3)):
        o.field(side, a, b, 2.15, 3.95, wood, pattern="timber")
        o.field(side, a, b, 1.05, 2.15, low, pattern="timber_upright")
    for t in (2.0, 4.1, 9.85, 13.1):                                                   # carved window boards
        pane(o, "front", 0, t - 0.46, t + 0.46, 2.3, 3.75, casing=carved, wide=0.17)
        o.box("front", 0, t - 0.78, t + 0.78, 0.02, 0.09, 3.85, 4.0, carved)
        for k in range(6):
            for s in (-1, 1):
                o.box("front", 0, t + s * 0.66 - 0.05, t + s * 0.66 + 0.05, 0, 0.06, 2.2 + 0.28 * k, 2.36 + 0.28 * k, carved)
    for t in (4.8, 7.7, 11.6):
        skylight(o, "front", 0, t, 2.5, 3.5, 4.15, 3.05 / 4.2)
    o.box("front", 0, 0.6, 14.9, -0.75, -0.7, 4.75, 5.0, carved)                       # the snow rail
    for t in (7.3, 10.5):
        stack(o, t, 4.8, 6.7, 8.1, (0.9, 0.55), "#3b4045")
    for side, line in (("left", 0.1), ("right", 15.4)):
        many(o, side, line, [2.4, 5.8], 0.9, [2.3], 1.4, casing=carved)
        pane(o, side, line, 3.7, 4.7, 5.0, 6.1, casing=carved)
    many(o, "back", 10.0, [6.0, 8.2], 1.1, [1.7, ], 1.4)
    leaf(o, "back", 8.4, 3.2, 0.95, 0.8, 2.9, carved)
    add(o, 245889961, "Drewniany dom z rzeźbionymi oknami, ul. Młyńska 32", [22.9853180, 53.8430218], [[0.1, 15.4, 0, 8.4], [5.0, 9.2, 8.3, 10.0]],
        dict(wall=wood, roof=tile, plinth="#8f8377"),
        "15.3 x 8.4 m, eaves 4.15 m, ridge 7.2 m along the street, a raised rear part in the middle.",
        "a long red-brown wooden house on a high plinth of field stone, level boards above and upright boards below, black carved window boards, brown tile roof with three roof windows and a snow rail. Seen: the front. The rear is known from the survey and the orthophoto." + unseen,
        "a log house that may be older than 1939, with new boarding, windows and roof; no source gives a date.")

    # --- 34
    o = _School(h)
    wall, stone = "#c3b8a5", "#a5705c"
    o.body(0, 11.1, 1.0, 12.4, 10.5, plinth_m=0)
    o.body(4.0, 7.1, 0.5, 1.2, 10.8, plinth_m=0)
    slope(o, -0.1, 11.2, 0.8, 6.0, 10.65, 11.3, wall, "#6d6f72", floor=10.3)
    slope(o, -0.1, 11.2, 12.6, 6.0, 10.6, 11.3, wall, "#6d6f72", floor=10.3)
    for line, a, b in ((1.0, 0, 4.0), (1.0, 7.1, 11.1), (0.5, 4.0, 7.1)):
        o.box("front", line, a, b, 0, 0.05, 0, 2.35, stone)
        o.box("front", line, a, b, 0, 0.2, 10.35, 10.55, "#5f5a55")
    for t in (1.7, 3.5, 8.0, 9.9):
        many(o, "front", 1.0, [t], 1.1, [2.5, 5.35, 8.05], 1.35)
        for k in range(6):
            x = t - 0.5 + 0.2 * k
            o.box("front", 1.0, x - 0.015, x + 0.015, 0.1, 0.14, 2.5, 3.85, "#3a3d40")
    for y in (4.1, 6.75, 8.95):
        pane(o, "front", 0.5, 4.95, 6.15, y, y + 0.5)
    leaf(o, "front", 0.5, 5.45, 2.0, 0.15, 2.5, "#4a555b", "#6a5a50")
    o.box("front", 0.5, 3.5, 7.4, 0, 1.2, 2.75, 2.95, "#5f5a55")
    for t in (4.1, 6.8):
        o.box("front", 0.5, t - 0.2, t + 0.2, 0, 1.0, 0, 2.75, stone)
    o.box("right", 11.1, 1.4, 6.0, 0, 0.1, 7.2, 10.2, "#6f7d4b", "#6f7d4b")            # the creeper on the side wall
    o.box("front", 1.0, 8.6, 11.1, 0, 0.08, 9.75, 10.3, "#6f7d4b", "#6f7d4b")
    many(o, "left", 0, [4.0, 8.5], 1.1, [2.5, 5.35, 8.05], 1.35)
    many(o, "back", 12.4, [2.0, 5.5, 9.0], 1.2, [2.5, 5.35, 8.05], 1.35)
    add(o, 245889968, "Trzypiętrowy biurowiec, ul. Młyńska 34", [22.9854906, 53.8429572], [[0, 11.1, 1.0, 12.4], [4.0, 7.1, 0.5, 1.2]],
        dict(wall=wall, roof="#6d6f72", plinth=stone),
        "11.1 x 11.4 m, three storeys, eaves 10.5 m, a nearly flat roof to 11.3 m.",
        "a beige three-storey office block with a ground floor faced in reddish stone, a slightly projecting stair bay with slit windows, barred windows below, a canopy over the glazed door and creeper under the eave. Seen: the front. The boards and the emblem are left out." + unseen,
        "1960s to 1980s by its shape.")

    # --- 36
    o = _School(h)
    worn, belt, block, steel, rust, blue = "#8b8478", "#dedbd1", "#e2ded2", "#3c3f42", "#8a5532", "#2f55a5"
    o.body(0.1, 12.3, 0, 9.4, 9.3, plinth_m=0)
    o.roof("gable", "parallel", (0.1, 12.3, 0, 9.4), 9.35, 12.2, 0.75, color=steel, gable="#c9b9a0", verge_m=0.5)
    o.field("front", 0.1, 12.3, 8.45, 9.1, block, pattern="brick")
    o.box("front", 0, 0.0, 12.4, 0, 0.22, 8.2, 8.45, belt)
    o.box("front", 0, 0.1, 12.3, 0, 0.12, 8.02, 8.2, belt)
    for a, b in ((0.1, 0.75), (2.95, 3.55), (11.6, 12.3)):                             # old pilasters
        o.box("front", 0, a, b, 0, 0.1, 5.2, 8.02, worn)
    o.box("front", 0, 0.1, 12.3, 0, 0.1, 5.05, 5.2, "#7b756a")
    o.box("front", 0, 0.0, 12.4, 0, 0.14, 0, 1.75, rust)
    o.field("front", 3.2, 12.3, 1.75, 2.15, "#a8664c", pattern="brick")
    for t in (1.75, 4.6, 8.3, 10.2):
        o.box("front", 0, t - 0.62, t + 0.62, 0, 0.05, 5.95, 7.7, "#a3694f")
        o.box("front", 0, t - 0.55, t + 0.55, 0.03, 0.1, 6.0, 7.65, "#c6c7c8")
        o.box("front", 0, t - 0.75, t + 0.75, 0, 0.2, 5.82, 5.93, belt)
    o.box("front", 0, 5.8, 7.0, 0, 0.06, 5.2, 7.7, "#a3694f")
    o.box("front", 0, 5.87, 6.93, 0.03, 0.1, 5.25, 7.65, "#c6c7c8")
    for t, closed in ((4.6, 0.8), (6.5, 0.8), (8.4, 1.9), (10.3, 1.9)):
        pane(o, "front", 0, t - 0.55, t + 0.55, 2.55, 4.45, "#7a5a45", transom=0.5)
        o.box("front", 0, t - 0.55, t + 0.55, 0.08, 0.14, 4.45 - closed, 4.45, "#c6c7c8")
        o.box("front", 0, t - 0.75, t + 0.75, 0, 0.2, 2.42, 2.53, belt)
        pane(o, "front", -0.14, t - 0.55, t + 0.55, 0.45, 1.1, blue)
    o.box("front", 0, 0.95, 2.95, 0, 0.1, 1.0, 4.35, "#dccb97")
    o.box("front", 0, 1.2, 2.6, 0.05, 0.14, 1.0, 4.1, blue)
    for a, b, p, q in ((1.3, 2.0, 1.15, 3.4), (2.1, 2.5, 1.15, 3.4), (1.3, 2.5, 3.5, 4.0)):
        o.box("front", 0, a, b, 0.12, 0.17, p, q, "#4a555b")
    o.shape("front", 0, [(0.6, 4.6), (1.9, 5.05), (3.2, 4.6), (3.0, 4.5), (1.9, 4.85), (0.8, 4.5)], "#7b756a", out=0.14)
    for k in range(5):
        o.box("front", 0, 0.7, 2.7, 0.1, 0.5 + 0.28 * (4 - k), -0.5, 0.2 * (k + 1), "#3c3b3c")
    o.block(5.1, 7.8, 0.1, 4.2, 9.0, 11.0, "#a39c8f")
    slope(o, 4.8, 8.1, -0.6, 4.5, 11.1, 12.0, "#a39c8f", steel)
    pane(o, "front", 0.1, 5.75, 7.15, 9.2, 10.55, "#2f4a78")
    many(o, "left", 0.1, [2.6, 6.6], 1.1, [2.5, 6.0], 1.6)
    many(o, "right", 12.3, [2.6, 6.6], 1.1, [2.5, 6.0], 1.6)
    many(o, "back", 9.4, [2.2, 6.2, 10.2], 1.1, [2.5, 6.0], 1.6)
    stack(o, 3.2, 5.6, 11.6, 13.0, (0.9, 0.55), "#8f5a45")
    add(o, 245889965, "Stara kamienica w remoncie, ul. Młyńska 36", [22.9856880, 53.8428832], [[0.1, 12.3, 0, 9.4]],
        dict(wall=worn, roof=steel, plinth=rust),
        "12.2 x 9.4 m, eaves 9.35 m, ridge 12.2 m along the street, a wide dormer in the middle.",
        "an old two-storey town house caught in the middle of rebuilding: bare grey plaster with pilasters, a broken pediment over the blue glazed door, bright cornices, rolled shutters in raw brick openings, a base of rusted steel sheet with small blue windows, and above the cornice a new white block course, wide rafters and a tall dormer. Seen: the front in September 2024; the rebuilding may have moved on." + unseen,
        "the plaster front with pilasters and pediment points to about 1890 to 1939; the top storey is new.")

    # --- 39
    o = _School(h)
    pale, brown, old = "#d8c99a", "#3f2b24", "#7f7c76"
    o.body(0, 11.9, 0, 8.2, 3.75, plinth_m=0.25)
    o.body(3.6, 8.4, 8.1, 12.6, 3.7, plinth_m=0.2)
    o.roof("half_hip", "parallel", (0, 11.9, 0, 8.2), 3.75, 8.05, 0.4, color=old, gable=pale, hip_from=0.6, verge_m=0.3)
    o.roof("gable", "perpendicular", (3.6, 8.4, 6.5, 12.6), 3.7, 5.9, 0.3, color=old, gable=pale, verge_m=[0.0, 0.2])
    for side, a, b in (("front", 0, 11.9), ("left", 0.1, 8.1), ("right", 0.1, 8.1)):
        o.field(side, a, b, 1.35, 3.55, pale, pattern="timber")
        o.field(side, a, b, 0.25, 1.25, pale, pattern="timber_upright")
        o.box(side, dict(front=0, left=0, right=11.9)[side], a, b, 0, 0.07, 1.25, 1.35, brown)
    for t in (2.65, 9.35):
        pane(o, "front", 0, t - 0.8, t + 0.8, 1.45, 3.1, casing=brown, wide=0.1, panes=3, transom=0.5)
    o.box("front", 0, 5.4, 6.7, 0, 0.07, 0.3, 3.15, brown)
    for k in (0, 1):
        for low, high in ((0.5, 0.95), (1.1, 2.0), (2.15, 2.5)):
            o.box("front", 0, 5.6 + 0.5 * k, 5.95 + 0.5 * k, 0.06, 0.1, low, high, pale)
    pane(o, "front", -0.05, 5.5, 6.6, 2.65, 3.05, brown, panes=4)
    o.box("front", 0, 5.2, 6.9, 0, 0.5, -0.5, 0.25, "#8a8279")
    stack(o, 5.8, 4.1, 7.6, 9.0, (0.8, 0.6), "#b7b5a9")
    for side, line in (("left", 0), ("right", 11.9)):
        many(o, side, line, [2.4, 5.8], 0.95, [1.45], 1.55, casing=brown, transom=0.5)
        pane(o, side, line, 3.6, 4.6, 4.4, 5.5, casing=brown)
    many(o, "back", 12.6, [5.0, 7.0], 0.9, [1.2], 1.4, casing=brown)
    add(o, 245889939, "Stary drewniany dom, ul. Młyńska 39", [22.9855539, 53.8429334], [[0, 11.9, 0, 8.2], [3.6, 8.4, 8.1, 12.6]],
        dict(wall=pale, roof=old, plinth="#8f4f3d"),
        "11.9 x 8.2 m, eaves 3.75 m, half-hipped roof to 8.05 m along the street, a rear wing 4.5 m long.",
        "a well-kept old wooden house: cream boards, level above and upright below a dark rail, large white three-part windows in black-brown casings, a panelled double door with a small-paned light, an old corrugated roof with clipped gables. Seen: the front." + unseen,
        "a wooden town house with old doors and windows, very likely older than 1939, but no source says so.")

    # --- 42
    o = _School(h)
    pink, beige = "#b58f80", "#c4a98c"
    o.body(0.2, 10.1, 1.5, 18.0, 13.2, plinth_m=1.3)
    o.body(0.3, 10.0, 17.9, 22.4, 2.9, plinth_m=0.2)
    slope(o, 0.0, 10.3, 1.3, 9.8, 13.3, 13.35, beige, "#77746f", floor=12.9)
    slope(o, 0.0, 10.3, 18.2, 9.8, 13.3, 13.35, beige, "#77746f", floor=12.9)
    for side, a, b in (("front", 0.2, 10.1), ("left", 1.5, 18.0), ("right", 1.5, 18.0)):
        for low in (3.4, 9.0):
            o.field(side, a, b, low, low + 2.8, pink)
    rows = (2.0, 4.85, 7.65, 10.45)
    many(o, "front", 1.5, [3.75], 2.2, rows, 1.35, panes=3)
    for side, line in (("left", 0.2), ("right", 10.1)):
        many(o, side, line, [3.4, 9.8, 16.2], 1.8, rows, 1.35, panes=3)
        for d in (6.4, 13.0):
            for y in (1.35, 4.2, 7.0, 9.8):
                leaf(o, side, line, d, 0.9, y, y + 2.15, "#4a555b")
                balcony(o, side, line, d - 1.4, d + 1.4, 1.1, y, "#6d6f72", "#9a958c", solid="#a9876f")
    many(o, "back", 18.0, [3.0, 7.2], 1.5, rows[1:], 1.35)
    for d in (8.2, 10.8):
        o.block(6.4, 7.4, d, d + 0.6, 13.2, 14.1, "#8f8b84")
    add(o, 245889970, "Czteropiętrowy blok, ul. Młyńska 42", [22.9867832, 53.8425061], [[0.2, 10.1, 1.5, 18.0], [0.3, 10.0, 17.9, 22.4]],
        dict(wall=beige, roof="#77746f", plinth="#5d4740"),
        "9.9 x 16.5 m, four storeys, flat roof 13.4 m, a low annexe 2.9 m high behind.",
        "a block of flats in bands of dusty pink and beige on a dark plinth, its narrow blank end with one column of windows to the street, balconies on the long sides. Seen: the end wall and part of the left side through trees; the windows and balconies of the long sides are estimates.",
        "1960s to 1970s by its shape.", base=0.0)

    # --- 44 and 46, one long block
    def long_block(way, number, anchor, wide, free, doors):
        o = _School(h)
        upper, ground, sheet = "#cdc4b1", "#d5a878", "#8f4a3e"
        o.body(0.1, wide, 0.4, 12.0, 11.5, plinth_m=0.7, color=upper)
        half = 5.8
        if free == "right":
            o.roof("hip", "perpendicular", (wide - 2 * half, wide, 0.4, 12.0), 11.48, 14.88, 0.45, color=sheet)
            o.roof("gable", "parallel", (0.1, wide - half, 0.4, 12.0), 11.5, 14.9, 0.45, color=sheet, verge_m=0.0)
        else:
            o.roof("hip", "perpendicular", (0.1, 0.1 + 2 * half, 0.4, 12.0), 11.48, 14.88, 0.45, color=sheet)
            o.roof("gable", "parallel", (0.1 + half, wide, 0.4, 12.0), 11.5, 14.9, 0.45, color=sheet, verge_m=0.0)
        for side, a, b in (("front", 0.1, wide), (free, 0.5, 11.9), ("back", 0.1, wide)):
            o.field(side, a, b, 0.7, 4.0, ground)
            line = dict(front=0.4, back=12.0, right=wide, left=0.1)[side]
            o.box(side, line, a, b, 0, 0.1, 4.0, 4.16, "#a5614a")
            o.box(side, line, a, b, 0, 0.3, 11.1, 11.3, "#a5614a")
        step = (wide - 1.6) / 7
        for k in range(8):
            t = 0.8 + step * k
            lows = (2.1, 5.3, 8.4)
            if any(abs(t - d) < 1.0 for d in doors):
                d = min(doors, key=lambda v: abs(v - t))
                leaf(o, "front", 0.4, d, 1.1, 0.7, 2.9, "#4f3a30", "#6b5a4c")
                o.box("front", 0.4, d - 1.0, d + 1.0, 0, 1.0, 3.1, 3.25, "#8f887c")
                many(o, "front", 0.4, [d], 0.7, [4.6, 7.4], 0.9, panes=1)
            else:
                many(o, "front", 0.4, [t], 1.1, lows, 1.5)
            many(o, "back", 12.0, [t], 1.2, lows, 1.5)
        many(o, free, wide if free == "right" else 0.1, [3.6, 8.6], 0.9, (2.1, 5.3, 8.4), 1.5)
        for t, d in ((3.4, 4.4), (7.4, 7.2), (13.6, 7.6)):
            stack(o, t, d, 13.3, 15.7, (1.2, 0.6), "#4f5154")
        if free == "right":
            o.text("right", wide, 6.2, 7.0, 0.7, f"MŁYŃSKA {number}", "#5d5249", out=0.05)
        add(o, way, f"Blok z czerwonym dachem, ul. Młyńska {number}", anchor, [[0.1, wide, 0.4, 12.0]],
            dict(wall=upper, roof=sheet, plinth="#4f3a33"),
            f"Half of a block 11.6 m deep; this part {wide - 0.1:.1f} m long, three storeys, eaves 11.5 m, hipped roof to 14.9 m.",
            "a three-storey block: an apricot ground floor under a brick-red band, beige storeys above, a red sheet roof with dark chimneys. Seen: the end wall and pieces of the front between dense trees, so the number and spacing of the windows and doors are estimates, as is the garden side.",
            "1950s to early 1960s by its hipped roof and proportions.", base=0.0)

    long_block(245889956, 44, [22.9871668, 53.8423726], 17.1, "right", (9.4,))
    long_block(245889967, 46, [22.9873859, 53.8422903], 17.2, "left", (4.2, 13.0))

    # --- 45
    o = _School(h)
    red = "#5d2f27"
    o.body(0.2, 7.5, 0.3, 6.9, 2.8, plinth_m=0.3)
    o.roof("gable", "parallel", (0.2, 7.5, 0.3, 6.9), 2.8, 5.8, 0.4, color="#6a655d", gable=red, verge_m=0.25)
    for side, a, b in (("front", 0.2, 7.5), ("left", 0.4, 6.8), ("right", 0.4, 6.8)):
        o.field(side, a, b, 0.3, 2.6, red, pattern="timber")
    for t in (1.9, 4.5):
        pane(o, "front", 0.3, t - 0.45, t + 0.45, 1.0, 2.35, casing="#e0ddd2", wide=0.14, transom=0.45)
    many(o, "left", 0.2, [3.6], 0.9, [1.0], 1.35, casing="#e0ddd2")
    leaf(o, "right", 7.5, 2.6, 0.9, 0.35, 2.3, "#4a342a", "#e0ddd2", steps=1)
    many(o, "back", 6.9, [2.4, 5.4], 0.9, [1.0], 1.35, casing="#e0ddd2")
    stack(o, 4.0, 3.6, 5.3, 6.6, (0.7, 0.6), "#8f5a45")
    add(o, 245889948, "Mały ciemnoczerwony dom, ul. Młyńska 45", [22.9871632, 53.8423739], [[0.2, 7.5, 0.3, 6.9]],
        dict(wall=red, roof="#6a655d", plinth="#77706a"),
        "7.3 x 6.6 m from the map; trees cover the house in the survey, so eaves 2.8 m and ridge 5.8 m are estimates.",
        "a tiny dark red wooden house with white window casings under an old grey roof, overgrown by trees. Seen: two front windows and a piece of the roof through the leaves; everything else is an estimate.",
        "a small log house that looks older than 1939, but no source says so.")

    # --- 48
    o = _School(h)
    blockwork, sheet = "#97897b", "#aeb4b6"
    o.body(0, 9.1, 0, 7.4, 6.2, plinth_m=0.4)
    slope(o, -0.25, 9.35, -0.3, 7.3, 6.2, 9.3, blockwork, sheet, floor=6.0)
    for k in range(9):                                                                 # courses of the bare concrete blocks
        o.box("front", 0, 0, 9.1, 0, 0.02, 2.6 + 0.4 * k, 2.625 + 0.4 * k, "#7f7367")
    o.box("front", 0, 0, 9.1, 0, 0.12, 5.95, 6.15, "#a97b4f")
    for a, b, n in ((1.35, 2.4, 2), (4.05, 5.15, 2), (6.25, 7.9, 2)):
        pane(o, "front", 0, a, b, 3.15, 4.75, casing="#d9d4c8", wide=0.1, panes=n, transom=0.55 if b < 6 else 0)
    o.box("front", 0, 4.4, 4.9, 0, 0.04, 5.5, 5.7, "#4a4641")
    pane(o, "front", 0, 1.1, 1.7, 0.7, 1.6, "#5a4a3e", panes=1)
    pane(o, "front", 0, 6.5, 8.1, 0.7, 1.5)
    o.block(1.7, 5.6, -1.2, 0, 0, 1.8, "#b08a72")
    slope(o, 1.3, 6.1, -1.5, 0.05, 1.85, 2.45, "#b08a72", "#4f4a47")
    pane(o, "front", -1.2, 3.2, 4.4, 0.8, 1.7, "#5a4a3e")
    _gablet(o, 4.25, 6.0, 0.5, 5.0, 6.2, 7.65, 8.75, "#6f7174", sheet, 0.3)
    pane(o, "front", 0.5, 4.5, 5.75, 6.75, 7.65, "#8a6a4a")
    stack(o, 6.5, 3.6, 7.4, 8.7, (0.6, 0.6), "#8f5a45")
    many(o, "left", 0, [2.2, 5.2], 1.0, [3.2], 1.4)
    many(o, "right", 9.1, [3.7], 1.0, [3.2], 1.4)
    many(o, "back", 7.4, [2.2, 6.6], 1.1, [3.2, 5.9], 1.3)
    add(o, 245889962, "Dom z szarych pustaków, ul. Młyńska 48", [22.9876194, 53.8422094], [[0, 9.1, 0, 7.4]],
        dict(wall=blockwork, roof=sheet, plinth="#7f7367"),
        "9.1 x 7.4 m, eaves 6.2 m, one slope that rises to 9.3 m at the back wall.",
        "a house of bare grey concrete blocks that was never plastered, pale seamed sheet roof, a tall gabled dormer, a small porch with a dark roof in front. Seen: the front." + unseen,
        "1945 to 1965 by the concrete blocks and the window shapes.")

    # --- 49
    o = _School(h)
    wall, tile, brick, wood = "#e9e6de", "#b9593a", "#b98a67", "#9a5528"
    o.body(0.2, 16.8, 0.4, 11.8, 4.7, plinth_m=0.9)
    o.roof("hip", "parallel", (0.2, 16.8, 0.4, 11.8), 4.7, 9.3, 0.6, color=tile)
    n = 36                                                                             # the long eyebrow over the middle
    for k in range(n):
        a, b = 3.4 + 9.2 * k / n, 3.4 + 9.2 * (k + 1) / n
        y = 5.95 + 1.6 * sin(pi * (k + 0.5) / n) ** 2
        back = 0.4 + (y - 4.7) / 0.81 + 0.15
        o.block(a, b, 1.7, back, 5.6, y - 0.16, wall, tile)
        o.block(a, b, 1.3, back, y - 0.18, y, tile, tile)
    _arched(o, "front", 1.7, 6.7, 9.3, 6.0, 7.05, wood, rise=0.95, bars=3)
    o.field("front", 5.7, 9.9, 0.9, 4.45, brick, pattern="brick")
    leaf(o, "front", 0.4, 7.9, 1.3, 0.95, 3.1, wood, white)
    for a in (2.0, 11.3):
        pane(o, "front", 0.4, a, a + 1.75, 2.2, 3.7, wood)
    stairs(o, "front", 0.4, 6.0, 10.4, 3.2, 0.95, 6, "#a7a49d")
    for d in (3.4, 8.0):
        pane(o, "right", 16.8, d - 0.8, d + 0.8, 2.2, 3.7, wood)
        pane(o, "left", 0.2, d - 0.8, d + 0.8, 2.2, 3.7, wood)
    stack(o, 14.2, 7.0, 7.6, 10.2, (0.9, 0.6), "#c69a73")
    many(o, "back", 11.8, [3.0, 8.4, 13.8], 1.8, [1.6], 1.8, wood)
    add(o, 245889972, "Biały dom z wolim okiem, ul. Młyńska 49", [22.9876749, 53.8421907], [[0.2, 16.8, 0.4, 11.8]],
        dict(wall=wall, roof=tile, plinth=brick),
        "16.6 x 11.4 m, eaves 4.7 m, hipped roof to 9.3 m.",
        "a spreading white house under an orange-red tiled hipped roof with one long eyebrow dormer and a round-headed window in the middle, a brick porch recess with a wooden door up wide steps. Seen: the front and the right side." + unseen,
        "1990s to 2000s by its forms.")

    # --- 50
    o = _School(h)
    tan = "#b9956f"
    o.body(1.4, 8.6, 0.5, 14.4, 9.35, plinth_m=0)
    o.body(8.4, 30.0, 1.4, 13.6, 10.5, plinth_m=1.1)
    o.field("front", 1.4, 8.6, 0, 1.6, "#8f8f91")
    o.block(8.3, 30.1, 1.25, 1.5, 10.35, 10.65, "#4f4a47")
    o.block(8.3, 30.1, 1.3, 13.7, 10.45, 10.6, "#77746f")
    o.block(1.3, 8.6, 0.4, 14.5, 9.3, 9.45, "#77746f")
    for k in range(14):
        t = 9.8 + 1.5 * k
        pane(o, "front", 1.4, t - 0.4, t + 0.4, 6.75, 8.45, panes=1)
        if t > 13.5:
            pane(o, "front", 1.4, t - 0.4, t + 0.4, 2.65, 4.7, panes=1)
            for x in (-0.3, -0.1, 0.1, 0.3):
                o.box("front", 1.4, t + x - 0.015, t + x + 0.015, 0.12, 0.17, 2.6, 4.75, "#6a3f33")
    for t in (3.0, 5.0, 7.0):
        many(o, "front", 0.5, [t], 0.9, [0.4], 0.9)
        many(o, "front", 0.5, [t], 0.8, [4.0, 6.75], 1.5)
    leaf(o, "front", 1.4, 10.4, 1.1, 1.1, 3.2, "#4f3a33")
    stairs(o, "front", 1.4, 9.2, 11.6, 2.6, 1.1, 6, "#9a8578")
    o.rail("front", 1.4, 9.3, 11.5, 2.5, 0.3, "#7a3f36", 1.0, 0.4)
    for t in (16.6, 17.8):
        o.box("front", 1.4, t - 0.4, t + 0.4, 0, 0.35, 5.4, 5.95, "#d9dadb")
    for d in (3.2, 6.2, 9.2, 12.0):
        many(o, "right", 30.0, [d], 0.9, [2.65, 6.75], 1.7)
    for k in range(9):
        many(o, "back", 13.6, [10.4 + 2.3 * k], 1.1, [2.65, 6.75], 1.7)
    many(o, "left", 1.4, [4.0, 8.0, 12.0], 1.1, [4.0, 6.75], 1.5)
    o.vents([(11.0, 7.0), (16.5, 9.0), (24.5, 7.0)], 10.5, 11.5)
    add(o, 217424442, "Beżowy biurowiec za ogrodzeniem, ul. Młyńska 50", [22.9883310, 53.8419693], [[1.4, 8.6, 0.5, 14.4], [8.4, 30.0, 1.4, 13.6]],
        dict(wall=tan, roof="#77746f", plinth="#7c7a85"),
        "28.6 x 12 to 14 m, flat roofs at 9.4 m (left end) and 10.5 m.",
        "a plain tan office building with an even row of narrow windows on each floor, the lower ones barred, a low grey cellar storey at the left end and an entrance up steps. Seen: the front, its left end through trees, and the right side from afar." + unseen,
        "1960s to 1980s by its shape.")

    # --- 51 and 53, one log house
    def manor(way, number, anchor, wide, left, wins, chim, more):
        o = _School(h)
        wood, low, old = "#8f5c38", "#7a4528", "#85827a"
        o.body(0, wide, 0, 11.4, 4.2, plinth_m=0.3)
        o.roof("gable", "parallel", (0, wide, 0, 11.4), 4.2, 9.1, 0.4, color=old, gable=wood, pattern="timber", verge_m=[0.3, 0.0] if left else [0.0, 0.3])
        free, line = ("left", 0) if left else ("right", wide)
        for side, a, b in (("front", 0, wide), (free, 0.1, 11.3), ("back", 0, wide)):
            o.field(side, a, b, 1.3, 4.0, wood, pattern="timber")
            o.field(side, a, b, 0.3, 1.2, low, pattern="timber_upright")
        o.box("front", 0, 0, wide, 0, 0.07, 1.2, 1.3, low)
        for t in wins:
            pane(o, "front", 0, t - 0.5, t + 0.5, 1.45, 3.2, casing="#e7e3d8", wide=0.13, transom=0.5)
        many(o, free, line, [2.4, 5.6, 8.8], 0.95, [1.45], 1.7, casing="#e7e3d8", transom=0.5)
        many(o, free, line, [4.2, 7.0], 0.9, [5.0], 1.4, casing="#e7e3d8")
        for t in chim:
            stack(o, t, 5.4, 8.6, 10.0, (1.0, 0.6), "#a59a8a")
        more(o, wood, old)
        add(o, way, f"Drewniany dwór w dwóch połowach, ul. Młyńska {number}", anchor, [[0, wide, 0, 11.4]],
            dict(wall=wood, roof=old, plinth="#8d8a84"),
            "Half of a house about 20 x 11.4 m, eaves 4.2 m, ridge 9.1 m along the street.",
            "a long brown log house in level boards above and upright boards below, white casings, three old chimneys, a grey corrugated roof with one flat-topped dormer near the middle. Seen: the front of both halves and the left gable with its two attic windows." + unseen,
            "a wooden house of the kind built here before 1939; no source gives its date.")

    def west(o, wood, old):
        _gablet(o, 7.0, 9.4, 7.0, 11.4, 4.2, 5.6, 7.6, wood, old, 0.2, back=True)
        pane(o, "back", 11.4, 7.6, 8.8, 4.5, 5.5, casing="#e7e3d8")
        leaf(o, "back", 11.4, 3.0, 0.95, 0.5, 2.6, "#5d3a28", steps=2)

    manor(245889945, 51, [22.9879214, 53.8421078], 9.4, True, (3.1, 5.6, 8.4), (6.0,), west)

    def east(o, wood, old):
        o.block(0.0, 2.4, 1.2, 4.4, 4.2, 7.1, wood)
        o.j.blocks[-1]["pattern"] = "timber"
        slope(o, -0.2, 2.6, 0.9, 5.0, 7.1, 7.9, wood, old)
        pane(o, "front", 1.2, 0.4, 2.0, 5.6, 6.95, casing="#e7e3d8")
        _gablet(o, 5.0, 9.2, 8.0, 11.5, 4.1, 4.9, 7.1, wood, old, 0.2, back=True)
        o.block(5.0, 9.2, 11.3, 12.2, 0, 4.2, wood)
        pane(o, "back", 12.2, 6.2, 8.0, 1.5, 2.9, casing="#e7e3d8")
        leaf(o, "back", 11.4, 3.0, 0.95, 0.5, 2.6, "#5d3a28", steps=2)

    manor(245889941, 53, [22.9880523, 53.8420638], 10.8, False, (1.3, 4.3, 7.0), (1.2, 4.4), east)

    # --- 52
    o = _School(h)
    beige, mint, stone = "#b9afa0", "#a9c4bb", "#75685b"
    o.body(0, 15.6, 0.3, 27.3, 7.95, plinth_m=0)
    o.block(-0.1, 15.7, 0.2, 0.6, 7.9, 8.45, beige, "#6d6f72")
    slope(o, 0, 15.6, 0.6, 27.3, 8.25, 7.75, beige, "#8f9092", floor=7.6)
    o.box("front", 0.3, 0, 15.6, 0, 0.12, 0, 1.3, stone)
    for a, b in ((0.9, 3.7), (4.7, 7.3), (8.4, 11.0), (12.1, 14.9)):
        o.field("front", a, b, 1.35, 7.0, mint)
    for a, b in ((1.1, 3.2), (12.0, 14.1)):
        pane(o, "front", 0.3, a, b, 5.35, 6.8, panes=3)
    for t in (6.4, 10.1):
        leaf(o, "front", 0.3, t, 0.8, 4.6, 6.6, "#4a555b")
        balcony(o, "front", 0.3, t - 0.8, t + 0.8, 0.45, 4.6, "#4a4e52", "#8f8b84")
    for a in (4.6, 8.4, 12.2):
        pane(o, "front", 0.3, a, a + 2.25, 2.0, 3.7, panes=3)
    for t in (5.2, 9.0):
        o.box("front", 0.3, t - 0.4, t + 0.4, 0, 0.35, 6.2, 6.8, "#d9dadb")
    for k in range(6):
        many(o, "left", 0, [3.6 + 4.2 * k], 1.8, [2.0, 5.2], 1.4, panes=2)
        many(o, "right", 15.6, [3.6 + 4.2 * k], 1.8, [2.0, 5.2], 1.4, panes=2)
        o.field("right", 2.4 + 4.2 * k, 4.8 + 4.2 * k, 1.3, 7.0, mint)
    leaf(o, "right", 15.6, 5.7, 1.4, 0.4, 2.6, "#4a555b")
    o.box("right", 15.6, 4.2, 8.6, 0, 1.6, 3.0, 3.15, "#8f5a45")
    many(o, "back", 27.3, [3.0, 7.8, 12.6], 1.8, [2.0, 5.2], 1.4, panes=3)
    stack(o, 1.0, 23.0, 7.5, 10.9, (1.0, 0.8), "#b9afa0")
    add(o, 217424498, "Urzędowy budynek z miętowymi polami, ul. Młyńska 52", [22.9887771, 53.8418157], [[0, 15.6, 0.3, 27.3]],
        dict(wall=beige, roof="#8f9092", plinth=stone),
        "15.6 x 27 m, two storeys, nearly flat roof 7.8 to 8.4 m.",
        "a two-storey beige block with tall mint-green fields, wide three-part windows, two tiny iron balconies and a plinth of dark field stone. Seen: the front and the right side at an angle. The red office boards are left out." + unseen,
        "1960s to 1980s by its shape.", base=0.0)

    # --- 54
    o = _School(h)
    wall, brown, sheet = "#cfcabf", "#5b342b", "#6b757b"
    o.body(0, 7.4, 1.7, 13.3, 3.9, plinth_m=0.6)
    o.body(3.3, 7.4, 13.2, 17.0, 3.9, plinth_m=0.3)
    o.roof("gable", "parallel", (0, 7.4, 1.7, 13.3), 4.0, 7.9, 0.4, color=sheet, gable=wall, verge_m=0.2)
    slope(o, 3.2, 7.5, 17.3, 13.0, 3.5, 5.6, wall, sheet, floor=3.4)
    o.block(0, 3.8, -0.1, 1.7, 0, 1.75, brown)
    o.block(0, 3.8, -0.1, 1.7, 3.55, 3.75, wall)
    slope(o, -0.3, 4.1, -0.4, 1.7, 3.8, 4.15, wall, sheet)
    for a, b in ((0.05, 1.25), (1.3, 2.5), (2.55, 3.75)):
        pane(o, "front", 0, a, b, 1.8, 3.5, panes=3, transom=0.45, out=0.14)
    o.block(0.08, 3.7, 0.05, 1.7, 1.75, 3.55, "#6a747a")
    for d in (0.35, 1.1):
        pane(o, "left", 0, d - 0.35, d + 0.35, 1.8, 3.5, transom=0.45)
    leaf(o, "right", 3.8, 0.9, 0.85, 0.7, 2.9, "#e8e6e0")
    for k in range(3):
        o.block(3.8, 4.9 - 0.3 * k, 0.2, 1.7, -0.5, 0.22 * (k + 1), "#9a958c")
    for a in (4.1, 5.8):
        pane(o, "front", 1.7, a, a + 0.88, 1.65, 3.2)
    stack(o, 4.2, 6.6, 7.3, 8.7, (0.9, 0.6), "#5c6468")
    pane(o, "left", 0, 5.0, 5.5, 4.5, 5.3, panes=1)
    pane(o, "left", 0, 8.6, 9.2, 4.5, 5.3, panes=1)
    many(o, "right", 7.4, [5.0, 9.4], 1.1, [1.65], 1.4)
    many(o, "back", 17.0, [5.4], 1.2, [1.3], 1.3)
    add(o, 245891478, "Dom z przeszkloną werandą, ul. Młyńska 54", [22.9890822, 53.8417106], [[0, 7.4, 1.7, 13.3], [3.3, 7.4, 13.2, 17.0]],
        dict(wall=wall, roof=sheet, plinth="#9a958c"),
        "7.4 x 11.6 m, eaves 4 m, ridge 7.9 m along the street, a rear part 4 m long under one slope.",
        "a small pale grey house with a steep grey seamed roof and a wide chimney; on its left a glazed veranda with white bars on a brown boarded base. Seen: the front and the left gable." + unseen, low_old)

    # --- 55
    o = _School(h)
    wall, red = "#e6e5e1", "#6d2f28"
    o.body(0.8, 9.9, 0.3, 8.4, 7.6, plinth_m=0.6)
    o.body(0.2, 4.6, 8.3, 12.6, 3.8, plinth_m=0.4)
    o.roof("hip", "parallel", (0.8, 9.9, 0.3, 8.4), 7.6, 9.5, 0.75, color="#3b4042")
    o.block(0.1, 4.7, 8.4, 12.7, 3.8, 3.95, "#6d6f72")
    o.block(0.0, 6.0, -2.4, 0.4, 3.7, 4.0, wall)
    o.block(0.0, 5.3, -2.4, -2.25, 2.6, 5.0, wall)
    o.block(0.0, 0.15, -2.4, 0.4, 4.0, 5.0, wall)
    o.rail("front", -2.4, 0.1, 5.9, 0.0, 4.9, "#c4c7c9", 0.25, 1.0)
    for t in (0.2, 5.8):
        o.block(t - 0.12, t + 0.12, -2.3, -2.0, 0, 3.7, wall)
    pane(o, "front", 0.3, 2.4, 4.5, 4.3, 6.1, red)
    pane(o, "front", 0.3, 7.2, 8.8, 4.6, 6.1, red)
    pane(o, "front", 0.3, 1.6, 3.8, 1.4, 3.2, red)
    leaf(o, "front", 0.3, 6.4, 1.0, 0.6, 2.8, red)
    for side, line in (("left", 0.8), ("right", 9.9)):
        many(o, side, line, [2.4, 5.8], 1.2, [1.6, 4.7], 1.4, red)
    many(o, "back", 8.4, [6.4, 8.4], 1.2, [1.6, 4.7], 1.4, red)
    stack(o, 5.6, 4.8, 9.0, 10.4, (0.8, 0.55), "#8f9092")
    add(o, 245891481, "Biały dom z tarasem, ul. Młyńska 55", [22.9884997, 53.8419112], [[0.8, 9.9, 0.3, 8.4], [0.2, 4.6, 8.3, 12.6]],
        dict(wall=wall, roof="#3b4042", plinth="#9a9a98"),
        "9.1 x 8.1 m, eaves 7.6 m, dark hipped roof to 9.5 m, a rear part 3.8 m high.",
        "a renovated white two-storey cube with a wide dark roof edge, dark red window frames and a broad terrace on the left. Seen: the upper part above a tall hedge; the ground floor is an estimate." + unseen, cube)

    # --- 58 and 56, a pair
    o = _School(h)
    siding, lava, black = "#d9d3c6", "#5f5e5c", "#33363a"
    o.body(0.1, 10.1, 1.9, 12.4, 6.75, plinth_m=0.9)
    slope(o, 0.0, 10.2, 0.2, 6.4, 6.75, 9.3, siding, "#55585b", floor=6.5)
    slope(o, 0.0, 10.2, 12.7, 6.4, 6.1, 9.3, siding, "#55585b", floor=5.9)
    o.block(0.1, 4.8, 0.6, 1.95, 0, 4.15, siding)
    o.block(9.6, 10.1, 0.6, 1.95, 0, 4.15, siding)
    o.block(0.0, 10.2, 0.4, 1.95, 3.95, 4.2, "#e4dfd4")
    o.block(0.0, 10.2, 0.3, 1.95, 6.3, 6.75, "#e4dfd4", "#55585b")
    for a, b in ((0.1, 0.7), (4.5, 5.0), (9.6, 10.1)):
        for k in range(6):
            o.block(a - 0.03 * (k % 2), b + 0.03 * (k % 2), 0.5, 1.0, 4.2 + 0.35 * k, 4.55 + 0.35 * k, lava if k % 2 else "#77756f")
    o.rail("front", 0.6, 0.7, 4.5, 0.0, 4.2, black, 0.95, 0.16)
    o.box("front", 0.6, 0.9, 4.2, -0.1, 0.15, 4.3, 4.5, "#b8423c", "#b8423c")
    o.box("front", 0.6, 5.1, 9.5, -0.03, 0.03, 4.3, 5.15, "#cfc9bc")
    for k in range(28):
        o.box("front", 0.6, 5.12 + 0.157 * k, 5.15 + 0.157 * k, 0.03, 0.045, 4.3, 5.15, "#aaa59a")
    pane(o, "front", 1.9, 1.9, 3.3, 4.6, 6.0)
    leaf(o, "front", 1.9, 6.1, 0.85, 4.2, 6.0, "#4a555b")
    pane(o, "front", 0.6, 0.9, 2.5, 1.95, 3.55, panes=3)
    o.field("front", 4.8, 9.6, 0.9, 3.9, "#8d7c68", start=1.2)                         # the porch recess lined with field stone
    for k in range(26):
        x, y = 4.95 + 0.62 * (k % 7) + 0.3 * (k // 7 % 2), 1.05 + 0.72 * (k // 7) + 0.13 * (k * k % 3)
        o.box("front", 1.9, x, x + 0.42, 0, 0.05, y, y + 0.3, ("#6f6152", "#a3917a", "#5f564c")[k % 3])
    leaf(o, "front", 1.9, 5.8, 0.9, 0.9, 2.95, "#7d4a2c")
    o.box("front", 1.9, 4.8, 9.6, 0, 1.6, -0.3, 0.9, "#a7a299")
    for k in range(5):
        o.block(8.0 - 0.3 * k, 8.3 - 0.3 * k, -0.8, 0.5, -0.5, 0.17 * (k + 1), "#a7a299")
    o.rail("front", 0.5, 4.9, 7.0, 0.0, 0.9, black, 0.95, 0.2)
    for side in ("left",):
        o.field(side, 2.0, 12.3, 0.9, 6.4, siding, pattern="timber")
        many(o, side, 0.1, [4.6, 8.8], 1.2, [2.0, 4.7], 1.35)
    many(o, "back", 12.4, [2.0, 5.2, 8.4], 1.3, [2.0, 4.3], 1.35)
    o.rail("front", 0.2, 0.3, 9.9, 0.0, 6.85, "#4a4e52", 0.25, 0.3)
    for t, d in ((5.4, 6.0), (8.9, 6.8)):
        stack(o, t, d, 8.8, 10.5, (0.8, 0.55), "#8f5a45")
    add(o, 245891483, "Dom z loggiami, ul. Młyńska 58", [22.9893597, 53.8416150], [[0.1, 10.1, 1.9, 12.4]],
        dict(wall=siding, roof="#55585b", plinth="#6d5c50"),
        "10 x 12.4 m (the map gives it 8.6 m; in the pictures the joint with no. 56 lies further right), eaves 6.75 m, low roof to 9.3 m.",
        "the left half of a pair, in pale siding: two loggias on the upper floor between pillars of dark split stone, one with red flowers on an iron rail, the other behind a light panelled rail, and below them a porch recess lined with field stone. Seen: the front and the left side at an angle." + unseen,
        "1970s to 1980s by its stone pillars and loggias.")

    o = _School(h)
    yellow = "#dcc98a"
    o.body(1.5, 7.9, 0.9, 12.0, 6.7, plinth_m=0.95)
    slope(o, 1.45, 8.1, 0.6, 6.4, 6.75, 9.3, yellow, "#4a4d50", floor=6.5)
    slope(o, 1.45, 8.1, 12.3, 6.4, 6.1, 9.3, yellow, "#4a4d50", floor=5.9)
    o.box("front", 0.9, 1.5, 7.9, 0, 0.25, 6.5, 6.75, "#33363a")
    o.box("front", 0.9, 1.5, 7.9, 0, 0.04, 3.95, 4.15, "#b58a72")
    o.box("right", 7.9, 1.0, 11.9, 0, 0.04, 3.95, 4.15, "#b58a72")
    for t in (3.1, 5.95):
        many(o, "front", 0.9, [t], 1.3, [2.05, 5.0], 1.35)
        pane(o, "front", 0.9, t - 0.45, t + 0.45, 0.25, 0.75, panes=1)
    many(o, "right", 7.9, [4.5, 8.8], 1.1, [2.05, 5.0], 1.35)
    many(o, "back", 12.0, [3.2, 6.2], 1.2, [2.05, 4.4], 1.35)
    stack(o, 3.4, 5.8, 8.6, 10.4, (0.9, 0.55), "#8f4a3c")
    stack(o, 7.2, 8.0, 8.3, 9.9, (0.6, 0.5), "#8f5a45")
    add(o, 245891489, "Żółty dom, ul. Młyńska 56", [22.9892515, 53.8416523], [[1.5, 7.9, 0.9, 12.0]],
        dict(wall=yellow, roof="#4a4d50", plinth="#5a4038"),
        "6.4 x 11.1 m, eaves 6.7 m, low roof to 9.3 m; the right half of a pair.",
        "a plain yellow two-storey house with four wide windows, a narrow brown band between the floors and a dark brown cellar wall. Seen: the front and the right side." + unseen, "1960s to 1970s by its shape.")

    # --- 57
    o = _School(h)
    wall, red, rail = "#e0dbcd", "#8a3f35", "#6b3a30"
    o.body(0.4, 10.0, 1.6, 11.4, 8.3, plinth_m=0.8)
    o.body(0.1, 5.2, 0, 1.8, 4.5, plinth_m=0.8)
    o.roof("hip", "parallel", (0.4, 10.0, 1.6, 11.4), 8.3, 10.1, 0.5, color=red)
    o.field("front", 0.4, 10.0, 7.2, 8.1, "#d3bd98", start=1.6)
    pane(o, "front", 1.6, 6.9, 8.3, 7.35, 7.85)
    pane(o, "front", 1.6, 1.6, 3.4, 5.0, 6.7)
    leaf(o, "front", 1.6, 4.4, 0.95, 4.5, 6.7, "#e8e6e0")
    pane(o, "front", 1.6, 7.0, 8.5, 5.0, 6.5)
    balcony(o, "front", 0, 0.0, 5.3, 0.1, 4.7, rail, "#cbb79a", step=0.3)
    pane(o, "front", 0, 0.9, 4.5, 2.1, 3.6, panes=4)
    o.field("front", 5.3, 6.8, 0.8, 3.3, "#b5855f", start=1.6)
    leaf(o, "front", 1.6, 6.0, 1.0, 0.8, 2.95, "#8a5a38")
    stairs(o, "front", 1.6, 5.2, 7.0, 1.8, 0.8, 4, "#a7a299")
    pane(o, "front", 1.6, 7.3, 8.6, 1.95, 3.5, "#5a4a3e")
    o.box("right", 10.0, 1.65, 1.8, 0, 0.1, 0.8, 8.2, "#a5372f")
    many(o, "left", 0.4, [4.4, 8.4], 1.2, [2.0, 5.1], 1.4)
    many(o, "left", 0.4, [4.4, 8.4], 1.0, [7.3], 0.5, panes=1)
    many(o, "right", 10.0, [4.4, 8.4], 1.2, [2.0, 5.1], 1.4)
    many(o, "back", 11.4, [2.6, 5.2, 7.8], 1.2, [2.0, 5.1], 1.4)
    stack(o, 5.8, 4.6, 9.4, 10.9, (0.9, 0.55), "#8f5a45")
    add(o, 245891493, "Jasny dom z tarasem, ul. Młyńska 57", [22.9887455, 53.8418266], [[0.4, 10.0, 1.6, 11.4], [0.1, 5.2, 0, 1.8]],
        dict(wall=wall, roof=red, plinth="#6d5c50"),
        "9.6 x 9.8 m, eaves 8.3 m, red hipped roof to 10.1 m, a room with a terrace on top standing 1.6 m forward.",
        "a cream two-storey house with attic slots under a red roof edge, a terrace with a brown patterned rail on the left and a door recess in wood. Seen: the front through two tall thujas, which hide most of the upper windows, and the left side; these windows are estimates." + unseen, cube)

    # --- 59, the court
    o = _School(h)
    wall, sand, sky = "#f0efea", "#d9bf9c", "#4f6d82"
    o.body(0.1, 36.6, 2.9, 15.0, 12.2, plinth_m=1.3)
    o.block(0.0, 36.7, 2.8, 3.1, 12.15, 12.75, wall, sand)
    for t0, t1, d0, d1 in ((0.0, 36.7, 14.8, 15.1), (0.0, 0.3, 2.8, 15.1), (36.4, 36.7, 2.8, 15.1)):
        o.block(t0, t1, d0, d1, 12.15, 12.6, wall, sand)
    o.block(0.2, 36.5, 3.0, 14.9, 12.15, 12.3, "#8f9092")
    o.box("front", 2.9, 0.1, 36.6, 0, 0.05, 11.55, 11.7, sand)
    for k in range(12):
        t = 2.2 + 2.93 * k
        many(o, "front", 2.9, [t], 1.25, [9.35], 1.55)
        if t < 5.5 or t > 25:
            many(o, "front", 2.9, [t], 1.25, [6.45], 1.55)
            many(o, "front", 2.9, [t], 1.25, [2.85], 1.7)
            pane(o, "front", 2.9, t - 0.7, t + 0.7, 0.35, 1.05, "#6a5a50")
    o.box("front", 2.9, 5.3, 24.9, 0, 0.5, 1.0, 9.0, sand)                             # the framed glass front
    o.box("front", 2.9, 6.1, 24.2, 0.35, 0.55, 1.9, 8.4, sky)
    for k in range(13):
        x = 6.1 + 18.1 * k / 12
        o.box("front", 2.9, x - 0.05, x + 0.05, 0.5, 0.62, 1.9, 8.4, "#dfe3e5")
    for y in (1.9, 4.0, 5.0, 6.7, 8.35):
        o.box("front", 2.9, 6.1, 24.2, 0.5, 0.62, y - 0.05, y + 0.05, "#dfe3e5")
    o.box("front", 2.9, 11.8, 22.2, 0, 2.7, 5.2, 6.15, wall, "#b9bcbe")
    o.text("front", 0.2, 17.0, 5.36, 0.62, "SĄD REJONOWY", "#a9895f", out=0.06, start=-1)
    for t in (12.1, 21.9):
        o.block(t - 0.2, t + 0.2, 0.4, 0.8, 0, 5.2, wall)
    pane(o, "front", 2.35, 15.4, 18.0, 1.95, 4.3, "#dfe3e5", panes=3)
    o.block(12.4, 18.8, 0.2, 2.9, -0.5, 1.9, "#a7a49d", "#b8b5ad")
    for k in range(10):
        o.block(12.4, 18.8, -3.0 + 0.32 * k, 0.2, -0.5, 0.19 * (k + 1), "#a7a49d", "#b8b5ad")
    for t in (12.5, 15.6, 18.7):
        for k in range(10):
            o.block(t - 0.03, t + 0.03, -3.0 + 0.32 * k, -2.68 + 0.32 * k, 1.05 + 0.19 * k, 1.12 + 0.19 * k, "#c4c7c9")
        for k in (0, 5, 9):
            o.block(t - 0.03, t + 0.03, -2.95 + 0.32 * k, -2.89 + 0.32 * k, 0, 1.1 + 0.19 * k, "#c4c7c9")
    for side, line in (("left", 0.1), ("right", 36.6)):
        many(o, side, line, [5.2, 9.0, 12.6], 1.25, [2.85, 6.45, 9.35], 1.55)
    for k in range(12):
        many(o, "back", 15.0, [2.2 + 2.93 * k], 1.25, [2.85, 6.45, 9.35], 1.55)
    o.vents([(9.0, 8.8), (17.6, 9.6), (27.6, 7.4), (21.0, 10.0)], 12.2, 13.1)
    add(o, 217424515, "Sąd Rejonowy, ul. Młyńska 59", [22.9895672, 53.8415435], [[0.1, 36.6, 2.9, 15.0]],
        dict(wall=wall, roof="#8f9092", plinth=sand),
        "36.5 x 12.1 m, three storeys on a high cellar, flat roof 12.3 m behind a parapet.",
        "the district court: a long white block with small square windows, a wide glass front in a sand-coloured frame over two floors, a deep white canopy with the words SĄD REJONOWY and a broad flight of steps. Seen: the whole front; the right side and the rear are estimates.",
        "an older block of the 1960s to 1980s by its window grid, refaced later.", base=0.0)

    # --- 60, the long yellow brick building
    o = _School(h)
    yellow, red, tile, frame = "#cfae67", "#8a4336", "#8f4538", "#5a2d25"
    o.body(0, 29.9, 1.2, 14.1, 9.0, plinth_m=2.0, pattern="brick")
    o.body(33.7, 44.8, 1.0, 17.7, 9.0, plinth_m=2.0, pattern="brick")
    o.body(19.3, 23.4, 0.6, 16.1, 12.4, plinth_m=2.0, pattern="brick")
    o.body(29.9, 33.8, 0, 16.4, 13.2, plinth_m=2.0, pattern="brick")
    o.roof("gable", "parallel", (0, 30.0, 1.2, 14.9), 9.0, 14.6, 0.45, color=tile, gable=yellow, pattern="brick", verge_m=[0.5, 0.0])
    o.roof("gable", "parallel", (33.7, 44.8, 1.0, 17.7), 9.0, 16.3, 0.45, color=tile, gable=yellow, pattern="brick", verge_m=[0.0, 0.5])
    for t0, t1, d0, d1, eave, top in ((19.3, 23.4, 0.6, 16.1, 12.4, 14.4), (29.9, 33.8, 0, 16.4, 13.2, 15.4)):
        o.roof("gable", "perpendicular", (t0, t1, d0, d1), eave, top, 0.5, color=tile, gable=yellow, pattern="brick", verge_m=0.5)

    def bow(line, t, half, low, high, start=None):
        """A window under a stepped brick head, on a brick sill."""
        o.box("front", line, t - half - 0.25, t + half + 0.25, 0, 0.07, high - 0.05, high + 0.3, red)
        o.box("front", line, t - half * 0.5, t + half * 0.5, 0, 0.08, high + 0.3, high + 0.42, red)
        o.box("front", line, t - half - 0.2, t + half + 0.2, 0, 0.12, low - 0.2, low, red)
        pane(o, "front", line, t - half, t + half, low, high, frame, transom=0.4)

    rows = ((3.1, 4.75), (6.3, 7.8))
    for k in range(9):
        for low, high in rows:
            bow(1.2, 6.5 + 1.5 * k, 0.48, low, high)
    for low, high in ((4.3, 5.4), (5.95, 6.95), (7.6, 8.4)):
        bow(1.2, 2.4, 0.5, low, high)
    _arched(o, "front", 1.2, 1.8, 3.0, 0.9, 3.2, frame, rise=0.2)
    o.box("front", 1.2, 1.6, 3.2, 0, 0.06, 3.2, 3.6, red)
    stairs(o, "front", 1.2, 1.4, 3.4, 1.5, 0.9, 4, "#9a7a6a")
    for t in (24.3, 25.85, 27.4, 28.95):
        for low, high in rows:
            bow(1.2, t, 0.48, low, high)
    for t, half in ((36.0, 0.36), (37.2, 0.36), (40.0, 0.6), (42.8, 0.6)):
        for low, high in rows:
            bow(1.0, t, half, low, high)
    for k in range(28):                                                                # cellar windows in the red plinth
        t = 5.8 + 1.4 * k
        if t < 19 or 23.8 < t < 29.6 or t > 34.3:
            pane(o, "front", 1.2 if t < 30 else 1.0, t - 0.4, t + 0.4, 0.8, 1.4, frame)
    for mid, line, tops, door in ((21.35, 0.6, (2.5, 4.4, 6.1, 7.8, 9.5), False), (31.85, 0.0, (4.4, 6.1, 7.8, 9.5, 11.2), True)):
        o.box("front", line, mid - 0.95, mid + 0.95, 0, 0.05, 2.0, 12.2 if door else 11.0, red, pattern="brick")
        for k in range(24 if door else 21):                                            # toothed edges of the brick strip
            o.box("front", line, mid - 1.15, mid + 1.15, 0, 0.045, 2.0 + 0.42 * k, 2.21 + 0.42 * k, red)
        for low in tops:
            pane(o, "front", line, mid - 0.6, mid + 0.6, low, low + 1.15, frame)
        if door:
            o.box("front", line, mid - 0.95, mid + 0.95, 0, 0.05, 0.5, 3.8, red)
            _arched(o, "front", line, mid - 0.6, mid + 0.6, 0.6, 3.0, frame, rise=0.2)
            stairs(o, "front", line, mid - 1.2, mid + 1.2, 1.4, 0.6, 3, "#9a7a6a")
    for a, b, n, line in ((6.4, 9.0, 1, 1.2), (9.6, 12.2, 1, 1.2), (12.8, 15.4, 1, 1.2), (16.0, 18.6, 1, 1.2), (24.6, 28.6, 2, 1.2), (35.0, 37.6, 1, 1.0), (38.4, 41.0, 1, 1.0), (41.6, 44.4, 1, 1.0)):
        _gablet(o, a, b, line, 6.6, 8.9, 11.2, 12.8 if n == 1 else 13.2, yellow, tile, 0.35, pattern="brick")
        for k in range(n):
            t = (a + b) / 2 + (0 if n == 1 else (-0.8, 0.8)[k])
            bow(line, t, 0.5, 9.7, 11.0)
    for side, line, mids in (("left", 0, (4.0, 7.6, 11.2)), ("right", 44.8, (4.0, 9.0, 13.6))):
        many(o, side, line, mids, 1.1, [3.1, 6.3], 1.6, frame, casing=red)
        many(o, side, line, mids[1:2] if side == "left" else (7.2, 11.2), 1.0, [10.0], 1.5, frame, casing=red)
    _gablet(o, 44.7, 46.2, 6.3, 10.1, 0, 2.7, 3.0, yellow, tile, 0.25, pattern="brick")
    for k in range(13):
        many(o, "back", 14.1, [1.8 + 1.45 * k], 1.0, [3.1, 6.3], 1.6, frame, casing=red)
    many(o, "back", 17.7, [35.6, 38.0, 40.4, 42.8], 1.0, [3.1, 6.3], 1.6, frame, casing=red)
    for a in (2.0, 6.0, 10.0, 14.0):
        _gablet(o, a, a + 2.6, 9.6, 14.1, 8.9, 11.0, 12.6, yellow, tile, 0.3, back=True, pattern="brick")
        pane(o, "back", 14.1, a + 0.8, a + 1.8, 9.7, 11.0, frame)
    for t in (4.0, 26.6, 36.4, 42.4):
        stack(o, t, 9.6, 13.0, 15.9 if t < 30 else 17.2, (1.4, 0.6), yellow)
    add(o, 245891496, "Długi gmach z żółtej cegły, ul. Młyńska 60", [22.9898458, 53.8414476],
        [[0, 29.9, 1.2, 14.1], [19.3, 23.4, 0.6, 16.1], [29.9, 33.8, 0, 16.4], [33.7, 44.8, 1.0, 17.7]],
        dict(wall=yellow, roof=tile, plinth=red),
        "44.8 x 13 to 17.7 m, eaves 9 m, ridges 14.6 and 16.3 m, two stair towers 4 m wide to 14.4 and 15.4 m.",
        "a long building of yellow brick with dark red brick heads, sills and toothed strips, two narrow stair towers under their own gables, a row of gabled dormers in a red tiled roof and a high red brick plinth. Seen: the whole street front and part of the right gable; the rear and the left gable are estimates.",
        "built in old forms, but the even brick, the windows and the roof look like the 1990s or 2000s.", frame_turn_deg=5)

    # --- 62
    o = _School(h)
    cream, brick, sheet = "#d9cfb2", "#a0503c", "#7a4a3f"
    o.body(0.1, 9.4, 0.6, 13.4, 4.6, plinth_m=0.5)
    o.roof("gable", "perpendicular", (0.1, 9.4, 0.6, 13.4), 4.6, 7.6, 0.35, color=sheet, gable=cream, verge_m=0.3)
    o.block(0.1, 2.6, 4.6, 6.6, 4.5, 6.6, cream, sheet)
    o.block(2.7, 4.8, 0.3, 0.7, 0, 5.4, brick)
    o.j.blocks[-1]["pattern"] = "brick"
    pane(o, "front", 0.3, 3.0, 4.5, 3.9, 5.1, "#5a3526")
    leaf(o, "front", 0.3, 3.7, 1.0, 0.5, 2.6, "#5a3526")
    slope(o, 2.2, 5.2, -1.0, 0.3, 2.9, 3.6, brick, "#8a3f35")
    for t in (2.4, 5.0):
        o.block(t - 0.12, t + 0.12, -0.9, -0.66, 0, 2.95, brick)
    stairs(o, "front", 0.3, 2.6, 4.8, 1.5, 0.5, 3, "#a7a299")
    pane(o, "front", 0.6, 6.2, 8.2, 1.4, 2.9, "#5a3526", panes=3)
    many(o, "left", 0.1, [3.0, 9.6], 1.3, [1.4], 1.4, "#5a3526")
    many(o, "right", 9.4, [3.0, 7.0, 11.0], 1.3, [1.4], 1.4, "#5a3526")
    many(o, "back", 13.4, [2.6, 6.8], 1.4, [1.4], 1.4, "#5a3526")
    pane(o, "back", 13.4, 4.0, 5.4, 4.9, 6.1, "#5a3526")
    stack(o, 6.4, 6.2, 6.6, 8.5, (1.0, 0.6), brick)
    add(o, 245891486, "Kremowy dom z ceglanym wejściem, ul. Młyńska 62", [22.9903056, 53.8412883], [[0.1, 9.4, 0.6, 13.4]],
        dict(wall=cream, roof=sheet, plinth=brick),
        "9.3 x 12.8 m, eaves 4.6 m, ridge 7.6 m square to the street.",
        "a cream house whose gable faces the street, with a brick entrance strip, a small red roof over the door and a tall brick chimney. Seen: only the left part of the front; a big spruce hides the rest, so the right half, the sides and the rear are estimates.",
        "1970s to 1990s by its shape.")

    return E


class _Mansard:
    """The estate of ks. Skorupki and Kościelna 7: arms of cream walls under a brown sheet band, red stair strips, balcony towers under hoods of sheet."""

    def __init__(self, o, kit):
        self.o, self.kit, self.wall, self.sheet, self.red, self.plinth = o, kit, "#e4dfd0", "#6b4a3d", "#a4503f", "#743a36"

    def floors(self, high):
        return [1.2 + 2.75 * k for k in range(round((high - 3.1) / 2.75))]

    def arm(self, t0, t1, d0, d1, high):
        o, band = self.o, high - 1.9
        o.body(t0, t1, d0, d1, band, plinth_m=1.0)
        for k in range(8):
            x = 0.4 - 0.11 * k
            o.block(t0 - x, t1 + x, d0 - x, d1 + x, band - 0.2 + 2.1 * k / 8, band - 0.2 + 2.1 * (k + 1) / 8, self.sheet, "#8b8078")

    def windows(self, side, line, cols, high, width=1.5):
        pane = self.kit[2]
        for at in cols:
            for y in self.floors(high):
                pane(self.o, side, line, at - width / 2, at + width / 2, y + 0.9, y + 2.25, "#6a3a30")

    def stair(self, side, line, at, high):
        """A red strip with the landing windows half a storey off, a pale pier beside it and the entrance under a sheet canopy."""
        o, pane, leaf = self.o, self.kit[2], self.kit[3]
        o.box(side, line, at - 1.4, at + 1.4, -0.02, 0.05, 0.3, high - 2.1, self.red)
        o.box(side, line, at + 1.4, at + 1.75, 0, 0.55, 0, high - 2.1, self.wall)
        for y in self.floors(high)[1:]:
            pane(o, side, line, at - 1.1, at + 1.1, y + 0.2, y + 1.2, "#6a3a30", panes=3, out=0.1)
        leaf(o, side, line, at, 1.5, 0.3, 2.4, "#4b2a25", "#6a3a30", steps=1)
        for k in range(4):
            o.box(side, line, at - 1.6, at + 1.4, 0, 1.5 - 0.28 * k, 2.6 + 0.2 * k, 2.8 + 0.2 * k, self.sheet)

    def tower(self, side, line, at, high, half=1.6):
        """Balconies one above the other between two pale piers, under a hood of brown sheet."""
        o, pane = self.o, self.kit[2]
        band = high - 1.9
        for s in (-1, 1):
            x = at + s * (half + 0.12)
            o.box(side, line, x - 0.15, x + 0.15, 0, 0.35, 0, band, self.wall)
            o.box(side, line, x - 0.15, x + 0.15, 1.1, 1.35, 0.6, band, self.wall)
        for y in self.floors(high):
            pane(o, side, line, at - 1.1, at + 1.1, y + 0.1, y + 2.25, "#7a3f34", panes=3)
            o.box(side, line, at - half, at + half, 0, 1.3, y - 0.18, y, "#b9b1a4")
            o.rail(side, line, at - half, at + half, 1.22, y, "#3f3a38", 0.95, 0.5)
            for s in (-1, 1):
                for up in (0.48, 0.95):
                    o.box(side, line, at + s * half - 0.03, at + s * half + 0.03, 0.3, 1.2, y + up - 0.05, y + up, "#3f3a38")
        for k in range(8):
            x = 0.13 * k
            o.box(side, line, at - half - 0.45 + x, at + half + 0.45 - x, -0.6, 1.65 - 0.13 * k, band - 0.2 + 2.4 * k / 8, band - 0.2 + 2.4 * (k + 1) / 8, self.sheet)

    def colors(self):
        return dict(wall=self.wall, roof="#8b8078", plinth=self.plinth)


def _koscielna(h):
    """Ul. Kościelna from ul. Mickiewicza to ks. Skorupki. Numbers 4 and the main part of 32 are in townhouses.py. Shop signs are left out on purpose."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt = kit = _kit(h, "ul. Kościelna, Augustów")
    unseen = " The rear and the side walls that the street does not show are estimates."
    white, brown = "#f0efeb", "#6a4634"

    def climber(o, side, line, a, b, top, n):
        """A climber: many small uneven lumps of leaves, thinning out upwards."""
        for k in range(n):
            t, y = a + (k * 0.618 % 1) * (b - a), (k * 0.7549 % 1) ** 1.4 * (top - 0.4)
            o.box(side, line, max(a, t - 0.3), min(b, t + 0.3), 0, 0.12 + 0.05 * (k % 4), y, y + 0.42, ("#4c6737", "#5f7d45", "#587640")[k % 3])

    # --- 2
    o = _School(h)
    wall, blue = "#eceae6", "#2f6fb8"
    o.body(0.3, 12.3, 0, 12.7, 7.9, plinth_m=0.8)
    o.roof("gable", "parallel", (0.3, 12.3, 0, 12.7), 7.95, 11.8, 0.4, color="#7a4038", gable=wall, verge_m=[0.05, 0.3])
    o.box("front", 0, 0.3, 12.3, 0, 0.12, 7.6, 7.85, blue)
    leaf(o, "front", 0, 1.8, 0.85, 0.5, 2.7, "#6d7f92", steps=3)
    pane(o, "front", 0, 3.0, 4.4, 1.1, 2.9, casing=blue, wide=0.1)
    pane(o, "front", 0, 5.5, 9.8, 0.9, 2.95, "#e8e6e0", panes=3)
    leaf(o, "front", 0, 11.2, 1.5, 0.5, 2.8, "#4a555b", steps=3)
    many(o, "front", 0, [2.4, 4.8, 7.6], 1.3, [5.2], 1.5, casing=blue, wide=0.12)
    leaf(o, "front", 0, 10.7, 0.9, 4.45, 6.6, "#4a555b")
    balcony(o, "front", 0, 0.9, 12.1, 1.1, 4.4, "#5f6f80", "#8f8f8c")
    many(o, "right", 12.3, [2.0, 4.7, 8.0, 11.0], 1.1, [4.95], 1.6, casing=blue, wide=0.14)
    many(o, "right", 12.3, [4.7, 7.9], 1.0, [8.1], 1.2, casing=blue, wide=0.12)
    many(o, "right", 12.3, [2.2, 10.8], 0.5, [8.0], 0.5, casing=blue, wide=0.08, panes=1)
    o.block(12.3, 15.0, 0.8, 11.8, -0.5, 0.8, "#8f5548")
    o.j.blocks[-1]["pattern"] = "brick"
    lean(o, "right", 12.3, 15.0, 0.8, 11.8, 3.9, 3.3, "#4d6f93", 0.1)
    for d in (1.0, 4.5, 8.0, 11.6):
        o.block(14.8, 14.95, d - 0.07, d + 0.07, 0.8, 3.35, blue)
    for a, b in ((1.0, 4.5), (4.5, 8.0), (8.0, 11.6)):
        o.rail("right", 12.3, a, b, 2.58, 0.8, "#f2f1ec", 0.9, 0.17)
    many(o, "right", 12.3, [3.0, 6.2, 9.4], 1.4, [1.2], 1.7, casing=blue, wide=0.1)
    many(o, "back", 12.7, [2.2, 5.2, 8.6, 11.0], 1.2, [1.2, 5.0], 1.5)
    stack(o, 6.3, 7.3, 11.0, 12.8, (1.2, 0.5), "#a5553f")
    add(o, 244877277, "Biały dom z niebieskimi ramami, ul. Kościelna 2", [22.9809067, 53.8434607], [[0.3, 12.3, 0, 12.7]],
        dict(wall=wall, roof="#7a4038", plinth=blue),
        "12 x 12.7 m, eaves 8 m, ridge 11.8 m along the street, joined to number 4 on the left.",
        "a white two-storey house with bright blue casings, plinth and posts, a balcony along nearly the whole upper front and a terrace under a lean-to roof beside the right gable. Seen: the front and the right gable. A chestnut hides the middle of the balcony, the upper windows behind it are estimates." + unseen,
        "1920s to 1960s core, altered later.")

    # --- 4A
    o = _School(h)
    brick, tile = "#b0583f", "#3d4043"
    o.body(0, 11.2, 0, 12.2, 7.5, plinth_m=0.7, pattern="brick")
    o.body(0, 11.2, 12.1, 15.7, 8.95, plinth_m=0.7)
    o.roof("gable", "parallel", (0, 11.2, 0, 14.4), 7.6, 11.8, 0.3, color=tile, gable=brick, verge_m=0.05)
    for a, b, x in ((0.7, 3.9, 2.3), (6.6, 10.1, 8.35)):
        _gablet(o, a, b, 0, 4.5, 7.4, 8.8, 9.75, brick, tile, 0.2, pattern="brick")
        pane(o, "front", 0, x - 0.65, x + 0.65, 7.95, 8.85, brown)
    for a, b in ((1.1, 3.5), (4.7, 6.6), (7.6, 9.95)):
        pane(o, "front", 0, a, b, 4.9, 6.2, brown, panes=3)
        o.box("front", 0, a - 0.1, b + 0.1, 0, 0.1, 6.25, 6.45, "#8a4231")
    for a, b in ((1.0, 3.5), (7.8, 10.3)):
        pane(o, "front", 0, a, b, 1.6, 3.35, brown, panes=3)
    o.box("front", 0, 4.7, 6.8, 0, 0.03, 1.15, 3.8, "#3c2d28")                          # the deep entrance, shown as a dark opening with the door in it
    leaf(o, "front", 0, 5.75, 1.1, 1.15, 3.3, "#6b4a35", brown)
    stairs(o, "front", 0, 4.6, 6.9, 1.6, 1.15, 6, "#a9a49b")
    o.box("front", 0, 0, 11.2, 0, 0.08, 4.15, 4.35, "#8a4231")
    many(o, "back", 15.7, [2.0, 5.6, 9.2], 1.4, [1.6, 4.9], 1.4, brown)
    stack(o, 5.6, 6.6, 11.2, 12.9, (1.4, 0.6), brick)
    add(o, 244877275, "Ceglany dom z dwoma szczytami, ul. Kościelna 4A", [22.9806662, 53.8432647], [[0, 11.2, 0, 12.2], [0, 11.2, 12.1, 15.7]],
        dict(wall=brick, roof=tile, plinth="#4a3f3b"),
        "11.2 x 15.7 m, eaves 7.6 m, ridge 11.8 m along the street, a flat rear part 9 m high.",
        "a red-brown brick house with two brick gables flush with the front, brown three-part windows, a deep entrance up six steps in the middle and a graphite tiled roof. Seen: the whole front." + unseen,
        "1990s to 2000s by its forms.")

    # --- 5
    o = _School(h)
    brick, shingle = "#9c5040", "#6f675c"
    o.body(0, 7.8, 0, 21.4, 3.5, plinth_m=0.2, pattern="brick")
    o.body(7.7, 19.7, 6, 16.2, 3.4, plinth_m=0.2, pattern="brick")
    o.body(13.6, 19.7, 5, 6.1, 3.4, plinth_m=0.2, pattern="brick")
    o.roof("gable", "perpendicular", (0, 7.8, 0, 13.0), 3.55, 6.1, 0.4, color=shingle, gable=brick, verge_m=[0.4, 0.0])
    o.roof("gable", "perpendicular", (0, 7.8, 12.0, 21.4), 4.6, 7.4, 0.4, color=shingle, gable="#e8e5dc", verge_m=0.3)
    o.block(0, 7.8, 12.0, 21.4, 3.3, 4.5, brick)
    o.roof("gable", "parallel", (0.5, 19.7, 6, 16.2), 3.5, 7.2, 0.4, color=shingle, gable="#e8e5dc", verge_m=0.35)
    o.roof("gable", "perpendicular", (12.9, 19.7, 5, 10.0), 3.5, 5.75, 0.35, color=shingle, gable="#eceae4", verge_m=[0.35, 0.0])
    _gablet(o, 11.4, 14.4, 4.1, 7.0, 2.6, 2.95, 4.35, brick, shingle, 0.2)               # the small entrance gable on two columns
    _gablet(o, 17.1, 20.3, 4.4, 7.0, 2.5, 2.8, 4.2, "#eceae4", shingle, 0.2)
    for t in (11.6, 14.2, 17.4, 20.0):
        _pillar(o, t, 4.4, 0.13, 0, 2.7, white)
    _arched(o, "front", 5.0, 12.2, 13.6, 0.2, 2.6, white, rise=0.6, bars=1)
    _arched(o, "front", 5.0, 18.1, 19.5, 0.7, 2.5, white, rise=0.6)
    _arched(o, "front", 6.0, 8.6, 10.0, 0.7, 2.5, white, rise=0.6)
    o.shape("front", 0, [(1.4, 0.2), (1.4, 1.9), (2.2, 2.6), (3.9, 2.95), (5.6, 2.6), (6.4, 1.9), (6.4, 0.2)], white, out=0.05)
    o.shape("front", 0, [(1.7, 0.2), (1.7, 1.8), (2.4, 2.4), (3.9, 2.7), (5.4, 2.4), (6.1, 1.8), (6.1, 0.2)], "#3f474b", out=0.07)
    for t in (1.5, 6.3):
        _pillar(o, t, -0.2, 0.14, 0, 2.5, white)
    many(o, "right", 19.7, [8.5, 12.8], 1.5, [1.0], 1.4)
    many(o, "left", 0, [4.0, 9.5, 15.0, 19.0], 1.5, [1.0], 1.4)
    many(o, "back", 16.2, [10.5, 15.5], 1.8, [0.9], 1.5)
    stack(o, 10.5, 11.5, 6.8, 8.1, (1.0, 0.6), brick)
    add(o, 244878100, "Ceglany dom parterowy z kolumnami, ul. Kościelna 5", [22.9786277, 53.8415414], [[0, 7.8, 0, 21.4], [7.7, 19.7, 6, 16.2], [13.6, 19.7, 5, 6.1]],
        dict(wall=brick, roof=shingle, plinth="#7c4436"),
        "19.7 x 21.4 m over all, one storey, eaves 3.5 m, ridges 6.1 to 7.4 m.",
        "a sprawling one-storey house in the American manner: red brick, grey-brown shingles, many gables, white columns and round-headed windows. Seen: the front through a spruce, which half hides the arched portal of the left wing." + unseen,
        "1990s to 2010 by its style.")

    # --- 6
    o = _School(h)
    lilac, pale, slate = "#cfd2e0", "#ecebe8", "#4f545c"
    o.body(0.1, 22.4, 0, 12.6, 8.3, plinth_m=1.05)
    o.roof("hip", "parallel", (0.1, 22.4, 0, 12.6), 8.4, 12.8, 0.4, color=slate)
    for a, b in ((0.1, 4.4), (18.1, 22.4)):
        o.field("front", a, b, 1.05, 8.1, pale)
    o.box("front", 0, 0.1, 22.4, 0, 0.2, 8.15, 8.4, pale)
    o.box("front", 0, 0.1, 22.4, 0, 0.06, 1.0, 1.1, "#8e90a0")
    many(o, "front", 0, [2.6, 6.1, 10.1, 12.3, 16.3, 19.8], 1.45, [2.6], 1.7)
    many(o, "front", 0, [6.1, 10.1, 12.3, 16.3], 1.45, [5.8], 1.55)
    for t in (2.6, 19.8):
        leaf(o, "front", 0, t, 1.4, 5.15, 7.35, "#4a555b")
        balcony(o, "front", 0, t - 1.3, t + 1.3, 1.0, 5.1, "#4a4e52", pale)
        o.box("front", 0, t - 1.3, t + 1.3, 0, 0.9, 7.6, 7.75, slate)
    for side, line, sign, cols in (("front", 0, 1, (4.7, 7.9, 14.5, 17.5)), ("back", 12.6, -1, (4.7, 7.9, 14.5, 17.5))):
        for t in cols:
            near, far = line + sign * 1.2, line + sign * 4.4
            o.block(t - 0.95, t + 0.95, *sorted((near, far)), 8.8, 11.05, "#565b62", slate)
            o.block(t - 1.05, t + 1.05, *sorted((near - sign * 0.15, far)), 11.05, 11.2, slate)
            o.box(side, near, t - 0.8, t + 0.8, 0, 0.04, 9.3, 11.0, white)
            pane(o, side, near, t - 0.6, t + 0.6, 9.5, 10.8)
    many(o, "left", 0.1, [3.6, 9.0], 1.3, [2.6, 5.8], 1.6)
    many(o, "right", 22.4, [3.6, 9.0], 1.3, [2.6, 5.8], 1.6)
    many(o, "back", 12.6, [2.6, 6.1, 12.3, 16.3, 19.8], 1.45, [2.6, 5.8], 1.55)
    leaf(o, "back", 12.6, 9.3, 1.4, 0.4, 2.6, "#6a5a50", steps=2)
    o.block(9.4, 11.0, 8.0, 11.4, 9.0, 12.0, pale, slate)
    for t, d in ((11.0, 4.0), (5.6, 7.4), (16.8, 7.4)):
        stack(o, t, d, 10.6, 13.0, (1.1, 0.5), "#e6e4df")
    add(o, 244829136, "Długa kamienica z lukarnami, ul. Kościelna 6", [22.9804022, 53.8430496], [[0.1, 22.4, 0, 12.6]],
        dict(wall=lilac, roof=slate, plinth="#8d8f9c"),
        "22.3 x 12.6 m, two storeys, eaves 8.4 m, ridge 12.8 m.",
        "a long two-storey block of flats in pale lilac with white end fields, white cornice, a steep slate-grey hipped roof with four flat-topped dormers and white chimneys. Seen: the front and the left end. The right balcony is taken as the mirror image of the left one." + unseen,
        "1990s to 2000s by its forms; the body may be older.")

    # --- 7
    o = _School(h)
    m = _Mansard(o, kit)
    m.arm(22.6, 33.0, 0.0, 42.4, 14.2)
    m.arm(0.2, 26.8, 42.3, 52.3, 14.2)
    for d in (5.0, 13.5, 18.0, 26.5, 31.0, 38.5):
        m.tower("right", 33.0, d, 14.2)
    m.windows("right", 33.0, [8.4, 22.3, 34.8], 14.2)
    for t in (3.6, 9.4, 17.6, 23.4):
        m.tower("back", 52.3, t, 14.2)
    m.windows("back", 52.3, [12.4, 14.8], 14.2)
    for d in (9.0, 29.0):
        m.stair("left", 22.6, d, 14.2)
    m.windows("left", 22.6, [2.6, 5.6, 12.6, 16.0, 19.4, 22.6, 25.4, 32.6, 36.0, 39.2], 14.2)
    m.stair("front", 42.3, 11.0, 14.2)
    m.windows("front", 42.3, [2.4, 5.0, 7.6, 14.6, 17.4, 20.0], 14.2)
    add(o, 244878103, "Blok na osiedlu, ul. Kościelna 7", [22.9786147, 53.8415302], [[22.6, 33.0, 0.0, 42.4], [0.2, 26.8, 42.3, 52.3]], m.colors(),
        "two arms, 10.4 x 42.4 m and 26.6 x 10 m, 14.2 m high, four storeys with a sheet band on top.",
        "an L-shaped block behind the school playground: cream walls, a brown sheet band that rises over the balcony towers, balconies between pale piers on the outer sides, red stair strips with sheet canopies in the courtyard. Seen: the outer south side from ul. Kościelna, the rear side from the estate road and the court in a picture of 2019. The order of windows and balconies is only near the truth.",
        "1990s by its forms.", base=0.0)

    # --- 10
    o = _School(h)
    wall, yellow, grey, dark = "#eeedea", "#e3d6a8", "#9a9c9e", "#55585c"
    o.body(1.2, 4.5, 0.2, 10, 9.0, plinth_m=0.3)
    o.body(4.4, 11.1, 1.4, 10, 9.0, plinth_m=0.3)
    o.body(11.0, 17.0, 0.2, 10, 9.0, plinth_m=0.3)
    o.body(16.9, 18.4, 3.9, 10, 9.0, plinth_m=0.3)
    o.body(1.4, 3.3, 9.9, 23.4, 2.9, plinth_m=0.3)
    o.body(1.4, 19.9, 23.2, 32.2, 8.9, plinth_m=0.3)
    for d0, d1, y0, y1 in ((0.0, 5.1, 9.2, 10.05), (10.2, 5.1, 9.2, 10.05), (23.0, 27.7, 9.1, 9.7), (32.4, 27.7, 9.1, 9.7)):
        slope(o, 1.0, 18.6 if d0 < 11 else 20.1, d0, d1, y0, y1, wall, "#4a4d50", floor=8.8)
    o.field("front", 4.5, 11.0, 3.2, 8.7, yellow, start=1.2)
    o.box("front", 1.4, 4.5, 11.0, 0, 0.04, 0.3, 3.1, dark)
    for y in (4.9, 7.9):
        o.box("front", 1.4, 4.5, 11.0, 0, 0.05, y, y + 0.1, grey)
    for a, b in ((6.7, 8.1), (9.3, 10.9)):
        pane(o, "front", 1.4, a, b, 0.2, 2.6, "#3c4043", out=0.1)
    for y in (3.35, 6.4):
        o.block(4.45, 11.05, 0.1, 1.5, y - 0.2, y, "#d8d6d1")
        o.block(4.45, 11.05, 0.12, 0.2, y, y + 1.0, grey)
        for a, b in ((5.2, 6.6), (8.2, 10.4)):
            pane(o, "front", 1.4, a, b, y + 0.05, y + 2.25, dark, panes=3 if b > 8 else 2)
    for t in (13.45, 15.35):
        for low, high in ((1.0, 2.5), (4.5, 5.9), (7.2, 8.4)):
            pane(o, "front", 0.2, t - 0.6, t + 0.6, low, high, dark, casing=grey, wide=0.12)
    o.box("front", 0.2, 12.5, 16.3, 0, 0.04, 6.05, 7.05, grey)
    for y in (3.35, 6.4):
        o.block(17.0, 18.4, 1.0, 3.95, y - 0.2, y, "#d8d6d1")
        o.block(17.0, 18.35, 1.02, 1.1, y, y + 1.0, grey)
        o.block(18.27, 18.35, 1.1, 3.9, y, y + 1.0, grey)
        leaf(o, "front", 3.9, 17.7, 0.8, y, y + 2.1, "#4a555b", dark)
    o.field("right", 4.6, 9.6, 5.4, 6.9, grey)
    o.text("right", 18.4, 7.1, 5.85, 0.55, "KOŚCIELNA 10", white, out=0.05)
    many(o, "left", 1.2, [3.0, 6.8], 1.2, [1.0, 4.5, 7.2], 1.3, dark)
    many(o, "back", 10, [6.0, 9.5, 13.5, 16.5], 1.4, [4.5, 7.0], 1.3, dark)
    for t in (4.4, 8.0, 12.6, 16.6):
        many(o, "front", 23.2, [t], 1.4, [1.0, 4.2, 7.0], 1.3, dark)
        many(o, "back", 32.2, [t], 1.6, [1.0, 4.2, 7.0], 1.3, dark)
    add(o, 1085184676, "Nowy trzypiętrowy budynek, ul. Kościelna 10", [22.9794405, 53.8422448],
        [[1.2, 4.5, 0.2, 10], [4.4, 11.1, 1.4, 10], [11.0, 17.0, 0.2, 10], [16.9, 18.4, 3.9, 10], [1.4, 3.3, 9.9, 23.4], [1.4, 19.9, 23.2, 32.2]],
        dict(wall=wall, roof="#4a4d50", plinth=dark),
        "two blocks 17.2 x 9.8 m and 18.5 x 9 m, three storeys, 9.2 m to the eaves, 10 m to the top, joined by a low link.",
        "a new white block of flats with a recessed pale yellow field of balconies, grey window surrounds and a corner of open balconies; the address KOŚCIELNA 10 stands on the right end wall. Seen: the front and the right end of the front block. The rear block and the link are known from the survey only, their windows are estimates.",
        "2010s by its forms; the source number of the outline is recent as well.")

    # --- 12
    o = _School(h)
    brick, tile = "#b0543f", "#7c4434"
    o.body(0, 5.75, 0, 14, 8.5, plinth_m=0.4, pattern="brick")
    o.body(5.7, 8.45, 2.7, 14, 8.5, plinth_m=0.4, pattern="brick")
    o.body(8.4, 14, 0, 14, 8.5, plinth_m=0.4, pattern="brick")
    o.roof("gable", "parallel", (0, 14, 0, 14), 8.6, 13.4, 0.35, color=tile, gable=brick, verge_m=0.15)
    _gablet(o, 4.6, 9.5, 2.0, 7.0, 8.4, 8.9, 11.5, brick, tile, 0.2, pattern="brick")
    o.block(5.7, 8.45, 2.0, 2.8, 8.0, 8.5, brick)
    for y in (3.3, 5.7):
        o.box("front", 2.7, 5.7, 8.4, 0, 0.06, y - 0.15, y + 0.15, white)
    o.box("front", 2.7, 5.95, 8.15, 0, 0.05, 0.1, 2.7, "#332b28")                        # the passage, shown as a dark opening
    for t in (6.45, 7.65):
        pane(o, "front", 2.7, t - 0.5, t + 0.5, 4.0, 5.3, brown)
        pane(o, "front", 2.7, t - 0.5, t + 0.5, 6.3, 7.6, brown)
    pane(o, "front", 2.0, 6.7, 7.4, 9.5, 10.2, brown)
    for a, b in ((1.2, 2.1), (4.0, 4.6), (9.7, 10.8), (12.0, 12.9)):
        pane(o, "front", 0, a, b, 5.3, 6.7, brown)
        pane(o, "front", 0, a, b, 1.6, 3.0, brown)
    for t, p in ((2.9, 0.686), (11.0, 0.686)):
        skylight(o, "front", 0, t, 2.6, 3.8, 8.6, p)
    for t in (1.9, 4.9, 8.6, 11.7):
        stack(o, t, 6.8, 12.2, 14.3, (0.9, 0.6), brick)
    for a, b, side in ((-1.2, 0.05, -1), (13.95, 15.2, 1)):
        o.block(a, b, 1.5, 8.0, -0.5, 4.5, brick)
        o.j.blocks[-1]["pattern"] = "brick"
        tilt(o, a if side < 0 else b, 0.1 if side < 0 else 13.9, 1.3, 8.2, 4.6, 5.7, brick, "#9a4636", 4.4)
    many(o, "left", 0, [10.0, 12.0], 1.2, [1.6, 5.2], 1.4, brown)
    many(o, "right", 14, [10.0, 12.0], 1.2, [1.6, 5.2], 1.4, brown)
    many(o, "back", 14, [2.0, 5.2, 8.8, 12.0], 1.4, [1.6, 5.2], 1.4, brown)
    climber(o, "front", 0, 0.1, 5.4, 3.6, 70)
    climber(o, "front", 0, 11.2, 13.9, 2.2, 22)
    add(o, 244877272, "Ceglany bliźniak z przejazdem, ul. Kościelna 12", [22.9791639, 53.8420053], [[0, 5.75, 0, 14], [5.7, 8.45, 2.7, 14], [8.4, 14, 0, 14]],
        dict(wall=brick, roof=tile, plinth="#6f3a2e"),
        "14 x 14 m, eaves 8.6 m, ridge 13.4 m along the street, a recess 2.7 m wide and deep in the middle.",
        "a tall symmetrical twin house of red brick under a red-brown tiled roof, the two halves joined by a recessed middle with a passage below and a gable above, four brick chimneys, climbers on the lower walls. Seen: the front from the first floor up; the ground floor windows behind thuja trees are estimates." + unseen,
        "1980s to 1990s by its forms.")

    # --- 16
    o = _School(h)
    ivy, stone = "#54713c", "#a39a8b"
    for t0, t1, d0, d1, high in ((0, 8.3, 7.0, 7.6, 1.2), (6.0, 9.0, 7.5, 10.7, 2.3), (1.4, 6.1, 10.0, 10.7, 2.2), (7.7, 8.3, 1.6, 7.6, 2.3), (0.0, 0.5, 1.6, 7.6, 0.9)):
        o.body(t0, t1, d0, d1, high, plinth_m=0.2)
    for k, (t, d, high, r) in enumerate(((8.2, 2.2, 2.6, 0.8), (8.6, 4.6, 2.4, 0.7), (8.3, 8.2, 2.9, 1.1), (7.0, 10.2, 3.0, 0.9), (4.4, 10.4, 2.6, 0.9), (2.2, 10.5, 2.5, 0.8), (6.4, 8.0, 2.4, 0.8), (3.6, 7.2, 1.5, 0.7), (0.2, 5.4, 1.2, 0.6))):
        for j in range(3):
            o.block(t - r + 0.22 * j, t + r - 0.22 * j, d - r * 0.8 + 0.18 * j, d + r * 0.8 - 0.18 * j, 0.0, high - 0.5 * (2 - j), ("#4c6737", ivy, "#5f7d45")[(k + j) % 3])
    stack(o, 4.6, 5.0, 0.0, 4.6, (0.55, 0.55), "#a5573f")
    o.block(4.0, 5.2, 4.4, 7.6, 0.0, 0.8, ivy)
    add(o, 244877281, "Ruina domu w zaroślach, ul. Kościelna 16", [22.9787137, 53.8416155],
        [[0, 8.3, 7.0, 7.6], [6.0, 9.0, 7.5, 10.7], [1.4, 6.1, 10.0, 10.7], [7.7, 8.3, 1.6, 7.6], [0.0, 0.5, 1.6, 7.6]],
        dict(wall=stone, roof=ivy, plinth="#7e776b"),
        "walls up to 2 or 3 m high, no roof, most of the 9 x 10.7 m outline is open in the survey.",
        "the remains of a small house wholly covered by climbers, with one slim brick chimney standing. Seen: from the street as a green mass; the plan of the walls is an estimate from the survey.",
        "nothing left to judge it by; a house on the old building line.", base=0.0)

    # --- 18
    o = _School(h)
    wall, frame, field = "#e6e5e2", "#3a3e42", "#8f9296"
    o.body(0, 11.6, 0, 10.2, 10.7, plinth_m=0.2)
    o.body(11.5, 13.6, 2.0, 10.2, 10.7, plinth_m=0.2)
    o.body(4.6, 13.6, 10.1, 26.4, 10.4, plinth_m=0.2)
    for k in range(6):                                                                  # the cut corner
        o.block(11.5, 11.6 + 0.333 * (k + 1), 0.333 * k, 0.333 * (k + 1) + 0.02, 0, 10.7, wall, "#85878a")
    o.block(5, 9, 1, 9, 10.5, 12.9, field, "#6d6f72")
    o.block(4.8, 9.2, 0.8, 9.2, 12.85, 13.05, frame)
    for a, b in ((2.1, 3.9), (4.6, 5.6), (8.3, 9.2)):
        pane(o, "front", 0, a, b, 7.1, 9.3, frame, panes=1 if b - a < 1.2 else 2)
        o.box("front", 0, a, b, 0, 0.04, 9.3, 10.25, field)
    for a, b in ((1.7, 2.9), (5.7, 7.4), (9.4, 11.1)):
        pane(o, "front", 0, a, b, 3.65, 6.3, frame, panes=1 if b - a < 1.3 else 2)
        o.box("front", 0, a, b, 0, 0.04, 6.3, 7.1, field)
    o.box("front", 0, 0.2, 3.4, 0, 0.04, 0, 2.6, "#2c2f32")                               # the passage to the yard
    for a, b in ((4.6, 7.7), (8.5, 11.3)):
        pane(o, "front", 0, a, b, 0.05, 2.75, frame, panes=3)
    for d in (4.0, 7.0, 11.5, 14.5, 18.0, 21.0, 24.0):
        pane(o, "right", 13.6, d, d + 0.8, 3.7, 6.2, frame, panes=1)
        pane(o, "right", 13.6, d + 0.4, d + 1.2, 7.1, 9.3, frame, panes=1)
    o.box("right", 13.6, 3.0, 26.0, 0, 0.04, 0.1, 2.8, "#55585b")
    many(o, "left", 0, [3.0, 7.0], 1.0, [3.7, 7.1], 2.1, frame, panes=1)
    many(o, "left", 4.6, [13.0, 17.5, 22.0], 1.2, [3.7, 7.1], 2.1, frame, panes=1)
    many(o, "back", 26.4, [6.8, 11.2], 1.6, [3.7, 7.1], 2.1, frame)
    add(o, 244877278, "Nowy biały budynek o ściętym narożniku, ul. Kościelna 18", [22.9785359, 53.8414621],
        [[0, 11.6, 0, 10.2], [11.5, 13.6, 2.0, 10.2], [4.6, 13.6, 10.1, 26.4]],
        dict(wall=wall, roof="#85878a", plinth="#77797c"),
        "13.6 x 26.4 m, three storeys, parapet 10.5 to 11 m, a roof room up to 13 m.",
        "a new flat-roofed building of white concrete: dark window frames scattered over the upper floors with grey fields above them, glazed shops below, a passage on the left and a cut right corner. Seen: the front and the right side. The ground floor of the right side stands further in, here only its dark colour is shown. Shop boards are left out." + unseen,
        "2010s by its forms.")

    # --- 20
    o = _School(h)
    wood, tile = "#6d3526", "#5f3f33"
    o.body(0, 9.1, 1.5, 10.6, 3.9, plinth_m=0.5, pattern="timber")
    o.body(4.6, 9.1, 10.5, 12.9, 2.8, plinth_m=0.3, pattern="timber")
    o.body(3.1, 6.9, 0, 1.6, 2.85, plinth_m=0.5, pattern="timber")
    o.roof("gable", "parallel", (0, 9.1, 1.5, 10.6), 3.95, 7.5, 0.4, color=tile, gable=wood, verge_m=0.35, pattern="timber_upright")
    _gablet(o, 3.2, 6.8, 1.55, 6.0, 3.8, 5.6, 7.1, wood, tile, 0.4, pattern="timber_upright")
    leaf(o, "front", 1.55, 4.5, 0.95, 3.05, 5.2, "#4a555b")
    pane(o, "front", 1.55, 5.3, 6.2, 3.9, 5.2)
    o.block(3.0, 7.0, -0.1, 1.5, 2.85, 3.02, "#4a2a20")
    o.rail("front", 0, 3.1, 6.9, -0.05, 3.02, "#3a3432", 1.0, 0.16)
    pane(o, "front", 0, 4.4, 6.0, 1.1, 2.4, panes=3)
    lean(o, "front", 1.5, 0.1, -0.1, 3.1, 3.5, 2.6, tile, 0.15)
    for t in (0.1, 1.5):
        o.block(t - 0.07, t + 0.07, 0.15, 0.29, 0, 2.6, "#4a2a20")
    o.rail("front", 0.2, 0.1, 1.5, 0, 0.4, "#4a2a20", 0.9, 0.14)
    leaf(o, "front", 1.5, 2.2, 0.9, 0.4, 2.35, "#8a5a3c", steps=2)
    pane(o, "front", 1.5, 7.1, 7.8, 1.3, 2.4)
    many(o, "left", 0, [4.0, 8.0], 1.0, [1.2], 1.3)
    pane(o, "left", 0, 5.5, 6.6, 4.7, 5.9)
    many(o, "right", 9.1, [4.0, 8.0], 1.0, [1.2], 1.3)
    pane(o, "right", 9.1, 5.5, 6.6, 4.7, 5.9)
    many(o, "back", 10.6, [1.2, 3.2], 1.0, [1.2], 1.3)
    lean(o, "back", 10.6, 12.9, 4.6, 9.1, 3.7, 2.85, tile, 0.2)
    stack(o, 7.5, 6.0, 6.7, 8.4, (0.6, 0.6), "#a5573f")
    add(o, 244877273, "Drewniany dom z gankiem, ul. Kościelna 20", [22.9784330, 53.8413733], [[0, 9.1, 1.5, 10.6], [4.6, 9.1, 10.5, 12.9], [3.1, 6.9, 0, 1.6]],
        dict(wall=wood, roof=tile, plinth="#8a8378"),
        "9.1 x 9.1 m with a bay in front and a low rear part, eaves 4 m, ridge 7.5 m along the street.",
        "a dark red-brown wooden house with a brown tiled roof, a bay with a balcony on it under a big gabled dormer, an open porch on the left and a brick chimney. Seen: the whole front." + unseen,
        "pre-1940 core plausible (a log house on the old line), dormer and roof renewed.")

    # --- 22
    o = _School(h)
    ivy, rust = "#587640", "#7a5140"
    o.body(0, 9.0, 0, 6.8, 3.5, plinth_m=0.2)
    o.roof("gable", "parallel", (0, 9.0, 0, 6.8), 3.55, 6.0, 0.3, color=ivy, gable=ivy, verge_m=0.25)
    for k in range(30):                                                                # leaves in uneven lumps on walls and slopes
        t = 0.3 + (k * 3.7) % 8.4
        y = 0.3 + (k * 1.9) % 2.9
        o.box("front", 0, t - 0.5, t + 0.5, 0, 0.14 + 0.05 * (k % 4), y, y + 0.7, ("#4c6737", "#5f7d45", "#6c8a4c")[k % 3])
    for k in range(18):
        t, d = 0.5 + (k * 2.9) % 8.0, 0.4 + (k * 1.3) % 2.3
        o.block(t - 0.5, t + 0.5, d - 0.3, d + 0.3, 3.5, 3.65 + 0.735 * d + 0.06 * (k % 3), ("#4c6737", "#5f7d45", "#6c8a4c")[k % 3])
    o.block(0.8, 8.2, 3.0, 3.8, 5.6, 6.05, rust, rust)
    for t in (1.0, 8.0):
        o.block(t - 0.4, t + 0.4, 3.0, 3.8, 5.4, 7.1, "#4c6737", "#5f7d45")
    add(o, 244877266, "Stary domek pod pnączem, ul. Kościelna 22", [22.9783173, 53.8412735], [[0, 9.0, 0, 6.8]],
        dict(wall=ivy, roof=rust, plinth="#4c6737"),
        "9 x 6.8 m, eaves 3.6 m, ridge 6 m along the street.",
        "a small empty cottage wholly covered by climbers, only a strip of rusty roof shows at the ridge; two chimneys are green as well. Seen: the front; no window or door can be seen, so none is shown.",
        "pre-1940 looks plausible by size and shape.")

    # --- 24
    o = _School(h)
    wall, tile = "#eceae5", "#7a4f42"
    o.body(0, 6.9, 0, 13.8, 4.2, plinth_m=0.6)
    o.body(6.8, 8.7, 1.8, 13.8, 4.2, plinth_m=0.6)
    o.roof("gable", "perpendicular", (0, 8.9, 0, 13.8), 4.3, 7.8, 0.35, color=tile, gable=wall, verge_m=0.3)
    o.roof("gable", "parallel", (0, 8.9, 1.2, 5.0), 5.0, 7.0, 0.2, color=tile, gable=wall, verge_m=0.1)
    o.block(0, 8.85, 1.3, 4.9, 4.2, 5.0, wall)
    o.block(6.8, 8.8, 0, 1.9, 2.7, 4.2, wall)
    o.block(8.45, 8.75, 0, 0.3, 0, 2.8, wall)
    leaf(o, "front", 1.8, 7.8, 0.95, 0.6, 2.6, "#6a4634", brown)
    stairs(o, "front", 1.8, 7.0, 8.45, 2.0, 0.6, 3, "#a9a49b")
    pane(o, "front", 0, 2.5, 3.8, 1.2, 2.6, brown)
    pane(o, "front", 0, 5.0, 6.3, 1.2, 2.6, brown)
    pane(o, "front", 0, 2.7, 3.3, 4.2, 5.4, brown, panes=1)
    leaf(o, "front", 0, 4.85, 0.9, 3.15, 5.3, "#4a555b", brown)
    pane(o, "front", 0, 5.35, 5.95, 4.0, 5.3, brown, panes=1)
    balcony(o, "front", 0, 2.4, 6.7, 1.0, 3.1, "#5a3a2c", "#b9b5ac")
    many(o, "left", 0, [3.0, 8.0, 11.5], 1.2, [1.2], 1.4, brown)
    many(o, "right", 8.7, [7.5, 11.5], 1.2, [1.2], 1.4, brown)
    many(o, "back", 13.8, [2.6, 6.2], 1.3, [1.2, 4.3], 1.3, brown)
    stack(o, 4.6, 8.5, 7.3, 8.8, (1.0, 0.5), wall)
    add(o, 244877264, "Biały dom z balkonem, ul. Kościelna 24", [22.9781697, 53.8411445], [[0, 6.9, 0, 13.8], [6.8, 8.7, 1.8, 13.8]],
        dict(wall=wall, roof=tile, plinth="#8a4b3c"),
        "8.7 x 13.8 m, gable to the street, eaves 4.3 m, ridge 7.8 m, a cross gable with its ridge at 7 m.",
        "a white house with a brown sheet-tile roof, a balcony in the street gable and a recessed entrance up three steps on the right. Seen: the whole front. A board on the fence is left out." + unseen,
        "1990s to 2000s in its present form.")

    # --- 26
    o = _School(h)
    wood, sheet = "#7d3a2c", "#b0484a"
    o.body(0, 10, 0, 8.1, 3.8, plinth_m=0.4, pattern="timber")
    o.roof("gable", "parallel", (0, 10, 0, 8.1), 3.9, 7.7, 0.4, color=sheet, gable=brown, verge_m=0.3, pattern="timber_upright")
    many(o, "front", 0, [1.7, 4.0, 8.2], 1.0, [1.2], 1.35, casing="#e8e4da", wide=0.1)
    leaf(o, "front", 0, 6.0, 0.95, 0.4, 2.4, "#5a3a2c", steps=2)
    many(o, "right", 10, [2.2, 5.8], 1.0, [1.2], 1.35, casing="#e8e4da", wide=0.1)
    pane(o, "right", 10, 3.5, 4.6, 4.6, 5.8, casing="#e8e4da", wide=0.1)
    many(o, "left", 0, [2.2, 5.8], 1.0, [1.2], 1.35, casing="#e8e4da", wide=0.1)
    many(o, "back", 8.1, [2.0, 7.8], 1.0, [1.2], 1.35)
    climber(o, "front", 0, 3.2, 9.6, 3.5, 110)
    stack(o, 5.0, 4.0, 7.1, 8.7, (0.7, 0.6), "#a5573f")
    add(o, 244877269, "Stary drewniany dom z czerwonym dachem, ul. Kościelna 26", [22.9780315, 53.8410222], [[0, 10, 0, 8.1]],
        dict(wall=wood, roof=sheet, plinth="#8a8378"),
        "10 x 8.1 m, eaves 3.9 m, ridge 7.7 m along the street.",
        "a dark red wooden house with gables of brown upright boards and a red sheet roof. Seen: the left window and the right gable; the rest of the front is behind climbers, its door and windows are estimates." + unseen,
        "pre-1940 looks plausible: a log house with boarded gables on the old line.")

    # --- 28
    o = _School(h)
    wall, tile = "#b57f60", "#5d4238"
    o.body(0, 4.3, 1.3, 8.8, 7.2, plinth_m=0.5)
    o.body(4.2, 8.5, 0, 8.8, 7.2, plinth_m=0.5)
    o.roof("hip", "parallel", (0, 8.5, 0, 8.8), 7.3, 9.1, 0.5, color=tile)
    pane(o, "front", 1.3, 1.7, 3.1, 1.4, 2.8, brown)
    pane(o, "front", 1.3, 1.7, 3.1, 4.6, 6.0, brown)
    pane(o, "front", 0, 4.9, 6.9, 1.4, 2.8, brown, panes=3)
    leaf(o, "front", 0, 6.35, 1.8, 3.95, 6.1, "#4a555b", brown)
    balcony(o, "front", 0, 4.3, 8.4, 1.1, 3.9, "#a3542f", "#c9a68f", step=0.12)
    for t in (1.0, 2.4, 6.4):
        pane(o, "front", 1.3 if t < 4 else 0, t - 0.2, t + 0.2, 6.55, 6.85, brown, panes=1)
    leaf(o, "left", 4.2, 0.65, 0.85, 0.6, 2.6, "#6a4634", brown)
    o.block(2.6, 4.3, -0.1, 1.4, 2.75, 2.9, tile)
    for k in range(3):
        o.block(2.6 - 0.3 * (2 - k), 4.2, 0.1, 1.3, -0.5, 0.2 * (k + 1), "#a9a49b")
    many(o, "right", 8.5, [2.6, 6.4], 1.3, [1.4, 4.6], 1.4, brown)
    many(o, "left", 0, [3.4, 6.8], 1.2, [1.4, 4.6], 1.4, brown)
    many(o, "back", 8.8, [2.0, 6.2], 1.4, [1.4, 4.6], 1.4, brown)
    stack(o, 5.2, 5.0, 8.4, 9.9, (0.9, 0.5), "#a5573f")
    add(o, 244877274, "Pomarańczowobrązowy dom z balkonem, ul. Kościelna 28", [22.9779470, 53.8409474], [[0, 4.3, 1.3, 8.8], [4.2, 8.5, 0, 8.8]],
        dict(wall=wall, roof=tile, plinth="#7c5744"),
        "8.5 x 8.8 m, the right half 1.3 m forward, eaves 7.3 m, low hipped roof to 9.1 m.",
        "a two-storey plastered cube in orange-brown with a balcony behind a wavy rust-coloured rail, small attic vents and the entrance in the inner corner. Seen: the whole front." + unseen,
        "1960s to 1980s cube, plaster and balcony rail newer.")

    # --- 30
    o = _School(h)
    block, board, sheet = "#9a978f", "#a0673c", "#86766c"
    o.body(0, 3.1, 0, 5.2, 2.7, plinth_m=0.2)
    o.roof("gable", "parallel", (0, 3.1, 0, 5.2), 2.8, 5.3, 0.3, color=sheet, gable=board, verge_m=[0.25, 0.0], pattern="timber_upright")
    pane(o, "left", 0, 2.4, 2.9, 3.5, 4.0, brown, panes=1)
    leaf(o, "front", 0, 1.6, 0.85, 0.1, 2.0, "#7a5438", "#6a4634")
    add(o, 244877271, "Dobudówka starego domku, ul. Kościelna 30", [22.9778063, 53.8408229], [[0, 3.1, 0, 5.2]],
        dict(wall=block, roof=sheet, plinth="#7d7a73"),
        "3.1 x 5.2 m, eaves 2.8 m, ridge 5.3 m along the street.",
        "the end bay of the old cottage next door: grey block walls, a gable of orange-brown boards with a tiny window and a rusty grey sheet roof. Seen: the gable and part of the front; the door is an estimate.",
        "added to a cottage that looks pre-1940.")

    # --- 32 (new house)
    o = _School(h)
    wall, tile, wood = "#eeece7", "#6d6157", "#9a6a42"
    o.body(0, 8.2, 0, 10.2, 4.9, plinth_m=0.3)
    o.roof("gable", "perpendicular", (0, 8.2, 0, 10.2), 5.0, 7.7, 0.4, color=tile, gable=wall, verge_m=0.45)
    pane(o, "front", 0, 1.7, 3.2, 4.2, 5.5, wood)
    pane(o, "front", 0, 5.0, 6.6, 4.2, 5.5, wood)
    pane(o, "front", 0, 1.4, 2.5, 1.2, 2.3, wood)
    leaf(o, "front", 0, 4.6, 1.0, 0.3, 2.4, "#7c5232", wood)
    o.roof("gable", "perpendicular", (2.7, 6.0, -1.7, 0.6), 2.7, 3.8, 0.2, color=tile, gable=wood, verge_m=[0.15, 0.0], pattern="timber_upright")
    for t in (2.8, 5.9):
        o.block(t - 0.08, t + 0.08, -1.6, -1.44, 0, 2.75, wood)
    o.block(2.6, 6.1, -1.8, 0, -0.5, 0.3, "#a9a49b")
    o.block(-4.1, -0.05, 0.4, 5.6, 2.65, 2.85, "#5b4a3e")                               # carport
    for t in (-4.0, -0.2):
        for d in (0.6, 5.4):
            o.block(t - 0.07, t + 0.07, d - 0.07, d + 0.07, 0, 2.65, wood)
    many(o, "right", 8.2, [2.6, 7.0], 1.3, [1.2], 1.4, wood)
    many(o, "left", 0, [7.4], 1.3, [1.2], 1.4, wood)
    many(o, "back", 10.2, [2.4, 5.8], 1.5, [1.0, 4.2], 1.4, wood)
    stack(o, 4.1, 5.6, 7.3, 8.4, (0.6, 0.6), "#5b5048")
    add(o, 1223695313, "Nowy biały dom z drewnianym gankiem, ul. Kościelna 32", [22.9776818, 53.8407128], [[0, 8.2, 0, 10.2]],
        dict(wall=wall, roof=tile, plinth="#8f8a82"),
        "8.2 x 10.2 m, gable to the street, eaves 5 m, ridge 7.7 m.",
        "a new white house with brown wooden window frames, a porch under its own small gable on wooden posts and a timber carport on the left. Seen: the front." + unseen,
        "2010s to 2020s by its forms.")

    # --- 36
    o = _School(h)
    wall, dark = "#eeedeb", "#44484c"
    o.body(0, 8.8, 0.9, 5.6, 3.1, plinth_m=0.2)
    o.body(0, 8.8, 5.5, 20.1, 8.0, plinth_m=0.2)
    o.body(8.7, 11.2, 7.3, 13.3, 8.9, plinth_m=0.2)
    slope(o, 8.6, 11.4, 7.1, 13.5, 9.1, 9.3, wall, dark, floor=8.8)
    o.roof("gable", "perpendicular", (0, 8.8, 5.5, 20.1), 8.15, 10.35, 0.35, color=dark, gable=wall, verge_m=0.3)
    o.block(-0.1, 8.9, 0.8, 5.5, 3.05, 3.2, "#8f9296")
    o.box("front", 0.9, 0.1, 8.7, -0.12, -0.08, 3.25, 4.2, "#9fb0b8")
    for d0 in (0.95,):
        o.block(0.02, 0.06, d0, 5.4, 3.25, 4.2, "#9fb0b8")
    o.box("front", 0.9, 2.5, 7.2, 0, 0.06, 0.1, 2.4, "#6d7176")
    for y in (0.6, 1.2, 1.8):
        o.box("front", 0.9, 2.5, 7.2, 0.05, 0.08, y, y + 0.04, dark)
    pane(o, "front", 5.5, 1.2, 4.0, 3.3, 5.5, dark, panes=3)
    pane(o, "front", 5.5, 5.0, 7.6, 3.3, 5.5, dark, panes=3)
    leaf(o, "front", 5.5, 3.5, 0.9, 6.3, 8.3, "#4a555b", dark)
    leaf(o, "front", 5.5, 5.2, 0.9, 6.3, 8.3, "#4a555b", dark)
    balcony(o, "front", 5.5, 2.7, 6.1, 1.0, 6.2, dark, "#c9c8c4", solid="#9fb0b8")
    pane(o, "front", 7.3, 9.4, 10.6, 1.0, 2.6, dark)
    pane(o, "front", 7.3, 9.4, 10.6, 5.4, 7.2, dark)
    many(o, "left", 0, [9.0, 13.5, 18.0], 1.4, [1.0, 5.0], 1.5, dark)
    many(o, "right", 8.8, [15.5, 18.5], 1.4, [1.0, 5.0], 1.5, dark)
    many(o, "back", 20.1, [2.4, 6.2], 2.0, [0.6, 4.8], 2.0, dark)
    stack(o, 1.8, 10.5, 8.8, 11.0, (0.9, 0.5), dark)
    add(o, 1389159424, "Nowy dom z tarasem na garażu, ul. Kościelna 36", [22.9773200, 53.8403339], [[0, 8.8, 0.9, 5.6], [0, 8.8, 5.5, 20.1], [8.7, 11.2, 7.3, 13.3]],
        dict(wall=wall, roof=dark, plinth="#6d6f72"),
        "8.8 x 19.2 m with a side part, eaves 8.2 m, ridge 10.3 m, gable to the street 6 m behind a garage 3.2 m high.",
        "a new white house with a dark grey roof: a garage with a glass-railed terrace on it, behind it the gable with wide windows and a small glass balcony. Seen: the front." + unseen,
        "2015 to 2024 by its forms and its recent outline.")

    # --- 38
    o = _School(h)
    wall, tile = "#a9b083", "#55392f"
    o.body(0, 9.9, 0, 11.8, 4.2, plinth_m=0.7)
    o.roof("gable", "perpendicular", (-0.1, 9.9, 0, 11.8), 4.3, 8.1, 0.4, color=tile, gable=wall, verge_m=0.35)
    o.block(0.05, 4.4, 7, 10, 4.1, 6.5, wall)
    tilt(o, -0.2, 4.6, 6.8, 10.2, 6.5, 7.6, wall, tile, 6.2)
    pane(o, "left", 0.05, 7.8, 9.2, 4.8, 6.0)
    o.box("front", 0, 0, 9.9, 0, 0.06, 3.3, 3.42, "#8d9468")
    pane(o, "front", 0, 1.8, 3.4, 1.4, 2.8, panes=3)
    pane(o, "front", 0, 3.9, 5.4, 4.5, 5.9, panes=3)
    pane(o, "front", 0, 6.4, 8.0, 1.4, 2.8, panes=3)
    many(o, "left", 0, [2.6, 6.0], 1.3, [1.4], 1.4)
    many(o, "right", 9.9, [2.6, 8.8], 1.3, [1.4], 1.4)
    leaf(o, "right", 9.9, 5.6, 0.95, 0.7, 2.8, "#6a4634", steps=3)
    many(o, "back", 11.8, [2.8, 7.0], 1.4, [1.4, 4.5], 1.4)
    stack(o, 5.0, 6.2, 7.5, 8.9, (0.9, 0.5), "#a5573f")
    add(o, 245272653, "Zielonkawy dom szczytem do ulicy, ul. Kościelna 38", [22.9771772, 53.8401645], [[0, 9.9, 0, 11.8]],
        dict(wall=wall, roof=tile, plinth="#6f3a34"),
        "9.9 x 11.8 m, eaves 4.3 m, ridge 8.1 m, gable to the street, a wide dormer on the left slope.",
        "a pale green plastered house with a dark brown roof and a dark red plinth. Seen: the left half of the front; the right half is behind an apple tree, its window and the door are estimates." + unseen,
        "1960s to 1980s by its shape.")

    # --- 40
    o = _School(h)
    wall, tile = "#ddd8cc", "#6a4a3e"
    o.body(0, 9, 0, 10, 4.2, plinth_m=0.5)
    o.roof("gable", "perpendicular", (0, 9.4, 0, 10), 4.3, 8.4, 0.35, color=tile, gable=wall, verge_m=0.3)
    o.block(5.0, 8.95, 7, 9, 4.1, 6.5, wall)
    tilt(o, 9.2, 4.8, 6.8, 9.2, 6.6, 7.6, wall, tile, 6.3)
    pane(o, "right", 8.95, 7.5, 8.5, 4.9, 6.0)
    many(o, "front", 0, [2.4, 6.6], 1.4, [1.2], 1.4)
    pane(o, "front", 0, 3.8, 5.2, 4.6, 5.9)
    many(o, "left", 0, [2.6, 7.0], 1.3, [1.2], 1.4)
    many(o, "right", 9, [2.6], 1.3, [1.2], 1.4)
    leaf(o, "right", 9, 5.4, 0.95, 0.5, 2.6, "#6a4634", steps=2)
    many(o, "back", 10, [2.4, 6.6], 1.4, [1.2], 1.4)
    stack(o, 4.8, 5.5, 7.8, 9.2, (0.8, 0.5), "#a5573f")
    add(o, 245272620, "Dom w głębi, ul. Kościelna 40", [22.9771772, 53.8401645], [[0, 9, 0, 10]],
        dict(wall=wall, roof=tile, plinth="#8a8378"),
        "9 x 10 m, eaves 4.3 m, ridge 8.4 m, a dormer on the right slope.",
        "a house some 45 m behind the street. No street picture shows it: walls, colours, windows and the door are estimates, only the shape comes from the survey.",
        "1960s to 1990s by its shape.")

    # --- 42
    o = _School(h)
    wall, sheet = "#9aa272", "#5a3234"
    o.body(0, 9.3, 0, 10.7, 4.1, plinth_m=0.5)
    o.roof("gable", "perpendicular", (0, 9.3, 0, 10.7), 4.2, 7.9, 0.35, color=sheet, gable=wall, verge_m=0.3)
    o.block(5.0, 9.25, 3.2, 6.6, 4.0, 6.7, wall)
    tilt(o, 9.5, 4.8, 3.0, 6.8, 6.8, 7.5, wall, sheet, 6.5)
    pane(o, "right", 9.25, 4.1, 5.7, 5.0, 6.3)
    pane(o, "front", 0, 3.9, 5.4, 4.5, 5.8)
    many(o, "front", 0, [2.4, 6.9], 1.4, [1.2], 1.4)
    many(o, "right", 9.3, [2.8, 6.6], 1.4, [1.2], 1.4)
    many(o, "left", 0, [5.0, 8.6], 1.3, [1.2], 1.4)
    many(o, "back", 10.7, [2.4, 6.9], 1.4, [1.2], 1.4)
    for d in (4.0, 7.4):
        stack(o, 4.65, d, 7.3, 8.9, (0.5, 0.7), "#c9a55f")
    add(o, 245274328, "Oliwkowy dom w głębi, ul. Kościelna 42", [22.9771772, 53.8401645], [[0, 9.3, 0, 10.7]],
        dict(wall=wall, roof=sheet, plinth="#7a7a5e"),
        "9.3 x 10.7 m, eaves 4.2 m, ridge 7.9 m, a dormer on the right slope.",
        "an olive-green house with a dark red-brown sheet roof and two yellow brick chimneys, some 45 m behind the street. Seen: from afar, the gable with one upper window and the right side with its dormer." + unseen,
        "1960s to 1980s by its shape.")
    return E


def _skorupki(h):
    """Ul. ks. Ignacego Skorupki. Numbers 8 and 9 are in townhouses.py. Shop and office signs are left out on purpose, only house names painted on the blocks stay."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt = kit = _kit(h, "ul. ks. Skorupki, Augustów")
    unseen = " The rear and the side walls that the street does not show are estimates."
    white, brown = "#f0efeb", "#6a4634"

    # --- 1
    o = _School(h)
    wall, fascia = "#e8e4d8", "#6f4a3a"
    o.body(0, 14.4, 0, 6.3, 3.1, plinth_m=0.45)
    slope(o, -0.1, 14.5, 0.1, 6.5, 4.0, 3.3, wall, "#8d8b86", floor=3.0)
    o.box("front", 0, -0.1, 14.5, 0, 0.35, 3.2, 4.0, fascia, pattern="timber_upright")
    pane(o, "front", 0, 2.0, 2.9, 1.5, 2.6)
    pane(o, "front", 0, 7.0, 11.2, 1.1, 3.0, panes=4)
    leaf(o, "front", 0, 12.75, 1.1, 0.5, 2.7, "#4a555b")
    stairs(o, "front", 0, 11.8, 14.3, 1.7, 0.5, 3, "#a9a49b")
    o.rail("front", 0, 13.6, 14.3, 1.6, 0.5, "#6b4636", 0.95, 0.2)
    many(o, "back", 6.3, [3.0, 7.2, 11.4], 1.0, [1.6], 0.9)
    many(o, "left", 0, [3.2], 1.0, [1.5], 1.0)
    add(o, 244877267, "Niski pawilon, ul. ks. Skorupki 1", [22.9795401, 53.8426389], [[0, 14.4, 0, 6.3]],
        dict(wall=wall, roof="#8d8b86", plinth="#a5704a"),
        "14.4 x 6.3 m, the fascia 4 m high, the roof falls to 3.3 m at the back.",
        "a low shop with a brown sheet fascia on a white wall with an orange-brown plinth, a ramp and steps at the right end. Seen: the front. Its boards are left out." + unseen,
        "1970s to 1990s by its shape.")

    # --- 2, four houses of one row
    red, pink, pebble, yellow = "#a0413c", "#e9dfdb", "#97918a", "#c08a52"

    def row(o, a, b, c, e, peak, deep, low, uppers, firsts, grounds, skip=None):
        """One house of the row: the main front a..b under a steep tiled attic, and its half c..e of the gable that it shares with the neighbour."""
        lo, hi = min(a, c), max(b, e)
        o.body(a, b, 0, 1.2, 6.7, plinth_m=0.35)
        o.body(a, b, 1.15, deep, 9.6, plinth_m=0.35)
        o.body(c, e, 2.2, deep, 9.6, plinth_m=0.35)
        o.field("front", a, b, 0.35, 2.95, low, pattern=None if low == pebble else "brick")
        slope(o, a, b, -0.3, 1.15, 6.8, 9.85, red, red, floor=6.5, n=12)
        slope(o, lo, hi, 1.1, 6.0, 9.85, 11.3, pink, red, floor=9.5)
        slope(o, lo, hi, deep + 0.3, 5.95, 9.85, 11.3, pink, red, floor=9.5)
        far = c if peak == e else e
        tilt(o, far, peak, 0.55, 5.8, 9.75, 11.35, pink, red, 9.5, over=0)
        _crest(o, 0.6, 0.95, [(far, 9.65), (peak, 11.25)] if far < peak else [(peak, 11.25), (far, 9.65)], 5.9, pink)
        edge = peak - 0.18 if peak == e else peak
        o.block(edge, edge + 0.18, 0.6, 2.25, 0, 6.0, "#b97a4a")
        o.j.blocks[-1]["pattern"] = "brick"
        o.block(c, e, 0.35, 2.25, 3.1, 3.3, "#b9b4ab")
        o.rail("front", 0.4, c + 0.05, e - 0.05, 0, 3.3, "#3c3735", 1.05, 0.14)
        mid = (c + e) / 2
        leaf(o, "front", 2.2, mid + (0.35 if peak == e else -0.35), 0.85, 3.35, 5.5, "#4a555b")
        leaf(o, "front", 2.2, mid, 1.0, 0.15, 2.5, "#4a555b")
        pane(o, "front", 0.6, mid - 0.55, mid + 0.55, 7.2, 8.5)
        for p, q in uppers:                                                              # windows cut into the steep attic
            o.block(p - 0.15, q + 0.15, -0.02, 1.2, 6.8, 8.75, pink, "#a0413c")
            pane(o, "front", -0.02, p, q, 7.25, 8.5)
        for p, q in firsts:
            pane(o, "front", 0, p, q, 4.4, 5.65)
            o.box("front", 0, p - 0.08, q + 0.08, 0, 0.1, 4.3, 4.38, "#a34a3c")
        for p, q in grounds:
            pane(o, "front", 0, p, q, 1.0, 2.75)
            o.box("front", 0, p - 0.08, q + 0.08, 0, 0.12, 0.9, 0.98, "#a34a3c")
        n = max(2, round((hi - lo) / 3))
        many(o, "back", deep, [lo + (hi - lo) * (k + 0.5) / n for k in range(n)], 1.4, [1.2, 4.2, 7.1], 1.4)
        stack(o, (lo + hi) / 2, 6.2, 11.0, 12.5, (1.2, 0.5), "#b97a4a")

    common = "two-storey fronts 6.8 m to the eave with a steep tiled attic to 9.8 m, ridge 11.3 m, each pair of houses shares a gable 11.2 m high."
    text = ("one of four joined houses under red tiled attics: a pale pink upper wall, {} below, recessed windows in the attic and half of a wide white gable over a balcony niche. "
            "Seen: the front. Shop boards and awnings are left out." + unseen)
    o = _School(h)
    row(o, 3.7, 9.0, 0.0, 3.7, 0.0, 11.7, pebble, [(4.6, 5.6), (6.6, 7.4)], [(4.6, 5.9), (6.5, 7.8)], [(4.1, 5.2), (5.4, 6.4), (6.7, 8.2)])
    add(o, 244946489, "Kamienica w rzędzie z czerwonym dachem, ul. ks. Skorupki 2", [22.9791113, 53.8428037], [[3.7, 9.0, 0, 1.2], [3.7, 9.0, 1.15, 11.7], [0, 3.7, 2.2, 11.7]],
        dict(wall=pink, roof=red, plinth="#6d6862"), common, text.format("grey pebble-dash"), "1990s by its forms.")
    o = _School(h)
    row(o, 0.0, 6.0, 6.0, 8.4, 8.4, 11.8, yellow, [(0.9, 2.2), (3.6, 4.7)], [(0.7, 2.4), (3.4, 4.8)], [(0.4, 1.9), (2.4, 3.7), (4.2, 5.3)])
    add(o, 244946487, "Kamienica w rzędzie z czerwonym dachem, ul. ks. Skorupki 2A", [22.9792241, 53.8427604], [[0, 6.0, 0, 1.2], [0, 6.0, 1.15, 11.8], [6.0, 8.4, 2.2, 11.8]],
        dict(wall=pink, roof=red, plinth="#7a4a3a"), common, text.format("yellow brick"), "1990s by its forms.")
    o = _School(h)
    row(o, 2.8, 8.5, 0.0, 2.8, 0.0, 11.9, yellow, [(3.6, 4.6), (6.0, 7.3)], [(3.6, 4.8), (5.8, 7.6)], [(3.2, 4.3), (4.7, 5.9), (6.4, 7.9)])
    add(o, 244946486, "Kamienica w rzędzie z czerwonym dachem, ul. ks. Skorupki 2B", [22.9793290, 53.8427200], [[2.8, 8.5, 0, 1.2], [2.8, 8.5, 1.15, 11.9], [0, 2.8, 2.2, 11.9]],
        dict(wall=pink, roof=red, plinth="#7a4a3a"), common, text.format("yellow brick"), "1990s by its forms.")

    o = _School(h)
    cream = "#ece6d8"
    row(o, 6.1, 22.4, 22.4, 24.6, 24.6, 12.3, yellow, [(7.6, 8.5), (10.2, 11.1), (12.9, 13.8), (16.4, 17.4), (19.6, 20.6)],
        [(7.5, 8.9), (10.2, 11.5), (13.0, 14.0), (16.3, 17.5), (19.3, 20.6)], [(16.2, 17.4), (17.9, 19.1), (19.8, 21.2)])
    o.field("front", 6.1, 15.6, 0.35, 6.65, cream, lift=0.03)
    for p, q in ((7.2, 8.2), (8.9, 9.9), (10.6, 11.6), (12.3, 13.3)):
        pane(o, "front", 0, p, q, 1.5, 3.0, out=0.08)
        for k in range(5):
            o.box("front", 0, p + 0.1 + 0.2 * k, p + 0.12 + 0.2 * k, 0.08, 0.12, 1.5, 3.0, white)
    for p, q in ((8.25, 8.85), (9.95, 10.55), (11.65, 12.25)):
        o.box("front", 0, p, q, 0, 0.05, 1.5, 3.0, "#a3523c", pattern="brick")
    o.box("front", 0, 14.2, 15.5, 0, 0.05, 0.1, 3.1, "#3d3936")
    leaf(o, "front", 0, 14.85, 0.95, 0.15, 2.4, "#6a4a3a", brown)
    o.body(3.0, 6.2, 4.6, 16.0, 9.6, plinth_m=0.35)                                      # the wing along ul. Kościelna
    o.body(6.1, 14.4, 12.2, 16.0, 9.6, plinth_m=0.35)
    o.body(0.0, 3.1, 5.7, 16.0, 2.9, plinth_m=0.3, color="#8d8f90")
    tilt(o, 2.7, 9.0, 4.4, 16.3, 9.7, 11.8, cream, red, 9.4)
    tilt(o, 15.0, 9.0, 11.5, 16.3, 9.7, 11.8, cream, red, 9.4)
    p, q = (3.0, 4.7), (6.15, 1.55)                                                       # the cut corner with its own gable
    _cut(o, p, q, 0.0, 4.45, 0.0, 6.0, cream, 0.0, 1.6)
    _cut(o, p, q, 0.0, 4.45, 6.0, lambda s, e: 9.4 + 2.2 * (1 - abs((s + e) / 2 - 2.22) / 2.22), cream, 0.0, 0.6)
    _cut(o, p, q, 0.0, 4.45, 6.0, 9.4, cream, 0.0, 1.6)
    _cut(o, p, q, 0.25, 4.2, 3.35, 5.9, "#77716a", 0.04, 0.3)                            # the balcony niche, shown as a shaded field
    _cut_pane(o, p, q, 1.2, 3.2, 3.5, 5.5)
    _cut(o, p, q, 0.1, 4.35, 3.1, 3.32, "#b9b4ab", 0.35, 0.5)
    _cut_rail(o, p, q, 0.1, 4.35, 0.35, 3.32, "#3c3735")
    _cut_pane(o, p, q, 1.6, 2.9, 7.2, 8.6)
    _cut(o, p, q, 1.9, 2.6, 9.9, lambda s, e: 9.9 + 0.7 * (1 - abs((s + e) / 2 - 2.25) / 0.36), "#4a555b", 0.05, 0.3, 0.1)
    _cut_pane(o, p, q, 1.4, 3.0, 0.6, 2.7, "#e8e6e0")
    for k in range(3):
        _cut(o, p, q, 0.6 - 0.2 * (2 - k), 3.9 + 0.2 * (2 - k), -0.4, 0.2 * (k + 1), "#9d978d", 0.4 + 0.35 * (2 - k), 0.8 + 0.35 * (2 - k))
    many(o, "left", 3.0, [7.0, 10.0, 13.5], 1.3, [4.2, 7.1], 1.4)
    add(o, 244946484, "Narożna kamienica z czerwonym dachem, ul. ks. Skorupki 2C i 2D", [22.9795398, 53.8426390],
        [[6.1, 22.4, 0, 1.2], [6.1, 22.4, 1.15, 12.3], [22.4, 24.6, 2.2, 12.3], [3.0, 6.2, 4.6, 16.0], [6.1, 14.4, 12.2, 16.0], [0.0, 3.1, 5.7, 16.0]],
        dict(wall=pink, roof=red, plinth="#7a4a3a"),
        common + " The corner part turns into ul. Kościelna with a wing 16 m deep, its ridge 11.8 m high, and a low annexe.",
        "the corner house of the row: a cream front with barred shop windows between brick piers, a right part like its neighbours, and a cut corner with steps, a balcony niche and a gable with a triangular window. "
        "Seen: the front and the corner. The side to ul. Kościelna is seen at a sharp angle only, its windows are estimates, and so is the rear. Shop boards and awnings are left out.", "1990s by its forms.")

    # --- 4, the presbytery
    o = _School(h)
    wall, tile = "#d9c08a", "#404347"
    o.body(0, 17.0, 0, 11.0, 5.1, plinth_m=0.6)
    o.body(6.4, 11.6, 10.9, 12.5, 5.6, plinth_m=0.6)
    o.roof("gable", "parallel", (0, 17.0, 0, 11.6), 5.2, 10.0, 0.4, color=tile, gable=wall, verge_m=0.3)
    _gablet(o, 6.2, 11.8, 6.5, 12.6, 5.0, 6.2, 8.9, wall, tile, 0.3, back=True)
    o.block(6.0, 12.0, -1.9, 0.1, 3.4, 3.8, wall)                                          # portico
    _pediment(o, 6.0, 12.0, -1.9, 1.6, 3.8, 5.9, 7.6, wall, tile)
    o.box("front", -1.9, 5.8, 12.2, -0.1, 0.15, 3.7, 3.85, "#eadfbd")
    _arched(o, "front", -1.9, 8.1, 9.9, 4.7, 5.6, brown, rise=0.9, bars=1)
    for t in (6.4, 7.2, 10.8, 11.6):
        _pillar(o, t, -1.6, 0.17, 0.45, 3.45, "#efe7cf")
    o.block(5.8, 12.2, -2.1, 0.1, -0.5, 0.45, "#a9a49b")
    for k in range(2):
        o.block(5.8, 12.2, -2.1 - 0.35 * (2 - k), -2.0, -0.5, 0.15 * (k + 1), "#a9a49b")
    leaf(o, "front", 0, 9.0, 1.7, 0.5, 2.9, "#6a4634", "#efe7cf")
    many(o, "front", 0, [2.0, 3.7, 12.9, 14.8], 1.1, [1.5], 1.7, brown, casing="#efe7cf", wide=0.12)
    many(o, "left", 0, [7.0, 9.4], 1.1, [1.5], 1.6, brown)
    leaf(o, "left", 0, 3.0, 1.0, 0.5, 2.6, "#6a4634", brown, steps=2)
    lean(o, "left", 0, -1.6, 2.0, 4.0, 3.5, 2.9, tile, 0.1)
    for d in (2.1, 3.9):
        o.block(-1.5, -1.4, d - 0.05, d + 0.05, 0, 2.9, brown)
    pane(o, "left", 0, 5.0, 6.2, 5.9, 7.3, brown)
    pane(o, "right", 17.0, 5.0, 6.2, 5.9, 7.3, brown)
    many(o, "right", 17.0, [3.0, 7.5], 1.1, [1.5], 1.6, brown)
    many(o, "back", 11.0, [2.0, 4.4, 13.2, 15.4], 1.1, [1.5], 1.5, brown)
    many(o, "back", 12.5, [9.0], 1.6, [1.5, 5.0], 1.3, brown)
    for t in (4.6, 13.0):
        stack(o, t, 6.4, 9.0, 10.9, (1.0, 0.6), wall)
    add(o, 244878098, "Plebania, ul. ks. Skorupki 4", [22.9801504, 53.8424072], [[0, 17.0, 0, 11.0], [6.4, 11.6, 10.9, 12.5]],
        dict(wall=wall, roof=tile, plinth="#8b7a58"),
        "17 x 12.5 m, eaves 5.2 m, ridge 10 m along the street, a rear middle gable to 8.9 m.",
        "the presbytery beside the basilica: a cream house with a dark tiled roof and a portico of two pairs of columns under a low pediment with a half-round window. Seen: the front and the left side entrance. The plaque is left out." + unseen,
        "1980s to 2000s in its present form; an older core is possible.")

    # --- 6
    o = _School(h)
    wall, tile, pale = "#e6d9b0", "#3d4145", "#cfd0cf"
    for a, b, d0, d1 in ((0, 12.2, 0, 19.4), (12.0, 18.7, 0.5, 18.9), (18.5, 30.7, 0, 19.4)):
        o.body(a, b, d0, d1, 8.9, plinth_m=0.5)
    o.roof("hip", "parallel", (0, 30.7, 0, 19.4), 9.0, 14.4, 0.4, color=tile)
    _gablet(o, 12.2, 18.6, -0.1, 8.0, 8.5, 11.4, 13.2, pale, tile, 0.3)
    _gablet(o, 12.2, 18.6, 12.0, 19.0, 8.5, 11.4, 13.2, pale, tile, 0.3, back=True)
    for t in (14.3, 16.5):
        pane(o, "front", -0.1, t - 0.6, t + 0.6, 9.4, 10.9)
        many(o, "front", 0.4, [t], 1.2, [3.9, 6.6], 1.5)
    o.shape("front", -0.1, [(15.4 + 0.5 * cos(pi * k / 8), 12.1 + 0.5 * sin(pi * k / 8)) for k in range(16)], "#a5553f", out=0.06)
    leaf(o, "front", 0.4, 15.4, 1.8, 0.3, 2.6, "#4a555b", steps=2)
    for lo in (2.2, 5.2, 8.2, 22.4, 25.4, 28.4):
        many(o, "front", 0, [lo], 1.4, [1.2, 3.9, 6.6], 1.5)
        many(o, "back", 19.4, [lo], 1.4, [1.2, 3.9, 6.6], 1.5)
        if 5 < lo < 26:
            skylight(o, "front", 0, lo, 2.2, 3.4, 9.0, 0.557, half=0.45)
    many(o, "left", 0, [3.2, 7.4, 12.0, 16.2], 1.4, [1.2, 3.9, 6.6], 1.5)
    many(o, "right", 30.7, [3.2, 7.4, 12.0, 16.2], 1.4, [1.2, 3.9, 6.6], 1.5)
    for t in (10.0, 20.6):
        stack(o, t, 9.4, 13.6, 16.0, (2.0, 0.7), "#a5553f")
    add(o, 244878096, "Blok z ciemnym dachem w głębi, ul. ks. Skorupki 6", [22.9806812, 53.8422068], [[0, 12.2, 0, 19.4], [12.0, 18.7, 0.5, 18.9], [18.5, 30.7, 0, 19.4]],
        dict(wall=wall, roof=tile, plinth="#8d8674"),
        "30.7 x 19.4 m, eaves 9 m, ridge about 14.5 m, a middle gable on both long sides.",
        "a block of flats behind number 8: cream walls, a steep dark tiled roof with roof windows, a pale middle bay under a gable with a round brick eye, two brick chimneys. Seen: from afar only, the upper part of one long side; the lower floors, the ends and the exact number of windows are estimates.",
        "1990s to 2000s by its forms.")

    # --- 7, the parish office
    o = _School(h)
    brick, dark, sheet = "#a34f3a", "#8a3f2e", "#7d2f33"
    o.body(0, 15.0, 0, 12.6, 5.4, plinth_m=0.6, pattern="brick")
    o.roof("gable", "parallel", (0, 15.0, 0, 11.0), 5.5, 8.2, 0.25, color=sheet, gable=brick, verge_m=0.0, pattern="brick")
    slope(o, 0.0, 15.0, 12.8, 8.0, 5.5, 7.1, brick, sheet, floor=5.2)
    for a, b, lead in ((0.0, 3.9, 1.95), (11.1, 15.0, 13.05)):                           # the gabled end bays with their stepped tops
        _crest(o, -0.15, 0.35, [(a, 5.9), (lead, 7.3), (b, 5.9)], 5.2, brick, top=sheet, pattern="brick")
        o.roof("gable", "perpendicular", (a, b, 0.3, 5.4), 5.6, 7.1, 0.0, color=sheet, gable=brick, verge_m=0.0)
        o.box("front", 0, a, b, 0, 0.15, 0, 5.3, brick, pattern="brick")
        o.box("front", 0.15 - 0.3, lead - 0.5, lead + 0.5, 0, 0.1, 6.9, 7.6, brick, pattern="brick")
        o.box("front", -0.15, lead - 0.6, lead + 0.6, 0, 0.14, 7.6, 7.72, sheet)
        for t in (a + 0.3, b - 0.3):
            o.box("front", -0.15, t - 0.3, t + 0.3, 0, 0.12, 0, 5.9, brick, pattern="brick")
            for y in (1.2, 2.2, 3.2, 4.2):
                o.box("front", -0.15, t - 0.34, t + 0.34, 0, 0.16, y, y + 0.14, dark)
            o.box("front", -0.15, t - 0.36, t + 0.36, 0, 0.16, 5.85, 6.35, brick, pattern="brick")
        _arched(o, "front", -0.15, lead - 0.75, lead + 0.75, 4.75, 5.5, "#5a3a2c", rise=0.75, bars=1)
        pane(o, "front", -0.15, lead - 0.6, lead + 0.6, 1.5, 3.6, "#7a5232", transom=0.6)
    for t in (5.6, 7.5, 9.4):
        pane(o, "front", 0, t - 0.55, t + 0.55, 1.5, 3.6, "#7a5232", transom=0.6)
        o.box("front", 0, t - 0.75, t + 0.75, 0, 0.08, 3.65, 3.9, dark, pattern="brick")
    for side, line, a, b in (("front", 0, 3.9, 11.1), ("right", 15.0, 0, 12.6)):
        for y, high, out in ((0.6, 0.12, 0.08), (1.25, 0.14, 0.08), (4.35, 0.12, 0.08), (5.2, 0.2, 0.16)):
            o.box(side, line, a, b, 0, out, y, y + high, dark)
        n = round((b - a) / 0.4)
        for k in range(n):                                                              # dentil frieze
            o.box(side, line, a + 0.4 * k + 0.1, a + 0.4 * k + 0.28, 0, 0.1, 4.85, 5.2, dark)
    for t in (6.2, 8.8):
        _gablet(o, t - 0.65, t + 0.65, 0.5, 3.5, 5.4, 6.7, 7.3, sheet, sheet, 0.12)
        pane(o, "front", 0.5, t - 0.4, t + 0.4, 5.85, 6.65)
    many(o, "right", 15.0, [2.0, 4.6, 7.8, 10.6], 1.05, [1.5], 2.0, "#7a5232", transom=0.6)
    for d in (4.4, 6.9):
        pane(o, "right", 15.0, d - 0.45, d + 0.45, 5.75, 7.2, "#d9d5cc")
    for d in (0.4, 3.3, 6.2, 9.2, 12.2):
        o.box("right", 15.0, d - 0.3, d + 0.3, 0, 0.1, 0, 5.2, brick, pattern="brick")
        for y in (1.2, 2.2, 3.2):
            o.box("right", 15.0, d - 0.34, d + 0.34, 0, 0.14, y, y + 0.14, dark)
    for k in range(11):                                                                # the stepped brick edge of the right gable
        d = 0.5 + 1.0 * k
        y = 5.75 + (8.2 - 5.5) * (1 - abs(d - 5.5) / 5.5)
        o.box("right", 15.0, d - 0.5, d + 0.5, -0.25, 0.12, y - 0.35, y + 0.1, brick, sheet)
    o.block(14.75, 15.15, 4.9, 6.1, 7.6, 8.85, brick, sheet)
    many(o, "left", 0, [3.0, 7.0, 10.6], 1.05, [1.5], 2.0, "#7a5232", transom=0.6)
    many(o, "back", 12.6, [2.6, 6.0, 9.6, 12.8], 1.0, [1.5], 1.9, "#7a5232")
    stack(o, 10.6, 6.5, 7.5, 9.0, (0.9, 0.6), "#c98a5a")
    add(o, 244878101, "Ceglany dom parafialny, ul. ks. Skorupki 7", [22.9811084, 53.8420455], [[0, 15.0, 0, 12.6]],
        dict(wall=brick, roof=sheet, plinth="#7c3a2b"),
        "15 x 12.6 m, eaves 5.5 m, ridge 8.2 m along the street, two end bays with gables 7.3 m high.",
        "an old red brick house full of bricklayer's ornament: two gabled end bays with half-round attic windows and stepped tops, banded corner piers, a dentil frieze, three tall brown windows between them, two small red sheet dormers and a maroon sheet roof; the right gable stands along ul. ks. Ściegiennego. "
        "Seen: the front and the right gable (2017). Boards are left out." + unseen,
        "about 1890 to 1914 by its brickwork; no source yet.")

    # --- 10
    old = " The street picture is of September 2017."
    o = _School(h)
    upper, plum, ochre, sheet = "#8a3b33", "#7a2f44", "#c79a4d", "#7a2a2c"
    o.body(0, 18.5, 0.6, 8.6, 9.3, plinth_m=0.4)
    o.body(1.0, 15.2, 8.5, 11.5, 9.3, plinth_m=0.4)
    o.body(1.0, 13.1, 11.4, 33.2, 9.6, plinth_m=0.4)
    for a, b in ((3.6, 7.4), (13.3, 17.0)):
        o.block(a, b, 0.0, 0.7, 0, 9.3, upper)
        o.box("front", 0, a, b, 0, 0.03, 0.1, 3.2, plum)
    o.field("front", 0, 18.5, 0.4, 3.2, plum)
    o.box("front", 0.6, 0, 18.5, 0, 0.08, 3.2, 3.45, ochre)
    for a, b in ((3.6, 7.4), (13.3, 17.0)):
        o.box("front", 0, a, b, 0, 0.08, 3.2, 3.45, ochre)
    slope(o, -0.3, 18.8, 0.1, 5.0, 9.4, 11.1, upper, sheet, floor=9.1)
    slope(o, -0.3, 18.8, 8.9, 5.0, 10.2, 11.1, upper, sheet, floor=9.1)
    tilt(o, 0.7, 12.0, 8.5, 33.5, 9.7, 12.6, upper, sheet, 9.4)
    tilt(o, 13.4, 12.0, 8.5, 33.5, 11.4, 12.6, upper, sheet, 9.4)
    _gablet(o, 7.4, 11.8, 0.3, 4.0, 9.2, 9.6, 11.2, ochre, sheet, 0.25)
    o.shape("front", 0.3, [(9.6 + 0.42 * cos(pi * k / 8), 10.1 + 0.42 * sin(pi * k / 8)) for k in range(16)], "#a5553f", out=0.06)
    o.shape("front", 0.3, [(9.6 + 0.26 * cos(pi * k / 8), 10.1 + 0.26 * sin(pi * k / 8)) for k in range(16)], "#4a555b", out=0.09)
    for low in (4.3, 7.2):
        pane(o, "front", 0.6, 1.6, 3.0, low, low + 1.4)
        pane(o, "front", 0, 4.6, 6.2, low, low + 1.4)
        pane(o, "front", 0, 14.2, 15.8, low, low + 1.4)
        pane(o, "front", 0.6, 8.3, 9.2, low, low + 1.4)
        leaf(o, "front", 0.6, 10.6, 0.9, low - 0.6, low + 1.45, "#4a555b")
    balcony(o, "front", 0.6, 8.0, 12.4, 1.1, 6.6, "#4a2a22", "#c9b48c", step=0.25)
    for k in range(5):                                                                   # crossed wooden bars
        a = 8.1 + 0.85 * k
        o.stroke("front", 0.6, [(a, 6.7), (a + 0.8, 7.5)], 0.06, "#4a2a22", 1.0, 1.08)
        o.stroke("front", 0.6, [(a, 7.5), (a + 0.8, 6.7)], 0.06, "#4a2a22", 1.0, 1.08)
    for line, a, b in ((0.6, 0.8, 3.2), (0, 4.0, 6.6), (0, 13.9, 16.5)):
        pane(o, "front", line, a, b, 0.7, 2.8, panes=3 if b - a > 2.5 else 2, out=0.1)
    for t in (9.3, 10.95):
        leaf(o, "front", 0.6, t, 1.0, 0.3, 2.5, "#4a555b", steps=1)
    for d in (3.0,):
        for y in (4.0, 6.8):
            balcony(o, "left", 0, d - 1.3, d + 1.3, 1.0, y, "#4a2a22", "#c9b48c")
            leaf(o, "left", 0, d, 0.9, y + 0.05, y + 2.2, "#4a555b")
    many(o, "right", 18.5, [3.0, 6.4], 1.2, [1.2, 4.3, 7.2], 1.4)
    many(o, "left", 1.0, [13.5, 17.5, 21.5, 25.5, 29.5], 1.3, [1.2, 4.3, 7.2], 1.4)
    many(o, "right", 13.1, [14.5, 18.5, 22.5, 26.5, 30.5], 1.3, [1.2, 4.3, 7.2], 1.4)
    many(o, "back", 33.2, [3.6, 7.0, 10.4], 1.3, [1.2, 4.3, 7.2], 1.4)
    for t, d in ((6.0, 6.0), (14.0, 6.0), (9.0, 20.0)):
        stack(o, t, d, 10.4, 12.6, (1.1, 0.5), "#a5553f")
    add(o, 244878097, "Czerwonobrązowa kamienica, ul. ks. Skorupki 10", [22.9813161, 53.8419653], [[0, 18.5, 0.6, 8.6], [1.0, 15.2, 8.5, 11.5], [1.0, 13.1, 11.4, 33.2]],
        dict(wall=upper, roof=sheet, plinth="#55222f"),
        "18.5 m wide, 8.6 m deep in front, a rear wing 12 m wide down to 33 m, three storeys, eaves 9.4 m, the front ridge 11.1 m, the wing 12.6 m.",
        "a three-storey block of flats with shops: red-brown above a plum-coloured ground floor with an ochre band, two projecting bays and in the middle an ochre gable with a round brick eye over a wooden balcony. Seen: the whole front. Shop boards are left out." + old + unseen,
        "1990s to 2000s by its forms.")

    # --- 11
    o = _School(h)
    wall, sheet = "#6b6558", "#4a4e53"
    o.body(0, 9.7, 0, 8.5, 3.8, plinth_m=0.6)
    o.roof("gable", "parallel", (0, 9.7, 0, 8.5), 3.9, 7.1, 0.35, color=sheet, gable=wall, verge_m=0.25)
    o.block(2.9, 6.4, 0, 3.2, 3.7, 6.2, wall, sheet)
    o.block(2.7, 6.6, -0.25, 3.4, 6.2, 6.4, sheet, sheet)
    pane(o, "front", 0, 3.8, 5.5, 4.7, 5.9, panes=3)
    pane(o, "front", 0, 1.9, 3.6, 1.4, 2.8, panes=3)
    pane(o, "front", 0, 5.7, 7.5, 1.4, 2.8, panes=3)
    for side, line in (("left", 0), ("right", 9.7)):
        many(o, side, line, [2.4, 6.0], 1.2, [1.4], 1.4)
        pane(o, side, line, 3.6, 4.8, 4.6, 5.8)
    leaf(o, "back", 8.5, 4.8, 0.95, 0.5, 2.6, "#6a4634", steps=2)
    many(o, "back", 8.5, [2.0, 7.6], 1.3, [1.4], 1.4)
    stack(o, 7.4, 4.6, 6.4, 8.1, (0.8, 0.5), "#6f675c")
    add(o, 1085184763, "Szarobrązowy dom z wystawką, ul. ks. Skorupki 11", [22.9816386, 53.8418335], [[0, 9.7, 0, 8.5]],
        dict(wall=wall, roof=sheet, plinth="#5d6670"),
        "9.7 x 8.5 m, eaves 3.9 m, ridge 7.1 m along the street, a flat-topped dormer flush with the front up to 6.4 m.",
        "a low house in dark grey-brown plaster with a graphite sheet roof and a wide dormer over two windows. Seen: the front." + old + unseen,
        "1950s to 1980s by its shape, plaster and roof newer.")

    # --- 12
    o = _School(h)
    wall, red, green = "#d8cfa8", "#a5393a", "#3f6b4a"
    o.body(0.9, 18.4, 1.3, 9.7, 6.8, plinth_m=0.9, pattern=None)
    o.body(0.9, 14.3, 9.6, 11.6, 6.8, plinth_m=0.9)
    o.body(0.9, 11.4, 11.5, 24.8, 6.8, plinth_m=0.9)
    o.body(5.7, 13.7, 0.5, 1.4, 9.2, plinth_m=0.9)
    o.block(5.7, 13.7, 1.3, 6.0, 6.7, 9.2, wall, red)
    _pediment(o, 5.7, 13.7, 0.5, 0.95, 9.1, 9.4, 10.7, wall, red)
    tilt(o, 5.5, 9.7, 0.9, 6.0, 9.3, 10.6, wall, red, 9.0)
    tilt(o, 13.9, 9.7, 0.9, 6.0, 9.3, 10.6, wall, red, 9.0)
    for a, b in ((0.7, 5.8), (13.6, 18.6)):                                              # steep red attic, then an almost level top
        slope(o, a, b, 1.0, 2.4, 6.9, 9.9, red, red, floor=6.6, n=10)
    slope(o, 0.7, 18.6, 2.3, 5.5, 9.9, 10.4, wall, red, floor=9.5)
    slope(o, 0.7, 18.6, 9.9, 5.5, 9.8, 10.4, wall, red, floor=9.5)
    o.block(0.9, 18.4, 2.4, 9.7, 6.7, 9.8, wall, red)
    o.block(0.9, 11.4, 9.6, 24.8, 6.7, 9.9, wall, red)
    tilt(o, 0.7, 2.3, 9.8, 24.9, 7.0, 10.0, red, red, 6.6)
    tilt(o, 11.6, 10.4, 11.6, 24.9, 7.6, 10.2, red, red, 6.6)
    o.block(0.8, 11.4, 9.6, 25.0, 9.9, 10.3, red, red)
    o.shape("front", 0.5, [(9.7 + 0.42 * cos(pi * k / 8), 9.85 + 0.42 * sin(pi * k / 8)) for k in range(16)], "#a5553f", out=0.07)
    for t in (7.3, 12.1):
        many(o, "front", 0.5, [t], 1.4, [4.6, 7.3], 1.4, green)
    for a, b in ((2.0, 4.9), (14.4, 17.3)):
        _gablet(o, a, b, 1.2, 4.5, 6.7, 9.0, 10.2, wall, red, 0.25)
        mid = (a + b) / 2
        leaf(o, "front", 1.2, mid, 1.3, 6.95, 9.0, "#4a555b", green)
        balcony(o, "front", 1.3, a, b, 0.9, 6.8, green, "#b9b1a0")
        pane(o, "front", 1.3, mid - 0.75, mid + 0.75, 4.6, 6.0, green)
    o.box("front", 0.5, 5.7, 13.7, 0, 0.05, 0.1, 0.95, "#a5553f", pattern="brick")
    for a, b in ((1.5, 4.8), (6.4, 8.8), (10.6, 13.0), (14.6, 17.9)):
        pane(o, "front", 0.5 if 5.7 < a < 13.6 else 1.3, a, b, 0.9, 2.9, green, panes=3, out=0.1)
    leaf(o, "front", 0.5, 9.7, 1.2, 0.5, 2.8, "#4a555b", green, steps=2)
    for t, side in ((1.5, 1), (17.8, -1)):                                               # small lean roofs on columns at the ground corners
        _pillar(o, t - side * 0.4, 0.6, 0.2, 0, 3.2, "#e4dcc0")
        slope(o, t - 1.2, t + 1.2, 0.2, 1.4, 3.2, 4.1, wall, red, floor=None, n=8)
    o.text("front", 0.5, 9.7, 3.6, 0.5, "KS. SKORUPKI 12", "#4a4038", out=0.05)
    for d in (4.0, 7.4):
        many(o, "right", 18.4, [d], 1.3, [1.2, 4.6], 1.4, green)
    many(o, "left", 0.9, [4.0, 7.5, 13.0, 18.0, 22.5], 1.3, [1.2, 4.6], 1.4, green)
    for d in (14.5, 19.5):
        for y in (3.8, 6.7):
            balcony(o, "right", 11.4, d - 1.4, d + 1.4, 1.1, y, green, "#b9b1a0")
            leaf(o, "right", 11.4, d, 1.2, y + 0.05, min(y + 2.2, 8.9), "#4a555b", green)
        pane(o, "right", 11.4, d - 0.7, d + 0.7, 1.2, 2.6, green)
    many(o, "back", 24.8, [3.4, 8.6], 1.4, [1.2, 4.6], 1.4, green)
    for t, d in ((5.0, 6.2), (14.0, 6.2), (6.2, 18.0)):
        stack(o, t, d, 10.0, 11.6, (1.1, 0.5), "#a5553f")
    add(o, 244878318, "Kremowa kamienica z czerwonym dachem, ul. ks. Skorupki 12", [22.9816703, 53.8418206],
        [[0.9, 18.4, 1.3, 9.7], [0.9, 14.3, 9.6, 11.6], [0.9, 11.4, 11.5, 24.8], [5.7, 13.7, 0.5, 1.4]],
        dict(wall=wall, roof=red, plinth="#a5553f"),
        "17.5 m wide, 10 m deep, a rear wing 10.5 m wide down to 25 m, eaves 6.9 m, steep red attic to about 10 m, the middle gable 10.7 m.",
        "a cream block of flats with shops: a middle part under a low gable with a round brick eye, gabled dormers with balconies at both sides, green window frames, round columns under small red roofs at the ground corners, the address in letters over the ground floor. Seen: the front. Shop boards are left out." + old + unseen,
        "1990s by its forms.")

    # --- 12A, 12B, 12C
    estate = ("cream walls on a dark red plinth, a brown sheet band on top that rises over the balcony towers, red stair strips with sheet canopies. "
              "Seen: parts of it from ul. ks. Skorupki (2012), from the estate road by the garages (2024) and from the lawn in between. The order of windows, stairs and balconies is only near the truth.")
    o = _School(h)
    m = _Mansard(o, kit)
    m.arm(23.0, 31.3, 0.0, 14.6, 11.0)
    m.arm(21.9, 32.6, 14.5, 28.2, 13.6)
    m.arm(21.9, 32.1, 28.1, 56.2, 16.4)
    m.arm(1.2, 26.0, 56.0, 66.2, 16.4)
    for d, high in ((7.0, 11.0), (21.0, 13.6), (34.5, 16.4), (48.0, 16.4)):
        m.stair("left", 21.9 if d > 14 else 23.0, d, high)
    m.windows("left", 23.0, [2.6, 4.6, 10.8, 13.0], 11.0)
    m.windows("left", 21.9, [16.6, 18.6, 24.2, 26.6], 13.6)
    m.windows("left", 21.9, [30.0, 32.0, 38.0, 41.0, 44.2, 51.2, 53.8], 16.4)
    for d, high, line in ((3.4, 11.0, 31.3), (10.6, 11.0, 31.3), (18.0, 13.6, 32.6), (25.0, 13.6, 32.6), (31.5, 16.4, 32.1), (39.5, 16.4, 32.1), (43.6, 16.4, 32.1), (52.0, 16.4, 32.1)):
        m.tower("right", line, d, high)
    m.windows("right", 32.1, [35.5, 47.8], 16.4)
    m.stair("front", 56.0, 9.0, 16.4)
    m.windows("front", 56.0, [2.9, 5.6, 12.4, 15.2, 18.6], 16.4)
    for t in (4.0, 10.4, 16.8, 22.8):
        m.tower("back", 66.2, t, 16.4)
    m.windows("back", 66.2, [7.2, 13.6], 16.4)
    o.text("front", 0.0, 27.15, 3.6, 0.6, "KS. SKORUPKI 12A", "#4a4038", out=0.05)
    add(o, 245792408, "Blok na osiedlu, ul. ks. Skorupki 12A", [22.9820127, 53.8416810], [[23.0, 31.3, 0, 14.6], [21.9, 32.6, 14.5, 28.2], [21.9, 32.1, 28.1, 56.2], [1.2, 26.0, 56.0, 66.2]], m.colors(),
        "an arm 10 m wide and 56 m long that steps up from 11 to 13.6 and 16.4 m, and a cross arm 25 x 10 m, 16.4 m high.",
        "an angled block that grows from three to five storeys: " + estate, "1990s by its forms.", base=0.0, frame_turn_deg=21)

    o = _School(h)
    m = _Mansard(o, kit)
    m.arm(12.1, 38.6, 0.0, 10.9, 13.6)
    m.arm(38.5, 52.4, 0.0, 10.4, 11.0)
    m.arm(0.8, 12.2, 6.0, 45.0, 16.5)
    m.arm(11.5, 28.0, 40.0, 49.8, 13.6)
    for t, high in ((18.0, 13.6), (32.0, 13.6), (45.6, 11.0)):
        m.stair("front", 0.0, t, high)
    m.windows("front", 0.0, [14.0, 21.6, 24.6, 28.0, 35.6], 13.6)
    m.windows("front", 0.0, [41.0, 49.6], 11.0)
    for t, high, line in ((16.0, 13.6, 10.9), (24.0, 13.6, 10.9), (28.4, 13.6, 10.9), (35.6, 13.6, 10.9), (42.6, 11.0, 10.4), (49.4, 11.0, 10.4)):
        m.tower("back", line, t, high)
    m.windows("back", 10.9, [20.0, 32.0], 13.6)
    for d in (15.0, 29.0):
        m.stair("right", 12.2, d, 16.5)
    m.windows("right", 12.2, [18.4, 21.4, 25.2, 32.6, 35.8], 16.5)
    for d in (10.0, 16.0, 25.0, 31.0, 40.5):
        m.tower("left", 0.8, d, 16.5)
    m.windows("left", 0.8, [20.4, 35.6], 16.5)
    m.stair("front", 40.0, 19.0, 13.6)
    m.windows("front", 40.0, [15.0, 23.4, 26.2], 13.6)
    for t in (16.0, 24.0):
        m.tower("back", 49.8, t, 13.6)
    m.windows("back", 49.8, [20.0], 13.6)
    o.text("right", 52.4, 5.2, 3.6, 0.6, "KS. SKORUPKI 12B", "#4a4038", out=0.05)
    add(o, 245792403, "Blok na osiedlu, ul. ks. Skorupki 12B", [22.9826003, 53.8414426], [[12.1, 38.6, 0, 10.9], [38.5, 52.4, 0, 10.4], [0.8, 12.2, 6.0, 45.0], [11.5, 28.0, 40.0, 49.8]], m.colors(),
        "a front arm 40 x 10.9 m, 11 to 13.6 m high, a side arm 11.4 x 39 m, 16.5 m high, a short rear arm 13.6 m high.",
        "a block round three sides of a yard: " + estate, "1990s by its forms.", base=0.0)

    o = _School(h)
    m = _Mansard(o, kit)
    m.arm(0.3, 10.4, 0.4, 24.4, 16.4)
    m.arm(1.6, 13.2, 23.9, 28.8, 14.0)
    m.arm(12.9, 40.2, 24.1, 34.0, 16.4)
    m.arm(9.8, 13.3, 22.8, 28.8, 16.4)
    for d in (6.5, 17.5):
        m.stair("right", 10.4, d, 16.4)
    m.windows("right", 10.4, [2.6, 9.8, 12.2, 14.4, 20.8], 16.4)
    for d in (3.4, 9.6, 14.2, 20.6):
        m.tower("left", 0.3, d, 16.4)
    m.windows("left", 0.3, [6.6, 17.4], 16.4)
    for t in (19.0, 32.0):
        m.stair("front", 24.1, t, 16.4)
    m.windows("front", 24.1, [15.6, 22.4, 25.4, 28.4, 35.4, 38.2], 16.4)
    for t in (16.0, 22.6, 30.6, 37.0):
        m.tower("back", 34.0, t, 16.4)
    m.windows("back", 34.0, [19.4, 25.6, 27.6, 33.8], 16.4)
    add(o, 245792406, "Blok na osiedlu, ul. ks. Skorupki 12C", [22.9826925, 53.8414051], [[0.3, 10.4, 0.4, 24.4], [1.6, 13.2, 23.9, 28.8], [12.9, 40.2, 24.1, 34.0], [9.8, 13.3, 22.8, 28.8]], m.colors(),
        "two arms, 10 x 24 m and 27 x 10 m, 16.4 m high, five storeys.",
        "an L-shaped block at the back of the estate: " + estate, "1990s by its forms.", base=0.0, frame_turn_deg=38)

    # --- 15 to 31, the detached houses
    log = "pre-1940 looks plausible: a log house on the old building line with the ridge along the street."
    cube = "1960s to 1980s cube by its shape."

    def sides(o, left, right, cols, lows, width=1.2, high=1.4, frame=white, **more):
        many(o, "left", left, cols, width, lows, high, frame, **more)
        many(o, "right", right, cols, width, lows, high, frame, **more)

    o = _School(h)
    wall, sheet = "#d3d2cd", "#a3403a"
    o.body(0, 6.6, 0, 9.0, 3.5, plinth_m=0.5)
    o.body(0, 6.6, 8.9, 11.9, 2.7, plinth_m=0.4)
    o.roof("gable", "parallel", (0, 6.6, 0, 9.0), 3.6, 7.0, 0.35, color=sheet, gable=wall, verge_m=0.25)
    lean(o, "back", 9.0, 11.9, 0, 6.6, 3.5, 2.75, sheet, 0.2)
    _gablet(o, 2.2, 5.8, 0.3, 3.8, 3.5, 5.4, 6.6, "#eceae5", sheet, 0.3)
    for t in (3.2, 4.8):
        pane(o, "front", 0.3, t - 0.5, t + 0.5, 4.1, 5.3)
    for t in (2.6, 4.2):
        pane(o, "front", 0, t - 0.65, t + 0.65, 1.2, 2.5)
    sides(o, 0, 6.6, [2.4, 6.4], [1.2])
    leaf(o, "back", 11.9, 3.2, 0.9, 0.3, 2.3, brown)
    stack(o, 1.2, 4.6, 6.3, 7.9, (0.6, 0.6), "#a5573f")
    add(o, 244878315, "Jasnoszary domek, ul. ks. Skorupki 15", [22.9819294, 53.8417147], [[0, 6.6, 0, 9.0], [0, 6.6, 8.9, 11.9]],
        dict(wall=wall, roof=sheet, plinth="#7a4236"), "6.6 x 11.9 m, eaves 3.6 m, ridge 7 m along the street, a gabled dormer to 6.6 m.",
        "a small house in light grey siding with a red sheet roof and a white-fronted gabled dormer. Seen: the front." + old + unseen, "pre-1940 size and place on the line, but siding, roof and dormer are new.")

    o = _School(h)
    wall, brick, sheet = "#e8e6df", "#a0563f", "#3f6a50"
    o.body(0, 5.7, 0, 12.2, 4.7, plinth_m=0.3)
    o.body(5.6, 8.9, 1.5, 10.1, 4.7, plinth_m=0.3)
    o.roof("half_hip", "parallel", (0, 8.9, 0, 10.4), 4.8, 9.6, 0.4, color=sheet, gable=wall, hip_from=0.68)
    for side, a, b in (("front", 0, 8.9), ("left", 0, 10.1), ("right", 1.5, 10.1)):
        o.field(side, a, b, 0.3, 1.9, brick, pattern="brick")
    o.block(3.0, 5.9, 1.3, 4.5, 5.4, 7.4, "#4a3528", sheet)
    o.roof("hip", "perpendicular", (2.9, 6.0, 1.2, 5.6), 7.4, 8.4, 0.25, color=sheet)
    pane(o, "front", 1.3, 3.7, 5.2, 6.0, 7.2, "#3c3a38")
    pane(o, "front", 0, 1.2, 2.6, 2.0, 3.4, "#3c3a38")
    pane(o, "front", 0, 3.4, 4.8, 2.0, 3.4, "#3c3a38")
    leaf(o, "front", 1.5, 7.2, 0.95, 0.4, 2.5, "#3c3a38", "#3c3a38", steps=2)
    sides(o, 0, 8.9, [3.6, 7.4], [2.0, 5.2], frame="#3c3a38")
    many(o, "back", 12.2, [1.6, 4.2], 1.2, [2.0], 1.4, "#3c3a38")
    stack(o, 6.6, 5.6, 8.9, 10.5, (0.8, 0.6), "#a5573f")
    add(o, 244878314, "Dom z zielonym dachem, ul. ks. Skorupki 16", [22.9821203, 53.8416373], [[0, 5.7, 0, 12.2], [5.6, 8.9, 1.5, 10.1]],
        dict(wall=wall, roof=sheet, plinth="#7a4232"), "8.9 x 12.2 m, the left part 1.5 m forward, eaves 4.8 m, ridge 9.6 m along the street with clipped ends.",
        "a house with a steep green sheet roof with clipped gables, a hipped dormer of dark wood, white walls over a brick base. Seen: the front." + old + unseen, "1990s to 2000s by its forms.")

    o = _School(h)
    wall, sheet = "#d6d0c4", "#6d5348"
    o.body(0, 9.0, 1.9, 14.1, 5.8, plinth_m=0.5)
    o.body(0, 4.8, 0, 2.0, 3.6, plinth_m=0.5)
    o.block(0, 9.0, 1.9, 6.2, 5.7, 7.7, wall)
    slope(o, -0.3, 9.3, 1.5, 6.4, 7.9, 10.0, wall, sheet, floor=7.6)
    slope(o, -0.3, 9.3, 14.5, 6.4, 5.9, 9.9, wall, sheet, floor=5.7)
    o.block(-0.2, 5.0, -0.3, 1.9, 3.5, 3.7, sheet)
    pane(o, "front", 0, 1.0, 2.6, 1.2, 2.6)
    leaf(o, "front", 0, 3.8, 0.95, 0.4, 2.5, "#6a4634", brown, steps=2)
    pane(o, "front", 1.9, 6.0, 7.8, 1.2, 2.7)
    for t in (2.4, 6.9):
        pane(o, "front", 1.9, t - 0.8, t + 0.8, 4.9, 6.4)
    sides(o, 0, 9.0, [5.0, 9.6], [1.2, 4.1])
    many(o, "back", 14.1, [2.4, 6.6], 1.4, [1.2, 3.9], 1.3)
    stack(o, 5.0, 8.0, 9.0, 10.9, (0.9, 0.6), "#8f8b84")
    add(o, 244878317, "Dom, ul. ks. Skorupki 17", [22.9821393, 53.8416296], [[0, 9.0, 1.9, 14.1], [0, 4.8, 0, 2.0]],
        dict(wall=wall, roof=sheet, plinth="#8a8378"), "9 x 12.2 m, street eaves 7.9 m, ridge 10 m, the long rear slope falls to 5.9 m, a flat porch in front.",
        "a two-storey house that Street View shows blurred. The shape comes from the survey; colours, windows and the door are estimates.", "1960s to 1990s by its shape.")

    o = _School(h)
    wall, dark = "#c98f80", "#4d4340"
    o.body(0, 8.0, 0, 9.5, 7.6, plinth_m=0.6)
    o.roof("gable", "parallel", (0, 8.0, 0, 9.5), 7.8, 9.6, 0.4, color=dark, gable=wall, verge_m=0.3)
    o.box("front", 0, -0.3, 8.3, 0, 0.42, 7.6, 7.85, dark)
    for low in (1.4, 4.6):
        pane(o, "front", 0, 2.1, 3.6, low, low + 1.4, panes=3)
    pane(o, "front", 0, 6.0, 6.8, 4.9, 5.8)
    leaf(o, "front", 0, 6.35, 0.95, 0.7, 2.8, "#6a4634", brown)
    o.box("front", 0, 5.5, 7.2, 0, 1.0, 3.0, 3.12, dark)
    stairs(o, "front", 0, 5.6, 7.1, 1.6, 0.7, 4, "#a9a49b")
    sides(o, 0, 8.0, [2.8, 6.8], [1.4, 4.6])
    many(o, "back", 9.5, [2.2, 5.8], 1.5, [1.4, 4.6], 1.4)
    stack(o, 4.6, 5.2, 9.0, 10.7, (1.0, 0.5), "#a5573f")
    add(o, 244878320, "Łososiowy dom, ul. ks. Skorupki 18", [22.9822558, 53.8415823], [[0, 8.0, 0, 9.5]],
        dict(wall=wall, roof=dark, plinth="#6d4a3c"), "8 x 9.5 m, eaves 7.8 m, low ridge 9.6 m.", "a salmon-pink two-storey cube with a dark roof edge and a brown door under a small canopy. Seen: the front." + old + unseen, cube)

    o = _School(h)
    wall, sheet = "#d5b9a8", "#7a4238"
    o.body(0, 8.2, 0, 6.4, 7.2, plinth_m=0.5)
    o.roof("gable", "parallel", (0, 8.2, 0, 6.4), 7.3, 9.1, 0.4, color=sheet, gable=wall, verge_m=0.3)
    o.box("front", 0, 0, 8.2, 0, 0.04, 3.5, 3.85, "#8a5a44")
    for low in (1.3, 4.7):
        pane(o, "front", 0, 1.1, 2.5, low, low + 1.4)
        pane(o, "front", 0, 5.9, 7.2, low, low + 1.4)
    leaf(o, "front", 0, 4.2, 0.95, 0.4, 2.5, "#6a4634", brown, steps=2)
    leaf(o, "front", 0, 4.2, 0.9, 3.95, 6.1, "#4a555b")
    balcony(o, "front", 0, 3.0, 7.6, 1.3, 3.9, "#7a4a32", "#b9b1a4", solid="#7a4a32")
    for t in (3.15, 7.45):
        o.block(t - 0.07, t + 0.07, -1.25, -1.11, 0, 3.7, white)
    sides(o, 0, 8.2, [3.2], [1.3, 4.7])
    many(o, "back", 6.4, [2.0, 6.0], 1.3, [1.3, 4.7], 1.4)
    stack(o, 5.4, 3.4, 8.5, 10.2, (0.9, 0.5), "#a5573f")
    add(o, 244878321, "Dom z brązowym balkonem, ul. ks. Skorupki 19", [22.9823507, 53.8415438], [[0, 8.2, 0, 6.4]],
        dict(wall=wall, roof=sheet, plinth="#7a5a4a"), "8.2 x 6.4 m, eaves 7.3 m, ridge 9.1 m along the street.",
        "a beige-pink two-storey house with a long balcony of brown boards on white posts. Seen: the left two thirds of the front; a spruce hides the right end, its windows are estimates." + old + unseen, cube)

    o = _School(h)
    wood, sheet, dark = "#d3ab52", "#6a4638", "#4a3024"
    o.body(0, 15.7, 0, 10.6, 3.5, plinth_m=0.5, pattern="timber")
    o.body(2.3, 8.0, 10.5, 13.5, 2.8, plinth_m=0.4, pattern="timber")
    o.roof("gable", "parallel", (0, 15.7, 0, 10.6), 3.6, 7.8, 0.45, color=sheet, gable=wood, verge_m=0.35, pattern="timber_upright")
    lean(o, "back", 10.6, 13.5, 2.3, 8.0, 3.7, 2.9, sheet, 0.2)
    for t in (1.8, 4.3, 11.8, 14.2):
        pane(o, "front", 0, t - 0.5, t + 0.5, 1.25, 2.65, casing=white, wide=0.1)
        for s in (-1, 1):                                                               # shutters
            o.box("front", 0, t + s * 0.9 - 0.25, t + s * 0.9 + 0.25, 0, 0.08, 1.15, 2.75, white)
    for t in (0.1, 15.6):
        o.box("front", 0, t - 0.12, t + 0.12, 0, 0.06, 0.5, 3.4, white)
    o.block(6.4, 9.6, -1.8, 0, -0.5, 0.6, "#9a948a")                                        # carved porch
    o.roof("gable", "perpendicular", (6.3, 9.7, -1.9, 1.0), 3.2, 4.6, 0.25, color=sheet, gable=dark, verge_m=[0.25, 0.0], pattern="timber_upright")
    for t in (6.5, 7.4, 8.6, 9.5):
        o.block(t - 0.07, t + 0.07, -1.75, -1.61, 0.6, 3.25, dark)
    for a, b in ((6.5, 7.4), (8.6, 9.5)):
        o.rail("front", -1.6, a, b, 0.08, 0.6, dark, 0.95, 0.12)
        o.shape("front", -1.6, [(a, 3.2), (a, 2.75), ((a + b) / 2, 3.02), (b, 2.75), (b, 3.2)], dark, out=0.15, rows=6)
    for t in (6.5, 9.5):
        o.rail("left" if t < 8 else "right", t, -1.6, 0, 0, 0.6, dark, 0.95, 0.12)
    leaf(o, "front", 0, 8.0, 1.1, 0.6, 2.7, "#5a3a2a", white)
    for k in range(3):
        o.block(7.4, 8.6, -1.8 - 0.3 * (3 - k), -1.75, -0.5, 0.15 * (k + 1), "#a9a49b")
    sides(o, 0, 15.7, [2.8, 7.4], [1.25], casing=white, wide=0.1)
    for side, line in (("left", 0), ("right", 15.7)):
        pane(o, side, line, 4.6, 5.8, 4.5, 5.8, casing=white, wide=0.1)
    many(o, "back", 10.6, [1.2, 10.4, 13.4], 1.0, [1.25], 1.4, casing=white, wide=0.1)
    o.rail("front", 0.1, 0.3, 6.0, 0, 3.85, dark, 0.3, 0.5)
    o.rail("front", 0.1, 10.0, 15.4, 0, 3.85, dark, 0.3, 0.5)
    stack(o, 8.0, 5.3, 7.2, 8.9, (1.6, 0.6), "#a5573f")
    add(o, 244878319, "Żółty drewniany dom z rzeźbionym gankiem, ul. ks. Skorupki 20", [22.9824827, 53.8414903], [[0, 15.7, 0, 10.6], [2.3, 8.0, 10.5, 13.5]],
        dict(wall=wood, roof=sheet, plinth="#9a948a"), "15.7 x 10.6 m, eaves 3.6 m, ridge 7.8 m along the street, a low rear wing.",
        "a long yellow log house with white shuttered windows, white corner boards, a dark carved porch in the middle on a pebbled base and a wide chimney on the ridge. Seen: the whole front." + old + unseen, log)

    o = _School(h)
    wall, casing, sheet = "#e0bd55", "#8f9a8c", "#96472f"
    o.body(0, 12.6, 0, 11.0, 3.4, plinth_m=1.15)
    o.roof("gable", "parallel", (0, 12.6, 0, 11.0), 3.5, 7.5, 0.4, color=sheet, gable=wall, verge_m=0.2)
    for t in (1.85, 3.55, 8.5, 10.3):
        pane(o, "front", 0, t - 0.45, t + 0.45, 1.4, 2.85, casing=casing, wide=0.14)
    leaf(o, "front", 0, 5.95, 1.0, 0.75, 2.6, "#7d8678", casing)
    o.box("front", 0, 5.92, 5.98, 0.09, 0.13, 0.75, 2.6, "#5d665a")
    for s in (-1, 1):                                                                   # chevron boards of the double door
        for k in range(6):
            o.stroke("front", 0, [(5.95 + s * 0.06, 0.95 + 0.27 * k), (5.95 + s * 0.45, 1.15 + 0.27 * k)], 0.03, "#5d665a", 0.09, 0.12)
    pane(o, "front", 0, 5.5, 6.4, 2.7, 3.0, casing, panes=3)
    stairs(o, "front", 0, 5.2, 6.7, 1.5, 0.75, 5, "#a5a29b")
    sides(o, 0, 12.6, [2.6, 7.6], [1.4], 1.0, 1.45, casing=casing, wide=0.14)
    for side, line in (("left", 0), ("right", 12.6)):
        pane(o, side, line, 5.0, 6.0, 4.5, 5.7, casing=casing, wide=0.12)
    many(o, "back", 11.0, [2.4, 6.2, 10.0], 1.0, [1.4], 1.4)
    stack(o, 6.2, 5.2, 6.9, 8.5, (0.9, 0.6), "#a5573f")
    add(o, 244878316, "Żółty dom z podwójnymi drzwiami, ul. ks. Skorupki 21", [22.9825872, 53.8414479], [[0, 12.6, 0, 11.0]],
        dict(wall=wall, roof=sheet, plinth="#8d8a84"), "12.6 x 11 m, eaves 3.5 m, ridge 7.5 m along the street, plinth 1.15 m.",
        "a low symmetrical house in yellow plaster with grey-green window surrounds, a double door of chevron boards with a transom up concrete steps, and a rusty red sheet roof. Seen: the whole front." + old + unseen,
        "pre-1940 looks plausible: the axis of the door, the chevron door leaves and the high plinth.")

    o = _School(h)
    wall, tile = "#c5cfae", "#6a4a3c"
    o.body(0, 7.5, 0, 7.5, 3.1, plinth_m=0.4)
    o.roof("gable", "parallel", (0, 7.5, 0, 7.5), 3.2, 6.3, 0.35, color=tile, gable=wall, verge_m=0.25)
    for t in (2.3, 5.2):
        pane(o, "front", 0, t - 0.5, t + 0.5, 1.2, 2.4)
    sides(o, 0, 7.5, [2.2, 5.4], [1.2], 1.0, 1.2)
    leaf(o, "back", 7.5, 3.6, 0.9, 0.3, 2.3, brown, steps=1)
    stack(o, 0.6, 3.75, 5.7, 7.2, (0.6, 0.6), "#a5573f")
    add(o, 244878779, "Mały seledynowy domek, ul. ks. Skorupki 22", [22.9826986, 53.8414026], [[0, 7.5, 0, 7.5]],
        dict(wall=wall, roof=tile, plinth="#8a8f7c"), "7.5 x 7.5 m, eaves 3.2 m, ridge 6.3 m along the street.",
        "a small pale green house with a brown tiled roof and two small windows. Seen: the front." + unseen, "pre-1940 to 1950s by size and place.")

    o = _School(h)
    wood, sheet = "#b98336", "#9a9490"
    o.body(0, 12.3, 0, 8.8, 3.5, plinth_m=0.4, pattern="timber_upright")
    o.body(3.2, 8.9, 8.7, 14.4, 3.0, plinth_m=0.3, pattern="timber_upright")
    o.roof("gable", "parallel", (0, 12.3, 0, 8.8), 3.6, 6.9, 0.4, color=sheet, gable=wood, verge_m=0.3, pattern="timber_upright")
    o.roof("gable", "perpendicular", (3.2, 8.9, 7.0, 14.4), 3.1, 4.9, 0.3, color=sheet, gable=wood, verge_m=[0.0, 0.3], pattern="timber_upright")
    for t in (2.1, 3.7, 7.9, 10.4):
        pane(o, "front", 0, t - 0.5, t + 0.5, 1.2, 2.55, casing=white, wide=0.1)
    sides(o, 0, 12.3, [2.6, 6.2], [1.2], 1.0, 1.35, casing=white, wide=0.1)
    for side, line in (("left", 0), ("right", 12.3)):
        pane(o, side, line, 3.9, 4.9, 4.3, 5.4, casing=white, wide=0.1)
    leaf(o, "right", 8.9, 11.5, 0.95, 0.4, 2.4, brown, steps=2)
    many(o, "back", 14.4, [6.0], 1.0, [1.2], 1.3)
    stack(o, 5.9, 4.4, 6.3, 7.9, (0.8, 0.6), "#a5573f")
    add(o, 244878766, "Drewniany dom w kolorze ochry, ul. ks. Skorupki 23", [22.9827777, 53.8413705], [[0, 12.3, 0, 8.8], [3.2, 8.9, 8.7, 14.4]],
        dict(wall=wood, roof=sheet, plinth="#8a8378"), "12.3 x 8.8 m, eaves 3.6 m, ridge 6.9 m along the street, a rear wing to 4.9 m.",
        "an old wooden house in ochre upright boards with four white windows and a silvery sheet roof with rust. Seen: the front." + unseen, log)

    o = _School(h)
    wall, sheet = "#e3d8bd", "#6a463a"
    o.body(0, 7.5, 0, 9.9, 6.8, plinth_m=0.5)
    o.body(0, 4.8, 9.8, 15.6, 6.8, plinth_m=0.5)
    o.roof("gable", "parallel", (0, 7.5, 0, 11.0), 6.9, 9.8, 0.35, color=sheet, gable=wall, verge_m=0.1)
    slope(o, -0.2, 5.0, 16.0, 9.0, 7.9, 8.9, wall, sheet, floor=6.7)
    for t in (2.2, 5.3):
        pane(o, "front", 0, t - 0.65, t + 0.65, 4.4, 5.8)
        pane(o, "front", 0, t - 0.65, t + 0.65, 1.2, 2.6)
    many(o, "left", 0, [3.0, 7.0, 12.0], 1.2, [1.2, 4.4], 1.4)
    many(o, "back", 15.6, [2.4], 1.4, [1.2, 4.4], 1.4)
    leaf(o, "back", 9.9, 6.2, 0.95, 0.4, 2.5, brown, steps=2)
    for t in (2.2, 5.6):
        stack(o, t, 5.5, 9.1, 11.0, (0.9, 0.6), "#a5573f")
    add(o, 244878765, "Kremowy piętrowy dom, ul. ks. Skorupki 24", [22.9828396, 53.8413454], [[0, 7.5, 0, 9.9], [0, 4.8, 9.8, 15.6]],
        dict(wall=wall, roof=sheet, plinth="#8a8378"), "7.5 x 9.9 m, eaves 6.9 m, ridge 9.8 m along the street, a rear wing 4.8 m wide.",
        "a cream two-storey house with a brown sheet roof, two chimneys and a blank right wall. Seen: the upper floor over a row of thujas; the ground floor is an estimate." + unseen, "1930s to 1960s by its shape.")

    o = _School(h)
    wall, sheet = "#d8ccb6", "#6f2f36"
    o.body(0, 11.3, 0, 7.6, 3.7, plinth_m=0.5, pattern="timber")
    o.roof("gable", "parallel", (0, 11.3, 0, 7.6), 3.8, 7.0, 0.35, color=sheet, gable=wall, verge_m=0.25, pattern="timber")
    for a, b in ((1.7, 3.2), (8.7, 10.2)):
        pane(o, "front", 0, a, b, 1.3, 2.7, casing=brown, wide=0.12)
    o.block(4.6, 8.5, -1.5, 0, -0.5, 0.45, "#9a948a")
    lean(o, "front", 0, -1.6, 4.4, 8.7, 3.65, 2.8, sheet, 0.15)
    for t in (4.75, 6.0, 7.1, 8.35):
        o.block(t - 0.07, t + 0.07, -1.45, -1.31, 0.45, 2.85, brown)
    o.rail("front", -1.35, 4.75, 6.0, 0, 0.45, brown, 0.9, 0.14)
    o.rail("front", -1.35, 7.1, 8.35, 0, 0.45, brown, 0.9, 0.14)
    leaf(o, "front", 0, 6.55, 1.0, 0.45, 2.5, brown, steps=0)
    stairs(o, "front", -1.5, 6.0, 7.1, 0.9, 0.4, 3, "#a9a49b")
    sides(o, 0, 11.3, [2.2, 5.4], [1.3], 1.0, 1.4, casing=brown, wide=0.1)
    many(o, "back", 7.6, [2.2, 5.6, 9.0], 1.1, [1.3], 1.4)
    stack(o, 6.3, 4.2, 6.4, 8.0, (0.7, 0.6), "#4a403b")
    add(o, 244878776, "Beżowy dom z gankiem, ul. ks. Skorupki 24", [22.9830303, 53.8412681], [[0, 11.3, 0, 7.6]],
        dict(wall=wall, roof=sheet, plinth="#8a8378"), "11.3 x 7.6 m, eaves 3.8 m, ridge 7 m along the street.",
        "a low symmetrical house in beige siding with a burgundy sheet roof and an open porch on posts in the middle. Seen: the whole front. It bears the same number on the map as its neighbour." + unseen, log + " The siding is new.")

    o = _School(h)
    wall = "#cdbfae"
    o.body(0, 7.5, 0, 9.4, 7.7, plinth_m=0.5)
    slope(o, -0.3, 7.8, -0.35, 5.0, 7.9, 8.7, wall, "#5a5552", floor=7.6)
    slope(o, -0.3, 7.8, 9.75, 5.0, 7.4, 8.7, wall, "#5a5552", floor=7.3)
    pane(o, "front", 0, 1.8, 3.1, 4.6, 6.0)
    pane(o, "front", 0, 4.3, 6.2, 4.6, 6.0, panes=3)
    pane(o, "front", 0, 4.3, 6.2, 1.4, 2.8, panes=3)
    leaf(o, "front", 0, 2.55, 0.95, 0.8, 2.9, "#6a4634", brown)
    o.box("front", 0, 1.8, 3.4, 0, 1.0, 3.05, 3.17, "#5a5552")
    o.block(1.9, 3.3, -1.2, 0, -0.5, 0.8, "#a9a49b")
    flight(o, 0.6, 1.9, -1.2, 0, 0.0, 0.8, 4, "#a9a49b")
    o.box("front", 0, 7.2, 7.32, 0.02, 0.14, 0, 7.7, "#a5393a")
    sides(o, 0, 7.5, [2.8, 6.6], [1.4, 4.6])
    many(o, "back", 9.4, [2.2, 5.4], 1.5, [1.4, 4.6], 1.4)
    stack(o, 3.8, 5.2, 8.4, 9.6, (1.0, 0.5), "#a5573f")
    add(o, 244878769, "Beżowa kostka, ul. ks. Skorupki 25", [22.9829849, 53.8412865], [[0, 7.5, 0, 9.4]],
        dict(wall=wall, roof="#5a5552", plinth="#8a7a6a"), "7.5 x 9.4 m, street eaves 7.9 m, an almost level roof to 8.7 m.",
        "a beige two-storey cube, the door under a small canopy with steps at its side, a red downpipe. Seen: the front." + unseen, cube)

    o = _School(h)
    wall, tile = "#e2d8c2", "#4d3a33"
    o.body(0, 11.1, 0, 9.1, 3.6, plinth_m=0.5, pattern="timber")
    o.body(2.4, 8.6, 9.0, 12.1, 3.0, plinth_m=0.4)
    o.roof("gable", "parallel", (0, 11.1, 0, 9.1), 3.7, 7.7, 0.4, color=tile, gable=wall, verge_m=0.3, pattern="timber")
    lean(o, "back", 9.1, 12.1, 2.4, 8.6, 3.9, 3.05, tile, 0.2)
    for t, w in ((0.85, 0.7), (2.7, 1.1), (7.5, 1.1), (9.6, 1.1)):
        pane(o, "front", 0, t - w / 2, t + w / 2, 1.3, 2.65, casing=brown, wide=0.1, panes=1 if w < 1 else 2)
    leaf(o, "front", 0, 5.1, 1.0, 0.5, 2.6, white, steps=3)
    for t in (3.2, 8.6):
        skylight(o, "front", 0, t, 1.9, 3.0, 3.7, 0.88)
    o.rail("front", 0.1, 0.3, 10.8, 0, 3.95, "#3c302b", 0.28, 0.5)
    sides(o, 0, 11.1, [2.4, 6.4], [1.3], 1.0, 1.35, casing=brown, wide=0.1)
    for side, line in (("left", 0), ("right", 11.1)):
        pane(o, side, line, 4.0, 5.1, 4.5, 5.8, casing=brown, wide=0.1)
    many(o, "back", 12.1, [4.0, 7.0], 1.2, [1.2], 1.3)
    stack(o, 7.3, 4.6, 7.1, 8.8, (0.9, 0.6), "#c9a055")
    add(o, 244878773, "Kremowy dom z brązowymi oknami, ul. ks. Skorupki 26", [22.9832214, 53.8411905], [[0, 11.1, 0, 9.1], [2.4, 8.6, 9.0, 12.1]],
        dict(wall=wall, roof=tile, plinth="#8a7a64"), "11.1 x 9.1 m, eaves 3.7 m, ridge 7.7 m along the street, a low rear part.",
        "a low house in cream siding with brown window casings, a white door in the middle, a dark tiled roof with two roof windows and a yellow brick chimney. Seen: the whole front." + unseen, log + " Siding and roof are new.")

    o = _School(h)
    wall, tile = "#ded4bd", "#4d3a33"
    o.body(0, 9.2, 1.5, 13.5, 3.8, plinth_m=0.5, pattern="timber")
    o.body(3.0, 6.1, 0, 1.6, 3.4, plinth_m=0.5, pattern="timber")
    o.roof("gable", "parallel", (0, 9.2, 1.5, 12.5), 3.9, 7.7, 0.4, color=tile, gable=wall, verge_m=0.3, pattern="timber")
    o.block(2.0, 7.2, 1.9, 5.8, 3.8, 6.7, wall, tile)
    o.block(1.8, 7.4, 1.6, 6.2, 6.7, 6.9, tile, tile)
    o.block(2.95, 6.15, -0.05, 1.9, 3.35, 3.55, "#8f8a82", "#8f8a82")
    o.rail("front", 0, 3.05, 6.05, -0.05, 3.55, "#3c3735", 1.0, 0.14)
    pane(o, "front", 1.9, 3.1, 6.1, 3.9, 6.1, panes=3)
    leaf(o, "front", 0, 4.55, 1.0, 0.5, 2.7, "#6a4634", brown, steps=3)
    for t in (3.5, 5.6):
        pane(o, "front", 0, t - 0.25, t + 0.25, 1.0, 2.7, brown, panes=1)
    for t in (1.5, 7.7):
        pane(o, "front", 1.5, t - 0.65, t + 0.65, 1.3, 2.7)
    sides(o, 0, 9.2, [4.0, 8.0], [1.3], 1.1, 1.4)
    for side, line in (("left", 0), ("right", 9.2)):
        pane(o, side, line, 6.5, 7.7, 4.6, 5.9)
    many(o, "back", 13.5, [2.4, 6.8], 1.3, [1.3], 1.4)
    stack(o, 7.9, 7.4, 7.0, 8.7, (0.8, 0.6), "#c9a055")
    add(o, 244878768, "Kremowy dom z balkonem nad gankiem, ul. ks. Skorupki 28", [22.9834360, 53.8411035], [[0, 9.2, 1.5, 13.5], [3.0, 6.1, 0, 1.6]],
        dict(wall=wall, roof=tile, plinth="#8a7a64"), "9.2 x 12 m, eaves 3.9 m, ridge 7.7 m along the street, a porch 1.5 m forward, a wide flat dormer to 6.9 m.",
        "a cream house with a projecting porch, a balcony on top of it and a wide dormer behind. Seen: the whole front." + unseen, "pre-1940 core possible, dormer, siding and roof are new.")

    o = _School(h)
    wall, tile = "#eceae5", "#a34a38"
    o.body(0, 12.3, 0, 8.4, 7.6, plinth_m=0.5)
    o.body(8.4, 12.3, 8.3, 11.6, 7.6, plinth_m=0.5)
    o.body(0, 8.5, 8.3, 11.6, 6.5, plinth_m=0.5)
    o.roof("hip", "parallel", (0, 12.3, 0, 10.4), 7.8, 11.3, 0.45, color=tile)
    slope(o, -0.2, 8.5, 12.0, 8.0, 6.7, 8.8, wall, tile, floor=6.4)
    o.roof("hip", "perpendicular", (8.2, 12.5, 4.0, 11.6), 7.8, 10.6, 0.4, color=tile)
    _gablet(o, 4.9, 9.4, -0.1, 5.0, 7.5, 8.9, 11.2, wall, tile, 0.35)
    leaf(o, "front", -0.1, 7.15, 1.5, 7.75, 9.8, "#4a555b")
    balcony(o, "front", -0.1, 6.0, 8.3, 0.9, 7.7, "#5d6266", "#c9c8c4", solid="#9fb4bc")
    balcony(o, "front", 0, 0.1, 10.1, 1.5, 4.0, "#5d6266", "#c9c8c4", solid="#9fb4bc")
    for a, b in ((1.0, 3.0), (5.6, 7.8)):
        pane(o, "front", 0, a, b, 4.05, 6.3, panes=3)
    pane(o, "front", 0, 10.3, 11.6, 4.8, 6.2)
    _arched(o, "front", 0, 0.8, 3.3, 0.4, 3.0, "#d5d2cb", rise=0.7, bars=0)
    pane(o, "front", 0, 5.0, 7.4, 1.0, 2.7, panes=3)
    o.box("front", 0, 9.4, 11.8, 0, 0.04, 0.5, 3.2, "#b9b4ab")
    leaf(o, "front", 0, 10.6, 1.1, 0.5, 2.7, "#6a4634", brown)
    stairs(o, "front", 0, 9.5, 11.7, 1.7, 0.5, 3, "#a9a49b")
    o.block(0, 4.0, -2.4, 0, -0.5, 0.35, "#b5afa5")
    for t in (0.2, 4.3):
        o.block(t - 0.12, t + 0.12, -1.45, -1.2, 0, 3.8, wall)
    skylight(o, "front", 0, 3.9, 1.0, 1.9, 7.8, 0.67)
    sides(o, 0, 12.3, [2.8, 6.4], [1.2, 4.6])
    many(o, "back", 11.6, [2.4, 6.0, 10.4], 1.4, [1.2, 4.4], 1.4)
    stack(o, 9.8, 6.0, 10.6, 12.2, (0.9, 0.6), "#a5573f")
    add(o, 244878767, "Biała willa z czerwonym dachem, ul. ks. Skorupki 29", [22.9833264, 53.8411479], [[0, 12.3, 0, 8.4], [8.4, 12.3, 8.3, 11.6], [0, 8.5, 8.3, 11.6]],
        dict(wall=wall, roof=tile, plinth="#b0a898"), "12.3 x 11.6 m, eaves 7.8 m, ridge 11.3 m, a front gable 4.5 m wide to 11.2 m.",
        "a large white villa with a red tiled hipped roof, a glass-railed balcony along the first floor, a gabled attic bay with another balcony and an arched opening on the left. Seen: the front. The positions of the ground floor openings are read off at an angle." + unseen,
        "1990s to 2010s by its forms.")

    o = _School(h)
    wall, tile = "#cfcecb", "#303336"
    o.body(0, 11.0, 0, 9.0, 4.9, plinth_m=0.5)
    o.roof("gable", "parallel", (0, 11.0, 0, 9.0), 5.0, 8.7, 0.4, color=tile, gable=wall, verge_m=0.3)
    o.block(2.8, 8.1, 0.5, 4.0, 4.9, 7.2, wall, tile)
    o.block(2.6, 8.3, 0.2, 4.4, 7.2, 7.4, tile, tile)
    pane(o, "front", 0.5, 4.5, 6.4, 5.7, 7.0, panes=3)
    for a, b in ((1.5, 3.1), (7.8, 9.4)):
        pane(o, "front", 0, a, b, 1.5, 2.9)
    sides(o, 0, 11.0, [2.6, 6.4], [1.5])
    for side, line in (("left", 0), ("right", 11.0)):
        pane(o, side, line, 3.8, 5.2, 5.4, 6.7)
    leaf(o, "back", 9.0, 5.5, 1.0, 0.5, 2.6, "#4a4e52", steps=2)
    many(o, "back", 9.0, [2.2, 8.6], 1.5, [1.5], 1.4)
    stack(o, 8.8, 5.0, 8.0, 9.6, (0.9, 0.5), "#4a4e52")
    add(o, 244878782, "Szary dom z czarnym dachem, ul. ks. Skorupki 30", [22.9836528, 53.8410155], [[0, 11.0, 0, 9.0]],
        dict(wall=wall, roof=tile, plinth="#77797b"), "11 x 9 m, eaves 5 m, ridge 8.7 m along the street, a flat dormer 5.3 m wide to 7.4 m.",
        "a light grey house with a black tiled roof and a wide flat dormer in the middle. Seen: the front." + unseen, "1960s to 1980s core, rebuilt recently.")

    o = _School(h)
    wall, black = "#d9d8d4", "#2c2f32"
    o.body(0, 3.6, 1.7, 12.3, 7.7, plinth_m=0.3)
    o.body(3.5, 8.9, 2.9, 12.3, 7.7, plinth_m=0.3)
    slope(o, -0.4, 9.3, -0.2, 7.0, 7.9, 9.4, wall, black, floor=None, thick=0.25)
    slope(o, 0.0, 8.9, 2.9, 7.0, 8.4, 9.2, wall, black, floor=7.6)
    slope(o, -0.4, 9.3, 12.7, 7.0, 7.9, 9.4, wall, black, floor=7.6)
    o.block(3.5, 9.0, -0.05, 3.0, 3.3, 3.5, "#c9c7c2")
    o.block(3.5, 9.0, -0.05, 0.1, 3.5, 4.45, wall)
    o.block(8.85, 9.0, 0.1, 2.9, 3.5, 4.45, wall)
    for t in (3.7, 8.8):
        o.block(t - 0.1, t + 0.1, 0.0, 0.2, 0, 3.3, black)
        o.block(t - 0.1, t + 0.1, 0.0, 0.2, 4.45, 8.0, black)
    pane(o, "front", 2.9, 4.6, 7.8, 3.6, 5.9, black, panes=3)
    pane(o, "front", 2.9, 6.4, 8.2, 1.0, 2.6, black)
    leaf(o, "front", 2.9, 4.7, 1.0, 0.2, 2.4, "#4a4038", black)
    for low in (1.2, 4.4):
        pane(o, "front", 1.7, 1.1, 2.5, low, low + 1.5, black)
    sides(o, 0, 8.9, [5.0, 9.4], [1.2, 4.4], frame=black)
    many(o, "back", 12.3, [2.4, 6.4], 1.6, [1.2, 4.4], 1.4, black)
    stack(o, 2.8, 7.4, 8.9, 10.2, (0.8, 0.5), black)
    add(o, 244878772, "Szary dom z tarasem narożnym, ul. ks. Skorupki 31", [22.9835112, 53.8410729], [[0, 3.6, 1.7, 12.3], [3.5, 8.9, 2.9, 12.3]],
        dict(wall=wall, roof=black, plinth="#8a8c8e"), "8.9 x 12.3 m, two storeys, eaves 7.9 m, low black roof to 9.4 m.",
        "a grey-white two-storey house under a deep black roof edge carried by black posts over a corner terrace. Seen: the front. The small painted house number is left out." + unseen, "1970s cube rebuilt in the 2010s, or new.")

    o = _School(h)
    wall = "#9d958a"
    o.body(0, 6.4, 0, 6.9, 2.5, plinth_m=0.2)
    slope(o, -0.2, 6.6, -0.2, 7.1, 3.1, 2.6, wall, "#77736e", floor=2.4)
    o.box("front", 0, 0.5, 3.0, 0, 0.06, 0.1, 2.3, "#6b5a4c", pattern="timber_upright")
    leaf(o, "front", 0, 4.9, 0.9, 0.1, 2.1, "#6b5a4c")
    many(o, "right", 6.4, [3.4], 0.9, [1.3], 0.7)
    add(o, 917404125, "Budynek gospodarczy, ul. ks. Skorupki 31", [22.9836726, 53.8410075], [[0, 6.4, 0, 6.9]],
        dict(wall=wall, roof="#77736e", plinth="#77736e"), "6.4 x 6.9 m, about 3 m high.",
        "a low pebble-dashed shed with a roof of one slope at the corner of ul. Hoża. Seen: at an angle from the crossing; gate and door are estimates.", "1960s to 1990s by its shape.")
    return E


def _hoza(h):
    """Ul. Hoża from the housing estate to the Netta end. All shop signs are left out on purpose; the names of offices and painted addresses stay."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt = _kit(h, "ul. Hoża, Augustów")
    unseen = " The rear and the side walls that the street does not show are estimates."
    white, brown, red_brick = "#f0efeb", "#6a4634", "#a5573f"
    cube = "1960s to 1980s cube by its shape."

    def sides(o, left, right, cols, lows, width=1.2, high=1.4, frame=white, **more):
        many(o, "left", left, cols, width, lows, high, frame, **more)
        many(o, "right", right, cols, width, lows, high, frame, **more)

    # --- 1
    o = _School(h)
    wall, sheet = "#d3c8b0", "#5a4245"
    o.body(0, 9.2, 0, 8.2, 4.1, plinth_m=0.6)
    o.roof("gable", "perpendicular", (0, 9.2, 0, 8.2), 4.2, 9.0, 0.4, color=sheet, gable=wall, verge_m=0.25)
    o.block(0.05, 4.0, 0.3, 5.8, 4.1, 6.9, wall)
    tilt(o, -0.3, 4.4, 0.1, 6.0, 6.9, 8.7, wall, sheet, 6.6)
    pane(o, "left", 0.05, 1.6, 4.4, 4.5, 6.3, panes=4)
    balcony(o, "left", 0, 0.9, 5.2, 1.2, 4.1, "#55565a", "#b5afa2")
    many(o, "left", 0, [2.2, 5.8], 1.5, [1.3], 1.4)
    many(o, "front", 0, [2.6, 6.6], 1.4, [1.3], 1.4)
    pane(o, "front", 0, 4.6, 6.0, 4.6, 6.0)
    leaf(o, "right", 9.2, 3.6, 0.95, 0.6, 2.7, brown, steps=3)
    many(o, "right", 9.2, [6.2], 1.2, [1.3], 1.4)
    many(o, "back", 8.2, [2.6, 6.6], 1.4, [1.3, 4.6], 1.4)
    stack(o, 4.6, 5.0, 8.4, 9.9, (0.9, 0.5), "#4a3c3a")
    add(o, 245791701, "Dom z szeroką lukarną, ul. Hoża 1", [22.9822568, 53.8393602], [[0, 9.2, 0, 8.2]],
        dict(wall=wall, roof=sheet, plinth="#8a8073"), "9.2 x 8.2 m, eaves 4.2 m, ridge 9 m, the left slope raised to a full wall 6.9 m high.",
        "a beige house with a dark brown sheet roof; the side to the square has a wide window and a balcony in a raised dormer. Seen: that side above a hedge, in a visitor's picture of February 2019." + unseen, "1960s to 1980s by its shape.")

    # --- 2, a block of flats
    o = _School(h)
    cream, peach = "#e3dfcc", "#dcb898"
    split = 29.6
    o.body(0, split, 0, 10.8, 15.1, plinth_m=0.9)
    o.body(split - 0.1, 48.1, 0, 10.8, 12.5, plinth_m=0.9)
    o.block(-0.1, split, -0.1, 10.9, 15.1, 15.28, "#6d6862", "#8a867f")
    o.block(split, 48.2, -0.1, 10.9, 12.5, 12.68, "#6d6862", "#8a867f")
    for mid, floors in ((5.0, 5), (14.8, 5), (24.6, 5), (34.4, 4), (43.4, 4)):             # one staircase: small windows over a door in a porch
        rows = [1.9 + 2.65 * k for k in range(floors)]
        top = 14.85 if floors == 5 else 12.25
        for side in ("front", "back"):
            o.field(side, mid - 1.1, mid + 2.9, 0.9, top, peach)
        many(o, "front", 0, [mid], 0.9, [y + 1.2 for y in rows[:-1]], 0.75, panes=1)
        many(o, "front", 0, [mid - 3.9, mid - 2.0, mid + 2.0, mid + 3.9], 1.55, rows, 1.4)
        o.block(mid - 1.7, mid - 1.5, -1.6, 0, 0, 2.8, "#c79a80")
        o.block(mid + 0.6, mid + 1.6, -1.6, 0, 0, 2.8, "#c79a80")
        o.block(mid - 1.9, mid + 1.8, -1.9, 0, 2.8, 3.05, "#4f3b33")
        leaf(o, "front", 0, mid - 0.4, 1.5, 0.3, 2.5, "#5a3a34", "#4f3b33", steps=1)
        for at in (mid - 3.1, mid + 3.1):
            many(o, "back", 10.8, [at], 2.6, rows, 1.4, panes=4)
            for y in rows[1:]:
                o.box("back", 10.8, at - 0.9, at + 0.9, 0, 1.0, y - 1.0, y - 0.85, "#b5b0a4")
                o.box("back", 10.8, at - 0.9, at + 0.9, 0.93, 1.0, y - 0.85, y + 0.15, "#a3493a")
                for s in (-0.9, 0.84):
                    o.box("back", 10.8, at + s, at + s + 0.06, 0, 1.0, y - 0.85, y + 0.15, "#a3493a")
        many(o, "back", 10.8, [mid], 1.2, rows, 1.4)
        o.vents([(mid, 5.4)], top + 0.4, top + 1.3, (1.6, 0.6))
    add(o, 217424505, "Blok na osiedlu, ul. Hoża 2", [22.9822568, 53.8393602], [[0, 29.6, 0, 10.8], [29.5, 48.1, 0, 10.8]],
        dict(wall=cream, roof="#8a867f", plinth="#6f6a66"), "48.1 x 10.8 m, the longer part five storeys and 15.2 m high, the other one storey lower, 12.6 m.",
        "a long prefabricated block in cream with peach strips at the staircases, small staircase windows over brown porches on one side and stacks of dark red balconies on the other. Seen: both long sides at an angle; the exact rhythm of windows is simplified and the ends are estimates.",
        "1970s to 1980s prefabricated type.", base=0.0)

    # --- 2A and 2B, the pavilions of the housing co-operative
    green, pale, grey, lime = "#2f6a58", "#e9e8e4", "#9a9c9d", "#b9c13c"

    def band(o, side, line, a, b, low=3.2, high=4.7, out=0.9):
        """The sloping green sheet over a row of tall windows."""
        for k in range(8):
            o.box(side, line, a, b, 0, out * (1 - k / 8), low + (high - low) * k / 8, low + (high - low) * (k + 1) / 8, green)

    def slits(o, side, line, a, b, step=1.5):
        n = max(1, round((b - a) / step))
        for k in range(n):
            t = a + (b - a) * (k + 0.5) / n
            pane(o, side, line, t - 0.45, t + 0.45, 0.8, 3.0, panes=1, transom=0.7)

    o = _School(h)
    o.body(0, 13.0, 0.1, 7.7, 5.3, plinth_m=0.3)
    o.body(0, 14.5, 7.6, 37.4, 5.5, plinth_m=0.3)
    o.body(0.2, 11.3, 37.3, 44.4, 5.1, plinth_m=0.3)
    o.body(0.2, 14.4, 44.3, 54.1, 5.8, plinth_m=0.3)
    o.body(5.6, 13.3, 54.0, 59.2, 4.6, plinth_m=0.3)
    for t0, t1, d0, d1, high in ((0, 13.0, 0.1, 7.7, 5.3), (0, 14.5, 7.6, 37.4, 5.5), (0.2, 11.3, 37.3, 44.4, 5.1), (0.2, 14.4, 44.3, 54.1, 5.8), (5.6, 13.3, 54.0, 59.2, 4.6)):
        o.block(t0 - 0.06, t1 + 0.06, d0 - 0.06, d1 + 0.06, high, high + 0.16, green, "#7c8280")
    for a, b in ((10.0, 16.0), (19.0, 25.0), (28.0, 34.0)):
        band(o, "right", 14.5, a, b)
        slits(o, "right", 14.5, a, b)
        band(o, "left", 0, a, b)
        slits(o, "left", 0, a, b)
    for d in (17.5, 26.5, 35.5):
        o.box("right", 14.5, d - 0.6, d + 0.6, -0.02, 0.35, 0, 5.4, grey)
    band(o, "front", 0.1, 1.5, 11.5)
    slits(o, "front", 0.1, 1.5, 6.5)
    leaf(o, "front", 0.1, 9.0, 1.8, 0.2, 2.6, "#4a3a32", white)
    for t in (7.8, 10.2):
        o.block(t - 0.15, t + 0.15, -1.2, 0.1, 0, 3.2, pale)
    leaf(o, "right", 14.4, 49.0, 1.6, 0.2, 2.5, "#4a3a32", white)
    slits(o, "back", 59.2, 6.5, 12.5)
    many(o, "left", 0.2, [39.5, 42.0, 47.0, 51.0], 1.4, [1.0], 1.6)
    add(o, 245768644, "Pawilon osiedlowy, ul. Hoża 2A", [22.9822568, 53.8393602],
        [[0, 13.0, 0.1, 7.7], [0, 14.5, 7.6, 37.4], [0.2, 11.3, 37.3, 44.4], [0.2, 14.4, 44.3, 54.1], [5.6, 13.3, 54.0, 59.2]],
        dict(wall=pale, roof="#7c8280", plinth="#4d4f50"), "14.5 x 59 m in five steps, 4.6 to 5.8 m high.",
        "a long low pavilion between the blocks: white and grey plaster, tall narrow windows under a sloping band of green sheet. Seen: the end with a covered entrance and one long side at a sharp angle, in visitors' pictures of February 2019; the order of windows and doors along the sides is an estimate. Shop and post office boards are left out.",
        "1980s to 1990s by its forms.", base=0.0)

    o = _School(h)
    o.body(0.4, 20.7, 2.2, 20.6, 5.3, plinth_m=0.4)
    o.body(20.6, 31.8, 5.2, 20.3, 5.6, plinth_m=0.4)
    o.body(31.7, 40.4, 3.7, 20.2, 5.0, plinth_m=0.4)
    for t0, t1, d0, d1, high in ((0.4, 20.7, 2.2, 20.6, 5.3), (20.6, 31.8, 5.2, 20.3, 5.6), (31.7, 40.4, 3.7, 20.2, 5.0)):
        o.block(t0 - 0.06, t1 + 0.06, d0 - 0.06, d1 + 0.06, high, high + 0.16, green, "#7c8280")
    for a, b in ((2.0, 7.0), (13.5, 19.5)):
        band(o, "front", 2.2, a, b)
        slits(o, "front", 2.2, a, b)
    band(o, "front", 5.2, 21.5, 31.0)
    slits(o, "front", 5.2, 21.5, 31.0)
    band(o, "front", 3.7, 32.5, 39.8)
    slits(o, "front", 3.7, 32.5, 39.8)
    o.field("front", 19.6, 20.6, 0.4, 5.1, grey)
    o.field("front", 0.5, 1.8, 0.4, 5.1, grey)
    for t in (8.2, 12.4):                                                                  # entrance between two lime-green piers
        o.block(t - 0.25, t + 0.25, 0.0, 2.2, 0, 3.4, lime)
    o.block(7.9, 12.7, -0.1, 2.3, 3.4, 4.6, pale, green)
    o.text("front", 2.2, 10.3, 3.8, 0.24, "OSIEDLOWY DOM KULTURY", "#4d4f50", out=2.36)
    pane(o, "front", 2.2, 8.9, 11.7, 0.3, 2.9, "#4a3a32", panes=3, transom=0.5)
    o.block(7.9, 12.7, -0.5, 2.2, -0.5, 0.25, "#a09a8f")
    many(o, "back", 20.5, [4.0, 9.0, 14.0, 19.0], 1.6, [1.2], 1.5)
    many(o, "back", 20.3, [24.0, 29.0], 1.6, [1.2], 1.5)
    many(o, "right", 40.4, [8.0, 12.0, 16.0], 1.4, [1.0], 1.7)
    many(o, "left", 0.4, [6.0, 11.0, 16.0], 1.4, [1.0], 1.7)
    add(o, 245768645, "Osiedlowy Dom Kultury, ul. Hoża 2B", [22.9822568, 53.8393602], [[0.4, 20.7, 2.2, 20.6], [20.6, 31.8, 5.2, 20.3], [31.7, 40.4, 3.7, 20.2]],
        dict(wall=pale, roof="#7c8280", plinth="#4d4f50"), "40 x 20 m in three parts, 5 to 5.6 m high.",
        "the estate's community centre: a low pavilion in white and grey with lime-green piers at the entrance, narrow windows under sloping bands of green sheet, the name over the door. Seen: the entrance side at an angle (February 2019); the number of windows and the other sides are estimates. The coloured board is shown as plain letters.",
        "1980s to 1990s by its forms.", base=0.0)

    # --- 3
    o = _School(h)
    wall, sheet = "#e6e2d8", "#5d3c38"
    o.body(0, 8.3, 0, 10.0, 6.8, plinth_m=0.6)
    o.roof("half_hip", "perpendicular", (0, 8.3, 0, 10.0), 6.9, 9.4, 0.5, color=sheet, gable=wall, hip_from=0.4)
    many(o, "front", 0, [2.2, 6.1], 1.5, [1.4, 4.3], 1.4)
    many(o, "left", 0, [2.2, 7.6], 1.5, [1.4, 4.3], 1.4)
    leaf(o, "left", 0, 5.0, 0.95, 0.7, 2.8, brown, steps=4)
    leaf(o, "left", 0, 5.0, 0.9, 3.75, 5.8, "#4a555b")
    balcony(o, "left", 0, 3.6, 6.4, 1.1, 3.7, "#55565a", "#b5afa2")
    many(o, "right", 8.3, [2.6, 7.2], 1.3, [1.4, 4.3], 1.4)
    many(o, "back", 10.0, [2.2, 6.1], 1.5, [1.4, 4.3], 1.4)
    stack(o, 4.6, 5.0, 8.9, 10.4, (0.9, 0.5), red_brick)
    add(o, 245791702, "Dom, ul. Hoża 3", [22.9822568, 53.8393602], [[0, 8.3, 0, 10.0]],
        dict(wall=wall, roof=sheet, plinth="#8a8073"), "8.3 x 10 m, eaves 6.9 m, ridge 9.4 m.",
        "a white two-storey house with a low dark red-brown roof and a red chimney. Seen: only through a bush from the square (February 2019), so windows, door and balcony are estimates.", "1960s to 1980s by its shape.")

    # --- 4, the housing co-operative
    o = _School(h)
    wall, base, dark = "#b9bdab", "#c9a58c", "#3c3f40"
    o.body(0, 42.8, 0, 18.6, 8.0, plinth_m=0.6)
    o.block(-0.08, 42.88, -0.08, 18.7, 7.95, 8.15, "#8d9085", "#8f8f89")
    o.field("front", 0, 42.8, 0.6, 3.5, base)
    o.field("right", 0, 18.6, 0.6, 3.5, base)
    o.box("front", 0, 0, 42.8, 0, 0.08, 3.5, 3.65, "#8d9085")
    many(o, "front", 0, [1.8, 4.1, 6.4, 8.6], 1.5, [4.6], 2.1)
    pane(o, "front", 0, 10.4, 14.0, 2.9, 7.2, "#d9d9d2", panes=3, transom=0.45)
    many(o, "front", 0, [16.0 + 1.75 * k for k in range(15)], 1.15, [4.6], 1.9, panes=2, transom=0.5)
    for a, b in ((3.6, 9.6), (18.4, 28.6), (36.8, 42.0)):
        n = round((b - a) / 2.0)
        for k in range(n):
            pane(o, "front", 0, a + (b - a) * k / n + 0.1, a + (b - a) * (k + 1) / n - 0.1, 0.9, 3.0, transom=0.55, panes=2)
    for a, b in ((0.6, 2.8), (15.0, 17.6), (30.2, 35.4)):
        pane(o, "front", 0, a, b, 0.2, 2.7, "#4a4d4e", panes=4 if b - a > 4 else 2, transom=0.5)
        o.box("front", 0, a - 0.4, b + 0.4, 0, 1.3, 3.1, 3.4, dark)
    o.text("front", 0, 24.5, 6.9, 0.75, "SPÓŁDZIELNIA MIESZKANIOWA", "#5f625c", out=0.12)
    for k in range(4):
        pane(o, "right", 42.8, 5.0 + 1.3 * k, 5.7 + 1.3 * k, 4.4, 6.6, panes=1)
    many(o, "left", 0, [3.5, 8.0, 12.5], 1.6, [4.6], 1.9)
    many(o, "back", 18.6, [3.0 + 4.0 * k for k in range(10)], 2.0, [1.6, 4.8], 1.5, panes=3)
    o.block(24.8, 27.4, 6.0, 8.6, 7.9, 9.6, "#a5a89b")
    o.box("right", 42.8, 12.6, 13.3, 0, 0.5, 2.5, 8.8, "#a9adaf")
    add(o, 225005371, "Siedziba spółdzielni mieszkaniowej, ul. Hoża 4", [22.9834308, 53.8404545], [[0, 42.8, 0, 18.6]],
        dict(wall=wall, roof="#8f8f89", plinth="#8c7a6c"), "42.8 x 18.6 m, two storeys, parapet 8.1 m.",
        "a long flat-roofed pavilion in grey-green plaster over a salmon ground floor of shops, a row of tall narrow office windows, one window two storeys high and the words SPÓŁDZIELNIA MIESZKANIOWA on the parapet. Seen: the left half of the front and the right corner; spruces and limes hide the middle, its ground floor is an estimate. Shop boards are left out." + unseen,
        "1970s to 1980s by its forms.", base=0.0)

    # --- 6
    o = _School(h)
    wall, sheet = "#b5ada0", "#6a4238"
    o.body(0, 14.3, 0, 6.0, 6.7, plinth_m=0.2)
    slope(o, -0.25, 14.55, -0.35, 2.0, 6.75, 9.9, wall, sheet, floor=6.5)
    slope(o, -0.25, 14.55, 6.3, 2.0, 6.6, 9.9, wall, sheet, floor=6.4)
    o.box("front", 0, 0, 14.3, 0, 0.12, 6.3, 6.55, "#d5cfc2")
    for a, b, tint in ((1.3, 2.5, "#7a3f33"), (4.1, 5.4, "#7a3f33"), (8.2, 9.6, white), (11.2, 12.6, white)):
        pane(o, "front", 0, a, b, 4.25, 5.65, tint)
        o.box("front", 0, a - 0.08, b + 0.08, 0, 0.1, 4.15, 4.22, "#7a3f33")
    for a, b in ((4.0, 5.3), (8.3, 9.8)):
        pane(o, "front", 0, a, b, 0.95, 2.45)
        o.box("front", 0, a - 0.08, b + 0.08, 0, 0.1, 0.86, 0.93, "#7a3f33")
    leaf(o, "front", 0, 1.75, 0.85, 0.1, 2.45, "#eceae6")
    pane(o, "front", 0, 0.9, 1.25, 1.0, 2.45, panes=1)
    leaf(o, "front", 0, 12.3, 1.5, 0.2, 2.5, "#9a3f3a", "#8a3530", steps=1)
    o.box("front", 0, 12.27, 12.33, 0.09, 0.13, 0.2, 2.5, "#7a2f2c")
    for t in (11.95, 12.65):
        o.box("front", 0, t - 0.2, t + 0.2, 0.09, 0.12, 1.1, 2.3, "#4a555b")
    for t in (0.08, 14.2):
        o.box("front", 0, t - 0.06, t + 0.06, 0.02, 0.14, 0, 6.6, "#6a3a30")
    many(o, "left", 0, [3.0], 1.1, [1.0, 4.2], 1.4)
    many(o, "back", 6.0, [2.0, 5.2, 9.0, 12.2], 1.2, [1.0, 4.2], 1.4)
    stack(o, 4.8, 2.4, 9.0, 10.8, (0.9, 0.5), red_brick)
    add(o, 245151715, "Piętrowy dom z czerwonymi drzwiami, ul. Hoża 6", [22.9847372, 53.8416504], [[0, 14.3, 0, 6.0]],
        dict(wall=wall, roof=sheet, plinth="#8f887b"), "14.3 x 6 m, two storeys, street eaves 6.8 m, the ridge stands close to the street, 9.9 m, the rear slope is longer.",
        "a shallow two-storey house right on the pavement in weathered grey-beige plaster, four windows above, two below between a white door on the left and a red double door on the right, a brown sheet roof. Seen: the whole front. Plate and notices are left out." + unseen,
        "1930s to 1950s by its shape; no source yet.")

    # --- 8, the offices
    o = _School(h)
    wall, green, deep, tile, stone = "#c9cccb", "#a9b28a", "#7d8a48", "#8f3f3c", "#a89878"
    o.body(9.4, 20.0, 0, 15.2, 10.3, plinth_m=0.9)
    o.body(19.9, 36.4, 1.0, 15.2, 10.3, plinth_m=0.6)
    o.body(23.4, 36.0, 0, 1.1, 10.3, plinth_m=0.6)
    o.body(1.4, 16.6, 15.1, 29.0, 11.9, plinth_m=0.9)
    o.body(2.0, 9.5, 8.0, 15.2, 10.3, plinth_m=0.9)
    o.body(4.6, 9.5, 2.8, 8.1, 7.6, plinth_m=0.9)
    o.body(36.2, 39.3, 1.2, 9.3, 8.3, plinth_m=0.5)
    o.block(36.1, 39.4, 1.1, 9.4, 8.3, 8.5, "#6f6a66", "#8d8984")
    o.roof("gable", "parallel", (9.4, 36.6, 0.0, 15.2), 10.5, 16.9, 0.5, color=tile, gable=wall, verge_m=0.2)
    o.roof("gable", "perpendicular", (1.4, 16.8, 8.0, 29.0), 12.0, 16.6, 0.45, color=tile, gable=wall, verge_m=0.2)
    o.roof("half_hip", "perpendicular", (9.4, 20.0, 0, 13.0), 10.5, 15.0, 0.4, color=tile, gable=wall, hip_from=0.72)
    o.block(2.0, 9.5, 8.0, 15.2, 10.2, 11.9, wall)
    for a, b, high in ((9.4, 20.0, 10.0), (23.4, 36.0, 10.0)):
        o.box("front", 0, a, b, 0, 0.05, 0.0, 0.9, stone)
    for t in (11.2, 18.95):
        many(o, "front", 0, [t], 1.25, [1.3, 4.3, 7.5], 1.8, transom=0.5)
        o.stroke("front", 0, [(t - 1.1, 9.75), (t - 0.5, 9.75), (t, 10.1), (t + 0.5, 9.75), (t + 1.1, 9.75)], 0.16, green, 0, 0.12)
    o.box("front", 0, 13.3, 16.9, 0, 0.03, 0.9, 10.5, green)
    for t in (14.25, 15.95):
        many(o, "front", 0, [t], 1.3, [1.3, 4.3, 7.5], 1.8, transom=0.5)
        pane(o, "front", 0, t - 0.65, t + 0.65, 10.75, 12.3, transom=0.45)
    for t, s in ((11.7, 1), (18.2, -1)):
        o.shape("front", 0, [(t - s * 0.6, 10.75), (t + s * 0.45, 10.75), (t + s * 0.45, 11.65)], "#4a555b", out=0.06)
    o.field("front", 20.0, 23.4, 0.6, 10.2, deep, start=0.5)
    for low in (4.6, 7.6, 10.75):                                                           # windows over the entrance, two of them in peaked frames
        pane(o, "front", 1.0, 21.0, 22.5, low, low + 1.5, "#4a3a34", transom=0.45, out=0.1)
        if low < 10:
            o.shape("front", 1.0, [(20.7, low - 0.3), (20.7, low + 1.7), (21.75, low + 2.25), (22.8, low + 1.7), (22.8, low - 0.3)], "#b9bcb4", out=0.04)
    _gablet(o, 20.0, 23.4, 0.95, 5.0, 10.2, 12.5, 12.7, deep, tile, 0.25)
    pane(o, "front", 1.0, 20.5, 23.0, 0.6, 3.0, "#5a3a32", panes=4, transom=0.5)
    for k in range(24):                                                                     # wavy red canopy
        a = 18.6 + 8.2 * k / 24
        o.block(a, a + 8.2 / 24, -1.9, 1.0, 3.2, 4.0 + 0.28 * sin(pi * (k + 0.5) / 6) ** 2, "#8c3531" if k % 2 else "#9c4039")
    o.text("front", 1.0, 21.7, 3.4, 0.45, "ZUS", white, out=2.97)
    o.block(19.8, 24.4, -1.6, 1.0, -0.5, 0.55, "#a5a29b")
    for k in range(3):
        o.block(19.8, 23.2, -1.6 - 0.32 * (3 - k), -1.55, -0.5, 0.14 * (k + 1), "#a5a29b")
    for k in range(10):                                                                     # ramp
        o.block(24.4 + 0.9 * k, 25.3 + 0.9 * k, -1.6, -0.3, -0.5, 0.55 - 0.055 * k, "#a5a29b")
    for t in range(9):
        y = 0.55 - 0.5 * t / 9
        o.block(24.4 + t, 24.45 + t, -1.6, -1.55, y, y + 1.0, "#3f7a55")
        for up in (0.5, 0.97):
            o.block(24.4 + t, 25.4 + t, -1.6, -1.56, y + up - 0.05, y + up, "#3f7a55")
    for a, b in ((25.6, 1), (31.4, 2)):
        if b == 2:
            o.box("front", 0, 29.9, 36.0, 0, 0.03, 0.9, 10.1, green)
        for low in (1.3, 4.3, 7.5):
            many(o, "front", 0, [a, a + 1.7], 1.15, [low], 1.7, transom=0.5)
            if low < 5:
                top = low + 1.75
                o.stroke("front", 0, [(a - 0.85, top - 0.2), (a - 0.5, top + 0.1), (a, top + 0.3), (a + 0.85, top + 0.08), (a + 1.7, top + 0.3), (a + 2.2, top + 0.1), (a + 2.55, top - 0.2)], 0.2, "#b4b8b6", 0, 0.09)
        o.block(a - 0.6, a + 2.5, 1.2, 5.4, 10.8, 13.4, "#b9bcbb", "#5a4a48")
        o.block(a - 0.9, a + 2.8, 0.9, 5.6, 13.4, 13.6, "#5a3f3c", "#5a4a48")
        pane(o, "front", 1.2, a - 0.1, a + 2.0, 12.0, 13.2, panes=4)
    for t in (9.5, 12.6, 20.0, 29.7, 35.9):
        o.box("front", 0 if t != 20.0 else 0, t - 0.06, t + 0.06, 0.02, 0.14, 0, 10.3, "#b5b9b8")
    o.block(4.4, 9.5, 2.6, 8.1, 7.6, 7.8, "#8d8984", "#8d8984")                              # low wing with a roof terrace
    o.rail("front", 2.8, 4.6, 9.4, 0.0, 7.8, "#7a3a34", 1.0, 0.2)
    o.rail("left", 4.6, 2.8, 8.0, 0.0, 7.8, "#7a3a34", 1.0, 0.2)
    o.field("front", 8.1, 9.4, 0.9, 7.5, green)
    many(o, "front", 2.8, [6.4], 1.9, [1.3, 4.6], 1.8, transom=0.5, panes=3)
    many(o, "left", 4.6, [5.4], 1.9, [1.3, 4.6], 1.8, transom=0.5, panes=3)
    many(o, "left", 2.0, [11.5], 1.4, [1.3, 4.6, 7.8], 1.7, transom=0.5)
    many(o, "left", 1.4, [17.5, 20.5, 23.5, 26.5], 1.4, [1.3, 4.6, 7.8], 1.7, transom=0.5)
    many(o, "right", 16.6, [18.0, 21.0, 24.0, 27.0], 1.4, [1.3, 4.6, 7.8], 1.7, transom=0.5)
    many(o, "back", 15.2, [19.0, 22.5, 26.0, 29.5, 33.0], 1.5, [1.3, 4.6, 7.6], 1.7, transom=0.5)
    many(o, "back", 29.0, [4.0, 8.0, 12.0], 1.5, [1.3, 4.6, 7.8], 1.7, transom=0.5)
    many(o, "right", 36.4, [11.5], 1.4, [1.3, 4.6, 7.6], 1.7, transom=0.5)
    for t, d in ((20.6, 7.6), (30.0, 7.6), (9.1, 20.0)):
        stack(o, t, d, 15.8, 18.2, (1.2, 0.6), "#d9d8d4")
    add(o, 245880074, "Zakład Ubezpieczeń Społecznych, ul. Hoża 8", [22.9858059, 53.8425555],
        [[9.4, 20.0, 0, 15.2], [19.9, 36.4, 1.0, 15.2], [23.4, 36.0, 0, 1.1], [1.4, 16.6, 15.1, 29.0], [2.0, 9.5, 8.0, 15.2], [4.6, 9.5, 2.8, 8.1], [36.2, 39.3, 1.2, 9.3]],
        dict(wall=wall, roof=tile, plinth=stone), "a front block about 27 x 15 m and a rear wing 15 x 14 m, eaves 10.5 to 12 m, ridges about 16.5 to 17 m, low side parts.",
        "a large office building in grey and olive-green plaster under red tiled roofs: a gabled block with a clipped top on the left, the entrance under a wavy red canopy in a dark green strip, paired windows under wavy mouldings, two flat-topped dormers and a low wing with a roof terrace. "
        "Seen: the street front and the left corner. The notched corner of the low wing is simplified. The emblem and the boards are left out, only the name of the office stays." + unseen,
        "1990s by its forms.")

    # --- 9, the service pavilion with galleries
    o = _School(h)
    wall, fin, sheet, rail = "#ecebe7", "#cfcdc7", "#59636b", "#4a4f54"
    o.body(3.9, 30.6, 3.4, 13.9, 7.6, plinth_m=0.9)
    o.body(30.5, 35.6, 5.0, 22.7, 8.0, plinth_m=0.9)
    o.body(0.1, 9.5, 13.8, 25.4, 8.6, plinth_m=0.9)
    o.body(19.3, 31.1, 13.8, 25.3, 9.4, plinth_m=0.9)
    slope(o, 3.4, 31.0, 1.4, 8.5, 7.4, 10.0, wall, sheet, floor=None, thick=0.25)
    slope(o, 3.9, 30.6, 3.4, 8.5, 8.0, 9.9, wall, sheet, floor=7.5)
    slope(o, 3.4, 31.0, 14.1, 8.4, 9.3, 10.0, wall, sheet, floor=7.5)
    for t0, t1, d0, d1, y in ((30.5, 35.6, 5.0, 22.7, 8.0), (0.1, 9.5, 13.8, 25.4, 8.6), (19.3, 31.1, 13.8, 25.3, 9.4)):
        slope(o, t0 - 0.2, t1 + 0.2, d0 - 0.2, d1 + 0.2, y + 0.25, y + 1.2, wall, sheet, floor=y - 0.1)
    o.block(3.9, 30.6, 1.5, 3.5, 4.0, 4.25, "#a9a9a6", "#b9b7b1")
    o.rail("front", 1.5, 7.5, 27.0, 0.0, 4.25, rail, 1.05, 0.3)
    o.block(3.9, 30.6, 1.5, 3.5, -0.5, 0.95, "#8a7a6e", "#b9b7b1")
    for t in (7.6, 12.4, 17.2, 22.0, 26.8):
        o.block(t - 0.07, t + 0.07, 1.55, 1.69, 0.95, 7.45, rail)
    stairs(o, "front", 1.5, 14.2, 16.4, 2.2, 0.95, 6, "#b5b0a8")
    for t in (9.0, 13.2, 18.8, 23.4):
        leaf(o, "front", 3.4, t, 1.0, 4.3, 6.5, "#4a555b", "#5a6268")
        leaf(o, "front", 3.4, t, 1.0, 1.0, 3.2, "#4a555b", "#5a6268")
        for k in (1.3, 2.4):
            pane(o, "front", 3.4, t + k - 0.45, t + k + 0.45, 4.9, 6.7, panes=1)
            pane(o, "front", 3.4, t + k - 0.45, t + k + 0.45, 1.6, 3.3, panes=1)
    for a, b in ((3.4, 7.4), (27.0, 31.0)):                                                # stair towers between pale fins with slanting tops
        for t in (a, b - 0.3):
            for k in range(21):
                o.block(t, t + 0.3, -0.4 + 0.2 * k, -0.4 + 0.2 * (k + 1), 0, 9.3 - 0.076 * k, fin)
        slope(o, a + 0.3, b - 0.3, -0.2, 3.6, 7.0, 8.2, wall, sheet, floor=None, thick=0.2)
        o.block(a + 0.3, b - 0.3, -0.2, 1.3, 2.3, 2.5, "#a9a9a6")
        o.rail("front", -0.2, a + 0.3, b - 0.3, 0.0, 2.5, rail, 1.0, 0.25)
        o.block(a + 0.3, b - 0.3, 1.2, 1.5, 4.05, 4.25, "#a9a9a6")
        o.rail("front", -0.2, a + 0.3, b - 0.3, 0.0, 5.0, rail, 1.0, 0.25)
        o.block(a + 0.3, b - 0.3, -0.2, 1.3, 4.8, 5.0, "#a9a9a6")
        mid = (a + b) / 2
        for k in range(9):
            o.block(a + 0.3, mid, 1.2 + 0.24 * k, 1.5 + 0.24 * k, 2.3 + 0.19 * k, 2.5 + 0.19 * k, "#b5b0a8")
            o.block(mid, b - 0.3, 3.2 - 0.24 * k, 3.5 - 0.24 * k, 0.8 + 0.19 * k, 1.0 + 0.19 * k, "#b5b0a8")
    many(o, "right", 35.6, [8.0, 12.0, 16.0, 20.0], 1.4, [1.6, 4.9], 1.5)
    many(o, "front", 5.0, [33.0], 1.6, [1.6, 4.9], 1.5)
    many(o, "left", 0.1, [16.0, 19.5, 23.0], 1.4, [1.6, 4.9], 1.5)
    many(o, "left", 3.9, [6.0, 10.5], 1.4, [1.6, 4.9], 1.5)
    many(o, "back", 25.4, [2.6, 6.8], 1.6, [1.6, 4.9], 1.5)
    many(o, "back", 25.3, [22.0, 25.2, 28.4], 1.6, [1.6, 4.9], 1.5)
    many(o, "back", 13.9, [11.5, 14.4, 17.3], 1.6, [1.6, 4.9], 1.5)
    add(o, 245772041, "Pawilon usługowy z galeriami, ul. Hoża 9", [22.9825577, 53.8396379],
        [[3.9, 30.6, 3.4, 13.9], [30.5, 35.6, 5.0, 22.7], [0.1, 9.5, 13.8, 25.4], [19.3, 31.1, 13.8, 25.3]],
        dict(wall=wall, roof=sheet, plinth="#8a7a6e"), "about 36 x 25 m, two storeys, street eave 7.4 m, top about 10 m.",
        "a white two-storey pavilion of small shops and services: an open gallery along the upper floor under a projecting grey sheet roof, open stair towers between pale fins with slanting tops at both ends. Seen: the street front. The stairs are simplified, the order of doors and windows behind the gallery is near the truth only; the many shop boards are left out." + unseen,
        "1990s by its forms.", base=0.0)

    # --- 11 to 13A, the row of houses with shops
    row_age = "1990s by its forms."

    def dormer(o, a, b, low, eave, top, wall, sheet, line=0.0, deep=5.0, over=0.35):
        _gablet(o, a, b, line, deep, low, eave, top, wall, sheet, over)

    def arch(o, line, a, b, spring, crown, high, color, deep=0.4):
        _arcade(o, [(a, b)], line, line + deep, spring, crown, high, color)

    o = _School(h)
    wall, sheet = "#b9dcc0", "#5a8548"
    o.body(0.5, 14.4, 0.9, 9.4, 6.9, plinth_m=0.7)
    o.block(8.1, 14.4, 0.0, 1.0, 3.95, 6.95, wall)
    o.block(0.5, 5.6, 0.1, 1.0, 0.0, 6.95, wall)
    o.roof("gable", "parallel", (0.3, 14.4, 0.0, 9.6), 7.0, 11.8, 0.4, color=sheet, gable=wall, verge_m=[0.3, 0.0])
    o.block(5.3, 8.4, -0.15, 1.0, 3.8, 7.0, wall)
    dormer(o, 5.3, 8.4, 6.9, 9.6, 11.1, wall, sheet, -0.15)
    dormer(o, 10.6, 13.6, 6.9, 9.4, 10.9, wall, sheet, 0.3)
    pane(o, "front", -0.15, 6.1, 7.7, 8.0, 9.35)
    pane(o, "front", -0.15, 6.1, 7.7, 5.2, 6.7)
    pane(o, "front", 0.3, 11.3, 12.9, 7.75, 9.1)
    for a, b in ((8.7, 9.9), (11.4, 13.1)):
        pane(o, "front", 0.0, a, b, 5.1, 6.6)
    pane(o, "front", 0.1, 2.6, 4.2, 5.1, 6.6)
    pane(o, "front", 0.1, 1.5, 4.8, 1.2, 3.4, panes=3)
    o.box("front", 0.9, 5.7, 8.1, 0, 0.04, 0.7, 3.8, "#9ab8a0")
    leaf(o, "front", 0.9, 7.3, 1.1, 0.8, 3.0, "#4a555b")
    stairs(o, "front", 0.9, 5.6, 8.1, 2.4, 0.8, 5, "#a9a49b")
    for a, b in ((8.7, 9.9), (11.0, 12.2)):
        pane(o, "front", 0.9, a, b, 1.3, 3.2)
    o.block(14.1, 14.4, 0.0, 0.9, 0, 3.0, wall)
    o.block(12.8, 13.1, 0.0, 0.9, 0, 3.0, wall)
    arch(o, 0.0, 13.1, 14.1, 2.9, 3.6, 4.0, wall)
    leaf(o, "front", 0.9, 13.6, 0.9, 0.7, 2.9, "#6a4634", brown)
    o.block(12.9, 14.4, -1.2, 0.9, -0.5, 0.7, "#8f5a48")
    many(o, "left", 0.5, [2.8, 6.6], 1.3, [5.1, 8.0], 1.3)
    many(o, "left", 0.5, [5.0], 1.3, [1.3], 1.5)
    many(o, "back", 9.4, [2.4, 5.8, 9.4, 12.6], 1.4, [1.3, 4.6], 1.4)
    skylight(o, "front", 0, 3.6, 1.8, 2.8, 7.0, 1.0)
    stack(o, 9.4, 5.0, 11.0, 12.8, (1.1, 0.5), wall)
    add(o, 245772613, "Miętowy dom w rzędzie, ul. Hoża 11", [22.9828787, 53.8399380], [[0.5, 14.4, 0.9, 9.4]],
        dict(wall=wall, roof=sheet, plinth="#8fae96"), "13.9 x 9.4 m, eaves 7 m, ridge 11.8 m along the street, front gables to 11 m.",
        "the end house of a row with shops below: mint-green plaster, a green sheet roof, one narrow gabled bay rising from the first floor and one gabled dormer, the first floor projecting over the entrances, an arched porch on the right. Seen: the whole front and part of the left end. Shop boards are left out." + unseen, row_age)

    o = _School(h)
    orange, pale, tile, edge = "#d9a679", "#d3d3b0", "#5b4d42", "#8d9ba0"
    o.body(0, 17.1, 0.9, 9.5, 6.8, plinth_m=0.8)
    o.roof("gable", "parallel", (0, 17.1, 0.0, 9.6), 6.95, 11.8, 0.4, color=tile, gable=orange, verge_m=0.0)
    for a, b in ((0.0, 4.2), (5.1, 9.4), (13.3, 17.1)):
        o.block(a, b, 0.0, 1.0, 3.95, 6.9, orange)
    for a, b, top in ((0.2, 4.5, 11.2), (5.1, 9.6, 11.5)):
        dormer(o, a, b, 6.8, 9.3, top, orange, edge, 0.0, 5.0, 0.45)
        mid = (a + b) / 2
        _arched(o, "front", 0.0, mid - 0.8, mid + 0.8, 7.8 if a < 1 else 7.7, 9.0 if a < 1 else 9.3, rise=0.7)
    for t in (10.5, 11.3, 13.8, 14.6):
        skylight(o, "front", 0, t, 1.6, 2.7, 6.95, 1.01, half=0.34)
    for a, b, line in ((1.0, 2.9, 0.0), (4.35, 4.95, 0.9), (6.6, 8.4, 0.0), (9.9, 11.7, 0.9), (14.3, 16.2, 0.0)):
        pane(o, "front", line, a, b, 5.2, 6.6, panes=1 if b - a < 1 else 2)
    for a, b in ((1.8, 3.1), (10.0, 11.2), (11.6, 12.8)):
        pane(o, "front", 0.9, a, b, 1.2, 3.2)
    leaf(o, "front", 0.9, 7.4, 1.2, 0.8, 3.0, "#4a555b")
    stairs(o, "front", 0.9, 6.2, 9.2, 2.4, 0.8, 5, "#a9a49b")
    leaf(o, "front", 0.9, 15.4, 1.0, 0.8, 2.9, "#4a555b")
    stairs(o, "front", 0.9, 13.5, 17.1, 2.4, 0.8, 5, "#a9a49b")
    for t in (13.3, 16.8):
        o.block(t, t + 0.3, 0.0, 0.9, 0, 3.0, orange)
    arch(o, 0.0, 13.6, 16.8, 2.4, 3.6, 4.0, orange)
    leaf(o, "front", 0.9, 0.6, 0.9, 0.7, 2.8, "#6a4634", brown)
    o.block(0, 1.2, -1.2, 0.9, -0.5, 0.7, "#8f5a48")
    many(o, "back", 9.5, [2.4, 6.2, 10.4, 14.6], 1.5, [1.3, 4.6], 1.4)
    stack(o, 10.0, 5.2, 11.0, 12.6, (1.1, 0.5), "#8d9ba0")
    add(o, 245772611, "Pomarańczowy dom w rzędzie, ul. Hoża 11A", [22.9830084, 53.8400567], [[0, 17.1, 0.9, 9.5]],
        dict(wall=pale, roof=tile, plinth="#8f5a48"), "17.1 x 9.5 m, eaves 7 m, ridge 11.8 m along the street, two gabled dormers to 11.3 m.",
        "a row house in peach-orange and pale olive: the first floor projects in three bays, two wide gabled dormers with round-headed windows and grey-blue edges, a dark tiled roof with roof windows, an arched porch on the right. Seen: the whole front, in parts behind a young tree. Shop boards are left out." + unseen, row_age)

    terracotta = "#b5603f"

    def big(o, t0, a, b, t1, left_open, wall, tile, peak, attic):
        """One of the twin houses 11B and 11C: a wide front gable a..b standing over an arcade, a recess with balconies on one side and a low link on the other."""
        o.body(t0, t1, 2.0, 9.4, 7.6, plinth_m=1.1)
        o.body(a, b, 1.2, 2.1, 7.6, plinth_m=1.1)
        o.roof("gable", "parallel", (t0, t1, 1.0, 9.6), 8.0, 12.5, 0.35, color=tile, gable=wall, verge_m=0.0)
        o.block(t0, t1, 2.0, 9.4, 7.5, 8.0, wall)
        o.block(a, b, 0.0, 4.5, 4.45, 8.95, wall)
        o.roof("gable", "perpendicular", (a, b, 0.0, 6.5), 8.95, peak, 0.35, color=tile, gable=wall, verge_m=[0.35, 0.0])
        mid, n = (a + b) / 2, 3
        spans = [(a + 0.35 + (b - a - 0.35) * k / n, a + (b - a - 0.35) * (k + 1) / n) for k in range(n)]
        _arcade(o, spans, 0.0, 0.4, 3.5, 4.2, 4.5, wall)
        for k in range(n + 1):
            t = a + (b - a - 0.35) * k / n
            o.block(t, t + 0.35, 0.0, 0.4, 0, 3.55, wall)
        for k, (p, q) in enumerate(spans):
            if k == 1:
                leaf(o, "front", 1.2, (p + q) / 2, 1.8, 1.2, 3.4, "#4a555b")
            else:
                pane(o, "front", 1.2, p + 0.4, q - 0.3, 1.7, 3.5, transom=0.5)
        stairs(o, "front", 0.0, spans[1][0] - 0.2, spans[1][1] + 0.2, 2.6, 1.15, 7, terracotta, terracotta)
        o.block(a, b, 0.0, 1.3, -0.5, 1.15, terracotta)
        for s in (spans[1][0] - 0.3, spans[1][1] + 0.3):
            for k in range(6):
                o.block(s - 0.03, s + 0.03, -2.4 + 0.4 * k, -2.35 + 0.4 * k, 0.1 + 0.2 * k, 1.1 + 0.2 * k, "#3c3735")
        for t in (mid - 1.25, mid + 1.25):
            pane(o, "front", 0.0, t - 0.85, t + 0.85, 8.8, 10.2)
            pane(o, "front", 0.0, t - 0.85, t + 0.85, 6.0, 7.4)
        for t in (a + 1.15, b - 1.15):
            pane(o, "front", 0.0, t - 0.55, t + 0.55, 6.0, 7.4)
        c, e = (t0, a) if left_open else (b, t1)                                             # the recess with its two balconies
        for y in (5.0, 7.9):
            o.block(c, e, 0.5, 2.1, y - 0.2, y, "#c9c5b8")
            o.rail("front", 0.6, c + 0.05, e - 0.05, 0.0, y, "#5a3a30", 1.0, 0.16)
            leaf(o, "front", 2.0, (c + e) / 2, 0.95, y, y + 2.1, "#4a555b")
        _gablet(o, c, e, 1.9, 5.0, 7.5, 10.1, 11.2, wall, tile, 0.25)
        pane(o, "front", 2.0, (c + e) / 2 - 0.7, (c + e) / 2 + 0.7, 1.6, 3.2)
        many(o, "back", 9.4, [t0 + (t1 - t0) * (k + 0.5) / 4 for k in range(4)], 1.4, [1.5, 4.8], 1.4)
        return mid

    o = _School(h)
    wall, tile = "#e9e5d4", "#9c443a"
    mid = big(o, 0.0, 2.6, 13.2, 15.2, True, wall, tile, 12.7, None)
    balcony(o, "front", 0.0, mid - 1.5, mid + 1.5, 0.8, 5.5, "#5a3a30", "#c9c5b8", step=0.12)
    leaf(o, "front", 2.0, 14.2, 1.0, 1.15, 3.2, "#4a3a32")
    stairs(o, "front", 2.0, 13.4, 15.2, 2.6, 1.1, 6, terracotta)
    pane(o, "front", 2.0, 13.8, 14.6, 5.2, 6.4, panes=1)
    o.box("front", 2.0, 13.2, 15.2, 0, 0.04, 1.1, 4.4, "#4a3d36")
    leaf(o, "front", 1.95, 14.2, 1.0, 1.15, 3.2, "#4a555b")
    stack(o, 11.6, 4.0, 11.4, 13.6, (0.9, 0.5), "#d9c58c")
    add(o, 245772614, "Kremowy dom ze szczytem w rzędzie, ul. Hoża 11B", [22.9831398, 53.8401796], [[0, 15.2, 2.0, 9.4], [2.6, 13.2, 1.2, 2.1]],
        dict(wall=wall, roof=tile, plinth="#7c4436"), "15.2 x 9.4 m, the main gable 10.6 m wide and 12.7 m high, roof ridge 12.5 m along the street.",
        "a cream house with a wide street gable over a raised arcade of shops, terracotta steps, balconies in a recess on the left and a low link with its own door on the right, red tiled roof. Seen: the whole front above parked cars. Shop boards and the awning are left out." + unseen, row_age)

    o = _School(h)
    wall = "#e3e3c6"
    mid = big(o, 0.0, 2.0, 12.2, 15.1, False, wall, "#a5564c", 12.8, None)
    balcony(o, "front", 0.0, mid - 1.6, mid + 1.6, 0.8, 8.4, "#3c3735", "#c9c5b8", step=0.12)
    balcony(o, "front", 0.0, mid - 1.6, mid + 1.6, 0.8, 5.5, "#4a4038", "#c9c5b8", solid="#5a4a40")
    o.shape("front", 0.0, [(mid - 0.8, 10.9), (mid, 11.7), (mid + 0.8, 10.9)], "#4a555b", out=0.06)
    o.text("front", 0.0, 3.7, 4.6, 0.3, "UL. HOŻA 11C", "#3f8a5a", out=0.05)
    leaf(o, "front", 2.0, 0.95, 1.4, 1.1, 3.3, "#8a5a32", "#7a4a28")
    stairs(o, "front", 2.0, 0.0, 2.0, 2.6, 1.1, 6, "#b59a80")
    pane(o, "front", 2.0, 0.6, 1.3, 5.2, 6.4, panes=1)
    stack(o, 0.6, 4.4, 11.6, 13.6, (0.9, 0.5), "#d9c58c")
    add(o, 245772612, "Jasny dom ze szczytem w rzędzie, ul. Hoża 11C", [22.9832576, 53.8402924], [[0, 15.1, 2.0, 9.4], [2.0, 12.2, 1.2, 2.1]],
        dict(wall=wall, roof="#a5564c", plinth="#7c4436"), "15.1 x 9.4 m, the main gable 10.2 m wide and 12.8 m high, roof ridge 12.5 m along the street.",
        "the twin of number 11B in pale yellow-green, with a triangular attic window, two balconies in the gable, the link with a wooden door on the left and the recess with balconies on the right; the address is painted under the first floor. Seen: the whole front. Shop boards are left out." + unseen, row_age)

    o = _School(h)
    cream, brick, tile = "#ecd9a2", "#b5674a", "#6b4438"
    o.body(0, 22.9, 0.9, 10.0, 7.7, plinth_m=0.5)
    o.body(0, 19.3, 9.9, 14.4, 6.9, plinth_m=0.5)
    o.roof("gable", "parallel", (0, 22.9, 0.1, 10.0), 7.85, 12.2, 0.4, color=tile, gable=cream, verge_m=[0.0, 0.3])
    slope(o, 0, 19.4, 14.8, 8.0, 7.0, 9.0, cream, tile, floor=6.7)
    for a, b, p, q in ((2.6, 9.4, 4.0, 7.9), (12.0, 19.0, 13.5, 17.6)):
        mid = (p + q) / 2
        o.block(a, b, 0.0, 1.0, 4.0, 7.8, white)
        _crest(o, 0.0, 0.35, [(p, 9.4), (p + 0.9, 11.1), (q - 0.9, 11.1), (q, 9.4)], 7.7, white, top=tile)
        o.block(p, q, 0.3, 4.5, 7.7, 9.4, white, tile)
        tilt(o, p - 0.1, p + 0.95, 0.35, 4.6, 9.4, 11.15, white, tile, 9.2, n=8, over=0)
        tilt(o, q + 0.1, q - 0.95, 0.35, 4.6, 9.4, 11.15, white, tile, 9.2, n=8, over=0)
        o.block(p + 0.9, q - 0.9, 0.35, 4.6, 9.3, 11.15, white, tile)
        pts = [(mid - 1.45, 8.45), (mid - 0.75, 9.95), (mid + 0.75, 9.95), (mid + 1.45, 8.45)]
        o.shape("front", 0.0, [(mid - 1.65, 8.35), (mid - 0.85, 10.1), (mid + 0.85, 10.1), (mid + 1.65, 8.35)], "#fbfaf6", out=0.05)
        o.shape("front", 0.0, pts, "#4a555b", out=0.08)
        for t in (mid - 0.6, mid, mid + 0.6):
            o.box("front", 0.0, t - 0.03, t + 0.03, 0.05, 0.11, 8.45, 9.9, white)
        for t, w in ((mid - 2.0, 1.1), (mid, 1.8), (mid + 2.0, 1.1)):
            pane(o, "front", 0.0, t - w / 2, t + w / 2, 5.55, 7.2, transom=0.4)
        balcony(o, "front", 0.0, mid - 1.25, mid + 1.25, 0.6, 4.85, "#a5604a", "#d9c9b0", step=0.12)
        for t in (a + 0.15, a + 2.0, b - 2.0, b - 0.15):
            o.block(t - 0.18, t + 0.18, 0.1, 1.0, 0, 4.05, brick)
        o.block(a, b, 0.1, 1.0, -0.5, 0.55, brick)
        o.block(a, b, 0.05, 1.0, 3.65, 4.02, brick)
        for p1, q1 in ((a + 0.4, a + 1.75), (a + 2.25, b - 2.25), (b - 1.75, b - 0.4)):
            pane(o, "front", 0.7, p1, q1, 1.0, 3.5, "#8a5a48", panes=1 if q1 - p1 < 2 else 2, transom=0.4)
    pane(o, "front", 0.9, 9.8, 11.5, 5.3, 6.8)
    pane(o, "front", 0.9, 9.6, 11.8, 0.4, 3.0, "#5a4038", panes=3, transom=0.5)
    stairs(o, "front", 0.9, 9.5, 11.9, 1.4, 0.4, 2, "#a9a49b")
    skylight(o, "front", 0.1, 10.7, 2.2, 3.1, 7.85, 0.88)
    leaf(o, "front", 0.9, 1.5, 1.4, 0.7, 3.1, "#e6e6e2")
    stairs(o, "front", 0.9, 0.4, 2.5, 2.2, 0.7, 4, brick)
    for t in (0.95, 2.05):
        for y in (4.8, 6.3):
            pane(o, "front", 0.9, t - 0.32, t + 0.32, y, y + 0.7, panes=1)
    o.box("front", 0.9, 1.4, 1.6, 0, 0.35, 3.6, 4.1, "#3c3735")
    o.box("front", 0.9, 19.4, 22.8, 0, 0.04, 4.6, 7.2, white)
    for y in (1.5, 2.4, 3.3, 4.2):
        o.box("front", 0.9, 19.4, 22.8, 0, 0.03, y, y + 0.06, "#d9c58c")
    o.block(19.2, 24.5, -1.6, 0.9, -0.5, 0.55, brick)
    o.rail("front", -1.5, 19.3, 24.4, 0.0, 0.55, "#7a4436", 0.95, 0.15)
    many(o, "right", 22.9, [3.5, 7.0], 1.3, [1.3, 4.9], 1.4)
    pane(o, "right", 22.9, 4.4, 5.8, 8.8, 10.1)
    many(o, "back", 14.4, [2.4, 6.4, 10.4, 14.4, 17.6], 1.5, [1.3, 4.4], 1.4)
    for t in (3.6, 9.6):
        stack(o, t, 4.4, 10.6, 12.8, (0.8, 0.6), red_brick)
    add(o, 245772615, "Dom z dwiema białymi wieżyczkami, ul. Hoża 13A", [22.9834079, 53.8404331], [[0, 22.9, 0.9, 10.0], [0, 19.3, 9.9, 14.4]],
        dict(wall=cream, roof=tile, plinth="#9a5a48"), "22.9 x 14.4 m, eaves 7.9 m, ridge 12.2 m along the street.",
        "the right end house of the row: two white first-floor bays on terracotta brick piers, above each an attic front with cut corners and a wide window of the same shape, small bowed balconies, cream walls between, four tiny square windows over the left door, a terrace at the right end. Seen: the whole front. The bow of the balconies is drawn straight. Shop boards are left out." + unseen, row_age)

    # --- 13
    o = _School(h)
    block, ochre, sheet = "#c9b98f", "#b98546", "#a0503f"
    o.body(0, 10.3, 0, 8.6, 2.75, plinth_m=0.2)
    o.body(10.2, 14.8, 2.4, 8.6, 2.75, plinth_m=0.2)
    o.body(0, 6.0, 8.5, 13.4, 2.6, plinth_m=0.2)
    o.roof("gable", "parallel", (0, 14.8, 0, 8.6), 2.85, 5.6, 0.35, color=sheet, gable="#8a6a4a", verge_m=0.25, pattern="timber_upright")
    o.roof("gable", "perpendicular", (0, 6.0, 6.5, 13.4), 2.7, 4.4, 0.25, color=sheet, gable="#8a6a4a", verge_m=[0.0, 0.25], pattern="timber_upright")
    o.box("front", 0, 5.4, 10.3, 0, 0.04, 0.1, 2.7, ochre)
    o.box("front", 0, 7.5, 9.3, 0, 0.07, 1.1, 2.4, "#a5672f")
    pane(o, "front", 0, 2.0, 3.1, 1.1, 2.3, brown)
    o.field("front", 10.3, 14.8, 0.2, 2.6, "#6f4a34", start=1.0)
    leaf(o, "front", 2.4, 11.8, 0.9, 0.15, 2.2, "#d9d5cc", "#5a3a2a")
    pane(o, "front", 2.4, 13.0, 14.0, 1.1, 2.2)
    for t in (12.5, 14.7):
        o.block(t - 0.07, t + 0.07, 0.05, 0.19, 0, 2.8, "#5a3a2a")
    many(o, "left", 0, [3.0, 6.4, 11.0], 1.0, [1.1], 1.2)
    many(o, "right", 14.8, [5.6], 1.0, [1.1], 1.2)
    many(o, "back", 8.6, [8.4, 12.2], 1.0, [1.1], 1.2)
    stack(o, 9.4, 4.0, 5.1, 6.5, (1.1, 0.6), "#5a4038")
    add(o, 245772715, "Stary parterowy dom, ul. Hoża 13", [22.9842081, 53.8411741], [[0, 10.3, 0, 8.6], [10.2, 14.8, 2.4, 8.6], [0, 6.0, 8.5, 13.4]],
        dict(wall=block, roof=sheet, plinth="#8a8073"), "14.8 x 8.6 m, eaves 2.85 m, ridge 5.6 m along the street, a rear wing to 4.4 m.",
        "a very low old house under a seamed red sheet roof with a dark brick chimney: pale brick at the left end, an ochre boarded part in the middle, a deep brown porch on the right. Seen: the front behind bushes; windows at the right end are estimates." + unseen,
        "pre-1940 looks plausible: very low walls, long shape, the ridge along the street.")

    # --- 15
    o = _School(h)
    brick, tile = "#d3b46a", "#46604f"
    o.body(0, 11.5, 0, 9.8, 4.1, plinth_m=1.3, pattern="brick")
    o.roof("gable", "parallel", (0, 11.5, -0.2, 9.8), 4.25, 8.1, 0.45, color=tile, gable=brick, verge_m=[0.35, 0.6])
    pane(o, "front", 0, 8.0, 9.5, 2.1, 3.75, brown)
    pane(o, "front", 0, 2.0, 3.6, 2.1, 3.75, brown)
    pane(o, "front", 0, 5.0, 6.3, 2.1, 3.75, brown)
    for t in (2.8, 8.75):
        pane(o, "front", 0, t - 0.4, t + 0.4, 0.45, 0.95, brown)
    o.box("front", 0, -0.2, 11.7, 0, 0.42, 4.05, 4.22, brown)
    leaf(o, "right", 11.5, 5.0, 0.95, 4.7, 6.7, "#4a555b", brown)
    balcony(o, "right", 11.5, 3.4, 6.6, 1.0, 4.65, brown, "#b5a882")
    many(o, "right", 11.5, [2.6, 7.4], 1.3, [2.1], 1.5, brown)
    pane(o, "left", 0, 4.2, 5.6, 5.0, 6.3, brown)
    many(o, "left", 0, [2.6], 1.3, [2.1], 1.5, brown)
    leaf(o, "left", 0, 6.4, 1.0, 1.3, 3.4, "#6a4634", brown, steps=6)
    many(o, "back", 9.8, [2.4, 5.8, 9.2], 1.4, [2.1], 1.5, brown)
    for t in (5.3, 9.2):
        stack(o, t, 4.4, 7.5, 9.1, (0.9, 0.6), "#d3b46a")
    add(o, 245772717, "Dom z żółtej cegły, ul. Hoża 15", [22.9843784, 53.8413286], [[0, 11.5, 0, 9.8]],
        dict(wall=brick, roof=tile, plinth="#8f8468"), "11.5 x 9.8 m, eaves 4.25 m, ridge 8.1 m along the street, a raised ground floor.",
        "a yellow brick house with a green tiled roof, brown windows, two yellow brick chimneys and a balcony in the right gable under the projecting roof. Seen: the right half of the front and the right gable; a spruce hides the left half, its windows are estimates." + unseen,
        "1980s to 1990s by its brick and roof.")

    # --- 17
    o = _School(h)
    wood, tile, post = "#cfa044", "#b5533a", "#2f5f4a"
    o.body(0, 3.2, 0, 10.8, 4.3, plinth_m=1.5, pattern="timber")
    o.body(3.1, 8.2, 1.7, 10.8, 4.3, plinth_m=1.5, pattern="timber")
    o.body(8.1, 11.5, 0, 10.8, 4.3, plinth_m=1.5, pattern="timber")
    o.roof("half_hip", "parallel", (0, 11.5, 0, 10.8), 4.4, 8.4, 0.5, color=tile, gable="#8a7a68", hip_from=0.5, pattern="timber_upright")
    o.block(3.1, 8.2, 0.0, 1.8, -0.5, 1.75, "#a9a49b", "#8a6a4a")                           # verandah floor on a white lattice
    for k in range(17):
        for j in range(5):
            if (k + j) % 2:
                o.box("front", 0, 3.15 + 0.3 * k, 3.4 + 0.3 * k, 0, 0.04, 0.25 + 0.27 * j, 0.48 + 0.27 * j, white)
    for t in (3.25, 5.1, 6.75, 8.05):
        o.block(t - 0.09, t + 0.09, 0.05, 0.23, 1.75, 4.35, post)
        for s in (-1, 1):
            if 3.2 < t + s * 0.5 < 8.1:
                o.shape("front", 0.05, [(t, 4.3), (t + s * 0.55, 4.3), (t, 3.7)], post, out=0.0, back=-0.15, rows=6)
    o.rail("front", 0.1, 3.3, 5.0, 0, 1.75, post, 0.9, 0.13)
    o.rail("front", 0.1, 6.8, 8.0, 0, 1.75, post, 0.9, 0.13)
    for k in range(6):
        o.block(4.6 - 0.1 * (5 - k), 7.2 + 0.1 * (5 - k), -0.36 * (6 - k), 0.05, -0.5, 0.29 * (k + 1), "#8a6a60")
    pane(o, "front", 1.7, 3.5, 4.6, 2.5, 3.95, casing=white, wide=0.14, transom=0.5)
    leaf(o, "front", 1.7, 5.9, 1.15, 1.75, 3.85, "#eeece6", white)
    pane(o, "front", 1.7, 5.4, 6.4, 3.9, 4.2, panes=3)
    pane(o, "front", 1.7, 6.9, 7.9, 2.5, 3.95, casing=white, wide=0.12, transom=0.5)
    for t in (1.6, 9.8):
        pane(o, "front", 0, t - 0.55, t + 0.55, 2.4, 3.9, casing=white, wide=0.14, transom=0.5)
    sides(o, 0, 11.5, [2.6, 7.8], [2.4], 1.1, 1.5, casing=white, wide=0.14)
    for side, line in (("left", 0), ("right", 11.5)):
        pane(o, side, line, 4.8, 6.0, 5.0, 6.2, casing=white, wide=0.12)
    many(o, "back", 10.8, [2.2, 5.8, 9.2], 1.1, [2.4], 1.5, casing=white, wide=0.12)
    for k in range(60):                                                                     # climber on the left gable
        d, y = 0.2 + (k * 0.618 % 1) * 7.5, (k * 0.7549 % 1) ** 1.2 * 3.6
        o.box("left", 0, d - 0.3, d + 0.3, 0, 0.12 + 0.05 * (k % 4), y, y + 0.45, ("#4c6737", "#7a7a3a", "#8a5a38")[k % 3])
    for t in (4.8, 6.6):
        stack(o, t, 5.4, 7.8, 9.2, (0.9, 0.6), "#8a5a48")
    add(o, 245772716, "Żółty drewniany dom z podcieniem, ul. Hoża 17", [22.9845242, 53.8414609], [[0, 3.2, 0, 10.8], [3.1, 8.2, 1.7, 10.8], [8.1, 11.5, 0, 10.8]],
        dict(wall=wood, roof=tile, plinth="#9a948a"), "11.5 x 10.8 m, eaves 4.4 m, ridge 8.4 m along the street with clipped ends, the ground floor 1.7 m above the pavement.",
        "an old wooden house in yellow boards with white casings under a red tiled roof, a recessed verandah on green posts over a white lattice, worn steps in the middle and a climber on the left gable. Seen: the middle of the front and the left gable; trees hide both ends of the front, their windows are estimates. Shop boards are left out." + unseen,
        "pre-1940 looks plausible: log walls on a high base, clipped tiled roof, recessed verandah on posts.")

    # --- 19
    o = _School(h)
    wall, dark = "#c9aca0", "#54403a"
    o.body(0, 4.2, 2.2, 17.5, 7.0, plinth_m=1.0)
    o.body(4.1, 10.9, 0, 17.5, 6.8, plinth_m=1.0)
    tilt(o, -0.4, 4.1, 1.8, 17.8, 7.1, 9.1, wall, dark, 6.8)
    tilt(o, 11.3, 4.1, -0.35, 17.8, 6.8, 10.1, wall, dark, 6.6)
    pane(o, "front", 0, 5.9, 8.8, 2.0, 3.5, panes=3)
    pane(o, "front", 0, 5.9, 8.8, 4.9, 6.3, panes=3)
    pane(o, "front", 0, 5.9, 6.9, 7.3, 8.25)
    o.box("front", 2.2, 0, 4.1, 0, 2.0, 3.6, 7.0, wall)
    tilt(o, -0.4, 4.1, -0.1, 2.3, 7.1, 9.1, wall, dark, 6.8)
    leaf(o, "front", 2.2, 3.0, 1.1, 1.1, 3.2, "#7a5236", brown)
    stairs(o, "front", 2.2, 1.4, 4.1, 3.0, 1.1, 5, "#b9b4ab")
    o.block(1.0, 1.5, -0.8, 2.2, 0, 1.6, "#b5b8ba")
    many(o, "left", 0, [5.0, 9.0, 13.5], 1.4, [1.6, 4.7], 1.4)
    many(o, "right", 10.9, [4.0, 8.5, 13.0], 1.4, [1.6, 4.7], 1.4)
    many(o, "back", 17.5, [2.4, 7.6], 1.6, [1.6, 4.7], 1.4)
    stack(o, 4.4, 8.0, 9.4, 10.9, (0.6, 1.0), "#7a5a4c")
    add(o, 245893991, "Różowy dom o dwóch połaciach, ul. Hoża 19", [22.9856173, 53.8423991], [[0, 4.2, 2.2, 17.5], [4.1, 10.9, 0, 17.5]],
        dict(wall=wall, roof=dark, plinth="#8a3f36"), "10.9 x 17.5 m, two slopes that meet at different heights: 10.1 m on the right part, 9.1 m on the left one, outer eaves about 7 m.",
        "a pink plastered house of two storeys and an attic whose two roof slopes miss each other, wide three-part windows, a recessed entrance up five steps under the overhanging left part. Seen: the whole front. The shop sign and the number plate are left out." + unseen,
        "1970s to 1980s by its forms.")

    # --- 23
    o = _School(h)
    wall, dark = "#a39d8f", "#44403e"
    o.body(0, 9.4, 0, 9.2, 7.9, plinth_m=0.7)
    o.body(0, 9.4, 9.1, 12.4, 3.5, plinth_m=0.5)
    o.body(9.3, 12.5, 6.2, 12.4, 3.6, plinth_m=0.2)
    o.roof("hip", "parallel", (0, 9.4, 0, 9.2), 8.0, 9.4, 0.4, color=dark)
    o.block(-0.15, 9.5, 9.1, 12.6, 3.5, 3.75, dark, "#6d6a66")
    o.block(9.3, 12.7, 6.0, 12.6, 3.6, 3.85, dark, "#6d6a66")
    for a, b in ((1.35, 3.35), (6.15, 8.15)):
        pane(o, "front", 0, a, b, 1.9, 3.4, panes=3)
        pane(o, "front", 0, a, b, 5.0, 6.5, panes=3)
    o.box("front", 6.2, 9.8, 12.2, 0, 0.05, 0.1, 2.5, "#5a3f34", pattern="timber_upright")
    leaf(o, "right", 9.4, 3.4, 1.0, 0.8, 2.9, brown, steps=3)
    many(o, "right", 9.4, [3.4], 1.3, [5.0], 1.4)
    many(o, "left", 0, [2.6, 6.6], 1.4, [1.9, 5.0], 1.4)
    many(o, "back", 9.2, [2.4, 6.8], 1.5, [5.0], 1.4)
    stack(o, 4.7, 5.0, 8.8, 10.3, (1.0, 0.5), red_brick)
    add(o, 245893988, "Szara kostka, ul. Hoża 23", [22.9862319, 53.8428902], [[0, 9.4, 0, 9.2], [0, 9.4, 9.1, 12.4], [9.3, 12.5, 6.2, 12.4]],
        dict(wall=wall, roof=dark, plinth="#7d786c"), "9.4 x 9.2 m, two storeys, eaves 8 m, low hipped roof to 9.4 m, flat annexes behind and a garage 3.8 m high.",
        "a two-storey cube in bare grey plaster with four wide three-part windows and a brown garage set back on the right. Seen: the front above a hedge." + unseen, cube)

    # --- 25
    o = _School(h)
    wood, tile, black = "#8a3a28", "#4f443e", "#3a302c"
    o.body(0, 9.2, 2.3, 13.6, 4.2, plinth_m=0.4, pattern="timber")
    o.body(3.4, 6.9, 0.1, 2.4, 2.2, plinth_m=0.4, pattern="timber")
    o.block(0, 9.2, 7.5, 13.6, 4.1, 5.8, wood)
    slope(o, -0.35, 9.55, 1.9, 7.3, 4.2, 7.6, wood, tile, floor=4.0, n=22)
    slope(o, -0.35, 9.55, 14.0, 7.3, 5.7, 7.6, wood, tile, floor=5.5)
    slope(o, 3.1, 7.2, -0.3, 2.3, 2.45, 3.4, wood, tile, floor=2.2, n=12)
    pane(o, "front", 2.3, 1.75, 3.1, 1.2, 2.6, casing=black, wide=0.12)
    pane(o, "front", 0.1, 4.2, 6.4, 0.9, 2.15, casing=black, wide=0.12)
    for t in (3.5, 6.8):
        o.box("front", 0.1, t - 0.07, t + 0.07, 0, 0.06, 0, 2.3, black)
    for t in (0.07, 9.13):
        o.box("front", 2.3, t - 0.07, t + 0.07, 0, 0.06, 0, 4.1, black)
    for t in (2.4, 6.4):
        skylight(o, "front", 1.9, t, 2.4, 3.3, 4.2, 0.63)
    leaf(o, "right", 9.2, 5.0, 1.0, 0.5, 2.6, "#4a3a32", black, steps=2)
    many(o, "right", 9.2, [9.0, 12.0], 1.2, [1.2], 1.4, casing=black, wide=0.1)
    many(o, "left", 0, [5.0, 9.0, 12.0], 1.2, [1.2], 1.4, casing=black, wide=0.1)
    pane(o, "left", 0, 6.4, 7.8, 4.6, 5.9, casing=black, wide=0.1)
    pane(o, "right", 9.2, 6.4, 7.8, 4.6, 5.9, casing=black, wide=0.1)
    many(o, "back", 13.6, [2.6, 6.6], 1.5, [1.2, 4.0], 1.3, casing=black, wide=0.1)
    stack(o, 4.3, 7.4, 6.9, 8.6, (0.7, 0.6), red_brick)
    add(o, 245893990, "Czerwony drewniany dom, ul. Hoża 25", [22.9864403, 53.8430591], [[0, 9.2, 2.3, 13.6], [3.4, 6.9, 0.1, 2.4]],
        dict(wall=wood, roof=tile, plinth="#5a4a42"), "9.2 x 11.3 m, street eaves 4.2 m, ridge 7.6 m along the street, the rear slope is flatter and ends at 5.7 m, a porch 2.2 m forward.",
        "a red-brown boarded house with black corner boards and casings, a dark tiled roof with two roof windows and a glazed porch under its own lean roof. Seen: the whole front." + unseen,
        "pre-1940 core plausible by size and place, boards, roof and rear renewed.")

    # --- 29
    o = _School(h)
    wood, tile, grey = "#87633d", "#26292b", "#b5b8ba"
    o.body(0, 11.5, 0, 7.7, 3.5, plinth_m=0.1, pattern="timber_upright")
    o.roof("gable", "parallel", (0, 11.5, 0, 7.7), 3.65, 7.0, 0.5, color=tile, gable=wood, verge_m=[0.1, 0.3], pattern="timber_upright")
    o.box("front", 0, -0.1, 11.8, 0, 0.5, 3.4, 3.62, tile)
    for a, b in ((8.7, 10.2), (6.2, 7.7)):
        pane(o, "front", 0, a, b, 0.5, 2.25, grey, panes=1)
        o.box("front", 0, a - 0.12, b + 0.12, 0, 0.16, 0.38, 0.47, "#8d9194")
    leaf(o, "front", 0, 4.1, 1.3, 0.1, 2.2, "#c9cccd", grey)
    pane(o, "front", 0, 1.0, 2.5, 0.5, 2.25, grey, panes=1)
    many(o, "right", 11.5, [3.8], 1.4, [0.9], 1.3, grey)
    pane(o, "right", 11.5, 3.2, 4.5, 4.4, 5.6, grey)
    many(o, "back", 7.7, [2.4, 6.0, 9.4], 1.5, [0.6], 1.6, grey)
    stack(o, 1.8, 4.0, 6.5, 7.8, (0.8, 0.6), tile)
    add(o, 245893993, "Dom Seniora, ul. Hoża 29", [22.9867735, 53.8433234], [[0, 11.5, 0, 7.7]],
        dict(wall=wood, roof=tile, plinth="#77706a"), "11.5 x 7.7 m, eaves 3.65 m, ridge 7 m along the street.",
        "a low renewed house right on the pavement in wood-coloured upright panels with a glossy black tiled roof, grey window frames and a plain grey door. Seen: the right two thirds of the front from very near; the left window is an estimate. Boards and banners are left out." + unseen,
        "old low house by its size and place on the line, wholly rebuilt about 2020.")

    # --- 31
    o = _School(h)
    wall, tile = "#a5a49f", "#7f4638"
    o.body(0, 14.0, 0, 12.7, 4.5, plinth_m=0.5)
    o.roof("hip", "parallel", (0, 14.0, 0, 12.7), 4.6, 8.9, 0.5, color=tile)
    o.block(2.9, 10.6, 0.5, 6.6, 4.5, 8.1, wall, tile)
    slope(o, 2.7, 10.8, 0.2, 6.8, 8.1, 9.5, wall, tile, floor=8.0)
    slope(o, 2.7, 10.8, 10.5, 6.6, 7.2, 9.5, wall, tile, floor=7.0)
    for t in (4.8, 8.9):
        pane(o, "front", 0.5, t - 0.55, t + 0.55, 5.7, 7.2, brown)
    for a, b in ((1.5, 3.2), (4.7, 5.7), (6.7, 8.0), (9.0, 10.2), (11.8, 13.0)):              # windows behind lowered grey shutters
        o.box("front", 0, a - 0.08, b + 0.08, 0, 0.05, 1.7, 3.6, brown)
        o.box("front", 0, a, b, 0.04, 0.08, 1.75, 3.45, "#b5b3ab")
        for k in range(8):
            o.box("front", 0, a, b, 0.07, 0.085, 1.85 + 0.2 * k, 1.88 + 0.2 * k, "#96948c")
    o.box("front", 0, 0, 14.0, 0, 0.12, 4.2, 4.4, "#bcbbb5")
    skylight(o, "front", 0, 11.7, 1.6, 2.6, 4.6, 0.68)
    sides(o, 0, 14.0, [3.0, 7.0, 10.2], [1.8], frame=brown)
    many(o, "back", 12.7, [2.4, 11.4], 1.4, [1.8], 1.4, brown)
    leaf(o, "back", 12.7, 7.0, 1.1, 0.5, 2.7, "#6a4634", brown, steps=2)
    stack(o, 6.8, 6.8, 9.0, 10.5, (1.0, 0.6), red_brick)
    add(o, 245893989, "Szary dom z piętrową wystawką, ul. Hoża 31", [22.9869745, 53.8434794], [[0, 14.0, 0, 12.7]],
        dict(wall=wall, roof=tile, plinth="#7d7c77"), "14 x 12.7 m, eaves 4.6 m, ridge about 9 m, a raised middle part 7.7 m wide with its eave at 8.1 m.",
        "a wide one-storey house in grey rough plaster with a red-brown tiled roof and a two-window upper storey in the middle of the front, lowered shutters on the ground floor. Seen: the front above a dense hedge." + unseen,
        "1930s to 1950s by its shape, the raised middle later.")
    return E


def _kopernika(h):
    """Ul. Kopernika from the market to ul. Zygmuntowska. Shop signs and banners are left out on purpose."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt = _kit(h, "ul. Kopernika, Augustów")
    unseen = " The rear and every side that the street does not show are estimates."
    white, brown, red_brick, steel = "#f0efeb", "#6a4634", "#a5573f", "#4a4e52"
    cube = "1960s to 1980s cube by its shape."
    log = "pre-1940 looks plausible: a low log house on the old line."

    def shell(o, t0, t1, d0, d1, eave, ridge, kind="gable", axis="parallel", roof="#6a4a40", wall="#d8d2c4", over=0.4, plinth=0.5, skin=None, gable=None, **more):
        """Walls and one roof over a rectangle."""
        o.body(t0, t1, d0, d1, eave - 0.1, plinth_m=plinth, **({"pattern": skin} if skin else {}))
        if kind != "flat":
            extra = dict(more)
            if kind in ("gable", "half_hip"):
                extra.setdefault("gable", gable or wall)
                if kind == "gable":
                    extra.setdefault("verge_m", 0.3)
            if skin and kind in ("gable", "half_hip"):
                extra["pattern"] = skin
            o.roof(kind, axis, (t0, t1, d0, d1), eave, ridge, over, color=roof, **extra)

    def rest(o, t0, t1, d0, d1, lows, width=1.25, high=1.4, frame=white, back=True, **more):
        """Plain estimated windows on the sides and the rear."""
        deep = d1 - d0
        cols = [d0 + deep * 0.28, d0 + deep * 0.72]
        many(o, "left", t0, cols, width, lows, high, frame, **more)
        many(o, "right", t1, cols, width, lows, high, frame, **more)
        if back:
            many(o, "back", d1, [t0 + (t1 - t0) * q for q in (0.22, 0.5, 0.78)], width, lows, high, frame, **more)

    # --- 2
    o = _School(h)
    brick, tile = "#c2a084", "#6a4236"
    shell(o, 0, 13.0, 0, 7.9, 3.4, 5.5, roof=tile, wall=brick, skin="brick")
    for a, b, mid in ((2.7, 5.6, 4.15), (7.2, 10.1, 8.6)):
        _gablet(o, a, b, -0.02, 4.0, 3.3, 5.0, 5.9, brick, tile, 0.3)
    pane(o, "front", -0.02, 3.5, 4.8, 3.95, 4.95, panes=1)
    leaf(o, "front", -0.02, 8.6, 0.9, 3.4, 4.95, "#dfe3e4", white)
    balcony(o, "front", 0, 7.5, 9.8, 0.8, 3.4, "#3c3735", "#b5afa2")
    pane(o, "front", 0, 0.9, 2.9, 1.0, 2.8)
    pane(o, "front", 0, 3.4, 4.8, 0.3, 2.8, panes=2, transom=0.3)
    pane(o, "front", 0, 5.4, 6.9, 0.2, 2.8, panes=2)
    leaf(o, "front", 0, 8.75, 0.95, 0.3, 2.6, "#8a3a2c", brown)
    pane(o, "front", 0, 9.9, 11.8, 1.0, 2.7)
    rest(o, 0, 13.0, 0, 7.9, [1.0], frame=white)
    add(o, 241440049, "Dom z dwoma wystawkami, ul. Kopernika 2", [22.9764445, 53.8443710], [[0, 13.0, 0, 7.9]],
        dict(wall=brick, roof=tile, plinth="#8a5a48"), "13 x 7.9 m, eaves 3.4 m, ridge 5.5 m along the street, two dormers to 5.9 m.",
        "a low house in pale brick with a brown roof: a gabled dormer with a window on the left, one with a small balcony on the right, two doors, shop windows. Seen: the whole front above a parked van. The front notch of the mapped outline is not visible on the spot and is left out." + unseen, "1990s to 2000s in its present form.")

    # --- 2A to 2C, a row of three town houses; the map draws the first one too short
    o = _School(h)
    brick, sheet = "#b5735a", "#5a4a42"
    shell(o, 0, 11.4, 0, 11.2, 7.6, 10.0, roof=sheet, wall=brick, skin="brick", over=0.3, verge_m=[0.0, 0.25])
    for a, b in ((1.1, 2.9), (8.1, 9.8)):
        pane(o, "front", 0, a, b, 4.7, 6.2)
    for t in (5.5, 7.6):
        leaf(o, "front", 0, t, 0.95, 4.0, 6.2, "#dfe3e4", white)
    balcony(o, "front", 0, 3.5, 9.4, 1.1, 3.95, "#7a3a30", "#8a5a4c", step=0.16)
    for t in (2.0, 5.9, 9.2):
        o.box("front", 0, t - 0.25, t + 0.25, 0, 0.04, 6.95, 7.2, "#4a3c38")
    pane(o, "front", 0, 1.6, 3.8, 0.9, 2.8)
    pane(o, "front", 0, 5.3, 6.4, 0.3, 2.9, "#e6e6e2", panes=1)
    leaf(o, "front", 0, 7.4, 0.95, 0.3, 2.4, "#eceae6", white)
    pane(o, "front", 0, 8.2, 10.2, 0.9, 2.8, panes=4)
    for k in range(11):
        o.box("front", 0, 8.2 + 0.2 * k - 0.015, 8.2 + 0.2 * k + 0.015, 0.1, 0.14, 0.9, 2.8, "#3c3735")
    many(o, "right", 11.4, [3.6], 1.1, [4.7], 1.4)
    many(o, "back", 11.2, [2.4, 5.7, 9.0], 1.4, [1.3, 4.6], 1.4)
    for t in (2.4, 9.8):
        stack(o, t, 5.4, 9.4, 11.0, (0.9, 0.5), red_brick)
    add(o, 241440038, "Ceglany dom w rzędzie, ul. Kopernika 2A", [22.9762272, 53.8444603], [[0, 11.4, 0, 11.2]],
        dict(wall=brick, roof=sheet, plinth="#8a5a4c"), "11.4 x 11.2 m, eaves 7.6 m, ridge 10 m along the street. The map draws only its left 6 m; the survey and the pictures show one house of twice that width, so the entry goes beyond the outline.",
        "a two-storey house in bare red brick with a long iron balcony before two doors, a barred window and two shop doors below, three small attic slots. Seen: the whole front and part of the right gable." + unseen, "1950s to 1970s by its brickwork and balcony.")

    o = _School(h)
    wall, edge, red = "#e9d9c8", "#bd8562", "#a52f2c"
    shell(o, 0, 12.0, 0, 11.2, 7.7, 10.1, roof="#7a4038", wall=wall, over=0.3, verge_m=0.0)
    o.block(3.5, 9.0, 0.05, 4.4, 7.6, 9.3, red)
    o.block(3.3, 9.2, -0.15, 4.6, 9.3, 9.45, "#7a2a28", "#8a3a34")
    for k in range(4):
        pane(o, "front", 0.05, 3.95 + 1.25 * k, 4.85 + 1.25 * k, 8.15, 9.1, panes=1)
    for a, b in ((0, 0.3), (11.7, 12.0)):
        o.field("front", a, b, 0.5, 7.4, edge)
    o.box("front", 0, 0, 12.0, 0, 0.05, 6.65, 6.95, edge)
    for t in (1.0, 2.4, 6.0, 9.3, 11.0):
        o.shape("front", 0, [(t - 0.28, 7.15), (t, 7.32), (t + 0.28, 7.15), (t, 6.98)], white, out=0.06)
    for t, y in ((0.9, 5.3), (4.0, 5.3), (4.6, 5.3), (7.0, 5.3), (7.6, 5.3), (11.2, 5.3), (2.4, 3.7), (9.3, 3.7)):
        o.shape("front", 0, [(t - 0.42, y), (t, y + 0.5), (t + 0.42, y), (t, y - 0.5)], edge, out=0.04)
    for a, b in ((1.6, 3.3), (8.2, 10.2)):
        pane(o, "front", 0, a, b, 4.6, 6.1, casing=edge, wide=0.16)
    leaf(o, "front", 0, 5.75, 0.9, 3.95, 6.1, "#dfe3e4", edge)
    balcony(o, "front", 0, 2.6, 7.9, 1.1, 3.9, "#7a4a3a", "#b58a70", step=0.16)
    for a, b in ((0.6, 3.1), (7.8, 10.4)):
        pane(o, "front", 0, a, b, 0.9, 2.9, casing=edge, wide=0.16, transom=0.35)
        o.box("front", 0, a - 0.1, b + 0.1, 0, 0.14, 0.6, 0.85, red)
    o.box("front", 0, 4.2, 7.0, 0, 0.03, 0.4, 3.6, "#b5a088")
    pane(o, "front", 0, 4.9, 6.3, 0.2, 2.9, transom=0.3)
    many(o, "back", 11.2, [2.4, 6.0, 9.6], 1.4, [1.3, 4.6], 1.4)
    add(o, 241440040, "Dom w romby, ul. Kopernika 2B", [22.9761148, 53.8445066], [[0, 12.0, 0, 11.2]],
        dict(wall=wall, roof="#7a4038", plinth=edge), "12 x 11.2 m, eaves 7.7 m, ridge 10.1 m along the street, a flat dormer 5.5 m wide to 9.4 m.",
        "a cream house covered with terracotta lozenges and window frames, a red box dormer with four windows over the eave, a balcony over the shop door. Seen: the whole front. Signs are left out." + unseen, "1950s to 1970s by its shape, decoration later.")

    o = _School(h)
    wall, tile = "#efecd9", "#4f4644"
    shell(o, 0, 12.0, 0, 11.2, 8.2, 11.0, roof=tile, wall=wall, over=0.5, plinth=0.3, verge_m=[0.3, 0.0])
    _crest(o, -0.05, 0.4, [(4.6, 11.0), (5.2, 11.1), (5.7, 11.5), (6.4, 11.7), (7.1, 11.7), (7.8, 11.5), (8.3, 11.1), (8.9, 11.0)], 8.0, wall, top="#8a7a5a")
    o.block(4.6, 8.9, 0.35, 5.0, 8.0, 10.6, wall, tile)
    pane(o, "front", -0.05, 5.9, 7.5, 8.8, 10.2)
    for a, b in ((2.7, 4.3), (8.5, 10.2)):
        pane(o, "front", 0, a, b, 5.1, 6.7)
    leaf(o, "front", 0, 6.4, 0.9, 4.35, 6.7, "#dfe3e4", white)
    balcony(o, "front", 0, 3.2, 8.0, 1.0, 4.3, "#7a4038", "#c9c2ad", step=0.16)
    for a, b in ((1.7, 4.0), (8.2, 10.3)):
        pane(o, "front", 0, a, b, 1.0, 3.0)
    leaf(o, "front", 0, 6.0, 1.0, 0.2, 2.8, "#4a555b", white)
    for t in (0.1, 11.8):
        o.box("front", 0, t - 0.06, t + 0.06, 0.02, 0.14, 0, 8.1, "#4a403c")
    many(o, "left", 0, [3.4, 7.8], 1.2, [1.2, 5.0], 1.4)
    many(o, "back", 11.2, [2.4, 6.0, 9.6], 1.4, [1.3, 5.0], 1.4)
    stack(o, 10.4, 5.6, 10.4, 12.0, (0.9, 0.5), red_brick)
    add(o, 241440041, "Kremowy dom z falistym szczytem, ul. Kopernika 2C", [22.9759650, 53.8445681], [[0, 12.0, 0, 11.2]],
        dict(wall=wall, roof=tile, plinth="#b5ad98"), "12 x 11.2 m, eaves 8.2 m, ridge 11 m along the street, the middle attic front 11.7 m high.",
        "a cream town house with a curved attic gable in the middle, a balcony with flowers below it and two shop windows. Seen: the whole front. Signs and the awning are left out." + unseen, "1990s to 2000s in its present form.")

    # --- 3
    o = _School(h)
    wall, green = "#e6e4df", "#2f8a68"
    shell(o, 0, 10.2, 0, 7.9, 2.9, 6.2, kind="half_hip", roof=green, wall=wall, over=0.4, plinth=0.2, hip_from=0.5, skin="timber")
    o.block(3.5, 6.6, 0.1, 3.4, 2.9, 5.6, wall)
    o.roof("hip", "parallel", (3.5, 6.6, 0.1, 3.6), 5.6, 6.4, 0.3, color=green)
    many(o, "front", 0.1, [4.1, 5.05, 6.0], 0.7, [4.3], 1.1, panes=1)
    lean(o, "front", 0, 1.3, 3.2, 7.0, 3.5, 2.9, green, over=0.1)
    for t in (3.3, 6.9):
        o.block(t - 0.07, t + 0.07, -1.2, -1.06, 0, 2.8, brown)
    leaf(o, "front", 0, 5.2, 1.0, 0.2, 2.5, "#3c3735", white)
    for a, b in ((1.1, 2.9), (7.1, 8.9)):                                                    # roller shutters, closed
        o.box("front", 0, a, b, 0, 0.06, 0.8, 2.5, "#f2f1ee")
        for k in range(8):
            o.box("front", 0, a, b, 0.05, 0.07, 0.9 + 0.2 * k, 0.93 + 0.2 * k, "#c9c8c4")
    many(o, "left", 0, [2.2, 5.6], 1.1, [1.0], 1.3)
    many(o, "right", 10.2, [2.2, 5.6], 1.1, [1.0], 1.3)
    many(o, "back", 7.9, [2.6, 7.4], 1.2, [1.0], 1.3)
    add(o, 250098911, "Niski dom z zielonym dachem, ul. Kopernika 3", [22.9755748, 53.8447261], [[0, 10.2, 0, 7.9]],
        dict(wall=wall, roof=green, plinth="#8a8a86"), "10.2 x 7.9 m, eaves 2.9 m, ridge 6.2 m along the street.",
        "a low house in white siding under a bright green sheet roof, a small upper storey with its own roof over the door, shutters on both windows. Seen: the front. The large red boards are left out on purpose." + unseen, "an old low house by its size and place is possible; all surfaces are new.")

    # --- 4
    o = _School(h)
    wall, gray, dark = "#eceae5", "#cbc6bd", "#4a4644"
    o.body(8.6, 26.2, 0, 14.9, 7.5, plinth_m=0.15)
    o.body(3.2, 8.7, 0.4, 14.9, 7.2, plinth_m=0.15)
    o.body(0, 3.3, 8.0, 14.9, 6.4, plinth_m=0.15)
    o.body(0.5, 24.2, 14.8, 59.2, 4.8, plinth_m=0.15)
    o.block(8.5, 26.35, -0.15, 15.0, 7.5, 7.66, dark, "#7d7a76")
    o.block(3.1, 8.6, 0.3, 15.0, 7.2, 7.32, dark, "#7d7a76")
    o.block(-0.1, 3.2, 7.9, 15.0, 6.4, 6.52, dark, "#7d7a76")
    o.block(0.4, 24.3, 14.9, 59.3, 4.8, 4.95, dark, "#8a8782")
    o.field("front", 3.2, 8.6, 0.15, 7.1, gray, start=0.4)
    o.block(3.2, 8.6, -0.5, 0.4, 3.3, 7.2, gray)                                             # the upper floor of the left part stands forward
    for a, b in ((10.2, 11.1), (12.0, 12.9), (13.8, 14.7), (15.7, 16.6), (18.4, 19.4), (21.5, 22.5), (23.3, 24.2)):
        pane(o, "front", 0, a, b, 4.9, 6.4, panes=1)
        o.box("front", 0, a - 0.06, b + 0.06, 0, 0.12, 4.75, 4.88, "#6a5a50")
    for a, b in ((9.9, 10.8), (11.8, 12.7), (15.7, 16.6), (24.0, 24.9)):
        pane(o, "front", 0, a, b, 1.3, 3.0, panes=1)
    for t in (14.3, 18.9, 22.3):
        pane(o, "front", 0, t - 0.55, t + 0.55, 0.65, 3.0, "#4a4e52" if t > 20 else white, panes=1, transom=0.25)
    o.block(11.6, 25.4, -2.2, 0, -0.5, 0.6, "#9a8f88")
    for k in range(3):
        o.block(11.6, 25.4, -2.2 - 0.32 * (3 - k), -2.15, -0.5, 0.15 * (k + 1), "#9a8f88")
    for a, b in ((12.0, 16.8), (17.4, 24.8)):                                                # clear canopy on iron arms
        o.box("front", 0, a, b, 0, 1.2, 3.95, 4.0, "#c9d3d6")
        for t in (a + 0.3, b - 0.3):
            o.box("front", 0, t - 0.03, t + 0.03, 0, 1.2, 3.86, 3.94, steel)
    for t in (12.2, 21.2):
        o.rail("front", -2.1, t - 0.05, t + 0.9, 0.0, 0.6, "#2f3234", 1.0, 0.15)
    pane(o, "front", -0.5, 4.2, 6.9, 4.7, 6.2, panes=3)
    pane(o, "front", 0.4, 4.6, 7.0, 0.3, 2.8, "#8a8a52", panes=3, transom=0.3)
    many(o, "right", 26.2, [3.0, 7.0, 11.0], 1.2, [1.3, 4.9], 1.5)
    many(o, "right", 24.2, [20, 27, 34, 41, 48, 55], 1.8, [1.6], 1.4, panes=3)
    many(o, "left", 0.5, [20, 27, 34, 41, 48, 55], 1.8, [1.6], 1.4, panes=3)
    many(o, "left", 0, [11.4], 1.4, [1.3, 4.3], 1.4)
    many(o, "back", 59.2, [5, 12, 19], 1.8, [1.4], 1.6, panes=3)
    add(o, 250098896, "Biały pawilon z długą halą, ul. Kopernika 4", [22.9755100, 53.8447533], [[8.6, 26.2, 0, 14.9], [3.2, 8.7, 0.4, 14.9], [0, 3.3, 8.0, 14.9], [0.5, 24.2, 14.8, 59.2]],
        dict(wall=wall, roof="#7d7a76", plinth="#8a857c"), "a two-storey front 26 x 15 m, 7.6 m high, and a low hall 24 x 44 m behind it, 4.9 m high.",
        "a white two-storey building with a dark roof edge, seven narrow upper windows, a clear canopy over a raised terrace with steps and a grey part on the left whose upper floor stands forward. Seen: the front and the left corner; the rounded edge of the grey part is drawn square, the long hall is hidden and its windows are estimates. Signs are left out." + unseen,
        "1970s to 1990s by its forms, renovated later.", base=0.0)

    # --- 5
    o = _School(h)
    wall, band, tile = "#d2a27c", "#dcc9ae", "#8a4a38"
    shell(o, 0, 9.8, 0, 11.4, 8.3, 10.2, kind="hip", roof=tile, wall=wall, over=0.6, plinth=1.0)
    for a, b in ((2.5, 5.6), (5.8, 8.8)):
        o.block(a, b, -0.25, 0.05, 3.8, 6.7, wall)
        o.block(a, b, -0.25, 3.0, 6.7, 8.5, band)
        _crest(o, -0.25, 0.35, [(a + (b - a) * k / 10, 8.5 + 1.15 * (1 - (2 * k / 10 - 1) ** 2) ** 0.5) for k in range(11)], 8.45, band, top=tile)
        o.block(a + 0.5, b - 0.5, 0.3, 3.5, 8.4, 9.3, band, tile)
    o.field("front", 0, 2.5, 6.7, 8.1, band)
    o.field("front", 8.8, 9.8, 6.7, 8.1, band)
    pane(o, "front", -0.25, 3.1, 4.9, 7.2, 8.4, brown)
    leaf(o, "front", -0.25, 7.2, 1.5, 6.9, 8.6, "#4a555b", brown)
    balcony(o, "front", -0.25, 6.5, 7.9, 0.3, 6.85, "#3c3735", band, high=0.95, thick=0.08)
    for a in (2.9, 6.2):
        pane(o, "front", -0.25, a, a + 1.9, 4.5, 6.0, brown)
    lean(o, "front", 0, 2.0, 2.4, 10.2, 4.0, 3.3, tile, over=0.2)
    for t in (2.6, 5.4, 10.0):
        o.block(t - 0.1, t + 0.1, -1.9, -1.7, 0, 3.3, "#5a3a34")
    o.block(2.4, 10.1, -1.9, 0, -0.5, 1.0, "#6a3a34", "#8a7a6e")
    o.rail("front", -1.8, 2.6, 8.2, 0.0, 1.0, "#5a3a34", 0.95, 0.45)
    pane(o, "front", 0, 2.4, 4.4, 1.7, 3.1, brown)
    leaf(o, "front", 0, 6.4, 1.1, 1.0, 3.2, "#5a3a30", brown)
    pane(o, "front", 0, 7.4, 8.8, 1.7, 3.1, brown)
    rest(o, 0, 9.8, 0, 11.4, [1.7, 4.5], 0.9, frame=brown)
    many(o, "left", 0, [3.0], 1.2, [6.9], 1.1, brown)
    stack(o, 2.2, 5.2, 9.4, 11.0, (0.9, 0.6), red_brick)
    add(o, 250098891, "Dom z dwoma półokrągłymi szczytami, ul. Kopernika 5", [22.9753423, 53.8448236], [[0, 9.8, 0, 11.4]],
        dict(wall=wall, roof=tile, plinth="#6a3a34"), "9.8 x 11.4 m, eaves 8.3 m, top about 10.2 m, two round-headed bays to 9.6 m.",
        "a peach-coloured three-storey house: two bays with round tops side by side, a french balcony in the right one, a deep tiled porch roof on brown posts over a raised terrace. Seen: the whole front and the left side from afar. Signs are left out." + unseen, "1990s by its forms.")

    # --- 7
    o = _School(h)
    ochre, dark, rust, black = "#a5683c", "#6f4638", "#8a4a42", "#383433"
    o.body(0, 7.7, 0, 7.2, 3.8, plinth_m=0.3, pattern="timber")
    o.body(7.6, 13.0, 0, 7.2, 3.8, plinth_m=0.3, pattern="timber")
    o.body(7.8, 13.0, 7.1, 9.3, 2.9, plinth_m=0.3, pattern="timber")
    o.field("front", 7.7, 13.0, 0.3, 3.7, dark, pattern="timber")
    for a, b in ((0, 7.7), (7.7, 13.0)):
        o.field("front", a, b, 0.3, 1.1, "#6a3a30" if a < 1 else "#4f342c", pattern="timber_upright")
    o.roof("half_hip", "parallel", (0, 13.0, 0, 7.2), 3.9, 6.5, 0.35, color=rust, gable="#b5823c", hip_from=0.6, pattern="timber_upright")
    for k in range(13):                                                                      # burnt right half of the roof with holes
        a, b = 0.3 * k, 0.3 * (k + 1)
        y = 3.9 + 0.722 * (a + b) / 2 + 0.16
        for j in range(12):
            t = 7.0 + 0.24 * k * 0.6 + 0.5 * j
            if t + 0.5 < 13.1 - 0.15 * k and (k * 7 + j * 5) % 17 != 0:
                o.block(t, t + 0.5, a - 0.05, b, y - 0.06, y + 0.05 * ((k + j) % 2), black if (k * 3 + j) % 5 else "#4f4846")
    for a, b in ((1.7, 2.9), (4.0, 5.3), (9.3, 10.5), (11.7, 12.8)):
        pane(o, "front", 0, a, b, 1.35, 3.0, "#e6e0d2", casing="#d9d2c2", wide=0.1, transom=0.3)
    leaf(o, "front", 0, 7.15, 1.0, 0.4, 2.8, "#7a4a34", "#6a3a2c")
    o.box("front", 0, 6.6, 6.68, 0, 0.06, 0.4, 3.3, "#6a3a2c")
    o.box("front", 0, 7.65, 7.73, 0, 0.06, 0.4, 3.3, "#6a3a2c")
    many(o, "left", 0, [2.2, 5.2], 1.0, [1.35], 1.4, "#e6e0d2")
    many(o, "back", 7.2, [2.2, 5.4], 1.0, [1.35], 1.4, "#e6e0d2")
    many(o, "right", 13.0, [4.6], 0.8, [4.2], 0.9, brown)
    stack(o, 5.9, 3.6, 6.0, 7.2, (1.1, 0.7), "#5a4a44")
    add(o, 250098897, "Stary drewniany dom z nadpalonym dachem, ul. Kopernika 7", [22.9751062, 53.8449226], [[0, 7.7, 0, 7.2], [7.6, 13.0, 0, 7.2], [7.8, 13.0, 7.1, 9.3]],
        dict(wall=ochre, roof=rust, plinth="#4f3a32"), "13 x 7.2 m, eaves 3.9 m, ridge 6.5 m along the street, a rear strip 2.9 m high.",
        "a long old wooden house in two colours, ochre on the left and dark brown on the right, with tall white windows and a panelled door in the middle. In September 2024 the right half of the roof was burnt black with holes to the rafters, the left half was faded red sheet. Seen: the whole front and the right gable from afar." + unseen, log)

    # --- 8
    o = _School(h)
    wall, tile = "#edebe6", "#b5352f"
    shell(o, 0, 12.6, 2.2, 9.9, 4.0, 7.0, roof=tile, wall=wall)
    o.body(2.9, 6.8, 0.2, 2.3, 3.4, plinth_m=0.4)
    o.body(0, 3.9, 9.8, 18.9, 3.5, plinth_m=0.4)
    o.roof("hip", "perpendicular", (0, 3.9, 9.6, 18.9), 3.6, 4.4, 0.25, color=tile)
    _gablet(o, 2.9, 6.8, 1.2, 6.5, 3.4, 5.4, 7.0, "#7a4632", tile, 0.4)
    leaf(o, "front", 1.2, 5.6, 1.4, 3.7, 5.6, "#4a555b", brown)
    pane(o, "front", 1.2, 3.4, 4.5, 4.2, 5.4, brown)
    o.block(2.8, 6.9, 0.1, 1.3, 3.35, 3.6, "#8a5a42")
    balcony(o, "front", 1.2, 2.9, 6.8, 1.0, 3.6, brown, "#8a5a42", high=0.95)
    for a, b in ((3.3, 4.6), (5.0, 6.3)):
        pane(o, "front", 0.2, a, b, 1.0, 2.6)
    for a, b in ((7.4, 8.4), (10.0, 11.4)):
        pane(o, "front", 2.2, a, b, 1.0, 2.6)
    for t in (1.4, 8.2, 10.6):
        skylight(o, "front", 2.2, t, 1.6, 2.6, 4.0, 0.78)
    rest(o, 0, 12.6, 2.2, 9.9, [1.0], back=False)
    many(o, "back", 9.9, [6.0, 10.2], 1.4, [1.0], 1.4)
    stack(o, 11.0, 6.4, 6.6, 7.8, (0.8, 0.5), red_brick)
    add(o, 250098915, "Biały dom w ogrodzie, ul. Kopernika 8", [22.9749667, 53.8449811], [[0, 12.6, 2.2, 9.9], [2.9, 6.8, 0.2, 2.3], [0, 3.9, 9.8, 18.9]],
        dict(wall=wall, roof=tile, plinth="#a5a097"), "12.6 x 7.7 m with a porch 2 m forward and a low rear wing, eaves 4 m, ridge 7 m along the street.",
        "a white bungalow deep in its garden under a bright red tiled roof, a boarded gable with a balcony over the left part, three roof windows. Seen: the front above a tall fence." + unseen, "1980s to 2000s in its present form.")

    # --- 9
    o = _School(h)
    wall, band, dark = "#ded4c8", "#c2a590", "#4f4440"
    o.body(0, 7.7, 0, 9.6, 6.6, plinth_m=0.8)
    o.body(0, 7.7, 9.5, 12.6, 2.9, plinth_m=0.4)
    o.block(0, 7.7, 0, 5.5, 6.5, 8.1, wall)
    slope(o, -0.35, 8.05, -0.45, 3.0, 8.1, 9.7, wall, dark, floor=7.9)
    slope(o, -0.35, 8.05, 9.9, 3.0, 6.6, 9.7, wall, dark, floor=6.4)
    o.box("front", 0, 0, 7.7, 0, 0.03, 4.25, 4.55, band)
    for a, b in ((1.5, 2.7), (4.0, 5.8)):
        pane(o, "front", 0, a, b, 5.1, 6.4)
    pane(o, "front", 0, 4.0, 5.8, 2.1, 3.5)
    leaf(o, "front", 0, 2.4, 1.0, 0.8, 3.3, "#4a555b", white)
    o.block(0.6, 3.6, -1.6, 0, -0.5, 0.8, "#b5b0a8")
    o.rail("front", -1.5, 0.7, 3.5, 0.0, 0.8, "#a9adaf", 1.0, 0.6)
    o.block(-1.4, 3.9, -1.7, 0, 3.75, 3.9, dark)
    stairs(o, "front", -0.1, -0.6, 0.6, 1.4, 0.8, 4, "#b5b0a8")
    many(o, "left", 0, [3.0, 7.0], 1.1, [2.1], 1.4)
    many(o, "right", 7.7, [7.2], 1.1, [2.1], 1.4)
    many(o, "back", 9.6, [2.4, 5.4], 1.3, [4.2], 1.3)
    stack(o, 4.3, 3.2, 9.2, 10.4, (0.9, 0.5), red_brick)
    add(o, 250098912, "Jasny piętrowy dom, ul. Kopernika 9", [22.9749101, 53.8450049], [[0, 7.7, 0, 9.6], [0, 7.7, 9.5, 12.6]],
        dict(wall=wall, roof=dark, plinth="#6a5048"), "7.7 x 9.6 m, street eaves 8.1 m, ridge 9.7 m close to the street, the long rear slope ends at 6.6 m.",
        "a pale two-storey house with a pinkish band between the floors, a raised door with a steel rail under a flat canopy on the left. Seen: the front and the plain right side." + unseen, "1970s to 1980s by its shape, renovated later.")

    # --- 10
    o = _School(h)
    wood, sheet = "#7d3a2c", "#6a3034"
    shell(o, 0, 10.7, 2.2, 10.5, 3.5, 5.9, roof=sheet, wall=wood, skin="timber", over=0.5)
    o.body(2.9, 6.7, 0, 2.3, 2.7, plinth_m=0.4, pattern="timber")
    o.body(0, 6.8, 10.4, 12.5, 2.5, plinth_m=0.4, pattern="timber")
    slope(o, 2.6, 7.0, -0.4, 1.7, 2.8, 2.98, wood, sheet, floor=2.65)
    slope(o, -0.2, 7.0, 12.7, 10.3, 2.5, 3.5, wood, sheet, floor=2.4)
    skylight(o, "front", 2.2, 5.6, 1.0, 3.6, 3.5, 0.58, "#1e2733", half=4.1)
    pane(o, "front", 0, 4.4, 5.6, 1.0, 2.6, transom=0.3)
    leaf(o, "left", 2.9, 1.1, 0.95, 0.4, 2.5, "#8a5a3c", brown)
    for t in (1.4, 8.7):
        pane(o, "front", 2.2, t - 0.55, t + 0.55, 1.2, 2.6)
    rest(o, 0, 10.7, 2.2, 10.5, [1.2], 1.0, back=False)
    many(o, "back", 10.5, [8.6], 1.0, [1.2], 1.4)
    stack(o, 5.2, 6.5, 5.5, 6.8, (1.0, 0.6), "#8a8073")
    add(o, 250098914, "Czerwony drewniany dom za żywopłotem, ul. Kopernika 10", [22.9747810, 53.8450590], [[0, 10.7, 2.2, 10.5], [2.9, 6.7, 0, 2.3], [0, 6.8, 10.4, 12.5]],
        dict(wall=wood, roof=sheet, plinth="#6a5f58"), "10.7 x 8.3 m, eaves 3.5 m, ridge 5.9 m along the street, a porch 2.2 m forward and a rear lean-to.",
        "a red-brown log house under a burgundy sheet roof whose street slope is covered with solar panels, a porch in the middle. Seen: the roof and the porch above a tall hedge, the left gable; the windows of the front are estimates." + unseen, log)

    # --- 10B
    o = _School(h)
    wall, sheet = "#e9e6de", "#a5453a"
    shell(o, 0, 9.7, 2.2, 10.7, 4.9, 8.9, roof=sheet, wall=wall, plinth=1.0)
    pane(o, "front", 2.2, 1.7, 3.1, 2.3, 3.7, brown)
    pane(o, "front", 2.2, 5.3, 6.4, 2.3, 3.7, brown)
    leaf(o, "front", 2.2, 7.0, 0.95, 1.3, 3.7, "#5a4038", brown)
    o.block(5.1, 8.0, 1.1, 2.3, -0.5, 1.3, "#b5afa2")
    o.rail("front", 1.2, 5.2, 8.0, 0.0, 1.3, "#a5332c", 1.0, 0.2)
    stairs(o, "front", 2.2, 8.0, 9.4, 2.6, 1.25, 6, "#b5afa2")
    rest(o, 0, 9.7, 2.2, 10.7, [2.3], frame=brown)
    pane(o, "left", 0, 5.8, 7.1, 5.6, 6.9, brown)
    pane(o, "right", 9.7, 5.8, 7.1, 5.6, 6.9, brown)
    add(o, 250098910, "Biały dom z czerwonymi poręczami, ul. Kopernika 10B", [22.9745351, 53.8451621], [[0, 9.7, 2.2, 10.7]],
        dict(wall=wall, roof=sheet, plinth="#d9d4c8"), "9.7 x 8.5 m, eaves 4.9 m, ridge 8.9 m along the street, a raised ground floor.",
        "a small white house with a steep red roof, brown windows and a raised door with red rails on the right. Seen: the whole front. The survey puts the front wall 2 m behind the mapped line." + unseen, "1970s to 1990s by its shape.")

    # --- 11
    o = _School(h)
    wall, tile = "#e6e0cf", "#7d4034"
    shell(o, 0.6, 7.3, 0, 7.9, 3.9, 6.5, roof=tile, wall=wall)
    o.body(0.6, 7.3, 7.8, 11.1, 3.3, plinth_m=0.4)
    slope(o, 0.4, 7.5, 11.3, 7.6, 3.2, 4.0, wall, tile, floor=3.0)
    for t in (2.3, 5.5):
        pane(o, "front", 0, t - 0.6, t + 0.6, 1.4, 2.8)
    leaf(o, "left", 0.6, 3.0, 0.95, 0.5, 2.6, brown, steps=2)
    many(o, "left", 0.6, [6.2], 1.1, [1.4], 1.4)
    many(o, "right", 7.3, [2.6, 6.2], 1.1, [1.4], 1.4)
    many(o, "back", 11.1, [2.4, 5.4], 1.1, [1.2], 1.4)
    stack(o, 4.8, 4.2, 6.0, 7.3, (0.7, 0.5), red_brick)
    add(o, 250098901, "Mały dom w głębi ogrodu, ul. Kopernika 11", [22.9747523, 53.8450711], [[0.6, 7.3, 0, 7.9], [0.6, 7.3, 7.8, 11.1]],
        dict(wall=wall, roof=tile, plinth="#a5a097"), "6.7 x 11 m, eaves 3.9 m, ridge 6.5 m along the street, the house stands 19 m back.",
        "a small cream bungalow with a red-brown tiled roof. Seen: the roof and the top of the front windows above a fence, the left gable; the door is an estimate." + unseen, "1960s to 2000s, its surfaces are new.")

    # --- 12A and 12B
    o = _School(h)
    brick, sheet = "#a85a42", "#8f5a4c"
    shell(o, 0, 8.3, 0, 7.0, 4.4, 7.2, roof=sheet, wall=brick, skin="brick", over=0.5)
    o.body(0, 8.2, 6.9, 12.8, 5.6, plinth_m=0.5, pattern="brick")
    slope(o, -0.2, 8.4, 13.0, 6.5, 5.7, 6.9, brick, sheet, floor=5.5)
    for a, b, n in ((0.8, 3.3, 3), (4.2, 5.3, 2), (6.4, 7.6, 2)):
        pane(o, "front", 0, a, b, 1.2, 2.9, panes=n, transom=0.35)
    pane(o, "left", 0, 2.9, 4.1, 4.9, 6.2)
    many(o, "left", 0, [2.0, 5.0], 1.2, [1.2], 1.6)
    _gablet(o, 1.2, 4.4, 8.0, 11.0, 5.0, 7.0, 8.0, "#5a3a2c", sheet, 0.3, back=True)
    many(o, "left", 0, [8.6, 11.2], 1.1, [1.2], 1.4)
    many(o, "back", 12.8, [2.4, 5.8], 1.2, [1.2, 3.8], 1.3)
    stack(o, 6.4, 3.6, 6.8, 8.1, (0.8, 0.6), "#b5aea2")
    add(o, 250098893, "Ceglany dom narożny, ul. Kopernika 12A", [22.9740756, 53.8453548], [[0, 8.3, 0, 7.0], [0, 8.2, 6.9, 12.8]],
        dict(wall=brick, roof=sheet, plinth="#7d4a3c"), "8.3 x 7 m, eaves 4.4 m, ridge 7.2 m along the street, a rear part 6 m deep, 5.6 to 6.9 m high.",
        "a red brick house on the corner of ul. Kwaśna with a seamed pink-brown roof, tall white windows and a brown boarded dormer at the rear. Seen: the gable to ul. Kwaśna and the front in parts; a spruce and a hedge hide the rest, so the doors are left out." + unseen, "1920s to 1960s by its shape; no source.")

    o = _School(h)
    wall, red = "#e9e8e4", "#a5453a"
    o.body(0.2, 10.4, 2.1, 12.8, 7.6, plinth_m=0.6)
    o.roof("gable", "parallel", (0.2, 10.4, 2.1, 12.8), 7.7, 10.0, 0.3, color=red, gable=wall, verge_m=[0.0, 0.3])
    for t in (2.0, 6.2):
        o.box("front", 2.1, t - 0.6, t + 0.6, 0, 0.05, 6.8, 7.3, brown)
        o.box("front", 2.1, t - 0.5, t + 0.5, 0.04, 0.07, 6.88, 7.22, "#4a555b")
    for a, b in ((1.1, 3.2), (4.7, 7.2)):
        pane(o, "front", 2.1, a, b, 4.5, 5.95, "#a5683c", panes=3)
        pane(o, "front", 2.1, a, b, 1.6, 3.05, "#a5683c", panes=3)
    lean(o, "front", 2.1, 1.5, 4.4, 10.8, 3.95, 3.6, "#7d4034", over=0.1)
    for t in (8.4, 10.5):
        o.block(t - 0.06, t + 0.06, 0.75, 0.87, 0, 3.6, "#a5453a")
    leaf(o, "front", 2.1, 9.1, 1.0, 0.6, 2.7, "#8a5a3c", "#a5683c", steps=3)
    for k in range(40):
        t, y = 6.8 + (k * 0.618 % 1) * 1.6, 0.4 + (k * 0.7549 % 1) * 3.0
        o.box("front", 2.1, t - 0.25, t + 0.25, 0, 0.14 + 0.05 * (k % 4), y, y + 0.4, ("#4c6737", "#5f7d45", "#587640")[k % 3])
    many(o, "right", 10.4, [4.6, 9.4], 1.2, [1.6, 4.5], 1.4, "#a5683c")
    many(o, "back", 12.8, [2.4, 5.4, 8.4], 1.4, [1.6, 4.5], 1.4, "#a5683c")
    stack(o, 5.0, 7.0, 9.4, 10.9, (1.0, 0.5), "#d9d5cc")
    add(o, 250098907, "Biały piętrowy dom, ul. Kopernika 12B", [22.9741915, 53.8453062], [[0.2, 10.4, 2.1, 12.8]],
        dict(wall=wall, roof=red, plinth="#a59f95"), "10.2 x 10.7 m, eaves 7.7 m, ridge 10 m along the street.",
        "a white two-storey house with warm brown window frames, small attic slots, a red roof edge and a red-brown porch roof on posts at the right with a climber. Seen: the right two thirds of the front; a spruce hides the left end. The survey puts the front wall 2 m behind the mapped line." + unseen, cube)

    # --- 13
    o = _School(h)
    wall, sheet = "#8d8a88", "#7a3f42"
    shell(o, 0.8, 9.1, 0, 8.2, 3.7, 6.5, roof=sheet, wall=wall, gable="#4f443c", over=0.4, pattern="timber_upright")
    for a, b in ((2.5, 3.9), (6.6, 8.0)):
        pane(o, "front", 0, a, b, 1.3, 2.8, "#e6e0d2", casing="#d9d2c2", wide=0.1)
    many(o, "left", 0.8, [2.6, 5.8], 1.1, [1.3], 1.4)
    leaf(o, "right", 9.1, 4.0, 0.95, 0.5, 2.6, brown, steps=2)
    many(o, "back", 8.2, [2.8, 6.8], 1.1, [1.3], 1.4)
    stack(o, 4.6, 4.2, 6.0, 7.0, (0.9, 0.6), "#8a7a52")
    add(o, 250098917, "Szary parterowy dom, ul. Kopernika 13", [22.9745950, 53.8451370], [[0.8, 9.1, 0, 8.2]],
        dict(wall=wall, roof=sheet, plinth="#75716c"), "8.3 x 8.2 m, eaves 3.7 m, ridge 6.5 m along the street.",
        "a low house in grey plaster with a dark red sheet roof, dark boarded gables and cream windows. Seen: the left half of the front between thujas and the left gable; the right window and the door are estimates." + unseen,
        "pre-1940 possible by its size and boarded gables, the plaster is later.")

    # --- 14
    o = _School(h)
    wood, sheet = "#b5703c", "#6a3f36"
    shell(o, 0, 10.0, 0, 7.1, 3.7, 6.4, roof=sheet, wall=wood, skin="timber", over=0.45, verge_m=0.35)
    o.body(1.8, 10.0, 7.0, 11.2, 5.2, plinth_m=0.5, pattern="timber")
    o.body(4.9, 10.0, 11.1, 13.7, 5.2, plinth_m=0.5, pattern="timber")
    o.roof("gable", "perpendicular", (1.6, 10.2, 3.4, 13.7), 5.3, 6.5, 0.3, color=sheet, gable=wood, verge_m=[0.0, 0.3], pattern="timber")
    o.field("front", 0, 10.0, 0.5, 0.75, "#8a5a38")
    for a, b in ((1.1, 2.0), (2.75, 3.65)):
        pane(o, "front", 0, a, b, 1.2, 2.9, casing="#7a4a34", wide=0.16, transom=0.3)
    pane(o, "front", 0, 6.4, 7.8, 1.2, 2.9, casing="#7a4a34", wide=0.1, transom=0.3)
    many(o, "left", 0, [2.2, 5.0], 1.0, [1.2], 1.6, casing="#7a4a34", wide=0.12)
    many(o, "right", 10.0, [3.0, 6.6, 10.4], 1.1, [1.2], 1.6, casing="#7a4a34", wide=0.12)
    leaf(o, "back", 13.7, 7.4, 1.0, 0.5, 2.6, brown, steps=2)
    stack(o, 4.6, 3.8, 6.0, 7.3, (0.6, 0.5), red_brick)
    add(o, 250098894, "Pomarańczowy drewniany dom narożny, ul. Kopernika 14", [22.9738142, 53.8454656], [[0, 10.0, 0, 7.1], [1.8, 10.0, 7.0, 11.2], [4.9, 10.0, 11.1, 13.7]],
        dict(wall=wood, roof=sheet, plinth="#d5d0c6"), "10 x 7.1 m, eaves 3.7 m, ridge 6.4 m along the street, a taller rear wing with eaves at 5.3 m.",
        "a boarded house in warm orange-brown right on the corner of ul. Kwaśna, a brown sheet roof, white windows in dark casings, a white plinth. Seen: the whole front." + unseen, log + " The boards are new.")

    # --- 15
    o = _School(h)
    wall, sheet = "#eadba5", "#77806f"
    shell(o, 0, 13.3, 0, 10.8, 4.8, 8.0, roof=sheet, wall=wall, over=0.45, plinth=0.5)
    _gablet(o, 4.2, 9.2, -0.1, 5.4, 4.5, 6.6, 8.0, wall, "#5f6a5c", 0.45)
    o.box("front", 0, 0, 13.3, 0, 0.08, 3.65, 3.85, white)
    for a, b in ((1.6, 2.7), (4.0, 5.0), (10.9, 11.9)):
        pane(o, "front", 0, a, b, 1.3, 3.1, brown, casing=white, wide=0.18)
    pane(o, "front", 0, 8.9, 9.7, 1.3, 3.1, casing=white, wide=0.12)
    for a, b, low, high in ((6.2, 7.4, 0.5, 3.1), (6.2, 7.4, 4.05, 6.3)):                      # doors behind white roller shutters
        o.box("front", 0 if low < 1 else -0.1, a - 0.15, b + 0.15, 0, 0.06, low, high + 0.12, white)
        o.box("front", 0 if low < 1 else -0.1, a, b, 0.05, 0.08, low, high, "#d9d4bd")
    for a, b in ((4.8, 5.7), (7.9, 8.8)):
        pane(o, "front", -0.1, a, b, 4.8, 6.3, brown, casing=white, wide=0.14)
    o.shape("front", -0.1, [(6.8 + 0.42 * cos(pi * k / 8), 7.05 + 0.42 * sin(pi * k / 8)) for k in range(16)], white, out=0.06)
    o.shape("front", -0.1, [(6.8 + 0.32 * cos(pi * k / 8), 7.05 + 0.32 * sin(pi * k / 8)) for k in range(16)], "#4a555b", out=0.09)
    balcony(o, "front", -0.1, 5.3, 8.9, 1.4, 4.0, "#2f3234", white, step=0.12, thick=0.25)
    for t in (5.7, 8.5):
        _pillar(o, t, -1.2, 0.17, 0.0, 3.75, white)
    o.block(5.3, 8.9, -1.5, 0, -0.5, 0.45, "#b5b0a4")
    skylight(o, "front", 0, 3.0, 1.0, 1.9, 4.8, 0.59)
    skylight(o, "front", 0, 10.6, 1.0, 1.9, 4.8, 0.59)
    rest(o, 0, 13.3, 0, 10.8, [1.3], frame=brown, casing=white, wide=0.14)
    for side, line in (("left", 0), ("right", 13.3)):
        pane(o, side, line, 4.7, 6.1, 5.0, 6.4, brown, casing=white, wide=0.14)
    stack(o, 3.0, 4.6, 7.2, 8.9, (0.9, 0.6), "#c9a55a")
    add(o, 250098919, "Kremowa willa z kolumnami, ul. Kopernika 15", [22.9743668, 53.8452327], [[0, 13.3, 0, 10.8]],
        dict(wall=wall, roof=sheet, plinth="#b5ad98"), "13.3 x 10.8 m, eaves 4.8 m, ridge 8 m along the street, a middle gable 5 m wide of the same height.",
        "a cream-yellow villa with white window frames under a grey-green seamed roof: a middle gable with a round window and a balcony on two columns, a yellow brick chimney. Seen: the whole front." + unseen, "1920s to 1930s forms are possible, but roof, windows and plaster are new; may also be of the 1990s.")

    # --- 16, 18A, 18B, a short terrace
    o = _School(h)
    wall, edge = "#d9cdb8", "#7a4636"
    shell(o, 0, 7.0, 0, 11.1, 6.7, 8.2, roof=edge, wall=wall, over=0.25, plinth=0.7, verge_m=[0.0, 0.2])
    o.body(3.7, 5.9, 11.0, 12.8, 2.7, plinth_m=0.4)
    for t in (1.9, 5.1):
        for low in (1.6, 4.5):
            o.field("front", t - 0.95, t + 0.95, low - 0.25, low + 1.65, "#b0664a", start=low - 0.25, pattern="brick")
            pane(o, "front", 0.0, t - 0.65, t + 0.65, low, low + 1.4, out=0.1)
    many(o, "left", 0, [3.4, 7.8], 1.1, [1.6, 4.5], 1.4)
    many(o, "back", 11.1, [1.9], 1.4, [1.6, 4.5], 1.4)
    leaf(o, "back", 12.8, 4.8, 0.95, 0.4, 2.4, brown)
    stack(o, 3.4, 5.6, 7.8, 9.2, (0.9, 0.5), red_brick)
    add(o, 250100788, "Dom w szeregu z ceglanymi obramieniami, ul. Kopernika 16", [22.9734352, 53.8456281], [[0, 7.0, 0, 11.1], [3.7, 5.9, 11.0, 12.8]],
        dict(wall=wall, roof=edge, plinth="#8a7a6a"), "7 x 11.1 m, eaves 6.7 m, ridge 8.2 m along the street, a small rear porch.",
        "the first of three joined two-storey houses, its windows framed in brick pattern under a brown roof edge. Seen: the upper floor; a hedge hides the ground floor, whose windows repeat the upper ones." + unseen, cube)

    for way, number, t1, anchor, wall, name, end in (
            (250100789, "18B", 5.4, [22.9733450, 53.8456668], "#ebe9e3", "Biały dom w szeregu", False),
            (250100787, "18A", 4.6, [22.9732841, 53.8456929], "#d6c6a8", "Beżowy dom na końcu szeregu", True)):
        o = _School(h)
        shell(o, 0, t1, 2.4, 12.6, 6.9, 8.1, roof="#6a5a50", wall=wall, over=0.25, plinth=0.7, verge_m=[0.2, 0.0] if end else 0.0)
        for t in (t1 * 0.27, t1 * 0.73):
            many(o, "front", 2.4, [t], 1.25, [1.6, 4.5], 1.4)
            many(o, "back", 12.6, [t], 1.25, [1.6, 4.5], 1.4)
        if end:
            many(o, "left", 0, [5.4, 9.6], 0.9, [4.6], 1.2)
            leaf(o, "left", 0, 7.4, 0.95, 0.6, 2.7, brown, steps=3)
        stack(o, t1 / 2, 8.2, 7.8, 9.1, (0.8, 0.5), red_brick)
        add(o, way, f"{name}, ul. Kopernika {number}", anchor, [[0, t1, 2.4, 12.6]],
            dict(wall=wall, roof="#6a5a50", plinth="#8a857c"), f"{t1} x 10.2 m, eaves 6.9 m, ridge 8.1 m along the street, the front wall 2.4 m behind the mapped line.",
            "one of three joined two-storey houses, smooth plaster, two windows on each floor. Seen: the front; doors are estimates." + unseen, cube)

    # --- 17
    o = _School(h)
    wall, dark = "#d4c3a4", "#5a4a42"
    shell(o, 0, 9.0, 1.3, 9.4, 7.6, 9.5, roof=dark, wall=wall, over=0.35, plinth=0.8)
    o.body(4.8, 9.0, 0, 1.4, 3.9, plinth_m=0.8)
    o.body(2.4, 5.6, 9.3, 11.0, 4.2, plinth_m=0.6)
    for t in (2.4, 6.9):
        pane(o, "front", 1.3, t - 0.8, t + 0.8, 4.9, 6.3)
    pane(o, "front", 1.3, 1.6, 3.2, 1.9, 3.3)
    leaf(o, "front", 1.3, 5.2, 0.8, 4.0, 6.3, "#dfe3e4", white)
    o.rail("front", 0.05, 4.9, 8.9, 0.0, 3.9, "#2f3234", 1.0, 0.14)
    o.rail("right", 8.95, 0.1, 1.3, 0.0, 3.9, "#2f3234", 1.0, 0.14)
    for k in range(6):
        o.box("front", 0, 5.0 + 0.65 * k, 5.5 + 0.65 * k, 0.02, 0.22, 4.55, 4.75, "#8a5a3c", "#b5485a" if k % 2 else "#4c6737")
    leaf(o, "front", 0, 5.9, 1.0, 0.8, 2.9, "#6a4634", white, steps=4)
    pane(o, "front", 0, 7.0, 8.4, 1.6, 2.9)
    rest(o, 0, 9.0, 1.3, 9.4, [1.9, 4.9], back=False)
    many(o, "back", 9.4, [1.3, 7.4], 1.2, [1.9, 4.9], 1.4)
    stack(o, 3.2, 5.0, 9.1, 10.3, (0.9, 0.5), red_brick)
    add(o, 250101898, "Dom z balkonem nad wejściem, ul. Kopernika 17", [22.9737238, 53.8455044], [[0, 9.0, 1.3, 9.4], [4.8, 9.0, 0, 1.4], [2.4, 5.6, 9.3, 11.0]],
        dict(wall=wall, roof=dark, plinth="#8a7a68"), "9 x 8.1 m, eaves 7.6 m, ridge 9.5 m along the street, an entrance block 1.3 m forward with a terrace at 3.9 m.",
        "a beige two-storey house with a balcony of black iron and flower boxes over the entrance on the right. Seen: the front." + unseen, cube)

    # --- 18
    o = _School(h)
    wall, tile = "#e9e7e2", "#7d4a38"
    shell(o, 0, 8.1, 0, 6.5, 3.3, 5.9, roof=tile, wall=wall, over=0.4, skin="timber")
    o.body(5.1, 8.1, 6.4, 8.4, 2.6, plinth_m=0.4, pattern="timber")
    slope(o, 4.9, 8.3, 8.6, 6.3, 2.6, 3.5, wall, tile, floor=2.4)
    for t in (1.4, 4.0, 6.6):
        pane(o, "front", 0, t - 0.55, t + 0.55, 1.1, 2.5, casing="#5a4038", wide=0.14)
    many(o, "left", 0, [3.2], 1.1, [1.1], 1.4, casing="#5a4038")
    many(o, "right", 8.1, [2.0], 1.1, [1.1], 1.4, casing="#5a4038")
    leaf(o, "back", 6.5, 3.4, 0.95, 0.4, 2.5, brown, steps=2)
    stack(o, 5.4, 3.6, 5.4, 6.9, (0.9, 0.6), red_brick)
    add(o, 250100790, "Niski biały dom, ul. Kopernika 18", [22.9731749, 53.8457397], [[0, 8.1, 0, 6.5], [5.1, 8.1, 6.4, 8.4]],
        dict(wall=wall, roof=tile, plinth="#8a857c"), "8.1 x 6.5 m, eaves 3.3 m, ridge 5.9 m along the street, a rear porch.",
        "a low house in white siding with a brown tiled roof, three windows in dark casings and a brick chimney. Seen: the front; the door is on the yard side as an estimate." + unseen, "pre-1940 possible by its size and the place on the street line, all surfaces are new.")

    # --- 19
    o = _School(h)
    wall, roof = "#a9a49c", "#5a524e"
    shell(o, 0, 9.1, 3.1, 11.1, 7.5, 9.6, kind="hip", roof=roof, wall=wall, over=0.4, plinth=0.7)
    for k in range(8):                                                                       # the bowed bay in steps
        a, b = 0.55 * k, 0.55 * (k + 1)
        lead = 2.6 * (1 - ((a + b) / 4.4 - 1) ** 2) ** 0.5
        o.block(a, b, 3.1 - lead, 3.2, 0, 3.7, wall, "#8a857c")
        o.block(a, b, 3.1 - lead - 0.03, 3.1 - lead + 0.25, 3.7, 4.6, ("#4c6737", "#5f7d45")[k % 2])
        if 0 < k < 7:
            o.block(a + 0.05, b - 0.05, 3.1 - lead - 0.05, 3.1 - lead + 0.02, 1.5, 3.0, "#4a555b")
    o.body(3.7, 6.3, 11.0, 12.5, 3.0, plinth_m=0.5)
    pane(o, "front", 3.1, 5.8, 7.6, 1.7, 3.1)
    for a, b in ((1.4, 2.8), (6.0, 7.4)):
        pane(o, "front", 3.1, a, b, 4.8, 6.2)
    for k in range(60):
        t, y = 4.3 + (k * 0.618 % 1) * 4.6, 3.3 + (k * 0.7549 % 1) * 1.1
        o.box("front", 3.1, t - 0.25, t + 0.25, 0, 0.2 + 0.06 * (k % 4), y, y + 0.35, ("#4c6737", "#5f7d45", "#3f5a30")[k % 3])
    many(o, "left", 0, [5.0, 9.0], 1.2, [1.7, 4.8], 1.4)
    many(o, "right", 9.1, [5.0, 9.0], 1.2, [1.7, 4.8], 1.4)
    many(o, "back", 11.1, [1.8, 7.8], 1.3, [1.7, 4.8], 1.4)
    for t in (3.0, 6.2):
        stack(o, t, 7.0, 8.8, 10.5, (0.8, 0.6), "#8a5a4a")
    add(o, 250101910, "Dom z zaokrąglonym wykuszem, ul. Kopernika 19", [22.9735371, 53.8455844], [[0, 9.1, 3.1, 11.1], [3.7, 6.3, 11.0, 12.5]],
        dict(wall=wall, roof=roof, plinth="#75716c"), "9.1 x 8 m, eaves 7.5 m, low hipped roof to 9.6 m, a bowed bay 4.4 m wide and 2.6 m deep in front on the left.",
        "a grey two-storey house whose rounded ground floor bay carries a terrace, with greenery along the whole first floor and two chimneys. Seen: the front." + unseen,
        "1930s or 1950s to 1960s: the bowed bay would suit both; no source.")

    # --- 19A
    o = _School(h)
    wall, tile = "#e3c678", "#6f3630"
    shell(o, 0, 9.7, 2.6, 10.4, 4.1, 7.1, roof=tile, wall=wall, verge_m=[0.3, 0.0])
    o.body(3.1, 6.7, 0, 2.7, 2.9, plinth_m=0.3)
    o.roof("gable", "perpendicular", (3.1, 6.7, 0, 3.2), 3.0, 4.6, 0.25, color="#8a8a88", gable=wall, verge_m=[0.25, 0.0])
    o.body(5.8, 9.7, 10.3, 17.7, 6.0, plinth_m=0.4)
    o.roof("gable", "perpendicular", (5.8, 9.7, 8.0, 17.7), 6.1, 6.9, 0.2, color=tile, gable=wall, verge_m=[0.0, 0.2])
    pane(o, "front", 0, 4.4, 5.5, 1.3, 2.5)
    leaf(o, "left", 3.1, 1.4, 0.95, 0.3, 2.4, brown, white)
    for t in (1.6, 8.2):
        pane(o, "front", 2.6, t - 0.7, t + 0.7, 1.3, 2.8)
    for t in (2.4, 7.6):
        skylight(o, "front", 2.6, t, 1.2, 2.2, 4.1, 0.77)
    many(o, "left", 0, [4.6, 8.4], 1.1, [1.3], 1.4)
    many(o, "left", 0, [6.5], 1.1, [4.6], 1.2)
    many(o, "back", 10.4, [1.6, 4.0], 1.1, [1.3], 1.4)
    many(o, "left", 5.8, [13.6, 16.0], 1.1, [1.3, 4.2], 1.3)
    many(o, "back", 17.7, [7.7], 1.3, [1.3, 4.2], 1.3)
    add(o, 250101919, "Żółty dom z gankiem, ul. Kopernika 19A", [22.9733435, 53.8456674], [[0, 9.7, 2.6, 10.4], [3.1, 6.7, 0, 2.7], [5.8, 9.7, 10.3, 17.7]],
        dict(wall=wall, roof=tile, plinth="#9a8a68"), "9.7 x 7.8 m, eaves 4.1 m, ridge 7.1 m along the street, a gabled porch 2.6 m forward, a taller rear wing to 6.9 m.",
        "a yellow low house joined to number 21, a dark red tiled roof with roof windows and a closed gabled porch in the middle. Seen: the front." + unseen, "its present form is of the 1990s to 2010s; an older core is possible.")

    # --- 20
    o = _School(h)
    wall, pale, tile = "#d0925c", "#e6cfa5", "#7a4a3a"
    shell(o, 0, 10.6, 3.0, 12.9, 8.4, 12.0, roof=tile, wall=wall, over=0.5, plinth=0.6)
    for a, b in ((0.7, 3.9), (6.7, 9.9)):
        o.body(a, b, 2.2, 3.1, 8.3, plinth_m=0.6)
        _gablet(o, a, b, 2.2, 8.0, 8.2, 9.2, 11.0, wall, tile, 0.4)
        o.field("front", a + 0.3, b - 0.3, 1.2, 8.0, pale)
        mid = (a + b) / 2
        for low in (1.5, 4.4, 7.2):
            o.box("front", 2.2, mid - 0.75, mid + 0.75, 0, 0.06, low, low + 1.5, white)
            o.box("front", 2.2, mid - 0.68, mid + 0.68, 0.05, 0.09, low + 0.07, low + 1.43, "#7a5440")
    o.body(4.2, 6.4, 1.4, 3.1, 2.8, plinth_m=0.4)
    o.roof("gable", "perpendicular", (4.2, 6.4, 1.4, 3.2), 2.9, 4.0, 0.3, color=tile, gable=white, verge_m=[0.3, 0.0], pattern="timber_upright")
    leaf(o, "front", 1.4, 5.3, 1.1, 0.4, 2.6, "#6a4634", white, steps=2)
    pane(o, "front", 3.0, 4.6, 6.0, 4.6, 6.0)
    rest(o, 0, 10.6, 3.0, 12.9, [1.5, 4.4])
    many(o, "left", 0, [8.0], 1.2, [8.0], 1.3)
    many(o, "right", 10.6, [8.0], 1.2, [8.0], 1.3)
    stack(o, 5.3, 8.4, 11.4, 12.9, (1.0, 0.5), red_brick)
    add(o, 250100785, "Pomarańczowy dom z dwoma szczytami, ul. Kopernika 20", [22.9729381, 53.8458412], [[0, 10.6, 3.0, 12.9], [0.7, 3.9, 2.2, 3.1], [6.7, 9.9, 2.2, 3.1], [4.2, 6.4, 1.4, 3.1]],
        dict(wall=wall, roof=tile, plinth="#9a6a48"), "10.6 x 9.9 m, eaves 8.4 m, ridge 12 m along the street, two gabled bays to 11 m; the front stands 2.2 m behind the mapped line.",
        "a tall three-storey house in orange and cream with two gabled bays, brown roller shutters and a small gabled porch between them. Seen: the whole front." + unseen, "1990s to 2000s by its forms.")

    # --- 21
    o = _School(h)
    brick, tile = "#a5553e", "#74433a"
    shell(o, 0, 10.1, 0, 8.0, 3.9, 7.1, roof=tile, wall=brick, skin="brick", over=0.3)
    o.body(0, 2.7, 7.9, 11.6, 6.0, plinth_m=0.4, pattern="brick")
    o.block(0, 2.7, 4.0, 11.6, 5.9, 7.1, brick, tile)
    for a, b in ((1.5, 2.8), (7.2, 8.5)):
        _arched(o, "front", 0, a, b, 1.1, 2.8, brown, rise=0.35)
    leaf(o, "front", 0, 5.0, 1.1, 0.5, 2.8, "#7a4a2c", brown)
    for k in range(3):
        o.block(4.1 - 0.25 * k, 5.9 + 0.25 * k, -0.6 - 0.3 * k, 0, -0.5, 0.48 - 0.16 * k, "#a59c8f")
    many(o, "right", 10.1, [2.4, 5.6], 1.0, [1.1], 1.5, brown)
    many(o, "right", 10.1, [4.0], 1.1, [4.5], 1.2, brown)
    many(o, "back", 8.0, [4.6, 7.8], 1.1, [1.1], 1.5, brown)
    many(o, "back", 11.6, [1.3], 1.1, [1.1, 4.2], 1.4, brown)
    for t in (3.4, 7.4):
        stack(o, t, 4.4, 6.6, 8.1, (0.9, 0.6), brick)
    add(o, 250101916, "Dom z czerwonej cegły, ul. Kopernika 21", [22.9732353, 53.8457138], [[0, 10.1, 0, 8.0], [0, 2.7, 7.9, 11.6]],
        dict(wall=brick, roof=tile, plinth="#7a4034"), "10.1 x 8 m, eaves 3.9 m, ridge 7.1 m along the street, a rear wing 7.1 m high.",
        "a low house of bare red brick with round-headed brown windows, a wooden door on rounded steps in the middle and two chimneys. Seen: the front and the right gable." + unseen, "pre-1940 looks plausible: bare brick, segment-headed openings, on the old line.")

    # --- 21A
    o = _School(h)
    wall, sheet, stone, wood = "#e0d8ca", "#75787a", "#5f5852", "#7a5038"
    o.body(0, 3.8, 1.3, 10.1, 7.4, plinth_m=0.6)
    o.body(3.7, 8.1, 0, 10.1, 8.3, plinth_m=0.6)
    tilt(o, -0.4, 2.2, 0.9, 10.3, 7.2, 11.7, wall, sheet, 7.2)
    tilt(o, 2.2, 3.8, 0.9, 10.3, 11.7, 10.2, wall, sheet, 7.2, n=8)
    o.roof("gable", "parallel", (3.7, 8.1, 0, 10.1), 8.4, 11.0, 0.3, color=sheet, gable=wall, verge_m=[0.0, 0.3])
    o.field("front", 3.8, 8.1, 0.0, 2.9, stone)
    for low in (3.6, 6.4):
        balcony(o, "front", 1.3, 0.2, 3.7, 1.2, low, wood, "#b5ada0", solid=wood, high=0.95)
        pane(o, "front", 1.3, 1.1, 2.9, low + 0.1, low + 2.2, brown, panes=2)
    for low in (1.2, 4.2, 6.6):
        pane(o, "front", 0, 5.0, 6.8, low, low + 1.35, brown)
    pane(o, "front", 1.3, 1.0, 2.8, 1.0, 2.5, brown)
    stairs(o, "left", 0, 2.0, 3.6, 2.4, 1.6, 7, "#a59f95")
    leaf(o, "left", 0, 2.8, 1.0, 1.6, 3.7, "#6a4634", brown)
    many(o, "left", 0, [6.6], 1.1, [2.0, 4.6], 1.3, brown)
    many(o, "right", 8.1, [3.0, 7.0], 1.1, [1.6, 4.4], 1.3, brown)
    many(o, "back", 10.1, [2.0, 6.0], 1.3, [1.6, 4.4], 1.3, brown)
    add(o, 250101915, "Dom z ostrym szczytem, ul. Kopernika 21A", [22.9730073, 53.8458116], [[0, 3.8, 1.3, 10.1], [3.7, 8.1, 0, 10.1]],
        dict(wall=wall, roof=sheet, plinth=stone), "8.1 x 10.1 m, the left half under a steep one-sided peak to 11.7 m, the right half with eaves at 8.4 m and ridge at 11 m.",
        "a narrow three-storey house: a sharp lopsided gable with two boarded balconies on the left, a plain three-window column on a dark stone base on the right, an outside stair on the left. Seen: the front." + unseen, "1980s to 1990s by its forms.")

    # --- 21B
    o = _School(h)
    wood, tile = "#4f352a", "#39453d"
    shell(o, 0, 7.7, 0, 9.3, 3.4, 8.4, roof=tile, wall=wood, skin="timber", over=0.4)
    o.body(0.8, 7.7, 9.2, 11.5, 3.0, plinth_m=0.4, pattern="timber")
    slope(o, 0.6, 7.9, 11.7, 9.0, 2.9, 3.6, wood, tile, floor=2.8)
    _gablet(o, 2.9, 4.9, 6.0, 11.4, 2.9, 7.0, 7.9, wood, tile, 0.2, back=True, pattern="timber")
    o.block(1.9, 5.9, 1.2, 4.8, 4.4, 6.5, wood)
    slope(o, 1.6, 6.2, 0.8, 4.6, 6.4, 7.9, wood, tile, floor=6.3)
    for t in (2.9, 4.9):
        pane(o, "front", 1.2, t - 0.65, t + 0.65, 4.95, 6.1, brown)
    o.roof("gable", "perpendicular", (2.7, 5.1, -1.6, 0.4), 2.8, 3.9, 0.25, color=tile, gable=wood, verge_m=[0.25, 0.0])
    for t in (2.85, 4.95):
        o.block(t - 0.07, t + 0.07, -1.5, -1.36, 0, 2.85, brown)
    leaf(o, "front", 0, 3.9, 1.0, 0.4, 2.5, "#6a4634", brown, steps=2)
    for t in (1.3, 6.4):
        pane(o, "front", 0, t - 0.6, t + 0.6, 1.1, 2.6, brown)
    rest(o, 0, 7.7, 0, 9.3, [1.1], frame=brown, back=False)
    many(o, "left", 0, [4.6], 1.2, [4.4], 1.3, brown)
    many(o, "right", 7.7, [4.6], 1.2, [4.4], 1.3, brown)
    many(o, "back", 11.5, [2.4, 6.0], 1.2, [1.0], 1.4, brown)
    stack(o, 5.9, 5.4, 7.6, 9.2, (0.7, 0.6), red_brick)
    add(o, 250101904, "Ciemny drewniany dom wśród świerków, ul. Kopernika 21B", [22.9727889, 53.8459052], [[0, 7.7, 0, 9.3], [0.8, 7.7, 9.2, 11.5]],
        dict(wall=wood, roof=tile, plinth="#5f5852"), "7.7 x 9.3 m, eaves 3.4 m, ridge 8.4 m along the street, a wide shed dormer, a rear strip.",
        "a dark brown boarded house with a steep dark green tiled roof, a wide dormer with two windows and a gabled porch on posts. Seen: the front between spruces." + unseen, "1990s to 2010s by its forms.")

    # --- 22, kindergarten
    o = _School(h)
    wall, sheet, red, yellow, blue = "#efede6", "#80858a", "#c23a34", "#e6b93c", "#3a6aa5"
    shell(o, 8.5, 23.2, 1.6, 13.6, 6.1, 9.7, roof=sheet, wall=wall, over=0.4, plinth=0.6, verge_m=[0.3, 0.3])
    o.body(16.8, 19.0, 13.5, 15.4, 3.4, plinth_m=0.3)
    o.body(0, 8.6, 7.4, 24.5, 4.5, plinth_m=0.2)
    o.body(0, 14.6, 24.4, 39.8, 10.8, plinth_m=0.4)
    o.body(1.8, 13.4, 39.7, 46.4, 8.6, plinth_m=0.4)
    o.block(-0.1, 8.5, 7.3, 24.4, 4.5, 4.65, "#8a8f93")
    _gablet(o, 12.2, 20.6, 1.5, 8.0, 5.9, 6.9, 9.7, wall, sheet, 0.35)
    o.roof("gable", "parallel", (0, 14.6, 24.4, 32.4), 10.9, 12.5, 0.4, color=sheet, gable=wall, verge_m=0.3)
    o.roof("gable", "parallel", (0, 14.6, 32.0, 39.8), 10.9, 13.4, 0.4, color=sheet, gable=wall, verge_m=0.3)
    o.roof("gable", "parallel", (1.8, 13.4, 39.6, 46.4), 8.7, 10.8, 0.3, color=sheet, gable=wall, verge_m=0.3)
    for t, tint in ((10.2, blue), (13.2, blue), (16.4, red), (19.4, blue), (21.9, red)):
        pane(o, "front", 1.6, t - 0.7, t + 0.7, 1.3, 2.9, tint)
    for t, tint in ((10.2, red), (13.6, yellow), (19.2, blue), (21.9, yellow)):
        pane(o, "front", 1.6, t - 0.7, t + 0.7, 4.2, 5.6, tint)
    leaf(o, "front", 1.6, 16.4, 1.1, 3.8, 5.8, "#dfe3e4", yellow)
    balcony(o, "front", 1.6, 15.6, 17.2, 0.5, 3.75, yellow, yellow, step=0.16)
    pane(o, "front", 1.5, 15.8, 17.0, 7.3, 8.5, red)
    for t, tint in ((11.7, yellow), (14.8, red), (18.0, blue), (20.7, yellow)):              # painted figures of children, simplified
        o.shape("front", 1.6, [(t + 0.17 * cos(pi * k / 6), 2.35 + 0.17 * sin(pi * k / 6)) for k in range(12)], tint, out=0.05)
        o.shape("front", 1.6, [(t - 0.12, 2.15), (t + 0.12, 2.15), (t + 0.3, 1.3), (t - 0.3, 1.3)], tint, out=0.05)
    o.field("front", 0.2, 8.4, 0.2, 4.2, "#c2763c", start=0.4, pattern="timber_upright")
    for a, b in ((2.2, 2.5), (5.7, 6.0)):
        o.box("front", 7.4, a, b, 0, 0.9, 0, 3.3, "#7a2a2c")
    o.box("front", 7.4, 2.2, 6.0, 0, 0.9, 3.0, 3.35, "#7a2a2c")
    leaf(o, "front", 7.4, 4.1, 1.7, 0.2, 2.6, yellow, white)
    many(o, "front", 7.4, [1.1, 7.2], 1.2, [1.2], 1.6)
    many(o, "left", 0, [10, 13.5, 17, 20.5], 2.0, [1.2], 1.8, panes=3)
    many(o, "left", 0, [27, 30.5, 34, 37.5], 1.8, [1.3, 4.6, 7.8], 1.7, panes=3)
    many(o, "right", 14.6, [27, 30.5, 34, 37.5], 1.8, [1.3, 4.6, 7.8], 1.7, panes=3)
    many(o, "right", 23.2, [4.6, 10.4], 1.4, [1.3, 4.2], 1.5)
    many(o, "right", 23.2, [7.6], 1.2, [6.9], 1.2)
    many(o, "back", 13.6, [11.0, 14.4, 21.2], 1.4, [1.3, 4.2], 1.5)
    many(o, "back", 46.4, [4.0, 7.6, 11.2], 1.6, [1.3, 4.6], 1.7)
    add(o, 250100786, "Przedszkole nr 2, ul. Kopernika 22", [22.9724588, 53.8460467], [[8.5, 23.2, 1.6, 13.6], [16.8, 19.0, 13.5, 15.4], [0, 8.6, 7.4, 24.5], [0, 14.6, 24.4, 39.8], [1.8, 13.4, 39.7, 46.4]],
        dict(wall=wall, roof=sheet, plinth="#a59f95"), "a street house 14.7 x 12 m, eaves 6.1 m, ridge 9.7 m, with a cross gable; a link 4.5 m high; a rear block 14.6 x 22 m, 10.9 m to the eaves and 13.4 m to the ridge.",
        "a white kindergarten with window frames in red, yellow and blue, a small yellow balcony under a wide gable, painted figures of children on the wall and a boarded entrance part with a dark red porch on the left. Seen: the street house and the entrance; the large rear block comes from the survey and its windows are estimates." + unseen,
        "the street house of the 1930s to 1970s by its shape, altered; the rear block later.")

    # --- 25
    o = _School(h)
    wood, rust = "#633228", "#8a4e3a"
    shell(o, 0, 10.2, 1.4, 9.6, 3.6, 7.7, kind="half_hip", roof=rust, wall=wood, skin="timber", hip_from=0.55, over=0.45)
    o.body(4.2, 6.2, 0, 1.5, 2.7, plinth_m=0.4, pattern="timber")
    o.roof("gable", "perpendicular", (4.2, 6.2, 0, 3.4), 2.8, 4.0, 0.25, color=rust, gable=wood, verge_m=[0.25, 0.0], pattern="timber")
    o.body(3.0, 6.6, 9.5, 13.4, 4.1, plinth_m=0.4, pattern="timber")
    o.roof("gable", "perpendicular", (3.0, 6.6, 7.0, 13.4), 4.2, 4.9, 0.2, color=rust, gable=wood, verge_m=[0.0, 0.2])
    pane(o, "front", 0, 4.6, 5.8, 1.2, 2.4)
    leaf(o, "right", 6.2, 0.75, 0.9, 0.4, 2.4, "#7a4a34", brown, steps=2)
    for t in (2.1, 8.3):
        pane(o, "front", 1.4, t - 0.55, t + 0.55, 1.2, 2.8, casing="#e3ddd0", wide=0.1)
    for side, line in (("left", 0), ("right", 10.2)):
        many(o, side, line, [3.8, 7.2], 1.0, [1.2], 1.5, casing="#e3ddd0", wide=0.1)
        pane(o, side, line, 5.0, 6.0, 4.3, 5.4)
    many(o, "back", 9.6, [1.5, 8.4], 1.0, [1.2], 1.5)
    stack(o, 4.0, 5.2, 7.1, 8.5, (0.9, 0.6), red_brick)
    add(o, 250101913, "Ciemnoczerwony dom z bali z gankiem, ul. Kopernika 25", [22.9721821, 53.8461654], [[0, 10.2, 1.4, 9.6], [4.2, 6.2, 0, 1.5], [3.0, 6.6, 9.5, 13.4]],
        dict(wall=wood, roof=rust, plinth="#7a726a"), "10.2 x 8.2 m, eaves 3.6 m, ridge 7.7 m along the street, a closed porch in the middle and a rear wing.",
        "a dark red-brown log house with a tall rust-coloured roof, a small gabled porch with a white window in the middle and a window on each side. Seen: the front and the gables." + unseen, log)

    # --- 25A
    o = _School(h)
    wall, dark = "#c9c8c4", "#55565a"
    shell(o, 0, 6.8, 1.0, 11.6, 8.3, 9.5, roof=dark, wall=wall, over=0.3, plinth=0.6)
    o.body(1.3, 7.2, 0, 1.1, 8.2, plinth_m=0.6)
    o.block(1.2, 7.4, -0.15, 1.2, 8.2, 8.36, dark)
    for low in (1.3, 4.0, 6.5):
        pane(o, "front", 0, 3.4, 5.4, low, low + 1.35, steel)
    leaf(o, "left", 0, 3.4, 1.0, 1.5, 3.6, "#4a4e52", steel)
    stairs(o, "left", 0, 2.6, 4.2, 2.0, 1.5, 7, "#a59f95")
    rest(o, 0, 6.8, 3.4, 11.6, [4.4, 6.6], 1.1, 1.2)
    add(o, 250101922, "Szary dom za świerkiem, ul. Kopernika 25A", [22.9723263, 53.8461036], [[0, 6.8, 1.0, 11.6], [1.3, 7.2, 0, 1.1]],
        dict(wall=wall, roof=dark, plinth=dark), "6.8 x 10.6 m with a front part 1 m forward, eaves 8.3 m, top 9.5 m.",
        "a grey-white cube with a dark ground floor window and an entrance stair on the left. Seen: only parts of it behind a large spruce; most windows are estimates." + unseen, cube)

    # --- 26
    o = _School(h)
    wood, tile = "#4f3428", "#a5483a"
    shell(o, 0, 9.7, 0, 8.2, 3.4, 7.4, roof=tile, wall=wood, skin="timber", over=0.5)
    for t in (2.4, 7.2):
        pane(o, "front", 0, t - 0.6, t + 0.6, 1.1, 2.6, casing="#8a3f2e", wide=0.16)
    leaf(o, "left", 0, 4.2, 1.0, 0.4, 2.5, "#8a3f2e", brown, steps=2)
    many(o, "right", 9.7, [2.4, 5.8], 1.0, [1.1], 1.5, casing="#8a3f2e")
    for side, line in (("left", 0), ("right", 9.7)):
        pane(o, side, line, 3.5, 4.7, 4.3, 5.5, casing="#8a3f2e")
    many(o, "back", 8.2, [2.4, 7.2], 1.1, [1.1], 1.5, casing="#8a3f2e")
    stack(o, 5.2, 4.6, 6.8, 8.2, (0.9, 0.6), "#c9a862")
    add(o, 250101334, "Brązowy dom z bali pod czerwonym dachem, ul. Kopernika 26", [22.9721679, 53.8461715], [[0, 9.7, 0, 8.2]],
        dict(wall=wood, roof=tile, plinth="#8a857c"), "9.7 x 8.2 m, eaves 3.4 m, ridge 7.4 m along the street.",
        "a dark brown log house in a garden with a red roof, two white windows in red-brown casings and a yellow brick chimney. Seen: the front; the door on the left side is an estimate." + unseen, log)

    # --- 27
    o = _School(h)
    wall, tile = "#e9ddc0", "#6f4a3c"
    shell(o, 0, 9.1, 0, 7.6, 8.1, 10.2, kind="hip", roof=tile, wall=wall, over=0.5, plinth=0.7)
    _gablet(o, 1.4, 5.0, -0.05, 3.6, 7.9, 9.0, 10.2, wall, tile, 0.4)
    _gablet(o, 5.6, 9.15, 1.6, 4.8, 7.9, 8.9, 10.0, wall, tile, 0.3, back=True, along=True)
    for low in (1.4, 4.3, 7.0):
        for t in (2.4, 4.0):
            pane(o, "front", 0, t - 0.4, t + 0.4, low, low + (0.95 if low > 6 else 1.8), brown, panes=1)
        if low < 7:
            pane(o, "front", 0, 6.6, 7.6, low, low + 1.7, brown, panes=1)
    pane(o, "front", -0.05, 2.8, 3.6, 8.5, 9.4, brown, panes=1)
    leaf(o, "right", 9.1, 2.6, 1.0, 0.8, 3.0, "#6a4634", brown, steps=4)
    rest(o, 0, 9.1, 0, 7.6, [4.3], 1.0, 1.6, brown)
    many(o, "left", 0, [2.2, 5.4], 1.0, [1.4], 1.6, brown)
    add(o, 250101906, "Kremowy dom za srebrnymi świerkami, ul. Kopernika 27", [22.9718645, 53.8463016], [[0, 9.1, 0, 7.6]],
        dict(wall=wall, roof=tile, plinth="#a5977a"), "9.1 x 7.6 m, eaves 8.1 m, hipped roof to 10.2 m with gabled dormers to the same height.",
        "a tall cream house with narrow brown windows and gabled dormers. Seen: parts of the front between blue spruces; the order of the windows is simplified." + unseen, "1980s to 2000s by its forms.")

    # --- 28
    o = _School(h)
    wood, tile = "#a84e30", "#6f7072"
    shell(o, 0, 9.3, 0, 9.6, 3.3, 6.2, roof=tile, wall=wood, skin="timber", over=0.4)
    o.body(0, 6.1, 9.5, 12.8, 2.9, plinth_m=0.4, pattern="timber")
    slope(o, -0.2, 6.3, 13.0, 9.3, 2.8, 3.8, wood, tile, floor=2.6)
    for t in (2.6, 6.6):
        pane(o, "front", 0, t - 0.65, t + 0.65, 1.1, 2.5, brown, transom=0.3, casing="#7a3a28", wide=0.14)
        for y in (1.55, 2.0):
            o.box("front", 0, t - 0.6, t + 0.6, 0.06, 0.1, y - 0.02, y + 0.02, brown)
    for t in (3.2, 6.0):
        skylight(o, "front", 0, t, 1.5, 2.5, 3.3, 0.6)
    for k in range(9):                                                                       # roof ladder
        o.box("front", 0.5 + 0.45 * k, 7.5, 8.0, -0.05, 0.05, 3.3 + 0.6 * (0.5 + 0.45 * k) + 0.1, 3.3 + 0.6 * (0.5 + 0.45 * k) + 0.16, "#8a5a3c")
    many(o, "left", 0, [2.6, 6.6], 1.0, [1.1], 1.4, brown)
    many(o, "right", 9.3, [2.6, 6.6], 1.0, [1.1], 1.4, brown)
    pane(o, "left", 0, 4.3, 5.3, 4.0, 5.1, brown)
    pane(o, "right", 9.3, 4.3, 5.3, 4.0, 5.1, brown)
    leaf(o, "back", 12.8, 3.0, 1.0, 0.4, 2.4, brown, steps=2)
    stack(o, 7.3, 5.4, 5.6, 7.1, (0.7, 0.6), "#8a5a48")
    add(o, 250101333, "Czerwony drewniany dom, ul. Kopernika 28", [22.9719651, 53.8462584], [[0, 9.3, 0, 9.6], [0, 6.1, 9.5, 12.8]],
        dict(wall=wood, roof=tile, plinth="#7a726a"), "9.3 x 9.6 m, eaves 3.3 m, ridge 6.2 m along the street, a rear lean-to.",
        "a renovated log house in red-orange boards with a grey tiled roof, two brown small-paned windows and two roof windows. Seen: the front; the door is an estimate at the rear." + unseen, log + " All surfaces are new.")

    # --- 30
    o = _School(h)
    wall, tile, grey = "#eeebe0", "#5f6266", "#85888b"
    shell(o, 0, 9.9, 2.9, 12.6, 7.6, 11.3, roof=tile, wall=wall, over=0.5, plinth=0.5)
    _gablet(o, 5.0, 9.6, 2.8, 8.5, 7.4, 7.9, 9.9, wall, tile, 0.4)
    _gablet(o, 0.6, 3.8, 2.8, 8.0, 7.4, 8.1, 9.4, wall, tile, 0.3)
    for low in (3.5, 6.3):
        o.box("front", 2.8, 5.6, 9.0, 0, 0.04, low, low + 2.3, "#b5b3ab")
        pane(o, "front", 2.8, 6.2, 8.4, low + 0.05, low + 2.1, steel, panes=3, out=0.1)
        o.box("front", 2.8, 5.6, 9.0, 0, 0.25, low - 0.15, low, "#d9d5ca")
        for k in range(5):
            o.box("front", 2.8, 5.6, 9.0, 0.2, 0.24, low + 0.15 + 0.2 * k, low + 0.21 + 0.2 * k, grey)
    for low in (1.2, 4.1, 6.9):
        pane(o, "front", 2.8 if low > 6 else 2.9, 1.5, 2.9, low, low + 1.4, steel)
    leaf(o, "front", 2.9, 4.5, 1.0, 0.4, 2.6, "#4a4e52", steel, steps=2)
    pane(o, "front", 2.9, 6.0, 8.6, 0.5, 2.6, steel, panes=3)
    rest(o, 0, 9.9, 2.9, 12.6, [1.2, 4.1], frame=steel)
    for side, line in (("left", 0), ("right", 9.9)):
        pane(o, side, line, 7.0, 8.4, 7.4, 8.8, steel)
    add(o, 250101340, "Nowy kremowy dom z loggiami, ul. Kopernika 30", [22.9717844, 53.8463359], [[0, 9.9, 2.9, 12.6]],
        dict(wall=wall, roof=tile, plinth="#a5a097"), "9.9 x 9.7 m, eaves 7.6 m, ridge 11.3 m along the street, two front gables to 9.9 and 9.4 m; the front stands 2.9 m behind the mapped line.",
        "a new cream three-storey house with grey roofs: a wide gable over two loggias with grey bars, a narrower gable over a column of windows. Seen: the front. The recesses of the loggias are drawn flat." + unseen, "2000s to 2020s by its forms.")

    # --- 31
    o = _School(h)
    wall, roof = "#b5764c", "#5a4a44"
    shell(o, 1.7, 9.4, 0, 9.0, 8.2, 9.9, kind="hip", roof=roof, wall=wall, over=0.4, plinth=0.9)
    o.body(0, 5.9, 8.9, 12.7, 4.4, plinth_m=0.5)
    o.block(-0.1, 6.0, 9.0, 12.8, 4.4, 4.55, roof)
    for low in (1.7, 4.5, 6.7):
        many(o, "front", 0, [3.4, 7.4], 1.5 if low < 6 else 1.2, [low], 1.4 if low < 6 else 0.9)
    leaf(o, "right", 9.4, 3.9, 1.0, 1.2, 3.3, "#6a4634", white)
    stairs(o, "right", 9.4, 3.2, 4.6, 2.2, 1.2, 6, "#a59f95")
    o.rail("right", 11.5, 3.2, 4.6, 0.0, 0.6, steel, 1.0, 0.16)
    many(o, "right", 9.4, [6.8], 1.2, [1.7, 4.5], 1.4)
    many(o, "left", 1.7, [2.6, 6.4], 1.2, [1.7, 4.5], 1.4)
    many(o, "back", 9.0, [7.6], 1.3, [1.7, 4.5], 1.4)
    many(o, "back", 12.7, [1.8, 4.2], 1.2, [1.5], 1.4)
    add(o, 250101914, "Brązowopomarańczowy dom, ul. Kopernika 31", [22.9712646, 53.8465588], [[1.7, 9.4, 0, 9.0], [0, 5.9, 8.9, 12.7]],
        dict(wall=wall, roof=roof, plinth="#7a5a48"), "7.7 x 9 m, eaves 8.2 m, low hipped roof to 9.9 m, a rear wing 4.5 m high.",
        "a cube in brown-orange plaster with a stair to a side door on the right. Seen: parts of the front behind spruces and the right side; the order of the windows is an estimate." + unseen, cube)

    # --- 32
    o = _School(h)
    wall, tile, oak = "#9a9b9c", "#45474b", "#c29a68"
    shell(o, 0, 7.9, 2.7, 8.4, 3.0, 6.1, roof=tile, wall=wall, skin="timber", over=0.25, plinth=0.5)
    o.body(2.1, 7.9, 0, 2.8, 2.8, plinth_m=0.5, pattern="timber")
    slope(o, 1.9, 8.1, -0.3, 5.5, 2.9, 6.1, wall, tile, floor=2.7, n=20)
    for t in (3.7, 6.2):
        pane(o, "front", 0, t - 0.5, t + 0.5, 1.2, 2.4, "#4a4e52", casing=oak, wide=0.12)
    skylight(o, "front", 0, 4.9, 1.6, 2.5, 2.9, 0.55)
    leaf(o, "left", 0, 4.2, 0.95, 0.4, 2.5, oak, "#4a4e52", steps=2)
    many(o, "left", 0, [6.6], 1.0, [1.2], 1.3, "#4a4e52")
    many(o, "back", 8.4, [2.0, 5.8], 1.2, [1.2], 1.3, "#4a4e52")
    add(o, 250101336, "Niski szary dom, ul. Kopernika 32", [22.9716340, 53.8464004], [[0, 7.9, 2.7, 8.4], [2.1, 7.9, 0, 2.8]],
        dict(wall=wall, roof=tile, plinth="#8a857c"), "7.9 x 8.4 m, eaves 2.9 m, ridge 6.1 m along the street.",
        "a low house refaced in horizontal grey boards with a graphite tiled roof, small windows in light wood and a stone plinth. Seen: the front. An old weathered log cottage stands against its right end; it is not in this outline." + unseen,
        "pre-1940 possible by its size and place; all surfaces are of the 2010s or 2020s.")

    # --- 33
    o = _School(h)
    wall, tile = "#cfc5b4", "#7a4438"
    shell(o, 0, 11.1, 1.8, 10.9, 4.7, 7.9, roof=tile, wall=wall, plinth=0.7)
    o.body(3.1, 7.9, 0, 1.9, 4.3, plinth_m=0.7)
    o.body(7.5, 11.1, 10.8, 13.3, 3.3, plinth_m=0.5)
    o.block(7.4, 11.2, 10.9, 13.4, 3.3, 3.45, tile)
    o.block(2.9, 8.1, 1.9, 6.2, 4.5, 7.0, wall)
    slope(o, 2.6, 8.4, 1.5, 6.2, 7.0, 7.9, wall, tile, floor=6.9)
    o.rail("front", 0.05, 3.2, 7.8, 0.0, 4.3, "#3c3735", 1.0, 0.14)
    for side, line in (("left", 3.15), ("right", 7.85)):
        o.rail(side, line, 0.1, 1.8, 0.0, 4.3, "#3c3735", 1.0, 0.14)
    for t in (4.0, 5.5, 7.0):
        pane(o, "front", 1.9, t - 0.5, t + 0.5, 4.5 if t == 5.5 else 5.2, 6.6, brown, panes=1)
    many(o, "front", 0, [4.2, 5.5, 6.8], 1.0, [1.6], 1.5, brown)
    pane(o, "front", 1.8, 8.8, 10.2, 1.6, 3.1, brown)
    leaf(o, "front", 1.8, 1.7, 1.0, 0.7, 2.9, "#6a4634", brown, steps=4)
    rest(o, 0, 11.1, 1.8, 10.9, [1.6], frame=brown, back=False)
    for side, line in (("left", 0), ("right", 11.1)):
        pane(o, side, line, 5.6, 7.0, 5.0, 6.3, brown)
    many(o, "back", 10.9, [2.0, 5.2], 1.3, [1.6], 1.4, brown)
    stack(o, 9.4, 6.4, 7.2, 8.8, (0.9, 0.6), red_brick)
    add(o, 250101920, "Dom z tarasem nad wykuszem, ul. Kopernika 33", [22.9710149, 53.8466692], [[0, 11.1, 1.8, 10.9], [3.1, 7.9, 0, 1.9], [7.5, 11.1, 10.8, 13.3]],
        dict(wall=wall, roof=tile, plinth="#8a7a6a"), "11.1 x 9.1 m, eaves 4.7 m, ridge 7.9 m along the street, a bay 4.8 m wide with a terrace at 4.3 m, a wide dormer behind it.",
        "a beige-grey house with a brown-red tiled roof, a three-window bay under a railed terrace and a broad dormer. Seen: the front; the door on the left is an estimate." + unseen, "1930s to 1970s by its shape, altered.")

    # --- 34
    o = _School(h)
    wall, sheet = "#d9d4c8", "#7d8084"
    shell(o, 0, 14.7, 0, 9.4, 4.1, 8.4, roof=sheet, wall=wall)
    o.body(5.6, 9.3, 9.3, 12.9, 2.9, plinth_m=0.4)
    o.block(5.5, 9.4, 9.4, 13.0, 2.9, 3.05, sheet)
    many(o, "front", 0, [2.2, 5.4, 9.4, 12.5], 1.3, [1.2], 1.5)
    leaf(o, "front", 0, 7.4, 1.1, 0.4, 2.6, brown, steps=2)
    rest(o, 0, 14.7, 0, 9.4, [1.2], back=False)
    for side, line in (("left", 0), ("right", 14.7)):
        pane(o, side, line, 4.0, 5.4, 4.8, 6.1)
    many(o, "back", 9.4, [2.4, 12.0], 1.4, [1.2], 1.5)
    stack(o, 5.0, 5.4, 7.8, 9.3, (0.9, 0.6), red_brick)
    add(o, 250101341, "Dom za wysokim żywopłotem, ul. Kopernika 34", [22.9712874, 53.8465490], [[0, 14.7, 0, 9.4], [5.6, 9.3, 9.3, 12.9]],
        dict(wall=wall, roof=sheet, plinth="#a5a097"), "14.7 x 9.4 m, eaves 4.1 m, ridge 8.4 m along the street, a rear porch.",
        "a long house under a grey roof. Seen: only the top of the roof over a tall thuja hedge; walls, windows and door are estimates." + unseen, "unknown; nothing below the roof is visible.")

    # --- 35
    o = _School(h)
    wood, pale, sheet, rust = "#8f8c80", "#9fb5ae", "#9a9da0", "#94563c"
    shell(o, 0, 11.3, 0, 8.6, 3.4, 6.7, kind="half_hip", roof=sheet, wall=wood, skin="timber", hip_from=0.6, over=0.4, gable="#8a7a66")
    for k in range(14):                                                                      # the right half of the street slope is rusty
        o.block(5.8, 10.9 - 0.04 * k, 0.28 * k, 0.28 * (k + 1), 3.42 + 0.767 * 0.28 * k + 0.1, 3.42 + 0.767 * 0.28 * (k + 1) + 0.09, rust)
    for k in range(46):                                                                      # what is left of the turquoise paint
        t, y = 0.2 + (k * 0.618 % 1) * 10.4, 0.5 + (k * 0.7549 % 1) * 2.4
        if not any(a - 0.2 < t + 0.3 and t - 0.1 < b for a, b in ((1.1, 2.5), (3.0, 4.4), (5.3, 7.0), (8.3, 9.6))):
            o.box("front", 0, t, t + 0.5, 0, 0.03, y, y + 0.14, pale)
    for a, b in ((1.2, 2.3), (3.1, 4.2)):
        pane(o, "front", 0, a, b, 1.1, 2.6, casing="#d5d8d0", wide=0.16, transom=0.3)
    o.box("front", 0, 5.4, 6.9, 0, 0.05, 0.4, 2.8, "#d5d8d0")
    for a in (5.55, 6.18):
        o.box("front", 0, a, a + 0.57, 0.04, 0.09, 0.45, 2.55, "#4f9a98")
        for y in (0.6, 1.3, 2.0):
            o.box("front", 0, a + 0.1, a + 0.47, 0.08, 0.11, y, y + 0.45, "#64aeaa")
    o.box("front", 0, 5.4, 6.9, 0, 0.7, -0.4, 0.35, "#a59f95")
    pane(o, "front", 0, 8.5, 9.5, 1.1, 2.6, "#8a7a66", transom=0.3)
    many(o, "left", 0, [2.6, 6.0], 1.0, [1.1], 1.5, casing="#b5b5aa")
    many(o, "right", 11.3, [2.6, 6.0], 1.0, [1.1], 1.5, casing="#b5b5aa")
    many(o, "back", 8.6, [2.4, 8.6], 1.0, [1.1], 1.5)
    leaf(o, "back", 8.6, 5.6, 1.0, 0.4, 2.5, "#6a5a4a", steps=2)
    stack(o, 5.2, 4.7, 6.1, 7.5, (0.9, 0.7), red_brick)
    add(o, 250101907, "Stary drewniany dom z turkusowymi drzwiami, ul. Kopernika 35", [22.9708418, 53.8467486], [[0, 11.3, 0, 8.6]],
        dict(wall=wood, roof=sheet, plinth="#7a756c"), "11.3 x 8.6 m, eaves 3.4 m, ridge 6.7 m along the street.",
        "an old log house with flaking pale turquoise paint on grey boards, two white windows in wide casings, a turquoise double door in the middle, a bare window on the right and a sheet roof that is half silver and half rusty. Seen: the whole front." + unseen, log)

    # --- 36
    o = _School(h)
    wall, tile = "#cfcf8a", "#a5433a"
    shell(o, 0, 9.3, 0, 8.4, 8.5, 10.9, roof=tile, wall=wall, over=0.5, plinth=0.6)
    o.body(3.3, 10.1, 8.3, 12.4, 2.8, plinth_m=0.4)
    o.block(3.2, 10.2, 8.4, 12.5, 2.8, 2.95, "#6a6a66")
    _gablet(o, 3.2, 6.2, -0.05, 3.8, 8.3, 9.4, 10.6, wall, tile, 0.35)
    pane(o, "front", -0.05, 4.1, 5.3, 8.6, 9.7)
    for low in (3.5, 6.2):
        balcony(o, "front", 0, 0.5, 4.0, 1.2, low, "#2f3234", "#b5ad8a")
        pane(o, "front", 0, 1.4, 3.0, low + 0.05, low + 2.1, panes=2)
        pane(o, "front", 0, 6.0, 7.6, low + 0.8, low + 2.1)
    pane(o, "front", 0, 6.0, 7.6, 1.3, 2.7)
    leaf(o, "front", 0, 2.2, 1.0, 0.5, 2.6, brown, white, steps=3)
    rest(o, 0, 9.3, 0, 8.4, [1.5, 4.3, 6.8], 1.1, 1.3)
    add(o, 250101332, "Oliwkowy dom z balkonami, ul. Kopernika 36", [22.9710027, 53.8466749], [[0, 9.3, 0, 8.4], [3.3, 10.1, 8.3, 12.4]],
        dict(wall=wall, roof=tile, plinth="#8a8a66"), "9.3 x 8.4 m, eaves 8.5 m, ridge 10.9 m along the street, a small front gable, a low rear wing.",
        "a yellow-green three-storey house with a red roof and black iron balconies on two floors on the left. Seen: the upper parts over a spruce and thujas; the ground floor is an estimate." + unseen, "1980s to 1990s by its forms.")

    # --- 37
    o = _School(h)
    wall, stripe, tile = "#bdbab4", "#85827e", "#6f463a"
    shell(o, 0, 9.1, 3.4, 10.9, 3.9, 6.6, roof=tile, wall=wall, over=0.35)
    o.body(0, 6.3, 0, 3.5, 3.4, plinth_m=0.4)
    o.body(5.6, 9.1, 10.8, 16.0, 4.6, plinth_m=0.4)
    o.roof("gable", "perpendicular", (5.6, 9.1, 8.6, 16.0), 4.7, 5.4, 0.2, color=tile, gable=wall, verge_m=[0.0, 0.2])
    o.block(-0.15, 6.45, -0.15, 3.5, 3.4, 3.6, "#5a5654", "#7d7a76")
    for k in range(5):
        o.field("front", 0, 6.3, 0.6 + 0.55 * k, 0.82 + 0.55 * k, stripe, start=0.6 + 0.55 * k)
    for t in (1.8, 4.6):
        pane(o, "front", 0, t - 0.65, t + 0.65, 0.9, 2.7, transom=0.3)
    pane(o, "front", 3.4, 7.0, 8.4, 1.3, 2.8)
    o.box("front", 3.4, 7.0, 8.4, 0.06, 0.1, 2.1, 2.8, "#d9d5ca")
    for t in (2.6, 6.2):
        _gablet(o, t - 0.75, t + 0.75, 4.2, 6.6, 4.2, 5.5, 6.2, wall, tile, 0.2)
        pane(o, "front", 4.2, t - 0.45, t + 0.45, 4.6, 5.5)
    leaf(o, "left", 0, 5.2, 1.0, 0.4, 2.6, brown, white, steps=2)
    many(o, "left", 0, [8.6], 1.1, [1.3], 1.4)
    many(o, "right", 9.1, [5.6, 9.0, 13.4], 1.1, [1.3], 1.4)
    many(o, "back", 10.9, [2.8], 1.3, [1.3], 1.4)
    many(o, "back", 16.0, [7.3], 1.3, [1.3], 1.4)
    stack(o, 4.4, 6.8, 6.0, 7.5, (0.9, 0.6), red_brick)
    add(o, 250101923, "Szary dom w pasy, ul. Kopernika 37", [22.9706433, 53.8468388], [[0, 9.1, 3.4, 10.9], [0, 6.3, 0, 3.5], [5.6, 9.1, 10.8, 16.0]],
        dict(wall=wall, roof=tile, plinth="#75716c"), "9.1 x 7.5 m, eaves 3.9 m, ridge 6.6 m along the street, a flat front part 3.6 m high and a rear wing.",
        "a grey house striped in light and dark plaster: a flat-roofed front part with two tall windows, behind it a brown tiled roof with two small dormers. Seen: the front." + unseen, "an older low house with later additions by its shape; no source.")

    # --- 38
    o = _School(h)
    wall, tile, wood = "#e8cfae", "#6f4a3a", "#6a3f2c"
    shell(o, 0, 9.1, 1.2, 9.3, 8.1, 10.7, kind="hip", roof=tile, wall=wall, over=0.5, plinth=0.7)
    o.body(3.3, 9.1, 0, 1.3, 3.3, plinth_m=0.7)
    o.body(3.1, 9.1, 9.2, 13.4, 7.0, plinth_m=0.7)
    o.block(3.0, 9.2, 9.2, 13.6, 7.0, 7.2, tile)
    o.box("front", 0, 3.3, 9.1, 0, 0.12, 3.2, 4.4, wood)
    for k in range(29):
        o.box("front", 0, 3.35 + 0.2 * k, 3.37 + 0.2 * k, 0.12, 0.14, 3.2, 4.4, "#4f2d20")
    for side, line in (("left", 3.3), ("right", 9.1)):
        o.box(side, line, 0, 1.2, 0, 0.08, 3.2, 4.4, wood)
    pane(o, "front", 1.2, 5.4, 7.6, 3.6, 6.2, panes=3)
    for low in (1.6, 4.5):
        pane(o, "front", 1.2, 0.9, 2.5, low, low + 1.4)
    pane(o, "front", 0, 6.6, 8.2, 1.3, 2.7)
    leaf(o, "front", 0, 4.6, 1.0, 0.7, 2.8, wood, white, steps=4)
    skylight(o, "front", 1.2, 4.5, 1.0, 3.4, 8.1, 0.64, "#1e2733", half=2.0)
    rest(o, 0, 9.1, 1.2, 9.3, [1.6, 4.5], back=False)
    many(o, "back", 9.3, [1.6], 1.3, [1.6, 4.5], 1.4)
    many(o, "back", 13.4, [4.6, 7.4], 1.3, [1.6, 4.5], 1.4)
    stack(o, 5.6, 6.8, 9.8, 11.4, (0.9, 0.5), red_brick)
    add(o, 250101348, "Brzoskwiniowy dom z drewnianym balkonem, ul. Kopernika 38", [22.9708035, 53.8467662], [[0, 9.1, 1.2, 9.3], [3.3, 9.1, 0, 1.3], [3.1, 9.1, 9.2, 13.4]],
        dict(wall=wall, roof=tile, plinth="#a58a6a"), "9.1 x 8.1 m, eaves 8.1 m, hipped roof to 10.7 m, a front part with a balcony at 3.3 m, a rear wing 7.2 m high.",
        "a peach-cream cube with a brown roof that carries solar panels and a balcony boarded in brown over the projecting right part. Seen: the front." + unseen, cube)

    # --- 39
    o = _School(h)
    wall, brick = "#a3b584", "#a5654a"
    shell(o, 0, 10.2, 0, 9.8, 7.9, 9.8, roof="#6a6560", wall=wall, over=0.15, plinth=0.7, verge_m=0.1)
    o.block(-0.05, 10.25, -0.1, 0.25, 7.8, 8.15, wall, "#6a6560")
    for a, b in ((0.9, 2.7), (3.5, 4.4), (5.9, 7.7), (8.5, 9.4)):
        pane(o, "front", 0, a, b, 4.9, 6.3, panes=2 if b - a > 1 else 1)
    for a, b in ((0.8, 2.5), (5.8, 7.5)):
        pane(o, "front", 0, a, b, 1.7, 3.1)
    o.box("front", 0, 5.85, 7.45, 0.07, 0.1, 2.2, 3.05, "#7a5440")
    for t in (3.9, 8.9):                                                                     # brick-lined entrances
        o.box("front", 0, t - 0.85, t + 0.85, 0, 0.06, 0.9, 3.5, brick)
        leaf(o, "front", -0.06, t, 1.0, 1.0, 3.1, "#5a4038", white)
        stairs(o, "front", 0, t - 0.75, t + 0.75, 1.9, 1.0, 5, "#a59f95")
    rest(o, 0, 10.2, 0, 9.8, [1.7, 4.9])
    for t in (3.0, 7.6):
        stack(o, t, 5.4, 9.3, 10.6, (0.8, 0.5), red_brick)
    add(o, 250101917, "Zielony dom z dwoma wejściami, ul. Kopernika 39", [22.9704699, 53.8469096], [[0, 10.2, 0, 9.8]],
        dict(wall=wall, roof="#6a6560", plinth="#7d8a66"), "10.2 x 9.8 m, eaves 7.9 m, low roof to 9.8 m.",
        "a green cube for two families: two brick-lined entrances with steps and the same pair of a wide and a narrow window twice on the upper floor. Seen: the front." + unseen, cube)

    # --- 40 and 42
    for way, number, t1, anchor, flip in ((250101347, "42", 9.1, [22.9704539, 53.8469162], False), (250101337, "40", 8.8, [22.9705625, 53.8468718], True)):
        o = _School(h)
        wall, edge = "#bdb3a2", "#7a3f30"
        shell(o, 0, t1, 0, 8.5, 7.9, 9.5, roof=edge, wall=wall, over=0.3, plinth=0.8, verge_m=[0.0, 0.3] if flip else [0.3, 0.0])
        o.body(3.3, 6.4, 8.4, 10.4, 3.8, plinth_m=0.5) if flip else o.body(2.7, 9.1, 8.4, 12.2, 4.1, plinth_m=0.5)
        x = (lambda a, b: (t1 - b, t1 - a)) if flip else (lambda a, b: (a, b))
        wide, small = x(5.2, 7.6), x(1.2, 2.8)
        pane(o, "front", 0, *small, 4.8, 6.3)
        pane(o, "front", 0, *wide, 4.8, 6.3, panes=3)
        pane(o, "front", 0, *small, 1.7, 3.2)
        a, b = x(4.9, 8.0)
        o.box("front", 0, a, b, 0, 0.05, 0.6, 3.6, "#a59a86")                                 # pebble frame of the recessed glazed entrance
        pane(o, "front", -0.05, a + 0.4, b - 0.4, 0.9, 3.2, "#5a4038", panes=3, transom=0.25)
        o.block(a - 0.2, b + 0.2, -1.8, 0, -0.5, 0.85, "#a59f95")
        stairs(o, "front", -1.7, *((a - 0.2, a + 1.2) if flip else (b - 1.2, b + 0.2)), 1.5, 0.75, 4, "#a59f95")
        if flip:                                                                             # red steel pergola over the terrace
            for t in (a - 0.1, b + 0.1):
                o.block(t - 0.04, t + 0.04, -1.8, -1.72, 0, 3.4, "#a5332c")
                o.block(t - 0.04, t + 0.04, -1.8, 0, 3.4, 3.48, "#a5332c")
            for k in range(5):
                o.block(a - 0.1, b + 0.1, -1.8 + 0.42 * k, -1.74 + 0.42 * k, 3.48, 3.54, "#a5332c")
        else:
            o.rail("front", -1.75, a - 0.2, b - 1.2, 0.0, 0.85, "#5a4038", 0.95, 0.16)
        edge_t = t1 - 0.12 if not flip else 0.12
        o.box("front", 0, edge_t - 0.06, edge_t + 0.06, 0.02, 0.14, 0, 7.8, edge)
        side, line = ("right", t1) if flip else ("left", 0)
        many(o, side, line, [2.6, 6.2], 1.2, [1.7, 4.8], 1.4)
        many(o, "back", 8.5, [1.4, t1 - 1.4], 1.3, [4.8], 1.4)
        stack(o, t1 * 0.5, 5.2, 9.0, 10.4, (0.9, 0.5), red_brick)
        add(o, way, f"{'Prawa' if flip else 'Lewa'} połowa bliźniaka, ul. Kopernika {number}", anchor, [[0, t1, 0, 8.5], [3.3, 6.4, 8.4, 10.4] if flip else [2.7, 9.1, 8.4, 12.2]],
            dict(wall=wall, roof=edge, plinth="#85796a"), f"{t1} x 8.5 m, eaves 7.9 m, ridge 9.5 m along the street, a low rear part.",
            "half of a pair of grey-beige cubes with red-brown roof edges: a wide and a narrow window above, a glazed entrance in a pebble frame on a terrace" + (" under a red steel pergola" if flip else "") + ". Seen: the front; the recess is drawn flat." + unseen, cube)

    # --- 43
    o = _School(h)
    wall, blue, red = "#a9a9a6", "#33405c", "#a5332c"
    shell(o, 0, 8.6, 1.4, 8.6, 8.1, 9.4, roof="#5a5654", wall=wall, over=0.25, plinth=0.8)
    o.body(0, 4.6, 0, 1.5, 8.0, plinth_m=0.8)
    o.body(4.5, 8.6, 0, 1.5, 3.6, plinth_m=0.8)
    o.block(-0.2, 8.8, -0.2, 1.6, 8.0, 8.2, "#5a5654")
    o.block(8.35, 8.6, 0, 1.5, 3.6, 8.0, wall)
    for low in (1.8, 4.9):
        pane(o, "front", 0, 1.4, 3.2, low, low + 1.4, blue, casing=white, wide=0.14)
    pane(o, "front", 1.4, 5.4, 7.6, 3.9, 6.2, blue, panes=3)
    o.rail("front", 0.05, 4.7, 8.35, 0.0, 3.6, red, 1.0, 0.14)
    o.box("front", 0, 4.9, 8.3, 0, 0.05, 1.8, 3.1, blue)
    for k in range(4):
        o.box("front", 0, 5.0 + 0.82 * k, 5.74 + 0.82 * k, 0.04, 0.08, 1.88, 3.02, "#4a555b")
    leaf(o, "right", 8.6, 0.75, 0.95, 0.8, 2.9, blue, white)
    stairs(o, "right", 8.6, 0.1, 1.5, 1.9, 0.8, 4, "#a59f95")
    many(o, "left", 0, [3.2, 6.8], 1.2, [1.8, 4.9], 1.4, blue, casing=white)
    many(o, "right", 8.6, [5.0], 1.2, [1.8, 4.9], 1.4, blue, casing=white)
    many(o, "back", 8.6, [2.2, 6.4], 1.3, [1.8, 4.9], 1.4, blue, casing=white)
    stack(o, 4.6, 4.2, 9.0, 10.4, (0.9, 0.5), red_brick)
    add(o, 250101901, "Szary dom z czerwoną balustradą, ul. Kopernika 43", [22.9701110, 53.8470562], [[0, 8.6, 1.4, 8.6], [0, 4.6, 0, 1.5], [4.5, 8.6, 0, 1.5]],
        dict(wall=wall, roof="#5a5654", plinth="#75757a"), "8.6 x 8.6 m, eaves 8.1 m, top 9.4 m, the right half of the upper floor is an open loggia.",
        "a grey cube with dark blue window frames in white casings, a loggia with a red rail over a closed glazed porch. Seen: the front." + unseen, cube)

    # --- 44 and 46
    for way, number, t1, anchor, wall, left in ((250101338, "46", 6.7, [22.9700771, 53.8470700], "#e3d9be", True), (250101343, "44", 6.6, [22.9701601, 53.8470362], "#ad9880", False)):
        o = _School(h)
        sill = "#8a4636"
        shell(o, 0, t1, 0, 10.2, 8.2, 10.5, roof="#5f5048", wall=wall, over=0.3, plinth=0.8, verge_m=[0.3, 0.0] if left else [0.0, 0.3])
        if left:
            o.body(0.3, 2.8, 10.1, 12.1, 4.2, plinth_m=0.5)
        for t in (1.7, t1 - 1.7):
            for low in (1.7, 4.8):
                if not left and low < 2 and t > 3:
                    leaf(o, "front", 0, t, 1.3, 0.9, 3.1, "#dfe3e4", white)
                    balcony(o, "front", 0, t - 1.2, t + 1.2, 1.2, 0.85, steel, "#a59f95")
                    continue
                pane(o, "front", 0, t - 0.7, t + 0.7, low, low + 1.4)
                o.box("front", 0, t - 0.8, t + 0.8, 0, 0.14, low - 0.12, low, sill)
        side, line = ("left", 0) if left else ("right", t1)
        leaf(o, side, line, 5.0, 1.0, 0.9, 3.0, brown, white, steps=5)
        many(o, side, line, [2.2, 8.0], 1.1, [1.7, 4.8], 1.4)
        many(o, "back", 10.2, [4.6] if left else [1.8, 4.8], 1.3, [1.7, 4.8], 1.4)
        stack(o, t1 / 2, 5.6, 9.9, 11.4, (0.9, 0.5), red_brick)
        add(o, way, f"{'Kremowa' if left else 'Beżowa'} połowa bliźniaka, ul. Kopernika {number}", anchor, [[0, t1, 0, 10.2]] + ([[0.3, 2.8, 10.1, 12.1]] if left else []),
            dict(wall=wall, roof="#5f5048", plinth="#85796a"), f"{t1} x 10.2 m, eaves 8.2 m, ridge 10.5 m along the street.",
            "half of a twin two-storey house with two windows on each floor" + (", red-brown sills and cream plaster" if left else " and a balcony door on the raised ground floor, brown-beige plaster") + ". Seen: the front; the side door is an estimate." + unseen, cube)

    # --- 45
    o = _School(h)
    wall, red = "#8f7260", "#8a3a30"
    shell(o, 0, 7.7, 0, 6.8, 10.2, 11.3, roof=red, wall=wall, over=0.25, plinth=0.5)
    for low in (3.4, 6.4):
        balcony(o, "front", 0, 2.3, 5.8, 1.2, low, "#2f3234", "#a59a8c")
        pane(o, "front", 0, 3.3, 4.8, low + 0.05, low + 2.2)
        for t in (1.2, 6.7):
            pane(o, "front", 0, t - 0.6, t + 0.6, low + 0.9, low + 2.2)
    for t in (1.4, 3.85, 6.3):
        pane(o, "front", 0, t - 0.35, t + 0.35, 9.2, 9.7, panes=1)
    o.box("front", 0, 0.8, 3.5, 0, 0.06, 0.1, 2.4, "#6a4a3a")
    for k in range(6):
        o.box("front", 0, 0.8, 3.5, 0.05, 0.08, 0.4 + 0.35 * k, 0.43 + 0.35 * k, "#4f362a")
    leaf(o, "front", 0, 5.4, 1.0, 0.3, 2.4, "#5a4038", white)
    for k in range(60):
        t, y = 5.9 + (k * 0.618 % 1) * 1.5, 0.3 + (k * 0.7549 % 1) * 5.4
        o.box("front", 0, t - 0.2, t + 0.2, 0, 0.12 + 0.05 * (k % 4), y, y + 0.4, ("#4c6737", "#5f7d45", "#587640")[k % 3])
    rest(o, 0, 7.7, 0, 6.8, [4.3, 7.3], 1.1, 1.3)
    stack(o, 3.8, 4.0, 10.9, 12.2, (0.9, 0.5), red_brick)
    add(o, 250101921, "Brązowy trzypiętrowy dom z balkonami, ul. Kopernika 45", [22.9699543, 53.8471192], [[0, 7.7, 0, 6.8]],
        dict(wall=wall, roof=red, plinth="#6a5446"), "7.7 x 6.8 m, eaves 10.2 m, top 11.3 m; the last metre of the mapped outline is empty in the survey.",
        "a tall narrow house in brown pebble-dash with iron balconies in the middle of two floors, a garage below, small attic windows and climbers. Seen: the front." + unseen, "1970s to 1980s by its shape.")

    # --- 47
    o = _School(h)
    wood, sheet, plaster = "#8a6238", "#5a4a42", "#b5aa98"
    shell(o, 0, 9.0, 0, 8.4, 4.4, 7.8, roof=sheet, wall=plaster, over=0.4, gable=wood, pattern="timber_upright")
    many(o, "front", 0, [2.0, 7.0], 1.2, [1.4], 1.5)
    leaf(o, "front", 0, 4.5, 1.0, 0.5, 2.7, brown, steps=3)
    for side, line in (("left", 0), ("right", 9.0)):
        many(o, side, line, [2.2, 6.0], 1.1, [1.4], 1.5)
        pane(o, side, line, 3.6, 4.8, 5.0, 6.3)
    many(o, "back", 8.4, [2.2, 6.6], 1.2, [1.4], 1.5)
    stack(o, 5.4, 4.8, 7.2, 8.7, (0.9, 0.6), red_brick)
    add(o, 250101899, "Dom z drewnianym szczytem w zaroślach, ul. Kopernika 47", [22.9697910, 53.8471845], [[0, 9.0, 0, 8.4]],
        dict(wall=plaster, roof=sheet, plinth="#8a857c"), "9 x 8.4 m, eaves about 4.4 m, ridge about 7.8 m along the street; trees over the roof disturb the survey.",
        "a low house with upright boarded gables over plastered walls. Seen: only the side gables from the neighbouring plots; trees hide the front, whose windows and door are estimates." + unseen, "pre-1940 possible by its size and boarded gables; hardly visible.")

    # --- 48
    o = _School(h)
    wall, edge = "#efeeea", "#7a4034"
    shell(o, 0, 9.2, 1.5, 10.3, 9.2, 10.5, roof=edge, wall=wall, over=0.35, plinth=0.6)
    o.body(0, 6.4, 0, 1.6, 9.1, plinth_m=0.6)
    o.body(0, 6.4, 10.2, 15.2, 7.6, plinth_m=0.6)
    o.block(-0.2, 6.7, -0.25, 1.6, 9.1, 9.3, edge)
    o.block(-0.1, 6.5, 10.3, 15.4, 7.6, 7.8, edge)
    for low in (3.4, 6.3):
        pane(o, "front", 0, 0.9, 2.5, low + 0.8, low + 2.2, brown)
        o.box("front", 0, 3.2, 6.1, 0, 0.04, low, low + 2.4, "#c9c6be")
        pane(o, "front", 0, 3.7, 5.6, low + 0.05, low + 2.1, brown, panes=3, out=0.09)
        balcony(o, "front", 0, 3.0, 6.3, 0.9, low, white, white, step=0.28, thick=0.25)
        for k in range(11):
            o.box("front", 0, 3.15 + 0.3 * k - 0.07, 3.15 + 0.3 * k + 0.07, 0.8, 0.9, low + 0.1, low + 0.9, white)
        pane(o, "front", 1.5, 7.2, 8.4, low + 0.8, low + 2.2, brown)
    many(o, "front", 0, [1.7, 4.7], 1.5, [1.2], 1.4, brown)
    for d in (3.6, 6.4, 9.0):
        _arched(o, "right", 9.2, d - 0.9, d + 0.9, 0.6, 2.9, white, "#8a857c")
    many(o, "right", 9.2, [3.6, 6.4], 1.2, [4.2, 7.1], 1.4, brown)
    many(o, "left", 0, [2.6, 6.4, 12.4], 1.2, [1.4, 4.2], 1.4, brown)
    many(o, "back", 15.2, [1.8, 4.6], 1.3, [1.4, 4.2], 1.4, brown)
    stack(o, 5.0, 5.4, 9.9, 12.6, (0.9, 0.8), wall)
    add(o, 250101339, "Biały dom z loggiami, ul. Kopernika 48", [22.9698128, 53.8471758], [[0, 9.2, 1.5, 10.3], [0, 6.4, 0, 1.6], [0, 6.4, 10.2, 15.2]],
        dict(wall=wall, roof=edge, plinth="#b5afa2"), "9.2 x 8.8 m with a front part 1.5 m forward and a rear wing, eaves 9.2 m, top 10.5 m, a tall chimney to 12.6 m.",
        "a white three-storey house with a red-brown roof edge, balconies with white balusters on two floors and white arches on the right side. Seen: the upper floors over thujas; the ground floor front is an estimate, the loggias are drawn flat." + unseen, "1980s to 1990s by its forms.")

    # --- 49
    o = _School(h)
    wall, green, red = "#a59f98", "#3f5a48", "#7a3a32"
    shell(o, 0, 9.1, 0, 8.1, 9.2, 10.4, roof="#5a5654", wall=wall, over=0.25, plinth=0.5)
    o.body(0, 4.6, 8.0, 10.9, 7.8, plinth_m=0.5)
    o.block(-0.1, 4.7, 8.1, 11.0, 7.8, 7.95, "#5a5654")
    o.field("front", 0, 9.1, 0.0, 2.7, "#6f6a66")
    for k in range(26):                                                                      # border of broken tiles
        for t in (0.0, 8.75):
            o.box("front", 0, t, t + 0.35, 0, 0.04, 2.8 + 0.24 * k, 3.04 + 0.24 * k, (green, red, "#4a6a58")[k % 3])
    for a, b in ((0.9, 2.3), (3.2, 4.6)):
        pane(o, "front", 0, a, b, 0.9, 2.1)
    for low, high in ((3.8, 5.3), (6.6, 7.9)):
        pane(o, "front", 0, 1.4, 3.6, low, high, panes=3)
    pane(o, "front", 0, 6.0, 7.6, 6.6, 7.9)
    for t in (2.5, 6.8):
        pane(o, "front", 0, t - 0.35, t + 0.35, 8.4, 8.8, panes=1)
    o.box("front", 0, 5.4, 8.4, 0, 0.04, 2.9, 5.9, green)
    o.box("front", 0, 5.6, 8.2, 0.03, 0.06, 2.9, 5.7, red)
    pane(o, "front", 0, 5.9, 7.9, 2.9, 5.4, panes=3, transom=0.25, out=0.1)
    o.block(5.0, 8.8, -1.6, 0, -0.5, 2.85, "#85807a")
    o.rail("front", -1.5, 5.1, 8.7, 0.0, 2.85, "#2f3234", 1.0, 0.14)
    stairs(o, "right", 8.8, -1.5, -0.1, 4.2, 2.8, 12, "#a59f95")
    rest(o, 0, 9.1, 0, 8.1, [3.8, 6.6], 1.1, 1.3)
    stack(o, 4.5, 4.6, 9.8, 11.4, (0.9, 0.5), red_brick)
    add(o, 250101909, "Szary dom z mozaiką, ul. Kopernika 49", [22.9695717, 53.8472724], [[0, 9.1, 0, 8.1], [0, 4.6, 8.0, 10.9]],
        dict(wall=wall, roof="#5a5654", plinth="#5f5a56"), "9.1 x 8.1 m, eaves 9.2 m, top 10.4 m, a rear wing 8 m high.",
        "a grey cube edged with a mosaic of broken dark green and red tiles, which also frames the glazed door reached by an outside stair on the right. Seen: the front." + unseen, "1970s to 1980s: broken-tile mosaics were in fashion then.")

    # --- 50
    o = _School(h)
    wall, tile = "#f0eee6", "#7a4636"
    shell(o, 0, 11.5, 0.6, 11.6, 6.5, 8.8, roof=tile, wall=wall, over=0.5, plinth=0.5)
    o.body(6.8, 11.6, 11.5, 16.9, 4.9, plinth_m=0.4)
    o.roof("gable", "perpendicular", (6.8, 11.6, 10.0, 16.9), 5.0, 6.4, 0.3, color=tile, gable=wall, verge_m=[0.0, 0.3])
    for a, b in ((0.3, 3.3), (8.2, 11.2)):
        o.body(a, b, 0, 0.7, 5.6, plinth_m=0.5)
        _gablet(o, a, b, 0, 4.4, 5.5, 5.7, 7.4, wall, tile, 0.4)
        mid = (a + b) / 2
        for low in (1.2, 4.0):
            pane(o, "front", 0, mid - 0.9, mid + 0.9, low, low + 1.5, brown, panes=3)
    _gablet(o, 3.7, 7.8, 0.4, 6.0, 6.3, 7.2, 9.1, wall, tile, 0.4)
    _arched(o, "front", 0.4, 5.1, 6.4, 6.3, 8.0, brown)
    leaf(o, "front", 0.6, 5.75, 1.6, 3.6, 5.8, "#dfe3e4", brown)
    o.block(3.6, 7.9, -1.6, 0.6, 3.1, 3.5, white)
    for k in range(5):
        o.box("front", -1.6, 3.7, 7.8, -0.06, 0, 3.65 + 0.2 * k, 3.72 + 0.2 * k, "#4a3a34")
    for t in (3.9, 5.1, 6.4, 7.6):
        _pillar(o, t, -1.4, 0.15, 0.3, 3.1, white)
    o.block(3.6, 7.9, -1.6, 0.6, -0.5, 0.45, "#b5afa2")
    leaf(o, "front", 0.6, 5.75, 1.2, 0.5, 2.7, brown, brown)
    rest(o, 0, 11.5, 0.6, 11.6, [1.3, 4.1], frame=brown, back=False)
    many(o, "back", 11.6, [2.0, 5.0], 1.3, [1.3, 4.1], 1.4, brown)
    many(o, "back", 16.9, [9.2], 1.6, [1.3], 1.5, brown)
    stack(o, 8.6, 6.6, 8.2, 9.8, (0.9, 0.6), red_brick)
    add(o, 250101342, "Biała willa z kolumnowym gankiem, ul. Kopernika 50", [22.9695929, 53.8472639], [[0, 11.5, 0.6, 11.6], [0.3, 3.3, 0, 0.7], [8.2, 11.2, 0, 0.7], [6.8, 11.6, 11.5, 16.9]],
        dict(wall=wall, roof=tile, plinth="#a59f95"), "11.5 x 11.6 m, eaves 6.5 m, ridge 8.8 m along the street, side gables to 7.4 m, the middle one to 9.1 m, a rear wing.",
        "a symmetrical white villa with brown roofs: two gabled bays at the ends, a higher middle gable with a round-headed window, a balcony on white columns over the door. Seen: the front." + unseen, "1990s to 2000s by its forms.")

    # --- 51
    o = _School(h)
    wall, dark = "#857970", "#4f4a48"
    shell(o, 0, 10.7, 1.0, 8.7, 8.9, 10.9, kind="hip", roof=dark, wall=wall, over=0.3, plinth=0.5)
    o.body(6.0, 10.7, 0, 1.1, 8.8, plinth_m=0.5)
    o.block(5.9, 10.9, -0.2, 1.2, 8.8, 9.0, dark)
    o.body(0, 6.0, 8.6, 9.8, 4.6, plinth_m=0.5)
    for low in (3.8, 6.5):
        pane(o, "front", 1.0, 2.0, 4.0, low, low + 1.5, brown)
        pane(o, "front", 0, 7.0, 8.4, low + (0 if low > 5 else 0.2), low + 1.5, brown)
    o.box("front", 1.0, 1.6, 4.2, 0, 0.06, 0.1, 2.4, "#6a5a50")
    for k in range(6):
        o.box("front", 1.0, 1.6, 4.2, 0.05, 0.08, 0.4 + 0.35 * k, 0.43 + 0.35 * k, "#4f443c")
    leaf(o, "front", 0, 9.6, 1.0, 1.9, 4.0, "#5a4038", brown)
    stairs(o, "front", 0, 8.9, 10.5, 3.4, 1.9, 9, "#a59f95")
    lean(o, "front", 0, 1.2, 8.8, 10.6, 4.6, 4.3, dark, over=0.0)
    o.block(0.2, 5.8, -1.2, 1.0, 2.75, 2.95, "#a59f95")
    o.rail("front", -1.1, 0.3, 5.7, 0.0, 2.95, steel, 1.0, 0.16)
    for t in (0.4, 5.6):
        o.block(t - 0.1, t + 0.1, -1.1, -0.9, 0, 2.75, "#a59f95")
    rest(o, 0, 10.7, 1.0, 8.7, [3.8, 6.5], 1.1, 1.3, brown)
    stack(o, 5.2, 4.2, 10.0, 12.0, (1.0, 0.6), red_brick)
    add(o, 250101908, "Ciemny dom z garażem w przyziemiu, ul. Kopernika 51", [22.9693130, 53.8473760], [[0, 10.7, 1.0, 8.7], [6.0, 10.7, 0, 1.1], [0, 6.0, 8.6, 9.8]],
        dict(wall=wall, roof=dark, plinth="#6a6058"), "10.7 x 7.7 m, the right part 1 m forward, eaves 8.9 m, hipped roof to 10.9 m.",
        "a cube in grey-brown pebble-dash with brown windows, a garage in the ground floor under a terrace and a covered door at the top of a stair on the right. Seen: the front; the awning is left out." + unseen, "1970s to 1980s by its shape.")

    # --- 52
    o = _School(h)
    wall, sheet = "#e0cfc9", "#6a5a54"
    o.body(0, 8.8, 0, 8.2, 2.6, plinth_m=0.3)
    o.body(2.9, 8.8, 8.1, 11.0, 2.6, plinth_m=0.3)
    o.roof("gable", "perpendicular", (0, 8.8, 0, 8.2), 2.7, 4.2, 0.3, color=sheet, gable=wall, verge_m=0.25)
    o.block(2.8, 8.9, 8.3, 11.1, 2.6, 2.8, sheet)
    leaf(o, "front", 0, 4.4, 1.0, 0.45, 2.4, "#6a4634", brown, steps=3)
    for k in range(8):
        a = -0.8 + 0.2 * k
        o.block(4.4 + a, 4.6 + a, -1.1, 0, 2.5 + 0.3 * (1 - ((a + 0.1) / 0.8) ** 2), 2.56 + 0.3 * (1 - ((a + 0.1) / 0.8) ** 2), "#c9d3d6")
    for t in (1.9, 6.9):
        pane(o, "front", 0, t - 0.6, t + 0.6, 1.0, 2.2)
    many(o, "left", 0, [2.4, 5.8], 1.1, [1.0], 1.2)
    many(o, "right", 8.8, [2.4, 5.8, 9.2], 1.1, [1.0], 1.2)
    many(o, "back", 11.0, [5.8], 1.2, [1.0], 1.2)
    add(o, 250101346, "Niski różowawy dom, ul. Kopernika 52", [22.9692858, 53.8473869], [[0, 8.8, 0, 8.2], [2.9, 8.8, 8.1, 11.0]],
        dict(wall=wall, roof=sheet, plinth="#a59f95"), "8.8 x 8.2 m, eaves about 2.7 m, a low gable to the street to about 4.2 m; a tree stands over the right half in the survey.",
        "a very low whitish-pink house with its gable to the street, a brown door on steps under a clear arched canopy. Seen: the door and the gable between a hedge and a spruce; the windows are estimates." + unseen, "unknown; a low older house or a converted outbuilding.")

    # --- 53 and 55
    for way, number, t1, anchor, right in ((250101905, "55", 8.9, [22.9689736, 53.8475118], False), (250101900, "53", 9.1, [22.9690781, 53.8474700], True)):
        o = _School(h)
        wall, grey = "#e9e0c8", "#8a7d72"
        x = (lambda a, b: (t1 - b, t1 - a)) if right else (lambda a, b: (a, b))
        shell(o, 0, t1, 1.4, 9.3, 8.1, 10.0, roof="#6a5048", wall=wall, over=0.3, plinth=0.9, verge_m=[0.3, 0.0] if right else [0.0, 0.3])
        a, b = x(0, 4.4) if right else (0, 4.4)
        o.body(a, b, 0, 1.5, 3.9, plinth_m=0.9)
        c, d = (2.7, 9.1) if right else (0.1, 6.3)
        o.body(c, d, 9.2, 11.5, 4.9 if right else 5.6, plinth_m=0.6)
        o.rail("front", 0.05, a + 0.05, b - 0.05, 0.0, 3.9, "#3c3735", 1.0, 0.14)
        o.rail("left" if right else "right", a + 0.05 if right else b - 0.05, 0.1, 1.4, 0.0, 3.9, "#3c3735", 1.0, 0.14)
        p, q = x(0.5, 3.4)
        o.box("front", 1.4, p, q, 0, 0.04, 3.95, 6.7, "#c9763c" if right else "#c9bfa6")
        pane(o, "front", 1.4, p + 0.4, q - 0.4, 4.0, 6.3, white, panes=3, out=0.09)
        pane(o, "front", 0, *x(1.0, 3.2), 1.7, 3.1, panes=3)
        for low in (1.7, 4.8):
            if low > 2:
                pane(o, "front", 1.4, *x(5.4, 7.2), low, low + 1.4)
        pane(o, "front", 1.4, *x(5.0, 6.0), 1.8, 3.1)
        at = sum(x(7.1, 8.1)) / 2
        leaf(o, "front", 1.4, at, 1.0, 1.0, 3.1, "#6a4634", white)
        stairs(o, "front", 1.4, at - 0.8, at + 0.8, 2.0, 1.0, 5, "#a59f95")
        o.field("front", a, b, 0.9, 1.2, grey, start=0.9)
        side, line = ("left", 0) if right else ("right", t1)
        many(o, side, line, [3.6, 7.2], 1.2, [1.8, 4.8], 1.4)
        many(o, "back", 11.5, [(c + d) / 2], 1.5, [1.8], 1.4)
        many(o, "back", 9.3, [1.4 if right else 7.6], 1.2, [1.8, 4.8], 1.4)
        stack(o, t1 / 2, 5.0, 9.5, 11.0, (0.9, 0.5), red_brick)
        add(o, way, f"{'Prawa' if right else 'Lewa'} połowa bliźniaka ze wspólnym tarasem, ul. Kopernika {number}", anchor, [[0, t1, 1.4, 9.3], [a, b, 0, 1.5], [c, d, 9.2, 11.5]],
            dict(wall=wall, roof="#6a5048", plinth=grey), f"{t1} x 7.9 m, eaves 8.1 m, ridge 10 m along the street, a front part with a terrace at 3.9 m shared with the twin, a rear part.",
            "half of a pair of cream houses on a grey-brown plinth, one long terrace with an iron rail across the middle and outer stairs to the doors. Seen: the front; the recess behind the terrace is drawn flat." + unseen, cube)

    # --- 54
    o = _School(h)
    wall, dark, stone = "#d9cbae", "#4f4a48", "#8f8a84"
    shell(o, 0, 9.0, 0, 8.1, 7.8, 8.9, roof=dark, wall=wall, over=0.25, plinth=0.6)
    o.body(2.4, 5.6, 8.0, 11.0, 3.8, plinth_m=0.5)
    for t in (0, 8.6):
        o.field("front", t, t + 0.4, 0.6, 7.5, stone, pattern="brick")
    for low in (1.6, 4.7):
        pane(o, "front", 0, 1.2, 3.4, low, low + 1.45, panes=3)
    for low in (1.0, 4.1):
        o.box("front", 0, 4.6, 8.3, 0, 0.12, low, low + 2.7, stone)
        o.box("front", 0, 4.9, 8.0, 0.11, 0.14, low, low + 2.45, "#b5a88e")
        pane(o, "front", -0.14, 5.5, 7.4, low + 0.05, low + 2.15, panes=3)
        balcony(o, "front", 0, 4.6, 8.3, 1.1, low, "#3c3735", stone)
    stairs(o, "right", 8.3, -1.1, 0.0, 1.9, 1.0, 5, "#a59f95")
    rest(o, 0, 9.0, 0, 8.1, [1.6, 4.7], back=False)
    many(o, "back", 8.1, [1.2, 7.4], 1.2, [1.6, 4.7], 1.4)
    stack(o, 4.0, 4.4, 8.6, 9.9, (0.9, 0.5), red_brick)
    add(o, 250101345, "Beżowy dom z loggiami w kamiennych ramach, ul. Kopernika 54", [22.9691107, 53.8474570], [[0, 9.0, 0, 8.1], [2.4, 5.6, 8.0, 11.0]],
        dict(wall=wall, roof=dark, plinth=stone), "9 x 8.1 m, eaves 7.8 m, top 8.9 m, a low rear part.",
        "a beige cube with grey tiled corner strips and two loggias with balconies in stone frames on the right. Seen: the front; the recesses are drawn flat." + unseen, cube)

    # --- 57
    o = _School(h)
    wall, green = "#988a7c", "#3f6a4c"
    shell(o, 0, 8.9, 1.5, 9.5, 7.9, 9.7, roof="#5a4f4a", wall=wall, over=0.3, plinth=0.8)
    o.body(4.6, 8.9, 0, 1.6, 4.4, plinth_m=0.8)
    o.body(2.4, 5.9, 9.4, 11.8, 3.4, plinth_m=0.5)
    o.rail("front", 0.05, 4.7, 8.8, 0.0, 4.4, green, 1.0, 0.14)
    for side, line in (("left", 4.65), ("right", 8.85)):
        o.rail(side, line, 0.1, 1.5, 0.0, 4.4, green, 1.0, 0.14)
    o.box("front", 1.5, 5.0, 8.5, 0, 0.05, 4.4, 7.0, white)
    pane(o, "front", 1.45, 5.5, 8.0, 4.5, 6.6, "#6a4634", panes=3)
    for low in (1.8, 4.9):
        pane(o, "front", 1.5, 1.1, 3.3, low, low + 1.4, panes=3)
    pane(o, "front", 0, 5.4, 7.8, 1.8, 3.2, panes=3)
    leaf(o, "right", 8.9, 3.0, 1.0, 0.9, 3.0, brown, white, steps=5)
    many(o, "right", 8.9, [6.8], 1.2, [1.8, 4.9], 1.4)
    many(o, "left", 0, [3.8, 7.2], 1.2, [1.8, 4.9], 1.4)
    many(o, "back", 9.5, [1.2, 7.4], 1.2, [1.8, 4.9], 1.4)
    stack(o, 3.9, 5.0, 9.3, 10.6, (0.9, 0.5), red_brick)
    add(o, 250101902, "Szarobrązowy dom z zieloną balustradą, ul. Kopernika 57", [22.9686192, 53.8476520], [[0, 8.9, 1.5, 9.5], [4.6, 8.9, 0, 1.6], [2.4, 5.9, 9.4, 11.8]],
        dict(wall=wall, roof="#5a4f4a", plinth="#6a6058"), "8.9 x 8 m, eaves 7.9 m, ridge 9.7 m, a front part with a terrace at 4.4 m, a low rear part.",
        "a grey-brown cube with a terrace behind a green iron rail on the right, a white-lined recess above it and wide windows on the left. Seen: the front; the side door is an estimate." + unseen, cube)

    # --- 58
    o = _School(h)
    wall, tile, wood = "#c5d1ad", "#75503f", "#6a4430"
    shell(o, 0, 10.1, 0.8, 9.1, 7.3, 9.5, roof=tile, wall=wall, over=0.5, plinth=0.7)
    o.body(2.9, 10.1, 0, 0.9, 3.4, plinth_m=0.7)
    o.body(1.8, 8.2, 9.0, 10.6, 3.4, plinth_m=0.5)
    o.block(2.8, 10.2, -0.3, 0.8, 7.1, 7.35, tile)
    o.box("front", 0, 2.9, 10.1, 0, 0.1, 3.3, 4.5, wood)
    for k in range(36):
        o.box("front", 0, 2.95 + 0.2 * k, 2.97 + 0.2 * k, 0.1, 0.12, 3.3, 4.5, "#4f3222")
    for t in (3.0, 6.5, 9.98):
        o.block(t - 0.08, t + 0.08, 0.0, 0.16, 4.5, 7.1, wood)
    for t in (4.8, 8.3):
        pane(o, "front", 0.8, t - 0.9, t + 0.9, 4.0, 6.2, brown, panes=3)
        pane(o, "front", 0, t - 0.8, t + 0.8, 1.5, 2.9, brown)
    pane(o, "front", 0.8, 0.8, 2.2, 4.6, 6.0, brown)
    leaf(o, "front", 0.8, 1.5, 1.0, 0.8, 2.9, wood, brown, steps=4)
    rest(o, 0, 10.1, 0.8, 9.1, [1.5, 4.6], frame=brown)
    lean(o, "right", 10.1, 2.9, 1.0, 7.0, 2.9, 2.5, "#8a8f93", over=0.1)
    for d in (1.2, 6.8):
        o.block(12.8, 12.95, d - 0.07, d + 0.07, 0, 2.5, steel)
    add(o, 250101344, "Jasnozielony dom z drewnianą loggią, ul. Kopernika 58", [22.9686413, 53.8476433], [[0, 10.1, 0.8, 9.1], [2.9, 10.1, 0, 0.9], [1.8, 8.2, 9.0, 10.6]],
        dict(wall=wall, roof=tile, plinth="#8a957a"), "10.1 x 8.3 m, eaves 7.3 m, ridge 9.5 m along the street, a loggia 0.8 m deep over the projecting ground floor, a carport on the right.",
        "a pale green two-storey house with a brown tiled roof and a boarded brown loggia along most of the upper floor. Seen: the front." + unseen, "1970s to 1990s by its shape.")

    # --- 59
    o = _School(h)
    wall, graphite = "#eeede9", "#3f4347"
    shell(o, 0, 10.5, 1.3, 10.4, 4.6, 7.2, roof=graphite, wall=wall, over=0.15, plinth=0.3, gable=graphite)
    o.body(3.8, 6.7, 0, 1.4, 4.6, plinth_m=0.3)
    o.body(7.5, 10.5, 10.3, 12.3, 4.4, plinth_m=0.3)
    o.block(7.4, 10.6, 9.6, 12.4, 4.4, 4.6, graphite)
    o.block(3.6, 6.9, -0.1, 5.4, 3.2, 7.0, graphite)
    o.block(3.5, 7.0, -0.2, 5.5, 7.0, 7.12, "#2f3336")
    for k in range(8):
        o.box("front", -0.1, 3.8 + 0.42 * k, 3.83 + 0.42 * k, 0, 0.03, 3.25, 6.9, "#565b60")
    for k in range(17):
        t = 0.4 + 0.62 * k
        if not 3.4 < t < 7.1:
            o.box("front", 1.3, t, t + 0.04, 0, 0.05, 4.4, 4.6, "#565b60")
    pane(o, "front", -0.1, 4.8, 5.7, 4.9, 5.8, "#2f3336", panes=1)
    for t in (1.9, 8.6):
        pane(o, "front", 1.3, t - 0.9, t + 0.9, 0.9, 2.8, "#2f3336", panes=2)
    pane(o, "front", 0, 4.4, 6.1, 0.9, 2.8, "#2f3336", panes=2)
    leaf(o, "left", 0, 4.0, 1.0, 0.3, 2.5, "#3f4347", "#2f3336")
    many(o, "left", 0, [7.6], 1.2, [1.0], 1.6, "#2f3336")
    many(o, "right", 10.5, [4.0, 8.0], 1.2, [1.0], 1.6, "#2f3336")
    many(o, "back", 10.4, [2.2, 5.4], 1.6, [0.8], 1.9, "#2f3336")
    add(o, 250101918, "Biało-grafitowy dom po przebudowie, ul. Kopernika 59", [22.9683407, 53.8477547], [[0, 10.5, 1.3, 10.4], [3.8, 6.7, 0, 1.4], [7.5, 10.5, 10.3, 12.3]],
        dict(wall=wall, roof=graphite, plinth="#85888b"), "10.5 x 9.1 m, eaves 4.6 m, ridge 7.2 m along the street, a box 3.3 m wide and 7 m high in the middle.",
        "a rebuilt house: white ground floor with dark windows, a graphite standing-seam roof and a tall graphite box with one small square window. Seen: the front." + unseen, "an older house by its outline, its present look is of the 2010s or 2020s.")

    # --- 60
    o = _School(h)
    wall, tile = "#e0d8c5", "#7a4a3a"
    shell(o, 0, 11.1, 0, 9.5, 4.2, 8.8, roof=tile, wall=wall)
    many(o, "front", 0, [2.2, 8.9], 1.4, [1.3], 1.5)
    leaf(o, "front", 0, 5.5, 1.1, 0.5, 2.7, brown, steps=3)
    for side, line in (("left", 0), ("right", 11.1)):
        many(o, side, line, [2.6, 6.8], 1.1, [1.3], 1.5)
        pane(o, side, line, 4.0, 5.5, 5.0, 6.4)
    many(o, "back", 9.5, [2.2, 5.5, 8.9], 1.3, [1.3], 1.5)
    for t in (3.6, 7.6):
        stack(o, t, 5.2, 8.1, 9.7, (0.9, 0.6), red_brick)
    add(o, 250101335, "Dom w głębi działki, ul. Kopernika 60", [22.9683451, 53.8477532], [[0, 11.1, 0, 9.5]],
        dict(wall=wall, roof=tile, plinth="#a59f95"), "11.1 x 9.5 m, eaves 4.2 m, ridge 8.8 m along the street, 23 m from the street.",
        "a pale house with a steep brown tiled roof and two chimneys far behind a hedge. Seen: the roof and the upper part of the walls; windows and door are estimates." + unseen, "1930s to 1980s; too far away to judge.")

    # --- 61
    o = _School(h)
    wood, rust, red = "#55463c", "#85492f", "#8a3a30"
    shell(o, 0, 8.5, 1.7, 8.2, 3.2, 6.6, kind="half_hip", roof=rust, wall=wood, skin="timber", hip_from=0.5, over=0.45)
    o.body(3.2, 5.2, 0, 1.8, 2.4, plinth_m=0.4, pattern="timber_upright")
    o.roof("gable", "perpendicular", (3.2, 5.2, 0, 3.6), 2.5, 3.5, 0.3, color=red, gable=wood, verge_m=[0.3, 0.0], pattern="timber_upright")
    o.body(3.7, 6.4, 8.1, 10.9, 2.6, plinth_m=0.4, pattern="timber")
    slope(o, 3.5, 6.6, 11.1, 7.9, 2.5, 3.5, wood, rust, floor=2.4)
    leaf(o, "front", 0, 4.2, 0.95, 0.4, 2.3, "#6a4a38", "#8a7660", steps=2)
    for k in range(10):                                                                      # carved edge of the porch gable
        t = 3.0 + 0.24 * k
        y = 2.5 + 1.0 * (1 - abs(t + 0.12 - 4.2) / 1.2)
        o.shape("front", -0.3, [(t, y), (t + 0.24, y), (t + 0.12, y - 0.2)], "#a59078", out=0.04)
    pane(o, "front", 1.7, 6.2, 7.4, 1.1, 2.6, casing="#d9d2c2", wide=0.14, transom=0.3)
    pane(o, "front", 1.7, 1.1, 2.2, 1.1, 2.6, casing="#d9d2c2", wide=0.14, transom=0.3)
    o.field("left", 1.7, 8.2, 0.4, 2.9, "#37342f")
    many(o, "right", 8.5, [3.4, 6.4], 1.0, [1.1], 1.5, casing="#d9d2c2")
    many(o, "back", 8.2, [1.8, 7.5], 1.0, [1.1], 1.4)
    stack(o, 5.2, 5.4, 5.9, 7.4, (0.8, 0.7), red_brick)
    add(o, 250101911, "Stary drewniany dom z rzeźbionym gankiem, ul. Kopernika 61", [22.9680812, 53.8478389], [[0, 8.5, 1.7, 8.2], [3.2, 5.2, 0, 1.8], [3.7, 6.4, 8.1, 10.9]],
        dict(wall=wood, roof=rust, plinth="#6a645c"), "8.5 x 6.5 m, eaves 3.2 m, ridge 6.6 m along the street, a closed porch 1.8 m forward, a rear lean-to.",
        "an old weathered dark log house on the corner with a rusty half-hipped roof, a closed porch with carved edges under a red roof and white window casings; the left side is covered with tar paper. Seen: the front and the left side; the left front window is an estimate." + unseen, log)

    # --- ul. Nowomiejska 7 and the rear half of ul. Wierzbna 9, seen together with these streets
    E2, add_n, *_ = _kit(h, "ul. Nowomiejska, Augustów")
    o = _School(h)
    wall, dark = "#d9bd92", "#4f4644"
    o.body(0, 9.4, 0, 10.1, 8.4, plinth_m=0.7)
    o.roof("gable", "perpendicular", (0, 9.4, 0, 10.1), 8.5, 11.0, 0.6, color=dark, gable=wall, verge_m=[0.5, 0.3])
    o.body(-3.8, 0.1, 5.4, 10.1, 3.9, plinth_m=0.7)
    o.block(-4.1, 0.2, 5.0, 10.2, 7.0, 7.2, "#5a4038", dark)
    o.block(-3.8, 0.0, 9.8, 10.1, 3.9, 7.0, "#8a6a52")
    for d in (5.6, 7.7, 9.7):
        o.block(-3.75, -3.55, d - 0.1, d + 0.1, 3.9, 7.0, "#c9b08a")
    o.rail("left", -3.8, 5.5, 9.9, 0.0, 3.9, "#3c3230", 1.0, 0.14)
    o.rail("front", 5.4, -3.7, 0.0, 0.0, 3.9, "#3c3230", 1.0, 0.14)
    pane(o, "left", -3.8, 6.4, 9.2, 1.2, 3.0, panes=3)
    for d in (2.6, 7.6):                                                                     # gabled dormers on both slopes
        _gablet(o, -0.1, 4.0, d - 1.2, d + 1.2, 8.0, 10.0, 11.2, wall, dark, 0.3, along=True)
        _gablet(o, 5.4, 9.5, d - 1.2, d + 1.2, 8.0, 10.0, 11.2, wall, dark, 0.3, back=True, along=True)
        pane(o, "left", -0.1, d - 0.6, d + 0.6, 8.6, 9.8, brown)
        pane(o, "right", 9.5, d - 0.6, d + 0.6, 8.6, 9.8, brown)
    many(o, "left", 0, [2.6], 1.3, [2.0, 5.2], 1.4, brown)
    pane(o, "front", 0, 1.9, 3.5, 2.0, 3.5)
    pane(o, "front", 0, 1.9, 3.5, 5.2, 6.7, brown)
    pane(o, "front", 0, 4.7, 5.4, 2.0, 3.5, panes=1)
    pane(o, "front", 0, 4.7, 5.4, 5.2, 6.7, brown, panes=1)
    pane(o, "front", 0, 4.6, 5.3, 8.3, 9.4, brown, panes=1)
    leaf(o, "right", 9.4, 5.0, 1.0, 1.5, 3.6, "#6a3a30", brown, steps=6)
    lean(o, "right", 9.4, 0.9, 4.2, 5.8, 4.3, 3.9, "#a9b5b8", over=0.0)
    pane(o, "right", 9.4, 1.6, 2.9, 2.6, 3.6, brown)
    pane(o, "right", 9.4, 4.6, 5.4, 5.4, 6.7, brown, panes=1)
    many(o, "back", 10.1, [2.4, 6.8], 1.2, [2.0, 5.2], 1.4, brown)
    stack(o, 5.9, 3.6, 10.2, 12.0, (0.7, 0.7), red_brick)
    add_n(o, 247012528, "Narożny dom z loggią, ul. Nowomiejska 7", [22.9793549, 53.8467367], [[0, 9.4, 0, 10.1], [-3.8, 0.1, 5.4, 10.1]],
          dict(wall=wall, roof=dark, plinth="#6a4a3c"), "9.4 x 10.1 m, eaves 8.5 m, ridge 11 m, the gable to ul. Nowomiejska; a wing with a roofed terrace 3.8 m towards ul. Wierzbna, roof at 7.2 m.",
          "a tall house in sand-coloured plaster with deep dark eaves, gabled dormers and a covered terrace over the shop on the side of ul. Wierzbna. Seen: both street sides and the right side (pictures of 2019 and 2024). The terrace wing lies outside the mapped outline, its depth comes from the survey. Boards are left out." + unseen,
          "1990s to 2000s by its forms.")

    E3, add_w, *_ = _kit(h, "ul. Wierzbna, Augustów")
    o = _School(h)
    pink, tile, clinker = "#cf8a7a", "#6a4036", "#a85a42"
    o.body(2.2, 9.3, 0, 8.9, 7.6, plinth_m=0.4)
    o.roof("gable", "perpendicular", (2.2, 9.3, 0, 8.9), 7.7, 10.1, 0.4, color=tile, gable=pink, verge_m=[0.0, 0.3])
    o.field("left", 0, 8.9, 0.4, 3.4, clinker, pattern="brick")
    o.body(1.7, 9.3, 8.8, 29.8, 2.9, plinth_m=0.2, pattern="brick")
    slope(o, 1.2, 9.5, 8.9, 29.9, 2.95, 3.0, clinker, tile, floor=2.8, n=1)
    tilt(o, 1.0, 9.5, 8.9, 29.95, 3.0, 3.9, clinker, tile, 2.8)
    for d in (1.6, 6.4):
        many(o, "left", 2.2, [d], 1.3, [4.4], 1.6, "#4a4e52")
    leaf(o, "left", 2.2, 6.8, 1.1, 0.2, 2.6, "#5a4038", "#4a4e52")
    for a, b in ((10.0, 12.6), (14.2, 16.4), (17.6, 20.6), (22.0, 25.0), (26.2, 28.8)):
        if a == 14.2:
            pane(o, "left", 1.7, a, b, 0.2, 2.6, "#3c3735", panes=2, transom=0.25)
        else:
            pane(o, "left", 1.7, a, b, 0.7, 2.5, "#3c3735", panes=3)
    many(o, "right", 9.3, [2.4, 6.6], 1.2, [1.3, 4.6], 1.4, "#4a4e52")
    many(o, "right", 9.3, [13, 18, 23, 27], 1.2, [1.5], 1.0, "#4a4e52")
    many(o, "back", 29.8, [5.4], 1.4, [1.2], 1.3, "#4a4e52")
    add_w(o, 247012530, "Tylna część domu z niskim pawilonem, ul. Wierzbna 9", [22.9789988, 53.8459859], [[2.2, 9.3, 0, 8.9], [1.7, 9.3, 8.8, 29.8]],
          dict(wall=pink, roof=tile, plinth=clinker), "a house part 7.1 x 8.9 m, eaves 7.7 m, ridge 10.1 m, and a row of shops 21 m long, 3 to 3.9 m high.",
          "the rear half of number 9 in the same dusty pink over a brick ground floor, and a low brick pavilion with dark shop windows under a single brown slope along the square of ul. Raginisa. Seen: the side to ul. Raginisa (September 2024), its left end from afar; the order of the windows is simplified. The large shop boards are left out on purpose." + unseen,
          "1990s to 2000s by its forms.")
    return E + E2 + E3


def _mickiewicza(h):
    """Ul. Mickiewicza: the estate of five- and four-storey blocks, two L-shaped blocks with mansard roofs, the rows of terraced houses and the houses at the market end."""
    E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt = _kit(h, "ul. Mickiewicza, Augustów")
    unseen = " Walls that no picture shows are estimates."
    white, brown, glass, dark = "#f0efeb", "#6a3a30", "#8fa3ad", "#4a3430"
    prefab = "1970s to 1980s block of prefabricated slabs by its shape."

    def tall(n):
        """Foot, height of a storey and top of a block of n storeys."""
        return (1.1, 2.82, 15.5) if n == 5 else (1.2, 2.85, 12.9)

    def walls(o, rects, n, roof="#6a6866", plinth=1.0, rim=None):
        top = tall(n)[2]
        for a, b, c, d in rects:
            o.body(a, b, c, d, top, plinth_m=plinth)
        for a, b, c, d in rects:
            o.block(a - 0.12, b + 0.12, c - 0.12, d + 0.12, top, top + 0.22, rim or roof, roof)

    def windows(o, side, line, cols, n, width=1.5, high=1.45, squares=None, frame=white):
        """Columns of windows; `squares` paints coloured fields between some of them."""
        foot, step, _ = tall(n)
        many(o, side, line, cols, width, [foot + 0.85 + step * k for k in range(n)], high, frame)
        if squares:
            for j, t in enumerate(cols[:-1]):
                gap = cols[j + 1] - t - width
                for k in range(n):
                    if (j + 2 * k) % 3 and 0.4 < gap < 3.2:
                        y = foot + 0.85 + step * k
                        o.box(side, line, t + width / 2 + 0.08, t + width / 2 + min(gap - 0.08, 1.1), 0, 0.03, y, y + high, squares)

    def stairwell(o, side, line, at, n, strip, door=brown, canopy=brown, wide=2.6, box=None):
        """The painted strip of a stairwell: half-landing windows, a canopy on thin posts and the door below."""
        foot, step, top = tall(n)
        if strip:
            o.box(side, line, at - wide / 2, at + wide / 2, 0, 0.04, 0.1, top - 0.05, strip)
        for k in range(n - 1):
            pane(o, side, line, at - 0.5, at + 0.5, foot + step * (k + 1) + 0.15, foot + step * (k + 1) + 0.95, panes=1, out=0.1)
        leaf(o, side, line, at, 1.5, 0.35, 2.4, door, "#4a3a34", steps=1)
        o.box(side, line, at - 1.6, at + 1.6, 0, 1.7, 2.65, 2.88, canopy)
        for t in (at - 1.5, at + 1.5):
            o.box(side, line, t - 0.05, t + 0.05, 1.55, 1.65, 0, 2.65, canopy)
        if box:
            o.box(side, line, at + 1.5 if box[1] > 0 else at - 1.58, at + 1.58 if box[1] > 0 else at - 1.5, 0, 1.65, 0.2, 2.6, box[0])

    def loggias(o, side, line, a, b, cells, n, rails, back, post, deep=1.2, glazed=5, low=0.0):
        """A bank of loggias standing before the wall: slabs, partitions, parapets in mixed colours, some cells glazed."""
        foot, step, top = tall(n)
        wide = (b - a) / cells
        o.box(side, line, a, b, 0, 0.03, foot - low, top - 0.1, back)
        for c in range(cells + 1):
            t = a + wide * c
            o.box(side, line, max(a, t - 0.09), min(b, t + 0.09), 0, deep, 0.2 if c in (0, cells) else foot - 0.2, top, post)
        o.box(side, line, a, b, 0, deep + 0.05, top - 0.05, top + 0.2, post)
        for k in range(n):
            y = foot + step * k - low
            o.box(side, line, a, b, 0, deep, y - 0.16, y + 0.02, "#b9b4a8")
            for c in range(cells):
                t = a + wide * c
                mid, tint = t + wide / 2, rails[(c * 2 + k * 3 + c * k) % len(rails)]
                o.box(side, line, t + 0.1, t + wide - 0.1, deep - 0.08, deep - 0.02, y + 0.1, y + 1.02, tint)
                o.box(side, line, t + 0.1, t + wide - 0.1, deep - 0.1, deep, y + 1.02, y + 1.08, "#4a4644")
                w = min(1.5, wide * 0.3)
                pane(o, side, line, mid - w - 0.1, mid - 0.05, y + 0.85, y + 2.25)
                pane(o, side, line, mid + 0.05, mid + 0.85, y + 0.1, y + 2.25, panes=1)
                if (c * 5 + k * 7) % glazed == 1:
                    o.box(side, line, t + 0.1, t + wide - 0.1, deep - 0.07, deep - 0.03, y + 1.08, y + step - 0.2, glass)
                    for j in range(5):
                        x = t + 0.1 + (wide - 0.2) * j / 4
                        o.box(side, line, x - 0.03, x + 0.03, deep - 0.08, deep - 0.01, y + 1.08, y + step - 0.2, white)

    def perches(o, side, line, a, b, n, rails, post="#b9b4a8", out=1.2):
        """A column of single balconies, each with its door and a window."""
        foot, step, _ = tall(n)
        for k in range(n):
            y = foot + step * k
            tint = rails[(k * 2 + 1) % len(rails)]
            o.box(side, line, a, b, 0, out, y - 0.16, y, post)
            o.box(side, line, a, b, out - 0.07, out - 0.02, y + 0.1, y + 1.0, tint)
            for t in (a, b - 0.05):
                o.box(side, line, t, t + 0.05, 0.02, out - 0.03, y + 0.1, y + 1.0, tint)
            m = (a + b) / 2
            pane(o, side, line, m + 0.15, m + 1.0, y + 0.05, y + 2.25, panes=1)
            pane(o, side, line, m - 1.2, m + 0.05, y + 0.85, y + 2.25)

    def vents(o, side, line, a, b, every=3.2):
        for k in range(int((b - a) / every)):
            t = a + every * (k + 0.5)
            o.box(side, line, t - 0.4, t + 0.4, 0, 0.05, 0.4, 0.8, white)
            o.box(side, line, t - 0.34, t + 0.34, 0.04, 0.07, 0.46, 0.74, "#3f4448")

    def label(o, side, line, at, number, color, squares=None, y=6.6, size=0.85):
        o.text(side, line, at, y, size, f"MICKIEWICZA {number}", color, out=0.06)
        if squares:
            t = at - 2.8
            for w in (1.5, 1.0, 0.6, 0.35):
                o.box(side, line, t, t + w, 0, 0.04, y - 1.1, y - 0.35, squares)
                t += w + 0.45

    def bank(o, side, line, long, n, rails, back, post, flip=False, accent=None):
        """The balcony side that most blocks share: three loggias, a column of balconies, one loggia at the end."""
        q = long / 32.7
        x = (lambda a, b: (long - b * q, long - a * q)) if flip else (lambda a, b: (a * q, b * q))
        loggias(o, side, line, *x(2.4, 19.0), 3, n, rails, back, post)
        loggias(o, side, line, *x(26.4, 32.5), 1, n, rails, back, post)
        perches(o, side, line, *x(20.4, 23.2), n, rails)
        windows(o, side, line, [sum(x(0.7, 1.9)) / 2, sum(x(24.2, 25.4)) / 2], n, 1.15)
        if accent:
            foot, step, _ = tall(n)
            for a, b in ((0.1, 0.6), (25.5, 26.2)):
                for k in range(n):
                    o.box(side, line, *x(a, b), 0, 0.04, foot + 0.85 + step * k, foot + 2.3 + step * k, accent)
        vents(o, side, line, 1, long - 1)

    def doors(o, side, line, long, n, strip, squares=None, canopy=brown, box=None, door=brown, start=0.0):
        """The entrance side: two stairwells, rooms between them."""
        for at in (0.27, 0.73):
            stairwell(o, side, line, start + long * at, n, strip, door, canopy, box=box)
        q = long / 32.7
        for group in ((1.6, 4.5, 6.6), (11.2, 13.5, 16.35, 19.2, 21.5), (26.1, 28.2, 31.1)):
            windows(o, side, line, [start + t * q for t in group], n, 1.45, squares=squares)
        vents(o, side, line, start + 1, start + long - 1)

    def along(way, number, name, anchor, wide, deep, n, look, measured, seen, colors, ends, accent=None, squares=None, strip=None, rails=(), post=white, back=None, canopy=brown, box=None, end_wall=None, bands=None):
        """A block along the street ("front") or at right angles to it, its loggias on the side `look`."""
        o = _School(h)
        rect = dict(front=[0, wide, 1.2, deep], back=[0, wide, 0, deep - 1.2], left=[1.2, wide, 0, deep], right=[0, wide - 1.2, 0, deep])[look]
        walls(o, [rect], n, rim=colors.get("rim"))
        colors = {k: v for k, v in colors.items() if k != "rim"}
        lines = dict(front=rect[2], back=rect[3], left=rect[0], right=rect[1])
        far = dict(front="back", back="front", left="right", right="left")[look]
        long = wide if look in ("front", "back") else deep
        bank(o, look, lines[look], long, n, rails, back or colors["wall"], post, accent=accent, flip=look in ("back", "right"))
        doors(o, far, lines[far], long, n, strip, squares, canopy, box)
        sides = ("left", "right") if look in ("front", "back") else ("front", "back")
        top = tall(n)[2]
        for side in sides:
            a, b = (rect[2], rect[3]) if side in ("left", "right") else (rect[0], rect[1])
            if end_wall:
                o.box(side, lines[side], a, b, 0, 0.02, 0.95, top, end_wall)
            if bands:
                for low, high in ((top - 1.0, top), (top - 4.1, top - 2.7), (top - 6.9, top - 5.7)):
                    o.box(side, lines[side], a, b, 0, 0.035, low, high, bands)
            if ends and side in ends[2]:
                label(o, side, lines[side], (a + b) / 2, number, ends[0], ends[1], size=0.62)
        for t in (0.3, 0.7):
            c, d = (wide * t, deep / 2) if look in ("front", "back") else (wide / 2, deep * t)
            stack(o, c, d, top, top + 0.9, (0.9, 0.6), "#a59f95")
        add(o, way, f"{name}, ul. Mickiewicza {number}", anchor, [rect], colors, measured, seen + unseen, prefab, base=0.0)

    plain = ["#6a4a44", "#8a8580", "#4f4f52", "#a59f95", "#7a5a50", "#c9c4b8"]
    five = "{} x {} m, five storeys, {} m to the edge of the flat roof."
    four = "{} x {} m, four storeys, {} m to the edge of the flat roof."
    regular = " The order of the windows is drawn regularly; colours of the loggias are a mix, not flat by flat."

    along(217424520, "3", "Biały blok", [22.9789905, 53.8394611], 9.7, 27.8, 5, "left", five.format(9.7, 27.8, 15.7),
          "a block at right angles to the street, its blank white end with the painted address in brown-red, cream entrance side to the south-east. Seen: the end, the entrance side from afar, only the edge of the balcony side." + regular,
          dict(wall="#eadfc6", roof="#6a6866", plinth="#5a3c38"), ("#8a4438", "#e0cdb8", ("front", "back")), rails=plain, post="#e9e2d2", end_wall="#f0ede4")
    along(217424467, "5", "Kremowy blok z czerwonymi akcentami", [22.9794238, 53.8392930], 32.5, 9.8, 5, "front", five.format(32.5, 9.8, 15.8),
          "a cream-yellow block along the street: a bank of three loggias, a column of single balconies and one more loggia, red strips beside the windows, the address painted on both ends. Seen: the whole front, both ends, a part of the rear with red squares and a red entrance." + regular,
          dict(wall="#ecd8a4", roof="#6a6866", plinth="#4f3a38"), ("#7a4038", "#c9625a", ("left", "right")), accent="#cf6a66", squares="#cf6a66", rails=plain, post="#e6d3a2", box=("#b5453f", 1), canopy="#8a3a36")
    along(245790527, "7", "Kremowy blok z zielonymi polami", [22.9793565, 53.8393190], 10.2, 30.1, 5, "right", five.format(10.2, 30.1, 15.7),
          "a block at right angles to the street: a cream entrance side with fields in two greens and green porches, a white balcony side, the address on the end. Seen: both long sides in parts and the end to the street." + regular,
          dict(wall="#ece2bf", roof="#6a6866", plinth="#5a4440"), ("#8a5a48", "#7fae35", ("front",)), accent=None, squares="#93c23e", rails=["#4a4644", "#8a8580", "#6a4a44", "#b5aea2"], post="#f0eee6", back="#f0eee6", box=("#6fae2c", 1), canopy="#4a4040", end_wall="#f0eee6")
    along(217424527, "9", "Biały blok z zielonym napisem", [22.9797960, 53.8391488], 9.8, 26.8, 5, "left", five.format(9.8, 26.8, 15.7),
          "a white block at right angles to the street, the address over green fields on its far end. Seen: both blank ends, the balcony side slantwise (a visitor's picture of 2020); the entrance side is an estimate." + regular,
          dict(wall="#ece8dc", roof="#6a6866", plinth="#4a3f3c"), ("#3f4040", "#86b84a", ("back",)), accent="#a9c77a", squares="#a9c77a", rails=plain, post="#e6e2d6")
    along(217424455, "11", "Kremowy blok z zielonymi słupkami", [22.9800541, 53.8390483], 32.8, 9.9, 5, "front", five.format(32.8, 9.9, 15.6),
          "a cream-yellow block along the street with green posts and strips and dark red-brown parapets, the address painted on both ends. Seen: the whole front, the north-west end, a corner of the rear with green squares." + regular,
          dict(wall="#ecdca8", roof="#6a6866", plinth="#4a4240"), ("#5a4038", "#4f8a3f", ("left", "right")), accent="#4f8a3f", squares="#5f9a4c", rails=["#6a3234", "#6a3234", "#744040", "#6a3234", "#c9c4b8"], post="#5f8a4c", back="#ecdca8")
    along(217424475, "13", "Jasny blok z pomarańczowymi polami", [22.9802312, 53.8389808], 9.9, 30.5, 5, "right", five.format(9.9, 30.5, 15.8),
          "a pale block at right angles to the street with orange fields between the windows of the entrance side and the address over orange fields on the end. Seen: the entrance side and the end to the street; the balcony side from afar." + regular,
          dict(wall="#e2ddcf", roof="#6a6866", plinth="#4f4442"), ("#c98a5a", "#e9a860", ("front", "back")), accent="#e9a860", squares="#eba55c", rails=plain, post="#e2ddcf")
    along(217424542, "15", "Jasny blok przy zakręcie ulicy", [22.9805181, 53.8388671], 32.7, 9.7, 5, "front", five.format(32.7, 9.7, 15.7),
          "a pale grey-cream block at the bend of the street with peach strips beside its loggias, the address painted on the end. Seen: the whole front slantwise and the left end." + regular,
          dict(wall="#e6e1d6", roof="#6a6866", plinth="#4f4846"), ("#7a5048", "#dcae8a", ("left", "right")), accent="#dcae8a", squares="#dcae8a", rails=["#4a4644", "#c9c4b8", "#8a8580", "#e0dcd2", "#55504e"], post="#dcc7ae")
    along(245272578, "6", "Beżowy blok z zielonymi klatkami", [22.9793020, 53.8393401], 32.9, 10.5, 4, "back", four.format(32.9, 10.5, 13.0),
          "a four-storey block along the street, beige-pink plaster with green stairwells and a green band under the roof, dark red plinth, brown canopies. Seen: the whole entrance front; the balcony side is an estimate." + regular,
          dict(wall="#d9cab8", roof="#6a6866", plinth="#4f3030", rim="#4c9a5c"), ("#4a4240", None, ("left",)), strip="#4c9a5c", rails=["#4a7a5a", "#8a8580", "#6a4a44"], post="#cfdcc8", bands="#5fa56a")
    along(217424443, "8", "Blok w zielone pasy", [22.9794011, 53.8393018], 10.9, 32.7, 4, "left", four.format(10.9, 32.7, 12.7),
          "a four-storey block at right angles to the street, balconies to the south-east. Seen: the balcony side from afar between trees; ends and entrance side are drawn like its twin, number 10." + regular,
          dict(wall="#e2d8c8", roof="#6a6866", plinth="#4f3030", rim="#4c9a5c"), ("#4a4240", None, ("front",)), strip="#4c9a5c", rails=["#c9c4b8", "#6a4a44", "#8a8580"], post="#d9d2c2", bands="#5fa56a")
    along(217424500, "10", "Blok z zielonymi klatkami", [22.9796258, 53.8392149], 10.2, 30.8, 4, "left", four.format(10.2, 30.8, 12.7),
          "a four-storey block at right angles to the street: green and cream bands on its end, pinkish white entrance side with green stairwells, balconies to the south-east. Seen: the end, the entrance side and the edge of the balconies." + regular,
          dict(wall="#e4d9cc", roof="#6a6866", plinth="#4f3030", rim="#4c9a5c"), ("#4a4240", None, ("front",)), strip="#4c9a5c", rails=["#6a8a5a", "#c9c4b8", "#8a5a4c"], post="#8ab58a", bands="#5fa56a")

    # --- 4: two halves, the right one 2 m back
    o = _School(h)
    mint, wall, n = "#a9d3bd", "#e9e5da", 5
    walls(o, [[0, 32.7, 0, 10.1], [32.6, 49.2, 2.0, 11.8]], n, rim=mint)
    for side, line, a, b in (("front", 0, 0, 32.7), ("front", 2.0, 32.7, 49.2)):
        o.box(side, line, a, b, 0, 0.03, 14.6, 15.5, mint)
    for at, line in ((7.4, 0), (24.4, 0), (41.0, 2.0)):
        stairwell(o, "front", line, at, n, mint)
    windows(o, "front", 0, [1.7, 4.4, 10.5, 13.2, 16.2, 19.0, 21.5, 27.6, 30.8], n, 1.35)
    windows(o, "front", 2.0, [34.1, 36.1, 38.4, 43.6, 46.2, 48.2], n, 1.3)
    vents(o, "front", 0, 1, 32)
    vents(o, "front", 2.0, 33.5, 48.5)
    loggias(o, "back", 10.1, 2.0, 13.4, 2, n, plain, wall, "#dfe6dc")
    loggias(o, "back", 10.1, 17.0, 30.4, 2, n, plain, wall, "#dfe6dc")
    loggias(o, "back", 11.8, 35.0, 46.6, 2, n, plain, wall, "#dfe6dc")
    windows(o, "back", 10.1, [1.0, 15.2, 31.5], n, 1.2)
    windows(o, "back", 11.8, [33.8, 47.9], n, 1.1)
    label(o, "left", 0, 5.0, "4", "#4a5a50", size=0.6)
    add(o, 245272695, "Miętowo-biały blok, ul. Mickiewicza 4", [22.9786811, 53.8395818], [[0, 32.7, 0, 10.1], [32.6, 49.2, 2.0, 11.8]],
        dict(wall=wall, roof="#6a6866", plinth="#6a3c38"), "49.2 m long in two halves 2 m apart in depth, five storeys, 15.6 m to the edge of the flat roof.",
        "a white block with mint stairwells and a mint band under the roof, dark red plinth and brown-red canopies. Seen: the right two thirds of the front; a maple hides the left third. The rear with loggias is an estimate. The address on the left end is an estimate as well." + unseen, prefab, base=0.0)

    # --- 4A, 2A
    o = _School(h)
    sage, pale, n = "#8fb596", "#c5cdb8", 4
    walls(o, [[0.6, 11.8, 0, 59.3]], n, rim=sage)
    for k, at in enumerate((7.75, 22.7, 37.7, 52.1)):
        o.box("right", 11.8, at - 2.2, at + 2.2, 0, 0.04, 1.0, 12.8, pale)
        for j in range(3):
            pane(o, "right", 11.8, at - 0.55, at + 0.55, 4.4 + 2.85 * j, 5.5 + 2.85 * j, panes=1, out=0.1)
        o.body(11.7, 14.5, at - 1.75, at + 1.75, 2.5, plinth_m=0.2)
        o.roof("gable", "parallel", (11.7, 14.5, at - 1.75, at + 1.75), 2.6, 3.6, 0.3, color="#4f4a50", gable=sage, verge_m=[0.0, 0.3])
        leaf(o, "right", 14.5, at, 1.5, 0.2, 2.2, "#4f7a5a", white)
        for t in (at - 1.2, at + 1.2):
            pane(o, "right", 14.5, t - 0.3, t + 0.3, 0.8, 2.1)
    for group in ((1.6, 4.0), (11.6, 14.4, 16.2, 18.8), (26.6, 29.4, 31.4, 34.0), (41.6, 44.2, 46.2, 48.6), (55.8, 58.0)):
        windows(o, "right", 11.8, list(group), n, 1.45)
        for t in group[::2]:
            o.box("right", 11.8, t + 0.9, t + 1.7, 0, 0.03, 1.2, 12.6, pale)
    for a, b, cells in ((3.7, 12.1, 2), (18.7, 27.2, 2), (33.7, 42.2, 2), (48.2, 56.3, 2)):
        loggias(o, "left", 0.6, a, b, cells, n, ["#3f9a6a", "#8ab58a", "#3f9a6a", "#b5c2a9", "#7a5a44"], "#c9d8b5", "#9fbf98", deep=1.3)
    windows(o, "left", 0.6, [2.0, 14.0, 16.8, 29.0, 31.8, 44.0, 46.6, 58.0], n, 1.1)
    many(o, "front", 0, [4.0, 8.4], 1.1, [2.05 + 2.85 * k for k in range(n)], 1.45)
    add(o, 217424490, "Zielony blok z gankami, ul. Mickiewicza 4A", [22.9788730, 53.8395072], [[0.6, 11.8, 0, 59.3]] + [[11.7, 14.5, at - 1.75, at + 1.75] for at in (7.75, 22.7, 37.7, 52.1)],
        dict(wall=sage, roof="#6a6866", plinth="#7a7a72"), "11.2 x 59.3 m, four storeys, 13 m to the roof edge (13.8 m in the survey with its parapets), four porches 3.3 m high.",
        "a long sage-green block with paler strips, gabled entrance porches on the north-west and banks of loggias with green rails on the south-east. Seen: both long sides (pictures of 2019 and 2023); the end to the street is an estimate. The stepped edge of the loggias is straightened." + unseen, "1980s to 1990s by its porches and rails.", base=0.0)

    o = _School(h)
    green, yellow, mid = "#5f9a68", "#d9d284", "#8ab58c"
    wings = [[0, 30.5, 12.2, 23.4], [30.4, 61.1, 19.3, 30.5], [62.4, 73.0, 0, 25.5], [61.0, 62.5, 19.3, 25.5]]
    walls(o, wings, n, rim=green)
    porches = [("front", 12.2, 7.7), ("front", 12.2, 22.8), ("front", 19.3, 38.0), ("front", 19.3, 53.1), ("left", 62.4, 6.0)]
    for side, line, at in porches:
        rect = [at - 1.7, at + 1.7, line - 2.7, line + 0.1] if side == "front" else [line - 3.2, line + 0.1, at - 1.7, at + 1.7]
        o.body(*rect, 2.5, plinth_m=0.2)
        o.roof("gable", "perpendicular" if side == "front" else "parallel", tuple(rect), 2.6, 3.7, 0.3, color="#5a4a44", gable=mid, verge_m=[0.3, 0.0])
        out = rect[2] if side == "front" else rect[0]
        leaf(o, side, out, at, 1.5, 0.2, 2.2, "#6a4a3a", white)
        o.box(side, line, at - 2.0, at + 2.0, 0, 0.05, 3.8, 12.8, mid)
        for j in range(3):
            pane(o, side, line, at - 0.5, at + 0.5, 4.5 + 2.85 * j, 5.5 + 2.85 * j, panes=1, out=0.11)
    for side, line, cols in (("front", 12.2, (2.0, 4.6, 11.0, 13.6, 16.4, 19.2, 26.2, 28.8)), ("front", 19.3, (32.2, 34.8, 41.4, 44.2, 47.0, 49.8, 56.6, 59.2)), ("left", 62.4, (1.8, 10.4, 13.2, 16.4))):
        windows(o, side, line, list(cols), n, 1.45)
        for t in cols[1::2]:
            o.box(side, line, t + 0.8, t + 1.7, 0, 0.03, 1.2, 12.7, yellow)
    for side, line, a, b, cells in (("back", 23.4, 3.3, 12.2, 2), ("back", 23.4, 19.0, 27.0, 2), ("back", 30.5, 33.7, 42.6, 2), ("back", 30.5, 49.8, 56.9, 2), ("right", 73.0, 2.6, 9.4, 2), ("right", 73.0, 13.4, 20.0, 2)):
        loggias(o, side, line, a, b, cells, n, ["#4a4c50", "#6a6a6a", "#3f7a52", "#4a4c50"], "#e2dc9c", yellow, deep=1.0)
    for side, line, cols in (("back", 23.4, (1.6, 14.0, 17.2)), ("back", 30.5, (44.4, 47.6, 59.0)), ("right", 73.0, (1.2, 11.4, 22.4))):
        windows(o, side, line, list(cols), n, 1.2)
        for t in cols:
            o.box(side, line, t + 0.8, t + 1.5, 0, 0.03, 1.2, 12.7, green)
    for t in (65.0, 70.0):
        o.box("front", 0, t - 0.9, t + 0.9, 0, 0.03, 1.2, 12.8, green)
    o.box("front", 0, 62.4, 73.0, 0, 0.025, 1.2, 12.0, yellow)
    add(o, 245272705, "Zielono-żółty blok w kształcie litery U, ul. Mickiewicza 2A", [22.9783434, 53.8397122], wings + [[at - 1.7, at + 1.7, line - 2.7, line + 0.1] if side == "front" else [line - 3.2, line + 0.1, at - 1.7, at + 1.7] for side, line, at in porches],
        dict(wall=green, roof="#6a6866", plinth="#6a6a62"), "three wings 30.5, 30.7 and 25.5 m long and about 11 m deep, four storeys, 13 m to the roof edge (13.5 m in the survey).",
        "a large block in greens and yellow around a courtyard, gabled brown-roofed porches on the court side, loggias on the outer side. Seen: the court side and the west corner on visitors' pictures of 2019; the rhythm of the windows is simplified, the two middle wings' outer side is drawn after the visible corner." + unseen, "1980s to 1990s by its porches and forms.", base=0.0)

    # --- 12
    o = _School(h)
    wall, stripe, n = "#e4d8ae", "#f2f0e8", 5
    walls(o, [[1.9, 10.7, 0, 29.3], [1.2, 10.1, 29.2, 60.0]], n)
    o.body(10.6, 12.9, 13.1, 29.5, 15.5, plinth_m=1.0)
    o.block(10.6, 13.0, 13.0, 29.6, 15.5, 15.72, "#6a6866")
    o.box("front", 0, 1.9, 10.7, 0, 0.03, 1.0, 15.4, stripe)
    for low, high in ((14.0, 15.0), (11.2, 12.8)):
        o.box("front", 0, 1.9, 10.7, 0, 0.05, low, high, "#d5cba8")
    label(o, "front", 0, 6.3, "12", "#a5453c", y=7.6, size=0.52)
    loggias(o, "left", 1.9, 2.0, 12.6, 2, n, ["#c9c4b8", "#8a4a40", "#4f4f52", "#8a8580"], "#f0eee6", "#d9cfae")
    loggias(o, "left", 1.9, 18.0, 28.0, 2, n, ["#c9c4b8", "#8a4a40", "#4f4f52", "#8a8580"], "#f0eee6", "#d9cfae")
    loggias(o, "left", 1.2, 32.0, 42.5, 2, n, plain, "#f0eee6", "#d9cfae")
    loggias(o, "left", 1.2, 48.0, 58.4, 2, n, plain, "#f0eee6", "#d9cfae")
    windows(o, "left", 1.9, [1.0, 14.2, 16.5], n, 1.2)
    windows(o, "left", 1.2, [30.6, 44.2, 46.5], n, 1.2)
    for at, line in ((7.0, 10.7), (21.3, 12.9), (37.5, 10.1), (52.0, 10.1)):
        stairwell(o, "right", line, at, n, None)
    for line, cols in ((10.7, (1.6, 4.4, 10.0, 12.0)), (12.9, (14.6, 16.6, 18.8, 24.0, 26.2, 28.2)), (10.1, (31.2, 33.0, 35.0, 40.2, 42.6, 45.0, 47.2, 49.4, 54.6, 56.8, 58.8))):
        windows(o, "right", line, list(cols), n, 1.3)
    add(o, 217424458, "Długi kremowy blok, ul. Mickiewicza 12", [22.9796132, 53.8380082], [[1.9, 10.7, 0, 29.3], [1.2, 10.1, 29.2, 60.0], [10.6, 12.9, 13.1, 29.5]],
        dict(wall=wall, roof="#6a6866", plinth="#5a4a44"), "60 m long, about 10 m deep with one stretch 2.3 m forward, five storeys, 15.6 m to the edge of the flat roof.",
        "a long cream block at right angles to the street, its white end banded in beige with the address in red. Seen: the end, the balcony side near the street between trees, the entrance side from the car park in parts." + regular + unseen, prefab, base=0.0)

    # --- 14
    o = _School(h)
    wall, post, olive, n = "#f0eee6", "#a5b57a", "#9aab6a", 5
    walls(o, [[0, 30.8, 3.4, 13.2], [30.7, 46.6, 1.2, 10.8]], n, rim=olive)
    rails = ["#e6e2d8", "#8a8580", "#55504e", "#c9b98a", "#6a4a44", "#c9c4b8"]
    loggias(o, "front", 3.4, 0.2, 16.4, 3, n, rails, "#ecdcae", post)
    perches(o, "front", 3.4, 17.6, 20.4, n, rails)
    windows(o, "front", 3.4, [22.4], n, 1.2)
    loggias(o, "front", 3.4, 23.8, 29.6, 1, n, rails, "#ecdcae", post)
    windows(o, "front", 1.2, [32.6], n, 1.4)
    loggias(o, "front", 1.2, 34.6, 45.6, 2, n, rails, "#ecdcae", post)
    for at, line in ((8.0, 13.2), (23.2, 13.2), (38.6, 10.8)):
        stairwell(o, "back", line, at, n, "#4a8a52")
    windows(o, "back", 13.2, [1.6, 3.6, 5.8, 10.4, 12.8, 15.6, 18.2, 20.6, 25.8, 28.0, 29.8], n, 1.35)
    windows(o, "back", 10.8, [32.4, 34.4, 36.4, 41.0, 43.2, 45.2], n, 1.3)
    o.box("left", 0, 3.4, 13.2, 0, 0.03, 1.0, 15.4, "#d9dcb8")
    for low, high in ((13.6, 14.8), (10.4, 11.8)):
        o.box("left", 0, 3.4, 13.2, 0, 0.045, low, high, "#5f9a62")
    label(o, "left", 0, 8.3, "14", "#4a4240", size=0.6)
    vents(o, "front", 3.4, 1, 30)
    add(o, 217424536, "Biały blok z zielonymi słupkami, ul. Mickiewicza 14", [22.9800396, 53.8384155], [[0, 30.8, 3.4, 13.2], [30.7, 46.6, 1.2, 10.8]],
        dict(wall=wall, roof="#6a6866", plinth="#7a5a50"), "46.6 m long in two halves 2.2 m apart in depth, five storeys, 15.8 m to the edge of the flat roof.",
        "a white block along the street with olive-green posts around warm yellow loggias; the rear is cream with dark green stairwells. Seen: the whole front, the rear near the car park, the left end from afar." + regular + unseen, prefab, base=0.0)

    # --- 17, 19, 23, 25: short blocks of one stairwell, balconies on both long sides
    def point(way, number, name, anchor, wide, deep, seen, wall, accent, side_wall, text, post, rails, strip=None, squares=None, entry="back", tinted=False):
        n = 5
        o = _School(h)
        a, b = (1.2, deep - 1.2)
        walls(o, [[0, wide, a, b]], n)
        for side, line, flip in (("front", a, False), ("back", b, True)):
            x = (lambda p, q: (wide - q, wide - p)) if flip else (lambda p, q: (p, q))
            q = wide / 17.0
            loggias(o, side, line, *x(0.1 * q, 5.6 * q), 1, n, rails, accent if tinted else wall, post)
            perches(o, side, line, *x(wide - 3.2, wide - 0.3), n, rails)
            if side == entry:
                stairwell(o, side, line, sum(x(8.6 * q, 10.2 * q)) / 2, n, strip, wide=2.3)
                windows(o, side, line, [sum(x(6.1 * q, 7.6 * q)) / 2, sum(x(11.2 * q, 12.6 * q)) / 2], n, 1.2)
            else:
                windows(o, side, line, [sum(x(p * q, p * q + 1)) / 2 for p in (6.3, 8.7, 11.2)], n, 1.2)
        for side, line in (("left", 0), ("right", wide)):
            mid = (a + b) / 2
            o.box(side, line, a, b, 0, 0.02, 1.0, 15.4, side_wall)
            windows(o, side, line, [mid + (1.6 if side == "left" else -1.6)], n, 1.0, 1.3)
            if squares:
                for k, (t, y) in enumerate(((-2.4, 12.8), (-1.0, 12.8), (0.2, 12.8), (2.6, 9.9), (2.6, 3.6), (0.4, 2.2), (2.6, 2.2))):
                    o.box(side, line, mid + t - 0.55, mid + t + 0.55, 0, 0.035, y, y + 1.3, squares)
            label(o, side, line, mid, number, text, y=5.6, size=0.6)
        stack(o, wide / 2, deep / 2, 15.5, 16.4, (1.2, 0.8), "#a59f95")
        add(o, way, f"{name}, ul. Mickiewicza {number}", anchor, [[0, wide, a, b]], dict(wall=wall, roof="#6a6866", plinth="#5a4a46"), five.format(wide, deep, 15.7), seen + regular + unseen, prefab, base=0.0)

    point(217424535, "17", "Beżowy punktowiec", [22.9803296, 53.8386921], 16.6, 13.4, "a short tan block with a column of windows and the address on its end. Seen: the south-west end and the balcony edges from afar.",
          "#d9cda9", "#8fa86a", "#d2c39c", "#8a4438", "#b5bd8a", plain)
    point(217424482, "19", "Biały punktowiec z żółtymi polami", [22.9801816, 53.8385513], 16.9, 12.9, "a short white block with peach and yellow fields on its ends, the address in dark red. Seen: both ends, the front slantwise behind trees.",
          "#ebe9e2", "#ecd08a", "#f0eeea", "#8a3038", "#ecd6a2", ["#4a4c52", "#55504e", "#4a4c52", "#6a4a44"], squares="#ecc88a", tinted=True)
    point(217424463, "23", "Beżowo-zielony punktowiec", [22.9795552, 53.8379529], 19.2, 12.9, "a short beige block with a pale green stairwell strip, an entrance under a brown canopy and balconies in many shapes. Seen: the whole entrance side, parts of the front between trees.",
          "#e0d0b2", "#e0d0b2", "#e4ddc8", "#4a4038", "#c9cf9a", plain, strip="#cfd59a")
    point(217424444, "25", "Biały punktowiec w zielone pasy", [22.9794004, 53.8378039], 19.1, 12.6, "a short white block, its ends with upright pale green fields and the address in black. Seen: both ends and the balcony edges.",
          "#eceae0", "#d3d99c", "#efede4", "#3a3836", "#d9dcb8", ["#6a3a34", "#4a4644", "#8a8580", "#7a5a50"], strip="#cfd59a")

    # --- 21 with its shop pavilion
    o = _School(h)
    wall, olive, sheet, n = "#b9a484", "#8a8f5f", "#5a4244", 5
    walls(o, [[7.3, 26.5, 11.2, 23.5]], n)
    o.body(8.6, 25.2, 0, 11.3, 3.7, plinth_m=0.3)
    o.body(0, 8.7, 4.2, 18.2, 3.7, plinth_m=0.3)
    o.block(8.4, 25.4, -0.2, 11.3, 3.7, 4.0, "#7d7a76")
    o.block(-0.2, 8.7, 4.0, 18.4, 3.7, 4.0, "#7d7a76")
    for side, line, a, b in (("front", 0, 8.3, 25.5), ("left", 8.6, -0.3, 4.0), ("front", 4.2, -0.3, 8.6), ("left", 0, 3.9, 18.4), ("right", 25.2, -0.3, 10.0)):
        for k in range(5):                                                                   # the steep metal edge of the pavilion
            o.box(side, line, a, b, 0, 0.9 - 0.16 * k, 2.95 + 0.27 * k, 3.24 + 0.27 * k, sheet)
    for a, b in ((10.0, 13.2), (14.6, 17.8), (19.2, 23.6)):
        pane(o, "front", 0, a, b, 0.5, 2.6, "#4a4644", panes=3)
    pane(o, "front", 4.2, 4.8, 7.8, 0.5, 2.6, "#4a4644", panes=3)
    leaf(o, "front", 4.2, 2.6, 1.6, 0.15, 2.5, "#4a555b", "#4a4644")
    for d in (6.4, 10.4, 14.6):
        pane(o, "left", 0, d - 1.4, d + 1.4, 0.6, 2.6, "#4a4644", panes=3)
    foot, step, _ = tall(n)
    loggias(o, "left", 7.3, 11.6, 16.6, 1, n, plain, "#c9b592", olive, deep=1.0)
    windows(o, "left", 7.3, [18.6, 21.4], n, 1.3)
    windows(o, "right", 26.5, [13.6, 17.4, 21.0], n, 1.2)
    windows(o, "front", 11.2, [9.4, 12.0, 14.8, 18.4, 21.2, 24.4], n, 1.35)
    o.box("front", 11.2, 15.8, 17.4, 0, 0.03, 4.0, 15.4, olive)
    loggias(o, "back", 23.5, 8.0, 13.6, 1, n, plain, "#c9b592", olive)
    perches(o, "back", 23.5, 23.0, 25.9, n, plain)
    stairwell(o, "back", 23.5, 18.0, n, olive)
    windows(o, "back", 23.5, [15.0, 20.8], n, 1.2)
    add(o, 1085382099, "Oliwkowy blok z pawilonem sklepowym, ul. Mickiewicza 21", [22.9798100, 53.8381960], [[7.3, 26.5, 11.2, 23.5], [8.6, 25.2, 0, 11.3], [0, 8.7, 4.2, 18.2]],
        dict(wall=wall, roof="#6a6866", plinth="#6a5a4c"), "a block 19.2 x 12.3 m, 15.8 m high, behind shops 4 m high on two sides.",
        "a tan and olive block standing in a low pavilion with a steep dark metal edge. Seen: the corner with the pavilion and the north-west side of the block; the rear is an estimate. Shop signs are left out on purpose." + regular + unseen, "the block 1970s to 1980s; the pavilion's metal edge looks later.", base=0.0)

    # --- 7A and 13A: L-shaped blocks, the top storey in a steep metal roof
    def mansard(way, number, anchor, wings, seen, balcony_sides, door_sides, ends, roof_of, tone, sheet):
        o = _School(h)
        eave, knee = 10.2, 13.2
        for rect in wings:
            o.body(*rect, eave, plinth_m=1.1)
        for (a, b, c, d), axis in zip(wings, roof_of):
            n = 10
            for k in range(n):                                                               # steep lower slope along both long sides
                s, y0, y1 = 1.5 * k / n, eave + (knee - eave) * k / n, eave + (knee - eave) * (k + 1) / n
                o.block(*((a - 0.3 + s, b + 0.3 - s, c, d) if axis == "d" else (a, b, c - 0.3 + s, d + 0.3 - s)), y0, y1, sheet, sheet)
            o.block(*((a + 1.2, b - 1.2, c + 0.02, d - 0.02) if axis == "d" else (a + 0.02, b - 0.02, c + 1.2, d - 1.2)), knee, knee + 0.5, sheet, sheet)
            for side, line in ((("front", c), ("back", d)) if axis == "d" else (("left", a), ("right", b))):
                p, q = (a, b) if axis == "d" else (c, d)
                for k in range(n):                                                           # plastered gable wall
                    s = 1.5 * k / n + 0.25
                    o.box(side, line, p + s, q - s, -0.2, 0.02, eave + (knee - eave) * k / n, eave + (knee - eave) * (k + 1) / n, tone)
        for side, line, a, b, cells in balcony_sides:
            wide = (b - a) / cells
            for c in range(cells):
                t = a + wide * c
                for k in range(4):
                    y = 1.35 + 2.85 * k
                    o.box(side, line, t + 0.3, t + wide - 0.3, 0, 0.03, y, min(y + 2.6, eave), "#e6c67a")
                    o.box(side, line, t + 0.2, t + wide - 0.2, 0, 1.3, y - 0.18, y, "#c9c4b8")
                    o.box(side, line, t + 0.3, t + wide - 0.3, 1.2, 1.26, y + 0.1, y + 1.0, ("#4a3a36", "#5a4a44", "#8a3a30")[(c + k) % 3])
                    if k < 3:
                        pane(o, side, line, t + wide * 0.3, t + wide * 0.7, y + 0.05, y + 2.2, brown, panes=3)
                    else:
                        o.box(side, line, t + 0.5, t + wide - 0.5, -1.4, 0.15, eave, eave + 2.5, tone)
                        o.box(side, line, t + 0.3, t + wide - 0.3, -1.6, 0.3, eave + 2.5, eave + 2.65, sheet)
                        pane(o, side, line if side in ("front", "left") else line, t + wide * 0.3, t + wide * 0.7, eave + 0.15, eave + 2.2, brown, panes=3, out=0.2)
                for x in (t + 0.2, t + wide - 0.35):
                    o.box(side, line, x, x + 0.15, 0, 1.3, 0.1, eave + 0.1, white)
            for t in [a - 1.3] if a > 2 else []:
                many(o, side, line, [t], 1.4, [2.2, 5.05, 7.9], 1.45, brown)
        for side, line, at, cols in door_sides:
            leaf(o, side, line, at, 1.5, 0.3, 2.4, "#6a4a3a", white, steps=2)
            o.box(side, line, at - 1.6, at + 1.6, 0, 1.8, 2.6, 2.85, sheet)
            for k in range(3):
                pane(o, side, line, at - 0.5, at + 0.5, 3.9 + 2.85 * k, 4.8 + 2.85 * k, brown, panes=1)
            o.box(side, line, at - 1.0, at + 1.0, 0, 0.03, 2.9, 10.1, "#e6c15a")
            many(o, side, line, cols, 1.35, [2.2, 5.05, 7.9], 1.45, brown)
            for t in cols[::2]:
                o.box(side, line, t - 0.9, t + 0.9, -1.4, 0.1, eave, eave + 2.0, tone)
                o.box(side, line, t - 1.1, t + 1.1, -1.5, 0.25, eave + 2.0, eave + 2.15, sheet)
                pane(o, side, line, t - 0.6, t + 0.6, eave + 0.4, eave + 1.75, brown, out=0.16)
        for side, line, cols in ends:
            many(o, side, line, cols, 1.2, [2.2, 5.05, 7.9], 1.45, brown)
            many(o, side, line, cols, 1.1, [10.9], 1.3, brown)
        add(o, way, f"Blok z wysokim dachem mansardowym, ul. Mickiewicza {number}", anchor, wings, dict(wall=tone, roof=sheet, plinth="#a5473a"),
            "an L-shaped block, wings about 10 to 11 m deep, edge of the wall about 10.2 m, flat top of the roof 13.7 m.", seen + unseen, "1990s by its mansard roof and porches.", base=0.0)

    mansard(245790526, "7A", [22.9794329, 53.8392895], [[0, 11.3, 0, 13.0], [7.7, 22.1, 12.4, 22.3], [12.6, 22.1, 22.2, 24.7]],
            "a white block whose top storey stands in a steep brown metal roof, narrow brown windows in pairs on the end, red plinth, yellow stairwell and a porch. Seen: one end and the edge of the entrance side on a visitor's picture of 2020; balconies are drawn after its sister, number 13A.",
            [("right", 11.3, 0.6, 12.0, 2), ("back", 24.7, 12.9, 21.8, 2)], [("left", 0, 6.4, [1.8, 4.0, 9.0, 11.4]), ("front", 12.4, 17.0, [13.2, 20.0])], [("front", 0, [3.8, 7.4]), ("right", 22.1, [15.0, 19.0])], ["d", "t", "t"], "#e9e6dd", "#6a4a44")
    mansard(245790528, "13A", [22.9801769, 53.8390015], [[27.1, 36.7, 0, 24.1], [0, 27.2, 19.8, 29.8]],
            "a pale grey block whose top storey stands in a steep brown metal roof with glazed dormers, brown windows, deep balconies with yellow walls behind them. Seen: the south-east balcony side and its end; the wing at the back is drawn after it.",
            [("right", 36.7, 3.6, 12.6, 2), ("right", 36.7, 16.0, 23.8, 2), ("back", 29.8, 3.0, 12.0, 2), ("back", 29.8, 15.4, 24.4, 2)], [("left", 27.1, 9.0, [2.0, 5.4, 12.6, 16.6]), ("front", 19.8, 12.0, [2.4, 6.4, 17.0, 22.4])], [("front", 0, [29.6, 34.0]), ("left", 0, [22.4, 26.8])], ["d", "t"], "#e2dfd8", "#6a453c")

    # --- 1A and 1B
    o = _School(h)
    mint, tile = "#bfd0c2", "#6f4c40"
    o.body(3.0, 9.5, 0, 11.4, 8.4, plinth_m=0.3)
    o.roof("gable", "perpendicular", (3.0, 9.5, 0, 11.4), 8.5, 10.4, 0.35, color=tile, gable=mint, verge_m=0.35)
    o.body(0, 3.1, 4.5, 10.6, 7.6, plinth_m=0.3)
    o.body(0, 3.1, 1.5, 4.6, 3.2, plinth_m=0.3)
    slope(o, -0.2, 3.1, 1.1, 6.0, 7.4, 9.7, mint, tile, floor=7.2)
    slope(o, -0.2, 3.1, 10.9, 6.0, 7.4, 9.7, mint, tile, floor=7.2)
    o.block(0, 0.25, 1.5, 4.6, 3.2, 7.4, mint)
    o.box("front", 1.5, 0, 3.0, -0.1, 0.0, 3.2, 4.2, "#6a4234")
    for k in range(4):
        o.box("front", 1.5, 0, 3.0, 0, 0.02, 3.3 + 0.24 * k, 3.33 + 0.24 * k, "#4a2c22")
    pane(o, "front", 4.5, 0.8, 2.2, 3.3, 5.4)
    pane(o, "front", 1.5, 0.9, 2.1, 0.3, 2.5)
    for t in (4.7, 7.6):
        pane(o, "front", 0, t - 0.75, t + 0.75, 1.1, 2.7)
        pane(o, "front", 0, t - 0.75, t + 0.75, 4.4, 6.0)
    for t, rise in ((5.4, 1), (6.9, -1)):                                                    # attic windows cut by the slope
        for k in range(6):
            a = t - 0.6 + 0.2 * k
            top = 8.6 + (0.9 * (k + 0.5) / 6 if rise > 0 else 0.9 * (5.5 - k) / 6)
            o.box("front", 0, a, a + 0.2, 0, 0.06, 7.2, top, white)
            o.box("front", 0, a + (0.06 if k == 0 else 0), a + 0.2 - (0.06 if k == 5 else 0), 0.05, 0.08, 7.28, top - 0.1, "#4a555b")
    for t in (3.15, 9.4):
        o.box("front", 0, t - 0.05, t + 0.05, 0.02, 0.12, 0, 8.3, brown)
    many(o, "left", 0, [8.0], 1.2, [1.1, 4.3], 1.4)
    many(o, "back", 11.4, [4.8, 7.8], 1.4, [1.1, 4.3], 1.4)
    add(o, 245796617, "Miętowy dom szczytem do ulicy, ul. Mickiewicza 1A", [22.9764037, 53.8404536], [[3.0, 9.5, 0, 11.4], [0, 3.1, 4.5, 10.6], [0, 3.1, 1.5, 4.6]],
        dict(wall=mint, roof=tile, plinth="#8a9a8c"), "6.5 x 11.4 m with its gable to the street, eaves 8.5 m, ridge 10.4 m, a narrower wing on the left 1.5 m back.",
        "a narrow pale mint house with two attic windows cut along the slope of the gable and a loggia behind brown boards in the left wing. Seen: the whole front. Signs are left out." + unseen, "1990s to 2000s by its forms.")

    o = _School(h)
    wall, clinker, tile = "#ecd9b8", "#9a4a3a", "#a5503a"
    o.body(0, 17.7, 0, 8.7, 6.7, plinth_m=0.2)
    o.body(2.3, 7.4, 8.6, 9.9, 6.2, plinth_m=0.2)
    o.body(10.4, 15.4, 8.6, 9.9, 6.2, plinth_m=0.2)
    o.roof("gable", "parallel", (0, 17.7, 0, 8.7), 6.8, 9.4, 0.4, color=tile, gable=wall, verge_m=0.0)
    for a, b in ((2.3, 7.4), (10.4, 15.4)):
        slope(o, a - 0.2, b + 0.2, 10.2, 7.6, 6.3, 7.4, wall, tile, floor=6.1)
    o.box("front", 0, 0, 17.7, 0, 0.03, 0.2, 3.1, clinker, pattern="brick")
    for t in (3.6, 14.2):
        _gablet(o, t - 1.0, t + 1.0, 1.0, 4.4, 6.9, 8.2, 8.9, wall, tile, 0.25)
        pane(o, "front", 1.0, t - 0.6, t + 0.6, 7.45, 8.25, brown)
    _gablet(o, 6.6, 11.1, -0.1, 4.6, 6.6, 7.7, 9.3, wall, tile, 0.35)
    for t, flip in ((8.2, 1), (9.5, -1)):
        pane(o, "front", -0.1, t - 0.5, t + 0.5, 7.0, 8.1, brown, panes=1)
    o.box("front", 0, 7.0, 10.7, 0, 0.04, 3.5, 6.3, "#b5a488")
    pane(o, "front", 0, 7.8, 9.9, 3.6, 5.8, brown, panes=3, out=0.1)
    balcony(o, "front", 0, 6.9, 10.8, 0.7, 3.45, "#4a3a34", wall)
    for k in range(9):
        o.box("front", 0, 7.0 + 0.42 * k, 7.35 + 0.42 * k, 0.6, 0.85, 4.35, 4.55, "#b5485a" if k % 2 else "#5f7d45")
    for t in (1.9, 5.2, 12.4, 15.8):
        pane(o, "front", 0, t - 0.7, t + 0.7, 4.3, 5.7, brown)
    for t in (1.6, 16.2):
        pane(o, "front", 0, t - 0.75, t + 0.75, 0.9, 2.5, "#a5683c")
    for t in (4.9, 12.7):
        leaf(o, "front", 0, t, 1.5, 0.2, 2.5, "#a5683c", "#a5683c", steps=1)
    o.box("front", 0, 7.4, 10.3, 0, 0.05, 0.1, 2.9, "#3c3a3a")
    for k in range(15):
        o.box("front", 0, 7.5 + 0.2 * k, 7.53 + 0.2 * k, 0.05, 0.1, 0.1, 2.6, "#6a6c6e")
    for t in (6.7, 11.0):
        o.box("front", 0, t - 0.06, t + 0.06, 0.02, 0.14, 0, 6.7, brown)
    many(o, "back", 9.9, [3.6, 6.0, 11.8, 14.0], 1.2, [1.0, 4.0], 1.4, brown)
    add(o, 245796618, "Kremowy dom z trzema szczytami, ul. Mickiewicza 1B", [22.9765760, 53.8403905], [[0, 17.7, 0, 8.7], [2.3, 7.4, 8.6, 9.9], [10.4, 15.4, 8.6, 9.9]],
        dict(wall=wall, roof=tile, plinth="#7a3c30"), "17.7 x 8.7 m, eaves 6.8 m, ridge 9.4 m along the street, a middle gable to 9.3 m and two small dormers.",
        "a symmetrical cream house over a ground floor of red clinker: a gated passage in the middle with a flowered balcony and a gable above it, a small dormer on each side, two wooden doors. Seen: the whole front." + unseen, "1990s to 2000s by its forms.")

    # --- terraced houses 31A to 31H, 27A to 27D, 29A to 29C: mirrored units, pairs joined by a roof that sweeps down to the street
    def row(way, number, anchor, wide, deep, left, wall, dormer, sheet, sweep, seen, low_wall=None, frame=white, gable_end=None, **more):
        """One unit. Its projecting part with the windows stands on the left or on the right, the entrance under the sweeping roof on the other side."""
        o = _School(h)
        x = (lambda a, b: (a, b)) if left else (lambda a, b: (wide - b, wide - a))
        back = 1.2
        front, niche = x(0, 3.7), x(3.6, wide)
        o.body(*front, 0, deep, 9.4, plinth_m=0.3)
        o.body(*niche, back, deep, 9.4, plinth_m=0.3)
        o.roof("gable", "parallel", (0, wide, back, deep), 9.5, 12.9, 0.1, color=sheet, gable=wall, verge_m=[0.3 if gable_end == "left" else 0.0, 0.3 if gable_end == "right" else 0.0])
        slope(o, front[0], front[1], -0.4, back + 0.3, 9.3, 10.2, wall, sheet, floor=9.1, n=5)
        mid = sum(front) / 2
        _gablet(o, mid - 1.15, mid + 1.15, 0.1, 5.0, 9.2, 11.4, 13.1, dormer, sheet, 0.25, pattern="timber")
        pane(o, "front", 0.1, mid - 0.7, mid + 0.7, 10.2, 11.4, frame)
        for low in (4.2, 7.3):
            pane(o, "front", 0, mid - 0.8, mid + 0.8, low, low + 1.45, frame)
        if low_wall:
            o.box("front", 0, *front, 0, 0.03, 0.2, 3.2, low_wall[0], pattern=low_wall[1])
        if more.get("garage", True):
            o.box("front", 0, mid - 1.3, mid + 1.3, 0, 0.06, 0.1, 2.4, more.get("gate", "#e0ddd4"))
            for k in range(5):
                o.box("front", 0, mid - 1.3, mid + 1.3, 0.05, 0.08, 0.5 + 0.42 * k, 0.53 + 0.42 * k, "#a59f95")
        else:
            pane(o, "front", 0, mid - 0.9, mid + 0.9, 1.0, 2.4, frame)
        a, b = niche
        for k in range(3):                                                                   # strip windows under the main roof
            w = (b - a - 0.6) / 3
            pane(o, "front", back, a + 0.3 + w * k + 0.08, a + 0.3 + w * (k + 1) - 0.08, 8.75, 9.25, frame, panes=1)
        o.box("front", back, a, b, 0, 0.02, 8.55, 9.4, wall)
        leaf(o, "front", back, (a + b) / 2, 1.0, 3.2, 5.3, "#6a4234", frame)
        o.block(a, b, -0.4, back + 0.1, 2.95, 3.2, "#a59f95")
        e0, e1 = x(wide - 2.2, wide)
        n = 20                                                                               # sweep: narrow and steep above, a wider canopy at the street
        for k in range(n):
            q0, q1 = k / n, (k + 1) / n
            d0, d1 = back - 5.6 * q0, back - 5.6 * q1
            y = 8.4 - 4.9 * (q0 + q1) / 2
            o.block(e0, e1, d1, d0, y - 0.3, y, sweep, sweep)
        c0, c1 = x(wide - 5.4 if wide > 7.4 else wide - 5.0, wide)
        for k in range(8):
            o.block(c0, c1, -4.4 - 0.3 * (k + 1), -4.4 - 0.3 * k, 3.55 - 0.12 * k - 0.2, 3.55 - 0.12 * k, sweep, sweep)
        for t in (c0 + 0.25, (c0 + c1) / 2, c1 - 0.15):
            o.block(t - 0.17, t + 0.17, -6.2, -5.86, -0.3, 2.75, more.get("pier", wall), more.get("pier", wall))
        o.block(c0 + 0.25, c1, -6.1, -5.95, -0.3, 1.05, more.get("fence", "#9a4a3a"), "#8a857c")
        for k in range(int((c1 - c0 - 0.6) / 0.16)):
            o.block(c0 + 0.45 + 0.16 * k, c0 + 0.49 + 0.16 * k, -6.05, -6.01, 1.05, 2.0, "#3f302c")
        cols = [wide * 0.28, wide * 0.72]
        many(o, "back", deep, cols, 1.6, [1.0, 3.9, 6.8], 1.45, frame)
        for side, line in (("left", 0), ("right", wide)):
            if gable_end == side:
                many(o, side, line, [deep * 0.55], 1.0, [4.2, 7.3], 1.3, frame)
        stack(o, *((wide - 0.35) if left else 0.35, deep * 0.42), 11.6, 13.9, (0.55, 1.5), more.get("chimney", "#6a4a40"))
        add(o, way, f"Dom w zabudowie szeregowej, ul. Mickiewicza {number}", anchor, [[*front, 0, deep], [*niche, back, deep]], dict(wall=wall, roof=sheet, plinth="#8a7a6e"),
            f"{wide} x {deep} m, eaves 9.4 m, ridge 12.9 m along the street, a pointed dormer of the same height.",
            seen + " The pair shares a metal roof that sweeps from the wall down to a canopy on piers at the pavement; it stands outside the mapped outline and its length is judged from the pictures." + unseen,
            "1980s to 1990s by its forms.")

    cream, rust, graphite = "#e4d6b4", "#8f4a3f", "#4f4a4c"
    first = "a terraced house with two windows one above the other under a steep pointed dormer, {}. Seen: the front."
    row(245782214, "31A", [22.9791283, 53.8375360], 7.8, 11.9, True, "#cfcf7c", "#5a3428", graphite, graphite, first.format("yellow plaster, brown boarded dormer, graphite-brown roofs; the gable wall seen as well"), frame=brown, gable_end="left", garage=False)
    row(245782217, "31B", [22.9790680, 53.8374766], 7.2, 11.9, False, "#b5afa9", "#6a3a30", graphite, graphite, first.format("grey plaster, brown dormer"))
    row(245782219, "31C", [22.9790130, 53.8374225], 7.2, 11.9, True, "#aaa5a2", "#6a3a30", graphite, "#55484a", first.format("grey plaster, red-brown dormer"))
    row(245782221, "31D", [22.9789568, 53.8373697], 7.4, 11.9, False, "#b5b3ae", cream, rust, rust, first.format("grey plaster, cream dormer, red-brown roofs, a white garage door"))
    row(245782216, "31E", [22.9788984, 53.8373154], 7.4, 11.9, True, "#c2b79c", cream, rust, rust, first.format("grey-beige plaster, cream dormer, red-brown roofs"))
    row(245782220, "31F", [22.9788376, 53.8372589], 7.2, 11.9, False, "#b5825c", cream, rust, rust, first.format("terracotta plaster, cream dormer, red-brown roofs, brick street wall"))
    row(245782218, "31G", [22.9787803, 53.8372056], 7.2, 11.9, True, "#a9adb5", cream, rust, rust, first.format("blue-grey plaster, cream dormer, red-brown roofs"))
    row(245782215, "31H", [22.9787199, 53.8371495], 7.3, 11.9, False, "#c5c6ca", "#4f5256", graphite, "#3f454d", first.format("light grey plaster with a panel of brown boards, graphite roofs and dormer, piers of rough stone, renewed"), gable_end="right", garage=False, pier="#8a7a66", low_wall=("#6f7278", None))
    row(245781684, "27A", [22.9802747, 53.8371736], 7.6, 10.6, False, "#e4e2de", "#d9d7d2", rust, rust, first.format("white plaster over a dark grey ground floor, red-brown roofs, graphite window frames"), frame="#3c4046", gable_end="right", garage=False, low_wall=("#6a6d75", None), pier="#e4e2de", fence="#e4e2de")
    row(245781682, "27B", [22.98037, 53.8371381], 7.2, 10.6, True, "#dcd2bd", cream, rust, rust, first.format("beige plaster over a ground floor faced in light clinker, a brown garage door, red-brown roofs"), low_wall=("#b5a084", "brick"), gate="#8a3f38", fence="#c09a6a")
    row(245781681, "27C", [22.9804623, 53.8371033], 7.2, 10.6, False, "#d9bd6a", "#8a5a44", rust, rust, first.format("yellow plaster, red-brown roofs"))
    row(245781683, "27D", [22.9805565, 53.8370686], 7.5, 10.6, True, "#c9c58a", cream, rust, rust, first.format("yellow-green plaster, cream dormer, red-brown roofs, seen slantwise"), gable_end="left")
    row(245781870, "29C", [22.9800237, 53.8372929], 7.2, 10.6, True, "#b5a58c", "#cfc6b5", graphite, graphite, first.format("beige-brown plaster, pale dormer, graphite roofs"), gable_end="left")
    row(244223887, "29B", [22.979931, 53.837328], 7.2, 10.6, False, "#cdbdb5", cream, graphite, graphite, first.format("pale pinkish boards, cream dormer, graphite roofs, an open carport under the house"), gate="#4a4648")
    row(245781869, "29A", [22.9798345, 53.8373637], 7.8, 10.6, True, "#b5bfc9", "#8a95a5", graphite, "#7a3438", first.format("blue-grey plaster with paler stripes, grey dormer, a dark red sweeping roof"), gable_end="right", gate="#4a4648")

    # --- 33
    o = _School(h)
    slate, mint, black = "#6a7a7c", "#9fd0a8", "#3a3638"
    o.body(3.8, 21.5, 0.4, 14.2, 9.4, plinth_m=0.3)
    o.body(0.1, 3.9, 2.6, 6.9, 9.4, plinth_m=0.3)
    o.body(3.9, 25.3, 14.1, 17.8, 5.3, plinth_m=0.3)
    o.body(21.4, 25.3, 1.1, 14.2, 4.8, plinth_m=0.3)
    o.block(3.6, 21.7, 2.0, 14.3, 9.4, 10.5, black, "#55504e")
    for k in range(6):
        o.block(3.4, 21.9, 0.0 + 0.35 * k, 0.4 + 0.35 * k, 9.3 + 0.2 * k, 9.5 + 0.2 * k, black)
    o.block(0.0, 4.0, 2.5, 7.0, 9.4, 10.0, black, "#55504e")
    o.block(21.3, 25.6, 0.9, 17.9, 4.8, 5.0, black, "#55504e")
    tilt(o, 21.4, 25.7, 0.7, 14.2, 6.6, 5.1, slate, black, 4.8)
    o.box("front", 0.4, 3.8, 21.5, 0, 0.75, 6.15, 6.35, black)
    o.box("front", 0.4, 3.8, 21.5, 0, 0.35, 2.75, 2.95, black)
    for low, high in ((3.6, 5.8), (6.9, 9.0)):
        for k in range(7):
            o.box("front", 0.4, 4.0 + 2.85 * k, 4.55 + 2.85 * k if k < 6 else 21.4, 0, 0.05, low - 0.2, high + 0.2, mint if low > 6 else "#7d8f90")
        for k in range(6):
            pane(o, "front", 0.4, 4.7 + 2.85 * k, 6.7 + 2.85 * k, low, high, panes=2)
    for t in (5.6, 12.6):
        leaf(o, "front", 0.4, t, 1.9, 0.2, 2.5, "#4a555b", white)
        for k in range(8):
            a = t - 1.5 + 0.375 * k
            y = 2.75 + 0.5 * (1 - ((a + 0.19 - t) / 1.5) ** 2)
            o.block(a, a + 0.375, -0.9, 0.4, y, y + 0.07, "#8a7d78")
    for c in range(4):                                                                       # glazed stair tower
        for k in range(5):
            a, y = 0.35 + 0.82 * c, 2.9 + 1.25 * k
            o.box("front", 2.6, a, a + 0.76, 0, 0.05, y, y + 1.19, "#b5a53c")
    o.box("front", 2.6, 0.25, 3.7, 0, 0.03, 2.8, 9.2, "#4a4a40")
    leaf(o, "front", 2.6, 2.6, 1.0, 0.2, 2.3, "#8a8f93", "#55504e")
    o.box("left", 0.1, 2.6, 6.9, 0, 0.03, 0.3, 9.3, mint)
    for k in range(5):
        for c in range(2):
            o.box("left", 0.1, 2.75 + 0.8 * c, 3.45 + 0.8 * c, 0.02, 0.06, 2.9 + 1.25 * k, 4.05 + 1.25 * k, "#dfe6e6")
    many(o, "left", 3.8, [8.8, 11.8], 1.6, [3.6, 6.9], 1.6)
    many(o, "right", 21.5, [4.0, 7.4, 11.0], 1.8, [7.0], 1.8)
    many(o, "right", 25.3, [3.4, 7.4, 11.4], 2.0, [1.0], 2.4, "#6a4a3a")
    many(o, "back", 17.8, [6.0, 10.0, 14.0, 18.0, 22.0], 1.6, [2.2], 1.0)
    add(o, 245272675, "Zielonoszary dom handlowy, ul. Mickiewicza 33", [22.9785335, 53.8369746], [[3.8, 21.5, 0.4, 14.2], [0.1, 3.9, 2.6, 6.9], [3.9, 25.3, 14.1, 17.8], [21.4, 25.3, 1.1, 14.2]],
        dict(wall=slate, roof="#55504e", plinth="#55606a"), "17.7 x 13.8 m, 10.6 m to the top, a stair tower on the left, lower parts 5 m high on the right and behind.",
        "a three-storey commercial building in slate and mint green: two rows of six wide windows, a black eave between them, a stair tower glazed in yellow on the left, a low part with a pent roof on the right. Seen: the whole front, the left side. All shop signs and boards are left out on purpose." + unseen, "1980s to 1990s by its forms.", base=0.0)
    return E


def entries(h):
    return _tartaczna(h) + _chreptowicza(h) + _rajgrodzka(h) + _szkoly(h) + _kilinskiego(h) + _sienkiewicza(h) + _zabia(h) + _polna(h) + _wierzbna(h) + _mlynska(h) + _koscielna(h) + _skorupki(h) + _hoza(h) + _kopernika(h) + _mickiewicza(h)
