"""Write the town_house entries of architecture.json (run from the study folder). Each value is either measured from
GUGiK NMPT - NMT (eave, ridge, plan) or read off the named Commons photograph (openings, colours, ornaments)."""
import json
from urllib.parse import quote

GUGIK = {"name": "GUGiK NMPT 0.5 m and NMT 1 m, sheet N-34-82-B-d-4-4",
         "url": "https://opendata.geoportal.gov.pl/NumDaneWys/NMPT/82177/82177_1696252_N-34-82-B-d-4-4.asc",
         "license": "GUGiK (PZGiK) open data, free of charge for any use (art. 40a ust. 2 pkt 1 Prawa geodezyjnego i kartograficznego)", "date": "2025-05-13", "status": "Derived"}


def photo(title, author, license, date):
    return {"name": f"Wikimedia Commons, {title} by {author} (visual reference only)",
            "url": "https://commons.wikimedia.org/wiki/File:" + quote(title.replace(" ", "_")),
            "license": license, "date": date, "status": "Estimated"}


def entry(way, name, anchor, params, measured, seen, photos):
    return {"target": f"building-osm-way-{way}", "recipe": "town_house", "name": name, "anchors": {"front": anchor},
            "params": dict(front_at="front", **params),
            "evidence": f"Measured from GUGiK NMPT 0.5 m minus NMT 1 m (2025-05-13): {measured} Read off the photograph(s) and "
                        f"estimated: {seen} The outline is the OpenStreetMap footprint.",
            "sources": [GUGIK, *photos, {"name": "OpenStreetMap contributors", "url": f"https://www.openstreetmap.org/way/{way}",
                                        "license": "ODbL 1.0", "date": "2026-12-18", "status": "Observed"}]}


WITIA = "CC BY-SA 3.0 pl"
E = []
E.append(entry(244873563, "Kamienica, Rynek Zygmunta Augusta 28", [22.9776989, 53.8449251], dict(
    eave_m=5.1, plinth_m=1.2,
    colors=dict(wall="#e2d5ae", trim="#efe7cb", plinth="#6f6f6b", roof="#8a4438", gable="#cfc3a2", glass="#3f4a4c",
                door="#2e2a28", chimney="#8f7a66", stone="#55585a"),
    cornice=dict(height_m=0.3),
    storeys=[dict(sill_m=1.6, height_m=2.2, width_m=1.5)],
    front=dict(bays_t_m=[2.2, 4.9, 7.6, 14.2, 16.9, 19.6],
               doors=[dict(t_m=11.0, width_m=1.3, height_m=2.4, steps=6)],
               gables=[dict(t0_m=9.6, t1_m=12.6, eave_m=7.5, peak_m=8.1, trim=False)]),
    back=dict(gables=[dict(t0_m=9.6, t1_m=12.6, eave_m=7.5, peak_m=8.1, trim=False)]),
    roof=dict(overhang_m=0.4, parts=[dict(kind="half_hip", ridge_m=10.9, hip_from=0.55,
                                          gable_windows=dict(count=2, width_m=0.9, height_m=1.4, sill_m=5.9, spacing_m=2.6))]),
    chimneys=[dict(t_m=6.0, d_m=6.9, top_m=11.8), dict(t_m=11.8, d_m=7.4, top_m=11.6), dict(t_m=16.0, d_m=6.9, top_m=11.6)]),
    "22.3 x 12.8 m plan, eave about 5.1 m, ridge 10.9 m, hipped gable tops from about 8.3 m, a raised middle bay 8.0 m high on both long sides.",
    "cream plaster on a dark plinth, red-brown sheet roof, shop windows, the door with steps, two attic windows in each end wall, three chimneys; bay positions.",
    [photo("28 Rynek Zygmunta Augusta in Augustow 01.JPG", "Witia", WITIA, "2014-08-19")]))

E.append(entry(244869344, "Kamienica (poczta), Rynek Zygmunta Augusta 3", [22.9798316, 53.8439245], dict(
    eave_m=9.4, plinth_m=0.7, ground_m=4.0, blank=["left", "right"],
    colors=dict(wall="#c7a56c", ground="#d8b668", trim="#f4f0e6", surround="#9c6b5d", plinth="#7d766b", roof="#463a35",
                glass="#4b5960", door="#d9d6cf", chimney="#b38d5e", stone="#6b6763"),
    cornice=dict(height_m=0.45, dentils=True), string_courses_m=[4.1, 8.0],
    storeys=[dict(sill_m=1.3, height_m=2.2, width_m=1.1, bays_t_m=[1.9, 4.9, 6.4, 11.2, 12.7, 15.7]),
             dict(sill_m=5.3, height_m=2.1, width_m=1.2, surround=True, pediment=True, apron=True,
                  bays_t_m=[1.9, 4.6, 6.6, 8.8, 11.0, 13.0, 15.7])],
    front=dict(doors=[dict(t_m=8.8, width_m=1.5, height_m=2.8, steps=4)],
               parapets=[dict(t0_m=0.2, t1_m=3.5, height_m=0.85, color="#b98f62"), dict(t0_m=14.1, t1_m=17.4, height_m=0.85, color="#b98f62")]),
    annexes=[dict(rect_m=[-1, 19, 14.4, 20], height_m=4.1, color="#cdbf9f", top="#6a6a68")],
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 17.6, 0, 14.3], kind="gable", ridge_m=12.7)],
              dormers=[dict(t_m=t, width_m=1.5, height_m=1.5, up=0.1, color="#4a3a30") for t in (1.9, 5.4, 8.8, 12.2, 15.7)]),
    chimneys=[dict(t_m=6.3, d_m=8.2, top_m=13.9, size_m=[2.2, 0.9]), dict(t_m=11.3, d_m=8.2, top_m=13.9, size_m=[2.2, 0.9])]),
    "17.6 m front, main block 14.2 m deep with a 4 m rear annex, front eave about 9.4 m, ridge 12.7 m (dormer tops 13.3 m).",
    "yellow brick upper floor with terracotta window surrounds and pediments, a plastered ground floor, five dormers, two brick parapets with urns, two wide chimneys; bay positions.",
    [photo("4, Rynek Zygmunta Augusta in Augustow.jpg", "Witia", WITIA, "2011-04-28"),
     photo("Augustów rynek kamienica 18.07.2009 p.jpg", "Przykuta", "CC BY-SA 4.0", "2009-07-18")]))

E.append(entry(244869343, "Kamienica, Rynek Zygmunta Augusta 4", [22.9797169, 53.8438404], dict(
    eave_m=10.5, plinth_m=0.6, blank=["left", "right"],
    colors=dict(wall="#aaa395", trim="#ddd8cb", plinth="#8a857a", roof="#6b6d6e", glass="#46525a", door="#3c3a38", rail="#3a3a3a"),
    cornice=dict(height_m=0.35), string_courses_m=[3.9],
    storeys=[dict(sill_m=0.9, height_m=2.6, width_m=1.7, bays_t_m=[1.7]),
             dict(sill_m=4.7, height_m=1.9, width_m=1.1, lintel=True, bays_t_m=[1.4, 3.6, 5.8]),
             dict(sill_m=7.9, height_m=1.7, width_m=1.1, bays_t_m=[1.4, 3.6, 5.8])],
    front=dict(doors=[dict(t_m=5.0, width_m=1.3, height_m=2.7)], balconies=[dict(t_m=3.6, width_m=3.2, level_m=4.4)],
               gables=[dict(t0_m=0.15, t1_m=7.05, eave_m=10.5, peak_m=12.2)]),
    annexes=[dict(rect_m=[-1, 9, 14.3, 21], height_m=9.5)],
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 7.2, 0, 14.3], kind="gable", ridge_m=12.5)])),
    "7.2 m front, 14.3 m deep with a 9.5 m rear wing, front wall top about 10.5 m, front gable about 12 m, ridge 12.5-12.8 m.",
    "grey plaster, three storeys of three bays, a first-floor balcony, a low gable over the whole front; ground-floor shop openings.",
    [photo("Augustów rynek kamienica 18.07.2009 p.jpg", "Przykuta", "CC BY-SA 4.0", "2009-07-18")]))

E.append(entry(244870156, "Kamienica, Rynek Zygmunta Augusta 8", [22.9792695, 53.8435119], dict(
    eave_m=8.9, plinth_m=0.7, blank=["right"],
    colors=dict(wall="#ebe7de", trim="#f8f5ef", plinth="#9a9489", roof="#84877f", glass="#4a3a36", door="#4a2622", rail="#2c2c2c",
                stone="#8d8a84", side="#a59c8c", frame="#6b3a32"),
    cornice=dict(height_m=0.45, dentils=True), string_courses_m=[4.3],
    storeys=[dict(sill_m=1.4, height_m=2.2, width_m=1.2, bays_t_m=[4.6, 8.8, 11.7]),
             dict(sill_m=5.1, height_m=2.3, width_m=1.2, lintel=True, bays_t_m=[1.7, 4.6, 6.7, 8.8, 11.7])],
    front=dict(doors=[dict(t_m=1.7, width_m=1.4, height_m=3.0, steps=4)],
               balconies=[dict(t_m=6.7, width_m=3.8, level_m=4.7)],
               gables=[dict(t0_m=0.2, t1_m=3.2, eave_m=9.4, peak_m=10.9, projection_m=0.25, quoins=True,
                            window=dict(width_m=0.8, height_m=1.25, sill_m=8.55, arched=True)),
                       dict(t0_m=10.2, t1_m=13.2, eave_m=9.4, peak_m=10.9, projection_m=0.25, quoins=True,
                            window=dict(width_m=0.8, height_m=1.25, sill_m=8.55, arched=True))]),
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 13.4, 0, 14.0], kind="gable", ridge_m=11.6)]),
    chimneys=[dict(t_m=5.0, d_m=7.4, top_m=12.4), dict(t_m=9.5, d_m=7.4, top_m=12.4)]),
    "13.4 m front, 14 m deep, front eave about 8.9 m, ridge 11.6 m.",
    "white plaster, two end risalits with pediments and round-headed attic windows, a dentil cornice, the middle balcony, the pharmacy door with steps in the left risalit; bay positions.",
    [photo("8, Rynek Zygmunta Augusta in Augustow.jpg", "Witia", WITIA, "2011-05-01"),
     photo("Augustów rynek kamienica2 18.07.2009 p.jpg", "Przykuta", "CC BY-SA 4.0", "2009-07-18")]))

E.append(entry(244868317, "Kamienica, Rynek Zygmunta Augusta 12 / ul. Wojska Polskiego 2", [22.9786124, 53.8431447], dict(
    eave_m=7.2, plinth_m=0.6, blank=["right"],
    colors=dict(wall="#9b8367", trim="#e8e3d7", plinth="#77705f", roof="#565a5d", glass="#4a555b", door="#1f1f1f", rail="#c9a36a",
                stone="#a39d92"),
    cornice=dict(height_m=0.4), string_courses_m=[3.7],
    storeys=[dict(sill_m=1.3, height_m=1.9, width_m=1.2), dict(sill_m=4.6, height_m=1.9, width_m=1.1)],
    front=dict(bays_t_m=[1.7, 4.7, 7.7, 10.7]),
    pilasters=dict(at_t_m=[0.3, 12.1], width_m=0.5, color="#b8a488"),
    facades=dict(left=dict(bays_m=[1.9, 4.6, 7.3],
                           storeys=[dict(sill_m=1.3, height_m=1.9, width_m=1.2), dict(sill_m=4.5, height_m=2.3, width_m=1.2, arched=True)],
                           doors=[dict(t_m=4.6, width_m=1.1, height_m=2.6, steps=3)],
                           balconies=[dict(t_m=4.6, width_m=3.3, level_m=4.2)])),
    roof=dict(overhang_m=0.35, parts=[dict(kind="gable", ridge_m=9.4)])),
    "12.4 x 9.2 m plan, eaves about 7.2 m on both long sides, ridge 9.4 m parallel to the square.",
    "brown-grey plaster, the dressed gable end to the side street with three round-headed windows, a balcony and the door below it; bay positions on the square side.",
    [photo("12, Rynek Zygmunta Augusta in Augustow.jpg", "Witia", WITIA, "2011-04-28"),
     photo("2, Wojska Polskiego Street in Augustow.jpg", "Witia", WITIA, "2011-04-28")]))

E.append(entry(244868320, "Kamienica, Rynek Zygmunta Augusta 14", [22.9782287, 53.8433160], dict(
    eave_m=8.1, plinth_m=1.0, blank=["left", "right"],
    colors=dict(wall="#6f5b56", trim="#e7e1d7", plinth="#a04b3b", roof="#77787a", glass="#3f4a50", door="#e9e9e6", chimney="#8b8378",
                stone="#9a9a96"),
    cornice=dict(height_m=0.4, dentils=True), string_courses_m=[4.2],
    pilasters=dict(at_t_m=[0.35, 2.6, 14.3], width_m=0.5, color="#8b7873", from_m=4.3),
    storeys=[dict(sill_m=1.7, height_m=1.9, width_m=1.4, bays_t_m=[4.0, 6.2, 10.7, 13.1]),
             dict(sill_m=5.0, height_m=1.9, width_m=1.2, lintel=True, apron=True, bays_t_m=[1.4, 4.0, 6.2, 8.4, 10.7, 13.1])],
    front=dict(doors=[dict(t_m=8.4, width_m=1.5, height_m=2.7, steps=5)], gate=dict(t_m=1.4, width_m=2.2, height_m=3.4)),
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 14.6, 0, 13.6], kind="gable", ridge_m=11.5)]),
    chimneys=[dict(t_m=1.6, d_m=6.3, top_m=12.3), dict(t_m=5.0, d_m=6.5, top_m=12.2), dict(t_m=9.6, d_m=6.5, top_m=12.3),
              dict(t_m=12.4, d_m=6.5, top_m=12.2)]),
    "14.6 m front, about 13.5 m deep, front eave about 8.1 m, ridge 11.5 m.",
    "dark plaster with light window frames and a dentil cornice, a brick plinth, the carriage gateway on the left, the middle door with steps, four chimneys; bay positions.",
    [photo("14, Rynek Zygmunta Augusta in Augustow.jpg", "Witia", WITIA, "2011-05-01")]))

E.append(entry(245162697, "Kamienica Halickiego, ul. 3 Maja 12", [22.9825378, 53.8430073], dict(
    eave_m=9.5, plinth_m=1.3,
    colors=dict(wall="#e1e8dc", trim="#f3f5ee", plinth="#7c6f67", roof="#6f767a", gable="#e1e8dc", glass="#4c5458", door="#dfe2d6",
                rail="#26282a", stone="#7c6f67"),
    cornice=dict(height_m=0.5, dentils=True), string_courses_m=[4.7], rustication=dict(to_m=4.5, color="#c7cfc3"),
    storeys=[dict(sill_m=2.1, height_m=2.1, width_m=1.2), dict(sill_m=5.7, height_m=2.3, width_m=1.2, lintel=True)],
    # The front is the ul. Ściegiennego side (facing the basilica); t runs from the ul. 3 Maja corner to the yard gate.
    corners=[dict(at="front-left", kind="chamfer", size_m=4.2, bays_m=[1.8, 4.3],
                  doors=[dict(t_m=1.8, width_m=1.5, height_m=2.9, steps=6)],
                  balconies=[dict(t_m=1.8, width_m=3.2, level_m=4.6, depth_m=1.2)],
                  attic=dict(height_m=1.3, kind="arched", m0_m=0.2, m1_m=3.6))],
    front=dict(bays_t_m=[6.4, 14.0, 16.8, 19.4, 22.0],
               balconies=[dict(t_m=10.5, width_m=3.9, level_m=9.9, depth_m=1.3), dict(t_m=14.0, width_m=3.0, level_m=4.6, depth_m=1.1)],
               gables=[dict(t0_m=8.9, t1_m=12.1, eave_m=12.7, peak_m=15.2, kind="stepped", steps=2, balls=True, projection_m=0.5,
                            plain=True, quoins=True, oculus=dict(level_m=8.5, radius_m=0.55),
                            openings=[dict(door=True, width_m=1.0, height_m=2.4, steps=1),
                                      dict(width_m=1.3, height_m=3.3, sill_m=4.2, arched=True, surround=False),
                                      dict(width_m=1.1, height_m=2.2, sill_m=10.0)])],
               parapets=[dict(t0_m=15.8, t1_m=19.3, height_m=0.9), dict(t0_m=19.8, t1_m=23.3, height_m=0.9)]),
    facades=dict(left=dict(bays_m=[1.5, 3.8, 6.1, 8.4, 10.9],
                           parapets=[dict(t0_m=0.3, t1_m=3.2, height_m=0.9)])),
    roof=dict(overhang_m=0.4, parts=[
        dict(rect_m=[0, 15.3, 0, 17.1], kind="gable", ridge="perpendicular", ridge_m=14.0),
        dict(rect_m=[15.3, 23.5, 0, 10.6], kind="gable", ridge_m=12.9,
             gable_windows=dict(count=2, width_m=0.9, height_m=1.5, sill_m=10.3, spacing_m=2.8))])),
    "23.5 m along ul. Ściegiennego and 17.1 m along ul. 3 Maja; the main block (15.3 m of the Ściegiennego side) has its ridge at 14.0 m parallel to ul. 3 Maja, the two-storey wing its ridge at 12.9 m; the risalit top reaches 15.2 m.",
    "the Ściegiennego (church) side with the three-storey risalit: a small door, the tall round-headed stair window, an oculus, the top balcony and a shaped gable with ball finials (drawn stepped), a first-floor balcony beside it and attic parapets with urns on the wing; the cut street corner facing the crossing with the main entrance and steps, a balcony above it and the arched attic dated 1911; the plainer 3 Maja side with an attic parapet with urns at its far end; the yard end wall with two attic windows; bay positions.",
    [photo("12, 3 Maja Street in Augustow 02.jpg", "Witia", WITIA, "2011-04-28"),
     photo("12, 3 Maja Street in Augustow 03.jpg", "Witia", WITIA, "2011-04-28"),
     photo("12, 3 Maja Street in Augustow.jpg", "Witia", WITIA, "2011-05-01"),
     photo("Statue of Christ the King in Augustow 01.JPG", "Witia", "CC BY-SA 4.0", "2014-08-09")]))

def press(name, url, date):
    return {"name": f"{name} (press photographs by Bartosz Makowski for Tremend; visual reference only, not redistributed)",
            "url": url, "license": "All rights reserved; consulted as reference", "date": date, "status": "Estimated"}


TREMEND = [press("whitemad.pl, Połączyli stare z nowym. Dom Turka w Augustowie",
                 "https://www.whitemad.pl/polaczyli-stare-z-nowym-dom-turka-w-augustowie/", "2025-02-18"),
           press("bryla.pl, Dom Pamięci Obławy Augustowskiej w historycznym Domu Turka",
                 "https://www.bryla.pl/dom-pamieci-oblawy-augustowskiej-w-historycznym-domu-turka-w-augustowie-za-projekt-odpowiada-tremend",
                 "2025-02-18")]
ZINC, FIN = "#9aa2a8", "#b3bac0"

# Dom Turka after the rebuild into Dom Pamięci Obławy Augustowskiej (opened 2025-07-12): street front in exposed yellow
# brick, courtyard sides in cream plaster with red brick lesenes, new grey sheet roof, the end of the rear wing wrapped
# in zinc fins, a row of concrete memorial stelae along the far edge of the courtyard.
E.append(entry(245162694, "Dom Turka – Dom Pamięci Obławy Augustowskiej, ul. 3 Maja 16", [22.9832873, 53.8429122], dict(
    eave_m=9.2, plinth_m=0.9,
    colors=dict(wall="#c8a56c", side="#efe3b6", gable="#efe3b6", trim="#b98f58", plinth="#8d8676", roof="#8a9299",
                glass="#59646b", door="#e9e6dc", frame="#f1efe8", rail="#3a3d40", stone="#b9b7b0"),
    cornice=dict(height_m=0.45, dentils=True), string_courses_m=[4.6],
    pilasters=dict(at_t_m=[0.35, 7.6, 10.0, 14.85], width_m=0.6, color="#b98f58"),
    storeys=[dict(sill_m=1.9, height_m=2.0, width_m=1.15, bays_t_m=[1.9, 4.2, 6.4, 11.2, 13.5]),
             dict(sill_m=5.6, height_m=2.1, width_m=1.15, apron=True, bays_t_m=[1.9, 4.2, 6.4, 8.8, 11.2, 13.5])],
    front=dict(doors=[dict(t_m=8.8, width_m=1.4, height_m=2.9, steps=5)],
               balconies=[dict(t_m=8.8, width_m=2.6, level_m=4.7, depth_m=0.9)]),
    facades=dict(left=dict(color="#efe3b6", bays_m=[31.4, 26.0, 23.0, 19.0, 16.0, 13.2],
                           storeys=[dict(sill_m=1.9, height_m=1.9, width_m=1.0), dict(sill_m=5.6, height_m=2.0, width_m=1.0)],
                           doors=[dict(t_m=28.8, width_m=1.2, height_m=2.6, steps=5), dict(t_m=10.4, width_m=1.2, height_m=2.6, steps=5)])),
    blocks=[  # red brick lesenes on the courtyard side
            dict(rect_m=[-0.07, 0.05, 0.1, 0.7], from_m=0.9, to_m=9.2, color="#99503d", top="#99503d"),
            dict(rect_m=[-0.07, 0.05, 12.0, 12.6], from_m=0.9, to_m=9.2, color="#99503d", top="#99503d"),
            # the wing's end wrapped in zinc fins
            dict(rect_m=[-0.12, 12.52, 27.4, 33.75], from_m=0.0, to_m=9.25, color=ZINC, top="#8a9299"),
            *[dict(rect_m=[-0.3, -0.12, d, d + 0.12], from_m=0.3, to_m=10.4, color=FIN, top=FIN)
              for d in [27.6 + 0.62 * k for k in range(10)]],
            *[dict(rect_m=[t, t + 0.12, 33.75, 33.93], from_m=0.3, to_m=10.0 + 2.4 * (1 - abs(t - 6.2) / 6.2), color=FIN, top=FIN)
              for t in [0.1 + 0.62 * k for k in range(20)]],
            # the Mur Pamięci: concrete stelae along the far edge of the courtyard, lower towards the street
            *[dict(rect_m=[-19.0, -18.55, d, d + 0.85], from_m=0.0, to_m=1.5 + 0.045 * d + 0.25 * (k % 3), color="#c9c8c2",
                   top="#d6d5cf") for k, d in enumerate([3.0 + 1.0 * k for k in range(34)])]],
    roof=dict(overhang_m=0.35, parts=[
        dict(rect_m=[0, 15.2, 0, 12.4], kind="gable", ridge_m=12.5,
             gable_windows=dict(count=2, width_m=0.8, height_m=1.3, sill_m=9.6, spacing_m=2.6)),
        dict(rect_m=[0, 12.3, 12.4, 33.6], kind="gable", ridge="perpendicular", ridge_m=12.0)])),
    "15.2 m front, front block 12.4 m deep with eave about 9.2 m and ridge 12.5 m, a 21 m rear wing 12.3 m wide with its ridge at 12.0 m (scan of 2025-05-13, after the rebuild).",
    "the street front in exposed yellow brick with brick lesenes and friezes, the central door with steps under a small balcony; the courtyard side in cream plaster with red brick lesenes and two doors with steps; grey sheet roof; the wing's end clad in zinc with vertical fins; the row of concrete memorial stelae along the courtyard (position, length and heights estimated from the aerial photograph); bay positions. The ramp, the round gable windows and the paving are not modelled.",
    TREMEND))

# The new pavilion behind the courtyard (design: Tremend): a zinc-clad gabled hall, glazed ends and a glazed middle of
# the courtyard side behind vertical fins.
E.append(entry(1085184707, "Dom Pamięci Obławy Augustowskiej – nowy pawilon", [22.9820951, 53.8426573], dict(
    eave_m=10.8, plinth_m=0.3, blank=["right"],
    colors=dict(wall=ZINC, side=ZINC, gable=ZINC, trim=ZINC, plinth="#8b9197", roof="#8f979d", glass="#e9d9a6",
                door="#59646b", frame=FIN, stone="#b9b7b0"),
    cornice=dict(height_m=0.2),
    storeys=[dict(sill_m=0.4, height_m=3.2, width_m=1.05, surround=False), dict(sill_m=4.2, height_m=3.0, width_m=1.05, surround=False),
             dict(sill_m=7.7, height_m=2.6, width_m=1.05, surround=False)],
    front=dict(bays_t_m=[3.1, 4.3, 5.5, 6.7, 7.9, 9.1]),
    facades=dict(back=dict(bays_m=[3.1, 4.3, 5.5, 6.7, 7.9, 9.1]),
                 left=dict(bays_m=[8.6 + 1.2 * k for k in range(12)],
                           doors=[dict(t_m=15.2, width_m=3.6, height_m=2.7, steps=1, color="#59646b")])),
    blocks=[*[dict(rect_m=[t, t + 0.1, -0.28, -0.1], from_m=0.5, to_m=10.6 + 1.9 * (1 - abs(t - 6.0) / 6.0), color=FIN, top=FIN)
              for t in [0.5 + 0.6 * k for k in range(19)]],
            *[dict(rect_m=[t, t + 0.1, 30.3, 30.48], from_m=0.5, to_m=10.6 + 1.9 * (1 - abs(t - 6.0) / 6.0), color=FIN, top=FIN)
              for t in [0.5 + 0.6 * k for k in range(19)]],
            *[dict(rect_m=[-0.28, -0.1, d, d + 0.1], from_m=3.2, to_m=10.9, color=FIN, top=FIN)
              for d in [7.0 + 0.6 * k for k in range(28)]]],
    roof=dict(overhang_m=0.05, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=12.9)])),
    "12.1 x 30.2 m plan, eave about 10.8 m, ridge 12.9 m along the long axis (scan of 2025-05-13).",
    "zinc-grey standing seam walls and roof, glazed gable ends and a glazed middle of the courtyard side behind vertical fins, the wide entrance under the glazing; the glazing is drawn as rows of tall windows and the fins as thin posts, their number and spacing estimated. Roof lights, solar panels and the access ramp are not modelled.",
    TREMEND))

E.append(entry(244869341, "Kamienica, Rynek Zygmunta Augusta 2", [22.9799520, 53.8440127], dict(
    eave_m=7.9, plinth_m=0.5, blank=["left", "right"],
    colors=dict(wall="#eadfe0", trim="#f6f1ee", plinth="#a84a3c", roof="#7c3f3a", gable="#e3d8d6", glass="#3c4447", door="#f1efe9",
                frame="#5b3526", rail="#5a2c26", stone="#a84a3c"),
    cornice=dict(height_m=0.35), string_courses_m=[4.0],
    storeys=[dict(sill_m=0.9, height_m=2.2, width_m=1.5, bays_t_m=[1.5, 6.2]), dict(sill_m=4.9, height_m=1.8, width_m=1.2)],
    front=dict(bays_t_m=[1.5, 3.9, 6.2], doors=[dict(t_m=3.9, width_m=1.5, height_m=2.5, steps=1)],
               balconies=[dict(t_m=3.9, width_m=2.9, level_m=4.2, depth_m=0.9)]),
    roof=dict(overhang_m=0.3, parts=[dict(kind="gable", ridge_m=10.7)],
              dormers=[dict(t_m=3.9, width_m=1.1, height_m=0.6, up=0.3, color="#7c3f3a")])),
    "7.7 m front, 14.6 m deep, eave about 7.9 m, ridge 10.7 m parallel to the square.",
    "pale pink plaster, dark brown window frames, the shop door under a balcony with a red-brown railing, a red-brown sheet roof with one small roof window (drawn as a dormer), a blank end wall; bay positions.",
    [photo("Augustów rynek kamienica 18.07.2009 p.jpg", "Przykuta", "CC BY-SA 4.0", "2009-07-18")]))

# Zespół Dawnej Poczty (ok. 1830), ul. Wybickiego 1: three low white buildings with sand-coloured quoins and dark hipped
# sheet roofs around a yard.
POCZTA = dict(wall="#f2f0ea", side="#f2f0ea", trim="#dccba5", plinth="#d3cbb9", roof="#474c50", gable="#f2f0ea", glass="#5d676c",
              door="#d2a03f", frame="#eef0ee", surround="#dccba5", chimney="#ecebe6", stone="#c9c4b8")
POCZTA_PHOTOS = [photo(f"Old post office in Augustow {n}.jpg", "Witia", "CC BY 3.0", "2011-04-26") for n in ("01", "04", "07")]
E.append(entry(246273171, "Stara Poczta – budynek główny, ul. Wybickiego 1", [22.9921089, 53.8396405], dict(
    eave_m=3.8, plinth_m=0.5, colors=POCZTA, cornice=dict(height_m=0.3),
    pilasters=dict(at_t_m=[2.6, 13.7], width_m=0.55, color="#dccba5"),
    storeys=[dict(sill_m=1.1, height_m=1.7, width_m=1.2)],
    front=dict(bays_t_m=[5.6, 10.6]),
    facades=dict(left=dict(bays_m=[21.8, 18.8, 15.8, 8.3, 5.3, 2.3]),
                 right=dict(bays_m=[3.0, 7.0, 11.0, 15.0, 19.0, 22.0]),
                 back=dict(bays_m=[3.4, 8.4])),
    annexes=[dict(rect_m=[0, 2.3, 10.4, 14.0], height_m=3.3, color="#f2f0ea", top="#474c50")],
    blocks=[dict(rect_m=[-0.07, 0.0, 11.5, 12.9], from_m=0.15, to_m=2.6, color="#d2a03f", top="#d2a03f"),
            dict(rect_m=[-0.25, 2.3, 10.2, 14.2], from_m=3.3, to_m=3.55, color="#474c50", top="#474c50"),
            dict(rect_m=[0.0, 2.3, 11.3, 13.1], from_m=3.55, to_m=4.3, color="#f2f0ea", top="#474c50")],
    roof=dict(overhang_m=0.4, parts=[dict(rect_m=[2.3, 14.0, 0, 24.3], kind="hip", ridge="perpendicular", ridge_m=8.9)]),
    chimneys=[dict(t_m=8.4, d_m=19.0, top_m=10.0, size_m=[1.0, 1.0])]),
    "11.7 x 24.3 m body with a 2.3 x 3.6 m porch on the long side, eave about 3.8 m, hipped roof with its ridge at 8.9 m (the far long side measures higher under the eave than drawn).",
    "white plaster with sand-coloured corner quoins and window surrounds, a dark sheet hipped roof, the porch with a yellow door on the long side, one chimney; the roof dormers are not modelled; bay positions.",
    POCZTA_PHOTOS))

E.append(entry(246273175, "Stara Poczta – oficyna przy ul. Wybickiego", [22.9922062, 53.8396056], dict(
    eave_m=3.6, plinth_m=0.6, colors=POCZTA, cornice=dict(height_m=0.25),
    storeys=[dict(sill_m=1.3, height_m=1.5, width_m=0.9, surround=False)],
    front=dict(bays_t_m=[2.2, 6.2, 10.2, 14.2, 17.4, 20.4, 23.2]),
    facades=dict(back=dict(bays_m=[4.0, 9.0, 14.0, 19.0], doors=[dict(t_m=11.5, width_m=1.1, height_m=2.2, steps=1, color="#6d4a35")])),
    annexes=[dict(rect_m=[25.2, 29.5, 2.4, 11.2], height_m=2.2, color="#f2f0ea", top="#b5664d")],
    roof=dict(overhang_m=0.35, parts=[dict(rect_m=[0, 25.2, 0, 8.8], kind="hip", ridge_m=8.2)]),
    chimneys=[dict(t_m=6.0, d_m=4.6, top_m=9.2, size_m=[0.9, 0.9])]),
    "25.2 x 8.8 m body on the street line, eave about 3.6 m, hipped roof with its ridge at 8.2 m; a low walled part at the gate end.",
    "white plaster, a row of small windows to the street, a dark sheet hipped roof, a white chimney, the low wall with a tiled coping drawn as a low block; bay positions.",
    POCZTA_PHOTOS))

E.append(entry(246273166, "Stara Poczta – oficyna w podwórzu", [22.9922471, 53.8395909], dict(
    eave_m=3.5, plinth_m=0.5, colors=POCZTA, cornice=dict(height_m=0.25),
    pilasters=dict(at_t_m=[2.3, 21.7], width_m=0.55, color="#dccba5"),
    storeys=[dict(sill_m=1.1, height_m=1.6, width_m=1.1)],
    front=dict(bays_t_m=[5.0, 9.0, 13.0, 17.0, 20.0], doors=[dict(t_m=11.0, width_m=1.1, height_m=2.2, steps=1, color="#6d4a35")]),
    facades=dict(left=dict(bays_m=[4.4]), back=dict(bays_m=[12.0, 16.0, 20.0, 24.0])),
    annexes=[dict(rect_m=[22.0, 30.9, 0, 8.9], height_m=3.2, color="#f2f0ea", top="#474c50"),
             dict(rect_m=[0, 2.0, 0, 8.9], height_m=3.2, color="#f2f0ea", top="#474c50")],
    roof=dict(overhang_m=0.35, parts=[dict(rect_m=[2.0, 22.0, 0, 8.9], kind="hip", ridge_m=7.8)])),
    "20 x 8.9 m body with lower ends, eave about 3.5 m, hipped roof with its ridge at 7.8 m.",
    "white plaster with sand-coloured quoins and window surrounds, a dark sheet hipped roof, one window in the end wall; bay and door positions estimated (only the end wall is photographed).",
    POCZTA_PHOTOS))

E.append(entry(1551117490, "Kaplica grobowa Truszkowskich, cmentarz parafialny", [22.9898553, 53.8487183], dict(
    eave_m=3.0, plinth_m=0.15, blank=["front", "left", "right"],
    colors=dict(wall="#c8893d", side="#c8893d", trim="#7a3a2a", plinth="#b77a34", roof="#7b2f33", gable="#c8893d", glass="#4c5458",
                door="#d9a45c", frame="#7a3a2a", stone="#9a9a96"),
    cornice=dict(height_m=0.18), string_courses_m=[1.1],
    storeys=[dict(sill_m=1.4, height_m=1.0, width_m=0.7, surround=False)],
    front=dict(bays_t_m=[]),
    facades=dict(back=dict(bays_m=[], doors=[dict(t_m=3.4, width_m=1.0, height_m=2.0, steps=0, color="#d9a45c")])),
    blocks=[dict(rect_m=[4.1, 4.9, 3.35, 4.15], from_m=5.9, to_m=7.0, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[3.95, 5.05, 3.2, 4.3], from_m=7.0, to_m=7.25, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[4.46, 4.54, 3.71, 3.79], from_m=7.25, to_m=8.7, color="#2c2a28", top="#2c2a28"),
            dict(rect_m=[4.15, 4.85, 3.71, 3.79], from_m=8.1, to_m=8.2, color="#2c2a28", top="#2c2a28")],
    roof=dict(overhang_m=0.45, parts=[dict(rect_m=[0, 9.0, 0, 7.5], kind="hip", ridge_m=6.2)])),
    "about 9 x 7.5 m with a polygonal end and a small lean-to, eave about 3.0 m, roof peak about 6.2 m, turret top about 7.4 m.",
    "honey-coloured board cladding with a dark red band, a dark red sheet roof, a small turret with a cross, the plank door in the lean-to; drawn with a hipped roof instead of the real many-sided one.",
    [photo("Augustow cmentarz paraf kaplica Truszkowskich 01.jpg", "Zala", "CC BY-SA 4.0", "2019-08-04")]))

RAKOON = [photo("7589 October 2021 in Augustów.jpg", "Rakoon", "CC0", "2021-10-30")]
E.append(entry(241440042, "Kamienica, Rynek Zygmunta Augusta 25", [22.9770452, 53.8444308], dict(
    eave_m=7.4, plinth_m=0.4, blank=["left", "right"],
    colors=dict(wall="#a8624d", trim="#b9735c", plinth="#8c8478", roof="#8a4540", gable="#a8624d", glass="#59646a", door="#7c2a26",
                frame="#f3f1ea", rail="#4a3a36", chimney="#a8463f", stone="#8c8478"),
    cornice=dict(height_m=0.3),
    storeys=[dict(sill_m=0.7, height_m=2.3, width_m=1.9, surround=False, bays_t_m=[2.0, 9.4]),
             dict(sill_m=4.6, height_m=1.7, width_m=1.8, surround=False, lintel=True)],
    front=dict(bays_t_m=[2.0, 5.7, 9.4], doors=[dict(t_m=5.7, width_m=1.3, height_m=2.5, steps=2)],
               balconies=[dict(t_m=5.7, width_m=2.6, level_m=4.0, depth_m=0.9)]),
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 11.6, 0, 11.0], kind="gable", ridge_m=10.3)]),
    chimneys=[dict(t_m=5.5, d_m=6.2, top_m=11.3, size_m=[1.1, 0.7])]),
    "11.6 m front, eave about 7.4 m, ridge 10.3 m parallel to the square.",
    "bare red brick with flat brick lintels, wide white windows, a balcony over the shop door, a red sheet roof with a red chimney; the photograph cuts the house off on the left, so the bay count is estimated.",
    RAKOON))

E.append(entry(241440046, "Kamienica, Rynek Zygmunta Augusta 26", [22.9771595, 53.8445164], dict(
    eave_m=7.4, plinth_m=0.4, blank=["left", "right"],
    colors=dict(wall="#a9684f", trim="#c9a45f", plinth="#8c8478", roof="#8a4540", gable="#b98a58", glass="#59646a", door="#3c2f2b",
                frame="#f3f1ea", rail="#4a3a36", chimney="#a8463f", stone="#8c8478", surround="#c9a45f"),
    cornice=dict(height_m=0.4, dentils=True), string_courses_m=[3.9],
    pilasters=dict(at_t_m=[0.3, 3.5, 9.1, 12.3], width_m=0.5, color="#c9a45f"),
    storeys=[dict(sill_m=0.7, height_m=2.3, width_m=1.8, surround=False, bays_t_m=[1.9, 10.7]),
             dict(sill_m=4.6, height_m=1.8, width_m=0.95, arched=True)],
    front=dict(bays_t_m=[1.2, 2.6, 5.1, 7.5, 10.0, 11.4],
               doors=[dict(t_m=5.1, width_m=1.2, height_m=2.4, steps=2), dict(t_m=7.6, width_m=1.2, height_m=2.4, steps=2)],
               balconies=[dict(t_m=6.3, width_m=4.4, level_m=4.0, depth_m=0.9)],
               gables=[dict(t0_m=0.3, t1_m=3.5, eave_m=7.4, peak_m=8.7, trim=True),
                       dict(t0_m=9.1, t1_m=12.3, eave_m=7.4, peak_m=8.7, trim=True)]),
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 12.6, 0, 13.2], kind="gable", ridge_m=10.4)]),
    chimneys=[dict(t_m=2.0, d_m=6.4, top_m=11.4, size_m=[1.2, 0.7])]),
    "12.6 m front, eave about 7.4 m, ridge 10.4 m parallel to the square.",
    "red brick with yellow brick lesenes, friezes and window heads, two small front gables at the ends, a balcony across the middle over the shop doors, a red sheet roof; bay positions.",
    RAKOON))

E.append(entry(244870153, "Kamienica, Rynek Zygmunta Augusta 9", [22.9791298, 53.8434091], dict(
    eave_m=8.6, plinth_m=0.4, blank=["left", "right"],
    colors=dict(wall="#e9c99a", trim="#f2e6cf", plinth="#9a9489", roof="#a5694f", gable="#dcbc8e", glass="#4f585c", door="#3b3432",
                frame="#f3f1ea", chimney="#a39a8c", stone="#8d8a84", ground="#e0a43c"),
    ground_m=3.3, cornice=dict(height_m=0.4), string_courses_m=[4.3],
    storeys=[dict(sill_m=0.6, height_m=2.4, width_m=2.2, surround=False, bays_t_m=[2.6, 6.0, 13.6]),
             dict(sill_m=5.3, height_m=1.8, width_m=1.3)],
    front=dict(bays_t_m=[1.6, 4.2, 6.9, 9.5, 12.2, 14.8], doors=[dict(t_m=10.2, width_m=1.4, height_m=2.6, steps=3)]),
    roof=dict(overhang_m=0.3, parts=[dict(kind="gable", ridge_m=12.0)]),
    chimneys=[dict(t_m=5.6, d_m=8.4, top_m=13.1, size_m=[1.0, 0.7]), dict(t_m=10.2, d_m=8.4, top_m=13.0, size_m=[0.9, 0.7])]),
    "16.4 m front, 15.5 m deep, front eave about 8.6 m, roof rising to 12.1 m about 10 m behind the front (drawn as a symmetric gable, so the rear slope is lower than measured).",
    "peach plaster with a yellow shop-front zone, six upper windows, shop windows and a door with steps, a rusty sheet roof with two chimneys; bay positions.",
    [photo("Augustów rynek kamienica2 18.07.2009 p.jpg", "Przykuta", "CC BY-SA 4.0", "2009-07-18")]))

E.append(entry(245868881, "Dom, ul. Wojska Polskiego 14", [22.9772561, 53.8418705], dict(
    eave_m=4.7, plinth_m=0.5,
    colors=dict(wall="#8a877c", trim="#e9e7df", plinth="#a45040", roof="#8b4036", glass="#4a5358", door="#5b2b23", rail="#3a2a26",
                stone="#a45040"),
    cornice=dict(height_m=0.35), string_courses_m=[3.5],
    storeys=[dict(sill_m=1.1, height_m=1.7, width_m=1.8, bays_t_m=[3.5, 8.3])],
    front=dict(doors=[dict(t_m=10.6, width_m=1.2, height_m=2.4, steps=1)],
               balconies=[dict(t_m=6.1, width_m=3.4, level_m=3.6, depth_m=0.9)],
               gables=[dict(t0_m=3.9, t1_m=8.3, eave_m=6.3, peak_m=7.6, projection_m=0.3, kind="arched",
                            window=dict(width_m=2.6, height_m=1.5, sill_m=4.3))]),
    roof=dict(overhang_m=0.4, parts=[dict(kind="gable", ridge_m=7.8)],
              dormers=[dict(t_m=10.0, width_m=1.2, height_m=1.1, up=0.38, color="#8b4036")]),
    chimneys=[dict(t_m=3.0, d_m=7.6, top_m=8.6)]),
    "11.7 x 14.9 m plan, eaves about 4.7 m, ridge 7.8 m, a middle front gable 7.5 m high.",
    "grey plaster on a brick plinth with white bands, the two-storey middle risalit with a segmental gable, its balcony, one dormer, the door on the right; bay positions.",
    [photo("14, Wojska Polskiego Street in Augustow.jpg", "Witia", WITIA, "2011-04-28")]))

E.append(entry(244948450, "Kamienica, ul. 3 Maja 9", [22.9814006, 53.8436490], dict(
    eave_m=7.8, plinth_m=0.6, blank=["left"],
    colors=dict(wall="#e0b8ae", trim="#e8e3db", plinth="#b9afa4", roof="#8c4a4b", glass="#46525a", door="#3a3432", rail="#3b3634",
                chimney="#e6e1d8", stone="#a9a39b"),
    cornice=dict(height_m=0.45), string_courses_m=[3.9, 4.5],
    storeys=[dict(sill_m=1.2, height_m=2.0, width_m=1.3, bays_t_m=[2.0, 5.2, 11.3, 17.2, 22.6, 25.1]),
             dict(sill_m=5.2, height_m=1.8, width_m=1.2, lintel=True, bays_t_m=[2.0, 5.2, 8.3, 11.3, 14.3, 17.2, 19.9, 22.6, 25.1])],
    front=dict(doors=[dict(t_m=8.3, width_m=1.7, height_m=2.7, steps=2), dict(t_m=14.3, width_m=1.3, height_m=2.8, steps=2, arched=True),
                      dict(t_m=19.9, width_m=1.2, height_m=2.7, steps=2, arched=True)],
               balconies=[dict(t_m=8.3, width_m=3.0, level_m=4.4), dict(t_m=19.9, width_m=2.6, level_m=4.4)]),
    roof=dict(overhang_m=0.35, parts=[dict(rect_m=[0, 26.9, 0, 12.8], kind="gable", ridge_m=12.2),
                                      dict(rect_m=[19.9, 26.9, 12.8, 30.1], kind="gable", ridge="perpendicular", ridge_m=11.0)]),
    chimneys=[dict(t_m=11.0, d_m=5.2, top_m=13.2), dict(t_m=14.0, d_m=5.2, top_m=13.2), dict(t_m=18.5, d_m=5.6, top_m=13.0)]),
    "26.9 m front, front block 12.8 m deep with eave about 7.8 m and ridge 12.2 m, a 17 m rear wing 7 m wide with its ridge at 11.0 m.",
    "pink plaster with pale bands and window heads, nine upper bays, two balconies, three doors (two round-headed), a red-brown sheet roof, three chimneys; bay positions.",
    [photo("9 3Maja Street in Augustow 01.jpg", "Witia", "CC BY 3.0", "2011-04-28")]))

E.append(entry(245162689, "Dom, ul. 3 Maja 24", [22.9841240, 53.8425882], dict(
    eave_m=4.8, plinth_m=1.0,
    colors=dict(wall="#7fc497", trim="#eef0ea", plinth="#4f4039", roof="#8f979b", glass="#56605f", door="#5a3b2e", stone="#9a6a58",
                chimney="#7d5a4c"),
    cornice=dict(height_m=0.4), string_courses_m=[3.9],
    storeys=[dict(sill_m=1.7, height_m=1.8, width_m=1.1, bays_t_m=[1.4, 2.9, 6.2, 8.9])],
    front=dict(doors=[dict(t_m=4.5, width_m=1.2, height_m=2.4, steps=6)],
               gables=[dict(t0_m=2.1, t1_m=7.3, eave_m=6.2, peak_m=7.6, roundel_m=0.22,
                            window=dict(width_m=0.85, height_m=1.5, sill_m=4.4, count=3, spacing_m=1.55))]),
    annexes=[dict(rect_m=[-1, 12.5, 13.5, 26.5], height_m=4.4, color="#79b88f", top="#7d8588")],
    roof=dict(overhang_m=0.35, parts=[dict(rect_m=[0, 11.1, 0, 13.5], kind="gable", ridge_m=7.3,
                                           gable_windows=dict(count=2, width_m=0.8, height_m=1.3, sill_m=5.2, spacing_m=2.6))]),
    chimneys=[dict(t_m=2.2, d_m=6.6, top_m=8.4), dict(t_m=7.6, d_m=6.2, top_m=8.2)]),
    "11.1 m front, front block 13.5 m deep with eaves about 4.8 m and ridge 7.3 m, a middle front gable about 7.5 m high, lower rear parts 4-6 m.",
    "green plaster on a dark plinth, white bands, the two-storey risalit with a pediment and roundel, the door with steps, two attic windows in the end wall; bay positions.",
    [photo("24, 3 Maja Street in Augustow.jpg", "Witia", WITIA, "2011-04-28")]))

E.append(entry(245162690, "Dom, ul. 3 Maja 30", [22.9845693, 53.8424157], dict(
    eave_m=5.2, plinth_m=1.3,
    colors=dict(wall="#e2c92a", trim="#f3f1e8", plinth="#6a4a3c", roof="#9a5a4c", gable="#ebe3b6", glass="#5a6468", door="#e9e2c4",
                stone="#6a4a3c", chimney="#8a6a55"),
    cornice=dict(height_m=0.5), string_courses_m=[4.3],
    storeys=[dict(sill_m=2.0, height_m=1.8, width_m=1.2, lintel=True, bays_t_m=[2.2, 5.0, 10.4, 11.9])],
    front=dict(doors=[dict(t_m=8.1, width_m=1.3, height_m=3.1, steps=5)],
               gables=[dict(t0_m=6.5, t1_m=9.7, eave_m=5.5, peak_m=7.1, window=dict(width_m=0.6, height_m=1.1, sill_m=5.3, arched=True))]),
    annexes=[dict(rect_m=[-1, 6.5, 14.6, 21], height_m=4.0, color="#dcc437", top="#8c5749")],
    blocks=[dict(rect_m=[6.3, 12.8, 2.8, 8.4], from_m=5.0, to_m=8.6, color="#ebe3b6", top="#9a5a4c")],
    roof=dict(overhang_m=0.4, parts=[dict(rect_m=[0, 13.0, 0, 14.6], kind="gable", ridge_m=8.2,
                                          gable_windows=dict(count=3, width_m=0.6, height_m=1.2, sill_m=5.6, spacing_m=1.5))]),
    chimneys=[dict(t_m=4.4, d_m=6.8, top_m=9.2)]),
    "13.0 m front, 14.6 m deep with a 4 m rear annex, eaves about 5.2 m, ridge 8.2 m, a raised block about 8.6 m high on the right half.",
    "yellow plaster with a cream upper band on a brown plinth, the recessed door with steps (drawn flush), a pediment with a round-headed window above it, the raised upper storey behind, attic windows in the end wall; bay positions.",
    [photo("30, 3 Maja Street in Augustow.jpg", "Witia", WITIA, "2011-04-28")]))

E.append(entry(244868319, "Kamienica, Rynek Zygmunta Augusta 16", [22.9776841, 53.8435424], dict(
    eave_m=7.2, plinth_m=0.5, blank=["left", "right"],
    colors=dict(wall="#a8a38b", trim="#dfddce", plinth="#8f8b7c", roof="#8a9093", glass="#4c585c", door="#e8e8e4", rail="#33373a",
                chimney="#d4b36a", stone="#a5a39a"),
    cornice=dict(height_m=0.35), string_courses_m=[4.2],
    storeys=[dict(sill_m=1.0, height_m=2.3, width_m=1.4, lintel=True, bays_t_m=[1.8, 4.1, 6.2, 8.6, 10.8]),
             dict(sill_m=5.0, height_m=1.7, width_m=1.1, bays_t_m=[2.1, 4.3, 6.4, 8.5, 10.6, 12.7])],
    front=dict(doors=[dict(t_m=12.9, width_m=1.1, height_m=2.6, steps=1)],
               balconies=[dict(t_m=2.1, width_m=2.5, level_m=4.5), dict(t_m=12.7, width_m=2.5, level_m=4.5)]),
    roof=dict(overhang_m=0.3, parts=[dict(kind="gable", ridge_m=11.8)]),
    chimneys=[dict(t_m=2.2, d_m=7.2, top_m=12.6), dict(t_m=5.4, d_m=7.2, top_m=12.6), dict(t_m=10.2, d_m=7.2, top_m=12.6),
              dict(t_m=12.3, d_m=7.2, top_m=12.6)]),
    "14.2 x 13.0 m plan, front eave about 7.2 m, ridge 11.8 m.",
    "grey-olive plaster, six upper bays with a balcony at each end, five ground-floor windows and the door on the right, a tall sheet roof with four brick chimneys; bay positions.",
    [photo("16, Rynek Zygmunta Augusta in Augustow.JPG", "Gettyng", "CC BY-SA 3.0", "2008-09-18")]))

E.append(entry(245870129, "Dom, ul. Wojska Polskiego 7", [22.9780115, 53.8424995], dict(
    eave_m=5.4, plinth_m=0.9,
    colors=dict(wall="#efdbc8", trim="#f4f2ee", plinth="#8a8582", roof="#7d8589", glass="#4a4f50", door="#3a3028", rail="#2e2e2e",
                frame="#3a3028", stone="#9a9792"),
    cornice=dict(height_m=0.4), string_courses_m=[4.0], rustication=dict(to_m=3.7, color="#e3cdb8"),
    storeys=[dict(sill_m=1.8, height_m=1.6, width_m=1.2, bays_t_m=[4.3, 5.9, 10.0])],
    front=dict(doors=[dict(t_m=1.6, width_m=1.2, height_m=2.4, steps=5), dict(t_m=7.4, width_m=1.1, height_m=2.4, steps=5)],
               balconies=[dict(t_m=5.7, width_m=3.2, level_m=4.2, depth_m=0.9)],
               gables=[dict(t0_m=2.8, t1_m=8.6, eave_m=7.0, peak_m=8.7, projection_m=0.15, roundel_m=0.25,
                            window=dict(width_m=1.0, height_m=1.7, sill_m=4.8, count=3, spacing_m=1.7))]),
    annexes=[dict(rect_m=[-1, 13, 13.0, 33], height_m=4.4, color="#d9c8b6", top="#7d8589")],
    roof=dict(overhang_m=0.35, parts=[dict(rect_m=[0, 12.0, 0, 12.9], kind="gable", ridge_m=8.7)])),
    "12.0 m front, front block 12.9 m deep, side eaves about 5.4 m, ridge 8.7 m, the middle front gable 8.5-8.7 m high, lower outbuildings behind.",
    "cream plaster, the white two-storey middle risalit with a pediment and roundel, its balcony, two doors with steps, dark window frames, a grey sheet roof; bay positions.",
    [photo("7, Wojska Polskiego Street in Augustow.jpg", "Witia", WITIA, "2011-04-28")]))

E.append(entry(244878095, "Dom parafialny, ul. ks. Skorupki 8", [22.9807816, 53.8421689], dict(
    eave_m=5.0, plinth_m=0.7,
    colors=dict(wall="#d9d2c0", trim="#efebe0", plinth="#8d877b", roof="#7c8083", glass="#4a555a", door="#4a3527", stone="#9a968c"),
    cornice=dict(height_m=0.35), 
    storeys=[dict(sill_m=1.2, height_m=1.9, width_m=1.1, bays_t_m=[2.0, 4.8, 7.6, 11.2, 16.6, 20.2, 23.0, 25.8])],
    front=dict(doors=[dict(t_m=13.9, width_m=1.5, height_m=2.7, steps=3)],
               gables=[dict(t0_m=9.6, t1_m=18.2, eave_m=7.2, peak_m=8.8,
                            window=dict(width_m=1.0, height_m=1.6, sill_m=4.9, count=3, spacing_m=2.4))]),
    roof=dict(overhang_m=0.4, parts=[dict(kind="gable", ridge_m=8.8,
                                          gable_windows=dict(count=2, width_m=0.8, height_m=1.3, sill_m=5.4, spacing_m=2.4))])),
    "27.8 x 10.9 m plan, eaves about 5.0 m, ridge 8.8 m, a middle front gable 8.6 m wide reaching the ridge height.",
    "nothing: no photograph was found, so the wall and roof colours, every opening and the door are placeholders to be replaced.",
    []))

def _albatros():
    """Assemble the two street elevations of way 244266865 in the Mostowa frame."""
    import re
    from random import Random

    # Mostowa faces decreasing d. The Młyńska elevation runs along t=0, with its far end at d=40.7.
    # Leave the oblique hall front on the mapped wall so its glazing follows the actual slope in plan.
    panel, joint, fascia = "#9ca7b2", "#c5ced4", "#49545e"
    wall, base, stone = "#a9a9a5", "#c8c6bc", "#655f59"
    glass, dark, metal = "#38525e", "#24333a", "#b9c3c6"
    roof, tread = "#626669", "#9dabae"
    blocks = []

    def block(t0, t1, d0, d1, low, high, color, top=None):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, d0, d1)], from_m=round(low, 3),
                           to_m=round(high, 3), color=color, top=top or color))

    # The upper storey projects beyond the mapped main door. Its sign fascia rises above the shallow roof.
    block(0, 13.32, 6.55, 8.53, 5.76, 9.55, panel, roof)
    block(-0.02, 13.34, 6.46, 7.12, 5.74, 10.32, panel, roof)
    block(-0.12, 13.45, 6.35, 7.2, 10.32, 10.42, fascia)
    for i in range(7):
        block(0, 13.32, 7.12 + 0.6 * i, 7.72 + 0.6 * i, 9.5, 10.32 - 0.115 * i, panel, roof)
    block(-0.08, 0.06, 11.32, 39.84, 9.39, 9.53, fascia)
    for i in range(1, 12):
        t = i * 1.11
        block(t - 0.018, t + 0.018, 6.43, 6.47, 5.75, 10.32, joint)
    for y in (6.89, 8.03, 9.17):
        block(0, 13.32, 6.42, 6.47, y, y + 0.035, joint)
    for t in (2.1, 6.48, 10.9):
        block(t - 0.14, t + 0.14, 6.63, 6.91, 2.4, 5.76, panel)
    # Open metal frame above the sign.
    for t in range(3, 12):
        block(t, t + 0.04, 6.78, 6.83, 10.42, 11.6, fascia)
    for y in (10.51, 11.55):
        block(3, 11, 6.78, 6.83, y, y + 0.045, fascia)

    # Each horizontal run is one raised piece of lettering. The small canopy sign repeats the script in red.
    lettering = [
        "   #######     #    #                  #",
        "  ##     ##    #    #                  #",
        " ##       #    #    #                  #",
        "##        #    #    #                  #",
        "##        #    #    #            ##################",
        " ####     #    #    #                  #",
        "          #    #    #                  #     ##",
        "      ##  #    #    #  ###      ### #  #    # #     ###     ###",
        "     ## # #    #    ###  ##   ##   ##  #    # ##  ##   #   ## #",
        "     #   ##    #    ##    #  ##    #   #   #   # ##    #   #",
        "    ##    #   ##   ##     #  #    ##   #  ##   # #     #   ##",
        "    #    ### ## # ## #   ##  #   ###   #  #    ###    ##    ##",
        "    #  ## # ##  ###  #  ##   #  ## #  ## #      ##   ##   #  #",
        "    ###    ##    #    ###     ##   ### ##       #####     ###",
    ]
    for t, d, y, scale, ink in ((2.18, 6.32, 6.86, 1, "#f5f6ea"), (-2.96, 14.96, 5.61, 0.26, "#832d37")):
        for i, row in enumerate(reversed(lettering)):
            x = t + i * 0.045 * scale
            for run in re.finditer("#+", row):
                block(x + run.start() * 0.087 * scale, x + (run.end() + 0.38) * 0.087 * scale, d, d + 0.15,
                      y + i * 0.15 * scale, y + (i + 1) * 0.15 * scale, ink)
    # Swept wings and the two projections of the dark bird beside the script.
    for i, (start, end) in enumerate([(0, 1), (1, 2), (1, 4), (2, 6), (3, 8), (5, 10), (6, 11), (7, 13),
                                      (8, 15), (8, 12), (7, 14), (6, 8), (6, 7), (13, 16), (14, 17), (15, 17),
                                      (16, 18), (17, 18), (18, 19), (19, 21)]):
        block(9.54 + start * 0.1, 9.54 + end * 0.1, 6.34, 6.47, 8.86 - i * 0.1, 8.96 - i * 0.1, "#1c2a32")
    block(10.65, 10.88, 6.34, 6.47, 7.6, 7.89, "#1c2a32")

    # Raised Mostowa terrace, stone returns and railings with a gap at the mapped flight of stairs.
    block(-0.45, 13.53, 3.55, 8.55, -0.8, 2.4, stone, tread)
    block(-0.48, 0.05, 3.55, 11.0, -0.8, 2.47, stone, metal)
    # Schematic fieldstone facing. Fix the seed so rebuilding never changes the pattern.
    stones = Random(244266865)
    for d0, d1, t in ((3.55, 11, -0.48), (15.4, 25.35, -3.86)):
        for i in range(5):
            d = d0 + stones.uniform(0.04, 0.55)
            while d < d1 - 0.28:
                end = min(d1, d + stones.uniform(0.29, 0.81))
                y = 0.24 + i * 0.44 + stones.uniform(0, 0.08)
                block(t - 0.035, t + 0.04, d, end, y, y + stones.uniform(0.23, 0.36),
                      stones.choice(("#726c64", "#565558", "#797167", "#5a534f")))
                d = end + stones.uniform(0.07, 0.38)
    for d in (6.9, 8.05):
        block(-0.55, -0.47, d - 0.26, d + 0.26, 0.96, 2.06, dark)
    for a, b in ((-0.45, 2.25), (6.35, 13.5)):
        block(a, b, 3.52, 3.79, 2.4, 3.0, stone, metal)
        for i in range(round(b - a) + 1):
            t = a + i * (b - a - 0.08) / round(b - a)
            block(t, t + 0.065, 3.6, 3.67, 3.0, 3.43, metal)
        block(a, b, 3.57, 3.69, 3.41, 3.48, metal)
    for d in (3.62, 5.2, 6.8, 8.4):
        block(-0.44, -0.37, d, d + 0.07, 2.4, 3.46, metal)
    for y in (2.57, 2.79, 3.01, 3.23, 3.45):
        block(-0.45, -0.36, 3.59, 8.57, y, y + 0.05, metal)
    # Light fabric parasols on the terrace. Keep the route between the steps and door clear.
    parasols = []
    for t in (0.96, 8.17, 11.58):
        block(t - 0.045, t + 0.045, 4.94, 5.03, 2.4, 5.17, metal)
        block(t - 1.59, t + 1.59, 3.64, 6.33, 4.51, 4.66, "#d0d5d9")
        parasols.append(dict(kind="hip", rect_m=[round(t - 1.6, 2), round(t + 1.6, 2), 3.63, 6.34],
                             eave_m=4.66, ridge_m=5.16, overhang_m=0, color="#f7f6f1"))
    # Entrance node 13114008482 is a shared vertex of two OSM edges. Span both with the glazed door.
    block(3.08, 5.52, 8.27, 8.56, 2.4, 5.29, dark)
    for t in (3.2, 4.37):
        block(t, t + 1.05, 8.23, 8.28, 2.58, 4.78, glass)
    for t in (4.11, 4.45):
        block(t, t + 0.055, 8.14, 8.24, 3.21, 3.84, metal)
    block(3.2, 5.4, 8.22, 8.28, 4.89, 5.18, glass)
    for t in (7.5, 10.1):
        block(t - 0.85, t + 0.85, 8.25, 8.51, 3, 5.16, glass)
    block(10.3, 12.35, 3.4, 3.6, -0.2, 2.12, dark)
    block(9.88, 12.7, 2.37, 3.61, 2.12, 2.26, fascia, metal)
    block(13.3, 13.55, 1.58, 6.55, 2.41, 6.25, base)
    for d in (1.67, 2.85, 4.03, 5.21, 6.39):
        block(13.31, 13.54, d, d + 0.047, 6.25, 7.6, joint)

    # Młyńska. The broad upper bays narrow to a close group over the canopy.
    block(-0.04, 0.1, 10.98, 40.66, -0.7, 2.17, base)
    block(-0.07, 0.05, 11, 40.66, 2.14, 2.24, fascia)
    for d in (7.95, 10.5, 13.1, 16.5, 18.05, 19.6, 21.15, 22.7, 25.75, 28.7, 31.65, 34.5, 37.4):
        half = 0.61 if 16 <= d <= 23 else 0.73
        block(-0.06, 0.05, d - half, d + half, 6.73, 8.62, dark)
        block(-0.09, -0.05, d - half + 0.08, d + half - 0.08, 6.79, 8.53, glass)
        block(-0.15, 0.05, d - half - 0.07, d + half + 0.07, 6.66, 6.74, metal)
    for d in (10.5, 13.1, 16.5, 25.75, 28.7, 31.65, 34.5, 37.4):
        block(-0.07, 0.06, d - 0.92, d + 0.92, 3.14, 5.4, dark)
        block(-0.1, -0.06, d - 0.84, d + 0.84, 3.21, 5.31, glass)
        block(-0.14, -0.08, d - 0.035, d + 0.035, 3.2, 4.84, metal)
        block(-0.14, -0.08, d - 0.84, d + 0.84, 4.8, 4.87, metal)
    for d in (34.5, 35.6, 36.7):
        block(-0.11, -0.03, d - 0.38, d + 0.38, 1.08, 1.58, dark)
    block(-0.54, 0.01, 10.18, 11.38, 5.96, 6.74, joint)
    block(-0.57, -0.53, 10.33, 11.06, 6.07, 6.65, fascia)

    # Covered side landing leading to node 13114008484. Both stair runs ascend with increasing d.
    block(-3.85, 0.05, 19.7, 25.4, -0.65, 2.54, stone, tread)
    block(-0.11, 0.05, 18.85, 24.04, 2.54, 5.44, dark)
    for d in (19.05, 20.25, 21.46, 22.28, 23.12):
        block(-0.16, -0.1, d, d + (1.07 if d < 21 else 0.73), 2.68, 5.18, glass)
    block(-0.19, -0.15, 18.89, 24.03, 4.9, 4.97, fascia)
    for d in (22.9, 23.2):
        block(-0.23, -0.15, d, d + 0.05, 3.32, 4.04, metal)
    block(-4.04, 0.09, 15.1, 25.6, 5.37, 5.54, fascia, roof)
    for d in (15.44, 20, 25.11):
        block(-3.82, -3.69, d, d + 0.13, 2.42, 5.39, fascia)
    block(-3.86, -3.63, 15.37, 19.71, -0.65, 2.54, stone, metal)
    block(-3.47, -0.86, 15.04, 15.45, 5.5, 6.25, joint)
    for t0, t1, foot, head, rise in ((2.25, 6.35, -1.54, 3.55, 2.4), (-3.64, -0.48, 15.1, 19.7, 2.54)):
        for i in range(14):
            d0 = foot + i * (head - foot) / 14
            d1 = foot + (i + 1) * (head - foot) / 14
            y = rise * (i + 1) / 14
            block(t0, t1, d0, d1, -0.55, y, "#7b898e", tread)
            for t in ((t0 - 0.2, t1) if t0 > 0 else (t1,)):
                block(t, t + 0.2, d0, d1, -0.6, y + 0.42, stone if t0 > 0 else base, metal)

    # Low boxes approximate raised patches in NMPT. Their function is unknown.
    for t0, t1, d0, d1, top in [(4.1, 5.4, 14.6, 15.6, 11.2), (5.5, 13, 18.22, 19.45, 11.1),
                                (6, 11.8, 24.72, 25.94, 11.1), (11.4, 12.4, 25.9, 28.8, 10.9),
                                (2.2, 7.8, 31.42, 33.25, 10.5), (22, 23, 9, 12.4, 8.15),
                                (23, 29.3, 11.66, 12.55, 8.2)]:
        block(t0, t1, d0, d1, 9.5 if t0 < 13 else 7.2, top, "#777b7b", "#8a8e8d")

    return entry(244266865, "Restauracja Albatros, ul. Mostowa 3", [22.9814148, 53.8448010], dict(
        eave_m=7.6, plinth_m=2.42, blank=["left", "right", "back"],
        colors=dict(wall=panel, trim=joint, plinth=stone, roof=roof, glass="#844d38", door=dark, frame=metal),
        cornice=dict(height_m=0.11), rustication=dict(step_m=3.73, to_m=6.5, color=fascia),
        front=dict(bays_t_m=[round(14.98 + i * 1.03, 2) for i in range(12)]),
        storeys=[dict(sill_m=y, height_m=h, width_m=0.95, bars=False, no_sill=True)
                 for y, h in ((3.09, 0.65), (3.83, 1.42), (5.34, 0.75))],
        annexes=[dict(rect_m=[-1, 13.33, 8.35, 39.8], height_m=9.5, color=wall),
                 dict(rect_m=[-1, 5.55, 39.8, 44], height_m=5.6, color=wall),
                 dict(rect_m=[5.55, 9.22, 39.8, 44], height_m=9.0, color=wall),
                 dict(rect_m=[9.22, 13.33, 39.8, 44], height_m=5.3, color=wall),
                 dict(rect_m=[13.33, 32, 6.8, 14], height_m=7.25),
                 dict(rect_m=[13.33, 32, 14, 21.04], height_m=7.0),
                 dict(rect_m=[13.33, 17, 21.04, 25], height_m=6.3),
                 dict(rect_m=[13.33, 16, 31, 35.2], height_m=2.25)],
        blocks=blocks,
        roof=dict(overhang_m=0.08, parts=[dict(kind="gable", ridge="perpendicular", rect_m=[0, 13.25, 7.2, 39.8],
                                              eave_m=9.5, ridge_m=9.85), *parasols])),
        "The roughly 32 x 13 m Młyńska wing has a very shallow roof (edges about 9.3-9.6 m, centre about 9.8 m). "
        "The projecting Mostowa fascia reaches about 10.3 m at d=6.7 m. The hall falls from 7.6 to 6.9 m, "
        "approximated by flat sections. The rear projection is about 9 m between lower roofs around 5-6 m. "
        "The terrace is about 2.3 m and the side canopy about 5.5 m. "
        "Tree crowns obscure part of the long wall.",
        "The 2024 corner view shows a grey panel grid, white Albatros script, dark bird, open roof frame, "
        "warm gridded hall glazing, stone-faced terrace with white parasols and two stairways. The square return has windows and "
        "a covered side entrance. OSM entrance nodes 13114008482 and 13114008484 locate the Mostowa and "
        "Młyńska doors respectively. Opening sizes and spacing, colours, lettering, masonry, parasols, steps, railings, "
        "roof projections, annex divisions and obscured details are estimates. Unseen yard walls are left plain.",
        [photo("Albatros Augustów.jpg", "Lesnydzban", "CC BY 4.0", "2024-09-07")])


E.append(_albatros())

path = "architecture.json"
old = json.load(open(path))
keep = [e for e in old if e["recipe"] != "town_house"]
json.dump(keep + E, open(path, "w"), ensure_ascii=False, indent=1)
print(len(keep), "kept,", len(E), "town houses written")
