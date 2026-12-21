"""Ulica Żytnia, a field lane with a few cube houses, house by house. Seen in Street View of May 2013 (the lane) and September 2024 (the tarred end)."""
from maja import flat_opening
from market import foliage, rail, writers
from market import dates as _dates
from plain import deeper, kit, pitched, shapes, spruce

VIEW = {"name": "Google Street View, ulica Żytnia, May 2013 and September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}

DATES = {"439567031": (1975, 1995, "white house with its gable to the lane"), "439564705": (1985, 2005, "house under red tiles"), "439567137": (1965, 1985, "house with a blind gable wall"), "439567032": (1970, 1988, "cube house"), "439567117": (1975, 1990, "half of a pair"), "439567109": (1975, 1990, "half of a pair")}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2013 and 2024")
    low, cube = shapes(town, "Żytnia")
    G, W, B, vine, ridge, loft, terrace, pickets, steps, wins, hip, loggia, piers = kit()
    hedge, BR = ("#4f7a2f", "#5a8a35", "#456b2a"), "#6b4038"

    sa = "#d9a084"
    low("439564705", "3", "Łososiowy dom pod czerwoną dachówką", "a long house in salmon plaster with paler bays under red wavy tiles, its ends hipped low, brown window frames; a garden wall of pale concrete lattice, behind elders and a vegetable patch.", sa, "#b8553f", [(2.4, 1.4), (12.6, 1.4)], eave=4.2, sill=1.2, plinth=.3, gable=sa, side=sa, trim="#c08a6f", frame="#7a3f33", drop=("annexes",), parts=[dict(kind="half_hip", ridge="parallel", ridge_m=8.4, rect_m=[0, 15.8, .6, 7.8], overhang_m=.7, hip_from=.6)],
        blocks=[dict(rect_m=[5.4, 9.7, -.02, .7], from_m=0, to_m=4.2, color="#e6c6a8", top="#b8553f"), *pitched(7.55, 2.7, 4.2, 1.7, -.5, 4, "#e6c6a8", "#b8553f"), *deeper(-.02, [*flat_opening(6.6, 1.0, .3, 2.5, "#7a3f33", W), *wins((8.4, 1.2, 1.2, 2.6), frame="#7a3f33")]), *foliage([(-1, 5, 0, 2.4), (9, 14, 0, 2.8)], d=-3, size=.55, colors=vine), dict(rect_m=[-2, 16, -5.1, -4.95], from_m=-.1, to_m=.7, color="#c5c2ba", top="#d0cdc5"), *(dict(rect_m=[-2 + .3 * k, -1.85 + .3 * k, -5.08, -4.97], from_m=.7, to_m=1.4, color="#c5c2ba", top="#d0cdc5") for k in range(60)), dict(rect_m=[-2, 16, -5.1, -4.95], from_m=1.4, to_m=1.55, color="#c5c2ba", top="#d0cdc5")])
    cr = "#e6d7b3"
    cube("439567137", "2", "a tall house showing the lane an almost blind wall, half of it cream, half painted a sea green, with two little white windows one over another.", cr, [], 7.0, roof_color="#6b4a44", plinth=.5, plinth_color="#8d5548", trim="#c9ba96", frame=W, storeys=[], drop=("annexes",), parts=[dict(kind="gable", ridge="parallel", ridge_m=9.0, rect_m=[3.5, 12.1, 0, 8.2], overhang_m=.25), dict(kind="flat", ridge="parallel", ridge_m=5.8, eave_m=5.7, rect_m=[0, 3.5, 3.0, 8.2])],
         blocks=[*wins((5.9, .8, 1.6, 2.9), (6.0, .8, 4.6, 5.5)), dict(rect_m=[7.6, 12.1, -.04, 0], from_m=0, to_m=6.95, color="#7fb5a8", top="#7fb5a8"), dict(rect_m=[3.55, 3.7, -.12, 0], from_m=0, to_m=7.0, color="#6b4a44", top="#6b4a44")])
    tn = "#d8bf99"
    cube("439567032", "5", "a sand-coloured cube house in good keep: its right half steps forward below with a wide three-part window and carries a terrace with a curled iron rail and geraniums before a deep loggia; small attic lights, the white box of a heat pump, lilies and roses behind a low iron fence.", tn, [], 7.5, roof_color="#54413c", plinth=1.1, plinth_color="#8d5f50", trim="#bda47e", frame="#7a5038", storeys=[], drop=("annexes",), parts=[hip(9.2, 9.6, 1.4, 10.3, .4), dict(kind="flat", ridge="parallel", ridge_m=4.2, eave_m=4.1, rect_m=[4.6, 9.6, 0, 1.4]), dict(kind="flat", ridge="parallel", ridge_m=6.2, eave_m=6.1, rect_m=[3.2, 6.7, 10.3, 12.3])],
         blocks=[*deeper(1.35, [*wins((2.4, 1.9, 5.0, 6.3), (2.2, 1.9, 1.9, 3.3), frame="#7a5038"), dict(rect_m=[5.2, 9.1, -.03, 0], from_m=4.2, to_m=6.7, color="#b59a78", top="#b59a78"), *deeper(-.03, [*flat_opening(6.4, .9, 4.25, 6.3, G, "#7a5038"), *wins((7.8, 1.5, 4.9, 6.3), frame="#7a5038")]), *(x for t in (2.5, 7.2) for x in flat_opening(t, .6, 6.85, 7.2, "#54413c", "#7a5038"))]), *deeper(-.02, wins((7.1, 3.0, 1.8, 3.4), frame="#7a5038")), *(dict(rect_m=[t - .05, t + .05, -.16, 0], from_m=1.8, to_m=3.4, color="#7a5038", top="#7a5038") for t in (6.4, 7.8)), dict(rect_m=[4.1, 9.8, -.25, 1.5], from_m=4.0, to_m=4.2, color="#54413c", top="#8d7a6a"), *rail(4.6, 9.6, -.1, 4.2, .95, "#54413c", .14, ends=1.4),
                 *foliage([(5, 8.8, 4.9, 5.25)], d=-.2, size=.26, colors=("#c9404a", "#4f7a2f", "#d5606a", "#5f8a35")), dict(rect_m=[2.4, 3.6, -.9, -.45], from_m=0, to_m=1.5, color="#e6e6e3", top="#d5d5d2"), *foliage([(-2, 2, 0, .9), (4, 9.6, 0, .9)], d=-2.4, size=.36, colors=("#8d5aa5", "#4f7a2f", "#c9404a", "#e3dfd5", "#5f8a35")), *rail(-3, 11, -4, .2, 1.1, "#6b463d", .18)])
    cc = "#e6dec8"
    for way, no, w, eave, up, down, span, note in (("439567117", "7", 7.2, 7.5, ((2.7, 1.1, True), (5.3, 1.8, False)), ((2.1, 1.2, True), (4.9, 1.9, False)), (-.2, 7.2), "the left half of a cream pair"), ("439567109", "9", 7.6, 8.0, ((2.1, 1.9, False), (4.9, 1.2, True)), ((2.0, 2.0, False), (4.9, 1.2, True)), (0, 6.1), "the right, slightly taller half of a cream pair")):
        door = next(t for t, b, d in down if d)
        cube(way, no, note + ": a balcony with a patterned iron rail runs across both at the upper floor, under it a French door at the head of a few steps and a wide brown window; brown plinth and a scrolled brown fence.", cc, [], eave, name="Dom bliźniaczy", roof_color="#4d3d38", plinth=.9, plinth_color="#6b4f45", trim="#cfc6ae", frame="#5a3a30", storeys=[], drop=("annexes",), parts=[ridge(eave + 1.7, w, 0, 8.7, .35)],
             blocks=[*(x for spec, y in ((up, 4.1), (down, 1.0)) for t, b, d in spec for x in (flat_opening(t, b, y + .05, y + 2.1, G, "#5a3a30") if d else wins((t, b, y + .75, y + 2.1), frame="#5a3a30"))), *(dict(rect_m=[t - .04, t + .04, -.14, 0], from_m=y + .75, to_m=y + 2.1, color="#5a3a30", top="#5a3a30") for spec, y in ((up, 4.1), (down, 1.0)) for t, b, d in spec if not d), *terrace(*span, 4.1, 1.2, "#54413c", "#54413c", step=.14), *terrace(door - 1.2, door + 1.2, 1.0, 1.3, "#b5aaa0", "#54413c", step=.14), *(dict(rect_m=[door + 1.2 + .3 * k, door + 1.5 + .3 * k, -1.2, -.2], from_m=-.1, to_m=.85 - .2 * k, color="#b5aaa0", top="#c0b5ab") for k in range(4)),
                     *([dict(rect_m=[5.9, 6.8, -.4, 0], from_m=5.6, to_m=6.2, color="#e3e3e0", top="#d5d5d2"), dict(rect_m=[7.6, 10.4, -.2, 5], from_m=2.5, to_m=2.7, color="#6b463a", top="#7a5548"), *(dict(rect_m=[10.2, 10.35, d, d + .15], from_m=0, to_m=2.5, color="#6b463a", top="#6b463a") for d in (-.1, 2.4, 4.8))] if no == "9" else []), *foliage([(.2, 2.4, 0, 1.4)] if no == "7" else [(.2, 1.4, 0, 1.2)], d=-2.2, size=.4, colors=vine), *rail(-.5, w, -4.4, .1, 1.2, "#6b4a42", .16)])
    # --- Żytnia 4 (September 2024, from the corner of Polna): a white two-storey house showing the lane its gable under a red-brown sheet
    # roof, two windows a floor and a small one in the gable, a red brick chimney; a low wing at the left with a brown lean-to roof and a
    # little timber balcony; a brown paling. The back and the right side are guesses.
    wh = "#efeee9"
    cube("439567031", "4", "a white two-storey house with its gable to the lane under a red-brown sheet roof: two white windows a floor, a small one in the "
         "gable, a red brick chimney; a low wing at the left under a brown lean-to roof with a little timber balcony; a brown paling with a red gate post.",
         wh, [], 5.8, roof_color="#8a4a3a", plinth=.5, plinth_color="#9a948a", trim=wh, storeys=[], name="Biały dom szczytem do ulicy",
         anchors=dict(front=[22.9728792, 53.8409001]), chimney="#9a4a3a",
         parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.3, rect_m=[3.2, 11.8, 1.3, 8.7], overhang_m=.4),
                dict(kind="flat", ridge="parallel", ridge_m=3.3, eave_m=3.2, rect_m=[0, 3.2, 0, 5.5])],
         blocks=[*deeper(1.3, wins((5.9, 1.0, 1.2, 2.5), (9.0, 1.3, 1.2, 2.5), (5.9, 1.0, 3.9, 5.1), (9.0, 1.3, 3.9, 5.1), (7.5, .8, 6.5, 7.3))),
                 dict(rect_m=[-.2, 3.4, -.5, 5.5], from_m=3.2, to_m=3.6, color="#6a4436", top="#6a4436"),
                 *terrace(.4, 3.0, 3.6, .6, "#8a6a4a", "#6a4436", planks=True), *wins((1.6, 1.0, 1.1, 2.4)),
                 *(dict(rect_m=[round(-2 + .16 * k, 2), round(-1.9 + .16 * k, 2), -3.05, -2.95], from_m=0, to_m=1.6, color="#5a3a2a", top="#5a3a2a") for k in range(110))])
    return out


def dates():
    return _dates(DATES)
