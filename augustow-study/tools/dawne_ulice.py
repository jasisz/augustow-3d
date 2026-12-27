"""Houses of the old streets mended one by one (round forty-nine), before the common rules of dawna_stolarka.py: what those rules cannot tell from an old thing.

Each was looked at from the street in the old view. Plan, floors and the places of the openings stay as measured; what takes the place of a garage, a shop window
or a wall of ivy is a guess after the neighbours."""
import copy

from dawna_stolarka import SASH as SASH_WHITE, WOOD
from dawne_fronty import F, _sash
from schematy11 import on

STONE, SURROUND = "#a39c8f", "#d9d2c2"


def _change(params, drop=lambda b: False, paint=(), **more):
    """A copy without some blocks and with some colours exchanged."""
    p, paint = copy.deepcopy(params), dict(paint)
    p["blocks"] = [dict(b, color=paint.get(b.get("color"), b.get("color")), **({"top": paint.get(b["top"], b["top"])} if "top" in b else {})) for b in p.get("blocks") or [] if not drop(b)]
    p.update(more)
    return p


def _rect(b):
    return b.get("rect_m") or [0, 0, 0, 0]


def _door(line, t, wide, low, high, out=.05):
    return [on(line, t - wide / 2 - .1, t + wide / 2 + .1, low, high + .1, SURROUND, out=out), on(line, t - wide / 2, t + wide / 2, low, high, WOOD, out=out + .02)]


def rynek30(p):
    """The right house: a boarded gate for the garage, two windows for the glass beside it; the left one: a pair of windows for the shop pane."""
    p = _change(p, paint={"#5c6a66": "#34302e", "#92564a": STONE})
    stacks = [s for s in p["stacks"] if not (s["side"] == "front" and s["at_m"] in (4.9, 8.9, 10.9, 12.2) and s.get("sill_m", 0) < 4)]
    window = dict(side="front", sill_m=1.1, height_m=1.8, width_m=1.0)
    p["stacks"] = stacks + [dict(window, at_m=4.45), dict(window, at_m=5.95), dict(side="front", at_m=8.6, kind="gate", width_m=2.3, height_m=2.8, sill_m=.1), dict(window, at_m=11.0), dict(window, at_m=12.8)]
    return p


def wojska5(p):
    """A boarded gate for the steel grille."""
    return _change(p, lambda b: b["color"] == "#4a4d51")


def wojska24(p):
    """No row of concrete blocks before the house."""
    return _change(p, lambda b: _rect(b)[3] < -1.5)


def wojska18(p):
    """One roof of old tiles over both halves."""
    p = _change(p)
    for part in p["roof"]["parts"]:
        part["color"] = "#764b3e"
    return p


def wojska14(p):
    """Two windows for the broad one over the balcony."""
    p = _change(p)
    p["front"]["gables"][0]["window"] = dict(width_m=.95, height_m=1.6, sill_m=4.2, count=2, spacing_m=1.45)
    return p


def wojska2(p):
    """Iron rails and wooden doors, brick chimneys, no flowers in boxes and no cables or gutters in graphite."""
    p = _change(p, lambda b: b.get("shape") == "panel" and 16.2 < _rect(b)[0] and _rect(b)[1] < 17.5 and .7 < b["from_m"] < 3.2 and b["to_m"] < 3.3)
    p["blocks"] += _door(F, 16.82, 1.1, .75, 3.1, .06)
    return _change(p, lambda b: b.get("shape") == "bush", {"#8a8d90": "#34302e", "#6f6c70": WOOD, "#4e4c50": "#3f2f25", "#33383c": "#9c5f4a", "#3a4046": "#5d5851", "#2f3337": "#6f6a63", "#3a3e42": "#8d8a84", "#454b51": "#6f6a63"})


def maja27(p):
    """The two left axes like the two right ones, for the shop pane, its tiles and its awning."""
    p = _change(p, lambda b: b["to_m"] < 3.7)
    p["storeys"][0]["bays_t_m"] = [1.5, 3.9, *p["storeys"][0]["bays_t_m"]]
    return p


def maja30(p):
    """Without the flat room that was put on the roof."""
    return _change(p, lambda b: _rect(b) == [6.3, 12.8, 2.8, 8.4])


def rynek11a(p):
    """No striped barriers; one plaster for the band of clay red."""
    return _change(p, lambda b: _rect(b)[3] < -1.2, {"#b9674a": "#dd9a5c", "#a5533f": STONE})


def rynek11b(p):
    return _change(p, paint={"#a5533f": "#8c877c", "#c98a68": "#b09a7e"})


def skorupki2(p):
    """Glass for the boards nailed over two windows."""
    return _change(p, lambda b: b["color"] == "#cdb98a")


def mlynska36(p):
    """Glass for the grey sheets in the windows, wood for the blue plastic of the cellar and the door, stone steps."""
    p = _change(p, lambda b: _rect(b)[0] > 1.1 and _rect(b)[1] < 2.7 and _rect(b)[3] < .1 and b["color"] in ("#2f55a5", "#4a555b") and 1 <= b["from_m"] < 4.2)
    p["blocks"] += _door(F, 1.9, 1.2, 1.0, 3.35, .11) + _sash(((0, -.1), (12, -.1)), 1.9, 1.2, 3.5, 4.05)
    return _change(p, paint={"#c6c7c8": "#4d575c", "#2f55a5": SASH_WHITE, "#2f4a78": SASH_WHITE, "#3c3b3c": STONE})


def mlynska31(p):
    """The old sheet of the left half on both halves of the roof."""
    return _change(p, paint={"#8fa4b3": "#8d8a84"})


def kilinskiego11(p):
    """A boarded porch for the blue sheets, no number plate, a stone foot for the blocks of concrete."""
    return _change(p, lambda b: b["color"] == "#33479a", {"#5f86bd": "#7a6a55", "#c9c6be": STONE})


def kilinskiego18(p):
    """No bars against snow and no steel flues on the roof."""
    return _change(p, lambda b: b["color"] in ("#55595c", "#5a5f62"), {"#b9b4bd": SASH_WHITE})


def kilinskiego25(p):
    """The porch with white frames and a boarded door, for blue frames and a white leaf."""
    return _change(p, paint={"#8fa0ad": SASH_WHITE, "#eeede9": WOOD})


def sienkiewicza22(p):
    """A boarded door for the steel one with its four strips of glass."""
    return _change(p, lambda b: b["color"] == "#c9ccce", {"#5d646b": WOOD})


def sienkiewicza24(p):
    """The house without the creeper that covers it today: nobody has seen its front, so it has the ordinary one, windows and two doors in plain plaster."""
    green, wall = ("#4d6a35", "#466130", "#557239"), "#d3c7ab"
    p = _change(p, lambda b: b["color"] in green)
    p["bodies"] = [dict(b, color=wall) if b.get("color") in green else b for b in p["bodies"]]
    p["colors"] = dict(p["colors"], wall=wall, trim=wall, side=wall)
    line = ((0, .1), (17.6, .1))
    p["blocks"] += [c for t in (1.8, 4.2, 8.9, 12.7, 16.2) for c in _sash(line, t, 1.0, 1.0, 2.35)] + _door(line, 6.6, 1.05, .12, 2.25) + _door(line, 14.4, 1.05, .12, 2.25)
    return p


def rybacka11(p):
    """No satellite dish on the wall."""
    return _change(p, lambda b: b.get("shape") == "panel" and b["color"] == "#d8d8d4")


def koscielna22(p):
    """The roof without the patches of odd sheet."""
    return _change(p, lambda b: b.get("shape") == "loft" and b["color"] in ("#98999a", "#c0b9ac", "#8f6450", "#8d5c46"))


def zygmuntowska12(p):
    """No clipped thujas and no fence of red laths."""
    return _change(p, lambda b: _rect(b)[3] < -.8)


def zygmuntowska16(p):
    return _change(p, lambda b: b["color"] == "#9d5651")


def partyzantow6(p):
    """No hedge of thujas behind a steel fence."""
    return _change(p, lambda b: _rect(b)[3] < -3.4)


HAND = {
    "244872037": rynek30, "1085184675": wojska5, "245867641": wojska24, "245868092": wojska18, "245868881": wojska14, "244868315": wojska2, "244949321": maja27, "245162690": maja30,
    "244870388": rynek11a, "244870387": rynek11b, "1555086835": skorupki2, "245889965": mlynska36, "245889958": mlynska31, "245272605": kilinskiego11, "245946322": kilinskiego18,
    "245946334": kilinskiego25, "245895261": sienkiewicza22, "245895266": sienkiewicza24, "244877266": koscielna22, "245946556": rybacka11, "250105386": zygmuntowska12, "250105365": zygmuntowska16, "247403650": partyzantow6,
}


def mended(entry):
    """The entry of a house in this list with its own changes."""
    form = HAND.get(entry["target"][17:])
    if not form:
        return entry
    what = " ".join((form.__doc__ or "").split())
    return dict(entry, params=form(entry["params"]), evidence=entry["evidence"].rstrip() + (f" The old view differs by hand here (guessed after the neighbours): {what[0].lower() + what[1:]}" if what else ""))
