"""Spartak: the hostel and boathouse of the Wilno school board (Kuratorium Okręgu Szkolnego Wileńskiego) on the Netta, behind the bridge on Mostowa. Gone.

History: L. Koffler, "Budujemy sosnowe domy. Week-endowcy", "Nasz Głos" 1934 no. 6-7, pp. 20-21, and after it P. Kopiczko and A. Krzaczek, "Architektura wypoczynkowa lat 30. XX wieku w
Augustowie", pp. 176-177: designed by the engineer E. Rozwadowski after the marina in Pińsk, built in the spring of 1933 by the Wilno state school of building crafts, consecrated on
2 July 1933, burnt down in 1999. The builder is "arch. E. Siła-Słowicki" in the article of 1934. Kopiczko and Krzaczek print "E. Siła-Nowicki" where they quote it and "A. Siła-Nowicki"
in their own text. Which is right is not settled. A caption in the local group named the Warsaw school board; the county of Augustów belonged to the Wilno school district from 1932.

Built by the middle of 1934, by the same article: a basin and a canal joining it to the Netta, a landing stage for boats, a fence, a service building with the dining room and the
caretaker's flat; the boards were varnished and the ground levelled. Only planned then: a kayak house by the basin, a roof over part of it, trees over the whole plot, concrete pavements and a
tennis court. A perspective of the whole plot as designed was printed in "Słowo" (Wilno) on 3 March 1935, p. 8. Neither is copied.

Looks: a view over the water by Henryk Poddębski of about 1935 (National Digital Archive), a card of the second half of the 1930s and two photographs of 1962 and 1968, all looked at in
a local group for old photographs and not copied. Place: local knowledge told there ("between Mostowa and Zarzecze", "beside the bridge") and the aerial photographs of October 1944, where
the dark flat roof, the pale steps before it and the straight path to the quay can be read.

The grounds (PATHS, TREES, SERVICE, the fence; the basin and the canal are in heritage/plan-1944.json, "basins") are traced from the photograph of 30 October 1944, good to several metres.
Left out, because the photograph does not show them: the hedges, the two pairs of poplars at the quay, the trees along Mostowa, the tennis court and the roofs at the basin.
"""
from dluga import colors
from kasyno import lonlat
from rajgrodzka import Pen

W, D, FLOOR = 24.0, 17.0, 1.0
FACING = (-.906, -.423)                                                        # to the river
MIDDLE = (305.0, 625.0)                                                        # metres from the basilica
YARD = [(246, 664), (300, 668), (326, 640), (322, 606), (292, 576), (272, 596)]            # open ground on the aerial photographs
PLOT = [(226, 658), (262, 694), (302, 724), (313, 712), (360, 658), (344, 634), (322, 598), (300, 578), (284, 570), (266, 597)]            # the whole plot: none of today's trees
SERVICE, SERVICE_WAY = (346.2, 651.4), "9000000699"                                                         # the second dark roof, beside the gate from the street
PATHS = [(2.2, [(360.8, 655.2), (356.1, 648.8), (342.1, 640.7), (319.0, 631.5)]),                                  # pale lines on the photograph: from the gate to the boathouse,
         (2.6, [(292.5, 622.0), (285.5, 609.6), (266.9, 599.7), (262.5, 597.2)]),                                   # from its steps to the quay,
         (1.8, [(285.0, 609.0), (296.5, 581.6), (282.0, 573.7)]), (1.6, [(296.5, 581.6), (310.8, 582.5)]),          # round the garden by the bridge,
         (1.8, [(249.1, 636.5), (259.0, 621.1), (268.8, 602.2), (282.0, 573.7)]),                                   # along the quay,
         (1.8, [(254.2, 668.0), (252.6, 661.8), (249.1, 636.5)]),                                                   # to the canal,
         (2.2, [(307.5, 715.2), (313.0, 709.0), (338.8, 671.6), (347.0, 662.3)])]                                   # inside the edge of the street
TREES = [*((x, y, 5.5, 3.2) for x, y in ((319.4, 708.4), (325.6, 699.6), (331.7, 691.4), (337.7, 683.2), (344.0, 675.5), (350.1, 667.8), (356.5, 660.1))),        # a row of round pale crowns
         *((x, y, 3.2, 2.4) for x, y in ((315.2, 648.6), (322.3, 648.8), (319.6, 657.1), (331.7, 652.1), (324.3, 616.9), (329.7, 618.0), (312.1, 604.6)))]        # low ones round the boathouse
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
        "October 1944; the owner and the year from Kopiczko and Krzaczek, Architektura wypoczynkowa lat 30. XX wieku w Augustowie, pp. 176-177; the name Spartak and the spot are local knowledge. The green paint is remembered, not certain: the article in Nasz Glos of 1934 says only that the boards were varnished, so bare pine may have been the first colour; the sides and the rear are estimates.")
    line = lambda *points: [[round(v, 7) for v in lonlat(*p)] for p in points]  # noqa: E731
    house["entry"]["fences"] = [                                                         # the long pale fence of the view of about 1935, on the line read along the quay in 1944, open where the path comes through
        dict(line=line((237.2, 653.5), (247.1, 635.4), (257.0, 620.0), (264.9, 604.6)), kind="pickets", height_m=1.5, color="#dedacd", seed=1),
        dict(line=line((268.0, 598.6), (274.0, 586.5), (281.1, 570.6)), kind="pickets", height_m=1.5, color="#dedacd", seed=2)]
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
    return ghost(701, "Altana przy Spartaku (nie istnieje)", lonlat(271, 648), FACING, w, d, dict(
        colors=colors(BOARD, TAR, trim=WHITE), bodies=[dict(rect_m=[0, 4.5, 0, d], height_m=2.75, color=BOARD, pattern="timber"), dict(rect_m=[4.5, w, 2.4, d], height_m=2.75, color=BOARD, pattern="timber")],
        base_m=.1, roofs=[], stacks=[], blocks=P.blocks),
        "Seen, not copied, on the view by Henryk Poddebski of about 1935 to the left of the boathouse; its place beside the quay is an estimate and it no longer shows in 1944.")


def service(ghost):
    """The service building by the street gate: white, for only its roof is known."""
    w, d, P, white = 13.0, 9.0, Pen(), "#eceae4"
    P.box(-.5, w + .5, -.5, d + .5, 3.3, 3.46, "#d3d0c8", TAR)
    P.on((0, 0), (w, 0), 2.0, 3.1, .3, 2.4, "#d3d0c8", .05, pattern="timber_upright")
    for t in (5.2, 7.7, 10.2):
        P.window((0, 0), (w, 0), t, 1.5, 1.2, 2.5, 3, 2, WHITE, "#8a9296", WHITE)
    return ghost(699, "Budynek gospodarczy schroniska Spartak (nie istnieje)", lonlat(*SERVICE), (.423, -.906), w, d, dict(
        colors=colors(white, TAR, trim=WHITE, plinth="#d9d6cf"), bodies=[dict(rect_m=[0, w, 0, d], height_m=3.7, plinth_m=.3, color=white)], roofs=[], stacks=[], blocks=P.blocks),
        "A dark roof of about 13 x 9 m beside the street gate on the aerial photograph of 30 October 1944. A service building with the dining room and the caretaker's flat stood by the middle of "
        "1934 (Nasz Glos 1934 no. 6-7, p. 21); that it is this roof is our reading. The low box with a flat roof follows the perspective printed in Slowo on 3 March 1935, which is a design. "
        "The walls are unknown and stay white; the door and the windows are invented.")


def houses(ghost):
    return [boathouse(ghost), pavilion(ghost), service(ghost)]
