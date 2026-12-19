"""Ulica Mariana Jonkajtysa between Wojska Polskiego and Polna: the arcaded row of the nineties and the houses across from it."""
from maja import canopy, flat_opening
from market import balcony, bow, foliage, rail, writers
from market import dates as _dates

VIEW = {"name": "Google Street View, ulica Mariana Jonkajtysa, September 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}

DATES = {
    "250102655": (1994, 2004, "arcaded house with an arched attic"), "250102653": (1994, 2004, "arcaded house with an arched attic"), "250102651": (1994, 2004, "arcaded house with an arched attic"),
    "250102658": (1994, 2005, "arcaded corner house with curved balconies"), "250102562": (1994, 2005, "rear wing of the corner house"), "439567112": (1998, 2010, "shop house with two gables"), "439567078": (1995, 2008, "three-storey house with an arched porch"),
}


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street front read off Street View of 2024")
    glass = "#4d5a62"

    def arcade(way, no, at, wide, wall, strips, frame, low_wall, pink, seen):
        """Three storeys over an arcade, an attic with an arched middle set back behind a railed terrace."""
        a, b = strips
        mid = (a + b) / 2
        town(way, f"Dom z podcieniem, ul. Mariana Jonkajtysa {no}", seen, dict(wall=wall, side=wall, trim="#efe6d2", plinth="#a5563f", roof="#6b4a40", frame=frame, door="#8d5a34", glass=glass, rail="#8f9498", stone="#a5563f"), anchors=dict(front=at), eave_m=9.9, plinth_m=.3, drop=("annexes",),
             roof=dict(dormers=[], parts=[dict(kind="flat", ridge="parallel", ridge_m=10.0)]), storeys=[dict(sill_m=4.75, height_m=1.7, width_m=1.8, bays_t_m=[a + 1.3, b - 1.3]), dict(sill_m=4.75, height_m=1.7, width_m=2.3, bays_t_m=[mid]), dict(sill_m=7.45, height_m=1.5, width_m=1.7, bays_t_m=[a + 1.3, b - 1.3])],
             front=dict(doors=[]), facades=dict(back=dict(bays_m=[2.2, wide / 2, wide - 2.2], storeys=[dict(sill_m=s, height_m=1.5, width_m=1.5) for s in (1.2, 4.7, 7.4)], color=wall)),
             blocks=[*(x for t0, t1 in ((0, a), (b, wide)) for x in (dict(rect_m=[t0, t1, -.02, 0], from_m=4.1, to_m=8.3, color=pink, top=pink), *canopy(t0 - .05, t1 + .05, 8.9, .7, "#6b4a40", .16, .5))),
                     dict(rect_m=[-.05, wide + .05, -.55, 0], from_m=3.15, to_m=4.15, color="#efe6d2", top="#e0d6c0"), *(dict(rect_m=[t - .22, t + .22, -.5, -.06], from_m=-.2, to_m=3.15, color=c, top=c) for t, c in ((.25, pink), (mid - .35, "#b5a08a"), (mid + .35, "#b5a08a"), (wide - .25, pink))),
                     dict(rect_m=[0, wide, -1.4, 0], from_m=-.3, to_m=.28, color="#a5563f", top="#b0604a"), dict(rect_m=[0, wide, -1.75, -1.4], from_m=-.3, to_m=.12, color="#a5563f", top="#b0604a"),
                     dict(rect_m=[.1, wide - .1, -.03, 0], from_m=.3, to_m=3.15, color=low_wall, top=low_wall), *(x for t, w, y0 in ((a + 1.1, 3.0, 1.0), (mid, 1.1, .3), (b - 1.6, 2.4, 1.0)) for x in flat_opening(t, w, y0, 2.75, glass, frame)), *flat_opening(wide - .95, 1.0, .3, 2.7, "#8d5a34", "#8d5a34"),
                     dict(rect_m=[mid - .95, mid + .95, -.05, 0], from_m=6.95, to_m=9.3, color="#5d5048", top="#5d5048"), dict(rect_m=[mid - .7, mid + .7, -.08, -.05], from_m=7.0, to_m=9.1, color=glass, top=glass), *bow(mid, 1.35, 6.95, 1.0, "#d9ccb0", "#7d6a5a"),
                     dict(rect_m=[a, b, -.3, .2], from_m=9.75, to_m=9.95, color="#efe6d2", top="#d5cab2"), *rail(a, mid - 1.4, -.25, 9.95, .9, "#8f9498"), *rail(mid + 1.4, b, -.25, 9.95, .9, "#8f9498"), *bow(mid, 1.4, 9.95, 1.1, "#d9ccb0", "#8f9498"),
                     dict(rect_m=[.6, wide - .6, 1.3, 12.6], from_m=9.9, to_m=12.4, color=wall, top="#7d7a76"), dict(rect_m=[.3, wide - .3, 1.1, 12.8], from_m=12.4, to_m=12.6, color="#6b4a40", top="#7d7a76"),
                     *(dict(rect_m=[mid - w, mid + w, .75, 4.5], from_m=12.0 + .16 * k, to_m=12.17 + .16 * k, color=wall, top="#8a8782") for k in range(9) for w in [2.3 * (1 - ((k + .3) / 9.3) ** 2) ** .5]), dict(rect_m=[mid - 2.3, mid + 2.3, .75, 1.3], from_m=9.95, to_m=12.05, color=wall, top=wall),
                     *(dict(rect_m=[t - .7, t + .7, .7, .75], from_m=10.0, to_m=12.2, color=c, top=c) for t, c in ((mid, glass),)), *(dict(rect_m=[t - .55, t + .55, 1.25, 1.3], from_m=10.6, to_m=12.0, color=glass, top=glass) for t in (a + 1.0, b - 1.0))])

    note = "three storeys over an arcade with paired round posts, a curved balcony in the middle, an attic with an arched brow behind a railed terrace, narrow side strips under little tiled roofs, red steps along the pavement"
    arcade("250102655", "2", [22.9769118, 53.8423586], 12.8, "#eadfbd", (1.6, 11.2), "#8d5a34", "#e3cd94", "#dfb3a0", f"{note}; cream with salmon strips and brown windows.")
    arcade("250102653", "4", [22.9767646, 53.8424258], 11.9, "#e9e6dc", (1.2, 10.9), "#f1efe8", "#e3cd94", "#d5d3cc", f"{note}; near white with grey strips and white windows.")
    arcade("250102651", "6", [22.9766297, 53.8424874], 10.7, "#e5dcc3", (1.0, 9.9), "#f1efe8", "#e8c56a", "#d9c9a8", f"{note}; sand with white windows and red awnings of tile.")
    # the white corner house
    wh, iron = "#e6e4de", "#3f4244"
    ring = dict(wall=wh, side=wh, trim="#cfccc4", plinth="#4d4a48", roof="#4a4e50", frame="#3a3d40", door="#3a3d40", glass=glass, rail=iron, stone="#7d7a76")
    town("250102658", "Dom narożny z łukowymi balkonami, ul. Mariana Jonkajtysa 8", "a white corner house on thick grey posts: a deep arcade with steps and rails over a dark brick base, long bowed balconies on three floors, a cut corner with its own column of round balconies, and arched brows over the attic.", ring, anchors=dict(front=[22.9764816, 53.8425513]), eave_m=12.6, plinth_m=.9,
         corners=[dict(at="front-left", size_m=4.2, bays_m=[2.9])], roof=dict(dormers=[], parts=[dict(kind="flat", ridge="parallel", ridge_m=12.8)]), storeys=[dict(sill_m=s, height_m=2.0, width_m=1.8, bays_t_m=[6.6, 9.2, 11.8]) for s in (4.2, 7.1, 10.0)], front=dict(doors=[]),
         blocks=[dict(rect_m=[4.4, 15.4, -.04, 0], from_m=.9, to_m=3.5, color="#5d5a58", top="#5d5a58"), *(x for t, w in ((6.6, 2.2), (10.2, 2.4), (13.4, 1.8)) for x in flat_opening(t, w, 1.1, 3.2, glass, "#3a3d40", .09)), *(dict(rect_m=[t - .35, t + .35, -1.1, -.4], from_m=-.2, to_m=3.6, color="#8d8f90", top="#8d8f90") for t in (4.7, 8.6, 12.0, 15.0)),
                 dict(rect_m=[4.3, 15.4, -1.15, 0], from_m=3.5, to_m=3.95, color=wh, top="#b5b3ad"), dict(rect_m=[4.3, 15.4, -1.0, 0], from_m=-.2, to_m=.95, color="#4d4a48", top="#7d7a76"), *rail(5.1, 14.6, -.95, .95, .95, iron), *(x for y in (3.95, 6.85, 9.75) for x in bow(9.3, 4.5, y, 1.5, "#b5b3ad", iron, 17, power=.35)),
                 *(dict(rect_m=[9.3 - w, 9.3 + w, .2, 9.0], from_m=12.6 + .2 * k, to_m=12.81 + .2 * k, color=wh, top="#4a4e50") for k in range(9) for w in [5.2 * (1 - ((k + .2) / 9.2) ** 2) ** .5])])
    town("250102562", "Dom narożny z łukowymi balkonami, ul. Mariana Jonkajtysa 10", "the rear wing of the white corner house along the lane, with a round-arched brow, plain windows and small balconies.", ring, anchors=dict(front=[22.9764776, 53.8425529]), eave_m=12.6, plinth_m=.9, roof=dict(dormers=[], parts=[dict(kind="hip", ridge="parallel", ridge_m=14.6)]),
         storeys=[], front=dict(doors=[]), facades=dict(left=dict(bays_m=[2.0, 5.6, 9.4], storeys=[dict(sill_m=s, height_m=1.6, width_m=1.5) for s in (1.4, 4.3, 7.2, 10.1)], color=wh), right=dict(bays_m=[8.0], storeys=[dict(sill_m=s, height_m=1.5, width_m=1.3) for s in (1.4, 4.3, 7.2, 10.1)], color=wh), back=dict(bays_m=[2.4, 6.0, 9.6, 13.0], storeys=[dict(sill_m=s, height_m=1.5, width_m=1.4) for s in (1.4, 4.3, 7.2, 10.1)], color=wh)))
    # across the street
    tan, band = "#d2bfa0", "#8d7a6b"
    town("439567112", "Dom handlowy z dwoma szczytami, ul. Mariana Jonkajtysa 1", "a long beige house banded with grey-brown between the windows, two flat-topped gables over a green tiled roof, shop windows behind a stair and a ramp, a glazed porch at the right.",
         dict(wall=tan, side=tan, trim="#c0ac8c", plinth="#7d6a5d", roof="#3f6a5a", frame="#f1efe8", door="#5a3a30", glass="#5d707c", rail="#4d3a35", stone="#8d7a6b"), anchors=dict(front=[22.9767523, 53.8424314]), eave_m=8.6, plinth_m=.8,
         roof=dict(dormers=[], parts=[dict(kind="gable", ridge="parallel", ridge_m=12.6, rect_m=[0, 22.9, 0, 10.3]), dict(kind="flat", ridge="parallel", ridge_m=2.8, rect_m=[22.9, 27.1, 0, 10.3], eave_m=2.7)]), storeys=[dict(sill_m=5.1, height_m=1.4, width_m=1.3, bays_t_m=[4.2, 7.0, 16.2, 19.0])],
         front=dict(doors=[], gables=[dict(t0_m=a, t1_m=a + 5.9, eave_m=10.9, peak_m=12.9, openings=[dict(width_m=1.1, height_m=1.1, sill_m=8.8, offset_m=o) for o in (-1.2, 1.2)]) for a in (5.4, 13.6)]),
         blocks=[*(dict(rect_m=[p, q, -.03, 0], from_m=y0, to_m=y1, color=band, top=band) for y0, y1, spans in ((5.1, 6.5, ((4.95, 6.25), (7.75, 15.45), (16.95, 18.25))),) for p, q in spans), *(dict(rect_m=[p, q, -.03, 0], from_m=8.8, to_m=9.9, color=band, top=band) for p, q in ((5.5, 6.4), (7.8, 8.9), (10.3, 11.2), (13.7, 14.6), (16.0, 17.1), (18.5, 19.4))),
                 *(x for t, w in ((3.6, 2.6), (6.8, 2.6), (10.0, 2.8), (13.4, 2.6)) for x in flat_opening(t, w, 1.0, 3.3, glass)), dict(rect_m=[0, 22.9, -1.9, 0], from_m=-.2, to_m=.8, color="#7d6a5d", top="#9a8a7c"), *(dict(rect_m=[8.2, 15.4, -1.9 - .32 * (k + 1), -1.9 - .32 * k], from_m=-.2, to_m=.64 - .16 * k, color="#8d7a6b", top="#a59585") for k in range(4)), *rail(.1, 8.2, -1.85, .8, .95, "#4d3a35"), *rail(15.4, 22.8, -1.85, .8, .95, "#4d3a35"),
                 dict(rect_m=[15.6, 22.6, -1.7, 0], from_m=3.0, to_m=3.25, color="#5a3a30", top="#5a3a30"), *(dict(rect_m=[t, t + .14, -1.7, -1.56], from_m=.8, to_m=3.0, color="#5a3a30", top="#5a3a30") for t in (15.7, 18.0, 20.3, 22.4)), *flat_opening(19.0, 5.6, .9, 2.8, "#5d6b70", "#5a3a30")])
    yel, gr = "#dcc679", "#9d9c9c"
    town("439567078", "Dom, ul. Mariana Jonkajtysa 27", "a narrow three-storey house of yellow plaster with a grey middle strip and a flat-topped gable over it, an arched porch roof on posts, steep dark roofs at the sides; it stands far back behind its yard.",
         dict(wall=yel, side=yel, trim="#c9b266", plinth="#8d8a86", roof="#5d4a45", frame="#f1efe8", door="#8d8a86", glass=glass, rail="#5a3a30", stone="#a59c90"), anchors=dict(front=[22.9759502, 53.8427965]), eave_m=8.8, plinth_m=.4, roof=dict(dormers=[], parts=[dict(kind="gable", ridge="perpendicular", ridge_m=12.4, rect_m=[0, 10.1, 0, 13.9])]),
         storeys=[dict(sill_m=s, height_m=1.5, width_m=1.5, bays_t_m=[1.8, 8.3]) for s in (4.4, 7.2)], front=dict(doors=[]), facades={k: dict(bays_m=[3.0, 7.0, 11.0], storeys=[dict(sill_m=s, height_m=1.4, width_m=1.2) for s in (1.4, 4.4, 7.2)], color=yel) for k in ("left", "right")},
         blocks=[dict(rect_m=[0, 10.1, -.02, .3], from_m=8.8, to_m=9.4, color=yel, top="#5d4a45"), dict(rect_m=[3.0, 7.1, -.25, .6], from_m=.4, to_m=10.3, color=gr, top="#5d4a45"), *(dict(rect_m=[3.0 + .35 * k, 7.1 - .35 * k, -.28, .6], from_m=10.3 + .14 * k, to_m=10.44 + .14 * k, color=yel, top="#5d4a45") for k in range(4)), *(dict(rect_m=[4.2, 5.9, -.3, -.25], from_m=y, to_m=y + 1.5, color=c, top=c) for y, c in ((4.4, glass), (7.2, glass))),
                 dict(rect_m=[3.9, 6.2, -.3, -.25], from_m=.4, to_m=2.8, color="#e6e4de", top="#e6e4de"), dict(rect_m=[4.05, 6.05, -.33, -.3], from_m=.5, to_m=2.6, color=glass, top=glass), *(dict(rect_m=[2.6 + .49 * k, 3.1 + .49 * k, -1.9, 0], from_m=3.0 + .55 * (1 - ((k - 4.5) / 5) ** 2), to_m=3.2 + .55 * (1 - ((k - 4.5) / 5) ** 2), color="#e9e4d2", top="#8d8a86") for k in range(10)), *(dict(rect_m=[t, t + .22, -1.85, -1.63], from_m=0, to_m=3.05, color="#e9e4d2", top="#e9e4d2") for t in (2.7, 7.2)),
                 *foliage([(8.6, 9.6, 0, 3.6), (10.2, 11.2, 0, 3.9)], d=-2.0, size=.45, colors=("#34502f", "#3f5d38", "#2d4729"))])
    return out


def dates():
    return _dates(DATES)
