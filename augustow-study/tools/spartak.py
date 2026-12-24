"""Spartak: the hostel and boathouse of the Wilno school board (Kuratorium Okręgu Szkolnego Wileńskiego) on the Netta, behind the bridge on Mostowa. Gone.

History: P. Kopiczko and A. Krzaczek, "Architektura wypoczynkowa lat 30. XX wieku w Augustowie", pp. 176-177, after "Nasz Głos" 1934 no. 6-7: designed by the engineer E. Rozwadowski after
the marina in Pińsk, built by the Wilno state school of building crafts under the architect A. Siła-Nowicki, opened at the beginning of July 1933, burnt down in 1999. A caption in the local
group named the Warsaw school board; the county of Augustów belonged to the Wilno school district from 1932.

Looks: a view over the water by Henryk Poddębski of about 1935 (National Digital Archive), a card of the second half of the 1930s and two photographs of 1962 and 1968, all looked at in
a local group for old photographs and not copied. Place: local knowledge told there ("between Mostowa and Zarzecze", "beside the bridge") and the aerial photographs of October 1944, where
the dark flat roof, the pale steps before it and the straight path to the quay can be read.
"""
from dluga import colors
from kasyno import lonlat
from rajgrodzka import Pen

W, D, FLOOR = 24.0, 17.0, 1.0
FACING = (-.906, -.423)                                                        # to the river
MIDDLE = (305.0, 625.0)                                                        # metres from the basilica
YARD = [(246, 664), (300, 668), (326, 640), (322, 606), (292, 576), (272, 596)]            # open ground on the aerial photographs
BOARD, EAVE, WHITE, TAR, DARK, DECK = "#9aa08a", "#6f7361", "#e9e6da", "#55534e", "#39362f", "#a49a86"


def boathouse(ghost):
    P, a, b = Pen(), (0, 0), (W, 0)
    top, low = (5.4, 18.6, 3.2, 13.6), 3.75                                        # the upper floor; the underside of the lower eaves
    # thin projecting eaves under upright boarded parapets, below and above
    P.box(-.75, W + .75, -.75, D + .75, low, low + .14, EAVE)
    P.box(top[0] - .9, top[1] + .9, top[2] - .9, top[3] + .9, 6.55, 6.69, EAVE)
    # the porch: a floor on broad steps, four posts, a roof with a fringe of hanging slats
    P0, P1, out = 5.8, 18.2, -3.4
    P.box(P0, P1, out, 0, -.3, FLOOR, "#bdb7a8", DECK)
    P.box(P0 - .5, P1 + .5, out - .6, 0, low, low + .16, EAVE)
    P.box(P0 - .2, P1 + .2, out - .25, 0, low + .16, low + .34, BOARD, TAR)
    bay = (P1 - P0) / 3
    for k in range(4):
        t = P0 + bay * k
        t = min(max(t, P0 + .1), P1 - .1)
        P.box(t - .1, t + .1, out, out + .2, FLOOR, low, WHITE)
        P.box(t - .08, t + .08, -.1, .02, FLOOR, low, WHITE)
    for k in range(int((P1 - P0) / .17)):
        t = P0 + .05 + .17 * k
        P.box(t, t + .11, out + .04, out + .09, low - (.62 if k % 3 == 1 else .5), low, WHITE)
    for s0, s1 in ((P0 + .2, P0 + bay - .1), (P1 - bay + .1, P1 - .2)):                   # railings in the outer bays
        for y in (FLOOR + .18, FLOOR + .9):
            P.box(s0, s1, out + .05, out + .12, y, y + .08, WHITE)
        for k in range(int((s1 - s0) / .16)):
            P.box(s0 + .16 * k, s0 + .16 * k + .07, out + .06, out + .11, FLOOR + .18, FLOOR + .9, WHITE)
    for k in range(6):                                                                   # the broad steps where the young used to sit
        y = FLOOR * (1 - (k + 1) / 7)
        P.box(P0 + 1.2, P1 - 1.2, out - .34 * (k + 1), out - .34 * k, -.3, y, "#bdb7a8", DECK)
    # within the porch: a wide dark opening, glazed on both sides
    mid = (P0 + P1) / 2
    P.on(a, b, mid - 1.9, mid + 1.9, FLOOR, 3.3, DARK, .03)
    P.window(a, b, mid + .7, 1.9, FLOOR + .9, 3.0, 3, 2, WHITE, "#5b6468", WHITE)
    for t in (P0 + 2.1, P1 - 2.1):
        P.window(a, b, t, 1.9, FLOOR + .8, 3.1, 3, 2, WHITE, "#5b6468", WHITE)
    # the wings: double doors of slanting boards on steps of their own
    for t in (2.9, W - 2.9):
        P.on(a, b, t - 1.25, t + 1.25, FLOOR, 3.35, WHITE, .06)
        for s in (-1, 1):
            P.on(a, b, t + s * .6 - .54, t + s * .6 + .54, FLOOR + .05, 3.25, "#b3b5a2", .09, pattern="timber_upright")
        for k in range(5):
            P.box(t - 1.6, t + 1.6, -.34 * (k + 1), -.34 * k, -.3, FLOOR * (1 - k / 6), "#bdb7a8", DECK)
    # the band of windows upstairs
    f0, f1, face = top[0], top[1], top[2]
    for t in (2.4, 4.9, 8.3, 10.8):
        P.window((f0, face), (f1, face), t, 2.0, 4.95, 6.2, 3, 1, WHITE, "#66737a", WHITE)
    for s, (p, q) in enumerate((((f0, top[3]), (f0, face)), ((f1, face), (f1, top[3])), ((f1, top[3]), (f0, top[3])))):
        long = abs(p[0] - q[0]) + abs(p[1] - q[1])
        for t in (long * .28, long * .72):
            P.window(p, q, t, 1.6, 4.95, 6.2, 2, 1, WHITE, "#66737a", WHITE)
    for p, q in (((0, D), (0, 0)), ((W, 0), (W, D)), ((W, D), (0, D))):
        long = abs(p[0] - q[0]) + abs(p[1] - q[1])
        for k in range(4):
            P.window(p, q, long * (k + .5) / 4, 1.2, 1.95, 3.2, 2, 2, WHITE, "#5b6468", WHITE)
    for p, q in ((a, b), ((0, D), (0, 0)), ((W, 0), (W, D)), ((W, D), (0, D))):                 # upright boards over the laid ones
        P.on(p, q, 0, abs(p[0] - q[0]) + abs(p[1] - q[1]), low + .14, 4.75, BOARD, .05, pattern="timber_upright")
    house = ghost(700, "Spartak, schronisko i przystań Kuratorium Okręgu Szkolnego Wileńskiego, 1933 (nie istnieje)", lonlat(*MIDDLE), FACING, W, D, dict(
        colors=colors(BOARD, TAR, trim=WHITE, plinth="#bdb7a8"),
        bodies=[dict(rect_m=[0, W, 0, D], height_m=4.7, plinth_m=.95, color=BOARD, pattern="timber"),
                dict(rect_m=list(top), height_m=7.55, color=BOARD, pattern="timber_upright")],
        roofs=[], stacks=[], blocks=P.blocks),
        "Seen, not copied, on a view by Henryk Poddebski of about 1935 (National Digital Archive), on a card of the late 1930s and on photographs of 1962 and 1968: boarded walls, flat roofs with thin "
        "eaves under boarded parapets, an upper floor with a band of windows, a porch with a fringe of slats and broad steps. The place, the width and the depth come from the aerial photographs of "
        "October 1944; the owner and the year from Kopiczko and Krzaczek, Architektura wypoczynkowa lat 30. XX wieku w Augustowie, pp. 176-177; the name Spartak and the spot are local knowledge. The green paint is remembered, not certain; the sides and the rear are estimates.")
    line = lambda *points: [[round(v, 7) for v in lonlat(*p)] for p in points]  # noqa: E731
    house["entry"]["fences"] = [                                                         # the long pale fence along the quay, open where the path comes through
        dict(line=line((251, 662), (259.5, 644), (268.5, 624.8), (271.5, 618.3)), kind="pickets", height_m=1.5, color="#dedacd", seed=1),
        dict(line=line((273.4, 614.3), (280, 600), (288, 583)), kind="pickets", height_m=1.5, color="#dedacd", seed=2)]
    return house


def pavilion(ghost):
    """The small hipped pavilion with an open corner to the left of the boathouse on the view of about 1935; not on the photographs of 1944."""
    w, d, P = 9.0, 6.0, Pen()
    P.solid("tent", [(-.7, -.7), (w + .7, -.7), (w + .7, d + .7), (-.7, d + .7)], 2.75, 3.9, TAR, TAR, ridge_m=[[3, d / 2], [w - 3, d / 2]])
    for t in (4.6, 6.0, 7.4, 8.85):
        P.box(t - .08, t + .08, -.02, .14, 0, 2.75, WHITE)
    P.box(4.6, 8.9, .02, .1, .75, .85, WHITE)
    for k in range(26):
        P.box(4.65 + .165 * k, 4.72 + .165 * k, .03, .08, .1, .75, WHITE)
    P.window((0, 0), (4.5, 0), 2.2, 1.3, 1.0, 2.2, 2, 2, WHITE, "#5b6468", WHITE)
    return ghost(701, "Altana przy Spartaku (nie istnieje)", lonlat(266, 668), FACING, w, d, dict(
        colors=colors(BOARD, TAR, trim=WHITE), bodies=[dict(rect_m=[0, 4.5, 0, d], height_m=2.75, color=BOARD, pattern="timber"), dict(rect_m=[4.5, w, 2.4, d], height_m=2.75, color=BOARD, pattern="timber")],
        base_m=.1, roofs=[], stacks=[], blocks=P.blocks),
        "Seen, not copied, on the view by Henryk Poddebski of about 1935 to the left of the boathouse; its place beside the quay is an estimate and it no longer shows in 1944.")


def houses(ghost):
    return [boathouse(ghost), pavilion(ghost)]
