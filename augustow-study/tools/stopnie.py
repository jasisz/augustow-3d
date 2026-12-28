"""Lean-to roofs, small hipped roofs and panels drawn as a stair of slabs become one sloping body: a loft from the lowest slab
to the highest. Only stairs of at least four equal treads above the ground floor, and only at the houses in `HOUSES`, which were looked at."""

HOUSES = """246795334 245948033 245882889 244878097 245772041 247017182 439567125 440236826 244854872 244856035 244917846 245790526
245790528 244854876 228291561 244878103 245792408 245792403 245792406 246795336 248213772 246795339 228291563
245948028 237779599 228291565 439567078 9000000294""".split()


def _stairs(blocks):
    """Runs of slabs, each a tread above and inside or beside the one before; indices, the lowest slab first."""
    flat = [k for k, b in enumerate(blocks) if b.get("shape", "box") == "box" and .03 < b["to_m"] - b["from_m"] < .45 and b["from_m"] > 1.9]
    flat.sort(key=lambda k: blocks[k]["from_m"])
    used, runs = set(), []
    for k in flat:
        if k in used:
            continue
        run, step = [k], None
        while True:
            a, found = blocks[run[-1]], None
            for n in flat:
                b = blocks[n]
                rise = b["from_m"] - a["from_m"]
                move = [q - p for p, q in zip(a["rect_m"], b["rect_m"])]
                if n in used or n in run or not .05 < rise < .45 or (a["color"], a.get("top")) != (b["color"], b.get("top")) or max(map(abs, move)) < .1:
                    continue
                if step and (abs(rise - step[0]) > .06 or max(abs(x - y) for x, y in zip(move, step[1])) > .16):
                    continue
                if b["from_m"] > a["to_m"] + .1 or min(a["rect_m"][1], b["rect_m"][1]) < max(a["rect_m"][0], b["rect_m"][0]) - .02 or min(a["rect_m"][3], b["rect_m"][3]) < max(a["rect_m"][2], b["rect_m"][2]) - .02:
                    continue
                if found is None or max(map(abs, move)) < max(map(abs, found[2])):
                    found = n, rise, move
            if not found:
                break
            run.append(found[0])
            step = step or (found[1], found[2])
        if len(run) >= 4:
            used.update(run)
            runs.append(run)
    return runs


def apply(models, houses=None):
    """Replace the stairs of the listed houses; returns how many slabs went into a slope."""
    count = 0
    for model in models:
        way, blocks = model["target"].rsplit("-", 1)[-1], (model.get("params") or {}).get("blocks") or []
        if way not in (HOUSES if houses is None else houses):
            continue
        gone = set()
        for run in _stairs(blocks):
            low, high = blocks[run[0]], blocks[run[-1]]
            t0, t1, d0, d1 = zip(low["rect_m"], high["rect_m"])
            body = {k: v for k, v in low.items() if k != "shape"} | dict(
                shape="loft", axis="y", ends_m=[list(low["rect_m"]), list(high["rect_m"])], caps=[True, True],
                rect_m=[min(t0), max(t1), min(d0), max(d1)], from_m=low["from_m"], to_m=high["to_m"])
            for axis, (a, b) in dict(t=(0, 1), d=(2, 3)).items():      # slabs that move on rather than draw in: a sheet along the slope
                go, end = high["rect_m"][a] - low["rect_m"][a], high["rect_m"][b] - low["rect_m"][b]
                other = [k for k in range(4) if k not in (a, b)]
                if go * end > 0 and min(abs(go), abs(end)) > .9 * max(abs(go), abs(end)) and all(abs(low["rect_m"][k] - high["rect_m"][k]) < .02 for k in other):
                    half, thick = (low["rect_m"][b] - low["rect_m"][a]) / 2, low["to_m"] - low["from_m"]
                    slope = (high["to_m"] - low["to_m"]) / ((go + end) / 2)
                    first, last = min(low["rect_m"][a], high["rect_m"][a]), max(low["rect_m"][b], high["rect_m"][b])
                    tops = [low["to_m"] + slope * (at - low["rect_m"][a] - half) for at in (first, last)]
                    cross = [low["rect_m"][k] for k in other]
                    body.update(axis=axis, ends_m=[[*cross, round(y - thick, 3), round(y, 3)] for y in tops], from_m=round(min(tops) - thick, 3), to_m=round(max(tops), 3))
            blocks[run[0]] = body
            gone.update(run[1:])
        model["params"]["blocks"] = [b for k, b in enumerate(blocks) if k not in gone]
        count += len(gone)
    return count
