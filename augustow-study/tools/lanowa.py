"""Ulica Łanowa, a short lane of cube houses of the seventies off Wojska Polskiego, house by house. Seen in Street View of
May 2013, the only year there. The plans from the map, the eaves and ridges from the GUGiK surface model; walls that
were not seen are guessed and say so."""
from market import dates as _dates
from market import rail, writers
from plain import kit, shapes

VIEW = {"name": "Google Street View, ulica Łanowa, May 2013 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2013-05", "status": "Observed"}

DATES = {"439567143": (1970, 1985, "cube house of three levels with balconies"), "439567156": (1965, 1980, "plain grey cube house"),
         "439567120": (1970, 1985, "cube house of three levels with balconies"), "439567147": (1965, 1980, "cube house with framed corners"),
         "439567152": (1965, 1980, "cube house with framed corners under a red roof"), "439567167": (1970, 1985, "cube house with a balcony"),
         "439567118": (1975, 1990, "cube house faced in fieldstone")}


def dates():
    return _dates(DATES)


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2013")
    low, cube = shapes(town, "Łanowa")
    G, W, B, vine, ridge, loft, terrace, pickets, steps, wins, hip, loggia, piers = kit()
    brown = "#5a3a30"

    def frame_bands(w, eave, color, levels=(), corner=.45):
        """Painted bands framing a plastered front: corner strips and a band at each floor."""
        return [dict(rect_m=[a, b, -.03, 0], from_m=.6, to_m=eave - .05, color=color, top=color) for a, b in ((0, corner), (w - corner, w))] + \
               [dict(rect_m=[0, w, -.03, 0], from_m=y, to_m=y + .3, color=color, top=color) for y in levels]

    # --- Łanowa 1 (north side, west end): three levels under a low gable roof, cream plaster banded in salmon, two balconies with
    # white rails across the left two thirds, white windows of three lights; a garage in the yard behind.
    cr, sal = "#eadfc6", "#dfa486"
    cube("439567143", "1", "a cube house of three levels in cream plaster banded in salmon at each floor, two balconies with pale rails across the left two "
         "thirds of the front, white windows of three lights, small cellar windows, a low brown roof; a red chain-link fence on posts.",
         cr, [], 8.2, roof_color="#7a5e52", plinth=.9, plinth_color="#9a8f84", trim=sal, storeys=[], name="Dom z balkonami", anchors=dict(front=[22.973957, 53.8419401]),
         parts=[ridge(9.6, 9.4, 0, 10.8, .5)],
         blocks=[*frame_bands(9.4, 8.2, sal, (2.7, 5.4)), *wins((2.9, 1.7, 3.3, 4.8), (6.2, 1.4, 3.3, 4.8), (2.9, 1.7, 6.0, 7.4), (6.2, 1.4, 6.0, 7.4), (2.5, .9, 1.1, 1.6), (6.5, .9, 1.1, 1.6)),
                 *terrace(1.3, 7.3, 3.1, 1.1, "#c9c0b2", "#e6e3dc"), *terrace(1.3, 7.3, 5.8, 1.1, "#c9c0b2", "#e6e3dc"),
                 *rail(-1, 12, -5, 0, 1.2, "#8a2f2a", .3)])

    # --- Łanowa 2 (south side, west end): a plain cube in grey-green plaster under a low grey hipped roof, white windows, an aerial.
    gr = "#8f938b"
    cube("439567156", "2", "a plain cube house in grey-green plaster under a low grey hipped roof, white windows in two rows, a grey plinth; a chain-link fence "
         "round a lawn. Seen from the street and from its east side.", gr, [(1.4, (2.4, 6.9)), (4.3, (2.4, 6.9))], 6.8, door=None, roof_color="#6d6e6c",
         plinth=.9, plinth_color="#7c7f7a", trim=gr, width=1.3, high=1.4, top=8.3, name="Szary dom", anchors=dict(front=[22.9743379, 53.8418193]),
         facades=dict(right=dict(openings=[dict(at_m=m, width_m=1.2, sill_m=s, height_m=1.4, frame=W) for m in (3.0, 6.5) for s in (1.4, 4.3)])),
         blocks=[*rail(-1, 11, -4, 0, 1.2, "#6a6d6a", .3)])

    # --- Łanowa 3 (north side): three levels, the front in terracotta plaster between corner piers of grey pebble-dash, a low roof on a wide
    # brown fascia; two balconies right across, their slabs and rails brown, flower boxes; a big window of three lights and a window with a
    # balcony door on each floor; the door at the left under a flat canopy. A concrete garden wall with a brown iron rail.
    tc, peb = "#c98a6e", "#b1aca2"
    cube("439567120", "3", "a cube house of three levels: terracotta plaster between corner piers of grey pebble-dash, the side walls of the same pebble-dash, "
         "two balconies right across the front with brown rails and flower boxes, big white windows of three lights, the door at the left under a flat canopy, "
         "a low roof behind a wide brown fascia; a concrete garden wall with a brown iron rail.", tc, [], 10.0, roof_color="#6b5248", plinth=1.0,
         plinth_color="#9a948a", trim=tc, storeys=[], side=peb, name="Dom z balkonami", anchors=dict(front=[22.9743812, 53.8418059]),
         parts=[dict(kind="flat", ridge="parallel", ridge_m=10.5, eave_m=10.0, rect_m=[0, 10.6, 0, 10.7])],
         blocks=[*(dict(rect_m=[a, b, -.08, 0], from_m=0, to_m=10.0, color=peb, top=peb) for a, b in ((0, .7), (9.9, 10.6))),
                 dict(rect_m=[-.4, 11.0, -.8, 0], from_m=9.8, to_m=10.3, color="#7a5a48", top="#6b5248"),
                 *wins((3.6, 2.4, 4.3, 5.9), (7.8, 1.5, 4.3, 5.9), (3.6, 2.4, 7.3, 8.9), (7.8, 1.5, 7.3, 8.9), (3.6, 1.8, 1.4, 2.4), (7.6, 1.6, 1.4, 2.4), (6.4, .8, 3.9, 6.0), (6.4, .8, 6.9, 9.0)),
                 *terrace(.7, 9.9, 3.8, 1.0, "#a5683f", brown), *terrace(.7, 9.9, 6.8, 1.0, "#a5683f", brown),
                 dict(rect_m=[-.6, 2.2, -1.6, 0], from_m=2.5, to_m=2.65, color="#a5683f", top="#a5683f"),
                 dict(rect_m=[-1, 13, -4.2, -3.9], from_m=-.1, to_m=.7, color="#c9c5bc", top="#c9c5bc"), *rail(-1, 13, -4.05, .7, 1.0, brown, .16)])

    # --- Łanowa 4 (south side): two storeys over a cellar, beige plaster framed in red-brown: corner strips, a band at each floor and
    # curved frames round the ground-floor windows; the upper left in pale tan siding; a porch in the middle on red steps; a dark red
    # roof. A tall red brick fence with an iron gate; a yard building with an outside stair behind.
    be, rb = "#d1b48c", "#9a4a3c"
    cube("439567147", "4", "a two-storey house over a cellar in beige plaster framed in red-brown: corner strips, a band at each floor and curved frames round "
         "the ground-floor windows, the upper left clad in pale tan siding, a porch with a brown door on red steps in the middle, white windows, a dark red-brown "
         "roof; red brick posts with iron panels and a wide iron gate along the street.", be, [], 7.0, roof_color="#6e3a33", plinth=1.1, plinth_color=rb,
         trim=rb, storeys=[], name="Dom z obramieniami", anchors=dict(front=[22.9745926, 53.8417408]), parts=[hip(10.0, 9.0, 0, 12.5, .5)],
         blocks=[*frame_bands(9.0, 7.0, rb, (3.9,)), dict(rect_m=[0, 4.2, -.05, 0], from_m=4.2, to_m=6.95, color="#d9c6a0", top="#d9c6a0", pattern="timber"),
                 *wins((2.2, 1.6, 1.6, 3.0), (7.0, 1.6, 1.6, 3.0), (2.4, 1.2, 4.8, 6.2), (6.9, 1.6, 4.8, 6.2)),
                 *(dict(rect_m=[t - 1.1, t + 1.1, -.04, 0], from_m=y0, to_m=y1, color=rb, top=rb) for t in (2.2, 7.0) for y0, y1 in ((1.4, 1.5), (3.1, 3.3))),
                 dict(rect_m=[4.2, 5.6, -.06, 0], from_m=1.1, to_m=3.3, color="#4a3028", top="#4a3028"), *steps(3.9, 5.9, 1.1, 5, rb),
                 *rail(3.9, 4.0, -1.5, 1.1, 1.0, "#2f3133", .1),
                 *(dict(rect_m=[t - .25, t + .25, -4.25, -3.75], from_m=0, to_m=1.6, color="#9a4a3c", top="#8a8580") for t in (-1, 3, 7, 11)),
                 *rail(-1, 11, -4, .3, 1.2, "#3a2a26", .12)])

    # --- Łanowa 5 (north side): two storeys in beige plaster with brown corner strips and floor bands under a red hipped sheet roof, a white
    # chimney; mostly behind tall thujas.
    cube("439567152", "5", "a two-storey house in beige plaster with brown corner strips and a band between the floors, white windows, a red hipped sheet roof "
         "and a pale chimney; mostly hidden behind tall thujas, the windows estimated.", "#d8c4a0", [(1.4, (2.0, 7.0)), (4.4, (2.0, 7.0))], 6.6, roof_color="#a5453a",
         plinth=.8, plinth_color="#8a6a5a", trim="#8a5a48", top=10.2, width=1.3, high=1.4, name="Dom pod czerwonym dachem", anchors=dict(front=[22.9746553, 53.8417215]),
         chimney="#e0ddd5", blocks=frame_bands(9.0, 6.6, "#8a5a48", (3.7,), corner=.35))

    # --- Łanowa 6 (south side, east end): two storeys in pale pink plaster under a low light grey hipped roof, a balcony with a black
    # scrolled rail over the door, white windows; a hedge over a low wall.
    pk = "#ddb9a7"
    cube("439567167", "6", "a two-storey house in pale pink plaster under a low light grey hipped roof, a balcony with a black scrolled rail, white windows; "
         "a clipped hedge over a low concrete wall with an iron fence.", pk, [(1.4, (2.0, 7.2)), (4.4, (2.0, 7.2))], 6.8, door=4.6, roof_color="#b5b3ae", plinth=1.0,
         plinth_color="#a59f95", trim=pk, top=9.6, width=1.4, high=1.4, name="Różowy dom z balkonem", anchors=dict(front=[22.9748451, 53.841663]),
         blocks=[*terrace(3.0, 6.2, 4.1, 1.0, "#c9c5bc", "#2f3133"), dict(rect_m=[3.9, 5.3, -.05, 0], from_m=4.15, to_m=6.3, color=G, top=G),
                 dict(rect_m=[-1, 12, -4.2, -3.9], from_m=-.1, to_m=.6, color="#c9c5bc", top="#c9c5bc"),
                 dict(rect_m=[-1, 12, -4.6, -3.5], from_m=.6, to_m=1.9, color="#4f7a2f", top="#5a8a35", shape="bush")])

    # --- Łanowa 7 (north side, east end): a perełka of the lane, its whole front faced in rough fieldstone of grey, rust and ochre, the
    # corner and middle piers in pale pebble-dash, two balconies right across with fieldstone parapets set with white panels, white
    # windows of four lights, a low roof behind a brown fascia; a brown paling.
    stone, pale = "#9a8676", "#cfc8bb"
    cube("439567118", "7", "a cube house of three levels whose whole front is faced in rough fieldstone of grey, rust and ochre: the corner and middle piers in "
         "pale pebble-dash, two balconies right across with fieldstone parapets set with white panels, white windows of four lights, the cellar windows "
         "low in the stone, a low roof behind a brown fascia; a brown paling. The sides and the back are guesses.", stone, [], 9.2, roof_color="#6b5248",
         plinth=1.0, plinth_color="#7f7468", trim=pale, storeys=[], side=pale, name="Dom obłożony kamieniem polnym", anchors=dict(front=[22.9748892, 53.8416494]),
         parts=[dict(kind="flat", ridge="parallel", ridge_m=9.7, eave_m=9.2, rect_m=[0, 10.4, 0, 10.1])],
         blocks=[*(dict(rect_m=[0, 10.4, -.04, 0], from_m=y0, to_m=y1, color=c, top=c, pattern="brick") for y0, y1, c in ((0, 9.1, stone),)),
                 *(dict(rect_m=[a, b, -.12, 0], from_m=0, to_m=9.1, color=pale, top=pale) for a, b in ((0, .6), (5.0, 5.5), (9.8, 10.4))),
                 dict(rect_m=[-.4, 10.8, -.9, 0], from_m=9.0, to_m=9.5, color="#6a4436", top="#6b5248"),
                 *wins((2.8, 2.2, 3.9, 5.6), (7.7, 2.6, 3.9, 5.6), (2.8, 2.2, 6.6, 8.3), (7.7, 2.6, 6.6, 8.3), (2.8, 1.6, 1.0, 1.9), (7.7, 1.6, 1.0, 1.9)),
                 *(dict(rect_m=[t - .03, t + .03, -.12, 0], from_m=y, to_m=y + 1.7, color=W, top=W) for t in (2.25, 3.35, 7.05, 8.35) for y in (3.9, 6.6)),
                 *(x for y in (3.0, 5.7) for x in (dict(rect_m=[.6, 9.8, -1.1, 0], from_m=y - .15, to_m=y, color="#8a8076", top="#8a8076"),
                                                  dict(rect_m=[.6, 9.8, -1.1, -.95], from_m=y, to_m=y + .9, color=stone, top=stone, pattern="brick"),
                                                  *(dict(rect_m=[t - .35, t + .35, -1.13, -1.1], from_m=y + .15, to_m=y + .75, color=W, top=W) for t in (2.8, 7.7)))),
                 *(dict(rect_m=[round(-1 + .2 * k, 2), round(-.86 + .2 * k, 2), -4.05, -3.95], from_m=0, to_m=1.3, color="#6a4436", top="#6a4436") for k in range(65))])
    return out
