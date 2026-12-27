"""Houses of the old streets mended one by one (rounds forty-nine and fifty), before the common rules of dawna_stolarka.py: what those rules cannot tell from an old thing.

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


# Round fifty: gardens, yards and the houses that had kept today's colours -----------------------------------------------------------------------------------------------
BOX_FLOWERS = ("#e9e5da", "#ac5163", "#e7d9dc", "#6e8a4c", "#d17080", "#c09f63")


def _lean_to(t0, t1, d0, d1, low, high, wall, roof, toward):
    """A boarded shed under one slope of old sheet: `high` is where it leans on the house, at its end `toward` ("t0", "t1" or "d1")."""
    flat = lambda y: [t0 - .12, t1 + .12, y - .09, y] if toward == "d1" else [d0 - .12, d1 + .12, y - .09, y]  # noqa: E731
    ends = [flat(high), flat(low)] if toward == "t0" else [flat(low), flat(high)]
    return [dict(rect_m=[t0, t1, d0, d1], from_m=0, to_m=low - .05, color=wall, top=wall, pattern="timber_upright"),
            dict(shape="loft", axis="d" if toward == "d1" else "t", rect_m=[t0 - .12, t1 + (0 if toward == "t1" else .12), d0 - .12, d1 + (0 if toward == "d1" else .12)], from_m=low - .09, to_m=high, ends_m=ends, color=roof, top=roof)]


def partyzantow5(p):
    """A door of boards for the white one at the right end."""
    p = _change(p, lambda b: 11.2 < _rect(b)[0] and _rect(b)[1] < 12.8 and _rect(b)[3] < .02 and .4 < b["from_m"] < 3.2)
    p["blocks"] += _door(F, 12.0, 1.3, .5, 3.1, .06)
    return p


def partyzantow34a(p):
    """A wooden door for the white one, no boxes of flowers and no lantern of today."""
    return _change(p, lambda b: b["color"] in BOX_FLOWERS and b["to_m"] - b["from_m"] < .3, {"#efede6": WOOD, "#dcd9d0": "#6f523f"})


def kopernika7(p):
    """The roof whole again: the fire that opened its right half was of our time."""
    return _change(p, lambda b: b["color"] in ("#383433", "#4f4846") and b["from_m"] > 2.6)


def kopernika35(p):
    """A brown door for the turquoise one."""
    return _change(p, paint={"#4f9a98": WOOD, "#64aeaa": "#6f523f"})


def rajgrodzka15(p):
    """The double door in brown wood."""
    return _change(p, paint={"#dedbd0": WOOD})


def patched(p):
    """The roof without its patches of odd sheet."""
    roof = p["colors"].get("roof")
    return _change(p, lambda b: b.get("shape") == "loft" and b["from_m"] > 2.6 and b["color"] != roof and _rect(b)[1] - _rect(b)[0] < 1.6)


def zygmuntowska17(p):
    """A door in the front, which the old yews of today hide."""
    p = _change(p)
    p["storeys"][0]["bays_t_m"] = [3.4, 9.8]
    p["front"]["doors"] = [dict(t_m=6.6, width_m=1.15, height_m=2.25)]
    return p


def kosciuszki5(p):
    """No hedges and petunias, the pickets unpainted."""
    return _change(p, lambda b: b.get("shape") == "bush", {"#824840": "#766d60"})


def rajgrodzka34(p):
    """No steel rails on either side of the porch."""
    return _change(p, lambda b: b["color"] == "#4f7f5f")


def rajgrodzka58(p):
    """The roof without its patches of odd sheet, the foot in grey stone for pink."""
    p = _change(patched(p), paint={"#c98e84": STONE})
    p["colors"] = dict(p["colors"], plinth=STONE)
    return p


def nowomiejska128(p):
    """The roof without its patches of odd sheet and without bars against snow."""
    return _change(patched(p), lambda b: b["color"] == "#a5603f" and b["from_m"] > 2.7)


def mysliwska13(p):
    """The roof without its patches of odd sheet, the front without the vine."""
    p = _change(patched(p), lambda b: b["color"] in ("#4c7038", "#5a7d3f", "#5f8444", "#547539") and _rect(b)[3] <= 0)
    p["blocks"] += _door(F, 7.9, 1.0, .3, 2.35)                      # the vine hid it
    return p


def wierzbna3(p):
    """A wooden door, no bar against snow, and a boarded wing for the flat annexe with its terrace."""
    p = _change(p, lambda b: b["color"] == "#6f4640" and b["from_m"] > 4.3 or b["color"] in ("#6a6d62", "#c8c9c6", "#4a3a34", "#3c4246", "#a0675c", "#dcdad3"), {"#cfccc3": WOOD})
    p["blocks"] += _lean_to(10.75, 14.2, 3.6, 9.0, 2.1, 2.9, "#75685a", "#6a6256", "t0")
    return p


def nowomiejska72(p):
    """No row of bars against snow along the roof."""
    return _change(p, lambda b: b["color"] == "#7a4a40" and b["from_m"] > 4.3 and b["to_m"] < 4.9)


def warynskiego23(p):
    """No bars against snow on the roof."""
    return _change(p, lambda b: b["color"] == "#4a3d36" and b["from_m"] > 3.9)


def warynskiego17(p):
    """No kerb of concrete before the garden."""
    return _change(p, lambda b: b["color"] == "#aaa59b" and _rect(b)[3] < -4)


def warynskiego55(p):
    """A boarded gable over the porch."""
    p = _change(p)
    p["roofs"][1].update(gable=WOOD, pattern="timber_upright")
    return p


def wioslarska2(p):
    """The lean-to with boards and a sloping roof."""
    p = _change(p, lambda b: b["color"] == "#7e443d")
    p["blocks"] += _lean_to(-1.6, 0, 6.2, 8.6, 1.95, 2.5, "#6a5a48", "#8b8680", "t1")
    return p


def lesna8(p):
    """No shed of today before the house."""
    return _change(p, lambda b: b["color"] == "#b5a892")


def robotnicza5(p):
    """The store at the right end boarded, under a sloping roof."""
    p = _change(p)
    for a in p["annexes"]:
        if a["rect_m"][0] > 10:
            a["height_m"] = 0                                         # open ground for the engine
    p["blocks"] += _lean_to(15.5, 19.4, .9, 2.9, 2.2, 2.9, "#5d4a3c", "#77716a", "d1")
    return p


def partyzantow21(p):
    """No rockery before the house."""
    return _change(p, lambda b: b["color"] in ("#a59a90", "#8d7f78", "#b59a8a", "#9a9088") and _rect(b)[3] < -2.4 and b["to_m"] < 1.2)


def sejny(p):
    """No mast for a flag."""
    return _change(p, lambda b: b["color"] == "#d9d9d6" and b["to_m"] > 7)


def proletariacka2(p):
    """No green wire along the front."""
    return _change(p, lambda b: b["color"] == "#4f9a5a")


HAND = {
    "244872037": rynek30, "1085184675": wojska5, "245867641": wojska24, "245868092": wojska18, "245868881": wojska14, "244868315": wojska2, "244949321": maja27, "245162690": maja30,
    "244870388": rynek11a, "244870387": rynek11b, "1555086835": skorupki2, "245889965": mlynska36, "245889958": mlynska31, "245272605": kilinskiego11, "245946322": kilinskiego18,
    "245946334": kilinskiego25, "245895261": sienkiewicza22, "245895266": sienkiewicza24, "244877266": koscielna22, "245946556": rybacka11, "250105386": zygmuntowska12, "250105365": zygmuntowska16, "247403650": partyzantow6,
    "247405253": partyzantow5, "247404175": partyzantow34a, "247404178": partyzantow34a, "250098897": kopernika7, "250101907": kopernika35, "439610383": rajgrodzka15, "250105392": zygmuntowska17, "250091691": kosciuszki5, "439610193": rajgrodzka34, "440237325": rajgrodzka58, "252113623": patched,
    "440237507": patched, "440237094": mysliwska13, "247012519": wierzbna3, "247014226": nowomiejska72, "439595233": warynskiego23, "439595246": warynskiego17, "440236316": warynskiego55, "247158796": wioslarska2,
    "440039791": lesna8, "440039700": robotnicza5, "247405242": partyzantow21, "1104997337": sejny, "1107489751": proletariacka2, "247029908": nowomiejska128,
}

# What these houses are called today speaks of a fence, a hedge, a roof or a paint that the old view does not have.
NAMES = {
    "439594709": "Beżowy drewniany dom", "439594772": "Szara drewniana chata", "250098897": "Stary drewniany dom w dwóch barwach", "250101907": "Stary drewniany dom", "440236578": "Drewniany dom szczytem do ulicy",
    "237779544": "Niski biały domek", "440237094": "Żółta chałupka", "1107489751": "Niziutki drewniany dom", "440237441": "Szary drewniany domek z gankiem", "439594872": "Drewniany dom", "250098914": "Czerwony drewniany dom",
    "245895266": "Długi parterowy dom", "1191273904": "Drewniany dom pod lasem", "247405242": "Drewniana willa z werandą", "440236307": "Drewniany dom z długim gankiem", "439594884": "Długi niski dom", "247402137": "Dom z lukarną",
    "439595226": "Długi kremowy dom", "440236230": "Biały dom szczytem do ulicy", "440236508": "Domek w czerwonych deskach", "440236620": "Dom w miodowych deskach", "440236948": "Brązowy drewniany dom",
}


def mended(entry):
    """The entry of a house in this list with its own changes."""
    if name := NAMES.get(entry["target"][17:]):
        entry = dict(entry, name=name + entry["name"][entry["name"].index(", "):])
    form = HAND.get(entry["target"][17:])
    if not form:
        return entry
    what = " ".join((form.__doc__ or "").split())
    return dict(entry, params=form(entry["params"]), evidence=entry["evidence"].rstrip() + (f" The old view differs by hand here (guessed after the neighbours): {what[0].lower() + what[1:]}" if what else ""))
