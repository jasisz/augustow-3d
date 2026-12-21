"""The bank of the Netta below the Mostowa bridge between the wars, read off a postcard "Augustów. Widok ogólny" taken from the bridge.

Low timber barns, sheds and whitewashed cottages stood on the wet meadow and in the yards between the river and the backs of
Kilińskiego and Mostowa; none of them survives. Their places and sizes come from the perspective of the postcard, fitted to the
two towers of the basilica and the roofs that still stand (scratch puzzle 19), so each is good to some 10-25 m along the line
of sight and a metre or so in height. The postcard is in a private collection: looked at, not copied, and not shown.
"""

from math import hypot

O, KX, KY = (22.981364, 53.842906), 65660, 111132

LIME, TIMBER, PALE_TIMBER = "#e4ded0", "#5d4f41", "#8b7b66"
THATCH, SHINGLE, SHEET = "#7b705c", "#5f5951", "#8e8b84"

# id -> (name, wall, roof); the ids are the puzzle's, left to right in the picture
KINDS = {
    "A2": ("Szopa nad Nettą", TIMBER, THATCH), "A3": ("Stodoła nad Nettą", TIMBER, SHINGLE), "A5": ("Bielona szopa nad Nettą", LIME, THATCH),
    "A6": ("Szopa na tyczki nad Nettą", PALE_TIMBER, SHINGLE), "A7": ("Bielona chata nad Nettą", LIME, THATCH),
    "A8": ("Komórka nad Nettą", TIMBER, SHINGLE), "A9": ("Bielona chata nad Nettą", LIME, THATCH), "A10": ("Szopa z wrotami nad Nettą", TIMBER, SHINGLE),
    "A11": ("Bielona chata nad Nettą", LIME, THATCH), "A12": ("Bielona komora nad Nettą", LIME, THATCH),
    "A13": ("Stodoła szczytem do rzeki", TIMBER, SHINGLE), "A16": ("Stodoła szczytem do rzeki", PALE_TIMBER, SHINGLE),
    "B4": ("Dom drewniany za Nettą", TIMBER, SHINGLE), "B6": ("Szopa w podwórzu", TIMBER, SHINGLE), "B7": ("Dom drewniany w podwórzu", TIMBER, SHINGLE),
    "B8": ("Komórka w podwórzu", TIMBER, SHINGLE), "R2": ("Dom drewniany, ul. Mostowa", TIMBER, SHINGLE),
    "R3": ("Dom drewniany z okiennicami, ul. Mostowa", "#6a5444", SHINGLE), "R4": ("Dom z wystawką, ul. Mostowa", PALE_TIMBER, SHEET),
}
EVIDENCE = ("Seen on an interwar postcard of the town from the Mostowa bridge (private collection; looked at, not copied): {what}. "
            "Place and size worked out from the perspective of the postcard, fitted to the towers of the basilica; good to 10-25 m in depth. ")


def lonlat(x, y):
    return (O[0] + x / KX, O[1] + y / KY)


def entry(house):
    """Centre, facing, width across the ridge, length along it."""
    (ax, ay), (bx, by) = house["ridge_endpoints_m"]
    ux, uy = bx - ax, by - ay
    n = hypot(ux, uy) or 1
    ux, uy = ux / n, uy / n
    corners = house["corners_m"]
    along = [x * ux + y * uy for x, y in corners]
    across = [-x * uy + y * ux for x, y in corners]
    length, width = max(along) - min(along), max(across) - min(across)
    return lonlat(*house["centre_m"]), (ux, uy), max(width, 2.5), max(length, 2.5)


def params(width, length, eave, ridge, wall, roof, lean):
    timber = wall != LIME
    if lean:                                      # a lean-to: one slope only, drawn as a very flat gable
        ridge = eave + .6
    return dict(colors=dict(wall=wall, roof=roof, trim="#d9d2c2", glass="#3d4448", sheet=roof, plinth="#6f6a60", base=wall,
                            door="#3e342a", frame="#d9d2c2", accent=wall, rail="#2f2d2b"),
                bodies=[dict(rect_m=[0, width, 0, length], height_m=eave, **(dict(pattern="timber_upright") if timber else {}))],
                roofs=[dict(rect_m=[0, width, 0, length], kind="gable", ridge="perpendicular", eave_m=eave, ridge_m=max(ridge, eave + .5),
                            overhang_m=.45, color=roof)],
                stacks=[dict(side="left", kind="window", at_m=length * k / 3, levels=[0], sill_m=.8, height_m=.8, width_m=.7)
                        for k in (1, 2)] if wall == LIME or width > 6 and eave > 2.7 else [])


# id, centre, corners, ridge ends (metres east and north of the basilica point), eaves, ridge, roof, what is seen
HOUSES = (
    ("A2", [255.41, 413.65], [[255.34, 410.67], [252.47, 413.16], [255.49, 416.63], [258.36, 414.14]], [[256.85, 412.4], [253.98, 414.9]], 3.0, 5.6, "gable", "Short streaked roof at barn left. Could continue A3 at a lower pitch; rough thatch or weathered shingle, two pale battens"),
    ("A3", [251.6, 425.05], [[253.6, 419.5], [245.75, 425.86], [249.59, 430.6], [257.44, 424.24]], [[255.52, 421.87], [247.67, 428.23]], 3.5, 6.0, "gable", "Long dark barn with overhang, slight view of its right end; thatch favoured by coarse vertical streaks and thick eaves. shingle possible"),
    ("A5", [242.01, 418.12], [[242.09, 414.47], [238.39, 417.69], [241.94, 421.76], [245.63, 418.55]], [[243.86, 416.51], [240.16, 419.72]], 2.0, 4.8, "gable", "Pale strip of wall in gap with steep dark roof; ragged thatch likely. bright patch behind treated separately"),
    ("A6", [243.17, 433.94], [[243.83, 430.9], [240.1, 433.41], [242.51, 436.98], [246.24, 434.46]], [[243.83, 430.9], [240.1, 433.41]], 4.3, 5.4, "lean-to", "Tall dark waterside shed or freestanding rack with poles leaning against it; weathered plank or shingle cap. pitch uncertain"),
    ("A7", [230.58, 413.49], [[231.52, 408.83], [225.85, 413.11], [229.64, 418.14], [235.31, 413.86]], [[233.41, 411.35], [227.74, 415.62]], 2.2, 5.4, "gable", "Low white cottage, two dark openings and sapling in front; dark rough thatch likely, shingle alternative"),
    ("A8", [229.66, 426.07], [[229.67, 422.84], [226.49, 425.42], [229.64, 429.3], [232.82, 426.72]], [[231.25, 424.78], [228.06, 427.36]], 2.3, 5.0, "gable", "Dark interval between pale fronts. Could be a gate and contiguous roof; dark thatch or shingle, division uncertain"),
    ("B4", [209.6, 393.22], [[211.37, 388.52], [204.57, 393.11], [207.82, 397.92], [214.62, 393.33]], [[212.99, 390.93], [206.2, 395.51]], 3.1, 5.6, "gable", "Low dull ridge behind A9. Could be part of A9; dull shingle or sheet, weak"),
    ("A9", [222.38, 422.49], [[222.48, 417.78], [217.69, 422.75], [222.29, 427.19], [227.08, 422.23]], [[224.78, 420.0], [219.99, 424.97]], 1.9, 4.9, "gable", "Single dark window, white front and much darker right return; heavy striated roof, likely thatch"),
    ("A10", [214.89, 423.65], [[215.06, 420.21], [211.52, 422.98], [214.72, 427.08], [218.27, 424.31]], [[216.67, 422.26], [213.12, 425.03]], 3.5, 5.2, "gable", "Dark shed or high gateway beside one-window house. Tree masks right half; shallow board or shingle roof. could be a fence cap"),
    ("B6", [196.49, 396.0], [[196.36, 392.81], [193.49, 394.9], [196.61, 399.18], [199.48, 397.1]], [[197.92, 394.95], [195.05, 397.04]], 3.6, 5.9, "gable", "Small bright gridded roof behind white range; visible seams suggest sheet, wood shakes possible"),
    ("A11", [211.69, 428.63], [[212.61, 424.63], [207.6, 428.27], [210.77, 432.64], [215.79, 429.0]], [[214.2, 426.81], [209.18, 430.46]], 2.0, 4.1, "gable", "White low range behind rails. Two dark windows and narrow central doorway; even matte slope, shingle or weathered sheet"),
    ("B7", [190.64, 401.05], [[193.38, 395.64], [184.6, 401.56], [187.9, 406.45], [196.68, 400.53]], [[195.03, 398.08], [186.25, 404.01]], 3.4, 5.9, "gable", "Long dark back roof with thin horizontal highlight. Possible two sheds; dark boards or sheet, no reliable texture"),
    ("A12", [206.52, 430.1], [[206.34, 426.71], [203.35, 428.88], [206.7, 433.5], [209.69, 431.32]], [[208.01, 429.02], [205.02, 431.19]], 2.4, 4.3, "gable", "Higher pale end bay with one large dark opening. May join A11; paler smooth slope, sheet plausible"),
    ("A13", [203.26, 441.42], [[208.22, 443.45], [203.42, 436.07], [198.31, 439.39], [203.1, 446.77]], [[205.66, 445.11], [200.87, 437.73]], 2.6, 5.3, "gable", "Large nearly end-on barn. Narrow lit left roof plane and post in front; regular narrow verge. shingle or plank likely, metal possible"),
    ("B8", [179.17, 419.01], [[179.37, 415.62], [175.83, 418.39], [178.97, 422.41], [182.51, 419.64]], [[180.94, 417.63], [177.4, 420.4]], 2.9, 4.6, "gable", "Grey shed behind gate and tilted upright; even tone, possibly sheet"),
    ("A16", [192.67, 448.13], [[197.97, 449.91], [192.81, 442.54], [187.36, 446.35], [192.52, 453.73]], [[195.25, 451.82], [190.08, 444.45]], 2.5, 4.9, "gable", "Second end-on barn, wider bright verge and dark gable; smooth verge, weathered shingle or sheet"),
    ("R2", [107.91, 377.67], [[114.35, 379.98], [107.7, 370.84], [101.47, 375.36], [108.12, 384.5]], [[111.23, 382.24], [104.59, 373.1]], 2.8, 6.7, "gable", "Small dark gable among trees, pale windows. May be nearer or merged with R3; pale sheet or shingle, uncertain"),
    ("R3", [126.53, 400.78], [[133.62, 403.66], [125.98, 393.14], [119.43, 397.9], [127.07, 408.42]], [[130.35, 406.04], [122.7, 395.52]], 3.0, 6.7, "gable", "Dark house with repeated bright rectangles and a pale base, beyond dormer; dark shingle or dull sheet. several small stacks nearby"),
    ("R4", [146.8, 429.4], [[154.67, 432.95], [145.85, 420.82], [138.93, 425.85], [147.75, 437.98]], [[151.21, 435.47], [142.39, 423.33]], 4.0, 8.9, "gable", "Prominent roof, two-light dormer on left pitch, chimney and shadowed near gable; very bright smooth plane, probable sheet metal. dormer may have a shallower shed cap"),
)


def houses(ghost):
    out = []
    for number, (key, centre, corners, ridge_ends, eave, ridge, roof_kind, seen) in enumerate(HOUSES, start=820):
        name, wall, roof = KINDS[key]
        at, face, width, length = entry(dict(centre_m=centre, corners_m=corners, ridge_endpoints_m=ridge_ends))
        out.append(ghost(number, name, at, face, width, length, params(width, length, eave, ridge, wall, roof, roof_kind == "lean-to"),
                         EVIDENCE.format(what=seen)))
    return out
