"""Ulica Żeglarska in Borki: cubes of the seventies among low houses in siding and one of orange timber. Read off Street View of September 2017 and August 2024."""
from market import dates as _dates
from market import foliage, writers
from plain import kit, spruce
from slowackiego import BLACK, BROWN, RUST, yard
from swierkowa import thujas, tidy

VIEW = {"name": "Google Street View, ulica Żeglarska, September 2017 and August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
_C = (1968, 1990, "cube house")
DATES = {"247156422": (1955, 1980, "low house enlarged by a terrace"), "247156442": _C, "247156449": (1955, 1975, "low house in siding"), "247156439": (1960, 1980, "low gabled house"), "247156423": _C, "247156415": _C, "247156447": _C, "247156430": (1970, 1990, "house under a broken roof"),
         "247156437": _C, "247156418": (1960, 1978, "cube house"), "247156417": _C, "247156444": (1946, 1965, "small house with gables to two sides"), "247156424": _C, "247156416": (1980, 2000, "timber house under a red roof"), "247156428": (1955, 1980, "low house behind pines")}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2017 and 2024")
    low, box, fence, piered, slab, quoins = yard(town, "Żeglarska")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    green = ("#5a8a35", "#6f9a42", "#4f7a2f")

    def columns(places, d, low_, high, color, half=.14):
        return [slab(t - half, t + half, d - half, d + half, low_, high, color) for t in places]

    s1, r1, b1 = "#cfc5b3", "#8a4a38", "#54382f"
    box("247156422", "1", "a low house in beige siding that grew a deck on its flat part: brown rails and an open pergola of beams like a ship's bridge, next to a steep rust-red sheet roof; junipers swallow the corner.", s1, (1.2, 11.1, 0, 8.7), 4.0, 7.0, r1, [(8.4, 1.8, 1.5, 3.2)],
        [slab(1.2, 6.2, -.05, 4.5, 4.0, 4.6, s1), *(slab(1.2, 6.2, -.1, -.02, y, y + .12, b1) for y in (4.8, 5.1, 5.4)), *(slab(1.12, 1.2, 0, 4.5, y, y + .12, b1) for y in (4.8, 5.1, 5.4)), *columns((1.3, 3.7, 6.1), 0, 4.0, 7.2, b1, .07), slab(1.0, 6.4, -.3, -.15, 7.1, 7.3, b1), slab(1.0, 6.4, 4.4, 4.55, 7.1, 7.3, b1), *(slab(a, a + .1, -.6, 4.8, 7.3, 7.45, b1) for a in (1.2, 2.2, 3.2, 4.2, 5.2, 6.2)),
         *foliage([(-3, 4.5, 0, 4.2)], d=-3.5, size=1.0, colors=("#4a6b3a", "#55783f", "#3f5f35")), *fence(-5.5, BROWN)], kind="gable", plinth=.4)
    g3 = "#8a7c6e"
    box("247156442", "3", "a cube in the brown-grey sprayed plaster of the seventies with white-framed windows, two loggias on rough square piers at its right and a stair climbing across the basement laid in broken stone; gladioli behind a fence of wrought scrolls.", g3, (0, 9.3, 0, 7.5), 8.8, 9.9, "#4d3f3b", [(2.6, 1.6, 5.6, 7.1), (2.6, 1.6, 2.6, 4.1)],
        [slab(4.6, 9.2, -.02, 0, 2.0, 8.2, "#c9c4ba"), *wins((6.4, 1.0, 2.1, 4.2), (6.4, 1.0, 5.1, 7.1), d=-.02), *deck(4.4, 9.8, 4.9, 1.8, "#cfcac0", "#c5c5c2"), *deck(4.4, 9.8, 1.9, 1.8, "#a59c90", "#c5c5c2"), *columns((4.7, 9.5), -1.6, 0, 4.7, g3, .24), *(slab(1.2 + .28 * k, 1.5 + .28 * k, -1.6, -.3, 0, .2 + .16 * k, "#a59c90") for k in range(11)),
         slab(0, 9.3, -.04, 0, 0, 1.7, "#9a8d80"), *foliage([(2, 10, 0, .9)], d=-3.2, size=.35, colors=("#5a8a35", "#c94a4a", "#d9c04a")), *fence(-5, "#7a5a4c", high=1.5)], kind="gable", over=.35)
    low("247156449", "5", "Dom", "a long low house in white siding under a broad brown-red sheet roof, three small windows in brown frames, the door on the flank under a little lid; a fence in red panels between black posts.", "#dedcd6", "#6b3a38", [(3.2, 1.2), (6.2, 1.0), (9.0, 1.0)], eave=3.4, high=1.4, sill=1.1,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=6.9, rect_m=[0, 10.8, 0, 9.8], overhang_m=.45)], drop=("annexes",), blocks=[*(slab(0, 10.8, -.015, 0, y, y + .02, "#b5b3ac") for y in (.6, 1.0, 1.4, 1.8, 2.2, 2.6, 3.0)), slab(-1.6, 0, 1.0, 2.6, 2.4, 2.5, "#5a6068"), slab(1.4, 4.2, -2.0, -1.0, 0, 1.2, "#5a8a35", "#6f9a42"), *pickets(-1, 12, -4.5, "#a5392f", 1.2, .18), *(slab(a - .1, a + .1, -4.6, -4.4, 0, 1.5, "#2a2a2a") for a in (-1, 1.6, 4.2, 6.8, 9.4, 12))])
    y9 = "#cfbe7f"
    low("247156439", "9", "Dom", "a yellow house on the corner of Wioślarska with a brown gable roof and one tall chimney, its orange door on the side street; clipped bushes inside a low black fence.", y9, "#5b4142", [(2.0, 1.4), (5.0, 1.4), (9.4, 1.8)], eave=4.4, high=1.4, sill=1.5, plinth=.8,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=8.4, rect_m=[0, 11.7, 1.6, 10.3], overhang_m=.5)], drop=("annexes",), blocks=[*fence(-5, BLACK, t0=-2, t1=13, base="#a5a098")])
    y11 = "#d3b673"
    box("247156423", "11", "a warm yellow cube whose upper balcony is boxed in brown glass under the same roof; a whole rank of thujas like soldiers along a black forged fence with brick piers.", y11, (0, 9.6, 0, 9.1), 8.7, 10.0, "#4a3d3a", [(2.4, 1.8, 5.6, 7.1), (2.4, 1.8, 2.4, 3.9), (6.6, 2.4, 2.4, 3.9)],
        [slab(4.0, 9.8, -1.4, 0, 4.7, 5.9, "#9a9186"), slab(4.1, 9.7, -1.35, -.02, 5.9, 7.9, "#5a4a42"), *wins(*((4.8 + 1.4 * k, 1.1, 6.0, 7.7) for k in range(4)), d=-1.35, frame="#4a3a34"), slab(3.6, 10.2, -1.9, 0, 7.9, 8.1, "#4a3d3a"), *thujas([-1 + 1.6 * k for k in range(8)], -3.6, 3.0), *fence(-5, BLACK, t0=-2, t1=13, base="#8a4a3c"), *(slab(a - .25, a + .25, -5.2, -4.7, 0, 1.6, "#8a3f35") for a in (-2, -4.6))], kind="hip", over=.5)
    y15 = "#d0c37c"
    box("247156415", "15", "a yellow house of three floors with small attic windows, long balconies with thin bars before the two upper rooms and a stair rising between them; under it a brown basement with a bench.", y15, (0, 9.5, 0, 9.3), 9.3, 10.9, "#54443f", [(2.4, 1.6, 5.4, 6.9), (6.2, 1.4, 4.9, 7.0), (2.4, 1.6, 2.4, 3.9), (6.2, 1.4, 2.0, 4.1), (2.4, 1.0, 8.0, 8.6), (6.6, 1.0, 8.0, 8.6)],
        [*deck(0, 8.6, 4.7, 1.2, "#b5a98a", BROWN), *deck(3.6, 8.6, 1.9, 1.2, "#b5a98a", BROWN), *(slab(.6 + .3 * k, .9 + .3 * k, -1.2, -.1, 0, .2 + .17 * k, "#9a9186") for k in range(10)), slab(0, 9.5, -.03, 0, 0, 1.6, "#7a5243"), slab(5, 7.4, -2.6, -2.1, .4, .5, "#5a3f33"), *fence(-6, RUST)], kind="gable", over=.35)
    g19 = "#b3b1ac"
    box("247156447", "19", "a pale grey cube, its balcony hung with a red-brown boarded front under an awning, a red door in the basement; birch and spruces in the garden.", g19, (0, 8.6, 0, 9.0), 8.3, 9.6, "#5b4a46", [(2.2, 1.6, 5.2, 6.7), (2.2, 1.6, 2.3, 3.8), (6.4, 2.0, 2.2, 3.8)],
        [*wins((6.4, 1.8, 5.0, 7.0)), *deck(4.2, 8.8, 4.6, 1.3, "#b5b0a5", "#8a3a30", planks=True), slab(4.0, 9.0, -1.6, 0, 7.4, 7.5, "#a5653f"), slab(1.0, 1.9, -.03, 0, 0, 2.0, "#8a2f2a"), *spruce(12.6, 1.5, 7, 2.4, "#2f4f35", "#3a5f3f"), dict(rect_m=[4, 6, -4.4, -2.4], from_m=0, to_m=2.0, color="#35602d", shape="sphere"), *fence(-5.5, RUST, base="#a5a098")], kind="gable")
    c21, r21 = "#c9bfa9", "#5f4f48"
    low("247156430", "21", "Dom", "a beige house that wears its broken roof like a cap pulled over the ears: a broad dormer of two windows in the lower slope, brown eaves deep over two windows, a square chimney at either end; a brown picket fence and pines.", c21, r21, [(2.8, 1.4), (6.2, 1.4)], eave=5.0, high=1.4, sill=2.1, plinth=1.0,
        parts=[dict(kind="hip", ridge="parallel", ridge_m=9.2, rect_m=[-1.0, 9.4, 0, 10.9], overhang_m=.7)], drop=("annexes",), blocks=[*loft(1.6, 7.0, 5.6, 7.6, c21, r21, [(2.9, 1.2, 6.0, 7.1), (5.6, 1.2, 6.0, 7.1)], d=.9, deep=3.2), slab(-.4, .4, 2.4, 3.1, 6.0, 8.6, "#8a4636"), *spruce(-5, 2, 8, 2.8), *foliage([(-2, 4, 0, 1.8)], d=-3.5, size=.6, colors=green), *fence(-6, RUST, t0=-5, t1=12, base="#a5a098")])
    p23 = "#d5d2cb"
    box("247156437", "23", "a white-grey cube drawn back behind a tall hedge, a balcony over the corner, a brick-red basement; a broad gate of red-brown boards and a long paved drive.", p23, (0, 7.4, 0, 11.8), 8.4, 9.9, "#54443f", [(2.0, 1.6, 5.2, 6.8), (5.4, 1.6, 5.2, 6.8), (2.0, 1.6, 2.3, 3.8), (5.4, 1.6, 2.3, 3.8)],
        [*deck(3.6, 7.6, 4.6, 1.2, "#cfcac0", "#5a5a5a"), slab(0, 7.4, -.04, 0, 0, 1.4, "#8a4638"), slab(-6, 6.4, -5.6, -4.6, 0, 2.8, "#4a7530", "#55823a"), *pickets(-6, 9.5, -6.4, "#8a4a38", 1.6, .2), *(slab(a - .28, a + .28, -6.7, -6.1, 0, 1.9, "#8a4638") for a in (5.4, 9.8)), slab(9.8, 13, -6.6, -6.2, 0, 1.9, "#9a4f3e")], kind="gable", plinth=1.4, plinth_color="#8a4638")
    g25 = "#b5b3ad"
    box("247156418", "25", "a bare grey cube with narrow windows in pairs and a pair of chimneys, a lid on posts over the side door; lattice fence of crossed laths along the corner.", g25, (0, 6.4, 0, 9.3), 8.6, 9.7, "#77706b", [(1.6, .8, 5.4, 6.8), (2.7, .8, 5.4, 6.8), (1.6, .9, 2.4, 3.9), (3.2, .9, 2.4, 3.9), (5.2, .9, 2.4, 3.9)],
        [slab(2.4, 3.0, 4, 4.6, 9, 10.6, "#8a5a4a"), slab(-1.4, 0, 3, 5, 3.8, 3.95, "#6b4038"), *columns((-1.3,), 3.1, 0, 3.8, "#8a8a86", .05), *pickets(-3, 12, -6, "#5f4a38", 1.4, .12), *(slab(-3, 12, -6.06, -6.0, y, y + .1, "#6f5844") for y in (.3, .7, 1.1))], kind="gable", over=.25)
    y2 = "#d8c690"
    box("247156417", "2", "a tall yellow cube standing on a wine-red basement, wine-red gutters drawn round its blank side and a great chimney; elder and spruce crowd against it.", y2, (1.0, 8.4, 0, 9.2), 8.6, 9.8, "#5f3a36", [(2.8, 1.8, 5.4, 6.9), (6.2, .9, 5.9, 7.0), (6.4, 1.8, .5, 1.3)],
        [slab(1.0, 8.4, -.04, 0, 0, 1.7, "#9a2f30"), slab(1.0, 1.12, -.1, 0, 0, 8.6, "#8a2a2c"), slab(4.6, 5.5, 3.4, 4.2, 9.0, 11.2, "#5f4038"), *foliage([(2, 7.4, .5, 5.2)], d=-2.6, size=.8, colors=("#5f8a3f", "#6f9a4a", "#4f7a35")), *spruce(-1.2, .5, 10, 2.4), *pickets(-1, 10, -5, "#9a2f30", 1.3, .2)], kind="gable", over=.35, plinth=1.7, plinth_color="#9a2f30")
    y4 = "#dccb9d"
    low("247156444", "4", "Dom", "a small cream house like a toy: two white boarded gables turned to two sides, a round black rosette in the one to the street, the brown sheet roof folded between them; a high fence of wine-red boards.", y4, "#5a4a47", [(2.1, 1.0), (7.8, 1.2)], door=5.6, door_color="#6b3a2a", eave=3.1, high=1.5, sill=1.0,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=5.7, rect_m=[0, 9.7, 0, 6.3], overhang_m=.4)], drop=("annexes",),
        blocks=[slab(.1, 4.1, -.6, 1.2, 0, 3.1, y4), *wins((2.1, 1.0, 1.0, 2.5), d=-.6), dict(rect_m=[-.2, 4.4, -.95, 3.6], from_m=3.1, to_m=5.6, color="#e2e2de", top="#5a4a47", shape="gable"), *(slab(2.1 - a, 2.1 + a, -1.0, -.94, 4.05 - b, 4.05 + b, "#26282a") for a, b in ((.42, .2), (.2, .42), (.33, .33))), *pickets(-3, 11, -5, "#7a302c", 1.8, .24)])
    g10 = "#b0aaa0"
    box("247156424", "10", "a grey house of three floors with a boarded balcony along the whole front and vine climbing its corner to the roof; thujas, a fence of brown boards between white stone piers.", g10, (2.0, 9.8, 0, 9.3), 8.7, 10.0, "#4d3f3b", [(3.4, 1.0, 7.6, 8.2), (7.6, 1.2, 7.6, 8.2), (3.6, 1.2, 5.0, 6.7), (6.0, 1.2, 4.7, 6.7), (8.4, 1.6, 5.0, 6.7), (3.6, 1.2, 2.2, 3.7), (6.0, 1.2, 2.2, 3.7), (8.4, 1.4, 2.2, 3.7)],
        [*deck(1.6, 10.0, 4.4, 1.2, "#8a7a6a", "#6b4632", planks=True), *foliage([(8.6, 11, .4, 5.4)], d=-1.4, size=.6, colors=green), *thujas([4.6, 7.4, 9.4], -3.4, 3.2), *pickets(0, 13, -5.5, "#7a4e38", 1.4, .22), *(slab(a - .28, a + .28, -5.8, -5.2, 0, 1.7, "#cfcac0") for a in (0, 4.4, 8.8, 13))], kind="gable", over=.35)
    o12, r12 = "#b5682a", "#9a2f2c"
    low("247156416", "12", "Dom", "a house of orange-stained timber with its tall gable to the street under a great red roof, the attic boarded lengthwise in darker brown, a balcony on the flank; sunflowers behind red pickets hung with white diamonds.", o12, r12, [(6.0, 1.5), (9.8, 1.3)], door=3.0, door_color="#6b3a22", eave=3.7, high=1.5, sill=1.0,
        parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.1, rect_m=[1.0, 13.0, 0, 9.0], overhang_m=.9)], drop=("annexes",),
        blocks=[*(slab(1.0, 13.0, -.02, 0, y, y + .03, "#8f4f20") for y in (.5, .8, 1.1, 1.4, 1.7, 2.0, 2.3, 2.6, 2.9, 3.2, 3.5)), *wins((7.0, 1.6, 4.3, 5.7), (7.0, .8, 6.5, 7.2), frame="#e2ded2"), slab(6, 6.7, 4, 4.6, 6, 8.9, "#6b3a30"), *foliage([(1, 7, 0, 1.9)], d=-2.8, size=.4, colors=("#5a8a35", "#e0b02f", "#6f9a42")), *pickets(0, 13.5, -5, "#a52f2c", 1.4, .2), *(slab(a, a + 1.6, -5.08, -5.02, .7, 1.1, "#dcd9d0") for a in (4.4, 6.8, 9.2, 11.4))])
    low("247156428", "14", "Dom", "a low white house with a blue-grey sheet roof hardly to be seen behind two black pines and a wild garden; before it a fence of cast concrete, balusters and waves over red painted brick.", "#e0dfda", "#7d8b9c", [(3.0, 1.2), (8.0, 1.2)], eave=3.4, high=1.4, sill=1.0,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=7.1, rect_m=[0, 11, 0, 8.2], overhang_m=.4)], drop=("annexes",),
        blocks=[slab(-9, 11, -5.1, -4.9, 0, .55, "#96423a"), slab(-9, 11, -5.08, -4.92, .55, 1.0, "#b5b3b3"), slab(-9, 11, -5.08, -4.92, 1.12, 1.35, "#a5a4a8"), *(slab(a, a + .16, -5.14, -4.86, 0, 1.6, "#8f8e96") for a in range(-9, 12, 2)), *spruce(1.5, -2.6, 8.5, 2.6, "#26422c", "#2f4f35"), *spruce(9.6, -2.4, 9.5, 3.0, "#26422c", "#2f4f35"), *foliage([(-8, 0, 0, 5.5)], d=-2.6, size=1.1, colors=green), *foliage([(3, 8, 0, 1.8)], d=-3.2, size=.6, colors=green)])
    return tidy(out)


def dates():
    return _dates(DATES)
