"""Buildings that took their look from the generic recipe, read off Street View (round nineteen): the detached houses of Śliwkowa, the pairs
between Rajgrodzka and Wiśniowa that were still generic, the last houses of Wiśniowa and the terraces of Konwaliowa. Every house was looked at
and carries its own colours, windows, balustrades, stairs, garden and fence. The plans from the map, the eaves, ridges and slopes from the
GUGiK surface model; places along the fronts were read off the panoramas from the camera's own position, scaled by the mapped corners. Walls
that were not seen are guessed and say so, and so do the two low garages that stand behind a fence. West of the crossing with Wrzosowa the
street was photographed only in July 2012, before some of its houses were finished."""
from market import dates as _dates
from schematy8 import WHITE, arch, slab
from schematy11 import on, window_on
from schematy12 import colors, flat, gate, sheet, unlined, wedge
from schematy13 import face, posts
from schematy14 import holes
from schematy15 import MONTHS, body, deck, fins, par, pitch, rubble, streets, windows
from schematy16 import dish, halfhip, hipped, lane, pots, shrub, side, spruce, tent, thujas
from schematy17 import KOPERTA, clump, free_side, kop, tree
from schematy18 import cube, grid, hedge, leaves, left, lift, saddle

MONTHS.update({"2017-09": "September 2017"})
TERRACE = "terrace house whose second floor stands in the roof behind a skirt of sheet"
DATES = {
    "439610420": (1985, 2000, "house of three storeys and an attic under a wide gable"),
    "439609901": (1985, 2000, "the garage side of the same house"),
    "439609670": (1995, 2008, "house with a steep gable and a porch in the cut corner"),
    "439610077": (1970, 1985, "house under a steep sheet roof with a wall dormer"),
    "439610496": (1980, 1995, "tall house under a steep roof with corner loggias"),
    "439610515": (1998, 2012, "low house under a big tiled roof"),
    "1085184689": (2015, 2023, "new house under a wide low gable"),
    "439610042": (2010, 2020, "small timber house under green tiles"),
    "439609782": (1998, 2010, "house on a high basement with gabled dormers"),
    "439610218": (1998, 2010, "small house under steep red tiles"),
    "1106005700": (2010, 2014, "small house of white blocks"),
    "439610295": (1980, 1995, KOPERTA),
    "440237112": (2004, 2011, "house under a hipped roof with a corner porch"),
    "440236403": (2002, 2010, "one-storey house under a big hipped roof"),
    "1106005681": (2009, 2013, "house with a round-headed balcony door"),
    "440236411": (2005, 2011, "house with a columned porch"),
    "440237405": (1998, 2009, "house of two crossing wings"),
    "439610228": (1975, 1990, "half of a pair of three-storey cubes"),
    "439610325": (1975, 1990, "half of a pair of three-storey cubes"),
    "439610152": (1975, 1990, "half of a pair of three-storey cubes"),
    "439610289": (1975, 1990, "half of a pair of three-storey cubes"),
    "439610548": (1975, 1990, "half of a pair of three-storey cubes"),
    "439610272": (1975, 1990, "half of a pair of three-storey cubes"),
    "439610416": (1975, 1990, "half of a pair with loggias over the whole front"),
    "439610400": (1975, 1990, "half of a pair with loggias over the whole front"),
    "439610320": (1982, 1998, "half of a pair with narrow gabled bays at the party wall"),
    "439610244": (1982, 1998, "half of a pair with narrow gabled bays at the party wall"),
    "439610047": (1985, 2005, "wing of white blocks behind a house"),
    "439609995": (1985, 2005, "timber shed"),
    "439609931": (1975, 1995, "timber garages"),
    "439610450": (1980, 2000, "garage"),
    "440050078": (1984, 1996, TERRACE),
    "440050102": (1984, 1996, TERRACE),
    "440050167": (1984, 1996, TERRACE),
    "440050055": (1984, 1996, TERRACE),
    "440050194": (1984, 1996, TERRACE),
    "440049938": (1984, 1996, TERRACE),
    "440049992": (1984, 1996, TERRACE),
    "440050091": (1984, 1996, TERRACE),
    "440050110": (1984, 1996, TERRACE),
    "440050000": (1984, 1996, TERRACE),
    "440050123": (1984, 1996, TERRACE),
    "440050074": (1984, 1996, TERRACE),
    "440050217": (1984, 1996, TERRACE),
    "440050043": (1984, 1996, TERRACE),
    "440050031": (1984, 1996, TERRACE),
    "440050064": (1984, 1996, TERRACE),
    "440050048": (1984, 1996, TERRACE),
    "440050220": (1984, 1996, TERRACE),
    "440050219": (1984, 1996, TERRACE),
    "440050087": (1984, 1996, TERRACE),
    "440050154": (1984, 1996, TERRACE),
    "440050080": (1984, 1996, TERRACE),
    "440050192": (1984, 1996, TERRACE),
    "440050068": (1984, 1996, TERRACE),
    "440050096": (1984, 1996, TERRACE),
    "440050137": (1984, 1996, TERRACE),
    "440050003": (1984, 1996, TERRACE),
    "440050122": (1984, 1996, TERRACE),
    "440050070": (1984, 1996, TERRACE),
    "440050047": (1984, 1996, TERRACE),
    "440050234": (1984, 1996, TERRACE),
    "440050230": (1984, 1996, TERRACE),
    "440049970": (1984, 1996, TERRACE),
    "440049940": (1984, 1996, TERRACE),
    "440050164": (1992, 2005, "brick villa under a hipped roof with a great dormer"),
    "440050126": (1992, 2005, "garage wing of the brick villa"),
    "439610133": (1980, 2000, "low garage"),
    "439609989": (1980, 2000, "low garage"),
}
SIDES = {}   # the walls seen in another colour than the front; the others: both
PLUM = ("#4a2c32", "#5a343a", "#3f262c")   # the purple-leaved plums planted along the street


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def steps(t0, t1, near, far, y, n, color, bars=None, base=0.0):
    """Steps going up from the street into the plot: from `near` at the ground to `far` at the height y, with a hand rail on either side."""
    g, h = (far - near) / n, (y - base) / n
    out = [slab(t0, t1, near + g * k, near + g * (k + 1), base - .2, base + h * (k + 1) - .01 * (k == n - 1), color) for k in range(n)]
    if bars:
        for t in (t0 + .02, t1 - .06):
            out += [wedge(round(t, 3), round(t + .04, 3), round(near + .05, 3), round(far, 3), round(base + .3, 3), round(base + h + v, 3), round(y + v, 3), bars) | dict(ends_m=[[round(t, 3), round(t + .04, 3), round(q + v - .05, 3), round(q + v, 3)] for q in (base + h, y)]) for v in (.45, .9)]
            out += [slab(t, t + .04, near + (far - near) * f - .02, near + (far - near) * f + .02, base + h + (y - base - h) * f - .1, base + h + (y - base - h) * f + .9, bars) for f in (.04, .35, .67, .97)]
    return out


def gablet(t0, t1, d0, d1, base, eave, apex, wall, roof, *, over=.25, out=.3, soffit=None):
    """A dormer with its own small gable to the street, running back from d0 into the main roof."""
    m, k = (t0 + t1) / 2, (apex - eave) / ((t1 - t0) / 2)
    b = [body([(t0, base), (t1, base), (t1, eave - .04), (m, apex - .04), (t0, eave - .04)], d0, d1, wall)]
    return b + [pitch(t0 - over, eave - k * over, m, apex, d0 - out, d1, roof, .12), pitch(m, apex, t1 + over, eave - k * over, d0 - out, d1, roof, .12)]


def flank(line, s0, s1, deep, base, eave, apex, wall, roof, *, over=.25, out=.3):
    """The same dormer on a side wall: `line` is the wall, s0 and s1 its ends along it, `deep` how far it runs back. For walls along d."""
    (ax, ad), (_, bd) = line
    way = 1 if bd > ad else -1                                                # the right wall runs into the plot, the left one towards the street
    m, k = (s0 + s1) / 2, (apex - eave) / ((s1 - s0) / 2)
    b = [face(line, [(s0, base), (s1, base), (s1, eave - .04), (m, apex - .04), (s0, eave - .04)], wall, out=0, near=-deep)]
    t0, t1 = sorted((ax + way * out, ax - way * deep))
    d = lambda s: ad + way * s  # noqa: E731
    for a, ya, z, yz in ((s0 - over, eave - k * over, m, apex), (m, apex, s1 + over, eave - k * over)):
        (d0, y0), (d1, y1) = sorted(((d(a), ya), (d(z), yz)))
        b.append(sheet(round(t0, 3), round(t1, 3), round(d0, 3), round(d1, 3), round(y0, 3), round(y1, 3), roof, over=0, thick=.12))
    return b


def shed(t0, t1, d0, d1, base, front, back, wall, roof, *, over=.2, out=.3, axis="d"):
    """A long dormer under one slope of its own, from `front` over its face to `back` where it meets the main roof."""
    k = (back - front) / (d1 - d0)
    return [wedge(t0, t1, d0, d1, base, front, back, wall), dict(shape="loft", axis="d", rect_m=[t0 - over, t1 + over, round(d0 - out, 3), d1], from_m=round(front - k * out, 3), to_m=round(back + .14, 3), ends_m=[[t0 - over, t1 + over, round(y, 3), round(y + .14, 3)] for y in (front - k * out, back)], color=roof, top=roof)]


def solar(t0, t1, d0, d1, y0, y1, n, m=2, color="#26303f"):
    """Panels lying on a slope that rises away from the street: n in a row, m rows."""
    g, h, k = (t1 - t0) / n, (d1 - d0) / m, (y1 - y0) / (d1 - d0)
    return [sheet(round(t0 + g * i + .02, 3), round(t0 + g * (i + 1) - .02, 3), round(d0 + h * j + .02, 3), round(d0 + h * (j + 1) - .02, 3), round(y0 + k * (h * j + .02), 3), round(y0 + k * (h * (j + 1) - .02), 3), color, over=0, thick=.05) for i in range(n) for j in range(m)]


def entries(h):
    out = []
    street = streets(out, DATES)
    sliwkowa_east(street)
    sliwkowa_far(street)
    rajgrodzka_pairs(street)
    wisniowa_sheds(street)
    konwaliowa_odd(street)
    konwaliowa_even(street)

    for e in unlined(out):                                                    # the side walls seen in another colour than the front
        c, facades = e["params"]["colors"], e["params"]["facades"]
        if c.get("side", c["wall"]) != c["wall"]:
            for k in SIDES.get(e["target"].rsplit("-", 1)[1], ("left", "right")):
                facades[k] = dict(facades.get(k) or {}, plain=True, color=c["side"])
    return out


def sliwkowa_east(street):
    """The even numbers from Rajgrodzka to the bend: detached houses on the outer side of the street."""
    sl = street("ulica Śliwkowa")
    choc, brickr, black = "#4a342c", "#a8503a", "#26262a"
    # 2: one house, two outlines
    ice, slate, dark = "#c3c6ce", "#3a4046", "#38302e"
    t, low = tent(10.1, 10.1, (6.1, 11.6), (9.9, 9.75), ice, slate, "#4a4644", over=(.75, 0), out=.75, back=.5, at=2.3)
    b = t + windows([(3.6, 1.1, 9.1, 9.85, 1), (6.6, 1.35, 9.35, 10.1, 1), (3.6, 1.1, 6.9, 8.3, 1), (6.6, 1.25, 6.9, 8.3, 1), (3.6, 1.1, 4.1, 5.5, 1), (6.6, 1.25, 4.1, 5.5, 1), (3.6, 1.0, 1.4, 2.6, 1), (6.6, 1.0, 1.4, 2.6, 1)], dark) + [slab(2.3, 10.05, -.04, 0, 8.82, 8.9, "#6d6a6c"), slab(2.3, 10.05, -.03, 0, 3.05, 3.12, "#9a9ca2"), on(((2.3, 10.1), (2.3, 0)), 0, 10.1, 8.82, 8.9, "#6d6a6c", out=.04)]
    b += thujas(7.2, 11.2, -3.6, 5.8, 5, ("#4f7034", "#456630"), 1.1) + spruce(5.4, -3.4, 3.0, 6.6, "#5a7a5c") + tree(2.6, -8.4, 3.4, 1.7, 5.2, PLUM) + tree(9.4, -8.4, 3.4, 1.7, 5.4, PLUM) + clump(-1.4, -1.8, 4.0, 3.2, "#5a8038", "#6d9040")
    b += lane((-3.4, -5.0), (10.1, -5.0), "iron", "#6d3a30", None, ("#a59c94", .15), 1.75, 2.7)
    sl("439610420", "Bladoniebieski dom z poddaszem, ul. Śliwkowa 2", "a tall house of three storeys and an attic under one wide gable to the street, smooth pale grey-blue render, dark frames without bars, a thin dark line under the attic, a slate-grey sheet roof; the wall to the garden is blind; a row of tall thujas and rust-brown iron before it.",
       [22.9572104, 53.8515603], 10.1, 10.1, colors(ice, slate, dark, "#a8abb2", chimney="#8a8c90"), low, [flat([2.5, 10.0, .3, 9.8], slate, low + .05)], b, party=False, low=[(-1, 2.28, -1, 12, .05)], chimneys=[(6.6, 5.4, 12.3), (8.4, 8.0, 11.6)], outer=(), rear=[(4.2, 1.2, 6.9, 1.4, dark), (7.6, 1.2, 6.9, 1.4, dark), (4.2, 1.2, 4.1, 1.4, dark), (7.6, 1.2, 4.1, 1.4, dark)], facades=dict(right=dict(plain=True)), seen="the front and the left side", over=.05)
    fall = lambda t: 10.12 - .46 * t  # noqa: E731
    b = [body([(0, 6.9), (5, 6.9), (5, fall(5) - .05), (0, fall(0) - .05)], 0, 10.1, ice), pitch(0, fall(0), 5.7, fall(5.7), -.75, 10.6, slate), pitch(0, fall(0) - .12, 5.7, fall(5.7) - .12, -.8, -.75, slate, .27), pitch(0, fall(0) - .05, 5.65, fall(5.65) - .05, -.72, 0, "#4a4644", .045)]
    b += [slab(0, 5, -.35, 0, 3.0, fall(5) - .1, ice), slab(0, .5, -.35, 0, 0, 3.0, ice), slab(4.6, 5, -.35, 0, 0, 3.0, ice)] + windows([(3.0, 2.0, 6.55, 8.0 - .4, 1), (3.0, 2.0, 4.0, 5.5, 1)], dark, -.35) + [slab(.5, 4.6, -.09, 0, 0, 2.9, "#2a2726"), slab(.5, 4.6, -.3, -.05, 2.5, 3.0, "#5a3f38")]
    b += spruce(5.9, -2.4, 4.0, 8.6, "#3f5f40") + spruce(9.0, -2.0, 3.4, 7.4, "#4a6a48") + lane((0, -5.0), (5.0, -5.0), "iron", "#6d3a30", None, None, 1.75, 5.0) + lane((5.0, -5.0), (12.0, -5.0), "iron", "#6d3a30", None, ("#a59c94", .15), 1.75, 2.7)
    sl("439609901", "Część z garażem bladoniebieskiego domu, ul. Śliwkowa 2", "the lower side of the same wide gable, standing a little forward: two broad windows one above the other and an open garage with a brown roller blind; two dark spruces beside it.",
       [22.9572316, 53.8514938], 5.0, 10.1, colors(ice, slate, dark, "#a8abb2"), 6.95, [flat([.1, 4.9, .2, 9.9], slate, 7.0)], b, party=False, outer=(), rear=[(2.5, 1.4, 4.1, 1.4, dark)], facades=dict(left=dict(plain=True)), seen="the front", over=.05)
    # 4
    rose, tile, board = "#d6b8ac", "#7a3a34", "#7a3f36"
    t, low = tent(9.0, 10.4, (4.8, 9.9), (5.95, 6.1), rose, tile, "#5a302a", over=(.7, .7), out=.8, back=.35, front=.5)
    b = t + [slab(4.2, 7.3, 0, .5, 0, 6.6, rose), body([(4.2, 6.6), (7.3, 6.6), (7.3, 7.5), (4.8, 9.75), (4.2, 9.3)], 0, .5, rose)] + windows([(2.7, 1.15, 5.7, 7.0, 2), (2.7, 1.15, 3.2, 4.5, 2)], choc, .5) + windows([(5.5, .7, 5.7, 7.0, 1), (5.5, .7, 3.2, 4.5, 1), (5.5, .8, 1.2, 1.9, 1)], choc) + gate(2.4, 2.3, 2.2, "#5a3a30", .5)
    b += [face(((7.3, .1), (9.05, .1)), [(0, 4.75), (1.75, 4.75), (1.75, 5.95), (0, 7.45)], board, out=.0, near=-.2, pattern="timber"), on(((9.0, .1), (9.0, 2.3)), 0, 2.2, 4.75, 6.0, board, out=.02, near=-.15, pattern="timber"), slab(7.3, 9.0, .1, 2.3, 4.7, 4.8, "#5a302a"), slab(8.72, 8.97, .13, .38, 2.1, 4.75, rose), slab(7.3, 9.0, .1, 2.3, 0, 2.1, "#b08a7c")]
    b += [arch(7.5, 8.75, 2.1, 4.5, "#e4d0c4", 2.3)] + [slab(7.65, 8.55, 2.2, 2.3, 2.1, 4.2, "#4a2a24"), slab(7.95, 8.25, 2.17, 2.2, 2.9, 3.8, "#a59a94")] + steps(7.35, 8.95, -3.0, .1, 2.1, 9, "#8a6a5c", black)
    b += flank(side(9.0, 10.4), 4.1, 6.9, 3.4, 5.8, 7.6, 9.1, "#e6dcd6", tile) + window_on(side(9.0, 10.4), 5.5, .8, 6.2, 7.5, choc) + dish(5.0, 4.4, 11.0, .45)
    b += lane((-3.6, -4.6), (7.0, -4.6), "iron", black, "#a8503a", (brickr, .5), 1.55, 2.65, "#8a4030") + lane((7.0, -4.6), (14.0, -4.6), "iron", black, brickr, None, 1.7, 3.5, "#8a4030") + spruce(1.2, -2.4, 2.6, 4.6, "#7a8a50") + thujas(-.9, .5, -1.6, 2.8, 1, ("#3f5f34",), 1.2) + clump(-2.2, -2.6, 3.4, 1.9, "#8a9a3c", "#7a8c38") + spruce(-3.4, -.4, 3.6, 6.4, "#6d8c94") + tree(4.6, -7.6, 4.2, 1.6, 5.8, PLUM)
    sl("439609670", "Różowy dom z gankiem w deskach, ul. Śliwkowa 4", "a rose-pink house with a steep gable to the street under a wine-red tiled roof; the right corner is cut away for a porch behind steps, over it a bay clad in level dark red boards; white dormer on the side with its own gable, dark brown windows, a garage under the front; black iron with arched tops between piers of orange-red brick, a blue spruce in the garden.",
       [22.9571527, 53.8517251], 9.0, 10.4, colors(rose, tile, choc, "#b89a90", chimney="#a8503a"), low, [flat([.5, 8.5, 2.5, 9.0], tile, low + .05)], b, party=False, low=[(4.2, 12, -1, .5, .05)], chimneys=[(5.2, 4.2, 10.9)], outer=(), rear=[(2.4, 1.2, 3.2, 1.3, choc), (6.0, 1.2, 3.2, 1.3, choc)], facades=dict(left=holes((4.6, 1.0, 3.2, 1.4, choc))), seen="the front and both sides", over=.05)
    # 6
    must, rusty, foot = "#b9ad4e", "#a88f78", "#a88478"
    b = shed(3.9, 7.5, -.0, 5.0, 6.0, 7.65, 10.6, must, rusty) + shed(0, 7.6, 9.8, 9.82, 6.0, 8.0, 8.0, must, rusty)[:1] + [wedge(0, 7.6, 5.0, 9.8, 6.0, 10.55, 8.05, "#c8b85a"), sheet(-.3, 7.7, 5.0, 9.8, 10.62, 8.12, rusty, over=0)]
    b += [sheet(a, a + g, d0, min(4.6, d0 + g1), 6.33 + .88 * d0, 6.33 + .88 * min(4.6, d0 + g1), ("#b5603c", "#c0c4c4", "#a5502f", "#b8bcbc")[j % 4], over=0, thick=.13) for j, a in enumerate((-.2, .3, .85, 1.4, 1.95, 2.5, 3.1, 7.8, 8.3, 8.8, 9.3, 9.8)) for g, d0, g1 in [(.24 + .06 * (j % 3), -.25 + (j * 1.3) % 1.9, 2.0 + (j * .9) % 2.2)]]
    b += windows([(1.4, 1.1, 3.75, 5.1, 2), (5.1, 1.1, 7.0 - .5, 7.6 - .15, 2), (7.9, 1.15, 3.5, 5.0, 2)], WHITE) + windows([(4.4, .7, 4.2, 5.0, 1), (.6, .6, 1.2, 2.2, 1)], WHITE) + [slab(2.55, 3.45, -.06, 0, 2.45, 4.75, "#5a3a30"), slab(4.0, 10.2, -2.4, 0, 2.3, 2.5, foot), *posts((4.1, 7.0, 10.0), -2.35, 2.3, foot, .25)] + fins(4.05, 10.15, -2.33, 2.5, .95, "pales", "#8a4a3c", ends=2.2) + pots(4.2, 10.0, -2.5, 3.1, 11, "#c84a7a", "#8a5a9a")
    b += [slab(5.0, 6.9, -.05, 0, .1, 2.0, "#3a2f2c"), slab(7.6, 9.8, -.05, 0, .1, 2.0, "#3a2f2c")] + steps(2.4, 3.6, -4.2, 0, 2.45, 11, "#a59a90", "#4a3a34") + spruce(4.8, -4.4, 3.2, 6.4, "#7f9c98") + tree(.6, -8.6, 4.4, 1.0, 5.6, PLUM)
    R = side(10.2, 9.8)
    b += [slab(10.2, 11.5, 3.0, 7.4, 5.3, 5.45, "#c8b85a")] + grid(((11.45, 3.0), (11.45, 7.4)), 0, 4.4, 5.45, .95, "boards", "#8a4a3c") + window_on(R, 4.6, 1.6, 5.5, 7.4, WHITE) + window_on(R, 3.0, 1.4, 2.8, 4.4, WHITE)
    b += lane((-5.0, -5.2), (11.4, -5.2), "iron", "#33343a", "#c8c5bf", ("#b0aca6", .2), 1.45, 3.3, "#a5a29c")
    sl("439610077", "Oliwkowożółty dom pod łatanym dachem, ul. Śliwkowa 6", "an olive-yellow house on a pinkish foot, its steep sheet roof patched silver and rust; a broad wall dormer in the middle of the front, straight steps to the door and beside them a terrace on posts with pales hung with pink and violet flowers, garages under it; the left gable almost blind, a balcony with boards in the right one; white block piers with black iron, a blue spruce.",
       [22.9570951, 53.8519104], 10.2, 9.8, colors(must, rusty, WHITE, foot, chimney="#8a8078", side="#aa9f3c"), 6.25, [par(0, 10.2, 0, 9.8, 6.3, 10.6, rusty, must, (.3, .3))], b, party=False, ground=(2.4, foot), chimneys=[(6.4, 3.6, 11.7), (8.0, 5.4, 11.2)], outer=(), rear=[(2.4, 1.2, 3.6, 1.3), (6.6, 1.2, 3.6, 1.3)], facades=dict(left=holes((4.6, .7, 5.6, 1.4, "#c8a8a0"), (3.4, .6, 6.9, 1.2, "#c8a8a0"), (5.2, .5, 9.0, .8), (8.8, .9, 1.0, 1.1))), seen="the front and both sides", over=.4)
    # 8
    cream, brown, gold = "#eae2cb", "#5a443c", "#c89c54"
    b = shed(.6, 5.4, .25, 4.7, 6.5, 8.1, 10.55, "#cfc4ae", brown, over=.35, out=.5) + windows([(2.1, 1.5, 6.95, 7.95, 2), (4.0, 1.5, 6.95, 7.95, 2)], WHITE, .25) + windows([(3.6, 2.6, 3.6, 5.05, 3), (1.5, .8, 1.2, 2.3, 2), (4.8, 1.2, 1.2, 2.3, 2)], WHITE) + [slab(0, 8.3, -.03, 0, 2.75, 2.82, "#d0c6ae")] + solar(5.7, 9.4, -.1, 4.6, 6.5, 10.75, 4, 3)
    b += [q for t in (1.8, 4.0) for q in (sheet(t, t + 1.7, 1.2, 1.3, 9.0, 10.3, "#2a3442", over=0, thick=.1), wedge(t, t + 1.7, 1.2, 2.6, 8.9, 9.0, 10.3, "#8a8f94"))]
    b += [slab(8.3, 9.46, .04, 4.2, y, y + .18, "#d8cfba") for y in (2.75, 5.35)] + [slab(9.2, 9.5, d, d + .3, 0, 6.3, cream) for d in (0, 3.0)] + grid(((9.44, 0), (9.44, 4.2)), .3, 4.2, 2.93, .95, "boards", "#5a3a30") + [slab(8.3, 9.4, -.02, .02, y + .2 * j, y + .2 * j + .1, "#5a3a30") for y in (3.1,) for j in range(4)] + window_on(((8.3, 0), (8.3, 4.2)), 2.4, 1.8, 2.95, 4.9, WHITE) + window_on(((8.3, 0), (8.3, 4.2)), 2.4, 1.8, .3, 2.3, WHITE) + dish(2.4, .15, 4.3, .5, line=((9.5, 0), (9.5, 4.2))) + [slab(9.5, 9.9, 3.1, 4.1, .3, 1.7, "#d5d4d0")]
    b += window_on(side(9.45, 8.3), 5.4, .8, 3.7, 5.0, WHITE) + window_on(side(9.45, 8.3), 7.4, .8, 3.7, 5.0, WHITE) + window_on(side(9.45, 8.3), 4.4, 1.2, 7.1, 8.4, WHITE) + window_on(side(9.45, 8.3), 7.4, .7, 1.0, 2.2, WHITE)
    b += [slab(-1.2, 0, 3.0, 7.0, 5.4, 5.55, "#8a7a6a")] + grid(((-1.15, 7.0), (-1.15, 3.0)), 0, 4.0, 5.55, .95, "boards", "#5a3a30") + window_on(left(9.5), 4.6, 1.8, 5.6, 7.5, WHITE)
    b += [q for t, w in ((-3.2, 3.0), (.2, 2.4)) for q in clump(t, -1.4, w, 1.4, "#5a8038", "#6d9040")] + hedge(-3.6, -2.2, -3.0, 5.0, 0, 1.7) + tree(5.0, -8.2, 5.4, 1.6, 6.6, PLUM) + [slab(4.8, 6.4, -2.8, -1.4, 0, .8, "#6d9a40", shape="bush", top="#c8c04a")] + lane((-4.0, -4.6), (9.6, -4.6), "iron", black, None, (gold, .45), 1.5, 2.7) + lane((9.6, -4.6), (15.6, -4.6), "iron", black, gold, None, 1.6, 2.0, "#d8c8a0")
    sl("439610496", "Kremowy dom z loggiami i kolektorami na dachu, ul. Śliwkowa 8", "a tall cream house under a steep brown sheet roof along the street: a long dormer with two windows and two raised solar collectors, black panels over the right half of the slope; at the right corner two loggias one above the other behind square pillars, on the left gable a balcony with dark boards; low yellow brick with black iron bent in waves, clipped bushes, a plum tree at the kerb.",
       [22.9570320, 53.8520965], 9.5, 9.5, colors(cream, brown, WHITE, "#d8cfba", chimney="#4a4240"), 6.4, [par(0, 9.5, 0, 9.5, 6.4, 10.85, brown, cream, (.45, .3))], b, party=False, chimneys=[(4.8, 5.6, 11.4)], outer=(), rear=[(1.4, 1.2, 3.7, 1.3), (6.4, 1.2, 3.7, 1.3)], low=[(4.0, 12, 8.32, 11, .05)], seen="the front and both sides", over=.45)
    # 10
    white, bark = "#eeece6", "#6a4a40"
    b = gablet(5.7, 7.9, .9, 4.2, 4.9, 6.3, 7.5, white, bark, over=.5, out=.5) + windows([(6.8, .95, 5.3, 6.4, 2)], choc, .9) + windows([(10.9, 1.7, 1.1, 2.55, 2)], choc) + [slab(.3, 7.65, .9, 1.12, 0, 4.7, white), slab(4.1, 5.9, .86, .9, 0, 2.6, "#6d4a40", pattern="brick"), slab(6.0, 7.1, .82, .9, .15, 2.4, "#5a3226"), slab(6.35, 6.6, .79, .82, .6, 2.1, "#8a7a70")] + gate(2.4, 2.6, 2.3, "#5a3a30", .9)
    b += solar(8.6, 12.4, .7, 3.5, 5.55, 7.95, 7, 2) + [slab(3.9, 7.7, -.4, 1.1, 0, .15, "#a59a90")] + [slab(t, t + .5, .3, .8, .15, .9, "#6d9a40", shape="bush", top="#c86a7a") for t in (7.0,)] + dish(7.9, 3.4, 9.0, .4)
    b += [dict(shape="column", rect_m=[t, t + w, d, d + w], from_m=0, to_m=h, color="#4a7a30", top="#5a8a38") for t, d, w, h in ((8.3, -1.9, 1.2, 3.0), (12.6, -1.8, 1.4, 3.6), (14.4, -1.0, 1.4, 3.4), (16.0, -.2, 1.4, 3.3), (17.6, .6, 1.4, 3.3), (5.0, -2.0, 1.0, 2.6))] + tree(3.0, -2.4, 4.4, 1.4, 4.4, ("#5a3a34", "#6d4038", "#4a302c")) + tree(6.6, -8.4, 3.8, 2.0, 6.8, PLUM) + spruce(-2.0, 1.0, 3.6, 5.0, "#5a7a44") + thujas(-1.0, 1.4, -.8, 2.2, 2, ("#4a7034",), .9)
    b += lane((-4.6, -5.4), (2.8, -5.4), "iron", black, None, (gold, .15), 1.45, 2.5) + lane((2.8, -5.4), (13.6, -5.4), "iron", black, None, (gold, .35), 1.5, 2.7) + lane((13.6, -5.4), (18.6, -4.2), "iron", black, None, None, 1.5, 2.6)
    sl("439610515", "Biały dom z garażem pod brązowym dachem, ul. Śliwkowa 10", "a low white house under a big brown tiled roof along the street, with one small gabled dormer over the door, solar panels, a garage in the left end and a patch of brown brick between them; behind the left end the roof runs further down; tall clipped thujas, a red-leaved maple, black iron on a low yellow brick wall.",
       [22.9567168, 53.8523339], 13.0, 10.0, colors(white, bark, choc, "#c8c4bc", chimney="#b5503a", side="#dfe4dd"), 4.75, [par(0, 13, 0, 8.6, 4.8, 8.25, bark, white, (.35, .35))], b + [sheet(-.3, 4.8, 8.5, 10.3, 4.9, 3.6, bark, over=0)], party=False, low=[(-1, 4.6, 8.62, 11, 3.7)], chimneys=[(8.2, 4.0, 9.2)], outer=[(5.8, .9, 4.6, 1.4, choc), (3.0, .9, 4.6, 1.4, choc), (4.6, 1.2, 1.1, 1.4, choc)], rear=[(7.0, 1.6, .9, 1.5, choc), (11.0, 1.2, .9, 1.4, choc)], seen="the front and both sides", over=.45)


def sliwkowa_far(street):
    """The houses beyond the bend; those past the crossing were photographed only in July 2012."""
    sl, old, corner = street("ulica Śliwkowa"), street("ulica Śliwkowa", "2012-07"), street("ulica Śliwkowa and ulica Czereśniowa")
    choc, black = "#4a342c", "#26262a"
    # 18
    snow, coal, iron = "#e9e9ea", "#3d4045", "#3a3c40"
    t, low = tent(16.8, 8.2, (8.6, 9.6), (3.45, 3.4), snow, coal, "#d5d5d4", over=(.6, .6), out=.6, back=0, low=3.1)
    b = t + windows([(5.2, 1.2, 4.5, 6.0, 2), (5.1, 1.3, 1.1, 2.7, 2), (8.6, 1.4, .4, 2.7, 2), (12.6, 1.2, 4.5, 6.0, 2), (14.0, 1.2, 1.1, 2.7, 2)], iron) + [slab(t_, t_ + .1, -.12, 0, 1.9, 2.2, "#2c2d30") for t_ in (3.9, 6.2, 7.4, 9.7, 12.9, 15.0)]
    b += [body([(0, 3.0), (11.9, 3.0), (11.9, 3.2), (5.2, 7.35), (0, 5.95)], 8.2, 16, snow), pitch(-.4, 5.95, 5.2, 7.4, 8.0, 16.4, coal), pitch(5.2, 7.4, 12.3, 3.05, 8.2, 16.4, coal)]
    L = left(16.0)
    b += window_on(L, 13.2, 1.3, 1.1, 2.6, iron) + window_on(L, 10.0, 1.1, .2, 2.4, iron, glass="#2c2f34", across=1) + [q for s in (6.4, 3.0) for q in window_on(L, s, 1.1, 4.0, 5.2, iron)] + window_on(L, 6.4, .9, .9, 2.4, iron, across=1) + window_on(L, 3.0, 1.1, 1.0, 2.4, iron) + tree(15.6, -4.6, 4.0, 1.7, 5.6, PLUM) + tree(5.0, -4.6, 3.0, 1.5, 4.6, PLUM)
    b += lane((2.6, -2.6), (18.6, -2.6), "mesh", "#6d6a66", None, None, 1.25, 2.2) + [on(((2.6, -2.6), (18.6, -2.6)), .3 * k, .3 * k + .012, .05, 1.2, "#8a8a88", out=.006, near=-.006) for k in range(54)] + [slab(-4.2, 0, -.5, 13.0, 0, .1, "#a5a29e")]
    sl("1085184689", "Nowy biały dom pod grafitowym dachem, ul. Śliwkowa 18", "a new house in smooth white render under dark grey tiles: a very wide gable to the street that comes down to the ground floor on both sides, dark windows with small black lamps beside them, and behind it a longer wing with a lower roof of its own, a drive of grey setts along the left side; a mesh fence.",
       [22.9553260, 53.8527365], 16.8, 16.0, colors(snow, coal, iron, "#c8c8c8", chimney="#3a3c40"), low, [flat([.6, 16.2, .3, 8.1], coal, low + .05), flat([.5, 11.4, 8.3, 15.7], coal, low + .02)], b, party=False, chimneys=[(8.0, 6.6, 10.3), (3.2, 11.0, 7.9)], outer=(), rear=[(3.0, 1.6, .9, 1.5, iron), (8.6, 1.8, .3, 2.1, iron)], facades=dict(right=holes((3.0, 1.2, 1.0, 1.5, iron), (6.0, 1.2, 1.0, 1.5, iron))), seen="the front and the left side, the right side from a distance", over=.05)
    # the timber house on the corner of Czereśniowa
    stain, moss, trimc = "#5f3224", "#3f6a36", "#7a4a34"
    t, low = tent(9.9, 11.6, (5.1, 7.75), (2.95, 2.85), stain, moss, "#6d3c2c", at=.3, front=1.55, over=(.5, .5), out=.75, back=.45, low=2.6, verge=trimc)
    t = [dict(q, pattern="timber") if q["color"] == stain else q for q in t]
    b = t + [slab(2.7, 6.1, 0, 1.56, 0, 2.55, stain, pattern="timber"), body([(2.7, 2.5), (6.1, 2.5), (4.4, 4.0)], 0, 2.4, stain, pattern="timber"), pitch(2.2, 2.1, 4.4, 4.05, -.45, 2.6, moss), pitch(4.4, 4.05, 6.6, 2.1, -.45, 2.6, moss), pitch(2.2, 1.98, 4.4, 3.93, -.5, -.45, trimc, .27), pitch(4.4, 3.93, 6.6, 1.98, -.5, -.45, trimc, .27)]
    b += windows([(3.6, .9, 4.4, 5.4, 2), (6.7, .9, 4.4, 5.4, 2)], WHITE, 1.55) + windows([(7.8, 1.3, 1.2, 2.5, 2)], "#c8a88a", 1.55) + [slab(3.9, 4.9, -.05, 0, .1, 2.15, "#3f2018"), slab(-.2, 10.2, .4, 1.46, 0, .1, "#b5b0a6")]
    b += [q for s, w_, y0, y1, n, f in ((2.6, .75, 2.0, 2.7, 1, trimc), (4.1, .5, 2.0, 2.7, 1, trimc), (5.4, .65, 2.0, 2.7, 2, WHITE), (6.2, .65, 2.0, 2.7, 2, WHITE), (7.9, 1.0, 1.4, 2.7, 1, "#9a6a4a")) for q in window_on(side(9.9, 11.6), s, w_, y0, y1, f, across=n)]
    b += [slab(t_, t_ + .14, d, d + .14, 0, 2.5, "#7a5238") for t_ in (5.2, 11.6) for d in (12.4, 15.2)] + [sheet(5.0, 12.0, 12.0, 15.6, 2.9, 2.5, moss, over=.1)] + [slab(5.6 + .5 * k, 6.05 + .5 * k, 14.4, 15.1, .05, 1.5 + .12 * (k % 3), ("#a5764c", "#b08458", "#96683f")[k % 3], pattern="timber_upright") for k in range(11)]
    b += [q for t_, d in ((1.6, -2.6), (7.4, -1.8), (11.6, 4.0), (11.8, 9.0)) for q in tree(t_, d, 1.7, .9, 3.0, ("#7a9a44", "#8aa84c", "#6d8c3c"), "#8a7a64")]
    b += [q for p0, p1 in (((-3.0, -5.0), (13.0, -5.0)), ((13.0, -5.0), (13.6, 15.0))) for q in lane(p0, p1, "mesh", "#4a5254", None, None, 1.15, 2.6) + [on((p0, p1), .28 * k, .28 * k + .012, .05, 1.1, "#5f686a", out=.006, near=-.006) for k in range(56)] + [on((p0, p1), 0, 15.9, -.1, .06, "#c9c3ba", out=.35, near=-.35)]]
    corner("439610042", "Drewniany dom pod zieloną dachówką, róg ul. Śliwkowej i Czereśniowej", "a small house of level planks stained wine-brown under a steep roof of green tiles, its gable to Śliwkowa with a gabled porch of the same making before it; to Czereśniowa a row of little square windows close under the eave; behind it an open shelter with a stack of firewood, young fruit trees, a bed of pebbles along a mesh fence. The side was seen in October 2023.",
           [22.9556947, 53.8526310], 10.2, 11.6, colors(stain, moss, trimc, "#a59a90", chimney="#8a8a88"), low, [flat([1.0, 9.2, 2.0, 11.0], moss, low + .05)], b, party=False, low=[(-1, 2.68, -1, 1.55, .05), (6.12, 12, -1, 1.55, .05), (2.68, 6.12, -1, 1.55, 2.4), (-1, .3, 1.55, 12, .05), (9.9, 12, 1.55, 12, .05)], outer=(), rear=[(5.0, 1.0, 4.4, 1.0, trimc), (3.0, 1.2, 1.2, 1.3, trimc)], facades=dict(left=holes((3.4, .9, 1.2, 1.3, trimc), (7.0, .9, 1.2, 1.3, trimc))), walls="timber", seen="the front and the right side", over=.05)
    # 49
    ash, graph, red = "#cfcecb", "#3f3c3c", "#a8604e"
    b = gablet(4.5, 6.7, .7, 4.2, 5.8, 7.0, 7.95, ash, graph, over=.45, out=.45) + gablet(11.1, 13.3, .7, 4.2, 5.8, 7.0, 7.95, ash, graph, over=.45, out=.45) + windows([(5.6, 1.0, 6.05, 7.0, 2), (12.2, 1.0, 6.05, 7.0, 2)], choc, .7) + windows([(5.3, .6, 2.8, 4.2, 1), (12.9, 1.5, 2.8, 4.2, 2), (6.7, .8, .9, 1.55, 1), (13.1, .8, .9, 1.55, 1)], choc)
    b += [body([(8.4, 4.2), (12.0, 4.2), (12.0, 4.35), (10.2, 6.4), (8.4, 4.35)], -1.3, 1.0, ash), pitch(7.5, 3.7, 10.2, 6.5, -1.7, 2.2, graph), pitch(10.2, 6.5, 12.9, 3.7, -1.7, 2.2, graph), *posts((8.55, 11.85), -1.2, 4.3, ash, .22), slab(8.4, 12.0, -1.3, 0, 0, 1.95, "#b5b2ae"), slab(9.6, 10.6, -.05, 0, 2.0, 4.0, "#8a5230"), slab(10.0, 10.2, -.07, -.05, 2.5, 3.6, "#5a4a44")] + steps(8.6, 11.8, -3.6, -1.3, 1.95, 9, red) + gate(2.0, 2.4, 2.2, "#8f5636")
    b += [sheet(15.0, 16.9, 2.5, 4.75, 4.1, 5.9, graph, over=0), sheet(15.0, 16.9, 4.75, 7.0, 5.9, 4.1, graph, over=0), face(side(16.6, 9.5), [(3.0, 3.8), (6.5, 3.8), (4.75, 5.5)], ash, out=.0, near=-1.4)] + window_on(((15.8, 2.8), (16.6, 3.9)), .7, .8, 1.9, 3.5, choc, across=1) + window_on(((16.6, 3.9), (16.6, 5.6)), .85, 1.2, 1.9, 3.5, choc) + window_on(side(15.2, 9.5), 4.75, .9, 6.6, 7.8, choc)
    b += [body([(9.4, 5.0), (15.2, 5.0), (15.2, 5.5), (12.3, 7.9), (9.4, 5.5)], 5.0, 9.5, ash), pitch(9.0, 5.2, 12.3, 8.0, 4.6, 9.9, graph), pitch(12.3, 8.0, 15.6, 5.2, 4.6, 9.9, graph)] + spruce(-3.4, -3.0, 3.0, 5.2, "#4f6f4c") + clump(-1.6, -8.6, 2.4, 2.0, "#6d9a40", "#7aa84a")
    b += lane((-1.0, -10.2), (17.6, -10.2), "mesh", "#6d3a30", None, None, 1.4, 3.1) + [on(((-1.0, -10.2), (17.6, -10.2)), .3 * k, .3 * k + .012, .05, 1.35, "#8a6a60", out=.006, near=-.006) for k in range(62)]
    old("439609782", "Jasnoszary dom z trzema daszkami od ulicy, ul. Śliwkowa", "a pale grey house on a high basement under a steep dark roof: two small gabled dormers and between them a gabled porch on posts at the head of broad brick-red steps, a lower garage wing on the left, a bay under its own gable on the right side, two brick chimneys; a wide lawn behind rust-brown mesh.",
        [22.9533952, 53.8530188], 16.6, 9.5, colors(ash, graph, choc, "#b5b2ae", chimney="#9a4a38"), 5.5, [par(4.0, 15.2, 0, 8.4, 5.5, 9.45, graph, ash, (.25, .35)), par(0, 4.05, 0, 7.2, 4.1, 7.55, graph, ash, (.3, 0))], b, party=False, low=[(-1, 4.0, -1, 7.22, 4.05), (15.2, 18, 2, 7, 3.9)], chimneys=[(8.0, 3.4, 10.4), (11.6, 5.4, 10.5)], outer=(), rear=[(6.4, 1.4, 2.8, 1.4, choc), (12.3, 1.8, 2.4, 2.0, choc), (12.3, 1.2, 5.6, 1.3, choc)], seen="the front and the right side", over=.5)
    # 28
    wheat, cherry, clay = "#e9e2d2", "#8a3234", "#a5503c"
    teeth = lambda t_, w_, y0, y1: [q for s in (-1, 1) for j in range(7) for x in ((t_ + s * (w_ / 2 + .05),) if 1 else ()) for wide in ((.24, .15)[j % 2],) for q in (slab(min(x, x + s * wide), max(x, x + s * wide), -.025, 0, y0 - .1 + (y1 - y0 + .2) * j / 7, y0 - .1 + (y1 - y0 + .2) * (j + 1) / 7, clay),)] + [slab(t_ - w_ / 2 - .2, t_ + w_ / 2 + .2, -.03, 0, y1 + .06, y1 + .24, clay)]  # noqa: E731
    b = windows([(2.3, 1.1, 1.1, 2.4, 2), (5.7, 1.1, 1.1, 2.4, 2)], WHITE) + teeth(2.3, 1.1, 1.1, 2.4) + teeth(5.7, 1.1, 1.1, 2.4) + gablet(3.1, 5.5, .8, 3.3, 4.2, 5.75, 7.1, "#7d7670", cherry, over=.45, out=.5) + windows([(4.3, 1.1, 4.7, 5.8, 2)], WHITE, .8)
    b += [slab(7.05, 7.24, -.03, 0, .34 * k, .34 * k + .3, clay) for k in range(11)] + [on(((7.27, 0), (7.27, 6.3)), 0, .2 + .1 * (k % 2), .34 * k, .34 * k + .3, clay, out=.03) for k in range(11)]
    R, W = ((7.27, 0), (7.27, 6.3)), ((6.3, 6.3), (6.3, 14.5))
    b += [q for y0, y1 in ((1.1, 2.4), (4.6, 5.9)) for q in window_on(R, 3.2, .95, y0, y1, WHITE) + [on(R, 3.2 + s * .62 - (.12 if j % 2 else .09), 3.2 + s * .62 + (.12 if j % 2 else .09), y0 - .1 + .21 * j, y0 + .1 + .21 * j, clay, out=.03) for s in (-1, 1) for j in range(7)] + [on(R, 2.5, 3.9, y1 + .06, y1 + .24, clay, out=.03)]]
    b += [body([(0, 3.4), (6.3, 3.4), (6.3, 3.75), (3.2, 6.95), (0, 3.9)], 4.0, 14.5, wheat), pitch(-.4, 3.5, 3.2, 7.0, 3.6, 14.9, cherry), pitch(3.2, 7.0, 6.75, 3.3, 3.6, 14.9, cherry)] + window_on(W, 1.6, 1.0, .9, 2.4, WHITE) + window_on(W, 3.4, .95, .15, 2.3, clay, glass="#6d3a24", across=1) + window_on(W, 6.0, .95, .9, 2.4, WHITE) + flank(((6.3, 5.0), (6.3, 14.5)), 2.4, 4.4, 2.4, 3.9, 5.0, 6.2, "#7d7670", cherry, over=.4)
    b += spruce(-.4, -2.4, 3.4, 6.6, "#4a7a40") + spruce(9.6, -1.6, 3.2, 6.2, "#4f7a44") + lane((-1.0, -4.4), (8.6, -4.4), "pales", "#6d4636", None, None, 1.15, 2.4) + lane((-1.4, 10.0), (-1.0, -4.4), "pales", "#6d5a50", None, None, 1.15, 2.4) + lane((8.6, -4.4), (12.0, -4.4), "pales", "#6d4636", "#d5d2ca", None, 1.15, 3.4)
    old("439610218", "Kremowy dom z ceglanymi obwódkami okien, ul. Śliwkowa 28", "a small cream house under steep cherry-red tiles, every window edged with toothed bricks and the corners too, a brick-red foot, a gabled dormer clad in grey weathered boards; a narrower wing with the door runs back into the garden; brown pales, young spruces.",
        [22.9536658, 53.8531875], 7.3, 14.5, colors(wheat, cherry, WHITE, clay, chimney="#a5503c"), 3.75, [par(0, 7.25, 0, 6.3, 3.8, 7.6, cherry, wheat, (.35, .35))], b, party=False, ground=(.35, clay), low=[(-1, 9, 6.32, 16, 3.4)], chimneys=[(2.0, 3.6, 8.3)], outer=(), rear=[(3.2, 1.4, .9, 1.5)], facades=dict(left=holes((11.6, 1.0, 1.1, 1.3), (11.6, .9, 4.6, 1.3))), seen="the front and the right side", over=.45)
    # the next one
    block, umber, conc = "#d9dad6", "#453a38", "#a5a4a0"
    b = windows([(2.5, 1.5, 1.2, 2.6, 2), (6.5, .8, 1.2, 2.6, 1)], choc, .7) + [slab(4.0, 5.0, .62, .7, .5, 2.6, "#5a3a2c"), slab(2.9, 6.6, -1.0, .7, 0, .5, conc), slab(2.5, 7.0, -1.4, -1.0, 0, .32, conc), slab(2.2, 7.3, -1.8, -1.4, 0, .16, conc), *posts((3.2,), -.75, 3.3, conc, .22)]
    b += gablet(3.0, 6.4, .9, 5.2, 4.2, 6.1, 7.9, "#c5c6c2", umber, over=.55, out=.7) + windows([(4.7, 1.5, 4.7, 6.2, 2)], choc, .9) + [sheet(1.4, 2.3, 1.6, 2.7, 5.35, 6.4, "#33404c", over=0, thick=.2), sheet(-.3, 7.6, -1.0, .1, 3.0, 3.85, umber, over=0)] + [sheet(-.5, .4, 3.4, 6.9, 2.5, 2.5, umber, over=.1)]
    old("1106005700", "Dom z białych bloczków pod brązową dachówką, ul. Śliwkowa", "a small house photographed in July 2012 before it was rendered: walls of white blocks with pale joints, a steep brown tiled roof that runs forward over the entrance on one round post, a broad gabled dormer, a skylight, concrete steps. The panes are guessed, the openings were still empty; the finished colour is not known.",
        [22.9533294, 53.8532775], 7.3, 10.5, colors(block, umber, choc, conc, chimney="#5a4440"), 3.75, [par(0, 7.3, .0, 10.0, 3.8, 7.75, umber, block, (.35, .35))], b, party=False, low=[(2.7, 6.3, 10.02, 12, 2.6)], chimneys=[(1.6, 4.4, 9.2), (6.9, 5.6, 8.9)], outer=[(5.0, 1.0, 4.4, 1.3, choc), (5.0, 1.2, 1.1, 1.3, choc)], rear=[(1.6, 1.2, 1.0, 1.4, choc)], walls="brick", seen="the front and the left side", over=.5)
    # and the next
    ochre, rust, cocoa = "#d8bf7c", "#6a5a54", "#6a463e"
    b = windows([(2.25, 1.9, 6.3, 7.7, 3), (2.2, 1.8, 3.6, 4.95, 3), (2.2, 1.0, 1.2, 2.2, 2)], WHITE) + windows([(6.2, 1.7, 5.75, 7.5, 2), (5.0, .8, 5.6, 7.5, 1), (6.2, 1.7, 3.2, 4.9, 2), (5.0, .8, 2.9, 4.9, 1), (6.2, 1.0, 1.2, 2.1, 2)], WHITE, 1.4) + deck(4.25, 8.1, 5.55, .0, 1.4, "boards", "#5a3a34", ochre) + deck(4.25, 8.1, 2.85, .0, 1.4, "boards", "#5a3a34", ochre) + dish(5.8, .9, 8.4, .5) + dish(7.0, .0, 6.8, .5) + pots(4.6, 7.8, .1, 3.7, 4, "#c86a4a")
    R = side(7.8, 10.0)
    b += [on(R, 6.0, 7.0, 2.6, 4.6, "#6d3f2a", out=.05), slab(7.8, 9.2, 5.6, 7.4, 0, 2.6, cocoa), *[slab(7.86, 9.0, 5.6 - .32 * (k + 1), 5.6 - .32 * k, 0, 2.6 - .29 * (k + 1), "#8a6a60") for k in range(8)]] + grid(((9.15, 5.6), (9.15, 7.4)), 0, 1.8, 2.6, .95, "boards", "#5a3a34")
    b += [slab(-5.2, -.4, -1.4, 1.6, 0, 2.2, "#9aa5a2"), slab(-5.3, -.3, -1.5, 1.7, 2.2, 2.3, "#5a5654"), slab(-3.0, -.6, -1.46, -1.4, .1, 2.1, "#b0bab8", pattern="timber_upright")] + spruce(2.6, -4.0, 4.0, 8.6, "#3f5f3c") + spruce(.0, -3.6, 3.0, 7.0, "#4a6a44") + clump(9.6, -2.6, 3.6, 2.0, "#6d8c48", "#7a9a50") + lane((-.4, -5.0), (9.0, -5.0), "iron", "#33333a", "#33333a", None, 1.45, 3.1, wide=.12)
    kop(old, "439610295", "Miodowy dom z krzywym szczytem, ul. Śliwkowa", "a tall house of the \"envelope\" kind: a plain bay under a low roof and beside it a wing under a very steep lopsided gable of brown sheet that comes down to the ground-floor door on the right side; honey-yellow render on a chocolate foot, two loggias with dark brown boards, white windows, two dishes; a tin garage to the left, tall spruces before it.",
        [22.9530653, 53.8533520], 7.8, 10.0, 4.2, 1.4, 8.2, 10.55, ochre, rust, WHITE, b, peak=((5.7, 11.8), 2.0, (4.0, 8.75), .55, -.2, "#6d5a50", "#4a3a36"), foot=(2.35, cocoa), chimneys=[(1.6, 5.4, 11.2)], outer=(), rear=[(2.0, 1.6, 6.3, 1.4), (2.0, 1.6, 3.6, 1.4), (6.0, 1.4, 3.6, 1.4)], seen="the front and both sides")
    # 67
    sand, tiles, door = "#cbbca6", "#40373a", "#5f3a2c"
    t, _ = tent(7.4, 5.0, (4.9, 8.0), (5.9, 5.9), sand, tiles, "#5a4438", at=2.5, front=-.12, over=(.55, .55), out=.6, back=0, low=0.0)
    b = t + windows([(4.9, 1.4, 4.9, 6.3, 2), (4.0, .65, 2.0, 3.5, 1), (5.9, .65, 2.0, 3.5, 1)], choc, -.12) + gate(1.25, 2.0, 2.2, door) + [slab(9.4, 10.5, 1.92, 2.0, .7, 2.9, door), slab(7.6, 12.2, -.03, 2.0, 0, .7, "#8a8078"), slab(11.85, 12.15, .05, .35, .7, 3.7, sand), slab(6.2, 7.0, -.55, -.12, 4.9, 5.5, "#d8d8d6")] + windows([(8.3, .6, 1.5, 2.9, 1)], choc, 2.0) + steps(8.8, 11.2, -1.6, 0, .7, 4, "#8a8078")
    b += [sheet(1.1, 2.0, 3.6, 4.4, 5.4, 6.22, "#33404c", axis="t", over=0, thick=.14), sheet(10.2, 11.1, 4.4, 5.2, 6.22, 5.4, "#33404c", axis="t", over=0, thick=.14)] + [slab(-2.6, -.1, 1.6, 6.4, 2.3, 2.42, "#8a7a6c"), *posts((-2.5,), 1.7, 2.3, "#6d5a4a"), *posts((-2.5,), 6.2, 2.3, "#6d5a4a")] + [slab(-2.3 + .55 * k, -1.8 + .55 * k, 1.8, 2.6, 0, 2.0 - .1 * (k % 2), ("#b08c62", "#a07c54")[k % 2], pattern="timber_upright") for k in range(4)]
    b += lane((-3.0, -4.6), (8.6, -4.6), "boards", "#4a3a38", None, None, 1.5, 2.4)
    old("440237112", "Piaskowy dom z podcieniem w narożniku, ul. Śliwkowa", "a sand-coloured house under a hipped roof of dark brown tiles: a two-storey projection with its own gable in the middle, a garage at the left, the right corner open as a porch round the brown door, skylights; split firewood under a lean-to, a tall fence of brown planks.",
        [22.9520885, 53.8534180], 12.2, 11.6, colors(sand, tiles, choc, "#a59a8c", chimney="#5a4a44"), 4.3, [hipped([0, 12.2, 0, 9.8], 4.35, 8.8, tiles, sand)], b, party=False, low=[(7.6, 13, -1, 1.98, .05), (-1, 9.8, 9.82, 13, 3.4)], chimneys=[(4.2, 5.4, 9.8)], outer=[(4.0, .8, 1.8, 1.4, choc), (6.4, 1.0, 1.2, 1.9, choc)], rear=[(3.0, 1.4, 1.2, 1.4, choc), (7.0, 1.8, .7, 2.0, choc)], facades=dict(left=holes((7.8, .9, 1.6, 1.1, choc))), seen="the front and both sides", over=.5)
    # 38
    honey, terra, brick = "#e4d5a6", "#8f4536", "#7a4038"
    b = gate(9.5, 2.5, 2.2, "#8a4c34") + windows([(3.6, 1.9, 1.15, 2.4, 3)], choc, 2.5) + [slab(5.7, 6.7, 2.44, 2.5, .25, 2.4, "#6d3f2c"), slab(4.6, 7.1, .6, 2.5, 0, .22, "#a56a58")] + pots(2.6, 4.6, 2.25, .72, 5, "#c83c34", "#d8504a") + [slab(2.6, 4.6, 2.1, 2.5, .62, .78, "#8a5a44")]
    b += [sheet(t_, t_ + .8, 5.2, 6.3, 5.0 + .05, 5.95, "#40505a", over=0, thick=.2) for t_ in (4.7, 6.2)] + [arch(6.95, 7.09, .9, 1.6, "#4a342c", 2.5)]
    b += lift(lane((-1.6, -7.0), (12.6, -7.0), "iron", black, brick, (brick, .35), 1.45, 2.85, "#3f3a3c"), 0) + lane((12.6, -7.0), (13.4, 12.0), "mesh", "#6d7270", None, None, 1.4, 2.5) + spruce(5.2, -1.0, 2.2, 3.4, "#7f9c98") + spruce(1.8, -3.6, 1.3, 1.6, "#7f9c98") + thujas(11.4, 12.6, -4.6, 4.2, 2, ("#5a8a3c", "#4a7a34"), 1.3) + [q for k in range(5) for q in (shrub(1.0 + 1.5 * k, -4.6, .8, .7, "#4f8038", "#5f9040"),)] + thujas(14.0, 14.2, 2.0, 3.0, 1, ("#5a8a3c",), 1.2) + tree(-2.6, 1.6, 2.2, .8, 3.6, ("#7a9a50", "#6d8c44", "#8aa85a"))
    old("440236403", "Parterowy dom pod wielkim czerwonym dachem, ul. Śliwkowa 38", "a one-storey house in honey-yellow render under a broad hipped roof of red tiles, a garage under a smaller hip standing forward, red pelargoniums under the brown window, two brick chimneys and skylights; brick piers with arched black iron, blue spruces and clipped box.",
        [22.9519887, 53.8536969], 12.3, 15.1, colors(honey, terra, choc, "#b5a58c", chimney="#9a4a3a"), 2.75, [hipped([0, 12.0, 2.5, 15.0], 2.8, 7.35, terra, honey), hipped([7.1, 12.0, 0, 7.0], 2.8, 4.5, terra, honey)], b, party=False, low=[(-1, 7.08, -1, 2.48, .05)], chimneys=[(4.0, 8.2, 7.6), (9.8, 6.4, 6.6)], outer=[(3.6, .8, 1.2, 1.2, choc)], rear=[(5.6, 1.8, .4, 2.0, choc)], facades=dict(left=holes((3.0, 1.0, 1.1, 1.3, choc), (8.0, .8, 1.1, 1.3, choc))), seen="the front and both sides", over=.55)
    # 81
    base, brickd = "#a8a49a", "#8a4338"
    t, _ = tent(6.1, 5.4, (3.05, 7.0), (4.45, 4.45), base, brickd, "#6d4a3c", over=(.6, .5), out=.7, back=0, low=0.0)
    b = t + windows([(2.7, 1.4, 3.6, 5.2, 3), (1.3, 1.0, 1.4, 2.6, 2)], "#7a4a34") + [arch(2.0, 3.4, 4.8, 5.75, "#7a4a34"), arch(2.07, 3.33, 4.8, 5.68, "#4d5a62", out=.05), slab(2.67, 2.73, -.07, 0, 5.2, 5.6, "#7a4a34"), slab(.9, 4.6, -1.0, 0, 3.28, 3.44, "#c0bcb2"), slab(4.0, 5.0, -.06, 0, .3, 2.4, "#4a3a34"), slab(3.4, 6.0, -1.2, 0, 0, .3, "#b5b0a6"), slab(5.7, 5.95, -1.1, -.85, .3, 2.6, base)]
    b += [pitch(3.3, 2.45, 4.7, 2.75, -1.25, 0, "#c0bcb2", .14), pitch(4.7, 2.75, 6.2, 2.45, -1.25, 0, "#c0bcb2", .14)] + gate(7.9, 2.3, 2.3, "#7a4a3a", 1.3) + spruce(15.4, -5.6, 4.0, 9.0, "#3f5a44") + clump(11.4, -5.0, 3.0, 2.4, "#5f8a3c", "#6d9a48") + lane((11.0, -6.6), (17.6, -6.6), "slats", "#6d645c", None, None, 1.3, 2.2)
    old("1106005681", "Dom z łukowym oknem balkonowym, ul. Śliwkowa", "a house under brick-red tiles photographed in July 2012 while it was being finished: a gable to the street with a tall round-headed balcony door over a bare slab, a curved concrete canopy over the entrance, a garage set back under the main roof; the walls in grey base coat. The finished colour is not known.",
        [22.9511344, 53.8536992], 10.3, 12.3, colors(base, brickd, "#7a4a34", "#8f8b82", chimney="#6d3f38"), 4.4, [par(0, 10.3, 1.3, 12.3, 4.45, 8.1, brickd, base, (.3, .35))], b, party=False, low=[(6.12, 12, -1, 1.28, .05)], chimneys=[(5.0, 5.6, 9.0), (7.6, 6.4, 8.8)], outer=[(4.0, 1.0, 1.2, 1.3), (6.8, 1.0, 5.0, 1.3)], rear=[(2.4, 1.6, 1.1, 1.4), (7.0, 1.2, 1.1, 1.4)], seen="the front", over=.45)
    # 52
    milk, night, oakd = "#eae9e6", "#363a40", "#8a5632"
    t, _ = tent(10.6, 6.0, (8.65, 6.75), (4.55, 4.55), milk, night, "#4a4c50", at=6.7, over=(.65, .65), out=.65, back=0, low=3.1)
    b = t + windows([(5.4, 1.4, 1.55, 3.0, 2), (12.1, 1.4, 1.55, 3.0, 2)], oakd, 1.3) + [slab(8.1, 9.1, 1.24, 1.3, .75, 2.9, oakd), slab(6.5, 10.8, -.03, 1.3, 0, .72, "#b5b2ac"), *[dict(rect_m=[t_, t_ + .26, .05, .31], from_m=.72, to_m=3.1, shape="column", color="#dcdad4", top="#dcdad4") for t_ in (6.75, 7.25, 9.8, 10.3)], face(((0, 0), (30, 0)), [(8.05, 4.55), (9.25, 4.55), (8.65, 5.6)], oakd, out=.04), face(((0, 0), (30, 0)), [(8.2, 4.65), (9.1, 4.65), (8.65, 5.42)], "#4d5a62", out=.06)] + steps(7.4, 9.9, -1.1, 0, .7, 4, "#a5a29c") + gate(1.6, 2.4, 2.4, oakd, 3.1)
    b += [slab(12.0, 13.3, 1.24, 1.3, .1, .6, "#3a3c40"), *solar(11.0, 12.7, 3.0, 4.5, 6.05, 7.3, 2, 1, "#8a98a4")] + [body([(6.6, 4.0), (10.1, 4.0), (10.1, 4.6), (8.35, 7.4), (6.6, 4.6)], 7.0, 12.4, milk), pitch(6.1, 3.85, 8.35, 7.45, 7.0, 12.8, night), pitch(8.35, 7.45, 10.6, 3.85, 7.0, 12.8, night)]
    old("440236411", "Biały dom z portykiem na czterech kolumnach, ul. Śliwkowa 52", "a white house under anthracite tiles: over the door a gabled projection carried by two pairs of round columns, with a small three-cornered window in it, honey-brown windows, a flat-roofed garage on the left; it stands in open grass with gravel drives.",
        [22.9504744, 53.8541390], 13.5, 12.4, colors(milk, night, oakd, "#c8c6c0", chimney="#33363a"), 4.35, [par(3.3, 13.5, 1.3, 11.4, 4.4, 8.45, night, milk, (.35, .35))], b, party=False, low=[(-1, 3.28, -1, 11, 3.15), (3.28, 6.7, -1, 1.28, .05), (10.3, 15, -1, 1.28, .05), (6.4, 10.5, -1, 1.28, .05)], chimneys=[(5.6, 6.4, 9.3), (9.4, 6.0, 9.2)], outer=(), rear=[(8.35, 1.6, .7, 2.1, oakd), (5.0, 1.2, 1.2, 1.4, oakd), (12.0, 1.2, 1.2, 1.4, oakd), (8.35, 1.0, 4.6, 1.3, oakd)], facades=dict(right=holes((5.0, 1.1, 1.3, 1.4, oakd), (6.5, 1.2, 5.0, 1.3, oakd))), seen="the front", over=.5)
    # 83
    beige, salmon, sepia = "#d9c3a8", "#d88e6a", "#55423f"
    t, low = tent(8.0, 12.0, (4.0, 8.85), (5.15, 5.15), beige, "#3a3d44", "#4a3f3c", over=(.5, .5), out=.6, back=.5)
    b = t + windows([(1.9, 1.2, 4.6, 6.0, 2), (5.2, 1.15, 4.6, 6.0, 2), (3.6, .9, 7.15, 7.8, 1), (1.9, 1.2, 1.75, 3.15, 2), (3.9, .7, 1.95, 3.05, 1)], choc) + [slab(.0, 2.9, -.025, 0, 1.45, 3.45, salmon), slab(6.6, 8.0, -.025, 0, 1.45, 5.15, salmon), slab(5.4, 6.4, -.06, 0, 1.2, 3.3, "#6d3a2c"), face(((0, 0), (30, 0)), [(2.9, 1.4), (5.3, 1.4), (5.3, 2.4), (4.4, 2.3)], sepia, out=.03), sheet(4.2, 9.6, -1.7, 0, 3.25, 3.75, "#5a4a46", over=0, thick=.1), *posts((4.3, 9.3), -1.6, 3.2, sepia, .1), slab(4.2, 9.6, -1.7, 0, 0, 1.2, sepia)]
    b += grid(((4.2, -1.65), (9.6, -1.65)), 0, 5.4, 1.2, .95, "iron", sepia) + [on(((8.0, 1.5), (13.0, 1.5)), 0, 5.0, 1.2, 5.0, salmon, out=.03), on(side(13.0, 10.5), 0, 9.0, 0, 1.2, sepia, out=.03)] + window_on(((8.0, 1.5), (13.0, 1.5)), 2.4, 1.3, 2.0, 3.3, choc, out=.08) + steps(4.4, 5.6, -3.7, -1.7, 1.2, 6, "#7a5a50") + [slab(13.0, 14.1, 4.4, 7.6, 4.1, 4.25, sepia)] + grid(((14.05, 4.4), (14.05, 7.6)), 0, 3.2, 4.25, .95, "iron", sepia) + window_on(side(13.0, 10.5), 6.0, 1.5, 4.3, 6.2, choc)
    b += [slab(-7.5, -2.0, 11.0, 16.0, 0, 4.6, salmon), slab(-7.6, -1.9, 10.9, 16.1, 4.6, 4.75, "#3a3d44"), slab(-6.6, -2.8, 10.94, 11.0, .1, 2.3, "#8a4c34", pattern="timber"), *windows([(-5.4, 1.0, 3.1, 4.0, 2), (-3.4, 1.0, 3.1, 4.0, 2)], choc, 11.0)]
    b += [q for t_ in (.6, 2.2, 4.0, 7.4, 9.4, 11.0) for q in thujas(t_, t_ + .1, -3.9, 2.3, 1, ("#5a8a34", "#4f8030"), .8)] + tree(11.4, -3.0, 3.6, 1.6, 5.0, ("#8aa84c", "#7a9a44", "#96b058")) + lane((-1.0, -5.2), (13.4, -5.2), "iron", "#4a3634", "#b5764c", ("#b5764c", .4), 1.45, 2.4, "#4a4446") + lane((13.4, -5.2), (13.8, 11.0), "mesh", "#5f6466", None, None, 1.4, 2.6)
    old("440237405", "Beżowo-łososiowy dom na rzucie krzyża, ul. Śliwkowa 83", "a house of two crossing wings under dark grey tiles: a gable to the street in beige with patches of salmon at the corners, the side wing all salmon, a chocolate foot that climbs aslant to the door, a canopy of brown sheet over a terrace with bent iron; a flat salmon garage at the back; brick piers with brown arched iron, small thujas.",
        [22.9497381, 53.8541034], 13.0, 12.0, colors(beige, "#3a3d44", choc, sepia, chimney="#c8a860"), low, [flat([.5, 7.6, .4, 11.6], "#3a3d44", low + .03), par(4.0, 13.0, 1.5, 10.5, 5.1, 8.3, "#3a3d44", beige, (0, .4))], b, party=False, ground=(1.2, sepia), low=[(8.0, 14, -1, 1.48, .05), (8.0, 14, 10.52, 13, .05)], chimneys=[(5.2, 5.6, 9.6), (11.2, 5.0, 9.8)], outer=(), rear=[(2.4, 1.4, 4.4, 1.4, choc), (5.6, 1.4, 1.9, 1.4, choc)], facades=dict(left=holes((4.0, 1.0, 1.9, 1.3, choc), (8.0, 1.0, 1.9, 1.3, choc))), seen="the front and both sides", over=.05)


def rajgrodzka_pairs(street):
    """The pairs of three-storey cubes that were left between Rajgrodzka and Wiśniowa, looked at from both streets."""
    both = "ulica Rajgrodzka and ulica Wiśniowa"
    fall, july, aug = street(both, "2017-09"), street(both, "2012-07"), street(both)
    choc, maroon, rust = "#4f3a34", "#6a3632", "#7a4436"
    late = " The front was photographed in September 2017, the back in July 2012."
    # the pair behind rowans and a tall hedge
    mist, siding = "#cfd0d3", "#e3e2dd"
    b = [slab(8.1, 8.22, -.1, .02, 0, 9.0, maroon)] + hedge(-.6, 7.2, -9.6, 1.6, 0, 3.0, ("#5f7f3c", "#6d8c44", "#547434")) + tree(4.0, -11.4, 4.0, 2.8, 8.4, ("#5f7a34", "#a05a34", "#6d8a3c")) + lane((7.2, -9.0), (13.0, -9.0), "slats", "#6d3f36", None, None, 1.4, 2.9)
    b += [slab(0, 5.6, 9.4, 14.2, 5.15, 5.4, maroon), slab(0, 5.6, 14.05, 14.2, 5.4, 6.45, maroon, pattern="timber_upright"), slab(5.45, 5.6, 9.45, 14.2, 5.4, 6.45, maroon, pattern="timber_upright"), slab(.03, .3, 9.4, 14.17, 5.4, 7.62, mist), *posts((2.8, 5.5), 14.04, 7.7, maroon, .15, 5.4), sheet(-.1, 5.9, 9.3, 14.5, 8.35, 7.75, rust, over=0)]
    b += [on(((5.6, 14.2), (0, 14.2)), 1.2, 2.6, 6.6, 7.4, "#c8a050", out=-.6, near=-.65), slab(0, 5.6, 9.42, 14.2, 7.65, 7.75, "#5a3a30")] + window_on(((5.6, 14.2), (0, 14.2)), 3.9, 1.3, 3.2, 4.5, WHITE) + window_on(((5.6, 14.2), (0, 14.2)), 1.6, 1.3, 3.2, 4.5, WHITE)
    b += lane((9.0, 24.5), (.2, 24.5), "boards", "#7a3a30", None, ("#7a4a40", .3), 2.3, 2.8) + hedge(.6, 8.6, 21.6, 1.7, 0, 3.1, ("#4f7a38", "#5a8a40", "#456c30")) + tree(10.2, 20.0, 3.2, 1.0, 5.4, PLUM)
    cube(fall, "439610228", "Jasnoszara połowa bliźniaka z krytym balkonem, ul. Rajgrodzka", "the left half of a pair of three-storey cubes behind a tall hedge and rowans: pale grey render, white windows, a brown eave and downpipe; to Wiśniowa a wing whose upper floor is an open balcony closed with dark red boards under its own roof. Most of the front is hidden by the trees, its windows follow the neighbouring pair." + late,
         [22.9638687, 53.8481241], 8.2, 14.2, 9.4, 9.2, 11.75, mist, rust, WHITE, [(6.2, 1.0, 8.05, 8.6, 1), (2.1, 1.0, 8.05, 8.6, 1), (5.5, 1.8, 6.2, 7.5, 2), (2.4, 2.4, 5.25, 7.4, 3), (5.5, 1.8, 3.2, 4.5, 3), (2.3, 2.2, 3.2, 4.5, 3)], b, mirror=True, decks=((.1, 4.7, 5.15, 1.1, "iron", "#d0cfc8", "#c8c8c8"),), back=[(6.9, .8, 8.0, 8.6, 1), (6.9, 1.0, 6.2, 7.4, 1), (6.9, 1.0, 3.6, 4.6, 1)],
         low=[(-1, 5.62, 9.42, 16, 5.15), (5.62, 12, 9.42, 16, .05)], free=[(3.4, .8, 6.3, 7.2), (6.4, .8, 6.3, 7.2), (6.4, .8, 3.5, 4.4)], chimneys=[(1.0, 5.6, 12.9), (6.4, 5.2, 12.2)], chimney="#6d4a40", seen="the back and the edges of the front")
    b = hedge(-.4, 6.6, -9.6, 1.6, 0, 2.9, ("#6d8c44", "#7a9a48", "#5f7f3c")) + dish(8.6, -.2, 6.6, .55) + clump(9.4, -6.0, 5.0, 4.2, "#6d9048", "#7a9a50") + tree(4.0, -6.6, 5.0, 2.0, 8.0, ("#5f7a3c", "#6d8a44", "#547034")) + [slab(8.0, 8.22, -.08, 0, 0, 9.0, maroon)] + [slab(0, 8.2, -.03, 0, 0, 2.6, "#dcdad4", pattern="brick")]
    b += thujas(.2, 8.6, 22.3, 3.4, 7, ("#4a7a38", "#558640", "#406c30"), 1.3) + lane((9.0, 24.5), (-.4, 24.5), "boards", "#7a3a30", None, ("#7a4a40", .3), 2.3, 2.8)
    cube(fall, "439610325", "Biała połowa bliźniaka obita sidingiem, ul. Rajgrodzka", "the right half of the pair: white, its rear wing clad in level white boards almost to the eave, a dish on the corner; a spreading tree and a hedge stand before it. Most of the front is hidden, its windows follow the neighbouring pair." + late,
         [22.9639707, 53.8480815], 8.2, 14.2, 9.5, 9.2, 11.75, siding, "#8a5246", WHITE, [(6.2, 1.0, 8.05, 8.6, 1), (2.1, 1.0, 8.05, 8.6, 1), (5.7, 1.8, 6.2, 7.5, 2), (2.4, 2.4, 5.25, 7.4, 3), (5.7, 1.8, 3.2, 4.5, 2), (2.3, 2.2, 3.2, 4.5, 3)], b, decks=((.1, 4.7, 5.15, 1.1, "iron", "#d0cfc8", "#c8c8c8"),), tails=((0, 5.75, 14.2, 8.0),), tail_wall=siding, pattern="timber",
         free=[(3.4, .8, 6.3, 7.2), (6.4, .8, 6.3, 7.2)], rear=[(2.9, 1.8, 3.2, 1.3), (2.9, 1.4, 6.0, 1.3)], chimneys=[(1.0, 5.6, 12.6)], chimney="#6d4a40", seen="the back and the edges of the front")
    # the low garages behind two of the halves, of which only an edge or nothing is seen
    b = [slab(-.1, 5.1, -.3, 5.95, 2.42, 2.56, "#8a8078"), slab(1.1, 3.9, -.1, 0, .03, 2.1, "#c8a8a0", pattern="timber_upright")]
    july("439610133", "Niski garaż za miodową połową bliźniaka, ul. Wiśniowa", "a low flat-roofed garage at the back of the ochre half, of the height the GUGiK model gives; only the edge of its brown wall shows between a tree and the gates beside it, the gate is a guess after the neighbouring one.",
         [22.9630912, 53.8485572], 5.0, 6.0, colors("#a08a6c", "#8a8078", "#c8a8a0"), 2.4, [flat([.1, 4.9, .1, 5.9], "#8a8078", 2.42)], b, party=False, outer=(), over=.05, seen="an edge")
    b = [pitch(-.15, 3.05, 5.85, 2.62, -.3, 7.7, "#7a5a50", .12), body([(0, 2.3), (5.7, 2.3), (5.7, 2.6), (0, 3.02)], 0, 7.5, siding), slab(1.4, 4.2, -.1, 0, .03, 2.15, "#6d3a32", pattern="timber_upright")]
    july("439609989", "Niski garaż za białą połową bliźniaka, ul. Wiśniowa", "a low garage behind the white half, of the height and slope the GUGiK model gives; a tall fence and thujas hide it from the street, so its walls and gate are guesses after the house.",
         [22.9640806, 53.8481924], 5.7, 7.6, colors(siding, "#7a5a50", WHITE), 2.4, [flat([.1, 5.6, .1, 7.4], "#7a5a50", 2.42)], b, party=False, outer=(), over=.05, seen="nothing but its place behind the fence")
    # the cream pair with a little roof over the balcony
    cream, bisc, bark = "#eae2cd", "#bfac90", "#6a463c"
    b = [sheet(.6, 4.9, -1.4, 0, 7.45, 7.95, bark, over=.05, thick=.1), slab(.14, .24, -.06, 0, 0, 9.05, "#d5c8b0")] + [slab(8.5, 8.6, -.1, .02, 0, 9.0, bark)] + tree(5.0, -4.4, 3.4, .8, 4.6, ("#5f7a44", "#6d8a4c", "#547038")) + [q for t in (2.0, 7.6, 12.0) for q in tree(t, -9.6, 2.7, 4.4, 8.6, ("#8a9a4c", "#7a8c44", "#a87a40"), "#c8c4bc")] + lane((.21, -5.6), (13.4, -5.6), "pales", "#5a302a", "#e0ddd6", ("#d8d4ca", .3), 1.45, 3.0, "#8a857c")
    G = ((5.5, 15.8), (0, 15.8))
    b += [slab(4.0, 11.0, 19.6, 22.8, 0, 3.3, "#8a8076", pattern="timber_upright"), slab(3.8, 11.2, 19.4, 23.0, 3.3, 3.5, "#5a504a"), *[slab(11.2 + .5 * k, 11.65 + .5 * k, 21.6, 22.6, 0, 2.6 + .1 * (k % 3), ("#c8a270", "#b8905c", "#d0ac7c")[k % 3], pattern="timber_upright") for k in range(6)]]
    b += lane((14.4, 23.5), (-.2, 23.5), "pales", "#4a2c26", "#d8d5ce", ("#c8c4bc", .5), 1.55, 3.0, "#6d4038") + [on(G, .4, 5.1, 2.6, 2.7, "#a59a8c", out=.1)]
    cube(fall, "439610152", "Kremowa połowa bliźniaka z daszkiem nad balkonem, ul. Rajgrodzka", "the left half of a pair of three-storey cubes: cream render, brown windows, a long balcony with a little roof of brown sheet of its own; to Wiśniowa a beige wall, a low flat annex and a big shed of weathered planks beside a stack of firewood; dark brown pales between white block piers, rowans with whitewashed trunks." + late,
         [22.9635692, 53.8482514], 8.6, 15.8, 9.3, 9.1, 11.3, cream, bark, choc, [(6.5, 1.1, 7.95, 8.5, 1), (2.1, 1.1, 7.95, 8.5, 1), (6.0, 1.3, 5.9, 7.2, 2), (2.6, 2.6, 5.2, 7.2, 4), (5.9, 1.3, 3.2, 4.5, 2), (2.1, 2.2, 3.1, 4.5, 3)], b, mirror=True, decks=((.1, 4.9, 5.1, 1.2, "iron", "#b5a07c", "#d8cdb5"),), back=[(1.6, 1.0, 8.1, 8.65, 1), (5.7, 1.1, 8.1, 8.65, 1), (1.7, 1.4, 6.1, 7.4, 2), (3.9, .75, 6.1, 7.4, 1), (1.7, 1.4, 3.7, 4.9, 2), (5.6, 1.4, 3.7, 4.9, 2)],
         back_wall=bisc, low=[(-1, 5.5, 9.32, 18, 2.5), (5.5, 12, 9.32, 18, .05)], free=[(3.4, .8, 6.3, 7.2), (6.4, .8, 3.5, 4.4)], chimneys=[(5.4, 5.0, 12.3), (1.2, 5.4, 12.2)], chimney="#7a5a50", seen="both fronts")
    b = [slab(0, 7.9, -.03, 0, 2.7, 4.96, "#d8bf96"), slab(7.8, 7.92, -.1, .02, 0, 9.0, bark)] + hedge(.4, 7.4, -7.6, 1.5, 0, 3.0, ("#4f8a34", "#5a963a", "#467c30")) + tree(8.8, -9.6, 2.7, 4.4, 8.6, ("#8a9a4c", "#7a8c44", "#a87a40"), "#c8c4bc") + lane((.21, -5.6), (11.4, -5.6), "pales", "#5a302a", "#e0ddd6", ("#d8d4ca", .3), 1.45, 3.0, "#8a857c")
    G = ((5.2, 15.7), (0, 15.7))
    b += grid(G, 0, 5.2, 2.6, .95, "iron", "#4a3a34") + [q for k in range(8) for q in (shrub(.4 + .62 * k, 15.8, .6, .5, "#c83c30", "#5a8a40", 3.2),)] + [on(G, 1.4, 4.0, .05, 2.2, "#6d302a", out=.05, pattern="timber_upright")] + [dict(shape="column", rect_m=[t, t + 1.6, d, d + 1.6], from_m=0, to_m=2.5, color="#4f7a38", top="#5a8a40") for t, d in ((6.4, 18.0), (7.6, 18.8), (8.8, 19.6))] + lane((11.6, 23.5), (.2, 23.5), "pales", "#4a2c26", "#8a4438", ("#8a4438", .5), 1.55, 3.4, "#8a4438")
    cube(fall, "439610289", "Kremowa połowa bliźniaka nad zielonym żywopłotem, ul. Rajgrodzka", "the right half of the pair: cream with a broad honey-coloured band across the first floor, white windows, a balcony with bent iron; to Wiśniowa two balconies, a garage whose flat top is a terrace hung with red pelargoniums; a tall clipped hedge before the front." + late,
         [22.9636712, 53.8482082], 7.9, 15.7, 9.2, 9.1, 11.3, cream, bark, WHITE, [(5.6, 1.1, 7.95, 8.5, 1), (1.9, 1.1, 7.95, 8.5, 1), (5.4, 2.0, 5.2, 7.2, 3), (1.9, 1.5, 5.9, 7.2, 2), (5.3, 2.0, 3.2, 4.5, 3), (1.9, 1.5, 3.2, 4.5, 2)], b, decks=((3.6, 7.8, 5.0, 1.1, "iron", "#a08a74", "#d8cdb5"),), back=[(6.0, 1.2, 8.1, 8.65, 1), (2.1, 1.2, 8.1, 8.65, 1), (4.5, .9, 5.6, 7.5, 1), (2.0, 1.4, 6.1, 7.4, 2), (4.5, .9, 2.9, 4.8, 1), (2.0, 1.4, 3.7, 4.9, 2)],
         bdecks=((3.1, 7.3, 5.4, .9, "iron", "#4a3a34", "#a59a8c"),), back_wall=bisc, low=[(-1, 5.25, 9.22, 18, 2.6), (5.25, 12, 9.22, 18, .05)], free=[(3.4, .8, 6.3, 7.2), (6.4, .8, 3.5, 4.4)], chimneys=[(1.4, 5.2, 12.4)], chimney="#a8503c", seen="both fronts")
    # the taupe and the ochre halves
    taupe, trimm, ochre, foot = "#b5ab96", "#6d3c33", "#bfa363", "#b0664c"
    b = [slab(0, 8.8, -.03, 0, 8.55, 9.1, trimm), slab(8.45, 8.8, -.03, 0, 0, 8.55, trimm), slab(.0, .35, -.03, 0, 0, 8.55, trimm), slab(.35, 8.45, -.025, 0, 0, 1.0, foot)] + dish(.2, -.9, 8.3, .6) + [slab(2.6, 3.4, -1.2, -1.14, 5.1, 5.7, "#d8d8d4")]
    b += [q for t, w_ in ((1.4, 2.6), (4.0, 3.2), (6.8, 2.8)) for q in tree(t, -4.2, w_, .9, 3.4, ("#6d9448", "#7aa04e", "#5f8640"))] + pots(4.6, 8.4, -5.2, 0, 5, "#e0d8c0", "#c86a5a") + lane((.05, -6.4), (9.2, -6.4), "iron", "#5a2f2a", None, ("#a59c90", .15), 1.35, 2.5) + spruce(12.6, -4.8, 4.0, 8.0, "#2f4a30") + spruce(10.4, -3.6, 3.0, 6.4, "#3a5638")
    b += [slab(3.4, 11.2, 20.2, 24.0, 0, 2.7, "#6d3f30", pattern="timber_upright"), sheet(3.1, 11.5, 19.8, 22.1, 2.75, 3.9, "#b5bab4", over=0), sheet(3.1, 11.5, 22.1, 24.4, 3.9, 2.75, "#b5bab4", over=0), on(((3.0, 25.0), (0, 25.0)), 0, 3.0, .1, 1.7, "#b5a89c", out=.03)] + lane((11.2, 25.0), (3.0, 25.0), "iron", "#6d302a", None, ("#8a8078", .2), 1.6, 2.6) + [on(((4.2, 15.4), (0, 15.4)), .5, 3.9, .05, 2.2, "#c8a8a0", out=.05, pattern="timber_upright")] + spruce(2.2, 19.0, 2.6, 4.6, "#4a7038")
    cube(july, "439610548", "Szarobeżowa połowa bliźniaka z bordowymi listwami, ul. Rajgrodzka", "the left half of a pair of three-storey cubes: taupe render framed by strips of wine-brown at the corners and under the eave, white windows, a long balcony of black iron, a dish at the seam; to Wiśniowa another balcony, a garage with a dusty pink gate and a broad shed of brown planks under corrugated sheet; a small orchard behind low iron.",
         [22.9629215, 53.8485245], 8.8, 15.4, 9.5, 9.1, 11.2, taupe, "#8a5a4c", WHITE, [(6.4, 1.2, 7.85, 8.4, 2), (1.9, 1.2, 7.85, 8.4, 2), (6.4, 1.6, 5.8, 7.2, 2), (2.4, 2.6, 5.15, 7.2, 3), (6.3, 1.6, 3.2, 4.5, 2), (2.4, 2.6, 3.2, 4.5, 3), (6.3, 1.2, 1.2, 2.0, 2), (2.6, 1.4, 1.2, 2.0, 2)], b, mirror=True, decks=((.7, 6.6, 5.05, 1.1, "iron", "#3a3436", "#9a9084"),), back=[(1.2, 1.1, 8.0, 8.55, 1), (6.2, 1.1, 8.0, 8.55, 1), (1.3, 1.3, 6.1, 7.5, 2), (4.2, .9, 5.6, 7.5, 1), (1.3, 1.3, 3.6, 4.9, 2), (4.3, 1.2, 3.4, 5.0, 2)],
         bdecks=((2.2, 7.6, 5.4, .9, "iron", "#4a3a3a", "#8a7a74"),), back_wall="#a08e88", low=[(-1, 4.2, 9.52, 17, 2.5), (4.2, 7.7, 9.52, 12.4, 2.6), (4.2, 12, 12.42, 17, .05), (7.7, 12, 9.52, 12.42, .05)], chimneys=[(5.4, 5.0, 12.4), (1.6, 5.4, 12.0)], chimney="#8a7a6c", free=[(3.4, .8, 6.3, 7.2), (6.4, .8, 3.5, 4.4)], seen="both fronts")
    b = [slab(0, 9.1, -.03, 0, 0, 2.6, foot), slab(0, 9.1, -.03, 0, 8.7, 9.05, trimm)] + spruce(2.6, -5.0, 5.2, 9.0, "#6d8a90") + spruce(8.4, -4.0, 4.6, 10.6, "#3a5a34") + clump(8.0, -5.2, 5.0, 2.6, "#5f7a3c", "#7a8c48") + clump(4.6, -5.6, 2.2, 1.0, "#8a9a6c", "#9aa87c") + lane((.05, -6.4), (9.6, -6.4), "iron", "#5a2f2a", None, ("#a59c90", .15), 1.35, 2.5)
    b += lane((9.4, 25.0), (.4, 25.0), "iron", "#6d302a", None, ("#8a8078", .2), 1.6, 2.6) + tree(7.0, 19.4, 4.4, .9, 4.6, ("#7a9a3c", "#8aa844", "#6d8c38")) + [slab(3.6, 4.0, 13.4, 24.0, 0, .08, "#a56a5a")]
    cube(july, "439610272", "Miodowa połowa bliźniaka za srebrnym świerkiem, ul. Rajgrodzka", "the right half of the pair: ochre render on a brick-red foot, white windows, a brown roof; a silver spruce and a dark one hide half of the front; to Wiśniowa an olive-brown wall with two balconies of black iron.",
         [22.9630319, 53.8484778], 9.1, 12.4, 9.5, 9.1, 11.2, ochre, "#8a5a4c", WHITE, [(7.1, 1.1, 7.85, 8.45, 2), (2.6, 1.1, 7.85, 8.45, 2), (7.0, 2.1, 5.8, 7.2, 3), (2.5, 2.4, 5.15, 7.2, 3), (6.9, 1.8, 3.2, 4.5, 2), (2.5, 2.4, 3.2, 4.5, 3), (6.9, 1.5, .9, 1.9, 2)], b, decks=((.4, 5.4, 5.05, 1.1, "iron", "#3a3436", "#9a9084"),), back=[(7.2, 1.0, 8.0, 8.55, 1), (2.3, 1.0, 8.0, 8.55, 1), (4.9, .9, 5.6, 7.5, 1), (2.3, 1.9, 6.1, 7.4, 3), (4.9, .9, 2.9, 4.8, 1), (2.4, 1.9, 3.5, 4.8, 3)],
         bdecks=((3.8, 8.9, 5.4, 1.0, "iron", "#2c2c2e", "#7a6a50"), (3.8, 8.9, 2.7, 1.0, "iron", "#2c2c2e", "#7a6a50")), back_wall="#a8926a", low=[(-1, 5.05, 9.52, 14, .05), (5.05, 12, 9.52, 14, 3.0)], chimneys=[(5.6, 5.0, 12.4), (1.8, 5.4, 12.0)], chimney="#8a7a6c", free=[(3.4, .8, 6.3, 7.2), (6.4, .8, 3.5, 4.4)], seen="both fronts")
    # the pair with loggias over the whole front
    chalk, tin, blue = "#dedbd4", "#a5483e", "#41566a"
    F = ((0, -1.2), (30, -1.2))

    def loggia(way, name, what, anchor, mirror, D, roof, frame, front, blocks, porch, **more):
        w = 7.3
        b = halfhip(w, 12.15, 8.85, 11.9, roof, "right", -1.2) + [slab(0, w, -1.2, 0, 6.75, 8.75, chalk), *[slab(.0, w, -1.25, 0, y - .22, y, chalk) for y in (4.1, 1.4)], slab(0, .16, -1.22, 0, 0, 6.75, chalk), slab(w - .09, w + .02, -1.28, -1.17, 1.4, 6.75, "#8a8a88")]
        b += windows([(1.6, 1.25, 7.15, 7.75, 1), (4.7, 1.3, 7.15, 7.75, 1)], frame, -1.2) + windows(front, frame) + [slab(.1, w - .1, -.9, 0, 0, 1.15, "#8a8078")]
        L = ((w, 12.15), (0, 12.15))
        b += [q for y0, y1 in ((5.95, 7.3), (3.35, 4.7)) for s, wide in ((1.8, 1.4), (4.9, 1.7)) for q in window_on(L, w - s, wide, y0, y1, frame)] + [q for s in (1.8, 4.9) for q in window_on(L, w - s, 1.1, 7.9, 8.45, frame)] + [on(L, 0, w, 0, 2.6, "#7a665c", out=.03), on(L, 0, w, 2.6, 2.7, "#5a504c", out=.04)]
        aug(way, name, what, anchor, porch[0], D, colors(chalk, roof, frame, "#8a8078", chimney="#5a6068", side="#cfcfcf"), 8.8, [flat([.1, w - .1, .2, 12.0], roof, 8.85)], b + blocks, mirror=mirror, low=[(w, 12, -1, porch[1], .05), (w, 12, porch[1], 6.6, 3.3), (w, 12, 6.6, 14, .05)], outer=(), over=.05, seen="both fronts", **more)

    b = [q for y in (4.1, 1.4) for q in fins(.2, 7.2, -1.16, y, .95, "boards", "#a5503c")] + thujas(-.2, 7.6, -8.2, 2.6, 9, ("#4f8a3a", "#5a9640"), .9) + tree(9.8, -7.4, 3.6, 1.0, 4.8, ("#7aa04c", "#8aae54", "#6d9444")) + lane((.05, -7.0), (11.0, -7.0), "pales", "#7a4034", None, None, 1.6, 2.6)
    L = ((7.3, 12.15), (0, 12.15))
    b += [on(L, 7.3 - 5.7, 7.3 - 3.9, .1, 2.5, "#5a3426", out=.06), on(L, 7.3 - 4.85, 7.3 - 4.75, .4, 2.4, "#c8a880", out=.08), on(L, 7.3 - 6.6, 7.3 - 3.2, 2.62, 2.8, "#8a7a70", out=.5)] + [slab(5.4, 11.4, 20.6, 24.0, 0, 2.6, "#6d5648", pattern="timber_upright"), sheet(5.1, 11.7, 20.3, 24.4, 3.4, 2.6, "#8a5a48", over=0)] + lane((5.4, 24.2), (-.4, 24.2), "pales", "#7a4a34", None, None, 1.5, 2.9) + clump(8.4, 14.4, 2.4, 2.8, "#4f6f34", "#5f8040")
    loggia("439610416", "Połowa bliźniaka z ceglastymi balkonami przez cały front, ul. Rajgrodzka", "the left half of a pair of three-storey cubes whose attic floor stands forward over loggias as wide as the house: pale render, brown windows, broad level boards stained brick-red on both floors, a red sheet roof; a row of young thujas behind brown pales; to Wiśniowa a flat pale front on a stone foot, a brown door, sheds of weathered planks along the street.",
           [22.9574629, 53.8508060], True, 12.1, tin, "#7a3f2c", [(4.5, 2.4, 4.15, 6.4, 4), (1.6, 1.8, 5.0, 6.4, 2), (4.5, 2.4, 1.45, 3.7, 4), (1.6, 1.8, 2.3, 3.7, 2)], b, (9.4, 3.1), chimneys=[(.6, 6.6, 13.2)])
    b = tree(8.0, -5.4, 3.8, 1.0, 5.0, ("#6d8a3c", "#7a9a48", "#5f7c38")) + clump(1.0, -5.6, 3.4, 3.4, "#6d9448", "#7aa050") + lane((.05, -7.0), (9.6, -7.0), "pales", "#7a4034", None, None, 1.6, 2.6) + tree(11.8, -5.0, 3.4, 1.2, 5.0, ("#6d8a3c", "#7a9a48", "#5f7c38"))
    b += [slab(.0, 4.0, 20.4, 24.0, 0, 2.7, "#6d6056", pattern="timber_upright"), sheet(-.2, 4.3, 20.1, 24.3, 3.3, 3.0, "#5a5450", over=0), wedge(.0, 4.0, 20.4, 24.0, 2.6, 3.2, 3.0, "#6d6056")] + lane((9.4, 24.2), (4.2, 24.2), "pales", "#4a2c26", None, None, 1.7, 2.6) + clump(-.2, 17.4, 3.4, 3.4, "#8aa84c", "#9ab858")
    loggia("439610400", "Połowa bliźniaka z otwartymi loggiami i niebieskim dachem, ul. Rajgrodzka", "the right half of the pair: the same loggias left without any balustrade, dark brown windows, a slate-blue sheet roof; two old fruit trees before it; to Wiśniowa the same pale front behind a leaning shed of grey planks.",
           [22.9575780, 53.8507580], False, 12.2, blue, "#4a342e", [(2.1, 1.8, 5.0, 6.4, 3), (5.1, 2.2, 4.15, 6.4, 3), (2.1, 1.8, 2.3, 3.7, 3), (5.1, 2.2, 1.45, 3.7, 3)], b, (9.1, 3.0))
    tin_and_blocks(july)


def tin_and_blocks(july):
    """A pair of quite another kind: narrow gabled bays at the party wall and long slopes falling to either side."""
    ash, zinc, wine, block = "#9a9a9c", "#9db0b0", "#6a383a", "#d6d4ce"

    def half(way, name, what, anchor, mirror, w, wall, roof, back, frame, blocks, pattern=None, bays=2.88, **more):
        gab = lambda d0, d1, col, out0, out1: [body([(0, 5.4), (bays, 5.4), (bays, 8.3), (bays / 2, 9.55), (0, 8.3)], d0, d1, wall), pitch(.0, 8.3, bays / 2, 9.6, d0 - out0, d1 + out1, col), pitch(bays / 2, 9.6, bays + .35, 7.99, d0 - out0, d1 + out1, col)]  # noqa: E731
        b = saddle(bays, w, 0, 7.0, 12.0, 5.5, 10.6, 6.9, 5.0, wall, roof, .5, (0, .45)) + saddle(0, bays, 3.2, 7.0, 10.6, 7.85, 10.6, 7.95, 6.0, wall, roof, .0, (0, 0)) + gab(1.75, 7.0, roof, .4, 0) + gab(7.0, 12.0, back, 0, .4)
        slope = next(q for q in b if q.get("shape") == "loft" and q["color"] == roof and q["rect_m"][2] >= 6.9)
        slope["color"] = slope["top"] = back
        b = [dict(q, pattern=pattern) if pattern and q["color"] == wall else q for q in b]
        b += windows([(bays / 2 + .05, 1.4, 6.1, 7.5, 2), (bays / 2 + .05, 1.4, 3.3, 4.7, 2)], frame, 1.75)
        L = ((w, 12.0), (0, 12.0))
        b += window_on(L, w - 1.45, 1.4, 6.2, 7.5, frame) + window_on(L, w - 1.45, 1.4, 3.8, 5.1, frame)
        july(way, name, what, anchor, w, 12.0, colors(wall, roof, frame, "#8a8884", chimney="#8a8078"), 5.45, [flat([bays + .1, w - .1, .3, 11.8], roof, 5.5), flat([.1, bays, 2.0, 11.8], roof, 5.5)], b + blocks, mirror=mirror, low=[(-1, bays, -1, 1.73, .05)], over=.05, seen="both fronts", **dict(dict(walls=pattern) if pattern else {}, **more))

    b = gablet(5.4, 7.0, .9, 3.4, 5.8, 7.4, 8.4, ash, zinc, over=.25, out=.3) + windows([(6.2, .85, 6.45, 7.35, 1)], WHITE, .9) + windows([(4.2, .85, 3.3, 4.6, 1)], WHITE) + [arch(3.5, 5.3, .05, 2.2, "#3a3030"), slab(.5, 2.4, 1.65, 1.75, .05, 2.1, "#4a3434", pattern="timber_upright")]
    L = ((7.6, 12.0), (0, 12.0))
    b += window_on(L, 7.6 - 5.0, 2.3, 3.7, 5.0, WHITE, across=3) + window_on(L, 7.6 - 3.5, .9, 2.9, 5.0, WHITE, across=1) + [on(L, .1, 4.6, .1, 2.4, "#6d6a68", out=.02), on(L, 0, 4.7, 2.5, 2.7, "#8a8a8c", out=.5), on(L, 3.9, 4.9, .1, 2.3, "#33302e", out=.05)] + window_on(L, 7.6 - 4.9, 1.7, 1.2, 2.2, WHITE, out=.08)
    b += lane((.21, -6.4), (8.2, -6.4), "pales", "#5a2f2c", "#c8c2b8", ("#a59c90", .15), 1.35, 2.9) + clump(9.0, -6.8, 5.6, 4.2, "#5a8038", "#6d9040") + spruce(7.6, -4.2, 2.6, 5.6, "#3f6038") + clump(11.6, -7.2, 4.0, 1.6, "#8a9a5c", "#7a8c4c")
    b += [body([(9.0, 0), (12.4, 0), (12.3, 1.2), (11.7, 2.0), (10.7, 2.3), (9.7, 2.0), (9.1, 1.2)], 16.0, 22.4, "#cfdcd8"), sheet(-1.0, 2.6, 16.4, 19.2, 2.0, 2.6, "#c5cac8", over=0), *posts((-.9, 2.4), 16.5, 2.0, "#5a4a40"), *posts((-.9, 2.4), 19.0, 2.5, "#5a4a40")] + lane((13.0, 23.6), (-.2, 23.6), "pales", "#4a2c26", None, ("#8a8078", .1), 1.6, 2.6)
    half("439610320", "Szara połowa bliźniaka pod dachem z blachy, ul. Rajgrodzka", "the left half of a pair unlike its neighbours: grey unpainted render under a long steep slope of pale tin with one small gabled dormer; beside the party wall a narrow three-storey bay with its own gable, a round-headed garage and a square one; to Wiśniowa the slope comes lower still, a dark porch, a polytunnel in the garden.",
         [22.9632311, 53.8483953], True, 7.6, ash, zinc, "#b8bec0", WHITE, b, chimneys=[(6.6, 3.4, 10.6), (2.8, 6.4, 11.6)], outer=[(4.6, .9, 3.4, 1.3), (7.4, .9, 3.4, 1.3), (6.4, 1.1, 6.6, 1.3)], bays=2.8)
    b = windows([(4.1, .9, 3.3, 4.6, 1)], WHITE) + [arch(5.0, 6.8, 2.75, 4.7, "#6d2c2c"), slab(5.88, 5.92, -.05, 0, 2.8, 4.7, "#3f1c1c"), arch(3.3, 5.1, .05, 2.05, "#3f3030"), slab(2.9, 7.5, -.16, 0, 2.5, 2.68, "#e0deda"), slab(.4, 2.6, 1.65, 1.75, .05, 2.05, "#3f3a3a"), slab(0, 2.88, 1.35, 1.75, 2.45, 2.6, "#a5a29c")]
    L = ((7.5, 12.0), (0, 12.0))
    b += window_on(L, 7.5 - 5.2, 1.6, 3.7, 4.9, WHITE) + lane((.21, -6.4), (11.2, -6.4), "pales", "#6d2f2e", "#c8c2b8", ("#a59c90", .15), 1.35, 2.9) + [slab(2.2, 8.4, 15.0, 19.0, 2.3, 2.45, "#8a7a6c"), slab(2.4, 8.2, 18.8, 18.95, 0, 2.3, "#8a7c70", pattern="timber_upright")] + lane((9.0, 23.6), (.2, 23.6), "pales", "#4a2c26", None, ("#8a8078", .1), 1.6, 2.6) + clump(9.8, 14.4, 3.2, 1.8, "#6d8c44", "#7a9a4c")
    half("439610244", "Połowa bliźniaka z białych bloczków z bordowymi drzwiami w łuku, ul. Rajgrodzka", "the right half of the same pair in bare white blocks: the narrow gabled bay at the party wall, then a long slope of wine-red sheet over a wine-red double door under a round arch, that opens on a bare slab; a garage and a round-headed gate below; to Wiśniowa a brown corrugated roof and an old lean-to.",
         [22.9633237, 53.8483553], False, 7.5, block, wine, "#6d5a4c", WHITE, b, pattern="brick", chimneys=[(1.6, 6.2, 11.8), (4.4, 5.8, 11.0)], outer=[(4.6, .9, 3.4, 1.3), (6.4, 1.1, 6.6, 1.3)], bays=2.95)


def pavilion(t0, t1, d0, d1, eave, top, color):
    """A pointed roof over a square: four slopes."""
    m, n = (t0 + t1) / 2, (d0 + d1) / 2
    loft = lambda axis, rect, a, b, y0, y1: dict(shape="loft", axis=axis, rect_m=rect, from_m=eave, to_m=top + .1, ends_m=[[*a, y0, y0 + .1], [*b, y1, y1 + .1]], color=color, top=color)  # noqa: E731
    p, q = (m - .02, m + .02), (n - .02, n + .02)
    return [loft("d", [t0, t1, d0, n], (t0, t1), p, eave, top), loft("d", [t0, t1, n, d1], p, (t0, t1), top, eave), loft("t", [t0, m, d0, d1], (d0, d1), q, eave, top), loft("t", [m, t1, d0, d1], q, (d0, d1), top, eave)]


def wisniowa_sheds(street):
    """Small buildings right on the pavement of Wiśniowa, and the wing behind the chestnut half."""
    wi = street("ulica Wiśniowa")
    # the wing of white blocks
    choc, blk = "#4a3a34", "#dcdad4"
    b = [wedge(0, 5.9, 0, 7.3, 3.9, 4.55, 4.55, blk), pitch(-.25, 4.5, 6.2, 5.1, -.35, 7.3, "#4a4644", .14), body([(0, 4.3), (5.9, 4.3), (5.9, 5.05), (0, 4.5)], 0, 7.25, blk, pattern="brick")] + windows([(1.0, 1.0, 1.6, 2.5, 2)], choc) + [slab(3.0, 5.2, -.05, 0, .1, 2.2, "#2f2c2a")]
    b += leaves(3.2, 6.1, .6, 4.6, -.3) + clump(1.6, -3.4, 5.0, 5.4, "#4f6f30", "#5f8038") + clump(5.4, -5.4, 3.4, 3.8, "#5a7a34", "#6d8c3c") + lane((-2.0, -7.6), (6.2, -7.6), "lattice", "#7a3a34", "#cfc4b0", None, 1.6, 4.1)
    wi("439610047", "Skrzydło z białych bloczków za kasztanowym domem, ul. Wiśniowa", "a two-storey wing behind the chestnut half of a pair, reaching towards Wiśniowa: white blocks left bare on the side, a shallow dark roof falling one way, walnut trees and creepers over almost all of its front, so that its openings are partly guessed.",
       [22.9586166, 53.8505480], 5.9, 7.3, colors(blk, "#4a4644", choc, "#b5b2ac"), 4.35, [flat([.1, 5.8, .1, 7.2], "#4a4644", 4.4)], b, party=False, outer=(), walls="brick", seen="the right side and glimpses of the front", over=.05)
    # 111
    umber, sheetg = "#3f2926", "#aab2b8"
    b = [body([(0, 3.0), (4.7, 3.0), (4.7, 3.55), (0, 3.95)], 0, 9.3, umber, pattern="timber_upright"), pitch(-.15, 4.0, 5.5, 3.42, -.5, 9.6, "#5a4a44", .12)] + [q for a in (.75, 2.22) for q in (slab(a, a + 1.42, -.05, 0, .15, 3.0, sheetg, pattern="timber_upright"), slab(a, a + 1.42, -.065, -.05, 1.5, 1.56, "#8f989e"))] + [slab(2.16, 2.23, -.06, 0, .15, 3.0, "#2c1e1c")]
    b += lane((-.4, -1.5), (6.6, -1.5), "boards", "#4a332c", None, None, 1.45, 2.4) + [slab(-3.4, -.1, .2, 6.0, 3.6, 3.75, "#a5a8aa"), *posts((-3.3, -.35), .3, 3.6, "#6d3a30", .16), *posts((-3.3, -.35), 5.8, 3.6, "#6d3a30", .16)] + pavilion(7.4, 11.8, .4, 4.8, 2.1, 3.4, "#6d6258") + posts((7.6, 11.5), .6, 2.1, umber, .16) + posts((7.6, 11.5), 4.4, 2.1, umber, .16) + [slab(7.6, 11.6, 4.4, 4.5, 0, 1.6, umber, pattern="timber_upright")]
    wi("439609995", "Drewniana szopa z blaszanymi wrotami, ul. Wiśniowa 111", "a tall shed of upright planks stained almost black under a roof that falls one way, with two gates of grey corrugated sheet that fill its front; an open shelter leans on it at the left, a garden pavilion with a pointed roof stands at the right; a fence of dark boards.",
       [22.9551619, 53.8517620], 4.7, 9.3, colors(umber, "#5a4a44", sheetg, umber), 3.4, [flat([.1, 4.6, .1, 9.2], "#5a4a44", 3.42)], b, party=False, outer=(), walls="timber_upright", over=.05)
    # 113
    ox = "#7a3a30"
    b = [body([(0, 2.0), (3.8, 2.0), (3.8, 2.15), (0, 2.85)], 0, 11.4, ox, pattern="timber_upright"), pitch(-.15, 2.9, 4.2, 2.1, -.35, 11.6, "#b0aca6", .1), body([(-2.9, 0), (-.05, 0), (-.05, 2.85), (-2.9, 2.35)], .5, 9.0, ox, pattern="timber_upright"), pitch(-3.2, 2.35, -.05, 2.9, .2, 9.2, "#b0aca6", .1)] + [slab(.0, 3.8, -.03, 0, 1.85, 1.93, "#5a2822"), slab(1.0, 1.04, -.03, 0, .05, 1.85, "#4a201c"), slab(3.0, 3.04, -.03, 0, .05, 1.85, "#4a201c")]
    b += lane((-9.0, -.2), (-.1, -.2), "slats", "#3a4048", "#4a4a4e", ("#4a4a4e", .35), 1.5, 2.9, "#5f6064", wide=.75) + thujas(4.6, 6.4, 1.0, 7.6, 1, ("#7a9a3c",), 3.0)
    wi("439609931", "Dwie czerwonobrązowe szopy pod wspólnym daszkiem, ul. Wiśniowa 113", "two garages of upright planks painted oxide red that meet under one low roof falling both ways, the left one, which the map does not have, a step behind the other; beside them a new fence of graphite slats between piers of dark split stone, on the other side a tall golden thuja.",
       [22.9548596, 53.8518757], 3.8, 11.4, colors(ox, "#b0aca6", ox, ox), 2.1, [flat([.1, 3.7, .1, 11.3], "#b0aca6", 2.12)], b, party=False, outer=(), walls="timber_upright", over=.05)
    # 117
    mint, green = "#cdd8cf", "#6d8a74"
    b = [slab(1.4, 7.7, -.03, 0, 0, .5, "#4a5a48")] + [q for t, y in ((5.6, 1.45), (6.1, 1.85), (6.6, 1.45)) for q in (slab(t - .1, t + .1, -.03, 0, y, y + .2, "#5a4038"),)] + [sheet(1.0, 8.0, -.45, 2.9, 3.05, 4.2, green, over=0, thick=.1), sheet(1.0, 8.0, 2.9, 5.2, 4.2, 3.4, green, over=0, thick=.1), sheet(3.8, 8.0, 5.2, 10.1, 3.4, 3.2, green, over=0, thick=.1), wedge(1.4, 7.7, .0, 2.9, 2.9, 3.15, 4.15, mint), wedge(1.4, 7.7, 2.9, 4.9, 2.9, 4.15, 3.45, mint)] + [slab(1.0 + .5 * k, 1.04 + .5 * k, -.42, -.36, 3.1, 3.24, "#5a7462") for k in range(15)]
    b += clump(9.4, .6, 3.6, 3.4, "#7aa048", "#8ab054") + tree(-1.6, 2.4, 4.6, 1.4, 9.0, ("#3f5a3c", "#4a6644", "#385034")) + [on(((-5.0, -.2), (1.2, -.2)), 0, 6.1, .15, 1.6, "#a59c80", out=.02), *[on(((-5.0, -.2), (1.2, -.2)), 1.5 * k, 1.5 * k + .08, .05, 1.65, "#3f6a50", out=.05, near=-.03) for k in range(5)], on(((-5.0, -.2), (1.2, -.2)), 0, 6.1, 1.6, 1.68, "#3f6a50", out=.05, near=-.03)]
    wi("439610450", "Miętowy garaż z trzema małymi okienkami, ul. Wiśniowa 117", "a garage with its blind side to the pavement: pale mint render on a dark green foot, three little square vents set like dots of a die, a roof of green standing-seam sheet; a green iron gate with cloudy panes beside it.",
       [22.9546095, 53.8519489], 7.7, 9.9, colors(mint, green, "#5a4038", "#4a5a48"), 3.0, [flat([1.5, 7.6, .2, 9.7], green, 3.02)], b, party=False, low=[(-1, 1.38, -1, .75, .05), (-1, 1.42, .7, 3.35, 2.2)], outer=[(7.0, 2.4, .1, 2.2, "#3f5a48")], over=.05)


def push(blocks, d):
    """The same blocks d metres further into the plot."""
    out = []
    for b in blocks:
        t0, t1, d0, d1 = b["rect_m"]
        c = dict(b, rect_m=[t0, t1, round(d0 + d, 3), round(d1 + d, 3)])
        if "line_m" in b:
            c["line_m"] = [[t, round(v + d, 3)] for t, v in b["line_m"]]
        if b.get("shape") == "loft" and b["axis"] == "t":
            c["ends_m"] = [[round(q[0] + d, 3), round(q[1] + d, 3), *q[2:]] for q in b["ends_m"]]
        out.append(c)
    return out


def row_house(put, way, no, name, what, anchor, W, D, mirror, wall, roof, frame, garden=(), *, hw=5.6, gd=1.2, ridge=10.4, front=8.0, upper=None, foot=("plain", "#8a8078"), niche=None, door="#4a322c", light=True, skirt=None, surround=None, garage="gable", groof=None, gate_="#4a3a34", gwall=None,
              side_=None, spots=((5.4, .55, 8.6, .6), (7.8, .55, 8.4, .6), (4.8, .6, 6.6, .7)), pipe="#4a3630", first=(1.35, 3.5), second=(1.3, 3.2), low_window=1.35, low_frame=None, canopy=None, chimney=True, chimney_color="#8a5a4a", wide=1.25, sill=3.75, low=(1.15, 2.3), back=0.0, seen="the front and the free gable"):
    """A house of the Konwaliowa terraces, written from its party wall: two windows over two, a second floor that stands in the roof behind a
    skirt of sheet, the entrance in a niche at the outer end and beyond it half of the garage range shared with the next pair. `foot` is the
    finish of the ground floor, `garage` one of "gable", "flat" or "upper" (with a room over it), `canopy` a sheet roof before the door,
    `back` how far the house front stands behind the line of the mapped one."""
    D, gd = D - back, gd - back
    upper, groof, gwall, side_ = upper or wall, groof or roof, gwall or wall, side_ or wall
    y0, yr, y1, k = 5.8, ridge, 8.05, (ridge - front) / 6.9
    b = saddle(0, hw, 0, 7.4, D, y0, yr, y1, 5.6, side_, roof, .5, (0, .3))
    b += [wedge(.0, round(hw - .6, 3), .4, 7.2, 5.9, front, yr - .02, upper), dict(shape="loft", axis="d", rect_m=[0, round(hw - .32, 3), -.05, 7.4], from_m=round(front - .45 * k, 3), to_m=round(yr + .2, 3), ends_m=[[0, round(hw - .32, 3), round(v, 3), round(v + .16, 3)] for v in (front - .45 * k, yr + .02)], color=roof, top=roof)]
    s = (yr - y0) / 7.4
    if skirt:
        b.append(sheet(0, round(hw + .28, 3), -.52, .42, round(y0 - .52 * s + .15, 3), round(y0 + .42 * s + .15, 3), skirt, over=0, thick=.035))
    p = -.12
    b.append(slab(0, hw - .01, p, .25, 2.62, 5.62, wall))                       # the upper wall stands a hand's breadth over the ground floor
    if surround:
        b += [slab(t - wide / 2 - .16, t + wide / 2 + .16, p - .03, p, sill - .14, sill + 1.4, surround) for t in first] + [slab(t - wide / 2 - .16, t + wide / 2 + .16, .37, .4, front - 1.72, front - .5, surround) for t in second]
    q = .03 if surround else 0
    b += windows([(t, wide, sill, sill + 1.25, 2 if light else 1) for t in first], frame, p - q) + windows([(t, wide, front - 1.55, front - .65, 2 if light else 1) for t in second], frame, .4 - q)
    b += [slab(t - wide / 2 - .1, t + wide / 2 + .1, p - .14, p, sill - .12, sill - .06, pipe) for t in first]
    kind, tone, *stones = foot
    e = hw - .02
    if kind == "stone":
        b += rubble(((0, -.06), (e, -.06)), .02, 3.55, 0, 2.6, tone, stones[0], size=.42, out=.02) + rubble(((0, -.06), (e, -.06)), e - .4, e, 0, 2.6, tone, stones[0], size=.42, out=.02)
    else:
        b += [slab(a, z, -.09, 0, 0, 2.62, tone, **({} if kind == "plain" else {"pattern": kind})) for a, z in ((.0, 3.6), (e - .38, e))]
    b += [slab(3.6, e - .38, -.02, 0, .1, 2.62, niche or wall), slab(3.85, 4.75, -.07, -.02, .12, 2.3, door), slab(3.63, e - .03, -.9, 0, 0, .12, "#a59a8e")]
    b += windows([(low_window, 1.3, *low, 2 if light else 1)], low_frame or frame, -.1)
    b += [slab(hw - .12, hw - .02, p - .1, p, .1, 5.55, pipe), slab(hw - .7, hw - .6, .28, .4, 6.1, front, pipe)]
    if canopy:
        c, post = canopy[0], canopy[1]
        b.append(sheet(3.4, round(hw + .1, 3), -1.5, p, 2.55, 2.85, c, over=0, thick=.09))
        if post:
            b += posts((3.5, hw), -1.42, 2.6, post, .1)
    g0, g1 = hw - .03, W
    if garage == "gable":
        b += saddle(g0, g1, gd, 5.5, D - .4, 2.85, 5.2, 2.75, 2.55, gwall, groof, .5, (0, 0))
    elif garage == "flat":
        b += [slab(g0, g1, gd - .45, D - .6, 2.6, 2.82, groof)]
    else:
        b += [slab(g0, g1, gd + .7, 5.6, 2.55, 4.5, gwall), sheet(g0, g1, gd - .55, gd + .7, 2.75, 3.45, groof, over=0), *saddle(g0, g1, gd + .7, 5.6, D - .6, 4.45, 5.95, 3.4, 2.55, gwall, groof, .35, (0, 0))]
        b += windows([((g0 + g1) / 2, min(1.7, g1 - g0 - .7), 3.62, 4.25, 3)], frame, gd + .7)
    b += [slab((g0 + g1) / 2 - 1.08, (g0 + g1) / 2 + 1.08, gd - .13, gd, .03, 2.25, gate_, pattern="timber_upright")]
    b = push(b + free_side(hw, D, spots, frame), back)
    D, gd = D + back, gd + back
    put(way, name, what, anchor, W, D, colors(side_, roof, frame, "#8f8a84", chimney=chimney_color), 5.7, [flat([.1, hw - .1, .3, D - .3], roof, 5.75)], b + list(garden), mirror=mirror, low=[(hw, W + 2, -1, gd, .05), (hw, W + 2, gd, D + 2, 2.55)],
        chimneys=[(1.0, 7.0 + back, ridge + .9)] if chimney else [], outer=(), rear=[(1.5, 1.4, 3.6, 1.35), (4.0, 1.4, 3.6, 1.35), (1.5, 1.2, 6.2, 1.2), (4.0, 1.2, 6.2, 1.2), (2.4, 1.8, .6, 1.8)], seen=seen, over=.05)


ROW = "a house of the terrace design of Konwaliowa (two windows over two, a second floor standing in the roof behind a skirt of sheet, the entrance at the outer end, garages between the pairs): "


def konwaliowa_odd(street):
    """The eastern side of the street and the short range at its northern bend."""
    ko, autumn, june = street("ulica Konwaliowa"), street("ulica Konwaliowa", "2023-10"), street("ulica Konwaliowa", "2019-06")
    choc, dusk, burg, black = "#5a3a2e", "#3a2c2c", "#6a3f3a", "#2a282a"
    mirror, plain = True, False
    fence = lambda a, z, piers, iron=burg, wall_=None, d=-4.4, **k: lane((a, d), (z, d), "iron", iron, piers, wall_ or ("#a59a90", .2), k.pop("high", 1.45), k.pop("gap", 2.4), k.pop("cap", "#a5503c"), **k)  # noqa: E731
    stone = ("#a5937c", "#8f806c", "#b5a48c", "#7d7264")
    b = pots(3.0, 5.4, -.9, 0, 3, "#c83c34", "#5a8a40") + lift(fence(.2, 5.4, "#8a4a38", "#5a3a34"), 0) + [slab(1.0 + .9 * j, 1.9 + .9 * j, -2.6, -1.6, 0, .7 + .15 * (j % 2), "#5f8038", shape="bush", top="#d07a34") for j in range(4)]
    b += lane((5.4, -4.4), (5.6, -.3), "iron", "#5a3a34", None, None, 1.2, 2.0)
    row_house(ko, "440050078", "1", "Szarobeżowy dom z rabatą aksamitek, ul. Konwaliowa 1", ROW + "pale grey-beige render on a plum-brown ground floor, white windows, a little brown roof over the dark red door, over the garage a low room with brown windows; marigolds behind iron on a brick wall.",
              [22.9814270, 53.8320123], 7.6, 12.2, plain, "#cbc8ba", "#5f4440", WHITE, b, hw=5.4, gd=.1, foot=("plain", "#4f4044"), niche="#4f4044", door="#4a2622", garage="upper", gate_="#4a3834", canopy=("#5a3f3a", None), chimney_color="#5a4a48", seen="the front")
    b = [slab(3.7, 8.8, -3.4, -.4, 0, .06, "#b5aca2")]
    row_house(ko, "440050102", "3", "Kremowoszary dom na białym parterze, ul. Konwaliowa 3", ROW + "smooth cream-grey render, the ground floor and its side white over a dark skirting, chocolate windows, a dark blind on the ground floor, a swept forecourt; the spruce at the party wall stands with the next house.",
              [22.9813229, 53.8320563], 9.1, 12.0, mirror, "#d6d2c4", "#5f4440", choc, b, hw=5.6, gd=1.5, ridge=11.1, front=8.2, foot=("plain", "#e0ddd4"), niche="#e6e4dc", door="#5a3a34", garage="upper", gate_="#5a3a34", chimney_color="#c8c4ba", light=False)
    b = clump(.6, -1.8, 2.6, 1.7, "#4f6f38", "#5f7f40") + clump(2.4, -2.0, 2.0, 1.3, "#7a8c44", "#5f7f40") + thujas(3.5, 3.6, -.7, 1.2, 1, ("#3f6034",), .6) + spruce(-1.6, -3.0, 4.6, 10.6, "#55755c") + [slab(0, 5.5, -.12, -.09, 0, .22, "#4a302a")]
    row_house(ko, "440050167", "5", "Kremowy dom z miodowymi drzwiami, ul. Konwaliowa 5", ROW + "cream render down to a brown skirting, dark brown windows without bars, a honey-brown door in an open niche, a long garage roof of brown corrugated sheet; clipped bushes on pebbles.",
              [22.9812029, 53.8320898], 8.4, 13.1, plain, "#dcd6c6", "#5a4440", choc, b, hw=5.6, gd=2.0, ridge=11.1, front=8.4, foot=("plain", "#dcd6c6"), niche="#e6dfcc", door="#9a6238", groof="#6a4e46", gate_="#6d3f30", light=False, chimney_color="#d5d0c4", spots=((6.2, .5, 7.4, .8),))
    b = spruce(1.0, -2.0, 4.4, 10.6, "#6a8790") + lane((.24, -4.4), (3.6, -4.4), "iron", burg, "#d8d2c6", ("#a59a90", .3), 1.5, 1.9, "#8a857c") + lane((3.6, -4.4), (8.6, -4.4), "mesh", burg, "#d8d2c6", None, 1.55, 5.0, "#8a857c") + [on(((3.8, -4.4), (8.4, -4.4)), .16 * k, .16 * k + .03, .1, 1.5, burg, out=.01, near=-.01) for k in range(28)]
    b += [slab(t, t + w_, -.15, -.12, 3.7, 5.05, "#7a5246", pattern="brick") for t, w_ in ((.0, .7), (2.0, .85), (4.15, 1.4))] + [slab(t, t + w_, .37, .4, 6.4, 7.4, "#7a5246", pattern="brick") for t, w_ in ((.0, .65), (1.95, .6), (3.85, 1.1))]
    row_house(ko, "440050055", "7", "Dom z pasami brązowej cegły między oknami, ul. Konwaliowa 7", ROW + "cream render with fields of brown brick between the windows, a brown ground floor, dark windows, a brown corrugated garage roof; a silver spruce covers half of the front; wine-brown iron gates between white piers.",
              [22.9810717, 53.8321024], 8.4, 12.6, mirror, "#cfc8b8", "#5f4a48", choc, b, hw=5.5, gd=.4, foot=("brick", "#7a5246"), niche="#d5cec0", door="#4a302a", groof="#6a4e46", gate_="#4a3a38", light=False, chimney_color="#c8c2b4")
    b = spruce(.6, -2.2, 4.6, 11.6, "#6a8790") + [slab(t, t + w_, -.15, -.12, 3.7, 5.05, "#6f4a42", pattern="brick") for t, w_ in ((.0, .7), (2.0, .85), (4.15, 1.4))] + [slab(t, t + w_, .37, .4, 6.4, 7.4, "#6f4a42", pattern="brick") for t, w_ in ((.0, .65), (1.95, .6), (3.85, 1.1))]
    b += fence(.24, 9.6, "#b5503a", black, None, -4.6) + lane((9.6, -4.6), (12.4, 2.4), "iron", black, "#b5503a", ("#b5503a", .3), 1.45, 3.6, "#a5503c") + clump(11.0, .2, 2.4, 2.2, "#6d9040", "#7aa04a") + spruce(12.4, 6.0, 3.6, 7.6, "#4f6f58")
    row_house(ko, "440050194", "9", "Dom w brązowej cegle przy zakręcie, ul. Konwaliowa 9", ROW + "bands of brown brick between the windows over a pale rendered strip, a glazed brown door, a garage whose tall roof holds a long window with small panes; a big silver spruce, orange brick piers with bent black iron round the corner.",
              [22.9809471, 53.8321368], 9.7, 12.6, plain, "#cbc4b4", "#6a5450", choc, b, hw=5.6, gd=1.2, foot=("brick", "#6f4a42"), niche="#d0c9ba", door="#5f3a2c", garage="upper", gate_="#6d4836", chimney_color="#6a7a80", seen="the front past a spruce and the right side")
    # the long range
    b = clump(3.0, -1.6, 2.2, 1.8, "#4f6f34", "#5f8040") + thujas(.6, 2.8, -1.7, 2.6, 3, ("#4a6a34", "#547438"), .9) + fence(.24, 6.2, "#7a4a3a", "#6a4a42", None) + [slab(6.0, 8.8, -.9, .2, 2.6, 2.75, "#5a4a48"), slab(8.55, 8.8, -.9, .2, 0, 2.6, "#c8cdd0")]
    row_house(autumn, "440049938", "11", "Jasnoszary dom z niebieskim dachem garażu, ul. Konwaliowa 11", ROW + "pale grey render, brown windows and a wine-brown skirt of sheet, at the free end a broad garage under a bright blue roof; thujas and brown bent iron before it.",
              [22.9807338, 53.8319027], 8.8, 13.8, mirror, "#cfcdc8", "#5f3f3c", choc, b, hw=5.85, gd=.2, foot=("plain", "#c5c2bb"), door="#5a3a30", groof="#4a6a98", gate_="#4a3a38", canopy=("#5a4440", None), light=False, chimney=False)
    b = fence(.24, 5.4, "#7a4a3a", "#6a4a42", None) + fence(5.4, 8.0, "#7a4a3a", "#6a4a42", None) + [slab(0, 8.2, -4.2, 0, 0, .05, "#a58f88")]
    row_house(autumn, "440049992", "13", "Zielony dom, ul. Konwaliowa 13", ROW + "sage-green render down to the ground, brown windows, a brown door in a darker niche, a long brown garage roof; brown bent iron before a paved forecourt.",
              [22.9806841, 53.8318334], 8.3, 13.6, plain, "#8fb79c", "#5f3f3c", choc, b, hw=5.6, gd=.8, foot=("plain", "#8fb79c"), niche="#6d9480", groof="#6f5a54", gate_="#54464a", side_="#d3dccf", light=False, chimney_color="#9a4a3a")
    white_piers = dict(cap="#b5503a")
    b = spruce(1.2, -2.0, 4.4, 12.6, "#7893a0") + clump(3.0, -1.2, 1.9, 1.9, "#c89a34", "#d8b04a") + clump(5.6, -1.4, 2.6, 1.9, "#7a8c40", "#8a9a48") + lane((.24, -4.4), (8.1, -4.4), "iron", "#6d3f38", "#e4e0d8", ("#b5503a", .2), 1.45, 2.2, "#b5503a")
    b += [body([(3.5, 2.55), (5.7, 2.55), (4.6, 3.3)], -1.3, 0, "#7a4a40"), pitch(3.3, 2.5, 4.6, 3.35, -1.45, 0, "#5a3a38", .08), pitch(4.6, 3.35, 5.9, 2.5, -1.45, 0, "#5a3a38", .08)]
    row_house(autumn, "440050091", "15", "Kremowy dom z żółtym bokiem i srebrnym świerkiem, ul. Konwaliowa 15", ROW + "cream render, the free gable and the garage bright yellow, a ground floor of dark purple-brown brick, a small gabled canopy over the door; a tall silver spruce, bent iron between white piers with red caps. The plate over the door is left out.",
              [22.9806265, 53.8317660], 8.5, 13.9, mirror, "#e0d5b8", "#5f4440", "#a06a34", b, hw=5.55, gd=1.1, foot=("brick", "#5f4a50"), niche="#6a5458", door="#3f2c2c", gwall="#dcae58", side_="#dcae58", groof="#6f5a54", gate_="#6a5a4a", light=False, chimney=False)
    b = tree(2.6, -1.8, 3.0, .8, 4.4, ("#8a9a44", "#7a8c40", "#a5a850")) + lane((.24, -4.4), (8.1, -4.4), "iron", "#6d3f38", "#e4e0d8", ("#b5503a", .2), 1.45, 2.2, "#b5503a")
    row_house(autumn, "440050110", "17", "Różowy dom z pokoikiem nad garażem, ul. Konwaliowa 17", ROW + "rose-pink render, white windows, a ground floor of dark purple-brown brick, over the garage a low room with a long window between two little roofs; a shrub in autumn colours, bent iron between white piers. The side was seen in June 2019.",
              [22.9805614, 53.8317008], 8.3, 14.7, plain, "#dcbfc0", "#5f4440", choc, b, hw=5.55, gd=.1, back=.9, foot=("brick", "#5f4a50"), niche="#6a5458", garage="upper", gate_="#3f3634", light=False, chimney_color="#a59a90")
    b = [slab(.2, 5.0, -4.2, -.3, 0, .06, "#a5a09a")]
    row_house(june, "440050000", "19", "Lawendowy dom z białymi obwódkami okien, ul. Konwaliowa 19", ROW + "lavender-grey render, dark brown windows in broad white surrounds, a taupe ground floor, wine-brown sheet on the skirt and the garage, gravel before it.",
              [22.9804909, 53.8316380], 8.2, 13.3, mirror, "#afaebc", "#674845", dusk, b, hw=5.2, gd=1.3, foot=("plain", "#948a80"), niche="#857c74", door="#5f4436", surround="#e4e2de", garage="gable", gate_="#3f302c", side_="#c5c4cc", first=(1.6, 3.4), second=(1.55, 3.2), low_window=1.6, chimney=False)
    b = thujas(.3, .4, -1.2, 2.0, 1, ("#4a7038",), .9) + thujas(3.3, 3.4, -.8, 1.2, 1, ("#4a7038",), .6) + [slab(0, 8.3, -4.2, -.2, 0, .05, "#a5786c"), slab(5.9, 6.2, .3, 1.0, 0, 2.6, "#8f4a3e", pattern="brick")]
    row_house(june, "440050123", "21", "Maślany dom na parterze z cegły, ul. Konwaliowa 21", ROW + "butter-yellow render, white windows in white surrounds, a ground floor and garage piers of red-brown brick, plank gates, a white blind gable.",
              [22.9804392, 53.8315699], 8.4, 13.3, plain, "#e0d4a4", "#674845", WHITE, b, hw=5.6, gd=1.0, foot=("brick", "#8f4a3e"), niche="#8f4a3e", door="#5a3a2c", surround="#ebe8e0", garage="flat", groof="#6d4a44", gate_="#75503a", side_="#e8e7e2", gwall="#8f4a3e", first=(1.4, 3.5), chimney=False)
    b = [dict(slab(3.5 + .06 * k, 5.5 - .06 * k, -2.6 + .06 * k, -.9 - .06 * k, a, z, "#5a8a2c"), shape="bush", top="#6d9c34") for k, (a, z) in enumerate(((0, 2.0), (1.5, 3.4), (2.9, 4.4)))] + clump(3.0, -1.4, .9, 1.5, "#5a8a40", "#c8405a") + tree(1.9, -2.2, .9, .6, 2.0, ("#7a9a48", "#8aaa50", "#6d8c40"), "#8a6a50") + lane((-.2, -4.4), (5.2, -4.4), "pales", "#5f4034", None, None, .95, 2.6)
    row_house(ko, "440050074", "23", "Niebieskoszary dom na ceglanym parterze, ul. Konwaliowa 23", ROW + "blue-grey render under a skirt of terracotta sheet, dark brown windows, a bright brick-red ground floor with white joints; a yew clipped into three cushions, roses, low brown pales; open garages with brick piers.",
              [22.9803793, 53.8315012], 8.7, 13.7, mirror, "#aab0bc", "#a55f4e", dusk, b, hw=5.55, gd=1.5, foot=("brick", "#a84e40"), niche="#a84e40", door="#5a3a30", garage="flat", groof="#6d4a44", gate_="#6d4432", gwall="#9a4a3e", side_="#e6e6e4", chimney=False)
    b = clump(1.2, -2.0, 3.8, 1.0, "#5f7f58", "#6d8c60") + thujas(.2, .3, -2.6, 2.4, 1, ("#5a8a34",), 1.2) + lane((-.2, -4.4), (5.0, -4.4), "pales", "#a5a4a0", None, None, .95, 2.6) + [slab(3.5, 3.7, -3.6, -.3, 0, 1.1, "#8a8c8a")]
    row_house(ko, "440050217", "25", "Niebieskoszary dom z łupkowym parterem, ul. Konwaliowa 25", ROW + "the same blue-grey, the ground floor in plates of green-grey slate, dark windows without bars, a red-brown door under a canopy on posts, a long red-brown garage roof with a white gate; junipers behind pale grey pales.",
              [22.9803294, 53.8314306], 8.3, 13.7, plain, "#aab0bc", "#a55f4e", "#5a4034", b, hw=5.6, gd=.8, foot=("stone", "#8a8c88", ("#76807e", "#858a84", "#6d7674", "#948f80")), niche="#8f9492", door="#8f3c30", groof="#834440", gate_="#dddcd8", side_="#e6e6e4", canopy=("#6d4a44", "#5a4440"), light=False, chimney=False)
    b = clump(2.0, -2.4, 5.4, 1.4, "#5a7f3c", "#6d9048") + [slab(.03, 5.4, -.4, 0, 0, .1, "#a59a90")]
    row_house(ko, "440050043", "27", "Miodowobrązowy dom na parterze z cegły, ul. Konwaliowa 27", ROW + "ochre-brown render, white windows, a ground floor of dark red brick, a chestnut door in a brick niche, a red-brown skirt and garage roof; a wide spreading juniper.",
              [22.9802705, 53.8313644], 8.8, 13.7, mirror, "#c29e60", "#7a4642", WHITE, b, hw=5.6, gd=1.5, foot=("brick", "#874c40"), niche="#6d3c34", door="#7a3a24", gate_="#4a302c", side_="#c8a468", first=(1.5, 3.6), chimney=False)
    b = clump(1.0, -1.6, 2.4, .9, "#5a7f3c", "#6d9048") + pots(.4, 1.4, -2.4, .1, 2, "#e8e6dc", "#8aa858") + pots(2.8, 3.4, -1.0, .7, 1, "#c03a5a", "#5a8a40") + pots(5.4, 6.2, -1.0, .8, 1, "#c03a6a", "#5a8a40") + rubble(((0, -.12), (30, -.12)), 5.05, 5.55, 2.7, 5.6, "#a59a88", stone, size=.4, out=.03) + [slab(0, 5.0, -.15, -.12, 5.2, 5.45, "#8a8478"), slab(0, 4.9, .37, .4, 7.75, 7.95, "#8a8478"), slab(4.1, 4.5, -.08, -.07, .9, 2.0, "#8a9294")]
    row_house(ko, "440050031", "29", "Jasny dom z kamiennymi pasami, ul. Konwaliowa 29", ROW + "pale grey-cream render with a corner strip and bands of cut stone, a stone ground floor, a white door with an arched pane between flower pots under a canopy, corrugated zinc over the skirt and the garage, a white gate.",
              [22.9802190, 53.8312948], 8.1, 13.7, plain, "#d6d3ca", "#5f4440", WHITE, b, hw=5.6, gd=.8, foot=("stone", "#a59a88", stone), niche="#b5aa98", door="#ecebe6", skirt="#b5babd", groof="#a5adb2", gate_="#e2e2e0", side_="#e9e8e4", canopy=("#7a4a3c", "#7a4a3c"), light=False, spots=((5.4, .5, 7.2, .8), (6.6, .5, 8.4, .6)), chimney_color="#b04a38")
    b = pots(.2, 2.6, -.4, .2, 3, "#d05a7a", "#5a8a40") + clump(-.2, -.5, .9, 1.9, "#4f7f34", "#5a8a3c") + pots(3.6, 5.1, -.3, 1.9, 2, "#c84a3c", "#6d9a48") + [slab(-.2, 5.0, -4.2, -.8, 0, .08, "#6d9a40"), slab(0, 5.4, -.7, -.5, 0, .3, "#a5a29c")]
    row_house(ko, "440050064", "31", "Morelowy dom na parterze z ciemnej cegły, ul. Konwaliowa 31", ROW + "apricot render, white windows, a ground floor of dark red bricks with pale joints, a dark door in a white niche with hanging baskets, corrugated zinc on the skirt and the garage.",
              [22.9801603, 53.8312287], 8.5, 13.7, mirror, "#cd9462", "#8f989c", WHITE, b, hw=5.5, gd=.6, foot=("brick", "#7a3c34"), niche="#ece9e2", door="#3f2c2a", skirt="#b5babd", groof="#a5adb2", gate_="#503a34", side_="#c98f5c", first=(1.5, 3.4), chimney_color="#5a4a48", spots=((3.6, .5, 6.6, .7), (6.0, .5, 7.4, .6)))
    b = pots(.0, 3.4, -.6, .0, 6, "#d08a3a", "#c85a4a") + [slab(-.2, 5.0, -4.2, -.8, 0, .08, "#6d9a40"), slab(5.0, 5.5, -.6, 0, 0, 2.62, "#8f4c3c", pattern="brick")]
    row_house(ko, "440050048", "33", "Morelowy dom z białymi drzwiami, ul. Konwaliowa 33", ROW + "the same apricot render over red-brown brick, white windows, a white door in a white niche behind a brick pier, a white blind gable, a high brown corrugated roof over the garage; a strip of flowers.",
              [22.9801099, 53.8311585], 8.4, 13.7, plain, "#cd9462", "#6f8078", WHITE, b, hw=5.5, gd=2.0, foot=("brick", "#8f4c3c"), niche="#e6e4de", door="#ecebe6", skirt="#b5babd", groof="#6d4a3e", gate_="#8a4a34", side_="#eae9e6", first=(1.5, 3.4), chimney=False, spots=((4.6, .5, 6.9, .7), (6.2, .5, 8.4, .6), (4.8, .5, 8.0, .5)))
    b = clump(2.4, -1.2, 1.2, 1.8, "#7a9a3c", "#b5702f") + clump(.2, -1.2, 1.6, 1.7, "#5a8a40", "#6d9a48") + pots(.6, 3.2, -1.8, 0, 5, "#d05a7a", "#d8a03a") + clump(3.4, -2.4, 1.6, .7, "#a5b09a", "#8fa08a") + dish(4.3, -.3, 4.6, .2, color="#f0f0ec")
    row_house(ko, "440050220", "35", "Wrzosowoszary dom z rabatą kwiatów, ul. Konwaliowa 35", ROW + "mauve-grey render, white windows, a ground floor of dark logs, a skirt of pale zinc, a broad brown corrugated garage roof with a skylight; a flower bed before the window.",
              [22.9800811, 53.8310861], 8.4, 13.5, mirror, "#ab9d9c", "#5f4a48", WHITE, b, hw=5.2, gd=.6, ridge=10.2, foot=("timber", "#4a3f3e"), niche="#8a7c7c", door="#5a3430", skirt="#c0c5c8", groof="#6d4a3e", gate_="#5a4844", side_="#b5a09a", first=(1.5, 3.3), chimney_color="#b5b0a8")
    b = clump(1.8, -2.6, 5.4, 1.5, "#4f7a34", "#5f8a3c") + clump(2.2, -1.2, 1.9, 2.4, "#4a6f34", "#5a7f3c") + [slab(-.0, .1, -.17, -.12, 2.7, 5.6, "#6d4438"), slab(4.2, 4.4, -.08, -.07, .6, 2.0, "#d0d0cc")]
    row_house(ko, "440050219", "37", "Szarobeżowy dom na piaskowym parterze, ul. Konwaliowa 37", ROW + "taupe render, white windows, a ground floor of sandstone-brown blocks, a black door with a pale strip, a brown pipe down the seam, zinc on the skirt; junipers spreading over the front garden.",
              [22.9800289, 53.8310172], 8.4, 13.5, plain, "#b0a79a", "#5f4a48", WHITE, b, hw=5.6, gd=1.4, ridge=10.2, foot=("brick", "#a88c70"), niche="#c5bcae", door="#2a2628", skirt="#c0c5c8", groof="#8a959c", gate_="#4f3834", side_="#e2e2df", chimney=False)
    b = hedge(-.2, 5.2, -4.8, 1.2, 0, 1.6, ("#5a8f34", "#679c3a", "#4f8230"))
    row_house(ko, "440050087", "39", "Bladoszary dom za żywopłotem, ul. Konwaliowa 39", ROW + "pale grey-white render, dark brown windows, a skirt of brown-grey sheet, a white ground floor with a dark window, a white garage gate; a clipped hedge along the pavement.",
              [22.9799700, 53.8309493], 8.5, 13.7, mirror, "#d8d8d7", "#6f6a66", choc, b, hw=5.5, gd=1.9, foot=("plain", "#dcdcda"), niche="#e6e6e3", door="#b5b5b2", groof="#59595c", gate_="#dcdcd8", side_="#d5cfc8", light=False, chimney_color="#a04a38")
    b = hedge(-.2, .8, -4.8, 1.2, 0, 1.6, ("#5a8f34", "#679c3a", "#4f8230")) + clump(.2, -1.8, 1.8, 2.4, "#7a9a3c", "#8aaa44")
    row_house(ko, "440050154", "41", "Bladoszary dom z blaszaną połacią, ul. Konwaliowa 41", ROW + "pale blue-grey render, brown windows, a skirt of zinc with a streak of rust, a dark ground floor, a slate-blue garage roof and a brown gate. The ground floor was hidden behind a van and is partly guessed.",
              [22.9799183, 53.8308793], 8.5, 14.0, plain, "#ced0d3", "#59595c", choc, b, hw=5.7, gd=1.9, foot=("plain", "#6d655f"), niche="#d5d5d2", door="#4f3a34", skirt="#bfc4c6", groof="#7d8b92", gate_="#4a3430", side_="#e8e8e6", light=False, chimney=False)
    warm = ("#b08a62", "#9a7450", "#c09a70", "#8a6a4c")
    b = thujas(.6, 2.8, -2.2, 2.6, 2, ("#4f8034", "#457430"), 1.0) + hedge(-.2, 5.4, -4.8, 1.2, 0, 1.5, ("#5a8f34", "#679c3a", "#4f8230")) + pots(3.0, 5.0, -.8, 0, 3, "#d07a8a", "#5a8a40") + clump(-.0, -1.8, 1.6, 1.4, "#a5b070", "#b5bc80")
    row_house(ko, "440050080", "43", "Białoszary dom z miodowym kamieniem, ul. Konwaliowa 43", ROW + "off-white render, brown windows, a ground floor of honey-coloured split stone, weathered zinc on the skirt, a slate garage roof; thujas and pampas grass behind a hedge.",
              [22.9798706, 53.8308101], 8.6, 13.8, mirror, "#dad9d5", "#6a5a54", choc, b, hw=5.7, gd=1.6, ridge=10.9, front=8.25, foot=("stone", "#b09a7c", warm), niche="#b5a48c", door="#4f3a34", skirt="#a8a596", groof="#8a9498", gate_="#8a4f34", side_="#e6e5e2", light=False, chimney_color="#cfccc2")
    b = clump(1.0, -2.2, 2.4, 2.2, "#4f7a34", "#5f8a3c") + clump(3.0, -1.8, 2.0, 1.4, "#5a8a34", "#6d9a40") + hedge(-.2, 2.6, -4.8, 1.2, 0, 1.5, ("#5a8f34", "#4f6f34", "#4f8230")) + [slab(2.7, 3.1, -4.6, -4.2, 0, 1.4, "#a84c38", pattern="brick"), slab(4.6, 5.6, -4.7, -4.1, 0, 1.4, "#a84c38", pattern="brick")] + lane((3.1, -4.4), (4.6, -4.4), "iron", "#3a3a3c", None, None, 1.3, 1.5)
    b += [slab(5.62, 8.97, .8, 1.15, 0, 2.7, "#a84c38", pattern="brick"), slab(6.2, 8.4, .72, .8, .05, 2.2, "#5a3a34", pattern="timber_upright")] + fins(5.65, 8.95, .85, 2.82, 1.15, "boards", "#6d4436") + leaves(7.6, 9.6, 1.6, 4.0, .7) + hedge(9.3, 10.6, -3.8, 4.4, 0, 2.6) + [slab(9.8, 11.8, -4.8, -3.6, 0, 2.1, "#a84c38", pattern="brick"), slab(9.7, 11.9, -4.9, -3.5, 2.1, 2.2, "#8a8a88"), slab(10.2, 11.4, -4.83, -4.8, .1, 2.0, "#6d7275")]
    row_house(ko, "440050192", "45", "Szarobeżowy dom z tarasem nad garażem, ul. Konwaliowa 45", ROW + "grey-beige render, white windows, a ground floor and garage of red brick, the flat garage top a terrace behind brown boards with creepers; a brick locker with a grey door stands on the corner.",
              [22.9798156, 53.8307380], 9.0, 13.8, plain, "#c8c0b6", "#6a5a54", WHITE, b, hw=5.6, gd=1.2, ridge=10.9, front=8.3, foot=("brick", "#a84c38"), niche="#8f4030", door="#5a3a30", skirt="#a8a596", garage="flat", groof="#8a7a70", gate_="#5a3a34", gwall="#a84c38", side_="#e6e5e2", chimney=False)


def konwaliowa_even(street):
    """The western side of the street."""
    ko, autumn = street("ulica Konwaliowa"), street("ulica Konwaliowa", "2023-10")
    choc, night = "#5a3a2e", "#33282a"
    mirror, plain = True, False
    pebble = "#c5bfb4"
    ivory = "#ddd7c6"
    # the brick villa on two outlines
    brick, tile, black = "#b0604c", "#6a4c44", "#28282a"
    b = halfhip(9.6, 10.5, 3.15, 7.25, tile, "right", over=.45, hip=4.2) + [body([(-.6, 3.4), (5.6, 3.4), (4.3, 6.0), (.7, 6.0)], .9, 5.0, brick, pattern="brick"), pitch(-1.1, 3.1, .75, 6.15, .45, 5.2, tile), pitch(4.25, 6.15, 6.1, 3.1, .45, 5.2, tile), body([(.6, 5.95), (4.4, 5.95), (2.5, 7.65)], 2.4, 5.2, tile), dict(shape="loft", axis="d", rect_m=[.2, 4.8, .3, 2.5], from_m=5.95, to_m=7.8, ends_m=[[.2, 4.8, 5.95, 6.1], [2.4, 2.6, 7.65, 7.8]], color=tile, top=tile)]
    F = ((0, .9), (30, .9))
    b += [face(F, [(1.2, 4.3), (3.8, 4.3), (3.8, 5.0), (3.3, 5.6), (1.7, 5.6), (1.2, 5.0)], WHITE, out=.05), slab(2.1, 2.9, .8, .85, 4.4, 5.5, "#4d5a62"), slab(1.35, 2.0, .82, .85, 4.4, 5.0, "#c5cacc"), slab(3.0, 3.65, .82, .85, 4.4, 5.0, "#c5cacc")]
    b += windows([(7.0, 1.5, 1.05, 2.45, 2)], WHITE) + [slab(.8, 4.3, .55, .6, .4, 3.0, "#9a6a5a"), slab(2.1, 3.1, .48, .55, .45, 2.6, "#a07c44"), slab(2.45, 2.75, .45, .48, 1.4, 2.2, "#3a3430"), slab(.6, 4.5, -1.0, .6, 0, .42, "#c5c0b8"), slab(0, 9.6, -.04, 0, 0, .35, "#c0b4a4")]
    b += [slab(9.0, 9.4, 1.0 + 2.6 * k, 1.05 + 2.6 * k, .0, .01, tile) for k in range(0)] + lane((-.2, -4.2), (10.4, -4.2), "iron", black, "#b5563e", ("#b5563e", .25), 1.5, 3.6, "#b5563e", wide=.7) + clump(1.6, -2.6, 1.6, 1.5, "#8a5a4a", "#6d8c44") + clump(6.6, -3.0, 2.2, 1.7, "#c0703c", "#7a9a48")
    autumn("440050164", "Ceglany dom pod łamanym brązowym dachem, ul. Konwaliowa 2", "a low villa of brick-red facing bricks, spread over two outlines, under a broad hipped roof of brown tiles; over the recessed entrance a great dormer of brick with a clipped gable and a six-sided window; brick piers with bent black iron.",
           [22.9802550, 53.8317638], 9.6, 10.5, colors(brick, tile, WHITE, "#c0b4a4", chimney="#c07a64"), 3.1, [flat([.2, 9.4, .4, 10.2], tile, 3.15)], b, party=False, walls="brick", chimneys=[(4.0, 4.6, 8.8)], outer=[(3.4, 1.2, 1.0, 1.4), (7.0, 1.2, 1.0, 1.4)], rear=[(3.0, 1.6, .9, 1.5), (7.0, 1.6, .9, 1.5)], facades=dict(left=dict(plain=True)), seen="the front", over=.05)
    b = halfhip(4.8, 10.5, 3.15, 7.0, tile, "left", over=.45, hip=2.6, t0=5.6) + halfhip(6.6, 8.5, 3.1, 6.1, tile, "left", d0=2.1, over=.4, hip=3.0) + windows([(9.9, .75, 1.0, 2.45, 1), (8.4, 1.1, 1.0, 2.45, 2)], WHITE) + gate(2.8, 2.8, 2.2, "#5f4a42", 2.06) + [slab(6.0, 10.4, -.04, 0, 0, .35, "#c0b4a4"), slab(.6, 5.0, -4.0, 2.1, 0, .05, "#a59a92")]
    b += thujas(5.0, 6.8, -2.8, 7.6, 1, ("#4a7430",), 2.0) + lane((-.6, -4.2), (10.2, -4.2), "iron", black, "#b5563e", ("#b5563e", .25), 1.5, 3.6, "#b5563e", wide=.7)
    autumn("440050126", "Niższe skrzydło ceglanego domu z garażem, ul. Konwaliowa 2B", "the southern part of the same villa: brick-red facing bricks, two white windows, set back a garage with a brown plank gate under a lower hip; a tall narrow thuja before it.",
           [22.9801902, 53.8316825], 10.4, 10.5, colors(brick, tile, WHITE, "#c0b4a4", chimney="#c07a64"), 3.05, [flat([6.2, 10.2, .4, 10.2], tile, 3.1), flat([.2, 6.2, 2.4, 8.2], tile, 3.1)], b, party=False, walls="brick", chimneys=[(8.6, 4.4, 8.6)], outer=(), rear=[(8.4, 1.6, .9, 1.5), (3.0, 1.2, 1.0, 1.4)], facades=dict(right=dict(plain=True)), seen="the front", over=.05)
    siding = "#dfd8c6"
    b = [slab(3.66, 6.4, -1.7, 0, 0, .3, "#8a4a3c", pattern="brick"), slab(3.7, 5.0, -1.7, -1.5, .3, .95, "#7a4236", pattern="brick")] + pots(3.6, 5.6, -1.7, .85, 4, "#c83c4a", "#5a8a40") + clump(2.6, -.9, 1.5, 1.0, "#d0909a", "#8aa85a") + [slab(1.0, 2.0, -.12, -.09, .3, .9, "#4a4a4c"), slab(-.2, 5.4, -4.2, -.9, 0, .06, "#8a9a50")]
    row_house(ko, "440050068", "6", "Dom z sidingiem i pelargoniami przy wejściu, ul. Konwaliowa 6", ROW + "grey-beige roughcast, white windows, a ground floor in level cream siding, red pelargoniums on the brick wall beside the door under a canopy, slate-grey sheet on the roofs.",
              [22.9799195, 53.8313813], 8.5, 13.9, plain, pebble, "#7f8892", WHITE, b, hw=5.5, gd=.6, ridge=10.3, foot=("timber", siding), niche="#cfc8b8", door="#4a3230", groof="#5f7286", gate_="#3a3434", canopy=("#7a4a40", "#d5d2ca"), chimney_color="#5a504e", side_="#d8d5cc", seen="the front")
    b = thujas(1.0, 1.1, -.9, 1.3, 1, ("#3f6a34",), .8) + pots(3.0, 4.0, -1.0, .4, 2, "#c83c3c", "#5a8a40") + [slab(-.2, 3.4, -4.2, -.9, 0, .06, "#8a9a50")]
    row_house(ko, "440050096", "8", "Dom z sidingiem i miodowymi oknami, ul. Konwaliowa 8", ROW + "the left half of the same pair: the same roughcast and cream siding, but honey-brown windows without bars, a dark door under a canopy, near-black garage gates with small panes under a grey standing-seam roof.",
              [22.9798635, 53.8313128], 8.4, 13.9, mirror, pebble, "#7f8892", "#a8783f", b, hw=5.5, gd=1.3, ridge=10.3, foot=("timber", siding), niche="#dcd6c8", door="#382826", groof="#6d747c", gate_="#2c2a2c", canopy=("#7a4a40", "#d5d2ca"), light=False, chimney=False, side_="#eae8e4", spots=((4.6, .5, 6.8, .7),))
    white_joint = "#93463a"
    b = clump(1.6, -1.8, 1.3, 1.7, "#7aa040", "#8ab048") + clump(-.2, -2.0, 1.0, .8, "#6d9a40", "#7aa848") + [slab(3.4, 5.8, -1.7, 0, 0, .18, "#b5ada2")]
    row_house(ko, "440050137", "10", "Beżowy dom na czerwonej cegle, ul. Konwaliowa 10", ROW + "beige render, white windows, a ground floor of red bricks with white joints, a honey-coloured timber door under a canopy on rusty posts, near-black gates in the shared garage range.",
              [22.9798368, 53.8312362], 8.7, 16.2, plain, "#cdbca8", "#75808a", WHITE, b, hw=5.6, gd=3.4, foot=("brick", white_joint), niche="#c8c0b4", door="#a06f3c", groof="#6d747c", gate_="#2c2a2c", canopy=("#8a6a62", "#7a443a"), chimney=False, spots=((5.4, .5, 7.8, .8), (4.4, .5, 6.4, .7)))
    b = [slab(.0, 2.3, -3.4, -.9, 0, 2.5, "#5f9a34", shape="bush", top="#6daa3c"), slab(-.5, 1.4, -3.2, -1.2, 0, 2.6, "#549030", shape="bush", top="#62a038"), slab(3.6, 3.85, -.05, -.02, .1, 2.5, "#e0ddd6"), slab(4.75, 5.0, -.05, -.02, .1, 2.5, "#e0ddd6"), sheet(3.0, 5.9, -1.6, -.07, 2.75, 3.4, "#6d4640", over=0)]
    row_house(ko, "440050003", "12", "Beżowy dom z rzeźbionymi drzwiami, ul. Konwaliowa 12", ROW + "the left half of the same beige pair: dark brown windows, a carved wine-brown door framed in white stone under a steep little roof of brown sheet, an old brown garage roof; a thick round thuja before the seam.",
              [22.9797821, 53.8311672], 8.2, 13.8, mirror, "#cdbca8", "#75808a", "#45292a", b, hw=5.5, gd=1.3, foot=("plain", "#b8aa98"), niche="#b8aa98", door="#5f2c2a", groof="#7a5a52", gate_="#5a4240", chimney=False, side_="#d8cbb4", spots=())
    b = clump(.4, -1.6, 1.2, 1.7, "#4f7a34", "#5f8a3c") + clump(2.4, -1.8, 2.4, 1.3, "#6d9a40", "#8aa85a") + clump(3.6, -3.0, 1.8, 1.0, "#a5a8b0", "#8a9a7a") + pots(1.6, 2.6, -3.0, .1, 2, "#d08a4a", "#8aa85a") + pots(4.8, 5.8, -.8, 0, 2, "#c8403c", "#5a8a40") + [slab(1.6, 2.6, -4.7, -4.0, 0, .9, "#c8b8ac"), slab(1.5, 2.7, -4.8, -3.9, .9, 1.1, "#a58a80")]
    row_house(ko, "440050122", "14", "Bladoszary dom na grafitowej cegle, ul. Konwaliowa 14", ROW + "pale grey render, red-brown windows without bars, a ground floor of graphite bricks, an orange-brown door in a white niche, a red corrugated garage roof; grasses, lavender and hydrangeas instead of a fence.",
              [22.9797270, 53.8311010], 8.7, 13.8, plain, "#d2d0ce", "#6d7274", "#7a4430", b, hw=5.6, gd=1.2, foot=("brick", "#45464a"), niche="#e6e4e0", door="#8f5230", groof="#8f4a3c", gate_="#8a5a38", light=False, chimney=False, side_="#e6e4e0", spots=())
    ashlar = ("#c0b6a6", "#aea492", "#d0c8ba", "#a59a88")
    b = [slab(2.4, 6.0, -1.8, 0, 0, .2, "#a5a29e"), slab(-.2, 2.6, -4.2, -1.0, 0, .06, "#3a3c40")] + clump(.4, -2.6, 2.0, .9, "#a8b070", "#b8c080") + hedge(6.3, 8.6, -3.6, 1.6, 0, 1.9, ("#4f7a30", "#5a8636", "#466e2c")) + [slab(4.6, 5.8, -4.7, -4.0, 0, .8, "#c8b8ac"), slab(4.5, 5.9, -4.8, -3.9, .8, 1.0, "#a58a80"), slab(1.6, 1.8, -.9, -.7, .1, .5, "#e8e8e4")]
    b += [slab(.75 + .16 * k, .77 + .16 * k, -.24, -.22, 1.1, 2.35, "#3a3c40") for k in range(9)]
    row_house(ko, "440050070", "16", "Bladoszary dom na ciosanym kamieniu, ul. Konwaliowa 16", ROW + "the left half of the same pale grey pair: white windows with half-drawn blinds, a ground floor of irregular pale ashlar with a barred window, a dark brown door, a zinc garage roof and a white gate; dark gravel beds, low granite gate piers.",
              [22.9796750, 53.8310329], 8.1, 13.8, mirror, "#d2d0ce", "#8a9294", WHITE, b, hw=5.5, gd=1.4, foot=("stone", "#c8c0b2", ashlar), niche="#b0a694", door="#4a3028", groof="#a5aeb2", gate_="#c5c8ca", chimney=False, side_="#eceae6", spots=((5.4, .5, 7.2, .7), (5.0, .5, 8.6, .6), (7.0, .5, 8.8, .5)))
    lawn = ("#5f9a34", "#6daa3c", "#549030")
    b = hedge(-.2, 3.4, -4.4, 1.3, 0, 1.9, lawn) + hedge(7.4, 8.7, -4.2, 3.0, 0, 1.8, lawn) + dish(4.2, .1, 7.3, .5) + [slab(0, 5.5, -.15, -.12, 2.64, 3.6, "#b5b0a4"), slab(0, 5.5, -.15, -.12, 5.1, 5.35, "#a59a88"), slab(3.67, 5.6, -1.2, 0, 0, .2, "#a56a5a")]
    row_house(ko, "440050047", "18", "Kremowy dom z żwirowym pasem, ul. Konwaliowa 18", ROW + "cream roughcast with a grey pebble-dashed band at the foot of the upper floor, black windows, a dark door in a white niche, a long zinc roof over the dark plank gates; clipped hedges on both sides of the drive.",
              [22.9796212, 53.8309646], 8.7, 13.6, plain, "#dad5c8", "#5f4a44", night, b, hw=5.6, gd=1.1, foot=("plain", "#4a4240"), niche="#e4e2dc", door="#33221f", groof="#96a1a8", gate_="#352a28", chimney_color="#4a4240", side_="#dcd8cc")
    b = hedge(-.2, 5.2, -4.4, 1.3, 0, 1.9, lawn) + [q for t in (1.35, 3.5) for q in [slab(t - .8, t + .8, -.4, -.36, 3.62, 3.66, "#33302e"), slab(t - .8, t + .8, -.4, -.36, 3.42, 3.46, "#33302e")] + [slab(t - .8 + .2 * k, t - .77 + .2 * k, -.4, -.36, 3.42, 3.7, "#33302e") for k in range(9)]]
    b += [q for t, y in ((2.42, 3.8), (1.1, 2.7), (3.2, 2.7)) for q in [slab(t - .01, t + .02, -.15, -.12, y, y + 1.0, "#4a4640")] + [face(((0, -.12), (30, -.12)), [(t, y + .2 * j + .1), (t + s * .22, y + .2 * j + .24), (t + s * .2, y + .2 * j + .3), (t, y + .2 * j + .16)][::s], "#4a4640", out=.025) for j in range(4) for s in (1, -1)]]
    b += [slab(0, 5.5, -.15, -.12, 5.1, 5.35, "#a59a88")]
    row_house(ko, "440050234", "20", "Kremowy dom z kutymi pnączami na ścianie, ul. Konwaliowa 20", ROW + "the left half of the same cream pair, decorated in wrought iron: climbing plants of iron between and under the windows and baskets below the sills; brown windows, over the garage a low room with a wide brown window between two roofs of red-brown sheet; a hedge.",
              [22.9795653, 53.8308942], 8.6, 16.2, mirror, "#dad5c8", "#5f4a44", choc, b, hw=5.5, gd=2.1, foot=("plain", "#7a5a48"), niche="#c8bfb0", door="#5a3a30", garage="upper", groof="#96483e", gate_="#33302f", chimney=False, side_="#eceae6", light=False, spots=((6.4, .6, 8.0, .7), (6.0, .5, 6.6, .4)))
    honey, quarry = "#d2b688", ("#b08f7c", "#a07f6c", "#c0a28c", "#8f7464")
    b = clump(1.2, -1.8, 2.4, 1.4, "#e0e2cc", "#7a9a50") + [dict(shape="bush", rect_m=[2.6, 3.3, -1.5, -.8], from_m=y, to_m=y + .75, color="#2f4a2c", top="#3a5a34") for y in (.3, 1.0, 1.7)] + hedge(-.4, 5.6, -4.7, 1.4, 0, .95, ("#6d8c38", "#8a9a40", "#5f7f34")) + leaves(5.3, 6.3, .3, 4.6, -.35, ("#4a7a2c", "#5a8a34", "#3f6a26")) + [slab(5.4, 5.7, -1.45, -1.15, 0, 2.6, "#a58c78")]
    b += fins(6.0, 8.5, .75, 2.75, 1.0, "pales", "#4a322c") + [slab(5.7, 8.6, .7, 1.0, 2.6, 2.75, "#8a6a50"), slab(5.7, 8.6, 1.5, 1.56, 2.75, 4.5, "#c8ab80"), slab(6.2, 6.9, 1.44, 1.5, 2.8, 4.3, "#4d5a62")] + rubble(((5.62, .74), (8.6, .74)), 0, .55, 0, 2.6, "#b5a08c", quarry, size=.4, out=.03)
    row_house(ko, "440050230", "22", "Miodowy dom z loggią nad garażem, ul. Konwaliowa 22", ROW + "honey-beige render, white windows, a ground floor of rosy split stone, a dark door under a canopy on a stone pier, beside it a column of ivy; over the garage a loggia behind dark pales under the red-brown roof; hydrangeas, a small clipped pine and a low hedge.",
              [22.9794787, 53.8308329], 8.6, 14.8, plain, honey, "#7f443c", WHITE, b, hw=5.7, gd=.75, foot=("stone", "#b5a08c", quarry), niche="#d8cdb8", door="#3a322e", garage="gable", groof="#934c42", gate_="#5f2f2a", gwall="#c8ab80", canopy=("#4a3430", None), chimney_color="#c8b080", seen="the front")
    b = [dict(shape="column", rect_m=[t, t + 1.1, -2.6, -1.5], from_m=0, to_m=h_, color="#3f7a30", top="#4a8a38") for t, h_ in ((-.2, 2.2), (1.0, 2.1), (2.2, 2.1))] + clump(3.4, -2.4, 2.4, 1.9, "#7a9a4c", "#b0844a") + clump(1.8, -1.0, 1.6, 2.0, "#5a7f3c", "#6d9048") + hedge(-.2, 5.6, -4.7, 1.4, 0, .95, ("#6d8c38", "#8a9a40", "#5f7f34"))
    row_house(ko, "440049970", "24", "Miodowy dom z białymi obwódkami okien, ul. Konwaliowa 24", ROW + "the left half of the same honey-beige pair: red-brown windows in white surrounds, a plum-brown brick ground floor behind clipped thujas, over the wine-red garage gate a low room under a brown roof; a low hedge.",
              [22.9794248, 53.8307644], 8.6, 13.8, mirror, honey, "#7f443c", "#7a4430", b, hw=5.6, gd=.9, foot=("brick", "#6d4440"), niche="#6d4440", door="#4a2c2a", surround="#e8e4d8", garage="upper", groof="#75463c", gate_="#6d2f2e", chimney=False, seen="the front")
    b = [slab(5.35, 5.75, -.3, 0, 0, 2.6, "#a5988a")] + rubble(((5.3, -.3), (5.8, -.3)), 0, .5, 0, 2.6, "#a5988a", ("#8f8274", "#a5988a", "#7d7266"), size=.35, out=.03) + [slab(5.9, 8.2, -.09, -.06, 2.25, 2.55, "#6d4a3c")]
    row_house(ko, "440049940", "26", "Ostatni dom szeregu, z niebieskoszarą bramą, ul. Konwaliowa 26", ROW + "the end house of the range: pale beige roughcast, white windows, a stone pier beside the entrance, over the pale blue-grey garage gate a low room with a small white window under a green-grey roof; the brick chimney stands on the back slope.",
              [22.9793702, 53.8306956], 8.3, 12.8, plain, "#cfc4b0", "#7a6a5c", WHITE, b, hw=5.7, gd=.1, ridge=10.2, front=8.6, foot=("plain", "#c5bba8"), niche="#b5ada0", door="#b5b5b0", garage="upper", groof="#66736c", gate_="#8f9ca8", chimney_color="#a05040", spots=())
