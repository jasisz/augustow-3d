"""Houses on ulica Wojska Polskiego that Street View does not show and that are read off other photographs.

Wojska Polskiego 18, a listed house of one storey and an attic in bare brick: blurred in Street View (September 2017, the only
year), drawn from the owner's photograph of June 2023 taken straight on from across the street in evening light. The plan from
the map, the eave and the ridge from the GUGiK surface model. The gable ends and the back follow the municipal monument card of
September 2025 (its photograph shows the front and the north gable; its text describes every side): the north gable blind below
with two windows in the gable, the south gable with two windows below and four above, the outer ones smaller, the back
plastered, of five axes with a door in the middle and a gabled dormer in the back slope. Their exact places are estimates."""
from market import dates as _dates
from market import writers
from cegla import _box, banded_brick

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
    # Read off the owner's photograph and the card's (spring 2025, front and north gable): the ground floor up to the arches is
    # faced in pale yellow brick, each opening framed by narrow reveals of red brick under a segmental arch of yellow brick, over
    # a low plinth of dark grey-brown brick; above the arches a frieze of red brick: just over the arch tops a dotted course of
    # single yellow and red bricks in turn, a slightly projecting yellow course, red brick with one yellow course, two more
    # dotted courses under a corbelled cornice of yellow corbels on red. The wall dormer over the middle is banded red and yellow in broader, even
    # courses, with yellow dentils along both raking edges. The gable ends are plain red brick with yellow quoins at the front
    # corners, a saw-tooth course of yellow brick along the verges and yellow lintels over the gable windows. From the south a
    # bricked-up door (a patch of red brick under its arch), three windows, a panelled double door and one more window; a thin
    # balcony with a railing of black bars across two dormer windows. The roof is rusty brown sheet to the south of the dormer
    # and dark grey sheet to the north of it. (Graffiti and utility cabinets at the south end are left out.)
    brick, cream, dark, rust, grey, frame, white = "#8a4a38", "#cdb98a", "#4e4440", "#7a4636", "#4a4b4d", "#5e3a2a", "#f1efe8"
    eave, ridge, deep, wide = 4.1, 8.1, 12.5, 13.3
    ground = [(4.3, 1.1, 2.4), (6.3, 1.1, 2.4), (8.2, 1.1, 2.4), (10.1, 1.25, 2.3), (11.9, 1.0, 2.4)]
    attic = [(5.7, .95, 4.1, 5.45, 2), (7.5, .55, 4.05, 5.4, 1), (8.7, .9, 4.1, 5.4, 2)]
    shut = (2.0, 1.3, 2.4)                                                               # the bricked-up door of the first axis
    holes = [(at, w, b, .85) for at, w, b in ground if at != 10.1] + [(10.1, 1.25, 2.3), shut]
    blocks = banded_brick("front", 0, 0, wide, eave + .1, holes, plinth=(.5, dark), brick=brick, creams=(cream,), face=(2.85, cream), piers=brick, arch=cream,
                          levels=[(3.3, 3.37)], checker=[(2.85, 2.93), (3.42, 3.58)], ledges=[(2.97, 3.05)])
    blocks += [b for b in banded_brick("front", 0, 4.85, 9.55, 6.9, [(at, w, b, a) for at, w, a, b, _ in attic], plinth=None, cornice=False, arches=False,
                                       brick=brick, creams=(cream,), band=.3, spacing=.3, low=eave + .15,
                                       clip=lambda y: (7.2 - 2.35 * (7.5 - y) / 1.8, 7.2 + 2.35 * (7.5 - y) / 1.8) if y > 5.7 else (4.85, 9.55))
               if b["from_m"] > eave]                                                    # the dormer, banded more broadly
    blocks += [slab(1.35, 2.65, -.04, 0, .5, 2.4, brick, pattern="brick")]              # the bricked-up door, red brick under its arch
    blocks += [_box("front", 0, u - .12, u + .12, 0, .06, y - .1, y + .05, cream) for k in range(1, 7) for side_ in (-1, 1)  # yellow dentils up the dormer's verges
               for u, y in [(7.2 + side_ * 2.35 * (1 - k / 7), 5.7 + 1.8 * k / 7)]]
    for line, sign in ((0, -1), (wide, 1)):                                              # the gable ends: plain red brick
        side = "left" if sign < 0 else "right"
        blocks += [_box(side, line, 0, .25 if k % 2 else .45, 0, .03, .5 + .3 * k, .76 + .3 * k, cream) for k in range(12)]   # quoins at the front corner
        blocks += [_box(side, line, deep - (.25 if k % 2 else .45), deep, 0, .03, .5 + .3 * k, .76 + .3 * k, cream) for k in range(12)]
        blocks += [_box(side, line, u, u + .22, 0, .04, y, y + .16, cream)               # a saw-tooth course along the verges
                   for k in range(1, 15) for u, y in ((deep / 2 * k / 15, eave + (ridge - eave) * k / 15 - .45), (deep - deep / 2 * k / 15 - .22, eave + (ridge - eave) * k / 15 - .45))]
        blocks += [_box(side, line, 0, deep, 0, .035, -.1, .5, dark)]
    north = [(4.5, .7, 5.9, 5.0), (8.0, .7, 5.9, 5.0)]                                 # (d, width, head, sill) as on the card
    south = [(3.5, 1.0, 2.4, .85), (9.0, 1.0, 2.4, .85), (3.4, .55, 5.3, 4.6), (5.4, .8, 5.8, 4.7), (7.2, .8, 5.8, 4.7), (9.1, .55, 5.3, 4.6)]
    blocks += [_box(side, line, d - w / 2 - .15, d + w / 2 + .15, 0, .045, hd + .05, hd + .3, cream)    # yellow lintels
               for side, line, rows in (("left", 0, south), ("right", wide, north)) for d, w, hd, _ in rows]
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
    # The back is plastered: a plain coat over the brick walls, left open around its four windows and the door.
    coat, holes_back = "#b3a898", [(1.6, .85, 2.35), (4.1, .85, 2.35), (9.2, .85, 2.35), (11.7, .85, 2.35), (6.65, -.1, 2.2)]
    edges = [0] + [x for t, _, _ in holes_back for x in (t - .56, t + .56)] + [wide]
    blocks += [slab(edges[2 * k], edges[2 * k + 1], deep, deep + .035, -.1, eave, coat) for k in range(len(edges) // 2)]
    blocks += [slab(t - .56, t + .56, deep, deep + .035, y, eave, coat) for t, _, top in holes_back for y in (top + .06,)]
    blocks += [slab(t - .56, t + .56, deep, deep + .035, -.1, low - .06, coat) for t, low, _ in holes_back if low > 0]
    town("245868092", "Dom, ul. Wojska Polskiego 18",
         "one storey and an attic in bare brick: the ground floor faced in pale yellow brick, its openings framed by narrow reveals of red brick under "
         "segmental arches of yellow brick, over a low plinth of dark grey-brown brick; above the arches a red brick frieze with dotted courses of single yellow and red bricks in turn, a projecting yellow course "
         "and a corbelled cornice of yellow on red; from the south a bricked-up door (red brick under its arch), three brown windows of two leaves under transoms, "
         "a dark brown panelled double door and one more window; a wall dormer banded red and yellow in broader courses, yellow dentils along its verges, three "
         "small white windows and a thin balcony with a railing of black bars; the gable ends plain red brick with yellow quoins, a saw-tooth course along the "
         "verges and yellow lintels; a chimney on the ridge south of the dormer; the roof rusty brown sheet south of the dormer and dark grey sheet north of it. "
         "The front seen on a photograph and on the card's; the north gable on the card's photograph; the south gable, the plastered back with its middle door "
         "and the dormer in the back slope after the card's text, their exact places estimated.",
         dict(wall=brick, side=brick, gable=brick, trim=cream, plinth=dark, roof=rust, frame=frame, door="#4a2e22", glass="#3f4a50", chimney="#7a4a3a"),
         eave_m=eave, plinth_m=.5, walls="brick", square=True, anchors=dict(front=[22.9769558, 53.8416828]),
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


SHUT = dict(t_m=2.0, width_m=1.3, height_m=2.4)   # Wojska Polskiego 18: the door of the first axis, bricked up today


def _wp18_before(params):
    """Wojska Polskiego 18 before the door of its first axis was bricked up: a dark brown panelled double door under the
    same yellow arch in place of the patch of red brick; and before the balcony was hung on the dormer."""
    p = dict(params)
    a, w, h = SHUT["t_m"] - SHUT["width_m"] / 2, SHUT["width_m"], SHUT["height_m"]
    keep = [b for b in p.get("blocks", []) if not (b.get("pattern") == "brick" and b["rect_m"][:2] == [1.35, 2.65] and b["to_m"] == 2.4)]
    leaf, panel = "#4a2e22", "#3a241b"
    door = [dict(rect_m=[round(a, 3), round(a + w, 3), -.06, 0], from_m=0, to_m=h, color=leaf, top=leaf)]
    door += [dict(rect_m=[round(a + w / 2 - .03, 3), round(a + w / 2 + .03, 3), -.09, 0], from_m=0, to_m=h, color=panel, top=panel)]
    door += [dict(rect_m=[round(x, 3), round(x + w / 2 - .3, 3), -.08, 0], from_m=y, to_m=y + dy, color=panel, top=panel)
             for x in (a + .12, a + w / 2 + .18) for y, dy in ((.3, .8), (1.3, .9))]
    # The steel balcony on the dormer is a later addition: it goes, and the door-window behind it stands as a plain window
    # with its sill level with its neighbours'.
    def balcony(b):
        t0, t1, d0, _ = b["rect_m"]
        return t0 >= 6.29 and t1 <= 8.66 and d0 <= -.59 and b["from_m"] >= 3.49
    keep = [dict(b, from_m=b["from_m"] + .05) if 7.1 <= b["rect_m"][0] and b["rect_m"][1] <= 7.9 and b["from_m"] in (3.99, 4.05) else b
            for b in keep if not balcony(b)]
    p["blocks"] = keep + door
    return p


BEFORE = {"245868092": (_wp18_before, None, "The door of the first axis, bricked up today, drawn open as it once was (its leaves are estimates), and the dormer without its later steel balcony. Today: ")}
