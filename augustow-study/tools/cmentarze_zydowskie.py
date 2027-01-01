"""What remains today of the two Jewish cemeteries of Augustów.

ul. Zarzecze, the new cemetery (about 1820 to the war): a wood of some 3 ha, and in it the monument of 1981 inside a low fence and a
wall of sixteen rescued matzevot behind it, eight looking to the monument and eight away from it. Laid out from five photographs of 12 September 2024 on
Wikimedia Commons: the plan of the fence was solved from the first of them (its fourteen marks fit to about 5 pixels), the scale from the height of the posts
(ESJF: about 0.5 m; taken 0.58 m, which puts the photographer's phone at 1.5 m). The place is the middle of the positions recorded with four
photographs, good to about 4 m: no orthophoto sees through the crowns.
OpenStreetMap has no outline of this cemetery. overlays.json adds one of our own: the bounds of 1944 (tools/cmentarz.py), good to about 15 m.

ul. Waryńskiego, the cemetery of the ghetto (1941-1942): some twenty large stones and as many pieces laid aslant on old rails, brought here in 2014-2016 from
yards in the town. Every stone's place, size and direction is read off the GUGiK orthophoto of 2025, the slopes from the photographs of
September 2024 (0.4 to 0.7 m at the head of the front stones).

Left out everywhere: the words and names on the stones, the paint that vandals left, candles and lamps."""
import json
from pathlib import Path

from nagrobki import Yard, arch, bearing, oval, taper

COMMONS = "https://commons.wikimedia.org/wiki/File:"
OVERLAYS = Path(__file__).resolve().parents[1] / "overlays.json"
OUTLINE_ID, MEMORIAL_ID = "study-cmentarz-zydowski-zarzecze", "study-pomnik-zarzecze"
GATE = (22.98728625, 53.8517)                                         # the middle of the front of the fence on ul. Zarzecze
AXIS = 13.0                                                           # the way one looks on entering, from the compass of the photographs
HALF, DEEP = 2.62, (-.14, 6.24)                                       # the ground of the fence and the wall: half its width, its depth from the front


def _place(right, deep):
    """Longitude and latitude of a spot told from the middle of the front of the fence."""
    from math import cos, radians, sin
    a = radians(AXIS)
    return [round(GATE[0] + (right * cos(a) + deep * sin(a)) / 65660, 8), round(GATE[1] + (deep * cos(a) - right * sin(a)) / 111132, 8)]


def _photo(title, author, lic, date):
    return dict(name=f"Wikimedia Commons, {title} ({author})", url=COMMONS + title.replace(" ", "_"), license=lic, date=date, status="Observed")


ESJF = lambda page: dict(name="ESJF European Jewish Cemeteries Initiative, survey", url=f"https://www.esjf-cemeteries.org/survey/{page}/", license="Consulted as reference", date="2026-12-22", status="Observed")  # noqa: E731
JEWISHGEN = dict(name="JewishGen Cemetery Discovery Project, Augustów", url="https://cdp.jewishgen.org/kufq", license="Consulted as reference", date="2026-12-22", status="Observed")
YAHAD = dict(name="Yahad-In Unum, Augustów", url="https://yahadmap.org/en/augustow-podlaskie-voivodeship-poland/village-2216", license="Consulted as reference", date="2026-12-22", status="Observed")
GUGIK = dict(name="GUGiK orthophotos of 2019 and 2025", url="https://mapy.geoportal.gov.pl/", license="Open data; consulted as reference", date="2026-12-22", status="Observed")
BLACK, SHEEN, RAIL, MOSS = "#1d1e20", "#2a2b2e", "#22242a", "#686b50"
LIME = ("#8f8e85", "#99978d", "#84837a", "#9d9a8f", "#89887d")
LICHEN = ("#7f7d6b", "#78776d", "#9d9c93", "#85836f")


def _weather(P, o, x, deep, outline, k, turn=0.0):
    """Lichen and flaked patches on the face of a stone, and nothing of what is written on it."""
    from random import Random
    from shapely.geometry import Polygon
    pick, face = Random(k), Polygon(outline).buffer(-.05)
    x0, _, x1, y1 = face.bounds
    done = Polygon()
    for j in range(4):
        cx, cy, r = pick.uniform(x0 + .06, x1 - .06), pick.uniform(.2, y1 - .1), pick.uniform(.07, .14)
        blot = Polygon([(cx + r * pick.uniform(.55, 1.2) * a, cy + r * pick.uniform(.5, 1.1) * b) for a, b in ((1, 0), (.77, .64), (.17, .98), (-.5, .87), (-.94, .34), (-.94, -.34), (-.5, -.87), (.17, -.98), (.77, -.64))]).intersection(face)
        if blot.geom_type == "Polygon" and blot.area > .004 and not blot.intersects(done):
            done = done.union(blot)
            side = -1 if turn else 1
            P.plate(o, x, deep - side * (.075 if side > 0 else .085), [[round(a, 3), round(b, 3)] for a, b in blot.exterior.coords[:-1]], .024, -.05, LICHEN[(k + j) % 4], lean=1.5, turn=turn)


def zarzecze():
    """The monument, its fence and the wall of matzevot."""
    P = Yard()                                                        # laid out from the middle of the ground, told from the front of the fence
    o = (*P.at((0.0, 0.0, AXIS), 0, -sum(DEEP) / 2), AXIS)
    w, d, gap, back, high = 2.48, 4.69, .93, .85, .58
    posts = [(-w, 0), (-gap, 0), (gap, 0), (w, 0), (w, d / 2), (w, d), (back, d), (-back, d), (-w, d), (-w, d / 2)]
    for x, y in posts:
        P.box(o, x, y, .32, .32, -.25, .02, "#77736a")
        P.box(o, x, y, .24, .24, .03, high, BLACK)
        P.box(o, x, y, .25, .25, high, high + .02, SHEEN)
    for k, (a, b) in enumerate(zip(posts, posts[1:] + posts[:1])):
        if k == 1:                                                    # the way in
            continue
        for up in (.2, .46):
            P.bar(o, (*a, up), (*b, up), .055, .055, RAIL)
    slab = ("#76725f", "#7b7665", "#6e6b5d", "#7f7a6a")                # the path of old slabs, half under needles
    for row in range(8):
        for col in range(2):
            P.box(o, -.4 + .74 * col + .05 * (row % 2), -1.35 + .56 * row, .71, .53, -.2, .045 + .012 * ((row * 2 + col) % 3), slab[(row * 3 + col) % 4])
    P.box(o, .95, 2.62, .5, .62, -.2, .05, slab[1])
    P.box(o, -.17, 3.27, .95, .56, -.2, .06, "#a19d92")                # the monument: a stele of black stone on a low block
    P.box(o, -.17, 3.27, .82, .44, .06, .28, BLACK)
    head = [[-.31, 0], [.31, 0], [.31, 1.1], [.285, 1.14], [.285, 1.27], [.2, 1.29], [.13, 1.36], [.05, 1.395], [-.05, 1.395], [-.13, 1.36], [-.2, 1.29], [-.285, 1.27], [-.285, 1.14], [-.31, 1.1]]
    P.plate(o, -.17, 3.33, head, .2, .28, BLACK)
    P.box(o, -.17, 3.223, .1, .012, 1.42, 1.435, "#7d7a70")            # the seven-branched lamp cut in its head
    for r in (.035, .065, .095):
        for s in (-1, 1):
            P.bar(o, (-.17 + s * r, 3.224, 1.55), (-.17 + s * r * .75, 3.224, 1.5), .012, .01, "#7d7a70")
            P.bar(o, (-.17 + s * r * .75, 3.224, 1.5), (-.17, 3.224, 1.465), .012, .01, "#7d7a70")
    P.bar(o, (-.17, 3.224, 1.43), (-.17, 3.224, 1.55), .012, .012, "#7d7a70")
    tints = ("#85817a", "#857368", "#98917f", "#76736c", "#94857a")
    for k in range(14):                                               # pebbles laid on the block, two on the top
        P.ball(o, -.53 + .055 * k, 3.13 + .035 * (k % 2), .085 + .02 * (k % 3), .08, .27, .335 + .012 * (k * 2 % 3), tints[k * 3 % 5])
    P.ball(o, -.17, 3.33, .1, .09, 1.665, 1.76, tints[0])
    P.box(o, -1.78, .92, .78, .62, -.2, .11, "#a29d90")                # the low stone with a plaque by the left side
    P.plate(o, -1.78, .72, taper(.6, .6, .5), .2, .16, "#b3aea2", lean=68)
    P.plate(o, -1.78, .66, taper(.62, .62, .52), .03, .27, "#2f3436", lean=68)
    P.box(o, -1.2, .75, .25, .2, -.05, .06, "#77787a")
    # The wall: right, width and height of each stone, its outline, colour; first the eight that look to the monument, from the left.
    ragged = [[-.33, 0], [.33, 0], [.33, .74], [.24, .72], [.1, .79], [-.02, .84], [-.2, .9], [-.33, 1.0]]
    horn = [[-.25, 0], [.25, 0], [.25, .92], [.12, 1.1], [.02, .99], [-.25, .97]]
    broken = [[-.38, 0], [.38, 0], [.38, .42], [.18, .74], [-.38, .77]]
    low = [[-.32, 0], [.32, 0], [.32, .44], [.2, .5], [-.05, .4], [-.32, .37]]
    front = [(-2.17, arch(.46, .95, .16)), (-1.68, horn), (-1.19, arch(.46, .98)), (-.65, taper(.58, .56, 1.13)), (-.01, arch(.66, 1.28)), (.67, ragged), (1.4, broken), (2.12, low)]
    for k, (x, outline) in enumerate(front):
        P.plate(o, x, 5.72 + .035 * x, outline, .15, -.05, LIME[k * 2 % 5], lean=1.5)
        _weather(P, o, x, 5.72 + .035 * x, outline, k)
    # And the eight behind them, seen from the other side: from the viewer's left there, which is the right here.
    rear = [(2.05, arch(.74, .6, .24)), (1.33, arch(.55, .67)), (.72, arch(.58, 1.02)), (.1, arch(.54, 1.2)), (-.45, arch(.48, 1.16)), (-.98, arch(.44, 1.17)), (-1.46, arch(.42, 1.08)), (-1.9, arch(.4, 1.12, .12))]
    for k, (x, outline) in enumerate(rear):
        P.plate(o, x, 5.93 + .035 * x, outline, .17, -.05, LIME[(k * 2 + 1) % 5], lean=1.5, turn=180)
        _weather(P, o, x, 5.93 + .035 * x, outline, k + 8, turn=180)
    P.plate(o, 1.42, 5.88, [[-.36, 0], [.36, 0], [.34, .6], [.2, .8], [-.15, .86], [-.36, .7]], .1, -.05, "#8f8d80")
    P.plate(o, .98, 5.84, arch(.6, .93, .25), .1, -.05, "#97958a")
    for x, y, r, c in ((-1.45, 5.45, .17, "#73755a"), (-1.05, 5.42, .27, MOSS), (-.68, 5.4, .24, "#6f7258"), (-.1, 5.42, .17, "#a19f92"), (.12, 5.45, .2, "#97948a"), (-.42, 5.42, .15, "#8a8078"), (.36, 5.47, .13, "#a5a293")):
        P.plate(o, x, y, oval(2 * r, 1.7 * r, 9), .09, -.05, c, lean=18)  # seven small pieces at its foot
    return dict(target=MEMORIAL_ID, recipe="stacked_shapes", name="Pomnik i lapidarium na nowym cmentarzu żydowskim", params=dict(parts=P),
                evidence="Drawn after five photographs of September 2024 (looked at, not copied): the black stele of 1981 on a low block with pebbles, square black posts with two rails open at the front, a path of old slabs, "
                         "a low stone with a plaque, and behind them a wall of sixteen matzevot set back to back with seven small pieces, all brought back to the cemetery; none stands in its first place (ESJF). "
                         "The plan was solved from the photograph, good to about 0.2 m; heights to about 0.1 m; the place in the wood comes from the positions recorded with the photographs and is good to about 4 m. "
                         "Guessed: the left end of the wall, half hidden on every picture, and the depth of the stones. The words, the names, the lamps and the graffiti are left out.",
                sources=[*(_photo(f"Nowy Cmentarz Żydowski w Augustowie ({k}).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12") for k in (1, 2, 3, 4)),
                         _photo("IMG Nowy Cmentarz Żydowski w Augustowie (5).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12"), ESJF("augustow-new-jewish-cemetery"), JEWISHGEN, YAHAD])


def wood():
    """The cemetery itself: no graves stand in it, so none are drawn."""
    return dict(target=OUTLINE_ID, recipe="grave_field", name="Nowy cmentarz żydowski", params=dict(fill=0),
                evidence="Founded about 1820, about 3 ha, wrecked during and after the war: today a wood without a fence, no gravestone in its first place. The outline is our own reading of the aerial photograph of October 1944, good to about 15 m.",
                sources=[ESJF("augustow-new-jewish-cemetery"), JEWISHGEN])


def write_overlays():
    """The outline and the place of the monument, which OpenStreetMap lacks, as features of our own with their sources; and trodden ground."""
    import cmentarz
    import cmentarz_parafialny
    import cmentarz_studzieniczna
    import pomosty
    ring = [[round(v, 7) for v in cmentarz.lonlat(x, y)] for x, y in [*cmentarz.JEWISH, cmentarz.JEWISH[0]]]
    own = dict(kind="memorial", status="Estimated", attribution="Domy Augustowa, own reading")
    features = [dict(type="Feature", id=OUTLINE_ID, properties=dict(own, name="Nowy cmentarz żydowski", structure="cemetery", religion="jewish",
                                                                      sourceUrl="https://www.esjf-cemeteries.org/survey/augustow-new-jewish-cemetery/"), geometry=dict(type="Polygon", coordinates=[ring])),
                dict(type="Feature", id=MEMORIAL_ID, properties=dict(own, name="Pomnik i lapidarium na nowym cmentarzu żydowskim", sourceUrl=COMMONS + "Nowy_Cmentarz_Żydowski_w_Augustowie_(1).jpg"),
                     geometry=dict(type="Polygon", coordinates=[[_place(x, y) for x, y in ((-HALF, DEEP[0]), (HALF, DEEP[0]), (HALF, DEEP[1]), (-HALF, DEEP[1]), (-HALF, DEEP[0]))]])),
                # the trodden ground round them, bare under needles on all the photographs
                dict(type="Feature", id=MEMORIAL_ID + "-ziemia", properties=dict(attribution=own["attribution"], status="Estimated", kind="parcel", parcelCover="earth"),
                     geometry=dict(type="Polygon", coordinates=[[_place(x, y) for x, y in ((-3.4, -1), (-1.4, -2.2), (-1.2, -6), (.9, -6.4), (1.3, -2.4), (4.2, -2.6), (5.2, .5), (4.6, 4), (5.4, 7.2), (3.2, 8.6), (-1, 8), (-3.4, 7.4), (-3, 3), (-3.4, -1))]]))]
    sources = [dict(name="Domy Augustowa: the bounds of the new Jewish cemetery, read off the aerial photograph of 26 October 1944 (frame 640), and the place of its monument, from the positions of photographs on Wikimedia Commons",
                    url="https://commons.wikimedia.org/wiki/Category:New_Jewish_Cemetery_in_Augustów", license="Own estimate; the pictures were consulted as reference", date="2026-12-22", status="Estimated"),
               dict(name="GUGiK orthophotos of 2019 and 2025: the alleys of the cemeteries in Studzieniczna and in Augustów", url="https://mapy.geoportal.gov.pl/", license="Open data; consulted as reference", date="2026-12-22", status="Derived")]
    features += cmentarz_studzieniczna.paths() + cmentarz_parafialny.paths() + pomosty.jetties()
    sources.append(pomosty.SOURCE)
    line = lambda rows: ",\n".join("  " + json.dumps(row, ensure_ascii=False) for row in rows)  # noqa: E731
    OVERLAYS.write_text('{\n "features": [\n' + line(features) + '\n ],\n "sources": [\n' + line(sources) + "\n ]\n}\n")


# --- ul. Waryńskiego ---------------------------------------------------------------------------------------------------------------------
WAY = "1314692349"
CORNERS = ((-21.07, -14.82), (-18.44, -19.85))                        # the front of the fence, metres from the middle of the outline
LEFT, RIGHT = (13.2, 18.5), (19.93, 13.59)                            # its far ends
# Stones as the orthophoto shows them: the middle of the foot (east, north), the bearing towards the head, width, length on the plan.
FRONT = dict(pair=(-16.83, -15.35, 34, .66, .69), disc=(-16.57, -16.03, 33, .69, .74), left=(-16.29, -13.75, 34, .78, 1.71), iron=(-15.19, -14.25, 45, .60, 1.04), right=(-14.60, -15.60, 36, .78, 1.54))
ROWS = [  # height of the head, stones
    (.37, [(-12.04, -11.51, 38, .78, 1.20), (-11.28, -12.16, 36, .75, 1.16), (-10.79, -12.67, 38, .69, .99)]),
    (.30, [(-11.52, -8.80, 33, .75, 1.23), (-10.86, -9.48, 34, .75, 1.15), (-10.15, -10.18, 34, .69, 1.14), (-9.05, -10.51, 42, .60, .47)]),
    (.42, [(-8.53, -8.44, 30, .69, .97), (-8.08, -9.19, 34, .72, 1.10), (-7.53, -9.92, 38, .72, 1.06)]),
    (.34, [(-8.12, -5.17, 42, .82, .96), (-7.55, -5.78, 40, .66, .94), (-7.25, -6.53, 40, .60, 1.28), (-6.33, -6.69, 34, .56, .79), (-5.73, -7.40, 46, .60, .76), (-5.20, -7.95, 46, .56, .64)]),
]
PIECES = [(-7.4, -4.1, .45), (-6.55, -5.0, .42), (-5.9, -5.75, .42), (-5.1, -6.6, .42), (-6.7, -2.13, .5), (-6.25, -2.62, .4), (-5.83, -3.12, .45), (-5.52, -3.52, .34), (-5.12, -3.87, .5), (-4.83, -3.38, .36),
          (-4.67, -4.33, .46), (-4.35, -4.0, .33), (-4.47, -4.85, .4), (-4.2, -5.2, .44), (-3.85, -5.6, .5), (-3.45, -5.95, .38)]
LAST = [(-4.62, -.87, .5), (-4.3, -1.3, .52), (-3.95, -1.73, .48), (-3.59, -2.12, .55), (-3.0, -2.83, .55), (-2.57, -3.26, .52), (-2.22, -3.68, .42)]
RUST, FOOTING, IRON, OLD_RAIL = "#7d4838", "#a29c90", "#6a4032", "#4a3a32"
SAND = ("#a0967f", "#948d7d", "#a89d86", "#8a8576", "#a69b83", "#807b70")
GREENS = ("#4d6a35", "#587540", "#41602f")


def _lying(P, stone, high, outline, color, thick=.13):
    """A stone laid aslant, its head on a rail."""
    from math import asin, degrees, hypot
    e, n, way, _, flat = stone
    long = hypot(flat, high)
    P.plate((e, n, way), 0, 0, outline(long), thick, thick / 2 - .08, color, lean=90 - degrees(asin(high / long)))


def _mesh(P, a, b, high=1.25, step=2.1):
    """Frames of painted mesh on a low footing: the frames in full, the mesh by a few of its wires, kept once and repeated."""
    way, long = bearing(a, b)
    n, spot = max(1, round(long / step)), (*a, way - 90)              # to the right along the line
    each = long / n
    P.bar(spot, (0, 0, .02), (long, 0, .02), .22, .3, FOOTING)
    panel = Yard()
    zero = (0.0, 0.0, 0.0)
    for up in (.24, high):
        panel.bar(zero, (.05, 0, up), (each - .05, 0, up), .035, .04, RUST)
    panel.bar(zero, (0, 0, .1), (0, 0, high + .08), .06, .06, RUST)
    panel.bar(zero, (.07, 0, .24), (.07, 0, high), .03, .03, RUST)
    wires = 9
    for k in range(1, wires):
        for s in (0, 1):                                              # the lozenges of the mesh, as a net of slanting wires
            x0, x1 = each * k / wires, each * (k + (1.6 if s else -1.6)) / wires
            x1 = min(each - .05, max(.07, x1))
            panel.bar(zero, (x0, 0, .25), (x1, 0, high - .02), .007, .007, "#8a5a4b")
    for k in range(1, 4):
        panel.bar(zero, (.07, 0, .24 + (high - .24) * k / 4), (each - .05, 0, .24 + (high - .24) * k / 4), .007, .007, "#8a5a4b")
    P.append(dict(shape="repeat", parts=list(panel), placements=[[*P.at(spot, each * k), round(spot[2], 1)] for k in range(n)]))
    P.bar(spot, (long, 0, .1), (long, 0, high + .08), .06, .06, RUST)


def warynskiego():
    P = Yard()
    a, b = CORNERS
    _mesh(P, a, b, step=2.85)                                         # the front with the gate leaf, then both sides
    _mesh(P, LEFT, a)
    _mesh(P, b, RIGHT)
    way, _ = bearing(a, b)
    P.bar((*b, way - 90), (-.1, 0, 0), (-.1, 0, 1.36), .07, .07, RUST)
    # The front stones: a pair of tablets broken in two, a round one, and three large matzevot, the middle one of cast iron on a wedge of concrete.
    e, n, turn, wide, flat = FRONT["pair"]
    for s in (-1, 1):
        _lying(P, (*P.at((e, n, turn), s * .17), turn, .32, flat), .13, lambda long, s=s: [[-.16, 0], [.16, 0], [.16 if s < 0 else .155, long], [-.16, long - (.05 if s < 0 else 0)]], SAND[2 if s < 0 else 1])
    _lying(P, FRONT["disc"], .17, lambda long: oval(.7, long), SAND[4])
    _lying(P, FRONT["left"], .5, lambda long: arch(.78, long, .3), SAND[1], .16)
    _lying(P, FRONT["right"], .66, lambda long: arch(.78, long, .24, shoulder=.05), SAND[0], .16)
    for key, high, c, wide, rise, foot in (("left", .5, "#9b9483", .64, .24, .34), ("right", .66, "#a69a80", .62, .19, .3)):  # the sunk field, its words left out
        e, n, turn, _, flat = FRONT[key]
        from math import asin, degrees, hypot
        long = hypot(flat, high)
        lean = 90 - degrees(asin(high / long))
        step = foot * flat / long
        P.plate((e, n, turn), 0, step, arch(wide, long - foot - .08, rise), .02, .075 + .08 / (flat / long) + foot * high / long - .08, c, lean=lean)
    e, n, turn, wide, flat = FRONT["iron"]
    spot = (e, n, turn)
    long, slope = 1.19, 61.0
    P.append(dict(shape="plate", at_m=P.at(spot, 0, 0), outline=[[0, -.1], [flat, -.1], [flat, .52], [0, .03]], thick_m=wide - .04, from_m=0, turn_deg=turn - 90, lean_deg=0, color="#aca89d"))
    up = lambda s, off: (s * .885 - off * .466, .02 + s * .466 + off * .885)  # noqa: E731   (along the slope and off it, as deep and up)

    def iron(outline, s, off, thick, color, right=0.0):
        deep, high = up(s, off)
        P.plate(spot, right, deep, outline, thick, high, color, lean=slope)
    iron(arch(wide, long, .14, shoulder=.05), 0, .02, .045, IRON)
    iron(taper(.44, .44, .66), .28, .046, .012, "#5c372c")
    iron(arch(.42, .13, .12), .99, .046, .02, "#774a3a")
    iron(taper(.6, .56, .2), 0, .05, .02, "#734436")
    for s in (-1, 1):
        iron(taper(.05, .05, .74), .23, .055, .03, "#774a3a", right=s * .255)
    P.box((-13.46, -12.93, 38), 0, 0, .8, .5, -.2, .14, "#8a8b8a")     # the marker: a small headstone of speckled dark stone in three steps
    P.box((-13.46, -12.93, 38), 0, .02, .61, .36, .14, .43, "#6f7173")
    P.plate((-13.46, -12.93, 38), 0, .03, arch(.44, .74, .17), .16, .43, "#6a6c6f")
    P.box((-13.46, -12.93, 38), 0, -.055, .3, .014, .94, .99, "#2c2d2f")   # two lines of its lettering, as bars
    P.box((-13.46, -12.93, 38), 0, -.055, .32, .014, .84, .89, "#2c2d2f")
    for e, n, r in ((-14.05, -12.9, .3), (-13.0, -13.6, .28)):
        P.drum((e, n, 20), 0, 0, r, r * .92, -.1, .09, SAND[3], sides=9)
    for k, (e, n, r) in enumerate(((-15.65, -13.72, .13), (-15.42, -13.5, .15), (-15.36, -13.76, .12), (-15.62, -13.48, .11), (-15.5, -13.62, .11))):
        P.ball((e, n, 30 * k), 0, 0, 2 * r, 1.7 * r, -.06 + (.1 if k == 4 else 0), r * 1.25 + (.13 if k == 4 else 0), ("#8f7a70", "#a39a90", "#7d6a64", "#b0a69a", "#96908a")[k])
    for j, (e, n, size, count) in enumerate(((-16.95, -14.35, .46, 9), (-16.6, -14.75, .4, 8), (-17.4, -14.85, .42, 8), (-14.5, -14.7, .28, 7), (-13.95, -15.65, .26, 7), (-12.85, -13.95, .24, 7))):
        for k in range(count):                                        # clumps of broad leaves among the front stones
            P.plate((e, n, 360 / count * k + 17 * j), 0, .05 + .03 * (k % 2), oval(size * .52, size, 7), .012, 0, GREENS[(j + k) % 3], lean=28 + 17 * (k % 3))
    heads = (lambda long, w: arch(w, long, .2), lambda long, w: [[-w / 2, 0], [w / 2, 0], [w / 2, long - .04], [-w / 2, long]], lambda long, w: arch(w, long, .1, 6), lambda long, w: [[-w / 2, 0], [w / 2, 0], [w / 2, long * .8], [w * .2, long], [-w / 2, long * .93]])
    for r, (high, stones) in enumerate(ROWS):
        for k, stone in enumerate(stones):
            dark = r == 1 and k == 3
            _lying(P, stone, high, lambda long, k=k, r=r, w=stone[3]: heads[(k * 2 + r) % 4](long, w), "#5d6064" if dark else SAND[(k * 2 + r * 3) % 6])
        ends = [P.at(s[:3], 0, s[4] * .72) for s in (stones[0], stones[-1])]
        way, long = bearing(*ends)
        P.bar((*ends[0], way - 90), (-.45, 0, high * .72 - .16), (long + .45, 0, high * .72 - .16), .08, .13, OLD_RAIL)   # the rail under their heads
        for s in (-.3, long / 2, long + .3):
            P.box((*ends[0], way - 90), s, 0, .22, .22, -.1, high * .72 - .23, "#6c645b")
    for k, (e, n, w) in enumerate(PIECES):
        _lying(P, (e, n, 38 + 9 * (k % 3), w, w * .9), .12 + .03 * (k % 3), lambda long, w=w, k=k: heads[k % 4](long, w), SAND[(k * 5 + 2) % 6], .1)
    way, long = bearing((-4.35, -.28), (-1.09, -4.06))                 # the last row leans on a low kerb of brick
    P.box((-2.72, -2.17, way - 90), 0, 0, long, .24, -.2, .3, "#a79c8d")
    for k, (e, n, w) in enumerate(LAST):
        P.plate((e, n, 40), 0, .1, heads[k * 3 % 4](.62 + .06 * (k % 3), w), .1, -.03, SAND[(k * 2 + 1) % 6] if k % 3 else "#84685c", lean=33)
    return dict(target=f"osm-way-{WAY}-memorial-0", recipe="stacked_shapes", name="Cmentarz ofiar getta przy ul. Waryńskiego", params=dict(parts=P),
                evidence="The burial ground of the ghetto in the Baraki, where those who died and were murdered in 1941-1942 were buried (Virtual Shtetl, POLIN; about sixty people by Yahad-In Unum). In November 2014 matzevot that had served as stairs were "
                         "dug out of two yards in the town; laid on pieces of railway rail they were unveiled here on 22 May 2015, and more came until 2016: about thirty whole stones and fifty pieces, one of cast iron, most likely from "
                         "ul. Zarzecze (ESJF, Radio Białystok). The small headstone says only that this is a Jewish cemetery and stood alone here in 2011; the monument of 1981 stands at ul. Zarzecze, not here. The sources disagree about the ground: JewishGen, "
                         "Yahad-In Unum and older guides put the first cemetery of the town, of the 17th to 19th century, on it; Polish Wikipedia puts that one at ul. Wilcza, today Polna, ESJF at ul. Żabia, and Virtual Shtetl dates this one after 1941. "
                         "Outline from OpenStreetMap. The place, size and direction of every larger stone from the GUGiK orthophoto of 2025, slopes and shapes from photographs of September 2024 (looked at, not copied). "
                         "Twenty-two larger stones and twenty-three small ones are drawn. Estimated: the smallest pieces, the blocks under the rails, the far end of the fence. Names and inscriptions are left out.",
                sources=[dict(name="OpenStreetMap contributors", url=f"https://www.openstreetmap.org/way/{WAY}", license="ODbL 1.0", date="2026-12-18", status="Observed"),
                         *(_photo(f"Cmentarz ofiar narodowości żydowskiej w Augustowie ({k}).jpg", "Lesnydzban", "CC BY 4.0", "2024-09-12") for k in (1, 2, 3, 4)),
                         *(_photo(f"Jewish victims cemetery in Augustow 0{k}.jpg", "Witia", "CC BY-SA 3.0", "2011-04-28") for k in (1, 2)),
                         dict(name="Street View, September 2024", url="https://www.google.com/maps/", license="Consulted as reference", date="2026-12-22", status="Observed"), GUGIK,
                         dict(name="Wirtualny Sztetl (Muzeum POLIN), Cmentarz żydowski gettowy w Augustowie", url="https://sztetl.org.pl/pl/miejscowosci/a/663-augustow/114-cmentarze/6543-cmentarz-zydowski-gettowy-w-augustowie-ul-warynskiego",
                              license="Consulted as reference", date="2026-12-22", status="Observed"),
                         dict(name="Polskie Radio Białystok, 22 May 2015", url="https://www.radio.bialystok.pl/wiadomosci/index/id/124056", license="Consulted as reference", date="2026-12-22", status="Observed"),
                         ESJF("augustow-ghetto-jewish-cemetery"), JEWISHGEN, YAHAD])


# Trees as (longitude, latitude, height, crown, form). At ul. Zarzecze the young wood round the clearing, which the height model hides under the
# pines: seen on every photograph, each place a guess. At ul. Waryńskiego the trees over the neighbour's fence, off the orthophoto.
def trees():
    from random import Random
    pick, out = Random(1981), []
    for k in range(34):
        from math import cos, pi, sin
        a, r = 2 * pi * k / 34 * 3 + pick.uniform(-.1, .1), 7.6 + 4.2 * (k % 3) + pick.uniform(-1, 1)
        x, y = r * cos(a), 3 + r * sin(a)
        if y < 0 and abs(x) < 2.2:                                    # the way in stays open
            continue
        lon, lat = _place(x, y)
        out.append([round(lon, 6), round(lat, 6), round(pick.uniform(7, 13), 1), round(pick.uniform(3, 4.4), 1), "broadleaf"])
    lon, lat = _place(3.9, 5.8)                                       # the old pine at the right end of the wall
    out.append([round(lon, 6), round(lat, 6), 27.0, 6.0, "pine"])
    return out + [[23.000492, 53.839007, 6.5, 4.4, "broadleaf"], [23.000521, 53.839021, 8.0, 3.8, "conifer"], [23.000563, 53.839045, 6.5, 3.4, "conifer"]]


def plant():
    path = Path(__file__).resolve().parents[1] / "trees.json"
    text = path.read_text()
    store, own = json.loads(text), trees()
    have = {tuple(t) for t in store["trees"]}
    if missing := [t for t in own if tuple(t) not in have]:
        store["trees"] += missing
        path.write_text(json.dumps(store, ensure_ascii=False, separators=(",", ":")) + ("\n" if text.endswith("\n") else ""))


def monuments():
    write_overlays()
    plant()
    return [zarzecze(), wood(), warynskiego()]
