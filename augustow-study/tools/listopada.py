"""Ulica 29 Listopada between the lock and the crossroads: the long old house by the water, a block of flats, three houses behind thujas and a concrete frame nobody has finished. Read off Street View of May 2026."""
import xml.etree.ElementTree as ET
from math import hypot

from market import dates as _dates
from market import foliage, writers
from plain import kit, spruce
from slowackiego import BROWN, yard
from studzieniczna import _Parts
from swierkowa import thujas, tidy

VIEW = {"name": "Google Street View, ulica 29 Listopada, May 2026 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2026-05", "status": "Observed"}
DATES = {"217424466": (1955, 1972, "small block of flats"), "247403327": (1980, 2000, "house under a tiled hipped roof"), "247403334": (1965, 1990, "house with a gable over the door"), "247403356": (1958, 1975, "plastered house with a gable in its front"),
         "217424519": (1985, 2005, "concrete frame left unfinished"), "247400031": (1890, 1944, "long gabled house by the water, on the photographs of October 1944")}
KX, KY = 65660.0, 111132.0


def skeleton(way="217424519"):
    """Four floors of columns and slabs standing open to the wind."""
    r = ET.parse("district.osm").getroot()
    nodes = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in r.findall("node")}
    ring = [nodes[n.get("ref")] for w in r.findall("way") if w.get("id") == way for n in w.findall("nd")][:-1]
    lon, lat = sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)
    at = [((x - lon) * KX, (y - lat) * KY) for x, y in ring]
    a, b, c = at[0], at[1], at[2]
    if hypot(b[0] - a[0], b[1] - a[1]) < hypot(c[0] - b[0], c[1] - b[1]):
        a, b, c = b, c, at[3]
    long_, deep = hypot(b[0] - a[0], b[1] - a[1]), hypot(c[0] - b[0], c[1] - b[1])
    u, v = ((b[0] - a[0]) / long_, (b[1] - a[1]) / long_), ((c[0] - b[0]) / deep, (c[1] - b[1]) / deep)
    P = _Parts()
    spot = lambda s, d: (round(u[0] * s + v[0] * d, 3), round(u[1] * s + v[1] * d, 3))  # noqa: E731
    concrete, shade, floor = "#a9a69d", "#8f8c84", 3.55
    for k in range(5):                                               # the slabs, each with an edge beam
        y = floor * k
        P.beam((*spot(-long_ / 2, 0), y + .02), (*spot(long_ / 2, 0), y + .02), round(deep, 2), .28, concrete if k else shade)
        for d in (-deep / 2 + .2, deep / 2 - .2):
            P.beam((*spot(-long_ / 2, d), y - .3), (*spot(long_ / 2, d), y - .3), .4, .5, shade)
    for i in range(8):
        for j in range(5):
            x, z = spot(-long_ / 2 + .3 + (long_ - .6) * i / 7, -deep / 2 + .3 + (deep - .6) * j / 4)
            P.beam((x, z, -.3), (x, z, floor * 4), .45, .45, concrete)
    block_, pale = "#b9b7b0", "#c6c4bd"
    put = lambda t, d: spot(long_ / 2 - t, d - deep / 2)  # noqa: E731  # t from the left end as seen from the street, d from the street
    wall = lambda t0, d0, t1, d1, y, high, wide=.3, color=block_: P.beam((*put(t0, d0), y), (*put(t1, d1), y), wide, high, color)  # noqa: E731
    for t0, t1 in ((.2, 13), (15, 27.5), (30, long_ - .2)):          # only the lowest floor was ever closed in with pale blocks
        wall(t0, .25, t1, .25, 1.3, 2.6)
    wall(.2, .2, .2, deep * .55, 1.6, 3.2)
    wall(.2, deep * .7, .2, deep - .2, 1.6, 3.2)
    right = long_ - 2.6                                              # the pier of blocks beside the stair, a small square hole in every floor
    for d0, d1 in ((.1, .4), (4.6, 4.9)):
        wall(right, (d0 + d1) / 2, long_ - .1, (d0 + d1) / 2, floor * 2 + .6, floor * 4 + 1.2, .3, pale)
    wall(long_ - .25, .2, long_ - .25, 4.8, floor * 2 + .6, floor * 4 + 1.2, .3, pale)
    for k in range(4):
        wall(right + .8, .22, right + 1.8, .22, floor * k + 1.9, 1.0, .4, "#4a4a48")
    wall(right + .3, .6, long_ - .3, .6, floor * 4 + 1.4, 1.0, .9, pale)
    for k in range(4):                                               # two flights to a floor, seen through the open bay
        y = floor * k + .2
        P.beam((*put(right - 4.2, 1.2), y), (*put(right - .6, 1.2), y + floor / 2), 1.2, .3, shade)
        P.beam((*put(right - .6, 2.6), y + floor / 2), (*put(right - 4.2, 2.6), y + floor), 1.2, .3, shade)
        P.beam((*put(right - .6, .6), y + floor / 2), (*put(right - .6, 3.2), y + floor / 2), 1.2, .2, concrete)
    for s in (-1, 1):                                                # the deep beam round the top
        P.beam((*spot(-long_ / 2, s * (deep / 2 - .1)), floor * 4 + .25), (*spot(long_ / 2, s * (deep / 2 - .1)), floor * 4 + .25), .25, .6, concrete)
    return dict(target=f"building-osm-way-{way}", recipe="stacked_shapes", name="Niedokończony budynek, ul. 29 Listopada 4b", params=dict(parts=P),
                evidence="Street View of May 2026 shows a bare concrete frame of four floors, columns and slabs without walls, standing in young trees; the lowest floor closed with pale blocks, a stair beside a pier of blocks at the end towards the water; size from the map outline and the GUGiK surface model (about 14.5 m). The number of columns is an estimate. The banner on it is left out.",
                sources=[VIEW])


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of May 2026")
    low, box, fence, piered, slab, quoins = yard(town, "29 Listopada")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    sea, sand = "#4f6b5f", "#b9b29c"
    low("247400031", "7", "Dom", "a very long low house standing with its gable to the street and its side to the lake: the ground floor painted dark green, the gable sand-coloured with three windows framed in green, a boarded band between them, the shop door in the middle behind a drawn-back grille.", sand, "#33463d", [],
        eave=4.9, plinth=.3, plinth_color="#3f564c", trim=sand, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=7.7, rect_m=[3.8, 14.4, 0, 38.7], overhang_m=.5)], annexes=[dict(rect_m=[-.2, 4.1, 18.2, 24.2], height_m=6.4)],
        blocks=[slab(3.8, 14.4, -.03, 0, 0, 3.3, sea), slab(3.8, 14.4, -.14, 0, 3.3, 4.3, "#a5805f"), *(slab(3.8, 14.4, -.16, 0, y, y + .02, "#8d6a4c") for y in (3.55, 3.8, 4.05)), *wins((9.1, 1.3, .05, 2.4), (6.0, 1.0, .9, 2.6), (12.2, 1.1, .9, 2.6), d=-.03, frame="#3a4f45"),
                *wins((7.0, .9, 4.9, 5.9), (9.1, 1.6, 4.9, 6.1), (11.2, .9, 4.9, 5.9), frame=sea), *(slab(3.5, 3.6, d, d + .1, 0, 1.1, BROWN) for d in range(0, 18, 2)), slab(3.5, 3.6, 0, 17, .95, 1.1, BROWN)])
    flat, rose = "#d3cdb4", "#d59a84"
    box("217424466", "11", "a small block of three floors under a hipped roof of grey sheet with tall ventilation chimneys, cream above and salmon on the ground floor, brown bars on the balconies at its corner; limes and spruces in front.", flat, (0, 31.4, 0, 11.3), 12.2, 15.4, "#6b6a6d",
        [(t, 1.5, y, y + 1.5) for t in (2.6, 6.0, 9.4, 13.4, 17.4, 21.4, 24.8) for y in (2.3, 5.3, 8.3)], [slab(0, 31.4, -.02, 0, 1.2, 4.5, rose), *wins(*((t, 1.5, 2.3, 3.8) for t in (2.6, 6.0, 9.4, 13.4, 17.4, 21.4, 24.8)), d=-.02), *(x for y in (2.0, 5.0, 8.0) for x in (*wins((28.6, 1.6, y, y + 2.1), d=-.02), *deck(27.5, 29.7, y, .8, "#c5bfa9", BROWN))),
         *(slab(t, t + .9, 5, 5.6, 14, 16.6, "#b5b0a5") for t in (6, 15, 24)), *spruce(8, -5, 12, 3.0), *foliage([(9.5, 16, 1.0, 6.5)], d=-4.5, size=1.0, colors=("#4f7a35", "#5a8a3a", "#456b2a"))], plinth=1.2, plinth_color="#c98a72", name="Blok")
    low("247403327", "13", "Dom", "a pale house under steep hipped roofs of plum-brown tiles, hidden to the eaves by a row of tall thujas and a dark board fence.", "#dcd7c9", "#5f4348", [(10.6, 1.3), (14.2, 1.3)], eave=4.2, high=1.5, sill=1.3,
        parts=[dict(kind="hip", ridge="parallel", ridge_m=8.2, rect_m=[6.4, 17.4, 0, 9.0], overhang_m=.5), dict(kind="hip", ridge="parallel", ridge_m=6.2, eave_m=3.2, rect_m=[0, 8.1, 3.8, 10.8], overhang_m=.4)],
        blocks=[*loft(10.6, 14.4, 4.2, 6.4, "#dcd7c9", "#5f4348", [(12.5, 1.6, 4.7, 6.0)], d=.6, deep=3.0), *thujas([-7, -5, -3, -1, 1.2, 4.2, 6.6, 9.2, 12.6], -5, 6.0), *pickets(-9, 18, -8, "#4a3a33", 1.7, .22)])
    y15 = "#c9bb94"
    low("247403334", "15", "Dom", "a sand-yellow house under brown tiles with a gabled bay standing out of the roof over the door; great clipped yews before its windows.", y15, "#5f4a43", [(1.6, 1.3), (9.4, 1.3)], eave=4.2, high=1.5, sill=1.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.0, rect_m=[0, 11.1, 0, 8.8], overhang_m=.5)], drop=("annexes",),
        blocks=[slab(3.2, 7.2, -.2, 1.2, 0, 6.2, y15), dict(rect_m=[2.8, 7.6, -.5, 5], from_m=6.2, to_m=7.9, color=y15, top="#5f4a43", shape="gable"), *wins((5.2, 1.4, 4.6, 6.0), (5.2, 1.0, .3, 2.4), d=-.2), dict(rect_m=[-.4, 3.2, -4.6, -1.2], from_m=0, to_m=3.2, color="#35602d", shape="sphere"), dict(rect_m=[7.6, 12.2, -5, -1.0], from_m=0, to_m=4.0, color="#3f6b34", shape="sphere"), *fence(-7, BROWN, t0=-3, t1=15)])
    g17 = "#b5ab98"
    low("247403356", "17", "Dom", "a grey-beige plastered house whose middle rises in a plain gable with two windows over two; everything round it has grown into a thicket.", g17, "#7d7a77", [(1.4, 1.2), (9.8, 1.2)], eave=4.4, high=1.5, sill=1.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.0, rect_m=[0, 11.6, 0, 12.8], overhang_m=.35)], drop=("annexes",),
        blocks=[slab(3.0, 7.8, -.25, 1.6, 0, 6.2, g17), dict(rect_m=[2.6, 8.2, -.55, 5.8], from_m=6.2, to_m=7.8, color=g17, top="#7d7a77", shape="gable"), *wins((4.2, 1.1, 4.4, 5.9), (6.6, 1.1, 4.4, 5.9), (4.2, 1.1, 1.3, 2.8), (6.6, 1.1, 1.3, 2.8), d=-.25), *foliage([(-8, 2, 0, 4.0), (8, 17, 0, 4.4)], d=-4.5, size=.9, colors=("#5a8a35", "#6f9a42", "#4f7a2f")), *foliage([(2, 8, 0, 1.4)], d=-5, size=.6, colors=("#5a8a35", "#6f9a42"))])
    return tidy(out)                                                 # the skeleton is written by monuments.py


def dates():
    return _dates({k: v for k, v in DATES.items() if k != "247400031"})
