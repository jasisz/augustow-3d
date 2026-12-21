"""Bare brick the Augustów way: mottled red-brown walls laid in irregular, broken courses of ochre and yellow brick, a darker
course at the foot, segmental arches of yellow brick over the openings and a corbelled cornice, on cottages and kamienice
alike. Every house in this dress takes it from here so that all look alike: 3 Maja 20 (townhouses.py), the school on
Szkolna, house 22 on Baraki, the house on Chreptowicza (grey courses) and Wojska Polskiego 18 among them."""
import random


OCHRES = ("#c9a465", "#d2b073", "#bf9858", "#d9bd80", "#c6a26c", "#b98f55")   # the courses: ochre and yellow, never white
MOTTLE = ("#7a4232", "#9b5d40", "#a8714a", "#84503b", "#b08055", "#6f3d30")   # the red-brown wall is of many shades
CREAMS = OCHRES                                                                # the old name


def _box(side, line, u0, u1, o0, o1, y0, y1, color, pattern=None):
    """A box on a wall in the town_house frame: u along the wall in frame metres, o out from the wall line."""
    lo, hi = sorted((line - o0, line - o1)) if side in ("front", "left") else sorted((line + o0, line + o1))
    rect = [u0, u1, lo, hi] if side in ("front", "back") else [lo, hi, u0, u1]
    return dict(rect_m=[round(v, 3) for v in rect], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **({"pattern": pattern} if pattern else {}))


def banded_brick(side, line, a, b, eave, openings=(), seed=0, plinth=(.45, "#5a3b30"), brick="#8f553e", cornice=True, upper=(), courses=(),
                 creams=OCHRES, mottle=MOTTLE, band=(.07, .3), spacing=(.3, .75), broken=.7, patches=.9, pale=1.2, low=None,
                 clip=None, arches=True, put=None):
    """The Augustów way of building in bare brick: a mottled red-brown wall laid in irregular courses of ochre and yellow brick,
    a course of darker brick at the foot, segmental arches of yellow brick over the openings and a corbelled cornice under
    the eave. `openings` are (along, width, head[, sill]) in frame metres
    (the courses stop at their edges; without a sill an opening reaches the ground); `upper` are (a, b, low, high) stretches of wall above the
    eave, e.g. a wall dormer, that carry the same courses.

    No two houses are banded alike (the seed picks the pattern): each course has its own thickness (`band`, metres) and gap to
    the next (`spacing`); most break off for a stretch or two and step up or down by a brick here and there (`broken` is the
    share of such courses). `patches` (per square metre) lays darker and lighter stretches of brick over the wall so that it
    does not read as one red; `pale` (per square metre) scatters single pale bricks. `creams` and `mottle` give the colours, so
    grey lime courses on red brick work alike. `low` is where the courses begin (above the plinth by default); `clip(y)` may
    narrow a course at height y to (u0, u1) or drop it (None), e.g. in a gable. `plinth=None`, `cornice=False` and
    `arches=False` leave those out. With `put` the boxes are handed to put(side, line, u0, u1, o0, o1, y0, y1, color,
    pattern=...) instead of returned, for houses drawn with other helpers. Returns blocks for town_house."""
    r, out = random.Random(seed), []

    def box(*args, pattern="brick"):
        if put:
            put(side, line, *args, pattern=pattern)
        else:
            out.append(_box(side, line, *args, pattern))

    holes = [(o[0] - o[1] / 2 - .06, o[0] + o[1] / 2 + .06, o[3] if len(o) > 3 else -1, o[2] + .02) for o in openings]

    def spans(u0, u1, y, h):
        """The parts of a stretch from u0 to u1 at heights y..y+h left once clipped and cut round the openings."""
        if clip is not None:
            c = clip(y + h)
            if c is None:
                return []
            u0, u1 = max(u0, c[0]), min(u1, c[1])
        parts = [(u0, u1)]
        for h0, h1, s0, s1 in holes:
            if y < s1 and y + h > s0:
                parts = [x for p0, p1 in parts for x in ((p0, min(p1, h0)), (max(p0, h1), p1))]
        return [(p0, p1) for p0, p1 in parts if p1 - p0 > .12]

    start = low if low is not None else (plinth[0] if plinth else 0) + .1
    stretches = [(a, b, start, eave - (.35 if cornice else .05))] + list(upper)
    for p, q, y0, y1 in stretches:
        area = (q - p) * max(0, y1 - y0)
        for _ in range(int(area * patches)):                                           # mottling: stretches of other shades
            w, h = r.uniform(.3, 1.4), r.uniform(.14, .5)
            u, y = r.uniform(p, max(p, q - w)), r.uniform(y0, max(y0, y1 - h))
            for s in spans(u, min(q, u + w), y, h):
                box(*s, 0, .012, y, y + h, r.choice(mottle))
        y = y0 + r.uniform(.05, .3)
        while y < y1 - .08:
            thick, color = r.uniform(*band), r.choice(creams)
            pieces, t = [], p
            if r.random() < broken and q - p > 2:                                          # breaks off for a stretch or two
                for _ in range(r.choice((1, 1, 2, 3))):
                    g0 = r.uniform(t + .3, max(t + .4, q - 1))
                    if g0 >= q - .3:
                        break
                    pieces.append((t, g0))
                    t = g0 + r.uniform(.25, 1.4)
            pieces.append((t, q))
            for c0, c1 in pieces:
                if c1 - c0 < .2:
                    continue
                k, u = 0, c0                                                               # steps by a brick up or down along the way
                while u < c1 - .05:
                    v = min(c1, u + r.uniform(.8, 3.5)) if r.random() < broken else c1
                    dy = r.choice((0, 0, .07, -.07)) if k else 0
                    lo_, hi_ = y + min(dy, 0), min(y + thick + dy, y1)
                    if hi_ - lo_ > .05:
                        for s in spans(u, v, lo_, hi_ - lo_):
                            box(*s, 0, .025, lo_, hi_, color)
                    u, k = v, k + 1
            y += thick + r.uniform(*spacing)
        for _ in range(int(area * pale)):                                              # single pale bricks scattered about
            u, y = r.uniform(p, q - .3), r.uniform(y0, y1 - .08)
            for s in spans(u, u + r.choice((.25, .25, .5)), y, .075):
                box(*s, 0, .03, y, y + .075, r.choice(creams))
    if plinth:
        box(a, b, 0, .035, -.1, plinth[0], plinth[1])                                  # darker plinth course
    if arches:
        for at, w, head, *_ in openings:                                                 # segmental arches, a shallow rise in five slices
            l, rr = at - w / 2 - .17, at + w / 2 + .17
            for k in range(5):
                u0, u1 = l + (rr - l) * k / 5, l + (rr - l) * (k + 1) / 5
                m = ((u0 + u1) / 2 - at) / ((rr - l) / 2)
                rise = .12 * (1 - m * m)
                box(u0, u1, 0, .045, head + .03 + rise * .6, head + .3 + rise, creams[k % 2])
    for y in courses:                                                                  # string courses between the floors
        box(a, b, 0, .08, y - .08, y + .06, creams[0])
        box(a, b, 0, .12, y + .06, y + .14, brick)
    if cornice:                                                                        # a corbelled cornice: a row of corbels, a pale course, a projecting course
        n = int((b - a - .2) / .32)
        for k in range(n):
            box(a + .12 + .32 * k, a + .3 + .32 * k, 0, .12, eave - .52, eave - .38, brick)
        box(a - .05, b + .05, 0, .18, eave - .38, eave - .24, creams[1])
        box(a - .1, b + .1, 0, .3, eave - .24, eave - .1, brick)
    return out
