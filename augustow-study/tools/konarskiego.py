"""Ulica Stanisława Konarskiego above the Necko: a row of cubes of the seventies and eighties, each with another idea for its stairs and balconies. Read off Street View of October 2023 and August 2024."""
from market import dates as _dates
from market import foliage, rail, writers
from plain import deeper, kit, pitched, spruce
from slowackiego import BLACK, BROWN, RUST, yard
from swierkowa import thujas, tidy

VIEW = {"name": "Google Street View, ulica Stanisława Konarskiego, October 2023 and August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
_C = (1974, 1990, "cube house")
DATES = {"247163569": (1990, 2005, "villa left unfinished"), "247163560": (1982, 1996, "tall house with two little gables"), "247163561": (1978, 1992, "cube with an arcaded terrace"), "247163570": _C, "247163564": _C, "247163573": (1978, 1990, "cube with an open stair"),
         "247163574": _C, "247163566": _C, "247163572": _C, "247163565": _C, "247163571": (2005, 2020, "cube rebuilt under a slanting roof"), "247163568": _C, "247163563": (1985, 2000, "house with columns"), "247163575": _C, "247163576": _C, "247163562": _C,
         "247163788": _C, "247163787": _C, "247163783": _C, "247163784": _C, "247163786": _C, "247163785": _C}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of October 2023 and August 2024")
    low, box, fence, piered, slab, quoins = yard(town, "Stanisława Konarskiego")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    green = ("#5a8a35", "#6f9a42", "#4f7a2f")

    def columns(places, d, low_, high, color, half=.17):
        return [slab(t - half, t + half, d - half, d + half, low_, high, color) for t in places]

    def flight(t0, t1, y0, y1, d, color, n=10):
        """An open stair climbing along the front from t0 to t1."""
        return [slab(*sorted((t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)), d - 1.1, d, max(-.1, y0 + (y1 - y0) * (k + 1) / n - .35), y0 + (y1 - y0) * (k + 1) / n, color) for k in range(n)]

    pale, dark = "#c9c7c0", "#5a4038"
    box("247163569", "2", "a villa of bare pale blocks, never plastered: dark grey holes for windows, a steep glazed triangle standing on the low roof, the eaves reaching far out at the corner on the side of the crossing; a meadow with pines around it.", pale, (0, 11.0, 0, 14.4), 8.4, 10.6, dark,
        [(2.0, 1.9, 5.4, 7.2), (5.0, .9, 5.4, 7.2), (6.8, .9, 5.4, 7.2), (2.0, 1.9, 2.4, 4.2), (5.0, .9, 2.4, 4.2), (6.8, .9, 2.4, 4.2)],
        [*(slab(0, 8.0, -.02, 0, .9 + .5 * k, .93 + .5 * k, "#aaa89f") for k in range(15)), slab(3.5, 3.75, -.05, 0, .5, 8.3, "#aaa89f"), *wins((2.0, 1.6, .7, 1.5), (5.8, 1.6, .7, 1.5), frame="#7d8a94"), dict(rect_m=[4.0, 7.2, 1.0, 6.0], from_m=9.0, to_m=11.4, color="#6b5a58", top="#5a2f2c", shape="gable"), slab(8.0, 11.6, -1.0, 2.0, 7.0, 7.2, "#8a5a3a"), *spruce(14.5, -4, 6, 2.2), *spruce(17, -7, 5, 2.0)], frame="#55585c", plinth=.6, kind="hip", over=.9)
    g4 = "#b3a99a"
    box("247163560", "4", "a tall taupe house of three storeys, balconies with dark round-bellied bars across both upper floors and on round the corner, long windows in the attic under two little triangular gables; drive with white stone piers.", g4, (0, 10.6, 0, 9.5), 10.3, 12.0, "#4f3f3b",
        [(3.4, 2.2, 6.2, 8.3), (7.6, 1.9, 6.2, 7.8), (3.4, 2.2, 3.2, 5.3), (7.6, 1.9, 3.2, 4.8), (3.2, 1.8, 9.0, 9.6), (7.6, 1.8, 9.0, 9.6), (4.0, 1.8, .9, 2.0)],
        [*deck(1.2, 10.9, 6.0, 1.2, "#8a7a6e", BROWN), *deck(1.2, 10.9, 3.0, 1.2, "#8a7a6e", BROWN), slab(1.0, 11.0, -1.3, 0, 8.75, 8.9, "#5a4a44"), *(dict(rect_m=[a, a + 1.9, -.5, 3.0], from_m=10.3, to_m=11.5, color=g4, top="#4f3f3b", shape="gable") for a in (2.4, 6.4)), dict(rect_m=[2.6, 4.2, -3.4, -1.8], from_m=0, to_m=1.8, color="#4a7a35", shape="sphere"),
         *(slab(a, a + .6, -8.3, -7.7, 0, 1.8, "#d5d0c2") for a in (-1.5, 4.5)), *fence(-8, RUST, t0=-.9, t1=4.5), *foliage([(5.2, 13, 0, 2.6)], d=-6.5, size=.6, colors=green)], flats=[(5.7, 12.9, 9.5, 13.6, 8.8)])
    y6, c6 = "#c9ba85", "#b59a86"
    box("247163561", "6", "an ochre-yellow cube wrapped on two sides by a terrace on square taupe pillars, a long balcony with round-bellied bars on top of it, benches in its shade; small windows under a hipped roof.", y6, (0, 9.5, 2.4, 10.3), 8.7, 10.2, "#4f403b",
        [(2.2, 1.6, 5.3, 6.5), (6.4, 1.6, 4.9, 7.0), (2.4, 1.0, 7.4, 7.9), (6.4, .8, 7.4, 7.9), (2.2, 1.8, 2.4, 3.8), (6.2, 1.4, 1.6, 3.8)],
        [slab(0, 12.8, 0, 2.5, 0, 1.35, c6), slab(9.5, 12.8, 2.4, 7.0, 0, 1.35, c6), slab(-.2, 13.0, -.2, 2.5, 4.3, 4.65, c6), slab(9.4, 13.0, 2.4, 7.2, 4.3, 4.65, c6), slab(4.95, 12.75, -.04, 0, 1.35, 4.3, "#6f6552"), slab(4.95, 12.75, -.07, 0, 0, 1.35, c6), *wins((6.4, 1.4, 1.5, 3.8), (9.2, 1.8, 1.5, 3.8), d=-.04), *columns((5.2, 7.7, 10.2, 12.6), -.12, 1.35, 4.3, c6, .22), *columns((.3, 2.6), .3, 1.35, 4.3, c6, .22),
         *rail(-.1, 12.9, -.1, 4.65, .95, BLACK), slab(12.85, 12.9, -.1, 7.1, 5.55, 5.6, BLACK), *wins((2.6, 2.0, .3, 1.1)), *(dict(rect_m=[a, a + 2.0, -6.2, -4.2], from_m=0, to_m=3.6, color="#35602d", shape="cone") for a in (-5, -3)), *fence(-6, BROWN, t0=-2, t1=13)], plinth=.9)
    w8 = "#d6d4cd"
    box("247163570", "8", "a white cube behind a huge spruce, a loggia cut into its corner on the street with a slatted timber balcony, a bench below; garden full of red barberry.", w8, (0, 10.2, 1.2, 11.6), 8.7, 10.8, "#4a4240", [(2.0, 1.5, 5.4, 6.8), (2.0, 1.5, 2.4, 3.8)],
        [slab(5.1, 10.1, -.04, 0, 4.6, 7.4, "#b5b1a8"), slab(5.1, 10.1, -.04, 0, 1.2, 4.1, "#a8a49b"), *wins((7.4, 2.0, 4.8, 6.9), (7.4, 2.0, 1.5, 3.6), d=-.04), *deck(5.0, 10.2, 4.5, 1.1, "#c5c1b8", dark, planks=True), *spruce(1.8, -4.2, 13, 3.4), *foliage([(5, 11, 0, 1.8)], d=-4, size=.55, colors=("#6b3238", "#7a4a3a", "#5a7a35")), *fence(-6, BLACK)], flats=[(2.4, 10.2, 11.6, 15.5, 5.0)])
    br = "#857a68"
    box("247163564", "10", "a dark cube of grey-brown brick with bands in the bond, a flat brown roof, broad windows behind a low balcony; a timber garage at the end of a drive, clipped trees along a black fence.", br, (1.3, 11.4, 0, 13.1), 9.4, 11.0, "#54433c", [(3.4, 1.9, 5.6, 7.2), (8.8, 1.9, 5.6, 7.2), (3.4, 1.9, 2.4, 4.0), (8.8, 1.9, 2.4, 4.0)],
        [*deck(1.4, 7.0, 5.0, 1.0, "#a59d8d", BLACK), *(slab(1.3, 11.4, -.02, 0, y, y + .05, "#6d6353") for y in (1.6, 2.2, 4.3, 4.7, 5.2, 7.4, 7.9, 8.4, 8.9)), slab(-3.4, -.4, 9, 14, 0, 2.6, "#7a4a30"), *(x for a in (2, 5.2, 8.6, 11.8) for x in (dict(rect_m=[a - 1.5, a + 1.5, -5.6, -2.6], from_m=1.2, to_m=4.6, color="#4f7a35", shape="sphere"), slab(a - .1, a + .1, -4.2, -4.0, -.1, 1.5, "#5a4636"))), *fence(-6, BLACK)], flats=[(0, 1.3, 0, 3.0, 5.2)])
    b12, r12 = "#a08a76", "#8f5f54"
    box("247163573", "12", "the oddest front of the street: an open stair climbs under the overhang behind a parapet cut on the slant, pierced by two round holes; terrace with brown boards above, garage below, fields of old rose and taupe; marigolds in the garden.", b12, (0, 9.8, 2.2, 15.7), 9.2, 10.8, "#6b4f47", [(2.6, 1.6, 7.9, 8.4), (7.4, 1.4, 7.9, 8.4), (5.4, 1.5, 5.4, 7.2)],
        [slab(0, 9.8, 2.17, 2.2, 5.0, 8.9, r12), slab(3.2, 8.0, 2.14, 2.2, 5.0, 7.5, b12), *wins((5.4, 1.6, 5.2, 7.0), (2.6, 1.6, 7.9, 8.4), (7.4, 1.4, 7.9, 8.4), d=2.14), slab(-.3, 9.9, -.9, 2.3, 4.6, 4.95, b12), slab(1.6, 9.9, -.95, -.87, 4.95, 5.85, "#6b443c"), slab(9.84, 9.9, -.9, 2.2, 4.95, 5.85, "#6b443c"),
         *flight(1.2, 3.8, .3, 3.0, 2.0, "#8d8a84", 9), dict(rect_m=[2.2, 5.2, -.12, 0], from_m=0, to_m=4.6, color=b12, top=b12), *(dict(rect_m=[a, a + .7, -.22, -.1], from_m=y, to_m=y + .7, color="#3a302c", shape="sphere") for a, y in ((3.2, 3.2), (4.2, 2.8))), *wins((7.4, 2.0, 2.8, 4.2), (7.0, 2.6, .1, 1.9), frame="#5a3a32"), slab(9.2, 9.8, -.03, 0, 0, 4.6, r12),
         *foliage([(5.5, 11, 0, .5)], d=-4, size=.3, colors=("#e0a030", "#d5762a", "#5a8a35")), *fence(-6, "#8d4438", t0=-2, t1=12)], flats=[(5.0, 9.8, 0, 2.2, 4.6)], frame="#4a3a34")
    w14 = "#e3e2dd"
    box("247163574", "14", "a snow-white cube with grooved plaster, an open balcony round the whole upper floor, hung with flower boxes, a stair with bars going up at its left end; gate with a wheel in wrought iron between pale piers.", w14, (0, 9.9, 0, 10.7), 8.2, 9.6, "#33453f", [(3.4, 2.4, 5.2, 7.3), (7.4, 2.4, 5.2, 7.3), (7.4, 1.2, 2.0, 3.6), (4.6, 1.2, 2.0, 3.6)],
        [*deck(-1.6, 10.6, 4.8, 1.3, w14, BLACK), *(slab(4, 9.9, -.02, 0, y, y + .04, "#c5c4be") for y in (1.4, 2.0, 2.6, 3.2, 3.8, 4.4)), *foliage([(0, 10, 5.2, 5.8)], d=-1.4, size=.2, colors=("#c9483a", "#5a8a35", "#d9787a")), *flight(-3.4, -.6, .2, 2.4, 0, "#a5a29a", 9), *rail(-3.4, -.6, -1.1, 2.4, .9, BLACK), *foliage([(2.6, 5.8, .6, 3.4)], d=-2.6, size=.6, colors=green),
         *(slab(a - .25, a + .25, -6.25, -5.75, 0, 1.7, "#c9c5ba") for a in (-4, -.6, 2.2, 5.6, 9)), *fence(-6, BLACK, t0=-4, t1=9, base="#c9c5ba")], over=.9)
    g16 = "#a09184"
    box("247163566", "16", "a grey-brown cube on a base of rough fieldstone, broad windows framed in white and brown, a board-fronted balcony along the whole upper floor; stepping stones of hedge behind a dark fence.", g16, (0, 9.4, 0, 12.0), 8.4, 10.1, "#5d4b45", [(2.6, 2.6, 5.5, 7.0), (7.0, 2.6, 5.5, 7.0), (2.4, 2.6, 2.6, 4.0), (7.4, 2.8, 2.6, 4.0), (5.0, .9, 2.0, 4.1)],
        [*(slab(t - w / 2 - .15, t + w / 2 + .15, -.025, 0, a - .15, b + .15, "#8d5a4c") for t, w, a, b in ((2.6, 2.6, 5.5, 7.0), (7.0, 2.6, 5.5, 7.0), (2.4, 2.6, 2.6, 4.0), (7.4, 2.8, 2.6, 4.0))), *deck(-.1, 9.5, 4.9, 1.1, "#8d7f73", "#5a4038", planks=True), *wins((4.4, 1.0, .4, 1.5), (7.6, 1.6, .5, 1.3)), *steps(2.4, 3.8, 1.8, 6, "#8f8a80"), *fence(-6, BROWN, base="#a59f92")], plinth=1.8, plinth_color="#857d70")
    c18 = "#d8cfb8"
    box("247163572", "18", "a cream cube with two balconies in dark bars, the lower one running on into a stair down to the left over a brick garage; narrow windows in the attic, a pergola in the yard, thujas up the drive.", c18, (0, 10.7, 0, 9.2), 9.5, 10.9, "#5a4640", [(3.2, 1.8, 5.6, 7.6), (7.0, 1.8, 5.6, 7.6), (3.2, 1.9, 2.6, 4.6), (7.0, 1.9, 2.6, 4.6), (3.2, 1.0, 8.4, 8.9), (7.0, 1.0, 8.4, 8.9)],
        [*deck(1.0, 9.0, 5.4, 1.2, "#b5a994", BROWN), *deck(1.0, 9.0, 2.4, 1.2, "#b5a994", BROWN), *flight(-2.0, 1.0, .1, 2.4, 0, "#8d6a58", 9), slab(4.0, 7.2, -.05, 0, 0, 2.0, "#6b4034"), *thujas([11.8, 13.0, 14.2], 1, 3.2), *thujas([10.4, 11.6], -3, 2.6), *fence(-6, RUST, base="#b5aea0")], flats=[(3.9, 10.7, 9.2, 14.5, 5.3)], plinth=2.1, plinth_color="#8a6252")
    y20 = "#dcc98f"
    box("247163565", "20", "a pale yellow cube with a low wing across its whole front, a terrace with thin bars on it, lattice panes in the windows, stairs rising to the door in the middle; a sandstone wall with black pointed bars, a timber garage in the yard.", y20, (0, 8.8, 1.6, 12.0), 8.4, 9.9, "#5d473e", [(2.6, 2.0, 5.2, 6.8), (6.6, 2.0, 5.2, 6.8)],
        [*wins((2.4, 1.9, 2.3, 3.7), (6.9, 1.9, 2.3, 3.7), (4.6, 1.0, 1.4, 3.6)), slab(-.2, 9.0, -.3, 1.7, 4.2, 4.4, "#b58a6a"), *rail(-.1, 8.9, -.2, 4.4, .95, "#6d6660", ends=1.7), *steps(3.4, 5.2, 1.3, 5, "#a5a098"), slab(10.0, 13.6, 2, 6, 0, 2.4, "#8a5a3a"), dict(rect_m=[9.7, 13.9, 1.7, 6.3], from_m=2.4, to_m=3.9, color="#8a5a3a", top="#6b5a50", shape="gable"), *piered(-6, -3, 13, color="#b59f7d")], flats=[(0, 8.8, 0, 1.6, 4.2)])
    w22 = "#dedcd3"
    box("247163571", "22", "an old cube made over as a modern house: a broad graphite roof falling to the left on thin boarded eaves, glass balconies upstairs and down, a glazed corner; a wall of stones in wire baskets.", w22, (0, 11.4, 0, 10.4), 8.4, 10.1, "#3f4246", [(5.0, 1.5, 5.0, 6.6), (8.6, 1.5, 5.0, 7.0), (5.2, 1.2, 7.4, 8.0), (8.0, 1.6, 1.8, 3.8), (3.2, 3.0, 1.2, 3.6)],
        [*deck(6.4, 11.4, 4.7, 1.2, "#55585c", BLACK), *deck(5.4, 11.4, 1.5, 1.2, "#55585c", BLACK), slab(1.0, 5.2, -.7, 0, 3.7, 3.9, "#3f4246"), *columns((1.2, 5.0), -.6, 0, 3.7, "#3f4246", .08), *(slab(3 + .9 * k, 3.86 + .9 * k, -4.6, -4.0, 0, 1.5, c) for k, c in enumerate(("#a5a29a", "#8f8b80", "#b5b0a4", "#9a958a") * 2)), *pickets(-3, 2.6, -6, "#4a4038", 1.8, .25), *piered(-6, 11, 16, color="#b59f7d")], frame="#3a3d42", kind="gable", over=.9, way_of="perpendicular")
    g24 = "#7fa278"
    box("247163568", "24", "a bright green cube whose upper floor sits behind a wide gallery with round-bellied bars and flowers, a stone pier and a low boarded porch; the fence is a set of sunbursts in iron on piers of fieldstone.", g24, (0, 9.2, 0, 13.6), 9.1, 10.8, "#4f423e", [(2.6, 1.3, 2.9, 4.4), (6.6, 1.5, 2.9, 4.4), (2.6, 1.3, .8, 1.9), (3.2, 2.0, 5.8, 7.7), (6.8, 2.0, 5.8, 7.7)],
        [*deck(-.6, 10.0, 5.5, 1.6, "#5a7a55", "#3f5a4a"), *columns((.0, 9.6), -1.4, 0, 8.9, "#5a7a55", .1), slab(-.8, 10.2, -1.9, 0, 8.9, 9.1, "#4f423e"), slab(8.2, 9.4, -1.4, 0, 0, 5.4, "#8d857a"), *(slab(a - .35, a + .35, -6.3, -5.7, 0, 1.8, "#8d857a") for a in (-2, 2, 6, 10)),
         *(x for a in (0, 4, 8) for k in range(7) for x in [dict(rect_m=[a - 1.5 + .5 * k - .04, a - 1.5 + .5 * k + .04, -6.04, -5.96], from_m=.2, to_m=round(1.6 - .09 * abs(k - 3) ** 2 * .9, 2), color="#4a4f55", top="#4a4f55")])], flats=[(9.2, 10.9, 0, 9.4, 3.4)], plinth=.8, plinth_color="#6b8a64")
    c26, b26 = "#cbbd9f", "#9c5a44"
    box("247163563", "26", "a house with pretensions: two storeys of balconies between square stone-clad pillars, brick-red panels in the wall, a pleated brown awning over the drive beside it; a brown fence on a wall.", c26, (0, 8.6, 1.3, 9.7), 8.3, 10.2, "#4a3e3a", [(2.4, 1.4, 5.0, 7.2), (6.4, 1.6, 5.4, 7.0), (2.4, 1.4, 2.0, 4.1), (6.4, 1.2, 1.9, 4.1)],
        [slab(3.6, 5.2, 1.26, 1.3, 1.6, 8.0, b26), *deck(.0, 8.6, 4.8, 1.8, "#8d8072", BROWN, d=1.3), *deck(.0, 8.6, 1.7, 1.8, "#8d8072", BROWN, d=1.3), slab(0, 8.6, -.5, 1.3, 0, 1.55, "#5a4a42"), *columns((.3, 3.0, 5.6, 8.3), -.2, 1.7, 8.1, "#a5957d", .25), slab(-.4, 9.0, -.8, 1.4, 8.1, 8.35, "#4a3e3a"),
         *(slab(9.0 + .9 * k, 9.9 + .9 * k, 1, 9, 4.9 - .25 * k, 5.1 - .25 * k, "#5a3f36") for k in range(4)), *columns((12.4,), 1.2, 0, 4.0, "#5a3f36", .08), *fence(-6, "#6b5a50", base="#a59f92")], flats=[(0, 8.4, 9.7, 15.2, 7.8)])
    b28 = "#8f7d6a"
    box("247163575", "28", "a brown cube of sand-lime brick, vines climbing over both its balconies, a broad stair up to the door with a garage under it; dark gates, a lamp.", b28, (0, 8.5, 0, 13.7), 8.6, 9.8, "#5a463e", [(2.4, 1.8, 5.4, 7.0), (6.2, 1.8, 5.2, 7.2), (2.4, 1.8, 2.5, 4.0), (5.4, 1.0, 2.0, 4.1), (2.4, 1.2, 7.6, 8.1), (6.2, 1.4, 7.6, 8.1)],
        [*deck(1.2, 8.6, 4.7, 1.2, "#857464", BROWN), *flight(.6, 4.4, .2, 2.0, -.1, "#7d6f62", 9), slab(5.2, 8.0, -.05, 0, 0, 1.75, "#6b3a30"), *foliage([(5.2, 9.2, 2.0, 6.0), (1, 5, 4.8, 5.6)], d=-1.3, size=.45, colors=("#8a8a3a", "#a5763a", "#6f8f35")), *fence(-6, BLACK)], plinth=1.6, plinth_color="#7d6d5c")
    box("247163576", "30", "a tall pale house almost lost behind an old walnut; windows on one side only show, a red car waits under a low roof at the left.", "#d5d0c0", (0, 9.2, 0, 13.7), 9.4, 11.0, "#4f4541", [(2.4, 1.6, 5.8, 7.3), (6.8, 1.6, 5.8, 7.3), (2.4, 1.6, 2.6, 4.1), (6.8, 1.6, 2.6, 4.1)],
        [slab(3.9, 4.3, -3.0, -2.6, -.1, 3.2, "#6b5a4a"), *foliage([(0, 8.4, 2.6, 9.0)], d=-3.0, size=1.1, colors=("#8a9a3a", "#a5a040", "#6f8f35", "#b5a53a")), slab(-5, -.6, 1, 6, 2.3, 2.5, "#8d4a38"), *columns((-4.8, -.8), 1.1, 0, 2.3, "#6b4434", .07), *fence(-6, BLACK, base="#a5a095")])
    box("247163562", "32", "a dark beige cube on the bend, hidden up to the upper sills by a wild hedge over a brown board fence; a broad chimney with an iron cap.", "#a08f74", (0, 7.8, 0, 9.0), 8.6, 9.9, "#5a463e", [(2.0, 1.4, 5.4, 6.8), (5.8, 1.4, 5.4, 6.8), (2.0, 1.4, 2.4, 3.8), (5.8, 1.4, 2.4, 3.8)],
        [*foliage([(-4, 12, .4, 2.9)], d=-9.0, size=.7, colors=("#4f7a35", "#5a8a3a", "#456b2a")), *pickets(-5, 13, -10, "#5a3f34", 1.6, .22)])
    w34 = "#dddad0"
    box("247163788", "34", "a white cube under a thin flat roof, beside it a timber roof over a terrace on the garage; a hedge taller than a person behind dark boards.", w34, (0, 8.6, 0, 9.3), 8.9, 9.9, "#4a4643", [(2.6, 1.4, 5.5, 6.9), (6.0, 1.4, 5.5, 6.9), (2.6, 1.4, 2.4, 3.8), (6.0, 1.4, 2.4, 3.8)],
        [*(slab(a, b, c, d, 4.3, 5.2, "#6b4434") for a, b, c, d in ((8.7, 12.9, 0, .08), (12.82, 12.9, 0, 9.2))), slab(8.5, 13.3, -.4, 9.5, 6.9, 7.1, "#6b4434"), *columns((12.7,), .2, 4.3, 6.9, "#6b4434", .08), *columns((12.7,), 8.8, 4.3, 6.9, "#6b4434", .08), slab(-3, 14, -6.0, -5.0, 0, 2.4, "#4a7a35", "#5a8a3a"), *pickets(-4, 15, -6.4, "#5a3f34", 1.5, .22)], flats=[(8.6, 12.9, 0, 9.3, 4.2)], frame="#7a4a34", kind="gable")
    box("247163787", "36", "a white house with a ground floor of mottled brown brick pushed forward, a terrace with broad dark boards on it, a timber loggia at the side; a gate swelling in a double curve.", "#e2e0da", (0, 8.3, 2.5, 9.2), 9.0, 10.4, "#7a4a3c", [(2.4, 1.8, 5.2, 7.2), (6.2, 1.4, 5.6, 7.0)],
        [*(slab(0, 8.3, -.02, 0, .6 + .4 * k, .63 + .4 * k, "#8d6a52") for k in range(9)), *wins((2.6, 1.4, 2.3, 3.6), (6.0, 1.1, .8, 3.0), frame="#5a3a2e"), *deck(-.1, 8.4, 4.6, .15, "#5a3f36", "#4a342c", planks=True), slab(0, 8.3, -.02, 2.5, .0, 4.5, "#a5805f"), *(slab(a, b, c, d, 4.6, 5.5, "#4a342c") for a, b, c, d in ((-.1, -.02, 0, 2.5), (8.32, 8.4, 0, 2.5))), slab(-3.8, 0, 1.5, 6, 2.4, 2.6, "#4a342c"), *columns((-3.7,), 1.6, 0, 2.4, "#4a342c", .08), *fence(-5, "#6b3a30", high=1.6, gap=.14)],
        flats=[(0, 8.3, 0, 2.5, 4.5)], kind="gable")
    g38 = "#b5cc9a"
    box("247163783", "38", "a pistachio cube with a stair along its front to a balcony on posts, a door above another; bushes up to the sills, iron gates with rays.", g38, (1.5, 9.7, 0, 12.8), 8.8, 10.2, "#5a4a44", [(3.6, 1.3, 5.6, 7.0), (7.4, 1.0, 4.9, 7.0), (3.6, 1.3, 2.6, 4.0), (7.4, 1.0, 1.9, 4.0)],
        [*deck(5.6, 9.7, 4.8, 1.2, "#c5cfb5", "#7a8a70"), *deck(5.6, 9.7, 1.8, 1.2, "#c5cfb5", "#7a8a70"), *flight(2.6, 5.6, .1, 1.8, 0, "#8d6a58", 9), *foliage([(-1, 4, 0, 3.6), (9, 12, 0, 2.0)], d=-3, size=.7, colors=green), *fence(-6, RUST, t0=-3, t1=12)], flats=[(0, 1.5, 6.5, 12.8, 5.6)], kind="gable")
    w40 = "#dddbd2"
    box("247163784", "40", "a white cube with an open front: two deep balconies in dark bars one above the other, a pleated ochre awning let down over the upper one, grooved side walls; a gate of iron circles and waves, clipped yews.", w40, (0, 7.9, 1.6, 12.0), 8.7, 10.0, "#7a4438", [(2.4, 2.4, 5.2, 7.0), (5.8, 2.0, 5.2, 7.0), (2.4, 2.4, 2.4, 4.2), (5.8, 2.0, 2.4, 4.2)],
        [*deck(0, 7.9, 4.9, 1.6, "#c5c0b5", BROWN, d=1.6), *deck(0, 7.9, 2.1, 1.6, "#c5c0b5", BROWN, d=1.6), *(slab(a, a + .22, 0, 1.6, 0, 8.6, w40) for a in (0, 7.68)), slab(0, 7.9, -.3, 1.6, 8.5, 8.75, "#7a4438"), *(slab(.3 + .74 * k, 1.0 + .74 * k, -.15, 1.6, 7.75, 7.95, c) for k, c in enumerate(("#c9a04a", "#b58c3c") * 5)), *foliage([(-5, 0, 0, 1.5), (1, 6, 0, 1.2)], d=-4, size=.5, colors=green), *fence(-5.6, "#6b3a30", high=1.5, gap=.16)], flats=[(0, 7.9, 12.0, 15.3, 7.5)], frame="#7a5a3c", plinth=1.6, plinth_color="#8a6252", kind="gable")
    c42 = "#c9bda6"
    box("247163786", "42", "a fawn cube with loggias at its right side behind a wide spreading spruce, a white tent for the car on the drive, a blue spruce; a brown fence.", c42, (0, 9.3, 0, 10.6), 8.9, 10.2, "#8d5040", [(2.4, 1.8, 5.6, 7.1), (2.4, 1.8, 2.6, 4.1), (2.4, .9, 7.8, 8.3), (6.8, .9, 7.8, 8.3)],
        [slab(4.8, 9.1, -.04, 0, 4.9, 7.4, "#a8977c"), slab(4.8, 9.1, -.04, 0, 1.9, 4.4, "#a8977c"), *wins((7.0, 2.4, 5.1, 7.0), (7.0, 2.4, 2.1, 4.0), d=-.04), *deck(4.7, 9.2, 4.9, 1.0, "#d5ccba", "#b5a890"), *deck(4.7, 9.2, 1.9, 1.0, "#d5ccba", "#b5a890"), *spruce(1.0, -4.4, 7.5, 3.4), *spruce(10.5, -4, 4, 2.0, "#5a7a80", "#7a989c"), slab(-5, -1.2, -.5, 5, 0, 2.2, "#e2e4e6"), dict(rect_m=[-5.2, -1.0, -.7, 5.2], from_m=2.2, to_m=3.3, color="#e2e4e6", top="#eceeef", shape="gable"), *fence(-6, "#7a4a38", t0=-1, t1=13)], flats=[(0, 9.3, 10.6, 13.2, 7.5)], kind="gable")
    w44 = "#dcd8cf"
    box("247163785", "44", "a narrow white house with a lower wing, its shutter always down over the upper window, flat bands of grooved plaster; a gate of slanting brown boards, a hedge of young thujas.", w44, (3.1, 10.9, 3.0, 11.0), 8.6, 9.8, "#4f3f3a", [(4.8, 2.2, 5.3, 6.9)],
        [slab(3.9, 8.5, -.05, 0, 0, 0.01, w44), slab(6.5, 12.2, -.02, 0, 2.6, 2.7, "#bdb9ae"), *wins((9.3, 2.0, 2.0, 3.5)), slab(8.2, 10.4, -.04, 0, 5.4, 7.0, "#4a4d52"), *wins((9.3, 1.0, 7.5, 8.0)), *(slab(6.5, 12.2, -.02, 0, y, y + .03, "#bdb9ae") for y in (1.0, 1.4, 1.8, 3.8, 4.2)), *thujas([13.4, 14.4, 15.4, 16.4, 17.4], -1.5, 3.0), *pickets(2, 9, -6, "#8a5238", 1.5, .18)], flats=[(0, 3.1, 4.8, 11.5, 7.2)], kind="gable")
    return tidy(out)


def dates():
    return _dates(DATES)
