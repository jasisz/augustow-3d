"""Buildings that took their look from the generic recipe, read off Street View (round fourteen): Nadbrzeżna by the river and
the corner of Nad Nettą, the timber and rendered houses of Letniskowa, the hospital outbuildings and the empty house on
Szpitalna, and single houses on Śluzowa, Dąbrowskiej, Nadrzeczna, Wojska Polskiego and Jarzębinowa. The plans from the map, the
eaves and ridges from the GUGiK surface model; places along the fronts were read off the panoramas from the camera's own
position, scaled by the mapped corners. Walls that were not seen are guessed and say so. Decoration stands at least a
centimetre off the wall behind it and no two shades share a plane."""
from market import dates as _dates
from market import foliage, rail, stairs, writers
from schematy8 import WHITE, pane, slab, slats, view
from schematy10 import door
from schematy11 import on, window_on
from schematy12 import DARK, GLASS, bare, colors, flat, gate, shed, sheet, unlined, wedge
from schematy13 import face, hood, posts

DATES = {
    "246796193": (1998, 2010, "half of a twin house of cream render under a many-gabled brown roof"),
    "246796192": (1998, 2010, "half of a twin house with a glazed winter garden over a terrace"),
    "246796190": (1988, 2000, "orange house of two wings with loggias and a garage, refreshed later"),
    "246796189": (1992, 2002, "cream house under one wide gable with three balconies"),
    "246796188": (2002, 2012, "house with a steep gable over a boarded loggia and a brick garage"),
    "246796191": (1965, 1990, "low cream house under pale blue sheet"),
    "440237567": (1980, 2000, "blind workshop of white silicate blocks"),
    "440237265": (1930, 1970, "patched barn of concrete blocks and red brick with a loft of old boards"),
    "440237259": (1960, 1995, "low yard shed closed with grey boards"),
    "247410249": (1975, 1995, "timber summer house with a steep gable"),
    "247410235": (1950, 1970, "grey house with a timber veranda"),
    "1085184754": (2006, 2012, "yellow house under a green roof, new on the photograph of 2012"),
    "247407870": (1935, 1960, "white house of one storey with a gabled bay, renewed"),
    "245274346": (1935, 1960, "low rendered house with quoins under a silver roof"),
    "245272616": (1935, 1960, "timber house with a gabled bay, boarded anew in dark red"),
    "247406730": (1935, 1960, "timber house with a glazed porch and its first boards"),
    "247406731": (1955, 1985, "low addition to the timber house"),
    "247407877": (1968, 1980, "half of a pair of three storeys, insulated later"),
    "247407883": (1968, 1980, "half of a pair of three storeys in its first render"),
    "247407875": (1968, 1982, "half of a pair of three storeys"),
    "247407868": (1968, 1982, "half of a pair of three storeys with a later gabled front"),
    "247407876": (1935, 1960, "timber house with a gabled bay, boarded and roofed anew"),
    "247407869": (1935, 1960, "timber bungalow under a hipped roof with a glazed porch"),
    "247407867": (1968, 1985, "white house of three storeys"),
    "247407873": (1965, 1985, "cube of three storeys faced in square white tiles"),
    "405416273": (2002, 2012, "white office building of two shifted slopes"),
    "247405542": (1930, 1955, "old rendered house with a central bay under diamond slates, standing empty"),
    "996654569": (1965, 1985, "low hospital pavilion, insulated in pale green"),
    "996654571": (1960, 1985, "hospital building of two storeys with the mortuary chapel, insulated in green and white bands"),
    "997017816": (1965, 1990, "low hospital workshops in dark green"),
    "245851907": (1998, 2010, "shop and workshop of two gabled bodies in olive render"),
    "1107489448": (2020, 2024, "house of raw concrete and dark sheet, unfinished in October 2023"),
    "237779642": (1998, 2008, "block of flats of three storeys and an attic with gabled bays, repainted in 2023"),
    "237779657": (1970, 1990, "long blind garage of plain render"),
    "440236477": (1935, 1965, "narrow olive house with a wall dormer, re-roofed"),
    "440237539": (2005, 2020, "garden pavilion of red-brown boards under a hipped roof"),
    "1106005718": (1970, 1995, "unrendered shed of old concrete blocks"),
    "440237239": (1950, 1980, "low house under a roof of one slope, insulated later"),
    "1076845150": (2000, 2020, "green garage of corrugated sheet"),
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def holes(*at, frame=WHITE):
    """Openings of a side wall: (metres from its left end seen from outside, width, sill, height[, frame])."""
    return dict(openings=[dict(at_m=a[0], width_m=a[1], sill_m=a[2], height_m=a[3], frame=a[4] if len(a) > 4 else frame) for a in at])


def gable(rect, ridge, eave, color, wall, way="perpendicular", verge=.3, pattern=None, kind="gable", **more):
    out = dict(kind=kind, ridge=way, ridge_m=ridge, eave_m=eave, rect_m=rect, color=color, gable=wall, verge_m=verge, **more)
    return dict(out, pattern=pattern) if pattern else out


def lights(t, w, y0, y1, frame, n, bar, d=0.0, glass="#4d5a62"):
    """A window of n lights with a level bar at height `bar`, as on old casements."""
    return pane(t, w, y0, y1, frame, n, d=d, glass=glass) + [slab(t - w / 2, t + w / 2, d - .085, d, bar - .03, bar + .03, frame)]


def pickets(t0, t1, d, color, high, step=.16, low=.1):
    """A fence of narrow uprights on two rails."""
    n = round((t1 - t0) / step)
    return [slab(t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * k / n + step * .62, d - .04, d, low, high, color) for k in range(n)] + [slab(t0, t1, d + .02, d + .06, y, y + .07, color) for y in (low + .25, high - .3)]


def entries(h):
    out = []

    def street(where, date):
        return writers(out, DATES, view(where, date), "Street front read off Street View")[0]

    # Frames: t from the left as seen from the street, the front of the outline at d = 0.
    # --- Nadbrzeżna, the row across the road from the river, August 2024.
    nb = street("ulica Nadbrzeżna", "2024-08")
    cream, wine, tile, plank, iron = "#e4dcc8", "#8a3a3a", "#6e5650", "#5d3a34", "#33302f"
    b = [slab(2.3, 6.9, 7.2, 19.0, 3.4, 6.0, cream), slab(4.9, 8.88, 11.4, 18.5, 3.6, 5.6, cream), wedge(5.5, 8.9, 0, 12.0, 0, 4.0, 6.15, cream, "t"), sheet(5.5, 8.88, 0, 12.0, 4.02, 6.17, wine, "t", over=.02)]
    b += [slab(5.0, 8.9, -.5, .0, 2.55, 2.7, "#8f8a80")] + rail(5.05, 8.88, -.45, 2.7, .9, iron, .13) + pane(7.4, 1.0, 2.75, 4.5, WHITE, 2) + pane(6.7, 1.2, .5, 1.8, WHITE, 2)
    b += [slab(2.2, 5.5, 5.9, 7.2, 3.25, 3.4, "#a8a296")] + rail(2.25, 5.45, 5.95, 3.4, .95, iron, .13, ends=1.2) + pane(4.0, 1.3, 3.5, 5.2, WHITE, 2, d=7.2)
    b += [slab(-3.0, 5.4, 4.6, 7.2, -.4, 1.75, plank, pattern="timber_upright"), slab(-3.1, 5.45, 4.5, 7.25, 1.75, 1.9, "#c9c2b2")] + rail(-3.0, 4.2, 4.6, 1.9, .95, iron, .13, ends=2.4)
    b += [slab(4.3, 5.4, 4.6 - .35 * (k + 1), 4.6 - .35 * k, -.4, 1.75 - .35 * (k + 1), "#b5aa9a") for k in range(4)]
    nb("246796193", "Lewa połowa kremowego bliźniaka z czerwonymi szczytami, ul. Nadbrzeżna 13",
       "the left half of a twin house at the end of long gardens: cream render, a low wing to the street under half of a wide gable "
       "shared with no. 15, behind it a cross gable of its own with a balcony, wine-red verges on a roof of brown tiles, a terrace "
       "with an iron rail over a basement of brown boards and steps beside it. Seen: the front from Nadbrzeżna over the gates of "
       "nos. 13 and 15, August 2024, its foot behind shrubs; the sides and the back are guesses.",
       colors(cream, tile, WHITE, "#8a6a60", chimney="#9a5a48"), eave_m=3.6, plinth_m=.4, anchors=dict(front=[22.9754365, 53.8520897]),
       annexes=[dict(rect_m=[-.4, 5.45, -.4, 7.2], height_m=.05, color="#a8a296", top="#a8a296"), dict(rect_m=[-.4, 2.28, 7.2, 10.9], height_m=1.8, color=cream, top="#a8a296")],
       roof=dict(overhang_m=.35, parts=[gable([2.3, 6.9, 7.2, 19.0], 7.9, 6.0, tile, cream, verge=[.7, .4]), gable([2.5, 8.9, 10.2, 17.2], 8.3, 5.6, tile, cream, "parallel", verge=[0, 0])], dormers=[]),
       facades=dict(back=holes((2.6, 1.4, 1.2, 1.4), (5.0, 1.4, 1.2, 1.4), (4.6, 1.4, 4.0, 1.4))), blank=["left", "right"], blocks=b + [p for s, y in ((2.5, 1.2), (6.0, 1.2), (2.5, 3.9), (6.0, 3.9)) for p in window_on(((2.4, 19.0), (2.3, 10.6)), s, 1.2, y, y + 1.35, WHITE, out=.13)],
       **bare(chimneys=[dict(t_m=5.9, d_m=13.0, top_m=9.5)]))
    b = [slab(9.4, 14.5, 7.9, 20.0, 3.6, 6.0, cream), slab(7.8, 9.5, 12.0, 20.0, 3.6, 5.6, cream), wedge(7.8, 11.4, 1.72, 12.0, 0, 6.15, 3.95, cream, "t"), sheet(7.82, 11.4, 1.72, 12.0, 6.17, 3.97, wine, "t", over=.02)]
    b += [slab(7.8, 11.4, 1.22, 1.72, 2.55, 2.7, "#8f8a80")] + rail(7.85, 11.35, 1.27, 2.7, .9, iron, .13) + pane(8.9, 1.2, 2.75, 4.6, WHITE, 2, d=1.72) + [slab(8.25, 9.55, 1.61, 1.72, 4.62, 4.85, plank)] + pane(9.3, 1.2, .5, 1.8, WHITE, 2, d=1.72)
    b += pane(12.4, 1.3, 3.5, 5.2, WHITE, 2, d=7.9) + [slab(10.0, 14.5, 6.7, 7.9, 3.25, 3.4, "#a8a296")] + rail(10.05, 14.45, 6.75, 3.4, .95, iron, .13)
    b += [slab(11.5, 15.4, 3.0, 7.9, -.4, 1.75, plank, pattern="timber_upright"), slab(11.4, 15.5, 2.9, 7.9, 1.75, 1.9, "#c9c2b2"), slab(11.8, 15.2, 3.4, 6.7, 1.9, 2.35, plank), slab(11.86, 15.14, 3.46, 6.7, 2.35, 3.85, "#93a4a8")]
    b += [slab(t - .05, t + .05, 3.38, 3.48, 1.9, 3.9, plank) for t in (11.85, 12.5, 13.15, 13.85, 14.5, 15.15)] + [slab(15.12, 15.22, d - .05, d + .05, 1.9, 3.9, plank) for d in (4.5, 5.6, 6.6)] + [sheet(11.8, 15.2, 3.4, 6.7, 3.9, 4.35, "#cdd2d0", over=.12, thick=.08)]
    nb("246796192", "Prawa połowa kremowego bliźniaka z oranżerią, ul. Nadbrzeżna 15",
       "the right half of the twin house: the other half of the wide wine-edged gable over the wing to the street, a cross gable "
       "behind it with a white window and a balcony, and on the right a winter garden of brown posts and glass standing on a "
       "terrace over a boarded basement. Seen: the front from Nadbrzeżna, August 2024, its foot behind shrubs; the sides and the "
       "back are guesses.",
       colors(cream, tile, WHITE, "#8a6a60", chimney="#9a5a48"), eave_m=3.6, plinth_m=.4, anchors=dict(front=[22.9754145, 53.8521254]),
       annexes=[dict(rect_m=[-.4, 14.9, -.4, 1.7], height_m=.05, color="#a8a296", top="#a8a296"), dict(rect_m=[-.4, 7.75, 1.4, 8.6], height_m=.05, color="#a8a296", top="#a8a296"), dict(rect_m=[11.4, 14.9, 1.4, 7.9], height_m=.05, color="#a8a296", top="#a8a296")],
       roof=dict(overhang_m=.35, parts=[gable([9.4, 14.5, 7.9, 20.0], 7.8, 6.0, tile, cream, verge=[.7, .4]), gable([7.8, 12.0, 11.9, 18.9], 8.35, 5.6, tile, cream, "parallel", verge=[0, 0])], dormers=[]),
       facades=dict(right=holes((3.0, 1.2, 1.2, 1.4), (7.5, 1.2, 1.2, 1.4), (12.5, 1.0, 1.2, 1.2), (10.5, 1.2, 3.9, 1.3), (15.5, 1.2, 3.9, 1.3)), back=holes((2.0, 1.4, 1.2, 1.4), (5.0, 1.2, 3.9, 1.3))), blank=["left"], blocks=b,
       **bare(chimneys=[dict(t_m=10.7, d_m=14.8, top_m=9.6)]))

    peel, stone, burg, tile17, sill = "#cd9350", "#92959a", "#7a3338", "#665650", "#7d3f3a"
    b = [slab(0, 5.3, 1.7, 9.5, 5.2, 7.5, peel), slab(5.25, 13.15, 1.75, 10.6, 5.2, 7.9, peel), slab(5.2, 13.2, 0, 1.8, 4.7, 7.9, peel), slab(9.2, 13.2, -.02, .3, 0, 4.72, peel)]
    b += [slab(0, 5.2, 1.53, 1.9, 0, 1.35, stone), slab(5.2, 9.2, 1.72, 1.78, 0, 2.3, stone), slab(9.18, 13.22, -.06, -.02, 0, 2.3, stone), face(((5.2, 0), (13.2, 0)), [(0, 7.9), (8, 7.9), (4, 10.3)], peel, out=.02)]
    b += [slab(5.2, 13.2, -.07, 0, 7.82, 7.95, "#a8743c")] + [on(((5.2, 0), (13.2, 0)), 3.75, 4.25, 8.9, 9.4, "#dcd8cc", out=.05) | dict(outline_m=[[3.86, 8.9], [4.14, 8.9], [4.25, 9.05], [4.25, 9.25], [4.14, 9.4], [3.86, 9.4], [3.75, 9.25], [3.75, 9.05]])]
    b += [slab(5.55, 9.0, -.04, 0, 4.95, 7.0, "#a8733a"), slab(5.55, 9.0, -.06, -.04, 6.75, 7.0, "#c3b9a6"), slab(5.1, 9.2, -.16, 0, 4.72, 4.9, sill)] + pane(6.75, 1.5, 5.05, 6.65, WHITE, 2, d=-.04) + pane(8.75, .35, 5.3, 6.5, sill, 1, d=-.04)
    b += [slab(.03, 1.75, 1.62, 1.7, 4.7, 6.7, "#a8733a"), slab(-.06, 1.85, 1.5, 1.7, 4.55, 4.7, sill), slab(.0, .2, 1.58, 1.7, 4.7, 6.9, peel)] + pane(1.25, .8, 4.95, 6.2, WHITE, 1, d=1.62) + rail(.2, 1.7, 1.52, 4.7, .5, sill, .2)
    b += pane(2.75, 2.0, 2.1, 3.9, WHITE, 3, d=1.64) + pane(2.65, 1.7, .25, .95, WHITE, 2, d=1.53) + pane(11.1, 1.6, 5.4, 6.8, WHITE, 2) + pane(11.1, 1.6, 2.95, 4.3, WHITE, 2, d=-.02)
    b += [slab(6.65, 7.75, 1.66, 1.75, 2.3, 4.55, "#3f2420"), slab(6.72, 7.68, 1.62, 1.66, 2.35, 4.45, "#5a2c28"), slab(7.02, 7.38, 1.58, 1.62, 2.9, 4.1, "#8fa39a")] + gate(11.25, 2.0, 2.05, "#e6e6e2", d=-.06, pattern="timber")
    b += [slab(6.0, 9.15, -.6, 1.75, -.4, 2.3, "#a9a9a6")] + [slab(6.2, 9.0, -.6 - .32 * (k + 1), -.6 - .32 * k, -.4, 2.3 - .2 * (k + 1), "#b9b8b2") for k in range(11)]
    b += [dict(shape="loft", axis="d", rect_m=[t - .025, t + .025, -4.1, -.6], from_m=.9, to_m=3.3, ends_m=[[t - .025, t + .025, .95, 1.02], [t - .025, t + .025, 3.2, 3.27]], color=iron, top=iron) for t in (6.12, 9.08)]
    b += [slab(t - .015, t + .015, -.75 - .32 * k, -.72 - .32 * k, 2.1 - .2 * k, 3.12 - .2 * k, iron) for t in (6.12, 9.08) for k in range(11)]
    b += [slab(13.2, 16.3, 3.0, 9.9, 0, 5.4, peel), slab(16.2, 20.3, 2.5, 10.6, 0, 5.2, peel)] + door(14.75, .8, 2.05, "#3f2a26", d=2.97) + pane(15.4, .85, 3.7, 4.8, WHITE, 2, d=3.0)
    b += [slab(13.8, 16.0, 1.3, 3.0, 2.3, 3.15, peel, shape="gable", top=burg), slab(13.85, 14.0, 1.35, 1.5, 0, 2.3, peel)]
    b += pane(17.9, 1.6, 2.7, 4.5, WHITE, 3, d=2.5) + [slab(16.2, 20.2, 1.4, 2.5, 2.45, 2.62, "#a8a296")] + rail(16.25, 20.15, 1.45, 2.62, .95, iron, .12, ends=1.0) + pane(18.5, 1.3, .1, 2.05, WHITE, 2, d=2.5) + [slab(16.25, 17.1, 2.42, 2.5, 2.65, 4.3, "#7a4a38", pattern="timber")]
    nb("246796190", "Pomarańczowy dom z dwiema loggiami i czerwonym daszkiem, ul. Nadbrzeżna 17",
       "a big house in orange render on a grey foot, in three parts: a wing with an open corner loggia, a broad gable with an arched "
       "loggia over the entrance, a flight of eleven grey steps with iron rails and a white garage door beneath, and set back on "
       "the right a smaller gabled part with its own door under a little red gable and a balcony. Brown tiles, wine-red on the "
       "right part. Seen: the whole front and the right part from Nadbrzeżna, August 2024; the round sign on the wall is left out; "
       "the left side and the back are guesses.",
       colors(peel, tile17, WHITE, stone, "#3f2420", chimney="#8a5a4a"), eave_m=5.2, plinth_m=.1, anchors=dict(front=[22.9752643, 53.8523644]),
       roof=dict(overhang_m=.45, parts=[gable([0, 7.0, 1.7, 9.5], 9.9, 7.5, tile17, peel, "parallel"), gable([5.2, 13.2, 0, 10.7], 10.4, 7.9, tile17, peel, verge=[.5, .3]),
                                        gable([12.6, 17.8, 3.0, 9.9], 7.4, 5.4, burg, peel, "parallel", verge=[0, 0]), gable([16.2, 20.3, 2.5, 10.7], 7.3, 5.2, burg, peel, verge=[.6, .3])], dormers=[]),
       facades=dict(left=holes((2.5, 1.2, 2.1, 1.5), (2.5, 1.2, 5.0, 1.4)), back=holes((3.0, 1.4, 1.2, 1.4), (9.0, 1.4, 1.2, 1.4), (12.0, 1.4, 5.0, 1.4), (17.5, 1.4, 1.2, 1.4))), blank=["right"], blocks=b,
       **bare(chimneys=[dict(t_m=12.2, d_m=8.0, top_m=11.2, size_m=[.6, .6]), dict(t_m=14.0, d_m=7.6, top_m=9.0, size_m=[.6, .6])]))

    butter, bark, mauve, brass, W19 = "#dcd2ac", "#6a4a40", "#8a7872", "#74412f", "#e9e7e2"
    P19 = ((0, -.02), (11.5, -.02))
    b = [slab(1.4, 6.52, -.04, 0, 0, 1.7, mauve), slab(1.42, 6.52, 0, .1, 6.2, 6.42, butter), face(P19, [(1.42, 6.5), (6.52, 6.5), (6.52, 9.4)], butter, out=.0, near=-1.4)]
    b += [slab(1.2, 6.55, -1.1, 0, y - .2, y, W19) for y in (2.05, 4.85)] + [p for y in (2.05, 4.85) for p in rail(1.25, 6.5, -1.05, y, .95, iron, .13, ends=1.0)]
    b += [p for y0, y1 in ((2.1, 4.0), (4.9, 6.7)) for p in [slab(2.55, 5.45, -.03, 0, y0, y1 + .15, W19)] + pane(3.45, 1.45, y0 + .75, y1, brass, 1, d=-.03) + pane(4.75, 1.05, y0, y1, brass, 1, d=-.03)]
    b += [slab(6.55, 11.45, .3, 1.3, 3.55, 3.75, W19)] + rail(6.6, 11.4, .35, 3.75, .95, iron, .13, ends=.9)
    b += [p for y0, y1 in ((3.8, 5.6),) for p in [slab(6.75, 9.45, 1.27, 1.3, y0, y1 + .15, W19)] + pane(7.3, .9, y0, y1, brass, 1, d=1.27) + pane(8.55, 1.4, y0 + .6, y1, brass, 2, d=1.27)]
    b += [slab(6.8, 9.6, 1.27, 1.3, 1.15, 3.0, W19)] + pane(8.2, 2.4, 1.3, 2.85, brass, 3, d=1.27) + [slab(6.8, 9.6, 1.27, 1.3, 6.55, 7.6, W19)] + pane(8.2, 2.4, 6.7, 7.45, brass, 2, d=1.27)
    b += [slab(6.5, 11.5, 1.26, 1.3, 0, .35, "#6f6660"), slab(3.75, 4.75, -.09, -.04, .5, 1.5, "#c9c2b8"), slab(3.85, 4.65, -.11, -.04, .6, 1.4, GLASS)]
    b += [slab(t + .09 * k * k * .2, t + w - .09 * k * k * .2, -.7 + .01 * (k % 2), -.06, .19 * k, .19 * (k + 1), "#a07c52" if k % 2 else "#86663f") for t, w in ((1.65, 1.95), (4.85, 1.6)) for k in range(7)]
    b += [slab(1.38, 6.0, 8.2, 11.6, 6.4, 7.2, butter), slab(8.6, 11.4, 4.8, 7.2, 6.8, 8.9, butter), slab(8.4, 11.7, 4.6, 7.4, 8.9, 9.05, bark)] + [on(((11.4, 4.8), (11.4, 7.2)), .7, 1.7, 7.4, 8.5, W19, out=.03), on(((11.4, 4.8), (11.4, 7.2)), .8, 1.6, 7.5, 8.4, GLASS, out=.06)]
    b += [slab(11.6, 15.0, 2.0, 11.0, 2.55, 2.7, bark), slab(14.85, 14.98, 2.1, 10.9, .1, 2.2, "#7a4a38", pattern="timber")] + posts((11.75, 14.8), 2.0, 2.55, bark) + posts((14.8,), 10.8, 2.55, bark)
    nb("246796189", "Kremowy dom z trzema balkonami pod jednym szczytem, ul. Nadbrzeżna 19",
       "a tall cream house under one wide gable set off centre, its deep brown eaves on brackets: the left half stands forward with "
       "two balconies one over the other and firewood stacked below on a mauve foot, the right half drawn back with one balcony; "
       "black turned railings, brown windows in white surrounds; a boarded carport along the right side. Seen: the front and a "
       "slant of the right side from Nadbrzeżna, August 2024; the left side and the back are guesses.",
       colors(butter, bark, brass, mauve, chimney="#7a6a60"), eave_m=6.5, plinth_m=.2, anchors=dict(front=[22.9751261, 53.8525939]),
       roof=dict(overhang_m=1.05, parts=[gable([1.6, 11.6, 1.3, 11.8], 9.8, 6.6, bark, butter, verge=[1.95, .4]), gable([0, 7.0, 5.4, 11.4], 9.1, 7.3, bark, butter, "parallel", verge=[.4, 0])], dormers=[]) | dict(overhang_m=.9),
       facades=dict(left=holes((3.0, 1.3, 1.3, 1.4, brass), (3.0, 1.3, 4.1, 1.4, brass)), right=holes((3.0, 1.2, 1.2, 1.3, brass), (7.5, 1.2, 1.2, 1.3, brass), (3.0, 1.2, 4.0, 1.3, brass), (7.5, .9, 4.0, 2.0, brass)), back=holes((3.0, 1.4, 1.2, 1.4, brass), (8.0, 1.4, 1.2, 1.4, brass), (3.0, 1.4, 4.0, 1.4, brass), (8.0, 1.4, 4.0, 1.4, brass))),
       blocks=b, **bare(chimneys=[dict(t_m=4.2, d_m=6.6, top_m=10.4)]))

    corn, slate21, oxb, rosew = "#dccf9e", "#4c4e52", "#5a3530", "#7c4a3f"
    b = [slab(0, 9.4, 1.2, 1.24, 3.7, 4.2, corn), slab(-.1, 9.5, -.35, 1.2, 3.62, 3.8, slate21), slab(-.05, 9.45, -.05, 0, 2.95, 3.6, oxb, pattern="timber")]
    b += [slab(-.05, 9.45, -.36, -.3, y, y + .17, rosew) for y in (3.9, 4.22, 4.54, 4.9)] + [slab(t - .05, t + .05, -.3, -.24, 3.8, 5.05, oxb) for t in (0.05, 1.6, 3.15, 6.25, 7.8, 9.35)]
    b += [slab(2.7, 6.7, -.3, -.12, 6.62, 6.82, rosew), slab(.9, 1.1, -.1, 1.2, 4.55, 4.7, rosew)] + pane(4.7, 1.95, 3.85, 5.95, oxb, 2, d=1.2) + [face(((0, 1.2), (9.4, 1.2)), [(4.05, 6.95), (5.35, 6.95), (4.7, 7.65)], oxb, out=.04), face(((0, 1.2), (9.4, 1.2)), [(4.3, 7.05), (5.1, 7.05), (4.7, 7.48)], "#6f86a8", out=.07)]
    b += [slab(t - .05, t + .05, 1.1, 1.2, 5.6, 5.95, "#2f2c2b") for t in (2.8, 6.6)] + pane(2.1, .95, 1.75, 2.65, oxb, 1) + pane(7.45, .95, 1.75, 2.65, oxb, 1)
    b += [dict(rect_m=[t + o - .28, t + o + .28, -.38, -.03], from_m=1.3 + j, to_m=1.75 + j, shape="bush", color="#a85a96", top="#c07ab0") for t in (2.1, 7.45) for o, j in ((-.35, .05), (0, -.12), (.35, .05), (.05, .18))]
    b += [slab(3.75, 5.65, -.05, 0, .25, 2.65, oxb), slab(3.85, 4.68, -.08, 0, .28, 2.6, "#4a2a26"), slab(4.72, 5.55, -.08, 0, .28, 2.6, "#4a2a26"), slab(4.5, 4.55, -.13, -.08, 1.0, 1.7, "#c9ccc8"), slab(3.0, 6.5, -1.2, 0, 0, .24, "#b5b3ac"), slab(.8, 2.5, -.8, -.3, 0, .42, rosew), slab(7.1, 8.8, -.8, -.3, 0, .42, rosew)]
    b += [slab(9.4, 12.6, 3.95, 4.0, 0, 3.5, "#6a3c35", pattern="brick")] + gate(11.1, 2.3, 2.3, "#4a2a26", d=3.95, pattern="timber") + [slab(9.4, 12.6, 4, 10.2, 3.0, 3.6, "#6a3c35", pattern="brick")]
    b += [sheet(10.6, 11.4, 5.0, 6.0, 5.22, 6.12, "#93a7b2", thick=.05, over=0)] + pickets(-3.5, 9.8, -6.0, oxb, 1.15, .15)
    nb("246796188", "Dom z loggią z szerokich desek pod stromym szczytem, ul. Nadbrzeżna 21",
       "a steep gable of graphite tiles coming down to the ground floor, under it a loggia across the whole front with a balustrade "
       "of four wide reddish boards over a boarded band, a tie beam and a little triangular window above; below, cream walls, a "
       "dark double door between two small windows with boxes of violet flowers, on the right a garage of dark brick set back, "
       "and before it all a fence of dark brown pales. Seen: the front from Nadbrzeżna, August 2024; the sides and the back are "
       "guesses.",
       colors(corn, slate21, oxb, "#8a7a6a", chimney="#6a3c35"), eave_m=3.0, plinth_m=.2, anchors=dict(front=[22.9749990, 53.8527577]),
       roof=dict(overhang_m=.75, parts=[gable([0, 9.4, 1.2, 13.6], 8.5, 4.1, slate21, corn, verge=[1.7, .4]), gable([8.6, 12.6, 4.0, 10.2], 6.7, 3.6, slate21, "#6a3c35", "parallel", verge=[0, .3])], dormers=[]),
       facades=dict(left=holes((3.5, 1.4, 1.1, 1.3, oxb), (9.0, 1.4, 1.1, 1.3, oxb)), back=holes((3.0, 1.6, 1.0, 1.4, oxb), (8.0, 1.6, 1.0, 1.4, oxb), (7.9, 1.4, 4.3, 1.4, oxb))), blank=["right"], blocks=b, **bare(chimneys=[dict(t_m=5.4, d_m=8.8, top_m=9.4)]))

    apri, ice = "#dfc39a", "#a3b2ba"
    b = pane(1.9, 1.3, 1.3, 2.7, "#6a4434", 2) + pane(4.4, 1.3, 1.3, 2.7, "#6a4434", 2) + [dict(rect_m=[4.0 + .3 * k, 4.6 + .3 * k, -.4, -.03], from_m=.85, to_m=1.4, shape="bush", color="#a03a4a", top="#6d8a48") for k in range(3)]
    b += [slab(5.0, 8.3, 8.8, 13.4, 3.5, 5.2, apri), sheet(5.0, 8.3, 8.8, 13.4, 6.7, 5.3, ice, over=.2)] + [wedge(5.0, 8.3, 8.8, 13.4, 5.2, 6.65, 5.25, apri)]
    b += pickets(-1.5, 9.4, -5.2, "#8a4a34", 1.35, .17, .35) + [slab(-1.56, 9.46, -5.32, -4.95, -.2, .4, "#8f867c")]
    nb("246796191", "Niski kremowy dom pod jasnoniebieską blachą, ul. Nadbrzeżna 23",
       "a low cream house behind apple trees on the bend by the river, its roof of pale blue-grey sheet with the ridge along the "
       "road and a brick chimney, a taller part at the back right, a hanging basket of red flowers by the wall; reddish brown pales "
       "on a stone base along the pavement. Seen: the left end of the front and the roof from Nadbrzeżna, August 2024; the windows "
       "are behind the trees and guessed, as are the sides and the back.",
       colors(apri, ice, "#6a4434", "#a89a88", chimney="#9a5a48"), eave_m=3.5, plinth_m=.4, anchors=dict(front=[22.9748559, 53.8528553]),
       roof=dict(overhang_m=.35, parts=[gable([0, 8.4, 0, 13.5], 8.1, 3.6, ice, apri, "parallel")], dormers=[]),
       facades=dict(left=holes((4.0, 1.2, 1.2, 1.3, "#6a4434"), (9.5, 1.2, 1.2, 1.3, "#6a4434"), (6.8, 1.2, 4.6, 1.3, "#6a4434")), right=holes((6.8, 1.2, 4.6, 1.3, "#6a4434")), back=holes((2.4, 1.2, 1.1, 1.3, "#6a4434"), (6.0, 1.2, 1.1, 1.3, "#6a4434"))), blocks=b + window_on(((8.1, 1.9), (8.4, 13.6)), 3.0, 1.2, 1.2, 2.5, "#6a4434", out=.05), **bare(chimneys=[dict(t_m=5.0, d_m=6.6, top_m=9.0)]))

    # --- The corner of Nad Nettą, August 2024.
    nn = street("ulica Nad Nettą", "2024-08")
    silk, dull = "#c9cac8", "#8f9290"
    b = [slab(-.1, 14.1, -.42, -.36, 4.25, 4.42, "#54504c")] + foliage([[5.6, 9.8, .1, 4.4], [6.3, 10.2, 4.2, 6.3], [8.6, 11.0, 4.3, 5.2]], d=-.45, size=.75, colors=("#4f7238", "#5b7f40", "#466833", "#668a48")) + foliage([[0, 5.0, .0, 2.3]], d=-.6, size=.7)
    nn("440237567", "Długi warsztat z białych bloczków w winorośli, ul. Nad Nettą",
       "a blind wall of white silicate blocks, fourteen metres long, under a shallow roof of worn sheet; wild vine climbs up the "
       "middle of it and stands over the eave, more of it fills the left end. Seen: this wall from Nad Nettą, August 2024; the "
       "other sides are guesses.",
       colors(silk, dull, "#6a5a4a", "#a5a49e"), walls="brick", eave_m=4.4, plinth_m=.25, anchors=dict(front=[22.9743175, 53.8528007]),
       roof=dict(overhang_m=.35, parts=[gable([0, 14.0, 0, 8.0], 5.6, 4.4, dull, silk, "parallel")], dormers=[]), blank=["left", "right"], facades=dict(back=holes((4.0, 1.6, 1.0, 1.0, "#6a5a4a"), (10.0, 1.6, 1.0, 1.0, "#6a5a4a"))), blocks=b, **bare())
    ash, ivy = "#7c756c", ("#4f7238", "#5b7f40", "#466833", "#668a48")
    b = [slab(0, 20.4, -.06, 0, 0, 2.05, ash, pattern="timber_upright")] + [slab(1.5 * k + .4, 1.5 * k + .46, -.09, -.06, 0, 2.05, "#5f5952") for k in range(14)]
    b += foliage([[9.6, 13.4, .0, 2.3], [16.6, 20.3, .1, 2.2], [2.0, 3.2, .4, 2.2]], d=-.08, size=.55, colors=ivy) + foliage([[0, 20.0, 1.95, 2.4]], d=.1, size=.4, colors=ivy)
    nn("440237259", "Niska szopa za szarym parkanem, ul. Nad Nettą",
       "a low shed along the lane between the workshop and the barn: all that shows is a wall of grey weathered upright boards with "
       "vine hanging over it. Seen: the boards from Nad Nettą, August 2024; the roof and the rest are guesses after the GUGiK heights.",
       colors(ash, "#868281", "#5f5952"), walls="timber_upright", eave_m=2.1, plinth_m=.02, anchors=dict(front=[22.9744463, 53.8528908]),
       roof=dict(overhang_m=0, parts=[flat([0, 20.4, 0, 4.8], "#868281", 2.25)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    blk, redb, loft, rust = "#a9a098", "#9c5a48", "#5d534b", "#8a5c4a"
    G = ((0, 0), (6.8, 0))
    b = [face(G, [(0, 4.2), (.25, 3.9), (1.2, 4.05), (2.3, 4.6), (6.8, 4.25), (3.45, 5.75)], redb, out=.05, pattern="brick"), slab(-.02, .5, -.04, 0, 2.4, 2.75, redb, pattern="brick")]
    b += [sheet(-.0, 3.45, 0, 13.6, 4.3, 5.85, rust, "t", over=.28, thick=.08)]
    b += [sheet(-.25, 3.4, .3 + 1.9 * k, 1.1 + 1.9 * k, 4.2, 5.86, c, "t", over=0, thick=.13) for k, c in enumerate(("#a09890", "#9a6450", "#aaa39a", "#7f5a4c", "#9c948c", "#96604c", "#a59d94"))]
    Lw = ((0, 13.7), (0, 0))                                                 # the long wall to the river road, seen from outside
    b += [on(Lw, .05, 13.65, 2.5, 4.2, loft, out=.06, pattern="timber_upright")] + [on(Lw, s, s + w, 2.8, 4.0, "#26211e", out=.08) for s, w in ((3.1, .45), (8.6, .3), (12.7, .5))] + [on(Lw, 9.2, 10.3, 2.1, 2.45, redb, out=.03, pattern="brick")]
    b += foliage([[1.8, 7.0, .0, 4.6], [2.6, 5.6, 4.4, 5.3], [6.6, 9.0, .0, 2.8]], d=-.5, size=.85, colors=ivy)
    b += [dict(rect_m=[-1.3 + .4 * (k % 3), .1, 13.6 - 1.05 * (k + 1), 13.9 - 1.05 * k], from_m=0, to_m=1.6 + .5 * ((k * 5) % 3), shape="bush", color=ivy[k % 4], top=ivy[(k + 1) % 4]) for k in range(8)]
    nn("440237265", "Łatana stodoła z desek, bloczków i cegły w dzikim winie, róg ul. Nad Nettą i Nadbrzeżnej",
       "an old barn on the corner by the river, made of whatever was at hand: a gable of grey concrete blocks finished along the "
       "slope with broken red brick and buried in wild vine, a long side of blocks below and dark old boards with gaps above, a "
       "roof of sheets in rust and pale grey laid side by side; a lower wing at the back. Seen: the gable and the long side from "
       "Nad Nettą and Nadbrzeżna, August 2024; the yard side and the wing are guesses.",
       colors(blk, rust, "#5d534b", "#8f867c"), walls="brick", eave_m=4.2, plinth_m=.1, anchors=dict(front=[22.9745847, 53.8529322]),
       annexes=[dict(rect_m=[7.0, 14.3, 9.2, 14.0], height_m=3.1, color=blk, top=rust)],
       roof=dict(overhang_m=.25, parts=[gable([0, 6.9, 0, 13.6], 5.75, 4.2, rust, blk, verge=[.02, .1], pattern="brick")], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Aleja Ofiar Obławy Augustowskiej, September 2024.
    al = street("aleja Ofiar Obławy Augustowskiej", "2024-09")
    honey, hbrown, sang = "#a3733f", "#6f3f36", "#7f3a2e"
    b = [slab(0, 7.5, 2.0, 6.0, 2.9, 5.35, honey, pattern="timber")] + pane(3.85, 1.0, 3.95, 5.2, "#4d463e", 1) + pane(1.8, .8, 1.1, 2.1, "#4d463e", 1) + pane(5.6, .9, 1.1, 2.1, WHITE, 1)
    b += [window for s in (1.1, 2.9) for window in window_on(((7.5, 2.0), (7.5, 6.0)), s, 1.0, 4.0, 5.1, "#4d463e", out=.04)]
    D8, S8 = -5.2, 1.0
    b += [slab(t - .23, t + .23, D8 - .23, D8 + .23, -.3, 1.65, "#b0644e", pattern="brick") for t in (-4.6, -.6, 3.4, 7.4, 11.4)] + [slab(t - .3, t + .3, D8 - .3, D8 + .3, 1.65, 1.78, "#c4805f") for t in (-4.6, -.6, 3.4, 7.4, 11.4)]
    b += [slab(t0 + .28 + .13 * k, t0 + .28 + .13 * k + .1, D8 - .03, D8 + .03, .12, 1.45 + .28 * (1 - ((k - 13) / 13) ** 2), sang) for t0 in (-4.6, -.6, 3.4, 7.4) for k in range(27)]
    al("247410249", "Letni dom z miodowych desek za wiśniowym parkanem, al. Ofiar Obławy Augustowskiej 8b",
       "a timber house in the pines by the lake with a steep gable of level honey-coloured boards, dark red-brown verges, a high "
       "window in it and a boarded dormer standing out of the roof on the right; before it a fence of cherry-red pales cut in "
       "shallow arches between piers of red brick. Seen: the gable from the avenue, September 2024, its lower part behind peach "
       "trees; the lower windows, the left side and the back are guesses.",
       colors(honey, "#5a4a42", "#4d463e", "#8a8378"), walls="timber", eave_m=3.0, plinth_m=.4, anchors=dict(front=[22.9851353, 53.8508330]),
       roof=dict(overhang_m=.4, parts=[gable([0, 7.5, 0, 7.7], 6.85, 3.1, hbrown, honey, verge=.3, pattern="timber"), gable([0, 7.5, 2.0, 6.0], 6.95, 5.35, hbrown, honey, verge=.1, pattern="timber")], dormers=[]),
       facades=dict(back=holes((2.4, 1.1, 1.1, 1.2), (5.2, 1.1, 1.1, 1.2)), left=holes((2.0, 1.0, 1.1, 1.2), (5.6, 1.0, 1.1, 1.2))), blocks=b, **bare())
    putty, umb = "#a59a8a", "#5a3a30"
    b = [slab(0, 7.0, 2.35, 8.8, 2.05, 5.1, putty), sheet(0, 7.0, 2.35, 8.8, 5.12, 5.5, "#6f4a44", over=.3)] + [slab(0, 3.6, -.08, 0, 0, 1.0, umb, pattern="timber"), slab(2.75, 3.62, -.1, 0, 0, 2.15, "#4f332a", pattern="timber")]
    b += pane(1.45, 2.4, 1.08, 2.0, WHITE, 4, d=-.05, glass="#8a6a4a") + [sheet(0, 3.6, 0, 2.35, 2.2, 2.75, "#96694e", over=.25, thick=.1), slab(-.05, 3.7, 2.28, 2.35, 2.75, 3.2, "#8a2f35")]
    b += pane(5.0, 1.55, .9, 2.75, WHITE, 3, d=2.35) + lights(4.7, 1.35, 3.65, 4.5, WHITE, 3, 4.1, d=2.35) + [slab(6.25, 6.32, 2.25, 2.35, 3.0, 5.0, "#5a4a44")]
    al("247410235", "Szary dom z przeszkloną werandą, al. Ofiar Obławy Augustowskiej 10",
       "a plain house of two low storeys in grey-beige render under a nearly flat red-brown roof, its windows in broad white casings, "
       "a tall three-part one below and a low one above; at the left corner a veranda of dark brown boards with a white window of "
       "four lights under a little tiled roof and a band of red. Seen: the left half of the front from the avenue, September 2024, "
       "over a hedge; the right half is behind an oak, the other sides are guesses.",
       colors(putty, "#6f4a44", WHITE, "#8a8074", chimney="#8a5044"), eave_m=2.1, plinth_m=.1, anchors=dict(front=[22.9850381, 53.8510152]),
       annexes=[dict(rect_m=[3.62, 7.4, -.4, 2.35], height_m=.04, color="#8f9270", top="#8f9270")],
       roof=dict(overhang_m=0, parts=[flat([0, 3.6, 0, 2.3], umb, 2.12)], dormers=[]), blank=["left", "right", "back"],
       blocks=b + [p for line, at in ((((7.0, 2.35), (7.0, 8.8)), (1.8, 4.6)), (((7.0, 8.8), (0, 8.8)), (1.8, 5.0)), (((0, 8.8), (0, 2.35)), (1.8, 4.6))) for s in at for y in (1.0, 3.5) for p in window_on(line, s, 1.2, y, y + 1.2, WHITE, out=.04)],
       **bare(chimneys=[dict(t_m=3.2, d_m=5.0, top_m=6.6, size_m=[.6, .6])]))

    # --- Śluzowa 11, July 2012.
    sl = street("ulica Śluzowa", "2012-07")
    maize, moss, soff, pine = "#dcbd62", "#46604c", "#3f3830", "#7a4a2c"
    b = [slab(3.2, 11.1, -.04, 0, 0, .65, "#7f8288"), slab(4.9, 10.6, -1.2, 0, 3.5, 3.68, maize)] + rail(4.95, 10.55, -1.15, 3.68, .95, "#4a4038", .75, ends=1.1) + [slab(4.95, 10.55, -1.17, -1.13, y, y + .04, "#4a4038") for y in (3.98, 4.25)]
    b += pane(5.75, .75, 1.2, 2.75, pine, 1) + pane(8.55, 1.15, 1.2, 2.75, pine, 2) + pane(5.75, .8, 3.72, 5.65, pine, 1) + pane(8.45, 1.4, 4.3, 5.65, pine, 2)
    b += [slab(4.9, 9.4, -1.1, -.95, 6.55, 6.72, soff), slab(5.9, 8.4, -1.1, -.95, 7.3, 7.45, soff)] 
    b += [sheet(.2, 3.2, .1, 3.4, 2.75, 3.35, moss, over=.25, thick=.1)] + posts((.35,), .3, 2.75, soff) + [slab(.3, 3.2, .4, 3.4, 0, .75, "#b59a74")] + [slab(.0 - .3 * k, .3 - .3 * k, .6, 3.0, 0, .75 - .18 * (k + 1), "#b59a74") for k in range(4)] + [slab(1.2, 2.1, 3.34, 3.4, .75, 2.75, pine)]
    sl("1085184754", "Żółty dom pod zielonym dachem z głębokim okapem, ul. Śluzowa 11",
       "a yellow house on the fork by the lock, its gable under very deep dark eaves tied by two beams, a balcony with a thin rail "
       "across the front, brown windows, a grey foot; a lower part on the left with steps and a porch under the same green sheet. "
       "Seen: the front and the right side from Śluzowa, July 2012, when it was new; the back and the left part are guesses.",
       colors(maize, moss, pine, "#7f8288", chimney="#a85a40"), eave_m=5.0, plinth_m=.5, anchors=dict(front=[22.9949295, 53.8412923]),
       annexes=[dict(rect_m=[-.4, 3.2, -.4, 3.4], height_m=.05, color="#a8a296", top="#a8a296")],
       roof=dict(overhang_m=.75, parts=[gable([3.2, 11.1, 0, 9.8], 8.5, 5.1, moss, maize, verge=[1.35, .5]), gable([0, 7.0, 3.4, 9.8], 7.4, 5.1, moss, maize, "parallel", verge=[.4, 0])], dormers=[]),
       facades=dict(right=holes((2.0, 1.0, 1.2, 1.5, pine), (5.0, 1.0, 1.2, 1.5, pine), (7.6, 1.0, 1.2, 1.5, pine)), left=holes((2.0, 1.2, 1.2, 1.4, pine), (4.8, 1.0, 1.2, 1.4, pine)), back=holes((2.4, 1.6, 1.0, 1.7, pine), (6.0, 1.2, 1.2, 1.5, pine), (4.0, 1.4, 4.0, 1.5, pine))), blocks=b, **bare(chimneys=[dict(t_m=7.0, d_m=6.6, top_m=9.2, size_m=[.6, .6])]))

    # --- Letniskowa, August 2024: timber houses of one pattern on the southern side, each with a bay carrying a balcony and a
    # gabled room over it, rendered houses and pairs of the seventies between them.
    le = street("ulica Letniskowa", "2024-08")
    chalk, cocoa, red1 = "#e6e2d8", "#74473f", "#9c4a40"
    b = [slab(3.2, 7.8, 2.12, 2.2, 3.5, 5.0, chalk), face(((0, 2.12), (11, 2.12)), [(3.2, 5.0), (7.8, 5.0), (5.5, 7.2)], chalk, out=.02), slab(3.2, 7.8, 2.15, 6.4, 3.5, 5.0, chalk)]
    b += [slab(3.6, 7.5, -.05, 2.12, 3.35, 3.5, "#c9c2b4")] + rail(3.65, 7.45, .0, 3.5, .95, red1, .14, ends=2.05) + pane(6.35, 1.0, 3.55, 5.3, WHITE, 2, d=2.12) + pane(5.6, .5, 5.75, 6.25, "#5a3a30", 1, d=2.1)
    b += pane(5.3, .75, 1.5, 2.8, WHITE, 1) + pane(6.45, .85, 1.5, 2.8, WHITE, 1) + pane(9.2, 1.5, 1.35, 2.85, WHITE, 2, d=2.15) + pane(1.9, 1.5, 1.35, 2.85, WHITE, 2, d=2.15) + [slab(4.25, 4.75, -.09, 0, .1, 3.35, "#d6d0c4")]
    b += [sheet(t0, t0 + 1.0, 2.9, 5.9, 4.42, 6.95, "#262c36", thick=.06, over=0) for t0 in (.15, 1.2, 2.2, 7.95, 9.0, 10.0)] + [dict(rect_m=[3.0, 4.6, -1.6, -.2], from_m=0, to_m=3.6, shape="cone", color="#4b6b45", top="#4b6b45")]
    le("247407870", "Biały dom z balkonem na wykuszu, ul. Letniskowa 1",
       "a white house of one storey behind limes: in the middle a bay with a balcony and a red iron rail on top of it, over that a "
       "room under its own gable with a tiny window, on both sides slopes of cocoa-brown sheet covered with solar panels. Seen: the "
       "front from Letniskowa between the trees, August 2024; the left wall is behind a lime and repeated after the right one; the "
       "sides and the back are guesses.",
       colors(chalk, cocoa, WHITE, "#a8a294", chimney="#9a5a48"), eave_m=3.4, plinth_m=.5, anchors=dict(front=[22.9921314, 53.8498092]),
       annexes=[dict(rect_m=[-.4, 11.4, 11.2, 14.0], height_m=2.9, color=chalk, top=cocoa)],
       roof=dict(overhang_m=.4, parts=[gable([0, 11.0, 2.15, 11.2], 7.5, 3.5, cocoa, chalk, "parallel", verge=.35), gable([3.2, 7.8, 2.15, 6.8], 7.4, 5.0, cocoa, chalk, verge=[.4, 0])], dormers=[]),
       facades=dict(left=holes((5.0, 1.2, 1.3, 1.4), (9.0, 1.2, 1.3, 1.4), (5.8, .9, 4.5, 1.1), (8.1, .9, 4.5, 1.1)), right=holes((5.0, 1.2, 1.3, 1.4), (9.0, 1.2, 1.3, 1.4), (5.6, .9, 4.5, 1.1), (7.9, .9, 4.5, 1.1)), back=holes((3.0, 1.2, 1.2, 1.3), (8.0, 1.2, 1.2, 1.3))), blocks=b, **bare(chimneys=[dict(t_m=7.2, d_m=7.4, top_m=8.3)]))

    mush, silver = "#b3a190", "#8e9ba6"
    b = [slab(-.05, 11.75, -.04, 0, 3.2, 3.45, "#ded8cc"), slab(0, 11.7, -.05, 0, 0, .35, "#8f867c")]
    b += [slab(t0, t1, -.07, 0, .4 + .35 * k, .7 + .35 * k, "#dcd8ce") for t0, t1 in ((-.04, .38), (11.32, 11.74)) for k in range(8)] + [on(((11.7, 0), (11.7, 8.2)), 0, .4, .4 + .35 * k, .7 + .35 * k, "#dcd8ce", out=.06) for k in range(8)] + [on(((0, 8.2), (0, 0)), 7.8, 8.2, .4 + .35 * k, .7 + .35 * k, "#dcd8ce", out=.06) for k in range(8)]
    for t, w in ((2.6, 1.6), (6.45, 1.5), (9.65, 1.35)):
        b += pane(t, w, 1.2, 2.85, WHITE, 3, d=0) + [slab(t - w / 2, t + w / 2, -.085, 0, 1.52, 1.58, WHITE), slab(t - w / 2 - .12, t + w / 2 + .12, -.16, 0, 1.02, 1.12, "#6a5a50")]
    b += hood(1.75, 3.2, 1.0, 3.6, 4.0, 5.4, "#cfc6b8", silver, 6.45) + lights(2.48, 1.05, 4.35, 5.35, WHITE, 2, 5.0, d=1.0)
    b += [sheet(t, t + w, d, d + l, 3.66 + .87 * d, 3.66 + .87 * (d + l), "#94796f", thick=.03, over=0) for t, w, d, l in ((2.35, .07, .1, .7), (8.8, .05, 2.4, .9), (6.1, .06, 2.7, .6), (4.4, .05, .2, 1.1), (7.7, .06, .5, .8), (3.9, .05, 1.9, .7), (10.0, .06, .3, .5))]
    le("245274346", "Niski dom z boniowanymi narożnikami pod srebrną blachą, ul. Letniskowa 2",
       "a low house on the corner of Szpitalna: mushroom-coloured render, white blocks of rustication at the corners, three wide "
       "white windows of three lights with small panes along the foot, a clipped gable roof of old silver sheet spotted with rust "
       "and one small boarded dormer. Seen: the front and the corner from Letniskowa, August 2024; the left side and the back are "
       "guesses. The surface model reads low over the shining roof, so the ridge is taken from the photograph.",
       colors(mush, silver, WHITE, "#8f867c", chimney="#9a5a48"), eave_m=3.45, plinth_m=.3, anchors=dict(front=[22.9917432, 53.8496512]),
       roof=dict(overhang_m=.35, parts=[gable([0, 11.7, 0, 8.2], 7.0, 3.5, silver, mush, "parallel", verge=.3, kind="half_hip", hip_from=.6)], dormers=[]),
       facades=dict(right=holes((2.4, 1.2, 1.2, 1.5), (5.8, 1.2, 1.2, 1.5), (4.1, .9, 4.0, 1.0)), left=holes((2.4, 1.2, 1.2, 1.5), (5.8, 1.2, 1.2, 1.5), (4.1, .9, 4.0, 1.0)), back=holes((3.0, 1.2, 1.2, 1.5), (8.5, 1.2, 1.2, 1.5))), blocks=b, **bare(chimneys=[dict(t_m=6.8, d_m=4.4, top_m=7.9, size_m=[1.2, .6])]))

    def bay_house(way, no, name, seen, board, roof, *, anchor, W, D0, D1, b0, b1, eave, ridge, frame=WHITE, extra=(), gable_wall=None, chimney="#9a5a48", rear=(), upper=(), side_l=None, side_r=None, hood_top=None, plinth="#8a8378", base=None, annexes=()):
        """A timber house of the Letniskowa pattern: the bay b0..b1 one storey high at d = 0, the room with its own gable over it on the main wall at D0."""
        gw, m = gable_wall or board, (b0 + b1) / 2
        u0, u1, top = b0 - .45, b1 + .45, hood_top or ridge
        bb = [slab(u0, u1, D0 - .03, D0 + 3.0, eave - .3, 5.55, board, pattern="timber"), face(((0, D0 - .03), (W, D0 - .03)), [(u0, 5.55), (u1, 5.55), (m, top - .12)], gw, out=.02, pattern="timber")]
        bb += [slab(b0 - .12, b1 + .12, -.14, D0, eave - .28, eave - .12, roof), *upper, *extra]
        le(way, name, seen, colors(board, roof, frame, plinth, gable=board, chimney=chimney), walls="timber", eave_m=eave, plinth_m=.45, anchors=dict(front=anchor), annexes=[dict(a) for a in annexes],
           roof=dict(overhang_m=.45, parts=[gable([0, W, D0, D1], ridge, eave, roof, board, "parallel", verge=.35, kind="half_hip", hip_from=.78, pattern="timber"), gable([u0, u1, D0, (D0 + D1) / 2 + .2], top, 5.55, roof, gw, verge=[.45, 0], pattern="timber"), *rear], dormers=[]),
           facades=dict(left=side_l or {}, right=side_r or {}, back=holes((W * .3, 1.2, 1.2, 1.4, frame), (W * .72, 1.2, 1.2, 1.4, frame))), blocks=bb, **bare(chimneys=[dict(t_m=b1 + .7, d_m=(D0 + D1) / 2 + .7, top_m=ridge + .7, size_m=[.8, .6])]))

    maroon, bordo = "#64372f", "#743139"
    up = rail(2.75, 6.35, -.04, 3.75, .9, "#6a3432", .24, ends=1.95) + pane(3.55, .7, 4.1, 5.4, WHITE, 1, d=1.95) + pane(4.55, 1.2, 3.8, 5.45, WHITE, 2, d=1.95) + pane(5.55, .7, 4.1, 5.4, WHITE, 1, d=1.95) + pane(4.55, .55, 6.05, 6.5, WHITE, 1, d=1.93)
    ex = pane(3.65, 1.2, 1.1, 2.8, WHITE, 2) + pane(5.4, 1.2, 1.1, 2.8, WHITE, 2) + pane(1.45, 1.8, 1.1, 2.8, WHITE, 3, d=1.97) + pane(7.9, 1.8, 1.1, 2.8, WHITE, 3, d=1.97) + window_on(((2.7, 1.98), (2.7, 0)), 1.0, .8, .5, 2.7, WHITE, out=.03, across=1)
    ex += [slab(1.2, 2.65, .5, 1.9, 0, .4, "#6a5a52"), slab(-.12, .0, 1.85, 1.98, .3, 3.6, bordo), slab(9.3, 9.42, 1.85, 1.98, .3, 3.6, bordo)] + [slab(t, t + .1, -.1, 0, .0, .35, "#5a5048") for t in (2.8, 4.5, 6.2)]
    bay_house("245272616", 4, "Ciemnoczerwony dom z desek z balkonem na wykuszu, ul. Letniskowa 4",
              "a timber house of the street's own pattern boarded level in dark red-brown, under a clipped gable roof of burgundy sheet: "
              "a bay one storey high with two windows and a white door in its left cheek, a balcony on it with a thin iron rail, over it "
              "a room under a steep gable with a French window between two narrow ones and a tiny square one above. Seen: the front and "
              "the left side from Letniskowa, August 2024; the right side and the back are guesses.",
              maroon, bordo, anchor=[22.9919960, 53.8496271], W=9.3, D0=2.0, D1=9.3, b0=2.7, b1=6.4, eave=3.8, ridge=7.7, upper=up, extra=ex, plinth="#7a7068",
              annexes=[dict(rect_m=[-.4, 3.05, 9.3, 12.1], height_m=3.0, color=maroon, top=bordo)],
              side_l=holes((8.9, .6, 1.5, .9, "#4a2a26"), (6.2, .7, 4.5, 1.3), (4.9, .5, 4.5, .6), (7.6, .5, 4.5, .6)), side_r=holes((3.7, 1.2, 1.2, 1.5), (7.3, 1.2, 1.2, 1.5), (5.6, .9, 4.5, 1.2)))

    ashb, tar6, rusty, mint, W6 = "#77776f", "#4c4945", "#80503f", "#a6bfab", "#dddcd4"
    up = [slab(3.2, 7.1, -.95, 1.95, 3.42, 3.55, "#5d564e")] + rail(3.2, 7.1, -.9, 3.55, .95, "#55524c", .11, ends=2.8) + [slab(3.3, 7.0, -.8, -.77, 3.7, 4.3, "#5f625e", pattern="timber")] + pane(4.35, .75, 4.15, 5.4, W6, 1, d=1.95) + pane(5.2, .85, 3.65, 5.45, W6, 1, d=1.95) + pane(6.05, .75, 4.15, 5.4, W6, 1, d=1.95) + pane(5.15, .55, 6.2, 6.7, W6, 1, d=1.93)
    ex = [slab(3.3, 7.0, -.045, 0, .1, 1.1, tar6, pattern="timber_upright")] + [p for t in (3.75, 4.5, 5.25) for p in pane(t, .62, 1.2, 2.7, W6, 1, glass="#5a6a86")] + [slab(5.95, 6.8, -.07, 0, .35, 2.75, W6), slab(6.03, 6.72, -.1, 0, .45, 1.25, tar6), slab(6.03, 6.72, -.1, 0, 1.35, 2.6, GLASS), slab(5.9, 6.9, -.7, 0, 0, .33, "#8a8378")]
    ex += lights(8.5, 1.65, 1.25, 3.0, W6, 3, 2.45, d=1.97) + [slab(7.05, 10.15, 1.92, 1.98, .15, 1.0, tar6, pattern="timber_upright"), slab(0, 3.28, 1.96, 1.99, .0, 3.6, mint)] + pane(1.65, 1.5, 1.3, 2.9, WHITE, 2, d=1.96)
    R6, L6 = ((10.1, 2.05), (10.0, 9.7)), ((0, 9.65), (0, 2.0))
    ex += [on(R6, .02, 7.6, .12, 1.0, tar6, out=.03, pattern="timber_upright"), on(R6, 0, 7.66, 3.55, 3.68, "#5a5752", out=.07), on(L6, 0, 7.65, 0, 3.6, mint, out=.03)] + window_on(L6, 5.5, 1.3, 1.3, 2.8, WHITE, out=.06) + window_on(L6, 2.2, 1.3, 1.3, 2.8, WHITE, out=.06)
    bay_house("247406730", 6, "Szary drewniany dom z werandą i balkonem, ul. Letniskowa 6",
              "the least changed of the timber houses: weathered grey boards laid level above and a dark skirt of upright boards below, "
              "old white casements with a bar across, a glazed porch with a door in its right corner, on it a balcony with boards behind "
              "its bars, and a room under a grey-green gable; a rust-red clipped roof with a brick chimney. The left third has been "
              "smoothed and painted mint. Seen: the front from both sides and the right wall from Letniskowa, August 2024; the back is a "
              "guess. A gem of the street.",
              ashb, rusty, anchor=[22.9922835, 53.8495793], W=10.1, D0=2.0, D1=9.65, b0=3.3, b1=7.0, eave=3.7, ridge=8.0, upper=up, extra=ex, frame=W6, gable_wall="#7f8678",
              annexes=[dict(rect_m=[3.8, 6.4, 9.7, 11.5], height_m=2.9, color=ashb, top=rusty)],
              side_l=holes((5.3, 1.0, 4.6, 1.3, W6)), side_r=holes((5.8, .95, 4.5, 1.5, W6), (4.1, .5, 4.4, .55, W6), (7.5, .5, 4.4, .55, W6), (3.9, 1.1, 1.4, 1.5, W6), (7.5, 1.1, 1.4, 1.5, W6)))
    le("247406731", "Niska przybudówka w miętowym tynku, ul. Letniskowa 6a",
       "a low addition behind the left end of the timber house no. 6, in the same mint render. Seen: only its corner between trees "
       "from Letniskowa, August 2024; the windows and the roof are guesses, the height from the GUGiK survey.",
       colors(mint, "#7a5a4c", WHITE, "#8f938c"), eave_m=3.6, plinth_m=.3, anchors=dict(front=[22.9923885, 53.8495432]),
       roof=dict(overhang_m=.3, parts=[gable([0, 5.3, 0, 7.6], 5.0, 3.6, "#7a5a4c", mint, "parallel")], dormers=[]), facades=dict(left=holes((2.4, 1.1, 1.2, 1.3), (5.2, 1.1, 1.2, 1.3)), back=holes((2.6, 1.1, 1.2, 1.3))), blank=["right"], blocks=pane(2.6, 1.3, 1.2, 2.5, WHITE, 2), **bare())

    crim, tile10 = "#7d342e", "#4a423e"
    ex = lights(1.65, 1.35, 1.0, 2.55, WHITE, 2, 2.1, d=2.07) + pane(3.95, .85, 1.0, 2.6, WHITE, 1) + pane(5.2, .95, 1.0, 2.6, WHITE, 1) + window_on(((3.0, 2.08), (3.0, 0)), 1.1, .75, .4, 2.5, WHITE, out=.03, across=1) + [slab(1.4, 2.95, .6, 2.0, 0, .3, "#a09a90")]
    ex += [slab(2.55, 7.0, 2.0, 5.4, 3.3, 6.0, crim, pattern="timber"), dict(shape="tent", rect_m=[2.1, 7.45, 1.5, 6.2], from_m=5.95, to_m=7.7, plan_m=[[2.1, 1.5], [7.45, 1.5], [7.45, 6.2], [2.1, 6.2]], ridge_m=[[4.78, 3.2], [4.78, 6.2]], color=tile10, top=tile10)] + lights(4.75, 1.0, 4.35, 5.75, WHITE, 1, 5.3, d=2.0)
    ex += [sheet(2.75, 6.65, -.0, 2.0, 2.95, 3.75, tile10, over=.3, thick=.12), slab(3.0, 6.4, -.08, 0, .1, .45, "#5f2a26")]
    L10 = ((0, 9.45), (0, 2.1))
    le("247407876", "Karminowy drewniany dom pod brązową dachówką, ul. Letniskowa 10",
       "a timber house of the same pattern as nos. 4 and 6, boarded anew level in crimson: the bay runs under a skirt of dark brown "
       "tiles, the room above it stands under a small hipped roof with one window, the main roof has clipped gables. White windows, a "
       "door in the bay's left cheek. Seen: the front and the left side from Letniskowa, August 2024; the satellite dish is left "
       "out; the back is a guess.",
       colors(crim, tile10, WHITE, "#8a8378", chimney="#5a4a44"), walls="timber", eave_m=3.0, plinth_m=.35, anchors=dict(front=[22.9935159, 53.8494031]),
       annexes=[dict(rect_m=[2.9, 9.9, 9.5, 12.9], height_m=2.8, color=crim, top=tile10)],
       roof=dict(overhang_m=.45, parts=[gable([0, 9.4, 2.1, 9.45], 7.3, 3.4, tile10, crim, "parallel", verge=.35, kind="half_hip", hip_from=.8, pattern="timber")], dormers=[]),
       facades=dict(left=holes((6.7, .8, 4.4, 1.3), (5.2, 1.0, 1.2, 1.4)), right={}, back=holes((2.6, 1.1, 1.2, 1.3), (6.8, 1.1, 1.2, 1.3))),
       blocks=ex + [on(L10, 0, 7.35, 3.28, 3.4, "#5f2a26", out=.05)] + [p for s in (2.0, 5.0) for p in window_on(((9.2, 2.3), (9.43, 9.45)), s, 1.1, 1.2, 2.6, WHITE, out=.05)] + window_on(((9.4, 2.1), (9.4, 9.45)), 3.7, .8, 4.4, 5.7, WHITE, out=.04), **bare(chimneys=[dict(t_m=4.0, d_m=6.4, top_m=8.0, size_m=[.8, .6])]))

    # the pairs of the seventies
    ghost, bluish, tan8, soot = "#bcbcc4", "#72748a", "#9c8871", "#4d4a4b"
    b = [slab(0, 9.1, -.04, 0, 0, .95, "#6e6e74"), slab(.05, 4.0, -.03, 0, 4.05, 6.6, "#a9a9b0"), slab(.05, 4.0, -.05, 0, 6.6, 6.75, ghost)]
    b += [slab(0, 4.05, -.6, 0, 3.9, 4.05, "#a5a3a4")] + rail(.05, 4.0, -.55, 4.05, .95, "#4a4a50", .13, ends=.5) + pane(2.1, 2.6, 4.15, 6.05, WHITE, 3, d=-.03)
    for y0, y1 in ((4.75, 5.3), (5.45, 5.85), (6.0, 6.45)):
        b += [slab(t0, t1, -.03, 0, y0, y1, bluish) for t0, t1 in ((4.0, 5.72), (7.18, 9.08))]
    b += [slab(3.15, 5.72, -.03, 0, y0, y1, bluish) for y0, y1 in ((1.9, 2.25), (2.35, 2.75), (2.9, 3.3))]
    b += pane(2.1, 2.0, 1.85, 3.3, WHITE, 2) + pane(6.45, 1.35, 1.85, 3.3, WHITE, 2) + pane(6.45, 1.35, 4.9, 6.25, WHITE, 2) + pane(2.1, 1.1, 7.05, 7.5, WHITE, 1) + pane(6.5, 1.1, 7.05, 7.5, WHITE, 1) + pane(2.1, 1.0, .15, .75, WHITE, 1, d=-.04) + pane(6.5, 1.0, .15, .75, WHITE, 1, d=-.04)
    back8 = lambda W, f: holes((W * .28, 1.6, 1.85, 1.4, f), (W * .72, 1.4, 1.85, 1.4, f), (W * .28, 1.6, 4.8, 1.4, f), (W * .72, 1.4, 4.8, 1.4, f))  # noqa: E731
    le("247407877", "Szary dom bliźniaczy w granatowe pasy, ul. Letniskowa 8",
       "the right half of a pair of three low storeys: pale lilac-grey render on a dark foot, three slate-blue strips running between "
       "the windows of each floor, a loggia with an iron rail at the party wall, small attic windows under a thin roof. Seen: the "
       "front from Letniskowa, August 2024; the right side and the back are guesses.",
       colors(ghost, soot, WHITE, "#6e6e74", chimney="#8a8a8c"), eave_m=7.9, plinth_m=.9, anchors=dict(front=[22.9927281, 53.8495071]),
       roof=dict(overhang_m=.35, parts=[gable([0, 9.1, 0, 8.45], 9.8, 7.9, soot, ghost, "parallel", verge=[0, .3])], dormers=[]), annexes=[dict(rect_m=[-.3, 6.55, 8.45, 12.5], height_m=7.4, color=ghost, top=soot)],
       facades=dict(right=holes((2.6, 1.1, 1.85, 1.4), (6.0, 1.1, 1.85, 1.4), (2.6, 1.1, 4.8, 1.4), (6.0, 1.1, 4.8, 1.4)), back=back8(9.1, WHITE)), blank=["left"], blocks=b, **bare(chimneys=[dict(t_m=6.2, d_m=4.4, top_m=10.6)]))
    b = [slab(0, 8.9, -.04, 0, 0, .95, "#8a7d70"), slab(4.35, 8.88, -.03, 0, 4.0, 6.65, "#e2e0da"), slab(4.55, 8.7, -.05, -.03, 4.15, 6.4, "#cfccc6"), slab(-.02, 8.92, -.06, 0, 7.7, 7.88, "#d6cfc0")]
    b += [slab(4.35, 8.88, -.6, 0, 3.85, 4.0, "#a59c90")] + rail(4.4, 8.83, -.55, 4.0, .95, "#4a4a48", .13, ends=.5) + pane(6.9, 2.4, 4.15, 5.95, WHITE, 3, d=-.05)
    for t, w, y0, y1, n in ((2.25, 1.5, 1.75, 3.2, 2), (6.55, 2.0, 1.75, 3.2, 2), (2.2, 1.45, 4.75, 6.15, 2), (2.15, 1.2, 6.9, 7.4, 2), (6.65, 1.2, 6.9, 7.4, 2), (2.2, 1.2, .2, .75, 2), (6.4, 1.2, .2, .75, 2)):
        b += [slab(t - w / 2 - .2, t + w / 2 + .2, -.055 if y1 > 1 else -.08, 0, y0 - .18, y1 + .18, "#e6e3dc")] + pane(t, w, y0, y1, WHITE, n, d=-.03 if y1 > 1 else -.06)
    le("247407883", "Beżowy dom bliźniaczy z białą loggią, ul. Letniskowa 8a",
       "the left half of the same pair, still in its first rough beige render: windows in broad white surrounds, a white loggia with an "
       "iron rail at the party wall, a white fillet under the eave. Seen: the front and the left side from Letniskowa, August 2024; the "
       "back is a guess.",
       colors(tan8, soot, WHITE, "#8a7d70", chimney="#8a8480"), eave_m=7.9, plinth_m=.9, anchors=dict(front=[22.9928590, 53.8494851]),
       roof=dict(overhang_m=.35, parts=[gable([0, 8.9, 0, 8.45], 9.7, 7.9, soot, tan8, "parallel", verge=[.3, 0])], dormers=[]), annexes=[dict(rect_m=[2.15, 9.2, 8.45, 12.4], height_m=4.3, color=tan8, top=soot)],
       facades=dict(left=holes((6.4, .9, 1.9, 1.3), (6.4, .9, 4.8, 1.3), (2.4, .7, 3.4, 1.0), (2.4, .7, 6.2, .8), (5.0, .5, 1.9, .5)), back=back8(8.9, WHITE)), blank=["right"], blocks=b, **bare(chimneys=[dict(t_m=3.4, d_m=4.4, top_m=10.5)]))
    frost, bott, conk = "#cfcfd2", "#4a6456", "#5a3a34"
    b = [slab(0, 8.7, 1.36, 1.4, 0, 1.0, bott), slab(2.58, 5.14, -.04, 1.4, 0, 1.0, bott), slab(2.6, 5.1, 0, 1.4, 1.0, 3.75, frost), slab(2.35, 5.35, -.3, 1.4, 3.75, 3.92, conk)]
    b += rail(2.5, 5.2, -.14, 3.92, .95, "#7a3a34", .2, ends=1.5) + posts((2.5, 5.05), -.22, 6.0, conk, .16, base=3.92) + [slab(2.1, 5.6, -.55, 1.4, 6.0, 7.15, conk, shape="gable", top="#4d494a")]
    b += pane(3.85, 1.5, 1.6, 3.1, WHITE, 2) + pane(6.4, 1.0, 1.7, 3.1, WHITE, 1, d=1.4) + pane(6.0, 1.3, 4.6, 6.1, WHITE, 2, d=1.4) + pane(3.6, .85, 4.0, 6.0, WHITE, 1, d=1.4) + pane(5.8, .9, 7.1, 7.55, WHITE, 1, d=1.4)
    b += [face(((0, 1.4), (8.7, 1.4)), [(1.75, 7.55), (3.25, 7.55), (2.5, 8.45)], "#6a665f", out=.04), face(((0, 1.4), (8.7, 1.4)), [(1.95, 7.62), (3.05, 7.62), (2.5, 8.3)], GLASS, out=.07)]
    b += [slab(.2, 2.6, .0 + .28 * k, .28 + .28 * k, 0, .17 + .2 * k, "#a8a49c") for k in range(5)] + [wedge(.0, 2.55, .1, .22, 2.35, 2.5, 3.6, conk, "t")] + rail(.1, 2.5, .15, .95, .9, "#4a4644", .16)
    le("247407868", "Szary dom z ganeczkiem na balkonie, ul. Letniskowa 10a",
       "the left half of a pair, refaced in pale grey on a bottle-green foot and given a gable to the street: a porch block with a "
       "balcony of red-brown bars on it, and over the balcony a little gabled roof on turned posts like a chapel; steps rise to the "
       "door under a slanting roof on the left. Seen: the front from Letniskowa, August 2024; the left side and the back are "
       "guesses.",
       colors(frost, "#4d494a", WHITE, bott, chimney="#6a7a88"), eave_m=8.2, plinth_m=.9, anchors=dict(front=[22.9932574, 53.8494344]),
       roof=dict(overhang_m=.4, parts=[gable([0, 5.1, 1.4, 9.9], 9.9, 8.3, "#4d494a", frost, verge=[.7, .3]), gable([2.5, 8.7, 1.4, 9.95], 9.95, 8.3, "#4d494a", frost, "parallel", verge=[0, 0])], dormers=[]),
       facades=dict(left=holes((2.6, 1.1, 1.7, 1.4), (6.0, 1.1, 1.7, 1.4), (2.6, 1.1, 4.6, 1.4), (6.0, 1.1, 4.6, 1.4)), back=back8(8.7, WHITE)), blank=["right"], annexes=[dict(rect_m=[2.3, 5.12, -.4, 1.4], height_m=3.7, color=frost)], blocks=b, **bare(chimneys=[dict(t_m=6.2, d_m=5.6, top_m=11.0)]))
    lilac = "#b2a9ab"
    b = [slab(0, 8.9, -.04, 0, 0, 1.1, "#6f6a6c"), slab(4.3, 8.8, -1.1, 0, 3.75, 3.9, "#9a9496")] + rail(4.35, 8.75, -1.05, 3.9, .95, "#5a5254", .13, ends=1.0) + pane(6.4, 1.8, 3.95, 5.9, WHITE, 3)
    b += pane(1.9, 1.5, 1.7, 3.1, WHITE, 2) + pane(1.9, 1.5, 4.5, 5.95, WHITE, 2) + pane(1.9, .9, 7.1, 7.6, WHITE, 1) + pane(6.4, .9, 7.1, 7.6, WHITE, 1) + [slab(5.6, 6.6, -.05, 0, 1.0, 3.1, "#5a4a44"), slab(5.0, 7.6, -1.2, 0, 0, 1.0, "#9a9496")] + rail(5.0, 7.6, -1.15, 1.0, .9, "#5a5254", .15)
    b += [slab(4.5, 4.75, -1.05, -.8, 0, 3.75, lilac)]
    le("247407875", "Fioletowoszary dom bliźniaczy za sosną, ul. Letniskowa 8b",
       "the right half of the pair, in dull lilac-grey render on a dark foot, with a balcony over the entrance at its right end. Seen: "
       "the left bay of the front and the whole right side from Letniskowa, August 2024; a great pine hides the middle, the balcony "
       "and the door are guessed after what shows between its boughs, the back is a guess.",
       colors(lilac, soot, WHITE, "#6f6a6c", chimney="#7a7478"), eave_m=8.2, plinth_m=.9, anchors=dict(front=[22.9931251, 53.8494441]),
       roof=dict(overhang_m=.35, parts=[gable([0, 8.9, 0, 9.1], 9.9, 8.2, soot, lilac, "parallel", verge=[0, .3])], dormers=[]),
       facades=dict(right=holes((2.2, 1.0, 1.7, 1.4), (5.6, 1.0, 1.7, 1.4), (2.2, 1.0, 4.5, 1.4), (5.6, 1.0, 4.5, 1.4), (4.2, 1.1, 7.2, 1.0), (2.2, 1.0, .3, .6), (6.0, 1.0, .3, .6)), back=back8(8.9, WHITE)), blank=["left"], blocks=b, **bare(chimneys=[dict(t_m=3.4, d_m=4.8, top_m=10.7)]))

    ochrb, tile12, sand12 = "#8a6440", "#85594a", "#c2a262"
    b = [slab(9.8, 13.3, 5.17, 5.2, .3, 3.55, sand12)] + [slab(0, 9.8, -.03, 0, 3.05, 3.3, "#5f4230")] + lights(7.4, 1.35, 1.2, 2.9, WHITE, 2, 2.35) + lights(4.6, 1.35, 1.2, 2.9, WHITE, 2, 2.35)
    b += [slab(-.1, 2.6, -.5, 2.2, 0, .5, "#6a4a3c"), slab(-.1, 0.05, -.45, -.3, .5, 2.9, "#7a5a38"), slab(2.4, 2.55, -.45, -.3, .5, 2.9, "#7a5a38"), slab(-.3, 2.8, -.6, 0, 2.9, 3.05, tile12)] + rail(-.02, 2.5, -.38, .5, .8, "#6a4a34", .14) + [slab(.9, 1.8, -.05, 0, .5, 2.6, "#5f4230")]
    R12 = ((9.8, 0), (9.8, 5.2))
    b += window_on(R12, 1.9, 1.1, 1.2, 2.9, WHITE, out=.05) + door(10.5, .85, 2.1, "#d8d4c8", d=5.14, y=.35) + pane(12.0, 1.5, 1.4, 2.8, WHITE, 3, d=5.17) + [slab(10.0, 11.1, 4.3, 5.17, 0, .35, "#a59c90")]
    V = ((13.3, 5.2), (13.3, 13.2))
    b += [on(V, 0, 8.0, .3, 3.5, sand12, out=.03)] + [p for k in range(6) for p in window_on(V, .75 + 1.3 * k, 1.05, 1.4, 2.9, WHITE, out=.06)]
    le("247407869", "Drewniany parterowy dom pod namiotowym dachem, ul. Letniskowa 12",
       "a wide timber bungalow in an orchard, boarded level in ochre-brown, under a hipped roof of old rust-brown tiles with two "
       "ochre chimneys, tall white casements with a bar across, a small open porch at its left corner and along the right side a "
       "veranda glazed all the way. Seen: the right part of the front, the right side and the roof from Letniskowa, August 2024; the "
       "middle is behind apple trees, the porch is seen in part, the left side and the back are guesses.",
       colors(ochrb, tile12, WHITE, "#7a6a5c", chimney="#a8863f"), walls="timber", eave_m=3.5, plinth_m=.4, anchors=dict(front=[22.9938080, 53.8492956]),
       roof=dict(overhang_m=.55, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=7.0, eave_m=3.6, rect_m=[0, 9.9, 0, 13.2], color=tile12), gable([8.0, 13.3, 5.2, 13.2], 4.4, 3.55, tile12, sand12, "parallel", verge=[0, .2])], dormers=[]),
       facades=dict(left=holes((3.0, 1.2, 1.2, 1.6), (7.0, 1.2, 1.2, 1.6), (10.5, 1.2, 1.2, 1.6)), back=holes((4.0, 1.2, 1.2, 1.6), (8.0, 1.2, 1.2, 1.6), (11.0, 1.2, 1.2, 1.6))), blocks=b, **bare(chimneys=[dict(t_m=5.2, d_m=4.4, top_m=8.0, size_m=[.7, .7]), dict(t_m=3.0, d_m=8.6, top_m=7.2, size_m=[.6, .6])]))

    bone, lead = "#cfccc6", "#5a5a5c"
    b = [wedge(0, 7.5, 0, 15.0, 0, 6.2, 8.75, bone, "t"), sheet(0, 7.5, 0, 15.0, 6.22, 8.77, "#4a4846", "t", over=.3, thick=.22), wedge(7.4, 15.0, .8, 15.0, 0, 9.2, 6.6, bone, "t"), sheet(7.5, 14.9, .8, 15.0, 9.22, 6.62, "#4a4846", "t", over=.3, thick=.22)]
    b += [slab(0, 7.5, -.03, 0, 0, .55, lead), slab(7.5, 14.8, .77, .8, 0, .55, lead)] + [p for t, w, y0, y1 in ((2.45, 2.1, 1.35, 3.1), (5.3, 2.1, 1.35, 3.1), (2.45, 1.8, 4.5, 5.9), (5.3, 1.95, 4.5, 5.9)) for p in pane(t, w, y0, y1, WHITE, 2, glass="#4a4240") + [slab(t - w / 2 - .1, t + w / 2 + .1, -.14, 0, y0 - .14, y0 - .06, "#8a8884")]]
    b += pane(9.0, .65, 1.1, 3.3, WHITE, 1, d=.8) + [slab(8.65, 9.35, .7, .8, y, y + .07, WHITE) for y in (1.65, 2.25, 2.8)] + pane(9.0, .65, 5.0, 7.3, WHITE, 1, d=.8) + [slab(8.65, 9.35, .7, .8, y, y + .1, WHITE) for y in (5.55, 6.4)]
    b += pane(11.4, .75, 5.0, 5.7, WHITE, 1, d=.8) + pane(13.1, .85, 5.0, 5.7, WHITE, 1, d=.8) + pane(13.75, 1.3, 1.1, 2.8, "#b5b2ac", 1, d=.8)
    b += [dict(shape="prism", rect_m=[7.5, 14.2, -.9, .8], plan_m=[[7.5, -.9], [13.2, -.9], [14.2, .1], [14.2, .8], [7.5, .8]], from_m=y0, to_m=y1, color=c, top=c) for y0, y1, c in ((3.45, 3.7, bone), (3.7, 4.65, bone))] + [slab(7.45, 13.2, -.95, -.9, 4.65, 4.73, "#8a8884"), slab(10.4, 10.62, -.6, .8, .4, 3.45, bone)]
    b += [slab(10.85, 12.75, .72, .8, .4, 3.15, "#3f3d3c"), slab(11.3, 12.3, .68, .72, .42, 2.6, WHITE)] + [slab(11.42, 12.18, .65, .68, y0, y1, GLASS) for y0, y1 in ((.55, 1.15), (1.25, 1.85), (1.95, 2.5))] + [slab(10.6, 13.3, -.7, .8, 0, .38, "#6a6866"), slab(10.4, 13.5, -1.1, -.7, 0, .19, "#6a6866")]
    b += [slab(t0, t1, -5.4, -5.2, -.2, 1.35, "#c4c2be", top=lead) for t0, t1 in ((-.3, 9.2), (11.0, 14.6))] + rail(9.25, 10.95, -5.3, .1, 1.2, "#b9bab8", .14) + rail(-4.4, -.4, -5.3, .1, 1.2, "#b9bab8", .14)
    le("405416273", "Biały biurowiec z dwóch przesuniętych połaci, ul. Letniskowa 14",
       "an office building in chalky white render made of two bodies whose single slopes rise to each other and miss by half a metre: "
       "the left with four wide windows, the right set back behind a solid balcony with a cut corner over the glazed entrance, a "
       "tall narrow stair window beside it; dark roof edges, a grey foot, a low white street wall with a bent-bar gate. Seen: the "
       "front and the right side from Letniskowa, August 2024, the left end behind a pine; the low part at the back and the back are "
       "guesses after the GUGiK heights.",
       colors(bone, "#4a4846", WHITE, lead), eave_m=3.6, plinth_m=.1, anchors=dict(front=[22.9942474, 53.8492727]),
       annexes=[dict(rect_m=[7.5, 15.4, -.4, 3.05], height_m=.05, color="#6a6866", top="#a5a19a")],
       roof=dict(overhang_m=0, parts=[flat([0, 14.8, 15.0, 22.6], "#5a5856", 3.7)], dormers=[]), blank=["left", "right"],
       facades=dict(back=holes((3.5, 1.6, 1.2, 1.4), (7.5, 1.6, 1.2, 1.4), (11.5, 1.6, 1.2, 1.4))),
       blocks=b + [p for s, y in ((2.0, 1.2), (5.5, 1.2), (9.0, 1.2), (3.2, 4.3), (6.8, 4.3), (10.0, 4.3)) for p in window_on(((14.95, 2.9), (14.8, 15.0)), s, 1.2, y, y + 1.4, WHITE, out=.18)], **bare())

    snowy, foot13 = "#dcdad6", "#b0a298"
    b = [slab(1.2, 9.8, 3.0, 10.4, 4.0, 8.0, snowy), slab(2.75, 9.8, 10.4, 14.0, 4.0, 8.0, snowy), slab(1.18, 9.82, 3.06, 3.1, 0, 1.3, foot13)] + [p for t in (3.4, 7.6) for y0, y1 in ((2.2, 3.7), (5.0, 6.5)) for p in pane(t, 1.7, y0, y1, WHITE, 2, d=3.1 if y0 < 4 else 3.0)]
    b += [slab(-.05, 1.2, 8.4, 10.4, 4.6, 7.0, snowy), slab(-.35, 1.3, 8.1, 10.7, 7.0, 7.2, "#7a5a50"), slab(-.4, 1.2, 6.2, 8.4, 4.4, 4.55, "#a59c94"), slab(-.4, 1.2, 6.4, 10.4, -.2, 1.6, foot13)] + [slab(-.4, -.34, 6.2, 8.4, 4.6, 5.5, "#c9c4be"), slab(7.2, 10.2, -.09, 0, .02, 1.3, "#7a4a38", pattern="timber")]
    le("247407867", "Wysoki biały dom z wejściem z boku, ul. Letniskowa 13b",
       "a white house of three storeys on a pinkish foot, its entrance up a few steps on the left side under a small balcony and a flat "
       "brown roof. Seen: the left corner with the entrance and part of the front from Letniskowa, August 2024, the rest behind a "
       "lime; the right side and the back are guesses.",
       colors(snowy, "#6a4a42", WHITE, foot13, chimney="#a59c94"), eave_m=4.0, plinth_m=.5, anchors=dict(front=[22.9941000, 53.8494862]),
       annexes=[dict(rect_m=[4.1, 13.0, -.4, 3.05], height_m=1.5, color="#a59c94", top="#8a8278"), dict(rect_m=[9.85, 13.1, 3.0, 7.2], height_m=1.4, color="#a59c94", top="#8a8278")],
       roof=dict(overhang_m=.4, parts=[gable([1.2, 9.8, 3.0, 14.0], 9.1, 8.0, "#6a4a42", snowy, verge=[.4, .3])], dormers=[]), blank=["left", "right", "back"],
       blocks=b + [p for line, at in ((((9.8, 3.0), (9.8, 14.0)), (2.5, 6.0, 9.0)), (((9.8, 14.0), (2.8, 14.0)), (1.8, 5.0))) for s in at for y in (2.2, 5.0) for p in window_on(line, s, 1.3, y, y + 1.4, WHITE, out=.05)]
       + [p for s, y in ((8.6, 5.0), (6.1, 5.0)) for p in window_on(((1.2, 14.0), (1.2, 3.0)), s, .9 if s > 6 else 1.1, y - .4 if s == 6.1 else y, y + 1.4, WHITE, out=.05)], **bare(chimneys=[dict(t_m=6.2, d_m=9.0, top_m=10.0)]))
    tilew, joint, brown13, redp = "#d9d8d3", "#b9b8b2", "#5f4a42", "#9a4438"
    F13, R13, L13 = ((0, 0), (9.4, 0)), ((9.4, 0), (9.4, 9.3)), ((0, 9.3), (0, 0))
    b = [slab(0, 9.4, -.05, 0, 0, .9, "#8a8882")]
    for line, a0, a1 in ((F13, 0, 9.4), (R13, 0, 9.3), (L13, 0, 9.3)):          # square white tiles, their joints drawn as thin lines
        b += [on(line, a0 + .47 * k, a0 + .47 * k + .03, .95, 7.6, joint, out=.045) for k in range(1, 20)] + [on(line, a0, a1, .95 + .47 * k, .98 + .47 * k, joint, out=.05) for k in range(1, 15)]
        b += [on(line, a0, a1, 7.6, 8.0, "#e9e7e1", out=.07)]
    b += [slab(.05, 5.2, -.065, 0, 4.2, 6.7, "#e9e7e1"), slab(-.45, 5.3, -1.25, 0, 6.7, 6.98, "#e9e7e1"), slab(-.4, .05, -1.2, -.8, 0, 6.7, "#a5664e", pattern="brick"), slab(-.45, 5.3, -1.25, 0, 4.0, 4.2, "#c9c6be")] + rail(.05, 5.25, -1.12, 4.2, .95, "#5a4a44", .14)
    b += pane(2.4, 2.2, 4.3, 6.2, WHITE, 3, d=-.065) + pane(7.4, 1.4, 5.0, 6.2, WHITE, 2, d=-.02) + pane(7.4, 1.4, 1.8, 3.2, WHITE, 2, d=-.02) + pane(2.4, 1.8, 1.8, 3.2, WHITE, 2, d=-.02) + [slab(9.3, 9.46, -.14, -.0, .1, 7.9, redp)]
    b += [p for s_, w, y0, y1 in ((2.4, .8, 7.15, 7.55), (6.3, .8, 7.15, 7.55), (7.9, 1.1, 6.2, 6.7), (7.9, 1.1, 5.0, 5.5), (6.0, .7, 5.5, 6.7), (2.4, 1.1, 1.8, 3.0), (6.4, 1.1, 1.8, 3.0)) for p in window_on(R13, s_, w, y0, y1, WHITE, out=.1, across=1)]
    b += [on(L13, 2.4, 3.3, .3, 2.4, "#6a4a40", out=.1)] + window_on(L13, 5.3, .7, 5.3, 6.0, WHITE, out=.1, across=1)
    le("247407873", "Dom w białych kwadratowych płytkach, ul. Letniskowa 13a",
       "a cube of three low storeys faced all over in square white tiles with plain joints, a white fillet under the eave of a low "
       "hipped brown roof, a rust-red downpipe at the corner, small scattered windows on the right side, and on the left of the front a "
       "balcony under a flat white canopy held by a pier of red brick. Seen: the right part of the front and both sides from "
       "Letniskowa, August 2024, over limes and spruces; the windows of the front are partly and the lowest storey wholly guessed, like "
       "the back.",
       colors(tilew, brown13, WHITE, "#8a8882", chimney="#a5704e"), eave_m=8.0, plinth_m=.8, anchors=dict(front=[22.9943894, 53.8494645]),
       roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.4, rect_m=[0, 9.4, 0, 9.3], color=brown13)], dormers=[]), blank=["left", "right"],
       facades=dict(back=back8(9.4, WHITE)), blocks=b, **bare(chimneys=[dict(t_m=7.6, d_m=5.0, top_m=10.2)]))

    # --- Szpitalna, August 2024.
    sz = street("ulica Szpitalna", "2024-08")
    old10, slate10, wood10 = "#8f7f6e", "#77706a", "#c2bfb4"
    P10 = ((0, 0), (12, 0))
    b = [slab(3.6, 8.7, -.12, 4.5, 3.2, 6.55, old10), slab(3.6, 8.7, -.12, 0, .55, 3.2, old10), sheet(3.6, 8.7, -.12, 5.0, 6.6, 7.3, "#8c8f8e", over=.4, thick=.14), slab(3.15, 9.15, -.6, -.5, 6.4, 6.62, "#2f2c2b"), slab(3.3, 3.42, -.35, -.23, .4, 6.5, "#2f2c2b")]
    b += [face(((0, -.12), (12, -.12)), pts, "#b7a48d", out=.02) for pts in ([(4.4, 5.6), (5.4, 5.45), (5.9, 5.9), (5.7, 6.35), (4.7, 6.3)], [(5.2, 4.9), (5.7, 4.7), (5.9, 5.2), (5.4, 5.5)])]
    for t, w, y0, y1, bar in ((2.45, 1.75, 1.35, 2.95, 2.35), (10.0, 1.6, 1.35, 2.95, 2.35)):
        b += lights(t, w, y0, y1, wood10, 3, bar) + [slab(t - w / 2 - .12, t + w / 2 + .12, -.13, 0, y0 - .15, y0 - .07, "#6f6256")]
    b += lights(5.0, 1.25, 4.35, 5.75, wood10, 3, 5.2, d=-.12) + lights(7.4, 1.25, 4.35, 5.75, wood10, 3, 5.2, d=-.12) + [slab(5.4, 6.9, -.17, -.12, .55, 3.0, wood10), slab(5.5, 6.12, -.2, -.17, .6, 2.2, "#7d7468"), slab(6.18, 6.8, -.2, -.17, .6, 2.2, "#7d7468"), slab(5.5, 6.8, -.2, -.17, 2.3, 2.9, GLASS), slab(5.6, 6.0, -.22, -.2, 1.3, 2.05, "#4a4a48"), slab(6.3, 6.7, -.22, -.2, 1.3, 2.05, "#4a4a48")]
    b += [slab(5.1, 7.2, -1.2, -.12, 0, .55, "#9a9082"), slab(5.1, 7.2, -1.5, -1.2, 0, .28, "#9a9082"), slab(.0, 12.0, -.03, 0, 3.05, 3.3, "#a8977f")] + pane(1.6, .7, .15, .4, "#6f6256", 1)
    b += [sheet(a, a + w, d, d + .8, 3.55 + .87 * d, 3.55 + .87 * (d + .8), "#5f5a44", thick=.03, over=0) for a, w, d in ((.4, 1.3, .4), (1.6, 1.2, 1.7), (.6, .9, 3.2), (9.6, .9, .5))]
    R10 = ((12, 0), (12, 11.8))
    b += [p for s in (2.7, 6.3) for p in window_on(R10, s, 1.2, 1.3, 2.9, wood10, out=.05)] + window_on(R10, 5.6, 1.1, 4.3, 5.7, wood10, out=.05) + [on(R10, 5.05 + .18 * k, 5.08 + .18 * k, 4.3, 5.7, "#4a4a48", out=.09) for k in range(7)]
    sz("247405542", "Opuszczony dom pod sosnami z łupkowym dachem, ul. Szpitalna 10",
       "an old house standing empty under tall pines: brown-grey roughcast fallen off in patches, wooden casements of three lights "
       "with a bar across, a steep gable roof of diamond-laid grey slates grown with moss, and in the middle of the front a square "
       "bay of two storeys under a nearly flat sheet roof with a black gutter, the double door in its foot. A gem. Seen: the front "
       "and the right gable from Szpitalna, August 2024, the middle partly behind a young lime; the left side and the back are "
       "guesses.",
       colors(old10, slate10, wood10, "#7a6e60", chimney="#5a5452"), eave_m=3.4, plinth_m=.5, anchors=dict(front=[22.9919941, 53.8502616]),
       roof=dict(overhang_m=.35, parts=[gable([0, 12.0, 0, 10.6], 8.4, 3.5, slate10, "#a3927c", "parallel", verge=.2)], dormers=[]),
       facades=dict(left=holes((3.0, 1.2, 1.3, 1.6, wood10), (7.0, 1.2, 1.3, 1.6, wood10), (5.6, 1.1, 4.3, 1.4, wood10)), back=holes((3.0, 1.4, 1.3, 1.5, wood10), (8.8, 1.4, 1.3, 1.5, wood10))), blank=["right"], blocks=b, **bare(chimneys=[dict(t_m=5.0, d_m=5.6, top_m=9.0, size_m=[.9, .7]), dict(t_m=8.0, d_m=5.6, top_m=8.9, size_m=[.6, .6])]))
    lime9, apple, clay = "#b4c494", "#8fa565", "#5a4844"
    b = [slab(-.05, 11.35, -.03, 0, 0, .35, "#7f7f70"), slab(-.3, 11.6, -.35, -.28, 3.12, 3.35, clay), slab(4.0, 6.9, -1.3, 0, 2.65, 2.75, clay), slab(4.4, 5.5, -.06, 0, .3, 2.45, "#e3e1da"), slab(4.5, 5.4, -.1, 0, .32, 2.35, "#6a2f2c"), slab(2.0, 11.3, -1.5, 0, 0, .3, "#b5aa9a"), slab(2.8, 10.5, -1.9, -1.5, 0, .15, "#b5aa9a")]
    b += rail(1.95, 3.9, -1.45, .3, .9, "#c9cbc8", .4, ends=1.4) + [slab(11.18, 11.32, -.12, 0, 0, 3.1, clay)]
    R9 = ((11.3, 0), (11.3, 17.1))
    b += [p for s in (1.6, 3.4, 6.2, 8.0, 10.8, 12.6, 15.2) for p in window_on(R9, s, 1.3, 1.1, 2.5, WHITE, out=.05)] + [on(R9, 0, 17.1, 0, .4, "#7f7f70", out=.03)] + [on(R9, s - .35, s + .35, 1.35, 1.95, "#d8d8d4", out=.35) for s in (4.8, 9.4, 14.0)]
    sz("996654569", "Zielony pawilon szpitalny, ul. Szpitalna 12",
       "a low hospital pavilion in pale green render under a flat roof with a brown edge: the end to the street with a brown door under "
       "a canopy, a wide step and a steel rail, the long side with pairs of white windows and boxes of air conditioning between them. "
       "Seen: the end and the right side from Szpitalna, August 2024; the signs are left out; the left side and the back are guesses.",
       colors(lime9, clay, WHITE, "#7f7f70"), eave_m=3.15, plinth_m=.2, anchors=dict(front=[22.9925366, 53.8513934]),
       roof=dict(overhang_m=.3, parts=[gable([0, 11.3, 0, 18.3], 4.0, 3.2, clay, lime9)], dormers=[]), blank=["right"],
       facades=dict(left=holes(*((a, 1.3, 1.1, 1.4) for a in (2.0, 5.0, 8.0, 11.0, 14.0, 16.8))), back=holes((3.0, 1.3, 1.1, 1.4), (8.0, 1.3, 1.1, 1.4))), blocks=b, **bare())
    leaf, pale, shell, carb = "#93a35c", "#aeb77c", "#d8d3cb", "#3c4146"
    bands = ((0, .5, "#4e5450"), (.5, 1.15, "#76864c"), (1.15, 2.0, pale), (2.0, 3.8, shell), (3.8, 5.75, leaf), (5.75, 7.45, shell), (7.45, 8.6, pale))
    b = [slab(0, 17.4, -.02 - .012 * (k % 2), 0, y0, y1, c) for k, (y0, y1, c) in enumerate(bands)]
    Rc, Lc = ((17.4, 0), (17.4, 7.0)), ((0, 8.0), (0, 0))
    b += [on(l, 0, n, y0, y1, c, out=.02 + .012 * (k % 2)) for l, n in ((Rc, 7.0), (Lc, 8.0)) for k, (y0, y1, c) in enumerate(bands)]
    b += [p for t in (2.0, 5.0, 8.7, 12.3, 15.35) for p in pane(t, .85, 5.6, 6.95, "#e2e2de", 1, d=-.03)] + pane(12.3, .85, 2.15, 3.5, "#e2e2de", 1, d=-.03)
    head = [[round(8.5 + 1.75 * c, 3), round(2.55 + 1.75 * s, 3)] for c, s in ((1, 0), (.92, .38), (.71, .71), (.38, .92), (0, 1), (-.38, .92), (-.71, .71), (-.92, .38), (-1, 0))]
    b += [face(((0, 0), (17.4, 0)), [(6.75, .5), (10.25, .5), *map(tuple, head)], "#d9c2b2", out=.07), slab(7.75, 9.2, -.12, -.07, .55, 2.65, "#efeeea"), slab(7.85, 8.45, -.15, -.12, .6, 2.55, "#dcdcd8"), slab(8.52, 9.1, -.15, -.12, .6, 1.5, "#dcdcd8"), slab(8.52, 9.1, -.15, -.12, 1.6, 2.5, "#8f9a9c")]
    b += [slab(5.6 + .3 * k, 11.4 - .3 * k, -1.7 + .35 * k, -.03, .17 * k, .17 * (k + 1), "#a89c92") for k in range(3)] + [slab(4.9, 5.7, -.4, -.05, 2.95, 3.6, "#d8d8d4"), slab(5.1, 5.5, -.43, -.4, 3.05, 3.5, "#5a5a58")]
    b += [p for l, at in ((Rc, (1.8, 4.9)), (Lc, (2.2, 5.8))) for s in at for y in (2.1, 5.6) for p in window_on(l, s, .9, y, y + 1.35, "#e2e2de", out=.07, across=1)]
    sz("996654571", "Budynek szpitalny z kaplicą, w zielono-białe pasy, ul. Szpitalna 12",
       "a hospital building of two storeys wrapped in level bands of moss green, pale green and off-white, five narrow windows above, "
       "and below them an arched portal in pinkish render with a white double door up three steps: the mortuary chapel; a hipped roof "
       "of graphite sheet. Seen: the front and the right side from Szpitalna, August 2024; "
       "the lettering is left out; the back is a guess.",
       colors(pale, "#5a5f64", "#e2e2de", "#4e5450", clay, chimney="#8a8a86"), eave_m=8.6, plinth_m=.1, anchors=dict(front=[22.9926086, 53.8516457]),
       roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.5, eave_m=8.6, rect_m=[0, 17.4, 0, 7.7], color="#5a5f64"), dict(kind="hip", ridge="perpendicular", ridge_m=10.4, eave_m=8.6, rect_m=[4.2, 13.0, 2.0, 12.1], color="#5a5f64")], dormers=[]),
       facades=dict(back=holes((6.6, 1.0, 2.1, 1.35), (10.8, 1.0, 2.1, 1.35), (6.6, 1.0, 5.6, 1.35), (10.8, 1.0, 5.6, 1.35))), blank=["left", "right"], blocks=b, **bare())
    fir, tarp = "#4c7a54", "#2f3236"
    b = [slab(6.6, 18.7, -.1, 0, 0, 4.5, carb, pattern="timber_upright"), slab(-.2, 18.9, -.25, 10.6, 4.55, 4.75, tarp), slab(2.7, 3.7, -.04, 0, 1.9, 2.6, "#3a3f42"), slab(2.95, 3.25, -.06, -.04, 2.0, 2.35, "#b9bdba"), slab(3.6, 4.6, 5.0, 6.0, 4.75, 5.3, tarp)]
    L97 = ((4.2, 10.4), (4.2, 2.5))
    b += [on(((18.7, 0), (18.7, 2.4)), 0, 2.4, 0, 4.5, carb, out=.05, pattern="timber_upright")]
    b += [on(L97, s, s + .9, 3.5, 3.9, "#3f5f48", out=.04) for s in (2.6, 5.6)]
    sz("997017816", "Ciemnozielony budynek techniczny szpitala, ul. Szpitalna",
       "a low flat-roofed service building among the pines beside the hospital: dark green render almost without windows, a black roof "
       "edge, and dark corrugated sheet along its right part. Seen: the street side and the left end from Szpitalna, August 2024, over "
       "a fence and shrubs; where the green wall ends and the sheet begins is judged by eye, the other sides are guesses.",
       colors(fir, tarp, "#3a3f42", "#4a5a4c"), eave_m=4.5, plinth_m=.2, anchors=dict(front=[22.9926461, 53.8518062]),
       roof=dict(overhang_m=0, parts=[flat([0, 18.7, 0, 10.4], tarp, 4.55)], dormers=[]), blank=["left", "right"], facades=dict(back=holes((4.0, 1.4, 1.2, 1.2), (9.0, 1.4, 1.2, 1.2), (14.0, 1.4, 1.2, 1.2))), blocks=b, **bare())

    # --- Wojska Polskiego 40, September 2024: two gabled bodies in a row, the shop to the street.
    wp = street("ulica Wojska Polskiego", "2024-09")
    olive, gra, louv = "#a4966f", "#50555a", "#4a4a4c"
    S0, S1, X0 = ((4.0, 12.9), (4.0, 0)), ((0, 29.5), (0, 12.9)), ((0, 12.88), (4.0, 12.88))
    b = [wedge(4.0, 15.5, 0, 8.2, 5.0, 8.3, 12.4, olive), wedge(4.0, 15.5, 8.2, 13.0, 5.0, 12.4, 10.0, olive), wedge(4.0, 13.8, 13.0, 14.3, 5.0, 10.0, 9.35, olive), sheet(4.0, 15.5, 0, 8.2, 8.32, 12.42, gra, over=.0), sheet(4.0, 15.5, 8.2, 14.2, 12.42, 9.42, gra, over=.0), slab(3.9, 15.6, -.35, .02, 8.12, 8.3, gra), dict(shape="prism", rect_m=[0, 15.5, 12.9, 15.3], plan_m=[[0, 12.9], [15.5, 12.9], [15.5, 13.1], [13.3, 15.3], [0, 15.3]], from_m=5.0, to_m=9.3, color=olive, top=gra), slab(0, 12.65, 12.9, 29.5, 5.0, 10.4, olive), slab(4.6, 12.3, -.04, 0, .15, 3.0, "#5a5c5e")]
    b += [slab(4.7 + 1.08 * k, 5.7 + 1.08 * k, -.07, -.04, .3, 2.85, "#7f959c") for k in range(7)] + [slab(8.0, 9.9, -.1, -.07, .25, 2.4, "#6a6c6e"), slab(8.1, 8.92, -.13, -.1, .3, 2.35, "#8ea3aa"), slab(8.98, 9.8, -.13, -.1, .3, 2.35, "#8ea3aa")]
    b += [slab(4.7, 13.3, -.06, 0, 3.15, 4.35, "#4d4f52"), slab(12.45, 15.2, -.05, 0, 1.75, 3.1, "#4d4f52"), slab(10.75, 13.35, -.05, 0, 4.7, 6.45, louv)] + [slab(10.75, 13.35, -.08, -.05, 4.8 + .21 * k, 4.9 + .21 * k, "#5e5f62") for k in range(8)]
    b += pane(7.65, 5.8, 4.75, 6.4, louv, 3) + pane(14.1, 1.15, 3.9, 6.5, louv, 1) + [slab(3.75, 3.89, -.1, .05, .1, 8.1, "#3f4144"), slab(15.42, 15.57, -.1, .05, .1, 8.1, "#3f4144")]
    b += window_on(S0, 4.6, 3.6, 6.9, 8.3, louv, out=.05, across=5) + window_on(S0, 8.2, 1.7, 7.4, 9.1, louv, out=.05, across=2) + window_on(S0, 1.0, .8, 6.8, 8.0, louv, out=.05, across=1) + [on(S0, .1, 6.2, 3.55, 5.1, louv, out=.03), on(S0, .1, 12.8, 1.6, 2.6, louv, out=.03), on(S0, 0, 12.9, 5.75, 5.9, "#6f6750", out=.05)]
    b += window_on(S0, 4.0, 3.8, 3.7, 4.95, "#6a4038", out=.07, across=4) + [on(X0, 1.0, 2.1, 3.0, 10.2, louv, out=.03), on(X0, .6, 3.4, 3.3, 5.0, "#2f3336", out=.05)] + window_on(X0, 1.55, .8, 6.4, 7.0, "#d8d4c8", out=.07, across=1) + window_on(X0, 1.55, .8, 7.9, 8.6, "#d8d4c8", out=.07, across=1) + window_on(X0, 3.0, .8, 6.3, 7.2, louv, out=.05, across=1)
    b += [p for s in (3.0, 8.0, 13.0) for y in (1.2, 4.2, 7.2) for p in window_on(S1, s, 1.5, y, y + 1.3, louv, out=.05)] + [sheet(t, t + .9, 3.2, 4.6, 10.0, 10.7, "#8d9ba3", thick=.06, over=0) for t in (6.4, 11.8)]
    wp("245851907", "Oliwkowy budynek ze sklepem pod grafitowym dachem, ul. Wojska Polskiego 40",
       "a shop and workshop in olive-beige render, two bodies under graphite roofs standing gable to gable behind each other: to the "
       "street a glazed shop front, a plain dark panel over it, a long window with a louvred field beside it and a tall one at the "
       "corner; the side to the car park shows both gables with ribbons of windows and dark louvres, and a recessed panelled stair "
       "between them and the neighbour. Seen: the front and the car-park side from Wojska Polskiego, September 2024; signs, "
       "hoardings and company colours are left out; the right side and the back are guesses.",
       colors(olive, gra, louv, "#6f6750"), eave_m=5.0, plinth_m=.15, anchors=dict(front=[22.9745527, 53.8396809]),
       roof=dict(overhang_m=.35, parts=[flat([4.0, 15.5, 0, 13.0], gra, 5.05), gable([0, 12.7, 14.2, 29.6], 13.0, 10.3, gra, olive, "parallel", verge=.12)], dormers=[]),
       facades=dict(right=holes((4.0, 1.6, 1.2, 1.3, louv), (9.0, 1.6, 1.2, 1.3, louv)), back=holes((3.0, 1.6, 1.2, 1.3, louv), (9.0, 1.6, 1.2, 1.3, louv))), blank=["left"], blocks=b, **bare())

    # --- Jarzębinowa, October 2023.
    ja = street("ulica Jarzębinowa", "2023-10")
    conc, coal, tim = "#a39c92", "#34363a", "#5a4438"
    b = [slab(0, 16.2, -.05, 3.0, 2.95, 3.95, conc), slab(0, 1.05, -.03, 3.0, 0, 2.95, conc), slab(4.75, 6.3, -.03, 3.0, 0, 2.95, conc), slab(13.55, 14.0, -.03, .5, 0, 2.95, conc), slab(14.55, 15.0, -.03, .5, 0, 2.95, conc), slab(15.6, 16.2, -.03, 3.0, 0, 2.95, conc)]
    b += [slab(1.05, 4.75, .3, .4, 0, 2.95, conc)] + gate(2.9, 3.5, 2.55, "#4a4644", d=.3, pattern="timber") + [slab(6.3, 15.6, 1.96, 2.0, 0, 2.95, tim, pattern="timber_upright")] + pane(8.3, .55, 1.4, 2.4, coal, 1, d=1.96) + pane(11.6, .5, .3, 2.4, coal, 1, d=1.96) + pane(13.0, .7, .1, 2.5, "#7a3a34", 1, d=1.96) + [slab(9.6, 10.9, 1.9, 1.96, .05, 2.45, "#2c2826")]
    b += [slab(3.0, 5.3, .3, 3.2, 3.95, 5.5, "#3b3e42", pattern="timber_upright"), slab(8.9, 13.8, .3, 3.4, 3.95, 5.65, "#3b3e42", pattern="timber_upright"), sheet(2.9, 5.4, .2, 3.2, 5.5, 5.6, coal, over=.02), sheet(8.8, 13.9, .2, 3.4, 5.65, 5.75, coal, over=.02)]
    b += pane(4.2, 1.3, 4.02, 5.2, "#8a8d90", 2, d=.3) + pane(10.2, 1.4, 4.02, 5.25, "#8a8d90", 2, d=.3) + pane(12.5, 1.4, 4.02, 5.25, "#8a8d90", 2, d=.3) + [sheet(6.4, 7.2, 1.9, 2.8, 5.75, 6.55, "#8fa3ae", thick=.05, over=0)]
    ja("1107489448", "Nowy dom z surowego betonu pod czarnym dachem, ul. Jarzębinowa",
       "a new house of raw concrete and black sheet: a heavy concrete lintel runs the whole width over a garage and a deep porch lined "
       "with dark upright laths, slim concrete piers at its right end, above it a dark standing-seam roof with two flat-topped boxes of "
       "dormers. Seen: the front from Jarzębinowa, October 2023, still being finished behind a sheet hoarding, so the finish may have "
       "changed since; the sides and the back are guesses.",
       colors(conc, coal, "#8a8d90", conc, chimney="#2f3134"), eave_m=3.9, plinth_m=.1, anchors=dict(front=[22.9847476, 53.8365353]),
       annexes=[dict(rect_m=[-.3, 16.5, -.4, 3.0], height_m=.06, color="#8a867e", top="#8a867e")],
       roof=dict(overhang_m=.05, parts=[gable([0, 16.2, .1, 10.0], 8.1, 3.95, coal, conc, "parallel", verge=.03)], dormers=[]),
       facades=dict(right=holes((6.0, 2.0, .3, 2.3, coal), (5.0, 1.2, 4.6, 1.3, coal)), left=holes((3.6, 1.2, 1.2, 1.3, coal), (5.0, 1.2, 4.6, 1.3, coal)), back=holes((3.0, 2.4, .2, 2.4, coal), (8.0, 2.4, .2, 2.4, coal), (13.0, 1.6, .9, 1.6, coal))), blocks=b, **bare(chimneys=[dict(t_m=8.0, d_m=5.3, top_m=8.9, size_m=[.35, .35]), dict(t_m=12.6, d_m=5.4, top_m=9.0, size_m=[.35, .35])]))
    sun, milk, choc, tan2 = "#d9b05e", "#e8dfc6", "#6d4a42", "#8a5a42"
    b = [slab(-.02, 31.32, -.04, 0, 0, 1.2, "#5a3c36", pattern="brick"), slab(4.0, 11.1, -.9, 0, 0, 9.6, sun), slab(20.4, 27.6, -.9, 0, 0, 9.6, sun), slab(3.98, 11.12, -.94, -.9, 0, 1.2, "#5a3c36", pattern="brick"), slab(20.38, 27.62, -.94, -.9, 0, 1.2, "#5a3c36", pattern="brick")]
    b += [slab(0, 31.3, -.03, 14.7, 8.9, 9.05, milk)] + [face(((0, d), (31.3, d)), pts, milk, out=.03) for d, pts in ((-.9, [(4.0, 9.2), (11.1, 9.2), (7.55, 12.4)]), (-.9, [(20.4, 9.2), (27.6, 9.2), (24.0, 12.4)]), (0, [(12.0, 9.0), (19.5, 9.0), (15.75, 11.6)]))]
    b += [slab(t - .22, t + .22, -1.25, 0, 0, 9.3, milk) for t in (3.85, 11.25, 20.25, 27.75)] + [slab(t - .14, t + .14, -2.05, -1.8, 0, 9.0, milk) for t in (7.55, 24.0)] + [slab(15.6, 15.9, -1.3, -1.05, 0, 9.0, milk)]
    for y in (1.55, 4.3, 7.05):
        for t0, t1, d in ((.3, 3.6, 0), (4.1, 11.0, -.9), (11.5, 20.0, 0), (20.5, 27.5, -.9), (28.0, 31.0, 0)):
            if y > 7 and t0 in (.3, 28.0):
                continue
            b += [slab(t0, t1, d - 1.2, d, y - .18, y, "#cfc6b0")] + [slab(t0, t1, d - 1.2, d - 1.15, y + h_, y + h_ + .07, tan2) for h_ in (.12, .9)] + [slab(t0 + (t1 - t0) * k / round((t1 - t0) / .28) - .03, t0 + (t1 - t0) * k / round((t1 - t0) / .28) + .03, d - 1.2, d - 1.16, y, y + .9, tan2) for k in range(round((t1 - t0) / .28) + 1)]
        for t, w, n, d, door_ in ((1.7, 2.3, 3, 0, 1), (5.5, 1.3, 2, -.9, 0), (9.2, 2.2, 3, -.9, 1), (13.6, 2.3, 3, 0, 1), (17.8, 2.3, 3, 0, 1), (22.3, 2.2, 3, -.9, 1), (26.0, 1.3, 2, -.9, 0), (29.6, 2.2, 3, 0, 1)):
            if y > 7 and t in (1.7, 29.6):
                b += pane(t, 1.5, y + .7, y + 1.6, "#dfe2e6", 2, d=d)
                continue
            b += pane(t, w, y + (.05 if door_ else .75), y + 2.15, "#dfe2e6", n, d=d)
    b += pane(7.55, .9, 9.9, 10.6, "#dfe2e6", 1, d=-.93) + pane(24.0, .9, 9.9, 10.6, "#dfe2e6", 1, d=-.93)
    ja("237779642", "Żółty blok ze szczytami i drewnianymi barierkami, ul. Jarzębinowa 2A",
       "a block of flats of three storeys and an attic: deep yellow walls between cream piers, two broad bays standing forward under "
       "cream gables and a lower gable between them, balconies along every floor with rust-brown barred railings, a foot of dark brick, "
       "a roof of brown tiles. Seen: the front from Jarzębinowa, October 2023, behind the scaffolding of a renovation, so the colours "
       "may be a shade different today; the ends and the back are guesses.",
       colors(sun, choc, "#dfe2e6", "#5a3c36", chimney="#a5604a"), eave_m=9.0, plinth_m=1.1, anchors=dict(front=[22.9856168, 53.8366175]),
       roof=dict(overhang_m=.45, parts=[gable([0, 31.3, 0, 14.6], 13.2, 9.0, choc, milk, "parallel", verge=.3), gable([4.0, 11.1, -.9, 7.0], 12.7, 9.3, choc, milk, verge=[.6, 0]), gable([20.4, 27.6, -.9, 7.0], 12.7, 9.3, choc, milk, verge=[.6, 0]), gable([12.0, 19.5, 0, 6.5], 11.8, 9.1, choc, milk, verge=[.6, 0])], dormers=[]),
       facades=dict(back=holes(*((a, 1.4, y, 1.4) for a in (3.0, 7.5, 12.0, 19.0, 23.5, 28.0) for y in (2.3, 5.0, 7.2))), left=holes(*((a, 1.2, y, 1.4) for a in (4.0, 10.0) for y in (2.3, 5.0))), right=holes(*((a, 1.2, y, 1.4) for a in (4.0, 10.0) for y in (2.3, 5.0)))), blocks=b, **bare(chimneys=[dict(t_m=12.6, d_m=6.4, top_m=14.2), dict(t_m=19.6, d_m=6.4, top_m=14.0)]))
    chalkg = "#cbc6ba"
    b = [slab(-.12, 12.52, -.1, 5.6, 4.2, 4.32, "#8a7468"), slab(0, 12.4, -.03, 0, 0, .3, "#a59f92"), slab(4.2, 5.6, -.015, 0, 1.6, 2.4, "#c2bcae"), slab(6.2, 6.5, 2.0, 2.3, 4.3, 5.0, "#a5a29a")]
    ja("237779657", "Ślepy garaż w podwórzu, ul. Jarzębinowa 14",
       "a long garage across the end of a yard: one blind wall of plain whitish render to the street, a hair crack over it, a flat roof "
       "with a brown edge. Seen: this wall from Jarzębinowa, October 2023; the gates are on a side not seen and guessed.",
       colors(chalkg, "#8a8680", "#6a5a50", "#a59f92"), eave_m=4.2, plinth_m=.1, anchors=dict(front=[22.9843139, 53.8369205]),
       roof=dict(overhang_m=0, parts=[flat([0, 12.4, 0, 5.5], "#8a8680", 4.33)], dormers=[]), blank=["left", "right"], facades=dict(back=dict(doors=[dict(t_m=a, width_m=2.5, height_m=2.3, color="#6a5a50") for a in (2.2, 6.2, 10.2)])), blocks=b, **bare())

    # --- The corner of Dąbrowskiej and Nowomiejska, August 2024.
    da = street("ulica Marii Dąbrowskiej", "2024-08")
    khaki, green5, nut = "#a9a478", "#3f5647", "#5f4236"
    b = [slab(2.6, 7.6, -.02, 3.6, 2.9, 4.75, khaki), sheet(2.4, 5.1, -.3, 3.6, 4.72, 5.35, green5, "t", over=0, thick=.13), sheet(5.1, 7.8, -.3, 3.6, 5.35, 4.72, green5, "t", over=0, thick=.13), wedge(2.6, 5.1, -.02, .1, 4.7, 4.75, 5.3, khaki, "t"), wedge(5.1, 7.6, -.02, .1, 4.7, 5.3, 4.75, khaki, "t")]
    b += pane(6.0, 1.05, 3.2, 4.4, nut, 2, d=-.02) + pane(5.2, .7, 1.0, 2.1, nut, 1) + hood(9.7, 11.5, .35, 2.4, 3.4, 4.5, khaki, green5, 5.25) + pane(10.6, 1.05, 3.45, 4.45, nut, 2, d=.35)
    b += [slab(8.3, 8.42, -.08, 0, .2, 2.95, "#4a3f3a"), slab(-1.0, 14.6, -3.6, -3.3, -.6, .35, "#a59d92", pattern="brick")]
    b += foliage([[8.7, 11.9, 0, 2.4]], d=-1.7, size=.75, colors=("#5a3440", "#6a404a", "#4e2e38", "#63394a"))
    R5 = ((13.8, 0), (13.8, 5.4))
    b += [on(R5, .02, 5.35, .1, 3.0, "#d6d1bd", out=.03)] + window_on(R5, 2.7, .7, 3.5, 4.3, nut, out=.05, across=1)
    da("440236477", "Oliwkowy dom z lukarną ścienną, ul. Dąbrowskiej przy Nowomiejskiej",
       "a narrow house close to the road in olive-green render under dark green tiles: its left part rises to a second storey under a "
       "flat arch of a gable, the right part has a small gabled dormer with an open window, the end wall is pale; a purple-leaved shrub "
       "and a low wall of split blocks before it. Seen: the front and the right end from Dąbrowskiej, August 2024, the left end behind "
       "a spruce; the back is a guess.",
       colors(khaki, green5, nut, "#8a8670", gable="#d6d1bd", chimney="#8a5044"), eave_m=2.95, plinth_m=.3, anchors=dict(front=[22.9714049, 53.8500416]),
       roof=dict(overhang_m=.3, parts=[gable([0, 13.8, 0, 5.4], 5.45, 3.0, green5, "#d6d1bd", "parallel", verge=.12)], dormers=[]), blank=["left", "right"], facades=dict(back=holes((3.5, 1.1, 1.1, 1.3, nut), (9.5, 1.1, 1.1, 1.3, nut))), blocks=b, **bare(chimneys=[dict(t_m=12.6, d_m=2.9, top_m=6.5, size_m=[.6, .6])]))
    cedar = "#74463a"
    b = [slab(-.05, 6.05, -.04, 0, .9, 1.0, "#5a3830"), slab(-.05, 6.05, -.04, 0, 1.9, 2.0, "#5a3830")]
    b += [p for k in range(6) for p in [slab(-7.0 + 2.6 * k, -6.85 + 2.6 * k, -3.45, -3.25, 0, 1.75, "#8f8a82"), slab(-6.85 + 2.6 * k, -4.4 + 2.6 * k, -3.38, -3.32, 0, .5, "#9a958c", pattern="brick"), slab(-6.85 + 2.6 * k, -4.4 + 2.6 * k, -3.38, -3.32, 1.35, 1.7, "#9a958c")] + [slab(-6.75 + 2.6 * k + .24 * j, -6.62 + 2.6 * k + .24 * j, -3.37, -3.33, .5, 1.35, "#9a958c") for j in range(10)]]
    da("440237539", "Ogrodowa altana z brązowych desek, ul. Dąbrowskiej przy Nowomiejskiej",
       "a garden pavilion behind a fence of cast concrete slabs with open ovals: walls of upright red-brown boards and a low hipped roof "
       "of graphite sheet. Seen: its top half over the fence from Dąbrowskiej, August 2024; the openings are guesses.",
       colors(cedar, "#575c62", "#3f3230"), walls="timber_upright", eave_m=2.4, plinth_m=.1, anchors=dict(front=[22.9716208, 53.8501618]),
       annexes=[dict(rect_m=[6.02, 9.1, 8.5, 13.6], height_m=.05, color="#8f9270", top="#8f9270")],
       roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=3.5, eave_m=2.45, rect_m=[0, 6.0, 0, 13.6], color="#575c62")], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    block5, holey = "#a39683", "#3f3832"
    Rb = ((4.1, 0), (4.1, 9.7))
    b = [on(Rb, 5.0, 9.6, 0, 2.55, "#bdb6a8", out=.05, pattern="brick"), on(Rb, 3.9, 4.9, 2.3, 2.75, block5, out=.02, pattern="brick"), on(Rb, 0, 2.6, 2.4, 3.05, block5, out=.02, pattern="brick")]
    b += [on(Rb, s, s + .28, y, y + .13, holey, out=.075 if s > 5 else .045) for s, y in ((.6, 1.5), (1.4, 1.1), (1.5, 2.0), (2.3, .7), (2.4, 1.4), (3.0, 1.9), (3.2, 1.0), (1.0, .5), (3.7, .6), (6.0, 2.2), (8.7, 2.2), (9.1, 2.2))]
    b += [slab(-.1, 4.5, 4.9, 10.0, 2.66, 2.78, "#4a4644"), slab(.2, 4.0, 9.7, 12.4, 0, 1.9, "#6a5f54", pattern="timber"), sheet(.0, 4.2, 9.6, 12.6, 2.6, 1.9, "#5a5550", over=.1)] + [slab(t, t + .3, 5.0, 9.9, 2.78, 2.84, "#6a6662") for t in (0, .8, 1.6, 2.4, 3.2, 4.0)]
    da("1106005718", "Nieotynkowana szopa ze starych pustaków, ul. Dąbrowskiej",
       "a shed of bare concrete blocks in two shades beside the road, its top course broken and holes knocked through, one half under old "
       "corrugated sheet, a lean-to of grey boards at its end. Seen: the long side and the right corner from Dąbrowskiej, August 2024; "
       "the other sides are guesses.",
       colors(block5, "#5a5550", holey), walls="brick", eave_m=2.6, plinth_m=.02, anchors=dict(front=[22.9713921, 53.8502472]),
       roof=dict(overhang_m=0, parts=[flat([0, 4.1, 0, 9.7], "#5a5550", 2.62)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Nadrzeczna 73, the low front part, August 2024 and October 2023.
    na = street("ulica Nadrzeczna", "2024-08")
    dove, chest = "#a5a2ac", "#5f3a30"
    Rn = ((5.6, 0), (5.6, 11.3))
    b = [wedge(0, 5.6, 0, 18.4, 2.6, 3.85, 3.0, dove, "t"), sheet(0, 5.6, 0, 18.4, 3.87, 3.02, "#8a7470", "t", over=.18, thick=.12)]
    b += [on(Rn, 1.5, 2.6, .1, 2.45, chest, out=.05), on(Rn, 1.6, 2.5, .2, 2.35, "#4a5558", out=.08), on(Rn, 2.03, 2.07, .2, 2.35, chest, out=.1)] + window_on(Rn, 4.9, 1.0, 1.0, 2.35, chest, out=.05, across=1) + window_on(Rn, 9.6, 1.1, 1.0, 2.3, chest, out=.05) + [on(Rn, 7.2, 8.1, .1, 2.35, chest, out=.05), on(Rn, 6.4, 6.6, 0, 2.7, "#8a7a70", out=.06)]
    b += [sheet(5.6, 7.3, 6.2, 17.5, 2.75, 2.3, "#9aa0a2", "t", over=.1, thick=.06)] + [slab(7.15, 7.25, d, d + .1, 0, 2.3, chest) for d in (6.4, 9.0, 11.6, 14.4, 17.2)] + [slab(1.4, 2.3, 7.2, 7.9, 3.5, 4.9, "#9c5a48", pattern="brick")]
    na("440237239", "Niska przednia część domu pod spadzistym dachem, ul. Nadrzeczna 73",
       "the low front part of no. 73 standing end-on to the road before the tall house of white blocks: dove-grey render, the end wall "
       "blind under a roof of one slope, along the yard brown doors and windows and an open lean-to on thin posts. Seen: the end and "
       "the yard side from Nadrzeczna, August 2024 and October 2023; the left side is built against the tall house, the back is a guess.",
       colors(dove, "#8a7470", chest, "#8f8b92"), eave_m=2.6, plinth_m=.1, anchors=dict(front=[22.9755513, 53.8508779]),
       annexes=[dict(rect_m=[5.65, 7.7, 11.0, 18.8], height_m=.1, color="#a8a296", top="#a8a296")],
       roof=dict(overhang_m=0, parts=[flat([0, 5.6, 0, 18.4], "#8a7470", 2.62)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Zarzecze, August 2024.
    za = street("ulica Zarzecze", "2024-08")
    emer, white7 = "#26604c", "#dfe2de"
    b = [slab(1.0, 2.0, -.05, 0, .05, 2.2, white7), slab(1.1, 1.9, -.08, 0, .1, 2.1, "#c9cecb")] + [slab(.12 + .3 * k, .17 + .3 * k, -.03, 0, 0, 2.6, "#1f5140") for k in range(32) if not .85 < .12 + .3 * k < 2.1]
    za("1076845150", "Zielony blaszany garaż w ogrodzie, ul. Zarzecze",
       "a garage of dark green corrugated sheet among garden spruces, its low gable to the road with a white door at the left. Seen: this "
       "side over a hedge from Zarzecze, August 2024; the other sides are guesses.",
       colors(emer, "#1f5140", white7, "#8a8a84", gable=emer), walls="timber_upright", eave_m=2.65, plinth_m=.02, anchors=dict(front=[22.9820980, 53.8525171]),
       roof=dict(overhang_m=.15, parts=[gable([0, 9.5, 0, 4.1], 3.6, 2.65, "#1f5140", emer, pattern="timber_upright")], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    return unlined(out)
