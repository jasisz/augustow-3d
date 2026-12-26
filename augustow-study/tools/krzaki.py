"""Crowns of shrubs and trees that hang over the ground with nothing under them: the pieces of a crown were scattered at random and the lowest came
out half a metre too high, or one piece came loose from the rest. One rule for all: a low crown grows down to the ground, a loose piece down to the plant below it,
and a high crown gets a trunk. What touches a house, a rail, a post or a box is left alone, and so are small flowers high up: they stand on a balcony or a sill."""
from shapely.geometry import box

from wiszace import KX, KY, outline

GROUND, BARK = -.15, "#6b5846"
FREE, LOW = .25, 1.1                                          # metres: hangs above the first, still a shrub up to the second


def _cube(b):
    t0, t1, d0, d1 = b["rect_m"]
    return t0, d0, b["from_m"], t1, d1, b["to_m"]


def _touch(a, b, gap):
    return all(a[k] <= b[k + 3] + gap and b[k] <= a[k + 3] + gap for k in range(3))


def _supports(p):
    """What a plant can lean on: every other block, the annexes and the balconies."""
    out = [_cube(b) for b in p["blocks"] if b.get("shape") != "bush"]
    out += [(q["rect_m"][0], q["rect_m"][2], -1, q["rect_m"][1], q["rect_m"][3], q.get("height_m", 3) + .3) for q in p.get("annexes") or [] if "rect_m" in q]
    front = p.get("front") if isinstance(p.get("front"), dict) else {}
    return out + [(q["t_m"] - q["width_m"] / 2 - .1, -q.get("depth_m", 1) - .3, q["level_m"] - .3, q["t_m"] + q["width_m"] / 2 + .1, .1, q["level_m"] + 1.3) for q in front.get("balconies") or []]


def _groups(plants):
    """Pieces that touch each other, as lists of their numbers."""
    left, out = list(range(len(plants))), []
    while left:
        group, new = [], [left.pop(0)]
        while new:
            k = new.pop()
            group.append(k)
            near = [j for j in left if _touch(plants[k], plants[j], .06)]
            left = [j for j in left if j not in near]
            new += near
        out.append(sorted(group))
    return out


def settle(entry, ring):
    """Returns how many hanging groups were brought down."""
    p = entry["params"]
    plants = [b for b in p.get("blocks") or [] if b.get("shape") == "bush"]
    if not plants:
        return 0
    cubes, others, done = [_cube(b) for b in plants], _supports(p), 0
    groups = _groups(cubes)
    hanging = [g for g in groups if min(cubes[k][2] for k in g) > FREE and not any(_touch(cubes[k], o, .12) for k in g for o in others)]
    if not hanging:
        return 0
    house = outline(ring, [entry["anchors"]["front"][0] * KX, entry["anchors"]["front"][1] * KY])
    for g in hanging:
        plan = [box(cubes[k][0], cubes[k][1], cubes[k][3], cubes[k][4]) for k in g]
        if any(house.distance(q) < .3 for q in plan):
            continue
        low, top, wide = min(cubes[k][2] for k in g), max(cubes[k][5] for k in g), max(cubes[k][3] - cubes[k][0] for k in g)
        if top - low < .9 and wide < .8 and low > .5:
            continue
        feet = [k for n, k in enumerate(g) if cubes[k][2] < low + .6 and not any(j != k and cubes[j][2] < cubes[k][2] and plan[m].intersection(plan[n]).area > .5 * plan[n].area for m, j in enumerate(g))]
        below = [j for h in groups if h is not g for j in h if cubes[j][5] <= low + .3 and any(box(cubes[j][0], cubes[j][1], cubes[j][3], cubes[j][4]).distance(q) < .1 for q in plan)]
        if below:
            down = max(cubes[j][5] for j in below) - .15
            for k in feet:
                plants[k]["from_m"] = round(min(plants[k]["from_m"], down), 3)
        elif low <= LOW:
            for k in feet:
                plants[k]["from_m"] = GROUND
        else:
            places = []
            for k in sorted(feet, key=lambda k: cubes[k][2]):
                t, d = (cubes[k][0] + cubes[k][3]) / 2, (cubes[k][1] + cubes[k][4]) / 2
                if all(abs(t - a) + abs(d - b) > 2 for a, b, _ in places):
                    places.append((t, d, cubes[k]))
            for t, d, c in places:
                r = min(.14, .06 + .02 * (c[3] - c[0]) + .01 * c[5])
                p["blocks"].append(dict(rect_m=[round(v, 3) for v in (t - r, t + r, d - r, d + r)], from_m=GROUND, to_m=round((c[2] + c[5]) / 2, 3), color=BARK, top=BARK))
        done += 1
    return done
