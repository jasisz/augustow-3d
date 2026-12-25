"""Buildings that took their look from the generic recipe, read off Street View of August and September 2024: the shop
buildings at Wojska Polskiego 42a, 42b and 42c, the corner house with a turret at Wojska Polskiego 40D and the big house at
Rajgrodzka 82 seen across the gardens. The plans from the
map, the eaves and ridges from the GUGiK surface model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import writers
from schematy8 import slab as plate
from schematy11 import on
from schematy12 import colors, wedge
from schematy13 import face
from schematy24 import leaf, lit
from schematy26 import prism, tent
from schematy33 import raised
from wojska_rogi import glazed, pipe

VIEW = {"name": "Google Street View, ulica Wojska Polskiego, September 2024, and ulica Rajgrodzka, August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
DATES = {"245844098": (1995, 2010, "shop building of yellow clinker with wall dormers"), "245844103": (1995, 2010, "corner shop building of red brick with loggias in the cut corner"),
         "245844101": (1995, 2010, "shop building of yellow clinker with wall dormers and a low hall behind"),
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


def dormer(line, c, half, foot, shoulder, peak, wall, roof, frame, windows, deep, *, over=.35, thick=.2, case=None):
    """A wall dormer standing on the plane of the wall `line` round the point c: its gable, two slopes that run back into the roof, its windows."""
    k = (peak - shoulder) / half
    b = [face(line, [(c - half, foot), (c + half, foot), (c + half, shoulder), (c, peak), (c - half, shoulder)], wall, out=.03, near=-deep, pattern="brick")]
    for way in (-1, 1):
        edge, low = c + way * (half + over), shoulder - k * over
        run = [(edge, low), (c, peak), (c, peak + thick), (edge, low + thick)]
        b.append(face(line, run if way < 0 else run[::-1], roof, out=.4, near=-deep - 1.2))
    return b + lit(line, windows, frame, out=.05)


def _aside(b, by):
    """The same block moved along the front."""
    c = dict(b, rect_m=[round(b["rect_m"][0] + by, 3), round(b["rect_m"][1] + by, 3), *b["rect_m"][2:]])
    for key in ("line_m", "plan_m", "ridge_m"):
        if key in b:
            c[key] = [[round(q[0] + by, 3), *q[1:]] for q in b[key]]
    if "ends_m" in b and b.get("axis") == "d":
        c["ends_m"] = [[round(q[0] + by, 3), round(q[1] + by, 3), *q[2:]] for q in b["ends_m"]]
    return c


def red_corner(out):
    """No. 42c: red-brown brick, its corner to the parking place of the supermarket cut off and opened by loggias."""
    town, _ = writers(out, DATES, VIEW, "Street front read off Street View")
    brick, roof, navy, orange, cream, white = "#b06a4e", "#9a4848", "#39424d", "#b8683f", "#dcb98e", "#efeeea"
    F, S, C, B = ((0, -1.2), (16.8, -1.2)), ((.9, 12.8), (.9, 1.1)), ((.9, 1.1), (3.2, -1.2)), ((16.8, 12.8), (.9, 12.8))
    b = [prism([(3.2, -1.2), (16.8, -1.2), (16.8, 12.8), (.9, 12.8), (.9, 1.1)], -.5, 12.0, brick, pattern="brick")]
    b += [tent([(.4, -1.7), (16.8, -1.7), (16.8, 13.3), (.4, 13.3)], [(5.4, 2.9), (16.8, 2.9)], 11.9, 15.2, roof, under="#7a3a3a")]
    b += dormer(F, 4.75, 1.65, 11.95, 13.35, 14.5, brick, roof, white, [(4.2, .8, 12.15, 13.35, 1), (5.3, .8, 12.15, 13.35, 1)], 2.6) + dormer(F, 14.5, 1.75, 11.95, 13.35, 14.5, brick, roof, white, [(13.85, 1.15, 12.15, 13.35, 2), (15.25, 1.15, 12.15, 13.35, 2)], 2.6)
    b += dormer(S, 3.1, 1.6, 11.95, 13.35, 14.5, brick, roof, white, [(2.6, .75, 12.15, 13.35, 1), (3.6, .75, 12.15, 13.35, 1)], 3.0) + dormer(S, 8.8, 1.6, 11.95, 13.35, 14.5, brick, roof, white, [(8.3, .75, 12.15, 13.35, 1), (9.3, .75, 12.15, 13.35, 1)], 3.0)
    pairs = [(t, .8, y, y + 1.6, 1) for t in (4.2, 5.2) for y in (5.2, 9.0)] + [(t, .8, y, y + .85, 1) for t in (7.9, 8.95) for y in (5.6, 9.45)] + [(11.35, .75, 9.0, 10.6, 1), (13.8, 1.2, 9.0, 10.6, 2), (15.35, 1.2, 9.0, 10.6, 2)]
    b += lit(F, pairs, white, sill="#8a5442") + [on(F, 9.9, 16.75, 4.5, 8.0, orange, out=.03)] + lit(F, [(11.55, 2.5, 5.0, 7.2, 3), (14.7, 2.6, 5.0, 7.2, 3)], white, out=.06)
    b += [on(F, 9.9, 16.4, 3.3, 4.4, navy, out=.14)] + glazed(F, 10.3, 12.8, .3, 3.1, white, "#56646c", 3, (2.3,), out=.06) + glazed(F, 13.4, 16.1, .3, 3.1, white, "#56646c", 3, (2.3,), out=.06) + glazed(F, 3.6, 6.5, .8, 3.0, "#3a3f44", "#5b6b78", 2, out=.06)
    b += leaf(F, 8.4, 1.7, .1, 2.8, "#34383b", "#2a2d30", ((.06, .46, .08, .95), (.54, .94, .08, .95))) + [on(F, a, a + .55, y, y + .5, cream, out=.03) for a in (6.95, 9.25) for y in (.4, 1.4, 2.4)] + [on(F, 6.7, 6.85, .1, 11.9, "#5d3a34", out=.12, near=.02), on(F, .02, 16.75, 11.75, 11.95, "#6a3636", out=.45, near=.3)]
    b += lit(S, [(t, .75, y, y + 1.6, 1) for t in (2.7, 3.7, 6.0, 8.3, 9.3) for y in (5.4, 9.2) if y > 6 or t > 5] + [(2.7, 2.4, 5.5, 7.4, 3)], white, sill="#8a5442") + [on(S, .3, 7.2, 3.7, 4.6, navy, out=.14)]
    b += glazed(S, .6, 2.7, .4, 3.5, white, "#56646c", 2, (2.7,), out=.06) + glazed(S, 3.4, 6.0, .4, 3.5, white, "#56646c", 3, (2.7,), out=.06) + glazed(S, 7.7, 8.4, 1.0, 3.5, white, "#dfe3e3", 1, out=.06) + [on(S, 10.7, 10.85, .1, 11.9, "#5d3a34", out=.12, near=.02)]
    for y in (4.75, 8.3):                                             # the loggias in the cut corner
        b += [on(C, .15, 3.1, y, y + 2.75, cream, out=.03), on(C, .15, 3.1, y - .2, y, "#8d5a48", out=.75, near=0)] + leaf(C, 1.65, .9, y + .05, y + 2.15, white, None, ((.12, .88, .1, .92),)) + [on(C, .15, 3.1, y + v, y + v + .05, "#8a3f38", out=.73, near=.69) for v in (.1, .95)]
        b += [on(C, .15 + .147 * k, .175 + .147 * k, y, y + .98, "#8a3f38", out=.72, near=.7) for k in range(21)]
    b += [on(C, .3, 2.95, .05, 3.3, "#2f3336", out=.03), on(C, 1.0, 2.25, .1, 2.6, "#5b686f", out=.05), on(C, 1.6, 1.65, .1, 2.6, "#2f3336", out=.065, near=.03), on(C, .1, 3.15, 3.35, 4.4, navy, out=.14)]
    b += lit(B, [(s, 1.2, y, y + 1.4, 2) for s in (2.5, 6.0, 9.5, 13.2) for y in (5.6, 9.2)], white) + [plate(.2, 16.7, 12.8, 14.8, -.4, 4.4, "#b9b4ab", top="#8d3f3c"), plate(0, 16.8, -1.27, -1.2, -.4, .1, "#8a857d")]
    b += [plate(8.0, 8.8, 5.2, 5.9, 14.0, 16.0, "#a5614a", pattern="brick")]
    from schematy15 import streets
    from schematy33 import writer
    writer(streets(out, DATES), "ulica Wojska Polskiego", "2024-09")(
        "245844103", "Narożny dom z cegły z loggiami w ściętym rogu, ul. Wojska Polskiego 42c",
        "a corner house of red-brown brick, three storeys and an attic under a red sheet roof: its corner is cut off and holds the shop door with two loggias "
        "above, behind red-brown railings; narrow white windows in pairs, a broad first-floor glazing in a field of orange render over the shop windows, two "
        "wall dormers with gables on each street side. The rear and the lowest parts behind the parked cars are guessed.",
        [22.9735925, 53.8388096], 16.8, 15.0, colors(brick, roof, white, "#8a857d", door="#34383b"), b, cap=[5, 12, 3, 9], seen="the front, the corner and the southern side")


def yellow_row(out):
    """Nos. 42b and 42a: one front of yellow clinker over two glazed storeys, sand-coloured with blue frames in the south, anthracite beyond."""
    clinker, sand, dark, sheet, blue, black, white = "#c9a765", "#cdb999", "#45484c", "#7a4a40", "#2f539a", "#2c2e31", "#efeeea"
    pairs = [(1.95, 1.5, 10.6, 11.5, 1), (5.1, 1.4, 8.95, 10.35, 2), (7.4, 1.4, 8.95, 10.35, 2), (11.1, 1.4, 8.95, 10.35, 2), (13.8, 1.4, 8.95, 10.35, 2), (17.4, 1.4, 8.95, 10.35, 2),
             (19.9, 1.4, 8.95, 10.35, 2), (23.7, 1.4, 8.95, 10.35, 2), (26.35, 1.4, 8.95, 10.35, 2), (29.85, 1.5, 10.5, 11.4, 1), (33.85, 1.4, 8.95, 10.35, 2)]
    bays = [(.35, 2.9, 2), (3.6, 8.7, 4), (9.3, 15.0, 5), (15.7, 21.5, 5), (22.1, 27.8, 5), (28.4, 31.2, 3), (31.8, 36.1, 4)]
    peaks, change = (6.4, 12.4, 18.6, 24.9, 33.7), 15.3

    def part(a, z, back, rear, low):
        F, B, w = ((0, -1.2), (z - a, -1.2)), ((z - a, back), (0, back)), z - a
        b = [plate(0, w, -1.2, 4.5, -.5, 12.0, clinker, pattern="brick"), plate(0, w, 4.5, back, -.5, rear, clinker, pattern="brick")]
        b += [wedge(-.02, w + (.25 if z > 30 else .02), -1.75, 4.5, 11.75, 11.95, 15.2, sheet), wedge(-.02, w + (.25 if z > 30 else .02), 4.5, back + .4, rear - .25, 15.2, rear + .1, sheet), plate(0, w, -1.8, -1.72, 11.75, 11.98, "#4a3f3b")]
        for s0, s1, tone in ((max(a, 0), min(z, change), sand), (max(a, change), z, dark)):
            if s1 > s0:
                b += [on(F, s0 - a, s1 - a, .1, 8.05, tone, out=.03)]
        for s0, s1, n in bays:                                       # a bay on the party line is drawn by the house that holds most of it
            u, v = max(s0, a + .12) - a, min(s1, z - .12) - a
            if v - u < 1.2:
                continue
            n = max(1, round(n * (v - u) / (s1 - s0)))
            frame = blue if s0 < change else black
            b += glazed(F, u, v, 4.75, 7.1, frame, "#64727a", n, out=.07) + glazed(F, u, v, .15, 3.45, frame, "#53616a", n, (2.6,), out=.07) + [on(F, u - .1, v + .1, 3.65, 4.6, "#a03c3a" if s0 < change else "#d9d7d0" if s0 < 28 else "#8d9296", out=.16)]
        b += lit(F, [(s - a, *rest) for s, *rest in pairs if a + .7 < s < z - .7], white, sill="#a5854f")
        for c in peaks:
            if a + 1.6 < c < z - 1.6:
                b += dormer(F, c - a, 1.45, 11.95, 13.3, 14.4, clinker, sheet, white, [(c - a, 1.9, 12.15, 13.25, 3)], 2.6)
        b += lit(B, [(w * (k + .5) / 6, 1.2, y, y + 1.4, 2) for k in range(6) for y in ((5.6, 9.4) if low else (6.3, 9.4))], white)
        return b + [pipe(F, s - a, .1, 11.8, "#4a3a34") for s in (7.95, 14.95, 21.8) if a < s < z]

    from schematy15 import streets
    from schematy33 import writer
    put = writer(streets(out, DATES), "ulica Wojska Polskiego", "2024-09")
    b = part(0, 19.7, 12.8, 13.2, False) + [plate(.1, 19.6, 12.8, 14.8, -.4, 5.4, "#b9ab8c", top="#6d6a66")]
    put("245844098", "Dom handlowy z żółtego klinkieru z lukarnami, ul. Wojska Polskiego 42b",
        "the southern half of a long shop building: shop windows below and a glazed first floor, sand-coloured render with blue frames for three quarters of its "
        "length and anthracite panels beyond, a floor of yellow clinker with white windows in pairs above them, wall dormers with gables under a brown "
        "sheet roof whose ridge stands close behind the front. The rear is a guess.",
        [22.9737425, 53.8389459], 19.8, 14.9, colors(clinker, sheet, white, "#8a857d"), b, cap=[6, 14, 3, 9], seen="the front")
    b = part(19.7, 36.6, 12.6, 13.0, True) + [plate(.2, 16.7, 12.6, 45.0, -.4, 4.45, "#cfc9bb", top="#74777a")] + lit(((16.7, 12.6), (16.7, 45.0)), [(3.0 + 4.6 * k, 1.6, 2.6, 3.5, 2) for k in range(7)], white) + lit(((.2, 45.0), (.2, 12.6)), [(4.0 + 6.0 * k, 1.6, 2.6, 3.5, 2) for k in range(5)], white)
    b += [on(((16.9, -1.2), (16.9, 12.6)), 0, 13.8, .1, 8.05, dark, out=.03)] + [face(((16.9, -1.2), (16.9, 12.6)), [(0, 12.0), (13.8, 13.0), (5.7, 15.1)], clinker, out=.0, near=-.3, pattern="brick")]
    b = [_aside(q, .5) for q in raised(b, -.4)]                      # one eave line: the ground is measured higher here; and the plan of the map runs half a metre under the neighbour
    put("245844101", "Dom handlowy z klinkieru i grafitowych paneli z halą z tyłu, ul. Wojska Polskiego 42a",
        "the northern half of the same shop building: two glazed storeys clad in anthracite panels, yellow clinker with white windows in pairs above them, "
        "wall dormers with gables under a brown sheet roof, a blank end wall towards the wooden house; a long low hall with a flat roof runs back from it. The hall and "
        "the rear are known from the height model only, their windows are guessed.",
        [22.9738579, 53.8390905], 17.0, 45.0, colors(clinker, sheet, white, "#8a857d"), b, cap=[5, 12, 3, 9], seen="the front and the end wall at a slant")


def entries(h):
    out = []
    town, _ = writers(out, DATES, VIEW, "Street front read off Street View")

    # --- Wojska Polskiego 42c, 42b and 42a, one row of three storeys and an attic behind a parking strip. Frames: t along Wojska Polskiego from
    # the south, d into the plot; the fronts stand 1.2 m nearer to the street than the map draws them. Eaves 12 m at the front and about 13 m at
    # the back, the ridge 15.2 m only four metres behind the front (GUGiK surface model). Shop signs are left as plain bands.
    red_corner(out)
    yellow_row(out)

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
