"""Three buildings of the spa by Lake Necko that are no ordinary street fronts: the open-air theatre, Hotel Warszawa and the sanatorium with its new pavilion.
Their walls stand at odd angles to each other, so most parts are drawn along a wall given by its two ends (`along`)."""
from math import cos, hypot, pi, radians, sin

from market import dates as _dates
from market import writers

VIEW = {"name": "Google Street View, ulica Zdrojowa and ulica Zarzecze, September 2017 to September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
DATES = {"299798341": (2013, 2015, "the open-air theatre rebuilt from 2013"), "244865335": (1990, 2005, "hotel with a mansard, its cladding of about 2020"), "1085122208": (1990, 2005, "entrance hall of the hotel"),
         "244865339": (1973, 1976, "sanatorium of the seventies, its front renewed later"), "1085122207": (2015, 2022, "new pavilion of the sanatorium")}


def slab(a, b, d0, d1, y0, y1, color, top=None):
    return dict(rect_m=[a, b, d0, d1], from_m=y0, to_m=y1, color=color, top=top or color)


def plan(points, y0, y1, color, top=None):
    """An upright solid over any plan."""
    ts, ds = [p[0] for p in points], [p[1] for p in points]
    return dict(shape="prism", plan_m=[[round(t, 2), round(d, 2)] for t, d in points], rect_m=[min(ts), max(ts), min(ds), max(ds)], from_m=round(y0, 2), to_m=round(y1, 2), color=color, top=top or color)


def along(a, b):
    """Parts on the wall from a to b, seen from outside with a at the left: s metres along it, out metres before it."""
    long = hypot(b[0] - a[0], b[1] - a[1]); ut, ud = (b[0] - a[0]) / long, (b[1] - a[1]) / long

    def shape(outline, near, far, color, top=None):
        ts, ds = zip(*((a[0] + ut * s + ud * o, a[1] + ud * s - ut * o) for s, _ in outline for o in (near, far)))
        ys = [y for _, y in outline]
        return dict(shape="panel", rect_m=[round(v, 2) for v in (min(ts), max(ts), min(ds), max(ds))], from_m=round(min(ys), 2), to_m=round(max(ys), 2), line_m=[list(a), list(b)],
                    outline_m=[[round(s, 3), round(y, 3)] for s, y in outline], reach_m=[round(near, 3), round(far, 3)], color=color, top=top or color)

    def part(s0, s1, y0, y1, color, out=.05, near=0.0, top=None):
        return shape([(s0, y0), (s1, y0), (s1, y1), (s0, y1)], near, out, color, top)

    part.long, part.shape = long, shape
    return part


def anchor(origin, t, d, at, before=-8.0):
    """The middle of the front side, a little outside, from the corner and the two directions of the frame (east, north)."""
    e, n = (t[k] * at + d[k] * before for k in (0, 1))
    return dict(front=[round(origin[0] + e / 65660, 6), round(origin[1] + n / 111132, 6)])


GLASS = "#3c4a52"


def theatre(block):
    """The auditorium is a fan of steps on the slope of a natural hollow; the stage looks into it from under a great tilted roof."""
    hub, concrete, white, green, brick, sheet, wood = (32.5, 31.0), "#b7b4ab", "#eceae4", "#5f9a4a", "#7a4234", "#3d4145", "#a9794d"
    at = lambda r, angle: (hub[0] + r * cos(radians(angle)), hub[1] + r * sin(radians(angle)))
    parts, rows, first, last = [], 17, 152.0, 306.0
    wedges = 7; wide = (last - first) / wedges
    for k in range(rows):
        r0, y = 10.2 + 1.12 * k, .48 + .25 * k
        for w in range(wedges):
            a0, a1 = first + wide * w, first + wide * (w + 1)
            n = 2; cuts = [a0 + (a1 - a0) * j / n for j in range(n + 1)]
            for p, q in zip(cuts, cuts[1:]):
                parts.append(plan([at(r0, p), at(r0, q), at(r0 + 1.14, q), at(r0 + 1.14, p)], y - .9, y, concrete))
            aisle = 62 / r0      # degrees of a path 1.1 m wide
            low, high = a0 + aisle / 2, a1 - aisle / 2
            m = max(2, round(radians(high - low) * r0 / 1.25)); gap = 5.5 / r0
            for j in range(m):
                p, q = low + (high - low) * j / m + gap / 2, low + (high - low) * (j + 1) / m - gap / 2
                color = green if (k * 7 + w * 5 + j * 3) % 11 == 0 else white
                parts.append(plan([at(r0 + .5, p), at(r0 + .5, q), at(r0 + .92, q), at(r0 + .92, p)], y + .36, y + .44, color))
                parts.append(plan([at(r0 + .9, p), at(r0 + .9, q), at(r0 + .97, q), at(r0 + .97, p)], y + .4, y + .82, color))
    edge = 10.2 + 1.12 * rows; top = .62 + .25 * (rows - 1)
    def railing(r, y, a0, a1, n):
        out = []
        for j in range(n):
            p, q = at(r, a0 + (a1 - a0) * j / n), at(r, a0 + (a1 - a0) * (j + 1) / n); w = along(q, p)
            out += [w(0, w.long, y + h, y + h + .05, "#b9bdc0", .05) for h in (.5, 1.0)] + [w(0, .05, y, y + 1.05, "#b9bdc0", .05)]
        return out
    parts += [plan([at(edge, first + (last - first) * j / 14), at(edge, first + (last - first) * (j + 1) / 14), at(edge + 1.5, first + (last - first) * (j + 1) / 14), at(edge + 1.5, first + (last - first) * j / 14)], top - 1.6, top + .05, "#c4c0b6") for j in range(14)]
    parts += railing(edge + 1.4, top, first, last, 28) + railing(9.7, .1, first + 6, last - 6, 16)

    # the stage: its long axis runs away from the auditorium
    front, back = (32.0, 31.0), (47.75, 48.75); s = along(front, back); half = 8.6
    parts += [s.shape([(0, 10.7), (s.long + .3, 8.35), (s.long + .3, 8.75), (0, 11.5)], -half, half, sheet),
              s.shape([(.15, 10.55), (s.long - .2, 8.2), (s.long - .2, 8.38), (.15, 10.75)], -half + .3, half - .3, wood)]
    lean = lambda x: 10.55 - (10.55 - 8.2) * x / (s.long)
    for o0, o1 in ((-half + .1, -half + .5), (half - .5, half - .1)):
        outer = o0 - .03 if o0 < 0 else o1; inner = o0 if o0 < 0 else o1 + .03
        parts.append(s.shape([(6.5, -.6), (s.long, -.6), (s.long, lean(s.long)), (6.5, lean(6.5))], o0, o1, brick))
        parts += [s.shape([(x, y), (x + .7, y), (x + .7, y + .7), (x, y + .7)], outer, inner, GLASS) for x in (9, 12, 15, 18, 21) for y in (2.4, 5.6)]
        parts += [s.shape([(x, .0), (x + .28, .0), (x + .28, lean(x)), (x, lean(x))], o0 + .05, o1 - .05, "#2f3235") for x in (1.2, 4.0)]
        parts += [s.shape([(6.5, y), (s.long, y), (s.long, y + .03), (6.5, y + .03)], outer, inner, "#66372c") for y in (1.5, 3.5, 5.0, 7.0)]
    parts += [s.shape([(-.6, -.4), (s.long - .3, -.4), (s.long - .3, 1.25), (-.6, 1.25)], -half + .5, half - .5, "#efeee9", "#a98760"),
              *(s.shape([(-.6 - .35 * (j + 1), -.4), (-.6 - .35 * j, -.4), (-.6 - .35 * j, 1.0 - .25 * j), (-.6 - .35 * (j + 1), 1.0 - .25 * j)], o, o + 2.4, "#dedcd5") for j in range(4) for o in (-half + .8, half - 3.2)),
              s.shape([(12.2, 1.25), (12.45, 1.25), (12.45, 8.8), (12.2, 8.8)], -half + .5, half - .5, "#e9e8e4")]
    b = along((back[0] + 8.4 * (back[1] - front[1]) / s.long, back[1] - 8.4 * (back[0] - front[0]) / s.long), (back[0] - 8.4 * (back[1] - front[1]) / s.long, back[1] + 8.4 * (back[0] - front[0]) / s.long))
    parts += [b(0, b.long, -.4, 3.2, brick, .05, -.3), b(0, b.long, 3.2, 8.6, sheet, .12, -.3), *(b(x, x + .05, 3.2, 8.6, "#2c2f33", .17) for x in [.6 + .62 * k for k in range(26)]),
              *(b(x, x + 1.1, 1.0, 3.1, "#55595c", .1) for x in (3.0, 12.4)), *(b(x, x + 1.4, 1.9, 2.7, GLASS, .1) for x in (5.4, 8.0, 10.0))]
    block("299798341", "Amfiteatr nad Nettą, ul. Zarzecze", "a fan of concrete steps with rows of white and a few green seats in the hollow of the river bank, silver railings; before it the stage with a timber floor and a white screen under one great graphite roof that tilts up to the audience, lined with boards, its sides of red-brown clinker with small square windows, the back in dark sheet on a clinker base.",
          colors=dict(wall=brick, roof="#b5aa98", trim="#8a857b", frame="#4a4d50", glass=GLASS, base="#b5aa98", plinth="#8a857b"), bodies=[dict(rect_m=[38, 46, 38, 46], height_m=.12)], base_m=.08, stacks=[], blocks=parts,
          anchors=anchor((22.9850555, 53.8533133), (.6, -.8), (.8, .6), 27.7))


def hotel(block):
    dark, pale, white, roof, steel, rail = "#55575a", "#b9b8b3", "#e8e7e3", "#54585d", "#3a3d40", "#2f3235"
    parts = []
    # ---- the long wing, seen from the drive
    f, g, e = along((0, 23.26), (43.4, 20.26)), along((49.6, 35.26), (1.0, 38.56)), along((1.0, 38.5), (0, 23.4))
    deep = along((0, 23.4), (1.0, 38.5))      # a cut through the wing, extruded along it
    parts += [deep.shape([(-.35, 9.75), (15.5, 9.75), (15.5, 10.05), (-.35, 10.05)], -.2, 49.6, steel),
              deep.shape([(-.2, 10.05), (15.35, 10.05), (13.9, 13.5), (1.3, 13.5)], 0, 49.4, roof), deep.shape([(1.2, 13.5), (14, 13.5), (14, 13.62), (1.2, 13.62)], 0, 49.4, "#7b7e80")]
    for k in range(11):
        x = 1.5 + 3.75 * k
        parts += [f(x, x + 1.5, .5, 9.6, white, .06), *(q for y in (.9, 4.0, 7.1) for q in (f(x + .15, x + 1.35, y, y + 1.9, GLASS, .1), f(x + .72, x + .78, y, y + 1.9, white, .13)))]
        parts += [f(x + 1.9, x + 1.93, .3, 9.7, "#434548", .03), f(x + 3.3, x + 3.33, .3, 9.7, "#434548", .03)]
        if k % 2 == 0:
            parts += [f(x + .1, x + 1.6, 10.5, 12.6, roof, -.1, -1.6, "#4a4d51"), f(x + .3, x + 1.4, 10.9, 12.3, GLASS, -.04, -.1)]
    parts += [f(0, 43.4, y, y + .1, "#434548", .04) for y in (3.4, 6.5)]
    for k in range(13):      # the side of the lake: three tiers of balconies
        x = 1.0 + 3.65 * k
        parts += [q for y in (.9, 3.95, 7.05) for q in (g(x + .3, x + 2.4, y - (.0 if y < 1 else .75), y + 1.55, GLASS, .05), g(x + 1.3, x + 1.36, y - .7, y + 1.55, white, .08))]
        parts += [g(x + 2.95, x + 3.1, 3.0, 9.7, steel, 1.35), g(x + .4, x + 2.0, 10.4, 12.6, roof, .05, -1.6, "#4a4d51"), g(x + .6, x + 1.8, 10.75, 12.2, GLASS, .1, .05)]
    for y in (3.0, 6.1):
        parts += [g(.4, g.long - .4, y, y + .18, pale, 1.35), g(.4, g.long - .4, y + .95, y + 1.02, rail, 1.35, 1.28), g(.4, g.long - .4, y + .3, y + .85, "#70777a", 1.33, 1.3)]
    parts += [e(6.8, 8.2, y, y + 1.6, GLASS, .05) for y in (1.0, 4.1, 7.2)]
    # ---- the stair tower in the corner and its green bay of glass
    parts += [plan([(43.3, 19.7), (48.3, 19.4), (48.4, 25), (43.4, 25)], 0, 15.7, "#c6c5c0"), plan([(48.4, 20.4), (51.6, 20.4), (51.6, 25), (48.4, 25)], 0, 13.4, "#3f6a60")]
    bay = along((48.4, 20.4), (51.6, 20.4)); bow = [(1.6 + 1.6 * cos(pi * k / 10), 13.4 + 1.6 * sin(pi * k / 10)) for k in range(11)]
    parts += [bay.shape(bow, -4.6, 0, "#3f6a60"), *(bay(x, x + .08, 4.5, 13.4, "#27453f", .08) for x in (0, .8, 1.56, 2.35, 3.12)), *(bay(0, 3.2, y, y + .08, "#27453f", .07) for y in (6.2, 7.9, 9.6, 11.3, 13.3))]
    # ---- the cross wing: balconies shaped like a wedge
    left, end, right, back = along((51.7, 19.5), (51.7, 0)), along((51.7, 0), (64.3, 0)), along((64.3, 9.1), (64.3, 42.3)), along((64.3, 42.3), (51.7, 42.3))

    def wedge(w, x, y, wide=2.9, out=1.5, turn=1):
        """A balcony with a slanting edge: deep at one end, almost nothing at the other."""
        a, b = (w.a[0] + w.u[0] * x, w.a[1] + w.u[1] * x), (w.a[0] + w.u[0] * (x + wide), w.a[1] + w.u[1] * (x + wide)); n = (w.u[1], -w.u[0])
        far, near = (a, b) if turn < 0 else (b, a)
        lip = [(far[0] + n[0] * out, far[1] + n[1] * out), (near[0] + n[0] * .5, near[1] + n[1] * .5)]
        p, q = lip if turn < 0 else lip[::-1]; edge = along(p, q)
        return [plan([a, b, q, p], y - .28, y, steel), edge(0, edge.long, y + .12, y + .9, "#a9bdb8", .02, -.02), edge(0, edge.long, y + .95, y + 1.02, "#c9cccd", .04, -.03),
                *(q for c in [along(*(((far[0], far[1]), lip[0]) if turn < 0 else (lip[0], (far[0], far[1]))))] for q in (c(0, c.long, y + .12, y + .9, "#a9bdb8", .02, -.02), c(0, c.long, y + .95, y + 1.02, "#c9cccd", .03, -.03))),
                w(x + .4, x + wide - .4, y + .05, y + 2.25, GLASS, .05), w(x + wide / 2 - .04, x + wide / 2 + .04, y + .05, y + 2.25, white, .08)]
    for w, a, b in ((left, (51.7, 19.5), (51.7, 0)), (end, (51.7, 0), (64.3, 0)), (right, (64.3, 9.1), (64.3, 42.3)), (back, (64.3, 42.3), (51.7, 42.3))):
        w.a, w.u = a, ((b[0] - a[0]) / w.long, (b[1] - a[1]) / w.long)
    for y in (4.3, 7.5):
        parts += [*wedge(left, 15.6, y), *wedge(left, 8.2, y), *wedge(left, 1.0, y), *wedge(end, 1.2, y, 3.6, 1.7, -1), *wedge(end, 7.8, y, 3.6, 1.7), *(q for x in (1.5, 8.2, 14.9, 21.6) for q in wedge(right, x, y))]
        parts += [w(x, x + .95, y + .9, y + 2.2, GLASS, .05) for w, xs in ((left, (4.9, 6.6, 12.2, 13.9)), (right, (5.4, 12.1, 18.8)), (back, (2, 5.5, 9.2))) for x in xs]
    parts += [w(x, x + 1.5, 1.1, 2.9, GLASS, .06) for w, xs in ((left, (9.6, 13.2, 16.8)), (end, (5.2, 8.6)), (right, (2, 6, 10, 14, 18, 22))) for x in xs]
    parts += [end(0.2, 12.4, 3.35, 3.5, steel, 1.7), end(1.0, 3.4, 0, 2.9, "#2f3a3c", .08), *(end(x, x + .1, 0, 3.35, steel, 1.6, 1.5) for x in (.3, 12.2)), slab(51.9, 56.2, -1.6, 0, -.6, .3, "#8d8a84"), slab(51.9, 56.2, -2.0, -1.6, -.6, .0, "#8d8a84")]
    parts += [w(0, w.long, y, y + .06, "#434548", .03) for w in (left, end, right) for y in (3.7, 10.8)]
    parts += [q for w, xs in ((left, (1.6, 5.6, 9.6, 13.6)), (right, (2, 6.5, 11, 15.5, 20, 24.5)), (end, (2.2, 7.8))) for x in xs for q in (w(x, x + 1.9, 11.3, 13.7, roof, -.1, -1.7, "#4a4d51"), w(x + .25, x + 1.65, 11.6, 13.4, GLASS, -.04, -.1), w(x + .9, x + 1.0, 11.6, 13.4, white, -.01, -.08))]
    parts += [slab(51.35, 64.65, -.35, 38.95, 10.8, 11.02, steel), dict(shape="loft", axis="y", ends_m=[[51.4, 64.6, -.3, 38.9], [53.1, 62.9, 1.4, 37.2]], rect_m=[51.4, 64.6, -.3, 38.9], from_m=11.0, to_m=15.6, color=roof, top="#7b7e80")]
    # ---- the entrance: a round hall under a pale band, a dark canopy on posts
    hall = [(51.7, 10.9), (48.5, 11.1), (47.0, 11.8), (45.9, 12.4), (44.0, 15.1), (43.7, 17.3), (43.4, 20.4)]
    for a, b in zip(hall[1:], hall):
        w = along(b, a) if False else along(a, b)
        parts += [w(0, w.long, 3.3, 4.6, "#8f9190", .12), *(w(x, x + .07, .1, 3.3, "#2f5a4c", .1) for x in [w.long * j / 3 for j in range(3)])]
    parts += [plan([(38.6, 11.6), (43.0, 7.2), (46.6, 11.9), (43.9, 15.2), (43.6, 17.6)], 3.75, 4.0, steel), *(slab(t, t + .16, d, d + .16, 0, 3.75, steel) for t, d in ((39.3, 11.8), (42.8, 8.1)))]
    parts += [plan([(44.5, 36), (51.5, 36), (51.5, 43), (44.5, 43)], -.4, 2.6, "#7f9a98"), dict(shape="tent", plan_m=[[44.5, 36], [51.5, 36], [51.5, 43], [44.5, 43]], ridge_m=[[48, 39.5]], rect_m=[44.5, 51.5, 36, 43], from_m=2.6, to_m=5.4, color="#7f9a98", top="#8fb0ae")]
    parts += [slab(t, t + .5, d, d + .5, 13.5, 14.6, "#8a6a4a") for t, d in ((9, 29), (20, 28), (31, 27.5), (40, 27))]
    block("244865335", "Hotel Warszawa, ul. Zdrojowa 1", "a long wing in graphite cladding with upright white strips of windows, a mansard of grey tiles with dormers; a pale stair tower and beside it a green bay of glass under a round top; a higher cross wing with wedge-shaped balconies behind glass; towards the lake tiers of long balconies and a small glass pyramid.",
          colors=dict(wall=dark, roof=roof, trim=steel, frame=white, glass=GLASS, plinth="#6f6d69", base=dark, sheet=roof, recess=dark),
          bodies=[dict(rect_m=[-1, 51.7, 19, 40], height_m=10.05), dict(rect_m=[51.7, 64.3, 0, 38.6], height_m=11.0, color=pale),
                  dict(rect_m=[64.3, 68.4, 2, 9.2], height_m=15.2, color=dark), dict(rect_m=[51.7, 64.3, 38.6, 42.4], height_m=10.6, color=pale)],
          base_m=.1, stacks=[win for y in (1.5, 5.0, 8.5, 12.0) for win in (dict(side="right", at_m=5.6, sill_m=y, width_m=1.6, height_m=1.7),)], blocks=parts, anchors=anchor((22.9984506, 53.8577952), (.47, .88), (-.88, .47), 34))
    block("1085122208", "Hotel Warszawa, hol wejściowy", "the round glazed entrance hall of the hotel with green frames under a grey band.",
          colors=dict(wall="#46605a", roof="#8b8e8e", trim="#8f9190", frame="#2f5a4c", glass=GLASS, base="#46605a", plinth="#6f6d69"), bodies=[dict(rect_m=[3, 5, 3, 5], height_m=4.55)], base_m=4.5, stacks=[], anchors=dict(front=[22.99888, 53.85815]))


def sanatorium(block):
    white, fin, dark, rail, slabs = "#e9e8e4", "#a4532f", "#39434a", "#c3c8ca", "#d3d2cd"
    parts = []
    walls = [(along((22.1, 1.6), (17.0, 53.9)), 15, 0, False), (along((17.0, 53.9), (22.1, 100.7)), 13, 1, False), (along((4.8, 102.5), (0, 58.9)), 12, 0, True), (along((0, 58.9), (5.7, 0)), 16, 0, True)]
    for w, bays, blank, lake in walls:
        step = w.long / bays
        parts += [w(.2, w.long - .2, .35, 3.2, dark, .05), w(0, w.long, 14.15, 14.75, white, 1.5, -.1), w(0, w.long, 14.75, 14.82, "#8d9093", 1.55)]
        for x in [step * k for k in range(1, bays)]:
            parts.append(w(x - .12, x + .12, .2, 3.4, white if not lake else slabs, .18))
        for y in (3.6, 7.15, 10.7):
            x0 = step * blank
            parts += [w(x0, w.long, y - .28, y, slabs, 1.35), w(x0, w.long, y + .98, y + 1.04, rail, 1.35, 1.29), w(x0, w.long, y + .15, y + .85, "#dfe6e6" if not lake else "#f0efeb", 1.33, 1.3)]
            for k in range(blank, bays):
                a = step * k + .35; b = step * (k + 1) - .35
                parts += [w(a, b - .9, y + .1, y + 2.5, GLASS, .05), w((a + b - .9) / 2 - .04, (a + b - .9) / 2 + .04, y + .1, y + 2.5, white, .08)]
        parts += [w(step * k - .2, step * k + .2, 3.3, 14.2, fin if not lake else "#b98a5a", 1.5) for k in range(blank, bays + 1)]
        if blank:
            parts += [w(0, step, y + 2.75, y + 2.8, "#c2c1bc", .03) for y in (3.6, 7.15)]
    ends = along((5.7, 0), (22.1, 1.6)), along((22.1, 100.7), (4.8, 102.5))
    for w in ends:
        parts += [w(w.long / 2 - .8, w.long / 2 + .8, y, y + 1.7, GLASS, .05) for y in (1.2, 4.7, 8.2, 11.6)] + [w(0, w.long, y, y + .05, "#c2c1bc", .03) for y in (3.5, 7.05, 10.6)] + [w(0, w.long, 14.15, 14.75, white, .3, -.1)]
    # the set-back top storey, its terrace and the glazed roof over the lake side
    for t0, t1, d0, d1, y in ((7.4, 13.4, 9.5, 34, 16.8), (5.2, 15.2, 34.8, 50.5, 17.8), (5.5, 15.4, 56, 69, 16.7), (8.4, 14.6, 83, 98, 16.7)):
        parts += [slab(t0, t1, d0, d1, 14, y, white, "#c9c9c6"), *(slab(t, t + .05, d, d + 1.8, 14.7, y - .4, GLASS) for t in (t1, t0 - .05) for d in [d0 + .8 + 3.0 * k for k in range(int((d1 - d0 - 1.5) / 3.0))])]
    roof = along((2.4, 36), (2.4, 49))
    parts += [along((1.9, 36.0), (6.6, 36.0)).shape([(0, 17.3), (4.7, 18.9), (4.7, 19.0), (0, 17.4)], -13, 0, "#9fb4b8"), *(along((1.9, 36.0 + 1.3 * k), (6.6, 36.0 + 1.3 * k)).shape([(0, 17.25), (4.7, 18.85), (4.7, 19.08), (0, 17.48)], -.1, 0, white) for k in range(11)), *(slab(2.0, 2.12, 36 + 3.25 * k, 36.12 + 3.25 * k, 14.2, 17.3, white) for k in range(5))]
    # the low winter garden towards the lake
    parts += [slab(-1.0, 4.6, 12, 36, -1.5, 2.75, "#8fa0a3", "#b9bbb8"), *(slab(-1.08, -1.0, 12 + 2.4 * k, 12.16 + 2.4 * k, -1.5, 2.75, white) for k in range(11)), slab(-1.2, 4.6, 11.8, 36.2, 2.75, 2.95, white)]
    # the entrance under a canopy
    r = walls[1][0]; parts += [r(6.5, 20, 3.2, 3.5, "#3a3d40", 2.6), *(r(x, x + .15, 0, 3.2, "#3a3d40", 2.5, 2.35) for x in (6.8, 13.0, 19.6)), r(10, 14, .1, 2.9, "#55636a", .12)]
    block("244865339", "Sanatorium uzdrowiskowe, ul. Zdrojowa 3", "a long bent slab of four storeys: a dark glazed ground floor, three tiers of white balconies between upright fins of terracotta, a white top storey set back behind a roof terrace; towards the lake white balconies, a low winter garden and a glazed roof on the top.",
          colors=dict(wall=white, roof="#b5b4af", trim=slabs, frame=white, glass=GLASS, plinth="#8d8a84", base=white, rail=rail), bodies=[dict(rect_m=[-1, 23, -1, 104], height_m=14.2)], base_m=.1, stacks=[], blocks=parts,
          anchors=anchor((22.9997114, 53.8595518), (.56, -.83), (.83, .56), 11))

    grey, seam, glass, rust = "#b3b5b4", "#8f9292", "#3c4a52", "#9a5a35"
    f, e, b = along((0, 0), (37.2, 0)), along((37.2, 0), (37.2, 24.9)), along((37.2, 24.9), (0, 24.9))
    p = [along((13.6, 0), (13.6, 24.9)).shape([(0, 8.3), (24.9, 8.3), (24.9, 12.0), (0, 8.8)], 0, 10.2, grey, "#8d9092"), along((23.8, 0), (23.8, 24.9)).shape([(0, 8.3), (24.9, 8.3), (24.9, 10.4), (0, 9.0)], 0, 8.8, grey, "#8d9092")]
    p += [f(x, x + .04, .2, 8.4, seam, .03) for x in [1.2 * k for k in range(1, 31)]] + [f(0, 37.2, y, y + .05, seam, .03) for y in (3.9, 4.3)] + [f(0, 37.2, 8.4, 8.6, "#6f7375", .08)]
    p += [f(x, x + 1.0, y, y + h, glass, .05) for x in (2.6, 5.0, 8.6, 11.0, 14.6, 17.0, 20.6) for y, h in ((.6, 2.9), (4.7, 2.9))] + [f(x, x + 1.15, .4, 7.9, glass, .05) for x in (25.2, 28.8, 32.4)]
    p += [e(.3, 24.6, .3, 8.0, glass, .05), *(e.shape([(x, .2), (x + .28, .2), (x + .28 + lean, 8.3), (x + lean, 8.3)], .1, 1.0, rust) for x, lean in [(.7 + 1.65 * k, .9 * (-1) ** k) for k in range(15)] if 0 < x + lean < 24.3), e(0, 24.9, 8.0, 8.6, "#6f7375", 1.1), e(0, 24.9, 4.0, 4.25, "#6f7375", .12)]
    p += [b(x, x + 1.6, y, y + 1.7, glass, .05) for x in (2, 6, 10, 14, 18, 22, 26, 30) for y in (1.0, 4.9)]
    block("1085122207", "Sanatorium uzdrowiskowe, nowy pawilon", "a low pavilion in pale grey concrete panels with narrow upright windows; its roof rises towards the forest and its end wall is all glass behind slanting rust-coloured fins.",
          colors=dict(wall=grey, roof="#8d9092", trim="#6f7375", frame="#3a3d40", glass=glass, plinth="#8d8a84", base=grey), bodies=[dict(rect_m=[-1, 38, -1, 26], height_m=8.45)], base_m=.1, stacks=[], blocks=p,
          anchors=anchor((23.0008536, 53.8597509), (.47, -.88), (.88, .47), 18.6))


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Read off Street View of 2017 to 2024 and the aerial photograph")
    theatre(block)
    hotel(block)
    sanatorium(block)
    return out


def dates():
    return _dates(DATES)
