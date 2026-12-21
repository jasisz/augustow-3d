"""Buildings off Wojska Polskiego that took their look from the generic recipe, read off Street View (round six), street by street.
The plans from the map, the eaves and ridges from the GUGiK surface model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import stairs, writers

RAJGRODZKA = {"name": "Google Street View, ulica Rajgrodzka, August 2024 (looked at in a browser; visual reference only, not copied)",
              "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
DATES = {"440049519": (1975, 1995, "house of three storeys with stacked balconies, later clad in siding")}


def dates():
    return _dates(DATES)


def slab(a, b, d0, d1, y0, y1, color, **more):
    return dict(rect_m=[round(a, 3), round(b, 3), round(d0, 3), round(d1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **more)


def entries(h):
    out = []
    town, _ = writers(out, DATES, RAJGRODZKA, "Street front read off Street View")

    # --- Rajgrodzka 85B (August 2024, across a lawn): a tall house of three storeys clad in taupe horizontal siding under a low hipped roof of
    # grey sheet; two stacked loggias across the left two thirds behind white railings of turned balusters on white posts; white windows,
    # two small ones under the eaves; on the right a porch with its own balustraded balcony on top, reached by an outside stair.
    # Frame: t along the north-north-eastern front from the west-north-west.
    taupe, white = "#8f8676", "#f1efe8"
    blocks = []
    for level in (2.6, 5.5):
        blocks += [slab(.6, 9.4, -1.4, 0, level - .2, level, "#6a645a")]
        blocks += [slab(.6, 9.4, -1.4, -1.25, level + .9, level + 1.0, white), slab(.6, 9.4, -1.4, -1.28, level, level + .1, white)]
        blocks += [slab(t - .04, t + .04, -1.36, -1.3, level + .1, level + .9, white, shape="column") for t in [.7 + .19 * k for k in range(46)]]
    blocks += [slab(t - .1, t + .1, -1.4, -1.2, 0, 5.5, white) for t in (.7, 5.0, 9.3)]
    blocks += [slab(9.7, 12.2, -1.6, 0, 5.3, 5.5, "#6a645a"), slab(9.7, 12.2, -1.6, -1.48, 6.4, 6.5, white)]
    blocks += [slab(t - .04, t + .04, -1.56, -1.5, 5.5, 6.4, white, shape="column") for t in [9.8 + .19 * k for k in range(13)]]
    blocks += [slab(t - .06, t + .06, -1.5, -1.4, 0, 5.3, "#3a3a3a") for t in (11.8, 12.0)]
    blocks += stairs(10.4, 11.4, 1.6, 6, "#7a7a76", d=-1.6)
    town("440049519", "Dom w sidingu z balkonami na tralkach, ul. Rajgrodzka 85B",
         "a tall house of three storeys clad in taupe horizontal siding under a low hipped roof of grey sheet; two stacked loggias across the left two "
         "thirds of the front behind white railings of turned balusters on white posts; white windows, two small ones under the eaves; at the right a "
         "porch with its own balustraded balcony on top, reached by an outside stair. Seen: the front across a lawn, August 2024; the sides and the back "
         "are guesses.",
         dict(wall=taupe, side=taupe, gable=taupe, trim=taupe, plinth="#6a645a", roof="#8a8c8a", frame=white, door="#5a4a40", glass="#5a6a7a"),
         eave_m=8.6, plinth_m=.4, walls="timber", anchors=dict(front=[22.9599058, 53.8487903]),
         storeys=[dict(sill_m=.8, height_m=1.2, width_m=2.2, bays_t_m=[7.5]), dict(sill_m=3.3, height_m=1.5, width_m=3.6, bays_t_m=[3.0]),
                  dict(sill_m=3.3, height_m=1.5, width_m=2.2, bays_t_m=[7.5]), dict(sill_m=6.1, height_m=1.5, width_m=3.6, bays_t_m=[3.2]),
                  dict(sill_m=6.1, height_m=1.5, width_m=2.2, bays_t_m=[7.5]), dict(sill_m=7.75, height_m=.55, width_m=1.3, bays_t_m=[2.7, 7.5])],
         front=dict(doors=[dict(t_m=10.6, width_m=1.0, height_m=2.2, steps=0)], balconies=[]),
         roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.6, color="#8a8c8a")]),
         chimneys=[dict(t_m=5.5, d_m=5.0, top_m=10.4)], blocks=blocks)
    return out
