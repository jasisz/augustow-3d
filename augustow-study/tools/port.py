"""The harbour end of ulica Portowa, the low sheds of the old works behind ulica Przemysłowa, the dormitory by the roundabout and the last houses of Armii Krajowej.
Read off Street View of 2012, 2023 and September 2024; what stands in the yards is estimated from its height and from the air."""
from market import dates as _dates
from market import foliage, writers
from plain import kit, spruce
from przemyslowa import thujas
from slowackiego import BLACK, BROWN, yard

VIEW = {"name": "Google Street View, ulica Portowa, aleja Wyszyńskiego and Armii Krajowej, July 2012 to September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
_S = (1965, 1990, "low shed of the works")
DATES = {**{w: _S for w in ("439594701", "439594847", "439594681", "247391735", "229426002", "439594886", "247397616")}, "229425999": (1965, 1985, "harbour office"), "992806052": (1960, 1980, "two-storey house of flats"),
         "992537716": (1990, 2010, "guest house with dormers"), "439575968": (1975, 2000, "low restaurant"), "385059186": (2000, 2015, "hangar"), "198312070": (1965, 1985, "four-storey dormitory"), "405417892": (1985, 2005, "house with dormers"),
         "247397638": (1970, 1990, "gabled house"), "247397622": (1995, 2012, "house with a tall gable")}

FRONT = {"439594701": (22.9959112, 53.8442169), "439594847": (22.9958791, 53.844192), "439594681": (22.9994567, 53.8436704), "247391735": (22.9993731, 53.8437227), "992537716": (22.9951923, 53.8450519), "439575968": (22.9954203, 53.8451848), "229426002": (22.9939377, 53.8451231), "229425999": (22.9946489, 53.8450073), "439594886": (22.9939825, 53.8451158), "992806052": (22.9938467, 53.8451379), "385059186": (22.9937209, 53.8451583), "198312070": (22.9992446, 53.8474185), "405417892": (22.9991638, 53.8472581), "247397638": (23.0015782, 53.8465742), "247397616": (23.001656, 53.8466884), "247397622": (23.0016932, 53.8467941)}  # the point of the street nearest to each building


def entries(h):
    out = []
    town_, block_ = writers(out, DATES, VIEW, "Street front read off Street View")
    town, block = (lambda way, *a, **k: town_(way, *a, **{"anchors": dict(front=list(FRONT[way])), **k})), (lambda way, *a, **k: block_(way, *a, **{"anchors": dict(front=list(FRONT[way])), **k}))
    _, ak, fence, piered, slab, quoins = yard(town, "Armii Krajowej")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    green = ("#4f7a35", "#5f8a3f", "#6f9a42")

    def look(wall, roof, plinth="#8a8272", trim=None, frame="#efece4"):
        return dict(wall=wall, roof=roof, trim=trim or wall, frame=frame, glass="#4d5a62", plinth=plinth, base=wall, sheet=roof, gable=wall)

    def rows(side, at, sills, wide=1.5, high=1.5, **more):
        return [dict(side=side, kind="window", at_m=round(t, 2), levels=[0], sill_m=y, height_m=high, width_m=wide, surround=False, **more) for t in at for y in sills]

    # ---- the harbour
    import today
    E, add, pane, leaf_, stack_, many, balcony, levels, place, face, disc, gable_mark, put = today._blocks(h, "ul. Portowa, Augustów")
    cream, navy = "#e6d9b0", "#3f5f9a"

    def port(o):
        for k in range(10):                                                        # the wall rises to the left like a ship's bow
            o.block(1.23 * k, 1.23 * (k + 1), 0, .3, 3.3, 4.9 - .13 * k, cream, "#5a4a44")
            o.block(1.23 * k, 1.23 * (k + 1), -.12, .4, 4.9 - .13 * k, 5.02 - .13 * k, "#5a4a44", "#5a4a44")
        o.text("front", 0, 8.5, 3.15, .62, "ŻEGLUGA", navy, out=.38)
        for t, w in ((5.2, 1.0), (9.7, 1.0)):
            o.box("front", 0, t - w / 2, t + w / 2, 0, .06, .1, 2.3, "#5a3a34")
        for t in (6.8, 8.1):
            pane(o, "front", 0, t - .4, t + .4, 1.2, 2.6, "#efece4", panes=1)
        pane(o, "front", .4, 14.0, 14.6, 1.4, 2.1, "#8a6a50", panes=1)
        o.block(10.3, 11.6, 6.0, 7.2, 3, 6.4, "#b5723f", "#b5723f")                 # the mast of the harbour
        o.block(10.25, 11.65, 5.95, 7.25, 6.4, 8.9, "#d9d8d2", "#d9d8d2")
        o.block(10.2, 11.7, 5.9, 7.3, 8.9, 10.4, navy, "#2f3f5f")
        shapes = dict(P=[[(0, 0), (0, 1)], [(0, 1), (.8, 1), (.8, .5), (0, .5)]], O=[[(0, 0), (0, 1), (.8, 1), (.8, 0), (0, 0)]], R=[[(0, 0), (0, 1)], [(0, 1), (.8, 1), (.8, .5), (0, .5)], [(.3, .5), (.8, 0)]], T=[[(.4, 0), (.4, 1)], [(0, 1), (.8, 1)]])
        for k, sign in enumerate("PORT"):
            for line in shapes[sign]:
                o.stroke("front", 5.95, [(10.77 + .45 * x, 8.3 - .58 * k + .42 * y) for x, y in line], .09, navy, 0, .06)
        o.stroke("front", 5.9, [(10.55, 9.6), (11.35, 9.6)], .1, "#e9e6da", .0, .07)
        o.stroke("front", 5.9, [(10.95, 9.2), (10.95, 10.1)], .1, "#e9e6da", .0, .07)
        for t in (-9, -6, -3, 0, 3, 6):
            o.block(t, t + .1, -14, -13.9, 0, 1.5, "#3a3d40")
        o.block(-9, 6, -13.97, -13.93, 1.35, 1.42, "#3a3d40")
        o.block(-9, 6, -13.97, -13.93, .2, .26, "#3a3d40")
        o.block(-9.5, -7.4, -3.4, -1.6, 0, 2.2, "#e0b52f", "#8a3a3a")                # the ticket booth
        o.block(-9.8, -7.1, -3.7, -1.3, 2.2, 2.4, "#7a4a3c", "#7a4a3c")
    low_ = dict(top=3.4, n=1, step=3.0, foot=.3)
    put(229425999, "Port żeglugi, ul. Portowa", list(FRONT["229425999"]), [(0, 12.3, .3, 4.1, dict(low_, top=3.6)), (0, 9.7, 4.1, 21.0, dict(low_, top=4.1)), (12.3, 17.2, .4, 8.6, dict(low_, top=3.7))], [("left", 0, 5, 21, "W W W W W", 1)], dict(wall=cream, plinth="#6a5048", frame="#efece4"),
        "12.3 m of front rising from 3.6 to 4.9 m, a mast of 10.4 m estimated from the pictures.", "the low cream office of the passenger boats: its front wall slants up like a bow and carries the old blue lettering, and behind it stands a brick mast with an anchor and the word PORT.", "1965 to 1985 by its shape.", port)
    block("229426002", "Garaże portu, ul. Portowa", "a low cream shed with a row of dark windows and a lower lean-to, seen behind the car park.", colors=look("#e4dcc0", "#8f9496"), bodies=[dict(rect_m=[2.8, 14.2, 0, 18.3], height_m=4.1, plinth_m=.3, color="#e4dcc0"), dict(rect_m=[0, 2.8, 0, 18.3], height_m=2.5, color="#cfc6aa")],
          stacks=rows("front", (5, 7.6, 10.2, 12.6), (1.6,), 1.7, 1.1), blocks=[slab(-.1, 2.9, -.1, 18.4, 2.5, 2.62, "#6a7074"), slab(2.7, 14.3, -.15, 18.4, 4.1, 4.28, "#4f7a6a"), *(slab(14.2, 14.26, 1.4 + 4 * k, 4.2 + 4 * k, .1, 2.7, "#7a5a48") for k in range(4))])
    peach, sand = "#ecc4a0", "#e6d5a5"
    block("992806052", "Dom mieszkalny, ul. Portowa", "a flat-roofed house of two storeys, its right half peach and its left sandy yellow, broad white windows and black railings along the pavement.", colors=look(peach, "#6a6560", "#a89078"), bodies=[dict(rect_m=[0, 15.6, 0, 9.6], height_m=7.0, plinth_m=.6, color=peach)],
          stacks=[*rows("front", (2.0, 5.0), (1.5, 4.5), 1.1, 1.3), *rows("front", (8.6,), (1.5, 4.5), 1.2, 1.3), *rows("front", (12.8,), (1.4, 4.4), 2.2, 1.5), *rows("back", (2.4, 6, 9.6, 13), (1.5, 4.5))], blocks=[slab(0, 6.8, -.03, 0, .6, 7.0, sand), slab(-.2, 15.8, -.3, 9.8, 7.0, 7.2, "#4a3a36"), *fence(-4.5, BLACK, t0=-1, t1=16, high=1.4, gap=.14, base="#b3aea3"), *foliage([(-1, 6, 0, 2.6)], d=-3, size=.9, colors=green)])
    honey, tile = "#e2d3a0", "#6a4038"
    block("992537716", "Pensjonat nad portem, ul. Portowa", "a three-storey guest house under a brown roof with three broad dormers to a side; cars stand under its ground floor. Seen from afar only, the openings are estimated.", colors=look(honey, tile, "#8a7a68"), bodies=[dict(rect_m=[0, 11.4, 0, 22.5], height_m=7.8, plinth_m=.4, color=honey)],
          roofs=[dict(kind="gable", ridge="perpendicular", rect_m=[0, 11.4, 0, 22.5], eave_m=7.8, ridge_m=10.4, overhang_m=.5, color=tile, gable="#a8683f"), *(dict(kind="gable", ridge="parallel", rect_m=[-.1, 11.5, a, a + 3], eave_m=8.9, ridge_m=10.2, overhang_m=.3, color=tile, gable=honey) for a in (2.4, 9.8, 17.2))],
          stacks=[*(x for s in ("left", "right") for x in rows(s, (3.9, 7.6, 11.3, 15, 18.7), (4.0,), 1.4)), *rows("front", (2.6, 5.7, 8.8), (4.0,), 1.4), *rows("back", (2.6, 5.7, 8.8), (4.0,), 1.4)],
          blocks=[*(slab(t - .03, t, a, a + 2.7, .2, 2.7, "#4a4d50") for t in (0,) for a in (.8, 4.6, 8.4, 12.2, 16, 19.5)), *(slab(11.4, 11.43, a, a + 2.7, .2, 2.7, "#4a4d50") for a in (.8, 4.6, 8.4, 12.2, 16, 19.5)), *(slab(t0, t1, a, a + 3, 7.8, 8.9, honey) for a in (2.4, 9.8, 17.2) for t0, t1 in ((-.1, 1), (10.4, 11.5))), *wins((5.7, 1.4, 7.9, 9.2), d=0), slab(3.8, 7.6, -1.1, 0, 3.5, 3.65, "#8a5a3c"), *(slab(3.8, 7.6, -1.1, -1.05, 3.75 + .25 * k, 3.9 + .25 * k, "#8a5a3c") for k in range(4))])
    block("439575968", "Restauracja nad portem, ul. Portowa", "a low building round two sides of a terrace by the harbour, cream walls and broad glazing under a flat dark roof; estimated from its outline and height.", colors=look(honey, "#5f5a56", "#8a7a68"), bodies=[dict(rect_m=[14.2, 33.1, 4.4, 17.5], height_m=4.1, plinth_m=.3, color=honey), dict(rect_m=[0, 14.2, 12.6, 17.4], height_m=4.3, plinth_m=.3, color="#d9c48f")],
          stacks=rows("front", (16.5, 20, 23.5, 27, 30.5), (.8,), 2.4, 2.1, from_m=4.0), blocks=[slab(14.0, 33.3, 4.2, 17.6, 4.1, 4.35, "#6a4038"), slab(-.2, 14.2, 12.3, 17.6, 4.3, 4.5, "#6a4038"), *wins((3, 2.2, .9, 2.8), (7, 2.2, .9, 2.8), (11, 2.2, .9, 2.8), d=12.6), slab(.4, 13.8, 1, 12.4, 0, .25, "#a8835f"), *(slab(t, t + .1, 1, 1.1, .25, 1.2, "#6a4a38") for t in range(1, 14, 2)), slab(.4, 13.8, 1.0, 1.1, 1.15, 1.25, "#6a4a38")])
    block("439594886", "Długa szopa przy ul. Portowej", "a long low row of stores in the yard, pale plaster with brown gates; estimated.", colors=look("#d3c6a4", "#7d8083"), bodies=[dict(rect_m=[0, 15.4, 0, 7.7], height_m=3.2, color="#d3c6a4"), dict(rect_m=[15.4, 33.6, 1.5, 7.7], height_m=3.2, color="#c9b994")], stacks=[],
          blocks=[*(slab(1 + 3.6 * k, 3.6 + 3.6 * k, -.05, 0, .1, 2.4, "#7a5244") for k in range(4)), *(slab(16.4 + 3.5 * k, 19 + 3.5 * k, 1.45, 1.5, .1, 2.4, "#6a4a40") for k in range(5)), slab(-.2, 15.5, -.2, 7.8, 3.2, 3.35, "#6a6560"), slab(15.4, 33.8, 1.3, 7.8, 3.2, 3.35, "#6a6560")])
    tent = "#dfe2e2"
    block("385059186", "Hangar na łodzie nad Nettą", "a long hangar of pale sheet for the boats, with tall gates in its end; estimated from the air.", colors=look(tent, "#c9cdce"), bodies=[dict(rect_m=[0, 11.9, 0, 46.7], height_m=3.5, color=tent, pattern="metal")][:0] + [dict(rect_m=[0, 11.9, 0, 46.7], height_m=3.5, color=tent)],
          roofs=[dict(kind="gable", ridge="perpendicular", rect_m=[0, 11.9, 0, 46.7], eave_m=3.5, ridge_m=4.6, overhang_m=.15, color="#c9cdce", gable=tent)], stacks=[], blocks=[*(slab(a, b, -.06, 0, .05, 3.3, "#5f7f9a") for a, b in ((2.6, 5.9), (6.0, 9.3))), *(slab(t0, t1, .9 + 4.6 * k, 1.05 + 4.6 * k, 0, 3.5, "#a9b0b3") for k in range(10) for t0, t1 in ((-.05, 0), (11.9, 11.95)))])

    # ---- the yards of the old works
    grey, asb = "#b8ad98", "#8a8780"
    block("439594701", "Dawne warsztaty zakładów", "long low workshops round a yard, plain plaster, steel gates and felt roofs; behind a thicket, estimated.", colors=look(grey, asb), bodies=[dict(rect_m=[.1, 18.1, 8.4, 45.5], height_m=3.7, color=grey), dict(rect_m=[3.7, 48.4, .2, 7.3], height_m=3.6, color="#a89c86"), dict(rect_m=[3.7, 18.1, 7.3, 8.4], height_m=3.6, color=grey)],
          stacks=[*rows("left", [13 + 5 * k for k in range(6)], (1.5,), 2.4, 1.1), *rows("back", (23, 33, 43), (1.5,), 2.4, 1.1)], blocks=[slab(18.1, 18.15, 12 + 6.5 * k, 15.4 + 6.5 * k, .1, 2.9, "#5f7a6a") for k in range(5)] + [slab(0, 18.2, 8.4, 45.6, 3.7, 3.85, "#6a6560"), slab(3.6, 48.5, .1, 7.4, 3.6, 3.75, "#6a6560"), *(slab(8 + 8 * k, 11.4 + 8 * k, .14, .2, .1, 2.8, "#6a5a4c") for k in range(5))])
    block("439594847", "Magazyny dawnych zakładów", "two low wings of stores at a right angle, estimated from their outline and height.", colors=look("#c2b495", asb), bodies=[dict(rect_m=[0, 20.1, 0, 8.4], height_m=4.0, color="#c2b495"), dict(rect_m=[13.2, 20.0, 8.4, 32.0], height_m=3.9, color="#b5a786")], stacks=rows("right", [4 + 5 * k for k in range(6)], (1.7,), 2.0, 1.0),
          blocks=[slab(-.1, 20.2, -.1, 8.5, 4.0, 4.15, "#6a6560"), slab(13.1, 20.1, 8.5, 32.1, 3.9, 4.05, "#6a6560"), *(slab(1.5 + 4.6 * k, 4.6 + 4.6 * k, 8.4, 8.45, .1, 2.9, "#6a7a84") for k in range(2))])
    mint = "#8fc0a6"
    block("439594681", "Hala dawnych zakładów", "a low production hall behind the green office, pale green like the rest of the works, its neighbour lower still; only the corner is seen from the street.", colors=look(mint, "#85888a"), bodies=[dict(rect_m=[.1, 37.1, .6, 13.3], height_m=4.1, plinth_m=.3, color=mint), dict(rect_m=[37.1, 62.4, 7.4, 13.2], height_m=3.4, color="#c9bda0")],
          roofs=[dict(kind="gable", ridge="parallel", rect_m=[.1, 37.1, .6, 13.3], eave_m=4.1, ridge_m=4.9, overhang_m=.3, color="#85888a", gable=mint)], stacks=[*rows("front", [3 + 4.4 * k for k in range(8)], (1.5,), 2.2, 1.3), *rows("back", [3 + 4.4 * k for k in range(8)], (1.5,), 2.2, 1.3)], blocks=[slab(37.1, 62.6, 7.1, 13.4, 3.4, 3.55, "#6a6560"), *(slab(39 + 4.6 * k, 42 + 4.6 * k, 7.0, 7.4, .1, 2.6, "#6a5a4c") for k in range(5))])
    block("247391735", "Sala na przyjęcia, ul. Przemysłowa", "a low hall with a green eave and a small gatehouse front, seen past the gate of the works; broad windows, estimated.", colors=look("#b9d0b5", "#5f6a66"), bodies=[dict(rect_m=[0, 18.3, 0, 22.7], height_m=4.3, plinth_m=.4, color="#b9d0b5")], roofs=[dict(kind="hip", ridge="perpendicular", rect_m=[0, 18.3, 0, 22.7], eave_m=4.3, ridge_m=5.5, overhang_m=.5, color="#5f6a66")],
          stacks=[*rows("front", (2.4, 5.4, 12.9, 15.9), (1.2,), 1.8, 1.7), *(x for s in ("left", "right") for x in rows(s, (3, 7, 11, 15, 19), (1.2,), 1.8, 1.7))], blocks=[slab(8.0, 10.4, -.06, 0, .3, 2.7, "#5a3f34"), slab(7.4, 11.0, -1.4, 0, 2.9, 3.05, "#4f7a5f"), *(slab(t, t + .12, -1.35, -1.23, 0, 2.9, "#efece4") for t in (7.5, 10.8))])

    # ---- by the roundabout
    rose, ivory, wine = "#d8a39c", "#e6dcc2", "#6a4038"
    grid = [1.8 + 2.55 * k for k in range(11)]
    up = (1.9, 5.1, 8.3, 11.5)
    block("198312070", "Internat, aleja Wyszyńskiego", "a dormitory of four storeys on three sides of a court: rose plaster up to the third floor and cream above, a dark red foot, white windows in close rows, hipped roofs. Seen in 2012 from one corner, the rest follows it.", colors=look(ivory, wine, "#7a3a3c"),
          bodies=[dict(rect_m=[.1, 28.6, 0, 12.6], height_m=15.0, plinth_m=.9, color=ivory), dict(rect_m=[2.2, 15.9, 12.6, 37.7], height_m=15.0, plinth_m=.9, color=ivory), dict(rect_m=[.1, 28.6, 37.7, 50.2], height_m=15.0, plinth_m=.9, color=ivory)],
          roofs=[dict(kind="hip", ridge="parallel", rect_m=[.1, 28.6, a, b], eave_m=15.0, ridge_m=18.7, overhang_m=.5, color=wine) for a, b in ((0, 12.6), (37.7, 50.2))] + [dict(kind="gable", ridge="perpendicular", rect_m=[2.2, 15.9, 8, 42], eave_m=15.0, ridge_m=18.8, overhang_m=.4, color=wine, gable=ivory)],
          stacks=[*rows("front", grid, up, 1.5, 1.6), *rows("back", grid, up, 1.5, 1.6), *(x for s in ("left", "right") for x in rows(s, (3.2, 9.2, 41.2, 47.2), up, 1.5, 1.6)), *rows("left", [15.6 + 3.2 * k for k in range(7)], up, 1.5, 1.6, from_m=1.0), *rows("right", [15.6 + 3.2 * k for k in range(7)], up, 1.5, 1.6, from_m=27.0)],
          blocks=[*(slab(a, b, c, d, .9, 9.9, rose) for a, b, c, d in ((.07, 28.63, -.03, 0), (.07, 28.63, 50.2, 50.23), (.07, .1, 0, 12.6), (.07, .1, 37.7, 50.2), (28.6, 28.63, 0, 12.6), (28.6, 28.63, 37.7, 50.2), (2.17, 2.2, 12.6, 37.7), (15.9, 15.93, 12.6, 37.7))), slab(15.9, 15.98, 24, 25.6, .5, 2.8, "#efece4"), slab(15.9, 17.4, 23.4, 26.2, 3.0, 3.15, wine)])
    red = "#a83a34"
    block("405417892", "Dom, aleja Wyszyńskiego 3A", "a cream house under a red roof with three dormers to a side, among the pines behind the school; seen only over the fence.", colors=look(ivory, red), bodies=[dict(rect_m=[0, 11.9, 0, 22.1], height_m=6.6, plinth_m=.5, color=ivory)],
          roofs=[dict(kind="gable", ridge="perpendicular", rect_m=[0, 11.9, 0, 22.1], eave_m=6.6, ridge_m=11.9, overhang_m=.5, color=red, gable=ivory), dict(kind="gable", ridge="parallel", rect_m=[0, 11.9, 9, 15.6], eave_m=8.6, ridge_m=11.4, overhang_m=.4, color=red, gable=ivory)],
          stacks=[*(x for s in ("left", "right") for x in rows(s, (2.4, 6, 12.3, 16.8, 20), (1.2, 4.2), 1.4)), *rows("front", (3, 8.9), (1.2, 4.2), 1.4), *rows("back", (3, 8.9), (1.2, 4.2), 1.4)], blocks=[slab(a, b, 9, 15.6, 6.6, 8.6, ivory) for a, b in ((0, 2), (9.9, 11.9))] + [slab(5.3, 6.7, -.06, 0, .5, 2.7, "#6a4a3a"), *wins((4.4, 1.2, 7.4, 8.8), (7.4, 1.2, 7.4, 8.8), d=0)])

    # ---- the last houses of Armii Krajowej
    ak("247397638", "24", "a white house with a long timber balcony under a red-brown roof, behind a screen of tall spruces and a maple; iron gates with rings.", "#ddd8cc", (0, 11.1, 1.0, 9.6), 6.6, 9.4, "#7a4438", [(2.4, 1.4, 1.2, 2.7), (5.6, 1.4, 1.2, 2.7), (8.8, 1.4, 1.2, 2.7), (2.4, 1.4, 4.6, 6.0), (8.8, 1.4, 4.6, 6.0)],
       [*deck(0, 11.1, 4.0, 1.0, "#8a5a3c", "#6a4030", d=1.0, planks=True), *wins((5.6, 1.6, 4.1, 6.1), d=1.0), *(x for t, d, hi in ((-2.4, -3, 12), (1.6, -3.6, 14.5), (5.4, -3, 12.5), (9.8, -4, 13)) for x in spruce(t, d, hi, 2.0, "#3f5a40", "#4a6648")), *fence(-6.4, BLACK, t0=-4, t1=13, high=1.5, gap=.16)], flats=[(0, 11.1, 9.6, 11.3, 3.7), (0, 11.1, 0, 1.0, .2)], kind="gable", plinth=.5)
    ak("247397616", "26", "a small white cottage under an asbestos roof beside a tin garage.", "#d9d6c9", (0, 7.6, 0, 5.3), 3.2, 4.9, "#8f8d86", [(2.0, 1.0, 1.0, 2.1), (5.6, 1.0, 1.0, 2.1)], [slab(3.4, 4.3, -.05, 0, .2, 2.2, "#6a4a3a")], kind="gable", plinth=.3)
    ak("247397622", "28", "a tall house under blue-grey tiles with steep gables on two sides, half hidden by a spruce at the edge of the forest; a dirt yard before it.", "#dcd5c4", (0, 11.7, 0, 12.6), 5.6, 10.0, "#5a6470", [(2.4, 1.3, 1.2, 2.7), (8.8, 1.3, 1.2, 2.7), (4.4, 1.2, 4.8, 6.2), (7.2, 1.2, 4.8, 6.2)], [slab(5.2, 6.4, -.05, 0, .3, 2.6, BROWN), slab(4.4, 7.2, -1.4, 0, 2.8, 2.95, "#5a6470"), *spruce(8.4, -5, 11, 2.6, "#3f5a40", "#4a6648")],
       flats=[(3.1, 16.0, 12.6, 22.5, 6.6)], kind="gable", way_of="perpendicular", over=.6, plinth=.5, chimneys=[dict(t_m=4.4, d_m=7, top_m=10.9)], chimney="#8a4a3c")
    src = out[0]["sources"]
    for e in E:
        e["sources"] = [s for s in src]
    return out + E


def dates():
    return _dates(DATES)
