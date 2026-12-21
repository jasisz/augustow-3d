"""Buildings that took their look from the generic recipe, read off Street View (round seven): Rajgrodzka 59, Nowomiejska 68,
3 Maja 54, Kościuszki 18a, the works and offices along Tytoniowa, Wojska Polskiego 54a to 54C, Marii Dąbrowskiej and Zakątek. The plans from the map, the eaves and ridges from the
GUGiK surface model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import rail, stairs, writers


def view(where, date):
    return {"name": f"Google Street View, {where}, {date} (looked at in a browser; visual reference only, not copied)",
            "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": date, "status": "Observed"}


V24 = view("ulica Rajgrodzka, Głowackiego, Nowomiejska, Ogrodowa and Kościuszki", "2024")
TYT = view("ulica Tytoniowa", "2024")
DATES = {"1106005660": (1960, 1985, "small house of one storey under a low hipped roof"),
         "247017171": (1970, 1990, "half of a twin cube with a terrace over the porch"),
         "245163299": (1995, 2010, "house with a gabled front and a balcony under a glass canopy"),
         "250091699": (1950, 1975, "small house with its gable to the street and a boarded porch"),
         "430332424": (1965, 1990, "works building of a tall and a low wing under flat roofs"),
         "245272687": (1995, 2015, "glazed showroom under a flat roof"),
         "364436713": (1970, 1995, "low building with a porch on posts under red sheet"),
         "245272557": (1975, 1995, "office building of two storeys painted in bands"),
         "364436892": (1975, 1990, "kindergarten of two storeys, renewed with coloured towers"),
         "439564738": (1950, 1975, "small house of one storey, later clad in siding"),
         "439564869": (1955, 1980, "low house of one storey, later clad in siding"),
         "439564855": (1950, 1975, "house of one storey and an attic, later clad in siding"),
         "247160651": (1970, 1990, "cube of three storeys with balconies"), "247160660": (1970, 1990, "cube of two storeys over a raised basement"),
         "247160646": (1990, 2015, "unfinished house of bare blocks"), "440236238": (1975, 2000, "long outbuilding of blocks"),
         "247160654": (1975, 1995, "house of two storeys with a balcony"), "246799401": (1960, 1975, "brick house with a wall dormer and balcony"),
         "246799383": (1960, 1980, "house of one storey and a tall attic"), "246799399": (1970, 1990, "cube of two storeys, later clad in siding"),
         "246799385": (1965, 1985, "house with a bay and a balcony on it")}
W, BROWN = "#f1efe8", "#6a4430"


def dates():
    return _dates(DATES)


def slab(a, b, d0, d1, y0, y1, color, **more):
    return dict(rect_m=[round(a, 3), round(b, 3), round(d0, 3), round(d1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **more)


def pane(at, w, a, b, frame, across=2, glass="#4d5a62", d=0.0, side="front"):
    """A window drawn on a wall: on the front (d is the wall line, out is towards the street) or on the right side (d is t of the wall)."""
    l, r = at - w / 2, at + w / 2
    if side == "front":
        parts = [slab(l - .05, r + .05, d - .05, d, a - .05, b + .05, frame), slab(l, r, d - .07, d, a, b, glass)]
        parts += [slab(l + w * k / across - .03, l + w * k / across + .03, d - .09, d, a, b, frame) for k in range(1, across)]
    else:  # on a right-hand wall standing at t = d, the window centred at depth `at`
        parts = [slab(d, d + .05, l - .05, r + .05, a - .05, b + .05, frame), slab(d, d + .07, l, r, a, b, glass)]
        parts += [slab(d, d + .09, l + w * k / across - .03, l + w * k / across + .03, a, b, frame) for k in range(1, across)]
    return parts


def entries(h):
    out = []
    town, block = writers(out, DATES, V24, "Street front read off Street View")
    _, hall = writers(out, DATES, TYT, "Street front read off Street View")

    # --- Rajgrodzka 59, on the corner of Głowackiego (2024): no building site any more, a small old house of one storey in beige-grey
    # render under a low hipped roof of rust-brown standing-seam sheet; two wide windows of three lights in brown frames either side
    # of a brown door under a small flat canopy; a chimney left of the middle. Frame: t along the south-eastern front from the south-west.
    beige, rust = "#c9c3b2", "#8a5a46"
    town("1106005660", "Mały dom pod rdzawą blachą, ul. Rajgrodzka 59",
         "a small old house of one storey in beige-grey render under a low hipped roof of rust-brown standing-seam sheet; two wide windows of "
         "three lights in brown frames either side of a brown door under a small flat canopy; a chimney left of the middle. Seen: the front "
         "from Głowackiego, 2024 (the corner once thought to be a building site has this house on it); the ends and the back are guesses.",
         dict(wall=beige, side=beige, gable=beige, trim=beige, plinth="#8f897c", roof=rust, frame=BROWN, door="#7a3a2a", glass="#4d5a62", chimney="#8a6a5a"),
         eave_m=3.1, plinth_m=.35, anchors=dict(front=[22.9655610, 53.8466137]),
         storeys=[dict(sill_m=.95, height_m=1.3, width_m=1.9, bays_t_m=[2.9, 9.3])],
         front=dict(doors=[dict(t_m=6.1, width_m=1.0, height_m=2.1, steps=1)], balconies=[]),
         roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=4.6, rect_m=[0, 12.1, 0, 7.1], color=rust)], dormers=[]),
         chimneys=[dict(t_m=4.6, d_m=3.4, top_m=5.3)],
         blocks=[slab(5.0, 7.2, -.9, 0, 2.35, 2.45, "#8f897c")] + [x for at in (2.9, 9.3) for x in pane(at, 1.9, .95, 2.25, BROWN, 3, d=-.02)])

    # --- Nowomiejska 68 (2024, from the south-east, and 2013): the eastern half of the white twin house with 70, its mirror: a terrace
    # with a steel rail over the projecting ground floor in front, two storeys behind it under a nearly flat roof; the long south-eastern
    # side is bare grey render with a window on each floor. Frame: t along the south-western front from the north-west, d north-eastwards.
    white, grey, roof = "#e3e1db", "#a8a6a0", "#6a5048"
    blocks = [slab(8.4, 8.43, 2.6, 12.1, 1.6, 8.85, grey), slab(8.4, 8.43, .1, 2.6, 1.6, 4.2, grey), slab(-.1, 8.5, 0, 2.7, 4.2, 4.42, "#8f8b84")]
    blocks += rail(.15, 8.25, .12, 4.42, .95, "#4a4c50", .14, ends=2.4)
    blocks += [x for at in (2.2, 6.0) for x in pane(at, 1.4, 2.4, 3.8, W, 2, d=.1)]
    blocks += pane(2.6, 1.6, 4.5, 6.9, W, 2, d=2.6) + pane(6.0, 1.2, 5.3, 6.8, W, 2, d=2.6)
    blocks += pane(6.2, 1.2, 2.4, 3.7, W, 2, d=8.43, side="right") + pane(10.3, 1.0, 5.6, 6.9, W, 2, d=8.43, side="right")
    blocks += [slab(8.43, 8.5, 4.4, 5.3, .2, 1.6, "#5a4438")]                                   # a low door to the basement
    block("247017171", "Biało-szara połowa bliźniaka z tarasem, ul. Nowomiejska 68",
          "the eastern half of the white twin house with 70 and its mirror: a terrace with a steel rail over the projecting ground floor in "
          "front, two storeys behind it under a nearly flat roof, white frames; the long south-eastern side in bare grey render with a window "
          "on each floor and a low basement door. Seen: the front blurred in 2013 and from the south-east, 2024, behind trees; the back is a guess.",
          anchors=dict(front=[22.9734366, 53.8491084]), sills_m=[1.0],
          colors=dict(wall=white, roof=roof, trim=white, frame=W, glass="#4a555b", sheet=white, base=white, accent=white, plinth="#8a8478"),
          bodies=[dict(rect_m=[0, 8.4, 2.6, 12.1], height_m=8.85, plinth_m=1.6, color=white), dict(rect_m=[0, 8.4, .1, 2.7], height_m=4.2, plinth_m=1.6, color=white)],
          roofs=[dict(kind="gable", ridge="parallel", rect_m=[0, 8.4, 2.6, 12.1], eave_m=9.0, ridge_m=9.8, overhang_m=.4, color=roof, gable=white)],
          stacks=[], blocks=blocks)

    # --- 3 Maja 54, seen from Ogrodowa (2024): a house of two storeys and an attic in pale sage-green render under a dark brown tiled
    # roof; a gabled front in the middle with a pair of windows under its peak, a balcony with a brown timber rail under a canopy of
    # green glass, the door below on steps of red-brown tiles; a wide window of three lights and a window above it on the right, brown
    # frames throughout; roof windows. Frame: t along the north-western front from the south-west.
    sage, tile = "#bcc29e", "#4a3530"
    blocks = rail(4.9, 7.9, -1.15, 4.05, 1.0, "#5a3a28", .14, ends=1.1) + [slab(4.8, 8.0, -1.2, 0, 3.9, 4.05, "#8f8a80")]
    blocks += [slab(4.6, 8.2, -1.5, 0, 6.5, 6.6, "#7fa08a"), *(slab(t - .04, t + .04, -1.5, -1.42, 4.05, 6.5, "#5a3a28") for t in (4.65, 8.15))]
    blocks += stairs(5.5, 7.3, .9, 4, "#9a5040", d=-1.2)
    blocks += [slab(10.5 + .9 * k, 11.2 + .9 * k, 4.0, 5.0, 9.9, 10.0, "#3f4a52") for k in range(2)]          # roof windows on the front slope
    town("245163299", "Szałwiowy dom z balkonem pod szklanym daszkiem, ul. 3 Maja 54",
         "a house of two storeys and an attic in pale sage-green render under a dark brown tiled roof; a gabled front in the middle with a pair "
         "of windows under its peak, a balcony with a brown timber rail under a canopy of green glass and the door below it on steps of red-brown "
         "tiles; a wide window of three lights and a window above it on the right, brown frames; roof windows. Seen: the front from Ogrodowa, "
         "2024, the left end behind a pine; the 3 Maja side is hidden by the offices at 54A and 56; the ends and the back are guesses.",
         dict(wall=sage, side=sage, gable=sage, trim=sage, plinth="#8a8478", roof=tile, frame=BROWN, door="#5a3a28", glass="#4d5a62", rail="#5a3a28"),
         eave_m=7.6, plinth_m=.6, anchors=dict(front=[22.9886205, 53.8404965]),
         storeys=[dict(sill_m=1.2, height_m=1.5, width_m=1.2, bays_t_m=[2.0]), dict(sill_m=1.1, height_m=1.6, width_m=2.4, bays_t_m=[11.2]),
                  dict(sill_m=4.6, height_m=1.4, width_m=1.2, bays_t_m=[2.0, 11.2])],
         front=dict(doors=[dict(t_m=6.4, width_m=1.1, height_m=2.3, steps=0)], balconies=[],
                    gables=[dict(t0_m=4.4, t1_m=8.4, eave_m=7.6, peak_m=10.4, kind="gable", trim=False, roof_color=tile,
                                 window=dict(width_m=1.5, height_m=1.1, sill_m=8.0))]),
         roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=11.0, rect_m=[0, 13.8, 0, 8.5], color=tile)], dormers=[]),
         facades=dict(back=dict(plain=True, openings=[dict(at_m=m, width_m=1.2, sill_m=s, height_m=1.4, frame=BROWN) for m in (3.0, 10.5) for s in (1.2, 4.6)])),
         chimneys=[dict(t_m=9.5, d_m=5.0, top_m=11.8)], blocks=blocks)

    # --- Kościuszki 18a, down the drive behind 18 (2024): a small house of one storey in pale cream render with its gable to the street,
    # the gable faced in pale green, a red-brown sheet roof; a little porch of cream boards under a lean-to of brown sheet before a
    # brown door. Frame: t along the south-western gable end from the north-west.
    cream, green, red = "#ece2bf", "#b9cfa2", "#8a4a3a"
    blocks = [slab(2.5, 4.6, -1.7, 0, 0, 2.25, "#e3d6b0", pattern="timber"), slab(2.35, 4.75, -1.95, 0, 2.25, 2.35, "#6a4a3a"),
              slab(3.2, 4.0, -1.72, -1.7, .1, 2.0, BROWN)]
    town("250091699", "Mały dom z zielonym szczytem, ul. Kościuszki 18a",
         "a small house of one storey in pale cream render with its gable to the street, the gable faced in pale green, a red-brown sheet roof; "
         "a little porch of cream boards under a lean-to of brown sheet before a brown door. Seen: the gable end down the drive behind trees, "
         "2024; the long sides and the back are guesses.",
         dict(wall=cream, side=cream, gable=green, trim=cream, plinth="#9a9284", roof=red, frame=W, door=BROWN, glass="#4d5a62"),
         eave_m=2.7, plinth_m=.3, anchors=dict(front=[22.9744336, 53.8462324]),
         storeys=[dict(sill_m=.9, height_m=1.2, width_m=1.0, bays_t_m=[1.2])],
         front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=4.1, rect_m=[0, 5.6, 0, 7.7], color=red)], dormers=[]),
         chimneys=[dict(t_m=2.8, d_m=4.5, top_m=4.8)], blocks=blocks)

    # --- Tytoniowa 3 (2024): a works building in white render with a red-brown base: a tall block of two storeys at the west end with two
    # rows of white windows, a long low wing with brown windows and a door under a little arched canopy, and a second tall block at the
    # east end; all under flat roofs. Frame: t along Tytoniowa from the west, d northwards.
    w3, base3 = "#ecebe6", "#8a4a3a"
    blocks = [slab(22.4, 80.0, -.06, 0, 0, .45, base3), slab(-.05, 22.4, .54, .6, 0, .45, base3), slab(22.4, 52.0, -.06, 0, 3.55, 3.8, "#8a4a3a")]
    blocks += [x for t in (3.0, 6.5, 10.0, 14.0, 17.5) for y0, y1 in ((1.3, 2.6), (4.2, 5.5)) for x in pane(t, 1.1, y0, y1, W, 2, d=.6)]
    blocks += [x for t in (24.5, 28.0, 36.0, 40.0, 44.0, 48.0) for x in pane(t, 1.5, 1.0, 2.3, BROWN, 2)]
    blocks += [slab(31.3, 33.7, -1.3, 0, 2.45, 2.6, "#8f9294"), slab(31.6, 33.4, -1.3, -1.2, 2.6, 2.95, "#8f9294"), slab(32.0, 33.0, -.05, 0, .1, 2.3, BROWN)]
    blocks += [x for t in (55.0, 59.0, 63.0, 67.0, 71.0, 75.0) for x in pane(t, 1.4, 4.6, 5.9, "#5a5a5a", 2)]
    hall("430332424", "Budynek zakładów, ul. Tytoniowa 3",
         "a works building in white render on a red-brown base: a tall block of two storeys at the west end with two rows of white windows, a "
         "long low wing with brown windows and a door under a little arched canopy, and a second tall block at the east end with a row of high "
         "windows; flat roofs. Seen: the street front, 2024; the back and the ends are guesses.",
         anchors=dict(front=[23.0084610, 53.8552471]), sills_m=[1.0], base_m=.1,
         colors=dict(wall=w3, roof="#77797a", trim=w3, frame=W, glass="#5d6a72", plinth=base3, base=w3, sheet="#77797a"),
         bodies=[dict(rect_m=[0, 22.4, .6, 28.6], height_m=6.8, plinth_m=.45, color=w3), dict(rect_m=[22.4, 52.0, 0, 14.1], height_m=3.8, plinth_m=.45, color=w3),
                 dict(rect_m=[52.0, 79.9, 0, 16.3], height_m=7.8, plinth_m=.45, color=w3)],
         stacks=[], blocks=blocks)

    # --- Tytoniowa 4 (2024): a showroom pavilion in white with a flat roof, its street end glazed from the floor up in white mullions
    # with glass doors in the middle under a dark blue fascia; a lower store behind. The lettering on the fascia is left out.
    # Frame: t along the northern end from the west, d southwards.
    blocks = [slab(0, 14.3, -.15, 0, 3.7, 4.8, "#2c3e8a"), slab(.6, 13.7, -.05, 0, .25, 3.6, "#56646c")]
    blocks += [slab(t - .07, t + .07, -.1, 0, .25, 3.6, W) for t in (.6, 3.6, 6.2, 8.1, 10.7, 13.7)] + [slab(.6, 13.7, -.1, 0, 2.6, 2.7, W)]
    hall("245272687", "Salon z przeszkloną ścianą, ul. Tytoniowa 4",
         "a showroom pavilion in white with a flat roof, its street end glazed from the floor up between white mullions with glass doors in the "
         "middle under a dark blue fascia (its lettering left out), a lower store behind. Seen: the street end, 2024; the long sides in part; the "
         "back is a guess.",
         anchors=dict(front=[23.0056377, 53.8554832]), sills_m=[1.0], base_m=.1,
         colors=dict(wall=W, roof="#8a8c8c", trim=W, frame=W, glass="#56646c", plinth="#9a968d", base=W, sheet="#8a8c8c"),
         bodies=[dict(rect_m=[0, 14.3, 0, 9.0], height_m=4.8, color=W), dict(rect_m=[0, 14.3, 9.0, 33.6], height_m=3.6, color="#e6e4de")],
         stacks=[], blocks=blocks)

    # --- Tytoniowa 8F (2024, over a concrete fence): a low white building under a flat roof edged with red-brown sheet, a raised curved
    # roof of the same sheet in the middle; before it a porch under red-brown sheet on dark red timber posts with braces and a red timber
    # balustrade; a lower wing at the west end under a red canopy. Frame: t along the northern front from the west, d southwards.
    red8, post = "#9a4a3a", "#6a2a24"
    blocks = [slab(4.2, 27.1, -.15, 0, 3.7, 4.25, red8), slab(-.1, 4.4, 13.55, 13.7, 2.9, 3.4, red8), slab(9.5, 18.5, 2.0, 10.0, 4.2, 5.0, red8)]
    blocks += [slab(9.6, 17.4, -2.6, 0, 3.0, 3.2, red8)] + [slab(t - .08, t + .08, -2.5, -2.34, 0, 3.0, post) for t in (9.8, 12.2, 14.8, 17.2)]
    blocks += rail(9.8, 17.2, -2.42, .3, .8, post, .14) + [slab(9.6, 17.4, -2.6, 0, 0, .3, "#a09a90")]
    blocks += [x for t in (11.2, 13.4, 15.8) for x in pane(t, 1.0, .8, 2.5, "#4a3a30", 2)] + [x for t in (6.2, 21.0, 24.5) for x in pane(t, 1.2, 1.0, 2.4, W, 2)]
    hall("364436713", "Niski budynek z gankiem na słupach, ul. Tytoniowa 8F",
         "a low white building under a flat roof edged with red-brown sheet and a raised curved roof of the same sheet in the middle; before it a "
         "porch under red-brown sheet on dark red timber posts with braces and a red timber balustrade; a lower wing at the west end under a red "
         "canopy. Seen: the street front over a concrete fence and trees, 2024; the back is a guess.",
         anchors=dict(front=[23.0090630, 53.8548786]), sills_m=[1.0], base_m=.1,
         colors=dict(wall="#efeee9", roof="#8a8c8c", trim="#efeee9", frame=W, glass="#56646c", plinth="#a09a90", base="#efeee9", sheet=red8),
         bodies=[dict(rect_m=[4.3, 27.0, 0, 19.2], height_m=4.2, plinth_m=.3, color="#efeee9"), dict(rect_m=[0, 4.3, 13.7, 19.2], height_m=3.4, plinth_m=.3, color="#efeee9")],
         stacks=[], blocks=blocks)

    # --- Tytoniowa 9 (2024): an office building of two storeys under a flat roof, painted in bands: coral bands with the windows of each
    # floor in them, cream between and at the foot and top; the eastern third white; white windows of two lights; the entrance under a
    # small hipped canopy of grey sheet on posts, reached by steps with a rail. Frame: t along the southern front from the west, d northwards.
    coral, cream9 = "#e0907a", "#efe2c2"
    blocks = [slab(0, 21.0, -.04, 0, y0, y1, coral) for y0, y1 in ((.55, 2.55), (3.75, 6.5))] + [slab(0, 21.0, -.03, 0, 0, 7.2, cream9)]
    blocks += [slab(21.0, 31.7, -.03, 0, 0, 7.2, "#f2f0ea")]
    blocks += [x for t in (1.3, 3.6, 6.0, 8.4, 10.8, 13.2, 15.6, 18.0, 23.0, 28.0, 30.4) for x in pane(t, 1.2, 4.3, 5.8, W, 2, d=-.05)]
    blocks += [x for t in (1.3, 3.6, 8.4, 10.8, 13.2, 15.6, 18.0, 28.0, 30.4) for x in pane(t, 1.3, 1.0, 2.3, W, 2, d=-.05)]
    blocks += [slab(23.6, 26.2, -.08, 0, .9, 3.0, "#5a646a"), slab(23.0, 26.8, -2.4, 0, 3.0, 3.15, "#8a8c8e"), slab(23.4, 26.4, -2.2, -.2, 3.15, 3.55, "#8a8c8e")]
    blocks += [slab(t - .06, t + .06, -2.3, -2.18, 0, 3.0, "#8a8c8e") for t in (23.1, 26.7)] + stairs(22.6, 27.2, .9, 4, "#a0603e", d=-2.4)
    blocks += rail(22.0, 22.6, -2.6, .3, .9, "#8a8c8e", .3)
    hall("245272557", "Biurowiec w pasy, ul. Tytoniowa 9",
         "an office building of two storeys under a flat roof, painted in bands: coral bands with the windows of each floor in them and cream "
         "between, at the foot and at the top; its eastern third white; white windows of two lights; the entrance under a small hipped canopy of "
         "grey sheet on posts, reached by steps with a rail. Seen: the street front, 2024; the ends and the back are guesses.",
         anchors=dict(front=[23.0106629, 53.8548484]), sills_m=[1.0], base_m=.1,
         colors=dict(wall=cream9, roof="#77797a", trim=cream9, frame=W, glass="#5d6a72", plinth="#a09a90", base=cream9, sheet="#77797a"),
         bodies=[dict(rect_m=[0, 31.7, 0, 10.4], height_m=7.2, color=cream9)], stacks=[], blocks=blocks)

    # --- Tytoniowa 12, the kindergarten among the pines (2024): two storeys in pale yellow render under a flat roof, the windows framed in
    # bright red, green, blue, yellow and orange; two towers of dark red-brown render stand out of the front, each with a tall window
    # divided by coloured strips (blue in the western, green in the eastern) and a painted sun beside it. The name on the eastern tower is
    # left out. Frame: t along the northern front from the west, d southwards.
    pale, tower = "#eadca8", "#6e3a30"
    hues = ["#c8322c", "#3a9a48", "#2f6ab8", "#e8b828", "#e07a28"]
    blocks = [slab(a, b, -1.3, 0, 0, 8.4, tower) for a, b in ((7.0, 15.0), (31.5, 42.0))]
    blocks += [slab(a, b, -1.35, -1.3, 1.0, 7.4, "#56646c") for a, b in ((8.6, 10.4), (37.6, 40.2))]
    blocks += [slab(a, b, -1.4, -1.3, y, y + .2, c) for a, b, c in ((8.4, 10.6, "#2f6ab8"), (37.4, 40.4, "#3a9a48")) for y in (1.0, 4.0, 7.2)]
    blocks += [slab(a, a + .25, -1.4, -1.3, 1.0, 7.4, c) for a, c in ((8.4, "#2f6ab8"), (10.35, "#2f6ab8"), (37.4, "#3a9a48"), (38.8, "#3a9a48"), (40.15, "#3a9a48"))]
    blocks += [dict(rect_m=[11.3, 12.9, -1.34, -1.3], from_m=5.1, to_m=6.7, color="#e8b828", top="#e8b828", shape="column")]   # the painted sun
    k = 0
    for t in (2.5, 4.6, 17.0, 19.4, 21.8, 24.2, 26.6, 29.0, 44.0):
        for y0 in (1.0, 4.1):
            blocks += pane(t, 1.1, y0, y0 + 1.4, hues[k % 5], 2)
            k += 1
    hall("364436892", "Przedszkole wśród sosen, ul. Tytoniowa 12",
         "a kindergarten of two storeys in pale yellow render under a flat roof, its windows framed in bright red, green, blue, yellow and orange; "
         "two towers of dark red-brown render stand out of the front, each with a tall window divided by coloured strips (blue in the western, "
         "green in the eastern) and a painted sun beside the western one; the name on the eastern tower is left out. Seen: the street front "
         "between the pines, 2024; the ends and the back are guesses.",
         anchors=dict(front=[23.0125166, 53.8542241]), sills_m=[1.0], base_m=.1,
         colors=dict(wall=pale, roof="#77797a", trim=pale, frame=W, glass="#5d6a72", plinth="#a09a90", base=pale, sheet="#77797a"),
         bodies=[dict(rect_m=[1.2, 45.9, 0, 11.9], height_m=7.6, plinth_m=.3, color=pale), dict(rect_m=[0, 6.8, 8.4, 17.5], height_m=7.6, plinth_m=.3, color=pale),
                 dict(rect_m=[40.2, 46.9, 8.4, 17.6], height_m=7.6, plinth_m=.3, color=pale)],
         stacks=[], blocks=blocks)
    # --- Wojska Polskiego 54b, 54C and 54a, three small houses in siding past the roundabout (May 2026, over thujas). Frames: t along the
    # south-eastern front from the south-west, d north-westwards.
    W26 = view("ulica Wojska Polskiego by 54", "2026-05")
    town26, _ = writers(out, DATES, W26, "Street front read off Street View")
    beige54, red54 = "#e3dcc4", "#a0624e"
    town26("439564738", "Domek w beżowym sidingu, ul. Wojska Polskiego 54b",
           "a small house of one storey in beige horizontal siding under a hipped roof of red-brown sheet tiles with a dark brick chimney, white "
           "windows and white soffits. Seen: the left half of the front past a thuja, May 2026; the right half, the sides and the back are guesses.",
           dict(wall=beige54, side=beige54, gable=beige54, trim=beige54, plinth="#8f897c", roof=red54, frame=W, door="#6a5040", glass="#4d5a62", chimney="#5a4038"),
           eave_m=3.0, plinth_m=.35, walls="timber", anchors=dict(front=[22.9709447, 53.8364021]),
           storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.0, bays_t_m=[1.6, 5.9])], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=5.0, rect_m=[0, 7.9, 0, 7.0], color=red54)], dormers=[]),
           chimneys=[dict(t_m=4.6, d_m=3.6, top_m=5.8)])
    pale54 = "#dcdccb"
    town26("439564869", "Niski dom w jasnym sidingu, ul. Wojska Polskiego 54C",
           "a low house of one storey in pale grey-cream horizontal siding under a low gable roof of grey sheet, white windows. Seen: the front "
           "between thujas, May 2026; the sides and the back are guesses.",
           dict(wall=pale54, side=pale54, gable=pale54, trim=pale54, plinth="#8f897c", roof="#6f7276", frame=W, door="#6a5040", glass="#4d5a62"),
           eave_m=3.0, plinth_m=.3, walls="timber", anchors=dict(front=[22.9710138, 53.8364900]),
           storeys=[dict(sill_m=.9, height_m=1.2, width_m=.9, bays_t_m=[1.4, 4.9])], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=4.0, rect_m=[0, 6.6, 0, 9.7], color="#6f7276")], dormers=[]))
    cream54 = "#e8e4d4"
    town26("439564855", "Dom w kremowym sidingu za żywopłotem, ul. Wojska Polskiego 54a",
           "a house of one storey and an attic in cream siding under a brown sheet roof, its gable with a small attic window towards the street; "
           "a red brick chimney. Seen: the roof and the gable above a hedge, May 2026; the ground floor, the sides and the back are guesses.",
           dict(wall=cream54, side=cream54, gable=cream54, trim=cream54, plinth="#8f897c", roof="#8a5a4a", frame=W, door="#6a5040", glass="#4d5a62", chimney="#9a4a3a"),
           eave_m=3.6, plinth_m=.35, walls="timber", anchors=dict(front=[22.9709850, 53.8366767]),
           storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.0, bays_t_m=[2.0, 7.5, 10.0]), dict(sill_m=4.6, height_m=.8, width_m=.6, bays_t_m=[8.1])],
           front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.8, rect_m=[4.5, 11.7, 0, 9.1], color="#8a5a4a"),
                                           dict(kind="gable", ridge="parallel", ridge_m=5.0, eave_m=3.2, rect_m=[0, 4.5, 0, 4.7], color="#8a5a4a")], dormers=[]),
           chimneys=[dict(t_m=9.5, d_m=5.5, top_m=7.6)])
    # --- Marii Dąbrowskiej 1, 3 and 5 and the long outbuilding across the street (2024). Frames: t along the eastern front from the
    # south, d westwards (for the outbuilding: along its western front from the north, d eastwards).
    D24 = view("ulica Marii Dąbrowskiej", "2024")
    townd, blockd = writers(out, DATES, D24, "Street front read off Street View")
    mint = "#bcd2a8"
    blocks = rail(.35, 3.15, -1.0, 3.85, 1.0, "#6a3a2a", .12, ends=.95) + rail(.35, 3.15, -1.0, 6.65, 1.0, "#6a3a2a", .12, ends=.95)
    blocks += [slab(.3, 3.2, -1.05, 0, y - .15, y, "#9a968c") for y in (3.85, 6.65)]
    townd("247160651", "Miętowy dom z loggiami, ul. Marii Dąbrowskiej 3",
          "a cube of three storeys in pale mint-green render under a low hipped roof of dark sheet; two balconies one above the other at the "
          "left of the front behind brown rails, windows of two lights beside them, two windows on the raised ground floor, white frames, a "
          "grey base. Seen: the front from the street, 2024; the sides in part; the back is a guess.",
          dict(wall=mint, side=mint, gable=mint, trim=mint, plinth="#8f8c86", roof="#4a4c50", frame=W, door="#6a4a3a", glass="#4d5a62", rail="#6a3a2a"),
          eave_m=9.3, plinth_m=1.0, anchors=dict(front=[22.9715677, 53.8504767]),
          storeys=[dict(sill_m=1.5, height_m=1.3, width_m=1.4, bays_t_m=[1.8, 5.8]), dict(sill_m=4.6, height_m=1.4, width_m=1.4, bays_t_m=[6.0]),
                   dict(sill_m=7.4, height_m=1.4, width_m=1.4, bays_t_m=[6.0]), dict(sill_m=3.95, height_m=2.3, width_m=.9, bays_t_m=[1.6]),
                   dict(sill_m=6.75, height_m=2.3, width_m=.9, bays_t_m=[1.6])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.6, rect_m=[0, 8.9, 0, 9.0], color="#4a4c50")], dormers=[]),
          chimneys=[dict(t_m=5.0, d_m=5.0, top_m=11.4)], blocks=blocks)

    pink = "#e6a890"
    townd("247160660", "Łososiowy dom z balkonem, ul. Marii Dąbrowskiej 1",
          "a cube of two storeys over a raised basement in salmon-pink render under a low hipped roof of grey sheet with two dark chimneys; a "
          "balcony with a rail on the first floor, white windows. Seen: the front from up the street, 2024, past spruces; the sides in part, the "
          "back is a guess.",
          dict(wall=pink, side=pink, gable=pink, trim=pink, plinth="#8f8a84", roof="#6a6c70", frame=W, door="#6a4a3a", glass="#4d5a62", chimney="#5a4a44"),
          eave_m=8.4, plinth_m=1.2, anchors=dict(front=[22.9714588, 53.8503554]),
          storeys=[dict(sill_m=2.0, height_m=1.4, width_m=1.4, bays_t_m=[2.2, 6.6]), dict(sill_m=5.2, height_m=1.4, width_m=1.4, bays_t_m=[6.6]),
                   dict(sill_m=4.8, height_m=2.2, width_m=.9, bays_t_m=[2.2])],
          front=dict(doors=[], balconies=[dict(t_m=2.2, width_m=3.0, level_m=4.75, depth_m=1.0)]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.0, rect_m=[0, 8.8, 0, 10.4], color="#6a6c70")], dormers=[]),
          chimneys=[dict(t_m=3.0, d_m=4.5, top_m=11.0), dict(t_m=6.0, d_m=6.0, top_m=11.0)])
    sil, cinder = "#dedcd4", "#6f6c66"
    blocks = [slab(0, 9.1, -.03, 0, 0, 8.7, sil, pattern="brick")] + [slab(-.1, 9.2, -.5, 0, 3.6, 3.8, "#a4a29a"), slab(-.1, 9.2, -.4, 0, 8.6, 8.9, "#3f3a36")]
    blocks += [x for at in (2.0, 7.0) for x in pane(at, 1.3, 4.6, 6.0, "#7a6a58", 1, glass="#6a5e50", d=-.03)]
    townd("247160646", "Dom z gołych bloczków, ul. Marii Dąbrowskiej 5",
          "an unfinished house of two storeys in bare white sand-lime blocks under a nearly flat roof with a dark edge, a concrete ledge between "
          "the floors, window openings closed with boards, a red-brown garage door on the side. Seen: the front and the southern side, 2024; the "
          "back is a guess.",
          dict(wall=sil, side=sil, gable=sil, trim=sil, plinth="#8f8c86", roof="#3f3a36", frame="#7a6a58", door="#8a3a2a", glass="#6a5e50"),
          eave_m=8.7, plinth_m=.4, walls="brick", anchors=dict(front=[22.9717653, 53.8505904]),
          storeys=[dict(sill_m=1.2, height_m=1.3, width_m=1.3, bays_t_m=[2.0, 7.0])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.3, parts=[dict(kind="flat", rect_m=[0, 9.1, 0, 11.9], color="#3f3a36")], dormers=[]),
          facades=dict(left=dict(plain=True, openings=[dict(at_m=4.0, width_m=1.2, sill_m=4.6, height_m=1.4, frame="#7a6a58")],
                                 doors=[dict(t_m=8.5, width_m=2.6, height_m=2.3, steps=0, color="#8a3a2a")])),
          blocks=blocks)
    blockd("440236238", "Długi budynek gospodarczy z bloczków, przy ul. Marii Dąbrowskiej",
           "a long outbuilding along the street: its northern part of bare white sand-lime blocks, the southern lower part of grey cinder blocks, "
           "under a mono-pitch roof of dark sheet; no windows towards the street. Seen: the street side, 2024; the yard side is a guess.",
           anchors=dict(front=[22.9719807, 53.8504809]), sills_m=[1.0], base_m=.1,
           colors=dict(wall=sil, roof="#4a4440", trim=sil, frame=sil, glass="#5d6a72", plinth="#8f8c86", base=sil, sheet="#4a4440"),
           bodies=[dict(rect_m=[0, 15.0, 0, 7.3], height_m=4.2, color=sil, pattern="brick"), dict(rect_m=[15.0, 28.8, 0, 5.0], height_m=3.2, color=cinder, pattern="brick")],
           stacks=[], blocks=[slab(-.1, 15.1, -.3, 7.4, 4.2, 4.35, "#4a4440"), slab(15.0, 28.9, -.3, 5.1, 3.2, 3.35, "#4a4440")])
    cream7 = "#efe2bf"
    townd("247160654", "Kremowy dom z balkonem na stalowych prętach, ul. Marii Dąbrowskiej 7",
          "a house of two storeys in cream render under a low hipped roof of dark brown sheet; on the first floor a balcony door of two brown "
          "leaves behind a rail of steel bars, brown windows with blinds, a grey base; a hedge of thujas and a dark steel fence before it. Seen: "
          "the front from the south-east, 2024; the back is a guess.",
          dict(wall=cream7, side=cream7, gable=cream7, trim=cream7, plinth="#9a948a", roof="#5a4038", frame="#7a4a30", door="#6a4430", glass="#4d5a62", rail="#b8bcbf"),
          eave_m=7.3, plinth_m=.6, anchors=dict(front=[22.9718785, 53.8507313]),
          storeys=[dict(sill_m=1.0, height_m=1.5, width_m=1.3, bays_t_m=[1.6, 5.6, 8.0]), dict(sill_m=4.4, height_m=1.4, width_m=1.2, bays_t_m=[1.6, 8.0]),
                   dict(sill_m=3.9, height_m=2.3, width_m=1.6, bays_t_m=[5.6])],
          front=dict(doors=[], balconies=[dict(t_m=5.6, width_m=3.6, level_m=3.85, depth_m=1.0)]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.2, rect_m=[0, 8.9, 0, 8.1], color="#5a4038")], dormers=[]),
          chimneys=[dict(t_m=5.5, d_m=4.5, top_m=10.0)])

    # --- Zakątek 1, 3 and 5 (2013, the only year on this lane). Frames: t along the south-eastern front from the south-west.
    Z13 = view("ulica Zakątek", "2013")
    townz, _ = writers(out, DATES, Z13, "Street front read off Street View")
    brick3, rust3 = "#a45a44", "#8a4a3a"
    blocks = rail(4.1, 7.1, -.85, 4.45, .95, "#5a2a22", .13, ends=.85) + [slab(4.0, 7.2, -.9, 0, 4.3, 4.45, "#9a968c")]
    townz("246799401", "Ceglany dom z balkonem na facjacie, ul. Zakątek 3",
          "a house of one storey and an attic in bare red brick (some bricks paler) on a high base of grey pebbledash, under a steep roof of "
          "rust-brown standing-seam sheet; in the middle a wall dormer of the same brick under its own little hipped roof, with a balcony of brown "
          "iron rails before a door of two leaves; below it a wide window of three lights between two narrow ones, white frames; the door at the "
          "right corner. Seen: the front from the lane, 2013; the ends and the back are guesses.",
          dict(wall=brick3, side=brick3, gable=brick3, trim=brick3, plinth="#8a8a86", roof=rust3, frame=W, door="#5a3a2a", glass="#4d5a62", rail="#5a2a22"),
          eave_m=4.4, plinth_m=1.3, walls="brick", anchors=dict(front=[22.9721141, 53.8501440]),
          storeys=[dict(sill_m=1.9, height_m=1.5, width_m=2.4, bays_t_m=[5.6]), dict(sill_m=1.9, height_m=1.5, width_m=1.0, bays_t_m=[2.4, 8.4]),
                   dict(sill_m=4.45, height_m=2.0, width_m=1.3, bays_t_m=[5.6])],
          front=dict(doors=[dict(t_m=9.9, width_m=.9, height_m=2.0, steps=4)], balconies=[],
                     gables=[dict(t0_m=4.0, t1_m=7.2, eave_m=6.6, peak_m=7.4, kind="gable", trim=False, roof_color=rust3)]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.8, rect_m=[0, 11.1, 0, 9.4], color=rust3)], dormers=[]),
          chimneys=[dict(t_m=3.5, d_m=5.0, top_m=9.6)], blocks=blocks)
    beige5 = "#d6cdb8"
    townz("246799383", "Beżowy dom pod brązową blachą, ul. Zakątek 5",
          "a house of one storey and a tall attic in beige render under a gable roof of brown sheet, white windows with a transom, an attic window "
          "in the gable; a row of thujas before it. Seen: the southern gable and the front behind thujas, 2013; the back is a guess.",
          dict(wall=beige5, side=beige5, gable=beige5, trim=beige5, plinth="#8f8a84", roof="#7a4a3a", frame=W, door="#6a4a3a", glass="#4d5a62"),
          eave_m=4.7, plinth_m=.8, anchors=dict(front=[22.9722948, 53.8502984]),
          storeys=[dict(sill_m=1.6, height_m=1.4, width_m=1.3, bays_t_m=[2.2, 5.2, 8.2])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.6, rect_m=[0, 10.3, 0, 8.6], color="#7a4a3a",
                                                gable_windows=dict(count=1, width_m=1.0, height_m=1.2, sill_m=5.4))], dormers=[]),
          chimneys=[dict(t_m=6.0, d_m=4.3, top_m=9.4)])
    cream1 = "#e9e2cc"
    townz("246799399", "Dom w kremowym sidingu na ceglanym cokole, ul. Zakątek 1",
          "a house of two storeys in cream horizontal siding on a base of red brick, under a hipped roof of brown sheet with a brick chimney; a "
          "balcony with a grey rail at the left of the first floor, white windows. Seen: the front past a birch, 2013; the sides and the back are "
          "guesses.",
          dict(wall=cream1, side=cream1, gable=cream1, trim=cream1, plinth="#9a5a44", roof="#6a4a3e", frame=W, door="#6a4a3a", glass="#4d5a62", chimney="#9a5a44"),
          eave_m=6.8, plinth_m=.9, walls="timber", anchors=dict(front=[22.9719478, 53.8500051]),
          storeys=[dict(sill_m=1.6, height_m=1.4, width_m=1.3, bays_t_m=[3.0, 7.6]), dict(sill_m=4.4, height_m=1.4, width_m=1.3, bays_t_m=[7.6]),
                   dict(sill_m=3.9, height_m=2.2, width_m=.9, bays_t_m=[2.6])],
          front=dict(doors=[], balconies=[dict(t_m=2.4, width_m=3.6, level_m=3.85, depth_m=1.0)]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.1, rect_m=[0, 10.5, 0, 9.4], color="#6a4a3e")], dormers=[]),
          chimneys=[dict(t_m=6.5, d_m=4.5, top_m=11.0)])
    peach = "#e8b89a"
    blocks = [slab(.8, 5.0, -1.6, 0, 0, 3.0, peach), slab(.7, 5.1, -1.7, 0, 3.0, 3.15, "#9a8a7a")] + rail(.85, 4.95, -1.62, 3.15, .9, "#2a2a2a", .14, ends=1.5)
    blocks += pane(2.9, 2.0, 1.0, 2.5, W, 3, d=-1.6) + [slab(.8, 5.0, -1.6, 0, 0, .7, "#8a5a44")]
    townz("246799385", "Brzoskwiniowy dom z wykuszem i balkonem, ul. Zakątek 7",
          "a house of one storey and an attic in peach render on a brown base under a steep roof of brown standing-seam sheet; a bay of one storey "
          "stands out at the left with a wide window of three lights and carries a balcony with a black wrought rail and flower boxes, before a "
          "wall dormer with a balcony door; a window of two lights at the right, white frames. Seen: the front from the lane, 2013; the ends and "
          "the back are guesses.",
          dict(wall=peach, side=peach, gable=peach, trim=peach, plinth="#8a5a44", roof="#6a4434", frame=W, door="#6a4a3a", glass="#4d5a62", rail="#2a2a2a"),
          eave_m=4.0, plinth_m=.7, anchors=dict(front=[22.9724515, 53.8504289]),
          storeys=[dict(sill_m=1.1, height_m=1.4, width_m=1.3, bays_t_m=[6.9]), dict(sill_m=3.2, height_m=2.1, width_m=1.0, bays_t_m=[2.9])],
          front=dict(doors=[], balconies=[], gables=[dict(t0_m=1.2, t1_m=4.6, eave_m=5.6, peak_m=6.6, kind="gable", trim=False, roof_color="#6a4434")]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.6, rect_m=[0, 8.9, 0, 9.7], color="#6a4434")], dormers=[]),
          chimneys=[dict(t_m=3.4, d_m=4.0, top_m=8.6)], blocks=blocks)

    return out
