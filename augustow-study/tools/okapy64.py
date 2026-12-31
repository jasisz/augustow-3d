"""Round 64: the eaves of the street and of the yard each at their own height.

Rounds 60-62 gave a house one height of the eaves, the mean of both sides, and put the ridge in the middle. The surface model of 13 May 2025 shows
many roofs with the ridge nearer one side: both slopes are equally steep, so the eaves on the nearer side lie higher. TABLE holds what was fitted
over the whole outline of each house, each looked at on Street View before: the kind of the roof, the depth of the ridge in the plot, the slope,
the height of the ridge, and for hipped roofs how far the ridge reaches from which middle.

The recipe needs nothing new for it: the roof is drawn over a rectangle that is even about the ridge and is cut at the walls (`on_walls`).
"""
from copy import deepcopy

import przymiar
import wysokosci

TABLE = {   # way: kind, depth of the ridge, slope, height of the ridge, (reach of the ridge, its middle) for a hipped roof, details of `lean`
    "1085184675": ("gable", 7.6, 0.26, 10.92, None, {}),
    "1085184763": ("gable", 4.0, 1.01, 7.35, None, {}),
    "217424465": ("hip", 9.9, 0.91, 17.7, (11.3, 20.3), {}),
    "237779654": ("gable", 6.35, 0.91, 8.58, None, {}),
    "241440047": ("gable", 6.1, 0.36, 10.72, None, {}),
    "244266864": ("gable", 4.6, 0.91, 6.94, None, {}),
    "244854877": ("hip", 5.1, 0.4, 10.92, (-0.5, 3.2), {}),
    "244854918": ("gable", 3.25, 0.86, 6.88, None, {}),
    "244870155": ("gable", 7.15, 0.46, 11.38, None, {}),
    "244878099": ("gable", 4.1, 0.81, 5.99, None, {}),
    "244949313": ("gable", 5.0, 0.91, 8.59, None, {}),
    "245484520": ("gable", 5.15, 0.26, 9.55, None, {}),
    "245484523": ("gable", 4.9, 0.26, 9.45, None, {}),
    "245867436": ("gable", 8.25, 0.51, 9.99, None, {}),
    "245867440": ("gable", 6.1, 0.61, 9.99, None, {}),
    "245868353": ("gable", 5.5, 0.76, 12.5, None, {}),
    "245870353": ("gable", 6.35, 0.46, 11.25, None, {}),
    "245877676": ("hip", 5.32, 0.64, 10.69, (3.0, 4.95), {}),
    "245882915": ("gable", 4.0, 0.66, 7.27, None, {}),
    "245895275": ("gable", 5.3, 0.31, 9.46, None, {}),
    "245946322": ("gable", 3.5, 0.86, 6.94, None, {}),
    "245948026": ("gable", 5.0, 0.56, 11.24, None, {}),
    "246795848": ("hip", 4.67, 0.4, 9.36, (0.9, 4.5), {}),
    "246795852": ("hip", 4.4, 0.48, 9.9, (0.9, 5.8), {}),
    "246795854": ("hip", 3.07, 0.48, 9.59, (0.9, 4.25), {}),
    "246795855": ("hip", 5.45, 0.4, 9.77, (0.9, 4.75), {}),
    "247011728": ("hip", 4.25, 0.32, 8.73, (-0.5, 4.25), {}),
    "247013784": ("gable", 6.1, 0.46, 10.61, None, {}),
    "247013795": ("gable", 4.3, 0.46, 10.04, None, {}),
    "247014220": ("gable", 4.35, 0.96, 8.32, None, {}),
    "247016043": ("hip", 5.23, 0.48, 9.94, (0.2, 4.75), {}),
    "247016054": ("gable", 5.1, 0.81, 7.33, None, {}),
    "247017171": ("gable", 7.65, 0.41, 10.34, None, {}),
    "247017178": ("hip", 5.17, 0.4, 11.26, (0.2, 3.45), {}),
    "247017179": ("gable", 4.95, 0.41, 9.13, None, {}),
    "247017959": ("hip", 3.95, 0.32, 8.99, (0.9, 4.25), {}),
    "247017969": ("gable", 4.7, 0.91, 7.26, None, {}),
    "247029923": ("gable", 3.45, 0.66, 6.51, None, {}),
    "247029927": ("gable", 6.35, 0.76, 10.37, None, {}),
    "247030793": ("gable", 5.0, 0.66, 8.94, None, {}),
    "247030799": ("hip", 5.2, 0.48, 11.84, (0.9, 7.3), {}),
    "247397617": ("gable", 4.1, 1.01, 7.86, None, {}),
    "247397624": ("gable", 3.35, 1.01, 7.68, None, {}),
    "247401269": ("gable", 5.45, 0.71, 12.65, None, {}),
    "247403629": ("gable", 5.1, 0.76, 8.25, None, {}),
    "247403636": ("gable", 4.2, 0.51, 9.96, None, {}),
    "247404171": ("gable", 4.15, 1.01, 8.32, None, {}),
    "247405248": ("gable", 6.4, 1.06, 8.57, None, {}),
    "247410239": ("gable", 6.8, 0.96, 8.8, None, {}),
    "248212761": ("gable", 6.4, 0.41, 10.6, None, {}),
    "248212767": ("gable", 5.85, 0.41, 10.78, None, {"whole": True}),
    "250080262": ("gable", 4.0, 0.71, 12.08, None, {}),
    "250081588": ("gable", 5.45, 0.46, 11.79, None, {}),
    "250081593": ("gable", 5.2, 0.46, 11.72, None, {}),
    "250081599": ("gable", 6.45, 0.56, 12.44, None, {"windows": False}),
    "250086542": ("gable", 7.7, 0.46, 10.96, None, {}),
    "250091712": ("gable", 5.9, 0.61, 9.0, None, {}),
    "250098889": ("hip", 4.77, 0.4, 9.59, (-0.5, 4.25), {}),
    "250098899": ("gable", 2.5, 0.91, 5.72, None, {}),
    "250098903": ("gable", 3.6, 0.96, 8.18, None, {"yard": [8.3, 3.4]}),
    "250098907": ("gable", 6.2, 0.56, 10.45, None, {}),
    "250098909": ("gable", 3.55, 1.01, 7.75, None, {}),
    "250098910": ("gable", 5.5, 0.76, 9.36, None, {"start": -1.4}),
    "250100614": ("gable", 6.25, 0.76, 12.42, None, {}),
    "250101334": ("gable", 4.9, 0.96, 7.37, None, {"start": 0.6}),
    "250101344": ("gable", 4.15, 0.56, 9.46, None, {}),
    "250101921": ("gable", 3.9, 0.41, 11.08, None, {}),
    "250105358": ("gable", 3.75, 0.91, 7.13, None, {}),
    "250105361": ("gable", 5.45, 0.71, 8.11, None, {}),
    "250105371": ("gable", 5.5, 0.41, 9.09, None, {}),
    "250115308": ("gable", 6.05, 0.81, 8.84, None, {}),
    "439567060": ("hip", 4.55, 0.4, 9.6, (0.9, 5.05), {}),
    "439567165": ("hip", 5.78, 0.48, 10.28, (0.2, 4.5), {}),
    "439595226": ("gable", 3.55, 0.41, 5.32, None, {}),
    "439610066": ("gable", 2.95, 0.86, 6.05, None, {}),
    "439610483": ("gable", 6.1, 0.96, 9.33, None, {}),
    "440039907": ("hip", 5.32, 0.56, 9.62, (0.9, 4.5), {}),
    "440042762": ("gable", 3.35, 1.01, 7.03, None, {}),
    "440049661": ("gable", 5.0, 0.81, 8.38, None, {}),
    "440050114": ("gable", 4.4, 0.41, 10.22, None, {}),
    "440236227": ("hip", 5.6, 0.4, 11.37, (0.2, 5.8), {}),
    "440237034": ("hip", 4.38, 0.4, 10.88, (0.2, 4.5), {}),
    "440237480": ("hip", 3.9, 0.64, 10.2, (0.9, 4.5), {}),
    "440237517": ("gable", 5.55, 0.86, 8.51, None, {}),
    "440236432": ("gable", 5.3, 0.91, 8.95, None, {}),
    "246799382": ("gable", 4.9, 0.41, 10.56, None, {}),
    "377719034": ("hip", 4.9, 0.4, 9.96, (0.2, 4.75), {}),
    "440236212": ("hip", 5.9, 0.4, 11.47, (0.2, 6.05), {}),
    "246799383": ("gable", 3.5, 0.96, 8.87, None, {}),
    "440237060": ("gable", 3.65, 0.46, 5.74, None, {}),
    "440042653": ("gable", 5.2, 0.81, 8.04, None, {"cornice": False}),
    "252115471": ("gable", 6.3, 0.61, 9.8, None, {}),
    "440522110": ("hip", 5.65, 0.56, 10.98, (-0.5, 4.7), {}),
    "237779532": ("gable", 5.3, 0.41, 5.98, None, {}),
    "440237031": ("gable", 6.2, 0.46, 5.11, None, {}),
    "252113645": ("gable", 7.1, 0.36, 9.29, None, {}),
    "237779749": ("gable", 5.3, 0.36, 11.3, None, {}),
    "439567168": ("gable", 7.45, 0.41, 9.34, None, {}),
    "237779518": ("hip", 5.58, 0.4, 10.46, (0.9, 4.5), {}),
    "243388924": ("gable", 4.75, 0.71, 11.53, None, {}),
    "246282073": ("hip", 4.5, 0.4, 11.23, (0.2, 4.0), {}),
    "1106005646": ("gable", 6.7, 0.76, 9.51, None, {}),
    "247159924": ("gable", 5.1, 0.81, 10.13, None, {}),
    "440236911": ("gable", 4.1, 0.81, 6.65, None, {}),
    "245774408": ("gable", 6.35, 0.41, 10.42, None, {}),
    "246278258": ("gable", 5.95, 0.66, 10.1, None, {}),
    "237779765": ("hip", 5.43, 0.48, 10.97, (0.9, 4.5), {}),
}


def _group(blocks):
    """Boxes that touch belong together: a dormer moves as a whole."""
    left, out = list(range(len(blocks))), []
    near = lambda a, b: all(a["rect_m"][n] <= b["rect_m"][n + 1] + .12 and b["rect_m"][n] <= a["rect_m"][n + 1] + .12 for n in (0, 2)) and a["from_m"] <= b["to_m"] + .15 and b["from_m"] <= a["to_m"] + .15  # noqa: E731
    while left:
        group, grown = [left.pop(0)], True
        while grown:
            more = [n for n in left if any(near(blocks[n], blocks[m]) for m in group)]
            grown = bool(more)
            group += more
            left = [n for n in left if n not in more]
        out.append([blocks[n] for n in group])
    return out


def _lift(b, dy):
    b["from_m"], b["to_m"] = round(b["from_m"] + dy, 3), round(b["to_m"] + dy, 3)
    if b.get("outline_m"):
        b["outline_m"] = [[x, round(y + dy, 3)] for x, y in b["outline_m"]]
    if b.get("shape") == "loft" and b.get("axis") in ("t", "d"):
        b["ends_m"] = [[a, c, round(e + dy, 3), round(f + dy, 3)] for a, c, e, f in b["ends_m"]]


def _windows_up_to(rows, top):
    """Rows of windows of the sides nobody sees that would stand over the lower eaves come down a little or go."""
    kept = []
    for row in rows:
        over = row["sill_m"] + row["height_m"] - (top - .12)
        if over <= 0:
            kept.append(row)
        elif over < .7 and row["sill_m"] - over > .7:
            kept.append({**row, "sill_m": round(row["sill_m"] - over, 3)})
    return kept


def _balconies(before, moved, wall):
    """What stands on a slab in front of the wall goes up or down with it, and the pillars under it reach it again."""
    for slab, now in zip(before, moved):
        t0, t1, d0, d1 = slab["rect_m"]
        if slab.get("shape") or not (d0 < wall - .5 and wall - .3 < d1 < wall + .5 and t1 - t0 > .8 and slab["to_m"] - slab["from_m"] < .4 and slab["from_m"] > 1.5):
            continue
        dy = now["to_m"] - slab["to_m"]
        for n, b in enumerate(before):
            t, d = (b["rect_m"][0] + b["rect_m"][1]) / 2, (b["rect_m"][2] + b["rect_m"][3]) / 2
            if b is slab or not (t0 - .2 < t < t1 + .2 and d0 - .2 < d < wall - .15):
                continue
            if slab["to_m"] - .1 < b["from_m"] < slab["to_m"] + 1.3 and b["to_m"] < slab["to_m"] + 1.45:       # railing, flowers
                moved[n].update(deepcopy(b))
                _lift(moved[n], dy)
            elif abs(b["from_m"] - slab["to_m"]) < .1:                                                      # a post up to a roof of its own
                moved[n]["from_m"] = round(b["from_m"] + dy, 3)
            elif abs(b["to_m"] - slab["from_m"]) < .12 and b["from_m"] < slab["from_m"] - 1 and not b.get("shape"):
                moved[n]["to_m"] = now["from_m"]


def lean(model, kind, c, slope, ridge, hip=None, still=False, whole=False, start=0, yard=None, windows=True, cornice=True, size=None):
    """Draw the main roof with its ridge at depth `c`. size: width and depth of the house in its street frame; still: what stands on the
    roof was at its right height already; whole: the roof covers its whole rectangle, corners cut out of the plan too; start: how much
    further into the plot the front wall stands than drawn; yard: (depth, height) of a low addition behind;
    windows: False when the windows of the street belong to a part of the front that keeps its height;
    cornice: False when a part of the wall stands before the roof, where the band would come out over the tiles."""
    town = model["recipe"] == "town_house"
    p = model["params"] = deepcopy(model["params"])
    roofs = p["roof"]["parts"] if town else p["roofs"]
    part = roofs[0]
    body = None
    if not town:
        r = part["rect_m"]
        over = lambda q: max(0, min(q[1], r[1]) - max(q[0], r[0])) * max(0, min(q[3], r[3]) - max(q[2], r[2]))  # noqa: E731
        body = max(p["bodies"], key=lambda b: over(b["rect_m"]))
    t0, t1, d0, d1 = part.get("rect_m") or [0, size[0], 0, size[1]]
    if body:
        t0, t1, d0, d1 = body["rect_m"]
    elif size:
        t0, t1, d0, d1 = max(t0, 0), min(t1, size[0]), max(d0, 0), min(d1, size[1])
    if start:
        for r in p.get("outline_m") or []:                              # no strip of ground left under a roof of its own before the wall
            if r[2] == d0:
                r[2] = round(d0 + start, 3)
        body["rect_m"][2] = d0 = round(d0 + start, 3)
        for b in p.get("blocks") or []:
            if b["rect_m"][3] < c - 1 and b["rect_m"][2] > d0 - start - 3.2:
                b["rect_m"][2:] = [round(v + start, 3) for v in b["rect_m"][2:]]
                if b.get("shape") == "loft" and b.get("axis") == "t":
                    b["ends_m"] = [[a + start, u + start, lo, hi] for a, u, lo, hi in b["ends_m"]]
    if yard:
        d1 = yard[0]
        p.setdefault("annexes", []).append(dict(rect_m=[t0, t1, d1, size[1] + .5], height_m=yard[1], top=p["colors"]["roof"]))
    e0, r0 = part.get("eave_m", p.get("eave_m")), part["ridge_m"]
    was_par, old = part.get("ridge", "parallel") == "parallel", part.get("rect_m") or [t0, t1, d0, d1]
    front, back = (round(ridge - slope * abs(x - c), 2) for x in (d0, d1))
    inside = lambda r: t0 - .6 <= (r[0] + r[1]) / 2 <= t1 + .6 and d0 - .6 <= (r[2] + r[3]) / 2 <= d1 + .6 and r[1] - r[0] < t1 - t0 + 2  # noqa: E731
    to_front, to_back = wysokosci.levels(p, e0, r0, front, ridge), wysokosci.levels(p, e0, r0, back, ridge)

    def roof_before(t, d):
        a, lo, hi = (d, old[2], old[3]) if was_par else (t, old[0], old[1])
        return r0 - (r0 - e0) * min(1, abs(a - (lo + hi) / 2) / ((hi - lo) / 2))
    blocks = p.pop("blocks", None) or []
    if body:
        others = [b for b in p["bodies"] if b is not body]
        # the thin plate that closed the gap under even eaves would stick out under the lower ones
        blocks = [b for b in blocks if b.get("shape") or b["to_m"] - b["from_m"] > .35 or b["to_m"] < e0 - .5 or any(abs(x - y) > .05 for x, y in zip(b["rect_m"], (t0, t1, d0 - start, d1)))]
        # and the one under a second roof stays under it
        blocks = [b for b in blocks if b.get("shape") or b["to_m"] - b["from_m"] > .35 or not any(all(abs(x - y) < .05 for x, y in zip(b["rect_m"], q.get("rect_m") or [99] * 4)) for q in roofs[1:])]
    ours = [b for b in blocks if inside(b["rect_m"]) and b.get("shape") not in przymiar.PLANTS]
    for b in [b for b in ours if b.get("shape") == "loft"]:             # one roof over a balcony is drawn in slices: it stays or goes as a whole
        if any(o.get("shape") == "loft" and not any(o is q for q in ours) and o["rect_m"][:2] == b["rect_m"][:2] and abs(o["rect_m"][3] - b["rect_m"][2]) < .01 for o in blocks):
            ours = [q for q in ours if q is not b]
    before = deepcopy(blocks)
    on_roof = [b for b in ours if b["to_m"] > e0 + .2 and (b["rect_m"][2] > d0 + .3 and b["rect_m"][3] < d1 - .3 and b["rect_m"][0] > t0 + .3 and b["rect_m"][1] < t1 - .3 or b.get("shape") == "loft" or b["from_m"] > e0 - .15 and (b["rect_m"][2] + b["rect_m"][3]) / 2 < d0 + .3)]
    for group in _group([] if still else on_roof):
        d, u = min(b["rect_m"][2] for b in group), max(b["rect_m"][3] for b in group)
        t = sum((b["rect_m"][0] + b["rect_m"][1]) / 2 for b in group) / len(group)
        if d < d0 + .6:
            dy = front - e0
        else:
            a = d if (d + u) / 2 < c else u
            dy = ridge - slope * abs(a - c) - roof_before(t, a)
        for b in group:
            _lift(b, dy)
    moved = []
    for b in blocks:
        if b in ours and not any(b is q for q in on_roof):
            middle = (b["rect_m"][2] + b["rect_m"][3]) / 2
            b = przymiar.move(b, to_front if middle < c else to_back, lambda r: True)
        moved.append(b)
    _balconies(before, moved, d0)
    quiet, facades = p.get("quiet_sides"), p.get("facades") or {}
    rest = {k: p.pop(k) for k in ("bodies", "outline_m", "stacks", "paint", "lettering", "posts", "quiet_sides", "facades", "annexes", "roof", "roofs", "caps") if k in p}
    kept = deepcopy(p.get("storeys"))
    p = przymiar.move(p, to_front, lambda r: True)
    if not windows:
        p["storeys"] = kept
    for item in (rest.get("paint") or []) + (rest.get("stacks") or []) + (rest.get("lettering") or []):
        f = to_back if item["side"] == "back" or item["side"] != "front" and back < front else to_front
        for key in ("low_m", "high_m", "base_m"):
            if key in item:
                item[key] = f(item[key])
        if "sill_m" in item:
            item["sill_m"] = f(item["sill_m"])
        if "sills_m" in item:
            item["sills_m"] = [round(f(y + item.get("height_m", 0) / 2) - item.get("height_m", 0) / 2, 3) for y in item["sills_m"]]
    p.update(rest)
    model["params"] = p
    low = min(front, back)
    if quiet:
        quiet["levels"] = _windows_up_to(przymiar.move(quiet.get("levels") or [], to_back if back < front else to_front, lambda r: True), low)
    for side, facade in facades.items():
        facades[side] = przymiar.move(facade, to_back if side == "back" else to_front, lambda r: True)
    for dormer in (p.get("roof") or {}).get("dormers") or []:
        half = max(c - d0, d1 - c)
        dormer["up"] = round(max(.02, min(.8, (dormer.get("up", .12) * (old[3] - old[2]) / 2 + (half - (c - d0) if dormer.get("side", "front") == "front" else half - (d1 - c))) / half)), 3)
    if kind == "hip":
        reach, middle = hip
        half = max(c - d0, d1 - c, middle - reach - t0, t1 - middle - reach)
        rect = [middle - reach - half, middle + reach + half, c - half, c + half]
        part.pop("gable_windows", None)
        part.pop("hip_from", None)
        part["kind"] = "hip"
        low = min(low, round(ridge - slope * max(middle - reach - t0, t1 - middle - reach), 2))
        if quiet:
            quiet["levels"] = _windows_up_to(quiet["levels"], low)
    else:
        half = max(c - d0, d1 - c)
        rect = [old[0] if town and part.get("rect_m") else t0, old[1] if town and part.get("rect_m") else t1, c - half, c + half]
        part["kind"] = "half_hip" if part.get("kind") == "half_hip" else "gable"
        if part.get("gable_windows"):
            if was_par:
                part["gable_windows"] = przymiar.move(part["gable_windows"], przymiar.scale(e0, r0, max(front, back), ridge), lambda r: True)
            else:
                part.pop("gable_windows")
    part.update(ridge="parallel", rect_m=[round(v, 3) for v in rect], eave_m=round(ridge - slope * half, 3), ridge_m=ridge, on_walls=[[t0, t1, d0, d1]] if whole else part.get("on_walls") or True)
    if town:
        p["eave_m"] = low
        keep, cornice = cornice, p.get("cornice") or {}
        if front - low > .12 and cornice.get("height_m", .4) > 0:   # the band under the eaves of the street alone: at the height of the lower ones it would cross the wall
            band, under = cornice.get("height_m", .4), .13 * slope + .04 * (1 + slope * slope) ** .5
            moved.append(dict(rect_m=[round(t0 + .02, 3), round(t1 - .02, 3), round(d0 - .13, 3), round(d0 + .02, 3)], from_m=round(front - under - band, 3), to_m=round(front - under, 3), color=p["colors"]["trim"], top=p["colors"]["trim"]))
            p["cornice"] = dict(height_m=0, dentils=False)
        if not keep:
            p["cornice"] = dict(height_m=0, dentils=False)
    else:
        body.update(height_m=low, coping=False)                         # its strip of sheet would cross the higher wall, or come through the tiles
        part.update(plan_m=[[t0, d0], [t1, d0], [t1, d1], [t0, d1]], from_m=low)
        if "color" in body and body["color"] != p["colors"].get("wall"):
            part.setdefault("gable", body["color"])
        if others and any(b["height_m"] > low + .05 for b in others):
            model["_check"] = "an annexe higher than the lower eaves"
    if p.get("chimneys"):
        for ch in p["chimneys"]:
            if "top_m" in ch:
                ch["top_m"] = round(ch["top_m"], 3)
    if moved:
        p["blocks"] = moved
    return front, back


def size(model, plans, frame):
    """Width and depth of the house in its street frame."""
    from shapely.geometry import Polygon
    ring = plans[model["target"].rsplit("-", 1)[-1]]
    f = frame(Polygon(ring), model)
    return max((x - f.o[0]) * f.t[0] + (y - f.o[1]) * f.t[1] for x, y in ring), max((x - f.o[0]) * f.n[0] + (y - f.o[1]) * f.n[1] for x, y in ring)


def apply(models, sizes, table=None):
    done = 0
    for model in models:
        way = model["target"].rsplit("-", 1)[-1]
        row = (TABLE if table is None else table).get(way)
        if not row:
            continue
        front, back = lean(model, *row[:5], size=sizes(model), **row[5])
        model["evidence"] = f"{model['evidence']} The eaves were set for each side on its own by the surface model of 2025 after a look at Street View (round 64): {front:.1f} m to the street, {back:.1f} m to the yard, the ridge {row[1]:.1f} m into the plot."
        done += 1
    return done
