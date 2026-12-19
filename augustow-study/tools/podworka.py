"""The yards behind the market: the long wings, garages and sheds, the brick house and the new flats by Kościelna, with their paving and walls;
the corner house at Mostowa, the shops of Kościuszki, the hotel wing on Kopernika, and the water sports base on the Netta with the skatepark.

Sizes come from the GUGiK height model, looks from Street View of 2023-2024, the satellite view and visitors' panoramas of 2019, which were looked
at and not copied. Shop boards, banners and the names on walls are left out on purpose. What no street shows is an estimate and is called so.
"""
from math import cos, pi, sin

SETT, PAVER, LAWN, WHITE = "#a39d92", "#b5b1a8", "#8da168", "#f0efeb"
HIDDEN = " It stands in a yard that no street shows: its size and roof are measured, the colours, the openings and the age are estimates."


def houses(h, today):
    made = []
    for part in (_south, _market_corner, _north, _base):
        made += part(h, today)
    for entry in made:
        reach = {"1067357627": 72, "440237209": 48, "1106006175": 30}.get(entry["target"].rsplit("-", 1)[1])
        if reach:
            entry["params"]["ground_reach_m"] = reach
    return made


def _kit(h, today):
    kit = today._row_kit(h, "Rynek Zygmunta Augusta", {}, {})
    names = ("school E add pane leaf stack lean slope skylight flight many balcony stairs tilt white brown red_brick steel black door_wood cube log low_age late new shell wing wins rest "
             "attic creeper panels slots terrace put unseen dom").split()
    k = type("Kit", (), {n: staticmethod(f) if callable(f) else f for n, f in zip(names, kit)})

    def done(o, way, lon, lat, name, wall, roof, plinth, measured, look, age):
        k.add(o, way, name, [lon, lat], [b["rect_m"] for b in o.bodies], dict(wall=wall, roof=roof, plinth=plinth), measured, look, age)
    k.done = staticmethod(done)
    k.new_house = staticmethod(lambda: kit[0](h))

    def shape(o, kind, rect, low, high, color, top=None, **more):
        o.block(*rect, low, high, color, top or color)
        o.j.blocks[-1].update(shape=kind, **more)
    k.shape = staticmethod(shape)

    def ground(o, t0, t1, d0, d1, color, top=0.05, cell=4.0):
        """Paving or grass in squares, so that it follows the ground."""
        n, m = max(1, round((t1 - t0) / cell)), max(1, round((d1 - d0) / cell))
        for i in range(n):
            for j in range(m):
                o.block(t0 + (t1 - t0) * i / n, t0 + (t1 - t0) * (i + 1) / n, d0 + (d1 - d0) * j / m, d0 + (d1 - d0) * (j + 1) / m, -0.4, top, color, color)
    k.ground = staticmethod(ground)

    def cap(o, kind, rect, low, high, color, top, plan, ridge):
        shape(o, "tent", rect, low, high, color, top, plan_m=plan, ridge_m=ridge)
    k.tent = staticmethod(cap)

    def shed(way, lon, lat, name, size, wall, roof, doors=(), windows=(), skin=None, more=None, seen=HIDDEN, age="1960 to 1995 by its size and roof.", note="", rise="back", color="#6d6258"):
        """A low yard building: size = width, depth, front height, rear height (or the two ends, for rise='across')."""
        o = kit[0](h)
        w, d, y0, y1 = size
        k.wing(o, 0.1, w - 0.1, 0.1, d - 0.1, y0, y1, wall, roof, skin=skin, plinth=0.15, across=rise == "across")
        for at, width, high in doors:
            o.box("front", 0.1, at - width / 2 - 0.08, at + width / 2 + 0.08, 0, 0.04, 0.02, high + 0.08, "#4d4842")
            o.box("front", 0.1, at - width / 2, at + width / 2, 0.02, 0.07, 0.05, high, color, pattern="timber_upright")
            if width > 1.6:
                o.box("front", 0.1, at - 0.03, at + 0.03, 0.06, 0.085, 0.05, high, "#4d4842")
        for at, width, low, high in windows:
            k.pane(o, "front", 0.1, at - width / 2, at + width / 2, low, high, "#e4e1d8", panes=1 if width < 0.9 else 2)
        if more:
            more(o)
        done(o, way, lon, lat, name, wall, roof, "#8a857c", f"{w:.1f} x {d:.1f} m, its single slope from {y0:.1f} to {y1:.1f} m." + note, f"a low yard building under one slope of sheet or felt.{seen}", age)
    k.shed = staticmethod(shed)
    return k


# --------------------------------------------------------------------------------------------- the yards between the market, Skorupki and Kościelna
def _south(h, today):
    k = _kit(h, today)
    _School, pane, leaf, stack, balcony = k.new_house, k.pane, k.leaf, k.stack, k.balcony

    # the brick house and the long wing behind it
    o = _School()
    brick, tile, white, wood = "#c08a72", "#a8604a", "#e6e2d8", "#5d4334"
    x0, x1, L = 0.9, 7.5, 16.4
    o.body(x0, x1, 0, L, 4.55, plinth_m=0.3, color=brick, pattern="brick")
    o.roof("gable", "perpendicular", (x0, x1, 0, L), 4.6, 7.15, 0.4, color=tile, gable=brick, pattern="brick", verge_m=[0.35, 0.05])
    for a in (3.1, 5.3):
        pane(o, "front", 0, a - 0.45, a + 0.45, 4.15, 5.55, wood, panes=2, transom=0.65)
        o.box("front", 0, a - 0.6, a + 0.6, 0, 0.06, 5.58, 5.78, "#a86a52")
    o.block(4.9, 7.6, -1.7, 0, 1.95, 2.05, tile, tile)                                  # the little timber shed against the gable
    k.shape(o, "loft", [4.7, 7.8, -1.9, 0.05], 1.9, 2.7, tile, axis="d", ends_m=[[4.7, 7.8, 1.95, 2.07], [4.7, 7.8, 2.6, 2.72]], caps=[True, True])
    for t in (4.95, 5.8, 6.65, 7.5):
        o.block(t - 0.06, t + 0.06, -1.7, -1.58, -0.3, 1.97, wood)
    o.block(4.95, 7.5, -1.66, -1.6, -0.3, 1.35, "#77685a")
    o.j.blocks[-1]["pattern"] = "timber_upright"
    for d in (2.2, 5.0, 11.6, 14.4):                                                    # segmental windows along the drive
        today._arched(o, "left", x0, d - 0.5, d + 0.5, 1.0, 3.0, wood, rise=0.2, bars=1, beam=[2.2])
        o.box("left", x0, d - 0.65, d + 0.65, 0, 0.06, 3.02, 3.22, "#a86a52")
    leaf(o, "left", x0, 7.8, 1.1, 0.2, 2.7, "#5a3b2a", wood)
    for d in (3.6, 8.2, 12.8):                                                          # three timber dormers over the drive
        o.block(x0 + 0.7, x1 - 2.4, d - 0.95, d + 0.95, 4.6, 6.25, wood)
        o.j.blocks[-1]["pattern"] = "timber_upright"
        k.shape(o, "loft", [x0 + 0.35, x1 - 2.0, d - 1.15, d + 1.15], 6.1, 7.0, tile, axis="t", ends_m=[[d - 1.15, d + 1.15, 6.15, 6.3], [d - 1.15, d + 1.15, 6.85, 7.0]], caps=[True, True])
        pane(o, "left", x0 + 0.7, d - 0.6, d + 0.6, 5.1, 6.0, "#8a5a38", panes=2)
    stack(o, 4.2, 12.2, 6.6, 8.1, (0.7, 0.6), "#a5573f")
    # the long white wing: one slope against a tall party wall, two cross roofs and a light shaft
    o.body(0.25, 5.4, L, 41.1, 4.6, plinth_m=0.3, color=white)
    o.body(5.4, 7.5, L, 24.6, 6.3, plinth_m=0.3, color=white)
    o.body(5.4, 7.5, 30.1, 44.6, 6.3, plinth_m=0.3, color=white)
    grey = "#6b5f5a"
    for a, b, d0, d1, y0, y1 in ((0.0, 5.45, L, 41.2, 4.75, 6.6), (5.4, 7.1, L, 24.6, 6.6, 7.1), (5.4, 7.1, 30.1, 44.6, 6.6, 7.1)):
        k.shape(o, "loft", [a, b, d0, d1], 4.5, 7.2, white, grey, axis="t", ends_m=[[d0, d1, 4.4, y0], [d0, d1, 4.4, y1]], caps=[True, True])
    for d0, d1, top in ((L, 24.6, 9.0), (30.1, 44.6, 8.6)):                              # the party wall seen from the car park
        o.block(7.1, 7.55, d0, d1, 4.5, top, white, "#7a5a50")
        o.j.blocks[-1]["pattern"] = "brick"
    for d in (19.8, 27.3):
        o.block(0.3, 4.6, d - 1.5, d + 1.5, 4.4, 5.6, white)
        k.tent(o, "tent", [0.1, 5.2, d - 1.8, d + 1.8], 5.6, 7.05, white, grey, [(0.1, d - 1.8), (5.2, d - 1.8), (5.2, d + 1.8), (0.1, d + 1.8)], [(0.1, d), (5.2, d)])
        pane(o, "left", 0.3, d - 0.6, d + 0.6, 4.5, 5.6, "#f0efeb", panes=2)
    for d in (18.4, 21.6, 25.0, 30.4, 33.8, 37.4):
        pane(o, "left", 0.25, d - 0.6, d + 0.6, 1.1, 2.6, "#f0efeb", panes=2)
    for d in (23.3, 28.6, 39.4):
        leaf(o, "left", 0.25, d - 0.5, 1.0, 0.15, 2.4, "#6a4634", "#f0efeb")
    for d, top in ((24.2, 10.1), (35.2, 10.0), (43.4, 10.3)):
        stack(o, 7.0, d, 6.6, top, (0.7, 1.1), "#a5573f")
    # the drive, its gate posts and the fence on Kościelna
    k.ground(o, -6.6, 0.4, -10.6, 43.0, SETT)
    k.ground(o, 0.4, 8.6, -10.6, -0.2, SETT)
    for r in (1.0, 1.65):                                              # dark setts laid in fans at the gate
        for s in range(7):
            a, b = pi * s / 7, pi * (s + 1) / 7
            for c in (-5.0, -1.6):
                k.shape(o, "loft", [c + min(r * cos(a), r * cos(b)), c + max(r * cos(a), r * cos(b)), -9.9, -6.0], 0.04, 0.07, "#7d7a75", axis="t",
                        ends_m=[[-9.9 + r * sin(b) - 0.07, -9.9 + r * sin(b) + 0.07, 0.04, 0.07], [-9.9 + r * sin(a) - 0.07, -9.9 + r * sin(a) + 0.07, 0.04, 0.07]], caps=[False, False])
    post, cover = "#c9a18c", "#a5533f"
    for t in (-6.6, -2.0, 2.9, 7.9):
        o.block(t - 0.33, t + 0.33, -10.95, -10.3, -0.3, 1.95, post)
        o.j.blocks[-1]["pattern"] = "brick"
        o.block(t - 0.43, t + 0.43, -11.05, -10.2, 1.95, 2.12, cover, cover)
    for a, b in ((-1.67, 2.57), (3.23, 7.57)):
        o.block(a, b, -10.78, -10.48, -0.3, 0.5, post, cover)
        o.j.blocks[-1]["pattern"] = "brick"
        for n in range(int((b - a) / 0.17)):
            o.block(a + 0.1 + 0.17 * n, a + 0.13 + 0.17 * n, -10.65, -10.62, 0.5, 1.6, "#2f2a28")
        for y in (0.65, 1.45):
            o.block(a, b, -10.66, -10.61, y, y + 0.05, "#2f2a28")
    for t in (-6.25, -2.35):                                                             # the two open leaves of the gate
        for n in range(12):
            o.block(t - 0.02, t + 0.02, -10.2 + 0.17 * n, -10.17 + 0.17 * n, 0.12, 1.75 + 0.35 * sin(pi * n / 11), "#2f2a28")
        for y in (0.3, 1.5):
            o.block(t - 0.03, t + 0.03, -10.2, -8.2, y, y + 0.06, "#2f2a28")
    for n in range(11):                                                                  # the hedges on both sides
        k.shape(o, "bush", [7.9, 9.5, -10.4 + 0.95 * n, -9.1 + 0.95 * n], -0.3, 2.5 + 0.2 * (n % 3), ("#5f7f46", "#587842", "#6a8a4e")[n % 3], "#7d9a5c")
    for n in range(12):
        k.shape(o, "bush", [-7.8, -6.9, -8.6 + 1.0 * n, -7.3 + 1.0 * n], -0.3, 2.1 + 0.15 * (n % 3), ("#6f7f46", "#7a6a3e", "#5f7f46")[n % 3], "#8a9a5c")
    for n, color in enumerate(("#3a6ea5", "#3a6ea5", "#4f7a52")):                         # bins by the fence
        o.block(3.6 + 1.5 * n, 4.8 + 1.5 * n, -9.9, -9.0, 0.05, 1.2, color, color)
    k.done(o, 440236301, 22.9797904, 53.8428567, "Ceglany dom z lukarnami i długa oficyna, podwórko przy ul. Kościelnej 8", brick, tile, "#8a5a48",
           "the brick house 6.6 x 16.4 m, eaves 4.6 m, ridge 7.15 m; behind it a wing 24.7 m long that climbs from 4.7 m to a party wall 8.6-9.0 m high, with a gap of 5.5 m in that wall.",
           "a small brick house with its gable to ul. Kościelna, three timber dormers with their own tiles over the drive, segmental windows and a lean-to shed of boards; a drive of setts laid in fans runs past it through "
           "brick gate posts with iron leaves. The long white wing behind has a tall wall of painted brick towards the car park; its mural is left out on purpose. Seen: the gable, the drive, the gate and the party wall from "
           "ul. Kościelna (October 2023). The number and place of the openings along the drive are estimates.", "the brick house 1880 to 1930 by its masonry, restored after 2000; the wing 1900 to 1960.")

    # the new flats with five gables
    o = _School()
    white, lead, dark = "#eceae5", "#5a5f66", "#3c4147"
    a0, a1, D, E0, R = 3.3, 31.6, 11.9, 9.3, 12.0
    o.body(a0, a1, 0.6, D, E0 - 0.1, plinth_m=0.25, color=white)
    o.body(0.1, a0 + 0.1, 2.9, 8.9, 9.2, plinth_m=0.25, color=white)
    o.roof("gable", "parallel", (a0, a1, 0.6, D), E0, R, 0.25, color=lead, gable=white, verge_m=0.12)
    o.roof("gable", "parallel", (0.1, a0 + 0.1, 2.9, 8.9), 9.3, 11.4, 0.1, color=lead, gable=white, verge_m=0.0)
    bays = [6.2, 11.75, 17.3, 22.85, 28.5]
    for c in bays:
        today._gablet(o, c - 2.3, c + 2.3, 0.6, 5.8, 8.8, 9.35, 11.75, white, lead, 0.28)
        for t in (c - 2.5, c + 2.5):
            o.block(t - 0.17, t + 0.17, 0.02, 0.62, -0.3, 9.45, "#a9acae", lead)
        pane(o, "front", 0.6, c - 1.9, c + 1.9, 0.3, 2.95, dark, panes=3, transom=0.8)
        o.box("front", 0.6, c - 2.3, c + 2.3, 0, 0.12, 3.05, 3.45, "#5a4d45")
        for y in (3.9, 6.75):
            pane(o, "front", 0.6, c - 1.7, c + 0.35, y, y + 2.2, dark, panes=2)
            pane(o, "front", 0.6, c + 1.05, c + 1.75, y, y + 2.2, dark, panes=1)
            balcony(o, "front", 0.6, c - 2.25, c + 2.25, 1.1, y - 0.05, dark, "#8f9296", step=0.16)
    for a, b in zip([bays[0] - 2.5] + [c + 2.5 for c in bays], [c - 2.5 for c in bays] + [a1 - 0.1]):
        if b - a > 0.2:
            o.box("front", 0.6, a, b, 0, 0.06, 3.5, 9.2, lead)
    for d, w in ((9.1, 1.5), (11.0, 0.8)):                                               # the end wall towards Kościelna
        pane(o, "right", a1, d - w / 2, d + w / 2, 0.35, 2.75, dark, panes=2 if w > 1 else 1)
        for y in (3.9, 6.75):
            pane(o, "right", a1, d - w / 2, d + w / 2, y, y + 2.15, dark, panes=2 if w > 1 else 1)
    for y in (3.9, 6.75):
        balcony(o, "right", a1, 8.1, 11.7, 1.0, y - 0.05, dark, "#8f9296", step=0.16)
    leaf(o, "right", a1, 2.4, 1.1, 0.1, 2.3, "#6a6f73", dark)
    k.many(o, "back", D, [5.2 + 2.9 * n for n in range(9)], 1.1, [1.0, 3.9, 6.75], 1.5, dark)
    o.block(a1 - 0.5, a1 - 0.0, 5.7, 6.8, 11.5, 12.9, "#50555a")
    for t in (9.0, 17.0, 25.0):
        stack(o, t, 6.9, 11.3, 12.9, (0.6, 0.6), "#50555a")
    k.ground(o, 0.0, 33.0, 12.0, 19.0, PAVER)
    k.done(o, 1106006175, 22.9796337, 53.8431690, "Apartamenty z pięcioma szczytami, Rynek Zygmunta Augusta 8A", white, lead, "#8a8d90",
           "31.6 x 11.9 m, eaves 9.3 m, ridge 12.0 m, five cross gables to 11.75 m every 5.6 m, pairs of piers 0.6 m before the wall.",
           "three white storeys under graphite sheet: five pointed gables over the yard, grey piers between them, balconies with thin dark rails on two floors and glazed shops below. Seen: the gabled front at an angle and the whole end "
           "wall from ul. Kościelna (October 2023). The shops' boards are left out on purpose; the rear and the split of the panes are estimates.", "after 2010 by its finish.")

    # the rear of the culture house with its stage tower, glazed hall and car park
    o = _School()
    white, dark = "#eceae5", "#3c4147"
    o.body(0, 6.8, 7.9, 14.6, 10.7, plinth_m=0.2, color=white)
    o.block(-0.1, 6.9, 7.8, 14.7, 10.6, 10.95, "#d5d2cb", "#8a8d90")
    o.box("front", 7.9, 0.9, 3.4, 0, 0.06, 8.9, 10.0, "#8f9296")
    for n in range(9):
        o.box("front", 7.9, 0.95, 3.35, 0.05, 0.1, 8.95 + 0.115 * n, 9.0 + 0.115 * n, "#6f7377")
    pane(o, "front", 7.9, 3.7, 5.6, 0.1, 2.45, dark, panes=2, transom=0.85)
    o.box("front", 7.9, 3.2, 6.1, 0, 0.8, 2.75, 2.88, dark)
    o.box("front", 7.9, 6.45, 6.55, 0, 0.1, 0, 10.6, "#9aa0a4")
    # the glazed hall between the tower and the old house, red panels below and clear glass above
    o.block(6.85, 13.0, 13.2, 14.6, -0.3, 6.4, "#8e9498", "#7a5a50")
    for n in range(6):
        a = 7.0 + 0.98 * n
        for y0, y1, tint in ((0.15, 2.9, "#a8362f" if n % 3 != 1 else "#4a555b"), (3.2, 4.7, "#4a555b"), (4.75, 6.2, "#4a555b")):
            o.box("front", 13.2, a, a + 0.9, 0, 0.05, y0, y1, tint)
    k.shape(o, "loft", [6.8, 13.1, 12.9, 16.2], 6.4, 9.0, "#7a5a50", axis="d", ends_m=[[6.8, 13.1, 6.4, 6.55], [6.8, 13.1, 8.8, 8.95]], caps=[True, True])
    # ground: car park, lawn, drive, lamps, planters, the low wall and the bin store
    k.ground(o, 0.2, 22.0, -29.0, 7.8, PAVER)
    k.ground(o, 13.0, 22.0, -46.0, -29.0, PAVER)
    k.ground(o, 0.2, 13.0, -44.0, -29.0, LAWN, 0.08)
    for n in range(9):
        o.block(1.5 + 2.4 * n, 1.6 + 2.4 * n, -26.0, -21.2, 0.0, 0.065, "#e4e2dc", "#e4e2dc")
    for t, d in ((7.0, -28.0), (9.6, -13.0), (11.4, 2.0)):
        o.block(t - 0.06, t + 0.06, d - 0.06, d + 0.06, -0.2, 4.6, "#d9dadb")
        o.j.blocks[-1]["shape"] = "column"
        k.shape(o, "cone", [t - 0.4, t + 0.4, d - 0.4, d + 0.4], 4.6, 4.85, "#e8e8e6", "#e8e8e6")
    for t in (1.0, 2.6, 13.8, 16.2):
        o.block(t - 0.6, t + 0.6, 6.3, 7.0, 0, 0.5, "#4a4f54", "#6a8a4e")
        k.shape(o, "bush", [t - 0.6, t + 0.6, 6.25, 7.05], 0.4, 0.95, "#6a8a4e", "#b0574f")
    for n in range(8):                                                                    # a row of slim thujas along the flats
        k.shape(o, "cone", [21.0, 21.7, -19.0 + 1.6 * n, -18.3 + 1.6 * n], -0.2, 1.9, "#8f9a48", "#a08a3c")
    o.block(22.3, 22.55, -46.0, -24.0, -0.4, 0.95, "#e6e3dc", "#d5d2cb")
    for n in range(12):
        o.block(22.4, 22.46, -45.9 + 1.98 * n, -45.84 + 1.98 * n, 0.95, 2.1, "#5f6468")
    for y in (1.15, 1.6, 2.02):
        o.block(22.41, 22.45, -46.0, -24.0, y, y + 0.04, "#6f7478")
    o.block(0.5, 4.6, -33.2, -29.4, -0.3, 2.1, "#4b5056", "#3c4147")                        # the bin store in dark sheet
    for t in (0.5, 1.87, 3.23, 4.6):
        o.block(t - 0.05, t + 0.05, -33.28, -29.35, -0.3, 2.15, "#9aa0a4")
    for n, (t, d) in enumerate(((7.6, -33.0), (9.6, -35.5), (6.2, -38.0), (10.8, -40.0))):       # young trees on the lawn
        o.block(t - 0.04, t + 0.04, d - 0.04, d + 0.04, 0, 1.6, "#7a6a55")
        k.shape(o, "bush", [t - 0.6, t + 0.6, d - 0.6, d + 0.6], 1.2, 3.2 + 0.3 * (n % 2), "#8fa85c", "#a6ba6c")
    k.done(o, 440237209, 22.9794725, 53.8430593, "Tył Domu Kultury z salą i parkingiem, Rynek Zygmunta Augusta 9", white, "#8a8d90", "#8a8d90",
           "the tower 6.8 x 6.7 m, 10.95 m high; the older front part of the mapped outline is gone (0 m above ground), so the car park reaches the wall.",
           "a plain white tower with a louvre and a glazed door, and beside it a hall of glass with red panels below; before them a car park of grey blocks, white lamps, a lawn with young trees towards ul. Kościelna and a low white wall with "
           "a mesh fence along the neighbour. The big letters on the tower are left out on purpose. Seen: all of it from ul. Kościelna (October 2023). Markings, planters and the exact spots of lamps and trees are estimates.",
           "the rebuilding of the culture house, after 2010 by its finish.")

    # the two low shop houses on Skorupki
    o = _School()
    orange, clay, tile = "#dd9a5c", "#b9674a", "#85594a"
    o.body(0, 16.2, 0.3, 7.5, 4.1, plinth_m=0.65, color=orange)
    o.roof("gable", "parallel", (0, 16.2, 0.3, 7.5), 4.2, 6.2, 0.35, color=tile, gable=orange, verge_m=0.05)
    o.box("front", 0.3, 0, 16.2, 0, 0.03, 0.65, 1.75, clay)
    o.box("front", 0.3, 0, 16.2, 0, 0.3, 4.0, 4.2, "#5d4338")
    for at, w, low in ((2.0, 2.0, 1.15), (5.3, 1.5, 1.15), (10.2, 1.15, 1.35), (12.1, 1.15, 1.35), (14.7, 1.3, 1.15)):
        pane(o, "front", 0.3, at - w / 2, at + w / 2, low, 3.2, "#f3f1eb", panes=1 if w > 1.4 else 2, casing="#f3f1eb", wide=0.2)
    leaf(o, "front", 0.3, 7.5, 1.1, 0.35, 3.0, "#5a4a42", "#f3f1eb")
    o.box("front", 0.3, 7.3, 8.8, 0, 0.5, -0.3, 0.2, "#a5533f")
    k.many(o, "back", 7.5, [2.4, 5.6, 9.0, 12.4], 1.1, [1.2], 1.4, WHITE)
    for a, b in ((8.6, 10.2), (10.6, 12.2)):                                                 # red and white street rails
        for t in (a, b):
            for n in range(4):
                o.block(t - 0.04, t + 0.04, -1.45, -1.37, 0.25 * n - 0.1, 0.25 * n + 0.15, ("#c0392b", "#f0efeb")[n % 2])
        for y in (0.5, 0.9):
            for n in range(4):
                o.block(a + (b - a) * n / 4, a + (b - a) * (n + 1) / 4, -1.44, -1.38, y - 0.04, y + 0.04, ("#c0392b", "#f0efeb")[n % 2])
    stack(o, 11.0, 4.6, 5.6, 7.1, (0.9, 0.6), "#8a5244")
    k.done(o, 244870388, 22.9790955, 53.8428290, "Niski pomarańczowy dom ze sklepami, Rynek Zygmunta Augusta 11a", orange, tile, "#4a332c",
           "16.2 x 7.2 m, eaves 4.2 m, ridge 6.2 m along the street.", "one storey in orange plaster with a clay-red band below, a dark plinth, deep white window frames and a brown tiled roof. Seen: the whole front from ul. ks. Skorupki "
           "(September 2024). The painted figures and the boards are left out on purpose; the yard side is an estimate.", "1900 to 1950 by its low form, plastered later.")
    o = _School()
    cream, tile, wood = "#e9e0cb", "#b0604a", "#8a5a38"
    o.body(0, 20.7, 0.3, 10.2, 4.2, plinth_m=0.5, color=cream)
    o.roof("gable", "parallel", (0, 20.7, 0.3, 10.2), 4.3, 7.3, 0.35, color=tile, gable="#d5cfc0", verge_m=0.08)
    for at, w, low in ((1.9, 0.8, 1.0), (5.0, 2.5, 0.55), (14.0, 2.5, 0.55), (18.2, 2.5, 0.55)):
        pane(o, "front", 0.3, at - w / 2, at + w / 2, low, 3.2, wood, panes=1 if w < 1 else 2, transom=0.82)
        o.box("front", 0.3, at - w / 2 - 0.08, at + w / 2 + 0.08, 0, 0.16, low - 0.1, low - 0.02, "#a5533f")
    pane(o, "front", 0.3, 8.1, 10.7, 0.15, 3.2, wood, panes=3, transom=0.8)
    o.box("front", 0.3, 0, 20.7, 0, 0.16, 4.1, 4.25, "#8a4a38")
    for t in (0.1, 20.6):
        o.box("front", 0.3, t - 0.06, t + 0.06, 0.03, 0.15, 0, 4.1, "#a5533f")
    o.box("right", 20.7, 0.5, 4.6, 0, 0.04, -0.1, 0.75, "#c98a68")
    o.block(20.75, 21.2, 4.8, 6.2, -0.3, 1.2, "#d8d6cf", "#c5c2ba")
    k.many(o, "back", 10.2, [2.8, 7.0, 11.6, 16.0], 1.2, [1.2], 1.4, WHITE)
    stack(o, 7.2, 5.6, 6.8, 8.2, (0.9, 0.6), "#a5573f")
    k.ground(o, -10.0, 20.5, 10.4, 17.0, SETT)
    k.done(o, 244870387, 22.9793217, 53.8427347, "Niski kremowy dom ze sklepem, Rynek Zygmunta Augusta 11b", cream, tile, "#b08a68",
           "20.7 x 9.9 m, eaves 4.3 m, ridge 7.3 m along the street.", "one storey in rough cream plaster with a sand-brown plinth, wide shop windows in brown timber and a bright tiled roof; the gable towards ul. Kościelna is bare. "
           "Seen: the front and the gable (September 2024). The shop's boards and the painted advertisement are left out on purpose; the yard side is an estimate.", "1900 to 1950 by its form, refitted later.")

    # the old house at the corner of Wojska Polskiego
    o = _School()
    wall, trim, tin = "#b5aa92", "#c4baa3", "#6a5a52"
    o.body(0, 12.1, 0, 8.0, 8.8, plinth_m=0.7, color=wall)
    o.body(12.0, 20.2, 0, 16.2, 8.8, plinth_m=0.7, color=wall)
    k.shape(o, "prism", [20.2, 22.3, 0, 16.2], -0.3, 8.8, wall, plan_m=[(20.1, 0), (22.3, 2.1), (22.3, 16.2), (20.1, 16.2)])
    k.tent(o, "tent", [-0.3, 13.0, -0.35, 8.3], 8.8, 10.0, wall, tin, [(-0.2, -0.35), (14.5, -0.35), (14.5, 8.35), (-0.2, 8.35)], [(0.6, 4.0), (14.5, 4.0)])
    k.tent(o, "tent", [11.8, 22.6, -0.35, 16.5], 8.8, 10.9, wall, tin, [(11.8, -0.35), (20.3, -0.35), (22.65, 2.0), (22.65, 16.5), (11.8, 16.5)], [(17.2, 5.0), (17.2, 14.0)])
    for a, b, y, c in ((0, 20.2, 8.45, 0.2), (0, 20.2, 8.2, 0.1), (0, 20.2, 4.55, 0.12), (0, 20.2, 4.3, 0.06)):
        o.box("front", 0, a, b, 0, c, y, y + 0.14, trim)
        o.box("right", 22.3, 2.1, 16.2, 0, c, y, y + 0.14, trim)
        k.shape(o, "panel", [20.2, 22.3, 0, 2.1], y, y + 0.14, trim, line_m=[[20.2, 0], [22.3, 2.1]], outline_m=[[0, y], [2.97, y], [2.97, y + 0.14], [0, y + 0.14]], reach_m=[0, c])
    for n, t in enumerate((1.6, 4.4, 7.2, 10.1, 13.0, 15.9, 18.6)):
        boarded = n in (0, 5)
        low = 5.3 if n == 3 else 5.75
        pane(o, "front", 0, t - 0.55, t + 0.55, low, 7.6, "#dcd8cc", panes=2, transom=0.68, casing=trim, wide=0.16)
        o.box("front", 0, t - 0.8, t + 0.8, 0, 0.2, 7.8, 7.95, trim)
        pane(o, "front", 0, t - 0.55, t + 0.55, 1.45, 3.4, "#dcd8cc", panes=2, transom=0.68, casing=trim, wide=0.12)
        if boarded:
            o.box("front", 0, t - 0.5, t + 0.5, 0.05, 0.14, 1.5, 2.8, "#cdb98a")
        o.box("front", 0, t - 0.35, t + 0.35, 0, 0.03, 0.1, 0.5, "#8a7f6c")
    o.block(8.2, 12.0, -1.15, 0, 5.0, 5.18, "#5a5148", "#6a6158")
    for s in (8.6, 10.1, 11.6):
        k.shape(o, "loft", [s - 0.05, s + 0.05, -0.95, 0], 4.2, 5.0, "#3a3532", axis="d", ends_m=[[s - 0.05, s + 0.05, 4.9, 5.0], [s - 0.05, s + 0.05, 4.2, 4.35]], caps=[True, True])
    for y in (5.25, 6.1):
        o.box("front", 0, 8.25, 11.95, 1.08, 1.13, y, y + 0.05, "#3a3532")
    for n in range(26):
        t = 8.3 + 3.6 * n / 25
        o.box("front", 0, t - 0.015, t + 0.015, 1.09, 1.12, 5.2, 6.12, "#3a3532")
        if n % 3 == 1:
            o.box("front", 0, t - 0.09, t + 0.09, 1.09, 1.12, 5.6, 5.78, "#3a3532")
    for t in (8.27, 11.93):
        for n in range(6):
            o.block(t - 0.015, t + 0.015, -0.15 - 0.17 * n, -0.12 - 0.17 * n, 5.2, 6.12, "#3a3532")
        o.block(t - 0.02, t + 0.02, -1.1, 0, 6.08, 6.14, "#3a3532")
    for low, high in ((1.45, 3.4), (5.75, 7.6)):
        for a, b, tint, out in ((0.85, 2.1, trim, 0.06), (0.95, 2.0, "#dcd8cc", 0.08), (1.03, 1.92, "#4a555b", 0.1)):
            k.shape(o, "panel", [20.2, 22.3, 0, 2.1], low, high, tint, line_m=[[20.2, 0], [22.3, 2.1]], outline_m=[[a, low], [b, low], [b, high], [a, high]], reach_m=[0, out])
        for d in (4.2, 7.4, 10.6, 13.8):
            pane(o, "right", 22.3, d - 0.55, d + 0.55, low, high, "#dcd8cc", panes=2, transom=0.68, casing=trim, wide=0.14)
    k.many(o, "back", 8.0, [2.0, 5.2, 8.6], 1.1, [1.5, 5.7], 1.7, "#dcd8cc")
    k.wing(o, 0.2, 8.0, 8.0, 16.0, 6.0, 4.6, "#a89c86", tin, plinth=0.3)
    for t, d, top in ((3.4, 4.6, 11.0), (9.0, 4.4, 11.2), (17.0, 9.6, 12.2)):
        stack(o, t, d, 9.4, top, (1.2, 0.7), "#a5573f")
    k.done(o, 1555086835, 22.9788622, 53.8428804, "Stara kamienica na rogu, ul. ks. Skorupki 2", wall, tin, "#8f866f",
           "a street wing 20.2 x 8 m, eaves 8.8 m, low ridge at 10 m, and a deeper part 10.3 x 16.2 m on the corner, ridge 10.9 m; the corner is cut off by 3 m.",
           "an unrestored two-storey town house in weathered grey-beige plaster: cornices and string courses, seven windows in moulded frames with straight hoods, an iron balcony on brackets in the middle and a cut corner. Some windows are "
           "boarded up. The paint on the walls is left out on purpose. Seen: the front on ul. ks. Skorupki (September 2024). The corner, the side on ul. Wojska Polskiego and the rear are estimates.",
           "1880 to 1914 by its form.")

    # the sheds and garages behind Rynek 1 to 7
    grey, felt = "#b8b4aa", "#7f7c78"
    o = _School()
    k.wing(o, 8.8, 14.1, 0, 10.4, 5.0, 5.9, "#c9c3b5", felt, plinth=0.15, across=True)
    k.wing(o, 0, 8.6, 0, 4.8, 2.7, 3.1, grey, "#8a8d90", plinth=0.15)
    k.wing(o, -1.2, 6.0, -6.4, -1.4, 3.9, 4.1, "#d5d1c6", "#a9acae", plinth=0.15)
    for a in (9.2, 11.8):
        o.box("front", 0, a, a + 2.2, 0, 0.05, 0.05, 2.4, "#7a5a44", pattern="timber_upright")
    for a in (0.4, 3.2, 6.0):
        o.box("front", -6.4 if a < 5 else 0, a - 0.9 if a < 5 else a, a + 1.5 if a < 5 else a + 2.3, 0, 0.05, 0.05, 2.2, ("#5f6f5a", "#8a857a", "#7a5a44")[int(a) % 3], pattern="timber_upright")
    k.many(o, "right", 14.1, [2.6, 7.6], 1.2, [3.2], 0.9, WHITE)
    k.ground(o, 14.4, 30.0, -8.0, 11.0, SETT)
    k.done(o, 440237057, 22.9802958, 53.8435630, "Garaże i składy, podwórko za Rynkiem Zygmunta Augusta 5", "#c9c3b5", felt, "#8a857c",
           "a block 5.3 x 10.4 m rising from 5.0 to 5.9 m, sheds 8.6 x 4.8 m and 7.2 x 5 m, 3 to 4 m high.",
           "a cluster of garages and stores." + HIDDEN, "1960 to 1995 by its roofs.")
    k.shed(1106006197, 22.9804137, 53.8435582, "Garaż w podwórku za Rynkiem Zygmunta Augusta 4", (7.6, 6.3, 3.0, 3.5), grey, felt, doors=((1.9, 2.6, 2.3), (5.5, 2.6, 2.3)), color="#6f7377")
    k.shed(440236583, 22.9806385, 53.8435649, "Garaż przy podwórku ul. Kościelnej 2", (10.4, 6.3, 3.0, 4.0), "#cfc7b6", "#8a5244", doors=((2.0, 2.5, 2.3), (5.2, 2.5, 2.3)), windows=((8.6, 1.2, 1.1, 2.1),), color="#7a5a44")
    k.shed(440236255, 22.9804259, 53.8437243, "Oficyna za Rynkiem Zygmunta Augusta 2", (4.5, 12.4, 3.1, 3.5), "#d8cfbd", felt, doors=((3.4, 0.95, 2.1),), windows=((1.5, 1.2, 1.1, 2.3),))
    k.shed(440237587, 22.9804740, 53.8437592, "Oficyna za Rynkiem Zygmunta Augusta 1", (5.2, 15.8, 5.1, 5.7), "#cfcabd", felt, doors=((1.2, 0.95, 2.1),), windows=((3.6, 1.2, 1.1, 2.4), (1.4, 1.2, 3.4, 4.5), (3.6, 1.2, 3.4, 4.5)))

    # behind Rynek 12 to 17
    o = _School()
    wall, felt = "#c9bda6", "#6b5f5a"
    o.body(0.3, 22.4, 0.6, 6.1, 7.5, plinth_m=0.3, color=wall)
    o.body(22.4, 35.4, 0.1, 6.8, 7.4, plinth_m=0.3, color="#b9b3a4")
    for a, b, d0, d1, y0, y1 in ((0.2, 22.4, 0.5, 6.3, 9.2, 7.6), (22.4, 35.5, 0.0, 7.0, 9.1, 7.4)):
        k.shape(o, "loft", [a, b, d0, d1], 7.2, 9.3, wall, felt, axis="d", ends_m=[[a, b, 7.2, y0], [a, b, 7.2, y1]], caps=[True, True])
    k.many(o, "back", 6.1, [2.6 + 3.2 * n for n in range(6)], 1.2, [1.3, 4.6], 1.6, WHITE)
    k.many(o, "back", 6.8, [24.4, 27.6, 33.6], 1.2, [1.3, 4.6], 1.6, WHITE)
    o.box("back", 6.8, 29.2, 31.8, 0, 0.05, 0.05, 2.7, "#6f5a48", pattern="timber_upright")
    leaf(o, "back", 6.1, 10.3, 1.0, 0.2, 2.3, "#6a4634", WHITE)
    k.ground(o, 2.0, 35.0, 7.2, 24.0, SETT)
    for n, tint in enumerate(("#9aa7b0", "#c9c3b5", "#9aa7b0", "#b5bcc0", "#9aa7b0", "#c2c6c4")):                # the striped roof of the shelter in the yard
        o.block(24.0, 34.0, 16.4 + 0.9 * n, 17.3 + 0.9 * n, 2.75, 2.87, tint, tint)
    for t in (24.2, 29.0, 33.8):
        for d in (16.6, 21.6):
            o.block(t - 0.06, t + 0.06, d - 0.06, d + 0.06, -0.3, 2.78, "#6a6f73")
    k.done(o, 440236339, 22.9776988, 53.8430312, "Długa oficyna za Rynkiem Zygmunta Augusta 13", wall, felt, "#8a7f6c",
           "35.5 x 6.8 m, one slope from a party wall 9.2 m high down to 7.4 m over the yard.", "a long two-storey wing with a single slope, as old yard wings have; beside it a paved yard with an open shelter under striped sheets. "
           "Seen: the roof and the yard on the satellite view only." + HIDDEN, "1900 to 1960 by its form.")
    k.shed(440237672, 22.9779381, 53.8430132, "Oficyna za Rynkiem Zygmunta Augusta 14", (20.6, 5.6, 5.0, 6.6), "#d3cab6", felt, doors=((9.4, 1.0, 2.2),), windows=((2.6, 1.2, 1.1, 2.5), (6.0, 1.2, 1.1, 2.5), (12.6, 1.2, 1.1, 2.5), (16.4, 1.2, 1.1, 2.5)), age="1900 to 1960 by its form.")
    k.shed(440236954, 22.9772790, 53.8434079, "Pawilon w podwórku za Rynkiem Zygmunta Augusta 17", (12.3, 9.5, 3.4, 3.8), "#c5c0b4", felt, doors=((2.2, 1.8, 2.3),), windows=((6.0, 2.0, 1.0, 2.4), (9.6, 2.0, 1.0, 2.4)))
    o = _School()
    sand, dark, glass = "#d9cfba", "#4a4e52", "#5c4a42"
    o.body(6.1, 24.4, 0.0, 6.4, 4.2, plinth_m=0.2, color=sand)
    o.body(0.0, 6.2, 2.1, 8.4, 4.2, plinth_m=0.2, color=sand)
    o.block(5.6, 24.8, -0.9, 6.8, 4.15, 4.55, dark, "#7f7c78")
    o.block(-0.3, 6.3, 1.7, 8.7, 4.15, 4.55, dark, "#7f7c78")
    for n in range(5):
        pane(o, "front", 0.0, 7.0 + 3.4 * n, 9.4 + 3.4 * n, 0.6, 3.0, glass, panes=2, transom=0.75)
    leaf(o, "front", 0.0, 9.6, 0.7, 0.1, 2.5, "#4a4e52", glass)
    pane(o, "front", 2.1, 1.2, 4.8, 0.6, 3.0, glass, panes=3, transom=0.75)
    k.done(o, 440237296, 22.9769424, 53.8435545, "Parterowy pawilon przy dworcu, Rynek Zygmunta Augusta 17a", sand, "#7f7c78", "#8a857c",
           "18.3 x 6.4 m and 6.2 x 6.3 m, flat, 4.5 m high.", "a flat single-storey pavilion by the bus station with a deep eaves board and shop windows. Seen: the roof on the satellite view; the colours and the windows are estimates. Signs are left out.",
           "1965 to 1990 by its form.")
    return [e for e in k.E]


# --------------------------------------------------------------------------------------------- the corner of the market and Mostowa
def _market_corner(h, today):
    k = _kit(h, today)
    pane, leaf, stack = k.pane, k.leaf, k.stack
    o = k.new_house()
    upper, lower, trim, tile, brick = "#c9c5b6", "#dcc3ab", "#f0ede6", "#b8604a", "#a5523f"
    W, D, d1 = 15.4, 21.7, 12.4
    o.body(0.1, W, 0, d1, 8.8, plinth_m=1.25, color=upper)
    o.body(7.7, W, d1 - 0.1, D, 8.8, plinth_m=1.25, color=upper)
    k.tent(o, "tent", [-0.1, W + 0.35, -0.35, d1 + 0.35], 8.9, 11.4, upper, tile, [(0.1, -0.35), (W + 0.35, -0.35), (W + 0.35, d1 + 0.35), (0.1, d1 + 0.35)], [(0.1, 6.1), (W - 4.0, 6.1)])
    o.roof("gable", "perpendicular", (7.7, W, 6.0, D), 8.9, 11.4, 0.35, color=tile, gable=upper, verge_m=[0.0, 0.15])
    for side, line, a, b in (("front", 0, 0.1, W), ("right", W, 0, D)):
        o.box(side, line, a, b, 0, 0.02, 1.25, 4.75, lower)
        o.box(side, line, a, b, 0, 0.06, -0.3, 1.25, brick, pattern="brick")
        for y, out, t in ((1.25, 0.09, 0.08), (4.75, 0.1, 0.12), (5.75, 0.08, 0.1), (8.3, 0.14, 0.2), (8.55, 0.28, 0.25)):
            o.box(side, line, a, b, 0, out, y, y + t, trim)

    def window(side, line, at, low, high, head=True, w=1.1):
        pane(o, side, line, at - w / 2, at + w / 2, low, high, WHITE, panes=1, transom=0.72, casing=trim, wide=0.14)
        if head:
            o.box(side, line, at - 0.8, at + 0.8, 0, 0.12, high + 0.16, high + 0.28, trim)
            o.box(side, line, at - 0.5, at + 0.5, 0, 0.14, high + 0.28, high + 0.4, trim)
            o.box(side, line, at - 0.18, at + 0.18, 0, 0.17, high + 0.16, high + 0.48, trim)
    for n in range(6):
        t = 1.5 + 2.45 * n
        window("front", 0, t, 6.05, 7.7)
        if n:
            window("front", 0, t, 2.1, 3.95, head=False)
        if n > 1:
            o.box("front", 0, t - 0.35, t + 0.35, 0.05, 0.1, 0.25, 0.8, "#3a3532")
    leaf(o, "front", 0, 0.95, 1.15, 0.95, 3.6, "#d8d6cf", WHITE)
    for n in range(5):
        o.box("front", 0, 0.3 - 0.1 * (4 - n), 2.8 + 0.1 * (4 - n), 0, 0.7 + 0.3 * (4 - n), -0.4, 0.19 * (n + 1), brick)
    for n, d in enumerate((1.9, 4.6, 7.5, 10.8, 14.3, 17.2, 20.0)):
        window("right", W, d, 6.05, 7.7, w=0.8 if n == 3 else 1.15)
        if n != 4:
            window("right", W, d, 2.1, 3.95, head=False)
            o.box("right", W, d - 0.45, d + 0.45, 0.05, 0.1, 0.25, 0.85, "#3a3532")
            for s in range(5):
                o.box("right", W, d - 0.4 + 0.2 * s - 0.015, d - 0.4 + 0.2 * s + 0.015, 0.1, 0.14, 0.2, 0.9, "#1f1d1c")
    leaf(o, "right", W, 13.75, 1.1, 0.1, 2.7, "#e4e2dc", WHITE)
    pane(o, "right", W, 13.8, 14.8, 2.8, 4.0, WHITE, panes=1)
    for side, line, a in (("front", 0, 0.25), ("right", W, 0.25), ("right", W, D - 0.25)):
        o.box(side, line, a - 0.07, a + 0.07, 0.04, 0.18, 0, 8.6, "#8a4a38")
    k.many(o, "left", 7.7, [14.6, 18.4], 1.1, [2.1, 6.05], 1.6, WHITE)
    k.many(o, "back", D, [9.8, 13.2], 1.1, [2.1, 6.05], 1.6, WHITE)
    k.many(o, "back", d1, [2.2, 5.4], 1.1, [2.1, 6.05], 1.6, WHITE)
    for t, d in ((4.0, 5.6), (9.2, 5.2), (11.2, 16.6)):
        stack(o, t, d, 10.6, 12.6, (1.3, 0.7), "#b5573f")
    k.done(o, 244830640, 22.9802526, 53.8441714, "Narożna kamienica, Rynek Zygmunta Augusta (róg Mostowej)", upper, tile, brick,
           "a market wing 15.3 x 12.4 m and a wing 21.7 m long on ul. Mostowa, eaves 8.9 m, ridge 11.4 m, hipped at the corner.",
           "a two-storey corner house: peach plaster below and grey above, white string courses, windows with stepped white hoods and keystones, a brick plinth with barred cellar windows and a bright tiled roof with brick chimneys. "
           "Seen: both street fronts (September 2024). Banners and office plates are left out on purpose; the yard sides are estimates.", "1880 to 1939 by its form, renovated after 1990.")
    return [e for e in k.E]


# --------------------------------------------------------------------------------------------- Kościuszki, Kopernika, Szkolna and the yards towards Młyńska
def _north(h, today):
    k = _kit(h, today)
    _School, pane, leaf, stack, shed = k.new_house, k.pane, k.leaf, k.stack, k.shed

    # the pink, white and green shop row on Kościuszki
    o = _School()
    pink, white, green, felt = "#dba79b", "#f2efe9", "#b9d69a", "#77746e"
    L, D, H = 38.2, 7.1, 6.5
    o.body(0, L, 0, D, H - 0.1, plinth_m=0.35, color=pink)
    o.block(-0.15, L + 0.15, -0.2, D + 0.15, H - 0.12, H + 0.05, "#5d4a44", felt)
    o.box("front", 0, 20.6, L, 0, 0.02, 0.35, 3.3, white)                                     # the painted fields: white below, green circles
    o.box("right", L, 0, D, 0, 0.02, 0.35, H - 0.12, white)
    o.box("front", 0, 19.6, 22.4, 0, 0.025, 0.35, 4.1, green)

    def disc(side, line, at, low, r, color, out, a0=0.0, a1=pi, cut=None):
        pts = [(at + r * cos(a0 + (a1 - a0) * n / 16), low + r * sin(a0 + (a1 - a0) * n / 16)) for n in range(17)]
        if cut:
            pts = [(min(max(x, cut[0]), cut[1]), min(y, cut[2])) for x, y in pts]
        o.shape(side, line, pts + ([(at, low)] if a1 - a0 < pi - 0.01 else []), color, out=out, rows=14)
    disc("front", 0, 27.6, 0.35, 3.1, green, 0.03)
    disc("front", 0, L, 0.35, 4.6, green, 0.03, pi / 2, pi)
    disc("right", L, 0.0, 0.35, 4.6, green, 0.03, 0, pi / 2)
    disc("front", 0, L, 3.4, 2.9, "#e3bcae", 0.024, pi / 2, pi)
    cols = [2.0, 5.3, 8.6, 11.9, 15.2, 18.1, 24.0, 27.6, 31.2]
    for n, t in enumerate(cols):
        pane(o, "front", 0, t - 1.15, t + 1.15, 4.05, 5.85, WHITE if n < 6 else "#8f9296", panes=3)
        o.box("front", 0, t - 1.25, t + 1.25, 0, 0.12, 3.93, 4.05, "#5d4a44")
        pane(o, "front", 0, t - 1.15, t + 1.15, 1.0, 3.0, WHITE, panes=3)
        o.box("front", 0, t - 1.25, t + 1.25, 0, 0.14, 0.86, 0.98, "#5d4a44")
    o.box("front", 0, 20.2, 21.8, 0, 0.04, 0.35, 2.9, "#e8d9a0")
    leaf(o, "front", 0, 20.5, 1.0, 0.4, 2.6, "#5f8a4a", "#5f8a4a")
    k.stairs(o, "front", 0, 20.0, 22.0, 1.0, 0.35, 2)
    pane(o, "right", L, 2.6, 4.6, 0.7, 2.8, "#7a4a3a", panes=2)
    k.shape(o, "loft", [L, L + 1.1, 1.6, 5.8], 2.9, 3.6, "#b0604a", axis="t", ends_m=[[1.6, 5.8, 3.4, 3.55], [1.6, 5.8, 2.95, 3.08]], caps=[True, True])
    o.block(L, L + 3.4, 0.4, 5.6, -0.4, 0.75, "#b0aca3", "#a88a78")
    for n in range(3):
        o.block(L + 3.4 + 0.35 * n, L + 3.75 + 0.35 * n, 0.4, 5.6, -0.4, 0.56 - 0.19 * n, "#b0aca3", "#c2beb5")
    o.rail("front", 0.45, L + 0.1, L + 3.3, 0.0, 0.75, "#8f9296", 1.0, 0.8)
    k.many(o, "back", D, [3.0 + 5.2 * n for n in range(7)], 1.6, [1.2, 4.2], 1.3, WHITE)
    k.ground(o, L + 0.2, 52.0, 0.0, 9.5, "#b59a8c")
    k.done(o, 291376848, 22.9769336, 53.8451064, "Kolorowy pawilon ze sklepami, ul. Kościuszki", pink, felt, "#a39d92",
           "38.2 x 7.1 m, flat, 6.5 m high.", "a long two-storey shop row of the 1970s type, painted pink above with white fields and big green half circles, rows of three-part windows with dark sills, and a platform with steps at the end towards the market. "
           "Seen: the street front and the end wall (September 2024). Banners and pictures on the glass are left out on purpose; the rear is an estimate.", "1965 to 1985 by its form, painted later.")
    o = _School()
    yellow, grey, sheet = "#cdb184", "#b9babd", "#c3cacb"
    o.body(0, 48.2, 0, 8.6, 7.7, plinth_m=0.3, color=yellow, pattern="brick")
    k.shape(o, "loft", [-0.2, 48.4, -0.25, 8.8], 7.4, 9.3, yellow, sheet, axis="d", ends_m=[[-0.2, 48.4, 7.4, 7.85], [-0.2, 48.4, 7.4, 9.3]], caps=[True, True])
    o.block(27.2, 32.6, 3.4, 8.5, 8.0, 11.6, yellow, felt)
    o.j.blocks[-1]["pattern"] = "brick"
    for side, line, a, b in (("right", 48.2, 0, 8.6), ("front", 0, 30.0, 48.2)):
        o.box(side, line, a, b, 0, 0.04, 0.3, 3.9, grey)
    leaf(o, "right", 48.2, 1.0, 1.7, 0.1, 2.4, "#4a4e52", WHITE)
    pane(o, "right", 48.2, 3.4, 4.6, 1.3, 2.4, "#4a4e52")
    leaf(o, "right", 48.2, 5.5, 1.5, 0.1, 2.4, "#7a4a3a", "#7a4a3a")
    for y in (4.6, 6.2):
        pane(o, "right", 48.2, 2.9, 4.3, y, y + 0.6, "#5d4334", panes=2)
    k.many(o, "front", 0, [2.4 + 3.6 * n for n in range(13)], 1.5, [1.2, 5.0], 1.3, "#5d4334")
    k.wing(o, 12.2, 18.6, -2.9, 0, 5.6, 6.1, yellow, felt)
    k.wing(o, 25.6, 33.6, -4.6, 0, 3.2, 4.0, "#a5654f", "#5d4a44", skin="brick")
    k.done(o, 440236838, 22.9770735, 53.8451889, "Magazyn z żółtej cegły w podwórku, ul. Kościuszki", yellow, sheet, "#8a857c",
           "48.2 x 8.6 m, one slope of pale sheet from 7.8 to 9.3 m, a block to 11.6 m in the middle.", "a long store of sand-yellow brick behind the shop row, its ground floor plastered grey, with small windows in pairs. "
           "Seen: the end wall between the shops and the yard of the Napoleon house (September 2024). The long sides are hidden and estimated.", "1955 to 1980 by its brick.")
    shed(440236504, 22.9767966, 53.8451122, "Parterowy sklep, ul. Kościuszki", (25.0, 6.2, 3.1, 2.8), "#dfc08c", "#8a8d90", windows=((4.2, 2.6, 1.1, 2.4), (12.4, 2.6, 1.1, 2.4), (21.0, 1.6, 1.1, 2.4)),
         doors=((23.2, 1.0, 2.2),), color="#5a2f3a", note=" The flat front stands a little higher.",
         more=lambda o: (o.box("front", 0.1, 0.1, 24.9, 0, 0.06, -0.3, 0.75, "#7a3f48"), o.box("front", 0.1, 0.0, 25.0, 0, 0.25, 3.0, 3.18, "#6a4a42"),
                         [o.box("front", 0.1, t - w / 2 - 0.2, t + w / 2 + 0.2, 0, 0.035, 0.9, 2.6, "#5a2f3a") for t, w in ((4.2, 2.6), (12.4, 2.6), (21.0, 1.6))]),
         seen=" Seen: the whole street front in ochre plaster with a wine-red base and framed windows (September 2024). The boards are left out on purpose; the yard side is an estimate.")

    # the hotel's long wing on Kopernika
    o = _School()
    lilac, trim, roof, wood = "#d9d8de", "#f4f3f0", "#4a4f56", "#8a5238"
    L, D, E0 = 49.6, 9.3, 8.9
    o.body(1.2, L, 0.2, D, E0 - 0.15, plinth_m=0.9, color=lilac)
    k.shape(o, "prism", [0.0, 7.2, 0.2, 6.5], -0.3, E0 - 0.15, lilac, plan_m=[(0.1, 0.3), (7.2, 0.2), (7.2, 6.5), (1.6, 5.2), (0.7, 4.1)])
    o.roof("gable", "parallel", (0.3, L, 0.2, D), E0, 10.4, 0.35, color=roof, gable=lilac, verge_m=0.05)
    o.box("front", 0.2, 0.2, L, 0, 0.05, 4.35, 5.15, "#c6c5cd")
    for y, t, out in ((4.15, 0.16, 0.14), (5.15, 0.14, 0.16), (8.0, 0.1, 0.08), (8.45, 0.3, 0.26)):
        o.box("front", 0.2, 0.2, L, 0, out, y, y + t, trim)
    for n in range(82):
        o.box("front", 0.2, 0.5 + 0.6 * n, 0.8 + 0.6 * n, 0, 0.2, 8.22, 8.42, trim)
    o.box("front", 0.2, 0.2, L, 0, 0.1, 0.82, 0.98, "#b9764a")
    for n in range(17):
        t = 2.0 + 2.87 * n
        pane(o, "front", 0.2, t - 0.55, t + 0.55, 5.6, 7.3, WHITE, panes=2, transom=0.7, casing=trim, wide=0.2)
        o.box("front", 0.2, t - 0.9, t + 0.9, 0, 0.2, 7.62, 7.74, "#5a5f66")
        o.box("front", 0.2, t - 0.82, t + 0.82, 0, 0.14, 7.5, 7.62, trim)
        for a, b, y0, y1 in ((-0.6, 0.6, 4.45, 4.5), (-0.6, 0.6, 5.0, 5.05), (-0.6, -0.55, 4.45, 5.05), (0.55, 0.6, 4.45, 5.05)):
            o.box("front", 0.2, t + a, t + b, 0.05, 0.09, y0, y1, trim)
        if n in (5, 6, 11):
            pane(o, "front", 0.2, t - 0.6, t + 0.6, 2.4, 3.3, wood, panes=2, casing=trim, wide=0.12)
        elif n in (3, 13):
            leaf(o, "front", 0.2, t - 0.55, 1.1, 0.5, 3.2, "#6a4030", trim)
            k.stairs(o, "front", 0.2, t - 0.9, t + 0.9, 1.0, 0.5, 3)
        else:
            pane(o, "front", 0.2, t - 0.5, t + 0.5, 1.15, 3.3, wood, panes=1, transom=0.8, casing=trim, wide=0.12)
    for t in (0.6, 16.4, 32.0, L - 0.2):
        o.box("front", 0.2, t - 0.07, t + 0.07, 0.04, 0.2, 0, 8.6, "#3c4147")
    o.rail("front", -0.05, 0.6, L - 0.3, 0.0, 9.05, "#3c4147", 0.3, 0.5)
    k.many(o, "back", D, [3.4 + 4.1 * n for n in range(12)], 1.1, [1.3, 5.6], 1.6, WHITE)
    k.done(o, 241440047, 22.9761738, 53.8444548, "Długie skrzydło hotelu, ul. Kopernika", lilac, roof, "#a9a59c",
           "49.6 x 9.1 m, eaves 8.9 m, a low roof to 10.4 m, the market end at a slant.", "a long two-storey house in pale lilac-grey: a white string course with a row of framed panels, a toothed cornice, windows under moulded hoods, brown French windows "
           "below and graphite sheet on the roof with a snow rail. Seen: the front on ul. Kopernika, the part around the middle from close by (September 2024); the pattern was carried on to both ends. The sign is left out on purpose; "
           "the rear is an estimate.", "1880 to 1939 by its form, rebuilt as a hotel after 2010.")

    # Szkolna 4A and the buildings joined to it
    o = _School()
    pale, clay = "#ded7c8", "#9a5a4c"
    o.body(0, 23.9, 0, 5.6, 5.5, plinth_m=0.3, color=pale)
    o.body(16.0, 23.9, 5.5, 18.8, 5.6, plinth_m=0.3, color=pale)
    k.shape(o, "loft", [-0.2, 16.1, -0.25, 5.8], 5.4, 6.8, pale, clay, axis="d", ends_m=[[-0.2, 16.1, 5.4, 6.7], [-0.2, 16.1, 5.4, 5.7]], caps=[True, True])
    k.shape(o, "loft", [16.0, 24.1, -0.25, 19.0], 5.4, 8.0, pale, clay, axis="t", ends_m=[[-0.25, 19.0, 5.4, 5.9], [-0.25, 19.0, 5.4, 7.9]], caps=[True, True])
    k.wing(o, 0.5, 8.0, 8.8, 18.6, 4.0, 6.9, "#cfc7b6", "#8a5244", across=True)
    k.many(o, "back", 5.6, [2.4, 5.6, 8.8, 12.0], 1.3, [1.2], 1.5, WHITE)
    k.many(o, "left", 16.0, [7.4, 10.6, 13.8, 17.0], 1.2, [1.2], 1.5, WHITE)
    o.box("back", 18.8, 17.6, 22.4, 0, 0.05, 0.05, 3.2, "#7a4a3a", pattern="timber_upright")
    k.ground(o, 8.2, 15.8, 5.8, 18.6, SETT)
    k.done(o, 440237636, 22.9763143, 53.8447659, "Zabudowania z podwórkiem, ul. Szkolna 4A", pale, clay, "#8a857c",
           "an L of 23.9 x 18.8 m, roofs of one slope from 5.7 to 7.9 m, a shed 7.5 x 9.8 m across the yard.", "workshops and stores around a small yard under brown-red sheet roofs." + HIDDEN, "1955 to 1990 by its roofs.")
    shed(440237437, 22.9765513, 53.8448719, "Magazyn w podwórku, ul. Kościuszki", (33.3, 8.4, 4.8, 4.2), "#c9a892", "#7a6a62", doors=((4.0, 2.8, 3.0), (12.0, 2.8, 3.0), (20.0, 2.8, 3.0)), windows=((26.0, 1.8, 1.4, 2.6), (30.4, 1.8, 1.4, 2.6)), color="#7a4a3a")
    o = _School()
    k.shell(o, 2.2, 10.5, 0, 10.2, 3.5, 7.1, "#ddd3bd", "#8a5244", "gable", "perpendicular", plinth=0.3)
    k.rest(o, 2.2, 10.5, 0, 10.2, [1.2])
    k.many(o, "front", 0, [4.4, 8.3], 1.2, [1.2], 1.4, WHITE)
    k.many(o, "front", 0, [6.35], 1.0, [4.6], 1.2, WHITE)
    k.done(o, 440237580, 22.9762958, 53.8448760, "Domek w podwórku, ul. Kościuszki", "#ddd3bd", "#8a5244", "#8a857c", o.size, "a small house with a steep roof." + HIDDEN, "1930 to 1970 by its form.")

    # the yards between the north row of the market and Młyńska
    brick, felt, plaster = "#b87860", "#77746e", "#cfc7b6"
    o = _School()
    k.wing(o, 6.6, 13.2, 10.6, 18.6, 4.9, 5.6, plaster, felt, plinth=0.15)
    k.wing(o, 0.2, 20.4, 5.2, 10.6, 2.9, 3.3, "#b8b4aa", "#8a8d90", plinth=0.15)
    k.wing(o, 2.2, 6.8, 0.2, 5.2, 4.2, 3.2, plaster, "#8a5244", plinth=0.15, across=True)
    for a in (8.2, 11.4, 14.6):
        o.box("front", 5.2, a, a + 2.5, 0, 0.05, 0.05, 2.3, ("#7a4a3a", "#5f6f5a", "#8a857a")[int(a) % 3], pattern="timber_upright")
    k.done(o, 440236428, 22.9787152, 53.8453506, "Garaże i przybudówki, podwórko przy ul. Młyńskiej 1-3", plaster, felt, "#8a857c", "a row 20 x 5.4 m about 3 m high with higher parts to 5.6 m.",
           "a cluster of garages and extensions between the market and ul. Młyńska." + HIDDEN, "1950 to 1995 by its roofs.")
    o = _School()
    o.body(0.2, 14.0, 4.6, 12.0, 6.9, plinth_m=0.3, color="#d8cfbd")
    o.body(7.2, 14.0, 12.0, 21.0, 6.9, plinth_m=0.3, color="#d8cfbd")
    o.body(4.0, 14.0, 19.6, 24.6, 9.0, plinth_m=0.3, color="#d8cfbd")
    for a, b, c, d, y in ((0.1, 14.1, 4.5, 12.1, 7.15), (7.1, 14.1, 12.0, 19.6, 7.15), (3.9, 14.1, 19.5, 24.7, 9.2)):
        o.block(a, b, c, d, y - 0.25, y, "#8a8d90", felt)
    k.many(o, "front", 4.6, [2.4, 5.6, 8.8, 12.0], 1.2, [1.2, 4.4], 1.5, WHITE)
    k.many(o, "left", 7.2, [14.0, 17.2], 1.2, [1.2, 4.4], 1.5, WHITE)
    k.many(o, "right", 14.0, [7.0, 10.2, 13.4, 16.6], 1.2, [1.2, 4.4], 1.5, WHITE)
    leaf(o, "left", 7.2, 15.2, 1.0, 0.2, 2.3, "#6a4634", WHITE)
    stack(o, 12.0, 9.0, 6.9, 8.4, (0.9, 0.6), "#a5573f")
    k.done(o, 440236382, 22.9791331, 53.8450514, "Piętrowa oficyna za Rynkiem Zygmunta Augusta 33", "#d8cfbd", felt, "#8a857c", "a wing 14 x 24.6 m over all, flat, 7.15 m high and 9.2 m next to the market house.",
           "a two-storey yard wing with a flat roof." + HIDDEN, "1930 to 1985 by its form.")
    row = ((2.2, 2.4, 2.3), (5.4, 2.4, 2.3), (8.6, 2.4, 2.3), (11.8, 2.4, 2.3))
    shed(440236850, 22.9790111, 53.8451828, "Garaże w podwórku przy ul. Młyńskiej 4", (15.6, 6.5, 3.6, 3.9), "#c5c0b4", felt, doors=row, color="#7a4a3a")
    shed(440236861, 22.9788537, 53.8450480, "Szopy w podwórku za Rynkiem Zygmunta Augusta 31", (15.4, 5.7, 2.6, 4.6), brick, "#8a5244", doors=((2.0, 1.2, 2.0), (6.0, 1.2, 2.0), (10.0, 1.2, 2.0), (13.6, 1.2, 2.0)), skin="brick", color="#5f5046")
    shed(440236970, 22.9791753, 53.8450885, "Garaże w podwórku przy ul. Młyńskiej 5", (14.4, 5.1, 4.2, 4.6), plaster, felt, doors=row, color="#5f6f5a")
    shed(440236817, 22.9792325, 53.8449112, "Szopy w podwórku za Rynkiem Zygmunta Augusta 34", (14.2, 6.7, 4.6, 3.5), brick, felt, doors=((2.2, 2.2, 2.3), (5.4, 1.1, 2.1), (8.6, 2.2, 2.3), (12.0, 1.1, 2.1)), skin="brick", color="#5f5046")
    shed(440236513, 22.9796211, 53.8447891, "Garaże za domem handlowym, Rynek Zygmunta Augusta 34", (13.6, 6.3, 5.3, 4.7), "#d1cabb", felt, doors=((2.2, 2.6, 2.8), (5.8, 2.6, 2.8), (9.4, 2.6, 2.8)), windows=((12.2, 1.2, 1.4, 2.5),), color="#6f7377")
    shed(1106006166, 22.9793224, 53.8448193, "Szopa w podwórku za Rynkiem Zygmunta Augusta 34", (6.4, 8.0, 2.6, 3.0), "#6f6052", felt, doors=((3.2, 2.4, 2.1),), skin="timber_upright", color="#5a4c40")
    shed(440236628, 22.9799557, 53.8445973, "Budynek gospodarczy za Rynkiem Zygmunta Augusta 39", (14.6, 6.1, 3.9, 4.8), brick, "#8a5244", doors=((2.2, 2.4, 2.3), (6.0, 1.1, 2.1), (12.4, 2.4, 2.3)), windows=((8.8, 1.0, 1.2, 2.1),), skin="brick", color="#6a4634")
    shed(440237280, 22.9800387, 53.8443927, "Oficyna za Rynkiem Zygmunta Augusta 41", (7.6, 23.2, 3.9, 4.5), "#d8cdb5", "#8a8d90", doors=((1.4, 1.0, 2.2),), windows=((4.6, 1.4, 1.1, 2.4),),
         more=lambda o: k.many(o, "left", 0.1, [3.0, 6.6, 10.2, 13.8, 17.4, 21.0], 1.2, [1.1], 1.4, WHITE), age="1930 to 1985 by its form.")
    shed(440236826, 22.9802343, 53.8444492, "Przybudówka w podwórku przy ul. Mostowej 1", (5.5, 14.1, 3.6, 4.8), plaster, "#8a5244", doors=((2.8, 2.4, 2.3),), color="#7a4a3a")
    shed(440236974, 22.9803699, 53.8445468, "Garaż w podwórku przy ul. Mostowej 1", (6.2, 8.3, 3.6, 3.9), "#c5c0b4", felt, doors=((3.1, 2.6, 2.3),), color="#6f7377")
    shed(440236609, 22.9775353, 53.8451570, "Przybudówka przy ul. Wierzbnej", (5.5, 8.4, 3.2, 3.7), plaster, felt, windows=((1.6, 1.4, 1.0, 2.3), (4.0, 1.4, 1.0, 2.3)))
    return [e for e in k.E]


# --------------------------------------------------------------------------------------------- the water sports base, its steps on the Netta and the skatepark
def _base(h, today):
    k = _kit(h, today)
    W, D = 48.7, 22.0
    wood, pale, line, roof, glass = "#c0a27f", "#b99b79", "#8d7359", "#6f7467", "#3d464c"
    o = k.new_house()
    M = lambda t, d: (W - t, D - d)  # noqa: E731  (measured from the drive; the front of the entry is the river side)

    def loft(t0, t1, e0, e1, color, top, **more):
        """A slice along the building between two sections [near, far, low, high], measured from the drive."""
        a, b = ([D - e[1], D - e[0], e[2], e[3]] for e in (e0, e1))
        k.shape(o, "loft", [W - t1, W - t0, 0, D], min(e0[2], e1[2]), max(e0[3], e1[3]), color, top, axis="t", ends_m=[b, a], caps=[True, True], **more)
    o.body(W - 30.0, W - 3.0, D - 12.5, D - 1.0, 3.8, plinth_m=0.1, color=wood, pattern="timber")
    n0 = lambda t: 22.3 - (t - 1.0) * 0.268  # noqa: E731  (the edge on the river side)
    cuts = [1.6, 9.0, 18.0, 27.0, 36.0, 40.0]
    high = lambda t: 4.0 + 1.35 * t / 48  # noqa: E731
    for a, b in zip(cuts, cuts[1:]):
        loft(a, b, [0.6, n0(a), -0.4, high(a)], [0.6, n0(b), -0.4, high(b)], wood, roof, pattern="timber")
    far = n0(40.0)
    loft(40.0, 44.5, [0.6, far, -0.4, high(40)], [0.6, far * 0.56, -0.4, high(44.5)], wood, roof, pattern="timber")
    loft(44.5, 50.0, [0.6, far * 0.56, -0.4, high(44.5)], [0.6, 1.0, 3.6, 5.6], wood, roof, pattern="timber")       # the bow towards the jetty
    loft(-3.5, 1.6, [0.8, 17.0, -0.4, 0.05], [0.6, 19.6, -0.4, 4.0], pale, pale)                                     # the end wall leans like a slope
    loft(-2.6, 1.6, [22.2, 23.4, 3.4, 4.05], [18.6, 22.3, -0.2, 4.02], pale, roof, pattern="timber")                  # the bow over the footpath
    for s in range(9):                                                                                                 # joints of the boards on the slope
        q = (s + 0.5) / 9
        t = -3.5 + 5.1 * q
        loft(t - 0.03, t + 0.03, [0.9, 17.0 + 2.5 * q, 4.0 * q - 0.1, 4.0 * q + 0.1], [0.9, 17.0 + 2.5 * q, 4.0 * q - 0.05, 4.0 * q + 0.14], line, line)
    for a, b in zip(cuts + [44.5], cuts[1:] + [44.5, 49.5]):                                              # a thin dark edge round the roof
        loft(a, b, [0.5, 0.75, high(a) - 0.02, high(a) + 0.1], [0.5, 0.75, high(b) - 0.02, high(b) + 0.1], "#5a5048", "#5a5048")

    def panel(p, q, pts, color, out):
        (a, b), (c, d) = M(*p), M(*q)
        ys = [y for _, y in pts]
        k.shape(o, "panel", [min(a, c), max(a, c) + 0.01, min(b, d), max(b, d) + 0.01], min(ys), max(ys), color, color, line_m=[[a, b], [c, d]], outline_m=[list(x) for x in pts], reach_m=[-0.1, out])
    river = ((40.0, n0(40.0)), (1.6, n0(1.6)))                                                                       # seen from the Netta, its left end first
    panel(*river, [(7.0, 1.25), (31.0, 1.25), (31.0, 2.75), (7.0, 2.75)], "#33383c", 0.04)
    for s in range(14):
        a = 7.15 + 1.705 * s
        panel(*river, [(a, 1.35), (a + 1.6, 1.35), (a + 1.6, 2.65), (a, 2.65)], glass, 0.07)
    for y in [0.35 + 0.42 * n for n in range(10)]:
        if not 1.1 < y < 2.85:
            panel(*river, [(0.4, y), (39.4, y), (39.4, y + 0.035), (0.4, y + 0.035)], line, 0.025)
    drive = ((1.6, 0.6), (44.5, 0.6))                                                                                # seen from the drive
    for y in [0.35 + 0.42 * n for n in range(9)]:
        panel(*drive, [(0.2, y), (42.6, y), (42.6, y + 0.035), (0.2, y + 0.035)], line, 0.025)
    panel(*drive, [(11.0, 0.0), (23.4, 0.0), (23.4, 2.95), (11.0, 2.95)], "#4b4f50", 0.05)                             # upright slats, then the glazed way in
    for s in range(22):
        panel(*drive, [(11.1 + 0.34 * s, 0.05), (11.28 + 0.34 * s, 0.05), (11.28 + 0.34 * s, 2.9), (11.1 + 0.34 * s, 2.9)], "#8a8577", 0.1)
    for s in range(4):
        panel(*drive, [(18.75 + 1.15 * s, 0.1), (19.8 + 1.15 * s, 0.1), (19.8 + 1.15 * s, 2.85), (18.75 + 1.15 * s, 2.85)], glass, 0.08)
    for t, d in ((9.0, 8.0), (14.0, 12.0), (30.0, 5.0)):
        x, y = M(t, d)
        o.block(x - 0.5, x + 0.5, y - 0.5, y + 0.5, 3.9, 5.1, "#a9acae", "#8f9296")
    x, y = M(12.0, 6.0)
    o.block(x - 0.03, x + 0.03, y - 0.03, y + 0.03, 4.0, 7.2, "#8f9296")
    for s in range(3):
        o.block(x - 0.5 + 0.1 * s, x + 0.5 - 0.1 * s, y - 0.02, y + 0.02, 6.4 + 0.3 * s, 6.44 + 0.3 * s, "#8f9296")
    # the skatepark on the other side of the drive: a concrete slab turned by some thirty degrees, quarter pipes, a box and painted walls
    c0, ux, uy = (-20.5, -35.2), (0.873, 0.488), (0.487, -0.873)
    P = lambda a, b: M(c0[0] + ux[0] * a + uy[0] * b, c0[1] + ux[1] * a + uy[1] * b)  # noqa: E731  (a along the short side by the drive, b away from it)

    def slab(a0, a1, b0, b1, low, high, color, top=None):
        pts = [P(a0, b0), P(a1, b0), P(a1, b1), P(a0, b1)]
        k.shape(o, "prism", [min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)], low, high, color, top or color, plan_m=[list(p) for p in pts])

    def wall(p, q, pts, color, out=0.04):
        (a, b), (c, d) = p, q
        ys = [y for _, y in pts]
        k.shape(o, "panel", [min(a, c), max(a, c) + 0.01, min(b, d), max(b, d) + 0.01], min(ys), max(ys), color, color, line_m=[[a, b], [c, d]], outline_m=[list(x) for x in pts], reach_m=[0, out])
    concrete, smooth = "#b9b6af", "#c9c6bf"
    for i in range(5):
        for j in range(8):
            slab(21.6 * i / 5, 21.6 * (i + 1) / 5, 33.8 * j / 8, 33.8 * (j + 1) / 8, -0.5, 0.16, concrete, smooth)

    def quarter(a0, a1, b0, deck, run, top, way):
        """A quarter pipe: a deck, and a curve falling to the slab in steps too fine to see."""
        slab(a0, a1, min(b0, b0 + way * deck), max(b0, b0 + way * deck), 0, top, concrete, smooth)
        for s in range(10):
            p, q = s / 10, (s + 1) / 10
            y = top * (1 - sin(pi / 2 * (p + q) / 2)) ** 1.0
            e, f = b0 + way * (deck + run * p), b0 + way * (deck + run * q)
            slab(a0, a1, min(e, f), max(e, f), 0, max(0.12, y), concrete, smooth)
    quarter(1.0, 9.6, 0.4, 1.5, 3.0, 2.05, 1)
    quarter(13.4, 18.4, 0.6, 1.3, 2.2, 1.45, 1)
    quarter(3.0, 18.0, 33.4, 1.5, 3.0, 1.8, -1)
    for s in range(6):                                                                                                # the pyramid and the grind box in the middle
        slab(6.5 + 0.45 * s, 14.5 - 0.45 * s, 13.0 + 0.4 * s, 20.0 - 0.4 * s, 0, 0.12 + 0.13 * (s + 1), concrete, smooth)
    slab(15.6, 16.6, 9.0, 14.0, 0, 0.55, "#a9563f", "#b5b2ab")
    slab(3.4, 4.2, 22.0, 26.5, 0, 0.5, concrete, smooth)
    tints = ("#d9a441", "#3f8fb5", "#c0503f", "#6aa35a", "#8a5fa8", "#e0c24a", "#4aa0a0", "#d77aa0")
    for (a, b), edge, top in (((9.6, 1.0), 0.4, 2.05), ((18.4, 13.4), 0.6, 1.45)):                                    # the painted backs: plain fields of colour, no letters or figures
        p, q, long = P(a, edge), P(b, edge), a - b
        n = max(5, round(long / 1.05))
        for s in range(n):
            u, v = long * s / n, long * (s + 1) / n
            wall(p, q, [(u, 0.05), (v, 0.05), (v, top - 0.05 - 0.3 * ((s * 5) % 3)), (u, top - 0.05 - 0.3 * ((s * 3) % 3))], tints[(s * 3 + 1) % 8])
            wall(p, q, [((u + v) / 2 + 0.36 * cos(2 * pi * e / 5 + s), 0.95 + 0.36 * sin(2 * pi * e / 5 + s)) for e in range(5)], tints[(s * 5 + 4) % 8], 0.06)
    for a0, a1, b, top in ((1.0, 9.6, 0.5, 2.05), (13.4, 18.4, 0.7, 1.45), (3.0, 18.0, 33.3, 1.8)):                  # steel rails on the decks
        p, q = P(a0, b), P(a1, b)
        for s in range(int((a1 - a0) / 0.8) + 1):
            x, y = P(min(a1, a0 + 0.8 * s), b)
            o.block(x - 0.025, x + 0.025, y - 0.025, y + 0.025, top, top + 1.1, "#9aa0a4")
        for y0 in (0.55, 1.08):
            wall(p, q, [(0, top + y0), (a1 - a0, top + y0), (a1 - a0, top + y0 + 0.05), (0, top + y0 + 0.05)], "#9aa0a4", 0.05)
    for a, b in ((-1.2, -1.2), (22.8, -1.0), (-1.2, 34.6), (22.8, 34.6)):                                              # floodlight masts
        x, y = P(a, b)
        o.block(x - 0.08, x + 0.08, y - 0.08, y + 0.08, -0.3, 9.0, "#b5b9bb")
        o.j.blocks[-1]["shape"] = "column"
        o.block(x - 0.35, x + 0.35, y - 0.2, y + 0.2, 8.95, 9.15, "#5f6468", "#5f6468")
    k.done(o, 1067357627, 22.9891460, 53.8437077, "Baza Sportów Wodnych, ul. Rybacka 30", wood, roof, line,
           "a wedge 48.7 x 22 m, 4.0 m high at the wide end and 5.5 m at the bow by the jetty; its end wall leans out like a slope.",
           "the base of the canoeists: a long hull of weathered larch boards with two raking bows, a ribbon of dark windows towards the Netta, slatted gates and a glazed way in from the drive. Beside it the concrete skatepark with quarter pipes, "
           "a pyramid, painted walls and floodlights. Seen: the river side in visitors' panoramas of August 2019, the drive side on Street View of September 2024. The boards were brown then and are greyer now; a shade in between is used. "
           "The paintings are only hinted at by fields of colour, and the order of the ramps is an estimate.", "built in 2019: a building site in June, finished in August of that year.")

    # the timber box with steps on the jetty
    o = k.new_house()
    J = lambda t: 12.4 - t  # noqa: E731
    o.body(J(6.9), J(0), 0, 6.5, 3.35, plinth_m=0.05, color=wood, pattern="timber")
    o.block(J(7.0), J(-0.1), -0.1, 6.6, 3.3, 3.5, "#8d7359", "#a08a6e")
    for n in range(9):                                                                                                 # benches falling to the water
        a, b = 6.9 + 0.62 * n, 6.9 + 0.62 * (n + 1)
        o.block(J(b), J(a), 0.0, 6.5, -0.4, 3.2 - 0.29 * n, wood, "#b59c7e")
        o.j.blocks[-1]["pattern"] = "timber"
    for side, at in (("front", 0.06), ("back", 6.44)):
        o.rail("front", at, J(6.8), J(0.1), 0.0, 3.5, "#4a4e52", 1.0, 0.9)
    for n in range(8):
        o.block(J(0.08), J(0.04), 0.1 + 0.9 * n, 0.14 + 0.9 * n, 3.5, 4.5, "#4a4e52")
    o.block(J(0.09), J(0.03), 0.05, 6.45, 4.45, 4.5, "#4a4e52")
    for n in range(7):
        o.box("front", 0, J(6.8), J(0.1), 0, 0.02, 0.35 + 0.42 * n, 0.385 + 0.42 * n, line)
        o.box("back", 6.5, J(6.8), J(0.1), 0, 0.02, 0.35 + 0.42 * n, 0.385 + 0.42 * n, line)
    o.box("right", J(0), 1.2, 4.6, 0, 0.06, 0.1, 2.5, "#8a7a66", pattern="timber_upright")
    k.done(o, 1106006144, 22.9894059, 53.8434668, "Drewniana trybuna na pomoście, Baza Sportów Wodnych", wood, "#a08a6e", line,
           "a box 6.9 x 6.5 m, 3.5 m high, and steps falling over 5.6 m to 0.9 m above the deck.", "a timber box on the jetty with a railed deck on its roof and broad steps to sit on that run down to the water. Seen: from along the bank in a panorama of August 2019. "
           "The gate and the number of steps are estimates.", "built in 2019 with the base.")
    return [e for e in k.E]
