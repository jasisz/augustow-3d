"""Buildings that took their look from the generic recipe, read off Street View (round twenty): Zawilcowa, Wiklinowa and Żurawia. Every house was
looked at and carries its own colours, windows, balustrades, stairs, garden and fence. The plans from the map, the eaves, ridges and slopes
from the GUGiK surface model; places along the fronts were read off the panoramas from the camera's own position, scaled by the mapped
corners. Walls that were not seen are guessed and say so. The western half of Zawilcowa was photographed only in July 2012, when three of
its houses still stood in bare render or blocks."""
from market import dates as _dates
from schematy8 import WHITE, arch, slab
from schematy11 import on, window_on
from schematy12 import colors, flat, gate, sheet, unlined, wedge
from schematy13 import face, posts
from schematy14 import holes
from schematy15 import MONTHS, body, deck, fins, flight, par, pitch, rubble, streets, windows
from schematy16 import dish, halfhip, hipped, lane, pots, shrub, side, spruce, tent, thujas
from schematy17 import clump, tree
from schematy18 import cube, grid, hedge, leaves, left, lift, saddle
from schematy19 import flank, gablet, push, solar, steps

DATES = {
}
SIDES = {}   # the walls seen in another colour than the front; the others: both


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def struts(ax, ay, slope, half, d, color, *, beam=1.0, king=True, thick=.13):
    """Carved timbers under an overhanging gable: a collar beam `beam` metres below the apex, a king post and two curved-looking braces."""
    line, y = ((0, d), (30, d)), ay - beam
    r = beam / slope
    out = [slab(ax - r - half, ax + r + half, d, d + .14, y - thick, y, color)]
    if king:
        out.append(slab(ax - thick / 2, ax + thick / 2, d + .01, d + .13, y, ay - .12, color))
    for s in (1, -1):
        a, z = [(ax, y), (ax + s * thick, y), (ax + s * r * .55, ay - beam * .42), (ax + s * (r * .55 - thick), ay - beam * .36)], color
        out.append(face(line, a if s > 0 else a[::-1], z, out=-.02, near=-.12))
    return out


def basket(t, d, half, reach, y, color, edge="#cfccc4", high=1.0, n=11):
    """A balcony whose front swells out in a shallow bow: a floor of three widths and iron bars along the curve."""
    out = [slab(t - half * a, t + half * a, d - reach * z, d - reach * q, y - .18, y, edge) for a, q, z in ((1, 0, .55), (.86, .55, .8), (.6, .8, 1))]
    pts = [(t + half * x, d - reach * z) for x, z in ((-1, 0), (-1, .5), (-.8, .78), (-.4, .97), (.4, .97), (.8, .78), (1, .5), (1, 0))]
    for p, q in zip(pts, pts[1:]):
        long = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5
        m = max(1, round(long / .15))
        out += [on((p, q), long * k / m, long * k / m + .025, y, y + high, color, out=.02, near=-.005) for k in range(m)] + [on((p, q), 0, long, v, v + .05, color, out=.0, near=-.05) for v in (y + .08, y + high - .05)]
    return out


def gates(line, long, n, w, h, color, *, base=.05, at=None, post=None, out=.05):
    """A row of n garage gates along a wall of any bearing."""
    b, g = [], long / n
    for k in range(n):
        c = g * (k + .5)
        tone = color[k % len(color)] if isinstance(color, (list, tuple)) else color
        b += [on(line, c - w / 2, c + w / 2, base, h, tone, out=out, pattern="timber_upright")]
    if post:
        b += [on(line, 0, long, h, h + .16, post, out=out + .02)]
    return b


def broken(t0, t1, g0, g1, dm, d0, dr, d1, y0, ridge, y1, base, wall, roof, over=.6, ends=(.4, .4)):
    """The roof of `saddle` whose street eave is interrupted between g0 and g1, where a gable or a loggia stands: there it starts at dm."""
    k = (ridge - y0) / (dr - d0)
    out = saddle(g0, g1, dm, dr, d1, y0 + k * (dm - d0), ridge, y1, base, wall, roof, 0, (0, 0))
    for q in out:                                                             # the back slope keeps its overhang
        if q.get("shape") == "loft" and q["rect_m"][3] == round(d1, 3) and q["color"] == roof:
            j = (ridge - y1) / (d1 - dr)
            q["rect_m"], q["from_m"] = [*q["rect_m"][:3], round(d1 + over, 3)], round(y1 - j * over, 3)
            q["ends_m"] = [q["ends_m"][0], [*q["ends_m"][1][:2], round(y1 - j * over, 3), round(y1 - j * over + .14, 3)]]
    for a, z, e in ((t0, g0, (ends[0], 0)), (g1, t1, (0, ends[1]))):
        if z - a > .05:
            out += saddle(a, z, d0, dr, d1, y0, ridge, y1, base, wall, roof, over, e)
    return out


def villa(t0, t1, d0, d1, eave, ridge, color, *, over=.6, gap=None, dm=1.0, thick=.14):
    """A hipped roof with its ridge along the street, laid as slopes; between the two ends of `gap` the front one starts only at dm."""
    m, half = (d0 + d1) / 2, (d1 - d0) / 2
    k = (ridge - eave) / half
    lo, a, z, da, dz = eave - k * over, t0 - over, t1 + over, d0 - over, d1 + over
    ra, rz = a + half + over, z - half - over
    loft = lambda axis, rect, e0, e1, y0, y1: dict(shape="loft", axis=axis, rect_m=[round(v, 3) for v in rect], from_m=round(min(y0, y1), 3), to_m=round(max(y0, y1) + thick, 3), ends_m=[[round(e0[0], 3), round(e0[1], 3), round(y0, 3), round(y0 + thick, 3)], [round(e1[0], 3), round(e1[1], 3), round(y1, 3), round(y1 + thick, 3)]], color=color, top=color)  # noqa: E731
    out = [loft("d", (a, z, m, dz), (ra, rz), (a, z), ridge, lo), loft("t", (a, ra, da, dz), (da, dz), (m - .02, m + .02), lo, ridge), loft("t", (rz, z, da, dz), (m - .02, m + .02), (da, dz), ridge, lo)]
    if not gap:
        return out + [loft("d", (a, z, da, m), (a, z), (ra, rz), lo, ridge)]
    y, f = eave + k * (dm - d0), (dm - da) / (m - da)                         # above dm one whole slope, below it a skirt between the gaps
    out.append(loft("d", (a + (ra - a) * f, z - (z - rz) * f, dm, m), (a + (ra - a) * f, z - (z - rz) * f), (ra, rz), y, ridge))
    marks = [a, *(v for g in (gap if isinstance(gap[0], tuple) else [gap]) for v in g), z]
    for p, q in zip(marks[::2], marks[1::2]):
        out.append(loft("d", (p, q, da, dm), (p, q), (a + (ra - a) * f if p == a else p, z - (z - rz) * f if q == z else q), lo, y))
    return out


# Where the carriageway on the map comes nearer than the fence was read off the pictures: the room before the house at t = 0 and its change
# for every metre along the front, the depth at which the fence is written, and the depth up to which nothing moves.
KERBS = {
    "440236224": (2.7, -.06, 5.2, .95), "440237575": (1.05, -.09, 2.3, .3), "440236291": (3.0, -.035, 3.5, 1.75), "440236412": (2.5, 0, 4.0, .5),
    "440236282": (1.55, -.076, 3.0, .4), "440236554": (7.65, -.045, 7.4, 6.4), "440237067": (3.5, -.045, 3.8, 1.0), "440522097": (4.9, -.062, 5.0, 3.0),
    "440236201": (3.8, -.071, 3.6, .7), "440522089": (4.45, .025, 4.6, 2.0), "440237026": (2.6, -.02, 3.6, .6), "439610212": (3.6, -.056, 3.4, 1.0),
    "440049655": (1.62, -.007, 1.8, 1.0), "440050158": (3.58, -.014, 4.2, 1.0), "440050160": (6.2, -.013, 6.4, 3.0), "440049981": (15.15, -.066, 14.6, 13.0),
    "440050045": (3.9, 0, 4.4, 1.3), "440049997": (3.3, 0, 3.8, .5), "440049600": (3.8, -.04, 4.6, .7), "440049614": (3.5, -.042, 4.2, 1.35),
    "440050127": (1.8, -.044, 3.0, 1.0), "440050092": (3.28, .044, 4.4, 1.0), "440049604": (1.86, -.006, 3.2, .5), "440049645": (2.95, 0, 3.4, 1.0),
    "440050142": (4.35, 0, 5.2, .5), "440522106": (4.05, .022, 4.4, 1.0),
}


def drawn_back(blocks, room, slope, far, near):
    """The garden drawn together towards the house, so that a fence written at `far` stands along the kerb and stays whole."""
    def reach(t, d):
        k = room + slope * t - .06
        return d if d >= -near or k >= far else round(-near + (d + near) * max(.05, k - near) / (far - near), 3)
    out = []
    for b in blocks:
        t0, t1, d0, d1 = b["rect_m"]
        t, d = (t0 + t1) / 2, (d0 + d1) / 2
        if b["from_m"] > 2.8 and b.get("shape", "box") not in ("bush", "cone") or d >= -near:
            out.append(b)
        elif "line_m" in b:
            by = reach(t, d) - d
            out.append(dict(b, line_m=[[p, reach(p, q)] for p, q in b["line_m"]], rect_m=[t0, t1, round(d0 + by, 3), round(d1 + by, 3)]))
        elif b["to_m"] < .12:                                                 # a paved yard: only its street edge moves
            out.append(dict(b, rect_m=[t0, t1, reach(t, d0), d1]))
        elif d1 - d0 > 1.6 and b.get("shape", "box") == "box":
            out.append(b)
        else:
            out += push([b], reach(t, d) - d)
    return out


def settle(blocks, gap=.012):
    """Move apart the faces of upright blocks that lie in one plane in two colours: the smaller face steps out by a finger's breadth."""
    out = [dict(b, rect_m=list(b["rect_m"])) for b in blocks]
    boxes = [b for b in out if b.get("shape", "box") == "box"]
    faces = lambda b: ((0, -1, b["rect_m"][0], (*b["rect_m"][2:], b["from_m"], b["to_m"])), (1, 1, b["rect_m"][1], (*b["rect_m"][2:], b["from_m"], b["to_m"])),  # noqa: E731
                       (2, -1, b["rect_m"][2], (*b["rect_m"][:2], b["from_m"], b["to_m"])), (4, 1, b["to_m"], tuple(b["rect_m"])))
    for _ in range(3):
        moved = False
        for i, a in enumerate(boxes):
            for b in boxes[i + 1:]:
                for (key, way, v, r), (_k, _w, u, q) in zip(faces(a), faces(b)):
                    if abs(v - u) >= gap - .002 or (a["top"] if key == 4 else a["color"]) == (b["top"] if key == 4 else b["color"]):
                        continue
                    w, h = min(r[1], q[1]) - max(r[0], q[0]), min(r[3], q[3]) - max(r[2], q[2])
                    if w <= .004 or h <= .004:
                        continue
                    small = a if (r[1] - r[0]) * (r[3] - r[2]) < (q[1] - q[0]) * (q[3] - q[2]) else b
                    x = round((max(v, u) if way > 0 else min(v, u)) + way * gap, 3)
                    if key == 4:
                        small["to_m"] = x
                    else:
                        small["rect_m"][key] = x
                    moved = True
        if not moved:
            break
    return out


def entries(h):
    out = []
    street = streets(out, DATES)
    zawilcowa_west(street)
    zawilcowa_east(street)
    wiklinowa_south(street)
    wiklinowa_north(street)
    zurawia_odd(street)
    zurawia_even(street)
    zawilcowa_middle(street)
    wiklinowa_cubes(street)

    for e in unlined(out):                                                    # the side walls seen in another colour than the front
        c, facades = e["params"]["colors"], e["params"]["facades"]
        way = e["target"].rsplit("-", 1)[1]
        e["params"]["blocks"] = settle(drawn_back(e["params"]["blocks"], *KERBS[way]) if way in KERBS else e["params"]["blocks"])
        if c.get("side", c["wall"]) != c["wall"]:
            for k in SIDES.get(e["target"].rsplit("-", 1)[1], ("left", "right")):
                facades[k] = dict(facades.get(k) or {}, plain=True, color=c["side"])
    return out


DATES.update({
    "629977957": (1995, 2012, "range of garages under a low sheet roof"),
    "629977959": (1995, 2012, "range of garages under a low sheet roof"),
    "439564769": (1975, 1995, "range of garages"),
    "439564798": (1975, 1995, "long range of garages of grey blocks"),
    "439564755": (2008, 2014, "house with a garage wing under a gable"),
    "439564719": (2005, 2012, "house with a steep gable and a bowed balcony"),
    "439564737": (2009, 2014, "house with a gable over a deep porch"),
    "439564715": (2005, 2012, "house with a steep gable and a garage wing"),
    "439564786": (2006, 2012, "house under a hipped roof with a balcony dormer"),
    "439564726": (2006, 2012, "low villa under a hipped roof with a flat garage"),
    "439564854": (2000, 2012, "house with a timbered gable"),
    "629977967": (1995, 2010, "house with a steep gable and a boarded balcony"),
    "629977968": (2004, 2015, "house with a front gable and a garage wing"),
    "237779779": (1990, 2004, "half of a pair with loggias in the middle"),
    "439564700": (1990, 2004, "half of a pair with loggias in the middle"),
    "237779754": (1990, 2004, "house with a tall gable and an outside stair"),
    "629977969": (2008, 2016, "house with a gable over a brown porch"),
    "237779760": (1975, 1995, "house under a low red roof"),
    "237779748": (1990, 2010, "yard shed"),
    "237779625": (1950, 1975, "small house with its gable to the street"),
    "1107489534": (2014, 2022, "bungalow under hipped roofs"),
    "1223695518": (2015, 2022, "tent hall"),
})


def zawilcowa_west(street):
    """From the garages to the crossing with Arnikowa: photographed in July 2012, the garages in August 2024."""
    za, now = street("ulica Zawilcowa", "2012-07"), street("ulica Zawilcowa")
    choc, brass = "#4a3028", "#a86a34"
    # the garages
    grey, umber, dark = "#b9b4a6", "#5a3c36", "#4a302c"
    for way, no, anchor, sign in (("629977957", "bliżej ulicy", [22.9888506, 53.8343507], 0), ("629977959", "dalej od ulicy", [22.9886565, 53.8341741], 1)):
        b = [body([(0, 2.84), (13, 2.84), (6.6, 5.1), (6.4, 5.1)], 0, 41.1, grey), pitch(-.45, 2.86, 6.5, 5.15, -.35, 41.5, umber, .1), pitch(6.5, 5.15, 13.45, 2.86, -.35, 41.5, umber, .1), pitch(-.45, 2.66, 6.5, 4.95, -.4, -.35, umber, .3), pitch(6.5, 4.95, 13.45, 2.66, -.4, -.35, umber, .3)]
        b += [slab(0, 13, -.02, 0, 0, .3, "#4a3632"), slab(5.95, 6.05, -.1, 0, .3, 4.7, "#8f8a80"), *(slab(6.4, 6.6, d, d + .2, 5.1, 5.6, "#33302f") for d in range(2, 40, 3))]
        b += gates(left(41.1), 41.1, 13, 2.45, 2.25, dark) + gates(side(13, 41.1), 41.1, 13, 2.45, 2.25, dark)
        b += [q for t in ((3.0, 5.0) if sign else (2.4, 4.0)) for q in (slab(t - .7, t + .7, -.3, 0, .55, 1.55, "#c9c6bd"), *(slab(t - .66 + .34 * i, t - .38 + .34 * i, -.32, -.3, .6 + .3 * j, .85 + .3 * j, "#8f8d88") for i in range(4) for j in range(3)))]
        now(way, f"Rząd garaży w szarym tynku, {no}, ul. Zawilcowa", "a long range of garages, thirteen on either side, under a low brown sheet roof with a row of little vents along the ridge: its gable in smooth grey render over a dark brown skirting, a downpipe in the middle, grey letter boxes on the wall, dark brown gates. The number and the place of the gates follow the length seen.",
            anchor, 13.0, 41.1, colors(grey, umber, dark, "#4a3632"), 2.85, [flat([.1, 12.9, .1, 41.0], umber, 2.88)], b, party=False, outer=(), seen="the gable and one long side", over=.05)
    pale, wine, tin = "#d9d6cb", "#6d2c2c", "#a5a8a5"
    b = saddle(0, 21.1, 0, 6.0, 12.1, 2.85, 3.7, 2.85, 2.6, pale, tin, .35, (.3, .3), .1) + gates(((0, 0), (21.1, 0)), 21.1, 7, 2.5, 2.15, (wine, wine, "#5a3a34", wine)) + gates(((21.1, 12.1), (0, 12.1)), 21.1, 7, 2.5, 2.15, (wine, "#5a4034", wine))
    b += [on(left(12.1), 1.0, 11.0, .2, 2.4, "#8a9aa8", out=.02), *(on(left(12.1), 1.4 + 1.6 * k, 2.6 + 1.6 * k, .5 + .3 * (k % 2), 1.7 + .3 * (k % 3), c, out=.03) for k, c in enumerate(("#c86a4a", "#6a8aa5", "#d8c04a", "#8a5a8a", "#5a9a7a", "#c8a08a")))]
    b += tree(-3.6, 1.0, 7.0, 1.4, 9.4, ("#7a9048", "#8aa050", "#6d843c")) + tree(-2.6, 8.4, 6.4, 1.2, 8.6, ("#8a9a4c", "#7a9048", "#9aa854")) + tree(-4.6, 14.4, 6.0, 1.0, 7.8, ("#7a9048", "#8aa050", "#6d843c"))
    now("439564769", "Garaże z bordowymi bramami, ul. Zawilcowa", "seven garages on either side under a low roof of grey sheet: wine-red double gates between white piers, one of them brown; the end wall by the road is painted all over; three tall maples and willows hide it from the street.",
        [22.9892377, 53.8345146], 21.1, 12.1, colors(pale, tin, wine, "#9a958a"), 2.75, [flat([.1, 21.0, .1, 12.0], tin, 2.78)], b, party=False, outer=(), seen="the gates on the south side; the painted end was seen past the trees", over=.05)
    block, rust = "#c5c2ba", "#5a3a30"
    b = saddle(0, 45.0, 0, 6.0, 12.0, 2.85, 3.7, 2.8, 2.6, block, "#8a8c8a", .3, (.3, .3), .1) + gates(((0, 0), (45, 0)), 45.0, 15, 2.5, 2.15, (rust, "#6d4436", rust, "#4f3a34")) + gates(((45, 12), (0, 12)), 45.0, 15, 2.5, 2.15, (rust, "#7a4a3a", "#5f5a56", rust))
    b += [on(side(45, 12), 3.4, 4.0, 1.3, 1.9, "#3f8a72", out=.02), on(side(45, 12), 3.0, 4.4, 1.55, 1.65, "#3f8a72", out=.02), on(side(45, 12), 6.6, 7.2, 1.9, 2.3, "#4d575c", out=.02)]
    now("439564798", "Długi rząd garaży z szarych bloczków, ul. Zawilcowa", "thirty garages in one long range of pale grey blocks left bare, under a low roof of grey felt: plank gates in several browns on both sides; the blind end to the houses carries a green painted sign and one little window.",
        [22.9895721, 53.8346229], 45.0, 12.0, colors(block, "#8a8c8a", rust, "#9a958a"), 2.75, [flat([.1, 44.9, .1, 11.9], "#8a8c8a", 2.78)], b, party=False, outer=(), walls="brick", seen="both ends and the gates on the north side", over=.05)
    # 32
    cem, green, raw, timb = "#b3aea6", "#3f7050", "#8f8d88", "#5a3a2c"
    t, low = tent(12.3, 6.4, (9.9, 7.35), (5.55, 5.4), cem, green, "#8a5a3a", at=7.5, over=(2.9, .8), out=1.0, back=.0, low=5.0)
    b = t + struts(9.9, 7.2, .77, .1, -.9, timb, beam=1.0) + saddle(0, 12.3, 4.8, 9.8, 14.6, 5.7, 9.45, 5.45, 5.2, cem, green, .7, (.6, .6)) + windows([(9.2, .75, 3.9, 5.15, 1), (10.75, .75, 3.9, 5.15, 1)], WHITE)
    b += [q for c in (8.75, 11.05) for q in (slab(c - 1.05, c + 1.05, -.03, 0, .05, 2.2, brass), *(slab(c - 1.05, c + 1.05, -.045, -.03, .05 + .44 * k, .08 + .44 * k, "#7a4a24") for k in range(1, 5)))] + posts((5.35,), .1, 3.7, timb, .2) + posts((5.35,), 3.6, 3.7, timb, .2)
    b += [slab(5.2, 7.5, -.4, 4.8, 0, .35, "#a5a29a"), slab(5.2, 7.5, -.8, -.4, 0, .18, "#a5a29a"), slab(5.7, 6.7, 4.74, 4.8, .35, 2.5, timb)] + windows([(2.4, 1.6, 1.1, 2.5, 2)], WHITE, 4.8) + on_all(left(4.8), [(1.3, .9, 1.1, 2.4)], WHITE, 7.5)
    R = side(12.3, 14.6)
    b += [on(R, .02, 14.58, .3, 5.0, raw, out=.02, pattern="brick")] + window_on(R, 2.7, .8, .95, 1.75, WHITE, across=1) + window_on(R, 3.8, .8, .95, 1.75, WHITE, across=1) + window_on(R, 7.0, 1.4, 1.0, 2.4, WHITE) + window_on(R, 9.8, 1.6, 5.4, 6.9, WHITE) + flank(R, 8.3, 11.3, 2.6, 5.0, 7.4, 8.9, raw, green)
    b += [slab(12.5 + .02 * k, 14.3 - .1 * (k % 3), 1.0 + .5 * k, 1.45 + .5 * k, 0, .5 + .12 * (k % 4), ("#7a5a40", "#8f6d50", "#6a4c38")[k % 3], pattern="timber") for k in range(8)]
    za("439564755", "Dom pod zielonym dachem z ryglem w szczycie, ul. Zawilcowa 32", "a new house under green sheet tiles, still without its last coat in 2012: a garage wing to the street with two honey-brown gates, two narrow windows and carved timbers under the deep verge; at the left its roof runs down over an open porch on posts; the side in bare grey blocks with a small dormer over the main house, stacked planks along it.",
       [22.9901616, 53.8344680], 12.3, 14.6, colors(cem, green, WHITE, "#8f8b84", chimney="#c0a078"), 5.0, [flat([.2, 12.1, 5.0, 14.4], green, 5.05), flat([7.6, 12.2, .1, 5.0], green, 5.03)], b, party=False, low=[(-1, 7.48, -1, 4.78, .05)], chimneys=[(8.6, 9.0, 10.6)], outer=(), rear=[(3.0, 1.8, .3, 2.2), (8.4, 1.4, 1.0, 1.4)], seen="the front and the right side", over=.05)
    # 30
    ash, maroon, bark = "#b5b0a6", "#6a3a32", "#6d4030"
    t, low = tent(7.8, 11.3, (4.05, 8.1), (4.5, 4.4), ash, maroon, "#6d4434", at=.5, over=(.8, .7), out=1.1, back=.4, low=3.68)
    b = t + struts(4.05, 7.95, .98, .05, -1.0, bark, beam=1.15) + saddle(7.7, 11.8, 1.1, 5.7, 10.2, 3.75, 7.45, 3.8, 3.4, ash, maroon, .7, (.0, .6)) + basket(4.05, 0, 1.75, 1.25, 3.05, "#33302e", ash)
    b += windows([(4.05, 1.25, 3.1, 5.2, 2)], WHITE) + [slab(3.3, 4.8, -.03, 0, 3.0, 3.08, ash)] + windows([(1.55, 1.15, 1.05, 2.3, 2), (6.35, .65, 1.05, 2.3, 1)], WHITE) + [slab(3.35, 4.35, .52, .6, .5, 2.6, "#5a3428"), slab(3.75, 3.95, .5, .52, .9, 2.3, "#8a9a98"), slab(4.85, 5.2, .45, .6, 1.4, 1.9, "#2a2828", shape="bush")]
    b += [dict(shape="column", rect_m=[4.05 - r, 4.05 + r, -r, r], from_m=0, to_m=y, color="#a59f94", top="#b5afa4") for r, y in ((2.1, .16), (1.75, .32), (1.4, .48))] + [slab(8.9, 11.2, 1.04, 1.1, .05, 2.25, "#6d4636", pattern="timber")]
    b += flank(left(11.3), 4.9, 7.5, 3.0, 4.0, 6.2, 7.5, ash, maroon) + window_on(left(11.3), 6.2, 1.0, 3.6, 5.6, WHITE) + [slab(-1.0, .5, 3.6, 6.4, 3.2, 3.38, ash)] + grid(((-.95, 6.4), (-.95, 3.6)), 0, 2.8, 3.38, .95, "iron", "#33302e") + fins(-.95, .45, 3.65, 3.38, .95, "iron", "#33302e")
    b += [sheet(9.3, 10.1, 2.6, 3.7, 5.1, 6.0, "#3a444c", over=0, thick=.06), slab(.6, 2.6, -.6, -.2, 0, .3, "#4a7a5a", shape="bush", top="#c8b04a"), slab(5.9, 7.6, -.6, -.2, 0, .3, "#4a7a5a", shape="bush", top="#c8b04a")] + window_on(left(11.3), 2.0, 1.0, 1.0, 2.3, WHITE) + window_on(left(11.3), 9.0, 1.0, 1.0, 2.3, WHITE)
    za("439564719", "Dom z kutym balkonem w łuku i belkami w szczycie, ul. Zawilcowa 30", "a house with a steep gable to the street under maroon tiles, carved timbers in its peak, in grey first render in 2012: a bowed balcony of black iron over the door, round steps, a lower wing with a brown garage gate on the right, on the left a dormer with a balcony of its own.",
       [22.9904697, 53.8344098], 11.8, 11.3, colors(ash, maroon, WHITE, "#8f8b84", chimney="#7a4a3a"), 3.7, [flat([.7, 7.6, .7, 11.0], maroon, 4.02), flat([7.8, 11.6, 1.3, 10.0], maroon, 3.75)], b, party=False, outer=(), rear=[(2.6, 1.8, .3, 2.1), (6.0, 1.2, 1.0, 1.3), (4.05, 1.4, 4.0, 1.3)], seen="the front and the left side", over=.05)
    # 29
    blk, plum = "#d3cec2", "#5f2c34"
    b = broken(0, 14.0, 4.5, 10.1, .1, 0, 4.7, 9.7, 4.75, 7.95, 4.6, 4.33, blk, plum, .9, (.9, .9)) + gablet(4.5, 10.1, 0, 4.0, 3.4, 5.3, 7.55, blk, plum, over=.65, out=.9) + windows([(7.35, 1.6, 4.25, 5.6, 2)], "#7a5a48") + windows([(2.3, 1.7, 1.15, 2.6, 2)], WHITE)
    b = [dict(q, pattern="brick") if q["color"] == blk else q for q in b] + [slab(4.5, 10.1, 0, 1.6, 3.05, 3.42, "#a8a49a")] + [slab(a, a + .45, 0, .45, 0, 3.1, "#a8a49a") for a in (4.5, 9.65)] + [slab(7.0, 8.2, 1.52, 1.6, .5, 2.65, "#4a2e26"), slab(7.8, 8.2, 1.5, 1.52, .5, 2.65, "#b07a4a"), slab(10.7, 13.2, -.05, 0, .1, 2.35, "#4a322c", pattern="timber")]
    b += [slab(4.5, 10.1, -.35 * k - .02, 1.6 if not k else -.35 * k + .33, 0, .5 - .16 * k, "#a5a198") for k in range(3)] + [shrub(12.4 + .5 * k, -4.6 - .5 * (k % 3), .7, .5, "#8a9a5c", "#e8e8e0") for k in range(6)] + clump(2.4, -3.4, 2.0, .8, "#8a9a50", "#7a8c44") + tree(-2.6, 3.4, 3.4, .8, 4.6, ("#8aa044", "#9ab050", "#7a9040")) + [slab(1.0, 1.9, -.7, -.1, 0, .5, "#a58a6a", pattern="timber")]
    za("439564737", "Dom z białych bloczków z głębokim gankiem, ul. Zawilcowa 29", "a house of white blocks, not yet rendered in 2012, under plum-red tiles along the street: a broad gable stands on two concrete posts over a deep porch with steps, a brown garage gate at the right, a white window at the left. The later colour of the walls is not known.",
       [22.9907129, 53.8341737], 14.0, 9.7, colors(blk, plum, WHITE, "#a8a49a", chimney="#8a5a4a"), 4.35, [flat([.2, 13.8, .2, 9.5], plum, 4.4)], b, party=False, low=[(4.52, 10.08, -1, 1.6, .05)], outer=[(3.0, 1.2, 1.1, 1.3), (6.8, 1.2, 1.1, 1.3)], rear=[(3.0, 1.8, .3, 2.1), (9.0, 1.4, 1.0, 1.4)], walls="brick", seen="the front", over=.05)
    # 24
    snow, chest, honey = "#ecebe7", "#5f3a34", "#cfa468"
    t, low = tent(9.3, 10.4, (5.2, 8.3), (4.3, 4.3), snow, chest, "#7a5040", at=1.1, front=.8, over=(.85, .75), out=.9, back=.4, low=3.43)
    b = t + saddle(8.8, 12.8, 0, 4.6, 9.3, 3.5, 6.75, 3.5, 3.2, snow, chest, .6, (0, .5)) + [sheet(4.6, 9.3, -.6, 1.4, 2.95, 4.35, chest, over=0), slab(4.6, 13.2, -.68, -.6, 2.85, 3.05, "#4a2e2a"), slab(4.7, 8.85, 1.94, 2.0, .3, 3.1, honey, pattern="brick"), slab(4.6, 4.72, .8, 2.0, .3, 3.1, honey, pattern="brick")]
    b += windows([(3.3, 1.35, 1.2, 2.5, 2)], choc, .8) + windows([(4.1, .8, 4.55, 5.65, 1), (5.45, .8, 4.55, 5.65, 1), (6.75, .8, 4.55, 5.65, 1)], choc, .8) + [slab(6.0, 7.05, 1.86, 1.94, .55, 2.6, "#6d3a2c"), slab(6.5, 6.58, 1.84, 1.86, .9, 2.3, "#a59a90"), slab(9.35, 11.75, -.05, 0, .05, 2.15, "#6d382c", pattern="timber")] + windows([(8.05, .55, 1.3, 2.5, 1)], choc, 1.94)
    b += [slab(4.7, 9.0, .0, 2.0, 0, .55, "#c08a5a", pattern="brick"), *(slab(5.4, 7.6, -.3 * (k + 1), -.3 * k, 0, .42 - .14 * k, "#8f4a3a") for k in range(3)), slab(4.7, 5.35, -.1, .15, 0, 1.05, honey, pattern="brick"), slab(7.65, 9.3, -.1, .15, 0, 1.05, honey, pattern="brick"), slab(1.1, 4.7, .77, .8, 0, .35, honey, pattern="brick"), slab(9.0, 12.8, -.02, 0, 0, .35, honey, pattern="brick")]
    b += flank(left(10.4), 4.4, 7.0, 2.8, 3.6, 5.6, 6.8, snow, chest) + window_on(left(10.4), 5.7, 1.4, .5, 2.6, choc) + window_on(left(10.4), 5.7, 1.0, 4.3, 5.5, choc) + [slab(-2.2, 1.05, 3.6, 7.6, 0, .4, "#a5683a"), *grid(((-2.15, 7.6), (-2.15, 3.6)), 0, 4.0, .4, .9, "boards", "#a5683a")]
    b += window_on(side(12.8, 9.3), 2.6, 1.0, 1.4, 2.4, choc) + window_on(side(12.8, 9.3), 4.6, 1.1, 4.3, 5.5, choc) + [slab(-6.6 + .95 * k, -5.68 + .95 * k, .6, 1.4, 0, 1.5 - .1 * (k % 2), ("#a5825a", "#b8956a", "#96744e")[k % 3], pattern="timber") for k in range(5)] + lane((14.3, 9.0), (14.3, -4.0), "mesh", "#4a7a58", None, None, 1.15, 2.6)
    za("439564715", "Biały dom z miodową cegłą przy wejściu, ul. Zawilcowa 24", "a white house with a steep gable to the street under chestnut-brown tiles: three small windows in the gable, below them a skirt of roof that runs on over the garage wing and shelters a porch lined with honey-yellow brick; red-brown steps between brick parapets, brown windows, a timber deck on the left, a long stack of firewood.",
       [22.9915247, 53.8343242], 12.8, 10.4, colors(snow, chest, choc, honey, chimney="#9a4a3a"), 3.45, [flat([1.3, 9.1, 2.1, 10.2], chest, 3.62), flat([9.3, 12.6, .3, 9.1], chest, 3.5)], b, party=False, low=[(4.7, 8.85, -1, 1.98, .05), (-1, 1.08, -1, 12, .05)], chimneys=[(6.4, 5.4, 9.2), (10.6, 5.0, 7.6)], outer=(), rear=[(3.4, 1.8, .4, 2.1, choc), (7.0, 1.2, 1.1, 1.3, choc)], seen="the front and the right side", over=.05)
    # 22
    chalk, peat, rustw = "#dddcd8", "#4c4038", "#6a3a28"
    b = villa(0, 13.2, 0, 11.1, 4.4, 8.6, peat, gap=(4.9, 8.4), dm=.1) + [slab(4.6, 8.8, -.01, 1.05, 3.3, 4.4, chalk)] + gablet(5.05, 8.25, -.05, 4.4, 3.3, 5.9, 7.6, chalk, peat, over=.45, out=.6) + [arch(6.0, 7.45, 3.5, 5.75, rustw, -.05), arch(6.12, 6.68, 3.6, 5.55, "#4d575c", -.08), arch(6.77, 7.33, 3.6, 5.55, "#4d575c", -.08)] + basket(6.7, -.05, 1.35, .95, 3.3, "#33302e", "#e4e2de")
    b += windows([(3.3, 1.25, 1.3, 2.55, 2), (5.05, .45, 1.9, 2.75, 1)], "#7a4430") + [slab(4.6, 8.8, .95, 1.05, .5, 3.4, "#cfcdc8"), slab(6.0, 7.4, .87, .95, .55, 2.7, "#5a2c24"), slab(6.68, 6.72, .85, .87, .6, 2.7, "#3a1c18"), slab(9.9, 12.7, -.05, 0, .05, 2.45, "#6d4434", pattern="timber")]
    b += [slab(4.4 + .12 * k, 9.0 - .12 * k, -1.7 + .34 * k, -1.36 + .34 * k + (1.4 if k == 4 else 0), 0, .11 + .11 * k, "#a8a6a0") for k in range(5)] + [slab(0, 4.4, -.03, 0, 0, .3, "#b5b3ad"), slab(9.0, 13.2, -.03, 0, 0, .3, "#b5b3ad")] + spruce(-1.0, -1.4, 1.9, 2.2, "#5a7a50") + [slab(2.2, 2.35, -.12, 0, .3, 4.3, "#8a8a86")]
    b += [sheet(12.1, 13.0, 3.2, 4.4, 5.0, 5.4, peat, over=0), *lane((-1.4, -3.4), (-1.4, 8.0), "mesh", "#4a7a58", None, None, 1.15, 2.6)] + [q for t in (1.4, 3.0) for q in tree(t, -5.6, 1.1, .5, 2.4, ("#7a9048", "#8aa050", "#6d843c"), "#8a7a64")]
    za("439564786", "Jasny dom z łukowym oknem nad wejściem, ul. Zawilcowa 22", "a pale house under a hipped roof of dark brown tiles, not yet painted in 2012: in the middle a gabled dormer with a round-headed french window and a bowed balcony of black iron over a recessed dark red door, five broad concrete steps, a brown garage gate at the right.",
       [22.9918335, 53.8342811], 13.2, 11.1, colors(chalk, peat, "#7a4430", "#b5b3ad", chimney="#9a5a44"), 4.35, [flat([.2, 13.0, 1.2, 10.9], peat, 4.4)], b, party=False, low=[(4.62, 8.78, -1, 1.04, .05)], chimneys=[(4.2, 4.4, 9.0)], outer=[(3.0, 1.2, 1.2, 1.3, "#7a4430"), (7.6, 1.2, 1.2, 1.3, "#7a4430")], rear=[(3.2, 1.8, .4, 2.1, "#7a4430"), (9.0, 1.4, 1.1, 1.4, "#7a4430")], facades=dict(left=holes((3.4, 1.2, 1.2, 1.3, "#7a4430"), (7.4, 1.2, 1.2, 1.3, "#7a4430"))), seen="the front", over=.05)
    # 25
    white, taupe, mist, black, wood = "#e6e7e6", "#8f877e", "#a3b1b8", "#3a3c44", "#a5582c"
    b = [slab(6.6, 12.2, -.02, .4, .35, 3.35, white), slab(15.5, 21.0, -.02, .4, .35, 3.35, white), slab(6.6, 21, -.01, 0, 0, .35, mist), slab(12.25, 15.45, .28, .3, .35, 3.4, mist)] + gablet(12.25, 15.45, -.1, 5.0, 3.3, 6.0, 7.75, taupe, black, over=.1, out=.15)
    b += windows([(13.85, 1.9, 3.65, 5.75, 2)], wood, -.1) + deck(12.5, 15.2, 3.5, -1.15, -.1, "iron", "#2c2c30", "#9a948c", 1.0) + windows([(8.1, 1.75, 1.2, 2.75, 2), (18.6, 2.0, 1.2, 2.85, 2)], wood, -.02) + [slab(13.0, 14.6, .22, .28, .4, 2.6, wood), slab(13.78, 13.82, .2, .22, .4, 2.6, "#6d3a20"), *(slab(12.55 + 2.5 * k, 12.7 + 2.5 * k, .1, .28, 1.7, 2.0, "#33333a") for k in (0, 1))]
    b += [slab(0, 7.4, 1.36, 1.4, 3.45, 3.75, "#b5bcc0"), slab(1.1, 5.4, 1.33, 1.4, .05, 2.5, "#4c5462", pattern="timber"), slab(12.4, 15.3, -.9, .3, 0, .3, "#a5a29c"), sheet(17.0, 17.9, 2.4, 3.4, 6.35, 7.0, "#c8d4da", over=0, thick=.1), sheet(18.1, 19.0, 2.4, 3.4, 6.35, 7.0, "#c8d4da", over=0, thick=.1)]
    split = ("#8a8784", "#9a9793", "#7a7774", "#a5a19c")
    b += [q for a, z, h_ in ((4.6, 11.4, 1.75), (11.4, 12.9, 1.75), (13.9, 21.4, 1.55), (22.6, 26.0, 1.6)) for q in rubble(((a, -6.6), (z, -6.6)), 0, z - a, 0, h_, "#77736f", split, size=.3, out=.12) + [slab(a, z, -6.55, -6.3, 0, h_, "#8a8784"), slab(a - .05, z + .05, -6.76, -6.25, h_, h_ + .1, "#75716d")]]
    b += lane((12.9, -6.5), (13.9, -6.5), "slats", "#2c2c32", None, None, 1.5, 1.0) + [slab(15.4, 18.4, -6.62, -6.58, 1.12 + .13 * k, 1.17 + .13 * k, "#2c2c32") for k in range(3)] + lane((21.4, -6.5), (22.6, -6.5), "slats", "#2c2c32", None, None, 1.5, 1.2) + thujas(22.0, 23.0, -4.6, 1.5, 1, ("#4a7038",), .9) + thujas(23.4, 23.5, -3.0, 1.6, 1, ("#4a7038",), .9) + thujas(24.0, 24.1, -1.2, 1.6, 1, ("#4a7038",), .9) + clump(5.4, -.6, 1.3, 1.2, "#5a7f3c", "#8a9a44") + thujas(10.4, 10.5, -.9, 1.0, 1, ("#6d9a44",), .7) + clump(-2.6, -3.0, 1.6, 1.0, "#8a7a4a", "#7a9048")
    za("439564726", "Biało-popielaty dom z taupe'owym szczytem i murkiem, ul. Zawilcowa 25", "a low villa under a hipped roof of glazed black tiles: white wall panels on a blue-grey ground, in the middle a taupe bay with its own gable, an orange-brown french window on a black balcony over the front door, at the left a flat garage in blue-grey with a slate gate; a wall of split grey blocks with black rails along the pavement.",
       [22.9914239, 53.8341152], 21.0, 12.3, colors(mist, black, wood, mist, chimney="#6d6860"), 4.6, [hipped([6.6, 21.0, 0, 12.2], 4.65, 8.5, black, taupe)], b + [slab(6.6, 21.0, -.012, 0, 3.4, 4.55, taupe), slab(-.15, 7.5, 1.25, 8.35, 3.7, 3.82, "#8a8d90")], party=False, low=[(-1, 6.58, -1, 1.38, .05), (-1, 6.58, 1.38, 8.2, 3.7)], chimneys=[(17.0, 5.6, 9.2)], outer=[(3.0, 1.6, 1.0, 1.6, wood), (7.4, 1.6, 1.0, 1.6, wood)], rear=[(9.6, 2.4, .3, 2.2, wood), (14.6, 2.4, .3, 2.2, wood)], facades=dict(left=dict(plain=True)), seen="the front", over=.65)


def on_all(line, spec, frame, t):
    """Windows on the left side of a part that stands at t: (s, width, sill, head)."""
    line = tuple((t, d) for _, d in line)
    return [q for s, w, a, z in spec for q in window_on(line, s, w, a, z, frame, across=1)]


def zawilcowa_east(street):
    """From the crossing with Arnikowa to the end of the street, photographed in September 2024."""
    za = street("ulica Zawilcowa", "2024-09")
    choc, black = "#4a342c", "#2a2a2c"
    # 23
    ivory, moss, fern = "#ece3c8", "#3d423c", "#3f5a48"
    t, low = tent(6.2, 5.2, (3.05, 7.75), (4.3, 4.2), ivory, moss, "#c8b890", over=(.75, .65), out=.85, back=1.2, low=3.9, verge=fern)
    b = t + saddle(0, 10.6, 5.0, 9.4, 13.7, 4.5, 8.35, 4.3, 4.0, ivory, moss, .7, (.6, .5)) + [face(((0, -.02), (30, -.02)), [(1.55, 5.95), (4.55, 5.95), (3.05, 7.55)], "#d8c898", out=.02)] + [slab(1.4, 4.7, -.12, -.04, 5.85, 6.0, fern), slab(2.98, 3.12, -.12, -.04, 6.0, 7.5, fern), face(((0, -.04), (30, -.04)), [(2.95, 6.0), (3.1, 6.0), (2.3, 6.85), (2.18, 6.75)], fern, out=.07), face(((0, -.04), (30, -.04)), [(3.0, 6.0), (3.15, 6.0), (3.92, 6.75), (3.8, 6.85)], fern, out=.07)]
    b += windows([(3.05, 1.35, 4.25, 5.5, 2), (3.9, .9, 1.2, 2.3, 1)], WHITE) + windows([(8.6, .75, 1.1, 2.3, 1)], WHITE, 5.0) + [slab(7.0, 7.85, 4.93, 5.0, .3, 2.4, "#b5813c"), slab(6.4, 8.2, 4.0, 5.0, 0, .3, "#a8746a"), slab(10.0, 10.1, 4.9, 5.0, .2, 4.0, "#6a6d6a")]
    b += thujas(1.35, 1.45, -1.6, 2.9, 1, ("#33502f",), 2.0) + thujas(-3.6, -3.5, -2.2, 3.0, 1, ("#4a6a38",), 1.8) + clump(-1.0, -3.0, 2.4, 1.5, "#8aa050", "#b5a878") + clump(5.6, -3.2, 5.0, 2.4, "#6d9a40", "#7aa84a") + clump(1.8, -4.6, 1.8, 2.0, "#6d9a40", "#8aa850") + clump(9.6, 1.2, 1.4, 1.3, "#7a9a44", "#c85a6a")
    b += lane((-6.0, -5.2), (9.2, -5.2), "pales", "#2f3a36", None, None, 1.35, 2.2) + [slab(-4.4, -.3, 2.4, 6.4, 2.35, 2.5, "#6d4a34"), *posts((-4.3, -.6), 2.5, 2.35, "#6d4a34", .15), *posts((-4.3, -.6), 6.1, 2.35, "#6d4a34", .15), *(slab(-4.3, -.5, 6.2, 6.26, .2 + .3 * k, .4 + .3 * k, "#7a5238") for k in range(7))]
    za("439564854", "Kremowy dom z zielonym ryglem w szczycie, ul. Zawilcowa 23", "a cream house under almost black tiles, its steep gable to the street framed in dark green: over the upper window a field of pale boards with green timbers, at the right a lower front with a honey-coloured door; a round dark thuja against the wall, a brown pergola, shrubs behind black-green pales.",
       [22.9929338, 53.8339450], 10.6, 13.7, colors(ivory, moss, WHITE, "#b5a98c", chimney="#9a5a44"), 3.95, [flat([.2, 10.4, 5.2, 13.5], moss, 4.0), flat([.1, 6.1, .1, 5.2], moss, 4.0)], b, party=False, low=[(6.22, 12, -1, 4.98, .05)], outer=(), chimneys=[(5.4, 10.2, 9.2)], rear=[(3.0, 1.8, .3, 2.2), (7.6, 1.4, 1.0, 1.4)], seen="the front", over=.05)
    # 19
    stone, coal, oak = "#d2cbb8", "#4a4a4c", "#5a3a28"
    t, low = tent(10.4, 8.9, (5.2, 9.15), (4.3, 4.25), stone, coal, "#6d5a48", over=(.6, .6), out=.7, back=.5, low=3.9)
    b = t + windows([(4.4, 1.3, 4.7, 6.5, 2), (2.7, 1.5, 1.2, 2.6, 2), (6.4, .9, 4.7, 6.5, 1), (7.4, 1.4, 1.2, 2.6, 2)], choc) + deck(1.6, 8.6, 4.35, -1.1, 0, "boards", oak, "#4a3428", 1.0) + [slab(1.6, 8.6, -1.12, -1.06, 4.4, 5.3, oak, pattern="timber_upright")]
    L = left(8.9)
    b += window_on(L, 6.1, 1.6, 1.3, 2.6, choc) + window_on(L, 3.3, 1.1, 1.5, 2.6, choc) + window_on(L, 7.6, .9, 1.3, 2.6, choc) + [sheet(-6.6, -.1, 1.0, 7.6, 2.45, 2.55, "#c5c4bf", over=0, thick=.09), *(slab(-6.5 + .5 * k, -6.4 + .5 * k, 1.0, 7.6, 2.59, 2.63, "#a5a5a2") for k in range(13)), *posts((-6.5, -3.4), 1.1, 2.5, oak), *posts((-6.5, -3.4), 7.4, 2.5, oak)]
    b += flank(side(10.4, 8.9), 3.2, 5.8, 3.4, 3.95, 7.2, 8.2, stone, coal) + thujas(11.4, 14.6, -1.0, 4.6, 3, ("#3f5a34", "#4a6438"), 1.5) + dish(5.4, .3, 9.7, .35)
    b += lane((-14.4, 1.4), (-4.8, -6.6), "slats", "#4a2c28", None, None, 1.75, 2.6) + lane((-4.8, -6.6), (4.4, -14.2), "pales", "#4a3230", None, None, 1.55, 2.4) + [q for k in range(5) for q in clump(-11.6 + 2.0 * k, .2 - 1.7 * k, 1.5, 1.7, ("#8aa850", "#a8a044", "#7a9a48")[k % 3], "#6d9040")] + tree(-9.4, 2.6, 3.0, 1.4, 4.8, ("#7aa03c", "#8ab048", "#a8b04a"))
    za("629977967", "Beżowy dom z balkonem z desek za brązowym parkanem, ul. Zawilcowa 19", "a tall house turned with its corner to the street: beige render, a steep roof of glazed dark tiles, in the north-western gable a balcony closed with dark boards, brown windows; before it a flat shelter of corrugated sheet and a fence of level red-brown slats going over into old pales, young ailanthus trees along it.",
       [22.9934463, 53.8338363], 10.4, 8.9, colors(stone, coal, choc, "#a59a88", chimney="#8a5a4a"), low, [flat([.3, 10.1, .3, 8.6], coal, low + .05)], b, party=False, chimneys=[(5.6, 4.8, 9.9)], outer=(), rear=[(3.0, 1.4, 1.2, 1.4, choc), (7.0, 1.4, 1.2, 1.4, choc), (5.2, 1.4, 4.8, 1.4, choc)], seen="the gable and the north-eastern side above the fence", over=.05)
    # 8
    cream, steel, amber, bronze = "#ebe0c2", "#48606c", "#b0602c", ("#9a7a4a", "#86683e", "#ad8d58", "#74582f")
    t, low = tent(8.1, 6.2, (4.4, 7.95), (4.1, 4.2), cream, steel, "#e4ddcc", over=(.8, .8), out=1.1, back=0, low=3.8)
    b = t + broken(0, 12.0, 0, 7.9, .1, 0, 4.5, 10.5, 4.45, 8.45, 3.6, 3.5, cream, steel, .8, (.7, .8)) + windows([(4.2, 2.0, 3.55, 5.6, 3)], amber) + windows([(3.3, 1.6, 1.15, 2.55, 2)], amber) + deck(2.6, 6.8, 3.35, -1.15, 0, "iron", "#3a3634", "#e4dcc4", 1.0)
    b = [q for q in b] + [slab(5.3, 11.9, 1.2, 1.3, 0, 3.6, "#9a7a4a")] + rubble(((5.3, 1.2), (8.6, 1.2)), .02, 3.28, 0, 3.4, "#7a6240", bronze, size=.3, out=.03) + rubble(((7.5, 0), (8.1, 0)), 0, .6, 0, 3.4, "#7a6240", bronze, size=.3, out=.03) + [slab(5.6, 6.7, 1.08, 1.17, .1, 2.35, "#a5522c"), slab(8.7, 11.4, -.06, 0, .05, 2.35, amber, pattern="timber"), slab(9.8, 10.1, -.5, 0, 2.7, 2.95, "#2c2c2e")]
    b += [q for t_ in (2.35, 4.25) for q in rubble(((t_, 0), (t_ + .25, 0)), 0, .25, 1.0, 2.7, "#7a6240", bronze, size=.3, out=.03)] + lane((-1.6, -8.2), (13.6, -8.2), "iron", "#3a3a3c", "#8d8f92", ("#a5a29a", .25), 1.7, 3.9, "#7a7c80", wide=.3) + [slab(-1.6 + .17 * k, -1.55 + .17 * k, -8.23, -8.17, 1.7, 1.82, "#c8a85a") for k in range(90)]
    b += clump(-.4, -3.4, 2.6, 2.6, "#6d9040", "#7aa04a") + [slab(1.4, 4.6, -4.2, -2.4, 0, .4, "#7a9a48", shape="bush", top="#c84a3c"), slab(5.4, 6.8, -1.4, -.9, 0, .5, "#6d4430"), slab(-.2, 13, -8.0, -5.0, 0, .05, "#a59a92"), slab(8.4, 12.0, -5.0, 0, 0, .05, "#a59a92")] + tree(13.6, 1.0, 3.6, 1.2, 5.4, ("#6d9048", "#7aa050", "#5f8040")) + tree(14.4, -4.4, 1.6, .8, 3.2, ("#7a9048", "#8aa050", "#6d843c"))
    za("629977968", "Kremowy dom pod stalowym dachem, z kamieniem przy wejściu, ul. Zawilcowa 8", "a cream house under steel-blue sheet tiles: a wide gable to the street with a balcony of wrought iron before an amber-brown french window, beside it a recess and the garage front faced in ochre and brown stone, an amber garage gate under a small black lamp; iron pales with gilt tips between grey posts, a round bed of red flowers.",
       [22.9944317, 53.8344265], 12.0, 10.5, colors(cream, steel, amber, "#9a7a4a", chimney="#8a6a4a"), 3.55, [flat([.2, 11.8, .2, 10.3], steel, 3.6)], b, party=False, low=[(5.3, 7.5, -1, 1.28, .05)], chimneys=[(3.4, 5.4, 9.2)], outer=[(3.4, 1.0, 1.2, 1.3, amber), (7.4, 1.0, 1.2, 1.3, amber)], rear=[(3.0, 1.8, .3, 2.1, amber), (8.4, 1.4, 1.0, 1.4, amber)], facades=dict(left=holes((3.4, 1.2, 1.1, 1.3, amber), (7.4, 1.2, 1.1, 1.3, amber))), seen="the front and the left side from a distance", over=.05)
    # the pair
    def half(way, name, what, anchor, mirror, w, wall, roof, frame, b, rail, **more):
        g = 4.05                                                              # from the party wall: the loggias up to g, then the plain bay
        b = b + broken(0, w + 1.1, 0, g, 1.3, 0, 5.4, 11.0, 6.75, 10.65, 6.8, 6.5, wall, roof, .7, (0, .35)) + [slab(.02, g, -.5, .5, 7.5, 7.68, roof), wedge(0, g, -.45, 1.4, 7.4, 7.7, 8.3, wall), sheet(0, g + .1, -.55, 1.6, 7.72, 8.45, roof, over=0), slab(0, .42, -.55, .8, 0, 7.6, wall)]
        b += [slab(.4, g, -.45, .8, y - .2, y, "#b5b2a4") for y in (2.75, 5.35)] + ([q for y in (2.75, 5.35) for q in fins(.45, g - .02, -.4, y, .95, "iron", "#2c2c2e")] if rail else [slab(.4, g, -.46, -.4, y, y + .12, "#a59f90") for y in (2.75, 5.35)])
        b += [slab(w + .85, w + 1.15, .1, .4, 0, 6.6, wall)] + [slab(w, w + 1.1, .1 + .55 * k, .65 + .55 * k, 0 if k < 1 else .42 * k - .3, .42 * (k + 1), "#4f6f58" if rail else "#8f8a7c") for k in range(7)] + [slab(w, w + 1.1, 3.95, 8.6, 2.75, 2.94, "#a5a294")] + grid(((w + 1.08, 4.0), (w + 1.08, 8.6)), 0, 4.6, 2.94, .95, "iron", "#2c2c2e")
        b += [slab(w + .98, w + 1.02, .1 + .55 * k, .14 + .55 * k, .42 * (k + 1), .42 * (k + 1) + .95, "#2c2c2e") for k in range(7)] + window_on(((w, 0), (w, 11.0)), 7.0, 1.0, 3.2, 5.0, frame, across=1) + [sheet(5.2, 6.1, 2.0, 2.9, 8.25, 8.9, "#a5b0b4", over=0, thick=.1)]
        za(way, name, what, anchor, w, 11.0, colors(wall, roof, frame, "#8a8a7c", chimney="#8a5a4a"), 6.55, [flat([.1, w - .1, .3, 10.8], roof, 6.6)], b, mirror=mirror, low=[(-1, g, -1, .78, .05)], outer=(), chimneys=[(.9, 5.0, 11.6)], rear=[(2.0, 1.6, 3.2, 1.4), (6.0, 1.4, 3.2, 1.4), (4.0, 1.4, 6.0, 1.2), (2.0, 1.6, .5, 1.6), (6.0, 1.2, .8, 1.2)], over=.05, **more)

    sage, olive = "#a3b592", "#5a5f58"
    b = windows([(5.95, 1.6, 3.3, 4.75, 2), (5.6, 1.1, .75, 1.75, 2)], WHITE) + windows([(1.95, 2.5, .4, 1.95, 4)], WHITE, .8) + windows([(1.8, 2.2, 2.85, 4.75, 3), (1.8, 2.2, 5.45, 7.0, 3)], WHITE, .8) + [slab(.4, 8.4, -.03, 0, 0, .4, "#3f6a4c")]
    b += spruce(4.4, -2.6, 2.4, 3.2, "#5a7a60")
    b += lane((-.1, -5.6), (12.6, -5.6), "iron", "#33302f", None, ("#8f8a82", .2), 1.35, 2.7) + thujas(9.8, 15.4, -4.6, 2.6, 7, ("#456a34", "#3f6030"), 1.5)
    half("237779779", "Zielona połowa bliźniaka z balkonami, ul. Zawilcowa", "the left half of a pair, in sage green on a dark green foot: beside the party wall two loggias one over the other with black iron, below them a white four-part door, then a plain bay; the steep brown-grey roof runs on over an outside stair with a landing and a pillar; a blue spruce, a tall thuja hedge, iron along the pavement.",
         [22.9947575, 53.8342867], True, 8.5, sage, olive, WHITE, b, True, seen="the front and the left side")
    b = windows([(5.65, 1.7, 3.3, 4.75, 2), (5.9, 1.5, .75, 1.8, 2)], WHITE) + windows([(1.9, 2.3, 2.95, 4.75, 3), (1.9, 2.1, 5.6, 6.95, 3)], WHITE, .8) + [slab(.75, 3.7, .74, .8, .05, 2.15, "#77756f", pattern="timber_upright"), slab(2.4, 3.6, -1.6, -.6, 0, .9, "#a8a294", shape="bush")]
    b += lane((.35, -4.4), (13.4, -4.4), "iron", "#33302f", None, ("#8f8a82", .2), 1.35, 2.7) + [slab(1.5, 2.3, -5.3, -4.7, 0, 1.6, "#c8c5ba")] + clump(11.2, -3.0, 4.0, 2.4, "#8aa050", "#7a9048")
    half("439564700", "Beżowa połowa bliźniaka, ul. Zawilcowa", "the right half of the same pair in worn beige render: its loggias have only bare concrete edges, a grey garage gate below, plain white windows, the same roof over an outside stair and a pillar at the right.",
         [22.9946549, 53.8342432], False, 8.2, "#c5bb9c", olive, WHITE, b, False, seen="the front")
    # 1
    rosy, tile, iron = "#d8a498", "#6d4038", "#5a2a26"
    t, low = tent(5.8, 8.6, (2.9, 8.75), (6.0, 6.0), rosy, tile, "#8a5a48", over=(.85, .5), out=1.0, back=.4, low=5.5, verge="#7a3a30")
    b = t + saddle(5.5, 9.8, 2.2, 5.0, 7.8, 5.6, 8.65, 5.6, 5.3, rosy, tile, .5, (0, .5)) + windows([(2.75, 1.7, 5.45, 7.0, 2), (1.95, 1.7, 3.1, 4.45, 2)], "#5a3a30") + deck(.0, 5.6, 5.2, -1.0, 0, "iron", iron, rosy, .95) + deck(2.6, 5.75, 2.45, -1.1, 0, "iron", iron, rosy, .95) + pots(2.7, 5.7, -1.2, 3.05, 8, "#8a5a9a", "#a878b0") + pots(3.0, 5.6, -.6, .9, 2, "#8a5a9a", "#a878b0")
    b += flight(-1.0, 2.6, .2, 2.45, -1.1, -.15, "#a87a70", 10, iron) + [slab(4.45, 5.4, -.07, 0, 2.5, 4.6, "#4a2a22"), slab(3.9, 4.95, -.07, 0, .1, 2.0, "#4a2a22"), slab(6.2, 8.4, 2.12, 2.2, .05, 2.3, "#3f2c28", pattern="timber_upright"), slab(5.9, 9.4, 1.7, 2.2, 2.5, 2.7, "#c08a80"), slab(5.82, 5.92, -.05, .1, .1, 5.6, "#4a2c28")]
    b += [slab(10.4, 14.6, 1.0, 4.6, 2.45, 2.6, "#6d3a30"), *posts((10.5, 14.4), 1.1, 2.45, "#5a3a2c"), *(on(((10.6, -.4), (14.8, -.4)), .1 * (j % 2), 4.0 - .25 * (j % 3), .1 + .27 * j, .33 + .27 * j, ("#c8b898", "#a58a68", "#d5c8ac")[j % 3], out=.5, near=-1.4) for j in range(6))]
    b += lane((-6.8, -3.85), (-1.2, -5.85), "iron", iron, None, ("#a59a90", .2), 1.4, 2.0) + lane((-1.2, -5.85), (11.2, -6.0), "iron", iron, None, ("#a59a90", .2), 1.4, 2.3) + [slab(t_ - .15, t_ + .15, d - .1, d + .1, 0, 1.6, "#6d3028") for t_, d in ((-6.8, -3.85), (-4.0, -4.85), *((-1.2 + 2.48 * k, -5.85 - .03 * k) for k in range(6)))] + clump(-.6, -3.4, 2.6, 1.9, "#8aa040", "#7a9a40") + clump(-3.6, -2.6, 5.0, 4.6, "#6d9a3c", "#7aa844") + tree(-1.2, -4.6, .9, .8, 2.6, ("#8a6a5a", "#7a5a4c", "#9a7a64"), "#6d5040") + [slab(2.0, 8.6, -6.0, -.2, 0, .05, "#a87468")]
    za("237779754", "Różowy dom z petuniami na schodach, ul. Zawilcowa 1", "a tall pink house with a steep gable to the street under red-brown tiles: a balcony of dark red iron across the whole gable, below it a landing hung with violet petunias at the head of an outside stair, dark doors on both floors; a lower wing with a garage at the right, a stack of birch logs, red-brown iron along the pavement.",
       [22.9949837, 53.8344333], 9.8, 8.6, colors(rosy, tile, "#5a3a30", "#b58a80", chimney="#a8543c"), 5.45, [flat([.2, 5.6, .2, 8.4], tile, 5.5), flat([5.8, 9.6, 2.4, 7.6], tile, 5.5)], b, party=False, low=[(5.82, 12, -1, 2.18, .05)], chimneys=[(5.0, 4.6, 9.8)], outer=[(4.6, 1.0, 3.2, 1.3, "#5a3a30")], rear=[(2.0, 1.4, 3.2, 1.4), (7.6, 1.4, 3.2, 1.4), (2.0, 1.4, .8, 1.3)], seen="the front", over=.05)
    # 1A
    pale, brun, pecan = "#e0ddd2", "#4c423e", "#a5602f"
    b = broken(0, 15.7, 5.8, 10.7, .1, 0, 4.5, 8.4, 4.35, 7.9, 4.5, 3.93, pale, brun, .75, (.7, .6)) + gablet(5.8, 10.7, -.35, 4.2, 3.0, 5.35, 7.35, pale, brun, over=.55, out=.7) + windows([(8.25, 1.75, 3.95, 5.35, 2)], pecan, -.35) + [slab(5.8, 10.7, .85, .9, .2, 3.05, "#5a3028", pattern="timber_upright")]
    b += [slab(a, a + .3, -.35, -.05, 0, 3.0, "#5a3028") for a in (5.8, 10.4)] + [slab(9.0, 9.95, .77, .85, .3, 2.5, pecan), slab(9.95, 10.35, .79, .85, .3, 2.5, "#5a6468"), slab(5.8, 10.7, -.9, .9, 0, .28, "#a5988c")] + windows([(7.6, .7, 1.4, 2.2, 1)], WHITE, .85) + windows([(4.6, .7, 1.45, 2.5, 1), (13.2, 1.35, 1.1, 2.65, 2)], choc) + [slab(.75, 3.55, -.06, 0, .05, 2.45, "#a5653a", pattern="timber"), slab(.0, .1, -.12, 0, .1, 4.2, "#33302f"), slab(15.55, 15.65, -.12, 0, .1, 4.2, "#33302f")]
    b += [face(((6.4, -.36), (7.6, -.75)), [(0, 2.75), (.95, 2.55), (.95, 2.85), (0, 3.05)], "#ecebe8", out=.02), face(((6.4, -.36), (7.6, -.75)), [(0, 2.45), (.95, 2.25), (.95, 2.55), (0, 2.75)], "#c83a3a", out=.02)]
    b += lane((-5.0, -4.6), (17.0, -4.6), "iron", black, None, ("#8f8a84", .15), 1.55, 2.6) + clump(3.4, -1.4, 1.6, 2.0, "#6d9048", "#7aa050") + thujas(-3.6, -3.5, -2.0, 2.4, 1, ("#4a7a38",), 1.4) + [slab(-2.0, .4, -3.2, -2.0, 0, 1.3, "#c8c8c6")] + clump(18.6, -1.0, 3.4, 2.4, "#6d9a40", "#7aa84a")
    za("629977969", "Jasny dom z brązowym gankiem i flagą, ul. Zawilcowa 1A", "a pale house under dark brown tiles along the street: in the middle a gable on two brown posts over a recessed porch lined with dark red-brown boards, a small flag beside it, a garage with a pecan-brown gate at the left; brown windows, black iron before a paved forecourt.",
       [22.9953576, 53.8345142], 15.7, 8.4, colors(pale, brun, choc, "#a5a094", chimney="#8a4a38"), 3.95, [flat([.2, 15.5, .2, 8.2], brun, 4.0)], b, party=False, low=[(5.82, 10.68, -1, .88, .05)], chimneys=[(5.0, 4.8, 8.6)], outer=[(2.6, 1.2, 1.1, 1.4, choc), (4.2, 1.4, 4.6, 1.4, choc)], rear=[(4.0, 2.0, .3, 2.1, choc), (11.0, 1.4, 1.0, 1.4, choc)], seen="the front", over=.05)
    # 2
    white, red = "#e9e8e3", "#a83a34"
    b = saddle(0, 9.1, 0, 2.1, 4.1, 5.0, 6.75, 5.0, 4.8, white, red, .5, (.4, .4)) + [body([(0, 4.8), (6.1, 4.8), (6.1, 5.3), (.9, 6.8), (0, 6.5)], 4.1, 10.2, white), pitch(-.4, 6.35, .9, 6.85, 4.0, 10.6, red), pitch(.9, 6.85, 6.6, 5.2, 4.0, 10.6, red)]
    b += [q for t_ in (6.4,) for q in (sheet(t_, t_ + .9, .4, 1.4, 5.55, 6.35, "#3a3a40", over=0, thick=.1),)] + windows([(3.0, 1.4, 1.2, 2.5, 2), (6.2, 1.2, 1.2, 2.5, 2)], WHITE) + [slab(8.95, 9.05, -.1, 0, .1, 4.8, "#5a3a34")]
    b += spruce(-1.6, -3.2, 5.8, 9.6, "#6d837c") + spruce(4.6, -2.8, 3.5, 9.0, "#6a807a") + tree(2.4, -5.4, 2.0, .3, 4.4, ("#8aa83c", "#9ab848", "#7a9a38")) + lane((-7.0, -6.3), (11.8, -6.3), "mesh", "#5f5f60", None, ("#b5b0a5", .3), 1.4, 2.9) + [slab(-7.0 + .2 * k, -6.985 + .2 * k, -6.32, -6.28, .3, 1.4, "#6a6a6c") for k in range(94)] + [slab(-8.2, -7.0, -6.6, -6.0, 0, 1.6, "#b04e38", pattern="brick")]
    za("237779760", "Biały dom pod czerwoną dachówką za srebrnymi świerkami, ul. Zawilcowa 2", "a white house under low red tiled roofs, its blind end wall to the yard; two silver spruces cover most of the front, so its windows are guessed; wire mesh on a low concrete wall between brick piers.",
       [22.9956276, 53.8347569], 9.1, 10.2, colors(white, red, WHITE, "#c5c2ba", chimney="#4a4644"), 4.75, [flat([.1, 9.0, .1, 4.0], red, 4.8), flat([.1, 6.0, 4.0, 10.1], red, 4.8)], b, party=False, low=[(6.12, 12, 4.12, 12, .05)], outer=(), chimneys=[(2.0, 6.0, 7.6)], rear=[(3.0, 1.4, 1.2, 1.4)], seen="the right end and the roof between two spruces", over=.05)
    # the shed at the end of the street
    fence, ochre = "#7a5a48", "#8f6d52"
    b = [slab(-.1, 6.8, -.1, 7.7, 1.95, 2.1, "#5a5f60"), slab(0, 6.7, -.03, 0, 0, 1.95, fence, pattern="timber_upright")]
    b += [q for a, z, col in ((-1.0, 1.5, ochre), (1.6, 4.1, ochre)) for q in (slab(a, z, -1.6, -1.54, .15, 1.95, col, pattern="timber"), slab(a + .5, z - .5, -1.6, -1.54, 1.95, 2.1, col), slab(a, a + .08, -1.64, -1.52, 0, 2.0, "#6d4a38"), slab(z - .08, z, -1.64, -1.52, 0, 2.0, "#6d4a38"))] + leaves(1.2, 4.2, .9, 2.3, -1.62, ("#5a7a38", "#8a4a3a", "#6d8c40")) + [slab(4.3, 4.8, -1.8, -1.3, 0, 1.8, "#b04e38", pattern="brick")]
    b += [q for a, z in ((4.9, 7.0), (7.05, 9.2)) for q in (slab(a, z, -1.58, -1.5, .1, 1.35, "#8a4636", pattern="timber"), slab(a, z, -1.56, -1.52, 1.4, 1.75, "#9a5a48"), slab(a, z, -1.6, -1.48, 1.75, 1.83, "#8a4636"))] + lane((9.4, -1.5), (20.0, -1.5), "none", "#2c2c2e", None, None, 1.7, 2.6) + [on(((9.4, -1.5), (20.0, -1.5)), 0, 10.6, .05, 1.65, "#26282a", out=.02)] + lane((-6.6, -1.6), (-1.0, -1.6), "mesh", "#5f6060", None, ("#b0aca2", .25), 1.4, 2.8)
    za("237779748", "Szopa za parkanem z krat, ul. Zawilcowa", "a low yard shed under grey sheet behind a fence of woven panels grown with vine, a brick post and a pair of red-brown gates with lattice tops; to the right the plot is closed with black netting.",
       [22.9960900, 53.8347929], 6.7, 7.6, colors(fence, "#5a5f60", choc, fence), 1.95, [flat([.1, 6.6, .1, 7.5], "#5a5f60", 1.96)], b, party=False, outer=(), walls="timber_upright", seen="the fence and the roof behind it", over=.05)
    # the plum house
    plumw, felt = "#a88a80", "#5f5a56"
    b = [body([(2.0, 0), (8.4, 0), (8.4, 4.15), (5.2, 5.25), (2.0, 4.0)], 4.4, 18.2, plumw), pitch(1.6, 3.9, 5.2, 5.3, 4.1, 18.5, felt, .12), pitch(5.2, 5.3, 8.8, 4.05, 4.1, 18.5, felt, .12)] + windows([(3.8, 1.0, 1.0, 2.35, 1), (5.2, 1.1, 3.3, 4.1, 2)], WHITE, 4.4) + [slab(4.75, 5.65, 4.34, 4.4, 3.3, 4.1, "#6d6a64"), slab(2.4, 2.75, 4.2, 4.4, 1.4, 1.8, "#a5a19a")]
    R = side(8.4, 18.2)
    b += window_on(R, 6.6, .7, 1.3, 2.5, choc, across=1) + window_on(R, 9.4, .55, 1.9, 2.5, WHITE, across=1) + [on(R, 11.4, 12.3, .1, 2.2, "#4a3a34"), slab(6.6, 7.2, 7.4, 8.0, 4.4, 5.9, "#a59a8c")] + window_on(R, 14.6, 1.0, 1.1, 2.3, WHITE)
    field = ("#948478", "#7d7670", "#a5988a", "#6d6660", "#8a7a70")
    b += lane((-2.0, -11.6), (16.4, -.75), "iron", "#3a2f2c", "#857c74", ("#857c74", .55), 1.35, 3.8, "#756a62", stone=field, wide=1.0) + [slab(12.4, 15.0, 6.0, 8.0, .1, 1.9, "#a8b0b2", pattern="timber_upright")] + clump(11.0, 8.6, 2.6, 1.3, "#6d9a40", "#7aa84a")
    za("237779625", "Śliwkowy domek za murkiem z polnych kamieni, ul. Zawilcowa", "a small old house, its low gable to the street, rendered in dull plum: one white window beside the door-less front and a little one with grey boards in the gable, more windows along the side, a flat-pitched roof; the whole plot stands behind a wall of field stones with broad piers and dark iron. The house stands a little back from the outline on the map, as the measurement shows.",
       [22.9963660, 53.8346389], 7.4, 18.2, colors(plumw, felt, WHITE, plumw), .06, [flat([2.4, 7.2, 5.0, 18.0], "#8a9a6a", .07)], b, party=False, low=[(-1, 9, -1, 20, .05)], outer=(), seen="the front and the right side", over=.02, plinth=.03)
    # 11
    bright, slate, night = "#eceae5", "#3f4348", "#2c2e34"
    b = windows([(12.6, 1.7, 1.1, 2.5, 3)], night, 5.9) + [slab(1.4, 6.0, -.05, 0, .05, 2.45, "#2e2a2c", pattern="timber"), slab(7.5, 10.0, 5.8, 5.88, .15, 3.4, "#dcd9d2"), slab(8.0, 9.0, 5.7, 5.8, .2, 2.5, "#33343a"), slab(8.42, 8.48, 5.68, 5.7, .4, 2.3, "#a8adb0"), *(slab(9.85, 10.15, .1, .4, 0, 3.6, bright) for _ in (0,)), slab(7.5, 10.3, -.1, 5.9, 0, .14, "#b0aca6"), slab(7.5, 10.0, -.02, 5.8, 3.45, 3.6, "#dcd9d2"), *(slab(t_, t_ + .14, -.12, 0, 1.7, 2.05, "#2c2c30") for t_ in (.6, 6.6))]
    b += solar(3.6, 5.6, 1.7, 2.9, 4.95, 5.85, 2, 1, "#2a3442") + hipblocks(-.0, 10.1, 0, 15.0, 3.75, 6.85, slate, over=.75)
    b += [q for a, z in ((-10.6, -8.6),) for q in (slab(a, z, -7.7, -7.3, 0, 1.85, "#d5d2cb"),)] + [slab(1.8, 5.4, -7.7, -7.3, 0, 1.85, "#d5d2cb"), slab(7.0, 14.6, -7.7, -7.3, 0, .8, "#d5d2cb"), *(slab(a, z, -7.7, -7.3, 0, 1.85, "#d5d2cb") for a, z in ((7.0, 8.4), (10.5, 11.8), (13.5, 14.8), (17.8, 18.9)))]
    b += [q for a, z, y0 in ((-8.6, 1.8, .1), (5.4, 7.0, .1), (8.4, 10.5, .8), (11.8, 13.5, .8), (14.8, 17.8, .1)) for q in (slab(a, z, -7.54, -7.46, y0, 1.8, "#3a3c42"), *(slab(a, z, -7.56, -7.54, y0 + .16 * k, y0 + .16 * k + .02, "#24262a") for k in range(1, round((1.8 - y0) / .16))))] + clump(-4.4, -2.0, 4.0, 2.0, "#b07a4a", "#7a9048") + clump(-7.4, .4, 3.4, 2.4, "#8a9a50", "#6d9048")
    za("1107489534", "Biały dom parterowy pod czterospadowym dachem, ul. Zawilcowa 11", "a new low house in white render under hipped roofs of flat graphite tiles: a wide garage wing with a dark gate stands forward, its roof runs on over the entrance, the living wing behind has one dark window in three; two solar panels; a fence of smooth pale blocks with panels and gates of level graphite slats.",
       [22.9943299, 53.8340305], 15.7, 19.2, colors(bright, slate, night, "#b5b2ac", chimney="#4a4a4e"), 3.7, [hipped([4.0, 15.7, 5.9, 14.1], 3.75, 6.7, slate, bright)], b, party=False, low=[(7.52, 17, -1, 5.88, .05), (7.32, 17, 14.12, 21, .05)], outer=[(2.4, 1.6, 1.0, 1.4, night), (5.4, 1.6, .3, 2.1, night)], rear=[(4.0, 2.2, .3, 2.1, night)], facades=dict(left=holes((5.0, 1.4, 1.1, 1.3, night), (12.0, 1.4, 1.1, 1.3, night))), chimneys=[(8.8, 9.0, 7.6)], seen="the front", over=.7)
    # the tent hall and the yard behind
    sheetg, canvas, rail_ = "#3a5a4c", "#e2e3e1", "#c8c9c6"
    b = [body([(0, 3.9), (13.8, 3.9), (13.8, 4.1), (0, 4.1)], 0, 9.5, sheetg)] + [sheet(0, 13.8, 0, 4.75, 4.15, 5.75, canvas, over=.05, thick=.06), sheet(0, 13.8, 4.75, 9.5, 5.75, 4.15, canvas, over=.05, thick=.06)] + [face(line, [(0, 4.0), (9.5, 4.0), (4.75, 5.72)], canvas, out=.02, near=-.06) for line in (((0, 9.5), (0, 0)), ((13.8, 0), (13.8, 9.5)))]
    b += [slab(t_ - .12, t_ + .12, -.1, .12, 0, 4.15, rail_) for t_ in (.12, 4.6, 9.2, 13.68)] + [slab(0, 13.8, -.03, 0, .3 + .32 * k, .33 + .32 * k, "#2f4c40") for k in range(12)] + [slab(0, 13.8, -.05, 0, 3.95, 4.2, canvas)] + window_on(((0, 9.5), (0, 0)), 6.4, .5, 4.3, 4.8, "#c89a7a", across=1) + window_on(((0, 9.5), (0, 0)), 3.4, .5, 4.3, 4.8, "#c89a7a", across=1)
    b += lane((-2.4, -5.0), (14.6, -5.0), "pales", "#4a2c2a", None, ("#8a4a38", .35), 1.6, 2.4)
    za("1223695518", "Hala namiotowa z białym dachem, ul. Zawilcowa", "a tent hall in the yard behind no. 11: dark green corrugated sheet between pale steel posts under a white canvas roof with two little openings in its gable; a fence of dark red-brown pales on a brick kerb.",
       [22.9940661, 53.8339432], 13.8, 9.5, colors(sheetg, canvas, rail_, sheetg), 3.95, [flat([.1, 13.7, .1, 9.4], canvas, 4.0)], b, party=False, outer=(), seen="the front and the left gable", over=.02)


def hipblocks(t0, t1, d0, d1, eave, ridge, color, over=.6, thick=.14):
    """A hipped roof whose ridge runs away from the street, laid as four slopes over any part of a house."""
    m, w = (t0 + t1) / 2, (t1 - t0) / 2
    k = (ridge - eave) / w
    lo, a, z, da, dz = eave - k * over, t0 - over, t1 + over, d0 - over, d1 + over
    ra, rz = da + w + over, dz - w - over
    loft = lambda axis, rect, e0, e1, y0, y1: dict(shape="loft", axis=axis, rect_m=[round(v, 3) for v in rect], from_m=round(lo, 3), to_m=round(ridge + thick, 3), ends_m=[[round(e0[0], 3), round(e0[1], 3), round(y0, 3), round(y0 + thick, 3)], [round(e1[0], 3), round(e1[1], 3), round(y1, 3), round(y1 + thick, 3)]], color=color, top=color)  # noqa: E731
    return [loft("d", (a, z, da, ra), (a, z), (m - .02, m + .02), lo, ridge), loft("d", (a, z, rz, dz), (m - .02, m + .02), (a, z), ridge, lo),
            loft("t", (a, m, da, dz), (da, dz), (ra, rz), lo, ridge), loft("t", (m, z, da, dz), (ra, rz), (da, dz), ridge, lo)]


DATES.update({
    "440237371": (1946, 1962, "small timber house with a gabled front wing"),
    "440236224": (1946, 1962, "small house clad in green siding, with a gabled front bay"),
    "440236371": (1950, 1970, "small house with a bay before it"),
    "440237575": (1946, 1965, "small house with a dormer and a timber porch"),
    "440236291": (1946, 1962, "small boarded house with a glazed veranda"),
    "440236412": (1970, 1985, "two-storey cube house with a terrace over its front rooms"),
    "440236282": (1978, 1995, "house under one wide gable with a balcony over the whole front"),
    "440236554": (1946, 1962, "small brick house under a steep sheet roof"),
    "440236764": (1970, 1995, "low yard building of white blocks"),
    "440237067": (1946, 1962, "small house of two wings with timber gables"),
    "440522097": (1946, 1962, "timber house with clipped gables"),
    "440236201": (1965, 1985, "two-storey cube house under a hipped roof"),
    "440237118": (1970, 1995, "yard building of white blocks"),
    "440522082": (2012, 2022, "small new house with a gable to the street"),
    "440236244": (1946, 1962, "small house clad in grey siding"),
    "440236896": (1946, 1962, "timber house"),
    "440237429": (1972, 1988, "three-storey cube house"),
    "440522089": (1972, 1988, "half of a pair of two-storey cubes"),
    "440522083": (1972, 1988, "half of a pair of two-storey cubes"),
    "440236232": (1946, 1962, "timber house with a side wing"),
    "440237026": (1985, 2002, "house with a timbered loggia under a gable"),
    "440237292": (1972, 1988, "three-storey cube house"),
})


def slates(blocks, tones, roof, size=1.0):
    """The same blocks with a few pale and dark patches on every slope that falls towards the street: an old roof of small plates."""
    out = []
    for q in blocks:
        if q.get("shape") == "loft" and q.get("axis") == "d" and q["color"] == roof and q["ends_m"][1][2] > q["ends_m"][0][2]:
            t0, t1, d0, d1 = q["rect_m"]
            ya, yb = q["ends_m"][0][3], q["ends_m"][1][3]
            n, m = max(2, round((t1 - t0) / size / 1.6)), max(2, round((d1 - d0) / size))
            y = lambda d: ya + (yb - ya) * (d - d0) / (d1 - d0)  # noqa: E731
            for k in range(n):
                for j in range(m):
                    pick = (k * 7 + j * 5 + k * j) % 9
                    if pick < len(tones):
                        a, c = t0 + (t1 - t0) * (k + .15 + .1 * (j % 2)) / n, d0 + (d1 - d0) * (j + .1) / m
                        z, e = min(t1, a + (t1 - t0) / n * .6), min(d1, c + (d1 - d0) / m * .75)
                        out.append(dict(shape="loft", axis="d", rect_m=[round(v, 3) for v in (a, z, c, e)], from_m=round(y(c) - .02, 3), to_m=round(y(e) + .015, 3), ends_m=[[round(a, 3), round(z, 3), round(y(v) - .02, 3), round(y(v) + .015, 3)] for v in (c, e)], color=tones[pick], top=tones[pick]))
    return blocks + out


def seams(t0, t1, d0, d1, y0, y1, color, step=.6):
    """Standing seams on a sheet roof that rises away from the street."""
    n = round((t1 - t0) / step)
    return [sheet(round(t0 + (t1 - t0) * k / n - .02, 3), round(t0 + (t1 - t0) * k / n + .02, 3), d0, d1, y0 + .14, y1 + .14, color, over=0, thick=.04) for k in range(1, n)]


def wiklinowa_south(street):
    """From Obrońców Westerplatte to the crossing with Waryńskiego: photographed only in July 2012."""
    wi = street("ulica Wiklinowa", "2012-07")
    iron, wine = "#2c2c2e", "#6d2a30"
    # 2
    red, board, plate = "#9c6450", "#75685a", "#77736c"
    t, low = tent(6.5, 3.6, (4.35, 5.35), (3.35, 3.35), red, plate, "#4f4238", at=2.2, over=(.55, .55), out=.45, back=2.2, low=2.9, verge=board)
    b = [q for q in t if q["color"] != red] + [body([(2.2, 2.9), (6.5, 2.9), (6.5, 3.3), (4.35, 5.3), (2.2, 3.3)], 0, 3.6, board, pattern="timber_upright")]
    b += slates(saddle(0, 9.0, 2.9, 5.95, 9.0, 3.35, 6.25, 3.35, 2.9, board, plate, .5, (.35, .35)), ("#7d7a74", "#54524e", "#8a8780"), plate)
    b += [slab(2.2, 6.5, -.02, 0, .55, 2.95, red, pattern="timber"), slab(2.2, 6.5, -.05, 0, 2.85, 2.95, "#5a3028"), slab(2.2, 6.5, -.04, 0, .45, .6, "#5a3028"), slab(3.3, 4.7, -.06, 0, 0, .45, "#2c2a28"), *(slab(t_, t_ + .14, -.05, 0, .55, 2.9, "#6d382e") for t_ in (2.2, 6.36))] + windows([(3.5, .85, 1.0, 2.15, 2)], WHITE, -.02)
    R = ((6.5, 0), (6.5, 2.9))
    b += window_on(R, 1.5, .5, 1.2, 2.1, WHITE, across=1) + windows([(8.4, .7, 1.1, 2.2, 1)], WHITE, 2.9) + [slab(6.9, 7.0, 1.9 + .1 * k, 2.0 + .1 * k, .3 * k, .3 * k + .3, "#8a7a64") for k in range(9)] + [slab(7.4, 7.5, 1.9 + .1 * k, 2.0 + .1 * k, .3 * k, .3 * k + .3, "#8a7a64") for k in range(9)] + [slab(6.9, 7.5, 1.95 + .1 * k, 2.0 + .1 * k, .3 * k + .1, .3 * k + .16, "#8a7a64") for k in range(9)]
    blue = "#4a7ab0"
    b += posts((-1.9, .5), -1.2, 1.9, "#e0e2e4", .08) + posts((-1.9, .5), 1.2, 1.9, "#e0e2e4", .08) + pointed(-2.2, .9, -1.4, 1.6, 1.85, 2.7, blue) + [slab(-1.86, .5, 1.22, 1.24, .1, 1.8, "#c5d2de"), slab(-1.9, -1.88, -1.1, 1.2, .1, 1.8, "#c5d2de")]
    b += spruce(-.4, -7.0, 3.2, 5.4, "#4a6450") + clump(-1.6, -3.6, 2.6, 1.3, "#6d8c40", "#d0b040") + clump(9.6, -1.6, 4.2, 2.0, "#6d8c44", "#7a9a4c") + clump(13.0, -2.2, 3.6, 2.6, "#5a7a3c", "#6d8c44") + shrub_row(2.6, 7.0, -.8, 5, .4, "#7a9048")
    b += lane((5.9, -8.0), (9.35, -5.9), "pales", "#6d5c4c", None, None, 1.4, 2.0) + lane((-3.6, -13.8), (5.9, -8.0), "mesh", "#8d8d8a", None, None, 1.4, 2.4) + lane((9.35, -5.9), (15.6, -2.05), "mesh", "#8d8d8a", None, None, 1.4, 2.4)
    wi("440237371", "Drewniany domek pod azbestowymi płytkami, ul. Wiklinowa 2", "a small timber house of level planks stained red-brown, its front wing under a gable of weathered upright boards, on a roof of old grey diamond plates with paler patches; a ladder against the wing, a blue and white garden tent, a grey picket gate between concrete posts.",
       [23.0021667, 53.8358798], 9.0, 9.0, colors(red, plate, WHITE, "#a5a098", chimney="#9a4a38"), 2.85, [flat([.2, 8.8, 3.1, 8.8], plate, 2.9)], b, party=False, low=[(-1, 2.18, -1, 2.88, .05), (6.52, 12, -1, 2.88, .05)], chimneys=[(5.0, 5.4, 7.0)], outer=[(5.0, .8, 1.1, 1.2)], rear=[(3.0, .8, 1.1, 1.2), (6.4, .8, 1.1, 1.2)], walls="timber", seen="the front and part of the right side", over=.05)
    # 5
    mint, slate, edge = "#b9d2bd", "#2f3b3c", "#e4ece4"
    t, low = tent(5.7, 5.4, (3.85, 6.15), (4.35, 4.35), mint, slate, "#dfe8df", at=2.0, over=(.45, .45), out=.45, back=0, low=2.95)
    b = [dict(q, pattern="timber") if q["color"] == mint else q for q in t + broken(0, 8.3, 2.0, 5.7, 1.95, 1.85, 5.3, 10.6, 3.35, 6.45, 3.3, 2.9, mint, slate, .5, (.35, .35))]
    b += windows([(3.85, .85, 4.05, 5.2, 1), (2.8, 1.15, 1.0, 2.35, 4), (4.95, 1.15, 1.0, 2.35, 4)], WHITE) + [slab(3.4, 4.3, -.05, 0, .3, 2.4, "#f0f1ee"), slab(3.5, 4.2, -.07, -.05, 1.1, 2.3, "#c5d0d0"), slab(3.84, 3.86, -.08, -.07, 1.1, 2.3, "#f0f1ee"), slab(2.0, 5.7, -.03, 0, 1.6, 1.64, WHITE)] + windows([(1.05, .75, 1.0, 2.35, 1)], WHITE, 1.85)
    b += dish(1.75, -.35, 3.55, .5) + [slab(2.0, 5.7, -.04, 0, 2.5, 2.58, edge), *(slab(t_, t_ + .1, -.04, 0, 0, 4.3, edge) for t_ in (2.0, 5.6)), slab(2.6, 5.2, -.9, 0, 0, .18, "#b5b2ab"), slab(3.0, 4.8, -.5, 0, .18, .32, "#b5b2ab"), slab(-3.4, -.4, -5.4, 9.0, 0, .05, "#a59f98")]
    b += lane((-9.0, -5.2), (8.8, -5.2), "mesh", "#7a3a38", None, ("#b5b0a5", .1), 1.4, 2.5) + [on(((-9.0, -5.2), (8.8, -5.2)), .24 * k, .24 * k + .015, .1, 1.35, "#7a3a38", out=.006, near=-.006) for k in range(74)] + [q for t_ in (3.4, 5.4, 7.0) for q in clump(t_, -4.4, .8, 1.9, "#8a3a4a", "#6d8c44")] + clump(-5.0, -2.2, 2.6, 2.0, "#5a8a34", "#6d9a40") + tree(-3.6, 3.6, 4.4, .9, 5.0, ("#5f8a3a", "#6d9a44", "#547a34"))
    wi("440236224", "Miętowy domek z przeszkloną werandą, ul. Wiklinowa 5", "a small house clad in mint-green siding under almost black tiles: before the low main roof a taller bay with its gable to the street, on the ground floor a glazed door between two broad windows with fine bars, one white window above; a big satellite dish at the corner, red-brown mesh fence with dark hollyhocks.",
       [23.0021281, 53.8360990], 8.3, 10.6, colors(mint, slate, WHITE, "#b5b2aa", chimney="#8a5a4a"), 2.88, [flat([.2, 8.1, 2.1, 10.4], slate, 2.92)], b, party=False, low=[(-1, 1.98, -1, 1.83, .05), (5.72, 12, -1, 1.83, .05)], outer=[(4.0, 1.0, 1.0, 1.35)], rear=[(4.4, 1.2, 1.0, 1.3), (6.8, 1.0, 1.0, 1.3)], facades=dict(left=holes((3.6, 1.0, 1.0, 1.35), (6.8, 1.0, 1.0, 1.35))), walls="timber", seen="the front", over=.05)
    # 4
    cream, chest, brun = "#e6dcc0", "#5a3a36", "#5f3f34"
    b = saddle(0, 8.5, 2.1, 6.3, 10.6, 3.7, 7.95, 3.6, 3.2, cream, chest, .55, (.3, .3)) + [wedge(2.8, 5.9, 0, 2.1, 0, 2.75, 3.6, cream), sheet(2.8, 5.9, 0, 2.1, 2.78, 3.75, chest, over=.35), slab(2.8, 5.9, -.03, 0, 0, .5, brun)] + windows([(4.25, 2.35, 1.15, 2.35, 4)], WHITE) + windows([(6.95, .95, 1.15, 2.4, 2)], WHITE, 2.1)
    b += window_on(((5.9, 0), (5.9, 2.1)), 1.1, .6, 1.2, 2.3, WHITE, across=1) + [slab(0, 8.5, 2.07, 2.1, 0, .5, brun)] + [slab(t_, t_ + .1, d - .1, d, .1, 3.5, "#4a302a") for t_, d in ((.02, 2.1), (8.38, 2.1), (5.82, 0), (2.78, 0))] + [slab(.3, 1.7, 1.0, 2.1, 0, .35, "#a5938a"), slab(6.6, 6.9, .7, 1.0, 0, 1.0, "#a59a88"), slab(6.45, 7.05, .55, 1.15, 1.0, 1.25, "#a59a88")]
    b += clump(7.6, .4, 1.2, .6, "#c8a0c0", "#7a9a50") + clump(9.6, .4, 1.8, 1.6, "#7a8c44", "#6d8040") + tree(11.4, 1.4, 5.0, 1.0, 8.6, ("#5a7a3a", "#688a44", "#4f6e34")) + lane((-.6, -3.4), (10.6, -3.4), "mesh", "#77787a", None, None, 1.35, 2.6) + [on(((-.6, -3.4), (10.6, -3.4)), .3 * k, .3 * k + .012, .05, 1.3, "#8a8b8c", out=.006, near=-.006) for k in range(37)]
    b += [slab(-3.6, -.7, -3.44, -3.38, y, y + .28, "#2f3032") for y in (.35, .95)] + [slab(t_, t_ + .1, -3.46, -3.36, 0, 1.4, "#2f3032") for t_ in (-3.6, -.8)] + [slab(-3.5, -.8, -3.45, -3.43, .72, .86, "#d8d8d4"), slab(-3.4, -.6, -3.4, 8.0, 0, .05, "#a5a29c")]
    wi("440236371", "Kremowy domek pod brązową dachówką, ul. Wiklinowa 4", "a small cream house on a brown foot under steep chestnut-brown tiles along the street: a low bay before the left half with one broad window in four lights and a side window, brown downpipes at the corners, a stone vase in the lawn; wire mesh and a black gate with a white band.",
       [23.0023608, 53.8360689], 8.5, 13.5, colors(cream, chest, WHITE, brun, chimney="#a04a38"), 3.15, [flat([.2, 8.3, 2.3, 10.4], chest, 3.2)], b, party=False, low=[(-1, 2.78, -1, 2.08, .05), (5.92, 12, -1, 2.08, .05), (2.78, 5.92, -1, 2.08, 2.6), (-1, 12, 10.62, 15, 2.6)], chimneys=[(5.4, 6.3, 8.6)], outer=[(4.2, .9, 1.1, 1.3), (8.0, .9, 1.1, 1.3)], rear=[(3.4, 1.0, 1.1, 1.2)], seen="the front", over=.05)
    # 7
    ash, zinc = "#a8a5a0", "#6d7476"
    b = saddle(0, 10.0, 2.1, 6.4, 11.1, 3.55, 8.0, 3.4, 2.9, ash, zinc, .5, (.3, .3)) + seams(-.3, 10.3, 1.6, 6.4, 3.03, 8.0, "#7d8486") + [wedge(3.2, 7.1, 0, 2.1, 0, 2.75, 3.4, ash), sheet(3.2, 10.0, 0, 2.1, 2.72, 3.5, "#8a9092", over=.3), slab(2.9, 10.3, -.36, -.3, 2.55, 2.68, "#4a2f2c")]
    b += windows([(4.55, 1.0, .95, 2.2, 2), (6.0, 1.0, .95, 2.2, 2)], WHITE) + [slab(t_ - .62, t_ + .62, -.12, 0, .8, .88, "#5a4038") for t_ in (4.55, 6.0)] + [slab(4.0, 5.8, 3.4, 6.2, 4.4, 5.95, "#7d8284"), sheet(3.8, 6.0, 3.1, 6.3, 6.0, 6.25, zinc, over=.05)] + windows([(5.0, 1.05, 4.85, 5.7, 2)], WHITE, 3.4)
    bark = "#5f3a2c"
    b += [sheet(-.6, 3.2, .1, 2.1, 2.6, 3.2, "#6a8078", over=.1, thick=.08), *posts((-.4, 1.2, 3.0), .2, 2.6, bark, .12), slab(-.4, 3.1, .2, .28, 2.3, 2.42, bark)] + [q for k in range(5) for q in (face(((1.2, .22), (3.1, .22)), [(.38 * k, .3), (.38 * k + .06, .3), (min(1.9, .38 * k + .9), 2.2), (min(1.84, .38 * k + .84), 2.2)], bark, out=.02), face(((1.2, .22), (3.1, .22)), [(max(0, 1.84 - .38 * k), .3), (1.9 - .38 * k, .3), (max(.06, 1.0 - .38 * k), 2.2), (max(0, .94 - .38 * k), 2.2)], bark, out=-.0, near=-.02)) if .38 * k < 1.0]
    b += [q for t_, y, r in ((.35, 1.55, .42), (-4.2, .75, .62)) for q in wheel(t_, y, r, .1 if t_ > 0 else -1.7, "#5a2f26")] + [slab(-4.1, -4.0, -1.5, -1.44, .9, 2.2, "#4a4a50"), face(((0, -1.5), (30, -1.5)), [(-4.5, 1.2), (-4.05, .95), (-3.6, 1.2), (-3.66, 1.32), (-4.05, 1.08), (-4.44, 1.32)][::1], "#4a4a50", out=.05)] + windows([(1.6, 1.0, 1.0, 2.1, 2)], WHITE, 2.1)
    b += [slab(9.85, 10.0, -.1, .1, .2, 2.7, "#a83a34"), on(((10.05, 2.0), (10.05, 2.3)), 0, .16, .2, 3.3, "#a83a34", out=.12)] + thujas(3.3, 7.1, -.62, 1.8, 5, ("#5a8a34", "#679c3a"), .5) + thujas(-8.6, -5.8, -2.4, 3.4, 2, ("#4f7f34", "#5a8a3c"), 1.8) + clump(-3.0, -.6, 3.4, 2.6, "#7a9a44", "#8aa84c") + shrub_row(-2.4, -.8, 1.4, 3, .7, "#c8b04a")
    b += lane((-8.4, -2.3), (7.2, -2.3), "iron", wine, None, ("#a59a90", .15), 1.45, 2.8) + [on(((-8.4, -2.3), (7.2, -2.3)), .35 * k, .35 * k + .2, 1.18, 1.3, wine, out=.02) for k in range(44)] + [slab(-1.6, 3.0, -2.2, 2.1, 0, .05, "#a5a29c")]
    wi("440237575", "Szary domek z kołami od wozu i kotwicą, ul. Wiklinowa 7", "a small house in grey cement render under a steep roof of grey standing-seam sheet, with a flat-topped dormer: two white windows under a skirt of new zinc, at the left a porch of crossed timber laths hung with a cart wheel; another wheel and an anchor stand in the garden among climbing plants, a wine-red iron fence, a row of little thujas.",
       [23.0024143, 53.8362649], 10.0, 11.1, colors(ash, zinc, WHITE, "#98958f", chimney="#4f4a46"), 2.85, [flat([.2, 9.8, 2.3, 10.9], zinc, 2.9)], b, party=False, low=[(-1, 3.18, -1, 2.08, .05), (7.12, 12, -1, 2.08, .05), (3.18, 7.12, -1, 2.08, 2.6)], chimneys=[(3.2, 6.2, 8.9)], outer=[(5.4, 1.0, 1.0, 1.3), (8.4, .9, 1.0, 1.3)], rear=[(3.4, 1.1, 1.0, 1.3), (7.0, 1.1, 1.0, 1.3)], seen="the front", over=.05)
    # 6
    haze, zinc6, rust = "#8894a5", "#a5aaaa", "#8a3c2c"
    b = saddle(0, 8.1, 2.2, 5.1, 8.2, 3.45, 6.35, 3.3, 2.9, haze, zinc6, .55, (.3, .3)) + seams(-.3, 8.4, 1.65, 5.1, 2.9, 6.35, "#b8bcbc", .55) + [wedge(2.7, 8.1, 0, 2.2, 0, 2.5, 3.0, haze), sheet(2.7, 8.1, 0, 2.2, 2.52, 3.05, zinc6, over=.3), slab(2.4, 8.4, -.36, -.3, 2.38, 2.5, rust)]
    b = [dict(q, pattern="timber_upright") if q["color"] == haze else q for q in b] + windows([(3.65, 1.75, 1.2, 2.2, 6), (6.85, 1.75, 1.2, 2.2, 6)], "#d5d8da") + [slab(4.65, 5.75, -.05, 0, .25, 2.35, "#5a3028"), *(slab(t_, t_ + .28, -.07, -.05, 1.3, 2.1, "#3a4448") for t_ in (4.8, 5.3)), *(slab(t_, t_ + .12, -.1, .02, 0, 2.45, rust) for t_ in (2.66, 8.02)), slab(2.7, 8.1, -.04, 0, .95, 1.03, "#737f90")]
    b += windows([(1.5, .65, 1.1, 2.35, 1)], WHITE, 2.2) + [slab(1.0, 2.0, 2.12, 2.2, .85, .95, rust), slab(2.4, 8.4, -1.7, 0, 0, .15, "#a5a19a"), slab(4.7, 5.8, -.6, 0, .15, .26, "#6a6a6c")] + clump(1.2, .6, 1.8, .9, "#6d9a3c", "#5a8a34") + tree(8.6, -1.6, 3.4, 1.0, 3.7, ("#5f8038", "#6d9044", "#7aa04c")) + pots(-1.8, 6.6, -3.5, 0, 14, "#d07a2c", "#c83a3a") + clump(10.4, -1.6, 3.0, 2.6, "#5a8a34", "#6d9a3c") + clump(-2.6, -1.4, 2.4, .8, "#c85a3c", "#7a9a44")
    b += lane((1.0, -3.0), (13.0, -3.0), "mesh", "#8d9092", None, None, 1.1, 3.0) + [on(((1.0, -3.0), (13.0, -3.0)), .3 * k, .3 * k + .012, .05, 1.05, "#9a9da0", out=.006, near=-.006) for k in range(40)] + [q for a, z in ((-4.6, -.2), (-.1, .95)) for q in (slab(a, z, -3.03, -2.99, .05, .5, "#a5a9ad"), slab(a, z, -3.03, -2.97, 1.4, 1.46, "#a5a9ad"), *(slab(v, v + .06, -3.03, -2.97, 0, 1.46, "#a5a9ad") for v in (a, (a + z) / 2, z - .06)))]
    wi("440236291", "Niebieski domek z desek z przeszkloną werandą, ul. Wiklinowa 6", "a small house clad in grey-blue boards under a roof of pale zinc sheet: along the front runs a low glazed veranda with a dark red-brown double door between two long windows with fine bars, rust-red downpipes at its corners; marigolds along the whole pavement, a grey pipe gate.",
       [23.0025958, 53.8362399], 8.1, 10.6, colors(haze, zinc6, WHITE, "#8f949a", chimney="#4a4844"), 2.85, [flat([.2, 7.9, 2.4, 8.0], zinc6, 2.9)], b, party=False, low=[(-1, 2.68, -1, 2.18, .05), (2.68, 12, -1, 2.18, 2.4), (-1, 12, 8.22, 12, 2.6)], chimneys=[(4.3, 5.0, 7.1)], outer=[(4.4, .8, 1.1, 1.2)], facades=dict(left=holes((3.0, .8, 1.1, 1.2))), walls="timber_upright", seen="the front", over=.05)
    # 11
    straw, putty, foot, tar = "#cfc5a0", "#b9b5a6", "#85837f", "#4a4644"
    b = [slab(1.9, 10.7, 3.2, 10.6, 4.2, 8.7, straw), slab(1.75, 10.85, -.25, 3.2, 4.12, 4.3, "#6d6a66"), slab(1.9, 5.7, -.02, 0, 1.2, 4.1, putty), slab(1.9, 5.7, -.03, 0, 0, 1.2, foot), slab(5.7, 10.7, 1.07, 1.1, 0, 1.2, foot)] + villa(1.9, 10.7, 3.2, 10.6, 8.75, 10.1, tar, over=.35)
    b += windows([(3.55, 2.0, 2.2, 3.55, 4)], WHITE) + windows([(9.3, 1.7, 2.2, 3.55, 3), (7.85, .7, 2.2, 3.55, 1)], WHITE, 1.1) + [slab(6.45, 7.3, 1.02, 1.1, 1.3, 3.55, "#6d3a26"), slab(6.6, 7.15, 1.0, 1.02, 1.6, 3.3, "#5f6a6c"), slab(6.1, 8.3, -.4, 1.1, 1.05, 1.25, "#a5a29a"), slab(6.2, 8.2, -.3, 1.05, 0, 1.05, foot)] + windows([(4.2, 1.9, 5.3, 6.6, 3)], WHITE, 3.2) + [slab(6.0, 6.95, 3.13, 3.2, 4.4, 6.5, "#7a4430"), slab(6.12, 6.83, 3.1, 3.13, 4.8, 6.35, "#5f6a6c"), slab(2.6, 3.0, 3.1, 3.2, 7.4, 7.9, "#7a6a5a")]
    b += deck(1.8, 10.85, 4.3, -.2, 3.2, "iron", "#3f3a36", "#6d6a66", 1.0) + [q for k in range(5) for q in wheel(2.6 + 1.8 * k, 4.8, .22, -.14, "#5a4a40", spokes=2)] + [q for t_ in (1.84, 10.78) for q in (on(((t_, 3.2), (t_, -.1)), 0, 3.3, y, y + .05, "#3f3a36") for y in (4.75, 5.25))] + pots(5.0, 5.8, -.3, 4.6, 3, "#c83a5a", "#5a8a40")
    b += flight(10.5, 8.2, .05, 1.2, -.35, .75, "#a5a29a", 7, "#3a3634") + fins(6.15, 8.15, -.38, 1.25, .95, "iron", "#3a3634") + clump(2.8, -2.6, 4.0, 1.3, "#6d8a74", "#7a9880") + clump(-2.0, -1.6, 3.6, 1.6, "#5f7f6a", "#6d8c78") + cypress(11.6, -1.6, 3.6, 7.8, ("#3f6a30", "#4a7638", "#38602c")) + cypress(-7.6, -.8, 4.0, 7.2, ("#3f6a34", "#4a763c", "#386030"))
    b += [on(((13.6, .6), (17.6, .6)), .2 * (j % 2), 4.0 - .5 * j, .3 * j, .3 * j + .32, ("#b58a5a", "#c89a68", "#9a7048")[j % 3], out=1.4, near=-1.4) for j in range(5)] + lane((-5.6, -4.0), (18.0, -4.0), "pales", "#8a4034", None, ("#a59a90", .15), 1.35, 2.7)
    wi("440236412", "Kostka z tarasem przez cały front i dwiema tujami, ul. Wiklinowa 11", "a cube of two storeys in pale straw render on a high grey foot: the ground floor comes forward and carries a terrace with an iron balustrade over the whole width, under it the left half is a grey room with a window in four, the right half a recess with a brown glazed door on a landing and steps; two huge thujas, red-brown pales.",
       [23.0027701, 53.8365283], 10.7, 13.8, colors(straw, tar, WHITE, foot, chimney="#5a5450"), 4.1, [flat([2.0, 10.6, 3.3, 10.5], tar, 8.72)], b, party=False, low=[(-1, 1.88, -1, 10.0, .05), (5.72, 12, -1, 1.08, .05)], chimneys=[(8.0, 6.4, 10.8)], outer=(), rear=[(5.0, 1.4, 1.6, 1.4)], seen="the front", over=.05)
    # 15
    peach, umber, soffit = "#d0ac8c", "#4f3a32", "#4a332a"
    t, low = tent(8.6, 11.6, (4.45, 10.0), (7.8, 7.6), peach, umber, soffit, at=.4, front=1.6, over=(1.7, 1.9), out=1.9, back=.4, low=4.3)
    b = t + [slab(0, 9.0, 0, 1.6, 0, 4.1, peach), slab(0, 9.0, -.03, 1.6, 0, 1.15, "#8a8a88"), slab(-.55, 9.5, -.35, 1.6, 4.1, 4.32, "#5a4238"), slab(4.1, 4.65, .9, 1.6, 4.3, 9.4, peach)]
    b += windows([(3.0, 2.05, 2.25, 3.65, 3), (7.2, 1.6, 2.25, 3.65, 2)], WHITE) + [slab(a, z, -.04, 0, 2.1, 3.8, "#a5673e") for a, z in ((1.85, 4.15), (6.28, 8.12))] + windows([(3.0, 2.05, 2.25, 3.65, 3), (7.2, 1.6, 2.25, 3.65, 2)], WHITE, -.04) + windows([(2.6, 1.1, 4.4, 6.3, 2), (6.6, 1.2, 4.4, 6.3, 2)], WHITE, 1.6) + windows([(3.4, .85, .35, 1.0, 1)], WHITE, -.03)
    b += [slab(8.35, 8.75, -.15, .25, 4.3, 7.7, peach), slab(1.0, 1.4, -.06, 0, 1.9, 2.3, "#c8c8c4")] + basketrail(-.5, 9.45, -.3, 1.6, 4.32, "#1f2024") + [slab(-1.3, 0, 2.0, 5.0, 0, 1.1, "#a5a29a")]
    b += clump(-1.0, -1.4, 1.6, 1.0, "#5a8a3c", "#6d9a44") + tree(12.4, 1.6, 3.4, .7, 4.0, ("#6d8c5a", "#7a9a64", "#5f7f50")) + thujas(-9.6, -7.0, .4, 6.2, 1, ("#4a7034",), 2.6) + clump(-5.6, 1.4, 4.0, 2.4, "#547a3c", "#62893f")
    b += lane((-1.2, -3.0), (15.0, -3.0), "mesh", "#8a5a40", None, None, 1.35, 2.9) + [on(((-1.2, -3.0), (15.0, -3.0)), .3 * k, .3 * k + .012, .05, 1.3, "#8d8078", out=.006, near=-.006) for k in range(54)] + [q for a, z in ((-5.6, -3.4), (-3.4, -1.3)) for q in xframe(a, z, -3.0, 1.4, "#9a5f38")]
    wi("440236282", "Brzoskwiniowy dom pod szerokim okapem, z balkonem przez cały front, ul. Wiklinowa 15", "a tall house under one very wide gable whose brown boarded underside hangs far over the street: peach render on a grey foot, windows in rust-brown frames, over them a balcony across the whole front with black iron bars that swell outward, a square pillar at its right corner and a broad pier up the middle; wire mesh on rusty posts and gates braced with crosses.",
       [23.0031619, 53.8367724], 9.0, 11.6, colors(peach, umber, WHITE, "#8a8a88", chimney="#8a5a4a"), 4.1, [flat([.5, 8.5, 1.8, 11.4], umber, 4.32)], b, party=False, low=[(-1, 12, -1, 1.58, .05)], outer=[(4.4, 1.2, 2.2, 1.4), (8.4, 1.2, 2.2, 1.4)], chimneys=[(5.4, 6.4, 11.2)], rear=[(6.4, 1.4, 2.2, 1.4)], seen="the front", over=.05)
    # 14
    brick, sheetz, maroon = "#986354", "#7d8688", "#6a2c30"
    b = saddle(0, 8.0, 1.6, 6.0, 9.6, 3.7, 7.35, 3.9, 3.2, brick, sheetz, .5, (.2, .3)) + seams(-.2, 8.3, 1.1, 6.0, 3.28, 7.35, "#8d9698", .6) + [wedge(2.4, 6.6, 0, 1.6, 0, 2.35, 3.0, brick), sheet(2.4, 7.2, 0, 1.6, 2.35, 3.1, "#98a2a6", over=.25), wedge(8.0, 10.4, 1.6, 9.8, 0, 2.9, 4.4, "#7a6a60"), sheet(8.0, 10.6, 1.6, 9.8, 2.95, 4.5, "#5a4a46", over=.1)]
    b = [dict(q, pattern="brick") if q["color"] == brick else q for q in b] + windows([(1.4, 1.35, 1.05, 2.4, 2)], WHITE, 1.6) + windows([(7.3, .8, 1.05, 2.4, 1)], WHITE, 1.6) + windows([(3.35, .95, 1.0, 1.75, 4), (4.75, .95, 1.0, 1.75, 4)], maroon) + [slab(5.6, 6.35, -.05, 0, .1, 2.05, maroon), slab(8.2, 10.2, 1.5, 1.58, .05, 2.3, maroon, pattern="timber_upright"), slab(7.85, 8.15, 1.45, 1.6, 1.4, 1.85, "#e4e4e0")]
    b += [body([(3.0, 4.35), (4.5, 4.35), (3.75, 5.2)], 2.6, 4.4, maroon), face(((0, 2.58), (30, 2.58)), [(3.3, 4.45), (4.2, 4.45), (3.75, 4.98)], "#4d575c", out=.03), pitch(2.75, 4.15, 3.75, 5.3, 2.3, 4.6, "#7a4a40", .08), pitch(3.75, 5.3, 4.75, 4.15, 2.3, 4.6, "#7a4a40", .08)]
    b += [q for t_, w_ in ((3.6, .42), (5.6, .5)) for q in (slab(t_ - w_ / 2, t_ + w_ / 2, 4.9, 5.4, 6.0, 7.9 + .3 * (t_ > 5), "#6d6660"),)] + clump(3.4, -1.2, 2.6, 1.1, "#7a9a4c", "#8aa858") + clump(1.0, .2, 1.6, .7, "#8aa050", "#c8c8b0")
    b += [slab(12.5, 17.3, -6.0, -1.6, 0, 2.55, "#46362f", pattern="timber_upright"), sheet(12.2, 17.6, -6.3, -3.8, 2.4, 3.35, "#7f888a", over=0, thick=.08), sheet(12.2, 17.6, -3.8, -1.3, 3.35, 2.4, "#7f888a", over=0, thick=.08), *(face(line, [(0, 2.5), (4.4, 2.5), (2.2, 3.35)], "#46362f", out=.01, near=-.05) for line in (((12.5, -1.6), (12.5, -6.0)), ((17.3, -6.0), (17.3, -1.6))))]
    b += [on(((13.2 + .5 * k, -6.9 + .15 * (k % 2)), (13.7 + .5 * k, -6.9 + .15 * (k % 2))), 0, .42, .24 * j, .24 * j + .2, ("#a05a48", "#c0b0a5", "#8a4a3c", "#b5a59a")[(k + j) % 4], out=.2, near=-.2) for k in range(7) for j in range(3 - abs(k - 3) // 2)]
    b += lane((-6.4, -7.4), (19.4, -7.4), "mesh", "#6d4a3a", None, None, 1.3, 2.9) + [on(((-6.4, -7.4), (19.4, -7.4)), .32 * k, .32 * k + .012, .05, 1.25, "#7d6a5e", out=.006, near=-.006) for k in range(80)]
    wi("440236554", "Ceglany domek z trójkątnym okienkiem w dachu, ul. Wiklinowa 14", "a small house of red-brown brick (one colour, no bands) far back in a meadow, under a steep roof of grey sheet with a tiny three-cornered dormer: a low brick veranda with small wine-red windows and door under a skirt of zinc, a lean-to with a wine-red gate; by the pavement a dark iron shed under corrugated sheet, which the map does not have, and a heap of old bricks.",
       [23.0034471, 53.8367457], 10.4, 10.0, colors(brick, sheetz, WHITE, "#8a807a"), 3.1, [flat([.2, 7.8, 1.8, 9.4], sheetz, 3.15)], b, party=False, low=[(-1, 2.38, -1, 1.58, .05), (6.62, 14, -1, 1.58, .05), (2.38, 6.62, -1, 1.58, 2.2), (8.02, 14, 1.58, 12, 2.7), (-1, 8.02, 9.62, 12, 2.6)], outer=(), facades=dict(left=holes((3.0, 1.0, 1.0, 1.3), (6.0, 1.0, 1.0, 1.3)), right=dict(plain=True)), walls="brick", seen="the front", over=.05)
    b = [slab(-.1, 14.7, -.15, 4.95, 3.45, 3.6, "#5a5a58")] + [slab(9.0, 11.2, -.05, 0, .1, 2.3, "#5a4a44", pattern="timber_upright")] + clump(12.4, -2.2, 4.2, 2.6, "#6d8c4c", "#7a9a58") + clump(8.2, -1.8, 2.4, 1.6, "#6d8c4c", "#7a9a58")
    wi("440236764", "Niski budynek z białych bloczków w głębi podwórza, ul. Wiklinowa", "a low yard building of white blocks under a flat felt roof, seen over the meadow behind the iron shed; bushes stand before it, its gate is guessed.",
       [23.0034503, 53.8365584], 14.6, 4.8, colors("#c5c0b5", "#5a5a58", "#5a4a44", "#b5b0a5"), 3.45, [flat([.1, 14.5, .1, 4.7], "#5a5a58", 3.47)], b, party=False, outer=(), walls="brick", seen="the end of the front from 24 metres", over=.05)
    # the corner of Waryńskiego
    lime, oldred, silver, orange = "#d8d5ce", "#7a3a34", "#8a8a80", "#b5602c"
    t, low = tent(4.7, 6.7, (2.3, 5.15), (3.0, 2.95), silver, oldred, "#6a4a40", over=(.5, .3), out=.3, back=.3, low=2.75)
    b = [dict(q, pattern="timber") if q["color"] == silver else q for q in t] + [slab(1.5, 3.1, -.03, 0, 2.85, 4.1, "#94948a", pattern="timber_upright")] + saddle(4.4, 10.1, 0, 2.25, 4.5, 3.05, 4.95, 3.0, 2.7, orange, oldred, .55, (0, .35)) + seams(4.6, 10.4, -.5, 2.25, 2.63, 4.95, "#8a4a44", .6)
    b += [slab(2.3, 3.55, -.04, 0, .95, 2.45, "#eeeeea")] + windows([(2.92, .8, 1.15, 2.3, 2)], WHITE, -.04) + [slab(5.3, 6.25, -.06, 0, .2, 2.35, "#b03028"), slab(4.6, 6.6, -.9, 0, 0, .18, "#a5a29a"), sheet(5.0, 6.7, -.75, 0, 2.5, 2.7, "#a5a5a2", over=0, thick=.05)]
    L = left(6.7)
    b += [q for s in (1.6, 4.8) for q in [on(L, s - .75, s + .75, .85, 2.4, "#eeeeea", out=.04)] + window_on(L, s, 1.0, 1.05, 2.25, WHITE, out=.08)] + window_on(((10.1, 0), (10.1, 4.5)), 2.3, .95, 1.0, 2.25, WHITE) + [slab(t_ - .25, t_ + .25, 2.1, 2.6, 4.6, 5.7, "#5a5550") for t_ in (6.4, 8.8)]
    b += [q for t_ in (.6, 2.2, 4.2, 6.8, 8.2, 9.4) for q in clump(t_, -2.6 - .4 * (round(t_) % 2), 1.3, 1.1, "#6d9a44", ("#d8a03a", "#c86a5a", "#8aa850")[round(t_) % 3])] + clump(-2.2, -2.4, 1.6, 1.6, "#6d9a3c", "#7aa848") + clump(10.6, -2.4, 2.8, 1.7, "#6d9a40", "#c84a3a")
    b += lane((-3.6, -3.8), (4.6, -3.8), "mesh", "#6d4a3a", None, None, 1.4, 2.6) + lane((-3.6, 7.4), (-3.6, -3.8), "mesh", "#6d4a3a", None, None, 1.3, 2.8) + [on(((-3.6, -3.8), (4.6, -3.8)), .32 * k, .32 * k + .012, .05, 1.35, "#7d6a5e", out=.006, near=-.006) for k in range(26)] + [q for a, z in ((5.0, 6.2), (6.3, 7.2)) for q in xframe(a, z, -3.8, 1.5, "#8a2f2a", cross=False)]
    wi("440237067", "Bielony domek z czerwonymi drzwiami na rogu Waryńskiego, ul. Wiklinowa", "a small old house of two wings, whitewashed plaster under a roof of rusty red sheet: the gable to the street is closed with silver-grey weathered boards, the far one with orange ones; a bright red door, one window in a broad white frame; two more to Waryńskiego (seen in May 2013); mesh and flowers round the corner.",
       [23.0035312, 53.8368586], 10.1, 6.7, colors(lime, oldred, WHITE, "#a5a199"), 2.72, [flat([.2, 4.6, .2, 6.5], oldred, 2.75), flat([4.6, 9.9, .2, 4.3], oldred, 2.75)], b, party=False, low=[(4.72, 12, 4.52, 9, .05)], outer=(), seen="the front and both sides", over=.05)


def pointed(t0, t1, d0, d1, eave, top, color):
    """A tent roof over a square: four slopes to one point."""
    m, n = (t0 + t1) / 2, (d0 + d1) / 2
    loft = lambda axis, rect, a, b, y0, y1: dict(shape="loft", axis=axis, rect_m=[round(v, 3) for v in rect], from_m=eave, to_m=round(top + .06, 3), ends_m=[[*a, y0, round(y0 + .06, 3)], [*b, y1, round(y1 + .06, 3)]], color=color, top=color)  # noqa: E731
    p, q = (m - .02, m + .02), (n - .02, n + .02)
    return [loft("d", (t0, t1, d0, n), (t0, t1), p, eave, top), loft("d", (t0, t1, n, d1), p, (t0, t1), top, eave), loft("t", (t0, m, d0, d1), (d0, d1), q, eave, top), loft("t", (m, t1, d0, d1), q, (d0, d1), top, eave)]


def cypress(t, d, wide, high, tones=("#35522c", "#3d5c32", "#2f4a28")):
    """A thuja left to grow into a tree: leafy down to the ground, full at a third of its height, drawn in to a point."""
    out = []
    for f, a, z, sh in ((.78, 0, .3, "bush"), (1.0, .08, .5, "bush"), (.92, .28, .7, "bush"), (.74, .48, .86, "bush"), (.5, .62, 1.0, "cone")):
        k = len(out)
        w, x = wide * f / 2, wide * (.05, -.04, .04, -.03, 0)[k]
        out.append(dict(rect_m=[round(t + x - w, 3), round(t + x + w, 3), round(d - x - w, 3), round(d - x + w, 3)], from_m=round(high * a, 2), to_m=round(high * z, 2), shape=sh, color=tones[k % 3], top=tones[(k + 1) % 3]))
    return out


def shrub_row(t0, t1, d, n, high, color):
    return [shrub(round(t0 + (t1 - t0) * (k + .5) / n, 3), d - .15 * (k % 2), round((t1 - t0) / n * 1.05, 3), high * (1 + .2 * (k % 3)), color) for k in range(n)]


def wheel(t, y, r, d, color, spokes=4):
    """A cart wheel standing upright: a ring of twelve pieces and its spokes."""
    from math import cos, pi, sin
    line, out, n = ((0, d), (30, d)), [], 12
    p = lambda a, q: (round(t + q * cos(a), 3), round(y + q * sin(a), 3))  # noqa: E731
    for k in range(n):
        a, z = 2 * pi * k / n, 2 * pi * (k + 1) / n
        out.append(face(line, [p(a, r * .84), p(a, r), p(z, r), p(z, r * .84)], color, out=.05))
    for k in range(spokes):
        a = pi * k / spokes
        s, c = .035 * sin(a), .035 * cos(a)
        (x0, y0), (x1, y1) = p(a + pi, r * .86), p(a, r * .86)
        out.append(face(line, [(x0 + s, y0 - c), (x1 + s, y1 - c), (x1 - s, y1 + c), (x0 - s, y0 + c)], color, out=.04 - .002 * k, near=.01))
    return out


def xframe(a, z, d, high, color, cross=True):
    """A gate leaf: a frame, and in it either a cross of two bars or a panel."""
    line = ((0, d), (30, d))
    out = [slab(a, a + .07, d - .04, d + .04, 0, high, color), slab(z - .07, z, d - .04, d + .04, 0, high, color), *(slab(a, z, d - .03, d + .03, y, y + .07, color) for y in (.12, high - .07))]
    if cross:
        w = .07
        return out + [face(line, [(a, .15), (a + w, .15), (z, high - .05), (z - w, high - .05)], color, out=.03, near=.005), face(line, [(z - w, .15), (z, .15), (a + w, high - .05), (a, high - .05)], color, out=-.005, near=-.03)]
    return out + [slab(a, z, d - .015, d + .015, .55, 1.0, color)] + [slab(a + .12 * k, a + .12 * k + .02, d - .01, d + .01, .15, high, color) for k in range(1, round((z - a) / .12))]


def basketrail(t0, t1, d0, d1, y, color, high=1.0, swell=.16):
    """An iron balustrade whose bars belly outward at the foot, over the front and both ends."""
    out, n = [], round((t1 - t0) / .16)
    for k in range(n + 1):
        t = round(t0 + (t1 - t0 - .02) * k / n, 3)
        out += [slab(t, t + .02, d0 - swell, d0 - swell + .02, y + .1, y + .5, color), wedge(t, t + .02, d0 - swell, d0, y + .48, y + .5, y + .72, color), slab(t, t + .02, d0, d0 + .02, y + .7, y + high, color)]
    out += [slab(t0, t1, d0 - .01, d0 + .03, y + high - .04, y + high + .02, color), slab(t0, t1, d0 - swell, d0 + .02, y + .08, y + .12, color)]
    for t in (t0, t1):
        m = round((d1 - d0) / .16)
        out += [slab(t - .01, t + .01, d0 + (d1 - d0) * k / m, d0 + (d1 - d0) * k / m + .02, y + .1, y + high, color) for k in range(1, m)] + [slab(t - .015, t + .015, d0, d1, v, v + .05, color) for v in (y + .08, y + high - .04)]
    return out


def wiklinowa_north(street):
    """From Waryńskiego to Portowa, photographed in September 2024."""
    wi = street("ulica Wiklinowa", "2024-09")
    choc, black, wine = "#4a342c", "#232427", "#6d2f2e"
    # the timber house on the corner
    plank, tile, cream = "#84594a", "#9a5a4e", "#e9e4d6"
    b = [q for q in clipend(0, 7.0, 0, 8.1, 3.5, 3.65, 7.6, plank, tile, drop=1.35, over=.5, out=.4)]
    b = [dict(q, pattern="timber") if q["color"] == plank else q for q in b] + [wedge(6.9, 9.6, 4.1, 6.1, 0, 3.6, 5.6, plank, pattern="timber"), wedge(6.9, 9.6, 6.1, 8.1, 0, 5.6, 3.8, plank, pattern="timber"), sheet(6.8, 9.8, 4.1, 6.1, 3.6, 5.7, tile, over=.1), sheet(6.8, 9.8, 6.1, 8.1, 5.7, 3.7, tile, over=.1)]
    b += [slab(0, 7.0, -.04, 0, 2.95, 3.08, "#54322a"), slab(0, 7.0, -.03, 0, 0, .5, "#5f3a30"), *(slab(t_, t_ + .14, -.045, 0, .5, 2.95, "#54322a") for t_ in (0, 6.86))] + [slab(3.2, 4.4, -.05, 0, 4.0, 5.55, cream)] + windows([(3.8, .85, 4.2, 5.35, 2)], WHITE, -.05) + [slab(1.8, 3.1, -.05, 0, 1.1, 2.65, cream)] + windows([(2.45, .95, 1.3, 2.45, 2)], WHITE, -.05) + diamond(5.55, 4.35, .32, 0, cream)
    L = left(8.1)
    b += [on(L, 5.7, 7.5, 1.0, 2.75, WHITE, out=.04)] + window_on(L, 6.6, 1.35, 1.15, 2.6, WHITE, out=.08, across=3)
    b += [slab(-1.5, .02, 3.9, 8.1, 0, 1.15, "#7a4638", pattern="brick"), slab(-1.42, 0, 3.98, 8.02, 1.15, 2.45, "#4d575c"), wedge(-1.8, .05, 3.6, 8.4, 2.45, 2.62, 3.1, tile, "t")] + [q for line, m in ((((-1.5, 8.1), (-1.5, 3.9)), 8), (((-1.5, 3.9), (0, 3.9)), 3)) for long in [abs(line[0][0] - line[1][0]) + abs(line[0][1] - line[1][1])] for q in [on(line, long * k / m - .04 if k else 0, long * k / m + .04 if k < m else long, 1.1, 2.5, cream, out=.02) for k in range(m + 1)] + [on(line, 0, long, y, y + .07, cream, out=.025) for y in (1.1, 1.75, 2.4)]]
    K = ((7.0, 8.1), (0, 8.1))
    b += [on(K, 2.9, 4.1, 3.95, 5.4, cream, out=.04)] + window_on(K, 3.5, .85, 4.15, 5.2, WHITE, out=.08) + [on(K, 1.2, 2.6, 1.05, 2.5, cream, out=.07)] + window_on(K, 1.9, 1.1, 1.2, 2.35, WHITE, out=.11, across=3)
    b += clump(2.2, -3.2, 5.0, 2.8, "#7a8c40", "#a8803c") + clump(6.0, -2.8, 4.4, 2.5, "#7a9044", "#b0903c") + clump(-1.4, -3.4, 3.6, 2.6, "#6d8c3c", "#d0b03c") + clump(8.8, -2.6, 3.2, 3.0, "#6d8c3c", "#7a9a44") + lane((-3.4, -5.0), (11.4, -5.0), "mesh", "#7d8080", None, ("#b0aca2", .1), 1.35, 2.8)
    wi("440522097", "Drewniany dom z naczółkiem i oszkloną werandą na rogu Waryńskiego, ul. Wiklinowa", "an old timber house of level brown planks under red-brown tiles, both gables clipped at the peak; windows in broad cream frames, a little diamond-shaped one beside them, to Waryńskiego a glazed veranda on a brick foot; tall bushes in autumn colours hide its foot on Wiklinowa. The side and the veranda were seen in May 2013, the back in September 2024.",
       [23.0036465, 53.8371391], 9.6, 8.1, colors(plank, tile, cream, "#8a6a5c", chimney="#8a4a3a"), 3.05, [flat([.2, 6.8, .2, 7.9], tile, 3.1)], b, party=False, low=[(7.02, 12, -1, 4.08, .05)], chimneys=[(3.4, 5.6, 8.4)], outer=(), walls="timber", seen="the front, the left side and the back", over=.05)
    # 16
    chalk, foot, bark = "#dad6d0", "#8f9092", "#3f3633"
    b = villa(2.4, 10.4, 0, 9.1, 8.25, 10.2, bark, over=.7) + [wedge(-.0, 2.42, 2.8, 9.1, 0, 6.6, 7.9, chalk, "t"), sheet(0, 2.42, 2.8, 9.1, 6.65, 7.95, bark, "t", over=.15), slab(2.4, 10.4, -.03, 0, 0, 1.15, foot), on(side(10.4, 9.1), 0, 5.9, 0, 1.15, foot, out=.045), slab(10.2, 10.36, -.1, 0, .1, 8.1, "#4a3430")]
    b += windows([(3.9, .5, 2.35, 3.5, 1), (5.5, .55, 2.35, 3.5, 1), (8.3, 1.5, 1.95, 3.55, 2), (4.25, .5, 5.35, 6.55, 1), (5.65, .75, .25, .85, 2), (8.75, .8, .25, .85, 2)], WHITE) + [slab(t_ - .4, t_ + .4, -.05, 0, 7.45, 7.9, "#e4e2dc") for t_ in (4.4, 7.95)] + [slab(t_ - .22, t_ + .22, -.07, -.05, 7.55, 7.8, "#3a3c40") for t_ in (4.4, 7.95)] + [slab(t_ - w_ / 2, t_ + w_ / 2, -.14, 0, y, y + .07, "#5a4a44") for t_, w_, y in ((3.9, .8, 2.2), (5.5, .85, 2.2), (8.3, 1.8, 1.8), (4.25, .8, 5.2))]
    R, deckc = side(10.4, 9.1), "#4a4642"
    b += window_on(R, 4.6, 1.1, 5.1, 6.5, WHITE) + window_on(R, 7.6, 1.1, 4.9, 6.5, WHITE) + window_on(R, 7.4, 1.0, 1.4, 3.3, choc) + [slab(10.4, 11.9, 1.2, 6.0, 1.0, 1.2, deckc), *posts((11.7,), 1.3, 3.3, deckc, .16), *posts((11.7,), 5.7, 3.3, deckc, .16), sheet(10.4, 12.1, 1.0, 6.2, 3.55, 3.2, "#8a8f90", "t", over=0, thick=.08), slab(10.4, 11.9, 6.0, 9.1, 0, 3.3, chalk), *grid(((11.88, 6.0), (11.88, 9.1)), 0, 3.1, 3.4, .95, "iron", "#8f9294")]
    b += grid(((11.85, 1.2), (11.85, 6.0)), 0, 3.2, 1.2, 1.0, "boards", deckc) + fins(10.45, 11.85, 1.25, 1.2, 1.0, "boards", deckc) + [slab(10.5, 11.8, 1.22, 1.26, .1 + .2 * k, .24 + .2 * k, deckc) for k in range(5)] + [slab(11.9 + .3 * k, 12.2 + .3 * k, 4.6, 5.8, 0, 1.1 - .27 * k, deckc) for k in range(4)] + [slab(11.7, 11.95, 3.4, 3.7, 1.9, 2.4, "#c85a3a", shape="bush", top="#6d8c44")]
    b += thujas(3.2, 10.0, -2.2, 1.3, 7, ("#5a8a34", "#4f7f30"), .9) + [dict(shape="column", rect_m=[t_, t_ + 1.7, -2.4, -.7], from_m=0, to_m=h_, color="#4a7a30", top="#5a8a38") for t_, h_ in ((-.4, 2.7), (1.4, 2.7))] + clump(-2.4, -2.6, 1.8, 1.3, "#5a8a34", "#4f7f30") + hedge(11.8, 15.4, -2.6, 1.4, 0, 1.7) + clump(13.4, .4, 2.6, 2.2, "#8aa844", "#a8a044") + [slab(3.0, 10.4, -.7, -.03, 0, .06, "#a5685a"), slab(-6.0, 2.4, -3.0, 7.0, 0, .05, "#a5a29c")]
    b += lane((-6.4, -3.6), (16.0, -3.6), "iron", "#6d4038", None, ("#a59a90", .15), 1.15, 2.6) + [q for k in range(14) for q in wheel(-5.6 + 1.6 * k, 1.12, .12, -3.62, "#6d4038", spokes=0)] + [slab(-6.0, -3.0, .4, 4.4, 0, 2.1, "#a8b0b0"), slab(-6.2, -2.8, .2, 4.6, 2.1, 2.22, "#c8a090")]
    wi("440236201", "Popielatobiały dom z tarasem z desek, ul. Wiklinowa 16", "a tall cube of the seventies in ash-white render on a grey foot under a low hipped roof of dark tiles: narrow windows scattered over the front, two little vents under the eave; at the right side a raised porch of dark grey boards under a sheet roof, behind it a low wing with a railed terrace; clipped thujas and red-brown iron with rings.",
       [23.0038900, 53.8370927], 11.7, 9.1, colors(chalk, bark, WHITE, foot, chimney="#a59a8c"), 8.2, [flat([2.5, 10.3, .1, 9.0], bark, 8.22)], b, party=False, low=[(-1, 2.38, -1, 2.78, .05), (-1, 2.38, 2.78, 12, 6.0), (10.42, 14, -1, 12, .05)], chimneys=[(6.6, 4.4, 11.0)], outer=(), rear=[(5.0, 1.4, 1.9, 1.5), (5.0, 1.4, 5.1, 1.4), (8.4, 1.2, 1.9, 1.5), (8.4, 1.2, 5.1, 1.4)], seen="the front and the right side", over=.05)
    # the blocks behind
    blk = "#c0bab0"
    b = [slab(-.2, 11.4, -.25, 4.5, 5.5, 5.68, "#4a4642"), slab(2.55, 3.35, -.05, 0, 2.7, 4.6, "#e2e0da"), slab(2.7, 3.2, -.07, -.05, 2.9, 4.4, "#5a666c"), slab(5.0, 6.3, -.05, 0, 3.5, 4.8, "#5a3f34"), slab(5.1, 6.2, -.07, -.05, 3.6, 4.7, "#4d575c"), slab(5.63, 5.67, -.08, -.07, 3.6, 4.7, "#5a3f34"), slab(5.6, 6.0, 1.6, 2.0, 5.6, 7.0, "#8a4a38")]
    b += leaves(-.4, 2.3, .2, 5.6, -.35, ("#3f5a30", "#4a6a38", "#567a40")) + leaves(.2, 2.9, .2, 2.6, -.4, ("#4a6a38", "#3f5a30", "#567a40")) + [slab(8.4, 10.6, -.06, 0, .1, 2.2, "#6d5a4c", pattern="timber_upright")]
    wi("440237118", "Budynek gospodarczy z białych bloczków w bluszczu, ul. Wiklinowa 16", "a two-storey outbuilding of white blocks left bare, at the end of the yard of no. 16, under a flat dark roof: one white and one brown window upstairs, thick ivy over its left end; the gate at the right is guessed.",
       [23.0040842, 53.8371037], 14.2, 4.4, colors(blk, "#4a4642", WHITE, "#b0aaa0"), 5.5, [flat([.1, 14.1, 1.3, 4.3], "#4a4642", 5.52)], b, party=False, outer=(), walls="brick", seen="the left half of the front, past the house", over=.05)
    # 19
    snow, graph, smoke, umberw = "#ecebe7", "#6d7476", "#5f656a", "#6a4c40"
    t, low = tent(8.3, 9.2, (4.15, 7.5), (4.15, 4.15), snow, graph, "#8a9092", over=(.8, .9), out=1.0, back=.3, low=3.33, verge="#7d8587")
    b = t + [slab(2.45, 5.85, -.96, -.8, 6.05, 6.2, "#a5a9ab"), slab(4.07, 4.23, -.95, -.82, 6.2, 7.2, "#a5a9ab"), *(face(((0, -.8), (30, -.8)), q, "#a5a9ab", out=.12) for q in ([(3.0, 6.2), (3.18, 6.2), (4.05, 6.95), (4.05, 7.1)], [(5.12, 6.2), (5.3, 6.2), (4.25, 7.1), (4.25, 6.95)]))]
    b += [slab(a, z, -.05, 0, 3.75, 5.55, "#c8c0a8") for a, z in ((2.55, 3.85), (4.6, 5.9))] + windows([(3.2, 1.0, 3.95, 5.35, 1), (5.25, 1.0, 3.95, 5.35, 1)], WHITE, -.05) + [sheet(.1, 6.9, -1.4, .02, 2.62, 3.55, "#5f676b", over=0), slab(.1, 6.9, -1.5, -1.4, 2.5, 2.72, "#4f565a")]
    b += [slab(1.05, 2.25, -.05, 0, 1.05, 2.45, smoke), *(slab(1.1, 2.2, -.07, -.05, 1.12 + .16 * k, 1.23 + .16 * k, "#7d848a") for k in range(8)), slab(5.75, 6.75, -.05, 0, 1.05, 2.45, smoke), *(slab(5.8, 6.7, -.07, -.05, 1.12 + .16 * k, 1.23 + .16 * k, "#7d848a") for k in range(8))] + [slab(2.7, 3.25, -.04, 0, .1, 2.45, umberw, pattern="brick"), slab(4.55, 5.1, -.04, 0, .1, 2.45, umberw, pattern="brick"), slab(3.3, 4.5, -.06, 0, .1, 2.4, "#ecece8"), slab(3.66, 3.74, -.08, -.06, .4, 2.1, "#33383c"), slab(3.0, 4.8, -1.0, 0, 0, .1, "#a5a29c")]
    b += pots(1.0, 2.2, -.3, .9, 4, "#c84a6a", "#5a8a40") + pots(5.6, 6.6, -.3, .75, 3, "#c84a6a", "#e8e0d8") + [slab(5.6, 5.64, -.4, -.36, 0, 1.6, "#a8402c"), slab(6.3, 6.34, -.4, -.36, 0, 1.6, "#a8402c"), *(slab(5.6, 6.34, -.4, -.36, .3 * k, .3 * k + .03, "#a8402c") for k in range(1, 6))]
    b += tree(-1.6, -1.6, 3.2, 1.4, 5.0, ("#6a8038", "#788f40", "#5c7232")) + lane((-7.0, -5.2), (9.4, -5.2), "slats", "#55595c", None, ("#b5b2ac", .5), 1.75, 3.2) + [slab(9.4, 10.3, -5.5, -4.9, 0, 1.95, "#b0aea8"), slab(-1.6, 9.3, -5.0, -1.2, 0, .05, "#6d9a40")] + [on(side(8.3, 9.2), 1.8, 2.9, 1.1, 2.4, smoke, out=.05)] + pots(-4.6, -3.4, -4.8, 1.5, 3, "#e8d0d8", "#6d9a48")
    wi("440522082", "Biały domek z szarymi belkami w szczycie, ul. Wiklinowa", "a small new house in white render under grey sheet tiles, its gable to the street crossed by pale grey timbers: two narrow windows behind cream blinds, below a skirt of grey roof over the white front door, set between panels of brown clinker, and two windows with dark shutters; pelargoniums, a clipped tree, a fence of level grey slats on a granite foot.",
       [23.0039197, 53.8373843], 8.3, 9.2, colors(snow, graph, WHITE, "#b5b3ae", chimney="#6d655f"), 3.35, [flat([.3, 8.0, .3, 8.9], graph, low + .02)], b, party=False, chimneys=[(5.9, 5.6, 8.4)], outer=[(5.6, 1.2, 1.1, 1.3)], rear=[(3.0, 1.6, .3, 2.1), (6.2, 1.2, 1.1, 1.3)], seen="the front", over=.05)
    # 18
    pearl, ruby = "#b5aea4", "#8a3a3c"
    b = saddle(0, 5.4, 1.7, 4.25, 7.8, 3.05, 5.45, 3.0, 2.7, pearl, ruby, .5, (.35, 0)) + saddle(5.4, 9.7, 1.7, 4.0, 6.3, 3.05, 5.05, 3.0, 2.7, pearl, ruby, .5, (0, .35)) + [wedge(2.5, 5.1, 0, 1.7, 0, 2.5, 2.9, pearl), sheet(2.5, 5.1, 0, 1.7, 2.5, 3.0, ruby, over=.25)]
    b = [dict(q, pattern="timber") if q["color"] == pearl else q for q in b] + windows([(1.2, 1.0, 1.0, 2.2, 2), (7.0, 1.2, 1.0, 2.2, 2)], choc, 1.7) + windows([(3.3, 1.0, 1.0, 2.1, 2)], choc) + [slab(4.1, 4.85, -.05, 0, .1, 2.1, choc)] + window_on(left(7.8), 4.6, .95, 1.0, 2.2, choc) + [on(left(7.8), 2.6, 6.0, .02, .6, "#8a8078", out=.03, pattern="timber_upright")] + window_on(((9.7, 1.7), (9.7, 6.3)), 2.3, .6, 3.4, 4.3, choc, across=1)
    b += [dict(shape="column", rect_m=[round(t_, 3), round(t_ + w_, 3), d, round(d + w_, 3)], from_m=0, to_m=h_, color=c_, top="#6d8c40") for k in range(9) for t_, d, w_, h_, c_ in [(-1.2 + 1.18 * k, -.7, 1.05 if k < 3 or k > 5 else .62, 2.55 + .16 * (k % 3), ("#4f7030", "#5a7a36", "#486a2c")[k % 3])]] + spruce(-3.0, 1.2, 3.8, 7.6, "#3f5f34") + spruce(-2.4, 9.0, 3.2, 6.8, "#4a6a48")
    b += lane((-1.3, -.95), (9.3, -.95), "pales", "#7d7870", None, None, 1.4, 1.9) + lane((9.6, .1), (12.8, .1), "iron", black, None, None, 1.6, 1.6) + [slab(9.7 + .2 * k, 9.74 + .2 * k, .06, .14, 1.6, 1.75, black) for k in range(15)] + hedge(12.9, 15.2, .3, 1.5, 0, 2.9, ("#5a7a36", "#6d8c40", "#4f7030"))
    wi("440236244", "Domek z szarym sidingiem za szpalerem tui, ul. Wiklinowa 18", "a small low house clad in pale grey siding under wine-red sheet tiles in two steps, hidden to the eaves by a row of nine clipped thujas behind old grey pales; its free corner and the gable stand open to the drive behind black iron. The windows behind the thujas are guessed; hedge and fence stand closer to the wall than in life, because the carriageway on the map comes up to the house.",
       [23.0041221, 53.8372906], 9.7, 7.8, colors(pearl, ruby, choc, "#8a8078", chimney="#a5503c"), 2.68, [flat([.2, 9.5, 1.9, 6.1], ruby, 2.72)], b, party=False, low=[(-1, 2.48, -1, 1.68, .05), (5.12, 14, -1, 1.68, .05), (2.48, 5.12, -1, 1.68, 2.3), (7.62, 14, 6.32, 9, .05)], chimneys=[(3.4, 4.4, 6.3)], outer=(), walls="timber", seen="both ends and the roof over the hedge", over=.05)
    # 22
    amber, plate, trimw = "#a5683a", "#55585a", "#ded5b8"
    b = slates(saddle(0, 9.2, 0, 3.75, 7.0, 3.05, 6.35, 3.6, 2.6, amber, plate, .45, (.3, .3)), ("#64686a", "#4a4c4e", "#70746f"), plate) + [wedge(0, 6.1, 7.0, 11.5, 0, 5.1, 3.2, amber), sheet(0, 6.1, 7.0, 11.5, 5.2, 3.3, plate, over=.15)]
    b = [dict(q, pattern="timber") if q["color"] == amber else q for q in b] + [slab(0, 9.2, -.03, 0, 0, .75, "#8a5430", pattern="timber_upright"), slab(0, 9.2, -.045, 0, .72, .82, "#7a4a2a"), slab(0, 9.2, -.04, 0, 2.55, 2.68, "#7a4a2a")] + windows([(1.7, 1.45, .95, 2.1, 4), (7.1, 1.45, .95, 2.1, 4)], trimw, -.02) + [slab(t_ - .85, t_ + .85, -.05, 0, .82, .92, trimw) for t_ in (1.7, 7.1)] + [slab(4.35, 5.15, -.06, 0, .2, 2.2, trimw), slab(4.45, 5.05, -.08, -.06, 1.5, 2.1, "#8a9294"), slab(3.9, 5.6, -.8, 0, 0, .2, "#a5a29a")]
    for line, long in ((left(7.0), 7.0), (side(9.2, 7.0), 7.0)):
        b += [on(line, 0, long, .02, .75, "#8a5430", out=.03, pattern="timber_upright"), on(line, 0, long, .72, .82, "#7a4a2a", out=.045), on(line, 0, long, 2.75, 2.88, "#7a4a2a", out=.04)] + window_on(line, long * .5, .9, 1.0, 2.2, trimw, across=2) + window_on(line, long * .45, .7, 3.6, 4.5, WHITE, across=1)
    b += [q for t_, d, w_, h_ in ((-.9, -1.4, 1.9, 9.6), (1.0, -1.7, 2.0, 10.4), (3.4, -1.5, 1.5, 9.0), (4.6, -1.8, 1.7, 10.0), (6.2, -1.5, 1.9, 9.4), (8.2, -1.6, 2.0, 8.6)) for q in [slab(t_ - .16, t_ + .16, d - .16, d + .16, 0, 2.7, "#7a5a44")] + [dict(rect_m=[t_ - w_ * f / 2, t_ + w_ * f / 2, d - w_ * f / 2, d + w_ * f / 2], from_m=round(a * h_, 2), to_m=round(z * h_, 2), shape=sh, color=c_, top=c_) for f, a, z, sh, c_ in ((.8, .22, .5, "bush", "#5a7038"), (1.0, .34, .74, "bush", "#647c3e"), (.85, .5, 1.0, "cone", "#566c36"))]]
    b += lane((-1.6, -3.2), (9.4, -3.2), "mesh", "#4f8068", None, ("#6d8a70", .2), 1.2, 2.2) + [on(((-1.6, -3.2), (9.4, -3.2)), .28 * k, .28 * k + .014, .1, 1.15, "#4f8068", out=.006, near=-.006) for k in range(39)] + clump(2.8, -2.4, 1.6, 1.3, "#6d9a40", "#7aa84a") + clump(-1.2, 1.6, 1.6, 1.5, "#8aa050", "#d08a9a") + [on(((10.9, -1.6), (10.9, 7.0)), 0, 7.0, .05 + .1 * j, .14 + .1 * j, "#8ac0a0", out=.2 - .06 * j, near=-.2) for j in range(3)]
    wi("440236896", "Drewniany dom za rzędem wysokich tui, ul. Wiklinowa 22", "a timber house of level planks stained amber over a skirting of upright boards, under a steep roof of dark slate-like plates: a cream door between two broad windows in cream frames, small ones in both gables; six thujas grown into tall trees stand close before the front, green mesh along the pavement.",
       [23.0043103, 53.8373666], 9.2, 11.5, colors(amber, plate, trimw, "#8a7a68", chimney="#9a4a38"), 2.58, [flat([.2, 9.0, .2, 6.8], plate, 2.62)], b, party=False, low=[(-1, 6.12, 7.02, 14, 2.6), (6.12, 14, 7.02, 14, .05)], chimneys=[(2.6, 4.4, 7.4)], outer=(), walls="timber", seen="the front under the trees and both sides", over=.05)
    # 24
    sand, ochre, pebble, iron = "#cfc3aa", "#b57d50", "#8f7f70", "#7d3230"
    b = [slab(-.2, 9.2, -.3, .02, 8.55, 8.75, "#6d4038"), slab(4.4, 9.2, .02, 1.45, 8.55, 8.75, "#6d4038"), slab(0, 4.4, -.02, 0, 2.75, 8.5, ochre), slab(.35, 4.05, -.035, 0, 3.25, 5.55, sand), slab(.35, 4.05, -.035, 0, 5.9, 8.45, sand), slab(4.4, 9.0, 1.38, 1.4, 2.75, 8.5, ochre), slab(4.75, 8.65, 1.365, 1.4, 3.0, 8.45, sand)] + villa(0, 9.0, 1.4, 9.4, 8.65, 11.0, "#5a4a44", over=.2)
    b += [slab(0, 4.4, -.04, 0, 0, 2.75, pebble), slab(4.4, 9.0, 1.36, 1.4, 0, 2.75, pebble)] + [slab(a, z, d - .06, d, y, y + .09, "#e2dccf") for a, z, d in ((0, 4.4, 0), (4.4, 9.0, 1.4)) for y in (.75, 1.45, 2.15)] + [slab(1.3, 3.6, -.05, 0, .7, 2.35, "#e2dccf")] + windows([(2.45, 2.0, .9, 2.2, 2)], WHITE, -.05) + [slab(1.15, 3.6, -.05, 0, 3.4, 5.4, "#ebe4d2")] + windows([(2.4, 2.05, 3.6, 5.2, 2)], WHITE, -.05) + windows([(2.25, 2.0, 6.0, 7.45, 3)], WHITE, -.035)
    b += [slab(t_ - 1.15, t_ + 1.15, -.18, 0, y, y + .08, iron) for t_, y in ((2.4, 3.3), (2.45, .72))] + deck(-.15, 9.6, 5.85, -1.1, 0, "iron", iron, "#b58a68", 1.0) + [slab(4.4, 9.5, 0, 1.4, 5.68, 5.85, "#b58a68"), sheet(.6, 4.3, -1.3, 0, 7.75, 8.0, "#4a4644", over=0, thick=.06), slab(4.2, 4.28, -1.2, -1.12, 5.85, 7.75, iron), slab(9.35, 9.55, -1.05, -.85, .2, 5.7, "#c5bda8"), slab(4.42, 4.52, -.12, 0, .1, 8.5, iron)]
    b += windows([(6.4, 1.0, 3.0, 5.0, 2), (7.6, .8, 3.9, 5.0, 1), (6.7, 1.7, 6.0, 7.45, 3)], WHITE, 1.365) + [slab(4.45, 6.9, -.6, 1.4, 2.55, 2.75, "#a59a8c")] + flight(9.6, 6.9, .1, 2.75, -.6, .6, "#8a8076", 12, iron) + fins(4.5, 6.9, -.55, 2.75, .95, "iron", iron) + [slab(9.5, 9.54, -1.0, -.96, 5.85, 8.7, "#8a8d90"), *(slab(9.1 + .06 * k, 9.94 - .06 * k, -.99, -.97, 7.6 + .25 * k, 7.63 + .25 * k, "#8a8d90") for k in range(5))]
    b += [q for t_ in (2.6, 4.0, 5.4, 7.0) for q in clump(t_, -1.6, 1.4, 1.1, "#6d8c4c", "#d8b8b0")] + clump(.2, -1.6, 1.3, 1.0, "#6d8c4c", "#7a9a58") + lane((-1.0, -3.0), (12.2, -3.0), "iron", iron, None, ("#b0aaa0", .2), 1.35, 3.2) + lane((-10.0, -3.0), (-1.0, -3.0), "iron", "#8d9294", None, ("#b0aaa0", .2), 1.35, 3.0) + tree(-3.8, 1.4, 4.2, .9, 4.6, ("#8aa844", "#9ab850", "#7a983c")) + tree(-1.6, 4.0, 3.2, .8, 3.6, ("#7a9a3c", "#8aaa48", "#6d8c38"))
    wi("440237429", "Kostka z czerwoną balustradą i kamykowym cokołem, ul. Wiklinowa 24", "a cube of three storeys in sand render framed with ochre bands on a ground floor of pebble-dash with white lines: a balcony with dark red iron runs over the whole front and round the recessed entrance corner, steps along the front lead up to a white door, a felt awning over the top window; hydrangeas behind red iron.",
       [23.0044735, 53.8374747], 9.0, 12.3, colors(sand, "#5a4a44", WHITE, pebble, chimney="#8a5a4a"), 8.55, [flat([.1, 8.9, 1.5, 9.3], "#5a4a44", 8.6), flat([.1, 4.3, .1, 1.5], "#5a4a44", 8.6)], b, party=False, low=[(4.42, 14, -1, 1.38, .05), (-1, 4.42, 9.42, 14, 7.0), (4.42, 14, 9.42, 14, .05)], chimneys=[(6.4, 5.8, 11.6)], outer=[(4.6, 1.2, 3.4, 1.4), (4.6, 1.2, 6.0, 1.4), (4.6, 1.2, .9, 1.2)], rear=[(6.6, 1.4, 3.4, 1.4)], facades=dict(left=holes((8.6, 1.3, 3.4, 1.5), (8.6, 1.3, 6.0, 1.4), (8.6, 1.3, .9, 1.2), (5.4, 1.3, 3.4, 1.5), (5.4, 1.3, 6.0, 1.4))), seen="the front and the left side", over=.05)
    # 23 and 25
    buff, foil, rusty = "#c9b494", "#dfe0de", "#9a3f30"
    b = [slab(0, 6.4, -.03, 0, 0, .9, "#a58a70"), slab(-.02, .1, -.06, 0, .1, 8.0, "#8a4a3c")]
    b += [dict(shape="column", rect_m=[t_, t_ + 1.35, -2.0, -.65], from_m=0, to_m=h_, color=c_, top="#5a8a30") for t_, h_, c_ in ((6.5, 3.2, "#4f8a2c"), (5.0, 3.0, "#5a9434"), (3.5, 3.4, "#4a8228"))] + lane((-.3, -4.6), (7.6, -4.6), "pales", "#8a4030", None, None, 1.45, 2.6) + lane((7.8, -4.6), (9.4, -4.6), "pales", "#6d3028", None, None, 1.5, 1.6) + dish(3.0, -.05, 4.7, .3) + [slab(.4, 2.6, -1.0, 0, .3, 1.0, "#8a7a6c")]
    cube(wi, "440522089", "Beżowa połowa bliźniaka z czerwoną balustradą, ul. Wiklinowa 23", "the left half of a pair of two-storey cubes: worn beige render, white windows, a brown glazed door on a balcony with red-brown iron; three clipped thujas and a fence of red-brown pales; a drive to a yard at the left.",
         [23.0044329, 53.8376504], 6.4, 9.0, 9.0, 8.2, 10.35, buff, "#6d4a42", WHITE, [(1.4, 1.35, 5.0, 6.35, 2), (4.6, 1.45, 5.0, 6.35, 2), (4.6, 1.4, 1.9, 3.3, 2), (1.25, 1.45, 1.35, 3.6, 2, "#8a4a30")], b, mirror=True, decks=((.0, 3.3, 1.3, .9, "iron", rusty, "#a59a8a"),), back=[(1.5, 1.4, 5.0, 6.3, 2), (4.6, 1.4, 5.0, 6.3, 2), (1.5, 1.4, 1.9, 3.3, 2), (4.6, 1.4, 1.9, 3.3, 2)],
         free=[(3.0, .8, 5.0, 6.2), (6.0, .8, 1.9, 3.1)], chimneys=[(.9, 4.4, 11.2)], chimney="#8a7a6a", hip=3.0, seen="the front")
    b = [slab(0, 6.5, -.03, 0, 0, .9, "#a0503c", pattern="brick"), slab(6.32, 6.44, -.08, 0, .1, 8.0, "#b5b8b8"), *(slab(.02, 6.48, -.03, 0, .95 + .24 * k, .97 + .24 * k, "#c5c7c6") for k in range(30))]
    b += spruce(2.9, -1.4, 3.2, 8.2, "#5a6a3c") + spruce(1.2, -2.6, 2.8, 6.4, "#6d7a44") + clump(4.6, -2.8, 2.8, 1.8, "#6d9a40", "#8aa84c") + clump(6.6, -2.4, 2.2, 1.6, "#6d9a40", "#7aa848") + lane((-.3, -4.6), (7.2, -4.6), "mesh", "#6d5a50", None, ("#a59a90", .1), 1.35, 2.4) + [q for a, z in ((7.2, 8.9), (8.9, 10.6)) for q in xframe(a, z, -4.6, 1.3, "#7a4a3c", cross=False)]
    b += [q for k in range(6) for q in cypress(11.7 + 1.3 * k, -3.2, 1.9, 5.4 + .3 * (k % 3), ("#4a7a2a", "#558530", "#416e24"))] + [on(side(6.5, 9.0), 0, 9.0, 0, .9, "#a0503c", out=.03, pattern="brick")]
    cube(wi, "440522083", "Połowa bliźniaka w białym sidingu, ul. Wiklinowa 25", "the right half of the same pair clad in white level siding on a brick foot: white windows two over two, two dark spruces before the party wall, a drive with a mesh gate and beyond it a tall row of thujas to the corner.",
         [23.0044968, 53.8376944], 6.5, 9.0, 9.0, 8.2, 10.35, foil, "#6d4a42", WHITE, [(1.7, 1.3, 5.0, 6.35, 2), (5.1, 1.35, 5.0, 6.35, 2), (1.7, 1.3, 2.1, 3.5, 2), (5.1, 1.35, 2.1, 3.5, 2)], b, back=[(1.7, 1.3, 5.0, 6.3, 2), (5.0, 1.3, 5.0, 6.3, 2), (1.7, 1.3, 2.1, 3.4, 2), (5.0, 1.3, 2.1, 3.4, 2)], free=[(5.4, .6, 5.2, 6.1)], chimneys=[(.6, 5.2, 11.3)], chimney="#b5afa4", pattern="timber", hip=3.0, seen="the front and the right side")
    # 26
    mustard, plumr, brun = "#a98438", "#6d3036", "#6d4428"
    t, low = tent(8.8, 7.5, (5.6, 5.85), (3.05, 2.9), mustard, plumr, "#7a4a30", at=2.7, over=(.4, .55), out=.45, back=.3, low=2.5, verge="#5a2a2c")
    b = [dict(q, pattern="timber_upright") if q["color"] == mustard else q for q in t] + [dict(q, pattern="timber") if q["color"] == mustard else q for q in broken(0, 5.2, 2.7, 5.2, .1, 0, 1.75, 3.6, 3.0, 5.0, 2.9, 2.5, mustard, plumr, .5, (.4, 0))]
    b += [slab(4.4, 6.9, -.03, 0, 2.95, 4.75, "#a07a32", pattern="timber"), slab(2.7, 8.8, -.05, 0, 2.75, 2.88, brun), slab(0, 8.8, -.04, 0, .75, .85, brun), slab(0, 8.8, -.025, 0, 0, .75, "#9a7630", pattern="timber_upright"), *(slab(t_, t_ + .16, -.05, 0, 0, 2.8, brun) for t_ in (0, 2.62, 8.64))] + windows([(5.65, .6, 4.0, 4.45, 2)], WHITE, -.03) + [slab(3.15, 4.75, -.05, 0, .85, 2.6, "#f0f0ec")] + windows([(3.95, 1.1, 1.05, 2.4, 2)], "#f4f4f0", -.05)
    b += [wedge(8.8, 10.8, 2.3, 5.4, 0, 2.6, 3.1, "#8a5230", pattern="timber"), sheet(8.8, 10.8, 2.3, 5.4, 2.62, 3.15, "#8f4a40", over=.2), slab(9.3, 10.0, 2.24, 2.3, 1.3, 2.3, "#c8ccb8"), slab(10.1, 10.75, 2.24, 2.3, .15, 2.3, "#7a4526"), slab(8.8, 11.2, 1.4, 2.3, 0, .2, "#a5a29a")] + [slab(5.55, 5.6, 3.0, 3.05, 5.8, 9.0, "#6d6d70"), *(slab(4.6 + .1 * j, 6.5 - .1 * j, 3.0, 3.03, 8.2 + .25 * j, 8.24 + .25 * j, "#6d6d70") for j in range(3))]
    b += clump(3.2, -2.0, 4.0, 1.2, "#6d8c4c", "#7a9a58") + clump(.0, -1.6, 2.6, 1.8, "#5a7a3c", "#8a5a4a") + [slab(6.6, 7.9, -1.6, -.4, 0, 1.4, "#4a6a34", shape="cone")] + clump(8.0, -1.8, 1.6, 1.6, "#6d8c6a", "#8aa080") + cypress(12.9, -.9, 2.8, 6.2) + cypress(14.6, -.7, 2.6, 5.8, ("#33502e", "#3a5832", "#2f4a2a")) + clump(11.4, 3.4, 2.4, 2.0, "#7a3a3c", "#6d8c44")
    b += lane((-1.6, -3.4), (15.6, -3.4), "iron", "#7a3a30", None, ("#a59a90", .15), 1.35, 2.7) + [q for k in range(28) for q in wheel(-1.3 + .6 * k, .62, .13, -3.42, "#7a3a30", spokes=0)]
    wi("440236232", "Musztardowy drewniany domek z ganeczkiem, ul. Wiklinowa 26", "a small timber house painted mustard yellow under wine-brown sheet tiles, its gable to the street: level planks between brown corner posts, upright ones in the gable round a field of level ones with a tiny window; a side wing with a roof of its own, a brown porch at the right; junipers, a great dark cypress, red-brown iron with a row of rings.",
       [23.0047499, 53.8376406], 10.8, 7.5, colors(mustard, plumr, WHITE, "#8a7a5a", chimney="#8a5a4a"), 2.45, [flat([2.9, 8.6, .2, 7.3], plumr, 2.5), flat([.2, 2.9, .2, 3.4], plumr, 2.5)], b, party=False, low=[(-1, 2.68, 3.62, 9, .05), (8.82, 14, -1, 2.28, .05), (8.82, 14, 2.28, 5.42, 2.4), (8.82, 14, 5.42, 9, .05)], chimneys=[(6.3, 4.6, 6.6)], outer=(), walls="timber", seen="the front", over=.05)
    # 28
    corn, oakd, foot28 = "#dccb98", "#4a3228", "#6d3430"
    b = villa(0, 9.0, 1.8, 9.9, 8.35, 10.2, "#4f3f3a", over=.6) + [slab(0, 4.7, 1.74, 1.8, 0, 1.15, foot28), slab(4.7, 9.0, -.03, 0, 0, 1.15, foot28)] + windows([(2.75, 1.3, 1.9, 3.35, 2), (2.7, 1.3, 5.0, 6.5, 2)], "#5f3a2a", 1.8) + [slab(t_ - .85, t_ + .85, 1.74, 1.8, y0, y1, oakd) for t_, y0, y1 in ((2.75, 1.7, 3.55), (2.7, 4.8, 6.7))]
    b = [q for q in b if not (q["color"] == oakd)] + [q for t_, y0, y1 in ((2.75, 1.7, 3.55), (2.7, 4.8, 6.7)) for q in (slab(t_ - .85, t_ - .7, 1.72, 1.8, y0, y1, oakd), slab(t_ + .7, t_ + .85, 1.72, 1.8, y0, y1, oakd), slab(t_ - .85, t_ + .85, 1.72, 1.8, y0, y0 + .15, oakd), slab(t_ - .85, t_ + .85, 1.72, 1.8, y1 - .15, y1, oakd))]
    b += [slab(0, .4, 1.75, 1.8, 1.15, 8.2, oakd), slab(4.7, 5.05, -.04, 0, 1.15, 4.1, oakd), slab(8.65, 9.0, -.04, 0, 1.15, 4.1, oakd), slab(4.4, 9.4, -.6, 1.8, 4.1, 4.3, oakd)] + windows([(6.9, 2.2, 1.7, 3.2, 3)], "#5f3a2a") + on_side(((4.7, 1.8), (4.7, 0)), oakd)
    b += [slab(t_, t_ + .2, -.55, -.35, 4.3, 7.0 + .9 * (t_ in (6.75,)), "#5a3a2a") for t_ in (4.5, 6.75, 9.1)] + [slab(4.5, 9.3, -.52, -.38, y, y + .16, "#5a3a2a") for y in (5.2, 6.9)] + [q for k in range(3) for q in xcross(4.7 + 1.5 * k, 6.15 + 1.5 * k, -.46, 4.35, 5.2, "#5a3a2a")] + [face(((0, -.45), (30, -.45)), q, "#5a3a2a", out=.1) for q in ([(4.7, 6.3), (4.85, 6.2), (5.35, 6.9), (5.2, 6.98)], [(6.1, 6.9), (6.6, 6.2), (6.75, 6.3), (6.25, 6.98)], [(6.95, 6.3), (7.1, 6.2), (7.6, 6.9), (7.45, 6.98)], [(8.4, 6.9), (8.95, 6.2), (9.1, 6.3), (8.55, 6.98)])]
    b += gablet(4.7, 9.0, .1, 4.5, 6.95, 7.15, 8.75, "#6d4a34", "#4f3f3a", over=.7, out=1.2) + [slab(4.45, 4.6, .0, 1.8, y, y + .14, "#5a3a2a") for y in (5.2, 6.9)] + windows([(5.8, 1.0, 4.4, 6.4, 2), (7.9, 1.2, 4.4, 6.4, 2)], "#5f3a2a", 1.75) + [slab(4.7, 9.0, 1.76, 1.8, 4.3, 7.4, "#cdb988")]
    b += pots(4.6, 9.2, -.72, 5.25, 14, "#c83a5a", "#d87a8a") + pots(4.7, 6.4, -.6, 6.3, 3, "#7a9a48", "#c85a6a") + pots(7.6, 8.8, -.6, 6.4, 2, "#7a9a48", "#c85a6a") + [slab(1.6 + .45 * k, 2.05 + .45 * k, .1, 1.3, 0, .2 * (k + 1), "#8a4a3c") for k in range(5)] + [slab(3.85, 4.7, .1, 1.8, 0, 1.15, "#8a4a3c")] + [pitch(1.6, 1.0, 3.85, 2.05, .08, .12, "#b5babc", .05), *(slab(1.7 + .7 * k, 1.74 + .7 * k, .08, .12, .2 * k + .1, 1.05 + .33 * k, "#b5babc") for k in range(4)), slab(3.85, 4.65, .08, .12, 2.05, 2.1, "#b5babc")]
    pier = "#c8a050"
    b += [dict(shape="column", rect_m=[t_, t_ + 1.5, -2.2, -.7], from_m=0, to_m=h_, color=c_, top="#4a7a34") for t_, h_, c_ in ((5.0, 3.7, "#3a6430"), (6.4, 3.9, "#427038"), (7.8, 3.7, "#3a6430"), (9.2, 3.6, "#427038"))] + lane((.0, -3.6), (12.4, -3.6), "iron", "#8a3a34", pier, (pier, .5), 1.4, 3.1, "#4a3c3a") + lane((-6.6, -3.6), (0, -3.6), "iron", "#8a3a34", pier, None, 1.5, 3.3, "#4a3c3a") + [slab(-6.4, 1.2, -3.4, 6.0, 0, .05, "#a5685a")]
    b += thujas(-9.6, -5.4, 1.0, 5.8, 4, ("#4a7030", "#56803a"), 1.8) + [slab(.35, .6, -3.8, -3.7, .7, 1.1, "#2a2a2c")]
    wi("440237026", "Słomkowy dom z drewnianą loggią pełną kwiatów, ul. Wiklinowa 28", "a tall straw-yellow house with chocolate-brown corners and window frames on a dark red foot: the right part stands forward and carries a loggia of dark timber under its own boarded gable, with crossed braces in the balustrade, curved struts and hanging baskets of pelargoniums; steps with a steel rail, yellow brick piers with arched red iron, a wall of clipped thujas.",
       [23.0048742, 53.8377440], 9.0, 9.9, colors(corn, "#4f3f3a", "#5f3a2a", foot28, chimney="#9a5a44"), 8.3, [flat([.1, 8.9, 1.9, 9.8], "#4f3f3a", 8.32)], b, party=False, low=[(-1, 4.68, -1, 1.78, .05), (4.68, 14, -1, 1.78, 4.1)], chimneys=[(3.0, 6.0, 11.2)], outer=[(5.2, 1.2, 1.9, 1.4, "#5f3a2a"), (5.2, 1.2, 5.0, 1.4, "#5f3a2a")], rear=[(3.0, 1.3, 1.9, 1.4, "#5f3a2a"), (6.4, 1.3, 5.0, 1.4, "#5f3a2a")], seen="the front and the left side", over=.05)
    # 28A
    mintg, sage, pine = "#bccfb8", "#8aa585", "#4a6a50"
    b = villa(0, 12.0, 0, 8.0, 9.6, 11.2, "#6d6a64", over=.35) + [slab(0, 12, -.02, 0, 8.45, 9.55, sage), slab(0, 12, -.03, 0, 0, 1.0, "#93ad8e")] + windows([(3.4, 1.6, 3.6, 5.0, 2), (3.4, 1.6, 6.5, 7.9, 2), (9.8, 1.75, 3.6, 5.0, 3), (9.8, 1.75, 6.5, 7.9, 3), (3.3, 1.3, 1.2, 2.0, 2)], WHITE) + [slab(t_ - .5, t_ + .5, -.06, 0, 8.65, 9.2, "#e2e6de") for t_ in (3.2, 9.8)] + [slab(t_ - .32, t_ + .32, -.08, -.06, 8.78, 9.05, "#3a4040") for t_ in (3.2, 9.8)]
    b += [q for y in (2.75, 5.9) for q in deck(-2.6, 4.9, y, -1.2, 0, "iron", "#3a3634", "#a5b09c", 1.0) + [slab(-2.6, 0, 0, 3.0, y - .17, y, "#a5b09c")] + grid(((-2.55, 3.0), (-2.55, -1.1)), 0, 4.1, y, 1.0, "iron", "#3a3634")] + [slab(-2.58, -2.44, -1.15, -1.0, 0, 5.75, "#5a4a42")] + [sheet(8.4, 11.9, -1.1, 0, 2.15, 2.95, "#5a4a44", over=0), slab(8.9, 11.3, -.06, 0, .05, 2.05, "#5a3028", pattern="timber_upright")]
    b += thujas(5.2, 7.4, -1.9, 9.4, 2, ("#3f6a2c", "#4a7634"), 1.2) + cypress(17.0, -2.4, 2.8, 7.4) + cypress(19.0, -2.2, 3.0, 8.2, ("#3d5c32", "#456638", "#36542c")) + cypress(20.8, -2.4, 2.6, 7.0) + hedge(-7.6, 4.6, -4.6, 1.5, 0, 2.0, ("#5a8a30", "#66963a", "#4f7f2a"))
    b += [q for a, z in ((7.4, 10.0), (10.05, 12.6)) for q in (slab(a, z, -4.4, -4.34, .1, 1.5, "#3f4a40"), slab(a, z, -4.36, -4.3, .1, 1.5, "#5a3a30", pattern="timber"), slab(a, a + .07, -4.44, -4.28, 0, 1.55, "#2f3a34"), slab(z - .07, z, -4.44, -4.28, 0, 1.55, "#2f3a34"), *(face(((0, -4.37), (30, -4.37)), [(a + (z - a) * f - .04, 1.5), (a + (z - a) * f + .04, 1.5), (a + (z - a) * f + .04, 1.5 + .55 * (1 - (2 * f - 1) ** 2)), (a + (z - a) * f - .04, 1.5 + .55 * (1 - (2 * f - 1) ** 2))], "#7a5a48", out=.03) for f in (.1, .22, .34, .46, .58, .7, .82, .92)))] + lane((12.9, -4.4), (15.4, -4.4), "iron", "#3a5a44", None, None, 1.5, 1.2) + lane((15.4, -4.4), (22.6, -4.4), "iron", "#4a6a5a", None, ("#a59a90", .2), 1.4, 2.4) + clump(13.6, -.6, 2.4, 1.4, "#c85a7a", "#6d9a44")
    b += [slab(13.4, 16.4, 5.6, 11.0, 0, 2.1, "#5a3a34", pattern="timber_upright"), sheet(13.2, 14.9, 5.4, 11.2, 2.1, 2.9, "#a5a8a5", "t", over=0), sheet(14.9, 16.6, 5.4, 11.2, 2.9, 2.1, "#a5a8a5", "t", over=0), face(((0, 5.6), (30, 5.6)), [(13.4, 2.1), (16.4, 2.1), (14.9, 2.85)], "#5a3a34", out=.02)]
    wi("440237292", "Miętowa kostka z balkonami na rogu, ul. Wiklinowa 28A", "a cube of three storeys in mint-green render with a darker band under the eave: at the left corner two balconies with plain iron on one post, at the right a garage behind a dark door under a little sheet roof; two thujas as slim as columns reach the eave in the middle of the front, a clipped hedge, gates of dark plates with arched lattice tops; a brown shed in the yard.",
       [23.0051729, 53.8379011], 14.5, 8.0, colors(mintg, "#6d6a64", WHITE, "#93ad8e", chimney="#6d5a50"), 9.55, [flat([.1, 11.9, .1, 7.9], "#6d6a64", 9.58)], b, party=False, low=[(12.02, 17, -1, 4.58, .05), (12.02, 17, 4.58, 7.62, 4.2), (12.02, 17, 7.62, 9, .05)], chimneys=[(7.4, 4.6, 12.0)], outer=(), rear=[(3.0, 1.5, 3.6, 1.4), (9.0, 1.5, 3.6, 1.4), (3.0, 1.5, 6.5, 1.4), (9.0, 1.5, 6.5, 1.4)], facades=dict(left=holes((2.6, 1.2, 3.6, 1.4), (2.6, 1.2, 6.5, 1.4))), seen="the front", over=.05)


def diamond(t, y, r, d, frame, glass="#4d575c"):
    line = ((0, d), (30, d))
    return [face(line, [(t, y - q), (t + q, y), (t, y + q), (t - q, y)], c, out=o) for q, c, o in ((r, frame, .04), (r * .66, glass, .055))]


def on_side(line, color):
    """The front door in a side wall by the head of the steps."""
    return [on(line, .45, 1.4, 1.15, 3.2, color, out=.05), on(line, .75, 1.1, 1.8, 2.9, "#8a9294", out=.07, near=.05)]


def xcross(a, z, d, y0, y1, color, w=.1):
    line = ((0, d), (30, d))
    return [face(line, [(a, y0), (a + w, y0), (z, y1), (z - w, y1)], color, out=.04, near=.01), face(line, [(z - w, y0), (z, y0), (a + w, y1), (a, y1)], color, out=.0, near=-.03)]


def clipend(t0, t1, d0, d1, apex, eave, ridge, wall, roof, *, drop=1.3, over=.45, out=.4, thick=.14):
    """A gable to the street and one behind, both with the peak cut off by a small hip; the walls start at 2.9 m."""
    m, half = apex, (t1 - t0) / 2
    k = (ridge - eave) / half
    c, low, n = drop / k, ridge - drop, drop * .95
    a, z, ya = t0 - over, t1 + over, eave - k * over
    b = [body([(t0, 2.9), (t1, 2.9), (t1, eave - .05), (m + c, low - .05), (m - c, low - .05), (t0, eave - .05)], d0, d1, wall)]
    loft = lambda ta, ta2, y0, y1, e0, e1: dict(shape="loft", axis="t", rect_m=[round(ta, 3), round(ta2, 3), round(d0 - out, 3), round(d1 + out, 3)], from_m=round(min(y0, y1), 3), to_m=round(max(y0, y1) + thick, 3),  # noqa: E731
                                                ends_m=[[round(e0[0], 3), round(e0[1], 3), round(y0, 3), round(y0 + thick, 3)], [round(e1[0], 3), round(e1[1], 3), round(y1, 3), round(y1 + thick, 3)]], color=roof, top=roof)
    full, cut = (d0 - out, d1 + out), (d0 - out + n, d1 + out - n)
    b += [loft(a, m - c, ya, low, full, full), loft(m + c, z, low, ya, full, full), loft(m - c, m, low, ridge, full, cut), loft(m, m + c, ridge, low, cut, full)]
    tri = lambda da, db, ea, eb, y0, y1: dict(shape="loft", axis="d", rect_m=[round(m - c, 3), round(m + c, 3), round(da, 3), round(db, 3)], from_m=round(min(y0, y1), 3), to_m=round(max(y0, y1) + thick, 3), ends_m=[[*map(lambda v: round(v, 3), ea), round(y0, 3), round(y0 + thick, 3)], [*map(lambda v: round(v, 3), eb), round(y1, 3), round(y1 + thick, 3)]], color=roof, top=roof)  # noqa: E731
    return b + [tri(full[0], cut[0], (m - c, m + c), (m - .02, m + .02), low, ridge), tri(cut[1], full[1], (m - .02, m + .02), (m - c, m + c), ridge, low)]


DATES.update({
    "439610212": (1970, 1990, "long yard building of white blocks"),
    "440049611": (1946, 1962, "timber house with a gabled front bay"),
    "440049955": (1960, 1985, "house with a wide cross gable, rebuilt after 2010"),
    "440049655": (1946, 1962, "small house in siding with a glazed veranda"),
    "440050158": (1950, 1970, "low house under a hipped roof"),
    "440050160": (1970, 1988, "two-storey cube house"),
    "440049981": (1980, 2000, "double garage"),
    "440050045": (1975, 1990, "three-storey cube house"),
    "440049997": (1946, 1962, "small house in siding under a red roof"),
    "440049868": (1965, 1985, "house of white blocks with a flat dormer"),
    "440049600": (1960, 1980, "house in blue siding with a flat dormer"),
    "440049614": (1972, 1990, "two-storey house with a timber loggia"),
    "440050127": (1965, 1985, "two-storey house with a low veranda"),
    "440050112": (1975, 1995, "farm range with a glasshouse before it"),
    "1106005641": (2012, 2022, "long low public building under a hipped roof"),
    "440049910": (1982, 2000, "tall house of brick with a very steep gable"),
    "440050092": (1946, 1962, "small timber house with a gabled dormer"),
    "440049604": (1965, 1985, "house with a two-storey bay"),
    "440049645": (1960, 1980, "house with a bay and a terrace over it"),
    "440049900": (1965, 1985, "house being rebuilt, still in bare blocks in 2019"),
    "440050142": (1946, 1962, "old house behind walnut trees"),
    "440050098": (1960, 1980, "single-storey house under a sheet roof"),
    "440049975": (1998, 2012, "workshop with rooms in the roof"),
    "439564864": (1998, 2012, "brick house under orange tiles"),
    "440522095": (1974, 1990, "two-storey cube house with loggias"),
    "440522106": (1976, 1992, "three-storey house with a gable left in bare blocks"),
    "439564799": (1985, 2002, "house with a terrace and a timber porch"),
})


def zurawia_odd(street):
    """The south-eastern side: photographed in June 2019 down to no. 13A, beyond it in August 2024."""
    zu, old = street("ulica Żurawia"), street("ulica Żurawia", "2019-06")
    choc, black, wine = "#4a342c", "#26282a", "#6d322c"
    # the long shed by the corner
    blk, felt = "#cfccc4", "#6d6f70"
    b = [body([(1.4, 3.9), (8.2, 3.9), (8.2, 5.4), (1.4, 4.35)], .05, 25.7, blk, pattern="brick"), pitch(1.0, 4.36, 8.5, 5.5, -.3, 26.1, felt, .12), body([(0, 3.7), (1.42, 3.7), (1.42, 4.3), (0, 4.1)], 21.7, 25.8, blk, pattern="brick"), pitch(-.3, 4.1, 1.5, 4.35, 21.5, 26.1, felt, .1)]
    b += [slab(3.5, 4.4, -.02, .1, 3.35, 4.15, "#6d6a64"), slab(3.6, 4.3, -.04, -.02, 3.45, 4.05, "#4d575c"), slab(5.55, 5.65, -.03, .1, 3.0, 3.2, "#3a3a3a")]
    L = ((1.4, 21.7), (1.4, 0))
    b += window_on(L, 19.6, 1.9, 1.1, 2.3, "#6d4a38", across=3) + [on(L, 14.4, 17.2, .05, 2.9, "#4a2f2a", pattern="timber_upright"), on(L, 11.6, 12.7, .05, 2.1, "#3f302a"), on(L, 9.0, 10.6, 1.3, 2.7, "#5f5a54"), on(L, 6.6, 7.6, .05, 2.2, "#5a4a40"), on(L, 3.0, 4.6, 1.2, 2.6, "#4d575c"), on(L, 1.0, 2.0, .05, 2.1, "#4a3a34")] + [slab(5.6, 6.2, 9.0, 9.6, 4.9, 6.2, "#8a5a48")]
    b += lane((-15.0, -3.4), (10.4, -3.4), "mesh", "#5a4038", None, ("#a59a90", .08), 1.25, 2.9) + [on(((-15.0, -3.4), (10.4, -3.4)), .32 * k, .32 * k + .012, .05, 1.2, "#7d6a60", out=.006, near=-.006) for k in range(79)] + clump(10.4, .4, 2.0, 1.7, "#4f7a2c", "#5a8a34")
    zu("439610212", "Długi budynek gospodarczy z białych bloczków, ul. Żurawia 1", "a long low building of white blocks left bare, its narrow end to the street, under one slope of felt that rises to the right: in the end wall a single small boarded window, along the yard dark plank gates, doors and windows of several sizes; a lawn behind wire mesh.",
       [22.9618182, 53.8484156], 8.2, 25.8, colors(blk, felt, "#6d4a38", "#b5b0a6", chimney="#8a5a48"), 3.95, [flat([1.5, 8.1, .2, 25.6], felt, 3.97)], b, party=False, outer=(), walls="brick", seen="the end wall and the side to the yard", over=.03)
    # 1
    stain, rust = "#946048", "#a5604c"
    t, low = tent(7.0, 6.0, (5.25, 6.05), (3.1, 3.1), stain, rust, "#6d3a2c", at=3.5, over=(.45, .45), out=.4, back=0, low=2.7, verge="#6d3a30")
    b = [dict(q, pattern="timber") if q["color"] == stain else q for q in t + broken(0, 10.3, 3.5, 7.0, 2.3, 2.2, 6.2, 10.2, 3.1, 7.0, 3.5, 2.7, stain, rust, .5, (.45, .35))]
    b += [sheet(round(7.3 + .55 * k, 3), round(7.3 + .55 * k + .3 + .1 * (k % 3), 3), 2.3 + .7 * (k % 4), 3.3 + .7 * (k % 4), 3.2 + .7 * (k % 4) + .16, 4.17 + .7 * (k % 4) + .16, ("#b59a90", "#a5705c", "#c0aaa0")[k % 3], over=0, thick=.03) for k in range(5)] + [slab(3.4, 7.1, -.12, 0, 2.72, 2.95, "#6d3a30"), *(slab(t_, t_ + .14, -.03, 0, 0, 2.7, "#5f3024") for t_ in (3.5, 6.86))]
    b += windows([(5.35, .85, .1, 2.25, 1), (5.3, 1.4, 3.7, 4.75, 1)], WHITE) + windows([(9.1, 1.25, .95, 2.25, 2)], WHITE, 2.2)
    timb, lumber = "#8a7a68", ("#a5825a", "#8f6d4c", "#b5946a")
    b += [slab(t_, t_ + .18, d, d + .18, 0, y, timb) for t_, d, y in ((11.4, -.6, 2.5), (13.6, -.9, 3.3), (15.6, -.8, 2.5), (11.4, 4.2, 2.5), (15.6, 4.2, 2.5))] + [pitch(11.0, 2.4, 13.7, 3.4, -1.2, 4.8, "#75695c", .1), pitch(13.7, 3.4, 16.4, 2.4, -1.2, 4.8, "#75695c", .1), face(((0, -.75), (30, -.75)), [(13.6, .7), (13.75, .55), (15.6, 2.2), (15.5, 2.35)], "#a59a88", out=.05)] + [slab(11.7, 15.4, -.3 + .1 * (k % 2), 4.2, .15 + .25 * k, .33 + .25 * k, lumber[k % 3]) for k in range(6)]
    b += clump(1.0, -1.4, 3.2, 1.7, "#5a8a34", "#6d9a40") + thujas(-3.8, .2, .4, 3.4, 3, ("#4f7a30", "#5a8636"), 1.5) + clump(7.8, -.9, 2.0, 1.9, "#7aa844", "#6d9a3c") + [slab(8.9, 10.6, -.4, 1.2, 0, 1.9, "#4f8a2c", shape="bush", top="#5a9834")] + clump(12.6, -2.3, 2.6, 1.0, "#5f8a38", "#6d9a40") + lane((-2.4, -3.2), (17.0, -3.2), "mesh", wine, None, None, 1.25, 3.2) + [on(((-2.4, -3.2), (17.0, -3.2)), .3 * k, .3 * k + .014, .1, 1.2, wine, out=.006, near=-.006) for k in range(64)]
    old("440049611", "Drewniany dom z naczółkiem i szopą na deski, ul. Żurawia 1", "a timber house of level planks stained chestnut under rusty corrugated sheet with paler patches: a gabled bay to the street with a french window and a broad white window over a skirt of roof, one more window at the right; beside it an open shed on rough posts stacked with sawn boards; dense bushes behind wine-red mesh.",
        [22.9616766, 53.8482923], 10.3, 12.7, colors(stain, rust, WHITE, "#8a8078", chimney="#4a4644"), 2.65, [flat([.2, 10.1, 2.4, 10.0], rust, 2.7)], b, party=False, low=[(-1, 3.48, -1, 2.18, .05), (7.05, 14, -1, 2.18, .05), (-1, 4.02, 10.22, 14, 2.4), (4.02, 14, 10.22, 14, .05)], chimneys=[(8.0, 6.2, 7.9)], outer=(), walls="timber", seen="the front", over=.05)
    # 3
    sandy, dark, larch, khaki = "#dedac8", "#3f454a", "#8a5236", "#b5ab84"
    t, low = tent(8.6, 5.0, (4.3, 7.7), (4.15, 4.15), sandy, dark, larch, at=.1, over=(.5, .5), out=.75, back=0, low=3.6)
    b = t + broken(0, 8.8, .1, 8.6, .1, 0, 3.9, 7.7, 4.4, 8.5, 4.4, 3.6, sandy, dark, .5, (.45, .45)) + [face(((0, -.01), (30, -.01)), [(2.5, 5.9), (6.1, 5.9), (4.3, 7.45)], "#7a3f36", out=.03, pattern="timber"), slab(0, 8.8, -.02, 0, 0, 1.35, khaki)]
    b += windows([(4.25, 2.3, 3.75, 5.1, 3), (2.6, 1.15, .75, 2.1, 2), (6.25, 1.15, .75, 2.1, 2)], WHITE) + [slab(3.0, 5.5, -.12, 0, 3.6, 3.68, "#5a4a44"), slab(2.0, 3.2, -.12, 0, .62, .7, "#5a4a44"), slab(5.65, 6.85, -.12, 0, .62, .7, "#5a4a44"), slab(.02, .12, -.1, 0, .1, 3.9, dark)]
    b += [sheet(-4.2, -.1, -1.2, 5.4, 2.55, 3.1, "#5a4a42", over=.1), *posts((-4.0, -.4), -1.0, 2.5, "#7a4a34", .16), *posts((-4.0, -.4), 4.8, 2.9, "#7a4a34", .16), face(((0, -.95), (30, -.95)), [(-3.9, 1.7), (-3.75, 1.6), (-3.0, 2.45), (-3.2, 2.5)], "#7a4a34", out=.06)]
    b += tree(-1.6, -1.8, 2.6, .8, 3.0, ("#6d4a3c", "#7a5a44", "#5f4a38")) + clump(4.4, -1.4, 2.0, 1.3, "#a5ac7a", "#c0c490") + thujas(6.4, 7.3, -1.8, 1.9, 1, ("#5a9434",), .8) + tree(9.6, -1.4, 6.0, .9, 6.6, ("#5f8a38", "#6d9a44", "#547c32")) + pots(5.7, 6.7, -.3, .7, 3, "#c83a3a")
    b += lane((-5.0, -3.8), (15.4, -3.8), "slats", "#4a4e52", "#b0aca4", ("#a5a199", .2), 1.45, 4.1, "#c5c1b8", wide=.9)
    old("440049955", "Jasny dom z szerokim szczytem pod drewnianą podbitką, ul. Żurawia 3", "a house in pale cream render on a khaki band under graphite tiles: a wide gable to the street with a honey-brown boarded underside and a field of wine-brown boards in its peak, one window in three, two below it; a timber carport at the left, an apple tree at the right, grey slats between broad piers of split concrete. The advertising board is left out.",
        [22.9615050, 53.8481274], 8.8, 7.7, colors(sandy, dark, WHITE, khaki, chimney="#8a5a4a"), 3.55, [flat([.2, 8.6, .2, 7.5], dark, 3.6)], b, party=False, outer=(), rear=[(2.6, 1.4, .9, 1.4), (6.0, 1.4, .9, 1.4)], seen="the front", over=.05)
    # 5
    siding, rusty5 = "#cbc3b0", "#9a5a4a"
    b = saddle(0, 8.6, 2.0, 6.1, 9.9, 3.3, 6.45, 3.6, 2.8, siding, rusty5, .45, (.35, .3)) + seams(-.3, 8.9, 1.6, 6.1, 2.99, 6.45, "#8a4e40", .55) + saddle(8.6, 11.0, 4.2, 6.9, 9.3, 3.4, 5.55, 3.4, 2.8, siding, rusty5, .4, (0, .3))
    b += [slab(1.95, 5.4, .02, 2.0, 0, 1.0, siding, pattern="timber"), sheet(1.8, 5.6, -.2, 2.1, 2.65, 3.3, rusty5, over=.1), slab(1.95, 5.4, .02, .1, 1.0, 2.68, "#cfd4d2"), slab(1.95, 2.05, .02, 2.0, 1.0, 2.7, "#cfd4d2"), slab(5.3, 5.4, .02, 2.0, 1.0, 2.75, "#cfd4d2"), slab(2.0, 5.35, .0, .02, 1.02, 1.45, "#a86a3a")]
    b += [slab(1.95 + .57 * k, 2.03 + .57 * k, -.03, .02, .95, 2.7, WHITE) for k in range(7)] + [slab(1.95, 5.4, -.03, .02, y, y + .07, WHITE) for y in (.95, 1.45, 2.62)] + [on(((5.4, .02), (5.4, 2.0)), .9, 1.7, .1, 2.5, WHITE, out=.04), on(((5.4, .02), (5.4, 2.0)), 1.0, 1.6, 1.2, 2.35, "#a5b0b0", out=.06, near=.04)]
    b = [dict(q, pattern="timber") if q["color"] == siding and not q.get("pattern") else q for q in b] + windows([(6.25, 1.25, 1.0, 2.35, 3)], WHITE, 2.0) + [slab(5.6, 6.9, 1.92, 1.95, 1.65, 1.7, WHITE), slab(8.35, 8.5, 1.9, 2.0, .1, 3.0, "#5a3a34"), slab(5.4, 9.4, -1.7, 2.0, 0, .05, "#a5a098"), slab(9.0, 9.5, 2.9, 3.4, 0, 1.0, "#2f5a9a")]
    b += lane((-1.6, -1.8), (8.0, -1.8), "iron", "#8a4a40", None, None, 1.4, 2.0) + lane((8.4, -1.8), (15.6, -1.8), "rays", "#7a3a34", None, None, 1.45, 3.6) + clump(-2.6, .6, 3.4, 1.7, "#6d9a40", "#7aa84a") + lane((11.6, -1.6), (11.6, 9.0), "pales", "#6d5a50", None, None, 1.4, 2.8)
    old("440049655", "Domek w sidingu z oszkloną werandą i słoneczną bramą, ul. Żurawia 5", "a small house clad in sand-coloured siding under rusty red seamed sheet: the left half of the front is a glazed veranda in white frames with ochre panels at its foot, beside it a white window with fine bars; a lower part of the same making at the right; wine-red iron and a gate whose bars spread like rays of the sun.",
        [22.9613049, 53.8479835], 11.1, 9.9, colors(siding, rusty5, WHITE, "#a59f94", chimney="#8a857c"), 2.75, [flat([.2, 8.4, 2.2, 9.7], rusty5, 2.8), flat([8.6, 10.8, 4.4, 9.1], rusty5, 2.8)], b, party=False, low=[(-1, 5.42, -1, 1.98, .05), (5.42, 14, -1, 1.98, .05), (8.62, 14, 1.98, 4.18, .05)], chimneys=[(4.8, 6.1, 7.2)], outer=(), walls="timber", seen="the front", over=.05)
    # 7
    mist, graph = "#b5bfcc", "#4f5254"
    b = villa(0, 9.2, 0, 7.1, 3.05, 6.5, graph, over=.45) + [body([(2.8, 2.6), (6.8, 2.6), (6.8, 3.2), (4.8, 5.4), (2.8, 3.2)], 7.0, 10.1, mist), pitch(2.4, 2.8, 4.8, 5.5, 5.0, 10.4, graph), pitch(4.8, 5.5, 7.2, 2.8, 5.0, 10.4, graph)] + windows([(2.2, 1.4, 1.0, 2.25, 2), (7.05, 1.55, 1.0, 2.25, 2)], WHITE) + [slab(6.3, 7.8, -.07, -.05, 1.05, 2.2, "#b5b89a"), slab(0, 9.2, -.03, 0, 0, .45, "#8a8f96"), *(slab(t_, t_ + .1, -.1, 0, .1, 2.8, "#33363a") for t_ in (.02, 9.08))]
    b += lane((-6.4, -4.2), (13.4, -4.2), "pales", "#4a3430", None, ("#8a8078", .12), 1.95, 2.8) + clump(-3.4, -1.4, 4.6, 2.9, "#6d9a40", "#7aa84a") + [slab(11.2, 11.6, -4.4, -4.26, 1.2, 1.6, "#2a2426")]
    old("440050158", "Błękitnoszary domek pod czterospadowym dachem, ul. Żurawia 7", "a low house in pale blue-grey render under a hipped roof of graphite tiles, two white windows in the front, one with its blind down, a narrower wing behind; a tall fence of dark brown pales hides its foot.",
        [22.9611518, 53.8478147], 9.2, 10.1, colors(mist, graph, WHITE, "#8a8f96", chimney="#6d5a50"), 2.95, [flat([.2, 9.0, .2, 6.9], graph, 3.0)], b, party=False, low=[(-1, 2.78, 7.12, 14, .05), (6.82, 14, 7.12, 14, .05), (2.78, 6.82, 7.12, 14, 2.6)], outer=[(3.4, 1.0, 1.0, 1.2)], facades=dict(left=holes((3.4, 1.0, 1.0, 1.2))), seen="the front above the fence", over=.05)
    # 9
    chalk, tin = "#dfe2e3", "#7a4a42"
    b = villa(0, 8.9, 1.4, 9.3, 8.15, 9.4, tin, over=.3) + [slab(4.2, 8.9, 0, 1.45, 6.0, 8.15, chalk), slab(3.95, 9.2, -.3, 1.5, 8.15, 8.32, "#6d4a42")] + windows([(6.4, 1.8, 4.7, 6.05, 3), (6.45, .75, 6.95, 7.4, 2), (6.4, 1.8, 1.6, 2.95, 3)], WHITE) + windows([(2.55, 1.15, 4.25, 6.1, 2), (2.55, .75, 6.95, 7.4, 2), (2.2, 1.5, 1.6, 2.95, 2)], WHITE, 1.4)
    b += deck(-.6, 4.18, 4.15, .1, 1.4, "iron", "#8d9698", "#c5c5bf", 1.0) + [on(((-.55, 1.4), (-.55, .2)), .16 * k, .16 * k + .025, 4.2, 5.15, "#8d9698", out=.01) for k in range(8)] + leaves(-.9, .6, 4.1, 5.6, .0, ("#8a6a4c", "#6d8c40", "#7a7a44")) + dish(9.6, .4, 3.7, .5)
    R = side(8.9, 9.3)
    b += [on(side(8.9, 12.9), 9.3, 12.9, 0, .5, "#c5c7c6", out=.02)] + window_on(R, 2.6, 1.2, 4.7, 6.0, WHITE) + window_on(R, 5.4, .8, 7.0, 7.5, WHITE) + window_on(R, 7.6, 1.2, 4.7, 6.0, WHITE)
    b += hedge(-6.0, 13.2, -5.0, 1.5, 0, 2.9, ("#5a8a2c", "#66963a", "#4f7f28")) + lane((-8.0, -6.4), (14.2, -6.4), "pales", "#54403a", None, ("#8a8078", .1), 1.7, 2.8)
    old("440050160", "Biała kostka za żywopłotem z tui, ul. Żurawia 9", "a white cube of two storeys with little attic windows under a nearly flat roof: the right half stands forward with a window in three, over the recessed left half runs a balcony with pale iron and plants; the ground floor is hidden behind a long clipped thuja hedge and brown pales, so its windows are guessed.",
        [22.9610423, 53.8476726], 8.9, 12.9, colors(chalk, tin, WHITE, "#c5c7c6", chimney="#8a5a4a"), 8.1, [flat([.1, 8.8, 1.5, 9.2], tin, 8.12), flat([5.4, 8.8, 9.3, 12.8], tin, 7.3)], b, party=False, low=[(-1, 4.18, -1, 1.38, .05), (-1, 5.28, 9.32, 14, .05), (5.28, 14, 9.32, 14, 7.2)], chimneys=[(5.0, 5.4, 10.4)], outer=(), facades=dict(left=holes((3.0, 1.2, 4.6, 1.4), (6.0, 1.2, 1.5, 1.4))), seen="the upper floor of the front and the right side", over=.05)
    # the garages of 9
    limew, brown9, gatec = "#e4e4e0", "#6d5048", "#3f302a"
    b = [wedge(0, 12.6, 0, 9.7, 3.0, 3.15, 4.65, limew), sheet(0, 12.6, 0, 9.7, 3.2, 4.72, brown9, over=.35, thick=.14)] + [q for a, z in ((2.2, 5.35), (7.6, 11.1)) for q in (slab(a, z, -.06, 0, .05, 2.35, gatec, pattern="timber_upright"), slab((a + z) / 2 - .02, (a + z) / 2 + .02, -.08, -.06, .05, 2.35, "#2a201c"))] + [slab(2.4 + .36 * k, 2.68 + .36 * k, -.08, -.06, 1.55, 2.05, "#8a9294") for k in range(8)]
    b += thujas(5.9, 7.1, -1.0, 2.9, 1, ("#4a7a2c",), .8) + thujas(.4, 1.6, -1.4, 2.4, 2, ("#5a8a34", "#4a7a2c"), .8) + thujas(11.4, 12.4, -3.4, 4.2, 1, ("#4a6a30",), 1.0) + thujas(13.6, 14.4, -4.6, 3.8, 1, ("#6d5a34",), .9) + [slab(1.0, 12.0, -14.4, 0, 0, .05, "#b0a89c")] + [dict(shape="column", rect_m=[t_, t_ + 1.5, -13.0, -11.5], from_m=0, to_m=3.0, color="#4a7a2c", top="#5a8a34") for t_ in (15.0, 16.8, 18.6)]
    b += lane((.8, -14.6), (5.2, -14.6), "pales", "#54403a", None, None, 1.75, 2.2) + lane((10.0, -14.6), (20.0, -14.6), "pales", "#5f4840", None, ("#a59a90", .1), 1.75, 2.9)
    old("440049981", "Podwójny garaż w głębi podwórza, ul. Żurawia 9", "a white double garage at the end of a paved yard under one shallow slope of brown sheet: two gates of dark planks, the left one with a row of panes; columnar thujas by the gates, a tall fence of dark brown pales on the street, its double gate drawn open.",
        [22.9610390, 53.8475296], 12.6, 9.7, colors(limew, brown9, gatec, "#b0aca4"), 2.95, [flat([.1, 12.5, .1, 9.6], brown9, 3.0)], b, party=False, outer=(), seen="the front", over=.05)
    # 11
    dun, tile11, base11 = "#b5a694", "#7a4a40", "#6d4640"
    b = hipblocks(0, 9.5, 0, 9.9, 9.45, 11.9, tile11, over=.3) + [slab(0, 4.6, 1.37, 1.4, 0, .9, base11), slab(4.6, 9.5, -.03, 0, 0, .9, "#9a8c7c"), slab(-.2, 4.6, .9, 1.4, 9.2, 9.36, "#5a3a34"), slab(4.4, 9.8, -.3, 0, 9.2, 9.36, "#5a3a34"), slab(4.64, 4.74, -.1, 0, .1, 9.2, "#5a3a34"), slab(9.36, 9.46, -.1, 0, .1, 9.2, "#5a3a34")]
    b += windows([(6.7, 1.7, .95, 2.15, 2), (6.65, 1.7, 3.55, 4.85, 2), (6.6, 1.65, 6.3, 7.5, 2)], WHITE) + windows([(2.35, 1.75, 1.05, 2.2, 2), (2.4, 1.6, 3.65, 4.9, 2), (2.4, 1.6, 5.95, 7.6, 3)], WHITE, 1.4) + [slab(t_ - w_ / 2, t_ + w_ / 2, d - .12, d, y, y + .07, "#8a7a70") for t_, w_, d, y in ((6.7, 2.0, 0, .82), (6.65, 2.0, 0, 3.42), (6.6, 1.95, 0, 6.17), (2.35, 2.0, 1.4, .92), (2.4, 1.9, 1.4, 3.52))]
    b += [slab(3.75, 4.5, 1.32, 1.4, .15, 2.3, "#6d3a2a"), pitch(2.9, 2.55, 3.95, 3.25, .5, 1.4, "#5f3a34", .08), pitch(3.95, 3.25, 5.0, 2.55, .5, 1.4, "#5f3a34", .08), slab(3.6, 4.6, .6, 1.4, 0, .15, "#a59a90")] + deck(.1, 4.5, 5.85, .3, 1.4, "iron", "#2c2a2a", "#a58a7a", 1.0) + [slab(-.1, .3, .9, 1.3, 1.2, 1.9, "#d5d5d2")]
    R = side(9.5, 9.9)
    b += window_on(R, 5.0, .7, 6.4, 7.4, WHITE, across=1) + window_on(R, 5.0, .7, 3.7, 4.7, WHITE, across=1) + [slab(3.6, 11.0, -6.2, 0, 0, .05, "#b0a398"), slab(-1.6, 3.6, -6.0, 1.3, .0, .06, "#a5705f")] + lane((-13.0, -4.4), (-.2, -4.4), "pales", "#7a5a44", None, ("#a59a90", .15), 2.0, 2.6)
    b += [slab(-6.4 + 1.3 * k, -5.3 + 1.3 * k, -1.8 + .3 * (k % 2), .4, .3 * (k % 2), .8 + .3 * (k % 3), ("#4a4c4e", "#8a8f92", "#3a3a3c", "#6d7275")[k]) for k in range(4)]
    old("440050045", "Trzypiętrowa kostka z daszkiem nad drzwiami, ul. Żurawia 11", "a tall cube of three storeys in weathered grey-beige roughcast under a hipped roof of brown sheet: three windows one over the other in the right half, in the recessed left half a balcony with black iron under the eave and a brown door beneath a tiny pointed roof; on the yard stacked trailers behind a tall plank fence. The lettered banners are left out.",
        [22.9606891, 53.8473930], 9.5, 9.9, colors(dun, tile11, WHITE, "#9a8c7c", chimney="#8a5a4a"), 9.4, [flat([.1, 9.4, 1.5, 9.8], tile11, 9.42), flat([4.7, 9.4, .1, 1.5], tile11, 9.42)], b, party=False, low=[(-1, 4.58, -1, 1.38, .05)], outer=(), facades=dict(left=dict(plain=True)), rear=[(2.6, 1.5, 3.6, 1.3), (6.8, 1.5, 3.6, 1.3), (2.6, 1.5, 6.3, 1.2), (6.8, 1.5, 6.3, 1.2)], chimneys=[(5.4, 6.8, 13.0)], seen="the front and the right side from a distance", over=.05)
    # 13
    creamy, redt = "#ddd6c0", "#b03a36"
    b = saddle(0, 8.0, 0, 3.0, 5.6, 2.9, 5.1, 3.0, 2.6, creamy, redt, .45, (.3, .35)) + [body([(0, 2.6), (2.9, 2.6), (2.9, 2.9), (1.6, 4.2), (0, 3.6)], 5.5, 7.6, creamy), pitch(-.3, 3.4, 1.6, 4.3, 4.6, 7.9, redt), pitch(1.6, 4.3, 3.2, 2.8, 4.6, 7.9, redt)]
    b = [dict(q, pattern="timber") if q["color"] == creamy else q for q in b] + [sheet(-.2 + .42 * k, -.15 + .42 * k, -.4, 3.0, 2.62 + .14, 5.24, "#96302e", over=0, thick=.03) for k in range(20)] + windows([(2.0, 1.25, .95, 2.2, 2), (5.85, 1.25, .95, 2.2, 2)], WHITE)
    R = side(8.0, 5.6)
    b += window_on(R, 3.1, 1.15, 1.1, 2.1, WHITE) + [on(R, .02, 5.58, 0, .3, "#a59a88", out=.03), on(R, 4.4, 4.9, 1.5, 1.8, "#d8d8d4", out=.12), slab(7.9, 8.0, -.1, 0, .1, 2.6, "#6d3a34")]
    pier = "#c0b094"
    b += lane((-3.0, -3.8), (10.6, -3.8), "pales", "#5f3f34", pier, ("#b0a896", .15), 1.45, 4.5, "#d0c4aa", wide=.7) + lane((9.0, -3.6), (9.0, 9.0), "pales", "#6d4a3a", None, None, 1.3, 2.8) + thujas(9.8, 10.8, 1.4, 2.6, 1, ("#4a7a2c",), 1.1)
    old("440049997", "Niski domek pod czerwoną dachówką, ul. Żurawia 13", "a small low house clad in cream siding under bright red sheet tiles, two white windows to the street, one in the right gable; brown pales between piers of yellow stone.",
        [22.9605667, 53.8472947], 8.0, 7.6, colors(creamy, redt, WHITE, "#a59a88", chimney="#8a6a5a"), 2.55, [flat([.2, 7.8, .2, 5.4], redt, 2.6)], b, party=False, low=[(2.92, 12, 5.62, 9, .05)], chimneys=[(5.4, 3.2, 6.0)], outer=(), walls="timber", seen="the front above the fence and the right side", over=.05)
    # 13A
    raw, slate13 = "#cdc9be", "#6d6a62"
    b = saddle(0, 9.1, 0, 4.3, 8.8, 5.7, 9.95, 5.8, 5.4, raw, slate13, .45, (.15, .25)) + [slab(2.2, 5.9, .35, 3.4, 5.9, 7.35, raw), sheet(2.0, 6.1, .1, 3.8, 7.38, 7.6, "#5a5650", over=.1, thick=.1)]
    b = [dict(q, pattern="brick") if q["color"] == raw else q for q in b] + windows([(4.05, 2.0, 6.15, 7.1, 3)], "#6d5a4c", .35) + windows([(6.7, 1.65, 3.0, 4.35, 2)], "#6d3f30") + [slab(2.85, 3.95, -.05, 0, 2.15, 4.15, "#dfe2e2"), slab(4.35, 4.95, -.04, 0, 3.4, 4.1, "#5f4a40"), slab(4.42, 4.88, -.05, -.04, 3.47, 4.03, "#4d575c"), slab(2.7, 5.5, -.85, 0, 1.98, 2.14, "#8f8a80"), slab(3.4, 4.0, -.04, 0, .8, 1.75, "#5f4a40")]
    b += [slab(.05, .15, -.1, 0, .1, 5.4, "#8a8d8c"), slab(8.9, 9.0, -.1, 0, .1, 5.4, "#5a4a44"), slab(0, 9.1, -.02, 0, 2.55, 2.7, "#b0aba0")] + lane((-6.6, -3.8), (0, -3.8), "pales", "#5a4038", None, None, 1.4, 3.3) + lane((0, -3.8), (12.6, -3.8), "pales", "#54403a", None, ("#8a8078", .08), 1.35, 2.6) + lane((.2, -1.4), (8.0, -1.4), "pales", "#5a4840", None, None, .65, 2.6) + clump(11.6, 1.2, 4.0, 2.2, "#6d9a40", "#7aa848")
    old("440049868", "Dom z białych bloczków z zaślepionym balkonem, ul. Żurawia 13A", "a house of white blocks that never had its render: a steep roof of worn grey plates with a flat-topped dormer, on the upper floor a boarded white door over a bare slab without a rail, one brown window and two tiny ones scattered about it; a tall brick chimney, dark brown pales.",
        [22.9604381, 53.8471475], 9.1, 8.8, colors(raw, slate13, "#6d3f30", "#a8a398", chimney="#8a857c"), 5.35, [flat([.2, 8.9, .2, 8.6], slate13, 5.4)], b, party=False, chimneys=[(5.2, 3.4, 11.4)], outer=[(4.4, 1.2, 3.0, 1.3, "#6d3f30")], walls="brick", rear=[(2.8, 1.4, 3.0, 1.3, "#6d3f30"), (6.2, 1.4, 3.0, 1.3, "#6d3f30")], seen="the front and the left side", over=.05)
    # 17
    bluesid, rust17, foot17 = "#aab8cc", "#8a5a44", "#5a3f3c"
    b = broken(0, 10.0, 3.1, 6.6, 1.7, 1.6, 5.6, 9.9, 4.2, 7.9, 4.0, 3.8, bluesid, rust17, .5, (.3, .3)) + seams(6.7, 10.2, 1.1, 5.6, 3.74, 7.9, "#7a4c3a", .5) + [slab(3.1, 6.6, 1.55, 5.0, 4.2, 6.8, bluesid), sheet(2.95, 6.75, 1.2, 5.4, 6.8, 7.1, "#6d4a40", over=.05), slab(3.1, 6.0, -.0, 1.6, 0, 4.1, bluesid)]
    b = [dict(q, pattern="timber") if q["color"] == bluesid else q for q in b] + [slab(3.05, 6.05, -.05, 1.6, 4.1, 4.22, "#d5d8da"), slab(0, 3.1, 1.56, 1.6, 0, 1.1, foot17), slab(6.0, 10.0, 1.56, 1.6, 0, 1.1, foot17)] + windows([(3.75, .85, 2.3, 3.4, 1), (5.2, 1.2, 2.3, 3.4, 2)], WHITE) + windows([(7.0, 1.4, 2.35, 3.6, 3)], WHITE, 1.6) + windows([(4.7, 1.9, 4.4, 6.2, 3)], WHITE, 1.55)
    b += fins(3.15, 5.95, .05, 4.22, .95, "iron", "#c5c8ca", ends=1.4) + [slab(3.0, 3.12, 1.5, 1.56, 4.2, 6.8, "#5a3a34"), slab(6.58, 6.7, 1.5, 1.56, 4.2, 6.8, "#5a3a34")] + dish(10.3, 2.4, 5.0, .4) + [slab(9.8, 9.9, 1.5, 1.6, .1, 3.9, "#8a8f92")]
    b += thujas(4.6, 6.2, -2.6, 5.2, 1, ("#4a7a2c",), 1.6) + thujas(-6.4, 1.6, -1.8, 4.6, 5, ("#4a7a2c", "#558734", "#416c28"), 1.7) + clump(7.6, -.6, 2.6, 2.2, "#6d8c34", "#7a9a40") + [slab(10.0, 13.6, -1.0, 12.0, 0, .05, "#b0a690")]
    b += lane((-5.0, -4.6), (9.6, -4.6), "iron", "#5a3a34", None, ("#d5d3cc", .55), 1.75, 3.6) + [slab(-5.0 + .3 * k, -4.92 + .3 * k, -4.64, -4.56, 1.72, 1.9, "#e4e4e0") for k in range(49)] + lane((9.8, -4.6), (11.0, -4.6), "iron", "#5a3a34", None, None, 1.7, 1.2)
    zu("440049600", "Dom w niebieskim sidingu z płaską lukarną, ul. Żurawia 17", "a house clad in pale blue siding on a dark brown foot under a rusty seamed roof: a bay before the front carries a small terrace, behind it rises a flat-topped dormer with a window in three; a row of thujas, brown iron with white spear points on a low white wall.",
       [22.9597976, 53.8466098], 10.0, 11.4, colors(bluesid, rust17, WHITE, foot17, chimney="#6d5a50"), 3.75, [flat([.2, 9.8, 1.8, 9.7], rust17, 3.8)], b, party=False, low=[(-1, 3.08, -1, 1.58, .05), (6.02, 14, -1, 1.58, .05), (3.52, 14, 9.92, 14, .05), (-1, 3.52, 9.92, 14, 3.2)], outer=[(4.4, 1.2, 2.3, 1.3)], rear=[(2.0, 1.2, 1.6, 1.3)], chimneys=[(7.8, 6.0, 8.7)], walls="timber", seen="the front and the right side", over=.05)
    # 19
    pale19, yolk, timb19, brown19 = "#dcd8cc", "#e2d6b0", "#4a322c", "#7a4a40"
    b = villa(0, 8.7, 1.0, 9.1, 6.65, 8.0, brown19, over=.35) + [slab(4.3, 8.7, -.01, 1.0, 0, 3.75, "#e4e6e6"), slab(4.3, 8.7, .92, 1.0, 3.9, 6.6, yolk), slab(3.7, 9.1, -.9, 1.0, 3.72, 3.92, "#a58072")] + windows([(6.0, 1.45, 1.35, 2.75, 2)], "#4a322c", -.01) + windows([(5.4, .9, 4.0, 5.9, 1), (6.9, 1.7, 4.6, 5.9, 2)], "#4a322c", .92) + windows([(2.35, 1.15, 4.3, 5.4, 1), (2.2, 1.2, 1.4, 2.7, 2)], "#4a322c", 1.0)
    b += [slab(t_, t_ + .14, -.86, -.72, 3.9, 5.95, timb19) for t_ in (3.75, 6.35, 8.9)] + [slab(3.75, 9.04, -.84, -.74, y, y + .11, timb19) for y in (4.1, 4.95, 5.85)] + [q for k in range(4) for q in xcross(3.9 + 1.28 * k, 5.1 + 1.28 * k, -.78, 4.15, 5.0, timb19)] + [sheet(3.3, 9.4, -1.3, 1.0, 5.95, 6.65, brown19, over=.0), slab(8.92, 9.02, -.8, 1.0, 4.95, 5.06, timb19), slab(8.92, 9.02, -.8, 1.0, 4.1, 4.2, timb19)] + dish(9.3, -.5, 4.4, .45) + [slab(.05, .15, .9, 1.0, .1, 6.4, "#5a3a34")]
    b += [dict(shape="column", rect_m=[t_ - w_ / 2, t_ + w_ / 2, -2.9, -2.9 + w_], from_m=0, to_m=h_ * .7, color=c_, top=c_) for t_, w_, h_, c_ in ((-3.2, 2.2, 3.6, "#4a7a28"), (2.4, 1.9, 3.7, "#447226"), (7.2, 1.9, 3.7, "#4a7a28"), (11.0, 1.9, 4.0, "#447226"), (13.8, 2.3, 4.0, "#4a7a28"))] + [dict(shape="bush", rect_m=[t_ - w_ / 2, t_ + w_ / 2, -2.9, -2.9 + w_], from_m=h_ * .42, to_m=h_, color=c_, top="#5a8a34") for t_, w_, h_, c_ in ((-3.2, 2.2, 3.6, "#4a7a28"), (2.4, 1.9, 3.7, "#447226"), (7.2, 1.9, 3.7, "#4a7a28"), (11.0, 1.9, 4.0, "#447226"), (13.8, 2.3, 4.0, "#4a7a28"))]
    fieldst = ("#6d655c", "#857a6e", "#5a534c", "#978b7e")
    b += [q for k in range(6) for line in [((-5.0 + 3.0 * k, -4.2), (-2.0 + 3.0 * k, -4.2))] for q in [on(line, 0, 3.0, -.4, .7, "#77706a", out=.2, near=-.2)] + rubble(line, 0, 3.0, .02, .68, "#5f5852", fieldst, size=.34, out=.23)[1:] + lift(lane(*line, "pales", "#4a3a36", None, None, 1.5, 3.0), .65)] + clump(9.6, .8, 2.2, 2.4, "#4a7030", "#c84a3a")
    zu("440049614", "Dom z ciemną drewnianą loggią i żywopłotem z kul, ul. Żurawia 19", "a two-storey house at the corner of Orla, off-white render under a low brown roof: before the right half a loggia of dark timber with crossed braces in the balustrade stands over the ground floor, its wall behind in egg yellow; five thujas clipped to domes, a fence of dark pales on a wall of field stones.",
       [22.9596275, 53.8464612], 8.7, 11.1, colors(pale19, brown19, "#4a322c", "#a5a199", chimney="#a0503c"), 6.6, [flat([.1, 8.6, 1.1, 9.0], brown19, 6.62)], b, party=False, low=[(-1, 4.28, -1, .98, .05), (4.28, 14, -1, .98, 3.7), (-1, 1.88, 9.12, 14, .05), (5.22, 14, 9.12, 14, .05), (1.88, 5.22, 9.12, 14, 5.9)], chimneys=[(5.0, 5.2, 9.0)], outer=(), facades=dict(left=dict(plain=True)), seen="the front and the left side", over=.05)
    # 21
    soot, trimg, lead = "#7d7670", "#c9c3b0", "#5a5450"
    b = saddle(0, 9.0, 2.2, 6.6, 10.3, 6.55, 8.1, 6.7, 6.4, soot, lead, .35, (.3, .3)) + [slab(-.25, 9.25, 1.85, 2.2, 6.3, 6.45, trimg), sheet(3.6, 9.3, -.3, 2.2, 3.3, 3.55, "#6d5a54", over=0), slab(3.7, 9.2, -.35, -.3, 3.15, 3.45, trimg)]
    b += [slab(5.0, 7.15, 2.15, 2.2, 4.0, 5.85, trimg)] + windows([(5.45, .7, 4.0, 5.6, 1), (6.45, 1.05, 4.5, 5.6, 2)], WHITE, 2.15) + [slab(3.88, 4.8, -.05, 0, 1.3, 2.95, trimg), slab(6.15, 8.6, -.05, 0, 1.35, 2.95, trimg)] + windows([(4.34, .65, 1.5, 2.8, 1), (7.35, 2.1, 1.5, 2.75, 4)], "#b5a884", -.05) + [slab(4.85, 5.95, -.06, 0, .55, 3.1, trimg), slab(4.97, 5.83, -.09, -.06, .55, 2.95, "#dcdcd4"), slab(5.05, 5.75, -.1, -.09, 1.9, 2.8, "#c5c9c4"), slab(3.95, 4.15, -.04, 0, 2.6, 3.1, "#d8d4c8", pattern="brick")]
    b += [slab(4.6, 7.0, -1.5, 0, 0, .5, "#8a857c"), slab(4.9, 6.2, -2.0, -1.5, 0, .25, "#8a857c"), slab(9.0, 9.1, -.1, 0, .1, 3.1, "#6d3a34")] + tree(1.9, -.4, 3.4, .5, 7.8, ("#6d9040", "#7aa04c", "#5f8038")) + clump(3.4, -.9, 1.4, .9, "#a06a9a", "#6d8c40") + clump(-1.4, .4, 3.2, 2.0, "#6d7a44", "#5f7038") + clump(10.4, .2, 2.4, 2.2, "#7a8c48", "#8a9a50") + clump(8.6, -1.6, 2.0, 1.0, "#8a8a4c", "#7a8c48")
    b += lane((-4.6, -3.0), (9.6, -3.0), "mesh", "#6d6058", None, None, 1.35, 3.5) + [on(((-4.6, -3.0), (9.6, -3.0)), .3 * k, .3 * k + .012, .05, 1.3, "#7d7870", out=.006, near=-.006) for k in range(47)] + lane((10.0, -3.0), (13.0, -3.0), "mesh", "#5a3a30", None, None, 1.4, 1.5)
    zu("440050127", "Ciemnoszary dom z odpadającym tynkiem na werandzie, ul. Żurawia 21", "a neglected two-storey house at the corner of Orla in nearly black cement render, its windows in broad pale surrounds: a low veranda with a white door, a small window and one of four lights stands before it under a felt roof, plaster gone at its corner; a self-sown tree before the wall, rusty mesh.",
       [22.9593848, 53.8462807], 9.0, 11.7, colors(soot, lead, WHITE, "#6d6660", chimney="#8a5a4a"), 6.35, [flat([.2, 8.8, 2.4, 10.1], lead, 6.4)], b, party=False, low=[(-1, 3.78, -1, 2.18, .05), (3.78, 14, -1, 2.18, 3.3), (5.82, 14, 10.32, 14, .05), (-1, 5.82, 10.32, 14, 5.6)], outer=[(5.4, 1.0, 1.4, 1.3), (5.4, 1.0, 4.2, 1.3)], facades=dict(left=holes((3.4, 1.1, 1.4, 1.3), (6.8, 1.1, 1.4, 1.3), (3.4, 1.1, 4.2, 1.3))), seen="the front", over=.05)
    # the farm range of 23
    barn, eaveb, azure = "#a8a294", "#8a5a44", "#2f68a8"
    b = [wedge(.1, 20.0, .55, 5.8, 4.6, 4.85, 5.75, barn), sheet(.1, 20.0, .55, 5.8, 4.9, 5.8, "#7d7a74", over=.35), slab(-.2, 20.3, .1, .22, 4.72, 4.92, eaveb)] + [sheet(20.1, 32.0, .3, 5.8, 3.05, 3.5, "#8a8d8c", over=.2)]
    b += [slab(t_ - .5, t_ + .5, .49, .55, .1, 2.2, azure) for t_ in (2.4, 6.0, 11.6, 16.4)] + windows([(4.2, .8, 1.2, 2.0, 2), (8.0, .8, 1.2, 2.0, 2), (13.8, .8, 1.2, 2.0, 2), (18.4, .8, 1.2, 2.0, 2)], WHITE, .55) + [slab(6.4, 7.5, .49, .55, 2.9, 4.2, "#4f6d84"), slab(12.6, 13.7, .49, .55, 2.9, 4.2, "#4f6d84"), slab(.2, .3, .3, .5, 0, 4.3, "#6d5a48"), slab(1.0, 1.1, .3, .5, 0, 4.3, "#6d5a48"), *(slab(.25, 1.05, .36, .42, .4 + .42 * k, .47 + .42 * k, "#6d5a48") for k in range(9)), slab(15.0, 15.6, 3.0, 3.6, 5.4, 6.5, "#8a5a4a")]
    b += glasshouse(6.4, 23.6, -8.4, -3.4, 1.75, 3.3, 12) + tree(-2.4, -8.0, 4.4, .8, 5.4, ("#547434", "#62843c", "#4a682e")) + tree(-10.0, -8.6, 3.4, .8, 3.6, ("#6d8c40", "#7a9a48", "#5f7c38")) + clump(26.0, -7.0, 3.4, 1.6, "#6d8c44", "#7a9a4c") + clump(9.6, -10.4, 2.8, 1.0, "#6d8440", "#7a9048")
    b += [q for t_, col in ((1.2, "#2f7a44"), (4.0, "#8a4a30")) for q in (slab(t_, t_ + 2.0, -13.4, -13.2, .5, .65, col), slab(t_ + .2, t_ + .32, -13.6, -13.0, .1, 1.3, col), slab(t_ + 1.5, t_ + 1.62, -13.6, -13.0, .1, .9, col), *wheel(t_ + .5, .4, .4, -13.6, "#8a5a34" if t_ < 3 else col))]
    zu("440050112", "Budynek gospodarczy z niebieskimi drzwiami i szklarnia, ul. Żurawia 23", "a long farm range at the far side of an orchard: grey render under a shallow roof with a rusty edge, sky-blue doors and little white windows, a ladder on the wall; before it stands a glasshouse with its vents open, which the map does not have, and two old field machines in the grass. The number of doors behind the glass is guessed.",
       [22.9593713, 53.8458114], 32.1, 5.8, colors(barn, "#7d7a74", WHITE, "#98938a"), 4.6, [flat([.3, 19.9, .8, 5.6], "#7d7a74", 4.62)], b, party=False, low=[(20.12, 34, -1, 2.58, .05), (20.12, 34, 2.58, 7, 3.0), (20.12, 25.8, .4, 2.58, 3.0)], outer=(), seen="the front over a garden, from 33 metres", over=.05)
    # 29
    frost, slate29, band = "#e4e6e8", "#44484c", "#5a5e64"
    b = hipblocks(0, 13.0, 0, 30.1, 3.5, 7.2, slate29, over=.6) + [slab(0, 13.0, -.02, 0, 2.95, 3.45, band), slab(-.55, 13.55, -.6, 0, 3.1, 3.2, "#33363a"), slab(3.2, 4.4, -.05, 0, .1, 2.3, "#33363a"), slab(6.4, 7.0, -.03, 0, 2.3, 2.6, "#c5c8ca")] + windows([(9.0, 1.0, 1.0, 2.4, 1), (10.9, 1.6, 1.0, 2.4, 2)], "#8a8f94") + [slab(5.6, 6.6, 3.0, 4.2, 4.6, 6.2, "#33363a"), *(slab(t_, t_ + .3, 2.6, 2.9, 4.4, 5.9, "#2c2f33") for t_ in (7.8, 8.6))]
    R = side(13.0, 30.1)
    b += [on(R, 0, 30.1, 2.95, 3.45, band, out=.03)] + [q for s_ in (2.6, 5.6, 15.4, 17.4, 19.4, 21.4, 23.4, 25.4, 27.4) for q in window_on(R, s_, 1.1, .9, 2.4, "#8a8f94")] + [slab(13.0, 15.0, 8.6, 13.4, 2.65, 2.95, WHITE), *(slab(14.6, 14.85, d, d + .25, 0, 2.65, WHITE) for d in (8.7, 13.0)), on(R, 9.6, 12.4, .1, 2.5, "#4a5258", out=.05), on(R, 10.95, 11.05, .1, 2.5, "#c5c8ca", out=.07)]
    b += clump(1.2, -3.2, 6.4, 3.4, "#8aa83c", "#7a9a38") + clump(5.6, -3.0, 4.2, 3.0, "#6d9040", "#8aa844") + clump(8.4, -2.6, 3.2, 3.6, "#4a3438", "#5a3f42") + clump(12.0, -3.2, 5.0, 3.0, "#8a9a50", "#a5ac64") + clump(6.8, -4.6, 1.6, .9, "#a5823c", "#8a8a40") + clump(9.4, -4.8, 1.4, .8, "#a5923c", "#8a8a40") + lane((-3.4, -6.4), (15.6, -6.4), "mesh", "#33383c", None, ("#8a8d8c", .1), 1.4, 2.6) + [on(((-3.4, -6.4), (15.6, -6.4)), 0, 19.0, .1 + .2 * k, .115 + .2 * k, "#3a3f44", out=.006, near=-.006) for k in range(7)]
    b += [slab(13.6, 26.0, -5.4, 24.0, 0, .04, "#b5b0a8"), *(q for t_, d in ((17.6, 10.0),) for q in (slab(t_, t_ + .12, d, d + .12, 0, 4.4, "#4a4e52"), slab(t_ - .5, t_ + .6, d - .1, d + .2, 4.4, 4.52, "#4a4e52")))]
    zu("1106005641", "Długi biały budynek pod grafitowym dachem, ul. Żurawia 29", "a long low white building with its narrow end to the street under a hipped roof of graphite tiles, a dark band under the eave: along the paved yard a row of windows and an entrance porch on white posts; big shrubs in green, gold and purple behind a mesh of graphite wire. The sign in the yard is left out.",
       [22.9580716, 53.8449880], 13.0, 30.1, colors(frost, slate29, "#8a8f94", "#5a5e64"), 3.45, [flat([.2, 12.8, .2, 29.9], slate29, 3.48)], b, party=False, outer=(), seen="the end wall over the shrubs and the south-western side", over=.05)


def glasshouse(t0, t1, d0, d1, eave, ridge, n):
    """A glasshouse along the street: glass walls and slopes held by thin white bars, a few vents standing open."""
    glass, bar, m = "#b9c9c4", "#e8ebea", (d0 + d1) / 2
    g = (t1 - t0) / n
    b = [slab(t0, t1, d0, d1, 0, .3, "#b0aca2"), slab(t0 + .05, t1 - .05, d0 + .05, d1 - .05, .3, eave, "#8aa38a"), sheet(t0, t1, d0, m, eave, ridge, glass, over=0, thick=.06), sheet(t0, t1, m, d1, ridge, eave, glass, over=0, thick=.06)]
    b += [face(line, [(0, eave - .05), (d1 - d0, eave - .05), ((d1 - d0) / 2, ridge)], "#a9bdb4", out=.0, near=-.06) for line in (((t0, d1), (t0, d0)), ((t1, d0), (t1, d1)))]
    b += [slab(t0 + g * k - .03, t0 + g * k + .03, d0 - .01, d0 + .05, .3, eave, bar) for k in range(n + 1)] + [sheet(round(t0 + g * k - .03, 3), round(t0 + g * k + .03, 3), d0, m, eave + .06, ridge + .06, bar, over=0, thick=.04) for k in range(n + 1)]
    b += [slab(t0 + g * k + .2, t0 + g * (k + 1) - .2, d0 - .35, d0 + .02, eave - .25, eave - .2, "#dfe6e4") for k in range(1, n, 3)] + [slab(t0, t1, d0 - .02, d0 + .05, eave - .05, eave + .04, bar)]
    return b + [slab(t0 - .04, t0, d0 + 1.6, d1 - 1.6, .05, 2.0, "#2f68a8")]


def zurawia_even(street):
    """The north-western side: photographed in June 2019 down to no. 14, no. 18 to 44 in August 2024."""
    zu, old = street("ulica Żurawia"), street("ulica Żurawia", "2019-06")
    choc, black, wine = "#4a342c", "#26282a", "#6d322c"
    vine = ("#5a8a34", "#6d9a40", "#4a7a2c")
    # 2
    clay, zinc, dusk, winef = "#cbb692", "#a5b0b8", "#5a5048", "#6a3230"
    t, low = tent(5.3, 9.4, (2.6, 10.55), (6.0, 5.9), clay, zinc, dusk, over=(.55, .3), out=.95, back=.4, low=5.5, verge=dusk)
    b = t + saddle(5.0, 10.5, 0, 4.9, 9.4, 6.15, 10.45, 6.6, 5.5, clay, zinc, .6, (0, .55)) + seams(5.4, 11.0, -.5, 4.9, 5.7, 10.45, "#b8c2c8", .55) + [face(((0, -.02), (30, -.02)), [(.9, 7.55), (4.35, 7.55), (2.6, 10.2)], "#b5b0a4", out=.02, pattern="brick"), slab(1.0, 4.25, -.9, -.75, 8.0, 8.14, dusk), slab(.35, 4.85, -.8, -.65, 6.75, 6.9, dusk)]
    b = [dict(q, pattern="brick") if q["color"] == clay else q for q in b]
    b += windows([(2.5, 1.9, .3, 1.15, 3), (3.55, 2.6, 3.15, 4.35, 4), (2.9, 2.4, 5.75, 6.8, 3), (7.3, 1.9, .5, 1.6, 2)], winef) + deck(-.1, 7.6, 2.75, -1.0, 0, "panel", dusk, "#a5a196", .2) + deck(.0, 5.0, 5.55, -.9, 0, "iron", dusk, "#a5a196", .9)
    b += [slab(7.7, 10.9, -1.1, .02, 2.58, 2.75, "#a5a196"), slab(7.7, 10.9, -1.05, .02, 5.35, 5.5, "#8a857a"), *(slab(t_, t_ + .3, -1.0, -.7, 0, 5.4, "#a59c88") for t_ in (7.75, 10.55)), *(slab(t_, t_ + .22, -.02, .0, 2.75, 5.35, "#b09c7c") for t_ in (9.0,))] + windows([(6.7, 1.9, 3.2, 4.4, 3), (9.6, 1.0, 2.85, 4.9, 1)], winef) + fins(7.8, 10.8, -.98, 2.75, .9, "iron", dusk) + [slab(8.4, 9.0, -.12, 0, .9, 1.7, "#dcdcd8"), face(((10.7, -1.1), (11.6, -1.5)), [(0, 5.0), (.85, 4.9), (.8, 5.45), (0, 5.55)], "#a03238", out=.02)]
    b += leaves(-.2, 5.2, 5.3, 6.4, -1.05, vine) + leaves(-.3, 9.6, 2.3, 3.3, -1.15, vine) + leaves(4.4, 5.5, 2.6, 6.6, -.45, vine) + leaves(9.4, 12.0, 2.0, 3.6, -1.35, vine) + leaves(-.4, .7, 0, 5.4, -.5, vine)
    b += clump(1.0, -3.6, 4.4, 2.2, "#5a8a38", "#e6dfe0") + clump(4.6, -3.4, 3.4, 2.2, "#5f8f3a", "#6d9a44") + spruce(6.2, -3.6, 2.0, 3.4, "#6a7f6a") + clump(8.6, -3.8, 3.0, 2.0, "#c03a4c", "#5a8a38") + clump(10.8, -4.0, 2.4, 1.6, "#c8405a", "#6d9a40") + hedge(-9.4, -1.4, -4.6, 1.3, 0, 1.5, ("#6d8c34", "#7a9a3c", "#5f7f2e")) + tree(-3.6, 2.6, 3.6, .8, 3.6, ("#5a8434", "#68943e", "#4c742c"))
    b += lane((-9.8, -5.4), (12.4, -5.4), "mesh", "#6a6d6c", None, None, 1.3, 2.8) + [slab(12.4, 12.55, -5.5, -5.35, 0, 1.8, "#b03a2c")]
    old("440049910", "Wysoki dom z żółtej cegły w dzikim winie, ul. Żurawia 2", "a tall house of straw-coloured brick with one very steep narrow gable under pale zinc sheet and a long wing beside it: beams across the peak, wine-red windows, balconies and an open corner loggia on square posts, all grown over with vines; a small red flag, roses, peonies and shrubs behind wire mesh.",
        [22.9612995, 53.8482232], 10.5, 9.4, colors(clay, zinc, winef, "#a59c88", chimney="#8a5a4a"), 5.45, [flat([.2, 10.3, .2, 9.2], zinc, 5.5)], b, party=False, outer=[(3.4, 1.8, 3.2, 1.2, winef), (6.6, 1.6, .5, 1.1, winef)], walls="brick", rear=[(2.6, 1.8, 3.0, 1.4, winef), (7.4, 1.8, 3.0, 1.4, winef)], seen="the front and the right side", over=.05)
    # 4
    mahog, corr = "#5a2a22", "#7a3440"
    b = broken(0, 7.1, 2.55, 5.45, 1.0, 0, 3.0, 6.4, 3.05, 5.95, 3.7, 2.6, mahog, corr, .5, (.35, .35)) + [wedge(0, 6.6, 6.4, 10.1, 2.4, 4.3, 3.1, mahog), sheet(0, 6.6, 6.4, 10.1, 4.35, 3.15, corr, over=.15), slab(2.55, 5.45, .35, 1.1, 2.6, 3.2, mahog)] + gablet(2.6, 5.4, .3, 3.4, 2.9, 4.6, 6.15, mahog, "#4a3034", over=.4, out=.4)
    b = [dict(q, pattern="timber") if q["color"] == mahog else q for q in b] + [sheet(-.3 + .3 * k, -.26 + .3 * k, -.5, .3, 2.6 + .13, 3.35 + .13, "#8a4450", over=0, thick=.03) for k in range(26)] + windows([(4.05, .8, 3.45, 4.65, 2)], WHITE, .3) + windows([(3.0, .75, .8, 2.15, 1), (5.45, .8, .85, 2.15, 1)], WHITE) + [slab(0, 7.1, -.03, 0, 2.45, 2.6, "#4a221c"), slab(3.3, 3.34, 1.0, 1.04, 5.0, 8.6, "#4a4a4c")]
    b += tree(1.4, -1.0, 2.6, .3, 2.5, ("#6d9a40", "#7aa848", "#5f8a36")) + tree(6.0, -1.4, 3.2, .3, 3.3, ("#7aa03c", "#8ab048", "#6d9034")) + tree(9.0, 5.6, 2.8, .8, 3.6, ("#7aa03c", "#6d9034", "#8ab048")) + tree(14.0, -.4, 5.0, .4, 4.4, ("#5a8430", "#689438", "#4c742a")) + [slab(12.0, 12.5, 1.0, 1.5, 0, .9, "#a5a9ab")]
    b += lane((-6.0, -4.4), (7.4, -4.4), "pales", "#5a3432", None, None, 1.55, 2.2) + lane((7.5, -4.4), (9.2, -4.4), "pales", "#8a3f34", None, None, 1.6, 1.7) + [q for a, z in ((9.3, 12.2), (12.2, 15.0)) for q in (slab(a, z, -4.42, -4.36, .1, .5, "#7a4438"), slab(a, z, -4.42, -4.34, 1.38, 1.44, "#7a4438"), *(slab(v, v + .07, -4.44, -4.34, 0, 1.44, "#7a4438") for v in (a, z - .07)), *(slab(a + .3 * k, a + .3 * k + .012, -4.4, -4.38, .5, 1.4, "#8d7a72") for k in range(1, 10)))]
    old("440050092", "Mahoniowy drewniany domek z lukarną, ul. Żurawia 4", "a small timber house of level planks stained deep mahogany under wine-red corrugated sheet, with a tall gabled dormer over the middle of the front; white windows half hidden by fruit trees, a garden behind, dark red pales and a pair of old mesh gates.",
        [22.9611055, 53.8480064], 7.1, 10.1, colors(mahog, corr, WHITE, "#7a6a60", chimney="#5a5450"), 2.55, [flat([.2, 6.9, .2, 6.2], corr, 2.6), flat([.2, 6.4, 6.2, 9.9], corr, 2.45)], b, party=False, low=[], chimneys=[(5.6, 3.4, 6.7)], outer=[(3.0, .8, 1.0, 1.2)], walls="timber", seen="the front", over=.05)
    # the house with the bay
    pebb, claret, redsh = "#c2bdb6", "#5a2a30", "#b0383a"
    b = saddle(0, 10.3, 2.6, 6.9, 11.0, 4.9, 8.75, 5.2, 4.6, pebb, redsh, .5, (.35, .4)) + [slab(3.4, 7.2, 0, 2.8, 4.4, 6.65, pebb), wedge(3.4, 7.2, 0, 4.6, 6.6, 6.66, 7.6, pebb), sheet(3.4, 7.2, 0, 5.2, 6.7, 7.7, "#6d2f34", over=.35), slab(3.0, 7.6, -.42, -.32, 6.45, 6.72, claret)]
    b += windows([(5.75, 1.55, 1.2, 2.9, 2), (5.8, 1.5, 4.6, 6.15, 2)], WHITE) + [slab(5.02, 6.48, -.09, -.02, y0, y1, "#dcd6c8") for y0, y1 in ((1.45, 2.85), (5.0, 6.1))] + [slab(5.02, 6.48, -.1, -.09, y0 + .1 * k, y0 + .1 * k + .015, "#c0baa8") for y0, n in ((1.45, 14), (5.0, 11)) for k in range(n)] + [slab(4.9, 6.6, -.14, 0, y, y + .07, "#5a3a34") for y in (1.08, 4.48)]
    b += windows([(2.3, 1.1, 1.3, 2.8, 2)], WHITE, 2.6) + [slab(1.8, 2.8, 2.52, 2.55, 1.6, 2.75, "#dcd6c8"), slab(0, 10.3, 2.57, 2.6, 0, .8, "#6d4038", pattern="brick")] + [slab(8.2, 9.2, 2.54, 2.6, .5, 2.6, "#d5c9a8"), *posts((10.0, 13.2), -.3, 3.9, "#4a322c", .2), sheet(7.2, 13.8, -.8, 2.8, 3.95, 4.5, redsh, over=0), slab(7.2, 13.8, -.86, -.8, 3.8, 4.0, claret), slab(7.4, 10.2, .4, 2.6, 0, .45, "#6d4a44"), slab(8.0, 10.0, .0, .4, 0, .22, "#6d4a44")]
    b += pots(7.6, 9.8, .3, .45, 3, "#5a8a3c", "#6d9a44") + thujas(12.0, 17.0, 5.0, 2.6, 4, ("#3f6a2c", "#4a7632"), 1.0) + [slab(9.6, 14.0, -3.0, 9.0, 0, .05, "#b0a89c")] + lane((-3.0, -3.2), (14.6, -3.2), "pales", "#5a3a34", None, None, 1.55, 2.9) + [slab(10.6, 11.4, -3.6, -3.3, .8, 1.25, "#26282a")]
    old("440049604", "Szary dom z wykuszem i roletami, ul. Żurawia", "a house in grey pebble render: a two-storey bay with its own nearly flat wine-red eave stands before a steep roof of red tiles, white windows with cream blinds half down; at the right a long red roof on dark posts covers the entrance and the drive; plum-brown pales. The left third of the picture is blurred, so that end is guessed.",
        [22.9609882, 53.8478750], 10.3, 13.1, colors(pebb, redsh, WHITE, "#6d4038", chimney="#8a5a4a"), 4.55, [flat([.2, 10.1, 2.8, 10.8], redsh, 4.6)], b, party=False, low=[(-1, 3.38, -1, 2.58, .05), (7.22, 14, -1, 2.58, .05), (-1, 6.78, 11.02, 16, .05), (6.78, 14, 11.02, 16, 3.6)], outer=[(5.4, 1.2, 1.3, 1.4)], rear=[(8.4, 1.4, 1.2, 1.4)], chimneys=[(7.8, 7.2, 9.8)], seen="the bay and the right side", over=.05)
    # 6
    fawn, foil6, brown6, foot6 = "#cbbca4", "#9aa0a0", "#5a3a30", "#9a9d9c"
    b = broken(0, 10.6, 3.6, 7.1, 1.8, 1.7, 6.0, 10.6, 4.35, 7.7, 4.0, 3.9, fawn, foil6, .3, (.25, .3)) + seams(-.2, 3.5, 1.5, 5.9, 4.2, 7.6, "#b0b5b5", .5) + [slab(3.6, 7.1, 1.75, 5.4, 4.2, 6.75, fawn), slab(3.3, 7.4, 1.4, 5.8, 6.75, 6.98, "#6d4638"), slab(3.5, 7.2, -.12, 1.75, 4.2, 4.42, "#5a4a42"), slab(3.6, 7.1, -.03, 0, 0, 1.0, foot6), slab(0, 3.6, 1.67, 1.7, 0, 1.0, foot6), slab(7.1, 10.6, 1.67, 1.7, 0, 1.0, foot6)]
    b += windows([(2.4, 1.45, 2.05, 3.45, 2), (9.0, 1.45, 2.05, 3.45, 2)], brown6, 1.7) + windows([(5.6, 2.2, 2.0, 3.4, 3)], brown6) + windows([(4.6, .75, 4.95, 5.85, 1), (6.1, .75, 4.95, 5.85, 1)], WHITE, 1.75) + fins(3.6, 7.1, -.05, 4.42, .95, "iron", "#8a5a48", ends=1.5) + dish(3.7, 1.2, 6.2, .5) + pots(1.7, 3.1, 1.55, 2.0, 4, "#c83a44", "#8a9ab0")
    b += [on(((3.6, 1.7), (3.6, 0)), .35, 1.25, 1.1, 3.4, "#4a3028", out=.05), on(((3.6, 1.7), (3.6, 0)), .6, 1.0, 2.2, 3.1, "#8a8a80", out=.07, near=.05)] + [slab(2.1, 3.6, .1, 1.7, 0, 1.05, "#a59a88")] + flight(.3, 2.1, .05, 1.05, .2, 1.4, "#a59a88", 6, "#33302e") + pots(2.2, 3.4, .1, 1.1, 2, "#d0a83c", "#6d8c44") + [slab(.05, .15, 1.6, 1.7, .1, 4.0, "#4a322c"), slab(3.64, 3.74, -.12, 0, .1, 4.2, "#4a322c"), slab(4.0, 4.1, -.12, 0, .1, 4.2, "#5a4a42")]
    b += clump(4.8, -1.6, 2.2, 1.6, "#6d9a40", "#c5c8b0") + clump(7.4, -1.8, 2.6, 1.5, "#6d8c44", "#7a9a4c") + cypress(-5.0, 1.2, 2.6, 4.7, ("#40642c", "#4a7032", "#385a28")) + clump(-10.4, 1.0, 3.2, 2.2, "#7a94a0", "#6d8c94") + thujas(-3.0, -1.0, 5.4, 2.6, 3, ("#5a8a34", "#4a7a2c"), .9) + [slab(-1.3, -.4, .4, 1.1, 0, 1.0, "#2f62a8")] + tree(-8.6, 7.0, 6.0, 1.2, 7.4, ("#4f7a30", "#5c8838", "#446c2a"))
    b += lane((-5.0, -3.4), (-3.6, -3.4), "iron", "#4a3a36", None, None, 1.4, 1.4) + lane((.3, -3.4), (1.9, -3.4), "iron", "#4a3a36", None, None, 1.4, 1.6) + [q for k in (0, 1, 2, 3, 4, 17, 18, 19, 20, 21, 22) for q in wheel(-4.85 + .3 * k, 1.42, .14, -3.42, "#4a3a36", spokes=0)] + [slab(2.0, 2.7, -3.6, -3.1, 0, 1.3, "#7a6a5c", pattern="timber_upright"), slab(2.0, 2.7, -3.6, -3.1, 1.3, 1.65, "#6d9a44", shape="bush", top="#c86a8a")] + lane((2.8, -3.4), (11.0, -3.4), "mesh", "#7d9ab0", None, None, 1.3, 2.7) + lane((-13.4, -3.4), (-9.8, -3.4), "pales", "#5a4a44", None, None, 1.5, 1.8)
    old("440049645", "Beżowy dom z tarasikiem nad wykuszem, ul. Żurawia 6", "a beige house on a grey foot under a steep roof of silvery sheet: in the middle a bay with a small railed terrace on top, over it a flat-topped dormer with two little windows, a brown door in the side of the bay at the head of a flight of steps full of flower pots; iron gates whose bars end in loops, drawn open where the drive runs through. The right third of the picture is blurred, so that end repeats the left one.",
        [22.9607557, 53.8476846], 10.6, 12.9, colors(fawn, foil6, brown6, foot6, chimney="#6d7a7c"), 3.85, [flat([.2, 10.4, 1.9, 10.4], foil6, 3.9)], b, party=False, low=[(-1, 3.58, -1, 1.68, .05), (7.12, 14, -1, 1.68, .05), (-1, 4.18, 10.62, 16, .05), (7.32, 14, 10.62, 16, .05), (4.18, 7.32, 10.62, 16, 3.2)], outer=[(5.0, 1.2, 2.0, 1.4, brown6)], facades=dict(left=dict(plain=True)), chimneys=[(3.0, 6.2, 8.2)], seen="the left half of the front and the bay", over=.05)
    # 14
    blocks, insul, steel, oaky = "#d8d5cc", "#8d8f92", "#46525a", "#96532c"
    t, low = tent(8.9, 5.0, (5.5, 7.6), (4.35, 4.35), blocks, steel, "#4a4644", at=2.1, over=(.6, .6), out=.7, back=0, low=3.95)
    b = t + broken(0, 10.1, 2.1, 8.9, .1, 0, 4.0, 8.3, 4.45, 8.65, 4.1, 3.95, blocks, steel, .5, (.4, 0))
    b = [dict(q, pattern="brick") if q["color"] == blocks else q for q in b] + [slab(0, 3.0, -.03, 0, 0, 4.0, insul), on(left(8.3), 0, 8.3, 0, 4.1, insul, out=.03), slab(8.0, 9.9, -.03, 0, .1, 3.0, "#e2e2de"), slab(9.7, 9.95, -.06, 0, 2.9, 3.35, "#3a3a3c")]
    b += windows([(4.75, .85, 4.75, 6.3, 1), (5.75, .85, 4.75, 6.3, 1), (6.75, .85, 4.75, 6.3, 1)], oaky) + windows([(1.9, .8, 2.0, 3.35, 1)], WHITE, -.03) + windows([(9.0, 1.7, 1.9, 3.35, 2)], oaky, -.03)
    b += [body([(t0, 0), (t1, 0), (t1, 4.1), (t0, 4.1)], d, .05, "#b5b2ab") for t0, t1, d in ((4.0, 7.4, -.45), (4.45, 6.95, -.8), (4.95, 6.45, -1.0))] + [slab(3.9, 7.5, -.55, .05, 4.1, 4.25, "#8f8c86"), slab(4.35, 7.05, -.9, -.5, 4.1, 4.24, "#8f8c86")] + windows([(5.7, .75, 1.6, 3.4, 1)], oaky, -1.0) + [slab(6.65, 6.92, -.85, -.8, 1.7, 3.3, "#4d575c")]
    b += [slab(10.1, 14.2, .6, 7.6, 0, 3.75, blocks, pattern="brick"), slab(11.0, 13.6, .53, .6, .05, 2.4, "#8a4a26", pattern="timber"), slab(10.8, 13.8, .5, .6, 2.4, 2.6, "#a5a29a"), *saddle(10.1, 14.2, .6, 4.0, 7.6, 3.95, 6.9, 4.0, 3.7, blocks, steel, .9, (0, .4)), slab(10.15, 10.3, -.2, -.05, 0, 3.4, "#5a7a9a"), slab(14.2, 14.35, -.1, .05, 0, 3.4, "#5a7a9a")]
    b += cypress(3.0, -2.2, 2.4, 4.8, ("#4a7a28", "#55862e", "#416e24")) + cypress(6.8, -2.6, 2.2, 3.0, ("#558a2c", "#4a7a28", "#609636")) + thujas(10.4, 11.2, -2.6, 1.6, 1, ("#558a2c",), .8)
    b += [on(((-3.6, -4.2), (12.2, -4.2)), 0, 15.8, 0, .55, "#a09a90", out=.18, near=-.18)] + lift(lane((-3.6, -4.2), (12.2, -4.2), "mesh", "#8a3f38", None, None, 1.1, 2.6), .5) + lane((12.2, -4.2), (17.4, -4.2), "mesh", "#8a3f38", None, None, 1.2, 2.6) + [on(((-3.6, -4.2), (17.4, -4.2)), .3 * k, .3 * k + .012, .5, 1.55, "#9a6a62", out=.006, near=-.006) for k in range(53)]
    old("440049900", "Dom w rozbudowie z półokrągłym wykuszem, ul. Żurawia 14", "a house in the middle of being enlarged, in June 2019 still without render: walls of white blocks patched with brick, the left part under grey insulation, new blue-grey tiles, a wide gable with three tall brown windows over a rounded bay, a garage wing with a brown gate at the right that is newer than the map; two thujas, red mesh on a concrete wall. The later colour is not known.",
        [22.9601666, 53.8471960], 10.1, 8.3, colors(blocks, steel, oaky, "#a5a29a", chimney="#8a5a4a"), 3.9, [flat([.2, 9.9, .2, 8.1], steel, 3.95)], b, party=False, outer=(), facades=dict(right=dict(plain=True)), walls="brick", seen="the front", over=.05)
    # 18
    tar, ashen, slabs = "#7a7876", "#9a9180", "#7d7972"
    b = slates(saddle(0, 10.0, 2.0, 6.1, 10.1, 4.0, 7.8, 4.0, 3.6, ashen, slabs, .45, (.35, .35)), ("#8f8b84", "#6a665f", "#9a968e"), slabs) + [wedge(3.6, 6.5, 0, 2.0, 0, 2.7, 3.6, ashen), sheet(3.6, 6.5, 0, 2.0, 2.75, 3.75, slabs, over=.25)] + windows([(2.0, 1.2, 1.1, 2.4, 2), (8.0, 1.2, 1.1, 2.4, 2)], "#8a4a2c", 2.0) + [slab(4.6, 5.5, -.05, 0, .3, 2.3, "#5a4438"), slab(3.9, 6.2, -1.4, 0, 0, .3, "#98938a")]
    R, L = ((10.0, 2.0), (10.0, 10.1)), ((0, 10.1), (0, 2.0))
    b += [on(R, 0, 8.1, 0, 3.6, tar, out=.02), face(R, [(0, 3.6), (8.1, 3.6), (8.1, 3.95), (4.1, 7.7), (0, 3.95)], tar, out=.02)] + window_on(R, 4.4, 1.1, 4.3, 5.4, WHITE) + window_on(R, 5.4, .95, 1.2, 2.5, WHITE)
    for q_ in ((2.0, 1.0, 2.6), (5.8, 1.0, 2.6)):
        b += [on(L, q_[0] - 1.0, q_[0] + 1.0, .95, 2.75, "#d8d5cc", out=.03)] + window_on(L, q_[0], 1.4, 1.15, 2.6, "#9a5028", out=.08)
    b += [on(L, 3.4, 4.6, 4.1, 5.5, "#d0ccc2", out=.03), on(L, 3.0, 3.6, 4.4, 5.3, "#a5604a", out=.04, pattern="brick")] + window_on(L, 4.1, .7, 4.4, 5.2, "#9a5028", out=.08, across=1)
    b += tree(1.6, -3.4, 6.6, 1.2, 6.6, ("#5f8a34", "#6d9a3e", "#547c2e"), "#6d6458") + tree(7.4, -3.2, 7.4, 1.4, 8.8, ("#6d9a3a", "#7aa844", "#5f8a32"), "#8a8478") + [slab(6.9, 7.9, -3.7, -2.7, 0, 2.6, "#8a8478")] + lane((-1.0, -5.2), (10.0, -5.2), "mesh", "#5a4a40", None, None, 1.2, 2.8) + clump(-3.4, -3.6, 3.0, 1.8, "#5f7f34", "#6d8c3c") + [slab(-3.6, -2.8, 1.0, 1.8, 0, 1.0, "#c5c0b5")]
    zu("440050142", "Stary dom za orzechami, ul. Żurawia 18", "an old single-storey house under a steep roof of worn grey plates, hidden from the street by two great walnut trees: only its gables show, the north-eastern one in dark grey cement render with two white windows, the other in patchy beige plaster with bare brick, rust-brown windows in pale surrounds. The front with its little porch is guessed.",
       [22.9599820, 53.8470208], 10.0, 10.1, colors(ashen, slabs, "#8a4a2c", "#8a857a", chimney="#9a5a44"), 3.55, [flat([.2, 9.8, 2.2, 9.9], slabs, 3.6)], b, party=False, low=[(-1, 3.58, -1, 1.98, .05), (6.52, 14, -1, 1.98, .05), (3.58, 6.52, -1, 1.98, 2.5)], outer=(), chimneys=[(4.0, 6.4, 8.9)], seen="both gables; the front only through the leaves", over=.05)
    # 20
    milk, sandb, cocoa = "#eceae4", "#cfc2ac", "#75453c"
    b = saddle(0, 10.6, 0, 4.2, 8.4, 3.95, 7.7, 4.6, 3.5, milk, cocoa, .5, (.3, .3)) + seams(-.2, 10.8, -.4, 4.2, 3.6, 7.7, "#653a32", .5) + [wedge(0, 10.6, 8.4, 10.7, 3.5, 4.7, 4.3, milk), wedge(0, 8.0, 10.7, 12.8, 3.4, 4.3, 3.9, milk), sheet(0, 10.6, 8.4, 10.7, 4.72, 4.32, cocoa, over=.1), sheet(0, 8.0, 10.7, 12.8, 4.32, 3.95, cocoa, over=.15)]
    b += [slab(0, 10.6, -.02, 0, y, y + .28, sandb) for y in (1.5, 2.3, 3.1)] + [slab(0, 10.6, -.03, 0, 0, .55, "#6d4840"), *(slab(t_, t_ + .12, -.1, 0, .1, 3.5, "#5a3830") for t_ in (.05, 10.43))] + windows([(2.4, 1.45, 1.25, 2.6, 2), (8.4, 1.45, 1.25, 2.6, 2)], WHITE, -.02) + [slab(4.7, 5.7, -.06, 0, .5, 2.6, "#6d4434"), pitch(4.0, 2.75, 5.2, 3.5, -1.1, 0, cocoa, .08), pitch(5.2, 3.5, 6.4, 2.75, -1.1, 0, cocoa, .08), slab(4.4, 6.0, -1.0, 0, 0, .5, "#a5a199"), slab(9.6, 10.3, -.04, -.02, 2.75, 3.0, "#2f4a8a")]
    b += tree(5.6, -2.8, 3.6, .3, 3.8, ("#7a9a34", "#8aaa40", "#6d8c2e")) + clump(2.6, -1.4, 1.6, 1.6, "#4f8a30", "#5a9438") + clump(.6, -2.0, 1.4, 1.6, "#6d8c40", "#c8a08a") + cypress(-3.4, -1.0, 3.0, 4.6, ("#4a7228", "#547e30", "#406622")) + cypress(-5.6, .2, 2.4, 4.0, ("#4a7228", "#547e30", "#406622")) + clump(-9.0, -1.6, 4.4, 2.6, "#6d9a40", "#5f8a38") + clump(12.6, -1.0, 4.6, 2.6, "#5f8a34", "#7a9a40") + tree(18.0, 1.0, 6.6, 1.0, 6.4, ("#5f8a34", "#c86a34", "#6d9a3e")) + pots(1.0, 4.0, -.6, 0, 4, "#c84a3c", "#6d9a44") + [slab(10.2, 10.8, -.9, -.4, 0, .9, "#2f5ab0")]
    b += lane((-12.0, -5.0), (17.6, -5.0), "pales", "#7a3f34", None, ("#a59a90", .1), 1.7, 3.0)
    zu("440050098", "Biały domek w beżowe pasy, ul. Żurawia 20", "a low white house striped with level beige bands under a brown seamed roof along the street: two white windows, the door between them under a small pointed canopy, almost hidden by a bush; a long roof runs down behind, a dense garden with cypresses and a rowan, red-brown pales along the whole plot.",
       [22.9596121, 53.8467363], 10.6, 12.8, colors(milk, cocoa, WHITE, "#6d4840", chimney="#a84e3a"), 3.45, [flat([.2, 10.4, .2, 10.5], cocoa, 3.5), flat([.2, 7.8, 10.5, 12.6], cocoa, 3.42)], b, party=False, low=[(8.02, 14, 10.72, 15, .05)], chimneys=[(5.0, 4.6, 8.5)], outer=[(4.2, 1.2, 1.25, 1.3)], facades=dict(left=holes((8.4, 1.2, 1.25, 1.3))), seen="the front and the left side from a distance", over=.05)
    # 44
    stonew, tile44, pearl, gablec = "#dccfb4", "#6d4438", "#e8e4d8", "#8a5a44"
    b = villa(1.2, 20.0, 0, 10.1, 5.0, 10.95, tile44, over=.55, gap=((9.05, 11.55), (14.45, 16.95)), dm=.1) + [q for c, d, up in ((5.2, 1.2, 1.3), (10.3, -.02, 0), (15.7, -.02, 0)) for q in gablet(c - 1.25, c + 1.25, d, d + 3.4, 4.0, 5.9 + up, 7.3 + up, stonew, tile44, over=.4, out=.45) + windows([(c, 1.35, 4.45 + up * 1.5, 5.95 + up, 2)], "#7a5038", d) + [slab(c - .7, c + .7, d - .16, d - .1, 4.35 + up * 1.7 + .28 * k, 4.4 + up * 1.7 + .28 * k, "#6d4438") for k in range(3)]]
    b = [dict(q, pattern="brick") if q["color"] == stonew else q for q in b] + [slab(8.0, 11.2, -.03, .02, .05, 3.35, "#33302f"), slab(8.3, 10.9, -.04, -.03, .05, 1.6, "#1f1e1e"), slab(13.6, 17.0, -.05, 0, .05, 3.35, "#7d858a", pattern="timber"), *(slab(a, z, -.02, 0, 0, 4.6, pearl) for a, z in ((11.5, 13.3),)), slab(12.1, 12.9, -1.2, -.3, 0, 1.3, "#2f6a4a")]
    C = ((.1, 3.9), (6.0, 0))
    b += [on(C, .2, 6.9, 2.9, 4.0, pearl, out=.03), on(C, 1.6, 5.2, .3, 2.6, "#8a9296", out=.04), *(on(C, 1.6 + .9 * k, 1.68 + .9 * k, .3, 2.6, WHITE, out=.06, near=.02) for k in range(5)), on(C, 1.6, 5.2, 1.4, 1.48, WHITE, out=.06, near=.02)]
    b += [pitch(17.6, 3.3, 19.6, 4.6, -1.9, .1, tile44, .1), pitch(19.6, 4.6, 21.6, 3.3, -1.9, .1, tile44, .1), body([(18.0, 3.2), (21.2, 3.2), (19.6, 4.4)], -1.6, 0, "#8a6048", pattern="timber"), *posts((18.1, 21.0), -1.6, 3.2, "#8a6048", .18), slab(18.6, 19.6, -.05, 0, .1, 2.4, "#6d4838")] + pots(18.2, 21.0, -1.9, .3, 4, "#c84a3c", "#6d9a44")
    b += tree(4.4, -2.6, 2.0, 1.0, 4.2, ("#a5b040", "#8aa03c", "#b5ba4c")) + clump(-1.6, -6.6, 5.4, 1.5, "#dfe0cc", "#8aa858") + clump(-8.6, -6.4, 4.4, 1.2, "#c8882c", "#7a9a40") + clump(-12.4, -4.4, 5.0, 3.4, "#a03a30", "#8a6a34") + thujas(-13.4, -12.0, -7.4, 3.6, 1, ("#5a8a2c",), 1.1) + thujas(-6.0, -4.6, -1.0, 2.6, 1, ("#5a7a34",), 1.6) + tree(27.0, -2.4, 9.0, .6, 6.6, ("#5f8438", "#6d9240", "#547630"))
    b += lane((-13.0, -8.4), (3.6, -8.4), "mesh", "#4f6a58", None, ("#a5a199", .1), 1.35, 2.7) + lane((3.6, -8.4), (7.4, -8.4), "iron", black, None, None, 1.8, 1.9) + lane((14.2, -8.4), (28.0, -8.4), "iron", black, None, None, 1.7, 2.8) + [slab(7.6, 17.4, -8.2, -.1, 0, .05, "#a5a5a4")]
    zu("440049975", "Warsztat z trzema lukarnami w brązowym dachu, ul. Żurawia 44", "a workshop faced in pale split brick under a big hipped roof of brown sheet tiles: three gabled dormers with little balconies, one gate standing open and one of grey panels, the left corner cut away with a broad window, at the right a small porch with a pointed roof of brown timber; flower beds, hydrangeas, black iron. The lettering on the wall is left out.",
       [22.9569343, 53.8444329], 20.0, 10.1, colors(stonew, tile44, "#7a5038", "#a59a88", chimney="#8a4a38"), 4.95, [flat([1.4, 19.8, 1.5, 9.9], tile44, 5.0)], b, party=False, outer=[(5.0, 1.6, 1.2, 1.4, "#7a5038")], walls="brick", rear=[(5.0, 1.8, 1.2, 1.4, "#7a5038"), (14.0, 1.8, 1.2, 1.4, "#7a5038")], chimneys=[(11.0, 6.4, 12.0)], seen="the front", over=.05)


def zawilcowa_middle(street):
    """Nos. 10 and 12, between the blurred houses and the steel-blue roof of no. 8."""
    za = street("ulica Zawilcowa", "2024-09")
    burgundy, orange, black = "#8a5c54", "#c0643c", "#2c2c2e"
    # 10
    b = broken(0, 12.0, 7.8, 12.0, 2.2, 0, 5.5, 12.0, 4.45, 9.2, 4.5, 3.95, burgundy, orange, .5, (.45, .45)) + [slab(1.05, 7.25, .75, 3.6, 5.0, 6.45, burgundy), sheet(.85, 7.45, .75, 4.4, 6.5, 8.3, orange, over=.3)]
    b = [q for q in b if not (q["color"] == burgundy and q["rect_m"][0] >= 7.7 and q["rect_m"][2] < 4.7)]
    b = [dict(q, pattern="brick") if q["color"] == burgundy else q for q in b] + [wedge(7.8, 12.0, 4.8, 5.5, 3.95, 8.4, 9.1, burgundy, pattern="brick"), wedge(11.6, 12.0, 2.4, 4.8, 3.95, 6.3, 8.4, burgundy, pattern="brick"), slab(11.6, 12.0, 2.4, 4.8, 0, 3.95, burgundy, pattern="brick"), slab(7.8, 12.0, 2.4, 4.8, 3.0, 3.2, "#c5beb0"), slab(7.8, 12.0, 4.76, 4.8, 3.9, 6.0, "#b0a090")]
    b += windows([(2.25, 1.45, 5.15, 6.25, 2), (6.25, 1.45, 5.15, 6.25, 2)], WHITE, .75) + windows([(2.35, 1.7, .5, 2.7, 3)], WHITE) + fins(1.4, 3.3, -.12, .4, .9, "iron", black) + [slab(8.6, 11.3, 4.7, 4.8, .05, 2.5, "#e4e4e0", pattern="timber")] + windows([(9.6, 1.5, 3.3, 5.3, 2)], WHITE, 4.76) + fins(7.85, 11.6, 2.46, 3.2, .95, "iron", "#5a3a30") + [slab(7.62, 7.74, -.12, 0, .1, 4.1, "#8a5a44"), slab(-.02, .1, -.12, 0, .1, 4.1, "#8a5a44")]
    b += dish(4.6, 4.9, 10.0, .3) + window_on(left(12.0), 3.4, 1.0, 1.1, 2.3, WHITE) + window_on(left(12.0), 8.0, .8, 1.2, 2.0, WHITE) + thujas(-1.6, .1, -1.6, 4.4, 1, ("#4a7a2c",), 1.2) + thujas(-4.0, -2.4, -2.0, 3.8, 2, ("#4a7a2c", "#558734"), 1.2) + thujas(3.0, 4.2, -2.6, 2.0, 1, ("#5a8a34",), .9) + clump(8.0, -3.6, 2.6, 1.6, "#5f3a40", "#6d4a4a") + [slab(8.2, 13.0, -7.2, 4.6, 0, .05, "#a5685a")]
    b += lane((-6.0, -7.4), (8.8, -7.4), "iron", black, "#b0503a", ("#b0503a", .5), 1.75, 3.7, "#4a4a4e") + lane((9.2, -7.4), (16.6, -7.4), "iron", black, None, None, 1.75, 3.7) + lane((14.0, 4.0), (14.0, -7.0), "iron", black, "#b0503a", ("#b0503a", .35), 1.5, 2.8, "#4a4a4e")
    za("439564864", "Dom z ciemnoczerwonej cegły pod pomarańczową dachówką, ul. Zawilcowa 10", "a house of dark wine-red clinker, one colour without bands, under glowing orange tiles: a long dormer with two white windows, below it one french window behind a little iron rail, at the right the roof runs out over a loggia above the recessed garage; black iron between red brick piers.",
       [22.9942343, 53.8343276], 12.0, 12.0, colors(burgundy, orange, WHITE, "#6d4038", chimney="#8a4a40"), 3.9, [flat([.2, 7.6, .2, 11.8], orange, 3.95), flat([7.6, 11.8, 5.0, 11.8], orange, 3.95)], b, party=False, low=[(7.82, 14, -1, 4.78, .05)], chimneys=[(5.2, 5.0, 10.7)], outer=(), walls="brick", rear=[(3.0, 1.8, .4, 2.1), (8.4, 1.4, 1.0, 1.4)], seen="the front and the left side", over=.05)
    # 12
    ivory, zinc, bordo, timb = "#ddd6c0", "#9fb0ba", "#5f3230", "#6d3f30"
    t, low = tent(4.4, 11.1, (2.2, 9.35), (7.6, 7.3), ivory, "#6d5f5c", "#8a5a44", front=1.6, over=(.7, .6), out=2.0, back=.3, low=5.9, verge="#e0dfd8")
    b = t + [slab(4.0, 8.9, 2.0, 8.6, 5.9, 8.35, ivory), slab(3.8, 9.2, 1.7, 8.8, 8.35, 8.55, "#5a5450"), wedge(8.8, 12.0, .3, 7.2, 3.6, 4.5, 9.2, ivory), wedge(8.8, 12.0, 7.2, 11.1, 3.6, 9.2, 5.6, ivory), sheet(8.8, 12.0, .3, 7.2, 4.55, 9.3, zinc, over=.25), sheet(8.8, 12.0, 7.2, 11.1, 9.3, 5.65, zinc, over=.25), wedge(4.4, 8.9, 8.5, 11.1, 5.9, 8.2, 6.2, ivory), sheet(4.4, 8.9, 8.6, 11.1, 8.3, 6.25, zinc, over=.1)]
    b += [slab(-.05, 8.95, -.06, 2.05, 5.75, 5.98, "#5a4640"), slab(-.05, 8.95, -.08, -.03, 5.98, 6.02, "#8a5a4a")] + fins(.0, 8.9, .0, 5.98, 1.0, "boards", timb, ends=1.6) + windows([(2.6, 1.9, 6.2, 7.5, 3)], "#7a4a34", 1.6) + windows([(6.6, 2.4, 6.4, 7.6, 3)], "#7a4a34", 2.0) + dish(4.5, .6, 7.3, .5)
    b += windows([(1.0, 1.0, 2.6, 4.3, 1), (6.05, 1.55, 2.75, 4.4, 2)], "#7a4a34") + [slab(4.3, 5.35, -.06, 0, .1, 2.45, "#6d747a"), slab(4.55, 4.7, -.08, -.06, .4, 2.1, "#a5acb0")] + windows([(6.6, 1.2, .25, 1.0, 2), (8.0, .9, .25, 1.0, 1), (1.2, 1.2, .3, 1.1, 2)], "#7a4a34") + [slab(0, 8.9, -.03, 0, 0, .12, "#8a7a6c")]
    b += [sheet(3.4, 13.4, -1.6, .02, 4.5, 4.95, "#5a4640", over=0, thick=.09), slab(3.4, 13.4, -1.62, -1.54, 4.36, 4.5, timb), *posts((3.6, 8.7, 10.4, 13.2), -1.55, 4.45, timb, .15)] + [face(((0, -1.5), (30, -1.5)), q, timb, out=.08) for q in ([(3.7, 3.2), (3.85, 3.05), (5.1, 4.4), (4.85, 4.4)], [(8.75, 3.2), (8.65, 3.0), (7.4, 4.4), (7.65, 4.4)][::-1])]
    b += [slab(8.7, 12.0, -1.5, .3, 1.35, 1.55, "#6d4a3c"), *fins(8.75, 10.3, -1.45, 1.55, 1.0, "boards", timb), on(((12.0, -1.5), (12.0, .3)), 0, 1.8, 1.4, 1.5, timb)] + flight(12.6, 10.4, .05, 1.55, -1.5, -.4, "#6d4a3c", 8, timb) + windows([(9.6, 1.0, 1.6, 3.5, 2)], "#7a4a34", .3) + clump(6.2, -2.6, 1.6, 1.2, "#6d9a40", "#c84a5a") + clump(8.4, -2.8, 1.6, 1.5, "#5a8a38", "#c84a5a") + [slab(11.2, 13.8, -4.0, -2.9, 0, 1.2, "#2f7a44")]
    b += lane((-5.0, -6.2), (13.0, -6.4), "pales", "#3f3230", "#d5d0c4", ("#c5c0b4", .25), 1.4, 3.9, "#b5b0a4", wide=.55) + lane((13.6, -6.4), (19.0, -6.4), "iron", black, "#d5d0c4", None, 1.5, 2.6, "#b5b0a4", wide=.55)
    za("439564799", "Kremowy dom z tarasem i drewnianym gankiem, ul. Zawilcowa 12", "a cream house of odd parts: a gable with a very deep verge at the left and a set-back upper floor open on a terrace behind boards over the whole front; below, a brown timber roof on posts shelters a grey door and a raised porch with steps; at the right a long slope of zinc; dark pales between piers of white brick. The left end is blurred in the pictures and partly guessed.",
       [22.9940485, 53.8341908], 12.0, 11.1, colors(ivory, zinc, "#7a4a34", "#a59a88", chimney="#a05a44"), 5.85, [flat([.1, 8.7, .2, 11.0], zinc, 5.9)], b, party=False, low=[(8.92, 14, -1, .28, .05), (8.92, 14, .28, 14, 3.7)], chimneys=[(7.6, 5.4, 9.6)], outer=(), rear=[(2.4, 1.6, 2.6, 1.4, "#7a4a34"), (6.4, 1.6, 2.6, 1.4, "#7a4a34")], seen="the right two thirds of the front", over=.05)


def wiklinowa_cubes(street):
    """Nos. 19 and 21, seen past the blurred part of the pictures."""
    wi = street("ulica Wiklinowa", "2024-09")
    # 19
    butter, slate, maroon, sandst = "#ecd9b4", "#45484c", "#7a3f38", "#c0a070"
    b = villa(0, 9.5, 0, 10.5, 8.05, 10.2, slate, over=.75) + [slab(-.4, 5.9, -1.25, 1.6, y - .2, y, "#5a4a44") for y in (1.35, 4.45)] + [slab(0, 5.6, 1.58, 1.6, 1.35, 7.95, sandst, pattern="brick"), slab(5.6, 9.5, -.03, 0, 0, .95, maroon), slab(-.35, 5.85, -1.2, 1.6, 0, 1.15, maroon), *(slab(t_, t_ + .32, -1.1, -.78, 1.35, 4.25, butter) for t_ in (-.2, 2.6, 5.4)), slab(0, .35, 0, 1.6, 4.45, 8.0, butter), slab(5.3, 5.65, 0, 1.6, 1.35, 8.0, butter), slab(0, 5.6, 0, 1.6, 7.7, 8.0, butter)]
    b += windows([(7.7, 1.65, 5.2, 6.6, 2), (7.7, 1.65, 2.2, 3.6, 2)], WHITE) + windows([(4.0, 1.4, 4.55, 6.7, 2), (3.6, 1.6, 1.45, 3.6, 2), (1.6, 1.0, 5.3, 6.6, 1)], WHITE, 1.58) + fins(-.35, 5.85, -1.2, 4.45, .95, "iron", "#3a2f2c", ends=1.2) + fins(-.35, 4.0, -1.2, 1.35, .9, "iron", "#3a2f2c") + flight(5.9, 4.1, .05, 1.35, -2.2, -1.3, "#a5988c", 7, "#3a2f2c")
    b += pots(-.3, 5.8, -1.4, 4.75, 9, "#c83448", "#d84a5a") + [q for y in (4.75, 1.75) for q in pots(6.9, 8.6, -.22, y, 4, "#c83448", "#d84a5a")] + dish(3.9, -1.0, 6.2, .55, color="#e4d0c4") + [slab(9.2, 9.32, -.1, 0, .1, 7.9, "#4a4442"), slab(.0, .1, -.1, 0, 4.5, 7.9, "#4a4442")]
    R = side(9.5, 8.5)
    b += [q for s_, w_, y0, y1 in ((5.0, .6, 4.9, 6.4), (6.2, .6, 4.9, 6.4), (5.0, .6, 2.0, 3.4), (6.2, .6, 2.0, 3.4), (2.6, .6, 7.2, 7.6), (6.6, .5, 7.2, 7.6)) for q in window_on(R, s_, w_, y0, y1, WHITE, across=1)] + [on(R, 0, 8.5, 0, .95, maroon, out=.03)]
    b += [slab(t_ - .6, t_ + .6, d - .6, d + .6, .1, 1.35, "#5a8a2c", shape="bush", top="#6d9a38") for t_, d in ((3.4, -4.6), (5.8, -4.0), (8.2, -3.2))] + clump(.2, -5.6, 4.6, .8, "#c83448", "#d85a68") + clump(-1.6, -2.8, 3.4, 1.7, "#8aa840", "#6d9a38") + thujas(6.8, 7.6, -2.4, 2.1, 1, ("#8a9a30",), .9) + tree(-3.8, -1.8, 2.0, 1.0, 2.6, ("#8a9a38", "#7a8a30", "#9aa844")) + clump(3.0, -2.6, 2.2, .9, "#8a9a90", "#7a9048") + hedge(10.6, 13.4, -4.6, 1.8, 0, 2.3, ("#5a8a2c", "#66963a", "#4f7f28"))
    b += lane((-5.4, -8.0), (4.6, -8.0), "pales", "#6a3a34", None, ("#a5563f", .3), 1.35, 1.9) + lane((9.8, -8.0), (12.6, -8.0), "pales", "#8a4030", None, None, 1.4, 1.4) + [slab(4.6, 9.6, -8.0, -4.8, 0, .05, "#a5685a")]
    wi("440522095", "Maślana kostka z loggiami pełnymi pelargonii, ul. Wiklinowa 19", "a cube of two storeys in butter-yellow render on a maroon foot under a low hipped roof of dark tiles: in the left half two loggias one over the other lined with sandy brick, the upper balcony and every sill hung with red pelargoniums; bushes clipped to balls, a bed of red begonias, a tall thuja hedge, dark red-brown pales.",
       [23.0040470, 53.8374717], 9.5, 10.5, colors(butter, slate, WHITE, maroon, chimney="#a84e3a"), 7.95, [flat([.1, 9.4, 1.7, 10.4], slate, 7.98), flat([5.7, 9.4, .1, 1.7], slate, 7.98)], b, party=False, low=[(-1, 5.58, -1, 1.58, .05), (8.42, 14, 8.52, 14, .05)], chimneys=[(7.2, 5.0, 10.9)], outer=(), rear=[(2.6, 1.5, 2.2, 1.4), (6.0, 1.5, 2.2, 1.4), (2.6, 1.5, 5.2, 1.4), (6.0, 1.5, 5.2, 1.4)], seen="the front and the right side", over=.05)
    # 21
    cement, peach, biscuit, bark = "#b5ab98", "#c47a4e", "#ddd0b4", "#5f4640"
    t, low = tent(7.4, 9.1, (3.75, 10.55), (7.55, 7.4), "#cdc6b2", bark, "#7a5a4c", over=(.9, 1.0), out=1.1, back=.4, low=7.0)
    b = [dict(q, pattern="brick") if q["color"] == "#cdc6b2" else q for q in t] + [slab(0, 7.4, -.03, 0, y0, y1, c) for y0, y1, c in ((6.1, 7.05, peach), (4.95, 6.1, biscuit), (4.1, 4.95, peach))]
    b += windows([(2.45, 1.25, 7.25, 8.2, 2), (5.1, 1.25, 7.25, 8.2, 2)], WHITE) + windows([(5.35, 1.5, 4.55, 5.8, 2), (2.0, 1.5, 4.55, 5.8, 2)], WHITE, -.03) + windows([(5.4, 1.3, 1.5, 2.8, 2), (2.0, 1.3, 1.5, 2.8, 2)], WHITE) + [slab(7.24, 7.36, -.12, 0, .1, 7.2, "#c5c0b5")]
    R = ((7.4, 0), (7.4, 2.7))
    E_, F_ = ((9.75, 2.7), (9.75, 7.5)), ((7.4, 2.7), (9.7, 2.7))
    b += [on(q, 0, z, y0, y1, c, out=.03) for q, z in ((R, 2.7), (F_, 2.3), (E_, 4.8)) for y0, y1, c in ((4.95, 6.0, biscuit), (4.1, 4.95, peach))] + [on(R, 0, 2.7, 6.0, 7.05, peach, out=.03), on(side(7.4, 9.1), 2.7, 9.1, 6.4, 7.0, peach, out=.03)]
    b += [wedge(7.4, 9.75, 2.7, 7.5, 5.9, 6.95, 6.2, "#cdc6b2", "t"), sheet(7.4, 9.75, 2.7, 7.5, 7.05, 6.25, bark, "t", over=.35)] + window_on(R, 1.5, .85, 4.5, 5.7, WHITE, out=.07) + window_on(R, 1.5, .8, 1.9, 2.8, "#8a5a48", glass="#a5aca8", across=1) + window_on(E_, 2.2, 1.2, 4.5, 5.7, WHITE, out=.07) + window_on(E_, 2.2, 1.0, 1.6, 2.7, WHITE)
    b += spruce(6.9, -2.2, 3.0, 4.6, "#8aa0a0") + clump(4.4, -1.4, 2.8, 1.1, "#5a8a34", "#6d9a40") + clump(9.4, -2.4, 2.4, 1.3, "#b5b040", "#8aa040") + clump(1.0, -1.6, 2.0, 1.0, "#c84a5a", "#6d9a40") + lane((.4, -4.4), (10.4, -4.4), "pales", "#7a3f34", None, None, 1.35, 2.6) + lane((10.6, -4.4), (12.6, -4.4), "pales", "#7a3f34", None, None, 1.4, 2.0) + [on(((12.4, 8.0), (12.4, -4.0)), 0, 12.0, .05 + .42 * k, .44 + .42 * k, ("#b0aba2", "#a8a399")[k % 2], out=.03 + .005 * (k % 2), near=-.03) for k in range(4)] + [slab(10.4, 12.2, -4.2, 9.0, 0, .05, "#b5aa98")]
    wi("440522106", "Dom z pasami brzoskwiniowego tynku i szczytem z bloczków, ul. Wiklinowa 21", "a tall house of three storeys with its gable to the street under a brown sheet roof: the ground floor in grey cement, above it peach bands with a biscuit-coloured one between them, the gable still in bare white blocks; a lower wing with two chimneys behind it at the right, a silver spruce, red-brown pales. The left third of the front is blurred in the pictures and repeats the right one.",
       [23.0042987, 53.8375584], 9.8, 9.1, colors(cement, bark, WHITE, "#a59c8c", chimney="#a8503c"), 6.98, [flat([.3, 7.1, .3, 8.8], bark, 7.02)], b, party=False, low=[(7.42, 14, -1, 2.68, .05), (7.42, 14, 2.68, 7.52, 5.9), (7.42, 14, 7.52, 14, .05)], chimneys=[(5.2, 4.4, 10.9), (6.0, 6.6, 10.4)], outer=(), rear=[(2.0, 1.4, 1.6, 1.3), (5.4, 1.4, 1.6, 1.3), (2.0, 1.4, 4.5, 1.3), (5.4, 1.4, 4.5, 1.3)], seen="the right two thirds of the front and the right side", over=.05)
