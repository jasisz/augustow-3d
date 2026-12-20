"""The foresters' settlement and forest inspectorate on ulica Turystyczna, Augustów.

The anchors are on Turystyczna even for the houses behind the first row.
The August 2024 street survey supplies the fronts. Heights refer to the ground
at the footprint centre so that a sloping plot does not tilt a level roof.
"""
from math import sqrt

from baraki_most import tools
from market import dates as _dates, mellow


VIEW = {
    "name": "Google Street View, ulica Turystyczna, August 2024 (looked at in a browser, visual reference only, not copied)",
    "url": "https://www.google.com/maps", "license": "(c) Google, consulted as reference",
    "date": "2024-08", "status": "Observed",
}
ADDRESSES = {
    "1": (440039689, [23.015933, 53.8567452]),
    "3": (440039672, [23.016373, 53.8565948]),
    "3a": (440039948, [23.0163253, 53.8566112]),
    "5": (440039653, [23.0163312, 53.8566091]),
    "9": (440039682, [23.0169495, 53.8563978]),
    "9a": (440039696, [23.0169587, 53.8563947]),
    "11": (440039874, [23.0171153, 53.8563412]),
    "11A": (440039699, [23.017539, 53.8561964]),
    "13": (440039875, [23.0175162, 53.8562042]),
    "13A": (440039777, [23.0173388, 53.8562648]),
    "15": (440039646, [23.0179102, 53.8560696]),
    "15A": (440039724, [23.0182895, 53.85594]),
    "17": (1085122222, [23.018078, 53.8560123]),
    "19": (244227075, [23.0190394, 53.8556835]),
    "21": (440039701, [23.0197398, 53.855444]),
}
CREAM, WHITE, FRAME = "#f0e2c3", "#eeeae1", "#f7f5ec"
FELT, STONE, BROWN = "#716f6c", "#aaa297", "#624333"


AGES = {
    **dict.fromkeys(("1", "9", "9a", "21"), (1970, 1992, "repeated plan with a projecting centre and corner loggias")),
    **dict.fromkeys(("3", "11A", "15A"), (1970, 1992, "staggered two-storey houses with shallow pitched roofs")),
    **dict.fromkeys(("13", "13A", "17"), (1970, 1992, "low two-storey houses with flat roofs")),
    **dict.fromkeys(("3a", "5", "11", "15"), (1950, 1985, "gabled houses of the foresters' settlement")),
    "19": (1985, 2005, "forest inspectorate with hipped roofs and an arcaded corner"),
}


def dates():
    return _dates({str(way): AGES[n] for n, (way, _) in ADDRESSES.items()})


def _add(k, o, number, name, wall, plinth, roof, measured, look, outline=None):
    way, anchor = ADDRESSES[number]
    start, end, _ = AGES[number]
    k.add(o, way, f"{name}, ul. Turystyczna {number}", anchor,
          outline or [b["rect_m"] for b in o.bodies], dict(wall=wall, plinth=plinth, roof=roof),
          measured, look + " Unseen elevations are drawn plainly.", f"{start} to {end}.", base=0)


def _entry(k, o, line, t, level, width=1.05):
    k.leaf(o, "front", line, t, width, level, level + 2.12, BROWN, FRAME)
    k.flight(o, "front", line, t - width / 2 - .24, t + width / 2 + .24,
             level, .4 + 1.65 * level, n=max(2, round(level / .17)))


def _garage(k, o, line, a, b, low, high):
    o.box("front", line, a - .1, b + .1, 0, .1, low, high + .1, "#c4bcb0")
    o.box("front", line, a, b, .09, .13, low, high, "#695449")
    for i in range(1, 5):
        y = low + (high - low) * i / 5
        o.box("front", line, a, b, .13, .15, y, y + .028, "#493d38")


def _balustrade(k, o, side, line, a, b, y, color, timber):
    if timber:
        k.upright(o, side, line, a, b, y + .09, y + .95, (color, "#56392b"), .15, .055)
        for lift in (.16, .91):
            o.box(side, line, a, b, -.06, 0, y + lift, y + lift + .08, color)
        o.box(side, line, a - .025, b + .025, -.07, .08, y + .95, y + 1.02, color)
    else:
        o.rail(side, line, a, b, 0, y, color, high=.98, step=.17)


def _loggias(k, o, number, w, back, a, b, top, flank, base, rail, finish):
    """Type A. Only the two end bays recede behind the front of the side walls."""
    timber = number == "9a"
    first, upper = (1.78, 4.65) if timber else (1.2, 4.13)
    mid, recess, eave = (a + b) / 2, 2.0, top - .18
    o.body(a, b, 0, back, eave, plinth_m=1.2, color=CREAM)
    o.block(a - .12, b + .12, -.16, .49, eave, top, FELT)
    o.block(-.14, w + .14, .49, back + .14, eave, top, FELT)
    for y in (first, upper):
        k.many(o, "front", 0, (a + 1.43, b - 1.43), 1.73, (y + .83,), 1.44, FRAME, panes=3)
        k.pane(o, "front", 0, mid - .72, mid + .72, y + .1, y + 2.27, FRAME, panes=2)
        left, right = mid - 1.24, mid + 1.24
        o.block(left, right, -1.08, 0, y - .17, y, STONE)
        _balustrade(k, o, "front", -1.02, left + .05, right - .05, y, rail, timber)
        for side, t in (("left", left + .05), ("right", right - .05)):
            _balustrade(k, o, side, t, -1.02, 0, y, rail, timber)
    if timber:
        k.slab(o, mid - 1.41, mid + 1.41, -1.31, .03, top - .76, top - .55, "#544338")
        for t in (mid - 1.19, mid + 1.19):
            o.block(t - .05, t + .05, -1.03, -.93, upper, top - .65, rail)

    for left, right in ((0, a), (b, w)):
        o.body(left, right, recess, back, eave, plinth_m=1.2, color=flank)
        o.block(left, right, .6, recess, -1.5, first - .16, base)
        if timber:
            _garage(k, o, .6, left + .42, right - .42, -.52, first - .29)
        for edge in (left, right - .22):
            o.block(edge, edge + .22, .6, recess, first - .16, eave, flank)
        for y in (first, upper):
            o.block(left, right, .53, recess, y - .16, y, flank, STONE)
            _balustrade(k, o, "front", .64, left + .22, right - .22, y, rail, timber)
            # A door beside the window at the back of each loggia, handed at the centre.
            door = right - .93 if left == 0 else left + .93
            window = door - 1.22 if left == 0 else door + 1.22
            k.pane(o, "front", recess, door - .44, door + .44, y + .1, y + 2.27, FRAME, panes=2)
            k.pane(o, "front", recess, window - .62, window + .62, y + .83, y + 2.27, FRAME, panes=2)
    for side, line in (("left", 0), ("right", w)):
        k.many(o, side, line, (4.38, 8.29), 1.32, (first + .83, upper + .83), 1.44, panes=2)
    k.many(o, "back", back, (1.85, 5.35, w - 5.35, w - 1.85), 1.48, (first + .83, upper + .83), 1.44, panes=2)
    sill = .94 if number == "21" else .36
    k.leaf(o, "back", back, mid, 1.15, sill, sill + 2.16, BROWN, steps=2)
    _add(k, o, number, "Dom z narożnymi loggiami", CREAM, base, FELT,
         f"{w} x {back} m, flat roof at about {top} m above central ground. The middle projects 0.6 m.",
         finish + " On each floor a French door and a small balcony between two windows, with recessed loggias at the corners. "
         "The depth of the recesses, railing details and rear access are estimates.",
         [(0, w, .6, back), (a, b, 0, .6)])


def _slope(k, o, a, b, front, back, y0, y1, wall, roof, plinth, over=.14):
    """Close the wedge above a level body and continue its roof pitch over the edge."""
    low = round(min(y0, y1) - .24, 2)
    o.body(a, b, front, back, low, color=wall, plinth_m=plinth)
    k.sheet(o, "right", a, front, back, (low - .03, y0 - .14), (low - .03, y1 - .14), wall, b - a)
    drop = over * (y1 - y0) / (back - front)
    k.slab(o, a - over, b + over, front - over, back + over, y0 - .15 - drop, y1 - .15 + drop, roof, thick=.15)


def _staggered(k, o, number, plan, heights, detail):
    """Type B. The street roof rises to a step above the narrower rear slope."""
    w, back, left, right, step, joint, tab = plan
    eave, peak, rear, end = heights
    pink = number == "11A"
    wall = "#e3b1a9" if pink else WHITE
    plinth = "#773b38" if number == "3" else "#91877e"
    split = 10.3 if number == "3" else 4.9
    wide, short = ((0, split), (split, right)) if number == "3" else ((split, right), (0, split))
    # Keep one plane across each half, including the two setbacks in the outline.
    rise = eave + step * (peak - eave) / joint
    _slope(k, o, *wide, 0, joint, eave, peak, WHITE, FELT, 1.14, 0)
    _slope(k, o, *short, step, joint, rise, peak, wall, FELT, 1.14, 0)
    _slope(k, o, left, w, joint, back, rear, end, wall, FELT, 1.14, 0)
    tip = rear + (joint - tab) * (rear - end) / (back - joint)
    _slope(k, o, right, w, tab, joint, tip, rear, wall, FELT, 1.14, 0)
    sills = (1.98, 4.98)
    x = sum(wide) / 2
    k.many(o, "front", 0, (x - 3.22, x + 3.22), 1.87, sills, 1.48, panes=3)
    k.many(o, "front", 0, (x,), 1.22, (sills[1],), 1.48, panes=2)
    _entry(k, o, 0, x, .68)
    t = sum(short) / 2
    if pink:
        for y in (1.14, 4.14):
            k.pane(o, "front", step, t - 1.29, t - .23, y + .1, y + 2.32, FRAME, panes=2)
            k.pane(o, "front", step, t + .04, t + 1.39, y + .84, y + 2.32, FRAME, panes=2)
            k.balcony(o, "front", step, t - 1.76, t + 1.76, 1.21, y, BROWN, "#af8977", step=.17)
    else:
        k.many(o, "front", step, (t,), 2.02, sills, 1.48, panes=3)
    for side, line, places in (("left", 0, (3.5, 7.3, 10.65)), ("right", right, (3.5, 7.3, 10.1)),
                               ("left", left, (14.7, 17.65)), ("right", w, (14.7, 17.65))):
        k.many(o, side, line, places, 1.35, sills, 1.48, panes=2)
    k.many(o, "back", back, (left + 2, left + 5.7, w - 5.7, w - 2), 1.54, sills, 1.48, panes=2)
    _add(k, o, number, "Dom z przesuniętymi skrzydłami", WHITE, plinth, FELT,
         f"{w} x {back} m. The street roof rises from {eave} to {peak} m over {joint} m. "
         f"The offset rear roof falls from {rear} to {end} m.",
         detail + " The doors, steps, window spacing and finish of the roof are estimates.")


def _plain(k, o, number, w, back):
    """Type C. Only No. 13 has a short bay standing forward of the long wall."""
    line = .5 if number == "13" else 0
    top = 7.4 if number == "17" else 7.5
    wall = "#e6e2d6"
    o.body(0, w, line, back, top - .18, plinth_m=.84, color=wall)
    o.block(-.11, w + .11, line - .11, back + .11, top - .18, top, FELT)
    if line:
        o.body(0, 4.1, 0, line, top - .18, plinth_m=.84, color=wall)
        o.block(-.11, 4.21, -.11, line - .11, top - .18, top, FELT)
    sills = (1.74, 4.75)
    k.many(o, "front", 0, (2.05 if line else w * .1,), 1.49, sills, 1.47, panes=2)
    k.many(o, "front", line, (5.25 if line else w * .3, w * .7, w * .9), 1.49, sills, 1.47, panes=2)
    _entry(k, o, line, w / 2, .51)
    k.many(o, "front", line, (w / 2,), 1.12, (4.75,), 1.47, panes=2)
    for side, edge in (("left", 0), ("right", w)):
        k.many(o, side, edge, (2.9, 7.45), 1.26, sills, 1.47, panes=2)
    k.many(o, "back", back, (1.75, w * .38, w * .62, w - 1.75), 1.42, sills, 1.47, panes=2)
    _add(k, o, number, "Dom piętrowy z płaskim dachem", wall, "#979188", FELT,
         f"{w} x {back} m with a flat roof at about {top} m." + (" The left 4.1 m projects half a metre." if line else ""),
         "Colours were not noted. The pale walls and simple regular openings on both storeys are estimates.")


def _green(k, o):
    wall, roof = "#9fbc8a", "#666562"
    main = (0, 11.6, .1, 10.1)
    o.body(*main, 4.5, color=wall, plinth_m=.72)
    o.roof("gable", "parallel", main, 4.5, 7.9, .4, color=roof, gable=wall)
    k.many(o, "front", .1, (1.95, 4.82, 9.77), 1.65, (1.52,), 1.57, panes=3)
    _entry(k, o, .1, 7.27, .7)
    k.many(o, "back", 10.1, (2.05, 5.8, 9.55), 1.5, (1.52,), 1.57, panes=2)
    k.many(o, "left", 0, (2.45, 7.75), 1.38, (1.52,), 1.57, panes=2)
    k.many(o, "left", 0, (5.1,), 1.4, (4.94,), 1.45, panes=2)
    k.many(o, "right", 11.6, (2.45,), 1.38, (1.52,), 1.57, panes=2)
    # Leave the fourth side of the deck open to the gable wall.
    o.body(11.6, 15.4, 5.1, 10.1, 3.12, color=wall, plinth_m=.4)
    o.block(11.6, 15.52, 4.98, 10.22, 3.12, 3.3, STONE)
    _garage(k, o, 5.1, 12.12, 14.91, -.12, 2.48)
    for side, line, a, b in (("front", 5.1, 11.6, 15.4), ("right", 15.4, 5.1, 10.1), ("back", 10.1, 11.6, 15.4)):
        o.rail(side, line, a, b, 0, 3.3, "#504d48", step=.2)
    k.pane(o, "right", 11.6, 5.55, 6.58, 3.4, 5.6, FRAME, panes=2)
    _add(k, o, "3a", "Zielony dom z tarasem nad garażem", wall, "#958e81", roof,
         "An 11.6 m gabled house with 4.5 m eaves and a 7.9 m ridge about 5 m from the front. "
         "The 3.8 x 5 m garage on the right reaches 3.3 m.",
         "Green walls and a deck over the garage. The roof colour, door to the deck, railing and other openings are estimates.")


def _long_house(k, o):
    main = (0, 20.3, 1.6, 10)
    roof = "#77746f"
    o.body(*main, 4.05, color=WHITE, plinth_m=.55)
    o.roof("gable", "parallel", main, 4.05, 6.4, .36, color=roof, gable=WHITE)
    k.many(o, "front", 1.6, (1.97, 5.7, 9.45, 16.25, 18.93), 1.62, (1.33,), 1.53, panes=3)
    k.many(o, "left", 0, (3.75, 7.92), 1.27, (1.33,), 1.53, panes=2)
    k.many(o, "back", 10, (2, 5.3, 8.6, 11.9, 15.2, 18.5), 1.37, (1.33,), 1.53, panes=2)
    for side, t in (("left", 0), ("right", 20.3)):
        k.many(o, side, t, (5.8,), 1.16, (4.4,), 1.1, panes=2)
    _slope(k, o, 11.7, 14.6, 0, 1.6, 2.75, 3.68, WHITE, roof, .47)
    _entry(k, o, 0, 13.15, .31)
    for side, t in (("left", 11.7), ("right", 14.6)):
        k.pane(o, side, t, .33, 1.22, 1.18, 2.29, FRAME, panes=2)
    o.body(20.3, 22.9, 4, 10, 2.86, color=WHITE, plinth_m=.42)
    o.block(20.3, 23.02, 3.88, 10.12, 2.86, 3.02, FELT)
    k.many(o, "right", 22.9, (5.53, 8.43), 1.14, (1.17,), 1.08, panes=2)
    _add(k, o, "5", "Biały dom z gankiem", WHITE, "#989085", roof,
         "22.9 x 10 m overall, 4.1 m eaves and a 6.4 m ridge. The porch spans 11.7 to 14.6 m along the front. "
         "The low addition at the right rear is 3 m high.",
         "A long, low white house with an off-centre porch. Its enclosure, openings, roof colour and steps are estimates.")


def _timber(k, o, number):
    boards, edge, tiles = "#944b38", "#713f30", "#39674f"
    if number == "11":
        left, right, back, eave, peak = 1.7, 19, 12.4, 4.1, 8.4
        a, b, line, shoulder, gable = 6.1, 14.8, .55, 6.08, 8.05
        notch = [(left, right, 0, back), (0, left, 0, 8.1)]
        o.body(0, left, 0, 8.1, 3.78, color=boards, pattern="timber", plinth_m=.55)
        o.block(-.15, left, -.15, 8.25, 3.78, 3.95, tiles)
        front = (3.48, 6.78, 14.12, 17.32)
        rear = (6.7, 14.05, 7.45, 11.8, 8.05, 6.12)
    else:
        left, right, back, eave, peak = 0, 14.2, 10.7, 4.05, 8.15
        a, b, line, shoulder, gable = 4.25, 9.95, .65, 5.47, 7.8
        notch = [(0, 5.2, 0, back), (5.2, 9, line, back), (9, right, 0, back), (0, 9.4, back, 11.9)]
        o.body(0, 9.4, back, 11.9, 3.16, color=boards, pattern="timber", plinth_m=.55)
        o.block(-.12, 9.52, back, 12.02, 3.16, 3.33, tiles)
        front = (1.55, 4.04, 10.16, 12.65)
        rear = (5.1, 9.15, 6.35, 9.8, 7.88, 6.56)

    main = (left, right, 0, back)
    o.body(*main, eave, color=boards, pattern="timber", plinth_m=.55)
    o.roof("half_hip", "parallel", main, eave, peak, .36, hip_from=.48,
           color=tiles, gable=boards, pattern="timber")
    k.many(o, "front", 0, front, 1.39, (1.35,), 1.58, FRAME, panes=2, casing=edge, out=.1)
    mid = (a + b) / 2
    _entry(k, o, 0 if number == "11" else line, mid, .52)
    # The pair of attic windows belongs to the cross gable facing the road.
    o.box("front", line, a, b, line - back / 2, 0, eave - .02, shoulder, boards, pattern="timber")
    o.roof("gable", "perpendicular", (a, b, line, back / 2), shoulder, gable, .25,
           color=tiles, gable=boards, pattern="timber", verge_m=(.35, 0))
    k.many(o, "front", line, (mid - 1.02, mid + 1.02), 1.12, (4.84,), 1.29,
           FRAME, panes=2, out=.11, casing=edge)
    fall = .25 * (gable - shoulder) / (mid - a)
    for t0, t1, y0, y1 in ((a - .25, mid, shoulder - fall, gable), (mid, b + .25, gable, shoulder - fall)):
        k.sheet(o, "front", line, t0, t1, (y0 - .17, y0 + .015), (y1 - .17, y1 + .015), edge, .37, .3)
    # The high strip on the rear slope has a much gentler fall than the main roof.
    l, r, d0, d1, y0, y1 = rear
    o.box("back", d1, l, r, d0 - d1, 0, eave, y1, boards, pattern="timber")
    k.sheet(o, "right", l, d0, d1, (y1 - .03, y0), (y1 - .03, y1), boards, r - l)
    k.slab(o, l - .12, r + .12, d0, d1 + .12, y0 - .09, y1 - .12, tiles)
    for side, t in (("left", 0), ("right", right)):
        k.many(o, side, t, (2.36, 6.02), 1.32, (1.35,), 1.58, panes=2)
    for t in (left + 1.65, mid - 1.7, mid + 1.7, right - 1.65):
        k.many(o, "back", 11.9 if number == "15" and t < 9.4 else back, (t,), 1.32, (1.35,), 1.58, panes=2)
    _add(k, o, number, "Drewniany dom ze szczytem od ulicy", boards, "#8d867b", tiles,
         f"{right} x {max(r[3] for r in notch)} m, eaves about {eave:g} m, main ridge about {peak:g} m "
         f"and street gable about {gable:g} m.",
         "Red-brown boards, green tile sheets and two windows in the front gable. The board spacing, clipped roof ends, "
         "rear roof junction and other openings are estimates.", notch)


def _porch(k, o, wall, yellow, base):
    """Recess the ground floor behind two arches sharing the mapped corner pier."""
    o.block(.55, 4.2, .35, 3.75, 3.76, 7.49, wall)
    o.block(.47, 4.2, .29, 3.75, -.55, .47, base, STONE)
    o.box("left", .55, 3.75, 11.5, 0, .065, -.55, .72, base)
    o.block(0, 1.3, 0, 1.4, -.6, 3.77, wall)
    o.block(0, 1.3, 11.5, 13, -.6, 6.94, wall)
    for front, back in ((0, 1.4), (11.5, 13)):
        o.block(-.035, 1.335, front - .035, back + .035, -.65, .71, base)
    for side, line, a, b in (("front", .35, 1.3, 4.2), ("left", .55, 1.4, 3.75)):
        # A segmental arch with a continuous soffit through the thickness of the wall.
        half = (b - a) / 2
        radius = (half * half + .9 ** 2) / 1.8

        def spring(t):
            return 3.56 - radius + sqrt(radius ** 2 - (t - a - half) ** 2)

        for i in range(16):
            x, z = a + (b - a) * i / 16, a + (b - a) * (i + 1) / 16
            y0, y1 = spring(x), spring(z)
            k.sheet(o, side, line, x, z, (y0, 3.77), (y1, 3.77), wall, 0, -.38)
            k.sheet(o, side, line, x, z, (y0, y0 + .14), (y1, y1 + .14), yellow, .045)
    k.flight(o, "front", .35, 1.42, 4.05, .47, 1.18, n=3)
    k.leaf(o, "front", 3.75, 2.73, 1.62, .47, 2.84, BROWN)
    k.pane(o, "front", 3.75, 2.07, 3.39, 1.06, 2.67, FRAME, panes=2, out=.15)


def _corners(o, yellow):
    # Alternate long and short returns. Wrap the band onto both faces at each corner.
    for x, d, sx, sd, high in ((0, 0, 1, 1, 3.76), (0, 13, 1, -1, 6.94),
                               (.55, .35, 1, 1, 7.43), (30.8, .35, -1, 1, 7.43),
                               (30.8, 12.5, -1, -1, 7.43), (3.7, 30.6, 1, -1, 7.43),
                               (13.7, 30.6, -1, -1, 7.43)):
        low = 3.76 if (x, d) == (.55, .35) else .72
        n = round((high - low) / .38)
        for i in range(n):
            length = .92 if i % 2 else .53
            y, top = low + (high - low) * i / n, low + (high - low) * (i + 1) / n
            o.block(*sorted((x - sx * .05, x + sx * length)), *sorted((d, d - sd * .05)), y, top, yellow)
            o.block(*sorted((x, x - sx * .05)), *sorted((d, d + sd * length)), y, top, yellow)


def _forecourt(k, o, roof):
    # The low strip of vegetation begins beyond the porch. Keep the service loop free.
    for i in range(34):
        k.bush(o, 5 + .75 * i, -2.35, .69, 1.35 + .06 * (i % 3), low=-.49)
    # Roofed notice board beside the drive. The contents were not recorded.
    for x in (6.56, 8.64):
        o.block(x - .08, x + .08, -15.1, -14.9, -.58, 2.02, BROWN)
    o.block(6.6, 8.6, -15.06, -14.94, .51, 1.92, BROWN)
    o.block(6.74, 8.46, -15.09, -15.06, .65, 1.8, "#c8bc95")
    o.roof("gable", "parallel", (6.38, 8.82, -15.55, -14.45), 1.97, 2.42, .12, color=roof, gable=BROWN)

    # The mapped drive meets the roadside path at t = -3.8, d = -36.9.
    # Split the entire fence there, including its stonework and cross rails.
    line = -34.4
    tones = ("#8a8077", "#a6907c", "#b2a696", "#786e67", "#968779")
    planks = ("#795039", "#865e43", "#714731")
    for start, end, count in ((-12.9, -6.7, 2), (-.9, 31.5, 11)):
        o.block(start, end, line - .16, line + .16, -.9, .18, "#726d65", STONE)
        for row in range(2):
            n = round((end - start) / .46) + row
            y = -.34 + .25 * row
            for i in range(n):
                a = start + (end - start) * i / n
                b = start + (end - start) * (i + 1) / n
                # Vary the shoulders of the exposed stones in the two courses.
                s = .025 * ((i + row) % 3)
                face = [(a + .01, y + .1), (a + .08 + s, y), (b - .09, y + .01),
                        (b - .01, y + .13), (b - .07 - s, y + .23), (a + .07, y + .22)]
                o.block(a, b, line - .2, line - .15, y, y + .23, tones[(i * 3 + row) % len(tones)])
                o.j.blocks[-1].update(shape="panel", line_m=[[0, line], [1, line]], outline_m=face, reach_m=[.15, .2])
        for i in range(count + 1):
            a = start + (end - start) * i / count
            o.block(a - .095, a + .095, line - .095, line + .095, .18, 1.33, BROWN)
            if i < count:
                b = start + (end - start) * (i + 1) / count
                for y in (.22, 1.13):
                    o.block(a, b, line, line + .07, y, y + .09, BROWN)
                k.slanted(o, "front", line, a + .09, b - .09, .22, 1.22, planks, step=.17, out=.06)


def _inspectorate(k, o):
    wall, yellow, roof, base = "#f4e7c7", "#e7b848", "#52382e", "#8d7e6c"
    for rect in ((.55, 4.2, 3.75, 12.5), (4.2, 30.8, .35, 12.5), (3.7, 13.7, 12.5, 30.6)):
        o.body(*rect, 7.5, color=wall, plinth_m=.72)
    # The coarse 4 m row spacing misses the entire street ridge at d = 6.5.
    # Start the return hip inside that roof so the two slopes meet above the elbow.
    o.roof("hip", "parallel", (.55, 30.8, .35, 12.5), 7.5, 12.4, .64, color=roof)
    o.roof("hip", "perpendicular", (3.7, 13.7, 3.95, 30.6), 7.5, 11.4, .4, color=roof)
    _porch(k, o, wall, yellow, base)
    _corners(o, yellow)
    sills = (1.39, 4.82)
    k.many(o, "front", .35, (2.76,), 1.62, (4.82,), 1.76, FRAME, panes=3)
    k.many(o, "front", .35, (5.92, 9.16, 12.4, 15.64, 18.88, 22.12, 25.36, 28.6), 1.75, sills, 1.76, FRAME, panes=3)
    for side, line, places in (("left", .55, (5.4, 8.0, 10.37)), ("right", 30.8, (2.83, 6.42, 10.01)),
                               ("back", 12.5, (15.8, 18.98, 22.16, 25.34, 28.52)),
                               ("left", 3.7, (14.63, 18.12, 21.61, 25.1, 28.59)),
                               ("right", 13.7, (14.63, 18.12, 21.61, 25.1, 28.59)),
                               ("back", 30.6, (5.89, 8.7, 11.51))):
        k.many(o, side, line, places, 1.52, sills, 1.76, FRAME, panes=2)
    _forecourt(k, o, roof)
    _add(k, o, "19", "Nadleśnictwo Augustów", wall, base, roof,
         "30.8 x 30.6 m overall, 7.5 m eaves. The street wing reaches 12.4 m and the return about 11.4 m.",
         "Two cream storeys in an L under dark brown hipped roofs, yellow zig-zag corner bands and an arched porch. "
         "A hedge, a notice shelter and a fence of slanted boards on fieldstone. The left corner is inferred from the "
         "piers and the approach. Arch profiles, openings, masonry and the positions of the fence and shelter are estimates.",
         [(.55, 30.8, .35, 12.5), (3.7, 13.7, 12.5, 30.6)])


def entries(h):
    import today

    k = tools(h, "ul. Turystyczna, Augustów")
    _loggias(k, today._School(h), "1", 15.7, 10.9, 3.8, 12.1, 7.72, "#edba9c", "#a4543d", "#554844",
             "Cream centre, peach sides and a terracotta plinth.")
    _loggias(k, today._School(h), "9", 15.6, 10.8, 3.7, 12.1, 7.46, "#e69557", "#705247", BROWN,
             "Cream centre, orange sides and brown railings.")
    _loggias(k, today._School(h), "9a", 15.6, 10.8, 3.6, 12, 7.85, "#98b37d", "#635348", "#472e24",
             "Cream centre, green sides, dark brown timber rails and a roof over the upper balcony. "
             "The garages are placed under the loggias. Their thresholds and widths are approximate.")
    _loggias(k, today._School(h), "21", 15.5, 10.8, 3.6, 12, 8.3, CREAM, "#6e6057", BROWN,
             "No. 21 was not seen. Its plan matches Nos. 1, 9 and 9a. The cream finish and all facade details are inferred "
             "from those houses. The ground rises towards the back.")
    _staggered(k, today._School(h), "3", (16.5, 19.7, 1.3, 15.4, 1.2, 12.6, 11.9), (7.7, 9.6, 8.72, 7.65),
               "White walls on a dark red base, with the right end set back.")
    _staggered(k, today._School(h), "11A", (16.2, 19.8, 1, 15.2, 1.3, 12.7, 11.9), (7.65, 9.4, 8.85, 7.65),
               "White and pink walls and brown balconies. Their arrangement in the left recess is estimated.")
    _staggered(k, today._School(h), "15A", (16.2, 19.8, 1, 15.1, 1.5, 12.7, 11.8), (7.8, 9.4, 8.84, 7.8),
               "Colours were not noted. The walls are shown in plain white.")
    _plain(k, today._School(h), "13", 14.9, 10)
    _plain(k, today._School(h), "13A", 12.2, 10)
    _plain(k, today._School(h), "17", 14.7, 10.2)
    _green(k, today._School(h))
    _long_house(k, today._School(h))
    for number in ("11", "15"):
        _timber(k, today._School(h), number)
    _inspectorate(k, today._School(h))

    # These plots are on the north-east sheet, outside the town-centre sheet used by entry().
    gugik = dict(next(s for s in k.E[0]["sources"] if "GUGiK" in s["name"]),
                 name="GUGiK NMPT 0.5 m and NMT 1 m, sheet N-34-83-A-c-3-1",
                 url="https://opendata.geoportal.gov.pl/NumDaneWys/NMPT/82177/82177_1696258_N-34-83-A-c-3-1.asc")
    for e in k.E:
        e["sources"] = [gugik, VIEW]
        e["params"] = mellow(e["params"])
    return k.E
