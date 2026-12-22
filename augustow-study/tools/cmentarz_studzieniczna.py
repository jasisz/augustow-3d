"""The parish cemetery of Studzieniczna, in the pine wood by the road.

What it rests on. The GUGiK orthophotos of spring 2019 and of 2025 show every slab in the open: about a thousand graves were found on them
by a program that looks for rectangles along the rows, and checked by eye; heritage/studzieniczna-groby.json keeps their place, size,
direction and tone of stone, and nothing else. Under the crowns (roughly a third of the ground) the finds are less sure and the
colours a guess. The fence, the gates and the brick chapel with its terrace come from Street View of August 2024 and the orthophoto. The characteristic
graves are drawn after 47 photographs on Wikimedia Commons (46 of 19 March 2022, one of 2012): red granite obelisks with forged crosses, cast iron, twin
stones behind an ornate fence, a statue, an angel, and across the lane the grave of twenty-two people murdered by the Germans at Serwy on 2 June 1944. Their forms are seen; where each stands
is a guess, apart from the memorial, the sisters' plot and the group of the dark obelisk, the angel and the twin stones, placed from one another on the photographs.

No name, date or inscription is drawn or written down anywhere, nor any lamp that glows."""
import json
from math import hypot
from pathlib import Path

from nagrobki import Yard, arch, bearing, cross, oval, taper

WAY = "385177314"
HERE = Path(__file__).resolve().parents[1]
STORE = json.loads((HERE / "heritage/studzieniczna-groby.json").read_text())
FIT = ((.0415055, -.0023969, -114.2310617), (-.0023981, -.0415259, 106.8173827))     # from the plan's cells to metres east and north of the middle of the outline
MIDDLE = (23.090410237273886, 53.86158740057589)
KX, KY = 65660.0, 111132.0


def at(x, y):
    """Metres east and north of the middle of the outline, from the cells of the orthophoto's plan."""
    return tuple(round(a * x + b * y + c, 3) for a, b, c in FIT)


TONES = {  # kerb, slab, headstone, the plaque on it
    "d": ("#5b5d61", "#4a4d53", "#3f4247", "#74777c"), "g": ("#8b8b87", "#7c7d7c", "#84858a", "#2f3134"),
    "p": ("#a9a69c", "#b5b2a8", "#aeaba1", "#33353a"), "r": ("#85786f", "#6b4b45", "#63443e", "#93837b"),
}
PETALS = ("#8d4a52", "#a8935c", "#c2bdb3", "#75607c", "#9a6f58", "#a98891", "#bdb8ae")
GREEN, LAMP, RUST, IRON, GREY_IRON = "#4d6239", "#6d3733", "#6b4537", "#2f3032", "#6d7378"
GRANITE, RED, BROWN, CONCRETE, DARK, SANDSTONE, FIELD = "#85837d", "#8a665c", "#74614f", "#8f8c82", "#4c4f54", "#b3a78f", "#7f7468"
BASE, WIRE = "#8d897f", "#3a3f44"
O = (0.0, 0.0, 0.0)                                                    # a prototype: the head to the north


# --- ordinary graves, each form once; its size on the plan is given for the scale -------------------------------------------------------
def _posy(P, right, deep, low, k):
    P.drum(O, right, deep, .07, .12, low, low + .17, PETALS[k % 7], sides=5)
    P.drum(O, right + .24, deep + .02, .06, .05, low, low + .19, LAMP if k % 2 else "#a9a59c", sides=4)


def _single(tone, form, k):
    kerb, slab, stone, plaque = TONES[tone]
    P = Yard()
    P.box(O, 0, 0, 1.0, 2.2, -.15, .2, kerb)
    if form == "bed":                                                  # an open bed inside a kerb, with a low cross
        P.box(O, 0, -.1, .74, 1.8, .1, .215, "#6f6650")
        P.box(O, 0, .92, .5, .24, .2, .62, stone)
        P.plate(O, 0, .92, cross(.7, .44, .66, .09), .09, .6, stone)
        P.drum(O, 0, -.2, .2, .26, .2, .42, GREEN, sides=6)
        _posy(P, -.12, .5, .2, k)
        return P
    P.box(O, 0, -.12, .88, 1.8, .1, .29, slab)
    if form == "tablet":
        P.box(O, 0, .88, .8, .3, .19, .4, kerb)
        P.plate(O, 0, .9, arch(.72, .82, .2, 4), .13, .39, stone)
    elif form == "aslant":                                             # a stone with one shoulder higher, as cut today
        P.box(O, 0, .88, .8, .3, .19, .4, kerb)
        P.plate(O, 0, .9, [[-.36, 0], [.36, 0], [.36, .62], [.2, .8], [-.05, .86], [-.36, .7]], .12, .39, stone)
        P.plate(O, -.18, .83, cross(.42, .24, .66, .05), .03, .55, plaque)
    else:                                                              # a pedestal with a cross
        P.plate(O, 0, .88, taper(.62, .5, .62), .3, .19, stone)
        P.plate(O, 0, .88, cross(.85, .5, .66, .11), .11, .8, stone)
        P.box(O, 0, .725, .3, .02, .36, .62, plaque)
    _posy(P, -.2, .52, .29, k)
    if k % 3 == 0:
        _posy(P, .2, -.62, .29, k + 2)
    return P


def _double(tone, form, k):
    kerb, slab, stone, plaque = TONES[tone]
    P = Yard()
    P.box(O, 0, 0, 2.0, 2.5, -.15, .2, kerb)
    for s in (-1, 1):
        P.box(O, .48 * s, -.14, .88, 2.0, .1, .29, slab)
    if form == "wave":
        P.box(O, 0, 1.03, 1.7, .32, .19, .42, kerb)
        P.plate(O, 0, 1.05, [[-.75, 0], [.75, 0], [.75, .58], [.45, .74], [.1, .72], [-.2, .84], [-.5, .84], [-.75, .66]], .14, .41, stone)
        P.plate(O, .42, .975, cross(.5, .28, .66, .06), .03, .5, plaque)
    elif form == "pair":
        P.box(O, 0, 1.03, 1.8, .32, .19, .42, kerb)
        for s in (-1, 1):
            P.plate(O, .47 * s, 1.05, arch(.68, .72, .2, 4), .13, .41, stone)
        P.plate(O, 0, 1.05, cross(1.12, .4, .72, .1), .1, .41, plaque)
    else:                                                              # the older kind: a wide pedestal of terrazzo with one cross
        P.box(O, 0, 1.0, 1.5, .34, .19, .62, stone)
        P.plate(O, 0, 1.02, taper(.62, .48, .42), .3, .61, stone)
        P.plate(O, 0, 1.02, cross(.85, .52, .66, .13), .12, 1.02, stone)
        for s in (-1, 1):
            P.box(O, .47 * s, .825, .34, .02, .3, .54, plaque)
    _posy(P, -.5, .58, .29, k)
    _posy(P, .42, .5, .29, k + 3)
    return P


SINGLES = {"d": ("tablet", "aslant", "aslant"), "g": ("tablet", "cross", "bed", "aslant"), "p": ("cross", "tablet", "bed"), "r": ("tablet", "aslant")}
DOUBLES = {"d": ("wave", "pair", "wave"), "g": ("wave", "old", "pair"), "p": ("old", "pair"), "r": ("wave", "old")}


def _pick(x, y, options, salt=0):
    return options[(x * 7919 + y * 104729 + salt * 31) % 1009 % len(options)]


def ordinary():
    """Every ordinary grave, as places of a few forms that are kept once."""
    groups = {}
    for x, y, towards, wide, long, tone in STORE["graves"]:
        narrow = wide < 1.4
        form = _pick(x, y, (SINGLES if narrow else DOUBLES)[tone])
        key = (narrow, tone, form, _pick(x, y, (0, 1), 5))
        size = ((1.0, 2.2) if narrow else (2.0, 2.5))
        e, n = at(x, y)
        groups.setdefault(key, []).append([e, n, round(towards + _pick(x, y, (-1.5, 0, 1, 2), 3), 1), [round(wide / size[0], 2), round(long / size[1], 2), _pick(x, y, (.86, .94, 1, 1.06, 1.14), 9)]])
    return [dict(shape="repeat", parts=list((_single if narrow else _double)(tone, form, k + len(form))), placements=places) for (narrow, tone, form, k), places in sorted(groups.items())]


# --- the characteristic graves ------------------------------------------------------------------------------------------------------------
def _forged(P, o, deep, low, high, span, color, ends="trefoil", scrolls=True):
    """A forged or cast cross: thin bars, ends of three leaves, balls or points, and scrolls at the foot."""
    y = low + high * .66
    P.box(o, 0, deep, .05, .04, low, low + high, color)
    P.box(o, 0, deep, span, .038, y - .025, y + .025, color)
    tips = ((-span / 2, y), (span / 2, y), (0, low + high))
    for right, up in tips:
        if ends == "ball":
            P.ball(o, right, deep, .11, .11, up - .055, up + .055, color)
        elif ends == "lily":
            P.plate(o, right, deep, oval(.15, .16, 6), .03, up - .08, color)
        else:
            for a, b in ((-.055, -.05), (.055, -.05), (0, .035)):
                P.plate(o, right + a, deep, oval(.1, .1, 6), .03, up + b - .04, color)
    if ends == "fan":                                                  # short rays in the corners of the cross
        for s in (-1, 1):
            for t in (-1, 1):
                P.bar(o, (0, deep, y), (s * .2, deep, y + t * .2), .018, .018, color)
    if scrolls:
        for s in (-1, 1):
            for (a, b), (c, d) in (((0, .3), (.13, .2)), ((.13, .2), (.15, .08)), ((.15, .08), (.07, .01)), ((0, .42), (.09, .52)), ((.09, .52), (.03, .6))):
                P.bar(o, (s * a, deep, low + b), (s * c, deep, low + d), .02, .02, color)


def _posts(P, o, color=GRANITE, half=.62, back=1.5):
    """Low granite posts joined by a bar, round an old grave."""
    spots = [(-half, .1), (half, .1), (half, -back), (-half, -back)]
    for x, y in spots:
        P.drum(o, x, y, .1, .09, -.1, .55, color, sides=6)
    for (a, b), (c, d) in zip(spots, spots[1:]):
        P.bar(o, (a, b, .4), (c, d, .4), .025, .025, RUST)


def _obelisk(P, o, color, low=.52, top=.4, high=1.25, thick=.34, base=CONCRETE, shoulder=False):
    P.box(o, 0, 0, low + .3, thick + .3, -.15, .1, base)
    P.box(o, 0, 0, low + .14, thick + .14, .1, .38, base)
    if shoulder:
        outline = [[-low / 2, 0], [low / 2, 0], [top / 2, high * .82], [top / 2 - .1, high * .9], [.1, high], [-.1, high], [-top / 2 + .1, high * .9], [-top / 2, high * .82]]
    else:
        outline = taper(low, top, high, .07)
    P.plate(o, 0, 0, outline, thick, .38, color)
    P.box(o, 0, -thick / 2 - .002, low * .6, .03, .38 + high * .3, .38 + high * .74, "#5d5e61" if color == DARK else "#6f6a61")   # the sunk field, its words left out
    return .38 + high


def _railing(P, o, wide, front, back, high, color, step=.16):
    ring = [(-wide / 2, back), (wide / 2, back), (wide / 2, front), (-wide / 2, front)]
    for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1]):
        long = hypot(c - a, d - b)
        P.bar(o, (a, b, -.1), (a, b, high + .12), .05, .05, color)
        for up in (.12, high - .1):
            P.bar(o, (a, b, up), (c, d, up), .03, .03, color)
        for k in range(1, round(long / step)):
            t = k * step / long
            P.bar(o, (a + (c - a) * t, b + (d - b) * t, .06), (a + (c - a) * t, b + (d - b) * t, high), .016, .016, color)


def characteristic():
    P = Yard()
    for kind, x, y, towards in STORE["characteristic"]:
        o = (*at(x, y), towards)
        if kind in ("obelisk-grey", "obelisk-red-cross", "obelisk-brown", "obelisk-shoulder", "obelisk-white", "obelisk-dark"):
            color = {"obelisk-grey": GRANITE, "obelisk-red-cross": RED, "obelisk-brown": BROWN, "obelisk-shoulder": BROWN, "obelisk-white": "#aaa69a", "obelisk-dark": DARK}[kind]
            big = kind == "obelisk-dark"
            top = _obelisk(P, o, color, *((.66, .5, 1.75, .42) if big else (.52, .4, 1.2 if kind != "obelisk-red-cross" else 1.35, .34)), base=color if big else CONCRETE, shoulder=kind == "obelisk-shoulder")
            P.plate(o, 0, 0, cross(.8, .5, .64, .13), .13, top - .06, color if kind != "obelisk-grey" else CONCRETE)
            if big:
                _posts(P, o, DARK, .9, 2.2)
        elif kind.startswith("iron-"):
            color = {"iron-red": RED, "iron-speckled": GRANITE, "iron-ball": BROWN, "iron-fan": RED, "iron-lily": BROWN, "iron-slim": CONCRETE, "iron-tall": SANDSTONE}[kind]
            tall = kind in ("iron-tall", "iron-slim")
            top = _obelisk(P, o, color, .42 if tall else .52, .3 if tall else .4, 1.45 if tall else 1.15, .3)
            _forged(P, o, 0, top - .05, {"iron-fan": .95, "iron-tall": 1.05, "iron-ball": 1.1}.get(kind, .85), {"iron-fan": .8, "iron-ball": .75}.get(kind, .5), "#6f7478" if kind == "iron-fan" else RUST if kind != "iron-tall" else IRON,
                    {"iron-ball": "ball", "iron-lily": "lily", "iron-fan": "fan"}.get(kind, "trefoil"))
            if kind in ("iron-red", "iron-lily"):
                _posts(P, o)
        elif kind == "twins":                                          # two slim pale stones with tall cast crosses before an ornate iron fence
            moss = "#77764a"
            for s in (-1, 1):
                q = (*P.at(o, .85 * s, 0), towards)
                P.box(q, 0, 0, .72, .72, -.15, .12, CONCRETE)
                P.box(q, 0, 0, .52, .52, .12, .34, "#a7a499")
                P.plate(q, 0, 0, taper(.4, .33, .78), .36, .34, "#b0ada2")
                P.box(q, 0, 0, .44, .44, 1.12, 1.2, "#a7a499")
                P.box(q, 0, 0, .16, .16, 1.2, 1.42, moss)
                _forged(P, q, 0, 1.36, 1.15, .62, moss, "trefoil", False)
                P.box(q, 0, -.03, .24, .02, 2.28, 2.36, moss)
            for k in range(14):                                        # the fence behind: scrolls between rails, stars on top
                a, b = -1.75 + 3.5 * k / 14, -1.75 + 3.5 * (k + 1) / 14
                P.bar(o, (a, .62, 0), (a, .62, .95), .025, .025, moss)
                P.bar(o, (a, .62, .22), (b, .62, .52), .018, .018, moss)
                P.bar(o, (a, .62, .52), (b, .62, .22), .018, .018, moss)
                P.plate(o, (a + b) / 2, .62, oval(.17, .17, 6), .015, .6, moss)
            for up in (.18, .56, .82):
                P.bar(o, (-1.75, .62, up), (1.75, .62, up), .03, .025, moss)
        elif kind == "angel":                                          # a broken slab with an angel in relief between two rough blocks
            P.box(o, 0, -.05, 1.6, .8, -.15, .2, "#9a8f7a")
            P.plate(o, 0, .08, [[-.45, 0], [.45, 0], [.52, 1.45], [.2, 1.6], [-.1, 1.55], [-.5, 1.66]], .2, .19, "#a59b87")
            figure = [[-.12, .05], [.22, .05], [.16, .5], [.1, .9], [.12, 1.08], [.02, 1.2], [-.08, 1.08], [-.05, .85], [-.06, .5]]
            P.plate(o, .05, -.04, figure, .08, .24, "#b8ae9a")
            for wing in ([[-.07, .85], [-.36, 1.42], [-.4, 1.05], [-.2, .72]], [[.13, .85], [.4, 1.38], [.42, 1.0], [.24, .7]]):
                P.plate(o, .05, -.03, wing, .05, .24, "#aca28e")
            for s in (-1, 1):
                P.box((*P.at(o, .66 * s, .02), towards + 5 * s), 0, 0, .3, .4, .1, .98, FIELD)
            _posts(P, o, CONCRETE, .8, 1.9)
        elif kind == "statue":                                         # a praying woman of pale stone on a tall pedestal
            P.box(o, 0, 0, 1.0, 1.0, -.15, .12, CONCRETE)
            P.box(o, 0, 0, .76, .76, .12, .42, "#8f897a")
            P.box(o, 0, 0, .56, .56, .42, 1.12, "#a08f86")
            P.box(o, 0, 0, .7, .7, 1.12, 1.22, "#8f847b")
            P.drum(o, 0, 0, .24, .19, 1.22, 1.7, SANDSTONE, 8)
            P.drum(o, 0, 0, .19, .2, 1.7, 2.12, SANDSTONE, 8)
            P.drum(o, 0, 0, .2, .07, 2.12, 2.32, SANDSTONE, 8)
            for q in (-1, 1):                                          # arms crossed on the breast, the mantle drawn over the hip
                P.bar(o, (q * .19, 0, 2.14), (q * .25, -.1, 1.84), .1, .1, SANDSTONE)
                P.bar(o, (q * .25, -.1, 1.86), (-q * .08, -.235 - .02 * q, 2.0), .08, .08, SANDSTONE)
            for k in range(3):
                P.bar(o, (-.17, -.17, 1.8 - .09 * k), (.17, -.19, 1.56 - .12 * k), .05, .05, "#a89c85")
            P.drum(o, 0, 0, .07, .07, 2.28, 2.4, SANDSTONE, 6)
            P.ball(o, 0, .03, .25, .25, 2.36, 2.64, "#a2967f")
            P.ball(o, 0, -.03, .2, .22, 2.35, 2.61, SANDSTONE)
        elif kind == "niche":                                          # a concrete pillar with a small painted niche and a roofed cross
            top = _obelisk(P, o, "#a09c90", .56, .4, 1.5, .4)
            P.plate(o, 0, -.2, arch(.24, .42, None, 6), .036, 1.15, "#4e5f6a")
            P.plate(o, 0, -.212, oval(.1, .26, 7), .04, 1.2, "#a88c62")
            P.plate(o, 0, 0, cross(.7, .56, .62, .16), .16, top - .06, "#a09c90")
        elif kind == "rock":                                           # field boulders carrying a cross shaped as a branch
            for k, (a, b, w, h0, h1) in enumerate(((-.22, 0, .6, -.1, .46), (.24, .03, .58, -.1, .42), (0, .08, .78, .38, 1.04), (-.17, .02, .42, .98, 1.26), (.2, .03, .4, .98, 1.22))):
                P.drum(o, a, b, w * .54, w * .38, h0, h1, ("#7f7468", "#877b70", "#786e64")[k % 3], sides=6 + k % 2, turn=23 * k)
            P.box(o, 0, -.3, .5, .16, .42, 1.0, "#80594f")
            P.drum(o, 0, .02, .1, .08, 1.0, 2.2, "#867b69", 7)
            P.bar(o, (-.32, 0, 1.86), (.32, 0, 1.86), .13, .13, "#867b69")
        elif kind == "cast-cross":                                     # a cast cross with a plate at its foot
            P.box(o, 0, 0, .5, .4, -.1, .22, CONCRETE)
            _forged(P, o, 0, .2, 1.75, .85, "#6d673f", "trefoil", False)
            P.box(o, 0, -.05, .58, .03, .34, .74, "#6d673f")
        elif kind == "tube-fence":                                     # a cross of tubes with balls inside a pointed iron railing
            P.box(o, 0, 0, .5, .5, -.1, .42, GRANITE)
            P.drum(o, 0, 0, .035, .035, .42, 2.35, GREY_IRON, 6)
            P.box(o, 0, 0, .85, .06, 1.84, 1.9, GREY_IRON)
            for right, up in ((-.45, 1.87), (.45, 1.87), (0, 2.4)):
                P.ball(o, right, 0, .11, .11, up - .055, up + .055, GREY_IRON)
            P.box(o, 0, -.05, .42, .03, 1.02, 1.32, GREY_IRON)
            _railing(P, o, 1.5, -1.9, .4, .85, "#3b4046")
        elif kind == "cast-box":                                       # an openwork cross on a cast-iron box inside a rusted railing
            P.box(o, 0, 0, .62, .62, -.1, .1, CONCRETE)
            P.box(o, 0, 0, .5, .5, .1, .7, RUST)
            P.drum(o, 0, 0, .4, .16, .7, .9, RUST, 4, 45)
            for s in (-1, 1):                                          # the shaft of two bars with links
                P.bar(o, (s * .08, 0, .88), (s * .05, 0, 2.0), .025, .025, "#54382e")
            for k in range(5):
                P.plate(o, 0, 0, oval(.12, .14, 6), .02, .98 + .2 * k, "#54382e")
            P.box(o, 0, 0, .56, .05, 1.92, 2.02, "#54382e")
            for right, up in ((-.3, 1.88), (.3, 1.88), (0, 2.16)):
                P.plate(o, right, 0, oval(.2, .2, 6), .03, up, "#54382e")
            _railing(P, o, 1.6, -1.8, .45, .8, RUST)
            P.ball(o, -.35, -1.0, .8, 1.1, -.1, .62, GREEN)
        elif kind == "tube-blue":                                      # a slanting cross of green pipe
            P.box(o, 0, 0, .3, .3, -.1, .2, "#2f3c46")
            P.bar(o, (0, 0, .15), (.05, 0, 1.75), .07, .07, "#2f6a63")
            P.bar(o, (-.45, 0, 1.2), (.52, 0, 1.24), .06, .06, "#2f6a63")
            for k in range(4):
                P.plate(o, .015 + .006 * k, -.05, oval(.16, .13, 7), .012, .45 + .16 * k, "#c5c3bb")
        elif kind == "triptych":                                       # three plates and a cross on one long base
            P.box(o, 0, 0, 2.0, .7, -.15, .3, "#8c887a")
            P.box(o, 0, .06, 1.7, .42, .3, .5, "#96928a")
            for right, high, color in ((-.6, .62, "#a49a90"), (0, .56, "#a29f96"), (.6, .62, "#a49a90")):
                P.box(o, right, .08, .54, .2, .5, .5 + high, color)
            P.plate(o, 0, .1, cross(.95, .58, .64, .16), .14, 1.05, "#99968b")
            for s in (-1, 1):
                P.drum(o, 1.05 * s, -.5, .1, .22, -.05, .36, "#8c887a", 7)
    return P


# --- plots, chapel, memorial, fence -------------------------------------------------------------------------------------------------------
def _beds(P, corners, count, kerb="#aaa79c", soil="#6c614d", tone="#b1aea4"):
    """A kerbed frame of several graves side by side: its corners on the plan are the head's left and right, the foot's right and left."""
    a, b, c, d = (at(*p) for p in corners)
    way, wide = bearing(a, b)
    deep = hypot(d[0] - a[0], d[1] - a[1])
    o = ((a[0] + b[0] + c[0] + d[0]) / 4, (a[1] + b[1] + c[1] + d[1]) / 4, way - 90)
    P.box(o, 0, 0, wide, deep, -.15, .2, kerb)
    P.box(o, 0, 0, wide - .36, deep - .36, .1, .22, soil)
    for k in range(count):
        x = (k + .5 - count / 2) * (wide - .36) / count
        P.box(o, x, -.08, (wide - .36) / count * .56, deep - .9, .21, .29, tone)
        P.box(o, x, deep / 2 - .3, .5, .14, .21, .58, tone)
        P.drum(o, x - .1, deep / 2 - .66, .1, .13, .28, .46, PETALS[k % 7], sides=5)
    P.plate(o, 0, deep / 2 - .3, cross(1.3, .6, .68, .1), .1, .5, "#8b8881")


def plots():
    P = Yard()
    _beds(P, [(2858, 3359), (2974, 3273), (2997, 3302), (2901, 3398)], 5)
    _beds(P, [(2163, 1595), (2222, 1533), (2256, 1572), (2197, 1634)], 3)
    # The sisters' plot by the main alley, renewed in white stone: three ranks of five low tombs with small aslant plates.
    a, b, c, d = (at(*p) for p in ((2999, 2444), (3082, 2345), (3201, 2458), (3140, 2575)))
    way, wide = bearing(a, b)
    deep = hypot(d[0] - a[0], d[1] - a[1]) - .4
    white, edge = "#bfbdb6", "#b1aea6"
    o = ((a[0] + b[0] + c[0] + d[0]) / 4, (a[1] + b[1] + c[1] + d[1]) / 4, way - 90)
    P.box(o, 0, 0, wide, deep, -.2, .24, edge)
    P.box(o, 0, 0, wide - .3, deep - .3, .23, .27, "#c6c4bd")
    slab = Yard()
    slab.box(O, 0, 0, .62, 1.5, .26, .42, white)
    slab.plate(O, 0, .3, taper(.5, .5, .5), .06, .47, "#3a3c40", lean=58)
    slab.drum(O, 0, -.45, .06, .08, .42, .56, "#b9a77a", sides=5)
    ranks = [deep / 2 - 1.1, deep / 2 - 2.95, deep / 2 - 5.2]
    P.append(dict(shape="repeat", parts=list(slab), placements=[[*P.at(o, (k - 2) * .95, r), round(o[2], 1)] for r in ranks for k in range(5)]))
    # The long kerbed plots under the oaks, one with posts and a chain along it. Whose they are the pictures do not tell.
    e, n = at(1805, 2161), at(2030, 1962)
    way, long = bearing(e, n)
    o = (*e, way - 90)
    for shift in (0, -1.75):
        P.box(o, long / 2, shift, long, .14, -.15, .2, "#9a978d")
    for x in (0, long):
        P.box(o, x, -.87, .14, 1.75, -.15, .2, "#9a978d")
    shrub = Yard()
    shrub.drum(O, 0, 0, .13, .1, 0, .32, GREEN, sides=6)
    P.append(dict(shape="repeat", parts=list(shrub), placements=[[*P.at(o, .5 + .8 * k, -.25)] for k in range(int(long / .8))]))
    e, n = at(1737, 2158), at(1901, 1999)
    way, long = bearing(e, n)
    o = (*e, way - 90)
    for k in range(5):
        P.box(o, long * k / 4, 0, .16, .16, -.1, .5, "#a3a096")
        if k < 4:
            P.bar(o, (long * k / 4, 0, .42), (long * (k + .5) / 4, 0, .27), .025, .025, "#55514b")
            P.bar(o, (long * (k + .5) / 4, 0, .27), (long * (k + 1) / 4, 0, .42), .025, .025, "#55514b")
    a, b, c, d = (at(*p) for p in ((1751, 2013), (1816, 1911), (1845, 1948), (1760, 2022)))
    way, long = bearing(a, b)
    o = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, way - 90)
    P.box(o, 0, -.85, long, 1.7, -.15, .16, "#96938a")
    P.box(o, 0, -.85, long - .3, 1.4, .15, .18, "#6d6851")
    return P


def chapel():
    """The small chapel of red brick on a green terrace, open arches to the road, under a dark metal roof."""
    P = Yard()
    a, b, c, d = (at(*p) for p in ((2634, 3350), (2750, 3254), (2850, 3364), (2742, 3464)))   # the terrace: back left, back right, front right, front left
    way, wide = bearing(a, b)
    deep = hypot(d[0] - a[0], d[1] - a[1])
    o = ((a[0] + b[0] + c[0] + d[0]) / 4, (a[1] + b[1] + c[1] + d[1]) / 4, way - 90)
    BRICK, DOOR, ROOF, GREENISH = "#79503f", "#5b3029", "#4b4e53", "#7f9084"
    P.box(o, 0, 0, wide, deep, -.6, .82, GREENISH)
    P.box(o, 0, 0, wide + .16, deep + .16, .82, .92, "#825a4e")
    P.box(o, 0, 0, wide - .1, deep - .1, .915, .935, "#83988c")
    P.box(o, 0, -deep / 2 - .1, 1.0, .1, -.4, .8, "#6c3b34")
    y, half, mid = .93, 1.72, .45                                      # the floor, half the walls' length, how far back the chapel stands
    for s in (-1, 1):
        for t in (-1, 1):
            P.box(o, (half - .24) * s, mid + (half - .24) * t, .48, .48, y, y + 2.65, BRICK, pattern="brick")
    P.box(o, 0, mid, 2 * half, 2 * half, y + 2.32, y + 2.66, BRICK, pattern="brick")
    opening = arch(2 * half - .96, 2.24, .75, 8)                       # a wall over each arch: the block less the opening, in two halves
    top = 2.34
    for turn in (0, 90, 180, 270):
        spandrel = [[p[0], p[1]] for p in opening[2:]]
        right = [[half - .47, top], *[p for p in spandrel if p[0] >= -1e-9]]
        P.append(dict(shape="plate", at_m=P.at((*P.at(o, 0, mid), o[2] + turn), 0, half - .14), outline=[*right, [0, top]], thick_m=.26, from_m=y, turn_deg=round(o[2] + turn, 1), color=BRICK, pattern="brick"))
        left = [[-p[0], p[1]] for p in reversed(right)]
        P.append(dict(shape="plate", at_m=P.at((*P.at(o, 0, mid), o[2] + turn), 0, half - .14), outline=[[0, top], *left], thick_m=.26, from_m=y, turn_deg=round(o[2] + turn, 1), color=BRICK, pattern="brick"))
    inner = arch(2 * half - 1.0, 2.2, .72, 8)
    P.plate(o, 0, mid - half + .34, inner, .06, y, DOOR)               # the doors, with two panes under the arch and white cloths behind them
    for s in (-1, 1):
        P.plate(o, .4 * s, mid - half + .3, [[-.26, 0], [.26, 0], [.26, .62 if s > 0 else .85], [-.26, .85 if s > 0 else .62]], .02, y + 1.12, "#c4bfb4")
        P.bar(o, (.4 * s, mid - half + .285, y + 1.12), (.4 * s, mid - half + .285, y + 1.95), .04, .02, DOOR)
    for turn in (90, 180, 270):
        P.plate((*P.at(o, 0, mid), o[2] + turn), 0, half - .36, inner, .05, y, "#76655a")
    q = (*P.at(o, 0, mid), o[2])
    P.drum(q, 0, 0, 3.32, .12, y + 2.62, y + 4.3, ROOF, 4, 45)
    P.box(q, 0, 0, 4.64, 4.64, y + 2.56, y + 2.63, "#3f4246")
    for k in range(6):
        P.drum(o, -1.4 + .5 * k + (.25 if k > 2 else 0), -deep / 2 + .3, .06, .06, y, y + .2, ("#8d3b36", "#b7b3a8", "#5f6b52")[k % 3], sides=6)
    return P


def memorial():
    """Across the lane: the grave of twenty-two soldiers of the Home Army and civilians murdered at Serwy on 2 June 1944, brought here in 2013 (its own plate says so), and a tall cross of a peeled trunk on a cairn."""
    P = Yard()
    o = (*at(517, 2548), 318.0)
    P.box(o, 0, 0, 2.05, 4.9, -.2, .1, "#97907f")
    P.box(o, 0, .1, 1.45, 4.2, .09, .125, "#a8a498")
    stones = ("#8a7d72", "#a39c8f", "#7c7770", "#96867a")
    for k in range(20):                                                # cobbles set in the rim
        for s in (-1, 1):
            P.drum(o, .87 * s, -2.3 + .24 * k, .12, .1, .08, .14, stones[(k * 3 + s) % 4], sides=6, turn=17 * k)
    for k in range(6):
        P.drum(o, -.62 + .25 * k, -2.3, .12, .1, .08, .14, stones[k * 5 % 4], sides=6, turn=11 * k)
    grey, black = "#85888b", "#26282b"
    d = 1.75
    P.box(o, 0, d, 1.5, .5, .05, .25, grey)
    P.box(o, 0, d, 1.25, .36, .25, 1.35, grey)
    P.box(o, 0, d - .19, 1.0, .03, .36, 1.26, black)
    P.box(o, 0, d, 1.02, .32, 1.35, 1.86, grey)
    P.box(o, 0, d - .17, .82, .03, 1.42, 1.79, black)
    P.box(o, 0, d, .48, .26, 1.86, 2.26, grey)
    P.plate(o, 0, d - .135, [[-.09, 0], [.09, 0], [.14, .2], [.05, .17], [0, .24], [-.05, .17], [-.14, .2]], .02, 1.94, "#b9babb")
    P.plate(o, 0, d, cross(1.05, .6, .66, .17), .17, 2.24, grey)
    for x, y, r, color in ((-.35, .95, .26, "#8d3f49"), (.1, 1.05, .3, "#b9a7a0"), (.42, .8, .22, "#a3596a"), (-.05, .55, .24, "#7a4a4e"), (.05, .1, .16, "#8d4a5e")):
        P.drum(o, x, y, r, r * .5, .11, .11 + r * .9, color, sides=7)
        P.drum(o, x, y, r + .06, r, .1, .1 + r * .4, "#56683f", sides=7)
    q = (*at(450, 2583), 318.0)
    for k in range(13):
        a = 27.7 * k
        P.ball((q[0], q[1], a), 0, .42 - .12 * (k % 2), .42, .36, -.05 + .2 * (k % 2), .3 + .2 * (k % 2), stones[k % 4])
    P.drum(q, 0, 0, .17, .12, -.2, 8.2, "#a3998a", 8)
    P.bar(q, (-1.45, 0, 6.75), (1.45, 0, 6.75), .19, .19, "#978d7e")
    return P


GATES = dict(west=((433, 2742), (532, 2800)), north=((3385, 78), (3478, 128)), wicket=((4278, 531), (4302, 542)))
PICKETS = [[(150, 2580), (433, 2742)], [(532, 2800), (960, 3012), (1400, 3250), (2050, 3620), (2690, 3995)], [(3478, 128), (3850, 292), (4278, 531)],
           [(4302, 542), (4432, 612), (4422, 900), (4402, 1080), (4345, 1340), (4210, 1800)]]
BOARDS = [[(2690, 3995), (2960, 3700), (3065, 3570), (3420, 3150), (3760, 2700), (4020, 2260), (4210, 1800)]]
PALE = 2.4


def _picket_panel():
    P = Yard()
    P.box(O, PALE / 2, 0, PALE, .22, -.3, .14, BASE)
    P.box(O, 0, .02, .1, .11, .1, 1.3, "#463a32")
    for up in (.36, 1.0):
        P.box(O, PALE / 2, .026, PALE, .035, up, up + .07, "#574738")
    for k in range(15):
        P.plate(O, .1 + .157 * k, -.005, [[-.048, 0], [.048, 0], [.048, .97], [0, 1.02], [-.048, .97]], .022, .22, ("#6c5747", "#625041", "#75604e")[k % 3])
    return P


def _along(lines, step):
    """Places along lines of the plan, each turned to run to the right along its line."""
    places = []
    for line in lines:
        for a, b in zip(line, line[1:]):
            a, b = at(*a), at(*b)
            way, long = bearing(a, b)
            n = max(1, round(long / step))
            places += [[round(a[0] + (b[0] - a[0]) * k / n, 3), round(a[1] + (b[1] - a[1]) * k / n, 3), round(way - 90, 1), [round(long / n / step, 3), 1, 1]] for k in range(n)]
    return places


def fence():
    P = Yard()
    P.append(dict(shape="repeat", parts=list(_picket_panel()), placements=_along(PICKETS, PALE)))
    boards = Yard()                                                    # the close boards on the side of the hollow
    boards.box(O, PALE / 2, 0, PALE, .27, -.3, .12, BASE)
    boards.box(O, 0, .065, .1, .1, .1, 1.4, "#463a32")
    boards.box(O, PALE / 2, 0, PALE, .04, .14, 1.36, "#695243", pattern="timber_upright")
    P.append(dict(shape="repeat", parts=list(boards), placements=_along(BOARDS, PALE)))
    leaf = Yard()                                                      # a leaf of flat bars rising in a curve, with points
    rise = lambda t: 1.35 + .3 * t * (2 - t)  # noqa: E731
    for k in range(11):
        t = k / 10
        leaf.box(O, .04 + 1.72 * t, 0, .03, .03, .06, rise(t) + .1, WIRE)
    for up in (.12, .34, 1.12):
        leaf.box(O, .9, 0, 1.76, .035, up, up + .04, WIRE)
    for k in range(5):
        leaf.bar(O, (.04 + .344 * k, 0, rise(k / 5)), (.04 + .344 * (k + 1), 0, rise((k + 1) / 5)), .035, .04, WIRE)
    leaves, posts = [], []
    for name, (a, b) in GATES.items():
        a, b = at(*a), at(*b)
        way, long = bearing(a, b)
        o = (*a, way - 90)
        ends = [0.0, long]
        if name == "west":                                             # a wicket beside the two leaves, all shut
            ends.insert(1, 1.15)
            leaves.append([*P.at(o, .06), o[2], [1.03 / 1.8, 1, 1]])
        if name != "wicket":
            half = (long - ends[-2]) / 2 if name == "west" else long / 2
            start = ends[-2] if name == "west" else 0.0
            swing = 0 if name == "west" else 62                        # the north gate stands open on the photograph
            leaves.append([*P.at(o, start + .06), round(o[2] - swing, 1), [(half - .08) / 1.8, 1, 1]])
            leaves.append([*P.at(o, long - .06), round(o[2] + 180 + swing, 1), [(half - .08) / 1.8, 1, 1]])
        else:
            leaves.append([*P.at(o, .06), o[2], [(long - .1) / 1.8, 1, .92]])
        posts += [(*P.at(o, s), o[2]) for s in ends]
    P.append(dict(shape="repeat", parts=list(leaf), placements=leaves))
    for o in posts:
        P.box(o, 0, 0, .12, .12, -.3, 1.62, "#464b50")
        P.box(o, 0, 0, .15, .15, 1.62, 1.66, "#3a3f44")
    return P


def cemetery():
    parts = [*ordinary(), *characteristic(), *plots(), *chapel(), *memorial(), *fence()]
    shown = [f"Studzieniczna cmentarz grób {k:02}.jpg" for k in range(1, 47) if k != 8]
    photo = lambda t, a, lic, d: dict(name=f"Wikimedia Commons, {t} ({a})", url="https://commons.wikimedia.org/wiki/File:" + t.replace(" ", "_"), license=lic, date=d, status="Observed")  # noqa: E731
    return dict(target=f"osm-way-{WAY}-memorial-0", recipe="stacked_shapes", name="Cmentarz parafialny w Studzienicznej", params=dict(parts=parts),
                evidence=f"The burial ground of the parish in the wood by the road, in the register of monuments since 1991 (no. 825, by Polish Wikipedia); its beginnings are put at 1832 by one guide and in the second half of the 19th century by the register. "
                         f"{len(STORE['graves'])} graves stand where the GUGiK orthophotos of 2019 and 2025 show a slab, with its size, direction and tone of stone; under the trees their number and colour are less sure. Their headstones are of a dozen "
                         "reusable forms, chosen at random. Twenty-eight older or uncommon stones are drawn after photographs of March 2022 (looked at, not copied): their forms are seen, but where each stands is a guess, except the sisters' plot, the memorial "
                         "and the dark obelisk with the angel and the twin stones, placed from the photographs. The fence, gates and the brick chapel come from Street View of August 2024, the chapel's roof (4.3 m over its terrace) from the GUGiK surface model. "
                         "Across the lane inside the gate: the grave of twenty-two soldiers of the Home Army and civilians murdered by the German occupiers at Serwy on 2 June 1944, buried here on 22 November 2013 (from its plate), with a tall wooden cross. Estimated: all heights, the fence in the trees on the east, the use of the long kerbed plots. All names, dates and inscriptions are left out.",
                sources=[dict(name="OpenStreetMap contributors", url=f"https://www.openstreetmap.org/way/{WAY}", license="ODbL 1.0", date="2026-12-18", status="Observed"),
                         photo("Cemetery in Studzieniczna 01.JPG", "Witia", "CC BY-SA 3.0", "2012-11-01"), *(photo(t, "Zala", "CC BY-SA 4.0", "2022-03-19") for t in shown),
                         dict(name="GUGiK orthophotos of 2019 and 2025; NMPT and NMT", url="https://mapy.geoportal.gov.pl/", license="Open data; consulted as reference", date="2026-12-22", status="Derived"),
                         dict(name="Street View, August 2024", url="https://www.google.com/maps/", license="Consulted as reference", date="2026-12-22", status="Observed"),
                         dict(name="Wikipedia, Cmentarz w Studzienicznej", url="https://pl.wikipedia.org/wiki/Cmentarz_w_Studzienicznej", license="Consulted as reference", date="2026-12-22", status="Observed")])


def paths():
    """The two alleys that show as trodden sand between the graves, and the grass round the memorial, as ground cover for overlays.json."""
    from shapely.geometry import LineString
    out = []
    for k, (line, wide) in enumerate((([(1990, 3265), (2380, 2915), (2700, 2600), (2960, 2350), (3180, 2080)], 2.4), ([(2330, 1880), (2400, 1960), (2560, 2180), (2800, 2290), (2960, 2450), (3130, 2620), (3330, 2700)], 2.2))):
        area = LineString([at(*p) for p in line]).buffer(wide / 2, quad_segs=2)
        ring = [[round(MIDDLE[0] + x / KX, 7), round(MIDDLE[1] + y / KY, 7)] for x, y in area.exterior.coords]
        out.append(dict(type="Feature", id=f"study-cmentarz-studzieniczna-aleja-{k}", properties=dict(kind="parcel", attribution="Domy Augustowa, own reading of the GUGiK orthophoto", status="Derived", parcelCover="earth"),
                        geometry=dict(type="Polygon", coordinates=[ring])))
    grass = [[round(MIDDLE[0] + x / KX, 7), round(MIDDLE[1] + y / KY, 7)] for x, y in (at(*p) for p in ((330, 2420), (560, 2380), (700, 2470), (600, 2590), (480, 2700), (340, 2660), (330, 2420)))]
    out.append(dict(type="Feature", id="study-cmentarz-studzieniczna-trawa", properties=dict(kind="parcel", attribution="Domy Augustowa, own reading of the GUGiK orthophoto", status="Derived", parcelCover="meadow"),
                    geometry=dict(type="Polygon", coordinates=[grass])))
    return out


def before():
    """The same cemetery about 1939, for the view "Dawniej": it was there, but no plan of it is known to us."""
    return dict(target=f"osm-way-{WAY}-memorial-0", recipe="grave_field", name="Cmentarz parafialny w Studzienicznej",
                params=dict(style="old", fill=.42, spacing_m=2.4, row_gap_m=3.6, scatter_m=.3, turn_deg=5, clearing_m=18, clearings=.35, margin_m=4, yaw_deg=40),
                evidence="The cemetery is older than the war: the register of monuments puts it in the second half of the 19th century, one guide in 1832, and obelisks and forged crosses of the years before 1939 still stand. How far it reached then is not known to us, so the outline is "
                         "today's and the graves are thinned out with bare patches: an illustration, not a record. Today's fence, chapel, memorial and granite are left out.",
                sources=["https://pl.wikipedia.org/wiki/Cmentarz_w_Studzienicznej", "https://commons.wikimedia.org/wiki/Category:Cemetery_in_Studzieniczna"])


def plant():
    """The tall trees inside the fence are pines (the leafless picture of 2019 shows which ones are green); the height model had taken the chapel's roof for a tree."""
    path = HERE / "trees.json"
    text = path.read_text()
    store = json.loads(text)
    pines, roof = {tuple(p) for p in STORE["pines"]}, at(2725, 3345)
    out = []
    for lon, lat, high, crown, form in store["trees"]:
        if hypot((lon - MIDDLE[0]) * KX - roof[0], (lat - MIDDLE[1]) * KY - roof[1]) < 2.5 and high < 6:
            continue
        if (lon, lat) in pines and form == "broadleaf":
            crown, form = min(crown, 8.5), "pine"
        out.append([lon, lat, high, crown, form])
    if out != store["trees"]:
        store["trees"] = out
        path.write_text(json.dumps(store, ensure_ascii=False, separators=(",", ":")) + ("\n" if text.endswith("\n") else ""))
