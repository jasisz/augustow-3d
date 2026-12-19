"""Bowed and oblique walls and arches that were drawn as rows of thin boxes become smooth: every slice is replaced by a loft
whose edges meet its neighbours' half-way. Flights of stairs, lean-to roofs and stepped gables rise or fall one way only and stay."""

THIN, TIGHT, LAP = 0.62, 0.012, 0.35                           # widest slice; widest gap; deepest overlap as a share of the slice


def _join(values, ends=True):
    """Values at the n + 1 borders of n slices: half-way between neighbours, carried on at both ends."""
    inner = [(a + b) / 2 for a, b in zip(values, values[1:])]
    return [values[0] - (inner[0] - values[0]), *inner, values[-1] + (values[-1] - inner[-1])]


def _chains(boxes, along, across):
    """Rows of touching thin boxes of one colour; `along` and `across` give a box's span on the axis and its two cross spans."""
    left = sorted(range(len(boxes)), key=lambda k: along(boxes[k]))
    starts = {}
    for k in left:
        starts.setdefault(round(along(boxes[k])[0], 2), []).append(k)
    used, rows = set(), []
    for k in left:
        if k in used:
            continue
        row = [k]
        while True:
            here = boxes[row[-1]]
            (a, b), mine = along(here), across(here)
            near = []
            for key in [round(b + .01 * n, 2) for n in range(-int(100 * LAP * (b - a)) - 1, 2)]:
                for n in starts.get(key, []):
                    c, e = along(boxes[n])
                    if n in used or n in row or c < a + (b - a) / 2 or c - b > TIGHT or b - c > max(TIGHT, LAP * (b - a)) or not .5 < (e - c) / (b - a) < 2:
                        continue
                    other = across(boxes[n])
                    shift = max(abs(x - y) for x, y in zip(mine, other))
                    if shift < max(.3, 2.5 * (b - a)) and min(other[1] - other[0], other[3] - other[2]) > .25 * min(mine[1] - mine[0], mine[3] - mine[2]):
                        near.append((shift, n))
            if not near:
                break
            row.append(min(near)[1])
        if len(row) > 3:
            used.update(row)
            rows.append(row)
    return rows


def _turns(values):
    """How often a row changes its direction."""
    moves = [1 if b > a else -1 for a, b in zip(values, values[1:]) if abs(b - a) > .004]
    return sum(x != y for x, y in zip(moves, moves[1:])), len(moves)


def _loft(box, axis, first, last, caps):
    t0, t1, d0, d1 = box["rect_m"]
    new = {k: v for k, v in box.items() if k != "shape"} | dict(shape="loft", axis=axis, ends_m=[[round(v, 4) for v in end] for end in (first, last)], caps=caps)
    if axis == "t":
        new |= dict(rect_m=[t0, t1, round(min(first[0], last[0]), 4), round(max(first[1], last[1]), 4)], from_m=round(min(first[2], last[2]), 4), to_m=round(max(first[3], last[3]), 4))
        # the engine lifts by from_m and rect_m, so the ends are given in the same absolute metres
    elif axis == "d":
        new |= dict(rect_m=[round(min(first[0], last[0]), 4), round(max(first[1], last[1]), 4), d0, d1], from_m=round(min(first[2], last[2]), 4), to_m=round(max(first[3], last[3]), 4))
    else:
        new |= dict(rect_m=[round(min(first[0], last[0]), 4), round(max(first[1], last[1]), 4), round(min(first[2], last[2]), 4), round(max(first[3], last[3]), 4)])
    return new


AXES = dict(
    t=(lambda b: (b["rect_m"][0], b["rect_m"][1]), lambda b: (b["rect_m"][2], b["rect_m"][3], b["from_m"], b["to_m"])),
    d=(lambda b: (b["rect_m"][2], b["rect_m"][3]), lambda b: (b["rect_m"][0], b["rect_m"][1], b["from_m"], b["to_m"])),
    y=(lambda b: (b["from_m"], b["to_m"]), lambda b: tuple(b["rect_m"])))


def _calm(values):
    """Does the row bend slowly (a curve, a slope, a wave) rather than jump to and fro like teeth?"""
    turns, moves = _turns(values)
    return turns <= moves / 3


def _wanted(axis, spans, lengths):
    """Is this row of slices one bent or slanting piece rather than real steps?"""
    moved = [max(s) - min(s) > .03 for s in zip(*spans)]
    if not any(moved):
        return False
    sides = [[s[k] for s in spans] for k in range(4)]
    if not all(_calm(v) for v, m in zip(sides, moved) if m):
        return False
    thick = sorted(lengths)[len(lengths) // 2]
    if axis == "y":                                             # courses of a gable, an arch or a turret
        return True
    if not (moved[2] or moved[3]):                              # a bowed or slanting wall seen on plan
        edge = sides[0] if moved[0] else sides[1]
        return _turns(edge)[1] >= .6 * (len(spans) - 1)
    tops = sides[3] if moved[3] else sides[2]
    turns, moves = _turns(tops)
    if moves < .6 * (len(spans) - 1):                           # a stepped gable or a parapet with a few jumps
        return False
    if turns:
        return thick < (THIN if min(sides[2]) > 2.5 else .4)
    slab = moved[2] and moved[3]                                # treads are as deep as a foot; roof slices and handrails are not
    return thick < .2 or slab and min(sides[2]) > 2.5 or slab and spans[0][1] - spans[0][0] < .15 or not slab and min(sides[2]) > 4


def _end(box, axis, at):
    if axis == "y":
        box["to_m"] = at
    else:
        box["rect_m"] = list(box["rect_m"])
        box["rect_m"][1 if axis == "t" else 3] = at


def apply(entries):
    count = {}
    for e in entries:
        blocks = e["params"].get("blocks") or []
        for b in blocks:                                        # some rows were written from the far end
            t0, t1, d0, d1 = b["rect_m"]
            if t0 > t1 or d0 > d1:
                b["rect_m"] = [min(t0, t1), max(t0, t1), min(d0, d1), max(d0, d1)]
        for axis, (along, across) in [*AXES.items()] * 3:          # a row freed from its neighbours may join on a later pass
            groups = {}
            for k, b in enumerate(blocks):
                a, z = along(b)
                if b.get("shape", "box") == "box" and .03 < z - a < (THIN if axis != "y" else .3):
                    same = (b.get("color"), b.get("top"), b.get("pattern"))
                    groups.setdefault(same, []).append(k)
            for ids in groups.values():
                boxes = [blocks[k] for k in ids]
                for row in _chains(boxes, along, across):
                    spans = [across(boxes[k]) for k in row]
                    low = min(boxes[k]["from_m"] for k in row)
                    lengths = [along(boxes[k])[1] - along(boxes[k])[0] for k in row]
                    if axis == "y" and low < .6 and sorted(lengths)[len(row) // 2] >= .1 and max(boxes[k]["to_m"] for k in row) < 2.5:
                        continue                                # a flight of steps laid in courses
                    if not _wanted(axis, spans, lengths):
                        continue
                    borders = list(zip(*(_join(v) for v in zip(*spans))))
                    if any(q[1] - q[0] < 0 or q[3] - q[2] < 0 for q in borders):
                        borders = [(min(a, b), max(a, b), min(c, d), max(c, d)) for a, b, c, d in borders]
                    for k, n in zip(row, row[1:]):              # overlapping slices meet instead
                        _end(boxes[k], axis, along(boxes[n])[0])
                    for n, k in enumerate(row):
                        blocks[ids[k]] = _loft(boxes[k], axis, borders[n], borders[n + 1], [n == 0, n == len(row) - 1])
                    count[e["target"]] = count.get(e["target"], 0) + len(row)
    return count
