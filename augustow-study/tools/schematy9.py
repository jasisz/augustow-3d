"""Buildings that took their look from the generic recipe, read off Street View (round nine): what was left over from round
eight on Masztowa and Kręta, the works along Tytoniowa and the lesser streets nearby. The plans from the map, the eaves and
ridges from the GUGiK surface model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import rail, stairs, writers
from schematy8 import BROWN, WHITE, balcony, pane, slab, slats, view

DATES = {"247161247": (1930, 1960, "old timber house boarded horizontally, its gable to the street"),
         "247161242": (1950, 1980, "low rendered house with a flat-roofed front wing"),
         "247161236": (1975, 2000, "low outbuilding clad in siding under a flat roof"),
         "247161231": (1985, 2005, "house of two storeys and an attic over a garage, with a loggia in the roof"),
         "440236607": (1990, 2005, "house of three storeys with wall dormers and a long timber balcony"),
         "245272628": (1965, 1985, "block of flats of three storeys under a flat roof"),
         "245272701": (1975, 1995, "single-storey shop hall under a flat roof"),
         "299817578": (1965, 1985, "long block of flats of three storeys over a raised basement"),
         "299969092": (1960, 1980, "small block of flats of two storeys over a basement"),
         "299640538": (1965, 1985, "block of flats of four storeys over a basement"),
         "252114469": (1990, 2010, "house with a steep gable to the street over a garage"),
         "252115474": (1975, 1995, "cube of three storeys over a garage with outside steps"),
         "252114472": (1990, 2010, "house under a steep roof with its gable to the street"),
         "252115467": (1975, 1990, "cube of two storeys with stacked balconies"),
         "252114477": (1975, 1990, "cube of three storeys with stacked balconies"),
         "252115461": (1975, 1990, "cube of three storeys with timber balconies"),
         "252115462": (2015, 2019, "unfinished house of bare silicate blocks under a hipped roof"),
         "252115472": (2005, 2019, "house with its gable to the street and a band of timber panels"),
         "252115463": (1990, 2010, "house of bare silicate blocks"),
         "252114478": (2010, 2019, "unfinished house of bare blocks with a timber truss in its gable"),
         "252115468": (1995, 2010, "house under a tiled roof with a cross gable and a timber balcony"),
         "252115471": (1995, 2010, "corner house under a half-hipped roof of green sheet"),
         "247162238": (1970, 1985, "cube of two storeys with a balcony over the porch"),
         "247162222": (1960, 1990, "low house clad in cream siding"),
         "247162203": (1960, 1980, "low house of one storey under a hipped roof of red sheet"),
         "247156438": (1970, 1990, "cube of two storeys in pink render"),
         "247156419": (1935, 1965, "old white house under asbestos sheet with a cross gable"),
         "247156429": (1975, 1995, "cube of two storeys and an attic in pale grey render"),
         "247158810": (1965, 1985, "flat-roofed house of two storeys with a balcony over the porch"),
         "1106005615": (1930, 1960, "old timber house boarded in brown with green trim"),
         "1106005709": (2010, 2020, "new white house with a garage under a tall gable")}
TIN = "#6a4434"


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def tri(a, b, y0, y1, frame, glass="#4d5a62", d=0.0):
    """A triangular window on the front: a frame and its glass, the apex in the middle at y1."""
    m = (a + b) / 2
    out = []
    for (u0, u1, z0, z1), c, o in (((a, b, y0, y1), frame, .05), ((a + .12, b - .12, y0 + .08, y1 - .1), glass, .07)):
        out.append(dict(shape="panel", rect_m=[u0, u1, d - o, d], from_m=z0, to_m=z1, line_m=[[0, d], [30, d]],
                        outline_m=[[u0, z0], [u1, z0], [m, z1]], reach_m=[0, o], color=c, top=c))

    return out


def lean(t0, t1, d0, d1, y0, y1, color):
    """A lean-to of roof falling towards the street from its top along d1."""
    return dict(shape="tent", rect_m=[t0, t1, d0, d1], from_m=y0, to_m=y1, plan_m=[[t0, d0], [t1, d0], [t1, d1], [t0, d1]],
                ridge_m=[[t0, d1], [t1, d1]], color=color, top=color)


def entries(h):
    out = []

    # --- Masztowa 1, 3 and 3b, west of the street (August 2024 from the corner with Kręta, June 2019 from Nowomiejska).
    # Frames: t from the left as seen from Masztowa (the north-east), the front at d = 0.
    MZ = view("ulica Masztowa i Nowomiejska", "2024-08 and 2019-06")
    townm, _ = writers(out, DATES, MZ, "Street front read off Street View")
    grey1, cream1, red1 = "#bdb5a2", "#e4dcc4", "#a44e38"
    townm("247161247", "Stary drewniany dom pod czerwoną blachą, ul. Masztowa 1",
          "an old timber house of one storey with an attic, its walls of grey-beige horizontal boards, its gable to Masztowa in "
          "paler cream boards with a brown attic window, under a gable roof of red-brown sheet with a brick chimney; white windows "
          "of three lights on its south-eastern side towards Nowomiejska. Seen: the gable from the corner with Kręta, August 2024, "
          "and the south-eastern side from Nowomiejska, June 2019, both partly behind lilac and fruit trees; the back is a guess.",
          dict(wall=cream1, side=grey1, gable=cream1, trim=WHITE, plinth="#8f8a84", roof=red1, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=3.0, plinth_m=.4, anchors=dict(front=[22.9681967, 53.8514855]),
          storeys=[dict(sill_m=.9, height_m=1.2, width_m=1.0, bays_t_m=[2.4, 6.4])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.6, rect_m=[0, 8.8, 0, 7.6], color=red1,
                                               gable_windows=dict(count=1, width_m=.8, height_m=1.0, sill_m=3.6))], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=w, sill_m=.9, height_m=1.3, frame=WHITE) for a, w in ((2.6, 1.6), (5.4, 1.4))])),
          blocks=[], chimneys=[dict(t_m=5.4, d_m=4.0, top_m=6.4)])
    yellow3, grey3 = "#e2cf86", "#5c5d60"
    townm("247161242", "Żółty dom z płaskim skrzydłem od frontu, ul. Masztowa 3",
          "a low house in yellow render: the main body of one storey and an attic with its gable to Masztowa under grey sheet, a "
          "skylight in the roof, a small attic window in the gable, and before it a front wing of one storey under a flat roof of "
          "brown sheet with a white window; a heap of field stones by the wall. Seen: from the corner with Kręta over the empty "
          "plot, August 2024, the right half behind a tree; the sides and the back are guesses.",
          dict(wall=yellow3, side=yellow3, gable="#e9dca8", trim=yellow3, plinth="#8f8a84", roof=grey3, frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=2.8, plinth_m=.3, anchors=dict(front=[22.9681861, 53.8517191]),
          storeys=[dict(sill_m=.9, height_m=1.2, width_m=1.1, bays_t_m=[6.4, 9.6])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.4, rect_m=[0, 8.0, 4.4, 11.8], color=grey3,
                                                gable_windows=dict(count=1, width_m=.6, height_m=.7, sill_m=3.6)),
                                           dict(kind="flat", rect_m=[8.0, 11.1, 4.4, 11.8], eave_m=2.8, color=grey3),
                                           dict(kind="flat", rect_m=[4.7, 11.1, 0, 4.4], eave_m=2.8, color=TIN)], dormers=[]),
          blocks=[dict(rect_m=[9.8, 11.0, -1.2, -.2], from_m=0, to_m=.9, color="#8a8078", top="#9a9088", shape="bush")],
          chimneys=[dict(t_m=5.6, d_m=8.0, top_m=6.1)])
    cream3b = "#e6dcbf"
    b = tri(2.2, 3.9, 1.0, 2.0, WHITE, glass="#5a7a9a") + [slab(5.4, 6.4, -.06, 0, 0, 2.1, "#6a3a2a"), slab(-.2, 7.7, -.6, .2, 2.55, 2.7, TIN)]
    townm("247161236", "Niski budynek w kremowym sidingu z trójkątnym oknem, ul. Masztowa 3b",
          "a low outbuilding of one storey clad in cream horizontal siding under a flat roof of brown sheet with a narrow overhang, "
          "a triangular window in a white frame and a brown door at the right of its end towards the street. Seen: from the corner "
          "with Kręta, August 2024, half behind small thujas; the other sides are guesses.",
          dict(wall=cream3b, side=cream3b, gable=cream3b, trim=cream3b, plinth="#8f8a84", roof=TIN, frame=WHITE, door="#6a3a2a", glass="#4d5a62"),
          walls="timber", eave_m=2.6, plinth_m=.2, anchors=dict(front=[22.9683902, 53.8516377]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.2, parts=[dict(kind="flat", rect_m=[0, 7.5, 0, 10.4], color=TIN)], dormers=[]),
          blank=["left", "right", "back"], blocks=b, chimneys=[])

    # --- Kręta 9A at the end of the drive, and the house without a number on the map beside it (August 2024, down the drive
    # from the gate marked 9A). Frames: t from the left as seen from the gate (the south-west), the front at d = 0.
    K9 = view("ulica Kręta, wjazd pod numer 9A", "2024-08")
    townk, _ = writers(out, DATES, K9, "Street front read off Street View")
    white9, roof9 = "#efede6", "#5e3a2e"
    b = [slab(4.6, 6.8, -.05, 0, 0, 2.3, "#e8e6e0")] + [slab(4.6, 6.8, -.07, -.05, y, y + .03, "#b8b4ac") for y in (.6, 1.2, 1.8)]
    b += [slab(-.02, 7.92, -.04, 0, 0, .9, "#cfc6b0", pattern="brick")]
    b += balcony(2.6, 7.9, 3.2, 1.0, "bars", "#2a2b2e") + stairs(.3, 2.3, 3.2, 10, "#b0aaa0", d=1.8)
    b += rail(.25, .3, 1.5, 3.2, .95, "#2a2b2e")
    b += pane(3.4, 1.0, 3.2, 5.3, BROWN, 2, d=.6) + pane(5.7, 1.7, 3.9, 5.3, BROWN, 3)
    # the loggia cut into the front slope of the roof at the left, with its white balustrade and a little roof of its own
    b += [slab(.2, 4.4, 1.0, 4.2, 5.9, 9.6, white9, top=roof9), lean(-.1, 4.7, .6, 4.2, 9.6, 10.3, roof9)]
    b += pane(2.4, 1.6, 7.0, 9.0, BROWN, 2, d=1.0) + [slab(.4, 4.2, .4, 1.0, 6.9, 7.0, "#b0aaa0")]
    b += [slab(.4 + k * .19, .46 + k * .19, .5, .56, 7.0, 7.9, WHITE) for k in range(20)] + [slab(.35, 4.25, .45, .6, 7.9, 8.0, WHITE)]
    townk("247161231", "Biały dom z loggią w dachu, ul. Kręta 9A",
          "a house in white render of a raised ground floor with a white garage door, a first floor with brown windows and balcony "
          "doors behind a balcony of dark wrought bars reached by outside steps at the left, and an attic under a gable roof of "
          "dark brown sheet with its ridge across the drive; at the left a loggia cut into the front slope with a white balustrade "
          "and a brown window, under a little roof of its own. Seen: the front down the drive from the gate on Kręta, August "
          "2024; the sides and the back are guesses.",
          dict(wall=white9, side=white9, gable=white9, trim=white9, plinth="#cfc6b0", roof=roof9, frame=BROWN, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=5.9, plinth_m=.3, anchors=dict(front=[22.9680192, 53.8522475]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=11.5, rect_m=[0, 7.9, 0, 11.7], color=roof9,
                                               gable_windows=dict(count=1, width_m=.9, height_m=1.1, sill_m=7.2))], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=3.9, height_m=1.4, frame=BROWN) for a in (4.0, 8.5)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=3.9, height_m=1.4, frame=BROWN) for a in (4.0, 8.5)])),
          blocks=b, chimneys=[dict(t_m=4.2, d_m=4.6, top_m=12.4)])
    face, olive = "#e9e1b8", "#a8ad78"
    b = [slab(-.02, 8.22, -.04, 0, 0, .6, "#8e4a38", pattern="brick")]
    for t in (2.0, 5.6):
        b += pane(t, 1.5, 1.0, 2.4, WHITE, 2) + pane(t, 1.5, 3.8, 5.3, WHITE, 2)
    b += [slab(0, 7.4, -1.3, 0, 3.05, 3.2, "#6a4430")] + [slab(t - .1, t + .1, -1.3, -1.1, 0, 3.05, "#6a4430") for t in (.2, 3.7, 7.2)]
    b += [slab(0, 7.4, -1.32, -1.26, 3.2, 4.15, "#7a5038"), slab(0, 7.4, -1.34, -1.24, 4.1, 4.2, "#5a3a28")]
    b += [slab(.1 + k * .37, .26 + k * .37, -1.34, -1.24, 3.25, 4.1, "#a88058") for k in range(20)]
    # two wall dormers rising through the eave with little hipped roofs, and a timber summer-house roof by the drive
    for t0, t1 in ((.6, 3.4), (4.2, 7.0)):
        b += [slab(t0, t1, 0, 1.0, 7.0, 9.4, face, top=TIN), lean(t0 - .3, t1 + .3, -.4, 1.2, 9.4, 10.0, TIN)]
        b += pane((t0 + t1) / 2, 1.2, 7.6, 9.0, WHITE, 1)
    townk("440236607", "Kremowo-oliwkowy dom z długim drewnianym balkonem, ul. Kręta (bez numeru na mapie)",
          "a house of three storeys in pale cream render towards the drive and olive green on its sides, over a low plinth of red "
          "brick: white windows, a long timber balcony on dark brown posts across the first floor with a balustrade of shaped brown "
          "boards, two wall dormers rising through the eave, each with its own little hipped roof of brown sheet, the main roof of "
          "brown sheet low and hipped. Seen: the front and the south-eastern side down the drive of 9A, August 2024; the map gives "
          "it no number; the back is a guess.",
          dict(wall=face, side=olive, gable=olive, trim=WHITE, plinth="#8e4a38", roof=TIN, frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=7.0, plinth_m=.4, anchors=dict(front=[22.9677397, 53.8521741]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.6, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.6, rect_m=[0, 8.2, 0, 9.0], color=TIN)], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=.9, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.5, 5.0, 7.0) for y in (1.1, 3.9)]
                                  + [dict(at_m=a, width_m=.8, sill_m=6.0, height_m=.9, frame=WHITE) for a in (2.5, 5.0)]),
                       left=dict(openings=[dict(at_m=a, width_m=.9, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 6.5) for y in (1.1, 3.9)])),
          blocks=b, chimneys=[dict(t_m=5.0, d_m=5.5, top_m=11.4)])
    # --- Tytoniowa (September and August 2024; 14a and the block beside it July 2012). Frames: t from the left as seen from the
    # street, the front at d = 0.
    TY = view("ulica Tytoniowa", "2024-08 and 2024-09")
    townt, _ = writers(out, DATES, TY, "Street front read off Street View")
    salmon, lime, green = "#e6a98e", "#c8d65a", "#2f5a3a"
    b = [slab(-.02, 24.12, -.04, 0, .5, 9.9, salmon)] + [slab(a, c, -.06, 0, .5, 9.9, lime) for a, c in ((7.1, 14.6), (16.0, 23.1))]
    b += [slab(-.05, 24.15, -.1, 0, 9.9, 10.4, green), slab(-.03, 24.13, -.05, 0, 0, .5, "#a09a90")]
    for t in (3.9, 8.2, 13.3, 17.0, 21.6):
        for y in (1.1, 3.9, 6.7):
            b += pane(t, 1.3, y, y + 1.4, WHITE, 2, d=-.06)
    for t in (10.8, 19.4):
        b += pane(t, 1.0, 1.1, 3.1, WHITE, 1, d=-.06)
        b += balcony(t - 1.1, t + 1.1, 3.6, .9, "bars", "#3a3c40") + balcony(t - 1.1, t + 1.1, 6.4, .9, "bars", "#3a3c40")
        b += pane(t, 1.0, 3.6, 5.8, WHITE, 1, d=-.06) + pane(t, 1.0, 6.4, 8.6, WHITE, 1, d=-.06)
    townt("245272628", "Blok w pasy łososiowe i limonkowe, ul. Tytoniowa 8A",
          "a block of flats of three storeys under a flat roof edged with a dark green band, its front towards Tytoniowa painted "
          "in upright stripes of salmon pink and lime yellow, white windows, two stacks of balconies on dark steel bars in the lime "
          "stripes. Seen: the front over the low house 8F and its garden, September 2024, the ground floor behind trees; the ends "
          "and the back are guesses.",
          dict(wall=salmon, side=salmon, gable=salmon, trim=salmon, plinth="#a09a90", roof="#6a6c6e", frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=10.4, plinth_m=.5, anchors=dict(front=[23.0087633, 53.8547224]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.1, parts=[dict(kind="flat", rect_m=[0, 24.1, 0, 13.3], color="#6a6c6e")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (4.0, 9.0) for y in (1.1, 3.9, 6.7)])),
          blocks=b, chimneys=[])
    yel, red10 = "#e8c83a", "#d8452e"
    d10 = 4.3
    b = [slab(0, 70.5, d10 - .25, d10, 3.6, 4.8, red10), slab(70.5, 79.3, -.25, 0, 3.6, 4.8, red10), slab(70.25, 70.5, -.25, d10, 3.6, 4.8, red10)]
    for t0 in (3.0, 9.0, 18.0, 27.0, 36.0):
        b += [x for k in range(3) for x in pane(t0 + k * 1.5, 1.2, 1.2, 2.4, red10, 1, d=d10)]
    b += [slab(41.8, 43.4, d10 - .05, d10, .45, 2.6, "#5a3a2a"), slab(52.0, 55.0, d10 - .05, d10, .45, 2.8, "#56646c")] + [slab(t - .06, t + .06, d10 - .08, d10, .45, 2.8, WHITE) for t in (52.0, 53.5, 55.0)]
    b += [slab(71.5, 77.5, -.05, 0, .3, 2.8, "#56646c")] + [slab(t - .06, t + .06, -.08, 0, .3, 2.8, WHITE) for t in (71.5, 73.5, 75.5, 77.5)]
    b += [slab(30.0, 52.0, d10 - 1.4, d10, 0, .45, "#a8a294")] + rail(30.0, 52.0, d10 - 1.35, .45, .95, "#3a3c40", .4) + stairs(52.2, 56.0, .45, 2, "#a8a294", d=d10 - 1.4)
    townt("245272701", "Żółty sklep z czerwonym pasem pod okapem, ul. Tytoniowa 10",
          "a long shop hall of one storey in strong yellow under a flat roof, a deep red band along the top of the front (its "
          "lettering left out), small windows in red frames in groups of three, a brown door, glazed entrance doors in white frames "
          "up a long ramp with a steel rail, a glazed shop front at the eastern end standing forward. Seen: the front across the car "
          "park, August 2024; the ends and the back are guesses.",
          dict(wall=yel, side=yel, gable=yel, trim=yel, plinth="#a8a294", roof="#77797a", frame=red10, door="#5a3a2a", glass="#4d5a62"),
          eave_m=4.8, plinth_m=.45, anchors=dict(front=[23.0101613, 53.8546436]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.1, parts=[dict(kind="flat", rect_m=[0, 79.3, 0, 23.1], color="#77797a")], dormers=[]),
          blank=["back"], blocks=b, chimneys=[])
    pink16, cream16 = "#e4c7b6", "#efe2a8"
    b = [slab(-.02, 59.22, -.04, 0, 0, .9, "#a8a294")]
    stairs16 = (7.5, 29.5, 51.5)
    for t in stairs16:
        b += [slab(t - 1.6, t + 1.6, -.06, 0, .9, 10.8, cream16), slab(t - .6, t + .6, -.09, 0, 0, 2.2, "#6a4a3a")]
        b += [x for y in (3.4, 6.2, 9.0) for x in pane(t, .7, y, y + .9, WHITE, 1, d=-.06)]
    for t in [1.6, 3.8, 11.4, 14.0, 16.6, 19.2, 21.8, 24.4, 33.4, 36.0, 38.6, 41.2, 43.8, 46.4, 55.4, 57.6]:
        for y in (1.6, 4.4, 7.2):
            b += pane(t, 1.3, y, y + 1.4, "#e8ecf0", 2)
    townt("299817578", "Długi blok z trzema klatkami, ul. Tytoniowa 16",
          "a long block of flats of three storeys over a raised basement under a flat roof with a dark edge, its front to Tytoniowa "
          "in pale pinkish beige render, the three staircases marked by upright strips of cream yellow with small stair windows and "
          "brown entrance doors; white windows of two lights. Seen: the front from the street, August 2024, at a slant from the "
          "north and closer up only in a blurred view; the ends and the back are guesses.",
          dict(wall=pink16, side=pink16, gable=pink16, trim=pink16, plinth="#a8a294", roof="#5a5c5e", frame="#e8ecf0", door="#6a4a3a", glass="#4d5a62"),
          eave_m=10.8, plinth_m=.9, anchors=dict(front=[23.0153547, 53.8548029]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.15, parts=[dict(kind="flat", rect_m=[0, 59.2, 0, 13.5], color="#5a5c5e")], dormers=[]),
          facades=dict(back=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame="#e8ecf0") for a in (3.0, 12.0, 18.0, 24.0, 35.0, 41.0, 47.0, 56.0) for y in (1.6, 4.4, 7.2)])),
          blocks=b, chimneys=[])
    T12 = view("ulica Tytoniowa", "2012-07")
    townt12, _ = writers(out, DATES, T12, "Street front read off Street View")
    grey14, sea, brick14 = "#c3c5c0", "#6f9e8f", "#9a5a40"
    b = [slab(5.4, 8.7, -.05, 0, 2.6, 7.7, sea), slab(-.03, 13.83, -.04, 0, 0, .9, "#9a9a94")]
    b += [slab(4.8, 8.6, -1.4, 0, 0, 2.4, brick14, pattern="brick"), slab(4.6, 8.8, -1.6, 0, 2.4, 2.6, "#3a3a3a"), slab(5.3, 6.5, -1.43, -1.4, 0, 2.1, BROWN)]
    b += [x for t in (2.5, 4.6, 9.5, 12.1) for y in (2.55, 5.35) for x in pane(t, 1.3, y, y + 1.4, WHITE, 2)] + pane(7.5, .6, 5.6, 6.2, WHITE, 1)
    b += [x for t in (9.5, 10.8, 12.1) for x in pane(t, .7, .25, .8, WHITE, 1)]
    townt12("299969092", "Szary blok z zieloną klatką, ul. Tytoniowa 14a",
            "a small block of flats of two storeys over a basement under a flat roof, in grey render, the staircase marked by an "
            "upright strip of sea green with a small stair window, the entrance in a little porch of red brick under a flat dark "
            "canopy with a brown door; white windows of two lights, small basement windows. Seen: the front from the street, July "
            "2012 (the only pass); the ends and the back are guesses.",
            dict(wall=grey14, side=grey14, gable=grey14, trim=grey14, plinth="#9a9a94", roof="#4a4a4a", frame=WHITE, door=BROWN, glass="#4d5a62"),
            eave_m=7.7, plinth_m=.9, anchors=dict(front=[23.0136055, 53.8532924]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.15, parts=[dict(kind="flat", rect_m=[0, 13.8, 0, 9.0], color="#4a4a4a")], dormers=[]),
            facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 6.0) for y in (2.55, 5.35)])),
            blocks=b, chimneys=[])
    lime14 = "#8cb85a"
    b = [slab(4.3, 7.3, -.05, 0, 2.4, 13.0, sea), slab(-.03, 24.53, -.04, 0, 0, 1.0, "#9a9a94")]
    b += [slab(4.8, 11.5, -1.6, 0, 0, 2.7, brick14, pattern="brick"), slab(4.6, 11.7, -1.8, 0, 2.7, 2.9, "#3a3a3a"), slab(8.6, 10.2, -1.63, -1.6, 0, 2.3, BROWN)]
    b += [x for t in (1.4, 3.4, 8.1, 10.2, 13.5, 16.0, 18.5, 21.0, 23.0) for y in (3.1, 5.9, 8.7, 11.4) for x in pane(t, 1.3, y, y + 1.3, WHITE, 2)]
    b += [x for y in (4.4, 7.2, 10.0) for x in pane(5.8, .6, y, y + .6, WHITE, 1)] + [x for t in (13.5, 18.5, 23.0) for x in pane(t, 1.3, 1.0, 2.3, WHITE, 2)]
    townt12("299640538", "Szary blok z zieloną klatką i limonkowym szczytem, ul. Tytoniowa (obok 14a)",
            "a block of flats of four storeys over a basement under a flat roof, in grey render, its northern end wall painted lime "
            "green, the staircase marked by an upright strip of sea green with small stair windows, the entrance in a low porch of "
            "red brick under a flat dark roof with a brown door; white windows of two lights. The map gives it no number. Seen: the "
            "front and the northern end over 14a from the street, July 2012; the back is a guess.",
            dict(wall=grey14, side=grey14, gable=grey14, trim=grey14, plinth="#9a9a94", roof="#4a4a4a", frame=WHITE, door=BROWN, glass="#4d5a62"),
            eave_m=13.0, plinth_m=1.0, anchors=dict(front=[23.0134835, 53.8531360]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.15, parts=[dict(kind="flat", rect_m=[0, 24.5, 0, 9.0], color="#4a4a4a")], dormers=[]),
            facades=dict(left=dict(color=lime14, openings=[])), blocks=b, chimneys=[])
    # --- Łąkowa from 12 northwards (June 2019; 16 and 17 July 2012). Frames: t from the left as seen from the street, the
    # front at d = 0. The odd side faces east-south-east, the even side west-north-west.
    LK = view("ulica Łąkowa", "2019-06")
    townl, _ = writers(out, DATES, LK, "Street front read off Street View")
    L12 = view("ulica Łąkowa", "2012-07")
    townl12, _ = writers(out, DATES, L12, "Street front read off Street View")
    tile = "#9a4530"
    cream12 = "#e8e0cc"
    b = [slab(2.0, 8.6, -.06, 0, 7.0, 9.3, "#5a3a2a", pattern="timber", shape="gable", top=tile)] + pane(5.3, 1.4, 7.3, 8.5, WHITE, 2)
    b += balcony(3.6, 7.0, 3.6, .9, "bars", "#3a3230") + pane(4.4, .9, 3.6, 5.8, BROWN, 1) + pane(6.2, 1.0, 4.2, 5.5, BROWN, 2)
    townl("252114469", "Dom ze stromym czerwonym szczytem, ul. Łąkowa 12",
          "a house in cream render under a steep roof of red-brown tiles with its gable to the street, the top of the gable faced in "
          "dark brown boards with a window, a balcony on a dark railing before the upper floor; a garage under its own small tiled "
          "roof and a stack of firewood before it. Seen: from the street, June 2019, the right half of the front blurred in the "
          "panorama and behind thujas; the lower front, the sides and the back are guesses.",
          dict(wall=cream12, side=cream12, gable=cream12, trim=cream12, plinth="#8f8a84", roof=tile, frame=BROWN, door=BROWN, glass="#4d5a62", chimney="#9a4a36"),
          eave_m=5.0, plinth_m=.4, anchors=dict(front=[22.9678184, 53.8489942]),
          storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.2, bays_t_m=[2.4, 8.2])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.5, rect_m=[0, 10.6, 0, 9.9], color=tile)], dormers=[]),
          blocks=b, chimneys=[dict(t_m=3.0, d_m=6.0, top_m=10.2)])
    apricot, brown13 = "#e0a868", "#6e4a3c"
    b = [slab(-.02, 5.32, 2.26, 2.3, 0, 2.4, brown13), slab(5.28, 10.92, -.04, 0, 0, 2.4, brown13)]
    b += [slab(6.6, 9.4, -.06, 0, 0, 2.2, "#6a4a3a")] + [slab(6.6, 9.4, -.08, -.06, y, y + .03, "#4a3a30") for y in (.55, 1.1, 1.65)]
    b += stairs(.6, 1.6, 2.6, 8, "#b0aaa0", d=2.3) + rail(.6, 4.6, 1.2, 2.6, .9, "#3a3c40", .2)
    b += [slab(.6, 5.0, 1.2, 2.3, 2.45, 2.6, "#b0aaa0"), slab(4.0, 5.0, 2.24, 2.3, 2.6, 4.7, BROWN)]
    b += pane(2.5, 1.6, 3.2, 4.6, WHITE, 2, d=2.3) + pane(2.5, 1.6, 6.0, 7.4, WHITE, 2, d=2.3) + pane(2.5, .9, 8.8, 9.5, WHITE, 2, d=2.3)
    b += pane(8.2, 2.2, 3.2, 4.6, WHITE, 3) + pane(8.0, 2.0, 6.6, 7.9, WHITE, 3, d=2.3) + pane(8.6, .9, 8.8, 9.5, WHITE, 2, d=2.3)
    b += [slab(5.3, 10.9, -.1, 0, 6.0, 6.95, apricot), slab(5.25, 10.95, -.15, 2.3, 6.95, 7.05, "#d09858")]
    townl("252115474", "Morelowa kostka z garażem i schodami, ul. Łąkowa 13",
          "a cube of three storeys and a low attic in apricot render over a ground floor of dark brown: outside steps with a steel "
          "rail running up the recessed left part to the door, a brown garage door under the part standing forward at the right, "
          "which carries a terrace before a window of three lights; white windows, small ones under the eaves, a low hipped roof. "
          "Seen: the front from the street, June 2019; the sides and the back are guesses.",
          dict(wall=apricot, side=apricot, gable=apricot, trim=apricot, plinth=brown13, roof="#5a4a44", frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=10.0, plinth_m=.3, anchors=dict(front=[22.9675913, 53.8491203]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.9, rect_m=[0, 10.9, 2.3, 14.8], color="#5a4a44"),
                                          dict(kind="flat", rect_m=[5.3, 10.9, 0, 2.3], eave_m=6.0, color="#8a8480")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for a in (6.0, 11.0) for y in (3.2, 6.0)])),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=9.0, top_m=11.6)])
    grey14b = "#d6d0c2"
    b = tri(4.4, 7.8, 7.2, 8.9, BROWN) + pane(3.2, 1.2, 3.6, 4.9, BROWN, 2) + pane(8.8, 1.2, 3.6, 4.9, BROWN, 2)
    townl("252114472", "Szarobeżowy dom z trójkątnym oknem w szczycie, ul. Łąkowa 14",
          "a house in greyish beige render under a steep roof of dark brown sheet with its gable to the street and a triangular "
          "window high in it, brown windows. Seen: from the street, June 2019, half behind a big blue spruce and the right part "
          "blurred in the panorama; the ground floor, the sides and the back are guesses.",
          dict(wall=grey14b, side=grey14b, gable=grey14b, trim=grey14b, plinth="#8f8a84", roof="#5a3e34", frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=5.5, plinth_m=.4, anchors=dict(front=[22.9679316, 53.8491730]),
          storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.2, bays_t_m=[3.2, 8.8])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.7, rect_m=[0, 12.3, 0, 12.6], color="#5a3e34")], dormers=[]),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=7.0, top_m=10.4)])
    mint15 = "#d3e4d2"
    b = [slab(-.02, 12.12, -.04, 0, 0, .8, "#6e4a3c")] + balcony(.4, 4.6, 1.0, .9, "bars", "#2a2b2e") + balcony(.4, 4.6, 3.9, .9, "bars", "#2a2b2e")
    b += [x for y in (1.0, 3.9) for x in pane(1.6, .9, y, y + 2.1, WHITE, 1, d=.7) + pane(3.3, 1.4, y + .6, y + 2.0, WHITE, 2, d=.7)]
    b += [x for y in (1.6, 4.5) for x in pane(6.8, 1.4, y, y + 1.4, WHITE, 2) + pane(8.6, .8, y, y + 1.4, WHITE, 1)]
    townl("252115467", "Miętowa kostka z balkonami jeden nad drugim, ul. Łąkowa 15",
          "a cube of two storeys over a low ground floor in pale mint render scored in level lines, on a dark brown plinth, under a "
          "low hipped roof of dark grey sheet: two balconies on dark wrought bars one above the other in the recessed left part, "
          "white windows and balcony doors. Seen: the front over a tall hedge, June 2019; the sides and the back are guesses.",
          dict(wall=mint15, side=mint15, gable=mint15, trim=mint15, plinth="#6e4a3c", roof="#4f4f52", frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=6.9, plinth_m=.4, anchors=dict(front=[22.9676504, 53.8492933]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.4, rect_m=[0, 12.1, 0, 9.7], color="#4f4f52")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.0) for y in (1.6, 4.5)])),
          blocks=b, chimneys=[dict(t_m=6.0, d_m=5.0, top_m=9.4)])
    beige16 = "#dccab0"
    b = [slab(-.02, 10.42, -.05, 0, 0, 2.3, "#b0aca4", pattern="brick")]
    b += [x for y in (.9, 3.4, 6.2) for x in pane(2.6, 1.1, y, y + 1.3, BROWN, 2)] + pane(2.6, 1.0, 8.7, 9.3, BROWN, 2) + pane(7.0, 1.4, 8.7, 9.3, BROWN, 2)
    b += pane(7.0, 1.6, .9, 2.2, BROWN, 2) + [x for y in (3.0, 5.8) for x in pane(6.3, 1.0, y, y + 2.1, BROWN, 1) + pane(7.6, 1.0, y + .6, y + 2.0, BROWN, 2)]
    b += balcony(5.3, 8.6, 3.0, 1.0, "bars", "#5a3a2a") + balcony(5.3, 8.6, 5.8, 1.0, "bars", "#5a3a2a")
    b += [slab(-.1, 10.5, -.12, 0, 9.6, 9.9, "#5a3a2a")]
    townl12("252114477", "Beżowa kostka z kamiennym parterem, ul. Łąkowa 16",
            "a cube of three storeys and a low attic in beige render under a low roof edged with a dark brown fascia, its ground "
            "floor faced in grey stone tiles; brown windows of two lights, two balconies with brown railings one above the other at "
            "the right, small windows under the eaves. Seen: the end towards the street over the lawn, July 2012 (the only close "
            "pass); the long sides in part; the back is a guess.",
            dict(wall=beige16, side=beige16, gable=beige16, trim=beige16, plinth="#9a968c", roof="#5a4a44", frame=BROWN, door=BROWN, glass="#4d5a62"),
            eave_m=9.9, plinth_m=.3, anchors=dict(front=[22.9681500, 53.8494258]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.7, rect_m=[0, 10.4, 0, 9.6], color="#5a4a44")], dormers=[]),
            facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=BROWN) for a in (3.0, 7.0) for y in (.9, 3.4, 6.2)]),
                         right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=BROWN) for a in (3.0, 7.0) for y in (3.4, 6.2)])),
            blocks=b, chimneys=[])
    cream17 = "#e6dcc4"
    b = [slab(-.02, 11.02, -.04, 0, 0, 1.0, "#9a5a40", pattern="brick")]
    b += [x for y in (1.4, 4.2) for x in pane(1.6, 1.0, y, y + 2.1, BROWN, 1) + pane(3.0, 1.6, y + .6, y + 2.0, BROWN, 2)]
    b += [x for y in (2.0, 4.8) for x in pane(7.6, 2.0, y, y + 1.4, BROWN, 3)] + pane(2.6, .9, 7.6, 8.2, BROWN, 2) + pane(7.6, .9, 7.6, 8.2, BROWN, 2)
    b += [x for lv in (1.4, 4.2) for x in [slab(.3, 4.5, -1.1, 0, lv - .15, lv, "#5a3a28")] + slats(.35, 4.45, -1.06, lv, .95, "#5a3a28")]
    townl12("252115461", "Kremowa kostka z drewnianymi balkonami, ul. Łąkowa 17",
            "a cube of three storeys and a low attic clad in cream scored in level lines, on a plinth of red brick, under a low "
            "roof of brown sheet with a dark brown edge: two balconies with balustrades of brown boards one above the other at the "
            "left, brown windows of two and three lights, small windows under the eaves; a timber carport at the right end. Seen: "
            "the front over a brown board fence, July 2012; the sides and the back are guesses.",
            dict(wall=cream17, side=cream17, gable=cream17, trim=cream17, plinth="#9a5a40", roof="#5a3e30", frame=BROWN, door=BROWN, glass="#4d5a62"),
            eave_m=8.8, plinth_m=.4, anchors=dict(front=[22.9678724, 53.8495322]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.6, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.4, rect_m=[0, 11.0, 0, 9.6], color="#5a3e30")], dormers=[]),
            facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=BROWN) for a in (3.0, 7.0) for y in (2.0, 4.8)])),
            blocks=b, chimneys=[dict(t_m=4.0, d_m=5.0, top_m=11.2)])
    silicate = "#e4e2da"
    b = [slab(-.02, 8.02, -.04, 0, 2.9, 3.2, "#b8b6ae"), slab(.6, 2.6, -.05, 0, 0, 2.3, "#6a4a3a", pattern="timber")]
    b += pane(5.6, 1.3, .9, 2.2, BROWN, 2) + pane(2.2, 1.2, 4.2, 5.4, BROWN, 2) + pane(5.6, 1.2, 4.2, 5.4, BROWN, 2)
    b += [slab(2.0, 3.4, -2.6, -1.4, 0, 1.6, "#7a5a3a", pattern="timber"), dict(shape="gable", rect_m=[1.8, 3.6, -2.8, -1.2], from_m=1.6, to_m=2.3,
                                                                                       color="#7a5a3a", top="#5a3a28")]
    townl("252115462", "Niewykończony dom z białych bloczków, ul. Łąkowa 19",
          "an unfinished house of two storeys of bare white silicate blocks with a grey concrete ring beam between the floors, "
          "under a low hipped roof of dark grey standing-seam sheet; brown windows of two lights, a doorway closed with brown "
          "boards at the left; a little timber well-house with its own roof before it. Seen: the front from the street, June 2019; "
          "the sides and the back are guesses.",
          dict(wall=silicate, side=silicate, gable=silicate, trim=silicate, plinth="#a8a49c", roof="#4a4c50", frame=BROWN, door="#6a4a3a", glass="#4d5a62"),
          walls="brick", eave_m=6.3, plinth_m=.3, anchors=dict(front=[22.9680707, 53.8497229]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.0, rect_m=[0, 8.0, 0, 8.2], color="#4a4c50")], dormers=[]),
          blocks=b, chimneys=[])
    cream21, wood21 = "#ece6d6", "#8a5a3a"
    b = [slab(3.5, 6.1, -.05, 0, 0, 5.8, wood21, pattern="timber"), dict(shape="panel", rect_m=[3.5, 6.1, -.05, 0], from_m=5.8, to_m=8.4,
          line_m=[[0, 0], [30, 0]], outline_m=[[3.5, 5.8], [6.1, 5.8], [6.1, 6.95], [4.6, 8.35], [3.5, 7.35]], reach_m=[0, .05], color=wood21, top=wood21)]
    b += pane(2.9, .9, 1.0, 2.3, BROWN, 1) + pane(2.9, .9, 3.6, 4.9, BROWN, 1) + pane(6.7, .9, 3.6, 4.9, BROWN, 1) + pane(3.0, .7, 6.4, 7.2, BROWN, 1)
    townl("252115472", "Kremowy dom z pasem drewnianych paneli, ul. Łąkowa 21",
          "a house in cream render under a steep roof of dark brown sheet with its gable to the street, a band of brown panels like "
          "boards running up the middle of the front into the gable, brown windows beside it; a gate between piers of red brick "
          "with a little roof over the post with the number. Seen: the front from the street, June 2019; the sides and the back are "
          "guesses.",
          dict(wall=cream21, side=cream21, gable=cream21, trim=cream21, plinth="#8f8a84", roof="#5a3a2e", frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=5.8, plinth_m=.4, anchors=dict(front=[22.9682295, 53.8498683]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.0, rect_m=[0, 9.2, 0, 9.0], color="#5a3a2e")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=BROWN) for a in (3.0, 6.5) for y in (1.0, 3.6)])),
          blocks=b, chimneys=[dict(t_m=6.5, d_m=5.0, top_m=9.6)])
    townl("252115463", "Dom z gołych bloczków za tujami, ul. Łąkowa 23",
          "a house of two storeys of bare white silicate blocks never rendered, brown windows of two lights. Seen: a strip of the "
          "front between tall thujas, June 2019; the roof was not seen and the surface model shows no building here yet, so its "
          "height and roof are guesses, as are the sides and the back.",
          dict(wall=silicate, side=silicate, gable=silicate, trim=silicate, plinth="#a8a49c", roof="#5a4a44", frame=BROWN, door=BROWN, glass="#4d5a62"),
          walls="brick", eave_m=6.0, plinth_m=.4, anchors=dict(front=[22.9684082, 53.8499924]),
          storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.2, bays_t_m=[2.4, 6.4]), dict(sill_m=3.8, height_m=1.3, width_m=1.2, bays_t_m=[2.4, 6.4])],
          front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=7.8, rect_m=[0, 8.8, 0, 9.3], color="#5a4a44")], dormers=[]),
          blocks=[], chimneys=[])
    beam = "#6a4430"
    b = [slab(4.65, 4.85, -.12, -.06, 6.2, 8.75, beam), slab(1.4, 8.1, -.12, -.06, 6.1, 6.3, beam)]
    b += [dict(shape="panel", rect_m=[a, c, -.13, -.06], from_m=6.3, to_m=8.2, line_m=[[0, -.06], [30, -.06]], outline_m=o, reach_m=[0, .07], color=beam, top=beam)
          for a, c, o in ((2.6, 4.7, [[2.6, 6.3], [2.9, 6.3], [4.7, 7.9], [4.7, 8.2]]), (4.8, 6.9, [[6.6, 6.3], [6.9, 6.3], [4.8, 8.2], [4.8, 7.9]]))]
    b += pane(2.3, 1.0, 1.0, 2.3, WHITE, 2) + pane(6.4, 1.3, 1.0, 2.3, WHITE, 2) + pane(2.6, 1.0, 3.6, 4.8, WHITE, 2) + pane(6.4, 1.2, 3.6, 4.8, WHITE, 2)
    b += [slab(4.25, 5.15, -.05, 0, .9, 3.0, BROWN), slab(3.9, 5.5, -1.0, 0, 3.0, 3.12, "#4a3a30")] + stairs(4.1, 5.3, .9, 3, "#a8443a", d=0)
    b += rail(3.95, 4.0, -1.0, .9, .9, "#2a2b2e") + rail(5.4, 5.45, -1.0, .9, .9, "#2a2b2e")
    townl("252114478", "Dom z białych bloczków z drewnianą więźbą w szczycie, ul. Łąkowa 18",
          "an unfinished house of bare white silicate blocks under a steep roof of dark brown sheet with its gable to the street; "
          "high in the gable a timber tie beam with a king post and two braces in dark brown, white windows of two lights, the door "
          "in the middle under a small canopy up steps of red tiles with black rails. Seen: the front from the street, June 2019; "
          "the sides and the back are guesses.",
          dict(wall=silicate, side=silicate, gable=silicate, trim=silicate, plinth="#a8a49c", roof="#5a3a2e", frame=WHITE, door=BROWN, glass="#4d5a62"),
          walls="brick", eave_m=5.0, plinth_m=.9, anchors=dict(front=[22.9686996, 53.8498984]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.0, rect_m=[0, 9.5, 0, 11.4], color="#5a3a2e")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.2, frame=WHITE) for a in (3.0, 8.0) for y in (1.0, 3.6)])),
          blocks=b, chimneys=[dict(t_m=6.5, d_m=6.0, top_m=9.8)])
    pist = "#d8dc9c"
    b = [slab(-.02, 10.52, -.04, 0, 0, .5, "#6e4a3c"), dict(shape="gable", rect_m=[5.2, 9.2, -.3, 6.0], from_m=6.6, to_m=9.0, color=pist, top=tile)]
    b += pane(7.2, 1.1, 7.0, 8.0, WHITE, 2) + pane(7.2, 1.2, 4.0, 5.3, WHITE, 2) + pane(5.9, .5, 1.0, 2.2, WHITE, 1)
    b += [slab(2.2, 5.0, -1.0, 0, 3.4, 3.55, "#6a4430")] + [slab(t - .05, t + .05, -1.0, -.9, 3.55, 4.45, "#6a4430") for t in (2.25, 3.6, 4.95)]
    b += [dict(shape="panel", rect_m=[a, a + 1.35, -1.0, -.94], from_m=3.6, to_m=4.4, line_m=[[0, -.94], [30, -.94]], outline_m=o, reach_m=[0, .06], color="#6a4430", top="#6a4430")
          for a in (2.25, 3.6) for o in ([[a, 3.6], [a + .15, 3.6], [a + 1.35, 4.25], [a + 1.35, 4.4], [a + 1.2, 4.4], [a, 3.75]],
                                         [[a + 1.2, 3.6], [a + 1.35, 3.6], [a + 1.35, 3.75], [a + .15, 4.4], [a, 4.4], [a, 4.25]])]
    b += pane(3.6, 1.0, 3.6, 5.6, WHITE, 1)
    townl("252115468", "Pistacjowy dom z drewnianym balkonem, ul. Łąkowa 25",
          "a house in pale pistachio render on a dark brown plinth under a roof of brown tiles with its ridge along the street and a "
          "cross gable at the right with two white windows one above the other and dark brown bargeboards; a small balcony with a "
          "balustrade of brown boards laid crosswise before the upper floor at the left. Seen: the front from the street, June 2019, "
          "the ground floor behind a tree; the sides and the back are guesses.",
          dict(wall=pist, side=pist, gable=pist, trim=pist, plinth="#6e4a3c", roof=tile, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#9a4a36"),
          eave_m=6.6, plinth_m=.4, anchors=dict(front=[22.9685658, 53.8501180]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=9.7, rect_m=[0, 10.5, 0, 9.5], color=tile)], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.0) for y in (1.0, 4.0)])),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=5.0, top_m=10.4)])
    beige27, green27 = "#e8dcc0", "#4f7a5a"
    b = pane(4.5, 1.0, 3.6, 4.8, BROWN, 2) + [slab(3.9, 5.1, -.1, 0, 4.8, 5.1, "#8a6a4a")] + pane(4.0, .7, 6.4, 7.1, WHITE, 1)
    b += [slab(8.8, 11.3, -1.8, 0, 2.7, 2.85, "#8a6a4a"), lean(8.6, 11.5, -2.0, 0, 2.85, 3.4, green27)] + [slab(t - .08, t + .08, -1.8, -1.64, 0, 2.7, "#7a4a2a") for t in (8.9, 11.2)]
    townl("252115471", "Beżowy narożny dom pod zieloną blachą, ul. Łąkowa 27",
          "a house of two storeys in beige render under a half-hipped roof of green sheet with orange-brown edges, its gable end "
          "towards the corner with a window under a brown roller-blind box and a small one high in the gable; the entrance at the "
          "right under a lean-to of green sheet on timber posts with a terrace above; garden walls of grey field stone. Seen: the "
          "gable end and the eastern side from the corner, June 2019; the back is a guess.",
          dict(wall=beige27, side=beige27, gable=beige27, trim=beige27, plinth="#8f8a84", roof=green27, frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=5.9, plinth_m=.4, anchors=dict(front=[22.9687448, 53.8502039]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="half_hip", ridge="perpendicular", ridge_m=9.7, rect_m=[0, 11.3, 0, 9.9], color=green27)], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.2, frame=WHITE) for a in (3.0, 7.0) for y in (1.0, 3.6)])),
          blocks=b, chimneys=[dict(t_m=5.6, d_m=5.0, top_m=10.4)])
    # --- Cienista 2, 3 and 4 (August 2024); 1, 8, 9, 11 and 13 stand far back in their gardens and are not seen from the street.
    # Frames: t from the left as seen from the street.
    CI = view("ulica Cienista", "2024-08")
    townc, _ = writers(out, DATES, CI, "Street front read off Street View")
    grey2 = "#e2e0da"
    b = [slab(-.02, 9.22, -.04, 0, 0, .5, "#cfcbc2")] + pane(2.9, 1.3, 1.1, 2.5, BROWN, 2) + pane(2.9, 1.3, 3.9, 5.2, BROWN, 2) + pane(5.8, 1.5, 1.1, 2.5, BROWN, 3)
    b += pane(5.8, 1.5, 3.9, 5.3, BROWN, 3) + pane(3.6, .7, 6.0, 6.4, WHITE, 1) + pane(6.2, .7, 6.0, 6.4, WHITE, 1)
    b += [slab(6.8, 9.2, -1.6, 0, 3.4, 3.6, "#cfcbc2"), slab(7.0, 7.3, -1.5, -1.2, 0, 3.4, "#e2e0da"), slab(8.9, 9.2, -1.5, -1.2, 0, 3.4, "#e2e0da")]
    b += rail(6.85, 9.15, -1.55, 3.6, .95, "#6a4a3a", .25, ends=1.5) + [slab(7.6, 8.6, -.05, 0, .5, 2.6, BROWN)]
    townc("247162238", "Szarobiała kostka z balkonem nad gankiem, ul. Cienista 2",
          "a cube of two storeys in weathered greyish white render under a low hipped roof of dark sheet with a thin edge, brown "
          "windows of two and three lights, two small windows under the eaves, a balcony on a concrete slab with a brown railing "
          "carried on two posts over the porch at the right. Seen: the front from the street over the flower garden, August 2024; "
          "the sides and the back are guesses.",
          dict(wall=grey2, side=grey2, gable=grey2, trim=grey2, plinth="#cfcbc2", roof="#4a4446", frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=6.7, plinth_m=.5, anchors=dict(front=[22.9695888, 53.8527962]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.35, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.8, rect_m=[0, 9.2, 0, 9.4], color="#4a4446")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=BROWN) for a in (3.0, 6.5) for y in (1.1, 3.9)])),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=5.0, top_m=9.6)])
    cream3c = "#e8dfc4"
    townc("247162222", "Niski dom w kremowym sidingu, ul. Cienista 3",
          "a low house of one storey clad in cream horizontal siding under a gable roof of dark brown tiles with a brick chimney, a "
          "brown window towards the street. Seen: one corner between two big blue spruces from the gate, August 2024; most of the "
          "front, the sides and the back are guesses.",
          dict(wall=cream3c, side=cream3c, gable=cream3c, trim=cream3c, plinth="#8f8a84", roof="#5a3a30", frame=BROWN, door=BROWN, glass="#4d5a62", chimney="#9a4a36"),
          walls="timber", eave_m=3.3, plinth_m=.4, anchors=dict(front=[22.9692347, 53.8526682]),
          storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.2, bays_t_m=[2.4, 7.4])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.5, rect_m=[0, 9.6, 0, 7.7], color="#5a3a30")], dormers=[]),
          blocks=[], chimneys=[dict(t_m=4.0, d_m=3.5, top_m=7.2)])
    cream4, red4 = "#ece4cc", "#8a3a30"
    b = pane(2.4, 1.5, 1.0, 2.4, WHITE, 2) + pane(7.1, 1.6, 1.0, 2.4, WHITE, 2) + pane(4.6, 2.2, .7, 2.6, WHITE, 3)
    b += [slab(1.5, 3.3, -.15, 0, .9, 1.0, "#8a4a3a"), slab(6.2, 8.0, -.15, 0, .9, 1.0, "#8a4a3a"), slab(3.4, 6.1, -1.0, 0, 0, .6, "#b0aaa0")]
    b += rail(3.4, 6.1, -.95, .6, .85, "#8a8c8e", .3, ends=.9)
    townc("247162203", "Kremowy parterowy dom pod czerwoną blachą, ul. Cienista 4",
          "a house of one storey in cream render under a tall hipped roof of red-brown sheet with a brick chimney, white windows of "
          "two lights with brown sills and a French window of three lights in the middle onto a little terrace with a grey rail, "
          "brown downpipes. Seen: the front from the street over a low hedge, August 2024; the sides and the back are guesses.",
          dict(wall=cream4, side=cream4, gable=cream4, trim=cream4, plinth="#8f8a84", roof=red4, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#9a4a36"),
          eave_m=3.2, plinth_m=.5, anchors=dict(front=[22.9692090, 53.8528885]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=7.3, rect_m=[0, 9.7, 0, 8.7], color=red4)], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=1.0, height_m=1.3, frame=WHITE) for a in (3.0, 6.5)])),
          blocks=b, chimneys=[dict(t_m=5.8, d_m=4.0, top_m=8.2)])
    # --- Żeglarska 6 and 17 (September 2017) and 16 (August 2024); 7 and 8 are blurred in every panorama, 13 and 27 stand behind
    # other houses. Frames: t from the left as seen from the street.
    Z17 = view("ulica Żeglarska", "2017-09")
    townz17, _ = writers(out, DATES, Z17, "Street front read off Street View")
    Z24 = view("ulica Żeglarska", "2024-08")
    townz24, _ = writers(out, DATES, Z24, "Street front read off Street View")
    pink6 = "#d6a594"
    townz17("247156438", "Różowa kostka za ceglanym płotem, ul. Żeglarska 6",
            "a cube of two storeys in dusty pink render under a low roof with a dark edge, white windows of three lights, two on "
            "each floor; a fence of black bars between piers of red brick on a brick footing, thujas along it. Seen: the front and "
            "a little of the western side from the street, September 2017, the left side blurred in the panorama; the back is a guess.",
            dict(wall=pink6, side=pink6, gable=pink6, trim=pink6, plinth="#8f8a84", roof="#4a4446", frame=WHITE, door=BROWN, glass="#4d5a62"),
            eave_m=8.2, plinth_m=.6, anchors=dict(front=[22.9727098, 53.8531815]),
            storeys=[dict(sill_m=1.3, height_m=1.5, width_m=1.8, bays_t_m=[2.5, 6.6], lights=3), dict(sill_m=4.6, height_m=1.5, width_m=1.8, bays_t_m=[2.5, 6.6], lights=3)],
            front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.0, rect_m=[0, 8.8, 0, 8.1], color="#4a4446")], dormers=[]),
            blocks=[], chimneys=[])
    white16, eternit = "#f0efea", "#8c8e8c"
    b = [dict(shape="gable", rect_m=[1.0, 6.0, -.1, 5.2], from_m=5.8, to_m=9.6, color=white16, top=eternit)] + pane(3.5, .8, 7.0, 7.9, WHITE, 2)
    b += pane(5.6, 1.1, 1.0, 2.3, WHITE, 2) + pane(3.6, .6, 1.3, 2.0, WHITE, 1) + pane(9.6, .9, 4.0, 4.7, WHITE, 2) + [slab(-.02, 13.42, -.04, 0, 0, .5, "#a8a49c")]
    townz24("247156419", "Stary biały dom pod eternitem, ul. Żeglarska 16",
            "an old house of one storey and a high attic in white render under a steep gable roof of grey corrugated asbestos sheet "
            "with a brick chimney, a cross gable over the left part of the front with a window under its peak, white windows, a "
            "grey plinth with small cellar windows. Seen: the front across a bare garden, August 2024, its right end behind a tree; "
            "the sides and the back are guesses.",
            dict(wall=white16, side=white16, gable=white16, trim=white16, plinth="#a8a49c", roof=eternit, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
            eave_m=5.8, plinth_m=.5, anchors=dict(front=[22.9711955, 53.8538774]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.2, rect_m=[0, 13.4, 0, 10.3], color=eternit)], dormers=[]),
            facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=1.0, height_m=1.2, frame=WHITE) for a in (3.0, 7.0)])),
            blocks=b, chimneys=[dict(t_m=4.5, d_m=5.0, top_m=11.0)])
    lav = "#c9ccd6"
    townz17("247156429", "Jasnoszara kostka na rogu, ul. Żeglarska 17",
            "a cube of two storeys and a low attic in pale bluish grey render under a low hipped roof with a dark edge, white "
            "windows, small ones under the eaves, the staircase lit by tall windows on the eastern side, a little porch with a "
            "railing at its foot; a fence of brown boards between piers of red brick. Seen: the front and the eastern side from the "
            "corner, September 2017, part of the view blurred; the back is a guess.",
            dict(wall=lav, side=lav, gable=lav, trim=lav, plinth="#8f8a84", roof="#4a4446", frame=WHITE, door=BROWN, glass="#4d5a62"),
            eave_m=8.9, plinth_m=.6, anchors=dict(front=[22.9716807, 53.8534816]),
            storeys=[dict(sill_m=1.2, height_m=1.4, width_m=1.3, bays_t_m=[2.8, 7.4]), dict(sill_m=4.2, height_m=1.4, width_m=1.3, bays_t_m=[2.8, 7.4]),
                     dict(sill_m=7.2, height_m=.6, width_m=.8, bays_t_m=[2.8, 7.4])],
            front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.4, rect_m=[0, 10.6, 0, 9.3], color="#4a4446")], dormers=[]),
            facades=dict(left=dict(openings=[dict(at_m=4.5, width_m=.8, sill_m=y, height_m=1.6, frame=WHITE) for y in (2.4, 5.4)]
                                   + [dict(at_m=7.5, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for y in (1.2, 4.2)])),
            blocks=[], chimneys=[dict(t_m=5.0, d_m=5.0, top_m=11.2)])
    # --- Wioślarska 15 (July 2012); 3 stands far back down a path, 18 and 20 behind the yards, not told apart for sure.
    WI = view("ulica Wioślarska", "2012-07")
    townw, _ = writers(out, DATES, WI, "Street front read off Street View")
    grey15 = "#d9d4ca"
    b = [slab(-.3, 4.8, -1.4, 0, 2.85, 3.1, "#cfcbc2"), slab(-.05, 9.85, -.15, 0, 7.4, 7.7, "#a8402e")]
    b += [slab(t - .2, t + .2, -1.35, -.95, 0, 2.85, "#c9c4ba") for t in (-.1, 4.4)] + [slab(-.1, 4.4, -1.35, -1.25, 0, .5, "#c9c4ba")]
    b += rail(-.25, 4.75, -1.35, 3.1, .95, "#8a8c8e", .2, ends=1.3)
    b += pane(1.7, .9, .6, 2.8, WHITE, 1) + pane(2.9, 1.2, 1.2, 2.8, WHITE, 2) + pane(1.8, 1.4, 3.6, 5.8, WHITE, 2) + pane(7.0, 1.6, 1.3, 2.8, WHITE, 2) + pane(7.0, 1.6, 4.3, 5.8, WHITE, 2)
    b += [slab(1.0 + k * .7, 1.5 + k * .7, -1.42, -1.3, .45, .65, "#4a8a3a") for k in range(4)]
    townw("247158810", "Jasnoszary dom z balkonem nad gankiem, ul. Wioślarska 15",
          "a house of two storeys in pale greyish beige render under a flat roof edged with red sheet: at the left a porch under a "
          "balcony on two square pillars, the balcony with a light grey wrought railing and the porch wall hung with boxes of "
          "flowers, white windows of two lights at the right, the house number on a white plate. Seen: the front from the street, "
          "July 2012, the left side blurred in the panorama; the sides and the back are guesses.",
          dict(wall=grey15, side=grey15, gable=grey15, trim=grey15, plinth="#a8a49c", roof="#6a6c6e", frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=7.6, plinth_m=.4, anchors=dict(front=[22.9727842, 53.8534871]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.15, parts=[dict(kind="flat", rect_m=[0, 9.8, 0, 14.2], color="#6a6c6e")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (4.0, 9.0) for y in (1.3, 4.3)])),
          blocks=b, chimneys=[dict(t_m=6.0, d_m=7.0, top_m=8.6)])
    # --- Żywiczna 1 (August 2024) and the new house at Nowomiejska 135 (2024).
    ZY = view("ulica Żywiczna", "2024-08")
    towny, _ = writers(out, DATES, ZY, "Street front read off Street View")
    brown1, green1 = "#7a4a30", "#2f6a4a"
    b = [slab(-.05, .1, -.05, 7.8, .6, 3.0, green1), slab(5.3, 5.45, -.05, 5.5, .6, 3.0, green1), slab(-.05, 5.45, -.08, 0, .55, .7, green1)]
    b += [slab(1.7, 2.9, -.1, 0, 1.0, 2.5, "#f2f0ea"), slab(1.85, 2.75, -.12, -.1, 1.15, 2.35, "#a8362e"), slab(2.3, 2.9, -.1, 0, 4.0, 4.6, "#4a3a2a")]
    towny("1106005615", "Brązowy drewniany dom z zielonymi narożnikami, ul. Żywiczna 1",
          "an old timber house of one storey boarded horizontally and stained brown, on a whitewashed plinth, its gable to the street "
          "under a steep roof of grey corrugated asbestos sheet; corner boards, the eaves board and window casings painted green, one "
          "white window with a red blind in the gable wall and a little window under the peak; a low wing at the back. Seen: the "
          "street gable and the southern side from the corner, August 2024; the back is a guess.",
          dict(wall=brown1, side=brown1, gable=brown1, trim=green1, plinth="#e6e2d8", roof="#8c8e8c", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=3.0, plinth_m=.6, anchors=dict(front=[22.9669436, 53.8522702]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.0, rect_m=[0, 5.4, 0, 7.8], color="#8c8e8c"),
                                          dict(kind="gable", ridge="parallel", ridge_m=4.6, rect_m=[5.4, 8.4, 5.5, 8.0], color="#8c8e8c")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=1.0, height_m=1.3, frame=WHITE) for a in (2.5, 5.5)])),
          blocks=b, chimneys=[dict(t_m=2.7, d_m=4.5, top_m=6.6)])
    NM = view("ulica Nowomiejska", "2024")
    townn, _ = writers(out, DATES, NM, "Street front read off Street View")
    w135 = "#f4f3ef"
    b = [slab(7.6, 10.5, -.1, 0, 0, 2.6, "#9a6a44"), slab(8.3, 9.8, -.1, 0, 3.6, 5.5, "#4d5a62"), slab(8.3, 9.8, -.12, -.1, 3.6, 3.7, "#9a6a44")]
    b += rail(8.3, 9.8, -.2, 3.7, .9, "#3a3a3a", .1) + [slab(-.02, 7.02, 4.6, 4.7, 0, .4, "#b0aaa0")]
    b += [slab(4.2, 5.2, 4.6, 4.7, 0, 2.2, BROWN)]
    townn("1106005709", "Nowy biały dom z garażem w szczycie, ul. Nowomiejska 135",
          "a new house: towards the street a narrow tall gable of white render with a wide brown sectional garage door and above it a "
          "French window of brown frames with a black wrought railing, under a steep roof of light brown tiles; behind and to the left "
          "the main body of one storey and an attic in cream render with solar panels on its street slope. Seen: the front down the "
          "drive from the gate, 2024; the sides and the back are guesses.",
          dict(wall=w135, side=w135, gable=w135, trim=w135, plinth="#b0aaa0", roof="#9a7a5a", frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=3.6, plinth_m=.3, anchors=dict(front=[22.9694093, 53.8506905]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.2, rect_m=[7.0, 11.1, 0, 9.0], color="#9a7a5a"),
                                          dict(kind="gable", ridge="parallel", ridge_m=7.6, rect_m=[0, 11.1, 4.7, 16.1], color="#9a7a5a")], dormers=[]),
          blocks=b, chimneys=[])
    return out
