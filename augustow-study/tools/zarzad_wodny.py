"""The yard of the Water Board by the lock about 1935, read off a negative of the National Digital Archive (3/131/0/-/3/12) taken from the water to the north.

The camera was recovered from six points of the Water Board that still stands (tower, both gables, eaves): it lies 714 m east and 126 m north of the basilica,
about a metre above the yard, and puts all six within seven pixels of 1900. Everything below was then read off the picture with that camera and checked on the
aerial photographs of October 1944. Looked at, not copied."""
import math

import dawne_fronty
import rozebrane_ulice
from rajgrodzka import Pen
from widok import KY, O, colors

NOTE = ("Seen, not copied, on a negative of 1935-1936 in the National Digital Archive, taken from the water: place and size worked out from the perspective, give or take half a metre along the "
        "front and a metre in depth, and checked on the aerial photographs of October 1944. The walls turned away from the camera and all colours are estimated.")
GLASS, DARK = "#46525a", "#3a342d"
KX = 65660                                                                                    # the metres east in which the camera was worked out


def middle(corner, f, w, d):
    """The middle of a plan w x d whose front left corner is given in metres from the basilica."""
    return O[0] + (corner[0] - f[1] * w / 2 - f[0] * d / 2) / KX, O[1] + (corner[1] + f[0] * w / 2 - f[1] * d / 2) / KY


def unit(x, y):
    return x / math.hypot(x, y), y / math.hypot(x, y)


def stack(P, steps, color, **more):
    """A roof that grows steeper as it rises: one slab on another, each (height, t0, t1, d0, d1)."""
    for (y0, *a), (y1, *b) in zip(steps, steps[1:]):
        P.box(min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3]), y0, y1, color, shape="loft", axis="y", ends_m=[a, b], caps=[y0 == steps[0][0], False], **more)


def arch(P, a, b, mid, wide, low, high, color, out=.04, rise=.22):
    """An opening under a flat brick arch on the wall from a to b."""
    P.solid("panel", [a, b], 0, 1, color, line_m=[list(a), list(b)], reach_m=[0, out],
            outline_m=[[mid - wide / 2, low], [mid + wide / 2, low], [mid + wide / 2, high - rise], [mid + wide * .28, high - rise * .25], [mid, high], [mid - wide * .28, high - rise * .25], [mid - wide / 2, high - rise]])


def boathouse(ghost):
    W, D, f = 12.2, 5.5, (-.839, .545)
    brick, joint, tile, white = "#cdbb96", "#a8926c", "#7d7062", "#e9e3d3"
    P = Pen()
    front, left, back, right = ((0, 0), (W, 0)), ((0, D), (0, 0)), ((W, D), (0, D)), ((W, 0), (W, D))
    w0, w1, out = 8.0, 12.2, -3.4                                                             # the cross wing towards the water
    wing, cheek = ((w0, out), (w1, out)), ((w0, 0), (w0, out))
    P.box(w0, w1, out, .1, -.4, 4.0, brick, pattern="brick")
    m = D / 2
    stack(P, [(y, s, W - s * 1.3 if s > 0 else W - s, m - h, m + h) for y, s, h in ((3.95, -.5, 3.3), (4.5, .2, 2.62), (5.3, .8, 2.0), (6.4, 1.35, 1.45), (7.6, 1.8, 1.0))], tile)
    P.box(1.8, W - 2.34, m - 1.0, m + 1.0, 7.58, 9.2, tile, shape="tent", plan_m=[[1.8, m - 1], [W - 2.34, m - 1], [W - 2.34, m + 1], [1.8, m + 1]], ridge_m=[[1.8, m], [W - 2.34, m]])
    P.solid("panel", left, 0, 1, DARK, line_m=[[1.78, D], [1.78, 0]], reach_m=[0, .02], outline_m=[[m - .2, 8.25], [m + .2, 8.25], [m, 8.55]])
    c = (w0 + w1) / 2
    stack(P, [(y, c - h, c + h, out + s, m - .2) for y, s, h in ((3.95, -.5, 2.6), (4.5, .15, 1.9), (5.3, .6, 1.4), (6.35, .95, .9))], tile)
    P.box(c - .9, c + .9, out + .95, m, 6.33, 7.9, tile, shape="tent", plan_m=[[c - .9, out + .95], [c + .9, out + .95], [c + .9, m], [c - .9, m]], ridge_m=[[c, out + .95], [c, m]])
    P.solid("panel", wing, 0, 1, white, line_m=[[w0, out + .93], [w1, out + .93]], reach_m=[0, .02], outline_m=[[2.1 - .9, 6.35], [2.1 + .9, 6.35], [2.1, 7.92]])
    P.solid("panel", wing, 0, 1, DARK, line_m=[[w0, out + .9], [w1, out + .9]], reach_m=[0, .02], outline_m=[[1.88, 6.65], [2.32, 6.65], [2.28, 6.85], [2.1, 6.95], [1.92, 6.85]])
    for s in [.3 + 1.0 * k for k in range(8)]:                                                # rafter ends under the eaves
        P.box(s - .09, s + .09, -.42, .02, 3.72, 3.95, "#8f8878")
    for s in (.3, 1.3, 2.3, 3.3, 4.1):
        P.box(w0 + s - .09, w0 + s + .09, out - .42, out + .02, 3.72, 3.95, "#8f8878")
        P.box(-.42, .02, s + .6 - .09, s + .6 + .09, 3.72, 3.95, "#8f8878")
    arch(P, *front, 1.85, 1.6, -.1, 3.3, joint, .03)                                          # the tall gate of pale boards
    arch(P, *front, 1.85, 1.35, -.1, 3.18, "#c9c2b0", .06)
    P.on(*front, 1.835, 1.865, -.1, 3.15, "#8d8676", .08)
    for a in (1.35, 3.85):                                                                    # two small windows over two openings on the end by the trees
        arch(P, *left, a, 1.2, 2.2, 3.15, joint, .03)
        arch(P, *left, a, .95, 2.3, 3.05, white, .05)
        arch(P, *left, a - .22, .36, 2.36, 2.98, GLASS, .07, .1)
        arch(P, *left, a + .22, .36, 2.36, 2.98, GLASS, .07, .1)
    arch(P, *left, 1.35, 1.1, .7, 1.95, white, .05)
    arch(P, *left, 1.35, .9, .8, 1.85, GLASS, .07)
    arch(P, *left, 3.95, 1.1, -.1, 1.95, DARK, .05)
    arch(P, *wing, 2.2, 1.6, 1.2, 3.1, joint, .03)
    arch(P, *wing, 2.2, 1.4, 1.3, 3.0, white, .05)
    for a in (1.75, 2.2, 2.65):
        for y0, y1 in ((1.4, 2.25), (2.33, 2.86)):
            P.on(*wing, a - .18, a + .18, y0, y1, GLASS, .07)
    arch(P, *cheek, 1.7, 1.5, -.1, 3.1, joint, .03)
    arch(P, *cheek, 1.7, 1.25, -.1, 2.98, DARK, .05)
    for a in (3.0, 9.0):                                                                      # a guess: the side to the yard
        arch(P, *back, a, 1.2, 1.3, 2.9, white, .05)
        arch(P, *back, a, 1.0, 1.4, 2.8, GLASS, .07)
    P.box(2.5, 3.1, m - .35, m + .25, 8.3, 10.1, "#b9a98c", DARK, pattern="brick")
    P.box(2.42, 3.18, m - .43, m + .33, 9.95, 10.1, DARK)
    P.box(c - .17, c + .17, .6, .94, 7.3, 9.0, "#7a7264", DARK, shape="column")
    P.box(c - .26, c + .26, .51, 1.03, 8.55, 8.7, DARK, shape="column")
    return ghost(795, "Hangar na łodzie z cegły przy Zarządzie Wodnym (nie istnieje)", middle((745.1, 68.8), f, W, D), f, W, D, dict(
        colors=colors(brick, tile, plinth=joint), bodies=[dict(rect_m=[0, W, 0, D], height_m=4.0, plinth_m=.2, color=brick, pattern="brick")], roofs=[], stacks=[], blocks=P.blocks),
        "A small boathouse or workshop of pale brick under a very steep roof that curves out over the eaves, with a little gable at the top of each end, a cross wing towards the water, flat arches over "
        "the openings and a tall gate; what it was for is a guess. " + NOTE)


def workshop(ghost):
    """White panels in a dark timber frame: read along the front from its left corner."""
    W, D, f = 17.6, 9.0, unit(.622, .784)
    panel, beam, roof, E, R = "#e4dccb", "#5a4938", "#57524b", 3.35, 6.6
    open_to = 2.87                                                                            # an open bay under the same roof at the end by the Water Board
    front, left, back, right = ((0, 0), (W, 0)), ((open_to, D), (open_to, 0)), ((W, D), (open_to, D)), ((W, 0), (W, D))
    P, m = Pen(), D / 2
    stack(P, [(y, s, W - s, m - h, m + h) for y, s, h in ((E - .08, -.55, m + .55), (3.95, .05, m - .5), (R, 1.1, .03))], roof)
    bar = lambda wall, a, b, lo, hi: P.on(*wall, a, b, lo, hi, beam, .04)  # noqa: E731
    def brace(wall, a, lo, b, hi):  # noqa: E306
        P.solid("panel", wall, 0, 1, beam, line_m=[list(p) for p in wall], reach_m=[0, .035], outline_m=[[a - .08, lo], [a + .08, lo], [b + .08, hi], [b - .08, hi]])
    P.box(.02, open_to, .02, D - .02, -.5, .06, "#8f8673")                                      # the trodden floor of the bay
    for d in (.05, m - .08, D - .21):
        P.box(.05, .21, d, d + .16, -.3, E - .05, beam)
    for d in (.05, D - .21):
        P.box(.05, open_to, d, d + .16, E - .3, E - .12, beam)
    posts = [open_to, 3.4, 4.75, 5.1, 6.4, 6.85, 8.45, 11.9, 13.45, 13.95, 15.25, 16.6, W - .16]
    for wall, a0, a1, at in ((front, open_to, W, posts), (left, 0, D, [0, 1.5, 3.0, 4.4, 6.0, 7.5, D - .16]), (right, 0, D, [0, 1.5, 3.0, 4.4, 6.0, 7.5, D - .16]), (back, 0, W - open_to, [W - .16 - a for a in posts])):
        for a in at:
            bar(wall, a, a + .16, .05, E - .1)
        for y in (.05, 2.48, E - .22):
            bar(wall, a0, a1, y, y + .14)
    for a, lo, b, hi in ((3.65, 2.6, 4.6, 3.15), (6.25, 2.6, 5.4, 3.15), (7.1, .2, 7.55, 1.72), (8.3, .2, 7.85, 1.72), (8.7, 2.6, 9.7, 3.15), (11.75, 2.6, 10.7, 3.15), (12.2, .2, 12.55, 1.72), (13.3, .2, 12.95, 1.72), (13.35, 2.6, 12.4, 3.15), (15.15, 2.6, 14.3, 3.15)):
        brace(front, a, lo, b, hi)
    for wall in (left, right):
        for a, lo, b, hi in ((.3, .2, 1.4, 2.4), (D - .3, .2, D - 1.4, 2.4)):
            brace(wall, a, lo, b, hi)
    P.window(*front, 4.08, .95, 1.1, 2.35, 2, 3, panel, GLASS, panel)
    boards = lambda a, b, y: (P.on(*front, a, b, .05, y, "#6e5f4d", .05, pattern="timber_upright"), P.on(*front, a, b, 1.9, 2.0, beam, .07))  # noqa: E731
    boards(5.26, 6.34, 2.42)
    boards(8.6, 11.82, 2.48)
    P.on(*front, 10.19, 10.23, .05, 2.48, beam, .07)
    for a, b in ((7.0, 8.4), (12.1, 13.35), (15.5, 16.55)):
        P.window(*front, (a + b) / 2, b - a - .1, 1.82, 2.4, 4, 1, panel, GLASS, panel)
    P.on(*front, 14.1, 15.2, 2.1, 2.48, DARK, .05)
    for a in (3.0, 7.0, 11.0):                                                                # a guess: the back
        P.window(*back, a, 1.0, 1.2, 2.3, 2, 2, panel, GLASS, panel)
    eye = 10.0                                                                                # the eyebrow in the roof over the gate
    P.box(eye - 1.2, eye + 1.2, .95, 3.3, 4.2, 5.25, roof, shape="tent", plan_m=[[eye - 1.2, 1.05], [eye + 1.2, 1.05], [eye + .3, 3.3], [eye - .3, 3.3]], ridge_m=[[eye, 1.1], [eye, 3.1]])
    P.solid("panel", front, 0, 1, DARK, line_m=[[0, 1.06], [W, 1.06]], reach_m=[0, .03], outline_m=[[eye - .75, 4.4], [eye + .75, 4.4], [eye + .45, 4.8], [eye, 4.95], [eye - .45, 4.8]])
    P.box(4.8, 5.4, m - .2, m + .4, 6.0, 7.45, "#b7a78c", DARK, pattern="brick")
    P.box(4.72, 5.48, m - .28, m + .48, 7.32, 7.45, DARK)
    for t, y in [(13.6 + .52 * k, 0) for k in range(7)] + [(13.86 + .52 * k, .45) for k in range(6)] + [(14.64 + .52 * k, .9) for k in range(3)]:      # round timber before the wall, its ends to the water
        P.solid("panel", [(t, -3.4), (t + 1, -3.4)], 0, 1, "#b39a76", line_m=[[t, -3.4], [t + 1, -3.4]], reach_m=[-1.9, 0], outline_m=[[.25 * math.cos(math.radians(a)), y + .25 + .25 * math.sin(math.radians(a))] for a in range(22, 382, 45)])
    return ghost(796, "Warsztat z muru pruskiego przy Zarządzie Wodnym (nie istnieje)", middle((729.1, 45.0), f, W, D), f, W, D, dict(
        colors=colors(panel, roof, plinth="#8c877c"), bodies=[dict(rect_m=[open_to, W, 0, D], height_m=E, plinth_m=.05, color=panel)], roofs=[], stacks=[], blocks=P.blocks),
        "A low workshop of white panels in a dark timber frame, with a wide gate, a door and a row of high windows, and an open bay at one end, under a dark hipped roof with an eyebrow window and a chimney. " + NOTE)


def sheds(ghost):
    """The long row of the yard: one building of three sections on the aerial photographs, its far end just visible beyond the boathouse."""
    W, D, f = 49.0, 8.0, unit(28.0, 41.0)
    wall, roof, P = "#6d5f4e", "#5b554c", Pen()
    for t in (5.0, 12.5, 21.0, 29.0, 37.5, 44.5):
        P.box(t - 1.35, t + 1.35, -.08, .02, .05, 2.5, "#4c443a", pattern="timber_upright")
        for y in (.5, 1.95):
            P.box(t - 1.35, t + 1.35, -.13, -.07, y, y + .14, wall)
        P.box(t - .02, t + .02, -.12, -.07, .05, 2.5, "#3a342d")
    for t in (17.0, 33.4):
        P.box(t - .05, t + .05, -.1, 0, .05, 2.9, "#8c7c64")
    top = lambda a, b, r: dict(rect_m=[a, b, 0, D], kind="gable", ridge="parallel", eave_m=2.9, ridge_m=r, overhang_m=.35, color=roof, gable=wall, pattern="timber_upright", verge_m=.2)  # noqa: E731
    return ghost(797, "Długa szopa na placu Zarządu Wodnego (nie istnieje)", middle((798.0 - .6, 12.0 + 5.5), unit(28.0, 41.0), W, D), f, W, D, dict(
        colors=colors(wall, roof), bodies=[dict(rect_m=[0, W, 0, D], height_m=2.9, plinth_m=.1, color=wall, pattern="timber_upright")], roofs=[top(0, 17, 6.2), top(17, 33.4, 6.4), top(33.4, W, 6.2)], stacks=[], blocks=P.blocks),
        "One long building of three sections on the aerial photographs of October 1944 (exposures 639 and 640), which the model had as two short ones; its near end and its roof stand behind the boathouse on a negative "
        "of 1935-1936 (National Digital Archive). Place, length and the three sections are read; the boards, the gates and the heights are a guess by type.")


STROKES = {"E": [(0, 0, 0, 1), (0, 0, .6, 0), (0, .5, .5, .5), (0, 1, .6, 1)], "M": [(0, 0, 0, 1), (0, 1, .4, .35), (.4, .35, .8, 1), (.8, 1, .8, 0)], "I": [(0, 0, 0, 1)], "L": [(0, 1, 0, 0), (0, 0, .55, 0)],
           "J": [(.45, 1, .45, .15), (.45, .15, .25, 0), (.25, 0, 0, .15)], "A": [(0, 0, .35, 1), (.35, 1, .7, 0), (.13, .35, .57, .35)], "P": [(0, 0, 0, 1), (0, 1, .5, 1), (.5, 1, .5, .5), (.5, .5, 0, .5)],
           "T": [(0, 1, .7, 1), (.35, 1, .35, 0)], "R": [(0, 0, 0, 1), (0, 1, .5, 1), (.5, 1, .5, .5), (.5, .5, 0, .5), (.2, .5, .55, 0)]}


def steamer(ghost):
    """The paddle steamer at the bank before the yard: lengths along the side and heights over the water as read, half the width by the paddle boxes."""
    L, B, f = 24.6, 4.2, unit(.2234, .9747)
    white, grey, deck, P, m = "#f2efe6", "#9aa09c", "#a89878", Pen(), B / 2
    P.solid("prism", [(0, m), (.9, .9), (3.0, .2), (10.0, 0), (17.0, .1), (21.5, .8), (L, m), (21.5, B - .8), (17.0, B - .1), (10.0, B), (3.0, B - .2), (.9, B - .9)], -.3, .42, white, deck)
    P.solid("prism", [(17.6, .2), (21.5, .75), (L + .05, m), (21.5, B - .75), (17.6, B - .2)], .42, .72, white, deck)
    P.solid("prism", [(21.6, .8), (L + .07, m), (21.6, B - .8)], .72, 1.05, white, deck)
    P.solid("prism", [(-.03, m), (.9, .85), (3.0, .16), (10.0, -.04), (17.0, .06), (21.5, .76), (L + .04, m), (21.5, B - .76), (17.0, B - .06), (10.0, B + .04), (3.0, B - .16), (.9, B - .85)], -.3, -.12, "#6f5a4c")
    for a, b, h in ((2.6, 9.4, 1.8), (16.15, 21.85, 1.75)):                                   # the two cabins
        P.box(a, b, .5, B - .5, .4, h, white, "#dcd6c6")
        P.box(a - .1, b + .1, .4, B - .4, h, h + .07, "#e4dfd0")
    sides = ((lambda a, b, lo, hi, c, o=.05: P.box(a, b, .5 - o, .5, lo, hi, c)), (lambda a, b, lo, hi, c, o=.05: P.box(a, b, B - .5, B - .5 + o, lo, hi, c)))
    for on in sides:
        for mid, w in ((3.8, .95), (6.15, .95), (8.4, .95), (17.0, .85), (18.1, .85), (19.2, .9), (20.3, .85)):
            on(mid - w / 2 - .07, mid + w / 2 + .07, .7, 1.42, "#fbf9f2", .03)
            on(mid - w / 2, mid + w / 2, .76, 1.36, GLASS)
    for d0, d1, face in ((-.75, .05, -.75), (B - .05, B + .75, B + .75)):                      # the paddle boxes, round above
        ring = [(13.5 - 1.77 * math.cos(math.radians(k)), .44 + 1.12 * math.sin(math.radians(k))) for k in range(0, 181, 20)]
        for (a, y0), (b, y1) in zip(ring, ring[1:]):
            P.box(a, b, d0, d1, .3, max(y0, y1), white, shape="loft", axis="t", ends_m=[[d0, d1, .3, y0], [d0, d1, .3, y1]], caps=[False, False])
        P.box(10.9, 16.0, d0 + .1, d1 - .1, .3, 1.3, grey)
        line = [[0, face], [L, face]] if d0 < 0 else [[L, face], [0, face]]
        at = (lambda s: s) if d0 < 0 else (lambda s: L - s)
        def plate(points, color, out, line=line, at=at):  # noqa: E306
            P.solid("panel", line, 0, 1, color, line_m=line, reach_m=[0, out], outline_m=[[at(s), y] for s, y in points])
        for w in (12.95, 14.05):
            plate([(w - .17, .68), (w + .17, .68), (w + .17, 1.1), (w - .17, 1.1)], DARK, .03)
        plate([(13.31, .76), (13.69, .76), (13.69, 1.1), (13.31, 1.1)], "#8c3b34", .03)        # the board with the eagle
        plate([(13.4, .96), (13.5, .82), (13.6, .96), (13.58, 1.04), (13.42, 1.04)], "#f4f1e8", .045)
        turn = lambda a, r: (13.5 - r * 1.5 * math.cos(math.radians(a)), .44 + r * .95 * math.sin(math.radians(a)))  # noqa: E731
        for k in range(38, 142, 13):
            plate([turn(k, .84), turn(k + 13, .84), turn(k + 13, 1.1), turn(k, 1.1)], "#3b4a5c", .03)
        text = "EMILJA PLATER"
        sign = 1 if d0 < 0 else -1
        for k, letter in enumerate(text):
            angle = 90 + (k - (len(text) - 1) / 2) * 7.4 * sign
            (x, y), lean = turn(angle, .9), math.radians(90 - angle) * sign
            for s0, y0, s1, y1 in STROKES.get(letter, ()):
                u, v = [( (q[0] - .32) * .13, q[1] * .14) for q in ((s0, y0), (s1, y1))]
                u, v = [(q[0] * math.cos(lean) - q[1] * math.sin(lean), q[0] * math.sin(lean) + q[1] * math.cos(lean)) for q in (u, v)]
                long = math.hypot(v[0] - u[0], v[1] - u[1])
                n = ((u[1] - v[1]) / long * .012, (v[0] - u[0]) / long * .012)
                p = [(u[0] - n[0], u[1] - n[1]), (v[0] - n[0], v[1] - n[1]), (v[0] + n[0], v[1] + n[1]), (u[0] + n[0], u[1] + n[1])]
                plate([(x + q[0] * sign, y + q[1]) for q in p], "#f4f1e8", .045)
    P.box(10.9, 16.0, .1, B - .1, .3, .5, deck)
    P.box(11.5, 12.9, m - .24, m + .24, .5, 3.9, white, shape="loft", axis="y", ends_m=[[12.35, 12.72, m - .18, m + .18], [11.6, 11.97, m - .18, m + .18]], caps=[False, True])      # the funnel leans aft
    P.box(11.58, 12.02, m - .2, m + .2, 3.65, 3.92, "#3d3a37")
    P.box(13.9, 15.55, 1.0, B - 1.0, .5, 3.1, white, "#dcd6c6")                                # the wheelhouse
    P.box(13.8, 15.65, .9, B - .9, 3.1, 3.2, "#e4dfd0")
    for d0, d1 in ((.96, 1.0), (B - 1.0, B - .96)):
        for a in (14.05, 14.6, 15.15):
            P.box(a, a + .32, d0, d1, 2.25, 2.95, GLASS)
    for d in (1.3, 1.95, 2.6):
        P.box(15.55, 15.59, d, d + .4, 2.25, 2.95, GLASS)
        P.box(13.86, 13.9, d, d + .4, 2.25, 2.95, GLASS)
    P.box(16.2, 17.4, .9, B - .9, 1.8, 2.42, white, "#dcd6c6")
    P.box(15.05, 15.15, m - .06, m + .06, 1.8, 6.1, "#a3947b")
    P.box(17.0, 17.06, m - .03, m + .03, 1.8, 5.1, "#a3947b")
    P.box(16.9, 17.16, m - .13, m + .13, 3.55, 3.85, white)                                   # the lantern on the thin mast
    for a, b, y in ((2.7, 9.3, 1.87), (17.5, 21.75, 1.82)):                                   # rails on both cabins
        high = .32 if a < 9 else .6
        for d in (.55, B - .58):
            for h in (high, high / 2):
                P.box(a, b, d, d + .03, y + h - .03, y + h, "#8c877c")
            for k in range(7):
                s = a + (b - a) * k / 6
                P.box(s - .015, s + .015, d, d + .03, y, y + high, "#8c877c")
        P.box(b if a > 9 else a, (b if a > 9 else a) + .03, .55, B - .55, y + high - .03, y + high, "#8c877c")
    for s, d in ((20.0, .5), (20.6, B - .5)):                                                # lifebuoys on the rail
        for k in range(8):
            a, b = math.radians(45 * k), math.radians(45 * (k + 1))
            P.solid("panel", [(0, d), (L, d)], 0, 1, "#f4f1e8", line_m=[[0, d], [L, d]], reach_m=[-.04, .05], outline_m=[[s + r * math.cos(q), 2.2 + r * math.sin(q)] for r, q in ((.22, a), (.36, a), (.36, b), (.22, b))])
    P.box(.15, .2, m - .03, m + .03, .42, 2.9, "#a3947b")
    for a, b in (((23.0, .45), (23.35, .8)), ((23.35, .45), (23.0, .8))):                     # crossed anchors on the bow
        P.solid("panel", [(21.5, .76), (L, m)], 0, 1, DARK, line_m=[[21.5, .74], [L, m - .04]], reach_m=[0, .03],
                outline_m=[[(a[0] - 21.5) * 1.09 - .03, a[1]], [(a[0] - 21.5) * 1.09 + .03, a[1]], [(b[0] - 21.5) * 1.09 + .03, b[1]], [(b[0] - 21.5) * 1.09 - .03, b[1]]])
    return ghost(798, "Parowiec „Emilja Plater” przy brzegu Zarządu Wodnego (1935–1936)", middle((743.8, 89.3), f, L, B), f, L, B, dict(base_m=-.3,
        colors=colors(white, "#d9d4c5", trim=white), bodies=[dict(rect_m=[3.2, 9.5, .7, B - .7], height_m=1.75, color=white)], roofs=[], stacks=[], blocks=P.blocks),
        "The white paddle steamer moored before the yard, with her name on the paddle box, a leaning funnel, the wheelhouse and two cabins with rails on top. The far side is taken to be the same. " + NOTE)


# The bank before the yard, open on the negative: metres from the basilica. The long shed read there in October 1944 (roof G019) is not on it, so it came later.
CLEAR = [((700, 56), (726, 50), (741, 58), (755, 72), (752, 96), (700, 100))]


def houses(ghost):
    return [boathouse(ghost), workshop(ghost), sheds(ghost), steamer(ghost)]


def board(today):
    """The Water Board before the low wing was plastered anew: a boarded lean-to on the side of the water, a gabled dormer, one more chimney."""
    p = dict(dawne_fronty.older(today, rozebrane_ulice.PANELS))
    wood, grey = "#8a7c67", p["colors"]["roof"]
    mine = lambda b: not (b["rect_m"][0] >= 21 and (b["rect_m"][2] >= 19.5 or b["rect_m"][0] >= 27.8 and b["rect_m"][2] >= 16.9))  # noqa: E731   the windows and bands of today's return
    P = Pen()
    P.box(21.05, 28.14, 16.75, 20.16, -.5, 5.95, wood, pattern="timber_upright")
    P.box(28.14, 28.2, 18.0, 18.8, 4.3, 5.3, "#e6dfcf")
    P.box(28.2, 28.22, 18.08, 18.37, 4.38, 5.22, GLASS)
    P.box(28.2, 28.22, 18.43, 18.72, 4.38, 5.22, GLASS)
    P.box(24.45, 24.75, 20.16, 20.2, 5.1, 5.5, DARK)
    P.box(28.14, 28.16, 16.75, 17.9, 5.9, 6.6, wood, pattern="timber_upright", shape="panel", line_m=[[28.14, 16.75], [28.14, 20.16]], outline_m=[[0, 5.9], [3.41, 5.9], [0, 6.95]], reach_m=[-.1, .0])
    P.box(20.9, 28.4, 13.9, 20.5, 5.84, 8.15, grey, shape="tent", plan_m=[[20.9, 13.9], [28.4, 13.9], [28.4, 20.5], [20.9, 20.5]], ridge_m=[[20.9, 13.9], [28.4, 13.9]])
    P.box(15.95, 18.55, 12.0, 15.65, 6.6, 8.45, wood, pattern="timber_upright")
    P.box(16.35, 18.15, 15.65, 15.7, 6.95, 8.3, "#a39680", pattern="timber_upright")
    P.box(15.6, 18.9, 10.6, 16.1, 8.35, 9.75, wood, grey, shape="tent", plan_m=[[15.6, 10.6], [18.9, 10.6], [18.9, 16.1], [15.6, 16.1]], ridge_m=[[17.25, 10.6], [17.25, 16.1]])
    P.box(20.9, 21.4, 13.35, 13.85, 7.5, 10.3, "#e0d6bf", DARK)
    p["blocks"] = [b for b in p["blocks"] if mine(b)] + P.blocks
    roof = dict(p["roof"])
    roof["parts"] = [dict(r, verge_m=0) if r["rect_m"][2] == 10.69 else r for r in roof["parts"] if r["rect_m"][2] != 13.69]
    p["roof"] = roof
    p["chimneys"] = [dict(c, top_m=14.9) if c["t_m"] == 10.06 else c for c in p["chimneys"]]
    return p


BEFORE = {"247400029": (board, None, "A negative of 1935-1936 in the National Digital Archive shows it from the water: on that side the low wing had a lean-to of upright boards with a small window, where today's return is plastered and has "
          "large windows, and a gabled dormer and a thin chimney on the slope; the tower, both gables and the chimneys on the ridges were those of today. The sides that the picture does not show follow today's. ")}
