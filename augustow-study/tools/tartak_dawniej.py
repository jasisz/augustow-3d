"""The sawmill in Lipowiec between the wars, as six photographs in the Muzeum Ziemi Augustowskiej show it.

Plan: the works drawn on the aerial photographs of 26 October 1944 and fitted to the ground photographs
(scratch puzzle 14, rounds 1 and 2), tied to the foot of the brick chimney measured on the orthophotos of
2012-2020. Read from the museum's own account: built by the Germans in 1916 (a boiler house with a chimney,
a hall for the frame saws), bought by the town on 21 December 1918. Every height is read from the
photographs against a man or a door, so it is an estimate; corners are good to some 5 m.
"""

from math import hypot

O, KX, KY = (22.981364, 53.842906), 65660, 111132
BOARDS, DARK, BRICK, PALE, SHEET, TAR = "#8b7c68", "#5e5245", "#9a5d44", "#e2dccd", "#6d6a64", "#3f3b37"

EVIDENCE = ("Plan from the aerial photographs of 26 October 1944, fitted to six interwar photographs of the works "
            "(Muzeum Ziemi Augustowskiej; looked at, not copied) and tied to the foot of the chimney measured on the orthophotos of 2012-2020. ")


def lonlat(x, y):
    return (O[0] + x / KX, O[1] + y / KY)


def frame(corners):
    """Centre, facing, width and depth of a rectangle given by four corners; the front is the first edge."""
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = corners
    mx, my = (ax + bx + cx + dx) / 4, (ay + by + cy + dy) / 4
    width, depth = hypot(bx - ax, by - ay), hypot(cx - bx, cy - by)
    fx, fy = (ax + bx) / 2 - mx, (ay + by) / 2 - my
    n = hypot(fx, fy)
    return lonlat(mx, my), (fx / n, fy / n), width, depth


def turned(corners):
    """The same rectangle with its front on the next edge, for a front on the long side."""
    return corners[1:] + corners[:1]


def shed(w, d, eave, ridge, wall, roof, pattern="timber_upright", doors=1):
    return dict(colors=dict(wall=wall, roof=roof, trim="#d8d0bf", glass="#3d4448", sheet=roof, plinth="#6f6a60", base=wall,
                            door="#3e342a", frame="#d8d0bf", accent=wall, rail="#2f2d2b"),
                bodies=[dict(rect_m=[0, w, 0, d], height_m=eave, pattern=pattern)],
                roofs=[dict(rect_m=[0, w, 0, d], kind="gable", ridge="perpendicular", eave_m=eave, ridge_m=ridge, overhang_m=.5, color=roof)],
                stacks=[dict(side="front", kind="door", at_m=w * (k + 1) / (doors + 1), width_m=3.2, height_m=min(3.4, eave - .3), sill_m=0)
                        for k in range(doors)])


def boiler_house():
    """B: brick, under a segmental barrel with two glazed lanterns on its crown; tall arched windows between piers."""
    corners = turned([[3738.88, 1295.06], [3758.69, 1257.0], [3789.33, 1272.95], [3769.53, 1311.01]])
    at, face, w, d = frame(corners)
    eave, crown = 6.1, 9.3
    lanterns = [[d * .18, d * .44], [d * .56, d * .82]]
    bodies = [dict(rect_m=[0, w, 0, d], height_m=eave, pattern="brick")]
    bodies += [dict(rect_m=[w / 2 - 1.7, w / 2 + 1.7, a, b], height_m=crown + 1.2, pattern="timber_upright", color=BOARDS) for a, b in lanterns]
    roofs = [dict(rect_m=[0, w, 0, d], kind="barrel", ridge="perpendicular", eave_m=eave, ridge_m=crown, overhang_m=.4, color=SHEET)]
    roofs += [dict(rect_m=[w / 2 - 1.7, w / 2 + 1.7, a, b], kind="gable", ridge="perpendicular", eave_m=crown + 1.2, ridge_m=crown + 2.1,
                   overhang_m=.3, color=SHEET) for a, b in lanterns]
    tall = dict(sill_m=1.3, height_m=3.6, width_m=1.6, arched=True)
    stacks = [dict(side=s, kind="window", at_m=d * (k + .5) / 8, levels=[0], **tall) for s in ("left", "right") for k in range(8)]
    stacks += [dict(side="front", kind="window", at_m=w * k / 6, levels=[0], **tall) for k in (1, 2, 4, 5)]
    stacks += [dict(side="front", kind="door", at_m=w / 2, width_m=3.6, height_m=4.2, sill_m=0)]
    stacks += [dict(side="front", kind="window", at_m=w / 2, sill_m=eave + .3, height_m=1.6, width_m=4.5, arched=True, wall_m=eave + 1)]
    params = dict(colors=dict(wall=BRICK, roof=SHEET, trim="#e6dfcf", glass="#3d4448", sheet=SHEET, plinth="#6f6a60", base=BRICK,
                              door="#3e342a", frame="#e6dfcf", accent="#e6dfcf", rail="#2f2d2b"),
                  bodies=bodies, roofs=roofs, stacks=stacks)
    return 800, "Tartak na Lipowcu, kotłownia i maszynownia (1916)", at, face, w, d, params, "medium"


def saw_hall():
    """H: the frame-saw hall of light horizontal boards under a broad low barrel with a gabled monitor along its crown."""
    corners = ([[3677.84, 1263.53], [3689.69, 1240.76], [3747.71, 1270.96], [3735.86, 1293.73]])
    at, face, w, d = frame(corners)
    eave, crown = 3.4, 6.0
    params = shed(w, d, eave, crown, "#a8977c", SHEET, pattern="timber")
    params["roofs"] = [dict(rect_m=[0, w, 0, d], kind="barrel", ridge="perpendicular", eave_m=eave, ridge_m=crown, overhang_m=.5, color=SHEET),
                       dict(rect_m=[w / 2 - 2.2, w / 2 + 2.2, 3, d - 3], kind="gable", ridge="perpendicular", eave_m=crown + 1.1, ridge_m=crown + 2.0,
                            overhang_m=.4, color=SHEET)]
    params["bodies"].append(dict(rect_m=[w / 2 - 2.2, w / 2 + 2.2, 3, d - 3], height_m=crown + 1.1, pattern="timber_upright", color=DARK))
    params["stacks"] += [dict(side=s, kind="window", at_m=d * (k + .5) / 10, levels=[0], sill_m=1.4, height_m=1.2, width_m=1.6)
                         for s in ("left", "right") for k in range(10)]
    return 801, "Tartak na Lipowcu, hala traków (1916)", at, face, w, d, params, "medium"


def water_tower():
    """W: a plastered round shaft carrying a projecting round tank under a shallow cone with a small vent and finial."""
    at, face = lonlat(3733.37, 1331.77), (0.0, -1.0)
    shaft, tank = 3.6, 6.1
    params = dict(colors=dict(wall=PALE, roof=SHEET, trim=PALE, glass="#3d4448", sheet=SHEET, plinth="#a39d90", base=PALE,
                              door="#3e342a", frame=PALE, accent=PALE, rail="#2f2d2b"),
                  bodies=[dict(rect_m=[0, 6.2, 0, 6.2], height_m=.3)],
                  caps=[dict(kind="chimney", t_m=3.1, d_m=3.1, base_m=.2, width_m=shaft + .4, top_m=shaft, height_m=17.2, color=PALE,
                             rings_m=[.8]),
                        dict(kind="chimney", t_m=3.1, d_m=3.1, base_m=17.3, width_m=tank, top_m=tank, height_m=4.5, color=PALE, rings_m=[.3, 4.2]),
                        dict(kind="spire", t_m=3.1, d_m=3.1, base_m=21.8, width_m=tank, height_m=2.6, top_m=.6, octagon=True, overhang_m=.35,
                             color=SHEET, finial=dict(height_m=1.0, color=SHEET, radius_m=.06))])
    return 802, "Tartak na Lipowcu, wieża ciśnień", at, face, 6.2, 6.2, params, "low"


def timber_tower():
    """T: a braced timber tower tapering from a broad foot to a narrow head under a low cap, like the cooling towers of the time."""
    corners = [[3777.97, 1255.41], [3784.43, 1242.99], [3795.07, 1248.53], [3788.61, 1260.95]]
    at, face, w, d = frame(corners)
    params = shed(w, d, 1.2, 1.4, DARK, TAR)
    params["roofs"] = []
    params["caps"] = [dict(kind="spire", t_m=w / 2, d_m=d / 2, base_m=1.2, width_m=min(w, d) * .8, height_m=17.5, top_m=6.4, color=BOARDS),
                      dict(kind="spire", t_m=w / 2, d_m=d / 2, base_m=18.7, width_m=6.8, height_m=2.2, top_m=.4, overhang_m=.3, color=TAR)]
    return 803, "Tartak na Lipowcu, drewniana wieża", at, face, w, d, params, "medium"


SIDES = ("front", "back", "left", "right")

SHEDS = (  # number, name, corners, eaves, ridge, colour of the boards, confidence
    (804, "szopa suszarni", [[3609.21, 1220.2], [3613.37, 1212.22], [3646.71, 1229.57], [3642.55, 1237.55]], 3.3, 4.5, BOARDS, "medium"),
    (805, "długi warsztat", [[3775.8, 1225.44], [3805.32, 1168.71], [3812.63, 1172.52], [3783.11, 1229.24]], 4.9, 7.4, DARK, "low"),
    (806, "wiata sortowni", [[3740.84, 1266.87], [3748.68, 1251.79], [3753.56, 1254.33], [3745.71, 1269.41]], 3.6, 4.9, BOARDS, "low"),
    (807, "wiata sortowni", [[3752.31, 1257.17], [3756.46, 1249.19], [3760.9, 1251.5], [3756.74, 1259.48]], 3.6, 5.4, BOARDS, "low"),
    (808, "wiata sortowni", [[3756.46, 1249.19], [3758.4, 1245.46], [3762.84, 1247.77], [3760.9, 1251.5]], 3.7, 5.25, BOARDS, "low"),
    (809, "szopa przy wieży", [[3768.29, 1250.94], [3778.91, 1230.54], [3787.33, 1234.93], [3776.71, 1255.33]], 4.9, 7.5, DARK, "low"),
    (810, "szopa", [[3633.62, 1186.95], [3639.16, 1176.31], [3669.32, 1192.0], [3663.78, 1202.65]], 4.0, 5.4, DARK, "low"),
    (811, "wiata", [[3753.94, 1380.33], [3783.48, 1323.56], [3793.24, 1328.64], [3763.69, 1385.41]], 3.4, 4.4, DARK, "low"),
)


def houses(ghost):
    """The interwar works, as ghost entries; the chimney and the northern hall stay from dawny.sawmill()."""
    out = []
    for number, name, at, face, w, d, params, sure in (boiler_house(), saw_hall(), water_tower(), timber_tower()):
        out.append(ghost(number, name, at, face, w, d, params, EVIDENCE + f"Confidence in the plan: {sure}."))
    for number, name, corners, eave, ridge, wall, sure in SHEDS:
        at, face, w, d = frame(corners)
        if w > d:                                   # gable to the yard on the short side
            at, face, w, d = frame(turned(corners))
        out.append(ghost(number, f"Tartak na Lipowcu, {name}", at, face, w, d, shed(w, d, eave, ridge, wall, TAR),
                         EVIDENCE + f"Confidence in the plan: {sure}."))
    return out


def yard_m():
    """The works yard of sand, tracks and stacks of boards: no trees grow inside it."""
    from shapely.geometry import MultiPoint
    points = [p for _, _, corners, *_ in SHEDS for p in corners]
    points += [[3738.88, 1295.06], [3758.69, 1257.0], [3789.33, 1272.95], [3769.53, 1311.01], [3677.84, 1263.53], [3747.71, 1270.96],
               [3733.37, 1331.77], [3779.3, 1305.6], [3795.07, 1248.53]]
    ring = MultiPoint(points).convex_hull.buffer(18, resolution=3).exterior.coords
    return [(round(x, 1), round(y, 1)) for x, y in list(ring)[:-1]]


def yard():
    return [lonlat(x, y) for x, y in yard_m()]
