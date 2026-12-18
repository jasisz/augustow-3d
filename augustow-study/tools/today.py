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
            if part["kind"] == "gable" and "overhang_m" not in part and part["eave_m"] > eave:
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


def entries(h):
    return _tartaczna(h) + _chreptowicza(h)
