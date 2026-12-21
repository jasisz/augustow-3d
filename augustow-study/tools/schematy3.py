"""Buildings that took their look from the generic recipe, read off Street View of August and September 2024: the shop
building at Wojska Polskiego 42b and 42c, the corner house with a turret at Wojska Polskiego 40D and the big house at
Rajgrodzka 82 seen across the gardens. The plans from the
map, the eaves and ridges from the GUGiK surface model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import writers

VIEW = {"name": "Google Street View, ulica Wojska Polskiego, September 2024, and ulica Rajgrodzka, August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
DATES = {"245844098": (1995, 2010, "shop building of yellow clinker with wall dormers"), "245844103": (1995, 2010, "shop building of yellow clinker with wall dormers"),
         "440236645": (1995, 2015, "large house with a half-hipped roof and solar panels"),
         "245848015": (1995, 2010, "shop building of clinker and render with a corner turret")}
W = "#f1efe8"


def dates():
    return _dates(DATES)


def slab(a, b, d0, d1, y0, y1, color, pattern=None):
    return dict(rect_m=[round(a, 3), round(b, 3), round(d0, 3), round(d1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color, **({"pattern": pattern} if pattern else {}))


def pane(at, w, a, b, frame, across=2, glass="#4d5a62", out=0.0):
    """A window on the front (d < 0 is out in the street) with `across` lights."""
    l, r = at - w / 2, at + w / 2
    parts = [slab(l - .05, r + .05, -.05 - out, -out, a - .05, b + .05, frame), slab(l, r, -.07 - out, -out, a, b, glass)]
    parts += [slab(l + w * k / across - .03, l + w * k / across + .03, -.09 - out, -out, a, b, frame) for k in range(1, across)]
    return parts


def entries(h):
    out = []
    town, _ = writers(out, DATES, VIEW, "Street front read off Street View")

    # --- Wojska Polskiego 42c (left, south) and 42b (right, north): one long shop building of three storeys under a brown sheet
    # roof, the top floor and five wall dormers in yellow clinker. 42c below it is faced in sand-coloured render with two wide
    # first-floor windows in blue frames; 42b is clad in anthracite panels with four dark-framed windows. Shop windows below.
    # Frame: t along Wojska Polskiego from the south, d into the plot westwards.
    yellow, sand, dark, roof, blue, grey = "#cfae6a", "#cdb999", "#3c3e41", "#6a4a3e", "#2f539a", "#4a4c50"
    eave, ridge = 10.0, 15.2

    def shopblock(way, name, wide, deep, render, frame, upper, first, shops, dormers, anchor, look):
        blocks = [slab(0, wide, -.06, 0, .25, 7.2, render)]                                            # ground and first floor facing
        blocks += [slab(0, wide, -.12, 0, 7.15, 7.3, "#9a8a70")]                                        # a sill course under the clinker
        for at, w in first:
            blocks += pane(at, w, 4.6, 6.75, frame, 4, out=.06)
        for at, w in upper:
            blocks += pane(at, w, 8.0, 9.35 if w > .8 else 9.0, W, 2 if w > .8 else 1)
        for a, b in shops:
            blocks += [slab(a, b, -.1, 0, .2, 3.3, frame), slab(a + .08, b - .08, -.12, 0, .25, 3.2, "#56646c")]
            blocks += [slab(a + (b - a) * k / 3 - .03, a + (b - a) * k / 3 + .03, -.14, 0, .25, 3.2, frame) for k in (1, 2)]
        blocks += [slab(0, wide, -.3, 0, eave - .05, eave + .12, "#5a5550"), slab(0, wide, -.32, -.29, eave + .62, eave + .66, "#3a3a3a")]  # gutter, snow rail
        blocks += [slab(k * .5, k * .5 + .03, -.32, -.29, eave + .12, eave + .62, "#3a3a3a") for k in range(int(wide / .5) + 1)]
        town(way, name, look, dict(wall=yellow, side=yellow, gable=yellow, trim=yellow, plinth="#7d7a76", roof=roof, frame=W, door=grey, glass="#4d5a62"),
             eave_m=eave, plinth_m=.25, walls="brick", anchors=dict(front=anchor), storeys=[], front=dict(bays_t_m=[], doors=[],
             gables=[dict(t0_m=at - 1.45, t1_m=at + 1.45, eave_m=eave + 2.3, peak_m=eave + 4.0, kind="gable", trim=False, roof_color=roof,
                          window=dict(width_m=1.7, height_m=1.05, sill_m=eave + .7)) for at in dormers]),
             roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=ridge, rect_m=[0, wide, 0, deep], color=roof)]),
             facades=dict(left=dict(plain=True, openings=[]), right=dict(plain=True, openings=[]),
                          back=dict(plain=True, openings=[dict(at_m=m, width_m=1.2, sill_m=s, height_m=1.3, frame=W) for m in (wide * .2, wide * .5, wide * .8) for s in (4.9, 8.0)])),
             blocks=blocks)

    shopblock("245844103", "Pawilon z lukarnami, ul. Wojska Polskiego 42c", 16.8, 15.0, sand, blue,
              [(2.3, .8), (5.3, 1.1), (7.6, 1.1), (11.5, 1.1), (14.2, 1.1)], [(3.9, 7.0), (11.1, 5.6)], [(.4, 2.6), (3.0, 8.0), (8.4, 16.5)], [6.9, 13.3],
              [22.9735925, 53.8388096],
              "the southern half of a three-storey shop building: shop windows, a first floor in sand-coloured render with two wide windows in blue frames "
              "of four lights, a top floor of yellow clinker with pairs of white windows, two wall dormers of the same clinker with gables to the street, "
              "a brown sheet roof behind a snow rail. Seen from the street; the gable ends and the back are guesses.")
    shopblock("245844098", "Pawilon z lukarnami, ul. Wojska Polskiego 42b", 19.9, 15.0, dark, "#2c2e31",
              [(.9, 1.1), (3.4, 1.1), (7.2, 1.1), (9.8, 1.1), (13.1, .8), (17.1, 1.1)], [(2.2, 5.0), (7.5, 4.6), (12.0, 2.3), (16.3, 3.4)],
              [(.3, 9.8), (10.2, 13.0), (13.4, 16.4), (16.7, 19.6)], [2.4, 8.4, 16.6], [22.9737425, 53.8389459],
              "the northern half of the same shop building: ground and first floor clad in anthracite panels with dark-framed windows, the top floor "
              "of yellow clinker with white windows, three wall dormers of clinker with gables to the street under the brown sheet roof. Seen from the "
              "street; the gable ends and the back are guesses.")

    # --- Rajgrodzka 82, seen only across the gardens from Rajgrodzka (August 2024): a large white house of two storeys and an attic under a
    # half-hipped roof of red sheet, solar panels over the southern slope, a gabled dormer on it, a balcony with a white rail in the eastern
    # gable and white chimneys. Frame: t along the southern long side from the west, d northwards.
    white, red, panel = "#eeebe4", "#b0473c", "#24304a"
    wide, deep = 22.2, 12.5
    blocks = [dict(rect_m=[3.0, 13.5, round(1.2 + .7 * k, 2), round(1.9 + .7 * k, 2)], from_m=round(6.4 + .816 * (1.2 + .7 * k) + .05, 2),
                   to_m=round(6.4 + .816 * (1.9 + .7 * k) + .08, 2), color=panel, top=panel) for k in range(6)]     # solar panels, stepped up the southern slope
    town("440236645", "Duży biały dom pod czerwoną blachą, ul. Rajgrodzka 82",
         "a large white house of two storeys and an attic under a half-hipped roof of red sheet, solar panels over the southern slope, a gabled dormer "
         "and a balcony with a white rail in the eastern gable, white chimneys. Seen only from afar across the gardens, its upper half: the windows "
         "below, the doors and the northern side are guesses.",
         dict(wall=white, side=white, gable=white, trim=white, plinth="#8f8a84", roof=red, frame=W, door="#6a4a3a", glass="#4d5a62", chimney=white),
         eave_m=6.4, plinth_m=.5, anchors=dict(front=[22.9499657, 53.8533995]),
         storeys=[dict(sill_m=.9, height_m=1.5, width_m=1.3, bays_t_m=[2.5, 6.0, 16.5, 19.8]), dict(sill_m=3.9, height_m=1.4, width_m=1.2, bays_t_m=[2.5, 6.0, 16.5, 19.8])],
         front=dict(doors=[dict(t_m=11.0, width_m=1.2, height_m=2.3, steps=3)], balconies=[]),
         roof=dict(overhang_m=.5, parts=[dict(kind="half_hip", ridge="parallel", ridge_m=11.5, hip_from=.72, rect_m=[0, wide, 0, deep], color=red)],
                   dormers=[dict(t_m=16.0, width_m=1.8, height_m=1.4, kind="gable", color=white)]),
         facades=dict(right=dict(openings=[dict(at_m=m, width_m=1.0, sill_m=s, height_m=1.4, frame=W) for m in (3.5, 9.0) for s in (.9, 3.9)] +
                                 [dict(at_m=6.25, width_m=1.6, sill_m=6.6, height_m=2.0, frame=W)],
                            balconies=[dict(t_m=6.25, width_m=2.4, level_m=6.5, depth_m=.8)])),
         chimneys=[dict(t_m=7.5, d_m=5.0, top_m=12.6), dict(t_m=15.0, d_m=7.5, top_m=12.4)], blocks=blocks)

    # --- Wojska Polskiego 40D on the corner of Wilcza (September 2024): two storeys under a brown tiled hipped roof with four roof
    # windows; red clinker below and on the western half of the first floor, cream render on the eastern half, which rounds the
    # corner towards Wojska Polskiego in a bay that rises into a little turret with a curved balcony. Brown frames, shop windows
    # below, a balcony with a thin copper-coloured rail across the middle of the first floor. The front runs straight for 14.5 m and then
    # curves round to Wojska Polskiego; the frame is its oriented rectangle, t from the west along Wilcza.
    clinker, cream, brown = "#a3553e", "#e6dcc3", "#5a3226"
    wide = 20.3
    blocks = [slab(a, b, -.05, 0, 3.6, 7.2, clinker, "brick") for a, b in ((0, 1.25), (3.55, 4.55), (6.85, 8.0))]     # clinker round the first-floor windows
    blocks += [slab(0, 8.0, -.05, 0, y0, y1, clinker, "brick") for y0, y1 in ((3.6, 4.05), (6.65, 7.2))] + [slab(0, wide, -.12, 0, 3.45, 3.6, "#c9c0b0")]
    blocks += [slab(8.4, 14.2, -1.1, 0, 3.6, 3.72, "#c9c0b0"), slab(8.4, 14.2, -1.1, -1.07, 4.66, 4.7, "#9a6a40")]
    blocks += [slab(8.4 + k * .4, 8.43 + k * .4, -1.1, -1.07, 3.72, 4.7, "#9a6a40") for k in range(15)]
    blocks += [slab(a, a + .7, 2.0 + .9 * k, 2.7 + .9 * k, 8.9, 9.05, "#3f4a52") for a in (6.0, 8.4, 10.8, 13.2) for k in (0,)]   # roof windows
    blocks += [dict(rect_m=[16.2, 19.0, 2.2, 5.0], from_m=0, to_m=9.3, color=cream, top=cream, shape="column"),                           # the corner bay
               dict(rect_m=[15.9, 19.3, 1.9, 5.3], from_m=9.3, to_m=10.9, color="#6b4a3c", top="#6b4a3c", shape="cone"),
               dict(rect_m=[15.7, 19.5, 1.2, 3.2], from_m=7.25, to_m=7.35, color="#c9c0b0", top="#c9c0b0"),
               dict(rect_m=[15.7, 19.5, 1.2, 1.23], from_m=8.25, to_m=8.3, color="#8a5a3a", top="#8a5a3a")]
    for at, w, y0, y1, dw in ((9.1, 1.7, .6, 3.0, .2), (12.7, 1.7, .6, 3.0, .7), (9.7, 2.2, 4.1, 6.6, .25), (13.4, 1.6, 4.1, 6.6, .7)):   # on the slanting part
        blocks += pane(at, w, y0, y1, brown, 2, out=-dw)
    blocks += [slab(15.7 + k * .3, 15.72 + k * .3, 1.2, 1.23, 7.35, 8.25, "#8a5a3a") for k in range(13)]
    town("245848015", "Narożny dom z wieżyczką, ul. Wojska Polskiego 40D",
         "a two-storey shop building on the corner of Wilcza: red clinker below and on the western half of the first floor, cream render on the "
         "eastern half, which rounds the corner in a bay rising into a little turret with a curved balcony; brown frames, shop windows below, tall "
         "windows and a balcony with a thin rail above, a brown tiled hipped roof with four roof windows. Seen from Wilcza; the side to Wojska "
         "Polskiego in part, the back not at all (guessed).",
         dict(wall=cream, side=clinker, gable=cream, trim=cream, ground=clinker, plinth="#6a3a2c", roof="#6b4a3c", frame=brown, door=brown, glass="#4d5a62"),
         eave_m=7.3, plinth_m=.3, ground_m=3.6, ground_walls="brick", anchors=dict(front=[22.9740411, 53.8396438]),
         storeys=[dict(sill_m=.6, height_m=2.4, width_m=1.7, bays_t_m=[2.1, 5.2, 9.1, 12.7]), dict(sill_m=4.1, height_m=2.5, width_m=2.2, bays_t_m=[2.4, 5.7, 9.7, 13.4])],
         front=dict(doors=[dict(t_m=7.2, width_m=1.2, height_m=2.4, steps=1)], balconies=[]),
         roof=dict(overhang_m=.6, parts=[dict(kind="hip", ridge="parallel", ridge_m=12.0, color="#6b4a3c")]),
         facades=dict(back=dict(plain=True, openings=[dict(at_m=m, width_m=1.2, sill_m=s, height_m=1.4, frame=brown) for m in (4.0, 10.0, 16.0) for s in (1.0, 4.4)])),
         blocks=blocks)
    return out
