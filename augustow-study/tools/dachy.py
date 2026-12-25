"""Faults of roofs that the models share and that need no photograph, mended after the streets are written: hipped roofs whose slopes cross because
the ridge was laid the wrong way, walls that stand up through the lower slope of their own roof, and the slit between a wall and the attic wall
above it, where the sky showed through."""


def _wide(b):
    return b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]


def _crossed(b):
    return b.get("shape") == "loft" and b.get("ends_m") and any(q[0] > q[1] + .05 for q in b["ends_m"])


def uncross(p):
    """Four slopes drawn one by one meet in a ridge only if it runs along the longer side; where it was given across, they pass through each other.
    Such a set becomes one roof over the same eaves and up to the same height."""
    blocks, done = p.get("blocks") or [], 0
    while bad := next((b for b in blocks if _crossed(b)), None):
        twins = [b for b in blocks if b.get("shape") == "loft" and b["color"] == bad["color"] and abs(b["from_m"] - bad["from_m"]) < .02 and abs(b["to_m"] - bad["to_m"]) < .02]
        t0, t1 = min(b["rect_m"][0] for b in twins), max(b["rect_m"][1] for b in twins)
        d0, d1 = min(b["rect_m"][2] for b in twins), max(b["rect_m"][3] for b in twins)
        w, d = t1 - t0, d1 - d0
        in_ = min(w, d) / 2
        ridge = [[t0 + in_, (d0 + d1) / 2], [t1 - in_, (d0 + d1) / 2]] if w > d else [[(t0 + t1) / 2, d0 + in_], [(t0 + t1) / 2, d1 - in_]]
        if abs(w - d) < .3:                                                # over a square the slopes meet nearly in a point
            ridge = [[(t0 + t1) / 2 - .05, (d0 + d1) / 2], [(t0 + t1) / 2 + .05, (d0 + d1) / 2]]
        low = bad["from_m"]
        roof = dict(rect_m=[round(v, 3) for v in (t0, t1, d0, d1)], from_m=low, to_m=bad["to_m"], shape="tent", plan_m=[[t0, d0], [t1, d0], [t1, d1], [t0, d1]],
                    ridge_m=[[round(v, 3) for v in q] for q in ridge], color=bad["color"], top=bad.get("top", bad["color"]))
        at = next(k for k, b in enumerate(blocks) if b is bad)
        blocks[at] = roof
        blocks[:] = [b for b in blocks if b is roof or not any(b is q for q in twins)]
        done += 1
    return done


def _attic(p):
    """The wall-coloured attic walls that stand on the body of the house."""
    skin = {p["colors"].get(k) for k in ("wall", "gable", "side")}
    return [b for b in p.get("blocks") or [] if b.get("shape") == "loft" and b.get("ends_m") and b["color"] in skin and _wide(b)[0] * _wide(b)[1] > 8]


def lower(p):
    """The body ends below the lowest edge of the slopes over it; the attic walls reach down to it."""
    attic = _attic(p)
    drop = [q[2] - q[3] for b in attic for q in b["ends_m"]]
    if not drop or max(drop) < .1:
        return 0
    eave = round(min(q[3] for b in attic for q in b["ends_m"]) - .02, 3)
    was = p["eave_m"]
    p["eave_m"] = eave
    for part in (p.get("roof") or {}).get("parts", []):
        if part.get("kind") == "flat":
            part["ridge_m"] = round(part["ridge_m"] - was + eave, 3)
    for b in attic:
        b["ends_m"] = [[q[0], q[1], min(q[2], eave - .02), q[3]] for q in b["ends_m"]]
        b["from_m"] = min(b["from_m"], round(eave - .02, 3))
    return 1


def close(p, most=1.05):
    """Attic walls that began a little above the body come down to it."""
    done = 0
    for b in _attic(p):
        gap = min(q[2] for q in b["ends_m"]) - p["eave_m"]
        if .015 < gap <= most:
            down = round(p["eave_m"] - .02, 3)
            b["ends_m"] = [[q[0], q[1], down, q[3]] for q in b["ends_m"]]
            b["from_m"] = down
            done = 1
    return done


def apply(entries):
    count = dict(crossed=0, lowered=0, closed=0)
    for e in entries:
        p = e["params"]
        count["crossed"] += bool(uncross(p))
        if e["recipe"] == "town_house" and "eave_m" in p:
            count["lowered"] += lower(p)
            count["closed"] += close(p)
    return count
