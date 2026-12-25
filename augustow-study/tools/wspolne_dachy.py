"""Houses that the map cuts in two under one roof: each half used to be closed by a hip or a gable of its own, with a valley between them where the
GUGiK surface model of 2025 shows one level ridge. Here the halves of a pair get one roof: the ridge runs on across the seam, and only the free end
of each half keeps its hip or its gable. Ridge, its distance from the front and the eaves are fitted to the surface model; the colours of the sheets
stay as they were, for many a pair is roofed in two of them. Run from townhouses.py after the streets."""
from schematy26 import tent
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
    return len(ROOFS) + 2
