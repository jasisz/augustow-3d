"""The "fleet" between 3 Maja and Młyńska: four blocks of flats of one design with the features of ships, and the long block at 3 Maja 39 that the map cuts in two.

Młyńska 26, 28, 30 and Gęsia 2 carry deck houses on their flat roofs, with a porthole and dark vent slots in the front wall; the roof rises like a bow over one end; round windows sit beside
the doors; every balcony widens to one side like a prow and has a rail of rings and triangles. Told by a resident: they were inspired by ships. Read off Street View of September 2024."""
from market import dates as _dates, mellow

VIEW = {"name": "Google Street View, ulica Młyńska and 3 Maja, September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
_SHIP = (1958, 1972, "block of a set of four with deck houses, portholes and slanting balconies")
DATES = {**{w: _SHIP for w in ("245884374", "245884377", "245889955", "245889953")}, "440237139": (1955, 1970, "three-storey block of flats under a tall roof")}
WHITE, GLASS, PIPE = "#f0efeb", "#4a555b", "#4c4a47"


def dates():
    return _dates(DATES)


def entries(h):
    import today
    from baraki_most import tools
    from rajgrodzka import Pen
    k = tools(h, "Młyńska")
    add, pane, leaf, many = k.add, k.pane, k.leaf, k.many
    disc = lambda x, y, r, n=16: [(x + r * __import__("math").cos(6.2832 * i / n), y + r * __import__("math").sin(6.2832 * i / n)) for i in range(n)]  # noqa: E731

    def porthole(o, side, line, at, y, r, ring=WHITE):
        o.shape(side, line, disc(at, y, r + .1), ring, out=.05, rows=12)
        o.shape(side, line, disc(at, y, r), GLASS, out=.08, rows=10)

    def loft(o, side, line, a, b, near, far, lo, hi, color):
        """A bar or a slab along the wall, standing `near` (out0, out1) metres off it at a and `far` at b."""
        s = -1 if side in ("front", "left") else 1
        ends = [[*sorted((line + s * p[0], line + s * p[1])), lo, hi] for p in (near, far)]
        deep = [v for e in ends for v in e[:2]]
        rect = (a, b, min(deep), max(deep)) if side in ("front", "back") else (min(deep), max(deep), a, b)
        o.block(*rect, lo, hi, color)
        o.j.blocks[-1].update(shape="loft", axis="t" if side in ("front", "back") else "d", ends_m=ends, caps=[True, True])

    def prow(o, side, line, a, b, y, rail, slab, wing, deep_at_b=True, kind="rings", glass=True):
        """A balcony that widens towards one side, where an upright wing wall closes it."""
        shallow, deep = .5, 1.25
        p, q = (shallow, deep) if deep_at_b else (deep, shallow)
        loft(o, side, line, a, b, (0, p), (0, q), y - .2, y, slab)
        if glass:
            loft(o, side, line, a, b, (p - .05, p - .03), (q - .05, q - .03), y + .16, y + .9, "#aebbb5")
        for lo, hi in ((.04, .08), (.14, .17), (.92, .97)):
            loft(o, side, line, a, b, (p - .06, p - .01), (q - .06, q - .01), y + lo, y + hi, rail)
        at = lambda x: p + (q - p) * (x - a) / (b - a)  # noqa: E731
        for i in range(6):
            x = a + .03 + (b - a - .08) * i / 5
            o.box(side, line, x, x + .03, at(x) - .05, at(x) - .02, y, y + .95, rail)
        for i in range(3):                                                                       # rings or triangles in the rail
            c, m, r = a + (b - a) * (i + .5) / 3, y + (.4 if i % 2 else .66), .17
            pts = [(c - r, m - r * .7), (c + r, m - r * .7), (c, m + r)] if kind == "triangles" else disc(c, m, r, 8)
            for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
                for f in ((.17, .5, .83) if kind == "triangles" else (.5,)):
                    x, yy = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
                    o.box(side, line, x - .045, x + .045, at(x) - .05, at(x) - .01, yy - .045, yy + .045, rail)
        o.box(side, line, *((b - .02, b + .07) if deep_at_b else (a - .07, a + .02)), 0, deep, y - .2, y + 1.05, wing)
        o.box(side, line, *((b - .02, b + .07) if deep_at_b else (a - .07, a + .02)), 0, .62, y + 1.05, y + 2.35, wing)

    def ship(way, name, anchor, long, wall, tints, plinth, rails, accent, look, text, *, bow=(5.6, 1.45), end=None, stern=None, decks=((4.1, 13.2), (20.5, 29.7)), kind=("rings", "triangles"), slots=None, seen):
        o = today._School(h)
        deep, eave, edge = 11.5, 10.5, "#6b6660"
        o.body(0, long, 0, deep, eave, plinth_m=1.15)
        o.block(-.3, long + .3, -.42, deep + .42, eave, eave + .22, edge, "#8d8d89")
        for a, b, low, high, tint in tints:
            o.field("front", a, b, low, high, tint)
        # the bow: the roof rises over the left end to a low point in the middle of the wall
        P, (mid, up) = Pen(), bow
        P.solid("tent", [(-.3, -.42), (3.8, -.42), (3.8, deep + .42), (-.3, deep + .42)], eave + .2, eave + .2 + up, "#8d8d89", "#8d8d89", ridge_m=[[-.3, mid]])
        o.j.blocks += P.blocks
        o.shape("left", 0, [(.05, eave - .05), (deep - .05, eave - .05), (mid, eave - .05 + up)], end or wall, out=.04, rows=14)
        for i in range(12):                                                                      # its dark edge, following the slope
            for d0, d1, y0, y1 in ((-.42, mid, 0, up), (mid, deep + .42, up, 0)):
                f, g = i / 12, (i + 1) / 12
                o.block(-.36, -.2, d0 + (d1 - d0) * f, d0 + (d1 - d0) * g, eave + .02, eave + .26, edge)
                o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[-.36, -.2, eave + .02 + y0 + (y1 - y0) * q, eave + .24 + y0 + (y1 - y0) * q] for q in (f, g)], caps=[True, True])
        # the deck houses
        for n, (a, b) in enumerate(decks):
            o.block(a, b, 1.15, 10.9, eave + .1, 13.0, wall)
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[1.15, 10.9, eave + .1, 13.0], [1.15, 10.9, eave + .1, 12.3]], caps=[True, True])
            o.block(a - .22, b + .22, .9, 11.1, 12.3, 13.2, edge)
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[.9, 11.1, 13.0, 13.2], [.9, 11.1, 12.28, 12.48]], caps=[True, True])
            c = a + (b - a) * .42
            porthole(o, "front", 1.15, c, 11.35, .42)
            for i in range(3):
                t = a + (b - a) * .74 + .5 * i
                o.box("front", 1.15, t, t + .16, 0, .05, 10.85, 11.75, PIPE)
            o.block(a + 5.4, a + 6.9, 3.1, 4.5, 12.4, 14.9 if n == 0 else 13.9, "#8f8b84")
            o.block(a + 5.3, a + 7.0, 3.0, 4.6, 14.9 if n == 0 else 13.9, 15.05 if n == 0 else 14.05, edge)
            for t in (a + 4.2, b - 1.0):
                o.block(t, t + .6, 8.0, 9.6, 12.3, 13.35, "#8f8b84")
        rows, steps = (2.65, 5.6, 8.5), (1.35, 4.3, 7.25)
        for t in (6.0, 21.9, 26.7):
            many(o, "front", 0, [t], 1.25, rows, 1.45)
        for t in (11.4, 14.3, 17.2):
            many(o, "front", 0, [t], 2.15, rows, 1.45, panes=3)
        for t in (8.3, 24.4):
            for i in range(5):
                pane(o, "front", 0, t - .95, t + .95, 3.7 + 1.42 * i, 4.25 + 1.42 * i, panes=2)
                if slots:
                    o.field("front", t - 1.05, t + 1.05, 4.3 + 1.42 * i, 5.07 + 1.42 * i, slots)
            o.box("front", 0, t - 1.7, t + 1.75, 0, 1.45, 3.12, 3.3, edge)
            leaf(o, "front", 0, t + .6, 1.0, 1.0, 3.0, look["door"])
            pane(o, "front", .0, t + .25, t + .95, 1.9, 2.8, look["door"], panes=1, out=.12)
            porthole(o, "front", 0, t - .75, 2.2, .36, PIPE)
            k.flight(o, "front", 0, t - 1.5, t + 1.6, 1.0, 2.6, "#97928a", 5)
            o.box("front", 0, t + 1.5, t + 1.66, 0, 1.3, 1.0, 3.12, accent)
        for j, t in enumerate((20.0, 29.3)):
            for i, y in enumerate(steps):
                leaf(o, "front", 0, t - .4, .9, y, y + 2.15, "#56626a")
                pane(o, "front", 0, t + .12, t + 1.0, y + .85, y + 2.15, panes=1)
                prow(o, "front", 0, t - 1.35, t + 1.35, y, rails[(i + j) % len(rails)], look["slab"], accent, kind=kind[(i + j) % 2], glass=look["glass"])
        # the end under the bow: two wide windows a floor, balconies at the right one, garages in the foot
        side = "left"
        if end:
            o.field(side, 0, deep, 1.15, eave, end)
        for y, low in zip(steps, rows):
            pane(o, side, 0, 7.2, 9.1, low, low + 1.45, panes=3)
            pane(o, side, 0, 2.9, 5.1, low - (.0 if y < 2 else .0), low + 1.45, panes=3)
            if y > 2:
                prow(o, side, 0, 2.2, 5.9, y, rails[0], look["slab"], accent, deep_at_b=False, kind=kind[0], glass=look["glass"])
        for d in (3.9, 7.4):
            o.box(side, 0, d - 1.25, d + 1.25, -.02, .04, -.5, 1.0, "#8a8c8c")
            for i in range(5):
                o.box(side, 0, d - 1.25, d + 1.25, .04, .05, -.4 + .28 * i, -.38 + .28 * i, "#6f7172")
        for d in (1.9, 9.4):
            o.box(side, 0, d - .12, d + .12, 0, 5.5, -.3, .55, "#a3a099")
        # the other end
        for low in rows:
            pane(o, "right", long, 1.9, 3.5, low, low + 1.45, panes=2)
        if stern:
            o.field("right", 0, deep, 1.15, 5.2, stern)
        # the garden side: loggias near both ends and between the stairs
        for t in (3.6, 13.6, 21.4, 31.4):
            for i, y in enumerate(steps):
                leaf(o, "back", deep, t - .4, .9, y, y + 2.15, "#56626a")
                pane(o, "back", deep, t + .12, t + 1.0, y + .85, y + 2.15, panes=1)
                prow(o, "back", deep, t - 1.35, t + 1.35, y, rails[i % len(rails)], look["slab"], accent, deep_at_b=t > 20, kind=kind[i % 2], glass=look["glass"])
        for t in (6.6, 10.2, 17.5, 24.9, 28.4):
            many(o, "back", deep, [t], 2.1, rows, 1.45, panes=3)
        for t in (7, 14, 22, 29):
            pane(o, "back", deep, t - .4, t + .4, .35, .8, panes=1)
        text(o)
        add(o, way, name, anchor, [[0, long, 0, deep]], dict(wall=wall, roof="#8d8d89", plinth=plinth),
            f"{long} x {deep} m, three storeys on a high cellar, eaves 10.5 m, two deck houses from 13.0 falling to 12.3 m, the roof rising {up} m over one end.",
            seen + " Seen: the street front, the end with the garages and, for Gęsia 2, part of the garden side; the rest of the gardens' sides is drawn after it.",
            "about 1960 to 1970 by its design; the four blocks 26, 28, 30 and Gęsia 2 share it.", base=0.0)
        k.E[-1]["_flota"] = True

    iron, green, rust = "#5c6a66", "#3f7a63", "#8a5a4c"

    def t26(o):
        o.text("front", 0, 2.6, 8.1, .68, "MŁYŃSKA", "#6d5a4c", out=.05)
        o.text("front", 0, 3.6, 7.0, .85, "26", "#6d5a4c", out=.05)

    ship(245884377, "Blok-statek, ul. Młyńska 26", [22.9833329, 53.8437806], 35.4, "#dcd7cf", [], "#4d342d", ["#b5b9bc"], "#d3a76c", dict(door="#4a3f3a", slab="#d3a76c", glass=False), t26, slots="#d3a76c",
         seen="renovated in off-white with ochre panels between the narrow stair windows and ochre undersides to the balconies, a dark brown foot, steel rails with rings.")

    def t28(o):
        o.text("front", 0, 2.6, 4.9, .72, "MŁYŃSKA", "#5d5a4b", out=.05)
        o.text("front", 0, 2.9, 3.1, 1.4, "28", "#5d5a4b", out=.05)
        o.text("right", 35, 6.6, 4.6, .8, "MŁYŃSKA", "#5d5a4b", out=.05)
        o.text("right", 35, 9.6, 5.6, 1.4, "28", "#5d5a4b", out=.05)

    ship(245884374, "Blok-statek, ul. Młyńska 28", [22.9842764, 53.8434120], 35.0, "#b7b698", [(9.8, 29.6, 1.2, 10.2, "#b09a66")], "#b9bcc2", [iron, green, rust], "#c3c2a4", dict(door="#4a3f3a", slab="#a5a191", glass=True), t28,
         end="#b09a66", stern="#a58c5e", seen="in its older paint: grey-green ends, a long ochre middle on a pale foot, iron rails in green and grey with rings and triangles.")

    def t30(o):
        many(o, "front", 0, [31.9], 1.9, (2.65, 5.6, 8.5), 1.45, panes=3)
        o.field("front", .1, 4.7, 6.1, 7.6, "#b3c1c2")
        o.text("front", 0, 2.45, 6.6, .48, "MŁYŃSKA 30", "#4d4a47", out=.05)

    ship(245889955, "Blok-statek, ul. Młyńska 30", [22.9848942, 53.8431805], 35.0, "#cbb697", [(4.7, 12.6, 1.2, 10.2, "#b3c1c2"), (21.0, 28.2, 1.2, 10.2, "#9dbba4")], "#4d342d", ["#8d8a70", "#5d5a4c"], "#c9bd9a",
         dict(door="#3f5a5c", slab="#8b867d", glass=True), t30, seen="painted in fields: beige with a blue-grey stair bay and a green one, a dark brown foot, rails of crossing bars and rings.")

    def t2(o):
        o.text("front", 0, 2.5, 6.6, .85, "GĘSIA", "#8a7c6a", out=.05)
        o.text("front", 0, 2.5, 4.9, 1.3, "2", "#8a7c6a", out=.05)

    ship(245889953, "Blok-statek, ul. Gęsia 2", [22.983384, 53.843413], 35.0, "#c9c3ab", [], "#5d2f28", [iron, rust], "#c3c2a4", dict(door="#4a3f3a", slab="#a5a191", glass=True), t2, bow=(3.6, 1.0), end="#ab8c58",
         decks=((4.4, 14.0), (21.3, 30.2)), seen="its long front to the lane, pale beige with the name painted at the corner, the end to Młyńska ochre, a dark red foot with a garage down a ramp.")

    # --- 3 Maja 39: one block of 47.7 x 11.4 m that the map draws as two strips
    o = today._School(h)
    long, deep, eave = 47.7, 11.4, 11.5
    peach, yellow, salmon, brown, sheet = "#ecd6b8", "#e8d09c", "#e0ae8c", "#744a40", "#5d4a46"
    o.body(0, long, 0, deep, eave, plinth_m=1.3)
    o.roof("hip", "parallel", (0, long, 0, deep), eave, 15.5, .5, color=sheet)
    for side, line, a, b in (("front", 0, 0, long), ("left", 0, 0, deep), ("right", long, 0, deep), ("back", deep, 0, long)):
        o.box(side, line, a, b, 0, .28, eave - .35, eave - .1, "#f1ede2")
    rows = (2.35, 5.45, 8.55)
    flats = [1.55 + 2.623 * i for i in range(18)]
    for i, t in enumerate(flats):
        if i in (2, 3, 7, 8, 12, 13):
            pane(o, "front", 0, t - .62, t + .62, rows[0], rows[0] + 1.5, panes=2)
            o.field("front", t - .95, t + .95, 5.0, 10.4, "#e9c6a4")
            for low in (4.7, 7.8):
                pane(o, "front", 0, t - .5, t + .5, low, low + 2.3, panes=2, transom=.75)
                k.balcony(o, "front", 0, t - .85, t + .85, .75, low - .05, "#3a3230", "#7a4a3e", step=.16)
        else:
            many(o, "front", 0, [t], 1.35, rows, 1.5)
    for t in (14.2, 30.1, 47.4):
        o.box("front", 0, t - .06, t + .06, .02, .14, .4, eave - .3, "#6b4a40")
    for t in (6.5, 23.8, 39.6):                                                                   # the stair bays to the yard
        o.box("back", deep, t - 1.9, t + 1.9, 0, .1, 1.3, eave - .35, salmon)
        for y in (4.1, 7.2, 9.6):
            pane(o, "back", deep, t - .75, t + .75, y, y + .95, panes=2, out=.16)
        leaf(o, "back", deep + .08, t, 1.6, .95, 3.05, "#5a3a32")
        k.flight(o, "back", deep + .1, t - 1.5, t + 1.5, .95, 2.4, "#8f8b84", 5)
        o.roofs.append(dict(kind="hip", ridge="parallel", rect_m=[t - 1.9, t + 1.9, deep + .05, deep + 1.7], eave_m=3.25, ridge_m=4.0, overhang_m=.1, color="#6b5246"))
        for x in (t - 1.8, t + 1.8):
            o.block(x - .06, x + .06, deep + 1.5, deep + 1.62, 0, 3.25, "#5a4a42")
        o.box("back", deep, t - 2.0, t - 1.9, 0, .14, .4, eave - .3, "#6b4a40")
        o.box("back", deep, t + 1.9, t + 2.0, 0, .14, .4, eave - .3, "#6b4a40")
    o.field("back", 0, long, 1.3, eave - .35, yellow)
    for t in (2.6, 10.4, 13.6, 16.9, 20.1, 27.4, 30.6, 33.6, 36.4, 43.0, 46.0):
        many(o, "back", deep, [t], 1.75 if t in (2.6, 10.4) else 1.35, rows, 1.5, panes=3 if t in (2.6, 10.4) else 2)
        pane(o, "back", deep, t - .45, t + .45, .45, .95, panes=2)
    for side, line in (("left", 0), ("right", long)):
        for d in (5.3, 9.2):
            many(o, side, line, [d], 1.35, rows, 1.5)
    o.text("left", 0, 2.6, 7.6, .75, "3 MAJA", "#3a3634", out=.05)
    o.text("left", 0, 2.6, 6.5, .85, "39", "#3a3634", out=.05)
    for t in (4.0, 12.6, 20.8, 24.8, 28.8, 36.8, 41.0):
        o.block(t - .75, t + .75, 5.4, 6.2, 14.2, 16.6, "#8a7f76")
        o.block(t - .82, t + .82, 5.32, 6.28, 16.6, 16.75, "#5d5550")
    for t in (9.0, 17.0, 33.0, 44.0):                                                             # roof windows
        for s, d in ((1, 2.6), (-1, deep - 2.6)):
            y = eave + 4.0 * (2.6 / (deep / 2))
            o.block(t - .4, t + .4, d - .45, d + .45, y, y + .1, "#3f4a52")
            o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[t - .4, t + .4, y + .06 - s * .31, y + .16 - s * .31], [t - .4, t + .4, y + .06 + s * .31, y + .16 + s * .31]], caps=[True, True])
    add(o, 440237139, "Blok, ul. 3 Maja 39", [22.9864194, 53.8416976], [[0, long, 0, deep]], dict(wall=peach, roof=sheet, plinth=brown),
        "47.7 x 11.4 m, 11.5 m to the eaves and 15.5 m to the ridge.",
        "one long block of three storeys on a high cellar: peach plaster to the street with pairs of narrow balconies, yellow plaster with three salmon stair bays to the yard, a tall brown roof with plain stacks, the address painted on the western end. "
        "The map cuts the block lengthwise into two strips; it is drawn here as the one house it is. The eastern half of the yard side is drawn after the western one.",
        "1955 to 1970 by its form.", base=0.0)
    for e in k.E:
        e["sources"] = [s for s in e["sources"] if "GUGiK" in s["name"]][:1] + [VIEW] + ([dict(VIEW, name="Local knowledge, told to this project: the blocks were inspired by ships", status="Observed")] if e.pop("_flota", None) else [])
        e["params"] = mellow(e["params"])
    return k.E
