"""Ulica Borki, the spine of the old village of that name: a log cottage, one in white siding, and the villas grown up between them. Read off Street View of October 2023 and August 2024."""
from market import dates as _dates
from market import foliage, writers
from plain import kit, spruce
from slowackiego import BLACK, BROWN, RUST, yard
from swierkowa import thujas, tidy

VIEW = {"name": "Google Street View, ulica Borki, October 2023 and August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
_C = (1968, 1990, "cube house")
DATES = {"440237082": (1890, 1939, "log cottage with a boarded gable, a form of before the war; its age is an estimate"), "247018812": (1900, 1939, "cottage with its gable to the street under a newer siding; its age is an estimate"),
         "247018813": (1920, 1965, "low house with a long slope on one side"), "247018648": _C, "247162226": (1960, 1985, "house with a flat wing and a terrace"), "247162209": (1975, 1995, "house with a garage in its basement"), "247162198": (1980, 2000, "gabled villa"),
         "247162233": (1965, 1990, "house with a gabled bay"), "247162217": (2005, 2022, "small new house"), "247162230": (1950, 1980, "small gabled house"), "247162228": _C, "247159123": _C, "247162218": (1950, 1980, "long low house"), "247162229": (1965, 1985, "house with a gabled upper room"),
         "247162237": (1985, 2000, "villa with an arched porch"), "247162214": _C}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2023 and 2024")
    low, box, fence, piered, slab, quoins = yard(town, "Borki")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    green = ("#5a8a35", "#6f9a42", "#4f7a2f")
    log, seam, board = "#5c3f30", "#44302a", "#7b6f62"
    low("440237082", "24", "Chałupa z bali", "a cottage of red-brown squared logs silvered by the weather, its gable to the street filled with upright grey boards, one white-framed window under it, a roof of old grey sheets with a crooked chimney; the new houses stand round it like grown-up children.", log, "#8f897e", [(5.6, 1.0)], eave=3.0, high=1.4, sill=1.0, plinth=.3, plinth_color="#8a8880",
        parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.0, rect_m=[3.1, 8.2, 0, 7.1], overhang_m=.4), dict(kind="gable", ridge="parallel", ridge_m=5.2, rect_m=[0, 3.3, 4.2, 7.1], overhang_m=.3)], drop=("annexes",),
        blocks=[*(slab(3.1, 8.2, -.02, 0, .3 * k, .3 * k + .04, seam) for k in range(1, 10)), *(slab(a, a + .18, -.08, 0, 0, 3.0, seam) for a in (3.1, 8.02)), *(slab(3.1 + .3 * k, 3.34 + .3 * k, -.07, 0, 3.0, 3.05 + 2.75 * (1 - abs(3.22 + .3 * k - 5.65) / 2.55), board) for k in range(17)), slab(3.0, 8.3, -.12, 0, 2.95, 3.05, board), *pickets(-1, 10, -4, "#7a4a3a", 1.1, .3), *foliage([(9.4, 11, 0, 1.1)], d=-2, size=.4, colors=("#c9c24a", "#6f9a42"))])
    s5, g5 = "#d9dad4", "#1f7a55"
    low("247018812", "5", "Dom", "a wide cottage in white siding turned gable-on to the bend of the road, under a roof of bright green sheet that runs on down over a lean-to; two windows, a tiny one in the peak with the wires hung about it, a fence of brown boards.", s5, g5, [(3.8, 1.2), (7.4, 1.2)], eave=2.9, high=1.6, sill=1.0, plinth=.3,
        parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.0, rect_m=[2.1, 9.4, 0, 11.3], overhang_m=.45)], drop=("annexes",),
        blocks=[*(slab(2.1, 9.4, -.015, 0, y, y + .02, "#b5b6b0") for y in (.6, .9, 1.2, 1.5, 1.8, 2.1, 2.4, 2.7)), *wins((5.7, .6, 4.2, 4.9)), *wins((10.5, 1.3, 1.0, 2.3), frame=g5), *pickets(-1, 14, -3, "#7a4a35", 1.3, .2)])
    w7, r7 = "#e0dccd", "#a8443c"
    low("247018813", "7", "Dom", "a low white house with a red roof, its long slope reaching down on one side past a great brick chimney; three small windows, a swing in the garden, roses along the path.", w7, r7, [(5.0, 1.3), (7.6, 1.3)], eave=3.9, high=1.3, sill=1.3,
        parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.4, rect_m=[0, 5.8, 0, 15.2], overhang_m=.35), dict(kind="flat", ridge="parallel", ridge_m=4.1, eave_m=4.0, rect_m=[5.8, 9.2, 0, 10])], drop=("annexes",),
        blocks=[*wins((2.8, .8, 4.2, 4.9)), slab(7.4, 8.1, 3.4, 4.0, 4, 6.2, "#a5563f"), *foliage([(2, 10, 0, 1.3)], d=-3, size=.5, colors=("#6f8a3a", "#a54a35", "#5a8a35")), *(slab(a, a + .1, b, b + .1, 0, 2.0, "#8a4f35") for a, b in ((9.8, -4), (11.4, -4), (9.8, -3), (11.4, -3))), slab(9.7, 11.6, -3.6, -3.45, 1.95, 2.1, "#8a4f35"), *pickets(-1, 14, -9, "#8a5a45", 1.3, .2)])
    g3 = "#d6d3cc"
    box("247018648", "3", "a pale grey cube with a violet-brown basement and brown windows, little attic windows above, a balcony at its far end; a long drive in many-coloured setts with slabs on edge beside the flower beds.", g3, (0, 9.0, 1.4, 7.7), 8.0, 9.4, "#5b4a46", [(1.8, 1.6, 5.2, 6.6), (1.8, 1.6, 2.6, 4.0), (1.8, 1.0, 7.2, 7.7), (6.6, 2.0, 4.8, 6.8), (6.6, 1.8, 2.6, 4.0)],
        [slab(0, 9.0, 1.36, 1.4, 0, 1.5, "#6f5560"), *deck(4.8, 9.0, 4.6, 1.2, "#b5b0a8", BLACK, d=1.4), *foliage([(.5, 8, 0, 1.6)], d=-.4, size=.5, colors=("#5a7a55", "#6f8a6a", "#a04a3a")), *pickets(2, 11, -3, "#6b463a", 1.4, .2)], flats=[(0, 9.0, 0, 1.4, .3)], kind="gable", frame="#7a4a35", over=.3, plinth=.25)
    d9, r9 = "#b9b4a8", "#4d4a50"
    low("247162226", "9", "Dom", "a grey-beige house with a glazed parlour under a terrace roofed like a belvedere, steel bars twisted round it; behind, slate-dark roofs cross one another; a wall of thujas as high as the eaves.", d9, r9, [(1.4, 1.2), (9.0, 1.2)], eave=5.1, high=1.5, sill=1.4,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=8.6, rect_m=[0, 10.5, 2.3, 11.5], overhang_m=.5), dict(kind="flat", ridge="parallel", ridge_m=4.5, eave_m=4.4, rect_m=[2.4, 7.2, 0, 2.3])], drop=("annexes",),
        blocks=[*wins((4.8, 3.0, 1.6, 3.6)), *(slab(2.4 + .2 * k, 2.43 + .2 * k, .02, .06, 4.5, 5.5, "#8a8d90") for k in range(25)), slab(2.4, 7.2, 0, .08, 5.45, 5.52, "#8a8d90"), slab(2.0, 7.6, -.4, 3, 6.9, 7.1, r9), *(slab(a, a + .12, .05, .17, 4.5, 6.9, "#5a5a5a") for a in (2.5, 7.0)), slab(3, 6.8, 2.35, 5, 5, 6.9, d9), *thujas([8.2, 9.2, 10.2, 11.2, 12.2, 13.2], -2.4, 5.4), *fence(-4.5, RUST, t0=-2, t1=15)])
    b19, p19 = "#d9c5a8", "#94665e"
    box("247162209", "19", "a one-and-a-half storey house with a white gable flank, a sand-coloured front and a broad basement in dusty wine plaster that holds the garage; brown tiles, a wide chimney; turquoise pipe gates.", b19, (0, 7.9, 0, 12.3), 5.8, 8.7, "#7a5a4f", [(2.4, 1.8, 3.4, 5.0), (6.0, 1.4, 3.4, 5.0)],
        [slab(0, 7.9, -.04, 0, 0, 2.5, p19), slab(.8, 3.8, -.07, 0, 0, 2.2, "#5f4038"), slab(5.4, 6.4, 5.8, 6.6, 8, 9.9, "#8a5346"), *foliage([(-9, -2, 0, 3.4)], d=-3, size=1.1, colors=("#5a8a35", "#8a6a35", "#6f9a42")), *spruce(-5, 3, 10, 4.4, "#4f7a6a", "#5f8a78"), *fence(-5, "#4f9a88", t0=-3, t1=12, gap=.35)], flats=[(7.9, 11.7, 2.8, 12.3, 4.6)], kind="gable", plinth=.3, plinth_color=p19)
    c21 = "#cfae8e"
    box("247162198", "21", "an apricot villa, gable to the street, hidden behind three great spruces and a hornbeam hedge clipped to a man's height.", c21, (0, 8.9, 0, 6.6), 6.8, 9.6, "#6b4a42", [(4.4, 1.8, 5.0, 6.6), (2.4, 1.4, 1.8, 3.3), (6.6, 1.4, 1.8, 3.3)],
        [*deck(2.6, 6.2, 4.5, 1.1, "#b5a08a", BROWN, planks=True), *spruce(1.6, -4.5, 11, 4.6, "#4a6f68", "#5f857c"), *spruce(7.6, -4.8, 12.5, 4.0, "#3f6058", "#54766c"), *spruce(11.6, -4.2, 11, 3.8, "#4a6f68", "#5f857c"), slab(-4, 14, -8, -7, 0, 1.9, "#4a7535", "#588540")], kind="gable", way_of="perpendicular", over=.7)
    w23, r23 = "#e6e5e0", "#4a4548"
    low("247162233", "23", "Dom", "a white house on the corner with a gable pushed out in its middle and a ribbon of brown windows high on the bare flank; a pergola of crossed laths shelters the gate.", w23, r23, [(1.8, 1.6), (9.2, 1.6)], eave=4.4, high=1.5, sill=1.4,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=7.4, rect_m=[0, 11.1, 2.2, 11.3], overhang_m=.4), dict(kind="gable", ridge="perpendicular", ridge_m=7.2, eave_m=5.6, rect_m=[3.7, 7.3, 0, 5.0], overhang_m=.45)], drop=("annexes",),
        blocks=[*wins((5.5, 1.5, 4.0, 5.5), (5.5, 1.9, 1.3, 2.9), frame="#8a5238"), slab(13, 16.4, -5.6, -3.0, 2.3, 2.45, "#5f4034"), *(slab(a, a + .12, b, b + .12, 0, 2.3, "#5f4034") for a in (13.1, 16.2) for b in (-5.5, -3.2)), *(slab(13.2 + .3 * k, 13.24 + .3 * k, -5.5, -5.46, .9, 2.2, "#6f4a3a") for k in range(10)), *spruce(12, -1.5, 4.5, 2.6), *pickets(-4, 13, -5, "#5f4034", 1.3, .24)])
    w25, r25 = "#e4e3de", "#35383d"
    box("247162217", "25", "a small new house, white under graphite tiles, its garage with a chocolate door pushed forward beside a carport; a wall of grey render and wide dark slats along the pavement.", w25, (0, 6.8, 0, 11.1), 4.2, 6.9, r25, [(1.4, 1.2, 1.2, 2.6)],
        [slab(2.8, 6.6, -1.2, 0, 0, 3.0, w25), slab(2.5, 6.9, -1.6, .2, 3.0, 3.25, r25), slab(3.2, 6.2, -1.24, -1.2, .1, 2.5, "#5a3a2c"), slab(-3.4, 0, .6, 5.6, 2.5, 2.65, r25), *(slab(a, a + .14, .7, .84, 0, 2.5, "#4a3a34") for a in (-3.3, -.2)), slab(3, 5.2, -5.2, -5.0, 0, 1.8, "#a9a9aa"), slab(8.6, 9.4, -5.2, -5.0, 0, 1.8, "#a9a9aa"), *(slab(a, b, -5.14, -5.08, y, y + .36, "#4d4a52") for a, b in ((-3, 3), (5.2, 8.6), (9.4, 13)) for y in (.2, .65, 1.1, 1.5))], kind="gable", over=.4, plinth=.2)
    low("247162230", "27", "Dom", "a small cream house end-on to the street far back behind a sycamore and yellow bushes, one broad brown window in its gable.", "#e0dac6", "#55585c", [(2.5, 1.8)], eave=3.3, high=1.3, sill=1.1,
        parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.2, rect_m=[0, 5.0, 0, 6.8], overhang_m=.5), dict(kind="flat", ridge="parallel", ridge_m=2.4, eave_m=2.3, rect_m=[5.0, 7.6, 2.6, 6.5])], drop=("annexes",), blocks=[*foliage([(-3, 10, 0, 2.2)], d=-9, size=.8, colors=("#a5b53f", "#b9c24a", "#8fa53a")), *fence(-14, BLACK, t0=-3, t1=8)])
    c29, m29 = "#cbbca3", "#7a3a3e"
    box("247162228", "29", "a beige cube drawn in maroon at every edge, a white-framed balcony niche at the left, the entrance up a stair at the right over a basement of broken stone; double gates of grey bars tipped with gold.", c29, (0, 9.6, 1.3, 9.6), 8.7, 10.1, m29, [(2.4, 2.2, 5.6, 7.4), (6.8, 1.8, 5.8, 7.2), (2.6, 2.0, 2.9, 4.5), (6.8, 1.8, 2.9, 4.5)],
        [slab(0, 4.5, 0, 1.4, 1.9, 5.1, c29), slab(-.2, 5.0, -.4, 1.4, 5.0, 5.2, "#b5a58e"), *wins((2.4, 2.0, 2.9, 4.5)), *(slab(-.1 + .2 * k, -.07 + .2 * k, -.36, -.32, 5.2, 6.1, m29) for k in range(25)), slab(-.1, 4.9, -.38, -.31, 6.05, 6.12, m29), slab(0, 4.5, -.04, 0, 0, 1.9, "#93877a"), slab(1.2, 3.2, -.08, 0, 0, 1.7, "#6b2f32"),
         *(slab(5.2 + .32 * k, 5.5 + .32 * k, .2, 1.3, 0, .2 + .17 * k, "#93877a") for k in range(10)), *foliage([(-1.4, .2, 0, 3.0)], d=-1, size=.6, colors=green), *fence(-6, "#5a5a5e", t0=-4, t1=12, high=1.6, gap=.16)], flats=[(0, 4.5, 0, 1.3, 1.9), (4.5, 9.6, 0, 1.3, .3)], kind="gable", over=.35, plinth=.25)
    b6, q6 = "#cdc0ac", "#8d6a50"
    box("247159123", "6", "a beige cube with a brown field behind its lower windows and an ochre band, steps slanting up to a door in the middle, a second floor set back behind its terrace; a spruce taller than the house stands right before the door.", b6, (0, 9.3, 1.8, 13.3), 8.7, 10.1, "#5b4640", [(2.6, 1.8, 5.8, 7.2), (6.8, 2.0, 5.2, 7.2)],
        [slab(0, 9.3, -.02, 0, 4.3, 4.6, "#b5844a"), slab(.1, 5.0, -.04, 0, 1.6, 4.2, q6), *wins((2.5, 1.9, 2.3, 3.9), (7.2, 1.9, 2.3, 3.9), d=-.04), *(slab(0 + .2 * k, .03 + .2 * k, .04, .08, 4.9, 5.8, "#7a6a5c") for k in range(47)), slab(0, 9.3, .02, .1, 5.75, 5.82, "#7a6a5c"), *(slab(2.0 + .3 * k, 2.3 + .3 * k, -1.2, -.05, 0, .16 + .16 * k, "#a59c8e") for k in range(10)), *spruce(5.6, -3.2, 14, 5.0, "#3a5a55", "#4c6f69"), *fence(-5.5, RUST, t0=-9, t1=15, base="#a5a098")],
        flats=[(0, 9.3, 0, 1.8, 4.8)], kind="hip", over=.35, plinth=1.4, plinth_color="#b5aa9a")
    low("247162218", "10", "Dom", "a long low house under ink-blue tiles (over its far half shining raw sheet, left out here); hops and hedges before it have left only the roofs to look at, behind a fence of weathered silver pickets that dips at the gate.", "#d5cfc0", "#39414f", [(2.4, 1.4), (5.6, 1.4), (10.6, 1.4), (13.4, 1.4)], eave=3.2, high=1.3, sill=1.1,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=7.1, rect_m=[0, 15.7, 0, 9.7], overhang_m=.4)], drop=("annexes",),
        blocks=[slab(7.2, 7.9, 3.4, 4.0, 5.4, 8.0, "#8a7a6a"), slab(0.5, 15.5, -2.4, -1.3, 0, 1.9, "#55803a", "#648f45"), *(slab(-9 + .2 * k, -8.88 + .2 * k, -4.6, -4.5, 0, 1.35 - .3 * max(0, 1 - abs(k - 48) / 14), "#a3a6aa") for k in range(120))])
    c12, r12 = "#e5e1d6", "#b23a3f"
    low("247162229", "12", "Dom", "a cream house under a raspberry-red roof: at the left a parlour with one great window beneath a flat edge, over it a gabled upper room with its own little red roof, at the right the long slope; thujas and a wire fence.", c12, r12, [(8.4, 1.3)], eave=4.8, high=1.5, sill=1.6,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=8.2, rect_m=[0, 10.4, 0, 9.1], overhang_m=.35)], drop=("annexes",),
        blocks=[slab(0, 6.4, -1.3, 0, 0, 4.4, c12), slab(-.3, 6.7, -1.6, .3, 4.4, 4.65, "#8a7a6a"), *wins((2.4, 3.2, 1.6, 3.8), d=-1.3), slab(2.6, 6.8, .1, 4, 4.8, 6.8, c12), dict(rect_m=[2.1, 7.3, -.4, 4.4], from_m=6.8, to_m=8.2, color=c12, top=r12, shape="gable"), *wins((4.7, 2.0, 5.2, 6.6), d=.1), slab(8.6, 9.2, 5, 5.6, 7, 9.0, "#6b4038"), *thujas([1.6, 3.0, 4.4, 5.8], -3.0, 3.6), *fence(-4.5, "#7d8a80", t0=-4, t1=5)])
    c18, r18 = "#dccab4", "#6b4a3c"
    box("247162237", "18", "a cream villa with a great brown roof like a hood; in its middle a round brick-rimmed arch over the door and above it a balcony under its own lid on dark timber posts; a clipped rank of thujas like a comb along the black fence.", c18, (0, 10.2, 2.1, 11.4), 4.8, 8.6, r18, [(1.8, 1.6, 1.6, 3.2), (8.4, 1.6, 1.6, 3.2)],
        [slab(3.5, 4.0, 0, 2.2, 0, 4.3, c18), slab(6.6, 7.0, 0, 2.2, 0, 4.3, c18), slab(3.5, 7.0, 0, 2.2, 3.9, 4.4, c18), *(slab(4.0 + .13 * k, 4.13 + .13 * k, -.03, .3, 2.5 + 1.1 * max(0, 1 - ((k - 9.5) / 10) ** 2) ** .5, 2.85 + 1.1 * max(0, 1 - ((k - 9.5) / 10) ** 2) ** .5, "#a5563f") for k in range(20)), slab(4.7, 5.8, 2.04, 2.1, .4, 2.8, "#5f3a2c"), slab(3.3, 7.2, 2.1, 5, 4.4, 7.2, c18), *wins((5.2, 1.6, 4.8, 6.8), d=2.1), slab(2.7, 7.8, -.4, 5.6, 7.2, 7.45, r18),
         *(slab(a, a + .16, 0, .16, 4.4, 7.2, "#4a3328") for a in (3.5, 6.84)), *(slab(3.6 + .2 * k, 3.63 + .2 * k, .04, .08, 4.4, 5.4, BLACK) for k in range(17)), slab(3.5, 7.0, .02, .1, 5.35, 5.42, BLACK), *thujas([-1, .6, 3.0, 7.6, 9.2, 10.8, 12.4, 14], -4.5, 4.2), *fence(-6.5, BLACK, t0=-2, t1=15, base="#9a5a4a", high=1.5)], flats=[(3.5, 7.0, 0, 2.1, .4)], kind="gable", over=.6, plinth=.35)
    c26 = "#e3dfd4"
    box("247162214", "26", "a white cube edged with maroon gutters, a balcony along its left half over a pale parlour, small windows climbing the flank; two old apple trees lean over the wire fence.", c26, (0, 9.3, 1.4, 10.3), 8.5, 9.7, "#6b3f3c", [(1.7, 1.6, 5.4, 7.0), (4.5, 1.2, 4.9, 7.0), (7.6, 1.9, 5.5, 7.0), (1.7, 1.6, 2.3, 3.8), (7.6, 1.9, 2.3, 3.8)],
        [*deck(.2, 5.6, 4.6, 1.3, "#cfcabd", "#7a3a38", d=1.4), slab(3.6, 5.4, 0, 1.4, 0, 2.4, "#d5cfc0"), slab(9.2, 9.3, 1.3, 1.4, 0, 8.5, "#7a3a38"), *foliage([(-6, 0, 1.6, 4.6)], d=-4, size=.9, colors=green), *(slab(a, a + .2, -4, -3.8, 0, 2.2, "#6b5340") for a in (-4.6, -1.8)), *fence(-6, RUST, t0=-8, t1=8)], flats=[(0, 9.3, 0, 1.4, .3)], kind="gable", over=.35, plinth=.25)
    return tidy(out)


def dates():
    return _dates(DATES)
