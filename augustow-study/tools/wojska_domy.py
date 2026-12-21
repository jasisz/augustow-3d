"""Houses on ulica Wojska Polskiego that Street View does not show and that are read off other photographs.

Wojska Polskiego 18, a listed house of one storey and an attic in bare brick: blurred in Street View (September 2017, the only
year), drawn from the owner's photograph of June 2023 taken straight on from across the street in evening light. The plan from
the map, the eave and the ridge from the GUGiK surface model. The gable ends and the back follow the municipal monument card of
September 2025 (its photograph shows the front and the north gable; its text describes every side): the north gable blind below
with two windows in the gable, the south gable with two windows below and four above, the outer ones smaller, the back
plastered, of five axes with a door in the middle and a gabled dormer in the back slope. Their exact places are estimates."""
from market import dates as _dates
from market import writers
from cegla import banded_brick

PHOTO = {"name": "Owner's photograph of the front from across ulica Wojska Polskiego, June 2023 (visual reference only, not copied)",
         "url": "https://www.openstreetmap.org/way/245868092", "license": "private photograph; consulted as reference", "date": "2023-06", "status": "Observed"}
CARD = {"name": "Gminna ewidencja zabytków, karta adresowa (Urząd Miejski w Augustowie), 2025: Wojska Polskiego 18",
        "url": "https://bip.um.augustow.pl/gminna-ewidencja-zabytkow/komunikaty_1/dom-xixxx-w-wojska-polskiego-1-1.html",
        "license": "public record; consulted as reference", "date": "2025-09", "status": "Observed"}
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

    def side_window(side, line, at, w, a, b):
        """A white window on a gable end, in the frame of that wall (u along it from the front)."""
        sign, out_ = (-1 if side == "left" else 1), []
        for u0, u1, o, y0, y1, c in ((at - w / 2 - .05, at + w / 2 + .05, .05, a - .05, b + .05, white), (at - w / 2, at + w / 2, .07, a, b, "#3f4a50")):
            lo, hi = sorted((line, line + sign * o))
            out_.append(dict(rect_m=[round(lo, 3), round(hi, 3), round(u0, 3), round(u1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=c, top=c))
        return out_

    # --- Wojska Polskiego 18. Frame: t from the south end (left, seen from the street) northwards, d westwards into the plot.
    # Mottled red-brown brick of mixed shades in irregular, broken bands of ochre and yellow brick, a darker plinth course, segmental arches of yellow
    # brick over every opening and a corbelled cornice under the eave. Three windows and a panelled double door between a
    # blank stretch at the south end and one window at the north end; over the middle a brick wall dormer with a gable to the
    # street, three small white windows and a thin balcony with a railing of black bars across two of them. The roof is rusty brown sheet to the
    # south of the dormer and dark grey sheet to the north of it. (Graffiti and utility cabinets at the south end are left out.)
    brick, cream, dark, rust, grey, frame, white = "#8a5440", "#c9a86c", "#5a3b30", "#7a4636", "#4a4b4d", "#5e3a2a", "#f1efe8"
    eave, ridge, deep, wide = 4.1, 8.1, 12.5, 13.3
    ground = [(4.3, 1.1, 2.4), (6.3, 1.1, 2.4), (8.2, 1.1, 2.4), (10.1, 1.25, 2.3), (11.9, 1.0, 2.4)]
    attic = [(5.7, .95, 4.1, 5.45, 2), (7.5, .55, 4.05, 5.4, 1), (8.7, .9, 4.1, 5.4, 2)]
    holes = [(at, w, b, .85) for at, w, b in ground if at != 10.1] + [(10.1, 1.25, 2.3)] + [(at, w, b, a) for at, w, a, b, _ in attic]
    blocks = banded_brick("front", 0, 0, wide, eave + .1, holes, seed=18, plinth=(.45, dark), brick=brick,
                          upper=[(4.85, 9.55, eave + .15, 5.65), (5.9, 8.5, 5.7, 6.5)], band=(.09, .38), spacing=(.12, .4), patches=1.2, pale=1.6)
    half = lambda y: deep / 2 * (ridge - y) / (ridge - eave)  # noqa: E731    # the gable ends: banded up to the verges
    gable = lambda y: (deep / 2 - half(y), deep / 2 + half(y))  # noqa: E731
    north = [(4.5, .7, 5.9, 5.0), (8.0, .7, 5.9, 5.0)]                                 # (d, width, head, sill) as on the card
    south = [(3.5, 1.0, 2.4, .85), (9.0, 1.0, 2.4, .85), (3.4, .55, 5.3, 4.6), (5.4, .8, 5.8, 4.7), (7.2, .8, 5.8, 4.7), (9.1, .55, 5.3, 4.6)]
    blocks += banded_brick("left", 0, 0, deep, eave, south, seed=181, plinth=(.45, dark), brick=brick, cornice=False, band=(.08, .34),
                           spacing=(.18, .55), upper=[(0, deep, eave, ridge - .3)], clip=gable)
    blocks += banded_brick("right", wide, 0, deep, eave, north, seed=182, plinth=(.45, dark), brick=brick, cornice=False, band=(.08, .34),
                           spacing=(.18, .55), upper=[(0, deep, eave, ridge - .3)], clip=gable)
    blocks += [slab(.9, 2.95, -.04, 0, .45, 3.15, "#a3573e", pattern="brick")]          # the walled-up door of the first axis, a patch of redder brick
    for at, w, a, b, panes in attic:
        blocks += window(at, w, a, b, frame=white, panes=panes)
    iron, bar = "#2b2826", "#5a4335"                                                     # the balcony: a thin slab on two brackets, an open railing
    blocks += [slab(6.3, 8.65, -.95, 0, 3.98, 4.08, "#4a4946"), slab(6.4, 6.5, -.6, 0, 3.5, 3.98, iron), slab(8.45, 8.55, -.6, 0, 3.5, 3.98, iron),   # of rusty bars
               slab(6.3, 8.65, -.95, -.9, 4.97, 5.03, iron), slab(6.3, 8.65, -.95, -.91, 4.12, 4.16, iron),
               slab(6.3, 6.35, -.95, 0, 4.97, 5.03, iron), slab(8.6, 8.65, -.95, 0, 4.97, 5.03, iron)]
    n = 18
    blocks += [slab(6.3 + 2.33 * k / n, 6.32 + 2.33 * k / n, -.95, -.93, 4.08, 4.97, bar) for k in range(n + 1)]
    blocks += [slab(u, u + .02, -.95 + .9 * k / 7, -.93 + .9 * k / 7, 4.08, 4.97, bar) for u in (6.3, 8.63) for k in range(8)]
    blocks += [slab(13.25, 13.35, .3, .42, 0, 4.0, "#5a5450")]                         # drainpipe on the north corner
    town("245868092", "Dom, ul. Wojska Polskiego 18",
         "one storey and an attic in bare brick, mottled red-brown in irregular, broken bands of ochre and yellow brick over a darker plinth course, segmental arches of yellow brick "
         "over the openings and a corbelled cornice; from the south a blank stretch of wall, three brown windows of two leaves under transoms, a dark brown "
         "panelled double door and one more window; a brick wall dormer with a gable to the street, three small white windows and a thin balcony with a railing of black bars; a chimney "
         "on the ridge south of the dormer; the roof rusty brown sheet south of the dormer and dark grey sheet north of it. The front seen on a photograph; the gable ends, "
         "the plastered back with its middle door and the dormer in the back slope after the municipal monument card of 2025, their exact places estimated.",
         dict(wall=brick, side=brick, gable=brick, trim=cream, plinth=dark, roof=rust, frame=frame, door="#4a2e22", glass="#3f4a50", chimney="#7a4a3a"),
         eave_m=eave, plinth_m=.45, walls="brick", anchors=dict(front=[22.9767207, 53.8417738]),
         storeys=[dict(sill_m=.85, height_m=1.55, width_m=1.1, bays_t_m=[4.3, 6.3, 8.2, 11.9])],
         front=dict(doors=[dict(t_m=10.1, width_m=1.25, height_m=2.3, steps=1)], balconies=[],
                    gables=[dict(t0_m=4.75, t1_m=9.65, eave_m=5.7, peak_m=7.5, kind="gable", trim=False, roof_color=rust)]),
         roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=ridge, rect_m=[0, 7.2, 0, deep], color=rust, verge_m=[.3, 0]),
                                         dict(kind="gable", ridge="parallel", ridge_m=ridge, rect_m=[7.2, wide, 0, deep], color=grey, verge_m=[0, .3])]),
         facades=dict(left=dict(plain=True, openings=[]), right=dict(plain=True, openings=[]),
                      back=dict(plain=True, color="#b3a898", openings=[dict(at_m=t, width_m=1.0, sill_m=.85, height_m=1.5) for t in (1.6, 4.1, 9.2, 11.7)] +
                                [dict(at_m=6.65, width_m=1.0, sill_m=0, height_m=2.2, steps=2)])),
         chimneys=[dict(t_m=4.6, d_m=6.25, top_m=9.0)], blocks=blocks + [w for d, wd, hd, sl in south for w in side_window("left", 0, d, wd, sl, hd)]
         + [w for d, wd, hd, sl in north for w in side_window("right", wide, d, wd, sl, hd)])
    out[-1]["sources"].append(CARD)
    return out
