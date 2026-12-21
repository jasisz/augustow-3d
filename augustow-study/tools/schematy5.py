"""Buildings that took their look from the generic recipe, read off Street View (round five): the low house behind
Wojska Polskiego 40A seen down the lane beside 38B. The plans from the map, the eaves and ridges from the GUGiK surface
model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import rail, writers

VIEW = {"name": "Google Street View, ulica Wojska Polskiego, September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
DATES = {"439564762": (1955, 1975, "low plastered house under a tiled gable roof"),
         "439564768": (1965, 1985, "office building of three storeys on a fieldstone base, re-rendered")}
VIEW26 = {"name": "Google Street View, ulica Wojska Polskiego by the roundabout, May 2026 (looked at in a browser; visual reference only, not copied)",
          "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2026-05", "status": "Observed"}
W = "#f1efe8"


def dates():
    return _dates(DATES)


def entries(h):
    out = []
    town, _ = writers(out, DATES, VIEW, "Street front read off Street View")

    # --- The low house behind Wojska Polskiego 40A, seen only down the lane between 40A and 38B (September 2024): one storey and
    # an attic in pale grey-white plaster under a brown tiled gable roof whose ridge runs parallel to Wojska Polskiego; its north
    # gable faces the lane with a tall narrow window near the front corner and a smaller window beside it. The front to the east
    # is hidden by 40A. Frame: t along the eastern front from the south, d westwards.
    wall, roof = "#dcdad3", "#6e5248"
    wide, deep, eave = 15.3, 13.4, 3.4
    town("439564762", "Niski dom w podwórzu za Wojska Polskiego 40A",
         "a low house of one storey and an attic in pale grey-white plaster under a brown tiled gable roof, its ridge parallel to Wojska Polskiego; "
         "the north gable to the lane between 40A and 38B with a tall narrow window near the front corner and a smaller window beside it. Seen: the "
         "north gable and the eastern roof slope only, from Wojska Polskiego down the lane; the front behind 40A, the south gable and the back are guesses.",
         dict(wall=wall, side=wall, gable=wall, trim=wall, plinth="#8f8b84", roof=roof, frame=W, door="#5a4034", glass="#55626a", chimney="#8a5a4a"),
         eave_m=eave, plinth_m=.4, anchors=dict(front=[22.9749258, 53.8397678]),
         storeys=[dict(sill_m=1.0, height_m=1.4, width_m=1.2, bays_t_m=[2.0, 5.0, 10.5, 13.4])],
         front=dict(doors=[dict(t_m=7.8, width_m=1.0, height_m=2.15, steps=2)], balconies=[]),
         roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.7, color=roof)]),
         facades=dict(right=dict(plain=True, openings=[dict(at_m=1.6, width_m=.6, sill_m=.6, height_m=1.9, frame=W), dict(at_m=3.6, width_m=1.0, sill_m=1.0, height_m=1.3, frame=W),
                                                       dict(at_m=6.7, width_m=.8, sill_m=4.0, height_m=1.0, frame=W)])),
         chimneys=[dict(t_m=6.0, d_m=6.7, top_m=7.5)])

    # --- Wojska Polskiego 54 by the roundabout (May 2026): an office block of three storeys over a cellar faced in fieldstone, rendered
    # light grey with a great dark grey trapezoid widening downwards over the middle, crossed by white diagonal lines, ochre-orange bands at
    # the floors on the light parts and ochre strips up both ends; twelve white windows a floor; at the left a staircase bay in mid grey with
    # horizontal grooves and two tall landing windows, the entrance under a flat canopy at the head of red-brown steps with steel rails; a
    # flat roof behind a thin parapet. Frame: t along Wojska Polskiego from the left (south), d into the plot.
    town54, _ = writers(out, DATES, VIEW26, "Street front read off Street View")
    light, dark, mid, ochre, stone = "#d6d8d8", "#8d9195", "#a3a6a8", "#d99a4a", "#7d756c"
    wide, eave = 24.8, 11.8

    def slab(a, b, d0, d1, y0, y1, color, **more):
        return dict(rect_m=[round(a, 3), round(b, 3), d0, d1], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **more)

    def pane(t, w, a, b):
        return [slab(t - w / 2 - .05, t + w / 2 + .05, -.08, 0, a - .05, b + .05, W), slab(t - w / 2, t + w / 2, -.1, 0, a, b, "#5d7488"),
                slab(t - .025, t + .025, -.12, 0, a, b, W)]

    axes = [7.0, 8.4, 9.9, 11.3, 12.8, 14.3, 15.8, 17.4, 19.0, 20.5, 22.0, 23.6]
    blocks = [slab(6.3, wide, -.06, 0, -.1, 1.9, stone, pattern="brick")]                          # the fieldstone cellar
    for k in range(8):                                                                          # the dark trapezoid, in slices
        y0, y1 = 1.9 + 1.2 * k, 1.9 + 1.2 * (k + 1)
        half = 5.9 - 2.4 * (k + .5) / 8
        blocks.append(slab(12.6 - half, 12.6 + half, -.03, 0, y0, min(y1, eave - .3), dark))
    for a, b in ((6.3, 9.8), (15.7, wide - .4)):                                                 # ochre floor bands on the light parts
        blocks += [slab(a, b, -.05, 0, y, y + .32, ochre) for y in (4.95, 7.95)]
    blocks += [slab(6.0, 6.35, -.05, 0, .1, eave - .3, ochre), slab(wide - .4, wide, -.05, 0, .1, eave - .3, ochre)]
    blocks += [slab(0, 6.0, -.04, 0, .1, eave - .3, mid)] + [slab(0, 6.0, -.06, -.04, y, y + .04, "#7c8084") for y in [1.0 + .78 * k for k in range(14)]]
    for t in axes:
        blocks += [x for a in (2.7, 5.65, 8.6) for x in pane(t, .9, a, a + 1.6)] + pane(t, .8, .95, 1.5)
    blocks += pane(5.2, 1.5, 4.9, 7.1) + pane(5.2, 1.5, 7.9, 10.1) + pane(1.7, 2.2, 1.5, 2.2)
    blocks += [slab(2.2, 5.6, -1.9, 0, 3.85, 4.0, "#5a5d60"), slab(2.3, 2.38, -1.85, -1.77, 1.4, 3.85, "#b5b8ba"), slab(5.42, 5.5, -1.85, -1.77, 1.4, 3.85, "#b5b8ba")]
    blocks += [slab(2.3, 5.5, -3.2 + .25 * k, 0, -.1, .2 + .18 * k, "#8a4a3c") for k in range(8)]   # red-brown steps up to the door
    blocks += rail(2.25, 2.3, -3.2, .2, 1.0, "#c9cccd", .3) + rail(5.5, 5.55, -3.2, .2, 1.0, "#c9cccd", .3)
    blocks += [slab(3.3, 4.6, -.06, 0, 1.6, 3.7, "#6f7478")]
    town54("439564768", "Biurowiec, ul. Wojska Polskiego 54",
           "an office block of three storeys over a cellar faced in fieldstone: light grey render with a great dark grey trapezoid widening downwards over the "
           "middle and white diagonal lines across it, ochre-orange bands at the floors and ochre strips up both ends, twelve white windows a floor; a mid-grey "
           "staircase bay at the left with horizontal grooves and two tall landing windows, the entrance under a flat canopy at the head of red-brown steps "
           "with steel rails; a flat roof. Seen from Wojska Polskiego; the sides and the back are guesses.",
           dict(wall=light, side=light, gable=light, trim="#c9cbcb", plinth=stone, roof="#6a6c6e", frame=W, door="#6f7478", glass="#5d7488"),
           eave_m=eave, plinth_m=.1, anchors=dict(front=[22.9717478, 53.8369979]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=0, parts=[dict(kind="flat", ridge="parallel", ridge_m=eave, eave_m=eave)]),
           facades=dict(back=dict(plain=True, openings=[dict(at_m=m, width_m=1.2, sill_m=s, height_m=1.6, frame=W) for m in axes[::2] for s in (2.7, 5.65, 8.6)])),
           blocks=blocks)
    return out
