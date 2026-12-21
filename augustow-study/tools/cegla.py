"""Bare brick the Augustów way: red-brown walls laid with even courses of ochre or yellow brick at a steady rhythm, a darker
course at the foot, segmental arches of yellow brick over the openings and a corbelled cornice, on cottages and kamienice
alike. Every house in this dress takes it from here so that all look alike: 3 Maja 20 (townhouses.py), the school on
Szkolna, house 22 on Baraki, the house on Chreptowicza (grey courses) and Wojska Polskiego 18 among them. The courses are
level and continuous, a band every few courses of the same thickness all round the house, broken only by the openings,
as on the houses themselves; the red brick between them is of one colour."""

OCHRES = ("#c9a465", "#d2b073", "#bf9858", "#d9bd80", "#c6a26c", "#b98f55")   # the courses: ochre and yellow, never white
CREAMS = OCHRES                                                                # the old name


def _box(side, line, u0, u1, o0, o1, y0, y1, color, pattern=None):
    """A box on a wall in the town_house frame: u along the wall in frame metres, o out from the wall line."""
    lo, hi = sorted((line - o0, line - o1)) if side in ("front", "left") else sorted((line + o0, line + o1))
    rect = [u0, u1, lo, hi] if side in ("front", "back") else [lo, hi, u0, u1]
    return dict(rect_m=[round(v, 3) for v in rect], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **({"pattern": pattern} if pattern else {}))


def _mean(v):
    return sum(v) / len(v) if isinstance(v, (tuple, list)) else v


def banded_brick(side, line, a, b, eave, openings=(), seed=0, plinth=(.45, "#5a3b30"), brick="#8f553e", cornice=True, upper=(), courses=(),
                 creams=OCHRES, mottle=None, band=.15, spacing=.39, broken=0, patches=0, pale=0, low=None,
                 clip=None, arches=True, put=None, face=None, piers=None, arch=None, levels=None, checker=(), ledges=()):
    """The Augustów way of building in bare brick: a red-brown wall of one even colour laid with even courses of ochre or
    yellow brick, a course of darker brick at the foot, segmental arches of yellow brick over the openings and a corbelled
    cornice under the eave. `openings` are (along, width, head[, sill]) in frame metres
    (the courses stop at their edges; without a sill an opening reaches the ground); `upper` are (a, b, low, high) stretches of wall above the
    eave, e.g. a wall dormer, that carry the same courses.

    The courses are level and continuous: each `band` metres thick (two brick courses by default) with `spacing` metres of red
    brick between them (five courses), counted from `low` (above the plinth by default) on every wall alike, so that they meet
    at the corners; a tuple gives its mean. `creams[0]` is the colour of the courses, so grey lime courses on red brick work
    alike. `clip(y)` may narrow a course at height y to (u0, u1) or drop it (None), e.g. in a gable. `plinth=None`,
    `cornice=False` and `arches=False` leave those out. With `put` the boxes are handed to put(side, line, u0, u1, o0, o1,
    y0, y1, color, pattern=...) instead of returned, for houses drawn with other helpers. `seed`, `mottle`, `broken`,
    `patches` and `pale` are kept for old callers and do nothing: the red brick is one colour (an earlier mottled look was
    evening light on a photograph).

    Many such houses are of one colour below and banded above: `face=(top, colour)` lays the wall from the plinth up to `top`
    in that brick (cut round the openings), `piers` is the colour of the narrow reveals of brick either side of every opening
    there, and the courses then begin at `low` (the top of the face, as a rule). `arch` gives the colour of the arches (the
    course colours by default).

    Some friezes are not banded in a rhythm: `levels` lists the plain courses as (low, high) instead of the rhythm; `checker`
    lists (low, high) stretches laid as a dotted course, single bricks of the course colour alternating with the wall brick
    along it, every brick course (0.08 m) shifted by one brick against the one below; `ledges` are (low, high) courses of
    the course colour that stand slightly out of the wall. All are cut round the openings and clipped like the courses.
    Returns blocks for town_house."""
    out = []
    band, spacing = _mean(band), _mean(spacing)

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
    if face:                                                                           # the lower storey faced in one brick
        bottom = plinth[0] if plinth else 0
        for s in spans(a, b, bottom, face[0] - bottom):
            box(*s, 0, .02, bottom, face[0], face[1])
        if piers:
            for at, w, head, *sill in openings:
                for u0 in (at - w / 2 - .3, at + w / 2 + .06):
                    box(u0, u0 + .24, 0, .03, max(bottom, sill[0] - .1) if sill else bottom, min(head + .02, face[0]), piers)
    for p, q, y0, y1 in ([] if levels is not None else [(a, b, start, eave - (.35 if cornice else .05))] + list(upper)):
        k = max(0, int((y0 - start) // (band + spacing)))                              # the same rhythm on every stretch and wall
        while (y := start + spacing + k * (band + spacing)) < y1 - .05:
            if y + band > y0:
                lo_, hi_ = max(y, y0), min(y + band, y1)
                for s in spans(p, q, lo_, hi_ - lo_):
                    box(*s, 0, .025, lo_, hi_, creams[0])
            k += 1
    for y0, y1 in levels or ():
        for s in spans(a, b, y0, y1 - y0):
            box(*s, 0, .025, y0, y1, creams[0])
    for y0, y1 in ledges:
        for s in spans(a, b, y0, y1 - y0):
            box(s[0] - .02, s[1] + .02, 0, .06, y0, y1, creams[0])
    for y0, y1 in checker:                                                             # a dotted course: one brick of each colour in turn
        n = max(1, round((y1 - y0) / .08))
        for r in range(n):
            lo_, hi_ = y0 + (y1 - y0) * r / n, y0 + (y1 - y0) * (r + 1) / n
            for s0, s1 in spans(a, b, lo_, hi_ - lo_):
                u = a + .25 * (r % 2)
                while u < s1:
                    if min(u + .23, s1) - max(u, s0) > .05:
                        box(max(u, s0), min(u + .23, s1), 0, .025, lo_ + .01, hi_ - .01, creams[0])
                    u += .5
    if plinth:
        box(a, b, 0, .035, -.1, plinth[0], plinth[1])                                  # darker plinth course
    if arches:
        for at, w, head, *_ in openings:                                                 # segmental arches, a shallow rise in five slices
            l, rr = at - w / 2 - .17, at + w / 2 + .17
            for k in range(5):
                u0, u1 = l + (rr - l) * k / 5, l + (rr - l) * (k + 1) / 5
                m = ((u0 + u1) / 2 - at) / ((rr - l) / 2)
                rise = .12 * (1 - m * m)
                box(u0, u1, 0, .045, head + .03 + rise * .6, head + .3 + rise, arch or creams[k % len(creams)])
    for y in courses:                                                                  # string courses between the floors
        box(a, b, 0, .08, y - .08, y + .06, creams[0])
        box(a, b, 0, .12, y + .06, y + .14, brick)
    if cornice:                                                                        # a corbelled cornice: a row of corbels, a pale course, a projecting course
        n = int((b - a - .2) / .32)
        for k in range(n):
            box(a + .12 + .32 * k, a + .3 + .32 * k, 0, .12, eave - .52, eave - .38, brick)
        box(a - .05, b + .05, 0, .18, eave - .38, eave - .24, creams[-1])
        box(a - .1, b + .1, 0, .3, eave - .24, eave - .1, brick)
    return out
