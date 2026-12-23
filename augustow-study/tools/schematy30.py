"""Buildings that took their look from the generic recipe, read off Street View (round thirty).
Every building was looked at and carries its own colours, openings, roof, yard and fence, on each side that a street shows. The plans from the
map, the eaves, ridges and slopes from the GUGiK surface model; places along the walls were read off the panoramas, with the camera fitted to
the mapped corners. Walls that were not seen are guessed and say so."""
from market import dates as _dates
from schematy8 import WHITE, slab
from schematy11 import on
from schematy12 import colors, sheet, unlined, wedge
from schematy13 import face
from schematy15 import MONTHS, body, flight, pitch, rubble, streets
from schematy16 import dish, lane, pots, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, left, saddle
from schematy19 import flank, gablet, steps
from schematy20 import cypress, seams, settle
from schematy21 import net
from schematy23 import clear, gabled, joints
from schematy24 import blockwork, grained, leaf, lit, trellis, wall
from schematy25 import foot, houses
from schematy26 import gate_panel, prism, skylight, stack, tent
from schematy27 import arched, finish, gate, logs, lying, rear
from schematy28 import deck, gapped
from schematy29 import across, bow_top, halfhip, hips, pipes, thujas

for _k, _v in (("2017-09", "September 2017"),):
    MONTHS.setdefault(_k, _v)
DATES = {
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def entries(h):
    out = []
    street = streets(out, DATES)
    ulanow(street)
    malinowa(street)
    torfowa(street)
    wojciech(street)
    nadrzeczna(street)
    lazienna(street)
    nowomiejska(street)
    kanalowa(street)
    lelewela(street)
    kozi_rynek(street)
    nad_jeziorem(street)
    piwna(street)
    wloscianska(street)
    jacwieska(street)
    chabrowa(street)
    grzybowa(street)
    pagorek(street)
    elektryczna(street)
    wyszynskiego(street)
    kwarcowa(street)
    zaciszne(street)
    podworza(street)
    for e in unlined(out):
        finish(e, BACKS, PROUD)
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
    return out


DATES.update({
    "245272609": (1990, 2006, "shop with a balcony gable over a brick-faced front, a long sheet-tiled roof beside it"),
    "245272613": (1970, 1990, "flat-roofed shop under a deep band of ribbed sheet"),
    "245272598": (1945, 1970, "front half of a long row of barracks sheds, built of grey blocks"),
    "245272619": (1945, 1970, "front half of a long row of barracks sheds, built of grey blocks"),
    "245272693": (1945, 1970, "rear half of the same row of sheds"),
    "245272562": (1955, 1968, "three-storey block of flats with a hipped roof and a row of brick chimneys"),
    "430333952": (1890, 1935, "long barracks building, rendered anew between strips of brick, with dormers of our time"),
})


def ribs(line, s0, s1, y0, y1, color, step=.3, out=.03):
    """The upright ribs of a band of profiled sheet."""
    n = max(1, round((s1 - s0) / step))
    return [on(line, s0 + (s1 - s0) * k / n - .03, s0 + (s1 - s0) * k / n + .03, y0, y1, color, out=out) for k in range(1, n)]


def balusters(line, s0, s1, y, high, color, step=.2, w=.12):
    """A balcony rail of close flat boards between two level ones, the boards narrow at their waist."""
    n = round((s1 - s0) / step)
    b = [on(line, s0, s1, v, v + .08, color, out=.04, near=-.02) for v in (y, y + high - .08)]
    return b + [on(line, s0 + step * (k + .5) - w * f, s0 + step * (k + .5) + w * f, y + a, y + z, color, out=.02, near=-.01) for k in range(n) for f, a, z in ((.5, .08, high * .36), (.3, high * .36, high * .58), (.5, high * .58, high - .08))]


def ulanow(street):
    """The street of the old barracks: two shops, a block of flats, sheds and one of the long buildings."""
    sep = houses(street("ulica I Pułku Ułanów Krechowieckich", "2024-08"))
    # the shop with a balcony gable
    grey, red, pink, umber, timber = "#b4b9bc", "#a63a3a", "#c4907f", "#5c453a", "#54382c"
    F, D, M, L, R = wall(5.4), ((5.4, 0), (6.5, 1.2)), wall(8.9, 1.2, 6.5), left(8.9), ((15.4, 1.2), (15.4, 8.9))
    b = saddle(5.4, 15.4, 1.2, 3.9, 8.9, 4.2, 6.7, 3.3, 3.2, grey, red, .5, (0, .5)) + gabled(5.4, 7.7, (4.4, 4.75), (2.85, 7.35), grey, red, base=3.2, over=.75, out=1.05, back=.1, verge="#b8504c") + [slab(0, 5.4, 7.6, 8.9, 3.0, 4.0, grey), sheet(-.4, 5.6, 7.5, 9.2, 4.7, 3.7, red, over=0)]
    b += flank(L, 3.7, 6.7, 2.6, 3.8, 5.6, 7.25, grey, red, over=.6, out=.75) + lit(L, [(4.7, .8, 4.6, 6.0, 1), (5.7, .8, 4.6, 6.0, 1)], WHITE) + [on(L, 3.7, 6.7, 3.9, 4.5, timber, out=.03, pattern="timber")]
    b += [on(F, .0, 4.35, .28, 2.95, pink, out=.03, pattern="brick"), on(F, 4.35, 5.4, .1, 2.95, pink, out=.02, pattern="brick"), on(L, 8.3, 8.9, .1, 2.95, pink, out=.02, pattern="brick"), slab(-.1, 5.45, -1.05, 0, 3.08, 3.26, timber)] + balusters(((-.1, -1.0), (5.45, -1.0)), 0, 5.55, 3.28, .95, timber) + balusters(((-.06, 0), (-.06, -1.0)), 0, 1.0, 3.28, .95, timber) + balusters(((5.41, -1.0), (5.41, 0)), 0, 1.0, 3.28, .95, timber)
    b += lit(F, [(2.5, 1.3, 3.35, 5.35, 2), (3.75, 1.15, .85, 2.75, 1)], WHITE, out=.05) + [on(F, .3, 1.55, 1.85, 2.75, umber, out=.07), on(F, 1.95, 3.05, 1.85, 2.75, umber, out=.07)] + joints(F, .3, 1.55, [1.95 + .13 * k for k in range(6)], "#4a372f", .085) + joints(F, 1.95, 3.05, [1.95 + .13 * k for k in range(6)], "#4a372f", .085) + [on(F, 2.3, 2.6, 6.1, 6.45, "#d9d9d6", out=.12)]
    b += leaf(D, .82, 1.0, .1, 2.1, WHITE, WHITE, ((.12, .88, .3, .95),)) + [on(D, .2, 1.45, 2.2, 2.95, umber, out=.05), on(L, 1.2, 2.3, 1.0, 2.4, "#8a2f2c", out=.06), slab(-1.0, -.12, 2.6, 3.4, 1.7, 2.5, "#dadcdc")]
    b += lit(M, [(.55, 1.0, 2.05, 2.8, 1), (2.45, .95, 2.05, 2.8, 1)], WHITE, case="#c08d7e", wide=.07) + [on(M, 2.95, 5.75, 2.05, 3.0, umber, out=.07), on(M, 4.15, 5.75, .7, 2.06, umber, out=.07)] + joints(M, 2.95, 5.75, [2.15 + .14 * k for k in range(6)], "#4a372f", .085) + joints(M, 4.15, 5.75, [.8 + .14 * k for k in range(9)], "#4a372f", .085) + leaf(M, 7.55, .95, .05, 2.15, "#dfe2e2", WHITE, ((.12, .88, .1, .92),))
    b += grained(gablet(8.85, 12.35, .95, 3.9, 3.9, 4.1, 6.35, "#6a4436", red, over=.35, out=.35), "#6a4436", "timber") + lit(wall(3.5, .95, 8.85), [(1.7, 1.2, 4.25, 5.15, 1)], WHITE) + [slab(6.2, 7.5, 1.7, 2.6, 4.4, 5.35, "#6a4436"), sheet(6.05, 7.65, 1.35, 2.9, 5.35, 5.75, red, over=0, thick=.1)] + lit(wall(1.3, 1.7, 6.2), [(.65, .85, 4.65, 5.15, 1)], WHITE)
    b += pipes([(-.08, -.06), (5.5, -.02), (15.35, 1.1)], 3.6, "#4a342c") + [slab(12.6, 14.0, -.6, 1.2, 0, .12, "#a59a90"), slab(-1.2, 16.0, -4.6, 0, 0, .03, "#a98a7a")]
    sep("245272609", "Sklep z balkonem w szczycie, ul. I Pułku Ułanów Krechowieckich", "a corner shop whose wall is faced with pink brick under a balcony on brown boards and a steep gable of red sheet tiles; a door set across the corner, a long grey wing beside it with small high windows, brown shutters and a boarded dormer; another gable looks to the left. The signs are left out.",
        [23.0051142, 53.8583091], 15.4, 8.9, colors(grey, red, WHITE, "#8f8a86"), 3.2, b, cap=[.4, 5.0, .6, 7.4], seen="the front and the left side")
    # the shop across the street
    coal, ash, sheet_ = "#5f6064", "#b0afad", "#8f9496"
    F, S, W, L = wall(11.8), ((11.8, 0), (11.8, 10.3)), wall(4.4, 10.3, 11.8), left(11.5)
    b = [on(F, 0, 11.8, 0, 2.02, coal, out=.02, pattern="brick"), on(S, 0, 10.3, 0, 2.02, coal, out=.02, pattern="brick"), on(W, 1.5, 4.4, 0, 2.02, coal, out=.02, pattern="brick"), on(L, 0, 11.5, 0, 2.02, coal, out=.02, pattern="brick")]
    b += [q for line, n in ((((-.35, -.35), (12.15, -.35)), 12.5), (((12.15, -.35), (12.15, 9.95)), 10.3), (((12.15, 9.95), (16.55, 9.95)), 4.4), (((-.35, 11.8), (-.35, -.35)), 12.15), (((16.55, 9.95), (16.55, 20.5)), 10.55)) for q in [on(line, 0, n, 2.72, 3.95, sheet_, out=0, near=-.12)] + ribs(line, 0, n, 2.74, 3.93, "#a9aeb0", .28)]
    b += [prism([(-.3, -.3), (12.1, -.3), (12.1, 10.0), (12.1, 11.4), (-.3, 11.4)], 2.68, 2.76, "#7a7d7f"), slab(12.0, 16.5, 10.0, 20.0, 2.68, 2.76, "#7a7d7f")]
    b += lit(F, [(5.28, 1.75, .12, 2.1, 2), (2.6, 1.45, 2.05, 2.5, 1), (8.8, 1.45, 2.05, 2.5, 1)], "#d9dcdc") + [on(F, 6.75 + 1.23 * k, 7.9 + 1.23 * k, .35, 1.9, "#c9cccb", out=.06) for k in range(4)] + [on(F, 6.7, 11.65, .3, 1.95, "#7a7d7f", out=.045)] + lit(S, [(1.4, 1.2, 1.95, 2.5, 1), (3.9, 1.2, 1.95, 2.5, 1), (6.8, 1.2, 1.95, 2.5, 1)], "#8a8d8f") + [on(W, .3, 1.5, 0, 2.2, "#9ba0a2", out=.05)]
    b += [slab(4.0, 6.6, -1.3, 0, 0, .15, "#6a6a6a"), slab(12.4, 16.2, -.5, 10.2, 0, .03, "#8d8f90"), slab(-1.0, 13.5, -6.5, 0, 0, .03, "#a08a80")] + grid(((3.0, -1.2), (4.2, -1.2)), 0, 1.2, .1, .9, "iron", "#3f4246")
    sep("245272613", "Sklep pod opaską z blachy, ul. I Pułku Ułanów Krechowieckich 4", "a flat-roofed shop of dark grey tiles below and pale plaster above, all round it a deep band of upright ribbed sheet that stands out from the wall; a white double door, a row of closed display windows, a lower yard wing on the right with a grey gate. The signs are left out.",
        [23.0058711, 53.8579978], 16.2, 20.2, colors(ash, "#6f7274", "#d9dcdc", coal), 3.55, b, seen="the front and the right side", low=[(11.85, 17, -1, 10.25, 0)])
    # the sheds
    block, dove, tin, plank, clay = "#a79c8c", "#8c8580", "#aab4ba", "#4e443c", "#b0a08a"
    doors = (2.2, 4.65, 7.7, 10.7, 13.7, 16.7, 19.6, 22.6, 24.9)

    def shed(way, name, what, anchor, w, long, at, tones, extra, seen, mirror=False):
        """One quarter of the row: a single slope from the ridge in the middle to the low outer eave."""
        lo, hi = 3.15, 4.3
        b = [wedge(0, w, 0, long, 2.4, *((hi, lo) if not mirror else (lo, hi)), block, axis="t")]
        for a, z, tone in tones:
            b += [pitch(0 if not mirror else -.4, hi if not mirror else lo - .1, w + .4 if not mirror else w, lo - .1 if not mirror else hi, a, z, tone, .1)]
        line = side(w, long) if not mirror else left(long)
        for s in at:
            b += [on(line, s - .48, s + .48, .02, 2.75, plank, out=.05, pattern="timber_upright"), on(line, s - .42, s + .42, 2.2, 2.68, "#26231f", out=.07), on(line, s - .5, s + .5, 2.75, 2.9, "#7a6f62", out=.04)] + [on(line, s + v, s + v + .06, 2.2, 2.68, "#6a5d50", out=.085) for v in (-.2, .1)]
        n = long
        b += blockwork(line, .02, n, 0, 3.0, "#8f8474", .42, .85)
        sep(way, name, what, anchor, w, long, colors(block, dove, "#4e443c", "#9a8f80"), 2.4, b + extra, seen=seen)
    ann = [slab(-2.3, 5.6, -4.0, 0, 0, 2.2, clay), wedge(-2.3, 5.6, -4.0, 0, 2.1, 2.2, 2.4, clay), sheet(-2.3, 5.6, -4.0, -.02, 2.22, 2.44, "#9aa6ae", over=.18, thick=.08)] + [on(wall(7.9, -4.0, -2.3), 2.6, 3.5, .1, 1.85, "#7d4530", out=.05, pattern="timber_upright"), on(((5.6, -4.0), (5.6, 0)), 0, 4.0, .05, .4, "#94866f", out=.02)]
    vents = [on(wall(5.9), s - .11, s + .11, 3.0, 3.18, "#26231f", out=.03) for s in (.7, 1.9, 3.1, 4.3)] + blockwork(wall(5.9), .02, 5.88, 0, 3.0, "#8f8474", .42, .85)
    bench = [slab(6.3, 6.75, 11.9, 14.4, .4, .46, "#2f6a4a"), slab(6.25, 6.3, 11.9, 14.4, .5, .95, "#2f6a4a")] + [slab(6.3, 6.7, d, d + .08, 0, .42, "#2f6a4a") for d in (12.1, 14.1)]
    shed("245272598", "Szopy z pustaków, front od ulicy, ul. I Pułku Ułanów Krechowieckich", "the front half of a long row of sheds behind the barracks: walls of large grey blocks, nine plank doors with barred lights above them, a roof of brown and then of bare sheet; a low plastered lean-to with a brown door stands before the gable.",
         [23.0054537, 53.8582973], 5.9, 27.8, doors, ((-.4, 11.6, dove), (11.6, 27.8, tin)), ann + vents + bench, "the gable and the right side")
    shed("245272619", "Szopy z pustaków, lewa połowa, ul. I Pułku Ułanów Krechowieckich", "the left half of the front of the row of block sheds: the other slope of the same roof. Its long side lies towards the yard; the doors there repeat those of the right side.",
         [23.0053763, 53.8583104], 4.7, 27.8, [27.8 - s for s in doors], ((-.4, 11.6, dove), (11.6, 27.8, tin)), [on(wall(4.7), s - .11, s + .11, 3.0, 3.18, "#26231f", out=.03) for s in (1.6, 2.8, 4.0)] + blockwork(wall(4.7), .02, 4.68, 0, 3.0, "#8f8474", .42, .85), "the gable", mirror=True)
    shed("245272693", "Szopy z pustaków, dalsza część rzędu, ul. I Pułku Ułanów Krechowieckich", "the rear half of the row of block sheds, under old corrugated roofing. Only its beginning shows from the street; the doors further on are guessed after those before them.",
         [23.0055709, 53.8585375], 5.9, 33.5, (1.6, 4.4, 7.4, 10.4, 13.4, 16.4, 19.4, 22.4, 25.4, 28.4, 31.4), ((0, 33.9, "#7d7872"),), [], "the beginning of the right side")
    # the block of flats
    cream, peach, band, roof_, brick, rail_ = "#ece2c6", "#d3b096", "#efece2", "#65443f", "#b5906a", "#4a3e36"
    n, d = 35.4, 11.8
    F, R, L, B = wall(n), side(n, d), left(d), ((n, d), (0, d))
    b = hips(0, n, 0, d, 10.7, 14.4, roof_, over=.45) + [slab(-.32, n + .32, -.32, d + .32, 10.42, 10.6, "#e6dfcc")]
    b += [on(q, 0, m, .32, 3.62, peach, out=.02) for q, m in ((F, n), (R, d), (L, d), (B, n))] + [on(q, 0, m, 3.62, 4.0, band, out=.025) for q, m in ((F, n), (R, d), (L, d), (B, n))]
    cols, rows = ((1.84, 1.15), (5.5, 1.2), (8.47, 1.2), (11.5, 1.1), (22.2, 1.3), (25.36, 1.35), (28.6, 1.4), (32.75, 1.25)), ((2.0, 3.5), (5.05, 6.55), (8.0, 9.45))
    b += lit(F, [(s, w, y0, y1, 2) for y0, y1 in rows for s, w in cols] + [(s, 1.2, 2.0, 3.5, 2) for s in (15.25, 18.46)] + [(s, 1.05, y, y + 2.2, 2) for y in (4.28, 7.28) for s in (15.35, 18.4)], WHITE, sill="#6a4a3e")
    b += [q for y in (4.25, 7.25) for t in (15.3, 18.45) for q in deck(t - 1.05, t + 1.05, -.95, 0, y, "#e2d6bb", rail_, thick=.16)] + [slab(17.5, 19.4, -.98, -.93, 4.35, 5.2, "#4f3f38"), slab(14.5, 16.0, -.99, -.94, 7.35, 7.95, "#2b2d33")] + [sheet(14.2, 16.4, -1.1, .02, 9.85, 10.1, "#8f8f8a", over=0, thick=.04)]
    for q, places, w in ((R, (4.35, 8.6), 1.35), (L, (8.95, 3.75), 1.35)):          # the balconies at both ends
        s1 = (3.2, 7.4) if q is L else places
        b += lit(q, [(s, 1.3, 2.0, 3.5, 2) for s in s1] + [(s, 1.05, y, y + 2.15, 2) for y in (4.28, 7.28) for s in s1], WHITE, sill="#6a4a3e")
        for y in (4.25, 7.25):
            for s in s1:
                at = (lambda v: d - v) if q is L else (lambda v: v)
                p, z = sorted((at(s - 1.15), at(s + 1.15)))
                x = -.95 if q is L else n
                b += [slab(x, x + .95, p, z, y - .16, y, "#e2d6bb")]
                e = n + .9 if q is R else -.9
                out_ = ((e, p), (e, z)) if q is R else ((e, z), (e, p))
                shade = rail_ if (q, y, s) != (L, 7.25, 7.4) else "#2f8a4a"
                b += grid(out_, 0, z - p, y, 1.0, "iron", shade) + grid(((min(e, n if q is R else 0), p), (max(e, n if q is R else 0), p)), 0, .9, y, 1.0, "iron", shade) + grid(((max(e, n if q is R else 0), z), (min(e, n if q is R else 0), z)), 0, .9, y, 1.0, "iron", shade)
                if q is L and (y, s) != (7.25, 7.4):
                    b += [on(out_, .06, z - p - .06, y + .12, y + .9, "#5f5048", out=-.02, near=-.05)]
    b += [q for t, e, w, h in ((8.3, 7.4, .9, 14.9), (11.3, 4.6, .8, 15.1), (17.3, 4.6, .8, 15.3), (17.3, 7.2, 1.6, 15.2), (24.8, 4.2, 1.8, 15.2), (24.8, 8.3, .8, 14.9), (27.8, 7.2, 1.7, 15.2), (30.8, 3.6, .9, 14.9), (4.6, 6.0, .8, 15.0)) for q in stack(t, e, 11.6, h, brick, w, .65, cap="#6a4a3e", pattern="brick")]
    b += pipes([(.12, -.08), (16.9, -.08), (n - .1, -.08)], 10.4, "#4a342e", .12) + [on(F, s - .3, s + .3, .45, .75, "#3f3a38", out=.05) for s in (3.6, 9.9, 16.0, 19.4, 23.8, 27.0, 31.0)] + [on(R, 1.0, 1.12, 5.6, 5.9, "#4a6a9a", out=.03)] + foot((F, R, L, B), .32, "#a58870", .035)
    b += lit(B, [(s, 1.3, y0, y1, 2) for y0, y1 in rows for s in (2.4, 5.6, 11.6, 14.8, 20.6, 23.8, 29.8, 33.0)] + [(s, 1.2, y, y + 1.2, 2) for y in (3.6, 6.6) for s in (8.6, 17.7, 26.8)], WHITE) + [q for s in (8.6, 17.7, 26.8) for q in leaf(B, s, 1.3, .34, 2.4, "#6a4a3e", WHITE, ((.2, .8, .5, .92),))]
    b += [slab(n, n + 1.6, 2.6, d, 0, .75, "#a58870")] + grid(((n + 1.55, 2.7), (n + 1.55, d)), 0, d - 2.7, .75, .9, "iron", "#6a5048")
    b += [q for t, w, h in ((21.8, 3.2, 2.7),) for q in clump(t, -4.4, w, h, "#4f7030", "#5d803a")] + tree(3.2, -5.0, 4.6, 1.4, 6.4, ("#4f7030", "#5d803a", "#446228"))
    sep("245272562", "Blok z ceglanymi kominami, ul. I Pułku Ułanów Krechowieckich 7", "a three-storey block of the time after the war, cream above a peach ground floor, under a hipped roof with a whole row of tall yellow brick chimneys; two pairs of small iron balconies in the middle of the front and two more on either gable. The side towards the yard is guessed.",
        [23.0064029, 53.8581075], n, d, colors(cream, roof_, WHITE, "#a58870", chimney=brick), 10.5, b, seen="the front and both ends")
    # the long barracks building
    grit, slat, brown, straw, white = "#a9a49d", "#a8654e", "#4f3f3a", "#c9bfa2", "#dfe0dd"
    n, d = 69.7, 16.9
    F, B, R, L = wall(n), ((n, d), (0, d)), side(n, d), left(d)
    b = saddle(0, n, 0, d / 2, d, 5.05, 9.15, 5.15, 4.7, grit, brown, .45, (.35, .35)) + foot((F, B, R, L), .12, "#5f5a56", .02)
    singles, pairs = (9.8, 25.5, 41.2, 56.9), (1.9, 17.65, 33.35, 49.05, 64.75)
    for q, flip_ in ((F, False), (B, True)):
        at = (lambda s: n - s) if flip_ else (lambda s: s)
        b += [on(q, at(s) - .5, at(s) + .5, .1, 4.7, slat, out=.05, pattern="brick") for s in singles] + [on(q, at(s) + v - .28, at(s) + v + .28, .1, 4.7, slat, out=.05, pattern="brick") for s in pairs for v in (-.5, .5)]
    b += pipes([(s, -.1) for s in pairs], 4.7, "#3a302c", .13) + [slab(-.35, n + .35, -.6, -.45, 4.72, 4.86, "#4a3e38")]
    for c in (3.5, 12.9, 22.1, 31.4, 40.3, 50.4, 58.8):                             # the dormers, on both slopes
        for back in (False, True):
            f = (lambda *v: v) if not back else (lambda p, q: (d - q, d - p))
            d0, d1 = f(.5, 5.4)
            b += [slab(c - 1.55, c + 1.55, d0, d1, 4.9, 6.65, straw, pattern="timber")]
            q = wall(3.1, .5, c - 1.55) if not back else ((c + 1.55, d - .5), (c - 1.55, d - .5))
            b += [face(q, [(0, 6.6), (3.1, 6.6), (2.25, 7.3), (.85, 7.3)], straw, out=.0, near=-2.0, pattern="timber")] + lit(q, [(.85, .95, 5.5, 6.85, 1), (2.2, .95, 5.5, 6.85, 1)], white, glass="#6d7f94")
            e0, e1 = f(.05, 5.4)
            m0, m1 = f(1.35, 5.4)
            low, high = 6.35, 7.45
            b += [tent([(c - 1.95, e0), (c + 1.95, e0), (c + 1.95, e1), (c - 1.95, e1)], [(c, m0 if not back else e0), (c, e1 if not back else m1)], low, high, brown)]
    b += [on(q, d / 2 - .55, d / 2 + .55, 5.9, 7.2, "#4d575c", out=.05) for q in (R, L)] + [slab(35.9, 36.1, 5.0, 5.2, 7.2, 8.6, "#2f2c2a")]
    sep("430333952", "Długi budynek koszarowy z facjatkami, ul. I Pułku Ułanów Krechowieckich", "a long low building of the old barracks, seventy metres without a window to the street: grey render between upright strips of red brick, single and in pairs with a rain pipe between them, and on the brown roof seven dormers in pale level boards with cut-off peaks. Both ends and the yard side are guessed.",
        [23.0113275, 53.8570960], n, d, colors(grit, brown, white, "#5f5a56"), 4.72, b, seen="the whole street side")


DATES.update({
    "1106005595": (2008, 2016, "house under brown tiles with a gabled bay on two posts over the door"),
    "439609759": (1930, 1960, "small boarded house with a glazed veranda under its gable"),
    "252116191": (1978, 1992, "tall block house of two storeys over a high basement, rendered later with painted diamonds"),
    "440236260": (1995, 2010, "house of level russet boards with a loggia in its gable"),
    "440049857": (1960, 1980, "long store of white blocks, being rebuilt in August 2024"),
    "440050224": (1970, 1985, "office block of the works yard, half of it rendered white"),
})


def diamond(line, s, y, w, h, fill, rim=WHITE, out=.03, edge=.05):
    """A painted lozenge with a pale outline."""
    ring_ = lambda a, b: [(s - a, y), (s, y - b), (s + a, y), (s, y + b)]  # noqa: E731
    return [face(line, ring_(w / 2 + edge, h / 2 + edge * h / w), rim, out=out)] + ([face(line, ring_(w / 2, h / 2), fill, out=out + .012)] if fill else [])


def malinowa(street):
    """Four houses of Malinowa and its corners."""
    sep = houses(street("ulica Malinowa", "2024-09"))
    # 4
    sand, tile, trim, wood, brick = "#dcc48c", "#57504e", "#3a3432", "#6d4334", "#7a5344"
    F, W, D, R, L, P = wall(10.1, 0, 3.8), wall(3.8, .6), wall(4.0, -1.2, 7.0), side(13.9, 7.9), ((0, 7.3), (0, .6)), wall(4.0, 0, 7.0)
    b = hips(3.8, 13.9, 0, 7.9, 3.5, 7.35, tile, over=.65) + hips(0, 9.0, .6, 7.3, 3.35, 6.35, tile, over=.65) + gablet(7.0, 11.0, -1.2, 3.8, 2.65, 5.6, 7.1, sand, tile, over=.75, out=.55) + rear(6.9, 10.5, 4.2, 8.0, 3.0, 5.4, 7.0, sand, tile, over=.6, out=.5)
    b += [pitch(6.25, 4.92, 9.0, 6.98, -1.82, -1.74, trim, .3), pitch(9.0, 6.98, 11.75, 4.92, -1.82, -1.74, trim, .3)] + [prism([(t + .16 * x, -.95 + .16 * z) for x, z in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], .2, 2.7, brick) for t in (7.25, 10.75)]
    b += arched(D, 1.85, 1.2, 3.45, 5.3, wood, "#5f7286", 3, .55) + leaf(P, 2.0, .98, .3, 2.35, "#74402c", wood) + lit(wall(10.1, 0, 3.8), [(2.02, 1.55, .87, 2.4, 2), (8.55, 1.4, .92, 2.4, 2)], wood) + [on(wall(10.1, 0, 3.8), 1.24, 2.8, 1.35, 2.5, "#8f4a34", out=.12), on(wall(10.1, 0, 3.8), 7.85, 9.25, 2.35, 2.55, "#8f4a34", out=.12)] + joints(wall(10.1, 0, 3.8), 1.24, 2.8, [1.45 + .12 * k for k in range(9)], "#7a3c2a", .135)
    b += gate_panel(W, .5, 3.0, 2.25, "#4a2f2a", "#3a2522") + lit(R, [(2.4, 1.5, .9, 2.4, 2), (5.8, 1.5, .9, 2.4, 2)], wood) + lit(L, [(3.4, 1.0, 1.0, 2.2, 1)], wood) + [slab(6.4, 11.4, -2.0, 0, 0, .15, "#6a6260"), slab(6.7, 11.1, -1.6, 0, .15, .3, "#6a6260"), slab(-1.0, 6.2, -14.0, .6, 0, .04, "#9a9692")]
    b += stack(4.9, 3.3, 6.2, 8.0, brick, .75, .6) + skylight(5.6, .75, (0, 3.5), (3.95, 7.35), "#b9c6cc") + skylight(3.0, 1.35, (.6, 3.35), (3.95, 6.35), "#b9c6cc") + skylight(9.9, 2.8, (0, 3.5), (3.95, 7.35), "#4a5358") + pipes([(3.75, -.1), (13.8, -.1)], 3.0, trim)
    red = "#8f3a30"
    b += lane((-6.0, -14.9), (4.2, -14.8), "pales", red, None, ("#aaa49a", .15), 1.6, 2.6) + gate((4.4, -14.8), (5.6, -14.8), 1.6, red, fill="panel") + lane((5.8, -14.8), (19.0, -14.6), "pales", red, None, ("#aaa49a", .15), 1.6, 2.6)
    b += [q for t, d, w, h in ((-2.4, -8.8, 1.4, 2.7), (-.4, -8.2, 1.4, 2.7), (2.0, -7.4, 1.35, 2.6), (3.6, -7.0, 1.35, 2.7), (13.4, -11.4, 1.3, 2.5)) for q in cypress(t, d, w, h)] + [q for t in (7.0, 9.6, 12.0, 15.0, 17.2) for q in tree(t, -12.6, 1.3, .4, 3.9, ("#6d8a40", "#7a9a4a", "#5f7a38"))]
    sep("1106005595", "Dom z łukowym oknem nad wejściem, ul. Malinowa 4", "a sand-coloured house under hipped roofs of dark brown tiles: over the door a gabled bay with a tall arched window stands on two round posts; brown roller cases, a lower wing with the garage on the left, a brown chimney; a close fence of red-brown pales, with thujas and young hornbeams behind it.",
        [22.9658665, 53.8482321], 13.9, 7.9, colors(sand, tile, wood, "#8f7a68", chimney=brick), 3.1, b, cap=[4.2, 13.4, .5, 7.4], low=[(-1, 3.78, -1, .58, 0), (-1, 3.78, 7.32, 9, 0)], seen="the front")
    # the boarded house behind the hedge
    straw, umber, black, white = "#c9bb97", "#4f352c", "#3a322e", "#dfe0dc"
    V, L, M = wall(3.6), ((0, 13.4), (0, 0)), wall(3.5, 2.6, 3.6)
    b = [slab(0, 3.6, 0, 2.7, .9, 4.2, straw), slab(0, 3.6, 0, 2.7, 0, .9, "#8f8a80")] + [body([(0, 4.1), (3.6, 4.1), (3.6, 4.75), (1.8, 6.3), (0, 4.75)], 0, 2.8, straw)] + [pitch(-.65, 4.2, 1.8, 6.32, -.35, 2.8, umber, .12), pitch(1.8, 6.32, 4.25, 4.2, -.35, 2.8, umber, .12)]
    b += [q for q in gabled(7.1, 13.4, (4.75, 5.1), (3.9, 7.65), straw, "#5a4038", base=3.9, front=2.6, over=.5, out=.3, back=.4, verge="#33281f")] + [on(M, 0, 3.5, 3.9, 5.2, black, out=.04, pattern="timber_upright"), face(M, [(-1.4, 5.2), (3.45, 5.2), (.3, 7.5)], black, out=.05, pattern="timber_upright")] + [slab(5.4, 7.2, 5.0, 8.4, 4.4, 7.0, black, pattern="timber_upright"), sheet(4.0, 7.5, 4.8, 8.6, 7.6, 7.0, "#5a4038", axis="t", over=0)] + [wedge(7.1, 9.2, 6.2, 9.1, 0, 4.1, 3.6, straw, axis="t"), sheet(7.1, 9.2, 6.2, 9.1, 4.15, 3.65, "#5a4038", axis="t", over=.2)]
    b += [on(V, 0, 3.6, 4.72, 4.82, umber, out=.05), on(V, 0, 3.6, 4.1, 4.72, straw, out=.02, pattern="timber"), face(V, [(.03, 4.82), (3.57, 4.82), (1.8, 6.25)], straw, out=.03, pattern="timber_upright"), on(V, -.03, 3.63, 2.38, 2.46, umber, out=.06)] + lit(V, [(1.75, .82, 5.0, 6.0, 2)], white, case=umber, wide=.09)
    b += [q for k in range(4) for q in lit(V, [(.46 + .89 * k, .82, 2.5, 4.02, 2)], white, glass="#8f9aa0")] + joints(V, .05, 3.55, [2.72, 3.8], white, .1, .03) + lit(((0, 2.7), (0, 0)), [(1.35, 2.3, 2.5, 4.02, 5)], white, glass="#8f9aa0") + lit(((0, 13.4), (0, 2.7)), [(3.0, 1.0, 2.3, 3.7, 2), (7.6, 1.0, 2.3, 3.7, 2)], umber) + stack(4.3, 7.0, 7.0, 8.5, "#7a4a3a", .7, .6, pattern="brick")
    b += tree(9.2, -.8, 3.6, 1.2, 6.2, ("#7a9a44", "#8aaa50", "#6d8a3c")) + thujas((-6.0, -6.6), (13.0, -7.2), 22, 1.35, 2.35) + spruce(-3.6, -1.0, 2.6, 6.0, "#5f7f84")
    sep("439609759", "Dom z desek z oszkloną werandą, ul. Malinowa", "a small old house of cream boards, upright in the gable and level below: under the gable a veranda glazed all across with small panes, a white window in a brown frame above it, a taller part of dark boards behind; a high thuja hedge hides its foot and a lime tree the right half.",
        [22.9675197, 53.8503446], 9.2, 13.4, colors(straw, "#5a4038", white, "#8f8a80", chimney="#7a4a3a"), 3.95, b, cap=[.3, 6.8, 3.0, 11.0], low=[(-1, 3.7, -1, 2.6, 0), (3.5, 10, -1, 2.52, 0), (7.12, 10, -1, 14, 0), (3.62, 10, 11.2, 14, 0)], seen="the gable")
    # the corner of Zygmuntowska
    chalk, blush, clay, rock, iron, rust = "#ece2d8", "#dcc2ae", "#c79c83", "#c9ad8c", "#33302e", "#5a3a30"
    A, G, J, R, L, S = wall(4.9), wall(4.7, .9, 4.9), ((4.9, 0), (4.9, .9)), ((9.6, .9), (9.6, 5.8)), left(9.6), wall(4.0, 5.8, 9.6)
    b = hips(0, 9.6, .4, 10.4, 9.4, 11.6, "#6d3f38", over=.55) + [slab(-.05, 4.95, -.5, 2.0, 9.12, 9.3, "#3a2e2c"), slab(-.12, 5.0, -.12, 3, 8.9, 9.12, "#f0e8de"), slab(4.8, 9.72, .78, 3, 8.9, 9.12, "#f0e8de")] + [slab(9.6, 13.6, 5.8, 11.6, 7.9, 8.1, chalk), sheet(9.4, 13.8, 4.0, 11.8, 8.15, 8.75, "#6d3f38", over=.1), slab(9.7, 13.6, 4.2, 5.8, 7.5, 8.15, "#5a382c", pattern="timber")]
    b += foot((A, G, J, R, L, S), 2.6, rock, .03) + [q for line, n in ((A, 4.9), (G, 4.7), (R, 4.9), (L, 9.6)) for q in blockwork(line, .02, n, 0, 2.6, "#a88c6d", .52, .62, .045)] + [on(q, 0, n, 8.0, 8.9, blush, out=.015) for q, n in ((A, 4.9), (G, 4.7), (R, 4.9), (L, 9.6))] + [on(A, 0, 4.9, 2.6, 8.0, blush, out=.01), on(R, 0, 4.9, 2.6, 8.0, blush, out=.01)]
    b += [q for line, a, z in ((A, .35, 4.55), (R, .5, 4.3)) for q in (on(line, a, z, 2.85, 2.91, WHITE), on(line, a, z, 7.85, 7.91, WHITE), on(line, a, a + .06, 2.85, 7.9, WHITE), on(line, z - .06, z, 2.85, 7.9, WHITE))]
    b += [q for y in (4.3, 6.75) for s in (1.95, 2.75) for q in diamond(A, s, y, 1.5, 1.95, clay)] + [q for y in (4.25, 6.75) for s in ((2.2, 2.8) if y > 5 else (2.5,)) for q in diamond(R, s, y, 1.2, 1.9, clay)] + [q for line, at in ((A, (.8, 2.45, 4.1)), (G, (.8, 2.4, 4.0)), (R, (1.3, 3.6)), (L, (1.0, 3.2, 5.4, 7.6))) for s in at for q in diamond(line, s, 8.45, .55, .55, blush, out=.035)]
    b += lit(G, [(1.4, .72, 6.28, 7.58, 1), (3.5, 1.3, 6.95, 7.6, 1), (1.45, .74, 3.46, 4.83, 1), (3.5, 1.3, 4.12, 4.8, 1), (1.4, .82, 1.15, 2.2, 1), (3.5, 1.4, 1.4, 2.2, 1)], WHITE, sill="#7a5244") + lit(R, [(3.3, .8, 7.9, 8.5, 1)], rust) + leaf(S, .7, .9, 2.65, 4.7, "#33383a", WHITE, ((.2, .8, .4, .95),)) + lit(S, [(2.4, 1.5, 3.4, 4.9, 2), (2.2, 1.9, 5.5, 7.5, 3), (2.0, 1.4, .8, 2.0, 2)], WHITE)
    b += deck(9.6, 13.6, 4.3, 5.8, 5.35, "#ded2c4", iron, ends=(False, True)) + steps(9.75, 10.85, 1.2, 4.6, 2.6, 13, "#9a8f86", iron) + [slab(9.7, 13.6, 4.4, 5.8, 2.4, 2.6, "#9a8f86")] + grid(((10.9, 4.45), (13.6, 4.45)), 0, 2.7, 2.6, 1.0, "iron", iron)
    b += lit(L, [(2.2, 1.5, .8, 2.1, 2), (5.8, 1.3, .9, 2.1, 2), (2.2, 1.5, 3.4, 4.9, 2), (2.2, 1.5, 6.1, 7.6, 2)], WHITE) + [slab(-1.2, 0, 4.4, 9.0, 2.45, 2.65, "#c9beb2")] + grid(((-1.15, 9.0), (-1.15, 4.4)), 0, 4.6, 2.65, .95, "iron", "#8a4a3c") + stack(5.9, 4.4, 10.6, 12.6, "#cfc2b0", 1.0, .7, pattern="brick") + pipes([(9.68, .8), (.08, -.1)], 8.9, rust)
    pink, ore = ("#d0a596", .55), "#4a3028"
    b += lane((-6.0, -7.4), (6.4, -5.5), "iron", ore, None, pink, 1.35, 3.2) + gate((6.7, -5.4), (8.6, -5.2), 1.45, ore) + gate((8.9, -5.15), (11.1, -4.85), 1.45, ore, n=15) + gate((11.1, -4.85), (13.4, -4.5), 1.45, ore, n=15) + lane((13.7, -4.4), (24.0, -2.9), "iron", ore, None, pink, 1.35, 3.0) + lane((-6.0, 8.0), (-6.0, -7.4), "iron", ore, None, pink, 1.35, 3.2)
    b += tree(15.4, -1.4, 4.6, 1.2, 6.2, ("#5f8038", "#6d9044", "#557534")) + spruce(-3.6, -3.4, 5.2, 10.5, "#7a969a") + [slab(6.6, 13.4, -4.8, .8, 0, .04, "#b0a596")] + clump(.6, -1.2, 1.9, 1.6, "#4f6a38", "#5d7a44") + pots(8.0, 9.2, .55, 1.25, 3, "#c04a34")
    sep("252116191", "Wysoki dom z malowanymi rombami, ul. Malinowa, róg Zygmuntowskiej", "a tall pale house on a high base of sandy stone: broad fields of blush plaster framed in white lines, large interlocking lozenges on the front and on the side, a row of small ones under the white cornice; steps along the side lead to a door on the first floor under an iron balcony. A great blue spruce hides the left side, whose windows are partly guessed.",
        [22.9649400, 53.8477510], 13.6, 11.6, colors(chalk, "#6d3f38", WHITE, rock, chimney="#cfc2b0"), 8.9, b, cap=[.3, 9.3, 1.2, 9.4], low=[(9.62, 15, -1, 5.78, 0), (9.62, 15, 5.8, 12, 7.9), (4.92, 9.6, -1, .88, 0), (-1, 4.48, 9.62, 13, 0), (-1, 9.08, 10.62, 13, 0)], seen="the front, the right side and part of the left one")
    # the boarded house on the corner of Nowomiejska
    madder, choc, ruby = "#6d3a34", "#5a4640", "#4a2624"
    F, E, W = wall(8.2, 0, 1.8), ((10.0, 0), (10.0, 7.2)), ((1.8, 7.2), (1.8, 0))
    b = [slab(1.8, 10.0, 0, 7.2, 0, 3.6, madder, pattern="timber"), slab(1.72, 10.08, -.25, 7.3, 3.6, 5.0, madder, pattern="timber")] + grained(saddle(1.8, 10.0, 0, 3.7, 7.2, 5.3, 7.9, 5.4, 4.9, madder, choc, .55, (.75, .75)), madder, "timber")
    b += [slab(0, 7.7, 7.1, 11.0, 0, 3.3, madder, pattern="timber")] + grained([body([(0, 3.2), (7.7, 3.2), (7.7, 3.4), (3.5, 6.5), (0, 3.7)], 7.0, 11.0, madder)], madder, "timber") + [pitch(-.5, 3.28, 3.5, 6.55, 6.7, 11.5, choc, .14), pitch(3.5, 6.55, 8.2, 3.05, 6.7, 11.5, choc, .14)]
    b += lit(F, [(5.7, 1.05, 2.1, 3.4, 2), (2.0, 1.05, 2.1, 3.4, 2)], WHITE, case=ruby, wide=.09) + lit(E, [(5.25, 1.35, 4.65, 6.35, 2), (5.2, 1.2, 1.9, 3.2, 2)], WHITE, case=ruby, wide=.09) + [on(((10.08, 0), (10.08, 7.2)), 1.3, 4.2, 3.75, 6.1, "#2f1c1a", out=.03)] + lit(((10.08, 0), (10.08, 7.2)), [(2.9, 1.6, 3.95, 5.95, 2)], WHITE, out=.05) + [on(((10.08, 0), (10.08, 7.2)), .4, 4.6, 3.5, 3.72, ruby, out=.45), on(((10.08, 0), (10.08, 7.2)), .5, 4.4, 1.6, 3.4, "#2a1a18", out=.03)] + balusters(((10.5, 1.2), (10.5, 4.3)), 0, 3.1, 3.72, 1.0, ruby)
    b += lit(W, [(4.9, 1.25, 4.6, 6.4, 2), (2.0, .7, 5.2, 6.2, 1), (4.0, 1.1, 2.0, 3.3, 2)], WHITE, case=ruby, wide=.09) + [pitch(10.0, 3.6, 11.6, 3.0, 3.3, 7.6, choc, .12)] + [slab(11.1, 11.25, d, d + .15, 0, 3.15, ruby) for d in (3.6, 7.2)] + stack(5.6, 5.0, 6.8, 8.6, "#7a4a3a", .7, .6, pattern="brick") + pipes([(1.75, -.3), (9.95, -.3)], 4.9, ruby)
    b += thujas((-4.6, -6.2), (16.0, -5.8), 24, 1.3, 2.3, ("#3f6a34", "#4a783c", "#355c2e")) + thujas((16.6, -5.0), (17.0, 9.0), 16, 1.3, 2.3, ("#3f6a34", "#4a783c", "#355c2e")) + [q for t, d, h in ((5.2, -4.4, 5.8), (6.7, -4.7, 5.2), (11.8, -3.2, 5.6), (-3.0, -4.6, 4.2)) for q in cypress(t, d, 2.2, h)]
    sep("440236260", "Dom z rdzawych desek z loggią w szczycie, ul. Malinowa, róg Nowomiejskiej", "a house of level russet boards under a wide roof of brown tiles: an upper band stands out over the ground floor, a loggia with turned balusters is cut into the right gable beside a white window; a second gable looks to the garden; all round a clipped thuja hedge higher than a man, with some thujas left to grow tall.",
        [22.9677432, 53.8507764], 11.2, 11.0, colors(madder, choc, WHITE, "#7a6a60", chimney="#7a4a3a"), .05, b, cap=[4, 6, 3, 5], low=[(-1, 13, -1, 13, 0)], seen="the front above the hedge and both gables")


def torfowa(street):
    """The works yard at Torfowa: a long store and an office block."""
    sep = houses(street("ulica Torfowa", "2024-08"))
    raw, green, glass_, pale, tin = "#b9b3aa", "#6f7a58", "#6f8078", "#c9c5bd", "#aab6bc"
    F, R, L, B = wall(91.9), ((91.9, .4), (91.9, 19.2)), left(19.2), ((91.9, 19.2), (0, 19.2))
    b = saddle(0, 91.9, 0, 10.2, 19.2, 5.15, 6.75, 5.1, 4.6, raw, tin, .5, (.35, .45), .1) + [on(R, 0, 18.8, 0, 5.0, green, out=.04, pattern="timber_upright"), face(R, [(0, 5.0), (18.8, 5.0), (9.6, 6.55)], green, out=.04, pattern="timber_upright")]
    b += blockwork(F, .05, 59, 0, 4.5, "#8f897f", .4, 1.15) + joints(F, 59, 91.8, [.24 * k for k in range(1, 18)], "#9a9489", .015, .022) + [on(F, 0, 91.9, 4.42, 4.62, "#8a8479", out=.05), on(F, 0, 91.9, 4.2, 4.27, "#33302e", out=.09), slab(0, 91.9, -.6, -.5, 4.78, 4.95, "#3a3634")]
    hole, bar = "#2b2a29", "#a9b0ac"
    b += [on(F, 4.1, 8.1, .02, 3.95, hole, out=.03), on(F, 3.1, 4.1, 0, 4.0, pale, out=.03), on(F, 8.1, 8.8, 0, 4.0, pale, out=.03)] + [on(F, s - w / 2, s + w / 2, y0, y1, hole, out=.035) for s, w, y0, y1 in ((2.7, .75, 2.1, 4.0), (9.1, .65, 2.1, 4.0), (12.0, 2.45, 1.7, 3.95), (16.3, 2.6, 1.7, 3.95), (20.4, 2.7, 1.7, 3.95), (24.3, 2.6, 2.85, 3.95), (23.75, 1.15, .02, 2.4))]
    b += lit(F, [(28.3, 2.6, 1.3, 3.95, 4), (32.1, 2.1, 1.3, 3.95, 4), (36.1, 2.5, 1.3, 3.9, 4), (40.0, 2.6, 1.3, 3.9, 4), (51.4, 2.2, 1.5, 3.85, 3)], "#8a8f8a", glass="#5d6a70") + joints(F, 27.0, 41.4, [2.15, 3.05], "#8a8f8a", .11, .05) + lit(F, [(43.5, 1.7, 1.8, 3.85, 2), (47.3, 1.8, 1.8, 3.85, 2)], WHITE)
    b += [q for s, w in ((54.9, 3.4), (64.3, 2.6), (69.9, 4.3), (76.1, 5.1), (82.0, 4.4), (88.1, 5.2)) for q in [on(F, s - w / 2, s + w / 2, 2.7, 3.72, glass_, out=.035)] + [on(F, s - w / 2 + .3 * k, s - w / 2 + .3 * k + .03, 2.7, 3.72, "#93a39b", out=.052) for k in range(1, int(w / .3))] + joints(F, s - w / 2, s + w / 2, [2.95, 3.2, 3.45], "#93a39b", .052)]
    b += [on(F, 59.0, 61.0, 1.5, 3.85, "#b08a5c", out=.05), on(F, 89.5, 90.7, .1, 2.3, hole, out=.04), on(((90.7, 0), (91.9, -.35)), 0, 1.2, .1, 2.35, "#3a4a70", out=.04), on(F, 68.8, 70.1, 0, 2.1, hole, out=.04), on(((68.0, -1.2), (68.8, 0)), 0, 1.4, 0, 2.05, "#4a4a48", out=.03)] + pipes([(s, -.12) for s in (27.0, 42.0, 57.6, 85.1, 91.7)], 4.6, "#4a3f3a", .12) + [slab(83.2, 83.4, -.45, -.25, 1.4, 6.1, "#2f2c2a"), slab(66.0, 66.4, 6.0, 6.4, 6.0, 7.1, "#8f9699"), slab(58.0, 58.4, 6.0, 6.4, 6.0, 7.1, "#8f9699")]
    b += [slab(0, 91.9, -9.0, -.02, 0, .03, "#cdb797")] + [prism([(t + 1.5 * x, -7.2 + .7 * z) for x, z in ((1, 0), (.5, 1), (-.5, 1), (-1, 0), (-.5, -1), (.5, -1))], .25, .37, "#dfe0de") for t in (78.0, 74.6, 71.2, 67.8)] + lit(L, [(4.0, 2.4, 1.6, 3.6, 3), (9.6, 2.4, 1.6, 3.6, 3), (15.0, 2.4, 1.6, 3.6, 3)], "#8a8f8a") + tree(11.0, -9.5, 3.4, 3.0, 11.5, ("#8a9a4c", "#9aa85a", "#7a8a40"), "#dcd9d0") + tree(23.0, -10.5, 3.4, 3.0, 11.5, ("#8a9a4c", "#9aa85a", "#7a8a40"), "#dcd9d0")
    sep("440049857", "Długi magazyn w przebudowie, ul. Torfowa 2", "a store ninety metres long of white blocks and bricks under a low roof of bare sheet: at one end bands of glass bricks high under the eave, in the middle barred windows, at the other end openings newly broken and still empty; the end wall is clad in green sheet. The sign beside it is left out.",
        [22.9762651, 53.8309518], 91.9, 19.2, colors(raw, tin, "#8a8f8a", "#9a9489"), 4.6, b, seen="the whole side towards the street and the right end")
    # the offices
    lime, dun, stone_, canopy = "#e2e1dc", "#a59d90", "#d5d5d1", "#a59f8c"
    F, R, L, B = wall(12.4), ((12.4, 0), (12.4, 24.8)), left(24.8), ((12.4, 24.8), (0, 24.8))
    b = [wedge(-.0, 12.4, 0, 24.8, 8.3, 9.05, 8.55, lime), sheet(0, 12.4, 0, 24.8, 9.1, 8.6, "#5f5a56", over=.12, thick=.1)] + [on(L, 0, 24.8, 0, 8.6, dun, out=.025), on(F, 0, 12.4, 0, 8.95, stone_, out=.02)]
    at = [23.2 - 1.72 * k for k in range(14)]
    b += lit(L, [(24.8 - s, .95, y0, y1, 1) for y0, y1 in ((3.3, 4.85), (6.75, 8.3)) for s in at if not (y0 > 6 and abs(s - 9.44) < .1)] + [(24.8 - s, .85, .5, 1.35, 1) for s in at[2:]], WHITE, out=.06, glass="#5f6f7a") + [on(L, 24.8 - 9.44 - .48, 24.8 - 9.44 + .48, 6.75, 8.3, "#cdbfae", out=.05, pattern="brick")] + [on(L, 0, 24.8, y, y + .06, "#8a8276", out=.04) for y in (2.9, 6.3)]
    b += lit(R, [(s, .9, y0, y1, 1) for y0, y1 in ((3.25, 4.85), (6.95, 8.4), (.28, 1.48)) for s in (.65, 2.25, 3.95, 5.6, 14.0, 15.7, 17.4, 19.1, 20.8, 22.5)] + [(8.4, 2.2, 7.6, 8.25, 1), (8.4, 2.2, 3.95, 4.6, 1), (8.4, 1.0, .5, 1.3, 1)], WHITE, glass="#5f6f7a") + lit(F, [(4.05, 1.65, 6.65, 8.85, 2), (9.6, 1.5, 3.2, 4.8, 2)], WHITE)
    b += [slab(12.4, 13.2, 10.1, 12.2, 0, 8.5, lime), slab(12.3, 15.4, 9.6, 12.7, 5.35, 5.6, "#c9c7c2"), slab(12.4, 15.2, 9.9, 12.4, 2.0, 2.2, "#b5b2aa"), slab(12.4, 13.4, 9.9, 12.4, 0, 2.0, "#9a958c", pattern="brick")] + grid(((15.15, 9.95), (15.15, 12.35)), 0, 2.4, 2.2, 1.0, "iron", "#8f9699") + leaf(((13.2, 10.1), (13.2, 12.2)), 1.05, 1.2, 2.25, 4.4, "#5f6f7a", WHITE)
    b += [sheet(6.8, 13.7, -6.4, -.02, 2.0, 6.15, canopy, over=0, thick=.07), sheet(3.4, 6.8, -6.4, -.02, 1.9, 6.05, "#9fa9ac", over=0, thick=.07)] + [q for k in range(6) for q in [sheet(6.8, 13.7, -6.4 + 1.06 * k, -6.36 + 1.06 * k, 2.09 + .69 * k, 2.12 + .69 * k, "#8a8474", over=0, thick=.03)]] + [slab(t, t + .12, -6.2, -6.08, 0, 2.1, "#c9c7c2") for t in (3.6, 6.8, 10.0, 13.4)] + [face(((13.65, -3.2), (13.65, 0)), q, "#5f5a52", out=.03, near=-.03) for q in ([(0, 4.0), (.1, 4.0), (3.2, 4.6), (3.2, 4.72)], [(1.6, 4.3), (1.72, 4.3), (1.72, 5.05), (1.6, 5.0)])]
    b += [slab(8.2, 12.4, -1.9, 0, 0, 2.2, lime)] + grid(((8.2, -1.85), (12.4, -1.85)), 0, 4.2, 2.2, 1.0, "iron", "#d9d9d5") + grid(((12.35, -1.85), (12.35, 0)), 0, 1.85, 2.2, 1.0, "iron", "#d9d9d5") + flight(5.4, 8.2, .2, 2.2, -1.9, -.8, "#c4c1ba", 10, "#d9d9d5") + pots(8.6, 12.2, -1.95, 2.95, 5, "#b86a50", "#8a7a4a") + pipes([(12.3, -.1), (.1, -.1)], 8.8, "#d0d2d0", .12)
    b += net((-2.0, -8.4), (16.0, -8.2), "#8f979a", high=1.6, gap=2.5) + [q for k in range(8) for q in cypress(.6 + 1.9 * k, -7.7, .75, 2.0 + .2 * (k % 3))] + [q for k in range(5) for q in cypress(15.6 + .3 * k, 7.0 + 1.5 * k, 2.0, 5.4, ("#7a7a3c", "#8a8644", "#6a6e38"))] + [slab(12.5, 15.4, .5, 8.8, 0, .04, "#b58f80")] + tree(-3.0, -2.6, 4.2, 3.4, 13.0, ("#5f8038", "#6d9044", "#557534"), "#6a5648")
    sep("440050224", "Biurowiec zaplecza przy Torfowej, ul. Wypusty 70", "a flat-roofed office block of two storeys over a high basement: rows of narrow white windows close together, the right side painted white and the left one still in brown-grey render with one window bricked up; before the rough end wall a sloping canopy of old corrugated sheet over a raised terrace with pots.",
        [22.9756749, 53.8303508], 13.2, 24.8, colors(lime, "#5f5a56", WHITE, "#b5b0a8"), 8.3, b, cap=[.3, 12.1, .3, 24.5], low=[(12.42, 14, -1, 10.08, 0), (12.42, 14, 12.22, 26, 0)], seen="the end towards the street and both long sides")


DATES.update({
    "1104997321": (1930, 1960, "house with a long back roof and a later bay carrying a terrace"),
    "1104997318": (1900, 1940, "small old house with a glazed porch, its walls painted with flowers"),
    "1104997310": (1995, 2010, "boarded house with a balcony gable on a high base"),
    "1104997350": (1930, 1960, "timber house of dark boards at the edge of the pine woods"),
})


def painted(line, s, y0, high, wide, blooms, stem="#8f8a4a"):
    """A flowering branch painted on a wall: a bent stem with side shoots and stars of petals, given as (across, up, size, colour) in shares."""
    at = lambda u, v: (s + wide * u, y0 + high * v)  # noqa: E731
    b, spine = [], ((-.05, 0), (.04, .25), (-.03, .5), (.05, .78), (0, 1.0))
    for (u0, v0), (u1, v1) in [*zip(spine, spine[1:]), *(((.0, .4), (u * .8, v - .03)) for u, v, _, _ in blooms if v < .8)]:
        (x0, z0), (x1, z1) = sorted((at(u0, v0), at(u1, v1)))
        b.append(face(line, [(x0, z0 - .025), (x1 + .01, z1 - .025), (x1 + .01, z1 + .025), (x0, z0 + .025)], stem, out=.022))
    for u, v, size, tone in blooms:
        x, z = at(u, v)
        for dx, dz in ((1, 0), (.31, .95), (-.81, .59), (-.81, -.59), (.31, -.95)):
            p, q = (-dz * size * .22, dx * size * .22), (dx * size, dz * size)
            b.append(face(line, [(x + p[0] * -1, z + p[1] * -1), (x + q[0], z + q[1]), (x + p[0], z + p[1])], tone, out=.032))
    return b


def wojciech(street):
    """The hamlet of Wojciech between the lakes, where the pictures are of May 2013."""
    sep = houses(street("the road through Wojciech", "2013-05"))
    # 28
    sage, zinc, oak = "#a9b8a4", "#8f9893", "#5e4c3e"
    B, S0, S1, M, R, L, D = wall(3.4, 0, 3.4), ((3.4, 2.2), (3.4, 0)), ((6.8, 0), (6.8, 2.2)), wall(10.1, 2.2), ((10.1, 2.2), (10.1, 17.5)), ((0, 14.4), (0, 2.2)), wall(3.8, 2.5, 3.2)
    b = [across(0, 10.1, [(2.2, 2.9), (9.1, 2.9), (9.1, 5.95), (6.6, 8.05), (2.2, 4.3)], sage), across(3.1, 10.1, [(9.0, 2.9), (17.5, 2.9), (17.5, 2.95), (9.0, 5.95)], sage), across(0, 3.2, [(9.0, 2.9), (14.4, 2.9), (14.4, 4.1), (9.0, 5.95)], sage)]
    b += [sheet(-.3, 10.4, 1.85, 6.6, 4.0, 8.1, zinc, over=0), sheet(-.3, 10.4, 6.6, 9.1, 8.1, 5.98, zinc, over=0), sheet(3.0, 10.4, 9.1, 17.9, 5.98, 2.8, zinc, over=0), sheet(-.3, 3.0, 9.1, 14.8, 5.98, 4.0, zinc, over=0)] + seams(-.3, 10.4, 1.85, 6.6, 4.0, 8.1, "#7f8883", .75) + rear(2.7, 6.4, 7.0, 17.0, 3.0, 5.4, 7.1, sage, zinc)
    b += [wedge(3.2, 7.0, 2.45, 6.4, 4.2, 6.95, 7.95, sage), sheet(3.05, 7.2, 2.0, 6.6, 6.95, 8.1, zinc, over=0), on(D, .3, 3.0, 4.6, 6.6, "#8a4a38", out=.03, pattern="timber_upright")] + lit(D, [(1.1, 1.0, 5.0, 6.4, 2)], WHITE, out=.06) + leaf(D, 2.4, .85, 4.45, 6.45, "#7d3f30", WHITE, ((.2, .8, .35, .92),))
    b += [slab(3.4, 6.8, 0, 2.3, 0, 4.2, sage), slab(3.2, 7.0, -.2, 2.3, 4.2, 4.36, "#8f9893"), slab(3.15, 7.05, -.28, -.2, 4.18, 4.34, "#a5aaa8")] + [q for line, n in ((wall(3.6, -.1, 3.3), 3.6), (((3.3, 2.3), (3.3, -.1)), 2.4), (((6.9, -.1), (6.9, 2.3)), 2.4)) for q in [on(line, .02, n - .02, 4.45 + .26 * k, 4.68 + .26 * k, oak, out=.02, near=-.02, pattern="timber") for k in range(4)] + [on(line, s, s + .08, 4.36, 5.5, "#3f3630", out=.04, near=-.04) for s in (.02, n / 2, n - .1)]]
    b += lit(B, [(.95, .85, 1.9, 3.75, 1), (2.45, .85, 1.9, 3.75, 1)], WHITE, case="#b8ada6", wide=.08) + lit(S1, [(1.1, 1.2, 1.9, 3.65, 2)], WHITE, case="#b8ada6", wide=.08) + lit(M, [(2.0, 1.45, 1.9, 3.4, 2), (8.2, 1.0, 1.9, 3.6, 2)], WHITE) + lit(R, [(4.9, 1.15, 4.55, 5.95, 2), (7.4, 1.2, 1.8, 2.75, 2), (11.4, 1.2, 1.8, 2.75, 2)], WHITE) + lit(S0, [(1.4, .55, 1.9, 3.3, 1)], WHITE)
    b += dish(3.0, .3, 6.3, .8, None, "#7f8480") + dish(-.45, 1.2, 4.0, .75, None, "#7f8480") + stack(4.4, 7.0, 7.6, 9.0, "#8a4a38", .6, .6, pattern="brick") + pipes([(3.35, -.14), (6.85, -.14), (.1, 2.05)], 4.2, "#a5aaa8") + [slab(1.0, 1.05, 6.6, 6.65, 8.0, 10.4, "#6a6e70")]
    rust, field = "#53303a", ("#a9a098", "#8f8780", "#b5aba0", "#7f7872")
    b += lane((-7.0, -2.9), (11.4, -1.9), "iron", rust, None, None, 1.35, 3.0) + lane((11.4, -1.9), (13.8, 17.0), "iron", rust, None, None, 1.35, 3.0) + rubble(((-7.0, -3.0), (11.2, -2.02)), 0, 18.0, 0, .4, "#7a6f60", field, .5, .14)
    b += thujas((-6.8, -2.0), (10.6, -1.1), 21, 1.0, 2.1, ("#4f6f3a", "#5d7c44", "#456234")) + thujas((11.0, .4), (12.8, 15.5), 19, 1.25, 1.9, ("#4f6f3a", "#5d7c44", "#456234"))
    sep("1104997321", "Dom z tarasem na wykuszu, Wojciech 28", "a pale green house whose back roof runs far down to the garden: before it a square bay with tall windows carries a terrace behind level boards, reached from a dormer; two big satellite dishes; iron pales on a low bank of field stones, almost hidden in a thuja hedge.",
        [23.0700956, 53.8631103], 10.1, 17.5, colors(sage, zinc, WHITE, "#8f9a8c", chimney="#8a4a38"), 2.95, b, cap=[.4, 9.7, 3, 14], seen="the front and the right side", low=[(-1, 3.38, -1, 2.18, 0), (6.82, 12, -1, 2.18, 0), (-1, 3.08, 14.42, 19, 0)])
    # 7
    mint, rust, maroon, teal, dusk, felt = "#a9c4be", "#94493c", "#7d3230", "#5fa090", "#4a3a34", "#6a6864"
    F, C, V, P, R = wall(6.1, 0, 2.3), ((2.3, 1.3), (2.3, 0)), ((0, 5.5), (0, 1.3)), wall(2.3, 1.3), ((8.4, 0), (8.4, 8.0))
    b = gabled(8.4, 8.0, (2.5, 2.5), (5.35, 5.5), mint, rust, base=2.1, t0=2.3, over=.5, out=.35, back=.35, verge="#6a4a40", thick=.1) + [face(F, [(-.1, 2.3), (6.2, 2.3), (5.9, 2.75), (3.05, 5.35), (.2, 2.75)], dusk, out=.05, pattern="timber_upright"), slab(2.2, 8.5, -.32, -.02, 2.2, 2.3, "#6f6a64")]
    b += [pitch(-.4, 1.9, 2.95, 3.15, 1.0, 5.75, felt, .1)] + [face(P, [(0, 1.95), (2.3, 1.95), (2.3, 2.8)], "#6f9a98", out=.0, near=-4.2)] + [slab(0, 2.3, 1.3, 5.5, 0, 1.95, "#c3d2cc")]
    b += [on(V, 0, 4.2, .0, .72, "#c9d6d2", out=.03, pattern="timber_upright"), on(P, 0, 2.3, .0, .72, "#c9d6d2", out=.03, pattern="timber_upright"), on(P, 0, 2.3, 1.72, 1.95, "#7fb0a8", out=.03), on(V, 0, 4.2, 1.72, 1.95, "#7fb0a8", out=.03)]
    for line, s0, s1, n in ((V, .1, 1.35, 4), (V, 2.45, 4.1, 5), (P, .12, 2.18, 6)):                       # the panes of the porch, in maroon frames
        b += [on(line, s0, s1, .74, 1.72, maroon, out=.05), on(line, s0 + .08, s1 - .08, .82, 1.64, "#8d99a6", out=.065)] + [on(line, s0 + (s1 - s0) * k / n - .02, s0 + (s1 - s0) * k / n + .02, .82, 1.64, "#c9b0a4", out=.075) for k in range(1, n)]
    b += [on(V, 1.45, 2.35, .05, 1.8, teal, out=.06), on(V, 1.6, 2.2, .85, 1.7, "#8d99a6", out=.075)] + trellis(V, 1.55, 2.25, .1, .75, .16, "#8fc0b2", .03)
    b += lit(F, [(1.75, .82, .45, 1.9, 1), (4.35, .82, .45, 1.9, 1)], maroon, case=maroon, wide=.08, sill=maroon, glass="#5f6f70") + [on(F, s - .41, s + .41, 1.45, 1.52, maroon, out=.12) for s in (1.75, 4.35)] + [on(F, s - .03, s + .03, .45, 1.45, maroon, out=.12) for s in (1.75, 4.35)]
    b += [on(F, 0, .3, 0, 2.2, maroon, out=.06), on(C, 1.0, 1.3, 0, 2.2, maroon, out=.06), on(F, 5.95, 6.1, 0, 2.2, maroon, out=.05)] + diamond(C, 1.15, 1.25, .2, .6, "#4f9a6a", "#4f9a6a", .07, .0) + lit(F, [(3.1, .72, 3.35, 4.45, 2)], "#4a4644", case="#3a302c", wide=.08, out=.07, glass="#6a7274")
    blue, violet, pink_ = "#3f62a8", "#8f94c4", "#b5487a"
    b += painted(C, .5, .55, 1.4, .8, ((0, 1.0, .2, blue), (-.42, .82, .2, blue), (.35, .85, .13, pink_), (-.3, .45, .17, blue), (.3, .5, .15, pink_), (.38, .22, .17, violet), (-.05, .68, .11, pink_)))
    b += [q for s, w in ((.78, .7), (3.05, .75), (5.3, .5)) for q in painted(F, s, .35, 1.5, w, ((0, 1.0, .15, violet), (-.4, .8, .13, violet), (.4, .75, .12, "#c9a8bc"), (-.35, .5, .12, "#c9a8bc"), (.38, .45, .14, violet), (.1, .62, .1, pink_)), "#b5ac7a")]
    b += [slab(8.4, 10.9, .7, 4.8, 0, 2.0, mint), pitch(8.3, 2.75, 11.2, 1.95, .5, 5.0, "#a8605a", .1)] + lit(((10.9, .7), (10.9, 4.8)), [(2.0, 1.0, .7, 1.7, 2)], maroon) + lit(R, [(6.4, .8, .5, 1.85, 1)], maroon) + stack(5.3, 5.2, 5.0, 6.5, "#8a4030", .85, .7, cap="#8a4030", pattern="brick") + [slab(3.7, 3.82, 1.3, 1.42, 3.6, 5.6, "#8a4a38")]
    b += tree(-3.6, 3.0, 4.6, 1.2, 6.4, ("#6d8a40", "#7a9a4a", "#5f7a38")) + tree(-1.8, 6.4, 3.8, 1.0, 5.6, ("#5f7a34", "#6d8a40", "#557030"))
    sep("1104997318", "Dom malowany w kwiaty, Wojciech 7", "a tiny old house painted a pale blue-green, with flowering branches in blue, violet and pink on its walls between maroon windows; a glazed porch in maroon frames under a felt roof, a teal door, maroon corner boards with a green lozenge, a dark boarded gable under a rusty sheet roof. A tree hides the left end of the porch.",
        [23.0698952, 53.8638265], 10.9, 8.0, colors(mint, rust, maroon, "#8fa8a2", chimney="#8a4030"), 2.12, b, cap=[2.6, 8.1, .3, 7.7], low=[(-1, 2.28, -1, 9, 0), (8.42, 12, -1, 9, 0)], seen="the gable and the porch")
    # 9
    larch, moss, umber, white, base_ = "#9c5f34", "#53695a", "#4f2c22", "#e6e4de", "#c9cac6"
    F, G, L, R, S, B, U = wall(3.45, 0, 3.2), wall(3.4, 2.2, 6.7), ((0, 10.2), (0, 2.2)), ((10.1, 2.2), (10.1, 10.2)), ((6.65, 0), (6.65, 2.2)), ((10.1, 10.2), (0, 10.2)), wall(3.45, 2.2, 3.2)
    b = [slab(0, 10.1, 2.2, 10.2, 1.0, 3.7, larch, pattern="timber"), slab(3.2, 6.65, 0, 2.3, 1.0, 3.6, larch, pattern="timber"), slab(3.7, 7.5, 10.0, 12.9, 1.0, 3.6, larch, pattern="timber")] + foot((F, L, R, B, G), 1.0, base_, .02) + [slab(3.22, 6.63, .02, 2.2, 0, 1.0, base_)]
    b += grained(gapped(saddle(0, 10.1, 2.2, 6.2, 10.2, 3.95, 8.3, 4.0, 3.6, larch, moss, .55, (.65, .65)), 2.9, 7.0, 3.0), larch, "timber") + grained(gablet(3.2, 6.65, 2.2, 6.0, 3.6, 5.95, 7.55, larch, moss, over=.95, out=2.5), larch, "timber") + grained(rear(3.7, 7.5, 6.5, 12.9, 3.5, 4.8, 6.8, larch, moss, over=.6, out=.5), larch, "timber")
    b += [tent([(2.6, -.6), (7.25, -.6), (7.25, 2.3), (2.6, 2.3)], [(3.2, 2.2), (6.65, 2.2)], 3.5, 4.12, moss, under=umber), slab(3.1, 6.75, .15, 2.2, 3.9, 4.12, umber)]
    b += [q for t in (3.25, 6.45) for q in [slab(t, t + .16, .15, .31, 4.1, 6.0, larch)]] + [slab(3.1, 6.75, .12, .28, 6.0, 6.16, larch), slab(4.85, 5.0, .14, .28, 6.1, 7.3, larch), slab(4.2, 5.65, .13, .27, 6.62, 6.74, larch)] + [face(wall(3.45, .2, 3.2), q, larch, out=.05, near=-.05) for q in ([(.9, 6.1), (1.05, 6.1), (1.75, 6.8), (1.6, 6.8)], [(2.4, 6.1), (2.55, 6.1), (1.9, 6.8), (1.75, 6.8)])]
    for line, n in ((wall(3.4, .2, 3.25), 3.4), (((6.55, .2), (6.55, 2.2)), 2.0), (((3.3, 2.2), (3.3, .2)), 2.0)):                                               # crossed bars between level rails
        k_ = max(1, round(n / .85))
        b += [on(line, 0, n, y, y + .08, umber, out=.03, near=-.03) for y in (4.2, 5.05)] + [face(line, [(w * k + p, 4.28), (w * k + p + .08, 4.28), (w * k + q + .08, 5.05), (w * k + q, 5.05)], umber, out=.02) for w in [n / k_] for k in range(k_) for p, q in ((.02, w - .1), (w - .1, .02))]
    b += pots(3.4, 6.5, .12, 5.12, 8, "#b04a6a", "#7a9a50") + lit(F, [(1.12, .72, 1.75, 3.0, 1), (2.32, .72, 1.75, 3.0, 1)], "#a5642f", case=umber, wide=.13) + lit(G, [(1.5, 1.35, 1.65, 3.1, 2)], white, case=umber, wide=.13) + leaf(S, 1.4, .95, 1.0, 3.1, "#7d4326", umber) + leaf(U, 1.95, 1.7, 4.1, 5.95, umber, None, ((.08, .46, .05, .95), (.54, .92, .05, .95))) + [on(U, 2.3, 2.7, 4.2, 5.85, "#d9dad8", out=.09)]
    b += lit(L, [(2.6, 1.0, 1.7, 3.0, 2), (5.6, 1.0, 1.7, 3.0, 2), (4.0, .8, 5.2, 6.5, 1)], umber) + lit(R, [(2.4, 1.1, 1.7, 3.0, 2), (5.8, 1.1, 1.7, 3.0, 2), (4.0, 1.1, 5.0, 6.4, 2)], umber) + flight(9.0, 6.75, 0, 1.0, .6, 2.15, "#a59d92", 4) + stack(7.4, 6.0, 7.6, 9.0, "#a85a38", .8, .6, pattern="brick") + pipes([(3.15, -.08), (6.72, -.08), (.05, 2.1)], 3.5, umber) + dish(-.4, 1.4, 2.9, .5, None, "#d5d8da")
    pale_ = "#5c3a38"
    b += lane((-4.6, -4.4), (6.0, -3.2), "pales", pale_, None, None, 1.05, 2.4) + lane((6.0, -3.2), (12.4, .6), "pales", pale_, None, None, 1.05, 2.4) + gate((12.5, .7), (13.4, 1.3), 1.05, pale_, fill="panel")
    b += spruce(-2.6, .6, 4.6, 7.6, "#7d9c96") + tree(12.4, 2.4, 4.6, 2.6, 11.5, ("#7f9a4a", "#8daa58", "#6f8a40"), "#7a6048") + clump(.8, 1.0, 1.5, 1.7, "#6d8a40", "#7a9a4a") + [prism([(1.4 + .32 * x, .6 + .32 * z) for x, z in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], 0, .8, "#7a6048")]
    sep("1104997310", "Dom z desek z ukwieconym balkonem, Wojciech 9", "a house of level honey-brown boards on a high white base under green sheet tiles: a square bay by the entrance carries a balcony with crossed rails and flower boxes under a deep open gable on timber posts; dark brown window cases, steps to a side door; a low picket fence, a blue spruce and a larch.",
        [23.0709103, 53.8626894], 10.1, 12.9, colors(larch, moss, umber, base_, chimney="#a85a38"), .05, b, cap=[4, 6, 5, 7], low=[(-1, 12, -1, 14, 0)], seen="the front")
    # 5
    tar, wine, cream, white = "#533a2e", "#93453f", "#b5a27a", "#e6e4de"
    E, P, S, L, R, W = wall(4.1, 2.5), wall(4.0, 0, 4.1), ((4.1, 2.5), (4.1, 0)), ((0, 10.0), (0, 2.5)), ((10.3, 2.5), (10.3, 10.0)), wall(2.2, 2.5, 8.1)
    b = [slab(0, 10.3, 2.5, 10.0, 0, 3.4, tar, pattern="timber"), slab(4.1, 8.1, 0, 2.6, 0, 3.2, tar, pattern="timber"), slab(2.5, 6.8, 9.9, 13.0, 0, 3.0, tar, pattern="timber")]
    b += [across(0, 10.3, [(2.5, 3.3), (10.0, 3.3), (10.0, 3.95), (6.25, 6.7), (2.5, 3.95)], tar, pattern="timber_upright"), across(4.1, 8.1, [(0, 3.1), (2.6, 3.1), (6.1, 3.3), (6.1, 6.4), (0, 3.4)], tar, pattern="timber")]
    b += [sheet(-.45, 4.1, 2.0, 6.25, 3.58, 6.7, wine, over=0), sheet(8.1, 10.75, 2.0, 6.25, 3.58, 6.7, wine, over=0), sheet(4.0, 8.3, -.5, 6.25, 3.22, 6.74, wine, over=0), sheet(-.45, 10.75, 6.25, 10.5, 6.7, 3.58, wine, over=0), sheet(2.2, 7.1, 10.0, 13.4, 3.7, 2.9, wine, over=0)] + seams(-.45, 4.1, 2.0, 6.25, 3.58, 6.7, "#a5574f", .4) + seams(4.0, 8.3, -.5, 6.25, 3.22, 6.74, "#a5574f", .4) + seams(8.1, 10.75, 2.0, 6.25, 3.58, 6.7, "#a5574f", .4)
    b += [on(q, 0, n, 0, .95, "#4a3228", out=.03, pattern="timber_upright") for q, n in ((E, 4.1), (P, 4.0), (S, 2.5), (L, 7.5), (R, 7.5), (W, 2.2))] + [on(q, 0, n, .95, 1.05, "#3f2a22", out=.06) for q, n in ((E, 4.1), (P, 4.0), (S, 2.5), (L, 7.5), (R, 7.5), (W, 2.2))] + [on(q, 0, 7.5, 3.3, 3.42, "#3f2a22", out=.05) for q in (L, R)]
    b += lit(L, [(3.0, 1.45, 1.65, 3.05, 2)], white, case="#d5cfc4", wide=.06) + lit(L, [(3.75, .6, 4.55, 5.6, 1)], white) + lit(R, [(1.0, .5, 1.95, 2.85, 1)], white) + [on(R, .65, 1.35, 2.95, 3.2, "#6a3a38", out=.25)] + lit(R, [(3.3, 1.25, 1.65, 3.05, 2), (6.0, 1.1, 1.65, 3.05, 2)], white, case="#d5cfc4", wide=.06) + lit(R, [(4.0, .6, 4.55, 5.5, 1)], "#6a4a3a")
    b += lit(E, [(1.45, .9, 1.6, 3.0, 2)], white) + leaf(E, 3.3, .92, .3, 2.4, "#a5672f", "#5a3a2a") + [sheet(2.65, 3.95, 1.75, 2.5, 2.6, 2.95, wine, over=0, thick=.05), slab(2.6, 4.0, 1.3, 2.5, 0, .28, "#8a4a40")] + lit(P, [(1.4, .5, 1.9, 2.8, 1)], "#3f2a22") + stack(5.2, 6.4, 6.3, 7.6, cream, .7, .6, cap=cream, pattern="brick") + [slab(9.0, 9.05, 6.2, 6.25, 6.6, 9.6, "#6a6e70")] + pipes([(.05, 2.3), (10.25, 2.3)], 3.5, wine)
    b += net((-4.4, -.7), (2.6, -1.1), "#9aa09c", high=1.4, gap=2.6) + gate((2.7, -1.1), (3.7, -1.1), 1.5, "#b5bab8", fill="iron", n=5) + net((3.8, -1.1), (14.0, -1.2), "#9aa09c", high=1.4, gap=2.6) + net((14.0, -1.2), (16.0, 14.0), "#9aa09c", high=1.4, gap=2.6) + [slab(1.0, 3.8, -1.0, 1.3, 0, .05, "#a88a7c")]
    b += tree(.6, -.3, 2.2, .8, 2.9, ("#6d9a40", "#7aa84c", "#5f8a38"), "#8a7a68") + tree(-2.6, .6, 2.6, .8, 2.9, ("#6d9a40", "#7aa84c", "#5f8a38"), "#c9c5bc") + tree(9.6, -.2, 2.8, .6, 3.0, ("#6d9a40", "#7aa84c", "#5f8a38")) + clump(12.4, 4.6, 1.5, 1.2, "#5d8a3c", "#6d9a48")
    sep("1104997350", "Dom z ciemnych desek pod lasem, Wojciech 5", "a low timber house of dark brown boards, upright below and in the gables, level between, under a red ribbed sheet roof that runs lower over the projecting half of the front; white windows, a honey-coloured door under a tin hood, a cream brick chimney; fruit trees and a wire fence on concrete posts.",
        [23.0719434, 53.8644177], 10.3, 13.0, colors(tar, wine, white, "#4a3228", chimney=cream), .05, b, cap=[4, 6, 5, 7], low=[(-1, 12, -1, 14, 0)], seen="the front and both gables")


DATES.update({
    "244854895": (1975, 1992, "cube of two storeys on a high base, later insulated and painted green and white"),
    "244856033": (1960, 1990, "shed patched together from corrugated sheet"),
    "244856014": (1965, 1990, "flat-roofed block house in the depth of the plot, unfinished"),
    "1106005683": (2017, 2023, "new house with a flat-roofed garage before its gable"),
})


def nadrzeczna(street):
    """The last gaps of Nadrzeczna."""
    sep = houses(street("ulica Nadrzeczna", "2024-08"))
    # 54
    lime, white, slate, frame, coal = "#b9c09a", "#e6e6e2", "#9aa0a6", "#eceae4", "#33302f"
    F, L, R, B = wall(9.5), left(9.5), side(9.5, 9.5), ((9.5, 9.5), (0, 9.5))
    b = hips(0, 9.5, 0, 9.5, 8.7, 11.4, "#6a4a40", over=.55) + foot((F, L, R, B), 1.95, slate, .02) + [on(F, 3.95, 9.5, 1.95, 8.6, white, out=.02), on(R, 0, 9.5, 1.95, 8.6, white, out=.02), slab(-.5, 10.0, -.5, 10.0, 8.5, 8.64, "#d9d4c8")]
    b += lit(F, [(2.15, 2.1, 2.95, 4.75, 3), (2.15, 2.1, 5.9, 7.4, 3), (7.6, 1.35, 3.15, 5.0, 2), (7.6, 1.35, 6.2, 7.6, 2), (6.4, .9, .7, 1.75, 1), (2.2, .9, .8, 1.6, 1)], frame) + leaf(F, 5.4, .95, 2.35, 4.95, frame, frame, ((.12, .88, .08, .95),)) + lit(F, [(4.6, .5, 2.9, 4.95, 1), (5.2, 1.3, 6.2, 7.6, 2)], frame)
    b += deck(3.9, 9.6, -1.4, 0, 2.3, "#c9c7c0", coal, ends=(False, True)) + [pitch(1.7, .75, 3.9, 3.2, -1.42, -1.36, coal, .08)] + flight(1.6, 3.9, 0, 2.3, -1.35, -.2, "#8f8d88", 11, coal) + trellis(((9.55, -1.3), (9.55, 0)), 0, 1.3, 2.4, 4.4, .22, "#6a5a48", .04) + [on(F, 8.6, 8.95, 3.85, 4.1, "#5a5048", out=.05)] + dish(9.9, -.4, 3.6, .38)
    b += lit(L, [(2.2, .6, 3.0, 4.4, 1), (5.4, .6, 2.9, 4.4, 1), (7.2, .6, 3.2, 4.4, 1), (5.4, .6, 6.0, 7.4, 1), (7.2, .6, 6.0, 7.4, 1), (2.4, .6, .8, 1.6, 1), (4.0, .6, .8, 1.6, 1), (5.4, .6, .8, 1.6, 1)], frame) + lit(R, [(2.6, 1.3, 3.2, 4.7, 2), (6.4, 1.3, 3.2, 4.7, 2), (4.5, 1.3, 6.2, 7.6, 2)], frame) + pipes([(.05, -.08), (9.45, -.08)], 8.5, coal) + stack(6.0, 5.6, 10.2, 12.2, "#8a5a48", .9, .6, pattern="brick")
    log_ = "#4a3a30"
    b += [prism([(t + .07 * x, -8.2 + .07 * z) for x, z in ((1, 0), (0, 1), (-1, 0), (0, -1))], .25, 1.45 + .16 * abs(((t * 1.0) % 3.0) / 1.5 - 1), log_) for t in [-6.0 + .19 * k for k in range(116)]] + [on(((-6.0, -8.1), (16.0, -8.1)), 0, 22.0, y, y + .09, log_, out=.0, near=-.05) for y in (.5, 1.2)] + [slab(-6.0, 16.0, -8.35, -8.05, 0, .22, "#dcdbd6")]
    b += tree(4.0, -3.8, 6.4, 2.3, 9.4, ("#7a8a3c", "#8a9a48", "#6a7a34"), "#8a7f70") + spruce(7.0, -3.0, 1.5, 3.4, "#5d7a48") + clump(3.0, -4.6, 3.0, 1.9, "#5f3f48", "#6f4c54") + clump(-.6, -5.2, 2.4, 1.6, "#a5ad5a", "#b5bc68") + clump(9.0, -4.8, 2.6, 1.7, "#8a9a48", "#99a855") + clump(12.0, -5.0, 2.8, 1.5, "#5f3f44", "#6f4c50") + cypress(-3.6, -2.6, 2.0, 6.2, ("#8a8a48", "#99994f", "#7a7d3e")) + spruce(-3.4, 2.0, 3.6, 8.5, "#4f6f58") + spruce(13.4, -1.6, 3.0, 5.0, "#6d8a50")
    sep("244854895", "Zielono-biały dom za orzechem, ul. Nadrzeczna 54", "a cube of two storeys on a high grey base, half pale green and half white, with a terrace and dark steps before the first floor; a fence of rounded dark palings in shallow waves, a garden of coloured shrubs. A walnut tree hides the middle of the front, whose upper windows are guessed.",
        [22.9773584, 53.8496993], 9.5, 9.5, colors(lime, "#6a4a40", frame, slate, chimney="#8a5a48"), 8.6, b, seen="the front below the crown of the tree, and the left side")
    # the patched shed beside 136
    dirt, brown, tar = "#b59f88", "#6d3a34", "#6a6a66"
    F, L, R = wall(5.4), left(7.5), side(5.4, 7.5)
    b = [across(0, 5.4, [(0, 1.6), (7.5, 1.6), (7.5, 1.85), (0, 2.2)], dirt), pitch(-.35, 1.98, 3.2, 2.5, -.25, 7.8, tar, .07), pitch(3.2, 2.5, 5.75, 2.2, -.25, 7.8, tar, .07), pitch(.2, 2.14, 1.6, 2.35, 1.2, 5.6, "#7fa59a", .09)]
    b += [q for line, n in ((F, 5.4), (L, 7.5), (R, 7.5)) for q in [on(line, .13 * k, .13 * k + .05, .03, 1.72, "#a08a74" if k % 7 else "#8f5f48", out=.025) for k in range(int(n / .13))]] + [face(F, [(-.1, 1.72), (5.5, 1.72), (5.5, 2.2), (3.2, 2.48), (-.1, 2.0)], brown, out=.06), on(F, 0, 5.4, 1.0, 1.05, "#8a7460", out=.04)]
    for s, w in ((.75, 1.0), (3.75, .95)):                                         # the barred windows
        b += [on(F, s - w / 2 - .06, s + w / 2 + .06, 1.02, 1.68, "#7d4a38", out=.05), on(F, s - w / 2, s + w / 2, 1.08, 1.62, "#3f4240", out=.065)] + [on(F, s - w / 2 + .1 * k, s - w / 2 + .1 * k + .018, 1.08, 1.62, "#9a5f45", out=.08) for k in range(1, 10)] + joints(F, s - w / 2, s + w / 2, [1.08 + .11 * k for k in range(1, 5)], "#9a5f45", .085, .016)
    b += [pitch(2.7, 2.62, 5.9, 2.3, -.4, .2, "#8a5a50", .06), on(F, 4.95, 5.05, 1.25, 1.42, "#6a3a30", out=.05)] + net((-.4, -1.0), (6.0, -1.0), "#8a7a6a", high=1.5, gap=2.2) + spruce(2.1, -.75, 1.9, 3.5, "#3f5f38") + clump(5.0, -.7, 1.3, .7, "#5d8a34", "#6d9a40")
    sep("244856033", "Szopa z falistej blachy, ul. Nadrzeczna", "a low shed patched together from old corrugated sheet, pinkish and streaked with rust, with two barred windows, a band of brown sheet tiles under the eave and patched felt on the roof; a wire fence and a young spruce before it.",
        [22.9718438, 53.8557129], 5.4, 7.5, colors(dirt, tar, brown, "#a08a74"), 1.62, b, seen="the front")
    # the block house behind it
    ash, sheet_ = "#b5b2aa", "#c9cfcf"
    F, E = wall(9.9, 4.0, -2.0), ((7.9, 4.0), (7.9, 10.2))
    b = [across(-2.0, 7.9, [(4.0, 0), (10.2, 0), (10.2, 5.6), (4.0, 4.75)], ash), sheet(-2.0, 7.9, 4.0, 10.2, 4.8, 5.65, sheet_, over=.35, thick=.1)] + blockwork(F, .05, 9.85, 0, 4.7, "#9f9b92", .28, .62) + blockwork(E, .05, 6.15, 0, 5.0, "#9f9b92", .28, .62)
    b += lit(F, [(2.35, 1.6, 3.0, 4.35, 2), (4.95, 1.0, 3.05, 4.3, 1), (6.7, .95, 3.1, 4.3, 1), (8.7, .95, 3.1, 4.3, 1)], WHITE, glass="#3f4644") + [on(F, .3, .75, 2.2, 3.9, "#3f3a36", out=.03), on(F, 0, .55, 0, 4.7, "#8a6a55", out=.04), on(F, 1.4, 3.2, 2.6, 2.95, "#a5806a", out=.03)] + stack(3.6, 6.2, 5.0, 6.2, "#c9c5ba", .55, .5)
    b += [q for d, w, h in ((5.0, 1.7, 3.6), (6.6, 1.9, 4.2), (8.4, 1.8, 3.8)) for q in clump(8.5, d, w, h, "#4f7a34", "#5d8a3e")] + lit(((7.9, 10.2), (-2.0, 10.2)), [(2.4, 1.3, 3.0, 4.3, 2), (6.8, 1.3, 3.0, 4.3, 2)], WHITE)
    sep("244856014", "Biały dom z pustaków w głębi, ul. Nadrzeczna", "a plain house of white blocks under one flat slope of bare sheet, set back behind the sheds: a row of white windows high in the wall, streaks of red at the corner, ivy on the right end. The map draws it a few metres off; the model stands where the GUGiK survey has it.",
        [22.9721627, 53.8557923], 12.9, 8.5, colors(ash, sheet_, WHITE, "#9f9b92", chimney="#c9c5ba"), .05, b, cap=[4, 6, 5, 7], low=[(-3, 14, -1, 10, 0)], seen="the upper part of the front, over the sheds,")
    # 136
    chalk, stone_, graph, alder, block = "#ecebe7", "#aaa49b", "#4c5358", "#b5733a", "#a9a7a1"
    n = 11.5
    F, S, T, M = wall(7.0, 0, 4.5), ((4.5, 8.7), (4.5, 0)), ((11.5, 0), (11.5, 7.6)), wall(9.4, 5.9, 1.0)
    b = [slab(4.5, 11.5, 0, 8.6, 0, 2.3, stone_), slab(4.4, 11.6, -.1, 8.6, 2.15, 3.3, chalk), slab(4.38, 11.62, -.12, 8.6, 3.3, 3.38, graph), slab(1.0, 10.4, 5.9, 18.6, 0, 4.1, chalk)] + gabled(10.4, 18.6, (4.25, 4.25), (5.65, 7.55), chalk, graph, base=4.0, front=5.9, t0=1.0, over=.95, out=.45, back=.4, verge="#5d656a", thick=.18)
    b += [pitch(.05, 3.72, 5.65, 7.76, 5.6 + .62 * k, 5.63 + .62 * k, "#6d757a", .02) for k in range(21)]
    b += gate_panel(F, 1.2, 6.0, 2.12, "#6f6a66", "#5d5955", 4) + [on(F, 6.35, 6.6, 1.7, 1.85, "#e6e6e2", out=.08), on(F, 3.4, 3.65, 2.55, 2.75, "#d9d9d4", out=.16)] + lit(M, [(3.55, 1.75, 3.4, 4.95, 1), (5.65, 1.7, 3.4, 4.95, 1)], graph, glass="#5a666e") + joints(M, 2.7, 4.4, [3.45 + .1 * k for k in range(15)], "#454e55", .085, .035) + joints(M, 4.82, 6.48, [3.45 + .1 * k for k in range(15)], "#454e55", .085, .035)
    b += lit(S, [(3.0, 1.1, 1.35, 1.95, 1)], graph) + leaf(S, .6, .95, .05, 2.1, graph) + lit(T, [(2.4, .9, 1.2, 2.0, 1), (5.4, 1.0, .1, 2.1, 1)], graph) + pipes([(4.42, 3.2)], 3.1, graph)
    b += [slab(-2.4, 4.5, 8.0, 12.6, 2.2, 3.3, chalk), slab(-2.45, 4.5, 7.95, 12.65, 3.3, 3.38, graph)] + [slab(t, t + .55, 8.1, 8.6, 0, 2.2, "#dddbd5") for t in (-2.3, -.6)] + [slab(-2.3, 1.0, 12.2, 12.6, 0, 2.2, "#dddbd5")] + lit(((1.0, 12.2), (1.0, 8.6)), [(1.8, 2.6, .1, 2.15, 2)], graph) + [on(((1.0, 18.6), (1.0, 12.2)), 0, 3.0, .1, 2.6, alder, out=.03, pattern="timber")] + lit(((1.0, 18.6), (1.0, 12.2)), [(4.6, 2.0, .1, 2.3, 2)], graph) + lit(((10.4, 7.6), (10.4, 18.6)), [(2.6, 1.6, .9, 2.4, 2), (6.4, 1.6, .9, 2.4, 2)], graph) + lit(((10.4, 18.6), (1.0, 18.6)), [(2.4, 2.4, .1, 2.4, 2), (6.6, 1.6, .9, 2.4, 2), (3.4, 1.4, 4.3, 5.6, 2), (5.8, 1.4, 4.3, 5.6, 2)], graph)
    b += stack(3.2, 11.0, 5.2, 8.0, "#b5b2ac", .7, .8) + [lying(t, 3.68 + .722 * (t - .05), t + 1.0, 3.68 + .722 * (t + .95), d, d + .7, "#39434a", lift=.2) for t, d in ((2.4, 8.2), (3.0, 12.4), (2.6, 14.6))] + dish(10.9, 9.0, 5.6, .4, None, "#4f555a")
    def screen(p, z):
        """A panel of close level slats in dark grey."""
        long = ((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5
        return [on((p, z), 0, long, .08 + .125 * k, .19 + .125 * k, graph, out=.02, near=-.02) for k in range(12)] + [on((p, z), s, s + .06, .05, 1.6, "#3f464a", out=.04, near=-.04) for s in (0, long - .06)]

    def pier(t, d, w, high=1.65):
        """A pier of pale split blocks."""
        return [slab(t, t + w, d - .2, d + .2, 0, high, block)] + joints(wall(w, d - .2, t), 0, w, [.27 * k for k in range(1, int(high / .27) + 1)], "#8f8d87", .01, .02) + [slab(t - .03, t + w + .03, d - .23, d + .23, high, high + .06, "#8f9290")]
    b += screen((-9.0, -8.0), (-4.7, -7.4)) + pier(-4.6, -7.4, .75) + screen((-3.8, -7.4), (.0, -7.2)) + pier(.1, -7.1, .55) + pier(1.2, -7.1, .55) + screen((2.4, -7.0), (3.4, -6.9)) + pier(3.5, -6.9, .5) + pier(4.55, -6.9, .5) + screen((5.7, -6.8), (9.6, -6.6)) + pier(9.7, -6.5, .6) + pier(10.8, -6.4, .6) + pier(11.9, -6.3, .6, 2.3) + screen((12.6, -6.2), (13.6, -6.1)) + pier(13.7, -6.1, .7, 2.3)
    b += [slab(t, t + .5, d - .05, d + .05, .1, 1.62, alder, pattern="timber_upright") for t, d in ((.68, -7.1), (1.78, -7.1), (4.03, -6.9), (5.12, -6.9), (10.3, -6.5), (11.4, -6.4))] + [slab(11.8, 14.5, -6.7, -5.6, 2.3, 2.55, graph), slab(5.0, 10.8, -6.4, -.1, 0, .04, "#b5b2ab"), slab(14.5, 15.6, -5.9, -5.5, 0, 1.4, "#e4e4e0")] + tree(2.6, 5.2, 2.0, .8, 3.0, ("#7a9a4a", "#8aaa58", "#6d8a40"))
    sep("1106005683", "Nowy dom z garażem przed szczytem, ul. Nadrzeczna 136", "a new white house under a steep grey seamed roof: before its gable stands a flat-roofed garage of grey plaster with a deep white band, on the left a portico on square pillars; two windows with closed grey blinds; along the street level grey slats between piers of pale split block, with upright boards of orange wood.",
        [22.9718631, 53.8558388], 11.5, 18.6, colors(chalk, graph, graph, stone_, chimney="#b5b2ac"), .05, b, cap=[6, 9, 8, 14], low=[(-1, 13, -1, 20, 0)], seen="the front and the left side")


DATES.update({
    "1106005749": (2008, 2016, "house of light render and larch boards under a seamed graphite roof"),
    "250087449": (2014, 2019, "new house still without its yard in June 2019"),
    "439610388": (1970, 1990, "plastered outbuilding with a garage below and rooms above"),
    "440237507": (1920, 1939, "timber house with a glazed veranda and a clipped-gable roof"),
    "440236586": (1965, 1990, "workshop of pale blocks at the back of a plot"),
    "440237399": (1965, 1990, "taller workshop of pale blocks with a lean-to of sheet"),
    "440236375": (1950, 1975, "outbuilding of blocks, lately painted dark and given a new roof"),
    "439594784": (1995, 2008, "small house on a high base under red sheet tiles"),
})


def moved(blocks, t=0.0, d=0.0):
    """The same blocks shifted along the street and into the plot."""
    out = []
    for b in blocks:
        r = b["rect_m"]
        c = dict(b, rect_m=[round(r[0] + t, 3), round(r[1] + t, 3), round(r[2] + d, 3), round(r[3] + d, 3)])
        for key in ("line_m", "plan_m", "ridge_m"):
            if key in b:
                c[key] = [[round(p + t, 3), round(q + d, 3)] for p, q in b[key]]
        if "ends_m" in b:
            g = d if b["axis"] == "t" else t                                      # the ends of a loft run across its axis
            c["ends_m"] = [[round(e[0] + g, 3), round(e[1] + g, 3), *e[2:]] for e in b["ends_m"]]
        out.append(c)
    return out


def lazienna(street):
    """What was missing in Łazienna."""
    sep = houses(street("ulica Łazienna", "2024-08"))
    # 88A
    ivory, slate, seam, larch, brown, leafy = "#e3d3b4", "#46555c", "#394850", "#a8704a", "#6a3f2a", ("#5d8a34", "#6d9a40")
    F, R, L, G = wall(8.5, 0, 2.1), side(10.6, 12.2), ((0, 12.2), (0, 8.0)), wall(2.1, 8.0)
    b = [across(2.1, 10.6, [(0, 3.9), (12.2, 3.9), (12.2, 4.7), (5.6, 8.6), (0, 4.75)], ivory), across(0, 2.1, [(5.6, 3.9), (12.2, 3.9), (12.2, 4.7), (5.6, 8.3)], ivory)]
    b += [sheet(9.4, 11.0, -.6, 5.6, 4.3, 8.6, slate, over=0), sheet(-1.0, 2.6, -.6, 5.6, 4.3, 8.6, slate, over=0), sheet(-.3, 11.0, 5.6, 12.9, 8.6, 4.25, slate, over=0), sheet(2.4, 9.6, 2.6, 5.6, 7.6, 8.62, slate, over=0)] + seams(-1.0, 2.4, -.6, 5.6, 4.3, 8.6, seam, .5) + seams(9.4, 11.0, -.6, 5.6, 4.3, 8.6, seam, .5)
    b += [slab(2.1, 9.35, 0, 3.0, 3.9, 6.3, ivory), across(2.1, 9.35, [(0, 6.2), (5.6, 6.2), (5.6, 8.5), (0, 6.45)], slate, pattern="timber_upright"), sheet(1.9, 9.6, -.6, 5.6, 6.35, 8.62, slate, over=0, thick=.16), slab(1.9, 9.6, -.68, -.58, 6.24, 6.42, "#2f3a40")]
    b += [on(F, a, z, .4, 6.3, larch, out=.03, pattern="timber") for a, z in ((1.6, 2.95), (3.95, 5.0))] + [on(F, 2.95, 3.95, .1, 6.3, "#ded2ba", out=.045)] + lit(F, [(1.0, 1.6, 4.15, 5.75, 2), (5.6, 1.6, 4.2, 5.7, 2), (1.0, 1.6, .9, 2.55, 2), (5.6, 1.7, .65, 2.5, 2)], brown, out=.05, sill="#3f4a50", glass="#5f6f78") + [on(F, 3.3, 3.5, 3.6, 3.85, "#7a7a78", out=.14)]
    b += [slab(-.9, 2.1, 0, .4, 3.0, 4.35, ivory), slab(-.9, -.35, 0, .55, 0, 3.0, ivory), slab(-.9, -.65, .4, 8.0, 3.0, 4.6, ivory), slab(-.9, 2.1, .4, 8.0, 2.95, 3.02, "#d9c9aa"), across(-.9, -.7, [(0, 4.3), (8.0, 4.3), (5.6, 8.3), (0, 4.6)], ivory)] + [on(G, 0, 2.1, 0, 2.95, "#7d4630", out=.03, pattern="timber")] + leaf(G, .7, 1.0, .05, 2.2, "#3a2f2c", None) + [on(((2.1, 8.0), (2.1, 0)), 4.6, 5.0, 0, 2.95, larch, out=.03, pattern="timber")]
    b += [sheet(t, t + 1.15, d, d + 1.9, 4.72 + .69 * d + .16, 4.72 + .69 * (d + 1.9) + .16, "#2f4a78", over=0, thick=.06) for t, d in ((-.9, 2.5), (.3, 3.1))] + [on(((-1.0, .1), (2.3, .1)), 0, 3.3, y, y + .03, "#3a4448", out=.02) for y in (5.0, 5.22)] + stack(8.6, 4.6, 7.8, 9.6, "#3f4648", .8, .6, pattern="brick") + [slab(8.5, 8.7, 4.5, 4.7, 9.6, 10.4, "#b5babc")]
    b += lit(R, [(6.8, .5, 5.0, 5.5, 1)], brown) + dish(9.9, -.35, 3.4, .5, None, "#e2e4e4") + pipes([(2.15, -.12), (2.0, -.5), (10.55, -.4)], 4.1, "#39444a") + lit(((10.6, 12.2), (0, 12.2)), [(2.4, 2.4, .2, 2.4, 2), (6.4, 1.6, .9, 2.4, 2)], brown) + lit(L, [(2.0, 1.0, 1.0, 2.2, 1)], brown)
    b += [q for t, d, w, h, y in ((2.6, -.3, 1.2, 4.4, 0), (1.5, -.45, 1.6, .6, 3.9), (.2, -.45, 1.6, .5, 4.0)) for q in clump(t, d, w, h, *leafy, base=y)] + [q for t, w, h in ((4.6, 1.8, 1.5), (6.4, 1.9, 1.3), (8.2, 1.7, 1.2)) for q in clump(t, -1.6, w, h, "#4a6a4a", "#587a54")] + [slab(10.9, 11.7, -6.6, 12.0, 0, .95, "#4f7a38", shape="bush")]
    b += lane((-4.5, -7.0), (10.8, -6.8), "iron", "#5a5e62", "#5a5e62", ("#b5ada0", .3), 1.35, 2.6, "#5a5e62", wide=.12) + [slab(-3.0, 3.2, -6.6, 7.8, 0, .04, "#a8a6a0")]
    sep("1106005749", "Dom z pasami modrzewiowych desek, ul. Łazienna 88A", "a house of light render whose windows stand in upright fields of level larch boards, under a seamed graphite roof: a long shed dormer rises flush with the front, on the left the slope runs down over an open car porch with a wooden wall at its back, solar panels and ladders on the roof, vine on the corner.",
        [22.9704631, 53.8486818], 10.6, 12.2, colors(ivory, slate, brown, "#cbbda2", chimney="#3f4648"), 3.95, b, cap=[2.4, 10.3, .3, 11.8], low=[(-1, 2.08, -1, 7.98, 0)], seen="the front and the right side")
    # 90A
    amber, tile, fascia, lilac, timber, white, brick = "#d99a52", "#54585a", "#6d7276", "#a89aa0", "#5a3a2a", "#e6e6e2", "#c08a52"
    F, L, R, P, B = wall(7.3), left(11.9), side(7.3, 11.9), wall(5.3, -1.5, 2.0), ((7.3, 11.9), (0, 11.9))
    b = [slab(0, 7.3, 0, 11.9, 0, 5.05, amber)] + gabled(7.3, 11.9, (5.6, 5.6), (3.65, 8.65), amber, tile, base=5.0, over=1.0, out=1.55, back=.6, verge=fascia, thick=.2) + [pitch(-.95, 4.62, 3.65, 8.55, -1.5, -.02, timber, .06), pitch(3.65, 8.55, 8.25, 4.62, -1.5, -.02, timber, .06)]
    b += foot((F, L, R, B), 1.05, lilac, .02) + [slab(2.0, 7.3, -1.5, .02, 1.05, 4.4, amber), slab(2.05, 7.25, -1.46, .02, 0, 1.05, lilac), slab(1.75, 7.55, -1.75, .02, 4.4, 4.58, "#4a5054")]
    b += lit(P, [(1.4, 1.8, 2.15, 3.8, 3), (4.15, 1.6, 2.15, 3.75, 3)], white, sill="#5a5e60", glass="#4d5a50") + lit(F, [(2.8, 1.7, 5.15, 6.8, 2), (6.0, 1.5, 5.4, 6.75, 2), (5.55, .65, 4.6, 5.45, 1)], white, glass="#6d7590") + leaf(((2.0, 0), (2.0, -1.5)), .75, .95, 1.1, 3.6, "#4a2a26", white) + steps(.4, 1.95, -1.4, .0, 1.05, 5, "#b5b2ac")
    b += lit(L, [(11.9 - d, w, 2.0, 3.65, 1) for d, w in ((2.9, .85), (7.2, .7), (9.4, .7))] + [(11.9 - d, .8, .4, .85, 1) for d in (2.9, 6.6, 9.4)], white) + lit(((7.3, -1.5), (7.3, 0)), [(.8, .95, 1.9, 3.75, 1)], white, glass="#c08a4a") + lit(R, [(5.0, .9, 2.2, 3.6, 1)], white) + stack(6.0, 7.6, 6.0, 8.9, brick, .75, .6, cap=brick, pattern="brick") + stack(1.0, 4.4, 5.6, 7.2, brick, .8, .6, cap=brick, pattern="brick") + pipes([(-.06, .1), (7.36, -1.45)], 4.6, "#3f4548")
    b += [prism([(t + .11, -4.6 + .11), (t - .11, -4.6 + .11), (t - .11, -4.6 - .11), (t + .11, -4.6 - .11)], 0, 1.35, "#c9c5b8") for t in (1.0, 4.0, 7.2)] + net((1.0, -4.6), (7.4, -4.6), "#9aa09c", high=1.2, gap=3.2) + gate((-1.6, -4.6), (.9, -4.6), 1.35, "#3a3230", fill="panel") + clump(4.6, -2.4, 1.6, 1.3, "#6d9a40", "#7aa84c") + clump(6.6, -2.4, 1.5, 1.6, "#6d9a40", "#7aa84c") + clump(8.6, -2.6, 2.2, 1.3, "#6d9a40", "#7aa84c") + [slab(-3.4, .2, -3.0, -1.0, 0, .3, "#cbb692", shape="bush")]
    sep("250087449", "Pomarańczowy dom z wielkim okapem, ul. Łazienna", "a new orange-yellow house with its gable to the street under a steep dark roof that stands far out on a boarded soffit; a low bay with two broad windows and the entrance in its side, on a lilac base; two chimneys of yellow brick. In June 2019 the garden was still bare earth behind an old wire fence.",
        [22.9694224, 53.8490237], 7.3, 11.9, colors(amber, tile, white, lilac, chimney=brick), .05, b, cap=[2, 5, 3, 8], seen="the front and both sides")
    # the outbuilding
    grey, tin, choc = "#a9a298", "#5a5654", "#5a4a42"
    F, L, R = wall(6.4), left(13.2), wall(6.5, 1.1, 6.4)
    b = [slab(0, 6.4, 0, 13.2, 0, 4.6, grey), slab(6.3, 13.0, 1.1, 13.2, 0, 4.6, grey), slab(0, 5.2, 13.1, 21.8, 0, 2.8, grey)] + [face(F, [(0, 4.5), (6.4, 4.5), (6.4, 6.05), (5.6, 6.3), (0, 4.85)], grey, out=0, near=-13.2), face(R, [(0, 4.5), (6.6, 4.5), (6.6, 5.25), (0, 6.1)], grey, out=0, near=-12.0)]
    b += [pitch(-.35, 4.8, 5.8, 6.4, -.3, 13.4, tin, .12), pitch(5.8, 6.4, 13.4, 5.2, .8, 13.4, tin, .12), pitch(-.3, 2.75, 5.4, 3.65, 13.3, 22.1, tin, .1)]
    at = lambda d: 13.2 - d  # noqa: E731
    b += lit(L, [(at(1.3), 1.0, 3.4, 4.35, 1), (at(3.95), .55, 3.35, 4.35, 1)], WHITE) + lit(L, [(at(6.6), .9, 3.4, 4.3, 2), (at(10.6), .7, 2.9, 4.3, 1)], "#4a4440", out=.03) + [on(L, at(2.75), at(.45), .05, 2.55, choc, out=.05, pattern="timber_upright"), on(L, at(4.85), at(4.05), .05, 2.1, "#4a3e38", out=.05), on(L, at(8.0), at(5.4), .05, 2.55, "#2f2a28", out=.03), on(L, at(8.2), at(5.2), 2.55, 2.7, "#6a625a", out=.12), on(L, at(9.6), at(8.7), .05, 2.1, "#4a4a42", out=.04), on(L, at(11.6), at(10.8), 1.2, 2.2, "#3a3835", out=.04)]
    b += flight(.9, 4.2, .1, 2.6, -1.2, -.1, "#5a4238", 10, "#4a3630") + leaf(F, 4.9, .95, 2.65, 4.4, "#5a4238", WHITE) + [slab(4.2, 6.2, -1.2, 0, 2.45, 2.62, "#5a4238")] + lit(R, [(2.0, 1.2, 3.2, 4.3, 2), (4.8, 1.2, .9, 2.1, 2)], WHITE) + lit(((13.0, 1.1), (13.0, 13.2)), [(3.0, 1.2, 3.2, 4.3, 2), (8.0, 1.2, 3.2, 4.3, 2)], WHITE) + stack(3.0, 9.5, 5.4, 6.8, "#8a5a48", .55, .5, pattern="brick") + pipes([(-.06, .1)], 4.6, "#4a2f2a")
    b += tree(6.0, -5.0, 6.2, 1.8, 10.5, ("#6a8a4a", "#7a9a58", "#5c7a40"), "#dcd9d0") + [slab(-5.6, -.1, -3.0, 13.0, 0, .04, "#c0b49c")] + [on(((-1.0, -7.6), (12.0, -7.0)), .2 * k, .2 * k + .15, .1, 1.2, "#5a3a34", out=.02, near=-.02) for k in range(65)] + [on(((-1.0, -7.6), (12.0, -7.0)), 0, 13.0, y, y + .08, "#4a2f2a", out=-.02, near=-.06) for y in (.35, .95)]
    sep("439610388", "Oficyna z garażem za brzozą, ul. Łazienna", "a grey plastered outbuilding of two low storeys in the depth of the plot: along the yard a ribbed garage door, an open workshop and three small doors, small windows above them, brown wooden steps to the upper floor at the end. A weeping birch hides the right half of the front.",
        [22.9683092, 53.8490793], 13.0, 21.8, colors(grey, tin, WHITE, "#8f8a80", chimney="#8a5a48"), .05, b, cap=[2, 4, 3, 8], low=[(-1, 14, -1, 23, 0)], seen="the yard side and part of the end")


def nowomiejska(street):
    """A timber house at Nowomiejska and the sheds that show from Dąbrowskiej and Borki."""
    sep = houses(street("ulica Nowomiejska", "2024-08"))
    honey, slate, rust, white, ash = "#b98a3e", "#8f8a80", "#8f4230", "#e2e0d8", "#d5d0c6"
    F, P, V, G, L = wall(8.1, 0, 2.1), ((2.1, 3.1), (2.1, 0)), ((0, 6.9), (0, 3.0)), wall(2.1, 3.0), ((2.1, 16.1), (2.1, 6.9))
    b = [slab(2.1, 10.2, 0, 16.1, .45, 3.3, honey, pattern="timber"), slab(2.12, 10.18, .02, 16.08, 0, .45, ash), slab(0, 2.2, 3.0, 6.9, .45, 2.6, honey, pattern="timber_upright"), slab(.02, 2.2, 3.02, 6.88, 0, .45, ash)]
    m, base, eave, ridge, clip = 6.15, 3.2, 3.5, 7.95, 1.9                          # a roof running back from the street, its peak cut off by a small hip
    k = (ridge - eave) / (m - 2.1)
    h = clip / k
    b += [body([(2.1, base), (10.2, base), (10.2, eave), (m + h, ridge - clip), (m - h, ridge - clip), (2.1, eave)], 0, 16.1, honey, pattern="timber")]
    for a, z, y0, y1 in ((2.1 - .55, m, eave - .55 * k, ridge), (m, 10.75, ridge, eave - .55 * k)):
        b += [pitch(a, y0, z, y1, 1.0, 15.1, slate, .12)]
        x0, x1 = (a, m - h) if a < m - .1 else (m + h, z)
        yy = (y0, ridge - clip) if a < m - .1 else (ridge - clip, y1)
        b += [pitch(x0, yy[0], x1, yy[1], -.45, 1.0, slate, .12), pitch(x0, yy[0], x1, yy[1], 15.1, 16.5, slate, .12)]
    b += [tent([(m - h - .05, -.5), (m + h + .05, -.5), (m + h + .05, 1.05), (m - h - .05, 1.05)], [(m - .02, 1.0), (m + .02, 1.0)], ridge - clip - .1, ridge + .1, slate), tent([(m - h - .05, 15.05), (m + h + .05, 15.05), (m + h + .05, 16.6), (m - h - .05, 16.6)], [(m - .02, 15.1), (m + .02, 15.1)], ridge - clip - .1, ridge + .1, slate)]
    b += [pitch(1.55 + .45 * (j % 2) + 1.05 * i, eave - .55 * k + k * (.45 * (j % 2) + 1.05 * i), 1.75 + .45 * (j % 2) + 1.05 * i, eave - .55 * k + k * (.2 + .45 * (j % 2) + 1.05 * i), 1.2 + .9 * j, 1.9 + .9 * j, "#a8a49a", .135) for i in range(4) for j in range(15) if (i * 3 + j * 5) % 7 < 2]
    b += [on(q, 0, n, .45, 1.35, "#c4924a", out=.03, pattern="timber_upright") for q, n in ((F, 8.1), (P, 3.1), (V, 3.9), (G, 2.1), (L, 9.2))] + [on(q, 0, n, 1.35, 1.43, "#8a5a34", out=.06) for q, n in ((F, 8.1), (P, 3.1), (V, 3.9), (G, 2.1), (L, 9.2))] + [on(F, 0, 8.1, 3.3, 3.42, "#8a5a34", out=.08)]
    b += [pitch(-.35, 2.62, 2.2, 3.3, 2.7, 7.2, rust, .1)] + [q for line, s0, s1, n in ((V, .1, 1.35, 4), (V, 1.4, 2.65, 4), (V, 2.7, 3.8, 4), (G, .1, 1.05, 4), (G, 1.1, 2.0, 3)) for q in [on(line, s0, s1, 1.43, 2.4, white, out=.05), on(line, s0 + .05, s1 - .05, 1.48, 2.35, "#8a8f88", out=.065)] + [on(line, s0 + (s1 - s0) * j / n - .018, s0 + (s1 - s0) * j / n + .018, 1.48, 2.35, white, out=.08) for j in range(1, n)] + [on(line, s0 + .05, s1 - .05, 1.68, 1.71, white, out=.08)]]
    b += lit(P, [(1.45, 1.55, 1.45, 2.75, 3)], white, case=white, wide=.1, glass="#7a8a80") + lit(F, [(1.4, .85, 1.45, 2.75, 1), (5.4, .85, 1.45, 2.75, 1), (4.05, .7, 4.55, 5.75, 1)], white, case=white, wide=.1) + lit(L, [(2.4, .9, 1.45, 2.75, 2), (6.4, .9, 1.45, 2.75, 2)], white, case=white, wide=.1) + lit(side(10.2, 16.1), [(3.0, .9, 1.45, 2.75, 2), (7.0, .9, 1.45, 2.75, 2), (11.0, .9, 1.45, 2.75, 2)], white, case=white, wide=.1)
    b += stack(5.0, 8.2, 6.6, 8.6, "#8f5038", .8, .6, pattern="brick") + pipes([(2.0, -.12), (10.3, -.12), (-.2, 2.8)], 3.0, rust, .14) + [pitch(1.42, 2.8, 1.58, 2.8, -.3, 2.8, rust, .12), pitch(-.45, 2.52, -.3, 2.52, 2.7, 7.2, rust, .12)] + cypress(-1.0, 3.6, .9, 1.7)
    b += net((-2.4, .0), (-2.2, 15.0), "#6a6058", high=1.2, gap=3.0) + clump(-1.0, 8.6, 2.4, 2.4, "#a59a78", "#8f8a68")
    sep("440237507", "Miodowy dom z oszkloną werandą, ul. Nowomiejska", "an old timber house in honey-coloured boards, level above and upright below the sills, under a roof of grey diamond slabs whose peak is cut off by a small hip; a long veranda of small panes on the street side, white window cases, rust-red gutters and pipes.",
        [22.9707943, 53.8503146], 10.2, 16.1, colors(honey, slate, white, ash, chimney="#8f5038"), .05, b, cap=[4, 8, 3, 12], low=[(-1, 11, -1, 17, 0)], seen="the veranda side and the gable")
    # the workshops behind the old shed at Dąbrowskiej
    pale, render, joint, tar, rusty, tin = "#cfc8bb", "#c9c6bf", "#a59d90", "#6a645e", "#8a4a48", "#aab4ba"
    f = 2.6
    F, L = wall(6.25, f), ((0, 14.6), (0, f))
    b = [slab(0, 6.25, f, 14.6, 0, 4.1, pale), face(F, [(0, 4.0), (6.25, 4.0), (6.25, 4.95), (0, 4.25)], pale, out=0, near=f - 14.6), pitch(-.2, 4.25, 6.3, 4.98, f - .25, 14.8, tar, .1), pitch(-.25, 4.2, 6.35, 4.93, f - .32, f - .25, rusty, .2)] + blockwork(F, .02, 6.23, 2.5, 4.2, joint, .25, .5) + blockwork(L, .02, 11.98, 0, 4.1, joint, .25, .5)
    b += [on(F, 0, 6.25, 0, 2.5, render, out=.03), on(F, 1.2, 2.3, .05, 2.05, "#7a6a5c", out=.05)] + lit(L, [(3.0, 1.0, 1.4, 2.4, 2), (8.0, 1.0, 1.4, 2.4, 2)], "#6a5a4c") + stack(4.6, 9.0, 4.6, 5.5, "#c5bdb0", .5, .45)
    b += [face(wall(2.4, 1.2, 3.2), q, "#6a5a4c", out=.05, near=-.05) for q in ([(0, 0), (.12, 0), (2.0, 1.0), (1.9, 1.08)], [(.3, .7), (.4, .62), (2.3, .2), (2.3, .32)], [(1.0, 0), (1.12, 0), (1.5, 1.3), (1.38, 1.3)])]
    sep("440236586", "Warsztat z pustaków pod czerwonym okapem, ul. Dąbrowskiej", "a workshop of pale blocks behind the old shed, rendered below, its top climbing to the right under a red edge of sheet. Only the front shows over the shed and the garden; the door and the long side are guessed.",
        [22.9712433, 53.8503136], 6.3, 14.6, colors(pale, tar, "#6a5a4c", joint, chimney="#c5bdb0"), .05, b, cap=[2, 4, 5, 12], low=[(-1, 7, -1, 16, 0)], seen="the upper part of the front")
    H, S = wall(6.1, 9.2), ((6.1, 9.2), (6.1, 14.5))
    b = [slab(0, 6.1, 9.2, 14.5, 0, 5.2, pale), face(H, [(0, 5.1), (6.1, 5.1), (6.1, 5.35), (0, 5.8)], pale, out=0, near=-5.3), pitch(-.2, 5.85, 6.3, 5.38, 9.0, 14.7, tar, .1), slab(1.9, 6.1, 14.4, 17.4, 0, 2.5, pale), slab(0, .18, 1.6, 9.3, 0, 2.2, render)] + blockwork(H, .02, 6.08, 3.6, 5.15, joint, .25, .5) + blockwork(S, .02, 5.28, 0, 5.1, joint, .25, .5)
    b += [sheet(-.1, 4.35, .7, 9.2, 2.2, 3.7, tin, over=0, thick=.07)] + seams(-.1, 4.35, .7, 9.2, 2.12, 3.62, "#8f9aa0", .4) + [slab(t, t + .13, .9, 1.03, 0, 2.2, "#4a3830") for t in (.05, 1.4, 2.8, 4.1)] + [slab(0, 4.25, .88, 1.0, 2.05, 2.2, "#4a3830"), on(wall(4.3, 5.0), 0, 4.3, 0, 2.6, "#5a4a40", out=.03, pattern="timber_upright"), slab(.1, 4.25, 5.0, 9.2, 0, 2.4, "#5a4a40")] + [tent([(-1.7, -1.4), (-.1, -1.4), (-.1, .2), (-1.7, .2)], [(-.92, -.6), (-.88, -.6)], 1.2, 2.1, "#2f6a58"), slab(-.92, -.88, -.62, -.58, 0, 1.4, "#c9c9c5")]
    sep("440237399", "Warsztat z blaszaną wiatą, ul. Dąbrowskiej", "a taller workshop of pale blocks under a flat slope, before it an open lean-to of ribbed sheet on dark timber posts, a folded green parasol beside it. The rear and what stands under the roof are guessed.",
        [22.9713322, 53.8503453], 6.1, 17.4, colors(pale, tar, "#6a5a4c", joint), .05, b, cap=[2, 4, 10, 13], low=[(-1, 7, -1, 18.5, 0)], seen="the front over the garden")
    # the dark outbuilding at Borki
    coal, tin, oak = "#4a5058", "#9aa5ad", "#5a3f30"
    F, L = wall(9.6), ((0, 3.9), (0, 0))
    b = saddle(0, 9.6, 0, 1.95, 3.9, 3.0, 5.05, 3.0, 2.8, coal, tin, .3, (.25, .25), .08) + [q for k in range(1, 34) for q in [sheet(-.25 + .3 * k, -.21 + .3 * k, -.28, 1.95, 2.72 + .08, 5.05 + .08, "#8894a0", over=0, thick=.03)]] + blockwork(F, .02, 9.58, 0, 2.9, "#3a4048", .42, .9) + blockwork(L, .02, 3.88, 0, 2.9, "#3a4048", .42, .9)
    b += [on(F, 1.55, 2.45, .1, 2.15, "#2b2826", out=.04), on(((2.45, 0), (2.7, -.95)), 0, .95, .1, 2.15, "#9a6238", out=.05, pattern="timber_upright")] + [on(F, s - .52, s + .52, .1, 2.17, oak, out=.06, pattern="timber_upright") for s in (4.97, 7.25)] + [face(F, [(s - .1, 1.75), (s + .1, 1.75), (s + .1, 1.92), (s - .1, 1.92)], "#e2e2de", out=.075) for s in (4.95, 7.23)] + [on(F, 3.35, 3.5, 1.95, 2.02, "#e2e2de", out=.05)]
    b += lit(L, [(2.6, .8, .7, 1.6, 1)], oak) + [slab(8.4, 9.0, -.85, -.25, 0, .95, "#8a5a40"), slab(8.45, 8.95, -.3, -.2, .95, 1.45, "#8a5a40"), slab(9.7, 13.3, .6, 6.5, 0, 2.0, "#5a4a40", pattern="timber_upright"), pitch(9.6, 2.35, 13.5, 2.1, .4, 6.7, "#4a4844", .08)] + [on(wall(1.2, .6, 9.8), 0, 1.2, .1, 1.95, "#4a3a30", out=.04, pattern="timber_upright")] + pipes([(.05, -.12)], 2.8, "#a5adb2")
    b += [on(((-3.0, -8.6), (14.0, -8.0)), 0, 17.0, .25, 1.45, "#5a3f36", out=.02, near=-.02)] + [on(((-3.0, -8.6), (14.0, -8.0)), s, s + .06, 0, 1.55, "#4a332c", out=.04, near=-.04) for s in (0, 2.8, 5.6, 8.4, 11.2, 14.0, 16.9)] + [on(((-3.0, -8.6), (14.0, -8.0)), 0, 17.0, -.1, .25, "#b0aaa0", out=.08, near=-.08)]
    sep("440236375", "Grafitowa oficyna z trojgiem drzwi, ul. Borki", "a low outbuilding of blocks painted graphite, under a steep roof of bare corrugated sheet: an opening with a door of light boards thrown back, and two plank doors with little round signs; a wooden lean-to on the right, brown screens along the street.",
        [22.9697232, 53.8507585], 14.4, 11.7, colors(coal, tin, oak, "#3a4048"), 2.8, b, cap=[.3, 9.3, .3, 3.5], low=[(9.62, 16, -1, 13, 0), (-1, 9.62, 3.92, 13, 0)], seen="the front and the left end")


def kanalowa(street):
    """The house at the corner of Kanałowa and Ludowa."""
    sep = houses(street("ulica Kanałowa", "2024-09"))
    snow, ruby, iron, grey, brick = "#e6e6e2", "#a8423f", "#4a5258", "#8a8680", "#a85f42"
    n, e = 8.5, 7.4
    F, L, R, B = wall(n), left(e), side(n, e), ((n, e), (0, e))
    b = [slab(0, n, 0, e, 0, 4.6, snow)] + saddle(0, n, 0, e / 2, e, 5.15, 9.2, 5.0, 4.5, snow, ruby, .5, (.45, .45)) + foot((F, L, R, B), 1.5, grey, .02) + [sheet(q, q + .06, -.55, e / 2, 4.55, 9.2, iron, over=0, thick=.2) for q in (-.5, n + .44)]
    b += [sheet(3.1, 6.55, -1.55, .4, 3.8, 5.62, ruby, over=0, thick=.13), slab(3.1, 6.55, -1.62, -1.5, 3.7, 3.84, iron)] + [prism([(t + .11 * x, -1.2 + .11 * z) for x, z in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], 1.6, 3.85, "#5a6066") for t in (3.6, 5.95)]
    b += [across(3.5, 6.2, [(.9, 5.2), (3.6, 5.2), (3.6, 8.7), (.9, 6.75)], snow), sheet(3.0, 6.7, .5, 3.65, 6.6, 8.95, ruby, over=0, thick=.13)] + lit(wall(2.7, .9, 3.5), [(1.35, .75, 5.95, 6.65, 1)], WHITE)
    b += lit(F, [(1.9, 1.5, 2.35, 3.75, 2), (7.0, .6, 2.45, 3.7, 1), (2.05, .75, .7, 1.3, 1), (7.4, .8, .5, 1.25, 1)], WHITE) + leaf(F, 4.45, .95, 1.65, 3.7, "#3f484e", snow) + arched(F, 4.45, .4, 1.95, 3.5, "#aab4b8", "#c9d2d4", 1, .2, out=.07)
    band = "#5a646c"
    b += [on(F, a, z, y, y + .06, band, out=.03) for y in (2.4, 2.85, 3.3, 3.75) for a, z in ((0, 1.05), (7.45, n))] + [on(q, a, z, y, y + .06, band, out=.03) for y in (2.4, 2.85, 3.3, 3.75) for q, a, z in ((L, 5.0, e), (R, 0, 2.2))]
    b += lit(R, [(4.0, 1.0, 5.3, 6.6, 2), (4.0, 1.0, 2.5, 3.75, 2), (5.4, .6, .4, 1.1, 1)], WHITE) + lit(L, [(3.2, .8, 5.4, 6.6, 1), (3.2, .8, 2.4, 3.6, 1), (3.0, .6, .5, 1.1, 1)], WHITE) + lit(B, [(2.2, 1.4, 2.4, 3.8, 2), (6.0, 1.4, 2.4, 3.8, 2)], WHITE)
    b += steps(3.5, 6.1, -3.6, -1.5, 1.6, 9, "#6a7076", "#8f979c") + [slab(3.3, 6.3, -1.5, 0, 0, 1.6, "#6a7076")] + stack(5.6, 3.2, 8.3, 10.1, brick, .85, .7, pattern="brick") + [slab(5.75, 5.95, 3.1, 3.3, 10.1, 10.7, "#c9cdd0")] + skylight(4.75, 2.75, (0, 5.15), (e / 2, 9.2), "#6a7a84", .6) + pipes([(.06, -.1), (n - .06, -.1)], 4.4, iron)
    b = moved(b, 0, 6.0)
    silver = "#8a8f92"
    b += lane((-7.5, .3), (4.3, -.2), "iron", silver, None, ("#6d4a3e", .35), 1.25, 2.5) + bow_top((-7.5, .3), (4.3, -.2), silver, 1.25, 2.5) + gate((4.4, -.2), (5.3, -.3), 1.35, silver, n=6) + lane((5.4, -.3), (8.6, -.5), "iron", silver, None, ("#6d4a3e", .35), 1.25, 2.5) + bow_top((5.4, -.3), (8.6, -.5), silver, 1.25, 2.5) + gate((8.7, -.5), (13.2, -.8), 1.35, silver, n=26) + lane((13.3, -.8), (19.0, -1.2), "iron", silver, None, ("#6d4a3e", .35), 1.25, 2.5) + bow_top((13.3, -.8), (19.0, -1.2), silver, 1.25, 2.5)
    b += [q for t in (-.6, 1.8, 4.0, 6.6, 9.4) for q in [slab(t - .5, t + .5, 1.0, 2.0, .5, 1.25, "#4f7038", shape="bush", top="#5d8044"), slab(t - .05, t + .05, 1.45, 1.55, 0, .6, "#6a5a48")]] + clump(-5.4, 2.6, 2.4, 2.0, "#5d8a38", "#6d9a44") + [slab(-3.2, -2.2, 3.0, 4.0, 1.0, 2.3, "#5a2f28", pattern="timber"), tent([(-3.5, 2.7), (-1.9, 2.7), (-1.9, 4.3), (-3.5, 4.3)], [(-2.72, 3.5), (-2.68, 3.5)], 2.3, 2.95, "#4a2824"), slab(-3.1, -2.3, 3.1, 3.9, 0, 1.0, "#6a3a30", pattern="timber_upright")] + [slab(8.8, 13.0, -.6, 12.0, 0, .04, "#b58f80")]
    sep("439594784", "Biały dom pod czerwonym dachem, ul. Kanałowa, róg Ludowej", "a small white house on a high grey base under red sheet tiles: the slope runs down over a porch on two round posts, a little dormer sits above it, dark level bands dress the corners; grey steps with a steel rail, a fence with bowed spiked tops, clipped round bushes and a wooden well-house. The map draws it six metres nearer to the street; the model stands where the GUGiK survey has it.",
        [22.9951930, 53.8401711], 8.5, 7.0, colors(snow, ruby, WHITE, grey, chimney=brick), .05, b, cap=[3, 5, 2, 5], low=[(-1, 9.5, -1, 8, 0)], seen="the front and both gables")


DATES.update({
    "439594817": (2005, 2018, "small house of white blocks, not yet rendered in September 2024"),
    "439594822": (1950, 1980, "boarded house and yard buildings, with a new white block of two storeys beside them"),
    "439594811": (1950, 1970, "low house in pale green siding"),
    "439594854": (1945, 1960, "end of a long low house in cream siding, the same roof as Kozi Rynek 2"),
    "439594727": (1950, 1980, "boarded veranda and lean-to behind the house at Retmańska 2"),
    "440237257": (1960, 1985, "low yard house under one slope"),
    "440236497": (1960, 1985, "shed of bare grey blocks"),
})


def lelewela(street):
    """Two buildings of the narrow lane Lelewela."""
    sep = houses(street("ulica Jana Lelewela", "2024-09"))
    # 13
    block, joint, plum, concrete, oak = "#d5d2c9", "#a9a59b", "#4a3a40", "#a09d97", "#8a4f30"
    n, d = 7.4, 7.1
    F, L, R, B = wall(n), left(d), side(n, d), ((n, d), (0, d))
    b = [slab(0, n, 0, d, 0, 5.3, block)] + saddle(0, n, 0, 3.6, d, 5.75, 9.05, 5.7, 5.2, block, plum, .75, (.95, .95)) + foot((F, L, R, B), 1.6, concrete, .03) + [q for line, m, z in ((F, n, 5.3), (L, d, 5.3), (R, d, 5.3)) for q in blockwork(line, .02, m - .02, 1.6, z, joint, .25, .6)]
    b += seams(-.95, n + .95, -.75, 3.6, 5.06, 9.05, "#5d4b52", .36) + [on(F, 0, n, 5.0, 5.3, "#a29d95", out=.02)] + [on(F, s, s + .28, 4.6, 5.3, "#6a5a52", out=.025) for s in (1.8, 6.1)]
    b += lit(F, [(1.6, .7, .45, .95, 1), (5.4, .75, .45, .97, 1)], "#4a3a30") + [on(F, 5.2, 6.46, 2.45, 4.12, "#c9c6bc", out=.03)] + joints(F, 5.2, 6.46, [2.45 + .28 * k for k in range(7)], "#7a766e", .045) + [on(F, 5.2, 5.23, 2.45, 4.12, "#7a766e", out=.045), on(F, 6.43, 6.46, 2.45, 4.12, "#7a766e", out=.045)]
    b += [q for t0, t1 in ((-.95, .05), (n - .05, n + .95)) for q in [slab(t0, t1, -.1, d + .1, 4.35, 4.52, "#a5a29a")]] + lit(R, [(3.2, .85, 2.45, 3.95, 2), (3.5, 1.5, 5.3, 7.2, 3)], "#3a2f2c") + leaf(R, 4.15, .85, 1.62, 3.95, oak, "#6a4030", ((.35, .65, .25, .7),)) + lit(L, [(5.5, .55, 2.6, 4.1, 1), (2.2, .55, 2.6, 4.1, 1), (3.5, 1.0, 5.3, 7.0, 2)], "#3a2f2c") + leaf(L, 3.7, .85, 1.62, 3.95, oak, "#6a4030")
    b += [slab(n, n + 1.2, 3.4, 6.8, 1.4, 1.62, "#a5a29a")] + [slab(n + .05, n + 1.15, 3.4 - .3 * k, 3.7 - .3 * k, 0, 1.42 - .18 * k, "#a5a29a") for k in range(1, 8)] + grid(((n + 1.18, 1.2), (n + 1.18, 3.4)), 0, 2.2, 1.0, .9, "iron", "#6d4436") + stack(4.4, 3.0, 8.4, 9.9, "#9a5a44", .7, .6, pattern="brick") + pipes([(.05, -.09), (n - .05, -.09)], 5.0, "#3f3234")
    b += [slab(-2.6, -.3, 4.6, 6.4, 0, .9, "#7a6a5a", pattern="timber")] + lane((-6.0, -4.4), (2.4, -3.9), "iron", "#3f3430", None, ("#a5a29a", .1), 1.35, 2.6) + tree(-1.6, -2.4, 5.4, 4.0, 10.5, ("#4f7034", "#5d803e", "#446230"), "#7a6652") + clump(-4.8, 1.0, 3.6, 3.2, "#5d7a3c", "#6d8a48")
    sep("439594817", "Nieotynkowany domek z balkonami, ul. Lelewela", "a small house of bare white blocks on a concrete base under a steep plum-coloured sheet roof that stands far out: one window to the lane is bricked up with thinner stones, concrete balcony slabs without a rail stick out of both gables, a honey-brown door stands at the head of rough concrete steps.",
        [22.9970375, 53.8385316], n, d, colors(block, plum, "#3a2f2c", concrete, chimney="#9a5a44"), .05, b, cap=[2, 5, 2, 5], low=[(-1, 9, -1, 8, 0)], seen="the front and both gables")
    # 11
    russet, umber, chalk, stain, tin, screen = "#8a4a34", "#5f4a44", "#dcdcd8", "#4f3a30", "#6a5a52", "#6a4a3e"
    F, W, G = wall(7.8, 4.7, 5.9), wall(4.4, 2.2, 20.4), ((13.7, 4.7), (13.7, 9.6))
    b = [slab(5.9, 13.7, 4.7, 9.6, 0, 3.1, russet, pattern="timber")] + grained(saddle(5.9, 13.7, 4.7, 7.1, 9.6, 3.55, 5.15, 3.45, 3.0, russet, umber, .5, (.4, .4)), russet, "timber") + seams(5.5, 14.1, 4.2, 7.1, 3.22, 5.15, "#6d5650", .55)
    b += lit(F, [(5.9, .85, 1.3, 2.5, 1)], stain, case="#6a3626", wide=.09) + [slab(5.9, 9.0, 3.1, 4.75, 0, 2.6, russet, pattern="timber"), sheet(5.7, 9.2, 2.9, 4.8, 2.6, 3.3, umber, over=0), on(wall(3.1, 3.1, 5.9), .8, 2.2, .1, 2.2, "#a5503a", out=.04, pattern="timber_upright"), slab(13.7, 15.9, 5.4, 9.4, 0, 2.35, russet, pattern="timber"), pitch(13.6, 3.0, 16.3, 2.3, 5.1, 9.7, umber, .1), slab(14.4, 14.5, 7.0, 7.1, 2.8, 4.0, "#6a6e70")] + dish(1.9, 4.75, 4.2, .5, G, "#d9d9d6")
    b += stack(9.8, 7.0, 4.8, 6.1, "#7a5a4a", .7, .6, pattern="brick") + [slab(1.0, 6.0, 9.6, 28.0, 0, 2.5, "#8a6a55", pattern="timber"), pitch(.4, 3.05, 6.2, 2.4, 9.4, 28.2, tin, .1), slab(1.4, 5.9, 2.4, 9.8, 0, 2.4, "#8a6a55", pattern="timber"), pitch(.9, 2.95, 6.1, 2.55, 2.2, 9.8, tin, .1)]
    b += [slab(20.2, 24.9, 2.2, 18.9, 0, 5.6, chalk), pitch(19.4, 6.95, 25.6, 5.75, 1.3, 19.7, "#3a4048", .2), face(W, [(-.2, 5.5), (4.5, 5.5), (4.5, 5.85), (-.2, 6.75)], chalk, out=0, near=-16.7), slab(20.2, 24.9, .3, 2.3, 0, 2.6, "#c5c6c6"), sheet(19.7, 25.1, -.1, 2.4, 2.65, 3.15, "#4f3f3a", over=0), slab(19.7, 25.1, -.2, -.05, 2.45, 2.72, "#7a4a38")]
    H = wall(4.7, .3, 20.2)
    b += [on(H, .2, 4.5, 1.72, 1.8, screen, out=.05)] + [on(H, s, s + .08, 0, 1.8, screen, out=.05) for s in (.2, 1.9, 3.3, 4.42)] + [on(H, 3.4, 4.4, 2.05, 2.4, "#4a4038", out=.04)] + [slab(20.6, 21.4, 1.85, 2.2, 3.6, 4.3, "#d9dada")] + [on(((24.9, 2.2), (24.9, 18.9)), s, s + 1.4, y, y + 1.4, "#4d575c", out=.05) for s, y in ((3.2, 3.9), (7.0, 3.9), (11.0, 3.9), (7.0, .9), (11.0, .9))]
    b += [slab(24.9, 27.7, 2.4, 9.4, 2.9, 3.15, stain)] + grid(((24.95, 2.45), (27.7, 2.45)), 0, 2.75, 3.15, 1.0, "panel", stain) + grid(((27.65, 2.45), (27.65, 9.4)), 0, 6.95, 3.15, 1.0, "panel", stain) + [slab(t, t + .18, e, e + .18, 0, 5.0, stain) for t in (25.1, 27.4) for e in (2.5, 5.8, 9.1)] + [pitch(24.8, 5.45, 28.2, 5.0, 1.9, 9.9, "#3a4048", .16)] + [face(wall(1, 2.55, 26.4), q, stain, out=.05, near=-.05) for q in ([(.3, 4.85), (.45, 4.85), (1.0, 4.3), (1.0, 4.1)], [(.3, 2.8), (.45, 2.8), (1.0, 2.25), (1.0, 2.05)])]
    b += [on(((19.9, -.1), (25.0, -.25)), 0, 5.1, .12, 1.75, screen, out=.02, near=-.02)] + joints(((19.9, -.1), (25.0, -.25)), 0, 5.1, [.3 + .18 * k for k in range(8)], "#523830", .036) + [on(((19.9, -.1), (25.0, -.25)), s, s + .1, 0, 1.85, "#523830", out=.05, near=-.05) for s in (0, 2.5, 5.0)]
    b += lane((5.4, .6), (19.6, .0), "pales", "#a5503a", None, None, 1.35, 2.6) + [slab(14.2, 19.4, .4, 18.0, 0, .04, "#b5ada0"), slab(9.6, 12.0, 1.6, 3.4, 0, .75, "#d9c74a", shape="bush")] + thujas((28.6, 1.8), (28.8, 5.2), 3, 2.0, 6.6, ("#4f7034", "#5d803e", "#446230")) + [q for t, e, w, h in ((3.0, .8, 3.4, 3.0), (.6, 1.6, 3.2, 3.6), (6.0, 1.6, 2.2, 2.0)) for q in clump(t, e, w, h, "#5d7a3c", "#6d8a48")]
    sep("439594822", "Dom z rdzawych desek i nowy biały blok, ul. Lelewela 11", "one outline, two worlds: in the yard a low house of russet boards under brown seamed sheet with a big dish on its gable, and at the lane a plain white block of two storeys under one slope, with a low part in front and a roofed terrace of dark timber on its right side behind a screen of brown slats. Vines hide the left end; the sheds behind it follow the GUGiK survey.",
        [22.9971194, 53.8386237], 25.0, 28.1, colors(chalk, umber, stain, "#9a9690", chimney="#7a5a4a"), .05, b, cap=[21, 24, 4, 16], low=[(-1, 26, -1, 29.5, 0)], seen="the right half and the boarded house")


def kozi_rynek(street):
    """Three small houses of Kozi Rynek and Retmańska, where the pictures are of July 2012."""
    sep = houses(street("ulica Kozi Rynek and ulica Retmańska", "2012-07"))
    mint, tin, rust, white, felt = "#b9ccc0", "#9aa3a5", "#6a4a3e", "#e6e8e4", "#4a4a4c"
    F, L, R, P = wall(7.7), left(6.6), side(7.7, 6.6), wall(5.2, -.3, -2.2)
    b = [across(0, 7.7, [(0, 0), (6.6, 0), (6.6, 3.95), (0, 2.6)], mint, pattern="timber"), sheet(0, 7.7, 0, 6.6, 2.68, 4.02, tin, over=.15, thick=.08)] + seams(-.1, 7.8, -.1, 6.7, 2.62, 4.0, "#8a7a70", .4)
    b += lit(F, [(5.0, 1.6, .85, 2.35, 2)], white, case=white, wide=.07) + pipes([(7.4, -.12)], 2.6, rust, .1) + [on(F, 7.6, 7.72, 0, 2.6, "#f0f0ec", out=.03), on(F, 0, .1, 0, 2.6, "#f0f0ec", out=.03)] + stack(6.1, 5.0, 3.7, 4.9, "#5a4038", .5, .45, pattern="brick")
    b += [slab(-3.0, 1.0, -.3, 2.4, 0, 2.5, mint, pattern="timber"), pitch(-3.6, 2.98, 3.6, 2.68, -2.5, 2.5, felt, .16)] + lit(P, [(1.25, .85, .75, 2.2, 1)], white) + leaf(P, 2.35, .72, .1, 2.2, white, white, ((.15, .85, .45, .92),)) + [slab(t, t + .13, -2.35, -2.2, 0, 2.75, rust) for t in (-3.4, .2, 3.3)] + [slab(-3.0, 3.5, -2.4, -.3, 0, .15, "#8a6a55")] + grid(((-3.4, -2.3), (3.4, -2.3)), 0, 6.8, .15, .8, "boards", rust) + [on(((-3.4, -2.3), (3.4, -2.3)), .22 * k, .22 * k + .05, .15, .95, rust, out=.03, near=-.01) for k in range(31)] + [slab(-3.5, -3.3, -2.3, 2.4, 0, 2.7, "#eceeea")]
    b += logs(9.7, 15.6, .2, 1.85, 26, deep=1.6) + [slab(9.55, 9.7, .15, 1.9, 0, 2.0, rust), slab(15.6, 15.75, .15, 1.9, 0, 2.0, rust), pitch(9.3, 2.05, 12.6, 2.3, -.1, 2.2, felt, .1), pitch(12.6, 2.3, 16.0, 1.95, -.1, 2.2, felt, .1)]
    b += net((-4.0, -5.8), (9.6, -2.6), "#7aa5a5", high=1.1, gap=2.9) + clump(3.2, -3.2, 1.5, 1.3, "#4f7034", "#5d803e") + [slab(4.4, 8.6, -3.0, -1.4, 0, .35, "#6d9050", shape="bush")]
    sep("439594811", "Bladozielony domek z gankiem, ul. Kozi Rynek 3", "a low house in pale green level siding under one slope of old sheet, with a veranda on brown posts and a rail beside it; next to it a woodshed filled to the roof with split logs; vegetable beds behind pale blue-green wire mesh.",
        [22.9976121, 53.8401821], 7.7, 6.6, colors(mint, tin, white, "#a9b5ac", chimney="#5a4038"), .05, b, cap=[2, 5, 2, 5], low=[(-1, 9, -1, 8, 0)], seen="the front and the right side")
    cream, zinc, cocoa = "#dcd8c4", "#98a4aa", "#7a3a24"
    F, L, P, S = wall(5.1, 0, 2.6), ((2.6, 5.6), (2.6, 0)), wall(2.6, 5.6), ((0, 10.2), (0, 5.6))
    b = [slab(2.6, 7.7, 0, 7.2, 0, 3.0, cream, pattern="timber"), slab(2.6, 8.1, 7.0, 10.2, 0, 2.8, cream, pattern="timber"), slab(0, 2.7, 5.6, 10.0, 0, 2.3, cream, pattern="timber"), sheet(-.2, 2.7, 5.4, 10.2, 2.35, 2.6, "#8a8a86", over=0, thick=.1)]
    b += grained([face(L, [(-1.6, 2.9), (5.6, 2.9), (5.6, 3.05), (2.5, 5.7), (-1.6, 3.5)], cream, out=0, near=-5.1)], cream, "timber") + [sheet(2.2, 7.75, -.35, 3.1, 2.75, 5.72, zinc, over=0), sheet(2.2, 7.95, 3.1, 10.4, 5.72, 2.85, zinc, over=0)] + seams(2.2, 7.75, -.35, 3.1, 2.75, 5.72, "#8a969c", .55)
    b += lit(F, [(2.53, 1.46, 1.0, 2.33, 2)], WHITE, sill="#7a5a48") + lit(L, [(3.6, .75, .95, 2.25, 1), (1.4, .5, .95, 2.2, 1), (2.6, .5, 4.1, 4.7, 1)], WHITE) + leaf(P, 1.35, .95, .1, 2.1, cocoa, WHITE) + lit(P, [(.4, .5, 1.1, 2.0, 1)], WHITE) + [slab(.1, .5, 5.2, 5.5, 1.5, 1.9, "#b03a4a", shape="bush"), slab(2.0, 2.4, 5.2, 5.5, 1.5, 1.9, "#b03a4a", shape="bush")] + [on(F, 0, .1, 0, 3.0, "#f0eee6", out=.03)] + pipes([(2.55, -.15)], 2.8, "#98a4aa")
    ore = "#7a4a42"
    b += net((2.4, -3.5), (8.4, -3.4), ore, high=1.15, gap=2.4) + gate((-1.6, -3.7), (.6, -3.6), 1.2, ore, n=9) + gate((.7, -3.6), (2.3, -3.5), 1.2, ore, n=7) + [slab(-.8, 2.2, -3.4, 5.4, 0, .04, "#b07a70")] + [q for k, (c, e) in enumerate((("#c9a83c", "#6d8a40"), ("#b0405a", "#6d8a40"), ("#d9c050", "#7a9a48"), ("#a85a8a", "#6d8a40"))) for q in clump(3.6 + 1.3 * k, -2.1, 1.5, 1.1, c, e)]
    sep("439594854", "Szczyt długiego kremowego domu, ul. Kozi Rynek 2", "the gable end of a long low house in cream level siding under a pale seamed sheet roof, whose other part has its own model; white windows, a low entrance wing with a brown door behind it, an iron gate with scrolls and a flower garden.",
        [22.9978984, 53.8399939], 8.2, 10.2, colors(cream, zinc, WHITE, "#a9a596", chimney="#c9c5ba"), .05, b, cap=[4, 7, 2, 6], low=[(-1, 9.5, -1, 11.5, 0)], seen="the front and the gable")
    # the veranda behind Retmańska 2
    jade, grit, tar = "#3f8068", "#a88a6a", "#4f5654"
    A, B = ((13.4, 1.1), (12.0, 4.6)), ((13.2, 5.1), (12.2, 7.7))
    u, m = (-.371, .929), (-.929, -.371)                                       # along the wall and into the plot
    back = lambda s0, s1, e: ((12.35 + m[0] * s0 + u[0] * e, 7.8 + m[1] * s0 + u[1] * e), (12.35 + m[0] * s1 + u[0] * e, 7.8 + m[1] * s1 + u[1] * e))  # noqa: E731
    b = [face(back(1.53, 4.3, -2.9), [(0, 0), (2.77, 0), (2.77, 3.0), (0, 2.38)], jade, out=0, near=-3.95), face(back(.18, 4.7, 0), [(0, 0), (4.52, 0), (4.52, 3.0), (0, 1.9)], grit, out=0, near=-2.95)]
    b += [face(back(-.45, 4.8, 0), [(0, 1.8), (5.25, 3.07), (5.25, 3.19), (0, 1.92)], tar, out=.25, near=-3.1), face(back(1.1, 4.45, -2.9), [(0, 2.33), (3.35, 3.08), (3.35, 3.2), (0, 2.45)], tar, out=.1, near=-4.3)]
    b += [on(A, 0, 3.77, 1.95, 2.35, jade, out=.03, pattern="timber_upright"), on(A, 0, 3.77, 0, .85, "#5a9484", out=.03), on(A, .1, 3.6, .85, 1.95, white, out=.05), on(A, 3.6, 3.77, 0, 2.35, "#2f6a54", out=.06)] + [on(A, .2 + .56 * k, .2 + .56 * k + .5, .95, 1.86, "#aeb8b4", out=.065) for k in range(6)]
    b += [on(B, .1, 2.6, 1.45, 1.8, "#3a3a38", out=.03), on(B, 1.0, 2.5, 1.5, 1.8, "#8a8a86", out=.045)] + lit(((13.4, 1.1), (10.0, 1.1))[::-1], [(1.7, .85, .1, 1.95, 1)], "#a5672f")
    sep("439594727", "Zielona weranda z desek, ul. Retmańska 2", "a low boarded lean-to in jade green behind the house with the yellow and red roof: a white window of six tall panes with lace curtains fills the wall, black felt runs down over it and over a rough-rendered store beside it. The rear walls are guessed.",
        [22.9965090, 53.8401474], 13.4, 8.1, colors(jade, tar, white, grit), .05, b, cap=[8, 10, 3, 5], low=[(-1, 14.5, -1, 9.5, 0)], seen="the end towards the lane")


def nad_jeziorem(street):
    """Two low buildings between Żeglarska and Spacerowa, where the pictures are of September 2017."""
    sep = houses(street("ulica Żeglarska and ulica Spacerowa", "2017-09"))
    cream, tin, umber = "#d9cfb0", "#b9c2c6", "#4a3a34"
    F, L, R = ((0, 1.2), (12.0, 0)), ((0, 24.5), (0, 1.2)), side(7.6, 24.5)
    b = [prism([(.05, 1.2), (12.0, .02), (12.75, 8.15), (.45, 8.15)], 0, 3.6, cream), slab(.2, 7.4, 8.1, 24.5, 0, 3.0, cream), sheet(-.5, 13.2, -.4, 6.4, 3.62, 4.55, tin, over=0), sheet(-.3, 12.9, 6.4, 8.6, 4.55, 3.6, tin, over=0), pitch(-.2, 4.15, 7.8, 3.2, 8.3, 24.8, tin, .1), across(.2, 12.6, [(1.2, 3.5), (8.1, 3.5), (6.4, 4.45)], cream), face(((.2, 8.1), (7.4, 8.1)), [(0, 2.9), (7.2, 2.9), (7.2, 3.2), (0, 4.1)], cream, out=0, near=-16.3)]
    b += lit(F, [(3.5, .95, 1.25, 2.25, 1), (7.9, 1.5, .8, 2.2, 2), (6.25, .9, 2.8, 3.5, 1)], umber) + leaf(F, 1.8, .85, .1, 2.25, umber) + leaf(F, 9.2, .95, .1, 2.2, umber) + pipes([(.1, 1.0), (11.95, -.2)], 3.5, "#3f3634") + lit(R, [(11.0, 1.2, 1.1, 2.3, 2), (16.0, 1.2, 1.1, 2.3, 2)], umber) + lit(L, [(6.0, 1.2, 1.1, 2.3, 2), (12.0, 1.2, 1.1, 2.3, 2)], umber)
    b += lane((-4.6, -2.2), (13.4, -4.4), "pales", "#4a3832", "#b9b5a9", ("#b9b5a9", .3), 1.4, 3.0, "#8f4a40", wide=.42) + tree(-2.2, 1.0, 4.2, .9, 5.2, ("#5d7a3c", "#6d8a48", "#527034"))
    sep("440237257", "Niski dom w podwórzu, ul. Żeglarska", "a low cream house under a flat roof of pale sheet, set back in the yard: brown windows and doors, a small loading hatch under the eave, brown pales between piers of white blocks. The long wing behind follows the GUGiK survey, its windows are guessed.",
        [22.9723974, 53.8535334], 12.8, 24.6, colors(cream, tin, umber, "#a9a08c"), .05, b, cap=[2, 6, 3, 8], low=[(-1, 14, -1, 26, 0)], seen="the front")
    ash, brick = "#8f8a84", "#9a5a48"
    F, R, L = wall(5.0), side(5.0, 14.4), left(14.4)
    b = [slab(0, 5.0, 0, 12.3, 0, 2.5, ash), face(F, [(0, 2.4), (5.0, 2.4), (5.0, 3.6), (0, 2.65)], ash, out=0, near=-12.3), pitch(-.15, 2.66, 5.0, 3.66, -.15, 12.4, "#8f4a42", .06), slab(0, 5.0, 12.3, 14.4, 0, 2.0, ash)] + blockwork(F, .02, 4.98, 0, 2.55, "#76716b", .25, .5) + blockwork(R, .02, 12.2, 0, 3.5, "#76716b", .25, .5) + [on(R, 2.55, 3.95, 0, 3.6, brick, out=.03, pattern="brick")] + stack(4.75, 3.3, 3.4, 4.95, "#6a6460", .9, .6, cap="#4a4644")
    b += [on(L, s - .45, s + .45, .05, 2.0, "#5a463a", out=.05, pattern="timber_upright") for s in (3.0, 7.0, 11.0)] + cypress(5.8, 1.7, 1.3, 5.6) + gate((5.1, .3), (7.3, .1), 1.5, "#7a3632", n=11) + [slab(-1.6, -.1, -.3, 0, 0, 1.2, "#9a968e")] + clump(6.4, 5.0, 2.0, 1.1, "#4f7034", "#5d803e")
    sep("440236497", "Szopa z szarych pustaków z ceglanym pasem, ul. Spacerowa 6", "a windowless shed of bare grey blocks at the corner, rising to one side, with an upright strip of red brick under its square chimney; a thuja against the wall and a rusty iron gate beside it. The side away from the street is guessed.",
        [22.9718319, 53.8542667], 5.0, 14.4, colors(ash, "#8f4a42", "#5a463a", "#76716b", chimney="#6a6460"), .05, b, cap=[1, 4, 2, 10], low=[(-1, 6, -1, 15.5, 0)], seen="the two walls towards the street")


DATES.update({
    "1106006272": (1975, 1995, "store of white blocks along the pavement"),
    "1106006273": (1975, 1995, "store of white blocks along the pavement"),
    "247391738": (1982, 1996, "steep-roofed house with loggias clad in boards on every side"),
    "247391737": (1970, 1990, "low yard building with a high blank wall to the street"),
    "439595254": (1970, 1990, "garage and store of white blocks with a boarded front"),
})


def piwna(street):
    """The corner of Piwna, Przemysłowa and Słodowa."""
    sep = houses(street("ulica Piwna and ulica Słodowa", "2024-09"))
    chalk, joint, steel, oak = "#dcd8cf", "#a59f94", "#6d7d8a", "#6a5040"
    for way, name, what, anchor, n, d, y0, y1, z0, z1, extra in (
            ("1106006272", "Magazyn z białych pustaków, ul. Piwna 17", "a long blank wall of white blocks along the pavement under a flat roof, whose rafter ends show beneath a fascia of bare blue-grey sheet; a vine climbs over its right end.", [22.9992341, 53.8430578], 16.5, 5.4, 4.15, 3.95, 3.6, 3.3,
             [q for t, w, h in ((17.0, 1.2, 3.4), (17.4, 1.2, 2.8)) for q in clump(t, .5, w, h, "#4f7a34", "#5d8a3e")]),
            ("1106006273", "Drugi magazyn z białych pustaków, ul. Piwna 17", "the second store of the same white blocks: a blank wall to the pavement under a flat roof with a fascia of blue-grey sheet on wooden rafter ends, a low concrete kerb along its foot, bushes at the left corner.", [22.9995145, 53.8432355], 14.9, 4.3, 3.45, 3.05, 3.1, 2.8,
             [q for t, w, h in ((-.9, 1.3, 1.4), (-1.9, 1.5, 1.8)) for q in clump(t, .4, w, h, "#4f7a34", "#5d8a3e")] + [slab(-.5, 16.0, -.62, -.5, 0, .22, "#b5b2aa")])):
        F, L, R = wall(n), left(d), side(n, d)
        lift = lambda t, a, z: a + (z - a) * t / n  # noqa: B023, E731
        b = [body([(0, 0), (n, 0), (n, y1 - .25), (0, y0 - .25)], 0, d, chalk), dict(shape="loft", axis="t", rect_m=[-.5, n + .4, -.55, d + .3], from_m=min(z0, z1) - .3, to_m=y0 + .1, ends_m=[[-.55, d + .3, y0 - .22, y0 - .02], [-.55, d + .3, y1 - .22, y1 - .02]], color=steel, top="#8a98a2")]
        b += [face(((-.5, -.56), (n + .4, -.56)), [(0, y0 - .34), (n + .9, y1 - .34), (n + .9, y1 + .02), (0, y0 + .02)], steel, out=.03)] + [slab(t, t + .1, -.5, 0, lift(t, y0, y1) - .42, lift(t, y0, y1) - .24, oak) for t in [.7 + 1.55 * k for k in range(int(n / 1.55))]]
        b += blockwork(F, .02, n - .02, 0, min(y0, y1) - .4, joint, .245, .43) + blockwork(L, .02, d - .02, 0, y0 - .5, joint, .245, .43) + blockwork(R, .02, d - .02, 0, y1 - .5, joint, .245, .43)
        b += [on(((n, d), (0, d)), s - .5, s + .5, .1, 2.1, oak, out=.05, pattern="timber_upright") for s in (n * .3, n * .7)] + extra
        sep(way, name, what, anchor, n, d, colors(chalk, "#8a98a2", oak, joint), .05, b, cap=[2, n - 2, 1, d - 1], seen="the whole wall along the street", low=[(-1, n + 1, -1, d + 1, 0)])
    # 14, the corner of Przemysłowa
    cream, honey, brick, umber, tin, rail_ = "#d8d2c4", "#a5793f", "#9a5c48", "#3f322c", "#a59a8e", "#4a342c"
    w0, w1, f, g = 0.0, 8.8, 1.5, 11.6
    F, W, L, R, B = wall(4.4, f), wall(3.3, 3.2, 4.4), ((w0, g), (w0, f)), ((7.7, 3.2), (7.7, g)), ((7.7, g), (w0, g))
    b = [slab(w0, 4.4, f, g, 0, 7.0, cream), slab(4.3, 7.7, 3.2, g, 0, 7.4, cream)] + [face(q, [(0, 6.9), (10.1, 6.9), (10.1, 7.05), (4.6, 10.45), (0, 7.75)] if q is L else [(0, 7.3), (8.4, 7.3), (8.4, 7.75), (3.8, 10.45), (0, 7.9)], cream, out=0, near=-7.7 if q is L else -.1) for q in (L, R)]
    b += [sheet(-1.0, 9.6, .75, 7.0, 6.55, 10.55, tin, over=0), sheet(-1.0, 9.6, 7.0, 12.3, 10.55, 7.3, tin, over=0)] + seams(-1.0, 9.6, .75, 7.0, 6.55, 10.55, "#8f8478", .62) + [q for x in (-1.05, 9.6) for q in [sheet(x, x + .06, .75, 7.0, 6.42, 10.42, "#a8793f", over=0, thick=.2), sheet(x, x + .06, 7.0, 12.3, 10.42, 7.17, "#a8793f", over=0, thick=.2)]]
    b += foot((F, W, L, R, B), 2.25, brick, .03, pattern="brick") + lit(F, [(2.1, 1.95, 3.25, 4.7, 2), (2.0, 1.6, 1.0, 1.9, 2)], umber) + [on(W, 0, 3.3, 2.45, 7.3, honey, out=.03, pattern="timber")] + lit(W, [(1.75, 1.6, 5.2, 7.2, 2), (1.3, 1.2, 3.35, 4.7, 2)], umber, out=.05) + leaf(W, 2.6, .85, 2.5, 4.7, umber, umber, ((.15, .85, .4, .92),))
    b += [slab(4.4, 9.2, .5, 3.25, 4.72, 4.9, "#cfc8ba"), slab(3.9, 10.8, .3, 3.25, 2.22, 2.42, "#cfc8ba")] + grid(((4.4, .55), (9.2, .55)), 0, 4.8, 4.9, .95, "boards", rail_) + grid(((3.9, .35), (10.8, .35)), 0, 6.9, 2.42, .95, "boards", rail_) + grid(((10.75, .35), (10.75, 3.2)), 0, 2.85, 2.42, .95, "boards", rail_)
    b += [slab(t, t + .3, e, e + .3, 0, 2.25, brick, pattern="brick") for t in (4.5, 7.0, 10.4) for e in (.4, 2.8)] + [slab(8.0, 8.3, .8, 1.1, 2.4, 6.6, cream), slab(9.1, 9.4, .8, 1.1, 0, 6.6, cream)] + logs(4.95, 7.0, 2.6, 1.9, 11, deep=.55)
    b += [on(L, 2.6, 8.2, 2.5, 8.2, honey, out=.03, pattern="timber"), slab(-1.25, 0, 3.3, 9.0, 4.72, 4.9, "#cfc8ba"), slab(-1.25, 0, 3.3, 9.0, 2.22, 2.42, "#cfc8ba")] + [q for y in (4.9, 2.42) for q in grid(((-1.2, 9.0), (-1.2, 3.3)), 0, 5.7, y, .95, "boards", rail_)] + lit(L, [(1.2, 1.2, 5.1, 6.6, 2), (4.0, 1.4, 5.0, 7.1, 2), (6.3, 1.2, 5.3, 6.8, 2), (4.0, 1.4, 2.6, 4.6, 2), (1.2, 1.2, 3.2, 4.6, 2), (3.4, .9, 8.45, 9.1, 1)], umber, out=.05)
    b += lit(R, [(2.4, .9, 8.5, 9.2, 1), (4.6, .9, 5.0, 7.0, 1), (4.6, .9, 2.5, 4.5, 1), (1.3, 1.1, 3.2, 4.5, 2), (1.3, 1.1, 1.0, 1.9, 2)], umber) + [slab(7.7, 9.2, 5.6, 9.6, 4.72, 4.9, "#cfc8ba"), slab(7.7, 9.2, 5.6, 9.6, 2.22, 2.42, "#cfc8ba")] + [q for y in (4.9, 2.42) for q in grid(((9.15, 5.6), (9.15, 9.6)), 0, 4.0, y, .95, "boards", rail_)] + stack(4.3, 5.3, 9.0, 11.9, "#b5aa98", .8, .7, pattern="brick") + pipes([(-.1, 1.35)], 6.6, rail_)
    plum = "#5a3a38"
    b += lane((-6.0, -3.3), (13.6, -3.5), "iron", plum, None, ("#8f5a4a", .2), 1.35, 3.2) + [slab(-8.2, -6.1, -3.4, -3.0, 0, 1.6, "#e2e0da"), slab(-8.3, -6.0, -3.5, -2.9, 1.6, 1.85, plum)] + lane((-8.2, 11.6), (-8.2, -3.2), "iron", plum, None, ("#8f5a4a", .2), 1.35, 3.2) + [slab(t, t + .45, -3.7, -3.2, 0, 1.55, "#e2e0da") for t in (13.7, 14.6, 20.4)] + [slab(t - .05, t + .5, -3.75, -3.15, 1.55, 1.72, plum) for t in (13.7, 14.6, 20.4)] + gate((15.1, -3.45), (20.3, -3.45), 1.4, plum, n=30)
    b += [q for t, e, w, h, c in ((-3.2, .4, 2.2, 6.2, ("#35522c", "#3d5c32", "#2f4a28")), (-4.4, 3.4, 2.0, 5.4, ("#35522c", "#3d5c32", "#2f4a28")), (-4.6, -1.6, 2.3, 4.4, ("#8a7a3c", "#9a8a48", "#7a6c34")), (12.6, 4.4, 2.4, 6.2, ("#8a7a3c", "#9a8a48", "#7a6c34")), (13.2, 6.8, 2.4, 6.4, ("#8a7a3c", "#9a8a48", "#7a6c34"))) for q in cypress(t, e, w, h, c)]
    sep("247391738", "Dom z loggiami w drewnie, ul. Piwna, róg Przemysłowej", "a tall house at the corner under a steep roof of grey sheet: the white front stands on a base of red brick, and at every corner the roof runs on over balconies with level brown boards before walls clad in honey-coloured timber, propped on slim white pillars; clipped dark conifers, iron pales and white piers with maroon caps.",
        [22.9997653, 53.8432338], 10.4, 10.8, colors(cream, tin, umber, brick, chimney="#b5aa98"), .05, b, cap=[2, 5, 4, 9], low=[(-1, 11.5, -1, 12, 0)], seen="the front and both gables")
    # Słodowa
    lime, sand, tar, rust = "#cfccc6", "#c9b27c", "#4a4644", "#7a3f30"
    F, G, R = wall(5.1, 0, 2.7), wall(2.7, 0), ((7.8, 0), (7.8, 7.8))
    b = [across(2.7, 7.8, [(0, 0), (7.8, 0), (7.8, 2.3), (0, 3.35)], lime), sheet(2.6, 7.95, -.2, 8.0, 3.45, 2.35, tar, over=0, thick=.12), slab(2.55, 8.0, -.28, -.14, 3.28, 3.62, tar), slab(0, 2.75, 0, .3, 0, 2.0, lime), slab(-.03, 2.75, -.04, .34, 2.0, 2.08, "#a9a59d")]
    b += [on(F, a, z, y0, y1, "#a9a499", out=.015) for a, z, y0, y1 in ((.4, 1.3, .3, .55), (2.0, 3.4, .1, .35), (3.6, 4.6, .4, .6), (.9, 1.5, 1.0, 1.15))] + [on(G, .15, .6, 1.4, 1.95, "#33383c", out=.12)] + [on(((2.7, 7.8), (2.7, 0)), 0, 7.4, .1, 3.0, sand, out=.03)] + lit(((2.7, 7.8), (2.7, 0)), [(3.0, 1.3, 1.0, 2.2, 3), (5.6, .8, 1.0, 2.2, 1)], WHITE)
    b += gate((-2.6, -.2), (-.05, -.1), 1.45, rust, n=2) + net((-7.0, -.7), (-2.7, -.2), rust, high=1.45, gap=2.1) + [slab(-6.6, 0, -.1, 6.0, 0, .04, "#a5877a")]
    b += tree(1.3, -.7, 2.8, 2.6, 7.4, ("#5d7a34", "#6d8a3e", "#52702e"), "#6a6058") + spruce(5.2, -1.0, 1.9, 4.4, "#5a6a4a") + spruce(8.0, -1.0, 2.4, 5.2, "#4a6040") + tree(-4.2, .6, 4.6, 2.4, 7.2, ("#7a8a3c", "#8a7f3c", "#6a7a34"), "#5a4a40")
    sep("247391737", "Oficyna za wysokim murem, ul. Słodowa", "a low yard building that turns a high blank wall to the street, its white paint peeling, under a black fascia; the sand-coloured side with a window looks into the yard behind a lower wall with a letter box; rusty red mesh gates; small spruces and a lime along the kerb.",
        [23.0000495, 53.8428638], 7.8, 7.8, colors(lime, tar, WHITE, "#a9a499"), .05, b, cap=[4, 7, 2, 6], low=[(-1, 9, -1, 9, 0)], seen="the wall to the street and the yard side")
    pale, dusk = "#d5cfc2", "#4a322a"
    F, Y = wall(3.8, .1, 10.0), wall(9.0, 2.7, .1)
    b = [across(10.0, 13.6, [(.1, 0), (6.6, 0), (6.6, 2.55), (.1, 3.0)], pale), face(((10.0, .1), (13.7, .1)), [(0, 2.3), (3.7, 2.3), (3.7, 2.65), (0, 3.05)], pale, out=.05), pitch(9.8, 3.12, 14.0, 2.68, -.25, 6.8, "#7a8a94", .12), slab(.1, 10.0, 2.7, 6.6, 0, 2.75, pale), sheet(.1, 10.0, 2.7, 6.6, 3.15, 2.8, "#6a6a68", over=.15, thick=.08)]
    b += blockwork(F, .02, 3.7, 0, 3.0, "#8f897e", .25, .5) + blockwork(Y, .02, 9.0, 0, 2.75, "#8f897e", .25, .5) + [on(F, .15, 2.7, .05, 2.35, dusk, out=.06, pattern="timber_upright")] + [slab(14.2, 17.4, .4, 3.6, 2.35, 2.5, "#7a7d7a")] + [slab(t, t + .16, .5, .66, 0, 2.4, "#5a3a30") for t in (14.4, 15.8, 17.2)] + logs(14.5, 17.1, 2.4, 1.9, 12)
    b += [slab(6.3, 9.5, -1.6, 2.6, 0, 2.25, "#9aa0a2"), slab(6.2, 9.6, -1.7, 2.7, 2.25, 2.33, "#4a4a4a")] + ribs(((6.3, -1.6), (9.5, -1.6)), .05, 3.15, .08, 2.2, "#b9bec0", .26) + [on(((6.3, -1.6), (9.5, -1.6)), 1.55, 1.6, .1, 2.2, "#5a5e60", out=.05), on(((6.3, -1.6), (9.5, -1.6)), 1.65, 1.9, .9, 1.1, "#3a3a3a", out=.06)]
    b += net((9.7, -1.7), (13.2, -1.6), rust, high=1.45, gap=1.8) + net((13.3, -1.6), (18.0, -1.5), rust, high=1.45, gap=2.3) + [slab(9.8, 18.0, -1.5, 5.5, 0, .04, "#a5877a"), slab(12.0, 12.7, -1.2, -.5, 0, 1.1, "#5a4438")] + spruce(3.6, -.6, 4.8, 8.6, "#4a6a40") + tree(14.4, -.4, 3.4, 2.2, 6.6, ("#7a8a3c", "#8a7f3c", "#6a7a34"), "#5a4a40")
    sep("439595254", "Garaż z pustaków i blaszak, ul. Słodowa", "a store of white blocks with a gate of dark upright boards under a sloping sheet roof, beside it a small garage of bare ribbed steel; mesh gates in rusty red frames, a big spruce over the left half and a chestnut in the yard. The part behind the spruce is guessed.",
        [23.0002360, 53.8429461], 13.8, 6.7, colors(pale, "#7a8a94", dusk, "#8f897e"), .05, b, cap=[11, 13, 2, 5], low=[(-1, 15, -1, 8, 0)], seen="the front of the right half")


DATES.update({
    "440236648": (2005, 2011, "small new house with balconies in its gable, finished by July 2012"),
    "440236391": (2006, 2016, "brick house still without render in July 2012"),
    "439594679": (1972, 1986, "cube of two storeys, insulated and given a new roof after 2012"),
    "440236983": (1965, 1985, "rendered shed with a lean-to of white blocks"),
})


def wloscianska(street):
    """Two new houses at the edge of the fields, where the pictures are of July 2012."""
    sep = houses(street("ulica Włościańska", "2012-07"))
    snow, coal, lemon, wine, oak = "#dedcd3", "#3f4346", "#d8c86a", "#4f3436", "#7a4528"
    # Kwaśna 72
    x0, x1, f, g = -.2, 9.6, 2.65, 10.9
    F, R, L, B = wall(x1 - x0, f, x0), ((x1, f), (x1, g)), ((x0, g), (x0, f)), ((x1, g), (x0, g))
    b = [slab(x0, x1, f, g, 0, 3.3, snow)] + saddle(x0, x1, f, 7.0, g, 3.75, 8.45, 4.1, 3.2, snow, coal, .7, (.75, .95)) + [sheet(x, x + .08, f - .7, 7.0, 3.03, 8.48, "#33373a", over=0, thick=.2) for x in (x0 - .78, x1 + .9)]
    b += foot((F, R, L, B), .42, wine, .03) + lit(F, [(3.85, 1.35, 1.25, 2.8, 2)], oak, case=lemon, wide=.09, sill="#4a4a4a") + lit(R, [(2.15, 1.05, .95, 2.4, 2), (2.2, .95, 3.5, 5.0, 2)], oak, case=lemon, wide=.09) + leaf(R, 4.7, 1.05, .45, 2.45, oak, lemon, ((.1, .9, .3, .95),)) + leaf(R, 5.0, 1.05, 3.05, 5.0, oak, lemon, ((.08, .46, .08, .94), (.54, .92, .08, .94))) + [face(R, [(3.7, 6.7), (4.6, 6.7), (4.15, 7.3)], oak, out=.05)]
    b += [slab(x1, x1 + 1.05, 3.6, 9.9, 2.7, 2.95, snow), slab(x1, x1 + 1.05, 3.0, 3.6, 2.7, 4.1, snow), slab(x1, x1 + 1.05, 9.9, 10.5, 2.7, 4.1, snow)] + grid(((x1 + 1.0, 3.6), (x1 + 1.0, 9.9)), 0, 6.3, 2.95, .95, "iron", "#2f3133") + [slab(x1, x1 + 2.5, 5.9, 10.2, .3, .45, "#a8705a")] + [q for line, n in ((((x1 + 2.45, 5.9), (x1 + 2.45, 10.2)), 4.3), (((x1, 5.95), (x1 + 2.45, 5.95)), 2.45), (((x1 + 2.45, 10.15), (x1, 10.15)), 2.45)) for q in grid(line, 0, n, .45, .9, "iron", "#2f3133")] + [slab(x1 + 2.1, x1 + 2.4, e, e + .3, 0, .3, "#5a5a58") for e in (6.0, 9.8)]
    b += [pitch(-3.1, 3.05, x0, 5.0, 6.4, 11.4, coal, .16), slab(-2.7, -2.4, 6.7, 7.0, 0, 3.3, "#5a3a30"), slab(-2.9, x0, 10.6, 10.9, 0, 3.4, snow), slab(-2.9, x0, 10.55, 10.62, 0, 1.4, wine), slab(-3.4, x0, 6.0, 11.0, 0, .14, "#8f9094"), slab(-2.4, -1.0, 5.0, 5.6, .7, .76, "#6a3a2c"), slab(-1.8, -1.6, 5.2, 5.4, 0, .7, "#2f3133")] + leaf(L, 1.6, 1.0, .15, 2.3, oak, lemon) + lit(L, [(5.6, 1.1, 1.0, 2.4, 2), (3.8, 1.2, 4.6, 6.0, 2)], oak, case=lemon, wide=.09)
    b += stack(1.3, 7.3, 7.9, 9.2, "#b58a4a", 1.0, .7, cap="#b58a4a", pattern="brick") + [slab(1.25, 1.3, 7.3, 7.35, 9.2, 10.3, "#5a5a5a")] + dish(1.3, 7.2, 9.9, .4, None, "#3a3c3e") + pipes([(x0 + .1, f - .1), (x1 - .1, f - .1)], 3.2, "#33373a")
    mesh = "#2f5a48"
    b += net((-6.5, -2.0), (12.8, -2.4), mesh, high=1.35, gap=2.5, base=("#b5b2a8", .2)) + net((12.8, -2.4), (17.4, .6), mesh, high=1.35, gap=2.7, base=("#b5b2a8", .2)) + net((17.4, .6), (18.0, 12.0), mesh, high=1.35, gap=2.5, base=("#b5b2a8", .2)) + [prism([(-7.2 + .55 * x, 8.2 + .55 * z) for x, z in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], 0, .8, "#a5673a"), tent([(-8.2, 7.2), (-6.2, 7.2), (-6.2, 9.2), (-8.2, 9.2)], [(-7.22, 8.2), (-7.18, 8.2)], 1.8, 2.3, "#7a4a30")] + [slab(t, t + .1, 8.15, 8.25, .8, 1.85, "#7a4a30") for t in (-7.7, -6.8)]
    sep("440236648", "Biały dom z balkonem na cały szczyt, ul. Kwaśna 72", "a small white house under a steep roof of dark tiles: brown windows in yellow reveals, a long balcony with curved iron bars across the gable towards the fields and a terrace on short posts below it, a porch under a lean-to roof on the other side; green wire mesh, a wooden well in the garden.",
        [22.9642386, 53.8380847], 9.9, 10.4, colors(snow, coal, oak, wine, chimney="#b58a4a"), .05, b, cap=[2, 8, 4, 9], low=[(-1, 11, -1, 12, 0)], seen="the front and both gables")
    # 7
    clay, joint, tile, pine, larch, grey = "#a8513f", "#8f8a84", "#33463f", "#c79a5c", "#a5663a", "#9a9a96"
    F, P, G, L, S, R = wall(5.3, 1.2, .6), wall(3.75, 0, 5.98), wall(5.9, 1.2, 9.7), ((.6, 11.9), (.6, 1.2)), ((6.0, 1.2), (6.0, 0)), ((15.6, 1.2), (15.6, 14.8))
    b = [slab(.6, 15.6, 1.2, 11.9, 0, 4.0, clay), slab(5.95, 9.72, 0, 1.3, 0, 4.0, clay), slab(9.5, 15.6, 11.8, 14.8, 0, 4.0, clay)] + hips(.6, 15.6, 1.2, 11.9, 4.5, 9.0, tile, over=.95) + hips(9.4, 15.6, 6.0, 14.8, 4.5, 7.2, tile, over=.95)
    b += [q for a, z in ((2.55, 6.3), (10.35, 14.1)) for q in grained(gablet(a + .7, z - .7, 1.5, 6.0, 4.4, 7.3, 8.75, larch, tile, over=.95, out=.75), larch, "timber")] + lit(wall(2.4, 1.5, 3.25), [(1.2, 1.4, 5.75, 7.1, 2)], "#5a2f22") + lit(wall(2.4, 1.5, 11.05), [(1.2, 1.4, 5.75, 7.1, 2)], "#5a2f22")
    b += [pitch(4.9, 4.95, 7.85, 7.95, -3.1, 5.6, tile, .16), pitch(7.85, 7.95, 10.8, 4.95, -3.1, 5.6, tile, .16), face(wall(4.4, .1, 5.65), [(0, 4.0), (4.4, 4.0), (4.4, 5.5), (2.2, 7.7), (0, 5.5)], larch, out=0, near=-1.5, pattern="timber"), pitch(4.9, 4.7, 7.85, 7.7, -3.18, -3.08, tile, .4), pitch(7.85, 7.7, 10.8, 4.7, -3.18, -3.08, tile, .4)]
    b += [prism([(t + .19 * x, -2.55 + .19 * z) for x, z in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], .6, 5.35, pine) for t in (6.1, 9.7)] + [slab(5.8, 10.0, -2.7, -2.4, 5.2, 5.4, pine), slab(5.6, 10.1, -2.9, .1, 0, .6, grey)] + [slab(7.2 - .3 * k, 9.2 + .3 * k, -2.9 - .32 * k, -2.55 - .32 * k, 0, .6 - .15 * k, grey) for k in range(1, 4)]
    b += lit(F, [(2.4, 1.6, 1.6, 3.5, 2)], "#5a2f22", case=grey, wide=.12) + leaf(P, 1.35, 1.0, .62, 3.0, "#8a4f2c", grey, ((.15, .85, .75, .95),)) + lit(P, [(3.05, .65, 1.4, 3.1, 1)], "#5a2f22", case=grey, wide=.1) + lit(S, [(.65, .45, 1.6, 3.4, 1)], "#5a2f22", case=grey, wide=.1) + lit(L, [(3.4, 1.0, 1.7, 3.5, 1), (5.7, .9, 1.7, 3.5, 1), (8.0, 1.2, 1.7, 3.5, 2)], "#5a2f22", case=grey, wide=.1) + lit(R, [(4.0, 1.2, 1.4, 2.8, 2), (9.0, 1.2, 1.4, 2.8, 2)], "#5a2f22", case=grey, wide=.1)
    for s, w, y in ((1.45, 2.45, 2.65), (4.15, 2.45, 2.25)):                        # the two boarded gates of the garage
        b += [on(G, s - w / 2, s + w / 2, .05, y, pine, out=.05), on(G, s - .015, s + .015, .05, y, "#7a5a34", out=.085)] + [on(G, s - w / 2 + w * a, s - w / 2 + w * z, .05 + (y - .05) * p, .05 + (y - .05) * q, "#b58648", out=.07) for a, z in ((.06, .26), (.28, .46), (.54, .72), (.74, .94)) for p, q in ((.05, .3), (.36, .5), (.56, .95))] + [on(G, s + v - .3, s + v + .3, h, h + .06, "#2f2c2a", out=.09) for v in (-w / 2 + .3, w / 2 - .3) for h in (.35, y - .35)]
    b += [q for line, n, y in ((F, 5.3, .75), (P, 3.7, .7), (G, 5.9, 0), (L, 10.7, .75), (R, 13.6, .3)) for q in blockwork(line, .02, n - .02, y, 4.0, joint, .24, .5)] + [on(F, 0, 5.3, 0, .75, grey, out=.03), on(L, 0, 10.7, 0, .75, grey, out=.03), on(F, 1.5, 2.6, .15, .6, "#33302e", out=.045), on(F, .95, 1.03, .3, 3.9, "#b5b2aa", out=.035)] + stack(6.6, 5.6, 7.4, 9.6, "#5a5654", .7, .7) + dish(6.35, 5.1, 9.2, .45, None, "#7a2f30") + pipes([(.65, 1.05), (15.6, 1.0)], 4.0, "#26302c")
    b += [slab(-1.0, 17.0, -11.0, -3.6, 0, .03, "#c0ad8f"), slab(15.9, 17.2, 2.0, 5.0, 0, 1.6, "#7a5a3c", shape="bush")] + logs(15.8, 17.4, 1.6, 1.7, 8)
    sep("440236391", "Dom z ceglanych pustaków pod trzema szczytami, ul. Włościańska 7", "a house of bare red hollow blocks under dark green glazed tiles, three gables to the front: two boarded dormers and between them a deep porch on round posts of peeled pine; beside it a pair of garage gates of new light boards with black iron hinges. It stood without render in July 2012 and may be finished by now.",
        [22.9627246, 53.8386370], 15.6, 14.8, colors(clay, tile, "#5a2f22", grey, chimney="#5a5654"), .05, b, cap=[3, 12, 4, 9], low=[(-1, 17, -1, 16, 0)], seen="the front and the left side")


def jacwieska(street):
    """The two ends of Jaćwieska at Waryńskiego."""
    sep = houses(street("ulica Jaćwieska and ulica Waryńskiego", "2024-09"))
    snow, graph, frame, base_ = "#e2e0da", "#454b50", "#e9e9e6", "#a9a69e"
    F, R, L, W, V, B = wall(8.4, 0, 1.9), ((10.3, 0), (10.3, 9.3)), ((1.9, 9.3), (1.9, 0)), ((11.8, 4.9), (11.8, 9.3)), wall(1.5, 4.9, 10.3), ((10.3, 9.3), (1.9, 9.3))
    b = hips(1.9, 10.3, 0, 9.3, 7.45, 9.2, graph, over=.85) + [slab(1.0, 11.2, -.9, 10.2, 7.0, 7.12, "#c9c9c4"), slab(1.05, 11.15, -.88, -.76, 7.0, 7.25, "#33383c")] + foot((F, R, L, B), .9, base_, .02)
    b += lit(F, [(2.2, 1.4, 4.45, 5.9, 2), (2.3, 1.2, 1.85, 3.2, 2), (2.7, .7, .35, .75, 1), (5.0, .8, .35, .75, 1)], frame) + lit(R, [(2.35, 1.7, 4.45, 5.85, 2), (7.3, 1.15, 4.6, 5.8, 1), (2.4, 1.7, 1.8, 3.25, 2)], frame, sill="#5a5e60") + lit(L, [(3.0, 1.2, 4.45, 5.9, 2), (6.5, 1.2, 4.45, 5.9, 2), (3.0, 1.2, 1.85, 3.2, 2), (6.5, 1.2, 1.85, 3.2, 2)], frame)
    b += [tent([(9.9, 4.2), (12.5, 4.2), (12.5, 10.0), (9.9, 10.0)], [(10.3, 5.6), (10.3, 8.6)], 3.4, 4.35, graph)] + lit(W, [(.9, .9, 1.7, 3.1, 1), (2.7, 1.4, 1.7, 3.1, 2)], frame) + lit(V, [(.75, .8, 1.7, 3.1, 1)], frame) + [slab(-.0, 1.95, 2.9, 6.4, 3.3, 3.5, graph)] + stack(5.8, 5.2, 8.6, 10.2, "#7a6a60", .9, .6, cap="#33383c", pattern="brick") + [slab(8.0, 8.12, 2.6, 2.72, 7.8, 8.9, "#33383c")] + pipes([(1.95, -.1), (10.3, 9.4)], 6.9, "#33383c")
    b += net((-3.0, -7.0), (16.0, -7.4), "#5a4a40", high=1.2, gap=2.6) + net((16.0, -7.4), (16.6, 12.0), "#5a4a40", high=1.2, gap=2.6) + [q for t, d, w, h, c in ((2.0, -3.2, 2.4, 1.6, ("#a8a04a", "#b5ad58")), (4.8, -4.6, 2.6, 1.7, ("#b08a3c", "#a89a48")), (7.4, -3.4, 2.0, 1.9, ("#5d7a48", "#6d8a54")), (13.6, 1.8, 2.8, 2.2, ("#4f7034", "#5d803e")), (14.2, 5.6, 2.8, 2.5, ("#4f7034", "#5d803e")), (13.4, 9.4, 2.4, 2.0, ("#5d7a3c", "#6d8a48"))) for q in clump(t, d, w, h, *c)] + spruce(1.0, -4.8, 1.4, 2.2, "#7a9a98") + spruce(10.4, -4.6, 1.3, 1.8, "#7a9a98")
    sep("439594679", "Biały dom pod grafitowym dachem, ul. Jaćwieska, róg Waryńskiego", "a white cube of two storeys under a low hipped roof of graphite sheet with deep eaves, on one side a glazed porch under its own dark roof; a shrubbery of many colours along the wire fence. In July 2012 the house was still brown with cream bands.",
        [23.0000764, 53.8385971], 11.8, 9.3, colors(snow, graph, frame, base_, chimney="#7a6a60"), 7.0, b, cap=[2.4, 9.8, .5, 8.8], low=[(-1, 1.88, -1, 10, 3.3), (10.32, 13, -1, 4.88, 0), (10.32, 13, 4.9, 10, 3.4)], seen="the front and the right side")
    sep = houses(street("ulica Jaćwieska", "2012-07"))
    ash, block, joint, zinc, rust = "#a39f97", "#cbc5ba", "#8f897f", "#929ca2", "#8f4a42"
    F, W, R = wall(4.3, 2.75, 2.0), ((-2.6, -.3), (6.3, .8)), ((6.3, 2.75), (6.3, 10.0))
    b = [body([(2.0, 0), (6.3, 0), (6.3, 3.6), (2.0, 3.25)], 2.75, 10.0, ash), pitch(1.9, 3.27, 6.45, 3.64, 2.65, 10.1, "#6a6a66", .08)] + lit(F, [(1.6, .75, 2.25, 2.62, 1)], "#6a4a38") + stack(5.4, 8.6, 3.5, 4.3, "#d5d0c4", .6, .5, pattern="brick") + [slab(5.6, 5.68, 2.55, 2.63, 2.5, 6.6, "#8a5a48")] + [on(((5.1, 2.59), (6.2, 2.59)), 0, 1.1, y, y + .08, "#4a4a48", out=.05) for y in (6.0, 6.4)]
    b += [face(W, [(0, 0), (4.9, 0), (4.9, 1.75), (0, 1.75)], block, out=0, near=-2.55), face(W, [(4.85, 0), (8.97, 0), (8.97, 1.6), (4.85, 2.3)], block, out=0, near=-2.0)] + blockwork(W, .02, 4.85, 0, 1.75, joint, .25, .44) + blockwork(W, 4.87, 8.95, 0, 1.6, joint, .25, .44)
    b += [sheet(-2.75, 2.35, -.5, 2.75, 1.72, 2.35, zinc, over=0, thick=.07)] + [sheet(-2.7 + .42 * k, -2.66 + .42 * k, -.5, 2.75, 1.8, 2.43, "#7a858c", over=0, thick=.05) for k in range(12)] + [pitch(2.2, 2.38, 6.6, 1.65, .0, 2.75, "#8a9aa4", .1), slab(6.0, 6.7, .5, 1.1, 1.5, 1.6, "#a5a298")]
    b += lane((6.8, .4), (11.8, 1.0), "iron", rust, None, None, 1.35, 2.4) + [q for t, d, w, h in ((7.6, 7.4, 2.4, 3.4), (8.4, 5.4, 2.0, 1.8)) for q in clump(t, d, w, h, "#4f7034", "#5d803e")] + [on(R, 2.6, 3.5, .05, 2.05, "#5a463a", out=.05)]
    sep("440236983", "Szopa z dobudówką z białych pustaków, ul. Jaćwieska", "a shed of rough grey render with one small window under the eave, and before it, along the unpaved street, a low lean-to of white blocks under two bits of sheet roof that slope different ways; a mast with wires, a red iron fence.",
        [23.0002744, 53.8383211], 6.3, 10.1, colors(ash, "#6a6a66", "#6a4a38", joint), .05, b, cap=[3, 5, 4, 9], low=[(-1, 7.5, -1, 11, 0)], seen="the street side")


DATES.update({
    "440049894": (1920, 1960, "weathered boarded barn under a sheet roof of two ages"),
    "440050017": (1920, 1960, "tall weathered barn with its gable to the lane and a lean-to before it"),
    "440049730": (2000, 2010, "guest house of two wings, finished by July 2012"),
    "440237423": (1935, 1965, "small house with clipped gables, rendered anew before July 2012"),
    "440236562": (1960, 1990, "maroon boarded shed"),
})


def pickets(p0, p1, color, high=1.25, step=.19, w=.1, rail_=None):
    """A plain fence of pointed pales on two rails, each a little higher or lower than the next."""
    long = ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    n = int(long / step)
    b = [on((p0, p1), 0, long, y, y + .08, rail_ or color, out=-.02, near=-.06) for y in (.3, high - .35)]
    for k in range(n):
        h, s = high + .05 * ((k * 7) % 5 - 2) / 2, step * k
        b.append(face((p0, p1), [(s, .04), (s + w, .04), (s + w, h - .1), (s + w / 2, h), (s, h - .1)], color, out=.015, near=-.015))
    return b


def chabrowa(street):
    """Two barns and a guest house at Chabrowa, where the pictures are of July 2012."""
    sep = houses(street("aleja Chabrowa", "2012-07"))
    old, dark, steel, felt, pale_, rust = "#6d655c", "#544d46", "#b9c0c4", "#7a786e", "#6a6156", "#8a5f48"
    n, g = 14.6, 5.4
    F, L, R = wall(n), ((0, g), (0, 0)), side(n, g)
    b = [slab(0, n, 0, g, 0, 3.05, old, pattern="timber_upright")] + grained(saddle(0, n, 0, 2.7, g, 3.35, 6.0, 3.35, 3.0, old, steel, .35, (.3, .35), .08), old, "timber_upright") + [sheet(9.75, n + .36, -.36, 2.7, 3.09, 6.1, felt, over=0, thick=.1), sheet(9.75, n + .36, 2.7, g + .36, 6.1, 3.09, felt, over=0, thick=.1)] + seams(-.3, 9.7, -.35, 2.7, 3.0, 6.0, "#8a9298", .55)
    b += [on(q, 0, m, 2.0, 3.1, "#5f574e", out=.1, pattern="timber_upright") for q, m in ((F, n), (L, g), (R, g))] + [on(F, 4.2, 9.75, .1, 1.95, dark, out=.04, pattern="timber")] + [on(F, s, s + .1, .1, 1.95, "#7a7166", out=.07) for s in (4.2, 6.0, 7.9, 9.65)] + [face(F, [(4.35, 1.75), (4.5, 1.9), (6.0, .3), (5.85, .15)][::-1], "#7a7166", out=.08)] + foot((F,), .22, "#6a4a48", .05)
    b += pickets((-7.0, -3.4), (15.6, -.9), pale_) + [q for t, w, h in ((14.9, 1.6, 2.2), (13.6, 1.4, 1.0)) for q in clump(t, -.7, w, h, "#7a9a3c", "#8aaa48")] + [q for t in (2.0, 6.4, 10.2) for q in clump(t, -.6, .9, .7, "#7a8a48", "#c9c5b0")]
    sep("440049894", "Stodoła z czarnych desek, al. Chabrowa", "a long low barn of weathered grey-black boards in two overlapping rows, a sliding gate of level planks behind a crooked picket fence; the left two thirds of the roof are in new bare sheet, the rest in grey felt.",
        [22.9801839, 53.8294061], 14.6, 4.9, colors(old, steel, dark, "#6a4a48"), .05, b, cap=[3, 11, 1.5, 3.5], low=[(-1, 16, -1, 6, 0)], seen="the whole front and the left gable")
    F, R, L = wall(8.3, 2.8), side(8.3, 23.2), ((0, 23.2), (0, 2.8))
    b = [slab(0, 8.3, 2.8, 23.2, 0, 4.1, old, pattern="timber_upright")] + grained(gabled(8.3, 23.2, (4.35, 4.35), (4.15, 8.2), old, rust, base=4.05, front=2.8, over=.45, out=.3, back=.3, verge="#7a7670", thick=.1), old, "timber_upright")
    k = (8.2 - 4.35) / 4.15
    b += [pitch(4.15, 8.24, 8.75, 8.24 - k * 4.6, 2.5, 4.1, steel, .14)] + [pitch(4.15, 8.22, 8.75, 8.22 - k * 4.6, 4.1 + 1.6 * j, 4.14 + 1.6 * j, "#6d4a38", .13) for j in range(1, 12)] + [on(F, 0, 8.3, 4.0, 4.12, dark, out=.1)]
    b += [on(F, 5.9, 7.2, .1, 3.7, "#5a5650", out=.05, pattern="timber_upright")] + [on(F, s, s + .06, .2, 2.5, "#a9b9c4", out=.1) for s in (6.0, 7.0)] + [face(F, [(6.0, a), (6.06, a), (7.06, z), (7.0, z)], "#a9b9c4", out=.1) for a, z in ((1.2, .3), (1.3, 2.4))]
    b += [slab(-2.9, 3.6, -.3, 2.8, 0, 2.2, old, pattern="timber_upright"), body([(-2.9, 2.1), (3.6, 2.1), (3.6, 3.2), (-2.9, 2.3)], -.3, 2.8, old, pattern="timber_upright"), slab(3.6, 5.8, .8, 2.8, 0, 3.1, old, pattern="timber_upright"), pitch(-3.2, 2.32, 6.1, 3.62, -.7, 2.8, felt, .1)] + [on(((8.3, 2.8), (8.3, 23.2)), 17.6, 20.2, .1, 3.2, dark, out=.05, pattern="timber_upright")] + [face(R, [(a, .2), (a + .1, .2), (z + .1, 3.0), (z, 3.0)] if a < z else [(a, .2), (a + .1, .2), (z + .1, 3.0), (z, 3.0)], "#8a7a68", out=.09) for a, z in ((14.9, 17.2), (17.2, 14.9))]
    b += pickets((-6.4, -3.9), (3.0, -2.8), pale_) + pickets((3.0, -2.8), (19.0, -.5), pale_) + pickets((19.0, -.5), (20.4, 14.0), pale_) + clump(9.4, 20.4, 2.4, 3.2, "#6d9040", "#7aa04c") + clump(-4.0, 1.0, 2.6, 1.9, "#7a9a3c", "#8aaa48") + [slab(-.6, 2.0, -.9, -.4, 0, .6, "#4f8a78")]
    sep("440050017", "Wysoka stodoła szczytem do alei, al. Chabrowa", "a tall old barn of blackened upright boards, its steep gable to the lane, the roof rusty red but for one bright strip of new sheet along the edge; a low lean-to of boards under felt before it, a gate with crossed braces on the long side, a picket fence round the meadow.",
        [22.9801698, 53.8292491], 8.3, 23.2, colors(old, rust, dark, dark), .05, b, cap=[2, 6, 5, 20], low=[(-1, 9.5, -1, 24.5, 0)], seen="the gable and the right side")
    # the guest house
    peach, brick, tile, umber, white = "#cfa07c", "#9f5440", "#8a4a3a", "#3f2c26", "#e9e6dd"
    stones = ("#8d8078", "#a5958a", "#7a6a68", "#9a7a70", "#b0a59a")
    F, G, P, Q, E, W = wall(6.1, 0, 3.0), ((9.1, 0), (9.1, 4.4)), wall(1.5, 4.4, 9.1), ((9.2, 5.0), (9.2, 8.6)), ((12.0, 8.6), (12.0, 19.6)), ((3.0, 14.4), (3.0, 0))
    b = [slab(3.0, 9.1, 0, 14.4, 0, 4.0, peach), slab(2.1, 12.0, 8.6, 19.6, 0, 4.0, peach), slab(2.1, 7.5, 19.5, 22.7, 0, 4.0, peach), slab(9.0, 10.5, 4.4, 8.7, 0, 3.9, peach)]
    b += gabled(9.1, 14.4, (4.35, 4.35), (6.05, 7.4), peach, brick, base=3.95, t0=3.0, over=.55, out=1.0, back=0, verge="#a5604a") + hips(2.1, 12.0, 7.6, 19.6, 4.35, 9.05, brick, over=.7) + rear(2.1, 7.5, 13.0, 22.7, 3.9, 4.5, 6.9, peach, brick, over=.5, out=.4)
    b += [sheet(8.9, 12.75, 4.0, 8.4, 3.95, 5.6, brick, over=0), slab(9.1, 12.4, 4.6, 8.7, 3.6, 3.95, white)] + [prism([(12.0 + .2 * x, 4.95 + .2 * z) for x, z in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))], .15, 3.6, "#d9cdb5"), slab(9.1, 12.4, 4.6, 8.7, 0, .15, "#a5958a")]
    b += lit(F, [(1.95, .86, 1.55, 2.55, 2), (4.55, .87, 1.55, 2.55, 2)], umber, case=white, wide=.13) + leaf(F, 3.2, 2.05, 3.95, 6.05, umber, white, ((.06, .47, .05, .96), (.53, .94, .05, .96))) + deck(4.2, 9.0, -1.1, 0, 3.8, white, "#4a4440", thick=.2) + [slab(4.0, 8.1, -.75, -.6, 6.0, 6.16, "#5a3a2c"), slab(6.0, 6.12, -.75, -.6, 6.1, 7.4, "#5a3a2c")] + [face(wall(3, -.7, 4.55), q, "#5a3a2c", out=.05, near=-.05) for q in ([(1.4, 6.2), (1.55, 6.2), (.85, 7.0), (.7, 6.9)], [(1.45, 6.2), (1.6, 6.2), (2.3, 6.9), (2.15, 7.0)])]
    b += [q for s in (1.95, 4.55) for q in pots(3.0 + s - .45, 3.0 + s + .45, -.2, 1.2, 3, "#c04a60")] + gate_panel(G, .85, 3.55, 2.85, "#4a3a36", "#3a2d2a", 5) + [on(G, .65, .85, .05, 3.05, white, out=.05), on(G, 3.55, 3.75, .05, 3.05, white, out=.05), on(G, .65, 3.75, 2.85, 3.05, white, out=.055)] + [on(G, s, s + .55, 1.95, 2.25, "#5a666c", out=.075) for s in (1.3, 2.55)]
    b += rubble(((10.5, 4.45), (10.5, 8.6)), .05, 4.1, .15, 3.6, "#8d8078", stones, .42) + lit(((10.5, 4.45), (10.5, 8.6)), [(1.2, 1.7, .2, 2.6, 2), (3.2, .8, 1.1, 2.7, 1)], umber, out=.09)
    at = lambda s: s - 8.6  # noqa: E731
    b += lit(E, [(at(10.35), .95, 1.0, 2.45, 2), (at(12.75), 1.6, .95, 2.45, 2), (at(15.8), 1.4, .95, 2.45, 2), (at(18.0), .85, 1.0, 2.45, 1)], umber, case=white, wide=.12) + [slab(12.1, 12.35, d - .6, d + .6, .8, 1.25, "#c0483c", shape="bush") for d in (10.35, 12.75, 15.8, 18.0)]
    b += [slab(8.4, 12.0, 9.9, 19.2, 4.0, 5.75, peach), dict(shape="loft", axis="t", rect_m=[6.9, 12.9, 9.5, 19.6], from_m=5.55, to_m=9.2, ends_m=[[12.4, 15.6, 9.05, 9.2], [9.5, 19.6, 5.55, 5.7]], color=brick, top=brick), pitch(11.95, 4.75, 12.95, 3.95, 9.0, 19.9, tile, .12)] + lit(((12.02, 9.9), (12.02, 19.2)), [(d - 9.9, .95, 4.72, 5.45, 1) for d in (10.8, 13.1, 15.9, 18.6)], umber)
    b += lit(W, [(3.0, 1.2, 1.1, 2.4, 2), (8.0, 1.2, 1.1, 2.4, 2)], umber, case=white, wide=.1) + stack(5.0, 9.2, 7.4, 9.4, "#c9a05a", .8, .7, cap="#c9a05a", pattern="brick") + [lying(9.6, 6.55, 10.6, 5.55, 8.9, 9.7, "#5a666c", lift=.18)] + pipes([(3.05, -.1), (9.0, -.12), (12.1, 8.7), (12.1, 19.5)], 3.9, "#4a322c")
    maroon = "#6a2f2a"

    def fielded(p, z, bays):
        """Rounded maroon pales between thick piers of field stone on a low stone wall."""
        long = ((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5
        q = rubble((p, z), 0, long, 0, .5, "#7a7068", stones, .4, .16)
        for i in range(bays + 1):
            s = long * i / bays
            q += rubble((p, z), max(0, s - .35), min(long, s + .35), .45, 1.45, "#7a7068", stones, .36, .22)
        m = int(long / .2)
        return q + [on((p, z), .2 * i, .2 * i + .13, .55, 1.35, maroon, out=.02, near=-.02) for i in range(m)] + [on((p, z), 0, long, y, y + .08, maroon, out=-.02, near=-.06) for y in (.65, 1.15)]
    b += fielded((-3.0, -9.6), (13.0, -8.0), 5) + fielded((17.6, -6.4), (19.4, 24.0), 9) + gate((13.4, -8.0), (17.4, -6.5), 1.4, maroon, fill="slats", n=8) + [on(((13.4, -8.0), (17.4, -6.5)), .19 * i, .19 * i + .13, .1, 1.4, maroon, out=.05) for i in range(22)]
    b += [slab(-3.4, 1.4, 1.0, 14.0, 0, 1.9, "#4f7a38", shape="bush"), slab(12.6, 17.0, -5.5, 9.0, 0, .04, "#b5a59a")] + clump(14.8, 13.4, 3.4, 1.0, "#5d8a4a", "#6d9a58") + clump(4.6, -1.6, 1.8, .7, "#7a8a4a", "#a58ab0") + clump(7.4, -1.6, 1.8, .7, "#7a8a4a", "#c98a4a") + [face(((1.0, -5.0), (2.4, -5.0)), p_, "#6a5040", out=.05) for p_ in ([(0, 0), (.14, 0), (.85, 2.6), (.71, 2.6)], [(1.26, 0), (1.4, 0), (.69, 2.6), (.55, 2.6)], [(.2, .85), (1.2, .85), (1.2, .95), (.2, .95)])]
    sep("440049730", "Dom gościnny z ozdobnym balkonem, al. Chabrowa 14", "a peach-coloured house of two wings under red-brown tiles: towards Prądzyńskiego a gable with open timbers in its peak above a balcony of twisted iron, on the lane a garage, a corner porch on a pale column before a wall of field stone, and a long dormer with four small windows; red geraniums in every window, a fence of maroon pales between piers of field stone. The sign is left out.",
        [22.9797622, 53.8288472], 12.0, 22.8, colors(peach, brick, umber, "#a58a78", chimney="#c9a05a"), .05, b, cap=[4, 8, 2, 18], low=[(-1, 13.5, -2, 24, 0)], seen="the gable and the whole side towards the lane")


def grzybowa(street):
    """Two small buildings of Grzybowa, where the pictures are of July 2012."""
    sep = houses(street("ulica Grzybowa", "2012-07"))
    ecru, copper, white, umber = "#d5cabb", "#8f5a4a", "#e6e4de", "#7a4a3a"
    x0, x1, g = 1.8, 9.9, 7.1
    F, R, L = wall(x1 - x0, 0, x0), side(x1, g), ((x0, g), (x0, 0))
    eave, ridge, drop = 3.75, 7.35, 1.35
    k = (ridge - eave) / (g / 2)
    b = [slab(x0, x1, 0, g, 0, 3.6, ecru), across(x0, x1, [(0, 3.5), (g, 3.5), (g, eave), (g / 2 + drop / k, ridge - drop), (g / 2 - drop / k, ridge - drop), (0, eave)], ecru)] + halfhip(x0, x1, 0, g, eave, ridge, drop, copper, over=.5, ends=.35) + seams(x0 - .3, x1 + .3, -.5, g / 2 - drop / k, eave - .5 * k, ridge - drop, "#7d4c3e", .5)
    b += [face(side(x1 + .32 - .9, g), [(g / 2 - .5, ridge - .5), (g / 2 + .5, ridge - .5), (g / 2, ridge + .3)], "#8a978f", out=.02), body([(x1 - 1.3, ridge - .6), (x1 - .62, ridge - .6), (x1 - .62, ridge + .05), (x1 - 1.3, ridge + .05)], g / 2 - .28, g / 2 + .28, copper)]
    b += lit(F, [(4.9, 1.05, 1.45, 2.8, 2), (2.0, 1.05, 1.45, 2.8, 2)], white, sill=umber) + lit(R, [(2.05, .85, 1.15, 2.7, 1), (4.2, .75, 4.35, 5.55, 1)], white, sill=umber) + lit(L, [(4.6, .8, 4.35, 5.55, 1)], white) + [on(R, 0, .32, 0, 3.4, "#a5775a", out=.02), on(F, 7.8, 8.1, 0, 3.4, "#a5775a", out=.02), on(R, 6.8, 7.1, 0, 3.4, "#a5775a", out=.02)] + rubble(R, .02, 7.08, 0, .28, "#7a6a60", ("#8d7a70", "#6d5d55", "#9a8a80"), .3)
    b += [slab(0, 1.9, 1.9, 5.1, 0, 2.9, ecru), sheet(-.3, 1.9, 1.6, 5.4, 2.95, 3.15, copper, over=0)] + leaf(((0, 5.1), (0, 1.9)), 1.6, .9, .1, 2.1, umber, white) + lit(wall(1.8, 1.9), [(.9, .9, 1.2, 2.3, 1)], white) + stack(6.0, 3.6, 6.8, 8.6, "#7a5c48", .85, .7, pattern="brick") + pipes([(x1 + .05, -.15)], 3.4, umber, .13) + [slab(4.0, 4.05, 3.5, 3.55, 7.3, 8.3, "#5a5a5a")]
    jade, maroon = "#3f8a6a", "#5f2c28"
    b += net((-2.0, -5.4), (7.6, -5.5), jade, high=1.2, gap=2.4, base=("#a5968a", .35)) + [slab(t, t + .16, -5.6, -5.4, 0, 1.5, maroon) for t in (7.65, 8.75, 12.0)] + net((7.85, -5.5), (8.75, -5.5), jade, high=1.35, gap=1.0) + net((8.95, -5.5), (11.95, -5.5), jade, high=1.35, gap=1.5)
    b += [slab(10.2, 12.8, -5.3, 9.0, 0, .04, "#a86a60"), slab(7.8, 10.2, -5.3, -.2, 0, .035, "#a86a60")] + spruce(5.6, -2.0, 2.5, 3.2, "#6d8f92") + clump(8.0, -1.5, 1.3, 1.3, "#6d8a48", "#7a9a54") + clump(1.6, -3.0, 2.2, 1.3, "#c9a83c", "#7a9a48")
    sep("440237423", "Domek ze ściętymi szczytami, ul. Grzybowa", "a small ecru house under a copper-brown seamed roof whose gables are clipped by little hips with a glazed peak above them; white windows with brown sills, corners picked out in tan, a base of dark stone; a brick chimney, a blue spruce, a paved yard behind green mesh and rusty posts.",
        [23.0063257, 53.8373586], 9.9, 7.1, colors(ecru, copper, white, "#7a6a60", chimney="#7a5c48"), .05, b, cap=[3, 8, 2, 5], low=[(-1, 11, -1, 8, 0)], seen="the front and the right gable")
    ox, plank, zinc = "#6a2c30", "#53242a", "#9aa5ab"
    F, L, R = wall(7.8), left(7.2), side(7.8, 7.2)
    b = [slab(0, 7.8, .4, 7.2, 0, 2.5, ox, pattern="timber"), sheet(0, 7.8, .4, 7.2, 2.55, 2.95, zinc, over=.35, thick=.08), across(0, 7.8, [(.4, 2.4), (7.2, 2.4), (7.2, 2.9), (.4, 2.5)], ox)] + [on(q, a, z, 0, 1.0, plank, out=.03, pattern="timber_upright") for q, a, z in ((wall(7.8, .4), 0, 7.8), (L, 0, 6.8), (R, .4, 7.2))] + [on(q, a, z, 1.0, 1.06, "#4a1f24", out=.05) for q, a, z in ((wall(7.8, .4), 0, 7.8), (L, 0, 6.8), (R, .4, 7.2))]
    b += [on(wall(7.8, .4), 1.4, 2.5, .1, 2.1, plank, out=.05, pattern="timber_upright")] + lit(wall(7.8, .4), [(4.6, .9, 1.2, 1.9, 2)], "#4a1f24") + pipes([(-.1, .3)], 2.5, "#7f878a") + [slab(-4.2, -.8, -2.9, 9.0, 0, .04, "#a5a19c")] + [prism([(-2.5, -2.4 + 3.2 * i), (-1.5, -1.6 + 3.2 * i), (-2.5, -.8 + 3.2 * i), (-3.5, -1.6 + 3.2 * i)], .02, .06, "#a5706a") for i in range(4)]
    b += cypress(2.8, -1.2, 2.9, 4.9, ("#4a7038", "#557c40", "#406230")) + tree(-.4, 1.4, 3.4, 1.8, 5.2, ("#5f7a40", "#6d8a4a", "#527038")) + net((.6, -2.9), (8.6, -2.9), jade, high=1.3, gap=2.4) + net((-.6, -2.9), (-.2, -1.2), jade, high=1.5, gap=2.0)
    sep("440236562", "Bordowa szopa z desek, ul. Grzybowa", "a low shed of maroon boards, level above and upright below, under a bare sheet roof, beside a paved drive with a pattern of red lozenges; a great thuja stands before its front, whose openings are guessed.",
        [23.0056731, 53.8377463], 7.8, 7.2, colors(ox, zinc, plank, plank), .05, b, cap=[2, 5, 2, 5], low=[(-1, 9, -1, 8.5, 0)], seen="the left side and a part of the front")


DATES.update({
    "1389277819": (2019, 2024, "new house whose yard was still sand in September 2024"),
    "1107489908": (2017, 2023, "low new house under a wide hipped roof with a flat-topped garage"),
    "1107489811": (2015, 2022, "new house in split stone and dark boards with three dormers"),
    "364436708": (1970, 1988, "office block of the power company, turquoise in 2012 and ochre since"),
    "364436707": (1970, 1988, "small block of flats of the same yard, insulated and painted green"),
    "364436698": (1970, 1988, "long store with loading ramps under a canopy"),
    "364436715": (1970, 1988, "four-storey works building with bands of glass bricks"),
    "198310971": (1950, 1965, "two-storey block of flats under a hipped roof"),
    "629977938": (2012, 2020, "kindergarten in white render and red boards"),
})


def pagorek(street):
    """Three new houses at the end of Pagórek."""
    sep = houses(street("ulica Pagórek", "2024-09"))
    # 6
    snow, coal, walnut, soffit, stone_ = "#e6e3da", "#3d4349", "#5a3426", "#a5683f", "#5a5d62"
    F, L, R, B = wall(10), ((0, 17.3), (0, 0)), side(10, 17.3), ((10, 17.3), (0, 17.3))
    b = [slab(0, 10, 0, 8.2, 0, 3.0, snow), slab(0, 10, 8.0, 17.3, 0, 4.4, snow)] + saddle(0, 10, 8.0, 12.65, 17.3, 4.45, 9.1, 4.45, 4.3, snow, coal, .8, (.95, .95)) + [q for x in (-.95, 10.02) for q in (sheet(x, x + .93, 7.2, 12.65, 3.55, 9.0, soffit, over=0, thick=.05), sheet(x, x + .93, 12.65, 18.1, 9.0, 3.55, soffit, over=0, thick=.05))]
    b += hips(0, 10, 0, 13.0, 3.05, 6.6, coal, over=.75) + [q for y in range(1, 6) for q in [sheet(-.75 + 1.05 * y, 10.75 - 1.05 * y, -.75 + 1.05 * y, -.7 + 1.05 * y, 2.52 + .71 * 1.05 * y + .15, 2.55 + .71 * 1.05 * y + .16, "#565d64", over=0, thick=.03)]]
    b += [on(F, 2.25, 7.35, .02, 2.4, "#efece4", out=.03)] + gate_panel(F, 2.5, 7.1, 2.25, walnut, "#482a1f", 5) + [on(F, a, z, y, y + .02, "#c9c5ba", out=.02) for y in (.95, 1.9) for a, z in ((.2, 2.2), (7.4, 9.8))]
    at = lambda d: 17.3 - d  # noqa: E731
    b += lit(L, [(at(16.7), 1.1, 1.2, 2.5, 1), (at(11.4), .6, 1.25, 2.5, 1), (at(8.8), .8, 1.25, 2.5, 1), (at(15.6), .95, 4.05, 5.7, 1), (at(11.3), 1.15, 4.05, 5.7, 1), (at(4.2), .75, 1.2, 2.4, 1), (at(1.7), .75, 1.2, 2.4, 1)], walnut, glass="#7a5038") + [on(L, at(3.8), at(2.1), 1.2, 2.4, "#a5683f", out=.045, pattern="timber")] + leaf(L, at(13.6), 1.9, .1, 2.6, "#7d4a30", walnut)
    b += lit(R, [(12.6, 1.6, 4.4, 6.2, 2), (10.0, 2.4, .1, 2.4, 2), (15.0, 1.6, .9, 2.4, 2)], walnut) + [slab(10, 14.4, 9.0, 13.2, 2.45, 2.6, walnut)] + [slab(t, t + .16, e, e + .16, 0, 2.45, walnut) for t in (12.0, 14.1) for e in (9.1, 12.9)] + [on(((14.4, 13.2), (14.4, 9.0)), 0, 4.2, .1, 1.8, soffit, out=.02, near=-.02, pattern="timber")] + [slab(10.1, 10.45, 7.0, 7.8, .3, 1.0, "#dadada")]
    b += stack(6.4, 12.0, 8.4, 9.9, "#4a5056", .8, .6, cap="#33383c") + [slab(t, t + .14, 12.4, 12.55, 8.8, 9.6, "#33383c") for t in (1.6, 2.1, 2.6, 3.1)] + pipes([(.05, -.12), (9.95, -.12)], 2.8, "#33383c")
    pier = lambda t, d, w, y: [slab(t, t + w, d - .3, d + .3, 0, y, stone_)] + joints(wall(w, d - .3, t), 0, w, [.22 * i for i in range(1, int(y / .22))], "#474a4f", .015, .02) + [slab(t - .05, t + w + .05, d - .35, d + .35, y, y + .08, "#85898e")]  # noqa: E731
    b += pier(-4.2, -7.0, .7, 1.75) + pier(-3.5, -7.0, 2.6, 1.5) + pier(-.9, -7.0, .7, 1.75) + pier(-.2, -7.0, 1.4, .8) + pier(1.2, -7.0, .7, 1.75) + pier(4.0, -7.0, .6, 1.75) + pier(9.0, -7.0, .7, 1.75) + pier(9.7, -7.0, 1.5, .8) + pier(11.2, -7.0, .7, 1.75)
    b += [on(((-4.2, 17.0), (-4.2, -6.8)), 0, 23.8, .15, 1.35, "#4a5056", out=.02, near=-.02)] + [on(((-4.2, 17.0), (-4.2, -6.8)), 2.4 * i, 2.4 * i + .06, 0, 1.45, "#26292c", out=.05, near=-.05) for i in range(10)] + [slab(0, 11.5, -6.6, 0, 0, .03, "#c9b08e"), slab(12.0, 14.8, -4.8, -2.2, 0, 1.0, "#c9a878", shape="cone")]
    sep("1389277819", "Biały dom z brązowym garażem, ul. Pagórek 6", "a new white house under steep dark tiles with broad boarded eaves, before it a lower wing with a hipped roof and a brown garage door; closed brown shutters in every window; piers of split dark block stand along the lane still without gates, the yard was bare sand.",
        [22.9970396, 53.8316943], 10.0, 17.3, colors(snow, coal, walnut, "#b5b2a8", chimney="#4a5056"), .05, b, cap=[2, 8, 9, 16], seen="the front and the left side")
    # 12
    chalk, slate, graph = "#dfe0de", "#5d6166", "#3a3e42"
    G, F, L, S, R = wall(7.1, 0, 5.9), wall(5.9, 3.8), ((0, 17.2), (0, 3.8)), ((5.9, 3.8), (5.9, 0)), ((13.0, 0), (13.0, 9.7))
    b = [slab(0, 12.2, 3.8, 17.2, 0, 3.3, chalk), slab(2.8, 12.2, 17.1, 21.2, 0, 3.3, chalk), slab(5.9, 13.0, 0, 9.7, 0, 2.35, chalk), slab(5.85, 13.1, -.08, 9.7, 2.3, 3.2, slate, pattern="timber_upright"), slab(12.3, 13.05, -.05, .4, 0, 2.35, slate, pattern="timber_upright"), slab(5.8, 13.15, -.13, 9.75, 3.2, 3.28, graph)]
    b += hips(0, 12.2, 3.8, 21.2, 3.45, 7.5, slate, over=.9) + gate_panel(G, 1.95, 5.5, 2.2, "#4a4d51", "#3f4246", 4) + lit(F, [(2.0, 2.3, .95, 2.35, 2)], graph) + [slab(.8, 3.2, 3.55, 3.8, .75, 1.1, "#b03a4a", shape="bush")] + leaf(S, 1.4, 1.05, .1, 2.3, "#2f3a5a", graph) + lit(L, [(17.2 - 7.0, 1.0, .9, 2.35, 1), (17.2 - 12.0, 1.6, .2, 2.35, 2), (17.2 - 15.4, 1.0, .9, 2.35, 1)], graph) + lit(R, [(3.0, .8, 1.3, 2.1, 1)], graph) + lit(((12.2, 9.7), (12.2, 21.2)), [(2.5, 1.4, .9, 2.35, 2), (7.5, 1.4, .9, 2.35, 2)], graph)
    b += [lying(1.3, 4.35, 4.3, 6.35, 9.6 + 1.1 * i, 10.6 + 1.1 * i, "#26303c", lift=.17) for i in range(5)] + stack(6.6, 12.0, 7.0, 8.2, "#4a4e52", .7, .6) + dish(6.6, 11.6, 8.6, .4, None, "#8f9496") + pipes([(.05, 3.7), (12.95, -.14)], 3.1, graph)
    grit, ink = "#b9b5b0", "#2f2c30"

    def wall_(p, z, y=1.45):
        """A rendered garden wall with a dark coping."""
        long = ((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5
        return [on((p, z), 0, long, 0, y, grit, out=.14, near=-.14), on((p, z), -.04, long + .04, y, y + .06, ink, out=.18, near=-.18)]

    def grille(p, z, y0=.45, y1=1.4):
        """Close upright bars of dark steel over a low wall."""
        long = ((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5
        return [on((p, z), .11 * i, .11 * i + .06, y0, y1, ink, out=.03, near=-.03) for i in range(int(long / .11))] + [on((p, z), 0, long, 0, .4, grit, out=.14, near=-.14), on((p, z), 0, long, .4, .46, ink, out=.17, near=-.17)]
    b += wall_((-3.4, -3.0), (-3.4, -6.6)) + wall_((-3.4, -6.7), (-1.2, -6.7)) + grille((-1.2, -6.7), (1.2, -6.7)) + wall_((1.2, -6.7), (1.8, -6.7)) + grille((1.8, -6.7), (4.0, -6.7)) + wall_((4.0, -6.7), (4.6, -6.7)) + grille((4.6, -6.7), (5.5, -6.7), .1) + wall_((5.5, -6.7), (6.1, -6.7)) + wall_((10.6, -6.7), (11.2, -6.7)) + grille((11.2, -6.7), (13.2, -6.7)) + wall_((13.2, -6.7), (13.9, -6.7)) + grille((13.9, -6.7), (14.8, -6.7), .1) + wall_((14.8, -6.7), (16.0, -6.7)) + wall_((16.0, -6.7), (16.0, -2.4))
    b += [slab(13.2, 16.1, -6.6, -6.45, 1.95, 2.05, ink), slab(15.9, 16.05, -6.6, -2.6, 1.95, 2.05, ink)] + [slab(t, t + .1, e, e + .1, 1.4, 1.98, ink) for t, e in ((13.4, -6.6), (15.9, -6.6), (15.9, -2.7))] + [slab(6.2, 10.5, -6.6, -.2, 0, .04, "#b5b2ac")] + tree(3.6, -2.4, 1.6, 1.0, 3.0, ("#6a3a3c", "#7a484a", "#5a3032")) + clump(14.6, -4.0, 1.9, 2.4, "#b08a3c", "#a5944a") + thujas((16.6, -1.6), (17.0, 14.0), 13, 1.0, 1.7) + thujas((-3.6, -2.4), (-3.6, 14.0), 14, .9, 1.1)
    sep("1107489908", "Niski dom z płaskim garażem, ul. Pagórek 12", "a low new house of white render under a wide hipped roof of dark grey tiles, a flat-topped garage framed in grey ribbed boards pushed out before it, a dark blue door in the recess, solar panels; a garden wall of grey render with grilles of close dark bars and a steel pergola over the gate.",
        [22.9972355, 53.8314906], 13.1, 21.2, colors(chalk, slate, graph, "#a9a7a2", chimney="#4a4e52"), .05, b, cap=[2, 10, 5, 16], low=[(-1, 5.88, -1, 3.78, 0), (12.92, 14.5, -1, 22.5, 0), (-1, 2.78, 17.22, 22.5, 0)], seen="the front and both sides")
    # 9
    flint, stones, plum, tile, rail_, umber = "#8f8b80", ("#9a958a", "#7f7b72", "#a8a295", "#6f6b63"), "#6a3a32", "#3a3f46", "#8f9599", "#3f2c28"
    F, G, L, R, H = wall(6.1, 1.1), wall(6.0, 1.1, 12.3), ((0, 13.0), (0, 1.1)), ((18.3, 1.1), (18.3, 15.5)), wall(6.2, 0, 6.1)
    b = [slab(0, 18.3, 1.1, 13.0, 0, 4.4, flint), slab(11.4, 18.3, 12.9, 15.5, 0, 4.4, flint), slab(6.1, 8.1, 0, 1.2, 0, 4.4, plum, pattern="timber"), slab(10.3, 12.3, 0, 1.2, 0, 4.4, plum, pattern="timber"), slab(8.1, 10.3, 0, 1.2, 2.95, 4.4, plum, pattern="timber")]
    b += hips(0, 18.3, 1.1, 13.0, 4.6, 9.7, tile, over=.75) + [sheet(5.5, 12.9, -.75, 1.4, 4.15, 5.75, tile, over=0)] + [on(q, 0, n, 2.85, 4.45, plum, out=.03, pattern="timber") for q, n in ((F, 6.1), (G, 6.0), (L, 11.9), (R, 14.4))] + [q for q_, n in ((F, 6.1), (G, 6.0), (L, 11.9)) for q in rubble(q_, .02, n - .02, 0, 2.85, flint, stones, .3, .02)] + [slab(-.75, 19.05, .28, .36, 3.95, 4.2, rail_)]
    b += [q for a, z, e, y, h, dp in ((2.55, 5.05, 1.35, 6.95, 8.05, 4.0), (7.95, 10.15, .55, 6.5, 7.6, 4.6), (12.95, 15.4, 1.35, 6.95, 8.05, 4.0)) for q in grained(gablet(a, z, e, e + dp, 4.6, y, h, plum, tile, over=.5, out=.5), plum, "timber") + [pitch(a - .5, y - .5 * (h - y) / ((z - a) / 2) - .1, (a + z) / 2, h - .1, e - .56, e - .48, "#a9aeb2", .2), pitch((a + z) / 2, h - .1, z + .5, y - .5 * (h - y) / ((z - a) / 2) - .1, e - .56, e - .48, "#a9aeb2", .2)]]
    b += lit(wall(2.5, 1.35, 2.55), [(1.25, 1.45, 5.35, 6.45, 2)], umber) + lit(wall(2.45, 1.35, 12.95), [(1.22, 1.6, 5.35, 6.5, 2)], umber) + lit(wall(2.2, .55, 7.95), [(1.1, .85, 4.55, 6.3, 1)], umber) + joints(wall(2.2, .5, 7.95), .6, 1.6, [4.4 + .16 * i for i in range(4)], rail_, .1, .04)
    b += [on(wall(2.2, 1.1, 8.1), 0, 2.2, 0, 2.95, "#4a2a26", out=.04)] + leaf(wall(2.2, 1.1, 8.1), 1.35, 1.1, .1, 2.25, "#5a2f24", umber, ()) + lit(F, [(4.2, 1.55, 1.05, 2.65, 2)], umber, case="#c9c2b0", wide=.08) + lit(G, [(1.85, 1.65, 1.05, 2.65, 2)], umber, case="#c9c2b0", wide=.08) + [slab(t - .6, t + .6, .75, 1.05, .9, 1.25, "#b8404a", shape="bush") for t in (4.2, 14.15)]
    b += gate_panel(L, 4.6, 7.9, 2.3, "#5a3028", "#472520", 5) + grained(flank(L, 4.4, 7.6, 3.6, 4.5, 6.4, 7.6, plum, tile, over=.5, out=.4), plum, "timber") + lit(L, [(6.0, 1.3, 4.9, 6.1, 2), (10.6, .9, 1.2, 2.3, 1)], umber) + lit(R, [(3.0, 2.4, .2, 2.6, 2), (8.0, 1.6, .9, 2.4, 2), (12.0, 1.6, .9, 2.4, 2)], umber) + stack(11.9, 7.0, 8.8, 10.6, "#4a4e54", .8, .7) + dish(11.5, 6.6, 10.6, .4, None, "#d9dcdc") + skylight(10.4, 4.4, (1.1, 4.6), (7.05, 9.7), "#8a979f")
    block, coping = "#c4c1ba", "#7a7874"

    def bays(p, z, n):
        """Grey level slats between piers of pale split block with dark copings, on a low wall of the same."""
        ux, ud = (z[0] - p[0]) / n, (z[1] - p[1]) / n
        long, q = (ux * ux + ud * ud) ** .5, []
        for i in range(n):
            line = ((p[0] + ux * i, p[1] + ud * i), (p[0] + ux * (i + 1), p[1] + ud * (i + 1)))
            q += [on(line, 0, long, 0, .5, block, out=.16, near=-.16), on(line, 0, long, .5, .56, coping, out=.2, near=-.2), on(line, 0, .6, 0, 1.55, block, out=.24, near=-.24), on(line, -.05, .65, 1.55, 1.65, coping, out=.3, near=-.3)] + blockwork(line, 0, .6, 0, 1.55, "#a5a29a", .26, .3, .255) + [on(line, .6, long, .62 + .14 * j, .73 + .14 * j, rail_, out=.03, near=-.03) for j in range(7)]
        return q
    b += bays((2.2, -9.2), (24.0, -10.6), 7) + [on(((-4.2, -8.6), (1.6, -9.1)), 0, 5.8, .1 + .15 * j, .22 + .15 * j, rail_, out=.03, near=-.03) for j in range(10)] + [slab(-5.2, -4.3, -9.0, -8.2, 0, 1.6, block)] + [slab(-6.0, 1.5, -8.4, 8.0, 0, .04, "#b5b2ad"), slab(8.0, 10.6, -9.0, 0, 0, .05, "#a9a59f")]
    b += [slab(t, t + .1, e, e + .1, 0, 1.9, "#a5713f") for t in (15.4, 17.6) for e in (-1.2, -.1)] + [sheet(15.2, 17.9, -1.4, .1, 1.95, 2.1, "#d9cfb5", over=0, thick=.05), slab(15.6, 17.5, -.8, -.3, .45, .6, "#d5c5a5"), slab(20.6, 24.2, -.6, 3.0, 2.3, 2.5, plum, pattern="timber")] + [slab(t, t + .15, e, e + .15, 0, 2.3, plum) for t in (20.7, 23.9) for e in (-.5, 2.8)] + tree(24.4, -3.8, 3.4, 1.4, 4.0, ("#4f7a34", "#5d8a3e", "#446c2c")) + clump(2.6, -1.0, 2.4, .9, "#6d8a40", "#7a9a4a")
    sep("1107489811", "Dom z kamienia i ciemnych desek, ul. Pagórek 9", "a broad new house: split grey stone below, dark red-brown level boards above, and in the middle of the front a boarded bay with the door in a deep niche; three gabled dormers with pale grey edges stand on the dark tiled roof, the middle one with a tall window behind bars; grey slats between piers of pale split block.",
        [22.9976748, 53.8315356], 18.3, 15.5, colors(flint, tile, umber, "#8a867c", chimney="#4a4e54"), .05, b, cap=[3, 15, 4, 11], low=[(-1, 6.08, -1, 1.08, 0), (12.32, 19.5, -1, 1.08, 0), (8.12, 10.28, -1, 1.08, 0), (-1, 11.38, 13.02, 17, 0)], seen="the front and the left side")


def glass_bricks(line, s0, s1, y0, y1, dark="#5f7468", pale_="#7d9186"):
    """A band of glass bricks: a dark green field under a net of paler joints."""
    n, m = round((s1 - s0) / .4), max(2, round((y1 - y0) / .4))
    return [on(line, s0 - .06, s1 + .06, y0 - .06, y1 + .06, "#8a867a", out=.03), on(line, s0, s1, y0, y1, dark, out=.045)] + [on(line, s0 + (s1 - s0) * i / n - .02, s0 + (s1 - s0) * i / n + .02, y0, y1, pale_, out=.062) for i in range(1, n)] + joints(line, s0, s1, [y0 + (y1 - y0) * j / m for j in range(1, m)], pale_, .062)


def elektryczna(street):
    """The works yards along Elektryczna."""
    sep = houses(street("ulica Elektryczna", "2024-09"))
    # 2, the offices
    ochre, slate, reveal = "#c08c52", "#8a8580", "#a8763f"
    n, d = 18.0, 11.3
    F, L, R, B = wall(n), left(d), side(n, d), ((n, d), (0, d))
    at = [2.0 + 1.19 * i for i in range(13)]
    b = [slab(0, n, 0, d, 0, 11.5, ochre), slab(-.12, n + .12, -.12, d + .12, 11.5, 11.68, "#4f4a44")] + foot((F, L, R, B), .95, slate, .03) + [on(F, s - .42, s + .42, y - .08, y + 1.55, reveal, out=.03) for y in (2.15, 5.2, 8.25) for s in at] + lit(F, [(s, .66, y, y + 1.47, 1) for y in (2.15, 5.2, 8.25) for s in at], WHITE, out=.045, sill="#e2e0da", glass="#56646f") + lit(F, [(s, .6, .05, .72, 1) for s in at[:10]], "#5a5650", glass="#33383a")
    b += [slab(13.9, 16.7, -1.5, 0, 1.95, 2.1, "#4a4a4c"), slab(16.45, 16.7, -1.5, 0, 0, 1.95, ochre), slab(13.95, 14.1, -1.45, -1.3, 0, 1.95, "#4a4a4c"), slab(13.6, 16.9, -1.9, 0, 0, .28, "#b5b2ac"), slab(13.3, 17.2, -2.3, -1.9, 0, .14, "#b5b2ac")] + leaf(F, 15.3, 1.9, .3, 1.92, WHITE, WHITE, ((.06, .46, .05, .95), (.54, .94, .05, .95)))
    b += lit(L, [(6.4, .8, y, y + 1.6, 1) for y in (2.1, 5.2, 8.2)], WHITE) + lit(R, [(4.8, .8, y, y + 1.6, 1) for y in (2.1, 5.2, 8.2)], WHITE) + lit(B, [(s, .66, y, y + 1.47, 1) for y in (2.15, 5.2, 8.25) for s in at], WHITE) + [slab(-2.0, 0, 6.2, 9.4, 1.9, 2.0, "#b5bcc0")] + [q for t in at[:10] for q in clump(t, -.9, .6, .7, "#a5764a", "#8a7a4a")]
    b += cypress(20.6, -3.4, 4.0, 11.0, ("#5a6a34", "#687a3e", "#4d5c2c")) + [slab(8.0, 13.0, -7.5, -2.4, 0, .03, "#a9a49c")] + lane((-9.0, -6.6), (-3.0, -6.4), "iron", "#2f3238", None, ("#9a5442", .55), 1.75, 2.8) + gate((-2.8, -5.8), (-.3, -.6), 1.6, "#3a4a72", n=24) + gate((18.6, -1.4), (24.0, -3.2), 1.7, "#2f3238", n=30)
    sep("364436708", "Biurowiec w kolorze ochry, ul. Elektryczna 2", "a plain office block of three storeys in ochre render on a grey base, thirteen narrow windows close together in every row, a low glazed porch at the right end and a great thuja beside it; iron pales on a red brick wall. In July 2012 it was turquoise.",
        [23.0109889, 53.8531268], n, d, colors(ochre, "#6a665f", WHITE, slate), 11.4, b, seen="the front, and the left end in July 2012,")
    # the green flats
    mint, lemon, tar = "#8fc2a0", "#d5c98a", "#4a4e52"
    n, d = 12.1, 10.8
    F, L, R, B = wall(n), left(d), side(n, d), ((n, d), (0, d))
    b = [slab(0, n, 0, d, 0, 7.9, mint), slab(-.1, n + .1, -.3, d + .1, 7.9, 8.1, tar)] + [slab(t, t + .5, -.4, .1, 0, y, lemon) for t, y in ((4.32, 8.25), (7.33, 8.25))] + [slab(-.55, 0, -.4, 2.6, 0, 8.7, lemon)]
    sizes = [(s, 1.42, y, y + 1.32, 2) for y in (2.52, 5.68) for s in (1.18, 3.42, 8.78, 11.05)]
    b += [on(F, s - .8, s + .8, y - .06, y + 1.45, lemon, out=.03) for s, _, y, _, _ in sizes] + lit(F, sizes + [(6.08, 1.55, 5.88, 6.42, 2), (6.08, 1.55, 4.08, 4.65, 2), (11.4, .8, .35, .8, 1)], WHITE, out=.05, sill="#5a5e60") + leaf(F, 5.9, 1.65, .3, 2.35, WHITE, lemon, ((.08, .3, .1, .95), (.36, .64, .1, .95), (.7, .92, .1, .95))) + [sheet(4.0, 7.95, -1.5, .02, 2.55, 3.15, "#6fae8c", over=0, thick=.08), slab(4.8, 7.4, -1.6, 0, 0, .28, "#b5b2ac")]
    b += [q for q_ in (L, R) for q in lit(q_, [(s, 1.4, y, y + 1.32, 2) for y in (2.52, 5.68) for s in (3.0, 7.8)], WHITE)] + lit(B, [(s, 1.4, y, y + 1.32, 2) for y in (2.52, 5.68) for s in (1.6, 4.4, 7.6, 10.4)], WHITE) + stack(8.6, 5.4, 8.0, 9.0, "#a9a59a", 1.2, .7) + stack(3.2, 5.4, 8.0, 8.9, "#a9a59a", 1.2, .7) + pipes([(.1, -.12), (12.0, -.12)], 7.9, "#5a5e60")
    b += [q for t in (-.2, 2.4, 5.2, 8.0, 11.6) for q in clump(t, -2.8, 1.8, 2.2, "#3f6a38", "#3a6234")] + net((-6.0, -8.2), (15.0, -8.6), "#3a7a5a", high=1.3, gap=3.0, base=("#b5b2aa", .15)) + [slab(-6.6, -2.8, 3.0, 7.0, 0, 2.0, "#5a3a30", pattern="timber"), tent([(-7.2, 2.4), (-2.2, 2.4), (-2.2, 7.6), (-7.2, 7.6)], [(-4.8, 5.0), (-4.6, 5.0)], 2.0, 3.4, "#4a4644")] + tree(16.4, -3.0, 4.6, 1.2, 9.5, ("#6a7a40", "#7a8a4a", "#5c6c36"), "#6a4a3a") + tree(19.8, -2.0, 4.6, 1.2, 10.0, ("#6a7a40", "#7a8a4a", "#5c6c36"), "#6a4a3a")
    sep("364436707", "Zielony blok z żółtymi pilastrami, ul. Elektryczna", "a small block of flats of two storeys in fresh green with two upright yellow strips on either side of the stair, whose narrow windows sit between the floors, and a green tin canopy over the door; round thujas in a row behind a green panel fence.",
        [23.0111800, 53.8535231], n, d, colors(mint, tar, WHITE, "#7fb090", chimney="#a9a59a"), 7.8, b, seen="the front")
    # the store with ramps
    chalk, blue, rust = "#e0e0dd", "#2f4a9a", "#6a5a50"
    n, d = 77.8, 19.1
    F, L, R = wall(n), left(d), side(n, d)
    b = [slab(0, 17.0, 0, d, 0, 4.9, chalk), slab(60.8, n, 0, d, 0, 4.9, chalk), slab(17.0, 60.8, 0, d, 0, 4.7, chalk), across(0, n, [(0, 4.6), (d, 4.6), (d, 5.0), (d / 2, 5.45), (0, 5.0)], chalk), sheet(0, n, 0, d / 2, 5.05, 5.5, "#7a7672", over=.25, thick=.12), sheet(0, n, d / 2, d, 5.5, 5.05, "#7a7672", over=.25, thick=.12)] + foot((F, L, R), .85, "#a9a49c", .03)
    b += [slab(17.0, 60.8, -2.6, 0, .75, 1.0, "#9a958c")] + [slab(t, t + .3, -2.5, -2.2, 0, .75, "#8a857c") for t in [17.4 + 4.3 * i for i in range(11)]] + [sheet(16.6, 61.2, -4.0, .1, 4.35, 4.75, "#8f8a84", over=0, thick=.14)] + [sheet(t, t + .12, -4.0, .1, 4.2, 4.6, rust, over=0, thick=.14) for t in [17.2 + 4.36 * i for i in range(11)]] + [slab(t, t + .16, -2.5, -2.34, 1.0, 4.4, blue) for t in [17.3 + 4.36 * i for i in range(11)]]
    b += [q for s in (56.7, 44.3, 34.0, 24.0) for q in [on(F, s - 1.35, s + 1.35, 1.0, 3.75, blue, out=.05), on(F, s - .02, s + .02, 1.0, 3.75, "#22376f", out=.065)] + [on(F, s + v - .35, s + v + .35, 2.0, 2.5, "#d5dade", out=.07) for v in (-.65, .65)]] + lit(F, [(s, 1.1, 2.5, 3.7, 1) for s in (50.2, 52.5, 39.4, 29.0)], "#6a665f") + pipes([(17.0, -.12), (60.8, -.12), (77.6, -.12)], 4.8, blue, .2)
    b += logs(57.6, 60.4, -1.8, 1.9, 6, ends=("#b58a5a", "#a57a4c", "#c49a68"), deep=1.2, y0=1.0) + [on(F, 17.0, 17.3, .0, 4.7, "#c9c9c5", out=.02)] + [slab(n, n + 3.6, 1.0, 17.0, 4.5, 4.66, rust)] + [slab(n + 3.3, n + 3.5, e, e + .2, 0, 4.5, blue) for e in (1.4, 6.5, 11.6, 16.6)] + lit(R, [(5.0, 2.4, .9, 3.4, 2), (12.0, 2.4, .9, 3.4, 2)], "#6a665f")
    b += [slab(3.0, 9.4, -4.6, -2.2, 0, 2.5, "#a5a09a"), on(wall(6.4, -4.6, 3.0), .3, 6.1, .2, 2.3, "#b5a294", out=.03)] + [on(wall(6.4, -4.6, 3.0), s, s + .3, y, y + .5, "#8a5a48", out=.045) for s, y in ((1.0, .6), (2.6, 1.4), (4.2, .5), (5.4, 1.5))]
    b += net((-3.0, -12.4), (56.0, -13.4), "#2f6a48", high=1.9, gap=3.0, base=("#8f877c", .9), step=.5) + net((56.0, -13.4), (66.0, -13.6), "#2f6a48", high=1.4, gap=3.0, step=.45) + gate((66.4, -13.6), (74.0, -13.8), 1.4, "#2f5a44", n=32) + gate((74.0, -13.8), (81.6, -14.0), 1.4, "#2f5a44", n=32) + clump(63.0, -12.6, 2.6, 2.4, "#7a9a4a", "#8aaa58") + clump(76.8, -1.0, 2.2, 1.6, "#6d8a48", "#7a9a54") + clump(1.0, -1.4, 2.4, 2.6, "#7a9a4a", "#8aaa58") + clump(-1.6, -1.6, 2.0, 2.0, "#6d8a48", "#7a9a54")
    sep("364436698", "Magazyn z rampą i niebieskimi drzwiami, ul. Elektryczna", "a white store nearly eighty metres long: blank walls at both ends, in the middle a loading ramp under a canopy on blue posts with four pairs of royal blue doors; old containers and pallets before it, green mesh on a high concrete wall along the street. The sign is left out.",
        [23.0113502, 53.8540262], n, d, colors(chalk, "#7a7672", "#6a665f", "#a9a49c"), 4.6, b, seen="the whole front from both ends")
    # the works building behind it
    grey, edge = "#aaa294", "#6d675c"
    n, d = 25.2, 23.4
    F, R, L = wall(n), side(n, d), ((0, d), (0, 0))
    b = [slab(0, n, 0, d, 0, 18.4, grey), slab(-.1, n + .1, -.1, .25, 18.4, 18.65, edge), slab(-.1, .25, -.1, d + .1, 18.4, 18.65, edge), slab(n - .25, n + .1, -.1, d + .1, 18.4, 18.65, edge), slab(-.1, n + .1, d - .25, d + .1, 18.4, 18.65, edge), slab(6.4, 11.0, d, 28.0, 0, 19.6, grey), slab(9.6, 18.0, 9.8, 16.8, 18.4, 22.9, grey), slab(9.5, 18.1, 9.7, 16.9, 22.9, 23.1, edge)]
    rows = (1.6, 5.0, 8.4, 12.7)
    for q, long, fields in ((F, n, ((.5, 5.8), (6.6, 12.1), (12.9, 18.4), (19.3, 24.8))), (R, d, ((.5, 6.0), (6.6, 12.2), (18.6, 22.9))), (L, d, ((.6, 5.4), (6.2, 11.6), (12.4, 17.4), (18.0, 22.8)))):
        for y in rows:
            for a, z in fields:
                b += glass_bricks(q, a, z, y, y + (2.5 if y < 12 else 3.1))
    b += [on(q, s - .5, s + .5, y, y + 2.2, "#c9d5e2", out=.07) for q, s, y in ((F, 1.0, 8.5), (F, 13.5, 12.9), (R, 1.1, 8.5), (R, 1.0, 13.2))] + lit(R, [(14.0, .8, 13.2, 14.6, 1), (16.4, .8, 13.2, 14.6, 1), (14.0, .8, 8.8, 10.2, 1), (16.4, .8, 8.8, 10.2, 1)], "#6a665f")
    b += [slab(6.0 + a, 6.12 + a, 6.0 + e, 6.12 + e, 18.4, 33.0, "#5a7a9a") for a in (0, 1.0) for e in (0, 1.0)] + [slab(6.0, 7.1, 6.0, 7.1, y, y + .08, "#5a7a9a") for y in range(20, 34, 2)] + [slab(19.6, 19.75, 8.0, 8.15, 18.4, 30.0, "#a9b0b5")] + [slab(5.7 + 1.2 * i, 6.0 + 1.2 * i, 5.8, 6.0, 30.6, 32.4, "#d5d9dc") for i in range(2)]
    sep("364436715", "Warsztat z taflami luksferów, ul. Elektryczna", "a high grey works building behind the store, four storeys with long bands of green glass bricks one above another, a few of them replaced by white windows, and two aerial masts on its flat roof. Only the two upper storeys show over the store; the lower ones are drawn after them.",
        [23.0109174, 53.8538714], n, 28.0, colors(grey, "#6d675c", "#6a665f", "#9a9284"), 18.3, b, cap=[.5, 24.7, .5, 22.8], low=[(-1, 6.38, 23.42, 30, 0), (11.02, 27, 23.42, 30, 0)], seen="the upper storeys over the store")


def wyszynskiego(street):
    """A block of flats among the oaks and the kindergarten at Wybickiego."""
    sep = houses(street("aleja Kardynała Stefana Wyszyńskiego", "2024-09"))
    putty, snow, roof_, rust = "#b0a89e", "#dddad2", "#7a4f45", "#6a3a34"
    n, d = 16.8, 11.2
    F, R, L, B = wall(n), side(n, d), left(d), ((n, d), (0, d))
    b = hips(0, n, 0, d, 8.15, 12.0, roof_, over=.55) + [slab(-.42, n + .42, -.42, d + .42, 7.62, 7.8, "#dcd8ce"), slab(-.25, n + .25, -.25, d + .25, 7.42, 7.62, "#cfcabf")] + [on(R, 0, d, 0, 7.7, snow, out=.02), on(L, 0, d, 0, 7.7, snow, out=.02)] + foot((F, R, L, B), .55, "#a39b90", .02)
    cols = (3.4, 6.08, 8.74, 11.34, 14.01)
    b += lit(F, [(s, 1.45, y, y + 1.48, 2) for y in (2.12, 5.22) for s in cols], WHITE, sill="#8f877c") + lit(R, [(s, 1.2, y, y + 1.48, 2) for y in (2.12, 5.22) for s in (4.4, 8.2)], WHITE) + lit(L, [(s, 1.2, y, y + 1.48, 2) for y in (2.12, 5.22) for s in (3.0, 6.8)], WHITE) + lit(B, [(s, 1.45, y, y + 1.48, 2) for y in (2.12, 5.22) for s in (2.4, 5.4, 11.4, 14.4)] + [(8.4, 1.2, 3.9, 5.2, 2)], WHITE) + leaf(B, 8.4, 1.3, .2, 2.4, "#6a4a3e", WHITE)
    b += [on(F, 15.8, 16.3, 2.75, 3.0, "#2f3f7a", out=.04)] + [q for e, y in ((3.0, 6.4), (3.7, 6.0), (3.1, 5.6)) for q in dish(e, .35, y, .32, R, "#6a6e72")] + pipes([(.12, -.1), (n - .12, -.1)], 7.7, rust, .14) + stack(6.0, 6.6, 10.6, 12.6, "#a5705a", 1.0, .6, pattern="brick") + stack(11.4, 6.6, 10.6, 12.6, "#a5705a", 1.0, .6, pattern="brick")
    b += [q for t in (3.6, 6.2, 12.3, 15.0) for q in cypress(t, -1.4, .85, 1.9, ("#4a7038", "#557c40", "#406230"))] + tree(9.6, -1.6, 1.9, .9, 1.9, ("#7a8a48", "#8a9a54", "#6c7c40")) + [slab(t, t + 1.6, -2.4, -1.8, 0, .25, "#b5b0a6") for t in (7.4, 10.0)]
    sep("198310971", "Dom z czterospadowym dachem wśród dębów, al. Kardynała Wyszyńskiego 6", "a two-storey block of flats of the years after the war: grey-brown render with evenly spaced white windows, bright gables with satellite dishes, a moulded cornice under a hipped brown roof; clipped thujas along the wall and a great oak before it. The windows of the left end and the back are guessed.",
        [23.0055374, 53.8594309], n, d, colors(putty, roof_, WHITE, "#a39b90", chimney="#a5705a"), 7.65, b, seen="the front and the right side")
    sep = houses(street("ulica Józefa Wybickiego", "2024-09"))
    white, cedar, graph, dusk = "#d9dadb", "#9a4f34", "#3a4046", "#6d7178"
    x0, x1, m = 6.2, 19.1, 12.75
    F, R, W, L = wall(x1 - x0, 0, x0), side(x1, 20.0), wall(6.2, 3.0), ((0, 20.0), (0, 3.0))
    k = (11.3 - 7.75) / (m - x0)
    b = [slab(x0, x1, 0, 20.0, 0, 7.6, white)] + [body([(x0, 7.5), (x1, 7.5), (x1, 7.75), (m, 11.3), (x0, 7.75)], 0, 20.0, white), pitch(x0 - .85, 7.75 - .85 * k, m, 11.32, -1.3, 20.5, graph, .2), pitch(m, 11.32, x1 + .85, 7.75 - .85 * k, -1.3, 20.5, graph, .2), pitch(x0 - .8, 7.66 - .8 * k, m, 11.22, -1.26, -.02, cedar, .06), pitch(m, 11.22, x1 + .8, 7.66 - .8 * k, -1.26, -.02, cedar, .06)]
    b += [on(q, 0, n_, .4, 4.45, cedar, out=.04, pattern="timber") for q, n_ in ((F, 12.9), (R, 20.0))] + [on(F, 0, 12.9, 4.42, 4.55, graph, out=.07)] + [on(F, a, z, 4.6, 7.05, dusk, out=.03) for a, z in ((3.2, 4.4), (6.95, 8.25))]
    b += [q for s in (1.85, 5.7, 9.55) for q in lit(F, [(s, 2.5, 4.68, 7.05, 2)], graph) + joints(F, s - 1.25, s + 1.25, [6.45], graph, .1, .08)] + lit(F, [(1.05, 1.15, 1.9, 3.55, 1), (3.75, 1.15, 1.9, 3.55, 1), (4.78, 1.35, 7.8, 10.0, 2), (6.5, 1.35, 7.8, 10.0, 2)], graph) + [q for s in (4.78, 6.5) for q in joints(F, s - .8, s + .8, [7.85 + .2 * i for i in range(5)], graph, .14, .05)] + leaf(F, 8.6, 1.05, .3, 3.0, graph, None, ((.2, .8, .3, .95),)) + [slab(13.7, 16.2, -1.0, 0, 3.8, 4.1, "#c9ccd0")]
    b += lit(R, [(s, 2.5, 4.68, 7.05, 2) for s in (3.0, 8.0, 13.0, 17.6)] + [(s, 1.6, 1.4, 3.4, 2) for s in (3.0, 8.0, 13.0)], graph) + [slab(15.6, 18.9, 6.8, 15.4, 8.0, 10.6, white), slab(15.5, 19.0, 6.7, 15.5, 10.6, 10.75, graph)] + [slab(0, 6.3, 3.0, 20.0, 0, 4.2, white), slab(-.1, 6.3, 2.9, 20.1, 4.2, 4.35, graph)] + lit(W, [(1.8, 1.6, 1.2, 3.0, 2), (4.4, 1.6, 1.2, 3.0, 2)], graph) + lit(L, [(s, 1.6, 1.2, 3.0, 2) for s in (3.0, 8.0, 13.0)], graph) + lit(((19.1, 20.0), (0, 20.0)), [(s, 1.8, y, y + 1.9, 2) for y in (1.4, 4.8) for s in (2.0, 5.4, 9.0)], graph)
    b += tree(15.6, -5.0, 3.6, 2.4, 12.5, ("#8a9a5c", "#97a868", "#7a8a4e"), "#dcd9d0") + [q for t, w, h in ((4.6, 3.4, 3.4), (7.4, 3.0, 2.6), (12.0, 3.0, 2.7), (18.6, 3.2, 3.6), (21.6, 3.2, 3.0)) for q in clump(t, -7.4, w, h, "#6d8a44", "#8a8f50")]
    sep("629977938", "Przedszkole w bieli i czerwonych deskach, ul. Józefa Wybickiego 58", "a modern kindergarten under a broad dark gable: red-brown level boards on the ground floor, white render above with three wide windows between grey panels, and two tall windows with iron rails in the peak; a birch and tangled young trees hide its foot. The low wing on the left follows the GUGiK survey.",
        [22.9967583, 53.8356089], 19.1, 20.0, colors(white, graph, graph, "#8a8580"), .05, b, cap=[8, 17, 2, 18], low=[(-1, 6.18, -1, 2.98, 0)], seen="the gable towards the street")


DATES.update({
    "440049793": (2008, 2012, "new house whose garden was still bare earth in July 2012"),
    "440050163": (2004, 2010, "house under a wine-red hipped roof with a brick-piered porch"),
    "978800623": (2000, 2012, "house left in bare blocks, its windows boarded up in July 2012"),
    "246799392": (1996, 2008, "house with a balcony dormer over a long timber porch"),
    "405416276": (1965, 1985, "house of white blocks never rendered"),
    "405416268": (1950, 1975, "boarded hut painted teal"),
    "439594705": (1960, 1985, "low yard building with garages"),
    "997017815": (1975, 1995, "flat-roofed outbuilding of the hospital, painted dark green"),
    "439610065": (1950, 1970, "row of sheds built of blocks"),
    "439594696": (1955, 1985, "long store in the depth of the yards"),
    "439564690": (1990, 2005, "bakery under a wide brown roof"),
})


def kwarcowa(street):
    """Two houses at Kwarcowa and one at Tatarakowa, where the pictures are of July 2012."""
    sep = houses(street("ulica Kwarcowa", "2012-07"))
    # 5
    cream, amber, night, oak, grey, brick = "#ddcfa8", "#d6b372", "#343f49", "#8f5630", "#a9a8a2", "#c0924c"
    F, M, W, S, R = wall(4.4), wall(3.6, 4.4, 4.4), wall(5.6, 3, 8.0), ((4.4, 0), (4.4, 4.4)), ((13.6, 3.0), (13.6, 10.6))
    b = [slab(0, 4.4, 0, 5.0, 0, 2.7, cream), slab(0, 13.6, 4.4, 10.6, 0, 3.6, cream), slab(8.0, 13.6, 3.0, 4.5, 0, 3.1, cream), slab(.4, 7.2, 10.4, 13.0, 0, 3.0, cream), slab(4.38, 4.42, .02, 4.4, 0, 2.7, amber)] + saddle(0, 4.4, 0, 2.6, 5.2, 2.95, 4.75, 2.95, 2.65, amber, night, .75, (.8, .45))
    b += [across(0, 13.6, [(4.4, 3.5), (10.6, 3.5), (10.6, 3.95), (8.9, 5.7), (6.3, 5.7), (4.4, 3.8)], cream)] + halfhip(0, 13.6, 4.4, 10.8, 3.8, 7.1, 1.3, night, over=.85, ends=.55) + hips(8.0, 13.6, 3.0, 9.5, 3.25, 6.35, night, over=.7) + rear(.4, 7.2, 7.6, 13.0, 2.9, 3.3, 6.2, cream, night, over=.6, out=.5)
    b += gate_panel(F, .98, 2.97, 2.05, "#94582c", "#7a4522", 4) + [on(F, 3.45, 3.95, 1.25, 1.65, "#d5d8da", out=.12)] + [on(F, s, s + .12, 1.95, 2.35, "#8f8f8c", out=.12) for s in (.5, 3.6)] + lit(((4.42, 0), (4.42, 4.4)), [(1.75, 1.1, 1.25, 1.95, 1)], WHITE, out=.03) + lit(M, [(1.5, 1.25, 1.05, 2.4, 2)], oak) + lit(W, [(3.1, 1.75, 1.05, 2.4, 3)], oak) + [on(M, 2.5, 3.6, .1, 2.95, grey, out=.02)] + leaf(M, 3.05, .95, .3, 2.4, oak, "#6a3c20", ((.55, .85, .1, .92),)) + [slab(6.6, 8.0, 3.2, 4.4, 0, .3, "#a59f98")]
    b += lit(R, [(2.0, 1.2, 1.0, 2.4, 2), (5.4, 1.4, .2, 2.4, 2)], oak) + skylight(3.6, 5.0, (4.4, 3.8), (7.6, 7.1), "#c4ccd0") + skylight(7.0, 6.4, (4.4, 3.8), (7.6, 7.1), "#8f9aa0", .6) + [q for t in (10.3, 11.25) for q in skylight(t, 4.0, (3.0, 3.25), (5.8, 6.35), "#c4ccd0", .85)] + stack(8.1, 7.0, 6.4, 8.2, brick, .8, .7, pattern="brick") + pipes([(.05, -.12), (4.5, 4.2), (13.55, 2.9)], 2.7, night) + [slab(t, t + .12, 7.55, 7.67, 7.1, 7.6, night) for t in (4.0, 5.4)]
    b += [slab(-.6, 6.6, -6.6, 0, 0, .04, "#b5705a"), slab(4.5, 14.2, -.2, 2.9, 0, .035, "#b0755f"), slab(7.6, 11.4, -5.6, -2.4, 0, 1.3, "#4a4038", shape="cone"), slab(6.9, 9.4, -4.8, -2.6, 0, .9, "#40372f", shape="cone"), slab(9.8, 12.2, -5.2, -2.8, 0, .8, "#40372f", shape="cone"), slab(13.4, 15.4, -4.4, -3.2, 0, .9, "#a5a29c", shape="bush"), slab(-3.6, -1.4, -5.6, 5.0, 0, 1.9, "#4f7038", shape="bush")]
    b += [slab(t, t + .12, e, e + .12, 0, 2.6, "#a58a5c") for t in (14.6, 17.0) for e in (4.2, 7.4)] + [slab(13.9, 17.4, 3.8, 7.9, 2.6, 2.72, "#8f7a50")]
    sep("440049793", "Dom z garażem pod osobnym dachem, ul. Kwarcowa 5", "a cream house under dark graphite tiles: a garage with its own little gabled roof and a brown door stands forward on the left, a hipped wing with two roof windows on the right, the door in the recess between them; a chimney of yellow brick; a heap of black earth lay in the new garden.",
        [22.9493636, 53.8522168], 13.6, 13.0, colors(cream, night, oak, "#8a8782", chimney=brick), .05, b, cap=[2, 12, 6, 9], low=[(-1, 15, -1, 14, 0)], seen="the front and both ends")
    # 4
    pearl, wine, umber, tan, gold, cocoa = "#dcd7c9", "#6a2f38", "#4a2a26", "#a5835f", "#c09048", "#5a4540"
    F, M, D, L, R = wall(6), wall(6.8, 3.9, 8.1), wall(2.1, 2.6, 6.0), left(12), ((14.9, 3.9), (14.9, 12.0))
    b = [slab(0, 6.0, 0, 12, 0, 3.4, pearl), slab(5.9, 8.2, 2.6, 12, 0, 3.4, pearl), slab(8.1, 14.9, 3.9, 12, 0, 3.4, pearl), slab(5.9, 8.2, 0, .4, 2.6, 3.4, pearl), slab(7.9, 8.2, .1, 4.0, 2.6, 3.4, pearl), slab(6.0, 8.1, .3, 2.7, 2.6, 2.7, "#c9bfa8"), slab(5.8, 8.5, -.2, 2.6, 0, .2, tan)]
    b += hips(0, 14.9, 3.9, 12, 3.65, 7.3, wine, over=.85) + hips(0, 7.9, 0, 9.5, 3.65, 7.3, wine, over=.85) + [slab(-.86, 8.76, -.9, -.8, 2.75, 3.0, "#3f2528")]
    b += [on(D, 0, 2.1, .2, 2.6, tan, out=.02), on(((6.0, 2.6), (6.0, 0)), 0, 2.6, .2, 2.6, tan, out=.02)] + leaf(D, 1.45, .95, .2, 2.3, "#8a5a38", umber) + [slab(t - .17, t + .17, e - .17, e + .17, .1, 2.65, gold, pattern="brick") for t, e in ((7.6, .25), (8.05, 1.7))]
    b += lit(F, [(4.05, 1.5, 1.05, 2.5, 2)], umber) + pots(3.3, 4.8, -.15, .8, 4, "#b03a4a") + lit(M, [(1.25, 1.45, 1.15, 2.5, 2)], umber) + gate_panel(M, 3.6, 5.85, 2.4, cocoa, "#47352f", 5) + lit(L, [(12 - 3.0, .9, 1.0, 2.5, 1), (12 - 1.5, .9, 1.0, 2.5, 1), (4.0, 1.6, .2, 2.4, 2)], umber) + lit(R, [(2.0, 1.2, 1.0, 2.4, 1), (5.0, 1.2, 1.0, 2.4, 2)], umber)
    b += [slab(8.45, 10.4, 4.6, 7.4, 4.0, 5.55, pearl), tent([(8.0, 4.1), (10.85, 4.1), (10.85, 8.4), (8.0, 8.4)], [(9.42, 5.4), (9.42, 7.6)], 5.5, 6.5, wine)] + lit(wall(1.95, 4.6, 8.45), [(.95, 1.25, 4.5, 5.4, 2)], umber) + skylight(2.4, 1.2, (0, 3.65), (3.95, 7.3), "#cfd9de", .9) + stack(8.4, 8.2, 6.6, 8.2, gold, .7, .6, pattern="brick") + stack(12.0, 8.2, 6.4, 7.9, gold, .7, .6, pattern="brick") + dish(8.0, 7.9, 7.7, .4, None, "#3a3c3e") + pipes([(.05, -.12), (14.8, 3.8), (8.3, 2.4)], 3.0, "#3f2528")
    b += [pitch(14.8, 3.25, 19.2, 2.6, 3.4, 11.4, wine, .12)] + [slab(t, t + .16, e, e + .16, 0, 2.6, "#6a3a34") for t in (18.6,) for e in (3.8, 7.2, 10.8)] + logs(18.2, 19.4, 9.0, 1.8, 5) + [slab(7.6, 14.9, -9.0, 3.8, 0, .04, "#b0655a"), slab(14.9, 19.0, .0, 11.0, 0, .035, "#b0655a")] + [slab(4.2, 6.0, -6.6 + 1.0 * i, -6.2 + 1.0 * i, 0, .12 + .03 * i, "#c9a86a") for i in range(6)]
    b += [q for t, e in ((1.4, -4.2), (4.0, -3.4), (2.0, -7.6), (3.4, -8.8), (6.4, -8.6)) for q in [slab(t - .75, t + .75, e - .75, e + .75, .5, 1.7, "#7a8a48", shape="bush", top="#8a9a54"), slab(t - .05, t + .05, e - .05, e + .05, 0, .8, "#6a5a48")]] + [q for i in range(11) for q in cypress(-1.0 + 1.0 * i if i < 6 else 7.6 + 1.1 * (i - 6), -10.4, .8, 1.5 + .2 * (i % 3), ("#3f6234", "#4a703c", "#36562c"))] + spruce(-1.2, -2.4, 1.6, 2.6, "#7a9a9a")
    b += [on(((19.8, 11.0), (19.8, -10.4)), .2 * i, .2 * i + .15, .15, 1.5, "#6a4236", out=.02, near=-.02) for i in range(107)] + [on(((19.8, 11.0), (19.8, -10.4)), 0, 21.4, 0, .15, "#a9a59c", out=.08, near=-.08)]
    sep("440050163", "Dom pod wiśniowym dachem, ul. Kwarcowa 4", "a pale house under a hipped roof of wine-red sheet tiles: a deep corner porch on two piers of yellow brick, a brown garage door, a small hipped dormer above it and a carport under a lean-to on the right; a carefully kept front garden with weeping standards, steps and young thujas.",
        [22.9490327, 53.8522946], 14.9, 12.0, colors(pearl, wine, umber, tan, chimney=gold), .05, b, cap=[2, 13, 5, 10], low=[(-1, 16, -1, 13, 0)], seen="the front and the left side")
    # Tatarakowa
    sep = houses(street("ulica Tatarakowa", "2012-07"))
    raw, joint, tile, plank, rust, brick = "#b5b5b0", "#96968f", "#4f4644", "#77756c", "#5a3a30", "#8a4838"
    n, d, u = 14.7, 11.1, .5
    F, L, R, B = wall(n), left(d), side(n, d), ((n, d), (0, d))
    b = [slab(0, n, 0, d, 0, 5.2 + u, raw)] + hips(0, n, 0, d, 5.75 + u, 8.35 + u, tile, over=.95) + flank(L, d - 7.6, d - 3.6, 5.0, 5.1 + u, 6.6 + u, 8.2 + u, "#4a4644", tile, over=.7, out=.5) + flank(R, 5.6, 9.2, 4.0, 5.1 + u, 6.6 + u, 7.9 + u, "#4a4644", tile, over=.6, out=.4)
    b += [on(q, 0, m, 0, 1.38 + u, "#a5a29a", out=.03) for q, m in ((F, n), (L, d), (R, d), (B, n))] + [q for q_, m in ((F, n), (L, d), (R, d)) for q in blockwork(q_, .02, m - .02, 1.4 + u, 5.2 + u, joint, .27, .62) + blockwork(q_, .02, m - .02, 0, 1.36 + u, "#8a877e", .14, .3, .045)]
    b += [on(F, 4.1, 6.85, .02, 1.72, rust, out=.07), on(F, 5.46, 5.49, .02, 1.72, "#3f2a22", out=.085), on(F, 3.85, 4.1, 0, 1.75, "#b5b2aa", out=.06), on(F, 6.85, 7.1, 0, 1.75, "#b5b2aa", out=.06), on(F, 9.3, 9.5, 1.1 + u, 1.25 + u, "#33302e", out=.05), on(F, 8.6, 10.25, 2.65 + u, 4.4 + u, "#262524", out=.03), on(F, 12.7, 13.3, 2.6 + u, 4.5 + u, "#262524", out=.03)]
    boards_ = lambda s, w, y0, y1, m, q=F: [on(q, s - w / 2 + .07 * ((i * 3) % 4 - 1.5), s + w / 2 + .07 * ((i * 5) % 4 - 1.5), y0 + (y1 - y0) * i / m, y0 + (y1 - y0) * i / m + .17, plank, out=.05) for i in range(m)] + [on(q, s - .06, s + .05, y0 - .35, y1 + .35, "#4a4640", out=.075)]  # noqa: E731
    b += boards_(5.55, 1.15, 2.4 + u, 4.35 + u, 11) + boards_(13.0, 1.5, 2.5 + u, 4.35 + u, 6) + boards_(9.4, 3.2, 3.55 + u, 4.1 + u, 3) + [face(F, [(9.55, 4.2 + u), (9.7, 4.25 + u), (10.65, 3.1 + u), (10.5, 3.02 + u)], plank, out=.085)] + boards_(d - 1.6, 1.0, 2.3 + u, 4.2 + u, 9, L) + [on(L, d - 3.4, d - 2.4, 1.4 + u, 3.6 + u, "#262524", out=.03), on(L, d - 7.0, d - 5.8, 2.4 + u, 3.9 + u, "#262524", out=.03), on(R, 5.4, 6.4, 1.4 + u, 3.9 + u, "#33302e", out=.03)]
    b += [slab(n, n + .35 * (6 - i), 5.2, 6.8, 0, .32 * (i + 1), "#a5a096") for i in range(6)] + stack(4.9, 3.4, 7.0 + u, 9.6 + u, brick, .7, .6, cap=brick, pattern="brick") + skylight(6.4, 1.6, (0, 5.75 + u), (5.55, 8.35 + u), "#c9d2d6") + skylight(10.8, 2.2, (0, 5.75 + u), (5.55, 8.35 + u), "#c9d2d6") + pipes([(.05, -.12)], 5.4 + u, tile) + lit(B, [(3.0, 1.4, 2.4 + u, 4.2 + u, 1), (8.0, 1.4, 2.4 + u, 4.2 + u, 1), (12.0, 1.4, 2.4 + u, 4.2 + u, 1)], "#4a4640", glass="#262524")
    b += [q for t, e, w, h in ((.4, -1.2, 2.2, 2.3), (2.4, -2.6, 2.4, 1.2), (12.0, -2.4, 2.6, 1.1), (8.8, -2.2, 2.2, .9), (15.4, -3.4, 2.6, 1.4)) for q in clump(t, e, w, h, "#6d8a48", "#8a9a58")] + [q for i in range(8) for q in trellis(((18.4, 9.0 - 1.9 * i), (18.4, 7.15 - 1.9 * i)), .05, 1.8, .1, 1.45, .22, "#8a6a50", .05)] + [slab(18.35, 18.45, 9.0 - 1.9 * i, 9.1 - 1.9 * i, 0, 1.6, "#7a5a42") for i in range(9)]
    sep("978800623", "Niedokończony dom z zabitymi oknami, ul. Tatarakowa", "a house left in bare grey blocks on a high base, already under its dark tiled roof: every window is nailed up with weathered planks, a rusty garage door sits low between two concrete arches, a tall red chimney; it stood so in July 2012, in deep grass beside a lattice fence.",
        [22.9196384, 53.8660642], n, d, colors(raw, tile, "#4a4640", "#a5a29a", chimney=brick), .05, b, cap=[3, 12, 3, 8], seen="the front and both ends")


def zaciszne(street):
    """Zakątek and Zacisze."""
    sep = houses(street("ulica Zakątek", "2012-07"))
    sand, rosy, clad, timber = "#cbbdac", "#99584f", "#b0917f", "#7a3a36"
    a, z, d = 1.4, 12.4, 12.1
    F, L, R, B = wall(z - a, 0, a), ((a, d), (a, 0)), side(z, d), ((z, d), (a, d))
    b = [slab(a, z, 0, d, 0, 4.2, sand)] + gapped(saddle(a, z, 0, 6.05, d, 4.55, 8.75, 4.55, 4.1, sand, rosy, .6, (.55, .55)), a - .6, 8.9, .05) + [sheet(a - .55, 8.9, -2.15, .1, 3.45, 4.62, rosy, over=0, thick=.14)] + seams(a - .5, z + .5, 0, 6.05, 4.55, 8.75, "#8a4d45", .55) + gablet(3.9, 8.5, .3, 5.6, 4.7, 6.3, 8.3, sand, rosy, over=.65, out=.75)
    b += foot((F, L, R, B), 1.35, clad, .03, pattern="brick") + [slab(a, 8.8, -1.9, 0, 1.15, 1.35, "#b5aca0")] + [slab(t, t + .17, -1.85, -1.68, 0, 3.6, timber) for t in (1.5, 4.0, 6.4, 8.6)] + grid(((a, -1.8), (8.75, -1.8)), 0, 7.35, 1.35, .95, "boards", timber) + logs(5.6, 8.5, -.9, 1.1, 14, deep=.6) + flight(10.9, 8.8, 0, 1.35, -1.85, -.9, "#c9beb2", 6, timber)
    b += [face(wall(1, -1.76, t - .4), q, timber, out=.05, near=-.05) for t in (4.08, 6.48) for q in ([(.4, 2.9), (.5, 2.9), (.95, 3.45), (.8, 3.45)], [(.3, 2.9), (.4, 2.9), (0, 3.45), (-.15, 3.45)])]
    b += lit(F, [(8.95, 1.35, 2.2, 3.55, 2), (2.6, 1.4, 2.1, 3.4, 2)], WHITE) + leaf(F, 5.3, 1.0, 1.4, 3.5, WHITE, WHITE, ((.15, .85, .3, .92),)) + lit(wall(4.6, .3, 3.9), [(2.3, 1.4, 4.95, 6.05, 2)], WHITE) + dish(6.2, .05, 7.0, .42, None, "#d5d2cc") + [on(F, 10.2, 10.3, 3.2, 3.5, "#4a3a34", out=.03)] + lit(R, [(4.2, .9, 2.2, 3.5, 1), (8.4, 1.2, 2.2, 3.5, 2), (6.0, 1.3, 5.2, 6.6, 2)], WHITE) + lit(L, [(4.0, 1.2, 2.2, 3.5, 2), (8.4, 1.2, 2.2, 3.5, 2), (6.0, 1.3, 5.2, 6.6, 2)], WHITE) + lit(B, [(2.4, 1.3, 2.2, 3.5, 2), (6.0, 1.3, 2.2, 3.5, 2), (9.0, 1.3, 2.2, 3.5, 2)], WHITE) + stack(9.6, 8.0, 7.2, 9.4, "#8a5a48", .7, .6, pattern="brick") + pipes([(z - .1, -.12)], 4.1, timber)
    b += [slab(t, t + .16, e, e + .16, 0, 2.2, timber) for t in (-5.0, -1.4) for e in (-3.8, -.6)] + [sheet(-5.6, -.7, -4.5, -2.1, 2.1, 3.2, "#8f9aa8", over=0, thick=.08), sheet(-5.6, -.7, -2.1, .3, 3.2, 2.1, "#8f9aa8", over=0, thick=.08)] + [slab(14.4, 17.0, 4.0, 6.8, 0, 2.0, "#7a4a34", pattern="timber")] + [pitch(14.0, 1.9, 15.7, 2.7, 3.7, 7.1, rosy, .1), pitch(15.7, 2.7, 17.4, 1.9, 3.7, 7.1, rosy, .1)]
    b += gate((12.0, -6.9), (13.2, -6.8), 1.5, timber, n=8) + gate((13.3, -6.8), (16.6, -5.0), 1.5, timber, n=26) + net((9.2, -13.6), (11.9, -7.0), "#5a4a42", high=1.2, gap=2.2, base=("#a5a096", .15)) + cypress(6.6, -4.4, 1.3, 4.0, ("#6d8a34", "#7a983e", "#5f7a2c")) + cypress(9.8, -5.0, 1.1, 2.6, ("#6d8a34", "#7a983e", "#5f7a2c")) + spruce(20.0, -1.0, 4.6, 8.4, "#7a9698") + tree(-2.6, -8.0, 3.2, 1.0, 4.6, ("#8a9a48", "#97a854", "#7a8a3e")) + tree(-7.0, -6.0, 3.0, 1.0, 4.2, ("#8a9a48", "#97a854", "#7a8a3e")) + clump(4.2, -5.6, 2.4, .6, "#a5764a", "#6d8a48") + [slab(13.0, 17.2, -5.0, 3.6, 0, .04, "#a58578")]
    sep("246799392", "Dom z długim gankiem, ul. Zakątek 9", "a sand-coloured house on a base of pale cladding under a faded red sheet roof: the slope runs far down over a long porch on dark red posts with firewood stacked beneath it, a broad gabled dormer above, concrete steps at its end; a gazebo in the orchard, a gate with arched tops and a blue spruce.",
        [22.9727130, 53.8507031], 12.4, d, colors(sand, rosy, WHITE, clad, chimney="#8a5a48"), .05, b, cap=[3, 11, 2, 10], low=[(-1, 1.38, -1, 13, 0)], seen="the front")
    sep = houses(street("ulica Zacisze", "2024-08"))
    chalk, joint, zinc, ash, green = "#d3cfc6", "#a59f94", "#bcc5ca", "#b5aa98", "#4a7a5a"
    x1, d = 9.2, 11.3
    F, L, R, B = wall(x1), left(d), side(x1, d), ((x1, d), (0, d))
    b = [slab(0, x1, 0, d, 0, 5.0, chalk)] + saddle(0, x1, 0, 5.8, d, 5.25, 9.55, 5.3, 4.9, chalk, zinc, .7, (.55, .5)) + [q for q_, n, y in ((F, x1, 4.8), (L, d, 5.2), (R, d, 5.2)) for q in blockwork(q_, .02, n - .02, 1.15, y, joint, .25, .5)] + foot((F, L, R, B), 1.1, ash, .03)
    at = lambda e: d - e  # noqa: E731
    b += [q for j in range(12) for y in [5.35 + .3 * j] for w in [(9.2 - y) / .78] if w > .5 for q in joints(L, max(.1, at(5.8) - w * .98), min(d - .1, at(5.8) + w * .92), [y], joint, .015, .02)]
    b += lit(F, [(2.55, 1.6, 2.3, 3.6, 2), (6.4, 1.6, 2.3, 3.6, 2), (2.3, .8, .4, .9, 1)], WHITE, sill="#7a5a4c") + lit(L, [(at(2.9), 1.05, 5.4, 6.8, 1), (at(7.2), 1.05, 5.4, 6.8, 1), (at(2.9), 1.1, 2.5, 3.8, 2)], "#d9d2c4", sill="#7a5a4c") + lit(R, [(3.4, 1.2, 2.4, 3.7, 2), (7.8, 1.2, 2.4, 3.7, 2), (5.6, 1.2, 5.6, 7.0, 2)], WHITE) + lit(B, [(2.6, 1.3, 2.4, 3.7, 2), (6.4, 1.3, 2.4, 3.7, 2)], WHITE)
    b += [slab(-1.6, 0, 5.4, 7.6, 1.1, 3.3, "#b0a486", pattern="timber_upright"), slab(-1.7, 0, 5.3, 7.7, 0, 1.1, ash), pitch(-1.95, 3.3, .02, 4.3, 5.0, 8.0, zinc, .1)] + lit(((-1.6, 7.6), (-1.6, 5.4)), [(.6, .7, 1.9, 3.1, 1), (1.6, .7, 1.9, 3.1, 1)], "#8a7a5c") + [on(wall(1.6, 5.4, -1.6), .3, 1.2, 1.15, 3.1, "#8f8260", out=.05)] + stack(5.2, 6.4, 8.8, 10.2, "#a59a8a", .8, .6, pattern="brick") + pipes([(-.06, -.12), (-.06, 2.4)], 4.8, "#8f8a84") + [on(L, at(.75), at(.45), 3.1, 3.45, "#2f3a8a", out=.03)]
    b += gate((-1.6, -4.4), (1.2, -4.6), 1.2, green, n=2) + net((1.3, -4.6), (4.4, -4.8), green, high=1.25, gap=1.6) + net((-4.4, -2.0), (-1.7, -4.3), green, high=1.25, gap=1.6) + [slab(-3.6, -1.6, -3.6, -1.6, 0, 2.0, "#4f7a38", shape="bush"), slab(4.6, 7.6, -5.4, -3.0, 0, 1.8, "#4f7038", shape="bush")] + tree(6.6, -4.4, 4.2, 1.6, 5.4, ("#4f6a34", "#5d7a3e", "#445c2c"))
    sep("405416276", "Dom z białych pustaków pod blaszanym dachem, ul. Zacisze 9", "a house of white blocks that never received its render, on a beige base under a steep roof of bare sheet; a little boarded porch under a tin lean-to stands before the gable, brown sills, wire gates on green posts and clipped bushes.",
        [22.9931861, 53.8490688], 10.3, d, colors(chalk, zinc, WHITE, ash, chimney="#a59a8a"), .05, b, cap=[2, 7, 2, 9], low=[(-1, 11.5, -1, 12.5, 0)], seen="the front and the gable")
    teal, felt = "#4f8a88", "#4f4c48"
    b = [slab(.9, 5.3, 0, 7.6, 0, 2.3, teal, pattern="timber")] + grained(gabled(5.3, 7.6, (2.4, 2.4), (3.1, 4.1), teal, felt, base=2.25, t0=.9, over=.5, out=.35, back=.3, verge="#3f5a58", thick=.1), teal, "timber_upright") + [on(wall(4.4, 0, .9), 0, 4.4, 2.25, 2.33, "#3a6664", out=.05)] + lit(wall(4.4, 0, .9), [(1.15, .65, 1.6, 1.98, 1), (3.1, .9, 1.45, 2.05, 2)], WHITE) + lit(((.9, 7.6), (.9, 0)), [(4.0, .8, 1.2, 2.0, 2)], WHITE) + [on(((5.3, 0), (5.3, 7.6)), 2.0, 2.9, .1, 2.0, "#3a6664", out=.05)]
    b += [slab(6.0, 10.4, 3.4, 7.9, 0, 2.3, "#d9d5cc"), sheet(5.7, 10.7, 3.0, 5.6, 2.35, 3.3, "#6a2f34", over=0), sheet(5.7, 10.7, 5.6, 8.2, 3.3, 2.35, "#6a2f34", over=0), on(wall(4.4, 3.4, 6.0), .5, 3.9, .05, 2.1, "#2f2b2a", out=.03)] + [slab(t, t + 2.6, -2.6, -1.4, 0, 1.35, c, shape="bush") for t, c in ((-3.2, "#7a8a3c"), (-1.6, "#6d8a40"))] + [slab(-4.6, -1.0, -2.8, .6, 0, 3.0, "#8a9a3c", shape="bush")] + tree(5.2, -2.8, 5.4, 4.4, 9.6, ("#3f5f3a", "#4a6c42", "#365230"), "#8a5a40")
    sep("405416268", "Turkusowa chatka z desek, ul. Zacisze", "a little boarded hut painted teal, level boards below and upright in the gable, with two small windows, behind an overgrown hedge under a pine; a low garage under a dark red roof next to it. The rest of the mapped outline is yard.",
        [22.9929971, 53.8491102], 16.3, 8.0, colors(teal, felt, WHITE, "#3a6664"), .05, b, cap=[2, 4, 2, 6], low=[(-1, 17.5, -1, 9, 0)], seen="the gable")


def podworza(street):
    """Yard buildings that show from the street over a fence or through a gate."""
    # Saperów 11
    sep = houses(street("ulica Saperów", "2024-09"))
    milk, wine, ruby = "#dcd9c8", "#7a3f3a", "#7a2f34"
    F, G, W = wall(10.8, 0, 1.8), wall(2.4, 1.2, 12.6), ((10.6, 13.4), (10.6, 6.5))
    b = [slab(1.8, 12.6, 0, 6.5, 0, 2.45, milk), slab(0, 15.0, 1.2, 6.5, 0, 2.45, milk), slab(10.6, 14.8, 6.4, 13.4, 0, 2.9, milk), sheet(1.3, 13.0, -.4, 6.5, 2.42, 3.05, wine, over=0, thick=.1), sheet(-.3, 1.4, .8, 6.5, 2.5, 3.05, wine, over=0, thick=.1), sheet(12.9, 15.3, .8, 6.5, 2.5, 3.05, wine, over=0, thick=.1), sheet(10.3, 15.1, 6.5, 13.7, 3.05, 3.35, "#6a6460", over=0, thick=.1), across(0, 15.0, [(1.2, 2.4), (6.5, 2.4), (6.5, 3.02), (1.2, 2.5)], milk)] + seams(1.3, 13.0, -.4, 6.5, 2.38, 3.01, "#92544e", .45)
    b += [on(F, .5, 1.2, .1, 1.95, ruby, out=.05), on(F, 4.35, 4.85, 1.35, 1.95, "#4d3a38", out=.05), on(F, 6.2, 8.75, .15, 1.95, ruby, out=.05), on(F, 7.46, 7.49, .15, 1.95, "#5a2428", out=.065), on(F, 9.35, 10.35, .05, 1.95, ruby, out=.05, pattern="timber_upright")] + lit(G, [(1.0, .65, .9, 1.95, 1)], "#8a5a44") + [on(G, 1.4, 2.4, 2.05, 2.3, "#6a4a3a", out=.05), slab(12.9, 14.8, .3, .9, 0, .85, "#8a3f38", pattern="timber"), slab(12.2, 12.75, -.75, -.2, 0, 1.0, "#33383c")] + pipes([(12.55, -.35)], 2.4, wine) + lit(W, [(2.0, 1.0, 1.1, 2.1, 2), (4.6, 1.0, 1.1, 2.1, 2)], "#8a5a44")
    b += [slab(15.2, 18.8, 1.6, 6.2, 2.4, 2.52, "#8f8a80")] + [slab(t, t + .14, e, e + .14, 0, 2.4, "#6a3f34") for t in (15.4, 17.0, 18.6) for e in (1.7, 6.0)] + [slab(15.3, 18.7, 6.05, 6.15, 0, 2.3, "#5a4438", pattern="timber")] + [slab(-6.6, -1.2, -.8, 2.6, 0, 1.9, "#3f3a34", pattern="timber_upright"), sheet(-6.9, -.9, -1.1, 2.9, 1.95, 2.2, "#6a5248", over=0, thick=.08)]
    b += [on(((10.6, -7.0), (15.9, -1.0)), .2 * i, .2 * i + .16, .08, 1.5, "#6a4636", out=.02, near=-.02) for i in range(40)] + gate((5.6, -7.6), (10.4, -7.1), 1.2, "#4f7a68", n=30) + [slab(-1.0, 12.6, -6.8, -.1, 0, .035, "#9a8f86")] + clump(3.4, -8.0, 2.6, 2.6, "#5d8a4a", "#6d9a58") + clump(18.4, 8.0, 2.4, 3.8, "#5d7a3c", "#6d8a48")
    sep("439594705", "Niska oficyna z bordowymi wrotami, ul. Saperów 11", "a low cream yard building under a flat slope of wine-red sheet: a pair of dark red garage doors, two narrow doors of the same red, one small window; a rough carport on the right and an old black timber garage on the left, a fence of broad brown palings.",
        [22.9953484, 53.8403976], 15.2, 13.6, colors(milk, wine, "#8a5a44", "#b5aa98"), .05, b, cap=[3, 11, 1.5, 5.5], low=[(-1, 16.5, -1, 14.8, 0)], seen="the front")
    # the hospital's outbuilding
    sep = houses(street("ulica Szpitalna", "2024-08"))
    pine, felt = "#40594a", "#2f3234"
    F, L, Q = wall(9.9, 0, 3.0), ((3.0, 9.5), (3.0, 0)), wall(3.0, 9.5)
    b = [slab(3.0, 12.9, 0, 14.4, 0, 4.4, pine), slab(2.7, 13.2, -.3, 14.6, 4.52, 4.68, felt), slab(2.8, 13.1, -.2, 14.5, 4.38, 4.52, "#c9ccc8"), prism([(3.0, 9.5), (.9, 9.5), (.3, 9.9), (0, 10.6), (0, 14.4), (3.0, 14.4)], 0, 3.0, "#3a5244"), prism([(3.1, 9.2), (.8, 9.2), (.1, 9.7), (-.3, 10.5), (-.3, 14.6), (3.1, 14.6)], 3.0, 3.16, felt)]
    b += [on(F, 3.9, 5.3, .05, 2.45, "#22303a", out=.05), on(F, 4.2, 4.9, 1.5, 2.0, "#2f5a9a", out=.07)] + [on(L, 9.5 - s - .5, 9.5 - s + .5, 3.4, 3.95, "#2b302e", out=.04) for s in (2.9, 4.6)] + pipes([(3.0, -.1), (2.9, 6.6)], 4.4, felt, .14) + lit(side(12.9, 14.4), [(10.0, 1.2, 1.4, 2.6, 2)], "#5a665e") + lit(((12.9, 14.4), (3.0, 14.4)), [(3.0, 1.2, 1.4, 2.6, 2), (7.0, 1.2, 1.4, 2.6, 2)], "#5a665e") + [slab(1.4, 1.5, 11.4, 11.5, 3.1, 3.9, "#8f9496")]
    b += [slab(t, t + .22, -5.1, -4.9, 0, 2.2, "#8f8a80") for t in (-8.0, -4.6, -.8, 2.6, 6.0, 9.4, 12.8)] + net((-8.0, -5.0), (-4.6, -5.0), "#7a6a5c", high=2.0, gap=3.4, base=("#a09a8f", .5)) + net((-.6, -5.0), (12.8, -5.0), "#7a6a5c", high=2.0, gap=3.4, base=("#a09a8f", .5)) + gate((-4.3, -5.0), (-.9, -5.0), 2.0, "#a9b5ba", n=2) + [q for t, w, h in ((4.4, 2.0, 1.4), (8.0, 2.0, 1.7), (11.0, 2.2, 1.5), (-6.4, 2.6, 2.2)) for q in clump(t, -4.0, w, h, "#5d7a3c", "#7a9a48")]
    sep("997017815", "Ciemnozielona oficyna szpitala, ul. Szpitalna", "a flat-roofed outbuilding of the hospital in dark green render among the pines: two small windows high in the side wall, a dark door, a low part with a rounded corner; an old fence of concrete posts and mesh with a braced gate. The back is guessed.",
        [22.9927296, 53.8519003], 12.9, 14.4, colors(pine, felt, "#5a665e", "#364a3e"), .05, b, cap=[4, 12, 1, 13], low=[(-1, 14, -1, 15.5, 0)], seen="the front and the left side")
    # the sheds at Zygmuntowska
    sep = houses(street("ulica Zygmuntowska", "2024-09"))
    clay, felt, plank = "#c0a68c", "#6d6a64", "#5a4c40"
    F, R, L = wall(6.1), side(6.1, 16.2), left(16.2)
    b = [slab(0, 6.1, 0, 16.2, 0, 2.8, clay)] + gabled(6.1, 16.2, (2.95, 2.95), (3.05, 4.4), clay, felt, base=2.75, over=.45, out=.3, back=.3, verge="#a5abae", thick=.09) + blockwork(F, .02, 6.08, 0, 2.8, "#a08a72", .3, .55) + [on(R, 0, 16.2, .02, 2.8, "#94846f", out=.02)]
    b += [q for s in (2.8, 4.9, 6.6, 8.7, 10.2, 12.2, 14.2) for q in [on(R, s - .3, s + .3, 2.3, 2.75, "#4a423a", out=.04), on(R, s - .26, s + .26, 2.34, 2.7, "#7f8478", out=.055), on(R, s - .02, s + .02, 2.3, 2.75, "#4a423a", out=.07)]] + [on(R, s - .42, s + .42, .05, 2.2, plank, out=.05, pattern="timber_upright") for s in (2.8, 4.9, 6.6, 8.7, 10.2, 12.2, 14.2)]
    b += [slab(-1.2, 6.4, -3.6, -.05, 0, 1.9, "#8a7a68", pattern="timber"), sheet(-1.6, 7.0, -4.0, -.02, 1.95, 2.45, felt, over=0, thick=.08), slab(8.6, 11.6, .6, 3.0, 0, 1.7, plank, pattern="timber"), pitch(8.4, 2.15, 11.9, 1.75, .3, 3.3, "#7a5a48", .08)]
    b += [on(((-3.0, -6.3), (15.2, -5.0)), 0, 18.2, .1, 2.15, "#d3d6d4", out=.03, near=-.03)] + ribs(((-3.0, -6.3), (15.2, -5.0)), 0, 18.2, .1, 2.15, "#c0c5c3", .28, .045) + [on(((-3.0, -6.3), (15.2, -5.0)), s, s + .12, 0, 2.3, "#6a5a50", out=.06, near=-.06) for s in (0, 6.4, 12.6, 18.0)] + [q for t in (15.6, 17.6, 19.6) for q in clump(t, -5.0 + .07 * (t - 15), 2.4, 2.2, "#5d8a3c", "#6d9a48")] + [q for q in clump(-4.0, -5.4, 3.4, 4.2, "#7a9a3c", "#8a9a48")]
    sep("439610065", "Rząd starych komórek, ul. Zygmuntowska", "a row of old sheds of pinkish blocks under a sagging felt roof, a door and a tiny window repeated along the right side, a low lean-to patched from boards at the gable; before it a fence of white ribbed sheet and ivy.",
        [22.9756464, 53.8439885], 6.1, 16.2, colors(clay, felt, plank, "#a08a72"), .05, b, cap=[1, 5, 1, 15], seen="the gable and the right side, over the fence")
    # Krótka
    sep = houses(street("ulica Krótka", "2012-07"))
    dusk, moss, rusty, tin = "#a89a92", "#8a8f80", "#8a5548", "#b5bcc0"
    F, S, W = ((0, 1.7), (4.6, 0)), ((4.6, 0), (4.6, 5.95)), wall(4.8, 6.0, 4.6)
    b = [prism([(0, 1.7), (4.6, 0), (4.6, 6.0), (0, 6.0)], 0, 2.65, dusk), face(((0, 1.2), (4.6, 1.2)), [(0, 2.6), (4.6, 2.6), (4.6, 3.75), (0, 2.75)], dusk, out=0, near=-4.8), pitch(-.3, 2.68, 4.75, 3.82, -.2, 6.1, tin, .09), slab(4.35, 4.6, 0, 6.0, 0, 3.72, dusk)] + [slab(.1, 9.4, 6.0, 28.5, 0, 3.2, moss)] + gabled(9.4, 28.5, (3.35, 3.35), (4.6, 4.25), moss, rusty, base=3.15, front=6.0, t0=.1, over=.4, out=.2, back=.3, thick=.1)
    b += [on(S, s, s + .1, 2.9, 3.15, "#4a423c", out=.02) for s in (1.0, 1.4)] + lit(W, [(2.4, 1.0, 1.9, 2.7, 2)], "#6a5a50") + [on(S, 5.75, 5.87, 0, 3.6, "#8f8a84", out=.08)] + [q for q in moved(logs(0, 3.6, 0, 1.35, 16), 5.2, 1.0)] + [slab(5.1, 8.9, .9, 2.0, 1.36, 1.46, "#c5c8ca"), slab(6.6, 9.4, 3.0, 5.2, 0, 1.5, "#3f6aa5", shape="bush")] + stack(5.0, 20.0, 4.0, 5.3, "#8a5a48", .6, .5, pattern="brick")
    b += lit(side(9.4, 28.5), [(12.0, 1.2, 1.4, 2.4, 2), (18.0, 1.2, 1.4, 2.4, 2), (24.0, 1.2, 1.4, 2.4, 2)], "#6a5a50") + [q for t, e, h in ((-1.2, .4, 2.8), (-2.6, -.2, 3.0), (-1.8, -1.6, 2.4)) for q in cypress(t, e, 1.4, h)]
    sep("439594696", "Długi magazyn w podwórzu, ul. Krótka", "a long low store in the depth of the yards: a blank wall of pinkish grey render before it, a grey-green gable with one window and a rusty sheet roof running far back; stacked firewood under a tin sheet and a blue tarpaulin. A cherry tree hides its right part; the long sides are guessed.",
        [22.9957976, 53.8416862], 9.5, 28.7, colors(dusk, rusty, "#6a5a50", "#948880", chimney="#8a5a48"), .05, b, cap=[2, 8, 8, 26], low=[(-1, 10.5, -1, 30, 0)], seen="the left half of the front")
    # the bakery
    sep = houses(street("ulica Ziołowa", "2024-08"))
    corn, umber, gate_ = "#d3b468", "#6d5548", "#a9a59c"
    F, L, R, B = wall(40.1), ((4.5, 19.2), (4.5, 7.1)), side(40.1, 19.2), ((40.1, 19.2), (4.5, 19.2))
    b = [slab(0, 10.6, 0, 7.1, 0, 3.7, corn), slab(4.5, 40.1, .4, 19.2, 0, 3.7, corn)] + hips(4.5, 40.1, .4, 19.2, 4.2, 8.0, umber, over=.9) + hips(0, 11.5, 0, 7.1, 4.0, 5.3, umber, over=.8)
    b += [on(F, 1.0, 4.9, .05, 2.95, gate_, out=.05), on(F, 11.9, 14.8, .05, 2.95, gate_, out=.05), on(F, 20.4, 23.4, .05, 2.95, gate_, out=.05)] + joints(F, 1.0, 4.9, [.5 * i for i in range(1, 6)], "#949087", .065) + joints(F, 11.9, 14.8, [.5 * i for i in range(1, 6)], "#949087", .065) + joints(F, 20.4, 23.4, [.5 * i for i in range(1, 6)], "#949087", .065) + lit(F, [(30.0, 1.5, 2.0, 3.2, 2), (33.1, 1.7, 2.0, 3.2, 2), (36.4, 1.5, 2.0, 3.2, 2), (17.6, 1.4, 2.0, 3.2, 2)], WHITE) + leaf(F, 26.4, 1.1, .1, 2.4, "#7a6a5c", WHITE)
    b += [q for t in (10.4, 26.1, 30.0) for q in stack(t, 8.6, 6.6, 8.9, "#6a5a52", .8, .6)] + [slab(t, t + .25, 9.6, 9.85, 7.0, 10.6, "#c5cace") for t in (28.2, 29.0)] + lit(R, [(s, 1.4, 1.2, 2.5, 2) for s in (4.0, 9.0, 14.0)], WHITE) + lit(B, [(s, 1.4, 1.2, 2.5, 2) for s in (5.0, 12.0, 19.0, 26.0, 32.0)], WHITE) + lit(L, [(6.0, 1.4, 1.2, 2.5, 2)], WHITE) + [slab(-7.6, -.6, .4, 4.0, 0, 3.0, "#a5b0b2")]
    p, z = (-6.0, -11.0), (31.0, -11.6)
    b += [on((p, z), 0, 37.0, .05, 2.05, "#33383a", out=.03, near=-.03)] + ribs((p, z), 0, 37.0, .05, 2.05, "#40464a", .3, .045)
    sep("439564690", "Piekarnia pod szerokim brązowym dachem, ul. Wypusty 9, od Ziołowej", "a long low bakery in yellow render under a wide hipped roof of brown sheet with several flues, grey roller gates along the yard; a tall fence of dark ribbed sheet hides its lower half from Ziołowa. The sign and the vans are left out; the other walls are guessed.",
        [22.9837711, 53.8331508], 40.1, 19.2, colors(corn, umber, WHITE, "#a59a84", chimney="#6a5a52"), .05, b, cap=[8, 36, 3, 17], low=[(-1, 41.5, -1, 20.5, 0)], seen="the upper part of the front")


# Walls away from the front that no picture shows: guessed windows, as (wall, places along it, heights of the rows).
BACKS = {
    "245272609": [(((15.4, 1.2), (15.4, 8.9)), (4.0,), ((1.2, 2.4), (4.2, 5.4)))],
    "1104997321": [(((0, 14.4), (0, 2.2)), (3.0, 7.0), ((1.7, 3.0),)), (((10.1, 17.5), (3.1, 17.5)), (3.5,), ((1.4, 2.6),))],
    "440236260": [(((7.7, 11.0), (0, 11.0)), (2.4, 5.4), ((1.2, 2.5),)), (((0, 11.0), (0, 7.2)), (1.9,), ((1.2, 2.5),))],
    "440237257": [(((12.06, .6), (12.76, 7.8)), (3.4,), ((1.2, 2.3),))],
    "247391738": [(((7.7, 11.6), (0, 11.6)), (2.2, 5.4), ((3.2, 4.6), (5.4, 6.8)))],
    "440236648": [(((9.6, 10.9), (-.2, 10.9)), (2.6, 6.6), ((1.0, 2.4),))],
    "439594679": [(((10.3, 9.3), (1.9, 9.3)), (2.4, 6.0), ((1.7, 3.1), (4.4, 5.8)))],
    "439594817": [(((7.4, 7.1), (0, 7.1)), (2.4, 5.2), ((2.6, 3.9),))],
    "440049730": [(((7.5, 22.7), (2.1, 22.7)), (2.7,), ((1.0, 2.4), (4.1, 5.4)))],
    "440049793": [(((7.2, 13.0), (.4, 13.0)), (3.4,), ((.4, 2.2), (3.9, 5.1))), (((0, 10.6), (0, 5.4)), (2.4,), ((1.1, 2.4),))],
    "439594854": [(((8.1, 10.2), (2.6, 10.2)), (2.6,), ((1.0, 2.2),))],
}


# Where the mapped wall is not quite straight, what lies flat on it stands a little further out: the axis and the place of the wall, the tones
# concerned (none: all of them), and by how much.
PROUD = {
}
