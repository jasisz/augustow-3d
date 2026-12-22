"""What remains today of the new Jewish cemetery of Augustów.

ul. Zarzecze, the new cemetery (about 1820 to the war): a wood of some 3 ha, and in it the monument of 1981 inside a low fence and a
wall of sixteen rescued matzevot behind it, eight looking to the monument and eight away from it. Laid out from five photographs of 12 September 2024 on
Wikimedia Commons: the plan of the fence was solved from the first of them (its fourteen marks fit to about 5 pixels), the scale from the height of the posts
(ESJF: about 0.5 m; taken 0.58 m, which puts the photographer's phone at 1.5 m). The place is the middle of the positions recorded with four
photographs, good to about 4 m: no orthophoto sees through the crowns.
OpenStreetMap has no outline of this cemetery. overlays.json adds one of our own: the bounds of 1944 (tools/cmentarz.py), good to about 15 m.

Left out everywhere: the words and names on the stones, the paint that vandals left, candles and lamps."""
import json
from pathlib import Path

from nagrobki import Yard, arch, oval, taper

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
    """The outline and the place of the monument, which OpenStreetMap lacks, as features of our own with their sources."""
    import cmentarz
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
                    url="https://commons.wikimedia.org/wiki/Category:New_Jewish_Cemetery_in_Augustów", license="Own estimate; the pictures were consulted as reference", date="2026-12-22", status="Estimated")]
    OVERLAYS.write_text(json.dumps(dict(features=features, sources=sources), ensure_ascii=False, indent=1) + "\n")


# Trees as (longitude, latitude, height, crown, form). At ul. Zarzecze the young wood round the clearing, which the height model hides under the
# pines: seen on every photograph, each place a guess.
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
    return out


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
    return [zarzecze(), wood()]
