"""Blocks and large buildings against the surface model: heights, storeys and roofs of the `estate_block` models, round 61.

The large buildings were drawn from Street View with heights read by eye from the surface model. Here each one that stood wrong takes its measured
height. A wall that grows or shrinks moves its rows of windows whole: a window keeps its size and only the bands between the rows change.

HOUSES: way -> list of steps, done in order:
  ("rise", rect or None, [[old, new], ...])  heights of everything standing over the rect (None: all) go through these points; above the last one a plain shift
                                             A first point [0, x] lifts the whole part with its plinth, where the ground beside it lies higher or lower than at the middle
  ("cut", rect, top)                         everything over the rect ends at `top`: a storey that is not there goes with its windows
  ("gone", rect, low, high)                  loose boxes whose middle lies inside are taken away
  ("set", key, value)                        a parameter put in anew: bodies, roofs, outline_m ...
  ("body", n, {...}), ("roof", n, {...})     changes to one body or one roof
  ("add", key, [...])                        more bodies, roofs, stacks or blocks
  ("drop", key, [n, ...])                    the numbered ones are taken away

ROOFS: way -> arguments of roof(): town houses of the main streets whose roof was drawn anew by hand after Street View and the surface model.
"""
from copy import deepcopy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import przymiar  # noqa: E402
import wysokosci  # noqa: E402

W = 1000
HOUSES = {   # way: steps
    "217424490": [("rise", None, [[2.45, 2.45], [3.6, 3.6], [12.9, 13.5]])],   # ul. Mickiewicza 4A
    "217424497": [("rise", None, [[1, 0.95], [16.4, 15.9]])],   # Śródmieście 3
    "217424452": [("rise", None, [[1, 0.95], [15.9, 15.35]])],   # ul. Obrońców Westerplatte 7
    "217424468": [("rise", None, [[1, 0.95], [16.1, 15.6]])],   # ul. Obrońców Westerplatte 1a
    "217424457": [("rise", None, [[1, 0.95], [17.4, 16.55]]),
                 ("add", "bodies", [{"rect_m": [6.6, 8.9, 5, 14.5], "height_m": 18.6, "color": "#c8b98a"}])],   # ul. Partyzantów 42
    "228291562": [("rise", None, [[1, 1], [14, 14.65]])],   # ul. Rajgrodzka 1
    "244878103": [("rise", None, [[1, 0.95], [14, 13.45]])],   # ul. Kościelna 7
    "217424493": [("rise", [29.9, W, -W, W], [[1, 0.4], [15.3, 14.35]])],   # ul. Osiedlowa 4
    "245275336": [("cut", [-W, W, -W, 18.2], 12.6),
                 ("rise", [-W, W, -W, 18.2], [[1, 0.4], [12.6, 11.55]])],   # ul. Osiedlowa 5
    "217424514": [("rise", None, [[1, 0.97], [15, 14.9], [16.7, 16.3]])],   # Śródmieście 10
    "256564962": [("rise", [43, 83.2, -1, 13.1], [[0, 3.39], [7.4, 10.6]]),
                 ("rise", [62, 77.2, 13.15, 18.85], [[0, 3.33], [4.5, 7.65]]),
                 ("rise", [62, 66.95, 18.9, 42.95], [[0, 2.76], [5, 7.6]]),
                 ("rise", [67.05, 83, 18.9, 42.95], [[0, 2.77], [9.2, 11.45]]),
                 ("rise", [57.4, 77, 43.05, 52.35], [[0, 1.97], [6.2, 7.6]]),
                 ("rise", [62.6, 77, 52.45, 65.15], [[0, 1.03], [7.2, 7.7]]),
                 ("rise", [61.3, 72.6, 76, 83.75], [[0, 1.78], [3.8, 5.1]]),
                 ("rise", [58, 89.1, 83.85, 110.1], [[0, 1.73], [7.4, 8.4]]),
                 ("rise", [7.1, 62.75, 58.1, 74.5], [[3.8, 3.5], [15.2, 14.85]])],   # al. Wyszyńskiego 3
    "244917846": [("rise", [24.35, 85, 56.2, 74], [[0, -0.7], [12.9, 12.1]]),
                 ("rise", [-1, 24.3, 56.2, 74], [[0, -0.3], [12.7, 12.05]]),
                 ("rise", [8, 24.35, 8.05, 35.95], [[0, -0.75], [8.1, 7], [10.5, 9.2]]),
                 ("rise", [8, 24.35, 36.05, 44.2], [[0, -0.26], [7.4, 6.9]]),
                 ("rise", [24.4, 33, 8.05, 56.1], [[0, -0.5], [4.2, 3.57]]),
                 ("rise", [8, 33, -1, 8], [[0, -1.2], [3.6, 2.4]])],   # Śródmieście 31
    "228291561": [("rise", [69.25, 84.5, 4.8, 20.8], [[0, 0.9], [9.3, 10.15]]),
                 ("rise", [59.5, 74.2, 21.5, 42.2], [[0, 0.6], [5.4, 6.2]]),
                 ("body", 5, {"height_m": 13.5}),
                 ("body", 3, {"height_m": 10.2}),
                 ("body", 6, {"height_m": 10.4}),
                 ("body", 9, {"height_m": 7.1}),
                 ("body", 2, {"height_m": 13}),
                 ("body", 13, {"height_m": 7.1})],   # ul. Mickiewicza 1
    "244224116": [("rise", [2, 53, 2.7, 25.9], [[8.3, 10.7], [9.6, 12], [13.4, 14], [14, 14.3]]),
                 ("body", 1, {"height_m": 10.5})],   # ul. Sucharskiego 15
    "250102563": [("rise", [7.8, 18.8, 16, 36.4], [[0, -0.37], [7.2, 6.15], [10.4, 9.2]]),
                 ("rise", [-0.2, 7.7, 12.5, 23.3], [[0, -0.46], [7.8, 7.3], [10.5, 9.65]])],   # ul. Żabia 7 (w tylnym skrzydle dawna synagoga Jatke Klojz)
    "439564821": [("rise", [-1, 32.95, -1, 17], [[14.75, 14.95], [15.9, 16.3], [18.2, 18.6]]),
                 ("rise", [33.05, 42.15, -1, 16.9], [[0, 1.1], [13.1, 14.05]]),
                 ("rise", [42.25, 51, -1, 16.9], [[0, 1.36], [13.1, 14.05]]),
                 ("rise", [36.4, 51, 17.05, 50.3], [[0, 1.07], [14.75, 15.55], [17.3, 18.4]]),
                 ("rise", [36, 57.2, 50.45, 81.1], [[0, 0.66], [14.75, 14.9], [15.8, 16.3], [17.7, 18.45]])],   # ul. Ruciana 8
    "245790528": [("rise", [27.15, 36.8, -1, 24.2], [[0, 0.4], [10.2, 10.7]]),
                 ("rise", [-0.1, 27.1, 19.7, 30], [[0, -0.4], [10.2, 9.4]])],   # ul. Mickiewicza 13A
    "245790526": [("rise", [-0.1, 11.3, -1, 12.35], [[0, 0.3], [10.2, 11]]),
                 ("rise", [7.7, 22.2, 12.45, 25], [[0, -0.3], [10.2, 9.65]])],   # ul. Mickiewicza 7A
    "246134064": [("rise", [-1, 12.5, -1, 24], [[7.45, 8.3], [13.4, 13.75]]),
                 ("rise", [12.6, 19, 5.9, 17.8], [[7.45, 8.35], [12.9, 13.45]])],   # ul. Sucharskiego 9
    "1487283901": [("rise", None, [[0, 0.3], [3.95, 4.7], [8.1, 8.45]])],   # ul. Rajgrodzka 91
    "247400030": [("rise", [25.9, 41.3, -1, 28.3], [[0, 0.4], [10.6, 11.45]]),
                 ("rise", [-1, 25.8, 21.5, 31.65], [[0, -0.4], [4.3, 5.9]])],   # ul. 29 Listopada 9
    "245842289": [("rise", [-1, 10, 15, 28], [[0, 0.4], [13.3, 13.85], [14.9, 15.15]]),
                 ("rise", [10, 17, 11, 21], [[14.7, 15.12]]),
                 ("rise", [56.1, 70.9, 1.6, 20], [[0, -0.25], [14.8, 14.21]]),
                 ("rise", [71, 86, 3, 24], [[0, -0.7], [14.1, 13.59]])],   # ul. Wojska Polskiego 51
    "245272772": [("rise", [-1, 10.2, 9, 28], [[0, -0.55], [13.3, 12.8], [14.9, 14.25]]),
                 ("rise", [10.2, 16.6, 10, 27], [[0, -0.39], [14.6, 14.11]]),
                 ("rise", [60.5, 63.6, 4.4, 23.2], [[13.8, 12.85]])],   # ul. Wojska Polskiego 47
    "244865335": [("rise", [51.7, 64.3, -1, 38.6], [[0, -1.06], [11, 9.23]])],   # ul. Zdrojowa 1
    "405417892": [("rise", None, [[6.6, 7.14], [8.6, 9.24], [11.9, 12.34]])],   # aleja Wyszyńskiego 3A
    "244869487": [("rise", [0, 13.8, 0, 11.6], [[4.75, 4.47], [7.2, 6.57], [8.9, 7.97]]),
                 ("rise", [0, 6.8, 11.6, 26], [[4.3, 3.66], [7.2, 5.81]])],   # Rynek Zygmunta Augusta 7
    "364437222": [("rise", [5, 30.3, 0, 42.6], [[3.4, 3.93], [12, 12.53]]),
                 ("rise", [0, 5.1, 23.8, 42.6], [[4.1, 5.84]])],   # ul. Przemysłowa 2
    "291358449": [("rise", [20.1, 30.2, -0.1, 31.9], [[11, 10.45]]),
                 ("rise", [-0.1, 20.2, -0.1, 31.9], [[4.6, 3.86]])],   # blok trzypiętrowy, ul. Tytoniowa 6
    "244872034": [("rise", [0, 7.9, 0, 13.1], [[8.2, 9.23], [12.2, 10.93]]),
                 ("rise", [7.9, 13.7, 0, 13.1], [[7.5, 6.97], [11.9, 11.37]])],   # Rynek Zygmunta Augusta 31
    "440237296": [("rise", [6.1, 24.4, 0, 6.4], [[4.2, 3.49]]),
                 ("rise", [0, 6.2, 2.1, 8.4], [[4.2, 3.44]])],   # Rynek Zygmunta Augusta 17a
    "247013804": [("rise", None, [[3.95, 4.06], [6.6, 8.21]])],   # ul. Nowomiejska 35
    "1135268669": [("rise", [0, 24, -1, 30.5], [[12.85, 10.74], [15.7, 14.94]]),
                 ("rise", [0, 19.1, 36.5, 64.4], [[8, 8.01], [12.3, 13.26]])],   # ul. Nadrzeczna 147
    "244865339": [("rise", None, [[14.2, 15.1]])],   # ul. Zdrojowa 3
    "245475204": [("rise", None, [[3.9, 4.73]])],   # ul. Mostowa 19
    "540504600": [("add", "outline_m", [[2.4, 11.5, 17.5, 24.6], [21.6, 40.4, 24.5, 32]]),
                 ("rise", [0, 11.4, -3, 18], [[0, -0.5], [19.4, 18.75]]),
                 ("rise", [11.45, 60, -3, 33], [[15.2, 14.75], [15.6, 15.05], [18.9, 18.85]]),
                 ("body", 4, {"height_m": 14.8})],   # ul. Marii Konopnickiej 11
    "217424491": [("rise", None, [[1, 1], [15.5, 15.3], [16.8, 16.6]]),
                 ("gone", [4.6, 11.6, 14.2, 20.5], 15, 19.5),
                 ("add", "bodies", [{"rect_m": [4.2, 10.2, 9.9, 16.1], "height_m": 18.9, "color": "#d9c08a"}])],   # Śródmieście 5
    "356836858": [("rise", None, [[5, 5.7], [8.4, 10]]),
                 ("add", "roofs", [{"rect_m": [0, 8.9, 1.3, 9.3], "kind": "hip", "ridge": "parallel", "eave_m": 10, "ridge_m": 11.6, "overhang_m": 0.45}])],   # ul. Limanowskiego 26
}

EVERY = (-1e3, 1e3, -1e3, 1e3)


def _over(rect, r):
    return rect[0] <= (r[0] + r[1]) / 2 <= rect[1] and rect[2] <= (r[2] + r[3]) / 2 <= rect[3]


def _span(params):
    """The rectangle of the whole building in its frame."""
    rects = [b["rect_m"] for b in params["bodies"]] + list(params.get("outline_m") or [])
    return [min(r[0] for r in rects), max(r[1] for r in rects), min(r[2] for r in rects), max(r[3] for r in rects)]


def _place(params, side, along, span, start=None, level=0):
    """A thin rectangle where a thing on that side stands: on the first body met from outside (or from `start`) that reaches the level."""
    lengthwise = side in ("front", "back")
    rects = [b["rect_m"] for b in params["bodies"] if b["height_m"] > level + .3]
    hits = [r for r in rects if (r[0] <= along <= r[1] if lengthwise else r[2] <= along <= r[3])] or [span]
    n = {"front": 2, "back": 3, "left": 0, "right": 1}[side]
    inward = 1 if side in ("front", "left") else -1
    if start is not None:
        hits = [r for r in hits if inward * (r[n] - start) > -.3] or hits
    wall = min(inward * r[n] for r in hits) * inward
    return [along, along, wall, wall] if lengthwise else [wall, wall, along, along]


def _stand(params, s, span):
    if "at_m" not in s:
        return None
    if "sill_m" in s or s.get("sills_m"):
        level = s["sill_m"] if "sill_m" in s else min(s["sills_m"])
    else:
        level = min([params["sills_m"][k] for k in s.get("levels", range(len(params.get("sills_m") or []))) if k < len(params["sills_m"])], default=0)
    return _place(params, s["side"], s["at_m"], span, s.get("from_m"), level)


def _rows(params, rect, span):
    """Heights between which a row of windows lies."""
    found = []
    for s in params.get("stacks") or []:
        if s.get("kind", "window") in ("window", "dormer", "balcony") and "at_m" in s and _over(rect, _stand(params, s, span)):
            tall = s.get("height_m", 1.4)
            sills = s.get("sills_m") or ([s["sill_m"]] if "sill_m" in s else [params["sills_m"][k] for k in s.get("levels", range(len(params["sills_m"]))) if k < len(params["sills_m"])])
            found += [(v, v + tall) for v in sills]
    for b in params.get("blocks") or []:
        r, low, high = b["rect_m"], b["from_m"], b["to_m"]
        if not b.get("shape") and .5 <= low and .5 <= high - low <= 2.3 and max(r[1] - r[0], r[3] - r[2]) >= .45 and min(r[1] - r[0], r[3] - r[2]) <= .2 and max(r[1] - r[0], r[3] - r[2]) <= 3 and _over(rect, r):
            found.append((low, high))
    rows = []
    for low, high in sorted(found):
        if rows and low < rows[-1][1] - .05:
            rows[-1][1] = max(rows[-1][1], high)
        else:
            rows.append([low, high])
    return [r for r in rows if r[1] - r[0] < 2.6]


def _through(points, rows):
    """Old height -> new height: straight between the points, but a row of windows moves whole."""
    points = [(-1.5, -1.5) if points[0][0] <= 0 else (0, 0), *[tuple(p) for p in points]]
    start = points[0][0]

    def plain(y):
        if y <= start:
            return y
        for (a, x), (b, z) in zip(points, points[1:]):
            if y <= b:
                return x + (y - a) * (z - x) / (b - a)
        return y + points[-1][1] - points[-1][0]
    marks = [points[0]]
    fixed = {p[0]: p[1] for p in points}
    for low, high in rows:
        if any(low < p < high for p in fixed) or high > points[-1][0]:
            continue
        shift = plain((low + high) / 2) - (low + high) / 2
        marks += [(low, low + shift), (high, high + shift)]
    marks = sorted({**dict(marks), **fixed}.items())
    if any(b[1] - a[1] < .02 * (b[0] - a[0]) for a, b in zip(marks, marks[1:])):
        return lambda y: round(plain(y), 3)

    def f(y):
        if y <= start:
            return y
        for (a, x), (b, z) in zip(marks, marks[1:]):
            if y <= b:
                return round(x + (y - a) * (z - x) / (b - a), 3)
        return round(y + marks[-1][1] - marks[-1][0], 3)
    return f


def rise(params, rect, points):
    if rect:
        split(params, rect)
    span, rect = _span(params), rect or EVERY
    f = _through(points, _rows(params, rect, span))
    places = [_stand(params, s, span) for s in params.get("stacks") or []]
    whole = rect == EVERY
    painted = [_over(rect, _place(params, p["side"], (p["from_m"] + p["to_m"]) / 2, span, p.get("start_m"), p["low_m"])) for p in params.get("paint") or []]
    written = [_over(rect, _place(params, w["side"], w["at_m"], span, w.get("from_m"), w["base_m"])) for w in params.get("lettering") or []]
    for b in params["bodies"]:
        if _over(rect, b["rect_m"]):
            b["height_m"] = f(b["height_m"])
    if whole:
        params["base_m"] = f(params["base_m"])
        for c in params.get("base_cuts") or []:
            c["height_m"] = f(c["height_m"])
    elif abs(f(params["base_m"]) - params["base_m"]) > .15:
        params["base_cuts"] = [*(params.get("base_cuts") or []), dict(rect_m=[max(rect[0], span[0]), min(rect[1], span[1]), max(rect[2], span[2]), min(rect[3], span[3])], height_m=f(params["base_m"]))]
    for r in params.get("roofs") or []:
        if _over(rect, r["rect_m"]):
            r["eave_m"], r["ridge_m"] = f(r["eave_m"]), f(r["ridge_m"])
    for s, place in zip(params.get("stacks") or [], places):
        if place and _over(rect, place):
            if "sills_m" not in s and "sill_m" not in s and s.get("kind", "window") in ("window", "balcony", "stair", "dormer") and params.get("sills_m"):
                s["sills_m"] = [params["sills_m"][k] for k in s.pop("levels", range(len(params["sills_m"]))) if k < len(params["sills_m"])]
            for k in ("sill_m", "low_m", "high_m", "wall_m"):
                if k in s:
                    s[k] = f(s[k])
            if "sills_m" in s:
                s["sills_m"] = [f(v) for v in s["sills_m"]]
    for p, here in zip(params.get("paint") or [], painted):
        if here:
            p["low_m"], p["high_m"] = f(p["low_m"]), f(p["high_m"])
    for w, here in zip(params.get("lettering") or [], written):
        if here:
            w["base_m"] = f(w["base_m"])
    for c in params.get("caps") or []:
        if rect[0] <= c["t_m"] <= rect[1] and rect[2] <= c["d_m"] <= rect[3]:
            c["base_m"] = f(c["base_m"])
    for b in params.get("blocks") or []:
        r = b["rect_m"]
        if not _over(rect, r) or b.get("shape") in ("bush", "cone", "ball", "sphere") or not (span[0] - 3 <= (r[0] + r[1]) / 2 <= span[1] + 3 and span[2] - 3 <= (r[2] + r[3]) / 2 <= span[3] + 3):
            continue
        b["from_m"], b["to_m"] = f(b["from_m"]), f(b["to_m"])
        if "outline_m" in b:
            b["outline_m"] = [[s, f(y)] for s, y in b["outline_m"]]
        if "ends_m" in b and b.get("axis") != "y":
            b["ends_m"] = [[a, c, f(low), f(high)] for a, c, low, high in b["ends_m"]]


def split(params, rect):
    """Bodies, painted fields and long boxes that cross an edge of the rect become two."""
    span = _span(params)
    for k, at in ((0, rect[0]), (0, rect[1]), (2, rect[2]), (2, rect[3])):
        across = 2 - k
        if not span[k] + .05 < at < span[k + 1] - .05:
            continue

        def halves(items, long):
            out = []
            for b in items:
                r = b["rect_m"]
                if b.get("shape") or not r[k] + .05 < at < r[k + 1] - .05 or r[k + 1] - r[k] < long or r[across] > rect[across + 1] or r[across + 1] < rect[across]:
                    out.append(b)
                    continue
                one, two = list(r), list(r)
                one[k + 1] = two[k] = at
                out += [dict(deepcopy(b), rect_m=one), dict(deepcopy(b), rect_m=two)]
            return out
        params["bodies"] = halves(params["bodies"], 0)
        params["blocks"] = halves(params.get("blocks") or [], 2.5)
        paint = []
        for p in params.get("paint") or []:
            if (p["side"] in ("front", "back")) == (k == 0) and p["from_m"] + .05 < at < p["to_m"] - .05 and rect[across] <= _place(params, p["side"], at + .1, span)[across] <= rect[across + 1]:
                paint += [dict(p, to_m=at), dict(p, from_m=at)]
            else:
                paint.append(p)
        if paint:
            params["paint"] = paint


def cut(params, rect, top):
    """A storey less over the rect: windows, bands and boxes above it go. Things hung before the wall count, up to 1.8 m out where the rect reaches the wall."""
    split(params, rect)
    span = _span(params)
    places = [_stand(params, s, span) for s in params.get("stacks") or []]
    paint = []
    for p in params.get("paint") or []:
        if _over(rect, _place(params, p["side"], (p["from_m"] + p["to_m"]) / 2, span, p.get("start_m"), p["low_m"])) and p["high_m"] > top:
            if p["low_m"] < top - .05:
                paint.append(dict(p, high_m=top))
        else:
            paint.append(p)
    if "paint" in params:
        params["paint"] = paint
    for b in params["bodies"]:
        if _over(rect, b["rect_m"]):
            b["height_m"] = min(b["height_m"], top)
    stacks = []
    for s, place in zip(params.get("stacks") or [], places):
        if place and _over(rect, place):
            tall = s.get("height_m", 1.4)
            if "sill_m" in s:
                if s["sill_m"] + tall > top:
                    continue
            elif s.get("kind", "window") != "door":
                sills = s.get("sills_m") or [params["sills_m"][k] for k in s.get("levels", range(len(params["sills_m"]))) if k < len(params["sills_m"])]
                s = {**{k: v for k, v in s.items() if k != "levels"}, "sills_m": [v for v in sills if v + tall < top]}
                if not s["sills_m"]:
                    continue
        stacks.append(s)
    params["stacks"] = stacks
    near = [r + (-1.8 if n % 2 == 0 else 1.8) if abs(r - span[n]) < .3 else r for n, r in enumerate(rect)]
    blocks = []
    for b in params.get("blocks") or []:
        if b["to_m"] <= top or not _over(near, b["rect_m"]):
            blocks.append(b)
        elif b["from_m"] < top - .3 and not b.get("shape"):
            blocks.append(dict(b, to_m=top))
    params["blocks"] = blocks
    params["lettering"] = [w for w in params.get("lettering") or [] if not (_over(rect, _place(params, w["side"], w["at_m"], span, w.get("from_m"), w["base_m"])) and w["base_m"] > top)]


def line(knots):
    """Old height -> new height through the given points; above the last one everything goes up with it."""
    def f(y):
        if y <= knots[0][0]:
            return y
        for (a, x), (b, z) in zip(knots, knots[1:]):
            if y <= b:
                return round(x + (y - a) * (z - x) / (b - a), 3)
        return round(y + knots[-1][1] - knots[-1][0], 3)
    return f


def roof(model, knots=None, cap=None, blocks=None, back=None, blank=None, facades=None, **shape):
    """wysokosci.reshape with three more ways: knots move every height of the street side, cap cuts the flush blocks at the new top of the wall,
    blocks: changes of single blocks by number, before anything else goes away."""
    if knots:
        model["params"] = przymiar.move(deepcopy(model["params"]), line([[0, 0], *knots]), lambda r: r[1] > -1.6 and r[3] > -2.6 and r[1] - r[0] < 40)
    p = model["params"]
    for n, change in (blocks or {}).items():
        p["blocks"][n].update(deepcopy(change))
    if blank:
        p["blank"] = [*(p.get("blank") or []), *blank]
    if facades:
        p["facades"] = {**(p.get("facades") or {}), **deepcopy(facades)}
    if back:
        p["back"] = deepcopy(back)
    shape.setdefault("parts", range(len(p["roof"]["parts"])))
    wysokosci.reshape(model, **shape)
    if cap:
        for b in model["params"].get("blocks") or []:
            if b["from_m"] < cap < b["to_m"] and not b.get("shape"):
                b["to_m"] = cap
    wysokosci.tuck(model["params"])


def par(d0, d1, eave, ridge, t1, t0=0, **more):
    return dict(kind="gable", ridge="parallel", rect_m=[t0, t1, d0, d1], eave_m=eave, ridge_m=ridge, **more)


def saddle(w, d0, top, d1, front, ridge, back, wall=None, left=(0, 0), right=None):
    """A roof along the street whose slopes differ: the ridge lies at depth `top`, the eaves at `front` and `back`; `wall`: the top of the walls under
    the back slope; left, right: where the side walls stand at the front and at the back."""
    right = right or (w, w)
    at = lambda side, d: round(side[0] + (side[1] - side[0]) * (d - d0) / (d1 - d0), 3)  # noqa: E731
    cut = lambda a, b: [[at(left, a), a], [at(right, a), a], [at(right, b), b], [at(left, b), b]]  # noqa: E731
    return [par(d0, 2 * top - d0, front, ridge, w, plan_m=cut(d0, top)),
            par(2 * top - d1, d1, back, ridge, w, plan_m=cut(top, d1), from_m=back if wall is None else wall)]


ROOFS = {   # way: arguments of roof(), town houses whose roof was drawn anew by hand
    "244949308": dict(knots=[[.9, 2.5], [3.1, 4.4], [4.5, 6.5], [6.3, 8.4], [8.1, 10.2], [9.9, 12.0], [11.6, 13.6], [13.4, 15.2], [14.62, 16.3]],
                      annexes=[{"rect_m": [-1, 21, 13.5, 48], "height_m": 6.2}]),
    "245162828": dict(wall=9.3, cap=9.3, parts=[par(-.2, 15.6, 9.2, 13.1, 12.2)], annexes=[{"rect_m": [2, 10, 15.3, 21], "height_m": 4.1}]),   # ul. 3 Maja 36 (róg Hożej)
    "245162692": dict(wall=7.5, cap=7.5, parts=[par(0, 13.5, 7.5, 11.8, 7.1)]),   # ul. 3 Maja 22
    "245162688": dict(wall=7.4, cap=7.3, parts=[par(0, 11.3, 7.3, 10.6, 9.3)]),   # ul. 3 Maja 26
    "245162830": dict(wall=6.5, cap=6.5, parts=[par(0, 10.3, 6.5, 9.3, 11.6)], chimneys=[{"t_m": 3.4, "d_m": 5.4, "top_m": 10.1, "size_m": [.9, .6]}, {"t_m": 7.4, "d_m": 5.4, "top_m": 10.1, "size_m": [.9, .6]}]),   # ul. 3 Maja 32
    "245150841": dict(parts=[dict(kind="hip", ridge="parallel", rect_m=[0, 16.5, 0, 11.2], eave_m=7.9, ridge_m=9.65)]),   # ul. 3 Maja 42
    "245162695": dict(eave=7.2, ridge=10.15, parts=[par(0, 11.6, 7.2, 10.15, 8.4), dict(kind="gable", ridge="perpendicular", rect_m=[2.6, 8.4, 6, 11.9], eave_m=7.3, ridge_m=9.95)]),   # ul. 3 Maja 28
    "244949316": dict(more=[{"rect_m": [.02, 7.58, 4.6, 15.28], "from_m": 10.4, "to_m": 13.1, "color": "#ebe1c9", "top": "#55585a"}]),   # ul. 3 Maja 17
    "244949318": dict(parts=[par(0, 13.6, 5.7, 9.75, 26)], back={"gables": [{"t0_m": 3.4, "t1_m": 9.8, "eave_m": 5.7, "peak_m": 8.4, "plain": True}, {"t0_m": 16.3, "t1_m": 22.7, "eave_m": 5.7, "peak_m": 8.4, "plain": True}]},
                      chimneys=[{"t_m": 9.1, "d_m": 7.5, "top_m": 10.5, "size_m": [.7, .6]}]),
    "245877214": dict(wall=6.6, parts=[par(-.2, 10.6, 6.6, 9.95, 11.35)], front={"gables": [{"t0_m": 0, "t1_m": 3.5, "eave_m": 6.9, "peak_m": 9.0, "plain": True, "openings": [{"width_m": .6, "height_m": .7, "sill_m": 7.3}]}]},
                      annexes=[{"rect_m": [-1, 8.2, 10.8, 18], "height_m": 4.6}], chimneys=[{"t_m": 3.98, "d_m": 6.2, "top_m": 10.7, "size_m": [.7, .6]}]),
    "245470004": dict(wall=7.7, parts=[dict(kind="hip", ridge="parallel", rect_m=[0, 20, 0, 11.4], eave_m=7.7, ridge_m=9.35)]),   # ul. Mostowa 5
}
for k, w, left, right in (("245470007", 9.6, (.8, 0), (9.6, 9.6)), ("245470010", 8.5, (0, .4), (8.5, 7.8))):
    ROOFS[k] = dict(blank=["left"] if w > 9 else ["left", "right"], wall=6.8, cap=6.8, annexes=[{"rect_m": [-1, 11, 5.8, 12], "height_m": 4.9}],
                parts=saddle(w, 0, 5.8, 11.2, 6.8, 8.7, 5.0, 4.9, left, right))
ROOFS["245166448"] = dict(wall=7.6, parts=[dict(kind="hip", ridge="parallel", rect_m=[2.4, 10, 0, 9.1], eave_m=7.6, ridge_m=8.9)],
                      annexes=[{"rect_m": [-1, 10.1, 9.1, 17.3], "height_m": 4.1}, {"rect_m": [-1, 2.42, 7, 9.4], "height_m": 4.1}])
ROOFS["245868498"] = dict(wall=6.8, cap=6.75, parts=[par(0, 13.6, 6.8, 8.2, 11.4)], more=[{"rect_m": [.05, 6.7, 2, 10.8], "from_m": 6.8, "to_m": 9.45, "color": "#4f4946", "shape": "tent",
                      "plan_m": [[.05, 1.0], [6.7, 1.0], [6.7, 10.8], [.05, 10.8]], "ridge_m": [[.05, 10.7], [6.7, 10.7]]}])
ROOFS["440236448"] = dict(eave=3.1, ridge=4.65, parts=[0], chimneys=[{"t_m": 4.0, "d_m": 6.0, "top_m": 5.4}])   # szczytem do ulicy, ul. Wojska Polskiego 22
ROOFS["245868497"] = dict(facades={k: {"openings": [{"at_m": a, "width_m": .9, "sill_m": 1.3, "height_m": 1.5, "frame": "#f5f4ef"} for a in (2.4, 6.4)]} for k in ("left", "right")}, parts=saddle(11.25, 0, 4.7, 9.08, 4.2, 8.3, 6.6, 3.9),   # ul. Wojska Polskiego 17
                      annexes=[{"rect_m": [-1, 12, 9.08, 14], "height_m": 3.7}])
ROOFS["245852698"] = dict(wall=6.7, annexes=[], parts=[dict(kind="hip", ridge="parallel", rect_m=[0, 10.6, 0, 12.6], eave_m=6.7, ridge_m=8.6)])   # ul. Wojska Polskiego 36
ROOFS["1067357609"] = dict(knots=[[3.0, 3.3], [3.9, 4.9], [6.1, 7.0], [7.0, 7.5], [7.2, 7.7], [9.2, 9.7], [9.9, 10.6]], blocks={3: {"rect_m": [3.2, 15, 6.4, 12.62], "from_m": 7.5, "to_m": 10.55}},
                       more=[{"rect_m": [3.3, 14.9, 2.4, 10.2], "from_m": 10.5, "to_m": 12.8, "color": "#55585a", "shape": "tent", "plan_m": [[3.3, 2.4], [14.9, 2.4], [14.9, 10.2], [3.3, 10.2]], "ridge_m": [[6.6, 6.3], [12, 6.3]]}])
ROOFS["245948025"] = dict(eave=8.4, ridge=10.9, parts=[dict(kind="hip", ridge="parallel", rect_m=[0, 11.74, 2.7, 12.8], eave_m=8.4, ridge_m=11.4)], annexes=[{"rect_m": [-1, 6.8, 12.63, 16], "height_m": 4.9}])   # ul. Rybacka 18
ROOFS["1085184713"] = dict(eave=10.5, ridge=10.8, parts=[par(.2, 17.4, 10.5, 12.7, 11.8)])   # ul. Kilińskiego 8
ROOFS["245475207"] = dict(wall=9.3, parts=[par(0, 12, 9.3, 12.7, 9.31)], annexes=[{"rect_m": [-1, 10, 17, 26], "height_m": 7.0}, {"rect_m": [-1, 2.9, 12, 17], "height_m": 6.0}])   # ul. Mostowa 25

ROOFS["244870153"] = dict(annexes=[], parts=saddle(16.4, 0, 10, 15.5, 8.2, 12.1, 11.25, 8.5, left=(0, .9), right=(16.4, 16.1)), facades={k: {"openings": []} for k in ("left", "right")})   # dawny dom Rynek Zygmunta Augusta 9
ROOFS["244868319"] = dict(parts=saddle(14.1, 0, 7.6, 12.9, 7.0, 11.75, 9.8, wall=7.2), facades={k: {"openings": []} for k in ("left", "right")})   # Rynek Zygmunta Augusta 16
ROOFS["244872038"] = dict(parts=[par(0, 13.2, 7.4, 11.7, 14.24), dict(kind="gable", ridge="perpendicular", rect_m=[7.0, 21.5, 6.6, 28.6], eave_m=7.4, ridge_m=11.7), 2],
                      annexes=[{"rect_m": [6, 15, 28.6, 34], "height_m": 4.6}], facades={"back": {"openings": []}})
ROOFS["241440043"] = dict(parts=[par(0, 12.35, 4.8, 8.25, 11.9), par(11.9, 20.9, 7.1, 7.4, 11.9, 6.26, plan_m=[[6.3, 12.3], [11.82, 12.3], [11.32, 20.72], [6.3, 20.72]], from_m=4.9), dict(kind="gable", ridge="perpendicular", rect_m=[2.95, 18.6, 20.72, 29.61], eave_m=4.3, ridge_m=7.5),   # Rynek Zygmunta Augusta 21 (róg Polnej)
                             dict(kind="gable", ridge="perpendicular", rect_m=[8.41, 12.6, 29.61, 33.9], eave_m=4.4, ridge_m=5.4)], facades={"back": {"openings": []}})
ROOFS["245865352"] = dict(parts=[*saddle(16.4, 3.4, 9.85, 16.15, 7.0, 14.0, 10.2, 7.0), 1], facades={"left": {"openings": []}, "right": {"openings": []}})   # ul. Wojska Polskiego 32
ROOFS["326756802"] = dict(parts=[*saddle(15.73, 3.48, 9.83, 16.2, 7.0, 14.0, 10.3, 7.0, left=(0, .3)),   # ul. Wojska Polskiego 32A
                             dict(kind="gable", ridge="perpendicular", rect_m=[7.4, 15.73, 11, 19.37], eave_m=10.3, ridge_m=12.9, plan_m=[[6.94, 11], [15.73, 11], [15.73, 19.3], [6.94, 19.3]], from_m=7.0)], facades={"left": {"openings": []}, "right": {"openings": []}})

ROOFS["245866532"] = dict(knots=[[3.0, 3.3], [5.85, 6.95], [6.95, 8.4]])   # ul. Wojska Polskiego 30A


ROOFS["245163300"] = dict(parts=[dict(kind="hip", ridge="parallel", rect_m=[0, 9.95, 0, 10.15], eave_m=7.6, ridge_m=8.8)])   # ul. 3 Maja 48
ROOFS["244949311"] = dict(parts=[dict(kind="half_hip", ridge="parallel", rect_m=[0, 19.85, 0, 15.0], eave_m=14.9, ridge_m=19.25, hip_from=.6),   # ul. 3 Maja 29
                                 dict(kind="gable", ridge="perpendicular", rect_m=[6.6, 14.0, 7.5, 15.0], eave_m=14.95, ridge_m=17.9)],
                          chimneys=[{"t_m": 14.5, "d_m": 8, "top_m": 20.3, "size_m": [.9, .6]}])
ROOFS["244854909"] = dict(eave=9.3, ridge=9.4, parts=[dict(kind="hip", ridge="parallel", rect_m=[0, 13.7, 0, 12.1], eave_m=9.3, ridge_m=11.1)], chimneys=[{"t_m": 7.2, "d_m": 5.6, "top_m": 12.3, "size_m": [.7, .6]}])   # ul. Nadrzeczna 34
ROOFS["245484522"] = dict(parts=[*saddle(11.3, 0, 4.6, 12.3, 3.7, 7.8, 6.1, 3.7), dict(kind="gable", ridge="perpendicular", rect_m=[1.6, 10.2, 4.6, 12.3], eave_m=6.4, ridge_m=8.7)],   # ul. Nadrzeczna 40
                          more=[{"rect_m": [2.72, 8.35, 12.3, 14.48], "from_m": 3.7, "to_m": 6.2, "color": "#4d3733", "top": "#9c5051"}], cornice={"height_m": .02},
                          facades={"back": {"openings": [{"at_m": a, "width_m": 1.2, "sill_m": 1.0, "height_m": 1.4, "frame": "#f1efe8"} for a in (1.4, 4.4, 7.0, 10.0)]}, "left": {"openings": []}, "right": {"openings": []}})
ROOFS["244854926"] = dict(eave=4.4, ridge=9.1, parts=saddle(11.5, 0, 5.1, 10.1, 4.4, 9.1, 6.2, 4.4), facades={"left": {"openings": []}, "right": {"openings": []}})   # ul. Nadrzeczna 25
ROOFS["245474388"] = dict(wall=4.25, cornice={"height_m": .02}, parts=[par(-11.8, 11.8, 4.25, 5.45, 6.3)])   # ul. Mostowa 18
ROOFS["245475772"] = dict(knots=[[5.2, 5.2], [6.8, 6.8], [8.4, 8.3], [10.4, 9.35], [10.6, 9.5]], blocks={0: {"rect_m": [.2, 8.4, .9, 8.4]}, 1: {"rect_m": [0, 8.6, .7, 8.6]}},   # ul. Mostowa 24
                          more=[{"rect_m": [.1, 5.85, 8.4, 14.4], "from_m": 8.3, "to_m": 9.5, "color": "#c9ccd2", "top": "#5c5e60"}], annexes=[{"rect_m": [-1, 7, 14.4, 19], "height_m": 2.9}], gone=[[5.9, 6.1, 15.9, 17.6, 5, 6.7]])


GABLES = {   # way: how far the openings of the left wall move: they were measured from the end of the wall, but laid from the end of an extension behind it
    "250115296": 2.03, "245481821": 3.28}   # Zygmuntowska 60, Nadrzeczna 8


def small(model, code):
    """Single faults: windows of a gable that ran under the slope, a dormer that hung over a cut corner."""
    p = model["params"]
    if code in GABLES:
        for o in p["facades"]["left"]["openings"]:
            o["at_m"] = round(o["at_m"] + GABLES[code], 3)
    elif code == "244854922":   # Nadrzeczna 47: both attic windows stand evenly under the ridge
        for o, at in zip(p["facades"]["left"]["openings"], (2.72, 4.62)):
            o["at_m"] = at
    elif code == "252113643":   # Bociania 2: the attic window stood in the air before the gable, over the terrace
        p["facades"]["left"]["openings"] = []
        p["blocks"] += [dict(rect_m=[2.34, 2.4, 5.73, 6.67], from_m=5.56, to_m=6.56, color="#684837"), dict(rect_m=[2.31, 2.4, 5.8, 6.6], from_m=5.63, to_m=6.49, color=p["colors"].get("glass", "#4a555b"))]
    elif code == "245471696":   # Mostowa 12A: the left dormer hung over the hip of the cut corner
        p["roof"]["dormers"][0].update(t_m=2.3, width_m=1.5, height_m=1.4, up=.17)
    else:
        return 0
    return 1


def cornices(models):
    """Every other town house whose cornice stood out above its tiles (wysokosci.tuck): found by the slope at the wall, not by a list."""
    done = []
    for model in models:
        p = model["params"]
        if model["recipe"] != "town_house":
            continue
        was = (p.get("cornice") or {}).get("under_m", 0)
        old = deepcopy(p.get("cornice"))
        wysokosci.tuck(p)
        if (p.get("cornice") or {}).get("under_m", 0) - was > .08:
            done.append(model["target"].rsplit("-", 1)[-1])
        else:
            p["cornice"] = old
            if old is None:
                p.pop("cornice")
    return done


def apply(models, houses=None):
    done = 0
    for model in models:
        code = model["target"].rsplit("-", 1)[-1]
        if houses is None and model["recipe"] == "town_house":
            if code in ROOFS:
                roof(model, **deepcopy(ROOFS[code]))
                model["evidence"] = f"{model['evidence']} The roof was drawn anew after the surface model of 2025 and Street View (round 61)."
                done += 1
            done += small(model, code)
            continue
        steps = (HOUSES if houses is None else houses).get(model["target"].rsplit("-", 1)[-1])
        if not steps or model["recipe"] != "estate_block":
            continue
        params = model["params"] = deepcopy(model["params"])
        for what, *how in steps:
            if what == "rise":
                rise(params, *how)
            elif what == "cut":
                cut(params, *how)
            elif what == "gone":
                rect, low, high = how
                params["blocks"] = [b for b in params["blocks"] if not (_over(rect, b["rect_m"]) and low <= (b["from_m"] + b["to_m"]) / 2 <= high)]
            elif what == "set":
                params[how[0]] = deepcopy(how[1])
            elif what in ("body", "roof"):
                params["bodies" if what == "body" else "roofs"][how[0]].update(deepcopy(how[1]))
            elif what == "add":
                params[how[0]] = list(params.get(how[0]) or []) + deepcopy(list(how[1]))
            elif what == "drop":
                params[how[0]] = [v for n, v in enumerate(params[how[0]]) if n not in how[1]]
        model["evidence"] = f"{model['evidence']} Heights were set again by the surface model of 2025 (round 61)."
        done += 1
    return done
