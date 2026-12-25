"""Houses that the map cuts in two under one roof: each half used to be closed by a hip or a gable of its own, with a valley between them where the
GUGiK surface model of 2025 shows one level ridge. Here the halves of a pair get one roof: the ridge runs on across the seam, and only the free end
of each half keeps its hip or its gable. Ridge, its distance from the front and the eaves are fitted to the surface model; the colours of the sheets
stay as they were, for many a pair is roofed in two of them. Run from townhouses.py after the streets."""
from schematy8 import slab
from schematy15 import body
from schematy24 import lit
from schematy26 import stack, tent
from schematy29 import across
from schematy33 import slope

# way: (the side where the other half stands, how the free end is closed, (t0, t1, d0, d1) of the roof, eaves, ridge, ridge from the front, lower parts of the outline)
ROOFS = {
    "250105483": ("left", "hip", (0, 7.5, 0, 12.2), 7.1, 10.25, 6.2, ()),
    "250105484": ("right", "hip", (0, 9.6, 2.8, 14.9), 7.1, 10.25, 8.9, ((0, 3.5, -.1, 2.78, 3.5),)),
    "247160657": ("right", "hip", (0, 7.9, 0, 10.0), 8.5, 10.6, 5.0, ((5.0, 8.1, 10.02, 11.7, 3.0),)),
    "247160663": ("left", "hip", (0, 8.1, 0, 10.0), 8.5, 10.6, 5.0, ((-.2, 3.1, 10.02, 11.7, 3.0),)),
    "246799388": ("right", "hip", (0, 8.2, 0, 9.1), 8.3, 10.1, 4.8, ()),
    "246799396": ("left", "hip", (.2, 9.9, 0, 9.1), 8.3, 10.1, 4.8, ()),
    "252116184": ("left", "hip", (-.13, 8.0, 0, 10.1), 8.7, 10.9, 5.5, ()),
    "252116202": ("right", "hip", (0, 8.0, 0, 10.2), 8.7, 10.9, 5.5, ()),
    "252116200": ("right", "hip", (0, 8.0, 0, 9.1), 9.4, 11.9, 4.6, ((-.2, 8.2, 9.12, 15.4, 6.0),)),
    "252116203": ("left", "hip", (0, 8.0, 0, 9.1), 9.4, 11.9, 4.6, ()),
    "252116189": ("right", "gable", (0, 8.9, -.57, 9.53), 9.4, 11.2, 3.33, ()),
    "252116194": ("left", "gable", (0, 7.3, .2, 10.3), 9.4, 11.2, 4.1, ()),
    "245865943": ("right", "hip", (0, 9.57, 0, 10.9), 8.2, 11.1, 5.4, ()),
    "245865945": ("left", "hip", (-.06, 9.5, 0, 10.9), 8.2, 11.1, 5.4, ((3.2, 6.3, 10.92, 12.8, 3.0),)),
    "247403335": ("right", "gable", (0, 9.8, 0, 9.5), 8.2, 10.4, 4.9, ((-.2, 6.1, 9.52, 12.3, 7.4),)),
    "247403349": ("left", "hip", (0, 8.9, 0, 9.5), 8.2, 10.4, 4.9, ((3.5, 9.1, 9.52, 12.9, 6.9),)),
    "247403338": ("right", "hip", (0, 9.5, 0, 9.1), 8.0, 10.2, 5.2, ((-.2, 7.2, 9.12, 14.6, 4.7),)),
    "247403342": ("left", "hip", (0, 10.0, 0, 9.1), 8.0, 10.2, 5.2, ((1.1, 10.2, 9.12, 13.3, 6.4),)),
    "246273837": ("right", "gable", (2.0, 10.1, 0, 9.8), 6.9, 9.5, 4.0, ((-.2, 1.98, -.2, 5.7, 4.0),)),
    "246273840": ("left", "gable", (0, 8.05, 0, 9.8), 6.9, 9.5, 4.0, ((-.2, 6.1, 9.82, 12.5, 3.6), (8.07, 9.9, -.2, 5.7, 4.6))),
    "440050134": ("left", "hip", (-.06, 8.2, 1.62, 10.0), 7.9, 10.2, 6.1, ((-.2, 4.0, -.2, 1.38, 4.9), (-.2, 5.7, 10.02, 14.9, 4.2))),
    "440050136": ("right", "hip", (0, 8.4, 1.65, 10.0), 7.9, 10.2, 6.1, ((4.4, 8.6, -.2, 1.63, 4.2), (2.3, 8.6, 10.02, 14.9, 4.2))),
    "250098898": ("right", "gable", (0, 7.9, 0, 9.0), 7.8, 10.0, 3.7, ((-.2, 8.1, 9.02, 12.5, 6.8),)),
    "250098918": ("left", "gable", (0, 7.7, 0, 9.0), 7.8, 10.0, 3.7, ((-.2, 7.9, 9.02, 12.6, 6.8),)),
    "247401197": ("right", "gable", (0, 8.55, 0, 9.2), 5.8, 8.3, 4.6, ((4.7, 8.8, 9.22, 12.5, 3.7),)),
    "247401210": ("left", "gable", (0, 9.2, 0, 13.3), 5.8, 8.3, 4.6, ()),
}
# Where the old model had read the eave too low, its upper floor moves up under the new one (Street View: two full floors on Kwaśna, May 2013, on
# Słowackiego, June 2019, and on Portowa, September 2024; on Wybickiego limes hide the walls and the floor is a guess): (sill, height) by storey.
FLOORS = {
    "246273837": ((1.3, 1.35), (4.3, 1.35)), "246273840": ((1.3, 1.35), (4.3, 1.35)),
    "440050134": ((1.9, 1.4), (5.2, 1.4)), "440050136": ((1.9, 1.4), (5.2, 1.4)),
    "250098898": ((2.0, 1.4), (5.1, 1.4)), "250098918": ((2.0, 1.4), (5.1, 1.4)),
    "247401197": ((1.2, 1.3), (3.8, 1.2)),
}
OVER = .45


def common(p, seam, end, rect, eave, ridge, at, low):
    """One half of a roof whose ridge runs on into the other half."""
    t0, t1, d0, d1 = rect
    t0, t1 = (t0 + .012, t1) if seam == "left" else (t0, t1 - .012)      # a finger's breadth inside the party wall, not in its plane
    cols = p["colors"]
    old = (p.get("roof") or {}).get("parts") or [{}]
    roof, gable = old[0].get("color", cols["roof"]), old[0].get("gable", cols.get("gable", cols["wall"]))
    kf, kb = (ridge - eave) / (at - d0), (ridge - eave) / (d1 - at)
    lo = eave - OVER * min(kf, kb)
    if end == "hip":
        cut = min((at - d0 + d1 - at) / 2, .75 * (t1 - t0))
        a, z = (t0, t1 + OVER) if seam == "left" else (t0 - OVER, t1)
        ends = [(t0, at), (t1 - cut, at)] if seam == "left" else [(t0 + cut, at), (t1, at)]
        b = [tent([(a, d0 - OVER), (z, d0 - OVER), (z, d1 + OVER), (a, d1 + OVER)], ends, lo, ridge, roof)]
    else:
        a, z = (t0, t1 + .3) if seam == "left" else (t0 - .3, t1)
        b = [across(t0, t1, [(d0, eave - .02), (d1, eave - .02), (at, ridge - .04)], gable)]
        b += slope(a, z, d0 - OVER, at, eave - OVER * kf, ridge, roof, over=(0, 0), thick=.1) + slope(a, z, at, d1 + OVER, ridge, eave - OVER * kb, roof, over=(0, 0), thick=.1)
    p["eave_m"] = eave
    p["roof"] = dict(p.get("roof") or {}, overhang_m=.05, dormers=[], parts=[dict(kind="flat", ridge="parallel", ridge_m=eave, rect_m=[t0 + .1, t1 - .1, d0 + .1, d1 - .1], color=roof)])
    if low:
        p["annexes"] = list(p.get("annexes") or []) + [dict(rect_m=list(q[:4]), height_m=q[4], top=roof) for q in low]
    for c in p.get("chimneys") or ():
        c["top_m"] = round(ridge + .7, 2)
    for q in p.get("blocks") or ():                                       # what stood up into the old roof ends below the new eave
        if q["to_m"] > eave + .15 and q["from_m"] >= eave - .8 and q.get("shape") is None:
            q["to_m"] = round(max(eave + .1, q["from_m"] + .05), 3)
    p["blocks"] = list(p.get("blocks") or []) + b


def villa(entries):
    """Mostowa 30: a gabled roof along the street over both outlines. The raised middle belongs to it: over the front of the house the same ridge
    throws a flatter slope, so that the wall stands higher there."""
    wall, eave, ridge, at = "#e4dfd2", 6.0, 8.35, 5.35
    for way, w, seam, (m0, m1) in (("245475933", 6.45, "right", (4.45, 6.5)), ("245475932", 10.6, "left", (.0, 6.0))):
        p = entries[way]["params"]
        roof, t0 = p["colors"]["roof"], .2 if seam == "left" else 0
        a, z = (t0, w + .35) if seam == "left" else (-.35, w)
        k = (ridge - eave) / at
        p["blocks"] = [b for b in p["blocks"] if not (b["from_m"] in (5.8, 7.55) and b["rect_m"][3] > 8)]                 # the old box of the raised middle and its lid
        p["blocks"] += [across(t0, w, [(0, eave - .02), (10.75, eave - .02), (at, ridge - .04)], wall), across(m0, m1, [(0, eave - .1), (at, eave - .1), (at, ridge - .05), (0, 6.98)], wall)]
        p["blocks"] += [q for u, v in ((a, m0), (m1, z)) if v - u > .4 for q in slope(u, v, -OVER, at, eave - k * OVER, ridge, roof, over=(0, 0), thick=.1)]
        p["blocks"] += slope(m0 - (.2 if seam == "right" else 0), m1 + (.2 if seam == "left" else 0), -OVER, at, 7.05 - .25 * OVER, ridge, roof, over=(0, 0), thick=.1) + slope(a, z, at, 10.75 + OVER, ridge, eave - k * OVER, roof, over=(0, 0), thick=.1)
        p["roof"] = dict(p["roof"], overhang_m=.05, dormers=[], parts=[dict(kind="flat", ridge="parallel", ridge_m=eave, rect_m=[.3, w - .1, .1, 10.6], color=roof)])
        p["eave_m"] = eave
        facades = p.setdefault("facades", {})                             # no line of trim under the eave: it would cross the windows of the middle
        facades["front"] = dict(facades.get("front") or {}, plain=True)


def lidded(p, eave, blocks, drop=(), stacks=()):
    """Take the old roof off a house, close its walls with a flat lid at `eave` and put `blocks` on them. `drop` names boxes (t0, t1, d0, d1, y) of
    old windows above y that end up inside the new roof; `stacks` are chimneys as (t, d, foot, top)."""
    inside = lambda b, q: q[0] <= (b["rect_m"][0] + b["rect_m"][1]) / 2 <= q[1] and q[2] <= (b["rect_m"][2] + b["rect_m"][3]) / 2 <= q[3] and b["from_m"] >= q[4]  # noqa: E731
    old = [b for b in p.get("blocks") or [] if not any(inside(b, q) for q in drop)]
    if "bodies" in p:
        p["roofs"] = []
    else:
        rects = [q["rect_m"] for q in p["roof"]["parts"] if q.get("rect_m")]
        t0, t1, d0, d1 = rects[0]
        p["eave_m"] = eave
        p["roof"] = dict(p["roof"], overhang_m=0, dormers=[], parts=[dict(kind="flat", ridge="parallel", ridge_m=eave, rect_m=[t0 + .2, t1 - .2, d0 + .2, d1 - .2], color=p["colors"]["wall"])])
        p["chimneys"] = []
    p["blocks"] = old + blocks + [q for c in stacks for q in stack(*c, p["colors"].get("chimney", "#8a5244"), .7, .6)]


def saddle(t0, t1, d0, d1, one, top, two, at, wall, roof, *, axis="t", low=None, k=.3):
    """The attic of a joined house: its gabled body from `low` up and the two slopes. Axis "t" has the ridge run back from the front at t = `at`,
    axis "d" along the front at d = `at`; the verges stand out by k only where the end is free (k may be a pair)."""
    k0, k1 = k if isinstance(k, tuple) else (k, k)
    low = min(one, two) - .3 if low is None else low
    if axis == "t":
        a, z = (top - one) / (at - t0), (top - two) / (t1 - at)
        return [body([(t0, low), (t1, low), (t1, two), (at, top - .04), (t0, one)], d0, d1, wall)] + slope(t0 - OVER, at, d0 - k0, d1 + k1, one - a * OVER, top, roof, axis="t", over=(0, 0), thick=.1) + slope(at, t1 + OVER, d0 - k0, d1 + k1, top, two - z * OVER, roof, axis="t", over=(0, 0), thick=.1)
    a, z = (top - one) / (at - d0), (top - two) / (d1 - at)
    return [across(t0, t1, [(d0, low), (d1, low), (d1, two), (at, top - .04), (d0, one)], wall)] + slope(t0 - k0, t1 + k1, d0 - OVER, at, one - a * OVER, top, roof, over=(0, 0), thick=.1) + slope(t0 - k0, t1 + k1, at, d1 + OVER, top, two - z * OVER, roof, over=(0, 0), thick=.1)


def turned(have):
    """The pairs of the second look (ridges that turned a corner at the seam, crossed it or met at right angles). Each half is drawn in the
    frame of its own front; heights and ridges from the GUGiK surface model of 2025, forms checked on the orthophoto of 2025."""
    G = .012                                                                 # a finger's breadth on either side of the seam
    of = lambda way: (have[way]["params"], have[way]["params"]["colors"]["wall"], have[way]["params"]["colors"]["roof"])     # noqa: E731
    # Jaćwieska 20 and Waryńskiego 44: one saddle across both
    p, w, r = of("440236549")
    lidded(p, 3.4, saddle(0, 11.85, 0, 4.4 - G, 3.6, 6.6, 3.3, 4.6, w, r, low=3.2, k=(.3, 0)), drop=((5.2, 6.7, 4.3, 4.7, 3.5),))
    p, w, r = of("440236878")
    lidded(p, 3.4, saddle(0, 5.8 - G, 0, 11.85, 3.6, 6.6, 3.3, 4.6, w, r, axis="d", low=3.2, k=(.3, 0)), drop=((2.2, 3.6, 11.8, 12.1, 3.5),))
    # Żytnia 4 and 2: the ridge runs back from one lane to the other
    p, w, r = of("439567031")
    lidded(p, 7.0, saddle(3.2, 11.8, 1.32, 8.7 - G, 7.75, 9.35, 7.15, 8.05, w, r, low=6.8, k=(.35, 0)), stacks=((8.3, 7.6, 9.0, 10.2),))
    p, w, r = of("439567137")
    lidded(p, 7.0, saddle(3.5, 12.1, .02, 8.2 - G, 7.15, 9.35, 7.75, 7.25, w, r, low=6.8, k=(.35, 0)), stacks=((6.4, 4.0, 9.0, 10.1),))
    for q in p["annexes"]:                                                    # the low wing is one floor high in the survey
        q["height_m"] = 3.0
    # Ramotowskiego 9 and 7: one hipped roof
    p, w, r = of("246275410")
    lidded(p, 8.6, [tent([(G, 1.55), (8.95, 1.55), (8.95, 11.1), (G, 11.1)], [(G, 6.5), (5.3, 6.5)], 8.74, 10.8, r)])
    p, w, r = of("246275413")
    lidded(p, 8.6, [tent([(-.45, -.45), (9.15, -.45), (9.15, 8.5 - G), (-.45, 8.5 - G)], [(4.2, 3.2), (4.2, 8.5 - G)], 8.74, 10.8, r)])
    # Kwaśna 18 and Kościuszki 18: a gabled roof along Kwaśna
    p, w, r = of("250081585")
    lidded(p, 7.4, saddle(G, 9.2, 0, 8.6, 7.8, 9.5, 7.45, 4.4, w, r, axis="d", low=7.2, k=(0, .3)), stacks=((3.3, 4.6, 9.2, 10.2),))
    p, w, r = of("250081595")
    lidded(p, 7.4, saddle(0, 8.6, 0, 9.95 - G, 7.45, 9.5, 7.8, 4.2, w, r, low=7.2, k=(.3, 0)), stacks=((4.6, 8.6, 9.2, 10.2),))
    # Agrestowa 12 and 10: a hipped roof along the street and the steep gable that crosses it at the right
    p, w, r = of("252118573")
    for b in p["blocks"]:                                                      # its stone facing lay within a centimetre of the window frames
        if b.get("pattern") == "brick" and b["rect_m"][2] == -.04:
            b["rect_m"] = [*b["rect_m"][:2], -.035, b["rect_m"][3]]
    lidded(p, 9.6, [tent([(1.75, -.5), (11.3 - G, -.5), (11.3 - G, 10.6), (1.75, 10.6)], [(6.4, 4.9), (11.3 - G, 4.9)], 9.5, 11.75, r)], stacks=((7.0, 4.8, 11.2, 12.4),))
    p["annexes"] = list(p.get("annexes") or []) + [dict(rect_m=[-.3, 2.25, 3.5, 7.7], height_m=5.0, top=r), dict(rect_m=[2.5, 5.2, 10.12, 11.6], height_m=4.0, top=r)]
    p, w, r = of("252118561")
    lidded(p, 8.2, [body([(4.35, 8.0), (7.5, 8.0), (7.5, 8.5), (5.9, 11.75), (4.35, 9.8)], .01, 5.0, w), slab(G, 4.4, .02, 5.0, 8.0, 9.55, w), slab(G, 9.0, 3.32, 10.1, 8.0, 8.7, w), slab(G, 6.0, 3.32, 10.1, 8.6, 9.55, w),
                    tent([(G, -.5), (4.9, -.5), (9.5, 3.0), (9.5, 10.6), (G, 10.6)], [(G, 4.9), (6.2, 4.9)], 9.5, 11.75, r)] + slope(4.3, 5.9, -.5, 5.0, 9.85, 11.85, r, axis="t", over=(0, 0), thick=.1) + slope(5.9, 8.3, -.5, 5.0, 11.85, 6.9, r, axis="t", over=(0, 0), thick=.1),
           stacks=((1.0, 5.0, 11.2, 12.6),))
    # Malinowa 19 and 21: each half keeps its gable to the street, and a second ridge crosses both
    for way, inner in (("252116187", 1), ("252116204", 0)):
        p, w, r = of(way)
        a, z = (4.05, 8.1 - G) if inner else (.05 + G, 4.05)
        b, y = (-.1, 4.05) if inner else (4.05, 8.1)
        k = 2.15 / 4.2
        p["blocks"] = list(p.get("blocks") or []) + slope(a, z, 3.4, 7.6, 10.12 - 4.2 * k, 10.12, r, over=(0, 0), thick=.1) + slope(a, z, 7.6, 11.9, 10.12, 10.12 - 4.3 * k, r, over=(0, 0), thick=.1)
        p["blocks"] += [across(b + .15 if inner else b, y if inner else y - .15, [(6.3, 7.8), (9.6, 7.8), (9.6, 8.35), (7.95, 9.75), (6.3, 8.35)], w)] + slope(b - .2 if inner else b, y if inner else y + .2, 5.95, 7.95, 8.1, 9.85, r, over=(0, 0), thick=.1) + slope(b - .2 if inner else b, y if inner else y + .2, 7.95, 9.95, 9.85, 8.1, r, over=(0, 0), thick=.1)
    # Kwaśna 39A: the ridge of the whole row turns the corner here instead of ending in two pyramids
    p, w, r = of("250100619")
    lidded(p, 9.2, [tent([(G, -.5), (12.2, -.5), (12.5, .5), (17.0, 5.0), (18.3, 5.0), (18.3, 13.1), (G, 13.1)], [(G, 6.4), (11.5, 6.4)], 9.15, 12.6, r), tent([(4.6, -.48), (12.2, -.48), (12.5, .52), (17.0, 5.02), (18.28, 5.02), (18.28, 17.7), (4.6, 17.7)], [(11.5, 6.42), (11.5, 17.7)], 9.13, 12.57, r),
                    body([(5.1, 9.0), (17.7, 9.0), (17.7, 9.35), (11.5, 12.45), (5.1, 9.3)], 13.0, 17.2, w)], stacks=((9.6, 8.0, 11.6, 13.2),))
    # Ramotowskiego 26 and 28: a ridge along the street that turns back at both ends
    p, w, r = of("246278263")
    lidded(p, 8.7, [tent([(G + .1, -.45), (9.65, -.45), (9.65, 8.75), (G + .1, 8.75)], [(G + .1, 4.4), (6.1, 4.4)], 8.8, 11.0, r), tent([(2.75, 3.0), (9.63, 3.0), (9.63, 10.65), (2.75, 10.65)], [(5.7, 5.8), (5.7, 10.65)], 8.78, 10.7, r), body([(3.2, 8.7), (9.2, 8.7), (9.2, 8.75), (5.7, 10.5), (3.2, 8.75)], 8.3, 10.2, w)], drop=((3.0, 9.4, 8.1, 10.4, 8.7),))
    p, w, r = of("246278266")
    lidded(p, 8.7, [tent([(-.45, -.45), (9.1 - G, -.45), (9.1 - G, 8.75), (-.45, 8.75)], [(3.2, 4.4), (9.1 - G, 4.4)], 8.8, 11.0, r), tent([(-.43, 2.8), (7.45, 2.8), (7.45, 13.05), (-.43, 13.05)], [(3.3, 6.2), (3.3, 13.05)], 8.78, 10.7, r), body([(0, 8.7), (7.0, 8.7), (7.0, 8.75), (3.3, 10.45), (0, 8.75)], 8.3, 12.6, w)], drop=((-.2, 7.3, 8.1, 12.8, 8.6),))
    # Kościuszki 40 and 38: a roof along the street between two steep gables at its ends
    p, w, r = of("250091700")
    lidded(p, 7.8, [across(3.52, 7.6 - G, [(.05, 7.6), (10.2, 7.6), (10.2, 8.35), (4.9, 10.6), (.05, 8.25)], w), body([(0, 7.6), (5.2, 7.6), (5.2, 8.6), (2.5, 10.95), (0, 7.8)], 1.42, 10.2, w)] + slope(3.4, 7.6 - G, -.45, 4.9, 8.02, 10.7, r, over=(0, 0), thick=.1) + slope(3.4, 7.6 - G, 4.9, 10.65, 10.7, 8.15, r, over=(0, 0), thick=.1)
           + slope(-.45, 2.5, 1.0, 10.6, 7.25, 11.05, r, axis="t", over=(0, 0), thick=.1) + slope(2.5, 5.3, 1.0, 10.6, 11.05, 8.5, r, axis="t", over=(0, 0), thick=.1), drop=((3.0, 4.7, -.2, .1, 6.8),), stacks=((6.4, 7.6, 9.4, 11.2),))
    p["blocks"] += lit(((0, 1.42), (3.5, 1.42)), [(2.3, 1.1, 8.0, 9.2, 2)], "#f1efe8")        # the attic window belongs to the gable, not to the bay
    p, w, _ = of("250091715")
    p["colors"]["roof"] = r                                                   # both halves are roofed in the same dark blue sheet on the orthophoto
    lidded(p, 7.8, [across(G, 4.48, [(.02, 7.6), (10.1, 7.6), (10.1, 8.35), (4.9, 10.6), (.02, 8.25)], w), body([(3.6, 7.6), (8.4, 7.6), (8.4, 7.8), (6.3, 10.95), (3.6, 8.6)], 1.42, 10.1, w)] + slope(G, 5.2, -.45, 4.9, 8.02, 10.7, r, over=(0, 0), thick=.1) + slope(G, 5.2, 4.9, 10.65, 10.7, 8.15, r, over=(0, 0), thick=.1)
           + slope(3.4, 6.3, 1.0, 10.6, 8.5, 11.05, r, axis="t", over=(0, 0), thick=.1) + slope(6.3, 8.85, 1.0, 10.6, 11.05, 7.25, r, axis="t", over=(0, 0), thick=.1), drop=((-.2, 8.6, -.2, .1, 7.95),), stacks=((3.0, 7.6, 9.4, 11.4),))
    return 17


def apply(entries):
    """Rewrite the roofs in place; returns how many halves were joined."""
    have = {e["target"].rsplit("-", 1)[-1]: e for e in entries}
    for way, spec in ROOFS.items():
        p = have[way]["params"]
        common(p, *spec)
        if way in ("252116184", "252116200"):                              # their brick feet stand before the plinth, whose end would lie in one plane with theirs
            p["plinth_m"] = .05
        if way in FLOORS:
            first = p["storeys"][0]
            p["storeys"] = [dict(first, sill_m=lo, height_m=h) for lo, h in FLOORS[way]]
    villa(have)
    return len(ROOFS) + 2 + turned(have)
