"""The register of provenance: for every building of today, where its look comes from, how certain each part is and what is still missing.

  python tools/rejestr.py     reads the built city, architecture.json, heritage/dates.json and heritage/ustalenia.json;
                              writes heritage/rejestr.json (one building a line) and heritage/BRAKI.md (what to fill in, the most important first)

heritage/ustalenia.json holds what people told or found later and always wins over what is worked out here:
  {"<way>": {"front"|"sides"|"back"|"age": [certainty, "where from, in Polish"], "note"?: "..."}}
Certainty: 3 = seen or documented, 2 = seen in part or worked out from a measurement, 1 = guessed from the kind of building, 0 = nothing known.
"""
import collections
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
WORDS = {3: "pewne", 2: "częściowo", 1: "zgadnięte", 0: "brak"}
PARTS = {"front": "front", "sides": "boki", "back": "tył", "age": "wiek"}
HOW = {"register": (3, "rejestr zabytków"), "photo": (3, "stare zdjęcie"), "told": (2, "wiedza mieszkańców"), "aerial": (2, "zdjęcie lotnicze z 1944"), "looks": (1, "ocena po wyglądzie")}


def source(entry):
    names = " ".join(s["name"] for s in entry.get("sources", []))
    kinds = [word for mark, word in (("Wikimedia", "zdjęcia z Wikimedia Commons"), ("Photograph by the project author", "zdjęcie autora"), ("Street View", "Street View"),
             ("panorama", "panoramy"), ("Fotopolska", "Fotopolska"), ("domy_augustowa", "strona ze zdjęciami domów"), ("Google Maps", "zdjęcia z Map Google")) if mark in names]
    return ", ".join(kinds) or ("prasa i publikacje" if entry.get("sources") else "nieznane")


def judge(entry, date):
    """Certainty of every part as [level, where from]."""
    out = dict(size=[2, "pomiar z lotu (GUGiK)"])
    if entry:
        text, seen = entry["evidence"], source(entry)
        unseen = re.search(r"not seen in full|measured only|front[^.]{0,40}(hidden|guess)|blurred", text, re.I)
        out["front"] = [1, "zasłonięty, dorysowany z pomiaru"] if unseen else [3, seen]
        sides = re.search(r"The (left|right) side: openings", text) or re.search(r"Seen: [^.]*(side|both|left|right)", text)
        blind = re.search(r"the sides and the back are estimates", text) and not re.search(r"The (left|right) side: openings", text)
        out["sides"] = [2, seen] if sides and not blind else [1, "dorysowane"]
        out["back"] = [2, seen] if re.search(r"Seen: [^.]*(rear|back|yard|garden side)", text) and "the rear are estimates" not in text and "the rear is" not in text else [1, "dorysowany"]
    else:
        out.update(front=[0, "ogólny przepis"], sides=[0, "ogólny przepis"], back=[0, "ogólny przepis"])
    out["age"] = list(HOW[date["how"]]) if date else [0, "nieznany"]
    return out


def addresses():
    out = {}
    for m in re.finditer(r'<way id="(\d+)"[^>]*>(.*?)</way>', (HERE / "district.osm").read_text(), re.S):
        tag = dict(re.findall(r'k="(addr:street|addr:housenumber|name)" v="([^"]*)"', m[2]))
        if tag.get("addr:housenumber"):
            out[m[1]] = f"ul. {tag.get('addr:street', '')} {tag['addr:housenumber']}".replace("ul. Aleja", "Aleja").replace("ul. Rynek", "Rynek")
    return out


def main():
    city = json.loads((HERE / "../Tyaicoon/generated/augustow-rynek/scene.json").read_text())["buildings"]["features"]
    hand = {e["target"]: e for e in json.loads((HERE / "architecture.json").read_text())}
    dates = json.loads((HERE / "heritage/dates.json").read_text())
    told_at = HERE / "heritage/ustalenia.json"
    told = json.loads(told_at.read_text()) if told_at.exists() else {}
    monuments = {way for way, d in dates.items() if d["how"] == "register"}
    rows, where = [], addresses()
    for f in city:
        way, p = f["id"].rsplit("-", 1)[1], f["properties"]
        entry, date = hand.get(f["id"]), dates.get(way)
        row = dict(way=way, name=(entry or {}).get("name") or p["name"] or where.get(way) or "budynek bez adresu", area=round(p["footprint_area_m2"]), at=[round(v, 6) for v in _middle(f["geometry"])], **judge(entry, date))
        if date:
            row["built"] = date["built"]
        if way in monuments:
            row["monument"] = True
        if extra := told.get(way):
            row.update(extra)
        row["missing"] = [k for k in PARTS if row[k][0] <= 1]
        row["weight"] = _weight(row, entry)
        rows.append(row)
    rows.sort(key=lambda r: r["way"])
    (HERE / "heritage/rejestr.json").write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
    (HERE / "heritage/BRAKI.md").write_text(report(rows))
    for key, word in PARTS.items():
        print(word, {WORDS[k]: n for k, n in sorted(collections.Counter(r[key][0] for r in rows).items(), reverse=True)})


def _middle(geometry):
    ring = geometry["coordinates"][0]
    ring = ring[0] if isinstance(ring[0][0], list) else ring
    return sum(x for x, _ in ring) / len(ring), sum(y for _, y in ring) / len(ring)


def _weight(row, entry):
    """How much it matters to fill this one in: monuments and old houses first, then what is hand-made but guessed, then size."""
    old = row.get("built") and (row["built"][0] or 2000) < 1945
    small = row["area"] < 45
    lack = sum((3, 1, .5, 1)[i] * max(0, 2 - row[k][0]) for i, k in enumerate(PARTS))
    return round(lack * (4 if row.get("monument") else 2.5 if old else 1.4 if entry else 1) * (.2 if small else 1) * min(2.0, (row["area"] / 120) ** .3), 2)


def report(rows):
    lines = ["# Co wiemy, a czego brakuje", "", "Plik robi `tools/rejestr.py`; pełny spis każdego budynku jest w `rejestr.json`, a odpowiedzi dopisuje się w `ustalenia.json`.", "",
             "| Część | pewne | częściowo | zgadnięte | brak |", "|---|---|---|---|---|"]
    for key, word in PARTS.items():
        n = collections.Counter(r[key][0] for r in rows)
        lines.append(f"| {word} | {n[3]} | {n[2]} | {n[1]} | {n[0]} |")
    def table(title, chosen):
        lines.extend(["", f"## {title}", "", "| Budynek | Czego brakuje | Skąd wygląd | Skąd wiek | Gdzie |", "|---|---|---|---|---|"])
        for r in chosen:
            lines.append(f"| {r['name']} ({r['way']}) | {', '.join(PARTS[k] for k in r['missing'])} | {r['front'][1]} | {r['age'][1]} | {r['at'][1]:.5f}, {r['at'][0]:.5f} |")
    order = sorted((r for r in rows if r["missing"]), key=lambda r: -r["weight"])
    table("Zabytki", [r for r in order if r.get("monument")][:60])
    table("Domy zrobione ręcznie, ale z frontem zgadniętym", [r for r in order if r["front"][0] == 1][:80])
    table("Stare domy bez pewnego frontu", [r for r in order if r["front"][0] == 0 and r.get("built") and (r["built"][0] or 2000) < 1945][:80])
    table("Największe budynki z ogólnego przepisu", sorted((r for r in rows if r["front"][0] == 0), key=lambda r: -r["area"])[:60])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
