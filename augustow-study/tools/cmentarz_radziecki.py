"""The war cemetery of the soldiers of the Soviet army beside the Catholic one, laid out in 1948-1949, the obelisk of 1954.

What it rests on. Eight public photographs on Wikimedia Commons: five of 12 September 2024 (the walk from the gate, the obelisk
from three sides, the low granite block by the walk) and three of 26 April 2011 (the gate from outside, the obelisk, its plate).
The GUGiK orthophotos: the spring picture of 2019 looks through the crowns and shows two rings of pale paving round the obelisk
with short links across them, still there in the newest picture. The GUGiK height model: the obelisk stands 4.9 m clear on its
half-metre grid, so its slender tip is taken a little higher. The outline is OpenStreetMap's; its own ring path lies ten metres
off the orthophoto and is left out with the short path at the gate (`gone_ways` of area.json).

There are no separate graves above the ground on any picture: the burials lie under a level lawn, and none are drawn. No name
or inscription is drawn either. Not seen, so estimated: the wall on the south and the exact order of its solid and open lengths,
the size of the paved arms behind the obelisk."""
from math import cos, hypot, pi, radians, sin

WAY = "1314900512"
OUTLINE = [(22.9890598, 53.8518918), (22.9898718, 53.8514636), (22.9903272, 53.8518419), (22.9895336, 53.8522573), (22.9892892, 53.8520725)]
CENTRE, GATE = (22.989706, 53.851864), OUTLINE[4]
KY, KX = 111132.0, 111320.0 * cos(radians(53.8519))
DROP = [("692246099", "The ring path of the Soviet war cemetery lies some ten metres off its place on the orthophoto; the two paved rings are modelled with the cemetery (tools/cmentarz_radziecki.py)."),
        ("692246103", "The short path through the gate of the Soviet war cemetery is modelled with the cemetery (tools/cmentarz_radziecki.py).")]
OBELISK, EDGE, PLATE, STAR = "#7d7c7a", "#8b8a87", "#c0a565", "#a3302c"
SLAB, WALK, KERB, BLOCK = "#b7b4ac", "#77787a", "#a5a39d", "#a99a8e"
BRICK, COPING, IRON = "#d3cec3", "#8f8d86", "#26282a"
PHOTOS = [("Cmentarz żołnierzy radzieckich w Augustowie (1).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12"),
          ("Cmentarz żołnierzy radzieckich w Augustowie (2).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12"),
          ("Cmentarz żołnierzy radzieckich w Augustowie (3).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12"),
          ("Cmentarz żołnierzy radzieckich w Augustowie (4).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12"),
          ("Cmentarz żołnierzy radzieckich w Augustowie (5).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12"),
          ("Soviet military cemetery in Augustow 01.jpg", "Witia", "CC BY-SA 3.0 pl", "2011-04-26"),
          ("Soviet military cemetery in Augustow 02.jpg", "Witia", "CC BY-SA 3.0 pl", "2011-04-26"),
          ("Soviet military cemetery in Augustow 03.jpg", "Witia", "CC BY-SA 3.0 pl", "2011-04-26")]


def metres(p):
    """Metres east and north of the obelisk."""
    return ((p[0] - CENTRE[0]) * KX, (p[1] - CENTRE[1]) * KY)


def lonlat(e, n):
    return [round(CENTRE[0] + e / KX, 8), round(CENTRE[1] + n / KY, 8)]


_g = metres(GATE)
LONG = hypot(*_g)
OUT = (_g[0] / LONG, _g[1] / LONG)                                    # from the obelisk to the gate
SIDE = (OUT[1], -OUT[0])                                              # to the right of it, seen from the obelisk


def spot(out, right):
    """Metres towards the gate and to the right of that line, from the obelisk, as metres east and north."""
    return (OUT[0] * out + SIDE[0] * right, OUT[1] * out + SIDE[1] * right)


RINGS, WIDE = (16.7, 20.5), 1.7                                       # the middles of the two rings, from the orthophoto
WALK_M, ARM, ARM_WIDE = 3.0, 5.4, 2.7


_f = metres((22.98896375, 53.8521197))                                # where the walk outside the gate meets the paved footway
FOOTWAY = (_f[0] * OUT[0] + _f[1] * OUT[1], _f[0] * SIDE[0] + _f[1] * SIDE[1])


def paved():
    """Strips of paving as (width, colour, height, [points out / right])."""
    strips = [(WALK_M + .24, KERB, .08, [(ARM - .3, 0), (LONG + .3, 0)]), (WALK_M, WALK, .1, [(ARM - .3, 0), (LONG + .3, 0)]), (WALK_M, "#aaa79c", .05, [(LONG + .3, 0), (LONG + 3.0, 0), FOOTWAY])]
    strips += [(ARM_WIDE, BLOCK, .15, [(1.4 * a, 1.4 * b), (r * a, r * b)]) for a, b, r in ((1, 0, ARM), (-1, 0, ARM), (0, 1, ARM - .25), (0, -1, ARM - .25))]
    for r in RINGS:                                                   # open where the walk from the gate crosses
        half = (WALK_M / 2 + .14) / r
        arc = [half + (2 * pi - 2 * half) * k / 48 for k in range(49)]
        strips.append((WIDE, SLAB, .05, [(r * cos(a), r * sin(a)) for a in arc]))
    for a in (pi / 2, pi, 3 * pi / 2):                                # the links across the rings
        for r0, r1 in ((RINGS[0] + WIDE / 2, RINGS[1] - WIDE / 2), (RINGS[1] + WIDE / 2, RINGS[1] + WIDE / 2 + 1.6)):
            strips.append((1.2, SLAB, .05, [(r0 * cos(a), r0 * sin(a)), (r1 * cos(a), r1 * sin(a))]))
    return strips


def walls():
    """The fence along the outline: folded white brick at the gate, lengths of openwork and of folded wall in turn elsewhere."""
    pts, out = [metres(p) for p in OUTLINE], []
    base = dict(color=BRICK, cap=COPING, height_m=1.45, width_m=.25)

    def run(a, b, kind):
        out.append(dict(base, line=[lonlat(*a), lonlat(*b)], kind=kind, **(dict(folds_m=.78, pattern="brick") if kind == "wall" else {})))

    for i, (a, b) in enumerate(zip(pts, pts[1:] + pts[:1])):
        long = hypot(b[0] - a[0], b[1] - a[1])
        at = lambda s: (a[0] + (b[0] - a[0]) * s / long, a[1] + (b[1] - a[1]) * s / long)  # noqa: B023, E731
        s0, s1 = (2.15 if i == 4 else 0), long - (2.15 if i == 3 else 0)                # the gate stands at the last corner
        if i in (3, 4):                                               # the front: folded wall on both sides of the gate
            run(at(max(s0, s1 - 9.4) if i == 3 else s0), at(s1 if i == 3 else min(s1, s0 + 9.4)), "wall")
            s0, s1 = (s0, s1 - 9.4) if i == 3 else (s0 + 9.4, s1)
        n = max(1, round((s1 - s0) / 4.7))
        for k in range(n):
            run(at(s0 + (s1 - s0) * k / n), at(s0 + (s1 - s0) * (k + 1) / n), "openwork" if k % 2 == 0 else "wall")
    return out


def cemetery():
    from shapely.geometry import Polygon
    c = Polygon(OUTLINE).centroid
    shift = metres((c.x, c.y))                                        # the model stands at the middle of the outline
    E, N = -shift[0], -shift[1]
    from math import atan2, degrees
    turn = degrees(atan2(OUT[0], OUT[1]))                             # boxes with their depth along the walk
    parts, level = [], 0.0                                            # the ground at the obelisk: level with the middle of the outline

    def box(out, right, wide, deep, y0, y1, color, **more):
        e, n = spot(out, right)
        parts.append(dict(shape="box", at_m=[round(E + e, 3), round(N + n, 3)], size_m=[round(wide, 3), round(deep, 3)], from_m=round(level + y0, 3), to_m=round(level + y1, 3), turn_deg=round(turn, 2), color=color, **more))

    # The paved cross round the obelisk, a step above the walk, and the obelisk itself: a stepped base with a block at each
    # corner, a pedestal, a hollow neck and the shaft with a plate and a star. Dark grey paint today (2024), pale grey in 2011.
    for q in (-1, 1):
        for p in (-1, 1):
            box(q * 1.45, p * 1.45, 1.0, 1.0, -.3, .36, EDGE)
            box(q * 1.23, p * 1.23, .94, .94, .3, .98, OBELISK)
            box(q * 1.2, p * 1.2, .76, .76, .98, 1.16, OBELISK)
    box(0, 0, 3.0, 3.0, .1, .33, EDGE)
    box(0, 0, 2.95, 2.95, .3, 1.0, OBELISK)
    box(0, 0, 2.7, 2.7, 1.0, 1.18, EDGE)
    box(0, 0, 1.12, .92, 1.15, 2.1, OBELISK)
    box(0, 0, .92, 1.12, 1.15, 2.095, OBELISK)
    box(0, 0, .9, .9, 2.09, 2.28, EDGE)
    e, n = spot(0, 0)
    for y0, y1, r0, r1, color in ((2.28, 2.36, .6, .47, OBELISK), (2.36, 2.44, .47, .47, OBELISK), (2.44, 2.54, .47, .6, OBELISK), (2.54, 5.62, .59, .31, OBELISK), (5.62, 5.72, .31, .02, EDGE)):
        parts.append(dict(shape="cylinder", sides=4, turn_deg=round(turn + 45, 2), at_m=[round(E + e, 3), round(N + n, 3)], from_m=level + y0, to_m=level + y1, radius_m=r0, top_radius_m=r1, color=color))
    box(.405, 0, .66, .05, 2.68, 3.17, PLATE)
    a0 = spot(.262, 0)
    for k in range(5):                                                # the star: five points, each tapering in three steps
        for r0, r1, thick in ((0, .07, .1), (.07, .12, .062), (.12, .17, .026)):
            ends = [[E + a0[0] + SIDE[0] * v, N + a0[1] + SIDE[1] * v, level + 5.15 + w] for v, w in ((q * sin(2 * pi * k / 5), q * cos(2 * pi * k / 5)) for q in (r0, r1))]
            parts.append(dict(shape="beam", start=[round(v, 3) for v in ends[0]], end=[round(v, 3) for v in ends[1]], size_m=[.06, thick], color=STAR))
    # The low granite block with plates by the walk, on the left as one comes in, tilted back on its edge.
    s = LONG - 6.2
    foot = -.62                                                       # the ground there
    box(s, 2.45, .16, 2.7, foot - .3, foot + .5, "#a8a7a3")
    for d, w, color in ((1.02, .5, "#2b2b2d"), (-.35, .46, PLATE), (-.98, .46, PLATE)):
        box(s + d, 2.36, .03, w, foot + .12, foot + .44, color)
    # The gate: two brick piers under concrete caps, two leaves of black bars, arched, closed below.
    low = -.75                                                        # the ground at the gate lies lower
    for q in (-1, 1):
        box(LONG, q * 2.12, .78, .62, low - .4, low + .32, "#9b9990")
        box(LONG, q * 2.12, .74, .58, low + .32, low + 1.85, BRICK, pattern="brick")
        box(LONG, q * 2.12, .96, .8, low + 1.85, low + 1.98, COPING)
    y = level + low + .05
    pt = lambda right, h, out=0.0: [round(E + spot(LONG + out, right)[0], 3), round(N + spot(LONG + out, right)[1], 3), round(y + h, 3)]  # noqa: E731
    bar = lambda a, b, w, h: parts.append(dict(shape="beam", start=a, end=b, size_m=[w, h], color=IRON))  # noqa: E731
    top = lambda v: 1.86 - .36 * (abs(v) / 1.7) ** 2                  # noqa: E731
    for q in (-1, 1):
        for v in (.04, 1.7):
            bar(pt(q * v, 0), pt(q * v, top(v)), .05, .05)
        for h in (.04, .47):
            bar(pt(q * .04, h), pt(q * 1.7, h), .04, .05)
        bar(pt(q * .06, .25), pt(q * 1.68, .25), .015, .4)
        for k in range(5):
            v0, v1 = .04 + 1.66 * k / 5, .04 + 1.66 * (k + 1) / 5
            bar(pt(q * v0, top(v0)), pt(q * v1, top(v1)), .04, .05)
        for k in range(8):                                            # the lozenge lattice
            v0 = .04 + 1.66 * k / 8
            for run in (1, -1):
                v1 = v0 + run * .5
                h1 = 1.5
                if v1 > 1.7:
                    h1, v1 = .5 + (1.7 - v0) / .5, 1.7
                elif v1 < .04:
                    h1, v1 = .5 + (v0 - .04) / .5, .04
                if h1 > .56:
                    bar(pt(q * v0, .5), pt(q * v1, h1), .012, .012)
    # Plantain lilies and a few shrubs in the corners of the cross and along the end of the walk.
    greens = ("#4d6639", "#58713f", "#425a31")
    for k, (o, w, size, high) in enumerate(((5.0, 2.6, 1.6, .4), (5.9, 3.0, 1.5, .42), (6.8, 2.9, 1.3, .38), (4.2, 3.4, 1.4, .4), (5.0, -2.7, 1.7, .42), (6.0, -3.2, 1.6, .4), (7.1, -2.9, 1.5, .4), (4.0, -3.5, 1.3, .36),
                                            (3.6, 2.5, 1.1, .7), (3.4, -2.6, 1.3, .85), (4.4, -4.4, 1.1, .6), (8.2, 2.8, 1.1, .34), (8.6, -3.0, 1.2, .36))):
        e, n = spot(o, w)
        parts.append(dict(shape="sphere", at_m=[round(E + e, 3), round(N + n, 3)], size_m=[size, size * .85], from_m=round(level - high * .55, 3), to_m=round(level + high, 3), color=greens[k % 3]))
    fences = [dict(kind="paving", width_m=round(w, 2), color=c, height_m=h, line=[lonlat(*spot(*p)) for p in line]) for w, c, h, line in paved()] + walls()
    return dict(target=f"osm-way-{WAY}-memorial-0", recipe="stacked_shapes", name="Cmentarz Żołnierzy Radzieckich", ground_anchor=dict(location=[round(c.x, 8), round(c.y, 8)], offset_m=0), params=dict(parts=parts), fences=fences,
                evidence="The outline from OpenStreetMap. Read off photographs of September 2024 and April 2011 (looked at, not copied): the paved walk from the gate, the obelisk of 1954 with a plate and a red "
                         "star, dark grey today, on a stepped base in a paved cross, the low granite block with plates, the gate and the wall of white brick, in part laid open. Two rings of pale paving "
                         "round the obelisk from the GUGiK orthophoto of spring 2019; its height from the GUGiK surface model (4.9 m on a half-metre grid; 5.7 m with the tip, an estimate). No separate "
                         "graves stand above the lawn on any picture, so none are drawn; inscriptions are left out. Estimated: the wall away from the gate, the paving behind the obelisk, all sizes to about a tenth.",
                sources=[dict(name="OpenStreetMap contributors", url=f"https://www.openstreetmap.org/way/{WAY}", license="ODbL 1.0", date="2026-12-18", status="Observed"),
                         *(dict(name=f"Wikimedia Commons, {t} ({a})", url="https://commons.wikimedia.org/wiki/File:" + t.replace(" ", "_"), license=lic, date=d, status="Observed") for t, a, lic, d in PHOTOS),
                         dict(name="GUGiK orthophotos of 2012, 2019 and the newest; NMPT and NMT (visual and height reference)", url="https://mapy.geoportal.gov.pl/", license="Open data; consulted as reference", date="2026-12-22", status="Observed")])


def on_paving(lon, lat, margin=.5):
    """Does a tree at this place stand on the paving or the obelisk?"""
    e, n = metres((lon, lat))
    out, right = e * OUT[0] + n * OUT[1], e * SIDE[0] + n * SIDE[1]
    r = hypot(out, right)
    way = hypot(FOOTWAY[0] - LONG, FOOTWAY[1])
    along = ((out - LONG) * (FOOTWAY[0] - LONG) + right * FOOTWAY[1]) / way
    aside = abs((out - LONG) * FOOTWAY[1] - right * (FOOTWAY[0] - LONG)) / way
    if 0 < along < way and aside < WALK_M / 2 + margin:
        return True
    return (0 < out < LONG + 5 and abs(right) < WALK_M / 2 + margin or max(abs(out), abs(right)) < 2.6 or min(abs(out), abs(right)) < ARM_WIDE / 2 + margin and r < ARM + margin
            or any(abs(r - q) < WIDE / 2 + margin * .6 for q in RINGS))
