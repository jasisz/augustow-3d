"""Houses on ulica Wojska Polskiego that Street View does not show and that are read off other photographs.

Wojska Polskiego 18, a listed house of one storey and an attic in bare brick: blurred in Street View (September 2017, the only
year), drawn from the owner's photograph of June 2023 taken straight on from across the street in evening light. The plan from
the map, the eave and the ridge from the GUGiK surface model; the sides and the back were not seen and are plain guesses."""
from market import dates as _dates
from market import writers
from cegla import banded_brick

PHOTO = {"name": "Owner's photograph of the front from across ulica Wojska Polskiego, June 2023 (visual reference only, not copied)",
         "url": "https://www.openstreetmap.org/way/245868092", "license": "private photograph; consulted as reference", "date": "2023-06", "status": "Observed"}
DATES = {"245868092": (1895, 1914, "brick house with segmental arches and a corbelled cornice")}


def dates():
    return _dates(DATES)


def entries(h):
    out = []
    town, _ = writers(out, DATES, PHOTO, "Street front read off a photograph")

    def slab(a, b, d0, d1, y0, y1, color, pattern=None):
        return dict(rect_m=[round(a, 3), round(b, 3), d0, d1], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **({"pattern": pattern} if pattern else {}))

    def window(at, w, a, b, frame, panes=2, transom=0.0):
        l, r = at - w / 2, at + w / 2
        parts = [slab(l - .06, r + .06, -.06, 0, a - .06, b + .06, frame), slab(l, r, -.08, 0, a, b, "#3f4a50")]
        for k in range(1, panes):
            u = l + w * k / panes
            parts.append(slab(u - .035, u + .035, -.1, 0, a, b - transom, frame))
        if transom:
            parts.append(slab(l, r, -.1, 0, b - transom - .035, b - transom + .035, frame))
        return parts

    # --- Wojska Polskiego 18. Frame: t from the north end (left, seen from the street) southwards, d eastwards into the plot.
    # Dark red-brown brick of mixed shades in irregular bands of cream brick, a darker plinth course, segmental arches of yellow
    # brick over every opening and a corbelled cornice under the eave. Three windows and a panelled double door between a
    # blank stretch at the north end and one window at the south end; over the middle a brick wall dormer with a gable to the
    # street, three small white windows and a black steel balcony across two of them. The roof is rusty brown sheet to the
    # north of the dormer and dark grey sheet to the south of it. (A painted patch and utility cabinets at the north end are left out.)
    brick, cream, dark, rust, grey, frame = "#8f553e", "#d5bf8c", "#5a3b30", "#7a4636", "#4a4b4d", "#5e3a2a"
    eave, ridge, deep, wide = 4.1, 8.1, 12.5, 13.3
    ground = [(4.3, 1.1, 2.4), (6.3, 1.1, 2.4), (8.2, 1.1, 2.4), (10.1, 1.25, 2.3), (11.9, 1.0, 2.4)]
    attic = [(5.7, .95, 4.1, 5.45, 2), (7.5, .55, 4.05, 5.4, 1), (8.7, .9, 4.1, 5.4, 2)]
    blocks = banded_brick("front", 0, 0, wide, eave + .1, ground + [(at, w, b) for at, w, a, b, _ in attic], seed=18, plinth=(.45, dark), brick=brick,
                          upper=[(4.85, 9.55, eave + .15, 5.65), (5.9, 8.5, 5.7, 6.5)])
    blocks += banded_brick("left", 0, 0, deep, eave, seed=181, plinth=(.45, dark), brick=brick, cornice=False)    # the gable ends, guessed alike
    blocks += banded_brick("right", wide, 0, deep, eave, seed=182, plinth=(.45, dark), brick=brick, cornice=False)
    for at, w, a, b, panes in attic:
        blocks += window(at, w, a, b, "#f1efe8", panes)
    blocks += [slab(6.3, 8.65, -.95, 0, 3.92, 4.08, "#3a3a38"), slab(6.3, 8.65, -.95, -.89, 4.08, 5.0, "#2b302e"),   # the balcony
               slab(6.3, 6.36, -.95, 0, 4.08, 5.0, "#2b302e"), slab(8.59, 8.65, -.95, 0, 4.08, 5.0, "#2b302e"),
               slab(6.4, 6.5, -.6, 0, 3.5, 3.92, "#2b302e"), slab(8.45, 8.55, -.6, 0, 3.5, 3.92, "#2b302e"),
               slab(13.25, 13.35, .3, .42, 0, 4.0, "#5a5450")]                                      # drainpipe on the south corner
    town("245868092", "Dom, ul. Wojska Polskiego 18",
         "one storey and an attic in bare brick, dark red-brown in irregular bands of cream brick over a darker plinth course, segmental arches of yellow brick "
         "over the openings and a corbelled cornice; from the north a blank stretch of wall, three brown windows of two leaves under transoms, a dark brown "
         "panelled double door and one more window; a brick wall dormer with a gable to the street, three small white windows and a black steel balcony; a chimney "
         "on the ridge north of the dormer; the roof rusty brown sheet north of the dormer and dark grey sheet south of it. Seen only from the front: the gable ends, "
         "the back and the back slope are plain guesses.",
         dict(wall=brick, side=brick, gable=brick, trim=cream, plinth=dark, roof=rust, frame=frame, door="#4a2e22", glass="#3f4a50", chimney="#7a4a3a"),
         eave_m=eave, plinth_m=.45, walls="brick", blank=["left"], anchors=dict(front=[22.9767207, 53.8417738]),
         storeys=[dict(sill_m=.85, height_m=1.55, width_m=1.1, bays_t_m=[4.3, 6.3, 8.2, 11.9])],
         front=dict(doors=[dict(t_m=10.1, width_m=1.25, height_m=2.3, steps=1)], balconies=[],
                    gables=[dict(t0_m=4.75, t1_m=9.65, eave_m=5.7, peak_m=7.5, kind="gable", trim=False, roof_color=rust)]),
         roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=ridge, rect_m=[0, 7.2, 0, deep], color=rust, verge_m=[.3, 0]),
                                         dict(kind="gable", ridge="parallel", ridge_m=ridge, rect_m=[7.2, wide, 0, deep], color=grey, verge_m=[0, .3])]),
         chimneys=[dict(t_m=4.6, d_m=6.25, top_m=9.0)], blocks=blocks)
    return out
