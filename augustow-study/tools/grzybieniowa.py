"""Ulica Grzybieniowa, a row of villas of the late eighties between Pradzynskiego street and the Augustow Canal, read off Street View of September 2024.
Four of them share one bold idea: a steep boarded gable thrust forward like a prow, its roof sweeping down sideways over stacked balconies."""
from math import cos, radians, sin

from market import dates as _dates
from market import foliage, writers
from plain import kit, spruce
from slowackiego import BLACK, BROWN, yard
from swierkowa import thujas, tidy
from uzdrowisko import along

VIEW = {"name": "Google Street View, ulica Grzybieniowa, September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
_V = (1987, 2000, "villa on a street named in 1987")
DATES = {**{w: _V for w in ("237779787", "237779759", "237779773", "237779747", "237779763", "237779724", "237779534", "237779591", "237779631", "237779572", "237779599")},
         "237779655": (1995, 2012, "brick house under clay tiles"), "237779513": (1985, 2010, "cottage with a dormer"),
         "237779695": (1950, 1985, "house with a porch and half-hipped gables"), "237779750": (1975, 1995, "timber-clad house"), "237779512": (1950, 1980, "house of cement blocks")}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2024")
    low, box, fence, piered, slab, quoins = yard(town, "Grzybieniowa")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    brick, red, wood = "#a5553f", "#b0413a", "#8a5a3c"

    def sheet(line, outline, back, front, color):
        """A thin slab whose section is drawn in the plane of the front and which runs from `back` behind it to `front` before it."""
        ts, ys = [a for a, _ in outline], [y for _, y in outline]
        return dict(shape="panel", rect_m=[min(ts), max(ts), -front, back], from_m=round(min(ys), 2), to_m=round(max(ys), 2), line_m=[[line[0], 0], [line[1], 0]], outline_m=[[round(a - line[0], 2), round(y, 2)] for a, y in outline], reach_m=[-back, front], color=color, top=color)

    def prow(way, no, seen, wall, size, peak, side, bay, eave, top, sheeting, boards, base, rail, openings, blocks=(), drop=1.45, foot=5.0, ground=None, frame=W, rails=None, dormer=None, posts=W):
        """A cube with a balcony bay at one side; over the bay a steep roof comes forward and runs down past the corner. `side` is 1 when it runs down to the right."""
        wide, deep = size; t0, t1 = bay; run = (top - foot) / drop; short = (top - eave) / drop + .25
        leg = lambda way_, long, thick=.14: [(peak, top), (peak + way_ * long, top - drop * long), (peak + way_ * long, top - drop * long - thick * 1.7), (peak, top - thick * 1.7)]
        hull = (min(peak - 8, 0), max(peak + 8, wide))
        mid = (t0 + t1) / 2; levels = (2.75, 5.55)
        box(way, no, seen, wall, (0, wide, 0, deep), eave, eave + 1.9, sheeting, openings,
            [*wins((peak, .7, eave + .35, eave + 1.15), d=-.02),
             *(x for y in levels for x in (slab(t0, t1, 0, 1.45, y - .2, y, "#c9c4ba"), *((slab(t0, t1, 0, .12, y, y + .95, rails),) if rails else (slab(t0, t1, .02, .1, y + .9, y + 1.0, rail), *(slab(t0 + .2 * k, t0 + .2 * k + .04, .04, .08, y, y + .9, rail) for k in range(int((t1 - t0) / .2))))))),
             *wins((mid, 1.9, 2.95, 4.95), (mid, 1.9, 5.75, 7.75), d=1.42, frame=frame), *((slab(x, x + .2, .02, .22, 2.75, eave if abs(x - peak) < 2 else top - drop * abs(x - peak) - .3, posts) for x in ((t1 - .22) if side > 0 else t0,))),
             slab(0, wide, -.03, 0, 0, 2.5, base), *blocks],
            flats=[(t0, t1, 0, 1.45, 2.55)], kind="gable", over=.5, frame=frame, plinth=.3)
        out[-1]["params"]["blocks"] += [sheet(hull, leg(side, run), 4.2, 1.35, sheeting), sheet(hull, leg(-side, short), 4.2, 1.35, sheeting),
             *(sheet(hull, [(a, y - .25) for a, y in leg(s_, n_, .03)], 1.4, 1.3, boards) for s_, n_ in ((side, run - .1), (-side, short - .1))),
             sheet(hull, [(peak, top - .5), (peak + side * (top - eave) / drop, eave - .1), (peak - side * (top - eave) / drop, eave - .1)], 1.5, 0, wall)]      # added last: the sides are furnished after the plain boxes
        if dormer:
            out[-1]["params"]["blocks"] += [dict(rect_m=[dormer - 1.3, dormer + 1.3, -.5, 4], from_m=eave - .05, to_m=eave + 2.0, color=wall, top=sheeting, shape="gable"), *wins((dormer, .9, eave + .25, eave + 1.0), d=-.5)]

    mint, brown = "#dfe4da", "#54423c"
    prow("237779534", "10", "the boldest house of the row: a pale cube under a small pointed dormer and beside it a steep gable, its eaves lined below with brown boards, thrust out like the bow of a ship, its roof sweeping down past the corner over two balconies on white posts; brick below, clipped balls of thuja, a red lattice fence.",
         mint, (9.2, 10.2), 6.7, 1, (5.0, 9.2), 9.1, 12.0, brown, "#7a5a48", brick, "#d9d6cc", [(2.4, 2.0, 5.9, 7.4), (2.4, 2.0, 3.2, 4.7)],
         [*foliage([(1, 3, 0, 1.8), (4.4, 5.2, 0, 1.2), (6.4, 7.2, 0, 1.2)], d=-2, size=.6, colors=("#4f7a2f", "#6f9a42")), *fence(-6, "#b04a45", t0=-4, t1=13, high=1.4, gap=.22)], foot=5.4, dormer=2.3)
    prow("237779724", "11", "the twin of number 10 in cream and red: the same little dormer, the same prow of dark boards with its roof running down over the balconies, brown window frames and a garden behind a clipped hedge.",
         "#ddd5bd", (8.8, 10.9), 6.3, 1, (4.8, 8.8), 8.6, 11.7, red, "#6b4034", "#b59a82", "#b9a88a", [(2.3, 2.0, 5.7, 7.2), (2.3, 2.0, 3.1, 4.6), (2.3, 2.4, .2, 2.2)],
         [*foliage([(-1, 5, 0, 1.6)], d=-4, size=.9, colors=("#6f9a42", "#5a8a35")), *thujas([9.6, 10.6, 11.6, 12.6], 1, 6.5), *thujas([10.2, 11.2], -2.5, 6), *fence(-6, "#b04a45", t0=-4, t1=13, high=1.4, gap=.22)], frame=BROWN, foot=5.2, dormer=2.2)
    prow("237779759", "15", "a white villa on a rose ground floor, a steep red gable over its left half with two balconies of brown boards behind flower boxes, the roof plunging to the neighbour's side; a maple and a bed of flowers in front.",
         "#eeedea", (7.9, 10.0), 1.9, -1, (0, 3.5), 8.6, 11.6, red, "#6b4a3c", "#b57563", "#a5643c", [(5.8, 1.7, 5.8, 7.2), (5.8, 1.7, 3.1, 4.5), (1.8, 1.6, .9, 2.0), (5.8, 1.6, .9, 2.0)],
         [*foliage([(.2, 3.4, 3.5, 3.9)], d=-.1, size=.2, colors=("#c43a3f", "#4f7a35")), *foliage([(-4, -1, 0, 4.2)], d=-3, size=1.2, colors=("#5a8a35", "#a5653a", "#6f9a42")), *foliage([(0, 7, 0, .7)], d=-4, size=.3, colors=("#c43a3f", "#d0a53a", "#5a8a35")), *fence(-6, BLACK, t0=3, t1=9, high=1.3)], foot=5.4, rails="#a5643c")
    prow("237779773", "14", "a cream cube gone grey beside a boarded gable with two balconies walled in rose-brown, the roof running out to the right on a timber post over the entrance; black gates, stone benches and tables shown on the lawn.",
         "#d9d0bb", (9.2, 10.0), 5.6, 1, (4.4, 8.4), 8.6, 10.9, "#9a6a52", "#c9b48a", "#b08a7a", "#9a6a5a", [(2.2, 1.6, 5.8, 7.1), (2.2, 1.6, 3.1, 4.4), (2.2, 1.6, .8, 2.0), (6.4, 1.6, .8, 2.0)],
         [*(slab(a, a + 1.5, -4, -3.2, .7, .82, "#55575a") for a in (1.5, 4.5, 7.5)), *(slab(a + .5, a + 1.0, -3.8, -3.4, 0, .7, "#55575a") for a in (1.5, 4.5, 7.5)), *fence(-6, BLACK, t0=-4, t1=10, high=1.6, base="#a9a59c")], drop=1.15, foot=5.6, rails="#9a6a5a", posts=BROWN)

    box("237779787", "16", "a bright white house under a red steep gable, sharp and plain, four windows and a garage door half lost behind vines; red pickets between red brick piers.", "#f0efec", (0, 10.2, .7, 11.3), 7.4, 11.1, "#b5504a", [(3.0, 1.4, 5.9, 7.15), (7.4, 1.4, 5.9, 7.15), (2.6, 2.4, 3.2, 4.7), (7.4, 1.4, 3.2, 4.7), (4.5, .5, 8.8, 9.5), (7.2, 1.8, .9, 2.0)],
        [slab(4.9, 10.2, .4, .7, 0, 7.4, "#f0efec"), *wins((7.4, 1.4, 5.9, 7.15), (7.4, 1.4, 3.2, 4.7), (7.2, 1.8, .9, 2.0), d=.4), slab(1.2, 4.4, .64, .7, .1, 2.4, "#a5703f"), *foliage([(5, 9.6, 0, 3.0)], d=-1.4, size=.9, colors=("#5a8a35", "#6f9a42", "#4f7a2f")), *spruce(12, 2, 5.5, 2.8, "#45666c", "#567a80"), *(x for x in piered(-6, -5, 11, color=brick, bars="#a5503f")), *pickets(-5, 11, -6, "#a5503f", 1.3, .2)],
        flats=[(0, 10.2, 0, .7, .2)], kind="gable", way_of="perpendicular", over=.8, plinth=.3)
    box("237779747", "13", "a broad white gable under a bright red roof that shelters a timber balcony on its left side and runs low on the right, with dormers let into it; brick and brown glazed doors below, a green sheet fence.", "#efeeea", (0, 9.6, 0, 10.3), 6.2, 11.6, "#bf4a3f", [(4.6, .9, 8.9, 9.8), (5.0, 1.7, 6.2, 7.4), (4.6, 1.7, 3.4, 4.8), (2.4, 1.1, .9, 2.0), (6.4, 2.6, .2, 2.2)],
        [slab(0, 9.6, -.03, 0, 0, 2.4, "#b06a4f"), *wins((2.4, 1.1, .9, 2.0), (6.4, 2.6, .2, 2.2), d=-.03, frame="#8a3a30"), slab(-2.4, 0, .4, 7, 2.6, 2.8, wood), *(slab(-2.4, -2.3, .4 + .8 * k, 1.1 + .8 * k, 2.95, 3.6, wood) for k in range(8)), *(slab(-2.4, 0, .4, .48, y, y + .16, wood) for y in (2.95, 3.25, 3.55)), *(slab(-2.3, -2.15, d, d + .15, 0, 4.3, BROWN) for d in (.5, 6.7)),
         *foliage([(-4, -.4, 0, 1.8)], d=-3, size=.9, colors=("#5a8a35", "#6f9a42")), *spruce(8.6, -4, 4.5, 3.0, "#47694f", "#557a5c"), *fence(-6, "#3f9a5a", t0=-5, t1=8, high=1.5, gap=.16)], kind="gable", way_of="perpendicular", over=1.0, plinth=.2)
    box("237779763", "12", "a white house under a dark roof with its ridge along the street: two balconies of dark boards at the left, red flowers along the lower one, a garage under the window at the right, low iron fence the colour of sand.", "#eeedea", (.5, 8.6, 1.5, 11.2), 7.9, 10.6, "#4f4642", [(2.4, 2.3, 5.6, 7.6), (2.4, 2.3, 2.9, 4.9)],
        [slab(4.5, 8.4, 0, 1.5, 0, 7.6, "#eeedea"), slab(4.3, 8.7, -.35, 1.6, 7.6, 7.85, "#4f4642"), *wins((6.5, 2.0, 4.0, 5.6)), slab(4.5, 8.4, -.03, 0, 0, 2.5, brick), slab(5.0, 7.8, -.07, -.03, .1, 2.2, "#4f3a34"), *(x for y in (2.7, 5.4) for x in (slab(.5, 4.5, .1, 1.5, y - .18, y, "#c9c4ba"), *(slab(.5, 4.5, .1, .16, y + .1 + .32 * k, y + .32 + .32 * k, "#4a3a34") for k in range(3)))),
         *foliage([(.6, 4.4, 3.5, 3.85)], d=.0, size=.2, colors=("#c43a3f", "#d0553a")), *foliage([(1, 4, 0, 1.3)], d=-2.5, size=.5, colors=("#5a8a35", "#8aa54a")), *foliage([(4, 9, 0, .5)], d=-4, size=.3, colors=("#c43a3f", "#5a8a35")), *fence(-6, "#a5907a", t0=-3, t1=10, high=1.3)], flats=[(0.5, 4.4, 0, 1.5, .2)], kind="gable", over=.5, plinth=.3)
    box("237779591", "9", "a white square house under a low brown hip, its balcony tucked in under a lid of its own at the left; apple trees, a glasshouse on the lawn, a silver fence in waves on a red kerb.", "#ebeae5", (0, 8.4, 1.5, 9.5), 7.4, 9.6, "#5b4a44", [(2.2, 1.8, 4.6, 6.6), (6.2, 1.6, 4.9, 6.3), (6.2, 1.6, 1.6, 3.0)],
        [*deck(0, 4.1, 4.1, 1.4, "#d9d5cb", wood, d=1.5), slab(-.2, 4.3, -.2, 1.6, 6.9, 7.1, "#5b4a44"), *(slab(a, a + .2, 0, .2, 0, 6.9, "#ebeae5") for a in (0, 3.9)), *foliage([(0, 5, 0, 3.4)], d=-3, size=1.0, colors=("#6f9a42", "#8aa54a", "#5a8a35")),
         *(x for k in range(5) for x in (slab(-9 + k, -8.96 + k, -4, -1.4, 0, 1.9, "#b5cfc9"),)), dict(rect_m=[-9, -5, -4, -1.4], from_m=0, to_m=1.8, color="#bcd4cd", top="#cfe0da"), dict(rect_m=[-9.1, -4.9, -4.1, -1.3], from_m=1.8, to_m=2.6, color="#bcd4cd", top="#cfe0da", shape="gable"), *fence(-6, "#c9cdd0", t0=-11, t1=11, high=1.3, base="#b5553f")],
        flats=[(0, 8.4, 0, 1.5, .2), (0, 7.4, 9.5, 13.3, 6.8)], kind="hip", over=.6, plinth=.9)
    b8, r8 = "#b0604a", "#c0603f"
    box("237779655", "8", "a rambling house of red brick under orange clay tiles, roofs of three heights folded into one another and a chimney of round stones at its left end; box hedges, stone gate piers.", b8, (0, 16.8, 2.6, 12.3), 5.2, 8.8, r8, [(2.6, 1.8, 1.1, 2.9), (7.4, 1.4, 1.1, 2.6), (15.0, 1.6, 1.1, 2.6)],
        [slab(9.0, 13.3, 0, 2.6, 0, 4.0, b8), dict(rect_m=[8.6, 13.7, -.5, 6.5], from_m=4.0, to_m=7.2, color=b8, top=r8, shape="gable"), *wins((11.1, 2.0, 1.1, 2.7), d=0), slab(-.9, .1, 6.6, 7.8, 0, 8.6, "#a59a8c"), *foliage([(0, 15, 0, .9)], d=-3, size=.45, colors=("#5a8a35", "#4f7a2f", "#6f9a42")), *(slab(a, a + .8, -6.4, -5.6, 0, 1.9, "#8f857a") for a in (2, 6.5)), *fence(-6, BLACK, t0=2.8, t1=6.5, high=1.5)],
        flats=[(0, 5.8, 2.6, 4.3, .2), (13.3, 16.8, 2.2, 2.6, .2), (0, 5.7, 12.3, 16.9, 3.0)], kind="hip", over=.6, frame="#4a3428", plinth=.4)
    out[-1]["params"]["walls"] = "brick"
    box("237779572", "6", "a white house under a red-brown roof, seen only as one window and a garage between two tall spruces; dark gates on white piers, a thuja smothered in creeper.", "#e6e5e0", (0, 9.4, 1.0, 10.1), 6.6, 9.4, "#8a4a40", [(2.6, 1.6, 3.6, 5.0), (7.2, 1.7, 3.6, 5.0)],
        [slab(5.0, 9.1, 0, 1.0, 0, 6.4, "#e6e5e0"), slab(4.8, 9.3, -.3, 1.2, 6.4, 6.6, "#8a4a40"), *wins((7.0, 1.9, 3.6, 5.0), frame="#3f3a38"), slab(5.6, 8.4, -.04, 0, .1, 2.3, "#4a3a34"), *spruce(-1.6, -3.4, 13.5, 5.4, "#3f5f3f", "#4f734c"), *spruce(1.8, -4, 11.5, 4.8, "#35553a", "#476a48"), *foliage([(13, 16, 0, 5.2)], d=-4, size=1.3, colors=("#5a8a35", "#8a5a35", "#7aa04a")), *(slab(a, a + .4, -6.2, -5.8, 0, 1.6, "#d9d6ce") for a in (4, 8.4, 9.8, 13.6)), *pickets(-2, 13.6, -6, "#4a3834", 1.3, .2)],
        flats=[(0, 5.0, 0, 1.0, .2)], kind="gable", over=.5, plinth=.3)
    y5 = "#d9bd75"
    box("237779631", "5", "a yellow house with its gable to the street, broad and low, a balcony of pale boards wrapped round the left corner and a brown roof with solar panels running down far at the right; hedges and red flowers.", y5, (0, 13.1, 0, 10.2), 5.5, 8.6, "#6b4f47", [(1.7, 1.6, 3.6, 5.4), (4.6, 1.2, 2.9, 4.9), (6.4, .9, 6.2, 7.0), (8.6, 1.6, 2.2, 3.7), (11.6, 1.2, 1.6, 2.8), (2.2, 1.4, .9, 1.9)],
        [*deck(-1.2, 4.0, 3.0, 1.4, "#d9c9a0", wood, planks=True), *(slab(5.8 + .4 * k, 6.2 + .4 * k, -.5, 0, 0, 2.2 - .28 * k, "#b5a58e") for k in range(7)), slab(3.6, 5.8, -1.0, 0, 5.1, 5.25, "#6b4f47"), *foliage([(0, 13, 0, 1.8)], d=-3.5, size=.9, colors=("#5a8a35", "#6f9a42", "#c43a3f")), *fence(-6, BROWN, t0=-2, t1=6, high=1.3)], kind="gable", way_of="perpendicular", over=.7, frame=BROWN, plinth=.4)
    box("237779599", "4", "a tall white house under a red seamed roof stepped in three: a lower lean-to at the left over the parlour, a little dormer beside it, the main slope above; brick ground floor with a timber door, a blue spruce before it, pink pickets between white piers.", "#efeeea", (0, 10.1, .6, 9.9), 8.6, 11.6, "#b5504a", [(7.4, 1.4, 6.6, 7.8), (7.4, 1.4, 3.6, 5.0), (7.6, 1.6, .9, 2.1), (4.3, 1.0, 6.5, 7.4)],
        [slab(0, 4.8, -.6, .6, 0, 5.6, "#efeeea"), *(slab(-.3, 5.0, -1.0 + .42 * k, .6, 5.6 + .3 * k, 5.95 + .3 * k, "#b5504a") for k in range(4)), *wins((2.2, 2.3, 3.4, 5.0), d=-.6), slab(0, 4.8, -.63, -.6, 0, 2.4, brick), slab(4.8, 10.1, .57, .6, 0, 2.4, brick), *wins((7.6, 1.6, .9, 2.1), d=.57, frame=BROWN), slab(5.0, 6.2, .5, .58, .1, 2.3, "#7a4a30"),
         *spruce(6.2, -3.2, 8, 4.2, "#45666c", "#567a80"), *(slab(a, a + .4, -6.2, -5.8, 0, 1.5, "#d9d4c8") for a in (-4.5, 6.6, 8.0, 13.5)), *pickets(-4, 13.5, -6, "#b5746a", 1.2, .2)], flats=[(2.7, 7.9, 9.9, 12.8, 7.6)], kind="gable", over=.5, plinth=.3)
    box("237779513", "3", "a storybook cottage: white walls under a deep roof of brown tiles, one gabled dormer with a white window, a little porch with its own gable and an oak door, a round room at its left end; thujas, spruces and lilies behind brown pickets.", "#ebe9e2", (3.5, 12.6, 1.2, 8.3), 4.2, 6.6, "#6b4a40", [(5.2, 1.4, 1.2, 2.5), (11.6, 1.0, 1.2, 2.4)],
        [slab(.2, 3.4, .1, 3.6, 0, 2.6, "#ebe9e2"), slab(-.2, 3.8, -.3, 4, 2.6, 2.8, "#6b4a40"), slab(.6, 3.2, .4, 3.4, 2.8, 3.3, "#6b4a40"), *wins((1.8, 1.8, 1.0, 2.3), d=.1, frame=BROWN), slab(6.6, 8.4, 1.8, 5, 4.2, 5.7, "#ebe9e2"), dict(rect_m=[6.3, 8.7, 1.3, 5], from_m=5.7, to_m=6.6, color="#ebe9e2", top="#6b4a40", shape="gable"), *wins((7.5, 1.0, 4.5, 5.6), d=1.8),
         dict(rect_m=[8.9, 11.1, -.9, 1.6], from_m=2.7, to_m=3.6, color="#ebe9e2", top="#6b4a40", shape="gable"), *(slab(a, a + .16, -.8, -.64, 0, 2.7, "#8a6a4f") for a in (9.1, 10.8)), slab(9.5, 10.6, 1.14, 1.2, .1, 2.4, "#6b4030"), *thujas([-5, -3.6, -2], -2, 5), *spruce(15, 0, 9, 4.2, "#45666c", "#567a80"), *spruce(18, 1, 8, 3.4, "#3f5f45", "#4f7355"), *foliage([(3, 8, 0, 1.2)], d=-1.5, size=.5, colors=("#c9d0a0", "#6f9a42", "#d9d5c0")), *foliage([(-4, 12, 0, .7)], d=-5, size=.4, colors=("#6f9a42", "#5a8a35")), *pickets(-9, 19, -6, "#7a4a38", 1.2, .24)],
        flats=[(0, 3.5, 0, 3.8, 2.6)], kind="gable", over=.5, frame=W, plinth=.3)
    # The lane that joins Pradzynskiego street with the canal (signed Radzynskiego in Street View, Grzybieniowa on the map).
    white, green = "#eceeea", "#3f7d5c"

    def garden_wire(t0, t1, d, color="#4f7a5a"):
        return fence(d, color, t0=t0, t1=t1, high=1.3, gap=.3)

    dish = dict(shape="panel", rect_m=[1.45, 2.45, 1.7, 1.8], from_m=6.9, to_m=7.9, line_m=[[1.45, 1.75], [2.45, 1.75]], reach_m=[-.05, .05], color="#eef0ef", top="#eef0ef",
                outline_m=[[round(.5 + .5 * cos(radians(30 * k)), 2), round(7.4 + .5 * sin(radians(30 * k)), 2)] for k in range(12)])
    box("237779695", "3", "a white house by the canal under a green metal roof with clipped gable ends: across its canal side a raised porch on white posts with carved brackets, over the porch a balcony with a white railing before a broad dormer, and a wide flight of steps with white rails running down into the garden; a yellow brick chimney, a vine over the porch corner.",
        white, (0, 10.2, 0, 8.2), 4.2, 7.4, green, [(1.5, 1.3, 1.8, 3.4), (8.8, 1.2, 1.8, 3.4)],
        [*(slab(0, 10.2, -.02, 0, y, y + .03, "#cfd4cf") for y in (1.5, 1.8, 2.1, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9)), slab(-.02, 10.22, -.05, 0, 0, 1.2, "#56705f"), *wins((1.5, 1.3, 1.8, 3.4), (8.8, 1.2, 1.8, 3.4), (3.9, 1.1, 1.8, 3.3), (6.5, .9, 1.9, 3.3), d=-.03), slab(4.8, 5.8, -.09, -.03, 1.35, 3.5, "#e2e2dc"), slab(5.0, 5.6, -.12, -.09, 2.3, 3.2, "#66757c"),
         slab(2.8, 7.6, -1.5, 0, 0, 1.15, "#56705f"), slab(2.8, 7.6, -1.5, 0, 1.15, 1.32, "#b9b7ae"),
         *(slab(a, a + .16, -1.5, -1.34, 1.3, 4.0, "#f3f4f1") for a in (2.8, 4.3, 6.2, 7.44)), *(slab(a - .14, a + .3, -1.5, -1.36, 3.62, 3.85, "#f3f4f1") for a in (2.95, 4.3, 6.2, 7.3)), *(slab(a - .3, a + .46, -1.5, -1.36, 3.85, 4.05, "#f3f4f1") for a in (3.1, 4.3, 6.2, 7.15)),
         *(slab(a, a + .05, -1.45, -1.41, 1.3, 2.2, "#f3f4f1") for a in [2.9 + .2 * k for k in range(8)] + [6.4 + .2 * k for k in range(6)]), *(slab(a, b, -1.47, -1.39, 2.2, 2.28, "#f3f4f1") for a, b in ((2.8, 4.4), (6.2, 7.6))), *(slab(a, a + .08, -1.5, 0, 2.2, 2.28, "#f3f4f1") for a in (2.8, 7.52)), *(slab(a, a + .05, -1.4 + .22 * k, -1.35 + .22 * k, 1.3, 2.2, "#f3f4f1") for a in (2.82, 7.53) for k in range(6)),
         slab(2.6, 7.8, -1.75, .3, 4.05, 4.3, green), *(slab(2.7 + .2 * k, 2.74 + .2 * k, -1.65, -1.61, 4.3, 5.2, "#f3f4f1") for k in range(26)), slab(2.7, 7.74, -1.68, -1.58, 5.2, 5.28, "#f3f4f1"), *(slab(a, a + .06, -1.65, .7, 5.2, 5.28, "#f3f4f1") for a in (2.7, 7.68)), *(slab(a, a + .04, -1.6 + .22 * k, -1.56 + .22 * k, 4.3, 5.2, "#f3f4f1") for a in (2.71, 7.69) for k in range(10)),
         slab(2.9, 7.2, .8, 5.0, 4.1, 6.6, white), slab(2.6, 7.5, .4, 5.0, 6.6, 6.75, green), slab(3.0, 7.1, .8, 4.6, 6.75, 6.95, green), *wins((3.8, .9, 4.6, 6.2), (5.1, 1.0, 4.35, 6.3), (6.3, .9, 4.6, 6.2), d=.8),
         *(slab(4.4, 6.2, -1.5 - .3 * (k + 1), -1.5 - .3 * k, 0, 1.15 - .16 * k, "#b5b3ab") for k in range(7)), *(slab(a, a + .06, -1.65 - .3 * k, -1.59 - .3 * k, 1.1 - .16 * k, 2.1 - .16 * k, "#f3f4f1") for a in (4.36, 6.2) for k in range(7)), *(slab(a, a + .07, -1.8 - .3 * k, -1.48 - .3 * k, 2.04 - .16 * k, 2.16 - .16 * k, "#f3f4f1") for a in (4.36, 6.2) for k in range(7)),
         slab(4.9, 5.8, -16, -3.6, -.05, .05, "#a9a59a"), slab(-.06, .0, -.1, 8.3, 4.1, 4.24, green), slab(-.06, .06, -.06, .06, 0, 4.2, green), slab(10.14, 10.26, -.06, .06, 0, 4.2, green),
         slab(-.05, 0, 4.0, 5.0, 4.9, 6.0, "#f3f4f1"), slab(-.07, -.05, 4.1, 4.9, 5.0, 5.9, "#55646c"), slab(-.05, 0, 5.2, 6.8, 1.7, 3.2, "#f3f4f1"), slab(-.07, -.05, 5.3, 6.7, 1.8, 3.1, "#55646c"),
         slab(3.4, 4.3, 3.9, 4.7, 6.8, 8.2, "#c9a262"), slab(1.9, 2.0, 1.9, 2.0, 5.5, 7.2, "#d5d8d8"), 
         *foliage([(1.2, 3.4, 0, 2.6)], d=-2.4, size=.8, colors=("#4f8a35", "#5f9a3f", "#3f7a2f")), *foliage([(-4, -1.5, 0, 2.6)], d=1, size=.8, colors=("#6f8f42", "#8a8a45")), *foliage([(3.6, 4.2, 0, .5), (6.4, 7.0, 0, .5)], d=-3.6, size=.3, colors=("#f0eeea", "#c9574a")),
         *garden_wire(-7, 12, -19), *(x for k in range(10) for x in (slab(-7.05, -6.97, -19 + 3 * k, -18.92 + 3 * k, 0, 1.4, "#4f7a5a"),)), slab(-7.03, -6.99, -19, 8, 1.25, 1.3, "#4f7a5a"), slab(-7.03, -6.99, -19, 8, .6, .64, "#7f9a86")],
        flats=[(6.2, 10.2, 8.2, 10.2, 3.6)], kind="half_hip", over=.5, plinth=.2, anchors=dict(front=[22.997847, 53.834777]))      # the canal side, where the porch and the steps are
    out[-1]["name"] = "Biały dom z gankiem nad kanałem, ul. Prądzyńskiego 3"
    out[-1]["params"].pop("chimneys", None)
    out[-1]["params"]["blank"] = ["left"]      # this gable is seen from the lane, its windows are drawn above
    out[-1]["params"]["blocks"].append(dish)

    boards, rust = "#8f4a2c", "#b53f38"
    box("237779750", "1", "a house in red-brown boards under bright red metal: a low gable to the lane whose right slope runs on over the gate, a higher cross roof behind it; a garden of roses behind white piers, a dark green gate.", boards, (2.3, 10.0, 0, 4.5), 3.4, 5.9, rust,
        [(6.3, 1.4, .9, 2.1)], [*wins((5.6, 1.4, 3.1, 4.3), (3.7, .6, 3.2, 3.8), (6.3, 1.4, .9, 2.1), d=-.03), *(slab(2.3, 10, -.02, 0, y, y + .03, "#6f3820") for y in (.6, .9, 1.2, 1.5, 1.8, 2.1, 2.4, 2.7, 3.0, 3.3)),
         slab(12.2, 12.35, .4, .55, 0, 2.2, BROWN), *(slab(-4 + 2.2 * k, -3.6 + 2.2 * k, -5.2, -4.8, 0, 1.4, "#e2e1db") for k in range(6)), *(slab(-4, 7.4, -5.05, -4.97, y, y + .08, "#e2e1db") for y in (.5, 1.0)), *foliage([(-4, 7, 0, 1.2)], d=-4, size=.5, colors=("#5a8a35", "#6f9a42", "#c43a4a")), *pickets(7.6, 16, -5, "#2f5a45", 1.5, .16)],
        flats=[(0, 2.3, 3.4, 10.9, .2)], kind="gable", way_of="perpendicular", over=.5, plinth=.3, anchors=dict(front=[22.997368, 53.834768]))
    out[-1]["params"]["roof"]["parts"] = [p for p in out[-1]["params"]["roof"]["parts"] if p["kind"] != "flat"] + [
        dict(kind="gable", ridge="parallel", ridge_m=7.6, rect_m=[0, 9.0, 3.5, 10.9], overhang_m=.4), dict(kind="gable", ridge="perpendicular", ridge_m=5.5, rect_m=[4.6, 10.1, 10.8, 14.5], overhang_m=.3)]
    out[-1]["params"]["blocks"].append(sheet((10, 13), [(10.3, 3.2), (12.6, 1.95), (12.6, 1.82), (10.3, 3.07)], 4.5, .5, "#9a3a34"))
    out[-1]["params"]["walls"] = "timber"
    out[-1]["name"] = "Dom w deskach pod czerwoną blachą, ul. Prądzyńskiego 1"

    block_wall, grey = "#dfe0de", "#8f9396"
    box("237779512", "2", "a tall plain gable of white cement blocks with grey blocks at the corners, round the windows and in a band between the floors, the house number painted large by the corner; a spruce and an orchard beside it, an old concrete well ring with a hand pump under a lilac; dark tiles on the roof, a cross gable over the middle, on the side of the yard a glazed porch with a balcony on it.", block_wall, (0, 8.7, 0, 14.4), 4.5, 7.9, "#4b4e52", [(5.9, 1.1, 1.0, 2.7), (2.4, 1.1, 1.0, 2.7)],
        [slab(0, 8.7, -.03, 0, 3.2, 3.5, grey), *quoins(0, 8.7, 3.2, grey), *(slab(a, b, -.04, 0, y, y + .3, grey) for a, b in ((5.0, 5.35), (6.45, 6.8), (1.5, 1.85), (2.95, 3.3)) for y in (1.1, 1.7, 2.3)), *(slab(0, 8.7, -.015, 0, y, y + .02, "#c2c5c4") for y in (.5, .8, 1.1, 1.4, 1.7, 2.0, 2.3, 2.6, 2.9, 3.8, 4.1)), *wins((5.9, 1.1, 1.0, 2.7), (2.4, 1.1, 1.0, 2.7), (2.8, .8, 3.9, 5.0), (4.8, .9, 3.9, 5.1), (1.2, .35, 3.9, 4.4), (6.9, .4, 3.9, 4.5), (3.7, .35, 6.0, 6.5), d=-.04),
         *spruce(-3.5, 3, 8, 3.6, "#45666c", "#567a80"), *spruce(-12, 1, 8, 4.4, "#3f5f3f", "#4f734c"), *foliage([(1, 4, 0, 2.8)], d=-1.6, size=.8, colors=("#5f9a3f", "#7aa04a")), *foliage([(-9, 0, 0, 1.0)], d=-3.2, size=.5, colors=("#5a8a35", "#6f9a42")), slab(4.6, 6.0, -2.4, -1.0, 0, .9, "#b5b3ab"), *fence(-3.8, "#8f9a90", t0=-14, t1=9, high=1.2, gap=.3)], kind="gable", way_of="perpendicular", over=.5, frame="#7f8488", plinth=.4)
    p = out[-1]["params"]; tile, glazed = "#4b4e52", "#7f958c"
    p["roof"]["parts"].append(dict(kind="gable", ridge="parallel", ridge_m=7.4, rect_m=[-.05, 8.75, 5.0, 9.2], overhang_m=.45))
    p["chimneys"], p["blank"] = [dict(t_m=3.6, d_m=9.9, top_m=8.8, size_m=[.9, .6], color="#b08a4f")], ["left", "right"]
    right, left = along((8.7, 0), (8.7, 14.4)), along((0, 14.4), (0, 0))
    pane = lambda w, s, wide, y0, y1, o=.0: [w(s - wide / 2 - .25, s + wide / 2 + .25, y0 - .2, y1 + .25, grey, o + .03), w(s - wide / 2, s + wide / 2, y0, y1, W, o + .06), *(w(s - wide / 2 + .06 + k * (wide / 2), s - .03 + k * (wide / 2), y0 + .07, y1 - .07, "#3f4a52", o + .08) for k in (0, 1))]
    p["blocks"] += [
        # the yard side: the glazed porch, the balcony on it and its door in the cross gable
        slab(8.7, 10.3, 5.3, 8.9, 0, 1.0, block_wall), slab(8.72, 10.25, 5.35, 8.85, 1.0, 2.7, glazed), *(slab(10.22, 10.32, d, d + .08, 1.0, 2.7, "#e4e6e2") for d in (5.3, 6.18, 7.06, 7.94, 8.82)), *(slab(a, a + .08, d, d + .08, 1.0, 2.7, "#e4e6e2") for a in (8.75, 9.5) for d in (5.28, 8.84)),
        slab(8.6, 10.5, 5.1, 9.1, 2.7, 2.95, "#a9aaa6"), *(slab(10.4, 10.46, d, d + .04, 2.95, 3.85, "#3d4043") for d in [5.15 + .2 * k for k in range(20)]), slab(10.38, 10.48, 5.1, 9.1, 3.85, 3.92, "#3d4043"), *(slab(8.7, 10.46, d, d + .05, y, y + .05, "#3d4043") for d in (5.12, 9.04) for y in (3.2, 3.5, 3.87)),
        *pane(right, 7.1, 1.1, 3.05, 5.1), *pane(right, 2.6, 1.1, 1.0, 2.5), *pane(right, 11.6, 1.1, 1.0, 2.5),
        # the garden side
        slab(-1.7, 0, 5.6, 8.6, 0, 1.0, block_wall), slab(-1.65, 0, 5.65, 8.55, 1.0, 2.9, glazed), *(slab(-1.72, -1.64, d, d + .08, 1.0, 2.9, "#e4e6e2") for d in (5.6, 6.56, 7.52, 8.52)), slab(-1.9, 0, 5.4, 8.8, 2.9, 3.1, tile),
        *pane(left, 7.3, 1.0, 4.0, 5.4), *pane(left, 12.0, 1.1, 1.0, 2.5), *pane(left, 3.0, 1.1, 1.0, 2.5),
        *(w(0, 14.4, y, y + .02, "#c2c5c4", .015) for w in (right, left) for y in (.5, .8, 1.1, 1.4, 1.7, 2.0, 2.3, 2.6, 2.9, 3.8, 4.1)), *(w(0, 14.4, 3.2, 3.5, grey, .03) for w in (right, left)),
        *(w(a, b, y, y + .3, grey, .04) for w in (right, left) for a, b in ((0, .5), (13.9, 14.4)) for y in (.5, 1.1, 1.7, 2.3, 3.8)), left(.6, .7, .2, 4.4, "#8a8d90", .1),
        slab(.4, 8.3, 14.4, 16.5, 0, 3.4, block_wall, tile), slab(4.9, 5.02, -1.9, -1.78, .9, 2.0, "#4f7a5a"), slab(4.95, 5.6, -1.87, -1.81, 1.8, 1.87, "#4f7a5a"),      # the lean-to at the back, the hand pump on the well
        slab(10.4, 13.2, -3.85, -3.78, .1, 1.5, "#3f7a55"), slab(9.6, 10.2, -3.9, -3.6, 0, 1.3, "#c9cbc8")]
    out[-1]["name"] = "Biały dom z bloczków z szarymi narożnikami, ul. Grzybieniowa"
    return tidy(out)


def dates():
    return _dates(DATES)
