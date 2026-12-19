"""Buildings judged post-war by where and what they are, for the old view: heritage/dates-later.json.

Four grounds, all estimates ("looks"), used only where nothing better is known and the building is not modelled:
  the suburb of Borki and its neighbours: streets laid out after the war over fields and wood, with their sheds and garages;
  the holiday settlements east of the town;
  houses of two storeys or under a flat roof, where no roof shows on the photographs of 1944;
  holiday huts, sheds and garages elsewhere, and whatever the aerial photographs of 1944 rather deny than show.
The forest villages (Sajenek, Wojciech, Przewiez, Studzieniczna) keep their houses, in white.

  python tools/pozniejsze.py ANSWER.json ROOFS.json    the aerial reading and the ways with a roof-like mark of 1944
"""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from shapely.geometry import Polygon

HERE = Path(__file__).resolve().parents[1]
VILLAGES = {"Sajenek", "Wojciech", "Przewięź", "Studzieniczna"}
SMALL = {"bungalow", "outbuilding", "farm_auxiliary", "garage", "garages", "shed", "warehouse", "industrial", "retail"}
O, KX, KY = (22.981364, 53.842906), 65660, 111132


def main():
    seen = json.loads(Path(sys.argv[1]).read_text())["present"]
    roofs = set(json.loads(Path(sys.argv[2]).read_text()))
    form = {k.rsplit("-", 1)[1]: v for k, v in json.loads((HERE / "area.json").read_text())["building_overrides"].items()}
    dates = {}
    for path in sorted((HERE / "heritage").glob("dates-*.json")):
        if path.name != "dates-later.json":
            dates.update(json.loads(path.read_text()))
    modelled = {m["target"][17:] for m in json.loads((HERE / "architecture.json").read_text())}
    root = ET.parse(HERE / "district.osm").getroot()
    nodes = {n.get("id"): ((float(n.get("lon")) - O[0]) * KX, (float(n.get("lat")) - O[1]) * KY) for n in root.iter("node")}
    out = {}
    for way in root.iter("way"):
        t = {x.get("k"): x.get("v") for x in way.findall("tag")}
        number = way.get("id")
        if "building" not in t or number in modelled or number in dates or t.get("historic") or t["building"] == "barn":
            continue
        plan = Polygon([nodes[n.get("ref")] for n in way.findall("nd")])
        x, _ = plan.centroid.coords[0]
        verdict = seen.get(number, {}).get("verdict", "outside")
        small = t["building"] in SMALL or plan.area < 45
        if verdict == "yes":
            continue
        if verdict == "no":
            why = "rather missing on the aerial photographs of October 1944, without certainty"
        elif verdict == "outside" and x < 300:
            why = "outside the photographs of 1944, in or beside streets laid out after the war"
        elif small:
            why = "a hut, shed or garage of today's yards, by its size and use"
        elif number not in roofs and (form.get(number, {}).get("roof_shape") == "flat" or form.get(number, {}).get("height_m", 0) >= 7):
            why = "two storeys or a flat roof, a form of after the war; no roof here on the photographs of 1944"
        elif verdict == "outside" and t.get("addr:street") and t["addr:street"] not in VILLAGES:
            why = "a holiday settlement or estate of after the war"
        else:
            continue
        out[number] = dict(built=[1945, None], how="looks", note=why)
    (HERE / "heritage/dates-later.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
    print(len(out), "judged post-war")


main()
