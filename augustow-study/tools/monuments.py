"""Write the monument and grave-field entries of architecture.json (run from the study folder)."""
import json
import math
import os

OSM = lambda kind, ref: {"name": "OpenStreetMap contributors", "url": f"https://www.openstreetmap.org/{kind}/{ref}",
                         "license": "ODbL 1.0", "date": "2026-12-18", "status": "Observed"}
COMMONS = lambda title, author, lic, date: {
    "name": f"Wikimedia Commons, {title} ({author})", "url": "https://commons.wikimedia.org/wiki/File:" + title.replace(" ", "_"),
    "license": lic, "date": date, "status": "Observed"}
G1, G2, G3, BRONZE = "#9d9c98", "#adaca8", "#bdbcb7", "#3f3a33"
E = [
    {"target": "osm-node-846078373-memorial-0", "recipe": "stacked_shapes", "name": "Kolumna króla Zygmunta II Augusta",
     "params": {"parts": [
         dict(shape="box", size_m=[7.6, 7.6], from_m=0.0, to_m=0.45, color=G1),
         dict(shape="box", size_m=[5.4, 5.4], from_m=0.45, to_m=0.85, color=G2),
         dict(shape="cylinder", sides=4, turn_deg=45, radius_m=3.3, top_radius_m=1.0, from_m=0.85, to_m=1.55, color=G2),
         dict(shape="cylinder", sides=4, turn_deg=45, radius_m=0.95, top_radius_m=0.6, from_m=1.55, to_m=2.4, color=G3),
         dict(shape="cylinder", sides=4, turn_deg=45, radius_m=0.6, top_radius_m=0.52, from_m=2.4, to_m=6.5, color=G3),
         dict(shape="cylinder", sides=4, turn_deg=45, radius_m=0.52, top_radius_m=0.85, from_m=6.5, to_m=7.15, color=G3),
         dict(shape="box", size_m=[1.25, 1.25], from_m=7.15, to_m=7.3, color=G2),
         dict(shape="cylinder", radius_m=0.5, top_radius_m=0.36, from_m=7.3, to_m=9.1, color=BRONZE),
         dict(shape="sphere", size_m=[0.95, 0.6], from_m=8.75, to_m=9.4, color=BRONZE),
         dict(shape="sphere", size_m=[0.38, 0.38], from_m=9.35, to_m=9.8, color=BRONZE),
         dict(shape="cylinder", radius_m=0.2, top_radius_m=0.23, from_m=9.75, to_m=9.95, color=BRONZE),
         dict(shape="box", size_m=[0.06, 0.06], at_m=[0.42, 0.2], from_m=8.4, to_m=9.9, color=BRONZE)]},
     "evidence": "Position from the OpenStreetMap node. Proportions read off two photographs: a stepped granite base, a "
                 "square granite shaft widening at its foot and head, and a bronze figure of the king with a crown and "
                 "sceptre. All dimensions are estimates (total about 10 m); the figure is a simplified silhouette, the "
                 "eagle boulder and inscriptions are not modelled.",
     "sources": [COMMONS("Augustów, pomnik Zygmunta II Augusta.jpg", "see file page", "CC BY-SA 4.0", "2014-09-03"),
                 COMMONS("Augustow 03Park.jpg", "see file page", "CC BY-SA 3.0 pl", "2014-09-19"), OSM("node", 846078373)]},
    {"target": "osm-way-245181985-memorial-0", "recipe": "grave_field", "name": "Cmentarz katolicki (nagrobki)",
     "params": {"row_gap_m": 3.0, "spacing_m": 1.8, "margin_m": 3.0, "fill": 0.85, "aisle_every": 8, "crosses": 0.15},
     "evidence": "Illustrative rows follow the mapped walks. Individual graves and sections were not surveyed.",
     "sources": [OSM("way", 245181985)]},
]


def lifting_bridge(node, name, ends, start, reach):
    """A footbridge that lifts: a timber portal with raking struts, two balance beams and a boxed counterweight.

    `ends` are the two banks in metres from the node (east, north); the portal stands at the first one."""
    (ax, ay), (bx, by) = ends
    long = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / long, (by - ay) / long
    at = lambda s, q, h: [round(ax + ux * s + uy * q, 3), round(ay + uy * s - ux * q, 3), round(h, 3)]  # noqa: E731
    wood, dark, steel, rail, stone = "#b58a58", "#946c42", "#5c656b", "#8794a0", "#b4b1a9"
    P = []
    beam = lambda a, b, w, h, c: P.append(dict(shape="beam", start=at(*a), end=at(*b), size_m=[w, h], color=c))  # noqa: E731
    L0, L1, top = start, start + reach, .34
    beam((-.6, 0, -.75), (L0, 0, -.75), 4.0, 2.1, stone)                  # the two abutments
    beam((L1, 0, -.75), (long + .6, 0, -.75), 4.0, 2.1, stone)
    beam((L0 - .05, 0, top - .05), (L1 + .05, 0, top - .05), 3.0, .12, "#8f877a")
    for k in range(int(reach / .3)):
        beam((L0 + .3 * k + .14, 0, top + .012), (L0 + .3 * k + .17, 0, top + .012), 3.0, .012, "#6f685d")
    for q in (-1.3, 0, 1.3):
        beam((L0, q, top - .24), (L1, q, top - .24), .16, .3, steel)
    for s0, s1 in ((-.6, L0), (L1, long + .6)):
        beam((s0, 0, top - .02), (s1, 0, top - .02), 3.1, .06, "#a7a49c")
    post, tip, rear = L0 - .55, L0 + reach * .8, L0 - 3.9
    height = lambda s: 4.02 - (s - post) * .13  # noqa: E731
    for q in (-1.95, 1.95):
        beam((post - 3.5, q, .1), (post + .45, q, .1), .6, .75, stone)
        beam((post, q, .4), (post, q, 3.5), .34, .34, wood)
        beam((post - 3.1, q, .5), (post - .05, q, 3.25), .26, .3, wood)
        beam((post, q, .42), (post, q, .62), .4, .4, steel)
        beam((post, q, 3.82), (post, q, 4.12), .2, .42, steel)
    beam((post, -2.35, 3.66), (post, 2.35, 3.66), .34, .34, wood)
    for q in (-1.7, 1.7):
        beam((rear, q, height(rear)), (tip, q, height(tip)), .24, .34, wood)
        beam((post - .3, q, height(post - .3) + .19), (tip, q, height(tip) + .19), .12, .04, steel)
        beam((tip - .1, q, height(tip) - .1), (L1 - .5, q * .92, top), .05, .05, steel)
        beam((tip - .25, q, height(tip)), (tip + .06, q, height(tip)), .28, .38, steel)
    beam((rear - .35, 0, height(rear - .35)), (rear + 1.0, 0, height(rear + 1.0)), 4.15, 1.05, wood)
    for k in range(1, 4):
        beam((rear - .36, 0, height(rear) - .5 + .26 * k), (rear - .37, 0, height(rear) - .5 + .26 * k), 4.15, .02, dark)
    beam((tip - .4, -1.7, height(tip - .4)), (tip - .4, 1.7, height(tip - .4)), .16, .2, wood)
    for q in (-1.5, 1.5):                                                # railings with mesh panels
        beam((-.6, q, 1.45), (long + .6, q, 1.45), .07, .06, rail)
        for h in [.52 + .13 * k for k in range(7)]:
            beam((-.6, q, h), (long + .6, q, h), .018, .018, rail)
        for k in range(round((long + 1.2) / 1.2) + 1):
            s = min(-.6 + 1.2 * k, long + .6)
            beam((s, q, .3), (s, q, 1.46), .05, .05, rail)
    for s in (-5.2, long + 2.2):                                         # a barrier with its arm raised on each side
        beam((s, 2.1, -.2), (s, 2.1, 1.05), .34, .34, "#d8752c")
        for k in range(5):
            beam((s, 2.05 - .03 * k, 1.0 + .55 * k), (s, 2.05 - .03 * (k + 1), 1.55 + .55 * k), .07, .07, ("#c23a30", "#eceae4")[k % 2])
    return {"target": f"osm-node-{node}-memorial-0", "recipe": "stacked_shapes", "name": name, "params": {"parts": P},
            "evidence": "One of the two pedestrian and cycle bridges of 2023-2024 on the Netta boulevards, 3 m wide and lifting, in the manner of the wooden drawbridges "
                        "that once stood over the canal locks (city hall's own page gives the width and the kind). Place from the OpenStreetMap steps that they replaced and "
                        "from satellite pictures; the portal, struts, balance beams, counterweight and railings are drawn after visitors' photographs of 2024 and 2025 "
                        "(looked at, not copied). The heights and the length of the moving part are estimates.",
            "sources": [OSM("node", node), dict(name="City of Augustów, Bulwary w nowej odsłonie", url="https://urzad.augustow.pl/aktualnosci/bulwary-w-nowej-odslonie",
                                               license="Consulted as reference", date="2026-12-19", status="Observed")]}


E += [lifting_bridge(8976895080, "Mostek zwodzony nad wjazdem do przystani (północny)", ((-4.33, 4.11), (3.46, -3.28)), 1.9, 6.9),
      lifting_bridge(8976900689, "Mostek zwodzony nad wjazdem do przystani (południowy)", ((2.9, -4.23), (-3.14, 4.59)), 1.9, 6.9)]
import sys  # noqa: E402
sys.path.insert(0, "tools")
import baraki
import studzieniczna  # noqa: E402
E += studzieniczna.monuments()
E += baraki.monuments()
import listopada  # noqa: E402
E.append(listopada.skeleton())
import kladka  # noqa: E402
E.append(kladka.footbridge())
import cmentarz_radziecki  # noqa: E402
E.append(cmentarz_radziecki.cemetery())
import cmentarze_zydowskie  # noqa: E402
E += cmentarze_zydowskie.monuments()
import cmentarz_studzieniczna  # noqa: E402
cmentarz_studzieniczna.plant()
E.append(cmentarz_studzieniczna.cemetery())
path = "architecture.json"
keep = [e for e in json.load(open(path)) if e["recipe"] not in ("stacked_shapes", "grave_field")]
with open(f"{path}.{os.getpid()}.tmp", "w") as _out:  # a build may be reading the old file
    _out.write("[\n" + ",\n".join(json.dumps(_e, ensure_ascii=False, separators=(",", ":")) for _e in keep + E) + "\n]")  # one entry a line: half the size
os.replace(_out.name, path)
print(len(keep), "kept,", len(E), "monument entries written")
import spis_modeli  # noqa: E402

spis_modeli.write(keep + E)
