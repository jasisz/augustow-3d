"""Ulica Nad Nettą: one row of houses of the seventies and eighties looking at the river across a strip of grass. Read off Street View of August 2024."""
from market import dates as _dates
from market import foliage, writers
from plain import kit, spruce
from slowackiego import BLACK, BROWN, RUST, yard
from swierkowa import thujas, tidy

VIEW = {"name": "Google Street View, ulica Nad Nettą, August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
_C = (1974, 1990, "cube house")
DATES = {"246795853": (1980, 1995, "low villa with a glazed loggia"), "246795846": (1982, 1996, "half of a pair under one broad slanting roof"), "246795845": (1982, 1996, "half of a pair under one broad slanting roof"), "246795858": _C, "246795855": _C, "246795857": _C, "246795860": _C, "246795848": _C,
         "246795849": _C, "246795852": _C, "246795859": (1978, 1992, "cube with a gabled wing"), "246795854": _C, "246795861": (1980, 1996, "tall house never plastered"), "246795850": (1975, 1990, "cube with a columned veranda"), "246795856": (1975, 1995, "house with timber balconies"),
         "246795844": _C, "246795843": (1984, 1998, "tall gabled house")}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of August 2024")
    low, box, fence, piered, slab, quoins = yard(town, "Nad Nettą")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    green = ("#5a8a35", "#6f9a42", "#4f7a2f")

    def columns(places, d, low_, high, color, half=.14):
        return [slab(t - half, t + half, d - half, d + half, low_, high, color) for t in places]

    def white_pickets(d, t0, t1):
        return [*pickets(t0, t1, d, "#e2e1dc", 1.3, .22), *(slab(a - .25, a + .25, d - .25, d + .25, 0, 1.5, "#b5a88f") for a in (t0, (t0 + t1) / 2, t1))]

    w = "#e3e1da"
    box("246795853", "22", "a white villa low under a dark thin roof, its upper floor one long glazed loggia between boarded rails, vines on the pillars; tall spruces on the verge and white pickets on stone piers.", w, (0, 8.3, 0, 16.3), 7.9, 9.4, "#4a4745", [(2.0, 1.4, 1.8, 3.2), (6.0, 1.4, 1.8, 3.2)],
        [slab(.3, 8.0, -.04, 0, 4.7, 7.2, "#4d453f"), *wins((1.8, 1.8, 5.0, 7.0), (4.1, 1.8, 5.0, 7.0), (6.5, 1.8, 5.0, 7.0), d=-.04, frame="#4a3a32"), *deck(0, 8.3, 4.6, 1.1, w, BROWN, planks=True), *columns((.2, 8.1), -1.0, 0, 7.6, w), *foliage([(-.4, 1.2, .5, 4.4)], d=-1.2, size=.4, colors=green), *spruce(2, -11, 14, 3.4), *white_pickets(-7, -3, 11)], kind="hip", over=.8)
    seam, dark = "#e4e2dc", "#4a403b"
    box("246795846", "21", "the right half of a pair that shares one immense asymmetric roof, falling from the middle to thin eaves; white walls, two balconies of dark boards hung with geraniums, a garage under the bridge to the next house.", seam, (0, 8.0, 0, 12.1), 7.0, 9.6, "#54494a", [(1.8, 1.9, 5.0, 7.1), (6.0, 2.0, 4.6, 6.0), (1.8, 1.9, 2.0, 4.1), (6.0, 2.0, 2.2, 3.6), (4.6, .8, 6.7, 7.2)],
        [*deck(.2, 3.8, 4.8, 1.2, "#cfccc4", dark, planks=True), *deck(.2, 3.8, 1.8, 1.2, "#cfccc4", dark, planks=True), *foliage([(.3, 3.7, 2.7, 3.0)], d=-1.3, size=.18, colors=("#b5322f", "#c94a3a", "#5a8a35")), *white_pickets(-7, -1, 9)], kind="gable", way_of="perpendicular", over=.8)
    box("246795845", "20", "the left half of the pair, the point of its roof standing far out over the street; balconies of dark boards at both levels, a round lamp by the gate.", seam, (0, 9.5, 0, 13.3), 7.3, 9.8, "#54494a", [(7.4, 1.9, 5.0, 7.1), (3.2, 2.0, 4.6, 6.0), (7.4, 1.9, 2.0, 4.1), (3.2, 2.0, 2.2, 3.6)],
        [*deck(4.8, 9.3, 4.8, 1.3, "#cfccc4", dark, planks=True), *deck(4.8, 9.3, 1.8, 1.3, "#cfccc4", dark, planks=True), dict(rect_m=[3.4, 10.2, -1.5, 2], from_m=7.5, to_m=10.2, color="#cfccc4", top="#54494a", shape="gable"), *spruce(-1.8, -6, 5, 2.6), *white_pickets(-7, -4, 9)], kind="gable", way_of="perpendicular", over=.8)
    g19, e19 = "#77757b", "#4d474d"
    box("246795858", "19", "a slate-grey cube with white eyebrows over its windows and dark bands drawn round it, a balcony on the low wing at the left under its own little roof; a hedge, dark gates.", g19, (0, 9.0, 1.5, 9.9), 8.7, 9.9, "#4f4342", [(2.2, 2.2, 4.8, 7.0), (6.6, 1.6, 5.2, 6.7), (6.6, 1.6, 2.2, 3.7)],
        [*(slab(t - 1.1, t + 1.1, 1.44, 1.5, y, y + .3, "#d5d3d0") for t, y in ((6.6, 6.8), (6.6, 3.8))), slab(0, 9.0, 1.46, 1.5, 4.3, 4.6, e19), slab(4.5, 4.7, 1.46, 1.5, .9, 8.6, e19), *wins((2.2, 2.2, 2.0, 3.6)), *deck(0, 4.4, 4.3, 0.1, "#c9c7c4", BLACK, d=0.1), slab(-.3, 4.7, -.4, 1.5, 7.6, 7.8, "#4f4342"), *columns((.1, 4.3), 0, 4.3, 7.6, e19, .07),
         slab(-6, 3.0, -7.2, -6.2, 0, 1.9, "#3f6b34", "#4a7a3a"), *fence(-7, BLACK, t0=3, t1=11, high=1.6)], flats=[(0, 4.4, 0, 1.5, 4.2), (0, 7.8, 9.9, 12.4, 7.6)])
    b18 = "#c5b894"
    box("246795855", "18", "a pale ochre cube behind a whole wood of spruces, a vine hanging over the dark balcony of its wing; a red hydrant on the verge.", b18, (0, 8.8, 3.2, 13.6), 8.4, 9.7, "#6b5148", [(2.6, 1.8, 5.2, 7.0), (6.8, 1.2, 5.4, 6.8), (6.8, 1.2, 2.4, 3.8)],
        [*wins((2.0, 1.8, 5.0, 7.0), (4.8, 1.2, 5.4, 6.8), (2.0, 1.8, 2.2, 3.8), (4.8, 1.2, 2.4, 3.8)), *deck(.1, 4.0, 4.6, 1.1, "#b5a98c", "#4a382f", planks=True), *foliage([(3.6, 5.4, 1.5, 6.8)], d=-1.0, size=.5, colors=green), *spruce(0.5, -5, 13, 3.2), *spruce(5.6, -5.4, 14, 3.4), *spruce(10.5, -5, 12, 3.0), slab(8, 8.4, -10.4, -10, 0, .9, "#c0322c"), *fence(-7, BROWN)], flats=[(0, 6.5, 0, 3.2, 8.0)])
    y17 = "#b8ab78"
    box("246795857", "17", "an olive-yellow cube with red-brown window frames, a thin slab of balcony reaching across and out to the side on one white post; rhododendrons and a blue spruce hide the ground floor.", y17, (0, 9.0, 0, 7.7), 8.9, 9.9, "#5d4b45", [(2.8, 2.2, 5.0, 7.0), (7.0, 1.4, 5.4, 6.9), (2.8, 2.2, 2.2, 3.8), (7.0, 1.4, 2.4, 3.8)],
        [*deck(-1.6, 6.0, 4.7, 1.4, "#cfc8ae", "#a5a08d"), *columns((-1.4,), -1.2, 0, 4.6, "#dad6c8", .09), *spruce(8.4, -3.5, 7, 2.6, "#4f6f70", "#6a8a8c"), *foliage([(-2, 6, 0, 2.8)], d=-4, size=.8, colors=green), *pickets(-4, 13, -7, "#6b4a3c", 1.3, .2)], frame="#7a3a34", kind="gable")
    c16 = "#cdb98c"
    box("246795860", "16", "a straw-yellow cube trimmed in brown, two narrow balconies in brown bars at its left, a stair with a rail between clipped yews; a brown sheet edge along the flat roof.", c16, (0, 9.2, 0, 8.5), 8.6, 9.7, "#6b4638", [(2.8, 2.4, 5.2, 7.2), (7.0, 1.6, 5.6, 7.0), (2.8, 2.4, 2.4, 4.4), (7.0, 1.6, 2.8, 4.2)],
        [*deck(.4, 5.2, 5.0, 1.1, "#8d5a48", "#7a4a3c"), *deck(.4, 5.2, 2.2, 1.1, "#8d5a48", "#7a4a3c"), *steps(4.6, 5.8, 2.1, 7, "#9a8f7d", -.2), dict(rect_m=[2.4, 6.4, -5.4, -2.6], from_m=0, to_m=2.4, color="#35602d", shape="sphere"), *thujas([-3.4, -2.2, -1.0], -4.6, 3.0), dict(rect_m=[-.4, 1.6, -5.2, -3.4], from_m=0, to_m=2.2, color="#7a9a3a", shape="sphere"), *fence(-7, BLACK, base="#b5b0a5")], frame="#6b4034", kind="gable", plinth=1.6, plinth_color="#a56a4c")
    c15, b15 = "#d8cba3", "#5d4034"
    box("246795848", "15", "a cream cube with a glazed winter garden in brown frames standing on its wing like the bridge of a ship, an orange door beneath it; a stair with bars, thujas, a dark fence.", c15, (0, 9.3, 1.2, 8.3), 8.4, 9.5, "#6b4638", [(7.2, 1.6, 5.4, 6.9), (7.2, 1.6, 2.6, 4.0)],
        [slab(-.2, 5.4, -.6, 1.2, 4.6, 4.9, b15), slab(-.1, 5.3, -.5, 1.2, 4.9, 7.4, b15), *(wins(*((.7 + 1.05 * k, .85, 5.3, 7.1) for k in range(5)), d=-.5, frame="#e5e2da")), slab(-.4, 5.6, -.8, 1.3, 7.4, 7.6, "#4a3a34"), slab(0, 5.2, -.2, 1.2, 0, 4.6, c15), *wins((1.6, 2.0, 2.4, 3.8), d=-.2, frame=b15), slab(3.8, 4.9, -.26, -.2, 1.4, 3.9, "#cf8030"), *steps(3.6, 5.1, 1.4, 5, "#9a8f7d", -.2), *thujas([10.6, 11.8], -4, 3.2), *fence(-7, BLACK, base="#b5b0a5")], frame=b15, flats=[(0, 9.3, 0, 1.2, .3)], kind="gable", plinth=1.2)
    s14 = "#d9d29f"
    box("246795849", "14", "a pale yellow cube under a dark green edge, its windows in shaped green frames, a striped awning over the long balcony; a red-brown fence swelling in waves, dense hedges.", s14, (0, 9.6, 0, 10.3), 8.3, 9.3, "#3f5248", [(2.8, 2.4, 5.2, 6.8), (6.4, 1.0, 4.8, 6.8), (3.4, 2.4, 2.2, 3.9)],
        [*(slab(t - w_ / 2 - .25, t + w_ / 2 + .25, -.025, 0, a - .2, b + .25, "#3f5248") for t, w_, a, b in ((2.8, 2.4, 5.2, 6.8), (6.4, 1.0, 4.8, 6.8), (3.4, 2.4, 2.2, 3.9))), *deck(0, 8.6, 4.6, 1.2, "#c9c29a", "#3f4a44"), slab(0, 8.6, -1.3, 0, 7.3, 7.45, "#c9c5b0"), slab(0, 9.6, -.05, 0, 7.9, 8.3, "#3f5248"), *foliage([(-5, 2, 0, 3.0), (7, 11, 0, 3.0)], d=-4.5, size=.8, colors=green), *pickets(-2, 12, -7, "#7a3a38", 1.5, .18)], kind="gable")
    p13 = "#d8ab86"
    box("246795852", "13", "a peach-coloured cube, a broad terrace with thin bars on the wing at the left over a shaded garden door; gates between white piers.", p13, (0, 9.7, 0, 10.0), 8.6, 9.7, "#8d5a48", [(2.4, 1.8, 5.0, 7.0), (7.2, 1.8, 5.4, 6.9), (2.4, 2.0, 1.9, 3.9), (7.2, 1.8, 2.3, 3.8)],
        [*deck(-1.6, 5.2, 4.5, 1.9, "#d0b59c", "#8a7a70"), slab(-1.6, -1.35, -1.9, 0, 0, 4.4, p13), *columns((5.0,), -1.7, 0, 4.4, p13, .12), *(slab(a, a + .5, -7.25, -6.75, 0, 1.7, "#dcd9d0") for a in (-3, 0.2, 3.6)), *fence(-7, "#4a3a36", t0=-3, t1=3.6, high=1.5), slab(4, 13, -7.4, -6.4, 0, 2.4, "#3f6b34", "#4a7a3a")], kind="gable")
    g12 = "#c9c6be"
    box("246795859", "12", "a grey-white cube with a whole gabled house pushed out before it: a boarded roof runs out over a balcony at its left side, a broad window below drowns in vine; two flat windows with dark frames on the cube behind.", g12, (3.4, 12.3, 4.6, 13.4), 8.6, 9.7, "#4f4543", [(9.8, 1.8, 5.6, 7.2), (9.8, 1.8, 2.4, 3.9)],
        [dict(rect_m=[-.9, 8.2, -.9, 4.9], from_m=6.2, to_m=9.5, color=g12, top="#4f4543", shape="gable"), slab(1.5, 7.3, 0, 4.7, 4.5, 6.3, g12), *wins((3.6, 1.8, 5.4, 7.2), (4.2, 4.4, 2.2, 4.0), frame="#4a3a34"), *deck(0, 1.6, 4.6, .1, "#b5b0a5", BLACK), *foliage([(-.4, 3, .4, 4.4), (3, 8, .4, 2.0)], d=-.6, size=.5, colors=("#3f5f2f", "#4a6b35", "#55702f")), dict(rect_m=[0, 4, -10.4, -7.4], from_m=0, to_m=2.4, color="#4a7a35", shape="sphere"), *fence(-6, RUST)],
        flats=[(0, 7.3, 0, 4.6, 4.5)], frame="#4a3a34", kind="gable")
    g11 = "#bab8b3"
    box("246795854", "11", "a plain pale grey cube, one balcony with a rounded grille at the left of the upper floor, a lone lamp with a globe on the verge; a brown fence and hydrangeas.", g11, (0, 8.7, 0, 8.2), 8.6, 9.4, "#5f5654", [(2.2, 1.8, 5.0, 7.0), (6.4, 1.8, 5.4, 6.9), (6.2, 2.2, 2.3, 3.9), (2.2, 1.6, 2.4, 3.9)],
        [*deck(-.4, 4.2, 4.7, 1.2, "#a5a29c", BLACK), *foliage([(-2, 4, 0, 2.2)], d=-2.6, size=.7, colors=("#4f7a35", "#7a4a5a", "#5a8a35")), *fence(-7, RUST)], kind="gable")
    br = "#b5b3ac"
    box("246795861", "9", "a tall house of three floors laid in pale grey block and never plastered, its windows set out of line as if a stair ran behind them, the flank still blinder; a rank little garden with a topiary pine.", br, (0, 8.9, 0, 9.8), 9.8, 10.8, "#5f4d48", [(4.6, 1.8, 6.4, 7.8), (6.0, 1.6, 3.6, 4.9), (6.0, 1.2, .9, 2.0), (2.2, 1.0, 3.6, 4.9), (6.0, 1.2, 8.7, 9.2)],
        [*(slab(0, 8.9, -.02, 0, .6 + .42 * k, .63 + .42 * k, "#94928a") for k in range(22)), slab(2.6, 3.8, -.05, 0, 0, 2.2, "#6b3a32"), *(dict(rect_m=[a, a + 1.3, -4.6, -3.3], from_m=y, to_m=y + .8, color="#4a7035", shape="sphere") for a, y in ((6, 1.2), (7.2, 1.9), (8.4, 1.3))), slab(7.7, 7.9, -4, -3.8, 0, 1.9, "#6b4f3c"), *fence(-6, BROWN, gap=.3)], kind="gable", frame="#7a4234", over=.3, flats=[(0, 5.6, 9.8, 13.9, 8.8)])
    v8 = "#a59c8c"
    box("246795850", "8", "a grey-beige cube behind a veranda on white columns, over it a balcony with a dark panelled front and a thin flat roof on posts: a riverside pension in small; an arbour and a wide brown gate.", v8, (0, 9.1, 0, 8.1), 8.8, 9.7, "#6b4a3f", [(2.4, 2.2, 5.0, 7.0), (6.6, 2.2, 5.0, 7.0), (2.4, 2.2, 1.9, 4.0), (6.6, 2.2, 1.9, 4.0)],
        [slab(0, 9.1, -2.4, 0, 1.2, 1.5, "#b5b0a5"), slab(0, 9.1, -2.4, 0, 4.4, 4.7, "#d5d2ca"), slab(0, 9.1, -2.42, -2.34, 4.7, 5.6, "#3f3836"), slab(-.02, .06, -2.4, 0, 4.7, 5.6, "#3f3836"), slab(9.04, 9.12, -2.4, 0, 4.7, 5.6, "#3f3836"), slab(-.3, 9.4, -2.7, 0, 7.6, 7.8, "#5a4640"), *columns((.2, 3.1, 6.0, 8.9), -2.3, 0, 4.4, "#e2e0da", .15), *columns((.2, 3.1, 6.0, 8.9), -2.3, 4.7, 7.6, "#e2e0da", .08),
         *steps(.4, 2.2, 1.4, 5, "#9a958a", -2.4), slab(-5, -2, -4, -1.5, 2.2, 2.4, "#4a3a34"), *columns((-4.8, -2.2), -3.8, 0, 2.2, "#4a3a34", .06), *fence(-7, BROWN, high=1.5)], kind="gable", plinth=1.4)
    g5, t5 = "#7fbf83", "#5a3f38"
    low("246795856", "5", "Dom", "a bright green house with a long timber balcony in carved boards under deep eaves and two sharp glazed triangles on the roof; beside it a garden room under blue sheeting with curtains tied back to its posts.", g5, t5, [(1.8, 1.4), (6.2, 1.4)], door=4.0, eave=5.6, high=1.5, sill=1.2, door_color="#7a4a35",
        parts=[dict(kind="gable", ridge="parallel", ridge_m=7.7, rect_m=[0, 8.2, 0, 13.6], overhang_m=1.0)], drop=("annexes",), blocks=[*wins((1.8, 1.0, 3.5, 5.3), (4.6, 1.0, 3.5, 5.3), (6.8, 1.4, 3.8, 5.1)), slab(-1.2, 8.6, -1.3, 0, 3.1, 3.35, t5), *(slab(-1.2, 8.6, -1.32, -1.26, 3.45 + .3 * k, 3.68 + .3 * k, t5) for k in range(3)), *columns((-1.1, 8.5), -1.2, 0, 3.1, t5, .08),
               *(dict(rect_m=[a, a + 1.8, 0.4, 4.6], from_m=6.0, to_m=8.6, color="#6b5a50", top=t5, shape="gable") for a in (2.0, 5.2)), slab(8.4, 16.0, -2.5, 3.5, 2.6, 2.75, "#5f86b5"), *columns((8.6, 11, 13.4, 15.8), -2.4, 0, 2.6, "#8a6a4c", .08), *(slab(a, a + .5, -2.42, -2.36, .2, 2.5, "#e0d8c5") for a in (8.8, 10.4, 11.2, 12.8, 13.6, 15.2)), *pickets(5, 17, -6.5, "#6b4034", 1.2, .2), *fence(-6.5, RUST, t0=-4, t1=5), slab(-4.6, -3.9, -6.8, -6.2, 0, 1.9, "#d5d2ca")])
    l4 = "#b3aeb0"
    box("246795844", "4", "a tall lilac-grey cube of three floors half lost behind a lime, one window above another on the side you see, a balcony at the other end; a dark fence grown through with grass.", l4, (0, 10.3, 3.1, 12.6), 9.6, 10.9, "#5f5552", [(8.2, 1.8, 6.8, 8.2), (8.2, 1.8, 3.9, 5.3), (8.2, 1.8, 1.0, 2.2), (2.2, 1.8, 6.4, 8.2), (2.2, 1.8, 3.5, 5.3)],
        [*deck(.2, 4.2, 3.3, 1.1, "#a5a0a0", BLACK, d=3.1), *deck(.2, 4.2, 6.2, 1.1, "#a5a0a0", BLACK, d=3.1), *wins((7.4, 1.8, 6.8, 8.2), (7.4, 1.8, 3.9, 5.3), (7.4, 1.8, 1.0, 2.2)), *fence(-8, BLACK)], flats=[(4.4, 10.3, 0, 3.1, 9.2)], kind="hip")
    w3, b3 = "#dcd9cd", "#4f3a3c"
    box("246795843", "3", "a tall white gable at the corner with three dark balconies hung at different heights, a stair running up its left side to the first floor, a wine-brown ground floor; a fence of dark boards on fieldstone with white-capped piers.", w3, (0, 9.1, 1.2, 14.5), 8.6, 10.7, "#54413e", [(6.6, 1.5, 6.4, 7.9), (2.2, 1.4, 6.2, 8.2), (6.8, 1.4, 3.4, 5.4), (2.2, 1.4, 3.6, 5.2), (4.6, .9, 8.7, 9.6)],
        [*wins((6.8, 1.6, 5.9, 7.9), (6.8, 1.6, 3.1, 5.1)), *deck(4.6, 9.2, 5.8, 1.1, "#c5c0b5", b3, planks=True), *deck(4.6, 9.2, 3.0, 1.1, "#c5c0b5", b3, planks=True), *deck(.1, 4.2, 5.9, 1.0, "#c5c0b5", b3, d=1.2, planks=True), *(slab(-1.5, -.2, 6.5 - .42 * k, 6.9 - .42 * k, 0, 2.9 - .22 * k, "#a5a098") for k in range(13)), *wins((6.8, 2.0, .6, 1.6)),
         *(x for k in range(6) for x in (slab(-6 + 3.6 * k, -5.4 + 3.6 * k, -6.3, -5.7, 0, 1.9, "#cfc9ba"),)), *pickets(-6, 13, -6, "#4a3434", 1.6, .2)], flats=[(4.4, 9.1, 0, 1.2, 8.5)], kind="gable", way_of="perpendicular", plinth=2.4, plinth_color="#7a4a44")
    return tidy(out)


def dates():
    return _dates(DATES)
