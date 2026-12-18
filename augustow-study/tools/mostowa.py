"""Ulica Mostowa house by house, seen in Street View of August and September 2024. Written like tools/maja.py.

The first schematic record had the houses from 18 to 28 one plot off; here every front stands on the footprint whose measured
heights fit it: 18 is the low brown house, 20 the long red timber one, 24 the three-storey corner of Sienkiewicza."""
from maja import canopy, flat_opening
from market import balcony, bow, door, foliage, rail, stairs, win, writers  # noqa: F401
from market import dates as _dates

VIEW = {"name": "Google Street View, ulica Mostowa, August and September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}

DATES = {
    "245166237": (1990, 2008, "stone-faced pavilion with a pediment"), "245166236": (1970, 1990, "two-storey row of shops"), "245166238": (1970, 1990, "two-storey row of shops"),
    "245166235": (1970, 1990, "two-storey row of shops"), "245166234": (1975, 2010, "single-storey shop"), "245166337": (1880, 1939, "low house, boarded later"),
    "245166447": (1998, 2014, "new house with a curved attic"), "245471697": (1992, 2005, "house with panels of brick and timber balconies"), "245471693": (1992, 2005, "house with curved balconies"),
    "245474235": (1990, 2004, "house with round-headed dormers"), "245474388": (1930, 1975, "low flat-roofed house"), "1085184774": (2008, 2022, "new striped house with a passage"),
    "245475059": (1860, 1925, "long boarded timber house"), "245475058": (1870, 1930, "single-storey house with a steep roof"), "245475772": (1995, 2012, "corner house with terraces"),
    "245475775": (1955, 1978, "half of a two-storey double house"), "245475774": (1955, 1978, "half of a two-storey double house"),
    "245475932": (1925, 1960, "villa with a double stair"), "245475933": (1925, 1960, "villa with a double stair"),
    "245470004": (1960, 1980, "flat-roofed terraced house"), "245470010": (1960, 1980, "flat-roofed terraced house"), "245470007": (1960, 1980, "flat-roofed terraced house"),
    "245166448": (1960, 1980, "cube house"), "245475056": (1994, 2006, "house with two arched attics"), "245475057": (1994, 2010, "house with a tower bay, partly unfinished"),
    "245475204": (1975, 2000, "pavilion"), "245475205": (1860, 1925, "low timber house"), "245475207": (1994, 2006, "house with an arched front on columns"),
    "245166336": (1996, 2006, "pharmacy with a curved attic"), "245166335": (1890, 1930, "low house with shops, roof later"),
    "245475773": (1996, 2012, "long house with an arched bay"),
}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2024")
    gravel = "#8f8d88"
    # ---- even side from the market square
    town("245166237", "Apteka, ul. Mostowa 2", "grey stone facing under a low pediment, three round-headed windows in the middle between two wide ones, a glazed ground floor.",
         dict(wall="#b9b6ae", trim="#a5a29a", plinth="#7a5a50", roof="#5a5754", frame="#4b3a32", door="#4b3a32", glass="#4f5d64"), eave_m=8.7, plinth_m=.6, string_courses_m=[4.0, 4.65, 7.6], cornice=dict(height_m=.3), roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=8.7)]),
         storeys=[dict(sill_m=.85, height_m=2.6, width_m=2.1, bays_t_m=[1.4]), dict(sill_m=5.1, height_m=2.0, width_m=2.2, bays_t_m=[1.6, 9.3]), dict(sill_m=5.1, height_m=2.0, width_m=.95, arched=True, bays_t_m=[4.2, 5.4, 6.6])],
         front=dict(doors=[dict(t_m=8.9, width_m=1.9, height_m=2.9, steps=1)], gables=[dict(t0_m=3.0, t1_m=7.9, eave_m=9.3, peak_m=10.4, projection_m=.12, plain=True)]),
         blocks=[*flat_opening(5.1, 3.4, .85, 3.45, "#4f5d64", "#4b3a32"), *(dict(rect_m=[t, t + .5, -.1, 0], from_m=.6, to_m=8.6, color="#c4c1b9", top="#c4c1b9") for t in (0, 2.75, 7.75, 10.5)),
                 *(b for t in (4.2, 5.4, 6.6) for b in flat_opening(t, .95, 5.1, 7.0, "#4f5d64", "#4b3a32", .16))])
    dark = "#4c3c33"

    def row(way, name, width, leaves, ground, seen):
        panes = max(3, round(width / 1.1))
        glass = [win((k + .5) * width / panes, width / panes * .86, 4.75, 1.75) for k in range(panes)]
        shop = [win(width * .28, width * .4, .75, 2.0), door(width * .66, 1.1, 2.5, .15, "#5d4433"), win(width * .86, width * .18, .75, 2.0)]
        block(way, name, seen, colors=dict(wall=dark, roof="#4b4643", trim="#3a2e27", frame="#8a7b6b", glass="#58666c", plinth="#7a4a3a", base=dark, sheet="#3a2e27"),
              bodies=[dict(rect_m=[0, width, .9, 8.6], height_m=4.0, color=ground), dict(rect_m=[0, width, .25, 8.6], height_m=7.3)],
              blocks=[dict(rect_m=[-.05, width + .05, -.75, 8.8], from_m=7.2, to_m=7.5, color="#3a2e27", top="#5a534d"), dict(rect_m=[0, width, .2, .3], from_m=3.5, to_m=4.6, color="#5a4637", top="#5a4637"),
                      dict(rect_m=[0, width, -1.2, .9], from_m=-.4, to_m=.12, color="#8d5a49", top="#9a6655"),
                      *foliage([(a * width, b * width, y, z) for a, b, y, z in leaves], d=.22)],
              stacks=[dict(g, out_m=.08) for g in glass] + shop)

    row("245166236", "Pawilony, ul. Mostowa 2A", 6.5, [(.0, .95, 3.2, 4.7), (.55, 1, .3, 5.4), (.72, 1, 4.4, 7.0), (.0, .4, 2.6, 3.9), (.35, .62, 4.4, 5.2), (.6, .9, .1, 2.2), (.8, 1.0, 2.0, 7.2)], "#8a5a47",
        "a row of shops of dark brown timber and brick under a wide flat eave, with a ribbon of windows upstairs, almost hidden in ivy.")
    row("245166238", "Pawilony, ul. Mostowa 2B", 6.3, [(.1, .5, 3.2, 5.2), (.15, .45, 4.8, 7.0), (.3, .5, .4, 3.6), (.5, 1, 3.3, 4.6), (.0, .2, 3.0, 4.2), (.2, .36, 6.2, 7.2)], "#8a5a47",
        "the middle of the row of shops: dark brown timber, a ribbon of windows, ivy climbing up to the eave.")
    row("245166235", "Pawilony, ul. Mostowa 2C", 5.3, [(.8, 1, 3.4, 5.2), (.88, 1, 2.2, 4.0)], "#8f9ba3", "the end of the row of shops: dark brown timber above a blue-grey ground floor, a ribbon of windows under the flat eave.")
    town("245166234", "Sklep, ul. Mostowa 2D", "a small single-storey shop of grey plaster with one wide window and a glazed door.",
         dict(wall="#a9abb1", trim="#8f9196", plinth="#8f9196", roof="#6a6b6e", frame="#f1f1ee", door="#e8e8e4", glass="#5a6970"), plinth_m=.2, storeys=[dict(sill_m=1.0, height_m=1.2, width_m=2.2, bays_t_m=[2.0])], front=dict(doors=[dict(t_m=4.8, width_m=1.0, height_m=2.3, steps=1)]))
    board = "#e6e3d8"
    town("245166337", "Dom, ul. Mostowa 4", "a low house clad in white boards under a pale grey sheet roof, two white doors on a flight of brick steps and a wide attic with a timber balcony above them.",
         dict(wall=board, trim="#d5d1c4", plinth="#b3a594", roof="#98a3ad", frame="#f7f6f2", door="#eeeeea", glass="#566369", stone="#9d6d58", rail="#6d4a3a", chimney="#b5b0a6"), walls="timber", eave_m=3.6, plinth_m=.5,
         storeys=[dict(sill_m=1.2, height_m=1.65, width_m=1.5, bays_t_m=[1.5, 8.7])], front=dict(doors=[dict(t_m=3.9, width_m=1.1, height_m=2.5, steps=0), dict(t_m=6.3, width_m=1.1, height_m=2.5, steps=0)]), roof=dict(dormers=[]),
         blocks=[dict(rect_m=[3.0, 7.6, .02, 4.6], from_m=3.5, to_m=6.35, color=board, top="#98a3ad", pattern="timber"), dict(rect_m=[2.7, 7.9, -.35, 5.2], from_m=6.35, to_m=6.5, color="#7a6a5c", top="#98a3ad"), *balcony(3.2, 7.2, 3.85, .95, slab="#8d7a68", color="#6d4a3a", step=.2),
                 *flat_opening(4.2, 1.1, 4.55, 5.8, "#566369", "#f7f6f2", .05), *flat_opening(6.0, 1.0, 3.9, 5.95, "#566369", "#f7f6f2", .05), *stairs(2.2, 8.0, .5, 3, "#9d6d58", pad=1.1)])
    ash = "#a9aaa9"
    town("245166447", "Dom ze sklepami, ul. Mostowa 8", "a grey house with a raised middle under a curved top, dark frames, a passage at the left and a wide flight of steps with a ramp before the glazed ground floor.",
         dict(wall=ash, trim="#8d8e8d", plinth="#8d8e8d", roof="#4a4d51", frame="#2f3336", door="#46525a", glass="#4a5962", stone="#a5a29b", rail="#b9bdc0"), eave_m=9.0, plinth_m=.6, string_courses_m=[4.3], roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=12.3)]),
         storeys=[dict(sill_m=.8, height_m=2.8, width_m=2.1, bays_t_m=[5.0, 13.9, 16.4]), dict(sill_m=5.5, height_m=1.5, width_m=1.45, bays_t_m=[2.4, 5.0, 7.8, 10.3, 13.8, 16.4])],
         front=dict(doors=[dict(t_m=9.1, width_m=2.4, height_m=3.0, steps=0)], gate=dict(t_m=2.0, width_m=3.0, height_m=3.6),
                    gables=[dict(t0_m=5.9, t1_m=12.2, eave_m=11.5, peak_m=12.8, kind="arched", projection_m=.45, openings=[dict(width_m=1.4, height_m=1.4, sill_m=8.7, offset_m=o) for o in (-1.25, 1.25)])]),
         blocks=[*stairs(3.8, 12.4, .75, 4, "#a5a29b", deep=.4, pad=1.6), dict(rect_m=[12.4, 18.0, -2.4, -.6], from_m=-.4, to_m=.45, color="#a5a29b", top="#b5b2ab"), *rail(12.4, 18.0, -2.35, .45, color="#b9bdc0", step=1.4), *rail(12.4, 18.0, -.65, .45, color="#b9bdc0", step=1.4),
                 dict(rect_m=[6.3, 11.8, -.55, 0], from_m=.75, to_m=3.75, color="#4a5962", top="#4a5962"), *(dict(rect_m=[t, t + .08, -.6, 0], from_m=.75, to_m=3.75, color="#2f3336", top="#2f3336") for t in (6.3, 7.7, 9.0, 10.4, 11.72))])
    brick = "#92493a"
    town("245471697", "Dom ze sklepem, ul. Mostowa 10", "grey-cream plaster with fields of brick, a gable and a gabled dormer, a long timber balcony on white columns over a terrace with shops, a small triangular balcony above it, a side wing with a gateway.",
         dict(wall="#cdc8bb", trim="#b5b0a3", plinth=brick, roof="#8f3f34", frame="#f3f2ec", door="#e3e1da", glass="#55636a", stone="#b0a89a", rail="#2f2d2c"), eave_m=9.3, plinth_m=1.0,
         roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=14.0, rect_m=[0, 11.8, 1.71, 13.08]), dict(kind="gable", ridge="parallel", ridge_m=10.5, eave_m=7.4, rect_m=[11.8, 15.21, 1.71, 13.08])], dormers=[]),
         storeys=[dict(sill_m=1.3, height_m=2.2, width_m=1.2, bays_t_m=[1.9, 8.4, 10.4]), dict(sill_m=5.0, height_m=1.6, width_m=1.7, bays_t_m=[1.9, 10.3])],
         front=dict(doors=[dict(t_m=4.2, width_m=1.2, height_m=2.4, steps=0), dict(t_m=6.3, width_m=1.2, height_m=2.4, steps=0)], gate=dict(t_m=13.4, width_m=2.4, height_m=3.0),
                    gables=[dict(t0_m=0, t1_m=7.8, eave_m=11.6, peak_m=14.3, openings=[dict(width_m=1.7, height_m=1.25, sill_m=8.4, offset_m=-2.0), dict(width_m=.8, height_m=1.2, sill_m=8.4, offset_m=-.2), dict(width_m=.7, height_m=.8, sill_m=11.9), dict(width_m=1.2, height_m=2.1, sill_m=7.95, offset_m=1.9)]),
                            dict(t0_m=8.5, t1_m=12.0, eave_m=10.9, peak_m=12.6, openings=[dict(width_m=1.8, height_m=1.2, sill_m=9.0)])]),
         blocks=[dict(rect_m=[.9, 2.95, -.05, 0], from_m=4.6, to_m=6.95, color=brick, top=brick, pattern="brick"), dict(rect_m=[.9, 2.95, -.05, 0], from_m=8.1, to_m=9.95, color=brick, top=brick, pattern="brick"), dict(rect_m=[4.5, 7.5, -.05, 0], from_m=7.4, to_m=11.5, color=brick, top=brick, pattern="brick"),
                 *flat_opening(1.9, 1.7, 5.0, 6.6, "#55636a", "#f3f2ec", .08), *flat_opening(1.9, 1.7, 8.4, 9.65, "#55636a", "#f3f2ec", .08), *flat_opening(5.8, 1.2, 7.9, 10.0, "#55636a", "#f3f2ec", .08), *flat_opening(5.6, 2.8, 4.6, 6.7, "#55636a", "#8f5a3f"),
                 dict(rect_m=[2.9, 9.4, -1.3, 0], from_m=4.3, to_m=4.5, color="#b5b0a3", top="#b5b0a3"), *(dict(rect_m=[2.9, 9.4, -1.32, -1.26], from_m=y, to_m=y + .16, color="#8f5a3f", top="#8f5a3f") for y in (4.6, 4.85, 5.1, 5.35)), *(dict(rect_m=[t, t + .06, -1.3, 0], from_m=y, to_m=y + .16, color="#8f5a3f", top="#8f5a3f") for t in (2.9, 9.34) for y in (4.6, 4.85, 5.1, 5.35)),
                 *(dict(rect_m=[5.8 - w, 5.8 + w, -d, 0], from_m=7.65, to_m=7.82, color="#cdc8bb", top="#b5b0a3") for w, d in ((1.5, .35), (1.0, .7), (.5, 1.0))), *rail(4.5, 7.1, -.6, 7.82, .9),
                 *(dict(rect_m=[t - .14, t + .14, -1.2, -.92], from_m=.9, to_m=4.3, color="#efeee9", top="#efeee9", shape="column") for t in (3.0, 4.9, 7.4, 9.3)), dict(rect_m=[0, 11.7, -1.5, 0], from_m=-.4, to_m=.95, color=brick, top="#b0a89a"), *stairs(4.9, 7.4, .95, 4, "#b0a89a", d=-1.5)])
    cream = "#e2d5b9"
    town("245471693", "Dom z restauracją, ul. Mostowa 12", "cream plaster with panels of brick, a brick ground floor with broad segmental windows, a long curved balcony, a smaller one above it under a glazed canopy, red tiled eaves.",
         dict(wall=cream, ground=brick, trim="#c9bb9c", plinth="#7d3d31", roof="#9a4032", frame="#f5f4ef", door="#3f3430", glass="#54636b", rail="#4a3b35", stone="#8f8a82", chimney=brick), eave_m=9.3, plinth_m=1.1, ground_m=2.4, roof=dict(dormers=[], parts=[dict(kind="gable", ridge="parallel", ridge_m=14.6)]), drop=("chimneys",),
         storeys=[dict(sill_m=1.9, height_m=1.9, width_m=2.4, arched=True, bays_t_m=[5.4, 8.6]), dict(sill_m=5.5, height_m=1.6, width_m=1.2, bays_t_m=[1.6, 3.2, 6.6, 8.8])],
         front=dict(doors=[dict(t_m=2.0, width_m=1.8, height_m=2.6, steps=2)], balconies=[], gables=[dict(t0_m=6.9, t1_m=9.9, eave_m=11.0, peak_m=11.3, openings=[dict(width_m=1.2, height_m=1.3, sill_m=9.5)], trim=False), dict(t0_m=.8, t1_m=3.4, eave_m=11.0, peak_m=11.3, openings=[dict(width_m=1.1, height_m=1.3, sill_m=9.5)], trim=False)]),
         blocks=[*bow(4.1, 3.5, 4.9, 1.25, slab=cream, color="#4a3b35"), *bow(5.0, 1.75, 8.2, 1.0, slab=cream, color="#4a3b35", n=9), dict(rect_m=[3.3, 6.7, -1.15, .8], from_m=10.95, to_m=11.05, color="#8fa0a8", top="#a5b4bb"),
                 *(dict(rect_m=[t, t + .06, -1.1, -1.04], from_m=8.2, to_m=10.95, color="#4a3b35", top="#4a3b35") for t in (3.6, 6.3)), dict(rect_m=[5.9, 7.2, -.04, 0], from_m=4.95, to_m=9.2, color=brick, top=brick, pattern="brick"), *flat_opening(6.6, .9, 5.1, 7.1, "#54636b", "#f5f4ef", .08)])
    town("245474235", "Apteka, ul. Mostowa 12C", "two fronts in one: at the left a narrow tower of brick and cream with two deep balconies and a half-round window, at the right a white front with four windows and two round-headed attics in a red roof.",
         dict(wall="#eceae3", gable="#e9dfc6", trim="#d5d1c6", plinth=brick, roof="#94392f", frame="#f5f4ef", door="#3f3430", glass="#54636b", rail="#3a3331", stone="#a5a29b", chimney=brick), eave_m=7.9, plinth_m=.5,
         storeys=[dict(sill_m=1.0, height_m=2.1, width_m=1.9, bays_t_m=[5.6]), dict(sill_m=5.1, height_m=1.5, width_m=1.05, bays_t_m=[5.0, 6.5, 8.0, 9.5])], roof=dict(dormers=[]),
         front=dict(doors=[dict(t_m=8.0, width_m=1.4, height_m=2.5, steps=1)], gables=[dict(t0_m=0, t1_m=4.2, eave_m=11.2, peak_m=12.4, projection_m=.1, plain=True, oculus=dict(level_m=11.2, radius_m=.35)),
                                                                                  *(dict(t0_m=t - 1.15, t1_m=t + 1.15, eave_m=9.8, peak_m=10.8, kind="arched", openings=[dict(width_m=1.3, height_m=1.5, sill_m=8.5, arched=True)]) for t in (5.7, 8.3))]),
         blocks=[dict(rect_m=[0, 4.2, -.14, 0], from_m=0, to_m=4.4, color=brick, top=brick, pattern="brick"), *flat_opening(1.4, 1.1, .2, 2.5, "#3f3430", "#6d3a2e", .18), *flat_opening(3.1, .9, 1.3, 2.4, "#54636b", "#6d3a2e", .18), *(dict(rect_m=[2.1 - w, 2.1 + w, -.2, 0], from_m=3.0 + .16 * k, to_m=3.16 + .16 * k, color="#54636b", top="#54636b") for k, w in enumerate((1.05, 1.0, .92, .78, .55))),
                 *(b for y in (4.4, 7.75) for b in (dict(rect_m=[.25, 3.95, -.16, 0], from_m=y + .1, to_m=y + 2.6, color="#5a4a42", top="#5a4a42"), *balcony(0, 4.2, y + .05, 1.0, slab="#e9dfc6", color="#3a3331", step=.14))),
                 *(dict(rect_m=[.5 + .4 * k, .85 + .4 * k, -1.1, -.9], from_m=5.25, to_m=5.6, color=c, top=c) for k, c in enumerate(("#e9e6dd", "#5d7d42", "#d9a0b0", "#e9e6dd", "#5d7d42", "#e9e6dd", "#d9a0b0", "#5d7d42"))), dict(rect_m=[9.2, 10.6, -.04, 0], from_m=.5, to_m=7.8, color="#e2e0d8", top="#e2e0d8")])
    town("245474388", "Dom ze sklepem, ul. Mostowa 18", "a low flat-roofed house of pinkish brown plaster with little attic windows, a broad shop window over a brick foot and an outside stair to a door at the right.",
         dict(wall="#b18c78", trim="#9a7765", plinth="#7d4536", roof="#5d5350", frame="#6b4635", door="#6b4635", glass="#4f5b60", stone="#8d8983", rail="#b5b2ab"), eave_m=5.6, plinth_m=1.3, roof=dict(overhang_m=.5, parts=[dict(kind="flat", ridge="parallel", ridge_m=5.6)]),
         storeys=[dict(sill_m=1.75, height_m=1.5, width_m=2.7, bays_t_m=[2.2]), dict(sill_m=4.5, height_m=.5, width_m=1.0, bays_t_m=[1.9, 4.6])], front=dict(doors=[]),
         blocks=[*flat_opening(5.3, 1.0, 1.35, 3.4, "#4f5b60", "#6b4635"), *(dict(rect_m=[3.0 + .32 * k, 3.32 + .32 * k, -1.2, -.05], from_m=-.4, to_m=.2 + .17 * k, color="#8d8983", top="#a09c95") for k in range(6)), dict(rect_m=[4.9, 6.2, -1.2, 0], from_m=-.4, to_m=1.3, color="#7d4536", top="#a09c95"), *rail(4.9, 6.2, -1.15, 1.3, color="#b5b2ab"), *flat_opening(1.3, 1.5, .45, 1.1, "#4f5b60", "#6b4635")])
    light, dim = "#a9abad", "#54575c"
    wide = lambda a, b, e, p, o: dict(t0_m=a, t1_m=b, eave_m=e, peak_m=p, openings=[dict(width_m=1.3, height_m=1.3, sill_m=8.0, offset_m=x) for x in o])  # noqa: E731
    out_way = "1085184774"
    block_anchor = {"front": [22.9825073, 53.8456446]}
    out.append(dict(target=f"building-osm-way-{out_way}", recipe="town_house", name="Dom z przejazdem, ul. Mostowa", anchors=block_anchor,
                    params=dict(front_at="front", eave_m=8.0, plinth_m=.3, colors=dict(wall=light, side="#b5b7b9", gable=dim, trim=dim, plinth=dim, roof="#34383d", frame="#e9eaea", door="#46535b", glass="#4d5d66", rail="#2d2f32"),
                                storeys=[dict(sill_m=.4, height_m=2.5, width_m=3.9, bays_t_m=[3.4, 9.6]), dict(sill_m=4.75, height_m=1.4, width_m=1.4, bays_t_m=[2.3, 6.4, 9.7, 13.8])],
                                front=dict(doors=[dict(t_m=7.6, width_m=1.6, height_m=2.6)], gate=dict(t_m=14.5, width_m=3.3, height_m=3.3), gables=[wide(1.0, 4.1, 9.7, 10.6, (0,)), wide(5.0, 11.2, 9.7, 11.3, (-1.6, 1.6)), wide(11.9, 15.4, 9.7, 10.6, (0,))]),
                                roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=11.9)]),
                                blocks=[*(dict(rect_m=[a, b, -.04, 0], from_m=y, to_m=z, color=dim, top=dim) for a, b, y, z in ((0, 12.7, 3.1, 4.45), (0, 1.5, 4.45, 6.4), (3.1, 5.6, 4.6, 6.2), (7.2, 8.9, 4.6, 6.2), (10.5, 13.0, 4.6, 6.2), (14.6, 16.8, 4.6, 6.2), (0, 16.8, 6.45, 7.8), (12.7, 16.8, 3.45, 4.45))),
                                        *(b for t in (4.5, 11.5, 16.2) for b in rail(t - .8, t + .55, -.45, 7.95, .8)), *(dict(rect_m=[t, t + .07, -.1, 0], from_m=.4, to_m=2.9, color="#e9eaea", top="#e9eaea") for t in (2.4, 3.4, 4.4, 9.0, 10.2))]),
                    evidence="Measured from the GUGiK surface model: front 16.8 m to Mostowa, depth 11.1 m, eave about 8 to 9.5 m, top 12 m. Street front read off Street View of 2024: grey plaster in light and dark bands, three gabled attics with small iron balconies between them, "
                             "a glazed ground floor and a passage to the yard at the right. Opening sizes, the sides and the back are estimates. Built, judged by eye only, between 2008 and 2022: new striped house with a passage.",
                    sources=[*[s for s in out[0]["sources"] if "GUGiK" in s["name"]], VIEW]))
    ox = "#8b3b31"
    town("245475059", "Dom drewniany, ul. Mostowa 20", "a long low house of upright boards painted oxblood red on a grey plastered foot, white window frames, a door at the right up a flight of grey steps, a pale sheet roof with the ridge along the street.",
         dict(wall=ox, trim="#73302a", plinth="#8f9093", roof="#a3abb1", frame="#f4f3ee", door="#73302a", glass="#4c585d", stone="#8f9093", rail="#8b4a38", chimney="#b5a58c"), walls="timber_upright", eave_m=3.9, plinth_m=1.1, roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=8.3)]),
         storeys=[dict(sill_m=1.75, height_m=1.5, width_m=1.05, surround=True, bays_t_m=[1.6, 4.1, 7.3, 10.6])], chimneys=[dict(t_m=t, d_m=6.3, top_m=9.1, size_m=[.8, .6]) for t in (4.0, 10.5)], front=dict(doors=[]),
         blocks=[*flat_opening(12.5, 1.05, 1.15, 3.3, "#73302a", "#5d2721"), dict(rect_m=[11.7, 13.4, -1.3, 0], from_m=-.4, to_m=1.1, color="#8f9093", top="#b5a98f"), *(dict(rect_m=[13.4 + .3 * k, 13.7 + .3 * k, -1.3, -.05], from_m=-.4, to_m=.92 - .18 * k, color="#8f9093", top="#b5a98f") for k in range(5)), *(dict(rect_m=[11.4 - .3 * k, 11.7 - .3 * k, -1.3, -.05], from_m=-.4, to_m=.92 - .18 * k, color="#8f9093", top="#b5a98f") for k in range(5)), *rail(11.7, 13.4, -1.27, 1.1, color="#8b4a38", step=.85)])
    town("245475058", "Dom parterowy, ul. Mostowa 22", "a low white house under a steep dark brown sheet roof, two windows with white frames and a timber terrace with steps before the door.",
         dict(wall="#efeeea", side="#8d8a86", gable="#8d8a86", trim="#d9d6ce", plinth="#8a4a3b", roof="#4e3c3b", frame="#4a3731", door="#7a4a34", glass="#4f5b60", stone="#8d5b45", rail="#7a4a34", chimney="#a5553f"), eave_m=4.3, plinth_m=.8,
         storeys=[dict(sill_m=1.4, height_m=1.6, width_m=1.35, bays_t_m=[1.9, 7.9])], front=dict(doors=[dict(t_m=4.9, width_m=1.2, height_m=2.5, steps=0)]), blocks=[dict(rect_m=[1.6, 6.4, -1.7, 0], from_m=-.4, to_m=.75, color="#8d5b45", top="#9a6a52"), *rail(1.6, 4.0, -1.65, .75, color="#7a4a34", step=.2), *stairs(4.1, 6.2, .75, 4, "#a0705a", d=-1.7)])
    pale = "#c3c6cc"
    town("245475772", "Dom na rogu Sienkiewicza, ul. Mostowa 24", "a light grey house of three storeys with the top one set back, three windows on each floor, and at the corner two terraces with glass rails under a slanting concrete canopy.",
         dict(wall=pale, trim="#a9acb2", plinth="#b0b2b6", roof="#5d5f63", frame="#f6f6f4", door="#e3e4e4", glass="#55646c", rail="#c9cdd0"), eave_m=8.4, plinth_m=.3, string_courses_m=[4.3], roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=8.4)]), drop=("chimneys",),
         storeys=[dict(sill_m=1.0, height_m=1.8, width_m=1.5, bays_t_m=[2.1, 4.4, 6.7]), dict(sill_m=5.2, height_m=1.6, width_m=1.5, bays_t_m=[2.1, 4.4, 6.7])], front=dict(doors=[dict(t_m=9.3, width_m=1.3, height_m=2.5, steps=1)]),
         facades=dict(right=dict(bays_m=[2.0, 5.0], color=pale)),
         blocks=[dict(rect_m=[1.8, 8.6, .9, 8.2], from_m=8.4, to_m=10.4, color="#b5b8be", top="#5d5f63"), dict(rect_m=[1.5, 8.8, .5, 8.5], from_m=10.4, to_m=10.6, color="#54565a", top="#5d5f63"), *rail(1.8, 8.4, .8, 10.6, .4, color="#3a3c3f", step=.6),
                 *(dict(rect_m=[8.2, 11.6, -1.0, 3.2], from_m=y - .2, to_m=y, color="#d3d5d9", top="#a9acb2") for y in (4.45, 7.95)), *(dict(rect_m=r, from_m=y + .05, to_m=y + .95, color="#b9c6cc", top="#b9c6cc") for y in (4.45, 7.95) for r in ([8.2, 11.6, -1.0, -.96], [11.56, 11.6, -1.0, 3.2])),
                 dict(rect_m=[8.1, 11.8, -1.2, 3.4], from_m=10.5, to_m=10.75, color=pale, top="#a9acb2"), dict(rect_m=[8.3, 9.4, .5, 3.2], from_m=8.4, to_m=10.4, color=pale, top=pale)])
    ochre = "#d3b588"
    pair = dict(wall=ochre, trim="#b99c70", roof="#5a4f49", glass="#54626a", stone="#8d5b48", plinth="#8d5b48")
    town("245475774", "Dom, ul. Mostowa 28", "the left half of a long ochre house: white windows, a glazed door up a side stair with iron rails.",
         dict(pair, frame="#f6f5f0", door="#e3e1d9", rail="#3f342e"), eave_m=8.0, plinth_m=1.1, roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=8.0)]),
         storeys=[dict(sill_m=1.9, height_m=1.6, width_m=2.4, bays_t_m=[6.0]), dict(sill_m=5.2, height_m=1.4, width_m=1.3, bays_t_m=[2.7]), dict(sill_m=5.2, height_m=1.4, width_m=2.2, bays_t_m=[6.2])], front=dict(doors=[]),
         blocks=[*flat_opening(2.2, 1.1, 1.15, 3.4), dict(rect_m=[.4, 3.0, -1.2, 0], from_m=-.4, to_m=1.1, color="#8d5b48", top="#a5a29b"), *(dict(rect_m=[3.0 + .3 * k, 3.3 + .3 * k, -1.2, -.05], from_m=-.4, to_m=.92 - .18 * k, color="#8d5b48", top="#b98a6c") for k in range(5)), *rail(.4, 3.0, -1.17, 1.1, color="#3f342e", step=.5)])
    town("245475775", "Dom, ul. Mostowa 28A", "the right half of the long ochre house: brown three-light windows, a brown door up a stair behind a small front garden, a dark garage gate at the right.",
         dict(pair, frame="#6b432e", door="#5a3828", rail="#3f342e"), eave_m=8.0, plinth_m=.9, roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=8.0)]),
         storeys=[dict(sill_m=1.6, height_m=1.6, width_m=2.2, bays_t_m=[2.4]), dict(sill_m=5.1, height_m=1.45, width_m=2.2, bays_t_m=[2.4, 9.3]), dict(sill_m=5.1, height_m=1.45, width_m=1.4, bays_t_m=[5.3])], front=dict(doors=[dict(t_m=5.3, width_m=1.2, height_m=2.4, steps=4)], gate=dict(t_m=9.3, width_m=2.9, height_m=2.7)),
         blocks=[*(dict(rect_m=[a, b, -3.6, -3.5], from_m=-.2, to_m=.35, color="#a5523f", top="#a5523f") for a, b in ((0, 7.3),)), *rail(0, 10.9, -3.55, .35, .8, color="#a9b0b5", step=.2), *(dict(rect_m=[t, t + .5, -3.0, -2.5], from_m=0, to_m=.8, color=c, top=c) for t, c in ((.8, "#5d7d42"), (2.3, "#6f8f4c"), (3.6, "#547239")))])
    villa = dict(wall="#e4dfd2", trim="#cfc9ba", plinth="#b9b2a3", roof="#77523f", frame="#f6f5f0", door="#4d4039", glass="#54626a", stone="#b0a99b", rail="#4d3a30", chimney="#a5523f")
    fence = lambda a, b: [b_ for t in [a + 3.1 * k for k in range(int((b - a) / 3.1) + 1)] for b_ in (dict(rect_m=[t, t + .45, -4.4, -3.95], from_m=-.2, to_m=1.7, color="#a5523f", top="#c9c4b8"),)] + rail(a, b, -4.2, .35, 1.1, color="#5a3a2c", step=.16) + [dict(rect_m=[a, b, -4.3, -4.1], from_m=-.2, to_m=.35, color="#a5523f", top="#a5523f")]  # noqa: E731
    town("245475933", "Willa, ul. Mostowa 30 (lewe skrzydło)", "the left wing of a pale villa: a hipped brown roof, small attic windows under the eave, a fence with brick posts.",
         villa, eave_m=6.1, plinth_m=.9, storeys=[dict(sill_m=1.5, height_m=1.7, width_m=1.4, bays_t_m=[2.2, 5.4]), dict(sill_m=4.7, height_m=.6, width_m=1.2, bays_t_m=[2.2])], front=dict(doors=[]), drop=("chimneys",),
         roof=dict(parts=[dict(kind="hip", ridge="parallel", ridge_m=9.2)]), blocks=[dict(rect_m=[4.5, 6.5, 0, 8.2], from_m=5.8, to_m=7.6, color="#e4dfd2", top="#77523f"), *flat_opening(5.5, 1.1, 5.1, 6.6), dict(rect_m=[4.6, 5.5, 3.4, 4.2], from_m=7.5, to_m=9.4, color="#a5523f", top="#8d4536"), *fence(0, 6.4)])
    town("245475932", "Willa, ul. Mostowa 30", "a pale villa: a raised middle with a balcony over the door, a double flight of steps, lower wings with a hipped brown roof, brick chimneys, a fence with brick posts.",
         villa, eave_m=6.1, plinth_m=.9, storeys=[dict(sill_m=1.5, height_m=1.7, width_m=1.4, bays_t_m=[5.0, 8.1]), dict(sill_m=4.7, height_m=.6, width_m=1.2, bays_t_m=[8.0])], front=dict(doors=[dict(t_m=1.95, width_m=1.4, height_m=2.6, steps=0)]), drop=("chimneys",),
         roof=dict(parts=[dict(kind="hip", ridge="parallel", ridge_m=9.2)]),
         blocks=[dict(rect_m=[0, 5.8, 0, 8.2], from_m=5.8, to_m=7.6, color="#e4dfd2", top="#77523f"), dict(rect_m=[-.1, 5.9, -.12, 8.3], from_m=7.55, to_m=7.7, color="#8d857a", top="#77523f"), *flat_opening(4.8, 1.1, 5.1, 6.6), *flat_opening(1.9, 1.3, 4.3, 6.5), *balcony(.5, 3.3, 4.2, 1.0, slab="#b9b2a3", color="#3a302b"),
                 dict(rect_m=[.8, 3.1, -1.2, 0], from_m=-.4, to_m=.9, color="#b0a99b", top="#c4beb1"), *(dict(rect_m=[3.1 + .3 * k, 3.4 + .3 * k, -1.2, 0], from_m=-.4, to_m=.75 - .16 * k, color="#b0a99b", top="#c4beb1") for k in range(5)), *(dict(rect_m=[.5 - .3 * k, .8 - .3 * k, -1.2, 0], from_m=-.4, to_m=.75 - .16 * k, color="#b0a99b", top="#c4beb1") for k in range(3)), *rail(.8, 3.1, -1.17, .9, color="#4d3a30"),
                 dict(rect_m=[4.0, 5.2, 3.4, 4.2], from_m=7.5, to_m=9.4, color="#a5523f", top="#8d4536"), *fence(0, 10.6)])
    # ---- odd side
    steel = "#b7b9be"

    def terrace(way, name, seen, wall, frame, step, rail_color, upper, ground, door_t, balc, **more):
        town(way, name, seen, dict(wall=wall, trim="#9a9ca0", plinth="#8d8c8a", roof="#5d5b59", frame=frame, door=more.pop("door", "#4a4642"), glass="#54626a", stone=step, rail=rail_color, chimney="#9a5a48"), plinth_m=1.15, cornice=dict(height_m=.25), eave_m=7.8, roof=dict(parts=[dict(kind="flat", ridge="parallel", ridge_m=7.8)]),
             storeys=[dict(sill_m=1.9, height_m=1.6, width_m=1.6, bays_t_m=ground), dict(sill_m=4.95, height_m=1.5, width_m=1.3, bays_t_m=upper)], front=dict(doors=[dict(t_m=door_t, width_m=1.15, height_m=2.4, steps=6)], balconies=[dict(t_m=balc, width_m=2.6, level_m=4.35, depth_m=1.0)]),
             blocks=[*flat_opening(balc, 1.1, 4.45, 6.5, "#54626a", frame), *rail(0, more["w"], -4.0, 0, 1.15, color=rail_color, step=.2), *more.get("blocks", [])])

    terrace("245470004", "Dom, ul. Mostowa 5", "a grey flat-roofed house, a wide flight of brick steps with iron rails to a door under a balcony with a curved awning, brown window frames.", steel, "#4d4038", "#8f4a3a", "#2c2d2f", [2.0, 6.2], [2.0, 6.4], 4.3, 4.3, w=8.2,
            blocks=canopy(3.2, 5.5, 7.1, .9, "#4d4038"))
    terrace("245470010", "Dom, ul. Mostowa 7", "a light grey flat-roofed house with a small balcony, steps to a door at the left of the middle, a green fence.", "#c6c8cb", "#f6f5f0", "#a5a29b", "#5d7a68", [1.9, 6.9], [6.9], 3.9, 4.4, w=8.5, door="#e3e1da")
    terrace("245470007", "Dom, ul. Mostowa 9", "a cream flat-roofed house with a balcony in the middle, red steps with red rails, a red fence.", "#e2dbc6", "#f6f5f0", "#9a4a3a", "#8d3a30", [2.3, 7.4], [1.9, 7.2], 4.7, 4.7, w=9.5, door="#e3e1da")
    town("245166448", "Dom, ul. Mostowa 11", "a plain cube of grey-brown plaster with one very wide window on each floor, flowers and climbers along the foot.",
         dict(wall="#a1988a", trim="#8d8578", plinth="#8d8578", roof="#4f4b48", frame="#f3f2ec", door="#6b5a4a", glass="#5d6a70"), plinth_m=.7, eave_m=7.3, storeys=[dict(sill_m=1.6, height_m=1.6, width_m=3.6, bays_t_m=[4.9]), dict(sill_m=4.7, height_m=1.5, width_m=3.6, bays_t_m=[4.9])], front=dict(doors=[]),
         facades=dict(right=dict(bays_m=[4, 9, 14], color="#a1988a"), left=dict(bays_m=[4, 9, 14], color="#a1988a")), blocks=[dict(rect_m=[.3 + .9 * k, 1.1 + .9 * k, -.6, 0], from_m=0, to_m=.6 + .2 * (k % 3), color=("#5d7d42", "#4f6a39", "#6f8f4c")[k % 3], top="#5d7d42") for k in range(10)])
    beige = "#ddd6c2"
    attic = lambda t: dict(t0_m=t - 2.0, t1_m=t + 2.0, eave_m=10.7, peak_m=11.5, kind="arched", projection_m=.7, plain=True, openings=[dict(width_m=1.25, height_m=1.5, sill_m=8.5, arched=True), dict(width_m=1.5, height_m=1.5, sill_m=5.4)])  # noqa: E731
    town("245475056", "Kamienica, ul. Mostowa 15 (róg)", "cream plaster with two projecting bays under curved tops, an arched window high in each, grooves on the ground floor, a shop at the corner.",
         dict(wall=beige, trim="#c4bca6", plinth="#9a8f80", roof="#4b4948", frame="#7a4a38", door="#5a463a", glass="#52616a", chimney=brick), eave_m=8.7, plinth_m=.45, string_courses_m=[4.1], cornice=dict(height_m=.35), storeys=[dict(sill_m=.9, height_m=2.1, width_m=2.0, bays_t_m=[4.2, 9.4])], front=dict(doors=[dict(t_m=6.8, width_m=1.3, height_m=2.6, steps=1), dict(t_m=1.2, width_m=1.1, height_m=2.5, steps=2)], gables=[attic(4.2), attic(9.4)]),
         facades=dict(left=dict(bays_m=[3, 7, 11, 15, 19], color=beige)),
         blocks=[*(dict(rect_m=[t - 2.0, t - 1.15, -.74, 0], from_m=.5 + .55 * k, to_m=.95 + .55 * k, color="#cfc7b2", top="#cfc7b2") for t in (4.2, 9.4) for k in range(6)), *(dict(rect_m=[t + 1.15, t + 2.0, -.74, 0], from_m=.5 + .55 * k, to_m=.95 + .55 * k, color="#cfc7b2", top="#cfc7b2") for t in (4.2, 9.4) for k in range(6)), *(b for t in (4.2, 9.4) for b in flat_opening(t, 2.0, .9, 3.0, "#52616a", "#7a4a38", .78))])
    peach, raw = "#c99c82", "#b9bab8"
    town("245475057", "Dom ze sklepami, ul. Mostowa 17", "peach plaster over an arcade of brown columns with arched shop windows, a tower bay of bare grey blocks under a steep dark roof, a timber-framed attic at the left and a gabled dormer at the right, wide stone steps.",
         dict(wall=peach, gable="#4b443f", trim="#7a5140", plinth="#7a5140", roof="#3f4449", frame="#f3f2ec", door="#4a3a32", glass="#52616a", stone="#a59a8d", rail="#3a2d27", chimney="#b98a6c"), eave_m=7.0, plinth_m=.7, string_courses_m=[3.9], roof=dict(dormers=[]),
         storeys=[dict(sill_m=1.0, height_m=2.4, width_m=1.9, arched=True, bays_t_m=[2.0, 4.8, 12.0, 14.2]), dict(sill_m=4.8, height_m=1.5, width_m=1.7, bays_t_m=[1.6, 4.8, 13.2])],
         front=dict(doors=[dict(t_m=8.6, width_m=1.6, height_m=2.8, steps=0)], balconies=[dict(t_m=4.2, width_m=3.2, level_m=4.5, depth_m=1.0)],
                    gables=[dict(t0_m=.2, t1_m=6.4, eave_m=9.6, peak_m=12.0, openings=[dict(width_m=1.3, height_m=1.5, sill_m=7.5, offset_m=o) for o in (-1.8, -.3, 1.6)]), dict(t0_m=11.4, t1_m=15.0, eave_m=9.6, peak_m=11.6, projection_m=-.0, openings=[dict(width_m=1.9, height_m=1.5, sill_m=7.6)])]),
         blocks=[dict(rect_m=[6.7, 10.7, -.9, .4], from_m=3.9, to_m=11.4, color=raw, top=raw, pattern="brick"), *(dict(rect_m=[6.55 + .3 * k, 10.85 - .3 * k, -1.1 + .02 * k, 4.0], from_m=11.4 + .34 * k, to_m=11.75 + .34 * k, color=raw if k < 7 else "#3f4449", top="#3f4449") for k in range(8)),
                 *(b for y in (4.8, 7.6) for t in (7.75, 9.65) for b in flat_opening(t, 1.35, y, y + 1.6, "#52616a", "#f3f2ec", .96)), *(dict(rect_m=[8.7 - w, 8.7 + w, -1.2, 0], from_m=10.0 + .22 * k, to_m=10.22 + .22 * k, color="#4a3a32", top="#4a3a32") for k, w in enumerate((.95, .85, .65, .35))),
                 *(dict(rect_m=[t, t + .4, -.9, -.5], from_m=.6, to_m=3.9, color="#7a5140", top="#7a5140") for t in (0, 3.3, 6.5, 10.5, 15.0)), dict(rect_m=[0, 15.4, -1.1, 0], from_m=-.4, to_m=.7, color="#8d7262", top="#a59a8d"), *stairs(6.3, 11.0, .7, 4, "#a59a8d", d=-1.1),
                 *(dict(rect_m=[2.8 + .4 * k, 3.1 + .4 * k, -1.15, -.95], from_m=5.2, to_m=5.6, color=c, top=c) for k, c in enumerate(("#b8324a", "#5d7d42", "#c9405a", "#b8324a", "#5d7d42", "#b8324a", "#c9405a")))])
    green = "#3f7a4c"
    block("245475204", "Pawilon z lodami, ul. Mostowa 19", "a single-storey pavilion in a green frame with two pale arched fields, a serving window under a striped awning, a glazed door, a wide flight of brown steps and a green and white terrace at the left.",
          colors=dict(wall="#d3d6d6", roof="#5a5856", trim=green, frame="#f3f2ec", glass="#5a6970", plinth="#7d5a4c", base="#d3d6d6", sheet="#4a4543"), bodies=[dict(rect_m=[0, 12.3, .2, 10.7], height_m=3.9)],
          blocks=[dict(rect_m=[-.2, 12.5, -.3, 10.9], from_m=3.85, to_m=4.1, color="#4a4543", top="#5a5856"), dict(rect_m=[0, 12.3, .05, .2], from_m=3.3, to_m=3.85, color=green, top=green), *(dict(rect_m=[t, t + .5, .05, .2], from_m=0, to_m=3.4, color=green, top=green) for t in (0, 5.9, 11.8)),
                  *(dict(rect_m=[.6 + .4 * k, .8 + .4 * k, -1.0, .2], from_m=2.55, to_m=2.62, color="#c9463c", top="#c9463c") for k in range(13)), dict(rect_m=[.5, 5.8, -1.0, .2], from_m=2.5, to_m=2.56, color="#f3f2ec", top="#f3f2ec"),
                  *stairs(2.6, 12.3, .8, 5, "#8d6a5a", deep=.38, pad=1.2), dict(rect_m=[-3.4, 2.6, -2.6, -.1], from_m=-.4, to_m=.8, color=green, top="#8d5b45"), *(dict(rect_m=[-3.4, 2.6, -2.62, -2.56], from_m=y, to_m=y + .22, color="#efeeea", top="#efeeea") for y in (1.0, 1.35, 1.7)), *(dict(rect_m=[t, t + .12, -2.6, -2.5], from_m=.8, to_m=1.95, color=green, top=green) for t in (-3.4, -1.4, .6, 2.45))],
          stacks=[win(3.2, 4.0, 1.75, 1.0), win(7.6, 1.6, 1.3, 1.6), door(9.4, 1.2, 2.3, .8, "#5a6970"), win(10.9, 1.0, 1.3, 1.6)])
    town("245475205", "Dom drewniany, ul. Mostowa 23", "a low old timber house of dark weathered boards behind maples, small windows in pale carved frames, a rusty sheet roof.",
         dict(wall="#6f4c36", side="#5d4130", gable="#5d4130", trim="#533a2a", surround="#cdb88a", plinth="#8d8578", roof="#8a6a58", frame="#e3d3a5", door="#5a3a28", glass="#4a5357", chimney="#9a6a54"), walls="timber", eave_m=3.1, plinth_m=.35,
         storeys=[dict(sill_m=1.0, height_m=1.3, width_m=.95, surround=True, bays_t_m=[1.6, 4.0, 8.6, 11.0])], front=dict(doors=[dict(t_m=6.3, width_m=1.1, height_m=2.2, steps=1)]))
    town("245475207", "Dom z restauracją, ul. Mostowa 25", "a beige front swung out on white columns under a broad curved top with a fan of four windows, a long balcony below it, shops behind the columns and a red outside stair at the right.",
         dict(wall="#d9c5a2", gable="#cfc6b2", trim="#b99a72", plinth="#9a8a76", roof="#a5523c", frame="#f5f4ef", door="#4a3d35", glass="#54636b", rail="#6d4234", stone="#a5a29b"), eave_m=8.0, plinth_m=.3, drop=("chimneys",),
         storeys=[dict(sill_m=.5, height_m=2.4, width_m=1.5, bays_t_m=[3.6, 8.0]), dict(sill_m=4.4, height_m=2.0, width_m=1.6, bays_t_m=[3.7, 7.0]), dict(sill_m=4.8, height_m=1.5, width_m=1.0, bays_t_m=[1.1])], front=dict(doors=[dict(t_m=5.8, width_m=1.4, height_m=2.6)]),
         blocks=[dict(rect_m=[2.4, 9.3, -1.3, 0], from_m=7.0, to_m=10.2, color="#cfc6b2", top="#cfc6b2"), *(dict(rect_m=[5.85 - w, 5.85 + w, -1.3, .4], from_m=10.2 + .25 * k, to_m=10.45 + .25 * k, color="#cfc6b2", top="#a5523c") for k, w in enumerate((3.4, 3.2, 2.85, 2.3, 1.4))),
                 *(b for o, t in ((-1.8, 9.2), (-.62, 9.75), (.62, 9.75), (1.8, 9.2)) for b in flat_opening(5.85 + o, 1.0, 7.7, t, "#54636b", "#f5f4ef", 1.36)), *(dict(rect_m=[5.85 - w, 5.85 + w, -1.36, 0], from_m=10.1 + .16 * k, to_m=10.26 + .16 * k, color="#c9906a", top="#c9906a") for k, w in enumerate((2.5, 2.1, 1.4))),
                 *(dict(rect_m=[t - .18, t + .18, -1.25, -.89], from_m=0, to_m=7.0, color="#f1f0ec", top="#f1f0ec", shape="column") for t in (2.8, 8.9)), *balcony(2.6, 9.2, 4.2, 1.1, slab="#b5a88f", color="#6d4234"), *(dict(rect_m=[9.35 + .0 * k, 10.5, 1.0 + .32 * k, 1.32 + .32 * k], from_m=-.3, to_m=.25 + .19 * k, color="#8d4536", top="#a5654f") for k in range(14)),
                 dict(rect_m=[0, 2.3, -.8, 0], from_m=3.6, to_m=3.8, color="#a5523c", top="#a5523c"), *rail(0, 2.3, -.75, 3.8, color="#6d4234")])
    white, timber = "#eeeeec", "#d9d6cc"
    posts = [.6 + 3.2 * k for k in range(6)]
    town("245475773", "Dom z restauracją, ul. Mostowa 27", "a long white house with a red tiled roof, two gabled attics, an arched bay at the left, French windows with iron rails, and along the whole front a white timber pergola with a fence and flowers.",
         dict(wall=white, trim="#d9d9d5", plinth="#8d8a85", roof="#b03a30", frame="#f7f7f5", door="#4a3d35", glass="#52616a", rail="#2a2b2d", chimney="#b03a30"), eave_m=8.2, plinth_m=.3, drop=("chimneys",),
         storeys=[dict(sill_m=.6, height_m=2.3, width_m=2.0, bays_t_m=[2.2, 5.4, 11.4, 15.2]), dict(sill_m=4.3, height_m=2.1, width_m=1.4, bays_t_m=[7.2, 10.2, 13.0, 16.4]), dict(sill_m=5.0, height_m=1.4, width_m=1.5, bays_t_m=[2.6])], roof=dict(dormers=[]),
         front=dict(doors=[dict(t_m=8.4, width_m=1.6, height_m=2.6)], balconies=[dict(t_m=t, width_m=1.9, level_m=4.2, depth_m=.35) for t in (7.2, 10.2, 13.0, 16.4)],
                    gables=[dict(t0_m=.3, t1_m=4.4, eave_m=9.4, peak_m=11.2, kind="arched", plain=False), *(dict(t0_m=t - 1.9, t1_m=t + 1.9, eave_m=10.0, peak_m=11.7, openings=[dict(width_m=1.3, height_m=1.3, sill_m=8.2)]) for t in (7.2, 12.8))]),
         blocks=[*(dict(rect_m=[t, t + .2, -3.4, -3.2], from_m=0, to_m=2.9, color=timber, top=timber) for t in posts), dict(rect_m=[.3, 19.0, -3.4, -3.2], from_m=2.9, to_m=3.1, color=timber, top=timber), *(dict(rect_m=[.5 + .6 * k, .6 + .6 * k, -3.7, 0], from_m=3.1, to_m=3.24, color=timber, top=timber) for k in range(31)),
                 *(dict(rect_m=[t + s * .25 * k + .05, t + s * .25 * k + .15, -3.35, -3.25], from_m=2.05 + .25 * k, to_m=2.35 + .25 * k, color=timber, top=timber) for t in posts for s in (1, -1) for k in (1, 2, 3)), *(dict(rect_m=[.6 + .17 * k, .7 + .17 * k, -3.32, -3.27], from_m=.1, to_m=1.0, color=timber, top=timber) for k in range(96)), dict(rect_m=[.6, 16.9, -3.36, -3.24], from_m=.95, to_m=1.05, color=timber, top=timber),
                 *(dict(rect_m=[t, t + .9, -3.6, -3.36], from_m=.95, to_m=1.3, color=c, top=c) for t, c in ((4.4, "#c9587a"), (5.4, "#5d7d42"), (8.6, "#c9587a"), (11.4, "#e9e6dd"), (12.4, "#5d7d42"), (15.0, "#c9587a")))])
    del gravel
    lemon = "#e6d79c"
    town("245166336", "Apteka, ul. Mostowa 1", "a narrow pale yellow house with a white upper floor, two wide windows over a shop front, and a dark tiled roof broken by a broad attic with three windows under a curved pediment.",
         dict(wall="#dddccf", gable=lemon, ground=lemon, trim="#c9bd8c", plinth="#7a3f3a", roof="#3c3f43", frame="#f5f4ef", door="#e3e6e6", glass="#55646c"), anchors={"front": [22.9807901, 53.8443301]}, eave_m=6.8, plinth_m=.5, ground_m=3.5, string_courses_m=[3.6], roof=dict(parts=[dict(kind="hip", ridge="perpendicular", ridge_m=10.3)]),
         storeys=[dict(sill_m=.8, height_m=2.0, width_m=2.6, bays_t_m=[2.2, 6.0]), dict(sill_m=4.5, height_m=1.5, width_m=2.8, bays_t_m=[2.2, 6.6])], front=dict(doors=[dict(t_m=8.0, width_m=1.1, height_m=2.5, steps=1)], gables=[dict(t0_m=1.5, t1_m=7.3, eave_m=9.4, peak_m=10.4, kind="arched", openings=[dict(width_m=1.2, height_m=1.5, sill_m=7.4, offset_m=o, arched=o == 0) for o in (-1.8, 0, 1.8)])]),
         blocks=[dict(rect_m=[1.4, 7.4, -.12, 0], from_m=6.75, to_m=6.95, color="#c9bd8c", top="#c9bd8c")])
    town("245166335", "Dom ze sklepami, ul. Mostowa 1A", "a long low cream house of shops under a dark red sheet roof: a glazed shop at the left, a small window, then doors and tall windows in dark red frames, two chimneys and a roof window.",
         dict(wall="#e5d8b0", gable="#e5d8b0", trim="#d0c08f", surround="#8d3434", plinth="#8d4a3c", roof="#7d2f33", frame="#8d3434", door="#dfe3e4", glass="#55646c", chimney="#6b4a40"), anchors={"front": [22.9809031, 53.8444151]}, eave_m=4.1, plinth_m=.4, roof=dict(parts=[dict(kind="gable", ridge="parallel", ridge_m=7.8, rect_m=[0, 16, 0, 11.2])], dormers=[]),
         annexes=[dict(rect_m=[-1, 3.4, 11.2, 16], height_m=4.0), dict(rect_m=[6, 9.6, 11.2, 14], height_m=4.0)], storeys=[dict(sill_m=1.2, height_m=1.5, width_m=1.2, bays_t_m=[6.8]), dict(sill_m=.8, height_m=2.0, width_m=.9, bays_t_m=[9.4, 12.2, 14.6])], front=dict(doors=[dict(t_m=4.2, width_m=1.2, height_m=2.4, steps=1), dict(t_m=10.8, width_m=1.1, height_m=2.4, steps=1)]),
         blocks=[*flat_opening(1.8, 2.8, .4, 2.9, "#55646c", "#3f7a52"), *canopy(5.9, 7.7, 3.0, .7, "#3a3d40")], chimneys=[dict(t_m=4.0, d_m=5.6, top_m=8.7), dict(t_m=10.5, d_m=5.6, top_m=8.7)])
    return out


def dates():
    return _dates(DATES)
