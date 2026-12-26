"""Blocks of a hand-laid model that lie in one plane with their neighbour, or a centimetre before it, and that the engine cannot settle by itself: strips three or
four centimetres wide are too narrow to be cut out of the plate behind them (harness/model_overlaps.py leaves the plate running two centimetres under every edge), and
a post, a rail or an arch that ends exactly in the face of a wall belongs to both. Each of them is moved by a centimetre or two, which nobody can see."""


def _sides(b, by, *sides):
    r = list(b["rect_m"])
    for s in sides:
        k = ("t0", "t1", "d0", "d1").index(s)
        r[k] = round(r[k] + (by if k % 2 else -by), 4)
    b["rect_m"] = r


def out(*sides, by=.012):
    """Push the named faces outwards (a negative measure draws them in)."""
    return lambda b: _sides(b, by, *sides)


def every(b):
    """The two broad faces and the ends of a thin strip, whichever way it looks."""
    _sides(b, .012, "t0", "t1", "d0", "d1")


def run_on(b):
    """The far end of a piece laid across the front goes into the wall, not just up to it."""
    b["ends_m"] = [[q[0], .03, *q[2:]] for q in b["ends_m"]]
    b["rect_m"] = [*b["rect_m"][:3], .03]


def reach(by=.015):
    def push(b):
        b["reach_m"] = [b["reach_m"][0], round(b["reach_m"][1] + by, 4)]
    return push


def off(by=.04):
    """The near face of a plate steps away from the line."""
    def draw(b):
        b["reach_m"] = [round(b["reach_m"][0] + by, 4), b["reach_m"][1]]
    return draw


def top(by):
    def lower(b):
        b["to_m"] = round(b["to_m"] + by, 4)
        if "ends_m" in b:
            b["ends_m"] = [[*q[:3], round(q[3] + by, 4)] for q in b["ends_m"]]
    return lower


def under(by):
    def lift(b):
        b["ends_m"] = [[*q[:2], round(q[2] + by, 4), q[3]] for q in b["ends_m"]]
        b["from_m"] = min(q[2] for q in b["ends_m"])
    return lift


def _thin(b):
    return b["rect_m"][3] - b["rect_m"][2] < .015


def _at(k, v):
    return lambda b: abs(b["rect_m"][k] - v) < .0015


def _panel(b):
    return b.get("shape") == "panel" and "reach_m" in b


def _loft(b):
    return b.get("shape") == "loft"


# building: [(colour, which of the blocks of that colour, what is done to them)]
STEPS = {
    "1029015188": [("#655f5b", _thin, out("d0", "d1"))],
    "1085122162": [("#5a5f66", _thin, out("d0", "d1"))],
    "1104997327": [("#c9924f", _at(1, 9.16), out("t1"))],
    "1126997496": [("#4c3834", lambda b: _at(2, -.05)(b) and b["to_m"] == .75, out("d1", by=.03))],
    "1106006175": [("#5a5f66", _at(2, .54), out("d0"))],
    "1135268676": [("#8fa3a8", _at(2, .27), out("d0"))],
    "1191273902": [("#a9c0bb", lambda b: _at(2, 15.144)(b) and b["rect_m"][1] - b["rect_m"][0] < .1, out("d0", by=-.015)), ("#a9c0bb", lambda b: _at(2, 15.144)(b) and b["rect_m"][1] - b["rect_m"][0] > 1, out("d0"))],
    "198312071": [("#4c1f1b", lambda b: abs(b["to_m"] - 2.72) < .001, top(-.03))],
    "217424479": [("#6f6d69", _panel, reach())],
    "232511169": [(color, lambda b: min(b["rect_m"][1] - b["rect_m"][0], b["rect_m"][3] - b["rect_m"][2]) < .065 and (b["to_m"] - b["from_m"] < .05 or b["to_m"] > 4), every) for color in ("#8f9397", "#9b9fa3", "#7f9fae")],
    "244856036": [("#834840", _at(2, 1.34), out("d0"))],
    "244913029": [("#a3afb4", lambda b: _loft(b) and _at(3, 11.55)(b), out("d1", by=-.02))],
    "244949309": [("#a3a9ad", lambda b: _panel(b) and b["to_m"] == 4.6, reach(.02))],
    "250115287": [("#d5d5d2", lambda b: _loft(b) and _at(3, 0)(b), out("d1", by=.03))],
    "247404175": [("#efede6", _at(2, -.16), out("d1", by=.03))],
    "440237221": [("#5a3b35", _at(3, 0), out("d1", by=.03))],
    "440237494": [(color, _at(3, 0), out("d1", by=.03)) for color in ("#8d5c49", "#4d5a62", "#f1efe8")],
    "245843254": [("#d68e4a", lambda b: _panel(b) and abs(b["reach_m"][0] - 1.12) < .001, off())],
    "245946819": [("#c9c2b5", lambda b: b["to_m"] - b["from_m"] < .05, out("t0", "t1", "d0"))],
    "247160401": [("#532224", _thin, out("d0", "d1"))],
    "247405523": [("#6f7a86", _at(2, 2.15), out("d0"))],
    "247405539": [("#c9a84c", _at(2, -.05), out("d0"))],
    "247405526": [("#4a3026", lambda b: _at(2, 2.74)(b) and b["to_m"] == 3.5, out("d0", by=.015))],
    "247407867": [("#f1efe8", _panel, reach())],
    "247407873": [("#b9b8b2", _panel, reach())],
    "248213784": [("#a4815e", _at(3, 0), run_on)],
    "244389007": [("#54403d", _at(2, -5.55), out("d0"))],
    "896795266": [("#26262a", _panel, reach())],
    "439594675": [("#ac8857", _at(2, 2.14), out("d0"))],
    "439594853": [("#e3dfc0", _at(1, 3.95), out("t1", by=-.02))],
    "439609644": [("#e2cf98", lambda b: _loft(b) and abs(b["to_m"] - 10.05) < .001, top(-.012))],
    "440039809": [("#855f45", _at(2, -.14), out("d0"))],
    "440039708": [("#784c43", lambda b: _panel(b) and b.get("pattern"), reach())],
    "440042665": [("#8b5746", _thin, out("d0", "d1"))],
    "440050003": [("#cdbca8", lambda b: _loft(b) and b["from_m"] == 2.55, under(.03))],
    "440236298": [("#c2a674", _at(0, 15.99), out("t0", by=.02))],
    "440237240": [("#9a958c", lambda b: abs(b["to_m"] - .25) < .001, top(-.035))],
    "440237470": [("#cdc6ba", lambda b: _loft(b) and _at(2, -.96)(b), under(.02))],
}


def apply(entries):
    moved = 0
    for e in entries:
        for color, which, step in STEPS.get(e["target"].rsplit("-", 1)[-1], ()):
            found = [b for b in e["params"].get("blocks") or [] if b["color"] == color and which(b)]
            for b in found:
                step(b)
            moved += len(found)
    return moved
