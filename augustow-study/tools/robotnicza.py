"""The workers' estate of the sawmill in Lipowiec, put up in the twenties: long black timber terraces with brick fire walls standing through the roof, on Robotnicza, Lesna and Turystyczna streets,
read off Street View of 2012 to 2024, with the manager's green villa and the other old houses near the railway station that the municipal register lists."""
from market import dates as _dates
from market import foliage, writers
from plain import kit, spruce
from slowackiego import BLACK, BROWN, yard
from uzdrowisko import along

VIEW = {"name": "Google Street View, ulica Robotnicza, Leśna, Jeziorna, Kolejowa and Turystyczna, July 2012 to September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
_T, _B = (1920, 1929, "terrace of the sawmill workers' estate"), (1952, 1965, "two-storey block of four to eight flats")
DATES = {**{w: _T for w in ("440039850", "440039920", "440039882", "440039700", "440039854", "440039847", "440039783", "440039799", "440039825", "440039809", "440039791", "440039677", "440039732")},
         **{w: _B for w in ("440039789", "440039785", "440039801")}, "440039887": (1920, 1929, "timber villa"), "440039900": (1930, 1939, "timber house with clipped gables"),
         "289952370": (1885, 1915, "timber house of the railway"), "1191273904": (1930, 1939, "house with a dormer"), "198310970": (1890, 1910, "house of yellow brick by the barracks"), "245272610": (1955, 1985, "four-storey slab, now a hostel"), "440039821": (1920, 1929, "timber house of several flats")}
SIDING = "#e3e3de"      # plastic boards of our time; the old view takes them off


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2012 to 2024")
    low, box, fence, piered, slab, quoins = yard(town, "Robotnicza")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    tar, eternit, tin, brick, smoke = "#584a40", "#6f706c", "#7d4038", "#a8876a", "#8a7058"
    green = ("#5a8a35", "#6f9a42", "#4f7a2f", "#7aa04a")

    def eye(t, up, eave, top, deep):
        """A little triangular hatch in the slope that faces the street."""
        y = eave + (top - eave) * up; d = deep / 2 * up
        return dict(shape="gable", rect_m=[t - .55, t + .55, d - .25, d + 1.3], from_m=round(y - .05, 2), to_m=round(y + .5, 2), color=tar, top="#5a5552")

    def wall_up(t, eave, top, deep, color=brick):
        """The fire wall of brick that stands through the roof between two houses."""
        w = along((t, -.25), (t, deep + .25)); m = deep / 2 + .25
        return [w.shape([(0, 0), (deep + .5, 0), (deep + .5, eave + .3), (m, top + .45), (0, eave + .3)], -.2, .2, color, "#8d8a84")]

    def terrace(way, no, seen, wide, deep, roof, spots, stacks, at, eave=3.95, top=6.95, eyes=(), fire=(), blocks=(), wood=tar, frame=W, sill=1.15, parts=None, street="Robotnicza", name="Dom robotników tartaku", walls="timber", **more):
        low(way, no, name, seen, wood, roof, [], eave=eave, plinth=.35, drop=("annexes",), parts=parts or [dict(kind="gable", ridge="parallel", ridge_m=top, rect_m=[0, wide, 0, deep], overhang_m=.45)], frame=W, walls=walls,
            chimneys=[(t, deep / 2 + .4, top + 1.0) for t in stacks], chimney=brick, anchors=dict(front=list(at)),
            blocks=[*wins(*((t, w, sill, sill + 1.5) for t, w in spots), frame=frame, d=-.03), *(slab(a, a + .07, -.09, -.02, sill + .08, sill + 1.42, frame) for t, w in spots for a in ((t - w / 6 - .03, t + w / 6 - .03) if w > 1.55 else (t - .03,))), *(slab(t - w / 2, t + w / 2, -.09, -.02, sill + 1.0, sill + 1.05, frame) for t, w in spots if w <= 1.55),
                    *([slab(0, wide, -.04, 0, .95, 1.03, "#40352e"), slab(0, wide, -.05, 0, .3, .36, "#40352e")] if parts is None and walls == "timber" else []), *blocks], **more)
        out[-1]["params"]["blocks"] += [x for t in fire for x in wall_up(t, eave, top, deep)] + [eye(t, .45, eave, top, deep) for t in eyes]
        out[-1]["name"] = f"{name}, ul. {street} {no}"

    terrace("440039850", "1", "a long black timber house under grey corrugated sheets, five broad windows in white frames and one in brown, two triangular hatches like eyes in the roof, three squat brick chimneys; weeds and a wire fence before it.", 27.3, 7.2, eternit,
            [(1.4, 1.8), (10.0, 1.9), (14.6, 1.9), (19.0, 1.9), (23.6, 1.8)], (5.4, 12.2, 18.9), (23.027553, 53.853946), top=7.15, eyes=(8.3, 16.3),
            blocks=[*wins((5.7, 1.8, 1.15, 2.65), frame="#7a3f30", d=-.03), *fence(-2.4, "#3f6f4f", t0=0, t1=27, high=1.1, gap=.4), *foliage([(-3, 3, 0, 1.6), (20, 29, 0, 1.9)], d=-1.6, size=.5, colors=green)])
    terrace("440039920", "3", "the next house of the row under red sheet, its left part plastered white and sided, the right still in black boards; hatches in the roof, a brick wall between the two houses, a white-boarded shed and pickets before it.", 25.4, 8.1, tin,
            [(16.5, 1.7), (21.6, 1.6)], (11.6, 19.0), (23.028036, 53.854868), eave=3.9, top=6.9, eyes=(12.7, 21.4), fire=(0,),
            parts=[dict(kind="gable", ridge="parallel", ridge_m=6.9, rect_m=[0, 25.4, 0, 8.1], overhang_m=.45), dict(kind="flat", ridge="parallel", ridge_m=3.1, eave_m=3.0, rect_m=[25.4, 27.6, 1.4, 6.0])],
            blocks=[slab(.2, 13.4, -.05, 0, .36, 3.9, SIDING), *wins((2.3, 1.5, 1.3, 2.4), (7.2, 1.6, 1.3, 2.4), (11.4, 1.6, 1.2, 2.6), d=-.07), *wins((26.4, 1.3, 1.1, 2.6), d=1.38),
                    slab(8.3, 12.1, -4.6, -2.4, 0, 2.3, SIDING), slab(8.0, 12.4, -4.9, -2.2, 2.3, 2.42, "#8a8d8f"), *pickets(14.5, 29, -4.2, "#6a5040", 1.1, .22), *foliage([(13.6, 19, 0, 2.6)], d=-2.4, size=.6, colors=green)])
    terrace("440039882", "3 (połowa południowa)", "the twin of its neighbour behind the brick wall, all in black boards under the same red sheet, windows in white and pale green frames.", 28.8, 8.1, tin,
            [(2.6, 1.6), (6.9, 1.6), (11.4, 1.6), (15.7, 1.6), (20.2, 1.6), (25.2, 1.7)], (8.6, 17.4, 25.6), (23.027915, 53.854635), eave=3.9, top=6.9, frame="#cfe0cf", blocks=[*fence(-3.2, "#3f6f4f", t0=0, t1=28, high=1.1, gap=.4), *foliage([(2, 12, 0, 1.4)], d=-2.2, size=.5, colors=green)])
    terrace("440039854", "2", "a long black house under grey corrugated sheets, five windows in white frames, at its right a stepped brick fire wall with a chimney; hazels, young spruces and pickets in front.", 25.3, 8.1, eternit,
            [(2.6, 1.7), (7.9, 1.4), (12.5, 1.5), (17.6, 1.5), (22.7, 1.6)], (8.0, 15.5, 23.6), (23.027891, 53.854588), eave=4.0, top=6.8, fire=(25.3,), blocks=[*pickets(-6, 1.2, -3.6, "#5a3f32", 1.2, .2), *fence(-3.6, "#3f6f4f", t0=1.2, t1=13, high=1.3, gap=.4), *foliage([(3, 12, 0, 2.9)], d=-2.4, size=.7, colors=green), *spruce(21.5, -2.6, 1.5, .7), *spruce(25, -2.6, 2.0, 1.0)])
    terrace("440039847", "2 (połowa południowa)", "the other half of the pair behind the brick wall, the same black boards and grey sheets, four windows in white frames.", 28.2, 8.1, eternit,
            [(2.6, 1.7), (7.4, 1.6), (12.2, 1.6), (17.0, 1.6), (21.8, 1.6), (26.0, 1.5)], (5.6, 13.4, 21.4), (23.027774, 53.854362), eave=4.1, top=6.8, blocks=[*fence(-3.4, "#3f6f4f", t0=0, t1=28, high=1.2, gap=.4), *foliage([(1.5, 6, 0, 1.8), (12, 17, 0, 1.2)], d=-2.2, size=.6, colors=green)])
    terrace("440039700", "5", "a short house under a hipped red roof, its left third sided white with a little porch over the door, the rest in red-brown boards with a door of its own; a great blue spruce right before it.", 19.1, 15.5, tin,
            [], (5.5, 12.6), (23.028257, 53.855288), eave=3.8, top=6.95, wood="#5a3028", parts=[dict(kind="hip", ridge="parallel", ridge_m=6.95, rect_m=[0, 19.1, 2.9, 13.2], overhang_m=.45), dict(kind="flat", ridge="parallel", ridge_m=3.6, eave_m=3.5, rect_m=[0, 6.2, 0, 2.9]),
                    dict(kind="flat", ridge="parallel", ridge_m=3.1, eave_m=3.0, rect_m=[15.8, 19.1, .9, 2.9]), dict(kind="flat", ridge="parallel", ridge_m=3.1, eave_m=3.0, rect_m=[0, 6.7, 13.2, 15.5])],
            blocks=[slab(0, 6.2, -.05, 0, .36, 3.5, SIDING), *wins((1.6, 1.5, 1.2, 2.6), d=-.07), slab(3.6, 4.7, -.1, 0, .3, 2.4, "#5a3a2c"), slab(2.9, 5.6, -1.5, 0, 2.6, 2.72, tin), slab(5.4, 5.5, -1.4, -1.3, 0, 2.6, BROWN), slab(3.0, 3.1, -1.4, -1.3, 0, 2.6, BROWN), *wins((9.0, 1.6, 1.2, 2.6), (14.6, 1.0, 1.4, 2.5), d=2.85),
                    slab(11.6, 12.6, 2.75, 2.9, .3, 2.5, "#9a6a3c"), *spruce(8.0, -2.2, 11, 2.8, "#45666c", "#567a80"), *fence(-4.6, "#3f6f4f", t0=-4, t1=20, high=1.5, gap=.4)])

    # ---- the blocks of the fifties across the street
    def flats(way, no, seen, wide, deep, wall, band, eave, top, at, frames=W, spots=None, roof="#6f4a40", **more):
        spots = spots or [wide * k for k in (.13, .38, .63, .88)]
        low(way, no, "Blok", seen, wall, roof, [], eave=eave, plinth=.9, plinth_color="#a9a7a0", drop=("annexes",), parts=[dict(kind="hip", ridge="parallel", ridge_m=top, rect_m=[0, wide, 0, deep], overhang_m=.45)], frame=frames, anchors=dict(front=list(at)),
            chimneys=[(wide * .34, deep / 2 + .8, top + .9), (wide * .66, deep / 2 + .8, top + .7)],
            blocks=[slab(0, wide, -.02, 0, 3.75, 5.15, band), *wins(*((t, 1.35, 1.8, 3.3) for t in spots), *((t, 1.35, 5.1, 6.6) for t in spots[1:-1]), *((t, 1.2, 4.6, 6.7) for t in (spots[0], spots[-1])), d=-.03), slab(wide / 2 - .06, wide / 2 + .06, -.12, 0, .9, eave, "#6a4a40"),
                    *(x for t in (spots[0], spots[-1]) for x in (slab(t - .8, t + .8, -.45, 0, 4.4, 4.5, "#8d8a84"), slab(t - .8, t + .8, -.45, -.41, 5.35, 5.4, BLACK), *(slab(t - .8 + .16 * k, t - .77 + .16 * k, -.45, -.42, 4.5, 5.4, BLACK) for k in range(11)))), *fence(-5, "#3f6f4f", t0=-3, t1=wide + 3, high=1.3, gap=.4)], **more)
    flats("440039789", "4", "a two-storey block in olive plaster with a turquoise band between the floors, five windows in a row and a rusty hipped roof with little vents; a garden with a clipped spruce and a bench behind green netting.", 16.8, 11.1, "#b0a878", "#8fc0ae", 7.7, 10.9, (23.028081, 53.854954), spots=[2.2, 5.2, 8.2, 11.4, 14.6], roof="#7a5a4c")
    flats("440039785", "6", "a two-storey block in yellow-green plaster with a salmon band, small iron balconies before the outer rooms upstairs, a brown hipped roof; a row of young thujas.", 18.4, 10.6, "#c8c088", "#c2a084", 7.8, 10.9, (23.028257, 53.85529))
    flats("440039801", "8", "a two-storey block in mint plaster with a yellow band, small iron balconies before the outer rooms upstairs, a brown hipped roof; round beds edged with stones in the lawn.", 18.2, 11.0, "#a8cdc2", "#ddd08e", 7.8, 10.9, (23.028394, 53.855549))

    # ---- the taller pair on Lesna, each 28 m long with an upper storey in the middle
    def tall(way, no, seen, wide, deep, mid, spots, upper, stacks, at, **more):
        terrace(way, no, seen, wide, deep, "#575651", spots, stacks, at, eave=4.2, top=8.2, street="Leśna", parts=[dict(kind="gable", ridge="parallel", ridge_m=8.2, rect_m=[0, wide, 0, deep], overhang_m=.5)], **more)
        a, b = mid; w = along((a, .55), (b, .55))
        out[-1]["params"]["blocks"] += [slab(a, b, .55, 3.6, 4.2, 6.05, "#584a40", "#4f544a"), along((a - .2, 0), (a - .2, deep)).shape([(.2, 5.9), (4.5, 8.15), (4.5, 8.3), (.2, 6.1)], 0, b - a + .4, "#4f544a"), *(w(t - a - .85, t - a + .85, 4.55, 5.75, W, .05) for t in upper), *(w(t - a + dx, t - a + dx + .72, 4.63, 5.67, G, .08) for t in upper for dx in (-.77, .05))]
    tall("440039783", "4", "a long timber house deep behind lime trees and maples, built like its neighbour at number 6: black boards, an upper storey standing out of the long roof in the middle, tall brick chimneys. From the street only glimpses show; the look is taken from its twin.", 28.4, 9.2, (8, 20.4),
         [(2.6, 1.5), (6.4, 1.5), (11, 1.6), (17, 1.6), (22, 1.5), (26, 1.5)], (9.8, 14.2, 18.6), (3.0, 8.4, 14.2, 20.0, 25.6), (23.02588, 53.854048), blocks=[*foliage([(2, 26, 0, 4.5)], d=-6, size=1.3, colors=green)])
    tall("440039825", "6 (połowa północna)", "half of a long timber house: black boards, in the middle of the long grey roof an upper storey with three white windows under a green-grown slope, tall brick chimneys of unequal height; a hedge of climbing vine along the street.", 14.9, 9.2, (6.6, 14.9),
         [(2.4, 1.5), (6.9, 1.5), (11.4, 1.6)], (8.4, 12.6), (1.6, 6.4, 11.6), (23.026238, 53.854496), blocks=[*foliage([(-1, 15, 0, 1.9)], d=-4, size=.7, colors=("#4f7a2f", "#5f8a35", "#456b2a"))])
    tall("440039799", "6", "the other half of the long timber house of the estate, black boards and a grey roof, the upper storey of the middle ending here; white windows, tall brick chimneys, lilacs before it.", 13.5, 9.2, (0, 4.6),
         [(2.6, 1.6), (7.4, 1.5), (11.4, 1.5)], (2.4,), (4.2, 9.4, 12.6), (23.026146, 53.854381), blocks=[*foliage([(4, 13, 0, 4.2)], d=-4, size=1.1, colors=green)])
    terrace("440039809", "8", "a low black timber house under grey corrugated sheets, a tall boarded gable at its left end, a deep recess with posts before the door, small white windows; green screens on the fence under old limes.", 18.7, 7.1, eternit,
            [(9.4, 1.5), (14.6, 1.4)], (9.8, 17.2), (23.026728, 53.85511), eave=3.6, top=6.5, street="Leśna", blocks=[slab(1.2, 6.6, -.05, 0, .4, 3.2, "#2f2722"), *(slab(t, t + .16, -.14, 0, .2, 3.5, "#8a5a3a") for t in (1.1, 3.8, 6.5)), slab(1.2, 6.6, -.12, 0, .2, 1.1, "#4a3a32"),
                    *(slab(a, b, -5.3, -5.22, .1, 1.5, "#2f5a4c") for a, b in ((1.5, 8.6), (10.2, 14.8))), *fence(-5.25, "#8a8d8f", t0=-3, t1=18, high=1.4, gap=.5)])
    terrace("440039791", "8 (połowa południowa)", "the other half of the low black house, white windows in black boards under grey sheets; a pale wooden shed with a hipped roof stands before it behind green screens.", 17.7, 7.2, eternit,
            [(3.2, 1.4), (7.6, 1.4), (12.2, 1.4), (15.8, 1.3)], (5.2, 12.8), (23.026612, 53.854964), eave=3.5, top=7.0, street="Leśna", blocks=[slab(1.0, 6.4, -3.6, -.9, 0, 2.2, "#b5a892", "#7d8083"), slab(8, 14, -5.3, -5.22, .1, 1.5, "#2f5a4c"), *fence(-5.25, "#8a8d8f", t0=0, t1=18, high=1.4, gap=.5)])
    terrace("440039677", "10", "a black timber house under a clipped roof of dark red sheet, a white window with fine bars, a glazed porch with a red roof; roses behind an iron gate and a brown lattice fence with arched tops.", 19.1, 15.2, "#6f3338",
            [], (9.0,), (23.027077, 53.855551), eave=3.7, top=7.4, street="Leśna", parts=[dict(kind="half_hip", ridge="parallel", ridge_m=7.4, rect_m=[0, 19.1, 1.9, 12.3], overhang_m=.5), dict(kind="flat", ridge="parallel", ridge_m=3.2, eave_m=3.1, rect_m=[0, 4.9, 0, 1.9]), dict(kind="flat", ridge="parallel", ridge_m=3.2, eave_m=3.1, rect_m=[14.1, 18.2, .8, 1.9]), dict(kind="flat", ridge="parallel", ridge_m=3.1, eave_m=3.0, rect_m=[0, 6.5, 12.3, 15.2])],
            blocks=[*wins((2.5, 2.6, 1.0, 2.6), d=-.03), *wins((7.0, 1.6, 1.2, 2.7), (11.6, 1.5, 1.2, 2.7), d=1.87), *wins((16.1, 1.6, 1.1, 2.6), d=.77), *(x for k in range(5) for x in (slab(7.4 + 2.6 * k, 9.9 + 2.6 * k, -8.1, -8.04, .1, 1.5, "#5a3a30"), slab(8.0 + 2.6 * k, 9.3 + 2.6 * k, -8.1, -8.04, 1.5, 1.72, "#5a3a30"), slab(9.9 + 2.6 * k, 10.0 + 2.6 * k, -8.14, -8.0, 0, 1.8, "#4a2f28"))),
                    slab(1.6, 2.9, -8.1, -8.05, .1, 1.6, "#6a3a34"), *foliage([(-4, 1.4, 0, 2.0), (3.2, 7, 0, 1.4)], d=-6.8, size=.6, colors=(*green, "#c8455a"))])
    terrace("440039732", "12", "a low cottage in black boards under a broad dark roof with one brick chimney, its short end to the street; a rusty iron gate, grey pickets grown over with wild vine.", 14.1, 19.5, "#4f4b47",
            [], (7.0,), (23.027407, 53.855966), eave=3.6, top=6.5, street="Leśna", parts=[dict(kind="hip", ridge="perpendicular", ridge_m=6.5, rect_m=[1.9, 12.2, .3, 19.3], overhang_m=.6)],
            blocks=[*wins((4.6, 1.3, 1.2, 2.6), (9.4, 1.3, 1.2, 2.6), d=.27), *pickets(5.6, 13, -6.6, "#8a8378", 1.3, .2), *fence(-6.6, "#8a4a34", t0=-1.4, t1=5.4, high=1.5, gap=.3), *foliage([(9, 15, 0, 2.4)], d=-5.6, size=.7, colors=green)])

    # ---- the old houses round about
    villa, trim = "#2f5f4a", "#e9e9e0"
    flat = lambda a, b, c, d, y: dict(kind="flat", ridge="parallel", ridge_m=y + .1, eave_m=y, rect_m=[a, b, c, d])
    terrace("440039887", "29", "the green villa among spruces and limes: boards painted dark green, a long band of small-paned white windows across a glazed porch, over it a tall grey roof with a room in the gable; a mesh fence, pines and an old barn beside it.", 14.2, 15.1, "#77756f",
            [], (5.0, 9.6), (23.031337, 53.856091), street="Jeziorna", name="Zielona willa w lesie", wood=villa, eave=3.9, top=8.2,
            parts=[dict(kind="half_hip", ridge="parallel", ridge_m=8.2, rect_m=[0, 14.2, 4.0, 15.1], overhang_m=.5), flat(0, 13.4, 0, 4.0, 3.5)],
            blocks=[*(x for k in range(9) for x in wins((4.4 + .82 * k, .74, 1.5, 2.9), frame=trim, d=-.03)), *wins((1.8, 1.5, 1.5, 2.9), frame=trim, d=-.03), slab(0, 13.4, -.06, 0, 3.0, 3.15, trim), slab(-.2, 13.6, -.35, 4.2, 3.5, 3.68, "#8d8a80"),
                    slab(7.2, 11.2, 2.6, 7.5, 3.6, 5.9, villa), dict(shape="gable", rect_m=[6.9, 11.5, 2.3, 8.0], from_m=5.9, to_m=7.3, color=villa, top="#77756f"), *wins((9.2, 2.2, 4.3, 5.6), frame=trim, d=2.57),
                    *spruce(-3, -6, 13, 3.4), *spruce(-7, -5, 11, 3.0), *spruce(1.2, -8, 7, 2.2), *fence(-13, "#3f6f5a", t0=-12, t1=22, high=1.6, gap=.4)])
    terrace("440039900", "12", "a house of warm brown boards under green sheet with a clipped gable to the street, one window in the gable and a broad one below, the roof swept low at the left, a porch on posts over the steps at the right; an iron fence on a stone foot.", 15.3, 15.8, "#4f7a5c",
            [], (), (23.033033, 53.855075), street="Jeziorna", name="Drewniany dom", wood="#8f5535", eave=3.9, top=7.5, parts=[dict(kind="half_hip", ridge="perpendicular", ridge_m=7.5, rect_m=[3.5, 12.7, 0, 15.8], overhang_m=.5), flat(0, 3.5, 10, 15.8, 3.6), flat(12.7, 15.3, 0, 3.9, 2.6)],
            blocks=[*wins((9.3, 2.3, 1.3, 2.9), (7.0, 1.4, 4.5, 5.7), frame="#3f3a36", d=-.03), *wins((9.3, 2.1, 1.4, 2.8), (7.0, 1.2, 4.6, 5.6), d=-.06), slab(12.85, 13.9, 2.3, 2.45, .7, 2.6, "#4a3226"), slab(12.7, 14.6, .2, 2.4, 0, .7, "#8d8a84"), *steps(12.8, 14.4, .7, 4, "#9a968e"),
                    *(slab(t, t + .14, d, d + .14, .6, 2.6, "#4a3226") for t in (12.8, 15.1) for d in (-.2, 2.2)), *fence(-3.6, BLACK, t0=-1, t1=17, high=1.4, gap=.16, base="#c9bfae"), *foliage([(4, 8.4, 0, 1.2)], d=-1.8, size=.45, colors=(*green, "#7a3a44"))])
    terrace("289952370", "11", "a long timber house in honey-coloured boards under a grey roof with clipped ends and a little dormer, white windows; an apple orchard, mesh fences in blue and brown frames and a red hand pump on a stone ring.", 15.3, 8.8, "#8f9290",
            [(2.4, 1.1), (6.2, 1.1), (10.4, 1.1), (13.4, 1.1)], (7.6,), (23.025466, 53.852553), street="Kolejowa", name="Drewniany dom przy dworcu", wood="#8f6238", eave=3.6, top=6.8, parts=[dict(kind="half_hip", ridge="parallel", ridge_m=6.8, rect_m=[0, 15.3, 0, 8.8], overhang_m=.55)],
            blocks=[slab(5.4, 7.2, .7, 2.6, 4.0, 5.5, "#8f6238", "#8f9290"), *wins((6.3, .9, 4.3, 5.2), d=.67), *(slab(-6 + 4.2 * k, -2.1 + 4.2 * k, -11.04, -11, .3, 1.5, "#a8a68c") for k in range(6)), *(slab(-6 + 4.2 * k, -2.1 + 4.2 * k, -11.08, -10.98, y, y + .07, c) for k in range(6) for c in [("#6a4a38", "#3f6a94")[k % 2]] for y in (.25, 1.5)),
                    slab(16.2, 17.8, -5.0, -3.4, 0, .5, "#8d8a84"), slab(16.8, 17.1, -4.4, -4.1, .5, 1.9, "#a8323a"), slab(17.1, 17.8, -4.3, -4.2, 1.6, 1.7, "#a8323a"), *foliage([(-6, -1, 1.0, 3.6)], d=-6, size=.9, colors=green)])
    terrace("1191273904", "79", "a house between two great spruces: a broad dormer clad in red-brown shingles over a glazed porch with an orange door, a dark sheet roof; a thicket of shrubs, a green gate and red-brown boards along the road.", 15.4, 14.7, "#4a474c",
            [], (4.6, 11.2), (23.049235, 53.853721), street="Turystyczna", name="Dom między świerkami", wood="#8a4a3c", eave=3.5, top=8.0, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.0, rect_m=[1.4, 15.4, 2.2, 12.8], overhang_m=.5), flat(6.1, 10.9, 0, 2.2, 3.2), flat(0, 1.4, 6.4, 8.3, 2.6), flat(12.1, 15.4, 12.8, 14.7, 3.0)],
            blocks=[slab(6.0, 11.0, 2.9, 7, 3.4, 5.6, "#7a3a30"), dict(shape="gable", rect_m=[5.6, 11.4, 2.5, 7.6], from_m=5.6, to_m=7.2, color="#7a3a30", top="#4a474c"), *wins((8.5, 2.6, 3.9, 5.3), d=2.87), *(slab(6.0, 11.0, 2.87, 2.9, y, y + .04, "#5f2c25") for y in (3.8, 4.2, 4.6, 5.0, 5.4)),
                    slab(8.0, 9.0, -.06, 0, .3, 2.4, "#c8743a"), *wins((7.1, 1.4, 1.1, 2.5), (9.9, 1.4, 1.1, 2.5), d=-.04), *wins((3.6, 1.4, 1.1, 2.6), (13.2, 1.4, 1.1, 2.6), d=2.17), *spruce(2.6, -4.5, 16, 3.6), *spruce(13.6, -4.5, 16, 3.6), *foliage([(-4, 7.4, 0, 2.6), (9.8, 21, 0, 2.4)], d=-8, size=.9, colors=green),
                    slab(8.0, 9.2, -10.1, -10.0, 0, 1.9, "#4f6a5c"), *pickets(-9, -4, -10, "#6f3a32", 1.7, .22)])
    terrace("440039821", "39", "a big timber house of the estate in black boards under a tall grey shingle roof with a row of small windows standing in it, brick chimneys, a brown door; behind a clipped hedge and a young pine.", 33.9, 8.5, "#77736b",
            [(2.6, 1.4), (6.2, 1.4), (13.6, 1.4), (17.2, 1.4), (21.0, 1.4), (27.6, 1.4), (31.2, 1.4)], (8.6, 13.0, 22.4, 27.0), (23.026608, 53.853094), street="Turystyczna", eave=4.1, top=8.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.5, rect_m=[0, 33.9, 0, 8.5], overhang_m=.5)],
            blocks=[slab(9.3, 10.4, -.06, 0, .3, 2.5, "#6a3a2c"), slab(23.6, 24.7, -.06, 0, .3, 2.5, "#6a3a2c"), *(x for t in (5.2, 12.4, 17.0, 22.2, 28.6) for x in (slab(t - .7, t + .7, 1.0, 3.0, 4.6, 6.2, tar, "#77736b"), *wins((t, 1.0, 4.9, 6.0), d=.97))), *(slab(-4 + 1.0 * k, -3 + 1.0 * k, -9.4, -8.2, 0, 1.35 + .07 * (k % 3), "#5f8a3a") for k in range(42))])

    # ---- by the barracks: the yellow brick house of the municipal register and the hostel beside it
    ochre, shade, worn = "#c2ad7c", "#a08a5c", "#8f7a52"
    bays = [1.5, 3.8, 6.0, 8.2, 10.3]; bays = bays + [28.2 - t for t in reversed(bays)]
    front = []
    for y0, y1, ts, d in ((2.0, 3.9, bays, 1.9), (6.1, 8.2, bays, 1.9), (2.0, 3.9, [14.15], 0), (6.1, 8.2, [14.15], 0)):
        for t in ts:
            front += [*wins((t, 1.15, y0, y1), d=d - .03), slab(t - .03, t + .03, d - .09, d - .02, y0 + .05, y1 - .05, W), slab(t - .55, t + .55, d - .09, d - .02, y1 - .62, y1 - .56, W), slab(t - .85, t + .85, d - .09, d, y1 + .02, y1 + .3, shade), slab(t - .7, t + .7, d - .14, d, y0 - .16, y0 - .02, worn)]
            if y0 > 5:
                front += [slab(t - .55 + .22 * k, t - .43 + .22 * k, d - .06, d, y0 - .75, y0 - .35, shade) for k in range(6)]
    for a, b, d in ((0, 11.8, 1.9), (16.5, 28.2, 1.9), (11.8, 16.5, 0)):
        front += [slab(a, b, d - .1, d, 4.85, 5.0, worn), slab(a, b, d - .16, d, 9.0, 9.25, shade), slab(a, b, d - .08, d, 8.55, 8.62, worn), *(slab(round(a + .1 + .3 * k, 2), round(a + .25 + .3 * k, 2), d - .12, d, 8.72, 9.0, shade) for k in range(int((b - a) / .3)))]
    front += [slab(t, t + .35, -.1, 0, y0, y1, shade) for t in (12.0, 15.95) for y0, y1 in ((1.0, 3.2), (5.2, 8.5))] + [slab(11.9, 16.4, -.05, .5, 9.3, 10.0, ochre, worn), slab(12.8, 15.5, -.05, .5, 10.0, 10.9, ochre, worn), slab(12.7, 15.6, -.15, .55, 10.9, 11.1, worn), *(slab(13.3 + .4 * k, 13.45 + .4 * k, -.1, 0, 10.1, 10.7, shade) for k in range(5)), slab(11.75, 12.8, -.12, .55, 10.0, 10.15, worn), slab(15.5, 16.55, -.12, .55, 10.0, 10.15, worn)]
    front += [slab(t, t + .12, 1.78, 1.9, .3, 9.2, "#4a3a32") for t in (2.65, 11.55, 25.4)]
    for a, b in (((0, 15.5), (0, 1.9)), ((28.2, 1.9), (28.2, 15.5))):                # the end walls: blind, two courses, twin windows in the gable
        w = along(a, b)
        front += [w(0, 13.6, 4.85, 5.0, worn, .1), w(0, 13.6, 8.6, 8.9, shade, .12), w(0, 13.6, 9.25, 9.4, worn, .12)]
        front += [x for s in (6.0, 7.6) for x in (w(s - .5, s + .5, 9.75, 11.05, W, .05), w(s - .42, s + .42, 9.83, 10.97, G, .07), w(s - .03, s + .03, 9.83, 10.97, W, .1))]
        front += [w.shape([(6.8 + side * 7.0, 9.35), (6.8, 11.75), (6.8, 11.45), (6.8 + side * 7.0, 9.05)][::side], 0, .14, shade) for side in (1, -1)]
    terrace("198310970", "4", "a two-storey house of yellow brick hidden behind a hedge and oaks: a shallow middle bay under a stepped parapet, five windows on either side with notched brickwork under the sills, toothed cornices, blind gable walls with a pair of small windows in the attic.", 28.2, 16.1, "#6f5f5c",
            [], (9.6, 16.2, 21), (23.004956, 53.859208), street="Wyszyńskiego", name="Dom z żółtej cegły przy koszarach", wood=ochre, eave=9.3, top=11.8, walls="brick",
            parts=[dict(kind="gable", ridge="parallel", ridge_m=11.8, rect_m=[0, 28.2, 1.9, 15.5], overhang_m=.35), flat(11.8, 16.5, 0, 1.9, 9.3), flat(12.4, 15.9, 15.5, 16.1, 8.6)],
            blocks=[*front, *(slab(-2 + 1.5 * k, -.5 + 1.5 * k, -9, -7.8, 0, 2.0 + .12 * (k % 3), "#4f7a3a") for k in range(10)), *foliage([(13, 30, 0, 3.6)], d=-6.5, size=1.1, colors=green), *fence(-11, "#3f7a5a", t0=-4, t1=32, high=1.5, gap=.3)])
    grey, white = "#b9b09b", "#e6e4dc"
    side = []
    for a, b, ss in (((13.4, 0), (13.4, 9.4), (1.6, 4.6, 7.6)), ((16.9, 9.3), (16.9, 28), (2, 5, 8, 11, 14, 17)), ((0, 28), (0, 0), (2.5, 6, 9.5, 13, 16.5, 20, 23.5, 26.4))):
        w = along(a, b)
        side += [x for q in ss for y in (1.6, 4.8, 8.0, 11.0) for x in (w(q - .85, q + .85, y, y + 1.5, W, .04), w(q - .77, q + .77, y + .08, y + 1.42, G, .06), w(q - .04, q + .04, y + .08, y + 1.42, W, .09))]
    low("245272610", "2", "Hostel", "a four-storey slab of the seventies: the end to the avenue blind in weathered plaster with a tall pilaster over a dark strip of glass, the long sides white with rows of windows; a hedge and oaks along the avenue.", white, "#5f5d5a", [], eave=13.4, plinth=.5, drop=("annexes",), frame=W, anchors=dict(front=[23.004394, 53.858038]),
        parts=[flat(0, 13.4, 0, 28, 13.4), flat(13.4, 16.9, 9.3, 28, 13.4)], blocks=[slab(0, 13.4, -.04, 0, .5, 13.4, grey), slab(5.0, 7.6, -.7, 0, 0, 14.2, "#a9a6a4", "#5f5d5a"), slab(5.8, 6.8, -.74, -.7, 1.0, 12.2, "#6f6557"), *side, *(slab(-8 + 1.6 * k, -6.4 + 1.6 * k, -16, -14.8, 0, 1.5 + .1 * (k % 3), "#4f7a3a") for k in range(18))])
    out[-1]["name"] = "Hostel, ul. Wyszyńskiego 2"
    return out


MESH = {"#3f6f4f", "#416f50", "#3f7a5a", "#44795c", "#3f6f5a", "#446e5b", "#416f5b", "#8a8d8f", "#2f5a4c", "#335a4d", "#a8a68c", "#694c3b", "#486b8d"}   # fences and screens of our time, as written and as toned down


def before(entry):
    """The estate as the sawmill built it: black boards without the plastic siding, the sheds and the wire mesh of our time, shingles instead of sheets."""
    p = entry["params"]
    p["blocks"] = [b for b in p["blocks"] if b["color"] != SIDING and b["color"] not in MESH]
    if DATES[entry["target"][17:]] == _T:
        p["colors"] = dict(p["colors"], roof="#77716a")


def dates():
    return _dates(DATES)
