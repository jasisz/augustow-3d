"""Ulica Jarzębinowa, three rows of terraced houses of the eighties with plank balconies, house by house. Seen in Street View of October 2023."""
from maja import flat_opening
from market import foliage, rail, writers
from market import dates as _dates
from plain import deeper, kit, pitched, shapes, spruce

VIEW = {"name": "Google Street View, ulica Jarzębinowa, October 2023 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2023-10", "status": "Observed"}

_ROW = (1980, 1992, "terraced house")
DATES = {**{w: _ROW for w in ("245775561", "245775563", "245775560", "245775562", "245774412", "245774408", "245774409", "245774410", "237779699", "245774411", "245777466", "245777462", "245777463", "245777460", "245777467", "245777464", "245777461")}, "245777465": (1982, 1998, "low end house of a row"), "237779689": (1995, 2008, "house with a round window")}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2023")
    low, cube = shapes(town, "Jarzębinowa")
    G, W, B, vine, ridge, loft, terrace, pickets, steps, wins, hip, loggia, piers = kit()
    hedge, dark, BR = ("#4f7a2f", "#5a8a35", "#456b2a"), ("#3f6a35", "#335a2c", "#4a753a"), "#6b4038"

    def row(way, no, w, deep, note, wall, inner, ground, gate, planks="#8d4f3f", roof="#7a4f45", frame=W, green=(), flowers=False, blocks=(), door=True):
        """The sunny rows: garage below, a window wall behind a full-width plank balcony, above it a small window and a loggia with a balcony of its own."""
        blooms = foliage([(.3, w - .3, 3.75, 4.15), (w * .5, w - .3, 6.5, 6.85)], d=-1.15, size=.26, colors=("#c9404a", "#d5606a", "#5f8a35")) if flowers else []
        cube(way, no, "a house of the row: " + note, wall, [], 8.5, name="Dom w szeregu", roof_color=roof, plinth=.2, trim=wall, frame=frame, storeys=[], drop=("annexes",), parts=[ridge(10.4, w, 0, deep, .45)],
             blocks=[dict(rect_m=[.12, w - .12, -.03, 0], from_m=0, to_m=2.75, color=ground, top=ground), *deeper(-.03, [*flat_opening(w - 1.75, 2.6, .05, 2.25, gate, ground), *(dict(rect_m=[w - 3.0, w - .5, -.13, 0], from_m=.4 + .42 * k, to_m=.43 + .42 * k, color="#3f302b" if gate != "#e6e4de" else "#c5c3bc", top=gate) for k in range(5)), *(flat_opening(.95, .95, .1, 2.2, "#5a3a30", W) if door else []), *wins((2.15, .9, 1.0, 2.1), frame=frame)]),
                     dict(rect_m=[.2, w - .2, -.03, 0], from_m=2.95, to_m=5.45, color=inner, top=inner), *deeper(-.03, [*wins((w * .56, w * .62, 3.75, 5.15), frame=frame), *(dict(rect_m=[w * .56 + s * w * .155 - .04, w * .56 + s * w * .155 + .04, -.14, 0], from_m=3.75, to_m=5.15, color=frame, top=frame) for s in (-1, 0, 1)), *flat_opening(w * .56 + w * .23, .9, 3.0, 5.15, G, frame)]), *terrace(.05, w - .05, 2.95, 1.2, inner, planks, planks=True),
                     *wins((1.3, 1.15, 6.4, 7.7), frame=frame), dict(rect_m=[w * .42, w - .15, -.03, 0], from_m=5.75, to_m=8.2, color=inner, top=inner), *deeper(-.03, [*flat_opening(w * .56, .85, 5.8, 7.85, G, frame), *wins((w * .78, 1.3, 6.5, 7.85), frame=frame)]), *terrace(w * .42, w - .1, 5.75, .9, inner, planks, planks=True), dict(rect_m=[0, w, -1.2, 0], from_m=8.3, to_m=8.5, color=roof, top=roof), *(dict(rect_m=[t, t + .16, -1.1, 0], from_m=2.75, to_m=8.3, color=wall, top=wall) for t in (-.08, w - .08)), *blooms, *blocks, *(x for a, b, hi in green for x in foliage([(a, b, 0, hi)], d=-5, size=.55, colors=hedge))])

    brick = ("#a5523f", "#b5654a")
    row("245775561", "20", 6.5, 14.4, "white, geraniums along both balconies, a wine-red garage and a blue spruce in front.", "#ebe8e0", "#e3ddd0", "#8d4a45", "#7a3530", flowers=True, blocks=[*spruce(1.0, -5, 4.6, 1.9, dark="#6b8a8d", light="#8fa9ab"), *(x for k in range(4) for x in spruce(-2.4 + .2 * k, -3 - 2.0 * k, 6.4, .95, dark="#5a8a35", light="#7aa545")), *piers(-2, 6.5, -13, 4.2, *brick, B, 1.6, 2)])
    row("245775563", "18", 6.0, 14.4, "white outside, warm apricot within its loggias, a dark timber garage under a little red canopy.", "#ece6d6", "#dba55f", "#6b4a40", "#4d342c", blocks=[*spruce(1.4, -5.5, 3.4, .9, dark="#5a8a35", light="#7aa545"), *piers(0, 6.0, -13, 3.0, *brick, B, 1.6, 2)])
    row("245775560", "16", 6.1, 15.0, "cream with apricot loggias, brown window frames, a conical cypress beside the drive.", "#efe6c8", "#dba35a", "#a08578", "#5a3f35", frame="#7a4a38", blocks=[*spruce(.4, -3, 6.0, 1.2, dark="#4f7a35", light="#6b9a45"), *spruce(.2, -6, 3.6, 1.1, dark="#7a9a3a", light="#95b04a"), *rail(0, 6, -13, .1, 1.4, "#a5503f", .16)])
    row("245775562", "14", 6.9, 15.5, "the end of the first row, white with loggias painted leaf green, brown window frames and a great brown garage gate.", "#eff0ea", "#a5c98a", "#8d756b", "#5a3a2c", frame="#7a4a38", planks="#8d5a48", blocks=[*piers(0, 7, -13, 3.4, *brick, "#a5503f", 1.6, 2), *foliage([(8.6, 11.6, 0, 3.2)], d=-4, size=.55, colors=dark)])
    row("245774412", "12", 7.1, 14.6, "the first of the second row, white above a brick-red ground floor, its plank rails a deep wine red.", "#f0f0ee", "#e6e6e4", "#b5523d", "#8d4032", planks="#9a4038", roof="#5f6a66", blocks=[*foliage([(-5, -1.5, 0, 5.4)], d=-5, size=.7, colors=("#a5793a", "#8d8a3f", "#6f8a35", "#b58a45")), *piers(-4, 7, -12, 3.6, "#c9c6bd", "#54504d", "#7a3a33", 1.5, 2)])
    row("245774408", "10", 5.9, 14.0, "white all over, brown garage door, pale brown rails.", "#f0efeb", "#e5e3dc", "#e6e2d8", "#5f4035", planks="#9a6a5a", blocks=[*piers(0, 5.9, -12, 5.8, "#b5654a", "#8d4a3a", "#7a3a33", 1.5, 2)])
    row("245774409", "8", 6.3, 13.7, "white, behind a head-high hedge of clipped thuja.", "#efefed", "#e6e4df", "#d9d5cb", "#6b4a3d", green=((0, 6.2, 2.8),), blocks=[*rail(0, 6.2, -12, .1, 1.5, "#7a5a4d", .14)])
    row("245774410", "6", 5.4, 13.5, "white, a red tiled lean-to over its balcony, a hedge along the path.", "#f1f0ec", "#e6e1d5", "#b58a78", "#8d4a3a", blocks=[dict(rect_m=[.1, 5.3, -1.3, 0], from_m=5.45, to_m=5.58, color="#a5503f", top="#a5503f"), *foliage([(0, 1.2, 0, 1.9)], d=-5, size=.5, colors=hedge)])
    row("237779699", "4", 5.9, 13.5, "white, two satellite dishes on the upper wall, a hedge and a strip of lawn.", "#f2f2f0", "#e6e4dd", "#cdb8a8", "#e6e4de", blocks=[*(dict(rect_m=[2.3 - r, 2.3 + r, -.55, -.48], from_m=7.0 - q, to_m=7.0 + q, color="#e3e3e0", top="#e3e3e0") for r, q in ((.42, .28), (.28, .42))), *foliage([(4.8, 5.9, 0, 1.5)], d=-4, size=.5, colors=hedge)])
    row("245774411", "2", 6.6, 13.5, "the end of the second row, white with cream loggias and a cream side wall, a white garage door.", "#f3f2ee", "#ebddb0", "#d5c0ae", "#e6e4de", planks="#9a5a48", blocks=[*piers(0, 6.6, -12, 6.4, "#c5b5a5", "#a59585", "#7a5a4d", 1.5, 3), *foliage([(9, 12.5, 0, 4.5)], d=-4, size=.7, colors=("#c9963a", "#d5a84a", "#a5893a", "#b5703a"))])

    def shady(way, no, w, deep, note, wall, ground, gate, bars, steel=False, inner=None, eave=8.6, blocks=()):
        """The row across the street: two windows in the plain middle floor, above them one balcony from party wall to party wall, garage and door under a thin canopy."""
        inner = inner or wall
        cube(way, no, "a house of the shaded row: " + note, wall, [], eave, name="Dom w szeregu", roof_color="#4d4342", plinth=.2, trim=wall, frame=BR, storeys=[], drop=("annexes",), parts=[ridge(eave + 2.0, w, 0, deep, .4)],
             blocks=[dict(rect_m=[.1, w - .1, -.03, 0], from_m=0, to_m=2.6, color=ground, top=ground), *deeper(-.03, [*flat_opening(1.75, 2.5, .05, 2.2, gate, ground), *(dict(rect_m=[.55, 2.95, -.13, 0], from_m=.4 + .42 * k, to_m=.43 + .42 * k, color="#2f2c2b", top=gate) for k in range(5)), *wins((w - 2.0, 1.4, .9, 2.1), frame=BR), *flat_opening(w - .75, .85, .1, 2.15, "#e3e1da", W)]), dict(rect_m=[.1, w - .1, -.8, 0], from_m=2.6, to_m=2.74, color="#54403c", top="#6b524c"),
                     *wins((1.7, 1.8, 3.8, 5.15), (w - 1.6, 1.8, 3.8, 5.15), frame=BR), *(dict(rect_m=[t - .03, t + .03, -.12, 0], from_m=3.8, to_m=5.15, color=BR, top=BR) for t in (1.7, w - 1.6)), dict(rect_m=[.1, w - .1, -.03, 0], from_m=5.8, to_m=8.2, color=inner, top=inner), *deeper(-.03, [*flat_opening(1.7, 1.8, 5.85, 7.9, G, BR), *wins((w - 1.6, 1.7, 6.6, 7.9), frame=BR)]),
                     *terrace(.05, w - .05, 5.8, 1.1, wall, bars, planks=not steel), dict(rect_m=[0, w, -1.15, 0], from_m=eave - .2, to_m=eave, color="#4d4342", top="#4d4342"), *(dict(rect_m=[t, t + .16, -1.1, 0], from_m=2.74, to_m=eave - .2, color=wall, top=wall) for t in (-.08, w - .08)), *blocks])

    low("245777465", "1a", "Niski dom na końcu szeregu", "the low white end house of the shaded row: two storeys only, a small window over a sheet-metal lean-to that shelters the door and a window; clipped pines along the paling.", "#e9e7e6", "#7a7370", [], eave=5.5, plinth=.3, gable="#e9e7e6", side="#e9e7e6", trim="#c5c2bf", frame=W, drop=("annexes",), parts=[ridge(7.6, 5.9, 0, 14.8, .35)],
        blocks=[*wins((3.4, 1.6, 3.9, 5.0)), dict(rect_m=[.2, 5.7, -1.0, 0], from_m=2.6, to_m=2.75, color="#54504f", top="#7a7370"), *flat_opening(2.5, 1.0, .3, 2.4, "#5a3a30", W), *wins((4.1, 1.5, 1.2, 2.3)), *(x for k in range(6) for x in foliage([(-7 + 1.7 * k, -5.6 + 1.7 * k, .6, 2.6)], d=-5, size=.6, colors=dark)), *pickets(-8, 2, -9, "#7a4a3d", 1.4, .16)])
    shady("245777461", "1", 6.4, 14.6, "cream, graphite garage door, black planks.", "#e6dcb8", "#d9d0b2", "#4d5256", "#3a3836", blocks=[dict(rect_m=[4.0, 5.4, -1.6, -1.2], from_m=.35, to_m=.45, color="#8d5a40", top="#8d5a40"), *piers(0, 6.4, -9, 6.2, "#a59f98", "#c5c2bb", B, 1.6, 3)])
    shady("245777464", "3", 5.8, 14.3, "white tinged with lilac, dark stone slabs round the garage, a rail of thin steel tubes.", "#e0dbe0", "#54463f", "#8d857c", "#8d8f92", steel=True, blocks=foliage([(3.4, 5.4, 0, .8)], d=-1.5, size=.35, colors=hedge))
    shady("245777467", "5", 6.4, 14.3, "white, dark brown planks, a brown garage gate and a lattice window.", "#dcdada", "#a59a90", "#54382d", "#54382d", blocks=[*spruce(.4, -5, 6, 1.5), *piers(0, 6.4, -9, 6.2, "#b5704a", "#a5563f", "#54403a", 1.6, 3)])
    shady("245777460", "7", 6.2, 15.1, "salmon pink, dark brown planks.", "#d5a592", "#a5786a", "#5a3a30", "#4d342c", blocks=foliage([(3, 6, 0, 1.4)], d=-5, size=.5, colors=dark))
    shady("245777463", "9", 6.0, 15.6, "brick red with pale window reveals, half hidden by a spruce.", "#a8604a", "#8d5040", "#54382d", "#4d342c", blocks=[*spruce(2.0, -6, 8, 2.0), *foliage([(3.6, 6, 0, 1.6)], d=-6, size=.5, colors=dark)])
    shady("245777462", "11a", 6.1, 15.9, "dark rose plaster behind old spruces; its openings are taken from its neighbours.", "#b5857a", "#9a6f65", "#54382d", "#54382d", blocks=[*spruce(1.0, -8, 11, 2.4), *pickets(0, 6, -12, "#54504d", 1.3, .18)])
    shady("245777466", "11", 6.2, 15.8, "the far end of the row, grey-beige, seen only past a thuja and a green gate: a window over a door canopy, a red-clad dormer in the roof.", "#cfc6b8", "#b5aca0", "#6b5a50", "#6b4a3d", eave=7.4, blocks=[*spruce(4.6, -6, 9, 1.7, dark="#5a7a35", light="#7a9545"), *pickets(1.5, 5, -12, "#4fae45", 1.5, .18)])
    yl = "#ecd98f"
    low("237779689", "1D", "Żółty dom z okrągłym okienkiem", "a yellow house under dark brown tiles with two brick chimneys: a broad gable over its front has a single round window; a wall of old juniper hides the rest, gateposts of red brick with black iron.", yl, "#54423d", [(1.8, 1.4)], eave=3.8, plinth=.4, gable=yl, side=yl, trim="#cdb96f", frame=W, chimney="#8d5a48", drop=("annexes",), parts=[ridge(8.6, 10.7, 0, 9.1, .6)],
        blocks=[dict(rect_m=[2.6, 7.6, -.6, 3], from_m=0, to_m=4.1, color=yl, top="#54423d"), *pitched(5.1, 3.1, 4.0, 3.0, -1.1, 5, yl, "#54423d"), *(dict(rect_m=[5.1 - a, 5.1 + a, -1.1 - e, -1.04], from_m=5.2 - b, to_m=5.2 + b, color=c, top=c) for a, b, c, e in ((.4, .22, "#8d6a48", .02), (.22, .4, "#8d6a48", .02), (.34, .34, "#8d6a48", .01), (.28, .16, G, .05), (.16, .28, G, .05), (.23, .23, G, .04))), *deeper(-.6, wins((5.1, 2.0, 1.2, 2.6))), *flat_opening(1.4, 1.0, .4, 2.5, BR, W), *foliage([(3, 10, 0, 3.0)], d=-4, size=.6, colors=("#4f6f5a", "#3f5f4a", "#5f7f68")), *piers(-1, 11, -6, 4, *brick, B, 1.8, 2), *rail(-1, 11, -6, .4, 1.3, B, .16)])
    return out


def dates():
    return _dates(DATES)
