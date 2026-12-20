"""Houses found through the photographs of domy_augustowa, a local profile of the town's houses (looked at, not copied).

Zarzecze 14 is the villa that the lawyer Dymitr Kuzmicz built in 1936-1937; Zarzecze 2A a black log cottage on the forest path behind the villas; Koscielna 16 burned down and is a green
ruin today, drawn whole only in the old view."""
from rozebrane_ulice import WHITE, Timber

VILLA, COTTAGE, BURNT = "247410238", "247410245", "244877281"
PROFILE = dict(name="domy_augustowa, photographs of the town's houses, 2023-2024 (visual reference only, not redistributed)", url="https://www.instagram.com/domy_augustowa/", license="Consulted as reference", date="2026-12-20", status="Observed")
VIEW = dict(name="Google Street View, the path behind ul. Zarzecze, July 2012, and ul. Zarzecze, August 2024 (visual reference only, not redistributed)", url="https://www.google.com/maps", license="Google terms", date="2026-12-20", status="Observed")


def _gablet(h, a, b, front, back, high, peak, wall, roof, gable, over=.35):
    """A gabled attic flush with the front."""
    h.bodies.append(dict(rect_m=[a, b, front, back], height_m=high, color=wall, plinth_m=.1, **({"pattern": "timber"} if h.bodies[0].get("pattern") else {})))
    h.roofs.append(dict(rect_m=[a, b, front, back + 1.4], kind="gable", ridge="perpendicular", eave_m=high, ridge_m=peak, overhang_m=over, verge_m=[.4, 0.0], color=roof, gable=gable, pattern="timber_upright"))


def villa():
    """Zarzecze 14: white plaster under a steep half-hipped red roof, a glazed timber porch with a balcony on it, a boarded gable dated 1937."""
    white, red, wood = "#efece4", "#a93a32", "#7a3f2a"
    h = Timber((0, 12.4, 2.0, 11.4), 3.7, 8.8, white, red, kind="half_hip", plinth=.75, stone="#b9b3a6", pattern=None, hip=.62)
    h.roofs[0]["gable"] = white
    _gablet(h, 4.1, 8.3, 2.0, 5.2, 6.5, 8.0, white, red, wood)
    p = h.porch(4.7, 7.7, 2.0, 3.35, wood, "timber_upright", .75)
    for a, b in ((4.8, 5.6), (6.8, 7.6)):
        h.glazed("front", a, b, 1.5, 3.1, p, 2, 3, frame="#8d4c34", bar=.06)
    h.on("front", 5.68, 6.72, .8, 3.0, "#5a2f20", .05, 0, p)
    h.on("front", 5.8, 6.15, 1.2, 2.85, "#59666c", .08, .05, p)
    h.on("front", 6.25, 6.6, 1.2, 2.85, "#59666c", .08, .05, p)
    h.bar(4.5, 7.9, p - .2, 2.0, 3.35, 3.5, "#5a2f20")                              # the balcony and its thin iron rail
    for y in (3.75, 4.35):
        h.bar(4.6, 7.8, p - .1, p - .06, y, y + .04, "#34302d")
        for t in (4.6, 7.76):
            h.bar(t, t + .04, p - .1, 2.0, y, y + .04, "#34302d")
    for k in range(22):
        h.bar(4.6 + .151 * k, 4.625 + .151 * k, p - .1, p - .07, 3.5, 4.39, "#34302d")
    for k in range(4):                                                              # the steps between two pillars
        h.bar(5.2, 7.2, p - .32 * (k + 1), p - .32 * k, -.3, .72 - .18 * k, "#8f8a82")
    for t in (4.95, 7.15):
        h.bar(t, t + .3, p - 1.2, p - .9, -.3, 1.35, "#e3ded2")
    for t in (2.2, 10.2):
        h.window("front", t, 1.35, 2.95, 1.5, across=3, border=.08)
    h.window("front", 5.1, 4.35, 5.9, .8, border=.08)
    h.window("front", 7.3, 4.35, 5.9, .8, border=.08)
    h.window("front", 6.2, 3.6, 5.9, .95, border=.08)
    for y, n in ((6.75, 4),):                                                       # the date on the gable: four pale strokes, too small to read
        for k in range(n):
            h.on("front", 5.85 + .19 * k, 5.97 + .19 * k, y, y + .24, "#e8dcc4", .06)
    for side in ("left", "right"):
        for d in (4.6, 8.6):
            h.window(side, d, 1.35, 2.95, 1.2, border=.08)
        h.window(side, 6.7, 4.4, 5.7, 1.0, border=.08)
    for t in (2.4, 6.2, 10.0):
        h.window("back", t, 1.35, 2.95, 1.3, border=.08)
    h.chimney(8.9, 6.9, "#7e4a3a", .45)
    return h.params("front", door="#5a2f20")


def cottage():
    """Zarzecze 2A: black logs, yellow shutters, red window frames at the far end."""
    black, sheet, yellow, red, warm = "#3a302a", "#76746d", "#c48a2c", "#8c3430", "#8a5b3d"
    h = Timber((0, 12.4, 0, 8.5), 3.0, 6.5, black, sheet, kind="half_hip", gable="#6f6458", plinth=.3, stone="#7d7a72", hip=.55)
    h.roofs[0]["overhang_m"] = .5
    for k in range(1, 9):                                                           # the joints of the logs
        h.on("front", 0, 12.4, .3 + .3 * k, .33 + .3 * k, "#261f1b", .02)
    h.window("front", 1.95, 1.0, 2.35, 1.0, border=.1, rows=(.62,))
    for a in (.72, 2.55):
        h.on("front", a, a + .62, .95, 2.42, yellow, .1, pattern="timber_upright")
    h.on("front", 4.55, 6.75, .3, 2.6, "#a5713c", .07, pattern="timber_upright")     # the light boards about the door, with a window beside it
    h.window("front", 4.98, 1.25, 2.4, .62, border=.07, rows=())
    h.door(6.05, 1.0, 2.1, .25, 1)
    h.lean(4.2, 7.0, 1.0, 2.55, 2.95, "#8f8d86")
    h.on("front", 7.75, 8.6, 1.0, 2.35, "#5d4a3c", .06, pattern="timber")            # an opening nailed up with boards
    h.window("front", 10.5, .95, 2.35, 1.1, casing=red, frame=red, border=.12, rows=())
    h.on("right", 0, 8.5, .32, 2.95, warm, .04, pattern="timber_upright")
    for d in (2.6, 5.9):
        h.window("right", d, .95, 2.3, 1.05, casing=red, frame=red, border=.12, rows=())
    for d in (2.6, 5.9):
        h.window("left", d, 1.0, 2.35, .95, border=.1)
    for t in (2.4, 6.0, 9.8):
        h.window("back", t, 1.0, 2.35, .95, border=.1)
    h.bar(5.5, 6.9, 3.85, 4.65, 3.0, 7.25, "#3d3835", top="#2c2826")
    for t in (4.45, 6.85):                                                          # the green gate rails on the way to the door
        for y in (.5, .95):
            h.bar(t, t + .05, -2.6, -.1, y, y + .05, "#2f7a5c")
        for k in range(8):
            h.bar(t, t + .04, -2.6 + .34 * k, -2.56 + .34 * k, -.2, 1.0, "#2f7a5c")
    return h.params("front", door="#b5772e")


def koscielna16(p):
    ochre, tile, dark = "#b9823f", "#5d5048", "#5b4a3d"
    h = Timber((.2, 8.6, 1.6, 10.7), 3.2, 7.4, ochre, tile, kind="half_hip", gable=dark, plinth=.45, hip=.6)
    h.corners("#8d5f2f")
    _gablet(h, 2.1, 6.4, 1.6, 4.8, 5.3, 7.0, dark, tile, dark)
    q = h.porch(2.7, 5.8, 1.6, 3.0, ochre, "timber_upright", .45)
    h.glazed("front", 2.85, 3.75, 1.3, 2.7, q, 2, 3)
    h.glazed("front", 4.75, 5.65, 1.3, 2.7, q, 2, 3)
    h.on("front", 3.85, 4.65, .5, 2.6, dark, .06, 0, q)
    h.lean(2.45, 6.05, 1.9, 2.98, 3.5, tile)
    for t in (1.35, 7.35):
        h.window("front", t, 1.2, 2.6, .95)
    for t in (3.5, 5.0):
        h.window("front", t, 3.85, 4.95, .75, rows=())
    for side in ("left", "right"):
        for d in (4.2, 8.0):
            h.window(side, d, 1.2, 2.6, .95)
        h.window(side, 6.1, 3.9, 5.0, .8, rows=())
    for t in (2.6, 6.2):
        h.window("back", t, 1.2, 2.6, .95)
    h.chimney(6.4, 6.0, "#8d6f5e", .4)
    return h.params(p["front_at"])


def entries(write):
    entry = lambda way, name, anchor, params, *more: write(way, name, anchor, {k: v for k, v in params.items() if k != "front_at"}, *more)  # noqa: E731
    out = [
        entry(VILLA, "Dom mecenasa Dymitra Kuźmicza, ul. Zarzecze 14", [22.984340, 53.851360], villa(), "12.4 m along the street, 12.7 m deep with the porch and a bay at the back, ridge about 8.8 m.",
              "a white villa far back among pines: a steep half-hipped red roof, a brown glazed porch with a balcony on it and a boarded gable dated 1937. Built in 1936-1937 for the lawyer Dymitr Kuzmicz, still in the family "
              "(the profile's note). Seen: the front. The sides, the rear and the eaves are estimates.", [PROFILE, VIEW]),
        entry(COTTAGE, "Czarny dom z bali z żółtymi okiennicami, ul. Zarzecze 2A", [22.986700, 53.850480], cottage(), "12.4 x 8.5 m, half hidden by trees; eaves about 3 m and ridge about 6.5 m are read off the picture.",
              "a low house of nearly black logs under grey corrugated sheet on the forest path: yellow shutters by a white window, light boards about the door, green gate rails, red window frames and warm upright boards at the right end. "
              "Seen: the front and the right end in July 2012. The left end and the rear are estimates. Age, by its looks: before 1940.", [VIEW])]
    for e in out:
        e["recipe"] = "estate_block"
    return out


BEFORE = {
    BURNT: (koscielna16, "Drewniany dom z wystawką, ul. Kościelna 16 (spalony)",
            "The timber house whose burnt shell a photograph of May 2023 shows (looked at, not copied): ochre boards, a half-hipped tiled roof, a wide gabled attic with two windows. The porch follows the old outline; the ground floor was hidden "
            "by climbers, so its windows, the ends and the rear are estimates. Today: "),
}
