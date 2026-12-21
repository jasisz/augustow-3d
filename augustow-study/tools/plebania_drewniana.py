"""The old timber presbytery off ulica ks. Skorupki (plot 3544/24, second half of the 19th century), drawn from the municipal
monument card of August 2025: its photograph shows the northern front from ulica ks. Skorupki, its text describes every side.
The card places it in the south-western corner of its plot near ulica Kościelna; the mapped building there (OSM way
440236687, 20.7 x 11.4 m with its long side to the north-north-east) is taken for it, a probable but not certain match.
The ridge from the GUGiK surface model (about 8.5 m, trees over the eaves); the eave is read off the photograph.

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
WAY = "440236687"
DATES = {WAY: (1850, 1899, "timber presbytery of the second half of the 19th century, as its monument card dates it")}
W = "#f3f1ea"


def dates():
    return _dates(DATES)


def slab(a, b, d0, d1, y0, y1, color, pattern=None):
    return dict(rect_m=[round(a, 3), round(b, 3), round(d0, 3), round(d1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color,
                **({"pattern": pattern} if pattern else {}))


def entries(h):
    out = []
    town, _ = writers(out, DATES, CARD, "Street front read off the photograph of the municipal monument card")
    pink, rose, red, shutter, wide, deep, eave = "#dcc5c9", "#d2b6bc", "#a24a55", "#4a3226", 20.7, 11.4, 3.5
    bays = [1.7, 4.5, 7.2, 13.5, 16.2, 19.0]
    blocks = [slab(0, wide, -.04, 0, .45, 1.05, rose, "timber_upright")]                 # upright boards up to the sills
    for t in bays:                                                                      # shutters folded back beside each window
        blocks += [slab(t - 1.05, t - .58, -.07, 0, 1.05, 2.55, shutter), slab(t + .58, t + 1.05, -.07, 0, 1.05, 2.55, shutter)]
    a, b, out_ = 8.0, 12.7, -2.3                                                        # the glazed porch under its own gable
    blocks += [slab(a, b, out_, 0, .2, 3.0, pink, "timber"), slab(a - .1, b + .1, out_ - .1, 0, 3.0, 4.6, pink, "timber")]
    blocks[-1].update(shape="gable", top=red)
    blocks += [slab(a - .15, b + .15, out_ - .12, out_ - .02, 2.9, 3.05, red)]
    for t, w, y0, y1 in ((10.35, 1.3, .25, 2.3), (9.0, .95, .95, 2.3), (11.7, .95, .95, 2.3)):  # double door and windows of the porch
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
         "below and one above, the western of one window in the gable. Front and gables after the card; the back is guessed.",
         dict(wall=pink, side=pink, gable=pink, trim=pink, plinth="#9a958c", roof=red, frame=W, door=W, glass="#55606a", chimney="#d8b4b8"),
         eave_m=eave, plinth_m=.45, walls="timber", anchors=dict(front=[22.9797765, 53.8420372]),
         storeys=[dict(sill_m=1.05, height_m=1.5, width_m=1.1, bays_t_m=bays)], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.3, color=red)]),
         facades=dict(right=dict(plain=True, openings=[dict(at_m=m, width_m=1.0, sill_m=1.05, height_m=1.45, frame=W) for m in (3.4, 8.0)] +
                                 [dict(at_m=5.7, width_m=.8, sill_m=4.6, height_m=1.1, frame=W)]),
                      left=dict(plain=True, openings=[dict(at_m=5.7, width_m=.8, sill_m=4.6, height_m=1.1, frame=W)]),
                      back=dict(plain=True, openings=[dict(at_m=m, width_m=1.0, sill_m=1.05, height_m=1.45, frame=W) for m in (2.5, 6.5, 14.2, 18.2)] +
                                [dict(at_m=10.35, width_m=1.0, sill_m=0, height_m=2.1, steps=2)])),
         chimneys=[dict(t_m=6.2, d_m=5.7, top_m=9.4), dict(t_m=14.5, d_m=5.7, top_m=9.4)], blocks=blocks)
    return out
