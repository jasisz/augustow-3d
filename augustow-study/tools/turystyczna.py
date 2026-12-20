"""Ulica Turystyczna: the blocks of flats by the lake from 6 to 12A, and beyond the station the even row of two-storey cubes from 43 to 57 with the newer houses behind the corner of Świerkowa.
Read off Street View of July 2012, October 2023 and August 2024."""
from math import cos, pi, sin

from market import dates as _dates
from plain import spruce
from swierkowa import thujas

VIEW = {"name": "Google Street View, ulica Turystyczna, October 2023 and August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
_CUBE = (1970, 1988, "two-storey cube under a shallow hipped roof")
DATES = {w: _CUBE for w in ("440042779", "440042775", "440042731", "440042811", "440042654", "440042788", "440042666", "440042652")}
DATES.update({"440042665": (1955, 1985, "low house with a farm wing, altered later"), "1085122162": (2012, 2023, "modern house with a glazed gable"),
              "440042803": (1998, 2012, "house under a tiled roof"), "1085122161": (2005, 2018, "bungalow")})
DATES.update({w: (1975, 1990, "point block of prefabricated slabs") for w in ("198310968", "198310974", "198310972", "198310969")})
DATES.update({w: (2017, 2023, "white block of flats with glass balconies") for w in ("1029015188", "1191552931", "1191552932")})
W, RUST, PALE = "#f1efe8", "#7a3f34", "#c9c2b4"


def dates():
    return _dates(DATES)


def entries(h):
    import today
    from market import mellow
    E, add, pane, leaf, stack, many, balcony, levels, place, face, disc, gable_mark, put = today._blocks(h, "ul. Turystyczna, Augustów")
    hidden = " The sides and the back were seen only in part and are drawn plainly."
    then = "1970s to 1980s by its shape."

    def cube(y0, w, y1, back, wall, roof, eave=8.05, top=9.5, plinth="#a39c90", rim=None):
        """The upper house from y0 to y1 deep; `back` is (depth, height) of the lower flat part behind it."""
        o = today._School(h)
        o.body(0, w, y0, y1, eave, plinth_m=1.2, color=wall)
        o.roof("hip", "parallel", (0, w, y0, y1), eave, top, .35, color=roof)
        if back:
            o.body(0, w, y1, back[0], back[1], plinth_m=1.2, color=wall)
            o.block(-.1, w + .1, y1, back[0] + .1, back[1], back[1] + .15, "#77736c")
            many(o, "back", back[0], (w * .27, w * .73), 1.4, (2.1,) + ((5.0,) if back[1] > 7 else ()), 1.4)
        if rim:
            o.box("front", y0, -.3, w + .3, 0, .38, eave - .2, eave + .02, rim)
        for side, line in (("left", 0), ("right", w)):
            many(o, side, line, (y0 + 2.6, y1 - 2.2), .9, (2.2, 5.1), 1.3, panes=1)
        return o

    def vents(o, line, places, color="#d9d5ca", glass="#8a8780"):
        for t in places:
            o.box("front", line, t - .35, t + .35, 0, .04, 7.25, 7.65, color)
            o.box("front", line, t - .25, t + .25, .04, .05, 7.33, 7.57, glass)

    def shelf(o, line, a, b, deep, level, slab, bars, posts=(), step=.16, thick=.18):
        """A balcony before the upper floor with an open rail round three sides."""
        o.box("front", line, a, b, 0, deep, level - thick, level, slab)
        front = line - deep
        for y in (level + .12, level + .95):
            o.box("front", front, a, b, -.05, 0, y, y + .05, bars)
            for t in (a, b - .05):
                o.box("front", line, t, t + .05, 0, deep, y, y + .05, bars)
        n = int((b - a) / step)
        for k in range(n + 1):
            t = a + (b - a - .03) * k / n
            o.box("front", front, t, t + .03, -.04, -.01, level, level + .95, bars)
        for t in posts:
            o.box("front", front, t - .07, t + .07, -.2, -.05, -.4, level - thick, bars)

    def french(o, line, t, level, wall=W):
        """A window and a glass door side by side under one lintel."""
        pane(o, "front", line, t - 1.25, t + .25, level + .8, level + 2.25, wall, panes=2)
        pane(o, "front", line, t + .25, t + 1.1, level + .05, level + 2.25, wall, panes=1)

    def flight(o, line, a, b, top, deep, color="#a09a90", n=6):
        for k in range(n):
            o.box("front", line, a, b, 0, deep * (n - k) / n, top * k / n - .4 if k == 0 else top * k / n, top * (k + 1) / n, color)

    def done(o, way, nr, name, anchor, rects, wall, roof, size, seen, age=then, plinth="#a39c90"):
        add(o, way, f"{name}, ul. Turystyczna {nr}", anchor, rects, dict(wall=wall, roof=roof, plinth=plinth), size, seen + hidden, age, base=.15)

    def fence(o, a, b, d, post, bars, gate=None, kind="bars", wall="#aaa59b", high=1.35):
        """The fence on the street: a low wall, posts every 2.4 m and a filling of bars, boards or slats; `gate` leaves the wall out."""
        n = max(1, round((b - a) / 2.4))
        for lo, hi in ([(a, gate[0]), (gate[1], b)] if gate else [(a, b)]):
            o.block(lo, hi, d - .1, d + .1, -.3, .25, wall)
        for k in range(n + 1):
            t = a + (b - a) * k / n
            o.block(t - .05, t + .05, d - .05, d + .05, -.3, high + .05, post)
        if kind == "slats":
            for k in range(5):
                o.block(a, b, d - .02, d + .02, .32 + .21 * k, .48 + .21 * k, bars)
            return
        for y in (.4, high - .08):
            o.block(a, b, d - .02, d + .02, y, y + .05, bars)
        step = .22 if kind == "bars" else .16
        for k in range(int((b - a) / step)):
            t = a + step * k
            o.block(t, t + (.03 if kind == "bars" else .11), d - .015, d + .015, .3, high, bars)

    def hedge(o, a, b, d, high, color="#4f6a35", deep=.45):
        n = max(1, round((b - a) / 1.1))
        for k in range(n):
            o.block(a + (b - a) * k / n, a + (b - a) * (k + 1) / n, d - deep, d + deep, -.1, high + .12 * ((k * 5) % 3 - 1), ("#4f6a35", "#58753b", "#4a6331")[k % 3] if color == "#4f6a35" else color)

    # --- 43: cream, the right half steps forward under a terrace
    cream, dust = "#e6ddd0", "#c3b7a3"
    o = cube(1.4, 8.9, 9.4, (11.2, 6.4), cream, "#6f6560", rim="#5a4a44")
    o.body(4.6, 8.9, 0, 1.45, 3.9, plinth_m=1.2, color=cream)
    shelf(o, 1.4, 4.3, 9.2, 1.7, 4.05, "#b58f7c", "#b56a58")
    o.box("front", 1.4, 5.0, 8.3, 0, .03, 4.05, 7.1, "#c99f86")
    french(o, 1.36, 6.7, 4.05)
    many(o, "front", 1.4, (2.2,), 1.7, (2.1, 5.0), 1.4)
    pane(o, "front", 0, 6.0, 7.8, 2.1, 3.5, W, panes=3)
    flight(o, 1.4, 3.0, 4.6, 1.2, 1.8)
    leaf(o, "front", 1.4, 3.9, .95, 1.2, 3.3, "#8a5a44")
    stack(o, 2.6, 4.6, 9.0, 10.3, (.9, .5), "#a59f95")
    fence(o, -2, 11, -6.4, "#2f3033", "#2f3033", (7.6, 11))
    o.j.blocks += thujas((2.6, 4.2, 5.3, 6.4), -3.2, 3.4)
    done(o, 440042779, "43", "Kremowy dom z tarasem", [23.0280592, 53.8525807], [[0, 8.9, 1.4, 11.2], [4.6, 8.9, 0, 1.4]], cream, "#6f6560", "8.9 x 11.2 m, 8 m to the eaves and 9.5 m to the top of the roof.", "two storeys over a high cellar, cream plaster, the right half of the ground floor stepped forward under a terrace with a red-brown rail, thujas before it.")

    # --- 45
    o = cube(1.4, 8.9, 9.4, (11.4, 7.35), dust, "#6a5a54", rim="#57504a")
    o.body(4.6, 8.9, 0, 1.45, 3.95, plinth_m=1.2, color=dust)
    shelf(o, 1.4, 0, 9.0, 1.45, 4.1, "#8d8478", "#5f7a6a")
    o.box("front", 1.4, 5.1, 8.8, 0, .03, 4.1, 7.2, "#dfd27c")
    french(o, 1.36, 7.0, 4.1)
    many(o, "front", 1.4, (2.2,), 1.8, (5.0, 2.1), 1.4)
    pane(o, "front", 0, 5.7, 7.8, 2.0, 3.5, W, panes=2)
    o.box("front", 0, 4.7, 8.8, 0, .02, 3.5, 3.9, "#b58a62")
    for t in (5.5, 8.0):
        o.box("front", 0, t - .35, t + .35, 0, .03, .4, .85, "#5a4a42")
    flight(o, 1.4, 2.7, 4.4, 1.2, 2.2)
    leaf(o, "front", 1.4, 3.8, .95, 1.2, 3.3, "#6a4438")
    for t in (2.6, 4.2):
        stack(o, t, 5.0, 9.1, 10.4, (.8, .5), "#8a4a3a")
    fence(o, -2, 11, -6.4, "#3f6a50", "#4a7a5c")
    o.j.blocks += spruce(1.6, -3.0, 6.4, 1.7, "#4a6258", "#5d776c")
    done(o, 440042775, "45", "Dom z żółtą loggią", [23.0282619, 53.8525094], [[0, 8.9, 1.4, 11.4], [4.6, 8.9, 0, 1.4]], dust, "#6a5a54", "8.9 x 11.4 m, 8 m to the eaves.", "grey-beige plaster with a lemon field behind the balcony, two brick chimneys, a tall blue spruce and a green fence before it.")

    # --- 47
    o = cube(1.25, 9.2, 9.4, (11.5, 7.5), "#b9ad99", "#5f5650", rim="#4a4440")
    shelf(o, 1.25, 0, 9.2, 1.25, 4.1, "#6a5a52", "#5f4a42", posts=(.2, 3.2, 6.0, 9.0))
    o.box("front", 1.25, 0, 9.2, 0, 1.25, -.4, 1.25, "#8f887c")
    french(o, 1.25, 7.1, 4.1)
    french(o, 1.25, 7.1, 1.25)
    for y in (2.0, 5.0):
        pane(o, "front", 1.25, .9, 4.3, y, y + 1.5, W, panes=4)
    vents(o, 1.25, (2.4, 7.1))
    pane(o, "front", 0, 2.2, 3.3, .25, .9, W)
    flight(o, 0, 5.2, 6.6, 1.2, 1.7)
    stack(o, 3.6, 5.2, 9.1, 10.4, (1.2, .5), "#a59f95")
    stack(o, 6.2, 5.6, 9.2, 10.1, (.6, .5), "#a59f95")
    fence(o, -2, 11, -6.4, "#8a4a40", "#8a4a40")
    done(o, 440042731, "47", "Dom z podcieniem", [23.0284682, 53.8524367], [[0, 9.2, 0, 11.5]], "#b9ad99", "#5f5650", "9.2 x 11.5 m, 8.1 m to the eaves.", "sand-grey plaster that was never painted, a balcony along the whole front on thin posts over an open porch, wide windows of four panes.")

    # --- 49
    clay, chalk = "#b07a5a", "#ece7dc"
    o = cube(1.2, 9.1, 9.3, (12.3, 7.25), clay, "#5c4a44", rim="#efece4")
    o.body(0, 4.2, 0, 1.25, 3.9, plinth_m=1.2, color=chalk)
    o.box("front", 1.2, 0, .9, 0, .03, 4.1, 8.0, chalk)
    o.box("front", 1.2, 4.3, 9.1, 0, .03, 4.1, 6.8, chalk)
    o.box("front", 1.2, 4.3, 5.4, 0, .03, 1.2, 4.1, chalk)
    o.box("front", 1.2, 1.0, 4.2, 0, .02, 4.1, 7.0, "#8f5f47")
    shelf(o, 1.2, 0, 9.0, 1.25, 4.1, "#4f3f3a", "#3f3836")
    french(o, 1.2, 2.7, 4.1, "#e9e4da")
    pane(o, "front", 1.17, 5.7, 7.6, 5.0, 6.4, W, panes=2)
    pane(o, "front", 0, 1.1, 3.6, 2.0, 3.5, W, panes=3)
    pane(o, "front", 1.2, 5.7, 7.4, 2.0, 3.5, W, panes=2)
    vents(o, 1.2, (2.4, 6.6), W)
    stack(o, 5.9, 5.0, 9.1, 10.4, (1.1, .5), "#9a4a38")
    fence(o, -2, 11, -6.4, "#6f3a34", "#7a4038")
    o.j.blocks += spruce(8.6, -2.4, 4.6, 1.1)
    for t, e, r0, y in ((3.6, -2.6, 1.5, 1.9), (5.1, -2.9, 1.2, 1.6), (2.1, -2.9, 1.1, 1.4)):
        o.block(t - r0, t + r0, e - r0, e + r0, -.3, y, "#48643a")
        o.j.blocks[-1]["shape"] = "bush"
    done(o, 440042811, "49", "Dom w dwóch kolorach", [23.0286297, 53.8523799], [[0, 9.1, 1.2, 12.3], [0, 4.2, 0, 1.2]], chalk, "#5c4a44", "9.1 x 12.3 m, 8.1 m to the eaves.", "freshly painted in chalk white and clay brown with a dark rail along the whole front, a cushion of dwarf pine and a spruce before it.")

    # --- 51
    oat = "#c4b69c"
    o = cube(.95, 9.1, 8.0, (11.1, 6.4), oat, "#8a4438", top=9.75, rim=RUST)
    shelf(o, .95, 4.3, 9.1, 1.0, 4.05, "#4a4340", "#8a6a5a")
    o.body(4.7, 9.1, 0, 1.0, 1.25, plinth_m=1.1, color=oat)
    french(o, .95, 7.4, 4.05)
    many(o, "front", .95, (2.4,), 2.0, (5.0,), 1.4, panes=3)
    many(o, "front", .95, (2.4, 7.0), 2.0, (2.0,), 1.45, panes=3)
    vents(o, .95, (2.4, 7.0))
    o.box("front", .95, -.06, .06, 0, .1, .3, 8.0, RUST)
    o.box("back", 11.1, 2.4, 4.8, 0, 1.5, -.4, 3.2, "#b9ad96")
    stack(o, 1.5, 4.0, 8.9, 10.6, (.9, .6), "#a59f95")
    stack(o, 4.6, 4.4, 9.5, 10.6, (.7, .5), "#a59f95")
    fence(o, -2, 11, -6.4, "#6f3a34", "#7a4038")
    done(o, 440042654, "51", "Dom pod czerwoną krawędzią dachu", [23.0288279, 53.8523101], [[0, 9.1, .9, 11.1], [4.7, 9.1, 0, 1], [2.4, 4.8, 11.1, 12.6]], oat, "#8a4438", "9.1 x 11.1 m, 8 m to the eaves and 9.7 m to the top of the roof.", "oat-coloured plaster edged with red gutters and pipes, a balcony over the right half, small vents under the eaves.")

    # --- 53: a storey taller in its proportions, half under vines
    from market import foliage
    tan = "#bfb198"
    o = cube(0, 8.6, 9.2, None, tan, "#5c4a46", eave=9.15, top=11.4, rim="#5a3f3a")
    o.body(0, 5.8, 9.2, 13.9, 4.85, plinth_m=.6, color=tan)
    o.block(-.1, 5.9, 9.2, 14.0, 4.85, 5.0, "#77736c")
    many(o, "front", 0, (2.6, 5.9), 1.9, (5.9,), 1.5)
    many(o, "front", 0, (2.6, 5.9), 1.9, (2.4,), 1.5)
    for t in (2.2, 4.3, 6.4):
        o.box("front", 0, t - .28, t + .28, 0, .04, 8.2, 8.6, "#8a8780")
    many(o, "back", 9.2, (6.9,), 1.2, (2.4, 5.9), 1.4)
    stack(o, 7.6, 4.8, 10.3, 12.1, (.6, .8), "#a59f95")
    for b in foliage([[.2, 1.5, 0, 5.6], [3.7, 4.9, 0, 5.2], [7.0, 8.5, 0, 7.4], [1.5, 7.0, 4.2, 5.5]]):
        o.j.blocks.append(b)
    fence(o, -2, 11, -6.4, "#4a2f28", "#8a4436", kind="slats")
    done(o, 440042788, "53", "Wysoki dom w winobluszczu", [23.0290206, 53.8522423], [[0, 8.6, 0, 9.2], [0, 5.8, 9.2, 13.9]], tan, "#5c4a46", "8.6 x 9.2 m with a low part behind, 9.2 m to the eaves.", "taller than its neighbours, tan plaster under a dark edge, creeper climbing over half of the front and an orchard tree before it.")

    # --- 55: two owners, two colours
    mint, butter = "#a9c9b2", "#e2cf8a"
    o = today._School(h)
    o.body(1.3, 6.1, 1.25, 9.2, 8.0, plinth_m=1.1, color="#c2b699")
    o.body(6.1, 10.5, 0, 9.2, 8.0, plinth_m=1.1, color=mint)
    o.body(1.3, 10.5, 9.2, 12.7, 7.3, plinth_m=1.1, color=mint)
    o.body(0, 1.35, 9.1, 12.7, 6.2, plinth_m=1.1, color="#c2b699")
    o.body(5.9, 10.5, 12.7, 14.5, 6.4, plinth_m=1.1, color=mint)
    o.roof("hip", "parallel", (1.3, 10.5, .9, 9.2), 8.05, 9.35, .3, color="#7a4a44")
    o.block(6.1, 10.5, -.2, 1.0, 7.95, 8.15, "#7a4a44")
    o.block(0, 10.6, 9.2, 12.8, 7.2, 7.4, "#77736c")
    o.box("front", 1.25, 1.3, 6.1, 0, .02, 1.1, 3.95, butter)
    shelf(o, 1.25, 1.2, 6.1, 1.15, 4.05, "#8a7a6a", "#8a5a4a")
    french(o, 1.25, 4.0, 4.05)
    pane(o, "front", 1.25, 2.6, 5.0, 2.0, 3.5, W, panes=3)
    many(o, "front", 0, (8.3,), 2.0, (2.0, 5.0), 1.6, panes=2)
    o.box("front", 1.25, 2.9, 3.5, 0, .04, 7.2, 7.55, "#8a8780")
    o.box("front", 0, 5.98, 6.1, 0, .06, .2, 8.0, RUST)
    many(o, "right", 10.5, (3.2, 7.2), 1.3, (2.0, 5.0), 1.5)
    for k in (0, 1):                                                                    # a glazed porch and a loggia at the rear corner
        o.box("right", 10.5, 12.0, 14.4, 0, .9, 1.1 + 2.95 * k, 1.25 + 2.95 * k, "#8a7a6a")
        o.box("right", 11.4, 12.0, 14.4, -.06, 0, 1.25 + 2.95 * k, 2.2 + 2.95 * k, "#8a4f44")
    many(o, "back", 14.5, (8.2,), 1.8, (2.0, 4.7), 1.4)
    many(o, "back", 12.7, (3.4,), 1.6, (2.0, 5.0), 1.4)
    o.box("right", 10.5, 0, 9.2, 0, .03, -.3, 1.1, "#b5645a")
    stack(o, 4.2, 4.6, 9.0, 10.0, (1.0, .5), "#8a8078")
    stack(o, 7.4, 5.2, 9.0, 10.2, (.7, .5), "#7a4a3c")
    fence(o, -.5, 12, -6.4, "#6a3f34", "#7a4a3c")
    hedge(o, 1.2, 10.6, -4.8, 2.1)
    done(o, 440042666, "55", "Dom dwóch kolorów: żółty i miętowy", [23.029204, 53.8521777], [[1.3, 6.1, 1.25, 12.7], [6.1, 10.5, 0, 14.5], [0, 1.3, 9.1, 12.7]], mint, "#7a4a44", "10.5 x 14.5 m over all, 8 m to the eaves.", "one house in two coats: the left half in butter yellow and sand behind a balcony, the right one in mint green over a red base, a hedge of thujas before both.", plinth="#b5645a")

    # --- 57: faced with split stone
    stone, grout = "#b8a88e", "#cfc3ac"
    o = cube(1.3, 8.8, 9.2, None, stone, "#8a3f38", rim=RUST)
    import random
    rnd = random.Random(57)
    for side, line, a, b, low, high in (("front", 1.3, 0, 8.8, 1.2, 7.85), ("left", 0, 1.3, 9.2, 1.2, 7.85), ("right", 8.8, 1.3, 9.2, 1.2, 7.85)):
        y, k = low, 0                                                                   # courses of split stone in broken lengths
        while y < high - .2:
            t = a - rnd.random() * .8
            while t < b:
                long = rnd.uniform(.5, 1.1)
                if rnd.random() < .42 and t > a and t + long < b:
                    o.box(side, line, t, t + long - .04, 0, .015, y, min(high, y + .3), rnd.choice((grout, "#a5957c", "#c2b29a", "#ad9c88")))
                t += long
            y += .33
    o.body(4.3, 8.8, 0, 1.35, 3.8, plinth_m=1.2, color=stone)
    shelf(o, 1.3, 4.1, 9.0, 1.45, 3.95, RUST, "#b5645a")
    for t, w in ((2.3, 2.1),):
        many(o, "front", 1.3, (t,), w, (2.0, 5.0), 1.5, panes=3)
    french(o, 1.28, 6.4, 3.95)
    pane(o, "front", 0, 5.2, 8.6, 1.9, 3.4, W, panes=5)
    leaf(o, "front", 0, 4.75, .75, 1.2, 3.2, "#e9e6de")
    flight(o, 0, 4.3, 5.2, 1.2, 1.5)
    for side, line in (("front", 1.3),):
        for t in (.0, 8.8):
            o.box(side, line, t - .07, t + .07, 0, .1, .2, 8.0, RUST)
    o.body(2.5, 5.9, 9.2, 11.9, 4.0, plinth_m=.6, color=stone)
    o.block(2.4, 6.0, 9.2, 12.0, 4.0, 4.15, "#77736c")
    many(o, "back", 9.2, (1.4, 7.3), 1.3, (2.0, 5.0), 1.4)
    for t in (3.4, 5.6):
        stack(o, t, 5.2, 9.0, 10.2, (1.0, .6), "#a5482f")
    fence(o, -2, 11, -6.4, "#c99a3c", "#7a4038")
    done(o, 440042652, "57", "Kamienny dom na rogu", [23.0294182, 53.8521024], [[0, 8.8, 1.3, 9.2], [4.3, 8.8, 0, 1.3], [2.5, 5.9, 9.2, 11.9]], stone, "#8a3f38", "8.8 x 9.2 m with a porch before it, 8 m to the eaves.", "faced all over with split stone in sandy tones, red gutters and balcony rail, a glazed porch over half the front and two brick chimneys.")

    # --- 63: a low green house joined to its farm wing
    pea, zinc = "#cdd8a4", "#93a0a8"
    o = today._School(h)
    o.body(0, 9.6, 1.45, 11.0, 5.2, plinth_m=.5, color=pea)
    o.body(3.8, 9.6, 0, 1.5, 5.0, plinth_m=.5, color=pea)
    o.body(9.6, 12.5, 1.5, 11.1, 3.6, plinth_m=.5, color=pea)
    o.body(12.5, 19, 0, 15.05, 4.3, plinth_m=.5, color=pea)
    o.roof("gable", "parallel", (0, 9.6, .2, 11.4), 5.2, 8.3, .4, color=zinc, gable=pea, verge_m=.35)
    o.roof("gable", "parallel", (9.6, 12.5, 1.5, 11.1), 3.6, 4.7, .1, color=zinc, gable=pea)
    o.roof("gable", "parallel", (12.5, 19, 0, 12), 4.4, 7.85, .35, color=zinc, gable=pea, verge_m=.35)
    o.roof("gable", "perpendicular", (12.5, 19, 6, 15.05), 4.9, 7.7, .3, color=zinc, gable=pea, verge_m=.3)
    o.box("front", 0, 3.8, 9.6, 0, .05, 4.1, 4.75, "#e9ecd2")
    pane(o, "front", 0, 4.6, 6.0, 4.15, 4.7, "#8a6a52", panes=3)
    pane(o, "front", 0, 6.6, 8.6, 1.5, 3.0, W, panes=2)
    pane(o, "front", 1.45, 1.2, 2.9, 1.6, 2.9, W, panes=2)
    o.box("front", 1.45, .4, .55, .9, 1.05, 0, 4.6, "#e9ecd2")
    pane(o, "front", 1.5, 10.3, 11.8, 1.3, 2.8, "#6a4a3a", panes=2)
    o.box("front", 0, 14.1, 17.9, 0, .06, 0, 4.0, "#b5654a")
    for k in range(1, 8):
        o.box("front", 0, 14.1, 17.9, .06, .07, .5 * k, .5 * k + .03, "#93503a")
    many(o, "left", 0, (4.2, 8.2), 1.2, (1.5,), 1.4)
    many(o, "left", 0, (6.2,), 1.0, (5.6,), 1.2)
    many(o, "back", 11.0, (2.5, 6.5), 1.4, (1.5,), 1.4)
    stack(o, 3.4, 5.2, 7.6, 9.3, (.7, .6), "#b5aea2")
    stack(o, 8.0, 6.6, 7.8, 9.2, (.7, .6), "#b5aea2")
    fence(o, -1, 19.5, -6, "#a5503c", "#5a3a34", kind="boards", high=1.3)
    for k in range(5):
        o.block(2.6 + 4.1 * k, 3.1 + 4.1 * k, -6.25, -5.75, -.3, 1.6, "#a5503c")
    done(o, 440042665, "63", "Zielony dom z dawnym skrzydłem gospodarczym", [23.0301063, 53.8518724], [[0, 9.6, 1.45, 11], [3.8, 9.6, 0, 1.45], [9.6, 12.5, 1.5, 11.1], [12.5, 19, 0, 15.05]], pea, zinc, "19 x 15 m over all, the ridges at 8.3 and 7.8 m.", "pea green under grey sheet streaked with rust: a low house, a link and a farm wing with a tall brick-red gate, brick posts in the fence and marigolds along it.", "1950s to 1980s by its shape, painted later.")

    # --- 65
    snow, graphite = "#e9e8e4", "#4a4f57"
    o = today._School(h)
    o.body(3.5, 18.5, 5.0, 13.2, 4.0, plinth_m=.3, color=snow)
    o.body(3.5, 10.4, 2.5, 5.0, 3.3, plinth_m=.3, color=snow)
    o.body(0, 7.7, 5.6, 15.4, 4.0, plinth_m=.3, color=snow)
    o.body(10.4, 18.5, 0, 5.2, 4.2, plinth_m=.3, color="#8f9399")
    o.roof("gable", "parallel", (0, 18.5, 3.9, 13.3), 4.1, 8.0, .4, color=graphite, gable=snow, verge_m=.4)
    o.roof("gable", "perpendicular", (10.4, 18.5, 0, 8.6), 4.25, 7.0, .5, color=graphite, gable=snow, verge_m=.8)
    o.block(3.2, 10.4, 2.2, 5.2, 3.3, 3.5, graphite)
    o.shape("front", 0, [(11.9, 4.45), (17.0, 4.45), (17.0, 4.75), (14.45, 6.45), (11.9, 4.75)], "#2f343a", out=.05, rows=14)
    o.shape("front", 0, [(12.05, 4.55), (16.85, 4.55), (16.85, 4.72), (14.45, 6.3), (12.05, 4.72)], "#6f8494", out=.07, rows=14)
    for t in (13.25, 14.45, 15.65):
        o.box("front", 0, t - .04, t + .04, 0, .09, 4.5, 5.45 if t != 14.45 else 6.3, "#2f343a")
    o.box("front", 0, 12.0, 17.0, 0, .05, .1, 2.6, "#3a3e44")
    for k in range(1, 5):
        o.box("front", 0, 12.0, 17.0, .05, .06, .1 + .5 * k, .13 + .5 * k, "#5a5f66")
    pane(o, "front", 2.5, 4.4, 7.4, .9, 2.4, "#3a3e44", panes=3)
    leaf(o, "front", 2.5, 9.2, 1.1, .2, 2.4, "#3a3e44", "#2f343a")
    many(o, "right", 18.5, (7.5, 11), 1.4, (.9,), 1.5, frame="#3a3e44")
    many(o, "right", 18.5, (8.6,), 1.2, (5.0,), 1.3, frame="#3a3e44")
    many(o, "back", 13.2, (10, 15), 2.2, (.3,), 2.2, frame="#3a3e44", panes=3)
    stack(o, 6.4, 9.2, 7.6, 8.8, (.8, .5), "#5a5f66")
    fence(o, 0, 19, -6, "#8f9399", "#3a3e44", high=1.6)
    for k in range(6):
        o.block(.2 + 3.6 * k, .65 + 3.6 * k, -6.25, -5.75, -.3, 1.8, "#8f9399")
    done(o, 1085122162, "65", "Nowoczesny dom z przeszklonym szczytem", [23.030495, 53.8517739], [[3.5, 18.5, 2.5, 13.2], [10.4, 18.5, 0, 2.5], [0, 3.5, 5.6, 15.4], [3.5, 7.7, 13.2, 15.4]], snow, graphite, "18.5 x 15.4 m over all, the ridge at 8 m.", "white and grey under flat graphite tiles, the garage wing with a gable all of glass, a slatted fence on grey posts.", "2010s by its shape.", plinth="#6f7378")

    # --- 67
    peach, tile = "#e2cdb5", "#b0573a"
    o = today._School(h)
    o.body(0, 9.9, 0, 9.7, 4.6, plinth_m=.4, color=peach)
    o.body(9.8, 10.7, 3.5, 6.2, 6.8, plinth_m=.4, color=peach)
    o.roof("gable", "parallel", (0, 9.9, 0, 9.7), 4.7, 8.65, .5, color=tile, gable=peach, verge_m=.45)
    o.roof("gable", "parallel", (9.7, 10.7, 3.5, 6.2), 6.9, 8.0, .3, color=tile, gable=peach)
    for t in (2.2, 5.0, 7.8):                                                           # roof windows on the street slope
        for low, grow, color in ((0, .08, "#6a5a54"), (.05, 0, "#4f6272")):
            s, p, q = (8.65 - 4.7) / 4.85, 1.9, 3.1
            o.block(t - .5 - grow, t + .5 + grow, p - grow, q + grow, 4.7 + s * p, 4.7 + s * q + .3, color)
            o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[t - .5 - grow, t + .5 + grow, 4.7 + s * (p - grow) + .14 + low, 4.7 + s * (p - grow) + .2 + low], [t - .5 - grow, t + .5 + grow, 4.7 + s * (q + grow) + .14 + low, 4.7 + s * (q + grow) + .2 + low]], caps=[True, True])
    many(o, "front", 0, (2.2, 7.6), 1.8, (1.1,), 1.5)
    leaf(o, "front", 0, 4.9, 1.1, .4, 2.6, "#7a5238", steps=2)
    many(o, "left", 0, (2.6, 7.0), 1.3, (1.1,), 1.4)
    many(o, "left", 0, (3.7, 6.0), 1.1, (5.2,), 1.3)
    many(o, "right", 10.7, (4.85,), 1.3, (1.1, 5.0), 1.5)
    many(o, "right", 9.9, (1.8, 7.9), 1.2, (1.1,), 1.4)
    many(o, "back", 9.7, (2.4, 7.4), 1.8, (1.0,), 1.5)
    stack(o, 6.4, 5.2, 8.2, 9.5, (.7, .6), "#a5482f")
    hedge(o, -1.5, 13, -6, 2.1, deep=.6)
    done(o, 440042803, "67", "Dom pod pomarańczową dachówką", [23.0308415, 53.8517054], [[0, 9.9, 0, 9.7], [9.9, 10.7, 3.5, 6.2]], peach, tile, "10.7 x 9.7 m, 4.7 m to the eaves and 8.7 m to the ridge.", "peach plaster under orange tiles with three roof windows towards the street, almost hidden behind a clipped hedge; the ground floor of the front is an estimate.", "2000s by its shape.")

    # --- 69
    almond, slate = "#e0d6bf", "#56504d"
    o = today._School(h)
    o.body(1.7, 12.7, 0, 22.8, 3.5, plinth_m=.35, color=almond)
    o.body(0, 1.75, 4.4, 12.5, 3.4, plinth_m=.35, color=almond)
    o.body(12.6, 17.7, 1.2, 9.7, 3.5, plinth_m=.35, color=almond)
    o.body(1.7, 10.3, 22.8, 26.9, 2.5, plinth_m=.2, color=almond)
    o.block(1.5, 10.5, 22.8, 27.1, 2.5, 2.65, slate)
    o.roof("gable", "perpendicular", (1.7, 12.7, 0, 19), 3.65, 6.2, .5, color=slate, gable=almond, verge_m=.5)
    o.roof("hip", "parallel", (4, 17.7, 1.2, 9.7), 3.65, 5.7, .5, color=slate)
    o.roof("gable", "parallel", (-.1, 8, 4.4, 12.5), 3.6, 5.5, .4, color=slate, gable=almond, verge_m=.4)
    o.roof("hip", "perpendicular", (1.7, 12.7, 17, 22.8), 3.65, 4.2, .4, color=slate)
    for r, out, color in ((.5, .04, "#6a625c"), (.38, .06, "#cfc5ae")):                 # a round plaque high in the gable
        o.shape("front", 0, [(7.2 + r * cos(pi * k / 10), 4.75 + r * sin(pi * k / 10)) for k in range(20)], color, out=out, rows=10)
    o.box("front", 0, 10.2, 12.6, 0, .05, .1, 3.0, "#7a6a5a")
    leaf(o, "front", 0, 11.4, 1.2, .35, 2.6, "#5a4034", "#8a6a4a", steps=2)
    many(o, "front", 0, (4.2, 7.6), 1.8, (.95,), 1.5, panes=2, frame="#8a5f3a")
    o.box("front", 1.2, 13.0, 17.2, 0, .05, .1, 2.5, "#a8713f")
    for k in range(1, 5):
        o.box("front", 1.2, 13.0, 17.2, .05, .06, .1 + .48 * k, .13 + .48 * k, "#8a5a30")
    many(o, "left", 0, (6.5, 10.4), 1.5, (.95,), 1.4, frame="#8a5f3a")
    many(o, "right", 12.7, (12.5, 16, 19.5), 1.5, (.95,), 1.4, frame="#8a5f3a")
    many(o, "back", 26.9, (4, 8), 1.5, (.9,), 1.2, frame="#8a5f3a")
    stack(o, 8.4, 4.8, 5.7, 7.2, (.6, .6), "#a5482f")
    stack(o, 2.6, 8.4, 5.1, 6.2, (.5, .5), "#a5482f")
    fence(o, 9.5, 19, -6, "#3a3a3c", "#3a3a3c", high=1.6)
    hedge(o, -3, 9.3, -6, 1.8, deep=.6)
    done(o, 1085122161, "69", "Parterowy dom pod ciemną dachówką", [23.0312481, 53.8516525], [[1.7, 12.7, 0, 22.8], [0, 1.7, 4.4, 12.5], [12.7, 17.7, 1.2, 9.7], [1.7, 10.3, 22.8, 26.9]], almond, slate, "17.7 x 26.9 m over all, 3.6 m to the eaves and 6.2 m to the ridge.", "a spreading bungalow in almond plaster under dark tiles, a low gable with a round plaque, a wide wooden garage gate and a hedge all round.", "2005 to 2018 by its shape.")

    # --- 10 and 12: two point blocks, the colours of one turned round in the other
    prefab = "1970s to 1980s block of prefabricated slabs by its shape; insulated and painted after 2000."
    regular = " The order of the windows follows the pictures where the wall was seen and is drawn regularly elsewhere."
    rose, straw, umber = "#dcaea0", "#d8ca9a", "#5a3f3a"
    H = levels(16.1)

    def twin(way, nr, anchor, w, a, b, back, wall, band, strip):
        low, high = H["foot"] + 2.82 * 2 - .25, H["foot"] + 2.82 * 3 + 1.35

        def more(o):
            for side, line, p, q in (("front", 0, 0, w), ("left", 0, 0, 6.2), ("right", w, 0, 6.2), ("left", a, 6.2, back), ("right", b, 6.2, back), ("back", back, a, b)):
                o.box(side, line, p, q, 0, .015, low, high, band)
            for side, line in (("left", 0), ("right", w)):
                o.box(side, line, .15, 3.7, 0, .022, H["foot"] - .3, 16.05, strip)
                o.box(side, line, .0, .14, 0, .1, .3, 16.0, umber)
            for side, line, at in (("left", a, 8.6),):
                leaf(o, side, line, at, 1.3, .35, 2.4, "#8a4a3a", "#4a3a34", steps=2)
                o.box(side, line, at - 1.1, at + 1.1, 0, 1.2, 2.65, 2.82, "#8a4a3a")
            o.text("front", 0, 3.1, (low + high) / 2 + .35, .5, "TURYSTYCZNA", umber, out=.05)
            o.text("front", 0, 3.1, (low + high) / 2 - .75, .75, nr, umber, out=.05)
            fence(o, -3, w + 6, -6, "#4f7a64", "#7f9a8c")
        look = dict(wall=wall, plinth="#5f4540", colors=[strip], rails=["#7d746c", "#8f7a66", "#6f7a80"], slats=True, slab="#b9b0a4", out=1.15, frame="#f0efeb")
        put(way, f"Punktowiec, ul. Turystyczna {nr}", anchor, [(0, w, 0, 6.2, H), (a, b, 6.2, back, H)],
            [("front", 0, 3.6, 11.0, "w w", 0, dict(foot=0)), ("left", 0, 0, 6.2, "w P", 0), ("right", w, 0, 6.2, "P w", 0), ("left", a, 6.2, back, "w w s W", 1), ("right", b, 6.2, back, "W w W", 1), ("back", back, a, b, "W P W", 1)],
            look, f"{w} x {back} m, 16.1 m to the flat roof.",
            f"five storeys on a dark plinth, {'rose with a straw band' if nr == '10' else 'straw with a rose band'} across the third and fourth floors and the address painted on the end wall towards the street, steel balconies stacked at both street corners." + regular, prefab, more,
            stacks=[(w * .3, 9.5, 16.3), (w * .7, 9.5, 16.3)])

    twin(198310972, "10", [23.0096688, 53.8585105], 15.6, 1.7, 14.1, 16.8, rose, straw, "#e0d3a6")
    twin(198310969, "12", [23.0103107, 53.8582283], 16.0, 2.3, 14.5, 16.9, straw, rose, "#e6dcb6")

    # --- 6 and 8: four floors over a tall basement, the middle of the roof raised
    def step(way, nr, anchor, tops, wall, base, band, rail, seen, annex=None):
        f, m, r = tops
        parts = [(0, 15.2, .2, 5.6, dict(top=f, n=4, step=2.82, foot=round(f - .5 - 11.28, 2))), (0, 15.2, 5.6, 11.5, dict(top=m, n=4, step=2.82, foot=round(f - .5 - 11.28, 2))), (0, 15.2, 11.5, 16.9, dict(top=r, n=4, step=2.82, foot=round(f - .5 - 11.28, 2)))]
        foot = parts[0][4]["foot"]
        if annex:
            parts.append((15.2, 20.5, 0, 11.5, dict(top=2.9, n=1, step=2.5, foot=.4)))

        def more(o):
            around = (("front", .2, 0, 15.2), ("left", 0, .2, 16.9), ("right", 15.2, .2, 16.9), ("back", 16.9, 0, 15.2))
            for side, line, p, q in around:
                if band:
                    o.box(side, line, p, q, 0, .016, foot + 2.82, foot + 5.64, band)
                o.box(side, line, p, q, 0, .05, -.4, foot - .3, base)
                for c in (2.5, 7.5, 12.5) if side in ("front", "back") else (2.7, 8.1, 14.0):   # where the helper puts its small basement windows
                    if not (annex and side == "right" and c < 11.5) and not (side == "left" and 4.2 < c < 9.4):
                        pane(o, side, line, c - .6, c + .6, max(.6, foot - 2.0), foot - .8, "#f0efeb", out=.1)
            for side, line, p, q in (("left", 0, .4, 4.6), ("front", .2, 9.8, 15.0), ("back", 16.9, 9.8, 15.0)):
                o.box(side, line, p, q, 0, .03, foot - .25, (f if side != "back" else r) - .1, rail)
            for k in range(8):                                                           # the outside stair up to the entrance
                o.block(-1.6, 0, 4.9 + .34 * k, 5.3 + .34 * k, -.4, foot * (k + 1) / 8 - .05, "#a39b90")
            o.block(-1.6, 0, 7.6, 9.2, -.4, foot - .05, "#a39b90")
            o.block(-1.62, -1.55, 7.6, 9.2, foot + .9, foot + .97, "#6a4a42")
            for k in range(6):
                o.block(-1.61, -1.56, 5.0 + .8 * k, 5.05 + .8 * k, -.2, foot * min(1, (k + 1) / 4) + .95, "#6a4a42")
            leaf(o, "left", 0, 8.4, 1.2, foot, foot + 2.1, "#6a3a30")
            fence(o, -4, 21, -6, "#6f6258", "#8a7d70")
            if annex:
                for k in range(2):
                    o.box("front", 0, 15.6 + 2.45 * k, 17.8 + 2.45 * k, 0, .05, 0, 2.2, "#6a5a50")
        put(way, f"Blok, ul. Turystyczna {nr}", anchor, parts,
            [("front", .2, 0, 15.2, "W w W P", 0), ("left", 0, .2, 5.6, "w P", 0), ("left", 0, 5.6, 11.5, "w s", 1), ("left", 0, 11.5, 16.9, "W w", 2),
             ("right", 15.2, .2, 5.6, "w W", 0), ("right", 15.2, 5.6, 11.5, "w w", 1), ("right", 15.2, 11.5, 16.9, "W w", 2), ("back", 16.9, 0, 15.2, "P w W W", 2)],
            dict(wall=wall, plinth=base, rails=[rail, "#b9a58a", rail], slats=True, slab="#b9b0a4", out=1.2, frame="#f0efeb"),
            f"15.2 x 17 m, {f} m to the roof by the street and {m} m in the middle.", seen + regular, prefab, more, stacks=[(5, 8.5, m + .2), (10.5, 8.5, m + .2)])

    step(198310968, "6", [23.0086831, 53.8589589], (14.4, 15.9, 15.6), "#cbbda8", "#74483f", None, "#d8ccb8",
         "four floors over a tall basement in terracotta, plain beige plaster, steel balconies at the corner towards the lake.")
    step(198310974, "8", [23.0091116, 53.858764], (15.2, 17.2, 16.4), "#b5c9b4", "#7a4038", "#dfc0a0", "#dfb183",
         "four floors over a tall basement in dark red with a stair outside, pale green with a peach band and peach fields behind the balconies, a low garage on the side of the station.", annex=True)

    # --- 12A: the long white block on the bend
    new = "Built about 2018 to 2023: a new block in the pictures of 2023, its east end still under scaffolding in 2024."
    white, mist, ashen, dark = "#eeeeea", "#b4c6c8", "#77706c", "#3f4448"
    curve = [(0, 3.6), (11.6, 2.0), (24.4, .6), (48.9, 0), (61.1, .4), (67.5, 1.0), (79.5, 2.1), (91.0, 3.8)]
    rise, ground = 3.14, .45

    def bend(t):
        for (a, p), (b, q) in zip(curve, curve[1:]):
            if t <= b:
                return p + (q - p) * (t - a) / (b - a)
        return curve[-1][1]

    def rails(o, side, line, a, b, out, levels_, color=mist, ends=True):
        """Long balconies behind boards of frosted glass, under one another."""
        for y in levels_:
            o.box(side, line, a, b, 0, out, y - .2, y, "#dcdcd8")
            o.box(side, line, a, b, out - .05, out, y - .12, y + 1.05, color)
            if ends:
                for t in (a, b - .05):
                    o.box(side, line, t, t + .05, 0, out, y - .12, y + 1.05, color)

    def doors(o, side, line, a, b, levels_, n, frame="#4a4d50"):
        for y in levels_:
            for k in range(n):
                c = a + (b - a) * (k + .5) / n
                pane(o, side, line, c - .95, c + .95, y + (.05 if k % 2 == 0 else .8), y + 2.25, frame, panes=2)

    def shaft(o, side, line, a, b, top, deep=.0):
        """A stairwell: boards of grey-brown between broad landing windows, over a dark porch."""
        o.box(side, line, a, b, 0, .04, 0, top - .3, ashen)
        for k in range(int(top / .42)):
            o.box(side, line, a, b, .04, .05, .42 * k, .42 * k + .04, "#655f5b")
        m, w = (a + b) / 2, min(2.6, b - a - .6)
        for k in range(1, 5):
            y = ground + rise * k
            pane(o, side, line, m - w / 2, m + w / 2, y + .5, y + (1.9 if k < 4 else 2.9), dark, panes=3, out=.1)
        o.box(side, line, a, b, 0, 1.5, -.2, 2.9, "#5f5a57")
        o.box(side, line + (1.5 if side in ("back", "right") else -1.5), m - 1.3, m + 1.3, 0, .05, .1, 2.45, "#54646c")
        for t in (m - 1.3, m - .03, m + 1.24):
            o.box(side, line + (1.5 if side in ("back", "right") else -1.5), t, t + .06, .05, .08, .1, 2.45, dark)

    def pergola(o, a, b, d0, d1, y, along="t"):
        """The open steel frame along the edge of the roof."""
        n = round(((b - a) if along == "t" else (d1 - d0)) / 2.2)
        for k in range(n + 1):
            if along == "t":
                t = a + (b - a) * k / n
                o.block(t - .04, t + .04, d0, d1, y + .95, y + 1.03, ashen)
                o.block(t - .04, t + .04, d1 - .1, d1 - .02, y, y + 1.0, ashen)
            else:
                d = d0 + (d1 - d0) * k / n
                o.block(a, b, d - .04, d + .04, y + .95, y + 1.03, ashen)
        for q in ((d0, d1 - .08) if along == "t" else (a, b - .08)):
            o.block(*((a, b, q, q + .08) if along == "t" else (q, q + .08, d0, d1)), y + .95, y + 1.03, ashen)

    o = today._School(h)
    edges = [0, 5.2, 10.8, 14.2, 19.8, 25.4, 28.8, 34.4, 40.0, 43.4, 49.0, 54.6, 58.0, 63.6, 69.2, 72.6, 78.2, 84.2, 91.0]
    top, rear = ground + rise * 5 + .25, 15.2
    for k, (a, b) in enumerate(zip(edges, edges[1:])):                                   # each flat is its own step behind the bend
        wall_at = max(bend(a), bend(b)) + (1.9 if 0 < k < len(edges) - 2 else 2.2)
        p, q = (a + 2.0 if k == 0 else a), (b - 2.0 if k == len(edges) - 2 else b)
        o.body(p, q, wall_at, 13.9, top, plinth_m=.3, color=white)
        o.body(max(p, 2.4), min(q, 88.6), wall_at + 1.3, 13.2, top + 3.05, plinth_m=.3, color=white)
        o.block(max(p, 2.3), min(q, 88.7), wall_at + 1.1, 13.3, top + 3.05, top + 3.25, "#6f6d6a")
        n = 1 if q - p < 3.6 else 2
        for y in [ground + rise * j for j in range(5)] + [top]:
            for c in range(n):
                m = p + (q - p) * (c + .5) / n
                wide = min(1.15, (q - p) / n / 2 - .35)
                pane(o, "front", wall_at if y < top else wall_at + 1.3, m - wide, m + wide, y + (.1 if c == 0 else .75), y + 2.3, dark, panes=2)
        if k:                                                                            # the wall between two loggias
            o.block(a - .16, a + .16, bend(a) + .02, wall_at + .9, -.4, top, white)
        if b - a > 5 and k % 3 != 2:                                                     # a slim post in the middle of the wide ones
            m = a + (b - a) * .62
            o.block(m - .14, m + .14, bend(m) + .02, bend(m) + .34, -.4, top, white)
        for j in range(6):
            y = ground + rise * j if j < 5 else top
            for thick, color, inner in ((.42 if j else .9, white, 2.6),):
                plate_pts = [(a, -bend(a)), (b, -bend(b)), (b, -bend(b) - inner), (a, -bend(a) - inner)]
                put.plate(o, "front", 0, plate_pts, y - thick, y, color)
            if j or k % 2 == 0:
                put.plate(o, "front", 0, [(a + .16, -bend(a) - .04), (b - .16, -bend(b) - .04), (b - .16, -bend(b) - .1), (a + .16, -bend(a) - .1)], y + .06, y + 1.05, mist if (k * 2 + j) % 7 else "#e2e6e5")
                put.plate(o, "front", 0, [(a + .1, -bend(a) - .03), (b - .1, -bend(b) - .03), (b - .1, -bend(b) - .11), (a + .1, -bend(a) - .11)], y + 1.05, y + 1.1, "#8f989b")
    for side, line, at, sign in (("left", 0, 3.6, 1), ("right", 91.0, 3.8, -1)):          # the open corners run round to the ends
        edge = lambda t: (min(line, line + sign * t), max(line, line + sign * t))  # noqa: E731
        o.body(*edge(2.1), at + 4.6, 13.9, top, plinth_m=.3, color=white)
        for j in range(6):
            y = ground + rise * j if j < 5 else top
            o.block(*edge(2.2), at, at + 4.7, y - (.42 if j else .9), y, white)
            o.box(side, line, at, at + 4.6, -.1, -.04, y + .06, y + 1.05, mist)
        for d in (at, at + 2.4, at + 4.4):
            o.block(*edge(.34), d, d + .34, -.4, top, white)
        for j in range(5):
            y = ground + rise * j
            pane(o, side, line + sign * 2.0, at + 2.4, at + 4.2, y + .1, y + 2.3, dark, panes=2)
            pane(o, side, line, at + 6.4, at + 8.2, y + .8, y + 2.25, dark, panes=2)
    floors = [ground + rise * j for j in range(5)]
    for a, b in ((0, 6.3), (12.2, 30.7), (35.9, 55.1), (60.2, 78.8), (85.0, 91.0)):      # the side of the yard
        o.body(a, b, 13.7, rear, top, plinth_m=.3, color=white)
        n = 1 if b - a < 8 else 2
        for c in range(n):
            p, q = a + (b - a) * c / n + (.6 if n > 1 else .5), a + (b - a) * (c + 1) / n - (.6 if n > 1 else .5)
            doors(o, "back", rear, p, q, floors, 3 if n > 1 else 2)
            rails(o, "back", rear, p, q, 1.45, floors)
            o.box("back", rear, p - .1, q + .1, 0, 1.5, top - .25, top - .05, white)
    for a, b, line in ((6.3, 12.2, 17.4), (30.7, 35.9, 13.9), (55.1, 60.2, 13.9), (78.8, 85.0, 17.4)):
        if line > 16:
            o.body(a, b, 13.7, line, top + .6, plinth_m=.3, color=white)
            shaft(o, "back", line, a + 1.1, b - 1.1, top + .3)
        else:
            shaft(o, "back", line, a + .05, b - .05, top)
            for t in (a, b):                                                            # white fins on both sides of the recess
                o.block(t - .35, t + .35, 13.9, 15.9, -.4, top + .5, white)
    pergola(o, 1, 90, 13.3, 15.1, top)
    for t in (8, 26, 33, 46, 57.5, 70, 83):
        stack(o, t, 9.6, top + 3.2, top + 4.1, (.9, .6), "#d5d4d0")
    for a, b in zip(range(0, 90, 10), range(10, 100, 10)):                               # the fence follows the pavement
        d0 = max(bend(a), bend(min(b, 91))) - 5.2
        for y in (.15, .75, 1.3):
            o.block(a, b, d0 - .02, d0 + .02, y, y + .04, dark)
        for k in range(4):
            o.block(a + 2.5 * k - .03, a + 2.5 * k + .03, d0 - .03, d0 + .03, -.3, 1.4, dark)
        for k in range(25):
            o.block(a + .4 * k, a + .4 * k + .015, d0 - .01, d0 + .01, .1, 1.3, dark)
    add(o, 1029015188, "Biały blok na łuku ulicy, ul. Turystyczna 12A", [23.0113385, 53.8577878], [[2, 89, 5, 13.9], [0, 91, 6.2, 15.2], [6.3, 12.2, 13.9, 17.4], [78.8, 85, 13.9, 17.4]], dict(wall=white, roof="#6f6d6a", plinth="#c9c8c3"),
        "91 x 17.5 m, 16.4 m to the terraces and 19.6 m to the roof, read off the raw surface model.", "a long white block that follows the bend of the street: five floors of deep loggias with glass rails between white piers and a sixth set back behind a terrace; towards the yard long balconies of frosted glass and four stairwells in grey-brown boards." + regular, new, base=0.0)

    # --- the wing towards 1 Pułku Ułanów Krechowieckich and the lower link
    o = today._School(h)
    o.body(1.4, 15.4, .1, 29.5, top, plinth_m=.3, color=white)
    o.body(.1, 1.45, 7.1, 22.6, top, plinth_m=.3, color=white)
    o.body(3.2, 14.6, 2.6, 27.4, top + 3.05, plinth_m=.3, color=white)
    o.block(3.1, 14.7, 2.5, 27.5, top + 3.05, top + 3.25, "#6f6d6a")
    o.box("back", 29.5, 1.4, 15.4, 0, .02, .3, top - .02, "#f1efe2")
    for a, b, line, kind in ((.6, 3.2, 1.4, "w"), (3.4, 6.8, 1.4, "b"), (7.4, 9.6, .1, "w"), (10.2, 16.2, .1, "b"), (16.8, 19.0, .1, "w"), (19.2, 22.3, .1, "b"), (23, 25.4, 1.4, "b"), (26.2, 28.8, 1.4, "w")):
        if kind == "b":
            doors(o, "left", line, a, b, floors, 2 if b - a > 4 else 1)
            rails(o, "left", line, a, b, 1.35, floors)
        else:
            many(o, "left", line, ((a + b) / 2,), 1.5, [y + .8 for y in floors], 1.45, frame=dark)
    for a, b in ((1.0, 4.6), (8.2, 12.6), (19.4, 24.4)):
        doors(o, "right", 15.4, a, b, floors, 2 if b - a > 4 else 1)
        rails(o, "right", 15.4, a, b, 1.5, floors)
    many(o, "right", 15.4, (6.4, 18.2, 26.8), 1.3, [y + .8 for y in floors], 1.45, frame=dark)
    shaft(o, "right", 15.4, 13.4, 16.9, top)
    for t in (13.2, 17.1):
        o.box("right", 15.4, t - .2, t + .2, 0, .5, -.3, top + .4, white)
    for q in (3.4, 8.2, 13.0, 17.8, 22.6, 27.0):
        pane(o, "left", 3.2, q - .9, q + .9, top + .2, top + 2.4, dark, panes=2)
        pane(o, "right", 14.6, q - .9, q + .9, top + .2, top + 2.4, dark, panes=2)
    rails(o, "left", 1.4, .2, 29.3, .05, [top + .1], ends=False)
    pergola(o, 12.6, 15.3, 1, 29, top + 3.1, "d")
    for q in (6, 14, 22):
        stack(o, 8.5, q, top + 3.2, top + 4.1, (.9, .6), "#d5d4d0")
    add(o, 1191552932, "Białe skrzydło bloku, ul. Turystyczna 12A", [23.011012, 53.8579312], [[1.4, 15.4, .1, 29.5], [.1, 1.4, 7.1, 22.6]], dict(wall=white, roof="#6f6d6a", plinth="#c9c8c3"),
        "15.6 x 29.6 m, 16.4 m to the terrace and 19.5 m to the roof.", "the second wing of the white block: a blank end wall towards ul. 1 Pułku Ułanów Krechowieckich, stacks of glass balconies and one stairwell in grey-brown boards." + regular, new, base=0.0)
    o = today._School(h)
    o.body(1.6, 8.5, .3, 11.2, 14.7, plinth_m=.3, color="#dedbd0")
    for side, line, ts in (("left", 1.6, (3.0, 7.6)), ("right", 8.5, (3.0, 7.6))):
        many(o, side, line, ts, 1.3, [.45 + 2.85 * j + .8 for j in range(5)], 1.4, frame=dark)
    o.block(1.5, 8.6, .2, 11.3, 14.7, 14.95, "#6f6d6a")
    add(o, 1191552931, "Łącznik białych bloków, ul. Turystyczna 12A", [23.0108932, 53.8579817], [[1.6, 8.5, .3, 11.2]], dict(wall="#dedbd0", roof="#6f6d6a", plinth="#c9c8c3"),
        "about 7 x 11 m, 14.7 m to the flat roof.", "the lower link between the two wings, in cream." + hidden, new, base=0.0)

    GUGIK = next(s for e in E for s in e["sources"] if "GUGiK" in s["name"])
    for e in E:
        e["sources"] = [GUGIK, VIEW]
        e["params"] = mellow(e["params"])
    return E
