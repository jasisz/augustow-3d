"""The rest of ulica Wojska Polskiego that took its look from the generic recipe, read off Street View (round six): the houses
past the roundabout from 56 to 71 and the shop building behind 67. The plans from the map, the eaves and ridges from the GUGiK
surface model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import balcony, rail, stairs, writers

VIEW24 = {"name": "Google Street View, ulica Wojska Polskiego past the roundabout, September 2024 (looked at in a browser; visual reference only, not copied)",
          "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
VIEW26 = {"name": "Google Street View, ulica Wojska Polskiego by Ziemiańska, May 2026 (looked at in a browser; visual reference only, not copied)",
          "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2026-05", "status": "Observed"}
DATES = {"439567086": (1995, 2015, "house of one storey and an attic under a half-hipped roof of green tiles"),
         "439567110": (1960, 1985, "small house with a big wall dormer under standing-seam sheet"),
         "439567080": (1995, 2010, "villa with curved wall dormers under a hipped roof"),
         "439567164": (1975, 1995, "house of two storeys and an attic with a terrace over the ground floor"),
         "439567158": (1960, 1980, "cube of two storeys under a hipped roof"),
         "439567046": (1965, 1985, "cube of two storeys under a hipped roof, re-rendered"),
         "439567157": (1970, 1990, "cube of two storeys under a low hipped roof"),
         "439567122": (2000, 2015, "office building with a glass corner"),
         "439567030": (1930, 1960, "small old house with its gable to the street"),
         "439567128": (1985, 2005, "shop building with its gable to the street"),
         "245272681": (2000, 2015, "narrow shop house with tall windows"),
         "439567049": (1950, 1975, "house of one storey and an attic, later clad in siding"),
         "439567135": (1975, 2000, "garages of bare concrete blocks"),
         "439564887": (1955, 1980, "house of one storey and an attic with a cross gable and a wall dormer"),
         "439567028": (1970, 1990, "cube of two storeys with brick pilasters and a balcony"),
         "439567096": (2010, 2022, "cube of two storeys on a high base"),
         "439564872": (1950, 1975, "house with its gable to the street and a wing behind"),
         "268867026": (1960, 1985, "house of one storey and an attic with its gable to the old road"),
         "268867040": (1960, 1990, "long farm building under brown sheet"),
         "232510312": (2005, 2020, "restaurant under a hipped roof with a row of dormers")}
W, BROWN, DARK = "#f1efe8", "#7a4a30", "#4a3028"


def dates():
    return _dates(DATES)


def slab(a, b, d0, d1, y0, y1, color, **more):
    return dict(rect_m=[round(a, 3), round(b, 3), round(d0, 3), round(d1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **more)


def entries(h):
    out = []
    town, _ = writers(out, DATES, VIEW24, "Street front read off Street View")
    town26, _ = writers(out, DATES, VIEW26, "Street front read off Street View")

    # --- Wojska Polskiego 56 (September 2024, past a hedge of thujas): one storey and an attic in pale yellow-green render under a
    # half-hipped roof of dark green tiles; the gable end faces the street with a French window of two brown leaves behind a steel
    # rail in the gable; the long south-west side has two roof windows, a yellow brick chimney and the entrance near the back corner
    # in a surround of brown brick. The surveyed house is about 10.5 m wide, a little narrower than the mapped 12.3 m: the outline
    # is kept. Frame: t along the south-eastern gable end from the south-west, d north-westwards.
    green, tile = "#cfd29e", "#3d5444"
    blocks = rail(4.9, 6.7, -.12, 4.25, .9, "#5a4a40", .12) + [slab(4.85, 6.75, -.18, 0, 4.15, 4.25, "#b9b4aa")]
    town("439567086", "Dom pod zieloną dachówką, ul. Wojska Polskiego 56",
         "one storey and an attic in pale yellow-green render under a half-hipped roof of dark green tiles, its gable end to the street with a "
         "French window of two brown leaves behind a steel rail in the gable, white soffits under the eaves; on the south-west side two roof "
         "windows, a chimney of yellow brick and the entrance near the back corner in a surround of brown brick. Seen: the gable end above the "
         "hedge and the south-west side, September 2024; the ground floor of the front is behind thujas and its windows are guesses; the north-east "
         "side and the back are guesses. The surveyed roof is about 10.5 m wide, a little narrower than the mapped outline, which is kept.",
         dict(wall=green, side=green, gable=green, trim=green, plinth="#8a7a66", roof=tile, frame=BROWN, door="#6a4430", glass="#4d5a62", chimney="#d2ad62"),
         eave_m=4.0, plinth_m=.35, anchors=dict(front=[22.9697515, 53.8360803]),
         storeys=[dict(sill_m=.95, height_m=1.4, width_m=1.2, bays_t_m=[3.0, 9.0]), dict(sill_m=4.25, height_m=2.1, width_m=1.6, bays_t_m=[5.8])],
         front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.5, parts=[dict(kind="half_hip", ridge="perpendicular", ridge_m=8.5, hip_from=.75, color=tile)],
                   dormers=[]),
         facades=dict(left=dict(plain=True, openings=[dict(at_m=4.0, width_m=1.2, sill_m=.95, height_m=1.4, frame=BROWN), dict(at_m=8.5, width_m=1.2, sill_m=.95, height_m=1.4, frame=BROWN)],
                                doors=[dict(t_m=14.6, width_m=1.0, height_m=2.15, steps=1, color="#a0683e")])),
         chimneys=[dict(t_m=3.5, d_m=9.5, top_m=9.4)], blocks=blocks)

    # --- Wojska Polskiego 58 (September 2024): a small house of one storey and an attic in pale cream render under brown standing-seam
    # sheet, hipped at its south-west end; a big wall dormer on the left of the front under its own hipped cap with one window of two
    # brown leaves; below it a window of two leaves and a narrow one; a gable to the north-east with a small attic window; a red brick
    # chimney; a brown board fence. Frame: t along the front from the south-west, d north-westwards.
    cream, sheet = "#e8e2be", "#6b4a3e"
    town("439567110", "Dom z dużą lukarną, ul. Wojska Polskiego 58",
         "a small house of one storey and an attic in pale cream render under brown standing-seam sheet, hipped at its south-west end; a big wall "
         "dormer on the left of the front under its own hipped cap with one brown window of two leaves; below it a window of two leaves and a narrow "
         "one, brown frames; the north-east gable with a small attic window; a red brick chimney; a fence of brown boards. Seen: the front and the "
         "north-east gable above the shrubs, September 2024; the left end of the ground floor, the south-west end and the back are guesses.",
         dict(wall=cream, side=cream, gable=cream, trim=cream, plinth="#a8a294", roof=sheet, frame=BROWN, door="#6a4430", glass="#4d5a62", chimney="#8a4a3a"),
         eave_m=2.9, plinth_m=.3, anchors=dict(front=[22.9695404, 53.8358729]),
         storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.0, bays_t_m=[1.5, 6.1]), dict(sill_m=.9, height_m=1.3, width_m=.5, bays_t_m=[8.5])],
         front=dict(doors=[], balconies=[],
                    gables=[dict(t0_m=3.4, t1_m=7.6, eave_m=6.2, peak_m=7.0, kind="gable", trim=False, roof_color=sheet,
                                 window=dict(width_m=1.1, height_m=1.4, sill_m=3.7))]),
         roof=dict(overhang_m=.4, parts=[dict(kind="half_hip", ridge="parallel", ridge_m=7.2, hip_from=.3, color=sheet)]),
         facades=dict(right=dict(plain=True, openings=[dict(at_m=4.8, width_m=.6, sill_m=4.4, height_m=.9, frame=BROWN)])),
         chimneys=[dict(t_m=4.0, d_m=4.5, top_m=8.0)])

    # --- Wojska Polskiego 60 (September 2024): a large villa of one storey and an attic in sand-coloured render over a grey base, under a
    # hipped roof of brown tiles; two wall dormers with curved tops, the larger over the entrance with a window of three lights under a
    # fanlight, the smaller to the right with a round-headed window; a portico of two white columns under a flat canopy before a brown
    # double door at the head of grey steps; a brown garage door at the left end; white windows; two brick chimneys. The mapped
    # outline sits about 3 m behind the house seen on the surveyed model; it is kept. Frame: t along the front from the south-west.
    sand, tile = "#dccfaa", "#5a3e34"
    blocks = [slab(9.05, 9.35, -1.6, -1.3, .7, 3.2, W), slab(11.55, 11.85, -1.6, -1.3, .7, 3.2, W), slab(8.8, 12.1, -1.9, 0, 3.2, 3.4, "#e6dfcc")]
    blocks += stairs(8.9, 12.0, .7, 4, "#a6a39c", d=-1.6, pad=1.6)
    blocks += [slab(1.25, 4.05, -.06, 0, 0, 2.4, "#6a3a30")] + [slab(1.25, 4.05, -.08, 0, y, y + .03, "#5a2e26") for y in (.6, 1.2, 1.8)]
    town("439567080", "Willa z łukowymi lukarnami, ul. Wojska Polskiego 60",
         "a large villa of one storey and an attic in sand-coloured render over a grey base, under a hipped roof of brown tiles; two wall dormers "
         "with curved tops, the larger over the entrance with a window of three lights under a fanlight, the smaller to the right with a round-headed "
         "window; a portico of two white columns under a flat canopy before a brown double door at the head of grey steps; a brown garage door at "
         "the left end; white windows; two brick chimneys. Seen: the whole front, September 2024; the sides and the back are guesses. The mapped "
         "outline lies about 3 m behind the house of the surveyed model; it is kept as it is.",
         dict(wall=sand, side=sand, gable=sand, trim=sand, plinth="#a6a39c", roof=tile, frame=W, door="#4a2a22", glass="#55626a", chimney="#8a4a3a"),
         eave_m=3.6, plinth_m=.7, anchors=dict(front=[22.9688054, 53.8357074]),
         storeys=[dict(sill_m=1.2, height_m=1.5, width_m=1.0, bays_t_m=[5.0, 6.5, 14.6, 16.4]), dict(sill_m=1.2, height_m=1.5, width_m=.5, bays_t_m=[7.6])],
         front=dict(doors=[dict(t_m=10.45, width_m=1.6, height_m=2.4, steps=0)], balconies=[],
                    gables=[dict(t0_m=8.4, t1_m=12.6, eave_m=6.6, peak_m=8.2, kind="arched", trim=True, roof_color=tile,
                                 openings=[dict(width_m=2.0, height_m=1.0, sill_m=4.5), dict(width_m=1.5, height_m=.75, sill_m=6.2, arched=True)]),
                            dict(t0_m=14.4, t1_m=16.8, eave_m=6.0, peak_m=7.0, kind="arched", trim=True, roof_color=tile,
                                 window=dict(width_m=.9, height_m=1.0, sill_m=4.5, arched=True))]),
         roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.6, color=tile)]),
         chimneys=[dict(t_m=7.6, d_m=5.5, top_m=9.6), dict(t_m=12.8, d_m=5.5, top_m=9.6)], blocks=blocks)

    # --- Wojska Polskiego 62 (September 2024): two storeys and an attic, the ground floor in darker olive render and the floor above in
    # sage green, under a steep roof of grey standing-seam sheet with its eaves to the street, the corner over the left carried on a slim
    # post; across the left half the ground floor stands forward with a terrace on its roof behind an ornate black railing; brown windows,
    # a recessed attic window in a wall dormer at the left; a red brick chimney; on the right a small porch roof of brown tiles on timber
    # posts. Fence of red brick piers with black bars. Frame: t along the front from the south-west.
    sage, olive, grey = "#aeb08a", "#8e8c6c", "#8f918e"
    blocks = balcony(.1, 7.8, 3.0, 1.1, "#a39f92", "#262626", .12)
    blocks += [slab(-1.6, -1.45, -1.2, -1.05, 0, 7.0, "#3a3a38")]
    blocks += [slab(15.4, 17.6, 2.0, 4.6, 2.7, 2.9, "#7a3e30"), slab(15.45, 17.55, 2.0, 4.6, 2.9, 3.4, "#7a3e30", shape="tent",
                                                                    plan_m=[[15.45, 2.0], [17.55, 2.0], [17.55, 4.6], [15.45, 4.6]], ridge_m=[[16.5, 2.0], [16.5, 4.6]])]
    blocks += [slab(t - .07, t + .07, d - .07, d + .07, 0, 2.7, "#6a4a36") for t in (15.6, 17.4) for d in (2.1,)]
    town("439567164", "Oliwkowy dom z tarasem, ul. Wojska Polskiego 62",
         "two storeys and an attic, the ground floor in darker olive render and the floor above in sage green, under a steep roof of grey "
         "standing-seam sheet with its eaves to the street, its left corner carried on a slim post; across the left half the ground floor stands "
         "forward with a terrace on top behind an ornate black railing; brown windows, a recessed attic window in a wall dormer at the left; a red "
         "brick chimney; a small porch roof of brown tiles on timber posts at the right end. Seen: the front, September 2024; the sides and the back "
         "are guesses.",
         dict(wall=sage, side=sage, gable=sage, trim=sage, plinth="#6f6d58", roof=grey, frame=BROWN, door="#5a3a2a", glass="#4d5a62", chimney="#9a4a3a",
              ground=olive),
         eave_m=7.0, plinth_m=.35, ground_m=3.0, anchors=dict(front=[22.9681311, 53.8353627]),
         storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.5, bays_t_m=[5.5]), dict(sill_m=1.0, height_m=1.3, width_m=1.0, bays_t_m=[10.1]),
                  dict(sill_m=1.0, height_m=1.3, width_m=.6, bays_t_m=[13.0]), dict(sill_m=3.6, height_m=2.0, width_m=1.0, bays_t_m=[5.75]),
                  dict(sill_m=3.6, height_m=1.4, width_m=2.0, bays_t_m=[9.5, 12.5])],
         front=dict(doors=[], balconies=[],
                    gables=[dict(t0_m=4.6, t1_m=6.9, eave_m=8.5, peak_m=8.9, kind="gable", trim=False, roof_color=grey,
                                 window=dict(width_m=1.3, height_m=1.6, sill_m=6.6))]),
         roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="parallel", ridge_m=11.6, color=grey, verge_m=[1.6, .5])]),
         facades=dict(right=dict(plain=True, doors=[dict(t_m=3.3, width_m=1.0, height_m=2.1, steps=1)], openings=[dict(at_m=7.5, width_m=1.0, sill_m=4.0, height_m=1.3, frame=BROWN)])),
         chimneys=[dict(t_m=6.2, d_m=5.5, top_m=12.6)], blocks=blocks)

    # --- Wojska Polskiego 65b (May 2026, mostly behind spruces): a cube of two storeys in pale yellow render under a hipped roof of
    # brown sheet, a thin ledge between the storeys, white windows of three lights, the door near the middle up a few steps with a black
    # rail; a red brick chimney; a low black fence with arched bars. Frame: t along the north-western front from the north-east.
    yellow, sheet = "#ece0a6", "#6e4c3e"
    town26("439567158", "Żółty dom pod brązową blachą, ul. Wojska Polskiego 65b",
           "a cube of two storeys in pale yellow render under a hipped roof of brown sheet, a thin ledge between the storeys, white windows of three "
           "lights, the door near the middle up a few steps with a black rail, a red brick chimney; a low black fence with arched bars. Seen: the "
           "front between spruces, May 2026; the sides and the back are guesses.",
           dict(wall=yellow, side=yellow, gable=yellow, trim="#e3d59a", plinth="#a8a290", roof=sheet, frame=W, door="#5a4a40", glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=5.9, plinth_m=.5, anchors=dict(front=[22.9677384, 53.8346651]), string_courses_m=[3.1],
           storeys=[dict(sill_m=1.0, height_m=1.4, width_m=1.5, bays_t_m=[2.0, 6.2]), dict(sill_m=3.8, height_m=1.4, width_m=1.3, bays_t_m=[2.0, 6.2])],
           front=dict(doors=[dict(t_m=4.1, width_m=1.0, height_m=2.1, steps=3)], balconies=[]),
           roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.4, color=sheet)]),
           chimneys=[dict(t_m=4.6, d_m=5.0, top_m=9.4)], blocks=rail(3.55, 4.65, -1.0, .5, .9, "#262626"))

    # --- Wojska Polskiego 65C (May 2026): a cube of two storeys in cream render under a hipped roof of dark brown tiles; dark brown windows;
    # on the ground floor two pilasters of brown brick carry a flat canopy across the middle and right; a closed roller shutter over the right
    # window upstairs; a brick chimney. Frame: t along the north-western front from the north-east.
    cream, tile = "#efe3b8", "#4a3a34"
    blocks = [slab(4.4, 4.85, -.12, 0, 0, 3.1, "#6a3e30", pattern="brick"), slab(8.4, 8.85, -.12, 0, 0, 3.1, "#6a3e30", pattern="brick"),
              slab(4.0, 9.3, -.9, 0, 3.05, 3.2, "#5a5450")]
    town26("439567046", "Kremowy dom z ceglanymi pilastrami, ul. Wojska Polskiego 65C",
           "a cube of two storeys in cream render under a hipped roof of dark brown tiles; dark brown windows; two pilasters of brown brick carrying "
           "a flat canopy over the middle and right of the ground floor; a roller shutter over the right window upstairs; a brick chimney. Seen: the "
           "front and the near side above a hedge, May 2026; the far side and the back are guesses.",
           dict(wall=cream, side=cream, gable=cream, trim=cream, plinth="#9a8f80", roof=tile, frame=DARK, door="#4a3028", glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=5.7, plinth_m=.4, anchors=dict(front=[22.9672467, 53.8344640]),
           storeys=[dict(sill_m=1.0, height_m=1.35, width_m=1.5, bays_t_m=[3.4, 6.7]), dict(sill_m=3.6, height_m=1.4, width_m=1.5, bays_t_m=[3.4]),
                    dict(sill_m=3.4, height_m=1.6, width_m=1.3, bays_t_m=[7.4])],
           front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.3, color=tile)]),
           facades=dict(left=dict(plain=True, openings=[dict(at_m=m, width_m=.8, sill_m=s, height_m=1.3, frame=DARK) for m in (2.5, 5.5) for s in (1.0, 3.6)])),
           chimneys=[dict(t_m=4.0, d_m=4.6, top_m=9.2)], blocks=blocks)

    # --- Wojska Polskiego 67 (May 2026): a cube of two storeys in pale grey render under a low hipped roof of copper-brown sheet; dark brown
    # windows in white surrounds; panels of grooved beige render between the openings; over the entrance at the left a balcony slab with a
    # black railing of diamonds, the glazed dark door below up steps with the same railing; a plastered chimney. Frame: t along the
    # north-western front from the north-east.
    grey, copper, beige = "#e2e0da", "#9a5a44", "#d4c6a4"
    blocks = balcony(-.6, 4.5, 3.1, 1.3, "#7a6a5a", "#2b2b2b", .14)
    blocks += [slab(2.85, 4.85, -.04, 0, 4.2, 5.85, beige), slab(.75, 1.35, -.04, 0, .4, 2.6, beige)]
    blocks += [slab(2.85, 4.85, -.06, -.04, y, y + .025, "#b5a886") for y in (4.5, 4.85, 5.2, 5.55)]
    blocks += stairs(1.2, 3.6, .55, 3, "#9a8f86") + rail(1.15, 3.65, -.95, .55, .9, "#2b2b2b")
    town26("439567157", "Szary dom z balkonem w romby, ul. Wojska Polskiego 67",
           "a cube of two storeys in pale grey render under a low hipped roof of copper-brown sheet; dark brown windows in white surrounds; panels of "
           "grooved beige render between the openings; over the entrance at the left a balcony slab with a black railing of diamonds, the glazed dark "
           "door below up steps with the same railing; a plastered chimney. Seen: the front and the north-east side, May 2026; the far side and the "
           "back are guesses.",
           dict(wall=grey, side=grey, gable=grey, trim=grey, plinth="#8f5a4a", roof=copper, frame=DARK, door="#3a2e28", glass="#4d5a62", chimney="#cfcac0",
                surround=W),
           eave_m=6.9, plinth_m=.5, anchors=dict(front=[22.9668561, 53.8341771]),
           storeys=[dict(sill_m=.95, height_m=1.6, width_m=1.6, bays_t_m=[6.1], surround=True), dict(sill_m=4.3, height_m=1.55, width_m=1.6, bays_t_m=[6.1], surround=True),
                    dict(sill_m=3.2, height_m=2.65, width_m=1.4, bays_t_m=[2.1], surround=True)],
           front=dict(doors=[dict(t_m=2.4, width_m=1.4, height_m=2.4, steps=0)], balconies=[]),
           roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.2, color=copper)]),
           facades=dict(right=dict(plain=True, openings=[dict(at_m=m, width_m=.75, sill_m=s, height_m=1.4, frame=DARK) for m in (2.2, 6.4) for s in (1.0, 4.3)])),
           chimneys=[dict(t_m=6.8, d_m=5.0, top_m=10.4)], blocks=blocks)

    # --- Wojska Polskiego 69 (May 2026): an office building of three storeys in salmon-beige render under dark grey standing-seam sheet;
    # its north corner is a tall faceted bay of dark-framed glass rising into a glazed gable, a glazed triangle in the gable to the street;
    # a few small windows on the north-east side; a ramp with a steel rail before the entrance. Frame: t along the north-western front
    # from the north-east.
    salmon, slate, glass = "#e6c4a6", "#4f5153", "#3d4850"
    blocks = []
    for a, b in ((0.0, 5.6),):                                                             # the glass bay on the front
        blocks += [slab(a, b, -.4, 0, .2, 10.6, glass)]
        blocks += [slab(a + (b - a) * k / 5 - .04, a + (b - a) * k / 5 + .04, -.45, -.38, .2, 10.6, "#2a2c2e") for k in range(6)]
        blocks += [slab(a, b, -.45, -.38, y, y + .08, "#2a2c2e") for y in (3.2, 6.2, 9.0)]
    blocks += [slab(-.4, 0, 0, 3.2, .2, 9.0, glass)] + [slab(-.45, -.38, d - .04, d + .04, .2, 9.0, "#2a2c2e") for d in (0, 1.6, 3.2)]
    blocks += [slab(6.6, 9.6, -.08, 0, 8.9, 10.6, glass, shape="tent", plan_m=[[6.6, -.08], [9.6, -.08], [9.6, 0], [6.6, 0]], ridge_m=[[8.1, -.08], [8.1, 0]])]
    blocks += rail(5.9, 10.0, -1.6, .4, .95, "#b5b8ba") + [slab(5.9, 10.0, -1.6, 0, -.2, .4, "#a6a39c")]
    town26("439567122", "Biurowiec z przeszklonym narożnikiem, ul. Wojska Polskiego 69",
           "an office building of three storeys in salmon-beige render under dark grey standing-seam sheet; its north corner a tall faceted bay of "
           "dark-framed glass rising into a glazed gable, a glazed triangle in the gable to the street; small windows on the north-east side; a "
           "ramp with a steel rail before the entrance. Seen: the front and the north-east side, May 2026; the far side and the back are guesses.",
           dict(wall=salmon, side=salmon, gable=salmon, trim=salmon, plinth="#8f8a84", roof=slate, frame="#2a2c2e", door="#2a2c2e", glass=glass),
           eave_m=8.9, plinth_m=.25, anchors=dict(front=[22.9661522, 53.8338745]),
           storeys=[dict(sill_m=1.0, height_m=1.5, width_m=1.0, bays_t_m=[8.4])], front=dict(doors=[dict(t_m=7.0, width_m=1.2, height_m=2.4, steps=0)], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.3, color=slate)]),
           facades=dict(left=dict(plain=True, openings=[dict(at_m=m, width_m=.7, sill_m=s, height_m=1.3, frame="#2a2c2e") for m in (5.5, 8.0) for s in (1.0, 4.0, 7.0)])),
           blocks=blocks)

    # --- Wojska Polskiego 71 (May 2026): a small old house of one storey and an attic in weathered pale grey render under a steep roof of
    # grey sheet with its gable to the street, one small window in the gable, a brick chimney; it stands in a fenced lot of parked cars.
    # Frame: t along the north-western gable end from the north-east.
    old, asb = "#d3cdc0", "#8a8a86"
    town26("439567030", "Stary domek szczytem do ulicy, ul. Wojska Polskiego 71",
           "a small old house of one storey and an attic in weathered pale grey render under a steep roof of grey sheet with its gable to the street, one "
           "small window in the gable, a brick chimney; a door on the north-east side. Seen: the gable end and the north-east side over a fence, May "
           "2026; the windows of the ground floor are partly hidden and guessed, the far side and the back are guesses.",
           dict(wall=old, side=old, gable=old, trim=old, plinth="#9a958a", roof=asb, frame=W, door="#6a4a3a", glass="#4d5a62", chimney="#8a5a4a"),
           eave_m=3.0, plinth_m=.4, anchors=dict(front=[22.9659218, 53.8339071]),
           storeys=[dict(sill_m=.9, height_m=1.2, width_m=.9, bays_t_m=[2.6, 6.6])], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.8, color=asb,
                                                gable_windows=dict(count=1, width_m=.7, height_m=.9, sill_m=3.6))]),
           facades=dict(left=dict(plain=True, doors=[dict(t_m=6.0, width_m=.9, height_m=2.0, steps=1)])),
           chimneys=[dict(t_m=4.6, d_m=4.0, top_m=6.6)])

    # --- The shop building behind Wojska Polskiego 67 (439567128, May 2026): one storey and a tall attic in beige render under a grey
    # sheet roof with its gable to the street; four dark-framed windows in a row in the gable, a shop window and two brown garage doors
    # below; the sign over the door is left out. Frame: t along the north-western gable end from the north-east.
    beige = "#dcd3bf"
    blocks = [slab(1.0, 3.6, -.06, 0, 0, 2.6, "#6a4a3e"), slab(7.6, 10.4, -.06, 0, 0, 2.6, "#6a4a3e")]
    blocks += [slab(a, a + .03, -.08, 0, 0, 2.6, "#5a3e34") for a in (1.6, 2.2, 2.8, 8.2, 8.8, 9.6)]
    town26("439567128", "Pawilon sklepowy szczytem do ulicy przy Wojska Polskiego 67",
           "one storey and a tall attic in beige render under a grey sheet roof with its gable to the street; four dark-framed windows in a row in the "
           "gable, a shop door with a window between two brown garage doors below; the sign is left out. Seen: the gable end and the south-west side "
           "from Wojska Polskiego, May 2026; the rest is guessed.",
           dict(wall=beige, side=beige, gable=beige, trim=beige, plinth="#8a8680", roof="#9a9c9a", frame="#3a3a3a", door="#3a3a3a", glass="#4d5a62"),
           eave_m=5.0, plinth_m=.2, anchors=dict(front=[22.9669692, 53.8342246]),
           storeys=[dict(sill_m=.9, height_m=1.6, width_m=1.4, bays_t_m=[5.6])], front=dict(doors=[dict(t_m=4.4, width_m=1.0, height_m=2.3, steps=0)], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.3, color="#9a9c9a",
                                                gable_windows=dict(count=4, width_m=.7, height_m=1.1, sill_m=5.4))]),
           blocks=blocks)

    # --- The tall narrow shop house by Wojska Polskiego 37 (245272681, September 2024): its gable end to the street, rendered sage green
    # over a dark grey ground floor; three tall windows in dark grey frames run through the ground and first floors, the right one ending
    # below in a glazed door; three small windows in the gable; a dark grey roof with deep eaves on brackets. The shop lettering and the
    # cash machine are left out. Frame: t along the western gable end from the south.
    sage, dark = "#b9c3a8", "#6c706c"
    blocks = []
    for t in (2.15, 4.75, 7.3):
        blocks += [slab(t - .6, t + .6, -.06, 0, .15, 6.55, "#4a4e52"), slab(t - .52, t + .52, -.09, 0, .22, 6.48, "#55626a"),
                   slab(t - .52, t + .52, -.11, 0, 3.15, 3.3, "#4a4e52")]
    blocks += [slab(6.85, 7.75, -.12, 0, .22, 2.4, "#3a3e42")]
    town("245272681", "Wąska kamienica szczytem do ulicy przy Wojska Polskiego 37",
         "a tall narrow shop house with its gable end to the street, rendered sage green over a dark grey ground floor; three tall windows in dark grey "
         "frames run through the ground and first floors, the right one ending below in a glazed door; three small windows in the gable; a dark grey roof "
         "with deep eaves on brackets. Shop lettering and the cash machine are left out. Seen: the gable end and the corner, September 2024; the sides "
         "and the back are guesses.",
         dict(wall=sage, side=sage, gable=sage, trim=sage, plinth=dark, roof="#3c4044", frame="#4a4e52", door="#3a3e42", glass="#55626a", ground=dark),
         eave_m=7.9, plinth_m=.15, ground_m=3.2, anchors=dict(front=[22.9759003, 53.8404549]), storeys=[], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.7, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=12.3, color="#3c4044",
                                              gable_windows=dict(count=3, width_m=.9, height_m=1.3, sill_m=8.1))]),
         blocks=blocks)

    # --- Wojska Polskiego 57 (September 2024, the plate on the gate beside it reads 59): one storey and an attic clad in pale grey-beige
    # horizontal siding under brown sheet, its gable to the street with a pent skirt of the same sheet across it at the top of the ground
    # floor, two white windows below and one in the gable; a red brick chimney; a brown board fence. Frame: t along the gable end from
    # the north-east.
    siding, sheet = "#d8d2c0", "#6e4a3e"
    town("439567049", "Dom w sidingu szczytem do ulicy, ul. Wojska Polskiego 57",
         "one storey and an attic clad in pale grey-beige horizontal siding under brown sheet, its gable to the street with a pent skirt of the same sheet "
         "across it at the top of the ground floor, two white windows below and one in the gable, windows along the south-west side; a red brick chimney; "
         "a brown board fence. The number plate on the gate beside it reads 59; the map's 57 is kept. Seen: the gable end and the south-west side behind a "
         "spruce, September 2024; the far side and the back are guesses.",
         dict(wall=siding, side=siding, gable=siding, trim=siding, plinth="#8a8680", roof=sheet, frame=W, door="#6a4a3a", glass="#4d5a62", chimney="#8a4a3a"),
         eave_m=3.2, plinth_m=.35, walls="timber", anchors=dict(front=[22.9702519, 53.8357795]),
         storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.0, bays_t_m=[2.8, 4.4])], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.6, color=sheet,
                                              gable_windows=dict(count=1, width_m=.9, height_m=1.1, sill_m=4.0))]),
         facades=dict(right=dict(plain=True, openings=[dict(at_m=m, width_m=1.0, sill_m=.9, height_m=1.3, frame=W) for m in (2.5, 5.0, 7.5)])),
         chimneys=[dict(t_m=5.0, d_m=4.0, top_m=7.4)], blocks=[slab(-.3, 10.6, -.7, 0, 2.95, 3.15, sheet)])

    # --- The garages beside it (439567135, September 2024): a low row of bare grey concrete blocks under a flat roof, narrow end to the street.
    town("439567135", "Garaże z pustaków przy Wojska Polskiego 57",
         "a low row of garages of bare grey concrete blocks under a flat roof with a thin dark edge, its narrow end to the street. Seen: the end and the "
         "north-east side over a fence, September 2024; the doors on the far side are guesses.",
         dict(wall="#b8b4ac", side="#b8b4ac", gable="#b8b4ac", trim="#6a6a68", plinth="#9a968e", roof="#5a5a58", frame="#6a6a68", door="#7a7a76", glass="#4d5a62"),
         eave_m=3.0, plinth_m=.1, walls="brick", anchors=dict(front=[22.9702413, 53.8356708]), storeys=[], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.15, parts=[dict(kind="flat", ridge="parallel", ridge_m=3.0, eave_m=3.0)]),
         facades=dict(left=dict(plain=True, openings=[dict(at_m=4.0, width_m=.9, sill_m=1.4, height_m=.6)])))

    # --- Wojska Polskiego 55 (May 2026): one storey and an attic in mid sage green render under red-brown tiles; a narrow cross gable stands
    # to the street at the left with small windows, the main roof runs along the street with a wall dormer at the right; white windows; a
    # brown board fence on brick piers. Frame: t along the north-western front from the north-east.
    green, tile = "#7f8e6c", "#8a4a3c"
    town26("439564887", "Zielony dom z naczółkiem i lukarną, ul. Wojska Polskiego 55",
           "one storey and an attic in mid sage green render under red-brown tiles; a narrow cross gable to the street at the left with small windows, the "
           "main roof along the street with a gabled wall dormer at the right; white windows; a brown board fence on brick piers. Seen: the front from "
           "across the road, May 2026; the sides and the back are guesses.",
           dict(wall=green, side=green, gable=green, trim=green, plinth="#6a6a5a", roof=tile, frame=W, door="#5a3a2a", glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=3.6, plinth_m=.4, anchors=dict(front=[22.9712796, 53.8362308]),
           storeys=[dict(sill_m=.9, height_m=1.3, width_m=.9, bays_t_m=[2.6, 6.3, 9.0])], front=dict(doors=[], balconies=[],
                gables=[dict(t0_m=.3, t1_m=4.9, eave_m=3.6, peak_m=7.1, kind="gable", trim=False, roof_color=tile, window=dict(width_m=.5, height_m=.9, sill_m=4.6)),
                        dict(t0_m=6.6, t1_m=9.6, eave_m=5.4, peak_m=6.8, kind="gable", trim=False, roof_color=tile, window=dict(width_m=1.0, height_m=1.2, sill_m=3.9))]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.1, color=tile)]),
           chimneys=[dict(t_m=5.5, d_m=5.5, top_m=8.0)])

    # --- Wojska Polskiego 55B (May 2026): a cube of two storeys in pale cream render under a hipped roof of dark grey tiles, with lesenes of
    # dark red brick at the corners and round the right half; a balcony with a black scrolled railing across the right half over the recessed
    # brown entrance; brown windows, a wide one of three lights on each floor at the right; two red brick chimneys. Frame: t along the
    # north-western front from the north-east.
    cream, slate, brick = "#ebdca2", "#4a4a4a", "#8a3a2e"
    blocks = [slab(t0, t1, -.06, 0, .3, 6.3, brick, pattern="brick") for t0, t1 in ((.0, .4), (4.3, 4.75), (9.1, 9.5))]
    blocks += [slab(4.3, 9.1, -.05, 0, 3.4, 6.3, brick, pattern="brick")] + balcony(4.2, 9.5, 3.15, 1.1, "#7a6a5a", "#202020", .12)
    town26("439567028", "Kremowy dom z ceglanymi lizenami, ul. Wojska Polskiego 55B",
           "a cube of two storeys in pale cream render under a hipped roof of dark grey tiles, with lesenes of dark red brick at the corners and round the "
           "right half, its upper floor faced in the same brick; a balcony with a black scrolled railing across the right half over the recessed brown "
           "entrance; brown windows, a wide one of three lights on each floor at the right; two red brick chimneys; a brown board fence. Seen: the front, "
           "May 2026; the sides and the back are guesses.",
           dict(wall=cream, side=cream, gable=cream, trim=cream, plinth="#9a8f80", roof=slate, frame=BROWN, door="#5a2e22", glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=6.4, plinth_m=.3, anchors=dict(front=[22.9706266, 53.8358728]),
           storeys=[dict(sill_m=.9, height_m=1.45, width_m=1.15, bays_t_m=[2.1]), dict(sill_m=3.9, height_m=1.45, width_m=1.15, bays_t_m=[2.1]),
                    dict(sill_m=.9, height_m=1.45, width_m=2.4, bays_t_m=[6.7]), dict(sill_m=3.9, height_m=1.45, width_m=2.2, bays_t_m=[6.4])],
           front=dict(doors=[dict(t_m=3.65, width_m=1.0, height_m=2.2, steps=1)], balconies=[]),
           roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.7, color=slate)]),
           chimneys=[dict(t_m=3.0, d_m=4.5, top_m=9.6), dict(t_m=6.5, d_m=4.5, top_m=9.6)], blocks=blocks)

    # --- Wojska Polskiego 55C (May 2026): a new cube of two storeys over a high base in mid grey render under a low hipped roof of charcoal
    # tiles; black window frames, the wide window upstairs at the left with a small black French railing, slatted blinds below; a stair with a
    # black rail climbs to the door at the left side; a dark chimney. Frame: t along the north-western front from the north-east.
    grey, coal = "#a9abad", "#3a3c3e"
    blocks = [slab(.95, 3.3, -.15, -.1, 5.75, 6.65, "#1e1e1e")] + rail(.95, 3.3, -.14, 5.75, .9, "#1e1e1e", .12)
    town26("439567096", "Szary dom na wysokim parterze, ul. Wojska Polskiego 55C",
           "a new cube of two storeys over a high base in mid grey render under a low hipped roof of charcoal tiles; black window frames, a wide window "
           "upstairs at the left behind a small black French railing; a stair with a black rail climbing to the door at the left side; a dark chimney. "
           "Seen: the front and the north-east side, May 2026; the far side and the back are guesses.",
           dict(wall=grey, side=grey, gable=grey, trim=grey, plinth="#8a8c8e", roof=coal, frame="#1e1e1e", door="#2a2a2a", glass="#4d5a62", chimney="#3a3c3e"),
           eave_m=8.4, plinth_m=.6, anchors=dict(front=[22.9708096, 53.8359356]),
           storeys=[dict(sill_m=3.0, height_m=1.4, width_m=2.4, bays_t_m=[2.1]), dict(sill_m=3.0, height_m=1.4, width_m=1.3, bays_t_m=[6.1]),
                    dict(sill_m=5.8, height_m=1.5, width_m=2.4, bays_t_m=[2.1]), dict(sill_m=5.8, height_m=1.4, width_m=1.3, bays_t_m=[6.1])],
           front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.6, color=coal)]),
           facades=dict(left=dict(plain=True, doors=[dict(t_m=2.0, width_m=1.0, height_m=2.2, steps=0)],
                                  openings=[dict(at_m=m, width_m=.6, sill_m=s, height_m=1.3, frame="#1e1e1e") for m in (4.5, 7.0) for s in (3.0, 5.8)])),
           blocks=blocks)

    # --- Wojska Polskiego 53a (May 2026): a beige house with its gable to the street under red-brown tiles, a round-headed window in the gable
    # and a small window below; behind it to the right a wing of two storeys under ochre tiles with its eaves to the street and white windows.
    # Frame: t along the north-western front from the north-east.
    beige, tile, ochre = "#e3cfa8", "#8a4636", "#c29a4a"
    town26("439564872", "Beżowy dom szczytem do ulicy z oficyną, ul. Wojska Polskiego 53a",
           "a beige house with its gable to the street under red-brown tiles, a round-headed window in the gable and a small window below; behind it to "
           "the right a set-back wing of two storeys under ochre tiles with its eaves to the street and white windows. Seen: the gable end and the wing "
           "over a hedge, May 2026; the sides and the back are guesses.",
           dict(wall=beige, side=beige, gable=beige, trim=beige, plinth="#9a8f80", roof=tile, frame=W, door="#5a3a2a", glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=4.6, plinth_m=.4, anchors=dict(front=[22.9716896, 53.8362954]),
           storeys=[dict(sill_m=1.0, height_m=1.2, width_m=.9, bays_t_m=[3.7, 9.0, 11.6]), dict(sill_m=3.2, height_m=1.1, width_m=1.0, bays_t_m=[9.0, 11.6])],
           front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.3, rect_m=[0, 7.4, 0, 12.1], color=tile,
                                                gable_windows=dict(count=1, width_m=.8, height_m=1.1, sill_m=5.4, arched=True)),
                                           dict(kind="gable", ridge="parallel", ridge_m=7.6, rect_m=[7.4, 13.3, 5.0, 12.1], color=ochre)]),
           chimneys=[dict(t_m=3.7, d_m=7.0, top_m=9.0)])

    # --- Wojska Polskiego 62a by the junction (September 2024, mostly behind trees): one storey and an attic in pale cream render under
    # red-brown tiles, its gable to the east with a window on each floor; a red brick chimney. Beside it a long farm building of grey-white
    # render under brown sheet. Frame: t along the eastern gable end.
    town("268867026", "Dom za drzewami przy węźle, ul. Wojska Polskiego 62a",
         "one storey and an attic in pale cream render under red-brown tiles, its gable to the east with a window on each floor; a red brick chimney. "
         "Seen: only the gable end between trees from the junction, September 2024; the rest is guessed.",
         dict(wall="#e8e2d2", side="#e8e2d2", gable="#e8e2d2", trim="#e8e2d2", plinth="#9a968e", roof="#9a4a3a", frame=W, door="#5a4a40", glass="#4d5a62", chimney="#8a4a3a"),
         eave_m=4.4, plinth_m=.4, anchors=dict(front=[22.9582516, 53.8327642]),
         storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.1, bays_t_m=[3.5, 7.0])], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.9, color="#9a4a3a",
                                              gable_windows=dict(count=1, width_m=1.0, height_m=1.2, sill_m=5.4))]),
         chimneys=[dict(t_m=4.0, d_m=6.0, top_m=9.8)])
    town("268867040", "Długi budynek gospodarczy przy Wojska Polskiego 62a",
         "a long farm building of grey-white render under brown sheet with its eaves to the yard, a few small windows and doors. Seen: its long side "
         "beyond the house from the junction, September 2024; openings are guesses.",
         dict(wall="#d8d6cf", side="#d8d6cf", gable="#d8d6cf", trim="#d8d6cf", plinth="#9a968e", roof="#6e4a3e", frame=W, door="#6a5a4a", glass="#4d5a62"),
         eave_m=3.6, plinth_m=.3, anchors=dict(front=[22.9583018, 53.8330933]),
         storeys=[dict(sill_m=1.4, height_m=.8, width_m=1.0)], bay_m=4.0, front=dict(doors=[dict(t_m=4.0, width_m=1.2, height_m=2.1)], balconies=[]),
         roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.1, color="#6e4a3e")]))

    # --- Wojska Polskiego 74, the restaurant by the expressway junction (2025): one storey and an attic in cream render under hipped roofs of
    # grey standing-seam sheet with snow rails; a row of gabled dormers with pairs of small windows along the front slope, the last one larger;
    # big dark-framed windows on the ground floor; at the right a covered terrace on piers of dark clinker under a lower roof. The name board
    # and the umbrellas are left out. Frame: t along the north-eastern front from the north-west.
    cream, grey, clinker = "#eee6cf", "#5c5f62", "#4e4a48"
    blocks = [slab(t - .3, t + .3, -3.2, -2.6, 0, 3.4, clinker, pattern="brick") for t in (22.0, 25.5, 29.0, 32.4)]
    blocks += [slab(21.6, 33.0, -3.4, 0, 3.4, 3.65, grey)] + rail(21.7, 32.9, -3.3, 3.65, .9, "#3a3a3a", .14)
    town("232510312", "Restauracja przy węźle, ul. Wojska Polskiego 74",
         "a restaurant of one storey and an attic in cream render under hipped roofs of grey standing-seam sheet with snow rails; a row of gabled dormers "
         "with pairs of small windows along the front slope, the last one larger; big dark-framed windows on the ground floor; a covered terrace on piers "
         "of dark clinker under a flat roof with a railing at the right. The name board and the umbrellas are left out. Seen: the front from the car park, "
         "2025; the sides and the back are guesses.",
         dict(wall=cream, side=cream, gable=cream, trim=cream, plinth="#8a8680", roof=grey, frame="#2e3032", door="#2e3032", glass="#3d4850"),
         eave_m=4.0, plinth_m=.3, anchors=dict(front=[22.9498051, 53.8281260]),
         storeys=[dict(sill_m=.5, height_m=2.2, width_m=2.0, bays_t_m=[3.0, 6.5, 10.0, 13.5, 17.0])],
         front=dict(doors=[dict(t_m=19.5, width_m=1.8, height_m=2.4, steps=0)], balconies=[]),
         roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.1, color=grey)],
                   dormers=[dict(t_m=t, width_m=w, height_m=1.4, kind="gable", side="front") for t, w in ((5.0, 2.6), (9.5, 2.6), (14.0, 2.6), (18.8, 3.6))]),
         blocks=blocks)

    return out
