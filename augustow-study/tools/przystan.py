"""The harbour of the Officers' Yacht Club in 1936: timber quays in two steps round the basin, short jetties between the berths, sailing boats under white covers.

Read off a negative of 1936 in the National Digital Archive (the one that wskazane.py uses for the terrace), taken from a boat on the lake: the camera was recovered from six
points of the house and seven corners of the quays, it lies about three metres above the water off the western arm. The aerial photographs of October 1944 (exposures 640 and 151)
show the same basin with its two arms, the opening between them and a row of short jetties on either side; it is still there, so its plan is the one on the map. Looked at, not copied."""
import math

from rajgrodzka import Pen
from widok import KY, O, colors

KX = 65660                                                         # the metres east in which the camera was worked out
CORNER = (1799.2, 2099.1)                                          # the lake end of the western bank, metres from the basilica
OUT = (-.1746, -.9846)                                             # towards the lake
RIGHT = (-OUT[1], OUT[0])
W, D = 31.0, 43.0                                                  # the plan stays clear of the terrace of the club, the eastern arm reaches beyond it
PLANKS, EDGE, LOG, DARK, ROPE = ("#c9c0ab", "#bfb59f"), "#aa9d84", "#98896f", "#3f3930", "#ece7d9"
WHITE, CLOTH, SPAR = "#f1eee4", "#e6e1d3", "#a3875f"


def metres(t, d):
    return CORNER[0] + RIGHT[0] * t - OUT[0] * d, CORNER[1] + RIGHT[1] * t - OUT[1] * d


# No tree of today and no garden on the quays, the basin and the open bank behind them.
CLEAR = [tuple(metres(*p) for p in ((-3.5, -2), (41, -2), (41, 18.5), (32.5, 18.5), (32.5, 46), (-1, 46), (-3.5, 20)))]


def deck(P, t0, t1, d0, d1, top=1.1):
    """Long planks side by side on a beam."""
    along, wide = (t1 - t0 >= d1 - d0), min(t1 - t0, d1 - d0)
    n = max(1, round(wide / .42))
    for k in range(n):
        a, b = wide * k / n + .012, wide * (k + 1) / n - .012
        r = (t0, t1, d0 + a, d0 + b) if along else (t0 + a, t0 + b, d0, d1)
        P.box(*r, top - .07, top, PLANKS[k % 2])
    P.box(t0 + .04, t1 - .04, d0 + .04, d1 - .04, -.9, top - .09, DARK)


def face(P, axis, at, way, a, b, step=True, buffers=True):
    """The side to the water from a to b: an edge beam, a round log under it, then a narrow lower step with white rope buffers. `way` is +1 or -1, the side where the water lies."""
    def box(s0, s1, o0, o1, y0, y1, color):
        o0, o1 = at + way * o0, at + way * o1
        P.box(*((s0, s1, o0, o1) if axis == "t" else (o0, o1, s0, s1)), y0, y1, color)
    box(a, b, .0, .07, .84, 1.07, EDGE)
    box(a, b, .0, .1, .53, .76, LOG)
    if step:
        box(a, b, .1, .78, .42, .49, PLANKS[0])
        box(a, b, .7, .8, .2, .42, EDGE)
        for k in range(int((b - a - .8) / 2.8) + 1 if buffers else 0):
            s = a + .7 + 2.8 * k
            box(s - .3, s + .3, .8, .98, .2, .4, ROPE)
            box(s - .06, s + .06, .79, .9, .15, .46, ROPE)
    else:
        box(a, b, .0, .07, .2, .42, LOG)


def jetty(P, t0, t1, d):
    P.box(t0, t1, d - .42, d - .01, .62, .7, PLANKS[0])
    P.box(t0, t1, d + .01, d + .42, .62, .7, PLANKS[1])
    for e in (-.42, .34):
        P.box(t0, t1, d + e, d + e + .08, .42, .6, EDGE)
    for t in (t0 + .25, t1 - .4):
        for e in (-.33, .18):
            P.box(t, t + .15, d + e, d + e + .15, -.9, .6, DARK)


def boat(P, t, d, turn, L, B, hull=WHITE, cover=None, mast=0.0, boom=False):
    """A boat with its middle at t, d and its bow `turn` degrees from the long direction of the western arm."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    at = lambda u, v: (t + u * c - v * s, d + u * s + v * c)  # noqa: E731
    shape = lambda f, r: [at(u * L * f, v * B * f) for u, v in ((-.5, -.33), (-.2, -.5), (.1, -.5), (.34, -.3), (.5, 0), (.34, .3), (.1, .5), (-.2, .5), (-.5, .33))]  # noqa: E731
    P.solid("prism", shape(.94, 0), -.12, .2, hull)
    P.solid("prism", shape(1, 0), .2, .52, hull, "#b9a27c" if not cover else hull)
    if cover:
        ridge = [at(-.44 * L, 0), at(.4 * L, 0)]
        plan = [at(-.47 * L, -.4 * B), at(.36 * L, -.34 * B), at(.36 * L, .34 * B), at(-.47 * L, .4 * B)]
        P.solid("tent", plan, .53, .95, cover, ridge_m=[[round(v, 3) for v in q] for q in ridge])
    else:                                                                # an open boat: the dark inside and three benches
        P.solid("prism", [at(u * L * .86, v * B * .8) for u, v in ((-.48, -.3), (-.2, -.46), (.1, -.46), (.32, -.28), (.42, 0), (.32, .28), (.1, .46), (-.2, .46), (-.48, .3))], .5, .535, "#8d7753")
        for u in (-.28, -.02, .2):
            P.solid("prism", [at(u * L - .11, -.36 * B), at(u * L + .11, -.36 * B), at(u * L + .11, .36 * B), at(u * L - .11, .36 * B)], .535, .58, "#c3ab82")
    if mast:
        x, y = at(.1 * L, 0)
        P.box(x - .07, x + .07, y - .07, y + .07, .5, mast * .55, SPAR, shape="column")
        P.box(x - .045, x + .045, y - .045, y + .045, mast * .55, mast, SPAR, shape="column")
        if boom:                                                         # the sail rolled on the boom
            P.solid("prism", [at(-.38 * L, -.09), at(.08 * L, -.09), at(.08 * L, .09), at(-.38 * L, .09)], 1.35, 1.55, CLOTH)


def harbour(ghost):
    P = Pen()
    # ---- the two arms towards the lake, 14.3 m and some 15 m long, with an opening of 9 m between them
    deck(P, -.6, 14.3, 0, 3.05)
    face(P, "t", 0, -1, -.6, 14.3)
    P.box(14.3, 15.2, -.78, -.1, .42, .49, PLANKS[0])                     # the lower step runs on beyond the end
    P.box(14.3, 15.2, -.8, -.7, .2, .42, EDGE)
    P.box(15.2, 15.36, -.84, -.56, .2, .46, ROPE)
    face(P, "d", 14.3, 1, 0, 3.05, step=False)
    face(P, "t", 3.05, 1, 0, 14.3, step=False)
    deck(P, 23.2, 39.2, .1, 3.05)
    face(P, "t", .1, -1, 23.2, 39.2)
    face(P, "d", 23.2, -1, .1, 3.05)
    P.box(22.42, 23.1, 3.05, 3.9, .42, .49, PLANKS[0])
    P.box(22.4, 22.5, 3.05, 3.9, .2, .42, EDGE)
    face(P, "t", 3.05, 1, 23.2, 38, step=False)
    # ---- the quays on the banks
    for r, f in (((-1.8, -.2, 3.1, 17.7), ("d", -.2, 1, 3.1, 16.0)), ((-.2, 6.9, 16.1, 17.7), ("t", 16.1, -1, .6, 8.4)), ((6.9, 8.45, 16.1, 41), ("d", 8.45, 1, 16.1, 40.2)),
                 ((6.9, 30.8, 41, 42.6), ("t", 41, -1, 9.3, 28.4)), ((29.2, 30.8, 17.8, 41), ("d", 29.2, -1, 15.3, 40.2)), ((29.2, 39.6, 16.2, 17.8), ("t", 16.2, -1, 28.4, 37.2)), ((38, 39.6, 3.1, 16.2), ("d", 38, -1, 3.2, 15.4))):
        deck(P, *r)
        face(P, *f, buffers=f[0] == "t" and f[1] == 16.2)
    # ---- the jetties between the berths
    for d in (19.5, 24.7, 29.9, 35.1):
        jetty(P, 9.25, 14.0, d)
        jetty(P, 23.8, 28.4, d)
    # ---- the boats
    for t, d, turn, L, B, cover, mast in ((25.4, 22.1, 0, 5.6, 1.7, CLOTH, 6.4), (25.2, 27.4, 0, 5.8, 1.7, CLOTH, 6.6), (25.3, 32.5, 0, 5.6, 1.8, CLOTH, 7.6), (12.4, 22.1, 180, 6.0, 1.7, None, 9.4), (12.5, 32.5, 180, 6.0, 1.7, None, 9.4)):
        boat(P, t, d, turn, L, B, cover=cover, mast=mast, boom=not cover)
    boat(P, 6.6, 9.6, 8, 9.0, 2.2, mast=12.0, boom=True)                  # the large one behind the western arm
    boat(P, 4.6, 6.0, 4, 7.6, 1.9, mast=11.4, boom=True)
    boat(P, 13.0, 13.6, -38, 5.6, 1.6, mast=8.4)
    boat(P, 24.5, 39.0, 0, 6.2, 1.8, hull="#4a443c", cover=CLOTH)
    boat(P, 33.4, 13.9, 6, 4.4, 1.3, hull="#b59a70")                      # rowing boats
    boat(P, 17.2, 38.9, 174, 4.4, 1.3, hull="#b59a70")
    x, y = metres(W / 2, D / 2)
    return ghost(794, "Przystań Oficerskiego Yacht Clubu, pomosty z 1936 roku", (O[0] + x / KX, O[1] + y / KY), OUT, W, D, dict(
        base_m=0, colors=colors(PLANKS[0], LOG, plinth=LOG), bodies=[dict(rect_m=[18.3, 18.9, 30, 30.6], height_m=.05, plinth_m=.02, color=DARK)], roofs=[], stacks=[], blocks=P.blocks),
        "The timber quays round the harbour of the yacht club, in two steps, with an edge of round logs and white rope buffers, short jetties between the berths and sailing boats, some under white covers. "
        "Seen, not copied, on a negative of 1936 in the National Digital Archive, taken from the lake; the basin, the opening and the jetties also on the aerial photographs of October 1944. "
        "Heights, steps and the places of the masts are read off the negative, give or take half a metre by the near arm and two metres at the far end; the number of the jetties, the hulls, the two rowing boats and the sides that no picture shows are guesses.")


def houses(ghost):
    return [harbour(ghost)]
