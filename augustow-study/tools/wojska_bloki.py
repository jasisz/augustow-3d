"""Blocks of flats behind ulica Wojska Polskiego that the map left to the generic recipe.

Wojska Polskiego 43: four storeys of slabs over a half-sunk basement, its west front read off Street View of July 2012 from the
car park between nos. 43 and 45 (balconies and windows), its colours off Street View of September 2024 from Wojska Polskiego
(insulated and painted grey, white balcony fronts, an orange end wall with the street name). The plan from the map, the
height from the GUGiK surface model."""
from market import dates as _dates

VIEW = {"name": "Google Street View, ulica Wojska Polskiego and the car park of nos. 43 and 45, July 2012 and September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
DATES = {"245272672": (1975, 1990, "block of prefabricated slabs")}


def dates():
    return _dates(DATES)


def entries(h):
    import today
    from market import mellow
    E, add, pane, leaf, stack, many, balcony, levels, place, face, disc, gable_mark, put = today._blocks(h, "ul. Wojska Polskiego, Augustów")

    # --- Wojska Polskiego 43. Frame: t along the west front from the north end, d eastwards. 31 x 10 m, 13.1 m to the flat roof.
    grey, orange, white = "#a9aaa8", "#e0782e", "#eceae4"
    H = levels(13.1, n=4, step=2.8, foot=1.35)
    look = dict(wall=grey, plinth="#77756f", rails=[white, "#dcdad4", white, "#e6e4de"], slab="#c9c6be", colors=["#b4b5b2", grey], deep=1.1, glazed=0)

    def ends(o):
        for side, line in (("left", 0), ("right", 31.0)):
            o.box(side, line, 0, 10.0, 0, .02, .5, 12.95, orange)
            o.text(side, line, 5.0, 10.3, .6, "WOJSKA POLSKIEGO", "#3a3634", out=.06)
            o.text(side, line, 5.0, 8.7, 1.1, "43", "#3a3634", out=.06)
        for t in range(2, 31, 3):
            o.box("front", 0, t - .3, t + .3, 0, .06, .3, .7, "#4a4c4e")                   # basement windows
    put(245272672, "Blok, ul. Wojska Polskiego 43", [22.9753517, 53.840153], [(0, 31.0, 0, 10.0, H)],
        [("front", 0, 0, 31.0, "W B B W P W", 0), ("back", 10.0, 0, 31.0, "W S W W S W", 0)], look, "31 x 10 m, 13.1 m to the flat roof.",
        "four storeys over a half-sunk basement in grey with white balcony fronts: towards Wojska Polskiego two wide double balconies, single windows and one balcony near the south end; "
        "both end walls orange with the street name and the number painted large. The east side with the entrances was not seen and is drawn with two stairwells.",
        "1975 to 1990 by its shape; insulated and painted after 2012.", ends)
    for e in E:
        e["sources"] = [s for s in e["sources"] if "Street View" not in s["name"]] + [VIEW]
        e["params"] = mellow(e["params"])
    return E
