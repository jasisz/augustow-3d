"""Bare brick the Augustów way: dark red-brown walls laid in irregular courses of cream and yellow brick, a darker course at
the foot, segmental arches of yellow brick over the openings and a corbelled cornice, on cottages and kamienice alike.
Earlier houses drew the same courses by hand as thin strips of masonry (3 Maja 20 in townhouses.py, the school on Szkolna,
house 22 on Baraki); new ones take them from here so that all look alike."""


CREAMS = ("#d9c48e", "#e3d3a3", "#d2b983", "#d4be86")   # the yellows of 3 Maja 20 and Szkolna among them


def _box(side, line, u0, u1, o0, o1, y0, y1, color, pattern=None):
    """A box on a wall in the town_house frame: u along the wall in frame metres, o out from the wall line."""
    lo, hi = sorted((line - o0, line - o1)) if side in ("front", "left") else sorted((line + o0, line + o1))
    rect = [u0, u1, lo, hi] if side in ("front", "back") else [lo, hi, u0, u1]
    return dict(rect_m=[round(v, 3) for v in rect], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **({"pattern": pattern} if pattern else {}))


def banded_brick(side, line, a, b, eave, openings=(), seed=0, plinth=(.45, "#5a3b30"), brick="#8f553e", cornice=True, upper=(), courses=()):
    """The Augustów way of building in bare brick: a dark red-brown wall laid in irregular courses of cream and yellow brick,
    a course of darker brick at the foot, segmental arches of yellow brick over the openings and a corbelled cornice under
    the eave. `openings` are (along, width, head) in frame metres; `upper` are (a, b, low, high) stretches of wall above the
    eave, e.g. a wall dormer, that carry the same courses. The courses wander by a few centimetres and some break off, so no
    two houses are banded alike (the seed picks the pattern). Returns blocks for town_house."""
    import random
    r, out = random.Random(seed), []
    stretches = [(a, b, plinth[0] + .1, eave - .35)] + list(upper)
    for p, q, low, high in stretches:
        y = low + r.uniform(.1, .3)
        while y < high - .1:
            thick, color = r.choice((.1, .14, .14, .18, .22)), r.choice(CREAMS)
            cuts, t = [], p
            if r.random() < .35 and q - p > 3:                                          # a course that breaks off for a stretch
                g0 = r.uniform(p + .5, q - 1.5)
                cuts = [(p, g0), (g0 + r.uniform(.4, 1.3), q)]
            for c0, c1 in cuts or [(p, q)]:
                out.append(_box(side, line, c0, c1, 0, .025, y, min(y + thick, high), color, "brick"))
            y += r.uniform(.5, .8)
    out.append(_box(side, line, a, b, 0, .035, -.1, plinth[0], plinth[1], "brick"))  # darker plinth course
    for at, w, head in openings:                                                       # segmental arches, a shallow rise in five slices
        l, rr = at - w / 2 - .17, at + w / 2 + .17
        for k in range(5):
            u0, u1 = l + (rr - l) * k / 5, l + (rr - l) * (k + 1) / 5
            m = ((u0 + u1) / 2 - at) / ((rr - l) / 2)
            rise = .12 * (1 - m * m)
            out.append(_box(side, line, u0, u1, 0, .045, head + .03 + rise * .6, head + .3 + rise, CREAMS[k % 2], "brick"))
    for y in courses:                                                                  # string courses between the floors
        out += [_box(side, line, a, b, 0, .08, y - .08, y + .06, CREAMS[0], "brick"), _box(side, line, a, b, 0, .12, y + .06, y + .14, brick, "brick")]
    if cornice:                                                                        # a corbelled cornice: a row of corbels, a cream course, a projecting course
        n = int((b - a - .2) / .32)
        out += [_box(side, line, a + .12 + .32 * k, a + .3 + .32 * k, 0, .12, eave - .52, eave - .38, brick, "brick") for k in range(n)]
        out += [_box(side, line, a - .05, b + .05, 0, .18, eave - .38, eave - .24, CREAMS[1], "brick"),
                _box(side, line, a - .1, b + .1, 0, .3, eave - .24, eave - .1, brick, "brick")]
    return out
