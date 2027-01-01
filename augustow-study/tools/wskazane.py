"""Places that a resident pointed out: the pavilion with the folded roof on Nowomiejska, a tobacco barn by Kwaśna and the yacht club in bare brick.

Names of shops are left out on purpose."""
from math import pi, sin

from rajgrodzka import Pen

YACHT_CLUB = "303728338"
YACHT_CLUB_OLD = ("Before the war the walls stood in bare brick: a photograph of 1938 in the National Digital Archive, seen on fotopolska.eu, shows brick wings with smooth pale frames round the windows, while the tower, "
                  "the round entrance and the stair drums are plastered. The shade of the brick is an estimate, the photograph is black and white. "
                  "A negative of 1936 in the same archive, taken from the harbour, shows no shop wing by the western drum: there was a low terrace with three doors for boats or cars, steps at its end, "
                  "and two long balconies with smooth parapets on the wall above; the aerial photographs of October 1944 show no such wing either. Place and size were worked out from the perspective, within about a metre; the door behind the balconies and the back of the terrace are guessed. "
                  "The rest is as today: ")


HARBOUR = 58.72                                                                                # the wall over the terrace, metres along the front


def yacht_club(params):
    """The form of 1938: brick wings, pale plaster on the tower, the drums and the entrance."""
    wall, brick, plaster = params["colors"]["wall"], "#c4a88c", "#e9e3d3"
    blocks = [dict(b, color=plaster) if b.get("color") == wall and b["from_m"] > -2 or b.get("color") == wall and b.get("shape") == "column" else dict(b, color=brick) if b.get("color") == wall else b
              for b in params["blocks"]]
    blocks = [b for b in blocks if not (b["rect_m"][1] > 59.4 and b["rect_m"][0] > 58.9 and b["rect_m"][3] < 22.2)]
    for k, b in enumerate(blocks):                                                              # the wall behind the wing that is gone: one plane, its windows with it
        t0, t1, d0, d1 = b["rect_m"]
        if 58.4 < t0 and t1 < 59.4 and 4.5 < d0 and d1 < 24.1:
            move = HARBOUR - (59.16 - .023 * ((d0 + d1) / 2 - 4.3))
            blocks[k] = dict(b, rect_m=[t0 + move, t1 + move, d0, d1])
    blocks += harbour_side(brick, plaster)
    params = dict(params, annexes=[dict(a, height_m=0, rect_m=[HARBOUR, *a["rect_m"][1:]]) if a["rect_m"][0] > 59 else dict(a, rect_m=[a["rect_m"][0], HARBOUR, *a["rect_m"][2:]]) if a["rect_m"][0] == 40 else a for a in params["annexes"]])
    grey, pale = params["colors"]["trim"], "#ddd6c6"
    blocks = [dict(b, color=pale) if b.get("color") == grey else b for b in blocks]
    return dict(params, walls="brick", colors=dict(params["colors"], wall=brick, trim="#ddd6c6"), blocks=blocks)


def harbour_side(brick, smooth):
    """The side to the harbour in 1936: a low terrace with three double doors standing open, and two long balconies above it."""
    P = Pen()
    low, top, dark, sash, glass, edge = -3.9, 1.72, "#3a332d", "#f4f1e7", "#434a4b", "#7a4a40"
    plan = [(58.5, 2.2), (59.65, 1.2), (63.2, 12.6), (64.0, 22.9), (58.7, 22.9)]
    P.solid("prism", plan, low, top, brick, "#8f887c", pattern="brick")
    P.solid("prism", [(58.5, 1.95), (59.72, .95), (63.45, 12.6), (64.25, 23.1), (58.7, 23.1)], top, top + .2, edge, "#8f887c")
    a, b = (59.65, 1.2), (63.2, 12.6)
    ux, uy = .297, .955
    for mid in (1.75, 5.55, 9.85):
        P.on(a, b, mid - 1.1, mid + 1.1, low, .42, smooth, .05)
        P.on(a, b, mid - .95, mid + .95, low, .3, dark, .07)
        for s in (-1, 1):                                                                     # the leaves stand open
            x, y = a[0] + ux * (mid + s * 1.0), a[1] + uy * (mid + s * 1.0)
            along, out = (-.88, .47) if s < 0 else (.5, .87)
            vx, vy = ux * along + uy * out, uy * along - ux * out
            leaf = ((x, y), (x + vx, y + vy))
            P.solid("prism", [(leaf[i][0] - vy * o, leaf[i][1] + vx * o) for i, o in ((0, -.03), (1, -.03), (1, .03), (0, .03))], -3.05, .3, "#ece7da")
            for line in (leaf, leaf[::-1]):
                for k in range(3):
                    P.on(*line, .14 + .26 * k, .34 + .26 * k, -.4, .1, glass, .045)
    ground = [(2.9, -2.86), (4, -2.68), (7, -2.38), (10, -2.08), (13, -1.79), (16, -1.48), (19, -1.19), (22.1, -.88)]      # the sandy yard where the shop wing stands today
    for (d0, y0), (d1, y1) in zip(ground, ground[1:]):
        P.box(60.5, 79.7, d0, d1, y0 - .6, y1, "#b3a186", shape="loft", axis="d", ends_m=[[60.5, 79.7, y0 - .6, y0], [60.5, 79.7, y1 - .6, y1]], caps=[True, True])
    for k in range(14):                                                                       # the steps up from the quay at the far end, behind a smooth cheek
        P.box(62.6, 63.9, 22.9 + .36 * k, 28.0, low if not k else -3.1 + .33 * k, -3.1 + .33 * (k + 1), "#a59f93")
    P.box(63.9, 64.15, 22.9, 28.0, low, 2.45, smooth, shape="loft", axis="d", ends_m=[[63.9, 64.15, low, -2.2], [63.9, 64.15, low, 2.45]], caps=[True, True])
    t = HARBOUR

    def pane(d, wide, y0, y1, rows):
        P.box(t - .1, t + .1, d - wide / 2, d + wide / 2, y0, y1, sash)
        P.box(t - .1, t + .125, d - wide / 2 + .09, d + wide / 2 - .09, y0 + .09, y1 - .09, glass)
        P.box(t - .1, t + .15, d - .03, d + .03, y0 + .09, y1 - .09, sash)
        for k in range(1, rows):
            y = y0 + (y1 - y0) * k / rows
            P.box(t - .1, t + .15, d - wide / 2 + .09, d + wide / 2 - .09, y - .025, y + .025, sash)
    pane(5.8, 1.5, 1.85, 3.35, 4)
    for d in (8.65, 11.2, 13.6, 16.3, 19.1):
        pane(d, .8, 2.45, 3.2, 1)
    for y0, y1 in ((4.0, 4.85), (7.4, 8.25)):
        P.box(58.7, 60.35, 7.0, 22.3, y0, y0 + .2, smooth)
        P.box(60.2, 60.35, 7.0, 22.3, y0 + .2, y1, smooth)
        for d in (7.0, 22.15):
            P.box(58.7, 60.2, d, d + .15, y0 + .2, y1, smooth)
        for y in (.1, .25):
            P.box(60.26, 60.3, 7.0, 22.3, y1 + y - .02, y1 + y + .02, dark)
    return P.blocks


def tobacco_barn(ghost, colors):
    """Stood until at least May 2013 in the meadow between Kwasna and Nadrzeczna."""
    W, L, n0, n1 = 7.3, 10.5, 1.25, 6.05
    board, dark, sheet = "#5f5046", "#463a33", "#6a625c"
    strips = []
    for k in range(5):                                             # planks nailed over the joints between the tiers
        strips.append(dict(side="front", from_m=n0 if k > 2 else .05, to_m=n1 if k > 2 else W - .05, low_m=(1.1, 2.15, 3.25, 4.55, 5.25)[k], high_m=(1.2, 2.25, 3.4, 4.65, 5.35)[k], color=("#85776a", "#4b4038")[k % 2], offset_m=.05))
    for side in ("left", "right"):
        strips += [dict(side=side, from_m=.05, to_m=L - .05, low_m=y, high_m=y + .1, color=dark, offset_m=.05) for y in (1.2, 2.3)]
    barn = ghost(50, "Suszarnia tytoniu przy Kwaśnej (rozebrana po 2013)", (22.976938, 53.848489), (.906, -.423), W, L, dict(
        colors=colors(board, sheet, dark, plinth="#6f675f"), base_m=-.3,
        bodies=[dict(rect_m=[0, W, 0, L], height_m=3.2, pattern="timber_upright", plinth_m=.15), dict(rect_m=[n0, n1, 0, L], height_m=5.5, pattern="timber_upright", plinth_m=.15)],
        roofs=[dict(rect_m=[n0, n1, 0, L], kind="gable", ridge="perpendicular", eave_m=5.6, ridge_m=7.5, overhang_m=.3, verge_m=.3, gable=board, pattern="timber_upright"),
               ],
        stacks=[dict(side="front", kind="window", at_m=W / 2, width_m=.7, height_m=.55, sill_m=4.75, levels=[0]), dict(side="right", kind="door", at_m=2.0, width_m=1.9, height_m=2.4, sill_m=.1, color=dark)],
        paint=strips,
        blocks=[dict(rect_m=[a, b, -.3, L + .3], from_m=2.9, to_m=4.3, color=sheet, shape="loft", axis="t", caps=[True, True], ends_m=ends)
                for a, b, ends in ((-.35, n0 + .02, [[-.3, L + .3, 3.02, 3.16], [-.3, L + .3, 4.12, 4.26]]), (n1 - .02, W + .35, [[-.3, L + .3, 4.12, 4.26], [-.3, L + .3, 3.02, 3.16]]))]),
        "A barn for drying tobacco: black weathered upright boards, a tall middle and two lower sides under lean-to roofs. Pointed out by a resident; read off Street View of May 2013 from two spots on Kwasna, which also give its "
        "place to within a few metres; in August 2024 only a heap of beams was left. Its age is not known; it is taken to be older than the war by its form.")
    barn["entry"]["sources"][0].update(name="Google Street View, ul. Kwaśna, May 2013", url="https://www.google.com/maps/", license="Consulted as reference")
    return barn


def houses(h, today):
    """The row of small shops with the zigzag roof between Nowomiejska 1 and 3."""
    kit = today._row_kit(h, "ul. Nowomiejska", {"3": (247011212, 22.98141, 53.84596)}, {})
    (_School, E, add, pane, leaf, stack, lean, slope, skylight, flight, many, balcony, stairs, tilt, white, brown, red_brick, steel, black, door_wood, cube, log, low_age, late, new, shell, wing, wins, rest,
     attic, creeper, panels, slots, terrace, put, unseen, dom) = kit
    brace = today._brace
    o = _School(h)
    pink, green, wine, sheet, grey = "#dcb5a6", "#9fcbb0", "#9a746f", "#47806c", "#77746e"
    W = 21.0
    o.body(0, W, 0, 9.3, 5.0, plinth_m=.15, color=pink)
    o.body(2.5, W, 9.2, 14.7, 3.5, plinth_m=.15, color="#d5cdbf")

    for a, b, d0, d1, y0, y1 in ((0, W, 0, 9.4, 5.3, 4.2), (2.4, W, 9.4, 14.8, 4.15, 3.6)):      # the nearly flat roof falling to the yard
        o.block(a, b, d0, d1, y1 - .25, y0, grey, grey)
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[a, b, 3.4, y0], [a, b, 3.4, y1]], caps=[True, True])
    n, out, foot, tip, top = 12, 1.75, 3.3, 4.25, 5.36                                           # twelve folds, peaks every 3.5 m
    for k in range(n):
        a, b = W * k / n, W * (k + 1) / n
        ya, yb = (tip, foot) if k % 2 == 0 else (foot, tip)
        for s in range(10):
            f, g = s / 10, (s + 1) / 10
            c = (f + g) / 2
            p, q = ya + (top - ya) * c, yb + (top - yb) * c
            d0, d1 = -out + (out + .15) * f, -out + (out + .15) * g
            o.block(a, b, d0, d1, min(p, q) - .25, max(p, q), sheet, sheet)
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[d0, d1, p - .25, p], [d0, d1, q - .25, q]], caps=[True, True])
        brace(o, "front", -out, a, b, ya - .2, yb - .2, "#f1f0ec", .2, .06)
        o.block(a, b, -out + .12, -out + .2, foot - .2, tip - .1, "#34403f", "#34403f")
        o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[-out + .12, -out + .2, foot - .2, ya - .1], [-out + .12, -out + .2, foot - .2, yb - .1]], caps=[True, True])
    o.block(0, W, -out + .1, 0, foot - .25, foot - .15, "#e5e2da", "#e5e2da")
    for k in range(42):                                                                         # the painted waves under the windows and below the eaves
        a, b = W * k / 42, W * (k + 1) / 42
        wave = lambda t, base, high, long, shift: base + high * sin(2 * pi * t / long + shift)  # noqa: E731
        for low, high, color, lift, spec in ((.1, None, wine, .02, (.62, .28, 7.0, .4)), (None, 3.08, green, .02, (2.72, .2, 5.4, 1.2))):
            p, q = wave(a, *spec), wave(b, *spec)
            e0, e1 = ((low, p), (low, q)) if high is None else ((p, high), (q, high))
            o.block(a, b, -lift, .05, min(e0[0], e1[0]), max(e0[1], e1[1]), color, color)
            o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[-lift, .05, *e0], [-lift, .05, *e1]], caps=[True, True])
    for a, b in ((1.3, 2.7), (4.7, 6.1), (8.3, 10.4), (13.0, 15.4), (17.9, 20.2)):
        pane(o, "front", -.02, a, b, 1.15, 2.65, white, panes=2 if b - a < 2 else 3)
    for a, b in ((3.3, 4.3), (6.6, 7.8), (11.0, 12.3), (16.0, 17.3)):
        leaf(o, "front", -.02, (a + b) / 2, b - a - .2, .12, 2.4, "#4a555b", white)
    many(o, "right", W, [3.0, 7.0], 1.0, [1.8], .7, white)
    many(o, "back", 14.7, [5, 10, 15], 1.0, [1.8], .7, white)
    stack(o, 8.2, 12.6, 3.4, 5.2, (.5, .5), "#8f8a83")
    stack(o, 10.0, 13.2, 3.4, 4.8, (.5, .5), "#8f8a83")
    o.main, o.size = (0, W, 0, 14.7), "21.0 x 14.7 m, nearly flat roof from 5.3 m at the street to 3.6 m in the yard, a folded canopy 1.8 m deep in front."
    put(o, "3", "Pawilon z zygzakowatym dachem", pink, sheet, wine, "a row of five small shops under a folded green sheet canopy, its white edge running up and down over dark triangles; pink walls with painted waves in wine and green, "
        "white doors and windows in turn.", "the front, September 2024.", "1980 to 2000 by its form.")
    for e in E:
        e["name"] = "Pawilon z zygzakowatym dachem, ul. Nowomiejska 3"
    return E


ORGANIST, PRESBYTERY = "440044861", "384184542"
OLD_HOUSES = (ORGANIST, PRESBYTERY)
STREET_VIEW = [dict(name="Google Street View, ul. Studzieniczna, July 2012 and August 2024 (visual reference only, not redistributed)", url="https://www.google.com/maps", license="Google terms", date="2026-12-19", status="Consulted as reference")]


def organist_before(p):
    """Studzieniczna 9 as it stood until 2023: dark boards under galvanised sheet."""
    from rozebrane_ulice import Timber
    dark, sheet, gold, grey = "#6b5145", "#949b9e", "#b98f50", "#9a8f83"
    h = Timber((0, 21.0, 1.2, 8.2), 3.35, 7.4, dark, sheet, "half_hip", trim=gold, plinth=.35, hip=.72)
    h.skirt(1.1, "#8d6c50", ("front", "left", "right"), "#85735f")
    h.corners("#54413a")
    for t in (2.1, 4.6, 10.0, 16.7, 19.3):
        h.window("front", t, 1.25, 2.8, 1.0, gold, gold, rows=(.7,), border=.16)
    d0 = 1.2
    h.stacks.append(dict(side="front", kind="door", at_m=7.0, width_m=1.05, height_m=2.4, sill_m=.45, color="#c9962f"))
    h.on("front", 6.35, 6.47, .45, 2.95, gold, .1)
    h.on("front", 7.53, 7.65, .45, 2.95, gold, .1)
    h.on("front", 6.35, 7.65, 2.85, 2.98, gold, .1)
    h.bar(5.8, 8.2, d0 - 1.25, d0, .05, .4, grey)                                # the open porch on two posts with its benches
    h.bar(6.3, 7.7, d0 - 1.6, d0 - 1.25, .05, .22, "#a9a49b")
    for t in (5.9, 8.1):
        h.bar(t - .07, t + .07, d0 - 1.2, d0 - 1.06, .4, 2.6, "#6d5242")
        h.bar(t - .04, t + .04, d0 - 1.1, d0, 1.05, 1.13, "#6d5242")
        h.bar(t - .18, t + .18, d0 - 1.0, d0 - .05, .75, .8, grey)
    h.roofs.append(dict(rect_m=[5.6, 8.4, d0 - 1.35, d0 + 1.0], kind="gable", ridge="perpendicular", eave_m=2.6, ridge_m=3.35, overhang_m=.15, verge_m=[.1, 0.0], color="#75625a", gable="#6d5242", pattern="timber_upright"))
    p0 = h.porch(12.4, 14.7, 1.2, 2.55, grey)                                       # the glazed vestibule of grey boards
    h.glazed("front", 12.5, 13.05, 1.15, 2.4, p0, 1, 3, grey, .09)
    h.glazed("front", 13.1, 14.0, 1.2, 2.4, p0, 2, 2, "#8a7f74", .1)
    h.glazed("front", 14.05, 14.6, 1.15, 2.4, p0, 1, 3, grey, .09)
    for x in (12.4, 14.7):
        h.glazed("left" if x < 13 else "right", .12, 1.1, 1.1, 2.4, x, 3, 2, grey, .09)
    h.roofs.append(dict(rect_m=[12.4, 14.7, p0, d0 + 1.0], kind="gable", ridge="perpendicular", eave_m=2.6, ridge_m=3.45, overhang_m=.28, verge_m=[.25, 0.0], color="#9aa0a1", gable="#b07c50", pattern="timber_upright"))
    h.bar(13.0, 14.1, p0 - .5, p0, .02, .2, "#a9a49b")
    for d in (3.1, 5.4):
        h.window("right", d, 1.25, 2.8, .95, WHITE_PAINT, WHITE_PAINT, rows=(.7,))
        h.window("left", d, 1.25, 2.8, .95, gold, gold, rows=(.7,))
    for side in ("left", "right"):
        h.window(side, 4.7, 4.3, 5.4, .85, "#6d5242", "#5d463a", rows=(.5,))
    for t in (3, 8, 19):
        h.window("back", t, 1.25, 2.8, 1.0, gold, gold)
    h.wing(13.4, 17.4, 1.8, 2.6, 3.5, dark, sheet)
    for t, w, over in ((6.9, .3, .25), (11.2, .4, .75), (16.6, .5, 1.05)):
        h.chimney(t, 4.7, "#b06049", w, .35, over)
    h.bar(6.6, 7.25, 1.6, 1.62, 3.7, 3.72, "#a37358")
    for k in range(34):                                                               # weathered pickets, then the iron fence of the parish
        h.bar(-.9 + .19 * k, -.77 + .19 * k, -.45, -.41, -.1, 1.05 - .04 * (k % 2), "#8b7f72")
    for a, b in ((8.4, 12.2), (14.9, 22.5)):
        for y in (.25, .95):
            h.bar(a, b, -.45, -.41, y, y + .05, "#b3aea2")
        for k in range(int((b - a) / .2)):
            h.bar(a + .2 * k, a + .2 * k + .03, -.45, -.42, .1, 1.15, "#b3aea2")
    return h.params("front")


WHITE_PAINT = "#ece9e1"


def presbytery_before(p):
    """The wooden presbytery that burned down in the night of 23 October 2021."""
    from rozebrane_ulice import Timber
    board, sheet, red, pale = "#c39a6c", "#8d6f68", "#8f4638", "#dcc39b"
    h = Timber((0, 17.5, 1.8, 11.9), 3.5, 8.6, board, sheet, "half_hip", trim="#6e4436", gable=pale, plinth=.5, hip=.72)
    h.corners("#8a5a40")
    for t in (1.9, 11.0, 14.6):
        h.window("front", t, 1.3, 2.7, 1.35, "#6e4436", "#5c4a42", rows=())
    for d in (4.4, 6.9, 9.4):
        h.window("left", d, 1.3, 2.7, .95, "#6e4436", "#5c4a42", rows=())
        h.window("right", d, 5.0 if d == 6.9 else 1.3, 6.2 if d == 6.9 else 2.7, .9, "#6e4436", "#5c4a42", rows=())
    for d in (5.8, 8.0):
        h.window("left", d, 4.8, 6.1, .8, "#6e4436", "#5c4a42", rows=())
    for t in (2.5, 6.5, 10.5, 14.5):
        h.window("back", t, 1.3, 2.7, 1.2, "#6e4436", "#5c4a42", rows=())
    a, b = 4.4, 8.3
    p0 = h.porch(a, b, 1.8, 3.2, red, "timber_upright", .5)                         # the glazed veranda under the loggia
    h.glazed("front", a + .1, a + 1.25, 1.3, 2.75, p0, 2, 3, WHITE_PAINT, .05)
    h.glazed("front", b - 1.25, b - .1, 1.3, 2.75, p0, 2, 3, WHITE_PAINT, .05)
    h.glazed("front", a + 1.45, b - 1.45, 1.35, 2.75, p0, 2, 2, red, .16)
    for s, x in (("left", a), ("right", b)):
        h.glazed(s, .15, 1.7, 1.3, 2.75, x, 3, 3, WHITE_PAINT, .05)
    for k in range(4):
        h.bar(a + .6, b - .6, p0 - .35 * (4 - k), p0, -.2, .12 * (k + 1), "#a79f95")
    h.bar(a - .35, b + .35, p0 - .4, 1.9, 3.2, 3.36, sheet)
    h.bodies.append(dict(rect_m=[a, b, 2.9, 7.0], height_m=6.0, plinth_m=.5, color=board, pattern="timber"))      # the loggia
    h.glazed("front", a + .5, a + 1.7, 3.6, 5.6, 2.9, 2, 1, "#5c4a42", .08)
    h.glazed("front", b - 1.7, b - .5, 3.6, 5.6, 2.9, 2, 1, "#5c4a42", .08)
    for t in (a + .06, b - .06):
        h.bar(t - .07, t + .07, .12, .26, 3.36, 5.9, "#6e4436")
        for d in (1.0, 1.9, 2.8):
            h.bar(t - .04, t + .04, d - .04, d + .04, 3.36, 4.35, "#7a4436")
        h.bar(t - .05, t + .05, .15, 2.9, 4.3, 4.4, "#7a4436")
        h.bar(t - .05, t + .05, .15, 2.9, 3.75, 3.83, "#7a4436")
    for y in (3.5, 3.9, 4.3):
        h.bar(a, b, .14, .22, y, y + .09, "#7a4436")
    for k in range(8):
        h.bar(a + (b - a) * k / 7 - .04, a + (b - a) * k / 7 + .04, .13, .23, 3.36, 4.35, "#7a4436")
    h.roofs.append(dict(rect_m=[a, b, .1, 6.6], kind="hip", ridge="perpendicular", eave_m=5.95, ridge_m=7.5, overhang_m=.45, color="#8a7572"))
    h.outline.append([17.5, 21.3, 3.9, 9.3])
    h.bodies.append(dict(rect_m=[17.5, 21.3, 3.9, 9.3], height_m=3.2, plinth_m=.5, color=board, pattern="timber"))
    h.roofs.append(dict(rect_m=[17.0, 21.3, 3.9, 9.3], kind="half_hip", ridge="parallel", eave_m=3.2, ridge_m=6.3, overhang_m=.4, hip_from=.6, color="#80594f", gable=board, pattern="timber_upright"))
    for t in (7.4, 12.6):
        h.chimney(t, 6.85, "#b5654c", .42, .4, .7)
    return h.params("front")


BEFORE = {
    YACHT_CLUB: (yacht_club, None, YACHT_CLUB_OLD),
    ORGANIST: (organist_before, "Dawna organistówka w Studzienicznej, ul. Studzieniczna 9",
               "The organist's house (so called by a resident; the city calls it the parish house and keeps it in its list of monuments) before it was rebuilt from 2024: dark weathered boards, golden window frames, galvanised sheet with clipped "
               "gables, an open porch by a yellow door and a glazed vestibule. Read off Street View of July 2012 and press photographs of 2023 (looked at, not copied). Heights are estimates from the perspective; its age is not published, before 1940 by its look. Today: "),
    PRESBYTERY: (presbytery_before, "Stara drewniana plebania w Studzienicznej (spłonęła w 2021)",
                 "The wooden presbytery that burned down in the night of 23 to 24 October 2021 (parish chronicle, Polsat News), as Street View of July 2012 shows it from the road: golden boards under brown sheet, a red-brown glazed veranda with a loggia above "
                 "and a lower wing at the side. The plan follows today's house on the same spot, heights are estimates. The register lists a presbytery of the 19th century; when the loggia came is not known. Today: "),
}


def organist_today(h, kit, put_name):
    (_School, E, add, pane, leaf, stack, *_rest) = kit
    o = _School(h)
    wood, sheet, beam, pale = "#b58a5e", "#8d5a4c", "#a87848", "#efece4"
    W, f, r, top = 21.0, 1.2, 11.7, 6.0
    o.body(0, W, f, r, 4.3, plinth_m=.5, color=wood, pattern="timber")
    o.body(0, W, 5.2, r, 6.7, plinth_m=.5, color=wood, pattern="timber")
    for t, line in ((0, [[0, r], [0, f]]), (W, [[W, f], [W, r]])):
        ys = [(r, 4.2), (r, 6.75), (8.9, 7.95), (4.6, 7.95), (f, 4.6), (f, 4.2)]
        at = (lambda d: r - d) if t == 0 else (lambda d: d - f)
        pts = [[round(at(d), 2), y] for d, y in ys]
        o.block(t - .05, t + .05, f, r, 4.2, 7.95, wood, wood)
        o.j.blocks[-1].update(shape="panel", line_m=line, outline_m=pts if t == 0 else pts[::-1], reach_m=[-.05, .05])
    a, b = -.65, W + .65
    for d0, d1, e0, e1 in ((.45, 4.6, (a, b, 4.1), (a, b, 8.2)), (4.6, top, (a, b, 8.2), (1.1, W - 1.1, 9.6)), (top, 8.9, (1.1, W - 1.1, 9.6), (a, b, 8.2)), (8.9, 12.3, (a, b, 8.2), (a, b, 6.75))):
        o.block(a, b, d0, d1, min(e0[2], e1[2]) - .2, max(e0[2], e1[2]), sheet, sheet)
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[e0[0], e0[1], e0[2] - .2, e0[2]], [e1[0], e1[1], e1[2] - .2, e1[2]]], caps=[True, True])
    for t0, t1, e0, e1 in ((a, 1.1, (4.6, 8.9, 8.2), (top - .02, top + .02, 9.6)), (W - 1.1, b, (top - .02, top + .02, 9.6), (4.6, 8.9, 8.2))):
        o.block(t0, t1, 4.6, 8.9, 8.0, 9.6, sheet, sheet)
        o.j.blocks[-1].update(shape="loft", axis="t", ends_m=[[e0[0], e0[1], e0[2] - .2, e0[2]], [e1[0], e1[1], e1[2] - .2, e1[2]]], caps=[True, True])
    put_name["gablet"](o, 8.6, 12.4, 1.9, 6.3, 4.4, 6.95, 8.15, wood, sheet, .75, pattern="timber")
    for c in (9.6, 11.4):
        pane(o, "front", 1.9, c - .5, c + .5, 5.5, 6.6, pale, casing=beam)
    for c in (2.1, 4.4, 11.0, 16.7, 19.2):
        pane(o, "front", f, c - .55, c + .55, 1.35, 2.95, pale, casing=beam)
    for c in (6.9, 14.1):
        leaf(o, "front", f, c, 1.1, .5, 2.8, "#8a5c3a", beam)
        o.block(c - 1.3, c + 1.3, f - 1.5, f, -.3, .5, "#b3aca1", "#c0b9ad")
        o.block(c - .8, c + .8, f - 1.85, f - 1.5, -.3, .22, "#b3aca1", "#c0b9ad")
        for s in (-1.15, 1.15):
            for d in (f - 1.4, f - .1):
                o.block(c + s - .08, c + s + .08, d - .08, d + .08, .5, 3.1, beam)
        put_name["gablet"](o, c - 1.3, c + 1.3, f - 1.5, f + .8, 2.95, 3.1, 3.85, beam, sheet, .3, pattern="timber")
    for side, line in (("left", 0), ("right", W)):
        for d in (4.3, 8.2):
            pane(o, side, line, d - .55, d + .55, 1.35, 2.95, pale, casing=beam)
            pane(o, side, line, d + .1, d + 1.1, 5.0, 6.4, pale, casing=beam)
    for c in (3, 7, 14, 18):
        pane(o, "back", r, c - .55, c + .55, 1.35, 2.95, pale, casing=beam)
        pane(o, "back", r, c - .55, c + .55, 4.7, 6.1, pale, casing=beam)
    stack(o, 7.6, 6.6, 8.6, 10.4, (.8, .6), "#a35f4a")
    o.size = "21.0 m along the road, front eaves 4.4 m, ridge 9.6 m, the roof coming down less steeply at the back to 6.8 m, a dormer 8.1 m high."
    return o, wood, sheet
