"""Ulica 3 Maja house by house, seen in Street View of September 2024. Written like tools/market.py and loaded by townhouses.py:
depths, anchors and the back parts come from the measured record of each house, this file gives every house its front.
Eaves marked in the calls were measured again on the panoramas (known front width, known tilt). No shop signs."""
import spolem
from market import balcony, door, rail, stairs, win, writers
from market import dates as _dates
from schematy8 import slab
from schematy15 import body
from schematy33 import slope

VIEW = {"name": "Google Street View, ulica 3 Maja, September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}

DATES = {
    "244948453": (1890, 1939, "narrow two-storey town house with a gateway"), "244948454": (1900, 1960, "narrow two-storey house"),
    "244948451": (1950, 1985, "plain two-storey block, ground floor refaced"), "244948452": (1994, 2010, "post-modern front with an oriel"),
    "244949320": (1900, 1939, "brick house with attic windows and long balconies"), "244949308": (1992, 2008, "bank of four storeys with blue frames"),
    "244949317": (1945, 1975, "small flat-roofed house"), "244949316": (1998, 2012, "new house with a curved top"),
    "244949318": (2012, 2023, "new house in old scale"), "244949309": (2005, 2018, "steel and glass pavilion"),
    "244949314": (1994, 2008, "terrace with gabled bays"), "244949310": (1890, 1914, "yellow brick with grooved corners"),
    "244949321": (1895, 1930, "yellow brick with a gabled attic"), "244949311": (1925, 1960, "public building with an arched attic"),
    "244949319": (1880, 1930, "single-storey house with a niche in its gable"), "244949315": (1880, 1935, "plain single-storey house"),
    "244949313": (1850, 1920, "low house with a steep roof"), "217424465": (1870, 1935, "long public building on a fieldstone foot"),
    "245877675": (1920, 1965, "public building, dormers and entrance later"),
    "245877674": (1950, 1975, "cube house with a balcony"), "245877676": (1900, 1945, "two-storey house with two doors"),
    "245877218": (1992, 2008, "new brick house with a bay"), "245877217": (1900, 1939, "two-storey house with wide window frames"),
    "245877216": (1930, 1975, "two-storey house, front redone"), "245877212": (1970, 1995, "tall narrow house on a brick foot"),
    "245877215": (1890, 1914, "yellow brick under a mansard roof"), "245877214": (1990, 2008, "new house with an oriel"),
    "244948048": (1990, 2012, "commercial block"), "244948049": (2000, 2015, "commercial block with framed windows"),
    "245162691": (1990, 2005, "new house with gabled attics"), "245162693": (1880, 1930, "single-storey house with a gabled attic"),
    "245162692": (1930, 1975, "narrow two-storey house"), "245162688": (1960, 1990, "two-storey office, refaced"),
    "245162695": (1990, 2008, "small house banded in two bricks"), "245162830": (1955, 1980, "two-storey cube"),
    "245162829": (1930, 1965, "two-storey house with wide windows"), "245162828": (1992, 2008, "office house with a curved attic"),
    "245150838": (1930, 1975, "two-storey house, refaced"), "245150841": (1955, 1975, "two-storey house with a long balcony"),
    "245150839": (1930, 1975, "two-storey house, refaced"), "245163300": (1955, 1980, "plain two-storey house"),
    "917404126": (1995, 2012, "narrow three-storey house"), "245163301": (2005, 2018, "new office house"),
    "245163298": (1840, 1910, "long timber house"), "217424448": (1968, 1985, "public building with red pillars"),
}

YELLOW = "#b7a079"   # the old yellow-grey brick of Augustów


def flat_opening(t, w, a, b, color="#4d575c", frame="#f1efe8", out=.06):
    """A window or door drawn on the wall by blocks, for places no storey row reaches."""
    return [dict(rect_m=[t - w / 2 - .07, t + w / 2 + .07, -out, 0], from_m=a - .07, to_m=b + .07, color=frame, top=frame),
            dict(rect_m=[t - w / 2, t + w / 2, -out - .03, 0], from_m=a, to_m=b, color=color, top=color)]


def canopy(t0, t1, level, deep=1.0, color="#6d4a3f", thick=.14, fall=.25):
    return [dict(rect_m=[t0, t1, -deep + deep * k / 4, -deep + deep * (k + 1) / 4], from_m=level - fall + fall * k / 4, to_m=level - fall + fall * k / 4 + thick, color=color, top=color) for k in range(4)]


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2024")
    # ---- odd side, from the market square outwards
    town("244948453", "Kamienica, ul. 3 Maja 1", "pale green plaster above a cream ground floor, brown windows, a gateway with an iron gate at the right, a green eave.",
         dict(wall="#d5dfc9", ground="#e9e2cd", trim="#f0ecdc", plinth="#8e8a80", roof="#5c7060", frame="#6b4632", door="#3a3c3a", glass="#4b565a"), plinth_m=.5, ground_m=3.8, string_courses_m=[3.9], cornice=dict(height_m=.35),
         storeys=[dict(sill_m=1.0, height_m=2.1, width_m=1.5, bays_t_m=[1.3, 3.4]), dict(sill_m=4.9, height_m=1.8, width_m=1.1, bays_t_m=[1.3, 3.6, 5.9])], front=dict(doors=[], gate=dict(t_m=5.8, width_m=2.2, height_m=3.0)))
    town("244948454", "Dom, ul. 3 Maja 3", "salmon plaster on a dark red brick plinth, a door over grey steps under a balcony with a brown railing, a shop window on either side.",
         dict(wall="#d99a77", trim="#e7b698", plinth="#6f3f35", roof="#5d4a43", frame="#f1efe8", door="#e7e6e0", stone="#8f8d89", rail="#5d3d2e", glass="#4b565a"), plinth_m=.9,
         storeys=[dict(sill_m=1.2, height_m=1.8, width_m=1.6, bays_t_m=[1.3, 5.9]), dict(sill_m=4.4, height_m=1.6, width_m=1.2, bays_t_m=[1.3, 3.6, 5.9])],
         front=dict(doors=[dict(t_m=3.6, width_m=1.1, height_m=2.3, steps=5)], balconies=[dict(t_m=3.6, width_m=2.4, level_m=3.9, depth_m=.95)]))
    town("244948451", "Dom ze sklepami, ul. 3 Maja 5", "a white upper floor above a ground floor of grey-beige stone, four windows, two large shop windows and a door with steps between them.",
         dict(wall="#ececE7", ground="#b7aea1", trim="#d5d2ca", plinth="#77736e", roof="#4b4d50", frame="#4a4c4f", door="#5b666b", stone="#9a9892", glass="#4d5b62", rail="#5d6063"), plinth_m=.7, ground_m=3.9,
         storeys=[dict(sill_m=1.0, height_m=2.1, width_m=3.0, bays_t_m=[2.4, 9.4]), dict(sill_m=4.9, height_m=1.6, width_m=1.5, bays_t_m=[1.7, 4.5, 7.3, 10.1])], front=dict(doors=[dict(t_m=5.9, width_m=1.3, height_m=2.5, steps=3)]))
    brick = "#9a4d3b"
    town("244948452", "Kamienica z wykuszem, ul. 3 Maja 7", "a gateway in a white frame, a bay of red brick with a glazed oriel under a pointed top, and a plastered part with grey window frames and a broad attic.",
         dict(wall="#eeece4", gable=brick, side="#e3e0d6", trim="#8d4636", plinth="#8d4636", roof="#4a4b4e", frame="#73787b", door="#6b7073", glass="#51626b", stone="#9a9892", rail="#4a4c4f"), plinth_m=.45,
         storeys=[dict(sill_m=.8, height_m=2.1, width_m=1.9, bays_t_m=[9.0, 13.0]), dict(sill_m=5.0, height_m=1.8, width_m=1.15, bays_t_m=[1.8, 8.4, 10.1, 11.8, 13.5])],
         front=dict(doors=[dict(t_m=11.0, width_m=1.2, height_m=2.5, steps=1)], gate=dict(t_m=1.8, width_m=2.7, height_m=3.0),
                    gables=[dict(t0_m=3.4, t1_m=7.4, eave_m=9.2, peak_m=12.0, projection_m=.25, plain=True, openings=[dict(width_m=1.2, height_m=1.1, sill_m=8.5)])]),
         roof=dict(dormers=[dict(t_m=10.9, width_m=3.6, height_m=1.9, up=.06, kind="gable", color="#eeece4")]),
         blocks=[dict(rect_m=[3.4, 7.4, -.28, 0], from_m=0, to_m=9.2, color=brick, top=brick, pattern="brick"), *flat_opening(5.4, 2.4, .8, 2.9, out=.34),
                 *(dict(rect_m=[5.4 - w, 5.4 + w, -.28 - d, 0], from_m=3.9, to_m=7.7, color="#51626b", top="#4a4b4e") for w, d in ((1.35, .45), (1.0, .8), (.6, 1.0))),
                 *(dict(rect_m=[5.4 - w - .05, 5.4 + w + .05, -.33 - d, 0], from_m=y, to_m=y + .14, color="#73787b", top="#73787b") for y in (3.82, 5.75, 7.65) for w, d in ((1.35, .45), (1.0, .8), (.6, 1.0))),
                 *(dict(rect_m=[t, t + .42, -.12, 0], from_m=0, to_m=3.4, color=brick, top=brick, pattern="brick") for t in (7.5, 9.95, 11.7, 14.0))])
    town("244949320", "Dom, ul. 3 Maja 11", "bare grey-brown render with brick edges, three small attic windows under the eave, two long balconies with iron rails over a whitewashed ground floor with dark shop windows.",
         dict(wall="#a2937c", ground="#d9d4c8", trim="#95654c", plinth="#8b8378", roof="#5a5654", frame="#57463a", door="#4a3d34", glass="#465054", rail="#33312f"), plinth_m=.5, ground_m=4.3, string_courses_m=[4.35],
         storeys=[dict(sill_m=.8, height_m=2.4, width_m=1.9, bays_t_m=[1.8, 9.5]), dict(sill_m=5.05, height_m=2.0, width_m=1.15, bays_t_m=[1.7, 4.1, 7.2, 9.6]), dict(sill_m=8.0, height_m=.6, width_m=.8, bays_t_m=[2.2, 5.65, 9.1])],
         front=dict(doors=[dict(t_m=4.4, width_m=1.2, height_m=2.7, steps=1), dict(t_m=7.0, width_m=1.2, height_m=2.7, steps=1)], balconies=[dict(t_m=2.9, width_m=3.6, level_m=4.75, depth_m=.95), dict(t_m=8.4, width_m=3.6, level_m=4.75, depth_m=.95)]),
         blocks=[dict(rect_m=[t, t + .45, -.04, 0], from_m=4.4, to_m=9.2, color="#95654c", top="#95654c", pattern="brick") for t in (0, 10.85)])
    blue = "#2f5f9c"
    town("244949308", "Bank, ul. 3 Maja 13", "four storeys: light grey plaster over two storeys of dark blue-grey stone, blue window frames, a stair bay at the right with a tall gridded window and a round one, a curved blue canopy.",
         dict(wall="#d6d8d8", ground="#5f6b77", trim="#c2c5c6", plinth="#4b545d", roof="#54595d", frame=blue, door=blue, stone="#93938f", glass="#4c6273"), plinth_m=.5, ground_m=7.1, cornice=dict(height_m=.35),
         storeys=[dict(sill_m=.9, height_m=2.2, width_m=2.0, bays_t_m=[2.0, 4.9, 7.8, 10.7, 13.6]), dict(sill_m=4.5, height_m=1.8, width_m=1.8, bays_t_m=[2.0, 4.9, 7.8, 10.7, 13.6]),
                  dict(sill_m=8.1, height_m=1.8, width_m=1.8, bays_t_m=[2.0, 4.9, 7.8, 10.7, 13.6]), dict(sill_m=11.6, height_m=1.8, width_m=1.8, bays_t_m=[2.0, 4.9, 7.8, 10.7, 13.6])],
         front=dict(doors=[dict(t_m=17.4, width_m=2.2, height_m=2.7, steps=2)]),
         blocks=[dict(rect_m=[15.3, 19.6, -.12, 0], from_m=3.3, to_m=14.5, color="#d6d8d8", top="#d6d8d8"), *flat_opening(17.45, 3.0, 4.3, 9.9, "#4c6273", blue, .16),
                 *(dict(rect_m=[t - .03, t + .03, -.22, 0], from_m=4.3, to_m=9.9, color=blue, top=blue) for t in (16.7, 17.45, 18.2)), *(dict(rect_m=[15.95, 18.95, -.22, 0], from_m=y, to_m=y + .06, color=blue, top=blue) for y in (5.4, 6.5, 7.6, 8.7)),
                 dict(rect_m=[16.75, 18.15, -.36, 1.04], from_m=11.0, to_m=12.4, color=blue, top=blue, shape="sphere"), dict(rect_m=[16.85, 18.05, -.38, .82], from_m=11.1, to_m=12.3, color="#4c6273", top="#4c6273", shape="sphere"),
                 *(dict(rect_m=[17.45 - 1.9 + .2 * k, 17.45 + 1.9 - .2 * k, -1.5, 0], from_m=3.05 + .09 * k, to_m=3.15 + .09 * k, color=blue, top=blue) for k in range(6))])
    town("244949317", "Dom, ul. 3 Maja 15", "a small yellow house with a flat roof, four windows above, the ground floor boarded up, bare brick at the side.",
         dict(wall="#dcc77f", side="#9c6a52", gable="#9c6a52", trim="#c9b46e", plinth="#8d877b", roof="#5c5a57", frame="#f1efe8", door="#6f6a5f", glass="#4b565a"), plinth_m=.45,
         storeys=[dict(sill_m=.9, height_m=1.9, width_m=1.9, bays_t_m=[1.7, 6.6]), dict(sill_m=4.3, height_m=1.5, width_m=1.15, bays_t_m=[1.2, 3.2, 5.2, 7.2])], front=dict(doors=[dict(t_m=4.2, width_m=1.2, height_m=2.4, steps=1)]),
         blocks=[dict(rect_m=[t - .95, t + .95, -.12, 0], from_m=.9, to_m=2.8, color="#8a7a62", top="#8a7a62") for t in (1.7, 6.6)])
    town("244949316", "Apteka, ul. 3 Maja 17", "cream plaster under a curved top, three upper floors with balconies of glass and iron, frames of wood colour, a ground floor of dark grey stone.",
         dict(wall="#ebe1c9", ground="#5a5c5e", trim="#d8cbb0", plinth="#4b4d4f", roof="#55585a", frame="#9c6a3f", door="#9c6a3f", glass="#52626a", rail="#4a4c4e"), plinth_m=.3, ground_m=3.4, string_courses_m=[3.5], eave_m=10.4,
         roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=10.4)]),
         storeys=[dict(sill_m=.6, height_m=2.4, width_m=1.9, bays_t_m=[1.4, 6.2]), dict(sill_m=4.3, height_m=2.1, width_m=1.3, bays_t_m=[1.2, 3.8, 6.4]), dict(sill_m=7.4, height_m=2.1, width_m=1.3, bays_t_m=[1.2, 3.8, 6.4])],
         front=dict(doors=[dict(t_m=3.8, width_m=1.5, height_m=2.6, steps=1)], balconies=[dict(t_m=3.8, width_m=2.9, level_m=4.0, depth_m=1.0), dict(t_m=3.8, width_m=2.9, level_m=7.1, depth_m=1.0)],
                    gables=[dict(t0_m=0, t1_m=7.6, eave_m=11.2, peak_m=12.85, kind="arched", plain=True, openings=[dict(width_m=2.6, height_m=1.5, sill_m=10.5)])]))
    town("244949318", "Dom ze sklepami, ul. 3 Maja 19", "a new white house in old scale: a dark sheet roof, two gabled attics, each with a balcony and three openings, dark frames.",
         dict(wall="#eff0ee", trim="#dfe0de", plinth="#4a4d50", roof="#33383e", frame="#2e3133", door="#2e3133", glass="#46535b", rail="#26282a", chimney="#4a4d50"), plinth_m=.35,
         storeys=[dict(sill_m=.8, height_m=1.9, width_m=1.2, bays_t_m=[1.6, 4.2, 9.2, 11.8, 14.4, 17.0, 22.0, 24.4])],
         front=dict(doors=[dict(t_m=6.6, width_m=1.3, height_m=2.6, steps=1), dict(t_m=19.5, width_m=1.3, height_m=2.6, steps=1)], balconies=[dict(t_m=6.6, width_m=3.4, level_m=3.6, depth_m=.9), dict(t_m=19.5, width_m=3.4, level_m=3.6, depth_m=.9)],
                    gables=[dict(t0_m=t - 3.2, t1_m=t + 3.2, eave_m=6.7, peak_m=8.6, openings=[dict(width_m=1.0, height_m=2.1, sill_m=3.75, offset_m=-.7), dict(width_m=1.0, height_m=2.1, sill_m=3.75, offset_m=.7), dict(width_m=.8, height_m=1.3, sill_m=4.4, offset_m=2.2)]) for t in (6.6, 19.5)]))
    steel = "#8d9399"
    drum, neon, glows, glass = spolem.ptys()
    block("244949309", "Bistro Ptyś, ul. 3 Maja 21", "a pavilion of grey metal panels with a glazed entrance, under a great rolled canopy of dark sheet steel; a low terrace with a ramp in front. Over the door the neon Ptyś of the town's Społem cooperative: "
          "silver letters with a red tube of glass, seen lit in red with its glow on the canopy in a photograph of June 2015 and hanging in September 2024 and July 2026 (Google Maps, looked at in a browser). Its lines are traced from the photograph of 2015; how strong the light is, is set by eye.",
          colors=dict(wall="#a3a9ad", roof="#6a6f74", trim="#c5c9cb", frame="#d3d6d7", glass="#44545d", plinth="#8c8a85", base="#a3a9ad", sheet=steel),
          bodies=[dict(rect_m=[0, 14.0, .4, 24.5], height_m=5.2)],
          blocks=[*drum, *(dict(rect_m=[t, t + .05, .36, .4], from_m=0, to_m=4.6, color="#7d8388", top="#7d8388") for t in (.9, 1.8, 2.7, 11.3, 12.2, 13.1)), *(dict(rect_m=[a, b, .36, .4], from_m=y, to_m=y + .05, color="#7d8388", top="#7d8388") for a, b in ((0, 3.5), (10.5, 14)) for y in (1.1, 2.2, 3.3)),
                  dict(rect_m=[-.6, 14.6, -2.4, .4], from_m=-.4, to_m=.3, color="#8c8a85", top="#a5a29b"), *rail(-.6, 2.0, -2.35, .3, color="#b9bdc0", step=.5)],
          signs=neon, glows=glows,
          stacks=glass + [win(d, 2.2, 1.0, 1.8, side=s) for s in ("left", "right") for d in (5, 10, 15, 20)])
    bay = lambda t: dict(t0_m=t - 1.3, t1_m=t + 1.3, eave_m=9.4, peak_m=10.9, projection_m=.35, plain=True, openings=[dict(width_m=1.0, height_m=2.2, sill_m=s) for s in (4.15, 7.2)])  # noqa: E731
    town("244949314", "Dom z wykuszami, ul. 3 Maja 23", "a long cream terrace under a red roof with four narrow gabled bays, each with two balconies, brown window surrounds, skylights and a gateway in the middle.",
         dict(wall="#eae0cb", trim="#8a5a48", surround="#8a5a48", plinth="#8a5a48", roof="#9c4234", frame="#f3f1ea", door="#4a3d36", glass="#4c585d", rail="#2b2c2d"), eave_m=7.5, plinth_m=.4, drop=("chimneys",), string_courses_m=[3.7],
         storeys=[dict(sill_m=.9, height_m=1.9, width_m=1.7, surround=True, bays_t_m=[4.9, 7.2, 19.4, 21.6]), dict(sill_m=4.6, height_m=1.4, width_m=1.1, surround=True, bays_t_m=[4.4, 6.1, 7.8, 12.4, 14.4, 19.2, 20.8, 22.4])],
         roof=dict(dormers=[]),
         front=dict(doors=[dict(t_m=10.0, width_m=1.2, height_m=2.4), dict(t_m=17.0, width_m=1.2, height_m=2.4, steps=1), dict(t_m=24.6, width_m=1.2, height_m=2.4, steps=1)], gate=dict(t_m=13.4, width_m=3.0, height_m=3.1),
                    gables=[bay(t) for t in (2.0, 10.0, 17.0, 24.6)], balconies=[dict(t_m=t, width_m=1.9, level_m=y, depth_m=.95) for t in (2.0, 10.0, 17.0, 24.6) for y in (4.05, 7.1)]))
    ten = [1.4 + 2.3 * k for k in range(10)]
    town("244949310", "Kamienica, ul. 3 Maja 25", "unplastered yellow-grey brick with grooved corners, red-brown sills and arches, ten windows on each floor, a balcony in the middle, a fieldstone foot and four chimneys.",
         dict(wall=YELLOW, side="#d7c38c", gable="#d7c38c", trim="#8f5a47", surround="#a0795c", plinth="#a59b8b", roof="#7d4d40", frame="#f3f1ea", door="#6b4a38", glass="#4c585d", rail="#3a3836", chimney="#a5705a"), walls="brick",
         plinth_m=.6, string_courses_m=[4.0], cornice=dict(height_m=.45, dentils=True), rustication=None,
         storeys=[dict(sill_m=1.35, height_m=1.85, width_m=1.05, surround=True, lintel=True, bays_t_m=ten), dict(sill_m=4.9, height_m=1.75, width_m=1.05, surround=True, lintel=True, bays_t_m=ten)],
         front=dict(doors=[], balconies=[dict(t_m=11.75, width_m=3.6, level_m=4.55, depth_m=.95)]),
         blocks=[dict(rect_m=[t, t + 1.0, -.07, 0], from_m=.65 + .5 * k, to_m=1.05 + .5 * k, color="#b99f74", top="#b99f74") for t in (0, 22.45) for k in range(7)],
         chimneys=[dict(t_m=t, d_m=6.2, top_m=13.1, size_m=[1.1, .6]) for t in (3.5, 9, 15, 20.5)])
    town("244949321", "Kamienica, ul. 3 Maja 27", "unplastered yellow-grey brick, a gabled attic in the middle with a door between two windows, two balconies with wrought iron rails, a tall brown gate door, a shop at the left.",
         dict(wall=YELLOW, trim="#9a8560", surround="#a89270", plinth="#8f8778", roof="#7d4d40", frame="#f3f1ea", door="#6a3a2c", glass="#4c585d", rail="#2f2d2b", chimney="#a5705a"), walls="brick", eave_m=7.6, plinth_m=.5, string_courses_m=[4.0], cornice=dict(height_m=.45, dentils=True),
         storeys=[dict(sill_m=1.1, height_m=2.0, width_m=1.25, surround=True, bays_t_m=[12.1, 14.4]), dict(sill_m=4.85, height_m=1.85, width_m=1.2, surround=True, bays_t_m=[1.5, 3.8, 6.4, 9.4, 12.0, 14.3])],
         front=dict(doors=[dict(t_m=9.5, width_m=1.5, height_m=3.0, steps=1), dict(t_m=6.6, width_m=1.1, height_m=2.5, color="#6f6a62")], balconies=[dict(t_m=3.7, width_m=3.2, level_m=4.5, depth_m=.95), dict(t_m=12.6, width_m=3.2, level_m=4.5, depth_m=.95)],
                    gables=[dict(t0_m=4.9, t1_m=10.8, eave_m=9.9, peak_m=11.9, plain=False, openings=[dict(width_m=.95, height_m=2.0, sill_m=7.85), dict(width_m=.95, height_m=1.25, sill_m=8.45, offset_m=-1.75), dict(width_m=.95, height_m=1.25, sill_m=8.45, offset_m=1.75)])]),
         blocks=[dict(rect_m=[.5, 5.6, -.06, 0], from_m=.2, to_m=1.2, color="#c9954a", top="#c9954a", pattern="brick"), *flat_opening(2.4, 2.8, 1.25, 2.7), *canopy(.4, 7.6, 3.5, .9, "#d9d4c8")])
    town("244949311", "Urząd, ul. 3 Maja 29", "a tall white building with cream fields between the windows, a brown foot, a sandstone portal and an arched attic with four windows.",
         dict(wall="#e8e8e3", trim="#d8c79c", surround="#d8c79c", plinth="#6e5646", roof="#5b5450", frame="#f4f3ee", door="#4a3f38", stone="#b59c76", glass="#52606a", chimney="#8a6a58"), eave_m=14.9, plinth_m=1.7, string_courses_m=[14.0], cornice=dict(height_m=.5),
         roof=dict(parts=[dict(kind="hip", ridge="parallel", ridge_m=18.4)]), chimneys=[dict(t_m=14.5, d_m=8, top_m=18.9, size_m=[.9, .6])],
         storeys=[dict(sill_m=y, height_m=2.05, width_m=1.5, bays_t_m=[2.7, 6.2, 9.95, 13.7, 17.2]) for y in (2.7, 6.8, 10.9)],
         front=dict(doors=[dict(t_m=9.95, width_m=1.7, height_m=2.9, steps=2)], gables=[dict(t0_m=6.0, t1_m=13.9, eave_m=17.3, peak_m=19.0, kind="arched", plain=False, projection_m=.15, openings=[dict(width_m=1.0, height_m=1.25, sill_m=15.3, offset_m=o) for o in (-2.7, -.95, .95, 2.7)])]),
         blocks=[*(dict(rect_m=[t - .75, t + .75, -.04, 0], from_m=y, to_m=y + 1.2, color="#dccda6", top="#dccda6") for t in (2.7, 6.2, 13.7, 17.2) for y in (5.2, 9.3)),
                 *(dict(rect_m=[t, t + .5, -.5, 0], from_m=0, to_m=3.3, color="#c8ac7c", top="#c8ac7c") for t in (8.55, 10.85)), dict(rect_m=[8.4, 11.5, -.6, 0], from_m=3.3, to_m=3.9, color="#c8ac7c", top="#c8ac7c")])
    town("244949319", "Dom parterowy, ul. 3 Maja 31", "white plaster on a dark red foot, a small gable over the entrance with a statue in a niche, two doors with red steps, a red roof.",
         dict(wall="#efeee7", trim="#d9d8cf", surround="#f8f7f2", plinth="#83352c", roof="#9a4032", frame="#f6f5f0", door="#e9e8e2", stone="#9a4636", glass="#56656c", chimney="#a05a44"), eave_m=5.0, plinth_m=.75, string_courses_m=[4.1], cornice=dict(height_m=.35),
         storeys=[dict(sill_m=1.55, height_m=1.8, width_m=1.2, surround=True, bays_t_m=[1.3, 8.9, 11.0])],
         front=dict(doors=[dict(t_m=3.4, width_m=1.0, height_m=2.5, steps=4), dict(t_m=6.0, width_m=1.4, height_m=2.6, steps=4)], gables=[dict(t0_m=4.5, t1_m=7.5, eave_m=5.4, peak_m=6.5, plain=True, projection_m=.12)]),
         blocks=[*flat_opening(6.0, .8, 4.5, 5.7, "#6f8ea1", "#ddd9ca", .17), dict(rect_m=[5.9, 6.1, -.32, -.2], from_m=4.5, to_m=5.3, color="#f1eee4", top="#f1eee4"), dict(rect_m=[5.92, 6.08, -.34, -.18], from_m=5.28, to_m=5.46, color="#e6c9a8", top="#e6c9a8", shape="sphere")])
    town("244949315", "Dom parterowy, ul. 3 Maja 33", "plain grey-beige plaster, a brown door between two pairs of windows, a red-brown sheet roof with a small dormer and two chimneys.",
         dict(wall="#b9b1a0", trim="#aaa291", plinth="#9b9385", roof="#7c4a3e", frame="#f6f5f0", door="#5b3026", glass="#4d5a60", chimney="#8f8378"), eave_m=4.6, plinth_m=.4,
         storeys=[dict(sill_m=1.05, height_m=1.75, width_m=1.1, bays_t_m=[1.3, 3.1, 6.9, 8.7])], front=dict(doors=[dict(t_m=4.9, width_m=1.1, height_m=2.6, steps=1)]),
         roof=dict(dormers=[dict(t_m=4.6, width_m=2.0, height_m=.9, up=.2, kind="gable", color="#8a5444")]))
    town("244949313", "Dom parterowy, ul. 3 Maja 35 (róg)", "a low yellow house with a steep grey roof clipped at the ends, windows in broad white surrounds, a carved brown door at the left.",
         dict(wall="#e5d2a0", trim="#f3eedd", surround="#f7f5ec", plinth="#b7a67e", roof="#77756f", frame="#8d3b34", door="#5a2d24", glass="#4d5457", chimney="#57524d"), plinth_m=.35,
         storeys=[dict(sill_m=.95, height_m=1.6, width_m=1.0, surround=True, bays_t_m=[4.2, 7.2, 10.6])], front=dict(doors=[dict(t_m=1.8, width_m=1.2, height_m=2.4, steps=1)]),
         roof=dict(parts=[dict(kind="half_hip", ridge="parallel", ridge_m=8.2)], dormers=[]), chimneys=[dict(t_m=t, d_m=5.7, top_m=8.8, size_m=[.6, .5]) for t in (4.2, 7.7)],
         blocks=[dict(rect_m=[0, 12.7, -.03, 0], from_m=.85, to_m=.97, color="#8a5a3c", top="#8a5a3c")])
    long = [1.75 + 2.95 * k for k in range(13)]
    town("217424465", "Gmach, ul. 3 Maja 37", "a long white building on a foot of fieldstone, thirteen windows in a row under a tall red hipped roof, the entrance in an arched recess with a wide flight of steps.",
         dict(wall="#eeeee9", trim="#dcdcd5", plinth="#a08c7a", roof="#b04b38", frame="#d9d6cb", door="#5a4538", stone="#b3ada2", glass="#5b676b", chimney="#8a4a3c"), plinth_m=.9,
         storeys=[dict(sill_m=1.7, height_m=1.75, width_m=1.2, bays_t_m=[t for k, t in enumerate(long) if k not in (3, 4)]), dict(sill_m=5.3, height_m=1.6, width_m=1.2, bays_t_m=long)],
         front=dict(doors=[]), blocks=[*stairs(10.0, 14.4, .9, 5, "#b3ada2", pad=1.3), *flat_opening(12.1, 2.3, .95, 3.5, "#c9c6bd", "#dcdcd5"), *flat_opening(12.1, 1.5, .95, 3.2, "#4f463f", "#c9c6bd", .1), *rail(10.0, 10.04, -1.25, .9, color="#6d4a3f"), *rail(14.4, 25.0, -1.4, .7, color="#6d4a3f", step=1.4),
                                       dict(rect_m=[14.4, 25.0, -1.45, 0], from_m=-.4, to_m=.55, color="#b3ada2", top="#b3ada2"), dict(rect_m=[0, 40.4, -.06, 0], from_m=0, to_m=.9, color="#a08c7a", top="#a08c7a")])
    ten = [1.6, 4.6, 7.4, 10.0, 12.8, 15.6, 18.4, 21.2, 24.0]
    town("245877675", "Gmach, ul. 3 Maja 43", "a white office building: ten windows with small blocks under the sills, four red dormers at the left, a red brick foot and a wide brown canopy over the entrance steps at the right.",
         dict(wall="#f0efeb", trim="#d9d7d0", surround="#e3e1da", plinth="#a8503c", roof="#7d4a40", frame="#f8f7f3", door="#50585c", stone="#b5a595", glass="#56646c", chimney="#8a5040"), eave_m=8.2, plinth_m=1.0, cornice=dict(height_m=.35), string_courses_m=[1.05],
         storeys=[dict(sill_m=1.9, height_m=2.1, width_m=1.15, surround=True, bays_t_m=ten), dict(sill_m=5.6, height_m=1.55, width_m=1.15, surround=True, bays_t_m=[*ten, 26.7])],
         roof=dict(dormers=[dict(t_m=t, width_m=1.5, height_m=1.35, up=.08, kind="gable", color="#a5584a") for t in (2.7, 5.3, 7.9, 10.3)]),
         front=dict(doors=[]), blocks=[*stairs(25.5, 29.4, 1.0, 6, "#b5a595", pad=1.5), *flat_opening(27.6, 1.9, 1.05, 3.4, "#50585c", "#e3e1da"), *rail(25.5, 25.54, -1.45, 1.0), *rail(29.36, 29.4, -1.45, 1.0),
                                       dict(rect_m=[23.0, 31.2, -2.6, 0], from_m=4.3, to_m=5.0, color="#75493f", top="#75493f"), dict(rect_m=[30.6, 30.8, -2.4, -2.2], from_m=0, to_m=4.3, color="#8d8a84", top="#8d8a84")])
    town("245877674", "Dom, ul. 3 Maja 45", "beige-brown plaster, a balcony over a door with a flight of red steps, a window on either side, a dark eave.",
         dict(wall="#c3a988", trim="#b59c7c", plinth="#a08b70", roof="#4c4743", frame="#f6f5f0", door="#dcd9d0", stone="#b06a55", glass="#5a676c", rail="#a5553a"), plinth_m=.9,
         storeys=[dict(sill_m=1.55, height_m=1.5, width_m=1.6, bays_t_m=[1.9, 7.3]), dict(sill_m=4.7, height_m=1.5, width_m=1.5, bays_t_m=[2.1, 7.3])],
         front=dict(doors=[dict(t_m=4.6, width_m=1.2, height_m=2.4, steps=5)], balconies=[dict(t_m=4.5, width_m=2.8, level_m=3.95, depth_m=1.0)]), blocks=flat_opening(4.7, 1.2, 4.05, 6.2, "#5a676c", "#f6f5f0"))
    town("245877676", "Dom, ul. 3 Maja 47", "peach-brown plaster under a brown roof, two doors on low steps, white windows and a long balcony with a red railing.",
         dict(wall="#cf9d7e", side="#a98a70", gable="#a98a70", trim="#b88a6e", plinth="#a5968a", roof="#5f4c43", frame="#f6f5f0", door="#6d3426", stone="#b5a898", glass="#5a676c", rail="#8d3a2c", chimney="#a5503c"), eave_m=7.3, plinth_m=.6, string_courses_m=[4.0],
         storeys=[dict(sill_m=1.35, height_m=1.6, width_m=1.4, bays_t_m=[1.7, 6.2, 10.2]), dict(sill_m=4.75, height_m=1.6, width_m=1.1, bays_t_m=[1.4, 3.7, 6.0, 8.2, 10.3])],
         front=dict(doors=[dict(t_m=4.0, width_m=1.2, height_m=2.4, steps=2), dict(t_m=8.3, width_m=1.0, height_m=2.4, steps=2, color="#e6e3da")], balconies=[dict(t_m=7.6, width_m=3.8, level_m=4.35, depth_m=1.0)]),
         chimneys=[dict(t_m=t, d_m=5.9, top_m=11.7, size_m=[.8, .6]) for t in (3.4, 8.4)])
    red = "#b5533d"
    town("245877218", "Dom z cegły, ul. 3 Maja 49", "a new house of bright red brick with a faceted bay under a glazed gable, an arched gateway at the left and white bands, behind an iron fence.",
         dict(wall=red, side=red, gable=red, trim="#e9e5dc", plinth="#8f4030", roof="#494c50", frame="#f6f5f0", door="#51402f", glass="#5a6a72", chimney="#a5503c"), walls="brick", eave_m=6.6, plinth_m=.4,
         storeys=[dict(sill_m=.9, height_m=1.8, width_m=1.05, bays_t_m=[6.0, 11.9, 13.3]), dict(sill_m=4.2, height_m=1.5, width_m=1.0, bays_t_m=[5.9, 11.9, 13.3])],
         front=dict(doors=[], gate=dict(t_m=2.2, width_m=2.8, height_m=3.4), gables=[dict(t0_m=6.8, t1_m=11.2, eave_m=7.2, peak_m=9.7, projection_m=.8, openings=[dict(width_m=1.7, height_m=1.8, sill_m=4.0), dict(width_m=1.4, height_m=1.0, sill_m=7.3), dict(width_m=1.0, height_m=1.9, sill_m=.85, offset_m=-1.0), dict(width_m=1.0, height_m=1.9, sill_m=.85, offset_m=1.0)], plain=True)]),
         blocks=[dict(rect_m=[6.6, 11.4, -.95, 0], from_m=2.95, to_m=3.35, color="#eceae3", top="#eceae3"), dict(rect_m=[4.2, 14.3, -2.5, -2.44], from_m=0, to_m=.12, color="#2d2e2f", top="#2d2e2f"), *rail(4.2, 14.3, -2.47, 0, 1.4, step=.22)])
    wood = "#7b4434"
    town("245877217", "Kamienica, ul. 3 Maja 51", "white plaster with brown window surrounds and brown bands, a long balcony with a wrought iron rail, two doors under curved awnings with red steps.",
         dict(wall="#efeeea", trim=wood, surround=wood, plinth="#dcd8cf", roof="#6b4339", frame="#f6f5f0", door="#5a3020", stone="#a5432f", glass="#586469", rail="#2c2c2d", chimney="#9a4a3a"), eave_m=8.0, plinth_m=.5, string_courses_m=[4.15], cornice=dict(height_m=.4),
         storeys=[dict(sill_m=1.25, height_m=1.75, width_m=1.2, bays_t_m=[4.1, 6.5, 8.9]), dict(sill_m=5.2, height_m=1.7, width_m=1.15, surround=True, bays_t_m=[1.5, 3.8, 6.0, 8.2, 10.6])],
         front=dict(doors=[dict(t_m=1.8, width_m=1.3, height_m=2.5, steps=3), dict(t_m=11.2, width_m=1.2, height_m=2.5, steps=3)], balconies=[dict(t_m=7.1, width_m=4.4, level_m=4.5, depth_m=1.0)]),
         blocks=[*canopy(.5, 3.1, 3.6, 1.0, "#a08a5c"), *canopy(9.9, 12.3, 3.6, 1.0, "#a08a5c")], chimneys=[dict(t_m=t, d_m=6, top_m=11.9, size_m=[.8, .6]) for t in (3, 8)])
    town("245877216", "Dom ze sklepami, ul. 3 Maja 53", "smooth plaster of the palest green (white where the sun burns it out on the photograph, plainly green in the shade of the balcony and in the window reveals) under a low gabled attic, brown frames, a balcony with a rounded brick-red edge, two shop doors.",
         dict(wall="#e2ebcf", trim="#cfdcb2", plinth="#a5553f", roof="#5f5a56", frame="#6b4331", door="#3d3531", glass="#4d585d", rail="#a08256"), eave_m=6.3, plinth_m=.35, drop=("chimneys",), roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=8.2, rect_m=[0, 12.24, 0, 11.8]), dict(kind="gable", ridge="parallel", rect_m=[5.46, 12.24, 11.8, 15.69], ridge_m=6.9)]),
         storeys=[dict(sill_m=.85, height_m=1.8, width_m=1.65, bays_t_m=[1.9, 10.1]), dict(sill_m=4.1, height_m=1.45, width_m=1.0, bays_t_m=[1.9, 4.6, 7.7, 10.5])],
         front=dict(doors=[dict(t_m=4.2, width_m=1.2, height_m=2.4), dict(t_m=7.5, width_m=1.2, height_m=2.4)], balconies=[dict(t_m=5.7, width_m=4.1, level_m=3.5, depth_m=.95)], gables=[dict(t0_m=3.0, t1_m=9.3, eave_m=6.4, peak_m=7.9, plain=False)]),
         blocks=flat_opening(6.1, 1.0, 3.6, 5.6, "#4d585d", "#6b4331"))
    town("245877212", "Dom, ul. 3 Maja 55", "a tall white house on a brick foot, an attic window under a low gable, wide windows with blinds, steps with rails up to the door at the right.",
         dict(wall="#efeeea", side="#c9b99c", gable="#efeeea", trim="#dedcd5", plinth="#a8503c", roof="#55504d", frame="#f7f6f2", door="#59666c", stone="#a8503c", glass="#59666c", rail="#4a4c4e"), plinth_m=1.2, ground_m=0,
         storeys=[dict(sill_m=1.75, height_m=1.5, width_m=2.0, bays_t_m=[2.6]), dict(sill_m=4.9, height_m=1.5, width_m=1.9, bays_t_m=[2.2, 7.5])],
         front=dict(doors=[dict(t_m=6.4, width_m=1.2, height_m=2.4, steps=6)], gables=[dict(t0_m=2.6, t1_m=7.0, eave_m=8.7, peak_m=10.0, openings=[dict(width_m=1.5, height_m=1.1, sill_m=7.6)])]))
    up = [1.9, 4.3, 6.3, 8.4, 10.7, 13.9, 15.8, 18.9, 21.4, 23.4, 25.3, 27.8]
    dorm = [2.7, 5.0, 7.0, 8.8, 10.8, 14.1, 15.8, 18.9, 21.3, 23.2, 25.1, 27.4]
    zinc = "#8f9190"
    W, D, EA = 29.78, 12.33, 7.0
    brick, KN = "#d9c79b", 9.9
    curve = [(-.4, 6.95), (-.05, 7.15), (.25, 7.5), (.5, 8.0), (.72, 8.65), (.92, 9.3), (1.1, KN)]           # the roof's profile: distance behind the front, height

    def at(y):
        return next((p + (q - p) * (y - u) / (v - u) for (p, u), (q, v) in zip(curve, curve[1:]) if u <= y <= v), 1.1)

    town("245877215", "Dom zakonny Franciszkanek Rodziny Maryi, ul. 3 Maja 57", "yellow brick with grooved piers and red-brown arches, a sheet-metal mansard that curves out over the eaves between two full brick end walls cut to the same rounded outline, twelve round-headed dormers, two balconies and a tall carved gateway under an arch with a round window.",
         dict(wall="#d9c79b", trim="#b98f66", surround="#c08b66", plinth="#b7a98c", roof=zinc, frame="#f6f5f0", door="#7a4026", glass="#56636a", rail="#efeeea", chimney="#c9a878"), walls="brick", eave_m=EA, plinth_m=.4, string_courses_m=[3.75], cornice=dict(height_m=.4, dentils=True),
         roof=dict(overhang_m=.25, dormers=[], parts=[dict(kind="gable", ridge="parallel", eave_m=KN, ridge_m=12.7, rect_m=[0, W, 1.1, D - 1.1], overhang_m=.12, verge_m=.16, gable=brick, pattern="brick"),
                                                      *(dict(kind="barrel", ridge="perpendicular", rect_m=[t - .6, t + .6, .0, 2.4], eave_m=9.2, ridge_m=9.5, overhang_m=.1, verge_m=[.1, 0], gable="#efeee9") for t in dorm)]),
         storeys=[dict(sill_m=1.2, height_m=1.7, width_m=1.05, surround=True, lintel=True, bays_t_m=[t for t in up if not 13 < t < 16]), dict(sill_m=4.45, height_m=1.65, width_m=1.05, surround=True, lintel=True, bays_t_m=up)],
         front=dict(doors=[], balconies=[dict(t_m=6.3, width_m=3.4, level_m=4.1, depth_m=.9), dict(t_m=23.4, width_m=2.8, level_m=4.1, depth_m=.9)]),
         annexes=[dict(rect_m=[11.6, 17.72, 12.33, 17.2], height_m=4.6), dict(rect_m=[17.72, 20.8, 12.33, 14.6], height_m=2.3)],       # behind: a low chapel with a five-sided end and the stair beside it
         blocks=[dict(shape="tent", rect_m=[11.7, 17.8, 12.33, 16.7], from_m=4.6, to_m=5.5, plan_m=[[11.75, 12.33], [11.75, 14.7], [13.5, 16.65], [16.05, 16.65], [17.8, 14.6], [17.8, 12.33]], ridge_m=[[14.0, 12.4], [15.6, 12.4]], color=zinc, top=zinc),
                 *(dict(rect_m=[.05, W - .05, d, e], from_m=y, to_m=z, shape="tent", plan_m=[[.05, d], [W - .05, d], [W - .05, e], [.05, e]], ridge_m=[[.05, r], [W - .05, r]], color=zinc, top=zinc)
                   for (p, y), (q, z) in zip(curve, curve[1:]) for d, e, r in ((p, q, q), (D - q, D - p, D - q))),                    # the curved skirt of the roof, front and back
                 *(dict(rect_m=[a, a + .22, min(u[0], v[0]), max(u[1], v[1])], from_m=y, to_m=z, shape="loft", axis="y", ends_m=[[a, a + .22, *u], [a, a + .22, *v]], color=zinc, top=zinc)
                   for (p, y), (q, z) in zip(curve, curve[1:]) for u, v in (((p - .04, p + .12), (q - .04, q + .12)), ((D - p - .12, D - p + .04), (D - q - .12, D - q + .04))) for a in (-.14, W - .08)),   # its metal edge along the gables
                 *(dict(rect_m=[a, a + .3, at(y + .13) + .03, D - at(y + .13) - .03], from_m=y, to_m=y + .131, color=brick, top=brick, pattern="brick") for a in (0, W - .3) for y in [EA + .13 * k for k in range(round((KN - EA) / .13))]),
                 *(b for t in dorm for b in (dict(rect_m=[t - .6, t + .6, .02, 1.6], from_m=EA + .6, to_m=EA + 2.2, color="#efeee9", top=zinc), dict(rect_m=[t - .42, t + .42, -.02, .05], from_m=EA + .75, to_m=EA + 2.1, color="#56636a", top="#56636a"),
                                            dict(rect_m=[t - .03, t + .03, -.05, .05], from_m=EA + .75, to_m=EA + 2.1, color="#f6f5f0", top="#f6f5f0"), dict(rect_m=[t - .42, t + .42, -.05, .05], from_m=EA + 1.55, to_m=EA + 1.6, color="#f6f5f0", top="#f6f5f0"))),
                 *(dict(rect_m=[t, t + .75, -.07, 0], from_m=.45 + .55 * k, to_m=.9 + .55 * k, color="#cdb888", top="#cdb888") for t in (0, 11.6, 17.0, W - .75) for k in range(6)),
                 *(dict(rect_m=[14.8 - w, 14.8 + w, -.1, 0], from_m=3.0 + .16 * k, to_m=3.17 + .16 * k, color="#efe8d4", top="#efe8d4") for k, w in enumerate((1.65, 1.6, 1.5, 1.36, 1.15, .85, .45))), dict(rect_m=[13.15, 16.45, -.1, 0], from_m=0, to_m=3.0, color="#efe8d4", top="#efe8d4"),
                 dict(rect_m=[13.35, 16.25, -.15, 0], from_m=0, to_m=2.85, color="#7a4026", top="#7a4026"), *(dict(rect_m=[t, t + .04, -.18, 0], from_m=.1, to_m=2.75, color="#5a2c1a", top="#5a2c1a") for t in (14.1, 14.78, 15.5)), dict(rect_m=[14.4, 15.2, -.2, .6], from_m=3.1, to_m=3.9, color="#8f9ba0", top="#8f9ba0", shape="sphere")],
         chimneys=[dict(t_m=t, d_m=4.0, top_m=12.6, size_m=[1.2, .6]) for t in (11.5, 18.2, 21.8, 25)])
    town("245877214", "Dom, ul. 3 Maja 61", "white plaster with fine grooves under a red roof, a French window with a rail in the middle, a glazed oriel at the right corner, two shop windows and a door below.",
         dict(wall="#f0eee6", trim="#d9d5c8", plinth="#9a4636", roof="#b0483a", frame="#f7f6f2", door="#57656c", stone="#a5a29b", glass="#57656c", rail="#55585a"), eave_m=6.4, plinth_m=.4, string_courses_m=[2.0, 3.5, 6.0],
         storeys=[dict(sill_m=.8, height_m=2.0, width_m=1.7, bays_t_m=[3.7, 8.2]), dict(sill_m=4.2, height_m=1.5, width_m=.9, bays_t_m=[4.8, 7.2])], front=dict(doors=[dict(t_m=6.0, width_m=1.3, height_m=2.5, steps=1)], balconies=[dict(t_m=6.0, width_m=1.1, level_m=3.85, depth_m=.25)]),
         blocks=[*flat_opening(6.0, .95, 3.9, 5.9, "#57656c", "#f7f6f2"), dict(rect_m=[9.1, 11.6, -.7, 0], from_m=3.4, to_m=6.1, color="#f0eee6", top="#b0483a"), dict(rect_m=[9.0, 11.7, -.8, .2], from_m=6.1, to_m=6.3, color="#b0483a", top="#b0483a"),
                 *(dict(rect_m=[t, t + .7, -.73, 0], from_m=4.3, to_m=5.7, color="#57656c", top="#57656c") for t in (9.2, 10.0, 10.8))])
    # ---- even side
    stone = "#75736f"
    town("244948048", "Budynek handlowy, ul. 3 Maja 4", "three storeys of grey plaster over a ground floor of dark stone with shop windows and doors, a narrow dark cornice.",
         dict(wall="#a9a6a0", ground=stone, trim="#8f8c87", plinth="#5d5b59", roof="#4f5154", frame="#4a4c4e", door="#59686f", glass="#4f5e66"), plinth_m=.4, ground_m=4.2, string_courses_m=[4.3],
         storeys=[dict(sill_m=.7, height_m=2.6, width_m=2.1, bays_t_m=[2.4, 4.9, 10.2, 15.2]), dict(sill_m=5.3, height_m=1.8, width_m=1.2, bays_t_m=[2.0, 4.6, 7.2, 9.8, 12.4, 15.0]), dict(sill_m=8.8, height_m=1.8, width_m=1.2, bays_t_m=[2.0, 4.6, 7.2, 9.8, 12.4, 15.0])],
         front=dict(doors=[dict(t_m=.8, width_m=1.2, height_m=2.8, steps=1), dict(t_m=8.2, width_m=1.4, height_m=2.8, steps=1), dict(t_m=13.0, width_m=1.2, height_m=2.8, steps=1)]))
    frames = [b for t in (6.6, 9.8, 13.0, 16.2, 19.6) for y in (4.7, 8.0) for b in (dict(rect_m=[t - .95, t + .95, -.28, 0], from_m=y, to_m=y + 2.35, color="#e9eae8", top="#e9eae8"), dict(rect_m=[t - .72, t + .72, -.3, 0], from_m=y + .2, to_m=y + 2.15, color="#4b5c66", top="#4b5c66"), dict(rect_m=[t - .03, t + .03, -.33, 0], from_m=y + .2, to_m=y + 2.15, color="#3a3d40", top="#3a3d40"), dict(rect_m=[t - .72, t + .72, -.34, -.3], from_m=y + .2, to_m=y + .85, color="#8ea6b0", top="#8ea6b0"))]
    town("244948049", "Galeria handlowa, ul. 3 Maja 6 (róg)", "grey plaster with two rows of windows in deep white frames, a glass corner at the left divided by grey slabs, a glazed ground floor with dark pillars.",
         dict(wall="#b1aeaa", trim="#8d8b88", ground="#c5c5c2", plinth="#4a4a4b", roof="#47494c", frame="#3a3d40", door="#4b5c66", glass="#4b5c66"), plinth_m=.25, ground_m=3.8, storeys=[dict(sill_m=.35, height_m=2.6, width_m=2.5, bays_t_m=[6.0, 13.6, 16.4, 19.2])],
         front=dict(doors=[dict(t_m=10.4, width_m=2.4, height_m=2.9, steps=1)]),
         blocks=[*frames, *(dict(rect_m=[-.12, 3.6, -.12, 6.5], from_m=y, to_m=z, color="#5f7784", top="#5f7784") for y, z in ((.3, 3.4), (4.0, 7.0), (7.6, 10.6))), *(dict(rect_m=[-.3, 3.8, -.3, 6.7], from_m=y, to_m=y + .6, color="#8d8b88", top="#8d8b88") for y in (3.4, 7.0, 10.6)),
                 *(dict(rect_m=[t, t + .07, -.16, 0], from_m=.3, to_m=10.6, color="#d5d7d8", top="#d5d7d8") for t in (0, 1.2, 2.4, 3.5)), *(dict(rect_m=[t, t + .3, -.1, 0], from_m=0, to_m=3.8, color="#55565a", top="#55565a") for t in (4.2, 8.3, 12.0, 20.8))])
    mint = "#a9cdb0"
    town("245162691", "Dom ze sklepami, ul. 3 Maja 14", "a pale upper floor with a frieze of green squares above a mint green ground floor, two gabled attics with small balconies, a balcony with flowers over the door.",
         dict(wall="#e3e0d8", ground=mint, gable="#e3e0d8", trim="#8fba9a", plinth="#8fb79a", roof="#4b4441", frame="#463b35", door="#463b35", glass="#4d5a60", rail="#26272a"), eave_m=8.7, plinth_m=.4, ground_m=4.1, string_courses_m=[4.2], drop=("chimneys",),
         storeys=[dict(sill_m=.9, height_m=2.3, width_m=1.5, bays_t_m=[3.2]), dict(sill_m=5.2, height_m=1.7, width_m=1.15, bays_t_m=[1.6, 3.8, 8.0, 10.3])], roof=dict(dormers=[]),
         front=dict(doors=[dict(t_m=1.0, width_m=1.1, height_m=2.4), dict(t_m=5.6, width_m=1.6, height_m=2.8, steps=1)], balconies=[dict(t_m=5.5, width_m=3.5, level_m=4.65, depth_m=1.1), dict(t_m=3.2, width_m=1.9, level_m=8.95, depth_m=.35), dict(t_m=9.3, width_m=1.9, level_m=8.95, depth_m=.35)],
                    gables=[dict(t0_m=t - 1.7, t1_m=t + 1.7, eave_m=10.6, peak_m=12.1, openings=[dict(width_m=1.3, height_m=1.7, sill_m=9.0)]) for t in (3.2, 9.3)]),
         blocks=[*flat_opening(9.2, 3.8, .9, 3.2, "#4d5a60", "#6b4a3c"), *flat_opening(5.6, 1.1, 4.75, 6.9, "#4d5a60", "#463b35"), *(dict(rect_m=[.4 + .62 * k, .72 + .62 * k, -.03, 0], from_m=7.55, to_m=7.87, color="#8fba9a", top="#8fba9a") for k in range(19)),
                 *(dict(rect_m=[3.9 + .42 * k, 4.2 + .42 * k, -1.25, -1.05], from_m=5.3, to_m=5.75, color=c, top=c) for k, c in enumerate(("#b8324a", "#7d9a52", "#c9405a", "#b8324a", "#7d9a52", "#c9405a", "#b8324a", "#c9405a")))])
    town("245162693", "Dom z facjatą, ul. 3 Maja 18", "a low ochre house with a gabled attic in the middle, two old windows in it, wide new ones below, a recessed doorway with a grille at the left, a weathered foot.",
         dict(wall="#c5b28a", trim="#a89672", plinth="#a59a86", roof="#5b5f66", frame="#eceae4", door="#4d3a2e", glass="#4a5357", stone="#8d6a58"), eave_m=4.9, plinth_m=.6, cornice=dict(height_m=.3),
         storeys=[dict(sill_m=1.3, height_m=1.7, width_m=1.25, bays_t_m=[5.4, 7.7, 9.4])], front=dict(doors=[dict(t_m=1.5, width_m=1.3, height_m=2.7, steps=2)], gables=[dict(t0_m=4.2, t1_m=9.2, eave_m=6.7, peak_m=8.1, openings=[dict(width_m=1.0, height_m=1.15, sill_m=5.1, offset_m=-1.2), dict(width_m=1.0, height_m=1.15, sill_m=5.1, offset_m=1.2)])]))
    town("245162692", "Dom, ul. 3 Maja 22", "a narrow cream house with two dark windows and a blind panel between them, a ledge over the ground floor, a glazed door at the left over a low brick foot.",
         dict(wall="#e3cfae", trim="#f0e6d0", plinth="#83453a", roof="#6b6662", frame="#3d3431", door="#3d3431", glass="#525d62", stone="#b7a38c"), eave_m=8.6, plinth_m=.75, cornice=dict(height_m=.4), string_courses_m=[4.3], roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=8.6)]),
         storeys=[dict(sill_m=5.2, height_m=1.65, width_m=1.45, bays_t_m=[1.7, 5.4])], front=dict(doors=[dict(t_m=1.6, width_m=1.6, height_m=2.6, steps=1, color="#6d7a80")]),
         blocks=[dict(rect_m=[3.1, 4.1, -.03, 0], from_m=4.9, to_m=7.2, color="#ecdcc0", top="#ecdcc0"), *canopy(-.05, 7.15, 4.5, .35, "#4a3f3a", .1, .12), *flat_opening(5.2, 1.8, 1.2, 2.9, "#525d62", "#3d3431")])
    town("245162688", "Biuro, ul. 3 Maja 26", "grey-beige plaster with dark grey piers between the windows, a ground floor with two doors over grey steps with steel rails.",
         dict(wall="#b9b2a3", trim="#6a6a6c", plinth="#6a6a6c", roof="#5a5654", frame="#4a3631", door="#4a3631", glass="#51606a", stone="#9a9892", rail="#8d9194"), plinth_m=.7, eave_m=8.4, roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=8.4)]),
         storeys=[dict(sill_m=1.2, height_m=1.9, width_m=1.4, bays_t_m=[1.5, 5.8, 8.0]), dict(sill_m=5.0, height_m=1.5, width_m=1.4, bays_t_m=[1.4, 3.6, 5.8, 8.0])], front=dict(doors=[dict(t_m=3.7, width_m=1.2, height_m=2.4, steps=4)]),
         blocks=[*(dict(rect_m=[t - .35, t + .35, -.07, 0], from_m=.7, to_m=7.3, color="#77787b", top="#77787b") for t in (.35, 2.5, 4.7, 6.9, 8.95)), dict(rect_m=[0, 9.3, -.07, 0], from_m=6.7, to_m=7.1, color="#77787b", top="#77787b")])
    cream = "#e6ddc8"
    town("245162695", "Dom, ul. 3 Maja 28", "a small house banded in red and cream brick, a rounded bay with a balcony above, white boarding on the upper floor, little red gables, steps of pink stone.",
         dict(wall="#e9e8e3", ground="#94493a", trim="#8d3a30", plinth="#7d3c31", roof="#8d3a33", frame="#5a3328", door="#5a3328", stone="#b08f85", glass="#546168", rail="#3a2c2a"), eave_m=6.2, plinth_m=.3, ground_m=3.1, drop=("chimneys",),
         storeys=[dict(sill_m=1.0, height_m=1.6, width_m=1.2, bays_t_m=[1.0, 7.4])],
         front=dict(doors=[dict(t_m=2.3, width_m=1.0, height_m=2.3, steps=2)], gables=[dict(t0_m=3.4, t1_m=7.6, eave_m=6.5, peak_m=8.0, plain=True)]),
         blocks=[*(dict(rect_m=[-.04, 8.4, -.05, 0], from_m=.35 + .5 * k, to_m=.6 + .5 * k, color=cream, top=cream) for k in range(6)), *(dict(rect_m=[5.5 - w, 5.5 + w, -d, 0], from_m=0, to_m=3.0, color="#94493a", top="#94493a", pattern="brick") for w, d in ((2.0, .5), (1.5, .85))),
                 *(dict(rect_m=[5.5 - w - .02, 5.5 + w + .02, -d - .02, 0], from_m=.35 + .5 * k, to_m=.6 + .5 * k, color=cream, top=cream) for k in range(6) for w, d in ((2.0, .5), (1.5, .85))), *flat_opening(5.5, 1.1, .15, 2.4, "#5a3328", "#5a3328", .9),
                 *balcony(3.3, 7.7, 3.25, 1.3, slab="#c9c2b6", color="#3a2c2a"), *flat_opening(5.5, 2.4, 3.4, 5.5, "#546168", "#5a3328"), dict(rect_m=[3.6, 7.4, -1.6, -.85], from_m=-.4, to_m=.18, color="#b08f85", top="#b08f85")])
    town("245162830", "Dom, ul. 3 Maja 32", "light grey plaster above a darker grey ground floor, a balcony in the middle over a door with wide grey steps, two chimneys behind the parapet.",
         dict(wall="#c9cbd0", ground="#a5a7ad", trim="#b7b9bf", plinth="#85868b", roof="#5a4a46", frame="#f6f6f4", door="#e6e7e6", stone="#8b8d93", glass="#59676e", rail="#5a3f39", chimney="#8d4a3c"), eave_m=7.5, ground_m=3.9, plinth_m=.8, roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=7.5)]),
         storeys=[dict(sill_m=1.6, height_m=1.5, width_m=1.6, bays_t_m=[2.2, 9.3]), dict(sill_m=4.8, height_m=1.5, width_m=1.5, bays_t_m=[2.3, 8.7])], front=dict(doors=[dict(t_m=6.2, width_m=1.2, height_m=2.4, steps=4)], balconies=[dict(t_m=6.4, width_m=3.6, level_m=4.25, depth_m=1.0)]),
         blocks=flat_opening(5.6, 1.2, 4.35, 6.4, "#59676e", "#f6f6f4"), chimneys=[dict(t_m=t, d_m=3.5, top_m=8.3, size_m=[.9, .6]) for t in (2.0, 4.2)])
    town("245162829", "Dom, ul. 3 Maja 34", "ochre-yellow plaster on a brown foot, broad three-part windows and a recessed brown doorway in the middle.",
         dict(wall="#d0bd7c", trim="#bfae72", plinth="#6b4438", roof="#5c5450", frame="#f6f5f0", door="#4a2c24", glass="#56636a", stone="#b5aa98"), eave_m=8.0, plinth_m=.75,
         storeys=[dict(sill_m=1.75, height_m=1.5, width_m=2.4, bays_t_m=[2.0, 10.0]), dict(sill_m=5.1, height_m=1.45, width_m=2.2, bays_t_m=[2.7, 10.0])], front=dict(doors=[]),
         blocks=[*flat_opening(6.3, 1.5, 5.2, 6.6), dict(rect_m=[5.2, 7.3, -.04, 0], from_m=.2, to_m=3.6, color="#8f8154", top="#8f8154"), dict(rect_m=[5.2, 7.3, -.05, 0], from_m=.2, to_m=1.7, color="#6b4438", top="#6b4438"), dict(rect_m=[6.1, 7.1, -.08, 0], from_m=.2, to_m=2.5, color="#4a2c24", top="#4a2c24")])
    town("245162828", "Biura, ul. 3 Maja 36 (róg Hożej)", "white plaster between peach fields, a raised middle with a curved top and a three-part window, a ground floor of beige stone with two recessed doors over steps.",
         dict(wall="#e8e6e0", ground="#b08a70", trim="#d9d5cb", plinth="#8f6a55", roof="#4d4745", frame="#f6f5f0", door="#6b5040", glass="#556269", stone="#c9a978"), eave_m=9.6, plinth_m=.4, ground_m=3.9, roof=dict(parts=[dict(kind="flat", ridge="perpendicular", ridge_m=9.6)]),
         storeys=[dict(sill_m=5.2, height_m=1.5, width_m=2.7, bays_t_m=[2.9, 7.2])], front=dict(doors=[dict(t_m=7.8, width_m=1.6, height_m=2.8, steps=1), dict(t_m=10.8, width_m=1.2, height_m=2.8, steps=1)], gables=[dict(t0_m=5.2, t1_m=9.3, eave_m=10.9, peak_m=11.3, kind="arched", plain=False, openings=[dict(width_m=2.2, height_m=1.1, sill_m=8.5)])]),
         blocks=[dict(rect_m=[0, 5.2, -.04, 0], from_m=3.9, to_m=7.6, color="#dfb897", top="#dfb897"), dict(rect_m=[9.3, 12.2, -.04, 0], from_m=3.9, to_m=7.6, color="#dfb897", top="#dfb897"), *flat_opening(2.9, 2.7, 5.2, 6.7, "#556269", "#f6f5f0", .08), *flat_opening(10.8, 1.1, 5.2, 6.7, "#556269", "#f6f5f0", .08)])
    town("245150838", "Dom ze sklepami, ul. 3 Maja 40", "beige-brown plaster, four windows with rolled blinds above, brick bands round the shop openings and a tiled ledge over them.",
         dict(wall="#c29b78", trim="#a98464", plinth="#a5765c", roof="#5b4f49", frame="#f1efe8", door="#efeeea", glass="#57636a", surround="#8d4f3c"), plinth_m=.3, drop=("chimneys",),
         storeys=[dict(sill_m=.8, height_m=1.8, width_m=1.7, surround=True, bays_t_m=[4.5, 7.6]), dict(sill_m=4.2, height_m=1.35, width_m=1.2, bays_t_m=[1.8, 4.5, 7.4, 10.1])], front=dict(doors=[dict(t_m=1.6, width_m=1.3, height_m=2.4), dict(t_m=10.5, width_m=1.3, height_m=2.4)]),
         blocks=canopy(.3, 6.2, 3.7, .6, "#6b4a40", .12, .4))
    town("245150841", "Dom, ul. 3 Maja 42", "dusty pink plaster with a flat roof, a long balcony in the middle, a glazed door under a curved awning at the left, two low flights of steps.",
         dict(wall="#d6b5a0", trim="#c5a48f", plinth="#b5937f", roof="#4f4946", frame="#f6f5f0", door="#e6e5de", glass="#57636a", stone="#a5604c", rail="#4a3a34"), eave_m=8.0, plinth_m=.4, roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=8.0)]),
         storeys=[dict(sill_m=1.4, height_m=1.5, width_m=1.35, bays_t_m=[4.6, 12.2, 14.6]), dict(sill_m=4.7, height_m=1.5, width_m=1.25, bays_t_m=[2.1, 4.8, 12.0, 14.4])],
         front=dict(doors=[dict(t_m=1.8, width_m=1.1, height_m=2.4, steps=1), dict(t_m=8.3, width_m=1.2, height_m=2.4, steps=1)], balconies=[dict(t_m=8.4, width_m=3.6, level_m=4.0, depth_m=1.0)]), blocks=[*flat_opening(8.2, 1.2, 4.1, 6.2), *canopy(.8, 2.9, 3.1, .9, "#4f4a48")])
    town("245150839", "Dom, ul. 3 Maja 46", "grey plaster with dark horizontal bands between the upper windows, a hipped roof of dark tiles, brown frames and a small balcony over the door.",
         dict(wall="#c2c0be", trim="#b0aeab", plinth="#8b8a88", roof="#524a4a", frame="#6f4530", door="#5a4a42", glass="#57636a", rail="#55504c", chimney="#b5553c"), eave_m=6.3, plinth_m=.35,
         storeys=[dict(sill_m=.8, height_m=1.9, width_m=1.9, bays_t_m=[3.1, 8.6]), dict(sill_m=4.0, height_m=1.35, width_m=1.2, bays_t_m=[3.1, 8.6])], front=dict(doors=[dict(t_m=5.85, width_m=1.1, height_m=2.4, steps=1)], balconies=[dict(t_m=5.85, width_m=1.9, level_m=3.45, depth_m=.8)]),
         blocks=[*(dict(rect_m=[0, 11.7, -.03, 0], from_m=y, to_m=y + .62, color="#55504f", top="#55504f") for y in (3.95, 4.95)), *flat_opening(3.1, 1.2, 4.0, 5.35, "#57636a", "#6f4530", .08), *flat_opening(8.6, 1.2, 4.0, 5.35, "#57636a", "#6f4530", .08), *flat_opening(5.85, 1.1, 3.55, 5.5, "#57636a", "#6f4530", .08)])
    town("245163300", "Dom, ul. 3 Maja 48", "a beige house with a flat roof and a brown foot, three windows on each floor, balconies on the side.",
         dict(wall="#d6c1a6", trim="#c5b195", plinth="#8d5646", roof="#544c48", frame="#f6f5f0", door="#6b4a3a", glass="#57636a", rail="#4a3a34"), eave_m=7.6, plinth_m=.7, roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=7.6)]),
         storeys=[dict(sill_m=1.6, height_m=1.4, width_m=1.6, bays_t_m=[1.7, 5.0, 8.3]), dict(sill_m=4.9, height_m=1.4, width_m=1.4, bays_t_m=[1.7, 5.0, 8.3])], front=dict(doors=[]),
         facades=dict(left=dict(bays_m=[2.2, 7.6], doors=[dict(t_m=5.0, width_m=1.1, height_m=2.4, steps=3)], color="#d6c1a6"), right=dict(bays_m=[2.2, 5.0, 7.6], color="#d6c1a6")))
    # The narrow wing at the street is a floor higher than the house looks from the side: its gable stands behind a terrace, and a second roof crosses it
    # further back (GUGiK surface model of 2025; Street View, September 2024).
    wing = [body([(3.1, 7.6), (9.1, 7.6), (9.1, 9.95), (6.1, 11.95), (3.1, 9.95)], .9, 17.4, "#8f8780"), slab(3.1, 9.1, .0, .9, 7.6, 8.6, "#8f8780"),
            *slope(2.7, 6.1, .5, 17.7, 9.7, 12.0, "#4a4744", axis="t", over=(0, 0), thick=.1), *slope(6.1, 9.5, .5, 17.7, 12.0, 9.7, "#4a4744", axis="t", over=(0, 0), thick=.1)]
    glazed = [dict(b, rect_m=[*b["rect_m"][:2], round(b["rect_m"][2] + .9, 3), .9]) for t in (4.9, 7.3) for b in flat_opening(t, 1.9, 8.9, 10.2)]
    town("917404126", "Dom ze sklepem, ul. 3 Maja 50", "a narrow tall house of grey-brown plaster, gable to the street: a terrace before a glazed attic, a wide blind wall below, shop windows and dark stone at street level.",
         dict(wall="#8f8780", ground="#57534f", trim="#4a4643", plinth="#45423f", roof="#4a4744", frame="#3a3735", door="#57666e", glass="#57666e", rail="#3a3735"), eave_m=7.9, plinth_m=.25, ground_m=3.1, drop=("chimneys",), roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=11.9, rect_m=[0, 6.1, 6.2, 17.8], on_walls=True)]),
         storeys=[dict(sill_m=.4, height_m=2.4, width_m=2.4, bays_t_m=[5.9])], front=dict(doors=[dict(t_m=2.6, width_m=1.8, height_m=2.5)]),
         blocks=[*wing, *glazed, *rail(3.2, 9.0, .06, 8.6, .8), dict(rect_m=[4.0, 8.0, -.03, 0], from_m=5.0, to_m=6.7, color="#9d958d", top="#9d958d")],
         facades=dict(left=dict(bays_m=[3, 7, 11, 15], color="#8f8780"), right=dict(bays_m=[3, 7, 11, 15], color="#8f8780")))
    town("245163301", "Biura, ul. 3 Maja 54A", "a new office house set back from the street: grey panels with ochre strips between the windows of the two lower floors, a wide gable in the sheet roof filled with one big window of many panes.",
         dict(wall="#a9a7a4", trim="#8b8a88", plinth="#7a7977", roof="#6b6e70", frame="#f6f5f0", door="#57636a", glass="#57636a"), plinth_m=.3, drop=("chimneys",),
         storeys=[dict(sill_m=y, height_m=1.4, width_m=1.2, bays_t_m=[2.0, 4.6, 7.2, 9.8]) for y in (4.3, 7.2)] , front=dict(doors=[dict(t_m=2.0, width_m=1.2, height_m=2.4), dict(t_m=7.2, width_m=1.2, height_m=2.4)], gables=[dict(t0_m=1.0, t1_m=10.8, eave_m=9.6, peak_m=12.4)]),
         blocks=[*flat_opening(4.6, 1.8, .6, 2.6), *flat_opening(9.8, 1.8, .6, 2.6), *(dict(rect_m=[t - .5, t + .5, -.03, 0], from_m=.3, to_m=5.9, color="#d4a45e", top="#d4a45e") for t in (3.3, 5.9, 8.5)),
                 *(dict(rect_m=[t - .03, t + .03, -.03, 0], from_m=0, to_m=9.6, color="#8e8c89", top="#8e8c89") for t in (1.9, 4.6, 7.2, 9.8)),
                 *flat_opening(5.9, 5.6, 9.75, 11.7, "#3f4a52", "#f2f1ec", .08)])
    board = "#7d4634"
    town("245163298", "Dom drewniany, ul. 3 Maja 58", "a long low house of red-brown boards on a vertical-boarded foot: three doors, broad windows in carved frames, a wide eave, an eyebrow window in the corrugated roof and two chimneys.",
         dict(wall=board, side="#70402f", gable="#70402f", trim="#5d3226", surround="#5d3226", plinth="#6b3a2b", roof="#5f5a57", frame="#eceae4", door="#4a2a20", glass="#4a5357", chimney="#8f8378"), walls="timber", plinth_m=.9, eave_m=3.3,
         storeys=[dict(sill_m=1.0, height_m=1.55, width_m=1.35, surround=True, bays_t_m=[1.1, 6.2, 12.9, 17.2])], front=dict(doors=[dict(t_m=3.2, width_m=1.4, height_m=2.4, steps=1), dict(t_m=10.4, width_m=1.1, height_m=2.4, steps=1), dict(t_m=15.0, width_m=1.2, height_m=2.4, steps=1)]),
         roof=dict(overhang_m=.6, parts=[dict(kind="half_hip", ridge="parallel", ridge_m=7.95)], dormers=[dict(t_m=7.6, width_m=1.2, height_m=.55, up=.25, kind="shed", color="#6b3a2b")]), chimneys=[dict(t_m=t, d_m=7.2, top_m=8.7, size_m=[.8, .6]) for t in (7.2, 9.6)])
    pillar = "#8f3a33"
    eight = [1.85 + 3.67 * k for k in range(8)]
    town("217424448", "Gmach, ul. 3 Maja 60", "white plaster divided by dark red pillars, broad windows with many panes and red panels below the upper ones, an entrance recess with wide steps and a long ramp.",
         dict(wall="#e3e0da", trim="#d5d2cb", plinth="#8d8a85", roof="#4d4b4a", frame="#f6f5f0", door="#3f4548", glass="#56646c", stone="#a5695a", rail="#5a3a34"), plinth_m=.9, cornice=dict(height_m=.5), drop=("chimneys",),
         storeys=[dict(sill_m=1.55, height_m=1.9, width_m=2.6, bays_t_m=[t for k, t in enumerate(eight) if k != 4]), dict(sill_m=5.2, height_m=1.95, width_m=2.6, bays_t_m=eight)], front=dict(doors=[]),
         blocks=[*(dict(rect_m=[max(0, 3.67 * k - .42), min(29.4, 3.67 * k + .42), -.12, 0], from_m=.6, to_m=7.2, color=pillar, top=pillar) for k in range(9)), *(dict(rect_m=[t - 1.4, t + 1.4, -.06, 0], from_m=4.35, to_m=5.1, color=pillar, top=pillar) for t in eight),
                 *stairs(14.4, 18.7, .9, 6, "#a5695a", pad=1.2), *flat_opening(16.5, 2.4, .95, 3.4, "#3f4548", "#d5d2cb"), dict(rect_m=[3.0, 14.4, -1.6, -.2], from_m=-.4, to_m=.6, color="#8d8a85", top="#a5a29b"), *rail(3.0, 14.4, -1.55, .6, color="#5a3a34", step=1.4), *rail(14.4, 14.44, -1.15, .9, color="#5a3a34"), *rail(18.66, 18.7, -1.15, .9, color="#5a3a34"),
                 *(dict(rect_m=[t - .03, t + .03, -.1, 0], from_m=s, to_m=s + 1.9, color="#f6f5f0", top="#f6f5f0") for k, t0 in enumerate(eight) for t in (t0 - .65, t0 + .65) for s in (1.55, 5.2) if s > 2 or k != 4)])
    return out


def dates():
    return _dates(DATES)
