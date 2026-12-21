"""Four cottages in a row at the eastern end of ul. Chreptowicza, and the striped brick house where Stawy meets Saperow. Both were shown by domy_augustowa, a local profile of the town's houses."""
from rozebrane_ulice import Timber
from z_profilu import PROFILE
from cegla import banded_brick

VIEW = dict(name="Google Street View, ul. Chreptowicza, October 2023 and May 2026, ul. Stawy and ul. Saperow, July 2012 and September 2024 (visual reference only, not redistributed)", url="https://www.google.com/maps", license="Google terms", date="2026-12-20", status="Observed")
NO12, NO16, NO10, NO18, STRIPES = "246129604", "237779670", "246129608", "237779720", "439594711"


def _front(h):
    return h.params("front", door="#6b3a2c")


def no12(old=False):
    """Gable to the road: pale yellow boards patched in stripes, a gable of bare black boards, a mossy roof."""
    yellow, black, sheet = "#d6c98f", "#4b4742", "#6f6d63" if not old else "#77736a"
    h = Timber((0, 6.5, 0, 10.5), 2.75, 5.9, yellow, sheet, along="perpendicular", gable=black, plinth=.25, stone="#8d8a83", pattern="timber_upright")
    h.roofs[0]["overhang_m"] = .35
    if not old:
        for k, (a, b) in enumerate(((.3, 1.0), (1.7, 2.3), (4.3, 4.7), (5.3, 5.8))):
            h.on("front", a, b, .3, 2.7, ("#cbb98a", "#dccfa8")[k % 2], .03, pattern="timber_upright")
    h.on("front", -.15, 6.65, 2.68, 2.84, "#3f3b37", .16)
    h.window("front", 3.3, 1.1, 2.3, .95, across=2, rows=(.66,), border=.12)
    h.on("front", 3.1, 3.35, 4.2, 4.55, "#2f2b28", .03)
    for d in (2.2, 4.4):
        h.window("right", d, 1.1, 2.3, .95, border=.12)
    for d in (2.6, 7.4):
        h.window("left", d, 1.1, 2.3, .95, border=.12)
    if not old:                                                                     # the porch of bare blocks on the yard side
        h.bar(6.5, 8.2, 5.4, 8.4, -.1, 2.35, "#c9c5bb")
        h.bar(6.45, 8.45, 5.2, 8.6, 2.35, 2.5, "#8797a0")
        h.bar(7.1, 7.9, 5.34, 5.4, 0, 2.0, "#5f6468")
    else:
        h.on("right", 6.3, 7.2, .2, 2.2, "#6b5238", .07, pattern="timber_upright")
    h.chimney(3.6, 5.6, "#a39d92", .5)
    return _front(h)


def no16(old=False):
    """A gabled wing half as wide as the house comes out to the pavement; white siding today, boards under it."""
    wall, roof, brown, pattern = ("#8d6f4d", "#85817a", "#e9e4d6", "timber") if old else ("#e6e2d6", "#8799a5", "#5a3d33", "timber")
    h = Timber((0, 9.1, 3.1, 9.2), 2.85, 6.3, wall, roof, gable=wall, plinth=.35, stone="#a5a198", pattern=pattern)
    h.outline.append([.9, 4.9, -.2, 3.1])
    h.bodies.append(dict(rect_m=[.9, 4.9, -.2, 3.1], height_m=2.75, plinth_m=.35, color=wall, pattern=pattern))
    h.roofs.append(dict(rect_m=[.9, 4.9, -.2, 5.2], kind="gable", ridge="perpendicular", eave_m=2.75, ridge_m=4.6, overhang_m=.3, verge_m=[.3, 0.0], color=roof, gable=wall, pattern="timber_upright"))
    h.glazed("front", 2.2, 3.6, 1.1, 2.35, -.2, 2, 1, frame=brown, bar=.12)
    h.on("front", 2.7, 3.1, 3.5, 3.95, "#2f3538", .05, 0, -.2)
    h.window("front", 6.9, 1.0, 2.4, 1.2, casing=brown, frame=brown, border=.1)
    h.bar(4.9, 4.97, 1.4, 2.4, .35, 2.4, "#6b3a2c")                                  # the door in the side of the wing
    h.bar(4.9, 5.9, 1.0, 2.8, -.1, .3, "#a5a198")
    h.bar(4.85, 5.8, 1.1, 2.7, 2.5, 2.6, "#5a3d33")
    for side in ("left", "right"):
        h.window(side, 5.0, 1.0, 2.35, 1.0, casing=brown, frame=brown, border=.1)
        h.window(side, 6.2, 3.9, 4.5, .5, casing=brown, frame=brown, border=.08, rows=())
    for t in (2.4, 6.4):
        h.window("back", t, 1.0, 2.35, 1.0, casing=brown, frame=brown, border=.1)
    h.bar(.4, 8.6, 9.2, 12.0, -.1, 2.6, wall)
    h.bar(.2, 8.8, 9.2, 12.2, 2.6, 2.75, roof)
    for a in (10.6, 12.0):                                                          # the well beside the path under its little roof
        h.bar(a, a + .1, 1.0, 2.2, -.1, 1.5, "#6f6459")
    h.bar(10.6, 12.1, 1.0, 2.2, -.1, .95, "#8d8375", pattern="timber")
    h.bar(10.4, 12.3, .8, 2.4, 1.4, 2.3, "#6f6459", shape="gable", top="#857f74")
    h.chimney(4.6, 6.1, "#4d4643", .6)
    return _front(h)


def no10(old=False):
    """Deep in lilacs: dark boards and white windows under a tall roof of rusting sheets."""
    dark, sheet = "#5d4a3a", "#77736b" if old else "#8a98a0"
    h = Timber((0, 9.4, 0, 7.6), 2.9, 6.9, dark, sheet, gable="#4a3d33", plinth=.3, stone="#8d8a83")
    if not old:
        for k, (a, w) in enumerate(((1.2, .5), (3.1, .35), (5.6, .6), (7.4, .4))):   # streaks of rust on the slope
            h.bar(a, a + w, -.36, -.3, 2.72, 2.84, "#9a6f55")
    for t in (2.1, 7.2):
        h.window("front", t, 1.0, 2.35, 1.0)
    h.door(4.7, 1.0, 2.1, .25, 1)
    for side in ("left", "right"):
        for d in (2.3, 5.3):
            h.window(side, d, 1.0, 2.35, .95)
        h.window(side, 3.8, 3.8, 4.8, .75, rows=())
    h.window("back", 7.2, 1.0, 2.35, .95)
    h.bar(0, 5.3, 7.6, 10.2, -.1, 2.1, dark, pattern="timber_upright")
    h.bar(-.2, 5.5, 7.6, 10.4, 2.1, 2.25, sheet)
    h.chimney(4.4, 4.2, "#9a958c", .55)
    return _front(h)


def no18(old=False):
    """Under a wine-red sheet roof behind two crooked apple trees, a bench by the door."""
    wall, roof = ("#9a7d55", "#7c7368") if old else ("#e0dac8", "#8d3b38")
    h = Timber((0, 8.6, 0, 7.0), 2.6, 6.0, wall, roof, gable=wall, plinth=.3, stone="#a5a198")
    for t in (1.5, 6.6):
        h.window("front", t, 1.0, 2.25, 1.05, border=.12)
    h.door(3.9, .95, 2.0, .25, 1)
    h.bar(2.1, 3.3, -.6, -.15, .35, .45, "#8d5f38")
    h.bar(2.1, 3.3, -.2, -.14, .45, .95, "#8d5f38")
    for side in ("left", "right"):
        for d in (2.0, 5.0):
            h.window(side, d, 1.0, 2.25, .8, border=.1)
    for t in (2.4, 6.2):
        h.window("back", t, 1.0, 2.25, .95, border=.12)
    h.chimney(4.8, 3.9, "#b0aba0", .5)
    return _front(h)


def stripes():
    """Bare red brick, its gable and loft banded with grey lime bricks; never plastered."""
    brick, grey, sheet = "#b5674a", "#b3a99b", "#6b6660"
    h = Timber((2.6, 12.5, 0, 11.0), 4.2, 8.4, brick, sheet, along="perpendicular", gable=brick, plinth=.9, stone="#a5a198", pattern="brick")
    h.roofs[0]["pattern"] = "brick"
    h.roofs[0]["overhang_m"] = .25
    half = lambda y: 4.95 * (8.4 - y - .3) / 4.2  # noqa: E731
    banded_brick("front", 0, 2.6, 12.5, 8.1, [(7.55, 1.6, 6.5, 5.0), (9.9, .4, 6.0, 5.5)], seed=401, plinth=None, cornice=False, arches=False,   # the gable, the Augustów way (cegla.py) in grey lime brick
                 low=4.35, creams=(grey, "#a9a092", "#bcb3a6"), mottle=("#a85c42", "#bd7052", "#9f5540", "#c27a5a"), band=(.22, .32), spacing=(.28, .4),
                 broken=.4, patches=.7, pale=.6, clip=lambda y: (7.55 - half(y), 7.55 + half(y)) if half(y) > .4 else None,
                 put=lambda side, line, u0, u1, o0, o1, y0, y1, c, pattern=None: h.on(side, u0, u1, y0, y1, c, o1, o0, pattern=pattern))
    for a, b in ((2.7, 5.6), (9.5, 12.4)):                                           # flat-topped lofts in both slopes, banded too
        h.bar(a, b, 3.4, 9.6, 4.2, 6.1, brick, pattern="brick")
        for k in range(3):
            h.bar(a - .02, b + .02, 3.38, 9.62, 4.35 + .62 * k, 4.63 + .62 * k, grey, pattern="brick")
        h.bar(a - .25, b + .25, 3.15, 9.85, 6.1, 6.25, sheet)
    h.window("front", 7.55, 5.0, 6.5, 1.6, rows=())
    h.window("front", 9.9, 5.5, 6.0, .4, rows=(), across=1, border=.05)
    for t in (5.9, 9.3):
        h.window("front", t, 1.9, 3.4, 1.4, rows=())
        h.on("front", t - .4, t + .4, .25, .7, "#454a4d", .04)
    for side in ("left", "right"):
        for d in ((1.6, 8.8) if side == "left" else (6.6, 9.4)):
            h.window(side, d, 1.9, 3.4, 1.3, rows=())
    for t in (5.4, 9.6):
        h.window("back", t, 1.9, 3.4, 1.4, rows=())
    h.bar(0, 2.6, 3.8, 6.6, -.1, 3.9, brick, pattern="brick")
    h.bar(-.2, 2.6, 3.6, 6.8, 3.9, 4.05, sheet)
    h.bar(12.5, 14.1, .6, 4.6, -.1, 3.3, "#c5baa0")
    h.bar(12.4, 14.3, .4, 4.8, 3.3, 3.45, sheet)
    h.bar(12.9, 13.8, .52, .6, .9, 3.0, "#8d5a3f")
    for k in range(4):
        h.bar(12.6, 14.0, .6 - .3 * (k + 1), .6 - .3 * k, -.1, .8 - .2 * k, "#a5a198")
    h.chimney(7.0, 7.2, "#a5553a", .6)
    return _front(h)


SEEN = {
    NO12: (no12, [22.9838632, 53.8360305], "Żółta chata szczytem do drogi, ul. Chreptowicza 12", "6.5 x 10.5 m, eaves about 2.8 m, ridge about 5.9 m.", "a small timber house with its gable to the road: pale yellow upright boards patched in strips, a gable of bare blackened boards, corrugated sheets green with moss, a porch of blocks on the yard side.", "the gable end and the right side"),
    NO16: (no16, [22.9841729, 53.8360063], "Dom z gankiem na pół domu, ul. Chreptowicza 16", "9.1 m along the road, 12 m deep with the wing and the lean-to, ridge about 6.3 m.", "a low house whose gabled wing, half as wide as the house, comes right out to the pavement with its door in the side; white siding, brown window frames, pale blue sheets, a roofed well by the path.", "the front and the right end"),
    NO10: (no10, [22.9832105, 53.8360814], "Dom w bzach, ul. Chreptowicza 10", "9.4 x 7.6 m with a low wing behind, eaves about 2.9 m, ridge about 6.9 m.", "an old house all but lost in lilacs: a tall roof of grey sheets streaked with rust, dark boards and white windows under it.", "the roof, the right end and a part of one window"),
    NO18: (no18, [22.9844106, 53.8359877], "Domek pod czerwoną blachą, ul. Chreptowicza 18", "about 8.6 x 7 m, eaves about 2.6 m, ridge about 6 m.", "a cottage in cream siding under wine-red sheets behind two crooked apple trees, a bench beside the door.", "the front and the right end"),
}


def entries(write):
    entry = lambda way, name, anchor, params, *more: write(way, name, anchor, {k: v for k, v in params.items() if k != "front_at"}, *more)  # noqa: E731
    out = [entry(way, name, anchor, form(), size, f"{what} Seen: {seen}. The rest is an estimate. " + ("On the photographs of 1944." if way == NO10 else "Not yet there on the photographs of 1944."), [VIEW, PROFILE]) for way, (form, anchor, name, size, what, seen) in SEEN.items()]
    out.append(entry(STRIPES, "Ceglany dom w pasy, róg ul. Stawy i ul. Saperów", [22.9955062, 53.8404972], stripes(), "9.9 x 11 m with two low additions, the ridge about 8.4 m.",
                     "a house of bare red brick, its gable and the boxy lofts in both slopes banded with rows of grey lime brick, as if it waited for a plaster that never came; a wall of blocks and wire along the corner. Seen: the front and the left side. The right side and the rear are estimates. Age, by its looks: 1960-1980.", [VIEW, PROFILE]))
    for e in out:
        e["recipe"] = "estate_block"
    return out


BEFORE = {way: ((lambda p, form=form: form(True)), name.replace("czerwoną blachą", "gontem"), "The cottage of today in the dress it may have had before the siding and the sheets; its wall boards and roof are estimates. Today: ") for way, (form, _, name, *_rest) in SEEN.items() if way == NO10}
