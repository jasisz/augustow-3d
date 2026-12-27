#!/usr/bin/env python3
"""When each building stood, as ranges: the base for the old view and for a possible timeline.

heritage/dates.json maps a building to {"built": [earliest, latest], "gone"?: [earliest, latest], "how", "note"?}.
A year may be null when that end is open. "how" says what the range rests on, strongest first:
  register  the heritage register or another written source
  photo     a dated photograph, postcard or plan
  aerial    the aerial photograph of 30 October 1944
  told      local knowledge, told to this project
  looks     judged by eye from the form of the house; the weakest, and always wide
One exception to that order: a roof of 1944 on the plan of a house whose own look is of after the war was an earlier house. Only a review of both (REVIEWS) may say
that the two are the same.
Keys are OpenStreetMap way numbers; lost buildings have names of their own.

  python3 -I tools/dates.py            rebuild what the heritage list and the aerial give, then show the totals
A record with a stronger "how" is never replaced by a weaker one. Streets are judged in JUDGED files: heritage/dates-*.json.
"""

import glob
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
STORE = HERE / "heritage/dates.json"
RANK = ("looks", "told", "aerial", "photo", "register")
REVIEWS = ("dates-gpr.json", "dates-powojenne.json", "dates-dach1944.json")      # the houses of today compared one by one with the photographs of 1944: these speak last
BULK = ("dates-later.json", "dates-dachy.json")             # guesses made for many buildings at once, by size and by a measure of contrast
CENTURY = {"XVI": 1500, "XVII": 1600, "XVIII": 1700, "XIX": 1800, "XX": 1900, "XXI": 2000}


def years(text):
    """The range a Polish dating states: "1926-1927", "ok. 1908", "pocz. XX w.", "l. 30. XX w.", "2 poł. XIX w.", "XIX/XX w."."""
    text = (text or "").strip()
    if found := [int(y) for y in re.findall(r"1[5-9]\d\d|20\d\d", text)]:
        loose = 5 if re.search(r"ok\.|około", text) else 0
        if re.search(r"\bpo ", text) and len(found) == 1:
            return [found[0], None]
        if re.search(r"\bprzed ", text) and len(found) == 1:
            return [None, found[0]]
        return [min(found) - loose, max(found) + loose]
    if m := re.fullmatch(r"(.*\b(?:X[VI]*X?|XVI+)\b.*?)\s*[/-]\s*(\w.*)", text):      # two datings joined: from the first to the last
        parts = [years(m[1] if "w." in m[1] else m[1] + " w."), years(m[2])]
        if re.fullmatch(r"X[VIX]*", m[1]) and "/" in text and m[2].split()[0] in CENTURY:     # "XIX/XX w.": the turn of a century
            turn = CENTURY[m[2].split()[0]]
            return [turn - 10, turn + 10]
        if all(parts):
            return [parts[0][0], parts[1][1]]
    if m := re.search(r"\b(X[VIX]*)\s*/\s*(X[VIX]*)\b", text):
        return [CENTURY[m[2]] - 10, CENTURY[m[2]] + 10] if m[2] in CENTURY else None
    m = re.search(r"\b(XXI|XX|XIX|XVIII|XVII|XVI)\b", text)
    if not m:
        return None
    start = CENTURY[m[1]]
    if d := re.search(r"(?:l\.|lata|lat)\s*(\d0)", text):
        if re.search(r"koniec", text):
            return [start + int(d[1]) + 5, start + int(d[1]) + 10]
        return [start + int(d[1]), start + int(d[1]) + 9]
    for pattern, a, b in ((r"pocz", 0, 15), (r"\bk\.|koniec", 85, 100), (r"1\.?\s*ćw", 0, 25), (r"1\.?\s*poł|I poł", 0, 50), (r"2\.?\s*poł|II poł", 50, 100), (r"\bpoł", 40, 60)):
        if re.search(pattern, text):
            return [start + a, start + b]
    return [start, start + 100]


def load():
    return json.loads(STORE.read_text()) if STORE.exists() else {}


def merge(store, key, record):
    have = store.get(key)
    if record.get("corrects"):                                    # the register entry was matched to the wrong house
        store[key] = record
        return
    if have and have.get("corrects"):
        return
    if have and RANK.index(have["how"]) > RANK.index(record["how"]):
        return
    if have and have["how"] == record["how"] == "looks" and record["built"] == [None, None]:         # "not judged" takes nothing back
        return
    if have and have["how"] == record["how"] == "register":       # two items on one plot: the earlier house is the house
        if (have["built"][0] or 0) <= (record["built"][0] or 0):
            return
    store[key] = record


def stood(record, year):
    """True, False or None (cannot tell) for the question whether a building stood in a year."""
    first, last = record["built"]
    gone = record.get("gone") or [None, None]
    if first is not None and first > year or gone[1] is not None and gone[1] <= year:
        return False
    if last is not None and last <= year and (record.get("gone") is None or gone[0] is not None and gone[0] > year):
        return True
    return None


def main():
    store = load()
    paths = sorted(glob.glob(str(HERE / "heritage/dates-*.json")), key=lambda p: (Path(p).name in REVIEWS, REVIEWS.index(Path(p).name) if Path(p).name in REVIEWS else 0, p))
    modern, reviewed = {}, set()
    for path in paths:
        for key, record in json.loads(Path(path).read_text()).items():
            if record["how"] not in RANK or len(record["built"]) != 2:
                sys.exit(f"{path}: bad record {key}")
            if Path(path).name in REVIEWS:
                reviewed.add(key)
                if store.get(key, record)["how"] == "aerial":                     # the photograph is judged again here, together with the house
                    store.pop(key, None)
            elif record["how"] == "looks" and Path(path).name not in BULK and (record["built"][0] or 0) >= 1945:
                modern[key] = record
            merge(store, key, record)
    for key, record in modern.items():
        if key not in reviewed and store[key]["how"] == "aerial" and store[key]["built"][1] == 1944:
            store[key] = dict(record, note=record.get("note", "") + "; the roof of 1944 on this plan was an earlier house")
    STORE.write_text("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in sorted(store.items())) + "\n}\n")
    answers = [stood(v, 1939) for v in store.values()]
    print(len(store), "buildings dated:", {h: sum(v["how"] == h for v in store.values()) for h in RANK})
    print("in 1939: stood", answers.count(True), "| not yet or gone", answers.count(False), "| cannot tell", answers.count(None))


if __name__ == "__main__":
    main()
