"""Buildings that took their look from the generic recipe, read off Street View (round eleven): the gaps left along
Wojska Polskiego and the other main streets, then lesser streets nearby. The plans from the map, the eaves and ridges from
the GUGiK surface model unless the photographs plainly say otherwise; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import rail, stairs, writers
from schematy8 import BROWN, WHITE, balcony, pane, slab, view
from schematy9 import lean
from schematy10 import door, side_windows, tent
from cegla import banded_brick

DATES = {"440236448": (1900, 1935, "old house in rough render with its gable to the street, built against its brick neighbour"),
         "250098913": (1900, 1940, "ruin of an old timber house, its roof fallen in"),
         "439609718": (1950, 1980, "low house with a boarded front and a red timber deck on posts with a pergola over it"),
         "247010345": (1990, 2005, "market pavilion of white sheet on blue steel posts"),
         "1085184713": (1990, 2010, "flat-roofed block of three storeys over garages with a stair tower"),
         "245476223": (2018, 2023, "new block of red and anthracite brick with a top storey clad in dark sheet, and a white house with a gateway"),
         "247406561": (1985, 2005, "house in white siding with a front cross gable and a pergola"),
         "247406564": (1950, 1975, "timber house boarded in red with a wall dormer"),
         "247406558": (1950, 1970, "low white house under asbestos sheet with a two-storey middle"),
         "245272595": (1975, 1990, "cube of three storeys in two halves with a long balcony and a glass box on the roof"),
         "247406555": (1990, 2010, "house of dark red brick with a big front gable and a balcony in it"),
         "247406575": (1990, 2010, "white house with toothed brick surrounds to its windows under red tiles"),
         "247406573": (1930, 1960, "old timber house boarded in red, the eastern half of a pair, with a side porch"),
         "247406578": (1930, 1960, "old timber house boarded in red, the western half of a pair, with a glazed veranda"),
         "247406570": (2005, 2020, "white house with a steep dark-trimmed gable to the street and solar panels"),
         "405416260": (1920, 1955, "old dark timber house with its gable to the street under asbestos sheet"),
         "247405247": (1965, 1985, "house of two storeys in two pale colours under a hipped roof"),
         "247405251": (1990, 2010, "salmon pink house with a wide gable to the street and a balcony up outside steps"),
         "247405255": (2005, 2020, "white house of three storeys with anthracite bands and glazed balconies"),
         "247405244": (1960, 1985, "beige house with its gable to the street"),
         "247159132": (1975, 1995, "pale grey cube of two storeys over a raised ground floor with a balcony and outside steps"),
         "440236284": (1955, 1990, "low house of rough grey render grown in parts, a gable of bare silicate blocks behind"),
         "440237305": (1960, 1980, "low grey house under a hipped roof of brown sheet, number 72"),
         "440236313": (1995, 2010, "cream house with a steep gable and a porch under its own roof"),
         "440236777": (1925, 1950, "town house of bare red brick of three storeys with a balcony, Kopernika 1"),
         "440236484": (1965, 1990, "pale green workshop under a roof of one slope edged in green"),
         "1085184762": (1900, 1935, "old long timber house under rusty sheet with a cream porch, Skorupki"),
         "439609772": (1920, 1950, "old timber house boarded in pale blue under green sheet with an open porch, Rajgrodzka 87"),
         "439610225": (1990, 2005, "pale yellow house with a wall dormer under green sheet, Rajgrodzka"),
         "247405550": (1935, 1960, "grey roughcast house with its gable to the street, brown boards in the peak and a sunk porch, Szpitalna 8"),
         "439564859": (1910, 1950, "old timber house of weathered boards behind spruces, Wojska Polskiego 55a"),
         "245272561": (1975, 1995, "beige house with a flat roof and a timber office with a pergola terrace before it, Wojska Polskiego 37a")}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def on(line, s0, s1, y0, y1, color, out=.05, near=0.0, **more):
    """An upright plate on a wall of any bearing: from s0 to s1 metres along `line` (left end first, seen from outside)."""
    (ax, ad), (bx, bd) = line
    n = ((bx - ax) ** 2 + (bd - ad) ** 2) ** .5
    ux, ud = (bx - ax) / n, (bd - ad) / n
    ts = [ax + ux * s + ud * o for s in (s0, s1) for o in (near, out)]
    ds = [ad + ud * s - ux * o for s in (s0, s1) for o in (near, out)]
    return dict(dict(shape="panel", rect_m=[round(min(ts), 3), round(max(ts), 3), round(min(ds), 3), round(max(ds), 3)], from_m=round(y0, 3), to_m=round(y1, 3),
                     line_m=[[ax, ad], [bx, bd]], outline_m=[[round(s0, 3), round(y0, 3)], [round(s1, 3), round(y0, 3)], [round(s1, 3), round(y1, 3)], [round(s0, 3), round(y1, 3)]],
                     reach_m=[near, out], color=color, top=color), **more)


def window_on(line, s, w, y0, y1, frame, glass="#4d575c", out=.05, across=2):
    """A window drawn on a wall of any bearing: its frame, the glass a little behind and the bars."""
    parts = [on(line, s - w / 2 - .05, s + w / 2 + .05, y0 - .05, y1 + .05, frame, out=out, near=out - .04), on(line, s - w / 2, s + w / 2, y0, y1, glass, out=out + .02, near=out - .02)]
    return parts + [on(line, s - w / 2 + w * k / across - .03, s - w / 2 + w * k / across + .03, y0, y1, frame, out=out + .04, near=out) for k in range(1, across)]


def entries(h):
    out = []
    # --- Wojska Polskiego. Frames: t from the left as seen from the street, the front at d = 0.
    W17 = view("ulica Wojska Polskiego", "2017-09")
    town17, _ = writers(out, DATES, W17, "Street front read off Street View")

    rough, sheet22 = "#d6d2c8", "#94283a"
    b = [slab(.3, 4.2, -.03, 0, .05, .45, "#9c4a38", pattern="brick")]          # the render fallen off the foot of the wall
    b += pane(4.3, .9, 1.0, 2.4, WHITE, 2) + pane(6.6, .9, 1.0, 2.4, WHITE, 2)
    b += pane(2.7, .45, 3.9, 4.35, WHITE, 1) + pane(4.6, .7, 3.6, 4.6, WHITE, 2) + pane(6.2, .6, 3.6, 4.5, WHITE, 2)
    town17("440236448", "Stary dom w łuszczącym się tynku, szczytem do ulicy, ul. Wojska Polskiego 22",
           "an old house of one storey and an attic in rough grey-white render peeling off the brick at its foot, its wide gable "
           "to the street under a gable roof of raspberry red sheet that runs on from the roof of its brick neighbour no. 24, "
           "against which it is built: two white windows below, two smaller ones and a little square one in the gable. A long "
           "low body runs back into the yard behind a grey wire gate. Seen: the gable from the street, September 2017, at "
           "dusk; a billboard on a post before it is left out. The GUGiK model puts the ridge at only 4.5 m, but on the "
           "photograph the gable rises above the eave of no. 24 (4.5 m), so the photograph is followed; the back is a guess.",
           dict(wall=rough, side=rough, gable=rough, trim=rough, plinth="#a8a094", roof=sheet22, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#b5713f"),
           eave_m=3.6, plinth_m=.45, anchors=dict(front=[22.9766915, 53.8415673]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.25, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.3, rect_m=[0, 8.0, 0, 15.3], color=sheet22)], dormers=[]),
           blank=["left"], facades=dict(right=dict(doors=[dict(t_m=9.0, width_m=.9, height_m=2.0)], openings=[dict(at_m=a, width_m=.9, sill_m=1.0, height_m=1.3, frame=WHITE) for a in (2.5, 6.0, 12.5)])),
           blocks=b, chimneys=[dict(t_m=4.0, d_m=6.0, top_m=7.0)])

    # --- Zygmuntowska and Kwaśna, August and September 2024.
    K24 = view("ulice Zygmuntowska i Kwaśna", "2024-09")
    townk, _ = writers(out, DATES, K24, "Street front read off Street View")
    grey22, rot22 = "#6e6458", "#5a5048"
    b = [slab(3.6, 5.2, -.05, 0, .9, 2.1, "#1c1a18"), slab(6.6, 8.0, -.05, 0, .6, 2.2, "#d8d6cf"), slab(9.2, 10.5, -.05, 0, .9, 2.0, "#1c1a18")]
    b += [slab(1.0, 13.8, -.6, -.05, 2.45, 2.6, rot22), slab(8.0, 13.2, -1.2, -.2, 2.3, 2.45, rot22)]          # the fallen eave boards
    b += [dict(rect_m=[t, t + 1.6, -1.4, -.1], from_m=0, to_m=h, shape="bush", color="#4f6a34", top="#6a8a44") for t, h in ((.2, 2.2), (1.8, 2.4), (3.4, 2.0), (12.6, 1.4), (14.4, 1.2))]
    townk("250098913", "Ruina drewnianego domu z zapadniętym dachem, ul. Kwaśna 22",
          "the ruin of an old timber house of one storey: walls of dark weathered horizontal boards, grey with age, the roof "
          "fallen in and boards hanging off the eave, black holes where the windows were, a white board nailed over a door; "
          "a wild vine covering the old fence of boards to the left and nettles before it behind a wire fence. Seen: from "
          "Kwaśna, September 2024; the GUGiK surface model shows nothing standing over the outline, so the height is read off "
          "the photograph. The back is a guess.",
          dict(wall=grey22, side=grey22, gable=grey22, trim=rot22, plinth="#7a7670", roof=rot22, frame=rot22, door=rot22, glass="#1c1a18", chimney="#7a5a4a"),
          walls="timber", eave_m=2.4, plinth_m=.3, anchors=dict(front=[22.9735669, 53.8451919]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.2, parts=[dict(kind="gable", ridge="parallel", ridge_m=3.2, rect_m=[0, 16.6, 0, 10.2], color=rot22)], dormers=[]),
          blocks=b, chimneys=[])

    beige9, deck, sheet9 = "#d9cba6", "#8a3a2c", "#4a4c50"
    b = [slab(.2, 7.0, .35, .4, .3, 2.6, "#5a3424", pattern="timber")]       # the boarded front of the low part
    b += [slab(7.2, 12.2, .4, 4.4, 2.6, 5.4, beige9), slab(7.1, 12.3, .3, 4.5, 5.4, 5.55, sheet9)]  # the upper floor behind the deck
    b += pane(8.3, 1.0, 3.6, 4.8, WHITE, 2, d=.4) + pane(11.0, .9, 3.6, 4.8, WHITE, 2, d=.4)
    b += [slab(12.2, 15.8, 0, 6.9, 2.6, 5.4, beige9), slab(12.1, 15.9, -.1, 7.0, 5.4, 5.55, sheet9)] + pane(14.0, 1.0, 3.6, 4.8, WHITE, 2)
    b += [slab(7.6, 15.6, -2.6, 0, 2.75, 2.95, deck)] + [slab(t, t + .25, -2.55, -2.3, 0, 2.75, deck) for t in (7.7, 10.4, 13.0, 15.3)]
    b += [slab(7.6, 15.6, -2.62, -2.52, 2.95, 4.0, deck, pattern="timber_upright"), slab(7.55, 7.65, -2.6, 0, 2.95, 4.0, deck, pattern="timber_upright")]
    b += stairs(15.0, 15.8, 2.75, 8, deck, deep=.3, d=-2.6)
    b += [slab(t, t + .14, d, d + .14, 5.55, 6.7, deck) for t in (7.8, 15.5) for d in (-.3, 4.0)] + [slab(7.7, 15.7, -.3, -.16, 6.55, 6.7, deck), slab(7.7, 15.7, 3.9, 4.04, 6.55, 6.7, deck)]
    townk("439609718", "Dom z czerwonym drewnianym tarasem na słupach, ul. Kwaśna 9",
          "a low house with its front boarded in dark brown under a long roof of dark grey sheet sloping to the street, and on "
          "its right an upper floor in beige render with white windows fronted by a big deck of red-stained boards standing on "
          "red posts with knee braces, steps of red boards running down at its right end, and over the roof a pergola of red "
          "beams. An apple tree before the low part. Seen: from Kwaśna, September 2024; the sides and the back are guesses.",
          dict(wall=beige9, side=beige9, gable=beige9, trim=beige9, plinth="#8f8a84", roof=sheet9, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=2.6, plinth_m=.3, anchors=dict(front=[22.9750372, 53.8461772]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.8, rect_m=[0, 12.2, .4, 12.2], color=sheet9)], dormers=[]),
          facades=dict(left=side_windows(3.0, 8.0), right=dict(doors=[dict(t_m=3.0, width_m=.9, height_m=2.0)])),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=7.0, top_m=7.6)])

    # --- the centre: Targowa and Kilińskiego, September 2024.
    C24 = view("ulice Targowa i Kilińskiego", "2024-09")
    townc, _ = writers(out, DATES, C24, "Street front read off Street View")
    sheet, blue, glass = "#e4e6e6", "#2a4f9a", "#5a6870"
    b = [slab(-.02, 24.92, -.06, 0, 3.25, 3.4, blue), slab(-.02, 24.92, -.08, 0, 4.95, 5.15, blue), slab(-.02, 24.92, -.05, 0, 0, .3, blue)]
    b += [dict(rect_m=[t - .14, t + .14, -.4, -.12], from_m=0, to_m=5.4, shape="column", color="#3a66b0", top="#3a66b0") for t in (.3, 6.4, 12.5, 18.5, 24.6)]
    b += [slab(t0 + .1, t1 - .1, -.07, 0, .45, 3.1, c) for t0, t1, c in ((.6, 6.2, "#c8c4be"), (6.6, 12.3, "#c8c4be"))]       # shop windows pasted over
    b += [slab(t, t + .05, -.09, 0, .45, 3.1, "#e8e8e6") for t in (1.8, 3.0, 4.2, 5.4, 7.8, 9.0, 10.2, 11.4)]
    b += pane(14.2, 1.1, .9, 2.9, "#e8e8e6", 2, glass) + pane(16.0, 1.1, .9, 2.9, "#e8e8e6", 2, glass)
    b += pane(20.0, 2.4, .5, 3.0, "#e8e8e6", 3, glass) + pane(22.6, 1.6, .5, 3.0, "#e8e8e6", 2, glass)
    b += stairs(21.6, 24.0, .75, 3, "#9a4a3a", d=-.2, pad=1.2) + rail(21.6, 24.0, -2.2, .75, .9, "#c8ccd0", .3)
    b += stairs(-.2, 1.6, .6, 3, "#9a4a3a", d=-.1, pad=.8)
    townc("247010345", "Pawilon targowy z białej blachy na niebieskich słupach, ul. Targowa",
          "a market pavilion of one storey under a flat roof: walls of white trapezoidal sheet set in a frame of blue steel "
          "posts and blue bands under the fascia and at the foot, two bays of shop windows pasted over with posters, a bay "
          "of white sheet with two windows and a glazed bay with a door up brick steps with a steel rail. Seen: the front "
          "from Targowa, September 2024; the shop signs, posters and banners are left out; the sides and the back are guesses.",
          dict(wall=sheet, side=sheet, gable=sheet, trim=blue, plinth=blue, roof="#8a8c8e", frame="#e8e8e6", door="#e8e8e6", glass=glass, chimney="#8a8682"),
          walls="timber_upright", eave_m=5.2, plinth_m=.3, anchors=dict(front=[22.9803022, 53.8454741]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.15, parts=[dict(kind="flat", rect_m=[0, 24.9, 0, 25.1], ridge_m=5.6, color="#8a8c8e")], dormers=[]),
          facades=dict(left=dict(doors=[dict(t_m=5.0, width_m=1.2, height_m=2.3)], openings=[dict(at_m=a, width_m=1.6, sill_m=1.0, height_m=1.6, frame="#e8e8e6") for a in (10.0, 16.0)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.6, sill_m=1.0, height_m=1.6, frame="#e8e8e6") for a in (4.0, 12.0, 20.0)])),
          blocks=b, chimneys=[])

    grey8k, band, shutter = "#cfd0cc", "#7c7e7e", "#7a5a44"
    b = [slab(-.04, 8.84, -.1, 0, y, y + .35, band) for y in (2.9, 6.6, 10.3)] + [slab(-.06, .5, -.1, 0, 2.9, 11.7, band)]
    b += [slab(t - 1.0, t + 1.0, -.06, 0, .2, 2.6, shutter, pattern="timber") for t in (1.8, 4.6, 7.4)]
    b += pane(2.6, 1.5, 3.9, 5.4, "#3a3d40", 2) + pane(6.4, 1.6, 3.9, 5.4, "#3a3d40", 2) + [slab(1.85, 3.35, -.12, 0, 5.4, 5.85, "#6a6a68"), slab(5.6, 7.2, -.12, 0, 5.4, 5.85, "#6a6a68")]
    b += pane(2.6, 1.5, 7.6, 9.1, "#3a3d40", 1) + pane(6.4, 1.6, 7.6, 9.1, "#3a3d40", 2) + [slab(1.85, 3.35, -.1, 0, 7.6, 9.1, "#6a6a68", pattern="timber")]
    b += [p for y in (3.2, 5.6, 8.0, 10.4) for p in pane(10.3, .9, y, y + .8, "#3a3d40", 1, d=5.0)]
    townc("1085184713", "Szary blok na garażach z klatką schodową z boku, ul. Kilińskiego 8",
          "a flat-roofed block of three levels in pale grey render with dark grey bands along each floor and a dark grey "
          "strip up its left corner, three garages with brown roller doors at the street level, windows in anthracite frames "
          "with roller shutter boxes above them, one shutter down; to the right a narrower stair tower set back with four "
          "small windows one above another. Seen: the front over a high fence of boards from Kilińskiego, September 2024; "
          "two plaques by the windows are left out; the sides and the back are guesses.",
          dict(wall=grey8k, side=grey8k, gable=grey8k, trim=band, plinth=band, roof="#5a5a58", frame="#3a3d40", door=shutter, glass="#4d575c", chimney="#8a8682"),
          eave_m=11.7, plinth_m=.2, anchors=dict(front=[22.9826605, 53.8445780]), storeys=[], front=dict(doors=[], balconies=[]),
          cornice=dict(height_m=.3), roof=dict(overhang_m=.3, parts=[dict(kind="flat", rect_m=[0, 11.8, 0, 17.0], ridge_m=12.0, color="#5a5a58")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame="#3a3d40") for a in (4.0, 9.0, 14.0) for y in (4.0, 7.7)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame="#3a3d40") for a in (9.0, 14.0) for y in (4.0, 7.7)])),
          blocks=b, chimneys=[])

    # A new block of red and anthracite brick at the bend of Kilińskiego by Mostowa (29A on its plate), and on the same
    # outline a white house of two storeys with a gateway. Its street front is bent: the brick part runs along two
    # straight pieces, the white part along a third and a cut corner.
    red, dark, sheet29, frame29 = "#9a4434", "#3c3b3d", "#4c4f54", "#2e3134"
    A, B, C = (0.0, 5.7), (14.5, 3.3), (30.5, 0.3)
    b = []
    for line, length, darks in (((A, B), 14.7, ((0.0, .5), (4.6, 5.2), (9.6, 10.2), (14.2, 14.7))), ((B, C), 16.3, ((0, 5.4), (5.4, 5.9), (11.0, 11.5), (15.8, 16.3)))):
        b += [on(line, 0, length, 0, 6.85, red, out=.04, pattern="brick")]
        b += [on(line, s0, s1, 0, 6.85, dark, out=.07, pattern="brick") for s0, s1 in darks]
    b += [on((A, (0.8, 17.5)), 0, 11.8, 0, 6.85, red, out=.04, pattern="brick")]        # the south-eastern end wall
    for line, bays in (((A, B), (2.3, 7.2, 12.0)), ((B, C), (1.5, 3.6, 8.2, 13.6))):
        for s_ in bays:
            b += [on(line, s_ - 1.25, s_ + 1.25, .2, 6.6, dark, out=.09, pattern="brick")]
            b += window_on(line, s_, 1.8, .3, 3.2, frame29, out=.12) + window_on(line, s_, 1.4, 4.1, 6.3, frame29, out=.12)
            b += [on(line, s_ - .75, s_ + .75, 4.2, 5.1, "#1e1f20", out=.2, near=.18)]       # the French rail
    b += [on((B, C), s0, s1, 3.35, 3.6, red, out=.14, pattern="brick") for s0, s1 in ((7.3, 9.3), (12.7, 14.5))]
    upper = [[0, 5.7], [30.5, .3], [30.5, 12.1], [.8, 17.5]]
    b += [dict(shape="prism", rect_m=[0, 30.5, .3, 17.5], from_m=6.85, to_m=9.4, plan_m=upper, color=sheet29, top=sheet29, pattern="timber_upright")]
    b += [dict(shape="tent", rect_m=[0, 30.5, .3, 17.5], from_m=9.4, to_m=12.0, plan_m=upper, ridge_m=[[.4, 11.6], [30.5, 6.2]], color=sheet29, top="#45484c")]
    for s_ in (2.3, 4.8, 7.2, 9.6, 12.0, 15.9, 18.0, 20.2, 22.8, 25.3, 27.9):
        b += window_on((A, C), s_, 1.1, 7.3, 9.0, frame29, out=.06) + [on((A, C), s_ - .6, s_ + .6, 7.35, 8.2, "#1e1f20", out=.16, near=.14)]
    # the white house: two wings under steep roofs of dark tiles, one along Kilińskiego and one with the front to Mostowa, joined
    # by a cut corner. Lines run left end first, seen from outside.
    white29, low29, yel29, tile29 = "#dedee1", "#ccced5", "#e8e2c0", "#36444a"
    K_, corner_, M_ = ((30.8, 1.1), (47.5, 0.0)), ((47.5, 0.0), (52.2, 4.0)), ((52.2, 4.0), (52.9, 17.5))

    def at(line, s_, o):
        (ax, ad), (bx, bd) = line
        n = ((bx - ax) ** 2 + (bd - ad) ** 2) ** .5
        return [round(ax + (bx - ax) / n * s_ + (bd - ad) / n * o, 3), round(ad + (bd - ad) / n * s_ - (bx - ax) / n * o, 3)]

    def solid(shape, plan, y0, y1, color, **more):
        ts, ds = [q[0] for q in plan], [q[1] for q in plan]
        return dict(dict(shape=shape, rect_m=[min(ts), max(ts), min(ds), max(ds)], from_m=y0, to_m=y1, plan_m=plan, color=color, top=color), **more)

    def quad(line, s0, s1, back, out):
        return [at(line, s0, out), at(line, s1, out), at(line, s1, back), at(line, s0, back)]

    def risalit(line, s0, s1):
        """A pale yellow bay hung out from the upper floor, with its own gable, windows on two floors."""
        m = (s0 + s1) / 2
        out = [solid("prism", quad(line, s0, s1, -2.5, .5), 3.5, 8.5, yel29)]
        out += [solid("tent", quad(line, s0 - .25, s1 + .25, -4.2, .7), 8.5, 10.5, yel29, top=tile29, ridge_m=[at(line, m, .7), at(line, m, -4.2)])]
        return out + window_on(line, m, 1.5, 4.8, 6.2, frame29, out=.56) + window_on(line, m, 1.4, 7.4, 8.6, frame29, out=.56)

    b += [solid("prism", [[30.8, 1.1], [47.5, 0.0], [48.6, 9.0], [41.7, 9.4], [30.6, 10.1]], 6.85, 7.4, white29)]
    b += [solid("prism", [[47.5, 0.0], [52.2, 4.0], [52.9, 17.5], [40.7, 17.0], [41.2, 9.0]], 6.85, 7.4, white29)]
    b += [solid("tent", [[30.65, .7], [47.0, -.4], [47.0, 9.5], [30.65, 10.5]], 7.4, 12.0, white29, top=tile29, ridge_m=[[30.65, 5.6], [47.0, 5.1]])]
    b += [solid("tent", [[40.2, 17.0], [40.8, 3.5], [47.5, -.45], [49.8, 1.35], [52.6, 3.75], [53.3, 17.5]], 7.4, 12.2, white29, top=tile29, ridge_m=[[47.3, 5.1], [46.9, 17.25]])]
    for line, cuts in ((K_, ((3.4, 16.7),)), (corner_, ((0, 6.17),)), (M_, ((0, 13.5),))):
        for s0, s1 in cuts:
            b += [on(line, s0, s1, .3, 3.4, low29, out=.03)] + [on(line, s0, s1, y, y + .06, "#8e9198", out=.05) for y in (1.0, 1.9, 2.8)]
    b += [on(K_, .1, 3.3, 0, 3.1, "#2a2b2d", out=.03)]                                  # the mouth of the gateway to the yard
    b += [on(corner_, 0, 6.17, 3.4, 7.4, yel29, out=.16)] + [on(((52.9, 17.5), (40.7, 17.0)), 0, 12.21, .3, 7.4, white29, out=.12)]   # the gable has no windows
    def peak(line, s0, s1, y0, y1, color, out):
        """The upright triangle of a gable: a tent is drawn in the colour of its roof all round."""
        return dict(on(line, s0, s1, y0, y1, color, out=out, near=out - .04), outline_m=[[s0, y0], [s1, y0], [(s0 + s1) / 2, y1]])

    b += [peak(((52.9, 17.5), (40.7, 17.0)), 0, 12.21, 7.4, 12.15, white29, .02), peak(K_, 8.2, 12.9, 8.5, 10.35, yel29, .74), peak(M_, 3.15, 7.45, 8.5, 10.35, yel29, .74)]
    b += risalit(K_, 8.2, 12.9) + risalit(M_, 3.15, 7.45)
    for line, bays in ((K_, ((2.1, 1.1), (5.7, .8), (7.2, .8), (13.9, .8))), (corner_, ((2.1, 1.1), (4.2, 1.1))), (M_, ((2.3, .8), (8.9, .8), (10.4, .8)))):
        for s_, w_ in bays:
            b += window_on(line, s_, w_, 4.5, 5.85, frame29, out=.2 if line == corner_ else .08, across=2 if w_ > 1 else 1)
    for line, bays in ((K_, ((5.5, .85), (9.65, .9), (11.2, .9), (14.1, .85))), (M_, ((2.1, .8), (4.8, .8), (6.15, .8), (10.4, .7)))):
        for s_, w_ in bays:
            b += window_on(line, s_, w_, 1.35, 3.1, frame29, out=.09, across=1)
    for line, bays in ((K_, ((7.1, .7),)), (corner_, ((2.1, .1), (4.2, .1))), (M_, ((8.8, .7),))):
        for s_, sill in bays:
            b += window_on(line, s_, 1.05, sill, sill + 2.2, frame29, out=.09, across=1)
    for line, s0, s1 in ((K_, 5.9, 8.0), (M_, 7.4, 10.2)):                               # landings before the doors, with steps and rails
        b += [solid("prism", quad(line, s0, s1, 0, 1.4), 0, .7, "#9a9a96")]
        b += [solid("prism", quad(line, s1, s1 + .3 * k, .1, 1.3), 0, round(.7 - .175 * k, 3), "#9a9a96") for k in (1, 2, 3)]
        b += [on(line, s0, s1, y, y + .04, "#2f3133", near=1.33, out=1.37) for y in (1.15, 1.6)]
        b += [on(line, q, q + .04, .7, 1.6, "#2f3133", near=1.33, out=1.37) for q in (s0, (s0 + s1) / 2, s1 - .04)]
    b += [solid("prism", quad(M_, 6.9, 10.6, 0, 1.6), 3.42, 3.5, "#6f6a5c")] + [on(M_, q, q + .06, 0, 3.42, "#2f3133", near=1.5, out=1.56) for q in (7.0, 10.44)]
    b += [on(corner_, 0, 6.1, 0, .12, "#c4c0b8", out=2.0)]                               # the low terrace before the corner
    townc("245476223", "Nowa kamienica z cegły czerwonej i grafitowej, ul. Kilińskiego 29A, i biały dom frontem do Mostowej",
          "on the bend of Kilińskiego by Mostowa a new block of two storeys and a top storey: walls of red brick with piers "
          "and broad frames of anthracite brick round tall windows, shop windows below with lintels of red brick, French "
          "windows with black rails above, the top storey and the steep roof clad in dark grey standing-seam sheet with a row "
          "of French windows; the south-eastern end wall of red brick too. On the same outline, at the corner of Mostowa, a white "
          "house of two storeys and an attic with its main front to Mostowa: grey grooves along the ground floor, windows in "
          "anthracite frames, on both street fronts a pale yellow bay hung out from the upper floor with a gable of its own, a "
          "door up steps under a canopy on slim posts towards Mostowa, another door up steps and a gateway for cars towards "
          "Kilińskiego, the corner between them cut and yellow above with two glazed doors below, two steep roofs of dark tiles "
          "along the two streets and a blank white gable to the south-west. Seen: the fronts from Kilińskiego (September 2024) "
          "and Mostowa and the south-western gable (August 2024); the ridges after the GUGiK surface model; shop signs and "
          "stickers are left out; the walls to the yard are guesses.",
          dict(wall=white29, side=white29, gable=white29, trim=white29, plinth="#8a8682", roof=tile29, frame=frame29, door=frame29, glass="#4d575c", chimney="#8a8682"),
          eave_m=6.85, plinth_m=.3, anchors=dict(front=[22.9844501, 53.8466343]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=0, parts=[dict(kind="flat", rect_m=[0, 52.9, 0, 17.5], ridge_m=6.95, color=sheet29)], dormers=[]),
          blocks=b, chimneys=[])

    # --- ulica Zacisze, August 2024. Houses on the south side face north (their left is east), those on the north side face
    # south (their left is west).
    Z24 = view("ulica Zacisze", "2024-08")
    townz, _ = writers(out, DATES, Z24, "Street front read off Street View")
    brown_f, tile = "#5a3a2a", "#6a3a30"
    wsid = "#eceae2"
    b = pane(7.15, 1.3, 1.0, 2.3, brown_f, 2) + pane(7.15, 1.1, 4.0, 5.2, brown_f, 2) + pane(2.2, 1.2, 1.0, 2.3, brown_f, 2, d=2.2) + door(4.2, .9, 2.1, brown_f, d=2.2)
    b += [slab(t, t + .14, -1.8, -1.66, 0, 2.5, "#5a3a2a") for t in (9.0, 11.3)] + [slab(8.9, 11.5, -1.9, 2.1, 2.5, 2.65, "#5a3a2a")]
    b += [slab(8.9 + .4 * k, 8.98 + .4 * k, -1.9, 2.1, 2.65, 2.75, "#5a3a2a") for k in range(7)]
    townz("247406561", "Dom w białym sidingu z szczytem od ulicy i pergolą, ul. Zacisze 2",
          "a house of one storey and an attic clad in white horizontal siding under a roof of brown tiles with skylights: a "
          "bay with its own gable to the street, a window of two lights in brown frames below and one in the gable, the "
          "door with the number 2 in the side wall beside it, and to the right a pergola of brown beams over a terrace with "
          "flower boxes. Seen: from Zacisze, August 2024; the back is a guess.",
          dict(wall=wsid, side=wsid, gable=wsid, trim=brown_f, plinth="#8a8682", roof=tile, frame=brown_f, door=brown_f, glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=3.6, plinth_m=.4, anchors=dict(front=[22.9910539, 53.8492857]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.3, rect_m=[0, 11.6, 2.2, 9.2], color=tile),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=6.9, rect_m=[5.5, 8.8, 0, 5.5], color=tile)],
                    dormers=[dict(t_m=2.0, width_m=.8, height_m=.3, kind="shed", color="#3a4048", roof_color=tile), dict(t_m=10.2, width_m=.8, height_m=.3, kind="shed", color="#3a4048", roof_color=tile)]),
          facades=dict(left=side_windows(3.0, 6.5, frame=brown_f), right=side_windows(4.0, frame=brown_f)), blocks=b,
          chimneys=[dict(t_m=3.4, d_m=5.4, top_m=8.2), dict(t_m=8.6, d_m=6.4, top_m=8.2)])

    red4z, roof4z, frame4z = "#a8432e", "#6e4a3a", "#7a4a2c"
    b = pane(2.4, 1.7, 1.0, 2.3, frame4z, 3) + pane(6.4, 1.5, 1.0, 2.3, frame4z, 3) + [slab(4.4, 4.6, -.06, 0, .3, 3.2, "#8a3826")]
    townz("247406564", "Czerwony drewniany dom z lukarną ścienną, ul. Zacisze 4",
          "a timber house of one storey and an attic boarded in horizontal boards painted red, with a board standing up between "
          "the windows, two wide windows of three lights in varnished brown frames, a broad wall dormer boarded in red with "
          "a window of two lights in the middle of a roof of brown sheet, a chimney at the side. Seen: from Zacisze, August "
          "2024, partly behind shrubs; the sides and the back are guesses.",
          dict(wall=red4z, side=red4z, gable=red4z, trim="#8a3826", plinth="#8a8682", roof=roof4z, frame=frame4z, door=frame4z, glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=3.2, plinth_m=.35, anchors=dict(front=[22.9913152, 53.8492227]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.4, rect_m=[0, 9.2, 0, 9.1], color=roof4z,
                                               gable_windows=dict(count=1, width_m=.8, height_m=1.0, sill_m=4.2))],
                    dormers=[dict(t_m=4.5, width_m=3.2, height_m=1.7, kind="shed", color=red4z)]),
          facades=dict(left=dict(doors=[dict(t_m=5.0, width_m=.9, height_m=2.0)], openings=[dict(at_m=2.5, width_m=1.1, sill_m=1.0, height_m=1.3, frame=frame4z)]),
                       right=side_windows(3.0, 6.5, frame=frame4z)), blocks=b, chimneys=[dict(t_m=1.2, d_m=4.5, top_m=8.0)])

    white1, asb = "#ecebe6", "#9c9c96"
    b = [slab(3.5, 7.7, 0, 4.0, 3.2, 6.0, "#e8e2d2"), slab(3.4, 7.8, -.1, 4.1, 6.0, 6.25, "#6a4a3a")]     # the two-storey middle with a brown cornice
    b += pane(5.6, 1.1, 1.0, 2.4, WHITE, 2) + pane(4.6, 1.0, 4.0, 5.3, WHITE, 2) + pane(6.6, .6, 4.2, 5.2, WHITE, 1)
    b += pane(1.8, 1.0, 1.0, 2.3, WHITE, 2, d=1.9) + pane(9.4, 1.0, 1.0, 2.3, WHITE, 2, d=2.0)
    townz("247406558", "Biały dom pod eternitem z piętrową środkową częścią, ul. Zacisze 1",
          "a low white rendered house under a steep roof of grey corrugated asbestos sheet, its middle raised into a box of "
          "two storeys in cream render with a brown cornice and a flat top, a satellite dish on it; white windows of two lights. "
          "Seen: from Zacisze over a hedge and a wire fence, August 2024; the sides and the back are guesses.",
          dict(wall=white1, side=white1, gable=white1, trim=white1, plinth="#8a8682", roof=asb, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.2, plinth_m=.4, anchors=dict(front=[22.9913853, 53.8493360]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.1, rect_m=[0, 11.0, 1.9, 10.6], color=asb)], dormers=[]),
          facades=dict(left=dict(doors=[dict(t_m=4.0, width_m=.9, height_m=2.0)], openings=[dict(at_m=8.0, width_m=1.0, sill_m=1.0, height_m=1.2, frame=WHITE)]), right=side_windows(4.0, 8.0)),
          blocks=b, chimneys=[dict(t_m=5.0, d_m=6.0, top_m=7.8)])

    beige3, cream3, rail3 = "#d6c0a6", "#ece4d8", "#3a2a24"
    b = [slab(1.36, 7.6, -.04, 0, 5.4, 8.5, cream3)]                                         # the upper part of the left half
    b += [slab(1.0, 14.3, -1.4, 0, 3.05, 3.25, "#b8b0a4")] + rail(1.05, 14.25, -1.36, 3.25, .95, rail3, .13, ends=1.3)
    b += pane(3.1, 1.6, 4.0, 5.4, WHITE, 3) + pane(5.6, 1.1, 3.25, 5.4, WHITE, 2) + pane(9.0, 1.3, 4.0, 5.4, WHITE, 2) + pane(11.4, 1.6, 3.25, 5.4, WHITE, 2)
    b += pane(10.0, .8, 6.3, 7.0, WHITE, 1)
    b += pane(3.2, 1.5, 1.0, 2.4, WHITE, 2) + pane(5.6, 1.0, 1.0, 2.4, WHITE, 1) + pane(9.0, 1.1, 1.0, 2.4, WHITE, 2) + door(10.9, .9, 2.2, BROWN, y=.6)
    b += [lean(11.6, 14.0, -1.6, 0, 1.7, 2.6, "#f0d8d8")]                                    # the pink awning over the terrace
    b += [slab(1.4, 4.6, -1.6, 0, 0, .8, "#c8b8a8"), slab(1.4, 4.6, -1.6, -1.4, .8, 1.2, "#5a3a2a")] + stairs(6.6, 8.6, .8, 4, "#b06048", d=-.1)
    b += [dict(shape="box", rect_m=[5.6, 9.2, 3.5, 7.0], from_m=9.3, to_m=10.6, color="#7a8a90", top="#5a5a58")]   # the glass box on the roof
    townz("245272595", "Kostka w dwóch połówkach z długim balkonem i szklaną nadbudówką, ul. Zacisze 3",
          "a cube of three storeys in two halves, beige render below and pale cream above on the left, under a low hipped "
          "roof of dark sheet with a little glazed box on top; across the whole front a long balcony on a slab with a dark "
          "iron railing, white windows, a terrace with flower boxes on the left, steps of red tiles in the middle and a pink "
          "awning over the terrace on the right. Seen: from Zacisze, August 2024; the sides and the back are guesses.",
          dict(wall=beige3, side=beige3, gable=beige3, trim=beige3, plinth="#a8a098", roof="#4a4a4a", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a8682"),
          eave_m=8.5, plinth_m=.6, anchors=dict(front=[22.9918260, 53.8492908]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.4, rect_m=[0, 15.1, 0, 11.5], color="#4a4a4a")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (3.0, 8.0) for y in (1.0, 4.0, 6.6)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (3.0, 8.0) for y in (1.0, 4.0, 6.6)])),
          blocks=b, chimneys=[dict(t_m=3.0, d_m=6.0, top_m=10.3)])

    brick6, tile6, rail6 = "#8a3a2e", "#7a2e28", "#2a2624"
    b = pane(3.0, 1.0, 1.0, 2.3, WHITE, 2) + door(5.0, 1.0, 2.2, "#8a4a2a", y=.3) + pane(9.2, 1.3, 1.0, 2.3, WHITE, 2) + pane(11.6, 1.0, 1.0, 2.3, WHITE, 2)
    b += [slab(7.6, 12.6, -1.0, 0, 3.4, 3.6, "#8a8682")] + rail(7.65, 12.55, -.96, 3.6, .95, rail6, .14, ends=.9)
    b += pane(9.0, 1.0, 3.6, 5.8, WHITE, 2) + pane(11.2, .9, 4.0, 5.5, WHITE, 2) + pane(10.1, .7, 6.6, 7.3, WHITE, 1)
    townz("247406555", "Dom z ciemnoczerwonej cegły z dużym szczytem i balkonem, ul. Zacisze 6",
          "a house of dark red brick under a roof of red-brown tiles with skylights: a lower wing with a window and a wooden "
          "door under a little round window on the left, and on the right a big gable to the street with a balcony on a dark "
          "railing at the attic floor, a French window and a little window in the peak. Seen: from Zacisze, August 2024, "
          "behind a fence of dark slats; the sides and the back are guesses.",
          dict(wall=brick6, side=brick6, gable=brick6, trim=brick6, plinth="#6a6460", roof=tile6, frame=WHITE, door="#8a4a2a", glass="#4d5a62", chimney=brick6),
          walls="brick", eave_m=3.4, plinth_m=.4, anchors=dict(front=[22.9916046, 53.8491701]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.2, rect_m=[0, 13.0, 0, 11.6], color=tile6),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=8.8, rect_m=[7.2, 13.0, 0, 9.0], color=tile6)],
                    dormers=[dict(t_m=2.0, width_m=.8, height_m=.3, kind="shed", color="#3a4048", roof_color=tile6), dict(t_m=4.6, width_m=.8, height_m=.3, kind="shed", color="#3a4048", roof_color=tile6)]),
          facades=dict(left=side_windows(3.0, 9.0), right=side_windows(4.0, 9.0, 14.0)), blocks=b, chimneys=[dict(t_m=4.0, d_m=6.0, top_m=9.0)])

    white6a, quoin = "#ece6da", "#a84a36"
    b = []
    for t, h_ in ((2.0, 1.3), (4.2, 2.1), (6.3, 1.3)):
        y0 = 1.0 if h_ < 2 else .3
        b += [slab(t - .85 + .16 * (k % 2), t + .85 - .16 * (k % 2), -.05, 0, y0 - .2 + .22 * k, y0 - .02 + .22 * k, quoin, pattern="brick") for k in range(int((h_ + .4) / .22) + 1)]
        b += pane(t, .9, y0, y0 + h_, WHITE, 2) if h_ < 2 else door(t, .9, h_, "#8a4a2a", y=y0)
    b += [slab(.5, 7.8, -1.0, -.6, 0, .7, "#9a5040", pattern="brick")]
    townz("247406575", "Biały dom z ceglanymi obramieniami okien, ul. Zacisze 6a",
          "a white rendered house of one storey and an attic under a roof of red-brown tiles with a skylight, its gable "
          "windows and the windows and door of the front framed in toothed surrounds of red brick, a low brick planter before "
          "it. Seen: from Zacisze, August 2024; the sides and the back are guesses.",
          dict(wall=white6a, side=white6a, gable=white6a, trim=white6a, plinth="#8a8682", roof=tile6, frame=WHITE, door="#8a4a2a", glass="#4d5a62", chimney=quoin),
          eave_m=3.3, plinth_m=.4, anchors=dict(front=[22.9917577, 53.8491438]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.1, rect_m=[0, 8.4, 0, 11.6], color=tile6,
                                               gable_windows=dict(count=2, width_m=.6, height_m=.8, sill_m=4.0))],
                    dormers=[dict(t_m=4.2, width_m=.8, height_m=.3, kind="shed", color="#3a4048", roof_color=tile6)]),
          facades=dict(left=side_windows(3.0, 8.0), right=side_windows(4.0, 9.0)), blocks=b, chimneys=[dict(t_m=2.0, d_m=7.0, top_m=8.0)])

    red8, sheet8 = "#a4402c", "#8e9294"
    b = [slab(4.62, 7.2, -.02, 2.2, 0, .9, red8, pattern="timber"), slab(4.62, 7.2, -.03, 0, .9, 2.5, "#f2f0ea")]
    b += [slab(4.62 + .43 * k, 4.62 + .43 * k + .35, -.06, 0, 1.0, 2.4, "#4d5a62") for k in range(6)]
    b += [slab(-.02, 7.22, -.04, 2.25, 0, .5, "#a6aaac")]
    town_pair = dict(walls="timber", plinth_m=.5, storeys=[], front=dict(doors=[], balconies=[]))
    townz("247406578", "Stary drewniany dom z przeszkloną werandą, ul. Zacisze 8a",
          "the western half of an old pair of timber houses of one storey, boarded in horizontal boards painted red on a plinth "
          "of grey corrugated sheet, under one long roof of grey sheet with two chimneys; before the front a glazed veranda "
          "with a row of white windows over red boards. Seen: from Zacisze, August 2024; the back is a guess.",
          dict(wall=red8, side=red8, gable=red8, trim="#7a3020", plinth="#a6aaac", roof=sheet8, frame=WHITE, door="#6a3a2a", glass="#4d5a62", chimney="#9a8a80"),
          eave_m=2.6, anchors=dict(front=[22.9921916, 53.8491039]),
          roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=6.1, rect_m=[0, 14.3, 0, 10.3], color=sheet8)], dormers=[]),
          blank=["right"], facades=dict(left=side_windows(3.0, 7.0)), blocks=b + pane(2.2, 1.1, 1.0, 2.2, WHITE, 2, d=2.3), chimneys=[dict(t_m=3.0, d_m=5.0, top_m=7.0)], **town_pair)
    b = [slab(-.02, 2.7, -.02, 2.2, 0, .9, red8, pattern="timber"), slab(-.02, 2.7, -.03, 0, .9, 2.5, "#f2f0ea")]
    b += [slab(.1 + .43 * k, .1 + .43 * k + .35, -.06, 0, 1.0, 2.4, "#4d5a62") for k in range(6)]
    b += [slab(-.02, 7.12, -.04, 2.25, 0, .5, "#a6aaac")] + door(3.6, .9, 2.0, "#6a3a2a", d=2.2, y=.4) + pane(5.8, .9, 1.0, 2.2, WHITE, 2, d=2.2)
    townz("247406573", "Stary drewniany dom z gankiem z boku, ul. Zacisze 8",
          "the eastern half of an old pair of timber houses of one storey boarded in red, the end of the glazed veranda, a "
          "door in a dark porch and a white window; the roof of grey sheet runs on from the other half. Seen: from Zacisze, "
          "August 2024; the back is a guess.",
          dict(wall=red8, side=red8, gable=red8, trim="#7a3020", plinth="#a6aaac", roof=sheet8, frame=WHITE, door="#6a3a2a", glass="#4d5a62", chimney="#9a8a80"),
          eave_m=2.6, anchors=dict(front=[22.9920870, 53.8491207]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.1, rect_m=[0, 7.1, 2.2, 10.35], color=sheet8)], dormers=[]),
          blank=["left"], facades=dict(right=side_windows(3.0, 7.0)), blocks=b, chimneys=[dict(t_m=4.0, d_m=5.0, top_m=7.0)], **town_pair)

    white10, trim10 = "#f0eee8", "#2e2c2c"
    b = [slab(5.0, 11.0, -.08, 0, 3.0, 3.2, trim10)] + pane(8.0, 2.6, 3.5, 5.6, trim10, 3) + pane(8.0, 2.0, .6, 2.4, trim10, 2)
    b += [slab(10.0 + 1.05 * k, 10.95 + 1.05 * k, 2.0 + 1.7 * j, 3.6 + 1.7 * j, 6.0 - .9 * j, 6.05 - .9 * j, "#1e2a44") for k in range(3) for j in range(2)]
    townz("247406570", "Biały dom ze stromym szczytem w ciemnej obwódce, ul. Zacisze 10",
          "a white house with a steep gable to the street edged in dark boards, a big window of three lights in the gable and "
          "solar panels on the roof of dark sheet. Seen: only the top over a tall hedge of thujas on a brick wall, August 2024; "
          "the lower walls, the sides and the back are guesses.",
          dict(wall=white10, side=white10, gable=white10, trim=trim10, plinth="#8a8682", roof="#3a3a3c", frame=trim10, door=trim10, glass="#4d575c", chimney="#8a8682"),
          eave_m=3.0, plinth_m=.4, anchors=dict(front=[22.9926870, 53.8489080]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.4, rect_m=[4.8, 11.2, 0, 13.7], color="#3a3a3c"),
                                          dict(kind="gable", ridge="parallel", ridge_m=6.2, rect_m=[0, 16.9, 7.0, 13.7], color="#3a3a3c"),
                                          dict(kind="gable", ridge="parallel", ridge_m=6.2, rect_m=[11.0, 16.9, .9, 8.5], color="#3a3a3c")], dormers=[]),
          blocks=b, chimneys=[])

    brown60, asb60 = "#5a4030", "#9a9a94"
    b = [slab(-.02, 5.12, -.03, 0, 2.9, 4.3, "#4a3426", pattern="timber_upright")] + pane(2.4, 1.3, 1.0, 2.2, "#c08070", 3)
    townz("405416260", "Stary ciemny drewniany dom szczytem do ulicy, ul. Zacisze",
          "an old timber house of one storey with its gable to the street: walls of dark brown horizontal boards, the gable "
          "boarded upright, a window of three lights in pink frames, a roof of grey corrugated asbestos sheet running far back "
          "into the plot. Seen: from Zacisze, August 2024; the sides and the back are guesses.",
          dict(wall=brown60, side=brown60, gable="#4a3426", trim=brown60, plinth="#7a7670", roof=asb60, frame="#c08070", door="#3a2a20", glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=2.9, plinth_m=.3, anchors=dict(front=[22.9924556, 53.8491528]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=4.6, rect_m=[0, 5.1, 0, 11.5], color=asb60)], dormers=[]),
          facades=dict(left=dict(doors=[dict(t_m=5.0, width_m=.9, height_m=2.0)], openings=[dict(at_m=8.5, width_m=.9, sill_m=1.0, height_m=1.1, frame="#c08070")]), right=side_windows(4.0, 8.5, frame="#c08070")),
          blocks=b, chimneys=[dict(t_m=2.5, d_m=6.0, top_m=5.4)])

    # --- ulica Szpitalna, August 2024: the houses face north-west.
    S24 = view("ulica Szpitalna", "2024-08")
    towns, _ = writers(out, DATES, S24, "Street front read off Street View")
    pale6, yel6, roof6s = "#e4e0d4", "#e4d8b0", "#5a4038"
    b = [slab(-.02, 8.02, -.04, 0, 3.1, 6.2, yel6)] + pane(4.6, 1.3, 3.9, 5.2, WHITE, 2) + pane(4.3, 1.2, 1.0, 2.2, WHITE, 2)
    towns("247405247", "Piętrowy dom w dwóch jasnych kolorach, ul. Szpitalna 6",
          "a house of two storeys under a hipped roof of dark brown sheet, the ground floor in pale grey render and the upper "
          "floor in pale yellow, white windows of two lights. Seen: from Szpitalna over a hedge, August 2024; the GUGiK model "
          "reads the spruces beside it, so the eave is read off the photograph; the sides and the back are guesses.",
          dict(wall=pale6, side=pale6, gable=pale6, trim=pale6, plinth="#9a958c", roof=roof6s, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a8682"),
          eave_m=6.2, plinth_m=.5, anchors=dict(front=[22.9906624, 53.8490952]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.6, rect_m=[0, 8.0, 0, 8.1], color=roof6s)], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.2, frame=WHITE) for a in (2.5, 6.0) for y in (1.0, 4.0)]),
                       right=dict(doors=[dict(t_m=5.0, width_m=1.0, height_m=2.1, steps=3)], openings=[dict(at_m=2.5, width_m=1.1, sill_m=4.0, height_m=1.2, frame=WHITE)])),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=4.0, top_m=9.4)])

    pink6a, dark6a = "#d8907a", "#3a3a3c"
    b = pane(1.6, 1.0, 1.0, 2.3, WHITE, 2) + pane(5.0, 1.1, 1.0, 2.3, WHITE, 2) + pane(1.6, 1.0, 4.0, 5.3, WHITE, 2) + pane(5.0, 1.1, 4.0, 5.3, WHITE, 2)
    b += pane(8.4, 1.2, 4.0, 5.3, WHITE, 2) + door(10.8, .9, 2.2, WHITE, y=3.0) + pane(8.4, 1.2, 1.0, 2.3, WHITE, 2) + pane(5.6, .6, 6.8, 7.6, WHITE, 1) + pane(7.2, .6, 6.8, 7.6, WHITE, 1)
    b += [slab(9.6, 12.8, -1.3, 0, 2.85, 3.0, "#8a8682")] + rail(9.65, 12.75, -1.26, 3.0, .95, "#2f3133", .14, ends=1.2)
    b += [slab(t, t + .1, -1.25, -1.15, 0, 2.85, "#2f3133") for t in (9.7, 12.6)] + stairs(11.4, 12.6, 2.85, 9, "#9a4a3a", deep=.28, d=-1.3)
    b += [slab(-.02, 12.72, -.04, 0, 0, .7, "#9a4a3a", pattern="brick")]
    towns("247405251", "Łososiowy dom z szerokim szczytem i balkonem na schodach, ul. Szpitalna 6a",
          "a house of two storeys and an attic in salmon pink render on a plinth of red brick, its wide gable to the street "
          "under a steep roof of dark grey tiles; white windows, two small ones in the peak, and on the right a balcony on two "
          "steel posts with a dark railing reached by outside steps of red tiles. Seen: from Szpitalna, August 2024; the GUGiK "
          "model reads the trees, so the eave is read off the photograph; the sides and the back are guesses.",
          dict(wall=pink6a, side=pink6a, gable=pink6a, trim=pink6a, plinth="#9a4a3a", roof=dark6a, frame=WHITE, door=WHITE, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=5.9, plinth_m=.7, anchors=dict(front=[22.9904255, 53.8489474]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.2, rect_m=[0, 12.7, 0, 9.8], color=dark6a)], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.5, 7.0) for y in (1.0, 4.0)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.5, 7.0) for y in (1.0, 4.0)])),
          blocks=b, chimneys=[dict(t_m=3.0, d_m=6.0, top_m=10.6)])

    white2s, band2 = "#ecece8", "#5a5c60"
    b = [slab(-.02, 9.02, -.06, 0, y, y + .5, band2) for y in (3.0, 5.8)] + [slab(-.02, 2.2, -.06, 0, .3, 2.6, band2)]
    b += pane(3.0, .9, 1.0, 2.4, band2, 1) + pane(5.6, 1.8, .6, 2.6, band2, 2) + pane(2.6, .9, 3.9, 5.3, band2, 1) + pane(5.6, 1.6, 3.9, 5.3, band2, 2) + pane(5.2, 1.4, 6.5, 7.6, band2, 2)
    for y in (2.9, 5.7):                                                    # the glazed balconies stacked at the right corner
        b += [slab(7.6, 9.6, -1.2, 0, y, y + .15, "#d8d8d4"), slab(7.6, 9.6, -1.24, -1.18, y + .15, y + 1.1, "#8a9aa4")]
    b += [dict(shape="box", rect_m=[6.6, 9.0, 3.0, 6.0], from_m=9.0, to_m=10.2, color="#8a9aa4", top=band2)]
    towns("247405255", "Biały dom z grafitowymi pasami i przeszklonymi balkonami, ul. Szpitalna 2",
          "a house of three storeys in white render with broad anthracite bands across the front and up its left corner, "
          "windows in anthracite frames, a low hipped roof of dark grey sheet, glazed balconies stacked at the right corner and "
          "a little glazed room on the roof above them. Seen: from Szpitalna, August 2024; the sides and the back are guesses.",
          dict(wall=white2s, side=white2s, gable=white2s, trim=band2, plinth=band2, roof="#46484c", frame=band2, door=band2, glass="#4d575c", chimney="#8a8682"),
          eave_m=8.4, plinth_m=.3, anchors=dict(front=[22.9892654, 53.8482371]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.8, rect_m=[0, 9.0, 0, 10.7], color="#46484c")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.3, frame=band2) for a in (3.0, 7.5) for y in (1.0, 3.9, 6.5)]),
                       right=dict(doors=[dict(t_m=7.5, width_m=1.0, height_m=2.2, steps=2)], openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.3, frame=band2) for a in (3.5,) for y in (1.0, 3.9, 6.5)])),
          blocks=b, chimneys=[])

    beige4s, roof4s = "#cdb898", "#8a4434"
    b = pane(5.9, 1.2, 4.0, 5.1, WHITE, 2) + pane(3.6, .5, 4.4, 5.1, WHITE, 1) + pane(4.0, 1.2, 1.0, 2.3, WHITE, 2) + pane(6.6, 1.0, 1.0, 2.3, WHITE, 2)
    towns("247405244", "Beżowy dom szczytem do ulicy, ul. Szpitalna 4",
          "a house of one storey and a high attic in beige render with its gable to the street under a roof of red-brown "
          "tiles, white windows, a small round-headed window and a window of two lights in the gable; behind a fence of brown "
          "bars and a garden. Seen: from Szpitalna, August 2024; the ground floor behind shrubs, the sides and the back are guesses.",
          dict(wall=beige4s, side=beige4s, gable=beige4s, trim=beige4s, plinth="#9a958c", roof=roof4s, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=4.2, plinth_m=.5, anchors=dict(front=[22.9895738, 53.8483597]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=7.7, rect_m=[0, 8.1, 0, 12.6], color=roof4s)], dormers=[]),
          facades=dict(left=dict(doors=[dict(t_m=6.0, width_m=.9, height_m=2.1, steps=2)], openings=[dict(at_m=a, width_m=1.1, sill_m=1.0, height_m=1.3, frame=WHITE) for a in (3.0, 9.5)]),
                       right=side_windows(3.0, 7.0, 10.5)), blocks=b, chimneys=[dict(t_m=4.0, d_m=7.0, top_m=8.4)])

    # --- Borki 2, seen from Borki across the garden, October 2023: the front faces west.
    B23 = view("ulica Borki", "2023-10")
    townb, _ = writers(out, DATES, B23, "Street front read off Street View")
    grey2b = "#dcdcd6"
    b = [slab(5.0, 9.5, -.3, 0, 0, 7.4, grey2b)] + [slab(-.02, 5.0, -.04, 0, y, y + .04, "#b8b8b2") for y in (.4, .8, 1.2)]
    b += pane(2.4, 1.4, 1.9, 3.3, WHITE, 2) + pane(2.4, 1.4, 4.6, 6.0, WHITE, 2) + pane(7.2, 1.3, 1.9, 3.5, WHITE, 2, d=-.3) + pane(7.2, 1.3, 4.5, 6.6, WHITE, 2, d=-.3)
    b += [slab(5.6, 9.2, -1.3, -.3, 4.2, 4.35, "#c8c8c2")] + rail(5.65, 9.15, -1.26, 4.35, .9, "#f0f0ec", .12, ends=.95)
    b += [slab(5.6, 9.2, -1.6, -.3, 0, 1.6, "#b0aca4")] + stairs(3.8, 5.6, 1.6, 6, "#b0aca4", deep=.3, d=-.3) + rail(5.6, 9.2, -1.6, 1.6, .9, "#f0f0ec", .14)
    townb("247159132", "Jasnoszara kostka z balkonem i schodami, ul. Borki 2",
          "a cube of two storeys over a raised ground floor in pale grey render with grooves along its foot, under a low "
          "hipped roof of dark grey sheet; the right half of the front stands a little forward with a balcony on a white "
          "ornamental railing and below it a terrace up outside steps with a white rail; white windows of two lights, the "
          "number 2 on the wall. Seen: from Borki across the garden, October 2023; the GUGiK top reads a spruce beside it; the "
          "sides and the back are guesses.",
          dict(wall=grey2b, side=grey2b, gable=grey2b, trim=grey2b, plinth="#b8b8b2", roof="#4a4c50", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a8682"),
          eave_m=7.4, plinth_m=1.2, anchors=dict(front=[22.9706284, 53.8510455]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.6, rect_m=[0, 9.5, 0, 11.5], color="#4a4c50")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (3.0, 8.0) for y in (1.9, 4.6)]),
                       right=dict(doors=[dict(t_m=6.0, width_m=1.0, height_m=2.2, steps=4)], openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (3.0, 9.0) for y in (1.9, 4.6)])),
          blocks=b, chimneys=[dict(t_m=3.0, d_m=5.0, top_m=10.4), dict(t_m=7.0, d_m=6.0, top_m=10.4)])

    # --- Jarosława Dąbrowskiego by no. 15, August 2024: a house grown in parts, the front faces north-west.
    D24 = view("ulica Jarosława Dąbrowskiego", "2024-08")
    townd, _ = writers(out, DATES, D24, "Street front read off Street View")
    rough15, sil15, sheet15 = "#b2b0a8", "#d2cec2", "#6a3a30"
    b = pane(1.6, .9, 1.1, 2.3, WHITE, 2) + pane(7.4, 1.1, 1.1, 2.3, WHITE, 2, d=2.0) + pane(11.6, 1.1, 1.1, 2.3, WHITE, 2, d=6.2)
    b += [slab(5.6, 5.75, -.15, 0, 0, 2.9, "#8a4a3a")]                                     # the brown downpipe
    b += [slab(5.8, 15.3, 1.85, 2.05, 2.9, 3.15, sheet15), slab(-.05, 5.85, -.15, 0, 2.75, 2.95, sheet15)]
    b += [slab(6.6, 12.4, 6.1, 6.2, 4.4, 6.5, sil15, pattern="brick")]
    townd("440236284", "Niski szary dom dobudowywany po kawałku, ul. Jarosława Dąbrowskiego",
          "a low house of one storey in rough grey render, grown in parts that step back from the street, each under its own "
          "flat roof edged in brown sheet, white windows and a brown downpipe; behind them a taller part with a gable of bare "
          "silicate blocks under a dark roof and a chimney. Seen: from Dąbrowskiego over a wire fence, August 2024; the back "
          "is a guess.",
          dict(wall=rough15, side=rough15, gable=sil15, trim=rough15, plinth="#9a958c", roof="#4a4a4a", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=4.4, plinth_m=.3, anchors=dict(front=[22.9757949, 53.8498467]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.2, parts=[dict(kind="flat", rect_m=[0, 5.8, 0, 6.2], eave_m=2.9, ridge_m=3.0, color="#5a5450"),
                                          dict(kind="flat", rect_m=[5.8, 15.3, 2.0, 6.2], eave_m=3.0, ridge_m=3.1, color="#5a5450"),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=6.8, rect_m=[6.4, 12.6, 6.2, 11.2], color="#4a4a4a"),
                                          dict(kind="flat", rect_m=[3.2, 6.4, 6.2, 11.2], ridge_m=4.5, color="#5a5450"),
                                          dict(kind="flat", rect_m=[12.6, 15.3, 6.2, 11.1], ridge_m=4.5, color="#5a5450")], dormers=[]),
          facades=dict(left=dict(doors=[dict(t_m=3.0, width_m=.9, height_m=2.0)]), right=side_windows(3.0, 8.5)),
          blocks=b, chimneys=[dict(t_m=8.0, d_m=8.6, top_m=7.4)])

    # --- ulica Wiejska by no. 72, August 2024: the houses face west.
    W24 = view("ulica Wiejska", "2024-08")
    townw, _ = writers(out, DATES, W24, "Street front read off Street View")
    grey72, sheet72 = "#cfcdc6", "#8a4a32"
    b = pane(2.6, 1.3, 1.0, 2.3, WHITE, 2) + pane(7.8, 1.3, 1.0, 2.3, WHITE, 2) + [slab(4.5, 4.9, -.2, 0, 2.2, 2.6, "#4a3a30")]
    townw("440237305", "Niski szary dom pod brązową blachą, ul. Wiejska 72",
          "a low house of one storey in pale grey render under a hipped roof of brown sheet laid in long seams, a chimney of "
          "red brick, two white windows of two lights, a lamp between them and the number 72 by the right one; before it a "
          "fence of rough split planks between posts of grey stone blocks. Seen: from Wiejska, August 2024; the sides and the "
          "back are guesses.",
          dict(wall=grey72, side=grey72, gable=grey72, trim=grey72, plinth="#9a958c", roof=sheet72, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#a04a32"),
          eave_m=3.0, plinth_m=.5, anchors=dict(front=[22.9694827, 53.8500457]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=5.7, rect_m=[0, 10.7, 0, 8.9], color=sheet72)], dormers=[]),
          facades=dict(left=dict(doors=[dict(t_m=7.0, width_m=.9, height_m=2.0, steps=2)]), right=side_windows(3.0)),
          blocks=b, chimneys=[dict(t_m=6.4, d_m=3.6, top_m=6.6)])

    cream70, tile70 = "#e6d6b8", "#5a3428"
    b = pane(5.65, .9, 5.0, 5.9, WHITE, 2, d=1.8) + pane(3.5, .8, 5.0, 5.9, WHITE, 2, d=1.8) + pane(7.8, .9, 1.0, 2.3, WHITE, 2, d=1.8)
    b += door(5.65, 1.2, 2.2, WHITE, y=.4) + [slab(4.3, 4.5, -.04, 0, .4, 2.5, "#c06048"), slab(6.8, 7.0, -.04, 0, .4, 2.5, "#c06048")]
    b += pane(.9, 1.0, 1.0, 2.3, WHITE, 2, d=4.9)
    townw("440236313", "Kremowy dom ze stromym szczytem i gankiem, ul. Wiejska",
          "a house of one storey and an attic in cream render with a steep gable to the street under a roof of dark brown "
          "tiles, two little windows in the gable, a porch before the door under its own roof on posts of red brick, and on the "
          "left a lower wing set back. Seen: from Wiejska over a gate, August 2024; the sides and the back are guesses.",
          dict(wall=cream70, side=WHITE, gable=cream70, trim=cream70, plinth="#9a958c", roof=tile70, frame=WHITE, door=WHITE, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.2, plinth_m=.4, anchors=dict(front=[22.9695481, 53.8501891]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=7.2, rect_m=[2.0, 9.0, 1.8, 10.4], color=tile70),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=3.6, rect_m=[4.3, 7.0, 0, 1.8], eave_m=2.6, color=tile70),
                                          dict(kind="gable", ridge="parallel", ridge_m=5.0, rect_m=[0, 2.0, 4.9, 10.4], color=tile70)], dormers=[]),
          facades=dict(left=side_windows(5.0, 8.0), right=side_windows(4.0, 8.0)), blocks=b, chimneys=[dict(t_m=6.0, d_m=7.0, top_m=7.8)])

    # --- Kopernika 1 by the market square, September 2024: the front faces south-east.
    K24 = view("ulica Mikołaja Kopernika", "2024-09")
    townk1, _ = writers(out, DATES, K24, "Street front read off Street View")
    brick1, rail1 = "#a85a44", "#3a2a24"
    b = []
    for a, w_ in ((1.7, 1.5), (4.2, 1.1), (6.3, 1.1), (9.3, 1.5)):
        b += pane(a, w_, 3.8, 5.4, WHITE, 2) + [slab(a - w_ / 2 - .1, a + w_ / 2 + .1, -.06, 0, 5.4, 5.7, "#984c38", pattern="brick")]
    for a in (1.3, 3.5, 5.5, 7.6, 9.6):
        b += pane(a, .7, 6.9, 7.5, WHITE, 1)
    b += [slab(3.3, 7.2, -.9, 0, 3.6, 3.75, "#6a5a50")] + rail(3.35, 7.15, -.86, 3.75, .9, rail1, .14, ends=.8)
    b += pane(2.0, 1.8, .9, 2.8, "#6a2a20", 3) + door(5.0, 1.1, 2.6, WHITE, y=.15) + door(6.6, .9, 2.4, WHITE, y=.15) + pane(8.8, 1.7, .9, 2.8, WHITE, 2)
    b += [slab(-.02, 11.22, -.1, 0, 7.9, 8.4, "#984c38", pattern="brick")]
    townk1("440236777", "Kamienica z gołej czerwonej cegły z balkonem, ul. Kopernika 1",
          "a town house of three storeys in bare red brick on a plinth of red brick: shop windows and two white doors below, "
          "four windows on the first floor under brick lintels with a balcony on a dark iron railing in the middle, five small "
          "windows under the stepped cornice and a flat roof behind it with two chimneys. Seen: from Kopernika, September 2024; "
          "the shop lettering is left out; the sides and the back are guesses.",
          dict(wall=brick1, side=brick1, gable=brick1, trim=brick1, plinth="#8a3a2e", roof="#4a4a4a", frame=WHITE, door=WHITE, glass="#4d5a62", chimney=brick1),
          walls="brick", eave_m=8.3, plinth_m=.15, anchors=dict(front=[22.9763935, 53.8445556]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=0, parts=[dict(kind="flat", rect_m=[0, 11.2, 0, 6.0], ridge_m=8.6, color="#4a4a4a")], dormers=[]),
          blank=["left"], facades=dict(right=dict(openings=[dict(at_m=3.0, width_m=1.0, sill_m=y, height_m=1.3, frame=WHITE) for y in (3.8, 6.9)])),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=3.0, top_m=9.6), dict(t_m=6.8, d_m=3.0, top_m=9.6)])

    # --- Kilińskiego by no. 21, September 2024: a workshop end-on to the street, its front faces north-west.
    K24b = view("ulica Jana Kilińskiego", "2024-09")
    townk2, _ = writers(out, DATES, K24b, "Street front read off Street View")
    mint, green = "#b6c4be", "#3e6a4a"
    b = [slab(-.02, 5.12, -.03, 0, 1.3, 1.9, "#a8b8b2")]
    b += [dict(shape="tent", rect_m=[-.3, 5.4, -.3, 11.3], from_m=3.6, to_m=5.0, plan_m=[[-.3, -.3], [5.4, -.3], [5.4, 11.3], [-.3, 11.3]],
               ridge_m=[[-.3, -.3], [-.3, 11.3]], color=green, top=green)]
    b += [slab(-.3, 5.4, -.35, -.25, 3.5, 3.65, green)]
    townk2("440236484", "Jasnozielony warsztat pod jednospadowym dachem, ul. Kilińskiego",
          "a low workshop end-on to the street, its blank walls in pale green render with a darker band, under a roof of one "
          "slope falling to the right edged in green sheet; a gate of iron bars beside it. Seen: from Kilińskiego, September "
          "2024; the far side and the back are guesses.",
          dict(wall=mint, side=mint, gable=mint, trim=green, plinth="#8a9690", roof=green, frame=WHITE, door="#4a5450", glass="#4d5a62", chimney="#a04a32"),
          eave_m=3.6, plinth_m=.2, anchors=dict(front=[22.9843070, 53.8457532]), storeys=[], front=dict(doors=[], balconies=[], plain=True),
          roof=dict(overhang_m=0, parts=[dict(kind="flat", rect_m=[0, 5.1, 0, 11.0], ridge_m=3.65, color=green)], dormers=[]),
          blank=["left"], facades=dict(right=dict(doors=[dict(t_m=4.0, width_m=1.0, height_m=2.1)], openings=[dict(at_m=8.0, width_m=1.0, sill_m=1.2, height_m=1.0, frame=WHITE)])),
          blocks=b, chimneys=[])

    # --- Skorupki by no. 11, September 2017 (the only drive past): the front faces north-west.
    SK17 = view("ulica Księdza Ignacego Skorupki", "2017-09")
    townsk, _ = writers(out, DATES, SK17, "Street front read off Street View")
    grey_b, rust, red_b, cream_p = "#c4c6c2", "#7a4a34", "#9a4a34", "#ece0b0"
    b = [slab(-.02, 5.6, -.03, 0, 0, 2.6, red_b, pattern="timber")] + pane(2.6, 1.0, .9, 2.0, WHITE, 2)
    b += [slab(5.8, 9.4, -2.0, 0, 0, 2.5, cream_p), slab(5.7, 9.5, -2.1, .1, 2.5, 2.62, "#7a5a40")]
    b += [lean(5.6, 9.6, -2.3, 0, 2.62, 3.1, rust)]
    b += door(6.8, .95, 2.15, "#a02a2a", d=-2.0, y=.15) + pane(8.6, .7, .9, 2.0, "#a02a2a", 1, d=-2.0)
    b += [slab(5.78, 5.8, -1.6, -.4, .9, 2.0, "#4d5a62"), slab(9.4, 9.42, -1.6, -.4, .9, 2.0, "#4d5a62")]
    b += pane(11.2, 1.0, .9, 2.0, "#4a5a8a", 2) + pane(14.8, 1.0, .9, 2.0, "#4a5a8a", 2)
    townsk("1085184762", "Stary długi drewniany dom z kremowym gankiem, ul. Skorupki",
          "an old timber house of one storey, long and low under a roof of rusty brown sheet with a chimney of red brick: on "
          "the left horizontal boards painted red-brown with a white window, in the middle a cream porch with a red door and "
          "little red-framed windows under its own roof, and on the right pale grey boards with two windows in blue frames. "
          "Seen: from Skorupki, September 2017 (no later drive past); the shop board on the roof is left out; the back is a guess.",
          dict(wall=grey_b, side=grey_b, gable=red_b, trim=grey_b, plinth="#8a8682", roof=rust, frame="#4a5a8a", door="#a02a2a", glass="#4d5a62", chimney="#a04a32"),
          walls="timber", eave_m=2.6, plinth_m=.3, anchors=dict(front=[22.9815771, 53.8420222]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=4.6, rect_m=[0, 16.9, 0, 6.9], color=rust)], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=3.5, width_m=.9, sill_m=.9, height_m=1.1, frame=WHITE)]),
                       right=dict(doors=[dict(t_m=4.5, width_m=.9, height_m=1.9)])),
          blocks=b, chimneys=[dict(t_m=7.6, d_m=3.4, top_m=5.6)])

    # --- Rajgrodzka by no. 87, June 2019: the houses face south-west.
    R19 = view("ulica Rajgrodzka", "2019-06")
    townr, _ = writers(out, DATES, R19, "Street front read off Street View")
    blue87, green87 = "#bcd0dc", "#5e8a5a"
    b = [slab(3.0, 7.0, -.02, 2.2, 0, .9, blue87, pattern="timber")] + [slab(t, t + .12, -.02, .1, .9, 2.4, WHITE) for t in (3.0, 4.9, 6.88)]
    b += [lean(2.8, 7.2, -.3, 2.2, 2.4, 2.9, green87)] + door(5.5, .9, 2.1, "#e8e4dc", d=2.2, y=.4)
    b += pane(1.4, 1.0, 1.0, 2.2, WHITE, 2, d=2.2) + pane(9.0, 1.0, 1.0, 2.2, WHITE, 2, d=2.2) + pane(10.8, 1.0, 1.0, 2.2, WHITE, 2, d=2.2)
    townr("439609772", "Stary drewniany dom w bladoniebieskich deskach z otwartym gankiem, ul. Rajgrodzka 87",
          "an old timber house of one storey boarded in horizontal boards painted pale blue, under a roof of green sheet with "
          "a roof window and a white chimney; before the door an open porch on white posts under its own green roof, white "
          "windows. Seen: from Rajgrodzka through a gap in the trees, June 2019; the sides and the back are guesses.",
          dict(wall=blue87, side=blue87, gable=blue87, trim=WHITE, plinth="#8a8682", roof=green87, frame=WHITE, door="#e8e4dc", glass="#4d5a62", chimney="#e8e4dc"),
          walls="timber", eave_m=3.0, plinth_m=.4, anchors=dict(front=[22.9603240, 53.8495163]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.0, rect_m=[0, 12.0, 2.2, 10.9], color=green87),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=4.6, rect_m=[0, 4.4, 10.9, 14.1], color=green87)],
                    dormers=[dict(t_m=7.5, width_m=.8, height_m=.3, kind="shed", color="#3a4048", roof_color=green87)]),
          facades=dict(left=side_windows(5.0, 9.0), right=side_windows(4.5)), blocks=b, chimneys=[dict(t_m=8.4, d_m=6.0, top_m=6.8)])

    yel, green25 = "#e6d6a0", "#4e7a50"
    b = pane(1.6, 1.2, 1.0, 2.3, BROWN, 2) + pane(6.8, 1.2, 1.0, 2.3, BROWN, 2) + pane(4.3, 1.0, 4.0, 5.1, BROWN, 2) + door(4.3, 1.0, 2.1, BROWN, y=.3)
    townr("439610225", "Jasnożółty dom z lukarną ścienną pod zieloną blachą, ul. Rajgrodzka",
          "a house of one storey and an attic in pale yellow render under a roof of green sheet laid like tiles, a wall dormer "
          "with its own gable and a window of two lights in the middle of the front, brown windows. Seen: from Rajgrodzka, "
          "June 2019, behind a fence of brown boards; the sides and the back are guesses.",
          dict(wall=yel, side=yel, gable=yel, trim=yel, plinth="#9a958c", roof=green25, frame=BROWN, door=BROWN, glass="#4d5a62", chimney="#8a8682"),
          eave_m=3.4, plinth_m=.4, anchors=dict(front=[22.9602097, 53.8495817]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.1, rect_m=[0, 8.7, 0, 8.7], color=green25),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=6.2, rect_m=[4.1, 8.7, 8.7, 11.2], color=green25)],
                    dormers=[dict(t_m=4.3, width_m=2.4, height_m=1.8, kind="gable", color=yel, roof_color=green25)]),
          facades=dict(left=side_windows(3.0, 6.5, frame=BROWN), right=side_windows(3.0, 6.5, frame=BROWN)), blocks=b, chimneys=[dict(t_m=5.5, d_m=5.0, top_m=8.0)])


    # --- Wojska Polskiego 37a from Mickiewicza, September 2024: the front faces north-east.
    M24 = view("ulica Adama Mickiewicza", "2024-09")
    townm2, _ = writers(out, DATES, M24, "Street front read off Street View")
    beige37, wood37 = "#cbbf9a", "#7a5232"
    b = pane(2.6, 1.1, 3.3, 4.7, BROWN, 2) + pane(5.0, 1.1, 3.3, 4.7, BROWN, 2) + [slab(-.02, 9.22, -.06, 0, 5.4, 5.7, "#b8ac88")]
    b += [slab(5.2, 9.4, -3.0, 0, 0, 2.9, wood37, pattern="timber_upright"), slab(5.1, 9.5, -3.1, .1, 2.9, 3.05, "#5a3a22")]
    b += door(6.2, .9, 2.1, WHITE, d=-3.0, y=.3) + pane(8.4, .7, 1.1, 2.3, WHITE, 1, d=-3.0) + stairs(5.6, 6.8, .3, 2, "#a8a49c", d=-3.0)
    b += [slab(5.2, 9.4, -3.0, -2.92, 3.05, 4.0, wood37), slab(9.32, 9.4, -3.0, 0, 3.05, 4.0, wood37)]
    b += [slab(t, t + .14, -3.0, -2.86, 3.05, 5.0, "#6a4628") for t in (5.2, 7.2, 9.26)]
    b += [slab(5.0, 9.6, -3.2 + .45 * k, -3.1 + .45 * k, 5.0, 5.12, "#6a4628") for k in range(8)] + [slab(5.0, 9.6, -3.2, .2, 5.12, 5.2, "#8a6038")]
    townm2("245272561", "Beżowy dom z płaskim dachem i drewnianym biurem z tarasem, ul. Wojska Polskiego 37a",
          "a house of two storeys in beige render under a flat roof, brown windows of two lights upstairs, and before its "
          "right half a little office of upright brown boards with a white door up two steps, its roof a terrace with a "
          "wooden parapet under a pergola of beams. Seen: from Mickiewicza, September 2024; the boards with lettering are left "
          "out; the far sides are guesses.",
          dict(wall=beige37, side=beige37, gable=beige37, trim=beige37, plinth="#9a958c", roof="#5a5a58", frame=BROWN, door=WHITE, glass="#4d5a62", chimney="#8a8682"),
          eave_m=5.6, plinth_m=.3, anchors=dict(front=[22.9763747, 53.8403784]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=0, parts=[dict(kind="flat", rect_m=[0, 9.2, 0, 15.1], ridge_m=5.8, color="#5a5a58")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=BROWN) for a in (3.0, 8.0, 12.0) for y in (1.0, 3.3)]),
                       right=dict(doors=[dict(t_m=4.0, width_m=1.0, height_m=2.1)], openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=BROWN) for a in (11.0,) for y in (1.0, 3.3)])),
          blocks=b, chimneys=[])

    # --- Szpitalna 8, August 2024: the gable faces west to the street.
    S24b = view("ulica Szpitalna", "2024-08")
    towns2, _ = writers(out, DATES, S24b, "Street front read off Street View")
    rough8, brown8 = "#9c968a", "#7a4632"
    b = [slab(5.2, 8.6, -.03, 0, .4, 2.9, "#6e685e")] + [slab(t, t + .25, -.3, -.05, .4, 2.95, brown8) for t in (5.2, 8.35)]
    b += [slab(1.1, 12.0, -.08, 0, 2.95, 3.15, brown8)] + pane(6.1, 1.1, .9, 2.5, WHITE, 2) + pane(6.4, .9, 4.6, 5.8, WHITE, 2)
    b += [slab(t, t + .2, -.06, 0, .4, 2.95, brown8) for t in (1.1, 11.8)] + [slab(11.0, 11.4, -.05, 0, 2.2, 2.5, "#3a5aa0")]
    b += [slab(5.0, 7.8, 0, 2.4, 0, .4, "#9a948a")] + stairs(5.3, 7.6, .4, 2, "#9a948a", d=-.6)
    towns2("247405550", "Szary dom szczytem do ulicy z deskami w szczycie i wnęką ganku, ul. Szpitalna 8",
          "a house of one storey and a high attic with its gable to the street, in grey roughcast with corners and a band "
          "across the gable picked out in brown, the peak of the gable boarded in brown, a sunk porch under the floor of the "
          "attic on two brown posts, white windows and a blue house number. Seen: from Szpitalna over a wire fence, August "
          "2024; the left wing is in the trees; the sides and the back are guesses.",
          dict(wall=rough8, side=rough8, gable=rough8, trim=brown8, plinth="#7a746a", roof="#4e4644", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.1, plinth_m=.4, anchors=dict(front=[22.9918251, 53.8499619]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.0, rect_m=[1.1, 12.0, 0, 10.6], color="#4e4644"),
                                          dict(kind="flat", rect_m=[0, 1.1, 4.3, 6.9], ridge_m=2.8, color="#4e4644")], dormers=[]),
          facades=dict(left=side_windows(3.0, 7.5), right=side_windows(3.0, 7.5)), blocks=b + [slab(6.55 - h, 6.55 + h, -.04, 0, y0, y1, brown8, pattern="timber_upright") for h, y0, y1 in ((1.3, 6.6, 7.1), (.75, 7.1, 7.6), (.3, 7.6, 7.9))],
          chimneys=[dict(t_m=6.5, d_m=6.0, top_m=8.8)])

    # --- Wojska Polskiego 55a, May 2026: an old timber house behind three spruces, the front faces north-west.
    W26 = view("ulica Wojska Polskiego", "2026-05")
    townw2, _ = writers(out, DATES, W26, "Street front read off Street View")
    weath, roof55 = "#7c7062", "#6a625a"
    b = pane(2.2, 1.1, .9, 2.2, "#4a3426", 2) + pane(5.0, 1.1, .9, 2.2, "#4a3426", 2) + pane(7.6, 1.1, .9, 2.2, "#4a3426", 2)
    townw2("439564859", "Stary drewniany dom z poszarzałych desek za świerkami, ul. Wojska Polskiego 55a",
          "an old timber house of one storey of horizontal boards weathered grey-brown, windows in dark brown frames, a roof "
          "of grey-brown sheet with a chimney of red brick, almost hidden behind three tall spruces and a lilac, the number "
          "55a on the post of a fence of brown slats. Seen: from Wojska Polskiego, May 2026; the roof and the sides are mostly "
          "guessed.",
          dict(wall=weath, side=weath, gable=weath, trim="#5a4e42", plinth="#7a7670", roof=roof55, frame="#4a3426", door="#4a3426", glass="#3e464c", chimney="#a04a32"),
          walls="timber", eave_m=2.9, plinth_m=.4, anchors=dict(front=[22.9710870, 53.8361276]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.9, rect_m=[0, 9.3, 0, 7.3], color=roof55),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=5.2, rect_m=[3.0, 9.3, 7.3, 9.9], color=roof55)], dormers=[]),
          facades=dict(left=dict(doors=[dict(t_m=4.0, width_m=.9, height_m=1.9)]), right=side_windows(2.5, 5.5, frame="#4a3426")),
          blocks=b, chimneys=[dict(t_m=8.0, d_m=4.0, top_m=6.8)])
    return out
