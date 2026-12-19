"""Write the monument and grave-field entries of architecture.json (run from the study folder)."""
import json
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
     "params": {"row_gap_m": 3.6, "spacing_m": 2.7, "margin_m": 3.0, "fill": 0.62, "aisle_every": 6, "crosses": 0.15},
     "evidence": "Illustrative: the mapped cemetery outline is filled with a regular pattern of slabs, headstones and "
                 "crosses. Individual graves, sections and the real walks were not surveyed.",
     "sources": [OSM("way", 245181985)]},
]
path = "architecture.json"
keep = [e for e in json.load(open(path)) if e["recipe"] not in ("stacked_shapes", "grave_field")]
with open(f"{path}.{os.getpid()}.tmp", "w") as _out:  # a build may be reading the old file
    json.dump(keep + E, _out, ensure_ascii=False, indent=1)
os.replace(_out.name, path)
print(len(keep), "kept,", len(E), "monument entries written")
