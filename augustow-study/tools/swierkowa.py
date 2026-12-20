"""Ulica Świerkowa on Lipowiec: villas of the last thirty years behind hedges and iron fences, house by house from Street View of August 2024."""
from market import foliage, rail, writers
from market import dates as _dates
from maja import flat_opening
from plain import deeper, kit, pitched, shapes, spruce
from rozebrane_ulice import Timber
from z_profilu import PROFILE

VIEW = {"name": "Google Street View, ulica Świerkowa, August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
DATES = {"440042676": (1998, 2010, "villa with many dormers"), "440042726": (2004, 2014, "low villa with a balcony in the roof"), "440042679": (1998, 2010, "half-hipped gable house"), "440042653": (1998, 2010, "house with a gabled bay"),
         "440042753": (1995, 2008, "villa with an eyebrow window"), "440042716": (2008, 2018, "catalogue house"), "1085122153": (2012, 2020, "catalogue house"), "440042663": (1998, 2010, "gabled villa"), "1085122163": (2014, 2022, "villa, new"),
         "440042808": (2000, 2012, "gabled house with open timber"), "1085122164": (2017, 2023, "house of the latest fashion"), "1085122154": (2015, 2022, "two shifted pitched roofs")}
TERRACE, YARD = "440042780", "440042806"
THUJA = ("#3f6b34", "#4a7a3a", "#35602d")


def tidy(entries):
    """Little roofs written as "pyramid" become tents, and balls get the square plan that the engine asks for."""
    for e in entries:
        for b in e["params"].get("blocks") or []:
            t0, t1, d0, d1 = b["rect_m"]
            if b.get("shape") == "pyramid":
                b.update(shape="tent", plan_m=[[t0, d0], [t1, d0], [t1, d1], [t0, d1]], ridge_m=[[(t0 + t1) / 2, (d0 + d1) / 2]])
            elif b.get("shape") == "sphere":
                half, t, d = min(t1 - t0, d1 - d0) / 2, round((t0 + t1) / 2, 2), round((d0 + d1) / 2, 2)
                half = round(half if half > .2 else max(t1 - t0, d1 - d0) / 2, 2)
                b["rect_m"] = [t - half, t + half, d - half, d + half]
    return entries


def thujas(places, d, high=3.0):
    """Slim thujas as two cones."""
    return [x for t in places for x in (dict(rect_m=[t - .42, t + .42, d - .42, d + .42], from_m=0, to_m=high * .62, color=THUJA[0], shape="cone"), dict(rect_m=[t - .34, t + .34, d - .34, d + .34], from_m=high * .25, to_m=high, color=THUJA[1], shape="cone"))]


def terrace_of_ten(old=False):
    """Świerkowa 13 / Tartaczna 30: ten dwellings of sawmill workers in one timber house 55 m long. Today each family has its own dormer, windows and paint; `old` gives them all back their boards and a plain roof."""
    boards, sheet, gable = ("#6b4a33", "#9c5f48", "#7a5a40") if old else ("#3d302b", "#935348", "#b59a5f")
    white, brown = "#f0eeea", "#6b4433"
    left, unit, right = 2.5, 5.5, 57.5
    h = Timber((left, right, 0, 12.2), 3.7, 8.25, boards, sheet, gable=gable, plinth=.45, stone="#a5a098")
    h.roofs[0]["overhang_m"] = .55
    for k in range(9):
        h.chimney(left + unit * (k + 1) - .1, 6.0, "#8d5548" if old else ("#a58a5c", "#7d6a55", "#4f4742")[k % 3], .42, .32, .9)

    def window(t, wide, frame=white, low=1.15, high=2.65):
        h.window("front", t, low, high, wide, casing=frame, frame=frame, rows=())

    def dormer(a, b, color, openings, high=6.45, frame=white, pattern=None):
        """A long low dormer whose roof runs up to the ridge."""
        h.bar(a, b, 1.15, 5.9, 4.3, high, color, **(dict(pattern=pattern) if pattern else {}))
        h.bar(a - .25, b + .25, .75, 6.2, high, high + 1.5, sheet, shape="loft", axis="d", ends_m=[[a - .25, b + .25, high, high + .12], [a - .25, b + .25, high + 1.3, high + 1.42]], top=sheet)
        for t, wide in openings:
            h.on("front", t - wide / 2 - .08, t + wide / 2 + .08, 4.95, 6.2, frame, .05, 0, 1.15)
            for s in (-.25, .25):
                h.on("front", t + s * wide - .21 * wide, t + s * wide + .21 * wide, 5.05, 6.1, "#59666c", .08, .05, 1.15)

    if old:
        for k in range(10):
            a = left + unit * k
            door = a + (.95 if k % 2 == 0 else unit - .95)
            h.on("front", door - .5, door + .5, .35, 2.45, "#5a3526", .07)
            h.bar(door - .7, door + .7, -.7, 0, -.15, .3, "#8d8a83")
            for t in ((a + 2.6, a + 4.3) if k % 2 == 0 else (a + 1.2, a + 2.9)):
                h.window("front", t, 1.15, 2.65, 1.0, rows=(.66,))
            h.window("back", a + 1.6, 1.15, 2.65, 1.0, rows=(.66,))
            h.window("back", a + 3.9, 1.15, 2.65, 1.0, rows=(.66,))
    else:
        # ground floor, from the left end: what each family made of its piece of wall
        window(5.0, 1.2); window(8.0, 1.2); window(10.2, 1.4)
        window(13.0, 1.5)
        window(16.2, 1.3)
        h.bar(17.1, 21.1, -.06, 0, .1, 3.6, "#a97a6c")                                    # one dwelling plastered pink
        h.on("front", 17.6, 18.6, .3, 2.5, "#4a2f28", .06, 0, -.06)
        h.on("front", 19.3, 20.6, 1.15, 2.6, white, .06, 0, -.06)
        h.on("front", 19.42, 20.48, 1.27, 2.5, "#59666c", .09, .06, -.06)
        window(22.6, 1.3); window(25.4, 1.2); window(28.6, 1.5)
        h.bar(30.6, 33.4, -.05, 0, 0, 1.1, "#d5d2cb")                                     # a new white patch under the widest window
        window(31.9, 1.9, low=1.2, high=2.8)
        window(35.4, 1.5)
        window(38.7, 1.4)
        h.on("front", 39.8, 40.6, .35, 2.6, white, .07); h.on("front", 39.95, 40.45, 1.0, 2.45, "#8fa3ad", .1, .07)
        window(42.5, 1.3, frame=brown); window(45.8, 1.4); window(48.6, 1.2); window(51.6, 1.3); window(54.9, 1.3)
        h.on("front", 49.9, 50.8, .35, 2.5, brown, .07)
        for t in (24.9, 37.4, 43.6, 53.0):
            h.on("front", t - .06, t + .06, .1, 3.6, "#7a4a40", .12)                       # rain pipes
        for k in range(10):
            for u in (1.5, 3.9):
                h.window("back", left + unit * k + u, 1.15, 2.65, 1.2, casing=white, frame=white, rows=())
        # the dormers, no two alike
        dormer(10.2, 11.6, "#5a3530", [(10.9, .8)], 6.0)
        dormer(13.4, 16.6, "#6b3a34", [(14.6, 1.0)], 6.2)
        dormer(17.4, 18.8, "#7a4238", [(18.1, .7)], 6.2)
        dormer(19.0, 23.6, "#d0c398", [(20.4, 1.2), (22.2, 1.2)])
        dormer(27.8, 29.4, "#6b3a34", [(28.6, 1.1)], 6.1, "#4a2f28")
        dormer(30.2, 35.0, "#e0ddd5", [(32.9, 1.9)])
        dormer(35.05, 39.3, "#7d342e", [(36.5, 1.05), (38.2, 1.05)], frame="#cfc3a5", pattern="timber_upright")
        dormer(39.9, 41.3, "#8d4a40", [(40.6, .9)], 5.9)
        dormer(50.4, 52.4, "#6b3a34", [(51.4, 1.0)], 6.1)
        for t, d, y in ((15.6, -.18, 2.0), (27.0, -.2, 2.0), (29.8, -.2, 1.9), (36.9, -.18, 2.3), (43.9, -.18, 2.4), (47.0, -.18, 2.3)):   # satellite dishes
            h.bar(t - .38, t + .38, d - .1, d + .1, y, y + .78, "#d5d5d2", shape="sphere", top="#d5d5d2")
        h.bar(0, 2.5, 0, 8.6, -.1, 2.8, "#8d7a5f", pattern="timber_upright"); h.bar(-.2, 2.6, -.2, 8.8, 2.8, 2.95, "#85827b")
        h.blocks += rail(3, 57, -6.5, .1, 1.1, "#7a4a3a", .9) + foliage([(22, 29, 0, 2.2), (30, 31, 0, 1.4), (36, 38, 0, .9), (44, 46, 0, 1.0), (52, 57, 0, 2.0)], d=-4.2, size=.5, colors=("#5a8a35", "#6b9a42", "#4a7a2f"))
    for side in ("left", "right"):
        for d in (3.4, 8.8):
            h.window(side, d, 1.15, 2.65, 1.1, casing=white, frame=white, rows=(.66,) if old else ())
        for d in (4.6, 7.6):
            h.window(side, d, 4.9, 6.2, 1.0, casing=white, frame=white, rows=(.66,) if old else ())
    return h.params("front", door="#5a3526")


def older_house(old=True):
    """Tartaczna 34 before its bungalow: only the roof is known, from the air."""
    h = Timber((2.0, 15.0, .5, 8.6), 3.0, 6.7, "#7a5a40", "#85827b", plinth=.35)
    for t in (4.2, 6.8, 11.0, 13.2):
        h.window("front", t, 1.1, 2.5, 1.0, rows=(.66,))
    h.on("front", 8.4, 9.4, .3, 2.4, "#5a3526", .07)
    for side in ("left", "right"):
        for d in (2.8, 6.2):
            h.window(side, d, 1.1, 2.5, .95, rows=(.66,))
    for t in (4.5, 8.5, 12.5):
        h.window("back", t, 1.1, 2.5, 1.0, rows=(.66,))
    h.chimney(8.0, 4.5, "#8d5548", .5)
    return h.params("front", door="#5a3526")


BEFORE = {TERRACE: (lambda p: terrace_of_ten(True), "Długi dom robotników tartaku, ul. Tartaczna 30",
                    "The long timber house on the photographs of 1944, before its families put in dormers and new windows; the plain row of doors and windows is an estimate after the length of the dwellings. Today: "),
          YARD: (older_house, "Dawny dom drewniany, ul. Tartaczna 34", "A house stood on this spot on the photographs of 1944; its look is an estimate. Today: ")}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of August 2024")
    low, cube = shapes(town, "Świerkowa")
    G, W, B, vine, ridge, loft, terrace, pickets, steps, wins, hip, loggia, piers = kit()
    tile, brick, dark, slate = "#a5503a", "#9c4a38", "#4a4340", "#3d3f43"

    p21 = "#d9c9bd"
    cube("440042676", "21", "a pinkish villa under red tiles: a broad gable with a framed triangle in the middle, gabled dormers on both sides of it and over the garage at the right, two brick chimneys; a row of tall thujas, a gate of wrought iron between brick piers with a little tiled shelter for the bins.", p21, [], 4.3, roof_color=tile, plinth=.3, trim="#e6dcd2", storeys=[], drop=("annexes",),
         annexes=[dict(rect_m=[14.0, 20.0, 1.5, 12.0], height_m=3.5)], parts=[dict(kind="hip", ridge="parallel", ridge_m=10.4, rect_m=[.9, 14.0, 0, 12.6], overhang_m=.7), dict(kind="gable", ridge="parallel", ridge_m=7.4, eave_m=3.5, rect_m=[13.6, 20.0, 1.5, 12.0], overhang_m=.6)],
         blocks=[*pitched(6.8, 2.7, 7.0, 2.4, -.3, 6, p21, tile), dict(rect_m=[4.1, 9.5, -.3, 4], from_m=4.2, to_m=7.0, color=p21, top=p21), dict(rect_m=[3.9, 9.7, -.4, -.28], from_m=6.75, to_m=7.0, color="#ece6dc", top="#ece6dc"), *pitched(2.6, 1.0, 6.2, 1.1, .5, 4, p21, tile), dict(rect_m=[1.6, 3.6, .5, 4], from_m=4.4, to_m=6.2, color=p21, top=p21), *pitched(12.0, 1.1, 6.4, 1.1, .5, 4, p21, tile), dict(rect_m=[10.9, 13.1, .5, 4], from_m=4.4, to_m=6.4, color=p21, top=p21),
                 *pitched(17.2, 1.1, 5.9, 1.0, 2.0, 5.5, p21, tile), dict(rect_m=[16.1, 18.3, 2.0, 5.5], from_m=3.8, to_m=5.9, color=p21, top=p21), *deeper(.5, wins((2.6, 1.0, 4.9, 6.0), (12.0, 1.1, 4.9, 6.1))), *deeper(2.0, wins((17.2, 1.1, 4.5, 5.7))), *wins((2.6, 1.2, 1.1, 2.6), (12.2, 1.2, 1.1, 2.6)), *deeper(-.3, wins((6.8, 1.8, 4.7, 6.3))), *deeper(1.5, flat_opening(17.0, 4.2, .05, 2.3, "#e6e3dc", "#c5b8ab")),
                 *thujas((1.5, 2.8, 4.1, 5.4, 7.6, 9.0, 10.4), -5, 4.2), *piers(-5, 12, -8, 5.5, brick, tile, "#3a3532", 1.9, 1), *rail(-5, 12, -8, .5, 1.4, "#3a3532", .18), *rail(13, 20, -8, .1, 1.9, "#3a3532", .16), dict(rect_m=[20.4, 23.6, -9, -6.8], from_m=0, to_m=2.2, color=brick, top=brick), dict(rect_m=[20.1, 23.9, -9.3, -6.5], from_m=2.2, to_m=2.75, color=tile, top=tile, shape="gable")])
    s18 = "#cdb592"
    low("440042726", "18", "Beżowa willa z balkonem w dachu", "a low sandy house under dark tiles, a wide gable in the middle of the roof with a glazed door and a balcony of iron bars in it, narrow windows below; thujas behind an iron fence on grey-blue piers.", s18, dark, [(2.6, 1.6), (7.6, 1.6)], eave=3.5, sill=1.4, high=.9, plinth=.3, gable=s18, side=s18, trim="#b59d7a", frame="#4a3a34", drop=("annexes",), parts=[dict(kind="hip", ridge="parallel", ridge_m=6.2, rect_m=[0, 12.7, 0, 13.5], overhang_m=.8)],
        blocks=[dict(rect_m=[3.3, 8.1, -.3, 4], from_m=3.2, to_m=4.7, color=s18, top=s18), *pitched(5.7, 2.5, 4.7, 1.6, -.6, 6, s18, dark), *deeper(-.3, wins((5.7, 1.8, 3.4, 5.6), frame="#4a3a34")), *terrace(4.0, 7.4, 3.3, 1.0, "#e0dace", B, d=-.3), *flat_opening(10.9, 2.2, .05, 2.3, "#5a3f34", "#4a3a34"), *thujas((-2, 2, 6.2, 10, 12.5), -4.6, 3.2), *piers(-6, 14, -6.4, 5.0, "#9aa3b0", "#8a93a0", "#3a3a3d", 1.7, 1), *rail(-6, 14, -6.4, .3, 1.35, "#33343a", .17)])
    s16 = "#e3ded2"
    low("440042679", "16", "Jasny dom z przyciętym szczytem", "a cream gable with its tip cut off by the roof: a pair of windows above, one at each side below; a timber terrace over a garage on the right and a tiled well-house roof over the gate; stone piers and an iron fence.", s16, "#5a4640", [(3.2, 1.2), (7.9, 1.2)], eave=3.4, sill=1.2, high=1.3, plinth=.3, gable=s16, side=s16, trim="#c9c3b5", frame="#7a4f35", drop=("annexes",),
        annexes=[dict(rect_m=[11.2, 17.4, 4.6, 10.4], height_m=2.6)], parts=[dict(kind="half_hip", ridge="perpendicular", ridge_m=7.9, rect_m=[0, 11.2, 0, 9.9], overhang_m=.6)],
        blocks=[*wins((4.7, 1.1, 4.4, 5.6), (6.5, 1.1, 4.4, 5.6), frame="#7a4f35"), *deeper(4.6, flat_opening(14.2, 3.2, .05, 2.2, "#8d6a50", "#6b4a38")), *deeper(4.55, terrace(11.2, 17.4, 2.7, .1, "#8d6a50", "#6b4433")), *(dict(rect_m=[t, t + .16, 4.5, 4.66], from_m=2.7, to_m=4.9, color="#6b4433", top="#6b4433") for t in (11.3, 14.2, 17.2)), dict(rect_m=[11.1, 17.8, 4.1, 10.6], from_m=4.9, to_m=5.1, color="#5a4640", top="#5a4640"),
                *pitched(17.2, 2.0, 2.0, 1.0, -7.4, -5.0, "#8d6a50", "#5a4640"), *(dict(rect_m=[t, t + .4, -6.4, -6.0], from_m=0, to_m=2.0, color="#7a6a62", top="#7a6a62") for t in (15.3, 18.7)), *piers(-3, 14, -6.2, 5.2, "#7a6a62", "#5f524c", "#3a3a3d", 1.7, 1), *rail(-3, 14, -6.2, .2, 1.4, "#33302e", .16)])
    y14 = "#c9b98f"
    low("440042653", "14", "Piaskowy dom z wykuszem nad gankiem", "a sandy house under a brown roof: over the door a gabled bay with one window standing on two brown posts, a garage at the left end, roof windows, an arched iron fence and young trees.", y14, "#6b483e", [(4.6, 1.0), (11.8, 1.6)], eave=3.4, sill=1.0, high=1.4, plinth=.3, gable=y14, side=y14, trim="#b5a67d", frame=W, drop=("annexes",), parts=[ridge(7.8, 14.1, 1, 9.4, .8)],
        blocks=[dict(rect_m=[6.9, 9.9, .2, 4], from_m=3.2, to_m=5.7, color=y14, top=y14), *pitched(8.4, 1.8, 5.7, 1.5, -.2, 5, y14, "#6b483e"), *deeper(.2, wins((8.4, 1.1, 4.0, 5.3))), dict(rect_m=[6.6, 10.2, -.6, 1], from_m=2.95, to_m=3.25, color="#6b483e", top="#6b483e"), *(dict(rect_m=[t, t + .18, -.5, -.32], from_m=0, to_m=2.95, color="#5a3f34", top="#5a3f34") for t in (6.8, 9.8)), *deeper(1.0, flat_opening(8.4, 1.2, .1, 2.2, "#5a3a2f", "#4a3028")), *deeper(1.7, flat_opening(1.9, 2.4, .05, 2.2, "#7d7a74", "#6b483e")),
                dict(shape="loft", axis="t", rect_m=[1.4, 2.4, 2.0, 3.4], from_m=4.6, to_m=6.0, ends_m=[[2.0, 3.4, 4.6, 4.7], [2.0, 3.4, 4.6, 4.7]], color="#8fb0c0", top="#8fb0c0"), *rail(-5, 17, -6, .1, 1.5, "#2f3032", .17), *(x for t in (-3, 3, 12.5) for x in spruce(t, -3.5, 2.6, 1.0))])
    low("440042753", "17", "Willa z oknem jak powieka", "a white villa sunk behind a hedge, its red half-hipped roof swelling over a wide arched window like an eyelid; a long timber frame with solar panels beside it.", "#e9e5dc", "#9c4f3f", [(3.0, 1.5), (10.4, 1.5)], eave=3.4, sill=1.0, high=1.4, plinth=.3, gable="#e9e5dc", side="#e9e5dc", trim="#d5d0c5", frame=W, drop=("annexes",), parts=[dict(kind="half_hip", ridge="parallel", ridge_m=8.7, rect_m=[0, 13.6, 0, 11.9], overhang_m=.9)],
        blocks=[dict(rect_m=[4.4, 9.2, .9, 3.2], from_m=4.2, to_m=5.2, color="#e9e5dc", top="#e9e5dc"), *(dict(rect_m=[a, b, .8, 3.8], from_m=5.0, to_m=y, color="#9c4f3f", top="#9c4f3f") for a, b, y in ((3.2, 10.4, 5.15), (3.9, 9.7, 5.4), (4.7, 8.9, 5.65), (5.6, 8.0, 5.8))), *deeper(.9, wins((5.5, .9, 4.35, 4.95), (6.8, 1.1, 4.35, 5.0), (8.1, .9, 4.35, 4.95))),
                *foliage([(-6, 17, 0, 2.6)], d=-7, size=.6, colors=THUJA), *(dict(rect_m=[t, t + .2, 1, 1.2], from_m=0, to_m=3.6, color="#8d6a50", top="#8d6a50") for t in (-9, -5.5, -2)), dict(shape="loft", axis="t", rect_m=[-9.4, -1.4, .4, 4.4], from_m=3.5, to_m=4.8, ends_m=[[.4, 4.4, 3.5, 4.8], [.4, 4.4, 3.5, 4.8]], color="#3a4356", top="#3a4356")])
    w12 = "#dfe0e0"
    low("440042716", "12", "Biały dom z trójkątnym gankiem", "a white house from a catalogue: a dark roof, in the middle a steep open gable on two white posts with a round window over a wooden double door, brown windows, roof windows, a garage under its own roof at the left; gravel, box balls and a rusty-brown fence.", w12, slate, [(8.2, 1.3), (14.2, 1.3)], eave=4.0, sill=1.0, high=1.5, plinth=.3, gable=w12, side=w12, trim="#c9cac9", frame="#6b4433", drop=("annexes",),
        annexes=[dict(rect_m=[0, 5.8, 1.2, 7.9], height_m=2.9)], parts=[dict(kind="gable", ridge="parallel", ridge_m=7.8, rect_m=[5.8, 16.5, 0, 9.0], overhang_m=.6), dict(kind="gable", ridge="parallel", ridge_m=5.5, eave_m=2.9, rect_m=[0, 6.0, 1.2, 7.9], overhang_m=.5)],
        blocks=[*pitched(11.2, 2.6, 4.0, 2.4, -1.5, 4, w12, slate), dict(rect_m=[9.9, 12.5, -.05, 0], from_m=3.2, to_m=5.2, color=w12, top=w12), *(dict(rect_m=[t, t + .25, -1.4, -1.15], from_m=0, to_m=4.0, color=w12, top=w12) for t in (9.0, 13.1)), dict(rect_m=[10.75, 11.65, -.09, -.05], from_m=4.5, to_m=5.0, color="#5f7f93"), dict(rect_m=[10.95, 11.45, -.1, -.05], from_m=4.3, to_m=5.2, color="#5f7f93"), *flat_opening(11.2, 1.8, .2, 2.5, "#9c6040", "#6b4433"), *deeper(1.2, flat_opening(2.9, 4.4, .05, 2.3, "#9c5a3a", "#7a4530")), dict(rect_m=[8.6, 13.8, -1.8, 0], from_m=-.1, to_m=.2, color="#a5a098", top="#b5b0a8"),
                *rail(-6, 22, -6.5, .1, 1.5, "#6b4a42", .2), *(dict(rect_m=[t, t + .9, -4.6, -3.7], from_m=0, to_m=.8, color="#4a7a3a", shape="sphere") for t in (7, 14.5, 16.4, 18.3))])
    w11 = "#e9e7e2"
    low("1085122153", "11", "Biały dom z wysokim ryzalitem", "a white house under a long black roof, its middle bay rising to a gable with one tall window over a flat porch; walls by the door and garage clad in sandy stone, iron fence on near-black piers.", w11, "#33353a", [(2.2, 1.6)], eave=3.5, sill=.9, high=1.6, plinth=.2, gable=w11, side=w11, trim="#cfcdc8", frame="#5a3f34", drop=("annexes",), parts=[ridge(9.0, 18.0, 0, 10.7, .8)],
        blocks=[dict(rect_m=[4.8, 8.8, -.4, 4], from_m=2.9, to_m=6.0, color=w11, top=w11), *pitched(6.8, 2.5, 6.0, 2.0, -.9, 5.5, w11, "#33353a"), *deeper(-.4, wins((6.8, 1.5, 3.4, 5.7), frame="#5a3f34")), dict(rect_m=[4.4, 9.4, -1.6, 0], from_m=2.75, to_m=3.0, color="#d5d3ce", top="#c5c3be"), *(dict(rect_m=[t, t + .25, -1.5, -1.25], from_m=0, to_m=2.75, color=w11, top=w11) for t in (4.5, 9.0)), dict(rect_m=[4.6, 16.6, -.05, 0], from_m=0, to_m=2.75, color="#b59670", top="#b59670"), *deeper(-.05, [*flat_opening(6.6, 1.6, .1, 2.3, "#5a3a2f", "#3d302b"), *flat_opening(13.2, 4.8, .05, 2.3, "#7a4a35", "#5a3f34")]),
                *piers(-3, 18, -6.5, 5.2, "#3d3f43", "#2f3135", "#3a3a3d", 1.8, 1), *rail(-3, 18, -6.5, .2, 1.5, "#2f3032", .17), *thujas((4, 7.5, 12, 13.6), -5.2, 1.8)])
    cube("440042663", "9", "a white gable under red tiles with a small tiled roof drawn across it and a dark triangle of glass above; a balcony of white bars over the whole middle, two pairs of doors behind it, a door with square panes below; a garage wing at the right; a fence of pale bars on brick piers with hedges behind.", w11, [], 3.2, roof_color=tile, plinth=.3, trim="#d5d2cb", storeys=[], gable=w11, drop=("annexes",),
         annexes=[dict(rect_m=[10.1, 13.9, 1.5, 8.6], height_m=3.0)], parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.6, rect_m=[.6, 10.1, 0, 11.6], overhang_m=.9), dict(kind="gable", ridge="parallel", ridge_m=5.4, eave_m=3.0, rect_m=[9.8, 13.9, 1.5, 8.6], overhang_m=.4)],
         blocks=[dict(rect_m=[2.7, 8.0, -1.0, .1], from_m=6.0, to_m=6.15, color=tile, top=tile), dict(rect_m=[3.1, 7.6, -.6, .1], from_m=6.15, to_m=6.45, color=tile, top=tile), *wins((4.0, 1.5, 3.3, 5.3), (6.7, 1.5, 3.3, 5.3), (2.4, 1.6, .9, 2.4), (8.3, 1.4, .9, 2.4)), dict(shape="loft", axis="d", rect_m=[4.6, 6.1, -.06, -.02], from_m=6.6, to_m=7.5, ends_m=[[4.6, 6.1, 6.6, 6.65], [5.3, 5.4, 7.4, 7.5]], color="#59666c", top="#59666c"), *terrace(1.6, 9.1, 3.1, 1.1, tile, "#dfe0de"), *flat_opening(5.4, 2.2, .1, 2.4, "#f0eeea", "#c9c6bd"), *(dict(rect_m=[a, a + .26, -.12, -.08], from_m=y, to_m=y + .26, color="#59666c", top="#59666c") for a in (4.6, 5.9) for y in (.5, 1.1, 1.7)),
                 *(dict(rect_m=[t, t + .25, -1.0, -.75], from_m=0, to_m=3.0, color="#c98a6a", top="#c98a6a") for t in (2.9, 8.0)), *deeper(1.5, flat_opening(12.0, 2.8, .05, 2.2, "#e0ddd6", "#c5c2ba")), *piers(-5, 18, -7, 4.6, brick, "#8a4030", "#a5a7a5", 1.6, 1), *rail(-5, 18, -7, .2, 1.4, "#b5b8ba", .18), *foliage([(-5, 5, 0, 1.6), (7, 11, 0, 1.6)], d=-6.2, size=.45, colors=THUJA)])
    g8 = "#b9b3ba"
    cube("1085122163", "8", "a new villa under black tiles: a lilac-grey bay in the middle with rounded shoulders to its roof and a tall window, hipped roofs lower on both sides, a brown garage at the left; a black fence of broad boards on grey block piers.", g8, [], 3.4, roof_color="#2f3135", plinth=.2, trim="#cfcad0", storeys=[], drop=("annexes",), parts=[dict(kind="hip", ridge="parallel", ridge_m=6.2, rect_m=[0, 18.8, 1.0, 14.6], overhang_m=.7)],
         blocks=[dict(rect_m=[8.4, 13.8, .4, 6], from_m=0, to_m=6.2, color=g8, top=g8), dict(rect_m=[7.7, 14.5, -.3, 7], from_m=5.6, to_m=6.3, color="#2f3135", top="#2f3135"), dict(rect_m=[8.2, 14.0, -.3, 7], from_m=6.3, to_m=7.1, color="#2f3135", top="#2f3135", shape="gable"), dict(rect_m=[9.3, 12.9, -.2, 7], from_m=6.6, to_m=8.1, color="#2f3135", top="#2f3135", shape="gable"), *deeper(.4, wins((11.6, 1.6, 3.5, 5.4), (9.6, 1.2, .9, 2.3), frame="#3a3a3d")), *flat_opening(4.0, 4.6, .05, 2.4, "#5a3a30", "#3a3a3d"), *wins((16.2, 1.4, 1.0, 2.2), frame="#3a3a3d"),
                 *(dict(rect_m=[-4, 20, -7.02, -6.98], from_m=.2 + .3 * k, to_m=.42 + .3 * k, color="#2a2b2f", top="#2a2b2f") for k in range(5)), *piers(-4, 20, -7, 8.0, "#a5a5a3", "#8d8d8b", "#2a2b2f", 2.0, 1), *spruce(10.6, -3, 4.2, 1.4), *thujas((-9, -7.8, -6.6, -5.4), -2, 4.5)])
    y5, green = "#e0d58f", "#3f5f45"
    cube("440042808", "5", "a pale yellow house with a green roof: a steep gable with open green timber in its tip and a balcony of green boards, beside it a second lower roof sweeping down over the stairs to the garage, green bars in a fan under it; a green picket fence on yellow brick.", y5, [], 4.3, roof_color=green, plinth=.9, plinth_color="#8d928d", trim="#cfc47d", storeys=[], gable=y5, drop=("annexes",), parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.0, rect_m=[0, 7.6, 1.2, 11.5], overhang_m=1.0), dict(kind="gable", ridge="perpendicular", ridge_m=6.2, eave_m=2.8, rect_m=[4.2, 11.4, 0, 9.6], overhang_m=.8)],
         blocks=[*deeper(1.2, [*wins((2.6, 1.6, 4.5, 6.2), (5.0, .9, 4.9, 6.1), (2.8, 1.8, 1.7, 3.0), (2.8, 1.0, .25, .75)), *terrace(.2, 4.9, 4.3, 1.1, y5, green, planks=True), dict(rect_m=[2.0, 5.6, -.9, -.75], from_m=7.0, to_m=7.15, color=green, top=green), dict(rect_m=[3.72, 3.88, -.9, -.75], from_m=7.0, to_m=8.8, color=green, top=green)]), *flat_opening(6.4, 1.0, 1.0, 3.0, "#efece4", "#c9c6bd"), *flat_opening(9.8, 2.6, .05, 2.2, "#efece4", "#c9c6bd"), dict(rect_m=[4.8, 10.8, -.75, -.6], from_m=4.1, to_m=4.25, color=green, top=green), *(dict(rect_m=[t, t + .12, -.75, -.6], from_m=4.1, to_m=y, color=green, top=green) for t, y in ((6.6, 5.2), (7.75, 6.0), (8.9, 5.2))),
                 *(dict(rect_m=[5.8, 7.0, -1.6 + .3 * k, 0], from_m=-.1, to_m=.2 + .2 * k, color="#b5b2aa", top="#c5c2ba") for k in range(5)), *pickets(-6, 9, -7, green, 1.5, .17), *piers(-6, 15, -7, 7.0, "#c99a55", "#b08545", "#3f5f45", 1.9, 1), dict(rect_m=[-6, 8, -7.1, -6.9], from_m=-.1, to_m=.35, color="#c99a55", top="#c99a55")])
    s3 = "#d9dadb"
    cube("1085122164", "3", "a house of the latest fashion: a dark seamed roof without eaves half covered by solar panels, plain pale walls, and a flat box of upright larch boards pushed out over a black garage door and a deep doorway; black clinker piers with grey slats.", s3, [], 4.4, roof_color="#3f4a4f", plinth=.1, trim="#c5c6c7", storeys=[], gable=s3, drop=("annexes",), parts=[dict(kind="gable", ridge="parallel", ridge_m=8.1, rect_m=[0, 15.9, 0, 10.1], overhang_m=.12)],
         blocks=[dict(rect_m=[-1.2, 9.2, -2.2, .1], from_m=0, to_m=3.6, color="#9c7048", top="#4a4d50", pattern="timber_upright"), dict(rect_m=[7.0, 9.8, -2.25, 0], from_m=3.0, to_m=3.65, color="#e3e3e2", top="#d5d5d4"), *deeper(-2.2, [*flat_opening(3.2, 5.4, .05, 2.4, "#33353a", "#2a2b2f"), *flat_opening(8.2, 1.4, .05, 2.6, "#2f3135", "#5a4030")]), *wins((12.6, 1.0, .8, 2.4), frame="#33353a"), *(dict(shape="loft", axis="d", rect_m=[a, a + 1.35, .7, 3.9], from_m=5.0, to_m=7.2, ends_m=[[a, a + 1.35, 5.05, 5.12], [a, a + 1.35, 7.37, 7.44]], color="#232b3a", top="#232b3a") for a in (1.8, 3.25, 4.7, 6.15, 7.6)),
                 *(dict(rect_m=[-6, 17, -7.02, -6.98], from_m=.15 + .27 * k, to_m=.3 + .27 * k, color="#a5a8ab", top="#a5a8ab") for k in range(6)), *piers(-6, 17, -7, 5.7, "#3a3c42", "#2f3135", "#a5a8ab", 1.9, 1), *thujas((-7, -5.8, -4.6, 13.8), -4.5, 3.4)])
    w4 = "#dedfe0"
    low("1085122154", "4", "Biały dom o dwóch przesuniętych dachach", "a white house whose two slopes slide past each other like cards, dark tiles, a tall narrow window in the end wall, a flat-topped garage beside it; a hedge of young thujas round the corner of the streets.", w4, slate, [(3.0, 1.2), (7.6, 1.2)], eave=3.9, sill=.9, high=1.4, plinth=.3, gable=w4, side=w4, trim="#c5c6c7", frame="#4a4d50", drop=("annexes",), annexes=[dict(rect_m=[0, 1.9, 0, 6.0], height_m=2.8)], parts=[dict(kind="gable", ridge="perpendicular", ridge_m=7.8, rect_m=[1.4, 10.4, 0, 12.3], overhang_m=.5)],
        blocks=[*wins((5.9, 1.0, 4.1, 6.4), frame="#4a4d50"), dict(rect_m=[-.2, 2.1, -.3, 6.2], from_m=2.8, to_m=3.0, color="#cfd0d1", top="#8d9092"), *thujas([-3 + 1.5 * k for k in range(11)], -4.6, 2.4), *rail(-4, 14, -5.6, .1, 1.4, "#2f3032", .18)])
    long = h["entry"](TERRACE, "Długi drewniany dom z lukarnami, ul. Tartaczna 30", [23.0329733, 53.8530371], {k: v for k, v in terrace_of_ten().items() if k != "front_at"}, "55 x 12.2 m, eaves about 3.7 m, ridge about 8.2 m, with a low annexe at the left end.",
                      "a timber house of near-black boards as long as ten dwellings, under one roof of rusty red sheets: every family has altered its own piece, so there is a white dormer next to a wine-red and a cream one, a stretch of pink plaster, new white windows of every size beside brown ones, dishes on the wall, gardens behind wire. "
                      "It stands on the photographs of 1944. Seen: the middle two thirds of the front to ul. Świerkowa and the yellow right gable from afar; the two ends, the side to ul. Tartaczna and the plan of the dwellings are estimates.", [VIEW, PROFILE])
    long["recipe"] = "estate_block"
    return tidy(out + [long])


def dates():
    return _dates(DATES)
