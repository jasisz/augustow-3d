"""Fit simple roofs to measured heights: which form, which way the ridge runs, how high the eaves and the ridge are.

    fit(polygon, x, y, h) -> Fit(parts, error, inliers)

The outline is cut into at most four rectangles along its own directions. Each gets the simplest form that explains the heights:
flat, shed, gabled (also with the ridge off the middle or one eave lower), gambrel, hipped, half-hipped. Every form is
    height = eave + rise * level(position)
with a fixed level function, so eave and rise come from one robust line fit and the forms are compared by the error they leave.
Heights above a point of ground, metres; no names of places, no files: tools/roofs.py feeds it."""

import math
from collections import namedtuple

import numpy as np
from shapely import distance, points
from shapely.affinity import rotate
from shapely.geometry import box

CAP = 1.0            # metres: a chimney, a dormer or a branch counts no more than this
NEAR = 0.30          # an "inlier" lies this close to the fitted roof
MOST_PARTS = 4
NARROWEST = 1.9      # metres: a part narrower than this is more often a neighbour's wall than a porch
FORM_COST = {"flat": 0.0, "shed": 0.012, "gabled": 0.015, "hipped": 0.03, "half-hipped": 0.045, "gambrel": 0.045}
SKEW_COST, PART_COST = 0.01, 0.05
GOOD = 0.10          # a roof explained this well is not cut into parts
LOWEST_EAVE = 1.0    # lower than this it is a slope of earth or a hedge
LEAST_RISE = 0.35    # a slope that rises less over its whole width is drawn as flat

OVERHANGS = [(a, b, c, d) for a in (0, 1.2) for b in (0, 1.2) for c in (0, 1.2) for d in (0, 1.2)] + [(0.6, 0.6, 0.6, 0.6)]

Part = namedtuple("Part", "form axis box eave ridge peak drop run")
# axis: 0 = the ridge runs along u, 1 = along v (shed: rises towards +v or, with axis 1, +u; a negative rise turns it)
# box: u0, v0, u1, v1; peak: where the ridge is, -1..1 across; drop: level of the eave on the + side (0 = both the same);
# run: length of a hip along the ridge, metres, 0 without hips
Fit = namedtuple("Fit", "parts error inliers cells angle worst")
# worst: the error of the part that fits worst, of those that are the highest over 8 cells or more


def main_angle(polygon):
    """The direction of the walls, degrees in [0, 90): the angle most of the wall length agrees with."""
    rows = []
    for ring in (polygon.exterior, *polygon.interiors):
        c = np.asarray(ring.coords)
        d = np.diff(c, axis=0)
        rows.append(np.c_[np.degrees(np.arctan2(d[:, 1], d[:, 0])) % 90, np.hypot(d[:, 0], d[:, 1])])
    rows = np.concatenate(rows)
    rows = rows[rows[:, 1] > 0.05]
    away = np.abs((rows[:, None, 0] - rows[None, :, 0] + 45) % 90 - 45)
    votes = (np.exp(-((away / 3) ** 2)) * rows[None, :, 1]).sum(1)
    best = int(np.argmax(votes))
    w = np.exp(-((away[best] / 3) ** 2)) * rows[:, 1]
    return float((rows[best, 0] + (((rows[:, 0] - rows[best, 0] + 45) % 90 - 45) * w).sum() / w.sum()) % 90)


def level(form, across, along, length, peak=0.0, drop=0.0, run=0.0):
    """0 at the eaves, 1 at the ridge. `across` in [-1, 1] over the width, `along` metres from the nearer end."""
    if form == "flat":
        return np.zeros_like(across)
    if form == "shed":
        return (across + 1) / 2
    left = (across + 1) / (1 + peak)
    right = drop + (1 - drop) * (1 - across) / (1 - peak)
    if form == "gambrel":
        x = 1 - np.abs(across)
        return np.minimum(x / 0.34 * 0.72, 0.72 + (x - 0.34) / 0.66 * 0.28)
    v = np.minimum(left, right)
    if form == "hipped":
        v = np.minimum(v, along / max(run, 0.01))
    elif form == "half-hipped":
        v = np.minimum(v, 0.5 + 0.5 * along / max(run, 0.01))
    return v


def _candidates(U, V, b, quick):
    """(form, axis, peak, drop, run, cost, levels, box) of every form tried on the points U, V in the rectangle b."""
    u0, v0, u1, v1 = b
    out = [("flat", 0, 0, 0, 0, 0.0, np.zeros(len(U)), b)]
    for axis in (0, 1):
        A, C, a0, a1, c0, c1 = (U, V, u0, u1, v0, v1) if axis == 0 else (V, U, v0, v1, u0, u1)
        length, width = a1 - a0, c1 - c0
        across = np.clip((C - (c0 + c1) / 2) / (width / 2), -1, 1)
        along = np.clip(np.minimum(A - a0, a1 - A), 0, None)
        add = lambda form, cost, **k: out.append((form, axis, k.get("peak", 0), k.get("drop", 0), k.get("run", 0), cost,  # noqa: E731
                                                  level(form, across, along, length, **k), b))
        add("shed", FORM_COST["shed"])
        if width < 2.2:
            continue
        for peak in (-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6):
            for drop in (-0.6, -0.3, 0, 0.3, 0.6):
                if width < 4 and (peak or drop):
                    continue
                add("gabled", FORM_COST["gabled"] + SKEW_COST * ((peak != 0) + (drop != 0)), peak=peak, drop=drop)
        if width > 5:
            add("gambrel", FORM_COST["gambrel"])
        if length < width * 0.8 or width < 4:
            continue
        # Hips meet the eaves, and the eaves stand out from the walls, on an ill-drawn outline to one side more than to the other.
        for more in ((0, 0, 0, 0),) if quick else OVERHANGS:
            wide = [a0 - more[0], a1 + more[1], c0 - more[2], c1 + more[3]]
            half = (wide[3] - wide[2]) / 2
            if wide[1] - wide[0] < 2 * half * 0.98:
                continue
            across = np.clip((C - (wide[2] + half)) / half, -1, 1)
            along = np.clip(np.minimum(A - wide[0], wide[1] - A), 0, None)
            own = (wide[0], wide[2], wide[1], wide[3]) if axis == 0 else (wide[2], wide[0], wide[3], wide[1])
            for f in (0.45, 0.7, 1.0, 1.35):
                run = min((wide[1] - wide[0]) / 2, f * half)
                out.append(("hipped", axis, 0, 0, run, FORM_COST["hipped"] + 0.004 * (sum(more) > 0), level("hipped", across, along, 0, run=run), own))
                if f < 1:
                    out.append(("half-hipped", axis, 0, 0, run, FORM_COST["half-hipped"], level("half-hipped", across, along, 0, run=run), own))
    return out


def _solve(L, h, rounds=9):
    """Robust eave and rise for each row of levels L (k, n): iterated weighted least squares on capped absolute error."""
    k, n = L.shape
    e = np.full(k, np.median(h))
    r = np.zeros(k)
    w = np.ones((k, n))
    flat = np.ptp(L, axis=1) < 1e-9
    for _ in range(rounds):
        W = w.sum(1)
        ml, mh = (w * L).sum(1) / W, (w * h).sum(1) / W
        var = (w * (L - ml[:, None]) ** 2).sum(1)
        cov = (w * (L - ml[:, None]) * (h[None] - mh[:, None])).sum(1)
        r = np.where(flat | (var < 1e-9), 0, cov / np.maximum(var, 1e-9))
        e = mh - r * ml
        d = np.abs(h[None] - e[:, None] - r[:, None] * L)
        w = np.where(d > CAP, 0.02, 1 / np.maximum(d, 0.04))
    return e, r, np.minimum(d, CAP).mean(1)


def one(U, V, h, b, quick=False):
    """The best single form on a rectangle: (score, Part). The score is the mean capped error plus the price of the form."""
    most = 160 if quick else 600
    if len(U) > most:
        pick = np.linspace(0, len(U) - 1, most).astype(int)
        U, V, h = U[pick], V[pick], h[pick]
    rows = _candidates(U, V, b, quick)
    e, r, error = _solve(np.stack([c[6] for c in rows]), h, 5 if quick else 9)
    best = (math.inf, None)
    for (form, axis, peak, drop, run, cost, _, own), eave, rise, err in zip(rows, e, r, error):
        if form not in ("flat", "shed") and rise < LEAST_RISE or form == "shed" and abs(rise) < LEAST_RISE:
            continue
        if form not in ("flat", "shed"):
            width = (b[3] - b[1]) if axis == 0 else (b[2] - b[0])
            low = eave + min(0, drop) * rise
            if rise * (1 - min(0, drop)) > 1.1 * width or low < LOWEST_EAVE:
                continue
        if form == "shed" and (min(eave, eave + rise) < LOWEST_EAVE or abs(rise) > 1.0 * ((b[3] - b[1]) if axis == 0 else (b[2] - b[0]))):
            continue
        score = err + cost
        if score < best[0] - 1e-9:
            best = score, Part(form, axis, tuple(map(float, own)), float(eave), float(eave + rise), peak, drop, run)
    return best


def _refine(U, V, h, best):
    """Move the ridge and the eaves of a gable in small steps while the error falls."""
    score, p = best
    if p is None or p.form != "gabled":
        return best
    u0, v0, u1, v1 = p.box
    C, c0, c1 = (V, v0, v1) if p.axis == 0 else (U, u0, u1)
    if c1 - c0 < 3:
        return best
    across = np.clip((C - (c0 + c1) / 2) / ((c1 - c0) / 2), -1, 1)
    peak, drop = p.peak, p.drop
    for step in (0.1, 0.05):
        for _ in range(4):
            tries = [(min(0.8, max(-0.8, round(peak + i * step, 2))), min(0.8, max(-1.0, round(drop + j * 2 * step, 2)))) for i in (-1, 0, 1) for j in (-1, 0, 1)]
            e, r, error = _solve(np.stack([level("gabled", across, across, 0, a, b) for a, b in tries]), h)
            cost = [FORM_COST["gabled"] + SKEW_COST * ((abs(a) > 0.04) + (abs(b) > 0.04)) for a, b in tries]
            k = int(np.argmin(error + cost + 0.004 * (np.arange(9) != 4)))
            if error[k] + cost[k] >= score - 1e-4 or r[k] < LEAST_RISE or e[k] + min(0, tries[k][1]) * r[k] < LOWEST_EAVE:
                break
            peak, drop = tries[k]
            score, p = float(error[k] + cost[k]), p._replace(eave=float(e[k]), ridge=float(e[k] + r[k]), peak=peak, drop=drop)
    return score, p


def _merged(leaves, U, V, h):
    """Put two parts back into one where a single form does nearly as well: two sheds back to back are a gable."""
    again = True
    while again and len(leaves) > 1:
        again = False
        for i in range(len(leaves)):
            for j in range(i + 1, len(leaves)):
                (s0, p0, i0, g0), (s1, p1, i1, g1) = leaves[i], leaves[j]
                b0, b1 = g0.bounds, g1.bounds
                b = (*np.minimum(b0[:2], b1[:2]), *np.maximum(b0[2:], b1[2:]))
                size = lambda q: (q[2] - q[0]) * (q[3] - q[1])  # noqa: E731
                if size(b) > 1.12 * (size(b0) + size(b1)):
                    continue
                idx = np.concatenate([i0, i1])
                s, p = _refine(U[idx], V[idx], h[idx], one(U[idx], V[idx], h[idx], tuple(map(float, b))))
                if p and s < max(GOOD, (s0 * len(i0) + s1 * len(i1)) / len(idx) + 0.035):
                    leaves[i] = s, p, idx, g0.union(g1)
                    del leaves[j]
                    again = True
                    break
            if again:
                break
    return leaves


def heights(part, U, V, inside=True):
    """The roof of one part at points; -inf outside its rectangle."""
    u0, v0, u1, v1 = part.box
    A, C, a0, a1, c0, c1 = (U, V, u0, u1, v0, v1) if part.axis == 0 else (V, U, v0, v1, u0, u1)
    across = np.clip((C - (c0 + c1) / 2) / ((c1 - c0) / 2), -1, 1)
    along = np.clip(np.minimum(A - a0, a1 - A), 0, None)
    z = part.eave + (part.ridge - part.eave) * level(part.form, across, along, a1 - a0, part.peak, part.drop, part.run)
    if inside:
        z = np.where((U >= u0 - 0.02) & (U <= u1 + 0.02) & (V >= v0 - 0.02) & (V <= v1 + 0.02), z, -np.inf)
    return z


def surface(parts, U, V):
    return np.max([heights(p, U, V) for p in parts], axis=0)


def _cuts(shape, b):
    """Lines worth trying: through the corners of the outline, and every half metre between."""
    rings = [np.asarray(r.coords) for r in (shape.exterior, *shape.interiors)]
    points = np.concatenate(rings)
    out = []
    for k in (0, 1):
        lo, hi = b[k], b[k + 2]
        if hi - lo < 2 * NARROWEST + 0.2:
            continue
        corners = sorted({round(float(v), 2) for v in points[:, k] if lo + NARROWEST <= v <= hi - NARROWEST})
        kept = []
        for v in corners:
            if not kept or v - kept[-1] > 0.25:
                kept.append(v)
        out += [(k, v, 0.0) for v in kept]
        step = 0.5 if hi - lo < 30 else 1.0 if hi - lo < 60 else 2.0
        out += [(k, float(v), 0.012) for v in np.arange(lo + NARROWEST, hi - NARROWEST + 0.05, step) if all(abs(v - c) > 0.3 for c in kept)]
    return out


def _biggest(shape):
    return max(shape.geoms, key=lambda p: p.area) if shape.geom_type != "Polygon" else shape


def fit(polygon, x, y, h, least_cells=12, most=MOST_PARTS):
    """Fit the outline (metres) to heights h at points x, y inside it."""
    angle = round(main_angle(polygon), 1)
    turned = rotate(polygon, -angle, origin=(0, 0))
    a = math.radians(angle)
    U, V = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)
    if len(h) < least_cells:
        return None
    b = turned.bounds
    score, part = _refine(U, V, h, one(U, V, h, b))
    around = _around(polygon, x, y, h, b) if polygon.area < 0.9 * (b[2] - b[0]) * (b[3] - b[1]) else None
    leaves = [(score, part, np.arange(len(h)), turned)]
    total = len(h)
    tried = {}
    while len(leaves) < most:
        best = None
        for i, (s, p, idx, shape) in enumerate(leaves):
            if i in tried or s < GOOD or shape.area < 12:
                continue
            u, v, z = U[idx], V[idx], h[idx]
            found = None
            for k, at, extra in _cuts(shape, shape.bounds):
                side = (u if k == 0 else v) < at
                if min(side.sum(), (~side).sum()) < least_cells:
                    continue
                q0 = list(shape.bounds)
                q1 = list(shape.bounds)
                q0[k + 2] = q1[k] = at
                halves = [_biggest(shape.intersection(box(*q))) for q in (q0, q1)]
                if min(g.area for g in halves) < 4.5:
                    continue
                s0, p0 = one(u[side], v[side], z[side], halves[0].bounds, True)
                if p0 is None or s0 * side.mean() > s:
                    continue
                s1, p1 = one(u[~side], v[~side], z[~side], halves[1].bounds, True)
                if p1 is None:
                    continue
                joint = s0 * side.mean() + s1 * (1 - side.mean()) + extra
                if found is None or joint < found[0]:
                    found = joint, (s0, p0, idx[side], halves[0]), (s1, p1, idx[~side], halves[1])
            if found:
                whole = [one(U[g[2]], V[g[2]], h[g[2]], g[3].bounds) for g in found[1:]]
                if any(w[1] is None for w in whole):
                    found = None
                else:
                    joint = sum(w[0] * len(g[2]) for w, g in zip(whole, found[1:])) / len(idx)
                    found = joint, *((*w, g[2], g[3]) for w, g in zip(whole, found[1:]))
            tried[i] = found
        for i, found in tried.items():
            if found is None:
                continue
            share = len(leaves[i][2]) / total
            gain = (leaves[i][0] - found[0]) * share
            relative = (leaves[i][0] - found[0]) / leaves[i][0]
            if gain > PART_COST * (0.5 + 0.5 * share) and relative > 0.22 and (best is None or gain > best[0]):
                best = gain, i, found
        if best is None:
            break
        _, i, (_, first, second) = best
        leaves[i] = first
        leaves.append(second)
        tried.pop(i, None)
        tried = {k: v for k, v in tried.items() if k != len(leaves) - 1}
    leaves = [(*_refine(U[i], V[i], h[i], (s, p)), i, g) for s, p, i, g in leaves]
    parts = [p for _, p, _, _ in _merged(leaves, U, V, h)]
    parts = _join(parts, U, V, h)
    d = np.abs(h - surface_filled(parts, U, V))
    if around and around[0] < np.minimum(d, CAP).mean() + PART_COST * (len(parts) - 1):
        parts, d = [around[1]], around[2]
    each = [d]
    if len(parts) > 1:
        top = np.argmax([heights(p, U, V) for p in parts], axis=0)
        each = [d[top == k] for k in range(len(parts)) if (top == k).sum() >= 8] or each
    return Fit(parts, float(np.minimum(d, CAP).mean()), float((d < NEAR).mean()), total, angle, max(float(np.minimum(v, CAP).mean()) for v in each))


def _around(polygon, x, y, h, b):
    """A roof that falls to every wall of an outline with corners turned in: as high as the nearest eave is far, up to a flat top."""
    away = distance(polygon.boundary, points(x, y))
    most = float(away.max())
    runs = sorted({r for r in (2.5, 3, 3.5, 4, 4.5, 5, 6, 7) if r < most} | {round(most, 1)})
    e, r, error = _solve(np.minimum(1, away[None] / np.array(runs)[:, None]), h)
    k = int(np.argmin(error))
    if r[k] < 0.8 or r[k] > 1.2 * runs[k] or e[k] < 1.5:
        return None
    part = Part("around", 0, b, float(e[k]), float(e[k] + r[k]), 0, 0, runs[k])
    return error[k] + FORM_COST["half-hipped"], part, np.abs(h - e[k] - r[k] * np.minimum(1, away / runs[k]))


def surface_filled(parts, U, V, outline=None):
    """The roof at points; between the rectangles of the parts the nearest part goes on."""
    if parts[0].form == "around":                            # `outline`: the footprint turned to the frame of U, V
        p = parts[0]
        return p.eave + (p.ridge - p.eave) * np.minimum(1, distance(outline.boundary, points(U, V)) / p.run)
    z = surface(parts, U, V)
    miss = ~np.isfinite(z)
    if miss.any():
        z[miss] = np.max([heights(p, U[miss], V[miss], inside=False) for p in parts], axis=0)
    return z


def _join(parts, U, V, h):
    """Let the ridge of a wing run into the slope of the roof beside it, where the measured heights agree."""
    err = lambda ps: float(np.minimum(np.abs(h - surface_filled(ps, U, V)), CAP).mean())  # noqa: E731
    now = err(parts)
    for i, p in enumerate(list(parts)):
        if p.form in ("flat", "shed"):
            continue
        k = 0 if p.axis == 0 else 1
        for q in parts:
            if q is p or q.form == "flat" or q.ridge < p.ridge - 0.35 or q.form != "shed" and q.axis == p.axis:
                continue
            for side in (k, k + 2):
                touch = q.box[k + 2] if side == k else q.box[k]
                if abs(touch - p.box[side]) > 0.3:
                    continue
                lo, hi = max(p.box[1 - k], q.box[1 - k]), min(p.box[3 - k], q.box[3 - k])
                if hi - lo < 0.6 * (p.box[3 - k] - p.box[1 - k]):
                    continue
                middle = (q.box[k] + q.box[k + 2]) / 2 + (q.peak * (q.box[k + 2] - q.box[k]) / 2 if q.form != "shed" else 0)
                reach = middle if q.form != "shed" else (q.box[k] if side == k else q.box[k + 2])
                b = list(p.box)
                b[side] = reach
                trial = [t if j != i else p._replace(box=tuple(b)) for j, t in enumerate(parts)]
                e = err(trial)
                if e < now + 0.012:
                    parts, now = trial, min(e, now) if e < now else e
                    p = parts[i]
    return parts
