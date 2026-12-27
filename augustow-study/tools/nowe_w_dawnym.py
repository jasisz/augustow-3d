"""Houses judged to be of after the war that the old view shows as old ones, in today's form.

  ../Tyaicoon/.venv/bin/python -I tools/nowe_w_dawnym.py        after tools/dawny.py; lists the offenders and exits 1 when there is one

A house is judged by the notes made when it was looked at: a "looks" record of any street file (not the guesses in bulk, BULK of dates.py) that begins in 1945 or
later, or the sentence "Built, judged by eye only" or "Age, estimated from the looks only" of its entry. Such a house may stand in the old view when a review of it
beside the photographs of 1944 says that it is the same house (REVIEWS of dates.py), or when it is drawn there in an older form."""
import glob
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "tools"))
import dates  # noqa: E402

# Looked at and right as they are, though the notes on today's house are late.
ALLOWED = {
    "440236838": "the long store in Kościuszki stands on its very plan in 1944, boki.before draws it",
    "1106005748": "a log barn, kept for its form",
    "440236809": "a yard wing of old yellow brick, one slope against the wall of its neighbour, as such wings were built",
    "303728338": "the officers' yacht club, its flat roofs shown by photographs of 1935-1938",
    "250105483": "half of a grey pair whose low gabled roof, measured today, lies on the photographs of 1944 with its tall shadow",
    "250105484": "the other half of that pair",
    "289951617": "the water tower of the railway",
}


def judged(evidence):
    """The first year that the entry of today gives by eye, or None."""
    if m := re.search(r"Built, judged[^:]*?between (\d{4}) and \d{4}", evidence):
        return int(m[1])
    if (m := re.search(r"Age, estimated from the looks only: ([^.]*)", evidence)) and not re.search(r"older|pre-19[34]|core|before 19|cannot be ruled out", m[1]):
        found = [int(y) for y in re.findall(r"\b(?:1[89]|20)\d\d\b", m[1])]
        return min(found) if found else None
    return None


def bare(value):
    """A drawing without its colours, the bars of its windows and the fields of its doors: every house of the old view gets those from dawna_stolarka.py."""
    if isinstance(value, dict):
        return {k: bare(v) for k, v in value.items() if k not in ("colors", "color", "bars", "panels", "gable", "top")}
    if isinstance(value, list):
        return [bare(v) for v in value]
    return "" if isinstance(value, str) and value.startswith("#") else value


def body(entry):
    """What makes the shape of a house, without the loose things about it."""
    return entry["recipe"], json.dumps(bare({k: v for k, v in entry["params"].items() if k in ("bodies", "roofs", "roof", "storeys", "front", "eave_m", "shapes")}), sort_keys=True)


def pale(entry):
    """Shown in white: every colour is light and grey."""
    return not any(min(int(c[k:k + 2], 16) for k in (0, 2, 4)) < 0x90 for c in re.findall(r"#([0-9a-fA-F]{6})", json.dumps(entry["params"])))


def modern(entry):
    """What in a drawing cannot be from before the war: a flat or nearly flat roof over two floors, windows wider than they are high by far."""
    p = entry["params"]
    parts = [q for q in p.get("roofs") or (p.get("roof") or {}).get("parts", [])]
    found = []
    if parts and entry["recipe"] in ("town_house", "estate_block"):
        area = lambda q: (q["rect_m"][1] - q["rect_m"][0]) * (q["rect_m"][3] - q["rect_m"][2]) if "rect_m" in q else 1e6  # noqa: E731
        top = max(parts, key=area)
        eave = top.get("eave_m") or p.get("eave_m") or 0
        span = (top["rect_m"][3] - top["rect_m"][2] if top.get("ridge", "parallel") == "parallel" else top["rect_m"][1] - top["rect_m"][0]) if "rect_m" in top else 10
        if eave >= 5.5 and (top["kind"] == "flat" or (top["ridge_m"] - eave) / (span / 2) < .36):
            found.append("a flat or nearly flat roof")
    if any(s.get("width_m", 0) >= 1.7 and s.get("bays_t_m") for s in p.get("storeys") or []):
        found.append("broad panes")
    return found


def offenders():
    late, reviewed = {}, {}
    for path in sorted(glob.glob(str(HERE / "heritage/dates-*.json"))):
        name = Path(path).name
        for way, r in json.loads(Path(path).read_text()).items():
            if name in dates.REVIEWS:
                reviewed[way] = r
            elif name not in dates.BULK and r["how"] == "looks" and (r["built"][0] or 0) >= 1945:
                late[way] = r["built"][0]
    today = {m["target"][17:]: m for m in json.loads((HERE / "architecture.json").read_text()) if m["target"].startswith("building-osm-way-")}
    then = {m["target"][17:]: m for m in json.loads((HERE / "architecture-dawny.json").read_text()) if m["target"].startswith("building-osm-way-")}
    drawn = {w.get("id") for w in ET.parse(HERE / "city/dawny.osm").getroot().iter("way")}
    known = dates.load()
    out = []
    for way in sorted(drawn & (set(late) | set(today))):
        year = max(late.get(way, 0), judged(today[way]["evidence"]) or 0 if way in today else 0)
        r = reviewed.get(way)
        if way in then and way in today and not pale(then[way]) and not year >= 1945 and way not in ALLOWED and known.get(way, {}).get("how") != "register" and body(then[way]) == body(today[way]) and (why := modern(then[way])):
            out.append((way, "no certain date", today[way]["name"] + ": " + ", ".join(why)))         # Kilińskiego 13 stood so: "1920 to 1960" by its looks, a cube with a low roof
            continue
        if way in then and pale(then[way]) and not r:
            continue
        if r and dates.stood(r, 1944) is False:
            if way in then and way in today and body(then[way]) != body(today[way]):               # today's house is new, the old view draws the lost one
                continue
            out.append((way, r["built"][0], "a review says that it is later"))
        elif year >= 1945 and not r and way not in ALLOWED and (way not in then or way not in today or body(then[way]) == body(today[way])):
            out.append((way, year, (today.get(way) or {}).get("name", "no model")))
    return out


if __name__ == "__main__":
    rows = offenders()
    for row in rows:
        print(*row)
    print(len(rows), "houses of after the war in today's form in the old view")
    sys.exit(bool(rows))
