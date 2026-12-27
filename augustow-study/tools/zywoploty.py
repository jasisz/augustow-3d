"""Hedges drawn as a wall of leafy balls (foliage of market.py, set out in the garden). Two faults made them hang in the air in loose rows: every ball had been
stepped aside from the carriageway on its own, each to another depth, and the edge of the wall leaves gaps by design, which suit a creeper but not a clipped hedge.
One rule for all: the balls of one row stay together and step aside as one, and a core of leaves fills the row from the ground to just below its top."""
from collections import Counter

from shapely.affinity import translate
from shapely.ops import unary_union

import zielone

BALL, REACH, GROUND = 1.5, .5, -.15                             # metres: the widest ball of a row, how far apart along it two of them may stand, its foot
LONG, TALL, AWAY = 2.4, 3.4, .55                                # a row is longer than the first, lower than the second and stands clear of the house by the third


def rows(entry, frame, plan):
    """Lists of blocks that make one hedge, with its axis: 0 along the front, 1 into the plot."""
    balls = [b for b in entry["params"].get("blocks") or [] if b.get("shape") == "bush" and b["rect_m"][1] - b["rect_m"][0] <= BALL and b["to_m"] - b["from_m"] <= BALL and b["to_m"] <= TALL]
    out, used = [], set()
    for axis in (0, 1):
        lo, across = 2 * axis, 2 - 2 * axis
        depth = lambda b: (b["rect_m"][across] + b["rect_m"][across + 1]) / 2  # noqa: E731
        lines = []
        for b in sorted((b for b in balls if id(b) not in used), key=depth):
            if lines and depth(b) - depth(lines[-1][0]) < .5:
                lines[-1].append(b)
            else:
                lines.append([b])
        for line in lines:
            line.sort(key=lambda b: b["rect_m"][lo])
            runs, end = [], -1e9
            for b in line:
                if b["rect_m"][lo] - end > REACH:
                    runs.append([])
                    end = -1e9
                runs[-1].append(b)
                end = max(end, b["rect_m"][lo + 1])
            for run in runs:
                a, z = min(b["rect_m"][lo] for b in run), max(b["rect_m"][lo + 1] for b in run)
                high = [b for b in run if b["from_m"] > .35]
                if z - a < LONG or len(run) < 8 or len(high) < .35 * len(run) or min(b["from_m"] for b in run) > .35 or len(run) < 1.6 * (z - a):
                    continue
                if plan.distance(unary_union([frame.rect(b["rect_m"]) for b in run]).centroid) < AWAY or min(plan.distance(frame.rect(b["rect_m"])) for b in run) < .05:
                    continue
                out.append((run, axis))
                used |= {id(b) for b in run}
    return out


def _core(run, axis):
    """Boxes of leaves inside the row, each as high as the balls over it."""
    lo, across = 2 * axis, 2 - 2 * axis
    a, z = min(b["rect_m"][lo] for b in run) + .25, max(b["rect_m"][lo + 1] for b in run) - .25
    middle = sorted((b["rect_m"][across] + b["rect_m"][across + 1]) / 2 for b in run)[len(run) // 2]
    top = sorted(b["to_m"] for b in run)[-max(1, len(run) // 8)] - .235
    color, lid = Counter(b["color"] for b in run).most_common(1)[0][0], max((b.get("top", b["color"]) for b in run), key=lambda c: int(c[3:5], 16))
    rect = [round(v, 3) for v in ((a, z, middle - .3, middle + .3) if axis == 0 else (middle - .3, middle + .3, a, z))]
    return dict(rect_m=rect, from_m=GROUND, to_m=round(top, 3), color=color, top=lid)


def _inside(b, core):
    r, c = b["rect_m"], core["rect_m"]
    return r[0] > c[0] - .04 and r[1] < c[1] + .04 and r[2] > c[2] - .04 and r[3] < c[3] + .04 and b["to_m"] < core["to_m"] + .04


def settle(entry, frame, plan, town):
    """Steps the rows of one garden off the street. Returns the blocks that nobody else should move, the cores to add, and how many rows stepped aside."""
    found = rows(entry, frame, plan)
    if not found:
        return [], [], 0
    around = plan.buffer(45)
    roads = [town.roads[k] for k in town.road_tree.query(around)]
    walls = [town.plans[k] for k in town.house_tree.query(around) if town.plans[k] is not plan]
    stop = unary_union([*roads, *walls]) if roads or walls else None
    keep, cores, stepped = [], [], 0
    pushed = entry["recipe"] == "town_house"
    for run, axis in found:
        def spot(b, by):
            t0, t1, d0, d1 = b["rect_m"]
            r = [t0, t1, d0 + by, d1 + by] if axis == 0 else [t0 + by, t1 + by, d0, d1]
            t, d = (r[0] + r[1]) / 2, (r[2] + r[3]) / 2
            back = max(0.0, -d - frame.kerb(t, roads)) if pushed and d < 0 else 0.0
            w, h = (r[1] - r[0]) * .3, (r[3] - r[2]) * .3
            place = frame.rect([t - w, t + w, d - h, d + h])
            return translate(place, frame.n[0] * back, frame.n[1] * back) if back else place

        def bad(by):
            return [b for b in run if stop is not None and stop.intersection(p := spot(b, by)).area > .22 * p.area]
        best, wrong = 0, bad(0)
        if len(wrong) > .04 * len(run):
            for k in range(1, 17):
                for by in ((.25 * k,) if axis == 0 else (.25 * k, -.25 * k)):
                    if plan.distance(unary_union([spot(b, by) for b in run[::3]])) > .5 and len(now := bad(by)) < len(wrong):
                        best, wrong = by, now
                if len(wrong) <= .04 * len(run):
                    break
        if best:
            for b in run:
                k = 2 if axis == 0 else 0
                b["rect_m"][k], b["rect_m"][k + 1] = round(b["rect_m"][k] + best, 3), round(b["rect_m"][k + 1] + best, 3)
            stepped += 1
        gone = {id(b) for b in wrong}
        if gone:
            entry["params"]["blocks"] = [b for b in entry["params"]["blocks"] if id(b) not in gone]
        run = [b for b in run if id(b) not in gone]
        parts, lo = [[]], 2 * axis                              # what is left of a row that crosses a drive
        for b in run:
            if parts[-1] and b["rect_m"][lo] - max(q["rect_m"][lo + 1] for q in parts[-1]) > REACH:
                parts.append([])
            parts[-1].append(b)
        keep += run
        cores += [(_core(q, axis), q) for q in parts if len(q) > 4 and max(b["rect_m"][lo + 1] for b in q) - min(b["rect_m"][lo] for b in q) > 1.2]
    return keep, cores, stepped


def _blend(color, mean, share):
    return "#" + "".join(f"{round(int(color[k:k + 2], 16) * (1 - share) + m * share):02x}" for k, m in zip((1, 3, 5), mean))


def _within(b, run):
    """A thick box that the balls of the row stand on, not a door in the same red as a blossom."""
    t0, t1, d0, d1 = b["rect_m"]
    return min(t1 - t0, d1 - d0, b["to_m"] - b["from_m"]) >= zielone.THICK and sum(q["rect_m"][0] < t1 and q["rect_m"][1] > t0 and q["rect_m"][2] < d1 and q["rect_m"][3] > d0 for q in run) > .5 * len(run)


def fill(entry, cores):
    """Puts the cores in; the balls that would lie inside one go."""
    conifer = zielone.CONIFER.search(f"{entry['name']} {entry.get('evidence', '')}".lower())
    for core, run in cores:
        green = sorted(int(b["color"][3:5], 16) for b in run)[len(run) // 2]
        for b in (core, *run):                                   # one hedge is one kind of plant, the core and the balls alike
            b["pattern"] = "needle" if green < (zielone.DEEP if conifer else zielone.DARK) else "leaf"
        greens = {b[key].lower() for b in run for key in ("color", "top") if key in b}
        for key in ("color", "top"):                             # and of one green: the few balls that stick out of the core looked like paler ones stuck on it
            tones = [b.get(key, b["color"]) for b in run]
            leaves = [c for c in tones if int(c[3:5], 16) >= int(c[1:3], 16)] or tones
            mean = [sum(int(c[k:k + 2], 16) for c in leaves) / len(leaves) for k in (1, 3, 5)]
            core[key] = _blend(core[key], mean, .8)
            for b, own in zip(run, tones):
                if own in leaves:       # a blossom keeps its colour
                    b[key] = _blend(own, mean, .75)
        for b in entry["params"]["blocks"]:                      # a core that the drawing has already goes with its balls
            if b.get("shape", "box") == "box" and "pattern" not in b and b.get("color", "").lower() in greens and _within(b, run):
                b.update(color=core["color"], pattern=core["pattern"], **({"top": core["top"]} if "top" in b else {}))
        hidden = {id(b) for b in run if _inside(b, core)}
        entry["params"]["blocks"] = [b for b in entry["params"]["blocks"] if id(b) not in hidden] + [core]
    return len(cores)
