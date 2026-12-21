"""The wooden swimming enclosure on lake Necko between the wars, worked out from one photograph.

The photograph shows Biala Gora, the 17 m sandy scarp of the east shore (named by a resident; the tourist house was built on it later), the only bank
of that height on the lake, and the reedy headland of the west shore.
The angles between them give the place on the south shore, within some tens of metres, and the direction of the view; within that, it is put
by the shallow water of the town beach (a resident's view), not on the deep water behind the reeds. The pool was measured from the
eye height of people on the deck. The aerial photograph of 30 October 1944 shows no trace of it.
"""
from dluga import colors
from rajgrodzka import Pen

KX, KY, O = 65660, 111132, (22.981364, 53.842906)
# Biala Gora as bare sand, as on this photograph and on one titled "J. Necko Biala gora" (M. K. Ciurlionis museum, Kaunas); the line follows the slope on the lidar
# ground model, metres from O. Its trees and bushes of today are left off.
SAND = [(1092, 2062), (1132, 2062), (1136, 2085), (1136, 2112), (1130, 2130), (1128, 2150), (1122, 2168), (1115, 2186), (1105, 2205),
        (1080, 2205), (1082, 2180), (1084, 2160), (1088, 2140), (1092, 2115), (1097, 2085)]
lonlat = lambda x, y: (O[0] + x / KX, O[1] + y / KY)  # noqa: E731
W, D, WIDE = 46.0, 20.0, 1.8
DECK, SIDE, POST = "#cdbb9c", "#8f7c62", "#a08c70"


def pool(ghost):
    P, low, high = Pen(), .62, .8
    # walkways along the four sides; the posts stand in the water and carry one rail
    for t0, t1, d0, d1 in ((0, W, 0, WIDE), (0, W, D - WIDE, D), (0, WIDE, 0, D), (W - 2.6, W, 0, D)):
        P.box(t0, t1, d0, d1, low, high, SIDE, DECK)
    count = 12
    for k in range(count):
        t = .1 + (W - .2) * k / (count - 1)
        for d in (.1, D - .1):
            P.box(t - .1, t + .1, d - .1, d + .1, -.6, 1.95, POST)
        if k:
            for d in (.1, D - .1):
                P.box(t - (W - .2) / (count - 1), t, d - .04, d + .04, 1.72, 1.82, POST)
    for d in (5, 10, 15):
        for t in (.1, W - .1):
            P.box(t - .1, t + .1, d - .1, d + .1, -.6, 1.95, POST)
    for t in (.1, W - .1):
        P.box(t - .04, t + .04, .1, D - .1, 1.72, 1.82, POST)
    for t in (31.2, 32.4):                                                  # the ladder into the shallow side
        P.solid("prism", [(t, -1.1), (t + .12, -1.1), (t + .12, .1), (t, .1)], .1, .35, SIDE)
        P.box(t, t + .12, -.15, .05, .1, 1.5, POST)
    x, y = 205, 1300                    # moved 85 m towards the town beach: a resident doubts it stood in deep water behind the reeds, and the angles allow it
    return ghost(293, "Drewniana pływalnia na jeziorze Necko (nie istnieje)", (O[0] + x / KX, O[1] + y / KY), (-.21, -.978), W, D,
                 dict(colors=colors(SIDE, DECK),
                      bodies=[dict(rect_m=[W - 2.5, W - .1, D - 4.5, D - .1], height_m=.6, plinth_m=.1, color=SIDE)], roofs=[], stacks=[], blocks=P.blocks),
                 "Seen, not copied, on a photograph by Judel Rotsztejn, after 1929, from the collection of Mieczyslaw Orlowicz (National Library, Polona): walkways on posts round a rectangle of water, with bathers and boats before them. "
                 "The place comes from the angles between Biala Gora, the sandy scarp of the east shore, and the western headland, within some tens of metres; the size from the people on the deck.")
