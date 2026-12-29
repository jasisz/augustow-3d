"""Round 62: roofs and heights corrected by the surface model of 13 May 2025, each one looked at on Street View first.

heritage/roofs-2025.json, one house a line, way -> name, `was` and `now` (mean difference from the surface model in metres) and one of
  shape: arguments of wysokosci.reshape() (town houses); parts given as numbers are the old parts, only lifted or stretched;
         dormers: numbers of the dormers that stay (beside shape);
         shift: blocks whose middle lies in (t0, t1, d0, d1, low, high) go by (along, back, up) before the rest, all or those of one shape; facades in shape: the side walls anew;
         low: windows of the upper rows that end above this height are taken away (a storey the house does not have);
  steps: steps of bryly.apply() (blocks and other houses put together of bodies), and here also
         ("move", rect, low, high, east): windows and the like whose middle lies in rect and between the two heights go `east` metres along the front;
  roof:  arguments of bryly.roof(): drawn by hand.
free (with any of them): what stands farther before the front than this stays as it was: fences, hedges, a well.
"cornices" there: how far the cornice lies under the eave where the wall runs outside the edge of the roof, so that the formula of wysokosci.tuck() is not enough.
Outlines that stood beside their roofs are moved in outlines-seen.json, as before."""
import json
from copy import deepcopy
from pathlib import Path

import bryly
import wysokosci

_read = json.loads((Path(__file__).resolve().parents[1] / "heritage/roofs-2025.json").read_text())
HOUSES, CORNICES = _read["houses"], _read["cornices"]
FLICKER = {   # faces of two colours that lay on or within a centimetre of each other: list, what the piece looks like, what changes (rect_m: None stays; lift: metres added to every height)
    "405417892": [("roofs", {"ridge": "perpendicular"}, {"rect_m": [None, None, None, 22.13]})],   # aleja Wyszyńskiego 3A: the sheet over the walls ended in the plane of the gable
    "992537716": [("roofs", {"ridge": "perpendicular"}, {"rect_m": [None, None, None, 22.53]})],   # Pensjonat nad portem
    "303728338": [("blocks", {"color": "#b5aea3", "shape": "column", "to_m": 5.12}, {"to_m": 5.16}),   # Oficerski Yacht Club: posts of the tower
                  ("blocks", {"color": "#b5aea3", "shape": "column", "to_m": 7.58}, {"to_m": 7.62})],
    "245946332": [("blocks", {"color": "#c9c8c3", "rect_m": [8.5, 11.0, -9.08, -9.06]}, {"rect_m": [None, None, -9.11, None]})],   # ulica Kilińskiego 21: the rail of the garage door
    "252115470": [("blocks", {"color": "#a5353a", "shape": "loft"}, {"lift": .04})],   # ulica Rajgrodzka 74: the edge of the tent roof
    "439609751": [("blocks", {"color": "#965648", "pattern": "brick", "from_m": 4.84}, {"rect_m": [4.13, None, None, None]})],   # ulica Szkolna: chimney and batten
    "247406567": [("blocks", {"color": "#54372c", "pattern": "brick", "from_m": 7.41}, {"rect_m": [None, 5.67, None, None]})],   # ulica Zacisze 7: the same
    "247405549": [("blocks", {"color": "#b58a62", "rect_m": [1.6, 11.7, 0, 8.1]}, {"rect_m": [1.63, 11.67, .03, 8.07]})],   # ulica Sosnowa 7: smooth filling behind the brick
    "440042781": [("blocks", {"rect_m": [4.5, 8.1, 0.12, 1.75]}, {"to_m": 3.4})],   # ulica Tartaczna: the glazed bays showed through the lower roof
    "440042813": [("blocks", {"rect_m": [4.5, 7.9, 0.12, 1.75]}, {"to_m": 3.4})],
    "440042787": [("blocks", {"rect_m": [1.2, 5.2, 0.12, 1.75], "to_m": 3.5}, {"to_m": 3.4})],
    "252113651": [("blocks", {"rect_m": [2.8, 6.9, -0.35, 1.6]}, {"to_m": 3.24})],   # ulica Wiejska: the wall stood above the roof of the porch
    "244949308": [("blocks", {"color": "#4c6273", "shape": "sphere"}, {"rect_m": [None, None, -.46, .74]})],   # ulica 3 Maja 13: the glass ball in its frame
}


def _low(params, top):
    fits = lambda row: row["sill_m"] + row["height_m"] < top  # noqa: E731
    params["storeys"] = [row for row in params.get("storeys") or [] if fits(row)]
    quiet = params.get("quiet_sides") or {}
    if quiet.get("levels"):
        quiet["levels"] = [row for row in quiet["levels"] if fits(row)]


def _apart(params, code):
    done = 0
    for key, looks, change in FLICKER.get(code, ()):
        for piece in params[key]:
            if all(piece.get(k) == v for k, v in looks.items()):
                if "lift" in change:
                    for k in ("from_m", "to_m"):
                        piece[k] = round(piece[k] + change["lift"], 3)
                    piece["ends_m"] = [[a, b, round(low + change["lift"], 3), round(high + change["lift"], 3)] for a, b, low, high in piece["ends_m"]]
                for k, v in change.items():
                    if k == "rect_m":
                        piece[k] = [old if new is None else new for old, new in zip(piece[k], v)]
                    elif k != "lift":
                        piece[k] = v
                done += 1
    return done


def apply(models, houses=None):
    """Give every listed house its measured roof; returns how many."""
    done = 0
    for model in models:
        code = model["target"].rsplit("-", 1)[-1]
        if code in FLICKER:
            model["params"] = deepcopy(model["params"])
            if not _apart(model["params"], code):
                print("round 62: nothing to part at", code)
        how = (HOUSES if houses is None else houses).get(code)
        if not how or model["recipe"] not in ("town_house", "estate_block"):
            continue
        said = model["evidence"]
        stand = [b for b in model["params"].get("blocks") or [] if "free" in how and b["rect_m"][3] <= how["free"]]   # fences, hedges and wells do not grow with the house
        if stand:
            model["params"] = {**model["params"], "blocks": [b for b in model["params"]["blocks"] if b not in stand]}
        if "steps" in how:
            bryly.apply([model], {code: [step for step in how["steps"] if step[0] != "move"]})
            for _, (t0, t1, d0, d1), low, high, east in (step for step in how["steps"] if step[0] == "move"):
                for b in model["params"]["blocks"]:
                    r = b["rect_m"]
                    if t0 <= (r[0] + r[1]) / 2 <= t1 and d0 <= (r[2] + r[3]) / 2 <= d1 and low <= (b["from_m"] + b["to_m"]) / 2 <= high:
                        b["rect_m"] = [round(r[0] + east, 3), round(r[1] + east, 3), *r[2:]]
        elif "roof" in how:
            bryly.roof(model, **deepcopy(how["roof"]))
        else:
            shape = deepcopy(how["shape"])
            low = how.get("low") or shape.pop("low", None)
            facades = shape.pop("facades", None)
            if how.get("shift"):
                model["params"] = deepcopy(model["params"])
            for (t0, t1, d0, d1, y0, y1), by, *kind in how.get("shift", ()):
                for b in model["params"]["blocks"]:
                    r = b["rect_m"]
                    if t0 <= (r[0] + r[1]) / 2 <= t1 and d0 <= (r[2] + r[3]) / 2 <= d1 and y0 <= (b["from_m"] + b["to_m"]) / 2 <= y1 and (not kind or b.get("shape") == kind[0]):
                        b.update(rect_m=[round(v + by[n // 2], 3) for n, v in enumerate(r)], from_m=round(b["from_m"] + by[2], 3), to_m=round(b["to_m"] + by[2], 3))
            wysokosci.reshape(model, **shape)
            if "dormers" in how:
                model["params"]["roof"]["dormers"] = [d for n, d in enumerate(model["params"]["roof"]["dormers"]) if n in how["dormers"]]
            if facades:
                model["params"]["facades"] = facades
            if low:
                _low(model["params"], low)
            wysokosci.tuck(model["params"])
        if stand:
            model["params"]["blocks"] += deepcopy(stand)
        model["evidence"] = f"{said} The roof was set again by the surface model of 2025 after a look at Street View (round 62)."
        done += 1
    return done


def cornices(models):
    """The cornices the formula left above the tiles; after bryly.cornices()."""
    done = 0
    for model in models:
        under = CORNICES.get(model["target"].rsplit("-", 1)[-1])
        have = model["params"].get("cornice") or {}
        if under and 0 < have.get("under_m", 0) < under:
            model["params"]["cornice"] = {**have, "under_m": under}
            done += 1
    return done


# Drawings whose pieces lie in the plane of the wall and count on that skin.
SKIN = set("252118564 250100616 250100615 248212760 252118566 252118575 245272741 252118559 245481818 247402138".split())


def flush(models):
    """Side walls painted like the front need no second skin: it stands 2 cm out of the wall up to the eave, where the tiles already lie lower, and drew a thin line along the roof."""
    done = 0
    for model in models:
        p = model["params"]
        if model["recipe"] != "town_house" or model["target"].rsplit("-", 1)[-1] in SKIN or p.get("ground_m") or p["colors"].get("side") is None or p["colors"]["side"] != p["colors"].get("wall"):
            continue
        for q in (p.get("roof") or {}).get("parts") or []:
            r = q.get("rect_m")
            if r and q.get("ridge_m"):
                across = r[3] - r[2] if q.get("ridge", "parallel") == "parallel" else r[1] - r[0]
                if q["ridge_m"] - q.get("eave_m", p["eave_m"]) > .25 * across / 2:
                    p["colors"] = {k: v for k, v in p["colors"].items() if k != "side"}
                    done += 1
                    break
    return done
