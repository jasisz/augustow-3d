"""Office houses in the middle of the town that the map shows as plain blocks.

3 Maja 56: an office house of about 2005 between the timber house at no. 58 and the yard of no. 54. Read off Street View
of September 2024 from ulica 3 Maja; the plan from the map, the heights from the GUGiK surface model."""
from market import dates as _dates, mellow

VIEW = {"name": "Google Street View, ulica 3 Maja, September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
DATES = {"1389162666": (2000, 2010, "office house with sheet-metal roofs, a glazed gable and a stair bay of glass")}
WHITE, GLASS = "#f2f1ec", "#46525a"


def dates():
    return _dates(DATES)


def entries(h):
    import today
    from baraki_most import tools
    k = tools(h, "3 Maja")
    pane, leaf, flight = k.pane, k.leaf, k.flight

    # --- 3 Maja 56. Street frame: t from the south-east end (left, seen from the street) to the north-west, d into the plot from the
    # front of the forward middle part.
    # The middle 9.8 m stand 1.4 m forward of the ends: a beige gable to the street and a grey stair bay beside it.
    o = today._School(h)
    beige, grey, dark, sheet = "#e2d2ad", "#9d9a97", "#6d6a68", "#6b6e70"
    eave, top = 9.3, 13.3
    o.body(0, 13.3, 1.4, 14.2, eave, color=grey, plinth_m=.45)                                      # the main house, its ridge along the street
    o.roof("gable", "parallel", (0, 13.3, 1.4, 14.2), eave, top, .3, color=sheet, gable=grey)
    o.body(3.5, 9.7, 0, 1.6, eave, color=beige, plinth_m=.45)                                   # the beige gable to the street
    o.roof("gable", "perpendicular", (3.5, 9.7, 0, 7.4), eave, 12.6, .3, color=sheet, gable=beige)
    o.shape("front", 0, [(5.0, 3.3), (8.2, 3.3), (8.2, 9.6), (6.6, 11.3), (5.0, 9.6)], "#b7aa92", out=.03, rows=40)  # a grey house shape painted in its middle
    o.body(9.7, 13.3, 0, 1.6, eave - .3, color=dark, plinth_m=.45)                              # the stair bay
    o.block(9.55, 13.45, -0.2, 1.6, eave - .3, eave - .1, sheet)
    o.body(13.3, 16.4, 1.4, 8.9, eave, color=dark, plinth_m=.45)                                    # the north-western part
    o.roof("hip", "parallel", (13.3, 16.4, 1.4, 8.9), eave, 11.0, .3, color=sheet)
    o.field("front", 0, 16.4, .45, 3.3, "#8d8a87")                                                # grooved grey ground storey
    for y in (1.0, 1.6, 2.2, 2.8):
        o.box("front", 0, 3.5, 9.7, 0, .03, y, y + .05, "#7a7774")
        o.box("front", 1.4, 0, 3.3, 0, .03, y, y + .05, "#7a7774")
    # windows and doors
    for t in (4.6, 6.6, 8.6):
        pane(o, "front", 0, t - .55, t + .55, 4.0, 5.4, WHITE, panes=2)
        pane(o, "front", 0, t - .55, t + .55, 6.8, 8.2, WHITE, panes=2)
    for t, door in ((4.3, True), (6.0, False), (7.6, False), (9.0, True)):
        pane(o, "front", 0, t - .5, t + .5, .95, 2.9 if door else 2.4, WHITE, panes=1 if door else 2)
    for t in (4.3, 6.8, 8.9):
        o.box("front", 0, t - .8, t + .8, 0, .6, 3.0, 3.1, "#8f8466")                          # small canopies over the shop doors
    pane(o, "front", 0, 10.6, 11.6, 4.0, 5.3, WHITE, panes=2)
    pane(o, "front", 0, 10.6, 11.6, 6.6, 7.9, WHITE, panes=1)
    pane(o, "front", 0, 12.1, 13.0, 3.6, 8.6, "#3b4449", panes=2)                              # tall stair glazing
    leaf(o, "front", 0, 11.1, 1.0, .45, 2.75, "#e8e8e2")
    o.box("front", 0, 9.7, 13.3, 0, 1.4, 3.0, 3.15, "#4e4b49")                                 # flat canopy over the entrance
    for t in (.9, 2.4):
        pane(o, "front", 1.4, t - .5, t + .5, 4.0, 5.3, WHITE, panes=2)
        pane(o, "front", 1.4, t - .5, t + .5, 6.7, 8.0, WHITE, panes=2)
    pane(o, "front", 1.4, .9, 1.6, .95, 2.75, WHITE, panes=1)
    for y0, y1 in ((.9, 3.0), (3.7, 8.6)):                                                         # tall dark glazing of the recessed north-western part
        pane(o, "front", 1.4, 14.0, 15.7, y0, y1, "#5a5a5a", panes=2)
    for t in (1.6, 4.2, 6.8, 9.4, 12.0):                                                       # the yard side and the ends: plain rows of windows
        for y in (1.0, 3.9, 6.8):
            pane(o, "back", 14.2, t - .6, t + .6, y, y + 1.35, WHITE, panes=2)
    for d in (4.0, 7.2, 10.4, 13.0):
        for y in (1.0, 3.9, 6.8):
            pane(o, "left", 0, d - .55, d + .55, y, y + 1.35, WHITE, panes=2)
    leaf(o, "back", 14.2, 8.1, 1.1, .45, 2.75, "#5a5a5a")
    flight(o, "front", 0, 3.5, 9.6, .45, 1.2, "#8a8680", 3)                                    # steps along the shops
    o.box("front", 0, 9.7, 13.3, 1.0, 1.05, .45, 1.4, "#3c3d3f")                               # the ramp's rail
    k.add(o, 1389162666, "Biurowiec, ul. 3 Maja 56", [22.988999, 53.840517], [list(b["rect_m"]) for b in o.bodies],
          dict(wall=grey, roof=sheet, plinth="#7a7774"),
          f"16.4 x 12.8 m, {eave:.1f} m to the eaves and {top:.1f} m to the ridge.",
          "an office house of three storeys under grey sheet roofs: a beige gable to the street with a grey house shape painted in its middle and shops behind steps, "
          "a dark stair bay of glass with a flat canopy over the entrance and a ramp, and on the north-western end a dark recessed part with tall windows, against the office house at no. 54A. "
          "The yard side and the south-eastern end get plain rows of windows.",
          "about 2000 to 2010 by its looks.", base=0.0)
    for e in k.E:
        e["sources"] = [s for s in e["sources"] if "GUGiK" in s["name"]][:1] + [VIEW]
        e["params"] = mellow(e["params"])
    return k.E
