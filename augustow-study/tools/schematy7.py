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
         "246799385": (1965, 1985, "house with a bay and a balcony on it"),
         "246799382": (1975, 1995, "house with its gable to the street and a long balcony"), "246799388": (1970, 1990, "cube of two storeys under a hipped roof"),
         "246799394": (1995, 2015, "house with a terrace and balcony under a glass canopy"), "247160663": (1975, 1995, "house over a garage base with a terrace"),
         "247160661": (1975, 1995, "house of two storeys with a steel-railed balcony"), "247160657": (1970, 1990, "cube of two storeys with a boarded balcony"),
         "247159930": (1995, 2010, "half of a white pair under brown tiles"), "247159924": (1995, 2010, "half of a white pair under brown tiles"),
         "247160719": (1985, 2005, "house of one storey and a tall attic"), "246799402": (1930, 1960, "little timber cottage"),
         "247161232": (1920, 1955, "timber house with its gable to the street"), "247161246": (1930, 1960, "half of an old twin house"),
         "247161235": (1930, 1960, "half of an old twin house"), "247161240": (1990, 2015, "long low outbuilding in siding"),
         "247161237": (1920, 1955, "old cottage under a gable roof"), "247161230": (1975, 1995, "house of two storeys with timber balconies on posts"),
         "247161241": (1920, 1955, "small timber house"),
         "246799396": (1970, 1990, "half of a twin cube with an ornamental balcony"), "246799403": (1965, 1985, "cube with brick corners"),
         "247160721": (1995, 2010, "house with a balcony in its gable over a garage"), "247160720": (1990, 2005, "clinker brick house with a cross gable"),
         "247160649": (1955, 1980, "long house with a wall dormer"), "247160662": (1985, 2000, "house of three storeys with balconies"),
         "247161245": (1990, 2010, "house with two boarded gables under a green roof"),
         "247161234": (1925, 1960, "low boarded house with a glazed veranda"), "247162196": (1925, 1960, "low boarded house with a veranda"),
         "247162206": (1970, 1990, "cube of two storeys under a low hipped roof"), "247162224": (1965, 1990, "low brick house and a cube of two storeys"),
         "247162219": (1920, 1955, "old cottage with its gable to the street"), "247162220": (1930, 1965, "boarded house under a hipped roof"),
         "247162231": (1975, 1995, "house of two storeys under a low hipped roof"), "252115465": (1970, 1985, "cube with balconies across its front"),
         "252114475": (1975, 1995, "house of three storeys with balconies in a recess"), "252115460": (1970, 1990, "house with red window surrounds"),
         "252114470": (1975, 1995, "house with balconies over the entrance"), "252114479": (2000, 2019, "unfinished house of sand-lime blocks"),
         "252114473": (1970, 1985, "cube in horizontal bands of ochre and grey with loggias"),
"252115475": (1970, 1990, "cube of two storeys with red corners"), "252115473": (1975, 1995, "cube with a timber balcony on posts"),
         "252113643": (1960, 1990, "house in siding with a wall dormer and a porch terrace"), "252113627": (1975, 1995, "house of two storeys under red tiles"),
         "252113645": (1975, 1995, "narrow house with a balcony on a front bay"), "252113646": (1975, 1995, "house of three storeys with a balcony"),
         "252113647": (2020, 2024, "new house in place of a cottage last seen in June 2019"), "252113641": (1975, 1990, "half of a twin house with a long balcony"),
         "252113637": (1975, 1990, "half of a twin house with a long balcony"), "247162197": (1975, 1995, "house with a timber balcony under the eaves"),
         "247162213": (1975, 1995, "house of two storeys with an ochre band"), "247162216": (1930, 1965, "low boarded house"),
         "247162227": (1955, 1980, "house with a steep gable to the street"), "247162236": (1975, 1995, "house with a timber veranda over a balustraded terrace"),
         "247162200": (1975, 1995, "house of two storeys with a balcony"),
         "247162210": (2000, 2020, "narrow house with a timber gable and balconies"), "247162205": (1985, 2005, "tall house with its gable to the street"),
         "252119862": (1990, 2010, "house with its gable to the street and a balcony")}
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

    # --- Sadowa 2 and 3 and Cicha 6 (August 2024). Frames: t along the front to Sadowa (west) or Cicha (north-east), left to right.
    S24 = view("ulice Sadowa i Cicha", "2024-08")
    towns, _ = writers(out, DATES, S24, "Street front read off Street View")
    white2, yellow2 = "#f3f1ea", "#ecd58a"
    blocks = [slab(.7, 8.0, -.04, 0, 0, 8.4, yellow2)] + rail(.8, 7.9, -1.05, 3.6, .95, "#c09a40", .12, ends=1.0) + [slab(.7, 8.0, -1.1, 0, 3.45, 3.6, "#d8d4ca")]
    blocks += [slab(8.7, 10.4, 3.6, 7.4, 0, 3.0, white2), slab(8.6, 10.6, 3.4, 7.6, 3.0, 3.2, "#5a4038"), slab(10.4, 10.45, 4.9, 6.1, .9, 3.0, "#5a3a2a")]
    blocks += [slab(10.4, 11.6 - .35 * k, 4.6, 6.4, 0, .3 + .3 * k, "#b0503e") for k in range(3)]
    towns("246799382", "Biało-żółty dom z długim balkonem, ul. Sadowa 2",
          "a house of two storeys under a low gable roof of dark brown sheet, its gable end to the street: white at the corners, yellow between, a "
          "balcony with an ochre rail across nearly the whole first floor; white windows with brown blinds; on the southern side a white porch "
          "with its own flat roof, a brown door and steps of red tiles. Seen: the front and the southern side, August 2024; the back is a guess.",
          dict(wall=white2, side=white2, gable=white2, trim=white2, plinth="#8f8a84", roof="#5a4038", frame=W, door="#5a3a2a", glass="#4d5a62"),
          eave_m=8.6, plinth_m=.6, anchors=dict(front=[22.9734471, 53.8503861]),
          storeys=[dict(sill_m=1.1, height_m=1.4, width_m=1.4, bays_t_m=[2.3, 6.3]), dict(sill_m=3.7, height_m=2.2, width_m=1.0, bays_t_m=[2.3, 6.3])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.9, rect_m=[0, 8.7, 0, 9.3], color="#5a4038")], dormers=[]),
          chimneys=[dict(t_m=4.4, d_m=5.0, top_m=10.8)], blocks=blocks)
    greige = "#c9bfa6"
    towns("246799388", "Szarobeżowa kostka, ul. Sadowa 3",
          "a cube of two storeys in grey-beige render on a dark grey base under a low hipped roof of dark sheet, white windows, three to a floor on "
          "the southern side to Gałczyńskiego. Seen: the street end and the southern side, August 2024; the back is a guess.",
          dict(wall=greige, side=greige, gable=greige, trim=greige, plinth="#6f6a64", roof="#4a4a4c", frame=W, door="#6a4a3a", glass="#4d5a62"),
          eave_m=7.2, plinth_m=.9, anchors=dict(front=[22.9736736, 53.8502837]),
          storeys=[dict(sill_m=1.5, height_m=1.4, width_m=1.3, bays_t_m=[2.0, 6.4]), dict(sill_m=4.6, height_m=1.4, width_m=1.3, bays_t_m=[2.0, 6.4])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=9.5, rect_m=[0, 8.4, 0, 9.1], color="#4a4a4c")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=m, width_m=1.3, sill_m=s, height_m=1.4, frame=W) for m in (1.8, 4.6, 7.4) for s in (1.5, 4.6)])),
          chimneys=[dict(t_m=4.2, d_m=4.6, top_m=10.4)])
    beige6, steel = "#e0d3b4", "#4a4c50"
    blocks = [slab(4.5, 8.9, -1.6, 0, 0, .55, "#4f5052")] + rail(4.6, 8.8, -1.55, .55, .9, steel, .14, ends=1.5)
    blocks += rail(5.0, 8.6, -1.2, 3.55, .95, steel, .12, ends=1.15) + [slab(4.9, 8.7, -1.25, 0, 3.4, 3.55, "#b5b1a8")]
    blocks += [slab(4.8, 8.8, -1.5, 0, 6.6, 6.68, "#9ab0b8"), *(slab(t - .06, t + .06, -1.5, -1.38, 3.55, 6.6, steel) for t in (4.9, 8.7)),
               *(slab(4.8, 8.8, -1.5 + .5 * k, -1.44 + .5 * k, 6.5, 6.6, steel) for k in range(3))]
    blocks += [slab(-6.0, 0, .3, 6.3, 2.45, 2.65, "#4a3a30"), *(slab(t, t + .14, d, d + .14, 0, 2.45, "#4a3a30") for t in (-5.9, -3.0) for d in (.35, 6.1))]
    towns("246799394", "Beżowy dom z tarasem i balkonem pod szklanym daszkiem, ul. Cicha 6",
          "a house of two storeys in beige render under a low gable roof of dark sheet; on the right of the front a terrace of dark grey boards "
          "with a steel rail and flower boxes, above it a balcony with a steel rail under a glass canopy on a dark steel frame; white windows; a "
          "carport of dark-stained timber with a flat roof at the left. Seen: the front from Sadowa, August 2024; the sides in part, the back is a guess.",
          dict(wall=beige6, side=beige6, gable=beige6, trim=beige6, plinth="#8f8a84", roof="#4a4a4c", frame=W, door="#6a4a3a", glass="#4d5a62", rail=steel),
          eave_m=7.4, plinth_m=.5, anchors=dict(front=[22.9733655, 53.8501980]),
          storeys=[dict(sill_m=1.0, height_m=1.4, width_m=1.3, bays_t_m=[2.4]), dict(sill_m=4.2, height_m=1.4, width_m=1.3, bays_t_m=[2.4]),
                   dict(sill_m=.6, height_m=2.2, width_m=1.6, bays_t_m=[6.7]), dict(sill_m=3.6, height_m=2.2, width_m=1.6, bays_t_m=[6.7])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=9.2, rect_m=[0, 9.8, 0, 8.2], color="#4a4a4c")], dormers=[]),
          chimneys=[dict(t_m=3.5, d_m=4.0, top_m=10.0)], blocks=blocks)

    # --- Marii Dąbrowskiej 11, 13 and 15 (June 2019). Frames: t along the eastern front from the south, d westwards.
    D19 = view("ulica Marii Dąbrowskiej", "2019-06")
    townd19, _ = writers(out, DATES, D19, "Street front read off Street View")
    cream13, brown13 = "#ece0bc", "#4a3028"
    blocks = [slab(0, 8.1, -.05, 0, 0, 1.7, "#9a4a3a", pattern="brick"), slab(4.6, 7.4, -.08, 0, .05, 1.65, "#6a4430")]
    blocks += [slab(0, 8.1, -1.4, 0, 1.55, 1.7, "#b5b1a8")] + rail(.1, 8.0, -1.35, 1.7, .95, "#3a3c40", .14, ends=1.3)
    blocks += [slab(0, 8.1, -1.1, 0, 4.55, 4.7, "#b5b1a8")] + rail(.1, 8.0, -1.05, 4.7, .95, "#7a3a2a", .12, ends=1.0)
    blocks += stairs(-1.6, -.2, 1.7, 7, "#a09a90", d=-1.4) + rail(-1.6, -.2, -1.45, 1.7, .9, "#3a3c40", .2)
    townd19("247160663", "Kremowy dom z dwoma balkonami nad garażem, ul. Marii Dąbrowskiej 13",
            "a house of two storeys in cream render over a base of red brick with a brown garage door, under a low hipped roof of dark brown "
            "sheet; across the front a terrace with a dark steel rail reached by an outside stair at the left, and above it a balcony with a "
            "red-brown rail; white windows. Seen: the front from the street, June 2019; the sides and the back are guesses.",
            dict(wall=cream13, side=cream13, gable=cream13, trim=cream13, plinth="#9a4a3a", roof=brown13, frame=W, door="#6a4430", glass="#4d5a62"),
            eave_m=7.8, plinth_m=.4, anchors=dict(front=[22.9723629, 53.8511163]),
            storeys=[dict(sill_m=2.6, height_m=1.4, width_m=1.3, bays_t_m=[6.0]), dict(sill_m=1.75, height_m=2.2, width_m=1.0, bays_t_m=[2.4]),
                     dict(sill_m=4.75, height_m=2.2, width_m=1.0, bays_t_m=[2.4]), dict(sill_m=5.6, height_m=1.4, width_m=1.3, bays_t_m=[6.0])],
            front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=10.0, rect_m=[0, 8.1, 0, 11.5], color=brown13)], dormers=[]),
            chimneys=[dict(t_m=4.0, d_m=6.0, top_m=10.8)], blocks=blocks)
    cream15 = "#efe6c8"
    blocks = rail(4.4, 8.0, -1.05, 4.0, .95, "#2e3034", .14, ends=1.0) + [slab(4.3, 8.1, -1.1, 0, 3.85, 4.0, "#b5b1a8")]
    townd19("247160661", "Kremowy dom z balkonem na stalowych prętach, ul. Marii Dąbrowskiej 15",
            "a house of two storeys in cream render under a hipped roof of brown sheet; a balcony with a dark steel rail at the right of the "
            "first floor, white windows. Seen: the front past a hedge of thujas, June 2019; the sides and the back are guesses.",
            dict(wall=cream15, side=cream15, gable=cream15, trim=cream15, plinth="#8f8a84", roof="#5a3a30", frame=W, door="#6a4430", glass="#4d5a62"),
            eave_m=6.6, plinth_m=.5, anchors=dict(front=[22.9724925, 53.8512379]),
            storeys=[dict(sill_m=1.0, height_m=1.4, width_m=1.3, bays_t_m=[2.2, 6.2]), dict(sill_m=4.3, height_m=1.4, width_m=1.3, bays_t_m=[2.2]),
                     dict(sill_m=4.0, height_m=2.2, width_m=1.0, bays_t_m=[6.2])],
            front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=8.7, rect_m=[0, 8.4, 0, 13.3], color="#5a3a30")], dormers=[]),
            chimneys=[dict(t_m=4.0, d_m=6.5, top_m=9.5)], blocks=blocks)
    yellow11 = "#e8cf86"
    blocks = rail(1.2, 6.7, -1.0, 4.0, 1.0, "#5a3a2a", .12, ends=.95) + [slab(1.1, 6.8, -1.05, 0, 3.85, 4.0, "#8f8a84")]
    blocks += [slab(0, 7.9, -.06, 0, 0, 1.2, "#9a4a36")] + stairs(.6, 1.8, 1.2, 6, "#9a4a36", d=-1.4) + rail(.5, .6, -1.4, 1.2, .9, "#5a3a2a", .1)
    townd19("247160657", "Żółty dom z drewnianym balkonem, ul. Marii Dąbrowskiej 11",
            "a house of two storeys in warm yellow render under a low roof of brown sheet; a balcony with a rail of brown steel bars across the "
            "middle of the first floor, a base faced in red brick with steps up at the left, white windows. Seen: the front from up the street, June 2019, past a fence; the sides and the back are "
            "guesses.",
            dict(wall=yellow11, side=yellow11, gable=yellow11, trim=yellow11, plinth="#8f8a84", roof="#5a3a30", frame=W, door="#6a4430", glass="#4d5a62"),
            eave_m=7.6, plinth_m=.7, anchors=dict(front=[22.9722952, 53.8510571]),
            storeys=[dict(sill_m=1.2, height_m=1.4, width_m=1.3, bays_t_m=[2.2, 5.8]), dict(sill_m=4.0, height_m=2.2, width_m=1.6, bays_t_m=[3.95])],
            front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=9.8, rect_m=[0, 7.9, 0, 11.5], color="#5a3a30")], dormers=[]),
            chimneys=[dict(t_m=4.0, d_m=5.0, top_m=10.6)], blocks=blocks)

    # --- Ukośna 2B and the house south of it, a white pair under brown tiles (2013). Frames: t along the western front from the north.
    U13 = view("ulica Ukośna", "2013")
    townu, _ = writers(out, DATES, U13, "Street front read off Street View")
    whiteu, tileu, brownu = "#f2efe8", "#6a3a2c", "#6a4430"
    blocks = [slab(2.9, 5.1, -1.2, 0, 2.95, 3.05, brownu), *(slab(t - .07, t + .07, -1.15, -1.0, 1.2, 2.95, brownu) for t in (3.0, 5.0))]
    blocks += [slab(5.6, 7.4, -.06, 0, .1, 1.15, brownu)] + stairs(3.2, 4.8, 1.2, 5, "#a09a90", d=-1.2)
    townu("247159930", "Biały dom pod brązową dachówką z gankiem w szczycie, ul. Ukośna 2B",
          "the northern half of a white pair under a roof of brown tiles: one storey and an attic over a raised base with a brown garage door, "
          "a little gabled porch on brown posts before the door with steps, a cross gable over it with a window, brown frames, roof windows. Seen: "
          "the western front from the lane, 2013; the ends and the back are guesses.",
          dict(wall=whiteu, side=whiteu, gable=whiteu, trim=whiteu, plinth="#9a948a", roof=tileu, frame=brownu, door="#4a3028", glass="#4d5a62"),
          eave_m=4.4, plinth_m=1.2, anchors=dict(front=[22.9729562, 53.8516088]),
          storeys=[dict(sill_m=2.0, height_m=1.3, width_m=1.0, bays_t_m=[1.5]), dict(sill_m=2.0, height_m=1.3, width_m=1.8, bays_t_m=[7.4])],
          front=dict(doors=[dict(t_m=4.0, width_m=1.0, height_m=2.1, steps=0)], balconies=[],
                     gables=[dict(t0_m=2.4, t1_m=5.6, eave_m=4.4, peak_m=7.0, kind="gable", trim=False, roof_color=tileu, window=dict(width_m=1.0, height_m=1.2, sill_m=5.0))]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=9.2, rect_m=[0, 9.1, 0, 11.4], color=tileu)], dormers=[]),
          chimneys=[dict(t_m=6.5, d_m=6.0, top_m=10.0)],
          blocks=blocks + [slab(6.2 + .9 * k, 6.9 + .9 * k, 2.0, 3.0, 6.0, 6.1, "#3f4a52") for k in range(2)])
    blocks = [slab(4.6, 9.4, -1.7, 0, 3.0, 3.12, brownu), *(slab(t - .08, t + .08, -1.62, -1.46, 1.2, 3.0, brownu) for t in (4.8, 9.2))]
    blocks += [slab(.8, 3.6, -.06, 0, .1, 1.15, brownu)] + stairs(5.6, 8.2, 1.2, 5, "#a09a90", d=-1.7) + rail(5.5, 5.6, -1.7, 1.2, .9, "#3a3c40", .1)
    townu("247159924", "Biały dom pod brązową dachówką z dużym szczytem, przy ul. Ukośnej (bez numeru)",
          "the southern half of the white pair: a big cross gable with a wide window in it over a porch roofed on brown timber posts, a brown door "
          "up steps with steel rails, a window of two lights at the left, a brown garage door in the raised base. Seen: the western front from the "
          "lane, 2013; the ends and the back are guesses.",
          dict(wall=whiteu, side=whiteu, gable=whiteu, trim=whiteu, plinth="#9a948a", roof=tileu, frame=brownu, door="#4a3028", glass="#4d5a62"),
          eave_m=4.4, plinth_m=1.2, anchors=dict(front=[22.9728949, 53.8515369]),
          storeys=[dict(sill_m=2.0, height_m=1.3, width_m=1.6, bays_t_m=[2.3])],
          front=dict(doors=[dict(t_m=7.0, width_m=1.1, height_m=2.2, steps=0)], balconies=[],
                     gables=[dict(t0_m=4.4, t1_m=9.6, eave_m=4.4, peak_m=8.6, kind="gable", trim=False, roof_color=tileu, window=dict(width_m=1.6, height_m=1.5, sill_m=5.0))]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=9.6, rect_m=[0, 9.6, 0, 11.4], color=tileu)], dormers=[]),
          chimneys=[dict(t_m=2.5, d_m=6.0, top_m=10.4)], blocks=blocks)
    white4 = "#f1eee6"
    townd19("247160719", "Biały dom pod stromą dachówką, ul. Marii Dąbrowskiej 4",
            "a house of one storey and a tall attic in white render under a steep roof of brown tiles, its northern gable towards the corner with "
            "a balcony behind dark rails and the top of the gable boarded in brown timber. Seen: the northern gable and the roof above a hedge and "
            "a spruce, June 2019; the front windows, the southern end and the back are guesses.",
            dict(wall=white4, side=white4, gable=white4, trim=white4, plinth="#8f8a84", roof="#6a3a2c", frame=W, door="#6a4430", glass="#4d5a62"),
            eave_m=5.6, plinth_m=.6, anchors=dict(front=[22.9724999, 53.8509282]),
            storeys=[dict(sill_m=1.1, height_m=1.4, width_m=1.3, bays_t_m=[2.5, 5.5, 8.5])], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.7, rect_m=[0, 10.9, 0, 9.8], color="#6a3a2c")], dormers=[]),
            facades=dict(left=dict(openings=[dict(at_m=4.9, width_m=1.6, sill_m=6.0, height_m=2.0, frame=W), dict(at_m=3.0, width_m=1.2, sill_m=1.1, height_m=1.4, frame=W)],
                                   balconies=[dict(t_m=4.9, width_m=3.2, level_m=5.9, depth_m=1.0)])),
            chimneys=[dict(t_m=6.0, d_m=5.0, top_m=11.4)],
            blocks=[slab(-.05, 0, 2.6, 7.2, 8.4, 10.0, "#6a4430", pattern="timber")])
    green2, maroon = "#3f8a5a", "#8a2e3a"
    townz("246799402", "Zielony drewniany domek pod malinową blachą, ul. Cicha 2",
          "a little timber cottage of one storey, its horizontal boards painted green, under a gable roof of raspberry-red sheet with its eaves to "
          "the lane; a white window of two lights. Seen: the western side across a vegetable garden from Zakątek, 2013; the other sides are guesses.",
          dict(wall=green2, side=green2, gable=green2, trim=green2, plinth="#7a7470", roof=maroon, frame=W, door="#5a3a2a", glass="#4d5a62"),
          eave_m=2.7, plinth_m=.3, walls="timber", anchors=dict(front=[22.9721586, 53.8499496]),
          storeys=[dict(sill_m=.9, height_m=1.2, width_m=1.0, bays_t_m=[2.0, 5.6])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=4.8, rect_m=[0, 7.5, 0, 6.0], color=maroon)], dormers=[]),
          chimneys=[dict(t_m=4.5, d_m=3.0, top_m=5.6)])

    # --- Kręta 1, 2, 3 and 5 (2024). Frames: t along the street front, left to right as seen from the street.
    K24 = view("ulica Kręta", "2024")
    townk, blockk = writers(out, DATES, K24, "Street front read off Street View")
    green1, red1 = "#6aa88c", "#9a4a3a"
    townk("247161232", "Zielony drewniany dom szczytem do ulicy, ul. Kręta 1",
          "a timber house of one storey and an attic, its horizontal boards painted mint green, its gable to the bend of the street under a roof "
          "of red-brown sheet; two windows below and one in the gable in grey-white frames, a brick chimney, a lower wing behind on the right, a "
          "fence and porch of brown boards at the left. Seen: the gable end and the southern side, 2024; the back is a guess.",
          dict(wall=green1, side=green1, gable=green1, trim="#e8e8e0", plinth="#7a7470", roof=red1, frame="#e8e8e0", door="#6a4430", glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.6, plinth_m=.4, walls="timber", anchors=dict(front=[22.9673002, 53.8522219]),
          storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.0, bays_t_m=[2.2, 5.0])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.8, rect_m=[0, 7.2, 0, 12.0], color=red1,
                                               gable_windows=dict(count=1, width_m=.8, height_m=1.0, sill_m=4.3)),
                                          dict(kind="gable", ridge="parallel", eave_m=3.0, ridge_m=5.0, rect_m=[7.2, 12.0, 7.4, 12.0], color=red1)], dormers=[]),
          chimneys=[dict(t_m=3.6, d_m=6.0, top_m=7.6)],
          blocks=[slab(-2.6, 0, -.5, 3.0, 0, 1.9, "#6a4430", pattern="timber")])
    peb = "#b3ab9b"
    townk("247161246", "Lewa połowa starego bliźniaka pod srebrną blachą, ul. Kręta 3",
          "the western half of an old twin house of one storey in grey-beige pebbledash under a roof of silver sheet, its eaves to the street; a "
          "window of three lights with a transom and a white door of two leaves with a glazed top. Seen: the front from the street, 2024; the long "
          "side and the back are guesses.",
          dict(wall=peb, side=peb, gable=peb, trim=peb, plinth="#8f8a84", roof="#b8bcbf", frame=W, door=W, glass="#4d5a62"),
          eave_m=3.5, plinth_m=.4, anchors=dict(front=[22.9673837, 53.8521383]),
          storeys=[dict(sill_m=.9, height_m=1.5, width_m=1.4, bays_t_m=[2.0])],
          front=dict(doors=[dict(t_m=4.6, width_m=1.3, height_m=2.2, steps=1)], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.4, rect_m=[0, 6.3, 0, 11.3], color="#b8bcbf")], dormers=[]),
          chimneys=[dict(t_m=4.0, d_m=5.0, top_m=7.3)])
    townk("247161235", "Prawa połowa starego bliźniaka pod szarą blachą, ul. Kręta 5",
          "the eastern half of the old twin house in grey-beige pebbledash under a roof of darker grey sheet, its eaves to the street; a wide "
          "window of three lights with a transom in a white frame, a small window low in the base. Seen: the front from the street, 2024; the long "
          "side and the back are guesses.",
          dict(wall=peb, side=peb, gable=peb, trim=peb, plinth="#8f8a84", roof="#7f8488", frame=W, door="#6a4430", glass="#4d5a62"),
          eave_m=3.5, plinth_m=.4, anchors=dict(front=[22.9674662, 53.8521143]),
          storeys=[dict(sill_m=.9, height_m=1.5, width_m=1.8, bays_t_m=[3.6])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.4, rect_m=[0, 7.1, 0, 11.6], color="#7f8488")], dormers=[]))
    sid2 = "#eceae4"
    blockk("247161240", "Długi budynek w białym sidingu, ul. Kręta 2",
           "a long low building clad in white horizontal siding under a mono-pitch roof of dark brown sheet with a deep fascia, no windows towards "
           "the street; thujas along a steel fence before it. Seen: the street side, 2024; the yard side is a guess.",
           anchors=dict(front=[22.9673691, 53.8520796]), sills_m=[1.0], base_m=.1,
           colors=dict(wall=sid2, roof="#4a3028", trim=sid2, frame=sid2, glass="#5d6a72", plinth="#9a968d", base=sid2, sheet="#4a3028"),
           bodies=[dict(rect_m=[0, 10.0, 0, 9.7], height_m=2.9, color=sid2, pattern="timber")], stacks=[],
           blocks=[slab(-.3, 10.3, -.4, 10.0, 2.9, 3.15, "#4a3028")])
    white13, teal = "#eeede6", "#5aa8a8"
    blocks = [slab(0, 8.4, -.12, 0, 3.15, 3.4, teal)]
    blocks += [slab(t, t + .1, -2.6 + e, -2.5 + e, 0, 1.3, teal) for t in (9.1, 9.8) for e in (0, .6)]
    blocks += [slab(9.0, 10.0, -2.7, -1.8, 1.3, 2.1, "#bcd8e0"), slab(8.95, 10.05, -2.75, -1.75, 2.1, 2.2, teal), slab(9.3, 9.7, -2.4, -2.1, 2.2, 2.45, teal)]
    townk("247161237", "Stary biały domek z kapliczką przy płocie, ul. Kręta 13",
          "an old cottage of one storey in white render, now greying, under a gable roof of grey corrugated sheet with an attic window in its eastern end, a band of teal paint under the eaves, two "
          "windows of two lights and a transom in white frames, a brick chimney; by the fence on the right a little wayside shrine, a glazed box "
          "on four teal posts under its own roof. Seen: the front from the street and the eastern gable from further down, 2024; the western end and the back are guesses.",
          dict(wall=white13, side=white13, gable=white13, trim=white13, plinth="#9a948a", roof="#8f9290", frame=W, door="#5a6a6a", glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.4, plinth_m=.4, anchors=dict(front=[22.9681393, 53.8518942]),
          storeys=[dict(sill_m=.9, height_m=1.5, width_m=1.3, bays_t_m=[3.2, 6.3])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.8, rect_m=[0, 8.4, 0, 7.6], color="#8f9290",
                                               gable_windows=dict(count=1, width_m=.8, height_m=.9, sill_m=4.0))], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=3.0, width_m=1.0, sill_m=.9, height_m=1.3, frame="#6a4430")])),
          chimneys=[dict(t_m=4.6, d_m=3.0, top_m=6.6)], blocks=blocks)
    yellow11k, wood = "#ecd9a0", "#7a4a2a"
    blocks = []
    for level, deep in ((.9, 1.6), (3.6, 1.4)):
        blocks += [slab(.3, 7.0, -deep, 0, level - .15, level, wood)] + rail(.4, 6.9, -deep + .05, level, .95, wood, .12, ends=deep - .1)
    blocks += [slab(t - .09, t + .09, -1.55, -1.37, 0, 3.6, wood) for t in (.45, 3.6, 6.85)]
    townk("247161230", "Żółty dom z drewnianymi balkonami na słupach, ul. Kręta 11",
          "a house of two storeys and an attic in pale yellow render, its gable with a small window to the street under a brown roof; across the "
          "left two thirds of the front a terrace and a balcony above it, both with rails of brown timber, carried on brown posts; white windows. "
          "Seen: the front from the street over a fence, 2024; the sides and the back are guesses.",
          dict(wall=yellow11k, side=yellow11k, gable=yellow11k, trim=yellow11k, plinth="#a05a40", roof="#5a3a30", frame=W, door="#6a4430", glass="#4d5a62"),
          eave_m=6.2, plinth_m=.9, anchors=dict(front=[22.9680171, 53.8520494]),
          storeys=[dict(sill_m=1.0, height_m=2.2, width_m=1.6, bays_t_m=[2.0, 5.2]), dict(sill_m=3.7, height_m=2.2, width_m=1.4, bays_t_m=[2.0, 5.2]),
                   dict(sill_m=1.7, height_m=1.4, width_m=1.2, bays_t_m=[8.3]), dict(sill_m=4.4, height_m=1.4, width_m=1.2, bays_t_m=[8.3])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.5, rect_m=[0, 9.5, 0, 13.0], color="#5a3a30",
                                               gable_windows=dict(count=1, width_m=1.2, height_m=1.0, sill_m=7.4))], dormers=[]),
          chimneys=[dict(t_m=3.0, d_m=6.0, top_m=11.2)], blocks=blocks)
    honey = "#b98c4e"
    townk("247161241", "Drewniany dom w miodowych deskach, ul. Kręta 7",
          "a small timber house of one storey and an attic, its horizontal boards in a honey-coloured varnish, under a gable roof of red-brown "
          "sheet with its eaves to the street; white windows; a brown plank fence and a red mesh fence before it. Seen: the western gable and the "
          "street side from up the street, 2024; the eastern end and the back are guesses.",
          dict(wall=honey, side=honey, gable=honey, trim="#8a6a3e", plinth="#7a7470", roof="#9a4a3a", frame=W, door="#6a4430", glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.4, plinth_m=.4, walls="timber", anchors=dict(front=[22.9676429, 53.8520604]),
          storeys=[dict(sill_m=1.0, height_m=1.2, width_m=1.0, bays_t_m=[4.6, 6.6])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.2, rect_m=[0, 8.6, 0, 6.3], color="#9a4a3a",
                                               gable_windows=dict(count=1, width_m=.8, height_m=.9, sill_m=4.0))], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=3.1, width_m=1.0, sill_m=1.0, height_m=1.2, frame=W)])),
          chimneys=[dict(t_m=4.0, d_m=3.4, top_m=7.0)])

    # --- Sadowa 4 and 5 from Garncarska (2024). Frames: t left to right as seen from Garncarska.
    G24 = view("ulica Garncarska", "2024")
    townG, _ = writers(out, DATES, G24, "Street front read off Street View")
    beige4, orange = "#ddd0b4", "#b0582e"
    blocks = [slab(.2, 4.4, -1.3, 0, 3.35, 3.5, "#9a948a")] + rail(.25, 4.35, -1.25, 3.5, .95, orange, .12, ends=1.2)
    blocks += stairs(5.4, 6.6, 1.0, 5, "#a09a90", d=-1.6) + rail(5.3, 5.4, -1.6, .2, .9, orange, .1)
    townG("246799396", "Beżowa połowa bliźniaka z ażurowym balkonem, ul. Sadowa 4",
          "the eastern half of a twin cube of two storeys in beige render over a raised base, its windows in orange-brown frames, a balcony with "
          "an ornamental red-brown rail before the upper floor over the glazed entrance, steps up from the side with rails; a low hipped roof "
          "edged in red sheet; a red-brown fence of patterned panels before it. Seen: the south-western front from Garncarska, 2024; the other "
          "half is Sadowa 3; the back is a guess.",
          dict(wall=beige4, side=beige4, gable=beige4, trim=beige4, plinth="#a89c86", roof="#7a3a2c", frame=orange, door="#6a4430", glass="#4d5a62"),
          eave_m=8.4, plinth_m=1.0, anchors=dict(front=[22.9737866, 53.8502417]),
          storeys=[dict(sill_m=1.8, height_m=1.5, width_m=1.8, bays_t_m=[7.6]), dict(sill_m=4.6, height_m=1.5, width_m=1.9, bays_t_m=[2.3, 7.6])],
          front=dict(doors=[dict(t_m=2.3, width_m=2.2, height_m=2.3, steps=0)], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.0, rect_m=[0, 9.9, 0, 9.1], color="#7a3a2c")], dormers=[]),
          chimneys=[dict(t_m=5.5, d_m=4.5, top_m=10.8)], blocks=blocks)
    grey5, brick5 = "#c9c6bd", "#9a4a36"
    blocks = [slab(a, b, -.08, 0, 1.0, 8.0, brick5) for a, b in ((0, .45), (7.65, 8.1))]
    blocks += [slab(6.0, 7.8, -1.1, 0, 3.6, 3.75, "#8f8a84")] + rail(6.05, 7.75, -1.05, 3.75, .95, "#6a4430", .12, ends=1.0)
    blocks += stairs(6.2, 7.6, 1.0, 5, "#a09a90", d=-1.6)
    townG("246799403", "Szara kostka z ceglanymi narożnikami, ul. Sadowa 5",
          "a cube of two storeys in pale grey render scored like blocks, its corners picked out in red brick, under a hipped roof of red-brown "
          "sheet with two brick chimneys; white windows, a brown door up steps on the right with a small balcony over it; the northern side has a "
          "column of small windows. Seen: the western front and the northern side from Garncarska, 2024; the other sides are guesses.",
          dict(wall=grey5, side=grey5, gable=grey5, trim=grey5, plinth="#7a756e", roof="#8a3a2c", frame=W, door="#6a4430", glass="#4d5a62", chimney=brick5),
          eave_m=7.6, plinth_m=1.0, anchors=dict(front=[22.9740394, 53.8502054]),
          storeys=[dict(sill_m=1.9, height_m=1.4, width_m=1.3, bays_t_m=[2.0, 4.6]), dict(sill_m=4.8, height_m=1.4, width_m=1.3, bays_t_m=[2.0, 4.6])],
          front=dict(doors=[dict(t_m=6.9, width_m=1.0, height_m=2.2, steps=0)], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=10.3, rect_m=[0, 8.1, 0, 9.0], color="#8a3a2c")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=3.0, width_m=.6, sill_m=s, height_m=.9, frame=W) for s in (1.9, 4.2, 6.2)]
                                 + [dict(at_m=6.0, width_m=1.2, sill_m=s, height_m=1.4, frame=W) for s in (1.9, 4.8)])),
          chimneys=[dict(t_m=2.6, d_m=4.5, top_m=11.2), dict(t_m=5.4, d_m=4.5, top_m=11.2)], blocks=blocks)

    # --- Marii Dąbrowskiej 2 (2019) and 2A (2024). Frames: t left to right as seen from the street.
    cream2a, dark = "#ece2c8", "#3a3c40"
    blocks = [slab(.3, 6.0, -.9, 0, 4.1, 4.25, "#8f8a84")] + rail(.35, 5.95, -.85, 4.25, .95, dark, .1, ends=.8)
    blocks += [slab(6.3, 10.6, .9, 2.1, 1.35, 1.5, "#7a5a44")] + rail(6.4, 10.5, .95, 1.5, .9, dark, .1)
    blocks += stairs(5.4, 6.3, 1.4, 6, "#9a7058", d=.5)
    townd("247160721", "Kremowy dom z balkonem w szczycie, ul. Marii Dąbrowskiej 2A",
          "a house of one storey and an attic in cream render over a raised base with a brown garage door, its gable to the street with a "
          "balcony on a dark rail under a deep boarded soffit, a wide window of two lights in brown frames below; set back on the right a "
          "brown door up brick steps and a terrace with a dark rail over the garage; a roof of brown tiles with a roof window. Seen: the "
          "front from the street, 2024; the sides and the back are guesses.",
          dict(wall=cream2a, side=cream2a, gable=cream2a, trim=cream2a, plinth="#8a6a54", roof="#5a3428", frame="#6a4430", door="#6a4430", glass="#4d5a62"),
          eave_m=4.4, plinth_m=1.4, anchors=dict(front=[22.9721601, 53.8506433]),
          storeys=[dict(sill_m=2.1, height_m=1.6, width_m=2.4, bays_t_m=[3.0]), dict(sill_m=4.3, height_m=1.9, width_m=1.6, bays_t_m=[3.0])],
          front=dict(doors=[dict(t_m=5.0, width_m=1.0, height_m=2.2, steps=0)], balconies=[]),
          roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.0, rect_m=[0, 6.3, 0, 11.2], color="#5a3428"),
                                          dict(kind="gable", ridge="parallel", ridge_m=8.3, rect_m=[6.3, 10.6, 2.1, 11.2], color="#5a3428")], dormers=[]),
          chimneys=[dict(t_m=8.0, d_m=7.0, top_m=9.6)],
          blocks=blocks + [slab(7.2, 9.4, 2.05, 2.1, .1, 1.3, "#4a3028"), *pane(8.4, 1.4, 1.9, 3.4, "#6a4430", d=2.1)])
    clink, cream2 = "#c98a52", "#ead8b0"
    blocks = [slab(.6, 4.6, -1.1, 0, 3.6, 3.75, "#8f8a84")] + rail(.65, 4.55, -1.05, 3.75, .95, dark, .1, ends=1.0)
    blocks += [slab(6.2, 10.0, -1.4, 0, 1.2, 1.35, "#8f8a84")] + rail(6.25, 9.95, -1.35, 1.35, .9, "#6a4430", .1, ends=1.3)
    blocks += stairs(5.0, 6.2, 1.2, 5, "#a09a90", d=-1.4)
    townd19("247160720", "Dom z żółtej cegły klinkierowej ze szczytem i balkonem, ul. Marii Dąbrowskiej 2",
            "a house of one storey and an attic faced in orange-yellow clinker brick under a roof of brown tiles, a cross gable on the left "
            "with its top in cream render and a balcony on a dark rail before it, a window of three lights below; on the right a terrace with "
            "brown rails reached by steps; a timber shelter with solar panels on its roof stands by the gate. Seen: the front from the street, "
            "June 2019; the sides and the back are guesses.",
            dict(wall=clink, side=clink, gable=cream2, trim=clink, plinth="#8f8a84", roof="#5a3428", frame=W, door="#6a4430", glass="#4d5a62"),
            eave_m=4.0, plinth_m=1.2, anchors=dict(front=[22.9723427, 53.8507700]),
            storeys=[dict(sill_m=2.0, height_m=1.4, width_m=1.9, bays_t_m=[2.6, 7.0, 9.0]), dict(sill_m=3.8, height_m=2.0, width_m=1.6, bays_t_m=[2.6])],
            front=dict(doors=[dict(t_m=5.6, width_m=1.0, height_m=2.2, steps=0)], balconies=[],
                       gables=[dict(t0_m=-.1, t1_m=5.3, eave_m=4.0, peak_m=8.6, kind="gable", trim=False, roof_color="#5a3428")]),
            roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=9.0, rect_m=[0, 10.6, 0, 9.2], color="#5a3428")], dormers=[]),
            chimneys=[dict(t_m=7.5, d_m=4.6, top_m=10.0)], blocks=blocks)
    ochre9 = "#e6c88c"
    townd19("247160649", "Żółty dom z lukarną ścienną i deskowym balkonem w szczycie, ul. Marii Dąbrowskiej 9",
            "a long house of one storey and an attic in warm yellow render under a gable roof of dark brown sheet, its eaves to the street with a "
            "wall dormer in the middle holding a window in brown frames; white windows with roller shutters below; on the north-eastern gable a "
            "balcony with a rail of brown boards over the door. Seen: the front close by and the north-eastern gable from up the street, June "
            "2019; the south-western end and the back are guesses.",
            dict(wall=ochre9, side=ochre9, gable=ochre9, trim=ochre9, plinth="#7a5a44", roof="#4a3a34", frame=W, door="#6a4430", glass="#4d5a62"),
            eave_m=4.2, plinth_m=.4, anchors=dict(front=[22.9721484, 53.8508666]),
            storeys=[dict(sill_m=1.0, height_m=1.4, width_m=1.2, bays_t_m=[2.4, 6.6, 10.6])],
            front=dict(doors=[], balconies=[],
                       gables=[dict(t0_m=5.2, t1_m=8.0, eave_m=6.2, peak_m=6.9, kind="gable", trim=False, roof_color="#4a3a34",
                                    window=dict(width_m=1.3, height_m=1.2, sill_m=4.6))]),
            roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.5, rect_m=[0, 13.1, 0, 7.8], color="#4a3a34")], dormers=[]),
            facades=dict(right=dict(openings=[dict(at_m=3.9, width_m=1.0, sill_m=.1, height_m=2.1, frame="#6a4430"),
                                              dict(at_m=3.9, width_m=1.0, sill_m=3.4, height_m=2.0, frame="#6a4430")],
                                    balconies=[dict(t_m=3.9, width_m=2.8, level_m=3.3, depth_m=1.0)])),
            chimneys=[dict(t_m=9.5, d_m=4.0, top_m=8.3)])
    yel17 = "#e8c86a"
    townd19("247160662", "Żółty dom z trzema balkonami pod niskim szczytem, ul. Marii Dąbrowskiej 17",
            "a house of three storeys in yellow render, its low gable to the street under a dark brown boarded soffit and a roof of brown sheet; "
            "balconies on dark steel rails, one on the first floor at the left and two side by side on the second, windows in white and brown "
            "frames, a ground floor in paler render with a glazed door to a hairdresser's (its sign left out); brick gate posts before it. Seen: "
            "the front and the south-western side from the street, June 2019; the back is a guess.",
            dict(wall=yel17, side=yel17, gable=yel17, trim=yel17, plinth="#c9b48e", roof="#4a3028", frame=W, door="#5a4a40", glass="#4d5a62"),
            eave_m=7.9, plinth_m=.8, anchors=dict(front=[22.9725404, 53.8513051]),
            storeys=[dict(sill_m=1.0, height_m=1.5, width_m=1.5, bays_t_m=[6.8]), dict(sill_m=3.6, height_m=1.5, width_m=1.5, bays_t_m=[6.8]),
                     dict(sill_m=6.2, height_m=1.3, width_m=1.3, bays_t_m=[7.2]), dict(sill_m=3.0, height_m=2.2, width_m=1.0, bays_t_m=[1.4, 3.0]),
                     dict(sill_m=5.6, height_m=2.1, width_m=1.0, bays_t_m=[1.8, 4.6])],
            front=dict(doors=[dict(t_m=4.2, width_m=1.4, height_m=2.2, steps=1)],
                       balconies=[dict(t_m=2.2, width_m=3.6, level_m=2.9, depth_m=1.2), dict(t_m=2.0, width_m=2.8, level_m=5.5, depth_m=1.1),
                                  dict(t_m=4.9, width_m=2.4, level_m=5.5, depth_m=1.1)]),
            roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.4, rect_m=[0, 8.3, 0, 13.3], color="#4a3028")], dormers=[]),
            chimneys=[dict(t_m=4.0, d_m=8.0, top_m=10.2)],
            blocks=[slab(-.06, 8.36, -.08, 0, 7.9, 8.5, "#4a3028", pattern="timber"),
                    slab(-1.2, -.6, -4.0, -3.4, 0, 1.6, "#a0503a"), slab(9.0, 9.6, -4.0, -3.4, 0, 1.6, "#a0503a")])

    # Kręta 15, a local gem: two gables of varnished boards with carved trusses under a green roof.
    mint15, timber15, green15, stone15 = "#dfe9e2", "#7a3e2a", "#6f8f72", "#c9b48a"
    blocks = [slab(0, 4.6, -.08, 0, 0, 2.6, stone15), slab(-.3, 4.9, -1.5, 0, 2.55, 2.7, green15)]
    blocks += [slab(t - .07, t + .07, -1.45, -1.31, 0, 2.55, timber15) for t in (-.2, 4.75)]
    blocks += [slab(.3, 4.4, -.95, -.85, 3.3, 4.3, timber15, pattern="timber"), slab(.3, 4.4, -.95, 0, 3.15, 3.3, timber15)]
    blocks += [slab(t - .06, t + .06, -.95, -.85, 3.3, 4.4, timber15) for t in (.35, 4.35)]
    for t0, t1, low, top in ((.2, 4.7, 3.1, 6.9), (7.0, 10.0, 4.4, 6.4)):  # the boarded fronts of the two gables, in strips
        for k in range(10):
            half = (t1 - t0) / 2 * (1 - (k + 1) / 10)
            blocks.append(slab((t0 + t1) / 2 - half - .05, (t0 + t1) / 2 + half + .05, -.05, 0, low + (top - low) * k / 10,
                               low + (top - low) * (k + 1) / 10, timber15))
        blocks.append(slab(t0, t1, -.05, 0, low - 1.3 if low > 4 else low, low, timber15, pattern="timber"))
    blocks += [*pane(2.45, 2.6, 4.3, 5.9, W, d=-.05), *pane(8.5, 1.3, 4.6, 5.8, W, d=-.05)]  # the gable windows over the boards
    for t0, t1, top in ((.2, 4.7, 6.9), (7.0, 10.0, 6.4)):  # the carved king-post trusses in the two gables
        mid = (t0 + t1) / 2
        blocks += [slab(mid - .07, mid + .07, -.16, -.05, top - 1.7, top - .15, "#5a2e1e"), slab(t0 + .6, t1 - .6, -.16, -.05, top - 1.75, top - 1.6, "#5a2e1e")]
    townk("247161245", "Dom z dwoma szczytami z lakierowanych desek pod zieloną blachą, ul. Kręta 15",
          "a house of one storey and an attic in pale mint render under a roof of green standing-seam sheet, two big gables clad in "
          "red-brown varnished boards with carved king-post trusses in their tops: the left one over a balcony with a rail of boards, the right "
          "one round a white window; the left part of the ground floor faced in sandstone under a porch roof of green sheet on timber posts; "
          "white windows with blinds. Seen: the front over a plank fence, 2024; the sides and the back are guesses.",
          dict(wall=mint15, side=mint15, gable=mint15, trim=mint15, plinth="#8f8a84", roof=green15, frame=W, door="#6a4430", glass="#4d5a62", chimney="#9a4a36"),
          eave_m=3.1, plinth_m=.4, anchors=dict(front=[22.9683854, 53.8517942]),
          storeys=[dict(sill_m=.9, height_m=1.4, width_m=1.4, bays_t_m=[1.4, 8.5])],
          front=dict(doors=[dict(t_m=3.3, width_m=1.0, height_m=2.2, steps=0)], balconies=[],
                     gables=[dict(t0_m=.2, t1_m=4.7, eave_m=3.1, peak_m=6.9, kind="gable", trim=False, roof_color=green15,
                                  window=dict(width_m=2.6, height_m=1.6, sill_m=4.3)),
                             dict(t0_m=7.0, t1_m=10.0, eave_m=4.4, peak_m=6.4, kind="gable", trim=False, roof_color=green15,
                                  window=dict(width_m=1.3, height_m=1.2, sill_m=4.6))]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.9, rect_m=[0, 11.9, 0, 15.4], color=green15)], dormers=[]),
          chimneys=[dict(t_m=5.8, d_m=4.5, top_m=7.8)], blocks=blocks)

    # --- Masztowa 5 (2024). Frame: t along the street front from the north.
    M24 = view("ulica Masztowa", "2024")
    townm, _ = writers(out, DATES, M24, "Street front read off Street View")
    white5, roof5 = "#f0efea", "#7a3a30"
    blocks = [*pane(7.0, 1.7, .9, 2.3, W, across=3), *pane(8.9, 1.7, .9, 2.3, W, across=3), slab(6.0, 10.0, -.06, 0, 2.3, 2.45, W)]
    townm("247161234", "Biały dom w deskach z przeszkloną werandą, ul. Masztowa 5",
          "a low house clad in white horizontal boards under a gable roof of red-brown sheet with its eaves to the street, a brick chimney, "
          "white windows of three lights and a glazed veranda in white frames at its southern end, an attic window in the northern gable; a "
          "wing runs back from it. Seen: the front and the northern gable from up the street, 2024; the back wing is a guess.",
          dict(wall=white5, side=white5, gable=white5, trim=white5, plinth="#8f8a84", roof=roof5, frame=W, door="#6a4430", glass="#4d5a62", chimney="#9a4a36"),
          eave_m=2.9, plinth_m=.4, walls="timber", anchors=dict(front=[22.9686888, 53.8516807]),
          storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.5, bays_t_m=[4.0])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.2, rect_m=[2.5, 10.9, 0, 4.7], color=roof5,
                                               gable_windows=dict(count=1, width_m=.7, height_m=.8, sill_m=3.4)),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=5.0, rect_m=[0, 8.0, 3.7, 9.6], color=roof5)], dormers=[]),
          chimneys=[dict(t_m=5.5, d_m=2.4, top_m=6.0)], blocks=blocks)

    # --- Cienista 19 and 10 (2024). Frames: t left to right as seen from the street.
    C24 = view("ulica Cienista", "2024")
    townc, _ = writers(out, DATES, C24, "Street front read off Street View")
    board19, red19 = "#cdbfa2", "#9a2a38"
    blocks = [slab(4.6, 9.1, -.3, 1.9, 2.75, 2.95, red19)]
    blocks += [s for at in (5.6, 6.9, 8.1) for s in pane(at, 1.1, 1.0, 2.2, W, across=2)]
    blocks += [slab(t - .06, t + .06, -.06, .02, .3, 2.75, red19) for t in (4.82, 8.88)]
    townc("247162196", "Dom w beżowych deskach z werandą pod malinową blachą, ul. Cienista 19",
          "a low house clad in grey-beige horizontal boards under a gable roof of raspberry-red sheet with its eaves to the street and a brick "
          "chimney; before it a closed veranda with three windows under its own red roof, corner boards and gutters painted red, a white window "
          "on the right; a red picket fence. Seen: the front from the street, 2024; the ends and the back are guesses.",
          dict(wall=board19, side=board19, gable=board19, trim=red19, plinth="#8f8a84", roof=red19, frame=W, door="#6a4430", glass="#4d5a62", chimney="#9a4a36"),
          eave_m=2.8, plinth_m=.35, walls="timber", anchors=dict(front=[22.9681121, 53.8531326]),
          storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.2, bays_t_m=[1.6, 11.0])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.3, rect_m=[0, 12.9, 1.8, 11.3], color=red19)], dormers=[]),
          chimneys=[dict(t_m=5.5, d_m=6.0, top_m=7.2)], blocks=blocks)
    grey10 = "#c9c5bc"
    townc("247162206", "Szara kostka z balkonem na boku, ul. Cienista 10",
          "a cube of two storeys in grey render under a low hipped roof of brown sheet, white windows, a balcony with a steel rail on the first floor at the "
          "right; behind a fence of red-brown panels pierced with rosettes. Seen: the front through the trees of the garden and from the east along the street, 2024; the sides "
          "and the back are guesses.",
          dict(wall=grey10, side=grey10, gable=grey10, trim=grey10, plinth="#8f8a84", roof="#7a4434", frame=W, door="#6a4430", glass="#4d5a62"),
          eave_m=8.2, plinth_m=.8, anchors=dict(front=[22.9682723, 53.8532327]),
          storeys=[dict(sill_m=2.0, height_m=1.4, width_m=1.2, bays_t_m=[2.2, 6.2]), dict(sill_m=5.1, height_m=1.4, width_m=1.2, bays_t_m=[2.2]),
                   dict(sill_m=4.9, height_m=2.1, width_m=1.8, bays_t_m=[6.6])],
          front=dict(doors=[], balconies=[dict(t_m=7.0, width_m=3.2, level_m=4.8, depth_m=1.0)]),
          roof=dict(overhang_m=.3, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.8, rect_m=[0, 9.0, 0, 8.0], color="#7a4434")], dormers=[]),
          chimneys=[dict(t_m=3.0, d_m=4.0, top_m=9.6)])
    _, blockc = writers(out, DATES, C24, "Street front read off Street View")
    brick17, grey17, seam = "#c4683e", "#bdb8ad", "#3f4a52"
    blockc("247162224", "Szara kostka z bocznymi schodami i niski dom z pomarańczowej cegły, ul. Cienista 17",
           "two parts under one number: on the left a low house faced in orange brick under a gable roof of dark grey standing-seam sheet, "
           "white windows of two and three lights; on the right, set back, a tall cube of two storeys over a high base in grey render, under "
           "repair behind scaffolding when photographed, with a balcony on a dark rail and steps up the side to the door. Seen: the front from "
           "the street, 2024; the back is a guess.",
           anchors=dict(front=[22.9684165, 53.8530066]), sills_m=[1.0, 4.0, 6.9], base_m=.4,
           colors=dict(wall=grey17, roof=seam, trim=grey17, frame=W, glass="#4d5a62", plinth="#8f8a84", base=grey17, sheet=seam),
           bodies=[dict(rect_m=[0, 9.8, 0, 8.7], height_m=3.0, color=brick17, pattern="brick"),
                   dict(rect_m=[9.8, 19.2, 0, 12.6], height_m=9.2, color=grey17)],
           roofs=[dict(kind="gable", ridge="parallel", rect_m=[0, 9.8, 0, 8.7], eave_m=3.0, ridge_m=6.0, overhang_m=.45, color=seam, gable=brick17),
                  dict(kind="hip", ridge="parallel", rect_m=[9.8, 19.2, 0, 12.6], eave_m=9.2, ridge_m=10.1, overhang_m=.4, color="#6a4434")],
           stacks=[dict(side="front", at_m=1.6, width_m=1.5, levels=[0]), dict(side="front", at_m=4.6, width_m=1.5, levels=[0]),
                   dict(side="front", at_m=7.6, width_m=1.8, levels=[0]),
                   dict(side="front", at_m=12.0, width_m=1.2, levels=[1, 2]), dict(side="front", at_m=15.0, width_m=1.2, levels=[1]),
                   dict(side="front", at_m=14.6, kind="balcony", width_m=3.2, levels=[2], rail=seam, openings=[[1.0, 1.0, "door"], [2.2, .8]]),
                   dict(side="front", at_m=17.2, width_m=1.0, levels=[1, 2])],
           blocks=stairs(15.6, 17.6, 1.8, 8, "#a09a90", d=-1.2) + rail(15.5, 17.7, -1.25, .3, .9, seam, .12))
    salmon6, boards6 = "#dcb4a2", "#a19a8e"
    townc("247162219", "Stary domek szczytem do ulicy, z szarymi deskami w szczycie, ul. Cienista 6",
          "an old cottage of one storey with its gable to the street, its walls in faded salmon render, the top of the gable boarded in "
          "weathered grey planks, some of them loose; two windows in white frames, a dark roof. Seen: the gable front from the street, 2024; "
          "the long sides and the back are guesses.",
          dict(wall=salmon6, side=salmon6, gable=boards6, trim=salmon6, plinth="#8f8a84", roof="#55575a", frame=W, door="#6a4430", glass="#4d5a62"),
          eave_m=2.9, plinth_m=.4, anchors=dict(front=[22.9688486, 53.8530012]),
          storeys=[dict(sill_m=1.0, height_m=1.2, width_m=1.0, bays_t_m=[2.0, 4.7])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.4, rect_m=[0, 6.7, 0, 12.3], color="#55575a")], dormers=[]),
          chimneys=[dict(t_m=3.4, d_m=6.0, top_m=6.4)])
    log15 = "#8a4c2e"
    townc("247162220", "Dom w brązowych lakierowanych deskach, ul. Cienista 15",
          "a house of one storey clad in brown varnished boards under a hipped roof of dark grey sheet with a brick chimney, white windows, a "
          "little porch with a rail and steps at its right end. Seen: the front from the street over a plank fence, 2024; the back is a guess.",
          dict(wall=log15, side=log15, gable=log15, trim=log15, plinth="#8f8a84", roof="#45484c", frame=W, door="#5a3a2a", glass="#4d5a62", chimney="#9a4a36"),
          eave_m=3.2, plinth_m=.5, walls="timber", anchors=dict(front=[22.9687432, 53.8528682]),
          storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.1, bays_t_m=[6.8, 8.8])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=6.4, rect_m=[0, 10.1, 0, 13.9], color="#45484c")], dormers=[]),
          facades=dict(right=dict(doors=[dict(t_m=2.0, width_m=1.0, height_m=2.1, steps=3)])),
          chimneys=[dict(t_m=5.0, d_m=5.0, top_m=7.6)],
          blocks=[*pane(3.0, 1.1, 1.0, 2.3, W, d=4.2)] + rail(10.1, 11.4, .6, .5, .9, "#5a3a2a", .12, ends=1.6))
    townc("247162231", "Biały dom za żywopłotem z tui, ul. Cienista 12",
          "a house of two storeys in white render under a low hipped roof of dark sheet with a deep dark fascia, windows in brown frames, a "
          "balcony at the left corner; it stands behind a tall row of clipped thujas and a steel fence. Seen: the upper floor and the roof "
          "over the hedge, 2024; the ground floor, the sides and the back are guesses.",
          dict(wall=W, side=W, gable=W, trim=W, plinth="#8f8a84", roof="#3f4246", frame="#6a4430", door="#6a4430", glass="#4d5a62"),
          eave_m=7.4, plinth_m=.6, anchors=dict(front=[22.9678644, 53.8533132]),
          storeys=[dict(sill_m=1.2, height_m=1.4, width_m=1.3, bays_t_m=[3.0, 7.4]), dict(sill_m=4.4, height_m=1.4, width_m=1.3, bays_t_m=[5.0, 7.8])],
          front=dict(doors=[], balconies=[dict(t_m=1.4, width_m=2.4, level_m=4.2, depth_m=1.0)]),
          roof=dict(overhang_m=.6, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.2, rect_m=[0, 10.3, 0, 11.4], color="#3f4246")], dormers=[]),
          chimneys=[dict(t_m=6.0, d_m=5.5, top_m=10.0)])

    # --- Łąkowa 1, 3, 4, 5 and the unfinished house beside 4 (June 2019). Frames: t left to right as seen from the street.
    L19 = view("ulica Łąkowa", "2019-06")
    townl, _ = writers(out, DATES, L19, "Street front read off Street View")

    def bars(t0, t1, d, base, color, n=4, high=1.0):
        """A rail of horizontal bars between two end posts, standing on a slab edge at depth d."""
        parts = [slab(t0, t0 + .08, d, d + .08, base, base + high, color), slab(t1 - .08, t1, d, d + .08, base, base + high, color)]
        return parts + [slab(t0, t1, d, d + .06, base + high * (k + 1) / n - .05, base + high * (k + 1) / n, color) for k in range(n)]

    cream3, rail3, fascia3 = "#ebe4d0", "#8a3e2e", "#7a4a30"
    blocks = [slab(.8, 9.4, -1.4, 5.4, 8.2, 8.95, fascia3, pattern="timber")]
    for level in (2.75, 5.45):
        blocks += [slab(1.5, 8.7, -1.3, 0, level - .15, level, "#a8a294")] + bars(1.5, 8.7, -1.3, level, rail3)
        blocks += [slab(t, t + .06, -1.3, 0, level, level + 1.0, rail3) for t in (1.5, 8.64)]
    townl("252115465", "Kremowa kostka z dwoma balkonami na całą szerokość pod szerokim okapem, ul. Łąkowa 3",
          "a cube of three storeys in cream render, a brown garage door in the ground floor, two balconies across the whole front with rails "
          "of red-brown horizontal bars, white windows of two lights and balcony doors; the nearly flat roof hangs out far over a deep fascia "
          "of brown boards. Seen: the front from the street, June 2019; the sides and the back are guesses.",
          dict(wall=cream3, side=cream3, gable=cream3, trim=cream3, plinth="#9a948a", roof="#5a4a40", frame=W, door="#7a4a30", glass="#4d5a62"),
          eave_m=8.2, plinth_m=.4, anchors=dict(front=[22.9669311, 53.8484081]),
          storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.0, bays_t_m=[6.2]), dict(sill_m=3.6, height_m=1.4, width_m=1.6, bays_t_m=[3.4, 5.9]),
                   dict(sill_m=6.3, height_m=1.4, width_m=1.6, bays_t_m=[3.4, 5.9])],
          front=dict(doors=[dict(t_m=3.8, width_m=2.4, height_m=2.2, steps=0), dict(t_m=7.8, width_m=.9, height_m=2.1, steps=0)], balconies=[]),
          roof=dict(overhang_m=1.2, parts=[dict(kind="flat", rect_m=[0, 10.1, 0, 13.3], color="#5a4a40")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=3.0, width_m=1.2, sill_m=s, height_m=1.4, frame=W) for s in (3.6, 6.3)])),
          chimneys=[dict(t_m=7.5, d_m=8.0, top_m=9.8)], blocks=blocks)
    salmon1 = "#d8a98a"
    blocks = []
    for level in (3.0, 5.9):
        blocks += [slab(.2, 4.7, .05, 1.3, level - .15, level, "#a8a294")] + rail(.25, 4.65, .07, level, .95, "#2e2e30", .14, ends=1.2)
    townl("252114475", "Łososiowy dom z balkonami w podcięciu, ul. Łąkowa 1",
          "a house of three storeys in salmon render under a steep roof of dark sheet, a satellite dish on its corner; on the left a recess "
          "holding two balconies with black ornamental rails and flowers, white windows. Seen: the front from the street, June 2019; the sides "
          "and the back are guesses.",
          dict(wall=salmon1, side=salmon1, gable=salmon1, trim=salmon1, plinth="#8a7a6e", roof="#3f4246", frame=W, door="#6a4430", glass="#4d5a62"),
          eave_m=9.4, plinth_m=.6, anchors=dict(front=[22.9668323, 53.8482763]),
          storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.3, bays_t_m=[7.1]), dict(sill_m=3.9, height_m=1.4, width_m=1.4, bays_t_m=[6.0, 8.2]),
                   dict(sill_m=6.8, height_m=1.4, width_m=1.4, bays_t_m=[6.0, 8.2])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=13.0, rect_m=[0, 9.5, 0, 11.8], color="#3f4246")], dormers=[]),
          chimneys=[dict(t_m=3.0, d_m=6.0, top_m=13.6)],
          blocks=blocks + [s for at in (1.4, 3.4) for lv in (3.0, 5.9) for s in pane(at, 1.2, lv + .05, lv + 2.1, W, d=1.3)])
    cream5, red5 = "#ede4cc", "#b0473a"
    townl("252115460", "Kremowy dom z czerwonymi obramieniami, ul. Łąkowa 5",
          "a house of two storeys over a raised base in cream render, its windows in brown frames set in red surrounds, red corners and a red "
          "base, under a low roof of red sheet; a balcony on a black ornamental rail at the left of the front, a little red porch roof over "
          "the door at the right with steps and a black rail. Seen: the front and the southern end from up and down the street, June 2019; "
          "the back is a guess.",
          dict(wall=cream5, side=cream5, gable=cream5, trim=red5, surround=red5, plinth=red5, roof="#9a3a30", frame="#6a4430", door="#6a4430", glass="#4d5a62"),
          eave_m=8.4, plinth_m=1.2, anchors=dict(front=[22.9670703, 53.8485469]),
          storeys=[dict(sill_m=2.2, height_m=1.4, width_m=1.2, bays_t_m=[2.0], surround=True), dict(sill_m=5.2, height_m=1.4, width_m=1.2, bays_t_m=[6.4, 8.2], surround=True),
                   dict(sill_m=4.9, height_m=2.1, width_m=1.0, bays_t_m=[2.0], surround=True)],
          front=dict(doors=[dict(t_m=6.6, width_m=1.0, height_m=2.1, steps=0)], balconies=[dict(t_m=2.0, width_m=3.2, level_m=4.8, depth_m=1.0)]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=9.4, rect_m=[0, 9.2, 0, 13.5], color="#9a3a30")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=s, height_m=1.4, frame="#6a4430") for a in (3.0, 6.5, 10.0) for s in (2.2, 5.2)])),
          chimneys=[dict(t_m=4.0, d_m=7.0, top_m=10.2)],
          blocks=[slab(5.4, 7.9, 0, 1.3, 3.5, 3.65, "#9a3a30")] + stairs(5.8, 7.4, 1.4, 7, "#a09a90", d=-.8) + rail(5.7, 5.8, -.8, 1.4, .9, "#2e2e30", .1))
    beige4l = "#ddd0b6"
    blocks = []
    for level in (3.0, 5.9):
        blocks += [slab(3.6, 6.9, -.9, 0, level - .15, level, "#a8a294")] + rail(3.65, 6.85, -.88, level, .95, "#2e2e30", .14, ends=.85)
    townl("252114470", "Beżowy dom z balkonami nad wejściem, ul. Łąkowa 4",
          "a house of two storeys and an attic in beige render, windows in orange-brown frames, a middle bay with two balconies on black rails "
          "over the entrance, a hipped roof of brown sheet. Seen: the front from across the street, June 2019; the sides and the back are guesses.",
          dict(wall=beige4l, side=beige4l, gable=beige4l, trim=beige4l, plinth="#a05a40", roof="#5a3a30", frame="#a0582e", door="#6a4430", glass="#4d5a62"),
          eave_m=8.6, plinth_m=.8, anchors=dict(front=[22.9673114, 53.8484182]),
          storeys=[dict(sill_m=1.2, height_m=1.4, width_m=1.3, bays_t_m=[1.7, 8.2]), dict(sill_m=4.1, height_m=1.4, width_m=1.3, bays_t_m=[1.7, 8.2]),
                   dict(sill_m=3.1, height_m=2.1, width_m=1.0, bays_t_m=[5.2]), dict(sill_m=6.0, height_m=2.1, width_m=1.0, bays_t_m=[5.2])],
          front=dict(doors=[dict(t_m=5.2, width_m=1.1, height_m=2.2, steps=2)], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=9.9, rect_m=[0, 9.6, 0, 11.0], color="#5a3a30")], dormers=[]),
          chimneys=[dict(t_m=3.0, d_m=6.0, top_m=10.6)], blocks=blocks)
    sil = "#d9d7d0"
    townl("252114479", "Niewykończony dom z białych bloczków silikatowych, przy ul. Łąkowej (bez numeru)",
          "a tall house still in bare white sand-lime blocks, its gable to the street with one window in the attic, behind fruit trees and a "
          "steel fence. Seen: the gable over the trees, June 2019; the walls below, the sides and the back are guesses.",
          dict(wall=sil, side=sil, gable=sil, trim=sil, plinth="#9a948a", roof="#5a5a5c", frame="#6a4430", door="#6a4430", glass="#4d5a62"),
          eave_m=7.4, plinth_m=.6, anchors=dict(front=[22.9671919, 53.8482792]),
          storeys=[dict(sill_m=1.3, height_m=1.4, width_m=1.2, bays_t_m=[2.0, 6.0]), dict(sill_m=4.3, height_m=1.4, width_m=1.2, bays_t_m=[2.0, 6.0])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.7, rect_m=[0, 8.1, 0, 11.0], color="#5a5a5c",
                                               gable_windows=dict(count=1, width_m=1.0, height_m=1.2, sill_m=8.4))], dormers=[]))
    grey6, ochre6, terra6 = "#c3c0b7", "#c9a36a", "#b86a4e"
    blocks = []
    for low, high in ((1.9, 3.3), (4.4, 5.8)):  # the ochre fields at window height between grey bands, on the front and the left side
        blocks += [slab(2.1, 6.8, 1.64, 1.7, low, high, ochre6), slab(6.8, 11.5, -.06, 0, low, high, ochre6), slab(2.05, 2.1, 1.7, 8.3, low, high, ochre6)]
    blocks += [slab(t - .1, t + .1, -.07, 0, 6.2, 6.9, ochre6) for t in (7.6, 10.6)] + [slab(t - .1, t + .1, 1.63, 1.7, 6.2, 6.9, ochre6) for t in (2.9, 5.9)]
    for level in (2.5, 5.2):  # two balconies stacked in the loggia at the right, rails of red-brown bars with white posts
        blocks += [slab(7.0, 11.3, -1.0, 0, level - .15, level, "#a8a294")] + rail(7.05, 11.25, -.98, level, .95, "#7a3a2e", .14, ends=.95)
        blocks += [slab(t, t + .05, -.98, -.93, level, level + .95, W) for t in (8.0, 9.2, 10.4)]
    townl("252114473", "Dom w poziome pasy ochry i szarości, z loggiami, ul. Łąkowa 6",
          "a house of two storeys over a terracotta base, its render laid in horizontal bands: ochre fields at the height of the windows "
          "between grey bands, running round the corner onto the side, small ochre slits in the grey band under the eaves; at the right two "
          "balconies stacked in a loggia with rails of red-brown bars and white posts, full of flowers; white windows, a nearly flat roof. Seen: "
          "the front and the northern side from across the street, June 2019; the back is a guess.",
          dict(wall=grey6, side=grey6, gable=grey6, trim=grey6, plinth=terra6, roof="#5a4a44", frame=W, door="#6a4430", glass="#4d5a62", chimney="#9a4a36"),
          eave_m=7.2, plinth_m=1.3, anchors=dict(front=[22.9674014, 53.8485600]),
          storeys=[dict(sill_m=.5, height_m=.7, width_m=1.0, bays_t_m=[4.4])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.3, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.4, rect_m=[0, 11.5, 0, 13.7], color="#5a4a44")], dormers=[]),
          chimneys=[dict(t_m=5.0, d_m=6.0, top_m=9.6)],
          blocks=blocks + [s for lv in ((2.0, 3.2), (4.5, 5.7)) for s in pane(4.4, 1.4, lv[0], lv[1], W, d=1.7)]
                 + [s for lv in ((2.6, 4.6), (5.3, 7.0)) for at in (8.0, 9.9) for s in pane(at, 1.4, lv[0], lv[1], W, d=0)]
                 + [s for lv in ((2.0, 3.2), (4.5, 5.7)) for at in (4.0, 6.5)  # windows on the left side wall, standing at t = 2.1
                    for s in (slab(2.03, 2.1, at - .55, at + .55, lv[0] - .05, lv[1] + .05, W), slab(2.01, 2.1, at - .5, at + .5, lv[0], lv[1], "#4d5a62"))])
    greige7, red7 = "#c9c0ae", "#a8453a"
    townl("252115475", "Szarobeżowa kostka z czerwonymi narożnikami, ul. Łąkowa 7",
          "a cube of two storeys over a raised base in grey-beige render, its corners picked out in red-brown strips, white windows, a little "
          "porch roof of dark sheet over the door at the left, a low hipped roof of red-brown sheet. Seen: the front behind fruit trees and "
          "the southern side from along the street, June 2019; the back is a guess.",
          dict(wall=greige7, side=greige7, gable=greige7, trim=red7, plinth="#8a6a5a", roof="#8a3a30", frame=W, door="#6a4430", glass="#4d5a62"),
          eave_m=7.8, plinth_m=1.2, anchors=dict(front=[22.9671371, 53.8486875]),
          storeys=[dict(sill_m=2.0, height_m=1.4, width_m=1.4, bays_t_m=[4.4, 7.4]), dict(sill_m=4.9, height_m=1.4, width_m=1.4, bays_t_m=[2.0, 4.4, 7.4])],
          front=dict(doors=[dict(t_m=1.6, width_m=1.0, height_m=2.1, steps=4)], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.0, rect_m=[0, 9.1, 0, 8.5], color="#8a3a30")], dormers=[]),
          chimneys=[dict(t_m=3.0, d_m=4.0, top_m=10.8)],
          blocks=[slab(a, b, -.07, 0, 1.2, 7.8, red7) for a, b in ((0, .35), (8.75, 9.1))] + [slab(.6, 2.6, -1.2, 0, 3.4, 3.55, "#3f4246")])
    terra11, brown11 = "#cf9a74", "#6a3a28"
    blocks = [slab(.3, 8.4, -1.4, 0, 3.25, 3.4, brown11)] + rail(.35, 8.35, -1.35, 3.4, 1.0, brown11, .12, ends=1.3)
    blocks += [slab(t - .08, t + .08, -1.35, -1.19, 0, 3.25, brown11) for t in (.45, 4.3, 8.25)]
    blocks += [slab(a, b, -.07, 0, 1.0, 8.8, "#a8553e") for a, b in ((0, .3), (8.4, 8.7))]
    townl("252115473", "Terakotowy dom z drewnianym balkonem na słupach, ul. Łąkowa 11",
          "a cube of two storeys over a raised base in terracotta-beige render with red-brown corners, a balcony of brown timber across the "
          "whole front carried on posts over the terrace, white windows, a satellite dish, a low hipped roof of red sheet. Seen: the front from "
          "the street, June 2019; the sides and the back are guesses.",
          dict(wall=terra11, side=terra11, gable=terra11, trim=terra11, plinth="#8a6a5a", roof="#9a3a30", frame=W, door="#6a4430", glass="#4d5a62"),
          eave_m=8.6, plinth_m=1.0, anchors=dict(front=[22.9674352, 53.8489822]),
          storeys=[dict(sill_m=1.9, height_m=1.4, width_m=1.4, bays_t_m=[6.8]), dict(sill_m=1.1, height_m=2.2, width_m=1.3, bays_t_m=[4.4]),
                   dict(sill_m=4.8, height_m=1.5, width_m=1.6, bays_t_m=[2.6, 6.8])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.1, rect_m=[0, 8.7, 0, 8.1], color="#9a3a30")], dormers=[]),
          chimneys=[dict(t_m=6.0, d_m=4.0, top_m=11.0)], blocks=blocks)

    # --- Bociania 2 and 4 (June 2019). Frames: t left to right as seen from the street.
    B19 = view("ulica Bociania", "2019-06")
    townb, _ = writers(out, DATES, B19, "Street front read off Street View")
    sid2b, roof2b, brown2b = "#efe9d6", "#a0503e", "#6a4430"
    blocks = rail(.1, 2.3, 4.35, 3.4, .9, "#3a3c40", .12) + [slab(0, 2.4, 4.3, 6.8, 3.25, 3.4, "#a8a294")]
    blocks += stairs(1.2, 2.2, 1.0, 5, "#a09a90", d=2.9) + rail(1.1, 1.2, 2.9, 1.0, .9, "#3a3c40", .1)
    townb("252113643", "Kremowy dom w sidingu z lukarną ścienną i tarasem na przybudówce, ul. Bociania 2",
          "a house of one storey and an attic clad in cream horizontal siding under a steep roof of red-brown sheet, a tall wall dormer at the "
          "right with a window in brown frames, white windows in brown frames below; at the left a low porch block in white render with the "
          "door up steps and a roof terrace behind a dark rail on top; a satellite dish, a timber pergola by the path. Seen: the front from "
          "the street, June 2019; the back is a guess.",
          dict(wall=sid2b, side=sid2b, gable=sid2b, trim=sid2b, plinth="#8f8a84", roof=roof2b, frame=brown2b, door="#e8e4da", glass="#4d5a62"),
          eave_m=3.4, plinth_m=.6, walls="timber", anchors=dict(front=[22.9669573, 53.8480601]),
          storeys=[dict(sill_m=1.0, height_m=1.4, width_m=1.3, bays_t_m=[4.6, 10.6])],
          front=dict(doors=[], balconies=[],
                     gables=[dict(t0_m=6.0, t1_m=9.6, eave_m=6.4, peak_m=6.9, kind="gable", trim=False, roof_color=roof2b,
                                  window=dict(width_m=1.2, height_m=1.3, sill_m=4.4))]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.4, rect_m=[2.4, 11.6, 0, 9.2], color=roof2b)], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=2.0, width_m=.8, sill_m=4.6, height_m=1.0, frame=brown2b)])),
          chimneys=[dict(t_m=5.0, d_m=6.0, top_m=9.2)],
          blocks=blocks)
    beige4b = "#e2cfae"
    townb("252113627", "Beżowy dom pod czerwoną dachówką z dużym kominem, ul. Bociania 4",
          "a house of two storeys in beige render under a roof of red tiles with a big brick chimney, its gable towards the street with an attic "
          "window, windows in dark brown frames; a workshop for car wheels works from the yard, its signs left out. Seen: the northern side and "
          "the roof from the next plot, June 2019; the front and the back are guesses.",
          dict(wall=beige4b, side=beige4b, gable=beige4b, trim=beige4b, plinth="#8f8a84", roof="#a8442e", frame="#4a3028", door="#4a3028", glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=6.0, plinth_m=.6, anchors=dict(front=[22.9667991, 53.8479317]),
          storeys=[dict(sill_m=1.1, height_m=1.4, width_m=1.3, bays_t_m=[2.5, 7.0]), dict(sill_m=4.0, height_m=1.3, width_m=1.3, bays_t_m=[2.5, 7.0])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.8, rect_m=[0, 10.6, 0, 10.1], color="#a8442e",
                                               gable_windows=dict(count=1, width_m=.9, height_m=1.0, sill_m=6.6))], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=s, height_m=1.3, frame="#4a3028") for a in (3.0, 7.0) for s in (1.1, 4.0)])),
          chimneys=[dict(t_m=7.6, d_m=5.0, top_m=10.4, size_m=[1.1, .8])])
    _, blockb = writers(out, DATES, B19, "Street front read off Street View")
    grey8b, red8b = "#bab7ae", "#8a3e2e"
    blocks = [slab(3.1, 7.0, -.15, 2.1, 3.3, 3.45, "#a8a294")] + rail(3.15, 6.95, -.12, 3.45, .95, red8b, .14, ends=2.2)
    blocks += stairs(1.4, 2.9, 1.1, 6, "#9a4a36", d=.2) + rail(1.3, 1.4, .2, 1.1, .9, red8b, .1)
    blocks += [s for at in (4.1, 6.0) for s in pane(at, 1.7, 1.2, 2.7, W, across=3, d=0)]
    blocks += [*pane(2.0, .9, 1.3, 3.4, W, d=2.1), *pane(.9, 1.0, 1.7, 3.0, W, d=2.1)]
    blocks += [s for at in (1.5, 5.2) for s in pane(at, 1.2, 4.3, 5.7, W, d=2.1)] + [s for at in (1.5, 5.2) for s in pane(at, 1.1, 7.0, 7.7, W, d=2.1)]
    blockb("252113645", "Szary dom z balkonem na parterowej przybudówce, ul. Bociania 8",
           "a narrow house of two storeys and a low attic in grey render under a nearly flat roof, a one-storey bay at the front with a wide "
           "window of three lights and a balcony on its roof behind a red-brown rail, the door up red brick steps with a rail beside it, "
           "white windows, small attic windows under the eaves. Seen: the front from the street, June 2019; the sides and the back are guesses.",
           anchors=dict(front=[22.9666540, 53.8477318]), sills_m=[1.2], base_m=.6,
           colors=dict(wall=grey8b, roof="#5a4a44", trim=grey8b, frame=W, glass="#4d5a62", plinth="#8f8a84", base=grey8b, sheet="#5a4a44"),
           bodies=[dict(rect_m=[0, 7.0, 2.1, 13.5], height_m=8.3), dict(rect_m=[3.1, 7.0, 0, 2.1], height_m=3.3)],
           roofs=[dict(kind="hip", ridge="perpendicular", rect_m=[0, 7.0, 2.1, 13.5], eave_m=8.3, ridge_m=8.9, overhang_m=.4, color="#5a4a44")],
           stacks=[], blocks=blocks)
    grey6b = "#c2bfb6"
    townb("252113646", "Szary dom z balkonem i wiatą przy boku, ul. Bociania 6",
          "a house of three storeys in grey render under a nearly flat roof, a balcony on a dark rail before a glazed door on the first floor, "
          "white windows, a satellite dish; a carport with a brown roof against its side. Seen: the front from the street, June 2019; the "
          "sides and the back are guesses.",
          dict(wall=grey6b, side=grey6b, gable=grey6b, trim=grey6b, plinth="#8f8a84", roof="#5a5a5c", frame=W, door="#6a4430", glass="#4d5a62"),
          eave_m=9.4, plinth_m=.6, anchors=dict(front=[22.9666783, 53.8477968]),
          storeys=[dict(sill_m=1.2, height_m=1.4, width_m=1.6, bays_t_m=[2.0]), dict(sill_m=3.9, height_m=2.2, width_m=1.0, bays_t_m=[3.0]),
                   dict(sill_m=4.3, height_m=1.4, width_m=1.2, bays_t_m=[5.4]), dict(sill_m=7.0, height_m=1.3, width_m=1.2, bays_t_m=[2.0, 5.4])],
          front=dict(doors=[], balconies=[dict(t_m=2.4, width_m=4.0, level_m=3.8, depth_m=1.2)]),
          roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=10.2, rect_m=[0, 7.1, 0, 9.6], color="#5a5a5c")], dormers=[]),
          chimneys=[dict(t_m=3.5, d_m=5.0, top_m=11.0)],
          blocks=[slab(7.1, 9.6, 1.0, 9.0, 2.5, 2.65, "#6a4430")] + [slab(t - .07, t + .07, b - .07, b + .07, 0, 2.5, "#6a4430") for t in (9.4,) for b in (1.2, 5.0, 8.8)])
    ochre5b, boards5b = "#d6ae62", "#5e5a52"
    townb("252113647", "Stary dom z wysokim szczytem z ciemnych desek, ul. Bociania 5",
          "an old house of one storey and a tall attic under a steep roof of dark sheet, its walls in ochre, the high gable boarded in dark "
          "weathered planks with small windows; it stands back in an orchard. Seen: the gable and one side through the fruit trees, June "
          "2019; the windows below, the other side and the back are guesses.",
          dict(wall=ochre5b, side=ochre5b, gable=boards5b, trim=ochre5b, plinth="#8f8a84", roof="#4a4a4c", frame=W, door="#5a3a2a", glass="#4d5a62"),
          eave_m=3.6, plinth_m=.5, anchors=dict(front=[22.9668101, 53.8476299]),
          storeys=[dict(sill_m=1.0, height_m=1.2, width_m=1.0, bays_t_m=[2.5, 7.4])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.0, rect_m=[0, 9.9, 0, 13.0], color="#4a4a4c",
                                               gable_windows=dict(count=2, width_m=.8, height_m=1.0, sill_m=5.2))], dormers=[]),
          chimneys=[dict(t_m=5.0, d_m=6.5, top_m=10.6)])
    wall10, frame10 = "#cbc5b6", "#5a3a2a"
    for way, name, rail_kind, anchor in (("252113641", "Lewa połowa szarego bliźniaka z długim balkonem, ul. Bociania 12", "iron", [22.9664390, 53.8475600]),
                                         ("252113637", "Prawa połowa szarego bliźniaka z długim balkonem, ul. Bociania 10", "glass", [22.9665172, 53.8476271])):
        blocks = [slab(0, 9.1, -1.6, 0, 2.85, 3.0, "#d8d4ca")] + [slab(t - .09, t + .09, -1.5, -.1, 2.62, 2.85, W) for t in (.6, 1.8, 3.0, 4.2, 5.4, 6.6, 7.8, 9.0)]
        if rail_kind == "iron":
            blocks += rail(.05, 9.1, -1.55, 3.0, 1.0, "#3a3436", .14, ends=1.5)
            blocks += [slab(3.6, 9.1, -1.9, 0, .75, .9, "#a8a294")] + rail(3.65, 9.05, -1.85, .9, .95, "#3a3436", .14, ends=1.8) + stairs(4.6, 5.8, .9, 4, "#a8a294", d=-1.9)
            doors = [dict(t_m=6.4, width_m=1.0, height_m=2.1, steps=0)]
            text = ("the left half of a grey twin house of two storeys under a low dark roof: a balcony along the whole first floor on a slab "
                    "with white beam ends below, here with an ornamental dark iron rail, a white glazed door to a terrace with iron rails and steps")
        else:
            blocks += [slab(0, 8.9, -1.58, -1.5, 3.0, 3.95, "#9fb0ae"), slab(0, 8.9, -1.6, -1.45, 3.95, 4.05, frame10)]
            blocks += [slab(t - .04, t + .04, -1.6, -1.45, 3.0, 3.95, frame10) for t in (0.05, 2.2, 4.4, 6.6, 8.85)]
            doors = []
            text = ("the right half of the grey twin house: the long balcony continues behind panels of glass in brown frames over white beam "
                    "ends, a satellite dish under the eaves, a basement window")
        townb(way, name, text + "; windows in brown frames. Seen: the front from the street, June 2019; the sides and the back are guesses.",
              dict(wall=wall10, side=wall10, gable=wall10, trim=wall10, plinth="#8f8a84", roof="#4a4446", frame=frame10, door=W, glass="#4d5a62"),
              eave_m=6.6, plinth_m=.8, anchors=dict(front=anchor),
              storeys=[dict(sill_m=1.2, height_m=1.4, width_m=1.6, bays_t_m=[2.0] if rail_kind == "iron" else [1.8, 6.4]),
                       dict(sill_m=3.9, height_m=1.5, width_m=1.6, bays_t_m=[2.2, 7.0] if rail_kind == "iron" else [1.8, 6.4])],
              front=dict(doors=doors, balconies=[]),
              roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=7.5, rect_m=[0, 9.1, 0, 9.2], color="#4a4446")], dormers=[]),
              chimneys=[dict(t_m=4.5, d_m=4.6, top_m=8.4)], blocks=blocks)

    # --- Żywiczna 4 to 9 (2024). Frames: t left to right as seen from the street.
    Z24 = view("ulica Żywiczna", "2024")
    townzy, _ = writers(out, DATES, Z24, "Street front read off Street View")
    beige7z, brick7z, wood7z = "#e3d6b9", "#cf8a4e", "#7a4028"
    blocks = [slab(4.5, 8.7, -.06, 0, 0, 2.0, brick7z, pattern="brick"), slab(4.4, 8.8, -1.3, 0, 4.45, 4.6, wood7z)]
    blocks += [slab(4.5, 8.7, -1.25, -1.15, 4.6, 5.6, wood7z, pattern="timber")] + [slab(t - .08, t + .08, -1.25, -1.09, 4.6, 7.6, wood7z) for t in (4.6, 6.6, 8.6)]
    blocks += stairs(.6, 4.2, 2.0, 10, "#a09a90", d=.4) + rail(.5, 4.3, .4, 2.0, .9, wood7z, .12)
    townzy("247162197", "Beżowy dom z drewnianym balkonem na słupach pod okapem, ul. Żywiczna 7",
           "a house of two storeys in beige render over a base faced in orange brick with a cellar window, a balcony of brown boards across "
           "the upper floor carried on brown posts up to the eaves, the door reached by a long flight of steps with a brown rail at the left, "
           "windows in brown frames. Seen: the front from the street, 2024; the sides and the back are guesses.",
           dict(wall=beige7z, side=beige7z, gable=beige7z, trim=beige7z, plinth="#8f8a84", roof="#6a4434", frame="#6a4430", door="#6a4430", glass="#4d5a62"),
           eave_m=7.6, plinth_m=.3, anchors=dict(front=[22.9675083, 53.8528359]),
           storeys=[dict(sill_m=.6, height_m=.9, width_m=1.0, bays_t_m=[6.6]), dict(sill_m=2.6, height_m=1.5, width_m=1.8, bays_t_m=[6.6]),
                    dict(sill_m=4.6, height_m=2.1, width_m=1.0, bays_t_m=[5.6]), dict(sill_m=5.3, height_m=1.3, width_m=1.3, bays_t_m=[7.6])],
           front=dict(doors=[dict(t_m=2.6, width_m=1.0, height_m=2.1, steps=0)], balconies=[]),
           roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.1, rect_m=[0, 8.7, 0, 12.7], color="#6a4434")], dormers=[]),
           chimneys=[dict(t_m=3.0, d_m=6.0, top_m=11.0)], blocks=blocks)
    yellow5z = "#e4d272"
    townzy("247162213", "Żółty dom z ochrowym gzymsem, ul. Żywiczna 5",
           "a house of two storeys in bright yellow render with an ochre band between the floors, white windows with roller blinds, a "
           "balcony of brown boards on the right of the upper floor, a roof of brown sheet. Seen: the front at a slant from up and down the street, 2024; the sides and the back are guesses.",
           dict(wall=yellow5z, side=yellow5z, gable=yellow5z, trim=yellow5z, plinth="#8f8a84", roof="#6a5444", frame=W, door="#6a4430", glass="#4d5a62"),
           eave_m=7.6, plinth_m=.6, anchors=dict(front=[22.9673646, 53.8526950]),
           storeys=[dict(sill_m=1.2, height_m=1.4, width_m=1.4, bays_t_m=[2.2, 6.6]), dict(sill_m=4.4, height_m=1.4, width_m=1.4, bays_t_m=[2.2, 6.6])],
           front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.9, rect_m=[0, 8.9, 0, 13.3], color="#6a5444")], dormers=[]),
           chimneys=[dict(t_m=4.0, d_m=6.0, top_m=9.6)],
           blocks=[slab(-.05, 8.95, -.08, 0, 3.6, 3.85, "#c8963a"), slab(-.05, 4.65, 1.02, 1.1, 3.6, 3.85, "#c8963a"),
                   slab(6.2, 8.8, -1.1, 0, 3.85, 4.0, "#7a4a30"), slab(6.2, 8.8, -1.1, -1.0, 4.0, 4.95, "#7a4a30", pattern="timber"),
                   slab(6.2, 6.3, -1.1, 0, 4.0, 4.95, "#7a4a30")])
    cream9z, red9z = "#ece4cd", "#a0503e"
    townzy("247162216", "Kremowy dom w deskach pod czerwoną blachą, ul. Żywiczna 9",
           "a low house clad in cream horizontal boards under a gable roof of red sheet, a red-brown board running round it under the eaves, "
           "windows in brown frames, an attic window in the southern gable. Seen: the southern gable and the front from down the street, 2024; "
           "the back is a guess.",
           dict(wall=cream9z, side=cream9z, gable=cream9z, trim=red9z, plinth="#a08a7a", roof=red9z, frame="#6a4430", door="#6a4430", glass="#4d5a62", chimney="#9a4a36"),
           eave_m=3.4, plinth_m=.5, walls="timber", anchors=dict(front=[22.9676813, 53.8529841]),
           storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.2, bays_t_m=[5.0, 7.3])], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.6, rect_m=[0, 8.4, 0, 12.0], color=red9z,
                                                gable_windows=dict(count=1, width_m=.7, height_m=.8, sill_m=3.8))], dormers=[]),
           facades=dict(left=dict(openings=[dict(at_m=5.0, width_m=1.2, sill_m=1.0, height_m=1.3, frame="#6a4430")])),
           chimneys=[dict(t_m=5.0, d_m=5.5, top_m=6.6)],
           blocks=[slab(-.05, 8.45, -.06, 0, 2.95, 3.1, red9z)])
    pink6z = "#e3cbbd"
    townzy("247162227", "Różowobeżowy dom szczytem do ulicy, ul. Żywiczna 6",
           "a house of one storey and a tall attic in pinkish beige render, its steep gable to the street with a window of three lights "
           "between two small square ones, white windows below, a roof of red-brown sheet. Seen: the gable front from across the street, "
           "2024; the sides and the back are guesses.",
           dict(wall=pink6z, side=pink6z, gable=pink6z, trim=pink6z, plinth="#8f8a84", roof="#8a3e32", frame=W, door="#6a4430", glass="#4d5a62"),
           eave_m=4.4, plinth_m=.6, anchors=dict(front=[22.9677108, 53.8527478]),
           storeys=[dict(sill_m=1.1, height_m=1.4, width_m=1.2, bays_t_m=[3.2, 6.4]), dict(sill_m=4.8, height_m=1.3, width_m=1.8, bays_t_m=[4.6]),
                    dict(sill_m=5.0, height_m=.6, width_m=.6, bays_t_m=[2.3, 6.9])],
           front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.6, rect_m=[0, 9.2, 0, 8.3], color="#8a3e32")], dormers=[]),
           chimneys=[dict(t_m=4.6, d_m=5.0, top_m=9.3)])
    white8z, wood8z = "#e9e6df", "#6e3e26"
    blocks = [slab(4.2, 8.9, -1.9, 0, .85, 1.0, "#c8c4ba")] + rail(4.25, 8.85, -1.85, 1.0, .9, W, .16, ends=1.8)
    blocks += [slab(t - .12, t + .12, -1.85, -1.61, 1.0, 3.3, W) for t in (4.4, 6.6, 8.7)]
    blocks += [slab(4.2, 8.9, -1.9, 0, 3.3, 4.6, wood8z, pattern="timber"), slab(4.2, 8.9, -1.9, 0, 6.0, 6.2, wood8z)]
    blocks += [slab(4.2, 8.9, -1.84, -1.8, 4.6, 6.0, "#5d6a72")] + [slab(t - .05, t + .05, -1.92, -1.8, 4.6, 6.0, wood8z) for t in (4.25, 5.4, 6.6, 7.7, 8.85)]
    townzy("247162236", "Biały dom z drewnianą przeszkloną werandą nad tarasem z tralkami, ul. Żywiczna 8",
           "a house of three storeys in white render under a low dark roof; at the right a veranda of brown boards with a long band of "
           "windows in brown frames, standing on white columns over a terrace with a white balustrade of balusters; white windows in the "
           "left part. Seen: the front from across the street, 2024; the sides and the back are guesses.",
           dict(wall=white8z, side=white8z, gable=white8z, trim=white8z, plinth="#8a7a6e", roof="#4a4446", frame=W, door="#6a4430", glass="#4d5a62"),
           eave_m=8.8, plinth_m=.9, anchors=dict(front=[22.9678395, 53.8529167]),
           storeys=[dict(sill_m=1.2, height_m=.8, width_m=1.2, bays_t_m=[1.8]), dict(sill_m=3.6, height_m=1.4, width_m=1.2, bays_t_m=[1.0, 3.0]),
                    dict(sill_m=6.6, height_m=1.3, width_m=1.2, bays_t_m=[1.0, 3.0, 6.6])],
           front=dict(doors=[dict(t_m=6.0, width_m=1.0, height_m=2.1, steps=0)], balconies=[]),
           roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.6, rect_m=[0, 8.9, 0, 10.8], color="#4a4446")], dormers=[]),
           chimneys=[dict(t_m=3.0, d_m=5.0, top_m=10.4)], blocks=blocks)
    mint4z = "#bcd5b6"
    townzy("247162200", "Miętowy dom z balkonem, ul. Żywiczna 4",
           "a house of two storeys and an attic in mint green render under a roof of red-brown sheet with a small dormer, white windows, a "
           "balcony with a dark rail on the right before a door. Seen: the front at a slant from up the street, 2024; the sides and the back "
           "are guesses.",
           dict(wall=mint4z, side=mint4z, gable=mint4z, trim=mint4z, plinth="#8f8a84", roof="#8a3e32", frame=W, door="#6a4430", glass="#4d5a62"),
           eave_m=7.0, plinth_m=.8, anchors=dict(front=[22.9675723, 53.8526215]),
           storeys=[dict(sill_m=1.3, height_m=1.4, width_m=1.3, bays_t_m=[2.0, 5.2]), dict(sill_m=4.3, height_m=1.4, width_m=1.3, bays_t_m=[2.0, 5.2]),
                    dict(sill_m=3.6, height_m=2.1, width_m=1.0, bays_t_m=[8.4])],
           front=dict(doors=[dict(t_m=8.4, width_m=1.0, height_m=2.1, steps=3)], balconies=[dict(t_m=8.4, width_m=2.6, level_m=3.5, depth_m=1.0)]),
           roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.0, rect_m=[0, 10.1, 0, 12.3], color="#8a3e32")],
                     dormers=[dict(t_m=8.0, width_m=1.4, height_m=1.2)]),
           chimneys=[dict(t_m=4.0, d_m=6.0, top_m=10.8)])
    cream10z, wood10z = "#efe9dc", "#4a3a30"
    blocks = [slab(-.06, 6.86, -.3, 0, 6.0, 9.6, wood10z, pattern="timber")][:0]
    blocks += [slab(1.0, 5.8, -1.0, 0, 3.15, 3.3, "#a8a294")] + rail(1.05, 5.75, -.95, 3.3, .95, "#2e2e30", .14, ends=.9)
    blocks += [slab(1.8, 5.0, -.8, 0, 5.85, 6.0, "#a8a294")] + rail(1.85, 4.95, -.75, 6.0, .95, "#2e2e30", .14, ends=.7)
    blocks += [slab(.4, 6.4, -5.5, -1.5, 2.7, 2.85, "#3f5a44")] + [slab(t - .08, t + .08, b - .08, b + .08, 0, 2.7, "#4a3a30") for t in (.6, 6.2) for b in (-5.3, -1.7)]
    townzy("247162210", "Kremowy dom z ciemnym drewnianym szczytem i balkonami, ul. Żywiczna 10",
           "a narrow house of two storeys and an attic in cream render, its steep gable to the street with dark timber barge boards and "
           "soffits, two balconies on dark rails one above the other and a triangular window at the top, a carport on dark timber posts "
           "with a green roof before it. Seen: the front from the street, 2024; the sides and the back are guesses.",
           dict(wall=cream10z, side=cream10z, gable=cream10z, trim=wood10z, plinth="#8f8a84", roof="#3f4246", frame=wood10z, door=wood10z, glass="#4d5a62"),
           eave_m=4.0, plinth_m=.5, anchors=dict(front=[22.9679493, 53.8529956]),
           storeys=[dict(sill_m=1.0, height_m=1.5, width_m=1.6, bays_t_m=[2.0, 4.8]), dict(sill_m=3.3, height_m=2.1, width_m=2.4, bays_t_m=[3.4]),
                    dict(sill_m=6.0, height_m=1.6, width_m=1.4, bays_t_m=[3.4]), dict(sill_m=7.9, height_m=.9, width_m=.9, bays_t_m=[3.4])],
           front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.6, rect_m=[0, 6.8, 0, 13.2], color="#3f4246")], dormers=[]),
           chimneys=[dict(t_m=3.4, d_m=7.0, top_m=10.4)], blocks=blocks)
    white3z = "#eeece6"
    blocks = []
    for level in (2.95, 5.75):
        blocks += [slab(.8, 9.6, -1.2, 0, level - .15, level, "#a8a294")] + rail(.85, 9.55, -1.15, level, .95, "#8a8c90", .14, ends=1.1)
    townzy("247162205", "Biały dom szczytem do ulicy z dwoma balkonami, ul. Żywiczna 3",
           "a tall house of three storeys and an attic in white render, its gable to the street under a roof of brown-red sheet, two balconies "
           "on grey steel rails across the front, windows in brown frames, a small window in the top of the gable. Seen: the front from the "
           "street, 2024; the sides and the back are guesses.",
           dict(wall=white3z, side=white3z, gable=white3z, trim=white3z, plinth="#8f8a84", roof="#7a3a30", frame="#5a3a2a", door="#5a3a2a", glass="#4d5a62"),
           eave_m=8.2, plinth_m=.6, anchors=dict(front=[22.9671456, 53.8525807]),
           storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.3, bays_t_m=[3.0, 7.2]), dict(sill_m=3.6, height_m=1.4, width_m=1.5, bays_t_m=[3.0, 7.2]),
                    dict(sill_m=6.4, height_m=1.4, width_m=1.5, bays_t_m=[3.0, 7.2])],
           front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.4, rect_m=[0, 10.5, 0, 15.2], color="#7a3a30",
                                                gable_windows=dict(count=1, width_m=1.0, height_m=.9, sill_m=9.0))], dormers=[]),
           chimneys=[dict(t_m=7.5, d_m=8.0, top_m=12.0)], blocks=blocks)

    # --- Malinowa 48 and 46 (2024). Frames: t left to right as seen from the street.
    MA24 = view("ulica Malinowa", "2024")
    townma, _ = writers(out, DATES, MA24, "Street front read off Street View")
    beige48 = "#d9cdb4"
    townma("252119862", "Beżowy dom szczytem do ulicy z balkonem w szczycie, ul. Malinowa 48",
           "a house of one storey and a tall attic in grey-beige render, its steep gable to the street under a roof of red-brown sheet with a "
           "boarded soffit, a balcony on a dark rail before the attic, white windows. Seen: the gable front over the hedge and the thujas, "
           "2024; the sides and the back are guesses.",
           dict(wall=beige48, side=beige48, gable=beige48, trim=beige48, plinth="#8f8a84", roof="#7a3a30", frame=W, door="#6a4430", glass="#4d5a62"),
           eave_m=4.6, plinth_m=.6, anchors=dict(front=[22.9673813, 53.8498735]),
           storeys=[dict(sill_m=1.1, height_m=1.4, width_m=1.3, bays_t_m=[2.6, 7.4]), dict(sill_m=4.6, height_m=2.0, width_m=1.0, bays_t_m=[4.0]),
                    dict(sill_m=5.0, height_m=1.3, width_m=1.0, bays_t_m=[6.2])],
           front=dict(doors=[], balconies=[dict(t_m=5.0, width_m=4.0, level_m=4.5, depth_m=1.0)]),
           roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.6, rect_m=[0, 10.0, 0, 11.3], color="#7a3a30")], dormers=[]),
           chimneys=[dict(t_m=5.0, d_m=7.0, top_m=11.4)])

    return out
