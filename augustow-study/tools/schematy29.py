"""Buildings that took their look from the generic recipe, read off Street View (round twenty-nine).
Every building was looked at and carries its own colours, openings, roof, yard and fence, on each side that a street shows. The plans from the
map, the eaves, ridges and slopes from the GUGiK surface model; places along the walls were read off the panoramas, with the camera fitted to
the mapped corners. Walls that were not seen are guessed and say so."""
from math import cos, pi, sin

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
from schematy20 import cypress, hipblocks, seams, settle, villa
from schematy21 import net
from schematy23 import clear, gabled, joints
from schematy24 import blockwork, grained, leaf, lit, trellis, wall
from schematy25 import foot, houses
from schematy26 import gate_panel, prism, skylight, stack, tent
from schematy27 import arched, cap, finish, gate, logs, lying, posts, rear, rounds
from schematy28 import deck, gapped

for _k, _v in (("2026-05", "May 2026"), ("2012-07", "July 2012"), ("2013-05", "May 2013"), ("2023-10", "October 2023"), ("2019-06", "June 2019")):
    MONTHS.setdefault(_k, _v)
DATES = {
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def entries(h):
    out = []
    street = streets(out, DATES)
    bukowa(street)
    debowa(street)
    klonowa(street)
    grabowa(street)
    swierkowa(street)
    lipowa(street)
    krecia(street)
    dworska(street)
    jana_pawla(street)
    lipowiec(street)
    wojska(street)
    modrzewiowa(street)
    bystra(street)
    gwiezdna(street)
    sejny(street)
    retmanska(street)
    nadbrzezne(street)
    kolejowa(street)
    bialostocka(street)
    place(street)
    for e in unlined(out):
        finish(e, BACKS, PROUD)
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
    return out


def hips(t0, t1, d0, d1, eave, ridge, color, *, over=.6, **more):
    """A hipped roof over any part of a house, its ridge along the longer way."""
    return villa(t0, t1, d0, d1, eave, ridge, color, over=over, **more) if t1 - t0 >= d1 - d0 else hipblocks(t0, t1, d0, d1, eave, ridge, color, over=over)


def hipcut(t0, t1, d0, d1, eave, ridge, color, *, over=.7, cuts=(), thick=.14):
    """A hipped roof of one slope all round, its eave open where a wall rises through it: `cuts` are given as (side, from, to, how deep),
    the places along the street for the front and the back, into the plot for the left and the right."""
    half = min(t1 - t0, d1 - d0) / 2
    k, full = (ridge - eave) / half, half + over
    y, out = lambda s: eave - k * over + k * s, []  # noqa: E731
    for name in ("front", "back", "left", "right"):
        lo, hi = (t0 - over, t1 + over) if name in ("front", "back") else (d0 - over, d1 + over)
        gaps = sorted((a, b, over + deep) for side_, a, b, deep in cuts if side_ == name)
        marks = sorted({0, full, *(g[2] for g in gaps)})
        for s0, s1 in zip(marks, marks[1:]):
            free, at = [], None
            for a, b in [(g[0], g[1]) for g in gaps if g[2] >= s1 - 1e-6] + [(None, None)]:
                free.append((at, a))
                at = b
            for a, b in free:
                e = [[round(a if a is not None else lo + s, 3), round(b if b is not None else max(hi - s, lo + s + .04), 3), round(y(s), 3), round(y(s) + thick, 3)] for s in (s0, s1)]
                away = name in ("back", "right")
                v = {"front": d0 - over, "back": d1 + over, "left": t0 - over, "right": t1 + over}[name]
                p, q = (v - s1, v - s0) if away else (v + s0, v + s1)
                us = (min(w[0] for w in e), max(w[1] for w in e))
                out.append(dict(shape="loft", axis="d" if name in ("front", "back") else "t", rect_m=[round(w, 3) for w in ((*us, p, q) if name in ("front", "back") else (p, q, *us))],
                                from_m=round(y(s0), 3), to_m=round(y(s1) + thick, 3), ends_m=e[::-1] if away else e, color=color, top=color))
    return out


def thujas(p0, p1, n, wide, high, tones=("#4a6f38", "#557c40", "#406230")):
    """A row of clipped thujas from p0 to p1, not quite of one height."""
    return [q for k in range(n) for f in [k / max(1, n - 1)] for q in cypress(round(p0[0] + (p1[0] - p0[0]) * f, 2), round(p0[1] + (p1[1] - p0[1]) * f, 2), wide, round(high * (.92 + .16 * (k * 3 % 4) / 3), 2), tones)]


def pipes(places, y, color, w=.1):
    """Rain pipes down the front or another wall, given as (along the street, into the plot)."""
    return [slab(t - w / 2, t + w / 2, d - w / 2, d + w / 2, .1, y, color) for t, d in places]


DATES.update({
    "440042649": (2009, 2014, "house with a tiled hipped roof, still in scaffolding in July 2012"),
    "914404177": (2013, 2018, "tiled garage at the back of the plot"),
    "914404178": (2016, 2024, "carport and wood store under solar panels"),
    "914404179": (2013, 2018, "house under a steep sheet roof with a balcony dormer"),
    "1353400305": (2020, 2024, "flat-fronted new house of dark panels and timber"),
    "914404175": (2013, 2019, "low house with a timber-posted terrace and solar panels"),
    "914404174": (2014, 2020, "long new bungalow under a hipped roof"),
})


def bukowa(street):
    """The south side of Bukowa, whose gardens and gates lie along Turystyczna."""
    sep = houses(street("ulica Bukowa and ulica Turystyczna", "2024-08"))
    # 2
    cream, tile, brick, haze = "#e6dcc6", "#a24a3a", "#8f4236", "#8d979f"
    F, L, R, B, P = wall(16.2), ((0, 10.3), (0, 1.2)), side(16.2, 10.3), ((16.2, 10.3), (0, 10.3)), wall(4.0, -1.2, 9.7)
    b = hips(4.6, 16.2, 0, 10.3, 3.75, 7.9, tile, over=.7) + hips(0, 8.6, 1.2, 9.2, 3.0, 5.9, tile, over=.7) + [slab(4.6, 16.2, 0, 10.3, 2.9, 3.75, cream), slab(9.7, 13.7, -1.2, .2, 0, 3.0, cream)]
    b += gablet(9.7, 13.7, -1.2, 5.0, 2.9, 5.45, 7.85, cream, tile, over=.85, out=.5) + rear(10.1, 14.5, 5.0, 11.6, 2.9, 5.2, 7.7, cream, tile, over=.9, out=.5) + flank(R, 3.4, 7.2, 5.0, 3.6, 5.6, 7.3, cream, tile, over=.5, out=.5)
    b += [slab(10.1, 14.5, 10.2, 11.6, 0, 3.0, cream)] + [slab(9.6, 13.8, -1.35, -1.2, 3.0, 3.16, WHITE)]
    b += arched(P, 1.95, 1.8, 3.2, 5.6, WHITE, "#6d7f8f", 3, .45) + leaf(P, 1.2, 1.1, .3, 2.6, "#7a4a32", WHITE) + lit(P, [(2.7, .95, 1.3, 2.6, 1)], WHITE) + lit(F, [(7.4, 1.5, 1.1, 2.6, 2), (15.0, 1.3, 1.1, 2.6, 2)], WHITE) + gate_panel(wall(8.6, 1.2), 1.6, 4.6, 2.35, "#e9e6de", "#c9c4b8") + [slab(9.4, 14.1, -2.3, -1.2, 0, .28, "#b5aea4")]
    S = ((14.5, 11.6), (10.1, 11.6))
    b += arched(S, 2.2, 1.9, 3.35, 5.7, WHITE, "#6d7f8f", 3, .5) + lit(S, [(2.2, 2.1, .35, 2.45, 3)], WHITE) + deck(10.0, 14.6, 11.6, 12.5, 3.1, WHITE, haze, ends=(True, True)) + grid(((14.6, 12.45), (10.0, 12.45)), 0, 4.6, 3.1, 1.0, "iron", haze) + lit(B, [(10.5, 1.5, .9, 2.4, 2), (14.2, 1.3, 1.0, 2.4, 2), (1.0, .8, .9, 2.4, 1)], WHITE) + lit(((16.2, 3.4), (16.2, 7.2)), [(1.9, 1.7, 3.8, 5.7, 2)], WHITE) + lit(R, [(2.2, 1.4, 1.0, 2.4, 2), (8.0, 1.4, 1.0, 2.4, 2)], WHITE)
    b += stack(10.5, 4.6, 7.3, 9.0, brick, 1.1, .6, pattern="brick") + stack(5.6, 6.6, 4.8, 7.6, brick, .8, .6, pattern="brick") + dish(9.75, 4.6, 8.5, .32, color="#a5503f") + skylight(6.2, 1.4, (0, 3.75), (5.15, 7.9), "#5a6670") + [lying(1.9, 4.6, 2.9, 5.3, 6.0, 6.8, "#5a6670", lift=.17)]
    b += lane((28.0, 28.5), (13.5, 26.0), "iron", haze, None, ("#b5b0a6", .25), 1.55, 2.6) + gate((13.2, 25.9), (8.2, 25.0), 1.5, haze) + [q for t, d, w, h in ((26.5, 26.2, 2.6, 3.6), (23.6, 25.6, 2.4, 3.2), (20.6, 25.1, 2.3, 3.4), (17.6, 24.6, 2.2, 3.0), (15.0, 24.2, 2.2, 2.7)) for q in spruce(t, d, w, h, "#6d8a80")] + [q for k in range(7) for q in clump(27.0 - 2.0 * k, 29.3 - .34 * k, 2.2, .45, "#4f7a58", "#5d8a62")] + cypress(19.0, 13.5, 1.3, 2.9, ("#8aa03c", "#97ad48", "#7a9034")) + cypress(9.5, 14.0, .8, 4.2, ("#4a2f34", "#553840", "#40282c"))
    sep("440042649", "Dom z łukowym oknem nad balkonem, ul. Bukowa 2", "a cream house under a hipped roof of red tiles, with a gable on either side: towards Turystyczna a balcony on a shallow bay before an arched window, towards Bukowa the same above the door; a lower wing with the garage on the left, brick chimneys, white gutters; blue spruces and low juniper behind grey iron pales along Turystyczna.",
        [23.0338131, 53.8518222], 16.2, 10.3, colors(cream, tile, WHITE, "#b9b0a0", chimney=brick), 2.95, b, cap=[.3, 15.9, 1.5, 9.0], low=[(-1, 17, -1, .02, 0), (0, 4.58, 0, 1.2, 0)], seen="the garden side from Turystyczna, and the front as it stood in scaffolding in July 2012,")
    # its garage
    F, L, R = wall(7.6), left(7.7), side(7.6, 7.7)
    b = [tent([(-.6, -.6), (7.6, -.6), (7.6, 8.3), (-.6, 8.3)], [(3.2, 3.85), (7.6, 3.85)], 2.5, 4.05, tile), slab(-.65, 7.6, -.72, -.6, 2.42, 2.6, WHITE), slab(-.72, -.6, -.7, 8.3, 2.42, 2.6, WHITE)] + gate_panel(L, 2.2, 5.0, 2.2, "#d9d2c2", "#b9b2a2") + pipes([(-.05, -.08)], 2.5, WHITE)
    b += [q for t, w, h in ((1.0, 2.4, 3.0), (3.6, 2.2, 2.6), (6.2, 2.0, 2.7)) for q in spruce(t, -3.6, w, h, "#6d8a80")]
    sep("914404177", "Garaż pod czerwoną dachówką, ul. Bukowa 2", "a low cream garage under a hipped roof of red tiles with white gutters, its blank wall towards Turystyczna behind three blue spruces.",
        [23.0341381, 53.8516655], 7.6, 7.7, colors("#e6d6bc", tile, WHITE, "#b9b0a0"), 2.55, b, seen="the walls towards Turystyczna")
    # the wood store beside it
    navy, red = "#38434f", "#7d3b30"
    b = [tent([(0, -.7), (8.5, -.7), (8.5, 8.4), (0, 8.4)], [(0, 3.85), (4.9, 3.85)], 2.35, 4.1, navy)] + [on(((0, -.7), (8.5, -.7)), 0, 8.5, 2.2, 2.4, "#2b3037", out=.05)]
    b += [sheet(round(.25 + 1.75 * i, 2), round(1.9 + 1.75 * i, 2), round(-.35 + 1.3 * j, 2), round(.85 + 1.3 * j, 2), round(2.35 + .3846 * (1.3 * j + .35) + .2, 3), round(2.35 + .3846 * (1.3 * j + 1.55) + .2, 3), "#20262e", over=0, thick=.05) for i in range(3) for j in range(3)]
    b += [slab(0, 1.6, .1, 3.0, 0, 2.35, red, pattern="timber")] + logs(1.7, 7.3, .5, 2.1, 22) + posts((1.65, 4.5, 7.4), 0, 0, 2.35, "#5a3a30", .16) + posts((1.65, 4.5, 7.4), 7.4, 0, 2.35, "#5a3a30", .16)
    b += lane((-.8, -8.6), (10.6, -8.2), "mesh", "#3f4650", None, ("#aaa69c", .45), 1.5, 2.8) + thujas((-.3, -7.4), (10.2, -7.0), 13, .85, 2.3)
    sep("914404178", "Drewutnia pod panelami słonecznymi, ul. Bukowa 4", "an open shelter under a dark sheet roof with nine solar panels: a red boarded closet on the left and split logs stacked between the posts, behind a row of thujas and a mesh fence on a concrete base.",
        [23.0342387, 53.8516991], 7.6, 7.7, colors(red, navy, "#5a3a30", "#8a8682"), .05, b, cap=[2.0, 2.2, 6.0, 6.2], low=[(-1, 9, -1, 9, 0)], seen="the side towards Turystyczna")
    # 4
    sand, slate, umber = "#dec9a8", "#3b4754", "#4f3428"
    F, L, R = wall(14.6), left(11.3), side(14.6, 11.3)
    b = saddle(0, 14.6, 0, 5.8, 11.3, 4.35, 8.75, 5.0, 3.0, sand, slate, .75, (.75, .75)) + seams(-.7, 15.3, 0, 5.8, 4.35, 8.75, "#4a5866", .6) + gablet(6.2, 10.0, -.05, 5.2, 3.0, 6.1, 7.95, sand, slate, over=.75, out=.7)
    b += deck(6.2, 10.7, -1.2, 0, 3.15, "#d5c4a5", "#33302e") + lit(F, [(8.1, 1.75, 3.35, 5.55, 3), (12.0, 1.45, 1.0, 2.55, 2)], umber) + leaf(F, 8.0, .95, .15, 2.35, "#6a3a28", umber) + [slab(7.3, 9.0, -1.1, 0, 0, .15, "#b0aaa0")] + lit(F, [(2.6, 1.6, 1.0, 2.55, 2)], umber)
    b += lit(R, [(3.3, 1.05, 1.1, 2.7, 1), (7.3, 1.3, 1.1, 2.7, 2), (3.5, .95, 4.15, 5.6, 1), (5.8, .8, 4.15, 5.6, 1), (7.4, .8, 4.15, 5.6, 1)], umber) + lit(L, [(8.7, 1.6, 4.1, 5.8, 2), (4.9, 1.4, 4.1, 5.8, 2), (3.4, 1.6, 1.0, 2.5, 2), (8.0, 1.6, 1.0, 2.5, 2)], umber) + grid(((-1.15, 7.4), (-1.15, .8)), 0, 6.6, 3.15, 1.0, "boards", umber) + [slab(-1.2, 0, .8, 7.4, 2.95, 3.15, "#d5c4a5")] + dish(9.6, .3, 4.9, .4, line=L)
    b += stack(8.3, 5.5, 8.2, 9.8, "#6d655c", 1.0, .8, pattern="brick") + skylight(11.6, 3.1, (0, 4.35), (5.8, 8.75), "#8fa0ac") + pipes([(.05, -.08), (14.55, -.08)], 4.2, slate) + clump(11.8, -1.4, 3.2, 1.0, "#4f7a38", "#5d8a44")
    sep("914404179", "Dom z balkonem w lukarnie, ul. Bukowa 4", "a sand-coloured house under a steep roof of dark blue seamed sheet: a gabled dormer opens on a balcony above the door, another balcony with a boarded rail runs along the left gable, five narrow windows look out of the right one; a stone chimney.",
        [23.0342534, 53.8518292], 14.6, 11.3, colors(sand, slate, umber, "#a59a8c", chimney="#6d655c"), 3.05, b, cap=[.2, 14.4, .2, 11.0], seen="the front towards Turystyczna and both gables")
    # 6
    coal, night, wood, ash = "#2e3134", "#3c3e42", "#7d4c33", ("#8d9296", "#a5abb0", "#767c82", "#b5babd")
    F, G, L, R, U = wall(11.3), wall(6.4, 2, 11.3), ((0, 13.6), (0, 0)), ((17.7, 2), (17.7, 16.6)), wall(14.0, 2.8, 3.0)
    b = [slab(3.0, 17.0, 2.8, 15.8, 3.5, 6.2, wood, pattern="timber")] + hips(3.0, 17.0, 2.8, 15.8, 6.35, 9.35, "#3b4045", over=1.0) + [slab(2.0, 18.0, 1.8, 16.8, 6.1, 6.3, coal), slab(-.1, 11.4, -.14, 0, 2.65, 3.72, coal), slab(11.3, 17.8, 1.86, 2.0, 2.65, 3.6, coal), slab(-.02, 1.0, -.16, 0, 0, 3.72, coal), slab(-.12, 0, -.1, 13.6, 2.65, 3.72, coal)]
    b += joints(F, 1.05, 11.25, [.33 * k for k in range(1, 8)], "#33353a") + joints(G, .05, 6.35, [.33 * k for k in range(1, 8)], "#33353a") + gate_panel(F, 1.55, 6.1, 2.2, "#474d52", "#383d42", 5)
    b += lit(G, [(3.3, 1.5, .1, 2.35, 2)], coal, glass="#5d6d7a") + leaf(F, 8.9, 1.1, .05, 2.3, "#33373b", coal, ((.7, .9, .1, .9),)) + lit(U, [(4.45, 1.5, 3.85, 5.4, 2), (10.1, 1.65, 3.85, 5.4, 2)], coal, glass="#7d93a5") + lit(((3.0, 15.8), (3.0, 2.8)), [(4.0, .6, 4.1, 5.4, 1), (7.6, 1.1, 4.1, 5.4, 1), (11.0, .8, 4.1, 5.4, 1)], coal, glass="#7d93a5") + lit(((17.0, 2.8), (17.0, 15.8)), [(3.4, 1.4, 3.9, 5.4, 2), (9.0, 1.4, 3.9, 5.4, 2)], coal, glass="#7d93a5") + lit(R, [(4.0, 2.4, .2, 2.4, 3), (10.0, 1.6, .9, 2.4, 2)], coal, glass="#5d6d7a")
    b += [q for t0, t1 in ((-3.3, -2.5), (-1.6, -.85), (1.6, 2.35), (8.9, 12.2)) for q in rubble(wall(t1 - t0, -7.8, t0), .01, t1 - t0 - .01, 0, 1.4, "#7f858a", ash, size=.3)] + [slab(t0, t1, -7.78, -7.35, 0, 1.4, "#8d9296") for t0, t1 in ((-3.3, -2.5), (-1.6, -.85), (1.6, 2.35), (8.9, 12.2))] + gate((-.85, -7.6), (1.6, -7.6), 1.35, "#474d54", fill="slats", n=9)
    b += [slab(2.4, 8.8, -9.5, -.05, 0, .05, "#b5b5b2"), slab(12.3, 13.9, -9.5, 2.0, 0, .05, "#b5b5b2")]
    sep("1353400305", "Dom w ciemnych panelach i drewnie, róg Turystycznej i Klonowej, ul. Bukowa 6", "a new house of plain boxes: a ground floor of dark brick with a wide band of anthracite panels, a broad garage door, and above it a storey clad in brown level boards under a low hipped roof with deep eaves; walls and piers of split grey stone along the street.",
        [23.0346231, 53.8518551], 17.7, 16.6, colors(night, coal, coal, coal), 3.5, b, cap=[.1, 11.2, .1, 13.4], seen="the front towards Turystyczna and the left side")
    # 8
    lily, graph, oak = "#dcdcd8", "#34383c", "#b57c45"
    F, L, R = wall(16.3), left(10.4), side(16.3, 10.4)
    b = saddle(0, 11.6, 0, 5.0, 10.4, 4.2, 8.2, 4.4, 2.9, lily, graph, .2, (.6, .3)) + saddle(11.6, 16.3, 0, 5.0, 10.4, 3.7, 7.4, 4.0, 2.9, lily, graph, .2, (0, .6)) + [sheet(-.6, 11.9, -2.1, -.2, 2.95, 4.05, graph, over=0)]
    b += [sheet(round(.1 + 1.22 * i, 2), round(1.24 + 1.22 * i, 2), round(1.1 + 1.72 * j, 2), round(2.72 + 1.72 * j, 2), round(4.2 + .8 * (1.1 + 1.72 * j) + .16, 3), round(4.2 + .8 * (2.72 + 1.72 * j) + .16, 3), "#1d222b", over=0, thick=.05) for i in range(7) for j in range(2)] + [sheet(3.6, 4.4, .25, 1.0, 4.56, 5.16, "#b9c4cc", over=0, thick=.06)]
    for t in (.3, 4.1, 7.9, 11.4):                                               # timber posts with a brace to either side
        b += [slab(t - .1, t + .1, -1.9, -1.7, 0, 2.9, oak)] + [face(wall(2, -1.8, t - 1), q, oak, out=.05, near=-.05) for q in ([(1.0, 1.95), (1.0, 2.2), (.35, 2.85), (.2, 2.85)], [(1.0, 1.95), (1.8, 2.85), (1.65, 2.85), (1.0, 2.2)])]
    b += [slab(-.2, 11.7, -1.95, -1.65, 2.8, 2.98, oak)] + lit(F, [(3.8, 2.6, .2, 2.4, 2), (8.0, 1.8, .9, 2.4, 2), (13.8, 1.8, .9, 2.4, 2)], graph) + lit(L, [(3.0, 1.4, .9, 2.4, 2), (7.6, 1.4, .9, 2.4, 2), (5.2, 1.6, 4.4, 5.9, 2)], graph) + lit(R, [(5.2, 1.4, 4.2, 5.6, 2)], graph) + crossed(-.1, 11.5, -1.8, oak)
    b += lane((-1.0, -11.9), (18.0, -12.4), "mesh", "#33403a", None, ("#d9d9d4", .45), 2.0, 2.6) + [on(((-1.0, -11.9), (18.0, -12.4)), 0, 19.0, .5, 1.95, "#3a5a48", out=.0, near=-.03)]
    sep("914404175", "Dom z drewnianym podcieniem, ul. Bukowa 8", "a white house under dark tiles whose slope runs on over a terrace on braced posts of light timber; fourteen solar panels lie on the left half of the roof; the garden stands behind a dark green screen on a white base. The right half is hidden by a pine and guessed.",
        [23.0351383, 53.8520811], 16.3, 10.4, colors(lily, graph, graph, "#b0aca4"), 2.95, b, cap=[.2, 16.0, .2, 10.1], seen="the left half towards Turystyczna")
    # 12A
    chalk, dove, iron = "#e4e4e1", "#8b8e91", "#3a3f44"
    F, L, R = wall(20.1), left(10.6), side(20.1, 10.9)
    b = hips(0, 20.1, 0, 10.75, 3.35, 6.9, iron, over=.9) + [slab(5.3, 18.9, 10.7, 14.2, 2.9, 3.35, chalk), slab(5.0, 19.2, 10.75, 14.6, 3.35, 3.5, iron), slab(-.85, 20.95, -.92, -.8, 2.95, 3.25, "#2b2f33")]
    b += [on(F, 0, 13.1, 2.2, 3.0, dove, out=.014), on(F, 9.6, 13.1, 0, 2.21, dove, out=.014), on(F, 5.0, 6.6, .2, 2.21, dove, out=.014)] + lit(F, [(2.0, 1.6, .85, 2.15, 2), (5.8, 1.6, .85, 2.15, 2), (10.2, 1.05, .4, 2.15, 1), (13.7, 1.0, .4, 2.15, 1), (16.8, 2.2, .4, 2.15, 2)], iron, glass="#4d5a63")
    b += lit(R, [(3.0, 1.6, .85, 2.15, 2), (7.6, 1.2, .85, 2.15, 1)], iron) + lit(L, [(3.2, 1.6, .85, 2.15, 2), (7.4, 2.2, .3, 2.15, 2)], iron) + pipes([(20.05, -.08), (.05, -.08)], 3.2, dove) + joints(((-.85, -.9), (20.95, -.9)), .1, 21.7, (3.42,), "#2b2f33")
    b += lane((-3.0, -6.6), (23.5, -7.4), "pales", "#9a5238", None, ("#aaa69e", .3), 1.65, 2.5) + [q for k in range(9) for q in clump(13.0 + 1.35 * k, -8.6 - .04 * k, 1.7, 1.0, "#8fa5a0", "#a5b3a0")]
    sep("914404174", "Długi parterowy dom pod czterospadowym dachem, ul. Bukowa 12A", "a long new bungalow of white and grey panels of plaster under a low hipped roof of dark flat tiles with deep eaves; dark windows with roller cases; along Turystyczna a close fence of russet pales with tufts of blue lyme grass before it.",
        [23.0364334, 53.8524547], 20.1, 14.2, colors(chalk, iron, iron, "#a5a39e"), 3.0, b, cap=[.2, 19.9, .2, 10.4], low=[(-1, 5.28, 10.62, 15, 0), (18.92, 21, 10.92, 15, 0)], seen="the front towards Turystyczna")


def crossed(t0, t1, d, color, y=.05, high=.95):
    """A low timber rail between the posts of a terrace: two level boards and upright laths."""
    n = round((t1 - t0) / .32)
    return [slab(t0, t1, d - .04, d + .04, y + v, y + v + .08, color) for v in (.1, high - .1)] + [slab(t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * k / n + .06, d - .02, d + .02, y + .1, y + high - .1, color) for k in range(n)]


DATES.update({
    "440042705": (2005, 2011, "house with a gable balcony over the entrance and trims of small brown stone"),
    "440042659": (2005, 2011, "low house of two hipped wings around a paved court"),
    "440042660": (2005, 2011, "low house under a wide hipped roof with a flat-topped dormer"),
    "440042790": (2004, 2010, "house under a pyramid roof with three balcony dormers"),
    "440042760": (2008, 2014, "house still in bare blocks in July 2012, with a pillared porch"),
    "440042771": (2005, 2011, "yellow house with its gable to the street and a bay with a loggia"),
})


def debowa(street):
    """The odd side of Dębowa, a sandy street of new houses, where the pictures are of July 2012."""
    sep = houses(street("ulica Dębowa", "2012-07"))
    # 1
    pale, tile, flint, oak = "#e3dfb4", "#a04a3a", "#7d532f", "#6d3f26"
    stones = ("#8a5e36", "#6b4527", "#94683e", "#5f3f28")
    F, P, G, L, R = wall(9.7), wall(3.3, 1.3, 6.25), wall(3.4, 1.2, 9.7), left(7.5), ((13.1, 1.2), (13.1, 10.7))
    b = gapped(saddle(0, 9.7, 0, 5.2, 10.4, 4.95, 9.45, 5.1, 3.6, pale, tile, .85, (.95, .45)), 3.1, 6.45, 2.2) + saddle(9.7, 13.1, 1.2, 6.2, 10.7, 3.9, 7.95, 4.2, 3.6, pale, tile, .7, (0, .75)) + gablet(3.2, 6.35, -.02, 5.0, 3.6, 6.7, 8.05, pale, tile, over=1.0, out=.9)
    b += [slab(6.25, 9.7, 0, 1.3, 2.78, 3.65, pale), slab(6.2, 9.72, -.1, 1.35, 0, .3, "#8f4a38"), slab(6.2, 10.0, -.45, -.1, 0, .16, "#8f4a38")]
    for line, s0, s1, y0, y1 in ((F, .62, 2.62, 1.12, 2.85), (F, 3.78, 5.85, 1.08, 2.93), (F, 4.05, 5.62, 3.5, 6.1), (P, .02, 3.28, .3, 2.78), (G, .5, 3.35, 0, 2.55), (F, 0, .35, 0, 4.0), (R, 0, .3, 0, 3.9)):
        b += rubble(line, s0, s1, y0, y1, flint, stones, size=.26, out=.022)
    b += [on(F, 6.2, 6.34, .3, 2.85, flint, out=.03), on(F, 9.4, 9.7, .3, 3.0, flint, out=.03, pattern="brick"), on(F, 6.2, 9.7, 2.72, 3.0, flint, out=.035, pattern="brick"), on(R, 3.5, 7.5, 0, .5, flint, out=.02, pattern="brick"), on(F, 0, 6.2, 0, .5, flint, out=.024, pattern="brick")]
    b += lit(F, [(1.65, 1.47, 1.3, 2.6, 3), (4.15, .62, 1.25, 2.55, 1), (5.33, .65, 1.25, 2.55, 1), (4.83, 1.11, 3.62, 5.8, 1)], oak, out=.05, glass="#8d9aa3") + leaf(P, 1.38, .9, .3, 2.3, oak, "#4f2e1e", ((.35, .6, .3, .9),)) + lit(P, [(2.65, .5, .85, 2.25, 1)], oak, out=.05) + gate_panel(G, .8, 3.05, 2.2, "#7a4527", "#5d331c")
    b += [slab(3.3, 6.3, -.75, 0, 3.4, 3.6, flint, top=tile)] + lit(R, [(4.2, 1.05, 3.7, 5.2, 2), (5.5, .95, 3.7, 5.2, 2), (3.7, .9, 1.3, 2.85, 1), (5.5, .8, 1.3, 2.85, 1)], oak, case=flint, wide=.16) + lit(L, [(2.0, 1.4, 1.2, 2.5, 2), (5.2, 1.2, 1.2, 2.5, 2), (2.2, 1.2, 5.6, 7.0, 2)], oak)
    b += skylight(7.8, 1.3, (0, 4.95), (5.2, 9.45), "#c4ced2") + skylight(11.7, 2.0, (1.2, 3.9), (6.2, 7.95), "#8d989c") + stack(11.0, 6.4, 7.4, 9.3, "#8a4234", 1.2, .7, pattern="brick") + pipes([(.05, -.08), (6.2, -.1), (13.05, 1.1)], 4.2, "#4a3028") + posts((.3, 3.0), 10.3, 0, 4.9, oak, .2)
    iron = "#23262a"
    b += [q for p, z in (((-7.8, -8.4), (1.0, -8.6)), ((3.4, -8.8), (6.6, -9.0))) for q in lane(p, z, "iron", iron, "#8a3b34", ("#94473a", .4), 1.45, 3.0, "#8f4a40", wide=.45) + bow_top(p, z, iron)] + gate((6.9, -9.0), (9.0, -9.1), 1.5, iron) + gate((9.0, -9.1), (11.1, -9.2), 1.5, iron) + lane((11.4, -9.2), (14.6, -9.3), "iron", iron, "#8a3b34", ("#94473a", .4), 1.45, 3.0, "#8f4a40", wide=.45)
    b += gate((1.5, -8.65), (3.0, -8.75), 1.5, iron) + [pitch(.7, 2.0, 2.25, 3.2, -9.6, -7.8, tile, .12), pitch(2.25, 3.2, 3.8, 2.0, -9.6, -7.8, tile, .12)] + [slab(t, t + .45, -9.0, -8.4, 0, 2.25, "#8a3b34", pattern="brick") for t in (1.0, 3.05)] + thujas((14.0, -7.5), (14.2, 9.5), 14, .85, 1.75) + [slab(8.0, 13.4, -8.9, 1.2, 0, .05, "#a9adb2")] + clump(1.8, -2.0, 1.4, 1.0, "#b5a83c", "#a59a35")
    sep("440042705", "Dom w obwódkach z kamyków, ul. Dębowa 1", "a pale yellow house under red tiles with bands of small brown stone round every window, the porch and the garage: a tall balcony door under a broad gable in the middle, a deep porch beside it, a lower garage wing on the right; iron pales with bowed tops between red brick piers and a wicket under its own tiled roof.",
        [23.0329444, 53.8525830], 13.1, 10.7, colors(pale, tile, oak, "#8f8272", chimney="#8a4234"), 3.62, b, cap=[.3, 9.4, 1.5, 7.3], low=[(-1, 3.18, 7.52, 12, 0), (9.72, 14, -1, 1.18, 0), (6.25, 9.7, -1, 1.28, 0)], seen="the front and the right gable")
    # 3
    milk, rust, russet = "#e6ddca", "#a14f42", "#6f3528"
    F, S, M, R, L = wall(6.25), ((6.25, 0), (6.25, 9.3)), wall(7.7, 9.3, 6.25), ((13.95, 9.3), (13.95, 22.0)), ((0, 9.5), (0, 0))
    b = hipblocks(0, 6.25, 0, 15.0, 3.45, 6.2, rust, .75) + hips(1.1, 13.95, 9.35, 21.9, 3.45, 8.75, rust, over=.75)
    b += lit(F, [(3.24, .68, .97, 2.17, 1), (4.36, .68, .97, 2.17, 1)], russet) + lit(M, [(.95, .68, 1.15, 2.2, 1), (6.25, .85, .95, 2.3, 1)], russet) + leaf(M, 3.3, 1.35, .1, 2.15, "#6a3026", russet, ((.35, .65, .3, .85),)) + leaf(S, 8.9, .85, .05, 2.0, "#7d3f30", russet) + gate_panel(S, 1.35, 5.6, 2.15, "#ecebe7", "#c9c7c2")
    b += lit(R, [(2.0, 1.2, .8, 2.3, 2), (4.85, 1.45, .75, 2.3, 2), (9.0, 2.6, .2, 2.3, 3)], russet) + lit(L, [(3.0, 1.0, .97, 2.2, 1), (6.6, 1.0, .97, 2.2, 1)], russet) + lit(((1.1, 19.9), (1.1, 9.5)), [(3.0, 1.4, .95, 2.3, 2), (7.2, 1.4, .95, 2.3, 2)], russet) + foot((F, S, M, R, L), .3, "#b05a4a", .02)
    b += stack(8.2, 14.0, 7.4, 9.2, "#a04a38", .75, .6) + stack(10.9, 15.4, 4.6, 8.4, "#a04a38", .8, .6) + dish(10.6, 14.9, 8.7, .35) + [lying(4.0, 5.4, 4.8, 4.74, 3.9, 4.8, "#4a5358", lift=.17)] + skylight(7.4, 11.0, (9.35, 3.45), (15.6, 8.75), "#4a5358") + skylight(9.9, 11.3, (9.35, 3.45), (15.6, 8.75), "#4a5358") + [slab(6.3, 11.2, 7.9, 9.3, 0, .1, "#b0583f")] + trellis(wall(1.0, 8.0, 10.2), 0, 1.0, .1, 2.2, .2, "#a5503a")
    b += pipes([(6.3, -.08), (13.98, 9.22)], 3.3, "#4a2f28") + [slab(6.3, 17.0, -4.0, 7.9, 0, .05, "#b5b5b0")]
    field, wood = ("#a9a59a", "#c0bbae", "#8f8c84", "#b5ab98"), "#8a372b"
    b += lane((-8.0, -5.6), (9.6, -5.6), "pales", wood, "#a9a59a", ("#a9a59a", .5), 1.35, 3.5, "#c9c6bd", stone=field, wide=.6) + gate((10.0, -5.6), (15.0, -5.6), 1.35, wood, fill="panel") + joints(((10.0, -5.6), (15.0, -5.6)), 0, 5.0, (), wood) + lane((15.4, -5.6), (21.5, -5.6), "pales", wood, "#a9a59a", ("#a9a59a", .5), 1.35, 3.4, "#c9c6bd", stone=field, wide=.6)
    b += [on(((10.0, -5.6), (15.0, -5.6)), .2 * k + .1, .2 * k + .125, .15, 1.3, "#5f241c", out=.02) for k in range(24)] + spruce(12.6, 7.8, 1.0, 1.7, "#6a8a78") + clump(10.6, 6.6, 1.8, .7, "#6f7f3a", "#8a8a44")
    sep("440042659", "Dom w kształcie litery L przy brukowanym dziedzińcu, ul. Dębowa 3", "a low cream house of two hipped wings under rust-red tiles set round a paved court: the garage opens sideways into it, the door stands behind a red lattice in the corner; narrow windows in red-brown frames; a fence of rounded red-brown pales between thick piers of grey field stone.",
        [23.0330645, 53.8524029], 14.0, 22.0, colors(milk, rust, russet, "#b0583f", chimney="#a04a38"), 3.3, b, cap=[1.4, 13.6, 9.8, 19.6], low=[(6.27, 15, -1, 9.28, 0), (-1, 1.08, 9.52, 23, 0), (-1, 8.38, 19.95, 23, 0)], seen="the front, the court and the gable end towards number 5")
    # 5
    blush, umber, plum = "#e6d9ce", "#4d3f39", "#5a1f22"
    F, N, M, L, R = wall(6.6), wall(4.0, 3.5, 6.55), wall(5.8, 2, 10.5), left(15.3), ((16.3, 2), (16.3, 13.1))
    b = hipblocks(0, 6.6, 0, 15.3, 3.85, 5.8, umber, .95) + hips(0, 16.3, 2.0, 13.2, 3.85, 7.15, umber, over=.95) + [slab(6.5, 10.6, 2.0, 3.5, 2.75, 3.5, blush), slab(6.5, 10.6, 1.6, 3.5, 0, .28, "#8a3f34"), slab(6.6, 10.5, 1.2, 1.6, 0, .14, "#8a3f34")]
    b += gate_panel(F, 1.3, 5.45, 2.25, plum, "#451619") + lit(N, [(.72, .55, .95, 2.35, 1), (3.12, .55, .95, 2.35, 1)], umber) + leaf(N, 1.95, 1.0, .28, 2.35, "#7a2a22", umber) + lit(M, [(2.85, .9, .85, 2.35, 1), (4.25, .95, .85, 2.35, 1)], plum, sill="#5a3a34") + lit(L, [(3.0, .7, 1.2, 2.2, 1), (6.4, 1.2, 1.0, 2.35, 2), (11.0, 1.2, 1.0, 2.35, 2)], plum) + lit(R, [(2.6, 1.2, .95, 2.35, 2), (7.2, 1.8, .3, 2.35, 2)], plum)
    b += [slab(7.9, 10.3, 3.3, 6.9, 4.2, 6.1, "#d9c9b0"), tent([(7.5, 2.9), (10.7, 2.9), (10.7, 7.4), (7.5, 7.4)], [(9.1, 4.4), (9.1, 7.0)], 6.05, 6.9, umber)] + lit(wall(2.4, 3.3, 7.9), [(1.2, 1.7, 4.75, 5.95, 3)], umber, glass="#5d6d75") + stack(12.9, 4.8, 5.2, 6.5, "#4a3a36", 1.1, .8) + skylight(11.2, 5.2, (2, 3.85), (7.6, 7.15), "#c4ced2") + skylight(3.3, 1.6, (0, 3.85), (3.3, 5.8), "#aeb9bd")
    sandst, slat = ("#c9b083", "#d9c49a", "#b89c6e", "#cdb78f"), "#46302a"
    b += pipes([(6.6, -.1), (16.28, 1.9)], 3.5, umber) + pots(7.0, 7.5, 3.2, .28, 1, "#7a8a4a") + pots(9.6, 10.1, 3.2, .28, 1, "#7a8a4a")
    b += blocky(((6.0, -6.0), (9.0, -5.95)), 1.25, .85, slat, sandst) + blocky(((10.7, -5.9), (19.0, -5.6)), 1.25, .85, slat, sandst) + blocky(((-5.4, -6.9), (-2.2, -6.75)), 1.25, .85, slat, sandst) + [on(((-1.7, -6.7), (5.7, -6.1)), .19 * k, .19 * k + .16, .1, 1.3, slat, out=.02, near=-.02) for k in range(39)] + [on(((9.25, -5.95), (10.45, -5.9)), .2 * k, .2 * k + .17, .1, 1.35, slat, out=.02, near=-.02) for k in range(6)]
    sep("440042660", "Szeroki niski dom z płaską lukarną, ul. Dębowa 5", "a low blush-coloured house under a wide hipped roof of dark brown tiles: a plum-coloured garage door in the wing on the left, a recessed entrance between two narrow windows, a dormer with three lights under its own hipped cap, a dark chimney; piers and base of buff split stone with broad dark boards between them.",
        [23.0332460, 53.8521895], 16.3, 15.3, colors(blush, umber, plum, "#a59a90", chimney="#4a3a36"), 3.5, b, cap=[.3, 16.0, 3.7, 9.0], low=[(6.57, 10.5, -1, 3.48, 0), (10.48, 17, -1, 1.98, 0), (6.62, 17, 13.12, 16, 0), (6.62, 10.58, 9.3, 16, 3.4)], seen="the front")
    # 7
    egg, ochre, honey, soot, bean = "#e5dbb9", "#d9a355", "#d3ad6c", "#4a3e3c", "#4b2f24"
    F, E, L, R, B = wall(4.0), wall(7.25, .8, 4.0), left(12.1), ((11.25, .8), (11.25, 9.9)), ((7.9, 12.1), (0, 12.1))
    b = hipcut(0, 11.3, .1, 12.0, 3.85, 8.8, soot, over=.85, cuts=(("front", 4.75, 8.1, 1.7), ("right", 4.2, 7.55, 1.6), ("back", 4.4, 7.7, 1.6)))
    b += gablet(4.8, 8.05, .78, 5.0, 2.9, 5.6, 7.2, ochre, soot, over=.8, out=.75) + flank(((11.27, 0), (11.27, 12)), 4.25, 7.5, 4.0, 2.9, 5.5, 7.0, ochre, soot, over=.8, out=.75) + rear(4.45, 7.65, 7.5, 12.12, 2.9, 5.5, 7.0, ochre, soot, over=.8, out=.75)
    b += [on(E, .78, 4.05, 0, 3.0, ochre, out=.012), on(R, 3.45, 6.7, 0, 3.0, ochre, out=.012), on(B, .25, 3.45, 0, 3.0, ochre, out=.012)] + [on(q, 0, n, 0, .85, "#dcb67c", out=.024) for q, n in ((F, 4.0), (E, 7.25), (R, 9.1), (L, 12.1), (B, 7.9))] + [on(E, 0, 7.25, .85, .93, honey, out=.05), on(R, 0, 9.1, .85, .93, honey, out=.05)]
    b += arched(E, 2.4, 1.3, 3.35, 5.35, bean, "#5d666c", 2, .45) + arched(((11.27, .8), (11.27, 9.9)), 5.1, 1.0, 3.3, 5.2, bean, "#5d666c", 2, .4) + arched(((7.9, 12.14), (0, 12.14)), 1.9, 1.0, 3.3, 5.2, bean, "#5d666c", 2, .4)
    b += [slab(5.0, 7.75, -.35, .8, 2.95, 3.3, honey), slab(11.25, 12.35, 4.5, 7.3, 2.95, 3.25, honey), slab(4.6, 7.5, 12.1, 13.2, 2.95, 3.25, honey)] + basketline(((5.05, -.3), (7.7, -.3)), 3.3, bean) + basketline(((12.3, 4.55), (12.3, 7.25)), 3.25, bean) + basketline(((7.45, 13.15), (4.65, 13.15)), 3.25, bean)
    b += [on(F, .55, 3.35, .05, 2.45, honey, out=.035)] + gate_panel(F, .8, 3.1, 2.25, plum, "#451619") + ringed(E, .5, 1.7, .42, honey, bean) + leaf(E, 2.35, 1.2, .1, 2.25, "#8f2f28", "#6a231e", ((.15, .42, .55, .9),)) + lit(E, [(5.4, 1.3, 1.0, 2.35, 3)], bean, case=honey, wide=.14) + lit(R, [(4.5, .55, 1.4, 2.6, 1), (5.7, .6, 1.4, 2.6, 1)], bean, case=honey, wide=.12) + lit(B, [(1.95, 1.6, .15, 2.5, 2), (5.6, .95, 1.3, 2.6, 1)], bean, case=honey, wide=.1) + lit(L, [(3.0, 1.2, 1.1, 2.4, 2), (7.4, 1.2, 1.1, 2.4, 2)], bean)
    b += stack(3.0, 5.4, 6.6, 8.6, "#a04c34", 1.2, .7, pattern="brick") + dish(8.2, .1, 6.0, .4) + pipes([(.05, -.08), (4.0, .7), (11.3, .7)], 3.4, bean)
    b += [slab(7.9, 11.27, 9.9, 12.1, 2.55, 3.8, egg), slab(7.9, 8.3, 9.9, 10.3, 0, 2.6, honey), slab(10.7, 11.27, 11.5, 12.1, 0, 2.6, honey), slab(7.9, 11.6, 9.9, 12.8, 0, .2, "#a5503f")]
    p = "#a8694a"
    b += [q for a, z in ((5.0, 6.9), (9.0, 11.2), (11.6, 14.4), (14.8, 17.6)) for q in [slab(a, z, -4.72, -4.5, 0, 1.5, "#ddb878"), cap((a, z, -4.72, -4.5), 1.5, .08, "#8a8c90", .05)]] + [q for t in (4.55, 6.9, 8.6, 11.2, 14.4, 17.6) for q in (slab(t, t + .42, -4.83, -4.39, 0, 1.68, p, pattern="brick"), cap((t, t + .42, -4.83, -4.39), 1.68, .12, "#8a8c90", .06))] + gate((7.35, -4.6), (8.55, -4.6), 1.5, "#2b2624") + gate((-.6, -4.6), (4.5, -4.6), 1.65, "#2b2624")
    b += [q for t in (12.9, 16.1) for q in ringed(((t - 1, -4.74), (t + 1, -4.74)), 1.0, .95, .42, p, "#6a7a48")]
    sep("440042790", "Dom z trzema balkonami pod namiotowym dachem, ul. Dębowa 7", "a cream and ochre house under a pyramid of dark tiles: on three sides a broad ochre gable rises through the eave with an arched door and an iron balcony that bellies outward; a round window beside the red door, an arcaded terrace cut into the far corner; a plastered garden wall with brick-ringed openings and a wrought gate.",
        [23.0333977, 53.8520175], 11.3, 12.1, colors(egg, soot, bean, "#dcb67c", chimney="#a04c34"), 3.0, b, cap=[.3, 10.9, 1.1, 9.6], low=[(4.0, 12, -1, .78, 0), (7.92, 12, 9.92, 13, 0)], seen="the front, the wall towards Bukowa and the garden side")


def bow_top(p0, p1, color, high=1.45, gap=3.0):
    """A rail that rises in a flat bow over each field of an iron fence."""
    long = ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    n = max(1, round(long / gap))
    w = long / n
    return [face((p0, p1), [(w * k + w * a / 6, high + .22 * a * (6 - a) / 9), (w * k + w * (a + 1) / 6, high + .22 * (a + 1) * (5 - a) / 9), (w * k + w * (a + 1) / 6, high + .22 * (a + 1) * (5 - a) / 9 + .05), (w * k + w * a / 6, high + .22 * a * (6 - a) / 9 + .05)], color, out=.02, near=-.02) for k in range(n) for a in range(6)]


def basketline(line, y, color, high=1.0, swell=.14):
    """An iron balustrade on a line of any bearing whose bars belly outward at the foot."""
    long = ((line[1][0] - line[0][0]) ** 2 + (line[1][1] - line[0][1]) ** 2) ** .5
    n = round(long / .17)
    b = [on(line, 0, long, y + high - .05, y + high, color, out=.03, near=-.03), on(line, 0, long, y + .06, y + .1, color, out=swell, near=-.03)]
    for k in range(n + 1):
        s = long * k / n
        b += [on(line, s - .012, s + .012, y + .1, y + .5, color, out=swell, near=swell - .024), on(line, s - .012, s + .012, y + .5, y + high - .05, color, out=.012, near=-.012), on(line, s - .012, s + .012, y + .48, y + .52, color, out=swell, near=0)]
    return b


def ringed(line, s, y, r, rim, pane):
    """A round opening in a broad ring."""
    disc = lambda q: [(round(s + q * cos(pi * a / 8), 3), round(y + q * sin(pi * a / 8), 3)) for a in range(16)]  # noqa: E731
    return [face(line, disc(r), rim, out=.05), face(line, disc(r * .7), pane, out=.065)]


def blocky(line, high, low, board, stones):
    """A fence of split stone: a base and piers of rough blocks with broad level boards set between them."""
    long = ((line[1][0] - line[0][0]) ** 2 + (line[1][1] - line[0][1]) ** 2) ** .5
    n = max(1, round(long / 2.9))
    b = [on(line, 0, long, 0, low, stones[0], out=.12, near=-.12), on(line, 0, long, low, low + .06, "#ddcfae", out=.16, near=-.16)] + rubble(line, .02, long - .02, 0, low - .02, stones[2], stones, size=.32, out=.13)[1:]
    for k in range(n + 1):
        s = long * k / n
        b += [on(line, s - .24, s + .24, 0, high + .1, stones[0], out=.24, near=-.24), on(line, s - .3, s + .3, high + .1, high + .19, "#ddcfae", out=.3, near=-.3)] + rubble(line, s - .23, s + .23, 0, high + .08, stones[2], stones, size=.3, out=.25)[1:]
    return b + [on(line, 0, long, low + .12 + .24 * k, low + .32 + .24 * k, board, out=.03, near=-.03) for k in range(max(1, int((high - low) / .24)))]


def klonowa(street):
    """The two houses of Klonowa that the car of July 2012 passed closely."""
    sep = houses(street("ulica Klonowa", "2012-07"))
    # 2
    raw, slate, walnut, cane = "#c9c9c4", "#4a4c50", "#5a3626", "#c4a050"
    F, G, L, R = wall(9.9, 2.3), wall(5.4, 1.75, 9.9), ((0, 12.8), (0, 2.3)), ((15.3, 1.75), (15.3, 9.3))
    b = saddle(0, 9.9, 2.3, 8.2, 12.8, 4.75, 8.8, 5.05, 2.9, raw, slate, .95, (.95, .4)) + saddle(9.9, 15.3, 1.75, 5.0, 9.3, 3.15, 5.85, 2.95, 2.4, raw, slate, .7, (0, .8)) + [slab(9.9, 15.3, 1.75, 9.3, 2.4, 2.95, raw)]
    b += gablet(5.2, 10.2, .35, 3.6, 2.62, 2.8, 4.3, raw, slate, over=.3, out=.4) + [q for t in (6.4, 8.9) for q in rounds_(t, .75, .16, .1, 2.7, "#dfe0de")] + [slab(5.0, 9.4, .4, 2.3, 0, .12, "#a9a69f"), slab(5.9, 9.4, .55, .8, 2.55, 2.72, raw)]
    b += [body([(3.15, 5.2), (5.6, 5.2), (4.35, 6.2)], 3.3, 6.0, "#8fa0a8"), pitch(2.7, 4.95, 4.35, 6.3, 2.9, 6.6, slate, .12), pitch(4.35, 6.3, 6.0, 4.95, 2.9, 6.6, slate, .12)]
    b += lit(F, [(3.28, 1.34, .85, 2.45, 2), (5.85, 1.1, .85, 2.45, 2), (9.35, .7, 1.65, 2.45, 1)], walnut, glass="#c9bfae") + leaf(F, 7.75, 1.05, .1, 2.15, "#8a5a38", walnut) + gate_panel(G, 1.45, 4.2, 2.1, "#6d3b26", "#532b1b") + lit(R, [(1.55, .7, 1.15, 1.95, 1), (4.05, .7, 1.15, 1.95, 1)], walnut) + lit(L, [(3.0, 1.4, .9, 2.4, 2), (7.6, 1.8, .2, 2.4, 2), (4.0, 1.0, 5.2, 6.6, 1), (6.6, 1.0, 5.2, 6.6, 1)], walnut)
    b += [q for line, n, y in ((F, 9.9, 2.9), (G, 5.4, 2.4), (L, 10.5, 2.9), (R, 7.5, 2.4)) for q in blockwork(line, .02, n - .02, 0, y, "#b0b0ab")] + [on(F, 0, 9.9, 2.55, 2.85, "#a5a5a0", out=.02), on(G, 0, 5.4, 2.15, 2.4, "#a5a5a0", out=.02)]
    b += stack(4.3, 6.6, 7.4, 9.3, cane, .95, .7, pattern="brick") + stack(6.4, 7.8, 8.2, 9.2, cane, .8, .6, pattern="brick") + skylight(2.2, 3.4, (2.3, 4.75), (8.2, 8.8), "#b9c4c8") + pipes([(.05, 2.2), (15.25, 1.65)], 2.9, walnut)
    iron, brick = "#26292c", "#7d3f34"
    b += [q for p, z in (((-7.5, -4.7), (4.2, -4.7)),) for q in lane(p, z, "iron", iron, brick, ("#8a4a3c", .35), 1.3, 2.9, "#8a4a3c", wide=.42) + bow_top(p, z, iron, 1.3, 2.9)] + gate((4.5, -4.7), (8.3, -4.7), 1.35, iron) + gate((9.0, -4.7), (15.0, -4.7), 1.4, iron) + [slab(8.45, 8.87, -4.9, -4.5, 0, 1.5, brick, pattern="brick"), slab(15.1, 15.5, -4.9, -4.5, 0, 1.5, brick, pattern="brick"), slab(7.0, 8.0, -4.6, .4, 0, .05, "#c9c5bd"), slab(10.8, 14.4, -4.6, 1.75, 0, .05, "#b5aa94")]
    sep("440042760", "Dom z porankiem na kolumnach, jeszcze bez tynku, ul. Klonowa 2".replace("porankiem", "gankiem"), "a house still in bare grey blocks in July 2012, under a finished roof of dark tiles: a gabled porch on two round pillars, a small three-cornered dormer above it, a lower garage wing with a russet door, chimneys of yellow brick; iron pales with bowed tops between brick piers.",
        [23.0338841, 53.8528815], 15.3, 12.8, colors(raw, slate, walnut, "#a5a5a0", chimney=cane), 2.4, b, cap=[.3, 9.6, 2.6, 12.5], low=[(-1, 9.88, -1, 2.28, 0), (9.88, 16, -1, 1.73, 0), (9.92, 16, 9.32, 14, 0)], seen="the front and the right gable")
    b = None
    # 5
    straw, cocoa, brick2, dark = "#d9b765", "#4c3836", "#7a3a32", "#3d2b24"
    F, L, R = wall(9.4), left(10.5), side(9.4, 10.5)
    b = gabled(9.4, 10.5, (5.95, 5.95), (4.7, 9.85), straw, cocoa, base=4.7, over=1.35, out=.95, back=.9)
    b += [slab(9.4, 11.7, 2.4, 5.4, 1.45, 5.3, straw), slab(9.4, 11.7, 2.4, 5.4, 0, 1.45, brick2, pattern="brick")] + flank(((11.7, 0), (11.7, 10)), 2.4, 5.4, 4.0, 5.2, 6.4, 7.75, straw, cocoa, over=.75, out=.8) + [slab(11.69, 11.74, 2.7, 5.1, 5.4, 6.9, "#4a3c34")] + grid(((11.75, 2.45), (11.75, 5.35)), 0, 2.9, 5.0, 1.0, "boards", "#7a5a3a") + [q for d in (3.0, 3.9, 4.8) for q in clump(11.95, d, .6, .4, "#c4402c", "#7a9a48", base=5.9)]
    b += [on(q, 0, n, .13, 1.5, brick2, out=.04, pattern="brick") for q, n in ((F, 9.4), (L, 10.5), (R, 10.5))] + lit(F, [(3.24, 1.45, 5.78, 7.0, 2), (5.73, .8, 5.8, 7.0, 1), (5.69, .82, 2.85, 4.3, 1)], dark, sill=dark) + lit(F, [(2.45, 1.4, 2.7, 4.3, 2), (3.5, .75, 2.05, 4.3, 1)], dark) + [on(F, 1.35, 3.85, .05, 1.42, "#3a2b28", out=.055)] + lit(L, [(8.0, 1.23, 2.95, 4.28, 2), (4.6, 1.15, 2.95, 4.28, 2)], dark) + lit(L, [(6.6, .4, .6, 1.35, 1)], WHITE)
    b += [slab(.2, 5.0, -1.1, 0, 1.75, 1.95, "#b59a78")] + basketline(((.25, -1.05), (4.95, -1.05)), 1.95, "#6a4a34", .85) + grid(((.25, 0), (.25, -1.05)), 0, 1.05, 1.95, .85, "iron", "#6a4a34") + grid(((4.95, -1.05), (4.95, 0)), 0, 1.05, 1.95, .85, "iron", "#6a4a34") + pots(.6, 2.4, -.95, 2.4, 3, "#b8403c") + clump(4.6, -.9, .7, 1.4, "#7a9a48", base=2.0)
    b += lit(((11.73, 2.4), (11.73, 5.4)), [(1.5, 1.0, 2.9, 4.4, 2)], dark) + leaf(wall(2.3, 2.38, 9.4), 1.5, .95, 1.5, 3.6, "#5a3424", dark) + [slab(9.4, 11.7, .9, 2.4, 1.3, 1.48, "#8a5a40"), sheet(9.4, 11.9, -.9, 2.4, 3.0, 5.2, "#4a3a38", over=0, thick=.1)] + posts((9.6, 11.6), -.75, 0, 3.0, dark, .12) + steps(9.7, 11.5, -1.3, .9, 1.4, 8, "#a5754f", dark)
    b += stack(4.9, 6.0, 9.2, 10.6, "#c4a050", .8, .6, pattern="brick") + dish(5.6, 5.6, 10.2, .4) + [lying(1.0, 6.75, 1.9, 7.5, d, d + .8, "#c4d0d6", lift=.17) for d in (2.6, 7.6)] + pipes([(.02, -.08), (9.38, -.08)], 5.3, dark) + lit(R, [(8.0, 1.2, 2.9, 4.3, 2)], dark)
    b += lane((-7.8, -3.2), (-3.2, -3.2), "iron", "#23262a", "#7d3a34", ("#8a4438", .35), 1.25, 2.4, "#8a4a40", wide=.45) + bow_top((-7.8, -3.2), (-3.2, -3.2), "#23262a", 1.25, 2.4) + gate((-2.9, -3.2), (1.5, -3.2), 1.4, "#23262a") + lane((1.9, -3.2), (7.9, -3.2), "iron", "#23262a", "#7d3a34", ("#8a4438", .35), 1.25, 3.0, "#8a4a40", wide=.45) + bow_top((1.9, -3.2), (7.9, -3.2), "#23262a", 1.25, 3.0) + gate((8.2, -3.2), (10.2, -3.2), 1.4, "#23262a") + [slab(10.4, 11.3, -3.5, -2.9, 0, 1.45, "#7d3a34", pattern="brick"), cap((10.4, 11.3, -3.5, -2.9), 1.45, .14, "#8a4a40", .06)] + gate((11.5, -3.2), (15.4, -3.2), 1.4, "#23262a")
    b += [q for t in (2.9, 3.7, 5.3, 6.4) for q in clump(t, -2.4, .9, 1.0, "#6d8c3c", "#d8a826")] + spruce(11.0, -2.0, .8, 1.7, "#6a8a78")
    sep("440042771", "Żółty dom z loggią w szczycie wykusza, ul. Klonowa 5", "a yellow house on a base of dark red brick, its gable to the street under a deep roof of brown tiles: a balcony with bellied iron bars and boxes of flowers over the way down to the garage; on the right a bay with a boarded loggia in its gable, steps and a slanting glass roof before the door; iron pales with bowed tops between brick piers.",
        [23.0344438, 53.8526977], 9.4, 10.5, colors(straw, cocoa, dark, brick2, chimney="#c4a050"), 4.72, b, cap=[.3, 9.1, .3, 10.2], seen="the front, the left wall and the bay on the right")


def rounds_(t, d, r, y0, y1, color):
    """A round pillar."""
    return [prism([(round(t + r * cos(pi * a / 5), 3), round(d + r * sin(pi * a / 5), 3)) for a in range(10)], y0, y1, color)]


DATES.update({
    "440042675": (2005, 2011, "house with two balcony gables under a hipped roof of dark blue-black tiles"),
    "440042810": (2003, 2010, "pink house with a balcony on two white columns"),
    "440042809": (2003, 2010, "low green house of two hipped wings"),
    "440042735": (2000, 2008, "green twin house with a long dormer over a covered porch"),
    "440042747": (2007, 2013, "house under red sheet tiles, in bare plaster in July 2012"),
})


def grabowa(street):
    """Grabowa as the car of July 2012 found it; the plots that were empty then are left alone."""
    sep = houses(street("ulica Grabowa", "2012-07"))
    # 2
    cream, ink, walnut, brick = "#e2dbc0", "#353b45", "#5a3022", "#6b352e"
    F, P, W, L, R = wall(6.6), wall(3.9, 1.2, 6.6), wall(3.5, 1.5, 10.5), ((0, 8.6), (0, 0)), ((14.0, 1.5), (14.0, 12.1))
    b = villa(0, 9.5, 0, 8.6, 3.55, 6.75, ink, over=.85) + hipcut(3.4, 14.0, 1.3, 12.1, 3.75, 8.4, ink, over=.8, cuts=(("front", 6.75, 10.5, 1.6), ("right", 5.0, 8.6, 1.6), ("back", 6.9, 10.4, 1.6)))
    b += gablet(6.8, 10.45, 1.17, 6.5, 3.0, 6.1, 7.85, cream, ink, over=.75, out=.8) + flank(((14.2, 0), (14.2, 12)), 5.0, 8.6, 4.5, 3.0, 6.1, 7.85, cream, ink, over=.7, out=.7) + rear(6.9, 10.4, 7.0, 12.2, 3.0, 6.1, 7.8, cream, ink, over=.7, out=.7)
    b += gate_panel(F, .9, 5.2, 2.25, "#4a3431", "#38262a", 5) + leaf(P, 1.35, 1.55, .3, 2.4, "#7d331f", walnut, ((.36, .5, .15, .9), (.6, .7, .3, .9))) + lit(P, [(1.5, 1.8, 3.6, 5.75, 2)], walnut, glass="#7d8d96") + deck(6.9, 10.4, .25, 1.2, 3.45, cream, "#2e2a2a") + [slab(6.7, 10.3, -.3, 1.2, 0, .28, "#96503f"), slab(6.9, 9.9, -.7, -.3, 0, .14, "#96503f")] + lit(W, [(1.6, 1.3, .8, 2.45, 2)], walnut, sill=walnut)
    b += lit(((14.2, 5.0), (14.2, 8.6)), [(1.6, 1.2, .7, 2.6, 2), (1.6, 1.15, 4.0, 5.6, 2)], walnut) + lit(L, [(1.45, .55, 1.4, 2.1, 1), (4.15, .65, 1.35, 2.1, 1), (6.35, .65, 1.35, 2.1, 1)], walnut) + foot((F, P, W, L, R), .3, "#8f7a6a", .025)
    b += stack(5.4, 9.0, 5.4, 8.8, brick, .8, .9, pattern="brick") + stack(10.6, 4.6, 7.0, 9.4, brick, .8, .8, pattern="brick") + pipes([(.05, -.08), (10.55, 1.05), (14.05, 1.4)], 3.4, "#4a2f28") + [lying(1.6, 4.76, 2.3, 5.29, 4.2, 5.0, "#aab5b9", lift=.17)]
    b += lane((-5.0, -6.0), (.2, -6.0), "iron", "#26282c", None, None, 1.2, 2.6) + bow_top((-5.0, -6.0), (.2, -6.0), "#26282c", 1.2, 2.6) + gate((.6, -6.0), (3.2, -6.0), 1.35, "#26282c") + gate((3.2, -6.0), (5.8, -6.0), 1.35, "#26282c") + lane((6.2, -6.1), (13.4, -6.4), "iron", "#26282c", None, None, 1.2, 2.6) + bow_top((6.2, -6.1), (13.4, -6.4), "#26282c", 1.2, 2.6) + [slab(.6, 5.7, -5.9, 0, 0, .05, "#b5b0a8")] + logs(-4.4, -1.4, -7.8, 1.1, 9) + cypress(.35, -.8, .7, 1.7, ("#7a9088", "#889c94", "#6a8078")) + cypress(5.9, -.8, .7, 1.7, ("#7a9088", "#889c94", "#6a8078")) + [q for k in range(5) for q in clump(8.0 + 1.3 * k, -4.6, 1.1, .6 + .15 * (k % 2), ("#8f9a4a", "#6d8c44", "#b0573f")[k % 3], "#7a9a4a")]
    sep("440042675", "Kremowy dom z trzema szczytami, ul. Grabowa 2", "a cream house under hipped roofs of blue-black tiles: a wide garage in the low wing on the left, beside it a gable with a balcony over the red-brown door, the same gable again on the right side; dark iron pales with bowed tops, blue junipers at the garage and birch logs stacked by the fence.",
        [23.0348473, 53.8532220], 14.2, 12.2, colors(cream, ink, walnut, "#8f7a6a", chimney=brick), 3.05, b, cap=[3.7, 13.7, 1.8, 8.4], low=[(6.62, 15, -1, 1.18, 0), (-1, 3.38, 8.62, 13, 0)], seen="the front and both sides")
    # 6
    rose, wine, white, oak = "#dcae98", "#93393a", "#e9e6e0", "#6f3a28"
    F, G, L, R = wall(7.8), wall(4.0, 1.85, 7.8), left(11.7), ((11.8, 1.85), (11.8, 9.5))
    b = hipcut(0, 7.8, 0, 11.7, 4.1, 7.75, wine, over=.85, cuts=(("front", 1.75, 6.0, 1.6), ("back", 1.75, 6.0, 1.6))) + hips(4.0, 11.8, 1.85, 9.5, 3.6, 7.15, wine, over=.75) + gablet(1.8, 5.95, -.02, 4.5, 3.0, 5.95, 8.1, rose, wine, over=.7, out=.75) + rear(1.8, 5.95, 7.4, 11.72, 3.0, 5.95, 8.0, rose, wine, over=.7, out=.75)
    b += lit(F, [(2.2, .5, 1.0, 2.5, 1), (5.5, .5, 1.0, 2.5, 1), (2.12, .5, 4.05, 5.6, 1), (5.4, .5, 4.05, 5.6, 1)], white, case=white, wide=.11) + lit(F, [(3.8, 1.45, 3.45, 5.6, 2)], oak, case=white, wide=.12) + leaf(F, 3.9, 1.35, .3, 2.45, "#8a4528", white, ((.1, .42, .3, .9), (.58, .9, .3, .9)))
    b += [slab(2.0, 5.8, -1.15, 0, 3.08, 3.28, white), slab(2.0, 5.8, -1.3, 0, 0, .28, "#a5584a")] + basketline(((2.0, -1.1), (5.8, -1.1)), 3.28, "#4a3a38", .95) + grid(((2.02, 0), (2.02, -1.1)), 0, 1.1, 3.28, .95, "iron", "#4a3a38") + grid(((5.78, -1.1), (5.78, 0)), 0, 1.1, 3.28, .95, "iron", "#4a3a38") + [q for t in (3.05, 4.85) for q in rounds_(t, -.95, .15, .28, 3.08, white)]
    b += [on(G, .72, 3.2, 0, 2.2, white, out=.03), on(G, .85, 3.07, .02, 2.08, "#2c2a2a", out=.05)] + lit(L, [(3.0, 1.2, 1.0, 2.4, 2), (8.0, 1.2, 1.0, 2.4, 2)], white) + lit(R, [(4.0, 1.4, 1.0, 2.4, 2)], white) + lit(((5.95, 11.74), (1.8, 11.74)), [(2.07, 1.5, 3.9, 5.5, 2)], white) + foot((F, G, L, R), .3, "#9a5a4c", .012)
    b += stack(4.9, 4.2, 7.3, 9.0, "#b59a5a", .8, .7, pattern="brick") + pipes([(.05, -.08), (7.75, -.08), (11.75, 1.75)], 3.6, "#5a2f2e") + logs(12.2, 14.6, 5.0, 2.0, 9)
    b += lane((-9.0, -5.0), (-.6, -5.4), "iron", "#25272b", None, ("#a5988c", .2), 1.25, 2.8) + bow_top((-9.0, -5.0), (-.6, -5.4), "#25272b", 1.25, 2.8) + gate((-.3, -5.4), (1.0, -5.5), 1.35, "#25272b") + lane((1.2, -5.5), (9.0, -5.9), "iron", "#25272b", None, ("#a5988c", .2), 1.25, 2.6) + bow_top((1.2, -5.5), (9.0, -5.9), "#25272b", 1.25, 2.6) + gate((9.3, -5.9), (16.2, -6.1), 1.4, "#25272b") + [slab(8.2, 13.4, -5.8, 1.85, 0, .05, "#b07a6c")]
    b += thujas((15.6, -4.6), (15.6, 11.0), 16, .95, 2.4) + [q for k in range(4) for q in spruce(-7.6 + 1.7 * k, -3.6, 1.0, 1.6, "#4a6a44")] + clump(2.2, -3.4, 1.9, .9, "#5d7f3c", "#6d8f48") + clump(5.0, -3.6, 1.7, .7, "#6d8f48", "#c45a6a") + tree(-2.0, -1.8, 2.0, .3, 2.6)
    sep("440042810", "Różowy dom z balkonem na białych kolumnach, ul. Grabowa 6", "a pink house under wine-red sheet tiles: a gable with a balcony door between two slim windows, all in white bands, over an entrance with the same three openings and two round white columns; an open garage in the lower wing on the right; dark iron pales with bowed tops and a hedge of thujas.",
        [23.0350784, 53.8528776], 11.8, 11.7, colors(rose, wine, white, "#9a5a4c", chimney="#b59a5a"), 3.05, b, cap=[.3, 7.5, .3, 11.4], low=[(7.82, 13, -1, 1.83, 0), (7.82, 13, 9.52, 13, 0)], seen="the front")
    # 1
    sage, night, plum, brick = "#c3c79c", "#474749", "#4d1f22", "#a0492f"
    F, M, L, R, P = wall(4.3, 0, 9.1), wall(9.1, 2.9), ((0, 11.5), (0, 2.9)), side(13.4, 15.5), wall(1.1, 5.0, 9.05)
    b = hips(0, 13.4, 2.9, 11.5, 4.2, 7.8, night, over=.8) + hipblocks(7.6, 13.4, 0, 15.5, 4.2, 6.75, night, .8) + [slab(3.3, 8.0, 11.4, 15.5, 4.05, 4.2, sage), sheet(2.6, 8.2, 11.4, 16.0, 5.0, 3.8, night, over=0)]
    b += [slab(9.05, 10.16, -.0, .35, 3.25, 4.22, sage), slab(9.05, 9.4, 0, .35, 0, 3.3, sage), slab(9.05, 9.4, .3, 5.0, 3.3, 4.22, sage), slab(9.05, 10.16, 0, 5.0, 0, .35, "#a9b59a")] + leaf(P, .55, .85, .35, 2.7, "#3a2a26", "#5a4038", ((.3, .7, .2, .9),))
    b += [on(F, 1.86, 3.96, .05, 2.32, plum, out=.05, pattern="timber_upright")] + lit(M, [(3.07, 1.35, 1.35, 2.75, 2), (6.35, 1.3, 1.35, 2.75, 2)], WHITE) + lit(L, [(2.4, 1.3, 1.35, 2.75, 2), (6.0, 1.3, 1.35, 2.75, 2)], WHITE) + lit(R, [(4.0, .9, 1.6, 2.6, 1), (9.0, 1.4, 1.35, 2.75, 2), (12.6, 1.4, 1.35, 2.75, 2)], WHITE) + foot((M, L, R), .55, "#8a6a58") + [on(F, 1.1, 4.3, 0, .55, "#8a6a58", out=.03)] + stack(5.7, 5.3, 6.6, 8.0, brick, .8, .7, pattern="brick") + pipes([(9.05, -.08), (13.4, -.08), (.05, 2.8)], 3.6, "#2f2f31")
    red = "#b05238"
    b += lane((-2.6, -4.6), (10.6, -4.6), "pales", "#4a3830", red, ("#a5776a", .25), 1.25, 3.2, "#b55a42", wide=.5) + gate((10.9, -4.6), (14.6, -4.6), 1.25, "#4a3830", fill="panel") + lane((15.0, -4.6), (20.0, -4.6), "pales", "#4a3830", red, ("#a5776a", .25), 1.25, 2.4, "#b55a42", wide=.5) + thujas((15.6, -2.5), (16.2, 12.0), 13, .9, 2.4) + clump(7.6, 1.0, 1.8, 2.0, "#5d7d68", "#6d8d78") + clump(1.6, -.4, 1.5, .8, "#7a8a3c", "#a59a3c") + clump(4.6, -.6, 1.6, .7, "#a5a83c", "#8a9a40") + pots(9.5, 10.0, .15, .35, 1, "#c4452c")
    sep("440042809", "Zielonkawy parterowy dom z wnękowym gankiem, ul. Grabowa 1", "a low sage-green house of two hipped wings under dark tiles: a plum-coloured garage door beside a porch cut into the corner behind a square pillar, white windows, a brick chimney; close dark pales between piers of orange brick and a row of thujas along the side.",
        [23.0351278, 53.8533083], 13.4, 15.5, colors(sage, night, WHITE, "#8a6a58", chimney=brick), 4.2, b, cap=[.4, 13.0, 3.3, 11.1], low=[(-1, 9.03, -1, 2.88, 0), (9.05, 10.14, -1, 4.98, 0), (-1, 3.28, 11.52, 17, 0)], seen="the front")
    # 5
    mint, pine, copper, cane = "#b9c4a5", "#2f4a3c", "#6a3f28", "#7d6a4c"
    F, U, L, R = wall(13.2), wall(7.8, .28, 2.3), left(9.9), side(13.2, 9.9)
    b = gapped(saddle(0, 13.2, 0, 5.0, 9.9, 4.7, 9.25, 4.75, 3.0, mint, pine, .75, (.75, .5)), 2.05, 10.3, 4.9)
    b += [wedge(2.3, 10.1, .28, 5.0, 3.0, 6.3, 8.9, mint), sheet(2.0, 10.4, -.35, 5.0, 6.25, 9.1, pine, over=0), wedge(2.3, 10.1, 5.0, 9.62, 3.0, 8.9, 6.4, mint), sheet(2.0, 10.4, 5.0, 10.2, 9.1, 6.35, pine, over=0), sheet(1.9, 10.5, -2.35, .3, 2.35, 4.2, pine, over=0)] + [slab(1.95, 10.45, -2.42, -2.32, 2.3, 2.44, "#22362c")]
    b += lit(U, [(2.1, 1.43, 4.42, 5.6, 2), (5.66, 1.4, 4.42, 5.6, 2)], copper) + leaf(F, 4.05, .95, .3, 2.3, "#6d3324", copper) + leaf(F, 8.75, .95, .3, 2.3, "#6d3324", copper) + lit(F, [(5.45, .5, 1.3, 2.15, 1), (7.05, .5, 1.3, 2.15, 1), (2.9, .5, 1.2, 2.15, 1), (9.7, .45, 1.2, 2.15, 1), (1.2, 1.1, 1.0, 2.4, 2), (12.0, 1.1, 1.0, 2.4, 2)], copper) + [slab(2.2, 10.2, -1.9, 0, 0, .28, "#8f9a84")] + [slab(t - .14, t + .14, -1.95, -1.67, .2, 2.5, mint) for t in (2.5, 4.85, 8.45, 9.95)] + grid(((2.65, -1.8), (4.7, -1.8)), 0, 2.05, .28, .9, "iron", "#8a4a2c") + grid(((8.6, -1.8), (9.8, -1.8)), 0, 1.2, .28, .9, "iron", "#4a3a34")
    b += lit(R, [(3.0, 1.3, 1.0, 2.4, 2), (7.0, 1.3, 1.0, 2.4, 2), (3.4, 1.1, 5.0, 6.4, 2), (6.4, 1.1, 5.0, 6.4, 2)], copper) + lit(L, [(3.0, 1.3, 1.0, 2.4, 2), (7.0, 1.3, 1.0, 2.4, 2), (3.4, 1.1, 5.0, 6.4, 2), (6.4, 1.1, 5.0, 6.4, 2)], copper) + foot((F, L, R), .35, "#6a3f34", .02)
    b += stack(2.5, 5.0, 8.8, 10.9, cane, 1.3, .7, pattern="brick") + stack(9.2, 5.0, 8.8, 10.9, cane, 1.1, .7, pattern="brick") + stack(4.6, 5.0, 8.9, 9.7, cane, .9, .6, pattern="brick") + dish(3.2, 4.5, 11.1, .38) + dish(5.3, 4.5, 9.9, .4, color="#8a9088") + pipes([(.05, -.08), (13.15, -.08), (2.35, .15), (10.05, .15)], 4.1, "#2b2523")
    b += logs(-1.6, 8.8, -4.6, .95, 34) + lane((9.0, -4.9), (13.6, -4.9), "iron", "#6f8294", None, None, 1.2, 2.3) + gate((13.9, -4.9), (17.2, -4.9), 1.3, "#6f8294") + tree(11.4, -2.2, 3.2, .4, 4.0, ("#6d8a4c", "#7a9658", "#5f7a40")) + [slab(14.6, 15.0, -4.8, 9.0, 0, .05, "#b0aca4"), slab(16.0, 16.4, -4.8, 9.0, 0, .05, "#b0aca4")]
    sep("440042735", "Zielony bliźniak z długą lukarną, ul. Grabowa 5", "a mint-green double house under a steep roof of dark green sheet tiles: a long dormer with two brown windows reaches almost across the front, below it a broad porch roof on square posts shelters two doors; three brown brick chimneys with dishes; split birch logs piled before the house, bluish iron pales.",
        [23.0354357, 53.8529773], 13.2, 9.9, colors(mint, pine, copper, "#6a3f34", chimney=cane), 3.05, b, cap=[.3, 12.9, .4, 9.5], seen="the front")
    # 7
    plaster, red, umber, brick = "#c5c8c8", "#9c4436", "#6a4028", "#8a3c32"
    a, z = .7, 12.4
    F, G, L, R = wall(z - a, .3, a), wall(3.3, 1.7, -2.6), ((a, 11.0), (a, .3)), ((z, .3), (z, 11.0))
    b = [slab(a, z, .3, 11.0, -.5, 3.6, plaster), slab(-2.6, a, 1.7, 10.4, -.5, 3.0, plaster)] + gapped(saddle(a, z, .3, 5.8, 11.0, 4.1, 8.7, 4.35, 3.55, plaster, red, .8, (.5, .9)), 4.95, 9.15, 2.2) + saddle(-2.6, a, 1.7, 6.0, 10.4, 3.4, 7.0, 3.5, 2.95, plaster, red, .75, (.6, 0))
    b += gablet(5.0, 9.1, .28, 4.5, 3.5, 5.7, 7.1, plaster, red, over=.75, out=.9) + rear(5.0, 9.1, 7.0, 11.02, 3.5, 5.9, 7.2, plaster, red, over=.6, out=.7) + [slab(5.2, 9.0, -.75, .3, 3.1, 3.3, "#b5b2a8")]
    b += gate_panel(G, .5, 2.95, 2.3, "#7a4c2c", "#5f3a20", 5) + lit(F, [(2.1, .62, 1.2, 2.45, 1), (3.15, .69, 1.2, 2.45, 1), (6.05, 1.35, 3.45, 5.8, 2), (10.0, 1.4, 1.0, 2.45, 2)], umber) + leaf(F, 6.1, 1.0, .4, 2.5, "#7a4c2c", umber, ((.55, .85, .3, .85),)) + [on(F, 1.6, 2.6, .05, .5, "#4a4a48", out=.03)] + steps(5.8, 8.8, -1.6, .3, .4, 3, "#a8a59c")
    b += lit(R, [(4.9, 1.45, 3.4, 5.65, 2), (8.0, 1.75, .35, 2.45, 3)], umber) + [prism([(z, 3.4), (z + .8, 4.1), (z + .8, 6.1), (z, 6.8)], 0, 2.75, plaster), prism([(z, 3.2), (z + .95, 3.95), (z + .95, 6.25), (z, 7.0)], 2.75, 3.1, "#a5a49a")] + lit(((z + .8, 4.1), (z + .8, 6.1)), [(1.0, .95, .75, 2.6, 1)], umber) + lit(((z, 3.4), (z + .8, 4.1)), [(.53, .55, .75, 2.6, 1)], umber) + lit(((z + .8, 6.1), (z, 6.8)), [(.53, .55, .75, 2.6, 1)], umber) + [slab(z, z + 2.4, 7.2, 11.4, 0, .3, "#aeaba2"), slab(z, z + 3.0, 10.4, 11.4, 0, .15, "#aeaba2")] + lit(((-2.6, 10.4), (-2.6, 1.7)), [(4.3, 1.1, 4.2, 5.4, 2)], umber)
    b += [face(((z + .75, 0), (z + .75, 12)), [(5.0, 7.75), (6.6, 7.75), (6.6, 7.9), (5.0, 7.9)], red, out=.04, near=-.04), slab(z + .7, z + .8, 5.74, 5.86, 7.8, 8.6, red)] + stack(8.6, 6.2, 8.0, 10.2, brick, 1.6, .8, pattern="brick") + dish(9.9, 6.0, 9.6, .4, color="#4a4f52") + stack(.4, 6.0, 7.0, 8.4, brick, .8, .6, pattern="brick") + skylight(2.9, 2.0, (.3, 4.1), (5.8, 8.7), "#b9c8ce", 1.1) + skylight(-1.2, 3.2, (1.7, 3.4), (6.0, 7.0), "#b9c8ce", .8) + skylight(-.4, 3.2, (1.7, 3.4), (6.0, 7.0), "#8a979c", .8) + pipes([(.62, .2), (-2.55, 1.6)], 3.4, red)
    b += turned(logs(0, 7.2, 0, 1.25, 26), z + 4.4, 1.6) + tree(-4.4, -.2, 2.4, .5, 3.4, ("#6d8a48", "#c45a34", "#5f7a40")) + [slab(2.0, 2.65, -1.6, -1.0, .1, 1.05, "#33383a"), slab(2.8, 3.4, -1.5, -.95, .1, 1.0, "#33383a"), slab(-2.4, .4, -7.0, 1.7, 0, .05, "#a59d92")]
    sep("440042747", "Dom z przyporą i trójbocznym wykuszem, ul. Grabowa 7", "a house in bare grey plaster in July 2012 under red sheet tiles: a balcony gable over the entrance, a lower garage wing on the left with a russet door, a big gable to the right with a three-sided bay under a stone cornice and a terrace door; a broad brick chimney; a long pile of split birch before the gable.",
        [23.0355805, 53.8527920], 9.8, 9.3, colors(plaster, red, umber, "#b0b0aa", chimney=brick), .05, b, cap=[4.0, 6.0, 4.0, 6.0], low=[(-1, 11, -1, 11, 0)], seen="the front and the right gable")


def turned(blocks, t0, d0):
    """Blocks drawn along the street laid along the plot instead, their faces to the right: (t, d) becomes (t0 - d, d0 + t)."""
    out = []
    for b in blocks:
        a, z, p, q = b["rect_m"]
        c = dict(b, rect_m=[round(t0 - q, 3), round(t0 - p, 3), round(d0 + a, 3), round(d0 + z, 3)])
        if "line_m" in b:
            c["line_m"] = [[round(t0 - d, 3), round(d0 + t, 3)] for t, d in b["line_m"]]
        out.append(c)
    return out


DATES.update({
    "1492232093": (2022, 2024, "house still in bare blocks in August 2024, its roof of felt and battens"),
    "440042768": (2002, 2008, "house under wide hipped roofs with a timber gable over the entrance"),
    "440042670": (2000, 2008, "timber house on a corner, with a carport"),
    "440042702": (1965, 1990, "long row of sheds and wood stores"),
    "440039941": (1975, 1988, "half of a twin house with a loggia under a deep eave"),
    "440039926": (1975, 1988, "half of a twin house with a loggia and a garden shrine"),
    "440039861": (1972, 1985, "cube house of rough render lined with white bands"),
    "440039674": (1972, 1985, "cube house of the same design as number 6, done up anew"),
})


def swierkowa(street):
    """The generic houses that were left on Świerkowa."""
    sep = houses(street("ulica Świerkowa", "2024-08"))
    # 6
    raw, felt, lath = "#b9bab8", "#3f4347", "#c08a48"
    F, P, R, L = wall(14.4, .8, .2), wall(6.6, -2, 5.7), ((14.6, .8), (14.6, 13.6)), ((.2, 13.6), (.2, .8))
    b = [slab(.2, 14.6, .8, 13.6, -.4, 3.6, raw)] + gapped(saddle(.2, 14.6, .8, 6.9, 13.6, 3.95, 7.0, 3.9, 3.55, raw, felt, .85, (.9, .9)), 5.7, 12.3, 1.9)
    b += [q for k in range(13) for t in [-.5 + 1.28 * k] if not 4.4 < t < 13.2 for q in [sheet(t, t + .09, -.05, 6.9, 3.95 - .425, 7.0, lath, over=0, thick=.19)]] + [sheet(t, t + .09, 3.6, 6.9, 5.35, 7.0, lath, over=0, thick=.19) for t in (4.6, 5.9, 7.2, 10.0, 11.3, 12.6)]
    b += [slab(5.7, 6.35, -2, -1.6, -.4, 3.3, raw), slab(11.65, 12.3, -2, -1.6, -.4, 3.3, raw), slab(5.7, 12.3, -2, .8, 2.45, 3.4, raw)] + gablet(5.7, 12.3, -2, 5.0, 3.35, 3.75, 6.1, raw, felt, over=1.0, out=.5) + [pitch(4.65, 3.02, 9.0, 6.15, -2.56, -2.5, lath, .26), pitch(9.0, 6.15, 13.35, 3.02, -2.56, -2.5, lath, .26)]
    hole = "#2f3132"
    b += [on(P, 2.75, 3.85, 4.0, 4.9, hole, out=.02), on(P, 0, 6.6, 2.42, 2.62, "#8f9190", out=.02), on(F, .8 - .1, 3.1, .9, 2.35, hole, out=.02), on(F, 12.85, 13.65, .7, 2.45, hole, out=.02), on(F, 5.8, 11.8, 0, 2.4, "#4a4d4d", out=.02), on(F, 9.6, 11.4, .1, 2.35, "#c9c6c0", out=.04), on(F, 5.6, 5.95, .1, 2.35, hole, out=.03), on(R, 7.2, 8.4, 4.7, 5.95, hole, out=.02), on(R, 9.0, 10.4, 4.7, 5.95, hole, out=.02), on(R, 8.2, 9.05, .9, 2.6, hole, out=.02), on(R, 2.75, 3.35, 1.3, 2.6, hole, out=.02), on(L, 5.0, 6.1, 4.4, 5.6, hole, out=.02), on(F, 0, 5.5, 2.75, 3.1, "#8f9190", out=.015), on(F, 12.1, 14.4, 2.75, 3.1, "#8f9190", out=.015)]
    b += [q for line, n, y in ((F, 5.4, 2.75), (R, 12.8, 3.6), (L, 12.8, 3.6)) for q in blockwork(line, .02, n, 0, y, "#a2a3a1")] + [slab(8.9, 8.97, 6.9, 6.97, 7.0, 8.0, "#5a3a2c"), slab(8.8, 9.07, 6.85, 7.02, 7.4, 8.1, "#7a4a34")]
    b += [q for k, w in enumerate((1.3, .95, 1.3, 1.1, 1.0, 1.05, .95)) for q in cypress(4.2 + 1.55 * k, -9.6, w, 2.1 + .15 * (k % 3), ("#4a6f38", "#557c40", "#406230"))] + net((2.0, -11.6), (18.0, -11.0), "#7a3f38", high=1.35, base=("#a5a29a", .15)) + gate((-3.4, -11.8), (-.6, -11.7), 1.4, "#7a3f38") + gate((-.5, -11.7), (1.8, -11.6), 1.4, "#7a3f38") + [slab(-.4, .8, -4.4, -3.2, 0, 2.1, "#2f6a5a"), slab(1.0, 1.9, -4.4, -3.2, 0, 2.1, "#7a8a94"), slab(4.0, 13.4, -7.0, -2, 0, .04, "#c9b08a")]
    sep("1492232093", "Dom w budowie, ul. Świerkowa 6", "a house under construction: bare grey blocks with dark lintels, openings without windows, a deep porch carried on two square pillars under a broad gable with yellow boards along its edges, black felt with rows of battens on the roof; a line of thujas behind wire mesh and two site cabins.",
        [23.0308846, 53.8524972], 16.6, 13.9, colors(raw, felt, "#4a4d4d", "#a9aaa8"), .05, b, cap=[6, 8, 6, 8], low=[(-1, 18, -1, 15, 0)], seen="the front and both gables")
    # 12 a: the corner of Dębowa
    pale, umber, maroon, brick = "#d9ccc4", "#544843", "#4d2a2a", "#7a3f38"
    F, G, L, R = wall(11.2, 0, 3.3), wall(3.3, .6), ((0, 9.7), (0, .6)), side(14.5, 10.1)
    b = hips(3.3, 14.5, 0, 10.1, 3.65, 8.4, umber, over=.9) + hips(0, 9.0, .6, 9.7, 3.35, 7.4, umber, over=.85)
    b += gate_panel(G, .45, 3.0, 2.2, "#4a3833", "#3a2b28", 5) + lit(F, [(1.6, .75, .3, 2.2, 1), (9.4, 1.25, .8, 2.2, 2), (3.3, .55, .8, 2.2, 1)], "#3f2f2a") + leaf(F, 4.4, 1.0, .25, 2.4, maroon, "#3f2f2a") + lit(L, [(4.9, .83, 1.4, 2.35, 1)], "#3f2f2a") + leaf(L, 2.4, .97, .1, 2.35, "#3a2f2c") + lit(R, [(3.0, 1.6, .9, 2.35, 2), (7.2, 1.6, .9, 2.35, 2)], "#3f2f2a")
    b += [body([(6.4, 2.75), (10.8, 2.75), (8.6, 4.75)], -1.5, 1.0, maroon, pattern="timber_upright"), pitch(5.7, 2.05, 8.6, 5.0, -1.95, 1.8, umber, .14), pitch(8.6, 5.0, 11.5, 2.05, -1.95, 1.8, umber, .14), slab(6.5, 10.7, -1.5, 0, 0, .25, "#8a4a40")] + [slab(t, t + .3, -1.5, -1.2, .2, 2.8, "#a56a54", pattern="brick") for t in (6.6, 10.3)]
    b += [sheet(t, t + .75, 1.75, 2.75, 3.65 + .94 * 1.75 + .16, 3.65 + .94 * 2.75 + .16, "#c4ced2", over=0, thick=.05) for t in (7.1, 8.0)] + [lying(.95, 4.2, 1.7, 4.88, d, d + .7, "#c4ced2", lift=.17) for d in (4.6, 5.5)] + stack(6.2, 5.0, 6.2, 8.7, brick, .8, .7, pattern="brick") + stack(10.4, 5.0, 7.6, 9.0, "#6a5650", 1.1, .8, pattern="brick") + pipes([(3.35, -.1), (14.45, -.08), (.05, .5)], 3.3, umber)
    pale_, slat = "#8a4a44", "#35282a"
    b += lane((3.3, -7.2), (12.6, -7.3), "pales", slat, pale_, ("#8a4a44", .35), 1.55, 3.0, "#b9bcc0", wide=.42) + [on(((-.2, -7.2), (3.0, -7.2)), .17 * k, .17 * k + .14, .08, 1.5, slat, out=.02, near=-.02) for k in range(19)] + [on(((-2.0, -7.2), (-.75, -7.2)), .17 * k, .17 * k + .14, .08, 1.5, slat, out=.02, near=-.02) for k in range(7)] + lane((13.2, -7.3), (18.6, -7.4), "pales", slat, pale_, ("#8a4a44", .35), 1.55, 2.7, "#b9bcc0", wide=.42)
    b += [slab(-2.65, -2.1, -7.6, -6.9, 0, 1.6, pale_, pattern="brick"), slab(-.65, -.2, -7.6, -6.9, 0, 1.6, pale_, pattern="brick"), pitch(-3.1, 1.6, -1.4, 2.5, -8.3, -6.2, umber, .12), pitch(-1.4, 2.5, .3, 1.6, -8.3, -6.2, umber, .12)] + cypress(6.2, -.9, .9, 2.3) + clump(9.7, -2.4, 1.8, 1.7, "#7a8f4a", "#8a9f58") + [slab(-.2, 3.1, -7.2, .6, 0, .05, "#9a9da2")]
    sep("440042768", "Dom z drewnianym szczytem nad wejściem, ul. Świerkowa, róg Dębowej", "a pale house under wide hipped roofs of dark brown tiles: over the entrance a steep little gable of maroon boards on brick posts, a pair of roof windows beside it, a dark garage door in the lower wing on the left; dark pales between piers of red brick and a wicket under its own tiled roof.",
        [23.0330215, 53.8529368], 14.5, 12.5, colors(pale, umber, "#3f2f2a", "#a5938a", chimney=brick), 3.3, b, cap=[.4, 14.2, .9, 9.4], low=[(-1, 3.28, -1, .58, 0), (-1, 16, 10.12, 14, 0)], seen="the front and the left side")
    # the timber house on the corner of Jesionowa
    logs_, choc, white, tan = "#8a4a2c", "#4f3d38", "#e4e2dc", "#b0904c"
    F, L, R = wall(12.6, 0, 1.8), ((1.8, 9.7), (1.8, 0)), ((14.4, 0), (14.4, 9.7))
    b = [slab(1.8, 14.4, 0, 9.7, -.4, 3.3, logs_, pattern="timber")] + grained(saddle(1.8, 14.4, 0, 4.9, 9.7, 3.75, 7.2, 3.75, 3.25, logs_, choc, .75, (.75, .7)), logs_, "timber") + grained(gablet(6.0, 9.6, -.02, 4.6, 3.3, 5.6, 7.3, logs_, choc, over=.65, out=.6), logs_, "timber")
    b += lit(F, [(4.65, .8, 1.05, 2.3, 2), (2.4, .8, 1.05, 2.3, 2), (8.0, 1.2, 1.05, 2.3, 2), (11.0, .9, 1.05, 2.3, 2), (6.0, 1.3, 4.2, 5.4, 2)], white) + lit(L, [(3.87, .91, 4.35, 5.5, 2), (5.72, .85, 4.35, 5.5, 2), (2.23, .68, 1.7, 2.85, 1)], white) + leaf(L, 4.4, .85, .45, 2.75, "#4a2a20", white, ((.3, .7, .35, .9),)) + lit(R, [(3.0, 1.0, 1.05, 2.3, 2), (6.6, 1.0, 1.05, 2.3, 2), (4.8, 1.0, 4.3, 5.5, 2)], white)
    b += grained(flank(L, 3.1, 5.9, .1, 2.8, 3.0, 4.3, logs_, choc, over=.55, out=1.6), logs_, "timber") + [slab(.2, 1.8, 3.9, 6.5, 0, .4, "#8f5a48")] + [slab(.3, .42, d, d + .12, .3, 3.0, "#5a3426") for d in (4.0, 6.3)] + stack(4.0, 3.2, 6.0, 7.5, tan, .7, .7, pattern="brick") + stack(9.8, 5.4, 6.8, 7.8, tan, .7, .7, pattern="brick") + [sheet(3.3, 3.95, 2.7, 3.5, 5.86, 6.42, "#aab4b8", over=0, thick=.05)]
    b += [prism([(.95, 9.75), (7.9, 9.85), (7.9, 13.7), (.95, 13.6)], 2.55, 2.75, "#6a3f2c")] + [slab(t, t + .16, d, d + .16, 0, 2.6, "#4f3024") for t in (1.0, 4.4, 7.7) for d in (9.9, 13.4)] + [sheet(-.2, 8.6, 9.2, 11.7, 2.6, 4.45, choc, over=0), sheet(-.2, 8.6, 11.7, 14.2, 4.45, 2.6, choc, over=0), face(((.6, 14.0), (.6, 9.4)), [(.2, 2.75), (4.4, 2.75), (2.3, 4.35)], "#a5592c", out=0, near=-.1, pattern="timber")]
    pier, pale_ = "#a5583a", "#4a2c2c"
    b += lane((1.8, -5.7), (14.0, -5.7), "pales", pale_, pier, ("#a5583a", .3), 1.3, 2.75, "#c9ccd0", wide=.4) + lane((-4.6, 8.2), (-4.4, -3.4), "pales", pale_, pier, ("#a5583a", .3), 1.3, 2.8, "#c9ccd0", wide=.4) + lane((-4.4, -3.4), (1.8, -5.7), "pales", pale_, pier, ("#a5583a", .3), 1.3, 2.4, "#c9ccd0", wide=.4) + gate((-4.8, 15.0), (-4.7, 10.4), 1.35, pale_, fill="panel")
    b += spruce(3.4, -2.6, 2.0, 3.9, "#5d7f4a") + spruce(9.0, -3.2, 2.8, 5.0, "#5a7858") + tree(-1.5, -1.0, 3.4, .4, 2.5, ("#6d8450", "#7a915c", "#5f7646")) + cypress(-3.2, 6.8, 1.0, 2.6) + cypress(-3.2, 8.6, 1.0, 2.7) + spruce(-1.6, 2.6, 1.0, 1.9, "#7d4a30")
    sep("440042670", "Drewniany dom na rogu, ul. Jesionowa 2", "a house of level russet boards under dark brown tiles: its gable with two small windows and a gabled porch looks to Jesionowa, a broad dormer breaks the long slope towards Świerkowa; a carport with a boarded gable stands by the gate; dark pales between piers of orange brick, pines and a weeping tree at the corner. Trees hide the right part of the long front.",
        [23.0355234, 53.8537038], 14.9, 13.8, colors(logs_, choc, white, "#7a5a4a", chimney=tan), .05, b, cap=[6, 8, 4, 6], low=[(-1, 16, -1, 15, 0)], seen="the left part of the front, and the gable towards Jesionowa in July 2012,")
    # the sheds
    dirt, tin = "#b5ab98", "#8a97a3"
    F, R, L = wall(25.2), side(25.2, 10.4), left(10.4)
    b = saddle(0, 25.2, 0, 5.1, 10.4, 2.85, 3.6, 2.8, 2.5, dirt, tin, .45, (.4, .45), .1)
    b += [on(F, 19.8, 20.55, .05, 2.0, "#6a5444", out=.05, pattern="timber_upright"), on(F, 21.8, 22.5, .05, 2.05, "#5a4a3e", out=.05, pattern="timber_upright"), on(F, 20.95, 21.4, 1.5, 1.95, "#3a3a38", out=.04), on(F, 8.0, 18.9, .02, 2.45, "#4a4038", out=.02), on(F, 2.0, 7.4, .02, 2.45, "#7a6a58", out=.03, pattern="timber_upright")]
    b += logs(13.0, 14.5, -.5, 2.1, 9, deep=.45) + logs(17.6, 18.9, -.5, 2.0, 8, deep=.45) + logs(9.0, 10.6, -.5, 1.9, 9, deep=.45) + [sheet(8.0, 19.2, -1.6, .1, 2.2, 2.6, "#7f8a92", over=0, thick=.05)] + posts((8.2, 11.0, 14.8, 17.2, 19.0), -1.5, 0, 2.2, "#7a6a58", .12)
    b += [q for t, w, h in ((23.2, 1.8, 2.7), (24.6, 1.9, 2.9), (22.4, 1.2, 1.0)) for q in clump(t, -.45, w, h, "#5d8a34", "#6d9a3c")] + [on(R, 1.0, 9.6, .02, 2.4, "#4a4038", out=.02), on(R, 2.0, 5.0, .1, 1.9, "#a58a64", out=.06, pattern="timber"), slab(25.3, 27.2, 1.0, 9.4, 2.35, 2.45, "#8a7a68")] + [slab(27.0, 27.12, d, d + .12, 0, 2.35, "#7a6a58") for d in (1.0, 5.0, 9.2)] + turned(logs(0, 3.4, 0, 1.8, 12), 27.0, 5.6)
    b += logs(6.5, 13.6, -6.2, 1.5, 15, deep=4.0) + [slab(24.6, 26.4, -.35, -.25, .1, 1.7, "#c9ae7c", pattern="timber_upright")]
    sep("440042702", "Rząd szop i drewutni, ul. Świerkowa", "a long low row of sheds under one flat roof of grey sheet: weathered plaster with two plank doors, open bays stacked with split logs, ivy over the corner; round timber lies piled before it.",
        [23.0321484, 53.8530290], 25.2, 10.4, colors(dirt, tin, "#6a5444", "#a59c8c"), 2.5, b, seen="the front and the end towards the street")


def lipowa(street):
    """The even side of Lipowa: a twin house and two cubes of one design."""
    sep = houses(street("ulica Lipowa", "2024-08"))
    ember, sand, iron, white = "#7a3f32", "#cdb890", "#26282b", "#e6e4de"

    def twin(way, name, what, anchor, mirror, walls, b, seen):
        """Half of the twin: a front under a deep low eave, the slope rising to the party wall."""
        q = [body([(0, 6.9), (6.3, 6.9), (6.3, 9.35 if mirror else 8.2), (0, 8.2 if mirror else 9.35)], 4.0, 14.4, walls)]
        lo, hi = 8.12, 9.4
        q += [pitch(0, hi, 6.95, lo, 3.9, 15.0, ember, .16) if not mirror else pitch(-.65, lo, 6.3, hi, 3.9, 15.0, ember, .16)]
        a, z = (0, 6.95) if not mirror else (-.65, 6.3)
        q += [sheet(a, z, -1.25, 4.4, 6.45, 8.95, ember, over=0, thick=.14), sheet(a, z, 14.2, 17.8, 8.9, 7.1, ember, over=0, thick=.14)] + [slab(a, z, -1.32, -1.22, 6.36, 6.6, "#2f2624")]
        sep(way, name, what, anchor, 6.3, 17.0, colors(walls, ember, white, "#8a4a40"), 6.95, q + b, cap=[2.8, 3.5, 3.0, 13.5], seen=seen, low=[(-1, 7.5, -1, 1.78, 0), ((3.62, 7.5, 14.42, 18, 0) if not mirror else (-1, 2.58, 14.42, 18, 0))])
    timber = "#5a3428"
    # 2
    G, R = wall(6.3, 1.8), side(6.3, 14.4)
    b = [slab(0, 6.3, -.1, 1.8, 3.55, 3.85, sand), slab(0, 6.3, .0, 1.8, 0, .9, "#8a4a40")] + [slab(0, .12, -.1, 1.8, 3.8, 6.9, sand), slab(6.18, 6.3, .6, 1.8, 3.8, 7.0, sand)]
    b += grid(((0, -.05), (6.3, -.05)), 0, 6.3, 3.85, .95, "iron", timber) + posts((.1, 3.1, 6.15), -.05, 3.85, 6.6, timber, .14) + trellis(wall(6.0, -.05, .15), 0, 6.0, 6.0, 6.5, .25, timber, .04) + posts((3.1, 6.1), -.02, .9, 3.6, sand, .22)
    b += lit(G, [(1.6, 2.4, 1.5, 3.1, 3), (4.7, 1.6, 1.5, 3.1, 2), (1.6, 1.8, 4.5, 6.1, 2)], white) + leaf(G, 4.6, 1.7, 3.95, 6.2, "#7f95a8", white) + lit(wall(6.3, 0), [(1.5, .9, .3, .75, 1), (4.2, .5, .3, .7, 1)], white) + lit(((6.3, 1.8), (6.3, 14.4)), [(3.2, 1.3, 1.6, 3.0, 2), (3.4, 1.3, 4.6, 6.0, 2), (8.4, 1.3, 1.6, 3.0, 2), (8.4, 1.3, 4.6, 6.0, 2)], white) + [slab(6.26, 6.36, 1.6, 1.78, .1, 7.0, "#9a3f34")]
    b += steps(6.35, 7.6, -2.0, 1.6, 1.35, 8, "#b5b0a8", "#e4e6e8") + leaf(R, 2.4, .95, 1.35, 3.4, "#6a4030", white)
    b += [q for t, d, w, h, y in ((4.6, -.6, 2.2, 2.0, 2.6), (6.1, -.5, 1.8, 1.6, 3.8), (5.6, -.8, 1.6, 1.8, 1.0)) for q in clump(t, d, w, h, "#6d9440", "#7fa54c", base=y)] + tree(1.6, -2.8, 3.8, .8, 6.0, ("#5d8a3c", "#6d9a48", "#4f7a34")) + clump(4.4, -2.6, 2.2, 2.3, "#9a7a68", "#8a8a5c") + clump(5.9, -2.6, 1.7, 1.4, "#7aa04c", "#8ab058")
    b += lane((.4, -5.6), (6.0, -5.2), "pales", "#6f3d38", None, ("#a9a49c", .4), 1.45, 2.8) + gate((6.1, -5.2), (7.5, -5.1), 1.45, "#6f3d38") + [slab(6.4, 8.8, -5.0, 9.0, 0, .05, "#b0807a")]
    twin("440039941", "Połowa bliźniaka z loggią w winorośli, ul. Lipowa 2", "the right half of a twin house: upstairs a loggia across the whole front under a very deep low eave on timber posts with a lattice, overgrown with vines; white windows below, steps with a white rail at the side; an old apple tree before it, a fence of red-brown pales on a concrete base.",
         [23.0314354, 53.8549960], False, sand, b, "the front and the right side from down the street")
    # 4
    chalk, beige = "#c9c5ba", "#c9b695"
    b = [slab(0, 6.3, -.1, 1.8, 3.5, 3.8, beige), slab(0, .12, -.1, 1.8, 3.8, 6.9, chalk), slab(6.18, 6.3, -.1, 1.8, 3.8, 6.9, "#d9d4c8"), slab(0, 6.3, -.12, -.02, 3.75, 4.75, beige), slab(1.5, 6.3, 0, 1.8, 0, 3.5, chalk)]
    b += posts((.1, 2.2, 4.4, 6.2), -.05, 4.7, 6.6, timber, .14) + [face(wall(2, -.05, t - 1), q, timber, out=.04, near=-.04) for t in (2.2, 4.4) for q in ([(1.0, 5.9), (1.0, 6.1), (.45, 6.55), (.3, 6.55)], [(1.0, 5.9), (1.7, 6.55), (1.55, 6.55), (1.0, 6.1)])]
    b += lit(wall(6.3, 0), [(4.0, 3.9, 1.35, 3.1, 3)], white, glass="#c9cfd0") + lit(G, [(2.2, 2.4, 4.9, 6.1, 3), (4.9, 1.2, 4.9, 6.1, 2)], timber) + leaf(((0, 1.8), (1.5, 1.8)), .75, .95, .6, 2.7, "#8a5a3c", white) + lit(((0, 14.4), (0, 1.8)), [(3.4, 1.3, 1.6, 3.0, 2), (9.4, 1.3, 1.6, 3.0, 2), (9.4, 1.3, 4.6, 6.0, 2)], white) + steps(-1.0, .4, .2, 3.4, 3.4, 12, "#8a867e", "#3a3c40")
    b += [q for s in range(9) for t, y in ((3.9 - 1.05 * cos(pi * s / 8), .35 + 1.55 * sin(pi * s / 8)),) for q in [slab(t - .21, t + .21, -4.12, -3.78, max(0, y - .24), y + .22, ("#c9c9c6", "#b5b5b2", "#d9d9d5")[s % 3], shape="bush")]]
    b += [slab(3.05, 4.75, -3.8, -3.6, 0, 1.75, "#8f9290"), slab(3.75, 4.05, -4.0, -3.82, .25, 1.05, "#3f7ab0"), slab(3.8, 4.0, -4.02, -3.84, 1.05, 1.3, "#e0c4a8")] + clump(2.0, -3.6, 2.4, 1.9, "#7a9a3c", "#8aaa48") + clump(5.8, -3.0, 2.4, 1.9, "#4f7a44", "#5d8a50") + tree(.2, -2.0, 2.6, 1.0, 5.4, ("#6d9a44", "#7aa850", "#5f8a3a"))
    b += arch_gate((1.6, -5.7), (6.2, -5.7), 2, ember, iron) + arch_gate((.2, -5.7), (1.3, -5.7), 1, ember, iron) + arch_gate((-4.4, -5.9), (-.1, -5.7), 2, ember, iron)
    twin("440039926", "Połowa bliźniaka z ogrodową kapliczką, ul. Lipowa 4", "the left half of the twin house: a loggia behind a beige parapet and braced timber posts under the deep eave, a broad white window of three lights below; in the front garden stands a blue figure of the Virgin in a ring of white stones; a gate and fence of arched fields, russet boards in black iron.",
         [23.0314128, 53.8550510], True, chalk, b, "the front and the way beside it")

    def cube(way, name, what, anchor, grit, trim, extra, shade, seen, over_=(), depth=13.2, width=9.0):
        """The cube house of Lipowa: two storeys on a high base, a room set forward on the right with the balcony on its roof."""
        F, G, L, R = wall(4.6, 1.2), wall(4.4, 0, 4.6), left(13.2), side(9.0, 9.2)
        q = villa(0, 9.0, 1.2, 9.2, 7.75, 9.0, shade, over=.5, thick=.16) + [sheet(0, 9.0, 9.2, depth, 7.0, 6.45, shade, over=.3), slab(0, 9.0, 9.0, depth, 6.0, 6.6, grit)] + [slab(0, 9.0, 1.2, 9.2, 6.3, 7.75, grit), slab(-.45, 9.45, .72, .84, 7.55, 7.8, "#3a3a3a")]
        sep(way, name, what, anchor, width, depth, colors(grit, shade, WHITE, trim), 6.4, q + extra(F, G, L, R), cap=[.3, 8.7, 1.5, depth - .3], low=[(4.6, 11, -1, 1.18, 3.55), (-1, 4.58, -1, 1.18, 0), *over_], seen=seen)

    def six(F, G, L, R):
        band, pink, rust = "#dcdad4", "#b08a80", "#8a5a50"
        b = [on(q, 0, n, y, y + .07, band, out=.03) for q, n in ((F, 4.6), (L, 12.0), (R, 9.2), (((4.6, 1.2), (9.0, 1.2)), 4.4)) for y in (1.4, 3.0, 4.5, 6.05) if not (n == 4.4 and y < 3.5)] + [on(G, 0, 4.4, y, y + .07, band, out=.03) for y in (1.4, 3.0)] + [on(q, 0, n, -.1, .55, "#b9b6ae", out=.04) for q, n in ((F, 4.6), (G, 4.4), (L, 12.0), (R, 9.2))] + [on(((0, 1.2), (9.0, 1.2)), 0, 9, 7.2, 7.5, "#d5d3cc", out=.04)]
        b += [slab(5.3, 8.6, 1.16, 1.2, 3.65, 6.1, pink), on(((5.3, 1.16), (8.6, 1.16)), 0, 3.3, 3.65, 6.1, pink, out=.02)] + lit(F, [(2.9, 2.2, 4.5, 5.93, 3), (2.9, 2.2, 1.45, 2.95, 3)], WHITE, sill=rust, glass="#6d767a") + lit(((0, 1.16), (9, 1.16)), [(6.7, 2.0, 4.3, 5.85, 3)], WHITE, glass="#6d767a") + lit(G, [(2.47, 2.0, 1.5, 2.95, 3)], WHITE, sill=rust, glass="#6d767a") + lit(G, [(2.47, 1.7, .1, .45, 2)], rust)
        b += leaf(((4.62, 1.2), (4.62, 0)), .6, .8, .85, 2.75, "#e4e4e0", WHITE, ((.25, .75, .3, .9),)) + [slab(4.0, 9.35, -.35, 1.2, 3.5, 3.68, "#5a4440")] + grid(((4.0, -.3), (9.35, -.3)), 0, 5.35, 3.68, .95, "iron", rust) + grid(((9.3, -.3), (9.3, 1.2)), 0, 1.5, 3.68, .95, "iron", rust) + grid(((4.05, 1.2), (4.05, -.3)), 0, 1.5, 3.68, .95, "iron", rust)
        b += [slab(3.4, 4.6, 0, 1.2, 0, .85, "#b5b0a6")] + flight(1.8, 3.4, 0, .85, .1, 1.1, "#b5b0a6", 5, rust) + lit(R, [(3.2, 1.3, 4.5, 5.9, 2), (3.2, 1.3, 1.5, 2.9, 2), (6.8, .9, 4.6, 5.8, 1), (6.4, .8, 6.6, 7.1, 1), (2.6, .8, 6.6, 7.1, 1)], WHITE) + lit(L, [(8.4, 1.3, 4.5, 5.9, 2), (8.4, 1.3, 1.5, 2.9, 2), (4.0, 1.3, 4.5, 5.9, 2)], WHITE)
        b += stack(2.6, 5.0, 8.6, 9.9, "#b5afa4", 1.0, .7) + stack(4.6, 5.0, 8.7, 9.4, "#b5afa4", .5, .5) + pipes([(.05, 1.1), (5.0, -.08), (9.0, -.08)], 3.5, "#4a3a38") + [slab(9.4, 9.45, .3, .35, 1.0, 9.2, "#8a8d90"), on(((8.7, .3), (10.1, .3)), 0, 1.4, 8.9, 8.94, "#8a8d90"), on(((8.9, .3), (9.9, .3)), 0, 1.0, 8.5, 8.54, "#8a8d90")]
        teal = "#3f8a70"
        return b + gate((-3.9, -5.7), (-.6, -5.7), 1.2, teal) + gate((-.3, -5.7), (.8, -5.7), 1.2, teal) + lane((1.0, -5.7), (12.4, -5.6), "iron", teal, None, None, 1.15, 2.4) + [on(((-3.9, -5.72), (12.4, -5.62)), 0, 16.3, .1, .3, teal, out=.02)] + bush(2.6, -2.0, 1.1, 1.5, "#7a9438") + spruce(7.2, -1.8, 1.9, 2.4, "#5d7058") + clump(5.0, -4.2, 2.6, 1.3, "#7a9a5c", "#8aa868") + clump(-1.6, -4.2, 1.6, 1.4, "#a5b86a", "#e0dcc4") + clump(4.6, -1.8, .8, .9, "#6d8a44") + cypress(11.0, -.6, 1.2, 3.4)
    cube("440039861", "Kostka w szarym baranku, ul. Lipowa 6", "a two-storey cube of rough grey-brown render ruled with white lines: a room set forward on the right carries a balcony before a pink recess, a narrow glazed door is tucked in the corner at the head of a short stair; a pine cut into cushions, green iron pales with rounded tops.",
         [23.0313653, 53.8551969], "#9a9184", "#b9b6ae", six, "#4a4744", "the front, the left side and the right one from number 4")

    def eight(F, G, L, R):
        clay, stone, dark = "#a5563a", "#c9c4bf", "#4a4648"
        b = [on(q, 0, n, 0, 3.4, clay, out=.03, pattern="timber") for q, n in ((F, 4.6), (((0, 9.3), (0, 1.2)), 8.1))] + [slab(4.6, 9.0, 0, 1.2, 0, 3.4, stone)] + [on(((0, 1.2), (9, 1.2)), 4.6, 9.0, 3.6, 7.6, "#b9b4bb", out=.012)]
        b += lit(F, [(2.94, 2.05, 4.23, 5.8, 3), (2.7, 1.8, 1.45, 2.9, 2)], WHITE, sill=dark, glass="#6d767a") + lit(((0, 1.17), (9, 1.17)), [(6.6, 2.3, 3.65, 5.8, 3)], WHITE, glass="#6d767a") + lit(G, [(2.7, 1.05, 1.25, 2.8, 1), (1.5, .8, 1.25, 2.8, 1)], WHITE, glass="#5a6468") + leaf(((4.58, 1.2), (4.58, 0)), .6, .85, .8, 2.8, "#5a3a30", WHITE)
        b += [slab(4.0, 9.2, -1.1, 1.2, 3.35, 3.55, stone, top=dark)] + grid(((4.0, -1.05), (9.2, -1.05)), 0, 5.2, 3.55, .95, "iron", dark) + grid(((4.05, 1.2), (4.05, -1.05)), 0, 2.25, 3.55, .95, "iron", dark) + grid(((9.15, -1.05), (9.15, 1.2)), 0, 2.25, 3.55, .95, "iron", dark) + [slab(4.55, 4.8, -.9, -.65, 0, 3.4, dark), slab(8.8, 9.2, -.95, -.6, 0, 3.4, dark)] + [slab(t, t + .13, -.95, -.82, 3.55, 5.75, "#7a4030") for t in (4.5, 7.0)] + [sheet(3.6, 9.5, -1.5, 1.2, 5.75, 6.3, "#7a86a0", over=0, thick=.06)]
        b += clump(5.6, -.7, 1.1, .7, "#7a9a88", "#8aa898", base=3.55) + clump(7.9, -.8, 1.2, 1.2, "#c4604a", "#6d8c44", base=3.6) + [slab(6.3, 6.9, -1.12, -1.06, 3.9, 4.5, "#e4e2dc")] + clump(7.4, -.5, 1.9, 1.3, "#c4482c", "#5d8a3c")
        b += lit(((0, 9.3), (0, 1.2)), [(5.4, 1.3, 4.3, 5.7, 2), (5.4, 1.3, 1.5, 2.8, 2), (2.0, 1.0, 4.3, 5.7, 2)], WHITE, glass="#6d767a") + lit(R, [(3.2, 1.3, 4.3, 5.7, 2), (3.2, 1.3, 1.5, 2.8, 2)], WHITE) + stack(3.4, 5.0, 8.6, 9.9, "#c49a50", 1.4, .7, pattern="brick") + stack(6.6, 5.4, 8.6, 9.6, "#c49a50", .5, .5, pattern="brick")
        grey, green = "#8a9094", "#4a7a5c"
        b += gate((-5.9, -5.8), (-2.4, -5.9), 1.25, grey) + gate((-2.2, -5.9), (-.6, -5.9), 1.25, grey) + net((-.4, -5.9), (12.0, -6.2), green, high=1.45, base=("#a5a29c", .15)) + cypress(-.9, -4.0, .7, 1.9) + cypress(1.2, -4.0, 1.4, 2.9, ("#6d8a34", "#7a983e", "#5f7a2c")) + clump(2.7, -4.0, 2.3, 1.6, "#8a9a8c", "#9aa89a")
        return b + tree(4.6, -3.4, 2.4, .9, 3.0, ("#4f7a48", "#5d8854", "#446c3e")) + tree(6.2, -3.6, 2.3, .9, 2.9, ("#4f7a48", "#5d8854", "#446c3e")) + tree(8.6, -4.2, 1.8, .7, 1.8, ("#8fa8ac", "#9fb6ba", "#7f989c"))
    cube("440039674", "Kostka z rdzawym cokołem, ul. Lipowa 8", "the same cube done up anew: smooth pale lilac above, rust-coloured boards of cladding below; the balcony on a dark-edged slab under a canopy of ribbed sheet on red-brown posts, thick with flowers; pines and a blue spruce behind green mesh.",
         [23.0313058, 53.8553563], "#bfbabf", "#a5563a", eight, "#43403f", "the front and the left side", ((-1, 1.08, 9.32, 14, 0), (9.02, 11, -1, 9.08, 0)), 12.7, 9.9)


def bush(t, d, wide, high, color):
    """A shrub clipped to a rounded cone."""
    return [dict(rect_m=[round(t - w / 2, 3), round(t + w / 2, 3), round(d - w / 2, 3), round(d + w / 2, 3)], from_m=round(high * a, 2), to_m=round(high * z, 2), shape="bush", color=color, top=color) for f, a, z in ((1, 0, .6), (.8, .25, .85), (.5, .55, 1)) for w in [wide * f]]


def arch_gate(p0, p1, n, board, iron, high=1.25, rise=.3):
    """Fields of upright boards in an iron frame whose top rises in a flat arch."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    w, b = long / n, []
    for k in range(n):
        m = max(5, round(w / .2))
        for j in range(m):
            f = (j + .5) / m
            y = high + rise * sin(pi * f)
            b += [on(line, w * k + w * j / m + .02, w * k + w * (j + 1) / m - .02, .2, y - .15, board, out=.015, near=-.015)]
            b += [face(line, [(w * k + w * j / m, high + rise * sin(pi * j / m) - v), (w * k + w * (j + 1) / m, high + rise * sin(pi * (j + 1) / m) - v), (w * k + w * (j + 1) / m, high + rise * sin(pi * (j + 1) / m) + .06 - v), (w * k + w * j / m, high + rise * sin(pi * j / m) + .06 - v)], iron, out=.03, near=-.03) for v in (0, .17)]
        b += [on(line, w * k, w * (k + 1), .1, .2, iron, out=.03, near=-.03)]
    return b + [on(line, max(0, w * k - .06), min(long, w * k + .06), 0, high + .15, iron, out=.06, near=-.06) for k in range(n + 1)]


DATES.update({
    "440236344": (2000, 2008, "house with a long tiled roof and a small gable over the garage corner"),
    "440236268": (1996, 2006, "house in pale siding with a garage wing"),
    "440236229": (2000, 2008, "low house under a hipped red roof with four roof windows"),
    "440236528": (2005, 2011, "low house of two hipped roofs with an arched porch"),
    "440236589": (1960, 1980, "long low house of white blocks under red shingle"),
    "440236237": (2004, 2011, "workshop and shop with a curved false front, a dwelling behind it"),
    "439610341": (2000, 2010, "steep-gabled house whose upper floor reaches over the entrance"),
    "1106005587": (2016, 2022, "house in dark render with a window two storeys high"),
    "439609767": (2006, 2014, "house under many hipped roofs with an arched window in the gable"),
    "440236263": (1975, 1988, "half of a twin cube house on a corner, with terraces"),
    "914404173": (2014, 2021, "house under a dark seamed roof with grey bands on its walls"),
    "440042751": (1975, 1995, "open-fronted store of ribbed sheet"),
})


def krecia(street):
    """Krecia, a sandy lane of five houses, seen in July 2012."""
    sep = houses(street("ulica Krecia", "2012-07"))
    # 3
    buff, tile, umber, clay = "#cdbb98", "#a54a36", "#4a3430", "#a04a36"
    F, G, L, R, N = wall(6.2, 1.4), wall(3.6, 0, 7.6), ((0, 10.4), (0, 1.4)), side(11.2, 10.4), wall(1.4, 2.2, 6.2)
    b = saddle(0, 11.2, 1.4, 5.3, 10.4, 4.6, 7.7, 3.85, 3.0, buff, tile, .85, (.5, .5)) + [sheet(7.1, 11.7, -.75, .6, 2.95, 4.0, tile, over=0, thick=.14), wedge(7.6, 11.2, 0, 1.45, 3.0, 3.45, 4.6, buff), slab(6.2, 7.6, 1.4, 1.62, 2.55, 3.4, buff)]
    b += gablet(6.0, 7.7, .9, 3.6, 3.35, 3.5, 4.55, buff, tile, over=.3, out=.45)
    b += lit(F, [(1.75, .95, .85, 2.35, 1), (4.38, .55, 1.6, 2.35, 1)], umber, sill="#6a3a30") + leaf(N, .7, .95, .1, 2.15, "#4f3a30", umber) + gate_panel(G, .75, 3.1, 2.15, "#5a3f38", "#46302b", 0) + [on(G, .75 + .16 * k, .77 + .16 * k, .05, 2.15, "#46302b", out=.066) for k in range(1, 15)] + lit(L, [(2.6, 1.5, 4.0, 5.4, 2), (2.6, 1.5, 1.1, 2.6, 2)], umber, sill="#6a3a30") + lit(R, [(5.2, 1.3, 4.2, 5.5, 2), (7.4, 1.2, 1.0, 2.4, 2)], umber)
    b += stack(3.6, 4.2, 6.4, 8.0, clay, 1.0, 1.3) + skylight(1.8, 2.3, (1.4, 4.6), (5.3, 7.7), "#8a979c") + skylight(4.9, 2.3, (1.4, 4.6), (5.3, 7.7), "#8a979c") + pipes([(.2, 1.3), (11.1, -.1)], 3.4, umber)
    pale, pier = "#4a3a30", "#a8492f"
    b += [on(((-8.6, -4.6), (-1.0, -4.6)), .2 * k, .2 * k + .15, .1, 1.3, pale, out=.02, near=-.02) for k in range(38)] + lane((-.8, -4.6), (14.6, -4.6), "pales", pale, None, None, 1.3, 2.7) + [slab(-9.0, -8.55, -4.85, -4.4, 0, 1.4, pier, pattern="brick"), slab(-.95, -.35, -4.8, -4.5, 0, 1.35, "#b9b9b6")]
    b += spruce(3.5, -2.0, 2.6, 5.6, "#5d7f7c") + clump(1.7, -.4, 1.6, 2.0, "#6a4448", "#7a5054") + clump(.2, -.6, 1.8, 1.0, "#a5ac3c", "#b5b84a") + thujas((13.4, -2.0), (13.6, 7.0), 9, 1.0, 3.0)
    sep("440236344", "Beżowy dom z długim dachem, ul. Krecia 3", "a beige house under a long roof of red tiles: a garage with a dark ribbed door stands forward on the right and a small gable covers the corner with the entrance; two roof windows, a broad red chimney, pairs of brown windows in the gable; dark brown pales, a blue spruce before the front.",
        [22.9909861, 53.8333771], 11.2, 10.4, colors(buff, tile, umber, "#a5937a", chimney=clay), 3.02, b, cap=[.3, 10.9, 2.5, 9.6], low=[(-1, 6.15, -1, 1.38, 0), (6.18, 7.58, -1, 2.18, 0)], seen="the front and the left gable")
    # 1
    vinyl, bark, choc, cane, tb = "#d9d8cb", "#6a4438", "#3f302c", "#b59a62", "#8a4438"
    F, G, L, R = wall(7.3, 1.7), wall(3.8, 0, 7.3), ((0, 11.2), (0, 1.7)), ((11.1, 0), (11.1, 7.6))
    b = gabled(7.4, 11.2, (4.9, 4.9), (3.75, 7.9), vinyl, bark, base=2.9, front=1.7, over=.75, out=.55, back=.5, verge=choc) + saddle(7.3, 11.1, 0, 3.8, 7.6, 3.35, 5.95, 3.35, 2.9, vinyl, bark, .7, (0, .6)) + [sheet(-.6, 7.4, .2, 1.75, 2.95, 3.95, bark, over=0), slab(-.6, 7.4, .14, .22, 2.85, 3.05, choc)] + posts((.2, 3.6), .4, 0, 2.95, "#e4e2d6", .16)
    b += [q for line, n, y in ((F, 7.3, 2.9), (G, 3.8, 3.2), (L, 9.5, 4.8), (R, 7.6, 3.2)) for q in joints(line, .05, n - .05, [.35 + .3 * k for k in range(int((y - .35) / .3))], "#c4c3b6", .014, .02)] + joints(wall(4.4, 1.7, 1.5), .1, 4.3, [4.4 + .3 * k for k in range(5)], "#c4c3b6", .014, .02) + foot((F, G, L, R), .3, tb, .035)
    b += lit(F, [(5.1, .86, 5.1, 6.0, 1), (2.4, .86, 5.1, 6.0, 1), (6.0, .4, 1.9, 2.4, 1), (4.6, .7, 1.3, 2.4, 1)], "#7a8a70") + leaf(F, 2.0, .95, .3, 2.4, "#6a4a38", choc) + gate_panel(G, .85, 3.3, 2.05, "#5a3a34", "#46302c", 0) + [on(G, .85 + .16 * k, .87 + .16 * k, .05, 2.05, "#46302c", out=.066) for k in range(1, 16)] + lit(R, [(3.8, .95, 4.0, 5.0, 1)], WHITE) + lit(L, [(3.0, 1.2, 1.1, 2.4, 2), (6.8, 1.2, 1.1, 2.4, 2)], choc)
    b += stack(7.5, 5.0, 5.4, 8.1, cane, 1.0, .8, pattern="brick") + dish(7.0, 4.5, 7.3, .4) + pipes([(7.45, -.1)], 3.0, choc) + [slab(-.3, 7.2, .3, 1.7, 0, .28, tb)]
    b += [slab(t, t + .5, -4.5, -4.0, 0, 1.45, "#a8492f", pattern="brick") for t in (-3.0, 1.0, 5.6, 11.2, 15.2)] + [cap((t, t + .5, -4.5, -4.0), 1.45, .12, "#b5604a", .08) for t in (-3.0, 1.0, 5.6, 11.2, 15.2)] + [on(((-2.5, -4.25), (15.2, -4.25)), .2 * k, .2 * k + .15, .15, 1.3, "#4a3a30", out=.02, near=-.02) for k in range(88) if not 3.45 < .2 * k < 3.95 and not 8.05 < .2 * k < 8.6 and not 13.6 < .2 * k < 14.2]
    b += tree(4.6, -1.4, 2.8, .3, 3.0, ("#6d9a34", "#7aa83e", "#5f8a2c")) + spruce(13.6, 1.6, 3.4, 8.6, "#4a6a4a") + clump(9.6, -5.0, 2.4, .6, "#5d7f3c")
    sep("440236268", "Dom w jasnym sidingu z garażem, ul. Krecia 1", "a house clad in pale level siding under brown shingle: its gable to the street over a pent roof on slim posts, a lower wing on the right with a ribbed brown garage door and a white window in its own gable, a chimney of yellow brick; brown pales between piers of red brick and tall spruces.",
        [22.9911179, 53.8332106], 11.1, 11.2, colors(vinyl, bark, choc, tb, chimney=cane), 2.92, b, cap=[.3, 7.0, 2.0, 9.6], low=[(-1, 7.28, -1, 1.68, 0), (7.42, 12, 7.62, 12, 0), (3.92, 12, 9.82, 12, 0)], seen="the front and the right gable")
    # 7
    snow, coral, dark, brick = "#e4e2de", "#a83f2e", "#4a3432", "#a2442e"
    F, G, R, L = wall(6.5), wall(3.3, 1.35, 9.0), ((12.3, 1.35), (12.3, 11.4)), ((0, 6.8), (0, .1))
    b = villa(0, 12.4, 0, 11.4, 3.85, 8.3, coral, over=.7) + [body([(6.1, 3.35), (9.2, 3.35), (7.65, 4.55)], -.6, 2.2, "#dcdcd6"), pitch(5.85, 3.15, 7.65, 4.6, -.68, 2.6, coral, .12), pitch(7.65, 4.6, 9.45, 3.15, -.68, 2.6, coral, .12)] + joints(wall(3.1, -.6, 6.1), .4, 2.7, (3.5, 3.7), "#c4c4be") + [slab(5.8, 12.3, -.05, 1.5, 3.0, 3.85, snow)]
    b += [slab(8.4, 8.75, -.05, .3, 0, 3.05, brick, pattern="brick")] + lit(F, [(2.99, 1.6, .95, 2.4, 3)], dark, glass="#5a6a66") + lit(wall(3.2, 1.3, 5.8), [(.45, .32, 1.7, 2.45, 1)], dark) + leaf(wall(3.2, 1.3, 5.8), 1.65, .85, .15, 2.3, "#eeeeec", dark) + [on(wall(3.2, 1.3, 5.8), s, s + .22, .2, 2.3, "#3f4a4c", out=.07) for s in (.95, 2.13)] + [on(G, .62, 3.12, 0, 2.2, "#d5d4d0", out=.035)] + gate_panel(G, .75, 3.0, 2.1, "#eeeeec", "#d5d5d2", 4) + [slab(5.9, 9.2, -.3, 1.3, 0, .15, "#8f8a84")]
    b += lit(R, [(4.0, 2.0, .6, 2.4, 3), (8.0, 1.2, 1.0, 2.4, 2)], "#4a4040") + lit(L, [(3.4, 1.3, 1.0, 2.4, 2)], dark) + [slab(12.05, 12.36, 1.3, 1.6, 0, 3.2, brick, pattern="brick")]
    b += [sheet(t - .45, t + .45, .75, 1.75, 3.85 + .78 * .75 + .17, 3.85 + .78 * 1.75 + .17, "#c4ccc8", over=0, thick=.05) for t in (4.9, 6.3, 8.6, 10.1)] + stack(4.0, 5.0, 6.8, 8.6, brick, .7, .7, pattern="brick") + stack(9.0, 6.0, 5.8, 9.2, brick, .9, .7, pattern="brick") + dish(8.6, 5.4, 9.5, .35) + [lying(10.4, 5.33, 11.2, 4.71, 5.0, 5.7, "#8a979c", lift=.17)] + pipes([(12.4, 1.25)], 3.2, dark)
    pier = "#a8492f"
    b += lane((-6.0, -5.4), (5.4, -5.4), "pales", "#4a3a2c", pier, ("#a5563f", .25), 1.3, 3.8, "#b5503a", wide=.45) + [on(((5.7, -5.4), (12.2, -5.4)), .2 * k, .2 * k + .15, .1, 1.3, "#4a3a2c", out=.02, near=-.02) for k in range(32)] + [slab(12.4, 12.85, -5.6, -5.2, 0, 1.45, pier, pattern="brick")] + net((13.2, -5.4), (13.6, 10.5), "#7a5048", high=1.3) + [slab(8.9, 12.0, -5.2, 1.35, 0, .05, "#a9a59d")]
    b += spruce(.6, -2.6, 3.0, 5.6, "#6d8f90") + clump(4.5, -1.2, 1.2, 2.2, "#8aa83c", "#7a9a34") + thujas((13.0, -3.0), (13.1, 9.0), 10, .8, 2.3)
    sep("440236229", "Dom z czterema oknami w dachu, ul. Krecia 7", "a low white house under a hipped roof of red tiles with a row of four roof windows: a brick pillar and a small white-boarded gable mark the recessed entrance and the white garage door; brick chimneys, a blue spruce, brown pales between piers of red brick, thujas along the side.",
        [22.9914253, 53.8332848], 12.3, 11.4, colors(snow, coral, dark, "#a59a92", chimney=brick), 3.85, b, cap=[1.4, 12.0, 1.8, 11.0], low=[(4.6, 5.8, -1, 1.08, 3.8), (5.78, 13, -1, 1.28, 0), (-1, 2.38, 7.92, 12, 3.8)], seen="the front and the right side")
    # 2: the map has it too small and too far to the left
    cream, slate, oak, brick = "#dcd6c6", "#5a5654", "#8a4a2c", "#6a4038"
    a, z, n, f = 3.0, 17.2, -1.1, 8.7
    F, L, R, P = wall(z - a, n, a), ((a, f), (a, n)), ((z, n), (z, f)), wall(3.3, .6, 10.8)
    b = [slab(a, 10.5, n, f, -.4, 3.75, cream), slab(14.1, z, n, f, -.4, 3.75, cream), slab(10.4, 14.2, .6, f, -.4, 3.75, cream), slab(10.5, 14.1, n - .03, n + .25, 2.95, 3.75, cream)] + hipblocks(a, 12.6, n, f, 3.8, 7.05, slate, .8) + villa(7.6, z, n, f, 3.8, 6.4, slate, over=.8)
    b += [body([(10.4, 2.95), (14.2, 2.95), (14.2, 3.7), (12.3, 5.0), (10.4, 3.7)], n - .35, 3.0, cream), pitch(9.8, 3.2, 12.3, 5.1, n - .75, 4.0, slate, .15), pitch(12.3, 5.1, 14.8, 3.2, n - .75, 4.0, slate, .15), pitch(9.8, 3.1, 12.3, 5.0, n - .8, n - .75, "#2f2b2a", .24), pitch(12.3, 5.0, 14.8, 3.1, n - .8, n - .75, "#2f2b2a", .24)]
    b += [slab(t, t + .32, n - .3, n + .05, 0, 2.98, brick, pattern="brick") for t in (10.5, 13.75)] + [slab(10.5, 14.1, n - .4, .6, 0, .2, "#7a4038")] + leaf(P, 1.65, .95, .2, 2.4, "#8a4426", "#5f301c") + lit(F, [(2.62, 1.29, 1.1, 2.7, 2), (5.63, .86, 1.1, 2.7, 1)], oak, glass="#5d6a74") + gate_panel(wall(3.0, n, 14.15), .15, 2.15, 2.6, "#8a4426", "#6d331c", 7) + lit(L, [(3.0, 1.2, 1.1, 2.6, 2), (6.8, 1.2, 1.1, 2.6, 2)], oak) + lit(((z, f), (a, f)), [(3.0, 1.4, 1.0, 2.5, 2), (7.6, 2.0, .2, 2.4, 3), (11.6, 1.3, 1.0, 2.5, 2)], oak)
    b += [sheet(t, t + .72, .7, 1.9, 3.8 + .677 * 1.8 + .16, 3.8 + .677 * 3.0 + .16, "#cfd6d8", over=0, thick=.05) for t in (6.7, 7.6)] + stack(12.6, 4.0, 5.9, 7.0, "#6a4a40", .8, .6, pattern="brick") + stack(9.7, 3.4, 6.0, 6.9, "#3a3634", .2, .2) + pipes([(a + .05, n - .08), (z - .05, n - .08)], 3.7, "#3a322f") + [slab(14.6, 16.0, -4.6, n, 0, .05, "#9a8a80")]
    b += lane((9.8, -4.3), (17.6, -4.0), "pales", "#5a3a2c", None, None, 1.0, 2.6) + net((-2.0, -4.6), (9.6, -4.3), "#3f5a48", high=1.1) + bush(9.4, -2.0, .8, .9, "#6d9440") + bush(6.9, -2.4, .6, 1.2, "#4a6f38") + clump(4.6, -2.8, 1.4, 1.0, "#d8b43c", "#a5a83c") + clump(8.2, -2.6, 1.0, .7, "#7a4a5a", "#8a5a6a") + clump(13.8, -2.2, 1.3, .8, "#7a9a88", "#8aa898") + thujas((18.6, -1.5), (18.8, 9.0), 9, .8, 1.8)
    sep("440236528", "Dom z łukiem nad wejściem, ul. Krecia 2", "a low cream house under two hipped roofs of dark grey tiles: between brick pillars and under a broad cream gable an arched porch with a russet door, the garage door beside it, two roof windows; low brown pales, clipped bushes and flowers.",
        [22.9917441, 53.8326116], 8.6, 12.4, colors(cream, slate, oak, "#8a7a70", chimney="#6a4a40"), .05, b, cap=[4, 6, 3, 5], low=[(-1, 10, -2, 14, 0)], seen="the front")
    # 6
    block, shingle, red = "#d9d6c8", "#a5583f", "#8a3428"
    F, L, R = wall(13.5), left(8.3), side(13.5, 8.3)
    b = saddle(0, 13.5, 0, 4.1, 8.3, 3.55, 5.05, 3.5, 3.2, block, shingle, .55, (.45, .45)) + [q for line, n in ((F, 13.5), (L, 8.3), (R, 8.3)) for q in blockwork(line, .02, n - .02, .35, 3.2, "#c6c3b4", .25, .55)] + foot((F, L, R), .35, "#8f8a82", .02)
    b += lit(F, [(5.65, 1.2, 1.9, 3.1, 2), (10.57, 1.95, 1.6, 3.1, 3)], red, sill=red, glass="#4a4442") + [on(F, 9.6, 11.54, 2.32, 2.37, red, out=.09)] + lit(L, [(2.6, 1.2, 1.7, 3.0, 2), (5.8, 1.2, 1.7, 3.0, 2)], red) + lit(R, [(2.6, 1.2, 1.7, 3.0, 2)], red) + stack(6.0, 4.1, 4.8, 5.8, "#c48a5a", .65, .5, pattern="brick") + stack(10.4, 4.1, 4.8, 5.9, "#c48a5a", .65, .5, pattern="brick") + pipes([(.05, -.08), (13.45, -.08)], 3.1, "#6a3a30")
    grey = "#8f8878"
    b += lane((1.9, -12.6), (21.5, -13.8), "pales", grey, None, None, 1.15, 2.6) + lane((-9.0, -11.7), (-1.6, -12.4), "pales", grey, None, None, 1.15, 2.6) + gate((-.9, -12.5), (.9, -12.6), 1.15, grey, fill="iron", n=9) + [slab(t, t + .65, -12.85, -12.2, 0, 1.55, "#b56a4c", pattern="brick") for t in (-1.6, 1.0)] + clump(2.2, -.7, 1.6, .5, "#a5a87c", "#b5a87a")
    sep("440236589", "Długi biały dom pod czerwonym gontem, ul. Krecia 6", "a long low house of bare white blocks under a flat red shingle roof: two dark red windows in the front, one of them broad with small panes, two chimneys of pale brick; far back on a lawn behind weathered grey pales and two brick piers.",
        [22.9925350, 53.8325582], 13.5, 8.3, colors(block, shingle, red, "#8f8a82", chimney="#c48a5a"), 3.22, b, seen="the front")


def dworska(street):
    """The one house on Dworska that was built when the car of July 2012 came by."""
    sep = houses(street("ulica Dworska", "2012-07"))
    peach, tile, wood, choc = "#d9b595", "#6f5248", "#6a4030", "#5a3a2e"
    F, L, R = wall(12.0, 0, 2.85), ((3.0, 20.2), (3.0, 0)), ((14.85, 0), (14.9, 19.6))
    b = gabled(14.85, 20.3, (4.0, 4.0), (8.9, 6.85), peach, tile, base=3.8, front=.3, t0=2.95, over=.6, out=-.3, back=.1)
    curve = [(round(8.9 + 3.3 * cos(pi * k / 10), 2), round(5.75 + 1.45 * sin(pi * k / 10), 2)) for k in range(11)]
    b += [face(F, [(0, 3.7), (12.0, 3.7), (12.0, 4.85), (0, 4.85)], peach, out=.02, near=-.32), face(F, [(1.4, 4.8), (10.7, 4.8), (10.7, 5.75), (1.4, 5.75)], peach, out=.02, near=-.32), face(F, [(t - 2.85, y) for t, y in curve], peach, out=.02, near=-.32)]
    b += [face(F, [(t0 - 2.85, y0), (t1 - 2.85, y1), (t1 - 2.85, y1 + .1), (t0 - 2.85, y0 + .1)] if t0 < t1 else [(t1 - 2.85, y1), (t0 - 2.85, y0), (t0 - 2.85, y0 + .1), (t1 - 2.85, y1 + .1)], tile, out=.08, near=-.36) for (t0, y0), (t1, y1) in zip(curve, curve[1:])] + [on(F, s0, s1, y, y + .1, tile, out=.08, near=-.36) for s0, s1, y in ((0, 1.4, 4.85), (10.7, 12.0, 4.85), (1.4, 2.8, 5.75), (9.3, 10.7, 5.75))]
    b += [on(F, 2.9, 9.2, 4.35, 5.6, "#d8893f", out=.05)] + lit(F, [(3.2, 1.42, 1.1, 2.55, 2), (8.7, 1.49, 1.0, 2.55, 2)], wood) + foot((F, L, R), .35, "#8a5a48")
    b += lit(((3.0, 0), (3.0, 20))[::-1], [(20 - 3.15, 1.83, .97, 2.5, 3), (20 - 7.17, .95, .8, 2.5, 1), (20 - 15.97, 1.4, 1.0, 2.45, 2)], wood) + [slab(1.5, 3.0, 8.0, 11.0, 0, 2.4, wood, pattern="timber_upright"), sheet(1.0, 6.0, 7.4, 9.5, 2.55, 3.7, tile, over=0), sheet(1.0, 6.0, 9.5, 11.6, 3.7, 2.55, tile, over=0), face(((1.5, 11.0), (1.5, 8.0)), [(0, 2.4), (3.0, 2.4), (1.5, 3.55)], wood, out=0, near=-1.4)] + leaf(((1.48, 11.0), (1.48, 8.0)), 1.0, 1.3, .1, 2.2, "#4a5a5e", wood)
    for d in (4.2, 8.2, 12.8):                                                 # three-cornered eyes in the slope
        b += [face(((4.4, d + .9), (4.4, d - .9)), [(0, 4.75), (1.8, 4.75), (.9, 5.4)], "#4a5358", out=0, near=-1.0), sheet(4.2, 6.1, d - 1.1, d, 4.68, 5.5, tile, over=0, thick=.1), sheet(4.2, 6.1, d, d + 1.1, 5.5, 4.68, tile, over=0, thick=.1)]
    b += lit(R, [(2.3, 1.44, 1.2, 2.6, 3), (7.3, 1.4, 1.1, 2.5, 3), (12.6, 1.3, 1.1, 2.5, 3), (17.3, 1.4, 1.1, 2.5, 3)], "#c9c4ba", glass="#8a979c") + [on(R, 2.3 + dx + s, 2.32 + dx + s, 1.2, 2.5, "#8a8a86", out=.1) for dx in (0, 5, 10.3, 15) for s in (-.5, -.3, -.1, .1, .3, .5)] + leaf(R, 10.9, .95, .1, 2.2, "#9a6a48", wood)
    B, N, W = ((0, 26.2), (0, 20.3)), ((15.1, 20.3), (15.1, 26.2)), wall(2.9, 20.35, .05)
    b += [slab(0, 15.1, 20.3, 26.2, 3.7, 7.6, peach)] + saddle(0, 15.1, 20.3, 23.3, 26.2, 7.75, 9.85, 7.8, 7.5, peach, tile, .8, (.7, .7)) + [on(q, 0, 5.9, y, y + .2, "#8a5a44", out=.03) for q in (B, N) for y in (3.6, 6.9)]
    b += [face(q, p, "#6a4a3c", out=.04) for q in (B, N) for p in ([(1.9, 7.4), (2.6, 7.4), (2.6, 9.0), (1.9, 8.4)], [(3.3, 7.4), (4.0, 7.4), (4.0, 8.4), (3.3, 9.0)])] + lit(N, [(1.2, .85, 4.6, 5.9, 1)], WHITE) + leaf(N, 1.9, 1.35, .1, 2.35, "#9a5a34", wood) + lit(W, [(1.6, .85, 4.5, 5.9, 1)], wood) + leaf(B, 3.6, .95, .1, 2.2, "#8a5434", wood) + lit(B, [(3.0, 1.3, 3.9, 6.0, 2)], WHITE) + [slab(-1.2, 0, 21.2, 25.4, 3.55, 3.75, "#c9b09a")] + grid(((-1.15, 25.4), (-1.15, 21.2)), 0, 4.2, 3.75, 1.0, "iron", choc) + stack(3.4, 21.9, 8.4, 10.8, "#7a4038", 1.1, .8, pattern="brick")
    b += [slab(-8.0, 2.95, .0, 14.0, 0, .05, "#b5a89c")] + lane((-8.0, 14.4), (-.6, 14.4), "iron", "#3a3230", "#7a5044", ("#8a5a4a", .3), 1.2, 2.5, "#6a4a40", wide=.4) + [q for k in range(5) for q in cypress(-6.8 + 1.5 * k, 15.3, .8, 1.9)] + lane((16.6, 22.0), (16.6, 0.0), "pales", "#4a3a34", "#7a5044", ("#a59a90", .2), 1.2, 2.7, "#6a4a40", wide=.4) + cypress(9.0, -4.6, .8, 1.9) + tree(13.6, -3.0, 2.2, .9, 3.8, ("#a5b83c", "#b0c048", "#95a834"))
    sep("440236237", "Warsztat z wygiętą ścianą szczytową, ul. Dworska 1", "a peach-coloured shop and workshop whose end wall rises in steps to a flat arch above the tiled roof, with a plain orange field where the sign is; a timber porch and three-cornered roof eyes on the left, barred windows on the right; behind it a dwelling two storeys higher with a balcony and pairs of slanted attic windows. The lettering is left out.",
        [22.9644418, 53.8392306], 15.1, 26.2, colors(peach, tile, wood, "#8a5a48", chimney="#7a4038"), 3.8, b, cap=[3.3, 14.5, .4, 25.8], low=[(-1, 2.93, -1, 20.28, 0)], seen="the front and both sides")


def jana_pawla(street):
    """Aleja Jana Pawła II, the generic houses that were left."""
    sep = houses(street("aleja Jana Pawła II", "2024-08"))
    # the gable beside the timber house
    ivory, slate, oak = "#d5cbb8", "#46484c", "#5f3a28"
    U, D, R, L, G = wall(8.3), ((4.5, 0), (8.3, 3.7)), ((12.0, 3.9), (12.0, 12.8)), left(12.8), wall(3.7, 3.9, 8.3)
    b = gabled(8.3, 12.8, (4.75, 4.75), (4.15, 8.7), ivory, slate, base=2.75, over=1.15, out=.7, back=.5, verge="#33363b", thick=.18) + [slab(8.0, 8.3, .0, .3, 0, 2.8, ivory), slab(4.4, 8.3, 0, 3.9, 2.72, 2.8, "#c4baa6")] + saddle(8.2, 12.0, 3.9, 8.3, 12.8, 4.55, 7.95, 4.6, 2.75, ivory, slate, .7, (0, .6))
    b += lit(U, [(2.83, 1.46, 4.3, 5.85, 2), (5.51, 1.47, 4.3, 5.85, 2), (2.26, 1.49, 1.4, 2.9, 2)], oak, sill=oak) + [on(U, 4.1, 4.25, 7.5, 7.7, "#8a8274", out=.03)] + lit(D, [(1.1, 1.25, 1.2, 2.6, 2), (4.7, .4, 1.3, 2.5, 1)], oak) + leaf(D, 3.4, .95, .3, 2.5, "#6a3a24", oak) + [slab(5.4, 8.6, .2, 3.6, 0, .28, "#a59c8c")] + gate_panel(G, .7, 3.2, 2.25, "#5a3a2a", "#452b20")
    b += lit(R, [(4.4, 1.4, 4.6, 6.0, 2), (4.4, 1.6, 1.2, 2.6, 2)], oak) + lit(L, [(3.0, 1.4, 1.2, 2.6, 2), (8.2, 1.4, 1.2, 2.6, 2)], oak) + pipes([(.05, -.08)], 4.5, "#3a3c40") + foot((U,), .3, "#9a9080", .02) + stack(6.0, 8.0, 7.2, 9.2, "#7a5a4a", .8, .6, pattern="brick")
    iron = "#26282c"
    b += lane((-2.4, -5.2), (7.8, -5.1), "iron", iron, None, None, 1.35, 2.0) + bow_top((-2.4, -5.2), (7.8, -5.1), iron, 1.35, 2.0) + gate((8.0, -5.1), (12.4, -5.1), 1.35, iron) + ball(3.7, -1.2, 1.15, .75, 2.1) + ball(9.0, -2.2, 1.6, .5, 1.7) + clump(6.2, -3.4, 1.6, 1.4, "#7a5a4c", "#8a6a54") + clump(-1.0, -1.6, 1.6, 2.0, "#6a4448", "#7a5054") + clump(4.6, -3.4, 1.4, .6, "#5d8a3c") + tree(12.6, -8.0, 3.4, 1.5, 5.4, ("#8a9a3c", "#7a8a34", "#9aa848"))
    sep("439610341", "Dom z wysuniętym piętrem, aleja Jana Pawła II", "a tall ivory gable under dark tiles whose upper floor reaches out over a slanting wall with the entrance, held by one square pillar at the corner; a lower garage wing under its own steep roof on the right; bushes clipped into balls, iron pales with bowed tops.",
        [22.9613191, 53.8509276], 12.0, 12.8, colors(ivory, slate, oak, "#9a9080", chimney="#7a5a4a"), 2.78, b, cap=[.3, 8.0, 4.2, 12.4], low=[(8.32, 13, -1, 3.88, 0)], seen="the front")
    # dark render
    ash, coal, honey = "#77726a", "#3f3f42", "#a5672f"
    F, M, L, R = wall(8.5), wall(4.7, 4.5, 8.4), ((0, 14.4), (0, 0)), ((13.1, 4.5), (13.1, 14.4))
    b = gabled(13.1, 14.4, (3.95, 4.35), (6.95, 8.7), ash, coal, base=2.75, front=4.45, over=.8, out=.6, back=.5, verge="#2f3033") + [slab(0, 8.5, 0, 4.5, -.1, 2.8, ash), wedge(0, 8.5, 0, 4.5, 2.75, 3.1, 5.0, ash), sheet(-.7, 8.8, -.65, 4.5, 2.8, 5.2, coal, over=0)] + seams(-.6, 8.8, -.65, 4.5, 2.8, 5.2, "#4f5054", .55)
    b += gablet(3.9, 7.0, -.03, 2.8, 2.7, 3.2, 4.5, ash, coal, over=.35, out=.55) + gate_panel(F, 1.15, 3.45, 2.15, "#8f5628", "#733f1c", 5) + leaf(F, 5.6, 1.35, .1, 2.3, honey, "#7a4a22", ((.62, .74, .15, .85),)) + [slab(4.0, 7.1, -.95, 0, 2.5, 2.58, "#b5c4cc"), slab(4.2, 4.27, -.8, 0, 1.95, 2.5, coal), slab(6.85, 6.92, -.8, 0, 1.95, 2.5, coal), slab(4.4, 7.4, -.9, 0, 0, .12, "#a5a4a2")]
    b += [slab(8.35, 8.55, 3.7, 4.5, 0, 5.6, ash), slab(10.75, 10.95, 3.7, 4.5, 0, 5.6, ash)] + lit(M, [(1.25, 2.0, 2.45, 5.45, 2), (1.25, 2.0, .15, 2.35, 2)], honey, glass="#7f93a5") + lit(M, [(3.6, 1.3, .9, 2.2, 2)], honey, glass="#5d6d78") + lit(wall(13.1, 4.42), [(5.6, 1.5, 5.3, 6.0, 2)], honey, glass="#7f93a5") + lit(L, [(14.4 - 10.6, 1.4, .95, 2.4, 2), (14.4 - 5.2, 1.5, .95, 2.4, 2)], honey, glass="#5d6d78") + lit(R, [(3.0, 1.3, .9, 2.2, 2), (7.0, 1.8, .2, 2.3, 2)], honey, glass="#5d6d78")
    b += stack(2.6, 5.4, 4.8, 8.5, "#4a4a4c", 1.0, .7) + [slab(6.9, 7.05, 6 + 1.3 * k, 6.15 + 1.3 * k, 8.6, 9.2, coal) for k in range(6)] + pipes([(8.45, -.08)], 2.8, coal) + posts((-.6,), 14.0, 0, 3.2, "#5f5b54", .35)
    split = ("#5a5a5a", "#6d6d6b", "#4a4a4c", "#7f7f7c")
    b += [q for p, z in (((-3.4, -6.6), (-.6, -6.3)), ((4.0, -5.4), (7.0, -5.1)), ((8.7, -4.9), (12.9, -4.3)), ((12.9, -4.3), (17.0, -3.7))) for q in dark_stone(p, z, split)] + [slab(-.4, 3.6, -6.2, 0, 0, .05, "#a5a5a5"), slab(8.6, 12.8, -4.0, 4.4, 0, .04, "#c4b8a4")] + tree(10.6, -1.8, .9, .5, 1.2, ("#5d8a34", "#6d983e", "#4f7a2c")) + tree(12.6, -1.2, .9, .5, 1.2, ("#5d8a34", "#6d983e", "#4f7a2c")) + [slab(9.6, 10.0, -1.6, -1.3, 0, .8, "#8a7a6a")] + net((-4.6, -6.6), (-4.6, 14.0), "#3a4a40", high=1.4)
    sep("1106005587", "Dom w grafitowym tynku z oknem na dwa piętra, aleja Jana Pawła II", "a new house in dark grey render under dark seamed sheet: before its broad gable lies a lower wing with a timber-coloured garage door and a small gable over the entrance with a glass canopy; beside it a window two storeys high in frames of honey-coloured wood; low walls and piers of split dark stone.",
        [22.9609280, 53.8505132], 13.1, 14.4, colors(ash, coal, honey, "#6a665f", chimney="#4a4a4c"), 2.8, b, cap=[.3, 12.8, 4.9, 14.0], low=[(-1, 14, -1, 4.48, 0)], seen="the front and the left side")
    # 2
    sep = houses(street("aleja Jana Pawła II", "2019-06"))
    chalk, umber, maroon, brown = "#d9d5c9", "#5a4a44", "#46302e", "#5a3c34"
    F, G, L, R, W = wall(6.1, 0, 7.2), wall(4.0, 1.75), ((0, 10.6), (0, 1.7)), ((13.35, 0), (13.35, 7.0)), wall(3.2, 1.8, 4.0)
    b = villa(0, 8.6, 1.7, 10.6, 3.8, 6.9, umber, over=.85) + hipcut(4.0, 13.4, .0, 12.2, 4.45, 8.2, umber, over=.85, cuts=(("front", 6.4, 11.0, 1.7), ("right", 7.0, 9.6, 1.0))) + gablet(6.5, 10.9, -.03, 5.0, 4.4, 5.6, 7.35, chalk, umber, over=.75, out=.95) + flank(((14.4, 0), (14.4, 12)), 7.0, 9.7, 4.0, 3.0, 5.2, 6.8, chalk, umber, over=.5, out=.4)
    b += [slab(4.0, 13.35, 0, 1.8, 3.1, 4.5, chalk), slab(4.0, 4.45, 0, .45, 0, 3.15, chalk), slab(13.3, 14.4, 7.0, 9.7, 0, 4.6, chalk), slab(4.0, 7.2, -.2, 1.8, 0, .2, "#a59a90")] + [face(wall(3.2, 0, 4.0), [(.45, 2.6), (.9, 2.95), (1.7, 3.12), (.45, 3.12)], chalk, out=.0, near=-.4), face(wall(3.2, 0, 4.0), [(2.75, 2.95), (3.2, 2.6), (3.2, 3.12), (1.9, 3.12)], chalk, out=.0, near=-.4)]
    b += gate_panel(G, 1.05, 3.6, 2.15, "#4f332f", "#3b2523", 5) + leaf(W, 1.75, 1.5, .2, 2.5, "#2c2624", umber, ((.08, .3, .3, .9), (.36, .64, .15, .95), (.7, .92, .3, .9))) + arched(F, 1.5, 1.5, 4.75, 6.05, umber, "#6d7f8f", 3, .5) + [on(F, 1.35, 1.6, 6.5, 6.75, "#a5402c", out=.04)] + lit(F, [(5.0, 1.25, .9, 2.3, 2), (1.6, 1.6, .9, 2.3, 2)], umber, glass="#c9b8a8") + lit(R, [(4.2, 1.6, .9, 2.3, 2)], umber) + lit(((14.4, 7.0), (14.4, 9.7)), [(1.35, 1.4, .3, 2.4, 2), (1.35, 1.0, 4.0, 5.3, 2)], umber) + lit(L, [(3.0, 1.3, 1.0, 2.3, 2), (6.6, 1.0, 1.0, 2.3, 1)], umber)
    b += stack(3.6, 5.6, 6.2, 8.1, "#5a4038", .8, .7) + pipes([(13.3, -.1), (.05, 1.62)], 3.6, umber) + [slab(3.9, 4.0, 5.3, 5.4, 6.6, 7.3, umber)]
    pier = "#6a463c"
    b += lane((-12.0, -8.9), (-4.2, -8.9), "pales", "#3f2c28", pier, ("#6a463c", .4), 1.6, 3.8, "#5a3a32", wide=.55) + [on(((-1.6, -8.8), (3.9, -8.8)), .17 * k, .17 * k + .14, .1, 1.6, "#3f2c28", out=.02, near=-.02) for k in range(32)] + [slab(-3.4, -1.75, -9.1, -8.6, 0, 1.75, pier, pattern="brick"), slab(4.0, 5.1, -9.1, -8.6, 0, 1.75, pier, pattern="brick"), cap((-3.4, -1.75, -9.1, -8.6), 1.75, .1, "#7a5a50", .06), cap((4.0, 5.1, -9.1, -8.6), 1.75, .1, "#7a5a50", .06)] + [on(((5.2, -8.85), (6.2, -8.85)), .17 * k, .17 * k + .14, .1, 1.55, "#3f2c28", out=.02, near=-.02) for k in range(6)] + lane((6.7, -8.85), (18.5, -8.8), "pales", "#3f2c28", pier, ("#6a463c", .4), 1.6, 3.9, "#5a3a32", wide=.55)
    b += [slab(-1.4, 3.8, -8.6, 1.7, 0, .05, "#b08478")] + tree(8.6, -10.2, 2.6, 1.3, 4.2, ("#7a8a3c", "#8a7a40", "#6d8038")) + tree(-7.0, -10.2, 2.6, 1.3, 4.2, ("#7a8a3c", "#8a7a40", "#6d8038")) + spruce(-3.6, 1.0, 1.4, 2.2, "#7a9a98") + spruce(-6.0, .6, 1.3, 2.0, "#7a9a98") + cypress(12.0, -.8, .8, 1.6)
    sep("439609767", "Dom z łukowym oknem w szczycie, aleja Jana Pawła II 2", "a cream house under several hipped roofs of brown tiles: a broad gable with an arched window over a porch cut deep behind a square pillar and a flat arch, a dark ornamented door, the garage in the lower wing on the left; close dark brown pales between wide piers of brown brick. Street trees hide a part of the front.",
        [22.9606440, 53.8502184], 14.4, 12.3, colors(chalk, umber, umber, "#a59a90", chimney="#5a4038"), 3.15, b, cap=[.3, 13.0, 2.0, 10.3], low=[(-1, 7.18, -1, 1.68, 0), (13.42, 15, -1, 7.0, 0)], seen="the front")
    # the corner of Skrajna
    sep = houses(street("aleja Jana Pawła II", "2024-08"))
    lilac, felt, ochre, night, sand = "#ccd0d6", "#8a6a4c", "#a58a54", "#3a3d42", "#d5c49a"
    F, W, U, B = wall(10.4, 1.3, 3.9), ((0, 9.2), (0, 3.9)), ((4.45, 9.4), (4.45, 1.3)), wall(4.8, 0, 9.5)
    b = [slab(3.9, 14.15, 1.3, 7.3, 0, 5.3, lilac), slab(4.45, 14.15, 1.3, 9.45, 5.2, 9.35, lilac), tent([(4.1, .95), (14.5, .95), (14.5, 9.47), (4.1, 9.47)], [(9.6, 3.9), (9.6, 9.47)], 9.3, 11.0, felt), slab(3.95, 14.6, .85, .95, 9.15, 9.4, felt), on(F, 0, 10.3, 5.15, 5.28, "#6a6a6a", out=.05)]
    b += lit(F, [(.95, 1.28, 5.75, 7.2, 2), (3.5, .5, 5.85, 7.25, 1), (5.5, 1.06, 8.05, 8.6, 2), (5.3, .8, 5.3, 6.1, 1)], ochre, sill="#7a6a4c") + lit(F, [(1.0, 1.1, 2.7, 4.1, 2), (3.5, .5, 3.0, 4.1, 1)], WHITE) + [slab(9.5, 14.3, 0, 1.3, 0, 3.15, night), slab(9.4, 14.4, -.12, 1.35, 3.15, 3.27, "#2a2c30")] + lit(B, [(2.4, 1.7, 1.85, 2.75, 2)], WHITE) + [slab(14.02, 14.14, 1.18, 1.3, 3.2, 9.2, "#b58a3c")]
    b += [slab(0, 3.95, 3.9, 9.45, 4.9, 5.2, sand), slab(-.2, 4.5, 1.35, 9.45, 5.12, 5.28, "#a59a84"), slab(.2, 3.95, 1.5, 3.95, 2.35, 2.55, "#a5a29a"), slab(.25, .55, 1.5, 1.8, 0, 5.15, "#b5b0a4")] + lit(W, [(2.95, 1.45, 3.55, 5.0, 2), (2.85, .95, .95, 1.95, 1)], WHITE) + [on(W, 0, 5.3, 0, 2.5, "#a59c98", out=.02, pattern="timber_upright")] + [on(((.55, 1.6), (3.9, 1.6)), 0, 3.35, y, y + .12, "#6a5a4c", out=.03) for y in (2.9, 3.25, 3.6)]
    b += lit(U, [(1.9, 2.6, 5.9, 7.5, 3), (2.1, 1.0, 8.35, 8.85, 2), (5.8, 1.0, 8.35, 8.85, 2)], ochre) + grid(((-.15, 9.4), (-.15, 1.4)), 0, 8.0, 5.28, .95, "iron", "#8a7a5c") + grid(((-.15, 1.4), (4.4, 1.4)), 0, 4.55, 5.28, .95, "iron", "#8a7a5c") + [slab(14.15, 17.2, 0.1, 7.3, 4.6, 4.8, "#a59a84")] + grid(((14.3, .15), (17.15, .15)), 0, 2.85, 4.8, .9, "iron", "#8a7a5c") + grid(((17.15, .15), (17.15, 7.2)), 0, 7.05, 4.8, .9, "iron", "#8a7a5c") + [slab(14.15, 17.2, 1.2, 7.3, 0, 4.6, lilac)] + lit(wall(3.0, 1.2, 14.2), [(1.5, 1.4, 2.6, 4.0, 2)], WHITE)
    b += stack(9.4, 3.6, 10.4, 12.0, "#8a7a6c", .8, .6, pattern="brick") + lit(((14.15, 1.3), (14.15, 9.4)), [(4.0, 1.4, 5.8, 7.2, 2)], ochre)
    wire = "#8fa5ac"
    b += [q for k in range(7) for q in gate((-2.6 + 2.9 * k, -2.5), (.2 + 2.9 * k, -2.5), 1.35, wire, fill="iron", n=9)] + thujas((-2.4, -.8), (4.6, -.6), 7, 1.0, 3.2) + thujas((8.4, -.9), (9.8, -.9), 2, 1.0, 3.4) + spruce(6.8, -1.0, 2.4, 4.8, "#6d8a4a") + spruce(12.0, -1.3, 2.8, 4.0, "#5d7a78") + cypress(14.3, -1.0, .9, 3.0)
    sep("440236263", "Narożna połowa bliźniaka, aleja Jana Pawła II 12", "the corner half of a pale twin cube house: a plain lilac-grey wall with small ochre-framed windows set unevenly on three floors, a rain pipe the colour of brass, a dark low annexe at its foot; a room with a terrace on its roof towards Skrajna and an open concrete loggia at the corner; old wire-mesh panels in pale blue frames, thujas and spruces.",
        [22.9622815, 53.8522470], 17.2, 9.5, colors(lilac, felt, ochre, "#a5a29c", chimney="#8a7a6c"), 5.0, b, cap=[.3, 3.6, 4.2, 9.0], low=[(.0, 3.88, -1, 3.88, 0), (3.88, 18, -1, 1.28, 0), (14.2, 18, 1.28, 10, 0)], seen="the front, and the wall towards Skrajna in May 2013,")


def ball(t, d, wide, y0, y1, color=("#4f7a34", "#5d8a3e", "#446c2c")):
    """A bush clipped into a ball on a short stem."""
    return tree(t, d, wide, y0, y1, color)


def dark_stone(p0, p1, stones):
    """A low wall with a higher pier at either end, faced with split stone."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    b = [on(line, 0, long, 0, .55, stones[0], out=.15, near=-.15)] + rubble(line, .02, long - .02, 0, .53, stones[2], stones, size=.22, out=.16)[1:]
    for s in (0, long - .7):
        b += [on(line, s, s + .7, 0, 1.45, stones[0], out=.2, near=-.2)] + rubble(line, s + .01, s + .69, 0, 1.43, stones[2], stones, size=.22, out=.21)[1:]
    return b


def lipowiec(street):
    """What was left at the far end of Turystyczna."""
    sep = houses(street("ulica Turystyczna", "2024-08"))
    # Bukowa 14
    snow, navy, band, rust, night = "#e4e4e0", "#3d4650", "#7f8488", "#6a3426", "#33302f"
    F, L, R, P = wall(13.5, 0, 5.0), ((5.0, 11.1), (5.0, 0)), ((18.5, 0), (18.5, 11.1)), wall(5.4, 1.5, 8.1)
    b = [slab(5.0, 8.15, 0, 11.1, -.2, 3.5, snow), slab(13.5, 18.5, 0, 11.1, -.2, 3.5, snow), slab(8.1, 13.6, 1.5, 11.1, -.2, 3.5, snow), slab(8.1, 13.6, 0, 1.6, 2.6, 3.45, snow)] + saddle(5.0, 18.5, 0, 5.4, 11.1, 3.65, 7.85, 3.6, 3.4, snow, navy, .1, (.7, .6)) + [sheet(8.3, 19.1, -.95, -.05, 2.92, 3.6, navy, over=0, thick=.14)] + seams(4.4, 19.0, -.05, 5.4, 3.6, 7.85, "#4f5a66", .6)
    b += [on(q, a, z, y, y + .33, band, out=.02) for q, a, z in ((F, 0, 1.9), (F, 8.5, 10.2), (F, 13.1, 13.5), (R, 0, 11.1)) for y in (1.05, 1.75, 2.45)] + lit(F, [(2.71, 1.43, 1.1, 2.6, 1), (8.2, .6, 1.4, 2.6, 1)], rust, glass="#5d6d62") + gate_panel(F, 10.25, 13.05, 2.2, rust, "#532617", 5) + leaf(P, 2.5, 1.0, .25, 2.4, "#7a4030", night, ((.68, .78, .2, .85),)) + [slab(8.0, 13.6, -.7, 1.5, 0, .22, "#8f8f90"), slab(8.0, 13.6, -1.1, -.7, 0, .11, "#8f8f90")]
    b += lit(L, [(5.5, 1.4, 4.4, 5.8, 2), (3.0, 1.4, .9, 2.4, 2)], rust) + lit(R, [(4.0, 1.4, 4.4, 5.8, 2), (7.4, 1.4, 4.4, 5.8, 2), (3.0, 1.2, .9, 2.4, 2)], rust) + skylight(12.4, 2.3, (0, 3.65), (5.4, 7.85), "#9fb0b8") + stack(9.6, 5.2, 7.4, 8.3, "#4a4648", .9, .6) + stack(14.4, 3.0, 5.8, 6.7, "#b5b5b5", .35, .35) + dish(13.4, 5.0, 8.3, .3)
    b += [sheet(-.9, 5.0, 2.6, 10.4, 2.6, 3.25, "#7f878c", axis="t", over=0, thick=.1)] + posts((-.5, 2.0, 4.7), 2.9, 0, 2.6, "#eeeeec", .14) + crossrail_((-.5, 2.9), (4.7, 2.9)) + posts((-.5, 4.7), 9.6, 0, 3.0, "#eeeeec", .14) + pipes([(5.05, -.08), (18.45, -.08)], 3.4, "#33363b")
    b += net((-7.0, -9.2), (10.2, -9.6), "#4a5058", high=1.35, base=("#a5a49f", .15)) + gate((10.4, -9.6), (11.6, -9.6), 1.4, "#4a5058") + net((11.8, -9.6), (24.0, -8.8), "#4a5058", high=1.35, base=("#a5a49f", .15)) + [slab(8.0, 17.6, -9.4, -1.1, 0, .05, "#b0b0ae")] + [q for k in range(5) for q in clump(13.6 + 1.2 * k, -7.4 + .4 * (k % 2), 1.5, 1.1, "#8aa06a", ("#d8b43c", "#9ab07a")[k % 2])]
    sep("914404173", "Dom w szare pasy, ul. Bukowa 14", "a white house with grey bands across its walls under a steep roof of dark seamed sheet: a deep porch with a russet door in the middle, a brown garage door on the right, one roof window; at the left end an open white summer room with crossed rails; a mesh fence with tufts of ornamental grass.",
        [23.0370971, 53.8526888], 18.5, 11.1, colors(snow, navy, rust, "#8f8f90", chimney="#4a4648"), .05, b, cap=[8, 10, 5, 7], low=[(-1, 20, -1, 12, 0)], seen="the front")
    # the store with the drums
    steel, ply, pit = "#7f8f9c", "#c9a874", "#2c2f32"
    F, L, R = wall(17.9), left(9.4), side(17.9, 9.4)
    b = [slab(0, 17.9, 3.6, 9.4, -.2, 3.75, steel, pattern="timber_upright"), wedge(0, 17.9, 0, 9.4, 3.6, 4.65, 3.7, steel, pattern="timber_upright"), slab(0, 6.5, 0, 3.7, -.2, 3.7, steel, pattern="timber_upright"), slab(15.5, 17.9, 0, 3.7, -.2, 3.7, steel, pattern="timber_upright"), slab(6.4, 15.6, 0, 3.7, 2.3, 3.7, steel, pattern="timber_upright"), sheet(-.1, 18.0, -.15, 9.5, 4.72, 3.76, "#9aa3aa", over=0, thick=.08), slab(-.25, .02, -.05, 9.4, 0, 4.7, "#b5b0a4")]
    b += [on(F, 3.36, 4.36, .1, 2.2, ply, out=.03), on(F, 16.5, 17.0, .1, 2.15, ply, out=.03), slab(6.5, 15.5, 3.45, 3.62, 0, 2.3, pit), slab(6.5, 15.5, .1, .16, 1.35, 1.43, "#b59a5a")] + [slab(t, t + .1, .08, .18, 0, 2.3, "#b59a5a") for t in (6.6, 9.5, 12.4, 15.3)]
    for t in (8.1, 11.0, 13.9):                                                  # great drums on their rims
        rim = [(round(t + 1.05 * cos(pi * k / 8), 3), round(1.15 + 1.05 * sin(pi * k / 8), 3)) for k in range(16)]
        b += [face(((0, .5), (18, .5)), rim, "#3f4347", out=.0, near=-2.2), face(((0, .5), (18, .5)), [(round(t + .5 * cos(pi * k / 8), 3), round(1.15 + .5 * sin(pi * k / 8), 3)) for k in range(16)], "#5a6064", out=.03, near=0)]
    b += net((-6.0, -9.8), (24.0, -9.6), "#4a4e50", high=1.5) + clump(6.2, -.4, .8, 1.3, "#7a9a4c", "#8aa858") + [q for k in range(6) for q in clump(1.0 + 3.0 * k, -7.6 + .6 * (k % 2), 2.2, .55, "#a5a068", "#8f9a58")]
    sep("440042751", "Wiata z wielkimi bębnami, ul. Turystyczna", "a long store of upright grey-blue ribbed sheet with one slope falling to the back: a wide open bay with great dark drums standing in it behind a timber rail, plywood doors at both ends; rough grass and a mesh fence.",
        [23.0376606, 53.8524756], 17.9, 9.4, colors(steel, "#9aa3aa", ply, "#8a8a86"), .05, b, cap=[2, 4, 5, 7], low=[(-1, 19, -1, 11, 0)], seen="the front")


def crossrail_(p0, p1):
    """A white rail of crossed laths between the posts of a summer room."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    n = max(1, round(long / 1.3))
    g = long / n
    return [on(line, 0, long, y, y + .08, "#eeeeec", out=.03, near=-.03) for y in (.12, .92)] + [q for k in range(n) for q in (face(line, [(g * k, .15), (g * k + .09, .15), (g * (k + 1), .92), (g * (k + 1) - .09, .92)], "#eeeeec", out=.02, near=0), face(line, [(g * (k + 1) - .09, .15), (g * (k + 1), .15), (g * k + .09, .92), (g * k, .92)], "#eeeeec", out=0, near=-.02))]


DATES.update({
    "439567144": (1975, 2000, "tyre workshop under a grey sheet roof with a wing behind"),
    "1107489526": (2017, 2023, "self-service car wash of orange posts"),
    "268867028": (2010, 2017, "wedge-shaped building of a filling station"),
    "1456108900": (2020, 2025, "food store with panels of dark stone"),
    "1168894632": (2020, 2024, "end block of a retail park with a white gable on its roof"),
    "440039839": (2005, 2015, "long white service building of the border guards"),
    "440039737": (1998, 2006, "angled office of yellow and red brick with a glazed corner"),
    "440042717": (2002, 2010, "house with a lower garage under one dark roof"),
    "1191273900": (2020, 2024, "new white house with a slab carried out over the garage and the door"),
    "440236366": (1925, 1950, "blue timber house with a glazed porch"),
    "1106006267": (1950, 1985, "shed of weathered boards under a corrugated roof"),
})


def wojska(street):
    """The shops and workshops at the far end of Wojska Polskiego. Their signs and posters are left out."""
    sep = houses(street("ulica Wojska Polskiego", "2024-09"))
    # the tyre workshop
    chalk, slate, grey, dark = "#d2d1cd", "#4a4e54", "#8a8b8a", "#2b2c2e"
    F, L, R = wall(24.4), left(8.1), side(24.4, 25.7)
    b = saddle(0, 20.4, 0, 4.05, 8.1, 3.65, 6.8, 3.6, 3.4, chalk, slate, .65, (.35, 0)) + hipblocks(16.2, 24.4, 0, 25.8, 3.75, 6.7, slate, .6) + [slab(16.25, 24.35, .05, 25.7, 3.35, 3.72, chalk), sheet(9.5, 16.4, 8.0, 10.3, 3.6, 3.1, slate, over=.2)] + seams(-.3, 20.2, -.6, 4.05, 3.18, 6.8, "#5a5f66", .8)
    b += [on(F, 7.83, 10.56, .02, 2.3, dark, out=.03), on(F, 3.4, 5.8, .02, 2.4, dark, out=.03), on(F, 3.5, 4.4, .05, 2.3, "#2f5a96", out=.045), on(F, 13.9, 15.76, .02, 2.35, dark, out=.03), on(F, 14.0, 15.66, .05, 1.0, "#5a5d60", out=.045), on(F, 19.24, 22.7, .02, 2.7, dark, out=.03), on(F, 17.5, 18.42, .05, 2.35, "#6a4634", out=.05), on(F, 17.72, 18.2, 1.3, 2.1, "#c4643c", out=.065)] + foot((F, L, R), .45, grey, .012)
    b += [q for t in (11.6, 12.4, 13.1, 16.2) for q in (slab(t, t + .62, -.95, -.35, .02, .66, "#1f2022"), slab(t + .16, t + .46, -.97, -.33, .2, .5, "#8a8d90"))] + pipes([(.05, -.08), (16.6, -.08), (24.35, -.08)], 3.3, "#3a3d42") + lit(R, [(6.0, 1.2, 1.4, 2.4, 2), (12.0, 1.2, 1.4, 2.4, 2), (18.0, 1.2, 1.4, 2.4, 2)], WHITE) + [slab(0, 24.4, -5.0, 0, 0, .04, "#a9a49c")]
    sep("439567144", "Warsztat opon, ul. Wojska Polskiego", "a long white workshop under a steep roof of dark ribbed sheet, hipped at the right end, with a wing running far back behind it: open gates, an orange and brown door, stacks of tyres by the wall. The signs are left out.",
        [22.9685717, 53.8354720], 24.4, 25.8, colors(chalk, slate, WHITE, grey), 3.4, b, cap=[16.6, 24.0, .5, 25.3], low=[(-1, 16.18, 8.12, 27, 0)], seen="the front, the left gable and the right wall from up the street")
    # the car wash
    sep = houses(street("ulica Wojska Polskiego", "2026-05"))
    orange, soot, steel, clad = "#d95a2b", "#3f4650", "#c9ccce", "#4f565e"
    b = [slab(-.3, 19.5, -.35, 6.85, 4.02, 4.2, "#5a6068", top=steel)] + [slab(-.35, 19.55, d0, d1, 3.9, 4.55, soot) for d0, d1 in ((-.5, -.1), (6.55, 6.95))] + [slab(t0, t1, -.5, 6.95, 3.9, 4.55, soot) for t0, t1 in ((-.45, -.05), (19.25, 19.65))] + [slab(-.36, 19.56, d, d + .06, 3.84, 3.92, orange) for d in (-.52, 6.9)]
    for t in (.0, 4.65, 9.3, 13.95, 18.6):
        b += [slab(t, t + .55, d, d + .55, 0, 3.95, orange) for d in (0, 5.95)] + [slab(t + .2, t + .32, .55, 5.95, .75, 2.9, "#2f3439"), slab(t + .16, t + .36, .55, 5.95, .3, .36, steel), slab(t + .16, t + .36, .55, 5.95, 2.88, 2.96, steel)]
        b += [slab(t + .19, t + .33, .55 + .36 * k, .55 + .36 * k + .18, y, y + .18, "#e4e4e2") for y, s in ((.4, 0), (.58, 1)) for k in range(s, 15)] + [slab(t + .17, t + .35, 2.6, 3.9, 1.3, 2.2, "#c9ced2")]
    K, G = wall(4.4, 1.0, -5.6), ((-5.6, 4.6), (-5.6, 1.0))
    b += [slab(-5.6, -1.2, 1.0, 4.6, 0, 2.8, clad), *saddle(-5.6, -1.2, 1.0, 2.8, 4.6, 2.9, 4.2, 2.9, 2.75, clad, "#7a8086", .35, (.2, .2), .1)] + [on(K, 2.75, 3.75, .05, 2.05, "#6a7078", out=.04), on(K, 1.35, 1.95, 1.2, 2.0, "#c4423a", out=.05), on(G, .9, 2.4, 1.3, 2.3, steel, out=.04)] + joints(K, .05, 4.35, [.4 * k for k in range(1, 7)], "#454c54", .015) + [slab(-2.0, 21.0, -2.0, 8.5, 0, .05, "#b0ada8")]
    b += [slab(-8.6, -7.6, -1.6, -1.0, 0, 1.7, "#b9bcbe"), slab(-7.2, -6.7, -1.6, -1.1, 0, 1.9, "#3a3d40")]
    sep("1107489526", "Myjnia samoobsługowa, ul. Wojska Polskiego", "a self-service car wash of four open bays: orange posts carry a flat roof with a rounded dark rim, the bays are parted by dark screens with a chequered band at the foot; a little dark cabin with a gabled roof stands beside it. The signs and the billboard are left out.",
        [22.9675490, 53.8350512], 19.2, 6.5, colors(clad, "#7a8086", steel, "#8a8d90"), .05, b, cap=[1, 2, 2, 3], low=[(-1, 21, -1, 8, 0)], seen="the front and the left end")
    # the filling station
    # (a right triangle has two smallest rectangles of one size and the frame may fall on either: outlines.json has it with its sharp tip cut)
    sep = houses(street("ulica Wojska Polskiego", "2024-09"))
    zinc, seam, blue, coal = "#8f919a", "#6f717a", "#4a7fc4", "#3a3c42"
    D, L = ((.5, 0), (18.0, 18.3)), ((0, 18.3), (.3, 0))
    b = [prism([(.5, 0), (18.0, 18.3), (0, 18.3), (.1, 5.4)], 7.68, 7.82, "#6a6c74")] + joints(D, .02, 25.3, (1.6, 3.2, 4.4, 6.25), seam, .012, .03) + [on(D, s, s + .03, 0, 7.7, seam, out=.012) for s in (1.0, 2.0, 3.6, 5.0, 6.6, 8.0, 9.5, 10.9, 12.5, 13.8, 15.2, 16.7, 18.0, 19.6, 21.0, 22.6, 24.0)] + [wedge(.02, .34, 12.6, 18.3, 7.6, 7.75, 8.9, zinc)]
    b += lit(D, [(2.76, 1.5, 4.65, 6.05, 1), (5.76, 1.4, 4.65, 6.05, 1), (8.69, 1.3, 4.65, 6.05, 1), (11.65, 1.4, 4.65, 6.05, 1), (14.46, 1.35, 4.65, 6.05, 1), (17.32, 1.3, 4.65, 6.05, 1), (20.27, 1.4, 4.65, 6.05, 1), (23.3, 1.44, 4.65, 6.05, 1)], coal, glass=blue) + lit(D, [(2.79, 1.6, .1, 3.1, 2), (5.81, 1.4, .1, 3.1, 1)], coal, glass="#6d7078") + lit(D, [(20.5, 4.3, .75, 3.0, 4)], coal, glass="#4a4f57")
    b += [face(D, [(8.6, 0), (18.3, 0), (18.3, 4.05), (8.6, 4.05)], "#77757f", out=1.0, near=-.05)] + [on(D, 9.8, 17.7, .05, 3.05, "#4a4f57", out=1.02)] + [on(D, 9.8 + 7.9 * k / 6 - .03, 9.8 + 7.9 * k / 6 + .03, .05, 3.05, coal, out=1.05) for k in range(7)] + [on(D, 9.8, 17.7, 2.3, 2.38, coal, out=1.05), on(D, 7.6, 8.4, 0, 1.1, "#2f3034", out=.6), on(D, 24.2, 25.2, 0, 1.2, "#b03a30", out=.9)]
    b += [on(L, 1.6, 15.4, 2.3, 6.5, "#2b3352", out=.12), on(L, 1.5, 15.5, 2.2, 2.3, coal, out=.14), on(L, 1.5, 15.5, 6.5, 6.6, coal, out=.14), on(L, 13.6, 16.6, .0, 1.9, "#a9abb0", out=.7)] + joints(L, .02, 18.2, (1.6, 6.9), seam, .012, .03)
    sep("268867028", "Klinowy budynek stacji paliw, ul. Wojska Polskiego", "the two-storey building of a filling station, a sharp wedge in plan: grey panels with their joints, a row of eight square blue panes above, a deep portal with glazed doors below; on the short side towards the town a great dark screen, here left blank, under a corner of the wall that rises to a point. The signs and the roof over the pumps are left out.",
        [22.9640947, 53.8331009], 18.0, 18.3, colors(zinc, "#6a6c74", coal, "#5a5c62"), 7.7, b, cap=[.8, 5.0, 8.0, 17.8], seen="the long front and the side towards the town")
    # the food store
    sep = houses(street("ulica Wojska Polskiego", "2026-05"))
    fascia, stone, post = "#8d8f93", "#4f4a47", "#b0b1b2"
    F, L, R = wall(51.0), left(28.9), ((51.0, 0), (51.0, 16.7))
    b = [on(q, 0, n, 3.8, 6.62, fascia, out=.06) for q, n in ((F, 51.0), (L, 28.9), (R, 16.7))] + joints(F, .05, 50.95, (4.75, 5.7), "#7d7f83", .07, .025) + joints(L, .05, 28.85, (4.75, 5.7), "#7d7f83", .07, .025) + [on(F, 46.5, 50.95, 3.8, 6.62, "#a0a2a5", out=.075)]
    brown = ("#5d5c5b", "#4c4c4d", "#6a6866", "#424142")
    for a, z in ((8.2, 14.4), (15.0, 21.0), (21.6, 27.6), (28.2, 35.7), (36.3, 41.5), (42.1, 46.7)):
        b += rubble(F, a, z, .05, 3.8, stone, brown, size=.36, out=.02)
    b += [on(F, t, t + .55, 0, 3.8, post, out=.09) for t in (7.65, 14.4, 21.0, 27.6, 35.7, 41.5, 46.7)] + lit(F, [(4.0, 6.8, .1, 3.4, 6)], "#3f4347", glass="#6d8088") + lit(L, [(25.6, 6.0, .1, 3.4, 5)], "#3f4347", glass="#6d8088") + rubble(L, .5, 21.8, .05, 3.8, stone, brown, size=.42, out=.02)
    b += [on(F, 47.4, 50.8, .02, 3.6, "#2c2e31", out=.05), on(F, 47.9, 50.3, .5, 3.2, "#3f4246", out=.065), on(F, 47.45, 47.75, .3, 1.6, "#d8b43c", out=.08), on(F, 50.45, 50.75, .3, 1.6, "#d8b43c", out=.08), slab(51.2, 51.5, -9.0, 0, 0, 1.1, "#c4c2bd"), slab(46.6, 46.9, -9.0, 0, 0, .7, "#c4c2bd")] + [slab(-2, 46.5, -9.0, -1.5, 0, .04, "#b5b2ac"), slab(28.4, 28.9, -1.0, -.1, 0, 1.2, "#c9cbcc")] + [slab(t, t + 1.6, d, d + 1.8, 6.6, 7.3, "#a5a8aa") for t, d in ((10, 6), (22, 12), (34, 8), (44, 14))]
    sep("1456108900", "Pawilon spożywczy z ciemnym kamieniem, ul. Wojska Polskiego 65", "a low food store: over the whole front a broad band of smooth grey metal on light pilasters, between them fields of thin dark stone; a glazed entrance at the left end, the loading bay with its ramp at the right. The signs and posters are left out.",
        [22.9688527, 53.8349827], 57.5, 28.9, colors("#9a9b9d", "#a9abac", "#3f4347", "#6a6865"), 6.55, b, cap=[.3, 50.7, .3, 28.6], seen="the front")
    # the retail park
    panel, light, rust, frame = "#85868a", "#a3a4a7", "#6f3f35", "#5a3a2c"
    F, L, R, B, C = wall(60.9), left(29.4), side(61, 34.1), ((61.0, 34.1), (12.4, 34.1)), ((12.4, 29.4), (0, 29.4))
    b = [body([(24.4, 6.9), (37.2, 6.9), (30.4, 12.0)], 1.2, 33.4, "#dcdcda")] + [pitch(24.2, 6.95, 30.4, 12.02, 1.0, 33.6, "#c9cbcc", .1), pitch(30.4, 12.02, 37.4, 6.95, 1.0, 33.6, "#c9cbcc", .1)] + [on(wall(12.8, 1.2, 24.4), s, s + .04, 6.95, min(12.0, 6.95 + (s if s < 6 else 12.8 - s) * .78), "#bfc0c0", out=.02) for s in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)]
    b += [on(q, 0, n, 6.75, 7.05, "#5f6166", out=.06) for q, n in ((F, 60.9), (L, 29.4), (R, 34.1), (B, 48.6), (C, 12.4))] + [on(F, a, z, .15, 3.1, "#4f5a60", out=.04) for a, z in ((3.0, 9.0), (11.5, 18.0), (20.0, 27.0), (28.5, 35.0), (37.0, 43.5), (45.5, 52.0), (53.5, 59.0))] + [on(F, a + (z - a) * k / 4 - .04, a + (z - a) * k / 4 + .04, .15, 3.1, "#33383c", out=.055) for a, z in ((3.0, 9.0), (11.5, 18.0), (20.0, 27.0), (28.5, 35.0), (37.0, 43.5), (45.5, 52.0), (53.5, 59.0)) for k in range(5)] + [slab(1.5, 60.0, -1.6, 0, 3.35, 3.6, "#5f6166")] + [slab(t, t + .25, -1.55, -1.3, 0, 3.35, "#8f9196") for t in (2, 10.2, 19, 27.7, 36, 44.5, 52.7, 59.6)]
    b += [on(F, a, z, y, y + .7, rust, out=.03) for a, z, y in ((8.0, 11.5, 5.4), (17.5, 21.0, 4.3), (26.0, 29.0, 5.4), (35.0, 38.0, 4.3), (43.0, 46.5, 5.4), (52.0, 54.5, 4.3))] + [on(F, a, z, 3.9, 6.6, "#6d6f74", out=.05) for a, z in ((3.5, 8.0), (12.5, 17.0), (21.5, 26.0), (29.5, 34.5), (38.5, 42.5), (47.0, 51.5), (55.0, 59.0))]
    b += [on(L, 13.0, 27.2, 1.0, 5.9, frame, out=.12), on(L, 13.3, 26.9, 1.3, 5.6, "#74767b", out=.14), on(L, 17.9, 18.05, 1.3, 5.6, frame, out=.16), on(L, 22.4, 22.55, 1.3, 5.6, frame, out=.16), on(L, 13.3, 26.9, 3.4, 3.55, frame, out=.16)] + [on(L, 5.5, 6.5, .1, 2.2, "#6a6c70", out=.04)]
    b += [on(B, s, s + .35, 0, 6.8, light, out=.09) for s in range(0, 49, 6)] + [on(C, s, s + .35, 0, 6.8, light, out=.09) for s in (0, 6, 12)] + [on(B, s, s + 1.0, .1, 2.2, "#6a6c70", out=.04) for s in (3, 14, 27, 39)] + [on(C, 4.0, 5.0, .1, 2.2, "#6a6c70", out=.04)] + [on(C, .8, 5.6, 3.9, 6.9, frame, out=.12), on(C, 6.4, 11.8, 3.9, 6.9, frame, out=.12), on(C, 1.0, 5.4, 4.1, 6.7, "#74767b", out=.14), on(C, 6.6, 11.6, 4.1, 6.7, "#74767b", out=.14)] + foot((F, L, R, B, C), .35, "#5f6166", .02)
    b += lane((-2.0, 33.0), (-2.4, -3.0), "mesh", "#b0b2b4", None, ("#a9a8a4", .4), 1.4, 3.0)
    sep("1168894632", "Skrajny pawilon parku handlowego, ul. Ziemiańska 1C", "the end block of a row of shops: flat grey walls with russet strips, glazed shop fronts under a thin canopy, and on the roof a white ribbed gable that runs right through it; big boards framed in brown timber on the end towards the road, here left blank.",
        [22.9660905, 53.8348656], 61.0, 34.1, colors(panel, "#9a9ca0", "#33383c", "#5f6166"), 7.0, b, cap=[.3, 60.7, .3, 29.0], low=[(-1, 12.38, 29.42, 36, 0)], seen="the end towards the road, the rear and, from a distance, the front")


def modrzewiowa(street):
    """The border guards' station and two houses on Modrzewiowa."""
    sep = houses(street("ulica Modrzewiowa", "2024-08"))
    # the low wing
    chalk, tin, red, steel = "#c9cace", "#6a6a6e", "#8a2c30", "#4a5058"
    F, L, R = wall(12.7), left(45.0), side(12.7, 45.0)
    b = gabled(12.7, 45.0, (4.75, 4.7), (6.3, 6.95), chalk, tin, base=4.3, over=.95, out=.75, back=.7, verge="#55555a") + [face(F, [(4.6, 0), (5.7, 0), (5.7, 6.4), (4.6, 5.85)], "#a5a6ac", out=.05), face(F, [(5.7, 0), (12.7, 0), (12.7, 4.6), (6.3, 6.85), (5.7, 6.5)], "#d2d3d6", out=.025)] + foot((F, L, R), .35, "#4a4c52")
    b += lit(F, [(2.9, 1.0, 1.9, 3.2, 1)], WHITE, glass="#7d8a90") + leaf(R, 1.35, 1.0, .25, 2.55, red, "#e4e4e4") + lit(R, [(1.35, 1.0, 2.62, 3.15, 1)], WHITE) + lit(R, [(3.2, 1.1, 2.4, 3.2, 1)] + [(7.6 + 2.9 * k, 1.0, 2.4, 3.25, 1) for k in range(13)], WHITE, glass="#4d5a60") + lit(L, [(3.0 + 3.6 * k, 1.1, 1.8, 3.1, 2) for k in range(12)], WHITE)
    b += [slab(6.5, 6.58, 10, 10.08, 6.9, 9.4, "#5a5c60"), slab(6.5, 6.56, 13, 13.06, 6.9, 8.8, "#5a5c60")] + pipes([(12.78, 5.6), (12.78, 20.0), (12.78, 34.0)], 4.5, steel) + clump(18.4, 7.4, 2.4, 1.7, "#4f6f38", "#5d7f42") + spruce(17.0, 3.8, 1.8, 2.9, "#4a6a4a") + tree(4.0, -4.6, 1.8, 1.0, 2.8, ("#c4b03c", "#b0a83c", "#a5a040")) + tree(15.5, -5.2, 1.8, 1.0, 2.9, ("#8a9a3c", "#c4a03c", "#a5a040"))
    b += lane((13.0, 6.0), (27.0, 6.6), "pales", "#2f7a4a", None, ("#b5b5b0", .3), 2.0, 2.6)
    sep("440039839", "Długi biały budynek straży granicznej, ul. Modrzewiowa", "a long low service building in white and pale grey plaster under a flat gabled roof of grey ribbed sheet with deep eaves: a blank gable to the car park with one narrow window, a dark red door and a row of small high windows down the yard side.",
        [23.0351134, 53.8546096], 12.7, 45.0, colors(chalk, tin, WHITE, "#4a4c52"), 4.4, b, cap=[.3, 12.4, .3, 44.7], seen="the gable and the wall towards the yard")
    # the main building
    honey, tile, brick, green = "#c9a765", "#93463a", "#8f4638", "#2f7a4a"
    M, D, W, E = ((9.5, 0), (55.3, .9)), ((1.1, 8.0), (9.5, 0)), ((.6, 28.2), (1.1, 8.0)), ((55.3, .9), (55.0, 12.8))
    b = [tent([(-.2, 8.0), (9.2, -.9), (56.1, -.1), (55.8, 13.6), (12.6, 13.0)], [(9.0, 6.3), (55.9, 6.8)], 5.75, 10.6, tile), tent([(0, 7.6), (8.2, -.2), (14.0, 14.6), (13.5, 29.1), (-.2, 29.1)], [(6.7, 7.4), (6.7, 23.5)], 5.75, 11.0, tile)]
    b += [on(q, 0, n, 2.9, 3.45, brick, out=.025) for q, n in ((M, 45.8), (D, 11.6), (W, 20.2), (E, 11.9))] + [on(q, 0, n, 5.85, 6.05, brick, out=.03) for q, n in ((M, 45.8), (D, 11.6), (W, 20.2), (E, 11.9))] + [on(q, 0, n, 0, 1.0, brick, out=.03) for q, n in ((M, 45.8), (D, 11.6), (W, 20.2), (E, 11.9))]
    up = [(s, 1.5, 3.75, 5.6, 2) for s in (7.0, 10.6, 13.8, 17.4, 20.5, 23.5, 26.0)] + [(s, 1.6, 3.75, 5.6, 2) for s in (31.7, 35.3, 39.0, 42.8)]
    b += lit(M, up, WHITE, sill=brick, glass="#8a9aa3") + lit(M, [(s, 1.3, 1.25, 2.4, 2) for s, *_ in up], WHITE, sill=brick, glass="#8a9aa3") + [slab(36.4, 40.4, -.35, .6, 0, 6.3, brick, pattern="brick")] + lit(wall(4.0, -.35, 36.4), [(2.1, 1.7, 3.1, 6.05, 2)], WHITE, glass="#a5b5bd") + leaf(wall(4.0, -.35, 36.4), 2.1, 1.6, .1, 2.6, "#6d7d84", WHITE)
    b += lit(D, [(2.3, 2.2, 3.7, 5.5, 3)], WHITE, sill=brick, glass="#5d6d74") + [on(D, 5.2, 10.6, .9, 5.5, WHITE, out=.05), on(D, 5.3, 10.5, 1.0, 5.4, "#5d7078", out=.06)] + [on(D, 5.3 + 5.2 * k / 4 - .05, 5.3 + 5.2 * k / 4 + .05, 1.0, 5.4, WHITE, out=.075) for k in range(1, 4)] + [on(D, 5.3, 10.5, y, y + .09, WHITE, out=.075) for y in (2.9, 4.3)] + [on(D, 4.4, 11.4, 5.75, 6.0, "#a5563f", out=1.3, near=-.2)] + [q for q in grid(((D[0][0] + .72 * 4.5 + .85, D[0][1] - .69 * 4.5 - .88), (D[0][0] + .72 * 11.2 + .85, D[0][1] - .69 * 11.2 - .88)), 0, 6.7, 6.0, 1.0, "boards", "#a5665a")]
    b += [face(D, [(5.0, 5.9), (10.9, 5.9), (10.9, 7.4), (5.0, 7.4)], "#8a9ea8", out=.0, near=-2.2), face(D, [(5.0, 7.4), (10.9, 7.4), (10.9, 7.5), (5.0, 7.5)], WHITE, out=.06, near=-2.4)] + [on(D, 5.0 + 5.9 * k / 4 - .05, 5.0 + 5.9 * k / 4 + .05, 5.95, 7.45, WHITE, out=.03) for k in range(5)]
    b += lit(W, [(s, 1.4, 3.7, 5.5, 2) for s in (2.5, 7.0, 11.5, 16.0)], WHITE, sill=brick) + lit(W, [(s, 1.2, 1.25, 2.4, 2) for s in (2.5, 7.0, 11.5, 16.0)], WHITE) + lit(E, [(s, 1.4, 3.7, 5.5, 2) for s in (3.0, 8.5)], WHITE) + lit(((55.0, 12.8), (23.6, 12.2)), [(s, 1.5, y0, y1, 2) for s in (3, 7.4, 11.8, 16.2, 20.6, 25.0, 29.4) for y0, y1 in ((1.2, 2.4), (3.7, 5.5))], WHITE) + lit(((13.0, 14.4), (12.7, 28.5)), [(s, 1.4, y0, y1, 2) for s in (3, 7, 11) for y0, y1 in ((1.2, 2.4), (3.7, 5.5))], WHITE) + lit(((12.7, 28.5), (.6, 28.2)), [(s, 1.4, y0, y1, 2) for s in (3, 9) for y0, y1 in ((1.2, 2.4), (3.7, 5.5))], WHITE)
    s_ = lambda d: 5.75 + (d + .4) * .69  # noqa: E731
    b += [sheet(t, t + .95, 2.2, 3.5, s_(2.2) + .26, s_(3.5) + .26, "#b9c4ca", over=0, thick=.05) for t in (11.5, 14.2, 17.5, 20.0, 22.4, 24.7, 27.0, 29.6, 31.4, 33.1, 34.7, 40.5, 42.2, 43.9)] + [sheet(t, t + 1.9, 3.6, 5.2, s_(3.6) + .26, s_(5.2) + .26, "#b9c4ca", over=0, thick=.05) for t in (43.0, 45.6, 48.4, 51.0)]
    b += [q for t, d, h, w in ((13.0, 5.0, 11.6, 1.3), (17.5, 6.6, 11.6, .9), (21.0, 5.2, 11.8, 1.3), (29.0, 5.2, 11.8, 1.3), (36.4, 4.6, 12.4, 1.5), (40.1, 4.8, 12.6, 1.6), (44.2, 4.2, 13.2, 1.8), (50.5, 6.4, 12.0, 1.0), (4.6, 12.0, 11.8, 1.2), (5.0, 18.0, 11.8, 1.4), (8.4, 22.0, 11.6, 1.0)) for q in stack(t, d, 8.0, h, honey, w, .8, cap=honey, pattern="brick")] + [on(M, s, s + .12, .1, 5.8, brick, out=.12) for s in (4.0, 15.5, 26.6, 31.2, 45.2)] + pipes([(9.5, -.12)], 5.8, brick)
    b += lane((10.4, -6.6), (56.0, -5.6), "pales", green, None, ("#c4c4c0", .35), 2.1, 2.7) + lane((-9.0, 3.6), (3.2, -5.4), "pales", green, None, None, 2.1, 2.7) + [q for k in range(14) for q in spruce(12.0 + 3.1 * k, -3.6, 1.9, 2.9 + .35 * (k * 3 % 4), "#3f5f48")]
    sep("440039737", "Siedziba straży granicznej z przeszklonym narożnikiem, ul. Modrzewiowa 1", "a two-winged office of yellow brick banded with red under a long roof of rust-red tiles full of roof windows and tall yellow chimneys: a red brick bay with a tall window marks the middle, at the cut corner a wall of glass stands under a balcony and a glazed attic room; green pales and a row of young spruces along the car park. The boards and the banner are left out.",
        [23.0347849, 53.8550574], 55.3, 28.5, colors(honey, tile, WHITE, brick, chimney=honey), 5.95, b, cap=[14.0, 54.6, 1.4, 11.4], walls="brick", seen="the front and the cut corner")
    # 7
    cream, umber, oak, stone = "#e2d8b4", "#55494a", "#6a4632", "#5f4c44"
    F, G, L, R = wall(12.6, 0, 6.0), wall(6.0), left(10.1), side(18.6, 10.1)
    b = saddle(6.0, 18.6, 0, 5.2, 10.1, 5.0, 9.05, 5.2, 2.38, cream, umber, .75, (.45, .45)) + saddle(0, 6.1, 0, 5.2, 10.1, 3.25, 6.3, 2.5, 2.35, cream, umber, .9, (.4, 0))
    b += [on(G, .6, 5.2, .05, 2.3, "#6a5040", out=.05)] + joints(G, .65, 5.15, [.35 * k for k in range(1, 7)], "#543e30", .066) + lit(F, [(9.64, 1.46, 1.55, 3.1, 2), (3.0, 1.4, 1.55, 3.1, 2)], oak, sill=oak, glass="#5d6d66") + [on(F, 5.5, 7.2, 0, 3.6, stone, out=.04)] + rubble(F, 5.5, 7.2, 0, 3.6, stone, ("#6d5850", "#54443e", "#7a655c"), size=.3, out=.045)[1:] + leaf(F, 6.35, 1.0, .5, 2.7, "#5f2f28", oak) + [slab(11.4, 13.4, -.9, 0, 0, .45, "#8f8a84")]
    b += [sheet(t, t + .8, 1.2, 2.3, 5.0 + .78 * 1.2 + .16, 5.0 + .78 * 2.3 + .16, "#b9c4c8", over=0, thick=.05) for t in (9.9, 10.8, 13.1, 14.0)] + lit(R, [(3.0, 1.2, 5.6, 7.0, 2), (6.6, 1.2, 5.6, 7.0, 2)], oak) + [slab(18.6, 21.2, 2.4, 7.4, 2.9, 3.1, "#5f5a58"), slab(18.6, 21.0, 2.6, 7.2, 0, 2.9, cream)] + lit(wall(2.4, 2.6, 18.6), [(1.2, 1.4, .2, 2.5, 2)], oak) + pipes([(6.05, -.1), (18.55, -.1)], 4.6, "#5a3a30") + lit(((6.0, 10.1), (6.0, 0)), [(5.0, 1.0, 6.9, 7.9, 1)], oak)
    iron, pier = "#33333a", "#6a5450"
    b += lane((.6, -6.8), (9.6, -6.8), "iron", iron, pier, ("#7a6660", .3), 1.35, 3.0, "#5a4640", wide=.5) + gate((9.9, -6.8), (11.1, -6.8), 1.4, iron) + lane((11.4, -6.8), (18.4, -6.6), "iron", iron, pier, ("#7a6660", .3), 1.35, 3.4, "#5a4640", wide=.5) + [q for k in range(6) for q in clump(19.6 + 1.7 * k, -6.4, 2.2, 1.9, "#4f7f34", "#5d8f3e")] + tree(9.2, -3.2, 3.6, .8, 4.4, ("#5d7f5a", "#6d8f68", "#4f704e"))
    sep("440042717", "Dom z garażem pod jednym ciemnym dachem, ul. Modrzewiowa 7", "a cream house under a steep roof of dark brown tiles with two pairs of roof windows, and a lower garage of the same shape beside it with a brown door; a strip of dark stone frames the entrance; iron pales between dark brick piers and a high clipped hedge.",
        [23.0345226, 53.8556295], 18.6, 10.1, colors(cream, umber, oak, "#7a6a60"), 2.4, b, cap=[.3, 5.8, .3, 9.8], low=[(6.02, 20, -1, .02, 0)], seen="the front")
    # the new one opposite
    snow, coal, iron = "#e4e6e8", "#3a3f45", "#33373b"
    F, H, L, R = wall(4.35), wall(4.2, 1.5, 4.35), left(11.8), side(8.5, 11.8)
    b = gabled(8.5, 11.8, (4.55, 4.35), (4.1, 8.05), snow, coal, base=3.0, front=.0, over=.65, out=1.0, back=.4, verge="#2f3338") + [slab(4.35, 9.7, -.55, 1.6, 2.72, 3.1, snow), slab(0, 4.35, -.55, 0, 2.72, 3.1, snow), slab(-.02, .5, -.55, 0, 0, 2.75, snow), slab(9.2, 9.7, -.55, -.1, 0, 2.75, snow), slab(3.75, 4.35, -.55, 0, 0, 2.75, snow)]
    b += gate_panel(F, .65, 3.55, 2.35, "#7a7d82", "#696c71", 6) + lit(H, [(2.9, 1.3, .85, 2.5, 2)], iron, glass="#6d7d84") + leaf(H, .85, .95, .1, 2.2, iron, iron) + lit(wall(8.5), [(4.95, 1.5, 3.2, 5.4, 2)], iron, glass="#8a9aa3") + [slab(4.0, 6.0, -.5, 0, 3.1, 3.13, "#4a4e52")] + lit(R, [(4.0, 1.8, .2, 2.4, 2), (8.4, 1.4, .9, 2.4, 2)], iron) + lit(L, [(9.0, 1.0, 1.4, 2.2, 1)], iron) + foot((F, L, R), .3, "#4a4e52", .02)
    b += [lying(1.0, 5.4, 2.6, 6.9, .2 + 1.15 * k, 1.25 + 1.15 * k, "#1f2a44", lift=.16) for k in range(5)] + [lying(1.2, 5.6, 2.0, 6.35, 8.8, 9.5, "#9fb0b8", lift=.16)] + stack(2.2, 6.6, 5.8, 8.1, "#4a4d50", .8, .8) + stack(3.4, 10.4, 7.0, 8.4, "#4a4d50", .6, .5) + net((-1.4, -4.6), (-1.6, 14.0), "#33383c", high=1.5, base=("#a5a49f", .2)) + net((-1.4, -4.6), (2.6, -5.2), "#33383c", high=1.5) + [slab(-.6, 9.6, -4.0, -.55, 0, .04, "#c4b08e")] + clump(3.6, -4.2, 2.2, .7, "#33363a", "#4a4e52")
    sep("1191273900", "Nowy biały dom z wysuniętą płytą, ul. Modrzewiowa", "a new white house with a steep gable under dark seamed sheet: a thin white slab on square posts runs out over the grey garage door and the recessed entrance, a balcony door without its rail opens above it; solar panels on the left slope, builder's bags by the gate.",
        [23.0351516, 53.8555828], 8.5, 11.8, colors(snow, coal, iron, "#4a4e52", chimney="#4a4d50"), 3.05, b, cap=[.3, 8.2, .3, 11.5], low=[(4.37, 10, -1, 1.48, 0)], seen="the front and the left wall")


def bystra(street):
    """Two timber buildings on Bystra."""
    sep = houses(street("ulica Bystra", "2012-07"))
    teal, pale, red, white, low_ = "#5f8383", "#8aa5a5", "#9a3f3a", "#dcdcd4", "#7a9a9c"
    F, P, L = wall(11.0, 1.8), wall(3.1, 0, 4.15), ((0, 9.4), (0, 1.8))
    R = ((11.0, 1.8), (11.0, 9.4))
    b = grained([q for q in saddle(0, 11.0, 1.8, 5.6, 9.4, 3.35, 6.55, 3.35, 2.6, pale, red, .5, (.3, .3), .1)], pale, "timber_upright") + seams(-.25, 11.25, 1.3, 5.6, 2.95, 6.55, "#833430", .85)
    b += [on(q, 0, n, .85, 2.75, teal, out=.02, pattern="timber") for q, n in ((F, 11.0), (L, 7.6), (R, 7.6))] + [on(q, 0, n, .25, .85, low_, out=.04) for q, n in ((F, 11.0), (L, 7.6), (R, 7.6))] + [on(q, 0, n, .83, .9, "#4f7072", out=.06) for q, n in ((F, 11.0), (L, 7.6), (R, 7.6))] + [on(q, s, s + .14, .25, 2.75, "#4f7072", out=.05) for q, n in ((F, 11.0), (L, 7.6), (R, 7.6)) for s in (0, n - .14)]
    b += lit(F, [(2.22, .85, 1.0, 2.25, 2), (8.73, .85, 1.0, 2.25, 2)], white, case=white, wide=.14, out=.05) + lit(R, [(1.9, .9, 1.0, 2.3, 2), (5.3, .9, 1.0, 2.3, 2)], white, case=white, wide=.13, out=.05) + lit(L, [(5.1, .75, 1.0, 2.3, 2), (1.6, .75, 1.0, 2.3, 2)], white, case=white, wide=.13, out=.05) + [on(q, s - .5, s + .5, y, y + .05, white, out=.11) for q, s, y in ((F, 2.22, 1.85), (F, 8.73, 1.85), (R, 1.9, 1.9), (R, 5.3, 1.9), (L, 5.1, 1.9), (L, 1.6, 1.9))]
    b += lit(R, [(3.7, .8, 3.7, 4.55, 3)], white, out=.05, glass="#33393a") + [on(R, 3.3, 4.1, 4.2, 4.25, white, out=.11)] + lit(L, [(3.9, .5, 3.7, 4.6, 1)], white, out=.05, glass="#5a625f")
    b += [slab(4.15, 7.25, 0, 1.85, .1, .95, low_), slab(4.15, 7.25, 0, 1.85, .95, 2.5, "#8d9a9a"), sheet(3.75, 7.65, -.35, 1.9, 2.45, 2.95, red, over=0, thick=.08)] + [q for line, n in ((P, 3.1), (((7.25, 0), (7.25, 1.8)), 1.8), (((4.15, 1.8), (4.15, 0)), 1.8)) for q in [on(line, s, s + .07, .95, 2.5, white, out=.03) for s in [n * k / round(n / .26) for k in range(round(n / .26))] + [n - .07]] + [on(line, 0, n, y, y + .06, white, out=.035) for y in (.95, 1.5, 1.95, 2.42)]]
    b += [on(P, 1.05, 2.05, .15, 2.2, white, out=.07), on(P, 1.53, 1.57, .2, 2.15, "#a9a9a2", out=.095), *[on(P, s, s + .3, 1.25, 2.0, "#7d8a8a", out=.085) for s in (1.13, 1.66)], *[on(P, s, s + .3, .35, 1.05, "#c4c4bc", out=.08) for s in (1.13, 1.66)], slab(4.3, 7.1, -.35, 0, 0, .12, "#a5a199")]
    b += stack(5.2, 5.6, 6.3, 7.4, "#7a6a5a", .75, .6, cap="#8a7a68", pattern="brick") + [slab(1.0, 1.05, 5.55, 5.6, 6.5, 9.2, "#6a6c6c"), on(((.4, 5.57), (1.7, 5.57)), 0, 1.3, 8.6, 8.63, "#6a6c6c"), on(((.6, 5.57), (1.5, 5.57)), 0, .9, 9.0, 9.03, "#6a6c6c")] + pipes([(.05, 1.6), (11.0, 1.6)], 3.0, "#8aa0a5", .12)
    b += net((-2.4, -3.4), (13.0, -2.2), "#6a4a3a", high=1.25, gap=3.4) + clump(-1.4, 3.6, 1.8, 1.9, "#6d8a4a", "#7a9a54") + clump(1.0, 1.3, 1.2, .3, "#8a9a5c")
    sep("440236366", "Niebieski drewniany dom z przeszklonym gankiem, ul. Bystra", "a small timber house painted blue: level boards between corner strips above a paler boarded base, white cased windows, a low glazed porch with thin white bars and a double panelled door under its own slope of red sheet; pale upright boards in both gables; a red seamed roof and an old brick chimney.",
        [23.0002225, 53.8402928], 11.0, 10.9, colors(pale, red, white, "#a5a199", chimney="#7a6a5a"), .05, [slab(0, 11.0, 1.8, 9.4, -.4, 2.65, pale)] + b, cap=[2, 4, 4, 6], low=[(-1, 12, -1, 12, 0)], seen="the front and both gables")
    # the shed
    board, zinc = "#6a6058", "#a5aab0"
    F, L, R = wall(8.6), left(5.3), side(8.6, 5.3)
    b = [wedge(0, 8.6, 0, 5.3, 2.0, 2.3, 3.15, board, pattern="timber_upright"), sheet(-.35, 8.95, -.35, 5.6, 2.27, 3.22, zinc, over=0, thick=.06)] + [on(F, s, s + .05, .02, 2.25, "#544b44", out=.02) for s in (1.7, 3.6, 5.1, 6.6)] + [on(F, 4.05, 4.95, 1.5, 2.15, "#b5b04a", out=.03)] + lit(F, [(7.9, .55, 1.6, 2.05, 1)], WHITE) + [on(L, .2, 5.2, 2.2, 2.32, "#c9c4b4", out=.03)] + lit(L, [(1.6, .3, .9, 1.9, 1)], WHITE, glass="#4a4642")
    b += [q for k in range(5) for q in (slab(1.2 + .2 * k, 4.8 + .1 * k, -.7 + .08 * k, -.35 + .04 * k, .08 * k, .08 * k + .07, "#a58a64"),)] + logs(-3.0, -.6, 2.6, .9, 8) + [slab(-3.2, -1.0, 2.5, 3.6, .9, 1.0, "#8a4a40")] + clump(6.6, -1.4, 1.6, .5, "#6d9a3c", "#7aa848") + clump(8.8, -1.2, 1.4, .6, "#6d9a3c", "#7aa848")
    sep("1106006267", "Szopa z szarych desek, ul. Bystra", "a low shed of weathered upright boards under one slope of corrugated sheet: a patch of yellow-green board, a tiny window at the end, a pile of timber under a red cover; vegetables grow up to its wall.",
        [22.9995772, 53.8401791], 8.6, 5.3, colors(board, zinc, WHITE, "#5a524a"), 2.1, b, cap=[.2, 8.4, .2, 5.0], walls="timber_upright", seen="the long wall and the left end")


DATES.update({
    "896780255": (1980, 1995, "holiday house in white siding under steep roofs"),
    "896780260": (1980, 1995, "holiday house of russet timber under steep corrugated roofs"),
    "896788193": (1982, 1998, "holiday house with dark shutters under steep roofs"),
    "1104997337": (1920, 1939, "manor-like lodge with a columned portico and eyebrow windows in its roof"),
    "384184342": (1985, 2010, "timber-clad inn with porches and a later dining room"),
    "440042734": (1985, 2000, "roadside shop with two dormers"),
    "1563108062": (2025, 2026, "sheet-metal hall, newer than the measurement of 2025"),
    "439594843": (1950, 1975, "small white house under one falling roof"),
    "439595283": (1990, 2010, "row of boarded sheds"),
    "1106006219": (1970, 1990, "store of white blocks"),
    "439594840": (1970, 1990, "long two-storey outbuilding of white blocks"),
    "237779528": (1985, 2005, "shed of green corrugated sheet"),
    "440049949": (1975, 1990, "house in pale siding with a balcony and a terrace"),
    "440049548": (1960, 1980, "pink house under a broken roof with a balcony over its bay"),
    "440039706": (1900, 1939, "long railway house in pale siding"),
    "440042661": (1900, 1939, "timber railway house with green window surrounds"),
    "289951317": (1970, 1990, "station outbuilding of rock-faced blocks"),
    "268867019": (2008, 2016, "boat works hall with a corner of blue glass"),
    "649275301": (2012, 2022, "tent hall with blue walls"),
    "649275267": (2008, 2018, "blue hall with a low front range"),
    "482064587": (1980, 2000, "porter's lodge with a deep ribbed fascia"),
    "375501007": (1970, 1985, "store building 142 metres long, split among many firms"),
})


def shuttered(line, spec, frame, leaf_, glass="#4d575c"):
    """Windows with an open shutter on either side."""
    b = lit(line, spec, frame, glass=glass)
    return b + [on(line, a, a + w * .42, y0 - .04, y1 + .04, leaf_, out=.05) for s, w, y0, y1, _n in spec for a in (s - w / 2 - w * .42 - .08, s + w / 2 + .08)]


def eyebrow(t, d, y, r, roof, pane, *, deep=2.6):
    """A half-round window lying in the roof under a curved cover."""
    arc = lambda q, z=0.0: [(round(t + q * cos(pi * k / 10), 3), round(y + z + q * .82 * sin(pi * k / 10), 3)) for k in range(11)]  # noqa: E731
    line = ((0, d), (40, d))
    return [face(line, arc(r + .16, -.02), roof, out=.18, near=-deep), face(line, arc(r - .06), pane, out=.2, near=0)] + [on(line, t - .03, t + .03, y, y + r * .72, "#5a4a42", out=.215)]


def halfhip(t0, t1, d0, d1, eave, ridge, drop, color, *, over=.5, ends=.5, thick=.14):
    """A gabled roof along the street whose two peaks are cut off by small hips `drop` metres high."""
    m, half = (d0 + d1) / 2, (d1 - d0) / 2
    k = (ridge - eave) / half
    c, yc = drop / k, ridge - drop
    a, z, r = t0 - ends, t1 + ends, lambda *v: [round(q, 3) for q in v]
    loft = lambda axis, rect, e0, e1, lo, hi: dict(shape="loft", axis=axis, rect_m=r(*rect), from_m=round(lo, 3), to_m=round(hi + thick, 3), ends_m=[r(*e0[:2], e0[2], e0[2] + thick), r(*e1[:2], e1[2], e1[2] + thick)], color=color, top=color)  # noqa: E731
    low = eave - k * over
    return [loft("d", (a, z, d0 - over, m - c), (a, z, low), (a, z, yc), low, yc), loft("d", (a, z, m - c, m), (a, z, yc), (a + c, z - c, ridge), yc, ridge),
            loft("d", (a, z, m, m + c), (a + c, z - c, ridge), (a, z, yc), yc, ridge), loft("d", (a, z, m + c, d1 + over), (a, z, yc), (a, z, low), low, yc),
            loft("t", (a, a + c, m - c, m + c), (m - c, m + c, yc), (m - .02, m + .02, ridge), yc, ridge), loft("t", (z - c, z, m - c, m + c), (m - .02, m + .02, ridge), (m - c, m + c, yc), yc, ridge)]


def across(t0, t1, points, color, **more):
    """A solid with a convex section given as (into the plot, height), running along the street from t0 to t1."""
    return face(((t1, 0), (t1, 10)), points, color, out=0, near=t0 - t1, **more)


def gwiezdna(street):
    """The holiday houses of Gwiezdna that show between their trees."""
    sep = houses(street("ulica Gwiezdna", "2013-05"))
    # 1
    white, rust, wood = "#e2e2dc", "#8a5a50", "#5a342a"
    F, L, M = wall(6.0, 0, 1.8), ((1.8, 4.5), (1.8, 0)), wall(2.4, 4.5, 7.8)
    b = [slab(0, 10.0, 4.5, 11.2, 0, 4.1, white), slab(1.8, 7.8, 0, 4.6, 0, 3.6, white)] + saddle(0, 10.0, 4.5, 8.2, 11.2, 5.2, 8.2, 4.6, 4.0, white, rust, .5, (.5, .5)) + gablet(1.8, 7.8, 0, 7.6, 3.5, 4.3, 7.9, white, rust, over=.6, out=.6) + [sheet(9.9, 13.5, 4.3, 11.3, 3.5, 2.75, "#9a9a96", axis="t", over=0), wedge(10.0, 13.3, 4.5, 11.2, 0, 3.45, 2.75, white, axis="t"), sheet(7.6, 10.2, 3.3, 4.6, 3.3, 4.3, rust, over=0)]
    b += [q for line, n, y in ((F, 6.0, 4.2), (wall(5.5, 4.5, 7.8), 5.5, 2.7)) for q in joints(line, .03, n - .03, [.3 * k for k in range(1, int(y / .3))], "#cfcfc8", .012, .02)]
    b += lit(F, [(1.6, 1.3, 1.1, 2.5, 2), (4.4, 1.3, 1.1, 2.5, 2), (3.0, 1.5, 4.6, 5.9, 2)], wood) + leaf(M, 1.1, 1.0, .85, 2.95, wood, WHITE) + steps(8.2, 9.8, 2.6, 4.5, .85, 5, "#8a7a70", "#3a3a3a") + gate_panel(wall(3.3, 4.5, 10.0), .6, 2.9, 2.1, "#5a3a30", "#46302a", 4) + lit(L, [(2.2, 1.0, 1.1, 2.4, 2)], wood) + lit(((13.3, 4.5), (13.3, 11.2)), [(3.4, .9, 1.4, 2.1, 1)], wood) + lit(((0, 11.2), (0, 4.5)), [(3.2, 1.2, 1.1, 2.4, 2), (3.4, 1.0, 4.6, 5.8, 2)], wood)
    b += stack(3.0, 8.0, 7.6, 9.2, "#8a5a48", .8, .7, pattern="brick") + [slab(9.6, 13.2, -10.0, 4.4, 0, .05, "#9a9086")] + lane((-6.0, -10.4), (6.6, -10.4), "pales", "#6a2f34", "#6a2f34", None, 1.3, 2.8, "#6a2f34", wide=.14) + gate((6.9, -10.4), (8.0, -10.4), 1.35, "#6a2f34", fill="iron", n=7) + gate((8.3, -10.4), (13.0, -10.4), 1.35, "#6a2f34", fill="iron", n=26) + lane((13.3, -10.4), (20.0, -10.4), "pales", "#6a2f34", "#6a2f34", None, 1.3, 2.8, "#6a2f34", wide=.14) + clump(15.6, -2.0, 3.0, 2.0, "#5d8a3c", "#6d9a48")
    sep("896780255", "Biały dom letniskowy ze stromymi dachami, ul. Gwiezdna 1", "a holiday house in white level siding under very steep rust-brown roofs: a gable to the street, beside it a dark door up a few steps in the angle of the walls, and a low garage under a lean-to roof. A great spruce hides most of the gable, whose windows are guessed.",
        [23.1014476, 53.8395219], 13.3, 11.2, colors(white, rust, wood, "#8a7a70", chimney="#8a5a48"), .05, b, cap=[3, 5, 6, 8], low=[(-1, 15, -1, 12, 0)], seen="the right part of the front")
    # 5
    rusty, tin, cream = "#9a5a34", "#6a5246", "#cfc0a4"
    F, S, G = wall(8.8), ((11.1, 1.8), (11.1, 9.7)), ((0, 11.6), (0, 0))
    b = [slab(0, 8.8, 0, 11.6, 0, 3.8, rusty, pattern="timber"), slab(8.7, 11.1, 1.8, 9.7, 0, 3.4, rusty, pattern="timber")] + grained(gabled(8.8, 11.6, (4.1, 4.2), (4.5, 8.8), rusty, tin, base=3.7, over=.55, out=.9, back=.5, verge="#3f3634"), rusty, "timber")
    b += grained([q for q in saddle(4.6, 11.1, 1.8, 6.4, 9.7, 3.9, 8.5, 4.6, 3.3, rusty, tin, .7, (0, .5))], rusty, "timber") + [sheet(t, t + .05, 1.0, 6.4, 3.2, 8.62, "#5a443a", over=0, thick=.05) for t in (9.3, 9.8, 10.3, 10.8, 11.3)]
    b += lit(F, [(2.4, 1.4, 1.2, 2.6, 2), (6.2, 1.4, 1.2, 2.6, 2), (4.4, 1.5, 4.7, 6.0, 2)], "#4a2f22") + lit(S, [(2.2, .9, 2.0, 2.9, 1), (5.4, 1.2, 1.2, 2.5, 2), (4.4, .9, 4.6, 6.2, 1)], "#3a2c26") + [on(S, 1.2, 3.2, .1, 3.3, cream, out=.03)] + lit(S, [(2.2, .9, 2.0, 2.9, 1)], "#3a2c26", out=.06) + lit(G, [(3.0, 1.2, 1.2, 2.5, 2), (8.0, 1.2, 1.2, 2.5, 2)], "#4a2f22") + stack(4.4, 9.4, 7.8, 9.8, "#8a5a48", .8, .7, pattern="brick")
    b += spruce(2.4, -4.2, 4.8, 8.8, "#3f5f44") + clump(9.6, -1.4, 2.2, 2.4, "#4a6a3c", "#557844") + cypress(12.0, 1.4, .8, 3.2) + cypress(12.4, 3.4, .8, 3.4) + clump(8.0, -4.4, 2.2, 1.4, "#7a9aa0", "#8aa8ac") + thujas((19.0, -4.0), (19.6, 9.0), 10, 1.6, 3.6) + [slab(13.0, 16.4, -7.0, 14.0, 0, .05, "#a59a90")] + gate((12.8, -8.0), (16.6, -8.0), 1.35, "#6a4a40", n=22)
    sep("896780260", "Drewniany dom letniskowy pod stromym dachem, ul. Gwiezdna 5", "a holiday house of russet level boards under very steep corrugated brown roofs that cross each other; a pale strip with a small dark window on the right gable. A spruce hides the gable to the street, whose windows are guessed.",
        [23.1016261, 53.8398089], 11.1, 11.6, colors(rusty, tin, "#4a2f22", "#7a6a60", chimney="#8a5a48"), .05, b, cap=[4, 6, 4, 6], low=[(-1, 12, -1, 13, 0)], seen="the right half")
    # 6
    mauve, plum, dark = "#b0a298", "#5f4c50", "#3a2e2e"
    F, L, N = wall(9.8), ((0, 6.2), (0, 0)), ((4.6, 10.3), (4.6, 6.2))
    b = saddle(0, 9.8, 0, 3.3, 6.2, 4.1, 8.4, 4.0, 3.0, mauve, plum, .55, (.4, .45)) + [slab(4.6, 9.8, 6.0, 10.3, 0, 3.6, mauve), slab(0, 9.8, .02, 6.2, 2.9, 3.6, mauve)] + rear(4.6, 9.8, 3.4, 10.3, 3.5, 4.1, 8.6, mauve, plum, over=.55, out=.45) + [wedge(3.0, 6.4, .3, 3.2, 3.4, 5.6, 6.6, plum), sheet(2.8, 6.6, 0, 3.3, 5.6, 6.9, plum, over=0)]
    b += shuttered(F, [(1.9, .95, 1.1, 2.55, 2), (4.6, .95, 1.1, 2.55, 2), (7.6, .95, 1.1, 2.55, 2)], dark, dark) + lit(wall(3.4, .3, 3.0), [(1.7, 2.6, 4.2, 5.4, 4)], dark) + shuttered(L, [(3.1, 1.15, 1.05, 2.4, 2)], dark, dark) + lit(L, [(3.0, .95, 4.6, 6.0, 1)], dark) + [face(L, [(2.45, 6.95), (3.35, 6.95), (2.9, 7.75)], dark, out=.05)]
    b += leaf(N, 1.4, .95, .6, 2.6, dark, "#5a4a46") + steps(3.0, 4.6, 7.8, 9.8, .6, 3, "#8a7f78") + lit(N, [(3.1, .8, 1.2, 2.4, 1)], dark) + lit(((9.8, 0), (9.8, 10.3)), [(2.6, 1.1, 1.1, 2.5, 2), (7.4, 1.1, 1.1, 2.5, 2), (3.1, 1.0, 4.6, 6.0, 1)], dark) + stack(6.2, 5.2, 7.4, 9.4, "#9a5a48", .8, .7, pattern="brick") + pipes([(.06, -.1)], 3.6, dark)
    b += [q for k in range(5) for q in clump(-1.0 + 2.4 * k, -4.8, 3.0, 1.2, "#4f7a34", "#5d8a3e")] + tree(-3.8, 1.0, 3.6, 1.0, 7.0, ("#8aa06a", "#9ab07a", "#7a905c")) + [slab(-2.2, -.9, 1.2, 4.2, 0, 2.2, "#5a8a34", shape="bush")] + net((-6.5, 9.0), (-6.0, -2.0), "#9aa0a0", high=1.5)
    sep("896788193", "Dom letniskowy z okiennicami, ul. Gwiezdna 6", "a holiday house of warm grey plaster under steep dark violet tiles: windows with dark shutters, a small three-cornered window in the peak of the gable, a long dormer above the garden front, a wing with the door behind.",
        [23.1018588, 53.8393027], 9.8, 10.3, colors(mauve, plum, dark, "#8a7f78", chimney="#9a5a48"), 3.0, b, cap=[.3, 9.5, .3, 5.9], low=[(-1, 4.58, 6.22, 12, 0)], seen="the garden front and the gable")


def sejny(street):
    """The road to Sejny: a lodge, an inn, a shop and a new hall."""
    sep = houses(street("Szosa do Sejn", "2026-05"))
    # the lodge
    buff, coral, white, bark, field = "#cfc8a8", "#b5504a", "#e4e2d8", "#4a3a34", ("#8a8474", "#a09a88", "#6f6a5e", "#b0a894")
    F, P, L, R = wall(22.3, 2.0), wall(6.0, 0, 8.1), ((0, 13.6), (0, 2.0)), ((22.3, 2.0), (22.3, 13.6))
    b = villa(0, 22.3, 2.0, 13.6, 4.15, 8.7, coral, over=.7) + [slab(8.1, 14.1, 0, 2.1, .7, .82, "#a59c8c"), slab(8.1, 14.1, .0, 2.1, -.9, .7, field[0])] + [slab(t, t + .42, .0, .42, .8, 3.9, white) for t in (8.1, 13.68)] + [slab(8.0, 14.2, -.05, 2.1, 3.85, 4.2, white), body([(7.9, 4.2), (14.3, 4.2), (11.1, 6.95)], 0, 5.0, white), pitch(7.35, 3.75, 11.1, 7.0, -.35, 5.4, coral, .14), pitch(11.1, 7.0, 14.85, 3.75, -.35, 5.4, coral, .14)] + ringed(P, 3.0, 5.35, .62, "#5a5048", "#3a3f40")
    b += [q for line, s0, s1, y in ((F, .02, 8.0, 1.35), (F, 14.2, 22.28, 1.35), (P, .02, 2.0, .7), (P, 4.0, 5.98, .7), (L, .02, 11.5, 1.35), (R, .02, 11.5, 1.35)) for q in rubble(line, s0, s1, -.8, y, "#8f8878", field, size=.4)]
    b += lit(F, [(3.0, 1.45, 1.8, 3.35, 2), (.95, 1.3, 1.8, 3.35, 2), (17.1, 1.35, 1.85, 3.4, 2), (19.9, 1.45, 1.85, 3.4, 2), (9.1, .85, 1.85, 3.3, 1), (12.9, .85, 1.85, 3.3, 1)], bark, sill=bark) + leaf(F, 10.9, 1.35, .82, 3.3, "#4a2f28", bark, ((.12, .42, .5, .9), (.58, .88, .5, .9))) + lit(F, [(1.0, .8, .35, .75, 1), (3.0, .8, .35, .75, 1)], bark) + steps(9.7, 12.3, -2.2, 0, .8, 6, "#8f8a80", "#8a5a44", base=-.4)
    b += [q for a, z in ((8.5, 9.7), (12.3, 13.7)) for q in grid(((a, .1), (z, .1)), 0, z - a, .82, .95, "pales", "#8a5a44")] + [q for t in (3.7, 6.3, 16.2, 18.7) for q in eyebrow(t, 4.2, 5.85, .95, coral, "#2f2a2a")]
    b += stack(1.8, 6.0, 5.4, 7.3, "#8a8278", 1.4, .8, pattern="brick") + stack(4.8, 5.0, 6.0, 8.6, "#dcd8cc", .8, .8) + stack(8.6, 8.0, 8.2, 9.2, "#8a8278", .7, .6) + stack(14.4, 8.0, 8.2, 9.3, "#6a5a50", .7, .6, pattern="brick") + stack(17.6, 5.0, 6.0, 8.7, "#dcd8cc", .7, .7) + stack(20.2, 6.2, 5.2, 7.5, "#c4b8a8", 1.6, .8)
    b += lit(L, [(3.0, 1.2, 1.85, 3.35, 2), (8.4, 1.2, 1.85, 3.35, 2)], bark) + lit(R, [(3.0, 1.2, 1.85, 3.35, 2), (8.4, 1.2, 1.85, 3.35, 2)], bark) + pipes([(7.9, 1.9), (14.3, 1.9), (22.25, 1.9)], 4.0, "#6a6460") + [slab(4.6, 4.68, -2.6, -2.52, 0, 7.4, "#d9d9d6")]
    b += lane((-6.0, -14.0), (28.0, -14.4), "pales", "#6a4f3c", None, None, 1.3, 4.8)
    sep("1104997337", "Leśniczówka z kolumnowym gankiem, Szosa do Sejn", "a manor-like lodge on a high base of field stone under a hipped roof of light red sheet tiles: a white portico with a three-cornered gable and a round window over the entrance steps, two pairs of half-round eyebrow windows in the roof, many tall chimneys; brown pales along the road.",
        [23.0910172, 53.8663032], 22.3, 13.6, colors(buff, coral, bark, field[0], chimney="#dcd8cc"), 3.95, b, cap=[.4, 21.9, 2.4, 13.2], low=[(-1, 24, -1, 1.98, 0)], seen="the front")
    # the inn
    timber, slate, chalk, night, post = "#8f4f2c", "#4a4644", "#d5d6d6", "#33302e", "#a5683a"
    F, E, T = wall(18.7, 0, 6.0), ((24.7, 0), (24.7, 4.9)), wall(14.4, 4.55, 2.6)
    NE, SE = ((0, 17.2), (0, 4.6)), ((18.5, 17.2), (0, 17.2))
    b = [slab(0, 18.5, 4.6, 17.2, 0, 3.2, chalk), slab(0, 18.5, 4.6, 17.2, 3.2, 5.0, timber, pattern="timber")] + grained(saddle(0, 18.5, 4.6, 11.0, 17.2, 5.2, 11.2, 5.4, 4.9, timber, slate, .5, (1.5, .4)), timber, "timber") + grained(gablet(5.4, 15.4, 4.55, 10.6, 4.0, 5.9, 10.5, timber, slate, over=.7, out=.9), timber, "timber") + grained(gablet(.6, 4.4, 4.55, 8.6, 4.8, 5.7, 7.6, timber, slate, over=.5, out=.7), timber, "timber")
    b += [slab(12.9, 23.9, 12.0, 23.0, 0, 3.2, chalk), slab(12.9, 23.9, 12.0, 23.0, 3.2, 5.0, timber, pattern="timber")] + grained(rear(12.9, 23.9, 11.0, 23.0, 4.9, 5.3, 10.5, timber, slate, over=.8, out=.9), timber, "timber")
    b += [slab(6.0, 24.7, 0, 4.9, 0, 3.85, "#e0e1e2"), slab(5.85, 24.85, -.15, 4.95, 3.85, 4.05, night)] + lit(F, [(2.0, 3.0, 1.05, 3.45, 5), (5.5, 3.1, 1.05, 3.45, 5), (9.1, 3.2, 1.05, 3.45, 5), (12.9, 3.0, 1.05, 3.45, 5), (16.6, 3.1, 1.05, 3.45, 5)], night, glass="#5d6d70") + lit(E, [(2.45, 3.6, 1.05, 3.45, 5)], night, glass="#5d6d70") + foot((F, E), .95, "#b9bcc0", .02)
    b += [q for p, z, n in (((6.0, .1), (24.6, .1), 18.6), ((24.6, .1), (24.6, 4.8), 4.7)) for q in grid((p, z), 0, n, 4.05, 1.0, "pales", "#7a5a34")] + lit(wall(18.5, 4.5), [(8.6, 1.6, 4.1, 6.2, 2), (12.2, 1.6, 4.1, 6.2, 2), (10.4, 1.0, 7.2, 8.2, 1), (2.5, 1.0, 5.3, 6.3, 2)], night)
    b += lit(NE, [(7.6, 1.5, 5.3, 6.7, 2), (4.0, 1.5, 5.3, 6.7, 2), (3.0, 2.0, 1.4, 3.3, 1)], night) + [on(NE, 1.9, 4.1, 1.3, 3.3, "#d5d2c8", out=.07)] + leaf(NE, 7.4, 1.6, .4, 2.7, "#3f4a44", "#5a3a28") + [on(NE, .0, 12.6, .9, 4.6, timber, out=.02, pattern="timber")] + leaf(NE, 7.4, 1.6, .9, 3.2, "#3f4a44", "#5a3a28")
    b += [face(NE, [(6.4 - .08, 7.4), (6.4 + .08, 7.4), (6.4 + .08, 11.0), (6.4 - .08, 11.0)], post, out=1.3, near=1.1), on(NE, 2.7, 10.1, 7.3, 7.5, post, out=1.3, near=1.1)] + [face(NE, [(6.4 + s * .1, 7.5), (6.4 + s * .35, 7.5), (6.4 + s * 2.2, 9.2), (6.4 + s * 1.9, 9.2)] if s > 0 else [(6.4 - .35, 7.5), (6.4 - .1, 7.5), (6.4 - 1.9, 9.2), (6.4 - 2.2, 9.2)], post, out=1.3, near=1.12) for s in (1, -1)]
    b += [sheet(-3.4, .1, 4.4, 20.6, 3.9, 5.0, slate, axis="t", over=0), sheet(-3.4, 12.9, 17.2, 20.8, 4.9, 4.0, slate, over=0), slab(-3.1, 0, 4.8, 20.4, 0, .6, chalk, top="#a59a90"), slab(0, 12.9, 17.2, 20.4, 0, .6, chalk, top="#a59a90")]
    b += [q for t, d in ((-2.9, 5.0), (-2.9, 8.4), (-2.9, 12.0), (-2.9, 15.8), (-2.9, 20.2), (1.4, 20.2), (5.2, 20.2), (9.0, 20.2), (12.7, 20.2)) for q in [slab(t - .13, t + .13, d - .13, d + .13, .6, 4.0, post)]] + [q for t in (1.4, 5.2, 9.0) for q in (face(((12.9, 20.2), (-3, 20.2)), [(12.9 - t + .1, 3.0), (12.9 - t + .1, 3.25), (12.9 - t + .75, 3.9), (12.9 - t + .95, 3.9)], post, out=.06, near=-.06),)]
    b += [q for p, z, n in (((-2.95, 20.2), (-2.95, 14.0), 6.2), ((-2.95, 10.2), (-2.95, 5.0), 5.2), ((12.7, 20.3), (-2.9, 20.3), 15.6)) for q in grid((p, z), 0, n, .6, .95, "pales", timber)] + steps(-4.4, -3.1, 10.4, 13.8, .6, 1, "#a5a29c") + lit(SE, [(8.0, 1.0, 1.4, 3.0, 1), (11.4, 1.0, 1.4, 3.0, 1), (15.0, 1.0, 1.4, 3.0, 1)], night) + grained(rear(3.0, 7.0, 13.6, 17.25, 5.0, 6.0, 8.0, timber, slate, over=.5, out=.6), timber, "timber") + lit(((7.0, 17.27), (3.0, 17.27)), [(2.0, 1.0, 5.9, 7.0, 1)], WHITE)
    S, Q = ((23.9, 23.0), (12.9, 23.0)), ((23.9, 12.0), (23.9, 23.0))
    b += lit(S, [(2.4, .6, 1.2, 2.6, 1), (3.8, .6, 1.2, 2.6, 1), (6.0, 1.2, 1.4, 2.8, 2), (8.4, 1.2, 1.4, 2.8, 2), (3.8, 1.2, 4.0, 5.4, 2), (7.2, 1.2, 4.0, 5.4, 2)], night) + lit(Q, [(3.0, 1.2, 1.2, 2.6, 2), (7.6, 1.2, 1.2, 2.6, 2)], night) + lit(((18.5, 4.6), (18.5, 12.0)), [(3.8, 1.4, 5.6, 7.0, 2)], night)
    b += stack(3.8, 8.0, 7.6, 12.6, "#c4c2bc", 1.0, .8) + stack(16.2, 12.6, 9.4, 12.2, "#c4c2bc", 1.0, .8) + stack(1.4, 11.4, 10.6, 12.8, "#8a8a88", .9, .8) + dish(1.4, 10.4, 13.2, .45, color="#7a4a40") + [slab(4.2, 5.0, 3.6, 4.4, .1, .9, "#b5b5b2"), slab(5.1, 5.9, 3.6, 4.4, .1, .9, "#b5b5b2")]
    sep("384184342", "Gościniec z podcieniami, Przewięź 7", "a large inn of russet boards over white plaster under steep dark roofs: at the end towards the crossing a gable with an open truss over a porch on braced posts that runs on along the yard side; towards the road a gabled middle, and before it a later white dining room with broad windows and a terrace with a boarded rail on its flat roof. The lettering is left out.",
        [23.0937832, 53.8682232], 24.7, 17.2, colors(timber, slate, night, "#b9bcc0", chimney="#c4c2bc"), .05, b, cap=[4, 6, 8, 10], low=[(-1, 26, -1, 18, 0)], seen="the dining room towards the road and its end, the gable towards the crossing in October 2023, and the yard side")
    # the shop
    lemon, sage, moss, kerb = "#dcd2ac", "#9ab08a", "#4f6a56", "#4a5f4c"
    F, R, L = wall(14.5), side(14.5, 7.6), left(7.6)
    b = halfhip(0, 14.5, 0, 7.6, 3.75, 6.4, 1.2, moss, over=.6, ends=.6) + [across(0, 14.5, [(0, 3.3), (7.6, 3.3), (7.6, 3.7), (5.2, 5.15), (2.4, 5.15), (0, 3.7)], lemon)]
    b += [q for a, z in ((3.7, 6.3), (8.4, 11.0)) for q in gablet(a, z, .55, 3.6, 3.6, 5.0, 5.95, "#a5b39a", moss, over=.4, out=.5)] + [q for a in (3.7, 8.4) for q in lit(wall(2.6, .55, a), [(1.3, 2.0, 4.1, 4.95, 2)], "#4a3a30")]
    b += [on(F, 2.9, 11.3, .36, 2.85, sage, out=.022)] + lit(F, [(4.93, 2.25, .65, 2.18, 2), (9.69, 2.3, .6, 2.2, 2)], "#4a332a", case="#88a07a", wide=.1, out=.04) + leaf(F, 7.25, 1.3, .3, 2.15, "#3a2c28", "#88a07a", ((.1, .46, .1, .92), (.54, .9, .1, .92))) + foot((F, R, L), .35, kerb, .022) + [slab(6.0, 8.5, -.9, 0, 0, .25, "#a59a8c")] + lit(L, [(3.8, 1.2, 1.1, 2.3, 2)], "#4a332a")
    b += [on(R, 1.0, 2.1, 2.0, 3.0, "#d9dada", out=.4), on(R, 1.6, 2.5, .6, 1.4, "#c9cbcb", out=.35)] + pipes([(14.45, -.1), (.05, -.1)], 3.5, "#3a4a3e") + [prism([(t + .28 * cos(pi * k / 4), -.6 + .28 * sin(pi * k / 4)) for k in range(8)], 0, .85, "#2f4a9a") for t in (12.6, 13.2, 13.8)] + [slab(-3.6, 1.6, -4.6, -1.0, 0, .04, "#a5988c")] + [q for t in (-3.0, -1.0) for q in (slab(t, t + .8, -3.6, -2.8, .7, .75, "#6a4a38"), slab(t + .36, t + .44, -3.24, -3.16, 0, .7, "#33302e"))]
    sep("440042734", "Sklep przy skrzyżowaniu w Przewięzi, Przewięź 9", "a low yellow shop under a clipped green sheet roof with two small gabled dormers: a pale green field on the front frames two broad shop windows and the door, a dark green base; café tables beside it. The sign is left out.",
        [23.0932140, 53.8677486], 14.5, 7.6, colors(lemon, moss, "#4a332a", kerb), 3.35, b, cap=[.3, 14.2, .3, 7.3], seen="the front and its right corner")
    # the hall
    zinc, trim, pit = "#8f9194", "#a9abad", "#33363a"
    F, L, R = wall(21.9), left(22.0), side(21.9, 22.0)
    b = gabled(21.9, 22.0, (5.4, 5.4), (10.95, 7.5), zinc, "#7a7d80", base=5.1, over=.15, out=.15, back=.15, verge=trim) + [on(F, 7.15, 14.75, .05, 4.5, "#a5a7aa", out=.04), on(F, 7.25, 14.65, .05, 3.5, pit, out=.055), on(F, 7.25, 14.65, 3.5, 4.4, "#6a6d70", out=.065)] + [on(q, s, s + .04, 0, 5.2, "#7f8184", out=.012) for q, n in ((F, 21.9), (L, 22.0), (R, 22.0)) for s in (1.2, 5.6, 16.4, 20.0)] + lit(F, [(16.9, 1.2, .9, 1.7, 1)], "#5a5d60") + [on(F, 9.1, 9.4, 6.2, 6.5, pit, out=.03)] + foot((F, L, R), .3, "#7a7c7e")
    b += [on(((-14.0, -13.0), (61.0, -13.0)), 2.2 * k - .1, 2.2 * k + .1, 0, 2.15, "#a5a298", out=.09, near=-.09) for k in range(35)] + [on(((-14.0, -13.0), (61.0, -13.0)), 0, 75.0, .02, 2.05, "#aaa79d", out=.03, near=-.03)] + joints(((-14.0, -13.0), (61.0, -13.0)), 0, 75.0, [.2 * k for k in range(1, 10)], "#8f8c82", .045, .03)
    sep("1563108062", "Nowa szara hala, Szosa do Sejn", "a new hall of grey sheet panels with a low gable to the road: a broad open gate, one small window; a tall fence of ribbed concrete slabs before it. It is newer than the height measurement of 2025, so its heights are read off the picture.",
        [23.0518008, 53.8527889], 21.9, 22.0, colors(zinc, "#7a7d80", "#5a5d60", "#7a7c7e"), 5.15, b, cap=[.3, 21.6, .3, 21.7], seen="the gable above its fence")


def retmanska(street):
    """What is left on Retmańska, a narrow sandy lane, and one outbuilding on Słodowa."""
    sep = houses(street("ulica Retmańska", "2012-07"))
    # the small house
    lime, wine, white = "#d9d9d4", "#8a3438", "#ecebe6"
    F, L, R = wall(8.4), left(7.6), ((8.4, 0), (8.4, 4.4))
    b = [wedge(0, 8.4, 0, 4.4, 1.9, 3.35, 2.0, lime, axis="t"), wedge(0, 6.6, 4.3, 7.6, 1.9, 3.35, 2.3, lime, axis="t"), sheet(-.3, 8.75, -.35, 4.6, 3.42, 1.98, wine, axis="t", over=0), sheet(-.3, 6.9, 4.5, 7.8, 3.42, 2.24, wine, axis="t", over=0)]
    b += lit(F, [(3.0, .95, .55, 1.75, 2), (6.4, 1.45, .4, 1.6, 3)], white, case=white, wide=.08) + [on(F, 0, 8.4, -.1, .12, "#a5a49c", out=.03)] + [on(R, 0, 4.4, 0, 1.9, "#c4c4be", out=.012)] + pipes([(8.45, -.12)], 1.9, "#7a3034") + stack(4.4, 2.2, 2.6, 4.1, "#c4bfb0", .6, .5, pattern="brick") + lit(L, [(3.6, .9, .9, 2.0, 2)], white)
    b += [q for t, w, h in ((.4, 2.4, 3.0), (-1.2, 2.2, 2.7), (1.3, 1.2, 1.9)) for q in clump(t, -.6, w, h, "#7a9a3c", "#8aaa48")] + clump(3.0, -.8, 1.1, 1.0, "#5d7a3c") + clump(5.6, -.7, 1.2, 1.2, "#5d7a3c", "#6d8a48") + clump(7.6, -.7, 1.0, .7, "#5d7a3c") + bow_top((.0, -3.8), (3.0, -3.8), "#8a5a38", .9, 3.0)
    sep("439594843", "Niski biały domek pod spadzistym dachem, ul. Retmańska", "a small house of rough white render under one dark red roof that falls along the wall from left to right: two white windows close to the ground, a brick chimney, a vine over the left corner.",
        [22.9962453, 53.8397897], 8.4, 7.6, colors(lime, wine, white, "#a5a49c", chimney="#c4bfb0"), 1.95, b, cap=[.3, 6.3, .3, 4.2], low=[(6.62, 9, 4.42, 9, 0)], seen="the wall to the lane")
    # the boarded sheds
    ginger, zinc, red = "#a5682f", "#c4c8ca", "#8a3a34"
    F, R = wall(13.6), ((13.6, 0), (13.6, 6.1))
    b = [slab(0, 13.6, 0, 3.8, -.3, 2.4, ginger, pattern="timber"), slab(9.75, 15.7, 3.7, 7.2, -.3, 2.3, "#b5b4ae"), sheet(-.3, 13.95, -.5, 4.0, 2.5, 2.42, zinc, over=0, thick=.07), sheet(9.6, 15.9, 3.9, 7.5, 2.46, 2.3, "#9aa0a2", over=0, thick=.07)] + [on(F, 0, 13.6, 2.18, 2.42, "#8a5426", out=.05)]
    b += [on(F, 3.3, 5.6, 0, 2.15, "#26221f", out=.03), on(F, 6.4, 7.5, 0, 2.15, "#2c2824", out=.03), slab(5.5, 5.58, -1.0, 0, .1, 2.0, red), on(F, 5.6, 6.4, 0, 2.18, "#9a6030", out=.045, pattern="timber"), slab(6.4, 7.4, -.9, -.1, .1, 1.15, "#4f8a62"), slab(6.35, 7.45, -1.0, 0, 1.15, 1.25, "#5a9870")] + [on(R, s, s + .06, 0, 2.3, "#8a5426", out=.05) for s in (0, 1.2, 2.4, 3.7)]
    b += clump(1.2, -1.2, 3.2, 2.1, "#5d7a4c", "#6d8a58") + clump(3.0, -1.4, 2.0, 1.3, "#5d7a4c", "#6d8a58") + [on(((8.0, -1.6), (12.6, -1.4)), .3 * k, .3 * k + .24, .0, .55 + .3 * sin(pi * k / 15), "#4a5a48", out=.05, near=-.05) for k in range(16)] + lane((13.9, -1.4), (18.0, -.6), "pales", "#5a4a40", None, None, 1.2, 2.2)
    sep("439595283", "Rząd drewnianych komórek, ul. Retmańska", "a row of low sheds of ginger-coloured level boards under one flat roof of white corrugated sheet: two dark openings, a dark red door left open, a green bin, a thuja leaning over the left end.",
        [22.9968491, 53.8402474], 15.7, 7.3, colors(ginger, zinc, "#5a3a24", "#8a8278"), .05, b, cap=[2, 4, 1, 3], low=[(-1, 17, -1, 8, 0)], seen="the front and the right end")
    # the store of blocks
    block, joint, rust = "#c4c2bc", "#a9a7a0", "#6a3a30"
    F, R, L = wall(6.0), side(6.0, 7.3), left(7.3)
    b = [sheet(-.1, 6.15, -.12, 7.4, 2.58, 2.4, "#5a4a46", over=0, thick=.08), on(F, -.05, 6.05, 2.4, 2.66, "#5a3a34", out=.1)] + [q for line, n in ((F, 6.0), (R, 7.3), (L, 7.3)) for q in blockwork(line, .02, n - .02, 0, 2.4, joint, .24, .5)]
    b += [on(F, .5, 2.6, .05, 1.95, rust, out=.05), on(F, 1.53, 1.57, .05, 1.95, "#4a2820", out=.065)] + [on(F, .55, 2.55, y, y + .05, "#4a2820", out=.065) for y in (.4, 1.6)] + [on(F, 3.0 - .5 + .0, 5.9, 2.0, 2.4, "#b0aea6", out=.02), on(F, 4.1, 4.95, .75, 1.8, "#2c2826", out=.03), on(F, 3.95, 4.95, .7, 1.25, "#8a6a4c", out=.06, pattern="timber")]
    sep("1106006219", "Murowany składzik z pustaków, ul. Retmańska", "a flat-roofed store of white blocks under a brown edge: double brown doors with iron bands, a square opening half closed with a board.",
        [22.9967442, 53.8401980], 6.0, 7.3, colors(block, "#5a4a46", rust, "#a5a39c"), 2.45, b, cap=[.2, 5.8, .2, 7.1], seen="the front and the right wall")
    # the long outbuilding on Słodowa
    sep = houses(street("ulica Słodowa", "2024-09"))
    silk, seam, brick, tin = "#d2d2cc", "#b0b0a8", "#94483a", "#8f959a"
    W, F, N, R = ((0, 24.1), (0, 6.5)), wall(3.9, 0, 2.0), ((5.9, 24.1), (0, 24.1)), side(5.9, 24.1)
    b = [slab(2.0, 5.9, 0, 6.5, -.3, 2.3, silk), slab(0, 5.9, 6.5, 24.1, -.3, 3.4, silk), slab(2.0, 5.9, 1.6, 6.5, 2.2, 3.4, silk)]
    for d0, d1, a0, a1, y0, y1 in ((1.6, 6.6, 2.0, 5.9, 4.0, 4.4), (6.5, 15.0, 0, 5.9, 3.95, 4.7), (15.0, 24.1, 0, 5.9, 4.6, 6.2)):
        b += [wedge(a0, a1, d0, d1, 3.3, y0, y1, silk, axis="t"), sheet(a0 - .55, a1 + .15, d0 - .1, d1 + .1, y0 - .05, y1 + .06, tin, axis="t", over=0, thick=.09)]
    b += [sheet(1.7, 6.1, -.4, 1.7, 2.2, 2.75, "#9a4a3a", over=0, thick=.08)] + leaf(F, .8, .95, .05, 2.0, brick, "#7a3a30") + lit(F, [(2.5, .8, .95, 1.95, 2)], "#7a3a30") + lit(wall(3.9, 1.6, 2.0), [(2.2, .9, 2.85, 3.7, 2)], "#7a3a30")
    b += [q for line, n, y in ((W, 17.6, 3.8), (N, 5.9, 4.4), (((5.9, 6.5), (5.9, 24.1)), 17.6, 4.2), (((5.9, 0), (5.9, 1.6)), 1.6, 2.2), (((5.9, 1.6), (5.9, 6.5)), 4.9, 4.0), (F, 3.9, 2.2), (((2.0, 6.5), (2.0, 0)), 6.5, 2.2)) for q in blockwork(line, .02, n - .02, 0, y, seam, .26, .55)]
    b += [q for s, w in ((2.7, 2.3), (9.4, 1.7), (11.6, 1.7), (14.6, 2.2)) for q in (on(W, s - w / 2, s + w / 2, .05, 2.4, brick, out=.05), on(W, s - .02, s + .02, .05, 2.4, "#6a3026", out=.065))] + [on(W, 5.2, 6.4, .05, 2.3, "#3a3230", out=.03)] + lit(W, [(7.4, .8, 1.0, 2.1, 1), (8.2, .8, 2.9, 3.6, 1), (4.0, .8, 3.2, 3.9, 1), (13.2, .8, 2.9, 3.6, 1)], "#7a3a30") + [on(W, 15.6, 16.6, 2.6, 3.75, brick, out=.05), on(((2.0, 6.5), (2.0, 1.6)), 3.4, 4.3, 2.4, 3.75, brick, out=.05)]
    b += lit(N, [(1.7, .95, 4.0, 5.05, 2), (2.8, 1.0, 1.65, 2.95, 2)], "#7a3a30") + [on(N, 1.9, 4.6, -.3, .75, brick, out=.05), slab(1.1, 4.2, 24.1, 24.9, .8, .9, tin)] + [slab(.4, 2.2, 5.6, 6.5, 2.35, 2.5, "#8a8a86")] + clump(.9, 4.6, 2.4, 2.4, "#6d9a34", "#7aa840") + clump(.6, 3.2, 1.8, 1.7, "#6d9a34", "#7aa840") + spruce(-1.4, 23.0, 1.2, 3.4, "#7a9a88")
    iron = "#26282c"
    b += gate((-1.8, -8.0), (3.4, -8.4), 1.5, iron) + lane((-4.4, -7.8), (-2.0, -8.0), "slats", "#8a6a34", None, None, 1.35, 2.4) + lane((3.7, -8.4), (10.0, -9.0), "slats", "#8a6a34", None, ("#a5a29a", .2), 1.35, 2.6)
    sep("439594840", "Długa oficyna z białych pustaków, ul. Słodowa", "a long outbuilding of bare white blocks whose lean-to roof rises in steps towards the river street: a row of red-brown double doors and small dark windows down the yard side, a hay door above; a lower room with a red roof at the near end; ivy in the corner.",
        [22.9988947, 53.8423354], 5.9, 24.1, colors(silk, tin, "#7a3a30", "#a5a39c"), .05, b, cap=[3, 5, 8, 10], low=[(-1, 7, -1, 25, 0)], seen="the near end with the yard side, and the far end from Piwna in May 2013,")


def nadbrzezne(street):
    """A shed on Prądzyńskiego and two houses by the river at the end of it."""
    sep = houses(street("ulica Generała Prądzyńskiego", "2024-09"))
    moss, green, bark = "#7d8a6c", "#3f5a4a", "#9a5638"
    F, R, L = wall(8.0), side(8.0, 7.0), left(7.0)
    b = [across(0, 8.0, [(0, 1.3), (7.0, 1.3), (7.0, 1.95), (4.9, 2.65), (0, 1.55)], green, pattern="timber_upright"), sheet(-.4, 8.35, -.45, 4.9, 1.5, 2.72, moss, over=0, thick=.06), sheet(-.4, 8.35, 4.9, 7.4, 2.72, 1.86, moss, over=0, thick=.06), slab(-.4, 8.4, 4.75, 5.05, 2.74, 2.84, "#a9b0b0")] + [sheet(round(-.4 + .25 * k, 2), round(-.35 + .25 * k, 2), -.45, 4.8, 1.56, 2.76, "#6d7a5e", over=0, thick=.03) for k in range(36)]
    b += [on(R, 2.3, 5.9, .02, 2.05, bark, out=.03, pattern="timber"), face(R, [(3.4, 2.0), (6.0, 2.0), (4.9, 2.55)], bark, out=.03, pattern="timber"), on(R, .9, 2.1, .02, 1.75, "#4a3a34", out=.04), on(R, 6.2, 6.9, .02, 1.9, "#4a3a34", out=.03)] + [slab(9.4, 12.6, 4.2, 6.6, 0, 1.3, "#2f3f8a", shape="bush"), slab(9.4, 12.4, 4.3, 6.4, 0, 1.0, "#33448f")]
    stones = ("#9a7a6a", "#b08a78", "#7a6a64", "#5a5a5e", "#a59a90")
    b += [slab(-3.0 + 1.6 * k, -1.4 + 1.6 * k, -4.4, -3.2, 0, 1.45, "#3f5a2c", top="#4a6834") for k in range(7)] + [q for p, z in (((8.4, -4.0), (10.4, -4.0)), ((10.4, -4.0), (12.0, -3.0)), ((12.0, -3.0), (12.8, -1.4))) for n in [((z[0] - p[0]) ** 2 + (z[1] - p[1]) ** 2) ** .5] for q in [on((p, z), 0, n, 0, 1.25, stones[2], out=.2, near=-.2), on((p, z), -.05, n + .05, 1.25, 1.34, "#a59a90", out=.26, near=-.26), *rubble((p, z), .01, n - .01, 0, 1.23, "#8a8078", stones, size=.45, out=.21)[1:]]] + [slab(8.0, 8.7, -4.4, -3.7, 0, 1.5, stones[0]), cap((8.0, 8.7, -4.4, -3.7), 1.5, .16, "#8a7468", .08), slab(12.5, 13.1, -1.4, -.8, 0, 1.9, stones[0]), cap((12.5, 13.1, -1.4, -.8), 1.9, .16, "#8a7468", .08)]
    sep("237779528", "Zielona szopa z blachy falistej, ul. Generała Prądzyńskiego", "a low shed of green corrugated sheet whose long slope faces the street above a clipped hedge; its end is of russet boards; beside it the curved wall of field stone at the gate of the next house.",
        [22.9943131, 53.8331199], 8.0, 7.0, colors(green, moss, "#4a3a34", "#5a5a54"), 1.4, b, cap=[.2, 7.8, .3, 6.7], seen="the front and the right end")
    # Wypusty 47a
    sep = houses(street("the river path at Wypusty", "2012-07"))
    cream, wine, bark, brick = "#d9d3b8", "#6a3a3a", "#3f2e28", "#8a5444"
    F, R, L = wall(8.5), side(8.5, 7.7), left(7.7)
    b = lane((12.6, -8.1), (15.4, -5.4), "pales", "#4a2a26", None, None, 1.35, 2.4) + lane((15.6, -5.2), (16.6, 9.0), "pales", "#4a2a26", None, None, 1.35, 2.6) + [q for k in range(5) for q in clump(13.6 + .1 * k, -.6 + 2.1 * k, 2.7, 2.5, "#33502f", "#3c5a37")]
    b += saddle(0, 8.5, 0, 3.85, 7.7, 6.6, 7.85, 4.5, 4.4, cream, wine, 1.35, (.9, .8)) + [q for line, n, y in ((F, 8.5, 6.4), (R, 7.7, 4.4), (L, 7.7, 4.4)) for q in joints(line, .03, n - .03, [.2 * k for k in range(2, int(y / .2))], "#bfb99e", .012, .018)] + joints(R, .03, 5.4, [4.6 + .2 * k for k in range(9)], "#bfb99e", .012, .018)
    b += lit(F, [(1.6, 1.75, 4.45, 6.0, 2), (6.85, 1.45, 4.6, 6.1, 2), (1.6, 1.75, 1.45, 2.85, 2), (6.85, 1.5, 1.45, 2.85, 2)], bark, case=bark, wide=.08) + leaf(F, 4.2, .85, 3.65, 5.95, "#d5d2c0", bark, ((.2, .8, .1, .92),)) + leaf(F, 4.25, .95, .75, 2.8, "#e4e2d6", bark, ((.42, .56, .2, .4), (.42, .56, .6, .8))) + lit(R, [(2.17, 1.7, 4.45, 6.2, 2), (5.6, 1.7, 1.7, 3.05, 2)], bark, case=bark, wide=.08) + lit(L, [(2.6, 1.3, 1.6, 3.0, 2), (5.4, 1.3, 4.5, 5.9, 2)], bark)
    b += [slab(1.6, 8.5, -1.3, 0, 3.35, 3.62, "#e0dcc8")] + grid(((1.65, -1.25), (8.45, -1.25)), 0, 6.8, 3.62, 1.0, "boards", bark) + grid(((1.65, 0), (1.65, -1.25)), 0, 1.25, 3.62, 1.0, "boards", bark) + grid(((8.45, -1.25), (8.45, 0)), 0, 1.25, 3.62, 1.0, "boards", bark) + dish(6.3, -1.4, 5.0, .45)
    b += [slab(1.6, 8.5, -1.9, 0, .55, .75, "#a5806a"), slab(1.6, 8.5, -.1, 0, -.4, .55, brick, pattern="brick")] + [slab(t, t + .35, -1.85, -1.5, -.4, .55, "#a56a4c") for t in (1.7, 4.4, 7.9)] + grid(((1.65, -1.85), (8.45, -1.85)), 0, 6.8, .75, 1.0, "boards", bark) + grid(((8.45, -1.85), (8.45, 0)), 0, 1.85, .75, 1.0, "boards", bark) + steps_side(1.6, -.4, -1.8, -.2, .75, 5, "#a5806a", bark) + pots(1.9, 6.8, -1.95, 1.45, 5, "#c4305a") + pipes([(8.45, -.1)], 6.2, "#4a3830")
    b += [on(((-4.0, -10.4), (2.6, -9.6)), .5 * k, .5 * k + .03, .1, 1.35, "#6a3f38", out=.02, near=-.02) for k in range(14)] + [on(((-4.0, -10.4), (2.6, -9.6)), 0, 6.6, y, y + .06, "#6a3f38", out=.03, near=-.03) for y in (.3, 1.05)] + [on(((3.0, -9.5), (12.4, -8.2)), .16 * k, .16 * k + .12, .05, 1.35, "#4a2a26", out=.02, near=-.02) for k in range(58)] + [q for t, w, h, c in ((9.4, 3.2, 1.6, "#a5b09a"), (11.8, 3.0, 2.2, "#4a6a3c"), (13.8, 2.8, 1.8, "#c48a3c")) for q in clump(t, -4.6, w, h, c, "#7a944c")] + tree(-3.4, -3.8, 3.4, .5, 4.4, ("#5d8a3c", "#6d9a48", "#4f7a34"))
    sep("440049949", "Dom w sidingu z balkonem i tarasem, ul. Wypusty 47a", "a house in cream siding under a shallow roof with one long slope to the street: a balcony with level dark boards over the width of three openings, and below it a terrace of the same length on brick posts with steps at the side and boxes of flowers; close dark pales.",
        [22.9792693, 53.8285370], 8.5, 7.7, colors(cream, wine, bark, brick), 4.42, b, cap=[.3, 8.2, .3, 7.4], seen="the front and the right wall")
    # Wypusty 49
    pink, plum, bark = "#cfa698", "#63383c", "#4a3a36"
    F, B, L, R = wall(9.3, 2.4), wall(3.3, 0, 3.2), ((0, 14.0), (0, 2.4)), ((9.3, 2.4), (9.3, 11.3))
    b = [slab(0, 9.3, 2.4, 11.3, 0, 3.0, pink), slab(0, 5.2, 11.2, 14.0, 0, 2.5, pink), across(0, 9.3, [(2.4, 2.9), (11.3, 2.9), (11.3, 4.0), (9.0, 5.8), (6.8, 7.35), (5.1, 6.45), (2.4, 3.05)], pink)]
    b += [sheet(a, z, d0, d1, y0, y1, plum, over=0, thick=.13) for a, z, d0, d1, y0, y1 in ((-.35, 3.3, 1.95, 5.1, 2.5, 6.5), (6.85, 9.65, 1.95, 5.1, 2.5, 6.5), (3.3, 6.85, 4.8, 5.1, 6.1, 6.5), (-.35, 9.65, 5.1, 6.8, 6.5, 7.45), (-.35, 9.65, 6.8, 9.0, 7.45, 5.9), (-.35, 9.65, 9.0, 11.8, 5.9, 3.7), (-.35, 5.5, 11.8, 14.4, 3.7, 2.4))]
    b += [slab(3.35, 6.8, 2.4, 5.4, 3.0, 5.5, pink), sheet(3.05, 7.1, 2.0, 6.0, 5.5, 6.7, "#6a5054", over=0, thick=.12), slab(3.2, 6.5, 0, 2.5, 0, 3.2, pink), slab(3.0, 6.8, -.2, 2.4, 3.2, 3.36, "#8a6a60")] + grid(((3.1, -.15), (6.7, -.15)), 0, 3.6, 3.36, .85, "iron", "#8a5a50") + grid(((3.1, 2.4), (3.1, -.15)), 0, 2.55, 3.36, .85, "iron", "#8a5a50") + grid(((6.7, -.15), (6.7, 2.4)), 0, 2.55, 3.36, .85, "iron", "#8a5a50")
    b += lit(wall(3.45, 2.4, 3.35), [(1.7, 2.2, 3.4, 5.1, 3)], WHITE) + lit(B, [(1.95, 2.3, 1.05, 2.5, 6)], WHITE, sill="#b5aba0") + leaf(B, .4, .55, .3, 2.5, "#e4e2de", WHITE, ((.2, .8, .4, .9),)) + lit(F, [(1.9, 1.6, 1.2, 2.45, 3), (8.1, .55, 1.1, 2.45, 1)], WHITE, sill="#b5aba0") + lit(L, [(14 - 9.9, 1.2, 4.0, 5.1, 2), (14 - 11.5, 1.2, .9, 2.2, 2), (8.4, 1.1, 1.0, 2.3, 2)], WHITE) + lit(R, [(2.6, 1.3, 1.1, 2.4, 2), (3.8, 1.1, 4.3, 5.5, 2)], WHITE)
    b += stack(3.4, 7.2, 6.6, 8.5, "#8a4438", .7, .6, pattern="brick") + pipes([(.05, 2.3), (9.25, 2.3)], 2.9, "#5a3a38") + net((-6.0, -7.0), (13.0, -8.6), "#3f6a50", high=1.35) + [q for k in range(9) for q in cypress(-5.0 + 2.1 * k, -6.2 - .17 * k, .8, 1.6 + .2 * (k % 3))]
    sep("440049548", "Różowy dom pod łamanym dachem, ul. Wypusty 49", "a pink house under a broken roof of plum-coloured sheet: a square bay with a window of six lights carries a balcony before a broad dormer with a glazed door of three parts; a wire fence with a row of young thujas.",
        [22.9790380, 53.8283913], 9.3, 14.0, colors(pink, plum, WHITE, "#b5988c", chimney="#8a4438"), .05, b, cap=[3, 5, 5, 7], low=[(-1, 10, -1, 15, 0)], seen="the front and the left gable")


def steps_side(t1, t0, d0, d1, y, n, color, bars):
    """Steps going up along the street from t0 to a landing at t1, between boarded rails."""
    g = (t1 - t0) / n
    return [slab(t0 + g * k, t0 + g * (k + 1), d0, d1, -.4, -.4 + (y + .4) * (k + 1) / n - .01, color) for k in range(n)] + [pitch(t0, y0 - .4 + .25, t1, y + y0 + .1, d0 - .06, d0, bars, .1) for y0 in (.35, .65)]


def kolejowa(street):
    """The railway houses of Kolejowa and an outbuilding of the station."""
    sep = houses(street("ulica Kolejowa", "2024-09"))
    # the pale one
    pearl, tin, dark = "#c9c4ba", "#8494a5", "#33302f"
    F, L, R = wall(18.0, 0, 1.9), ((1.9, 7.5), (1.9, 0)), ((19.9, 0), (19.9, 7.5))
    b = halfhip(1.9, 19.9, 0, 7.5, 3.95, 7.15, 1.1, tin, over=.6, ends=.35) + [across(1.9, 19.9, [(0, 3.4), (7.5, 3.4), (7.5, 3.9), (4.95, 6.0), (2.55, 6.0), (0, 3.9)], pearl)] + [q for line, n in ((F, 18.0), (L, 7.5), (R, 7.5)) for q in joints(line, .03, n - .03, [.4 + .2 * k for k in range(15)], "#b0aba0", .012, .018)] + [slab(1.7, 20.1, -.62, -.52, 3.36, 3.52, "#6a7684"), sheet(2.6, 14.0, .1, .3, 4.14, 4.3, "#6a7684", over=0, thick=.06)]
    b += lit(F, [(2.79, .75, .9, 2.45, 2), (5.96, .75, .9, 2.45, 2), (11.4, .75, .9, 2.45, 2), (15.0, .75, .9, 2.45, 2)], WHITE, case=dark, wide=.13) + leaf(F, 8.4, 1.05, .15, 2.5, "#e4e2dc", WHITE, ((.2, .8, .5, .9),)) + foot((F, L, R), .3, "#8a857a", .018) + stack(6.6, 3.75, 6.7, 7.8, "#8a857c", 1.0, .7, pattern="brick") + stack(14.6, 3.4, 6.4, 8.0, "#3f3a38", 1.0, .8, pattern="brick") + lit(R, [(3.7, 1.0, 1.0, 2.5, 2), (3.7, .8, 4.2, 5.2, 1)], WHITE, case=dark, wide=.1) + lit(L, [(3.7, .8, 4.2, 5.2, 1)], WHITE)
    b += [slab(.05, 1.9, 1.9, 5.7, 0, 2.6, "#b5ada0"), sheet(-.6, 2.0, 1.2, 6.2, 3.0, 3.3, "#b9c0c6", axis="t", over=0, thick=.08), on(wall(1.9, 1.9, 0), 0, 1.9, 0, 1.35, "#4a2c2c", out=.04, pattern="timber_upright"), slab(-.5, 1.8, .6, .7, 0, 1.3, "#4a2c2c", pattern="timber_upright")] + posts((-.45,), 1.4, 0, 3.0, "#5a3a34", .12)
    b += spruce(9.4, -4.6, 2.6, 4.2, "#4a6348") + spruce(12.4, -4.0, 2.6, 5.4, "#4a6a50") + cypress(10.6, -3.0, .9, 4.0) + tree(18.6, -5.4, 3.6, .8, 5.0, ("#b5713c", "#a5683a", "#c48248")) + [q for t in (4.0, 8.4, 12.4, 16.6) for q in bush(t, -13.6, 2.2, 2.2, "#4f6f34")] + net((-10.0, -16.6), (17.0, -17.4), "#6a463c", high=1.4, gap=5.0) + clump(1.4, -2.0, 1.2, .8, "#6d8a44", "#c45a4a")
    sep("440039706", "Dom kolejowy pod blaszanym dachem, ul. Kolejowa 9", "a long low railway house in pale siding under a blue-grey ribbed sheet roof with both peaks clipped: narrow white windows in dark surrounds, a small porch at the left end; clipped cone-shaped bushes along a wire fence. Conifers hide the right half.",
        [23.0197411, 53.8544509], 19.9, 11.7, colors(pearl, tin, WHITE, "#8a857a", chimney="#8a857c"), 3.45, b, cap=[2.2, 19.6, .3, 7.2], low=[(-1, 1.88, -1, 13, 0), (12.42, 21, 7.52, 13, 0), (-1, 9.38, 7.52, 13, 0), (9.38, 12.42, 7.52, 11.7, 3.0)], seen="the left half of the front")
    # number 10
    pine, umber, lime, tin = "#2f5044", "#4a302a", "#8ab05a", "#b9c0bf"
    F, W, L, R = wall(15.0, 0, 3.4), wall(3.4), ((3.4, 6.5), (3.4, 0)), ((18.4, 0), (18.4, 6.5))
    b = grained(saddle(3.4, 18.4, 0, 3.25, 6.5, 3.9, 6.05, 3.7, 3.3, umber, tin, .6, (.45, .45)), umber, "timber_upright") + [on(F, 0, 15.0, .55, 3.4, umber, out=.02, pattern="timber"), on(F, 0, 3.0, .55, 3.4, pine, out=.03, pattern="timber"), on(F, 0, 15.0, 0, .55, pine, out=.05, pattern="timber_upright"), slab(3.0, 18.8, -.62, -.54, 3.32, 3.44, "#a5acac")]
    b += [wedge(0, 3.4, 0, 6.4, 0, 2.5, 3.25, pine, axis="t", pattern="timber_upright"), sheet(-.35, 3.4, -.3, 6.6, 2.5, 3.35, "#5a3a34", axis="t", over=0, thick=.08), slab(18.4, 20.0, 2.1, 6.4, 0, 2.6, pine, pattern="timber_upright"), sheet(18.3, 20.3, 1.8, 6.6, 3.0, 2.6, tin, axis="t", over=0, thick=.08)] + lit(W, [(1.74, .75, 1.2, 2.1, 1)], WHITE)
    for s, w, c in ((2.44, .85, "#d9dcd4"), (6.2, .85, "#d9dcd4"), (9.2, .9, lime), (12.26, .95, lime)):
        b += lit(F, [(s, w, .95, 2.55, 2)], c, case=c, wide=.16, out=.05) + [on(F, s - .75, s + .75, 2.72, 2.86, c, out=.12), face(F, [(s - .68, 2.86), (s + .68, 2.86), (s, 3.16)], c, out=.09), on(F, s - .62, s + .62, .7, .8, c, out=.12), on(F, s - w / 2, s + w / 2, 1.98, 2.04, c, out=.12)]
    b += lit(R, [(3.2, .8, 1.0, 2.5, 2)], lime, case=lime, wide=.12) + stack(7.0, 3.2, 5.6, 6.9, "#a59a8c", .9, .7, pattern="brick") + stack(13.0, 3.2, 5.6, 6.9, "#a59a8c", .9, .7, pattern="brick") + [slab(13.2, 15.2, -1.5, -1.1, .4, .48, "#4f8a5a"), slab(13.2, 15.2, -1.12, -1.05, .5, .95, "#4f8a5a")]
    b += spruce(7.6, -5.0, 3.6, 7.6, "#3a4f40") + cypress(17.6, -5.6, 3.0, 5.6, ("#4a6a38", "#557840", "#3f5c30")) + cypress(20.8, -7.0, 2.2, 6.4, ("#3f5a34", "#4a683c", "#36502c")) + [q for k in range(18) for q in clump(6.4 + (k * 5 % 11) * 1.1, -8.0 - (k * 3 % 7) * 1.5, .9, .5 + .1 * (k % 4), ("#c4405a", "#d8a83c", "#7a9a48", "#e0d8d0", "#9a5aa0")[k % 5], "#6d8a44")] + net((-1.0, -20.6), (24.0, -20.2), "#5a3a34", high=1.5, gap=3.6) + [q for t, w in ((11.2, 1.5), (13.4, 1.8)) for q in rounds(t, -10.4, w / 2, .35, 2, "#a5a096")]
    b += [slab(23.0, 26.0, -18.0, -15.6, 1.9, 2.05, "#6a6058"), *[slab(t, t + .1, d, d + .1, 0, 1.9, "#7a6a58") for t in (23.1, 25.8) for d in (-17.9, -15.8)], tent([(22.7, -18.4), (26.3, -18.4), (26.3, -15.2), (22.7, -15.2)], [(24.0, -16.8), (25.0, -16.8)], 2.0, 2.7, "#6a6058"), *trellis(wall(2.7, -17.9, 23.1), 0, 2.7, .4, 1.8, .4, "#8a7a64")]
    sep("440042661", "Drewniany dom kolejowy z zielonymi oprawami okien, ul. Kolejowa 10", "a low timber railway house, dark red-brown and pine green: windows in broad carved surrounds with little three-cornered crowns, two of them bright green, under a roof of pale ribbed sheet, a green lean-to at the left; before it a garden full of flowers, round beds and a thatched arbour behind a wire fence. A spruce hides the middle.",
        [23.0230432, 53.8533097], 20.0, 8.1, colors(umber, tin, lime, pine, chimney="#a59a8c"), 3.35, b, cap=[3.7, 18.1, .3, 6.2], low=[(-1, 3.38, -1, 9, 0), (18.42, 21, -1, 9, 0), (3.38, 10.78, 6.52, 9, 0), (13.02, 21, 6.52, 9, 0), (10.78, 13.02, 6.52, 8.1, 2.4)], seen="the front")
    # the station's outbuilding
    peach, clay, shut = "#dcb092", "#c98672", "#b04a42"
    F, L, R, B = wall(20.2), left(6.8), side(20.2, 6.8), ((20.2, 6.8), (0, 6.8))
    b = [across(0, 20.2, [(0, 3.2), (6.8, 3.2), (6.8, 3.35), (3.6, 4.2), (0, 3.45)], peach), sheet(-.4, 20.6, -.45, 3.6, 3.42, 4.3, "#b5babc", over=0, thick=.07), sheet(-.4, 20.6, 3.6, 7.2, 4.3, 3.3, "#b5babc", over=0, thick=.07), slab(-.4, 20.6, -.5, -.42, 3.28, 3.46, "#e0e0dc")]
    b += [q for line, n in ((F, 20.2), (L, 6.8), (R, 6.8)) for q in blockwork(line, .02, n - .02, .6, 3.3, "#c49a7e", .22, .6)] + foot((F, L, R, B), .6, clay, .035) + lit(F, [(3.0, 2.85, 2.65, 3.15, 6)], shut, glass="#8a9698") + [q for s, w, y0, y1 in ((11.6, 1.35, 1.6, 3.3), (15.8, 1.8, 1.65, 3.3)) for q in (on(F, s - w / 2 - .05, s + w / 2 + .05, y0 - .05, y1 + .02, "#8a3630", out=.05), on(F, s - w / 2, s + w / 2, y0, y1, shut, out=.075))] + [on(F, 15.0, 16.6, 2.45, 2.48, "#8a3630", out=.085)]
    b += leaf(L, 3.2, 1.0, .5, 2.6, "#8a3a34", clay) + leaf(L, 5.2, 1.0, .5, 2.6, "#8a3a34", clay) + [slab(-1.7, 0, .4, 5.2, 0, .5, clay, top="#a59a90"), slab(-3.0, -1.7, 3.6, 5.2, 0, .28, "#a59a90")] + grid(((-1.6, .5), (-.1, .5)), 0, 1.5, .5, .75, "iron", "#8a4a40") + [slab(13.0, 13.1, 2.4, 2.5, 4.0, 5.2, "#5a4a44"), prism([(8.8 + .4 * cos(pi * k / 4), 3.4 + .4 * sin(pi * k / 4)) for k in range(8)], 4.2, 4.6, "#c4bfb0")] + lit(B, [(4.0, 1.4, 2.4, 3.0, 2), (10.0, 1.4, 2.4, 3.0, 2), (15.6, 1.4, 2.4, 3.0, 2)], shut)
    sep("289951317", "Budynek z łupanych pustaków przy dworcu, ul. Kolejowa", "a low outbuilding of the railway station of rock-faced blocks painted peach on a clay-coloured base: one long strip of glass, two openings closed with red shutters, a platform with a rail at the left end; a flat roof of corrugated sheet.",
        [23.0254145, 53.8526475], 20.2, 6.8, colors(peach, "#b5babc", shut, clay), 3.25, b, cap=[.3, 19.9, .3, 6.5], seen="the front and both ends")


def bialostocka(street):
    """The boat works along Białostocka, beyond the town."""
    sep = houses(street("ulica Białostocka", "2024-08"))
    snow, rib, blue, coal = "#e0e4e6", "#5a5f66", "#2f6a9a", "#33383e"
    F, R, L = wall(61.8), side(61.8, 35.7), left(35.7)
    b = saddle(0, 61.8, 0, 17.85, 35.7, 7.8, 9.6, 7.8, 7.4, snow, "#b5babd", .15, (.1, .1)) + [slab(-.1, 61.9, -.2, -.05, 7.6, 7.95, "#6a6f74")] + [on(F, s, s + .16, .1, 7.7, rib, out=.05) for s in (0, 5.95, 17.85, 29.8, 41.7, 53.55)] + [on(F, .1, 53.5, 4.1, 4.14, "#b9bec2", out=.012)] + [on(F, .6 * k, .6 * k + .02, .4, 7.6, "#d0d5d8", out=.01) for k in range(1, 89)]
    b += lit(F, [(s, 3.1, 2.45, 4.0, 2) for s in (3.05, 8.75, 14.6, 20.6, 26.6, 32.5, 38.5, 44.5, 50.5)], coal, glass="#3f5a74") + [on(F, 54.0, 61.75, .1, 7.0, coal, out=.05), on(R, .05, 5.6, .1, 7.0, coal, out=.05)] + [on(q, a + g * i + .04, a + g * (i + 1) - .04, y0, y1, blue, out=.07) for q, a, g, n in ((F, 54.0, 1.107, 7), (R, .05, .925, 6)) for i in range(n) for y0, y1 in ((.2, 3.0), (3.1, 5.0), (5.1, 6.9))]
    b += lit(R, [(8.0 + 3.3 * k, 1.5, y0, y1, 1) for k in range(8) for y0, y1 in ((1.4, 3.0), (4.7, 6.2))], coal, glass="#4a6078") + leaf(R, 6.6, 1.2, .1, 2.5, coal, coal) + foot((F, R, L), .4, "#8f959a") + lit(L, [(6, 3.1, 2.45, 4.0, 2), (14, 3.1, 2.45, 4.0, 2)], coal, glass="#3f5a74") + [on(L, 20.0, 25.0, .05, 4.6, "#b0b6ba", out=.05)] + [q for t, d in ((22, 6), (36, 7), (52, 9), (54, 9)) for q in stack(t, d, 8.0, 8.9, "#8f959a", .9, .9)]
    b += [slab(t, t + .1, d, d + .1, 0, 10.0, "#3f7a5a") for t, d in ((66, -9), (68.4, -8), (70.8, -7), (73.2, -6))] + [on(((t, d), (t + 1.7, d + .3)), 0, 1.7, y0, y1, c, out=.02, near=-.02) for t, d, y0, y1, c in ((66.1, -9, 8.7, 9.8, "#e4e4e6"), (68.5, -8, 9.25, 9.8, "#e8e8ea"), (68.5, -8, 8.7, 9.25, "#c4303c"), (70.9, -7, 8.7, 9.8, "#5a5f6a"), (73.3, -6, 8.7, 9.8, "#e4e4e6"))] + net((-20.0, -22.0), (80.0, -20.0), "#8f9a94", high=1.8, gap=5.0, step=1.0)
    sep("268867019", "Biała hala stoczni ze szklanym narożnikiem, ul. Białostocka 3", "a long white hall of boat works: nine low windows in one row between dark uprights, and at the right corner a tall cube of blue glass; the right side has two rows of small square windows. The sign and the marks on the flags are left out.",
        [22.9614082, 53.8282076], 61.8, 35.7, colors(snow, "#b5babd", coal, "#8f959a"), 7.45, b, cap=[.3, 61.5, .3, 35.4], seen="the front and the right side")
    # the tent hall
    sep = houses(street("ulica Białostocka", "2026-05"))
    canvas, royal = "#e8eaec", "#2a55a5"
    F, L, R = wall(29.1), left(40.0), side(29.1, 40.0)
    b = gabled(29.1, 40.0, (3.95, 3.95), (14.55, 8.0), canvas, canvas, base=3.2, over=.25, out=.2, back=.2, verge="#d5d8da", thick=.1) + [on(q, 0, n, .1, 3.2, royal, out=.03, pattern="timber_upright") for q, n in ((F, 29.1), (L, 40.0), (R, 40.0))] + [on(q, s, s + .12, 0, 3.4, "#c9ced2", out=.05) for q, n in ((F, 29.1), (L, 40.0), (R, 40.0)) for s in range(0, int(n) + 1, 5)] + [on(F, 21.0, 25.0, .05, 3.0, "#1f4590", out=.06), slab(3.0, 11.0, -2.6, -2.5, 0, 1.6, "#5a4a40", pattern="timber")]
    b += [slab(-3.0, 32.0, -12.0, -3.0, 0, .04, "#b5b2ab")]
    sep("649275301", "Hala namiotowa z niebieskimi ścianami, ul. Białostocka", "a great tent hall of white canvas over low walls of blue ribbed sheet, its broad gable to the road, a darker blue gate in it.",
        [22.9617232, 53.8275437], 29.1, 40.0, colors(canvas, canvas, "#c9ced2", "#9aa0a4"), 3.25, b, cap=[.3, 28.8, .3, 39.7], seen="the gable and the long left side")
    # the blue hall
    F, L, R, M = wall(30.4, .3), left(36.1), side(30.4, 36.1), ((28.4, 11.0), (28.4, 36.0))
    b = [slab(0, 30.4, .3, 12.0, 0, 3.7, royal, pattern="timber_upright"), sheet(-.2, 30.6, 0, 12.0, 3.85, 5.5, "#c9ced2", over=0, thick=.1), across(0, 30.4, [(.32, 3.6), (11.95, 3.6), (11.95, 5.45), (.32, 3.85)], royal)] + [across(0, 28.4, [(11.0, 0), (36.0, 0), (36.0, 6.2), (22.8, 10.8), (11.0, 6.4)], royal, pattern="timber_upright"), sheet(-.2, 28.6, 10.7, 22.8, 6.3, 10.85, canvas, over=0, thick=.12), sheet(-.2, 28.6, 22.8, 36.3, 10.85, 6.15, canvas, over=0, thick=.12)]
    b += lit(F, [(1.34, 1.2, .55, 1.95, 1), (3.77, 1.2, .55, 1.95, 1), (6.14, 1.25, .55, 1.95, 1), (8.86, 1.25, .6, 2.0, 1), (12.81, 1.3, .6, 2.0, 1), (16.35, 2.05, 1.85, 2.9, 2), (19.12, 2.0, 1.85, 2.9, 2), (21.56, 2.0, 1.85, 2.9, 2), (24.3, 2.05, 1.85, 2.9, 2)], WHITE, glass="#5d7a80") + [on(F, 25.7, 27.2, .05, 1.6, "#234a92", out=.04)] + [on(M, 4.0, 9.0, .05, 4.5, "#1f4590", out=.05)] + foot((F, L, R), .25, "#8f959a")
    b += [on(((-12.0, -9.0), (38.0, -9.6)), 0, 50.0, y, y + .16, "#8a8680", out=.03, near=-.03) for y in (.15, .38, .61, .84, 1.07, 1.3, 1.53)] + [on(((-12.0, -9.0), (38.0, -9.6)), 2.5 * k, 2.5 * k + .12, 0, 1.75, "#6a665f", out=.06, near=-.06) for k in range(21)]
    sep("649275267", "Niebieska hala z niską częścią frontową, ul. Białostocka", "a blue ribbed hall under a white canvas roof with a low range before it: five nearly square white windows, four flat ones higher up, a white sheet roof; a long fence of weathered level boards along the road. The boards with lettering are left out.",
        [22.9615637, 53.8270837], 30.4, 36.1, colors(royal, canvas, WHITE, "#8f959a"), .05, b, cap=[4, 8, 14, 20], low=[(-1, 32, -1, 37, 0)], seen="the front")


def place(street):
    """The long stores on the south side of Turystyczna."""
    sep = houses(street("ulica Turystyczna", "2024-08"))
    # the porter's lodge
    white, brown, soot = "#dcdcda", "#4f3430", "#4a3a34"
    F, L, R = wall(6.8), left(5.8), side(6.8, 5.8)
    b = [slab(-.4, 7.2, -.5, 6.2, 2.85, 3.95, brown, pattern="timber_upright", top="#8a8a88"), slab(-.45, 7.25, -.55, 6.25, 2.8, 2.88, "#3a2624")] + foot((F, L, R), .25, soot, .02) + lit(((6.8, 5.8), (0, 5.8)), [(2.0, 1.6, 1.1, 2.3, 2)], WHITE) + leaf(((6.8, 5.8), (0, 5.8)), 5.0, .95, .1, 2.1, "#6a4a3c", WHITE)
    b += lane((-9.0, -2.9), (12.0, -2.4), "mesh", "#6a3630", None, None, 1.9, 3.0) + [face(((3.6, -2.55), (6.4, -2.5)), q, "#6a3630", out=.03, near=-.03) for q in ([(0, .15), (.1, .15), (2.8, 1.85), (2.7, 1.85)], [(2.7, .15), (2.8, .15), (.1, 1.85), (0, 1.85)])]
    sep("482064587", "Portiernia z brązowym okapem, ul. Turystyczna 18", "a small white box of a porter's lodge under a deep standing band of brown ribbed sheet, blank towards the street, behind a mesh gate with crossed bars. The number plates are left out.",
        [23.0343410, 53.8515061], 6.8, 5.8, colors(white, brown, WHITE, soot), 2.85, b, seen="the front and the right side")
    # the long store
    brick, joint, blue, green, red, night = "#b9b2a4", "#a0998c", "#2f4a9a", "#2f6a50", "#b0403a", "#33302e"
    A, B, C = wall(54.1, 1.2), wall(57.4, 4.3, 54.1), wall(30.4, 0, 111.5)
    E, S = ((0, 15.0), (0, 1.2)), ((141.9, 0), (141.9, 12.9))
    b = [slab(0, 54.1, 1.2, 15.0, -.3, 4.3, brick), slab(54.1, 111.6, 4.3, 15.0, -.3, 3.4, brick), slab(111.5, 141.9, 0, 12.9, -.3, 4.3, brick)]
    for t0, t1, d0, d1, y0, yr, y1 in ((0, 54.1, 1.2, 15.0, 4.7, 5.1, 4.6), (54.1, 111.5, 4.3, 15.0, 3.6, 4.35, 3.9), (111.5, 141.9, 0, 12.9, 4.7, 5.15, 4.7)):
        b += saddle(t0, t1, d0, (d0 + d1) / 2 + 1, d1, y0, yr, y1, 3.3, brick, "#6a6c70", .45, (.15, .15), .1)
    b += [q for line, n, y in ((A, 54.1, 4.6), (B, 57.4, 3.5), (C, 30.4, 4.6)) for q in joints(line, .02, n - .02, [.3 * k for k in range(1, int(y / .3))], joint, .012, .018)]
    b += lit(C, [(20.27, 1.55, 1.85, 3.15, 2), (26.55, 1.5, 1.8, 3.15, 2), (3.4, 1.5, 1.8, 3.1, 2), (8.0, 1.5, 1.8, 3.1, 2)], WHITE) + [on(C, 12.4, 15.6, .05, 3.0, night, out=.04), on(C, 0, 30.4, 4.35, 4.7, "#44506a", out=.1)] + [on(C, s, s + .16, .1, 4.4, red, out=.14) for s in (11.4, 23.5, 30.0)] + [q for s in (13.0, 2.0) for q in (slab(111.5 + s - 1.8, 111.5 + s + 3.2, -1.6, 0, 3.2, 3.32, "#6a6c70"),)]
    b += [on(S, 0, 12.9, 0, 4.75, green, out=.03, pattern="timber_upright"), face(S, [(0, 4.7), (12.9, 4.7), (7.4, 5.2)], green, out=.03), on(S, 0, 12.9, 4.7, 4.8, red, out=.08)] + lit(S, [(3.6, .9, 1.5, 3.0, 1), (9.2, 1.3, 1.5, 3.0, 2)], WHITE)
    b += [on(E, 0, 13.8, 0, 4.6, blue, out=.03), face(E, [(0, 4.55), (13.8, 4.55), (6, 5.1)], blue, out=.03)] + lit(E, [(1.9, .95, 1.6, 2.9, 1), (5.0, .95, 1.6, 2.9, 1), (6.8, .95, 1.6, 2.9, 1), (10.6, .95, 1.6, 2.9, 1)], "#c4bfa0")
    b += [q for s in (6.0, 15.5, 26.0, 37.0, 47.0) for q in (on(A, s, s + 3.2, .05, 2.9, night, out=.04),)] + lit(A, [(3.0, 1.9, 2.6, 3.4, 4), (12.2, 1.9, 2.4, 3.3, 4), (22.6, 1.9, 2.4, 3.3, 4), (33.0, 1.9, 2.4, 3.3, 4), (43.6, 1.9, 2.4, 3.3, 4), (51.8, 1.4, 1.6, 2.9, 2)], WHITE) + [sheet(5.2, 11.0, -1.6, 1.2, 2.9, 3.5, "#3a4a40", over=0, thick=.08), sheet(25.0, 41.6, -1.8, 1.2, 2.9, 3.4, "#5a5d60", over=0, thick=.08)]
    b += [q for s in (4.0, 14.0, 25.0, 36.0, 47.0) for q in (on(B, s, s + 3.0, .05, 2.7, night, out=.04),)] + lit(B, [(10.5, 1.6, 1.5, 2.6, 2), (21.0, 1.6, 1.5, 2.6, 2), (32.0, 1.6, 1.5, 2.6, 2), (43.0, 1.6, 1.5, 2.6, 2), (54.0, 1.6, 1.5, 2.6, 2)], WHITE) + [sheet(57.0, 74.0, 1.6, 4.3, 2.7, 3.2, "#6a4a40", over=0, thick=.08), sheet(88.0, 108.0, 1.8, 4.3, 2.7, 3.2, "#5a5d60", over=0, thick=.08)]
    b += [slab(t, t + .1, 1.7, 1.8, 0, 2.7, "#5a4a44") for t in (57.2, 61.4, 65.6, 69.8, 73.7, 88.2, 93.0, 98.0, 103.0, 107.7)] + [q for t, d in ((20, 7), (46, 8), (75, 9), (100, 9), (122, 6), (136, 7)) for q in stack(t, d, 4.2, 5.9, "#a5563f", .8, .6, pattern="brick")]
    for k in range(12):                                                          # the little show roofs set out along the fence
        t, c = 30.0 + 4.2 * k, ("#33363a", "#8a4a34", "#3f4347", "#5a3430")[k % 4]
        b += [sheet(t, t + 2.6, -12.4, -10.9, .15, 1.45, c, over=0, thick=.06), sheet(t, t + 2.6, -10.9, -9.7, 1.45, .4, c, over=0, thick=.06)]
    b += [on(((24.0, -13.4), (132.0, -12.6)), 2.7 * k, 2.7 * k + .08, 0, 1.75, "#5a2c2a", out=.04, near=-.04) for k in range(41)] + [on(((24.0, -13.4), (132.0, -12.6)), 0, 108.0, y, y + .05, "#5a2c2a", out=.03, near=-.03) for y in (.15, 1.65)] + [on(((24.0, -13.4), (132.0, -12.6)), .9 * k, .9 * k + .012, .15, 1.65, "#6a4440", out=.006, near=-.006) for k in range(120)] + [slab(4.0, 10.0, -8.2, -5.8, 0, 2.5, "#4a2624", pattern="timber_upright")]
    sep("375501007", "Magazyny długie na 142 metry, ul. Turystyczna", "a row of stores 142 metres long in pale silicate brick under one nearly flat roof, stepped in plan and height and shared by many firms: dark gates and plain windows by turns, lean-to canopies, red rain pipes; the end towards the town in green ribbed sheet, the far end painted blue; along the fence stand small show roofs. Signs and banners are left out, and the places of the gates in the middle part are read off roughly.",
        [23.0355240, 53.8517977], 141.9, 15.0, colors(brick, "#6a6c70", WHITE, "#9a9488", chimney="#a5563f"), .05, b, cap=[20, 24, 7, 9], low=[(-1, 143, -1, 16, 0)], seen="the front, broken by fences and cars, and both ends")


# Walls away from the front that a street still shows from afar and no picture does: guessed windows, at the heights of those that were seen,
# as (wall, places along it, sills and heads). Every entry says that what is not named as seen is a guess.
BACKS = {
    "440042734": [(((14.5, 7.6), (0, 7.6)), (3.0, 7.4, 11.6), ((1.0, 2.2),))],
    "440042661": [(((10.8, 6.5), (3.4, 6.5)), (2.0, 5.4), ((.9, 2.5),))],
    "440039706": [(((19.9, 7.5), (12.4, 7.5)), (2.0, 5.4), ((.9, 2.5),)), (((9.4, 7.5), (1.9, 7.5)), (2.0, 5.4), ((.9, 2.5),))],
    "440049949": [(((8.5, 7.7), (0, 7.7)), (2.4, 6.0), ((1.5, 2.8),))],
    "1104997337": [(((22.3, 13.6), (0, 13.6)), (3.0, 8.0, 14.0, 19.0), ((1.85, 3.4),))],
    "896788193": [(((9.8, 10.3), (4.6, 10.3)), (2.6,), ((1.0, 2.4), (4.4, 5.8)))],
    "896780260": [(((8.8, 11.6), (0, 11.6)), (2.2, 6.2), ((1.2, 2.5),))],
    "896780255": [(((13.3, 11.2), (0, 11.2)), (3.0, 7.0, 10.6), ((.9, 2.2),))],
    "440236366": [(((11.0, 9.4), (0, 9.4)), (2.0, 9.0), ((.9, 2.3),))],
    "1191273900": [(((8.5, 11.8), (0, 11.8)), (2.2, 6.0), ((.8, 2.4), (3.8, 5.2)))],
    "440042717": [(((18.6, 10.1), (0, 10.1)), (2.4, 6.8, 14.0), ((1.6, 3.0),))],
    "914404173": [(((18.5, 11.1), (4.7, 11.1)), (2.4, 7.0, 11.4), ((.9, 2.4),))],
    "439609767": [(((13.4, 10.8), (9.0, 10.7)), (2.0,), ((1.0, 2.4),)), (((9.0, 12.3), (2.9, 12.2)), (1.6, 4.4), ((1.0, 2.4),))],
    "1106005587": [(((13.1, 14.4), (0, 14.4)), (2.4, 6.5, 10.6), ((.8, 2.3),))],
    "439610341": [(((12.0, 12.8), (0, 12.8)), (2.2, 6.0, 10.2), ((1.2, 2.6),)), (((8.3, 12.8), (0, 12.8)), (2.4, 5.4), ((4.4, 5.8),))],
    "440236237": [(((15.1, 26.2), (0, 26.2)), (2.4, 7.4, 12.4), ((1.0, 2.4), (4.4, 5.8)))],
    "440236589": [(((13.5, 8.3), (0, 8.3)), (2.4, 6.8, 11.0), ((1.6, 2.9),))],
    "440236229": [(((12.3, 11.4), (2.4, 11.4)), (2.0, 5.0, 8.0), ((1.0, 2.4),))],
    "440236268": [(((7.4, 9.8), (3.9, 9.8)), (1.7,), ((.9, 2.3),)), (((3.9, 11.2), (0, 11.2)), (1.9,), ((.9, 2.3),))],
    "440236344": [(((11.2, 10.4), (0, 10.4)), (2.4, 8.2), ((.9, 2.4),))],
    "440039674": [(((9.9, 12.7), (1.1, 12.7)), (2.2, 6.6), ((1.5, 2.9), (4.3, 5.7)))],
    "440039861": [(((9.0, 13.2), (0, 13.2)), (2.2, 6.6), ((1.5, 2.9), (4.4, 5.8)))],
    "440039926": [(((6.3, 17.0), (2.6, 17.0)), (1.8,), ((2.0, 3.4), (5.0, 6.4)))],
    "440039941": [(((3.6, 17.0), (0, 17.0)), (1.8,), ((2.0, 3.4), (5.0, 6.4)))],
    "440042670": [(((14.4, 9.7), (1.8, 9.7)), (3.0, 9.4), ((1.0, 2.3),))],
    "440042768": [(((14.5, 10.1), (0, 9.9)), (2.2, 11.8), ((.9, 2.4),))],
    "1492232093": [(((14.6, 13.6), (.1, 13.6)), (2.4, 7.3, 12.0), ((.9, 2.4),))],
    "440042735": [(((13.2, 9.9), (0, 9.9)), (2.2, 5.0, 8.4, 11.2), ((1.1, 2.4),)), (((10.1, 9.6), (2.3, 9.6)), (2.0, 5.6), ((4.8, 6.0),))],
    "440042809": [(((13.4, 15.5), (3.3, 15.5)), (2.4, 5.2, 8.0), ((1.2, 2.6),))],
    "440042810": [(((7.8, 11.7), (0, 11.7)), (2.2, 5.6), ((.9, 2.4),))],
    "440042675": [(((10.4, 12.2), (6.9, 12.2)), (1.7,), ((.9, 2.5), (4.4, 5.9))), (((6.9, 11.9), (3.4, 11.8)), (1.7,), ((.9, 2.5),))],
    "440042771": [(((9.4, 10.5), (0, 10.5)), (2.4, 6.8), ((2.9, 4.3), (5.8, 7.0)))],
    "440042760": [(((9.9, 12.8), (0, 12.8)), (2.2, 6.6), ((.9, 2.4),))],
    "440042660": [(((6.6, 15.3), (0, 15.3)), (3.3,), ((.9, 2.4),)), (((16.3, 13.1), (10.6, 13.1)), (1.6, 4.0), ((.9, 2.4),))],
    "440042659": [(((13.9, 22.0), (8.4, 21.9)), (1.5, 4.0), ((.9, 2.3),)), (((8.4, 20.0), (1.1, 19.9)), (2.0, 5.2), ((.9, 2.3),))],
    "440042705": [(((13.1, 10.7), (3.2, 10.7)), (2.0, 5.2, 8.2), ((.9, 2.4),))],
    "914404174": [(((18.9, 14.2), (5.3, 14.2)), (2.0, 6.0, 10.5), ((.9, 2.2),))],
    "914404175": [(((16.3, 10.4), (0, 10.4)), (2.4, 7.0, 13.0), ((1.0, 2.4),))],
    "1353400305": [(((17.7, 16.6), (1.9, 16.6)), (3.0, 8.0, 13.0), ((1.0, 2.4), (4.0, 5.4)))],
    "914404179": [(((14.6, 11.3), (0, 11.3)), (2.4, 7.3, 12.0), ((1.0, 2.5),))],
    "440042649": [(((0, 9.2), (0, 1.2)), (2.0, 5.6), ((1.1, 2.4),))],
}


# Where the mapped wall is not quite straight, what lies flat on it stands a little further out: the axis and the place of the wall, the tones
# concerned (none: all of them), and by how much.
PROUD = {
    "1106005587": [("d", 14.4, (), .06)],
    "1106006219": [("d", 0, (), .03)],
    "440039839": [("t", 12.7, (), .06)],
    "440042790": [("t", 11.25, (), .03)],
    "440236237": [("t", 14.875, (), .06)],
    "914404174": [("d", 14.2, (), .06)],
}
