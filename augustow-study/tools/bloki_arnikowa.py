"""The five-storey blocks around the courts off Arnikowa, Augustów.

All four frames look in from Arnikowa. The surface grid is levelled to the
ground at each footprint centre, including the block addressed on Miodowa.
"""
from baraki_most import tools
from market import dates as _dates, mellow


WHITE, CLINKER, GRAPHITE, FRAME = "#eceae6", "#8f8a85", "#4a4e55", "#3a3d42"
GLASS, ROOF, STONE, METAL = "#758995", "#44474e", "#aaa6a0", "#969ba0"
END, JOINT, SHADOW = "#615b58", "#635f5d", "#373e46"
FLOORS = (.9, 3.7, 6.5, 9.3, 12.1)
TOP = FLOORS[-1]
VIEWS = [
    dict(name=f"Google Street View, ulica Arnikowa, {month} (looked at in a browser, visual reference only, not copied)",
         url="https://www.google.com/maps", license="(c) Google, consulted as reference", date=date, status="Observed")
    for date, month in (("2024-09", "September 2024"), ("2023-10", "October 2023"))
]
# Several of the local elevation tiles meet in the court between 10B and 10C.
SW, SE, NW, NE = ("N-34-82-" + s for s in ("D-b-2-1", "D-b-2-2", "B-d-4-3", "B-d-4-4"))
PLOTS = {
    "Arnikowa 10B": (1085184726, [22.9698139, 53.8333942], 0, (NW, NE, SW, SE)),
    "Arnikowa 10C": (1262141064, [22.9702425, 53.8330288], -.9, (SW, SE)),
    "Arnikowa 10D": (1262141065, [22.9699511, 53.8332769], -.93, (NW, SW, SE)),
    "Miodowa 17": (1388777912, [22.9702092, 53.8330568], 0, (SW,)),
}


def dates():
    return _dates({str(way): (2019, 2023, "matching five-storey blocks with graphite parapets and recessed top floors")
                   for way, *_ in PLOTS.values()})


def _add(k, o, address, measured, seen):
    way, anchor, turn, sheets = PLOTS[address]
    colors = dict(wall=WHITE, roof=ROOF, frame=FRAME, trim=FRAME, glass=GLASS, plinth="#99938d", sheet=WHITE)
    k.add(o, way, f"Blok mieszkalny, ul. {address}", anchor, [b["rect_m"] for b in o.bodies], colors,
          measured, seen + " Door positions, pane divisions, planting and flue sizes are estimates.",
          "2019 to 2023.", base=0, frame_turn_deg=turn)
    e = k.E[-1]
    terrain = next(s for s in e["sources"] if "GUGiK" in s["name"])
    e["sources"] = [dict(terrain, name="GUGiK NMPT 0.5 m and NMT 1 m, " + ", ".join(sheets),
                         url="https://www.geoportal.gov.pl/pl/dane/numeryczny-model-pokrycia-terenu-nmpt/"), *VIEWS]
    e["params"] = mellow(e["params"])


def _body(o, *rect):
    o.body(*rect, TOP, plinth_m=.76, color=WHITE)


def _upper(o, rect, eave, peak, axis):
    """The fifth storey steps in from the terrace edge. Let the two hips meet above the elbow."""
    o.block(*rect, TOP, eave, GRAPHITE)
    o.roof("hip", axis, rect, eave, peak, .18, color=ROOF)


def _flues(o, places):
    """Short pale flues with a shadow under the cap, at the high returns near the ridges."""
    for i, (t, d, high, *size) in enumerate(places):
        a, b = size or ((.46, .33) if i % 3 == 0 else (.28, .36))
        o.block(t - a, t + a, d - b, d + b, 14.65, high - .14, "#d7d6cf" if i % 2 else "#c2c3c0")
        o.block(t - a + .04, t + a - .04, d - b + .04, d + b - .04, high - .14, high - .07, FRAME)
        o.block(t - a - .05, t + a + .05, d - b - .05, d + b + .05, high - .07, high, METAL)


def _slab(k, o, side, line, a, b, depth, y, color=WHITE, thick=.19):
    """Include the soffit of each projecting floor."""
    sign = -1 if side in ("left", "front") else 1
    span = sorted((line, line + sign * depth))
    rect = (a, b, *span) if side in ("front", "back") else (*span, a, b)
    k.slab(o, *rect, y - thick, y - thick, color, thick=thick)


def _eaves(k, o, a, b, front, back, high):
    """Thin fascia with a closed underside where the roof continues over the terrace."""
    k.slab(o, a, b, front, back, high - .14, high - .14, ROOF, thick=.14)


def _guard(o, side, line, a, b, depth, y, color, ends=(True, True)):
    """Panel fronts with a capped rail and solid returns against the wall."""
    o.box(side, line, a, b, depth - .1, depth, y, y + 1.01, color)
    o.box(side, line, a - .01, b + .01, depth - .12, depth + .02, y + 1.01, y + 1.07, FRAME, METAL)
    for enabled, edge in zip(ends, (a, b - .09)):
        if enabled:
            o.box(side, line, edge, edge + .09, 0, depth - .1, y, y + 1.07, color, FRAME)
    if color == GRAPHITE:
        count = round((b - a) / 1.55)
        for i in range(1, count):
            x = a + (b - a) * i / count
            o.box(side, line, x - .017, x + .017, depth - .01, depth + .017, y, y + 1.01, SHADOW)


def _pane(k, o, side, line, at, width, y, sill=.12, panes=2, out=.065):
    k.pane(o, side, line, at - width / 2, at + width / 2, y + sill, y + 2.04,
           FRAME, panes=panes, out=out, glass=GLASS)


def _joints(o, side, line, a, b, depth, high):
    # The lower courses use the recipe's wall paint. Above the terrace the
    # substrate is a separate solid, so lay the last courses directly on it.
    for i in range(3, int((high - .04) / .3) + 1):
        y = round(.3 * i, 2)
        if y < TOP:
            o.field(side, a, b, y, y + .021, JOINT, lift=depth + .009)
        else:
            o.box(side, line, a, b, depth - .01, depth + .009, y, y + .021, JOINT)


def _stairs(k, o, side, line, upper, a, b, high, depth=.22, entrance=True):
    """The street bays have a ribbon window even on the first landing."""
    mid = (a + b) / 2
    o.box(side, line, a, b, -abs(upper - line) - .04, depth, .56, high, CLINKER, ROOF)
    _joints(o, side, line, a, b, depth, high)
    for y in FLOORS[int(entrance):]:
        k.pane(o, side, line, mid - 1.3, mid + 1.3, y + 1.13, y + 1.83,
               FRAME, panes=3, out=depth + .055, glass=GLASS)
    if entrance:
        _pane(k, o, side, line, mid, 1.85, .9, .09, out=depth + .08)
        o.box(side, line, mid - .045, mid + .045, depth + .08, depth + .2, 1.68, 2.23, METAL)
        _slab(k, o, side, line, mid - 1.57, mid + 1.57, depth + 1.3, 3.34, GRAPHITE, .13)
        for i in range(6):
            o.box(side, line, mid - 1.28, mid + 1.28, 0, depth + 2.55 - i * .29,
                  -.55 if i == 0 else i * .15, (i + 1) * .15, STONE)


def _gallery(k, o, side, line, upper, a, b, count, phase=0):
    """Long balconies between grey piers, then a continuous terrace at the recessed fifth floor."""
    step = (b - a) / count
    for i in range(count + 1):
        x = a + i * step
        lo, hi = max(a, x - .35), min(b, x + .35)
        o.box(side, line, lo, hi, -.02, .38, .53, TOP - .18, CLINKER)
        _joints(o, side, line, lo, hi, .38, TOP - .18)
    for i in range(count):
        left, right = a + i * step + .36, a + (i + 1) * step - .36
        mid = (left + right) / 2
        # The lower four floors share one stack of glazed doors and one of windows.
        hand = 1 if (i + phase) % 2 else -1
        door = mid - hand * min(.24 * step, .5 * step - 1.22)
        window = mid + hand * .2 * step
        width = min(1.54, step * .31)
        o.win(side, [door], width, 2.0, [y + .16 for y in FLOORS[:-1]])
        o.win(side, [window], min(2.42, step * .31), 1.35, [y + .81 for y in FLOORS[:-1]])
        _pane(k, o, side, upper, door, width, TOP)
        _pane(k, o, side, upper, window, min(2.25, step * .3), TOP, .62, 3 if step >= 6 else 2)
        for j, y in enumerate(FLOORS[:-1]):
            _slab(k, o, side, line, left, right, 1.52, y)
            color = WHITE if (i + j + phase) % 2 else GRAPHITE
            _guard(o, side, line, left + .04, right - .04, 1.46, y, color)

    _slab(k, o, side, line, a, b, 1.25, TOP)
    _guard(o, side, upper, a + .04, b - .04, abs(upper - line) + 1.19, TOP, GRAPHITE)


def _end(o, side, line, a, b, high):
    o.box(side, line, a, b, -.05, .035, TOP, high, END)


def _plant(k, o, start, d):
    """A clipped hedge and a row of young thujas in a narrow gravel bed."""
    o.block(start, start + 11.6, d - .77, d + .77, -.6, .13, STONE, "#ddd6c9")
    for i in range(10):
        k.bush(o, start + .55 + .67 * i, d, .55, .81 + .04 * (i % 3), low=-.32)
    for i in range(3):
        t = start + 7.65 + 1.57 * i
        o.block(t - .46, t + .46, d - .46, d + .46, -.26, 1.34, "#486637", shape="cone")
        o.block(t - .37, t + .37, d - .37, d + .37, .49, 1.92 + i * .13, "#597a45", shape="cone")


def _corner(k, o, edge, hand):
    """Two legs of an L share a clear turning space and one continuous outer guard."""
    side = "left" if hand == 1 else "right"
    a, b = sorted((edge - hand * 2.08, edge + hand * 5.57))
    for y in FLOORS:
        _slab(k, o, "front", 0, a, b, 2.08, y)
        _slab(k, o, side, edge, 0, 5.35, 2.08, y)
        _guard(o, "front", 0, a + .055, b - .055, 2.025, y, GRAPHITE, (hand < 0, hand > 0))
        _guard(o, side, edge, -1.925, 5.29, 2.025, y, GRAPHITE, (False, True))
        _pane(k, o, "front", 0, edge + hand * 1.47, 1.95, y)
        _pane(k, o, "front", 0, edge + hand * 4.12, 1.72, y, .63)
        _pane(k, o, side, edge, 2.59, 3.32, y, panes=3)
    _slab(k, o, "front", 0, a, b, 2.08, 14.37, GRAPHITE, .115)
    _slab(k, o, side, edge, 0, 5.35, 2.08, 14.37, GRAPHITE, .115)


def _street(k, o):
    # The cladding returns up to the canopy at the two white corners.
    for a, b in ((0, 5.93), (45.65, 51.6)):
        o.box("front", 0, a, b, -.36, 0, TOP, 14.48, WHITE)
    for side, line in (("left", 0), ("right", 51.6)):
        o.box(side, line, 0, 5.35, -.03, .025, TOP, 14.48, WHITE)
    _corner(k, o, 0, 1)
    _corner(k, o, 51.6, -1)
    for a, b, c, d in ((5.93, 11.23, 17.8, 23.55), (23.95, 29.28, 38.35, 44.65)):
        _stairs(k, o, "front", 0, .35, a, b, 14.58, .14, entrance=False)
        # Two pairs of French windows above tall windows in the white field.
        for x in (b + (c - b) * .26, b + (c - b) * .74):
            for t in (x - .68, x + .68):
                for y in FLOORS[:-1]:
                    _pane(k, o, "front", 0, t, 1.02, y, .43)
                _pane(k, o, "front", .35, t, 1.02, TOP)
            _slab(k, o, "front", 0, x - 1.36, x + 1.36, .24, TOP, WHITE, .125)
            _guard(o, "front", .35, x - 1.31, x + 1.31, .54, TOP, GRAPHITE)
        for y in FLOORS:
            line = .35 if y == TOP else 0
            _slab(k, o, "front", 0, c, d, 1.85, y)
            _guard(o, "front", line, c + .045, d - .045, 1.79 + line, y, GRAPHITE)
            _pane(k, o, "front", line, c + 1.43, 1.62, y)
            _pane(k, o, "front", line, d - 1.7, 2.14, y, .65, 3)
        _slab(k, o, "front", .35, c, d, 2.2, 14.36, GRAPHITE, .12)


def _arnika_b(k, o):
    _body(o, 0, 51.6, 0, 14.7)
    _body(o, 39.35, 51.6, 14.7, 48.1)
    _upper(o, (0, 51.6, .35, 14.05), 14.48, 16.94, "parallel")
    # The ridge on the return runs at t = 47.15, well to the right of
    # the centre of the mapped wing. Its eave shades the outer balconies.
    o.block(41.1, 51.6, 14.05, 48.1, TOP, 14.52, GRAPHITE)
    o.roof("hip", "perpendicular", (41.1, 53.2, 1.08, 48.9), 14.52, 16.94, .18, color=ROOF)
    _eaves(k, o, 40.94, 53.36, .92, 49.06, 14.46)
    _eaves(k, o, .08, 41.15, 13.95, 14.85, 14.38)
    _eaves(k, o, 39.25, 41.25, 14.85, 48.1, 14.38)
    _street(k, o)
    for a, b, n in ((.35, 6.15, 1), (12.15, 23.95, 2), (30, 37.5, 1)):
        _gallery(k, o, "back", 14.7, 14.05, a, b, n)
    for a in (6.15, 23.95):
        _stairs(k, o, "back", 14.7, 14.05, a, a + 6, 14.89, .95)
    _gallery(k, o, "left", 39.35, 41.1, 16.55, 47.8, 4)
    _gallery(k, o, "right", 51.6, 51.6, 5.8, 19.95, 2, 1)
    _stairs(k, o, "right", 51.6, 51.6, 19.95, 25.65, 14.88, 1.18)
    _gallery(k, o, "right", 51.6, 51.6, 25.65, 47.8, 3)
    _end(o, "back", 48.1, 41.1, 51.6, 14.52)
    _end(o, "left", 0, 5.35, 14.05, 14.48)
    _flues(o, [(6.5, 5.5, 17.85), (8.5, 6.5, 18.64), (12.25, 8.75, 17.85), (17.5, 5.75, 17.72),
               (18.5, 8.75, 17.24), (23.5, 5.5, 17.39), (24.5, 6.75, 18.37), (26.5, 7.75, 17.66),
               (30, 8.75, 17.55), (35, 6, 17.44), (40.75, 8.75, 17.57), (43.25, 7.75, 17.36),
               (47, 11.25, 17.49), (47.5, 13.5, 17.81), (46.75, 19, 17.8), (48, 24.5, 18.83),
               (46.5, 25, 17.83), (47.25, 30.75, 17.64), (46.25, 32, 17.34), (46, 36.75, 17.55),
               (46.75, 40, 17.5), (48, 41.5, 18.5)])
    _plant(k, o, 4.8, -3.48)
    _plant(k, o, 35, -3.48)
    _add(k, o, "Arnikowa 10B", "51.7 x 48.2 m L. Hips over both wings with eaves about 14.5 to 14.6 m "
         "and ridges about 16.9 m. The return ridge is offset towards the outer balconies. "
         "Two flat projections on the court reach 14.9 m.",
         "Deep white balconies turn both street corners under thin graphite canopies. Two grey bays with low "
         "three-light windows alternate with pairs of tall windows, French balconies and graphite panels. "
         "The court and side elevations are inferred from the roof steps and No. 10C.")


def _arnika_c(k, o):
    _body(o, .4, 13.75, .2, 50)
    _body(o, 13.75, 38.5, 36.65, 50)
    _upper(o, (1.1, 13.45, 1.05, 49.85), 14.57, 16.97, "perpendicular")
    o.block(13.45, 37.42, 37.62, 49.85, TOP, 14.55, GRAPHITE)
    o.roof("hip", "parallel", (1.15, 37.42, 37.62, 49.85), 14.55, 16.95, .18, color=ROOF)
    _eaves(k, o, .15, 13.95, .18, 50.15, 14.48)
    _eaves(k, o, 13.95, 38.5, 36.55, 50.15, 14.46)
    _end(o, "front", 1.05, 1.1, 13.45, 14.57)
    _end(o, "right", 37.42, 37.62, 49.85, 14.55)
    _gallery(k, o, "left", .4, 1.1, .6, 49.6, 7, 1)
    _gallery(k, o, "back", 50, 49.85, 1.2, 37.4, 5)
    _gallery(k, o, "right", 13.75, 13.45, 1.1, 7.8, 1)
    _stairs(k, o, "right", 13.75, 13.45, 7.8, 13.65, 14.87)
    _gallery(k, o, "right", 13.75, 13.45, 13.65, 27, 2, 1)
    _stairs(k, o, "right", 13.75, 13.45, 27, 32.6, 14.87)
    o.win("right", [34.35], 1.48, 1.52, [y + .65 for y in FLOORS[:-1]])
    _pane(k, o, "right", 13.45, 34.35, 1.48, TOP, .62)
    _gallery(k, o, "front", 36.65, 37.62, 15.55, 24, 1)
    _stairs(k, o, "front", 36.65, 37.62, 24, 29.5, 14.95)
    _gallery(k, o, "front", 36.65, 37.62, 29.5, 37.4, 1, 1)
    _flues(o, [(6.87, 7.9, 17.76), (6.96, 13.65, 18.17), (9.05, 19.62, 17.67), (6.3, 20.16, 17.54),
               (6.89, 25.9, 17.47), (6.98, 31.65, 17.94), (8.81, 37.37, 17.48), (6.82, 37.9, 18.45),
               (7.85, 40.14, 17.63), (4.88, 41.93, 17.57), (6.88, 42.15, 18.46), (7.66, 43.89, 18.09, .5, .47),
               (9.41, 43.86, 18.2), (12.87, 41.31, 17.3), (14.66, 43.78, 18.01), (19.62, 41.21, 17.76),
               (23.17, 44.16, 17.78), (30.37, 41.05, 17.55), (29.91, 44.06, 17.47), (30.69, 45.79, 17.68)])
    _plant(k, o, 1.35, -3.2)
    _add(k, o, "Arnikowa 10C", "38.1 x 50.6 m before squaring the frame. The two hips have eaves about 14.6 m "
         "and ridges near 16.95 m, meeting over the far corner.",
         "The court and south sides have long balconies between grey piers, alternating solid white and graphite "
         "parapets and a dark recessed fifth floor behind a continuous rail. White end wall with a brown-grey upper field. "
         "Bay spacing and the far side are inferred.")


def _broken_ridge(o, a, b, near, far):
    """10D has an abrupt gable beside the flat link and a hip at the other end."""
    o.block(a, b, 13.35, 25.05, 14.61, 16.9, END, ROOF, shape="tent")
    o.j.blocks[-1].update(plan_m=[[a, 13.35], [b, 13.35], [b, 25.05], [a, 25.05]],
                          ridge_m=[[near, 19.2], [far, 19.2]])


def _arnika_d(k, o):
    _body(o, 0, 85.8, 12.95, 25.4)
    _body(o, 73, 85.8, .4, 12.95)
    o.block(.4, 84.9, 13.35, 25.05, TOP, 14.61, GRAPHITE)
    _broken_ridge(o, .4, 36.95, 6.25, 36.95)
    _broken_ridge(o, 48.25, 84.9, 48.25, 79.05)
    o.block(36.95, 48.25, 13.35, 25.05, 14.61, 14.68, ROOF, "#74777a")
    for d in (13.35, 24.81):
        o.block(36.95, 48.25, d, d + .24, 14.68, 14.88, GRAPHITE)
    o.block(42.4, 45.4, 14.85, 17.45, 14.68, 15.58, CLINKER)
    o.block(42.29, 45.51, 14.74, 17.56, 15.58, 15.73, ROOF)
    o.block(73, 84.9, .8, 13.35, TOP, 14.57, GRAPHITE)
    o.roof("hip", "perpendicular", (73, 84.9, .8, 25.05), 14.57, 16.91, .17, color=ROOF)
    _eaves(k, o, -.08, 85.88, 12.8, 25.66, 14.55)
    _eaves(k, o, 72.85, 85.88, .18, 12.8, 14.5)
    _end(o, "left", .4, 13.35, 25.05, 14.61)
    _end(o, "front", .8, 73, 84.9, 14.57)
    for a, b, n in ((.5, 7.7, 1), (12.7, 24.5, 2), (29.5, 40.1, 2), (45.1, 55.8, 2), (60.8, 71.2, 2)):
        _gallery(k, o, "front", 12.95, 13.35, a, b, n)
    for a in (7.7, 24.5, 40.1, 55.8):
        _stairs(k, o, "front", 12.95, 13.35, a, a + 5, 14.89)
    _gallery(k, o, "left", 73, 73, .9, 11.1, 2, 1)
    _gallery(k, o, "right", 85.8, 84.9, .85, 24.95, 3)
    _gallery(k, o, "back", 25.4, 25.05, .6, 84.7, 12, 1)
    _flues(o, [(78.16, 3.87, 17.18, .31, .26), (80.42, 4.33, 17.29), (76.2, 6.15, 17.63), (78.82, 13.61, 17.7),
               (10.11, 16.73, 17.18), (26.86, 16.96, 17.22), (57.86, 16.7, 17.69), (7.14, 18.78, 17.32),
               (9.64, 18.74, 17.39), (18.14, 18.85, 17.76), (29.9, 18.91, 17.35), (23.66, 19.51, 17.65),
               (24.9, 19.49, 17.81), (35.65, 19.31, 17.68), (49.4, 19.09, 17.9), (55.15, 19, 17.28),
               (78.15, 18.62, 17.42), (31.41, 19.63, 17.8), (67.15, 19.05, 17.5), (53.41, 19.52, 17.36),
               (6.67, 20.53, 17.29), (61.16, 19.65, 17.77), (60.17, 19.92, 17.72), (72.66, 19.71, 17.68),
               (78.43, 20.62, 17.47), (43, 19.7, 16.21), (36.35, 19.95, 17.45, .35, .58)])
    _plant(k, o, 12.75, 9.18)
    _plant(k, o, 61.2, 8.95)
    _add(k, o, "Arnikowa 10D", "86 x 25.3 m. The 16.9 m ridge stops at both sides of an 11.3 m flat link "
         "at 14.7 m with a small rise to 15.7 m. Hipped outer ends and a short return, eaves about 14.6 m.",
         "Seen from afar. White walls, grey stair bays, dark top storey and long balconies. The window and balcony "
         "layout follows the two closer blocks.")


def _miodowa(k, o):
    # The four narrow recesses are visible in plan between the deeper stair
    # towers and the central banks of balconies on each arm of the L.
    for a, b, line in ((0, 6, 12), (6, 12.1, 12.6), (12.1, 14, 10.9), (14, 21.8, 12.65),
                       (21.8, 23.6, 10.9), (23.6, 29.8, 12.6), (29.8, 37.45, 12.15)):
        _body(o, 0, line, a, b)
    _body(o, 0, 48.25, 37.45, 47.9)
    for a, b, line in ((17.9, 24.45, 35.35), (26.35, 34.05, 35.9), (36.05, 42.5, 35.3), (42.5, 48.25, 35.85)):
        _body(o, a, b, line, 37.45)
    _upper(o, (.92, 10.9, .6, 47.02), 15.12, 17.15, "perpendicular")
    o.block(10.9, 47.85, 37.45, 47.02, TOP, 15.12, GRAPHITE)
    o.roof("hip", "parallel", (.92, 47.85, 37.45, 47.02), 15.12, 17.15, .16, color=ROOF)
    _eaves(k, o, -.2, 12.72, -.05, 48.1, 15.04)
    _eaves(k, o, 12.72, 48.4, 35.8, 48.1, 15.04)
    _end(o, "front", .6, .92, 10.9, 15.12)
    _end(o, "right", 47.85, 37.45, 47.02, 15.12)
    for a, b in ((6, 12.1), (23.6, 29.8)):
        _stairs(k, o, "right", 12.6, 10.9, a, b, 15.34)
    for a, b, line in ((17.9, 24.45, 35.35), (36.05, 42.5, 35.3)):
        _stairs(k, o, "front", line, 37.45, a, b, 15.34)
    for side, line, cols in (("right", 10.9, [13.05, 22.7]), ("front", 37.45, [25.4, 35.05])):
        o.win(side, cols, 1.18, 1.52, [y + .65 for y in FLOORS[:-1]])
        for t in cols:
            _pane(k, o, side, line, t, 1.18, TOP, .62)
    for a, b, line in ((.65, 6, 12), (14, 21.8, 12.65), (29.8, 35.55, 12.15)):
        _gallery(k, o, "right", line, 10.9, a, b, 1)
    for a, b, line in ((14, 17.9, 37.45), (26.35, 34.05, 35.9), (42.5, 47.8, 35.85)):
        _gallery(k, o, "front", line, 37.45, a, b, 1, 1)
    _gallery(k, o, "left", 0, .92, .65, 46.92, 6, 1)
    _gallery(k, o, "back", 47.9, 47.02, 1, 47.78, 6)
    # Broad flat ledges show up on the surface model on both outer sides.
    _slab(k, o, "left", 1.2, 6, 23.6, 2.68, 15.32, GRAPHITE, .3)
    _slab(k, o, "back", 46.74, 12.6, 37.95, 2.66, 15.32, GRAPHITE, .3)
    _slab(k, o, "right", 10.58, 12.1, 23.6, 2.18, 15.32, GRAPHITE, .3)
    # The tall flue at the elbow stands on a broad shoulder above both ridges.
    o.block(5.77, 7.16, 39.91, 41.92, 16.25, 17.67, "#bdbdb7", METAL)
    _flues(o, [(5.75, 6.75, 18.37), (9, 9.5, 17.27), (5.75, 14, 17.77), (6.25, 18, 18.32),
               (5.75, 24.5, 17.9), (6.5, 26.25, 17.66), (6, 31.25, 17.8), (6.75, 35.5, 17.93),
               (8, 36.25, 17.47), (5.75, 37.5, 18.31), (6.5, 40.75, 19.5), (7.5, 42, 18.11, .57, .51),
               (12.5, 44.25, 17.7), (18.75, 42.5, 18.14), (25.5, 42.25, 17.76), (30.5, 42, 18.23),
               (36.75, 42.25, 18.01), (39.5, 39, 17.25), (43.5, 42.25, 17.4)])
    _plant(k, o, .2, -3.08)
    _plant(k, o, 24.65, 32)
    _add(k, o, "Miodowa 17", "48.4 x 48 m. Stepped inner walls and two hips, eaves about 15.1 m and ridges "
         "about 17.15 m above central ground. The outer ledges reach 15.3 m and the highest flue about 19.5 m.",
         "Seen from afar. White walls, grey stair bays, dark top storey and the same balconies as on Arnikowa. "
         "The use of the mapped projections for stairs and balconies and the other facade details are inferred.")


def entries(h):
    import today

    k = tools(h, "ul. Arnikowa, Augustów")
    for build in (_arnika_b, _arnika_c, _arnika_d, _miodowa):
        build(k, today._School(h))
    return k.E
