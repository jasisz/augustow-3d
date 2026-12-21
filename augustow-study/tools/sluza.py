"""The lifting bridge of the Augustow lock on the former road to Suwalki, and the rafts of logs that waited before the lock.

Looks: a photograph by Sz. Lewinson of the 1930s (the bridge from the water), one by A. Dolowicz of the same years (the road), a card of 1912 and a photograph of 1915 (the rafts
before the waterways office), all looked at on a page for old pictures of the town and not copied. Place: the bridge of ul. 29 Listopada on today's map.
"""
import math
import random

from dluga import colors
from kasyno import lonlat
from rajgrodzka import Pen

W, D = 18.0, 11.4                                                              # along the road, across it
MIDDLE, FACING = (698.5, -191.6), (-.797, .604)                                # metres from the basilica; the front looks along the lock
YARD = [(684, -190), (699, -170), (714, -193), (699, -214)]                    # no fences or trees on the approaches
STONE, CAP, WOOD, TAR = "#b9b09c", "#cfc8b6", "#6f5b45", "#4a4138"


def bridge(ghost):
    P, road = Pen(), 4.5                                                       # the height of the roadway over the base
    inner, outer = 5.2, 12.8                                                   # the faces of the two abutments
    for d in (1.0, D - 1.0):
        for t in (inner - .9, outer + .9):
            P.box(t - .85, t + .85, d - .85, d + .85, -1.6, road + .9, STONE, CAP)
            P.box(t - .68, t + .68, d - .68, d + .68, road + .9, road + 4.7, STONE)
            for k in range(1, 8):                                               # the joints of the ashlar
                P.box(t - .69, t + .69, d - .69, d + .69, road + .9 + .48 * k, road + .93 + .48 * k, "#9d9582")
            P.box(t - .8, t + .8, d - .8, d + .8, road + 4.7, road + 4.9, CAP)
            P.box(t - .95, t + .95, d - .95, d + .95, road + 4.9, road + 5.2, CAP)
            P.solid("tent", [(t - .95, d - .95), (t + .95, d - .95), (t + .95, d + .95), (t - .95, d + .95)], road + 5.2, road + 5.5, CAP, CAP, ridge_m=[[t - .1, d], [t + .1, d]])
        # the balance beam from pillar to pillar and the chain down to the leaf
        P.box(inner - 1.6, outer + 1.2, d - .14, d + .14, road + 4.25, road + 4.6, WOOD)
        for k in range(14):
            t, y = outer - .2 - .24 * k, road + 4.2 - .29 * k
            P.box(t - .2, t + .08, d - .03, d + .03, y - .29, y, TAR)
        # the stone walls by the water and the timber rail of the approaches
        edge = d + (-.75 if d < 2 else .75)
        for t0, t1 in ((0, inner - 1.7), (outer + 1.7, W)):
            P.box(t0, t1, edge - .3, edge + .3, -1.6, road + .05, STONE, CAP)
            for k in range(3):
                t = t0 + .2 + (t1 - t0 - .4) * k / 2
                P.box(t - .1, t + .1, edge - .1, edge + .1, road, road + 1.05, CAP)
            P.box(t0, t1, edge - .06, edge + .06, road + .85, road + .97, CAP)
    for t0, t1 in ((0, inner), (outer, W)):                                      # the abutments under the road
        P.box(t0, t1, .6, D - .6, -1.6, road - .4, STONE)
    P.box(8.4, 11.0, 1.2, D - 1.2, -1.6, road - .8, WOOD, pattern="timber_upright")   # trestle
    for t in (inner - .9, outer + .9):                                           # timbers across the road
        P.box(t - .12, t + .12, 1.0, D - 1.0, road + 4.6, road + 4.85, WOOD)
    return ghost(702, "Dawny most zwodzony na śluzie (nie istnieje)", lonlat(*MIDDLE), FACING, W, D, dict(
        colors=colors(STONE, CAP), bodies=[dict(rect_m=[inner - 1.5, inner - .3, .4, 1.6], height_m=1.2, plinth_m=.1, color=STONE)], roofs=[], stacks=[], blocks=P.blocks),
        "Seen, not copied, on photographs of the 1930s: four stone pillars with moulded caps, timber beams between them, chains to a wooden leaf, stone walls with a low rail. "
        "Place from today's bridge of ul. 29 Listopada over the lock.")


# middle of each group on the old water, the direction of its logs (degrees from east) and how many rafts
# 703, 704 and 850, 851: the field of rafts on a photograph by Henryk Poddebski of 1935, triangulated (zagadka20): some 126 by 39 m along the bank
GROUPS = [(703, 666, -33, -38, 5), (704, 690, -51, -38, 5), (850, 713, -70, -38, 5), (851, 737, -88, -38, 5), (705, 842, 88, -35, 4), (706, 588, 196, -48, 4)]


def rafts(ghost, number, x, y, angle, count):
    rnd, P, side = random.Random(number), Pen(), 30.0
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    for n in range(count):
        turn = math.radians(rnd.uniform(-5, 5))
        long, logs = rnd.uniform(8, 13), rnd.randint(15, 18)          # 15 to 18 rough logs, ends staggered (zagadka22)
        mt, md = side / 2 + rnd.uniform(-5.5, 5.5), side / 2 + (n - (count - 1) / 2) * 6.6
        at = lambda u, v: (mt + u * math.cos(turn) - v * math.sin(turn), md + u * math.sin(turn) + v * math.cos(turn))  # noqa: E731,B023
        for k in range(logs):
            v, off, r = (k - logs / 2) * .34, rnd.uniform(-1.3, 1.3), rnd.uniform(.1, .175)
            color = rnd.choice(("#9b8264", "#8a7358", "#a78d6d", "#7c6850"))
            P.solid("prism", [at(off - long / 2, v - r), at(off + long / 2, v - r), at(off + long / 2, v + r), at(off - long / 2, v + r)], .15, .36 + rnd.uniform(0, .08), color)              # half under water
        for u in (-long * .36, long * .36):                                       # the poles that hold them together
            P.solid("prism", [at(u - .07, -logs * .17 - .3), at(u + .07, -logs * .17 - .3), at(u + .07, logs * .17), at(u - .07, logs * .17)], .4, .5, TAR)
    return ghost(number, "Tratwy z bali przed śluzą (nie istnieją)", lonlat(x, y), (s, -c), side, side, dict(
        colors=colors("#8a7358", TAR), bodies=[dict(rect_m=[side / 2 - .3, side / 2 + .3, side / 2 - .3, side / 2 + .3], height_m=.3, plinth_m=.05, color="#8a7358")], roofs=[], stacks=[], blocks=P.blocks),
        "Seen, not copied, on a card of 1912 and a photograph of 1915: timber floated to the lock and the sawmill, bound into small rafts. Where each one lay is free.")


def houses(ghost):
    return [bridge(ghost), *(rafts(ghost, *g) for g in GROUPS)]
