"""The east side of the market square between Rynek 8 and the corner house 11: the long house of the culture centre
(Rynek 9) and the sandy house Rynek 10, read off Street View (July 2012, June 2019, October 2023, September 2024) and
the municipal monument cards of September 2025.

The mapped outlines do not split the front where the houses do. OSM way 244870153 (tagged no. 9) and the northern half
of way 244870152 (tagged 10a) carry one continuous front, plastered light grey since about 2020 (peach before), of the
culture centre: Street View shows its colour, cornice and string course running on unbroken some 6 to 10 m into
244870152 before the sandy plaster of Rynek 10 begins under a white-rusticated corner. Rynek 10 then runs over the rest
of 244870152 and most of way 244870155, its gateway (shared with no. 11) standing a few metres short of the mapped
south end of 244870155. The split is drawn at 7.5 m into 244870152; the card's twelve first-floor axes of no. 9 and the
six of no. 10 are spread over these lengths. Frames: t along the square from the north (left, seen from the square),
d eastwards into the plot."""
from maja import flat_opening
from market import dates as _dates
from market import rail, writers

VIEW = {"name": "Google Street View, Rynek Zygmunta Augusta, July 2012, June 2019, October 2023 and September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
CARD9 = {"name": "Gminna ewidencja zabytków, karta adresowa (Urząd Miejski w Augustowie), 2025: Rynek Zygmunta Augusta 9",
         "url": "https://bip.um.augustow.pl/resource/28429/RZA+9.pdf", "license": "public record; consulted as reference", "date": "2025-09", "status": "Observed"}
CARD10 = {"name": "Gminna ewidencja zabytków, karta adresowa (Urząd Miejski w Augustowie), 2025: Rynek Zygmunta Augusta 10",
          "url": "https://bip.um.augustow.pl/resource/28430/RZA+10.pdf", "license": "public record; consulted as reference", "date": "2025-09", "status": "Observed"}
DATES = {"244870153": (1890, 1910, "two-storey house of the turn of the century, as its monument card dates it"),
         "244870152": (1890, 1910, "the south end of the same house and the north end of Rynek 10"),
         "244870155": (1900, 1914, "two-storey house of the early twentieth century, as its monument card dates it")}
GREY, SAND, WHITE, PLINTH, CLINKER, GLASS, ROOF = "#e2e0d9", "#e1cd9c", "#f5f3ec", "#6f5d55", "#8a3f33", "#4f5b62", "#6d6b69"
EAVE, STRING, SILL1, HIGH1 = 8.5, 4.35, 5.35, 1.8


def dates():
    return _dates(DATES)


def slab(a, b, d0, d1, y0, y1, color):
    return dict(rect_m=[round(a, 3), round(b, 3), round(d0, 3), round(d1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color)


def window(t, w, a, b, transom=.45, frame=WHITE, surround=None, hood=None):
    """A white window of two leaves under a transom, in a plain surround and under a little hood if given."""
    out = []
    if surround:
        out += [slab(t - w / 2 - .2, t + w / 2 + .2, -.05, 0, a - .2, b + .2, surround)]
    if hood:
        out += [slab(t - w / 2 - .3, t + w / 2 + .3, -.16, 0, b + .2, b + .34, hood)]
    out += flat_opening(t, w, a, b, GLASS, frame, out=.08)
    out += [slab(t - .03, t + .03, -.13, 0, a, b - transom, frame), slab(t - w / 2, t + w / 2, -.13, 0, b - transom - .035, b - transom + .035, frame)]
    return out


def shopfront(t, w, a, b, frame=WHITE, lights=3):
    out = flat_opening(t, w, a, b, GLASS, frame, out=.08)
    out += [slab(t - w / 2 + w * k / lights - .03, t - w / 2 + w * k / lights + .03, -.13, 0, a, b, frame) for k in range(1, lights)]
    return out + [slab(t - w / 2, t + w / 2, -.13, 0, b - .5, b - .45, frame)]


def door(t, w, h, color, steps=0, clinker=False, rails=False):
    out = flat_opening(t, w, .1 + .16 * steps, .1 + .16 * steps + h, color, WHITE, out=.08)
    stone = CLINKER if clinker else "#9a948a"
    out += [slab(t - w / 2 - .35 - .1 * k, t + w / 2 + .35 + .1 * k, -.3 * (steps - k), 0, -.1, .1 + .16 * (k + 1), stone) for k in range(steps)]
    if rails and steps:
        out += rail(t - w / 2 - .45, t - w / 2 - .4, -.3 * steps, .1, 1.0) + rail(t + w / 2 + .4, t + w / 2 + .45, -.3 * steps, .1, 1.0)
    return out


def cornices(a, b, color):
    """String course over the ground floor, sill course under the first-floor windows and the crowning cornice."""
    return [slab(a, b, -.12, 0, STRING - .1, STRING + .12, color), slab(a, b, -.06, 0, SILL1 - .18, SILL1 - .08, color),
            slab(a, b, -.25, 0, EAVE - .45, EAVE - .3, color), slab(a, b, -.4, 0, EAVE - .3, EAVE - .05, color)]


def quoins(t, color, to=EAVE - .45):
    """Rusticated quoins on a corner of the front: blocks of alternate length starting at t."""
    return [slab(t, t + (.3 if k % 2 else .5), -.07, 0, .7 + .42 * k, .7 + .42 * k + .36, color) for k in range(int((to - .7) / .42))]


def entries(h):
    out = []
    town, _ = writers(out, DATES, VIEW, "Street front read off Street View of 2012 to 2024")
    first9 = [1.0 + 1.9 * k for k in range(9)]                                       # nine of the twelve first-floor axes of no. 9 on 244870153
    common = dict(plinth_m=.45, blank=["left", "right"], storeys=[], cornice=dict(height_m=.1), string_courses_m=[])

    # --- Rynek 9, the culture centre: light grey plaster, white two-leaf windows under transoms in plain white surrounds upstairs,
    # a string course, a sill course and a crowning cornice; below, from the north: a door on steps, a shop window, the stair
    # down to the cellar restaurant beside its window, a door on red clinker steps, a window, the glazed gateway, a shop window,
    # a white door and a shop window. The card's back: three storeys, a flat-roofed annex in the south part (guessed in size).
    blocks = cornices(0, 16.4, WHITE) + [slab(0, 16.4, -.05, 0, -.1, .45, PLINTH)]
    for t in first9:
        blocks += window(t, 1.05, SILL1, SILL1 + HIGH1, surround=WHITE)
    blocks += door(1.0, 1.2, 2.3, "#3a3634", steps=2) + shopfront(2.9, 1.5, .8, 3.2, lights=2)
    blocks += shopfront(4.8, 1.5, .9, 3.2, lights=2) + [slab(4.0, 5.6, -1.3, 0, -.1, .02, "#5a5552")]   # the cellar stair beside the restaurant window
    blocks += rail(3.95, 5.65, -1.3, 0, .95, "#2f3133")
    blocks += door(6.7, 1.3, 2.4, "#4a3f3a", steps=4, clinker=True, rails=True) + window(8.6, 1.3, .9, 3.2)
    blocks += flat_opening(10.5, 2.4, .02, 3.35, "#3d4448", WHITE, out=.06) + [slab(10.5 - .02, 10.5 + .02, -.1, 0, .02, 3.35, WHITE)]   # the gateway, glazed in a light frame
    blocks += shopfront(12.4, 1.6, .8, 3.2, lights=2) + door(14.3, 1.1, 2.4, WHITE, steps=1) + shopfront(16.0, .9, .8, 3.2, lights=1)
    town("244870153", "Dom kultury, dawny dom Rynek Zygmunta Augusta 9",
         "a long two-storey house in light grey plaster (peach before about 2020): a dense row of white two-leaf windows under transoms in white surrounds "
         "upstairs, a string course, a sill course and a crowning cornice; below, a door on steps, shop windows, the stair down to a cellar restaurant, "
         "a door on red clinker steps with black rails, a glazed gateway, a white door; a grey standing-seam roof with brick chimneys. Its front runs on "
         "into the next mapped outline. Seen from the square; the back after the card's text (three storeys, the gateway, a flat-roofed annex), its "
         "openings estimated.",
         dict(wall=GREY, side=GREY, gable=GREY, trim=WHITE, surround=WHITE, plinth=PLINTH, roof=ROOF, frame=WHITE, door="#3a3634", glass=GLASS, chimney="#8a4a3c"),
         eave_m=EAVE, anchors=dict(front=[22.9791298, 53.8434091]), front=dict(doors=[], balconies=[]), blocks=blocks,
         roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=12.0, color=ROOF)]),
         facades=dict(back=dict(plain=True, openings=[dict(at_m=m, width_m=1.0, sill_m=s, height_m=1.5) for m in (2.0, 5.0, 8.0, 11.0, 14.0) for s in (1.0, 4.4)])),
         annexes=[dict(rect_m=[9.5, 16.4, 12.5, 15.5], height_m=4.0)],
         chimneys=[dict(t_m=4.0, d_m=7.0, top_m=13.0, size_m=[.9, .6]), dict(t_m=11.0, d_m=7.0, top_m=13.0, size_m=[.9, .6])], **common)
    out[-1]["sources"].append(CARD9)

    # --- 244870152: the south end of no. 9 (to 7.5 m) and the north end of no. 10. No. 10 is sandy, with white rusticated quoins at its
    # north corner, windows in white surrounds under little hoods upstairs, a shop window below.
    split = 7.5
    blocks = cornices(0, 13.1, WHITE) + [slab(0, 13.1, -.05, 0, -.1, .45, PLINTH)]
    blocks += [slab(split, 13.1, -.03, 0, .45, EAVE - .45, SAND)] + quoins(split + .3, WHITE)
    for t in (.75, 2.65, 4.55, 6.45):
        blocks += window(t, 1.05, SILL1, SILL1 + HIGH1, surround=WHITE)
    for t in (9.4, 11.8):
        blocks += window(t, 1.15, SILL1, SILL1 + HIGH1, surround=WHITE, hood=WHITE)
    blocks += shopfront(1.8, 1.6, .8, 3.2, lights=2) + shopfront(4.6, 1.6, .8, 3.2, lights=2) + [slab(5.9, 6.9, -.1, 0, 1.2, 2.6, "#6f6a62")]  # a notice case
    blocks += shopfront(10.9, 2.6, .9, 3.3, lights=3)
    town("244870152", "Dom kultury i kamienica Rynek Zygmunta Augusta 10",
         "the south end of the culture centre's light grey front with four of its first-floor windows and two shop windows, then the north end of "
         "Rynek 10: sandy plaster with white rusticated quoins, two windows in white surrounds under little hoods upstairs, a wide shop window below. "
         "Where one house ends and the other begins was read off Street View; the mapped outline does not follow it. The back is guessed.",
         dict(wall=GREY, side=GREY, gable=GREY, trim=WHITE, surround=WHITE, plinth=PLINTH, roof=ROOF, frame=WHITE, door="#3a3634", glass=GLASS, chimney="#8a4a3c"),
         eave_m=EAVE, anchors=dict(front=[22.9789903, 53.8433064]), front=dict(doors=[], balconies=[]), blocks=blocks,
         roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=11.1, color=ROOF)]),
         facades=dict(back=dict(plain=True, openings=[dict(at_m=m, width_m=1.0, sill_m=s, height_m=1.5) for m in (2.5, 6.5, 10.5) for s in (1.0, 4.4)])), **common)
    out[-1]["sources"] += [CARD9, CARD10]

    # --- Rynek 10 on 244870155: sandy plaster, white quoins, windows in white surrounds under little hoods upstairs; below, two glazed doors
    # side by side on a shared landing of red clinker steps with black railings, a wide shop window and the gateway shared with no. 11
    # under a segmental arch ringed by white voussoirs. Two red brick chimneys; two gabled dormers in the back slope after the card.
    blocks = cornices(0, 13.4, WHITE) + [slab(0, 13.4, -.05, 0, -.1, .45, PLINTH)]
    for t in (.9, 3.3, 5.7, 8.1, 10.6):
        blocks += window(t, 1.15, SILL1, SILL1 + HIGH1, surround=WHITE, hood=WHITE)
    blocks += [slab(.3, 4.3, -1.6, 0, -.1, .62, CLINKER)] + rail(.3, 4.3, -1.55, .62, .95) + [slab(-.2 + .0, .3, -1.6 + .3 * k, -1.3 + .3 * k, -.1, .2 + .14 * k, CLINKER) for k in range(3)]
    for t in (1.4, 3.1):
        blocks += flat_opening(t, 1.2, .62, 3.0, GLASS, WHITE, out=.08) + [slab(t - .6, t + .6, -.13, 0, 2.45, 2.5, WHITE)]
    blocks += shopfront(6.2, 2.7, .9, 3.3, lights=3)
    g0, g1 = 9.2, 11.9                                                                 # the gateway shared with no. 11
    blocks += flat_opening((g0 + g1) / 2, g1 - g0, 0, 3.0, "#3a3532", WHITE, out=.06)
    for k in range(9):                                                                 # white voussoirs round the segmental arch
        u = g0 - .25 + (g1 - g0 + .5) * k / 9
        m = (u + (g1 - g0 + .5) / 18 - (g0 + g1) / 2) / ((g1 - g0) / 2 + .25)
        rise = .35 * (1 - m * m)
        blocks += [slab(u + .02, u + (g1 - g0 + .5) / 9 - .02, -.08, 0, 2.95 + rise, 3.45 + rise + (.12 if k % 2 else 0), WHITE)]
    blocks += [slab(g0 - .55, g0 - .05, -.07, 0, .4 + .45 * k, .4 + .45 * k + .38, WHITE) for k in range(6)]
    blocks += [slab(g1 + .05, g1 + .55, -.07, 0, .4 + .45 * k, .4 + .45 * k + .38, WHITE) for k in range(6)]
    blocks += [slab(12.0, 13.4, -.05, 0, .45, EAVE - .45, "#e6ddc4")]                  # the north end of no. 11 beyond the gateway
    town("244870155", "Kamienica, Rynek Zygmunta Augusta 10",
         "sandy plaster with white quoins: five first-floor windows in white surrounds under little hoods (the sixth over the next mapped outline), "
         "two glazed doors side by side on a landing of red clinker steps with black railings, a wide shop window and the gateway shared with no. 11 "
         "under a segmental arch ringed by white voussoirs; a grey sheet roof with red brick chimneys and two gabled dormers in the back slope. Seen "
         "from the square; the back after the card's text (two axes below, five above), its places estimated.",
         dict(wall=SAND, side=SAND, gable=SAND, trim=WHITE, surround=WHITE, plinth=PLINTH, roof=ROOF, frame=WHITE, door=GLASS, glass=GLASS, chimney="#9a4a3a"),
         eave_m=EAVE, anchors=dict(front=[22.9788651, 53.8432142]), front=dict(doors=[], balconies=[]), blocks=blocks,
         roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=11.3, color=ROOF)],
                   dormers=[dict(t_m=t, width_m=1.3, height_m=1.2, side="back", kind="gable", color=SAND) for t in (4.0, 9.0)]),
         facades=dict(back=dict(plain=True, openings=[dict(at_m=m, width_m=1.0, sill_m=4.4, height_m=1.5) for m in (2.0, 4.5, 7.0, 9.5, 12.0)] +
                                [dict(at_m=m, width_m=1.0, sill_m=1.0, height_m=1.5) for m in (4.0, 9.0)])),
         chimneys=[dict(t_m=4.5, d_m=6.4, top_m=12.3, size_m=[.8, .6]), dict(t_m=10.0, d_m=6.4, top_m=12.3, size_m=[.8, .6])], **common)
    out[-1]["sources"].append(CARD10)
    return out
