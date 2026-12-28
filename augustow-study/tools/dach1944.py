"""Buildings of today put back into the old view, or taken out of it, after the places were looked at again on the aerial photographs of October 1944 (round 53).

Every judgement, also "not there" and "cannot tell", is in heritage/sprawdzone-dach1944.json, so that no place is looked at twice; what it means for the date is in
heritage/dates-dach1944.json. The first note of many of these houses, "no roof" or "open ground", came from a measure of contrast, which took a dark slope for earth
and a roof some metres off its outline for a neighbour's."""
import json
from pathlib import Path

import kwasna
import powojenne

_HERITAGE = Path(__file__).resolve().parents[1] / "heritage"
_DONE = {way: r["done"] for way, r in json.loads((_HERITAGE / "sprawdzone-dach1944.json").read_text())["buildings"].items() if "done" in r}
BACK = {way for way, done in _DONE.items() if done.startswith("put back")}
WHITE = {way for way, done in _DONE.items() if done == "put back, in white"}         # a roof of this plan stood, the house of today is newer, rebuilt or seen from no street
GONE = {way for way, done in _DONE.items() if done == "taken out"}
# Lost roofs of the surveys of 1944 read from the very roofs of these houses; the plans of the surveys lie up to ten metres off there.
SAME_ROOF = {"H030", "H054", "H118", "H126", "H146", "B34", "B119", "B124", "B128", "B162", "B174", "B178", "B186", "B196", "R05", "R06", "R17", "R42", "R106"}
# Lost houses that such a plan pushed onto one that is here again: moved onto their own roofs (metres east and north).
MOVED = {"B26": (-1, 1), "B161": (0, 9), "B195": (-3, 9), "L28": (5, 4)}


def _without(p, late):
    return dict(p, blocks=[b for b in p.get("blocks", []) if not late(b)])


def nadrzeczna47(p):
    """Pairs of narrow windows for the broad panes, no windows in the roof."""
    return _without(powojenne.slim(p), lambda b: b["to_m"] > 4)


def zygmuntowska59(p):
    """Without the lean-to under striped sheet and the globe lamps before the house."""
    return _without(p, lambda b: b["rect_m"][2] <= -.95)


def bystra13(p):
    """Without the fence between concrete posts."""
    return _without(p, lambda b: b["rect_m"][3] < -2.2)


def gajowa1(p):
    """The shed at its side in dark boards for the red ones."""
    return dict(p, bodies=[dict(b, color="#5b4a40") if b["rect_m"][0] < 0 else b for b in p["bodies"]])


def zygmuntowska66(p):
    """Without the row of low posts, left alone once the hedge between them is gone."""
    return _without(p, lambda b: b["rect_m"][3] < -1.2 and b.get("shape") != "bush")


BEFORE = {
    "247161232": (lambda p: dict(p, blocks=[dict(b, to_m=2.2) if b["to_m"] == 1.9 else b for b in p["blocks"]]), None, "In the old view the porch of boards stands 30 cm higher, so that its top does not fall in with the yard fence that runs up to it. Today: "),
    "250081598": (kwasna.przed3, None, "The old view has it as a low timber house, without the fields of slanting boards and the storey over its garden wing, both of our time by their look; this is a guess. Today: "),
    "250115284": (zygmuntowska66, None, "The old view leaves out the low posts of today's garden. Today: "),
    "244854922": (nadrzeczna47, None, "The old view has pairs of narrow windows for the broad panes of today, a guess after the neighbours, and none in the roof. Today: "),
    "250105484": (zygmuntowska59, None, "The old view leaves out the lean-to under striped sheet and the lamps before the house. Today: "),
    "440236234": (bystra13, None, "The old view leaves out the fence between concrete posts. Today: "),
    "439594671": (gajowa1, None, "The old view gives the shed at the side dark boards, a guess. Today: "),
}
