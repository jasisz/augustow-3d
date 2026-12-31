"""The old timber presbytery off ulica ks. Skorupki (plot 3544/24, second half of the 19th century), drawn from the municipal
monument card of August 2025: its photograph shows the northern front from ulica ks. Skorupki, its text describes every side.
The card places it in the south-western corner of its plot near ulica Kościelna. Until round 64 it stood on OSM way 440236687, where in fact a
newer parish house stands under a dark hipped roof. It is way 244878102: Street View of 2012 shows its raspberry roof with two chimneys and the
dark shutters there, the orthophoto of 2025 the same roof with the gabled porch in the middle of the northern side, and its roof is on the
aerial photographs of 1944. Heights and the plan from the GUGiK surface model of 2025; the lower annexe at the western end is a part of the outline.

A one-storey log house under a gabled roof of faded raspberry sheet with two pink chimneys, boarded in two zones: upright
boards up to the window sills, horizontal ones above, all painted a pale pink. A symmetrical front of seven axes; in the
middle one a glazed timber porch under its own gable, with a white double door between many-paned windows and a band of
small lights above; white windows of two leaves under transoms with dark brown shutters folded back against the wall. The
eastern gable has two windows below and one in the gable; the western is hidden below by a lower neighbour and has one
window in the gable. The back is not described: its windows are guesses."""
from market import dates as _dates
from market import writers

CARD = {"name": "Gminna ewidencja zabytków, karta adresowa (Urząd Miejski w Augustowie), 2025: dawny budynek plebanii przy ul. ks. Skorupki",
        "url": "https://bip.um.augustow.pl/resource/28185/Ks.+Skorupki_+dawna+plebania+skan+karty.pdf",
        "license": "public record; consulted as reference", "date": "2025-08", "status": "Observed"}
WAY, NEWER = "244878102", "440236687"
DATES = {WAY: (1850, 1899, "timber presbytery of the second half of the 19th century, as its monument card dates it"),
         NEWER: (1990, 2010, "parish house under a dark tiled hipped roof; no house here on the aerial photograph of 1944")}
W = "#f3f1ea"


def dates():
    return _dates(DATES)


def slab(a, b, d0, d1, y0, y1, color, pattern=None):
    return dict(rect_m=[round(a, 3), round(b, 3), round(d0, 3), round(d1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color,
                **({"pattern": pattern} if pattern else {}))


def entries(h):
    out = []
    town, _ = writers(out, DATES, CARD, "Street front read off the photograph of the municipal monument card")
    pink, rose, red, shutter, wide, deep, eave = "#dcc5c9", "#d2b6bc", "#a24a55", "#4a3226", 18.7, 9.3, 3.5
    bays = [1.5, 3.8, 6.1, 12.4, 14.7, 17.1]
    blocks = [slab(0, wide, -.04, 0, .45, 1.05, rose, "timber_upright")]                 # upright boards up to the sills
    for t in bays:                                                                      # shutters folded back beside each window
        blocks += [slab(t - 1.05, t - .58, -.07, 0, 1.05, 2.55, shutter), slab(t + .58, t + 1.05, -.07, 0, 1.05, 2.55, shutter)]
    a, b, out_ = 7.2, 11.4, -2.0                                                        # the glazed porch under its own gable
    blocks += [slab(a, b, out_, 0, .2, 3.0, pink, "timber"), slab(a - .1, b + .1, out_ - .1, .9, 3.0, 4.3, pink, "timber")]
    blocks[-1].update(shape="gable", top=red)
    blocks += [slab(a - .15, b + .15, out_ - .12, out_ - .02, 2.9, 3.05, red)]
    for t, w, y0, y1 in ((9.3, 1.3, .25, 2.3), (8.05, .85, .95, 2.3), (10.55, .85, .95, 2.3)):  # double door and windows of the porch
        blocks += [slab(t - w / 2 - .06, t + w / 2 + .06, out_ - .06, out_, y0 - .06, y1 + .06, W), slab(t - w / 2, t + w / 2, out_ - .08, out_, y0, y1, "#55606a" if y0 > .5 else "#e9e7e0")]
        blocks += [slab(t - .03, t + .03, out_ - .1, out_, y0, y1, W)] + [slab(t - w / 2, t + w / 2, out_ - .1, out_, y, y + .05, W) for y in ((y0 + y1) / 2, y1 - .5)]
    for k in range(9):                                                                  # a band of small lights over them
        t = a + .35 + (b - a - .7) * (k + .5) / 9
        blocks += [slab(t - .2, t + .2, out_ - .08, out_, 2.42, 2.78, "#55606a"), slab(t + .2, t + .24, out_ - .08, out_, 2.38, 2.82, W)]
    blocks += [slab(a + .1, b - .1, out_ - .6, out_, -.1, .2, "#9a958c"), slab(a + 1.0, b - 1.0, out_ - 1.0, out_ - .6, -.1, .1, "#9a958c")]  # concrete steps
    town(WAY, "Dawny drewniany budynek plebanii, ul. ks. Skorupki",
         "a one-storey log house boarded upright below the sills and horizontally above, painted pale pink; seven axes with a glazed porch under "
         "its own gable in the middle, a white double door between many-paned windows and a band of small lights; white windows of two leaves "
         "under transoms with dark brown shutters; a gabled roof of faded raspberry sheet with two pink chimneys; the eastern gable of two windows "
         "below and one above, the western end hidden by a low annexe. Front and gables after the card; the back is guessed.",
         dict(wall=pink, side=pink, gable=pink, trim=pink, plinth="#9a958c", roof=red, frame=W, door=W, glass="#55606a", chimney="#d8b4b8"),
         eave_m=eave, plinth_m=.45, walls="timber", anchors=dict(front=[22.9796140, 53.8416155]),
         storeys=[dict(sill_m=1.05, height_m=1.5, width_m=1.1, bays_t_m=bays)], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.2, rect_m=[0, wide, 0, deep], color=red)]),
         annexes=[dict(rect_m=[wide, 24.2, -.5, deep + .5], height_m=3.1, top="#4f4644")],
         facades=dict(left=dict(plain=True, openings=[dict(at_m=m, width_m=1.0, sill_m=1.05, height_m=1.45, frame=W) for m in (2.5, 6.8)] +
                                [dict(at_m=4.65, width_m=.8, sill_m=4.5, height_m=1.1, frame=W)]),
                      right=dict(plain=True),
                      back=dict(plain=True, openings=[dict(at_m=m, width_m=1.0, sill_m=1.05, height_m=1.45, frame=W) for m in (6.8, 11.2, 16.4, 21.2)] +
                                [dict(at_m=13.8, width_m=1.0, sill_m=0, height_m=2.1, steps=2)])),
         chimneys=[dict(t_m=6.5, d_m=4.9, top_m=8.3), dict(t_m=13.2, d_m=4.9, top_m=8.3)], blocks=blocks)
    return out + newer(h)


def newer(h):
    """The parish house north of it: no street shows it, tall spruces and the presbytery at number 4 stand before it."""
    import today
    from baraki_most import tools
    from market import mellow
    k = tools({**h, "E": []}, "Księdza Skorupki, Augustów")
    o = today._School(h)
    wall, roof, frame = "#ddd2b4", "#3b3c40", "#4d3a2e"
    o.body(0, 20.7, 0, 11.3, 5.2, color=wall, plinth_m=.6)
    o.roof("hip", "parallel", (-.5, 21.2, 0, 11.3), 5.35, 8.8, .5, color=roof, gable=wall)
    o.roofs[-1].update(on_walls=True, plan_m=[[0, 0], [20.7, 0], [20.7, 11.3], [0, 11.3]], from_m=5.2)
    for t in (7.0, 15.9):                                                                # four gabled dormers standing on the long walls
        for d0, d1, side, at in ((-.12, 4.4, "front", -.12), (7.0, 11.42, "back", 11.42)):
            o.block(t - 1.6, t + 1.6, d0, d1, 4.2, 5.95, wall)
            o.roof("gable", "perpendicular", (t - 1.6, t + 1.6, d0, d1), 5.95, 7.3, .3, color=roof, gable=wall)
            k.pane(o, side, at, t - .65, t + .65, 5.5, 6.6, frame, panes=2)      # over the eaves, which run on in front of the dormer
    for side, line_, places in (("front", 0, (2.4, 7.0, 11.4, 15.9, 18.9)), ("back", 11.3, (2.4, 7.0, 11.4, 15.9, 18.9)), ("right", 20.7, (3.0, 8.0))):
        for t in places:
            k.pane(o, side, line_, t - .6, t + .6, 1.4, 2.8, frame, panes=2)
    o.body(-3.2, 0, .3, 11.6, 2.6, color=wall, plinth_m=.3)                              # the low addition with the garage
    k.slab(o, -3.5, 0, 0, 11.9, 2.7, 3.85, roof)
    o.j.blocks[-1].update(axis="t", ends_m=[[0, 11.9, 2.7, 2.82], [0, 11.9, 3.75, 3.87]])
    o.box("front", .3, -2.9, -.4, 0, .04, .05, 2.35, frame)
    for t, d in ((15.9, 6.3), (12.8, 6.3), (12.7, 8.0)):
        k.stack(o, t, d, 7.2, 9.8, (.8, .5), "#b79a78")
    k.add(o, int(NEWER), "Dom parafialny pod ciemnym dachem, ul. ks. Skorupki", (22.9797765, 53.8420372), [list(b["rect_m"]) for b in o.bodies], dict(wall=wall, roof=roof, plinth="#9a958c"),
          "20.7 x 11.3 m, 5.3 m to the eaves and 8.8 m to the ridge.", "-", "by its shape, see the date.", base=.0)
    e = k.E[-1]
    e.pop("_seen", None)
    e["params"] = mellow(e["params"])
    e["evidence"] = ("Plan, hipped roof, its four gabled dormers, the low addition and the chimneys from the GUGiK surface model of 13 May 2025 and the orthophoto of 2025. No street shows the house: "
                     "the presbytery at number 4 and a row of tall spruces stand before it, so the colour of its walls (that of the presbytery) and all its windows and doors are guesses.")
    e["sources"] = [s for s in e["sources"] if "Street View" not in s["name"]]
    return [e]
