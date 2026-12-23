"""Street lamps of today's Augustów: positions read off the county register map, kinds from the town's lighting audit and photos.

    python tools/latarnie.py [--read]     writes street-lamps.json; --read asks the map service again (tiles in city/kiut)

Positions. GUGiK's "Krajowa Integracja Uzbrojenia Terenu" (KIUT, a free public WMS without access limits) draws the
register of utility networks of the county. A lamp is a post with four rays. Checked on the orthophoto of the Rynek (150 by
150 m, 33 symbols): the symbols that no tree covers lie on a visible post or within about a metre of one. The tool finds the
four rays, 0.1 m to a pixel. Two symbols closer than 2.5 m are one lamp surveyed twice.

Kinds. The audit of the town's street lighting (BIP, 2019) lists each lamp with its street, post (concrete, steel,
ornamental) and height; LAMPS_2019 is its majority for each street. Streets rebuilt since then are in PHOTOS, seen on Street
View of 2024 to 2026; the heights of their posts are measured on it from the camera's 2.5 m, within about a metre. The town's
order of 2019 fixes the light: 3000 K in ornamental lanterns, 3800 to 4200 K elsewhere. A kind belongs to a street, not to one
post, so the scene calls it Derived. Where neither source speaks, the kind of way decides, and the type says Estimated.
"""
import json
import math
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image
from pyproj import Transformer
from scipy import ndimage
from shapely import STRtree
from shapely.geometry import LineString, Point

STUDY = Path(__file__).resolve().parent.parent
TILES = STUDY / "city/kiut"
SIDE, EDGE = 400, 4                      # metres of a map square and of the overlap with its neighbours
WMS = ("https://integracja.gugik.gov.pl/cgi-bin/KrajowaIntegracjaUzbrojeniaTerenu?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap"
       "&CRS=EPSG:2180&FORMAT=image/png&STYLES=&LAYERS=przewod_urzadzenia")
AUDIT = ("https://bip.um.augustow.pl/resource/16731/21519/Audyt+energetyczny+o%C5%9Bwietlenia+ulicznego+Miasto+August%C3%B3w"
         "+z+instalacja+OZE+%28002%29.pdf")
forward = Transformer.from_crs(4326, 2180, always_xy=True).transform
back = Transformer.from_crs(2180, 4326, always_xy=True).transform
CAR = {"trunk", "primary", "secondary", "tertiary", "unclassified", "residential", "living_street", "trunk_link", "primary_link",
       "secondary_link"}
WALK = {"footway", "path", "cycleway", "pedestrian", "steps", "track"}

ORNAMENT = dict(material="black", kelvin=3000, source=AUDIT, evidence="Derived")
PLAIN = dict(style="pendant", kelvin=4000, source=AUDIT)
TWO = lambda high, low: [dict(height_m=high, role="roadway"), dict(height_m=low, turn=180, role="path")]
TYPES = {
    # Black posts with swan necks. The higher lantern hangs over the street, the lower one over the pavement.
    "rynek": dict(ORNAMENT, style="crook", height_m=7.9, heads=TWO(7.9, 6.9)),
    "maja": dict(ORNAMENT, style="crook-globe", height_m=8, heads=TWO(8, 7)),
    "pastoral": dict(ORNAMENT, style="crook", height_m=7.8),
    "bulwar": dict(ORNAMENT, style="crook-globe", height_m=4.4),
    "beton-10": dict(PLAIN, material="concrete", height_m=10, evidence="Derived"),
    "beton-9": dict(PLAIN, material="concrete", height_m=9, evidence="Derived"),
    "beton-8": dict(PLAIN, material="concrete", height_m=8, evidence="Derived"),
    "stal-9": dict(PLAIN, material="galvanized", height_m=9, evidence="Derived"),
    "stal-8": dict(PLAIN, material="galvanized", height_m=8, evidence="Derived"),
    "stal-7": dict(PLAIN, material="galvanized", height_m=7, evidence="Derived"),
    "aleja": dict(PLAIN, material="galvanized", height_m=10, evidence="Derived", heads=TWO(9, 10)),
    "nowa": dict(style="pendant", material="galvanized", height_m=8, kelvin=4000, evidence="Estimated"),
    "stary-slup": dict(style="pendant", material="concrete", height_m=9, kelvin=4000, evidence="Estimated"),
    "podworze": dict(style="pendant", material="galvanized", height_m=6, kelvin=4000, evidence="Estimated"),
    "alejka": dict(style="bowl", material="galvanized", height_m=4.5, kelvin=3000, evidence="Estimated"),
}
# Post and height of most lamps of the street in the audit. Everything else of the audit is a concrete post of 9 m.
LAMPS_2019 = {
    "beton-10": ["Klonownica", "Szosa do Sejn", 'Konstantego Ramotowskiego "Wawra"', "Rondo NSZZ „Solidarność”"],
    "beton-8": ["Zarzecze", "Żytnia", "Polna", "Robotnicza", "Kolejowa", "Bluszczowa"],
    "stal-9": ["Partyzantów", "Osiedlowa", "Zawilcowa", "Sasankowa", "Rysia", "Krecia", "Bobrowa", "Tytoniowa", "Elektryczna",
               "Bolesława Limanowskiego", "Mariana Jonkajtysa", "Cypriana Kamila Norwida", "Adama Mickiewicza",
               "Majora Henryka Sucharskiego", "Hoża"],
    "stal-8": ["29 Listopada", "Aleja Jana Pawła II", "Władysława Raginisa", "Groszkowa"],
    "stal-7": ["Konwaliowa", "Wspólna", "Orla", "Miętowa"],
}
AUDITED = {street: kind for kind, streets in LAMPS_2019.items() for street in streets}
CONCRETE_9 = """Agrestowa;Armii Krajowej;Arnikowa;Bociania;Borki;Karola Brzostowskiego;Bystra;Joachima Chreptowicza;Cicha;Cienista;
Czereśniowa;Jarosława Dąbrowskiego;Marii Dąbrowskiej;Flisaków;Gajowa;Garncarska;Goryczkowa;Grzybowa;Jabłoniowa;Jaćwieska;Jarzębinowa;
Jasna;Jeziorna;Kalinowa;Kasztanowa;Klubowa;Komunalna;Stanisława Konarskiego;Marii Konopnickiej;Tadeusza Kościuszki;Kozi Rynek;
I Pułku Ułanów Krechowieckich;Kręta;Krótka;Kwaśna;Łąkowa;Łanowa;Łazienna;Leśna;Letniskowa;Liliowa;Lipowa;Ludowa;Malinowa;Mazurska;
Miłkowa;Młodości;Myśliwska;Nadrzeczna;Nowomiejska;Obrońców Westerplatte;Ogrodowa;Elizy Orzeszkowej;Pamięci Narodowej;Pełnikowa;
Pensjonatowa;Perstuńska;Emilii Plater;Portowa;Porzeczkowa;Generała Ignacego Prądzyńskiego;Proletariacka;Przemysłowa;Rajgrodzka;
Retmańska;Rondo Marconiego;Rosiczkowa;Sadowa;Saperów;Sarnia;Księdza Piotra Ściegiennego;Henryka Sienkiewicza;Skrajna;Śliwkowa;Słodowa;
Słoneczna;Juliusza Słowackiego;Śluzowa;Sosnowa;Sportowa;Stanisława Staszica;Stawy;Storczykowa;Straży Leśnej;Szkolna;Szpitalna;
Tartaczna;Turystyczna;Ukośna;Ustronie;Ludwika Waryńskiego;Widłakowa;Wiejska;Wierzbna;Wiklinowa;Wilcza;Wioślarska;Wiśniowa;
Wojska Polskiego;Wrzosowa;Józefa Wybickiego;Wypusty;Zacisze;Żeglarska;Zielona;Złota;Żurawia;Zygmuntowska;Żywiczna;Nad Nettą"""
AUDITED |= {street.strip(): "beton-9" for street in CONCRETE_9.replace("\n", "").split(";")}
# Seen on photographs: every lamp of the street, whatever the audit says.
PHOTOS = {
    "Rynek Zygmunta Augusta": "rynek", "Mostowa": "rynek", "Aleja Ofiar Obławy Augustowskiej": "rynek", "3 Maja": "maja",
    "Księdza Ignacego Skorupki": "pastoral", "Kościelna": "pastoral", "Rybacka": "pastoral", "Jana Kilińskiego": "pastoral",
    "Młyńska": "pastoral", "Łabędzia": "bulwar", "Bulwar Narodów Unii Europejskiej": "bulwar",
    "Bulwar Związku Nauczycielstwa Polskiego": "bulwar", "Bulwar Jana Pawła II": "bulwar",
    "Aleja Kardynała Stefana Wyszyńskiego": "aleja",
}
# Mostowa has one lantern to a post from the river on, Młyńska two at the crossing with Hoża. Kanałowa keeps ornamental posts at its lower end.
MOSTOWA_BRIDGE_LAT = 53.8466
MLYNSKA_TWO = (22.9857, 22.9868)
# Lamps of the centre that only OpenStreetMap has: node, position and the kind of the lamps around them.
ONLY_MAPPED = [(9005133492, 22.9791511, 53.8435558, "rynek"), (9005133493, 22.9795362, 53.842415, "pastoral")]
RYNEK = (22.9760, 53.8428, 22.9806, 53.8456)          # the park and the paving inside the square: the same twin posts
RIVERSIDE_M = 45                                       # paths this near to the boulevards have the lanterns of the boulevards


def streets():
    nodes, ways = {}, []
    for _, e in ET.iterparse(STUDY / "district.osm"):
        if e.tag == "node":
            nodes[e.get("id")] = (float(e.get("lon")), float(e.get("lat")))
        elif e.tag == "way":
            tags = {t.get("k"): t.get("v") for t in e.findall("tag")}
            line = [nodes[n.get("ref")] for n in e.findall("nd") if n.get("ref") in nodes]
            if len(line) > 1 and tags.get("highway") in CAR | WALK | {"service"}:
                ways.append((tags, LineString([forward(*p) for p in line])))
    return ways


def read_map(ways):
    """The squares of the register map with a street in them, one request at a time."""
    west, south, east, north = json.loads((STUDY / "area.json").read_text())["bbox"]
    x0, y0 = forward(west, south)
    x1, y1 = forward(east, north)
    wanted = set()
    for tags, line in ways:
        if tags["highway"] in {"track", "path"} and "name" not in tags and tags.get("lit") != "yes":
            continue
        for at in range(0, int(line.length) + 50, 50):
            p = line.interpolate(at)
            if x0 - 200 < p.x < x1 + 200 and y0 - 200 < p.y < y1 + 200:
                wanted.add((int(p.x // SIDE), int(p.y // SIDE)))
    TILES.mkdir(parents=True, exist_ok=True)
    for i, j in sorted(wanted):
        path = TILES / f"{i}_{j}.png"
        if path.exists():
            continue
        x, y, side = i * SIDE - EDGE, j * SIDE - EDGE, SIDE + 2 * EDGE
        url = f"{WMS}&WIDTH={10 * side}&HEIGHT={10 * side}&BBOX={y},{x},{y + side},{x + side}"
        request = urllib.request.Request(url, headers={"User-Agent": "tyaicoon-study/0.1 (local city study)"})
        data = urllib.request.urlopen(request, timeout=120).read()
        if data[:4] != b"\x89PNG":
            raise SystemExit(f"The register map gave no picture for {i}, {j}")
        path.write_bytes(data)


def symbols():
    """Lamp symbols of the cached squares: x, y in PL-1992 and whether the post is drawn as a circle."""
    cache = TILES / "symbols.json"
    if cache.exists() and "--read" not in sys.argv:
        return json.loads(cache.read_text())
    found = []
    for path in sorted(TILES.glob("*.png")):
        i, j = map(int, path.stem.split("_"))
        ink = (np.asarray(Image.open(path).convert("RGBA"))[..., 3] > 128).astype(np.uint8)
        if not ink.any():
            continue
        near = ndimage.uniform_filter(ink.astype(np.float32), 5, mode="constant") * 25
        rays = np.full(ink.shape, 99, np.float32)
        for dy in (-9, 9):                                  # a stroke in each of the four corners
            for dx in (-9, 9):
                rays = np.minimum(rays, ndimage.shift(near, (-dy, -dx), order=0, mode="constant"))
        labels, count = ndimage.label(rays > 2.5)
        for y, x in ndimage.center_of_mass(labels > 0, labels, range(1, count + 1)):
            r, c = round(y), round(x)
            r0, c0 = max(0, r - 4), max(0, c - 4)
            ys, xs = np.nonzero(ink[r0:r + 5, c0:c + 5])
            if len(xs):
                y, x = r0 + ys.mean(), c0 + xs.mean()
            found.append((i * SIDE - EDGE + (x + 0.5) / 10, j * SIDE + SIDE + EDGE - (y + 0.5) / 10, len(xs) > 4))
    kept, tree = [], {}
    for x, y, post in sorted(found, key=lambda s: (not s[2], s[0], s[1])):
        cell = (int(x // 4), int(y // 4))
        close = (q for a in (-1, 0, 1) for b in (-1, 0, 1) for q in tree.get((cell[0] + a, cell[1] + b), ()))
        if any(math.hypot(x - q[0], y - q[1]) < 2.5 for q in close):
            continue
        tree.setdefault(cell, []).append((x, y))
        kept.append((round(x, 2), round(y, 2), bool(post)))
    cache.write_text(json.dumps(kept))
    return kept


def kind(lon, lat, post, near_car, near_any, riverside):
    """`post`: drawn as a circle, which the register does for lamps surveyed long ago; the rays alone are newer."""
    if RYNEK[0] < lon < RYNEK[2] and RYNEK[1] < lat < RYNEK[3] and (not near_car or near_car.get("name") not in PHOTOS):
        return "rynek"
    if near_car:
        name = near_car.get("name")
        if name == "Mostowa" and lat > MOSTOWA_BRIDGE_LAT:
            return "pastoral"
        if name == "Młyńska" and MLYNSKA_TWO[0] < lon < MLYNSKA_TWO[1]:
            return "rynek"
        if name in PHOTOS:
            return PHOTOS[name]
        if name == "Kanałowa" and lat < 53.8385:
            return "bulwar"
        if not post and AUDITED.get(name, "beton").startswith("beton"):
            return "nowa"
        if name in AUDITED:
            return AUDITED[name]
        return "stary-slup" if post and near_car["highway"] in {"residential", "tertiary", "unclassified"} else "nowa"
    if riverside:
        return "bulwar"
    if near_any and near_any["highway"] in WALK | {"living_street"}:
        return "alejka"
    return "podworze"


def main():
    ways = streets()
    if "--read" in sys.argv or not any(TILES.glob("*.png")):
        read_map(ways)
    lines = [line for _, line in ways]
    cars = [n for n, (tags, _) in enumerate(ways) if tags["highway"] in CAR]
    car_tree, tree = STRtree([lines[n] for n in cars]), STRtree(lines)
    walks = STRtree([line for tags, line in ways if (tags.get("name") or "").startswith("Bulwar")])
    lamps, kinds = [], Counter()
    for x, y, post in sorted(symbols(), key=lambda s: (round(s[1], -2), s[0])):
        p = Point(x, y)
        n, a = cars[car_tree.nearest(p)], tree.nearest(p)
        if lines[a].distance(p) > 60:
            continue                                        # deep in a private plot: no street or path to light
        near_car = ways[n][0] if lines[n].distance(p) <= 13 else None
        riverside = len(walks.query(p, predicate="dwithin", distance=RIVERSIDE_M)) > 0
        lon, lat = back(x, y)
        name = kind(lon, lat, post, near_car, ways[a][0], riverside)
        kinds[name] += 1
        lamps.append([round(lon, 6), round(lat, 6), name])
    lamps += [dict(lon=lon, lat=lat, type=name, id=f"osm-lamp-{node}", source="osm") for node, lon, lat, name in ONLY_MAPPED]
    document = dict(
        columns=["lon", "lat", "type"],
        defaults=dict(source="kiut", evidence="Observed"),
        sources=dict(
            kiut=dict(name="GUGiK, Krajowa Integracja Uzbrojenia Terenu: symbole latarni z ewidencji powiatu augustowskiego",
                      url="https://integracja.gugik.gov.pl/cgi-bin/KrajowaIntegracjaUzbrojeniaTerenu", date="2026-12-22",
                      license="Usługa publiczna: opłaty brak, ograniczenia dostępu brak (GetCapabilities)"),
            osm=dict(name="OpenStreetMap contributors", url="https://www.openstreetmap.org/copyright", license="ODbL 1.0"),
            audyt=dict(name="Miasto Augustów, audyt oświetlenia ulicznego z inwentaryzacją słupów i opraw", url=AUDIT, date="2019",
                       license="Informacja publiczna (BIP). Rodzaje i wysokości słupów, bez kopii tabeli"),
        ),
        types=TYPES,
    )
    head = json.dumps(document, ensure_ascii=False, indent=1)[:-2]
    rows = ",\n  ".join(json.dumps(row) for row in lamps)
    (STUDY / "street-lamps.json").write_text(f'{head},\n "lamps": [\n  {rows}\n ]\n}}\n')
    print(f"{len(lamps)} lamps:", ", ".join(f"{k} {v}" for k, v in kinds.most_common()))


if __name__ == "__main__":
    main()
