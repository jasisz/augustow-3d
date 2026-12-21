"""Szkolna and the former municipal bath in Augustów.

Street observations from September 2024. The plans and roof sections are
in metres in the street frame of each outline, left to right from outside.
"""
from math import cos, pi, sin, sqrt

from baraki_most import tools
from market import dates as _dates
from market import foliage, mellow
from plain import spruce
from cegla import banded_brick

WHITE, GLASS, IRON = "#f3f2ec", "#4a575f", "#323439"
BROWN, METAL, ZINC = "#704330", "#565a5b", "#92958f"
RED, YELLOW, ROCK = "#8a3b30", "#c2a673", "#4a4643"
GREEN, GREY = "#2c614b", "#bcbab2"
SHED = (1950, 1995, "post-war yard building by its sheet roof and plan")
AGES = {
    "440237470": (1985, 1998, "steep tiled gable, raised entrance and garage below the living rooms"),
    "440237603": (1996, 2005, "shop house with a curved attic cornice and tiled shopfront"),
    "250098890": (1990, 2008, "tall raised house with a polygonal bay and small iron balconies"),
    "439609927": (1960, 2005, "older shallow shed roof behind a later shop gable"),
    "439609751": (1945, 1970, "low boarded house with a glazed porch and later sheet roofing"),
    "1491859813": (2005, 2024, "hotel extension with a glazed entrance and mouldings matching the remodelled long wing"),
    **dict.fromkeys(("440236401", "439610156", "439609673", "440236438", "440236823", "440236914"), SHED),
}


def dates():
    out = _dates(AGES)
    out["440236298"] = dict(built=[1890, 1925], how="aerial",
                            note="The roof is visible in October 1944. The brick bands and corbels suggest 1890–1925.")
    out["250080269"] = dict(built=[1946, 1960], how="told",
                            note="The town library (2024) describes a post-war bath on the site of the earlier Jewish "
                                 "bath, still in use in the 1980s. The low wing housed the hall and steam room with "
                                 "a stone stove and stepped benches. The high wing had showers below and bathtubs above.")
    return out


def _finish(k, o, way, name, anchor, wall, roof, foot, measured, description, frame=WHITE):
    # Hide the estate recipe's 5 cm projecting coping under pitched roofs.
    for body in o.bodies:
        a, b, f, z = body["rect_m"]
        y = body["height_m"]
        if any(part["eave_m"] == y for part in o.roofs):
            body["height_m"] = y-.15
            o.block(a, b, f, z, y-.15, y, body.get("color", wall))
    place = "Łazienna and Raginisa" if way == 250080269 else "Szkolna"
    view = dict(name=f"Google Street View, {place}, Augustów, September 2024 (visual reference only)",
                url="https://www.google.com/maps", license="(c) Google, consulted as reference",
                date="2024-09", status="Observed")
    colors = dict(wall=wall, roof=roof, plinth=foot, glass=GLASS, frame=frame, trim=wall, sheet=wall, base=wall)
    e = o.entry(k.h, way, name, anchor, colors, 0, measured, description, [view],
                outline_m=[b["rect_m"] for b in o.bodies])
    e["params"] = mellow(e["params"])
    k.E.append(e)


def _panel(o, d, points, color, out, inner=0, side="front"):
    """Convex upright plate on the front, back or right wall."""
    xs, ys = zip(*points)
    o.box(side, d, min(xs), max(xs), inner, out, min(ys), max(ys), color)
    line = [[d, 0], [d, 1]] if side == "right" else [[0, d], [1, d]]
    reach = [-out, -inner] if side == "back" else [inner, out]
    o.j.blocks[-1].update(shape="panel", line_m=line, outline_m=points, reach_m=reach)


def _prism(o, plan, low, high, color):
    ts, ds = zip(*plan)
    o.block(min(ts), max(ts), min(ds), max(ds), low, high, color)
    o.j.blocks[-1].update(shape="prism", plan_m=plan)


def _mono(k, o, rect, a, b, wall, roof, axis="d", over=.14, ribs=0, plinth=.25):
    """Single pitch closed down to the walls. a and b are surface levels at the wall lines."""
    left, r, f, z = rect
    x, y = (f, z) if axis == "d" else (left, r)
    u, v = (left, r) if axis == "d" else (f, z)
    top = min(a, b) - .18
    o.body(*rect, top, color=wall, plinth_m=plinth)
    k.sheet(o, "right" if axis == "d" else "front", r if axis == "d" else f, x, y,
            (top - .08, a - .08), (top - .08, b - .08), wall, 0, u - v)
    delta = (b-a)*over/(y-x)

    def skin(p, q, lift, thick, color):
        span = (x-over, y+over)
        k.slab(o, *((p, q, *span) if axis == "d" else (*span, p, q)),
               a-delta+lift, b+delta+lift, color, axis=axis, thick=thick)

    skin(u-over, v+over, -.12, .12, roof)
    for i in range(ribs):
        p = u + (i+.5)*(v-u)/ribs
        skin(p-.019, p+.019, -.014, .037, METAL)


def _pipe(o, side, line, x, top, color=METAL):
    o.box(side, line, x-.055, x+.055, .0, .145, .09, top, color)
    for y in (.48, top-.44):
        o.box(side, line, x-.079, x+.079, 0, .164, y, y+.055, IRON)


def _garage(o, side, line, x, width, high, door=BROWN, low=.04):
    a, b = x-width/2, x+width/2
    o.box(side, line, a-.095, b+.095, -.025, .09, low-.06, high+.095, METAL)
    o.box(side, line, a, b, .065, .122, low, high, door)
    for i in range(1, 7):
        y = low+(high-low)*i/7
        o.box(side, line, a, b, .115, .142, y, y+.026, "#473c36")
    o.box(side, line, x-.16, x+.16, .12, .177, low+.73, low+.79, "#bbb9b0")
    o.box(side, line, a-.14, b+.14, 0, .36, low-.18, low, "#a29e94")


def _vent(o, side, line, x, y, width=.6):
    o.box(side, line, x-width/2, x+width/2, 0, .07, y, y+.36, "#424848")
    for j in range(4):
        o.box(side, line, x-width/2, x+width/2, .06, .105, y+.09*j, y+.09*j+.045, "#90918a")


def _dormer(k, o, x, half, d, end, sill, eave, peak, wood, roof, side="front", boards=False, frame=WHITE):
    """Dormer cheeks stop inside the main slope. The short gable faces out."""
    r = 1 if side == "front" else -1
    a, b = x-half, x+half
    f, z = sorted((d, end))
    o.block(a, b, f, z, sill, eave, wood)
    o.roof("gable", "perpendicular", (a, b, f, z), eave, peak, .1,
           color=roof, gable=wood, verge_m=(.17, 0) if r == 1 else (0, .17))
    if boards:
        colors = (wood, "#78453b", "#60332f", "#714139")
        for flank, t in (("left", a), ("right", b)):
            k.upright(o, flank, t, f, z, sill, eave-.07, colors, .15)
        k.upright(o, side, d, a, b, sill, eave, colors, .14)
        k.gable_boards(o, side, d, a, b, eave, peak, colors, .14)
    for sign in (-1, 1):
        p, q = sorted((x, x+sign*(half+.13)))
        levels = [peak-abs(t-x)*(peak-eave)/half for t in (p, q)]
        k.sheet(o, side, d, p, q, *[(y-.105, y+.012) for y in levels], roof, .182, .015)
    w = min(half-.245, .67) if half > 1 else half*.59
    k.pane(o, side, d, x-w, x+w, sill+.18, eave-.15, frame, 2, out=.084)
    o.box(side, d, x-w-.13, x+w+.13, 0, .16, sill+.05, sill+.13, ZINC)


def _brick_house(k, o):
    roof, timber, shade = "#8f908c", "#6b3a33", "#5a3028"
    left, right, back = 2.25, 26.38, 7.62
    main = (left, right, 0, back)
    o.body(*main, 4.6, color=RED, pattern="brick", plinth_m=.45)
    o.roof("gable", "parallel", main, 4.6, 7.2, .24, color=roof, gable=RED, pattern="brick")
    _mono(k, o, (0, left, 3.84, back), 2.82, 3.65, RED, ZINC, "t", ribs=8)
    _mono(k, o, (7.76, 10.71, back, 9.61), 3.98, 2.95, RED, ZINC, ribs=7)
    k.leaf(o, "front", 3.84, 1.15, 1.04, .16, 2.27, shade, timber, 1)
    k.pane(o, "left", 0, 5.12, 6.35, 1.21, 2.25, WHITE, 2)
    k.leaf(o, "back", 9.61, 9.2, 1.12, .18, 2.38, timber, shade, 1)

    # Banded the Augustów way (cegla.banded_brick, as 3 Maja 20 and Wojska Polskiego 18): courses of yellow brick, some broken
    # off, over a mottled red wall; they run on behind the window surrounds. The gable ends carry them up to the verges.
    put = lambda side, line, *a, pattern=None: o.box(side, line, *a, pattern=pattern)  # noqa: E731
    creams = (YELLOW, "#c9ad78", "#b99c68", "#cfb27a")
    mottle = ("#7d342b", "#93453a", "#9c5440", "#80402f", "#a8664a")
    banded_brick("front", 0, left, right, 3.85, seed=301, plinth=None, cornice=False, arches=False, low=.6, creams=creams, mottle=mottle,
                 band=(.12, .2), spacing=(.16, .26), broken=.45, put=put)
    slope = lambda y: (y + .135 - 4.6) * 3.81 / 2.6  # noqa: E731
    for side, line, a, b, seed in (("left", left, 0, back, 302), ("right", right, 0, back, 303), ("back", back, left, right, 304)):
        gable = side != "back"
        holes = [(x, .84, 6.0, 4.94) for x in (2.78, 4.84)] if gable else []
        banded_brick(side, line, a, b, 4.55, holes, seed=seed, plinth=None, cornice=False, arches=False, low=.6, creams=creams, mottle=mottle,
                     band=(.12, .2), spacing=(.3, .9), broken=.45, upper=[(a, b, 4.6, 6.9)] if gable else (),
                     clip=(lambda y: (slope(y), back - slope(y))) if gable else None, put=put)
        if gable:
            for x in (2.78, 4.84):
                k.pane(o, side, line, x-.42, x+.42, 4.94, 6.0, WHITE, 2, casing=shade, wide=.135, out=.075)
                o.box(side, line, x-.57, x+.57, 0, .145, 4.75, 4.86, YELLOW)
    for x in (3.85, 6.05, 11.57, 15.58, 18.15, 20.25, 22.33, 24.74):
        k.pane(o, "back", back, x-.51, x+.51, 1.34, 3.17, WHITE, 2, .68, casing=shade, wide=.12, out=.08)

    # Split stones in two staggered beds with irregular, bevelled ends.
    for row in range(2):
        a = left
        j = row * 4
        while a < right-.09:
            b = min(right, a+.33+.043*((7*j) % 8))
            low = -.14 if row == 0 else .19+.015*(j % 3)
            high = .188 if row == 0 else .43
            points = [(a, low+.04), (a+.04, low), (b-.065, low), (b-.01, high-.055),
                      (b-.057, high), (a+.03, high)]
            _panel(o, 0, points, ("#645c56", "#58514d", "#75695f", "#534e4a", "#686360")[j % 5], .08, -.01)
            a, j = b, j+1
    for y, h, out, col in ((3.87, .16, .083, YELLOW), (4.03, .065, .11, RED),
                           (4.3, .09, .16, YELLOW), (4.39, .09, .19, RED)):
        o.box("front", 0, left-.045, right+.045, 0, out, y, y+h, col, pattern="brick")
    for i in range(81):
        x = left+(right-left)*(i+.5)/81
        o.box("front", 0, x-.098, x+.098, 0, .162 if i % 2 else .133, 4.09, 4.305, RED if i % 2 else YELLOW)

    # A red bed of mortar shows between the splayed bricks of each flat arch.
    for i, x in enumerate((3.72, 6.26, 8.8, 11.34, 13.88, 16.42, 18.92, 21.02, 23.0, 24.98)):
        w = .55 if i == 6 else .565 if i < 6 else .435
        a, b = x-w, x+w
        low = .68 if i == 6 else 1.23
        o.box("front", 0, a-.15, b+.15, 0, .07, low-.125, 3.36, shade)
        if i == 1:
            o.box("front", 0, a-.07, b+.07, .05, .09, 1.16, 3.31, "#b47254", pattern="brick")
        elif i == 6:
            o.box("front", 0, a-.075, b+.075, .05, .115, .655, 2.85, "#422b24")
            k.upright(o, "front", -.11, a, b, .69, 2.8, ("#643b29", "#774733", "#69412e"), .12, .043)
            o.box("front", 0, a+.09, a+.26, .12, .22, 1.65, 1.705, "#b79a61")
            k.pane(o, "front", 0, a, b, 2.94, 3.225, timber, 3, out=.105)
            k.flight(o, "front", 0, a-.35, b+.35, .68, 1.17, "#9d9990", 3)
        else:
            k.pane(o, "front", 0, a, b, low, 3.23, WHITE, 2, .68, out=.108)
        if i != 6:
            o.box("front", 0, a-.2, b+.2, 0, .18, 1.01, 1.14, YELLOW, pattern="brick")
            o.box("front", 0, a-.225, b+.225, 0, .215, 1.125, 1.17, "#a6a69e")
        _panel(o, 0, [(a-.14, 3.33), (b+.14, 3.33), (b+.33, 3.72), (a-.33, 3.72)], shade, .076)
        for j in range(11):
            p, q = (j+.04)*2/11-1, (j+.96)*2/11-1
            _panel(o, 0, [(x+p*(w+.14), 3.35), (x+q*(w+.14), 3.35),
                          (x+q*(w+.33), 3.71), (x+p*(w+.33), 3.71)],
                   YELLOW if j % 2 == 0 else RED, .116 if j == 5 else .1, .055)

    # Corrugations follow both slopes. The dormers rise through them.
    for f, z, y, h in ((-.24, 3.81, 4.436, 7.2), (3.81, 7.86, 7.2, 4.436)):
        k.slab(o, left-.24, right+.24, f, z, y-.015, h-.015, roof, thick=.08)
        for j in range(122):
            x = left-.12+.201*j
            k.slab(o, x-.018, x+.018, f, z, y+.051, h+.051, "#797d79", thick=.038)
    # Folded cover over the junction of the corrugated sheets.
    k.slab(o, 2, 26.63, 3.45, 3.81, 7.015, 7.14, "#787b78", thick=.14)
    k.slab(o, 2, 26.63, 3.81, 4.17, 7.14, 7.015, "#787b78", thick=.14)
    for side, d in (("front", 0), ("back", back)):
        o.box(side, d, 2, 26.63, .125, .295, 4.34, 4.462, METAL)
        for t in (2.53, 26.1):
            _pipe(o, side, d, t, 4.43)
    for x, half, eave, peak in ((9.25, .92, 6.0, 6.43), (13.84, 1.17, 6.1, 6.63),
                                (17.37, .82, 6.0, 6.45), (19.51, .93, 6.0, 6.51)):
        _dormer(k, o, x, half, .56, 3.42, 4.93, eave, peak, timber, roof, boards=True)
    for x, w in ((9.15, 1.65), (13.29, .75)):
        _dormer(k, o, x, w, 7.33, 4.69, 4.76, 5.92, 6.21, timber, roof, "back", True)
    for t, d, high in ((8.99, 4.1, 8.06), (16.52, 4.0, 7.8)):
        depth = .89 if t < 10 else 1.03
        k.stack(o, t, d, 6.35, high, (1.06, depth), YELLOW)
        o.block(t-.56, t+.56, d-depth/2-.045, d+depth/2+.045, high-.24, high-.09, "#b49764")
        for p in (t-.26, t+.26):
            o.block(p-.156, p+.156, d-.155, d+.155, high+.09, high+.137, "#484641")
    _finish(k, o, 440236298, "Dom z czerwonej i żółtej cegły, ul. Szkolna 5", [22.9769326, 53.8455215],
            RED, roof, ROCK, "The main house is 24.1 by 7.6 m with eaves at 4.6 m and a ridge at 7.2 m. "
            "Two lean-tos extend to the south-west and into the yard.",
            "Yellow courses, alternating corbels and splayed brick lintels above a fieldstone base. The second "
            "opening is filled in. Four boarded dormers face the street. The two rear roof projections are "
            "interpreted as dormers. Rear joinery and exact brick spacing are estimates.")


def _barred(k, o, side, line, at, width, sill, head, frame, bars, panes=2):
    a, b = at-width/2, at+width/2
    k.pane(o, side, line, a, b, sill, head, frame, panes, .68, casing="#b1ada2", wide=.14, out=.087)
    o.box(side, line, a-.15, b+.15, 0, .24, sill-.17, sill-.09, "#bdbbb2")
    n = max(3, round(width/.18))
    for j in range(n):
        x = a+width*(j+.5)/n
        o.box(side, line, x-.014, x+.014, .123, .16, sill-.09, head+.02, bars)
    for y in (sill+.15, head-.17):
        o.box(side, line, a-.08, b+.08, .116, .17, y, y+.034, bars)


def _bath(k, o):
    white, edge, green = "#e6e6e0", "#7a4a3c", "#cbd8c1"
    dirty, back, grille = "#d5d4cb", "#bcb7aa", "#6a6660"

    # Three sides of a deep porch, with a continuous lintel over it.
    for a, b, f in ((0, 5.84, 0), (5.84, 8.53, 1.24), (8.53, 18.46, 0)):
        o.body(a, b, f, 14.3, 3.95, color=white, plinth_m=.34)
    o.block(5.84, 8.53, 0, 1.24, 3.05, 3.95, white)
    o.block(-.23, 18.56, -.37, 14.48, 3.92, 4.2, edge, "#888781")
    o.block(-.23, 18.56, -.395, -.29, 4.12, 4.22, "#604238")
    for x in range(19):
        o.block(x-.018, x+.018, -.413, -.32, 3.93, 4.21, "#684737")
    o.box("front", 0, 0, 5.84, -.01, .037, .34, 3.94, green)
    o.box("front", 0, 5.84, 8.53, -.01, .037, 3.05, 3.94, green)
    o.box("front", 0, 8.53, 9.35, -.01, .037, .34, 3.94, green)
    k.leaf(o, "front", 0, 1.54, 1.18, .16, 2.42, BROWN, "#544236", 1)
    k.pane(o, "front", 0, .95, 2.13, 2.54, 2.98, BROWN, 2, out=.083, glass="#394448")
    _barred(k, o, "front", 0, 4.13, 2.13, 1.12, 2.94, WHITE, WHITE, 3)
    k.flight(o, "front", 1.24, 5.83, 8.54, .37, 1.78, "#a9a69d", 2)
    k.leaf(o, "front", 1.24, 7.14, 1.3, .37, 2.62, "#858986", METAL)
    o.box("front", 1.24, 6.65, 7.65, .09, .122, .58, 2.44, "#959a98")
    o.box("front", 1.24, 7.45, 7.69, .1, .18, 1.34, 1.4, IRON)
    o.j.blocks += foliage([(8.6, 9.28, .04, 2.95), (8.5, 9.62, 2.67, 3.52),
                           (7.94, 8.9, 3.41, 3.8)], size=.37)
    for t in (10.94, 13.82, 16.7):
        a, b = t-1.08, t+1.08
        k.pane(o, "front", 0, a, b, .98, 2.95, "#757670", 3, .72, glass="#39464b")
        for x in (a-.21, b+.08):
            o.box("front", 0, x, x+.135, -.02, .24, .81, 3.12, "#d5d5cd")
        for y in (.78, 3.04):
            o.box("front", 0, a-.235, b+.235, -.01, .25, y, y+.12, "#c8c8bf" if y < 1 else white)
    for x in (.29, 18.18):
        _pipe(o, "front", 0, x, 4.03, edge)

    # Irregular areas of missing limewash and exposed grey plaster.
    for i, (x, y, w, h) in enumerate(((.42, .39, .87, .31), (2.43, 2.56, .42, .89),
                                     (2.8, .36, 1.72, .43), (4.11, .38, 1.34, .24),
                                     (5.01, 3.54, .76, .33), (9.3, .38, 1.1, .49),
                                     (10, 3.46, 2.71, .42), (12.18, .51, .33, .85),
                                     (13.7, .36, 1.71, .34), (16.71, 3.26, 1.29, .58),
                                     (17.52, .33, .72, .37))):
        for j in range(4):
            a = x+j*w/5
            z = y+h*(.62+.1*((i+j*3) % 4))
            _panel(o, 0, [(a, y), (a+.28*w, y), (a+.37*w, z-.08), (a+.09*w, z)],
                   ("#b1b1a7", "#c0bdb4", "#cbc9be")[(i+j) % 3], .048+.007*j)

    # The yard falls by about 0.6 m. Roof levels share the ground datum
    # at the centre, so a modest pitch gives 7 to 7.9 m above local grade.
    _mono(k, o, (18.46, 25.66, 5.08, 22.67), 6.97, 7.32, dirty, "#777772", over=.17)
    o.block(17.16, 18.46, 7.19, 14.3, 4.12, 6.58, dirty, METAL)
    _mono(k, o, (16.91, 18.46, 14.3, 21.92), 6.39, 6.48, dirty, METAL, over=.03)
    for t in (20.58, 23.45):
        k.pane(o, "front", 5.08, t-.39, t+.39, 4.72, 6.16, "#dad8cd", 2, .65,
               casing="#aaa699", wide=.13)
    k.leaf(o, "front", 5.08, 21.97, 1.03, .15, 2.23, "#777772", METAL, 1)
    _pipe(o, "front", 5.08, 25.36, 6.93)
    o.box("back", 22.67, 18.46, 25.66, 0, .068, -.8, 7.19, back)
    for t in (20.1, 24.04):
        _vent(o, "back", 22.67, t, 5.93, .69)

    # Painted shapes on the Raginisa wall, kept below the barred openings.
    gold, violet, ink, blue = "#c9b23c", "#8a6a9a", "#2b2b2e", "#7fb0a8"
    patches = (
        (gold, [(5.09, -.38), (8.98, -.38), (10.55, .91), (7.86, 1.98), (5.09, 1.66)]),
        (violet, [(7.35, -.45), (11.8, -.45), (13.25, 1.43), (10.6, 1.95), (8.99, 1.47)]),
        (blue, [(11.1, -.62), (15.74, -.62), (17.32, .94), (15.1, 1.81), (12.9, 1.53)]),
        (gold, [(15.19, -.76), (20.2, -.76), (20.47, 1.11), (17.77, 1.62)]),
        (violet, [(18.4, -.79), (22.66, -.79), (22.66, 1.42), (21.05, 1.54)]),
        (WHITE, [(6.27, .7), (9.06, .25), (11.8, .78), (10.95, 1.46), (8.2, 1.27)]),
        (ink, [(9.44, -.14), (13.18, .66), (15.39, .57), (12.94, -.05)]),
        (WHITE, [(15.92, .17), (18.72, .03), (21.21, 1.01), (18.93, 1.32)]),
        (blue, [(19.08, -.59), (21.9, -.36), (22.65, .8), (20.5, .47)]),
    )
    for i, (color, points) in enumerate(patches):
        _panel(o, 25.66, points, color, .064+i*.007, side="right")
    for j, d in enumerate((7.54, 11.39, 15.58, 19.75)):
        for x in (d-.69, d+.69):
            _barred(k, o, "right", 25.66, x, .77, 4.29, 6.22, "#dddcd2", grille)
        _barred(k, o, "right", 25.66, d, 1.48, 2.08-.1*j, 3.43-.09*j, BROWN, grille)
    for d in (5.24, 22.45):
        _pipe(o, "right", 25.66, d, 6.93 if d < 6 else 7.24)

    _mono(k, o, (10.48, 20.5, 22.67, 27.82), 2.39, 3.01, white, "#545452", "t", .17)
    _mono(k, o, (10.48, 18.46, 21.92, 22.67), 2.39, 2.884, white, "#545452", "t", .065)
    for t in (11.73, 14.05, 16.37):
        _barred(k, o, "back", 27.82, t, 1.15, .81, 1.68, WHITE, grille)
    k.leaf(o, "back", 27.82, 19.12, 1.17, -.5, 1.69, "#716655", METAL)
    o.block(18.22, 20.01, 27.82, 28.27, -1.05, -.51, GREY)
    k.slab(o, 18.16, 20.11, 27.76, 28.7, 2, 1.85, METAL, thick=.075)
    o.body(0, 5.14, 14.3, 25.69, 4.13, color="#c0bfb7", plinth_m=.28)
    o.block(-.15, 5.28, 14.28, 25.84, 4.1, 4.3, "#787975")
    k.leaf(o, "right", 5.14, 16.46, 1.06, -.32, 1.97, METAL, grille)
    for d in (19.16, 22.85):
        _barred(k, o, "right", 5.14, d, 1.3, 1.38, 2.47, dirty, grille)
    _finish(k, o, 250080269, "Dawna łaźnia miejska, ul. Łazienna 8", [22.977378, 53.8457175],
            white, edge, "#999993", "25.7 by 27.8 m. The low roof is about 4.2 m and the Raginisa block rises "
            "from about 7 to 7.9 m above the falling ground. The rear wing is assumed to be 4.3 m under the trees.",
            "Worn white and pale green plaster, recessed metal door and climbing plant on Łazienna. Paired windows, "
            "grilles and abstract patches of paint on Raginisa. Patch outlines, rear service doors and hidden sides "
            "are estimates. The former chimney has been removed. The town library described the bath in 2024.")


def _stairs(k, o, x, width, d, level, n, stone, rail, base=-.24, ornate=False):
    a, b = x-width/2, x+width/2
    run, rise = .305, (level-base)/n
    for j in range(n):
        y, z = level-j*rise, d-run*j
        o.block(a, b, z-run, z, base-.44, y, stone)
        o.block(a-.025, b+.025, z-run-.027, z, y-.048, y, "#48484a" if ornate else "#ae6049")
    for t in (a+.08, b-.08):
        for j in range(2*n):
            z, y = d-run*(j+.5)/2, level-rise*(j+.5)/2
            o.block(t-.023, t+.023, z-.023, z+.023, y-.01, y+1.02, rail)
            if ornate and j % 2:
                for h in (.34, .68):
                    o.block(t-.049, t+.049, z-.05, z+.05, y+h, y+h+.09, rail)
        for h in (.28, .99):
            k.slab(o, t-.043, t+.043, d-run*n, d, base+h, level+h, rail, thick=.065)
        o.block(t-.065, t+.065, d-run*n-.05, d-run*n+.08, base-.28, base+1.09, rail)


def _fence(k, o, posts, d, brick, gap, arched):
    for x in posts:
        o.block(x-.176, x+.176, d-.176, d+.176, -.72, 1.15, brick)
        o.j.blocks[-1]["pattern"] = "brick"
        o.block(x-.217, x+.217, d-.217, d+.217, 1.15, 1.25, GREY)
    for a, b in zip(posts, posts[1:]):
        if a in gap:
            continue
        o.block(a, b, d-.123, d+.123, -.72, .03, GREY)
        for y in (.16, .86):
            o.block(a, b, d-.032, d+.032, y, y+.044, IRON)
        n = round((b-a)/.153)
        for j in range(1, n):
            x = a+j*(b-a)/n
            y = .97 + (.31*(1-(2*j/n-1)**2) if arched else .06*(j % 2))
            o.block(x-.019, x+.019, d-.019, d+.019, .155, y+.045, IRON)
        if arched:
            for j in range(8):
                y, z = [.95+.31*(1-(i/4-1)**2) for i in (j, j+1)]
                k.slab(o, a+(b-a)*j/8, a+(b-a)*(j+1)/8, d-.023, d+.023, y, z, IRON, "t", .046)


def _arch(o, x, d, radius, y, rise, width, color, out, inner=0, n=16, joints=False):
    def point(j, offset):
        angle = pi*j/n
        return (x+(radius+offset)*cos(angle), y+(rise+offset)*sin(angle))

    for j in range(n):
        points = [point(j, 0), point(j, width), point(j+1, width), point(j+1, 0)]
        _panel(o, d, points, "#b06549" if joints and j % 2 else color, out, inner)


def _tiles(o, rect, low, high, color, along=True, over=.3, hip=0):
    """Tile courses on both slopes and a rounded-looking double ridge cap."""
    a, b, f, z = rect
    x, y, u, v = (f, z, a, b) if along else (a, b, f, z)
    mid, run = (x+y)/2, (y-x)/2
    slope = (high-low)/run
    for sign in (-1, 1):
        for i in range(1, round((run+over)/.34)+1):
            t = i*.34
            if t > run+over-.07:
                break
            c = mid+sign*t
            h = high-slope*t
            trim = (hip-t)*(.9+.25/hip) if t < hip else 0
            o.block(*((u-.22+trim, v+.22-trim, c-.034, c+.034) if along else (c-.034, c+.034, u-.22, v+.22)),
                    h-.047, h+.026, color)
    for w, lift in ((.1, .042), (.055, .087)):
        o.block(*((u-.23+hip, v+.23-hip, mid-w, mid+w) if along else (mid-w, mid+w, u-.23, v+.23)),
                high-.07, high+lift, color)


def _eight(k, o):
    wall, roof, tile = "#cdc6ba", "#71483c", "#643f35"
    o.body(0, 4.9, .04, 9.77, 5.66, color=wall, plinth_m=1.04)
    o.body(4.9, 9.04, .63, 10.51, 5.66, color=wall, plinth_m=1.04)
    # The front of the right half stands back under the common gable.
    for a, b, f, z, lo, hi in ((0, 4.52, .04, 9.77, 5.79, 10.01),
                                (4.52, 4.9, .04, 9.77, 10.01, 9.655),
                                (4.9, 9.04, .63, 10.51, 9.655, 5.79)):
        k.sheet(o, "front", f, a, b, (5.58, lo-.085), (5.58, hi-.085), wall, 0, f-z)
    # Keep one continuous tile pitch across the half-metre recess.
    for a, b, lo, hi in ((-.36, 4.52, 5.45, 10.01), (4.52, 9.4, 10.01, 5.45)):
        k.slab(o, a, b, -.21, 10.76, lo-.14, hi-.14, roof, "t", .14)
        k.slab(o, a, b, -.24, -.1, lo-.19, hi-.19, tile, "t", .2)
    _tiles(o, (0, 9.04, .04, 10.51), 5.79, 10.01, tile, False)
    o.block(4.42, 4.79, -.13, .14, .1, 9.71, "#e1dbcc")
    o.block(4.31, 4.87, -.16, .14, 1.05, 1.23, "#b8ab9a")
    for y in (2.84, 5.27):
        k.pane(o, "front", .04, 2.78, 4, y, y+1.39, BROWN, 2, casing="#e5dece", wide=.135)
        k.pane(o, "front", .63, 5.29, 7.66, y, y+1.26, BROWN, 4, .72,
               casing="#e7dfd1", wide=.13)
        o.box("front", .63, 5.13, 7.81, 0, .185, y-.19, y-.09, tile)
    _panel(o, .04, [(2.66, 7.4), (4.11, 7.4), (4.11, 8.8)], BROWN, .087)
    _panel(o, .04, [(2.9, 7.49), (4.02, 7.49), (4.02, 8.56)], GLASS, .11)
    o.box("front", .04, 3.64, 3.697, .1, .138, 7.45, 8.22, BROWN)
    _garage(o, "front", .63, 6.92, 3.02, 2.19, "#634637")
    k.slab(o, 5.05, 8.84, -.83, .67, 2.26, 2.67, roof)
    for j in range(15):
        t = 5.12+.257*j
        k.slab(o, t, t+.041, -.83, .67, 2.36, 2.77, tile, thick=.052)

    # Round opening through a projecting porch. Short panels fill the
    # spandrels above the opening so the arch has a real soffit.
    x, d, y, radius = 1.45, -.96, 3.07, .88
    o.block(.29, 2.61, d, .05, -.48, 1.37, "#954835")
    for t in (.29, 2.33):
        o.block(t, t+.28, d, .05, 1.37, 4.28, wall)
        o.box("front", d, t+.022, t+.258, -.01, .11, 1.37, y, "#994c35", pattern="brick")
    for j in range(16):
        a, b = pi*j/16, pi*(j+1)/16
        k.sheet(o, "front", d, x-radius*cos(a), x-radius*cos(b),
                (y+radius*sin(a), 4.28), (y+radius*sin(b), 4.28), wall, 0, -1.02)
    _arch(o, x, d, radius, y, radius, .225, "#994c35", .12, -.04, 19, True)
    k.slab(o, .16, 2.72, -1.15, .12, 4.27, 4.56, tile)
    k.pane(o, "front", .04, .94, 1.96, 1.48, 3.47, BROWN, 2, .73)
    _stairs(k, o, x, 1.78, d, 1.37, 9, "#923e30", IRON, -.31)

    o.block(0, 2.63, 4.18, 6.94, 5.46, 7.14, wall)
    o.roof("gable", "parallel", (0, 2.66, 4.18, 6.94), 7.14, 8.31, .12, color=roof, gable=wall)
    k.pane(o, "left", 0, 4.95, 6.12, 5.68, 6.94, BROWN, 2)
    k.many(o, "left", 0, (2.02, 5.44, 8.03), 1.21, (2.62,), 1.41, BROWN)
    k.many(o, "right", 9.04, (2.78, 7.82), 1.41, (2.73,), 1.39, BROWN)
    for line, at in ((9.77, 3.02), (10.51, 6.22)):
        k.many(o, "back", line, [at], 1.56, (2.65, 5.39), 1.44, BROWN)
    for t, z, h in ((4.03, 2.42, 10.63), (4.48, 7.14, 10.31)):
        k.stack(o, t, z, 9.12, h, (1.12 if z < 3 else .83, 1.4 if z < 3 else .74), "#a86651")
    _fence(k, o, (-.38, .56, 2.41, 4.8, 8.82, 10.07), -4.46, "#d1d1cb", (.56, 4.8), False)
    for t, z, h in ((-.57, -1.59, 3.7), (-.33, -2.96, 2.91), (9.56, -2.99, 3.16)):
        tree = spruce(t, z, h, .55)
        tree[0]["from_m"] = -.72
        o.j.blocks += tree
    tree = spruce(3.71, -2.24, 2.84, .89, "#908836", "#bfac51")
    tree[0]["from_m"] = -.72
    o.j.blocks += tree
    _finish(k, o, 440237470, "Dom z łukowym gankiem, ul. Szkolna 8", [22.9770334, 53.8455972],
            wall, roof, "#a89988", "9.0 by 10.5 m, ridge at 10 m with a cross gable at 8.3 m.",
            "Beige render, stepped gable front with a plaster pier, triangular light and a brown tiled brow over "
            "the garage. Iron rails climb to a brick arch. Garden layout, side gable and rear openings estimated.", BROWN)


def _belly(o, x, d, y, width, depth):
    a, b = x-width/2, x+width/2
    o.block(a-.08, b+.08, d-depth, d+.03, y-.16, y, "#d8d6ca")
    for t in (a, b):
        for v in (.18, .95):
            o.block(t-.026, t+.026, d-depth, d, y+v, y+v+.045, IRON)
        for j in range(5):
            z = d-depth*(j+.5)/5
            o.block(t-.018, t+.018, z-.018, z+.018, y, y+.97, IRON)
    for h, off in ((.08, .045), (.43, .14), (.95, 0)):
        o.block(a-.019, b+.019, d-depth-off-.03, d-depth-off+.03, y+h, y+h+.043, IRON)
    n = round(width/.14)
    for i in range(n+1):
        t = a+i*width/n
        profile = [(0, 0), (.17, .44), (.13, .62), (0, .79), (0, .97)]
        for (u, h), (v, z) in zip(profile, profile[1:]):
            # A narrow panel in the plane normal to the balcony front.
            p, q = d-depth-u, d-depth-v
            _panel(o, t, [(p-.02, y+h), (p+.02, y+h), (q+.02, y+z), (q-.02, y+z)],
                   IRON, .017, -.017, "right")


def _three(k, o):
    wall, slate, pale = "#cfc08a", "#43484e", "#ebebe5"
    # A deep front eave shifts the ridge to d=4.3. Close the soffit all
    # the way back to the facade and keep the tile courses off the hips.
    main = (0, 12.33, -.9, 9.54)
    o.body(0, 12.33, 0, 9.54, 7.59, color=wall, plinth_m=1.68)
    o.block(0, 12.33, -.9, 0, 7.48, 7.59, "#d4c897")
    o.roof("half_hip", "parallel", main, 7.59, 12.76, .16, color=slate, gable=wall, hip_from=.84)
    _tiles(o, main, 7.59, 12.76, "#373e44", over=.16, hip=.84)
    for side, line in (("front", 0), ("back", 9.54)):
        o.box(side, line, 0, 12.33, 0, .105, 1.61, 1.77, pale)
        for t in (.28, 12.05):
            _pipe(o, side, line, t, 7.43, GREEN)
            o.box(side, line, t-.053, t+.053, .02, 1.07 if side == "front" else .19, 7.36, 7.45, GREEN)
        off = 1.05 if side == "front" else .15
        o.box(side, line, -.16, 12.49, off-.065, off+.065, 7.32, 7.45, "#3d5148")
    for x in (1.45, 3.84, 9.86, 11.44):
        k.pane(o, "front", 0, x-.52, x+.52, 2.76, 4.26, GREEN, 2, .69, casing=pale, wide=.135)
        o.box("front", 0, x-.72, x+.72, 0, .202, 2.57, 2.67, pale)
    for door, small in ((1.58, 3.8), (11.26, 9.81)):
        k.pane(o, "front", 0, small-.36, small+.36, 5.78, 7.16, GREEN, 2, casing=pale, wide=.13)
        k.pane(o, "front", 0, door-.54, door+.54, 5.18, 7.16, GREEN, 2, .72, casing=pale, wide=.13)
        _belly(o, door, 0, 5.07, 1.69, .77)

    # The bay is carried on two columns. Its slanted returns leave the
    # entrance and the full depth of the landing open below the triple light.
    x = 7.21
    o.block(5.5, 8.92, -1.42, 0, -.54, 1.77, "#cecbc1", "#494848")
    k.pane(o, "front", 0, 6.21, 8.21, 1.88, 4.24, GREEN, 4, .74, casing="#7a806e", wide=.18)
    o.box("front", 0, 7.15, 7.27, .09, .16, 1.8, 4.31, GREEN)
    for t in (5.89, 8.53):
        _prism(o, [(t+.18*cos(j*pi/6), -1.12+.18*sin(j*pi/6)) for j in range(12)], 1.77, 4.82, GREEN)
        for y in (1.77, 4.59):
            o.block(t-.24, t+.24, -1.36, -.88, y, y+.23, "#386e52")
    _stairs(k, o, x, 2.36, -1.42, 1.77, 11, "#272728", GREEN, -.23, True)
    for low, high, out, color in ((4.77, 5.02, .09, pale), (5.02, 8.22, 0, "#dbdcdb"),
                                  (8.22, 8.44, .12, pale), (8.44, 9.73, 0, "#dbdcdb")):
        plan = [(5.06-out, .02), (5.06-out, -.67), (5.82-out, -1.52-out),
                (8.6+out, -1.52-out), (9.36+out, -.67), (9.36+out, .02)]
        _prism(o, plan, low, high, color)
    k.pane(o, "front", -1.52, 6.15, 8.27, 5.63, 7.64, GREEN, 3, .7, casing=pale, wide=.18)
    o.box("front", -1.52, 5.9, 8.52, 0, .24, 5.39, 5.54, pale)
    o.block(5.06, 9.36, 0, 3.63, 7.85, 9.73, "#dbdcdb")
    o.block(4.93, 9.78, -1.52, 3.63, 9.73, 9.97, pale)
    o.roof("gable", "perpendicular", (4.93, 9.78, -1.52, 4.45), 9.97, 12.36, .27, color=slate, gable=pale)
    k.pane(o, "front", -1.52, 6.64, 7.78, 8.55, 10.54, GREEN, 2, .7, casing=pale, wide=.14)
    _belly(o, x, -1.52, 8.44, 2.0, .68)
    _dormer(k, o, 10.55, 1.37, 8.8, 6.06, 8.37, 9.87, 10.72, wall, slate, "back", frame=GREEN)
    for side, line in (("left", 0), ("right", 12.33)):
        k.many(o, side, line, (2.3, 6.94), 1.07, (2.8, 5.85), 1.37, GREEN)
        k.many(o, side, line, (3.91, 5.63), .92, (8.8,), 1.43, GREEN)
    k.many(o, "back", 9.54, (1.78, 4.39, 7.56, 10.52), 1.4, (2.78, 5.8), 1.46, GREEN)
    _fence(k, o, (-.24, 2.78, 5.83, 8.59, 10.69, 12.66), -5.72, "#ceb17b", (5.83,), True)
    _finish(k, o, 250098890, "Żółty dom z wykuszem, ul. Szkolna 3", [22.9755067, 53.8444859],
            wall, slate, "#e0dcd1", "12.3 by 9.5 m. The ridge runs along Szkolna at 12.7 m. A lower projection "
            "breaks the rear slope.", "Green joinery and ornamental stair rails, eleven stone steps, a faceted "
            "pale bay on green columns and three bowed iron balconies. The depth of the turret, clipped roof ends "
            "and courtyard windows are estimated.", GREEN)


def _six(k, o):
    wall, orange, tile = "#bdb8ae", "#c9834f", "#8e4735"
    main = (0, 10.59, 0, 11.39)
    o.body(*main, 7.19, color=wall, plinth_m=.37)
    o.roof("gable", "parallel", main, 7.19, 11.1, .24, color=tile, gable=wall, verge_m=(.23, .16))
    _tiles(o, main, 7.19, 11.1, "#7a4132")
    k.stack(o, 3.55, 6.32, 10.18, 11.71, (.74, .66), "#ac6a52")
    # The roof returns at right angles to meet the warehouse wall.
    _mono(k, o, (5.81, 10.59, 11.39, 14.56), 7.27, 10.7, wall, tile, "t", .16)
    # The mapped warehouse (440236838) lies a quarter metre beyond the
    # shop footprint. The party wall follows its slight skew.
    _prism(o, [(10.58, 0), (10.862, 0), (10.836, 14.56), (10.58, 14.56)], -.7, 7.15, wall)
    o.block(10.39, 10.84, .02, 3.02, 7.11, 8.63, wall, tile)
    o.block(10.39, 10.83, 14.56, 18.63, -.7, 7.56, wall, tile)
    k.sheet(o, "right", 10.83, 14.56, 16.61, (7.5, 9.77), (7.5, 7.83), wall, 0, -.44)
    k.slab(o, 10.38, 10.83, 14.56, 16.61, 9.72, 7.78, tile)
    k.sheet(o, "front", 7.39, 5.81, 10.59, (7, 7.18), (7, 10.61), wall, 0, -4)
    k.slab(o, 5.8, 10.75, 7.39, 11.5, 7.14, 10.69, tile, "t")
    _mono(k, o, (3.71, 5.81, 14.56, 18.63), 3.69, 3.02, wall, "#85817b", ribs=5)
    _mono(k, o, (5.81, 10.55, 14.56, 18.63), 5.17, 2.86, wall, "#85817b", ribs=11)
    _dormer(k, o, 2.04, 1.64, 10.97, 8.2, 7.58, 8.64, 9.32, wall, tile, "back")
    k.leaf(o, "back", 18.63, 5.18, 1.24, .12, 2.32, BROWN, METAL, 1)
    k.pane(o, "back", 18.63, 7.23, 9.39, 1.18, 2.29, WHITE, 3)
    k.many(o, "left", 0, (2.65, 5.45, 8.57), 1.49, (1.14, 4.69), 1.67, WHITE, 2, transom=.69)
    k.pane(o, "left", 0, 4.86, 6.69, 7.72, 9.27, WHITE, 3)
    k.many(o, "back", 11.39, (1.77, 4.23), 1.23, (1.25, 4.67), 1.61, WHITE)
    k.pane(o, "back", 14.56, 7.23, 9.39, 5.34, 6.84, WHITE, 3)
    # The segmental cornice and the fanlight share a vertical axis.
    x = 5.26
    cap = [(x+2.09*cos(j*pi/20), 8.28+.89*sin(j*pi/20)) for j in range(21)]
    _panel(o, 0, [(3.17, 3.58), (7.35, 3.58), *cap], orange, .28, -2.94)
    _arch(o, x, 0, 2.09, 8.28, .89, .22, WHITE, .48, -.82, 20)
    _arch(o, x, 0, 2.09, 8.28, .89, .074, "#dcdad4", .536, .41, 20)
    for t in (1.56, 9.01):
        k.pane(o, "front", 0, t-.83, t+.83, 4.72, 6.39, WHITE, 3, .71, casing="#e4dfd4", wide=.14)
    k.pane(o, "front", -.28, x-1.42, x+1.42, 4.69, 7.04, WHITE, 4, .64, out=.094)
    fan = [(x+1.42*cos(j*pi/18), 7.18+.86*sin(j*pi/18)) for j in range(19)]
    _panel(o, -.28, fan, GLASS, .105)
    _arch(o, x, -.28, 1.42, 7.18, .86, .125, WHITE, .164)
    for t in (-.71, 0, .71):
        o.box("front", -.28, x+t-.033, x+t+.033, .096, .16, 7.09, 7.2+.86*sqrt(1-(t/1.42)**2), WHITE)
    o.box("front", -.28, x-1.52, x+1.52, .03, .15, 7.03, 7.2, WHITE)
    o.box("front", 0, 0, 10.58, 0, .083, .26, 3.71, "#ca8d78")
    for j in range(1, 21):
        t = .503*j
        o.box("front", 0, t, t+.014, .08, .1, .26, 3.71, "#e5b29d")
    for j in range(9):
        y = .52+j*.37
        o.box("front", 0, 0, 10.59, .08, .1, y, y+.014, "#e5b29d")
    for y, h, out in ((3.58, .22, .39), (3.8, .075, .44)):
        o.box("front", 0, -.05, 10.63, 0, out, y, y+h, WHITE)
    for t in (2.16, 8.38):
        k.pane(o, "front", -.085, t-1.57, t+1.57, .64, 3.16, WHITE, 3, .78, out=.07, glass="#50626b")
    k.pane(o, "front", -.085, 4.32, 6.21, .53, 3.16, WHITE, 2, .78, out=.08)
    for t in (5.13, 5.4):
        o.box("front", 0, t-.024, t+.024, .17, .265, 1.27, 1.87, METAL)
    o.block(4.04, 6.55, -1.73, 0, -.54, .42, GREY)
    k.flight(o, "front", -1.73, 4.04, 6.55, .42, .94, GREY, 3)
    k.sheet(o, "front", -.38, .08, 4.04, (-.7, -.21), (-.7, .42), "#aba79f", 1.35)
    for d in (-1.68, -.43):
        for j in range(6):
            t, h = .11+.782*j, -.215+.126*j
            o.block(t-.026, t+.026, d-.026, d+.026, h-.04, h+.94, METAL)
        for h in (.48, .92):
            k.slab(o, .1, 4.06, d-.027, d+.027, h-.21, h+.42, "#868a89", "t", .052)
    for t in (.18, 10.42):
        _pipe(o, "front", -.072, t, 7.02)
    _finish(k, o, 440237603, "Dom ze sklepem, ul. Szkolna 6", [22.9768632, 53.8454693],
            wall, tile, "#898982", "10.6 by 18.6 m overall. The front ridge is at 11.1 m and the return rises to "
            "10.7 m against the warehouse. A lower service wing closes the yard.",
            "Grey beige render, an orange bay with an arched window under a white cornice, salmon wall tiles, "
            "two shop windows and double doors. The ramp length and rear openings are inferred.")


def _hotel(k, o):
    wall, trim, tile = "#eef0f1", "#f4f3f0", "#4a4f56"
    wood, blue, stone = "#8a5238", "#668696", "#737473"
    front = 4.86
    # The falling ground under the garage puts its sill below the main datum.
    # The existing Kopernika wall cuts across the corner at a slight angle.
    _prism(o, [(0, 8.4), (8.91, 8.4), (8.91, 8.417), (0, 8.615)], -.9, 8.77, wall)
    for a, b, z in ((0, 8.91, 8.41), (8.91, 27.46, 11.61)):
        o.body(a, b, front, z, 7.82, color=wall, plinth_m=.79)
        k.sheet(o, "right", b, front, min(z, 9.68), (7.72, 7.91),
                (7.72, 7.91+.45*(min(z, 9.68)-front)), wall, 0, a-b)
        k.slab(o, a-.08, b+.08, 4.61, min(z+.29, 9.68), 7.76,
               7.76+.45*(min(z+.29, 9.68)-4.61), tile, thick=.12)
    o.block(8.91, 27.46, 9.68, 11.61, 7.8, 9.97, wall)
    k.slab(o, 8.78, 27.56, 9.66, 11.71, 10.04, 9.88, tile)
    _mono(k, o, (21.39, 27.46, 0, front), 2.72, 2.99, "#d7d7d4", METAL, over=.08)

    # Carry the string, framed panels and dentils of the Kopernika wing
    # across the street front and around the end of the return.
    for side, line, a, b in (("front", front, 0, 27.46), ("left", 0, front, 8.74),
                             ("right", 27.46, front, 11.61)):
        for y, h, out, color in ((.75, .16, .117, "#b9764a"), (4.11, .16, .145, trim),
                                 (4.27, .79, .068, "#ced0d4"), (5.06, .16, .16, trim),
                                 (7.3, .1, .12, trim), (7.68, .2, .29, trim), (7.88, .11, .36, "#dddeda")):
            o.box(side, line, a, b, 0, out, y, y+h, color)
        for j in range(round((b-a)/.6)):
            t = a+.13+.6*j
            o.box(side, line, t, t+.295, 0, .213, 7.46, 7.68, trim)
    for t in (1.93, 4.93, 12.52, 15.36, 18.2, 24.36):
        for a, b, y, z in ((-.62, .62, 4.37, 4.43), (-.62, .62, 4.91, 4.97),
                           (-.62, -.56, 4.43, 4.91), (.56, .62, 4.43, 4.91)):
            o.box("front", front, t+a, t+b, .06, .13, y, z, trim)
        large = t < 6
        w = .55 if large else 1.41 if t > 21 else .47
        for upper in (False, True):
            if not upper and t > 21:
                continue
            y, z = (5.49, 7.06) if upper else (1.16, 3.41)
            if not large and t < 21:
                y += .42 if upper else .96
            k.pane(o, "front", front, t-w, t+w, y, z, WHITE if upper else wood,
                   3 if t > 21 else 2, .71 if large else 0, trim, .19, .092, blue if upper else GLASS)
            o.box("front", front, t-w-.24, t+w+.24, 0, .21, y-.21, y-.105, "#d4d4d0")
            if large:
                o.box("front", front, t-w-.23, t+w+.23, 0, .19, z+.095, z+.205, trim)
                o.box("front", front, t-w-.31, t+w+.31, 0, .24, z+.205, z+.273, "#757980")
    bay = 3.55
    o.block(6.52, 10.87, bay, front+.07, -.76, 8.19, wall)
    for t in (6.8, 10.59):
        o.box("front", bay, t-.19, t+.19, 0, .16, .02, 8.13, trim)
        for y in (.02, .38, 3.0, 7.84):
            o.box("front", bay, t-.25, t+.25, 0, .22, y, y+.18, "#d7d7d2")
    for a, b in ((7.29, 8.67), (8.73, 10.11)):
        k.pane(o, "front", bay, a, b, .34, 2.92, wood, 2, .77, out=.12)
        o.box("front", bay, a-.06, b+.06, .12, .18, .27, .69, wood)
    for y in (3.28, 5.61):
        k.pane(o, "front", bay, 7.19, 10.21, y, y+2.04, WHITE, 4, .67, out=.12, glass=blue)
        for side, t in (("left", 6.52), ("right", 10.87)):
            k.pane(o, side, t, 3.78, 4.6, y, y+2.04, WHITE, 2, .67, out=.09, glass=blue)
    for y in (3.03, 5.39, 7.95):
        o.block(6.41, 10.98, 3.29, front, y, y+.17, trim)
    k.flight(o, "front", bay, 6.57, 10.82, .25, 1.02, stone, 3)
    o.block(6.4, 10.99, 3.25, front, 8.14, 8.31, tile)
    _garage(o, "front", 0, 24.37, 4.45, 2.19, "#3d4146", -.06)
    for j in range(4):
        x = 22.23+j*1.09
        for i in range(3):
            y = .045+i*.692
            o.box("front", 0, x, x+.99, .122, .16, y, y+.596, "#4b5155")
    k.slab(o, 21.76, 26.98, -1.32, .04, 2.27, 2.53, "#849da4", thick=.071)
    for j in range(7):
        x = 21.76+j*.86
        k.slab(o, x, x+.055, -1.33, .05, 2.235, 2.495, tile)
    k.sheet(o, "right", 26.74, -3.3, .05, (-1.35, -.34), (-1.35, -.06), "#9c9b96", 0, -4.74)
    for x in (21.56, 26.95):
        k.sheet(o, "right", x, -3.3, 0, (-1.33, .19), (-1.33, .52), "#514d49", .27, -.05)
        for j in range(4):
            t = -3.3+.825*j
            o.box("right", x, t, t+.793, .25, .294, -.48, .12+.083*j, "#66605c")
        k.slab(o, x-.08, x+.3, -3.3, 0, .185, .51, stone)
    for t in (.38, 11.35, 20.86, 27.16):
        _pipe(o, "front", front, t, 7.81, "#3c4147")
    k.many(o, "back", 11.61, (10.45, 13.79, 17.28, 20.69, 24.64), 1.13, (1.41, 5.56), 1.55,
           WHITE, transom=.7, glass=blue)
    k.many(o, "right", 27.46, (6.48, 9.58), 1.14, (1.25, 5.56), 1.56, WHITE, glass=blue)
    _finish(k, o, 1491859813, "Tylne skrzydło hotelu, ul. Szkolna", [22.9755345, 53.8445067],
            wall, tile, "#a9a59c", "27.5 m along Szkolna. The low roof rises from about 8 to 10.1 m "
            "and the garage projects 4.9 m towards the street.",
            "White pilasters, moulded window hoods and framed panels continue the cornice and colour details "
            "of the long wing on Kopernika. The entrance has two tiers of blue glazing above brown doors. "
            "The garage canopy, ramp and yard openings are approximate.")


def _shop(k, o):
    siding, roof, old = "#e5e0d1", "#396448", "#beb6a3"
    front = (.03, 5.19, .02, 7.61)
    o.body(*front, 3.25, color=siding, pattern="timber", plinth_m=.37)
    o.roof("gable", "perpendicular", front, 3.25, 5.46, .22, color=roof, gable=siding, pattern="timber")
    _mono(k, o, (0, 5.25, 7.61, 15.58), 5.09, 3.98, old, "#797b71", "t", ribs=18)
    for a, b, y, z in ((-.19, 2.61, 3.062, 5.46), (2.61, 5.41, 5.46, 3.062)):
        k.slab(o, a, b, -.28, -.16, y-.112, z-.112, roof, "t", .143)
        for j in range(18):
            d = -.14+.45*j
            k.slab(o, a, b, d, d+.036, y-.008, z-.008, "#31523e", "t", .044)
    for side, line in (("left", .03), ("right", 5.19)):
        o.box(side, line, -.22, 7.73, .1, .27, 2.98, 3.1, roof)
        for d in (.16, 7.45):
            _pipe(o, side, line, d, 3.09, roof)
        k.many(o, side, line, (2.02, 5.32), 1.55, (1.17,), 1.38, WHITE, 3, transom=.68)
    k.pane(o, "front", .02, .44, 2.94, .81, 2.73, GREEN, 3, .77, casing=WHITE, wide=.14)
    k.pane(o, "front", .02, 3.52, 4.68, .38, 2.73, GREEN, 2, .79, casing=WHITE, wide=.14)
    o.box("front", .02, 3.44, 4.76, 0, .13, .25, .6, GREEN)
    k.flight(o, "front", .02, 3.24, 4.96, .29, .72, GREY, 2)
    _vent(o, "front", .02, 2.61, 3.91)
    k.leaf(o, "right", 5.25, 9.16, 1.12, .24, 2.45, "#715343", WHITE, 2)
    k.pane(o, "right", 5.25, 11.84, 13.47, 1.52, 2.83, WHITE, 3)
    k.many(o, "back", 15.58, (1.34, 3.85), 1.14, (1.52,), 1.31, WHITE, 2, transom=.66)
    _pipe(o, "right", 5.25, 15.37, 3.92)
    _finish(k, o, 439609927, "Skrzydło sklepowe w głębi posesji, ul. Szkolna 3", [22.9754346, 53.844432],
            siding, roof, "#9d9b93", "5.3 by 15.6 m. The 5.5 m gable gives way to a shallow crossfall "
            "of 5.1 to 4 m at the rear.", "Pale horizontal siding, green sheet roof and gutters. The shop "
            "openings and the finish of the older rear part are inferred. Placed on its own mapped footprint.")


def _wood(k, o):
    boards, roof, batten = "#8f3a2c", "#664138", "#652f24"
    rect = (0, 8.13, 1.55, 7.19)
    o.body(*rect, 3, color=boards, pattern="timber", plinth_m=.33)
    o.roof("gable", "parallel", rect, 3, 5.6, .23, color=roof, gable=boards, pattern="timber")
    for j in range(32):
        t = -.14+.27*j
        for a, b, y, h in ((1.32, 4.37, 2.79, 5.6), (4.37, 7.42, 5.6, 2.79)):
            k.slab(o, t, t+.051, a, b, y-.014, h-.014, "#56342e", thick=.055)
    o.block(-.23, 8.37, 4.28, 4.46, 5.53, 5.67, roof)
    k.stack(o, 4.56, 4.59, 4.84, 6.22, (.74, .59), "#a54b37")
    _mono(k, o, (8.13, 10.08, 1.55, 7.12), 3.23, 2.03, "#755045", roof, "t", ribs=16)
    _garage(o, "front", 1.55, 9.1, 1.74, 1.89, "#593931")
    _mono(k, o, (5.86, 8.12, 7.19, 9.13), 3.42, 2.71, boards, roof, ribs=7)
    k.leaf(o, "back", 9.13, 6.99, 1.03, .17, 2.3, batten, WHITE, 1)
    for side, d, places in (("front", 1.55, (1.48, 6.74)), ("back", 7.19, (1.42, 4.21))):
        for x in places:
            k.pane(o, side, d, x-.63, x+.63, .99, 2.43, WHITE, 2, .67, casing=batten, wide=.153)
            o.box(side, d, x-.84, x+.84, 0, .146, .82, .9, WHITE)
        for x in (.12, 8.01):
            o.box(side, d, x-.083, x+.083, 0, .068, .27, 2.93, batten)
    for side, line in (("left", 0), ("right", 8.13)):
        k.pane(o, side, line, 3.91, 4.83, 3.39, 4.46, WHITE, 2)
        o.box(side, line, 1.54, 7.21, 0, .091, 2.84, 3, batten)
    k.many(o, "left", 0, (3.03, 5.74), 1.05, (1.14,), 1.3, WHITE, transom=.68)
    _mono(k, o, (3.18, 5.31, 0, 1.55), 2.53, 2.99, boards, roof, over=.12, ribs=7)
    for side, line in (("left", 3.18), ("right", 5.31)):
        k.pane(o, side, line, .2, 1.32, .94, 2.27, WHITE, 3, .7, out=.087)
    k.pane(o, "front", 0, 3.37, 4.27, .38, 2.24, WHITE, 2, .72, out=.083)
    k.pane(o, "front", 0, 4.52, 5.11, .96, 2.24, WHITE, 2, .72)
    o.box("front", 0, 3.29, 4.35, 0, .131, .27, .92, batten)
    k.flight(o, "front", 0, 3.15, 4.49, .27, .68, GREY, 2)
    _finish(k, o, 439609751, "Drewniany dom z oszklonym gankiem, ul. Szkolna", [22.9753789, 53.8443904],
            boards, roof, "#89827a", "The 8.1 by 5.6 m main roof runs from 3 to 5.6 m. The garage falls to 2 m.",
            "Red brown horizontal boards, white frames, a glazed porch and a single brick stack on a profiled "
            "brown sheet roof. The rear lean-to and number of windows are estimated.")


def _row(k, o):
    wall, edge, roof = "#c2c1bb", "#813f30", "#807d76"
    # The ridge moves half a metre to the right as the plan narrows.
    for a, b, f, z, peak, low, high in ((.07, 9, 0, 11.04, 5.07, 2.38, 3.42),
                                        (2, 9, 11.04, 20.02, 5.48, 2.44, 3.64)):
        o.body(a, b, f, z, low-.06, color=wall, plinth_m=.27)
        for p, q, y, h in ((a, peak, low, high), (peak, b, high, low)):
            k.sheet(o, "front", f, p, q, (low-.16, y-.053), (low-.16, h-.053), wall, 0, f-z)
            for d in (f, z):
                k.slab(o, p, q, d-.19, d+.19, y-.155, h-.155, edge, "t", .16)
            k.slab(o, p, q, f-.15, z+.15, y-.1, h-.1, roof, "t", .1)
            for j in range(round((z-f)/.55)):
                d = f+.23+.55*j
                k.slab(o, p, q, d, d+.03, y-.015, h-.015, METAL, "t", .042)
        for t in (a, b):
            o.block(t-.091, t+.091, f-.19, z+.19, low-.19, low, edge)
            for d in (f, z):
                o.block(t-.09, t+.09, d-.078, d+.078, .04, low-.08, edge)
    _garage(o, "front", 0, 5.88, 3.45, 2.36)
    k.pane(o, "front", 0, 1.07, 2.91, 1.27, 2.02, WHITE, 3, casing=edge, wide=.13)
    for d in (2.87, 7.14, 14.51, 17.39):
        k.pane(o, "right", 9, d-.66, d+.66, 1.36, 2, WHITE, 3)
    for d in (5, 11.84):
        k.leaf(o, "right", 9, d, 1.14, .03, 2.05, BROWN, edge)
    _garage(o, "back", 20.02, 5.53, 3.1, 2.32, "#65534a")
    _finish(k, o, 439610156, "Długi budynek gospodarczy, ul. Szkolna", [22.9752594, 53.844301],
            wall, roof, "#817e79", "20 m long, the two shallow ridges at 3.4 and 3.6 m.",
            "Grey plaster with red brown edges and a brown garage door to Szkolna. Yard openings inferred.")


def _shed_door(o, side, line, t, width=1.35, high=2.24, color="#736055"):
    """Double leaf with upright joints, straps and a central latch."""
    a, b = t-width/2, t+width/2
    o.box(side, line, a-.08, b+.08, -.02, .081, -.17, high+.094, "#53514d")
    n = 2*round(width/.31)
    for j in range(n):
        o.box(side, line, a+j*width/n, a+(j+.968)*width/n, .068, .105, .055, high, color)
    for x in (a, b-.36):
        for y in (.49, high-.4):
            o.box(side, line, x, x+.36, .1, .126, y, y+.054, IRON)
    o.box(side, line, t-.132, t+.132, .1, .15, .95, 1.03, IRON)
    o.box(side, line, a-.11, b+.11, 0, .3, -.47, .065, "#a29e96")


def _yard(k, o):
    wall, roof = "#c1bdb2", "#888883"
    _mono(k, o, (.36, 5.78, .03, 6.06), 2.48, 3.31, wall, roof, "t", ribs=12)
    _mono(k, o, (.22, 5.22, 6.06, 13.37), 2.39, 3.51, wall, roof, "t", ribs=14)
    # Opposing pitches meet over the deep middle shed.
    _mono(k, o, (5.22, 6.08, 6.06, 13.37), 4.03, 5.68, wall, METAL, "t", .04)
    _mono(k, o, (6.08, 12.13, 6.06, 9.49), 5.68, 3.31, wall, "#85817a", "t", .07, 8)
    _mono(k, o, (6.08, 11, 9.49, 16.36), 5.68, 3.76, wall, "#85817a", "t", .07, 14)
    _mono(k, o, (.04, 6.08, 13.37, 20.28), 3.16, 5.44, wall, "#908980", "t", .07, 14)
    _mono(k, o, (.04, 6.08, 20.28, 22.53), 3.72, 2.57, wall, roof, ribs=10)
    _mono(k, o, (6.08, 15.1, 16.36, 19.29), 5.6, 7.02, wall, "#756c62", ribs=16)
    _mono(k, o, (6.08, 15.1, 19.29, 22.47), 7.02, 3.86, wall, "#756c62", ribs=16)
    # Small transverse gable over the rear projection.
    o.body(8.8, 12.24, 22.47, 24.03, 5.31, color=wall)
    o.block(8.8, 12.24, 20.44, 22.47, 3.65, 5.31, wall)
    o.roof("gable", "perpendicular", (8.8, 12.24, 19.35, 24.03), 5.31, 6.98, .11, color=roof, gable=wall)
    k.stack(o, 5.58, 17.99, 4.45, 7.1, (.71, 1.08), "#916354")
    _shed_door(o, "front", .03, 2.95, 2.14)
    _garage(o, "front", 6.06, 8.72, 3.09, 2.74, "#787873")
    _vent(o, "front", 6.06, 6.87, 4.19)
    _garage(o, "front", 16.36, 13.07, 3.05, 2.78, "#70635b")
    k.pane(o, "front", 16.36, 11.84, 14.29, 3.44, 4.65, WHITE, 4)
    for d in (11.15, 14.51):
        _shed_door(o, "right", 11, d, 1.67)
    for d in (2.13, 4.23):
        k.pane(o, "right", 5.78, d-.68, d+.68, 1.52, 2.37, WHITE, 3)
    for t in (1.8, 4.6):
        _shed_door(o, "back", 22.53, t, 1.96)
    _vent(o, "back", 24.03, 10.49, 4.33, .95)
    _finish(k, o, 440236401, "Zabudowania podwórza, ul. Szkolna", [22.9769678, 53.8455478],
            wall, roof, "#86817a", "15.1 by 24 m. The street end rises from 2.4 to 3.5 m. The inner roof "
            "reaches 5.7 m and the rear cross ridge about 7 m.",
            "Plain plaster and sheet roofing. Doors, vents, rear gable and stack inferred from the outline and scan.")


def _garages(k, o):
    wall, roof = "#b6b5b0", "#747674"
    for rect, a, b, n in (((1.87, 5.41, .02, 7.98), 4.32, 3.77, 14),
                          ((2.18, 7.1, 7.98, 19.46), 4.24, 3.46, 21),
                          ((2.48, 8.28, 19.46, 23.29), 4.21, 3.36, 7)):
        _mono(k, o, rect, a, b, wall, roof, "t", .095, n)
    # The last bay has a short chamfer against the neighbouring yard.
    plan = [(.08, 21.92), (2.49, 21.82), (2.49, 23.29), (1.46, 23.29)]
    _prism(o, plan, -.5, 2.83, wall)
    _prism(o, plan, 2.83, 2.99, roof)
    _garage(o, "front", .02, 3.64, 2.84, 2.51, "#686b69")
    _vent(o, "front", .02, 3.64, 3.1, 1.16)
    for d in (2.03, 5.76):
        _garage(o, "right", 5.41, d, 3, 2.54, "#82796d")
    for d in (9.94, 13.7, 17.37):
        _garage(o, "right", 7.1, d, 2.99, 2.55, "#6f7573")
        _vent(o, "right", 7.1, d, 2.86)
    for d in (2.07, 6.11, 10.03, 13.68, 16.74):
        line = 1.87 if d < 8 else 2.18
        k.pane(o, "left", line, d-.81, d+.81, 2.34, 3.21, "#e0e0d8", 3)
    _shed_door(o, "right", 8.28, 21.29, 1.82)
    _shed_door(o, "back", 23.29, 5.26, 2.35)
    _finish(k, o, 439609673, "Garaże i komórki, ul. Zygmuntowska 2A", [22.9752304, 53.8442794],
            wall, roof, "#83817c", "23.3 m long with three widths and a very shallow fall from 4.3 to 3.4 m.",
            "Flat grey plastered garages. Door spacing and the high yard windows are inferred.")


def _small(k, o, way):
    wall, roof, plinth = "#c4bfb2", "#888984", "#87847c"
    if way == 440236823:
        anchor = [22.9771107, 53.8456552]
        _mono(k, o, (.08, 15.86, 0, 4.12), 2.56, 3.11, wall, roof, ribs=32)
        for j, t in enumerate((1.57, 4.74, 7.92, 11.09, 14.26)):
            _shed_door(o, "front", 0, t, 2.21, 2.14, ("#716456", "#787870", "#6a5144")[j % 3])
            _vent(o, "back", 4.12, t, 1.88)
        for t in (.26, 6.3, 15.6):
            _pipe(o, "front", 0, t, 2.53)
        measured = "15.8 by 4.1 m with a shallow slope from 2.6 to 3 m."
        name = "Rząd komórek za domem, ul. Szkolna"
    else:
        rear = way == 440236914
        anchor = [22.9760639, 53.844894] if rear else [22.9760599, 53.8448911]
        end = 5.89 if rear else 9.23
        _mono(k, o, (.04, 5.23, .07, end), 5.32, 3.93, wall, roof, "t", .068, round(end/.36))
        sides = [(5.23, (1.58, 4.39) if rear else (1.66, 4.61, 7.56))]
        if rear:
            _mono(k, o, (.04, 4.72, end, 14.55), 5.32, 4.06, wall, roof, "t", .07, 22)
            sides.append((4.72, (7.4, 10.24, 13.06)))
        else:
            _garage(o, "front", .07, 2.66, 3.13, 2.44, "#766454")
            k.pane(o, "front", .07, 1.38, 3.89, 2.98, 3.7, WHITE, 4)
        for line, places in sides:
            for t in places:
                _shed_door(o, "right", line, t, 1.93, 2.37, "#77665c" if rear else "#737570")
                k.pane(o, "right", line, t-.7, t+.7, 2.72, 3.42, "#dad8ca", 3)
                o.box("right", line, t-.89, t+.89, 0, .17, 2.54, 2.635, ZINC)
                _vent(o, "right", line, t+1.06, 2.83, .35)
            for t in (places[0]-1.32, places[-1]+1.32):
                _pipe(o, "right", line, t, 3.88)
        measured = f"A 5.2 m wide sheet roof falling from 5.3 to 4 m along a {'14.5' if rear else '9.2'} m range."
        name = ("Tylna" if rear else "Przednia") + " część oficyny, ul. Szkolna"
    _finish(k, o, way, name, anchor, wall, roof, plinth, measured,
            "Plain yard sheds. Plaster, metal sheets, door count, vents and frames are estimates.")


def entries(h):
    import today

    k = tools(h, "Szkolna, Augustów")
    for build in (_brick_house, _eight, _six, _yard, _three, _shop, _wood, _row, _hotel, _garages):
        build(k, today._School(h))
    for way in (440236438, 440236823, 440236914):
        _small(k, today._School(h), way)
    _bath(k, today._School(h))
    return k.E
