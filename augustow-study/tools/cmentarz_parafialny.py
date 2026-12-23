"""The parish cemetery of Augustów between ulica Zarzecze and Szpitalna.

What it rests on. The GUGiK orthophotos of spring 2019 and of 2025: a program looked for rectangles along the rows on both, dropped the shadows of the
headstones (dark on both pictures, where black granite still shines) and was checked on enlargements; heritage/augustow-groby.json keeps the place, size,
direction and tone of stone of every grave found, the alleys and nothing else. Red slabs, close to the colour of the earth, came in a second search of the ground left over. Where crowns hide the ground on both pictures (some 9 % of it) the rows are
carried on by guess. The end where the headstone stands was read off the shadows and evened out among neighbours: one way throughout in the new sections, less sure in the old part and a guess among the pines.
Fences, walls and gates: Street View of August and September 2024. The old graves are drawn after 552 photographs on Wikimedia Commons (2011 to 2024), most
of them with the position where the photograph was taken: those graves stand within some 5 m of their real places. The plan of the cemetery on mogily.pl was looked at for
the sections and alleys under the trees, and some fifty of its photographs for the kinds of stones in each section; nothing was copied from it.

No name, date or inscription is drawn or written down anywhere, nor any lamp that glows."""
import json
from math import atan2, cos, degrees, hypot, pi, radians, sin
from pathlib import Path

from cmentarz_studzieniczna import _forged, _obelisk, _posts, _railing
from nagrobki import Yard, arch, bearing, cross, oval, ring, taper

WAY = "245181985"
HERE = Path(__file__).resolve().parents[1]
STORE = json.loads((HERE / "heritage/augustow-groby.json").read_text())
FIT = ((.04149934, -.00233702, -210.07426567), (-.00233881, -.04153113, 261.81423124))     # from the plan's cells to metres east and north of the middle of the outline
MIDDLE = (22.989412696119803, 53.850227401653044)
KX, KY = 65660.0, 111132.0
O = (0.0, 0.0, 0.0)                                                    # a prototype: the head to the north
CELL, FAR, REACH = 100, 75, 480                                       # groups of repeated graves, metres: their size, where the plain model takes over, where it ends
GONE = ["689299340", "689299341", "689299342", "689299343", "689299344", "689299747", "689299748", "689299749", "689299750", "690576315", "690576316", "690576317", "690576318",
        "690576319", "690576320", "690576321", "690576324", "692246096", "692246097", "692246098"]
WHY = "An alley of the parish cemetery: laid as ground at its place on the orthophoto (tools/cmentarz_parafialny.py)."


def at(x, y):
    """Metres east and north of the middle of the outline, from the cells of the plan."""
    return tuple(round(a * x + b * y + c, 3) for a, b, c in FIT)


def way(a, b):
    """The bearing from one cell of the plan to another."""
    return bearing(at(*a), at(*b))[0]


def lonlat(x, y):
    e, n = at(x, y)
    return [round(MIDDLE[0] + e / KX, 7), round(MIDDLE[1] + n / KY, 7)]


# --- ordinary graves ----------------------------------------------------------------------------------------------------------------------
# The forms are drawn in greys and take the tone of their stone from the place where they stand.
TINTS = {"k": ("#4b4d52", "#54565a"), "d": ("#6c6e72", "#77736f"), "g": ("#93928d", "#8a8c8f"), "l": ("#aeaca4", "#b3aea2"), "p": ("#c6c3ba", "#bfb9ab"), "r": ("#8b6259", "#7d5950"), "R": ("#94594c", "#7c4a42"), "v": ("#8b8a82", "#7c7d78")}
KERB, SLAB, STONE, DARK, SOIL, GREEN = "#d6d6d6", "#ededed", "#f7f7f7", "#4c4c4c", "#a08e74", "#8fae6c"
SIZE = {"single": (1.0, 2.2), "double": (2.0, 2.45), "obelisk": (.9, .9)}


def _slab(P, wide, long, parts=1, bed=False):
    P.block(O, 0, 0, wide, long, -.6, .2, KERB)
    if bed:
        P.block(O, 0, -.12, wide - .28, long - .62, .19, .225, SOIL)
        P.block(O, .06, -.2, (wide - .34) * .7, long * .42, .2, .4, GREEN, top=((wide - .34) * .45, long * .28))
        return
    each = (wide - .12) / parts
    for k in range(parts):
        P.block(O, (k + .5 - parts / 2) * each, -.13, each - .05 * (parts > 1), long - .4, .19, .3, SLAB)


def _mark(P, right, deep, low, high, wide, thick, color):
    """A cross of two pieces, for what is repeated thousands of times."""
    P.block(O, right, deep, thick, thick * .9, low, low + high, color)
    P.box(O, right, deep, wide, thick * .8, low + high * .64, low + high * .64 + thick, color)


def _form(name):
    """(near parts, far parts) of one form."""
    P, F = Yard(), Yard()
    double = name[0] == "D"
    wide, long = SIZE["double" if double else "single"]
    back = long / 2 - .2
    if name != "O":
        F.block(O, 0, 0, wide, long, -.6, .29, SLAB)
    if name == "S1":                                                   # a rounded tablet on a base
        _slab(P, wide, long)
        P.block(O, 0, back, .84, .3, .19, .4, KERB)
        P.plate(O, 0, back, arch(.74, .8, .2, 4), .13, .39, STONE)
        P.block(O, 0, back - .068, .4, .02, .62, .95, DARK)
        F.block(O, 0, back, .74, .2, .2, 1.17, STONE)
    elif name == "S2":                                                 # cut aslant, as they are made today
        _slab(P, wide, long)
        P.block(O, 0, back, .84, .28, .19, .36, KERB)
        P.plate(O, 0, back, [[-.38, 0], [.38, 0], [.38, .58], [.2, .8], [-.06, .88], [-.38, .7]], .12, .35, STONE)
        _mark(P, -.2, back - .06, .52, .44, .24, .045, "#9c9c9c")
        F.block(O, 0, back, .76, .16, .2, 1.13, STONE)
    elif name == "S3":                                                 # terrazzo: a pedestal with a cross
        _slab(P, wide, long)
        P.block(O, 0, back, .62, .34, .19, .86, STONE, top=(.52, .28))
        P.block(O, 0, back - .165, .34, .03, .4, .72, DARK)
        _mark(P, 0, back, .85, .82, .5, .11, STONE)
        F.block(O, 0, back, .58, .32, .2, 1.6, STONE, top=(.16, .1))
    elif name == "S4":                                                 # an open bed in a kerb under a low cross
        _slab(P, wide, long, bed=True)
        P.block(O, 0, back, .46, .24, .19, .5, STONE)
        _mark(P, 0, back, .48, .95, .5, .09, STONE)
        F.block(O, 0, back, .34, .16, .2, 1.4, STONE, top=(.12, .1))
    elif name == "D1":                                                 # one wide stone with a wave on top
        _slab(P, wide, long, 2)
        P.block(O, 0, back, 1.72, .32, .19, .42, KERB)
        P.plate(O, 0, back, [[-.78, 0], [.78, 0], [.78, .56], [.46, .74], [.1, .72], [-.2, .84], [-.5, .84], [-.78, .64]], .14, .41, STONE)
        _mark(P, .42, back - .065, .5, .5, .28, .05, "#a9a9a9")
        F.block(O, 0, back, 1.6, .2, .2, 1.18, STONE)
    elif name == "D2":                                                 # two tablets and a cross between them
        _slab(P, wide, long, 2)
        P.block(O, 0, back, 1.8, .32, .19, .42, KERB)
        for s in (-1, 1):
            P.plate(O, .48 * s, back, arch(.68, .72, .2, 4), .13, .41, STONE)
        _mark(P, 0, back, .41, 1.12, .4, .1, "#bdbdbd")
        F.block(O, 0, back, 1.62, .18, .2, 1.05, STONE)
    elif name == "D3":                                                 # the older kind: a wide pedestal with plaques and one cross
        _slab(P, wide, long, 2)
        P.block(O, 0, back, 1.5, .36, .19, .66, STONE)
        P.block(O, 0, back, .6, .32, .65, 1.02, STONE, top=(.48, .28))
        _mark(P, 0, back, 1.0, .82, .52, .13, STONE)
        for s in (-1, 1):
            P.block(O, .47 * s, back - .18, .36, .02, .28, .58, DARK)
        F.block(O, 0, back, 1.4, .34, .2, 1.6, STONE, top=(.24, .14))
    elif name == "D4":                                                 # a wide low stone with a cross beside it, a bed in front
        _slab(P, wide, long, bed=True)
        P.block(O, .16, back, 1.36, .3, .19, .98, STONE, top=(1.3, .16))
        _mark(P, -.74, back, .19, 1.25, .42, .1, STONE)
        P.block(O, .16, back - .13, .8, .05, .5, .82, DARK)
        F.block(O, .16, back, 1.34, .24, .2, .98, STONE)
    elif name == "O":                                                  # an old obelisk with a cross, no slab
        P.block(O, 0, 0, .86, .7, -.6, .14, "#c9c5bb")
        P.block(O, 0, 0, .66, .5, .13, .44, "#dddad2")
        P.block(O, 0, 0, .5, .36, .43, 1.62, STONE, top=(.38, .28))
        _mark(P, 0, 0, 1.6, .72, .46, .1, "#e6e2d8")
        F.block(O, 0, 0, .6, .46, -.6, 1.62, STONE, top=(.38, .28))
        F.block(O, 0, 0, .2, .09, 1.62, 2.3, STONE)
    return P, F


def _pick(x, y, options, salt=0):
    return options[(x * 7919 + y * 104729 + salt * 31) % 1009 % len(options)]


# What stands in which part, by eye from the photographs: polished granite in the new sections, terrazzo and crosses in the wood, all kinds in the old part.
SINGLES = {"n": {"": ("S1", "S2", "S2", "S1"), "v": ("S4",)}, "t": {"": ("S2", "S1", "S3"), "v": ("S4",), "g": ("S3", "S1", "S4"), "l": ("S3", "S1")},
           "m": {"": ("S1", "S2", "S3"), "g": ("S3", "S1", "S4", "S3", "O"), "l": ("S3", "S4", "S1"), "p": ("S3", "S1"), "r": ("S1", "O", "S2"), "v": ("S4",), "d": ("S1", "S3", "S4", "O")},
           "c": {"": ("S1", "S3", "S2"), "g": ("S3", "S4", "S3"), "l": ("S3", "S4"), "p": ("S3",), "v": ("S4",), "d": ("S1", "S3")}}
DOUBLES = {"n": {"": ("D1", "D1", "D2"), "l": ("D1", "D2"), "v": ("D4",)}, "t": {"": ("D1", "D2"), "g": ("D1", "D3", "D2"), "l": ("D3", "D1"), "v": ("D4",)},
           "m": {"": ("D1", "D2", "D1"), "g": ("D3", "D1", "D4", "D2"), "l": ("D3", "D2", "D4"), "p": ("D3", "D2"), "v": ("D4",)},
           "c": {"": ("D1", "D2", "D3"), "g": ("D3", "D2", "D4"), "l": ("D3", "D2"), "p": ("D2", "D3"), "v": ("D4",)}}
PETALS = ("#a35560", "#c4a860", "#cfc9bd", "#7d6788", "#b0755a", "#c0a0aa")


def _posies():
    """Vases, wreaths and unlit lamps: seen only from near by."""
    out = []
    for k in range(3):
        P = Yard()
        for right, deep, j in ((-.22, .3, k), (.24, .12, k + 2), (.05, -.55, k + 4))[:2 + k % 2]:
            P.block((0, 0, 30 * j), right, deep, .12, .12, .28, .4, "#6d675d", top=(.17, .17))
            P.block((0, 0, 30 * j + 15), right, deep, .32, .3, .37, .5 + .01 * j, PETALS[j % 6], top=(.17, .16))
            P.block((0, 0, 30 * j + 50), right, deep, .36, .34, .36, .43, "#5b7243", top=(.2, .2))
        for right, deep, c in ((.02, .34, "#743a35"), (-.1, .1, "#aaa79f"), (.3, -.2, "#6a4a3a"))[:3 - k % 2]:
            P.block(O, right, deep, .085, .085, .28, .45, c)
            P.block(O, right, deep, .1, .1, .45, .52, "#4b4a47", top=(.03, .03))
        out.append(P)
    return out


def ordinary():
    groups, flowers = {}, ([], [], [])
    tints = [c for pair in TINTS.values() for c in pair]
    first = {key: 2 * k for k, key in enumerate(TINTS)}
    for x, y, towards, wide, long, tone, part in STORE["graves"]:
        narrow = wide < 1.5
        table = (SINGLES if narrow else DOUBLES)[part]
        form = _pick(x, y, table.get(tone, table[""]))
        e, n = at(x, y)
        turn = round(towards + _pick(x, y, (-2, -1, 0, 1, 2), 3), 1)
        tall = _pick(x, y, (.86, .93, 1, 1.05, 1.12), 9)
        base = SIZE["single" if narrow else "double"]
        scale = [tall, tall, tall * 1.05] if form == "O" else [round(wide / base[0], 2), round(long / base[1], 2), tall]
        groups.setdefault(form, []).append([e, n, turn, scale, first[tone] + _pick(x, y, (0, 1), 5)])
        if form != "O" and (x * 31 + y * 17) % 10 < 6:
            flowers[_pick(x, y, (0, 1, 2), 7)].append([e, n, turn])
    out = []
    for form, places in sorted(groups.items()):
        near, far = _form(form)
        out.append(dict(shape="repeat", parts=list(near), far=dict(parts=list(far), beyond_m=FAR), cell_m=CELL, reach_m=REACH, tints=tints, placements=places))
    for posy, places in zip(_posies(), flowers):
        out.append(dict(shape="repeat", parts=list(posy), cell_m=50, reach_m=60, placements=places))
    return out


# --- old graves, drawn by hand after their photographs ------------------------------------------------------------------------------------
GRANITE, RED, BROWN, SAND, CONCRETE, BLACK, CAST, RUSTY, FIELD, PALE = "#85837d", "#8d675d", "#74614f", "#a3906b", "#8f8c82", "#45474b", "#3b3c40", "#58403a", "#7f7468", "#aaa69b"


def _pillar(P, o, color, low=.42, top=.34, high=1.3, base=CONCRETE):
    P.block(o, 0, 0, low + .3, low + .24, -.6, .15, base)
    P.block(o, 0, 0, low + .12, low + .08, .14, .36, base)
    P.block(o, 0, 0, low, low * .82, .35, .35 + high, color, top=(top, top * .82))
    P.block(o, 0, -low * .4, low * .62, .035, .35 + high * .32, .35 + high * .72, "#6a665f")
    return .35 + high


def _cast_cross(P, o, low, high, span, color, plate=True):
    """An openwork cast-iron cross: a shaft of two bars with rings between them, ends like clover leaves."""
    y = low + high * .7
    for s in (-1, 1):
        P.bar(o, (.055 * s, 0, low), (.045 * s, 0, low + high * .93), .022, .03, color)
        P.bar(o, (-span / 2 + .1, 0, y + .045 * s), (span / 2 - .1, 0, y + .045 * s), .03, .022, color)
    for k in range(int(high / .24)):
        P.plate(o, 0, 0, ring(.11, .2, .02, 6), .018, low + .04 + .24 * k, color)
    for right, up in ((-span / 2 + .02, y), (span / 2 - .02, y), (0, low + high)):
        for a, b in ((-.07, -.05), (.07, -.05), (0, .06)):
            P.plate(o, right + a, 0, ring(.15, .15, .03, 6), .025, up + b - .07, color)
    P.plate(o, 0, 0, ring(.26, .26, .03, 8), .02, y - .13, color)
    if plate:
        P.block(o, 0, -.03, .42, .03, low + high * .3, low + high * .48, color)


def _rock(P, o, color, wide, high, thick=.34, seed=0):
    """A rough stone with a dressed face."""
    w = wide / 2
    P.plate(o, 0, 0, [[-w, -.4], [w, -.4], [w * 1.04, high * .5], [w * .8, high * .86], [w * .25, high], [-w * .5, high * .95], [-w * .92, high * .72], [-w * 1.05, high * .3]], thick, -.12, color, lean=2 + seed % 3)
    P.plate(o, 0, -thick / 2 - .004, [[-w * .72, 0], [w * .72, 0], [w * .7, high * .46], [-w * .72, high * .5]], .03, high * .2, "#8b7a70" if color != GRANITE else "#78756f", lean=2 + seed % 3)
    return high - .14


def _aedicule(P, o, color, high=1.25, wide=.62):
    """A pedestal, a body with a sunk arched field, a cornice and a cross."""
    P.block(o, 0, 0, wide + .34, .62, -.6, .14, CONCRETE)
    P.block(o, 0, 0, wide + .2, .52, .13, .52, CONCRETE, top=(wide + .12, .46))
    P.block(o, 0, 0, wide, .38, .51, .51 + high, color)
    P.plate(o, 0, -.185, arch(wide * .72, high * .8, None, 6), .035, .51 + high * .08, "#c3beb1" if color == PALE else "#a5a197")
    P.block(o, 0, 0, wide + .16, .5, .5 + high, .6 + high, color)
    P.plate(o, 0, 0, [[-wide / 2 - .06, 0], [wide / 2 + .06, 0], [0, .2]], .4, .6 + high, color)
    P.plate(o, 0, 0, cross(.72, .46, .62, .12), .12, .74 + high, color)


def old():
    P = Yard()
    for j, (kind, x, y, towards) in enumerate(STORE["old"]):
        o = (*at(x, y), towards)
        shade = {"pink": RED, "dark": "#5b5a59", "sand": SAND, "pale": PALE}.get(kind.split("-")[-1], (GRANITE, BROWN, "#8b7768")[j % 3])
        if kind.startswith("ob"):
            tall = "tall" in kind
            top = _obelisk(P, o, shade, .62 if tall else .52, .46 if tall else .4, 2.1 if tall else 1.35, .36)
            if "iron" in kind:
                _forged(P, o, 0, top - .05, 1.0, .58, CAST if "dark" in kind else RUSTY, "lily" if j % 2 else "trefoil")
            elif "cross" in kind or tall:
                P.plate(o, 0, 0, cross(.78, .5, .64, .13), .13, top - .06, shade if "pale" not in kind else "#c9c6bd")
            if "dark" in kind or tall:
                _posts(P, o, CONCRETE, .75, 1.9)
        elif kind == "pillar-iron":
            top = _pillar(P, o, GRANITE)
            _forged(P, o, 0, top, .95, .56, CAST)
        elif kind in ("ped-cross", "ped-white"):
            c = PALE if kind == "ped-white" else GRANITE
            P.block(o, 0, 0, .9, .74, -.6, .3, CONCRETE)
            P.block(o, 0, 0, .56, .42, .29, 1.2, c, top=(.44, .34))
            P.block(o, 0, 0, .54, .44, 1.19, 1.28, c)
            P.plate(o, 0, 0, cross(.95, .56, .62, .15), .14, 1.27, c)
            P.plate(o, 0, -.09, cross(.4, .32, .66, .04), .03, 1.62, "#6d6148")
        elif kind == "black-cross":                                    # a black cross on a pedestal inside a low iron railing
            P.block(o, 0, 0, 1.0, .9, -.6, .16, CONCRETE)
            P.block(o, 0, 0, .74, .6, .15, .42, BLACK)
            P.block(o, 0, 0, .56, .46, .41, 1.0, BLACK, top=(.5, .4))
            P.plate(o, 0, 0, cross(1.15, .72, .62, .17), .17, .99, BLACK)
            _railing(P, o, 1.9, -1.9, .6, .62, CAST, .2)
        elif kind in ("cast-green", "cast-red", "cast-rock"):
            c = {"cast-green": "#4c5b57", "cast-red": "#5d5f62", "cast-rock": "#70716e"}[kind]
            if kind == "cast-green":
                P.block(o, 0, 0, .7, .6, -.6, .34, BLACK if j % 2 else "#a09d93")
                low = .33
            elif kind == "cast-red":
                low = _pillar(P, o, RED, .5, .44, .85)
            else:
                low = _rock(P, o, FIELD, .8, 1.0, .5)
            _cast_cross(P, o, low, 1.55, .85, c, kind == "cast-green")
        elif kind in ("cast-pillar", "cast-pediment"):
            P.block(o, 0, 0, .8, .62, -.6, .16, "#8f8b7e")
            P.block(o, 0, 0, .62, .48, .15, .34, BLACK)
            high = 1.35 if kind == "cast-pillar" else 1.6
            P.block(o, 0, 0, .46, .36, .33, high, BLACK, top=(.42, .33))
            P.block(o, 0, 0, .58, .48, high - .01, high + .09, BLACK)
            if kind == "cast-pediment":
                P.plate(o, 0, 0, [[-.31, 0], [.31, 0], [.33, .14], [0, .2], [-.33, .14]], .44, high + .08, BLACK)
                P.plate(o, 0, 0, cross(.62, .38, .62, .08, .03), .07, high + .26, BLACK)
            else:
                P.plate(o, 0, -.185, oval(.24, .4, 8), .04, .62, "#5e5f63")
                _cast_cross(P, o, high + .08, 1.0, .5, BLACK, False)
        elif kind == "iron-block":
            P.block(o, 0, 0, .95, .75, -.6, .36, "#7d776b")
            P.block(o, 0, 0, .66, .5, .35, .78, CAST, top=(.6, .44))
            P.block(o, 0, 0, .72, .56, .77, .83, CAST, top=(.3, .24))
            P.plate(o, 0, 0, cross(1.75, .95, .7, .13, .03), .1, .82, RUSTY)
            P.plate(o, 0, -.06, cross(.55, .5, .72, .045), .04, 1.72, "#77787a")
        elif kind.startswith("rock"):
            c = {"pink": "#80695f", "dark": "#5a5856"}.get(kind[5:], GRANITE)
            top = _rock(P, o, c, .72, 1.05 + .1 * (j % 3), .3, j)
            if j % 2 or kind == "rock-pink":
                P.plate(o, 0, 0, cross(.95, .54, .62, .14), .13, top - .06, c)
            else:
                _forged(P, o, 0, top - .05, .85, .5, CAST)
        elif kind == "trunk":                                          # a stone tree trunk with a cross as its crown
            P.block(o, 0, 0, .9, .8, -.6, .2, "#6e685b")
            P.drum(o, 0, 0, .36, .27, .15, 1.5, "#837a65", 7)
            P.drum(o, 0, 0, .29, .2, 1.5, 1.66, "#766d5a", 7)
            P.plate(o, .02, -.31, [[-.2, 0], [.2, 0], [.18, .75], [-.19, .7]], .05, .55, "#8f8672")
            P.plate(o, 0, 0, cross(1.05, .58, .62, .17), .16, 1.6, "#837a65")
        elif kind == "post":                                           # a cross of bars with a small plate, a kerb round the earth
            for a, b, w, d in ((0, .75, 1.0, .1), (0, -1.05, 1.0, .1), (-.5, -.15, .1, 1.8), (.5, -.15, .1, 1.8)):
                P.block(o, a, b - .1, w, d, -.6, .13, CONCRETE)
            P.plate(o, 0, .6, cross(1.7, .8, .74, .06), .05, 0, "#4a4038")
            P.plate(o, 0, .56, [[-.17, 0], [.17, 0], [.17, .22], [0, .28], [-.17, .22]], .02, .82, "#b9b6ac")
        elif kind == "lying":
            P.block(o, 0, 0, .95, 1.75, -.6, .12, CONCRETE)
            P.plate(o, 0, -.75, [[-.4, 0], [.4, 0], [.3, 1.5], [.2, 1.6], [-.2, 1.6], [-.3, 1.5]], .16, .16, PALE, lean=82)
        elif kind == "plate":                                          # a red-painted iron plate, aslant on a block
            P.block(o, 0, 0, 1.0, 1.9, -.6, .34, "#7a766c")
            P.plate(o, 0, -.1, taper(.78, .7, 1.15), .07, .4, CAST, lean=52)
            P.plate(o, 0, -.15, taper(.66, .58, .98), .05, .47, "#7b3b34", lean=52)
        elif kind == "skull":                                          # a squat sandstone with two sunk fields
            P.block(o, 0, 0, .95, .7, -.6, .2, "#6f6a5e")
            P.block(o, 0, 0, .74, .42, .19, 1.32, "#857c6e", top=(.7, .4))
            P.plate(o, 0, 0, [[-.38, 0], [.38, 0], [0, .16]], .42, 1.31, "#857c6e")
            P.block(o, 0, -.205, .5, .03, .56, .9, "#a39a8a")
            P.plate(o, 0, -.2, oval(.2, .2, 8), .05, 1.02, "#9b917f")
            _forged(P, o, 0, 1.44, .55, .36, CAST, scrolls=False)
        elif kind == "scroll":
            P.block(o, 0, 0, .8, .56, -.6, .2, "#6a6458")
            P.block(o, 0, 0, .56, .34, .19, 1.15, "#7e7a68", top=(.68, .36))
            for s in (-1, 0, 1):
                P.drum(o, .22 * s, 0, .12, .12, 1.13, 1.26, "#8a6f60", 8)
            _forged(P, o, 0, 1.24, .8, .42, RUSTY, scrolls=False)
        elif kind == "tall-cross":                                     # a slender cross on a block over field stones
            for k in range(8):
                P.ball((o[0], o[1], o[2] + 45 * k), 0, .55, .45, .4, -.12, .2, ("#7d7468", "#8d857a", "#746a62")[k % 3])
            P.block(o, 0, 0, .8, .6, -.6, .42, "#8f8d7e")
            P.block(o, 0, 0, .66, .48, .41, .95, "#9a988a", top=(.6, .44))
            P.block(o, 0, 0, .74, .56, .94, 1.02, "#9a988a", top=(.3, .24))
            P.plate(o, 0, 0, cross(1.95, .84, .7, .09, .02), .08, 1.0, "#a3a294")
        elif kind.startswith("aedicule"):
            _aedicule(P, o, PALE if j % 2 else "#93908a", 1.55 if "tall" in kind else 1.1, .66 if "tall" in kind else .6)
        elif kind == "heart":                                          # a fallen stone leaning beside its cross of branches
            P.plate(o, .3, -.3, [[-.45, 0], [.3, 0], [.5, .5], [.1, .8], [-.4, .65]], .24, -.1, "#77756d", lean=24, turn=18)
            P.block(o, 0, .1, .7, .6, -.6, .5, "#6e6c64", top=(.5, .44))
            P.drum(o, 0, .1, .11, .08, .5, 1.75, "#7b796f", 7)
            P.bar(o, (-.34, .1, 1.35), (.34, .1, 1.35), .13, .13, "#7b796f")
    return P


# --- places with a plan of their own -------------------------------------------------------------------------------------------------------
def _plot(corners):
    """A frame laid on four corners of the plan (head's left and right, foot's right and left): its middle and bearing, width and depth."""
    a, b, c, d = (at(*p) for p in corners)
    run, wide = bearing(a, b)
    return ((a[0] + b[0] + c[0] + d[0]) / 4, (a[1] + b[1] + c[1] + d[1]) / 4, run - 90), wide, hypot(d[0] - a[0], d[1] - a[1])


def _paved(P, corners, height, colors, seed=1):
    """Flat field stones of many sizes, their joints left open, on a low bed."""
    from random import Random
    from shapely.geometry import MultiPoint, Polygon
    from shapely.ops import voronoi_diagram
    o, wide, deep = _plot(corners)
    P.block(o, 0, 0, wide, deep, -.6, height - .03, "#6e675a")
    pick, area = Random(seed), Polygon([(-wide / 2, -deep / 2), (wide / 2, -deep / 2), (wide / 2, deep / 2), (-wide / 2, deep / 2)])
    points = [(pick.uniform(-wide / 2, wide / 2), pick.uniform(-deep / 2, deep / 2)) for _ in range(int(wide * deep / .55))]
    for cell in voronoi_diagram(MultiPoint(points), envelope=area.buffer(1)).geoms:
        stone = cell.intersection(area).buffer(-.03, join_style=2).simplify(.04)
        if stone.geom_type != "Polygon" or stone.area < .05:
            continue
        # a lying plate: outlined from above, its foot to the south
        y0 = stone.bounds[1]
        c = stone.centroid
        P.append(dict(shape="plate", at_m=P.at(o, 0, y0), outline=[[round(x, 3), round(y - y0, 3)] for x, y in stone.exterior.coords[:-1]], thick_m=.05, from_m=round(height - .035, 3), turn_deg=round(o[2], 1), lean_deg=90,
                      color=colors[int(abs(c.x * 37 + c.y * 91)) % len(colors)]))
    return o, wide, deep


def lapidarium():
    """The corner by the chapel where old stones without a grave were gathered: a paved yard behind low posts."""
    P = Yard()
    o, wide, deep = _paved(P, [(5285, 9402), (5425, 9492), (5378, 9562), (5240, 9476)], .12, ("#8a8580", "#957f77", "#7d7a78", "#9a938a", "#85746c"), 7)
    spot = lambda r, d, turn=0: (*P.at(o, r, d), o[2] + 180 + turn)  # noqa: E731   (the stones look to the square in front of the chapel)
    w, d = wide / 2, deep / 2
    q = spot(w - .7, -d + 1.0)                                         # the broken column on its pedestal
    P.block(q, 0, 0, 1.25, 1.25, .04, .42, "#8d8778")
    P.block(q, 0, 0, 1.0, 1.0, .41, .62, "#9a9482")
    P.block(q, 0, 0, .78, .78, .61, 1.62, "#b5ae98")
    P.plate(q, 0, -.385, [[-.27, 0], [.27, 0], [.27, .7], [.2, .77], [-.2, .77], [-.27, .7]], .03, .74, "#c6c0ae")
    P.block(q, 0, 0, .96, .96, 1.61, 1.75, "#8d8774")
    P.drum(q, 0, 0, .33, .3, 1.75, 1.95, "#847e70", 10)
    P.drum(q, 0, 0, .27, .25, 1.95, 3.4, "#948d7e", 10)
    P.drum(q, .05, 0, .25, .12, 3.4, 3.62, "#847e70", 7)
    for k in range(5):
        P.ball((q[0], q[1], q[2] + 20), -.05, -.27, .16, .13, 2.5 + .17 * k, 2.68 + .17 * k, "#7a7466")
    P.block(q, 0, -1.4, .75, 1.35, .1, .3, "#a19c90")
    q = spot(-w + 1.1, -d + .9)                                        # an obelisk with vines carved on it
    P.block(q, 0, 0, .9, .8, .08, .38, "#7f7766")
    P.block(q, 0, 0, .74, .64, .37, .62, "#8b8370")
    P.block(q, 0, 0, .56, .48, .61, 1.95, "#8f8871", top=(.44, .38))
    P.plate(q, 0, 0, [[-.22, 0], [.22, 0], [.12, .12], [-.12, .12]], .36, 1.94, "#8f8871")
    q = spot(-w + .6, .4)                                              # a cross on boulders
    _rock(P, (q[0], q[1], q[2]), "#76746e", .74, .95, .45, 2)
    P.block(q, 0, 0, .86, .56, .8, 1.02, "#8d8a83", top=(.6, .4))
    P.plate(q, 0, 0, cross(1.15, .62, .62, .16), .16, 1.0, "#97948d")
    for r, e, wide_, high, c, form in ((.4, .1, .5, 1.5, "#6d5a4e", "cross"), (-.5, 1.1, .56, 1.0, "#8b897f", "arch"), (-1.6, 1.4, .42, .98, "#94835f", "shaft"), (1.5, .7, .36, 1.5, "#8a7350", "shaft"), (-1.3, -.1, .8, .95, "#5c574b", "bell")):
        q = spot(r, e, (r * 37) % 9 - 4)
        if form == "cross":
            top = _pillar(P, (q[0], q[1], q[2]), c, wide_, .4, high)
            _forged(P, q, 0, top, .6, .4, CAST, scrolls=False)
        elif form == "arch":
            P.block(q, 0, 0, .8, .5, .08, .22, "#7d7a72")
            P.plate(q, 0, 0, arch(wide_, high, .22, 6), .24, .2, c)
        elif form == "shaft":
            P.block(q, 0, 0, wide_, wide_ * .7, .08, high, c, top=(wide_ * .82, wide_ * .6))
        else:
            P.drum(q, 0, 0, .42, .36, .08, .62, c, 9)
            P.drum(q, 0, 0, .36, .16, .62, .95, c, 9)
            P.block(q, 0, -.36, .44, .06, .18, .68, "#3f4042")
    for r, e, c, turn in ((1.0, -1.2, "#a9a79d", 4), (-.2, -1.5, "#a5a69f", -6), (-1.9, -1.0, "#98948a", 12)):   # lying slabs
        q = spot(r, e, turn)
        P.block(q, 0, 0, .86, 1.6, .06, .3, c)
        P.plate(q, 0, -.55, cross(.7, .4, .7, .06), .03, .3, "#8b887d", lean=88)
    for a, b in ((-w, -d), (-w / 3, -d), (w / 3, -d), (w - .1, d), (0, d), (-w, d)):
        q = (*P.at(o, a * .96, b * .96), o[2])
        P.drum(q, 0, 0, .12, .11, 0, .62, "#8a867d", 7)
    return P


def ironwork():
    """Cast-iron crosses that lost their graves, set up together on a paved mound near the southern corner."""
    P = Yard()
    o, wide, deep = _paved(P, [(4110, 10712), (4176, 10768), (4110, 10836), (4042, 10776)], .3, ("#8e8b84", "#7f7c78", "#98948b", "#86807a"), 3)
    iron, dull = "#4c4c4c", "#5a5a58"
    from random import Random
    pick = Random(4)
    for r, e, kind in ((-1.35, .95, "pillar"), (-.55, 1.15, "block"), (.6, 1.1, "aedicule"), (1.35, .95, "block"), (-1.3, -.1, "rays"), (.25, .1, "tall"), (1.4, -.15, "pillar"), (-.35, -.75, "plate"), (.75, -1.0, "low"), (-1.45, -1.15, "low")):
        q = (*P.at(o, r, e), o[2] + pick.uniform(-8, 8))
        if kind == "pillar":
            P.block(q, 0, 0, .52, .42, .28, .42, iron)
            P.block(q, 0, 0, .34, .28, .41, 1.45, iron, top=(.3, .25))
            P.block(q, 0, 0, .42, .36, 1.44, 1.52, iron)
            _cast_cross(P, q, 1.5, 1.15, .62, iron, False)
        elif kind == "block":
            P.block(q, 0, 0, .8, .56, .28, .4, iron)
            P.block(q, 0, 0, .66, .44, .39, .82, dull, top=(.6, .4))
            P.block(q, 0, 0, .74, .52, .81, .87, iron, top=(.26, .2))
            P.plate(q, 0, 0, cross(1.75, .98, .72, .13), .1, .86, iron)
            for a, b in ((-.5, 1.98), (.5, 1.98), (0, 2.55)):
                P.plate(q, a, 0, ring(.24, .24, .05, 8), .04, b, iron)
        elif kind == "aedicule":
            P.block(q, 0, 0, .56, .44, .28, .42, dull)
            P.block(q, 0, 0, .44, .32, .41, 1.12, dull)
            P.block(q, 0, 0, .54, .42, 1.11, 1.22, iron, top=(.2, .16))
            P.plate(q, 0, 0, cross(1.3, .62, .66, .08, .03), .06, 1.2, iron)
        elif kind in ("rays", "tall", "plate"):
            high = {"rays": 1.7, "tall": 2.3, "plate": 1.5}[kind]
            P.plate(q, 0, 0, cross(high, high * .42, .7, .09, .02), .07, .25, iron)
            if kind == "rays":
                for k in range(8):
                    a = pi * (k + .5) / 4
                    P.bar(q, (.09 * cos(a), .05, 1.44 + .09 * sin(a)), (.3 * cos(a), .05, 1.44 + .3 * sin(a)), .02, .02, dull)
            P.plate(q, 0, -.05, [[-.28, 0], [.28, 0], [.28, .26], [-.28, .26]], .025, .75 if kind != "tall" else 1.05, dull)
        else:
            P.plate(q, 0, 0, cross(.8, .55, .66, .08), .07, .2, iron, lean=12)
    return P


def canopy():
    """The Gothic canopy of cast iron over a slanting white slab, in its railing of rings and lilies, and the neighbours behind railings of their own."""
    P = Yard()
    iron, base = "#37393d", "#77736a"
    o, wide, deep = _plot([(5340, 9692), (5434, 9746), (5376, 9834), (5286, 9777)])
    P.block(o, 0, 0, wide, deep, -.6, .3, base)
    P.block(o, 0, 0, wide - .5, deep - .5, .29, .33, "#8b877d")
    _lattice(P, o, wide - .24, deep - .24, .3, 1.0, iron, "rings")
    legs = .62
    for s in (-1, 1):
        for t in (-1, 1):
            q = (*P.at(o, legs * s, .15 + legs * t), o[2])
            P.block(q, 0, 0, .34, .34, .3, .75, iron)
            for a, b in ((-.07, 0), (.07, 0), (0, -.07), (0, .07)):   # each pier a bundle of slim shafts
                P.drum(q, a, b, .045, .045, .74, 2.9, iron, 6)
            P.block(q, 0, 0, .3, .3, 2.88, 3.02, iron)
            P.drum(q, 0, 0, .1, .02, 3.02, 3.75, iron, 6)
            P.ball(q, 0, 0, .12, .12, 3.72, 3.84, iron)
    for turn in (0, 90, 180, 270):                                     # a pointed arch with tracery under a steep gable on each side
        q = (*P.at(o, 0, .15), o[2] + turn)
        for s in (-1, 1):
            P.bar(q, (s * legs, -legs, 2.35), (s * .36, -legs, 2.82), .07, .07, iron)
            P.bar(q, (s * .36, -legs, 2.82), (0, -legs, 3.12), .07, .07, iron)
            P.bar(q, (s * (legs + .06), -legs - .02, 2.95), (0, -legs - .02, 4.05), .09, .1, iron)
            for k in range(3):
                P.plate(q, s * (.5 - .17 * k), -legs - .02, oval(.12, .14, 6), .03, 3.18 + .28 * k, iron)
        P.plate(q, 0, -legs, ring(.4, .4, .045, 12), .05, 3.18, iron)
        P.plate(q, 0, -legs, ring(.2, .2, .035, 8), .05, 3.28, iron)
        for a in (-.22, .22):
            P.plate(q, a, -legs, ring(.24, .28, .035, 8), .04, 2.6, iron)
        P.plate(q, 0, -legs, oval(.1, .26, 6), .04, 4.02, iron)
    q = (*P.at(o, 0, .15), o[2])
    P.drum(q, 0, 0, .5, .17, 3.6, 4.35, iron, 4, 45)
    P.drum(q, 0, 0, .22, .17, 4.3, 4.75, iron, 8)
    P.drum(q, 0, 0, .24, .02, 4.75, 5.65, iron, 8)
    P.ball(q, 0, 0, .14, .14, 5.58, 5.72, iron)
    P.plate(q, 0, 0, cross(.5, .3, .62, .05, .02), .04, 5.7, iron)
    P.block(o, 0, .15, .85, 1.0, .32, .62, "#5a5b5d")
    P.plate(o, 0, -.28, taper(.72, .6, 1.0), .07, .66, "#c9c7bf", lean=42)
    # The large plot to the north-east: a tall cross on a panelled block, its railing of pointed ovals.
    o, wide, deep = _plot([(5415, 9626), (5490, 9676), (5446, 9740), (5371, 9682)])
    P.block(o, 0, 0, wide, deep, -.6, .26, base)
    P.block(o, 0, 0, wide - .4, deep - .4, .25, .285, "#8a857a")
    _lattice(P, o, wide - .2, deep - .2, .26, .98, "#463c3e", "ovals")
    q = (*P.at(o, 0, .3), o[2])
    P.block(q, 0, 0, .95, .8, .28, .46, iron)
    P.block(q, 0, 0, .7, .56, .45, 1.3, iron, top=(.64, .5))
    P.block(q, 0, -.27, .46, .05, .62, 1.14, "#46484d")
    P.block(q, 0, 0, .82, .68, 1.29, 1.45, iron, top=(.3, .24))
    P.plate(q, 0, 0, cross(1.75, .95, .7, .12, .03), .1, 1.44, "#3f3a3c")
    # The octagonal cast-iron obelisk with tracery, south of the canopy.
    o, wide, deep = _plot([(5270, 9796), (5326, 9826), (5290, 9871), (5235, 9834)])
    P.block(o, 0, 0, wide, deep, -.6, .34, base)
    _lattice(P, o, wide - .2, deep - .2, .34, .95, "#3d3a40", "lilies")
    red = "#4b3b3e"
    P.drum(o, 0, 0, .56, .54, .33, .5, red, 8, 22.5)
    P.drum(o, 0, 0, .5, .44, .5, 1.05, red, 8, 22.5)
    P.drum(o, 0, 0, .52, .5, 1.05, 1.13, "#3d3a40", 8, 22.5)
    P.drum(o, 0, 0, .43, .3, 1.13, 2.75, red, 8, 22.5)
    P.drum(o, 0, 0, .33, .4, 2.75, 2.9, "#3d3a40", 8, 22.5)
    P.drum(o, 0, 0, .4, .1, 2.9, 3.05, "#3d3a40", 8, 22.5)
    for k in range(4):
        q = (*o[:2], o[2] + 90 * k)
        P.plate(q, 0, -.335, arch(.2, .34, None, 6), .05, 2.28, "#5e4c4d", lean=4)
    P.plate(o, 0, 0, cross(.68, .42, .62, .08, .03), .07, 3.03, "#3d3a40")
    # The narrow plot with a railing of pointed arches and an openwork cross.
    o, wide, deep = _plot([(5462, 9584), (5520, 9630), (5490, 9662), (5430, 9616)])
    P.block(o, 0, 0, wide, deep, -.6, .24, "#7f7b70")
    _lattice(P, o, wide - .2, deep - .2, .24, .95, "#46373c", "arches")
    q = (*P.at(o, wide / 2 - .55, 0), o[2] + 90)
    P.block(q, 0, 0, .6, .5, .23, .5, iron)
    P.block(q, 0, 0, .4, .32, .49, .68, iron)
    _cast_cross(P, q, .66, 1.6, .9, iron)
    # The fenced black obelisk by the main alley, in the part of the Orthodox.
    o, wide, deep = _plot([(3500, 9925), (3560, 9985), (3492, 10070), (3432, 10010)])
    P.block(o, 0, 0, wide, deep, -.6, .16, base)
    _lattice(P, o, wide - .2, deep - .2, .16, .85, "#4b4a49", "lilies")
    top = _obelisk(P, (*P.at(o, 0, .5), o[2]), "#404246", .66, .52, 1.6, .5, "#4a4c50")
    P.plate(o, 0, .235, oval(.24, .32, 10), .05, 1.52, "#b9b5aa")
    P.plate(o, 0, .5, cross(.72, .44, .62, .13), .13, top - .06, "#404246")
    return P


def _lattice(P, o, wide, deep, low, high, color, kind):
    """A cast-iron railing round a plot; its pattern drawn by a few pieces in each field, the same fields kept once."""
    corners = [(-wide / 2, deep / 2), (wide / 2, deep / 2), (wide / 2, -deep / 2), (-wide / 2, -deep / 2)]
    field, places, posts = Yard(), [], []
    step = .46
    field.block(O, step / 2, 0, step, .035, .1, .135, color)
    field.block(O, step / 2, 0, step, .035, high - .16, high - .125, color)
    if kind == "rings":
        field.plate(O, step / 2, 0, ring(.44, .44, .035, 10), .025, high - .59, color)
        field.plate(O, step / 2, 0, ring(.24, .24, .035, 6), .025, high - .49, color)
        field.plate(O, step / 2, 0, ring(.3, .28, .03, 8), .025, .13, color)
        field.plate(O, 0, 0, ring(.3, .28, .03, 8), .025, .13, color)
        field.plate(O, 0, 0, [[-.05, 0], [.05, 0], [.09, .12], [0, .24], [-.09, .12]], .022, high - .14, color)
    elif kind == "ovals":
        for s in (.25, .75):
            field.bar(O, (step * (s - .25), 0, .12), (step * s, 0, (high - .04) / 2), .022, .03, color)
            field.bar(O, (step * s, 0, (high - .04) / 2), (step * (s - .25), 0, high - .15), .022, .03, color)
            field.bar(O, (step * (s + .25), 0, .12), (step * s, 0, (high - .04) / 2), .022, .03, color)
            field.bar(O, (step * s, 0, (high - .04) / 2), (step * (s + .25), 0, high - .15), .022, .03, color)
            field.plate(O, step * s, 0, [[-.03, 0], [.03, 0], [0, .14]], .02, high - .13, color)
    else:
        for s in (.17, .5, .83):
            field.block(O, step * s, 0, .024, .024, .1, high - .14, color)
            field.plate(O, step * s, 0, [[-.035, 0], [.035, 0], [.05, .07], [0, .17], [-.05, .07]] if kind == "lilies" else [[-.02, 0], [.02, 0], [0, .16]], .022, high - .13, color)
        for s in (.335, .665):
            field.plate(O, step * s, 0, ring(.13, .15, .025, 6) if kind == "lilies" else [[-.07, 0], [-.05, 0], [0, .09], [.05, 0], [.07, 0], [0, .13]], .02, high - .3, color)
    for (a, b), (c, d) in zip(corners, corners[1:] + corners[:1]):
        long = hypot(c - a, d - b)
        turn = degrees(atan2(c - a, d - b))                            # the run of this side from the head's left corner
        n = max(1, round(long / step))
        for k in range(n):
            t = k / n
            places.append([*P.at(o, a + (c - a) * t, b + (d - b) * t), round(o[2] + turn - 90, 1), [round(long / n / step, 3), 1, 1]])
        posts.append((a, b))
    P.append(dict(shape="repeat", parts=[_lift(p, low) for p in field], placements=places, reach_m=130))
    for a, b in posts:
        P.block((*P.at(o, a, b), o[2]), 0, 0, .1, .1, low - .02, low + high, color)
        P.ball((*P.at(o, a, b), o[2]), 0, 0, .13, .13, low + high - .02, low + high + .12, color)


def _lift(part, up):
    part = dict(part)
    for key in ("from_m", "to_m"):
        if key in part:
            part[key] = round(part[key] + up, 3)
    for key in ("start", "end"):
        if key in part:
            part[key] = [*part[key][:2], round(part[key][2] + up, 3)]
    return part


def war_graves():
    """The monument to the soldiers on its terrace by the crossing, and the field of white kerbs at section 25."""
    P = Yard()
    stone, wall, slab = "#8d8a84", "#7f7c74", "#aba79d"
    o, wide, deep = _plot([(4573, 9168), (4725, 9292), (4652, 9424), (4497, 9292)])
    P.block(o, 0, 0, wide, deep, -.7, .5, wall)
    P.block(o, 0, 0, wide - .5, deep - .5, .45, .56, "#5f6a45")
    for side, w, d in ((0, wide + .1, .34),):
        for t in (-1, 1):
            P.block(o, 0, t * (deep / 2 - .15), w, d, .5, .62, slab)
            P.block(o, t * (wide / 2 - .15), 0, d, deep, .5, .615, slab)
    P.block(o, 0, deep / 2 - .15, wide, .3, .6, .95, wall)
    P.block(o, 0, -.4, 1.7, deep - 1.0, .5, .65, "#a19e96")            # the paved way from the steps to the obelisk
    for k in range(3):
        P.block(o, 0, -deep / 2 - .2 - .34 * k, 2.1, .38, -.6, .44 - .17 * k, slab)
    for r, high, w in ((-2.5, 1.65, .72), (0, 2.75, .7), (2.5, 1.65, .72)):
        q = (*P.at(o, r, deep / 2 - 1.35), o[2])
        P.block(q, 0, 0, w + .9, .95, .5, .78, slab)
        P.block(q, 0, 0, w + .2, .62, .77, .77 + high * .2, "#77736d")
        P.block(q, 0, 0, w, .46, .77 + high * .2, .77 + high, stone, top=(w * .68, .36))
        P.block(q, 0, -.225, w * .56, .06, .77 + high * .32, .77 + high * .6, "#4a4a4b")
        P.plate(q, 0, 0, cross(.75 if r else .95, .44 if r else .56, .62, .11), .1, .76 + high, stone)
        for k in range(3):
            P.drum(q, -.4 + .4 * k, -.75, .06, .05, .62, .84, ("#7d3b38", "#a9a59b", "#8d8a45")[k], 6)
    for r, d, w, high in ((-2.6, -1.6, 1.0, .5), (2.7, -1.5, 1.1, .55), (-3.0, .3, .9, .45), (3.1, .4, 1.0, .5), (-1.6, -2.0, .8, .4), (1.7, -.4, .8, .42)):      # ferns and plantain lilies
        for k in range(9):
            P.plate((*P.at(o, r, d), 40 * k + 11 * r), 0, .06, oval(high * .5, high * 1.25, 7), .012, .52, ("#4f6a3a", "#5b7743", "#46602f")[k % 3], lean=32 + 16 * (k % 3))
    # Five rows across, ten deep, white kerbs with a small shield on a rod; a cross in the middle.
    kerb = Yard()
    for a, b, w, d in ((0, .77, .7, .13), (0, -.77, .7, .13), (-.285, 0, .13, 1.66), (.285, 0, .13, 1.66)):
        kerb.block(O, a, b, w, d, -.6, .3, "#b9bfc6")
    kerb.block(O, 0, 0, .46, 1.44, -.6, .2, "#5d5744")
    kerb.block(O, .02, -.2, .4, .8, .15, .32, "#54703c", top=(.25, .5))
    kerb.bar(O, (0, .6, .15), (0, .6, .72), .025, .025, "#c9c5b8")
    kerb.plate(O, 0, .575, [[-.13, 0], [0, -.05], [.13, 0], [.13, .22], [-.13, .22]], .02, .66, "#cfc9a8")
    far = Yard()
    far.block(O, 0, 0, .7, 1.66, -.6, .3, "#a3a69f")
    first, across, along = (3549, 4964), (-16.6, 19.8), (38.6, 32.4)
    turn = way((0, 0), (-along[0], -along[1]))
    places = []
    for row in range(-1, 9):
        for k in range(5):
            if row == -1 and k > 2:
                continue
            places.append([*at(first[0] + across[0] * k + along[0] * row, first[1] + across[1] * k + along[1] * row), round(turn, 1)])
    P.append(dict(shape="repeat", parts=list(kerb), far=dict(parts=list(far), beyond_m=115), cell_m=CELL, reach_m=REACH, placements=places))
    q = (*at(first[0] + across[0] * 2 + along[0] * 7.5, first[1] + across[1] * 2 + along[1] * 7.5), turn)
    P.block(q, 0, 0, .5, .4, -.6, .35, "#aab0b8")
    P.plate(q, 0, 0, cross(1.3, .7, .66, .14), .13, .34, "#aab0b8")
    for row in range(-1, 10, 2):                                       # posts with a chain along the field
        for s in (-1.1, 5.1):
            e, n = first[0] + across[0] * s + along[0] * (row - .5), first[1] + across[1] * s + along[1] * (row - .5)
            P.block((*at(e, n), turn), 0, 0, .16, .16, -.6, .55, "#aab0b8")
            if row < 9:
                a, b = at(e, n), at(e + 2 * along[0], n + 2 * along[1])
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                for u, v, hu, hv in ((a, m, .46, .2), (m, b, .2, .46)):
                    P.append(dict(shape="beam", start=[*u, hu], end=[*v, hv], size_m=[.025, .025], color="#6d5a4d"))
    return P


def angel():
    """The marble angel with raised wings on its wide granite tomb, and the obelisk with crossed torches."""
    P = Yard()
    o = (*at(4732, 9976), way((0, 0), (72, 69)))                       # one stands before it with the back to the west
    grey, dark, marble = "#75777a", "#3a3c40", "#aeada8"
    P.block(o, 0, -.7, 3.0, 3.3, -.6, .32, grey)
    P.block(o, 0, -.95, 2.6, 2.5, .31, .46, "#6a6d71")
    for s in (-1, 1):
        P.block(o, .62 * s, -.95, 1.12, 2.2, .45, .54, "#7d8084")
    P.block(o, 0, .55, 1.15, .75, .3, 1.0, grey)
    P.block(o, 0, .17, .84, .04, .56, .82, dark)
    for s in (-1, 1):
        P.block(o, .95 * s, .5, .62, .3, .3, 1.35, grey)
        P.block(o, .95 * s, .345, .42, .03, .62, 1.12, dark)
        P.plate(o, .95 * s, .5, cross(.36, .24, .62, .05), .05, 1.34, dark)
    P.block(o, 0, .55, .9, .6, .99, 1.1, marble)
    P.drum(o, 0, .55, .36, .27, 1.1, 1.85, marble, 9)                 # the robe, the bent body, the head
    P.drum(o, 0, .55, .27, .21, 1.85, 2.5, marble, 9)
    P.drum(o, 0, .53, .22, .25, 2.5, 2.85, marble, 9)
    P.drum(o, 0, .5, .24, .08, 2.85, 3.05, marble, 8)
    P.ball(o, .02, .45, .26, .28, 3.0, 3.32, marble)
    for s in (-1, 1):
        P.bar(o, (.24 * s, .48, 2.85), (.3 * s, .3, 2.5), .11, .12, marble)
        P.bar(o, (.3 * s, .3, 2.5), (.04 * s, .2, 2.75), .1, .1, marble)
    for k in range(4):                                                 # folds of the robe
        P.bar(o, (-.2 + .13 * k, .2 + .03 * abs(k - 1.5), 1.15), (-.12 + .08 * k, .28 + .02 * abs(k - 1.5), 2.35), .04, .05, "#9d9c97")
    wing = [[.02, 0], [.2, .1], [.42, .55], [.56, 1.2], [.6, 1.9], [.5, 2.25], [.42, 1.8], [.3, 1.3], [.1, .75], [-.04, .35]]
    for s in (-1, 1):
        P.plate(o, .08 * s, .72, [[x * s, y] for x, y in wing], .09, 2.15, marble, lean=6)
        P.plate(o, .1 * s, .8, [[x * s * .8, y * .78] for x, y in wing], .06, 2.15, "#9f9e99", lean=8)
    o = (*at(4058, 10880), way((0, 0), (65, 72)))                      # the engineer's obelisk of sandstone with a white field
    sand = "#9c9078"
    P.block(o, 0, -.3, 2.5, 3.2, -.6, .22, "#8e8a7f")
    P.block(o, 0, .75, 1.5, 1.1, .21, .5, "#8a8169")
    P.block(o, 0, .75, 1.05, .84, .49, 1.12, sand, top=(1.0, .8))
    for s in (-1, 1):                                                  # the crossed torches, burnt out, heads down
        P.bar(o, (-.34 * s, .335, .62), (.3 * s, .335, 1.0), .06, .07, "#6d6552")
        P.drum(o, -.37 * s, .335, .07, .05, .56, .68, "#6d6552", 6)
    P.block(o, 0, .75, .84, .66, 1.11, 2.35, "#a9a69b")
    P.plate(o, 0, .425, arch(.56, 1.02, None, 7), .05, 1.2, "#c4c2ba")
    P.block(o, 0, .75, 1.06, .86, 2.34, 2.46, sand)
    P.plate(o, 0, .75, [[-.53, 0], [.53, 0], [.53, .1], [0, .3], [-.53, .1]], .8, 2.45, sand)
    P.plate(o, 0, .75, cross(.78, .46, .62, .13), .12, 2.72, "#a9a69b")
    P.plate(o, 0, -.95, taper(.8, .72, .95), .1, .34, "#c9c6bb", lean=62)
    P.block(o, 0, -.7, 1.0, 1.1, .21, .32, "#b0a994")
    return P


def family_chapel():
    """A family's chapel of red and yellow brick on a bank by the main alley: three arches under a stepped gable, stairs between walls of pebbles."""
    P = Yard()
    o = (*at(3228, 10356), way((0, 0), (-70, -73)))                    # its back to the north-west, the stairs down to the alley
    brick, trim, pebble, rail = "#a07f6a", "#b39781", "#8b887e", "#7d5636"
    w, d, floor = 1.95, 2.05, .95
    P.block(o, 0, 0, 5.2, 5.4, -.6, floor - .12, pebble, top=(4.6, 4.6))
    P.block(o, 0, 0, 2 * w + .5, 2 * d + .4, floor - .13, floor, "#7f7d76")
    P.box(o, 0, .3, 2 * w, 2 * d - .6, floor, floor + 2.75, brick, pattern="brick")
    front = -d + .14                                                   # the front wall stands out, open in three arches: piers and what is above them
    centre, side = arch(.98, 2.35, None, 8), arch(.78, 1.95, None, 6)
    for s in (-1, 1):
        P.box(o, s * (w - .17), front, .34, .28, floor, floor + 2.9, brick, pattern="brick")
        P.box(o, s * .62, front, .26, .28, floor, floor + 2.9, brick, pattern="brick")
    steps = [[w, 0], [w, .32], [w - .45, .32], [w - .45, .58], [w - .95, .58], [w - .95, .84], [.38, .84], [.38, 1.04]]
    gable = [*steps, *[[-x, y] for x, y in reversed(steps)]]
    P.append(dict(shape="plate", at_m=P.at(o, 0, front), outline=gable, thick_m=.3, from_m=round(floor + 2.62, 3), turn_deg=round(o[2], 1), color=brick, pattern="brick"))
    for x0, opening in ((0, centre), (-1.17, side), (1.17, side)):     # what is above each arch: a block less its opening, in two halves
        wide, top = max(p[0] for p in opening), 2.64
        right = [[wide + .012, top], *[p for p in opening[2:] if p[0] >= -1e-9]]
        for half in (right, [[-x, y] for x, y in reversed(right)]):
            P.append(dict(shape="plate", at_m=P.at(o, x0, front), outline=[*half, [0, top]] if half is right else [[0, top], *half], thick_m=.27, from_m=floor, turn_deg=round(o[2], 1), color=trim))
    P.plate(o, 0, -d + .57, arch(.9, 2.2, None, 8), .06, floor, "#4d3a29")
    for s in (-1, 1):
        for k in range(4):
            P.block(o, .2 * s, -d + .535, .3, .03, floor + .16 + .42 * k, floor + .5 + .42 * k, "#5f4933")
        P.block(o, 1.17 * s, -d + .58, .62, .05, floor + .85, floor + 1.5, "#3f2c2b")
        P.plate(o, 1.17 * s, -d + .575, arch(.6, .36, None, 6), .05, floor + 1.6, "#2f3438")
    P.plate(o, 0, -d + .54, arch(.7, .36, None, 6), .05, floor + 1.84, "#38424a")
    roof = [[-w - .32, 0], [w + .32, 0], [0, .95]]
    P.plate(o, 0, .35, roof, 2 * d - .3, floor + 2.72, "#584a42")
    P.block(o, 0, front, .3, .24, floor + 3.64, floor + 3.76, trim)
    P.plate(o, 0, front, cross(.72, .46, .66, .05), .05, floor + 3.74, CAST)
    for k in range(5):                                                 # the stairs, their walls and railings
        P.block(o, 0, -d - .55 - .3 * k, 1.75, .34, -.6, floor - .02 - .18 * k, "#77756e")
    for s in (-1, 1):
        P.append(dict(shape="plate", at_m=P.at(o, 1.0 * s, -d - 1.15), outline=[[-.95, -.5], [.95, -.5], [.95, floor], [.4, floor], [-.95, .12]], thick_m=.22, from_m=0, turn_deg=round(o[2] + 90 * 1, 1), color=pebble))
        P.bar(o, (s, -d - .25, floor + .85), (s, -d - 1.95, .95), .05, .05, rail)
        P.bar(o, (s, -d - .25, floor), (s, -d - .25, floor + .86), .05, .05, rail)
        P.bar(o, (s, -d - 1.95, 0), (s, -d - 1.95, .96), .05, .05, rail)
        P.bar(o, (s, -d - .25, floor + .85), (2.35 * s, -d - .25, floor + .85), .05, .05, rail)
        P.bar(o, (2.35 * s, -d - .25, floor + .85), (2.35 * s, .3, floor + .85), .05, .05, rail)
        P.bar(o, (2.35 * s, -d - .25, floor - .1), (2.35 * s, -d - .25, floor + .86), .05, .05, rail)
        for k in range(8):
            P.bar(o, (s * (1.17 + .16 * k), -d - .25, floor - .08), (s * (1.17 + .16 * k), -d - .25, floor + .84), .022, .022, rail)
    # Three obelisks of old field granite on one long base, to the right of the chapel.
    q = (*P.at(o, 4.1, -.9), o[2])
    P.block(q, 0, 0, 3.4, 1.3, -.6, .35, "#85827a")
    for r, high in ((-1.1, 1.55), (0, 1.95), (1.1, 1.6)):
        P.block(q, r, 0, .86, .86, .34, .82, "#8b887f")
        P.block(q, r, 0, .6, .6, .81, .81 + high, "#76736c" if r < 1 else "#6c675a", top=(.42, .42))
        P.drum(q, r, 0, .3, .1, .81 + high, .93 + high, "#76736c", 4, 45)
    return P


# --- the wall, the fences and the gates -----------------------------------------------------------------------------------------------------
BRICK, PIER, FOOT, GREYISH, MESH = "#8b4b3d", "#5e4c42", "#aaa79d", "#96928a", "#3c4043"
WALLS = [[(3040, 11092), (3290, 11268), (3560, 11470), (3900, 11665), (4230, 11842), (4560, 11792)], [(3040, 11092), (3052, 10905), (3056, 10806)], [(2955, 10690), (2826, 10588)], [(2590, 10452), (2245, 10010)]]
PANELS = [[(4572, 11800), (5200, 11080), (6000, 10140), (6900, 9060), (7700, 8110), (8290, 7425)], [(8360, 7340), (8640, 7010), (8810, 6790), (8930, 6400), (9080, 5700), (9190, 5160), (9300, 4560), (9402, 4005)], [(2236, 10000), (1895, 9690), (1600, 9320), (1020, 8620), (250, 7700)]]
WIRE = [[(9402, 4005), (9500, 3500), (9610, 2960), (9672, 2620), (9630, 2520)], [(9590, 2390), (9660, 2250), (9850, 1330), (9925, 930)], [(9925, 930), (9200, 690), (8300, 215), (7215, 195)], [(7215, 195), (7000, 950), (6860, 1370), (6600, 1612)], [(5920, 2690), (4594, 1592)],
        [(4594, 1592), (3420, 3300)], [(3340, 3420), (2300, 4920), (984, 6864), (200, 7650)]]
OFFICE = ((2990, 10440), (3090, 10510), (3040, 10580), (2940, 10510))


def _along(lines, step):
    places = []
    for line in lines:
        for a, b in zip(line, line[1:]):
            a, b = at(*a), at(*b)
            run, long = bearing(a, b)
            n = max(1, round(long / step))
            places += [[round(a[0] + (b[0] - a[0]) * k / n, 3), round(a[1] + (b[1] - a[1]) * k / n, 3), round(run - 90, 1), [round(long / n / step, 3), 1, 1]] for k in range(n)]
    return places


def fences():
    P = Yard()
    bay = Yard()                                                       # the brick wall: red fields with a dark cross laid in them, between brown piers
    bay.box(O, 2.0, 0, 4.0, .27, -.6, .12, FOOT)
    bay.box(O, 2.0, 0, 3.7, .25, .12, 1.62, BRICK, pattern="brick")
    bay.block(O, 2.0, 0, 3.7, .36, 1.62, 1.72, "#a3523f")
    bay.box(O, 0, 0, .4, .42, -.6, 1.74, PIER, pattern="brick")
    bay.block(O, 0, 0, .52, .54, 1.74, 1.88, "#a3523f", top=(.3, .32))
    for s in (-1, 1):
        bay.box(O, 2.0, .13 * s, .13, .03, .62, 1.32, "#54433b")
        bay.box(O, 2.0, .13 * s, .4, .03, 1.0, 1.13, "#54433b")
    far = Yard()
    far.block(O, 2.0, 0, 4.0, .3, -.6, 1.7, "#8c4a3b")
    P.append(dict(shape="repeat", parts=list(bay), far=dict(parts=list(far), beyond_m=130), cell_m=CELL, reach_m=600, placements=_along(WALLS, 4.0)))
    panel, step = Yard(), 2.0                                          # panels of cast concrete: two rows of crossed bars over a solid foot
    panel.block(O, 0, 0, .15, .16, -.6, 1.42, GREYISH, top=(.12, .12))
    panel.block(O, step / 2, 0, step, .07, -.6, .34, GREYISH)
    for low in (.36, .84):
        for up in (low, low + .4):
            panel.block(O, step / 2, 0, step - .12, .09, up, up + .06, GREYISH)
        for k in range(4):
            a, b = .08 + .46 * k, .08 + .46 * (k + 1)
            panel.bar(O, (a, 0, low + .05), (b, 0, low + .41), .05, .055, GREYISH)
            panel.bar(O, (a, 0, low + .41), (b, 0, low + .05), .05, .055, GREYISH)
    far = Yard()
    far.block(O, step / 2, 0, step, .06, -.6, .36, GREYISH)
    far.block(O, step / 2, 0, step, .05, .5, .74, GREYISH)
    far.block(O, step / 2, 0, step, .05, .96, 1.24, GREYISH)
    P.append(dict(shape="repeat", parts=list(panel), far=dict(parts=list(far), beyond_m=50), cell_m=60, reach_m=REACH, placements=_along(PANELS, step)))
    mesh, step = Yard(), 2.5                                           # wire mesh on dark posts round the newest part and along the wood
    mesh.block(O, 0, 0, .06, .06, -.6, 1.55, MESH)
    for up in (.08, 1.45):
        mesh.block(O, step / 2, 0, step, .02, up, up + .02, MESH)
    for k in range(7):
        for a, b in ((.36 * k, .36 * k + .5), (.36 * k + .5, .36 * k)):
            mesh.bar(O, (min(a, step), 0, .1), (min(b, step), 0, 1.45), .007, .007, "#6b7074")
    far = Yard()
    far.block(O, 0, 0, .07, .07, -.6, 1.55, MESH)
    far.block(O, step / 2, 0, step, .02, 1.44, 1.47, MESH)
    P.append(dict(shape="repeat", parts=list(mesh), far=dict(parts=list(far), beyond_m=40), cell_m=60, reach_m=200, placements=_along(WIRE, step)))
    # The main gate: two white pillars under little tiled roofs and a lower one for the wicket, with black iron leaves.
    run = way((2955, 10690), (3056, 10806)) - 90
    pillars = [(2955, 10690), (2990, 10729), (3056, 10806)]
    for k, p in enumerate(pillars):
        o, high = (*at(*p), run), 2.35 if k < 2 else 2.0
        P.block(o, 0, 0, .8, .8, -.6, .22, "#8d4c3d")
        P.block(o, 0, 0, .66, .66, .21, high, "#c9c6bd")
        P.block(o, 0, 0, .98, .98, high, high + .08, "#8a4a3a")
        P.drum(o, 0, 0, .74, .06, high + .08, high + .5, "#9c4c39", 4, 45)
    for (a, b), n in ((pillars[:2], 1), (pillars[1:], 2)):
        o, long = (*at(*a), run), bearing(at(*a), at(*b))[1]
        for leaf in range(n):
            x0, x1 = .38 + (long - .76) * leaf / n, .38 + (long - .76) * (leaf + 1) / n
            for up in (.16, .5, 1.45):
                P.bar(o, (x0, 0, up), (x1, 0, up), .035, .045, CAST)
            for k in range(1, round((x1 - x0) / .14)):
                x = x0 + .14 * k
                P.bar(o, (x, 0, .12), (x, 0, 1.62 + .12 * sin(pi * (x - x0) / (x1 - x0))), .02, .02, CAST)
    # The gates to Szpitalna and to the new part, the wicket at the northern end of Zarzecze: two concrete posts or mesh leaves, standing open.
    for a, b, high, kind in (((8290, 7425), (8360, 7340), 1.5, "none"), ((9630, 2520), (9590, 2390), 1.3, "mesh"), ((250, 7700), (222, 7668), 1.55, "wicket"), ((3420, 3300), (3340, 3420), 1.5, "none")):
        run, long = bearing(at(*a), at(*b))
        o = (*at(*a), run - 90)
        for x in (0, long):
            P.block(o, x, 0, .3 if kind != "mesh" else .12, .3 if kind != "mesh" else .12, -.6, high, "#a19d93" if kind != "mesh" else MESH)
        if kind != "none":
            q = (*at(*a), run - 90 - (0 if kind == "wicket" else 70))
            wide = long - .2 if kind == "wicket" else long * .92
            for up in (.12, high - .25):
                P.bar(q, (.1, 0, up), (wide, 0, up), .05, .05, MESH)
            for k in range(round(wide / .18) + 1):
                P.bar(q, (min(wide, .1 + .18 * k), 0, .1), (min(wide, .1 + .18 * k), 0, high - .23), .016, .016, MESH)
    # The keeper's office: a small house of red brick under a dark hipped roof.
    o, wide, deep = _plot(OFFICE)
    P.box(o, 0, 0, wide, deep, -.6, 2.5, "#87473a", pattern="brick")
    P.block(o, 0, 0, wide + 1.1, deep + 1.1, 2.46, 2.6, "#3f4346")
    P.block(o, 0, 0, wide + 1.1, deep + 1.1, 2.59, 4.1, "#4d5255", top=(max(.5, wide - deep), .3))
    for turn, w in ((0, wide), (90, deep), (180, wide), (270, deep)):
        half = (deep if turn % 180 == 0 else wide) / 2
        q = (o[0], o[1], o[2] + turn)
        P.block(q, 0, -half - .01, .9, .06, .95, 2.05, "#d2cfc6")
        P.block(q, 0, -half - .03, .76, .05, 1.03, 1.97, "#39434b")
    return P


def wells():
    """Taps with a trough at two crossings, the crosses that mark sections 25 and 15, benches here and there."""
    P = Yard()
    for x, y, turn in ((6745, 6225, 40), (7700, 4760, 20), (3010, 10330, 40), (8500, 3420, 60)):
        o = (*at(x, y), turn)
        P.block(o, 0, 0, .9, .7, -.6, .16, CONCRETE)
        P.drum(o, 0, .18, .06, .06, .1, 1.05, "#3d5a4a", 8)
        P.bar(o, (0, .18, .92), (0, -.12, .86), .045, .045, "#3d5a4a")
        P.bar(o, (0, .18, 1.08), (.0, .5, 1.2), .03, .03, "#3d5a4a")
    bench = Yard()
    for s in (-1, 1):
        bench.block(O, .55 * s, 0, .08, .36, -.6, .42, "#8c887e")
    for k in range(3):
        bench.block(O, 0, -.13 + .13 * k, 1.4, .1, .42, .46, "#7b5a40")
    spots, run = [], 0
    for x, y, towards, wide, _long, tone, part in STORE["graves"]:
        if (x * 13 + y * 7) % 43 == 0 and wide > 1.5 and part != "n":
            e, n = at(x, y)
            a = radians(towards)
            spots.append([round(e - 1.75 * sin(a), 3), round(n - 1.75 * cos(a), 3), towards])
            run += 1
    P.append(dict(shape="repeat", parts=list(bench), cell_m=CELL, reach_m=110, placements=spots))
    return P


def paths():
    """The alleys and the paved squares as ground cover for overlays.json, from their places on the orthophoto."""
    from shapely import set_precision, transform
    from shapely.geometry import LineString, Polygon
    from shapely.ops import unary_union
    cover = {"asphalt": [], "sand": []}
    for _name, wide, kind, line in STORE["alleys"]:
        cover[kind].append(LineString([at(*p) for p in line]).buffer(wide / 2, quad_segs=2, cap_style=2))
    for outline in (((5050, 9130), (5200, 9215), (5210, 9210), (5330, 9330), (5480, 9320), (5530, 9200), (5520, 9075), (5545, 9070), (5555, 9205), (5500, 9320), (5400, 9460), (5285, 9400), (5230, 9420), (5110, 9330), (5140, 9280), (5020, 9170)),
                 ((2690, 10800), (2830, 10560), (2850, 10430), (2940, 10420), (3000, 10520), (3060, 10600), (3180, 10600), (3290, 10500), (3380, 10400), (3490, 10480), (3440, 10620), (3200, 10760), (3060, 10800), (3040, 11080), (2850, 11060))):
        cover["asphalt"].append(Polygon([at(*p) for p in outline]).buffer(0))
    sand = unary_union(cover["sand"]).difference(unary_union(cover["asphalt"]))
    bare = Polygon([at(*p) for p in ((9060, 560), (9750, 860), (9560, 2330), (9150, 2540), (9000, 2500), (9260, 2150), (9080, 1850), (9080, 1050))])
    laid = unary_union([*cover["asphalt"], sand, bare])
    ground = lambda outline: Polygon([at(*p) for p in outline]).buffer(0).difference(laid.buffer(.05))  # noqa: E731   trodden between the graves: sand in the new part, earth and needles under the pines
    new = ground(((7215, 230), (8300, 300), (9000, 560), (9080, 1050), (9260, 2150), (9000, 2500), (9560, 2480), (9640, 2700), (9400, 3950), (8700, 3400), (7700, 2560), (6700, 1740), (6900, 1430)))
    wood = ground(((6560, 1760), (7700, 2600), (8560, 3380), (9380, 4000), (9150, 5200), (8900, 6400), (8350, 7250), (7600, 6750), (6500, 6100), (5400, 5000), (4700, 5700), (3950, 6400), (3400, 7100), (2900, 7550), (2300, 7300), (1500, 8250), (330, 7700), (1000, 6850), (3400, 3380), (4600, 1650), (5940, 2720)))
    inside = Polygon([at(*p) for line in (WALLS[0], PANELS[0], PANELS[1], ((8200, 3800), (7700, 3520), (6600, 1700), (4594, 1592), (3375, 3367), (984, 6864), (250, 7700)), PANELS[2][::-1], WALLS[3][::-1]) for p in line]).buffer(0)
    verge = laid.buffer(2.6).difference(laid.buffer(.05)).intersection(inside)               # worn earth along the alleys of the old part
    out = []
    for kind, shape in (("hardstanding", unary_union(cover["asphalt"])), ("sand", unary_union([sand, bare, new])), ("earth", unary_union([wood, verge.difference(unary_union([wood, new]))]))):
        shape = set_precision(transform(shape, lambda q: q / (KX, KY) + MIDDLE), 1e-7)       # valid still after rounding
        for k, piece in enumerate(getattr(shape, "geoms", [shape])):
            if piece.geom_type != "Polygon" or piece.area * KX * KY < 1:
                continue
            rings = [[[round(x, 7), round(y, 7)] for x, y in r.coords] for r in (piece.exterior, *piece.interiors)]
            out.append(dict(type="Feature", id=f"study-cmentarz-parafialny-{kind}-{k}", properties=dict(kind="parcel", attribution="Domy Augustowa, own reading of the GUGiK orthophoto", status="Derived", parcelCover=kind), geometry=dict(type="Polygon", coordinates=rings)))
    return out


def cemetery():
    parts = [*ordinary(), *old(), *lapidarium(), *ironwork(), *canopy(), *war_graves(), *angel(), *family_chapel(), *fences(), *wells()]
    photo = lambda t, a, lic, d: dict(name=f"Wikimedia Commons, {t} ({a})", url="https://commons.wikimedia.org/wiki/Category:Cemetery_in_Augustów", license=lic, date=d, status="Observed")  # noqa: E731
    return dict(target=f"osm-way-{WAY}-memorial-0", recipe="stacked_shapes", name="Cmentarz katolicki", params=dict(parts=parts),
                evidence=f"{len(STORE['graves'])} graves stand where the GUGiK orthophotos of spring 2019 and of 2025 show a slab or a kerb, with its size, direction and tone of stone; under the pines they are less sure, and where crowns hide the ground on both pictures (about 9 % of it) the rows are carried on "
                         "by guess. Their headstones are of nine reusable forms, given out by the part of the cemetery and the tone: polished granite in the new sections, terrazzo pedestals and crosses in the wood, all kinds in the old part. At which end the headstone stands comes from the shadows, evened out among neighbours; in deep shade some finds may be mistaken, and here and there two small graves are one. "
                         f"{len(STORE['old'])} old stones are drawn by hand after photographs, within some 5 m of the place where each was photographed, and so are the Gothic canopy and its neighbours behind cast-iron railings, the yard of old stones by the chapel, the mound of iron crosses, "
                         "the monument to soldiers, the field of white war graves, the angel, the obelisk with torches and a family's brick chapel. The brick wall along Partyzantów, the concrete panels along Szpitalna and Zarzecze and the mesh of the new part from Street View of August and September 2024. "
                         "Guessed: the fence towards the wood, taps and benches, all heights to about a tenth, the back of the brick chapel. Stalls at the gate are left out, and so are all names, dates and inscriptions.",
                sources=[dict(name="OpenStreetMap contributors", url=f"https://www.openstreetmap.org/way/{WAY}", license="ODbL 1.0", date="2026-12-18", status="Observed"),
                         dict(name="GUGiK orthophotos of 2019 and 2025; NMPT and NMT", url="https://mapy.geoportal.gov.pl/", license="Open data; consulted as reference", date="2026-12-23", status="Derived"),
                         photo("Augustow cmentarz paraf grob 001-091, Augustow cmentarz kwat praw grob 01-13d", "Zala", "CC BY-SA 4.0", "2019-08-04"),
                         photo("Cmentarz parafialny w Augustowie, część I-V; Cmentarz w Augustowie, groby prawosławne", "Sylwpak", "CC BY-SA 4.0", "2019-08-04"),
                         photo("Cmentarz rzymskokatolicki w Augustowie (1)-(31), kwatera prawosławna (1)-(8)", "Lesnydzban", "CC BY 4.0", "2024-09-12"),
                         photo("Cemetery in Augustow 01-14, Lapidarium Cemetery in Augustow 01-03", "Witia", "CC BY-SA 3.0", "2011-05-01"),
                         dict(name="Street View, August and September 2024", url="https://www.google.com/maps/", license="Consulted as reference", date="2026-12-23", status="Observed"),
                         dict(name="mogily.pl, Cmentarz Parafialny w Augustowie, plan and gallery", url="https://mogily.pl/augustow", license="Consulted as reference; nothing copied", date="2026-12-23", status="Observed")])


def plant():
    """Tall trees that stay green on the leafless picture of 2019 are pines."""
    path = HERE / "trees.json"
    text = path.read_text()
    store = json.loads(text)
    pines = {tuple(p) for p in STORE["pines"]}
    out = [[lon, lat, high, min(crown, 8.5), "pine"] if (lon, lat) in pines and form == "broadleaf" else [lon, lat, high, crown, form] for lon, lat, high, crown, form in store["trees"]]
    if out != store["trees"]:
        store["trees"] = out
        path.write_text(json.dumps(store, ensure_ascii=False, separators=(",", ":")) + ("\n" if text.endswith("\n") else ""))
