"""Blocks of flats behind ulica Wojska Polskiego that the map left to the generic recipe.

Wojska Polskiego 43: four storeys of slabs over a half-sunk basement, its west front read off Street View of July 2012 from the
car park between nos. 43 and 45 (balconies and windows), its colours off Street View of September 2024 from Wojska Polskiego
(insulated and painted grey, white balcony fronts, an orange end wall with the street name). The plan from the map, the
height from the GUGiK surface model."""
from market import dates as _dates

VIEW = {"name": "Google Street View, ulica Wojska Polskiego, the car park of nos. 43 and 45 and the estate roads behind them, July 2012 and September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
DATES = {"245272672": (1975, 1990, "block of prefabricated slabs"), "245272746": (1975, 1990, "block of prefabricated slabs"),
         "245272697": (1975, 1990, "block of prefabricated slabs in an L"),
         "245272664": (1975, 1990, "block of prefabricated slabs"), "245272577": (1975, 1990, "block of prefabricated slabs")}


def dates():
    return _dates(DATES)


WIDE = {"W": 2.9, "w": 2.1, "T": 3.3, "L": 3.0, "l": 1.7, "B": 6.2, "P": 4.2, "p": 2.6, "S": 2.9, "s": 2.6, "E": 5.6, "D": 2.2, "_": 2.0, ".": 1.0, "|": 0.0}


def centres(side, a, b, spec, kind="S"):
    """Frame positions of the cells of one kind in a wall written for today._blocks, as its `face` lays them out."""
    cells = spec.split()
    scale, u, out = (b - a) / sum(WIDE[c[0]] for c in cells), 0.0, []
    for c in cells:
        mid = u + WIDE[c[0]] * scale / 2
        u += WIDE[c[0]] * scale
        if c[0] == kind:
            out.append(a + mid if side in ("front", "right") else b - mid)
    return out


def stairwells(o, side, line, a, b, spec, low, high, strip, edge, half=1.25):
    """The painted strip over each stairwell, with a narrow edge of another colour on its left as seen from outside."""
    left = -1 if side in ("front", "right") else 1
    for t in centres(side, a, b, spec):
        o.box(side, line, t - half, t + half, 0, .03, low, high, strip)
        e = t + left * half
        o.box(side, line, min(e, e + left * .35), max(e, e + left * .35), 0, .03, low, high, edge)


def porches(o, side, line, a, b, spec, color):
    """Two short walls of colour beside each entrance, under its canopy."""
    for t in centres(side, a, b, spec):
        for s in (-1.7, 1.35):
            o.box(side, line, t + s, t + s + .35, 0, 1.5, -.3, 2.75, color)


def vents(o, side, line, a, b, y):
    """A row of small dark vents under the roof edge."""
    for k in range(int((b - a - .6) / 1.45) + 1):
        t = a + .7 + 1.45 * k
        o.box(side, line, t - .07, t + .07, 0, .02, y, y + .14, "#2a2b2d")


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

    # --- Wojska Polskiego 41, east of no. 43. Frame: t along the west front from the north end, d eastwards. 29.4 x 11.1 m, 13.5 m to
    # the flat roof; the southern 4.8 m stand about 0.7 m out on both long sides. Seen in September 2024 from the estate road to the west.
    WEST41 = "W W S W W W W S W"
    dark, light, red, white = "#5d5f62", "#c9c9c6", "#e2552f", "#ecebe6"
    H = levels(13.5, n=4, step=2.8, foot=1.5)
    look = dict(wall=dark, plinth="#3e3f41", rails=["#2f3133"], slab="#b9b6ae", deep=1.1, glazed=0, canopy="#3a3c3e", post="#3a3c3e", door="#55575a")

    def marks(o):
        stairwells(o, "front", .85, 0, 24.4, WEST41, H["foot"] + 2.6, H["foot"] + 2.8 * 3 + 1.2, light, red)
        porches(o, "front", .85, 0, 24.4, WEST41, red)
        vents(o, "front", .85, 0, 24.4, 12.75)
        o.box("front", 0, 24.4, 29.2, 0, .02, .5, 13.45, red)                             # the red south bay with the name
        o.text("front", 0, 26.8, 11.0, .62, "WOJSKA", "#2e2a28", out=.06)
        o.text("front", 0, 26.8, 10.2, .62, "POLSKIEGO", "#2e2a28", out=.06)
        o.text("front", 0, 26.8, 8.7, 1.2, "41", "#2e2a28", out=.06)
        o.box("right", 29.2, 0, 11.1, 0, .02, .5, 13.45, white)                           # the south end, white
        o.text("left", 0, 5.6, 11.0, .62, "WOJSKA POLSKIEGO", "#4f5154", out=.04)          # the north end, dark grey on dark grey
        o.text("left", 0, 5.6, 9.6, 1.1, "41", "#4f5154", out=.04)
    put(245272746, "Blok, ul. Wojska Polskiego 41", [22.9766457, 53.8400198], [(0, 24.4, .85, 10.55, H), (24.4, 29.2, 0, 11.1, H)],
        [("front", .85, 0, 24.4, WEST41, 0), ("front", 0, 24.4, 29.2, "_", 1), ("right", 29.2, 0, 11.1, "_ w w P", 1),
         ("left", 0, .85, 10.55, "_", 0), ("back", 10.55, 0, 24.4, "W P W W P W W P", 0)], look, "29.2 x 11.1 m, 13.5 m to the flat roof.",
        "four storeys over a half-sunk basement, insulated and painted dark grey with white window frames: towards the estate road two entrances "
        "with red side walls under flat dark canopies, each under a light grey stairwell strip edged in red, the windows of two leaves between them; "
        "a row of small vents under the roof edge; the southern bay stands out and is red with the street name and the number painted large; the "
        "south end white with two columns of narrow windows and balconies with dark rails at its east corner; the north end dark grey with the name "
        "painted in a darker grey. The east side was not seen and is drawn with balconies between the windows.",
        "1975 to 1990 by its shape; insulated and painted by 2024.", marks)

    # --- Wojska Polskiego 45, an L of five storeys south of no. 41. Frame: t from the north southwards along the west arm, d eastwards
    # along the long arm. The west arm (t 11.5-43.5) faces the estate road, its southern bay a little wider; at its north end a
    # piece set 4.6 m back (t 0-11.5, from d 5) turns the corner into the long arm (d 10-55.5) whose north face looks towards no. 41.
    # Seen in September 2024 from the estate road on the west and north; the yard sides were not seen.
    light, mid, red, white = "#d3d3d0", "#7e8083", "#a52a3a", "#ecebe6"
    H = levels(15.6, n=5, step=2.8, foot=1.25)
    look = dict(wall=light, plinth="#4a4b4d", rails=["#e6e5e1", "#d9d8d4"], slab="#b9b6ae", deep=1.1, glazed=3, canopy="#3a3c3e", post="#3a3c3e", door="#55575a")
    dark = dict(wall=mid)
    WEST, NORTH, NORTH_E = "W W W S W W W S W", "W W S W W W W S W", "W S W W"
    low, high = H["foot"] + 2.6, H["foot"] + 2.8 * 4 + 1.2

    def marks(o):
        stairwells(o, "front", .4, 11.5, 38.3, WEST, low, high, light, red)
        porches(o, "front", .4, 11.5, 38.3, WEST, red)
        stairwells(o, "left", .6, 10.0, 39.6, NORTH, low, high, "#6f7073", red)
        porches(o, "left", .6, 10.0, 39.6, NORTH, red)
        stairwells(o, "left", 1.7, 39.6, 51.0, NORTH_E, low, high, "#6f7073", red)
        porches(o, "left", 1.7, 39.6, 51.0, NORTH_E, red)
        for side, line, a, b in (("front", .4, 11.5, 38.3), ("front", 5.0, .25, 11.5), ("left", .6, 10.0, 39.6), ("left", 1.7, 39.6, 55.5)):
            vents(o, side, line, a, b, 14.85)
        o.box("left", .25, 5.0, 10.0, 0, .02, .5, 15.55, red)                             # the red corner bay with the name, grey on red
        o.text("left", .25, 7.5, 13.2, .6, "WOJSKA", "#7a6a6c", out=.04)
        o.text("left", .25, 7.5, 12.4, .6, "POLSKIEGO", "#7a6a6c", out=.04)
        o.text("left", .25, 7.5, 10.9, 1.2, "45", "#7a6a6c", out=.04)
        o.box("left", 1.7, 51.0, 55.5, 0, .02, .5, 15.55, red)                            # the red bay at the east end
        o.box("front", .05, 38.3, 43.5, 0, .02, .5, 15.55, red)                          # the red bay at the south end
        o.box("right", 43.5, .05, 11.15, 0, .02, .5, 15.55, white)                      # the south end, white
    put(245272697, "Blok, ul. Wojska Polskiego 45", [22.9761275, 53.8395162],
        [(11.5, 38.3, .4, 10.0, H), (38.3, 43.5, .05, 11.15, H), (.25, 11.5, 5.0, 10.0, H), (.6, 10.1, 10.0, 39.6, H), (1.7, 11.6, 39.6, 55.5, H)],
        [("front", .4, 11.5, 38.3, WEST, 0, dark), ("front", .05, 38.3, 43.5, "_", 1), ("right", 43.5, .05, 11.15, "_ w w P", 1),
         ("front", 5.0, .25, 11.5, "W W P", 2), ("left", .25, 5.0, 10.0, "_", 2), ("left", 11.5, .4, 5.0, "_", 0, dark),
         ("left", .6, 10.0, 39.6, NORTH, 3), ("left", 1.7, 39.6, 51.0, NORTH_E, 4), ("left", 1.7, 51.0, 55.5, "_", 4),
         ("back", 10.0, 11.5, 38.3, "W P W W P W W P W", 0, dark), ("right", 10.1, 10.0, 39.6, "W P W W P W W P W", 3),
         ("right", 11.6, 39.6, 55.5, "W P W W P", 4), ("back", 55.5, 1.7, 11.6, "_ w w _", 4)], look,
        "An L of 43.6 x 55.7 m, the arms about 10 m deep, 15.6 m to the flat roofs.",
        "five storeys over a low basement, insulated: the west arm mid grey with light grey stairwell strips edged in red over two entrances with "
        "red side walls under flat dark canopies, its southern bay red and its south end white with two columns of narrow windows and balconies "
        "at the east corner; the corner piece light grey with two columns of windows and a stack of balconies; the long arm light grey with dark grey "
        "stairwell strips edged in red over its entrances, a red bay at each end of its north face, the western one with the street name and number "
        "in grey; a row of small vents under the roof edges. The yard sides and the east end were not seen and are drawn with balconies between the windows.",
        "1975 to 1990 by its shape; insulated and painted by 2024.", marks)

    # --- Wojska Polskiego 49a. Frame: t along the north front from the east end, d southwards. 43.5 x 9.8 m, 15.8 m to the flat roof.
    # Seen in September 2024 from the car park before it; the south side and the ends were not seen.
    light, orange = "#c8c9c7", "#e8742a"
    H = levels(15.8, n=5, step=2.8, foot=1.3)
    look = dict(wall=light, plinth="#4a4b4d", rails=["#e6e5e1"], slab="#b9b6ae", deep=1.1, glazed=3, canopy="#3a3c3e", post="#3a3c3e", door="#55575a")
    NORTH49 = "W S W W W W S W W W W W S W W"

    def marks49a(o):
        stairwells(o, "front", 0, 0, 43.5, NORTH49, .3, 15.0, light, orange, half=.95)   # only a narrow orange stripe beside each stairwell
        porches(o, "front", 0, 0, 43.5, NORTH49, orange)
        vents(o, "front", 0, 0, 43.5, 15.05)
    put(245272664, "Blok, ul. Wojska Polskiego 49a", [22.9757300, 53.8391386], [(0, 43.5, 0, 9.8, H)],
        [("front", 0, 0, 43.5, NORTH49, 0), ("back", 9.8, 0, 43.5, "W P W W P W W P W W P W", 0), ("left", 0, 0, 9.8, "_ w w _", 0), ("right", 43.5, 0, 9.8, "_ w w _", 0)],
        look, "43.5 x 9.8 m, 15.8 m to the flat roof.",
        "five storeys over a low basement, insulated and painted light grey with white window frames: towards the car park three entrances with orange "
        "side walls under flat dark canopies, a narrow orange stripe beside each stairwell from the ground to the top floor, a row of small vents under "
        "the roof edge. The south side and the ends were not seen and are drawn with balconies and two columns of narrow windows.",
        "1975 to 1990 by its shape; insulated and painted by 2024.", marks49a)

    # --- Wojska Polskiego 49b, east of no. 49a. Frame: t along the west front from the north end, d eastwards. 32.0 x 11.2 m, 15.6 m to the
    # flat roof; the southern 5.2 m stand about 0.6 m out on both long sides. Seen in September 2024 from the car park of no. 49a, at 50 m.
    dark, light, orange, white = "#5e6063", "#c9c9c6", "#e8742a", "#ecebe6"
    H = levels(15.6, n=5, step=2.8, foot=1.25)
    look = dict(wall=dark, plinth="#3e3f41", rails=["#2f3133"], slab="#b9b6ae", deep=1.1, glazed=0, canopy="#3a3c3e", post="#3a3c3e", door="#55575a")
    WEST49 = "W W W S W W W W S W"

    def marks49b(o):
        stairwells(o, "front", .6, 0, 26.8, WEST49, H["foot"] + 2.6, H["foot"] + 2.8 * 4 + 1.2, light, orange)
        porches(o, "front", .6, 0, 26.8, WEST49, orange)
        vents(o, "front", .6, 0, 26.8, 14.85)
        o.box("front", 0, 26.8, 32.0, 0, .02, .5, 15.55, orange)                         # the orange south bay
        o.box("right", 32.0, 0, 11.2, 0, .02, .5, 15.55, white)
    put(245272577, "Blok, ul. Wojska Polskiego 49b", [22.9761368, 53.8391030], [(0, 26.8, .6, 10.63, H), (26.8, 32.0, 0, 11.17, H)],
        [("front", .6, 0, 26.8, WEST49, 0), ("front", 0, 26.8, 32.0, "_", 1), ("right", 32.0, 0, 11.17, "_ w w P", 1),
         ("left", 0, .6, 10.63, "_", 0), ("back", 10.63, 0, 26.8, "W P W W P W W P W", 0)], look, "32.0 x 11.2 m, 15.6 m to the flat roof.",
        "five storeys over a low basement, insulated and painted dark grey with white window frames: towards the west two entrances with orange side "
        "walls under flat dark canopies, each under a light grey stairwell strip edged in orange, a row of small vents under the roof edge, the "
        "southern bay orange. Seen only from 50 m; the south end, the north end and the east side were not seen and are drawn as at no. 41.",
        "1975 to 1990 by its shape; insulated and painted by 2024.", marks49b)
    for e in E:
        e["sources"] = [s for s in e["sources"] if "Street View" not in s["name"]] + [VIEW]
        e["params"] = mellow(e["params"])
    return E
