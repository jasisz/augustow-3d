"""Around ulica Przemysłowa, Armii Krajowej and the far end of 29 Listopada: timber and plastered houses of the fifties, cubes of the seventies, the housing estate between them, the old works and the shop.
Read off Street View of September 2024 and May 2026."""
from market import dates as _dates
from market import foliage, rail, writers
from plain import kit, spruce
from slowackiego import BLACK, BROWN, RUST, yard
from swierkowa import thujas as _thujas


def thujas(a, b, d, high=3.0):
    """A close row of slim thujas from a to b."""
    n = max(1, round((b - a) / .8))
    return _thujas([round(a + (b - a) * (k + .5) / n, 2) for k in range(n)], d, high)

VIEW = {"name": "Google Street View, ulica Przemysłowa, Armii Krajowej and 29 Listopada, September 2024 and May 2026 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}
_H, _C = (1948, 1965, "small house of after the war, renewed"), (1968, 1988, "cube house")
DATES = {**{w: _H for w in ("247394511", "247394500", "247394515", "247394496", "247394488", "247394508", "247394519", "247391740", "247397634", "247397637", "247397614", "247397623", "247397625", "247397627", "247397618",
                            "247397624", "247397630", "247397629", "247397628", "247397631", "247397633", "247397632", "247397613")},
         **{w: _C for w in ("247394504", "247391734", "247391741", "247397635", "247397612", "247397639", "247397621", "247397615")},
         "247394493": (1980, 1995, "villa with loggias"), "247391742": (1945, 1958, "log house, not yet on the photographs of 1944"), "247397617": (1945, 1960, "timber house with a dormer, not yet on the photographs of 1944"), "247394491": (1900, 1944, "brick house, its roof on the photographs of October 1944"), "247397619": (1900, 1944, "low house, its roof on the photographs of October 1944"), "247394521": (2000, 2018, "new gabled house"), "247391739": (1960, 1980, "works building"),
         "439594798": (1960, 1985, "blank store"), "364437222": (2005, 2018, "shop hall"), "291344740": (1970, 1995, "row of stores"),
         "247400030": (1970, 1990, "hotel"), "217424480": (1962, 1975, "three-storey block under a steep roof"), "217424531": (1962, 1975, "three-storey block under a steep roof"), "217424495": (1962, 1975, "three-storey block under a steep roof"),
         "217424559": (1988, 2000, "block with rows of gables"), "217424517": (1975, 1988, "block of prefabricated slabs"), "298548671": (1975, 1988, "block of prefabricated slabs"), "247397626": (1975, 1988, "block of prefabricated slabs"),
         "217424462": (1970, 1982, "three-storey staggered block"), "217424526": (1970, 1982, "three-storey staggered block"), "217424487": (1965, 1980, "four-storey block"), "247397640": (1965, 1980, "four-storey block")}

FRONT = {"247394511": (22.998114, 53.844516), "247394500": (22.9984082, 53.8443287), "247394493": (22.99883, 53.8440626), "247394504": (22.9990461, 53.8439274), "247394515": (22.9992836, 53.8437788), "247394496": (22.9994875, 53.8436511), "247394491": (22.9997164, 53.8435078), "247394488": (22.9999152, 53.8433826), "247394508": (23.0001727, 53.8432155), "247394519": (23.0004984, 53.8430189), "247394521": (23.0008369, 53.8428323), "247391734": (23.0002043, 53.843195), "247391741": (23.0005905, 53.8429681), "247391742": (23.0008287, 53.8428368), "247391740": (23.0012376, 53.8426114), "247391739": (22.9990375, 53.8439328), "439594798": (22.9996536, 53.8435471), "364437222": (22.9983984, 53.844335), "247397635": (22.999032, 53.8445511), "247397612": (22.9992189, 53.8446975), "247397634": (22.9994355, 53.8448673), "247397637": (22.9996308, 53.8450202), "247397614": (22.9997882, 53.8451436), "247397623": (22.9999572, 53.8452759), "247397625": (23.0001403, 53.8454191), "247397627": (23.0003334, 53.8455696), "247397618": (23.0005062, 53.8457042), "247397624": (22.9989959, 53.8445228), "247397619": (22.9991493, 53.844643), "247397639": (22.9992735, 53.8447403), "247397621": (22.9995127, 53.8449277), "247397630": (22.9996967, 53.8450719), "247397629": (22.9999757, 53.8452904), "247397628": (23.0002794, 53.8455275), "247397631": (23.0004834, 53.8456865), "247397633": (23.0006558, 53.8458208), "247397615": (23.0005624, 53.845748), "247397632": (23.0008364, 53.8459615), "247397613": (23.0010111, 53.8460977), "247397617": (23.0013665, 53.8463816)}  # the point of the street nearest to each house


def entries(h):
    out = []
    town_, block_ = writers(out, DATES, VIEW, "Street front read off Street View of 2024 and 2026")
    town, block = (lambda write: lambda way, *a, **k: write(way, *a, **{"anchors": dict(front=list(FRONT[way])), **k}))(town_), (lambda write: lambda way, *a, **k: write(way, *a, **{"anchors": dict(front=list(FRONT[way])), **k}))(block_)
    _, ak, fence, piered, slab, quoins = yard(town, "Armii Krajowej")
    _, pr, *_ = yard(town, "Przemysłowa")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    brick, green = "#a5553f", ("#4f7a35", "#5f8a3f", "#6f9a42")

    def gabled(t0, t1, d0, d1, y0, y1, y2, wall, roof, openings=(), frame=W):
        """A room with its own gable to the street."""
        return [slab(t0, t1, d0, d1, y0, y1, wall), dict(rect_m=[t0, t1, d0, d1], from_m=y1, to_m=y2 - .15, color=wall, top=roof, shape="gable"), dict(rect_m=[t0 - .4, t1 + .4, d0 - .4, d1], from_m=y1 + .12, to_m=y2 + .12, shape="tent",
                plan_m=[[t0 - .4, d0 - .4], [t1 + .4, d0 - .4], [t1 + .4, d1], [t0 - .4, d1]], ridge_m=[[(t0 + t1) / 2, d0 - .4], [(t0 + t1) / 2, d1]], color=roof, top=roof), *wins(*openings, frame=frame, d=d0)][0:1] + [
                dict(rect_m=[t0, t1, d0, d1], from_m=y1, to_m=y2, color=wall, top=roof, shape="gable"), *wins(*openings, frame=frame, d=d0)]

    def skylight(t, y0, y1, d0, d1, wide=.9, color=G):
        """A window or a dark panel lying on the slope that faces the street."""
        n = 4
        return [slab(t - wide / 2, t + wide / 2, d0 + (d1 - d0) * k / n, d0 + (d1 - d0) * (k + 1) / n, y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n + .1, color) for k in range(n)]

    def stairs(a, b, d, top, color="#a39d93", n=5):
        return steps(a, b, top, n, color, d=d)

    def hedge(a, b, d, high, size=.7):
        return foliage([(a, b, 0, high)], d=d, size=size, colors=green)

    def leaf(t, d, y0, y1, color, w=1.0):
        return [slab(t - w / 2 - .08, t + w / 2 + .08, d - .05, d, y0, y1 + .08, W), slab(t - w / 2, t + w / 2, d - .08, d, y0, y1, color)]

    # ---- Przemysłowa, the odd side
    g1, rust = "#4f7a55", "#a5614a"
    pr("247394511", "1", "a little green-boarded house under a broad rusty-red roof with clipped ends, white windows, a clipped hedge of thujas behind wire netting.", g1, (0, 9, 0, 7.4), 2.6, 5.9, rust, [(2.0, 1.2, .95, 2.15), (4.6, 1.2, .95, 2.15), (7.2, 1.2, .95, 2.15)],
       [*hedge(-1, 9, -3.2, 1.7, .6), *fence(-4, "#8a8d8a", t0=-2, t1=10, high=1.4)], flats=[(0, 4.1, 7.4, 11.3, 3.6)], kind="half_hip", walls="timber", plinth=.3, chimneys=[dict(t_m=4.5, d_m=4.4, top_m=6.7)], chimney="#8a6a58")
    pr("247394500", "3", "a low house whose bright zinc roof with clipped ends is all one sees over a tall wall of thujas; red iron bars along the pavement.", "#d9d6cc", (0, 10, 0, 7.6), 3.6, 6.5, "#b9bec0", [(2.2, 1.4, 1.3, 2.6), (7.6, 1.4, 1.3, 2.6)],
       [*leaf(5.0, 0, .4, 2.5, BROWN), *thujas(-1, 10.5, -3.6, high=2.7), *fence(-4.6, "#9a4a3c", t0=-5, t1=12, high=1.3, base="#a8a39a")], flats=[(0, 7.5, 7.6, 10.8, 3.5)], kind="half_hip", plinth=.5)
    w5, gr5 = "#e4e3df", "#5d6064"
    col = lambda t, a, b, d=1.0: slab(t - .16, t + .16, d - .16, d + .16, a, b, "#9a9c9d")  # noqa: E731
    bal = lambda a, b, y, d: [slab(a, b, d - .1, d + .1, y + .85, y + 1.0, "#f2f1ed"), slab(a, b, d - .1, d + .1, y, y + .1, "#f2f1ed"), *(slab(a + .3 * k + .06, a + .3 * k + .2, d - .07, d + .07, y + .1, y + .85, "#f2f1ed") for k in range(int((b - a) / .3)))]  # noqa: E731
    pr("247394493", "5", "a villa with two storeys of deep loggias between grey columns and white balusters, its right half white below and stone behind; an open stair climbs at the left, and white balusters stand along the whole street.", "#b8b0a0", (1.6, 11.4, 2.4, 14.0), 8.3, 11.3, "#55595c",
       [(5.2, 2.0, 5.4, 6.9), (9.0, 2.6, 5.4, 6.9), (5.2, 2.0, 2.0, 3.6)],
       [slab(1.4, 11.5, .9, 2.4, 4.3, 4.6, "#7d8083"), slab(1.4, 11.5, .8, 2.4, 7.4, 8.3, gr5), slab(1.2, 11.7, .5, 2.6, 8.3, 8.45, "#55595c"), slab(6.7, 11.4, .95, 2.4, 0, 4.3, w5), *wins((9.1, 2.6, 2.0, 3.6), frame="#8a5a3c", d=.95), slab(1.5, 6.7, .95, 2.4, 0, 1.3, "#c9b48f"),
        *(col(t, 1.3, 4.3) for t in (1.7, 3.0)), *(col(t, 4.6, 7.4) for t in (1.7, 3.0, 11.2)), *bal(1.6, 11.3, 4.6, 1.0), *bal(3.0, 6.7, 1.3, 1.0), *leaf(2.4, 2.4, 1.3, 3.4, "#3f4245"), *wins((3.2, 1.3, 7.6, 8.1), (9.2, 1.3, 7.6, 8.1), d=.8),
        *stairs(-.6, 1.5, 2.6, 1.3, "#d9d6cc", 7), *(x for a, b in ((-4, 1), (2.4, 12.5)) for x in (slab(a, b, -3.3, -3.0, -.1, .45, "#6a6a68"), slab(a, b, -3.35, -2.95, 1.25, 1.4, "#6a6a68"), *bal(a, b, .4, -3.15))), *(slab(t - .2, t + .2, -3.4, -2.9, -.1, 1.55, "#6a6a68") for t in (-4, 1.1, 2.4, 5.8, 9.2, 12.5))],
       flats=[(1.6, 11.4, .9, 2.4, .2), (0, 1.6, 1.5, 14, .2)], over=.6, plinth=1.2, chimneys=[dict(t_m=7.2, d_m=8.6, top_m=12.1)])
    c5 = "#c3b9a4"
    pr("247394504", "5a", "a beige cube with a balcony along its whole front on thin green posts, a low hipped roof of brown sheet; a garden of flowers behind green netting.", c5, (1.2, 9.3, 1.6, 10.6), 8.0, 10.3, "#6b4a40", [(3.4, 2.2, 5.3, 6.9), (7.2, 1.6, 4.7, 6.9), (3.4, 2.0, 2.2, 3.7), (7.2, 1.8, 2.2, 3.7)],
       [slab(1.2, 9.6, .5, 1.6, 4.35, 4.55, "#b3ab9b"), *rail(1.2, 9.6, .55, 4.55, .95, "#d9cfc0", .14, ends=1.0), *(slab(t - .04, t + .04, .5, .58, 0, 8.0, "#3f7a4a") for t in (1.4, 4.2, 7.0, 9.4)), slab(1.2, 9.3, 1.57, 1.6, 2.0, 4.3, "#a39a88"), slab(1.0, 9.8, .3, 1.8, 7.95, 8.1, "#6b4a40"),
        *foliage([(0, 4, 0, .9), (5, 9, 0, 1.0)], d=-1.6, size=.4, colors=("#6f9a42", "#c9b03f", "#b5506a")), *thujas(6.6, 8.2, -.2, high=4.0), *fence(-3.2, "#3f8a4a", t0=-1, t1=12, high=1.35)],
       flats=[(0, 7.3, 10.6, 14.8, 7.6), (1.2, 9.3, 0, 1.6, .2), (0, 1.2, 0, 10.6, .2)], plinth=1.1, chimneys=[dict(t_m=8.4, d_m=8, top_m=11.1)], chimney=brick)
    pr("247394515", "7", "a white house banded in grey under a wine-red steel roof; a flat-topped room with a balcony stands in its middle, thujas before it, red netting on a brick wall.", "#e6e5e2", (0, 10.9, 0, 8.3), 4.0, 7.9, "#a8323a", [(8.9, 1.5, 1.6, 3.1), (2.2, 1.5, 1.6, 3.1)],
       [*(slab(0, 10.9, -.03, 0, y, y + .55, "#8d9196") for y in (1.0, 2.3, 3.4)), *wins((8.9, 1.5, 1.6, 3.1), (2.2, 1.5, 1.6, 3.1), d=-.03), *loft(4.0, 8.0, 4.1, 6.7, "#eeedea", "#8a2f36", [(6.1, 1.9, 4.4, 6.3)], d=.6, deep=3.6), *deck(3.8, 8.2, 4.15, 1.2, "#8a3a3c", "#a8323a", d=.4), *thujas(2.6, 4.4, -2.2, high=4.2),
        *foliage([(8, 10, 0, 1.2)], d=-2.4, size=.6, colors=green), *fence(-3.4, "#b5534a", t0=-.5, t1=11.5, high=1.3, base=brick), slab(3.4, 4.8, 4.0, 4.6, 7.2, 8.9, "#8a5a4c")],
       flats=[(4.5, 7.9, 8.3, 11.0, 3.8)], kind="gable", plinth=.6)
    t9 = "#a98058"
    pr("247394496", "9", "a house in tan boards under a steep roof of brown tiles with clipped ends and one wide dormer of three windows; beside it stands a garden room of orange timber with glass doors, before it a bed of blue grass and black bars.", t9, (0, 8.2, 0, 7.6), 4.2, 8.0, "#6a4038",
       [(2.4, 1.7, 1.3, 2.9), (6.4, 1.6, 1.3, 2.9)],
       [*loft(2.2, 6.4, 4.4, 6.1, "#7a5040", "#6a4038", [(t, 1.1, 4.8, 5.9) for t in (2.95, 4.3, 5.65)], d=.7, deep=3), slab(-6.2, -1.4, .6, 4.4, 0, 2.9, "#c4733a"), slab(-6.3, -1.3, .5, 4.5, 2.9, 3.0, "#3f4144"), *wins((-3.7, 2.8, .2, 2.4), frame="#3f4144", d=.6), slab(8.2, 10, 1.5, 7.2, 2.7, 2.85, "#5a4038"),
        *(slab(9.8, 9.95, d, d + .15, 0, 2.7, "#5a4038") for d in (1.6, 4.2, 7.0)), *thujas(4.4, 5.6, -1.6, high=4.4), *foliage([(-6, 8, 0, .7)], d=-3.1, size=.35, colors=("#8fa8a0", "#a3b8ac", "#7f9a90")), *fence(-3.8, BLACK, t0=-6.5, t1=11, high=1.4)],
       flats=[(8.2, 10, 0, 7.2, .2), (0, 5.8, 7.6, 11.6, 4.2)], kind="half_hip", frame="#5a3a2c", plinth=.5, plinth_color="#8a7058", walls="timber", chimneys=[dict(t_m=4.4, d_m=4.2, top_m=8.9)], chimney=brick)
    pr("247394491", "11", "an old house of red brick under grey tiles, half lost behind maples and wild shrubs, with a leaning wire gate.", "#a5664c", (0, 11.1, 0, 6.2), 4.0, 7.5, "#8a8780", [(2.6, 1.2, 1.3, 2.7), (5.4, 1.2, 1.3, 2.7), (8.6, 1.2, 1.3, 2.7)],
       [*foliage([(-2, 4, 0, 3.2), (5, 8.5, 0, 4.0)], d=-3, size=1.0, colors=green), *fence(-4.4, "#b59a78", t0=-3, t1=12, high=1.2, gap=.35)], flats=[(0, 6, 6.2, 10.6, 3.3)], kind="gable", walls="brick", plinth=.4, chimneys=[dict(t_m=4.8, d_m=3.2, top_m=8.4)], chimney=brick)
    o13 = "#8a4f34"
    pr("247394488", "13", "a house in red-brown boards under dark red sheet; its glazed porch carries a balcony and a room with its own flat roof, a brown gate, round-headed thujas along the fence.", o13, (0, 10.2, 2.5, 10.8), 4.1, 7.8, "#8a4038", [(1.6, 1.3, 1.5, 2.9), (8.6, 1.4, 1.5, 2.9)],
       [slab(3.2, 7.0, 0, 2.5, 0, 3.4, o13), *wins((5.1, 3.2, 1.2, 2.8), d=0), *deck(3.0, 7.2, 3.45, 2.5, "#6a3f30", "#5a3a2c", d=2.5), *loft(3.2, 7.0, 4.2, 6.8, o13, "#8a4038", [(5.8, 1.5, 4.5, 6.3)], d=2.7, deep=3.4), *(x for t in (.6, 8.8) for x in thujas(t - .9, t + 1.0, -1.8, high=4.6)), *fence(-3.2, "#6a4436", t0=-3, t1=12, high=1.3, base="#d9d5cc")],
       flats=[(0, 10.2, 10.8, 14.2, 3.6), (0, 3.1, 0, 2.5, .2), (7.0, 10.2, 0, 2.5, .2)], kind="half_hip", walls="timber", plinth=.5, chimneys=[dict(t_m=5.4, d_m=7.4, top_m=8.9)], chimney=brick)
    r15 = "#7a3a2e"
    pr("247394508", "15", "a log house stained wine-brown under brown tiles: a steep gable over two balcony doors, carved posts and lanterns by the door, a glazed corner at the right, pickets of honey-coloured boards.", r15, (0, 11.5, 1.2, 9.3), 4.6, 8.2, "#7a4a42", [(1.6, 1.2, 1.2, 2.6), (7.2, 1.3, 1.2, 2.6)],
       [*gabled(1.4, 6.8, 1.0, 5.5, 4.6, 6.7, 8.9, r15, "#7a4a42", [(3.0, 1.5, 4.8, 6.6), (5.2, 1.5, 4.8, 6.6)]), *deck(1.2, 7.0, 4.65, 1.4, "#6a3a2e", "#4a3028", d=1.0), *leaf(4.1, 1.2, .4, 2.6, "#b5834a"), *(slab(t - .08, t + .08, -.35, -.2, 0, 4.5, "#4a3028") for t in (1.4, 6.8)), *wins((10.0, 2.4, .9, 2.8), frame="#3f3a34", d=1.1),
        *foliage([(-.5, 2.6, 0, 1.5), (7.6, 9, 0, 1.4)], d=-1.6, size=.6, colors=("#5a7a35", "#7a3f4a", "#6f9a42")), *pickets(-1, 18, -3.4, "#b5733f", 1.35, .16), *(slab(-1, 18, -3.5, -3.3, -.1, .15, brick) for _ in (0,)), *thujas(13, 18, -1.5, high=3.2)],
       flats=[(0, 8.9, 9.3, 13.4, 4.2), (0, 11.5, 0, 1.2, .2)], kind="gable", over=.7, walls="timber", plinth=.45, chimneys=[dict(t_m=8.2, d_m=4.8, top_m=9.2)], chimney=brick)
    pr("247394519", "17", "a small old house set far back among conifers, ochre plaster under a dark sheet roof, its gable boarded in green.", "#b08a62", (0, 4.6, 0, 12.2), 3.9, 6.9, "#55585a", [(2.2, 1.2, 1.2, 2.5)],
       [slab(-.02, 4.62, -.05, 0, 3.9, 4.1, "#3f7a6a"), *wins((2.3, .9, 4.6, 5.6), d=-.05), *spruce(-4.5, -7.5, 9.5, 3.0, "#4a6a70", "#5f8088"), *thujas(-8, -5.6, -7.4, high=6.5), *fence(-12, "#3f8a4a", t0=-14, t1=8, high=1.35)], flats=[(4.6, 5.5, 0, 12.2, 2.7)], kind="gable", way_of="perpendicular", plinth=.3)
    w19, r19 = "#ebe7da", "#6d2f30"
    pr("247394521", "19", "a new white house under wine-red tiles: a gable of two windows over a tiled porch with a panelled door, a lower wing with a garage at the right, a drive striped in yellow and grey.", w19, (0.6, 10.2, 2.4, 11.5), 4.9, 9.1, r19, [(2.0, 1.4, 1.2, 2.8), (8.8, 1.2, 1.2, 2.8)],
       [*gabled(2.6, 7.8, 1.6, 7, 0, 6.6, 8.7, w19, r19, [(4.2, 1.2, 4.6, 6.1), (6.2, 1.2, 4.6, 6.1)], frame="#8a5a34"), slab(2.9, 7.5, .2, 1.6, 3.0, 3.2, r19), slab(2.7, 7.7, 0, 1.6, 3.2, 3.35, r19), slab(2.9, 7.5, .6, 1.6, 3.35, 3.75, r19), *(slab(t - .12, t + .12, .25, .5, .6, 3.0, w19) for t in (3.0, 7.4)), *leaf(5.2, 1.6, .7, 2.8, "#8a5230", 1.2),
        *stairs(3.2, 7.2, 1.6, .65, "#b3aea3", 4), slab(10.9, 13.4, 3.35, 3.4, .1, 2.4, "#b5774a"), *(slab(10.4 + .6 * k, 11.0 + .6 * k, -6, 3.3, -.02, .05, "#d9a85a" if k % 2 else "#6f7276") for k in range(6)), *thujas(1.2, 2.2, .4, high=1.9), *thujas(8.2, 9.2, .4, high=1.9), *fence(-4.2, "#9aa0a6", t0=-4, t1=16, high=1.3, base="#b3aea3")],
       flats=[(0, 10.2, 0, 2.4, .2), (5.6, 10.2, 11.5, 11.6, 3)], kind="gable", over=.6, frame="#8a5a34", plinth=.5, chimneys=[dict(t_m=8.8, d_m=7.6, top_m=10)], chimney="#8a4a3c")
    out[-1]["params"]["roof"]["parts"].append(dict(kind="gable", ridge="parallel", rect_m=[10.2, 14.4, 3.4, 11.5], ridge_m=7.6, eave_m=4.4, overhang_m=.4))

    # ---- Przemysłowa, the even side
    pr("247391734", "10", "a flat-roofed house of two storeys, beige over red-brown, with a balcony of brown planks under a wide window, a low garage with a red gate, three tall spruces and a bright red picket fence.", "#c9bfae", (0, 8.6, 1.1, 14.7), 6.3, 6.4, "#6a3a34", [(5.0, 2.3, 4.0, 5.9), (5.0, 1.2, 1.1, 2.3)],
       [slab(0, 8.6, 1.06, 1.1, 0, 3.1, "#8f5344"), *wins((5.0, 1.2, 1.1, 2.3), d=1.06), *deck(2.4, 7.4, 3.5, 1.0, "#b3a695", "#6a3a30", d=1.1, planks=True), slab(-.3, 8.9, .8, 14.9, 6.3, 6.5, "#6a3a34"), slab(8.9, 11.9, -.04, 0, .1, 2.0, "#9a3a34"), *(x for t in (-2.2, .4, 2.0) for x in spruce(t, -1.8, 12.5, 2.6, "#3f5a40", "#4f6a4a")),
        *pickets(-3, 13, -2.6, "#b0322f", 1.35, .17), *(slab(t - .2, t + .2, -2.8, -2.4, -.1, 1.5, "#a8a49a") for t in (-3, .2, 3.4, 6.6, 9.8, 13))], flats=[(8.6, 12.1, 0, 6.2, 2.1), (0, 8.6, 0, 1.1, .2)], kind="flat", plinth=.3)
    pr("247391741", "12", "a long white house of two floors under a low roof, almost wholly behind a wall of clipped thujas; black bars between pink piers.", "#d9d6ca", (3.0, 16.0, 3.9, 22.3), 5.0, 6.9, "#5a3f38", [(6.0, 1.6, 3.5, 4.7), (9.6, 1.8, 3.0, 4.8), (13.6, 1.6, 3.5, 4.7), (13.6, 1.6, .9, 2.2)],
       [slab(5.9, 11.1, .2, 3.9, 0, 6.0, "#d9d6ca"), slab(5.6, 11.4, -.2, 4, 6.0, 6.15, "#5a3f38"), *wins((7.2, 1.5, 3.6, 4.8), (9.8, 1.3, 2.9, 4.9), d=.2), *deck(8.8, 10.8, 2.95, .9, "#8d8a84", BLACK, d=.2), *thujas(2, 20, -2.2, high=4.0), *piered(-3.4, 2, 20, color="#c08a86")],
       flats=[(5.9, 11.1, 0, 3.9, .2)], kind="gable", way_of="perpendicular", plinth=.4, over=.4)
    log = "#5f5147"
    pr("247391742", "14", "an old log house gone dark grey-brown, its boarded gables clipped at the top, a rusty red sheet roof, one tall window in a white frame; hops and wild vine have taken the fence.", log, (0, 10.6, 0, 9.6), 4.0, 7.6, "#8a4a40", [(2.4, 1.15, 1.2, 2.75), (5.2, 1.15, 1.2, 2.75), (8.2, 1.15, 1.2, 2.75)],
       [*foliage([(-5, 13, 0, 1.4)], d=-3.2, size=.7, colors=vine), *foliage([(6, 11, 0, 4.2)], d=-2, size=1.1, colors=green), *spruce(-5.2, 3, 9.5, 3.2, "#3f5a44", "#4f6a50")], flats=[(6.9, 10.6, 9.6, 11.4, 4.2)], kind="half_hip", walls="timber", plinth=.4, over=.55, chimneys=[dict(t_m=5.6, d_m=4.8, top_m=8.6)], chimney="#6a4a40")
    pr("247391740", "18", "a low house newly clad in honey-brown boards under a dark standing-seam roof, three great panes of a glazed porch and a window beside it; green netting with a yellow letter-box.", "#93582f", (0.9, 11.3, 1.6, 8.8), 4.1, 8.0, "#4d4a4c", [(9.6, 1.2, 1.2, 2.6)],
       [slab(2.2, 8.0, .1, 1.6, 0, 3.4, "#93582f"), *wins(*((t, 1.5, 1.0, 2.8) for t in (3.2, 5.1, 7.0)), d=.1), dict(rect_m=[1.9, 8.3, -.3, 2.0], from_m=3.4, to_m=4.3, shape="loft", axis="d", ends_m=[[1.9, 8.3, 3.35, 3.5], [1.9, 8.3, 4.2, 4.35]], caps=[True, True], color="#4d4a4c", top="#4d4a4c"), *skylight(5.2, 6.0, 6.9, 3.2, 3.9),
        *fence(-3.2, "#5a5c5a", t0=-3, t1=14, high=1.35), slab(6.4, 7.3, -3.4, -3.1, .8, 1.6, "#e0b52f")], flats=[(0.9, 11.3, 0, 1.6, .2)], kind="gable", walls="timber", plinth=.5, plinth_color="#4a3a32", chimneys=[dict(t_m=6.0, d_m=5.2, top_m=9.0)], chimney="#7a3f38")
    f6, f6d = "#6fae92", "#4f8a70"
    block("247391739", "Budynek dawnych zakładów, ul. Przemysłowa 6", "a two-storey works building in mint green, two long rows of plain windows, a grey loading bay under a canopy and a lower wing at the left; lawn, birch and a mesh fence before it.",
          colors=dict(wall=f6, roof="#77797a", trim=f6d, frame="#eceae4", glass="#5d6a72", plinth="#6a746e", base=f6, sheet="#77797a"), bodies=[dict(rect_m=[6.8, 39.8, 0, 20.1], height_m=8.8, plinth_m=.5, color=f6), dict(rect_m=[0, 6.8, 0, 13.5], height_m=4.9, plinth_m=.4, color="#8fc4aa"), dict(rect_m=[17.5, 36.2, 20.1, 22.2], height_m=4.6, color=f6)],
          stacks=[dict(side=s, kind="window", at_m=t, levels=[0], sill_m=y, height_m=1.6, width_m=1.5, surround=False) for s, ts in (("front", [8.4, 10.4, 18.2, 20.4, 23.0, 25.2, 27.8, 30.0, 32.6, 34.8, 37.6]), ("back", [9, 12, 15])) for t in ts for y in (1.6, 5.6) if not (s == "front" and t < 11 and y < 3) and not (s == "back" and y < 3)],
          blocks=[slab(6.6, 40, -.1, 20.3, 8.8, 9.0, "#8a8d8e"), slab(6.8, 39.8, -.04, 0, 4.2, 4.5, f6d), slab(11.6, 17.0, -3.2, 0, 0, 3.6, "#8f9496"), slab(11.3, 17.3, -3.5, 0, 3.6, 3.85, "#4f5254"), *(slab(t, t + 1.9, -3.25, -3.2, .2, 3.0, "#b9bdbe") for t in (12.0, 14.6)), slab(1.0, 5.6, -.05, 0, .2, 3.0, "#6f9a88"),
                  *(slab(t - .1, t + .1, -.12, 0, 0, 8.8, "#4f8a70") for t in (17.2, 28.9)), *fence(-11, "#a3a8aa", t0=-2, t1=40, high=1.6, gap=.6, base="#9a968d")])
    block("439594798", "Magazyn, ul. Przemysłowa 8", "a windowless store of bare grey-buff blocks under a flat roof, maples and thujas on the street.", colors=dict(wall="#a89a86", roof="#77756f", trim="#8f8372", frame="#8f8372", glass="#5d6a72", plinth="#8f8372", base="#a89a86", sheet="#77756f"),
          bodies=[dict(rect_m=[0, 13.3, 0, 16.5], height_m=4.6, color="#a89a86")], stacks=[], blocks=[slab(-.1, 13.4, -.1, 16.6, 4.6, 4.8, "#6f6a62"), *(slab(0, 13.3, -.012, 0, .4 * k, .4 * k + .03, "#8f8270") for k in range(1, 11)), *fence(-5.5, "#a3a8aa", t0=-4, t1=16, high=1.6, gap=.6, base="#9a968d")])
    s2, dk = "#d8d8d4", "#4a4c50"
    block("364437222", "Sklep spożywczy, ul. Przemysłowa 2", "a shop hall like a great tent: one steep grey roof down to the ground-floor eaves, the gable white at the left and slatted in dark grey at the right, glazed doors in a bright green frame, an open porch on the left slope. The signs are left out.",
          colors=dict(wall=s2, roof="#8f9294", trim=s2, frame=dk, glass="#4d5a62", plinth="#8a8c8c", base=s2, sheet="#8f9294", gable=s2), bodies=[dict(rect_m=[5.0, 30.3, 0, 42.6], height_m=3.4, plinth_m=.2, color=s2), dict(rect_m=[0, 5.1, 23.8, 42.6], height_m=4.1, plinth_m=.2, color="#b3b5b5")],
          roofs=[dict(kind="gable", ridge="perpendicular", rect_m=[5.0, 30.3, 0, 42.6], eave_m=3.2, ridge_m=12.0, overhang_m=.5, color="#8f9294", gable=s2)], stacks=[],
          blocks=[*(slab(17.8 + .42 * k, 18.0 + .42 * k, -.12, -.02, 3.6, 11.6 - .42 * k * .68, dk) for k in range(26)), slab(17.6, 28.6, -.08, 0, .2, 3.3, "#4d5a62"), *(slab(t, t + .1, -.14, 0, .2, 3.3, dk) for t in (17.6, 19.4, 21.2, 23.0, 26.8, 28.5)), slab(23.2, 26.7, -.9, 0, 3.0, 3.4, "#a9c93f"), slab(23.2, 23.6, -.9, 0, 0, 3.0, "#a9c93f"),
                  slab(26.3, 26.7, -.9, 0, 0, 3.0, "#a9c93f"), *(slab(5.1, 6.9, -.06, 0, .2, 2.9, "#5f6468") for _ in (0,)), *(x for t in (12.4, 15.4) for x in spruce(t, -4.2, 11, 1.7, "#665c4c", "#736857")), slab(5, 30.3, -9.5, -2, -.05, .04, "#8d8a86")])

    # ---- Armii Krajowej, the odd side
    ak("247397635", "1", "a white cube with a loggia cut into its upper left corner behind a grey railing, a tall bush over the window, a thick clipped hedge with a red-brown mesh gate.", "#dfe0e2", (0, 8, 1.2, 7.5), 7.6, 7.7, "#6a6c70", [(5.6, 1.1, 4.8, 6.3), (2.2, 1.9, 1.6, 3.0), (5.6, 1.1, 1.6, 3.0)],
       [slab(.5, 4.2, 1.16, 1.2, 4.1, 6.9, "#b9babd"), *wins((2.4, 1.9, 4.2, 6.3), d=1.14), *rail(.4, 4.3, 1.05, 4.1, .95, "#7f8388", .13), slab(.3, 4.4, .95, 1.2, 4.0, 4.1, "#c9cacc"), slab(-.2, 8.2, 1.0, 7.7, 7.6, 7.8, "#6a6c70"), *hedge(-4, 5.6, -3.6, 1.4), *hedge(8.6, 12, -3.6, 1.4), *foliage([(5, 8, 0, 5.6)], d=-1.8, size=1.1, colors=green),
        *fence(-3.7, "#8a3f38", t0=5.6, t1=8.6, high=1.5, gap=.12)], flats=[(0, 8, 0, 1.2, .2)], kind="flat", plinth=.9)
    ak("247397612", "1a", "the same white-grey cube turned round, its loggia at the upper right full of red geraniums, a low roof with zinc vents; a garden behind netting on iron posts.", "#d6d8db", (0, 9.1, 0, 8.1), 7.2, 7.9, "#63666a", [(2.2, 1.2, 4.8, 6.2), (2.2, 1.2, 1.6, 3.0)],
       [slab(5.2, 8.7, -.04, 0, 3.9, 6.6, "#b0b3b7"), *wins((7.0, 1.9, 4.1, 6.2), (7.0, 1.7, 1.2, 3.0), d=-.05), *rail(5.1, 8.8, -.14, 3.9, .95, "#7f8388", .13), *foliage([(5.2, 8.6, 4.5, 5.0)], d=-.3, size=.26, colors=("#d0392f", "#c43a3f", "#4f7a35")), *foliage([(0, 5, 0, 3.4)], d=-2.5, size=1.0, colors=green), *fence(-3.6, "#a3a8aa", t0=-4, t1=13, high=1.4)],
       kind="hip", over=.35, plinth=.9, chimneys=[dict(t_m=3.4, d_m=3.6, top_m=8.9)], chimney="#c9cbcd")
    y3 = "#d9c48f"
    ak("247397634", "3", "a sunny yellow house under orange tiles covered with solar panels and two roof windows, a porch with broad windows, downpipes of dark brown; brick piers with black bars.", y3, (0, 10.6, 2.0, 9.9), 3.8, 7.0, "#c07a55", [(1.4, 1.6, 1.3, 2.7), (8.9, 1.3, .9, 2.8)],
       [slab(3.4, 7.2, 0, 2.0, 0, 3.1, y3), slab(3.1, 7.5, -.3, 2.1, 3.1, 3.25, "#c07a55"), *wins((4.1, .8, 1.2, 2.6), (6.3, 1.5, 1.2, 2.6), d=0), *leaf(3.0, 2.0, .4, 2.6, "#7a4a30"), *(x for t, w in ((1.8, 2.2), (4.4, 1.5), (7.8, 2.6)) for x in skylight(t, 4.9, 6.6, 3.2, 5.4, w, "#3a3f4c")), *(x for t in (3.3, 5.9) for x in skylight(t, 5.0, 5.9, 3.4, 4.6, .8, "#8aa3b5")),
        *foliage([(0, 10, 0, .8)], d=-1.2, size=.35, colors=("#6f9a42", "#b5506a", "#4f7a35")), *piered(-3.2, -1, 11, color="#b0553f")], flats=[(0, 6.9, 9.9, 12.3, 3.7), (0, 3.4, 0, 2, .2), (7.2, 10.6, 0, 2, .2)], kind="gable", over=.5, plinth=.4, chimneys=[dict(t_m=5.2, d_m=6.2, top_m=8.0)], chimney="#a5553f")
    r5 = "#6f2f2c"
    ak("247397637", "5", "a timber house in oxblood red with white-framed windows, a room standing in the roof above its porch; an apple tree and a hedge behind piers of field stones.", r5, (0, 9.8, 2.0, 9.4), 3.7, 7.0, "#5f4a4a", [(1.4, 1.2, 1.3, 2.7), (8.4, 1.2, 1.3, 2.7)],
       [slab(2.7, 7.0, 0, 2.0, 0, 3.4, r5), *wins((3.8, 1.2, 1.2, 2.7), (6.0, 1.2, 1.2, 2.7), d=0), *loft(2.7, 7.0, 3.4, 6.2, r5, "#5f4a4a", [(4.9, 1.6, 4.4, 5.7)], d=1.4, deep=3.6), *hedge(-2, 10, -2.8, 1.5), *(x for k in range(5) for x in (slab(-2.2 + 3.1 * k, -1.6 + 3.1 * k, -3.6, -3.0, -.1, 1.7, "#a59a8c"),)), slab(-2, 11, -3.5, -3.1, -.1, .5, "#9a9084"),
        *foliage([(1, 6, 1.6, 5.2)], d=-1.8, size=1.1, colors=green)], flats=[(4.9, 8.7, 9.4, 14.3, 5.0), (0, 2.7, 0, 2, .2), (7, 9.8, 0, 2, .2)], kind="gable", walls="timber", plinth=.35, chimneys=[dict(t_m=3.4, d_m=5.2, top_m=7.9)], chimney="#8a5a4c")
    ak("247397614", "7", "the smallest house of the street, dark red boards under a grey roof, hidden behind a tall cut hedge of arborvitae; black gates, a fence of brown boards beside the drive.", "#6f3230", (0, 8.1, 2.3, 7.8), 3.9, 6.6, "#6d706c", [(1.4, 1.1, 1.2, 2.5), (6.6, 1.1, 1.2, 2.5)],
       [slab(2.3, 5.1, 0, 2.3, 0, 2.5, "#6f3230"), slab(2.1, 5.3, -.2, 2.4, 2.5, 2.65, "#6d706c"), *wins((3.7, 1.6, 1.0, 2.2), d=0), *hedge(-2.5, 6.8, -2.6, 3.4, 1.0), *fence(-3.3, BLACK, t0=-2.5, t1=12, high=1.3, base=brick)], flats=[(3.5, 7.0, 7.8, 10.0, 3.8), (0, 2.3, 0, 2.3, .2), (5.1, 8.1, 0, 2.3, .2)], kind="gable", walls="timber", plinth=.3, chimneys=[dict(t_m=5.6, d_m=5.0, top_m=7.6)], chimney="#8a5a4c")
    ak("247397623", "9", "a low house sided in pale cream under grey-brown tiles with a brown chimney, two windows to the street, round bushes and a long clipped hedge.", "#dcdccf", (0, 11.9, 0, 9.2), 3.9, 7.5, "#7d776f", [(6.4, 1.2, 1.3, 2.6), (10.6, 1.0, 1.3, 2.6)],
       [*hedge(-2, 12, -3.2, 1.2), *foliage([(7.4, 9.6, 0, 1.7), (1, 5, 0, 1.2)], d=-1.2, size=.7, colors=green), *fence(-3.3, "#7a4a3c", t0=12, t1=17, high=1.3, gap=.14)], kind="gable", walls="timber", plinth=.35, chimneys=[dict(t_m=8.6, d_m=3.2, top_m=8.2)], chimney="#5f4a42")
    ak("247397625", "11", "a chocolate-brown timber house under a wine-red roof; over the glazed porch a gabled room opens on a balcony with carved boards. Two great cypresses hide half of it.", "#5f3a30", (0, 10, 2.0, 9.1), 4.0, 6.9, "#a8384a", [(1.6, 1.3, 1.3, 2.8), (8.4, 1.3, 1.3, 2.8)],
       [slab(3.4, 6.5, 0, 2.0, 0, 3.4, "#5f3a30"), *wins((4.4, 1.5, 1.1, 2.8), (5.9, .9, .6, 2.8), d=0), *gabled(3.0, 7.0, 1.6, 5.5, 4.0, 5.9, 7.4, "#5f3a30", "#a8384a", [(5.0, 2.2, 4.0, 5.8)]), *deck(2.9, 7.1, 3.5, 1.7, "#4a3028", "#4a3028", d=1.6, planks=True), *(x for t in (2.4, 6.2) for x in thujas(t - 1.2, t + 1.2, -2.0, high=5.6)), *fence(-3.4, "#8a5040", t0=-4, t1=13, high=1.3, gap=.12)],
       flats=[(4.2, 6.8, 9.1, 12.1, 4.4), (0, 3.4, 0, 2, .2), (6.5, 10, 0, 2, .2)], kind="gable", walls="timber", plinth=.4, chimneys=[dict(t_m=7.6, d_m=5.4, top_m=7.9)], chimney=brick)
    ak("247397627", "13", "a house sided in white under a bright red sheet roof, its porch carrying a gabled room with two windows; a blue spruce, junipers and a red fence before it.", "#e4e4df", (0, 8.7, 2.0, 9.0), 4.0, 6.8, "#b5453c", [(1.2, 1.1, 1.3, 2.7), (7.4, 1.1, 1.3, 2.7)],
       [*gabled(2.8, 5.9, 0, 5.4, 0, 5.2, 6.9, "#e4e4df", "#b5453c", [(3.7, .9, 3.9, 5.0), (5.0, .9, 3.9, 5.0), (4.4, 1.7, 1.2, 2.7)]), *spruce(-1.4, -1.8, 9, 3.6, "#5a7a7f", "#6f9096"), *foliage([(3, 9, 0, 1.5)], d=-2.6, size=.7, colors=green), *thujas(8.6, 10.4, -2.0, high=6.4), *fence(-3.4, "#a8453c", t0=-4, t1=10, high=1.3, gap=.14)],
       flats=[(5.7, 8.7, 9, 12, 3.8), (0, 2.8, 0, 2, .2), (5.9, 8.7, 0, 2, .2)], kind="gable", walls="timber", plinth=.35, chimneys=[dict(t_m=6.6, d_m=5.2, top_m=7.9)], chimney="#8a7a6a")
    ak("247397618", "15", "a two-storey house in orange-brown boards under a dark low roof, with a lower roof before its ground floor; fruit trees behind concrete piers and brown bars.", "#a8622f", (0, 7.7, 1.2, 5.9), 6.2, 7.7, "#4f3f3c", [(1.9, 1.5, 4.0, 5.3), (5.6, 1.3, 4.0, 5.3)],
       [slab(0, 7.7, .2, 1.2, 0, 3.2, "#a8622f"), slab(-.4, 8.2, -.2, 1.4, 3.2, 3.5, "#5f4038"), *wins((1.9, 1.5, 1.2, 2.6), (5.6, 1.5, 1.2, 2.6), d=.2), *foliage([(0, 6, 0, 2.6)], d=-2.2, size=.9, colors=green), *fence(-3.4, "#5f4038", t0=-2, t1=10, high=1.4, base="#b3aea3"), *(slab(t - .25, t + .25, -3.65, -3.15, -.1, 1.7, "#bdb8ac") for t in (-2, 1, 4, 7, 10))],
       flats=[(0, 7.7, 0, 1.2, .2)], kind="gable", walls="timber", plinth=.4, chimneys=[dict(t_m=3.8, d_m=4.2, top_m=8.5)], chimney=brick)

    # ---- Armii Krajowej, the even side
    ak("247397624", "2", "a white cottage under fresh orange-red tiles, panels of honey-coloured boards beside its brown windows, a lean-to porch in the middle; a low fence of wide brown planks.", "#e6e3da", (0, 12.5, .8, 7.6), 4.0, 7.6, "#b5573f", [(2.2, 1.2, 1.3, 2.8), (10.2, 1.3, 1.3, 2.8)],
       [slab(4.8, 9.0, 0, .8, 0, 3.1, "#e6e3da"), slab(4.6, 9.2, -.3, 1.0, 3.1, 3.3, "#b5573f"), slab(4.6, 9.2, 0, 1.2, 3.3, 3.7, "#b5573f"), slab(5.0, 7.0, -.04, 0, 1.0, 2.2, "#b07a44"), slab(10.9, 12.3, .76, .8, 1.3, 2.8, "#b07a44"), *(slab(-1 + 3 * k, 1.9 + 3 * k, -3.3, -3.24, .15 + .3 * j, .4 + .3 * j, "#6a3a30") for k in range(5) for j in range(4)), *(slab(-1.1 + 3 * k, -.95 + 3 * k, -3.35, -3.2, 0, 1.45, "#4a2c26") for k in range(6)),
        *hedge(-5, -1.6, -2.6, 3.6, 1.1)], flats=[(0, 12.5, 0, .8, .2), (4.5, 10.5, 7.6, 8.9, 4.4)], kind="gable", frame="#8a5a3c", plinth=.4, chimneys=[dict(t_m=7.4, d_m=4.0, top_m=8.5)], chimney="#6a4a40")
    ak("247397619", "4", "a low brown house under one slope of dark sheet, hidden behind a hedge of apple trees and thuja.", "#8a735c", (0, 6.4, 0, 9.3), 2.6, 4.9, "#5f4a42", [(1.8, 1.1, 1.0, 2.1), (4.6, 1.1, 1.0, 2.1)], [*hedge(-2, 8, -2.6, 2.4, 1.0)], kind="gable", plinth=.3)
    g4 = "#6f8a5f"
    ak("247397639", "4a", "a tall olive-green cube with brown boards before its upper balcony and timber brackets under the eaves, a stair climbing to the door at the left; roses, a rowan and black gates.", g4, (1.0, 11.3, 3.7, 14.2), 9.0, 11.1, "#4a4a48", [(3.2, 1.8, 6.9, 8.4), (3.2, 2.2, 3.9, 5.4)],
       [slab(4.3, 11.3, 1.6, 3.7, 0, 6.0, g4), slab(4.1, 11.5, 1.4, 3.7, 6.0, 6.2, "#5f6f52"), *deck(4.2, 11.4, 6.2, 2.2, "#5f6f52", "#4a342c", d=3.7, planks=True), *wins((8.2, 2.2, 3.9, 5.4), (9.4, 1.4, 1.0, 2.2), d=1.6), *wins((6.0, 1.3, 6.4, 8.4), (9.2, 2.0, 6.9, 8.4), d=3.7), slab(.6, 11.7, 1.8, 4, 9.0, 9.15, "#4a4a48"), *(slab(t - .07, t + .07, 1.9, 2.05, 6.2, 9.0, "#8a5a3a") for t in (4.4, 7.8, 11.2)),
        *stairs(1.4, 4.2, 3.7, 2.8, "#a39d93", 9), *leaf(4.9, 1.6, 2.9, 5.0, "#4a342c"), *foliage([(0, 4, 0, 1.6), (5, 9, 0, 1.2)], d=-1.4, size=.6, colors=("#4f7a35", "#b5506a", "#6f9a42")), *fence(-3.4, BLACK, t0=-5, t1=12, high=1.4)], flats=[(0, 4.3, 3.7, 14.2, .2), (4.3, 11.3, 0, 1.6, .2)], kind="hip", over=.5, plinth=1.0, chimneys=[dict(t_m=6.2, d_m=9, top_m=11.9)], chimney="#8a8d8a")
    c6 = "#cbc0a5"
    ak("247397621", "6", "a tall cube of bare cream plaster never finished, a stair at its side, two dark spruces and a blue juniper taller than the roof; red iron fence.", c6, (0, 9.2, 1.9, 9.9), 9.2, 10.4, "#57524e", [(2.2, 1.2, 6.9, 8.3), (6.2, 1.3, 6.9, 8.3), (2.2, 1.2, 3.9, 5.3), (6.2, 1.3, 3.9, 5.3), (6.6, 1.2, 1.2, 2.2)],
       [slab(4.7, 9.2, .4, 1.9, 0, 5.2, c6), *deck(4.6, 9.3, 5.2, 1.5, "#b5a98f", "#b5a98f", d=1.9, planks=True), *wins((7.0, 1.4, 3.7, 4.9), (7.0, 1.2, 1.2, 2.2), d=.4), *stairs(3.0, 4.7, 1.9, 2.6, "#a39d93", 8), *spruce(3.4, -1.8, 13.5, 3.2, "#3f5a40", "#4a6648"), *spruce(8.0, -1.6, 10.5, 3.6, "#4a6a66", "#5a7a76"), *spruce(16.2, -1.4, 14.0, 3.6, "#3f5a40", "#4a6648"), *fence(-3.4, "#9a3f38", t0=-2, t1=17, high=1.3, gap=.3)],
       flats=[(0, 6.5, 9.9, 14.4, 5.3), (4.7, 9.2, 0, .4, .2)], kind="hip", over=.35, frame="#5a3a2c", plinth=1.0, chimneys=[dict(t_m=4.5, d_m=6.4, top_m=11.3)], chimney="#8a7a6a")
    b8 = "#9a6238"
    ak("247397630", "8", "a handsome timber house in honey-brown logs under glossy dark tiles with clipped ends: a boxed dormer of three windows, a white awning over the double door, geraniums on the sills, a fence of brown boards in rising arcs.", b8, (0, 12.1, 2.1, 11.0), 4.1, 7.2, "#3f4146", [(1.6, 1.2, 1.2, 2.7), (10.4, 1.3, 1.2, 2.7)],
       [slab(3.8, 8.3, .6, 2.1, 0, 3.6, b8), slab(3.5, 8.6, .3, 2.2, 3.6, 3.8, "#4a342c"), *wins((4.8, 1.2, 1.2, 2.6), (7.4, 1.2, 1.2, 2.6), frame="#4a342c", d=.6), *leaf(6.1, .6, .4, 2.6, "#4a2f24", 1.1), *(slab(3.9, 8.2, .6 - 1.5 + .25 * k, .6 - 1.25 + .25 * k, 2.75 + .13 * k, 2.82 + .13 * k, "#d9d8d0") for k in range(6)), *foliage([(4.3, 5.3, 1.0, 1.3), (6.9, 7.9, 1.0, 1.3)], d=.4, size=.16, colors=("#d0392f", "#4f7a35")),
        *loft(3.6, 8.5, 4.4, 6.9, b8, "#3f4146", [(t, 1.25, 5.0, 6.4) for t in (4.6, 6.05, 7.5)], d=1.7, deep=4.2), *(slab(round(-5 + .16 * k, 2), round(-4.88 + .16 * k, 2), -3.4, -3.34, .1, round(1.25 + .3 * abs(((k % 18) - 9) / 9), 2), "#5a3a2a") for k in range(118)), *foliage([(-4, 1.2, 0, 4.0)], d=-1.6, size=1.1, colors=("#4f7a35", "#6f9a42", "#a8453c"))],
       flats=[(0.8, 8.3, 11.0, 12.4, 4.2), (8.3, 15.5, 11, 17.1, 5.0), (0, 3.8, 0, 2.1, .2), (8.3, 12.1, 0, 2.1, .2)], kind="half_hip", over=.55, walls="timber", frame="#4a342c", plinth=.45, plinth_color="#5f4a3c", chimneys=[dict(t_m=6.6, d_m=7, top_m=8.1)], chimney="#5f3a30")
    y10, m10 = "#d8bb78", "#7a3440"
    ak("247397629", "10", "a warm yellow house under wine-red tiles, its middle stepping forward with one broad window below and a steep gable with a small one above; red brick piers with black bars, box and hydrangeas.", y10, (0, 10.1, 2.5, 9.5), 3.9, 7.4, m10, [(1.6, 1.3, 1.3, 2.8), (8.6, .9, 1.3, 2.8)],
       [slab(2.9, 7.6, 0, 2.5, 0, 3.6, y10), slab(2.6, 7.9, -.3, 2.6, 3.6, 3.8, m10), *wins((5.2, 2.9, 1.0, 2.9), d=0), *gabled(3.0, 7.0, 1.6, 5.6, 3.8, 5.7, 7.7, y10, m10, [(5.0, 1.4, 4.3, 5.4)]), slab(0, 10.1, 2.46, 2.5, 0, .6, "#7a4038"), *thujas(1.0, 2.4, .4, high=2.8), *foliage([(6, 10, 0, .9)], d=-1, size=.4, colors=("#4f7a35", "#b58a9a")), *piered(-3.2, -2, 14, color="#b0503c")],
       flats=[(3.0, 6.5, 9.5, 12.5, 5.6), (0, 2.9, 0, 2.5, .2), (7.6, 10.1, 0, 2.5, .2)], kind="gable", over=.5, plinth=.5, plinth_color="#7a4038")
    w12, s12 = "#e8e8e6", "#6a4238"
    ak("247397628", "12", "a house sided in white under a brown sheet roof with clipped ends; its porch is all small panes round a brown door, over it a balcony and a pointed gable with three windows.", w12, (0, 10.1, 1.6, 7.6), 4.0, 6.8, s12, [(1.6, 1.1, 1.3, 2.8), (8.6, 1.1, 1.3, 2.8)],
       [slab(2.6, 7.6, 0, 1.6, 0, 3.5, w12), *wins((3.6, 1.5, 1.2, 2.9), (6.6, 1.5, 1.2, 2.9), frame="#5a3028", d=0), *(slab(a, b, -.09, -.04, y, y + .05, "#5a3028") for a, b in ((2.85, 4.35), (5.85, 7.35)) for y in (1.6, 2.05, 2.45)), *leaf(5.1, 0, .5, 2.9, "#5a3028", 1.3), *stairs(4.3, 5.9, 0, .5, "#a39d93", 4),
        *deck(2.5, 7.7, 3.55, 1.7, "#d9d8d4", "#5a3028", d=1.6), *gabled(2.7, 7.5, 1.4, 5.5, 4.0, 5.6, 7.7, w12, s12, [(3.7, .9, 4.3, 5.4), (5.1, .7, 3.7, 5.5), (6.5, .9, 4.3, 5.4)]), slab(0, 10.1, 1.56, 1.6, 0, .5, "#7a4a3f"), *fence(-3.4, "#7a4236", t0=-5, t1=16, high=1.35, gap=.14)],
       flats=[(3.0, 10.1, 7.6, 11.5, 5.2), (0, 2.6, 0, 1.6, .2), (7.6, 10.1, 0, 1.6, .2)], kind="half_hip", walls="timber", plinth=.5, chimneys=[dict(t_m=4.0, d_m=5.2, top_m=7.8)], chimney="#8a5a4c")
    c14, t14 = "#dcc894", "#3f5a48"
    wheel = lambda t, y, d, r=.5: [x for k in range(12) for a in (k * 3.14159 / 6,) for x in (slab(t + r * __import__("math").cos(a) - .07, t + r * __import__("math").cos(a) + .07, d - .06, d, y + r * __import__("math").sin(a) - .07, y + r * __import__("math").sin(a) + .07, "#2c2622"),)] + [slab(t - r, t + r, d - .05, d, y - .03, y + .03, "#2c2622"), slab(t - .03, t + .03, d - .05, d, y - r, y + r, "#2c2622"), slab(t - .1, t + .1, d - .08, d, y - .1, y + .1, "#2c2622")]  # noqa: E731
    ak("247397631", "14", "the house with the cartwheels: cream plaster under dark green tiles, a loggia under a flat roof in the middle with two wheels on its green boards, more wheels on the fence, which stands on a wavy wall of red granite boulders.", c14, (0, 10.2, 0, 8.6), 4.2, 7.6, t14, [(2.0, 1.4, 1.2, 2.8), (5.6, 2.0, 1.2, 2.8), (8.8, 1.2, 1.2, 2.8)],
       [*loft(3.3, 8.2, 4.4, 6.8, c14, "#3a2f2c", [(4.4, .9, 4.6, 6.3), (5.7, .9, 4.6, 6.3), (7.1, .9, 4.6, 6.3)], d=.9, deep=4), slab(3.0, 8.5, -.4, 5, 6.8, 7.0, "#3a2f2c"), *(slab(3.1, 8.4, -.3, -.22, 4.4 + .2 * k, 4.57 + .2 * k, "#4a5a3a") for k in range(5)), slab(3.1, 8.4, -.3, .9, 4.2, 4.4, "#4a5a3a"), *(slab(t - .07, t + .07, -.25, -.1, 4.4, 6.8, "#4a3a30") for t in (3.2, 8.3)), *wheel(4.4, 4.95, -.31), *wheel(7.2, 4.95, -.31),
        *foliage([(1.6, 4.2, 1.2, 3.8)], d=-1.4, size=.8, colors=("#5a2f3a", "#6a3a44", "#4a2a34")), *(slab(round(-5 + .2 * k, 2), round(-4.84 + .2 * k, 2), -3.5, -3.44, .5, 1.6, "#4a4a34") for k in range(98)), *(slab(-5 + .5 * k, -4.5 + .5 * k, -3.75, -3.2, -.1, round(.45 + .22 * __import__("math").sin(k * .8), 2), ("#9a6a60", "#a87f74", "#8a5f58")[k % 3]) for k in range(39)),
        *(x for t in (-3, 1.5, 4.6, 8.0, 12.4) for x in wheel(t, .95, -3.52, .55)), *(slab(t - .25, t + .25, -3.75, -3.25, -.1, 1.75, "#a07a70") for t in (0, 6.2, 10.4, 14.4))],
       flats=[(0, 3.3, 8.6, 13.9, 3.3)], kind="gable", over=.5, frame="#6a4a38", plinth=.4, chimneys=[dict(t_m=6.6, d_m=4.8, top_m=8.4)], chimney="#5f4a42")
    ak("247397633", "16", "a little cottage in cream siding under a patched rust-red sheet roof, its whole middle a glazed veranda with small brown panes; a yellow-green cypress, marigolds and a wire fence.", "#ddd6bd", (0, 9.0, .6, 7.0), 3.2, 6.1, "#a85a4e", [(.9, .9, 1.0, 2.2), (8.1, .9, 1.0, 2.2)],
       [slab(1.9, 7.1, -.9, .6, 0, 2.6, "#e4dfca"), slab(1.6, 7.4, -1.2, .8, 2.6, 2.75, "#c9c4b4"), *wins((3.0, 1.9, 1.05, 2.4), (6.1, 1.7, 1.05, 2.4), frame="#6a342c", d=-.9), *(slab(t, t + .04, -.99, -.95, 1.05, 2.4, "#6a342c") for t in (2.4, 2.75, 3.25, 3.6, 5.7, 6.5)), *leaf(4.6, -.9, .2, 2.4, "#6a342c", 1.2), *thujas(-6.5, -4.5, -1.8, high=5.4), *fence(-3.4, "#7a5a48", t0=-7, t1=10, high=1.2, gap=.4),
        *foliage([(-1.5, 0, 0, .6)], d=-3.8, size=.25, colors=("#e08a2f", "#4f7a35"))], flats=[(3.1, 9, 7.0, 12.2, 2.9), (0, 9, 0, .6, .2)], kind="gable", walls="timber", plinth=.3, chimneys=[dict(t_m=5.2, d_m=3.4, top_m=6.8)], chimney="#7a6a60")
    ak("247397615", "16a", "a yellow house far back from the street, two storeys with a dark balcony under the eaves and a lower wing at its right.", "#d8cb9c", (0, 7.4, 0, 9.8), 7.7, 8.9, "#5f6468", [(2.2, 1.7, 5.2, 6.6), (5.4, 1.7, 5.2, 6.6), (2.2, 1.7, 1.6, 3.1), (5.4, 1.7, 1.6, 3.1)], [*deck(.4, 7.2, 4.5, 1.2, "#8d8a84", "#4a3a34", planks=True), *thujas(-4, 0, -8, high=3.6), *fence(-19, BLACK, t0=-2, t1=6, high=1.5, gap=.14)],
       flats=[(7.4, 12.3, 0, 10.6, 5.0)], kind="hip", over=.5, plinth=.6, chimneys=[dict(t_m=3.4, d_m=6.5, top_m=9.6)], chimney="#8a5a4c")
    ak("247397632", "18", "a low house under a red roof that only glimmers through a thicket of cypresses, spruces and ash saplings.", "#c9c0a8", (0, 11.2, 0, 6.4), 3.1, 5.8, "#a8574a", [(2.4, 1.2, 1.0, 2.2), (6.0, 1.2, 1.0, 2.2), (9.2, 1.2, 1.0, 2.2)], [*foliage([(-2, 3, 0, 4.6), (6, 11, 0, 3.8)], d=-3, size=1.2, colors=green), *spruce(4.6, -2.6, 8.5, 3.4, "#4a6a44", "#5a7a50"), *fence(-4, "#6f5a4c", t0=-4, t1=15, high=1.2, gap=.3)],
       flats=[(0, 11.2, 6.4, 9.5, 2.8)], kind="gable", plinth=.3)
    ak("247397613", "20", "a cream house under dark glossy tiles with a roof window, its long wing running back from the street; rowans and junipers behind black bars, a blank store of grey blocks in the yard.", "#dccb9f", (1.4, 10.1, 0, 14.2), 4.0, 6.4, "#3f4248", [(6.0, 1.1, 1.2, 2.6)],
       [slab(10.1, 14.7, .6, 8, 0, 3.6, "#dccb9f"), dict(rect_m=[10.1, 15.0, .3, 8.4], from_m=3.6, to_m=5.8, shape="tent", plan_m=[[10.1, .3], [15.0, .3], [15.0, 8.4], [10.1, 8.4]], ridge_m=[[10.1, 4.3], [15.0, 4.3]], color="#3f4248", top="#3f4248"), *wins((12.4, 1.1, 1.2, 2.4), d=.6), *foliage([(0, 9, 0, 3.6)], d=-2, size=1.0, colors=("#5a7a35", "#a8622f", "#4f7a35")), *fence(-3.2, BLACK, t0=-5, t1=20, high=1.3)],
       flats=[(0, 1.4, 0, 16, .2), (10.1, 14.7, 0, 13.2, .2)], kind="gable", way_of="perpendicular", plinth=.4)
    o22 = "#a5713f"
    ak("247397617", "22", "a timber house of the old kind in ochre boards under rusty sheet: the door stands back in a little porch in the middle, over it a boxed dormer with a glazed door; white windows with small panes; a lawn behind a wire fence.", o22, (0, 10.3, 1.0, 9.4), 4.0, 7.5, "#96563f", [(2.0, 1.45, 1.2, 2.6), (8.3, 1.45, 1.2, 2.6)],
       [slab(3.6, 6.7, .94, 1.0, 0, 3.3, "#5a3f2c"), *leaf(5.15, .94, .35, 2.5, "#d9d8d0", 1.1), *(slab(t - .1, t + .1, -.2, 0, 0, 3.3, o22) for t in (3.6, 6.7)), slab(3.3, 7.0, -.4, 1.2, 3.3, 3.5, "#96563f"), *(x for a in (3.6, 6.0) for x in pickets(a, a + .7, -.1, "#8a5f38", 1.0, .15)), *steps(4.4, 5.9, .35, 2, "#b3aea3", d=.8), *loft(3.0, 7.3, 3.9, 6.6, o22, "#96563f", [(3.9, .95, 4.9, 6.2), (5.15, .9, 4.3, 6.2), (6.4, .95, 4.9, 6.2)], d=.9, deep=4.2),
        *(slab(t, t + .9, d - .03, d, .3, 1.15, "#8f6034") for t, d in ((1.55, 1.0), (7.85, 1.0))), *fence(-4.6, "#7f7a70", t0=-9, t1=14, high=1.2, gap=.5)], flats=[(0, 10.3, 0, 1.0, .2), (2.4, 7.7, 9.4, 12.1, 2.7)], kind="gable", over=.5, walls="timber", plinth=.35, chimneys=[dict(t_m=5.4, d_m=5.6, top_m=8.4)], chimney="#4a3f3a")

    estate(h, out)
    return out


def estate(h, out):
    """The blocks of flats between the two streets."""
    import today
    E, add, pane, leaf, stack, many, balcony, levels, place, face, disc, gable_mark, put = today._blocks(h, "ul. 29 Listopada and Armii Krajowej, Augustów")
    cream, salmon, peach, plinth, tile = "#e9ddba", "#d99c82", "#e6c79a", "#85564a", "#6a4b43"
    regular = " The order of the cells follows the pictures where the wall was seen and is drawn regularly elsewhere."

    def old(nr, way, anchor, w, d, top, peak, wall, strip, stacks, extra):
        """Three storeys and a steep tiled roof, tall chimneys of red brick standing in rows, a salmon arrow painted on the end wall."""
        high = levels(top, n=3, step=2.95, foot=1.35)

        def more(o):
            o.roof("gable", "perpendicular", (0, w, 0, d), top, peak, 0.45, color=tile, gable=wall, verge_m=0.35)
            for t, at, a, b in stacks:
                o.block(t - a / 2, t + a / 2, at - b / 2, at + b / 2, top + 1.2, peak + 0.9, "#b4563c", "#8a4636")
            for side, line in (("front", 0), ("back", d)):
                o.box(side, line, w / 2 - 1.1, w / 2 + 1.1, 0, 0.03, 1.2, top - 0.2, strip)
                o.shape(side, line, [(0.4, top - 2.2), (w / 2, top + 1.4), (w - 0.4, top - 2.2), (w - 0.4, top - 0.9), (w / 2, top + 2.7), (0.4, top - 0.9)], strip, out=0.045, rows=18)
                for t in (w / 2 - 2.9, w / 2 + 2.9):
                    for y in (2.3, 5.25, 8.2):
                        pane(o, side, line, t - 0.72, t + 0.72, y, y + 1.4, "#f0efeb")
                for t in (w / 2 - 0.95, w / 2 + 0.95):
                    pane(o, side, line, t - 0.5, t + 0.5, top + 0.9, top + 2.1, "#f0efeb", panes=1)
                o.text(side, line, w / 2, top - 0.55, 0.55, f"29 LISTOPADA {nr}", "#8a5040", out=0.08)
            for at in (d * 0.22, d * 0.5, d * 0.78):                                    # roof lights on both slopes
                for s in (1, -1):
                    t = w / 2 + s * w * 0.3
                    y = top + (peak - top) * 0.4
                    o.block(t - 0.5, t + 0.5, at - 0.4, at + 0.4, y - 0.4, y + 0.35, "#55636c", "#55636c")
        look = dict(wall=wall, plinth=plinth, rails=["#8a4f3f", "#7a4638", "#8a4f3f", "#5f4a44"], slab="#b3a695", strip=(2.6, "#dfb27a" if nr != "10" else "#d9c6a0"), door="#6a3a30", canopy="#6a4b43", hood="#8d8f90", slats=True)
        put(way, f"Blok pod stromym dachem, ul. 29 Listopada {nr}", anchor, [(0, w, 0, d, high)],
            [("left", 0, 0, d, "W P W S W P | P W S W P W", 0), ("right", w, 0, d, "W P W W P W | W P W W P W", 0)], look, f"{w} x {d} m, {top} m to the eaves and {peak} m to the ridge.",
            f"one of three alike: cream plaster, {extra}, balconies boarded in brown, brick chimneys as big as wardrobes on a steep tiled roof." + regular, "1960s to 1970s by its shape, insulated after 2005.", more)
        E[-1]["params"]["roofs"] = [r for r in E[-1]["params"].get("roofs", [])]

    old("6", 217424480, [22.9972172, 53.8452357], 11.8, 35.9, 11.5, 16.3, cream, salmon, [(3.4, 10.5, 1.0, 1.8), (3.4, 13.4, 1.0, 1.8), (8.6, 30.5, 1.0, 1.8), (8.6, 27.4, 1.0, 1.8)], "salmon stripes and an arrow on the ends")
    old("8", 217424531, [22.9975452, 53.8454829], 12.0, 35.9, 10.8, 15.7, cream, salmon, [(3.4, 10.5, 1.0, 1.8), (3.4, 13.4, 1.0, 1.8), (8.6, 30.5, 1.0, 1.8), (8.6, 27.4, 1.0, 1.8)], "salmon stripes and an arrow on the ends")
    old("10", 217424495, [22.9980213, 53.8458073], 12.0, 36.0, 11.1, 16.0, "#ddd5c0", "#cdb59a", [(3.4, 10.5, 1.0, 1.8), (3.4, 25.5, 1.0, 1.8), (8.6, 30.5, 1.0, 1.8), (8.6, 8.0, 1.0, 1.8)], "a paler gable")

    # --- the two long slabs of five storeys beside the inner road, each stair of its own colours
    def painted(way, nr, anchor, parts, doors, gardens, sets, look, measured, seen, sign=None):
        faces = []
        for k, (t0, t1, d0, d1, high) in enumerate(parts):
            a, b = (d0, d1) if doors[0] in ("left", "right") else (t0, t1)
            for side, spec in (doors, gardens):
                line = dict(left=t0, right=t1, front=d0, back=d1)[side]
                faces.append((side, line, a, b, spec, k, dict(colors=sets[k % len(sets)], accent=sets[k % len(sets)])))
        put(way, f"Blok w kolorowe pola, ul. Przemysłowa {nr}", anchor, parts, faces, look, measured, seen + regular, "1970s to 1980s block of prefabricated slabs, insulated and painted after 2005.", sign, stacks=[((p[0] + p[1]) / 2, (p[2] + p[3]) / 2, p[4]["top"] + .2) for p in parts])
    high = levels(15.8, n=5, step=2.82, foot=1.15)
    warm, gold, sea = ["#d9804f", "#a5544c"], ["#dfc27f", "#9a5a52"], ["#6fb3a0", "#8fc0cc"]
    look = dict(wall="#e9e5d8", plinth="#8f5a50", rails=["#4a5a5c", "#6a6f70", "#8a4f45", "#4a5a5c"], slab="#b9b4a8", slats=True, out=1.15, hood="#8d9294", gabled=("#5a3a30", "#e4dcc4"), beside=.95, door="#5f3028")
    painted(217424517, "1a", [22.9978987, 53.8457490], [(1.0, 12.2, .3, 16.7, high), (.1, 11.2, 16.7, 33.4, high), (1.0, 12.3, 33.4, 50.0, high), (.1, 11.3, 50.0, 66.6, high)], ("right", "W+ P W+ S:0 W+ P W+"), ("left", "W+ L W+ W+ L W+ W"), [sea, gold, warm, gold], look,
            "four staggered parts of 11 x 16.6 m, 15.8 m to the flat roof.", "five storeys in cream with scattered fields of colour, another colour for every stair: turquoise, yellow and wine, orange; little gabled porches before the doors and bicycles beside them.",
            lambda o: (o.box("back", 66.6, .1, 11.3, 0, .03, 11.0, 15.75, "#dfa08a"), o.box("back", 66.6, .1, 11.3, 0, .03, 5.4, 7.4, "#9fb0b8"), o.text("back", 66.6, 5.7, 9.0, .6, "PRZEMYSŁOWA 1A", "#4a4a48", out=.08), [pane(o, "back", 66.6, 5.0, 6.4, y, y + 1.4, "#f0efeb") for y in (12.6, 6.0, 3.0)]))
    painted(298548671, "1b", [22.9982296, 53.8459381], [(0, 16.9, 1.0, 12.0, high), (16.9, 33.4, .1, 11.6, high), (33.4, 50.6, 1.0, 12.0, high)], ("front", "W+ P W+ S:0 W+ P W+"), ("back", "W+ L W+ W+ L W+ W"), [warm, sea, gold], dict(look, foot=1.15),
            "three staggered parts of 16.7 x 11 m, 16 m to the flat roof.", "the sister of 1a, set across the end of the inner road, with the same scattered fields of orange, turquoise and yellow.")
    high20 = levels(15.9, n=5, step=2.82, foot=1.25)
    painted(247397626, "20", [22.9991502, 53.8469342], [(1.0, 12.1, .3, 16.7, high20), (.1, 11.2, 16.7, 33.5, high20), (1.0, 12.2, 33.5, 50.2, high20)], ("left", "W+ P W+ W S:0 W W+ P"), ("right", "W L W W+ L W W"), [["#c8463c", "#6d7478"], ["#6d7478", "#c8463c"], ["#c8463c", "#6d7478"]],
            dict(look, wall="#b9bda8", plinth="#54585a", rails=["#4a4f52", "#a8443c", "#5f6467"], gabled=None, canopy="#54585a"), "three staggered parts of 11 x 16.6 m, 15.9 m to the flat roof.", "five storeys in grey-green with fields of scarlet and graphite, lawns with clipped bushes towards the main road.")
    E[-1]["name"] = "Blok w czerwone i grafitowe pola, ul. 29 Listopada 20"

    # --- four storeys
    plain = dict(wall="#e2dcc2", plinth="#8a857a", rails=["#b9b4a0", "#8a6a50", "#d9d4c0", "#a39d88"], slab="#b3aea0", strip=(2.4, "#d3c9a4"), door="#6a4a3a", canopy="#7a7468")
    h16 = levels(13.2, n=4, step=2.85, foot=1.3)
    put(217424487, "Blok, ul. 29 Listopada 16", [22.9989790, 53.8465942], [(0, 50.6, 0, 10.9, h16)], [("front", 0, 0, 50.6, "W P W W P W P W W P W W P W", 0), ("back", 10.9, 0, 50.6, "W W S W P W S W W P S W W", 0)], plain, "50.6 x 10.9 m, 13.2 m to the flat roof.",
        "a plain cream block of four storeys behind a belt of old trees, its end wall bare." + regular, "1960s to 1970s by its shape.", lambda o: o.text("left", 0, 5.4, 10.6, .5, "29 LISTOPADA 16", "#6a6458", out=.06), stacks=[(t, 5.4, 13.4) for t in (8, 25, 42)])
    put(247397640, "Blok, ul. 29 Listopada 18", [22.9991010, 53.8468302], [(0, 11.0, 0, 36.1, levels(13.0, n=4, step=2.85, foot=1.2))], [("left", 0, 0, 36.1, "W P W W P W P W W P W", 0), ("right", 11.0, 0, 36.1, "W W S W P W S W P W W", 0)], dict(plain, wall="#ddd6b8"), "11 x 36 m, 13 m to the flat roof.",
        "a cream block of four storeys, birches and spruces between it and the main road." + regular, "1960s to 1970s by its shape.", stacks=[(5.5, t, 13.2) for t in (7, 18, 29)])

    # --- three storeys, staggered
    h14, h17 = levels(10.7, n=3, step=2.82, foot=1.7), levels(10.4, n=3, step=2.82, foot=1.5)
    four = lambda high: [(.4, 17.0, 1.0, 11.9, high), (17.0, 33.4, .2, 11.1, high), (33.4, 49.8, 1.0, 11.9, high), (49.8, 66.5, .2, 11.0, high)]  # noqa: E731
    dim = dict(wall="#b5a98c", plinth="#7a4a42", rails=["#8a4f3f", "#5a8a9a", "#8a6a50", "#6f7a6a"], slab="#8d867a", colors=["#b59a66", "#a39c8c"], door="#7a3a30", canopy="#7a3a30", hood="#b9bcbc", porch="#7a3a30")
    p = four(h14)
    put(217424462, "Blok w uskokach, ul. 29 Listopada 14", [22.9988281, 53.8464099], p, [f for k, (a, b, c, d, _) in enumerate(p) for f in (("front", c, a, b, "W:0 W:0 W S:1 W Q", k), ("back", d, a, b, "W L W W:0 L W", k))], dim, "four staggered parts, 66.7 x 12 m in all, 10.7 m to the flat roof.",
        "three storeys in old plaster gone ochre and grey, each stair standing a step before the next; red-brown doors under little canopies, benches on the strip of lawn." + regular, "1970s by its shape, not yet insulated.", stacks=[((q[0] + q[1]) / 2, 6, 10.9) for q in p])
    p = four(h17)
    put(217424526, "Blok w uskokach, ul. Armii Krajowej 17", [23.0009867, 53.8460787], p, [f for k, (a, b, c, d, _) in enumerate(p) for f in (("front", c, a, b, "L:0 W:0 W P W L:0" if k % 2 else "L:0 W P W:0 W L:0", k), ("back", d, a, b, "W W S W Q", k))],
        dict(wall="#e9e0c4", plinth="#6a4038", rails=["#7a4a3c", "#8a5040", "#6a4034"], slab="#8a6a5a", colors=["#dfae90", "#e2b99c"], slats=True, deep=1.0, pipe="#4a3a36", rim="#4a3a3c", door="#6a3a30", hood="#9a9c9c"), "four staggered parts, 66.7 x 12 m in all, 10.4 m to the flat roof.",
        "three storeys in cream and salmon, deep salmon loggias with brown railings at the corner of each step, a dark edge to the roof; maples and a clipped hedge along the street." + regular, "1970s by its shape, insulated after 2005.", stacks=[((q[0] + q[1]) / 2, 6, 10.6) for q in p])

    # --- the block with rows of gables
    top = 13.6
    h12 = levels(top, n=4, step=2.85, foot=1.5)
    p = [(.1, 11.1, .2, 16.8, h12), (.9, 12.1, 16.8, 33.0, h12), (.1, 11.2, 33.0, 49.4, h12), (.9, 12.1, 49.4, 65.9, h12)]

    def gables(o):
        tiles = "#6b4f49"
        for t0, t1, d0, d1, _ in p:
            o.roof("gable", "perpendicular", (t0, t1, d0, d1), top, 17.5, 0.4, color=tiles, gable="#e3d5ac", verge_m=0.2)
            for k in (0.22, 0.78):
                at = d0 + (d1 - d0) * k
                o.roof("gable", "parallel", (t0 - 0.35, t1 + 0.35, at - 2.3, at + 2.3), top + 1.3, 17.3, 0.35, color=tiles, gable="#e3d5ac", verge_m=0.25)
                o.block(t0 - 0.35, t1 + 0.35, at - 2.3, at + 2.3, 1.2, top + 1.3, "#e3d5ac")
                for side, line in (("left", t0 - 0.35), ("right", t1 + 0.35)):
                    for y in (2.35, 5.2, 8.05, 10.9, 13.6):
                        pane(o, side, line, at - 0.85, at + 0.85, y, y + 1.35, "#efece2", panes=2)
    put(217424559, "Blok z rzędami szczytów, ul. 29 Listopada 12", [22.9986063, 53.8462220], p, [f for k, (a, b, c, d, _) in enumerate(p) for f in (("left", a, c, d, "w . P P . w", k), ("right", b, c, d, "w . P S . w", k))],
        dict(wall="#e9dfbf", plinth="#8a5a4c", rails=["#8a5a44", "#7a4f3c", "#9a6a50"], slab="#a8957a", slats=True, door="#6a3a30", canopy="#5a3a30", post="#5a3a30", porch="#8a5a44"), "four staggered parts, 12 x 66 m in all, 13.6 m to the eaves and 17.5 m to the ridge.",
        "a cream block of the nineties under brown tiles whose fronts rise into rows of steep gables, two to each stair, with brown balconies stacked between them; towards the yard a low wall is painted with trees." + regular, "1988 to 2000 by its form.", gables)

    # --- the hotel
    olive, ivory = "#9a9c86", "#e6dfc6"
    hh = levels(10.6, n=3, step=3.1, foot=.9)
    hb = levels(12.5, n=4, step=2.85, foot=.9)
    hl = dict(top=4.3, n=1, step=3.0, foot=.6)

    def porch(o):
        o.block(20.6, 27.0, 10.6, 17.4, 3.3, 3.75, "#6a5140")
        for t, d in ((20.9, 10.9), (26.6, 10.9), (20.9, 14)):
            o.block(t - .15, t + .15, d - .15, d + .15, 0, 3.3, "#8a6a50")
        for y in (3.95, 7.05):
            o.box("left", 25.9, 1.0, 16.6, 0, .03, y - .35, y + .55, olive)
            o.box("front", 0, 26.6, 40.6, 0, .03, y - .35, y + .55, olive)
        for low, high in ((1.9, 3.3), (5.0, 6.3), (7.85, 9.15), (10.7, 11.6)):                     # the wing towards the harbour, in bands of bottle green
            o.box("back", 43.4, 6.2, 21.3, 0, .03, low, high, "#54705c")
        o.box("back", 43.4, 0, 21.5, 0, .05, 11.8, 12.5, "#5a4038")
        o.box("back", 43.4, 2.4, 4.0, 0, .06, 1.6, 3.9, "#efece4")
        o.box("back", 43.4, 1.6, 6.0, 0, 1.6, 0, 1.5, "#6a7a68")
        o.box("back", 43.4, 1.8, 4.8, 0, 1.2, 4.1, 4.25, "#3a3d40")
        for k in range(5):
            pane(o, "front", 21.6, 2.4 + 4.2 * k, 5.8 + 4.2 * k, .9, 3.2, "#f0efeb", panes=3)
    put(247400030, "Hotel, ul. 29 Listopada 9", [22.9965703, 53.8447281], [(25.9, 41.2, 0, 28.2, hh), (0, 25.8, 21.6, 31.7, hl), (0, 21.5, 31.7, 43.4, hb)],
        [("front", 0, 25.9, 41.2, "W W W W W", 0), ("left", 25.9, 0, 21.6, "W W W W W W W", 0), ("right", 41.2, 0, 28.2, "W W W W W W W W W", 0), ("back", 43.4, 0, 21.5, "W W W W W W W", 2), ("front", 31.7, 0, 21.5, "W W W W W W W", 2)],
        dict(wall=ivory, plinth="#8a8272", frame="#f0efeb"), "a front wing 15 x 28 m, 10.6 m high, a low dining hall and a rear wing 21.5 x 12 m, 12.5 m high.", "a cream hotel of three storeys with olive bands between its windows, a brown canopy before the entrance and a long glazed dining hall; thujas along a low wall with a paved forecourt. The signs are left out." + regular,
        "1970s to 1980s by its shape.", porch)

    from market import mellow
    GUGIK = next(s for e in out for s in e["sources"] if "GUGiK" in s["name"])
    for e in E:
        e["sources"] = [GUGIK, VIEW]
    shed = [dict(rect_m=r, from_m=a, to_m=b, color=c, top=c) for r, a, b, c in [([t, t + 2.4, -.05, 0], .1, 2.2, "#6a4a3a") for t in (1, 4.6, 8.2, 11.8, 15.4, 19)]]
    out.extend(E)
    out.append(dict(target="building-osm-way-291344740", recipe="estate_block", name="Szopy na podwórzu, ul. 29 Listopada 8a", anchors=dict(front=[22.9977739, 53.8456550]), sources=[GUGIK, VIEW],
                    params=mellow(dict(front_at="front", base_m=.1, colors=dict(wall="#8a3f34", roof="#6f4a40", trim="#8a3f34", frame="#eceae4", glass="#5d6a72", plinth="#8f8372", base="#8a3f34", sheet="#6f4a40"), bodies=[dict(rect_m=[0, 22.2, 0, 7.2], height_m=3.2, color="#8a3f34", pattern="timber_upright")],
                                       roofs=[dict(kind="gable", ridge="parallel", rect_m=[0, 22.2, 0, 7.2], eave_m=3.2, ridge_m=4.9, overhang_m=.3, color="#6f4a40", gable="#8a3f34")], stacks=[], blocks=shed)),
                    evidence="Heights from the GUGiK surface model. A long red-boarded row of stores behind the trees, seen only in part on Street View of May 2026; the doors are estimated. Built, judged by eye only, between 1970 and 1995: row of stores."))


def dates():
    return _dates(DATES)
