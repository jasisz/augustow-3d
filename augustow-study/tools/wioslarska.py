"""Ulica Wioślarska in Borki: terraces on roofs, arches, bare block, and at the corner one dark log hut older than the street. Read off Street View of May 2013."""
from market import dates as _dates
from market import foliage, writers
from plain import kit, spruce
from slowackiego import BLACK, BROWN, RUST, yard
from swierkowa import thujas, tidy

VIEW = {"name": "Google Street View, ulica Wioślarska, May 2013 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2013-05", "status": "Observed"}
_C = (1968, 1990, "cube house")
DATES = {"247158796": (1890, 1939, "log hut of dark timber, older than the houses round it; its age is an estimate"), "247158811": (1985, 2005, "block walls left unfinished"), "247158794": _C, "247158801": (1965, 1990, "low house rebuilt with a terrace on its front"), "247158809": (1965, 1990, "low house with a terrace"),
         "247158805": _C, "247158788": (1965, 1990, "low house with a terrace"), "247158814": _C, "247158790": _C, "247158804": (1985, 2005, "house with an arched porch"), "247158799": (1960, 1985, "low house with a flat wing"), "247158791": _C,
         "247158812": (1975, 1995, "tall house under a broken roof"), "247158792": (1998, 2012, "gabled house with a timber truss"), "247158789": _C}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of May 2013")
    low, box, fence, piered, slab, quoins = yard(town, "Wioślarska")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    green = ("#5a8a35", "#6f9a42", "#4f7a2f")

    def columns(places, d, low_, high, color, half=.14):
        return [slab(t - half, t + half, d - half, d + half, low_, high, color) for t in places]

    def curled(t0, t1, y, d):
        """A forged terrace rail with belly bars."""
        return [slab(t0, t1, d - .06, d, y + .95, y + 1.02, BLACK), slab(t0, t1, d - .06, d, y + .08, y + .14, BLACK), *(slab(t0 + k * .24, t0 + k * .24 + .035, d - .16, d - .05, y + .1, y + .98, BLACK) for k in range(int((t1 - t0) / .24) + 1))]

    log, seam = "#4f3d30", "#3a2c23"
    low("247158796", "2", "Dom", "a hut of squared logs gone almost black, under grey corrugated sheets with a stub of brick chimney; one small white-framed window to the street side, a red lean-to with the door behind. Older than everything round it and left standing in the grass.", log, "#8b8680", [(3.2, .9)], eave=2.7, high=1.1, sill=1.1, plinth=.2,
        parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.5, rect_m=[0, 6.4, 0, 10.3], overhang_m=.45)], drop=("annexes",),
        blocks=[*(slab(0, 6.4, -.02, 0, .3 * k, .3 * k + .04, seam) for k in range(1, 9)), *(slab(a, a + .18, -.08, 0, 0, 2.7, seam) for a in (0, 6.22)), slab(3.0, 3.5, 4.6, 5.1, 5, 6.3, "#7a4a3a"), slab(-1.6, 0, 6.2, 8.6, 0, 2.1, "#8a3a30", "#8b8680"), *spruce(8.6, 2.5, 7, 3.2, "#2f4f35", "#3a5f3f"), *fence(-5, "#5f7a68", high=1.2, gap=.5)])
    br, mort = "#c3bdae", "#a09a8c"
    box("247158811", "4", "a block house nobody ever moved into: pale sand-lime block with two belts of red brick, the upper windows walled up, a plank across the door hole; chain-link fence and long grass.", br, (0, 8.9, 0, 8.2), 9.0, 11.2, "#5f4d48", [(2.2, .8, 8.2, 8.7), (6.6, .8, 8.2, 8.7)],
        [*(slab(0, 8.9, -.02, 0, .45 * k, .45 * k + .03, mort) for k in range(1, 20)), slab(0, 8.9, -.04, 0, 5.1, 5.35, "#96523f"), slab(0, 8.9, -.04, 0, 2.2, 2.4, "#96523f"), *(slab(a - 1.1, a + 1.1, -.035, 0, 6.2, 7.6, "#aaa396") for a in (2.2, 6.6)), slab(1.2, 3.4, -.05, 0, 4.5, 4.8, "#6b4038"), slab(5.6, 7.6, -.05, 0, 3.0, 4.9, "#7f8a92"), slab(5.9, 7.6, -.06, -.05, 4.2, 4.9, "#6b3a38"), *fence(-5, "#5f7a68", high=1.3, gap=.5)], kind="gable", over=.3, plinth=.3)
    b6 = "#8f7b69"
    box("247158794", "6", "a cube of brown sprayed plaster; at the right two balconies hang one over another in a frame of green pipes with a roof of sheet, a stair runs up beneath them; green gates with a zigzag rail.", b6, (0, 9.4, 1.0, 10.6), 8.9, 9.9, "#6b3f38", [(2.8, 1.5, 5.4, 6.9), (2.8, 1.5, 2.4, 3.9), (6.8, 2.2, 5.0, 7.0), (6.8, 2.2, 2.0, 4.1)],
        [*deck(4.8, 9.4, 4.7, 1.2, "#6b5f55", "#4f6f60", d=1.0), *deck(4.8, 9.4, 1.8, 1.2, "#6b5f55", "#4f6f60", d=1.0), slab(4.4, 9.8, -.6, 1.0, 7.7, 7.8, "#7a4038"), *columns((4.9, 9.3), -.15, 0, 7.7, "#4f6f60", .05), *(slab(3.0 + .25 * k, 3.25 + .25 * k, -.3, .9, 0, .18 + .18 * k, "#8a7f74") for k in range(9)), *fence(-5, "#4f7560", high=1.4, gap=.3)], flats=[(0, 9.4, 0, 1.0, .3)], kind="gable", over=.45, plinth=.25)
    y8, r8 = "#d6c083", "#4f3d3a"
    low("247158801", "8", "Dom", "a straw-yellow house that pushes a flat-roofed parlour toward the street and wears a terrace on it behind a forged rail with belly bars, a dish on the corner post; dark tiles behind, a low black fence on bricks.", y8, r8, [(8.6, 1.2)], eave=5.0, high=1.6, sill=1.5, plinth=1.0, plinth_color="#6b5f5a",
        parts=[dict(kind="gable", ridge="parallel", ridge_m=8.6, rect_m=[0, 9.9, 1.4, 9.2], overhang_m=.4)], drop=("annexes",),
        blocks=[slab(0, 6.6, -1.2, 1.5, 0, 4.4, y8), slab(-.3, 6.9, -1.5, 1.5, 4.4, 4.65, "#8a7558"), *wins((3.2, 2.8, 1.6, 3.6), d=-1.2), slab(1.2, 6.2, 1.8, 5, 5, 7.6, y8), slab(.9, 6.5, 1.5, 5.2, 7.6, 7.8, r8), *wins((2.4, 1.0, 4.9, 6.9), (4.8, 1.6, 4.9, 6.9), d=1.8), *curled(-.2, 6.8, 4.65, -1.35), *spruce(8.8, -2.4, 3.5, 1.4), *fence(-4, BLACK, base="#8a6a5a", high=1.4)])
    g10, r10 = "#a8a196", "#6b625d"
    low("247158809", "10", "Dom", "a grey-brown low house half behind a fir, its flat front carrying a glazed upper room and a terrace with dark bars.", g10, r10, [(2.0, 1.4), (7.4, 1.6)], eave=4.4, high=1.5, sill=1.2,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=7.4, rect_m=[0, 9.7, 1.6, 9.3], overhang_m=.4)], drop=("annexes",),
        blocks=[slab(0, 6.0, -.8, 1.7, 0, 4.2, g10), slab(-.2, 6.2, -1.0, 1.7, 4.2, 4.4, r10), *wins((3.0, 2.6, 1.2, 2.9), d=-.8), slab(1.4, 6.0, 1.9, 5, 4.4, 7.2, "#6f5a4c"), slab(1.0, 6.4, 1.5, 5.2, 7.2, 7.4, r10), *wins((2.6, 1.4, 4.9, 6.8), (4.6, 1.4, 4.9, 6.8), d=1.9), *curled(-.1, 6.1, 4.4, -.9), *spruce(-2.2, -1.0, 8, 4.4, "#3f5f58", "#55786f"), *fence(-4, "#4f7560", high=1.3, gap=.4)])
    o12, p12 = "#a05f3c", "#a89e90"
    box("247158805", "12", "a warm orange-brown house with grey bands framing its windows from ground to eaves; a low glazed porch, white double doors between two sidelights, carries a balcony with slanted bars and boxes of geraniums.", o12, (0, 10.3, 0, 13.3), 7.4, 9.9, "#4d3f3b", [(2.2, 1.5, 4.8, 6.4), (5.2, 1.1, 4.5, 6.5), (8.2, 1.5, 4.8, 6.4), (2.2, 1.5, 1.7, 3.3), (8.2, 1.5, 1.7, 3.3)],
        [*(slab(a - 1.25, a + 1.25, -.04, 0, .6, 7.2, p12) for a in (2.2, 8.2)), *wins((2.2, 1.5, 4.8, 6.4), (8.2, 1.5, 4.8, 6.4), (2.2, 1.5, 1.7, 3.3), (8.2, 1.5, 1.7, 3.3), d=-.04), slab(3.2, 7.0, -.8, 0, 0, 3.6, o12), slab(3.6, 6.6, -.84, -.8, .5, 3.1, "#e9e6df"), *wins((4.0, .6, 1.3, 2.9), (4.8, .7, .6, 2.9), (5.6, .7, .6, 2.9), (6.3, .5, 1.3, 2.9), d=-.84), slab(2.9, 7.3, -1.1, 0, 3.6, 3.8, p12), *(slab(3.0 + .2 * k, 3.03 + .2 * k, -1.1, -1.06, 3.8, 4.8, BROWN) for k in range(22)), slab(2.9, 7.3, -1.12, -1.05, 4.75, 4.82, BROWN), *foliage([(4.2, 6.4, 3.9, 4.25)], d=-1.2, size=.2, colors=("#c94a3a", "#5a8a35", "#d9577a")), *foliage([(7.2, 7.8, 0, 3.6)], d=-.2, size=.3, colors=green),
         *spruce(-1.4, 1.0, 8, 3.0, "#3f5f58", "#4f706a"), *fence(-3, BROWN, high=1.2)], kind="hip", over=.35)
    g14, r14 = "#a3a899", "#8a7a55"
    low("247158788", "14", "Dom", "a sage-green house with a flat-roofed parlour under a terrace with belly bars and a glazed upper room behind it, lichen gold on the old roof; a privet cut round, wine-red gates in slanting bars.", g14, r14, [(1.6, 1.5)], door=3.4, door_color="#6b3a32", eave=4.4, high=1.5, sill=1.5, plinth=1.0, plinth_color="#8a3f38",
        parts=[dict(kind="gable", ridge="parallel", ridge_m=7.7, rect_m=[0, 9.7, 1.6, 10.1], overhang_m=.35)], drop=("annexes",),
        blocks=[slab(4.2, 9.7, -.9, 1.7, 0, 4.1, g14), slab(3.9, 10.0, -1.2, 1.7, 4.1, 4.3, "#5f4a43"), *wins((7.2, 2.4, 1.6, 3.4), d=-.9), slab(3.4, 8.2, 1.9, 5.4, 4.4, 7.2, g14), slab(3.0, 8.6, 1.5, 5.6, 7.2, 7.4, "#4d3f3b"), *wins((4.8, 1.2, 4.6, 6.6), (6.6, 1.8, 4.6, 6.6), d=1.9), *curled(4.0, 9.9, 4.3, -1.05), dict(rect_m=[1.8, 4.2, -3.4, -1.0], from_m=1.2, to_m=3.0, color="#6f8a3a", shape="sphere"), slab(2.9, 3.05, -2.3, -2.15, 0, 1.4, "#6b5340"), slab(4.6, 12, -3.9, -2.9, 0, 2.2, "#4a7530", "#5a8a3a"), *pickets(-4.5, 4.4, -3.6, "#8a3a32", 1.3, .16)])
    y16 = "#c99a4c"
    box("247158814", "16", "an amber cube with a balcony across its whole front behind wave-shaped bars, brown sheet edges; thujas along the drive and a red board fence at the flank.", y16, (0, 10.1, 1.6, 8.5), 8.8, 10.3, "#5b4038", [(2.4, 1.9, 5.4, 7.0), (7.0, 2.2, 4.9, 7.0), (2.4, 1.9, 2.3, 3.9), (7.0, 2.2, 2.3, 3.9)],
        [slab(-.2, 10.3, -.2, 1.6, 4.4, 4.6, "#8a6a48"), *curled(-.2, 10.3, 4.6, -.1), slab(0, 10.1, 0, 1.6, 0, 4.4, y16), *wins((2.4, 1.9, 2.3, 3.9), (7.0, 2.2, 2.3, 3.9)), *thujas([11.4, 12.4], 1, 3.6), *thujas([11.4, 12.4], 4, 3.4), *thujas([-1.6], -2, 3.2), *fence(-4, BLACK, base="#b5b0a5", high=1.4)], flats=[(0, 10.1, 0, 1.6, 4.4)], kind="gable", over=.4)
    s18 = "#c3ac93"
    box("247158790", "18A", "a sand-coloured cube with a lilac-brown basement, two balconies with thin bars at its right, small attic windows; a gate of plain boards, mallows before the wall.", s18, (0, 8.6, 0, 8.9), 9.4, 10.7, "#5b4a46", [(2.0, 1.6, 5.7, 7.1), (6.3, 2.2, 5.2, 7.2), (2.0, 1.6, 2.6, 4.1), (6.3, 2.2, 2.1, 4.1), (2.0, 1.0, 8.2, 8.7), (6.4, 1.0, 8.2, 8.7)],
        [slab(0, 8.6, -.03, 0, 0, 1.7, "#77666a"), *deck(4.0, 8.6, 4.9, 1.1, "#a5947f", "#6b5a52"), *deck(4.0, 8.6, 1.8, 1.1, "#a5947f", "#6b5a52"), *foliage([(-2, 6, 0, 1.6)], d=-2.4, size=.5, colors=green), *pickets(-8, 18, -4.2, "#5f4c3c", 1.3, .2)], kind="gable", over=.3)
    b1, r1 = "#a07a68", "#8a4a3a"
    box("247158804", "1", "a cocoa-brown house like a small chapel: two round arches of a deep porch over a basement garage, a steep hipped roof of rust-brown sheets cropped at the gables, a chimney at the very top; grey pickets between brick piers, firs.", b1, (0, 9.2, 1.6, 11.0), 6.6, 10.0, r1, [],
        [slab(.2, 7.4, 0, 1.6, 0, 2.5, b1), slab(.2, 7.4, 0, 1.6, 5.6, 6.6, b1), *(slab(a, b, 0, .4, 2.5, 5.6, b1) for a, b in ((.2, .7), (3.6, 4.1), (7.0, 7.4))), *(slab(m - 1.45 + x, m - 1.45 + x + .16, 0, .4, 5.6 - (1.45 - max(0, 1.45 ** 2 - (1.45 - x - .08) ** 2) ** .5) * .8, 5.6, "#d8cdbd") for m in (2.15, 5.55) for x in [.16 * k for k in range(18)]),
         slab(.2, 7.4, -.02, .1, 2.5, 2.7, "#7d5c4e"), *wins((2.0, 1.1, 3.5, 4.9), d=1.58), slab(5.0, 6.0, 1.5, 1.58, 2.6, 4.8, "#3f3431"), slab(.8, 3.6, -.06, 0, 0, 2.1, "#5a4438"), *wins((5.4, 1.2, 1.0, 1.9)), *(slab(7.5 + .3 * k, 7.8 + .3 * k, .6, 1.8, 0, 2.4 - .3 * k, "#8a6a5c") for k in range(8)), slab(7.4, 10.2, 0, 2.6, 4.9, 5.05, "#7a4038"), *columns((10.0,), .2, 0, 4.9, "#5a4a44", .05),
         *spruce(-5, 1, 6, 3.4, "#5f8078", "#7a9a92"), *spruce(12.4, -.5, 7, 2.8), *(slab(a - .2, a + .2, -4.2, -3.8, 0, 1.6, "#a5563f") for a in (-6, -2.5, 1, 4.5, 9, 12.5)), *pickets(-6, 12.5, -4, "#8a8078", 1.4, .2)], flats=[(0, 9.2, 0, 1.6, 2.5)], kind="hip", over=.7, plinth=.3)
    p5, r5 = "#d59c86", "#9a9c9c"
    low("247158799", "5", "Dom", "a salmon-pink house: a long room with a flat roof comes up to the fence, behind it a low gabled house under grey sheets; a fir as tall as the chimney, red pipe fences.", p5, r5, [(2.6, 2.0)], eave=4.1, high=1.6, sill=1.2,
        parts=[dict(kind="gable", ridge="parallel", ridge_m=7.4, rect_m=[0, 9.2, 4.0, 12.8], overhang_m=.35)], drop=("annexes",),
        blocks=[slab(0, 5.1, 0, 4.1, 0, 3.7, p5), slab(-.2, 5.3, -.25, 4.1, 3.7, 3.9, "#7a4238"), *wins((2.6, 2.0, 1.2, 2.8), frame="#6b3a32"), *wins((7.6, 1.2, 1.2, 2.8), d=2.3, frame="#6b3a32"), slab(6.2, 6.9, 8, 8.6, 6.8, 8.4, "#9a4f3a"), *spruce(6.8, -.6, 8, 2.8), *fence(-3.2, "#a5423a", t0=-3, t1=13)])
    g7 = "#b9b6ae"
    box("247158791", "7", "a grey cube left in its scratch coat, a brown pergola over the terrace at its right, narrow windows on the flank; apple trees and red pipe fences.", g7, (0, 9.9, 3.0, 11.6), 9.1, 10.4, "#6b5a55", [(2.2, 1.5, 5.6, 7.0), (2.2, 1.5, 2.6, 4.0), (7.0, 1.8, 5.2, 7.1), (7.0, 1.8, 2.4, 4.0)],
        [slab(4.1, 9.9, 0, 3.0, 0, 4.9, g7), *wins((7.0, 1.8, 2.4, 4.0)), *(slab(4.1, 9.9, -.06, 0, y, y + .1, "#5f4034") for y in (5.2, 5.5, 5.8)), *columns((4.2, 7.0, 9.8), .1, 4.9, 7.4, "#5f4034", .07), slab(3.8, 10.2, -.2, 0, 7.4, 7.6, "#5f4034"), *(slab(a, a + .1, -.5, 3.1, 7.6, 7.72, "#5f4034") for a in (4.2, 5.2, 6.2, 7.2, 8.2, 9.2)), *foliage([(0, 3, 1.4, 4.4), (8, 11, 1.2, 4)], d=-1.6, size=.8, colors=green), *fence(-3.2, "#a5423a")], flats=[(4.1, 9.9, 0, 3.0, 4.8)], kind="gable", over=.3)
    c9, d9 = "#cdbba6", "#4a3a35"
    box("247158812", "9", "a tall cream house with four brown windows and its whole gable end boarded black-brown under a broken roof; its fence is a show: round piers of fieldstone with red panels between.", c9, (0, 10.2, 0, 11.1), 8.8, 12.4, "#8a4f3a", [(2.4, 1.7, 5.4, 6.9), (7.4, 1.7, 5.4, 6.9), (2.4, 1.7, 2.5, 4.0), (7.4, 1.7, 2.5, 4.0)],
        [slab(5.6, 6.4, 4.8, 5.5, 11.6, 13.4, "#9a4f3a"), *(slab(a - .35, a + .35, -5.4, -4.7, 0, 1.6, "#a89e90") for a in (-1, 2.4, 5.8, 9.2)), *(slab(a, a + 2.5, -5.1, -5.0, .25, 1.3, "#8a2f2c") for a in (-.55, 2.85, 6.25)), dict(rect_m=[9.4, 10.6, -3.4, -2.2], from_m=0, to_m=1.5, color="#5a8a35", shape="sphere")], frame="#7a4030", kind="gable", over=.8, plinth=1.2, plinth_color="#8a7a6c")
    p11, r11 = "#d8b494", "#7a3f3a"
    box("247158792", "11", "a peach house with a great gable to the street whose peak is filled with an open timber truss, a second roof crossing it lower down; brown windows, a door reached by a landing, a garage sunk in the white plinth; firewood stacked by the wall, dark forged gates on brick.", p11, (3.7, 13.0, 0, 12.5), 5.6, 10.0, r11, [(9.4, 1.8, 6.0, 7.4), (9.6, 1.9, 2.9, 4.3)],
        [slab(0, 3.8, 2.3, 12, 0, 5.4, p11), dict(rect_m=[-.5, 5.0, 2.0, 12.0], from_m=5.4, to_m=7.4, color=p11, top=r11, shape="gable"), *wins((1.6, 1.0, 5.6, 6.5), (1.2, 1.2, 3.8, 4.5), (1.2, 1.1, 1.8, 2.5), d=2.3, frame="#7a4030"), slab(2.6, 3.5, 2.2, 2.3, 2.0, 4.2, "#8a5230"), slab(3.72, 12.98, -.03, 0, 0, 1.9, "#e2e0da"), slab(8.6, 12.4, -.05, 0, 0, 1.6, "#3f3a38"),
         slab(5.7, 11.0, -.9, -.75, 8.0, 8.2, "#7a4a30"), slab(8.25, 8.45, -.9, -.75, 8.0, 9.8, "#7a4a30"), slab(6.9, 7.05, -.9, -.75, 8.0, 8.9, "#7a4a30"), slab(9.65, 9.8, -.9, -.75, 8.0, 8.9, "#7a4a30"), *(slab(2.0, 4.6, 1.2 - .3 * k, 1.5 - .3 * k, 0, 1.9 - .22 * k, "#8a857c") for k in range(8)), slab(0, 1.9, 1.6, 2.2, 0, 1.3, "#a5764a"), *thujas([-1.2, 14.4], 0, 3.0), *fence(-5, BLACK, base="#8a4638", high=1.4), *(slab(a - .28, a + .28, -5.3, -4.7, 0, 1.8, "#8a4638") for a in (1, 6.5, 12))], frame="#7a4030", kind="gable", way_of="perpendicular", over=.9)
    m13 = "#b5d3b8"
    box("247158789", "13", "a mint-green cube with a low parlour of the same green pushed out at the right and a terrace with green bars on top; a hedge of lilac, a thuja at each corner, fans of red boards for a gate.", m13, (0, 8.7, 0, 8.2), 8.7, 10.2, "#7a5048", [(3.0, 1.6, 5.6, 7.1), (3.0, 1.6, 2.5, 4.0), (6.6, 1.6, 5.0, 7.0)],
        [slab(4.6, 8.9, -1.3, 0, 0, 4.6, m13), slab(4.4, 9.1, -1.5, 0, 4.6, 4.8, "#8ab595"), *wins((6.8, 2.2, 2.3, 4.1), d=-1.3), *(slab(4.5 + .2 * k, 4.53 + .2 * k, -1.45, -1.41, 4.8, 5.8, "#5fa07a") for k in range(23)), slab(4.4, 9.1, -1.48, -1.4, 5.75, 5.82, "#5fa07a"), *thujas([.4, 10.6], -2.2, 4.6), *foliage([(1, 10, 0, 2.4)], d=-3.2, size=.8, colors=green), *(slab(-7 + .25 * k, -6.9 + .25 * k, -4.7, -4.6, 0, 1.2 + .4 * abs(k - 12) / 12, "#8a2f34") for k in range(25))], kind="hip", over=.4)
    return tidy(out)


def dates():
    return _dates(DATES)
