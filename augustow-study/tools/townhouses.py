"""Write the town_house entries of architecture.json (run from the study folder). Each value is either measured from
GUGiK NMPT - NMT (eave, ridge, plan) or read off the named Commons photograph (openings, colours, ornaments)."""
from math import cos, radians, sin
import json
import os
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from market import rail, stairs  # noqa: E402
from mur import mur_pamieci  # noqa: E402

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
def wrought_balcony(t0, t1, level, deep=1.0, color="#3b3230", slab="#8a7466"):
    """A balcony of wrought iron: a dense lattice with rings between two bands, on three curved brackets."""
    out = [dict(rect_m=[t0, t1, -deep, 0], from_m=level - .14, to_m=level, color=slab, top=slab)]
    for y in (.06, .2, .8, .95):
        out += [dict(rect_m=[t0, t1, -deep, -deep + .035], from_m=level + y, to_m=level + y + .035, color=color, top=color), *(dict(rect_m=[t, t + .035, -deep, 0], from_m=level + y, to_m=level + y + .035, color=color, top=color) for t in (t0, t1 - .035))]
    n = round((t1 - t0) / .16)
    out += [dict(rect_m=[t0 + k * (t1 - t0) / n - .011, t0 + k * (t1 - t0) / n + .011, -deep, -deep + .022], from_m=level, to_m=level + .97, color=color, top=color) for k in range(n + 1)]
    out += [dict(rect_m=[t - .011, t + .011, -deep * (k + .5) / 6, -deep * (k + .5) / 6 + .022], from_m=level, to_m=level + .97, color=color, top=color) for t in (t0 + .02, t1 - .02) for k in range(6)]
    m = round((t1 - t0) / .4)
    out += [dict(rect_m=[t - h, t + h, -deep - .01, -deep + .03], from_m=level + .5 - w, to_m=level + .5 + w, color=color, top=color) for k in range(m) for t in [t0 + (k + .5) * (t1 - t0) / m] for h, w in ((.13, .05), (.05, .13))]
    for t in (t0 + .3, (t0 + t1) / 2, t1 - .3):
        out += [dict(rect_m=[t - .05, t + .05, -deep * (1 - .22 * k), 0], from_m=level - .24 - .1 * k, to_m=level - .13 - .1 * k, color=color, top=color) for k in range(5)]
    return out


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
    eave_m=9.4, plinth_m=0.7, ground_m=4.0, blank=["left", "right"], walls="brick", ground_walls=None,
    colors=dict(wall="#c7a56c", ground="#d8b668", trim="#f4f0e6", surround="#9c6b5d", plinth="#7d766b", roof="#463a35",
                glass="#4b5960", door="#d9d6cf", chimney="#b38d5e", stone="#6b6763"),
    cornice=dict(height_m=0.45, dentils=True), string_courses_m=[4.1, 8.0],
    storeys=[dict(sill_m=1.3, height_m=2.2, width_m=1.1, bays_t_m=[1.9, 4.9, 6.4, 11.2, 12.7, 15.7]),
             dict(sill_m=5.3, height_m=2.1, width_m=1.2, surround=True, pediment=True, apron=True,
                  bays_t_m=[1.9, 4.6, 6.6, 8.8, 11.0, 13.0, 15.7])],
    front=dict(doors=[dict(t_m=8.8, width_m=1.5, height_m=2.8, steps=0)], balconies=[],
               parapets=[dict(t0_m=0.2, t1_m=3.5, height_m=0.85, color="#b98f62"), dict(t0_m=14.1, t1_m=17.4, height_m=0.85, color="#b98f62")]),
    blocks=[*wrought_balcony(7.2, 10.4, 5.0, 1.05), *stairs(6.9, 9.0, .68, 4, "#8d8a84", d=-1.5), dict(rect_m=[6.9, 17.4, -1.5, 0], from_m=-.3, to_m=.68, color="#a5a29c", top="#b3b0aa"),
            *rail(9.1, 17.4, -1.48, .68, 1.0, "#77797a", 1.2), dict(rect_m=[9.1, 17.4, -1.49, -1.46], from_m=1.15, to_m=1.19, color="#77797a", top="#77797a"), dict(rect_m=[3.1, 3.6, -.55, -.1], from_m=-.1, to_m=1.45, color="#c03a2e", top="#a83227"),
            *(dict(rect_m=[t - .2, t + .2, .1, .5], from_m=10.2, to_m=11.0, color="#b3734f", top="#b3734f", shape="column") for t in (.4, 3.3, 14.3, 17.2)), *(dict(rect_m=[t - .24, t + .24, .06, .54], from_m=10.9, to_m=11.4, color="#c08a5f", top="#c08a5f", shape="sphere") for t in (.4, 3.3, 14.3, 17.2)),
            *(dict(rect_m=[t - .8, t + .8, -.05, 0], from_m=7.95 + .1 * k, to_m=8.02 + .1 * k, color="#9c6b5d", top="#9c6b5d") for t in (1.9, 4.6, 6.6, 8.8, 11.0, 13.0, 15.7) for k in (1, 3))],
    annexes=[dict(rect_m=[-1, 19, 14.4, 20], height_m=4.1, color="#cdbf9f", top="#6a6a68")],
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 17.6, 0, 14.3], kind="gable", ridge_m=12.7)],
              dormers=[dict(t_m=t, width_m=1.5, height_m=1.5, up=0.1, color="#4a3a30") for t in (1.9, 5.4, 8.8, 12.2, 15.7)]),
    chimneys=[dict(t_m=6.3, d_m=8.2, top_m=13.9, size_m=[2.2, 0.9]), dict(t_m=11.3, d_m=8.2, top_m=13.9, size_m=[2.2, 0.9])]),
    "17.6 m front, main block 14.2 m deep with a 4 m rear annex, front eave about 9.4 m, ridge 12.7 m (dormer tops 13.3 m).",
    "yellow brick upper floor with terracotta window surrounds and pediments, a plastered ground floor, a balcony with a dark iron railing over the entrance, five dormers, two brick parapets with urns, two wide chimneys; bay positions.",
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
    eave_m=8.9, plinth_m=0.7, blank=["right"], facades=dict(left=dict(bays_m=[], color="#a39b8d")),      # the bare, weathered party wall towards no. 7
    colors=dict(wall="#ebe7de", trim="#f8f5ef", plinth="#9a9489", roof="#84877f", glass="#4a3a36", door="#4a2622", rail="#2c2c2c",
                stone="#8d8a84", side="#a39b8d", gable="#a39b8d", frame="#6b3a32"),
    cornice=dict(height_m=0.45, dentils=True), string_courses_m=[4.3],
    storeys=[dict(sill_m=1.4, height_m=2.2, width_m=1.2, bays_t_m=[4.6, 8.8, 11.7]),
             dict(sill_m=5.1, height_m=2.3, width_m=1.2, lintel=True, bays_t_m=[1.7, 4.6, 6.7, 8.8, 11.7])],
    front=dict(doors=[dict(t_m=1.7, width_m=1.4, height_m=3.0, steps=4)],
               balconies=[dict(t_m=6.7, width_m=3.8, level_m=4.7)],
               gables=[dict(t0_m=0.2, t1_m=3.2, eave_m=9.4, peak_m=10.9, projection_m=0.25, quoins=True,
                            window=dict(width_m=0.8, height_m=1.25, sill_m=8.55, arched=True)),
                       dict(t0_m=10.2, t1_m=13.2, eave_m=9.4, peak_m=10.9, projection_m=0.25, quoins=True,
                            window=dict(width_m=0.8, height_m=1.25, sill_m=8.55, arched=True))]),
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 13.4, 0, 14.0], kind="gable", ridge_m=11.6, gable_windows=dict(count=2, width_m=.6, height_m=.95, sill_m=9.1, spacing_m=1.9))]),
    chimneys=[dict(t_m=5.0, d_m=7.4, top_m=12.4), dict(t_m=9.5, d_m=7.4, top_m=12.4)]),
    "13.4 m front, 14 m deep, front eave about 8.9 m, ridge 11.6 m.",
    "white plaster, two end risalits with pediments and round-headed attic windows, a dentil cornice, the middle balcony, the pharmacy door with steps in the left risalit; bay positions.",
    [photo("8, Rynek Zygmunta Augusta in Augustow.jpg", "Witia", WITIA, "2011-05-01"),
     photo("Augustów rynek kamienica2 18.07.2009 p.jpg", "Przykuta", "CC BY-SA 4.0", "2009-07-18")]))

E.append(entry(244868317, "Kamienica, Rynek Zygmunta Augusta 12 / ul. Wojska Polskiego 2", [22.9786124, 53.8431447], dict(
    eave_m=7.2, plinth_m=0.6, blank=["right"],
    colors=dict(wall="#dfd6bf", trim="#e8e3d7", plinth="#77705f", roof="#565a5d", glass="#4a555b", door="#1f1f1f", rail="#c9a36a",
                stone="#a39d92"),
    cornice=dict(height_m=0.4), string_courses_m=[3.7],
    storeys=[dict(sill_m=1.3, height_m=1.9, width_m=1.2), dict(sill_m=4.6, height_m=1.9, width_m=1.1)],
    front=dict(bays_t_m=[1.7, 4.7, 7.7, 10.7]),
    pilasters=dict(at_t_m=[0.3, 12.1], width_m=0.5, color="#ece6d6"),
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
    # Ściegiennego is the long front. The 3 Maja elevation runs from the adjoining house towards the cut corner.
    eave_m=9.68, plinth_m=0.86, ground_m=4.98,
    colors=dict(wall="#dce8df", ground="#dae1d6", trim="#f3f4ea", surround="#eff1e5", side="#e9e9df",
                plinth="#665652", roof="#8f979c", gable="#e9e9e2", glass="#586572", frame="#d1d1c5",
                door="#8a8980", stone="#b29e8c", chimney="#c4c6bd", rail="#22262a"),
    cornice=dict(height_m=0.38, dentils=True), rustication=dict(to_m=4.65, step_m=0.47, color="#a6b0a5"),
    pilasters=dict(at_t_m=[2.15, 5.48, 14.06, 19.47, 23.1], from_m=5.1, width_m=0.36, color="#e5eee4"),
    storeys=[dict(sill_m=1.84, height_m=2.04, width_m=1.16),
             dict(sill_m=5.78, height_m=2.21, width_m=1.24, surround=True, lintel=True)],
    corners=[dict(at="front-left", kind="chamfer", size_m=1.94, bays_m=[1.36],
                  storeys=[dict(sill_m=1.84, height_m=2.04, width_m=1.16),
                           dict(sill_m=5.05, height_m=2.94, width_m=1.43, surround=True, lintel=True)],
                  doors=[dict(t_m=1.36, width_m=1.43, height_m=3.88, color="#586572")],
                  balconies=[dict(t_m=1.36, width_m=2.64, level_m=5.02, depth_m=1.12)],
                  attic=dict(kind="arched", m0_m=0.04, m1_m=2.68, height_m=0.67, balls=True))],
    front=dict(bays_t_m=[3.55, 6.78, 12.88, 15.57, 18.06, 21.31],
               doors=[dict(t_m=18.06, width_m=1.28, height_m=3.88, color="#586572")],
               balconies=[dict(t_m=9.85, width_m=3.16, level_m=9.45, depth_m=1.95),
                          dict(t_m=15.57, width_m=2.9, level_m=5.02, depth_m=1.23)],
               gables=[
                   # Three bays above the ordinary eaves, with a low roof behind a panelled parapet.
                   dict(t0_m=5.48, t1_m=14.22, eave_m=12.17, peak_m=13.27, kind="stepped", steps=1,
                        openings=[dict(offset_m=x, width_m=1.14, sill_m=9.84, height_m=1.65) for x in (-3.03, 3.03)]
                                 + [dict(width_m=1.28, sill_m=9.45, height_m=2.04)]),
                   # The stair projects below the high balcony. Its arched light straddles the floor line.
                   dict(t0_m=8.24, t1_m=11.46, projection_m=0.49, eave_m=9.24, peak_m=9.36,
                        kind="arched", plain=True, trim=False, oculus=dict(level_m=8.05, radius_m=0.48),
                        openings=[dict(door=True, width_m=1.05, height_m=2.35, steps=1),
                                  dict(width_m=1.22, height_m=3.35, sill_m=3.58, arched=True, surround=True)])],
               parapets=[dict(t0_m=19.16, t1_m=23.28, height_m=0.92, urns=False)]),
    facades=dict(
        left=dict(bays_m=[1.35, 3.08, 5.7, 8.22, 10.74, 13.28],
                  balconies=[dict(t_m=2.22, width_m=3.15, level_m=5.02, depth_m=0.72)],
                  parapets=[dict(t0_m=0.15, t1_m=4.34, height_m=0.92, urns=False)]),
        right=dict(color="#e9e9e2", bays_m=[4.12, 6.72, 8.75],
                   storeys=[dict(sill_m=1.86, height_m=2.04, width_m=1.16),
                            dict(sill_m=5.83, height_m=2.1, width_m=1.24)],
                   doors=[dict(t_m=8.75, width_m=1.26, height_m=3.92, color="#586572")])),
    roof=dict(overhang_m=0.24, parts=[
        dict(rect_m=[6.65, 23.55, 0, 10.62], kind="gable", ridge_m=13.24,
             gable_windows=dict(count=2, width_m=0.98, height_m=1.4, sill_m=9.74, spacing_m=1.78)),
        # A short hip closes the cross roof over the corner, below the taller perpendicular ridge.
        dict(rect_m=[0, 12.25, 0, 10.62], kind="hip", ridge_m=13.3),
        # Return the front of the tall ridge into a hip behind the attics. Its far end is a party gable.
        dict(rect_m=[0, 15.28, 0, 17.03], kind="hip", ridge="perpendicular", ridge_m=14.06),
        dict(rect_m=[0, 15.28, 7.7, 17.03], kind="gable", ridge="perpendicular", ridge_m=14.02),
        # A narrow return just below the verge traces the two sloping mouldings on the rendered gable.
        dict(rect_m=[23.27, 23.565, 0, 10.62], kind="gable", eave_m=9.32, ridge_m=12.88,
             overhang_m=0, color="#eaeae2")],
        dormers=[dict(t_m=15.98, width_m=1.67, height_m=1.24, up=0.13, color="#858b8e"),
                 dict(t_m=17.6, width_m=1.56, height_m=1.15, up=0.15, color="#858b8e", side="back")]),
    chimneys=[dict(t_m=8.03, d_m=11.35, top_m=14.87, size_m=[0.78, 2.45]),
              dict(t_m=20.12, d_m=5.79, top_m=13.62, size_m=[0.71, 0.62])],
    blocks=[
        # Shallow concentric treads meet the diagonal door above the plinth.
        *[dict(shape="column", rect_m=[1.19-r, 1.19+r, 1.19-r, 1.19+r],
               from_m=0.16*k, to_m=0.16*(k+1), color="#b4a698")
          for k, r in enumerate((2.02, 1.84, 1.66, 1.48, 1.3, 1.12))],
        # Panelled base to the glazed bank door and short iron handrails on the curved flight.
        *[dict(rect_m=[t-0.052, t+0.052, d-0.052, d+0.052], from_m=0.95, to_m=1.77, color="#b9bdb7", top="#d0d1c7")
          for k in range(-5, 6) for t, d in [(0.92+0.092*k, 0.9-0.092*k)]],
        *[dict(rect_m=[t-0.034, t+0.034, d-0.034, d+0.034], from_m=y, to_m=y+0.95, color="#35393d")
          for sign in (-1, 1) for k in range(5) for t, d, y in [
              (0.72+sign*0.68-0.156*k, 0.72-sign*0.68-0.156*k, 0.8-0.16*k)]],
        *[dict(rect_m=[t-0.03, t+0.03, d-0.03, d+0.03], from_m=y, to_m=y+0.065, color="#35393d", top="#35393d")
          for sign in (-1, 1) for k in range(17) for t, d, y in [
              (0.72+sign*0.68-0.039*k, 0.72-sign*0.68-0.039*k, 1.73-0.04*k)]],
        # Parallel flights either side of the shop landing. The yard steps run out towards the gate.
        *[dict(rect_m=[17.28-0.28*k, 18.84+0.28*k, -1.02, 0], from_m=0.17*(5-k), to_m=0.17*(6-k),
               color="#907767", top="#ac9480") for k in range(6)],
        *[dict(rect_m=[23.38, 24.12+0.29*k, 7.89-0.07*k, 9.61+0.07*k], from_m=0.17*(5-k), to_m=0.17*(6-k),
               color="#b4a18c", top="#d0bfa8") for k in range(6)],
        *[dict(rect_m=[t-0.025, t+0.025, -1.04, -0.99], from_m=y, to_m=y+0.87, color="#25282b")
          for sign in (-1, 1) for k in range(6) for t, y in [(18.06+sign*(0.74+0.28*k), 1.02-0.17*k)]],
        dict(rect_m=[17.3, 18.82, -1.04, -0.99], from_m=1.84, to_m=1.9, color="#25282b"),
        *[dict(rect_m=[t-0.02, t+0.02, -1.04, -0.99], from_m=1, to_m=1.86, color="#25282b")
          for t in (17.57, 17.82, 18.06, 18.3, 18.55)],
        *[dict(rect_m=[t-0.16, t+0.16, -1.04, -0.99], from_m=y, to_m=y+0.06, color="#25282b")
          for sign in (-1, 1) for k in range(5) for t, y in [(18.06+sign*(0.88+0.28*k), 1.7-0.17*k)]],
        # Thin guard on the yard side of the steps, leaving the gate side open.
        *[dict(rect_m=[t-0.025, t+0.025, d-0.025, d+0.025], from_m=y, to_m=y+0.81, color="#333734")
          for k in range(6) for t, d, y in [(24.03+0.29*k, 7.98-0.07*k, 1.02-0.17*k)]],
        *[dict(rect_m=[t-0.05, t+0.05, d-0.03, d+0.03], from_m=y, to_m=y+0.065, color="#333734")
          for k in range(21) for t, d, y in [(24.03+0.0725*k, 7.98-0.0175*k, 1.8-0.0425*k)]],
        # The green bank fascia turns onto the first two bays of Ściegiennego.
        dict(rect_m=[-0.22, 0.03, 1.96, 16.97], from_m=4.03, to_m=4.76, color="#08754d"),
        dict(rect_m=[1.95, 7.94, -0.22, 0.03], from_m=4.03, to_m=4.76, color="#08754d"),
        *[dict(rect_m=[-0.25, -0.21, d0, d1], from_m=4.12, to_m=4.72, color="#e9ece8")
          for d0, d1 in ((2, 6.53), (7.21, 11.59), (12.27, 16.13))],
        *[dict(rect_m=[t0, t1, -0.25, -0.21], from_m=4.12, to_m=4.72, color="#e9ece8")
          for t0, t1 in ((1.99, 4.12), (4.91, 7.89))],
        dict(rect_m=[-0.99, -0.15, 12.02, 12.15], from_m=4.02, to_m=4.76, color="#08754d", top="#08754d"),
        # Projecting mouldings stop at the stair window and return around the yard end.
        *[dict(rect_m=rect, from_m=y, to_m=y+h, color=tint, top="#848682")
          for y, h, out, tint in ((0.86, 0.09, 0.12, "#bebfb3"), (4.91, 0.14, 0.16, "#f3f4ea"),
                                  (5.06, 0.05, 0.2, "#c5c6b9"), (8.63, 0.08, 0.14, "#f3f4ea"))
          for rect in ([1.94, 8.25, -out, 0.02], [11.45, 23.42, -out, 0.02], [-out, 0.02, 1.94, 17.03],
                       [23.38, 23.42+out, -out, 10.63])],
        *[dict(rect_m=rect, from_m=9.52, to_m=9.69, color="#f3f4ea", top="#646863")
          for rect in ([1.92, 5.51, -0.32, 0.05], [14.2, 23.64, -0.32, 0.05], [-0.32, 0.05, 1.92, 17.03])],
        # Broken joints in the two courses of darker stone.
        *[dict(rect_m=[t, t+0.77, -0.085, -0.05], from_m=y, to_m=y+0.38, color=tint, top=tint)
          for y, start in ((0.04, 2), (0.46, 2.4)) for i in range(25) for t in [start+0.81*i]
          if t+0.77 < 8.24 or 11.46 < t < 17.15 or t > 18.8
          for tint in [("#715f56", "#796962", "#564947", "#665150")[i%4]]],
        *[dict(rect_m=[23.44, 23.493, d, d+0.78], from_m=y, to_m=y+0.38, color=tint, top=tint)
          for y, start in ((0.04, 0.04), (0.46, 0.45)) for i in range(9) for d in [start+0.83*i]
          for tint in [("#796962", "#564947", "#665150")[i%3]]],
        *[dict(rect_m=[-0.08, 0, d, d+0.78], from_m=y, to_m=y+0.38, color=tint, top=tint)
          for y, start in ((0.04, 2.28), (0.46, 2.68)) for i in range(17) for d in [start+0.84*i]
          for tint in [("#715f56", "#796962", "#564947", "#665150")[i%4]]],
        # Sill flashings, lintel caps and raised keys above the rusticated openings.
        *[dict(rect_m=rect, from_m=y, to_m=y+h, color=tint, top="#777873")
          for y, h, radius, out, tint in ((3.99, 0.42, 0.15, 0.1, "#eaeade"), (5.67, 0.07, 0.94, 0.2, "#888c88"),
                                          (8.44, 0.09, 1.02, 0.22, "#f3f4ea"))
          for rect in ([[t-radius, t+radius, -out, 0] for t in (3.55, 6.78, 12.88, 15.57, 18.06, 21.31)]
                       + [[-out, 0, d-radius, d+radius] for d in (3.75, 6.29, 8.81, 11.33, 13.95, 15.68)])],
        # Balcony doors meet their slabs. Narrow shadow lines set off the upper window surrounds.
        *[dict(rect_m=rect, from_m=5.03, to_m=5.79, color=tint, top=tint)
          for radius, out, tint in ((0.76, 0.17, "#eff1e5"), (0.62, 0.21, "#586572"), (0.035, 0.24, "#d1d1c5"))
          for rect in ([15.57-radius, 15.57+radius, -out, 0], [-out, 0, 13.95-radius, 13.95+radius])],
        *[dict(rect_m=rect, from_m=low, to_m=high, color="#c6cdc3", top="#c6cdc3")
          for a, b, low, high in ((-0.76, -0.71, 5.75, 8.08), (0.71, 0.76, 5.75, 8.08), (-0.76, 0.76, 8.08, 8.15))
          for rect in ([[t+a, t+b, -0.11, 0] for t in (3.55, 6.78, 12.88, 15.57, 18.06, 21.31)]
                       + [[-0.11, 0, d+a, d+b] for d in (3.75, 6.29, 8.81, 11.33, 13.95, 15.68)])],
        # Faceted consoles rising to the balcony slabs, including the pair across the chamfer.
        *[dict(rect_m=[t-0.13, t+0.13, -out-run, -out+0.04], from_m=y-1.42+0.15*k, to_m=min(y-0.18, y-1.27+0.15*k),
               color="#e8ece0", top="#e8ece0")
          for centre, spread, y, out in ((9.85, 1.1, 9.45, 0.49), (15.57, 1.04, 5.02, 0))
          for t in (centre-spread, centre+spread)
          for k, run in enumerate((0.2, 0.21, 0.24, 0.3, 0.39, 0.51, 0.67, 0.86, 1.1))],
        *[dict(rect_m=[t-run-0.1, t+0.12, 1.94-t-run-0.1, 2.06-t], from_m=3.63+0.19*k, to_m=min(4.84, 3.82+0.19*k),
               color="#e8ece0", top="#e8ece0")
          for t in (0.26, 1.68) for k, run in enumerate((0.09, 0.11, 0.14, 0.19, 0.27, 0.39, 0.56))],
        # Infill to the wrought iron fronts and returns. On the diagonal, t+d is constant along each rail.
        *[dict(rect_m=[t-r, t+r, d-r, d+r], from_m=y+low, to_m=y+high, color="#26292b", top="#26292b")
          for t, d, y in ([(9.85+0.344*k, -1.92, 9.45) for k in range(-4, 5)]
                          + [(15.57+0.355*(k+0.5), -1.2, 5.02) for k in range(-4, 4)]
                          + [(0.21+0.228*(k+0.5), 0.19-0.228*(k+0.5), 5.02) for k in range(-4, 4)])
          for r, low, high in ((0.021, 0.08, 0.95), (0.055, 0.37, 0.58), (0.04, 0.18, 0.26), (0.04, 0.71, 0.79))],
        *[dict(rect_m=[t-0.024, t+0.024, d-0.024, d+0.024], from_m=y, to_m=y+0.94, color="#242729")
          for sign in (-1, 1) for t, d, y in (
              [(9.85+sign*1.55, -0.25*k, 9.45) for k in range(1, 8)]
              + [(15.57+sign*1.42, -0.24*k, 5.02) for k in range(1, 5)]
              + [(0.98+sign*0.91-0.155*k, 0.96-sign*0.91-0.155*k, 5.02) for k in range(1, 5)])],
        *[dict(rect_m=[centre-r, centre+r, -out-0.02, -out+0.02], from_m=y+h, to_m=y+h+0.034, color="#22262a")
          for centre, r, out, y in ((9.85, 1.57, 1.92, 9.45), (15.57, 1.44, 1.2, 5.02)) for h in (0.2, 0.78)],
        # Panelling on the stair door and a divided fanlight and oculus.
        *[dict(rect_m=[9.85-r, 9.85+r, -0.615, -0.57], from_m=low, to_m=high, color="#bbbcb1")
          for r, low, high in ((0.42, 0.33, 0.77), (0.42, 0.88, 1.95), (0.42, 2.04, 2.39),
                               (0.6, 6.29, 6.34), (0.025, 6.3, 6.92), (0.48, 8.03, 8.07), (0.024, 7.57, 8.53))],
        *[dict(rect_m=[t-0.016, t+0.016, -0.625, -0.59], from_m=3.59, to_m=6.3, color="#bcbcb1")
          for t in (9.41, 9.63, 10.07, 10.29)],
        *[dict(rect_m=[t-0.055, t+0.055, -0.63, -0.57], from_m=2.61, to_m=2.99, color="#eaeade")
          for t in (9.31, 9.56, 10.14, 10.39)],
        dict(rect_m=[9.69, 10.01, -0.66, -0.57], from_m=2.58, to_m=3.19, color="#f0f0e2"),
        # Flashing on the two shoulders of the raised floor.
        *[dict(rect_m=[t-0.22, t+0.22, 0.4, 3.78], from_m=12.16, to_m=12.2, color="#515861")
          for t in (5.66, 14.04)],
        # Raised centre with a blind niche, curved shoulders and a shallow triangular crown.
        dict(rect_m=[8.73, 10.97, -0.17, 0.25], from_m=12.03, to_m=14.66, color="#e2ece3"),
        *[dict(rect_m=[9.85-r, 9.85+r, -0.15, 0.24], from_m=13.32+0.12*k, to_m=13.445+0.12*k, top="#747a75")
          for k, r in enumerate((1.68, 1.46, 1.33, 1.24, 1.18, 1.15, 1.13))],
        *[dict(rect_m=[9.85-r, 9.85+r, -0.22, 0.29], from_m=14.65+0.03*k, to_m=14.68+0.03*k,
               color="#edf0e6", top="#777e7a") for k in range(20) for r in [1.24-0.056*k]],
        *[dict(rect_m=[9.85-r, 9.85+r, -0.21, -0.15], from_m=low, to_m=high, color="#c6d3ca", top="#d4ddd4")
          for r, low, high in ((0.52, 12.05, 13.68), (0.49, 13.68, 13.84), (0.42, 13.84, 13.99),
                               (0.31, 13.99, 14.1), (0.17, 14.1, 14.15))],
        *[dict(rect_m=[t-0.16, t+0.16, -0.23, 0.26], from_m=12.02, to_m=top, color="#eff2e7", top="#949990")
          for t, top in ((5.67, 13.43), (8.9, 14.64), (10.8, 14.64), (14.03, 13.43))],
        *[dict(shape="sphere", rect_m=[t-0.17, t+0.17, -0.17, 0.17], from_m=y, to_m=y+0.35, color="#e8e9dc")
          for t, y in ((5.67, 13.43), (8.9, 14.82), (9.85, 15.25), (10.8, 14.82), (14.03, 13.43))],
        *[dict(rect_m=[t-1.22, t+1.22, -0.045, 0.03], from_m=low, to_m=low+0.075, color="#edf1e8")
          for t in (7.26, 12.44) for low in (12.36, 12.99)],
        *[dict(rect_m=[t-0.04, t+0.04, -0.045, 0.03], from_m=12.43, to_m=12.99, color="#edf1e8")
          for t in (6.08, 8.44, 11.26, 13.62)],
        *[dict(rect_m=[5.5+0.39*k, 5.69+0.39*k, -0.18, 0], from_m=11.72, to_m=11.89, color="#eceee4")
          for k in range(23)],
        # Low parapets with three pedestals each, outer bowls and a central ball.
        *[dict(rect_m=[t-r, t+r, d-r, d+r], from_m=y, to_m=top, shape=shape, color="#e8eee3", top="#838983")
          for t, d in ((19.37, 0.14), (21.22, 0.14), (23.07, 0.14), (0.14, 12.9), (0.14, 14.78), (0.14, 16.64))
          for r, y, top, shape in ((0.2, 9.68, 10.76, "box"), (0.25, 10.76, 10.84, "box"),
                                  (0.13, 10.84, 10.95, "column"),
                                  (0.17, 10.95, 11.29, "sphere") if t == 21.22 or d == 14.78 else (0.24, 10.95, 11.13, "sphere"))],
        # Plain yard gable. Mask the banded joints and carry only the end returns of the main cornice.
        dict(rect_m=[23.38, 23.451, 0, 10.62], from_m=0.95, to_m=4.91, color="#e3e3d8"),
        dict(rect_m=[23.39, 23.55, 0.67, 10.04], from_m=8.68, to_m=9.68, color="#e9e9e2", top="#e9e9e2"),
        *[dict(rect_m=[23.45, 23.6, d-0.76, d+0.76], from_m=y, to_m=y+0.06, color="#868a84")
          for d in (4.12, 6.72, 8.75) for y in (1.72, 5.69) if d != 8.75 or y > 5],
        # Slightly recessed frames on the plain gable and short dentilled cornice returns.
        *[dict(rect_m=[23.48, 23.55, d-0.68, d+0.68], from_m=y, to_m=y+0.056, color="#b3b4aa")
          for d in (4.12, 6.72, 8.75) for y in (3.95, 8) if d != 8.75 or y > 5],
        *[dict(rect_m=[23.38, 23.72, d, d+0.75], from_m=9.43, to_m=9.67, color="#f1f0e7")
          for d in (-0.12, 9.96)],
        # Small lozenge lights, built as thin horizontal sections in the rendered end wall.
        *[dict(rect_m=[23.42, depth, d-r, d+r], from_m=10.21+0.022*k, to_m=10.232+0.022*k, color=tint, top=tint)
          for d in (2.54, 8.08) for depth, tint, n in ((23.59, "#f9f8ef", 15), (23.62, "#59636a", 10))
          for k in range(-n, n+1) for r in [0.022*(n+0.65-abs(k))]],
        # Sills below the attic lights, security bars, door panels and the shallow metal canopy on two brackets.
        *[dict(rect_m=[23.57, 23.73, d-0.73, d+0.73], from_m=9.6, to_m=9.66, color="#747872")
          for d in (4.42, 6.2)],
        *[dict(rect_m=[23.51, 23.54, d-0.57, d+0.57], from_m=y, to_m=y+0.026, color="#bbbcb8")
          for d in (4.12, 6.72) for y in (2.12, 2.49, 2.86, 3.59)],
        *[dict(rect_m=[23.51, 23.54, d-0.014, d+0.014], from_m=1.87, to_m=3.9, color="#bbbcb8")
          for centre in (4.12, 6.72) for d in (centre-0.34, centre+0.34)],
        *[dict(rect_m=[23.49, 23.56, d0, d1], from_m=low, to_m=high, color="#cdcfc6")
          for d0, d1, low, high in ((8.1, 9.4, 1.02, 1.92), (8.1, 8.33, 1.92, 3.02), (9.17, 9.4, 1.92, 3.02),
                                    (8.1, 9.4, 3.02, 3.16))],
        dict(rect_m=[23.54, 23.59, 8.33, 9.17], from_m=1.25, to_m=1.77, color="#b0b3a9"),
        *[dict(rect_m=[23.4+0.18*k, 23.58+0.18*k, 7.63, 9.87], from_m=4.11-0.035*k, to_m=4.23-0.035*k,
               color="#565e62", top="#656d73") for k in range(8)],
        *[dict(rect_m=[23.44, 23.56+out, d-0.032, d+0.032], from_m=y, to_m=high, color="#2a2a27")
          for d in (7.82, 9.68) for out, y, high in ((0, 3.24, 3.66), (0.11, 3.66, 3.84),
                                                     (0.27, 3.84, 3.97), (0.54, 3.97, 4.11))],
    ]),
    "Derived dimensions in the OSM street frame are about 23.5 m along Ściegiennego and 17.1 m along 3 Maja, "
    "with a 10.6 m wide yard wing. The two ridges reach about 14 and 13 m. The raised front spans roughly 8.5 m "
    "and rises to about 13.4 m at its shoulders and 15.3 m in the centre.",
    "Observed in the cited Commons photographs and two local Street View references are "
    "the cut bank entrance on curved steps, its iron balcony and arched attic, banded plaster above stone, dentils, "
    "the projecting stair with a tall arched window and oculus under a higher balcony, three upper bays, shaped "
    "parapets with finials, a dormer and the green bank fascia in the newer view. The plain yard gable has two attic "
    "windows flanked by diamond lights, three first-floor windows and two ground-floor windows beside a canopied door. "
    "Estimated features include colours, opening sizes and spacing, chamfer, steps, the shallow 3 Maja balcony, "
    "ironwork, mouldings, roof junctions, the rear dormer and details obscured by trees. "
    "The cut is inferred within the mapped outline. The rail patterns and finials are simplified. Lettering and signage graphics are omitted.",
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
    eave_m=9.2, plinth_m=0.9, blank=["right"],
    colors=dict(wall="#d3c4a2", side="#efe3b6", gable="#efe3b6", trim="#c6b48f", plinth="#8d8676", roof="#8a9299",
                glass="#59646b", door="#e9e6dc", frame="#f1efe8", rail="#3a3d40", stone="#b9b7b0"),
    cornice=dict(height_m=0.45, dentils=True), string_courses_m=[4.6],
    pilasters=dict(at_t_m=[0.35, 2.95, 12.35, 14.85], width_m=0.6, color="#ccbb98"),
    storeys=[dict(sill_m=1.9, height_m=2.0, width_m=1.15, bays_t_m=[1.9, 4.2, 6.4, 11.2, 13.5]),
             dict(sill_m=5.6, height_m=2.1, width_m=1.15, apron=True, bays_t_m=[1.9, 4.2, 6.4, 8.8, 11.2, 13.5])],
    front=dict(doors=[dict(t_m=8.8, width_m=1.4, height_m=2.9, steps=5)],
               balconies=[dict(t_m=8.8, width_m=2.6, level_m=4.7, depth_m=0.9)]),
    facades=dict(left=dict(color="#efe3b6", bays_m=[8.1, 13.5, 17.0, 20.1, 23.1, 26.1, 28.8],
                           storeys=[dict(sill_m=1.9, height_m=1.9, width_m=1.0), dict(sill_m=5.6, height_m=2.0, width_m=1.0)],
                           doors=[dict(t_m=28.8, width_m=1.2, height_m=2.6, steps=5), dict(t_m=8.1, width_m=1.2, height_m=2.6, steps=5)])),
    blocks=[  # red dentils and panels of the brick front, the round windows of the courtyard gable
            *[dict(rect_m=[t, t + .16, -.13, 0], from_m=y, to_m=y + .2, color="#99503d", top="#99503d")
              for y, gaps in ((8.45, ()), (4.28, (8.8,))) for t in [.75 + .36 * k for k in range(39)]
              if all(abs(t + .08 - c) > .4 for c in (.35, 2.95, 12.35, 14.85)) and all(abs(t - g) > 1.4 for g in gaps)],
            *[dict(rect_m=[t - .14, t + .14, -.12, 0], from_m=7.75, to_m=8.2, color="#99503d", top="#99503d") for t in (.35, 2.95, 12.35, 14.85)],
            *[dict(shape="panel", rect_m=[-out, 0, d - r, d + r], line_m=[[0, d - r], [0, d + r]], outline_m=[[round(r + r * cos(a), 3), round(y + 1.15 * r * sin(a), 3)] for a in [radians(30 * k) for k in range(12)]],
                   reach_m=[0, out], from_m=round(y - r, 2), to_m=round(y + r, 2), color=c, top=c)
              for d, y in ((3.0, 10.1), (6.2, 11.55), (9.4, 10.1)) for r, out, c in ((.42, .05, "#f6efda"), (.26, .08, "#59646b"))],
            # red brick lesenes on the courtyard side
            dict(rect_m=[-0.07, 0.05, 0.1, 0.7], from_m=0.9, to_m=9.2, color="#99503d", top="#99503d"),
            dict(rect_m=[-0.07, 0.05, 12.0, 12.6], from_m=0.9, to_m=9.2, color="#99503d", top="#99503d"),
            # the wing's end wrapped in zinc fins
            dict(rect_m=[-0.12, 12.52, 27.4, 33.75], from_m=0.0, to_m=9.25, color=ZINC, top="#8a9299"),
            *[dict(rect_m=[-0.3, -0.12, d, d + 0.12], from_m=0.3, to_m=10.4, color=FIN, top=FIN)
              for d in [27.6 + 0.62 * k for k in range(10)]],
            *[dict(rect_m=[t, t + 0.12, 33.75, 33.93], from_m=0.3, to_m=10.0 + 2.4 * (1 - abs(t - 6.2) / 6.2), color=FIN, top=FIN)
              for t in [0.1 + 0.62 * k for k in range(20)]],
            *mur_pamieci()],
    roof=dict(overhang_m=0.35, parts=[
        dict(rect_m=[0, 15.2, 0, 12.4], kind="gable", ridge_m=12.5,
             gable_windows=dict(count=2, width_m=0.8, height_m=1.3, sill_m=9.6, spacing_m=2.6)),
        dict(rect_m=[0, 12.3, 12.4, 33.6], kind="gable", ridge="perpendicular", ridge_m=12.0)])),
    "15.2 m front, front block 12.4 m deep with eave about 9.2 m and ridge 12.5 m, a 21 m rear wing 12.3 m wide with its ridge at 12.0 m (scan of 2025-05-13, after the rebuild).",
    "the street front in exposed yellow brick with brick lesenes and red dentil friezes, the door with steps under a small balcony; the courtyard side in cream plaster with red brick lesenes and two doors with steps; grey sheet roof; the wing's end clad in zinc with vertical fins; the Mur Pamięci along the neighbour's side of the courtyard: two rows of thin pale plates set askew one behind another like the teeth of a comb, the tall row near the street stepping down, the low one carrying the names, and at the far end a smooth low wall curving across the courtyard (place and length read off the aerial photograph and the scan, heights off press photographs of 2023, the number of plates estimated); bay positions. The ramp and the glass railings are not modelled; the wall towards the basilica is blind.",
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
    colors=dict(wall="#d9d9e2", trim="#f4f3f2", plinth="#a84a3c", roof="#7c3f3a", gable="#e3d8d6", glass="#3c4447", door="#f1efe9",
                frame="#5b3526", rail="#5a2c26", stone="#a84a3c"),
    cornice=dict(height_m=0.35), string_courses_m=[4.0],
    storeys=[dict(sill_m=0.9, height_m=2.2, width_m=1.5, bays_t_m=[1.5, 6.2]), dict(sill_m=4.9, height_m=1.8, width_m=1.2)],
    front=dict(bays_t_m=[1.5, 3.9, 6.2], doors=[dict(t_m=3.9, width_m=1.5, height_m=2.6, steps=0)]),
    blocks=[*wrought_balcony(2.4, 5.4, 4.45, 1.0, color="#5a2f28"), *stairs(2.9, 5.6, .6, 4, "#a84a3c", d=-1.0), dict(rect_m=[1.3, 5.6, -1.0, 0], from_m=-.3, to_m=.6, color="#a84a3c", top="#b55a4a"), dict(rect_m=[.2, 1.3, -1.6, 0], from_m=-.3, to_m=.45, color="#d9cfc4", top="#a84a3c"),
            dict(rect_m=[3.4, 4.4, -.04, 0], from_m=4.6, to_m=6.9, color="#f6f1ee", top="#f6f1ee"), dict(rect_m=[3.5, 4.3, -.07, 0], from_m=4.65, to_m=6.1, color="#4b8f8a", top="#4b8f8a"), dict(rect_m=[3.5, 4.3, -.07, 0], from_m=6.2, to_m=6.8, color="#59676b", top="#59676b")],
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
    eave_m=3.2, plinth_m=1.0, blank=["right"],
    colors=dict(wall="#cf9440", side="#cf9440", trim="#7b2f33", plinth="#c58838", roof="#7b2f33", gable="#d39b46", glass="#4c5458",
                door="#d9a45c", frame="#7b2f33", stone="#a9a9a4"),
    cornice=dict(height_m=0.1),
    storeys=[dict(sill_m=1.5, height_m=1.4, width_m=0.6, surround=False)],
    front=dict(bays_t_m=[3.1]),
    # The entrance gable is the south-west wall (the frame's left side); the many-sided end faces north-east.
    facades=dict(left=dict(bays_m=[], doors=[dict(t_m=5.35, width_m=1.5, height_m=2.2, steps=2, color="#d9a45c")]),
                 back=dict(bays_m=[6.8])),
    annexes=[dict(rect_m=[4.4, 6.9, 7.5, 9.1], height_m=2.3, color="#cf9440")],
    blocks=[dict(rect_m=[-0.9, 0.0, 2.65, 4.85], from_m=2.6, to_m=2.75, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[-0.06, 0.0, 5.4, 6.0], from_m=1.2, to_m=2.1, color="#1f1f22", top="#1f1f22"),
            dict(rect_m=[4.2, 7.1, 7.5, 9.35], from_m=2.3, to_m=2.45, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[4.2, 7.1, 7.5, 8.5], from_m=2.45, to_m=2.7, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[6.9, 6.96, 7.85, 8.75], from_m=0.1, to_m=2.0, color="#d9a45c", top="#d9a45c"),
            dict(rect_m=[4.75, 4.85, 3.30, 3.40], from_m=6.5, to_m=7.35, color="#2c2a28", top="#2c2a28"),
            dict(rect_m=[5.55, 5.65, 3.30, 3.40], from_m=6.5, to_m=7.35, color="#2c2a28", top="#2c2a28"),
            dict(rect_m=[4.75, 4.85, 4.10, 4.20], from_m=6.5, to_m=7.35, color="#2c2a28", top="#2c2a28"),
            dict(rect_m=[5.55, 5.65, 4.10, 4.20], from_m=6.5, to_m=7.35, color="#2c2a28", top="#2c2a28"),
            dict(rect_m=[4.7, 5.7, 3.25, 4.25], from_m=7.35, to_m=7.75, color="#b8763a", top="#7b2f33"),
            dict(rect_m=[4.58, 5.82, 3.13, 4.37], from_m=7.75, to_m=8.0, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[4.75, 5.65, 3.30, 4.20], from_m=8.0, to_m=8.25, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[4.92, 5.48, 3.47, 4.03], from_m=8.25, to_m=8.5, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[5.08, 5.32, 3.63, 3.87], from_m=8.5, to_m=8.75, color="#7b2f33", top="#7b2f33"),
            dict(rect_m=[5.16, 5.24, 3.71, 3.79], from_m=8.75, to_m=10.0, color="#2c2a28", top="#2c2a28"),
            dict(rect_m=[5.16, 5.24, 3.35, 4.15], from_m=9.55, to_m=9.63, color="#2c2a28", top="#2c2a28")],
    roof=dict(overhang_m=0.3, parts=[dict(rect_m=[0, 6.4, 0, 7.5], kind="gable", ridge_m=6.9),
                                     dict(rect_m=[6.4, 9.0, 0, 7.5], kind="hip", ridge_m=6.9)])),
    "nave about 6.4 x 7.5 m with a many-sided end and a 2.5 x 1.6 m lean-to, eave about 3.2 m, ridge about 6.9 m, turret cross to about 10.5 m.",
    "honey-coloured board cladding with vertical boards below, a dark red sheet roof, the gabled south-west front with double doors, stone steps, a small canopy and the memorial plaque, an open turret with a pointed cap and cross on the ridge, a lean-to with its own door; the many-sided end is drawn as a hip and the lean-to roof as two steps.",
    [photo("Augustow cmentarz paraf kaplica Truszkowskich 01.jpg", "Zala", "CC BY-SA 4.0", "2019-08-04"),
     photo("Augustow cmentarz paraf kaplica Truszkowskich 02.jpg", "Zala", "CC BY-SA 4.0", "2019-08-04"),
     photo("Augustow cmentarz paraf kaplica Truszkowskich 04.jpg", "Zala", "CC BY-SA 4.0", "2019-08-04")]))

# Library and museum, Hoża 7 (late 20th century): cream render with yellow brick panels and brick pilasters.
MZA_BRICK, MZA_DARK = "#c9a66b", "#5a4038"
E.append(entry(245772040, "Biblioteka i Muzeum Ziemi Augustowskiej, ul. Hoża 7", [22.9822568, 53.8393602], dict(
    eave_m=10.2, plinth_m=0.5,
    colors=dict(wall="#efe6cf", side="#f3efe2", trim="#e9e2cf", plinth="#b9b2a2", roof="#4a3a36", gable="#efe6cf", glass="#55606a",
                door="#3a3532", frame="#f4f2ea", stone="#b9b2a2"),
    cornice=dict(height_m=0.35),
    storeys=[dict(sill_m=1.6, height_m=1.5, width_m=1.3, surround=False), dict(sill_m=5.3, height_m=1.7, width_m=1.3, surround=False)],
    front=dict(bays_t_m=[14.4, 16.8, 19.2]),
    facades=dict(left=dict(bays_m=[3.0, 6.0, 12.0, 15.0, 18.5]), right=dict(bays_m=[3.5, 7.0, 11.0, 15.0, 19.0]),
                 back=dict(bays_m=[3.0, 6.5, 10.0, 13.5, 17.0, 20.0])),
    blocks=[dict(rect_m=[0.2, 7.0, 1.12, 1.3], from_m=3.0, to_m=10.2, color=MZA_BRICK, top=MZA_BRICK),
            dict(rect_m=[0.2, 7.0, 1.12, 1.3], from_m=0.5, to_m=3.0, color=MZA_DARK, top=MZA_DARK),
            dict(rect_m=[7.0, 10.2, 1.2, 1.3], from_m=0.5, to_m=3.6, color="#2f2c2a", top="#2f2c2a"),
            dict(rect_m=[7.0, 10.2, 1.2, 1.3], from_m=4.7, to_m=8.9, color="#6b6456", top="#6b6456"),
            dict(rect_m=[6.3, 11.9, 0.55, 1.1], from_m=3.6, to_m=4.6, color="#f4f2ea", top="#f4f2ea"),
            dict(rect_m=[6.9, 11.3, 0.5, 0.55], from_m=3.95, to_m=4.25, color="#2a2a2a", top="#2a2a2a"),
            dict(rect_m=[10.2, 11.2, -0.1, 0.0], from_m=0.5, to_m=4.6, color=MZA_BRICK, top=MZA_BRICK),
            dict(rect_m=[13.2, 14.0, -0.4, 0.0], from_m=3.2, to_m=10.6, color=MZA_BRICK, top=MZA_BRICK),
            dict(rect_m=[15.6, 16.4, -0.4, 0.0], from_m=3.2, to_m=10.6, color=MZA_BRICK, top=MZA_BRICK),
            dict(rect_m=[18.0, 18.8, -0.4, 0.0], from_m=3.2, to_m=10.6, color=MZA_BRICK, top=MZA_BRICK),
            dict(rect_m=[20.4, 21.2, -0.4, 0.0], from_m=3.2, to_m=10.6, color=MZA_BRICK, top=MZA_BRICK),
            dict(rect_m=[13.3, 13.9, -0.3, 0.0], from_m=0.0, to_m=3.2, color="#f4f2ea", top="#f4f2ea"),
            dict(rect_m=[15.7, 16.3, -0.3, 0.0], from_m=0.0, to_m=3.2, color="#f4f2ea", top="#f4f2ea"),
            dict(rect_m=[18.1, 18.7, -0.3, 0.0], from_m=0.0, to_m=3.2, color="#f4f2ea", top="#f4f2ea"),
            dict(rect_m=[20.5, 21.1, -0.3, 0.0], from_m=0.0, to_m=3.2, color="#f4f2ea", top="#f4f2ea"),
            dict(rect_m=[0.5, 9.5, -2.6, -2.3], from_m=0.0, to_m=1.1, color=MZA_BRICK, top=MZA_BRICK),
            dict(rect_m=[0.5, 0.8, -2.3, 1.3], from_m=0.0, to_m=1.1, color=MZA_BRICK, top=MZA_BRICK),
            dict(rect_m=[4.6, 7.4, 6.0, 7.2], from_m=11.5, to_m=15.3, color=MZA_BRICK, top="#8a7a5a"),
            dict(rect_m=[12.2, 14.2, 9.2, 10.2], from_m=12.5, to_m=15.3, color=MZA_BRICK, top="#8a7a5a")],
    roof=dict(overhang_m=0.5, parts=[dict(rect_m=[0, 21.5, 0, 22.4], kind="hip", ridge_m=14.0)])),
    "about 21.5 x 22.4 m, eave about 10.2 m, low hipped roof to about 14.0 m, two brick chimney stacks.",
    "cream render, a yellow brick block with a dark lower band left of the entrance, a recessed loggia over the entrance with the white sign band, four brick pilasters on white posts to the right, a low brick ramp wall; which side carries the entrance is inferred from the lawn in the photos, and the loggia is drawn as a dark panel, not a real recess.",
    [photo("Public Library and Museum in Augustow 01.jpg", "Witia", "CC BY 3.0", "2011-04-26"),
     photo("Public Library and Museum in Augustow 03.JPG", "Witia", "CC BY 3.0", "2014-08-09")]))

# Lock keeper's house beside the Augustów lock (the long side with the porch is taken to face south-west).
E.append(entry(245882909, "Dom obsługi śluzy Augustów, ul. 29 Listopada 3", [22.9918026, 53.8410253], dict(
    eave_m=3.0, plinth_m=0.3,
    colors=dict(wall="#f2f0ea", side="#f2f0ea", trim="#f2f0ea", plinth="#c9c6bd", roof="#4a4442", gable="#f2f0ea", glass="#55606a",
                door="#5a4634", frame="#fbfaf6", stone="#c9c6bd"),
    cornice=dict(height_m=0.15),
    storeys=[dict(sill_m=1.0, height_m=1.3, width_m=1.0, surround=False)],
    front=dict(bays_t_m=[2.2, 5.1]),
    facades=dict(left=dict(bays_m=[2.6, 10.3]), right=dict(bays_m=[3.0, 6.3, 9.6]), back=dict(bays_m=[2.2, 5.1])),
    blocks=[dict(rect_m=[-1.6, 0.0, 4.0, 6.0], from_m=0.0, to_m=2.7, color="#f2f0ea", top="#f2f0ea"),
            dict(rect_m=[-1.85, 0.0, 3.75, 6.25], from_m=2.7, to_m=2.95, color="#4a4442", top="#4a4442"),
            dict(rect_m=[-1.4, 0.0, 4.3, 5.7], from_m=2.95, to_m=3.5, color="#4a4442", top="#4a4442"),
            dict(rect_m=[-0.9, 0.0, 4.7, 5.3], from_m=3.5, to_m=4.0, color="#4a4442", top="#4a4442"),
            dict(rect_m=[-1.65, -1.6, 4.55, 5.45], from_m=0.1, to_m=2.2, color="#3a3632", top="#3a3632")],
    chimneys=[dict(t_m=3.6, d_m=8.6, top_m=8.6, size_m=[1.0, 0.7])],
    roof=dict(overhang_m=0.4, parts=[dict(rect_m=[0, 7.3, 0, 12.6], kind="half_hip", ridge_m=7.8)])),
    "7.3 x 12.6 m, eave about 3.0 m, ridge about 7.8 m along the long axis.",
    "white plaster, a dark tile half-hipped roof, a small porch with an arched opening and its own roof on the long side, a red brick chimney; which long side carries the porch is inferred from the sunlight in the photo.",
    [photo("Staff house of Augustow lock 01.JPG", "Witia", "CC BY-SA 3.0", "2012-08-11")]))

# Town office, Młyńska 35 (the former primary school no. 1): a four-storey rendered block on a dark ground floor with a low red-roofed wing.
UM_WALL, UM_DARK, UM_RED = "#f1efe9", "#5d5a57", "#8c3d33"   # white since a repaint after the 2021 photos (reported by the user, 2026-12-18)
E.append(entry(228291564, "Urząd Miejski w Augustowie, ul. Młyńska 35", [22.9865126, 53.8425965], dict(
    eave_m=15.9, plinth_m=0.4, ground_m=4.2,
    colors=dict(wall=UM_WALL, side=UM_WALL, trim="#d9d6cd", plinth=UM_DARK, ground=UM_DARK, roof=UM_RED, gable=UM_WALL, glass="#5b6670",
                door="#4a4f55", frame="#f6f4ee", stone="#bdb9ae"),
    cornice=dict(height_m=0.7), string_courses_m=[4.3, 8.3],
    storeys=[dict(sill_m=1.1, height_m=1.7, width_m=1.2, surround=False), dict(sill_m=5.2, height_m=2.0, width_m=1.2, surround=True),
             dict(sill_m=9.0, height_m=2.0, width_m=1.2, surround=True), dict(sill_m=12.5, height_m=1.9, width_m=1.2, surround=True)],
    front=dict(bays_t_m=[2.0, 4.6, 7.2, 10.6, 13.2, 15.8, 18.4, 21.0, 23.6, 26.2, 28.8, 31.4, 34.0, 37.3, 39.9, 42.5]),
    facades=dict(left=dict(bays_m=[29.6, 33.4, 41.2, 43.6]), right=dict(bays_m=[3.0, 7.0, 11.0, 16.0])),
    annexes=[dict(rect_m=[-0.5, 12.2, 18.3, 45.7], height_m=5.8, color=UM_WALL)],
    blocks=[dict(rect_m=[-0.06, 0.0, 6.4, 9.0], from_m=4.4, to_m=15.2, color="#d9d8d2", top="#d9d8d2"),
            dict(rect_m=[11.9, 14.6, 14.2, 17.0], from_m=0.0, to_m=16.6, color="#6f7f86", top="#565d62"),
            dict(rect_m=[15.4, 20.6, 14.2, 17.4], from_m=3.3, to_m=3.9, color="#f1efe8", top=UM_RED),
            dict(rect_m=[16.4, 19.6, 14.2, 15.2], from_m=3.9, to_m=5.0, color=UM_WALL, top=UM_RED),
            dict(rect_m=[15.5, 16.4, 16.5, 17.3], from_m=0.0, to_m=3.3, color=UM_WALL, top=UM_WALL),
            dict(rect_m=[19.6, 20.5, 16.5, 17.3], from_m=0.0, to_m=3.3, color=UM_WALL, top=UM_WALL),
            dict(rect_m=[16.8, 19.2, 14.2, 14.3], from_m=0.1, to_m=2.8, color="#5b6670", top="#5b6670"),
            dict(rect_m=[17.7, 18.3, 15.2, 15.26], from_m=4.1, to_m=4.8, color="#b3202a", top="#b3202a"),
            dict(rect_m=[11.7, 11.76, 21.0, 22.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[-0.06, 0.0, 21.0, 22.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[11.7, 11.76, 25.0, 26.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[-0.06, 0.0, 25.0, 26.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[11.7, 11.76, 29.0, 30.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[-0.06, 0.0, 29.0, 30.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[11.7, 11.76, 33.0, 34.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[-0.06, 0.0, 33.0, 34.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[11.7, 11.76, 37.0, 38.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[-0.06, 0.0, 37.0, 38.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[11.7, 11.76, 41.0, 42.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670"),
            dict(rect_m=[-0.06, 0.0, 41.0, 42.2], from_m=1.3, to_m=3.5, color="#5b6670", top="#5b6670")],
    roof=dict(overhang_m=0.5, color=UM_RED, parts=[
        dict(rect_m=[0, 44.5, 0, 14.2], kind="hip", ridge_m=17.7),
        dict(rect_m=[0, 11.7, 0, 18.3], kind="hip", ridge="perpendicular", ridge_m=17.6),
        dict(rect_m=[30.2, 44.5, 0, 20.0], kind="hip", ridge="perpendicular", ridge_m=17.6),
        dict(rect_m=[0, 11.7, 18.3, 45.2], kind="hip", ridge="perpendicular", eave_m=5.8, ridge_m=8.0)])),
    "main wing 44.5 x 14.2 m with two returns to the courtyard, eave about 15.9 m, low hipped roof to about 17.7 m; a single-storey wing 11.7 x 27 m, eave about 5.8 m, ridge about 8 m.",
    "white render (olive in the 2021 photos; repainted since, as reported locally) above a dark grey ground floor, pale grey cornice and string courses, a low red hipped roof, the glazed lift shaft and the entrance porch with the town arms in the courtyard, the low red-roofed wing; window positions are estimates, and the small gabled attics on the street front are not modelled.",
    [photo("7605 October 2021 in Augustów.jpg", "Rakoon", "CC0", "2021-10-30"),
     photo("20211031 133858 October 2021 in Augustów.jpg", "Rakoon", "CC0", "2021-10-31"),
     photo("7738 October 2021 in Augustów.jpg", "Rakoon", "CC0", "2021-10-31")]))

# Garrison church (former Orthodox church of 1896, now Our Lady of Częstochowa): yellow brick, front tower with a
# tall dark spire on a ring of columns. The spire is above the lidar returns: its height is an estimate from photos.
E.append(entry(245272553, "Kościół pw. Matki Bożej Częstochowskiej (dawna cerkiew garnizonowa)", [23.0039632, 53.8571324], dict(
    eave_m=8.2, plinth_m=0.9,
    colors=dict(wall="#c9b684", side="#c9b684", trim="#bfa566", plinth="#77716c", roof="#8a4a40", gable="#c9b684", glass="#4d555c",
                door="#7a2f2a", frame="#e8e2d0", stone="#8d8983"),
    cornice=dict(height_m=0.7, dentils=True), string_courses_m=[2.0, 6.3],
    pilasters=dict(at_t_m=[1.4, 6.6, 12.9, 18.1], width_m=0.7),
    storeys=[dict(sill_m=2.3, height_m=3.6, width_m=1.1, arched=True, surround=True)],
    front=dict(bays_t_m=[3.9, 15.6],
               doors=[dict(t_m=9.65, width_m=1.9, height_m=3.3, steps=4, arched=True, color="#7a2f2a")],
               gables=[dict(t0_m=7.2, t1_m=12.1, eave_m=5.6, peak_m=8.6, projection_m=1.1, plain=True)]),
    facades=dict(right=dict(bays_m=[4.2, 9.35, 14.2, 24.4, 29.0]), left=dict(bays_m=[12.5, 17.1, 27.3, 32.15, 37.3]),
                 back=dict(bays_m=[])),
    annexes=[dict(rect_m=[-1, 5.6, 33.2, 42.5], height_m=5.3, color="#c9b684"), dict(rect_m=[13.9, 20.5, 33.2, 42.5], height_m=5.3, color="#c9b684"),
             dict(rect_m=[5.6, 13.9, 37.4, 42.5], height_m=5.6, color="#c9b684")],
    blocks=[dict(rect_m=[7.0, 12.6, 1.4, 7.0], from_m=8.2, to_m=16.2, color="#c9b684", top="#3d4044"),
            dict(rect_m=[6.7, 12.9, 1.1, 7.3], from_m=16.2, to_m=16.6, color="#3d4044", top="#3d4044"),
            dict(rect_m=[7.7, 11.9, 2.1, 6.3], from_m=16.6, to_m=18.0, color="#c9b684", top="#3d4044"),
            dict(rect_m=[7.9, 8.9, 1.34, 1.4], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[9.3, 10.3, 1.34, 1.4], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[10.7, 11.7, 1.34, 1.4], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[12.6, 12.66, 2.3, 3.3], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[6.94, 7.0, 2.3, 3.3], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[12.6, 12.66, 3.7, 4.7], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[6.94, 7.0, 3.7, 4.7], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[12.6, 12.66, 5.1, 6.1], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[6.94, 7.0, 5.1, 6.1], from_m=12.6, to_m=15.0, color="#3a3632", top="#3a3632"),
            dict(rect_m=[11.34, 11.78, 4.71, 5.15], from_m=18.0, to_m=20.2, color="#d9d5c8", shape="column"),
            dict(rect_m=[10.31, 10.75, 5.74, 6.18], from_m=18.0, to_m=20.2, color="#d9d5c8", shape="column"),
            dict(rect_m=[8.85, 9.29, 5.74, 6.18], from_m=18.0, to_m=20.2, color="#d9d5c8", shape="column"),
            dict(rect_m=[7.82, 8.26, 4.71, 5.15], from_m=18.0, to_m=20.2, color="#d9d5c8", shape="column"),
            dict(rect_m=[7.82, 8.26, 3.25, 3.69], from_m=18.0, to_m=20.2, color="#d9d5c8", shape="column"),
            dict(rect_m=[8.85, 9.29, 2.22, 2.66], from_m=18.0, to_m=20.2, color="#d9d5c8", shape="column"),
            dict(rect_m=[10.31, 10.75, 2.22, 2.66], from_m=18.0, to_m=20.2, color="#d9d5c8", shape="column"),
            dict(rect_m=[11.34, 11.78, 3.25, 3.69], from_m=18.0, to_m=20.2, color="#d9d5c8", shape="column"),
            dict(rect_m=[6.13, 13.47, 0.53, 7.87], from_m=20.20, to_m=20.65, color="#454a50", top="#454a50"),
            dict(rect_m=[6.20, 13.40, 0.60, 7.80], from_m=20.65, to_m=21.10, color="#454a50", top="#454a50"),
            dict(rect_m=[6.30, 13.30, 0.70, 7.70], from_m=21.10, to_m=21.55, color="#454a50", top="#454a50"),
            dict(rect_m=[6.48, 13.12, 0.88, 7.52], from_m=21.55, to_m=22.00, color="#454a50", top="#454a50"),
            dict(rect_m=[6.65, 12.95, 1.05, 7.35], from_m=22.00, to_m=22.45, color="#454a50", top="#454a50"),
            dict(rect_m=[6.83, 12.77, 1.23, 7.17], from_m=22.45, to_m=22.90, color="#454a50", top="#454a50"),
            dict(rect_m=[7.00, 12.60, 1.40, 7.00], from_m=22.90, to_m=23.35, color="#454a50", top="#454a50"),
            dict(rect_m=[7.18, 12.42, 1.58, 6.82], from_m=23.35, to_m=23.80, color="#454a50", top="#454a50"),
            dict(rect_m=[7.35, 12.25, 1.75, 6.65], from_m=23.80, to_m=24.25, color="#454a50", top="#454a50"),
            dict(rect_m=[7.52, 12.08, 1.92, 6.48], from_m=24.25, to_m=24.70, color="#454a50", top="#454a50"),
            dict(rect_m=[7.67, 11.93, 2.07, 6.33], from_m=24.70, to_m=25.15, color="#454a50", top="#454a50"),
            dict(rect_m=[7.82, 11.78, 2.22, 6.18], from_m=25.15, to_m=25.60, color="#454a50", top="#454a50"),
            dict(rect_m=[7.97, 11.63, 2.37, 6.03], from_m=25.60, to_m=26.05, color="#454a50", top="#454a50"),
            dict(rect_m=[8.12, 11.48, 2.52, 5.88], from_m=26.05, to_m=26.50, color="#454a50", top="#454a50"),
            dict(rect_m=[8.22, 11.38, 2.62, 5.78], from_m=26.50, to_m=26.95, color="#454a50", top="#454a50"),
            dict(rect_m=[8.32, 11.28, 2.72, 5.68], from_m=26.95, to_m=27.40, color="#454a50", top="#454a50"),
            dict(rect_m=[8.42, 11.18, 2.82, 5.58], from_m=27.40, to_m=27.85, color="#454a50", top="#454a50"),
            dict(rect_m=[8.52, 11.08, 2.92, 5.48], from_m=27.85, to_m=28.30, color="#454a50", top="#454a50"),
            dict(rect_m=[8.61, 10.99, 3.01, 5.39], from_m=28.30, to_m=28.75, color="#454a50", top="#454a50"),
            dict(rect_m=[8.69, 10.91, 3.09, 5.31], from_m=28.75, to_m=29.20, color="#454a50", top="#454a50"),
            dict(rect_m=[8.77, 10.83, 3.17, 5.23], from_m=29.20, to_m=29.65, color="#454a50", top="#454a50"),
            dict(rect_m=[8.85, 10.75, 3.25, 5.15], from_m=29.65, to_m=30.10, color="#454a50", top="#454a50"),
            dict(rect_m=[8.94, 10.66, 3.34, 5.06], from_m=30.10, to_m=30.55, color="#454a50", top="#454a50"),
            dict(rect_m=[9.00, 10.60, 3.40, 5.00], from_m=30.55, to_m=31.00, color="#454a50", top="#454a50"),
            dict(rect_m=[9.06, 10.54, 3.46, 4.94], from_m=31.00, to_m=31.45, color="#454a50", top="#454a50"),
            dict(rect_m=[9.12, 10.48, 3.52, 4.88], from_m=31.45, to_m=31.90, color="#454a50", top="#454a50"),
            dict(rect_m=[9.19, 10.41, 3.59, 4.81], from_m=31.90, to_m=32.35, color="#454a50", top="#454a50"),
            dict(rect_m=[9.25, 10.35, 3.65, 4.75], from_m=32.35, to_m=32.80, color="#454a50", top="#454a50"),
            dict(rect_m=[9.30, 10.30, 3.70, 4.70], from_m=32.80, to_m=33.25, color="#454a50", top="#454a50"),
            dict(rect_m=[9.36, 10.24, 3.76, 4.64], from_m=33.25, to_m=33.70, color="#454a50", top="#454a50"),
            dict(rect_m=[9.42, 10.18, 3.82, 4.58], from_m=33.70, to_m=34.15, color="#454a50", top="#454a50"),
            dict(rect_m=[9.47, 10.13, 3.87, 4.53], from_m=34.15, to_m=34.60, color="#454a50", top="#454a50"),
            dict(rect_m=[9.53, 10.08, 3.92, 4.48], from_m=34.60, to_m=35.05, color="#454a50", top="#454a50"),
            dict(rect_m=[9.58, 10.03, 3.98, 4.43], from_m=35.05, to_m=35.50, color="#454a50", top="#454a50"),
            dict(rect_m=[9.63, 9.97, 4.03, 4.38], from_m=35.50, to_m=35.95, color="#454a50", top="#454a50"),
            dict(rect_m=[9.68, 9.93, 4.08, 4.33], from_m=35.95, to_m=36.40, color="#454a50", top="#454a50"),
            dict(rect_m=[9.76, 9.84, 4.16, 4.24], from_m=36.4, to_m=38.0, color="#2a2a2a", top="#2a2a2a"),
            dict(rect_m=[9.5, 10.1, 4.16, 4.24], from_m=37.3, to_m=37.38, color="#2a2a2a", top="#2a2a2a"),
            dict(rect_m=[18.2, 19.4, 16.9, 21.6], from_m=0.0, to_m=4.9, color="#c9b684", top="#8a4a40"),
            dict(rect_m=[19.4, 19.46, 18.3, 20.2], from_m=0.45, to_m=3.6, color="#7a2f2a", top="#7a2f2a"),
            dict(shape="loft", axis="y", rect_m=[18.2, 19.4, 16.9, 21.6], from_m=4.9, to_m=7.5, ends_m=[[18.2, 19.4, 16.9, 21.6], [18.2, 19.4, 19.2, 19.3]], color="#c9b684", top="#8a4a40"),
            dict(rect_m=[0, 1.2, 16.9, 21.6], from_m=0.0, to_m=4.9, color="#c9b684", top="#8a4a40"),
            dict(rect_m=[-0.06, 0.0, 18.3, 20.2], from_m=0.45, to_m=3.6, color="#7a2f2a", top="#7a2f2a"),
            dict(shape="loft", axis="y", rect_m=[0, 1.2, 16.9, 21.6], from_m=4.9, to_m=7.5, ends_m=[[0, 1.2, 16.9, 21.6], [0, 1.2, 19.2, 19.3]], color="#c9b684", top="#8a4a40")],
    roof=dict(overhang_m=0.4, color="#8a4a40", parts=[
        dict(rect_m=[1.1, 18.4, 1.1, 33.2], kind="hip", ridge="perpendicular", ridge_m=11.6),
        dict(rect_m=[5.6, 13.9, 33.2, 37.4], kind="hip", ridge="perpendicular", eave_m=7.6, ridge_m=9.6),
        dict(rect_m=[6.4, 13.1, 37.4, 41.7], kind="hip", ridge="perpendicular", eave_m=5.6, ridge_m=6.8),
        dict(rect_m=[1.5, 5.6, 33.2, 37.4], kind="hip", eave_m=5.3, ridge_m=6.2),
        dict(rect_m=[13.9, 18.0, 33.2, 37.4], kind="hip", eave_m=5.3, ridge_m=6.2)])),
    "19.5 x 41.7 m; nave eave about 8.2 m and ridge 11.6 m, chancel ridge 9.6 m, apse about 6 m, side rooms about 5.5 m; tower masonry measured to about 20 m, spire tip estimated at about 36 m from photographs.",
    "yellow brick with brick pilasters and dentil cornice on a stone plinth, tall round-arched windows, a red-brown sheet roof, the gabled porch with a red arched door on the entrance front, the tower over the entrance with belfry openings, a ring of pale columns and a tall dark flared spire with a cross, a gabled side porch, the lower chancel, apse and side rooms; the spire is stepped, the oculi and small upper windows are not modelled.",
    [photo("Augustów, kościół pw. Matki Boskiej Częstochowskiej 1.JPG", "Platanacero", "Public domain", "2009-10-04"),
     photo("Augustów, kościół pw. Matki Boskiej Częstochowskiej 3.JPG", "Platanacero", "Public domain", "2009-10-04"),
     photo("Our Lady of Czestochowa church in Augustow 01.JPG", "Witia", "CC BY-SA 3.0", "2012-08-05")]))

# Divine Mercy church (late 20th century): white, a steep brown roof on an eight-sided plan turned 45 degrees in its plot, a
# front tower with a tall cross. One roof ends at the outline, so its verge falls along the angled walls as in the street view.
def _divine_mercy():
    white, brown, glass, dark, bar = "#f1efe8", "#4f3a33", "#59626c", "#3b2c27", "#8c9198"
    blocks = []

    def box(t0, t1, d0, d1, low, high, color=white, top=None, **more):
        blocks.append(dict(rect_m=[t0, t1, d0, d1], from_m=low, to_m=high, color=color, top=top or color, **more))

    def pane(line, points, color=glass, reach=(.05, .05)):
        ts, ds, ys = [q[0] for q in line], [q[1] for q in line], [y for _, y in points]
        blocks.append(dict(rect_m=[min(ts) - .1, max(ts) + .1, min(ds) - .1, max(ds) + .1], from_m=round(min(ys), 3), to_m=round(max(ys), 3),
                           color=color, shape="panel", line_m=line, outline_m=[[round(s, 3), round(y, 3)] for s, y in points], reach_m=list(reach)))

    def window(line, s, width, low, left, right):
        """A tall window whose head follows the verge, with its light glazing bars."""
        pane(line, [(s - width / 2, low), (s + width / 2, low), (s + width / 2, right), (s - width / 2, left)])
        pane(line, [(s - .03, low), (s + .03, low), (s + .03, (left + right) / 2), (s - .03, (left + right) / 2)], bar, (.05, .08))
        for k in range(1, int((min(left, right) - low) / 1.1) + 1):
            pane(line, [(s - width / 2, low + k * 1.1 - .03), (s + width / 2, low + k * 1.1 - .03), (s + width / 2, low + k * 1.1 + .03), (s - width / 2, low + k * 1.1 + .03)], bar, (.05, .08))

    # five windows in each of the two angled walls beside the front, lower towards the wings
    right, left = [[17.4, 3.6], [23.8, 10.1]], [[3.6, 10.1], [10.2, 3.6]]
    for k in range(5):
        s = 2.1 + 1.45 * k
        near, far = (10.7 - .7 * (s - .48), 10.7 - .7 * (s + .48))
        window(right, s, .96, 2.5, near, far)
        window(left, 9.22 - s, .96, 2.5, far, near)
    # frontispiece: a slab as wide as the front, its shoulders above, the middle bay carried up to a point
    box(10.1, 17.4, .5, 1.3, 0, 13.9)
    box(9.7, 17.8, .3, 1.3, 11.0, 13.9)
    box(11.5, 16.0, 0, 1.3, 0, 15.2)
    box(11.5, 16.0, 0, 1.3, 15.2, 16.6, white, brown, shape="gable")
    for t in (10.9, 16.6):
        box(t - .35, t + .35, .43, .5, 1.6, 10.6, glass)
        for y in (4.2, 7.4):
            box(t - .35, t + .35, .4, .5, y, y + .5)
    box(12.7, 14.8, -.07, 0, .9, 4.3, "#4a2f25")
    box(12.2, 15.3, -.9, 0, 4.4, 4.65)
    box(12.75, 14.75, -.07, 0, 5.4, 10.4, glass)
    box(13.72, 13.78, -.1, -.07, 5.4, 11.3, bar)
    front = [[11.5, 0], [16.0, 0]]
    pane(front, [(1.25, 10.4), (3.25, 10.4), (2.95, 11.1), (2.25, 11.45), (1.55, 11.1)])
    from math import cos, pi, sin
    pane(front, [(2.25 + 1.15 * cos(k * pi / 8), 13.3 + 1.15 * sin(k * pi / 8)) for k in range(16)], "#9aa3ad")
    pane(front, [(2.25 + .75 * cos(k * pi / 8), 13.3 + .75 * sin(k * pi / 8)) for k in range(16)], "#56707f", (.05, .08))
    for k in range(5):
        box(11.6 - .2 * k, 15.9 + .2 * k, round(-1.2 - .35 * k, 3), 0, 0, round(.9 - .18 * k, 3), "#b5b0a6")
    # the stepped tower behind it, dark chevrons and a six-sided light on its faces, and the tall cross
    for half, low, high in ((2.2, 11, 17.4), (1.75, 17.4, 23.0), (1.3, 23.0, 27.4), (.85, 27.4, 31.0), (.45, 31.0, 33.5)):
        box(round(13.8 - half, 3), round(13.8 + half, 3), round(3.5 - half, 3), round(3.5 + half, 3), low, high)
    for half, line in ((1.75, [[12.05, 1.75], [15.55, 1.75]]), (1.75, [[15.55, 1.75], [15.55, 5.25]]), (1.75, [[12.05, 5.25], [12.05, 1.75]]), (1.75, [[15.55, 5.25], [12.05, 5.25]])):
        pane(line, [(1.2, 20.2), (1.75, 19.8), (2.3, 20.2), (2.3, 21.6), (1.75, 22.0), (1.2, 21.6)], dark)
        for side in (-1, 1):
            leg = [(1.75, 18.7), (1.75, 19.0), (1.75 + side * 1.1, 19.8), (1.75 + side * 1.1, 19.5)]
            pane(line, leg if side < 0 else leg[::-1], "#a9a49a", (.02, .12))
    box(13.72, 13.88, 3.42, 3.58, 33.5, 39.2, "#5a4a3a")
    box(12.7, 14.9, 3.42, 3.58, 37.0, 37.2, "#5a4a3a")
    # the ends of the wings: a tall gable under a brown coping and a lower one before it, on corner piers
    for t, out in ((.5, -1), (26.9, 1)):
        for at, a, b, low, high in ((t, 10.0, 17.4, 5.0, 9.1), (t + out * .5, 11.4, 16.0, 5.0, 7.7)):
            edge = sorted((round(at - out * .45, 3), at))
            blocks.append(dict(rect_m=[*edge, a, b], from_m=low, to_m=high, color=brown, shape="tent",
                               plan_m=[[edge[0], a], [edge[1], a], [edge[1], b], [edge[0], b]], ridge_m=[[edge[0], 13.7], [edge[1], 13.7]]))
            line = [[at, a], [at, b]] if out > 0 else [[at, b], [at, a]]
            pane(line, [(.25, low), (b - a - .25, low), (b - 13.7 if out < 0 else 13.7 - a, high - .28)], white, (.02, .06))
        box(*sorted((t - out * 2.2, t - out * 1.2)), 10.03, 10.1, 1.9, 4.4, glass)
        box(*sorted((t + out * .5, t + out * .57)), 12.9, 14.5, 1.6, 4.3, glass)
    # the attached house stands at 45 degrees to the nave under two crossing roofs; its windows are a guess
    for line, spots in (([[21.7, 19.5], [28.3, 25.9]], (2.6, 4.9, 7.2)), ([[28.3, 25.9], [21.1, 33.2]], (2.0, 5.1, 8.2))):
        for s in spots:
            for low in (1.2, 4.0):
                if low > 3 and s < 3:
                    continue
                pane(line, [(s - .6, low), (s + .6, low), (s + .6, low + 1.4), (s - .6, low + 1.4)])
    return blocks


E.append(entry(229427625, "Kościół pw. Miłosierdzia Bożego, ul. Waryńskiego", [22.9951735, 53.8425089], dict(
    frame_turn_deg=45, eave_m=5.0, plinth_m=1.1, blank=["front", "left", "right", "back"],
    colors=dict(wall="#f1efe8", side="#f1efe8", trim="#f1efe8", plinth="#c9b071", roof="#4f3a33", gable="#f1efe8", glass="#59626c",
                door="#4a2f25", frame="#f1efe8", stone="#b5b0a6"),
    cornice=dict(height_m=0.2),
    storeys=[dict(sill_m=1.2, height_m=2.0, width_m=0.8, surround=False)],
    front=dict(bays_t_m=[]),
    blocks=_divine_mercy(),
    roof=dict(overhang_m=0.35, color="#4f3a33", parts=[
        dict(rect_m=[3.6, 24.0, 0.9, 27.0], kind="gable", ridge="perpendicular", eave_m=5.1, ridge_m=15.3, on_walls=True),
        dict(rect_m=[0.0, 7.2, 10.1, 17.3], kind="gable", eave_m=5.1, ridge_m=8.7, on_walls=True),
        dict(rect_m=[20.4, 27.4, 10.1, 17.3], kind="gable", eave_m=5.1, ridge_m=8.7, on_walls=True),
        dict(rect_m=[17.8, 28.4, 20.4, 31.0], kind="gable", eave_m=5.0, ridge_m=10.3, on_walls=True),
        dict(rect_m=[17.7, 26.3, 25.7, 33.3], kind="gable", ridge="perpendicular", eave_m=5.0, ridge_m=9.3, on_walls=True)])),
    "nave about 20 m wide and 26 m long on an eight-sided plan, side eaves about 5 m, ridge 15.3 m; side wings with a ridge at 8.7 m; frontispiece about 14 m with a point near 16.6 m, tower 33.5 m and the cross to 39.2 m; attached house at 45 degrees to the nave under two crossing roofs, ridges 10.3 and 9.3 m (GUGiK height model).",
    "street view of September 2024: white render on a base of pale brick, one steep dark brown roof whose verge falls along the angled walls, five tall windows in each, lower towards the wings, the white frontispiece with the door, an arched and a round window, the stepped white tower with chevrons, wings with two gables under brown coping. The back walls and the windows of the attached house were not seen and are a guess.",
    [photo("Augustów, kościół pw. Miłosierdzia Bożego 1.JPG", "Platanacero", "Public domain", "2009-10-01"),
     photo("Augustów, kościół pw. Miłosierdzia Bożego 2.JPG", "Platanacero", "Public domain", "2009-10-04"),
     photo("Augustów, kościół pw. Miłosierdzia Bożego 3.JPG", "Platanacero", "Public domain", "2009-10-04")]))

# Atol. The drone looks along +t (NE), with +d (NW) to its left. The nearer road is on the SE side.
# The three local references show the same elevation. Keep both models' source lists to the survey and OSM.
def _atol():
    from math import cos, pi, sin, sqrt

    blocks = []
    plaster, coping, paving, joint = "#f3f1e9", "#a3afb4", "#dccfbd", "#b3a998"
    steel, silver, dark = "#51606b", "#afbec4", "#263942"
    blue, edge, bar = "#19517b", "#509aca", "#6798b6"
    smoke, mirror, rail = "#52646c", "#8d9da2", "#98afb8"

    def box(t0, t1, d0, d1, low, high, color, top=None):
        blocks.append(dict(rect_m=[round(x, 3) for x in (t0, t1, d0, d1)], from_m=round(low, 3),
                           to_m=round(high, 3), color=color, top=top or color))

    def roundel(t, d, radius, low, high, color, shape="column"):
        box(t - radius, t + radius, d - radius, d + radius, low, high, color)
        blocks[-1]["shape"] = shape

    # Face strips on both axes. Swap t and d on the two end elevations.
    def strip(along_t, a, b, line, thickness, low, high, color):
        span = (line - thickness / 2, line + thickness / 2)
        rect = (a, b, *span) if along_t else (*span, a, b)
        box(*rect, low, high, color)

    def glazing(along_t, a, b, line, low, high, count, panes, frame, levels, sign):
        for i in range(count):
            x = a + (b - a) * i / count
            strip(along_t, x, x + (b - a) / count, line, 0.11, low, high, panes[i % len(panes)])
        for i in range(count + 1):
            x = a + (b - a) * i / count
            strip(along_t, x - 0.034, x + 0.034, line + sign * 0.06, 0.12, low, high, frame)
        for y in levels:
            strip(along_t, a, b, line + sign * 0.11, 0.054, y - 0.031, y + 0.031, frame)

    def balustrade(along_t, a, b, line, level, count):
        # The renderer uses opaque colours. Leave light between the tinted infill, deck and handrail.
        for i in range(count + 1):
            x = a + (b - a) * i / count
            strip(along_t, x - 0.028, x + 0.028, line, 0.078, level, level + 1.05, steel)
            if i < count:
                strip(along_t, x + 0.045, x + (b - a) / count - 0.045, line, 0.04, level + 0.2, level + 0.87, rail)
        strip(along_t, a, b, line, 0.09, level + 1.02, level + 1.08, silver)

    # The SW glass screen bows out from the recessed entrance. Its bottom edge sweeps up at the SE
    # tip and breaks around a round opening. Keep that opening clear down to the entrance walk.
    def crown(d):
        return 10.9 - 0.075 * d ** 2 - 0.004 * d ** 3

    def bow(d):
        return 1.04 - 0.065 * d - 0.009 * d ** 2

    def sill(d):
        return 1.03 + 2.67 * max(0, 1 - d / 4.65) ** 2

    def portal(d):
        return sqrt(max(0, 1.61 ** 2 - (d - 3.46) ** 2))

    # Slice the curved edge more finely than the seven glass bays. Behind it the roof falls away
    # along t as well as across d, down to the curved rail separating it from the walking surface.
    blues = ("#1e537c", "#184975", "#255e85", "#1a5079", "#235780", "#19446b", "#20537b")
    for i in range(70):
        a, b = 0.04 + i * 0.102, 0.04 + (i + 1) * 0.102
        d = (a + b) / 2
        t, h, r = bow(d), crown(d), portal(d)
        base = sill(d)
        if not 1.84 < d < 3.55:
            box(t + 0.035, 2.45, a, b, -0.4, base, plaster)
        low = 3.54 + r if r else base
        box(t, 1.24, a, b, low, h - 0.1, blues[i // 10])
        box(t - 0.026, 1.24, a, b, h - 0.11, h, edge)
        if r:
            box(t - 0.06, t + 0.26, a, b, low - 0.045, low + 0.04, silver)
            if d >= 3.55:
                box(t, t + 0.25, a, b, base, 3.54 - r, blue)
                box(t - 0.06, t + 0.26, a, b, 3.5 - r, 3.59 - r, silver)
        box(1.23, 2.48, a, b, low, min(h - 0.09, 7.04), blue)
        if r and d >= 3.55:
            box(t + 0.24, 2.44, a, b, base, 3.54 - r, blue)
    for i in range(8):
        d = 0.04 + 1.02 * i
        t = bow(d)
        r = portal(d)
        box(t - 0.066, t + 0.195, d - 0.029, d + 0.029, 3.54 + r if r else sill(d), crown(d), bar)
        if r and d > 3.55:
            box(t - 0.066, t + 0.15, d - 0.029, d + 0.029, sill(d), 3.54 - r, bar)
    for y in (1.72, 2.76, 3.8, 4.84, 5.88, 6.92, 7.96, 9.0, 10.04):
        for i in range(14):
            a, b = 0.04 + i * 0.51, 0.04 + (i + 1) * 0.51
            if y > crown(a):
                break
            if y > crown(b):
                b = a + 0.51 * (crown(a) - y) / (crown(a) - crown(b))
            d = (a + b) / 2
            r = portal(d)
            if y < sill(d) or (r and y < 3.54 + r and (d < 3.55 or y > 3.54 - r)):
                continue
            box(bow(b) - 0.045, bow(a) + 0.04, a, b, y - 0.029, y + 0.029, bar)

    glazing(False, 1.84, 5.14, 2.27, 0.08, 5.14, 4, (dark, dark, smoke, smoke), silver, (2.43, 3.57), -1)
    for d in (2.58, 2.73):
        box(2.07, 2.17, d - 0.022, d + 0.022, 0.93, 1.52, silver)
    box(1.29, 2.48, 1.85, 5.04, 2.93, 3.1, plaster, steel)
    roundel(1.66, 3.44, 1.14, 2.92, 3.1, plaster)
    roundel(1.66, 3.44, 1.09, 3.1, 3.13, smoke)
    for d in (1.8, 3.61):
        box(0.16, 2.32, d - 0.07, d + 0.07, -0.12, 0.86, plaster, coping)
    box(0.1, 2.32, 1.87, 3.54, 0.075, 0.13, joint)
    box(1.03, 2.43, -0.13, 0.12, -0.36, 0.67, plaster)
    box(2.42, 8.43, -0.13, 0.12, -0.36, 0.67, coping)

    # SE return and the compound slope. Sample the glass roof in shallow courses between its
    # measured sections, tapering the final course into the upper terrace.
    profiles = [(1.24, 10.9, 0.098), (3, 10.45, 0.078), (5, 9.32, 0.05), (7, 8.15, 0.022), (8.5, 7.48, 0.014)]

    def section(t):
        for (u, h0, k0), (v, h1, k1) in zip(profiles, profiles[1:]):
            if t <= v:
                f = max(0, (t - u) / (v - u))
                return h0 + f * (h1 - h0), k0 + f * (k1 - k0)

    for i in range(37):
        a, b = 1.04 + i * 0.2, 1.24 + i * 0.2
        t = (a + b) / 2
        h, k = section(t)
        box(a, b, -0.14, 0.12, 0.65, h - 0.075, blues[i // 6])
        box(a, b, -0.16, 0.16, h - 0.085, h, edge)
        if i == 0:
            continue
        for j in range(23):
            d = 0.12 + j * 0.28
            z = h - k * (d + 0.14) ** 2
            if z < 7.08 or d > 6.95 - 0.092 * (t - 1.2) ** 2:
                break
            tint = "#357aa0" if (i // 5 + j // 4) % 2 else "#4089ae"
            box(a, b, d, d + 0.28, 7.01, z - 0.035, tint)
    for i in range(8):
        t = 1.04 + i * 1.05
        box(t - 0.032, t + 0.032, -0.21, -0.07, 0.6, section(t)[0] - 0.06, bar)
    for i in range(10):
        y = 0.68 + i * 1.04
        end = 8.42
        for (u, h0, _), (v, h1, _) in zip(profiles, profiles[1:]):
            if h0 >= y >= h1:
                end = u + (v - u) * (h0 - y) / (h0 - h1)
        box(1.04, end, -0.205, -0.09, y - 0.03, y + 0.03, bar)

    # A grey curtain wall continues to the park. The rising white skirt and occasional red
    # opening lights run across the change of level beneath the outdoor stair.
    panes = (mirror, smoke, "#748993", "#607886")
    glazing(False, 7.16, 11.55, 1.43, 0.39, 3.52, 4, panes, steel, (1.4, 2.45, 3.5), -1)
    glazing(False, 8.31, 11.55, 2.49, 3.52, 6.96, 3, panes, steel, (4.55, 5.6, 6.65), -1)
    glazing(False, 11.55, 16.25, 1.47, 0.39, 3.55, 5, panes, steel, (1.4, 2.45, 3.5), -1)
    for i in range(46):
        d = 7.14 + i * 0.2
        h = 0.54 + 0.023 * (d - 7.14) ** 2
        box(1.285, 1.63, d, d + 0.2, -0.27, h, plaster, coping)
    for d, y in ((7.73, 1.93), (10.84, 1.93), (7.73, 4.03)):
        box(1.21, 1.32, d - 0.49, d + 0.49, y - 0.49, y + 0.49, "#9d3e51")
        box(1.19, 1.23, d - 0.406, d + 0.406, y - 0.41, y + 0.41, mirror)
    for d, h in ((7.22, 5.86), (8.3, 5.9), (9.38, 5.32), (10.46, 4.65), (11.54, 4.11)):
        box(1.31, 1.42, d - 0.03, d + 0.03, 3.48, h, steel)
    box(1.3, 1.39, 7.19, 10.36, 4.53, 4.59, steel)
    box(1.3, 1.39, 7.19, 8.86, 5.58, 5.64, steel)
    glazing(True, 1.5, 6.62, 16.25, 0.59, 3.51, 5, panes, steel, (1.41, 2.45, 3.46), 1)
    glazing(False, 12.98, 16.19, 6.75, 0.55, 3.49, 3, panes, steel, (1.41, 2.45, 3.44), 1)
    glazing(True, 2.55, 7.76, 11.58, 3.53, 6.92, 5, panes, steel, (4.72, 5.76), 1)
    for t in (2.65, 3.68, 4.71, 5.74):
        box(t, t + 0.019, 11.65, 16.18, 3.51, 3.532, joint)
    for d in (12.52, 13.42, 14.32, 15.22):
        box(1.61, 6.56, d, d + 0.019, 3.51, 3.533, joint)
    balustrade(True, 1.56, 6.55, 16.13, 3.52, 5)
    balustrade(False, 13.42, 16.13, 1.58, 3.52, 3)
    balustrade(False, 13.06, 16.13, 6.57, 3.52, 3)
    balustrade(True, 6.58, 7.59, 13.07, 3.52, 1)
    balustrade(False, 11.51, 13.07, 7.59, 3.52, 2)

    # Rise from the park terrace, cross the SW glass and turn NE onto the upper deck.
    # The two landings and return flight are inferred where the glass hides the treads.
    def stair(d0, d1, count, start, end):
        for i in range(count):
            a = d1 - (i + 1) * (d1 - d0) / count
            b = d1 - i * (d1 - d0) / count
            y = start + (end - start) * (i + 1) / count
            if a < 11.6:
                box(1.37, 2.53, a, b, 3.51, y - 0.3, panes[i // 3])
            box(1.24, 2.56, a, b, y - 0.31, y, coping, paving)
            box(1.25, 1.31, a, b, y + 0.12, y + 0.94, rail)
            box(1.22, 1.34, a, b, y + 0.94, y + 1.02, silver)
            if i % 3 == 0:
                box(1.23, 1.32, b - 0.07, b, y, y + 1, steel)

    stair(11.98, 13.42, 5, 3.52, 4.39)
    box(1.37, 2.53, 11.55, 11.98, 3.51, 4.1, smoke)
    box(1.24, 2.56, 11.55, 11.98, 4.08, 4.39, steel, paving)
    balustrade(False, 11.55, 11.98, 1.28, 4.39, 1)
    stair(8.31, 11.55, 11, 4.39, 6.23)
    box(1.37, 2.53, 7.16, 8.31, 3.51, 5.97, mirror)
    box(1.24, 2.56, 7.16, 8.31, 5.96, 6.23, steel, paving)
    balustrade(False, 7.19, 8.31, 1.28, 6.23, 1)
    for i in range(5):
        t, y = 2.55 + i * 0.3, 6.23 + (i + 1) * 0.162
        box(t, t + 0.3, 7.2, 8.31, 6.12, y, coping, paving)
        box(t, t + 0.3, 8.23, 8.29, y, y + 0.93, rail, silver)

    # The low NE landing wraps the rounded end of the footprint. Its higher corner returns
    # in the scan are confined to the perimeter, leaving the middle of the deck open.
    glazing(True, 8.41, 12.2, 0.24, 0.38, 6.98, 4, panes, steel, (1.44, 2.48, 3.52, 4.56, 5.6, 6.64), -1)
    glazing(True, 12.2, 18.21, 0.29, 0.38, 3.67, 6, panes, steel, (1.44, 2.48, 3.52), -1)
    glazing(False, 0.34, 4.18, 12.24, 3.68, 6.98, 4, panes, silver, (6.14,), 1)
    balustrade(True, 12.28, 17.93, 0.44, 3.68, 5)
    balustrade(False, 0.49, 3.15, 17.98, 3.68, 3)
    # Follow the angled walls with mullions on their mapped edges. The NW and NE returns
    # are hidden in the photograph, so continue the visible module around the garden.
    for t0, d0, t1, d1, count, h in (
        (18.34, 0.32, 18.05, 3.11, 3, 3.68), (18.05, 3.11, 17.28, 4.71, 2, 3.68),
        (17.28, 4.71, 16.12, 5.93, 2, 3.68), (16.12, 5.93, 14.85, 6.72, 2, 3.68),
        (14.38, 8.65, 13.7, 11.51, 3, 7.04), (12.78, 12.07, 7.81, 11.31, 5, 7.04)):
        for i in range(count + 1):
            t, d = t0 + (t1 - t0) * i / count, d0 + (d1 - d0) * i / count
            box(t - 0.063, t + 0.063, d - 0.063, d + 0.063, 0.29, h, silver)
    glazing(False, 4.15, 8.65, 14.47, 0.44, 6.9, 4, panes, steel, (2.47, 3.51, 5.6), 1)
    glazing(True, 12.21, 14.4, 4.1, 3.68, 6.99, 2, panes, steel, (4.71, 5.77), -1)
    for i in range(21):
        a = 0.16 + i * 0.061
        t, d = 13.3 + 4.58 * cos(a), 2.34 + 4.23 * sin(a)
        box(t - 0.17, t + 0.17, d - 0.15, d + 0.15, 3.64, 4.62, rail, silver)
        if i % 4 == 0:
            roundel(t, d, 0.045, 3.66, 4.69, steel)
    for t in (16.88, 17.94):
        roundel(t, 0.58, 0.1, 3.66, 7.12, steel)
    box(16.76, 18.1, 0.48, 0.68, 6.97, 7.16, silver)
    for t in (13.22, 14.27, 15.32, 16.37, 17.42):
        box(t, t + 0.019, 0.47, 3.96, 3.67, 3.692, joint)
    for d in (1.43, 2.4, 3.37):
        box(12.29, 17.8, d, d + 0.019, 3.67, 3.693, joint)

    # Paving, outer rails and the terrace edge that follows the back of the sail.
    for i in range(13):
        t = 2.6 + i * 0.76
        box(t, t + 0.022, 8.32 if t < 4.1 else 0.45, 11.29, 7.038, 7.058, joint)
    for i in range(14):
        d = 0.75 + i * 0.76
        box(4.1 if d < 8.32 else 2.57, 12.16, d, d + 0.022, 7.038, 7.059, joint)
    balustrade(True, 8.24, 12.09, 0.52, 7.04, 4)
    balustrade(False, 0.52, 4.26, 12.09, 7.04, 4)
    balustrade(True, 2.59, 6.52, 11.29, 7.04, 4)
    balustrade(False, 8.35, 11.29, 2.59, 7.04, 3)
    for i in range(36):
        a = i * pi / 70
        t, d = 3.09 + 5.55 * sin(a), 0.43 + 6.41 * cos(a)
        box(t - 0.145, t + 0.145, d - 0.16, d + 0.16, 7.04, 7.68, "#79939e", silver)
        box(t - 0.15, t + 0.15, d - 0.16, d + 0.16, 7.89, 7.94, steel)
        if i % 5 == 0:
            roundel(t, d, 0.041, 7.04, 7.91, steel)
    # Three hooked stainless stacks beside the stairwell.
    for d in (8.53, 9.81, 11.09):
        roundel(2.78, d, 0.108, 7.04, 9.24, silver)
        for i in range(6):
            a = i * pi / 5
            z = 9.24 + 0.26 * sin(a)
            roundel(3.04 - 0.26 * cos(a), d, 0.12, z - 0.13, z + 0.13, silver, "sphere")
        roundel(3.3, d, 0.116, 9.03, 9.26, steel)

    # A curved raised garden encloses two circular roof lights. Its inside edge turns back towards
    # the small triangular basin, with an open paved area between the garden and the sail.
    for i in range(36):
        d = 4.1 + i * 0.21
        inside = 11.84 - 0.043 * (d - 4.28) ** 2 - 0.00094 * (d - 4.28) ** 4
        outside = min(14.25, 14.43 - 0.21 * (d - 6.5))
        box(inside, outside, d, d + 0.21, 7.02, 7.47, plaster, "#9a9b79")
        box(inside - 0.1, inside + 0.19, d, d + 0.21, 7.04, 7.73, plaster, coping)
        box(outside - 0.21, outside + 0.05, d, d + 0.21, 7.04, 8.19, plaster, coping)
    box(11.73, 14.26, 4.02, 4.26, 7.01, 7.82, plaster, coping)
    box(6.39, 13.42, 11.36, 11.65, 7.01, 7.83, plaster, coping)
    for i in range(19):
        angle = pi * (i / 18 - 0.5)
        t, d = 7.12 - 1.19 * cos(angle), 10.45 + 1.01 * sin(angle)
        box(t - 0.16, t + 0.16, d - 0.15, d + 0.15, 7.04, 7.74, plaster, coping)
    for d in (6.34, 8.5):
        roundel(12.37, d, 0.67, 7.45, 7.63, coping)
        roundel(12.37, d, 0.54, 7.62, 7.78, "#dce6e7")
    for t, d in ((13.42, 6.49), (13.01, 9.79)):
        box(t - 0.33, t + 0.33, d - 0.6, d + 0.6, 7.44, 8.55, silver, steel)
        for k in range(5):
            box(t - 0.36, t - 0.31, d - 0.5 + 0.22 * k, d - 0.41 + 0.22 * k, 7.81, 8.44, steel)
    for i, (t, d) in enumerate(((12.83, 4.9), (13.26, 7.37), (11.57, 7.72), (10.41, 9.24),
                                (12.36, 10.77), (11.03, 10.47), (9.67, 10.83), (8.25, 10.61),
                                (7.02, 10.34), (5.86, 6.69), (7.77, 5.19), (9.08, 2.25))):
        roundel(t, d, 0.49, 7.04, 7.58, plaster)
        for j, tint in enumerate(("#657734", "#879942", "#a0ae4f", "#536e3c", "#8c9d4c")):
            a = 2 * pi * j / 5 + i
            h = 8.03 + 0.13 * ((i + j) % 4)
            roundel(t + 0.34 * cos(a), d + 0.32 * sin(a), 0.37, 7.53, h, tint, "sphere")
    for i in range(24):
        t = 6.63 + i * 0.135
        d = 7.04 + 2.09 * abs((i - 11.5) / 11.5)
        box(t, t + 0.135, d, 9.52, 7.04, 7.57, plaster, "#c34a67")
        if 1 < i < 22:
            box(t, t + 0.135, d + 0.29, 9.23, 7.56, 7.59, "#2473a8")
    for t in (6.96, 7.47):
        roundel(t, 9.32, 0.061, 7.58, 8.61, silver)
    box(6.81, 7.59, 9.16, 9.53, 8.56, 8.65, steel)

    return dict(
        eave_m=7.04, plinth_m=0.36, cornice=dict(height_m=0.22), string_courses_m=[3.51],
        colors=dict(wall=smoke, roof=paving, trim=plaster, plinth=coping),
        annexes=[dict(rect_m=[-1, 2.4, -1, 7.2], height_m=0.08, color=plaster),
                 dict(rect_m=[-1, 2.55, 7.2, 11.52], height_m=3.52, color=smoke),
                 dict(rect_m=[2.55, 4.05, 7.2, 8.31], height_m=6.21, color=smoke),
                 dict(rect_m=[-1, 7.82, 11.52, 17], height_m=3.52, color=smoke),
                 dict(rect_m=[12.18, 19, -1, 4.15], height_m=3.68, color=smoke),
                 dict(rect_m=[14.38, 19, 4.15, 8.65], height_m=3.68, color=smoke)],
        roof=dict(parts=[dict(kind="flat")]), blocks=blocks)


E.append(entry(244913029, "Atol, Rynek Zygmunta Augusta", [22.9797238, 53.8438454], _atol(),
    "Within the 18.4 x 16.3 m bounding rectangle the SW sail peaks at 10.9 m near t=1.7, d=0.8, "
    "falling to 8.1 m near t=7.5 and about 7 m towards the NW. The central deck is 7.0-7.1 m, "
    "with raised areas at 7.5-8.6 m. The NW and NE terraces are 3.5 and 3.7 m respectively.",
    "The view along the NE axis places the blue screen and circular entrance at the SW end, the high tip "
    "towards the SE, the glazed stair wing towards the park on the NW and the garden and basin behind the stairs. "
    "The stepped curves, mullions, entrance recess, stairs, railings, vents, roof lights, planting, basin and colours are estimates. "
    "Glazing is opaque and the unseen elevations are inferred from the outline and roof levels.",
    []))


# The detached gatehouse is its own footprint. Its road anchor selects the NE end, so the gable
# seen above Atol's roof garden is at d=7.2. Both stepped verges stand proud of the tiled slopes.
def _atol_gatehouse():
    render, brick, tile, cap = "#eee9dc", "#a9604b", "#954438", "#753b34"
    blocks = []

    def block(t0, t1, d0, d1, low, high, color):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, d0, d1)], from_m=round(low, 3),
                           to_m=round(high, 3), color=color, top=color))

    for d in (0, 7.19):
        block(-0.15, 4.62, d - 0.23, d + 0.23, 3.47, 3.81, brick)
        for i in range(5):
            lo, hi = 3.81 + 0.433 * i, 4.243 + 0.433 * i
            a, b = 0.455 * i - 0.08, 4.55 - 0.455 * i
            block(a, b, d - 0.2, d + 0.2, lo, hi, render)
            for x in (a, b - 0.14):
                block(x, x + 0.14, d - 0.213, d + 0.213, lo, hi, brick)
            for x in (a, b - 0.455):
                block(x - 0.036, x + 0.491, d - 0.235, d + 0.235, hi, hi + 0.077, cap)
        for x in (0.09, 4.38):
            block(x - 0.14, x + 0.14, d - 0.115, d + 0.115, 0.38, 3.52, brick)
    block(2.15, 2.32, -0.07, 7.26, 5.64, 5.8, tile)
    for x in (-0.08, 4.55):
        block(x - 0.09, x + 0.09, 0.01, 7.18, 3.55, 3.71, cap)
    for i in range(1, 10):
        x = i * 0.235
        y = 3.83 + x * (5.72 - 3.83) / 2.235
        for t in (x, 4.47 - x):
            block(t - 0.022, t + 0.022, 0.17, 7.02, y - 0.04, y + 0.03, "#a95140")
    return dict(
        eave_m=3.83, plinth_m=0.45, cornice=dict(height_m=0.24), blank=["back", "right"],
        colors=dict(wall=render, trim=brick, roof=tile, glass="#53626a", door="#513834", plinth="#88756a"),
        storeys=[dict(sill_m=1.28, height_m=1.39, width_m=0.94)],
        front=dict(bays_t_m=[], doors=[dict(t_m=2.24, width_m=1.2, height_m=2.4, steps=1)]),
        facades=dict(left=dict(bays_m=[2.2, 5.0])),
        roof=dict(overhang_m=0.14, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.72,
                                               rect_m=[0, 4.47, 0.31, 6.88])]), blocks=blocks)


E.append(entry(244913031, "Budynek bramny przy Atolu, Rynek Zygmunta Augusta", [22.9796674, 53.8443435], _atol_gatehouse(),
    "A separate 4.5 x 7.2 m footprint. The roof falls on either side of a NE-SW ridge at about 5.6 m. "
    "The SW end reaches about 5.9 m and the lower slopes are around 4.1-4.5 m.",
    "The SW gable faces Atol across the paving. Pale infill with brick steps and red tile, about 3.8 m to the "
    "eaves. The door is in the NE end, towards the north side of the market square (told by the project author); "
    "two windows in the SE side are seen from the street. Step sizes, the matching NE gable and finishes are estimates. "
    "Trees obscure the NW side.",
    []))

# Mostowa 21: a boarded timber house with a gabled porch, one of the last wooden houses of the street.
E.append(entry(245475206, "Dom drewniany, ul. Mostowa 21", [22.9829384, 53.8459679], dict(
    eave_m=3.5, plinth_m=0.5,
    colors=dict(wall="#b9853f", side="#a87838", trim="#6a3b2a", plinth="#8f8b84", roof="#4a2a26", gable="#a87838",
                glass="#8a9aa3", door="#5a3524", frame="#6a3b2a", chimney="#c9b27a"),
    cornice=dict(height_m=0.2),
    storeys=[dict(sill_m=1.1, height_m=1.6, width_m=1.15, surround=True)],
    front=dict(bays_t_m=[1.9, 4.2, 8.9, 11.1], doors=[dict(t_m=6.5, width_m=1.2, height_m=2.2, steps=2)]),
    blocks=[dict(rect_m=[5.4, 5.55, -1.45, -1.3], from_m=0.5, to_m=2.75, color="#6a3b2a", top="#6a3b2a"),
            dict(rect_m=[7.45, 7.6, -1.45, -1.3], from_m=0.5, to_m=2.75, color="#6a3b2a", top="#6a3b2a"),
            dict(rect_m=[5.3, 7.7, -1.5, 0.0], from_m=0.0, to_m=0.5, color="#8f8b84", top="#8f8b84"),
            dict(rect_m=[5.4, 7.6, -1.45, -1.38], from_m=0.5, to_m=1.4, color="#c9953f", top="#c9953f"),
            dict(rect_m=[5.1, 7.9, -1.6, 0.0], from_m=2.75, to_m=2.95, color="#6a3b2a", top="#4a2a26"),
            dict(rect_m=[5.6, 7.4, -1.6, 0.0], from_m=2.95, to_m=3.2, color="#b9853f", top="#4a2a26"),
            dict(rect_m=[6.1, 6.9, -1.6, 0.0], from_m=3.2, to_m=3.42, color="#b9853f", top="#4a2a26")],
    chimneys=[dict(t_m=4.6, d_m=5.0, top_m=8.9, size_m=[0.9, 0.7], color="#c9b27a")],
    roof=dict(overhang_m=0.5, color="#4a2a26", parts=[
        dict(rect_m=[0.0, 12.6, 0.0, 10.1], kind="gable", ridge="parallel", ridge_m=8.0),
        dict(rect_m=[5.3, 8.7, 10.1, 12.0], kind="gable", ridge="perpendicular", eave_m=3.5, ridge_m=6.2)])),
    "12.6 x 12.0 m with a rear extension; eave about 3.5 m, ridge 8.0 m parallel to the street.",
    "honey-coloured horizontal boarding with dark brown frames, four windows and a central gabled porch on posts, a dark brown tile roof and a yellow brick chimney; the sides and back were not photographed.",
    [photo("21 Mostowa Street in Augustow 01.jpg", "Witia", "CC BY-SA 4.0", "2012-04-10")]))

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

# The two buildings at the port, the lakeside villa and the chapel. Keep the small joinery
# in the same street frame as the roof survey, including on stepped and recessed walls.
class _Joinery:
    def __init__(self):
        self.blocks = []

    def block(self, t0, t1, d0, d1, low, high, color, top=None, shape=None):
        self.blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, d0, d1)], from_m=round(low, 3),
                                to_m=round(high, 3), color=color, top=top or color))
        if shape:
            self.blocks[-1]["shape"] = shape

    def face(self, side, line, at, width, low, high, color, out=0.05, thickness=0.05):
        """Apply a strip to a wall at constant d (front/back) or t (left/right). 'at' is absolute t or d."""
        sign = -1 if side in ("front", "left") else 1
        a, b = sorted((line + sign * (out - thickness), line + sign * out))
        span = (at - width / 2, at + width / 2)
        rect = (*span, a, b) if side in ("front", "back") else (a, b, *span)
        self.block(*rect, low, high, color)

    def window(self, side, line, at, width, low, high, frame, glass, panes=2, transom=0.68, out=0.1):
        def strip(x, w, y0, y1, color, lift):
            self.face(side, line, x, w, y0, y1, color, out + lift, 0.045 if lift else out + 0.02)

        strip(at, width + 0.17, low - 0.09, high + 0.09, frame, 0)
        strip(at, width, low, high, glass, 0.025)
        for k in range(1, panes):
            strip(at + width * (k / panes - 0.5), 0.055, low, high, frame, 0.05)
        if transom:
            y = low + (high - low) * transom
            strip(at, width, y, y + 0.055, frame, 0.05)


def _water_authority():
    j = _Joinery()
    block, face = j.block, j.face
    cream, ivory, white, ochre = "#eddab6", "#f7eacb", "#fffaf0", "#ce8560"
    slate, glass, iron, stone, brick = "#58626e", "#42535c", "#343337", "#aaa395", "#786455"
    # The low patch in front of the tower is the landing, not a room. The fence has a break at the steps.
    for i in range(8):
        block(0.69, 7.2, 0.46 - 0.29 * (i + 1), 0.46 - 0.29 * i, -0.5, 1.27 - 0.155 * i, stone)
        for t in (0.55, 7.32):
            block(t - 0.15, t + 0.15, 0.46 - 0.29 * (i + 1), 0.46 - 0.29 * i, -0.5, 1.96 - 0.155 * i, ivory, stone)
    block(0.4, 0.73, 0.44, 4.42, 1.2, 1.97, ivory, stone)
    block(1.34, 4.16, 3.37, 4.41, 4.8, 4.91, iron)
    for t in (1.51, 3.99):
        block(t - 0.045, t + 0.045, 4.2, 4.4, 3.91, 4.82, iron)
    face("front", 4.37, 2.75, 1.12, 3.98, 4.51, "#9d3134", 0.17, 0.18)
    j.window("front", 4.37, 2.75, 1.02, 1.36, 3.77, "#584238", "#36444a", transom=0.8, out=0.18)

    # Square belvedere, projecting cornices, fluted corner strips and the triple lights on all four faces.
    block(0, 5.48, 4.38, 9.91, 10.55, 15.58, cream)
    block(0.12, 5.36, 4.5, 9.79, 15.57, 18.63, ivory)
    for y, h, lip, tint in ((14.88, 0.14, 0.1, white), (15.22, 0.18, 0.19, white), (15.4, 0.22, 0.36, white),
                            (15.62, 0.07, 0.4, slate), (16.37, 0.09, 0, "#884d3a"), (18.16, 0.09, 0, "#884d3a"),
                            (18.25, 0.18, 0.13, white), (18.43, 0.22, 0.31, white)):
        block(-lip, 5.48 + lip, 4.38 - lip, 9.91 + lip, y, y + h, tint)
    for side, line, mid in (("front", 4.38, 2.74), ("left", 0, 7.145), ("right", 5.48, 7.145), ("back", 9.91, 2.74)):
        upper = line + (0.12 if side in ("front", "left") else -0.12)
        for k in range(8):
            face(side, upper, mid, 5.2, 16.53 + 0.2 * k, 16.55 + 0.2 * k, "#c8ac89", 0.018)
        for k in (-1, 0, 1):
            j.window(side, upper, mid + k * 0.99, 0.69, 16.56, 17.98, white, "#687784", transom=0.82)
        for k in range(16):
            face(side, line, mid + (k - 7.5) * 0.34, 0.17, 14.54, 14.9, white, 0.11, 0.13)
        for k in (-1, 1):
            face(side, line, mid + k * 2.44, 0.55, 10.6, 14.88, white, 0.08, 0.1)
            face(side, line, mid + k * 2.44, 0.21, 11.02, 14.4, ochre, 0.105)
        if side in ("front", "left"):
            for k in (-1, 1):
                face(side, line, mid + k * 2.44, 0.55, 1.35, 10.55, white, 0.09, 0.12)
        else:
            j.window(side, line, mid, 1.28, 11.62, 13.9, white, glass)
    # The little upper balcony looks towards the basin. Below and farther round the corner
    # a much wider bow carries a second iron railing. Follow its radius in short chords.
    for mid, radius, depth, line, level, count in ((7.14, 1.03, 0.78, 0, 10.85, 9), (13.58, 2.55, 2.25, 1.36, 5.98, 15)):
        last = line
        for k in range(count):
            a, b = mid + radius * (2 * k / count - 1), mid + radius * (2 * (k + 1) / count - 1)
            edge = line - depth * (1 - (((a + b) / 2 - mid) / radius) ** 2) ** 0.5
            if line:
                block(edge, line + 0.05, a, b, -1.5, 0.94, brick)
                block(edge, line + 0.05, a, b, 0.94, level - 0.3, cream)
                block(edge - 0.05, line + 0.05, a, b, 1.98, 2.12, white)
            block(edge - 0.12, line + 0.08, a, b, level - 0.32, level, white, stone)
            block(edge, edge + 0.055, a, a + 0.044, level, level + 0.87, iron)
            for y in (level + 0.08, level + 0.83):
                block(edge - 0.035, edge + 0.035, a, b, y, y + 0.055, iron)
                block(min(last, edge) - 0.035, max(last, edge) + 0.035, a, a + 0.044, y, y + 0.055, iron)
                if k == count - 1:
                    block(edge - 0.035, line + 0.035, b - 0.044, b, y, y + 0.055, iron)
            last = edge
    for d, t in ((11.99, -0.61), (13.58, -0.89), (15.17, -0.61)):
        block(t, 0.08, d - 0.56, d + 0.56, 2.16, 4.84, cream)
        j.window("left", t, d, 0.93, 2.25, 4.68, white, glass, out=0.12)
    j.window("left", 1.36, 13.58, 1.35, 6.86, 9.35, white, glass)
    for d in (10.45, 16.71):
        face("left", 1.36, d, 0.46, 1.1, 10.47, white, 0.11, 0.13)

    for t in (2.75, 6.44):
        j.window("front", 4.39, t, 1.17, 6.85, 9.3, white, glass)
        face("front", 4.39, t, 1.66, 9.45, 9.62, white, 0.13, 0.15)
    block(16.98, 17.76, 4.81, 5.55, 9.26, 10.63, ivory)

    face("front", 4.38, 2.75, 1.91, 13.99, 14.14, white, 0.17, 0.2)
    # Relief on the entrance wing. Two arched windows below a group of three and the crossed anchors.
    for t in (7.72, 12.15):
        face("front", 0, t, 0.4, 1, 10.59, white, 0.1, 0.12)
    for t in (8.76, 9.94, 11.12):
        face("front", 0, t, 0.98, 6.17, 6.54, white, 0.09, 0.1)
        face("front", 0, t, 0.76, 6.24, 6.47, cream, 0.115)
    for t in (8.16, 9.35, 10.53, 11.72):
        face("front", 0, t, 0.14, 6.21, 6.49, ochre, 0.105)
    for t, w in ((9.94, 5.04), (7.7, 0.44), (12.18, 0.44)):
        block(t - w / 2, t + w / 2, -0.07, 0.39, 10.59, 11.33 if w > 1 else 11.58, ivory, slate)
    for k, width in enumerate((2.96, 2.48, 1.93, 1.52, 1.31, 1.24)):
        face("front", 0, 9.94, width, 11.32 + k * 0.14, 11.46 + k * 0.14, ivory, 0.105, 0.47)
    for k, row in enumerate((" #   # ", "  # #  ", "   #   ", "  # #  ", "#     #", " ## ## ")):
        for i, pixel in enumerate(row):
            if pixel == "#":
                face("front", 0, 9.94 + (i - 3) * 0.082, 0.105, 11.88 - k * 0.082, 11.98 - k * 0.082, iron, 0.15)
    for t in (2.75, 6.44):
        face("front", 4.39, t, 1.37, 6.07, 6.53, white, 0.13, 0.15)
        face("front", 4.39, t, 1.06, 6.18, 6.44, cream, 0.155)
    for t in (8.93, 10.95):
        face("front", 0, t, 0.15, 4.68, 4.95, white, 0.18, 0.2)
    for t in (3.4, 6.9, 10.4):
        j.window("back", 17.32, t, 1.23, 2.25, 4.68, white, glass)
        j.window("back", 17.32, t, 1.23, 6.86, 9.35, white, glass)
    # The lower, long wing steps back by 3 m. The two gable ends are visible from across the port.
    for side, line, lo, hi, bays in (("front", 0, 12.4, 21.55, (14.32, 17.05, 19.78)),
                                     ("front", 3, 21.55, 27.9, (23.38, 26.04)),
                                     ("right", 28.02, 3, 20, (5.47, 8.44, 11.41, 14.43, 17.98)),
                                     ("back", 20.05, 21.1, 28.07, (23.02, 26.14)),
                                     ("back", 16.63, 12.4, 21.1, (14.15, 16.7, 19.3))):
        for y, h, tint in ((-1.5, 2.4, brick), (1.91, 0.14, white), (5.74, 0.36, white)):
            face(side, line, (lo + hi) / 2, hi - lo, y, y + h, tint, 0.12, 0.29)
        for x in bays:
            j.window(side, line, x, 1.35, 2.16, 4.72, white, glass, out=0.13)
            face(side, line, x, 1.87, 4.86, 5.03, white, 0.17, 0.29)
    j.window("right", 28.02, 8.4, 1.12, 8.58, 10.24, white, glass)
    j.window("right", 12.41, 11.64, 1.08, 11.02, 12.48, white, glass)
    j.window("left", 7.46, 2.08, 1.26, 6.87, 9.34, white, glass)
    # An additional short roof plane continues the rear slope beyond the offset gable.
    return dict(eave_m=10.62, plinth_m=0.92, colors=dict(wall=cream, trim=white, plinth=brick, roof=slate, glass=glass,
                frame=white, chimney=ivory, door="#493932"), string_courses_m=[2.02, 5.76, 6.66],
        cornice=dict(height_m=0.47, dentils=True), rustication=dict(to_m=5.56, step_m=0.56, color="#ddc9aa"),
        storeys=[dict(bays_t_m=[8.93, 10.95], width_m=1.36, height_m=2.58, sill_m=2.18, arched=True),
                 dict(bays_t_m=[8.76, 9.94, 11.12], width_m=0.81, height_m=2.46, sill_m=6.85, arched=True),
                 dict(bays_t_m=[2.75], width_m=1.3, height_m=2.37, sill_m=11.58, arched=True, apron=True, lintel=True)],
        front=dict(doors=[dict(t_m=2.75, width_m=1.39, height_m=3.92)]),
        facades=dict(left=dict(bays_m=[12.92], storeys=[
            dict(width_m=1.23, height_m=2.45, sill_m=2.18), dict(width_m=1.23, height_m=2.45, sill_m=6.85, lintel=True),
            dict(width_m=1.25, height_m=2.82, sill_m=11.08, arched=True, lintel=True)])), blank=["back", "right"],
        annexes=[dict(rect_m=[-1, 7.46, -1, 4.39], height_m=1.27, color=ivory, top=stone),
                 dict(rect_m=[12.41, 21.55, -1, 17], height_m=6.1),
                 dict(rect_m=[21.55, 29, 2.99, 13.7], height_m=8.16),
                 dict(rect_m=[21.55, 29, 13.7, 17], height_m=6.1),
                 dict(rect_m=[21.06, 29, 17, 21], height_m=5.93)],
        blocks=j.blocks, roof=dict(overhang_m=0.27, parts=[
            dict(kind="gable", rect_m=[12.41, 21.55, 0, 16.69], eave_m=6.1, ridge_m=11.91),
            dict(kind="gable", rect_m=[21.55, 27.98, 3, 13.7], eave_m=8.18, ridge_m=11.91),
            dict(kind="gable", rect_m=[21.55, 28.01, 10.69, 16.71], eave_m=6.09, ridge_m=8.19),
            dict(kind="gable", rect_m=[21.1, 28.05, 13.69, 20.03], eave_m=5.94, ridge_m=6.86),
            dict(kind="hip", rect_m=[1.36, 12.41, 5.57, 17.3], eave_m=10.62, ridge_m=14.05),
            dict(kind="gable", rect_m=[6.96, 12.41, 5.57, 17.3], eave_m=10.62, ridge_m=14.05, overhang_m=0),
            dict(kind="gable", ridge="perpendicular", rect_m=[7.46, 12.41, 0.32, 8.2], ridge_m=11.96, overhang_m=0.12),
            dict(kind="hip", rect_m=[8.99, 10.89, -0.1, 0.48], eave_m=12.16, ridge_m=12.43, overhang_m=0.035),
            dict(kind="hip", rect_m=[-0.29, 5.77, 4.09, 10.2], eave_m=18.65, ridge_m=19.57, overhang_m=0.13)]),
        chimneys=[dict(t_m=t, d_m=d, top_m=h, size_m=[0.78, 0.74])
                  for t, d, h in ((6.37, 9.85, 14.94), (10.06, 6.69, 12.97), (17.37, 5.18, 12.24),
                                  (16.58, 8.37, 12.97), (25.46, 8.85, 13.03))])


E.append(entry(247400029, "Budynek b. Zarządu Wodnego, ul. 29 Listopada 5", [22.9936352, 53.8424520], _water_authority(),
    "28.1 x 20.1 m envelope. At the left of the SE approach a 1.1-1.3 m landing precedes a 5.5 m square tower "
    "at d=4.4-9.9 m (18.8 m edges, 19.5 m crown). The higher wing has eaves around 10.6 m and ridge about 14 m. "
    "The long wing rises from 6.1 to 11.9 m, with an 8.2 m setback and a rear return near 6-7 m.",
    "The landing and tower put the door, stairs and paired/triple arches towards 29 Listopada. The water views "
    "put the bow and iron balconies on the SW return. The 2024 view sets the cream, white and terracotta trim, "
    "slate-grey roof, anchor relief and glazed lookout. Estimated opening sizes and spacing, colours, mouldings, "
    "stairs, crest, faceted bay, railings, chimney sizes, roof joins, rear slopes and less visible north and yard bays.",
    [photo("PGW Wody Polskie - Zarząd Zlewni w Augustowie.jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12"),
     photo("Augustów Water Authority in Augustow 04 panorama.jpg", "Witia", "CC BY-SA 4.0", "2016-11-28"),
     photo("Augustow July 2013 25.JPG", "myself (User:Piotrus)", "CC BY-SA 3.0", "2013-07-09"),
     *[photo(f"Water Authority in Augustow 0{i}.jpg", "Witia", WITIA, "2011-04-26") for i in range(1, 5)]]))


def _canal_museum():
    j = _Joinery()
    block, face = j.block, j.face
    wood, boards, joint, shutters, frame = "#57372e", "#462b26", "#37231e", "#964c32", "#793e2a"
    stone, slate, shingle, paper = "#ada28d", "#383336", "#594d39", "#e0d9c8"
    # Projecting porch on the mapped path. Cut back the wall to the house line, retain the raised floor.
    for i in range(3):
        block(4.63 - 0.04 * i, 6.05 + 0.04 * i, -0.32 * (i + 1), -0.32 * i, -0.35, 0.49 - 0.16 * i, stone)
    for t in (4.07, 4.73, 5.95, 6.52):
        block(t - 0.073, t + 0.073, 0.015, 0.16, 0.51, 3.04, wood)
    for t in (4.07, 6.52):
        for h in (0.58, 1.31):
            block(t - 0.055, t + 0.055, 0.06, 1.48, h, h + 0.085, wood)
            block(max(4.07, t - 0.57), min(t + 0.66, 6.52), 0.04, 0.15, h, h + 0.085, wood)
        for k in range(1, 9):
            block(t - 0.032, t + 0.032, k * 0.16, k * 0.16 + 0.047, 0.63, 1.34, wood)
        for k in range(1, 4):
            x = t + (0.15 if t < 5 else -0.14) * k
            block(x - 0.023, x + 0.023, 0.055, 0.13, 0.63, 1.34, wood)
    block(3.92, 6.68, -0.08, 1.66, 2.92, 3.04, wood, boards)
    face("front", 1.51, 5.33, 1.15, 0.53, 2.72, boards, 0.15, 0.17)
    for t in (5.06, 5.6):
        face("front", 1.51, t, 0.5, 0.59, 2.62, frame, 0.18)
    # Horizontal siding above a skirt of upright boards. The front shutters are open in the 2024 view.
    for side, line, middle, length, bays in (("front", 1.5, 6.18, 12.35, (2.17, 9.55)),
                                             ("back", 9.62, 6.18, 12.35, (3.12, 9.22)),
                                             ("left", 0, 5.54, 8.15, (5.47,)),
                                             ("right", 12.35, 5.56, 8.12, (5.47,))):
        face(side, line, middle, length, 0.39, 1.29, boards, 0.063, 0.13)
        for k in range(10):
            y = 1.29 + k * 0.166
            face(side, line, middle, length, y, y + 0.023, joint, 0.038, 0.105)
        face(side, line, middle, length + 0.6, 2.92, 3.02, slate, 0.32, 0.36)
        for x in bays:
            if side == "front":
                j.window(side, line, x, 0.88, 1.38, 2.61, frame, "#475254")
                face(side, line, x, 0.88, 1.78, 1.825, frame, 0.153)
                for dx in (-0.75, 0.75):
                    face(side, line, x + dx, 0.43, 1.31, 2.68, shutters, 0.086, 0.15)
            else:
                face(side, line, x, 1.04, 1.29, 2.7, joint, 0.07, 0.1)
                for dx in (-0.235, 0.235):
                    face(side, line, x + dx, 0.44, 1.36, 2.63, shutters, 0.1)
                face(side, line, x, 1.04, 1.96, 2.015, slate, 0.135)
    for x, w in ((3.58, 0.78), (11.26, 1.45)):
        face("front", 1.5, x, w, 1.36, 2.74, paper, 0.15, 0.18)
        face("front", 1.5, x, w * 0.76, 1.92, 2.24, "#999383", 0.177)
    # Narrow battens on the lower skirt, and shingle courses following the four hips.
    for side, line, middle, length in (("front", 1.5, 6.18, 12.35), ("back", 9.62, 6.18, 12.35),
                                       ("left", 0, 5.54, 8.15), ("right", 12.35, 5.56, 8.12)):
        for i in range(round(length / 0.22)):
            x = middle - length / 2 + 0.1 + 0.22 * i
            if (side == "front" and 3.98 < x < 6.6) or (side == "back" and 4.71 < x < 6.08):
                continue
            face(side, line, x, 0.029, 0.4, 1.29, wood, 0.081)
        for i in range(1, 17):
            inset = 0.23 * i
            y = 3.08 + inset * 2.96 / 4.07
            face(side, line, middle, length - 2 * inset, y, y + 0.033, "#453b2c", 0.038 - inset, 0.09)
    # The rear photograph shows a shallow canopy, a separate door and a small set of steps.
    block(4.25, 6.62, 9.58, 10.71, 2.76, 2.86, boards, slate)
    for i in range(3):
        block(4.52, 6.32, 9.62 + 0.3 * i, 9.92 + 0.3 * i, -0.4, 0.49 - 0.16 * i, stone)
    for t in (0.06, 12.29):
        for d in (1.43, 9.7):
            block(t - 0.053, t + 0.053, d - 0.06, d + 0.06, 0.27, 3.08, slate)
    # Low eyebrow vents peep out of the shingle hips.
    parts = [dict(kind="hip", rect_m=[0, 12.35, 1.48, 9.62], ridge_m=6.04),
             dict(kind="gable", ridge="perpendicular", rect_m=[3.9, 6.73, -0.07, 3.1], eave_m=3.04,
                  ridge_m=4.07, overhang_m=0.16)]
    for t in (2.26, 10.09):
        block(t - 0.075, t + 0.075, 5.19, 5.89, 4.58, 5.07, joint)
        parts.append(dict(kind="hip", rect_m=[t - 0.28, t + 0.28, 5.08, 6], eave_m=5.03, ridge_m=5.19, overhang_m=0.04))
    block(5.5, 6.27, 7.24, 7.93, 4.31, 4.69, joint)
    parts.append(dict(kind="hip", rect_m=[5.44, 6.33, 7.22, 8.0], eave_m=4.68, ridge_m=4.87, overhang_m=0.04))
    return dict(eave_m=3.08, plinth_m=0.4, colors=dict(wall=wood, plinth=stone, trim=boards, roof=shingle,
                chimney="#80523c", gable=wood, door=frame), cornice=dict(height_m=0.13),
        annexes=[dict(rect_m=[3.97, 6.61, -0.1, 1.51], height_m=0.54, color=stone, top=wood)],
        facades=dict(back=dict(doors=[dict(t_m=6.94, width_m=1.13, height_m=2.63)])),
        roof=dict(overhang_m=0.35, parts=parts), chimneys=[dict(t_m=5.76, d_m=5.6, top_m=6.48, size_m=[0.6, 0.57])],
        blocks=j.blocks)


E.append(entry(247400028, "Dworek Zarządu Portu – Muzeum Kanału Augustowskiego, ul. 29 Listopada 5a",
    [22.9937714, 53.8425578], _canal_museum(),
    "12.4 x 8.2 m body plus a 2.6 x 1.5 m projection. Most returns are trees (up to 29 m over the building). "
    "The exposed strip around t=7.5-8 m rises from about 3.1 m at the rear to 5.8-6.0 m near d=5.5 m.",
    "OSM footway 689317149 ends at the SE porch towards 29 Listopada. The tower behind the timber house in "
    "the older views and the shallow rear canopy distinguish the NW face. Dark siding, open front shutters, boards, "
    "four porch posts and rails follow the 2024 view. The porch is offset as mapped despite the more central appearance "
    "in the photographs. Estimated hidden roof slopes, vents, chimney, boards, colours, shutter positions on the "
    "other sides, openings, rails, notice panels without lettering, rear door and steps.",
    [photo("Muzeum Kanału Augustowskiego (1).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12"),
     photo("Augustow 02Port.jpg", "Pankrzysztoff", WITIA, "2014-09-19"),
     *[photo(f"Augustów Canal Museum 0{i}.jpg", "Witia", WITIA, "2011-04-26") for i in range(1, 5)]]))


def _zasztowt():
    j = _Joinery()
    block, face = j.block, j.face
    plaster, masonry, joint = "#f4f1e9", "#cfc5b2", "#ac9f8a"
    fascia, roof, timber, glass = "#635e58", "#797871", "#753e2d", "#46535a"
    # Ground climbs by over a metre under the house. Use common slab levels through the plan.
    # The stone wing at the left is lower than the adjoining open veranda.
    block(-0.2, 3.91, -0.29, 1.86, 3.38, 3.61, fascia, roof)
    for k in range(7):
        y = 0.53 + 0.41 * k
        face("front", 0, 1.81, 3.62, y, y + 0.027, joint, 0.053, 0.1)
        for i in range(4):
            t = 0.18 + i * 0.95 + 0.46 * (k % 2)
            face("front", 0, t, 0.024, y, y + 0.41, joint, 0.054, 0.1)
    j.window("front", 0, 1.97, 1.54, 1.96, 2.71, "#8d6343", glass, 3, 0)
    # A setback in the lower wall leaves an open corner below the long canopy.
    block(3.63, 10.74, -0.15, 2.05, 2.58, 2.78, plaster, "#9d9083")
    block(3.45, 10.97, -0.34, 2.1, 5.38, 5.61, fascia, roof)
    for t in (3.8, 5.1, 6.42, 8.67, 10.56):
        block(t - 0.068, t + 0.068, -0.056, 0.084, 2.77, 5.4, timber)
    for y in (2.94, 3.52):
        block(3.75, 10.61, -0.06, 0.04, y, y + 0.073, timber)
        block(3.75, 3.85, 0.01, 1.95, y, y + 0.073, timber)
    for t in (4.45, 5.76, 7.16, 7.91, 9.56):
        block(t - 0.042, t + 0.042, -0.047, 0.039, 2.76, 3.56, timber)
    for t in (5.66, 9.83):
        face("front", 1.92, t, 0.91, 2.78, 4.93, timber, 0.1, 0.13)
        face("front", 1.92, t, 0.65, 3.63, 4.77, glass, 0.14)
    j.window("front", 1.92, 4.45, 0.74, 3.93, 4.78, timber, glass, 1, 0)
    j.window("front", 1.92, 7.64, 2.45, 3.56, 4.95, timber, glass, 3, 0.2)
    j.window("front", 0, 12.53, 1.96, 3.53, 4.93, timber, glass, 2, 0.22, 0.17)
    # The upper slab comes forward on the right, with a second notch at the far left.
    for t0, t1, d0, d1 in ((0, 3.2, 1.91, 9.77), (3.2, 6.07, 1.01, 12.92), (6.07, 9.89, 0.68, 12.92)):
        block(t0, t1, d0, d1, 5.35, 8.35, plaster)
        block(t0 - 0.24, t1 + 0.24, d0 - 0.29, d1 + 0.22, 8.33, 8.53, fascia, roof)
    block(-0.16, 3.69, 1.71, 13.1, 5.39, 5.59, fascia, roof)
    block(9.86, 14.54, -0.18, 13.13, 5.4, 5.61, fascia, roof)
    j.window("front", 0.68, 7.95, 2.44, 5.98, 7.85, timber, glass, 3, 0.27)
    j.window("left", 0, 4.02, 1.64, 6.08, 7.77, timber, glass, 2, 0)
    j.window("front", 1.91, 2.87, 0.52, 4.06, 5.17, fascia, glass, 1, 0.5)
    for side, line, xs in (("left", 0, (6.78, 10.86)), ("right", 14.36, (3.51, 7.46, 11.02)),
                           ("back", 12.94, (1.69, 5.11, 8.22, 12.27))):
        for x in xs:
            j.window(side, line, x, 1.47, 3.58, 4.95, timber, glass, 2, 0.23)
    for t in (4.85, 8.15):
        j.window("back", 12.92, t, 1.47, 6.05, 7.75, timber, glass, 2, 0.25)
    for d in (4.91, 9.71):
        j.window("right", 9.89, d, 1.47, 6.05, 7.75, timber, glass, 2, 0.25)
    for t, d in ((3.85, 0.96), (6.11, 0.62), (9.79, 0.62)):
        block(t - 0.042, t + 0.042, d - 0.06, d + 0.04, 5.51, 8.34, timber)
    for t, d in ((8.63, 4.97), (8.58, 10.93), (2.37, 7.1)):
        block(t - 0.28, t + 0.28, d - 0.3, d + 0.3, 8.51, 9.36, fascia, roof)
    return dict(eave_m=5.56, plinth_m=2.61, colors=dict(wall=plaster, plinth=masonry, roof=roof, trim=fascia),
        cornice=dict(height_m=0.16), annexes=[
            dict(rect_m=[-0.1, 3.64, -0.1, 1.91], height_m=3.46, color=masonry),
            dict(rect_m=[3.64, 10.74, -0.1, 1.92], height_m=2.67, color=plaster)],
        roof=dict(parts=[dict(kind="flat")]), blocks=j.blocks)


E.append(entry(439594803, "Willa Zasztowta, ul. Zarzecze 30", [22.9866532, 53.8529923], _zasztowt(),
    "14.4 x 13 m rectangle in the Zarzecze frame. Two shallow roof levels about 5-6.7 and 7.8-9.2 m above "
    "sloping ground. The upper roof steps back at the left and stops near t=10 m. Small local peaks reach about 10 m.",
    "Inferred WSW veranda towards the downhill Zarzecze approach. The left setback and low right wing fit the "
    "photograph in this orientation. The Necko side is the left return. White plaster, pale masonry, thin dark fascias, "
    "reddish frames, tripartite windows and the recessed porch with railings follow the sole 2009 view. Estimated "
    "colours, levels relative to a single base, flat approximation of the roof falls, roof vents, recess depths, "
    "door and window sizes, obscured bays and all openings on unseen elevations.",
    [photo("Zasztowt's villa 01.JPG", "Witia", "CC BY-SA 4.0", "2009-08-21")]))


def _kneeling_chapel():
    from math import sqrt

    j = _Joinery()
    block, face = j.block, j.face
    yellow, white, panel, shadow = "#f3e1b5", "#fffcf0", "#fbf5e1", "#d9c599"
    iron, roof, glass, plinth = "#28272a", "#40474a", "#434d61", "#a49e8b"
    # The hip closes the east end. Only the western end of the longitudinal roof has a gable.
    parts = [dict(kind="gable", rect_m=[3.03, 13.86, 1.12, 6.67], ridge_m=8.27),
             dict(kind="hip", rect_m=[0.02, 7.6, 1.12, 6.67], ridge_m=8.27),
             dict(kind="gable", ridge="perpendicular", rect_m=[3.38, 8.7, 0.045, 7.81], ridge_m=8.22)]
    # The optional block shapes in landmark_townhouse.patch round the shafts and finials.
    # Older builds retain their full dimensions with the default square sections.
    # Open west portico. The outline includes the steps and colonnade, with the door behind them.
    block(11.45, 13.89, 1.11, 6.66, 5.94, 6.78, yellow)
    block(11.44, 13.98, 1.02, 6.74, 6.58, 6.79, white)
    for d in (1.55, 6.22):
        for y0, y1, width, shape in ((0.45, 1.61, 0.65, None), (1.61, 1.74, 0.75, None),
                                     (1.74, 5.66, 0.51, "column"), (5.66, 5.95, 0.65, None)):
            block(13.45 - width / 2, 13.45 + width / 2, d - width / 2, d + width / 2, y0, y1, white, shape=shape)
    for i in range(3):
        block(13.81 + i * 0.32, 14.13 + i * 0.32, 1.85 - i * 0.06, 5.94 + i * 0.06, -0.5, 0.5 - i * 0.16, plinth)
    face("right", 11.48, 3.9, 0.055, 0.51, 3.98, "#34251f", 0.13)
    block(11.93, 12, 3.86, 3.93, 5.44, 5.96, iron)
    block(11.83, 12.1, 3.76, 4.03, 5.16, 5.49, iron)
    # A round light on each porch return and in each diagonal face of the polygonal apse.
    # Vertical strips track the actual slope of each diagonal instead of floating in front of it.
    def round_light(t, d, dt, dd, level, radius, count):
        last = line
        for k in range(count):
            u = radius * ((2 * k + 1) / count - 1)
            h = sqrt(radius ** 2 - u ** 2)
            a, b = t + u * dt, d + u * dd
            w, depth = abs(dt) * radius / count + 0.03, abs(dd) * radius / count + 0.03
            block(a - w, a + w, b - depth, b + depth, level - h, level + h, glass)

    for side, line, sign, mid in (("front", 0.055, -1, 6.02), ("back", 7.81, 1, 6.1)):
        face(side, line, mid, 4.12, 1.06, 6.19, panel, 0.069, 0.17)
        for t in (mid - 2.32, mid + 2.32):
            face(side, line, t, 0.53, 1.06, 6.16, yellow, 0.16, 0.21)
        face(side, line, mid, 5.25, 6.06, 6.58, yellow, 0.2, 0.28)
        face(side, line, mid, 5.59, 6.58, 6.79, white, 0.27, 0.34)
        for y, width in ((2.54, 1.91), (2.65, 1.74), (2.76, 1.56)):
            face(side, line, mid, width, y, y + 0.12, yellow, 0.24, 0.3)
        for dx in (-0.39, 0.39):
            face(side, line, mid + dx, 0.035, 2.86, 5.29, iron, 0.18, 0.15)
        for y in (3.77, 4.67):
            face(side, line, mid, 1.46, y, y + 0.043, iron, 0.18, 0.15)
        # Recessed niches are on the two short returns beside the pediment.
        for t in (2.58, 9.52):
            edge = 1.17 if side == "front" else 6.67
            face(side, edge, t, 0.93, 1.1, 4.48, yellow, 0.24, 0.41)
            face(side, edge, t, 0.44, 2.26, 3.86, shadow, 0.26)
            for k, w in enumerate((0.42, 0.34, 0.22)):
                face(side, edge, t, w, 3.86 + k * 0.065, 3.925 + k * 0.065, shadow, 0.26)
            face(side, edge, t, 0.66, 2.14, 2.26, white, 0.33, 0.17)
            face(side, edge, t, 1.11, 4.44, 4.58, white, 0.32, 0.49)
            face(side, edge, t, 1.16, 4.58, 4.64, roof, 0.34, 0.51)
        round_light(10.62, (1.126 if sign < 0 else 6.638) + sign * 0.055, 1, 0, 4.91, 0.48, 15)
        round_light(0.78, 1.98 if sign < 0 else 5.9, 0.72, 0.695 * sign, 4.91, 0.48, 15)
        round_light(6.04, line + sign * 0.065, 1, 0, 7.37, 0.13, 7)
        # Raking white moulding below each dark verge.
        for k in (-1, 1):
            for i in range(22):
                x = (i + 0.5) * 0.11
                y = 7.99 - 0.52 * x
                face(side, line, 6.04 + k * x, 0.113, y - 0.092, y + 0.042, white, 0.063, 0.093)
    # Bell louvres on four sides and two lower finials above the paired cross gables.
    for t, d, top, louvres in ((13.19, 3.9, 9.5, True), (6.04, 0.51, 8.76, False), (6.04, 7.3, 8.76, False)):
        for y0, y1, w in ((7.63, 8.23, 0.73), (8.23, 8.39, 0.95), (8.39, top - 0.13, 0.76), (top - 0.13, top, 0.94)):
            block(t - w / 2, t + w / 2, d - w / 2, d + w / 2, y0, y1, yellow, roof)
        if louvres:
            for side, line, at in (("front", d - 0.38, t), ("back", d + 0.38, t),
                                   ("left", t - 0.38, d), ("right", t + 0.38, d)):
                face(side, line, at, 0.41, 8.56, 9.2, iron)
                for k in range(4):
                    face(side, line, at, 0.43, 8.59 + 0.15 * k, 8.64 + 0.15 * k, roof, 0.08)
        parts.append(dict(kind="hip", rect_m=[t - 0.38, t + 0.38, d - 0.38, d + 0.38],
                          eave_m=top, ridge_m=top + 0.24, overhang_m=0.025))
        block(t - 0.11, t + 0.11, d - 0.11, d + 0.11, top + 0.17, top + 0.39, iron, shape="sphere")
        block(t - 0.023, t + 0.023, d - 0.023, d + 0.023, top + 0.35, top + 1.16, iron)
        if louvres:
            block(t - 0.022, t + 0.022, d - 0.25, d + 0.25, top + 0.89, top + 0.935, iron)
        else:
            block(t - 0.27, t + 0.27, d - 0.02, d + 0.02, top + 0.89, top + 0.935, iron)
        for k in (-1, 1):
            for i in range(4):
                x = k * (0.04 + 0.055 * i)
                dx, dd = (0, x) if louvres else (x, 0)
                block(t + dx - 0.038, t + dx + 0.038, d + dd - 0.038, d + dd + 0.038,
                      top + 0.56 + i * 0.056, top + 0.635 + i * 0.056, iron)

    return dict(eave_m=6.79, plinth_m=1.1, colors=dict(wall=yellow, plinth=plinth, roof=roof, trim=white,
                glass=glass, door="#5b4132", gable=yellow), cornice=dict(height_m=0.21),
        annexes=[dict(rect_m=[11.47, 14.2, 1, 6.8], height_m=0.5, color=plinth, top=plinth)],
        storeys=[dict(sill_m=2.86, height_m=2.56, width_m=1.46, arched=True, bars=False)],
        front=dict(bays_t_m=[6.02]), blank=["left"],
        facades=dict(back=dict(bays_m=[7.78]), right=dict(doors=[dict(t_m=3.9, width_m=1.83, height_m=3.99)])),
        corners=[dict(at=corner, size_m=2.89, bays_m=[]) for corner in ("front-left", "back-left")],
        roof=dict(overhang_m=0.23, parts=parts), blocks=j.blocks)


E.append(entry(250105676, "Kaplica Klęczącego Pana Jezusa, ul. Zygmuntowska 65", [22.9666266, 53.8470453],
    _kneeling_chapel(),
    "13.9 x 7.8 m envelope on sheet N-34-82-B-d-4-3. Eaves about 6.8 m, longitudinal ridge 8.2-8.3 m. "
    "Cross ridge at t=6 m about 8.1 m with local peaks 8.7-9 m. A 9.5 m return near t=13.5 marks the turret.",
    "The square WNW end towards the roundabout carries the columned portico and belfry, opposite the polygonal "
    "ESE apse. The Zygmuntowska and Rajgrodzka views show matching pediments, tall arched lights, round windows, "
    "niches, pale yellow plaster, grey base, white trim and a dark metal roof. Estimated door and steps behind "
    "the columns, window tracery, mouldings, colours, hip over the apse, louvres, column and finial profiles, "
    "metal ornaments and heights above the small roof peaks. Shafts and balls are square on engines without "
    "round block shapes. The unseen end of the apse is plain.",
    [photo("Augustów, kaplica pw. Pana Jezusa Klęczącego 1.JPG", "Platanacero", "Public domain", "2009-10-04"),
     photo("Augustów Rajgrodzka kaplica 18.07.2009 p.jpg", "Przykuta", "CC BY-SA 4.0", "2009-07-18")]))
# The chapel is west of the sheet used by entry() for the town centre.
E[-1]["sources"][0] = dict(GUGIK, name="GUGiK NMPT 0.5 m and NMT 1 m, sheet N-34-82-B-d-4-3",
    url="https://opendata.geoportal.gov.pl/NumDaneWys/NMPT/82177/82177_1696251_N-34-82-B-d-4-3.asc")


# North-east extension. The downtown sheet in entry() does not cover these footprints.
def _ne_sheet(sheet, number):
    return dict(GUGIK, name=f"GUGiK NMPT 0.5 m and NMT 1 m, sheet {sheet}",
                url=f"https://opendata.geoportal.gov.pl/NumDaneWys/NMPT/82177/82177_{number}_{sheet}.asc")


_DABEK = _ne_sheet("N-34-83-A-c-3-1", 1696258)
_LIPOWIEC = _ne_sheet("N-34-83-A-c-3-3", 1696260)


def _foresters_hall():
    j = _Joinery()
    block, face = j.block, j.face
    pine, dark, oak, gold = "#503830", "#332726", "#78523b", "#d4a661"
    roof, iron, stone, glass, white = "#777778", "#884f40", "#88817a", "#303437", "#efece1"
    # The shoulders at d=7.6 separate the two-storey house from the tall single-room hall.
    parts = [dict(kind="gable", rect_m=[0, 13.78, 0, 7.57], ridge_m=11.35),
             dict(kind="gable", ridge="perpendicular", rect_m=[1.05, 12.68, 4.1, 26.65], eave_m=4.75, ridge_m=10.05),
             dict(kind="gable", rect_m=[1.06, 12.6, 23.45, 29.8], eave_m=3.95, ridge_m=6.9),
             dict(kind="gable", ridge="perpendicular", rect_m=[4, 9.78, -1.84, 2.8], eave_m=7.02, ridge_m=9.85),
             dict(kind="hip", rect_m=[3.78, 10, -2.13, 0.38], eave_m=6.9, ridge_m=7.56, overhang_m=0.16)]
    for side, line, hall in (("left", 0, 1.1), ("right", 13.78, 12.65)):
        # A low skirt runs under the timber fan on each end of the cross roof.
        parts.append(dict(kind="hip", ridge="perpendicular", rect_m=[line - 0.63, line + 0.63, -0.07, 7.64],
                          eave_m=7.38, ridge_m=7.94, overhang_m=0.1))
        for sign in (-1, 1):
            for slope in (0.53, 1.14, 2.56):
                for i in range(9):
                    rise = (i + 0.5) * 0.124
                    face(side, line, 3.78 + sign * rise / slope, 0.19, 7.89 + rise, 8.04 + rise, pine, 0.13, 0.16)
        for d in (10.3, 14.55, 18.8, 23.05):
            j.window(side, hall, d, 1.65, 1.04, 4.26, white, glass, transom=0.5)
        j.window(side, hall, 27.82, 1.04, 1.17, 2.65, white, glass, out=0.16)
        for level in (1.07, 4.39):
            face(side, line, 3.78, 7.55, level - 0.88, level, dark, 0.075, 0.1)
            face(side, line, 3.78, 7.65, level, level + 0.09, oak, 0.16, 0.19)
    for level in (1.07, 4.39):
        face("front", 0, 6.89, 13.78, level - 0.88, level, dark, 0.08, 0.12)
        face("front", 0, 6.89, 13.85, level, level + 0.09, oak, 0.16, 0.19)
    for t in (2.92, 10.86):
        parts.append(dict(kind="gable", ridge="perpendicular", rect_m=[t - 0.55, t + 0.55, 0.72, 1.95],
                          eave_m=8.24, ridge_m=8.93, color=iron, overhang_m=0.05))
        face("front", 0.72, t, 0.48, 8.26, 8.51, glass)
    # Three open arches on each tier. Keep daylight between the posts and the window wall.
    for i in range(4):
        block(3.76, 10.02, -2.04 - 0.32 * i, -1.71 - 0.32 * i, -0.65, 0.54 - 0.17 * i, stone)
    block(4, 9.78, -1.8, 0.2, -0.6, 0.55, stone)
    block(4, 9.78, -1.8, 0.15, 3.65, 3.9, dark, oak)
    block(3.94, 9.84, -1.87, 0.14, 6.81, 7.04, dark)
    face("front", 0, 6.89, 1.52, 0.55, 3.02, oak, 0.22, 0.23)
    face("front", 0, 6.89, 0.05, 0.55, 3.02, dark, 0.25)
    j.window("front", 0, 6.89, 1.28, 4.03, 6.25, white, glass)
    for i in range(4):
        face("front", 0, 6.89, 1.5, 5 + i * 0.32, 5.19 + i * 0.32, oak, 0.21, 0.09)
    face("front", 0, 0.81, 0.54, 2.35, 2.64, "#bdb498", 0.1, 0.12)
    for i in range(4):
        t = 4.16 + 1.82 * i
        block(t - 0.12, t + 0.12, -1.74, -1.47, 0.5, 6.91, pine)
        for y in (3.66, 6.84):
            for sign in (-1, 1):
                if not 0 <= i + sign < 4:
                    continue
                for n in range(6):
                    x = t + sign * (0.16 + 0.115 * n)
                    block(x - 0.065, x + 0.065, -1.69, -1.52, y - 0.76 + 0.11 * n, y - 0.43 + 0.11 * n, oak)
    for y in (3.96, 4.79):
        block(4.14, 9.64, -1.71, -1.57, y, y + 0.09, gold)
        for t in (4.16, 9.62):
            block(t - 0.06, t + 0.06, -1.61, 0, y, y + 0.09, oak)
    for i in range(8):
        face("front", -1.61, 6.19 + i * 0.2, 0.05, 4, 4.8, gold)
    # Radiating boards on the balcony and in the projecting gable.
    for sign in (-1, 1):
        for i in range(10):
            for slope in (0.46, 1.0, 2.0):
                rise = (i + 0.5) * 0.075
                face("front", -1.62, 6.89 + sign * (1.04 + rise / slope), 0.15, 4 + rise, 4.09 + rise, gold)
                face("front", -1.84, 6.89 + sign * rise / slope, 0.16, 7.18 + rise, 7.29 + rise, oak)
    return dict(eave_m=7.56, plinth_m=0.42, colors=dict(wall=pine, gable=dark, roof=roof, trim=white, frame=white,
                glass=glass, plinth=stone), cornice=dict(height_m=0.045), blank=["back"],
        front=dict(bays_t_m=[1.99, 3.47, 5.38, 8.4, 10.31, 11.79]),
        storeys=[dict(sill_m=y, height_m=1.65, width_m=1.06) for y in (1.25, 4.64)],
        facades=dict(left=dict(bays_m=[23.7, 26, 28.3]), right=dict(bays_m=[1.48, 3.78, 6.08])),
        annexes=[dict(rect_m=[-1, 15, 7.59, 26.65], height_m=4.76),
                 dict(rect_m=[-1, 15, 26.65, 31], height_m=3.96)],
        roof=dict(overhang_m=0.53, parts=parts), blocks=j.blocks)


E.append(entry(440039663, "Dom Drzewiarza, ul. Tartaczna 19", [23.0308887, 53.8536220], _foresters_hall(),
    "13.8 x 29.8 m. The 7.6 m deep cross wing has a ridge at 11.3 m. A central peak extends forward to d=-2 m. "
    "Behind the shoulders the narrower hall rises to 10 m and drops to about 5 m at the far end.",
    "The heritage point lies in this T-plan. The projecting porch and high cross roof face SSE to Tartaczna, "
    "with the hall running NNW to Klubowa. The neighbouring address polygon has one uninterrupted 46 m ridge. "
    "Dark timber, pale transoms, three-bay two-tier porch with braces and sunburst rails, two small roof lights. "
    "Estimated carpentry, grey roof junctions, symmetric hall slopes, east windows and lower rear extension.",
    [photo(f"Dom Drzewiarza in Augustow 0{i}.JPG", "Witia", "CC BY-SA 4.0", "2014-08-22") for i in range(1, 4)]))
E[-1]["sources"][0] = _LIPOWIEC


def _presidents_villa():
    j = _Joinery()
    boards, grey, roof, wood = "#a3a595", "#706d64", "#895948", "#886748"
    white, glass, stone = "#eee9de", "#44494a", "#827e72"
    # Both gables have low returns in the grid. Only the SE veranda is visible in the winter view.
    j.block(6.63, 13.05, -1.02, 0.06, -0.5, 4.48, boards)
    j.window("front", -1.02, 9.83, 1.22, 1.38, 2.98, white, glass)
    j.block(26.5, 29.8, 2.05, 9.46, -0.5, 0.61, stone, wood)
    for i in range(3):
        j.block(26.61, 29.28, 1.74 - i * 0.31, 2.05 - i * 0.31, -0.45, 0.45 - 0.16 * i, stone)
    for d in (2.24, 4.59, 6.94, 9.29):
        j.block(29.33, 29.52, d - 0.1, d + 0.1, 0.6, 3.64, wood)
    for i in range(25):
        d = 2.28 + i * 0.29
        j.block(29.45, 29.55, d, d + 0.11, 0.62, 1.45, boards)
    j.block(29.39, 29.61, 2.12, 9.44, 1.45, 1.56, wood)
    j.face("right", 26.56, 3.04, 1.08, 0.59, 3.14, "#503728")
    j.window("right", 26.56, 5.38, 1.13, 1.32, 3.08, white, glass)
    for d in (3.55, 7.24):
        j.window("right", 26.56, d, 1.02, 4.82, 6.27, white, glass, transom=None)
    j.face("right", 26.56, 5.27, 0.56, 7.62, 8.03, glass)
    # Continuous low shed dormer on the sunlit slope.
    j.block(12.32, 25.55, 1.16, 3.87, 5.52, 6.66, boards)
    for t in (13.55, 15.26, 16.97, 18.68, 20.39, 22.1, 23.81):
        j.window("front", 1.16, t, 1.12, 5.81, 6.49, white, glass, transom=None)
    return dict(eave_m=4.46, plinth_m=0.82, colors=dict(wall=boards, roof=roof, trim=white, gable=grey,
                glass=glass, plinth=grey, chimney="#af8e6d"), cornice=dict(height_m=0.08),
        front=dict(bays_t_m=[2.6, 5.58, 14.15, 16.68, 19.8, 23.82]),
        storeys=[dict(sill_m=1.38, height_m=1.6, width_m=1.22)],
        facades=dict(back=dict(bays=7), left=dict(bays=2), right=dict(bays_m=[])),
        roof=dict(overhang_m=0.38, parts=[
            dict(kind="gable", ridge_m=9.19),
            dict(kind="gable", ridge="perpendicular", rect_m=[6.63, 13.05, -1.02, 10.77], ridge_m=9.1),
            dict(kind="gable", rect_m=[12.27, 25.65, 1.07, 6.97], eave_m=6.66, ridge_m=7.63, overhang_m=0.14),
            dict(kind="gable", ridge="perpendicular", rect_m=[23.17, 29.95, 1.78, 9.73], eave_m=3.56, ridge_m=4.55)]),
        chimneys=[dict(t_m=t, d_m=d, top_m=h, size_m=[0.78, 0.69])
                  for t, d, h in ((6.35, 2.8, 9.36), (11.98, 6, 10.34), (18.81, 2.56, 9.74), (23, 5.15, 9.56))],
        blocks=j.blocks)


E.append(entry(245272671, "Yacht Klub Polski (Willa Prezydenta), Dąbek 6", [23.0168478, 53.8580659],
    _presidents_villa(),
    "26.6 x 10.5 m, ridge about 9.2 m, crossing at t=10 m, raised SW slope and a 3.4-4.1 m apron at t=29-30 m.",
    "Dąbek 6 and the long intersecting ridges match the villa. The smaller building SE has a single 6 m ridge. "
    "The winter sun on the dormer side, right-hand porch and chimney at t=19 m put the veranda on the SE gable. "
    "Faded grey-green timber, pale frames, rusty sheet roof. From one view only: estimated windows, chimney sizes, "
    "porch supports, dormer and roof joins. Plain NE and NW elevations, smaller rear projections omitted.",
    [photo("Yacht Klub Polski in Augustow winter 01.JPG", "Witia", "CC BY-SA 4.0", "2012-02-11")]))
E[-1]["sources"][0] = _DABEK


def _railway_water_tower():
    j = _Joinery()
    block, face = j.block, j.face
    brick, concrete, render, steel, glass = "#b98d72", "#a49b8d", "#beb6aa", "#3d3a38", "#434950"
    t, d = 2.96, 2.94

    # A wider octagonal tank and a smaller lantern. Short courses along the diagonals
    # preserve the flats for the slit windows, unlike a circular drum.
    def octagon(radius, low, high, color, top):
        half = radius * 0.4142
        block(t - radius, t + radius, d - half, d + half, low, high, color, top)
        for sign in (-1, 1):
            step = (radius - half) / 22
            for i in range(22):
                span = radius - (i + 0.5) * step
                a = d + sign * (half + i * step)
                b = a + sign * step
                block(t - span, t + span, min(a, b), max(a, b), low, high, color, top)

    octagon(3.84, 13.94, 20.48, render, steel)
    octagon(4.09, 20.48, 20.64, concrete, steel)
    octagon(2.28, 20.61, 21.97, render, steel)
    octagon(2.54, 21.97, 22.13, concrete, steel)
    for radius, y0, y1 in ((0.09, 22.1, 22.44), (0.22, 22.44, 22.5)):
        block(t - radius, t + radius, d - radius, d + radius, y0, y1, steel, shape="column")

    # The footbridge crosses the view of the gauge and door on the SSW flat.
    for side, sign, centre, at, shaft in (("front", -1, d, t, 0.03), ("back", 1, d, t, 5.86),
                                          ("left", -1, t, d, 0.06), ("right", 1, t, d, 5.84)):
        for y in (3.61, 7.09, 10.57, 15.62):
            line = centre + sign * 3.84 if y > 14 else shaft
            face(side, line, at, 0.69, y, y + 3.02, steel, 0.14, 0.26)
            for i in range(6):
                tint = "#ac9d74" if y > 14 and i in (0, 3) else glass
                face(side, line, at, 0.55, y + i * 0.49 + 0.07, y + i * 0.49 + 0.49, tint, 0.16)
        j.window(side, centre + sign * 2.28, at, 0.65, 20.92, 21.49, steel, glass, transom=None)
        for s in (-1, 1):
            face(side, shaft, at + s * 1.16, 0.31, -0.5, 13.79, concrete, 0.16, 0.35)
            face(side, shaft, at + s * 1.3, 0.31, 13.56, 13.99, concrete, 0.93, 1.08)
    for st in (-1, 1):
        for sd in (-1, 1):
            for r, width, lo, hi in ((3.84, 0.7, 15.62, 18.64), (2.28, 0.84, 20.85, 21.57)):
                for i in range(6):
                    offset = (i - 2.5) * width / 6
                    x, z = t + st * (r + offset) * 0.7071, d + sd * (r - offset) * 0.7071
                    block(x - 0.104, x + 0.104, z - 0.104, z + 0.104, lo, hi, steel)
                    if r > 3 and 0 < i < 5:
                        for k in range(6):
                            y = lo + 0.49 * k
                            x0, z0 = x + st * 0.069, z + sd * 0.069
                            block(x0 - 0.08, x0 + 0.08, z0 - 0.08, z0 + 0.08, y + 0.07, y + 0.49,
                                  "#9c906d" if k == 4 else glass)
    face("back", 5.86, 2.88, 1.43, -0.1, 2.95, concrete, 0.17, 0.28)
    face("back", 5.86, 2.88, 1.12, -0.05, 2.42, "#56332c", 0.21)
    face("back", 5.86, 2.88, 1.12, 2.47, 2.92, steel, 0.21)
    face("back", 6.78, 3.87, 0.23, 14.06, 19.6, steel, 0.21, 0.24)
    face("back", 6.78, 3.87, 0.07, 14.06, 19.6, "#985739", 0.24)
    for y in (14.69, 16.91, 19.13):
        face("back", 6.78, 2.2, 0.26, y, y + 0.06, steel, 0.13, 0.16)
    return dict(frame_turn_deg=45, eave_m=13.95, plinth_m=0.46, cornice=dict(height_m=0.44),
                colors=dict(wall=brick, roof=steel, trim=concrete, plinth=concrete),
                string_courses_m=[3.33, 6.81, 10.29], roof=dict(parts=[dict(kind="flat")]), blocks=j.blocks)


E.append(entry(289951617, "Kolejowa wieża ciśnień, ul. Turystyczna 14", [23.0254763, 53.8534821],
    _railway_water_tower(),
    "Octagonal shaft about 5.8 m across flats, upper returns beyond the walls to about 8 m across, "
    "outer ledge about 20.5 m, centre 22.2 m.",
    "The bridge steps pass SE of the shaft. Across the tracks the gauge is above the door on the bridge side, "
    "assigned to the SSW flat opposite Turystyczna. Brick panels between concrete ribs, alternating glazed bays, "
    "overhanging rendered tank, six-pane lights and smaller lantern. Estimated floor divisions, gauge bearing, "
    "unseen openings and roof vent. Diagonal flats stepped, diagonal windows simplified.",
    [photo(title, "Aw58", "CC BY-SA 4.0", "2014-09-07") for title in (
        "Augustów, wieża ciśnień przy stacji kolejowej.jpg", "Kolejowa wieża ciśnień w Augustowie - 07.09.2014.jpg",
        "Wieża ciśnień przy stacji kolejowej w Augustowie.jpg")] +
    [photo(f"WK15 Augustów ({i}) Lichen99.jpg", "Lichen99", WITIA, "2015-08-18") for i in (10, 6)]))
E[-1]["sources"][0] = _LIPOWIEC


def _augustow_station():
    from math import sqrt

    j = _Joinery()
    block, face = j.block, j.face
    brick, buff, trim, roof = "#c48d60", "#dfb783", "#d9a36b", "#727778"
    stone, wood, glass, light = "#80756a", "#542e29", "#39434a", "#e7dfc7"

    # The long sides are broken at every brick pier, even through the doorways.
    # Work in absolute d, with separate masonry reveals and fanlights across those seams.
    def window(side, line, at):
        j.window(side, line, at, 1.03, 1.16, 3.64, light, glass, transom=0.78)
        face(side, line, at, 1.28, 1.04, 1.15, wood, 0.19, 0.21)
        for k in range(-3, 4):
            y = 3.71 - 0.017 * k * k
            face(side, line, at + 0.2 * k, 0.204, y, y + 0.32, buff, 0.17, 0.19)
        face(side, line, at, 0.14, 3.87, 4.18, trim, 0.19)

    def portal(side, line, at, steps=False, high=False):
        face(side, line, at, 1.45, 0.32, 3.27, wood, 0.14, 0.24)
        face(side, line, at, 0.045, 0.32, 3.27, "#302422", 0.17)
        for k in range(-9, 10):
            x = k * 0.11
            y = 3.25 + sqrt(1.05 ** 2 - x ** 2)
            face(side, line, at + x, 0.115, 3.24, y, buff, 0.14, 0.19)
            if abs(x) < 0.72:
                face(side, line, at + x, 0.115, 3.25, 3.25 + sqrt(0.72 ** 2 - x ** 2), glass, 0.18)
        if steps:
            for i in range(5):
                block(11.76, 12.35 + i * 0.33, at - 2.12 - 0.13 * i, at + 2.12 + 0.13 * i,
                      -0.75, 0.42 - 0.16 * i, stone)
        if high:
            face(side, line, at, 3.28, 4.96, 5.51, brick, 0.106, 0.31)
            for s in (-1, 1):
                for i in range(3):
                    face(side, line, at + s * (0.68 + i * 0.34), 0.14, 4.97 - i * 0.15,
                         5.56 - i * 0.15, trim, 0.16, 0.24)
            for k in range(5):
                face(side, line, at, 3.23 - 0.49 * k, 5.5 + 0.21 * k, 5.72 + 0.21 * k, brick, 0.12, 1.05)
            face(side, line, at, 1.04, 6.52, 6.64, roof, 0.18, 1.21)
            for s in (-1, 1):
                face(side, line, at + s * 0.73, 0.17, 4.91, 5.98, trim, 0.19, 0.23)

    # Street: two plus four windows either side of the three-bay entrance.
    for d in (1.96, 3.71, 6.33, 8.19, 10.05, 11.91, 14.65, 19.24, 21.95, 23.97, 25.99, 28.01, 31.18, 32.87):
        window("right", 11.69 if 13 < d < 21 else 11.28, d)
    portal("right", 11.86, 16.95, steps=True, high=True)
    # Platform 1: the two wide outer doors are centred on the paired projections.
    for d in (2.49, 5.03, 7.57, 14.81, 19.95, 26.95, 31.99):
        window("left", 0.28, d)
    for d in (11.46, 17.36, 23.22):
        portal("left", 0.13, d, high=d == 17.36)
    face("left", 0.28, 29.46, 1.07, 0.29, 3.76, wood, 0.12, 0.17)
    face("left", 0.28, 29.46, 1.36, 3.72, 4.06, buff, 0.15, 0.18)
    face("left", 0.28, 3.76, 0.57, 2.18, 2.96, "#846440", 0.12, 0.14)
    for side, line, recess in (("front", 0.04, 0.22), ("back", 34.6, 34.45)):
        portal(side, line, 5.77, high=True)
        for t in (2.64, 8.99):
            window(side, recess, t)
    for side, line, at, y in (("left", 0.13, 17.36, 4.47), ("right", 11.86, 16.95, 3.34)):
        face(side, line, at, 1.65, y, y + 0.38, wood, 0.23, 0.24)
        face(side, line, at, 1.54, y + 0.04, y + 0.34, light, 0.25)
        # AUGUSTÓW reads in opposite d directions on the two enamel signs.
        direction = 1 if side == "right" else -1
        for i, row in enumerate(("010 101 011 101 011 111 010 10001", "101 101 100 101 100 010 101 10001",
                                 "111 101 101 101 010 010 101 10101", "101 101 101 101 001 010 101 10101",
                                 "101 111 011 111 110 010 010 01010")):
            for k, pixel in enumerate(row):
                if pixel == "1":
                    face(side, line, at + direction * (k - 16) * 0.043, 0.042, y + 0.247 - i * 0.044,
                         y + 0.291 - i * 0.044, "#302422", 0.27, 0.025)
        face(side, line, at + direction * 0.45, 0.05, y + 0.3, y + 0.337, "#302422", 0.27, 0.025)
    # Banded piers, projecting brick caps, and the two shallow platform parapets.
    for side, line, piers in (("left", 0, (0.53, 9.69, 13.26, 21.44, 25.03, 34.19)),
                              ("right", 11.46, (0.55, 5.04, 13.56, 20.31, 29.83, 34.16))):
        for d in piers:
            edge = 11.85 if side == "right" and 13 < d < 21 else line
            for i in range(11):
                face(side, edge, d, 0.85, 0.53 + 0.39 * i, 0.85 + 0.39 * i, trim, 0.087, 0.23)
            face(side, edge, d, 0.94, 4.82, 5.48, trim, 0.15, 0.34)
    for d in (11.46, 23.22):
        block(-0.15, 1.55, d - 2.2, d + 2.2, 5.44, 5.96, brick, roof)
    for d in (2.84, 31.99):
        block(10.47, 11.87, d - 0.6, d + 0.6, 4.7, 6.23, brick, roof)
        block(10.4, 11.94, d - 0.66, d + 0.66, 6.23, 6.32, trim, roof)
        face("right", 11.87, d, 0.51, 4.44, 5.05, trim, 0.05, 0.71)
    # Small round-headed vents on the four hip slopes.
    for side, line, at in (("left", 1.63, 8.25), ("left", 1.63, 26.29), ("right", 9.94, 8.25),
                           ("right", 9.94, 26.29), ("front", 1.55, 5.78), ("back", 33.05, 5.78)):
        for i in range(-6, 7):
            top = 5.92 + sqrt(0.68 ** 2 - (0.105 * i) ** 2)
            face(side, line, at + i * 0.105, 0.108, 5.79, top, roof, 0.12, 1.85)
            if abs(i) < 6:
                face(side, line, at + i * 0.105, 0.108, 5.89, top - 0.1, "#342e2c", 0.14)
    return dict(eave_m=5.52, plinth_m=0.53, colors=dict(wall=brick, roof=roof, trim=trim, plinth=stone, chimney="#964c36"),
        cornice=dict(height_m=0.21, dentils=True), string_courses_m=[4.81],
        roof=dict(overhang_m=0.23, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=7.65)]),
        chimneys=[dict(t_m=t, d_m=d, top_m=h, size_m=[0.7, 0.66]) for t, d, h in (
            (4.01, 3.82, 8.03), (6.2, 5.51, 9.52), (3, 13.5, 8.28), (4.02, 21.2, 8.23),
            (9.74, 21.04, 8.32), (7.02, 24.03, 8.5), (4.19, 28.83, 8.6), (7, 30.2, 8.38))], blocks=j.blocks)


E.append(entry(70993213, "Dworzec kolejowy Augustów, ul. Kolejowa 13", [23.0256424, 53.8524281], _augustow_station(),
    "11.9 x 34.6 m envelope, eaves near 5.5 m, ridge 7.6 m, stacks mostly around 8-9 m. "
    "Two shallow projections at d=11.5 and 23.2 m on the rail side, one central projection opposite.",
    "The NW end points to Kolejowa. The NE wall abuts platform 1 and the footway at d=17.4 m. The SW wall faces "
    "the forecourt and has steps and fourteen windows. Buff brick arches, banded piers, dentils, pediments, "
    "bronze memorial and zinc-coloured hip with rounded vents. Based on the open 2011/2016 elevations. Estimated "
    "brick relief, steps, chimneys, name boards and vents. Memorial text, exhibition panels and grilles omitted.",
    [photo("Augustow station.jpg", "Petr Štefek", "CC BY-SA 3.0 cz", "2023-07-04"),
     *[photo(f"Augustów station building 0{i}.jpg", "Witia", WITIA, "2011-04-27") for i in range(1, 6)],
     photo("Dworzec kolejowy w Augustowie.jpg", "Rafał C.", "CC BY-SA 3.0", "2016-06-25")]))
E[-1]["sources"][0] = _LIPOWIEC


def _hetman():
    j = _Joinery()
    block, face = j.block, j.face
    brick, stone, tile, roof = "#bba689", "#796962", "#9d6149", "#564a42"
    trim, wood, glass, rail = "#e0d1ad", "#4c352a", "#465054", "#3b3532"

    def room(side, line, d, y0, y1, width=1.19):
        face(side, line, d, width + 0.39, y0 - 0.19, y1 + 0.19, trim, 0.065, 0.14)
        j.window(side, line, d, width, y0, y1, wood, glass, transom=None)

    # The Sportowa anchor selects the SSE end. The grid has open ground under much of
    # the mapped east strip, interrupted by the canopy at d=26-36. The slope exposes
    # the basement at the south end, below the dining-room terrace.
    block(-0.02, 13.74, 0, 2.4, -3.1, 0.72, stone)
    block(-0.01, 10.36, 2.39, 12.5, -3, 0.69, stone)
    block(10.36, 13.75, 2.39, 14.2, -3, 0.7, stone)
    block(5.9, 19, 73.96, 80.26, -2.7, 0.11, stone)
    block(10.36, 19, 69.92, 73.96, -2.7, 0.11, stone)
    for t in (3.4, 6.72):
        for y in (1.51, 5.02):
            j.window("front", 2.35, t, 1.18, y, y + 1.56, wood, glass)
    for d in (4.11, 7.59, 11.07, 14.55, 18.03, 21.51, 24.99):
        for side, line in (("left", 0), ("right", 10.36)):
            j.window(side, line, d, 2.15, 1.31, 3.32, wood, glass, panes=3, transom=0.68)
            face(side, line, d, 2.34, 2.04, 2.11, wood, 0.15)
            room(side, line, d, 5.07, 6.51)
    # Dining terrace on masonry piers. The upper gallery starts beyond the glazed garden exit.
    block(-2.51, 0.05, 2.53, 24.28, 0.53, 0.83, stone, trim)
    for i in range(8):
        d = 2.73 + 3.04 * i
        block(-2.5, -2.14, d - 0.18, d + 0.18, -2.93, 1.91, stone)
    for y in (1.05, 1.79):
        block(-2.41, -2.31, 2.61, 24.17, y, y + 0.07, rail)
    for y in (0.78, 4.23):
        j.window("left", 0, 31.32, 4.31, y, y + 2.49, wood, glass, panes=6, transom=None)
    for y in (4.06, 6.99):
        block(-2.5, 0.1, 28.63, 34, y, y + 0.17, trim, roof)
    block(-1.85, 0.09, 37.44, 73.96, 4.04, 4.24, wood)
    for start, end, line in ((37.44, 73.96, -1.78), (28.72, 33.91, -2.44)):
        for y in (4.42, 4.81, 5.2):
            block(line, line + 0.09, start, end, y, y + 0.075, trim if start > 35 else rail)
        for i in range(round((end - start) / 2.6) + 1):
            d = start + i * (end - start) / round((end - start) / 2.6)
            block(line, line + 0.13, d - 0.07, d + 0.07, 4.17, 8.67 if i % 2 == 0 and start > 35 else 5.27, trim)
            block(line, 0.1, d - 0.09, d + 0.09, 3.81, 4.09, wood)
    for i in range(14):
        d = 38.79 + 2.6 * i
        room("left", 0, d, 1.65, 3.24)
        room("left", 0, d, 4.28, 6.48)
        face("left", 0, d, 1.24, 4.27, 4.93, wood, 0.16, 0.11)
        if d < 70:
            room("right", 10.36, d, 0.86, 3.01, 1.12)
            room("right", 10.36, d, 5.01, 6.46, 1.16)
    for i in range(26):
        for side, line in (("left", 0), ("right", 10.36)):
            d = 4.75 + 2.69 * i
            if not 26 < d < 37 and (side == "left" or d < 70):
                face(side, line, d, 0.55, 7.54, 8.19, trim, 0.08, 0.12)
                face(side, line, d, 0.39, 7.63, 8.1, wood, 0.1)

    # Fieldstone entrance bay, architect's tablet and a shallow vaulted canopy on four posts.
    block(10.3, 13.74, 26.48, 36.2, -0.5, 7.37, "#ac9b86", roof)
    # Stagger the joints in the red and grey stone facing under the canopy.
    stones = (stone, "#827168", "#76665f", "#927466", "#837a72", "#8e7369", "#6e6561")
    for row in range(17):
        y = 1 + row * 0.375
        d = 26.48
        for i in range(24):
            end = min(36.2, d + (0.46, 0.69, 0.55, 0.48, 0.61)[(i + 2 * row) % 5])
            if end - d > 0.05 and (d < 30.46 or end > 32.22 or row in (7, 8, 15, 16)):
                face("right", 13.74, (d + end) / 2, end - d - 0.027, y, y + 0.35,
                     stones[(i * 3 + row * row + row) % len(stones)], 0.022)
            if end == 36.2:
                break
            d = end
    block(10.3, 16.19, 25.76, 36.92, -0.82, 0.99, tile)
    for i in range(7):
        block(16.19 + i * 0.33, 16.52 + i * 0.33, 27.5, 35.17, -0.74, 0.86 - 0.15 * i, tile)
    for i in range(32):
        d = 26.06 + (i + 0.5) * 0.33
        y = 7.93 - 0.024 * (d - 31.34) ** 2
        block(10.21, 16.47, d - 0.165, d + 0.165, y - 0.19, y, roof)
    for d in (26.8, 29.83, 32.86, 35.89):
        block(15.7, 15.97, d - 0.135, d + 0.135, 0.98, 7.86 - 0.024 * (d - 31.34) ** 2, trim, shape="column")
    for y in (1.02, 4.37):
        face("right", 13.74, 31.34, 1.74, y, y + 2.23, wood)
        face("right", 13.74, 31.34, 0.05, y, y + 2.23, rail, 0.08)
        for side, line in (("front", 26.48), ("back", 36.2)):
            j.window(side, line, 12.02, 1.86, y + 0.42, y + 1.98, wood, glass)
    face("right", 13.74, 35.41, 0.77, 2.21, 2.77, rail)
    face("right", 13.74, 31.34, 1.26, 3.36, 3.98, trim, 0.07)
    face("right", 13.74, 31.34, 0.49, 3.65, 3.96, "#8d4036", 0.1)
    j.window("right", 13.74, 31.34, 1.42, 4.97, 6.48, wood, glass)
    block(13.71, 15.15, 28.89, 33.79, 4.19, 4.36, trim)
    for i in range(15):
        d = 28.98 + i * 0.337
        block(15.04, 15.09, d, d + 0.04, 4.31, 5.28, rail)
    block(15.03, 15.11, 28.94, 33.79, 5.25, 5.31, rail)
    for t in (7.55, 10.45, 13.35, 16.25):
        for y in (0.85, 4.42):
            j.window("back", 80.22, t, 1.25, y, y + 1.51, wood, glass)
    for d in (72.33, 75.1, 77.87):
        for y in (0.85, 4.42):
            j.window("right", 18.94, d, 1.22, y, y + 1.51, wood, glass)
    return dict(eave_m=8.61, colors=dict(wall=brick, plinth=stone, trim=wood, roof=roof, chimney=brick),
        plinth_m=0.69, cornice=dict(height_m=0.14),
        annexes=[dict(rect_m=[-1, 20, -1, 2.35], height_m=0.68, color=stone, top=stone),
                 dict(rect_m=[10.36, 20, 2.35, 26.48], height_m=0.69, color=stone, top=stone),
                 dict(rect_m=[10.36, 20, 26.48, 69.92], height_m=-1.24, color=stone),
                 dict(rect_m=[10.36, 20, 69.92, 74], height_m=6.9),
                 dict(rect_m=[-1, 20, 74, 81], height_m=6.9)],
        roof=dict(overhang_m=0.46, parts=[
            dict(kind="gable", ridge="perpendicular", rect_m=[-2.03, 10.36, 2.34, 74.03], ridge_m=9.99),
            dict(kind="hip", rect_m=[5.88, 18.95, 69.85, 80.23], eave_m=6.9, ridge_m=8.16)]),
        chimneys=[dict(t_m=t, d_m=d, top_m=h, size_m=[w, 0.82]) for t, d, h, w in (
            (5.8, 11.5, 11.23, 1.21), (6.8, 26.5, 13.86, 1.7), (1.26, 36, 12.57, 1.21), (6.8, 35, 10.53, 1))],
        blocks=j.blocks)


E.append(entry(245170407, "Dom Turysty (Zajazd Hetman), ul. Sportowa 1", [23.0000810, 53.8617779], _hetman(),
    "19 x 80.4 m envelope on sloping ground. Ridge near t=4.5 m, about 10 m above centre ground, "
    "eaves about 8.6 m. Lower NNW return, 7.4-7.9 m canopy at d=26-36 m and 13.9 m stack beside it.",
    "The canopy and parking on the ENE side locate the fieldstone portico, four pale columns, terrace, plaque "
    "and balcony. The lawn descends WSW to Necko below the timber gallery, glazed exit and dining terrace. "
    "Estimated bay counts, railings, entrance curve, stonework, retaining walls, short ends and service wing. The measured "
    "roof stops short of the mapped east edge. The detached gazebo and separate hillside stairs are omitted.",
    [*[photo(f"Dom Turysty in Augustow 0{i}.jpg", "Witia", "CC BY 3.0", "2011-04-27") for i in range(1, 7)],
     *[photo(f"Dom Turysty in Augustow 0{i}.jpg", "Witia", WITIA, "2011-04-27") for i in range(7, 10)],
     photo("Dom Turysty in Augustow 10.JPG", "Witia", "CC BY-SA 3.0", "2012-02-11")]))
E[-1]["sources"][0] = _ne_sheet("N-34-82-B-d-4-2", 1696250)


def _officers_club():
    from math import cos, pi, sin, sqrt

    j = _Joinery()
    block, face = j.block, j.face
    yellow, buff, white, glass = "#eceae3", "#b5aea3", "#f4f1e7", "#434a4b"          # painted off-white with grey surrounds since the yellow of 2011
    stone, slate, roof, copper, steel = "#98918a", "#696662", "#665c56", "#7a4a40", "#403934"

    def drum(t, d, r, low, high, color):
        block(t - r, t + r, d - r, d + r, low, high, color, shape="column")

    def coping(t0, t1, d0, d1, height):
        block(t0 - 0.12, t1 + 0.12, d0 - 0.12, d1 + 0.12, height - 0.13, height + 0.01, copper, roof)

    def light(side, line, at, width, sill, height=1.57, transom=0.68):
        face(side, line, at, width + 0.5, sill - 0.24, sill + height + 0.25, buff, 0.1, 0.32)
        j.window(side, line, at, width, sill, sill + height, white, glass,
                 panes=2 if width > 0.9 else 1, transom=transom, out=0.14)

    # Garage end, facing the harbour. The ground falls nearly three metres below
    # centre datum here, exposing the grey basement and its glazed side extension.
    block(44.01, 59.17, 2.34, 12.4, -4, 0.86, stone)
    block(49.58, 58.8, 12.4, 29.26, -3.4, 0.86, stone)
    for d in (15.27, 21.23, 26.77):
        j.window("left", 49.58, d, 1.24, -1.02, 0.18, white, glass, transom=None)
    block(40.98, 44.06, 3.2, 15.15, -3.5, 0.83, yellow, roof)
    coping(40.98, 44.06, 3.2, 15.15, 0.94)
    for d in (4.39, 5.84, 7.29, 8.74, 10.19, 12.38, 13.83):
        j.window("left", 40.98, d, 1.17, -1.72, 0.32, white, glass, transom=0.73)
    face("front", 3.2, 42.54, 2.83, -2.54, -0.24, steel)
    j.window("front", 3.2, 42.54, 2.5, -0.17, 0.48, white, glass, panes=4, transom=None)
    face("front", 2.34, 46.74, 3.34, -2.76, 0.19, white)
    for i in range(12):
        face("front", 2.34, 46.74, 3.3, -2.52 + 0.215 * i, -2.49 + 0.215 * i, stone, 0.07)
    j.window("front", 2.34, 51.13, 3.11, -2.38, 0.18, white, glass, panes=3, transom=0.78)
    j.window("front", 2.34, 54.07, 0.66, -0.58, 0.12, white, glass, panes=1, transom=None)
    for y in (1.69, 5.22, 8.82):
        light("front", 2.61, 46.74, 1.63, 4.67 if y == 5.22 else y, 2.12 if y == 5.22 else 1.57)
        light("front", 2.47, 51.28, 1.54, y)
        light("front", 2.39, 54.05, 0.79, 2.53 if y < 2 else y, 0.73 if y < 2 else 1.57)
        light("left", 44.07, 5.21, 1.49, y)
        for d in (14.2, 16.68, 20.25, 22.65, 26.48, 28.41):
            light("left", 49.64, d, 1.44, y, transom=0.3)
        for d in (5.92, 9.36, 12.8, 16.24, 19.68, 23.12, 26.56):
            if y > 5 or d > 22:
                light("right", 59.28 - d * 0.023, d, 1.42, y)
    for y in (1.03, 12.1):
        coping(44.04, 59.08, 2.39, 12.32, y)
        coping(49.62, 58.74, 12.22, 29.4, y)
    # The balcony turns the corner above the garage.
    block(42.85, 48.27, 1.17, 2.76, 4.01, 4.73, buff)
    block(42.85, 44.11, 2.75, 6.66, 4.01, 4.73, buff)
    for y in (4.86, 5.08):
        block(42.94, 48.17, 1.22, 1.29, y, y + 0.05, steel)
        block(42.94, 43.01, 1.22, 6.57, y, y + 0.05, steel)
    for t, d in ((42.97, 1.25), (45.55, 1.25), (48.14, 1.25), (42.97, 3.86), (42.97, 6.54)):
        drum(t, d, 0.04, 4.72, 5.11, steel)

    # Low southern range with tall glazing and a separate strip of high lights.
    block(59.15, 79.57, 3.18, 22, -4.1, -2.22, stone)
    block(59.15, 79.51, 3.19, 21.9, -2.22, -1.42, yellow)
    coping(59.15, 79.42, 3.32, 21.84, 4.84)
    for i in range(6):
        t = 61.14 + 3.03 * i
        line = 3.21 + (t - 59.1) * 0.02
        j.window("front", 3.19, t, 2.43, -2.11, 0.24, white, glass, panes=3, transom=0.8)
        for shift in (-0.71, 0.71):
            j.window("front", line, t + shift, 1.23, 2.31, 3.27, white, glass, panes=1, transom=None)
        j.window("back", line + 18.37, t, 2.49, 0.64, 3.32, white, glass, panes=3)
    for d in (5.41, 8.96, 12.51, 16.06, 19.61):
        j.window("right", 79.6 - d * 0.02, d, 2.52, -0.27, 2.89, white, glass, panes=3)

    # The north end has a third floor above the lower oblique bedroom wing.
    for y in (3.19, 6.93, 10.67):
        for t, d in ((4.86, 46.82), (12.65, 49.88), (15.19, 50.48)):
            light("front", d - 0.11, t, 1.29, y, transom=0.3)
        for d in (48.73, 51.77, 54.81, 57.85):
            light("left", 2.5 - (d - 46.4) * 0.2, d, 1.35, y)
        for t in (1.86, 6.13, 9.82, 13.51):
            light("back", 59.7 + 0.21 * t + (1.85 if t > 5 else 0), t, 1.43, y)
    light("front", 46.71, 4.86, 1.26, 0.01, 1.35)

    # The two round stairs have different window stacks. Only the northern one
    # has the band of short lights above the main roof.
    for t, d, base, top, windows in ((57.03, 2.06, -2.62, 14.19, [(0.64, 2.12), (3.41, 6.39), (6.86, 9.83), (10.3, 11.99)]),
                                     (9.17, 47.15, 0.5, 15.64, [(3.94, 7.38), (7.77, 9.48), (11.01, 12.62)])):
        drum(t, d, 2.2, base - 0.51, top, yellow)
        drum(t, d, 2.29, top - 0.1, top + 0.02, copper)
        line = d - 2.2
        face("front", line, t, 1.62, base, windows[-1][1] + 0.39, buff, 0.07, 0.36)
        face("front", line, t, 1.11, base, base + 2.07, white, 0.12)
        for sign in (-1, 1):
            face("front", line, t + sign * 0.23, 0.085, base + 0.85, base + 1.89, glass, 0.15)
        block(t - 0.94, t + 0.94, line - 0.8, line + 0.17, base + 2.39, base + 2.48, copper)
        for low, high in windows:
            j.window("front", line, t, 1.03, low, high, white, glass, transom=0.5 if high - low > 2 else None, out=0.11)
    drum(9.17, 47.15, 2.24, 14.04, 14.58, glass)
    for i in range(7):
        a = i * pi / 6
        drum(9.17 + 2.17 * cos(a), 47.15 - 2.17 * sin(a), 0.14, 14, 14.61, yellow)

    # The footway ends inside the elbow at the curved stone vestibule. Its steps
    # and canopy project further into the court than the mapped walls.
    drum(49.66, 34.49, 4.12, -0.75, 7.7, buff)
    drum(49.66, 34.49, 4.21, 7.7, 7.86, copper)
    for i in range(10):
        radius = 4.93 + i * 0.31
        drum(49.66, 34.49, radius, -1.82, 1.94 - i * 0.17, stone)
    face("left", 45.54, 34.49, 1.76, 1.93, 5.34, white, 0.14, 0.26)
    face("left", 45.54, 34.49, 0.04, 1.94, 4.34, slate, 0.17)
    for i in range(4):
        face("left", 45.54, 34.49, 1.56, 4.42 + i * 0.22, 4.59 + i * 0.22, glass, 0.18)
    for sign in (-1, 1):
        face("left", 45.54, 34.49 + sign * 0.36, 0.19, 2.88, 4.13, glass, 0.18)
        face("left", 45.54, 34.49 + sign * 1.29, 0.18, 4.4, 4.85, steel, 0.22, 0.59)
        for i in range(6):
            offset = 1.81 + i * 0.22
            t = 49.66 - sqrt(4.12 ** 2 - offset ** 2)
            d = 34.49 + sign * offset
            face("left", t, d, 0.23, 3.13, 5.11, white, 0.12, 0.4)
            for y0, y1 in ((3.22, 3.64), (3.72, 5.02)):
                face("left", t, d, 0.206, y0, y1, glass, 0.15)
    block(43.93, 46, 32.57, 36.41, 5.61, 5.75, copper)
    # Small spread-wing insignia over the canopy. Omit the inscription at this scale.
    for sign in (-1, 1):
        for i in range(4):
            face("left", 45.54, 34.49 + sign * (0.06 + i * 0.12), 0.13,
                 6.93 + i * 0.057, 7.07 + i * 0.057, steel, 0.065, 0.19)
    face("left", 45.54, 34.49, 0.17, 6.79, 7.21, steel, 0.08, 0.1)
    # Upper returns, broad stack, square stair tower, recessed cabin and flying roof.
    for t0, t1, d0, d1, height in ((50.1, 59.45, 29.24, 46.08, 12.11), (45.38, 58.2, 39.05, 49.28, 12.08),
                                   (57.36, 64.07, 38.83, 46.44, 12.06), (50.63, 58.86, 22.88, 30.23, 14.49),
                                   (53.95, 59.86, 30.19, 40.12, 14.46),
                                   (47.74, 56.53, 38.71, 42.39, 14.39), (52.19, 56.83, 22.81, 23.88, 19.21)):
        block(t0, t1, d0, d1, 10.49, height, yellow, roof)
        coping(t0, t1, d0, d1, height)
    for side, line in (("left", 50.63), ("right", 58.86)):
        j.window(side, line, 26.49, 2.18, 13.01, 13.52, white, glass, panes=3, transom=None)
    block(51.34, 57.87, 30.03, 36.08, 10.53, 19.59, yellow)
    face("left", 51.34, 33.36, 1.89, 11.96, 19.21, buff)
    for y in (12.07, 14.51, 16.95):
        j.window("left", 51.34, 33.36, 1.32, y, y + 2.01, white, glass, transom=0.52)
    block(52.36, 56.96, 30.91, 35.26, 19.56, 22.02, buff)
    for side, line, at in (("front", 30.91, 53.42), ("left", 52.36, 34.38),
                           ("back", 35.26, 55.8), ("right", 56.96, 32.21)):
        face(side, line, at, 0.95, 19.65, 21.84, glass)
    for y in (19.57, 22.01):
        block(50.42, 58.79, 29.15, 36.96, y - 0.09, y + 0.06, buff, roof)
        coping(50.41, 58.8, 29.14, 36.97, y + 0.16)
    for y in (19.92, 20.25, 20.58):
        for d in (29.21, 36.85):
            block(50.52, 58.69, d, d + 0.05, y, y + 0.045, steel)
        for t in (50.52, 58.64):
            block(t, t + 0.05, 29.22, 36.86, y, y + 0.045, steel)
    for i in range(5):
        for d in (29.24, 36.87):
            drum(50.55 + i * 2.03, d, 0.045, 19.67, 20.61, steel)
        if 0 < i < 4:
            for t in (50.55, 58.66):
                drum(t, 29.24 + i * 1.91, 0.045, 19.67, 20.61, steel)
    drum(54.65, 33.1, 0.07, 22.03, 24.36, steel)

    # Lake side. Two glazed levels in the bow, a low terrace rail above and
    # a glazed pavilion set back from the projecting south end.
    drum(61.72, 47.64, 4.11, 0.54, 10.76, buff)
    drum(61.72, 47.64, 4.14, 7.94, 10.81, yellow)
    for y0, y1 in ((3.03, 5.11), (6.26, 7.57)):
        drum(61.72, 47.64, 4.14, y0 - 0.09, y1 + 0.09, white)
        drum(61.72, 47.64, 4.19, y0, y1, glass)
    drum(61.72, 47.64, 4.21, 4.65, 4.73, white)
    for i in range(33):
        a = i * pi / 32
        t, d = 61.72 + 3.99 * cos(a), 47.64 + 3.99 * sin(a)
        block(t - 0.205, t + 0.205, d - 0.205, d + 0.205, 11.14, 11.21, steel)
        if i % 4 == 0:
            drum(t, d, 0.049, 10.8, 11.18, steel)
        if i % 2 == 0:
            t, d = 61.72 + 4.15 * cos(a), 47.64 + 4.15 * sin(a)
            for y0, y1 in ((3.01, 5.12), (6.25, 7.58)):
                drum(t, d, 0.19 if i % 8 == 4 else 0.079, y0, y1, buff if i % 8 == 4 else white)
    block(59.46, 67.32, 28.18, 37.41, 0.25, 8.19, yellow, roof)
    for d in (29.96, 32.8, 35.64):
        j.window("right", 67.32, d, 2.48, 3.21, 7.58, white, glass, panes=3, transom=0.78)

    # Keep the oblique bedroom wing on the native polygon, including the angled
    # window reveals. On the courtyard side it has two tiers up to the elbow.
    bays = [18.19, 20.14, 21.95, 26.11, 28.55, 31.72, 34.16, 37.33, 39.77, 41.79, 43.82, 46.03, 48.51, 50.78]
    return dict(frame_turn_deg=43.5, eave_m=10.61, plinth_m=1.02, bay_m=3.12,
        colors=dict(wall=yellow, trim=buff, roof=roof, frame=white, glass=glass, plinth=stone),
        cornice=dict(height_m=0.16), front=dict(bays_t_m=bays),
        storeys=[dict(sill_m=2.57, height_m=1.53, width_m=1.41, surround=True, bays_t_m=bays[-4:]),
                 dict(sill_m=5.28, height_m=1.53, width_m=1.41, surround=True),
                 dict(sill_m=8.32, height_m=1.53, width_m=1.41, surround=True)],
        annexes=[dict(rect_m=[-1, 16.58, 44, 66], height_m=13.89),
                 dict(rect_m=[40, 59.15, -1, 29.27], height_m=12.1),
                 dict(rect_m=[59.15, 81, -1, 23], height_m=4.84)],
        roof=dict(parts=[dict(kind="flat")]), blocks=j.blocks)


E.append(entry(303728338, "Oficerski Yacht Club", [23.0052151, 53.8610687], _officers_club(),
    "79.5 x 64.7 m in the garage frame. Relative to centre ground the W roof is at 12.1 m, low S range 4.8 m, "
    "N end 13.9 m, oblique wing 10.6 m. The stair drums rise to 14.2 and 15.6 m. Entrance at t=46 m, d=34 m "
    "under a 7.8 m roof, lookout at t=55 m, d=33 m with roof at 22 m, mast near 24 m.",
    "The W service drive, falling ground and round stair identify the garage and shop below the corner balcony. "
    "The path from the north turning circle ends at the curved stone entrance below the railed lookout. Pier steps "
    "lie beyond the opposite glazed bow. Off-white render with grey window surrounds and dark red copings follow a photograph of August 2025 on Google Maps; in 2011 the walls were still yellow. Estimated glazing, "
    "rails, entrance curve, steps, rooftop setbacks and south pavilion. Lettering, gate, lodge and boathouse omitted. "
    "The undated harbour view shows an earlier garage arrangement.",
    [photo("7660 October 2021 in Augustów.jpg", "Rakoon", "CC0", "2021-10-30"),
     photo("Augustów - Oficerski Yacht-Club (67507351).jpg", "Rotsztejn Judel", "Public domain", ""),
     photo("Harbor near Officer Yacht Club in Augustow 01.JPG", "Witia", "CC BY-SA 3.0", "2012-02-11"),
     *[photo(f"Officer Yacht Club in Augustow 0{i}.jpg", "Witia", WITIA, "2011-04-27") for i in range(1, 8)]]))
E[-1]["sources"][0] = _DABEK

# Bialy Domek across the bay from the Yacht Club: its own file, as the old view draws it too
import bialy_domek  # noqa: E402
E.append(entry(bialy_domek.WAY, bialy_domek.NAME, bialy_domek.ANCHOR, bialy_domek.house(_Joinery), bialy_domek.MEASURED, bialy_domek.SEEN, bialy_domek.SOURCES))
E[-1]["sources"][0] = _DABEK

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
                            openings=[dict(offset_m=-1.55, width_m=0.95, sill_m=5.0, height_m=1.05), dict(offset_m=0, width_m=1.05, sill_m=4.35, height_m=1.7),
                                      dict(offset_m=1.55, width_m=0.95, sill_m=5.0, height_m=1.05)])]),
    annexes=[dict(rect_m=[-1, 12.5, 13.5, 26.5], height_m=4.4, color="#79b88f", top="#7d8588")],
    roof=dict(overhang_m=0.35, parts=[dict(rect_m=[0, 11.1, 0, 13.5], kind="gable", ridge_m=7.8,
                                           gable_windows=dict(count=2, width_m=0.8, height_m=1.3, sill_m=5.2, spacing_m=2.6))]),
    chimneys=[dict(t_m=2.2, d_m=6.6, top_m=8.4), dict(t_m=7.6, d_m=6.2, top_m=8.2)]),
    "11.1 m front, front block 13.5 m deep with eaves about 4.8 m and ridge 7.8 m, a middle front gable about 7.5 m high, lower rear parts 4-6 m.",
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

def street_view(where, date):
    return {"name": f"Google Street View, {where} (screenshot supplied by the project author; visual reference only, not redistributed)",
            "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": date, "status": "Estimated"}


def _year_1889(t, y, color="#6f6552"):
    """The year in the pediment, in strokes: 1 8 8 9."""
    segs = {"1": "cf", "8": "abcdefg", "9": "abcdfg"}                     # the seven strokes of a figure
    box = dict(a=(0, .22, .36, .4), g=(0, .22, .18, .22), d=(0, .22, 0, .04), f=(.18, .22, 0, .2), c=(.18, .22, .2, .4), e=(0, .04, 0, .2), b=(0, .04, .2, .4))
    return [dict(rect_m=[round(t + .31 * k + box[q][0], 3), round(t + .31 * k + box[q][1], 3), -.09, -.05], from_m=y + box[q][2], to_m=y + box[q][3], color=color, top=color) for k, n in enumerate("1889") for q in segs[n]]


E.append(entry(244878095, "Dom parafialny, ul. ks. Skorupki 8", [22.9807816, 53.8421689], dict(
    eave_m=5.2, plinth_m=0.6,
    colors=dict(wall="#d8cfb4", trim="#e9e2cc", surround="#f3f1ea", plinth="#93806b", roof="#6a544b", glass="#55626a", door="#5a2f22", frame="#f1efe8", stone="#a5a198", chimney="#cfc6ae"),
    cornice=dict(height_m=0.35), string_courses_m=[3.95],
    storeys=[dict(sill_m=1.15, height_m=1.95, width_m=1.15, surround=True, bays_t_m=[2.0, 4.9, 10.4, 16.0, 21.6, 25.4])],
    front=dict(doors=[dict(t_m=7.6, width_m=1.3, height_m=2.7, steps=1, color="#e6e5e0"), dict(t_m=12.9, width_m=1.2, height_m=2.7, steps=1)],
               gables=[dict(t0_m=8.9, t1_m=18.9, eave_m=7.0, peak_m=8.8, plain=True,
                            window=dict(width_m=0.95, height_m=1.4, sill_m=5.35, count=4, spacing_m=2.4, surround=True))]),
    blocks=[*(dict(rect_m=[t - .55, t + .55, -.04, 0], from_m=4.2, to_m=4.45, color="#c5b896", top="#c5b896") for t in (2.0, 4.9, 21.6, 25.4)),
            dict(rect_m=[13.85, 13.95, -.1, 0], from_m=5.3, to_m=6.85, color="#4a332a", top="#4a332a"), dict(rect_m=[13.5, 14.3, -.1, 0], from_m=6.3, to_m=6.4, color="#4a332a", top="#4a332a"),   # the iron cross between the upper windows
            dict(rect_m=[13.25, 14.55, -.05, 0], from_m=7.15, to_m=7.7, color="#c5b896", top="#c5b896"), *_year_1889(13.3, 7.22),
            dict(rect_m=[14.35, 15.0, -.06, 0], from_m=1.3, to_m=2.1, color="#b5b3a8", top="#b5b3a8"),
            *(dict(rect_m=[1.0 + 2.6 * k, 1.12 + 2.6 * k, -1.5, -1.38], from_m=-.1, to_m=.95, color="#2f3033", top="#2f3033") for k in range(11)),                             # bollards with a chain along the kerb
            *(dict(rect_m=[1.1 + 2.6 * k, 3.62 + 2.6 * k, -1.46, -1.42], from_m=.6, to_m=.65, color="#2f3033", top="#2f3033") for k in range(10))],
    chimneys=[dict(t_m=8.0, d_m=5.6, top_m=9.5, size_m=[0.9, 0.6]), dict(t_m=20.4, d_m=5.6, top_m=9.5, size_m=[0.9, 0.6]), dict(t_m=26.9, d_m=5.6, top_m=9.6, size_m=[0.7, 0.6])],
    roof=dict(overhang_m=0.4, parts=[                             # in three, so that the eaves stop at the middle gable
        dict(rect_m=[0, 8.9, 0, 10.9], kind="gable", ridge="parallel", ridge_m=8.8, verge_m=[0.25, 0.0]),
        dict(rect_m=[8.9, 18.9, 0, 10.9], kind="gable", ridge="parallel", ridge_m=8.8, overhang_m=0.0, verge_m=0.0),
        dict(rect_m=[18.9, 27.8, 0, 10.9], kind="gable", ridge="parallel", ridge_m=8.8, verge_m=[0.0, 0.25])])),
    "27.8 x 10.9 m plan, eaves about 5.2 m, ridge 8.8 m, a middle front gable about 10 m wide reaching the ridge height.",
    "cream plaster with white window surrounds and a string course, the year 1889 in the pediment, an iron cross between four upper windows, a shop door at the left and a brown panelled door in the middle, "
    "recessed panels under the eaves, bollards with chains; opening sizes are estimates. Shop signs are left out on purpose.",
    [street_view("ul. ks. Skorupki 8", "2024-09")]))

# The neon of the Albatros, register of movable monuments B-394: the centre lines of its glass tubes, letter by letter, in metres
# along the grey panels of the front and above the model's level. Traced from the conservator's close-up of 2020 after taking
# out its perspective by the grid of the panels (11 x 1.211 m by 1.14 m), and set to scale and place on the frontal night photograph.
_ALBATROS_NEON = {
    "A": [[(2.822, 8.459), (2.62, 8.409), (2.415, 8.375), (2.357, 8.44), (2.44, 8.585), (2.683, 8.833), (2.917, 9.001), (3.132, 9.097), (3.208, 9.043),
           (3.283, 8.841), (3.422, 8.441), (3.549, 8.002), (3.616, 7.525), (3.636, 7.144), (3.618, 6.922), (3.618, 6.922), (3.585, 7.143), (3.48, 7.391),
           (3.336, 7.716), (3.224, 8.002), (3.12, 8.066), (3.03, 8.013), (2.903, 7.753), (2.822, 7.448), (2.776, 7.143), (2.782, 6.967), (2.875, 6.96),
           (3.128, 7.124), (3.402, 7.372), (3.597, 7.494), (3.832, 7.697), (4.047, 7.907)]],
    "l": [[(4.321, 8.777), (4.208, 8.441), (4.047, 7.907), (3.978, 7.563), (3.959, 7.258), (3.972, 7.048), (4.038, 7.067), (4.214, 7.277), (4.403, 7.48)]],
    "b": [[(4.87, 8.754), (4.711, 8.365), (4.539, 7.907), (4.43, 7.526), (4.38, 7.182), (4.389, 6.953), (4.502, 7.068), (4.641, 7.335), (4.73, 7.648),
           (4.669, 7.724), (4.662, 7.831), (4.741, 7.93), (4.822, 7.946), (4.868, 7.862), (4.824, 7.736), (4.73, 7.648)]],
    "a": [[(4.819, 7.659), (5.033, 7.717), (5.286, 7.851), (5.489, 7.969), (5.479, 7.793), (5.436, 7.45), (5.394, 7.145), (5.372, 6.954), (5.372, 6.954),
           (5.298, 7.221), (5.185, 7.496), (5.093, 7.61), (5.03, 7.507), (5.004, 7.259), (5.017, 7.038), (5.07, 6.969), (5.199, 7.038), (5.355, 7.156),
           (5.571, 7.393), (5.759, 7.565)]],
    "t": [[(6.306, 9.042), (6.146, 8.614), (5.967, 8.118), (5.826, 7.679), (5.717, 7.336), (5.653, 7.088), (5.659, 6.981), (5.78, 7.038), (5.976, 7.241),
           (6.192, 7.477), (6.317, 7.588)],
          [(5.779, 8.637), (8.102, 8.638)]],
    "r": [[(6.317, 7.588), (6.307, 7.451), (6.219, 7.184), (6.147, 6.966), (6.233, 7.023), (6.344, 7.298), (6.582, 7.748), (6.681, 7.966), (6.713, 8.08),
           (6.664, 8.134), (6.594, 8.099), (6.553, 7.947), (6.621, 7.825), (6.757, 7.783), (6.912, 7.852), (7.018, 7.947)]],
    "o": [[(6.923, 7.81), (6.781, 7.585), (6.674, 7.298), (6.66, 7.088), (6.74, 6.978), (6.876, 7.039), (7.01, 7.279), (7.181, 7.65), (7.249, 7.814),
           (7.223, 7.898), (7.153, 7.909), (7.098, 7.825), (7.108, 7.699), (7.2, 7.623), (7.336, 7.635), (7.531, 7.757), (7.715, 7.955)]],
    "s": [[(7.715, 7.955), (7.72, 7.757), (7.674, 7.452), (7.613, 7.146), (7.533, 6.963), (7.445, 7.024), (7.362, 7.203), (7.371, 7.295), (7.506, 7.261),
           (7.659, 7.139), (7.801, 6.979)]]}


def _albatros(out="", falters="ros"):
    """Assemble the two street elevations of way 244266865 in the Mostowa frame.

    `out`: letters of the neon that stay dark, e.g. "ros" as in the winter photograph. `falters`: letters that now and then
    flicker and go out for a few seconds."""
    from math import cos, pi, sin
    from random import Random

    # Mostowa faces decreasing d. The Młyńska elevation runs along t=0, with its far end at d=40.7.
    # Leave the oblique hall front on the mapped wall so its glazing follows the actual slope in plan.
    panel, joint, fascia = "#9ca7b2", "#c5ced4", "#49545e"
    wall, base, stone = "#a9a9a5", "#c8c6bc", "#655f59"
    glass, dark, metal = "#38525e", "#24333a", "#b9c3c6"
    roof, tread = "#626669", "#9dabae"
    blocks = []

    def block(t0, t1, d0, d1, low, high, color, top=None, **more):
        blocks.append(dict(rect_m=[round(v, 3) for v in (t0, t1, d0, d1)], from_m=round(low, 3),
                           to_m=round(high, 3), color=color, top=top or color, **more))

    def upright(line, outline, reach, color, **more):
        """An upright sheet or slab over a line in plan: its outline runs along the line, `reach` across it."""
        ts, ds = [p[0] for p in line], [p[1] for p in line]
        block(min(ts), max(ts), min(ds), max(ds) + 0.01, 0, 1, color, shape="panel", line_m=[list(p) for p in line],
              outline_m=[[round(s, 3), round(y, 3)] for s, y in outline], reach_m=list(reach), **more)

    # The upper storey projects beyond the mapped main door. Its sign fascia rises above the shallow roof.
    block(0, 13.32, 6.55, 8.53, 5.76, 9.55, panel, roof)
    block(-0.02, 13.34, 6.46, 7.12, 5.74, 10.32, panel, roof)
    block(-0.12, 13.45, 6.35, 7.2, 10.32, 10.42, fascia)
    for i in range(7):
        block(0, 13.32, 7.12 + 0.6 * i, 7.72 + 0.6 * i, 9.5, 10.32 - 0.115 * i, panel, roof)
    block(-0.08, 0.06, 11.32, 39.84, 9.39, 9.53, fascia)
    # Eleven by four panels over pale grooves. They catch the red of the neon in front of them.
    def sheet(t0, t1, y0, y1, lift, color, cell):
        upright([(t0, 6.46), (t1, 6.46)], [(0, y0), (t1 - t0, y0), (t1 - t0, y1), (0, y1)], (lift, lift), color, lit_by=["halo"], cell_m=cell)

    sheet(0, 13.32, 5.75, 10.32, 0.011, joint, 0.3)
    rows = (5.75, 6.89, 8.03, 9.17, 10.32)
    for i in range(11):
        for y0, y1 in zip(rows, rows[1:]):
            sheet(i * 1.211 + 0.014, (i + 1) * 1.211 - 0.014, y0 + 0.014, y1 - 0.014, 0.031, panel, 0.15)
    for t in (2.2, 6.86, 11.3):      # round columns of four drums
        ring = [[round(t + 0.2 * cos(pi * k / 6), 3), round(6.95 + 0.2 * sin(pi * k / 6), 3)] for k in range(12)]
        block(t - 0.2, t + 0.2, 6.75, 7.15, 2.4, 5.62, panel, shape="prism", plan_m=ring, lit_by=["soffit"], cell_m=0.8)
        block(t - 0.24, t + 0.24, 6.71, 7.19, 5.62, 5.7, fascia)
    # The light ornament on the roof: five arcs to each side of a short stem, every one ending in a flower, on a wire frame.
    for t in (2.88, 3.16, 3.72, 4.45, 4.98, 5.7, 6.12, 7.13, 7.55, 8.22, 8.9, 9.5, 10.2, 10.6, 11.05):
        block(t, t + 0.025, 6.8, 6.825, 10.42 if t in (4.45, 6.12, 7.55, 8.9, 10.6) else 10.72, 11.68, fascia)
    for y in (10.71, 11.67):
        block(2.88, 11.07, 6.8, 6.825, y, y + 0.025, fascia)
    stem, garland, petals = 6.95, [[(6.95, 10.42), (6.95, 10.95)]], []
    for side, flowers in ((-1, ((5.74, 10.93), (5.04, 10.85), (4.44, 10.93), (3.71, 10.86), (3.13, 10.92))),
                          (1, ((8.13, 10.9), (8.82, 10.84), (9.49, 10.93), (10.14, 10.85), (10.74, 10.94)))):
        # The arc to the nearest flower rises the steepest, the farthest one is the flattest.
        for (t, y), (rise, top, high) in zip(flowers, ((0.27, 0.73, 11.65), (0.36, 1.16, 11.6), (0.43, 1.5, 11.55), (0.5, 1.85, 11.49), (0.58, 2.1, 11.44))):
            far = abs(t - stem)
            garland.append([(stem + side * s, h) for s, h in ((0.02, 10.92), (rise, 10.92 + (high - 10.92) * 0.62), (top, high),
                                                              (top + (far - top) * 0.6, y + (high - y) * 0.72), (far - 0.08, y + 0.12))])
            petals += [[(t + r * cos(2 * pi * (k + 0.25) / 7), y + r * sin(2 * pi * (k + 0.25) / 7)) for r in (0.06, 0.18)] for k in range(7)]
    warm = dict(color="#ffb52e", strength=1.7)
    rope = dict(radius_m=0.02, color="#e6dfc8", light=warm, sides=4)
    signs = [
        dict(line_m=[[0, 6.43], [13.32, 6.43]], depth_m=[0.0, 0.17], width_m=0.125, color="#e9ebe8", side="#8f979c",
             light=dict(color="#ff1a08", strength=0.95, falters=dict(every_s=[50, 130], dark_s=[5, 20])),
             step_m=0.09, tube=dict(radius_m=0.017, sides=5, color="#d8c4be", light=dict(color="#ff9a5a", strength=4, falters=dict(every_s=[50, 130], dark_s=[5, 20])), out_m=0.19),
             strokes_m=[dict(points_m=[list(p) for p in line], **({"dark": True} if letter in out else {"falters": True} if letter in falters else {}))
                        for letter, lines in _ALBATROS_NEON.items() for line in lines]),
        # The small quotation marks: two thin wires each, never lit.
        dict(line_m=[[0, 6.43], [13.32, 6.43]], depth_m=[0.0, 0.05], width_m=0.022, color="#c3cace",
             strokes_m=[[[a, 7.12], [b, 6.98]] for a, b in ((1.93, 1.98), (2.05, 2.08), (8.38, 8.43), (8.51, 8.45))]),
        # The bird, its outline from the same photograph.
        dict(line_m=[[0, 6.43], [13.32, 6.43]], depth_m=[0.05, 0.1], color="#1c2a32", outlines_m=[[
            [9.93, 8.97], [10.0, 8.7], [10.21, 8.41], [10.5, 8.21], [10.62, 8.02], [10.66, 7.9], [10.56, 7.69], [10.71, 7.61], [10.8, 7.8], [11.03, 7.87], [11.25, 7.73],
            [11.43, 7.55], [11.57, 7.27], [11.71, 7.11], [11.93, 7.08], [11.75, 7.24], [11.64, 7.45], [11.51, 7.74], [11.36, 7.95], [11.07, 8.12], [11.03, 8.18],
            [11.15, 8.3], [10.97, 8.24], [10.86, 8.34], [10.57, 8.52], [10.25, 8.7], [10.04, 8.84]]]),
        *(dict(line_m=[[0, 6.81], [13.32, 6.81]], depth_m=[0, 0], step_m=0.18, tube=dict(rope, out_m=0.0, radius_m=radius), strokes_m=[[[round(v, 3) for v in p] for p in line] for line in lines])
          for lines, radius in ((garland, 0.024), (petals, 0.036))),
        # A string of warm bulbs along the edge of the roof, a little slack between its hooks, and on along the hall.
        *(dict(line_m=[list(a), list(b)], depth_m=[0, 0], step_m=0.5, tube=dict(rope, out_m=0.03, radius_m=0.016), strokes_m=[line]) for a, b, line in (
            ((-0.12, 6.35), (13.45, 6.35), [[0, 10.44], [1.5, 10.45], [2.2, 10.38], [3.3, 10.44], [5.2, 10.42], [7.9, 10.44], [8.7, 10.34], [9.6, 10.41], [10.6, 10.38], [11.6, 10.42], [13.57, 10.44]]),
            ((-0.12, 11.3), (-0.12, 6.35), [[0, 9.62], [1.3, 9.82], [2.5, 10.05], [3.7, 10.24], [4.95, 10.44]]),
            ((13.4, 8.3), (13.4, 1.45), [[0, 7.42], [2.0, 7.36], [4.5, 7.4], [6.85, 7.36]]),
            ((13.45, 1.42), (27.6, -0.08), [[0, 7.36], [4.2, 7.31], [8.0, 7.37], [11.0, 7.32], [14.2, 7.36]]))),
        # The same script in dark red paint on the board over the side entrance. Nothing shows that it lights.
        dict(line_m=[[-3.0, 15.04], [0, 15.04]], depth_m=[0.0, 0.02], width_m=0.045, color="#832d37",
             strokes_m=[[[round((s - 2.3) * 0.3, 3), round(5.68 + (y - 6.9) * 0.235, 3)] for s, y in line] for lines in _ALBATROS_NEON.values() for line in lines])]
    lamps = [(t, d) for d in (7.05, 7.9) for t in (1.5, 3.8, 6.0, 8.2, 10.4, 12.6)]
    timing = dict(every_s=[50, 130], dark_s=[5, 20])
    glows = dict(neon=dict(color="#ff2410", strength=0.9, signs=[0], falters=timing), halo=dict(color="#ff2410", strength=0.13, signs=[0], out_m=0.4, falters=timing),
                 soffit=dict(color="#ffd68c", strength=0.8, points_m=[[t, d, 5.6] for t, d in lamps]))
    # Under the storey: a pale soffit with round lamps in two rows, and the cream wall behind the columns.
    cream = "#d9cda9"
    block(0.03, 13.28, 6.5, 8.3, 5.7, 5.745, cream, light=dict(color="#8f7746", strength=0.7))
    for t, d in lamps:
        block(t - 0.1, t + 0.1, d - 0.1, d + 0.1, 5.665, 5.705, "#f4efe2", shape="column", light=dict(color="#ffe9b8", strength=3))
    upright([(0.03, 8.33), (13.28, 8.33)], [(0, 2.4), (13.25, 2.4), (13.25, 5.7), (0, 5.7)], (0.04, 0.04), cream, lit_by=["soffit"], cell_m=0.6)
    block(0.0, 13.28, 6.4, 8.28, 2.4, 2.412, tread, lit_by=["soffit"], cell_m=0.8)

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
    for a, b in ((-0.45, 1.95), (7.05, 13.5)):
        block(a, b, 3.52, 3.79, 2.4, 3.0, stone, metal)
        for i in range(round(b - a) + 1):
            t = a + i * (b - a - 0.08) / round(b - a)
            block(t, t + 0.045, 3.61, 3.655, 3.0, 3.43, metal)
        block(a, b, 3.6, 3.665, 3.41, 3.47, metal, lit_by=["neon"], cell_m=1.2)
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
    # Entrance node 13114008482 is a shared vertex of two OSM edges. The grey glazed door with its transom stands beside it.
    block(3.27, 4.95, 8.24, 8.3, 2.4, 5.25, "#9a9c98", lit_by=["soffit"])
    for t0, t1, y0, y1 in ((3.42, 3.8, 2.6, 4.35), (3.92, 4.8, 3.3, 4.35), (3.42, 4.8, 4.5, 5.1)):
        block(t0, t1, 8.22, 8.25, y0, y1, "#b9b7a4" if y1 > 5 else "#4c5a5c", lit_by=["soffit"])
    block(3.84, 3.875, 8.17, 8.24, 3.2, 3.9, metal)
    # Four by three small square windows to its right.
    for t in (7.39, 8.42, 9.43, 10.46):
        for y in (3.45, 4.22, 5.0):
            block(t - 0.05, t + 0.49, 8.27, 8.3, y - 0.05, y + 0.49, "#c9c0a4", lit_by=["soffit"])
            block(t, t + 0.44, 8.255, 8.28, y, y + 0.44, "#2c3233")
    block(10.3, 12.35, 3.4, 3.6, -0.2, 2.12, dark)
    block(9.88, 12.7, 2.37, 3.61, 2.12, 2.26, fascia, metal)
    # The side of the hall: smooth cream below, grey panels above. The neon paints it red at night.
    block(13.3, 13.55, 1.58, 6.55, 2.41, 6.25, base)
    for d0, d1, near in ((1.58, 4.4, 1), (4.4, 8.3, 2)):
        upright([(13.27, d1), (13.27, d0)], [(0, 2.41), (d1 - d0, 2.41), (d1 - d0, 6.0), (0, 6.0)], (0.02, 0.02), base, lit_by=["neon", "soffit"], cell_m=0.8 / near)
        upright([(13.27, d1), (13.27, d0)], [(0, 6.0), (d1 - d0, 6.0), (d1 - d0, 7.3), (0, 7.3)], (0.02, 0.02), panel, lit_by=["neon"], cell_m=0.8)
    for d in (1.67, 2.85, 4.03, 5.21, 6.39, 7.57):
        block(13.235, 13.26, d, d + 0.03, 6.0, 7.3, joint, lit_by=["neon"], cell_m=0.7)
    block(13.23, 13.26, 1.6, 8.3, 5.985, 6.015, joint, lit_by=["neon"], cell_m=0.8)
    block(13.22, 13.27, 4.1, 5.0, 2.41, 4.2, dark)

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
    for t0, t1, foot, head, rise in ((2.5, 6.5, -1.54, 3.55, 2.4), (-3.64, -0.48, 15.1, 19.7, 2.54)):
        for i in range(14):
            d0 = foot + i * (head - foot) / 14
            d1 = foot + (i + 1) * (head - foot) / 14
            y = rise * (i + 1) / 14
            block(t0, t1, d0, d1, -0.55, y, "#7b898e", tread, **(dict(lit_by=["neon"], cell_m=1.5) if t0 > 0 else {}))
            if t0 < 0:
                block(t1, t1 + 0.2, d0, d1, -0.6, y + 0.42, base, metal)
    # Broad plastered cheeks fall beside the Mostowa stairs to a stone pier, a pale slab on top and a steel rail over it.
    slope = 2.35 / 5.07
    for t in (1.93, 6.52):
        upright([(t, -1.52), (t, 3.55)], [(0, -0.6), (5.07, -0.6), (5.07, 3.2), (0, 0.85)], (0.0, 0.55), "#b3a793", lit_by=["neon"], cell_m=1.0)
        upright([(t - 0.05, -1.6), (t - 0.05, 3.55)], [(0, 0.85), (5.15, 3.2), (5.15, 3.29), (0, 0.94)], (0.0, 0.65), "#c6c0b3", lit_by=["neon"], cell_m=0.7)
        block(t - 0.035, t + 0.585, -1.56, -1.36, -0.6, 0.845, stone)
        rail = t + (0.4 if t < 5 else 0.12)
        upright([(rail, -1.4), (rail, 3.6)], [(0, 1.42), (5.0, 1.42 + 5 * slope), (5.0, 1.47 + 5 * slope), (0, 1.47)], (0, 0.045), metal, lit_by=["neon"], cell_m=0.8)
        for s in (0.05, 1.6, 3.2, 4.8):
            block(rail + 0.005, rail + 0.04, -1.4 + s, -1.36 + s, 0.95 + s * slope, 1.44 + s * slope, metal)

    # The bench with a seated bronze figure of a girl, and the juniper behind it, left of the stairs.
    bronze, plank = "#3f4640", "#3b3a34"
    for y0, y1, d0, d1 in ((0.4, 0.45, -1.72, -1.3), (0.62, 0.72, -1.27, -1.22), (0.78, 0.88, -1.24, -1.19)):
        block(-0.55, 1.05, d0, d1, y0, y1, plank)
    for t in (-0.45, 0.9):
        block(t, t + 0.05, -1.7, -1.2, 0, 0.42, plank)
        block(t, t + 0.05, -1.25, -1.2, 0.4, 0.88, plank)
    for t0, t1, d0, d1, y0, y1, shape in ((0.62, 0.92, -1.52, -1.27, 0.45, 1.05, "bush"), (0.67, 0.87, -1.5, -1.3, 1.05, 1.32, "bush"), (0.63, 0.76, -2.0, -1.4, 0.42, 0.58, "box"),
                                          (0.79, 0.92, -2.0, -1.4, 0.42, 0.58, "box"), (0.63, 0.75, -2.02, -1.88, 0, 0.5, "box"), (0.8, 0.92, -2.02, -1.88, 0, 0.5, "box")):
        block(t0, t1, d0, d1, y0, y1, bronze, **({} if shape == "box" else dict(shape=shape)))
    for t, d, tiers in ((-0.1, 1.5, ((3.0, -0.3, 2.3), (2.8, 0.7, 3.4), (2.3, 1.9, 4.5), (1.5, 3.2, 5.5))), (0.75, 1.3, ((1.8, 0.0, 2.6), (1.5, 1.2, 3.6), (1.0, 2.4, 4.6))),
                        (1.5, 2.2, ((0.9, -0.2, 2.0), (0.7, 1.2, 3.7))), (-0.8, 2.3, ((1.9, 0.2, 2.9), (1.4, 1.7, 4.2)))):
        for k, (wide, low, high) in enumerate(tiers):
            t0, d0 = t + 0.13 * (-1) ** k, d + 0.1 * (-1) ** (k // 2)
            block(t0 - wide / 2, t0 + wide / 2, d0 - wide / 2, d0 + wide / 2, low, high, ("#33473a", "#3a4f40")[k % 2], shape="cone")
    for t, d, wide, high in ((-1.3, 0.3, 1.2, 0.6), (-0.4, -0.1, 1.1, 0.5), (-1.9, 1.0, 1.1, 0.65)):
        block(t - wide / 2, t + wide / 2, d - wide / 2, d + wide / 2, -0.2, high, "#33473a", "#4a6048", shape="bush")

    # The pale slabs at the foot of the stairs, where the red of the neon reaches the ground.
    for k in range(4):
        block(2.1 + 1.25 * k, 3.35 + 1.25 * k, -3.0, -1.58, -0.2, 0.03, "#c4c5c1", lit_by=["neon"], cell_m=0.9)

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
        blocks=blocks, signs=signs, glows=glows, ground_cover_m=[[2.0, 7.0, -3.05, 3.5]],
        roof=dict(overhang_m=0.08, parts=[dict(kind="gable", ridge="perpendicular", rect_m=[0, 13.25, 7.2, 39.8],
                                              eave_m=9.5, ridge_m=9.85), *parasols])),
        "The roughly 32 x 13 m Młyńska wing has a very shallow roof (edges about 9.3-9.6 m, centre about 9.8 m). "
        "The projecting Mostowa fascia reaches about 10.3 m at d=6.7 m. The hall falls from 7.6 to 6.9 m, "
        "approximated by flat sections. The rear projection is about 9 m between lower roofs around 5-6 m. "
        "The terrace is about 2.3 m and the side canopy about 5.5 m. "
        "Tree crowns obscure part of the long wall.",
        "The 2024 corner view shows a grey panel grid, white Albatros script, dark bird, wire ornament on the roof, "
        "warm gridded hall glazing, stone-faced terrace with white parasols and two stairways. The square return has windows and "
        "a covered side entrance. The script is the neon of the early 1960s, register of movable monuments B-394: open metal letters, white in front and "
        "silver at the sides, with glass tubes that glow red. Its lines are traced from the conservator's photograph (2020) and set in place by a frontal "
        "night photograph, which also gives the lit ornament and string of bulbs, the lamps under the storey, the door, the twelve small windows, the "
        "stairs, the bench and the juniper. In that photograph the letters r, o, s are out; here the whole word burns and those three fail now and then. "
        "The brightness and the light on the walls and steps are set by eye. The red script over the side entrance is taken for paint and stays dark. OSM entrance nodes 13114008482 and 13114008484 locate the Mostowa and "
        "Młyńska doors respectively. Opening sizes and spacing, colours, lettering, masonry, parasols, steps, railings, "
        "roof projections, annex divisions and obscured details are estimates. Unseen yard walls are left plain.",
        [photo("Albatros Augustów.jpg", "Lesnydzban", "CC BY 4.0", "2024-09-07"),
         {"name": "Photograph by the site's owner, night, winter (visual reference only, not published)", "license": "Used with permission", "status": "Observed"},
         {"name": "Podlaskie24, the neon in the register of monuments, photographs of the Podlaskie conservator (visual reference only)",
          "url": "https://podlaskie24.pl/artykul/kultura/neon-albatros-z-augustowa-jest-zabytkiem%E2%80%BC%EF%B8%8F/",
          "license": "(c) Podlaski Wojewódzki Konserwator Zabytków; consulted as reference", "date": "2020-11", "status": "Observed"}])


# Buildings read off the project author's own photographs (kept locally as reference, not published).
def own(what):
    return {"name": f"Photograph by the project author: {what} (visual reference only, not published)",
            "url": "https://github.com/jasisz/augustow-3d", "license": "All rights reserved; consulted as reference",
            "date": "2026-12-18", "status": "Estimated"}


from cegla import banded_brick  # noqa: E402

_Y, _R = "#d2b983", "#8c3b30"
E.append(entry(245162696, "Dom ceglany, ul. 3 Maja 20", [22.9838466, 53.8426956], dict(
    eave_m=7.4, plinth_m=0.5, facades=dict(left=dict(plain=True, openings=[]), right=dict(plain=True, openings=[])),  # not party walls: the
    # banded brick shows on both; the east gable's own windows are blocks below, after the monument card
    colors=dict(wall=_R, side=_R, trim=_Y, plinth="#74322a", roof="#7f868a", gable=_R, glass="#5f6c73", door="#e8e6df",
                frame="#f1efe8", rail="#2f2a28", chimney="#8a4034", stone="#74322a"),
    cornice=dict(height_m=0.4, dentils=True), string_courses_m=[3.95],
    storeys=[dict(sill_m=1.0, height_m=2.3, width_m=1.25, arched=True, bays_t_m=[1.3, 5.0]),
             dict(sill_m=4.6, height_m=1.6, width_m=0.95, bays_t_m=[1.3, 3.15, 5.0])],
    front=dict(bays_t_m=[1.3, 3.15, 5.0], doors=[dict(t_m=3.15, width_m=1.0, height_m=2.4, steps=4)],
               balconies=[dict(t_m=4.0, width_m=3.0, level_m=4.3, depth_m=0.9)]),
    # The front is clean red brick with a yellow frieze and banded corner piers; the side walls above the neighbours are
    # banded the Augustów way (cegla.banded_brick), in the redder brick and paler yellow of this house.
    blocks=[dict(rect_m=[0.0, 6.3, -0.04, 0.0], from_m=6.5, to_m=7.0, color=_Y, top=_Y)] +
           banded_brick("left", 0.0, 0.0, 13.4, 7.2, [(2.5, .6, 2.6, 1.0), (2.5, .6, 6.2, 4.6), (4.6, .6, 9.0, 8.0), (8.8, .6, 9.0, 8.0)], seed=201, plinth=None,
                        cornice=False, low=1.0, brick=_R, creams=(_Y, "#d8c08a", "#c9ad74"),
                        band=.2, spacing=.43, upper=[(0.0, 13.4, 7.2, 10.7)], clip=lambda y: (6.7 - 6.7 * (11.0 - y) / 3.6, 6.7 + 6.7 * (11.0 - y) / 3.6)) +
           banded_brick("right", 6.33, 0.0, 13.4, 7.2, seed=202, plinth=None, cornice=False, arches=False, low=1.0, brick=_R, clip=lambda y: (0.0, 13.4) if y > 4.6 else None,  # the blind west wall above no. 22, in step with the east one
                        creams=(_Y, "#d8c08a", "#c9ad74"), band=.2, spacing=.43) +
           [dict(rect_m=[-o, 0.0, at - w / 2 - e, at + w / 2 + e], from_m=y0 - e, to_m=y1 + e, color=c, top=c)       # the east gable: one window a storey, two in the gable
            for at, w, y0, y1 in ((2.5, .6, 1.0, 2.6), (2.5, .6, 4.6, 6.2), (4.6, .6, 8.0, 9.0), (8.8, .6, 8.0, 9.0)) for o, e, c in ((.05, .05, "#f1efe8"), (.07, 0, "#5f6c73"))] +
           [b for a in (0.0, 5.8) for b in banded_brick("front", 0.0, a, a + 0.5, 6.5, seed=203, plinth=None, cornice=False, arches=False, low=.6,
                                                         brick=_R, creams=(_Y, "#d8c08a"), band=(.15, .16), spacing=(.15, .17))],
    chimneys=[dict(t_m=4.7, d_m=6.2, top_m=12.0, size_m=[0.8, 0.6])],
    roof=dict(overhang_m=0.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=11.0)])),
    "6.3 x 13.4 m, eave about 7.4 m, ridge 11.0 m parallel to the street.",
    "red brick with yellow brick bands on its corner piers and its east gable and a yellow frieze, the gable with one window a storey and two "
    "in the gable as the municipal monument card of 2025 describes (places estimated), two arched shop windows beside a middle door on steps, three upper "
    "windows with an iron balcony, a grey sheet roof; the band spacing, the right side and the back are estimates.",
    [own("3 Maja 20 from the street"),
     {"name": "Gminna ewidencja zabytków, karta adresowa (Urząd Miejski w Augustowie), 2025: 3 Maja 20",
      "url": "https://bip.um.augustow.pl/gminna-ewidencja-zabytkow/komunikaty_1/budynek-3-maja-20.html",
      "license": "public record; consulted as reference", "date": "2025-08", "status": "Observed"}]))

_W39, _B39, _T39 = "#d8b596", "#e6dccb", "#6a4a37"
E.append(entry(245272660, "Dom z lukarnami, ul. Wojska Polskiego 39", [22.9756168, 53.8403950], dict(
    eave_m=7.8, plinth_m=1.1,
    colors=dict(wall=_W39, side=_W39, trim=_W39, plinth="#9a5f48", roof=_T39, gable=_W39, glass="#59646a", door="#5a3a2a",
                frame="#8a5230", rail="#3a2f2a", chimney="#8a4636", stone="#9a5f48"),
    cornice=dict(height_m=0.25),
    storeys=[dict(sill_m=2.0, height_m=1.7, width_m=2.2, bays_t_m=[2.5, 11.6]),
             dict(sill_m=4.9, height_m=1.5, width_m=1.9, bays_t_m=[2.5, 11.6])],
    front=dict(bays_t_m=[2.5, 11.6]),
    blocks=[dict(rect_m=[5.1, 9.0, 0.0, 1.25], from_m=3.6, to_m=7.0, color=_B39, top=_B39),
            dict(rect_m=[6.0, 8.1, -0.04, 0.0], from_m=4.9, to_m=6.3, color="#59646a", top="#59646a"),
            dict(rect_m=[5.2, 5.6, 0.0, 0.4], from_m=1.1, to_m=3.6, color="#9a6a50", shape="column"),
            dict(rect_m=[8.5, 8.9, 0.0, 0.4], from_m=1.1, to_m=3.6, color="#9a6a50", shape="column"),
            dict(rect_m=[4.9, 9.2, -2.0, 1.2], from_m=0.0, to_m=0.55, color="#a9694d", top="#a9694d"),
            dict(rect_m=[5.1, 9.0, -1.2, 1.2], from_m=0.55, to_m=1.1, color="#a9694d", top="#a9694d"),
            dict(rect_m=[6.5, 7.6, 1.15, 1.2], from_m=1.1, to_m=3.3, color="#4a3226", top="#4a3226"),
            dict(rect_m=[5.1, 9.0, 0.0, 0.06], from_m=7.0, to_m=7.9, color="#3a2f2a", top="#3a2f2a")],
    chimneys=[dict(t_m=7.6, d_m=5.4, top_m=14.8, size_m=[0.8, 0.8])],
    roof=dict(overhang_m=0.6, parts=[
        dict(rect_m=[0.0, 14.1, 0.0, 12.0], kind="hip", ridge="parallel", ridge_m=13.8),
        dict(rect_m=[3.3, 10.4, 12.0, 16.5], kind="gable", ridge="perpendicular", ridge_m=12.0)],
        dormers=[dict(t_m=2.6, width_m=1.7, height_m=1.5, up=0.2, kind="gable", color=_W39),
                 dict(t_m=11.5, width_m=1.7, height_m=1.5, up=0.2, kind="gable", color=_W39),
                 dict(t_m=7.05, width_m=3.6, height_m=2.4, up=0.02, kind="gable", color=_W39)])),
    "14.1 x 12.0 m with a 7 x 4.5 m rear wing; roof top 13.8 m; the eave (7.8 m) is an estimate, the surface model "
    "reads higher at the front edge.",
    "salmon plaster with brown frames, a raised ground floor with two shops, a middle entrance behind two posts on brick "
    "steps, a paler bay above it with a balcony under its own roof, two gabled dormers and a brown tile hip roof; "
    "sides and back were not photographed.",
    [own("Wojska Polskiego 39, two views from the street")]))

_G29 = "#bcc4a2"
E.append(entry(245867440, "Dom, ul. Wojska Polskiego 29", [22.9765506, 53.8412558], dict(
    eave_m=6.4, plinth_m=0.5, ground_m=3.2, blank=["right"],
    colors=dict(wall=_G29, side=_G29, trim=_G29, ground="#9fae93", plinth="#8e9a86", roof="#8a4a38", gable=_G29, glass="#5f6a6e",
                door="#4a4744", frame="#f1efe8", rail="#3a3432", chimney="#a8463a", stone="#9a9a94"),
    cornice=dict(height_m=0.2),
    storeys=[dict(sill_m=1.4, height_m=1.5, width_m=1.5, bays_t_m=[2.2, 8.7]),
             dict(sill_m=4.0, height_m=1.5, width_m=0.9, bays_t_m=[2.0, 3.6, 5.2, 8.7])],
    front=dict(bays_t_m=[2.0, 3.6, 5.2, 8.7],
               doors=[dict(t_m=4.5, width_m=0.95, height_m=2.2, steps=4), dict(t_m=6.1, width_m=0.95, height_m=2.2, steps=4)],
               balconies=[dict(t_m=3.6, width_m=4.6, level_m=3.7, depth_m=0.9)]),
    chimneys=[dict(t_m=8.0, d_m=5.6, top_m=11.0, size_m=[0.8, 0.6])],
    roof=dict(overhang_m=0.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.0)])),
    "11.0 x 10.6 m, eave about 6.4 m, ridge 10.0 m parallel to the street.",
    "pale green plaster over a green tiled ground floor, two doors on a stair landing, an upper balcony under three "
    "narrow windows, a red-brown sheet roof with a red brick chimney; the left side and back are estimates.",
    [own("Wojska Polskiego 29 and 29A from the street")]))

_W29, _T29, _R29 = "#ece7db", "#a9a093", "#5b5149"
E.append(entry(245867436, "Dom z wieżyczką, ul. Wojska Polskiego 29A", [22.9764654, 53.8411790], dict(
    eave_m=6.0, plinth_m=0.9, blank=["left"],
    colors=dict(wall=_W29, side=_W29, trim=_W29, plinth="#8f8c86", roof=_R29, gable=_W29, glass="#6a7174", door="#4a4744",
                frame="#f1efe8", chimney=_R29, stone="#8f8c86"),
    cornice=dict(height_m=0.2),
    storeys=[dict(sill_m=1.5, height_m=1.9, width_m=1.6, bays_t_m=[1.4, 8.4]),
             dict(sill_m=4.3, height_m=1.3, width_m=1.3, bays_t_m=[1.4, 8.4])],
    front=dict(bays_t_m=[1.4, 8.4]),
    blocks=[dict(rect_m=[2.78, 7.32, -0.02, 2.3], from_m=3.3, to_m=8.2, color=_T29, top=_T29),
            dict(rect_m=[4.3, 5.8, -0.06, -0.02], from_m=4.4, to_m=5.7, color="#d9d6cb", top="#d9d6cb"),
            dict(rect_m=[4.3, 5.8, -0.06, -0.02], from_m=6.6, to_m=7.7, color="#d9d6cb", top="#d9d6cb"),
            dict(rect_m=[3.7, 6.4, -0.04, 0.0], from_m=0.9, to_m=3.0, color="#55514c", top="#55514c"),
            dict(rect_m=[3.2, 6.9, -1.6, 0.0], from_m=0.0, to_m=0.45, color="#b9907e", top="#b9907e"),
            dict(rect_m=[3.5, 6.6, -0.9, 0.0], from_m=0.45, to_m=0.9, color="#b9907e", top="#b9907e")],
    chimneys=[dict(t_m=6.2, d_m=8.3, top_m=11.2, size_m=[1.0, 0.9])],
    roof=dict(overhang_m=0.4, parts=[
        dict(rect_m=[0.0, 9.5, 2.3, 12.8], kind="gable", ridge="parallel", ridge_m=9.9),
        dict(rect_m=[2.8, 7.3, 0.0, 7.5], kind="gable", ridge="perpendicular", eave_m=8.2, ridge_m=10.0)])),
    "9.5 x 10.5 m with a 4.5 x 2.3 m front tower bay; main eave about 6.0 m and ridge 9.9 m, tower ridge 10.0 m.",
    "white plaster, a grey-beige three-storey middle bay with its own gable over an arched entrance on steps, a large "
    "shop window to the right, a dark sheet roof; window sizes, the right side and the back are estimates.",
    [own("Wojska Polskiego 29 and 29A from the street")]))

E.append(entry(244878099, "Drewniany dom na rogu, ul. ks. Skorupki 9", [22.9813738, 53.8419417], dict(
    eave_m=3.1, plinth_m=0.35, walls="timber",
    colors=dict(wall="#a8743f", side="#a8743f", trim="#7a4f2c", plinth="#a09a8e", roof="#4f3a36", gable="#80583a", glass="#55626a", door="#8a3530", frame="#f1efe8", chimney="#a5563f", stone="#a5a198"),
    storeys=[dict(sill_m=0.95, height_m=1.4, width_m=1.1, bays_t_m=[2.0, 4.5, 9.4, 11.0])],
    facades=dict(left=dict(openings=[dict(at_m=2.3, width_m=1.05, sill_m=.95, height_m=1.45), dict(at_m=5.3, width_m=1.35, sill_m=.95, height_m=1.45), dict(at_m=4.0, width_m=.85, sill_m=3.95, height_m=1.1)]),
                 right=dict(openings=[dict(at_m=2.4, width_m=1.0, sill_m=1.0, height_m=1.35), dict(at_m=5.6, width_m=.9, sill_m=1.0, height_m=1.35), dict(at_m=3.9, width_m=.6, sill_m=4.0, height_m=.7)])),
    blocks=[*(dict(rect_m=[-.1, 0, 7.8 - at - w / 2, 7.8 - at + w / 2], from_m=2.45, to_m=2.62, color="#6b4426", top="#6b4426") for at, w in ((2.3, 1.5), (5.3, 1.8))),             # carved window heads
            dict(rect_m=[-.12, 0, 0, 7.8], from_m=3.0, to_m=3.12, color="#5a3826", top="#5a3826"),
            *(dict(rect_m=[-.05, 0, round(.3 + .3 * k, 2), round(.33 + .3 * k, 2)], from_m=3.12, to_m=round(3.15 + 2.75 * (1 - abs(.3 + .3 * k - 3.9) / 3.9), 2), color="#5f4029", top="#5f4029") for k in range(25) if abs(.3 + .3 * k - 3.8) > .5),
            dict(rect_m=[6.1, 8.3, -1.25, 0], from_m=0, to_m=2.55, color="#dcc592", top="#4f3a36"), dict(rect_m=[5.9, 8.5, -1.5, .1], from_m=2.55, to_m=2.75, color="#4f3a36", top="#4f3a36"),          # the plastered porch
            dict(rect_m=[6.7, 7.7, -1.3, -1.25], from_m=.1, to_m=2.2, color="#8a3530", top="#8a3530"), *(dict(rect_m=[a, a + .35, -1.29, -1.25], from_m=1.0, to_m=2.2, color="#8a3530", top="#8a3530") for a in (6.2, 7.85)),
            dict(rect_m=[6.6, 7.8, -1.6, -1.25], from_m=-.1, to_m=.12, color="#a5a198", top="#a5a198"),
            *(dict(rect_m=[-.05, 0, round(8.2 + .22 * k, 2), round(8.38 + .22 * k, 2)], from_m=0, to_m=1.75, color="#7d735f", top="#7d735f") for k in range(42))],                                  # the board fence along Sciegiennego
    chimneys=[dict(t_m=8.3, d_m=4.2, top_m=6.9, size_m=[1.1, 0.5])],
    roof=dict(overhang_m=0.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.0)])),
    "11.9 x 7.8 m, eave about 3.1 m, ridge 6.0 m parallel to Skorupki street.",
    "an old timber house on the corner of Sciegiennego: ochre boards laid level, brown upright boards in the gable, white windows under carved heads, a dark brown sheet roof with a brick chimney (September 2024); "
    "the front with a small plastered porch is from September 2017, before the boards and the sheet were renewed, so its present dress is an estimate.",
    [street_view("ul. ks. Skorupki 9 and ul. ks. Sciegiennego", "2024-09 and 2017-09")]))


_P1, _F1 = "#7b7571", "#cfc8ba"
E.append(entry(244870505, "Dom handlowy, Rynek Zygmunta Augusta 1", [22.9800293, 53.8440691], dict(
    eave_m=11.8, plinth_m=0.3, ground_m=3.9, blank=["right"],
    colors=dict(wall=_P1, side=_P1, trim=_F1, ground="#2f2f32", plinth="#2f2f32", roof="#5d5f62", gable=_P1, glass="#4d6c96",
                door="#1f2022", frame="#3a3a3c", stone="#2f2f32"),
    cornice=dict(height_m=0.5), string_courses_m=[3.9, 7.9],
    storeys=[dict(sill_m=0.35, height_m=3.1, width_m=2.2), dict(sill_m=4.5, height_m=3.0, width_m=2.3),
             dict(sill_m=8.5, height_m=2.6, width_m=1.9)],
    front=dict(bays_t_m=[4.4, 7.1], doors=[dict(t_m=5.75, width_m=1.1, height_m=2.6)]),
    facades=dict(left=dict(bays_m=[2.2, 5.0, 7.8, 10.6, 13.4, 16.0])),
    blocks=[dict(rect_m=[0.35, 0.5, 3.4, 3.55], from_m=0.0, to_m=11.8, color=_P1, top=_P1),
            dict(rect_m=[2.8, 2.95, 0.05, 0.2], from_m=0.0, to_m=11.8, color=_P1, top=_P1)],
    roof=dict(overhang_m=0.3, parts=[dict(kind="flat", ridge_m=11.8)])),
    "8.6 x 19.7 m with a cut corner towards the square, flat roof at 11.8 m.",
    "a three-storey commercial block with grey-brown piers and beige panels, a dark glazed ground floor, large blue-tinted "
    "windows above and a flat projecting cornice; bay positions are estimates and the cut corner's own glazing is not modelled.",
    [street_view("Rynek Zygmunta Augusta at 3 Maja", "2024")]))

_G12, _B12 = "#b8b5b2", "#8c4838"
E.append(entry(245471696, "Dom ze schodkowym szczytem, ul. Mostowa 12A", [22.9820450, 53.8452781], dict(
    eave_m=7.6, plinth_m=1.2, ground_m=3.8,
    colors=dict(wall=_G12, side=_G12, trim=_G12, ground=_B12, plinth="#7c3f32", roof="#93402f", gable=_G12, glass="#56606a",
                door="#2e2a28", frame="#5a3526", rail="#2e2a28", chimney="#8c4838", stone="#a9a59c"),
    cornice=dict(height_m=0.25),
    storeys=[dict(sill_m=1.9, height_m=1.6, width_m=1.3, arched=True, bays_t_m=[1.6, 3.2, 9.0, 10.6]),
             dict(sill_m=4.7, height_m=1.5, width_m=1.3, bays_t_m=[1.9, 3.5, 9.0, 10.6])],
    front=dict(bays_t_m=[1.9, 3.5, 9.0, 10.6], doors=[dict(t_m=6.1, width_m=2.0, height_m=2.5, steps=7)],
               balconies=[dict(t_m=6.1, width_m=4.0, level_m=4.5, depth_m=1.1)],
               gables=[dict(t0_m=3.0, t1_m=9.2, eave_m=7.6, peak_m=12.2, kind="stepped", steps=2, plain=True,
                            openings=[dict(width_m=2.6, height_m=1.5, sill_m=4.7)],
                            window=dict(width_m=1.3, height_m=1.0, sill_m=8.3, count=2, spacing_m=2.6))]),
    roof=dict(overhang_m=0.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=11.2)],
              dormers=[dict(t_m=1.6, width_m=1.9, height_m=1.5, up=0.25, kind="gable", color=_G12),
                       dict(t_m=10.5, width_m=1.9, height_m=1.5, up=0.25, kind="gable", color=_G12)])),
    "12.1 x 11.4 m; front edge of the roof reads about 10-11 m, the middle gable about 12 m; eaves (7.6 m) estimated.",
    "grey plaster over a red brick ground floor with arched windows on a high plinth, wide steps to a middle door, a "
    "balcony above it and a tall stepped middle gable with two attic windows, red tile roofs with two dormers; the "
    "sides and back are estimates.",
    [street_view("Mostowa near no. 9", "2024-09")]))

_BL, _BD = "#a5c8ea", "#4f9fe0"
E.append(entry(245474237, "Niebieski dom (Cafe Słodziak), ul. Mostowa 12B", [22.9821952, 53.8453977], dict(
    eave_m=7.0, plinth_m=0.9, ground_m=3.6,
    colors=dict(wall=_BL, side=_BL, trim="#f4f4f0", ground=_BD, plinth="#8f9296", roof="#565a5f", gable=_BL, glass="#6c7c86",
                door="#e9ebec", frame="#f4f4f0", rail="#d9c98c", chimney="#c9c6bd", stone="#8f9296"),
    cornice=dict(height_m=0.25),
    storeys=[dict(sill_m=1.5, height_m=1.8, width_m=1.7, bays_t_m=[1.9, 8.6, 10.3]),
             dict(sill_m=4.3, height_m=1.5, width_m=1.0, surround=True, bays_t_m=[1.3, 2.5, 8.7, 10.0])],
    front=dict(bays_t_m=[1.3, 2.5, 8.7, 10.0], doors=[dict(t_m=5.6, width_m=1.7, height_m=2.4, steps=5)],
               balconies=[dict(t_m=5.6, width_m=3.4, level_m=4.0, depth_m=1.4)],
               gables=[dict(t0_m=3.4, t1_m=10.2, eave_m=7.0, peak_m=12.4, kind="stepped", steps=1, plain=True,
                            openings=[dict(width_m=2.4, height_m=1.7, sill_m=4.3, offset_m=-1.2)],
                            window=dict(width_m=1.2, height_m=1.3, sill_m=7.6, count=2, spacing_m=3.0, arched=True))]),
    blocks=[dict(rect_m=[2.6, 8.6, -2.4, 0.0], from_m=0.0, to_m=0.9, color="#7d8187", top="#8f9296")],
    roof=dict(overhang_m=0.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=12.6)],
              dormers=[dict(t_m=1.9, width_m=2.1, height_m=1.9, up=0.1, kind="gable", color=_BL)])),
    "11.8 x 13.7 m; middle gable about 12.4 m, ridge about 12.6-13 m; eaves (7.0 m) estimated.",
    "sky-blue plaster with a brighter blue ground floor and white surrounds, a middle door on steps with yellow rails, "
    "a round balcony above it, a tall gable with a small stepped top and an arched window, a rounded dormer on the "
    "left and a dark sheet roof; the dormer is drawn gabled, the sides and back are estimates.",
    [own("the blue house on Mostowa from the street"), street_view("Mostowa near no. 9", "2024-09")]))

E.append(_albatros())

# Mostowa 6 (corner of Mlynska): boarded timber shop house with a timber upper storey over the projecting middle.
_M6_TIMBER, _M6_GLASS = "#c0803c", "#4f5b60"
E.append(entry(245166446, "Dom drewniany ze sklepem, ul. Mostowa 6", [22.9813231, 53.8447316], dict(
    eave_m=3.4, plinth_m=0.3,
    colors=dict(wall="#eceae4", trim="#f4f3ee", plinth="#b5b1a8", roof="#8b9094", gable="#eceae4", glass=_M6_GLASS, door="#f2f1ec",
                chimney="#9a4a3a", stone="#a9a59c", rail="#2f2f30"),
    cornice=dict(height_m=0.15),
    storeys=[dict(sill_m=0.8, height_m=1.9, width_m=1.9, bays_t_m=[1.8, 4.9, 10.8])],
    front=dict(doors=[dict(t_m=6.5, width_m=1.0, height_m=2.2, steps=2), dict(t_m=7.9, width_m=0.9, height_m=2.2, steps=2)]),
    walls="timber",
    blocks=[dict(rect_m=[4.1, 8.5, 0.8, 5.4], from_m=3.4, to_m=6.3, color=_M6_TIMBER, top=_M6_TIMBER, pattern="timber"),
            # timber dormers standing out of both end slopes of the main roof, each with a window to the side
            dict(rect_m=[0.5, 3.0, 4.6, 8.6], from_m=3.4, to_m=6.0, color=_M6_TIMBER, top=_M6_TIMBER, pattern="timber"),
            dict(rect_m=[9.5, 12.0, 4.6, 8.6], from_m=3.4, to_m=6.0, color=_M6_TIMBER, top=_M6_TIMBER, pattern="timber"),
            dict(rect_m=[0.44, 0.5, 5.9, 7.3], from_m=4.3, to_m=5.5, color=_M6_GLASS, top=_M6_GLASS),
            dict(rect_m=[12.0, 12.06, 5.9, 7.3], from_m=4.3, to_m=5.5, color=_M6_GLASS, top=_M6_GLASS),
            dict(rect_m=[4.9, 5.7, 0.74, 0.8], from_m=4.3, to_m=5.7, color=_M6_GLASS, top=_M6_GLASS),
            dict(rect_m=[6.9, 7.7, 0.74, 0.8], from_m=4.3, to_m=5.7, color=_M6_GLASS, top=_M6_GLASS),
            dict(rect_m=[3.8, 8.8, 0.04, 0.1], from_m=3.7, to_m=4.6, color="#3a3a3c", top="#3a3a3c"),
            dict(rect_m=[5.2, 7.4, -0.02, 0.04], from_m=3.85, to_m=4.5, color="#f4f4f0", top="#f4f4f0")],
    roof=dict(overhang_m=0.45, parts=[
        dict(rect_m=[0, 12.5, 1.7, 10.2], kind="hip", ridge_m=8.0),
        dict(rect_m=[3.6, 9.0, 0, 3.2], kind="hip", ridge="perpendicular", ridge_m=4.5),
        dict(rect_m=[3.9, 8.7, 0.6, 5.6], kind="hip", ridge="perpendicular", eave_m=6.3, ridge_m=7.8),
        dict(rect_m=[0.3, 3.2, 4.4, 8.8], kind="hip", ridge="parallel", eave_m=6.0, ridge_m=7.2),
        dict(rect_m=[9.3, 12.2, 4.4, 8.8], kind="hip", ridge="parallel", eave_m=6.0, ridge_m=7.2)]),
    chimneys=[dict(t_m=3.2, d_m=6.2, top_m=9.0)]),
    "12.5 m front, 10.2 m deep, the middle 5.4 m stepping 1.7 m forward; main ridge about 8.0 m parallel to the street, eaves about "
    "3.4-4 m, and a raised part about 6.3-7.8 m high over the middle front.",
    "white boarded ground floor with large shop windows and two doors on a step, a low grey sheet roof skirt, an upper storey of "
    "orange-brown boards over the middle with two windows, a balcony with a dark rail and a shop sign, hipped grey sheet roofs and a "
    "brick chimney; timber dormers stand out of both end slopes (pointed out by the project author; their size is an estimate). "
    "Window and door positions are estimates.",
    [{"name": "Google Street View, Mostowa / Mlynska corner, September 2024 (looked at in a browser; visual reference only, not copied)",
      "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Estimated"}]))


def _church_sheets(parts, t0, t1, d0, d1, count, eave, ridge, color):
    """Raised strips of sheet metal with the darker roof showing through at the joints."""
    pitch = (d1 - d0) / count
    for k in range(count):
        # A gable projects 0.25 m past each end of its rectangle in town_house.
        a = d0 + k*pitch
        parts.append(dict(kind="gable", ridge="perpendicular", color=color, overhang_m=0.16,
                          rect_m=[t0, t1, round(a+0.28, 3), round(a+pitch-0.28, 3)],
                          eave_m=round(eave+0.025, 3), ridge_m=round(ridge+0.025, 3)))


# Square sheet-metal caps with a gablet in each slope. Leave a very short ridge so the hip
# has four distinct vertices on both long slopes, even at centimetre precision.
def _church_spire(j, parts, t, d, radius, eave, tip, top, sheet, cross, gablet):
    parts.append(dict(kind="hip", rect_m=[t-radius-0.02, t+radius+0.02, d-radius, d+radius],
                      eave_m=eave, ridge_m=tip, overhang_m=0, color=sheet))
    for ridge in ("parallel", "perpendicular"):
        a, b = radius - 0.015, gablet
        if ridge == "perpendicular":
            a, b = b, a
        parts.append(dict(kind="gable", ridge=ridge, rect_m=[t-a, t+a, d-b, d+b], eave_m=eave,
                          ridge_m=eave+gablet, overhang_m=0.09, color=sheet))
    for side, line, at in (("front", d-radius, t), ("back", d+radius, t), ("left", t-radius, d), ("right", t+radius, d)):
        for k in range(3):
            j.face(side, line, at, gablet*(0.95-0.32*k), eave+0.16*k, eave+0.16*(k+1), "#292927", 0.045, 0.08)
    span = top - tip
    j.block(t-0.06, t+0.06, d-0.06, d+0.06, tip-0.22, top, cross)
    j.block(t-0.32*span, t+0.32*span, d-0.07, d+0.07, top-0.4*span, top-0.4*span+0.13, cross)


def _holy_family():
    # The anchor is in the south forecourt. The broad, polygonal end faces Storczykowa.
    j = _Joinery()
    block, face = j.block, j.face
    buff, ochre, light = "#cfab71", "#ab824f", "#e0c18c"
    sheet, edge, glass, oak = "#354d47", "#263936", "#38424b", "#673b29"
    stone, metal = "#807971", "#e2e1d9"
    parts = []

    def nave(t0, t1, d0, d1, eave, ridge):
        block(t0, t1, d0, d1, 4.6, eave, buff, sheet)
        parts.append(dict(kind="gable", ridge="perpendicular", rect_m=[t0, t1, d0, d1],
                          eave_m=eave, ridge_m=ridge, overhang_m=0.27))

    # One continuous pitch over one plan: the high wall fans out under it, runs straight and returns at 45 degrees to the
    # hipped north end, all at the heights measured there.
    parts.append(dict(kind="hip", ridge="perpendicular", rect_m=[6.23, 26.37, -4.5, 39.2], eave_m=9.91, ridge_m=16.3, overhang_m=0.27,
                      on_walls=True, from_m=4.6, plan_m=[[10.85, 5.85], [21.75, 5.85], [21.75, 18.1], [26.37, 23.85], [26.37, 29.75],
                                                         [19.35, 36.87], [13.25, 36.87], [6.23, 29.75]] + [[6.23, 23.85], [10.85, 18.1]]))
    # A broad light follows the splayed west wall above the three aisle windows.
    for color, a, b, low, out in ((ochre, 0.9, 5.1, 8.2, 0.07), (glass, 1.0, 5.0, 8.29, 0.12)):
        block(6.2, 10.9, 18.0, 23.9, low, 9.56, color)
        j.blocks[-1].update(shape="panel", line_m=[[10.85, 18.1], [6.23, 23.85]][::-1], reach_m=[-0.05, out],
                            outline_m=[[a, low], [b, low], [b, 9.36], [b - 1, 9.56], [a + 1, 9.56], [a, 9.36]])
    parts.extend([
        # Low roof wrapping the aisles and the two oblique porches. The back corner planes cut the hip.
        dict(kind="hip", rect_m=[3.78, 29.72, 19.6, 41], eave_m=4.62, ridge_m=11.15),
        dict(kind="gable", ridge="perpendicular", rect_m=[6.36, 25.82, 6, 25], ridge_m=10.58),
        dict(kind="hip", rect_m=[1.11, 6.62, 21.27, 24.41], eave_m=4.68, ridge_m=5.97),
        dict(kind="hip", rect_m=[25.81, 31.44, 21.97, 25.29], eave_m=4.68, ridge_m=6.03),
        dict(kind="gable", ridge="perpendicular", rect_m=[7.9, 24, 2.13, 6.3], eave_m=5.53, ridge_m=10.51),
        dict(kind="gable", ridge="perpendicular", rect_m=[11.54, 20.15, 0.12, 2.42], ridge_m=7.4)])
    block(7.91, 23.97, 2.15, 6.12, 4.6, 5.53, buff, sheet)
    nave(12.04, 20.66, 2.12, 6.09, 14.49, 17.22)
    _church_sheets(parts, 10.85, 21.75, 6.12, 18.1, 14, 12.83, 16.3, "#405952")
    _church_sheets(parts, 6.36, 25.82, 6.18, 18.2, 14, 4.62, 10.58, "#405952")
    _church_sheets(parts, 6.23, 26.37, 23.88, 29.5, 7, 9.91, 16.3, "#405952")

    # Segmental clerestory lights, the broad middle one flanked by narrower lights.
    def light_arch(side, line, at, width, sill, head):
        face(side, line, at, width+0.18, sill-0.09, head-0.09, ochre, 0.06, 0.09)
        face(side, line, at, width, sill, head-0.22, glass, 0.09, 0.05)
        for k, factor in enumerate((0.88, 0.57)):
            face(side, line, at, width*factor, head-0.22+k*0.11, head-0.11+k*0.11, glass, 0.09, 0.1)
        face(side, line, at, width+0.26, sill-0.12, sill-0.05, light, 0.14, 0.16)

    for side, line in (("left", 10.85), ("right", 21.75)):
        for d, w in ((8.55, 1.05), (11.94, 2.25), (15.36, 1.05)):
            light_arch(side, line, d, w, 8.32, 9.58)
    light_arch("right", 26.37, 27.6, 2.6, 7.4, 9.04)
    light_arch("back", 36.87, 16.3, 3.1, 7.56, 9.26)
    light_arch("front", 2.12, 16.35, 3.35, 10.65, 14.08)
    # Open bell-cote straddling the junction of the two southern ridges.
    for t in (15.62, 16.84):
        block(t, t+0.33, 5.44, 6.42, 16.36, 19.35, buff)
    block(15.62, 17.17, 5.44, 6.42, 19.17, 19.35, light)
    parts.append(dict(kind="gable", ridge="perpendicular", rect_m=[15.62, 17.17, 5.44, 6.42],
                      eave_m=19.35, ridge_m=19.8, overhang_m=0.09))
    block(16.35, 16.44, 5.9, 5.99, 19.7, 21.25, edge)
    block(15.91, 16.88, 5.9, 5.99, 20.67, 20.76, edge)

    # Pełnikowa tower. The arched portal below the shaft belongs to the mapped west wall.
    t, d, r = 5.87, 27.72, 2.43
    block(t-r, t+r, d-r, d+r, 4.52, 18.7, buff)
    # Double-leaf joinery under the arch, with a glazed fanlight and stone threshold.
    face("left", 2.88, d, 0.05, 0.51, 3.04, "#40291e", 0.19, 0.22)
    face("left", 2.88, d, 1.77, 2.94, 3.12, "#40291e", 0.19, 0.22)
    for k, w in enumerate((1.68, 1.47, 1.16, 0.72)):
        face("left", 2.88, d, w, 3.12+k*0.16, 3.28+k*0.16, glass, 0.18, 0.22)
    block(2.55, 2.95, d-1.42, d+1.42, 0.02, 0.51, stone)
    for side, line, at in (("left", t-r, d), ("right", t+r, d), ("front", d-r, t), ("back", d+r, t)):
        for y in (5.03, 8.04, 11.02, 14.0, 16.93):
            if (side == "right" and y < 11) or (side in ("front", "back") and y < 8):
                continue
            louvre = y > 16
            j.window(side, line, at, 1.03, y, y+1.42, ochre, "#282720" if louvre else glass,
                     panes=1, transom=None)
            if louvre:
                for k in range(5):
                    face(side, line, at, 1.03, y+0.16+0.25*k, y+0.22+0.25*k, "#484438", 0.16)
    for width, y, h, color in ((2.54, 7.35, 0.1, light), (2.62, 18.56, 0.16, ochre),
                               (2.75, 18.72, 0.14, light), (2.93, 18.86, 0.18, edge)):
        block(t-width, t+width, d-width, d+width, y, y+h, color)
    _church_spire(j, parts, t, d, 2.54, 19.04, 25.5, 28, sheet, metal, 0.99)

    # The porch hoods straddle the oblique edges. The corners below clip the roof just
    # outside the OSM polygon, leaving those edges to carry the windows and doors.
    for t, d, slope in ((6.69, 35.88, 1.36), (24.75, 36.21, -1.025)):
        for k in range(-5, 6):
            x, z = t+0.23*k, d+0.23*k*slope
            high = 6.16-0.21*abs(k)
            block(x-0.12, x+0.12, z-0.32, z+1.18, 4.16, high, buff)
            block(x-0.12, x+0.12, z-0.5, z+1.32, high, high+0.14, sheet)
    west = [4.11, 8.47, 10.74, 12.45, 14.83, 17.22, 19.32, 21.43, 32.45, 34.14, 37.62, 39.31]
    east = [4.08, 8.47, 10.74, 12.45, 14.83, 17.05, 19.5, 21.88, 26.85, 28.63, 30.34, 33.08, 34.65, 37.77, 39.34]

    return dict(frame_turn_deg=-21.35, eave_m=4.62, plinth_m=0.49,
        colors=dict(wall=buff, roof=sheet, plinth="#59544a", trim=ochre, glass=glass, door=oak, stone=stone,
                    frame="#453a2e", gable=buff),
        cornice=dict(height_m=0.13),
        storeys=[dict(sill_m=1.62, height_m=2.15, width_m=1.02, arched=True, bars=False)],
        front=dict(bays_t_m=[9.87, 22.09]),
        facades=dict(left=dict(bays_m=[round(40.98-d, 2) for d in west],
                               doors=[dict(t_m=13.26, width_m=1.88, height_m=3.36, steps=3, arched=True),
                                      dict(t_m=5.1, width_m=1.5, height_m=2.43, steps=9)]),
                     right=dict(bays_m=east, doors=[dict(t_m=36.21, width_m=1.5, height_m=2.43, steps=9)]),
                     back=dict(bays_m=[14.18, 17.03, 19.88])),
        corners=[dict(at="back-left", size_m=10.38), dict(at="back-right", size_m=12.24)],
        roof=dict(overhang_m=0.3, parts=parts), blocks=j.blocks)


E.append(entry(245960751, "Kościół pw. Świętej Rodziny, ul. Storczykowa 44", [22.98229, 53.83498],
    _holy_family(),
    "32.5 × 41 m envelope on the nave axes. Aisle eaves about 4.6 m, rising to 6.6-7.3 m at the upper walls. "
    "Nave eaves about 12.8 m, falling to 10 m at the broad end, ridge 16.3 m, raised south ridge 17.2 m "
    "with a 19.8 m peak. West tower centred near (5.9, 27.7) m, eaves about 19 m, highest return 28 m.",
    "Buff brick, dark green sheet roofs, round-headed lower windows, segmental upper lights, stepped porches, "
    "arched tower entrance, four levels of windows below the belfry, gablets and two crosses. The spire-to-cross "
    "junction at 25.5 m and the small cross above the open ridge bell-cote are estimates. The upper walls and "
    "porch hoods are stepped and the sheet seams shown only on the long slopes. South openings "
    "are uncertain behind scaffolding and the former timber chapel.",
    [photo("Augustów, Kościół pw. Świętej Rodziny 7.jpg", "Eszcze", "CC BY-SA 3.0", "2013-11-03"),
     photo("Augustów, Kościół pw. Świętej Rodziny.JPG", "Gettyng", "CC BY-SA 3.0", "2013-11-01"),
     *[photo(f"Augustów, kościół pw. Świętej Rodziny {n}.JPG", "Platanacero", "Public domain", "2009-10-02")
       for n in (1, 2, 4, 5)]]))


# At St John's the OSM line between the church and presbytery runs through the nave.
# Keep the main roof in one piece. In the parallel presbytery frame add 9.32 to t and
# subtract 0.02 from d. Both halves use the same point on the nave floor for ground level.
def _st_john():
    j, p = _Joinery(), _Joinery()
    block, face = j.block, j.face
    brick, reveal = "#ac5e44", "#783e31"
    tile, zinc, glass, bar = "#77372f", "#423c3b", "#58636b", "#483c36"
    stone, oak, silver = "#cabda4", "#754025", "#edece4"
    colors = dict(wall=brick, roof=tile, trim=reveal, plinth=stone, frame=bar, glass=glass, door=oak, stone="#aba090")
    # The long low slopes meet a strip of clerestory. The higher front pair dies into
    # the tower. The upper roof turns into a hip just above the presbytery.
    parts = [
        dict(kind="hip", ridge="perpendicular", rect_m=[-0.58, 7.88, 6.7, 29.05], eave_m=14.32, ridge_m=18.2),
        dict(kind="gable", ridge="perpendicular", rect_m=[-6.64, 13.82, 3.75, 27.42], eave_m=6.08, ridge_m=15.48),
        dict(kind="gable", ridge="perpendicular", rect_m=[-6.61, 13.81, 3.75, 10.77], eave_m=8.7, ridge_m=18.31),
        dict(kind="gable", ridge="perpendicular", rect_m=[-6.65, 13.85, 0.08, 4.65], eave_m=6.07, ridge_m=15.92)]
    block(-0.58, 7.88, 7.3, 28.88, 6.03, 14.32, brick, tile)
    block(-6.61, 13.81, 3.75, 10.77, 6.04, 8.7, brick, tile)
    _church_sheets(parts, -6.64, 13.82, 11.02, 25.47, 18, 6.08, 15.48, "#884237")
    _church_sheets(parts, -0.58, 7.88, 10.4, 24.65, 18, 14.32, 18.2, "#884237")
    _church_sheets(parts, -6.61, 13.81, 3.85, 10.68, 9, 8.7, 18.31, "#884237")

    # Six leaded lights in octagonal surrounds on each side.
    for side, line in (("left", -0.58), ("right", 7.88)):
        for k in range(6):
            d = 12.45 + 2.56*k
            for r, tint, out in ((0.91, reveal, 0.075), (0.79, glass, 0.11)):
                for a, b, w in ((-1, -0.73, 0.56), (-0.73, -0.46, 0.84), (-0.46, 0.46, 1),
                                (0.46, 0.73, 0.84), (0.73, 1, 0.56)):
                    face(side, line, d, 2*r*w, 12.92+a*r, 12.92+b*r, tint, out, out+0.01)
            face(side, line, d, 0.05, 12.13, 13.71, stone, 0.14)
            face(side, line, d, 1.58, 12.9, 12.95, stone, 0.14)
        face(side, line, 19.8, 17.98, 14.12, 14.26, reveal, 0.13, 0.16)

    # The end wall folds inwards behind the white cross. Vertical ribs follow the
    # pitch and frame a double-leaf door under a low metal canopy.
    block(-0.88, 7.64, 0.08, 1.46, 4.8, 6.07, brick)
    block(-0.88, 7.64, 0.07, 1.46, -0.25, 1.18, stone)
    for sign in (-1, 1):
        for k in range(6):
            t = 3.6 + sign*(1.46+0.48*k)
            face("front", 1.42, t, 0.49, 0.94, 4.84, brick, 0.25+0.23*k, 0.38+0.23*k)
            t = 3.6 + sign*(1.22+0.5*k)
            face("front", 0.08, t, 0.44, 4.81, 14.67-0.49*k, brick, 0.16+0.14*k, 0.28+0.14*k)
            face("front", 0.08, t-sign*0.19, 0.055, 4.84, 14.62-0.49*k, reveal, 0.18+0.14*k)
    face("front", 0.08, 3.6, 2.15, 4.83, 14.51, reveal, 0.06, 0.09)
    face("front", 1.37, 3.6, 2.33, 1.24, 4.21, bar, 0.14, 0.14)
    for t in (3.08, 4.12):
        face("front", 1.37, t, 1.01, 1.25, 4.08, oak, 0.18)
    for k in range(3):
        block(2.07-0.18*k, 5.13+0.18*k, -0.35-0.32*k, 1.4, 0.05, 1.28-0.16*k, "#a69a87")
    block(-0.65, 7.85, -1.87, 0.17, 4.64, 4.85, zinc)
    parts.append(dict(kind="hip", rect_m=[-0.65, 7.85, -1.87, 0.17], color=zinc,
                      eave_m=4.85, ridge_m=5.34, overhang_m=0.1))
    for width, out, tint in ((1.14, 0.97, "#bdbbb5"), (0.88, 1.05, silver)):
        face("front", 0.08, 3.6, width, 5.28, 11.55, tint, out, out-0.01)
        face("front", 0.08, 3.6, width+3.03, 9.49-width/2, 9.49+width/2, tint, out+0.01, out)

    # Lower belfry with a pointed recess on each face, then a smaller lantern with
    # three tiers of paired louvres. Both shafts have projecting central panels.
    t, d = 3.6, 7.21
    vent = "#302829"
    for r, depth, width, bottom, top, levels in (
        (3.25, 2.74, 2.43, 12.85, 21.64, (15.27, 18.29)),
        (1.59, 1.52, 1.98, 22.25, 30.52, (23.19, 25.71, 28.24))):
        block(t-r, t+r, d-depth, d+depth, bottom, top, brick, zinc)
        for side, line, at in (("front", d-depth, t), ("back", d+depth, t), ("left", t-r, d), ("right", t+r, d)):
            face(side, line, at, width, bottom, top-0.16, brick, 0.26, 0.29)
            for y in levels:
                if y < 16 and side in ("front", "back"):
                    continue
                j.window(side, line, at, 1.31, y, y+1.93, reveal, vent, transom=None, out=0.31)
            if r > 2:
                for k, w in enumerate((1.14, 0.82, 0.48, 0.16)):
                    face(side, line, at, w, 20.22+0.14*k, 20.36+0.14*k, vent, 0.34, 0.09)
    block(-0.52, 7.72, 3.96, 10.46, 21.49, 21.68, zinc)
    parts.append(dict(kind="hip", rect_m=[-0.52, 7.72, 3.96, 10.46], color=zinc,
                      eave_m=21.68, ridge_m=23.65, overhang_m=0.13))
    block(1.37, 5.83, 5.02, 9.4, 30.43, 30.63, zinc)
    _church_spire(j, parts, t, d, 2.18, 30.63, 35.99, 37.9, zinc, silver, 1.08)

    # The projecting side entrances have canted cheeks, a notched parapet and a
    # hipped door hood. Keep the low openings and stairs on the actual OSM edges.
    rear = [dict(kind="hip", rect_m=[0.25, 25.56, 25.54, 35.17], eave_m=6.08, ridge_m=10.16),
            dict(kind="hip", ridge="perpendicular", rect_m=[9.91, 16.06, 28.1, 37.39], eave_m=6.11, ridge_m=10.14),
            dict(kind="gable", ridge="perpendicular", rect_m=[9.27, 16.7, 27.1, 31.52], eave_m=9.9, ridge_m=13.45)]
    p.block(9.27, 16.7, 27.1, 31.52, 6, 9.9, brick, tile)
    for wing, roofs, side, line, mid, sign in ((j, parts, "right", 16.4, 7.07, 1),
                                                (p, rear, "left", 0.06, 7.51, -1)):
        def span(a, b):
            return sorted((line + sign*a, line + sign*b))

        wing.block(*span(-3.3, 0), mid-2.11, mid+2.11, 6.03, 9.17, brick, tile)
        roofs.append(dict(kind="gable", rect_m=[*span(-5.4, 0), mid-2.12, mid+2.12],
                          eave_m=9.17, ridge_m=10.14, overhang_m=0.1))
        wing.window(side, line, mid, 1.47, 6.03, 7.9, bar, glass, panes=3, transom=0.5)
        for offset in (-1.61, 1.61):
            wing.window(side, line, mid+offset, 0.69, 2.4, 4.12, bar, glass)
        for s in (-1, 1):
            for k in range(8):
                wing.block(*span(0.3*k, 0.3*k+0.32), mid+s*1.76-0.11, mid+s*1.76+0.11,
                           0.06, 2.12-0.17*k, brick, tile)
            for k in range(5):
                wing.face(side, line, mid+s*(1.96-0.32*k), 0.33, 8.86, 9.62+0.42*k, brick, 0.29, 0.48)
        wing.block(*span(-0.15, 1.29), mid-1.93, mid+1.93, 4.61, 4.84, zinc)
        roofs.append(dict(kind="hip", ridge="perpendicular", rect_m=[*span(-0.15, 1.29), mid-1.93, mid+1.93],
                          color=zinc, eave_m=4.84, ridge_m=5.39, overhang_m=0.09))

    # Transverse presbytery range. Three large lights and a pointed attic window
    # beneath the gable on the photographed return, repeated on the far end.
    for side, line, sign in (("left", 0.21, -1), ("right", 25.59, 1)):
        for d in (27.55, 29.95, 32.35):
            p.window(side, line, d, 1.12, 3.08, 4.85, bar, glass, panes=3, out=0.15)
        a, b = sorted((line, line-3.1*sign))
        p.block(a, b, 27.03, 32.87, 6.06, 7.95, brick, tile)
        rear.append(dict(kind="gable", rect_m=[a, b, 27.03, 32.87], eave_m=7.95, ridge_m=9.55))
        for s in (-1, 1):
            for k in range(6):
                p.face(side, line, 29.95+s*(2.65-0.4*k), 0.41, 7.8, 8.19+0.44*k, brick, 0.27, 0.32)
        p.window(side, line, 29.95, 1.02, 7.06, 8.45, bar, glass)
        for k, w in enumerate((0.85, 0.51, 0.17)):
            p.face(side, line, 29.95, w, 8.45+0.16*k, 8.61+0.16*k, glass, 0.14, 0.16)
        p.block(a+0.53, a+1.17, 31.36, 32.07, 7.19, 10.02, brick, zinc)
    for t in (3.3, 5.18, 7.06, 18.39, 20.27, 22.15):
        p.window("back", 35.23 if t < 9 else 35.05, t, 0.98, 0.38, 1.31, bar, glass, out=0.15)

    def aisle(bays, door):
        return dict(bays_m=bays, storeys=[dict(sill_m=3.02, height_m=1.86, width_m=0.96)],
                    doors=[dict(t_m=door, width_m=1.55, height_m=2.84, steps=9)])

    common = dict(eave_m=6.08, plinth_m=1.64, colors=colors, cornice=dict(height_m=0.16),
                  storeys=[dict(sill_m=3.04, height_m=1.84, width_m=1.04)], front=dict(bays_t_m=[]))
    church = dict(common, frame_turn_deg=2, blank=["left", "back"],
                  facades=dict(right=aisle([2.41, 14.26, 19.21, 24.14], 7.07)),
                  roof=dict(overhang_m=0.24, parts=parts), blocks=j.blocks)
    presbytery = dict(common, frame_turn_deg=-0.766, blank=["right"],
                      facades=dict(left=aisle([35.03, 22.87, 17.97, 13.05], 29.91),
                                   back=dict(bays_m=[3.47, 5.35, 7.23, 12.64, 18.56, 20.44, 22.32])),
                      roof=dict(overhang_m=0.24, parts=rear), blocks=p.blocks)
    return church, presbytery


_JAN, _PLEBANIA = _st_john()
_JAN_VIEWS = [photo(f"Augustów, kościół pw. Św. Jana Chrzciciela {n}.JPG", "Platanacero", "Public domain", "2009-10-04")
              for n in range(1, 7)]
E.append(entry(1414649447, "Kościół pw. św. Jana Chrzciciela, al. Jana Pawła II 14", [22.9627525, 53.8528762],
    _JAN,
    "The nave crosses the boundary with way 244227221. Across both ways the aisles span about 20.5 m, "
    "25.7 m at the porches. Eaves about 6.1 and 14.3 m, front gable about 15.9 m, side porches 11.2 m, "
    "nave ridge 18.2 m. Tower centred at (3.6, 7.2) m, roof skirts about 21.7 and 30.6 m, peak 37.9 m.",
    "Red brick over pale stone, dark red sheet roofs, six octagonal clerestory lights on each side, projecting "
    "side entrances, ribbed front with a pale cross and metal hood, two stages of louvres and a pointed cap. "
    "The cross starts at an estimated 36 m. The octagons and pointed openings are stepped, the porch cheeks "
    "simplified. Sheet seams are shown on the long slopes. Banners and freestanding crosses are omitted.",
    _JAN_VIEWS))
E.append(entry(244227221, "Plebania i lewa nawa kościoła św. Jana Chrzciciela", [22.9628095, 53.8529366],
    _PLEBANIA,
    "The other part of the continuous church footprint. Left side porch about 11 m high. Rear range about "
    "25.4 × 9.6 m, with a central projection of 2.3 m, eaves about 6 m, transverse ridge 10.2 m and the "
    "central return rising to about 13.4 m. The adjoining nave roof is drawn with way 1414649447.",
    "The same red brick, stone basement, dark sheet roofs, left entrance and the gabled end rooms with gridded "
    "windows. Estimated proportions, repeated far-side details, basement lights and the central rear projection, "
    "which is only partly visible in the photographs.",
    _JAN_VIEWS[:5]))
for _part in E[-2:]:
    _part["sources"][0] = _ne_sheet("N-34-82-B-d-4-3", 1696251)
    _part["ground_anchor"] = dict(location=[22.9634138, 53.8526975], offset_m=0)

# Former barracks no. 1 (os. Bema): long timber block between three red brick bays, front to the estate yard (east).
def _barracks_1():
    board, brick, brown, glass, white = "#cba24a", "#a5553c", "#7a4632", "#4d595e", "#f1efe8"
    B = []
    def blk(t0, t1, d0, d1, low, high, color, pattern=None, top=None):
        b = dict(rect_m=[round(v, 2) for v in (t0, t1, d0, d1)], from_m=low, to_m=high, color=color, top=top or color)
        if pattern: b["pattern"] = pattern
        B.append(b)
    def bay(c, half, top, steps):               # a brick bay standing 0.5 m proud of the boards, with a stepped parapet
        blk(c - half, c + half, -0.5, 1.0, 0.0, top, brick, "brick")
        for k in range(1, steps + 1):
            blk(c - half + 0.7 * k, c + half - 0.7 * k, -0.5, 0.6, top, top + 0.45 * k, brick, "brick")
        for x in (c - half, c + half):          # corner piers
            blk(x - 0.25, x + 0.25, -0.62, -0.5, 0.0, top + 0.25, brick, "brick")
        blk(c - half - 0.1, c + half + 0.1, -0.6, -0.5, 4.3, 4.55, "#8c4632")
    bay(17.45, 2.9, 11.4, 2)
    blk(16.3, 18.6, -0.56, -0.5, 4.9, 9.9, white); blk(16.5, 18.4, -0.6, -0.56, 5.1, 9.7, glass)       # tall window
    blk(16.75, 18.15, -0.56, -0.5, 0.2, 3.3, white); blk(16.9, 18.0, -0.6, -0.56, 0.2, 3.1, "#5a3324")  # door
    for c in (5.2, 29.7):
        bay(c, 2.1, 10.2, 1)
        for low in (1.4, 5.3):
            blk(c - 0.75, c + 0.75, -0.56, -0.5, low - 0.15, low + 2.05, white)
            blk(c - 0.6, c + 0.6, -0.6, -0.56, low, low + 1.9, glass)
    for t in (0.12, 3.0, 7.4, 9.9, 12.2, 14.4, 20.5, 22.7, 25.0, 27.5, 31.9, 34.78):                    # upright trim boards
        blk(t - 0.09, t + 0.09, -0.07, 0.0, 0.6, 8.2, brown)
    for low in (0.5, 4.25, 8.05):                                                                       # horizontal rails
        for a, b in ((0.0, 3.1), (7.3, 14.55), (20.35, 27.6), (31.8, 34.9)):
            blk(a, b, -0.08, 0.0, low, low + 0.16, brown)
    windows = [1.55, 8.65, 11.05, 13.3, 21.6, 23.85, 26.25, 33.35]
    return dict(
        eave_m=8.3, plinth_m=0.5, walls="timber",
        colors=dict(wall=board, trim=brown, plinth="#8f5a48", roof="#6b6866", gable=board, glass=glass, door="#5a3324", frame=white,
                    chimney="#9a4a3a", stone="#8f8b84"),
        cornice=dict(height_m=0.25),
        storeys=[dict(sill_m=1.4, height_m=1.9, width_m=1.1, surround=True, bays_t_m=windows),
                 dict(sill_m=5.3, height_m=1.9, width_m=1.1, surround=True, bays_t_m=windows)],
        facades=dict(back=dict(bays_m=[2.0, 5.0, 8.0, 11.0, 14.0, 17.5, 21.0, 24.0, 27.0, 30.0, 33.0]),
                     left=dict(bays_m=[3.3, 6.7, 10.0]), right=dict(bays_m=[3.3, 6.7, 10.0])),
        blocks=B, roof=dict(overhang_m=0.5, parts=[dict(kind="hip", ridge_m=11.0)]),
        chimneys=[dict(t_m=t, d_m=6.6, top_m=12.3) for t in (3.5, 10.5, 24.5, 31.5)])

E.append(entry(245272682, "Dawne koszary (drewniano-ceglane), ul. 1 Pułku Ułanów Krechowieckich 1", [23.00556, 53.85863], _barracks_1(),
    "34.9 m long, 13.3 m deep; roof edge about 8.7-9.3 m and ridge about 10.8-11 m along the building; three raised parts on the "
    "long axis at about 5, 17.5 and 30 m reaching 12-13 m.",
    "yellow-ochre horizontal boards with brown upright and horizontal trim between three red brick bays: the middle one with a tall "
    "round-headed window (drawn square-headed) and a stepped parapet, the two outer ones lower; white window frames, brick chimneys, "
    "a low hipped roof. The view is from 2012; window counts, the bay widths and the back and end walls are estimates.",
    [{"name": "Google Street View inside the former barracks estate, 2012 (looked at in a browser; visual reference only, not copied)",
      "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2012", "status": "Estimated"}]))

# Studzieniczna. Both footprints fall on the same sheet east of the town centre.
_STUDZIENICZNA = _ne_sheet("N-34-83-A-c-4-2", 1696263)


def _studzieniczna_church():
    j = _Joinery()
    block, face = j.block, j.face
    boards, oak, trim, dark = "#a65d3e", "#703e2d", "#513329", "#321f1b"
    sheet, joint, zinc = "#815358", "#633e40", "#57565a"
    glass, lead, stone = "#41484a", "#c3baa5", "#88837a"
    centre = 6.32

    # The eave steps up at the chancel, with virtually no change of pitch or ridge level.
    # Keep the tall prism on the actual three-sided east end. The broad nave and the two
    # low rooms in its rear corners occupy the rest of the mapped outline.
    annexes = [dict(rect_m=[-1, 14, -1, 15.94], height_m=5.48)]
    parts = [dict(kind="gable", ridge="perpendicular", rect_m=[0.05, 12.69, 0, 15.94],
                  eave_m=5.48, ridge_m=10.32, color=joint),
             dict(kind="hip", ridge="perpendicular", rect_m=[2.65, 10.09, 12, 27.36],
                  eave_m=7.46, ridge_m=10.32)]
    _church_sheets(parts, 0.05, 12.69, -0.15, 16.09, 22, 5.48, 10.32, sheet)
    _church_sheets(parts, 2.65, 10.09, 16.21, 23.54, 10, 7.46, 10.32, "#895a5c")
    for side, line, end, mid, span, hip in (
            ("left", 0, 19.93, 1.33, [-1, 2.65], [0.07, 5.23]),
            ("right", 12.64, 19.72, 11.37, [10.09, 14], [7.64, 12.54])):
        # Overlap the nave cut slightly so no sliver of full-height wall survives at the join.
        annexes.append(dict(rect_m=[*span, 15.91, 20.05], height_m=3.63))
        # Only the outer half of each hip shows below the high wall.
        parts.append(dict(kind="hip", ridge="perpendicular", rect_m=[*hip, 12.9, end],
                          eave_m=3.63, ridge_m=6.47, overhang_m=0.04))
        face(side, line, end-1.98, 3.98, -0.4, 0.28, trim, 0.065, 0.09)
        face(side, line, end-1.98, 3.98, 3.49, 3.63, joint, 0.14, 0.16)
        j.window(side, line, 17.83, 0.91, 1.35, 2.55, trim, glass)
        face("back", end, mid, 1.12, 0.23, 2.52, trim, 0.08, 0.15)
        face("back", end, mid, 0.96, 0.23, 2.42, oak, 0.11)

    # Dark cover boards, small hoods over the divided lights and a doorway in each long wall.
    def light(side, line, at, sill, high, width):
        j.window(side, line, at, width, sill, high, trim, glass, transom=None)
        for s in (-1, 1):
            face(side, line, at+s*width/4, 0.034, sill, high, lead, 0.15)
        for k in range(1, 4):
            y = sill + (high-sill)*k/4
            face(side, line, at, width, y-0.017, y+0.017, lead, 0.155)
        face(side, line, at, width+0.32, sill-0.12, sill-0.04, dark, 0.2, 0.21)
        for k in range(3):
            face(side, line, at, (width+0.34)*(1-0.32*k), high+0.06+0.06*k, high+0.12+0.06*k, trim, 0.19, 0.2)

    for side, line in (("left", 0), ("right", 12.64)):
        face(side, line, 7.97, 15.94, -0.45, 0.28, trim, 0.07, 0.1)
        face(side, line, 7.97, 15.94, 5.32, 5.48, joint, 0.16, 0.19)
        for d in (0.09, 3.92, 7.96, 11.96, 15.87, 19.61):
            face(side, line, d, 0.15, 0.26, 5.36 if d < 16 else 3.54, oak, 0.095, 0.13)
        for d in (5.72, 10.31):
            light(side, line, d, 2.57, 4.52, 1.13)
        face(side, line, 8.86, 1.41, 0.27, 2.61, trim, 0.1, 0.12)
        face(side, line, 8.86, 1.19, 0.27, 2.49, dark, 0.13)
        face(side, line, 8.86, 1.78, -0.28, 0.31, stone, 0.52, 0.56)
    for t, d in ((2.69, 25.02), (5.14, 27.32), (7.85, 27.35), (10.08, 24.93)):
        block(t-0.09, t+0.09, d-0.09, d+0.09, 0.24, 7.37, oak)

    face("front", 0, centre, 12.64, -0.4, 0.27, trim, 0.07, 0.09)
    face("front", 0, centre, 10.18, 6.36, 6.49, trim, 0.13, 0.14)
    for t in (0.09, 3.18, 9.46, 12.55):
        face("front", 0, t, 0.15, 0.26, 5.42 if abs(t-centre) > 5 else 6.39, oak, 0.09, 0.12)
    for t in (4.02, 8.62):
        light("front", 0, t, 4.07, 5.29, 1.02)
    # The porch projects beyond the footprint. Panelled leaves and a broad stone landing.
    face("front", -1.19, centre, 4.51, 3.15, 3.31, trim, 0.22, 0.29)
    for s in (-1, 1):
        face("front", -1.19, centre+s*2.08, 0.14, 0.24, 3.19, trim, 0.08, 0.12)
        for k in range(2):
            for h in range(4):
                y = 0.48+0.62*h
                face("front", -1.19, centre+s*(0.27+0.51*k), 0.42, y, y+0.51, "#563326", 0.12)
    for k in range(2):
        block(4.24-0.19*k, 8.4+0.19*k, -1.91-0.34*k, -1.17, -0.28, 0.35-0.15*k, stone)
    # A handrail runs along the right side of the entrance landing.
    for d in (-1.43, -2.13):
        block(8.13, 8.19, d-0.03, d+0.03, 0.18, 1.17, lead, shape="column")
    for y in (0.95, 1.16):
        block(8.13, 8.19, -2.16, -1.4, y, y+0.055, lead)

    # A square boarded base, low metal skirt and narrower drum under a grey pointed cap.
    # The separate belfry visible to the right in the front view is outside this way.
    t, d = centre, 1.86
    block(t-1.44, t+1.44, 0.38, 3.34, 9.06, 10.59, oak, zinc)
    j.blocks[-1]["pattern"] = "timber"
    parts.append(dict(kind="hip", ridge="perpendicular", rect_m=[t-1.44, t+1.44, 0.38, 3.34],
                      eave_m=10.59, ridge_m=11.38, overhang_m=0.11, color=zinc))
    block(t-1.16, t+1.16, d-1.16, d+1.16, 10.66, 12.09, "#85503a", shape="column")
    j.blocks[-1]["pattern"] = "timber"
    parts.append(dict(kind="hip", rect_m=[t-1.36, t+1.36, d-1.34, d+1.34],
                      eave_m=12.09, ridge_m=14.03, overhang_m=0, color=zinc))
    block(t-0.095, t+0.095, d-0.095, d+0.095, 13.99, 14.19, trim, shape="sphere")
    block(t-0.042, t+0.042, d-0.042, d+0.042, 14.12, 15.13, dark)
    block(t-0.42, t+0.42, d-0.047, d+0.047, 14.67, 14.75, dark)
    block(t-0.115, t+0.115, d-0.115, d+0.115, 14.6, 14.83, zinc, shape="sphere")

    return dict(eave_m=7.46, plinth_m=0.27, walls="timber",
        colors=dict(wall=boards, trim=trim, roof=sheet, plinth=trim, gable="#ae6748", glass=glass,
                    frame=lead, door=dark, stone=stone),
        cornice=dict(height_m=0.15), annexes=annexes,
        storeys=[dict(sill_m=3.12, height_m=1.97, width_m=1.21)],
        front=dict(bays_t_m=[], doors=[dict(t_m=centre, width_m=2.12, height_m=2.61, steps=2)],
                   gables=[dict(t0_m=4.17, t1_m=8.47, projection_m=1.19, eave_m=3.29, peak_m=5.18,
                                roof_color=joint, plain=True, trim=False)]),
        facades=dict(left=dict(bays_m=[4.89]), right=dict(bays_m=[22.46])), blank=["back"],
        corners=[dict(at="back-left", size_m=4.99), dict(at="back-right", size_m=4.73)],
        roof=dict(overhang_m=0.29, parts=parts), blocks=j.blocks)


E.append(entry(243385804, "Kościół pw. Matki Bożej Szkaplerznej, ul. Studzieniczna 10", [23.0935657, 53.8589768],
    _studzieniczna_church(),
    "About 12.6 × 27.4 m overall. Nave eaves about 5.5 m, ridge 10.1–10.5 m continuing over the narrower "
    "chancel with eaves about 7.4 m. Two lower roofs from d=16 m with outer eaves about 3.6 m. Porch roof "
    "about 3.3–5.1 m. Highest turret sample 14.03 m near (6.2, 1.9) m.",
    "Reddish boards, dark uprights, two high front windows, gabled porch with panelled doors, muted red sheet "
    "roof, timber drum and grey cap. The timber pattern simplifies the upright boards and diagonal gable boarding. "
    "Estimated window and handrail positions, repeated far-side details, roof junctions, drum proportions and "
    "iron cross to 15.13 m. A square hip approximates the faceted cap. The detached bell tower is a separate building.",
    [photo("3 Studzieniczna 02.jpg", "Marek and Ewa Wojciechowscy", "CC BY-SA 3.0", "2003"),
     photo("Augustów - Studzieniczna kościół M.B. Szkaplerznej.JPG", "Andwieczor", WITIA, "2012-08-22"),
     *[photo(f"Kościół Matki Bożej Szkaplerznej w Studzienicznej ({n}).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12")
       for n in (1, 6)]]))
E[-1]["sources"][0] = _STUDZIENICZNA


def _studzieniczna_chapel():
    from math import sqrt

    j = _Joinery()
    block, face = j.block, j.face
    pink, recess, ivory, shade = "#eeefef", "#dfe2e3", "#f8f8f4", "#cfd1d0"  # white since the last repainting (panoramas of 2017, 2021)
    slate, zinc, glass, door = "#45494b", "#626869", "#596167", "#332922"
    stone, base, bronze = "#958d81", "#ac9b86", "#493e32"
    mid, front = 5.71, -0.08

    # The long uninterrupted edge faces the SW forecourt. The nearest named road would
    # put the entrance on the next face. Cut the four diagonals between the projecting
    # piers, dress each as a facade, then put the eight square piers back on their returns.
    def bay(at, width):
        # A plastered blind arch occupies the lower opening. Only the upper one is glazed.
        return dict(bays_m=[at], doors=[dict(t_m=at, width_m=width, height_m=4.53, arched=True, color=recess)],
                    storeys=[dict(sill_m=0.68, width_m=width, height_m=3.85, arched=True),
                             dict(sill_m=5.59, width_m=width, height_m=2.84, arched=True)])

    corners = [dict(at=corner, size_m=size, **bay(at, 1.26)) for corner, size, at in (
        ("front-left", 3.65, 2.57), ("front-right", 3.73, 2.57),
        ("back-left", 3.69, 2.52), ("back-right", 3.64, 2.56))]
    facades = dict(left=bay(5.74, 2.11), right=bay(5.74, 2.11), back=bay(5.76, 2.11))
    for side, line, at, piers in (("front", front, mid, (2.86, 8.56)), ("back", 11.53, 5.76, (2.94, 8.57)),
                                  ("left", 0.02, 5.78, (3.03, 8.55)), ("right", 11.52, 5.73, (2.96, 8.52))):
        for x in piers:
            face(side, line, x, 1.29, -1.5, 0.63, base, 0.04, 1.51)
            face(side, line, x, 1.29, 0.63, 10.64, pink, 0.02, 1.49)
            # Stepped plinth and impost, tall narrow shaft and paired scrolls on the capital.
            for w, lo, hi, out in ((0.95, 0.63, 1.06, 0.19), (0.82, 1.06, 3.69, 0.14),
                                   (0.91, 3.69, 3.86, 0.2), (0.79, 3.86, 4.03, 0.17),
                                   (0.65, 4.03, 9.03, 0.13), (0.75, 9.03, 9.21, 0.16),
                                   (0.93, 9.21, 9.49, 0.2), (0.76, 9.49, 10.22, 0.13)):
                face(side, line, x, w, lo, hi, ivory, out, out+0.07)
            for s in (-1, 1):
                a = x+s*0.32
                b = line + (-0.21 if side in ("left", "front") else 0.21)
                t, d = (a, b) if side in ("front", "back") else (b, a)
                block(t-0.13, t+0.13, d-0.13, d+0.13, 9.16, 9.45, shade, shape="sphere")
        for w, lo, hi, out, tint in ((6.92, 10.12, 10.26, 0.16, ivory), (7.04, 10.26, 10.33, 0.21, shade),
                                     (7.16, 10.33, 10.54, 0.25, ivory), (7.3, 10.54, 10.62, 0.28, slate)):
            face(side, line, at, w, lo, hi, tint, out, out+1.23)

    # A shallow octagonal tent intersected by four pediments. The broad overhang on
    # each cross roof carries its slope past the clipping planes of the diagonal walls.
    parts = [dict(kind="hip", rect_m=[0.02, 11.5, 0, 11.54], eave_m=10.63, ridge_m=13.43,
                  overhang_m=0.18, color=zinc),
             dict(kind="gable", rect_m=[0, 11.52, 4.53, 7.01], eave_m=11.71, ridge_m=12.28, overhang_m=2.36),
             dict(kind="gable", ridge="perpendicular", rect_m=[4.51, 6.91, -0.07, 11.53],
                  eave_m=11.73, ridge_m=12.28, overhang_m=2.41)]
    for side, line, at in (("left", 0, 5.77), ("right", 11.52, 5.77), ("back", 11.53, mid)):
        # Close the lower part of the pediment just under the slope. The gable triangle
        # in the recipe covers only the part above its nominal eave.
        for k in range(14):
            high = 10.69+0.08*k
            width = 2*(12.26-high)/0.46
            face(side, line, at, width, high-0.08, high, ivory, 0.01, 1.52)
            face(side, line, at, width-0.87, high-0.08, high, pink, 0.035, 0.06)
    # Raking white moulding above the recessed pink field of the main pediment.
    for s in (-1, 1):
        for k in range(26):
            x = 0.125*(k+0.5)
            y = 12.17-0.46*x
            face("front", front, mid+s*x, 0.126, y-0.27, y, ivory, 0.16, 0.19)
    face("front", front, mid, 6.53, 10.61, 10.75, ivory, 0.17, 0.2)

    # The centre has a smaller peak behind the bell gable. Its detail is hidden in the views.
    for r, lo, hi in ((0.44, 13.11, 13.39), (0.29, 13.38, 13.62), (0.14, 13.61, 13.88)):
        block(5.76-r, 5.76+r, 5.77-r, 5.77+r, lo, hi, slate, shape="column")
    block(5.57, 5.95, 5.58, 5.96, 13.82, 14.2, zinc, shape="sphere")

    # Large four-part glazed arch above the pair of round-headed entrances.
    # The mullions and transoms stop at the curved head, leaving the white surround visible.
    radius, spring = 2.09, 7.37
    for k in range(-7, 8):
        x = k*radius/8
        top = spring+sqrt(radius**2-x**2)
        face("front", front, mid+x, 0.089 if k % 4 == 0 else 0.033, 5.6, top, ivory, 0.14, 0.075)
    for k in range(1, 11):
        y = 5.59+0.35*k
        w = 2*sqrt(radius**2-max(0, y-spring)**2)
        face("front", front, mid, w, y-0.02, y+(0.075 if k in (5, 8) else 0.018), ivory, 0.15, 0.08)
    for x, w, y in ((-0.94, 0.43, 9.39), (0, 0.54, 9.68), (0.94, 0.43, 9.39)):
        face("front", front, mid+x, w, y, 10.09 if x == 0 else 9.84, ivory, 0.18, 0.21)
    face("front", front, mid, 4.56, 5.41, 5.58, ivory, 0.23, 0.28)
    face("front", front, mid, 0.4, 0.64, 3.79, ivory, 0.16, 0.22)
    for s in (-1, 1):
        x = mid+1.09*s
        face("front", front, x, 1.85, 3.69, 3.79, ivory, 0.18, 0.17)
        face("front", front, x, 0.19, 3.75, 3.88, ivory, 0.16, 0.09)
        for sign in (-1, 1):
            for k in range(6):
                run = (k+0.5)/6
                face("front", front, x+sign*0.29*run, 0.068, 3.77+0.13*k, 3.91+0.13*k, ivory, 0.14, 0.08)
                face("front", front, x+sign*0.69*run, 0.122, 3.77+0.08*k, 3.86+0.08*k, ivory, 0.14, 0.08)
    for k in range(4):
        block(mid-2.37-0.36*k, mid+2.37+0.36*k, -0.86-0.34*k, -0.06, -0.45, 0.69-0.16*k, stone)

    # Open bell gable on the entrance ridge. Two piers curve in above the suspended bell.
    d = 0.85
    block(mid-0.68, mid+0.68, d-0.45, d+0.45, 11.91, 12.51, ivory)
    block(mid-0.74, mid+0.74, d-0.49, d+0.49, 12.51, 12.63, slate)
    for s in (-1, 1):
        a = mid+0.46*s
        block(a-0.21, a+0.21, d-0.38, d+0.38, 12.63, 13.59, ivory)
        block(a-0.26, a+0.26, d-0.42, d+0.42, 13.42, 13.51, shade)
        for k, gap in enumerate((0.23, 0.18, 0.1)):
            t0, t1 = sorted((mid+s*gap, mid+s*0.71))
            block(t0, t1, d-0.4, d+0.4, 13.59+0.07*k, 13.66+0.07*k, ivory)
    block(mid-0.71, mid+0.71, d-0.4, d+0.4, 13.8, 13.99, ivory)
    parts.append(dict(kind="gable", ridge="perpendicular", rect_m=[mid-0.71, mid+0.71, d-0.4, d+0.4],
                      eave_m=13.99, ridge_m=14.26, overhang_m=0.13))
    for r, lo, hi, tint, shape in ((0.043, 13.31, 13.82, slate, "column"), (0.127, 13.08, 13.44, bronze, "sphere"),
                                   (0.143, 13.01, 13.21, bronze, "column"), (0.19, 12.96, 13.03, bronze, "column"),
                                   (0.052, 12.89, 12.99, bronze, "sphere"), (0.17, 14.16, 14.46, slate, "column"),
                                   (0.119, 14.46, 14.65, base, "column"), (0.123, 14.64, 14.88, bronze, "sphere")):
        block(mid-r, mid+r, d-r, d+r, lo, hi, tint, shape=shape)
    block(mid-0.04, mid+0.04, d-0.04, d+0.04, 14.82, 15.78, slate)
    block(mid-0.29, mid+0.29, d-0.04, d+0.04, 15.45, 15.53, slate)

    return dict(eave_m=10.63, plinth_m=0.63, colors=dict(wall=pink, roof=slate, trim=ivory, frame=ivory,
                glass=glass, door=door, plinth=base, stone=stone, gable=ivory),
        cornice=dict(height_m=0.39), string_courses_m=[9.58], corners=corners, facades=facades,
        storeys=facades["left"]["storeys"],
        front=dict(bays_t_m=[], doors=[dict(t_m=mid+s*1.09, width_m=1.76, height_m=3.94, steps=4, arched=True)
                                       for s in (-1, 1)],
                   gables=[dict(t0_m=2.25, t1_m=9.17, eave_m=10.63, peak_m=12.22, projection_m=-front, plain=True,
                                openings=[dict(width_m=4.18, height_m=3.87, sill_m=5.59, arched=True,
                                               surround=True, bars=False)])]),
        roof=dict(parts=parts), blocks=j.blocks)


E.append(entry(243385803, "Kaplica Matki Bożej Studzienicznej", [23.09722, 53.85983],
    _studzieniczna_chapel(),
    "About 11.5 × 11.5 m across the piers. Roof edges around 10.6–10.9 m, transverse and rear ridges "
    "12.1–12.3 m. Two distinct peaks, 14.20 m at the centre and 14.88 m at (5.9, 0.9) m over the SW entrance.",
    "White render, pale pilasters and scroll capitals, blind arches on the diagonals, twin entrances, "
    "a large divided arched window, pediment and open bell gable with an orb and cross. Estimated steps, "
    "glazing divisions, depth of the piers, stepped mouldings and bell profile. The front peak is taken as "
    "the orb, with the cross estimated to 15.78 m. The low faceted sheet roof and small central cap are "
    "inferred from the height field. Openings and pediments away from the entrance are conjectural.",
    [photo("Augustów - Studzieniczna kaplica Matki Boskiej.JPG", "Andwieczor", WITIA, "2012-08-22"),
     photo("Augustów, Sanktuarium Matki Bożej Studzieniczańskiej - fotopolska.eu (166892).jpg",
           "Danuta B.", "CC BY-SA 3.0", "2004-06-05")]))
E[-1]["sources"][0] = _STUDZIENICZNA


# Pałac na Wodzie (sanatorium): the frame faces the lake (west), t runs from the north end to the south point.
def _palace_on_water():
    wall, trim, white, dark, glass, rail = "#e6c9ad", "#f1e9d8", "#f0eeea", "#3c4043", "#4a5458", "#2f2f31"
    B = []
    def blk(t0, t1, d0, d1, low, high, color, top=None, shape=None):
        b = dict(rect_m=[round(v, 2) for v in (t0, t1, d0, d1)], from_m=round(low, 2), to_m=round(high, 2), color=color)
        if shape: b["shape"] = shape
        else: b["top"] = top or color
        B.append(b)
    def drum(t, d, r, low, high, color):
        blk(t - r, t + r, d - r, d + r, low, high, color, shape="column")
    def window(t, d, width, low, high, out=-1, arched=False):      # a framed opening on a wall facing the lake or away
        f, g = sorted((d, d + out * .06)), sorted((d + out * .06, d + out * .1))
        blk(t - width / 2 - .14, t + width / 2 + .14, *f, low - .12, high + .14, trim)
        blk(t - width / 2, t + width / 2, *g, low, high, glass)
        blk(t - .04, t + .04, *sorted((d + out * .1, d + out * .13)), low, high, trim)
        if arched:
            for k, share in enumerate((.82, .5)):
                blk(t - width * share / 2 - .12, t + width * share / 2 + .12, *f, high + .3 * k, high + .3 * (k + 1) + .12, trim)
                blk(t - width * share / 2, t + width * share / 2, *g, high + .3 * k, high + .3 * (k + 1), glass)
    def railing(t0, t1, d, level):                                # iron bars, not a solid band
        blk(t0, t1, d - .03, d + .03, level + .95, level + 1.02, rail)
        blk(t0, t1, d - .03, d + .03, level + .1, level + .15, rail)
        n = max(2, round((t1 - t0) / .45))
        for k in range(n + 1):
            x = t0 + (t1 - t0) * k / n
            blk(x - .02, x + .02, d - .02, d + .02, level, level + .97, rail)
    # stair tower at the north end
    blk(3.7, 10.3, -.15, 10.4, 0, 15.0, wall)
    for low, high, out in ((6.0, 6.25, .12), (11.4, 11.75, .2), (14.8, 15.1, .3)):
        blk(3.7 - out, 10.3 + out, -.15 - out, 10.4 + out, low, high, trim)
    blk(3.55, 10.45, -.3, 10.55, 15.1, 16.3, dark)
    for t in (4.0, 10.0):
        blk(t - .3, t + .3, -.28, -.15, 0, 14.8, trim)
    window(7.0, -.15, 1.3, 3.6, 5.5)
    window(7.0, -.15, 1.0, 6.8, 8.1, arched=True); window(7.0, -.15, 1.0, 9.1, 10.4, arched=True)
    window(7.0, -.15, 2.6, 12.2, 14.2)
    # terrace over the lower storeys, with the upper floor set back behind it
    blk(0, 3.7, -.1, .1, 5.9, 6.1, trim); railing(.1, 3.7, .12, 6.1)
    blk(10.3, 51.6, -.15, .1, 5.75, 6.1, trim); railing(10.4, 51.4, .1, 6.1)
    for t in (14.0, 18.2, 22.4, 40.6):
        window(t, 2.8, 1.7, 6.3, 8.7)
    for t in (27.6, 31.5, 35.4):
        window(t, 2.8, 1.7, 6.3, 8.7)
    for t in (13.2, 18.0, 22.2, 26.5, 31.5, 36.5, 40.8):            # arched windows behind the arcade
        window(t, 0, 2.0, 2.5, 4.6, arched=True)
    for t in (46.2, 50.0):
        window(t, 0, 2.6, 2.4, 4.6, arched=True)
    for t in (46.2, 50.0):
        window(t, 0, 1.2, .5, 1.6)
    # portico: a raised landing, six columns, entablature; pediment with the name band on the upper floor
    blk(24.0, 39.0, -3.4, 0, 0, 1.9, white, "#8f8b84")
    for side, start in ((-1, 24.0), (1, 39.0)):
        for k in range(7):
            x0, x1 = sorted((start + side * k * .4, start + side * (k + 1) * .4))
            blk(x0, x1, -3.2, -.8, 0, 1.9 - .27 * (k + 1) + .02, "#8f8b84")
    for t in (24.5, 27.3, 30.1, 32.9, 35.7, 38.5):
        blk(t - .32, t + .32, -3.12, -2.48, 1.9, 2.25, trim)
        blk(t - .24, t + .24, -3.04, -2.56, 2.25, 5.3, "#d9b48f", shape="column")
        blk(t - .32, t + .32, -3.12, -2.48, 5.3, 5.6, trim)
    blk(23.9, 39.1, -3.3, 0, 5.6, 6.1, trim); railing(24.0, 39.0, -3.2, 6.1); railing(24.2, 38.8, -3.3, 1.9)
    for t in (26.0, 37.0):
        for x in (t - .0,):
            blk(x - .25, x + .25, 2.1, 2.6, 6.1, 9.2, "#d9b48f", shape="column")
    blk(25.2, 37.8, 1.9, 3.2, 9.2, 10.3, trim); blk(27.2, 35.8, 1.84, 1.9, 9.45, 10.05, "#57493d")
    for k in range(6):                                             # stepped tympanum
        blk(25.2 + k * 1.02, 37.8 - k * 1.02, 2.0, 3.4, 10.3 + k * .32, 10.3 + (k + 1) * .32, wall if k else trim, dark)
    # round tower with a low conical roof
    t, d = 49.2, 10.4
    drum(t, d, 5.6, 6.0, 12.9, wall); drum(t, d, 5.75, 9.2, 9.45, trim); drum(t, d, 5.95, 12.7, 13.1, trim)
    for k in range(6):
        drum(t, d, 6.0 - k * .95, 13.1 + k * .27, 13.1 + (k + 1) * .27, dark)
    drum(t, d, .12, 14.7, 15.6, dark)
    window(t, d - 5.55, 3.2, 6.3, 8.4); window(t, d - 5.55, 3.2, 10.0, 12.2)
    blk(42.5, 47.0, 14.0, 25.0, 10.2, 12.4, "#8a8f90", "#5d666a")  # raised skylight roof behind the round tower
    # parking side: balconies of the upper floor
    for t in (2.6, 6.6, 10.6, 14.6, 18.6, 22.6, 26.6, 30.2):
        edge = 18.0 + .6 * t / 32.6
        blk(t - 1.1, t + 1.1, edge, edge + .9, 6.35, 6.6, trim); railing(t - 1.05, t + 1.05, edge + .86, 6.6)
        blk(t - 1.0, t + 1.0, edge, edge + .45, 9.35, 9.55, trim)
        window(t, edge, 1.3, 6.7, 8.9, out=1)
        if not 24 < t < 32:
            window(t, edge, 1.1, 4.0, 5.5, out=1)
        else:
            window(t, edge, 1.5, 3.3, 5.0, out=1, arched=True)
    return dict(
        eave_m=10.2, plinth_m=0.3, ground_m=3.0, bay_m=4.0,
        colors=dict(wall=wall, trim=trim, plinth="#d8d4cb", ground=white, roof="#59656b", gable=wall, glass=glass, door="#5b3a24",
                    frame="#4a3427", rail=rail, stone="#8f8b84"),
        cornice=dict(height_m=0.35), string_courses_m=[3.0],
        storeys=[dict(sill_m=4.0, height_m=1.6, width_m=1.2, surround=True), dict(sill_m=6.8, height_m=2.1, width_m=1.3, surround=True)],
        front=dict(bays_t_m=[], doors=[dict(t_m=48.1, width_m=1.1, height_m=2.1)]),
        facades=dict(back=dict(bays_m=[])),
        annexes=[dict(rect_m=[-1, 3.7, -1, 2.7], height_m=6.0), dict(rect_m=[10.3, 42.6, -1, 2.8], height_m=6.0),
                 dict(rect_m=[42.5, 52.0, -1, 7.0], height_m=6.0)],
        blocks=B, roof=dict(overhang_m=0.3, parts=[dict(kind="flat", ridge_m=10.2)]))

E.append(entry(244868321, "Pałac na Wodzie (sanatorium), ul. Zarzecze 17B", [22.98085, 53.85195], _palace_on_water(),
    "64.9 m long; main roof about 10.2-11 m, a terrace strip about 2.8 m wide at 6 m along the lake side, stair tower at the north "
    "end about 16.3 m, round tower about 11 m across with a low conical roof from about 13 to 14.7 m.",
    "peach plaster with cream trim over a white ground floor, terrace with iron railings above arched windows, a columned porch with "
    "two flights of steps, a pediment with the name band, balconies on the parking side. Column count, window spacing and the porch "
    "size are estimates; arches and the pediment are stepped, the statues and the name lettering are left out.",
    [{"name": "Google Street View and a user panorama at the palace, July 2012 and August 2019 (looked at in a browser; visual "
              "reference only, not copied)",
      "url": "https://www.google.com/maps", "license": "(c) the photographers / Google; consulted as reference", "date": "2019-08",
      "status": "Estimated"}]))

# Detached timber bell tower beside the church at Studzieniczna: boarded shaft, louvred belfry, low tented roof.
def _studzieniczna_belfry():
    board, dark, lead = "#a2583a", "#4b2f27", "#6c4a48"
    B = [dict(rect_m=[-.1, 3.8, -.1, 4.0], from_m=4.75, to_m=4.95, color=dark, top=dark),
         dict(rect_m=[.12, 3.58, .12, 3.78], from_m=4.9, to_m=6.1, color="#33231f", top=dark)]
    for k in range(6):                                              # louvre boards around the belfry
        low = 4.98 + k * .185
        B.append(dict(rect_m=[-.06, 3.76, -.06, 3.96], from_m=round(low, 3), to_m=round(low + .12, 3), color="#6b4534", top=dark))
    for t in (-.04, 3.6):
        for d in (-.04, 3.8):
            B.append(dict(rect_m=[t, t + .14, d, d + .14], from_m=0, to_m=6.1, color=dark, top=dark))
    B += [dict(rect_m=[1.79, 1.91, 1.89, 2.01], from_m=7.2, to_m=7.9, color="#55575a", shape="column"),
          dict(rect_m=[1.72, 1.98, 1.82, 2.08], from_m=7.4, to_m=7.66, color="#55575a", shape="sphere")]
    return dict(
        eave_m=4.8, plinth_m=.15, walls="timber_upright", blank=["front", "back", "left", "right"],
        colors=dict(wall=board, trim=board, plinth=dark, roof=lead, gable=board, glass="#3b3230", door=dark, chimney=lead, stone=dark),
        cornice=dict(height_m=.05), storeys=[], front=dict(bays_t_m=[], doors=[]),
        blocks=B, roof=dict(overhang_m=.45, parts=[dict(kind="hip", eave_m=6.1, ridge_m=7.25)]), chimneys=[])

E.append(entry(1308484266, "Dzwonnica przy kościele w Studzienicznej", [23.0936625, 53.8588155], _studzieniczna_belfry(),
    "3.7 x 3.9 m in plan, roof edge about 6.1 m and middle about 7 m.",
    "reddish upright boards with dark corner posts, a louvred belfry under a low four-sided sheet roof and a ball finial. The "
    "door side and the louvre count are estimates; identified by the project author.",
    [photo("Kościół Matki Bożej Szkaplerznej w Studzienicznej (1).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12")]))

# One estate type of the 1980s: shops on the ground floor, stepped bays, recessed staircases and a mansard in the middle.
# Wojska Polskiego 47, 51 and 53 and Chreptowicza 1 and 3 share it; each has its own accent colour.
_SILLS = [1.6, 5.5, 8.45, 11.4, 14.35]
_LANDINGS = [3.95, 6.8, 9.65, 12.5]


def _estate(way, name, anchor, turn, accent, bodies, stacks, measured, seen, *, base=4.1, signs=(), cuts=(), niches=(), canopy=(), paint=(), rail="#3d4148",
            wall="#c6cacf", recess="#5f636a"):
    e = entry(way, name, anchor, dict(
        frame_turn_deg=turn, base_m=base, sills_m=_SILLS, canopy=list(canopy), lettering=list(signs), base_cuts=list(cuts), niches=list(niches),
        colors=dict(wall=wall, trim="#eceeef", roof="#7c8083", glass="#728a96", recess=recess, accent=accent, sheet="#6b7782",
                    rail=rail, plinth="#85888c", base="#b9bdc2", door="#4a4f55", frame="#f4f5f5"),
        bodies=bodies, stacks=stacks, paint=list(paint)), measured, seen, [])
    e["recipe"] = "estate_block"
    e["evidence"] = e["evidence"].replace("Read off the photograph(s) and estimated:", "Seen from the street and the courtyard and estimated:")
    return e


def _S(side, kind, *at, **more):
    if kind in ("window", "balcony"):
        more.setdefault("levels", [0, 1, 2, 3])
    if kind == "stair":
        more.setdefault("sills_m", _LANDINGS)
        more.setdefault("levels", [0, 1, 2])
    return [dict(side=side, kind=kind, at_m=a, **more) for a in at]


def _shops(a, b, step=1.55, width=1.1, skip=()):
    out, t = [], a
    while t <= b:
        if not any(abs(t - s) < 1.3 for s in skip):
            out.append(dict(side="front", kind="window", at_m=round(t, 2), width_m=width, height_m=1.9, sill_m=.95, levels=[0]))
        t += step
    return out + [dict(side="front", kind="door", at_m=s, width_m=1.4, height_m=2.6, sill_m=.2) for s in skip]


def _sign(side, at, street, number, base, high=.55, **more):
    """The address as painted on the walls: the street in one or two lines and a taller number beside or below."""
    lines = street.split("/")
    out = [dict(side=side, at_m=at, base_m=base + (len(lines) - 1 - k) * high * 1.5, height_m=high, text=t, **more) for k, t in enumerate(lines)]
    half = max(map(len, lines)) * high * .9 / 2
    shift = (half + high * (1.8 if len(number) > 1 else 1.2)) * (1 if side in ("front", "right") else -1)
    return [*out, dict(side=side, at_m=round(at + shift, 2), base_m=base, height_m=high * 1.45, text=number, **more)]


def _stairs(recesses, accent, recess="#5f636a"):
    """Recessed staircases on the courtyard side, each (from, to, wall height, porch centre, landings): a dark wall, landings
    with an accent field, a narrow kitchen window on the viewer's right and a porch in the accent colour."""
    S, P = [], []
    for a, b, high, porch, landings in recesses:
        P.append(dict(side="back", from_m=a + .02, to_m=b - .02, low_m=4.25, high_m=high - .25, color=recess))
        P.append(dict(side="back", from_m=porch - 1.75, to_m=porch + 1.75, low_m=0, high_m=3.85, color=accent))
        S += _S("back", "stair", b - 1.75, levels=list(range(landings)), width_m=2.6)
        S += _S("back", "window", a + .55, width_m=.6, height_m=1.1, levels=[1, 2, 3])
        S += _S("back", "door", porch, width_m=1.5, height_m=2.3, sill_m=.6, steps=4, color="#33383e")
    return S, P


def _court(o, rail, *, two=True):
    """The middle of the courtyard side shared by Wojska Polskiego 47, 51 and 53; `o` shifts it along the front (47 is 0).
    From the viewer's left: plain bay, mansard bay with two dormers, balcony tower, staircase, mansard bay with one dormer,
    second balcony tower, plain end bay."""
    S = _S("back", "window", 47.9 + o, width_m=.8, **_UP) + _S("back", "window", 45.8 + o, width_m=1.4, **_UP)
    S += _S("back", "dormer", 48.2 + o, 46.4 + o, width_m=1.65, sill_m=14.15)
    S += _S("back", "balcony", 43.2 + o, width_m=2.2, levels=[1, 2, 3, 4], rail=rail)
    S += _S("back", "window", 36.3 + o, width_m=1.6, **_UP) + _S("back", "dormer", 36.3 + o, width_m=2.0, sill_m=14.15)
    S += _S("back", "balcony", 32.1 + o, width_m=4.7, rail=rail, **_UP) + _S("back", "balcony", 33.1 + o, width_m=2.2, levels=[4], rail=rail)
    S += _S("back", "window", 28.2 + o, width_m=1.6, **_UP)
    S += _S("back", "window", 47.6 + o, 45.6 + o, 36.3 + o, 28.2 + o, width_m=1.5, height_m=1.1, levels=[0])
    S += _S("back", "door", 33.7 + o, 31.0 + o, width_m=1.3, height_m=2.4, color="#3b4148")
    return S


_WING = [2.95, 5.75, 8.55, 11.35]


def _wing(wide, narrow, plain, recess, accent_rail):
    """A courtyard wing towards Norwida: a wide and a narrow loggia in accent frames on every storey, a dark recess with a
    small window between them and a light wall with two windows; low basement windows under all of it."""
    S = _S("back", "balcony", sum(wide) / 2, width_m=wide[1] - wide[0] - .45, depth_m=1.35, sills_m=_WING, fins=True, rail=accent_rail)
    S += _S("back", "balcony", sum(narrow) / 2, width_m=narrow[1] - narrow[0] - .45, depth_m=1.35, sills_m=_WING, fins=True, rail=accent_rail)
    S += _S("back", "window", sum(recess) / 2, width_m=.8, height_m=1.2, sills_m=_WING)
    S += _S("back", "window", plain[0] + 1.5, plain[0] + 3.2, width_m=1.0, height_m=1.5, sills_m=_WING)
    S += _S("back", "window", wide[0] + 1.5, wide[1] - 1.5, plain[0] + 1.5, plain[0] + 3.2, width_m=.8, height_m=.45, sill_m=-.15, levels=[0])
    P = [dict(side="back", from_m=recess[0] + .05, to_m=recess[1] - .05, low_m=1.6, high_m=13, color="#5f636a")]
    return S, P


def _tall(o, d, back, high, recess_d):
    """The five-storey middle: a mansard all along the street, on the courtyard side only over the two bays."""
    both, street = ["front", "back"], ["front"]
    rows = [((32.8, 34.7, d, back), high + .3, street), ((34.7, 38.1, d, back), high, both), ((38.1, 42, d, back - 1.9), high, street),
            ((42, 44.4, d, back - .4), high + .3, street), ((44.4, 47, d, back), high, both), ((47, 50, recess_d, back), high, ["back"])]
    return [dict(rect_m=[r[0] + o, r[1] + o, r[2], r[3]], height_m=h, mansard_m=round(h - 14.05, 2), mansard_sides=sides,
                 mansard_shift_m=dict(front=.5)) for r, h, sides in rows]


def _middle(o):
    """The street side of the middle, the same in 47, 51 and 53 (`o` shifts it, 47 is 0): a loggia in a niche, five axes of
    windows, the balcony group under the mansard and six dormers standing out with the top floor."""
    S = _S("front", "balcony", 26.6 + o, width_m=2.7, depth_m=.45, openings=[[-.3, .8], [.5, .75, "door"]], cover=True, **_UP)
    S += _S("front", "window", 29.5 + o, 40.0 + o, width_m=1.2, **_UP) + _S("front", "window", 32.0 + o, 34.9 + o, 37.3 + o, width_m=1.5, **_UP)
    S += _group(42.6 + o, 13.1) + _S("front", "window", 48.3 + o, width_m=1.2, **_UP)
    return S + _S("front", "dormer", *[round(t + o, 2) for t in (34.9, 37.2, 40.0, 42.2, 44.1, 45.9)], sill_m=14.3, width_m=1.6, out_m=1.1)


def _group(at, high, way=1, **more):
    """A balcony with two openings and an accent beam below it, then two narrow windows between three full-height accent
    fins on its right (`way` 1) or left (-1)."""
    S = _S("front", "balcony", at, width_m=3.1, openings=[[-.8, .7], [.8, .75, "door"]], pilasters=[0], bracket=True, **_UP, **more)
    S += _S("front", "window", *[round(at + way * v, 2) for v in (2.22, 3.32)], width_m=.7, **_UP)
    return S + _S("front", "fin", *[round(at + way * v, 2) for v in (1.67, 2.77, 3.87)], low_m=4.2, high_m=high)


_UP = dict(levels=[1, 2, 3])


def _wp47():
    red, dark = "#f0592e", "#5f636a"
    bodies = [dict(rect_m=r, height_m=h) for r, h in [
        ((0, 4.8, 19.0, 27.7), 13.3), ((4.8, 7.2, 19, 23.8), 13.3), ((7.2, 10.2, 19, 25.8), 14.7), ((10.2, 16.6, 19.0, 26.2), 14.7), ((2, 3.6, 15.8, 19.3), 14.6), ((3.4, 10, 9.2, 19.3), 14.9),
        ((10, 15.6, 10.8, 19.3), 14.6), ((15.6, 18.8, 6.4, 17.5), 14.6), ((18.8, 25.2, 3.7, 17.2), 14.3), ((25.2, 32.8, 4.9, 19.1), 14.1),
        ((50, 54, 6.6, 19), 14.1), ((54, 59.8, 5.4, 20.5), 14.1), ((59.8, 60.5, 4.4, 20.5), 14.1), ((60.5, 63.6, 4.4, 23.1), 13.8), ((60.5, 64.4, 10.3, 23.1), 13)]]
    bodies += [dict(rect_m=[62, 66.9, 10.3, 16.3], height_m=12.9, mansard_m=4.1, mansard_in_m=1.9, mansard_sides=["right"]),
               dict(rect_m=[62, 66.5, 16.3, 21.8], height_m=12.9, mansard_m=4.1, mansard_in_m=1.9, mansard_sides=["right"], mansard_shift_m=.9)]
    bodies += _tall(0, 5.0, 19.1, 17.1, 6.3)
    S = _shops(8.2, 18.6, skip=(13,)) + _shops(26, 36.5, skip=(30.5,)) + _shops(38.2, 61, skip=(43, 51, 58)) + _S("front", "window", 64.4, width_m=2.4, levels=[0], sill_m=.95, height_m=1.9)
    S += _S("front", "window", 6.6, width_m=1.9, **_UP) + _S("front", "window", 11.6, 14.0, width_m=1.2, **_UP)
    S += _S("front", "window", 17.2, width_m=1.3, **_UP) + _S("front", "window", 21.2, width_m=1.9, **_UP)
    S += _middle(0) + _S("front", "window", 52.1, width_m=1.3, **_UP)
    S += _group(58.1, 14.1, -1, cover=True) + _S("front", "window", 61.6, width_m=1.4, **_UP)
    stairs, P = _stairs([(22, 26.3, 14.2, 23.6, 3), (38.1, 42, 17.1, 41, 4)], red)
    P += [dict(side="front", from_m=10.1, to_m=15.4, low_m=4.4, high_m=14.3, color=dark),
          dict(side="front", from_m=47.05, to_m=47.6, low_m=4.4, high_m=13.9, color=dark),
          dict(side="front", from_m=54.05, to_m=59.75, low_m=4.4, high_m=13.8, color=dark)]
    S += stairs + _court(0, "#3d4148") + _S("back", "window", 18.4, 20.7, width_m=1.2, **_UP)
    S += _S("back", "door", 20.8, width_m=1.1) + _S("back", "gate", 18.3, width_m=1.8, height_m=2.6, sill_m=.1)
    S += _S("back", "window", 51.6, 53.6, width_m=1.4) + _S("back", "balcony", 56.4, width_m=2.4, **_UP) + _S("back", "window", 58.6, width_m=1.5) + _S("back", "window", 62, width_m=1.6)

    wing, dark_wing = _wing((10.2, 15.8), (4.8, 7.2), (.1, 4.8), (7.2, 10.2), "#3d4148")
    S, P = S + wing, P + dark_wing
    S += _S("left", "window", 20.7, width_m=1.1) + _S("left", "window", 12.6, 14.6, width_m=1.2)
    low = [1.35, 4.15, 6.95]                                     # the first balcony is almost at the ground
    S += _S("right", "window", 12.0, 14.6, width_m=1.3, sills_m=low, levels=[0, 1, 2]) + _S("right", "dormer", 12.0, 14.6, sill_m=9.35, width_m=1.6) + _S("right", "dormer", 18, 20.4, sill_m=9.35, width_m=1.6, out_m=1.5)
    S += _S("right", "balcony", 19, width_m=4.8, depth_m=1.4, sills_m=low, levels=[0, 1, 2], openings=[[-.65, .65], [.3, .65, "door"], [1.25, .65]])
    return _estate(245272772, "Blok, ul. Wojska Polskiego 47", [22.9748560, 53.8397048], -5.4, red, bodies, S,
        "shops about 4.1 m, stepped bodies 13-15 m, the middle 17 m under a mansard, courtyard porches about 4 m.",
        "light grey plaster with dark recesses and red fields by the staircases, dark balcony rails, red fins, dormers in a row; "
        "shopfront divisions and some courtyard windows are estimates.",
        canopy=[["front", 6.7, 18.7], ["front", 25.2, 62]], paint=P,
        cuts=[dict(rect_m=[10.2, 17, 26.2, 28], height_m=1.6), dict(rect_m=[4.8, 7.2, 23.8, 28], height_m=1.6), dict(rect_m=[66.5, 68, 16.3, 22], height_m=.2)],
        niches=[[25.45, 27.75, 4, 6.1]],
        signs=_sign("front", 29.8, "WOJSKA/POLSKIEGO", "47", 7.15, .42) + _sign("right", 6.9, "WOJSKA/POLSKIEGO", "47", 8.2, .42) + _sign("back", 30.2, "WOJSKA/POLSKIEGO", "47", 3.35, .4)
              + _sign("back", 53.0, "WOJSKA/POLSKIEGO", "47", 3.35, .4))


def _wp51():
    lime, dark = "#b7c42f", "#5f636a"
    bodies = [dict(rect_m=r, height_m=h) for r, h in [
        ((0, 5.5, 19.3, 27.6), 13.3), ((5.5, 8.3, 19.3, 24.5), 13.3), ((8.3, 11.1, 19.5, 26.4), 14.8), ((11.1, 17.3, 19.5, 26.9), 14.8), ((3.2, 4.8, 16.4, 20), 14.7), ((4.4, 10, 9.4, 20), 14.9),
        ((10, 16.4, 11.1, 20.1), 14.7), ((16.4, 19.4, 6.4, 17.4), 14.2), ((19.4, 25.8, 3.9, 17.4), 14.1), ((25.8, 33.4, 5.0, 19.6), 14.1),
        ((50.7, 55.3, 2.4, 16.7), 14.2), ((55.3, 56.1, 1.7, 16.7), 14.2), ((56.1, 57.5, 1.7, 14.4), 14.7), ((57.5, 60.7, 4.1, 14.4), 14.7), ((60.7, 64.1, 4.1, 19.7), 14.8), ((64.1, 67.8, 3.2, 19.7), 14.8), ((67.8, 71, 6.5, 19.7), 14.6),
        ((71, 76.7, 4.8, 20.4), 14.1), ((76.7, 79, 3.6, 20.4), 14.1), ((77.9, 81.8, 11.4, 23.8), 14.0)]]
    bodies += [dict(rect_m=[79.4, 85.0, 11.4, 16.9], height_m=13.4, mansard_m=4.0, mansard_in_m=1.9, mansard_sides=["right"]),
               dict(rect_m=[79.4, 84.5, 16.9, 22.4], height_m=13.4, mansard_m=4.0, mansard_in_m=1.9, mansard_sides=["right"], mansard_shift_m=.9)]
    bodies += _tall(.6, 5.0, 19.8, 17.3, 6.0)
    S = _shops(7.4, 21, skip=(14,)) + _shops(23, 59.5, skip=(41.5, 57)) + _shops(74.6, 76.8)
    S += _S("front", "window", 7.2, width_m=1.9, **_UP) + _S("front", "window", 12, 14.8, width_m=1.2, **_UP)
    S += _S("front", "window", 17.9, width_m=1.3, **_UP) + _S("front", "window", 22.4, width_m=1.9, **_UP)
    S += _middle(.6) + _S("front", "window", 52.2, 54.1, width_m=1.3, **_UP) + _S("front", "window", 56.4, width_m=1.4, **_UP)
    S += _group(58.9, 14.5, cover=True) + _S("front", "window", 65.9, width_m=1.5, **_UP) + _S("front", "window", 69.5, width_m=1.2, **_UP)
    S += _group(75.1, 14.1, -1, cover=True) + _S("front", "window", 77.8, width_m=1.5, **_UP) + _S("front", "window", 69.3, 72.2, width_m=1.6, levels=[0])
    # The end towards Norwida: windows, then wide balconies on three storeys under a leaning roof with dormers.
    low = [1.95, 4.75, 7.55]                                     # the first balcony is about a metre above the ground
    S += _S("right", "window", 12.8, 15.2, width_m=1.3, sills_m=low, levels=[0, 1, 2])
    S += _S("right", "balcony", 19.6, width_m=5.0, depth_m=1.4, sills_m=low, levels=[0, 1, 2], openings=[[-.75, .65], [.3, .65, "door"], [1.35, .65]], pilasters=[-.22, .83, 1.88])
    S += _S("right", "dormer", 12.8, 15.2, sill_m=9.95, width_m=1.6) + _S("right", "dormer", 18.2, 20.9, sill_m=9.95, width_m=1.6, out_m=1.5)
    S += _S("right", "window", 12.8, 15.2, 18.2, 20.9, width_m=.8, height_m=.45, sill_m=-.5, levels=[0]) + _S("right", "window", 5.6, 8.8, width_m=1.4, levels=[0])
    stairs, P = _stairs([(21.8, 26.9, 14.1, 23.7, 3), (38.7, 42.6, 17.3, 41.7, 4), (56.1, 60.6, 14.2, 59, 3), (73.2, 77.8, 14.1, 76.3, 3)], lime)
    P += [dict(side="front", from_m=10.1, to_m=16.3, low_m=4.4, high_m=14.4, color=dark),
          dict(side="front", from_m=47.65, to_m=50.6, low_m=4.4, high_m=13.6, color=dark),
          dict(side="front", from_m=57.55, to_m=60.65, low_m=4.4, high_m=14.3, color=dark), dict(side="front", from_m=60.75, to_m=64.05, low_m=4.4, high_m=14.3, color=dark),
          dict(side="front", from_m=71.05, to_m=76.65, low_m=4.4, high_m=13.8, color=dark)]
    S += stairs + _court(.6, "#3d4148") + _S("back", "window", 18.4, 20.4, width_m=1.2)
    S += _S("back", "balcony", 52.2, width_m=2.3, **_UP) + _S("back", "door", 52.2, width_m=1.3) + _S("back", "window", 54.8, width_m=1.5)
    S += _S("back", "balcony", 61.7, width_m=2.1, **_UP) + _S("back", "window", 64.2, width_m=1.5) + _S("back", "window", 66.6, width_m=.9) + _S("back", "window", 69.2, 71.6, width_m=1.4)
    S += _S("back", "window", 79.9, width_m=1.3)
    wing, dark_wing = _wing((11.1, 16.5), (5.5, 8.3), (.6, 5.5), (8.3, 11.1), "#3d4148")
    S, P = S + wing, P + dark_wing
    S += _S("left", "window", 21, width_m=1.1, sills_m=_WING) + _S("left", "window", 13.8, width_m=1.5)
    return _estate(245842289, "Blok, ul. Wojska Polskiego 51", [22.9739792, 53.8389087], -4.1, lime, bodies, S,
        "shops about 4.1 m, stepped bodies 13-15 m, the middle 17.4 m under a mansard, courtyard porches about 4 m.",
        "light grey plaster with dark recesses, lime accents, dark balcony rails, six dormers, a long sheet canopy; shopfront "
        "divisions and most courtyard windows are estimates.",
        canopy=[["front", 6.4, 21.9], ["front", 22.3, 60.5], ["front", 73.7, 84.4]], paint=P,
        cuts=[dict(rect_m=[84.5, 87, 16.9, 22.5], height_m=.75), dict(rect_m=[11.1, 17.3, 26.9, 29], height_m=1.6), dict(rect_m=[5.5, 8.3, 24.5, 28], height_m=1.6)],
        niches=[[26.05, 28.35, 4, 6.2]],
        signs=_sign("right", 7.6, "WOJSKA/POLSKIEGO", "51", 8.0, .5, from_m=83) + _sign("front", 30.4, "WOJSKA/POLSKIEGO", "51", 7.15, .42) + _sign("front", 52.6, "WOJSKA/POLSKIEGO", "51", 7.15, .4)
              + _sign("back", 30.8, "WOJSKA/POLSKIEGO", "51", 3.35, .4))


def _wp53():
    amber, dark = "#e8a52c", "#55585f"
    bodies = [dict(rect_m=r, height_m=h) for r, h in [
        ((0, 5.1, 20, 28.3), 13.2), ((5.1, 7.6, 19.4, 25.2), 13.3), ((7.6, 10.6, 19.4, 26.6), 14.1), ((10.6, 16.6, 19.4, 26.8), 14.1), ((1.6, 3.3, 17, 20.1), 13.9), ((3.1, 6, 11.9, 20.1), 14), ((6, 10, 9.2, 20), 14),
        ((10, 14.8, 11.1, 20), 13.9), ((14.8, 18.5, 7.0, 17.8), 14), ((18.5, 24.9, 4.2, 17.8), 14), ((24.9, 32.9, 5.0, 19.5), 14),
        ((49.2, 55.5, 2.1, 15.8), 14), ((55.5, 57.7, 1.6, 14.1), 14.1), ((57.7, 60, 2.8, 14.1), 14.1), ((60, 63.9, 2.8, 15.2), 14), ((63.9, 64.5, 1.8, 15.2), 14), ((64.5, 67.5, 3.4, 15.2), 13.9)]]
    bodies += _tall(.1, 4.9, 19.6, 17.0, 6.0)
    bodies[-1]["rect_m"][1] = 49.3
    S = _shops(6.9, 19.6, skip=(13,)) + _shops(21.3, 36, skip=(28.5,)) + _shops(38.2, 48.8, skip=(43,))
    S += _S("front", "window", 8, width_m=1.9, **_UP) + _S("front", "window", 11.4, 13.6, width_m=1.2, **_UP)
    S += _S("front", "window", 16.6, width_m=1.2, **_UP) + _S("front", "window", 21.4, width_m=1.9, **_UP)
    S += _middle(.1) + _S("front", "window", 51.9, 54.4, width_m=1.4, **_UP) + _S("front", "window", 56.6, width_m=1.4, **_UP)
    S += _group(59.4, 14.0, cover=True) + _S("front", "window", 65.9, width_m=1.4, **_UP)
    S += _S("front", "window", 52.4, 55.4, width_m=1.5, levels=[0])
    stairs, P = _stairs([(21.9, 26.6, 14, 23.4, 3), (38.2, 42.1, 17, 41.2, 4), (55.6, 60, 14.1, 58.4, 3)], amber, dark)
    P += [dict(side="front", from_m=10.1, to_m=14.7, low_m=4.4, high_m=13.7, color=dark),
          dict(side="front", from_m=40.95, to_m=47.0, low_m=4.4, high_m=13.6, color=dark)]
    white = "#e6e8ea"
    S += stairs + _court(.1, white) + _S("back", "window", 18.0, 20.4, width_m=1.4, **_UP) + _S("back", "door", 20.2, width_m=1.2, color="#c8452f")
    S += _S("back", "window", 51.4, 53.4, width_m=.8) + _S("back", "gate", 65.4, width_m=2.8, height_m=3.2, sill_m=0)
    S += _S("back", "balcony", 61.9, width_m=2.4, rail=white, **_UP) + _S("back", "window", 64.0, 66.1, width_m=1.0, **_UP)
    wing, dark_wing = _wing((10.6, 15.5), (5.1, 7.6), (.5, 5.1), (7.6, 10.6), white)
    S, P = S + wing, P + dark_wing
    S += _S("left", "window", 21.7, width_m=1.1, sills_m=_WING) + _S("left", "window", 14.4, width_m=1.5)
    S += _S("front", "gate", 65.6, width_m=2.4, height_m=3.2, sill_m=0)
    return _estate(245843253, "Blok, ul. Wojska Polskiego 53", [22.9730794, 53.8380585], -8.0, amber, bodies, S,
        "shops about 4.1 m, stepped bodies 13-14 m, the middle 17 m under a mansard, courtyard porches about 4 m.",
        "grey plaster with dark recesses, amber fins and staircase fields, dark balcony rails, six dormers, a passage at the end "
        "towards Chreptowicza; shopfront divisions and most courtyard windows are estimates.",
        canopy=[["front", 6, 20.3], ["front", 20.5, 49.2]], paint=P, wall="#b9bdc3", recess=dark,
        cuts=[dict(rect_m=[10.6, 16.6, 26.8, 29], height_m=1.6), dict(rect_m=[5.1, 7.6, 25.2, 29], height_m=1.6)],
        niches=[[25.5, 27.8, 4, 6.2]],
        signs=_sign("front", 29.9, "WOJSKA/POLSKIEGO", "53", 7.15, .42) + _sign("front", 52.6, "WOJSKA/POLSKIEGO", "53", 7.2, .42)
              + _sign("back", 19.4, "WOJSKA/POLSKIEGO", "53", 3.75, .42) + _sign("back", 52.4, "WOJSKA/POLSKIEGO", "53", 3.75, .42))


def _chr1():
    orange, dark = "#ea8423", "#5f636a"
    bodies = [dict(rect_m=[-1, 9.8, 5.5, 18], height_m=13.9), dict(rect_m=[33, 41, 3.6, 16], height_m=14.2)]
    bodies += [dict(rect_m=[9.8, 21, 5.2, 17.4], height_m=16.8, mansard_m=3.1), dict(rect_m=[21, 33, 3.0, 17.4], height_m=16.8, mansard_m=3.1)]
    S = _shops(4.2, 23.4, skip=(12, 20)) + _S("front", "window", 25.3, 28.2, 30.4, 34.9, width_m=1.3, levels=[0], sill_m=.95, height_m=1.9)
    S += _S("front", "balcony", 4.8, width_m=3.4, **_UP) + _S("front", "window", 8.4, width_m=1.2, **_UP)
    S += _S("front", "balcony", 12.6, width_m=3.4, **_UP) + _S("front", "window", 15.8, width_m=1.3, **_UP) + _S("front", "balcony", 18.9, width_m=3.2, **_UP)
    S += _S("front", "window", 22.4, width_m=1.3, **_UP) + _S("front", "balcony", 25.4, width_m=3.4, **_UP) + _S("front", "window", 28.4, width_m=1.3, **_UP)
    S += _S("front", "balcony", 31, width_m=2.9, **_UP) + _S("front", "balcony", 35.4, width_m=2.6, bracket=True, **_UP)
    S += _S("front", "dormer", 11.4, 14, 16.6, 19.2, 22.8, 25.4, 28.0, 30.6, sill_m=14.0)
    S += _S("back", "dormer", 14.0, 17.0, 20.2, 23.4, 26.2, sill_m=14.0)
    S += _S("back", "window", 14.0, 17.0, 23.4, width_m=1.5) + _S("back", "window", 20.2, width_m=2.2) + _S("back", "door", 15.2, 27.4, width_m=1.4)
    S += _S("back", "stair", 11.5, 31.2, width_m=2.2, levels=[0, 1, 2, 3]) + _S("back", "door", 11.5, 31.2, width_m=1.5, height_m=2.4)
    S += _S("back", "window", 27.4, width_m=1.6, **_UP)
    S += [dict(s) for s in _S("back", "window", 8.8, width_m=1.0, **_UP)]
    P = [dict(side="back", from_m=10.5, to_m=12.6, low_m=4.2, high_m=13.5, color=dark),
         dict(side="back", from_m=10.5, to_m=12.6, low_m=0, high_m=3.9, color=orange),
         dict(side="back", from_m=29.6, to_m=32.7, low_m=3.8, high_m=13.5, color=dark),
         dict(side="back", from_m=29.6, to_m=32.7, low_m=0, high_m=3.8, color=orange)]
    return _estate(245843254, "Blok, ul. Chreptowicza 1", [22.9725579, 53.8371854], .2, orange, bodies, S,
        "shops about 4.1 m, end bodies about 14 m, the middle 16.8 m under a mansard on both sides.",
        "grey plaster with dark recesses and orange staircase fields, light balcony panels, a row of dormers on both sides, a sheet "
        "canopy over the shops; the street side is partly hidden by birches and its bay rhythm follows a 2019 view.",
        canopy=[["front", 3.2, 24]], paint=P, rail="#dfe2e4",
        signs=_sign("back", 19.5, "CHREPTOWICZA", "1", 4.25, .6))


def _chr3():
    orange, dark = "#e36a2c", "#5f636a"
    bodies, S, P = [], [], []
    for t, d in ((0, 0), (19.1, 5.65), (38.1, 11.0)):              # three identical sections stepping back from the street
        bodies += [dict(rect_m=[t + 10.4, t + 13.7, d + 1.3, d + 13.5], height_m=16.7, mansard_m=3.0),
                   dict(rect_m=[t + 4, t + 10.4, d + 1.3, d + 12.1], height_m=16.7, mansard_m=3.0, mansard_sides=["front"]),
                   dict(rect_m=[t + 7.5, t + 10.4, d + 10, d + 15.2], height_m=16.9)]
        S += _S("front", "window", t + 6.0, width_m=1.6) + _S("front", "balcony", t + 9.0, width_m=3.0, **_UP) + _S("front", "window", t + 12.2, width_m=1.5)
        S += _S("front", "dormer", t + 5.8, t + 8.8, sill_m=13.9)
        S += _S("front", "window", t + 1.6, t + 16.6, width_m=1.6) if t else _S("front", "window", 1.8, 16.4, width_m=1.6)
        # Courtyard side, seen at the eastern section: the staircase under the mansard, then a light bay and balconies.
        S += _S("back", "stair", t + 11.8, width_m=2.2) + _S("back", "door", t + 11.8, width_m=1.5, height_m=2.4)
        S += _S("back", "dormer", t + 11.0, t + 12.7, width_m=1.5, sill_m=13.9)
        S += _S("back", "window", t + 9.7, width_m=.7) + _S("back", "window", t + 8.4, width_m=1.1) + _S("back", "balcony", t + 6.1, width_m=2.3, **_UP)
        S += _S("back", "window", t + 2.4, width_m=1.6) + _S("back", "window", t + 16, width_m=1.6)
        P += [dict(side="back", from_m=t + 10.6, to_m=t + 12.95, low_m=0, high_m=3.7, color=orange),
              dict(side="back", from_m=t + 10.6, to_m=t + 12.95, low_m=3.7, high_m=13.5, color=dark)]
    return _estate(245843629, "Blok, ul. Chreptowicza 3", [22.9734874, 53.8369000], 16.3, orange, bodies, S,
        "three stepped sections, 16.7 m under mansards with 13.7 m links between them.",
        "grey plaster with dark staircase fields, orange accents and light balcony panels like the neighbouring number 1. Trees hide "
        "most of both fronts, so window and balcony positions are estimates based on the outline and that neighbour.",
        base=13.7, paint=P, rail="#dfe2e4")


def _tax_office():
    """Two buildings in one outline: the office of yellow brick on Zabia and, behind it, the plastered walls of the Jatke
    Klojz, the butchers' prayer house of 1925-1928, with its brick eaves cornice still showing."""
    yellow, red, cream, white, ochre, old = "#cfae6c", "#8a3f35", "#d8d2c2", "#e9e7e0", "#e3cd92", "#7d4337"
    tile, sheet = "#8d4a3e", "#a5473c"
    brick = dict(pattern="brick")
    bodies = [dict(rect_m=[13.7, 39.65, 0, 12.75], height_m=8.3, color=yellow, plinth_m=1.65, **brick),
              dict(rect_m=[11.8, 13.7, .7, 6.3], height_m=8.3, color=cream, plinth_m=1.65, **brick),
              dict(rect_m=[38.6, 42, 4.8, 12.8], height_m=8.0, color=yellow, plinth_m=1.2, **brick),
              dict(rect_m=[20.6, 25.6, 2.4, 13.1], height_m=12.4, color=cream, **brick),
              dict(rect_m=[42, 51.2, 4.3, 12.9], height_m=4.3, color=yellow, plinth_m=.7, **brick),
              dict(rect_m=[7.8, 18.8, 18.8, 36.3], height_m=7.2, color=white, plinth_m=1.0),
              dict(rect_m=[-.2, 10.7, 12.5, 23.3], height_m=7.8, color=white, plinth_m=1.0)]
    roofs = [dict(rect_m=[13.7, 39.6, 0, 12.7], kind="gable", eave_m=8.3, ridge_m=15.2, overhang_m=.4, color=tile, gable=yellow, **brick),
             dict(rect_m=[11.8, 18, .7, 6.3], kind="gable", eave_m=8.3, ridge_m=12.2, overhang_m=.2, color=tile, gable=cream, **brick),
             dict(rect_m=[36, 42, 4.8, 12.8], kind="gable", eave_m=8.0, ridge_m=12.6, overhang_m=.2, color=tile, gable=yellow, **brick),
             dict(rect_m=[20.6, 25.6, 2.4, 13.1], kind="gable", ridge="perpendicular", eave_m=12.4, ridge_m=15.4, overhang_m=.2, color=tile, gable=cream, **brick),
             dict(rect_m=[41.4, 51.1, 4.3, 12.8], kind="hip", eave_m=4.3, ridge_m=9.4, overhang_m=.45, color=tile),
             dict(rect_m=[7.8, 18.8, 15.5, 36.15], kind="gable", ridge="perpendicular", eave_m=7.2, ridge_m=10.4, overhang_m=.5, color=sheet, gable=white),
             dict(rect_m=[0, 13.3, 12.5, 23.2], kind="gable", eave_m=7.8, ridge_m=10.5, overhang_m=.4, color=sheet, gable=white)]
    rail = "#33302e"
    blocks = [dict(rect_m=[20.4, 23.2, -.9, 1.05], from_m=3.9, to_m=8.8, color=red, top=red, **brick),
              dict(rect_m=[23.2, 25.6, -.5, 1.05], from_m=3.9, to_m=8.8, color=cream, top=red, **brick),
              dict(rect_m=[20.5, 25.6, 1.0, 2.4], from_m=8.2, to_m=8.8, color=red, top=red, **brick),
              dict(rect_m=[20.6, 25.5, -.8, 1.05], from_m=-.3, to_m=.45, color=red, top=red, **brick),
              *[dict(rect_m=[20.4, 25.6, -.5, -.44], from_m=y, to_m=y + .06, color=rail, top=rail) for y in (9.1, 9.4, 9.75)],
              *[dict(rect_m=[t, t + .05, -.5, -.44], from_m=8.8, to_m=9.8, color=rail, top=rail) for t in (20.4, 21.45, 22.5, 23.55, 24.6, 25.55)],
              *[dict(rect_m=r, from_m=12.5, to_m=15.9 + x, color=yellow, top=old, **brick) for r, x in
                (([27.3, 28.5, 3.2, 4.2], 0), ([34.6, 35.8, 3.2, 4.2], 0), ([17.2, 18.3, 8.6, 9.6], .2), ([30.5, 31.6, 8.8, 9.8], .2))],
              dict(rect_m=[44.4, 45.4, 5.8, 6.8], from_m=5, to_m=9.6, color=yellow, top=old, **brick),
              *[dict(rect_m=[t, t + .7, 18.6, 19.5], from_m=9, to_m=11.4, color=yellow, top=old) for t in (2, 5, 9)],
              # the stepped brick eaves cornice of the prayer house, with short returns on the gable
              *[dict(rect_m=[a, b, d, 36.4], from_m=y, to_m=y + .24, color=old, top=old, **brick) for a, b, d, y in
                ((18.75, 18.95, 18.9, 6.45), (18.75, 19.1, 18.9, 6.69), (7.65, 7.85, 23.3, 6.45), (7.5, 7.85, 23.3, 6.69))],
              *[dict(rect_m=[a, b, 36.1, 36.45], from_m=6.45, to_m=6.93, color=old, top=old, **brick) for a, b in ((17.7, 19.1), (7.5, 8.9))]]
    eight = (26.5, 28.1, 29.7, 31.6, 33.2, 34.8, 36.7, 38.3)
    low, high = dict(levels=[0], sill_m=1.75, height_m=2.15, width_m=1.15), dict(levels=[0], sill_m=5.8, height_m=1.5, width_m=1.1)
    S = []
    for rows in (low, high):
        S += _S("front", "window", *eight, 19.3, 17.7, **rows) + _S("front", "window", 15.2, **dict(rows, width_m=.7, height_m=.9))
        S += _S("back", "window", 27.9, 30.2, 32.5, 34.8, 37.1, **rows)
        S += _S("left", "window", 3.5, **dict(rows, width_m=1.8, height_m=1.7)) + _S("left", "window", 7.6, 9.2, **rows)
        S += _S("left", "window", 34.1, **dict(rows, sill_m=rows["sill_m"] - .6, height_m=1.5, width_m=1.6))
        S += _S("back", "window", 5.9, 3.9, **dict(rows, sill_m=rows["sill_m"] - .4, height_m=1.5, width_m=1.2))
        S += _S("front", "window", 7.2, 3.0, **dict(rows, sill_m=rows["sill_m"] - .4, height_m=1.5, width_m=1.3))
    S += _S("front", "window", 21.8, levels=[0], sill_m=5.7, height_m=2.0, width_m=1.9, out_m=1.95) + _S("front", "window", 24.4, levels=[0], sill_m=5.6, height_m=1.9, width_m=1.8, out_m=1.55)
    S += _S("front", "door", 22.9, width_m=1.7, height_m=2.6, sill_m=.45, color="#e6e8ea") + _S("front", "window", 21.4, 24.8, levels=[0], sill_m=1.3, height_m=1.8, width_m=.9)
    S += _S("front", "window", 22.4, 24.0, levels=[0], sill_m=10.2, height_m=1.5, width_m=.9)
    S += _S("left", "window", 5.4, 7.2, levels=[0], sill_m=10.9, height_m=1.2, width_m=1.0, wall_m=7.9, from_m=12.9) + _S("right", "window", 5.4, 6.9, levels=[0], sill_m=11.4, height_m=1.1, width_m=.9, wall_m=8.15, from_m=41.95)
    S += _S("front", "window", 45.6, 47.6, levels=[0], sill_m=1.6, height_m=1.4, width_m=1.1) + _S("right", "window", 7.4, levels=[0], sill_m=1.5, height_m=1.6, width_m=1.3)
    # The prayer house: gable towards Jonkajtysa, the courtyard side with its canopied door, the side towards the square.
    S += _S("back", "window", 16.4, levels=[0], sill_m=4.4, height_m=1.5, width_m=1.2) + _S("back", "window", 14.0, levels=[0], sill_m=4.4, height_m=1.5, width_m=.85)
    S += _S("back", "window", 13.3, levels=[0], sill_m=8.1, height_m=1.0, width_m=.75, wall_m=6) + _S("back", "window", 15.7, levels=[0], sill_m=1.2, height_m=.9, width_m=1.3)
    S += _S("left", "window", 29.8, 27.2, 24.9, levels=[0], sill_m=4.4, height_m=1.5, width_m=1.1) + _S("left", "window", 24.9, levels=[0], sill_m=1.4, height_m=1.2, width_m=1.0)
    S += _S("left", "door", 29.4, width_m=1.1, height_m=2.2, sill_m=.8, steps=4, color="#7a4a2e") + _S("right", "window", 32.5, 28.4, 24.2, levels=[0], sill_m=4.2, height_m=1.7, width_m=1.0)
    blocks.append(dict(rect_m=[5.9, 7.8, 24.6, 30.2], from_m=3.35, to_m=3.5, color=old, top=sheet))
    P = [dict(side="left", from_m=31.0, to_m=33.0, low_m=2.9, high_m=6.4, color=ochre), dict(side="left", from_m=25.8, to_m=26.4, low_m=1.1, high_m=6.4, color=ochre),
         dict(side="back", from_m=8.6, to_m=17.3, low_m=3.7, high_m=6.4, color=ochre), dict(side="right", from_m=19.3, to_m=35.6, low_m=1.1, high_m=6.4, color=ochre),
         dict(side="left", from_m=2.7, to_m=4.3, low_m=1.7, high_m=8.2, color=red, pattern="brick"), dict(side="front", from_m=1.9, to_m=4.4, low_m=1.1, high_m=7.4, color=ochre)]
    e = _estate(250102563, "Urząd Skarbowy, ul. Żabia 7 (w tylnym skrzydle dawna synagoga Jatke Klojz)", [22.9764577, 53.8431164], -36, red, bodies, S,
        "office ridge 15.2 m and eaves 8.3 m, low wing 9.4 m, the two rear wings with ridges of 10.4 m and eaves of 7-8 m.",
        "yellow brick with red and cream accents and a projecting entrance on Zabia; plastered rear wings under red sheet, with an old "
        "brick cornice. The rear wing with the gable towards Jonkajtysa is taken for the prayer house of 1925-1928, after local knowledge, "
        "Wikipedia and the 1966 memorial book; how the two rear wings split between old and new is an estimate.",
        base=4.4, paint=P, wall=white, niches=[[20.4, 25.7, -1, 1.0]],
        signs=[dict(side="front", at_m=21.8, base_m=b, height_m=.36, text=t, color="#f2f0ea", out_m=1.97) for t, b in (("URZĄD", 4.85), ("SKARBOWY", 4.2))])
    p = e["params"]
    p.update(roofs=roofs, blocks=blocks, skylights=[dict(roof=0, at_m=t, up=.2, side=-1, width_m=.8, length_m=1.3) for t in (27.2, 29.2, 31.6, 33.3, 36.4, 38.0)])
    p["colors"].update(plinth=red, base=white, roof="#6d6a66", frame="#f2f2ee", sheet="#5b4038")
    return e


E += [_wp47(), _wp51(), _wp53(), _chr1(), _chr3(), _tax_office()]

def _heating_chimneys(steel=(0, 0)):
    red, white = "#b23a32", "#e4e2db"
    return dict(target="building-osm-way-1281373650", recipe="estate_block", name="Komin ciepłowni MPEC (79 m)",
                anchors={"front": [22.986062, 53.834142]}, params=dict(
        front_at="front", base_m=.3, colors=dict(wall="#b9b5ab", roof="#a7a39a", trim=white, glass="#3a4850", plinth="#a7a39a"),
        bodies=[dict(rect_m=[0, 5.4, 0, 5.4], height_m=.3)],
        caps=[dict(kind="chimney", t_m=2.7, d_m=2.7, base_m=.2, width_m=5.3, top_m=3.9, height_m=79, color=white, iron="#5d5f61",
                   bands=[red, white, red, white, red, white, red],
                   gallery_m=[[23, "#5d5f61"], [38, "#c8962e"], [45, "#5d5f61"], [61, "#5d5f61"], [69, "#5d5f61"], [75.5, "#c8962e"]],
                   panels_m=[41.5, 47.5, 51, 57.5, 64]),
              dict(kind="chimney", t_m=steel[0], d_m=steel[1], base_m=0, width_m=1.5, top_m=1.2, height_m=33, color="#2f6fb4", strake="#2a63a3",
                   gallery_m=[[8.5, "#8b8f92"]])]),
        evidence="79 m, concrete, red and white from OpenStreetMap; the GUGiK surface model shows 81 m with its aerials. Seven equal bands, the "
                 "galleries and the aerials read off Street View of August 2024 (looked at, not copied). The second, steel chimney is blue "
                 "with a spiral fin there; its 33 m are the highest measured point, OpenStreetMap says 40 m.",
        sources=[dict(name="OpenStreetMap way 1281373650, node 11893036306; GUGiK NMPT", url="https://www.openstreetmap.org/way/1281373650",
                      license="ODbL", date="2026-12-18", status="Observed")])


E += [_heating_chimneys((-21.2, -27.0))]


def _sienkiewicza7():
    """A timber house: clipped gables, a gabled dormer and a glazed porch on the axis."""
    W, D = 12.2, 7.2
    board, wood, light, tile, brick, stone = "#74402f", "#a8683c", "#8a4f36", "#56625c", "#c4a58c", "#7d766c"
    timber = dict(pattern="timber")
    tall = dict(sill_m=.95, height_m=1.85, width_m=1.15, surround=True)
    st = [dict(side="front", at_m=t, **tall) for t in (1.5, 3.5, 8.7, 10.7)]
    st += [dict(side="left", at_m=d, **w) for d, w in ((2.2, tall), (5.6, dict(tall, width_m=.85, height_m=1.5, sill_m=1.3)))]
    st += [dict(side="left", at_m=3.5, sill_m=4.35, height_m=1.1, width_m=1.5, surround=True, wall_m=3)]
    st += [dict(side="right", at_m=3.6, sill_m=4.4, height_m=1.1, width_m=1.2, wall_m=3)]
    st += [dict(side="front", at_m=6.1, sill_m=4.15, height_m=1.25, width_m=1.35, surround=True, wall_m=5)]
    st += [dict(side="front", at_m=t, from_m=-2, sill_m=1.05, height_m=1.2, width_m=.5) for t in (5.05, 5.75, 6.45, 7.15)]
    st += [dict(side="front", at_m=t, from_m=-2, sill_m=2.42, height_m=.36, width_m=1.1) for t in (5.4, 6.8)]
    st += [dict(side=s, at_m=-.65, sill_m=1.05, height_m=1.2, width_m=.7, from_m=f) for s, f in (("left", 4), ("right", 8.5))]
    st += [dict(side="back", at_m=t, sill_m=1.0, height_m=1.4, width_m=1.1) for t in (3.8, 6.4, 10.2)]
    paint = [dict(side="left", from_m=.05, to_m=D - .05, low_m=3.08, high_m=3.24, color=wood, offset_m=.06)]
    paint += [dict(side="front", from_m=t - .03, to_m=t + .03, low_m=.25, high_m=2.4, color="#7a4526", start_m=-2) for t in (5.4, 6.1, 6.8)]
    return dict(target="building-osm-way-245895966", recipe="estate_block", name="Dom drewniany z gankiem, ul. Sienkiewicza 7",
                anchors={"front": [22.9845261, 53.8451546]}, params=dict(
        front_at="front", outline_m=[[0, W, 0, D], [2.4, 7.8, D, 9.4], [4.6, 7.6, -1.3, 0]], base_m=.12, colors=dict(wall=board, roof=tile, trim=wood, frame=wood, glass="#3b4a50", plinth=stone, base=stone, sheet=tile, accent=wood),
        bodies=[dict(rect_m=[0, W, 0, D], height_m=3.2, plinth_m=.5, **timber),
                dict(rect_m=[4.8, 7.4, 0, 3.4], height_m=5.6, plinth_m=.5, **timber),
                dict(rect_m=[2.4, 7.8, D, 9.4], height_m=3.2, plinth_m=.5, **timber),
                dict(rect_m=[4.6, 7.6, -1.3, 0], height_m=2.95, plinth_m=.22, color=wood, pattern="timber_upright")],
        roofs=[dict(rect_m=[0, W, 0, D], kind="half_hip", hip_from=.62, eave_m=3.2, ridge_m=7.9, overhang_m=.45, gable=light, **timber),
               dict(rect_m=[4.8, 7.4, -.1, 3.6], kind="gable", ridge="perpendicular", eave_m=5.6, ridge_m=7.3, overhang_m=.3, gable=light, pattern="timber_upright"),
               dict(rect_m=[2.4, 7.8, 3.6, 9.4], kind="gable", ridge="perpendicular", eave_m=3.2, ridge_m=6.6, overhang_m=.35, gable=light, **timber),
               dict(rect_m=[4.6, 7.6, -1.3, .3], kind="hip", eave_m=2.95, ridge_m=3.5, overhang_m=.22)],
        blocks=[dict(rect_m=[W, W + .07, .05, D - .05], from_m=-.3, to_m=3.2, color=brick, top=brick, pattern="brick"),
                dict(rect_m=[8.1, 8.75, 3.9, 4.5], from_m=6.5, to_m=8.9, color="#cdb694", top="#8a7d6c", pattern="brick")],
        stacks=st, paint=paint),
        evidence="Seen in Street View of 2012, 2019 and 2024 (looked at, not copied): boards, clipped gables, dormer, porch, "
                 "brick right end. Length and the rear wing from the GUGiK orthophotos of 2012-2020, which show about 1.6 m more than the mapped outline. "
                 "Windows at the back and beside the left corner are estimated.",
        sources=[dict(name="Google Street View 2012, 2019, 2024; GUGiK orthophotos and NMPT (visual reference)", url="https://mapy.geoportal.gov.pl/",
                      license="Reference only", date="2026-12-18", status="Observed")])


def _parsonage():
    """The old Evangelical parsonage: a narrow house, its clipped gable and a balcony on scrolled brackets towards the street, a lower wing aside."""
    W, D, R = 5.3, 13, 9.0
    grey, pale, tin, white, iron, door = "#75716a", "#b7b2a6", "#7a3b34", "#eceae3", "#2c2b2b", "#4d2c31"
    tall = dict(sill_m=4.55, height_m=1.95, width_m=1.2, surround=True)
    low = dict(sill_m=1.35, height_m=1.85, width_m=1.2, surround=True)
    st = [dict(side="front", at_m=2.65, sill_m=4.3, height_m=2.4, width_m=1.5, surround=True, lintel=True),
          dict(side="front", at_m=2.65, kind="door", sill_m=.9, height_m=2.35, width_m=1.3, steps=4),
          *(dict(side="front", at_m=t, sill_m=1.5, height_m=1.7, width_m=.5, surround=True) for t in (1.35, 3.95)),
          dict(side="front", at_m=7.2, **dict(tall, width_m=1.1))]
    st += [dict(side="left", at_m=d, **w) for d in (5.4, 9.8) for w in (tall, low)]
    st += [dict(side="right", at_m=d, **w) for d in (10.4,) for w in (tall, low)] + [dict(side="right", at_m=5, **tall)]
    st += [dict(side="back", at_m=2.65, **w) for w in (tall, low)]
    blocks = [dict(rect_m=[.65, 4.65, -1.15, 0], from_m=3.98, to_m=4.2, color=pale, top=pale)]
    for t in (.75, 4.25):                                        # the scrolled brackets, in steps
        blocks += [dict(rect_m=[t, t + .3, -out, 0], from_m=a, to_m=b, color=pale, top=pale) for out, a, b in (
            (1.0, 3.66, 3.98), (.78, 3.4, 3.66), (.46, 3.1, 3.4), (.3, 2.75, 3.1), (.42, 2.45, 2.75))]
    for y in (4.28, 5.2):                                        # the wrought railing: two rails, uprights and a lozenge band
        blocks += [dict(rect_m=r, from_m=y, to_m=y + .05, color=iron, top=iron) for r in ([.68, 4.62, -1.12, -1.07], [.68, .73, -1.12, 0], [4.57, 4.62, -1.12, 0])]
    blocks += [dict(rect_m=[.68 + .197 * k, .705 + .197 * k, -1.11, -1.08], from_m=4.2, to_m=5.22, color=iron, top=iron) for k in range(21)]
    blocks += [dict(rect_m=[x, x + .025, -1.1 + .22 * k, -1.075 + .22 * k], from_m=4.2, to_m=5.22, color=iron, top=iron) for x in (.69, 4.58) for k in range(5)]
    blocks += [dict(rect_m=[.68 + .394 * k, .84 + .394 * k, -1.115, -1.075], from_m=4.6, to_m=4.8, color=iron, top=iron) for k in range(10)]
    blocks += [dict(rect_m=[.9, 1.5, 3.2, 3.8], from_m=8, to_m=11, color="#8a5340", top="#6b665d", pattern="brick"),
               dict(rect_m=[7.6, 8.1, 5.3, 5.8], from_m=8, to_m=10, color="#6d6a64", top="#55524d")]
    return dict(target="building-osm-way-245946336", recipe="estate_block", name="Dawna plebania ewangelicka, ul. Kilińskiego 10",
                anchors={"front": [22.9830941, 53.8448736]}, params=dict(
        front_at="front", outline_m=[[0, W, 0, D], [W, R, 2.2, 7.8]], base_m=.1,
        colors=dict(wall=grey, roof=tin, trim=white, frame=white, glass="#56626c", plinth="#65625c", base=grey, sheet=grey, accent=pale, door=door),
        bodies=[dict(rect_m=[0, W, 0, D], height_m=7.4, plinth_m=.9), dict(rect_m=[W, R, 2.2, 7.8], height_m=6.8, plinth_m=.9)],
        roofs=[dict(rect_m=[0, W, 0, D], kind="half_hip", hip_from=.5, ridge="perpendicular", eave_m=7.4, ridge_m=10.6, overhang_m=.6, verge_m=[1.0, .5], gable=grey),
               dict(rect_m=[2.6, R, 2.2, 7.8], kind="half_hip", hip_from=.55, eave_m=6.8, ridge_m=9.4, overhang_m=.5, gable=grey)],
        blocks=blocks, stacks=st,
        paint=[dict(side="front", from_m=.02, to_m=W - .02, low_m=3.96, high_m=4.06, color="#8b877f", offset_m=.05)]),
        evidence="Local knowledge, told to this project: it was the parsonage of the Evangelical church that stood next door; no written source found yet. "
                 "Street front from Street View of September 2024 (looked at, not copied): grey plaster, clipped gable under a deep hood, a wrought balcony on "
                 "scrolled brackets, the lower wing. Depth and roofs from the GUGiK orthophotos of 2012-2019 and the surface model (top about 10.5 m). "
                 "The outline follows the photographs, not the map; the right and rear walls are estimated.",
        sources=[dict(name="Google Street View 2024; GUGiK orthophotos and NMPT (visual reference)", url="https://mapy.geoportal.gov.pl/",
                      license="Reference only", date="2026-12-18", status="Observed")])


def _wojska13():
    """A guest house over shops: a wide low gable between two dormers, two long balconies, a dark rusticated ground floor."""
    W, D, B = 13.7, 12.65, 16.75
    wall, dark, sheet, iron, rim = "#8f8c86", "#4b4a4a", "#34393d", "#b9bcbe", "#5d5c5a"
    glass = dict(color="#5c676c")
    st = [dict(side="front", at_m=t, sill_m=4.35, height_m=1.6, width_m=1.35, surround=True) for t in (1.95, 11.75)]
    st += [dict(side="front", at_m=t, sill_m=7.75, height_m=1.25, width_m=1.15) for t in (2.0, 11.7)]
    st += [dict(side="front", at_m=t, kind="door", sill_m=3.65, height_m=2.4, width_m=2.2, color="#4e5960") for t in (5.35, 8.35)]
    st += [dict(side="front", at_m=t, kind="door", sill_m=6.95, height_m=2.05, width_m=1.8, color="#4e5960") for t in (5.5, 8.2)]
    st += [dict(side="front", at_m=t, sill_m=.45, height_m=2.0, width_m=w) for t, w in ((3.9, 1.7), (6.1, 1.7), (8.7, 2.2))]
    st += [dict(side="front", at_m=t, kind="door", sill_m=.1, height_m=2.35, width_m=1.3, steps=1, color="#3d464b") for t in (1.9, 11.6)]
    st += [dict(side="back", at_m=t, sill_m=y, height_m=1.4, width_m=1.3) for t in (2, 5.6, 8.1, 11.7) for y in (1.1, 4.3, 7.4)]
    st += [dict(side="right", at_m=6.3, sill_m=8.3, height_m=.9, width_m=.8)]
    blocks = []
    for t0, t1, y in ((3.1, 10.6, 3.5), (4.2, 9.5, 6.8)):         # the balconies: a slab, two rails and thin uprights
        blocks.append(dict(rect_m=[t0, t1, -1.15, 0], from_m=y - .18, to_m=y, color=dark, top="#8b8a87"))
        for h in (.12, 1.0):
            blocks += [dict(rect_m=r, from_m=y + h, to_m=y + h + .05, color=iron, top=iron) for r in ([t0, t1, -1.14, -1.09], [t0, t0 + .05, -1.14, 0], [t1 - .05, t1, -1.14, 0])]
        n = round((t1 - t0) / .26)
        blocks += [dict(rect_m=[x, x + .03, -1.13, -1.1], from_m=y, to_m=y + 1.02, color=iron, top=iron) for k in range(n + 1) for x in [t0 + (t1 - t0 - .03) * k / n]]
    blocks += [dict(rect_m=[.2, 3.6, -.12, 0], from_m=2.75, to_m=3.2, color="#3f9a3c", top="#3f9a3c"),
               dict(rect_m=[10.5, 13.5, -.12, 0], from_m=2.7, to_m=3.45, color="#26272a", top="#26272a")]
    side = [dict(rect_m=[t0, t1, d0, d1], height_m=9.1, plinth_m=0) for t0, t1 in ((.75, 3.25), (10.45, 12.95)) for d0, d1 in ((.25, 3.6), (9, 12.6))]
    roofs = [dict(rect_m=[0, W, 0, D], kind="gable", ridge="parallel", eave_m=7.3, ridge_m=10.9, overhang_m=.35, gable=wall),
             dict(rect_m=[3.7, 10, 0, B], kind="gable", ridge="perpendicular", eave_m=9.35, ridge_m=10.95, overhang_m=.45, verge_m=.6, gable=wall)]
    roofs += [dict(rect_m=[t0, t1, d0, d1], kind="gable", ridge="perpendicular", eave_m=9.1, ridge_m=10.0, overhang_m=.3, verge_m=[.3, .3], gable=wall)
              for t0, t1 in ((.75, 3.25), (10.45, 12.95)) for d0, d1 in ((.25, 5.4), (7.3, 12.6))]
    return dict(target="building-osm-way-245869187", recipe="estate_block", name="Dom z noclegami i sklepami, ul. Wojska Polskiego 13",
                anchors={"front": [22.9776107, 53.8421624]}, params=dict(
        front_at="front", base_m=3.2,
        colors=dict(wall=wall, roof=sheet, trim=rim, frame="#2f3236", glass="#5f6d75", plinth="#3a3a3b", base=dark, sheet=sheet, accent=iron, door="#3d464b"),
        bodies=[dict(rect_m=[0, W, 0, D], height_m=7.3, plinth_m=.4), dict(rect_m=[3.7, 10, 0, B], height_m=9.35, plinth_m=.4), *side],
        roofs=roofs, blocks=blocks, stacks=st,
        paint=[dict(side="front", from_m=.02, to_m=W - .02, low_m=y, high_m=y + .04, color="#2f2f30", offset_m=.04) for y in (.75, 1.35, 1.95, 2.55)]),
        evidence="Street front from Street View of September 2017 and 2024 (looked at, not copied): three gables, two balconies, the dark ground floor with shops. "
                 "Plan from OpenStreetMap, heights from the GUGiK surface model (ridge about 11 m). The back, the rear dormers and the storey heights are estimated.",
        sources=[dict(name="Google Street View 2017, 2024; GUGiK NMPT (visual reference)", url="https://www.geoportal.gov.pl/",
                      license="Reference only", date="2026-12-18", status="Observed")])


def _rynek7():
    """A long low shop house with its ridge along the square, large shop windows and a tiled terrace with two stairs; a wing in the yard."""
    W, D, B = 13.8, 11.6, 26.0
    wall, tile, roof, grey = "#d0a189", "#a05c40", "#77604f", "#9b9186"
    st = [dict(side="front", at_m=1.35, kind="door", sill_m=.95, height_m=3.0, width_m=1.5, color="#7fa3b5"),
          dict(side="front", at_m=5.2, kind="door", sill_m=.95, height_m=2.7, width_m=1.5, color="#3b4146"),
          dict(side="front", at_m=8.1, kind="door", sill_m=.95, height_m=2.7, width_m=1.5, color="#3b4146"),
          *(dict(side="front", at_m=t, sill_m=1.45, height_m=2.2, width_m=w) for t, w in ((10.3, 1.9), (12.5, 1.6)))]
    st += [dict(side="left", at_m=d, sill_m=1.5, height_m=1.5, width_m=1.2) for d in (15, 18.5, 22)]
    # The yard wing towards the south: four axes with a door on steps in the second (monument card of 2025); the gables of
    # the house blind below.
    st += [dict(side="right", at_m=d, sill_m=1.5, height_m=1.5, width_m=1.2, from_m=20) for d in (13.4, 19.4, 22.6)]
    st += [dict(side="right", at_m=16.4, kind="door", sill_m=0, height_m=2.2, width_m=1.0, from_m=20, steps=3)]
    st += [dict(side="back", at_m=t, sill_m=1.4, height_m=1.5, width_m=1.2) for t in (9, 11.8)]
    # The windows in the gables (card of 2025): one to the north, two to the south. A stack finds its wall at `wall_m`, a level
    # within the walls: the gables stand above the bodies' eaves, where no wall is found at the window's own height.
    st += [dict(side="left", at_m=5.8, sill_m=5.6, height_m=1.0, width_m=.8, wall_m=3.0)]
    st += [dict(side="right", at_m=d, sill_m=5.4, height_m=.9, width_m=.7, wall_m=3.0) for d in (4.4, 7.2)]
    blocks = [dict(rect_m=[3.9, 13.6, -2.1, 0], from_m=-.4, to_m=.9, color=tile, top="#8c5a45")]
    blocks += [dict(rect_m=[3.9 - .32 * (k + 1), 3.9 - .32 * k, -2.1, 0], from_m=-.4, to_m=.9 - .18 * (k + 1), color=tile, top="#8c5a45") for k in range(4)]
    blocks += [dict(rect_m=[4.4, 6.4, -2.1 - .32 * (k + 1), -2.1 - .32 * k], from_m=-.4, to_m=.9 - .18 * (k + 1), color=tile, top="#8c5a45") for k in range(4)]
    iron = "#57595b"
    blocks += [dict(rect_m=[6.6, 13.6, -2.08, -2.03], from_m=y, to_m=y + .05, color=iron, top=iron) for y in (1.35, 1.8)]
    blocks += [dict(rect_m=[t, t + .05, -2.08, -2.03], from_m=.9, to_m=1.85, color=iron, top=iron) for t in (6.6, 8.35, 10.1, 11.85, 13.55)]
    blocks += [dict(rect_m=[2.45, 4.1, -.05, 0], from_m=1.3, to_m=3.9, color="#4f8fae", top="#4f8fae")]
    return dict(target="building-osm-way-244869487", recipe="estate_block", name="Kamienica sklepowa, Rynek Zygmunta Augusta 7",
                anchors={"front": [22.9794372, 53.8436353]}, params=dict(
        front_at="front", base_m=.1, outline_m=[[0, W, 0, D], [0, 6.8, D, B]],
        colors=dict(wall=wall, roof=roof, trim="#8f7263", frame="#e9e6df", glass="#56626a", plinth=tile, base=wall, sheet="#5d5048", accent=iron, door="#3b4146"),
        bodies=[dict(rect_m=[0, W, 0, D], height_m=4.75, plinth_m=.9), dict(rect_m=[0, 6.8, D, B], height_m=4.3, color=grey, plinth_m=.5)],
        roofs=[dict(rect_m=[0, W, 0, D], kind="gable", ridge="parallel", eave_m=4.75, ridge_m=8.9, overhang_m=.45, gable=grey),
               dict(rect_m=[0, 6.8, 8, B], kind="gable", ridge="perpendicular", eave_m=4.3, ridge_m=7.2, overhang_m=.35, gable=grey)],
        blocks=blocks, stacks=st),
        evidence="Front from public panoramas of June 2016 and Street View of September 2024 (looked at, not copied): peach plaster, brown sheet roof, a terracotta "
                 "terrace with stairs, shop windows, a grey bare gable. Ridge direction and heights from the GUGiK surface model (eaves about 4.8 m, ridge 8.9 m). "
                 "Opening sizes, the painted panel (one plain field) and the yard side are estimated. After the municipal monument card of 2025: the gables "
                 "blind below with windows in the gables, one to the north and two to the south, the yard wing's southern side of four axes with a door on steps "
                 "in the second; their exact places are estimates.",
        sources=[dict(name="Google Maps panoramas 2016, 2024; GUGiK NMPT (visual reference)", url="https://www.geoportal.gov.pl/",
                      license="Reference only", date="2026-12-18", status="Observed"),
                 dict(name="Gminna ewidencja zabytków, karta adresowa (Urząd Miejski w Augustowie), 2025: Rynek Zygmunta Augusta 7",
                      url="https://bip.um.augustow.pl/resource/28427/RZA+7.pdf", license="public record; consulted as reference", date="2025-09", status="Observed")])


E += [_sienkiewicza7(), _parsonage(), _wojska13(), _rynek7()]


# Streets walked house by house in Street View; each file holds its fronts and the date range of every house.
import importlib.util
import sys
for _street in ("market", "maja", "mostowa", "wojska", "zygmuntowska", "jonkajtysa", "rybacka", "lazienna", "kosciuszki", "raginisa", "kwasna", "nadrzeczna", "portowa", "wybickiego", "zarzecze", "partyzantow", "kasztanowa", "dabrowskiego", "garncarska", "ogrodowa", "wiejska", "zytnia", "jarzebinowa", "cicha", "pawla", "rajgrodzka", "lipowiec", "konopnickiej", "swierkowa", "staszica", "koszary", "slowackiego", "konarskiego", "listopada", "ulica_nad_netta", "zeglarska", "wioslarska", "borki", "wypusty", "grzybieniowa", "uzdrowisko", "robotnicza", "hospicjum", "przemyslowa", "piwna", "port", "westerplatte", "turystyczna", "partyzantow_drewno", "baraki_most", "deski", "turystyczna_lesnicy", "hotele", "hotele_astra", "ziolowa", "bloki_arnikowa", "wczasowa", "domki", "szkolna", "flota", "biura", "klubowa", "wojska_bloki", "wojska_domy", "schematy3", "plebania_drewniana", "schematy5", "rynek_9_10", "lanowa", "wojska_reszta", "schematy6", "schematy7", "schematy8", "schematy9", "schematy10", "schematy11", "schematy12", "schematy13", "schematy14", "schematy15", "schematy16", "schematy17", "schematy18", "schematy19", "schematy20", "schematy21", "schematy22", "schematy23", "schematy24", "schematy25", "schematy26", "schematy27", "schematy28", "schematy29", "schematy30", "schematy31", "schematy32", "schematy33", "schematy34", "schematy35", "schematy36", "schematy37", "schematy38", "schematy39", "schematy40", "skrzydla", "wojska_rogi"):
    _spec = importlib.util.spec_from_file_location(_street, f"tools/{_street}.py")
    _module = sys.modules[_street] = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_module)
    _new = _module.entries(globals())
    E = [e for e in E if e["target"] not in {n["target"] for n in _new}] + _new
    open(f"heritage/dates-{_street}.json", "w").write(json.dumps(_module.dates(), ensure_ascii=False, indent=1) + "\n")

# Entries written street by street in tools/today.py.
_spec = importlib.util.spec_from_file_location("today", "tools/today.py")
_today = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_today)
_have = {e["target"] for e in E}
E += [e for e in _today.entries(globals()) if e["target"] not in _have]
_spec = importlib.util.spec_from_file_location("studzieniczna", "tools/studzieniczna.py")
_studzieniczna = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_studzieniczna)
_spec = importlib.util.spec_from_file_location("wskazane", "tools/wskazane.py")
_wskazane = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_wskazane)
_spec = importlib.util.spec_from_file_location("podworka", "tools/podworka.py")
_podworka = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_podworka)
_spec = importlib.util.spec_from_file_location("baraki", "tools/baraki.py")
_baraki = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_baraki)
_new = _studzieniczna.houses(globals(), _today) + _wskazane.houses(globals(), _today) + _podworka.houses(globals(), _today) + _baraki.houses(globals(), _today)
import willa  # noqa: E402
_new += willa.houses(globals(), _today)
import z_profilu  # noqa: E402
_new += z_profilu.entries(entry)
import chreptowicza  # noqa: E402
_new += chreptowicza.entries(entry)
E = [e for e in E if e["target"] not in {n["target"] for n in _new}] + _new

# Whole streets recorded house by house (tools/street_auto.py); a hand-made entry above always wins.
import os
if os.path.exists("heritage/street_auto.json"):
    have = {e["target"] for e in E}
    have |= {k for k, v in json.load(open("area.json"))["building_overrides"].items() if v.get("absent")}      # mapped, but no longer standing
    E += [e for e in json.load(open("heritage/street_auto.json")) if e["target"] not in have]

# Roofs whose ridge the height model shows running the other way (tools/roof_check.py).
for _way, _parts, _ridge in (("244872038", (1,), "parallel"), ("241440043", (0, 2), "parallel"), ("244870154", (0,), "parallel"), ("245869499", (0,), "parallel"),
                             ("245868093", (0,), "parallel"), ("244877279", (0,), "parallel"), ("244877280", (0,), "parallel")):
    for _e in E:
        if _e["target"].endswith("-" + _way):
            for _k in _parts:
                _e["params"]["roof"]["parts"][_k]["ridge"] = _ridge
for _e in E:                                       # Wojska Polskiego 15: the tall bay in the middle, doors at both ends, seen in Street View 2017 and 2024
    if _e["target"].endswith("-245869186"):
        _e["params"]["front"] = dict(bays_t_m=[2.9, 4.6, 8.2, 10.0], doors=[dict(t_m=1.3, width_m=1.0, height_m=2.3, steps=3), dict(t_m=11.7, width_m=1.05, height_m=2.3, steps=3)],
                                     gables=[dict(t0_m=4.0, t1_m=9.1, eave_m=6.3, peak_m=8.15, kind="gable", window=dict(width_m=1.5, height_m=1.15, sill_m=5.15))])
        for _s in _e["params"]["storeys"]:
            _s["bays_t_m"] = [2.9, 4.6, 8.2, 10.0]

# Brick churches read off the photographs: the coursing is drawn over their wall colour.
for _e in E:
    if _e["target"].rsplit("-", 1)[-1] in {"245960751", "1414649447", "244227221"}:
        _e["params"].setdefault("walls", "brick")
    if _e["target"].endswith("-243385804"):        # the church at Studzieniczna is clad in upright boards
        _e["params"]["walls"] = "timber_upright"
        for _b in _e["params"].get("blocks", []):
            if _b.get("pattern") == "timber":
                _b["pattern"] = "timber_upright"

import fronty4  # noqa: E402  (adds the houses found by measurement to the register of fronty.py)
import fronty5  # noqa: E402,F401  (and the blank walls of small streets)
import fronty6  # noqa: E402,F401  (and the houses drawn only in part)
import fronty7  # noqa: E402,F401  (and what the open list still held)
import na_miejscu  # noqa: E402

_town = na_miejscu.Town()
print("houses that do not stand:", fronty4.rearrange(E, na_miejscu.Frame, na_miejscu.Town(keep=fronty4.GONE)))
print("frames put on the right side of their outline:", na_miejscu.reframe(E))
print("boards:", sys.modules["deski"].apply(E))
from market import mellow, quiet  # noqa: E402
import sides  # noqa: E402

sides.SIDES = mellow(sides.SIDES)
sides.apply(E)
import boki  # noqa: E402

print("walls looked at again:", boki.apply(E))

import wspolne_dachy  # noqa: E402

print("halves put under one roof:", wspolne_dachy.apply(E))
import dachy  # noqa: E402

print("roofs mended:", dachy.apply(E))
import fronty  # noqa: E402
import fronty2  # noqa: E402,F401  (adds its houses to the register of fronty.py)
import fronty3  # noqa: E402,F401  (and the last of them)

print("fronts mended:", fronty.apply(E))
import karty  # noqa: E402

print("walls after the monument cards:", karty.apply(E))

for _e in E:                                       # walls out of sight: furnished like the front, not by an even row of bays
    _p = _e["params"]
    if _e["recipe"] == "town_house" and "quiet_sides" not in _p and _p.get("eave_m", 0) < 14 and (_q := quiet(_p, _e["target"].rsplit("-", 1)[-1])):
        _p["quiet_sides"] = _q

import smooth  # noqa: E402

_smoothed = smooth.apply(E)

import wiszace  # noqa: E402

_plans, _moved = wiszace.outlines("district.osm"), {}
_plans.update({k.rsplit("-", 1)[-1]: [(x * wiszace.KX, y * wiszace.KY) for x, y in r["outline"]] for k, r in json.load(open("outlines.json")).get("redrawn", {}).items()})
for _e in E:                                       # windows drawn in the line of the front where the wall stands back
    _ring = _plans.get(_e["target"].rsplit("-", 1)[-1], [])
    if _e["recipe"] == "town_house" and len(_ring) > 3 and (_n := wiszace.settle(_e, _ring)):
        _moved[_e["name"]] = _n
print(sum(_moved.values()), "windows put back on the wall of", len(_moved), "houses")
import odstepy  # noqa: E402

print(odstepy.apply(E), "blocks moved out of a plane they shared")
import krzaki  # noqa: E402

_grown = [krzaki.settle(_e, _plans.get(_e["target"].rsplit("-", 1)[-1], [])) for _e in E if len(_plans.get(_e["target"].rsplit("-", 1)[-1], [])) > 3 and _e.get("anchors")]
print(sum(_grown), "hanging plants brought down at", sum(map(bool, _grown)), "houses")
print(sum(_smoothed.values()), "slices smoothed on", len(_smoothed), "houses")

import na_scianie  # noqa: E402

print("plates laid on their wall, at houses:", na_scianie.apply(E, _town, na_miejscu.Frame))
print("gardens put in place:", na_miejscu.apply(E, _town))
import zielone  # noqa: E402

_ever = [zielone.settle(_e, _plans.get(_e["target"].rsplit("-", 1)[-1], [])) for _e in E if len(_plans.get(_e["target"].rsplit("-", 1)[-1], [])) > 3 and "front" in (_e.get("anchors") or {})]
print(sum(n for n, _ in _ever), "bushes that stay green at", sum(n > 0 for n, _ in _ever), "houses,", sum(n for _, n in _ever), "green boxes in leaf")

import po_obrysie  # noqa: E402
import stopnie  # noqa: E402

print("slabs of stepped roofs turned into slopes:", stopnie.apply(E))

import przymiar  # noqa: E402

print("eaves and ridges set at their measured heights:", przymiar.apply(E))
print("roofs ended at the outline of the walls:", po_obrysie.apply(E))

import wysokosci  # noqa: E402

print("heights set by the surface model all over the town:", wysokosci.apply(E))

import bryly  # noqa: E402

print("blocks, hand-drawn roofs and single faults set right:", bryly.apply(E))
import pomiar62  # noqa: E402

print("roofs set again by the surface model, round 62:", pomiar62.apply(E))
import rysunki63  # noqa: E402

print("houses drawn anew or set right, round 63:", rysunki63.apply(E, globals()))
import okapy64  # noqa: E402
import rysunki64  # noqa: E402

# the street frame counts metres from the middle of the town, the outlines above count them from the meridian: without this shift it may take the wrong side for the front
_near = {k: [(x - na_miejscu.LON * wiszace.KX, y - na_miejscu.LAT * wiszace.KY) for x, y in ring] for k, ring in _plans.items()}
print("eaves of the street and of the yard set each on its own, round 64:", okapy64.apply(E, lambda _m: okapy64.size(_m, _near, na_miejscu.Frame)))
print("houses drawn anew or set right, round 64:", rysunki64.apply(E, globals()))
import rysunki65  # noqa: E402

print("houses drawn by hand, round 65:", rysunki65.apply(E, globals(), lambda _m: okapy64.size(_m, _near, na_miejscu.Frame)))
import rysunki66  # noqa: E402

print("roofs of several ridges and whole houses lifted, round 66:", rysunki66.apply(E, globals(), lambda _m: rysunki66.plan_of(_m, _near, na_miejscu.Frame)))
import rysunki67  # noqa: E402

print("roofs of several ridges, pieces set right and houses moved, round 67:", rysunki67.apply(E, globals(), lambda _m: rysunki66.plan_of(_m, _near, na_miejscu.Frame)))
import rysunki68  # noqa: E402

print("halves of pairs, houses rebuilt and roofs of the side streets, round 68:", rysunki68.apply(E, globals(), lambda _m: rysunki66.plan_of(_m, _near, na_miejscu.Frame)))
print("cornices put under their roof:", len(bryly.cornices(E)))
print("cornices put under a roof without a rectangle of its own:", len(rysunki63.cornices(E, _near, na_miejscu.Frame)))
print("cornices of walls that run outside their roof:", pomiar62.cornices(E))
print("side walls without a second skin:", pomiar62.flush(E))

for _e in E:                                       # the sides in one order, so every run writes the same file
    if isinstance(_f := _e["params"].get("facades"), dict):
        _e["params"]["facades"] = {_s: _f[_s] for _s in sorted(_f, key=lambda s: (("front", "right", "back", "left").index(s) if s in ("front", "right", "back", "left") else 9, s))}
path = "architecture.json"
# architecture.json is written here and in monuments.py, and is not in the repository (spis_modeli.py). What no script makes,
# the basilica, is in architecture-own.json; the monuments of an earlier run stay until monuments.py writes them again.
keep = json.load(open("architecture-own.json"))
if os.path.exists(path):
    keep += [e for e in json.load(open(path)) if e["recipe"] in ("stacked_shapes", "grave_field")]
with open(f"{path}.{os.getpid()}.tmp", "w") as _out:  # a build may be reading the old file
    _out.write("[\n" + ",\n".join(json.dumps(_e, ensure_ascii=False, separators=(",", ":")) for _e in keep + E) + "\n]")  # one entry a line: half the size
os.replace(_out.name, path)
print(len(keep), "kept,", len(E), "town houses written")
import spis_modeli  # noqa: E402

spis_modeli.write(keep + E)
