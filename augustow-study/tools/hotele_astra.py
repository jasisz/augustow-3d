"""Three guest houses in Augustów, seen from Wojciech, Zacisze and Staszica.

All heights share the ground datum of the respective footprint centroid. At
Wojciech the lake side is considerably lower than the entrance courtyard.
"""
from math import hypot

from baraki_most import tools
from market import dates as _dates
from swierkowa import thujas


AGES = {
    "440042668": (1975, 1990, "holiday centre by its plan and massing, probably refaced around 2015–2020"),
    "247406567": (1925, 1955, "timber house with a broken roof and a small gablet over a half-hip"),
    "247156436": (1990, 2010, "guest house with intersecting tiled roofs and a corner terrace"),
}
WHITE, GLASS = "#f4f2eb", "#4a555b"
GREY, WINE, STACK = "#85858a", "#7a3d3d", "#b5523a"
RUST, DARK, BRICK = "#6e3a2a", "#422e28", "#984933"
OIL, SHADE, LIGHT, TIN = "#8a4b2c", "#7a4028", "#9a5a36", "#5d4238"
CREAM, TILE, WOOD = "#f1dfba", "#b4573a", "#714731"


def dates():
    return _dates(AGES)


def _prism(o, plan, low, high, color, top=None):
    ts, ds = zip(*plan)
    o.block(min(ts), max(ts), min(ds), max(ds), low, high, color, top)
    o.j.blocks[-1].update(shape="prism", plan_m=plan)


def _place(o, start, origin, tangent):
    """Turn a wing as a unit, including its joinery. A sloping sheet becomes
    a panel extruded across the wing, a level box a prism on its turned plan.
    """
    c = 1 / hypot(1, tangent)
    s = tangent * c

    def point(t, d):
        return [round(origin[0] + t*c - d*s, 4), round(origin[1] + t*s + d*c, 4)]

    for part in o.j.blocks[start:]:
        a, b, f, r = part["rect_m"]
        kind = part.get("shape", "box")
        if kind in ("bush", "cone"):
            x, z = point((a+b)/2, (f+r)/2)
            part["rect_m"] = [x-(b-a)/2, x+(b-a)/2, z-(r-f)/2, z+(r-f)/2]
            continue
        plan = [point(t, d) for t, d in ((a, f), (b, f), (b, r), (a, r))]
        if kind == "loft":
            along = part.pop("axis") == "t"
            first, last = part.pop("ends_m")
            part.pop("caps")
            width, reach = (b-a, r-f) if along else (r-f, b-a)
            part.update(shape="panel", line_m=[plan[3] if along else plan[0], plan[2] if along else plan[3]],
                        outline_m=[[0, first[2]], [width, last[2]], [width, last[3]], [0, first[3]]],
                        reach_m=[0, reach])
        elif kind == "box":
            part.update(shape="prism", plan_m=plan)
        else:
            plan = part["plan_m"] = [point(*p) for p in part["plan_m"]]
            if kind == "tent":
                part["ridge_m"] = [point(*p) for p in part["ridge_m"]]
        ts, ds = zip(*plan)
        part["rect_m"] = [min(ts), max(ts), min(ds), max(ds)]


def _strip(k, o, side, line, a, b, y, z, color, out, inner, thick=.13):
    """A sheet whose upper face follows the two given levels."""
    k.sheet(o, side, line, a, b, (y-thick, y), (z-thick, z), color, out, inner)


def _gable(k, o, side, start, end, profile, wall, roof, trim, over=.38, verges=(.36, .36), skin=None):
    """Close the gable above the body and carry both slopes out to the verge boards.
    Profile coordinates give the roof surface at the walls and the ridge.
    """
    low = min(y for x, y in profile) - .22
    near, far = verges
    for (a, y), (b, z) in zip(profile, profile[1:]):
        k.sheet(o, side, start, a, b, (low, y-.115), (low, z-.115), wall, 0, start-end)
        if skin:
            o.j.blocks[-1]["pattern"] = skin
        pitch = (z-y)/(b-a)
        if a == profile[0][0]:
            a, y = a-over, y-over*pitch
        if b == profile[-1][0]:
            b, z = b+over, z+over*pitch
        _strip(k, o, side, start, a, b, y, z, roof, near, start-end-far)
        for out, inner, length in ((near+.025, near-.055, near), (start-end-far+.055, start-end-far-.025, far)):
            if length:
                _strip(k, o, side, start, a, b, y, z, trim, out, inner, .22)


def _light(k, o, axis, a, b, p, q, y, slope, frame=DARK, glass=GLASS, panes=2, rows=1):
    """Glazing or a photovoltaic array, with the frame bedded into the roof plane."""
    def piece(lo, hi, left, right, color, lift):
        y0, y1 = y + slope*(lo-a), y + slope*(hi-a)
        rect = (lo, hi, left, right) if axis == "t" else (left, right, lo, hi)
        k.slab(o, *rect, y0+lift-.08, y1+lift-.08, color, axis=axis, thick=.08)

    piece(a, b, p, q, frame, .065)
    for i in range(panes):
        for j in range(rows):
            l, r = p+(q-p)*i/panes, p+(q-p)*(i+1)/panes
            lo, hi = a+(b-a)*j/rows, a+(b-a)*(j+1)/rows
            piece(lo+(.07 if j == 0 else .024), hi-(.07 if j == rows-1 else .024),
                  l+(.07 if i == 0 else .024), r-(.07 if i == panes-1 else .024), glass, .095)


def _gutter(o, side, line, a, b, edge, level, pipes, foot):
    o.box(side, line, a, b, edge-.04, edge+.1, level-.18, level-.035, DARK)
    for x in pipes:
        o.box(side, line, x-.06, x+.06, 0, edge+.04, level-.26, level-.14, DARK)
        o.box(side, line, x-.06, x+.06, .035, .155, foot, level-.2, DARK)


def _entrance(k, o):
    # The low projection in the footprint runs from the link to the inside
    # corner, three metres in front of the upper floors.
    front, steel = -3.13, "#a9afb0"
    o.block(7.14, 29.58, front, .07, .37, 3.32, GREY)
    o.block(7.08, 29.62, front-.13, .04, 3.31, 3.46, DARK)
    o.block(7.14, 29.58, front-.06, .04, -1.6, .56, BRICK)
    o.j.blocks[-1]["pattern"] = "brick"
    o.block(15.1, 29.1, front-.15, front+.13, 3.28, 3.58, RUST)
    for l, r, n in ((16.8, 20.48, 4), (20.66, 23.28, 2), (23.46, 26.65, 3), (26.83, 29.24, 3)):
        k.pane(o, "front", front, l, r, .62, 3.19, RUST, panes=n, transom=.78, out=.15)
    for x in (21.82, 22.12):
        o.box("front", front, x-.025, x+.025, .17, .24, 1.38, 1.96, steel)

    # Continuous bowed fascia. Each soffit board is cut to the same arc.
    def lip(x):
        return -7.18 + .049*(x-22.1)**2

    tones = (RUST, "#824531", "#78402d", "#7f4936")
    for i in range(56):
        a, b = 15.1+.25*i, 15.35+.25*i
        f, g = lip(a), lip(b)
        # A panel has a bottom face, unlike a masonry prism. Hide the
        # straight cut of each board in the curved lip.
        _strip(k, o, "front", -2.94, a, b, 3.99, 3.99, tones[i % 4], -2.94-max(f, g), 0, .43)
        o.j.blocks[-1]["top"] = "#57433a"
        _prism(o, [(a, f-.05), (b, g-.05), (b, g+.2), (a, f+.2)], 3.43, 4.04, RUST)
    for a, b in ((15.04, 15.16), (29.04, 29.16)):
        o.block(a, b, lip(15.1), -2.94, 3.43, 4.04, RUST)
    for x in (17.42, 18.18, 26.12, 26.88):
        z = lip(x)+.64
        o.block(x-.18, x+.18, z-.18, z+.18, -.65, 3.58, "#dfd9cf")
        o.block(x-.042, x+.042, z-.198, z-.17, .34, 3.39, "#ffe9a1")

    # Landing, three risers and the longer approach following the wall.
    floor = "#bcb5ac"
    o.block(20, 25.1, -4.95, -3.05, -.6, .54, floor)
    for j in range(3):
        o.block(20.3, 24.7, -5.97+.34*j, -5.63+.34*j, -.42, .18*(j+1), floor)
    for a, b, y, z in ((9, 15, -.96, .03), (15, 20, .03, .54)):
        k.sheet(o, "front", -3.23, a, b, (-1.6, y), (-1.6, z), floor, 1.72)
        for d in (-4.86, -3.37):
            for lift in (.59, .98):
                _strip(k, o, "front", d, a, b, y+lift, z+lift, steel, .027, -.027, .054)
            for i in range(5 + (b == 20)):
                x, h = a+(b-a)*i/5, y+(z-y)*i/5
                o.block(x-.027, x+.027, d-.027, d+.027, h-.04, h+.96, steel)
    for a, b, depth, count in ((15.3, 19.89, -6.68, 5), (25.5, 27.1, -6.86, 2)):
        o.block(a, b, depth-.59, depth+.57, -.8, .14, "#dcd5c3")
        for i in range(count):
            k.bush(o, a+(i+.5)*(b-a)/count, depth, .43, .97+.06*(i%2), low=-.04)
    for x in (19.92, 25.08):
        k.bush(o, x, -5.94, .31, 2.25, "#41582b", low=-.31)


def _range(k, o):
    # u runs along the court wall, v from that wall to the lake. The last
    # four metres at the west end have a lower, slightly steeper roof.
    first = len(o.j.blocks)
    for a, b, eave, peak, verge in ((.02, 4.12, 8.52, 11.6, (.36, 0)), (4.12, 34, 9.64, 12.32, (.14, 0))):
        o.block(a, b, 0, 10.1, .4, eave-.16, GREY)
        _gable(k, o, "left", a, b, [(0, eave), (5.05, peak), (10.1, eave)],
               GREY, WINE, DARK, over=.46, verges=verge)
    o.block(-.09, 34, -.035, 10.23, -4.05, .48, BRICK)
    o.j.blocks[-1]["pattern"] = "brick"
    # One bevel and one hip close the two roofs where their ridges meet.
    end = [(34, 0), (41.27, 0), (43.83, 6.96), (41.6, 10.1), (34, 10.1)]
    _prism(o, end, -.98, .48, BRICK)
    _prism(o, end, .48, 9.56, GREY)
    _prism(o, [(33.97, -.46), (41.6, -.46), (44.34, 7.04), (41.84, 10.56), (33.97, 10.56)],
           9.395, 12.32, WINE)
    o.j.blocks[-1].update(shape="tent", ridge_m=[(33.97, 5.05), (38.4, 5.05)])
    for y in (4.24, 7.12):
        for x in (2.12, 5.91, 9.36, 12.81, 16.26, 19.71, 23.16, 26.61, 29.37):
            if y == 4.24 and x < 17:
                continue
            half = .9 if x > 29 else 1.34
            k.pane(o, "front", 0, x-half, x+half, y, y+(1.07 if x < 4 and y > 7 else 1.54),
                   DARK, panes=3 if half < 1 else 4)
    k.pane(o, "front", 0, 8.02, 17.59, 4.24, 5.78, DARK, panes=12)
    _gutter(o, "front", 0, -.33, 4.12, .46, 8.24, (3.85,), 3.31)
    _gutter(o, "front", 0, 4.12, 30.32, .46, 9.4, (7.66, 17.93, 24.93), 3.44)
    for x in (6.38, 10.62, 14.19, 17.62, 21.02, 24.52, 28.1):
        _light(k, o, "d", 1.02, 2.4, x-.49, x+.49, 9.64+1.02*2.68/5.05, 2.68/5.05)
    # The low peak by the gutter is separate from the line of stacks above it.
    k.stack(o, 12.65, .42, 9.24, 11.07, (1.18, .72), STACK)
    for x, v in ((5.15, 4.91), (8.75, 3.76), (12.03, 4.78), (15.46, 4.97),
                 (19.04, 4.25), (22.44, 3.2), (25.92, 4.44), (32.48, 4.88)):
        k.stack(o, x, v, 10.43, 13.35 if v > 4 else 12.66, (1.13, .71), STACK)
    for x in (8.47, 15.46, 22.45):
        o.block(x-1.92, x+1.92, 6.1, 10.1, 9.46, 10.25, GREY)
        _gable(k, o, "front", 6.1, 10.1, [(x-1.92, 10.43), (x, 11.53), (x+1.92, 10.43)],
               GREY, WINE, DARK, over=.25, verges=(0, .41))
    _entrance(k, o)
    _place(o, first, (5, 11), .245)


def _east(k, o):
    # The long wall is at right angles to the car-park gable. The grid
    # steps up at 10.4 m, several metres before the corner on the map.
    first = len(o.j.blocks)
    o.block(0, 10, 0, 24.7, -.9, .48, BRICK)
    o.block(0, 10, 0, 10.38, .48, 5.63, GREY)
    _gable(k, o, "front", 0, 10.38, [(0, 5.8), (5, 8.31), (10, 5.8)], GREY, WINE, DARK,
           over=.45, verges=(.47, 0))
    o.box("left", 0, 1.94, 14.15, -.17, .11, -.96, 1.91, BRICK, pattern="brick")
    o.box("left", 0, 1.91, 14.14, -.04, .135, 1.91, 1.97, DARK)
    # Open joints over a continuous dark backing. Cut the panel heads
    # on the pitch, changing direction exactly under the ridge.
    def head(x):
        return 8.16 - .502*abs(x-5)

    for a, b in ((0, 5), (5, 10)):
        k.sheet(o, "front", 0, a, b, (-.55, head(a)), (-.55, head(b)), DARK, .115, -.055)
    for i in range(20):
        a, b = .5*i+.01, .5*i+.49
        k.sheet(o, "front", 0, a, b, (-.52, head(a)), (-.52, head(b)), RUST, .155, .11)
    o.box("left", 0, -.12, 2, -.09, .11, -.6, 5.62, DARK)
    for i in range(4):
        o.box("left", 0, -.11+.53*i, .4+.53*i, .1, .15, -.59, 5.61, RUST)
    k.pane(o, "front", 0, .68, 2.31, 1.05, 2.68, DARK, panes=2, out=.195)
    k.pane(o, "front", 0, 4.18, 5.79, 3.99, 7.15, DARK, panes=2, transom=.55, out=.195)
    for d, w, low, high in ((3.21, 1.0, 2.51, 3.51), (5.27, .61, 2.32, 4.81),
                            (7.17, .61, 2.32, 4.81), (9.08, .96, 2.51, 3.47), (11.54, .69, 2.36, 4.91)):
        k.pane(o, "left", 0, d-w/2, d+w/2, low, high, DARK, panes=2, transom=.59 if w < .7 else 0, out=.11)
    _gutter(o, "left", 0, -.44, 10.38, .45, 5.57, (2.24, 9.99), .12)
    for d in (1.43, 4.02, 6.63, 9.14):
        _light(k, o, "t", 1.03, 2.43, d-.53, d+.53, 5.8+.502*1.03, .502)
    for t, d in ((3.52, 2.95), (3.52, 5.64), (6.88, 3.19)):
        k.stack(o, t, d, 6.66, 8.78, (.77, 1.24), STACK)

    o.block(0, 10, 10.38, 24.7, .48, 9.41, GREY)
    _gable(k, o, "front", 10.38, 24.53, [(0, 9.59), (5, 12.31), (10, 9.87)],
           GREY, WINE, DARK, over=.45, verges=(.45, 0))
    _gutter(o, "left", 0, 9.96, 17.14, .45, 9.34, (13.77,), .13)
    for x in (3.32, 6.68):
        k.stack(o, x, 10.32, 6.98, 12.94, (1.29, .87), STACK)
    for d in (15.08, 19.23):
        k.stack(o, 4.49, d, 11.02, 13.34, (.81, 1.27), STACK)

    o.block(5.78, 12.78, -2.02, -1.67, -.65, 3.08, "#999895")
    for x in (6.35, 7.91, 9.47, 11.03):
        _strip(k, o, "front", -2.02, x, x+.9, .38, 3.04, "#ffdb54", .036, -.015, .24)
    _place(o, first, (32.83, 1.09), -.1115)


def _hotel(k, o):
    # Keep the mapped polygon as the foundation. The rectangular core
    # inside the skew walls gives the distant city its main eave height.
    o.body(8.5, 31, 17.8, 21.9, 9.36, color=GREY)
    _range(k, o)
    _east(k, o)
    # Local ground at the isolated west roof is 1.15 m below the courtyard.
    o.block(-.13, 12.95, -.12, 8.58, -2.05, -.68, BRICK)
    o.block(.04, 12.77, .05, 8.44, -.68, 3.91, GREY)
    _gable(k, o, "left", .04, 12.77, [(.05, 4.08), (4.25, 7.85), (8.44, 4.08)],
           GREY, WINE, DARK, over=.37)
    o.block(5.22, 12.74, 8.36, 13.02, -2.05, 3.91, GREY)
    _gable(k, o, "front", 6.08, 13.12, [(5.22, 4.09), (9.24, 6.18), (12.74, 4.09)],
           GREY, WINE, DARK, over=.02, verges=(0, 0))
    k.add(o, 440042668, "Hotel Wojciech, ul. Wojciech 8", [23.0745155, 53.8648474], [],
          dict(wall=GREY, plinth=BRICK, roof=WINE, frame=DARK, base=BRICK, sheet=BRICK, glass=GLASS),
          "45.9 by 30.7 m overall. The 42 m range climbs diagonally across the plan, with a level ridge at "
          "12.3 m above central ground and a lower west end. The car-park wing rises from 5.8 to 8.3 m. "
          "The west wing reaches about 8.9 m above its own ground, which lies 1.15 m lower.",
          "Three grey storeys over brick, dark frames, wine-red tiles and broad capped brick stacks. "
          "A curved boarded canopy shelters the glazed entrance beside the panelled wing. The west wing, "
          "the three lake gables and unseen sides are plain. The step in the roof, stack positions, "
          "glazing divisions, ramp, wall, lighting and planting are approximate.",
          "a holiday centre of about 1975–1990, probably refaced around 2015–2020.", base=-.78)


def _boarding(o, side, line, left, right, low, high):
    colors = (OIL, "#854529", SHADE, OIL, "#8e5030", OIL, LIGHT, OIL, "#904f30", SHADE, "#824326")
    n = round((high-low)/.178)
    for i in range(n):
        y, z = low+(high-low)*i/n, low+(high-low)*(i+1)/n
        o.box(side, line, left, right, -.01, .043+.004*(i%3), y, z-.012, colors[i % len(colors)])


def _krakow(k, o):
    # Each pitch is cut away at the transverse wing. At the top the front
    # edge of the sheet runs back along the hip to the foot of the gablet.
    edge, rib = "#59352a", "#735447"
    profile = [(0, 3.36), (.55, 3.51), (1.01, 4.15), (3.25, 6.6), (4.59, 7.83),
               (5.21, 8.43), (5.81, 7.83), (7.02, 6.6), (8.35, 5.19), (9.3, 3.91)]
    for (a, y), (b, z) in zip(profile, profile[1:]):
        upper = min(y, z) >= 6.6
        spans = ((0, 3.12), (7.82, 10.6)) if a < 1 else ((1.08 if upper else 0, 10.6),)
        for front, back in spans:
            k.sheet(o, "front", 0, a, b, (3.13, y-.11), (3.13, z-.11), OIL, -front, -back)
            o.j.blocks[-1]["pattern"] = "timber"
        if upper:
            # Close the trapezoid under the hip, leaving only the tip recessed.
            o.block(a, b, 0, 1.09, 3.14, 6.48, OIL)
        pitch = (z-y)/(b-a)
        if a == 0:
            a, y = -.29, y-.29*pitch
        if b == 9.3:
            b, z = 9.59, z+.29*pitch
        # The verge follows only the edges that are actually gabled.
        tip = min(y, z) >= 7.83
        if not upper or tip:
            out = -.78 if tip else .45
            _strip(k, o, "front", 0, a, b, y, z, edge, out+.025, out-.052, .225)
        _strip(k, o, "back", 10.6, a, b, y, z, edge, .365, .29, .225)
        if upper:
            _strip(k, o, "front", 0, a, b, y, z, TIN, -.78 if tip else .45, -10.94)
            if not tip:
                for end, level in zip(o.j.blocks[-1]["ends_m"], (y, z)):
                    end[0] = -.45 if level == 6.6 else 1.08
        else:
            for d0, d1 in ((-.45, 3.12), (7.82, 10.94)):
                _strip(k, o, "front", 0, a, b, y, z, TIN, -d0, -d1)
        for i in range(25):
            d = -.22+.45*i
            if (not upper and 3.12 < d < 7.82) or (upper and d < 1.1):
                continue
            _strip(k, o, "front", d, a, b, y+.027, z+.027, rib, .016, -.016, .043)

    # Truncated hip. Narrow the raised seams with the sheet at the top.
    k.slab(o, 3.25, 7.02, -.45, 1.08, 6.46, 7.69, TIN, thick=.14)
    o.j.blocks[-1]["ends_m"][1][:2] = [4.59, 5.81]
    o.block(3.24, 7.03, -.48, -.405, 6.39, 6.6, edge)
    for i in range(-4, 5):
        x = 5.18+.36*i
        end = min(1.08, -.45+1.53*((x-3.28)/1.34 if i < 0 else (6.99-x)/1.21))
        k.slab(o, x-.017, x+.017, -.45, end, 6.585, 6.585+(end+.45)*1.23/1.53, rib, thick=.044)
    # The tiny gable has a boarded face set back from the hem of its roof.
    for a, b, y, z in ((4.59, 5.21, 7.83, 8.43), (5.21, 5.81, 8.43, 7.83)):
        k.sheet(o, "front", 1.08, a, b, (7.64, y-.12), (7.64, z-.12), LIGHT, .045, -.06)
        o.j.blocks[-1]["pattern"] = "timber"
    # Skirt above the unbroken row of ground-floor boards.
    k.slab(o, -.17, 9.47, -.75, .02, 3.29, 3.79, TIN, thick=.12)
    o.j.blocks[-1]["ends_m"][1][:2] = [1, 9.13]
    for i in range(18):
        x = 1.07+.46*i
        k.slab(o, x-.018, x+.018, -.75, .02, 3.4, 3.9, rib, thick=.04)
    o.block(-.18, 9.48, -.78, -.71, 3.22, 3.41, edge)


def _hip_seams(k, o):
    # Stop the ribs on all four faces at the hips. The ridge runs from
    # t = 3.35 to 6.95, with 2.35 m of horizontal run on either side.
    pitch, rib = 1.85/2.35, "#735447"
    low = 6.57-.39*pitch+.027
    for i in range(-5, 6):
        x = i*.45
        top = 8.447-abs(x)*pitch
        _strip(k, o, "front", 5.47+x, .61, 3.35-abs(x), low, top, rib, .016, -.016, .043)
        _strip(k, o, "front", 5.47+x, 6.95+abs(x), 9.69, top, low, rib, .016, -.016, .043)
    for i in range(-9, 10):
        x = 5.15+i*.45
        cut = max(0, 3.35-x, x-6.95)
        top = 8.447-cut*pitch
        _strip(k, o, "left", x, 2.73, 5.47-cut, low, top, rib, .016, -.016, .043)
        _strip(k, o, "left", x, 5.47+cut, 8.21, top, low, rib, .016, -.016, .043)


def _reed_fence(o):
    d, pink = -4.95, "#c28288"
    o.block(-.16, 10.78, d-.125, d+.125, -.52, .43, "#aaa599")
    for x in (-2.21, -.16, 2.03, 4.21, 6.4, 8.59, 10.78):
        o.block(x-.06, x+.06, d-.06, d+.06, -.46, 1.74, pink)
    for y in (.31, 1.56):
        o.block(-2.2, -.15, d-.035, d+.035, y, y+.069, pink)
    for i in range(13):
        x = -2.13+i*.155
        o.block(x, x+.036, d-.02, d+.02, .26, 1.67, pink)
    # Wires show through the thin gaps in the reed screen.
    for y in (.47, .65, .83, 1.01, 1.19, 1.37, 1.55):
        o.block(-.16, 10.78, d+.015, d+.035, y, y+.019, "#80797a")
    reeds = ("#906a47", "#a78158", "#80583d", "#927050", "#ba9663")
    for i in range(134):
        x = -.16+10.94*i/134
        o.block(x, x+.068, d-.028, d+.022, .42, 1.64+.023*(i%3), reeds[(i*3+i//9)%5])
        if i % 2 == 0:
            o.block(x, x+.015, d+.022, d+.041, .43, 1.56, "#80797a")
    o.j.blocks += thujas((1.12, 3.14, 5.51), -3.76, 3.07)
    o.block(7.43, 7.67, -3.17, -2.93, -.51, 2.55, "#674b33")
    o.block(5.89, 9.21, -4.71, -1.39, 1.29, 5.1, "#60803a", "#789346", shape="bush")


def _zacisze(k, o):
    o.body(0, 9.3, 0, 10.6, 3.19, color=OIL, pattern="timber", plinth_m=.35)
    _krakow(k, o)
    _boarding(o, "front", 0, 0, 9.3, .35, 3.38)
    # Taper the ends of the attic courses to the two different pitches.
    def edges(h):
        left = .55+(h-3.39)*.46/.64 if h < 4.03 else 1.01+(h-4.03)*2.24/2.45
        right = 9.3-max(0, h-3.79)*.95/1.28 if h < 5.07 else 8.35-(h-5.07)*1.33/1.41
        return [left, right, -.045, .01]

    for i in range(18):
        y = 3.34+.175*i
        lo, hi = edges(y), edges(y+.164)
        o.block(*lo[:2], -.045, .01, y, y+.164, (OIL, SHADE, OIL, "#87492e", LIGHT, OIL, "#81402b")[i%7])
        o.j.blocks[-1].update(shape="loft", axis="y", ends_m=[lo, hi], caps=[True, True])
    k.pane(o, "front", 0, 4.72, 5.72, 4.45, 5.85, WHITE, panes=2, out=.103)
    o.box("front", 0, 4.52, 5.92, .03, .19, 4.29, 4.38, WHITE)
    o.box("front", 0, 3.71, 4.0, .025, .14, 5.7, 6.28, "#382b26")
    for y in (5.78, 5.89, 6, 6.11, 6.22):
        o.box("front", 0, 3.72, 3.99, .138, .163, y, y+.024, TIN)

    # The cross roof is continuous, including the part hidden by trees.
    cross = (1, 9.3, 3.12, 7.82)
    o.body(*cross, 6.57, color=OIL, pattern="timber", plinth_m=.35)
    o.roof("hip", "parallel", cross, 6.57, 8.42, .39, color=TIN)
    _hip_seams(k, o)
    _boarding(o, "left", 1, 3.12, 7.82, 3.49, 6.54)
    k.many(o, "left", 1, (4.49, 6.45), 1.15, (4.21,), 1.49, WHITE, panes=2, out=.095)
    k.stack(o, 5.27, 5.44, 7.41, 9.33, (.68, .68), "#54372c")
    # Low lean-to and a small independent hood over the white door.
    o.block(-.23, .02, 3.12, 7.82, -.65, 3.06, OIL)
    o.j.blocks[-1]["pattern"] = "timber"
    _boarding(o, "left", -.23, 3.12, 7.82, .29, 3.06)
    k.sheet(o, "front", 3.12, -.23, 1, (3.02, 3.11), (3.02, 3.51), OIL, 0, -4.7)
    k.slab(o, -.46, 1.05, 3.12, 7.82, 3.025, 3.52, TIN, axis="t")
    k.leaf(o, "left", -.23, 4.28, .99, .24, 2.47, WHITE, "#e1dbce", steps=1)
    k.slab(o, -1.25, -.19, 3.52, 5.04, 2.59, 2.91, TIN, axis="t", thick=.09)
    k.pane(o, "left", -.23, 5.59, 7.12, 1.04, 2.43, WHITE, panes=4, transom=.32, out=.104)
    o.box("left", -.23, 5.59, 7.12, .128, .154, 1.94, 1.995, WHITE)
    o.box("left", -.23, 6.306, 6.404, .128, .16, 1.04, 2.43, WHITE)
    _reed_fence(o)
    k.add(o, 247406567, "Drewniany dom z dachem krakowskim, ul. Zacisze 7", [22.9926922, 53.8490676],
          [(0, 9.3, 0, 10.6)], dict(wall=OIL, roof=TIN, plinth="#9b9186"),
          "9.3 by 10.6 m. The ridge reaches 8.4 m above the middle of the house. The cross wing "
          "rises almost as high and extends across the roof between depths of about 3 and 8 m.",
          "Oiled horizontal boards, a blind lower gable and a single white attic window over a sheet skirt. "
          "A short hip below a triangular gablet. The west porch has a white door and two six-pane leaves. "
          "The roof breaks, gablet, porch depth, reed fence and planting are estimates. Trees hid the right "
          "side. It and the unseen back are plain.", "about 1925–1955 by the timberwork and roof.", base=0)


def _blind(k, o, line, x, low, flowers):
    a, b, top = x-.82, x+.82, low+1.54
    k.pane(o, "front", line, a, b, low, top, WHITE, panes=2, out=.104)
    o.box("front", line, a-.13, b+.13, 0, .215, top+.04, top+.21, WHITE)
    o.box("front", line, a-.015, b+.015, .128, .166, low+.77, top+.05, "#c8c8be")
    for j in range(10):
        y = top-.76+.082*j
        o.box("front", line, a-.02, b+.02, .16, .183, y, y+.073, WHITE)
    o.box("front", line, a-.145, b+.145, .01, .22, low-.14, low-.075, WHITE)
    if flowers:
        o.box("front", line, a, b, .063, .362, low-.18, low+.035, "#965038")
        for j in range(9):
            t = a+.109+.178*j
            k.bush(o, t, line-.21, .134, low+.206, "#47662d", low=low-.07)
            k.bush(o, t, line-.288, .091, low+.29+.042*(j%3),
                   ("#c63830", "#aa2821", "#eb4831")[j%3], low=low+.07)


def _terrace(k, o):
    # A flat patch at 3.4 m, then a short hip above the set-back storey.
    o.body(.15, 6.87, .04, 4.1, 3.18, color=CREAM, plinth_m=.37)
    o.block(.035, 6.99, -.09, 4.1, 3.17, 3.4, WHITE, "#b8ab99")
    o.rail("front", .055, .18, 6.84, 0, 3.4, WOOD, high=.96, step=.18)
    for side, x in (("left", .18), ("right", 6.84)):
        o.rail(side, x, .055, 4.1, 0, 3.4, WOOD, high=.96, step=.18)
    o.body(.15, 6.87, 4.1, 14.12, 4.73, color=CREAM, plinth_m=.37)
    _prism(o, [(-.28, 3.29), (7.51, 3.29), (7.51, 14.58), (-.28, 14.58)], 4.55, 7.94, TILE)
    o.j.blocks[-1].update(shape="tent", ridge_m=[(3.84, 6.26), (3.84, 11.32)])


def _porch(k, o):
    # A shallower continuation of the main roof covers the steps.
    k.slab(o, 17.44, 22.55, 3.34, 5.67, 2.98, 4.39, TILE, thick=.14)
    o.j.blocks[-1]["ends_m"][0][1] = 21.82
    _strip(k, o, "left", 17.44, 3.34, 5.67, 3.12, 4.53, WOOD, .045, -.06, .219)
    o.block(17.49, 21.79, 3.54, 3.76, 2.84, 3.115, WOOD)
    o.block(17.85, 18.095, 3.525, 3.77, -.43, 2.91, WOOD)
    o.block(17.855, 18.09, 3.73, 5.67, 2.84, 3.076, WOOD)
    _strip(k, o, "front", 3.74, 18.04, 18.99, 2.17, 3.04, WOOD, .175, 0, .207)
    _strip(k, o, "left", 18.065, 3.73, 4.68, 2.17, 3.04, WOOD, .18, 0, .207)
    k.leaf(o, "front", 5.65, 19.85, 1.16, .4, 2.69, "#70412a", "#583724")
    o.block(18.23, 21.42, 4.07, 5.65, -.49, .4, "#b8a693")
    o.block(18.15, 21.5, 3.71, 4.07, -.5, .2, "#c2b4a2")


def _dish(k, o):
    # The mounting foot sinks into the pitch. The edge of the bowl stands
    # clear of the tiles even at the bottom of the oval.
    metal = "#c5c6c3"
    o.block(16.39, 16.49, 7.8, 7.9, 6.09, 7.36, "#62615f")
    o.block(16.39, 16.49, 7.49, 7.89, 7.22, 7.31, "#62615f")
    o.block(16.03, 16.85, 7.41, 7.54, 6.83, 7.71, metal)
    o.j.blocks[-1].update(shape="panel", line_m=[[16.44, 7.54], [17.44, 7.54]],
                          reach_m=[0, .13], outline_m=k.disc(0, 7.27, .41, .44))
    _strip(k, o, "right", 16.42, 6.92, 7.46, 7.15, 6.93, "#676660", .04, 0, .05)
    o.block(16.38, 16.5, 6.87, 7.02, 7.09, 7.23, "#777772")


def _pales(k, o):
    line = -5.22
    for i in range(14):
        x = -.3+2.35*i
        o.block(x-.099, x+.099, line-.099, line+.099, -.41, 1.54, "#613b2b")
        if i == 13:
            break
        for j in range(5):
            a = x+.096+.432*j
            o.block(a, a+.423, line-.11, line+.11, -.46, .32, "#9d4432")
        o.block(x+.097, x+2.253, line-.12, line+.12, .315, .375, "#a94c37")
        for y in (.5, 1.22):
            o.block(x, x+2.35, line, line+.064, y, y+.08, WOOD)
        for j in range(13):
            a = x+.121+.165*j
            o.block(a, a+.124, line-.051, line, .392, 1.436, ("#744932", "#815135", WOOD)[j%3])
    # The lawn falls below the house datum along the fence.
    hedge = len(o.j.blocks)
    k.hedge(o, 15.18, 30.44, -4.25, 3.15)
    k.hedge(o, 15.58, 30.04, -3.88, 2.92)
    for cone in o.j.blocks[hedge:]:
        if cone["from_m"] == 0:
            cone["from_m"] = -.42


def _zeglarska(k, o):
    _terrace(k, o)
    o.body(6.87, 21.75, 5.65, 14.12, 4.33, color=CREAM, plinth_m=.37)
    _gable(k, o, "left", 4.73, 22.93, [(5.65, 4.51), (10.13, 8.67), (14.12, 4.96)],
           CREAM, TILE, WOOD, over=0, verges=(0, 0))
    k.slab(o, 6.58, 17.44, 4.44, 5.65, 3.246, 4.37, TILE, thick=.14)
    k.slab(o, 4.73, 21.75, 14.12, 15.02, 4.82, 3.983, TILE, thick=.14)
    _prism(o, [(2.81, 8.09), (4.76, 8.09), (4.76, 12.17), (2.81, 12.17)], 6.78, 8.67, TILE)
    o.j.blocks[-1].update(shape="tent", ridge_m=[(4.7, 10.13), (4.76, 10.13)])
    # Hip at the junction with the street gable. The two shorter ridges
    # on the rear slope are visible only in the height grid.
    _prism(o, [(22.89, 6.14), (26.57, 6.14), (26.57, 14.12), (22.89, 14.12)], 4.96, 8.67, TILE)
    o.j.blocks[-1].update(shape="tent", ridge_m=[(22.89, 10.13), (23.66, 10.13)])
    for x in (6.28, 12.64):
        o.block(x-2, x+2, 10.52, 14.12, 4.47, 5.94, CREAM)
        _gable(k, o, "front", 10.52, 14.12, [(x-2, 6.1), (x, 8.13), (x+2, 6.1)],
               CREAM, TILE, WOOD, over=.28, verges=(0, .46))
    for x in (8.76, 12.25, 15.73):
        _blind(k, o, 5.65, x, 1.27, True)
    for x in (10.61, 14.03):
        _light(k, o, "d", 6.77, 7.94, x-.54, x+.54, 5.55, 4.16/4.48, "#ece5db")
    _porch(k, o)
    for x in (8.53, 23.63):
        k.stack(o, x, 9.91, 7.54, 9.59, (.83, .67), "#a45840")
    _dish(k, o)

    o.body(21.75, 28.74, 4.1, 14.12, 3.66, color=WHITE, pattern="timber", plinth_m=.37)
    o.block(21.75, 22.93, 5.65, 14.12, 3.58, 4.34, CREAM)
    _gable(k, o, "front", 4.1, 14.12, [(21.75, 3.83), (25.25, 7.49), (28.74, 3.83)],
           WHITE, TILE, WOOD, over=.42, verges=(.5, .44), skin="timber")
    _blind(k, o, 4.1, 25.25, 4.47, False)
    for side, line in (("front", 4.1), ("back", 14.12)):
        o.box(side, line, 21.75, 28.74, 0, .057, 3.42, 3.704, WHITE, pattern="timber")
    _light(k, o, "t", 25.74, 28.42, 4.16, 6.62, 7.49-.49*3.66/3.49, -3.66/3.49,
           "#99a2aa", "#213754", panes=3, rows=3)
    o.body(28.74, 30.39, 7.27, 11.32, 5.11, color=CREAM, plinth_m=.37)
    o.block(26.87, 28.74, 7.27, 11.32, 3.58, 5.11, CREAM)
    _gable(k, o, "left", 25.26, 30.39, [(7.27, 5.71), (9.17, 7.52), (11.32, 5.29)],
           CREAM, TILE, WOOD, over=.36, verges=(0, .35))
    _pales(k, o)
    k.add(o, 247156436, "Dom gościnny z tarasem, ul. Żeglarska 18", [22.9705472, 53.8541548],
          [b["rect_m"] for b in o.bodies], dict(wall=CREAM, plinth="#9a9080", roof=TILE),
          "30.4 by 14.2 m. The long ridge parallel to Staszica reaches about 8.6 m, the street gable 7.5 m "
          "and the left hip 7.9 m. The terrace is about 3.4 m high.",
          "Cream render, orange-red tiles, three half-drawn roller blinds over flower boxes and a braced post "
          "at the porch. White horizontal siding on the gable, with panels on its right slope. "
          "The divisions of the glazing and solar array, terrace rails, dish position and fence are approximate. "
          "The rear roof follows the grid. Unseen walls are plain.", "about 1990–2010 by its form.", base=0)


def entries(h):
    import today

    k = tools(h, "Augustów")
    _hotel(k, today._School(h))
    _zacisze(k, today._School(h))
    _zeglarska(k, today._School(h))
    hotel, timber, guest = k.E

    def sheet(e, code, number):
        return dict(e["sources"][0], name=f"GUGiK NMPT 0.5 m and NMT 1 m, sheet {code}",
                    url=f"https://opendata.geoportal.gov.pl/NumDaneWys/NMPT/82177/82177_{number}_{code}.asc")

    def view(name, date):
        return dict(name=name+" (visual reference only)", date=date, url="https://www.google.com/maps",
                    license="All rights reserved, consulted as reference", status="Observed")

    # Retain the OSM credits and the actual height sheets. The hotel date
    # refers to the court photograph. The satellite view is undated.
    hotel["sources"] = [sheet(hotel, "N-34-83-A-c-4-1", 1696262),
                        view("Hotel Wojciech map page, entrance court photograph of February 2021 "
                             "and undated satellite view", "2021-02"), hotel["sources"][-1]]
    timber["sources"] = [timber["sources"][0], view("Google Street View, Zacisze, August 2024", "2024-08"),
                         timber["sources"][-1]]
    guest["sources"] = [guest["sources"][0], sheet(guest, "N-34-82-B-d-4-2", 1696250),
                        sheet(guest, "N-34-82-B-d-4-3", 1696251),
                        view("Google Street View, Staszica, August 2024", "2024-08"), guest["sources"][-1]]
    return k.E

