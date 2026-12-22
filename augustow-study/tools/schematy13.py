"""Buildings that took their look from the generic recipe, read off Street View (round thirteen): the yards behind
Młyńska, Kilińskiego, Kościuszki and Kopernika, Łabędzia by the lake, the old works on Żytnia and the larger buildings left
over on Chreptowicza, Mazurska and Brzostowskiego. The plans from the map, the eaves and ridges from the GUGiK surface model
unless the photographs plainly say otherwise; places along the fronts were read off the panoramas from the camera's own
position. Walls that were not seen are guessed and say so. Decoration stands at least a centimetre off the wall behind it
and no two shades share a plane."""
from market import dates as _dates
from market import foliage, rail, stairs, writers
from plain import spruce
from schematy8 import WHITE, pane, slab, slats, view
from schematy10 import door, side_windows, tent
from schematy11 import on, window_on
from schematy12 import DARK, GLASS, bare, colors, flat, gate, shed, sheet, unlined, wedge

DATES = {
    "440236584": (1900, 1939, "coach house of yellow brick under a roof of one slope with two boarded dormers"),
    "440237227": (1880, 1920, "low old house under red tiles with a long felted dormer"),
    "440236979": (1900, 1950, "blind grey yard wing under a roof of one slope"),
    "440236809": (1900, 1939, "tall yard wing of yellow brick grown with ivy"),
    "440236525": (1950, 1980, "farm building of two low storeys with a green hatch and boarded gates"),
    "245471694": (1998, 2008, "block of flats over shops in white and plum under a mansard of brown shingles"),
    "245474242": (1998, 2008, "house of flats with three little gables, timber balconies and an unrendered gable wall"),
    "440236641": (1988, 2002, "house with a steep brown gable, half white and half brick behind deep balconies"),
    "440236400": (1975, 1995, "beige house of two storeys with a garage under a tiled canopy, and low sheds behind"),
    "440236333": (1980, 2000, "yard house with a boarded balcony over a garage"),
    "439610066": (1920, 1955, "old timber barn under patched rusty sheet"),
    "245946320": (1955, 1980, "low grey roughcast house under a roof of one slope"),
    "439610125": (1985, 2010, "olive yellow garage under a high roof of blue-grey corrugated sheet"),
    "917404122": (1965, 1990, "garage of bare white blocks with red gates"),
    "439609837": (2005, 2020, "half of a large house in grey brick with boarded wall dormers"),
    "439610097": (2005, 2020, "half of a large house in pale pink brick with red dressings and a white balcony"),
    "440236539": (1975, 1995, "cream house over a garage under a roof of one slope"),
    "440236383": (1965, 1990, "white house of two storeys under red tiles"),
    "439609723": (1960, 1985, "low beige house with a tiled skirt over its window"),
    "1083705028": (1990, 2005, "pavilion with a tiled roof behind a boarded fence"),
    "245892644": (1920, 1955, "timber house of two storeys in horizontal boards"),
    "245892651": (1970, 1990, "cube of two storeys, insulated in pale grey with solar tubes under its eave"),
    "245892653": (1970, 1990, "grey roughcast cube with a boarded balcony over a garage"),
    "245892652": (1968, 1988, "grey rendered cube behind a great spruce"),
    "440237341": (1955, 1980, "low white house with its gable to the lane under red sheet"),
    "439567133": (1970, 1990, "house in cream siding with a red recess behind a terrace"),
    "439567141": (1970, 1990, "workshop with a blind wall of white silicate brick"),
    "439567108": (1965, 1990, "workshop with a blind roughcast wall"),
    "439567033": (2005, 2012, "modern house with a gable between two flat cubes, boarded in part"),
    "439564756": (1960, 1985, "western part of a long low building under pale sheet"),
    "439564782": (1960, 1985, "middle part of a long low building under pale sheet, with a skylight"),
    "439564757": (1960, 1985, "eastern part of a long low building under pale sheet"),
    "237779611": (1995, 2008, "large house boarded in brown above with a deep gable and timber balconies"),
    "439564703": (2008, 2016, "flat shopping arcade of dark and pale grey panels"),
    "237779578": (1978, 1990, "block of flats of five storeys, insulated in pale green and apricot"),
    "237779559": (1978, 1990, "block of flats of five storeys, insulated in grey-beige and pale green"),
    "439564957": (1965, 1985, "long low building of two storeys with outside steps of brown steel"),
    "1135268054": (1985, 2000, "shop kiosk in white siding with a tiled awning"),
    "439609928": (1970, 1990, "peach cube with a loggia and a wrought-iron balcony"),
    "247013809": (1990, 2008, "house of three storeys with a wide gable, its side to the street"),
    "245946556": (1930, 1960, "low white house under red-brown sheet at the end of a garden"),
    "440236517": (1930, 1970, "dark boarded shed under brown corrugated sheet"),
    "439595294": (1970, 1995, "yard workshops in white and brick red"),
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def face(line, points, color, out=.03, near=0.0, **more):
    """A polygon on a wall of any bearing: its corners as (metres along the line, height), anticlockwise."""
    s, y = [p[0] for p in points], [p[1] for p in points]
    return dict(on(line, min(s), max(s), min(y), max(y), color, out=out, near=near, **more), outline_m=[[round(a, 3), round(b, 3)] for a, b in points])


def hood(t0, t1, d0, d1, y0, y1, wall, roof, peak):
    """A wall dormer with its own little gable to the street."""
    return [slab(t0, t1, d0, d1, y0, y1, wall), slab(t0 - .2, t1 + .2, d0 - .25, d1, y1, peak, wall, shape="gable", top=roof)]


def posts(at, d, y, color, size=.14, base=0.0):
    return [slab(t - size / 2, t + size / 2, d, d + size, base, y, color) for t in at]


def entries(h):
    out = []

    def street(where, date):
        return writers(out, DATES, view(where, date), "Street front read off Street View")[0]

    # Frames: t from the left as seen from the street, the front of the outline at d = 0.
    # --- The yards along Młyńska, September 2024. They lie one to two metres above the street.
    ml = street("ulica Młyńska", "2024-09")
    ybr, brown, boards = "#ab9566", "#4c423c", "#6b5f52"
    S = ((5.65, 0.0), (5.65, 22.3))                                        # the wall to the yard, on the right
    b = shed(0, 5.65, 0, 8.0, 3.3, 6.45, 3.85, ybr, brown, "t", pattern="brick") + shed(0, 5.65, 8.0, 22.3, 3.3, 5.4, 3.4, ybr, brown, "t", pattern="brick")
    for d in (1.4, 5.0):
        b += [slab(1.5, 5.5, d, d + 2.3, 3.5, 6.0, boards, pattern="timber_upright"), sheet(1.3, 5.6, d - .1, d + 2.4, 6.45, 6.05, "#5e5450", "t", over=.15)]
        b += window_on(((5.5, d), (5.5, d + 2.3)), 1.15, 1.2, 4.75, 5.75, "#d8d4c8")
    b += [slab(2.0, 2.45, -.04, 0, 3.6, 4.2, "#5a5046"), slab(2.06, 2.39, -.06, 0, 3.66, 4.14, "#8b8a84"), slab(3.3, 5.6, -.03, 0, 0, .9, "#a49c90")]
    b += [on(S, 2.2, 4.6, .02, 2.5, "#8a8c88", out=.05, pattern="timber_upright"), on(S, 3.37, 3.43, .02, 2.5, "#4e504e", out=.07), on(S, 5.6, 6.5, 1.2, 1.9, "#4a443c", out=.04), on(S, 1.0, 1.7, 2.6, 3.0, "#4a443c", out=.04)]
    b += [on(S, 9.0, 11.4, .02, 2.4, "#6a4a3a", out=.05, pattern="timber_upright"), on(S, 14.0, 14.9, 1.1, 1.9, "#4a443c", out=.04)]
    ml("440236584", "Wozownia z żółtej cegły z dwiema lukarnami, w podwórzu przy ul. Młyńskiej 28",
       "an old coach house in the yard between Młyńska 28 and 30: bare yellow brick darkened with age, its end wall to the "
       "street rising to the left under a single slope, with one little hatch and a patch of render at the foot, two boarded "
       "dormers in a row looking into the yard and a grey double door below them. Seen: the end and a slice of the yard side "
       "from Młyńska, September 2024; the rest of the yard side and the back are guesses.",
       colors(ybr, brown, "#5a5046", "#a49c90"), walls="brick", eave_m=3.3, plinth_m=.02, anchors=dict(front=[22.9844242, 53.8430803]),
       roof=dict(overhang_m=0, parts=[flat([0, 5.65, 0, 22.3], brown, 3.32)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    lime, tiles, felt, grey = "#dad6cb", "#8c4f3e", "#38332f", "#a39e95"
    Y = ((.4, 13.9), (.4, 0.0))                                             # the wall to the yard, on the left: s = 13.9 - d
    b = [slab(.45, 3.6, 3.9, 8.4, 3.3, 5.3, felt), sheet(.45, 3.7, 3.9, 8.4, 5.35, 6.75, felt, "t", over=.12, thick=.1)]
    b += window_on(((.45, 8.4), (.45, 3.9)), 1.9, 1.5, 3.95, 5.1, "#a9a498", out=.05, across=2)
    b += [on(Y, 11.7, 12.9, .1, 2.5, "#9a7038", out=.05, pattern="timber_upright"), on(Y, 10.2, 11.2, .1, 2.45, "#e6e2d8", out=.04), on(Y, 10.3, 11.1, .1, 2.35, "#34383a", out=.06)]
    b += window_on(Y, 9.0, .6, 1.2, 2.5, "#efece4", across=1) + [on(Y, 6.2, 7.0, .1, 2.4, "#efece4", out=.05), on(Y, 4.6, 5.4, .1, 2.5, "#6a4c3a", out=.05)] + window_on(Y, 2.4, .9, 1.0, 2.2, "#efece4")
    b += foliage([[4.6, 7.0, 1.4, 5.4]], d=-.02, size=.6)
    ml("440237227", "Niski dom pod starą dachówką z długą lukarną, w podwórzu przy ul. Młyńskiej 28",
       "a low old house across the yard from the coach house: whitewashed walls with a row of doors, one of them boarded in "
       "ochre, a steep roof of old red tiles, a long dormer covered all over in black felt with a double window in it, two "
       "chimneys of pale brick, the grey gable to the street grown over at its right. The far half of the mapped outline is an "
       "empty yard in the GUGiK survey of 2025 and is left empty. Seen: the gable and the yard side at a slant from "
       "Młyńska, September 2024; the back is a guess.",
       colors(lime, tiles, "#efece4", "#a8a298", chimney="#b9a882", gable=grey), eave_m=3.3, plinth_m=.15, anchors=dict(front=[22.9842891, 53.8431357]),
       annexes=[dict(rect_m=[-.6, 7.6, 13.9, 28.0], height_m=.04, color="#8f9270", top="#8f9270")],
       roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.9, rect_m=[.35, 7.0, 0, 13.9], color=tiles, gable=grey, verge_m=[.12, .12])], dormers=[]),
       blank=["left", "right", "back"], blocks=b + [slab(.35, 7.0, -.03, 0, .16, 3.3, grey)], **bare(chimneys=[dict(t_m=3.4, d_m=8.8, top_m=7.9, size_m=[.6, .6]), dict(t_m=3.9, d_m=10.6, top_m=8.1, size_m=[.6, .6])]))

    dull, zinc = "#979188", "#7f878a"
    b = shed(0, 8.1, 0, 19.2, 3.2, 5.9, 3.3, dull, zinc, "t", over=.12) + shed(0, 8.1, 19.2, 24.4, 3.2, 6.3, 3.9, dull, zinc, "t", over=.12)
    b += [slab(1.75, 2.85, -.04, 0, 2.65, 3.45, "#6e675e"), slab(1.85, 2.75, -.06, 0, 2.75, 3.35, "#3f3a36"), slab(2.27, 2.33, -.08, 0, 2.75, 3.35, "#6e675e")]
    b += [slab(4.6, 6.0, -.02, 0, .9, 1.5, "#b3aea4"), slab(1.0, 2.3, -.02, 0, .2, .8, "#857e74"), slab(5.6, 7.4, -.02, 0, .15, .7, "#857e74")]
    ml("440236979", "Szara oficyna ze skośnym dachem, w podwórzu przy ul. Młyńskiej 30",
       "a long yard wing in old grey render patched here and there, its blind end wall to the street falling to the right under "
       "one slope, with a single small barred window. Seen: the end wall from Młyńska, September 2024; the long sides and the "
       "back are guesses.",
       colors(dull, zinc, "#6e675e", "#857e74"), eave_m=3.2, plinth_m=.1, anchors=dict(front=[22.9849617, 53.8428808]),
       roof=dict(overhang_m=0, parts=[flat([0, 8.1, 0, 24.4], zinc, 3.22)], dormers=[]), blank=["left", "back"],
       facades=dict(right=dict(doors=[dict(t_m=5.0, width_m=1.0, height_m=2.1), dict(t_m=14.0, width_m=1.0, height_m=2.1)], openings=[dict(at_m=a, width_m=.8, sill_m=1.2, height_m=1.0, frame="#6e675e") for a in (8.0, 11.0, 17.5, 21.5)])), blocks=b, **bare())
    ivy = "#a8946a"
    b = [wedge(0, 5.5, 0, 15.9, 7.2, 7.4, 8.05, ivy, "t", pattern="brick"), sheet(0, 5.5, 0, 15.9, 7.42, 8.07, "#6f6a66", "t", over=.1)]
    b += [slab(4.75, 5.5, -.03, 0, .1, 7.2, "#8f887c"), slab(4.9, 5.45, 1.0, 1.6, 7.9, 9.0, "#9a5a44", pattern="brick")] + foliage([[.0, 4.9, 2.9, 8.2]], d=-.02, size=.62)
    ml("440236809", "Wysoka oficyna z żółtej cegły w bluszczu, w podwórzu przy ul. Młyńskiej 32",
       "a tall blind wing of old yellow brick behind the brown timber house no. 32: ivy hangs over its whole end wall and leaves "
       "only the lowest courses bare, a strip of render at the right corner, a nearly flat roof. Seen: the end wall from "
       "Młyńska, September 2024; the long sides and the back are guesses.",
       colors(ivy, "#6f6a66", "#6a5a4a", "#8f8470"), walls="brick", eave_m=7.2, plinth_m=.1, anchors=dict(front=[22.9850427, 53.8428473]),
       roof=dict(overhang_m=0, parts=[flat([0, 5.5, 0, 15.9], "#6f6a66", 7.25)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    stall, tar = "#a59d8b", "#6d7376"
    b = shed(3.2, 12.8, 0, 6.8, 2.2, 4.0, 4.95, stall, tar, over=.3) + shed(0, 3.2, 0, 6.8, 2.2, 2.4, 2.6, "#8d8676", "#4a4a48", over=.2)
    b += pane(5.15, .7, 2.95, 3.4, "#4a3a30", 1) + pane(4.55, .7, 1.1, 1.9, "#c08a48", 1) + pane(12.1, .7, 2.95, 3.4, "#4a3a30", 1) + pane(11.6, .5, 1.1, 1.9, "#e6e2d8", 1)
    b += [slab(7.05, 8.45, -.04, 0, 2.25, 3.55, "#5a4a3a"), slab(7.12, 8.38, -.08, 0, 2.3, 3.5, "#3f6a50", pattern="timber_upright"), slab(7.73, 7.77, -.1, 0, 2.3, 3.5, "#2c4a38")]
    b += gate(9.1, 2.4, 2.0, "#c48f4c", frame="#7a5a34") + [slab(9.08, 9.12, -.1, 0, .02, 2.0, "#7a5a34"), slab(7.9, 10.3, -.11, -.08, 1.5, 1.6, "#8a6236"), slab(7.9, 10.3, -.11, -.08, .5, .6, "#8a6236")]
    b += foliage([[-.1, 2.9, 1.5, 2.9]], d=-.02, size=.5)
    ml("440236525", "Budynek gospodarczy z zieloną klapą i drewnianą bramą, za ul. Młyńską 23",
       "a farm building of two low storeys at the end of the gardens behind no. 23: beige-grey render, two tiny windows and a "
       "green boarded hatch up under a roof of grey felt rising away from the garden, below them a boarded double gate the "
       "colour of honey and a window in an orange frame; a lower shed at its left grown with vine. Seen: this side over the "
       "pergola and the gardens from Młyńska, September 2024; the other sides are guesses.",
       colors(stall, tar, "#4a3a30"), eave_m=2.2, plinth_m=.1, anchors=dict(front=[22.9841710, 53.8438195]),
       roof=dict(overhang_m=0, parts=[flat([0, 12.8, 0, 6.8], tar, 2.22)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Mostowa 12h and 12i, seen across the car park from Kilińskiego, September 2024.
    ki = street("ulica Jana Kilińskiego", "2024-09")
    ecru, plum, shing, cream = "#e9e6de", "#594850", "#7b6242", "#e6dfca"
    b = [slab(0, 13.8, -.05, 0, 0, 4.4, plum), slab(0, 5.1, -.9, 0, 4.75, 8.85, plum), slab(5.1, 13.8, -.03, 0, 4.4, 8.6, cream)]
    for t, w in ((2.25, 2.4), (5.85, 1.8), (8.55, 1.4), (11.8, 1.5)):
        b += pane(t, w, 2.3, 4.2, "#d8d2d0", 2, d=-.05) + [slab(t - w / 2 + .03, t + w / 2 - .03, -.16, -.1, 3.45, 4.17, "#cfb9b6")]
    b += pane(2.95, 1.7, 6.7, 7.85, WHITE, 2, d=-.9)
    b += [wedge(0, 5.1, -.9, 3.0, 8.85, 8.95, 12.85, ecru), sheet(0, 5.1, -.9, 3.0, 9.0, 12.95, shing, over=.2)]
    b += hood(1.2, 4.7, -.2, 2.8, 9.9, 11.3, plum, shing, 12.75) + pane(2.95, 1.35, 10.1, 11.2, WHITE, 2, d=-.2)
    b += [slab(4.9, 9.1, -1.2, 0, 5.05, 5.25, "#a45a48")] + rail(4.95, 9.05, -1.15, 5.25, 1.0, "#c9ccce", .14, ends=1.1)
    b += pane(6.3, 1.1, 5.3, 7.4, WHITE, 1, d=-.03) + pane(8.35, 1.2, 6.0, 7.45, WHITE, 1, d=-.03) + pane(10.3, 1.2, 6.0, 7.45, WHITE, 1, d=-.03) + pane(12.05, 1.3, 6.0, 7.45, WHITE, 1, d=-.03)
    b += [sheet(9.2, 14.0, -.95, 0, 4.7, 5.6, shing, over=.0, thick=.14), sheet(5.15, 7.6, -1.0, 0, 8.1, 9.2, shing, over=.0, thick=.14), slab(7.6, 13.8, -.2, 0, 8.6, 9.0, cream)]
    b += [slab(5.1, 7.6, -.03, 0, 9.35, 10.9, ecru), slab(7.6, 13.6, -.28, 0, 9.0, 10.9, plum)] + pane(6.4, 1.2, 9.4, 10.5, WHITE, 2, d=-.03) + pane(9.1, 1.8, 9.45, 10.7, WHITE, 2, d=-.28) + pane(11.85, 1.8, 9.45, 10.7, WHITE, 2, d=-.28)
    b += [dict(shape="tent", rect_m=[-.05, 14.1, -.5, 11.6], from_m=10.9, to_m=14.3, plan_m=[[-.05, -.5], [14.1, -.5], [14.1, 11.6], [-.05, 11.6]], ridge_m=[[-.05, 5.2], [8.8, 5.2]], color=ecru, top=shing)]
    W = ((0.0, 11.3), (0.0, 0.0))                                            # the white side to the drive
    b += [p for s, y in ((3.0, 5.4), (3.0, 8.4), (7.6, 5.4), (7.6, 8.4)) for p in window_on(W, s, .6, y, y + 1.3, WHITE, across=1)]
    ki("245471694", "Biało-śliwkowy dom ze sklepami i gontowym mansardem, ul. Mostowa 12h",
       "a house of flats over a shop at the back of the Mostowa yards, in white, cream and plum: on the left a plum bay standing "
       "out on the first floor under a steep roof of brown shingles with a gabled dormer, beside it a balcony with a pale iron "
       "rail over a brown shop front of four windows, on the right a cream wall with tall windows, skirts of shingles and a plum "
       "top storey. Seen: the front and the white side from Kilińskiego, September 2024; the cars hide the foot of the wall; "
       "the shop sign is left out; the back and the right side are guesses.",
       colors(ecru, shing, WHITE, plum, plum, chimney="#c9c2b4"), eave_m=10.9, plinth_m=.6, anchors=dict(front=[22.9827359, 53.8449503]),
       roof=dict(overhang_m=0, parts=[flat([0, 13.8, 0, 11.3], shing, 10.92)], dormers=[]), blank=["left"],
       facades=dict(back=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame=WHITE) for a in (2.5, 6.9, 11.3) for y in (2.4, 5.6, 8.6)]),
                    right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (3.0, 7.5) for y in (2.4, 5.6, 8.6)])),
       blocks=b, **bare(chimneys=[dict(t_m=7.6, d_m=5.4, top_m=15.2), dict(t_m=1.6, d_m=8.6, top_m=14.6)]))

    putty, steel, plank, silic = "#bab5a9", "#87949a", "#5a4438", "#cdc8bb"
    R = ((11.9, 0.0), (11.9, 11.7))
    b = [face(R, [(1.0, .5), (11.6, .5), (11.6, 7.2), (5.85, 12.35), (1.0, 8.0)], silic, out=.04, pattern="brick")]
    b += hood(.4, 2.3, 1.1, 4.0, 7.2, 9.0, putty, steel, 10.1) + hood(3.4, 6.7, 1.0, 5.2, 7.2, 9.5, putty, steel, 11.7) + hood(8.2, 10.9, .3, 4.4, 7.2, 9.1, putty, steel, 10.5)
    b += pane(1.35, .9, 7.5, 8.9, WHITE, 1, d=1.1) + pane(5.0, 2.0, 7.3, 9.2, WHITE, 3, d=1.0) + pane(9.5, .95, 7.5, 9.0, WHITE, 1, d=.3)
    b += [face(((0, 1.0), (11.9, 1.0)), [(4.45, 9.75), (5.65, 9.75), (5.05, 10.75)], "#3d3632", out=.05)]
    b += [slab(-.1, 6.7, -.1, 1.0, 7.05, 7.22, "#8f8a80")] + slats(0, 6.6, -.02, 7.22, .95, plank, 3)
    b += [slab(6.6, 11.9, -.9, 1.0, 4.35, 4.5, "#8f8a80")] + slats(6.7, 11.8, -.85, 4.5, .95, plank, 3) + [sheet(6.4, 12.0, -1.6, -.9, 3.6, 4.2, steel, over=.0, thick=.1)]
    b += pane(1.45, .8, 5.6, 6.8, WHITE, 1) + pane(3.0, .95, 5.6, 6.8, WHITE, 1) + pane(4.2, 3.0, 2.6, 3.5, "#4a4642", 3) + pane(7.4, .85, 4.55, 6.6, "#4a4038", 1, d=1.0) + pane(9.2, .7, 5.3, 6.6, WHITE, 1, d=1.0) + pane(10.6, .85, 5.3, 6.6, WHITE, 1, d=1.0)
    b += [slab(7.6, 8.6, .94, 1.0, 0, 2.6, "#5a463a"), slab(9.8, 10.8, .94, 1.0, 1.0, 2.9, "#4a4038"), slab(6.62, 6.9, -.9, -.62, 0, 4.35, putty), slab(11.6, 11.88, -.9, -.62, 0, 4.35, putty)]
    ki("245474242", "Dom z trzema szczycikami i drewnianymi balkonami, ul. Mostowa 12i",
       "a house of flats in putty-grey render with a playful roof: three little gables of different sizes under grey-blue sheet, "
       "the middle one with a triangular window, a long terrace with a balustrade of brown boards before them, a balcony of the "
       "same boards on the first floor to the right, and a gable wall of bare white silicate brick. Seen: the front to the drive "
       "and the gable wall from Kilińskiego, September 2024; the ground floor is half hidden by cars and a creeper; the back is "
       "a guess.",
       colors(putty, steel, WHITE, "#8f8a80", chimney="#c9c2b4"), eave_m=7.2, plinth_m=.4, anchors=dict(front=[22.9827933, 53.8450801]),
       annexes=[dict(rect_m=[6.6, 12.3, -.4, 1.0], height_m=.2, color="#8f8a80", top="#8f8a80")],
       roof=dict(overhang_m=.15, parts=[dict(kind="gable", ridge="parallel", ridge_m=12.4, rect_m=[0, 11.9, .4, 11.4], color=steel, gable=silic, verge_m=[.15, .15])], dormers=[]),
       facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.5) for y in (1.2, 4.6)]), back=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.0, 6.0, 10.0) for y in (1.2, 4.6)])),
       blank=["right"], blocks=b, **bare(chimneys=[dict(t_m=2.4, d_m=4.4, top_m=13.0, size_m=[.7, .7]), dict(t_m=8.0, d_m=5.9, top_m=13.6, size_m=[.9, .6])]))

    # --- Behind Kilińskiego 21 and 23.
    old, rusty = "#4f443a", "#7a6a48"
    k = (6.0 - 3.65) / 3.4
    patch = lambda t, w, d, l, c: sheet(t, t + w, d, d + l, 3.65 + k * (d + .2) + .06, 3.65 + k * (d + l + .2) + .06, c, thick=.03, over=0)  # noqa: E731
    b = [patch(7.9, .8, .1, 1.7, "#a9aeb0"), patch(9.0, .75, .1, 2.6, "#9a4f38"), patch(9.9, .8, .1, 2.9, "#b2b6b6"), patch(11.0, .7, .8, 2.2, "#8a4a38"), patch(3.4, 1.0, .1, 2.0, "#6a4a38"), patch(5.4, .9, 1.0, 1.9, "#8a7c50")]
    b += gate(3.4, 2.4, 2.4, "#3f362e") + [slab(3.38, 3.42, -.1, 0, .02, 2.38, "#211c18"), slab(9.0, 9.9, -.05, 0, .9, 1.7, "#26211d")]
    ki("439610066", "Stara stodoła pod łataną rdzawą blachą, za ul. Kilińskiego 21",
       "an old barn at the end of the yard beyond a grey house: walls of black weathered boards with a double gate, a roof of "
       "rusty sheet gone mossy ochre, patched with strips of silver and of red-brown. Seen: the long side from Kilińskiego, "
       "September 2024, its middle behind a tall thuja; the ends and the back are guesses.",
       colors(old, rusty, "#26211d", "#6a645c"), walls="timber_upright", eave_m=3.6, plinth_m=.15, anchors=dict(front=[22.9838137, 53.8458935]),
       roof=dict(overhang_m=.25, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.0, rect_m=[0, 12.4, -.2, 6.6], color=rusty, gable=old, pattern="timber_upright", verge_m=[.3, .3])], dormers=[]),
       blank=["left", "right", "back"], blocks=b, **bare())
    rough = "#8e8e8b"
    b = [wedge(0, 8.9, 2.4, 10.0, 2.6, 4.1, 2.75, rough), sheet(0, 8.9, 2.4, 10.0, 4.12, 2.77, "#5c6468", over=.25), shed(5.6, 8.9, 0, 2.4, 2.2, 2.4, 2.9, rough, "#5c6468", over=.15)[1]]
    E = ((8.9, 0.0), (8.9, 10.0))
    b += window_on(E, 5.4, 1.05, 1.0, 2.35, WHITE) + [on(E, 5.95, 6.0, 1.7, 1.75, WHITE)] + [slab(3.6, 4.4, 4.5, 5.1, 3.8, 5.0, "#77706a")] + pane(3.0, 1.2, 1.0, 2.2, WHITE, 2, d=2.4)
    ki("245946320", "Niski szary dom ze skośnym dachem, za ul. Kilińskiego 21",
       "a low house of rough grey roughcast in the yard before the barn, under a roof of one slope falling to the right, a white "
       "double window in its end wall and a square chimney. Seen: the end wall from Kilińskiego, September 2024; the front is "
       "behind shrubs and, like the back, a guess.",
       colors(rough, "#5c6468", WHITE, "#7c7a76"), eave_m=2.6, plinth_m=.2, anchors=dict(front=[22.9838823, 53.8457653]),
       annexes=[dict(rect_m=[5.6, 9.2, -.3, 2.4], height_m=2.4, color=rough)],
       roof=dict(overhang_m=0, parts=[flat([0, 8.9, 2.4, 10.0], "#5c6468", 2.62)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    olive, corr = "#a9a768", "#8fa2ae"
    b = shed(0, 14.1, 0, 5.9, 2.2, 2.4, 5.05, olive, corr, over=.25) + gate(12.2, 2.5, 2.15, "#38302e", pattern=None) + [slab(10.95, 13.45, -.1, -.08, .5 * j, .5 * j + .03, "#25201e") for j in range(1, 4)]
    b += [slab(10.9, 13.5, -.05, 0, 0, 2.2, "#6a6440")] + pane(6.0, 1.0, 1.0, 1.7, "#5a4a3c", 2) + door(3.0, .9, 2.0, "#5a463a")
    ki("439610125", "Oliwkowy garaż pod wysokim dachem z falistej blachy, za ul. Kilińskiego 23",
       "a garage behind the white house no. 23: olive yellow walls, a dark brown gate and above them a high slope of blue-grey "
       "corrugated sheet. Seen: its right end with the gate from Kilińskiego, September 2024; the rest is hidden by the house "
       "and guessed.",
       colors(olive, corr, "#5a4a3c"), eave_m=2.2, plinth_m=.02, anchors=dict(front=[22.9841767, 53.8460800]),
       roof=dict(overhang_m=0, parts=[flat([0, 14.1, 0, 5.9], corr, 2.22)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Kopernika 6, September 2024.
    ko = street("ulica Mikołaja Kopernika", "2024-09")
    snow, umber, klink, sand6 = "#efeeea", "#6b4a40", "#a4563f", "#c7a48c"
    F0, F1 = ((0.0, 0.0), (9.4, 0.0)), ((0.0, 1.35), (9.4, 1.35))
    b = [face(F0, [(0, 1.95), (4.9, 1.95), (4.9, 9.95), (4.7, 10.0), (0, 5.75)], snow, out=.0, near=-1.35), slab(0, 4.92, -.04, 0, 0, 1.95, sand6, pattern="brick")]
    b += [slab(4.94, 8.7, 1.3, 1.35, 1.95, 7.0, klink, pattern="brick")] + pane(2.75, 1.65, 5.75, 7.05, WHITE, 2) + pane(2.75, 1.7, 3.1, 4.45, WHITE, 2) + [slab(1.75, 3.75, -.12, 0, y, y + .08, umber) for y in (5.62, 2.97)]
    b += pane(6.7, 2.2, 2.2, 4.35, umber, 3, d=1.3, glass="#a89f86") + pane(5.95, 1.6, 5.05, 6.75, WHITE, 2, d=1.3, glass="#c9b45a")
    b += [slab(4.92, 9.3, -.35, 1.35, 4.62, 4.8, "#a8a298"), sheet(4.7, 10.2, -1.2, -.3, 4.35, 4.75, umber, over=.05)] + rail(4.95, 8.9, -.3, 4.8, 1.0, umber, .12)
    b += [slab(4.92, 9.9, -1.0, 1.35, 1.9, 2.1, "#8f7f74")] + rail(4.95, 9.85, -.95, 2.1, .95, umber, .12, ends=.9) + posts((5.5, 7.7, 9.78), -.97, 4.4, umber, base=2.1)
    b += [slab(4.95, 9.35, .02, 1.3, 0, 1.9, "#5a504a")] + pane(3.45, .5, .8, 1.5, "#d8d2c6", 1, d=-.04)
    b += [sheet(-3.6, -.05, .3, 6.6, 2.7, 4.8, umber, "t", over=.1)] + posts((-3.5,), .4, 2.7, umber) + posts((-3.5,), 6.3, 2.7, umber) + [slab(-3.5, -.1, .4, .52, 2.55, 2.7, umber)]
    b += [slab(0, 2.6, 2.7, 4.9, 5.75, 7.7, snow), tent(-.4, 3.4, 2.45, 5.15, 7.7, 8.5, umber, umber)] + window_on(((0, 4.9), (0, 2.7)), 1.1, 1.1, 6.2, 7.4, WHITE)
    b += [slab(1.7, 2.9, 5.3, 6.1, 7.0, 10.4, umber, pattern="timber")] + [dict(rect_m=[1.8 + .28 * j, 1.95 + .28 * j, 5.6, 5.75], from_m=10.4, to_m=10.7, shape="column", color="#8a8d90", top="#8a8d90") for j in range(4)]
    ko("440236641", "Dom z wielkim brązowym szczytem i ceglaną wnęką balkonów, ul. Kopernika 6",
       "a house with one great steep gable to the street under deep brown eaves: its left half a smooth white wall with two "
       "windows, its right half drawn back and faced in red clinker behind two balconies one over the other with iron rails, the "
       "lower under a canopy of brown sheet on posts; a sandy brick basement, a chimney clad in brown, a gabled wall dormer and a "
       "lean-to carport on the left; clipped thujas along the fence. Seen: the front and the left side from Kopernika, "
       "September 2024; the right side and the back are guesses.",
       colors(snow, umber, WHITE, sand6, umber), eave_m=5.75, plinth_m=1.9, anchors=dict(front=[22.9754476, 53.8450263]),
       annexes=[dict(rect_m=[-.3, 9.7, -.4, 1.35], height_m=.05, color="#8f7f74", top="#8f7f74")],
       roof=dict(overhang_m=.55, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.2, rect_m=[0, 9.4, 1.35, 9.4], color=umber, gable=snow, verge_m=[2.0, .4])], dormers=[]),
       facades=dict(right=side_windows(3.0, 6.5, sill=3.1), back=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.5, 6.9) for y in (3.1, 5.9)])), blocks=b, **bare())

    # --- The yard between Kościuszki 5 and 9, September 2024.
    kc = street("ulica Tadeusza Kościuszki", "2024-09")
    bei, choc, shin = "#cbb594", "#4a3128", "#50403a"
    plan = [[18.5, 0.0], [25.05, 1.5], [22.95, 10.55], [16.4, 9.05]]
    L = ((18.5, 0.0), (25.05, 1.5))
    b = [dict(shape="prism", rect_m=[16.4, 25.1, 0, 10.6], plan_m=plan, from_m=0, to_m=6.6, color=bei, top=bei),
         dict(shape="tent", rect_m=[16.0, 25.5, -.4, 11.0], plan_m=[[18.2, -.35], [25.4, 1.3], [23.2, 10.85], [16.0, 9.2]], ridge_m=[[16.0, 9.2], [23.2, 10.85]], from_m=6.55, to_m=7.7, color="#5a4a42", top="#5a4a42")]
    b += window_on(L, 1.95, 1.9, 4.9, 6.1, WHITE) + window_on(L, 5.2, 1.8, 4.9, 6.1, WHITE)
    b += [on(L, 2.8, 5.8, .02, 2.75, choc, out=.05)] + [on(L, 2.8, 5.8, .5 * j, .5 * j + .04, "#332019", out=.07, near=.02) for j in range(1, 6)] + [on(L, 5.8, 6.2, .02, 2.75, "#8a7a62", out=.04)]
    b += [on(L, 2.3, 6.7, 3.5 + .22 * j, 3.72 + .22 * j, shin, out=1.0 - .2 * j) for j in range(5)] + [on(L, 2.35, 2.5, 2.7, 3.5, choc, out=.85, near=.7), on(L, 6.45, 6.6, 2.7, 3.5, choc, out=.85, near=.7)]
    kc("440236400", "Beżowy dom z garażem pod gontowym daszkiem, w podwórzu przy ul. Kościuszki 5",
       "a house of two storeys at the end of the drive between Kościuszki 5 and 9: warm beige render, two white windows above, a "
       "brown panelled garage door under a deep canopy of dark brown shingles, a nearly flat roof; low sheds fill the rest of the "
       "outline behind it. Seen: the front from Kościuszki, September 2024, its right end behind a tall thuja; the sheds and the "
       "other sides are guesses, their heights from the GUGiK survey.",
       colors(bei, "#7d7a75", WHITE, "#a8987c"), eave_m=4.0, plinth_m=.1, anchors=dict(front=[22.9757492, 53.8453083]),
       annexes=[dict(rect_m=[4.9, 11.7, 7.6, 13.6], height_m=2.4, color="#a59c8c")],
       roof=dict(overhang_m=0, parts=[flat([0, 16.5, 0, 9.0], "#7d7a75", 4.02)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    b = [wedge(0, 7.5, 1.3, 7.8, 2.9, 6.1, 7.45, bei), sheet(0, 7.5, 0, 7.8, 6.0, 7.5, "#8a8d8e", over=.2), slab(0, .15, .03, 1.3, 2.9, 6.0, choc), slab(7.35, 7.5, .03, 1.3, 2.9, 6.0, choc), slab(0, 7.5, -.06, .1, 2.75, 2.95, choc)]
    b += [slab(.15, 7.35, 1.25, 1.3, 2.95, 6.1, "#6a4838", pattern="timber")] + slats(.18, 7.32, -.02, 2.95, .95, "#5e3c30", 3) + pane(5.4, 2.1, 3.9, 5.2, WHITE, 3, d=1.25) + pane(2.0, 1.0, 3.0, 5.1, WHITE, 1, d=1.25)
    b += [dict(rect_m=[t, t + .75, -.35, -.06], from_m=3.75, to_m=4.15, shape="bush", color="#8a3a3a", top="#5d7040") for t in (3.4, 4.3, 5.2, 6.1)]
    b += gate(5.6, 2.6, 2.4, choc) + gate(2.0, 2.4, 2.4, "#5a463a") + [slab(6.0, 6.6, 4.5, 5.0, 6.8, 8.7, "#9a5a44", pattern="brick")]
    kc("440236333", "Dom z balkonem z desek nad garażem, w podwórzu przy ul. Kościuszki 9",
       "a yard house behind the thujas between Kościuszki 5 and 9: a deep balcony of brown boards with boxes of flowers runs "
       "along the upper floor under a low pale roof, garages below, a tall brick chimney; a low part at its right. Seen: the "
       "right half of the front from Kościuszki, September 2024; the left half is behind a thuja and guessed after it, as are "
       "the back and the low part.",
       colors(bei, "#8a8d8e", WHITE, "#a8987c"), eave_m=2.9, plinth_m=.1, anchors=dict(front=[22.9754985, 53.8454102]),
       roof=dict(overhang_m=0, parts=[flat([0, 14.8, 0, 7.8], "#8a8d8e", 2.92)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Skorupki 25, the garage in the yard, September 2024.
    sk = street("ulica Księdza Ignacego Skorupki", "2024-09")
    blockw = "#bdb6a9"
    b = [slab(-.2, 10.6, -.25, 6.5, 3.2, 3.38, "#2f2b29"), slab(0, 10.5, -.02, 0, 2.55, 2.75, "#a8a196")] + [slab(1.0, 3.6, -.04, 0, 0, 2.55, "#5a2a22")]
    b += gate(2.3, 2.5, 2.45, "#8a2f27") + [slab(2.28, 2.32, -.1, 0, .02, 2.45, "#54201a"), slab(1.1, 3.5, -.11, -.08, .5, .58, "#6a251e"), slab(1.1, 3.5, -.11, -.08, 1.85, 1.93, "#6a251e")]
    b += [slab(6.0, 8.4, -.05, 0, .02, 2.4, "#6a4a3a", pattern="timber_upright")]
    sk("917404122", "Garaż z bielonych pustaków z czerwoną bramą, w podwórzu przy ul. Skorupki 25",
       "a garage at the end of the drive beside no. 25: bare pale blocks laid in plain courses, a double gate of dark red boards "
       "on long hinges, a flat roof with a black edge. Seen: the gate and the left corner from Skorupki, September 2024; the rest "
       "is behind no. 25 and guessed.",
       colors(blockw, "#4a4644", "#6a4a3a"), walls="brick", eave_m=3.2, plinth_m=.02, anchors=dict(front=[22.9832146, 53.8415151]),
       roof=dict(overhang_m=0, parts=[flat([0, 10.5, 0, 6.4], "#4a4644", 3.22)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Nadrzeczna 16: the map draws the house as two strips side by side, one shorter than it is; the ridge runs between them.
    na = street("ulica Nadrzeczna", "2024-08")
    slate, graph, honey, pinkb, redb, black = "#85786c", "#43474c", "#c09a62", "#c9a893", "#a8553f", "#2c2f32"
    X0, X1, Y0, Y1 = -5.0, 11.5, -1.6, 5.45                                  # the house stands wider than the strip on the map
    L = ((X0, Y1), (X0, Y0))                                                 # the end wall to the street, on the left
    b = [slab(X0, X1, Y0, Y1, 0, 4.9, slate, pattern="brick"), wedge(X0, X1, Y0, Y1, 4.9, 5.1, 7.4, slate, pattern="brick"), sheet(X0, X1, Y0, Y1 - .3, 5.15, 7.3, graph, over=.32, thick=.16)]
    b += [on(L, 0, Y1 - Y0, 2.0, 2.3, "#b9b0a4", out=.03), slab(X0 + .02, X1 - .02, Y0 - .03, Y0, 2.0, 2.3, "#b9b0a4")]
    for c, half, top in ((-1.3, 1.75, 7.35), (4.9, 1.75, 7.35), (9.6, 1.45, 7.1)):
        b += [slab(c - half, c + half, Y0 - .25, 2.8, 4.1, 5.6, honey, pattern="timber_upright"), slab(c - half - .25, c + half + .25, Y0 - .65, 4.2, 5.6, top, honey, shape="gable", top=graph)]
        b += [slab(c - 1.0, c + 1.0, Y0 - .29, Y0 - .25, 2.8, 5.4, black)] + pane(c, 1.7, 2.9, 5.3, black, 2, d=Y0 - .29) + rail(c - 1.0, c + 1.0, Y0 - .45, 2.9, .95, black, .12, ends=.15)
        b += pane(c, 1.6, .2, 1.95, black, 2, d=Y0)
    b += [slab(t, t + .45, Y0 - .12, Y0, 0, 4.8, slate, pattern="brick") for t in (X0, 1.6, 7.2, X1 - .45)]
    na("439609837", "Ceglany dom z drewnianymi lukarnami, ul. Nadrzeczna 16",
       "the eastern half of a large house: walls of thin grey-brown brick with a pale band over the ground floor, a graphite roof "
       "and on the slope to the drive wall dormers boarded upright in honey-coloured wood, each with a tall black window "
       "behind a rail. Seen: the end to the street and the row of dormers at a slant from Nadrzeczna, August 2024, over a "
       "boarded gate; the back end is a guess. The map draws this half shorter and "
       "narrower than the GUGiK surface model and the photograph show it, so the walls stand outside its outline.",
       colors(slate, graph, black, "#6a5f56", black), walls="brick", eave_m=4.5, plinth_m=.02, anchors=dict(front=[22.9816059, 53.8476747]),
       roof=dict(overhang_m=0, parts=[flat([0, 10.0, 0, 5.1], graph, 4.6)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    b = [wedge(0, 5.0, 0, 16.5, 5.0, 5.2, 7.35, pinkb, "t", pattern="brick"), sheet(.3, 5.2, 0, 16.5, 5.38, 7.5, graph, "t", over=.3, thick=.16)]
    b += [slab(t0, t1, -.04, 0, y0, y1, redb, pattern="brick") for t0, t1, y0, y1 in ((.05, .4, .1, 5.0), (4.65, 4.98, .1, 7.05), (1.65, 2.0, 2.8, 5.1), (3.95, 4.3, 2.8, 5.1), (1.65, 4.3, 5.1, 5.3))]
    b += pane(2.98, 1.7, 2.85, 5.0, "#6a4434", 2) + pane(2.9, 1.8, .1, 2.2, "#6a4434", 3)
    b += [slab(.5, 4.6, -1.1, 0, 2.6, 2.8, "#d8cfc4")] + rail(.55, 4.55, -1.05, 2.8, 1.05, "#f1efe8", .13, ends=1.0) + posts((.7, 4.4), -1.05, 2.6, "#d8cfc4", .2)
    b += [slab(-.3, .05, d, d + 2.6, 5.0, 6.6, honey, pattern="timber_upright") for d in (3.2, 10.6)] + [slab(-.5, 3.8, d - .2, d + 2.8, 6.6, 6.78, graph) for d in (3.2, 10.6)] + [slab(0.05, 3.3, d, d + 2.6, 5.0, 6.6, honey, pattern="timber_upright") for d in (3.2, 10.6)]
    b += [p for d in (3.2, 10.6) for p in window_on(((-.3, d + 2.6), (-.3, d)), 1.3, 1.7, 5.15, 6.4, "#6a4434", out=.05)]
    na("439610097", "Dom z jasnej cegły z białym balkonem, ul. Nadrzeczna 16",
       "the western half of the same house, its end wall in pale pink brick with corners and window dressings of red brick, a "
       "tall window with a door behind a balcony with a white balustrade, the roof falling to the left. Seen: the end from "
       "Nadrzeczna, August 2024; the western side with its two dormers follows the GUGiK surface model and is, like the back, a guess.",
       colors(pinkb, graph, "#6a4434", "#a08c7c", chimney=redb), walls="brick", eave_m=5.0, plinth_m=.02, anchors=dict(front=[22.9814146, 53.8476468]),
       roof=dict(overhang_m=0, parts=[flat([0, 5.0, 0, 16.5], graph, 5.02)], dormers=[]), blank=["right", "back"], facades=dict(left=side_windows(3.0, 8.2, 13.4, frame="#6a4434", width=1.4)), blocks=b, **bare())

    # --- Nowomiejska, behind no. 52a.
    nm = street("ulica Nowomiejska", "2024-08")
    crm, rtile, mah = "#e0d6b4", "#a8513c", "#4a342c"
    b = [wedge(0, 6.0, 0, 11.7, 5.2, 5.4, 6.5, crm, "t"), sheet(0, 6.0, 0, 11.7, 5.42, 6.52, "#8a5a48", "t", over=.2)]
    b += gate(3.4, 2.4, 2.25, mah, pattern=None) + [slab(2.2, 4.6, -.1, -.08, .45 * j, .45 * j + .03, "#33231d") for j in range(1, 5)]
    b += pane(3.4, 1.4, 3.2, 4.5, WHITE, 2) + pane(3.75, .5, 5.05, 5.7, mah, 1)
    nm("440236539", "Kremowy dom nad garażem, w głębi przy ul. Nowomiejskiej 52a",
       "a narrow cream house at the end of the drive: a dark brown garage door, a white window of two lights over it and a tiny "
       "one above, under a roof of one slope rising to the right. Seen: the whole front from Nowomiejska, August 2024; the sides "
       "and the back are guesses.",
       colors(crm, "#8a5a48", WHITE, "#b5aa8c"), eave_m=5.2, plinth_m=.1, anchors=dict(front=[22.9759443, 53.8483066]),
       roof=dict(overhang_m=0, parts=[flat([0, 6.0, 0, 11.7], "#8a5a48", 5.22)], dormers=[]), blank=["left", "right"], facades=dict(back=side_windows(3.0, sill=3.2)), blocks=b, **bare())
    b = [slab(.0, 5.55, 1.3, 6.4, 0, 4.9, "#ebe8e0"), slab(-.05, 0, 1.3, 6.4, 0, 4.9, "#b9b4a4")] + [wedge(0, 5.55, 1.3, 4.1, 4.9, 4.95, 6.1, "#ebe8e0"), sheet(-.1, 5.65, 1.3, 4.1, 5.0, 6.15, rtile, over=.3), wedge(0, 5.55, 4.1, 21.8, 4.4, 6.25, 5.4, crm, "t"), sheet(0, 5.55, 4.1, 21.8, 6.27, 5.42, rtile, "t", over=.12)]
    b += pane(1.1, .7, 3.6, 4.65, DARK, 1, d=1.3) + pane(2.6, 1.0, 3.6, 4.65, DARK, 1, d=1.3) + pane(4.2, .95, 3.6, 4.65, DARK, 1, d=1.3) + [sheet(.6, 5.5, .2, 1.28, 2.6, 3.25, rtile, over=.1)] + pane(3.6, 1.4, 1.0, 2.2, WHITE, 2, d=1.3) + door(1.5, .9, 2.1, "#6a4a3a", d=1.3)
    b += [slab(2.9, 3.6, 4.4, 5.0, 5.8, 7.6, "#9a5444", pattern="brick"), slab(4.4, 5.0, 4.6, 5.2, 5.6, 7.1, "#b5503a", pattern="brick")]
    nm("440236383", "Biały dom pod czerwoną dachówką, w głębi przy ul. Nowomiejskiej 52",
       "a white house beside the cream one, its roof of red tiles falling to the garden over a row of dark-framed windows, a "
       "skirt of the same tiles below them, two brick chimneys. Seen: the upper storey from Nowomiejska, August 2024, over a "
       "fence and thujas; the ground floor, the long body behind and the other sides are guesses.",
       colors(crm, rtile, DARK, "#a8a294"), eave_m=4.4, plinth_m=.1, anchors=dict(front=[22.9759642, 53.8482207]),
       annexes=[dict(rect_m=[-.3, 5.9, -.3, 1.3], height_m=.15, color="#a8a294", top="#a8a294")],
       roof=dict(overhang_m=0, parts=[flat([0, 5.6, 1.3, 21.8], rtile, 4.42)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Rajgrodzka 13-15, in the yard.
    ra = street("ulica Rajgrodzka", "2024-09")
    sandy, umb, foot = "#cdb48a", "#5c4a42", "#6a4038"
    b = [slab(4.95, 9.0, 1.96, 2.0, 0, .45, foot), sheet(4.95, 8.4, 1.0, 1.96, 2.8, 3.45, umb, over=.1), slab(4.95, 8.4, 1.0, 1.1, 2.7, 2.8, umb)]
    b += pane(6.75, 1.5, 1.25, 2.45, WHITE, 3, d=2.0) + [slab(5.95, 7.55, 1.86, 2.0, 1.1, 1.2, foot)] + stairs(8.05, 8.95, .6, 4, "#7a4a3e", d=3.3, deep=.28) + door(8.5, .8, 2.0, "#6a4434", d=3.4, y=.6)
    b += [slab(4.4, 4.9, 4.4, 4.9, 4.9, 6.2, "#4a4642"), slab(5.7, 6.1, 5.0, 5.4, 4.8, 6.0, "#a0402f")]
    ra("439609723", "Niski beżowy dom z brązowym daszkiem nad oknem, w podwórzu przy ul. Rajgrodzkiej 15",
       "a low beige house at the end of a paved yard: one white window of three lights under a skirt of brown sheet tiles, a "
       "red-brown foot, brown steps at the right corner, a shallow roof falling to the right, a black and a red chimney; a "
       "fence of dark pales before it. Seen: the right half of the front from Rajgrodzka, September 2024; the left half is "
       "behind a shrub and guessed, as are the sides and the back.",
       colors(sandy, umb, WHITE, foot, "#6a4434"), eave_m=4.2, plinth_m=.4, anchors=dict(front=[22.9729765, 53.8437807]),
       annexes=[dict(rect_m=[2.9, 5.05, -.4, 2.0], height_m=3.0, color=sandy), dict(rect_m=[-.3, 2.9, .8, 2.9], height_m=2.7, color=sandy)],
       roof=dict(overhang_m=.25, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.2, rect_m=[0, 9.0, 2.0, 14.0], color=umb, gable=sandy)], dormers=[]),
       facades=dict(right=side_windows(4.0, 8.0)), blank=["left"], blocks=b, **bare())

    # --- Mickiewicza 3, the pavilion before the block.
    mi = street("ulica Adama Mickiewicza", "2024-09")
    mhg, tile3 = "#8a3a28", "#6a463a"
    b = pane(2.4, 2.2, .8, 2.2, WHITE, 3) + door(5.2, 1.1, 2.2, "#6a4434")
    for k in range(5):
        t = -2.4 + 2.1 * k
        b += [slab(t, t + 2.0, -4.6, -4.55, .15 + .2 * j, .31 + .2 * j, mhg) for j in range(7)] + [slab(t - .08, t + .02, -4.65, -4.5, 0, 1.85, "#6a2a1e")]
        b += [slab(t, t + 2.0, -4.62, -4.54, 1.78, 1.85, "#6a2a1e")] + [slab(t + .15 + .28 * j, t + .2 + .28 * j, -4.6, -4.56, 1.52, 1.78, mhg) for j in range(7)]
    mi("1083705028", "Pawilon z ogródkiem za płotem z desek, ul. Mickiewicza 3",
       "a small pavilion before the end wall of the block no. 3: a steep roof of brown sheet tiles over a low body, and before it a "
       "garden closed with a fence of mahogany-stained boards topped with lattice. Seen: the roof and the fence from "
       "Mickiewicza, September 2024; the walls are hidden by the fence and sunshades and guessed; the lettering on the "
       "sunshades is left out.",
       colors("#d8cfbc", tile3, WHITE, "#8a8070"), eave_m=2.9, plinth_m=.02, anchors=dict(front=[22.9790595, 53.8396113]),
       roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.1, rect_m=[0, 7.3, 0, 5.9], color=tile3)], dormers=[]),
       facades=dict(left=dict(plain=True), right=side_windows(3.0)), blocks=b, **bare(chimneys=[dict(t_m=1.9, d_m=3.2, top_m=5.8)]))

    # --- Łabędzia, the lane by the lake, September 2024.
    la = street("ulica Łabędzia", "2024-09")
    plankw, trimw, casing = "#9a6338", "#6a3a26", "#8a4a2c"
    b = [slab(0, 14.6, -.04, 0, .35, 1.6, "#8f5430", pattern="timber_upright"), slab(0, 14.6, -.08, 0, 1.6, 1.68, trimw), slab(0, .14, -.06, 0, 1.68, 6.7, trimw), slab(14.46, 14.6, -.06, 0, 1.68, 6.7, trimw)]
    for t, w, n in ((1.6, 1.1, 1), (3.7, 1.1, 1), (5.65, 1.1, 1), (7.9, 1.1, 1), (10.0, 1.1, 1), (12.55, 1.95, 2)):
        b += [slab(t - w / 2 - .14, t + w / 2 + .14, -.05, 0, 4.5, 6.25, "#a9886a")] + pane(t, w, 4.65, 6.1, casing, n, d=-.04)
    for t, w, n in ((1.6, 1.1, 1), (3.7, 1.1, 1), (10.0, 1.1, 1), (12.55, 1.95, 2)):
        b += [slab(t - w / 2 - .14, t + w / 2 + .14, -.05, 0, 1.7, 3.35, "#a9886a")] + pane(t, w, 1.8, 3.2, casing, n, d=-.04)
    b += [slab(7.25, 8.45, -.07, 0, .35, 3.35, "#a9886a"), slab(7.35, 8.35, -.1, 0, .4, 2.75, "#6f4426", pattern="timber_upright"), slab(7.35, 8.35, -.1, 0, 2.8, 3.25, "#4a5258")] + stairs(7.1, 8.6, .38, 1, "#a8a29a", d=-.09)
    E6 = ((14.6, 0.0), (14.6, 9.1))                                          # the end to the lane
    b += [on(E6, 0, 9.1, .35, 1.6, "#8f5430", out=.04, pattern="timber_upright"), on(E6, 0, 9.1, 1.6, 1.68, trimw, out=.08), on(E6, 0, .14, 1.68, 6.7, trimw, out=.06), on(E6, 8.96, 9.1, 1.68, 6.7, trimw, out=.06)]
    for y in (4.65, 1.8):
        b += [on(E6, 5.55, 7.45, y - .12, y + 1.6, "#a9886a", out=.05)] + window_on(E6, 6.5, 1.5, y, y + 1.45, casing, out=.08, across=2)
    b += [slab(12.6, 14.45, 9.1, 11.0, 0, 2.5, "#7a4526", pattern="timber_upright"), sheet(12.6, 14.45, 9.1, 11.0, 2.75, 2.5, "#8a4a3a", over=.15)]
    b += [dict(rect_m=[t, t + 1.2, -1.5, -.4], from_m=0, to_m=y, shape="bush", color="#4f6a34", top="#d9b83a") for t, y in ((13.0, 1.0), (10.9, .8))]
    la("245892644", "Piętrowy drewniany dom nad jeziorem, ul. Łabędzia 6",
       "an old timber house of two full storeys by the lake, boarded in wide horizontal boards of honey-brown stain gone grey in "
       "places over a skirting of upright boards: an even row of six windows upstairs in red-brown frames with weathered "
       "casings, the one by the lane double, the boarded door with a light over it in the middle below, a deep boarded eave, a "
       "low roof of pale sheet with three brick chimneys and a boarded porch behind; flowers under the windows. Seen: the long "
       "front, its left part behind a spruce, and the end to the lane, September 2024; the other sides are guesses.",
       colors(plankw, "#9a9890", casing, "#8f8a82", "#6f4426", chimney="#9a5a48", gable=plankw), walls="timber", eave_m=6.8, plinth_m=.35, anchors=dict(front=[22.9893177, 53.8426315]),
       roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.3, rect_m=[0, 14.6, 0, 9.1], color="#9a9890", verge_m=.45)], dormers=[]),
       facades=dict(left=dict(openings=[dict(at_m=4.5, width_m=1.3, sill_m=y, height_m=1.45, frame=casing) for y in (1.8, 4.65)]), back=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.45, frame=casing) for a in (4.0, 7.0, 10.0, 12.8) for y in (1.8, 4.65)])),
       blocks=b, **bare(chimneys=[dict(t_m=4.4, d_m=4.6, top_m=9.1), dict(t_m=8.6, d_m=4.3, top_m=8.8, size_m=[.5, .5]), dict(t_m=11.2, d_m=4.4, top_m=9.2)]))

    ash, band5, night, solar = "#d4d2cc", "#a5a29c", "#3d434a", "#4a4560"
    W5, E5 = ((0.0, 8.1), (0.0, 0.0)), ((8.9, 0.0), (8.9, 8.1))
    b = [slab(0, 8.9, -.02, 0, 4.55, 4.85, band5), on(E5, 0, 8.1, 4.55, 4.85, band5, out=.02), on(W5, 0, 8.1, 4.55, 4.85, band5, out=.02)]
    b += pane(6.1, 1.3, 5.5, 7.0, night, 2) + pane(6.1, 1.3, 2.7, 4.1, night, 2) + [slab(.3, 2.9, -.04, 0, 5.0, 7.5, band5)] + pane(1.6, 1.8, 5.05, 7.2, night, 2, d=-.03)
    b += [slab(-.1, 4.2, -1.5, 0, 0, 4.4, ash), slab(-.2, 4.3, -1.6, 0, 4.4, 4.6, "#8f8c86")] + rail(-.1, 4.2, -1.5, 4.6, 1.0, "#8a8e92", .5, ends=1.4) + pane(2.0, 2.0, 1.8, 3.4, night, 2, d=-1.5) + posts((.0, 4.0), -1.5, 7.4, "#7c8084", .08, 4.6) + [slab(-.05, 4.15, -1.5, -1.42, 7.4, 7.48, "#7c8084")]
    b += window_on(E5, 5.0, .7, 5.6, 7.2, night, across=1) + window_on(E5, 5.0, .7, 2.4, 3.9, night, across=1) + window_on(E5, 6.5, .7, 2.4, 3.9, night, across=1)
    b += [on(W5, 2.8, 7.3, 5.2, 7.35, solar, out=.55, near=.4), on(W5, 5.02, 5.08, 5.2, 7.35, "#8a8e92", out=.58, near=.4)] + [on(W5, 2.8 + .28 * j, 2.83 + .28 * j, 5.2, 7.35, "#2f2c40", out=.57, near=.5) for j in range(1, 16)]
    b += window_on(W5, 1.2, 1.0, 5.4, 6.8, night, across=1) + [p for s in (2.0, 5.9) for p in window_on(W5, s, .8, 7.7, 8.15, night, across=1)]
    la("245892651", "Jasnoszary dom z kolektorami pod okapem, ul. Łabędzia 5",
       "a cube of two storeys in pale grey render with a darker band between the floors, graphite windows and a low hipped roof of "
       "graphite tiles: on the side to the lake street a terrace over a projecting ground floor, on the northern side three tall "
       "slits, and on the southern wall, under the eave, two wide panels of violet solar tubes. Seen: three sides from Łabędzia, "
       "September 2024, the ground floor mostly behind junipers and a clipped hedge; the back is a guess.",
       colors(ash, "#3f474e", night, "#8f8c86", night, chimney="#4a4a4a"), eave_m=8.4, plinth_m=.5, anchors=dict(front=[22.9890709, 53.8427282]),
       roof=dict(overhang_m=.6, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.0, rect_m=[0, 8.9, 0, 8.1], color="#3f474e")], dormers=[]),
       blank=["left", "right"], facades=dict(back=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=night) for a in (2.5, 6.4) for y in (2.6, 5.6)])), blocks=b, **bare(chimneys=[dict(t_m=3.6, d_m=4.6, top_m=11.0)]))

    rough7, wine = "#b9b5b0", "#6a3028"
    b = [slab(4.4, 9.5, -1.0, 0, 0, 4.6, rough7), slab(4.37, 9.53, -1.03, 0, 0, 1.55, "#9a958e"), slab(5.5, 8.4, -1.06, -1.0, .0, 1.4, "#3c302c")] + [slab(5.55 + .3 * j, 5.58 + .3 * j, -1.08, -1.02, 0, 1.4, "#57463f") for j in range(10)]
    b += pane(2.0, 1.7, 5.4, 6.75, WHITE, 2) + pane(2.0, 1.7, 2.65, 3.9, WHITE, 2) + pane(6.8, 1.9, 2.7, 4.05, WHITE, 2, d=-1.0) + pane(6.6, 1.1, 7.75, 8.2, WHITE, 1)
    b += [slab(5.4, 8.7, -.02, 0, 4.7, 7.25, "#a39f99")] + pane(7.05, 2.4, 4.8, 6.95, WHITE, 3, d=-.02) + door(4.05, .6, 1.95, "#4a3a34", y=1.9)
    b += [slab(3.2, 9.6, -1.35, 0, 4.6, 4.78, "#8f8a84")] + slats(3.3, 9.5, -1.3, 4.78, .95, wine, 4) + [slab(3.27, 3.33, -1.3, 0, 5.5, 5.62, wine), slab(9.47, 9.53, -1.3, 0, 5.5, 5.62, wine)]
    b += [slab(.8, 4.4, -1.4, 0, 0, 1.9, "#a8a29a")] + slats(.9, 4.3, -1.35, 1.9, .8, wine, 3) + stairs(-.5, .8, 1.5, 5, "#a8a29a", d=0, deep=.28)
    la("245892653", "Szary dom z balkonem z bordowych desek, ul. Łabędzia 7",
       "a cube of two storeys over a garage in coarse grey roughcast: a wide balcony with a balustrade of wine-red boards before a "
       "recessed glazed wall, a small terrace with the same boards by the door, white windows, a square little window up under the "
       "eave and a hipped roof of pale zinc sheet; a low fence of grey iron panels. Seen: the whole front from Łabędzia, "
       "September 2024; the sides and the back are guesses.",
       colors(rough7, "#c3c7c8", WHITE, "#9a958e", chimney="#b0aba4"), eave_m=8.7, plinth_m=1.5, anchors=dict(front=[22.9893064, 53.8428055]),
       roof=dict(overhang_m=.3, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=10.5, rect_m=[0, 9.5, 0, 12.4], color="#c3c7c8")], dormers=[]),
       facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for a in (4.0, 8.5) for y in (2.7, 5.4)]), back=dict(openings=[dict(at_m=a, width_m=1.4, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.5, 7.0) for y in (2.7, 5.4)])), blank=["right"], blocks=b, **bare(chimneys=[dict(t_m=2.6, d_m=6.5, top_m=11.0)]))

    gr1 = "#b3aca2"
    b = [slab(t, t + .1, -.12, -.02, .3, 8.5, "#a8432f") for t in (.05, 9.95)] + [slab(0, 10.1, -.04, 0, 0, 1.9, "#9f988e")]
    b += [p for t in (2.4, 7.6) for y in (3.0, 5.8) for p in pane(t, 1.5, y, y + 1.4, WHITE, 2)] + stairs(10.3, 11.4, 1.7, 5, "#a59f96", d=3.0) + [slab(10.1, 11.4, 3.0, 4.6, 0, 1.7, "#a59f96")]
    b += spruce(4.6, -3.4, 9.6, 2.5, dark="#4f6f6a", light="#6a8a82")
    la("245892652", "Szary dom za wielkim świerkiem, ul. Łabędzia 1",
       "a cube of two storeys over a basement in weathered grey render with red downpipes at its corners under a low dark roof, "
       "steps up to the door on the northern side; a great blue spruce hides nearly the whole front, behind a fence of brown iron "
       "lattice. Seen: the corners and a strip of the walls either side of the spruce, September 2024; the windows of the front "
       "and the other sides are guesses.",
       colors(gr1, "#4a4a4a", WHITE, "#9f988e", chimney="#a0887a"), eave_m=8.6, plinth_m=.3, anchors=dict(front=[22.9886477, 53.8424797]),
       roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=10.0, rect_m=[0, 10.1, 0, 8.6], color="#4a4a4a")], dormers=[]),
       facades=dict(right=dict(doors=[dict(t_m=3.8, width_m=1.0, height_m=3.7)], openings=[dict(at_m=6.2, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for y in (3.0, 5.8)]),
                    left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.5, 6.0) for y in (3.0, 5.8)]), back=dict(openings=[dict(at_m=a, width_m=1.4, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.6, 7.4) for y in (3.0, 5.8)])), blocks=b, **bare(chimneys=[dict(t_m=5.0, d_m=5.6, top_m=11.0)]))

    lime4, redt = "#e4e5e3", "#a83a34"
    b = pane(8.55, .95, 3.85, 5.05, WHITE, 2) + [slab(7.95, 9.15, -.12, 0, 3.7, 3.78, "#a8a49c")]
    b += [slab(0, 5.6, 15.0, 17.9, 2.9, 5.6, lime4), slab(-.2, 5.8, 14.8, 18.1, 5.6, 5.75, redt), slab(1.1, 5.2, 0, 15.0, 2.8, 2.92, "#8a8680")]
    b += foliage([[.9, 4.4, .1, 2.9], [5.9, 7.3, .1, 2.9]], d=-2.2, size=.6)
    la("440237341", "Biały dom szczytem do zaułka, ul. Łabędzia 4",
       "a low house with its steep gable on the very edge of the lane: rough white plaster, one white window high in the gable, "
       "boarded eaves and a roof of bright red sheet, between tall clipped thujas; a flat part runs beside it on the left. Seen: "
       "the gable and the right slope of the roof, September 2024; the flat part and the yard sides are guesses, their heights "
       "from the GUGiK surface model.",
       colors(lime4, redt, WHITE, "#8a857c"), eave_m=3.95, plinth_m=.3, anchors=dict(front=[22.9889583, 53.8425343]),
       annexes=[dict(rect_m=[-.4, 5.2, -.4, 18.2], height_m=2.8, color=lime4)],
       roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.2, rect_m=[5.2, 10.9, 0, 16.9], color=redt, gable=lime4)], dormers=[]),
       facades=dict(right=side_windows(3.5, 7.5, 12.0)), blank=["left"], blocks=b, **bare(chimneys=[dict(t_m=7.6, d_m=8.0, top_m=6.9)]))

    # --- Żytnia, May 2013, the only photographs of the lane.
    zy = street("ulica Żytnia", "2013-05")
    sid, maroon, wbrn = "#ddd8c6", "#8a3a30", "#7a3e30"
    b = [slab(0, 9.4, 1.66, 1.7, .5, 1.0, "#c9c3b2"), slab(.4, 4.6, 1.64, 1.7, 4.0, 7.0, maroon), slab(0, 4.85, -.2, 1.7, 3.8, 4.0, "#8a5a48")]
    b += pane(2.7, 1.7, 4.3, 6.2, WHITE, 3, d=1.64) + pane(6.9, 1.35, 4.5, 6.1, WHITE, 2, d=1.7) + pane(6.9, 1.15, 1.7, 3.05, WHITE, 2, d=1.7) + pane(2.3, 1.7, 1.2, 2.6, WHITE, 3)
    b += rail(.05, 4.8, -.12, 4.0, 1.0, wbrn, .14, ends=1.7) + [slab(9.28, 9.38, 1.58, 1.68, .3, 7.4, "#7a3a2c")]
    N1 = ((9.4, 1.7), (9.4, 13.5))
    b += [p for s, w, y0, y1 in ((3.0, .7, 5.0, 6.3), (3.4, .6, 1.8, 3.1), (3.2, .5, 7.6, 8.6), (6.4, .5, 7.6, 8.6)) for p in window_on(N1, s, w, y0, y1, wbrn, across=1)]
    zy("439567133", "Dom w kremowym sidingu z czerwoną wnęką, ul. Żytnia",
       "a house of two storeys and an attic clad all over in cream horizontal siding under a low gable roof: upstairs a broad "
       "recess painted brick red with a glazed door, before it a terrace with a brown iron rail on the projecting ground floor, "
       "a white window beside it on each floor; little brown windows in the northern gable. Seen: the front and the northern "
       "side from Żytnia, May 2013; the other sides are guesses, and the house may have changed since. The garage before it is "
       "not on the map and is left out.",
       colors(sid, "#7a6a60", WHITE, "#b5ad9c", chimney="#a8785c", gable=sid), walls="timber", eave_m=7.4, plinth_m=.5, anchors=dict(front=[22.9736635, 53.8415074]),
       annexes=[dict(rect_m=[-.3, 4.85, -.3, 1.7], height_m=3.8, color=sid)],
       roof=dict(overhang_m=.2, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.0, rect_m=[0, 9.4, 1.7, 13.5], color="#7a6a60", verge_m=.12)], dormers=[]),
       facades=dict(back=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame=WHITE) for a in (2.4, 7.0) for y in (1.7, 4.5)])), blank=["left", "right"], blocks=b, **bare(chimneys=[dict(t_m=7.6, d_m=6.8, top_m=10.8), dict(t_m=3.4, d_m=7.2, top_m=10.9)]))
    silb, corrg, ochr = "#cdc4b6", "#6f6a66", "#a59478"
    S7 = ((0.0, 6.0), (0.0, 0.0))                                            # the plastered end towards the garden, on the left
    b = shed(0, 9.9, 0, 6.0, 3.8, 4.95, 4.0, silb, corrg, over=.18, pattern="brick") + [on(S7, 0, 6.0, .2, 3.8, "#dfdcd4", out=.03)] + [on(S7, 4.6, 5.5, .1, 2.1, "#a8322c", out=.06, pattern="timber_upright")] + window_on(S7, 2.4, 1.3, 1.1, 2.2, "#e6e2d8", out=.06)
    zy("439567141", "Warsztat z białej cegły ze ślepą ścianą, ul. Żytnia",
       "a workshop with its blind wall along the lane: white silicate brick in even courses under the edge of a corrugated roof "
       "falling away from the street, the southern end plastered white with a window and a red door. Seen: both walls from "
       "Żytnia, May 2013; the rest is a guess.",
       colors(silb, corrg, "#e6e2d8", "#b0a898"), walls="brick", eave_m=3.8, plinth_m=.1, anchors=dict(front=[22.9738835, 53.8416567]),
       annexes=[dict(rect_m=[2.4, 5.8, 6.0, 7.9], height_m=2.6, color=silb)],
       roof=dict(overhang_m=0, parts=[flat([0, 9.9, 0, 6.0], corrg, 3.82)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    b = [slab(-.1, 5.5, -.15, 10.0, 4.7, 4.85, "#5a3a30"), slab(3.75, 4.75, -.02, 0, 1.68, 2.22, "#8a7a60"), slab(3.85, 4.65, -.05, 0, 1.78, 2.12, "#2a2826")] + [slab(4.0 + .14 * j, 4.03 + .14 * j, -.07, 0, 1.78, 2.12, "#6a6258") for j in range(5)] + [slab(0, 5.4, -.03, 0, 0, .3, "#9a8e7c")]
    zy("439567108", "Warsztat w szorstkim beżowym tynku, ul. Żytnia",
       "the next workshop in the row: a blind wall of coarse beige roughcast with one small barred opening under a brown metal "
       "edge. Seen: the wall to Żytnia, May 2013; the rest is a guess.",
       colors(ochr, "#6a625a", "#5a3a30", "#9a8e7c"), eave_m=4.7, plinth_m=.1, anchors=dict(front=[22.9739441, 53.8417155]),
       roof=dict(overhang_m=0, parts=[flat([0, 5.4, 0, 9.9], "#6a625a", 4.72)], dormers=[]), blank=["left", "back"], facades=dict(right=dict(doors=[dict(t_m=4.0, width_m=2.4, height_m=2.6)], openings=[dict(at_m=7.5, width_m=1.2, sill_m=1.2, height_m=1.0, frame="#e6e2d8")])), blocks=b, **bare())

    ston, cedar, coal = "#c9c9c5", "#8a4a30", "#3a3e42"
    b = [slab(0, 4.8, 4.6, 8.1, 0, 6.6, ston), slab(-.1, 4.9, 4.5, 8.2, 6.6, 6.75, coal), slab(12.6, 17.4, 2.8, 8.1, 0, 6.6, ston), slab(12.5, 17.5, 2.7, 8.2, 6.6, 6.75, coal)]
    b += [dict(on(((0, 0), (17.4, 0)), 4.8, 7.8, .3, 8.75, cedar, out=.04, pattern="timber"), outline_m=[[4.8, .3], [7.8, .3], [7.8, 8.7], [4.8, 6.4]])]
    b += pane(4.35, .7, 3.6, 5.5, coal, 1) + pane(8.35, .75, 3.6, 6.0, coal, 1) + pane(4.35, .7, 1.8, 2.5, "#8a5a3a", 1) + pane(9.5, 3.0, 1.8, 2.5, "#8a5a3a", 3)
    b += [slab(.3, 1.9, 4.54, 4.6, 3.6, 6.2, cedar, pattern="timber")] + pane(1.1, 1.1, 3.7, 5.8, coal, 2, d=4.54) + [slab(0, 1.9, 3.5, 4.6, 3.3, 3.5, "#a8a8a4")] + rail(.05, 1.85, 3.55, 3.5, 1.0, coal, .14, ends=1.0) + [slab(.6, 1.6, 4.55, 4.6, 0, 2.3, cedar)]
    b += [slab(14.8, 17.3, 2.74, 2.8, 3.6, 6.2, cedar, pattern="timber")] + pane(16.0, 1.4, 3.7, 5.8, coal, 2, d=2.74) + [slab(14.6, 17.4, 1.6, 2.8, 3.3, 3.5, "#a8a8a4")] + rail(14.65, 17.35, 1.65, 3.5, 1.0, coal, .14, ends=1.1)
    zy("439567033", "Nowoczesny dom ze szczytem między dwiema kostkami, ul. Żytnia 10",
       "a modern house: a broad white gable with a strip of red-brown boards rising through it from the ground to the slope, "
       "narrow graphite windows either side of the strip and low ones below, and out of either side a flat-roofed cube with a "
       "boarded recess and a balcony. Seen: the northern front and a corner of the eastern side from Żytnia, May 2013, over a "
       "fence of brown boards; the southern side is a guess.",
       colors(ston, "#8a8c8c", coal, "#9a9a96", cedar, chimney="#c9c9c5"), eave_m=4.7, plinth_m=.02, anchors=dict(front=[22.9736835, 53.8408299]),
       roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.0, rect_m=[1.9, 14.6, 0, 8.1], color="#8a8c8c", gable=ston)], dormers=[]),
       facades=dict(back=dict(openings=[dict(at_m=a, width_m=2.2, sill_m=.4, height_m=2.1, frame=coal) for a in (5.0, 9.0, 13.0)])), blank=["left", "right"], blocks=b, **bare(chimneys=[dict(t_m=6.6, d_m=6.0, top_m=9.7), dict(t_m=12.0, d_m=6.4, top_m=8.4)]))

    # The long low building beyond the concrete fence, three outlines on the map.
    whit, but, tin, conc2 = "#dcdcd8", "#e4d6ac", "#c3c8ca", "#a39c90"

    def fence(t0, t1, d=-3.0):
        """The fence of cast concrete panels along the garden: a plain board, a row of pickets and a lattice on top."""
        n = max(1, round((t1 - t0) / 2.05))
        w = (t1 - t0) / n
        parts = []
        for k in range(n):
            a = t0 + w * k
            parts += [slab(a, a + .12, d - .06, d + .06, 0, 1.75, conc2), slab(a + .12, a + w, d - .03, d + .03, 0, .6, conc2), slab(a + .12, a + w, d - .03, d + .03, 1.2, 1.26, conc2), slab(a + .12, a + w, d - .03, d + .03, 1.6, 1.68, conc2)]
            parts += [slab(a + .2 + .17 * j, a + .29 + .17 * j, d - .025, d + .025, .6, 1.2, conc2) for j in range(int((w - .2) / .17))]
            parts += [slab(a + .3 + .34 * j, a + .36 + .34 * j, d - .025, d + .025, 1.26, 1.6, conc2) for j in range(int((w - .3) / .34))]
        return parts

    long = lambda w, c, **k: dict(colors(c, tin, WHITE, "#b5b0a4", "#6a3a30"), **k)  # noqa: E731
    zy("439564756", "Długi budynek pod jasną blachą, część zachodnia, ul. Żytnia",
       "the western part of a long low building beyond a fence of cast concrete panels: blind white walls under a roof of pale "
       "standing-seam sheet with a row of round vents along the ridge, fruit trees before it. Seen: this side from Żytnia, May "
       "2013; the ends and the northern side are guesses.",
       long(16.6, whit), eave_m=3.6, plinth_m=.1, anchors=dict(front=[22.9741762, 53.8410617]),
       roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.4, rect_m=[0, 16.6, 0, 6.6], color=tin, verge_m=[.2, 0])], dormers=[]),
       facades=dict(back=side_windows(3.0, 7.0, 11.0, 14.5)), blank=["left", "right"],
       blocks=[p for t in (3.0, 6.0, 9.0, 12.0) for p in (dict(rect_m=[t, t + .24, 3.18, 3.42], from_m=5.3, to_m=5.75, shape="column", color="#4a4a48", top="#4a4a48"), dict(rect_m=[t - .13, t + .37, 3.05, 3.55], from_m=5.75, to_m=5.95, shape="cone", color="#4a4a48", top="#4a4a48"))] + fence(0, 16.6), **bare())
    k = (5.4 - 3.6) / 3.3
    b = [sheet(.3, 2.6, -.3, 2.9, 3.6 - .3 * k + .3, 3.6 + 2.9 * k + .3, "#aeb2b0", over=.0, thick=.1), slab(.3, 2.6, -.35, -.2, 3.3, 3.72, "#9aa09e")] + rail(.35, 2.6, -.42, 3.9, .3, "#7a7e80", .16)
    b += [slab(.55, 1.35, -.05, 0, .2, 2.75, "#d9d2c0"), slab(.62, 1.28, -.08, 0, .2, 2.05, "#5a2e26"), slab(.62, 1.28, -.08, 0, 2.1, 2.68, "#c9ccc8"), slab(.02, .12, -.12, -.02, 0, 3.4, "#6a6e6e"), slab(2.75, 2.85, -.12, -.02, 0, 3.4, "#6a6e6e")]
    zy("439564782", "Długi budynek pod jasną blachą, część środkowa ze świetlikiem, ul. Żytnia",
       "the middle part of the long building, in butter yellow: a brown door under a tall light and over it a slope of ribbed "
       "translucent sheet raised above the roof with a snow rail along its edge. Seen: this side from Żytnia, May 2013; the "
       "northern side is a guess.",
       long(9.0, but), eave_m=3.6, plinth_m=.1, anchors=dict(front=[22.9743362, 53.8409982]),
       roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.4, rect_m=[0, 9.0, 0, 6.6], color=tin, verge_m=0)], dormers=[]),
       facades=dict(back=side_windows(2.5, 6.5)), blank=["left", "right"], blocks=b + fence(0, 9.0), **bare())
    zy("439564757", "Długi budynek pod jasną blachą, część wschodnia, ul. Żytnia",
       "the eastern part of the long building: butter yellow walls with a brown door under the same roof of pale sheet. Seen: this "
       "side at a slant from Żytnia, May 2013; the end and the northern side are guesses.",
       long(12.8, but), eave_m=3.6, plinth_m=.1, anchors=dict(front=[22.9744721, 53.8409443]),
       roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.3, rect_m=[0, 12.8, 0, 6.6], color=tin, verge_m=[0, .2])], dormers=[]),
       facades=dict(back=side_windows(3.0, 9.0), right=side_windows(3.3)), blank=["left"], blocks=door(2.7, .8, 2.3, "#5a2e26", y=.2) + pane(7.4, .9, 1.2, 2.1, WHITE, 1) + fence(0, 12.8), **bare())

    # --- Łanowa 6, at the back of the yard, May 2013.
    ln = street("ulica Łanowa", "2013-05")
    bg, grs, stl = "#cdb68a", "#9fa3a4", "#5a2f28"
    b = [slab(-.2, 29.5, -.3, 6.4, 5.35, 5.5, grs), sheet(-.0, 29.3, 0, 6.2, 5.5, 5.95, grs, over=.3)]
    for t0 in (0, 9.6, 19.2):
        b += pane(t0 + .7, .65, 3.6, 4.75, WHITE, 1) + pane(t0 + 4.5, 1.3, 3.55, 4.7, WHITE, 2) + door(t0 + 2.8, .9, 2.0, stl, y=2.6) + pane(t0 + 4.6, 1.2, 1.0, 2.2, WHITE, 2) + pane(t0 + 7.4, 1.3, 3.55, 4.7, WHITE, 2) + pane(t0 + 7.4, 1.3, 1.0, 2.2, WHITE, 2)
        b += door(t0 + 2.4, .8, 2.0, stl) + [slab(t0 + 1.3, t0 + 3.5, -1.1, 0, 2.45, 2.58, stl)] + rail(t0 + 1.3, t0 + 3.5, -1.05, 2.58, .95, stl, .2)
        b += [slab(t0 + 1.3 - .3 * (j + 1), t0 + 1.3 - .3 * j, -1.1, -.2, 2.58 - .24 * (j + 1), 2.62 - .24 * (j + 1), stl) for j in range(8)] + [slab(t0 + .1 + 1.0 * j, t0 + .16 + 1.0 * j, -1.1, -1.04, 0, 2.2 + .5 * j, stl) for j in range(2)]
        b += [slab(t0 + 2.6, t0 + 3.2, 1.6, 2.2, 5.6, 6.7, "#a8987a")]
    ln("439564957", "Beżowy piętrowy budynek z zewnętrznymi schodami, w głębi przy ul. Łanowej 6",
       "a long low building of two storeys at the back of the yard: beige render, white windows, a flight of brown steel steps up "
       "to a door on the upper floor and another door below it, a shallow roof of grey ribbed sheet. Seen: its left five metres "
       "between Łanowa 4 and 6, May 2013; the rest is guessed as a repeat of the same bay.",
       colors(bg, grs, WHITE, "#a8987a", stl), eave_m=5.3, plinth_m=.2, anchors=dict(front=[22.9743882, 53.8414993]),
       annexes=[dict(rect_m=[29.3, 37.8, -.3, 6.6], height_m=2.8, color=bg)],
       roof=dict(overhang_m=0, parts=[flat([0, 29.3, 0, 6.3], grs, 5.35)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Brzostowskiego 5: the front of the frame faces Jarzębinowa, the right side Brzostowskiego.
    bz = street("ulice Jarzębinowa i Brzostowskiego", "2013-05 and 2026-05")
    brd, gph, yel, rub, balc = "#6e3a28", "#474342", "#e0cf92", "#e2dfd6", "#93502f"
    b = [slab(3.6, 15.4, -.05, 0, 3.55, 6.0, brd, pattern="timber"), dict(on(((3.6, 0), (15.4, 0)), 0, 11.8, 6.0, 10.6, brd, out=.05, pattern="timber"), outline_m=[[.35, 6.0], [11.45, 6.0], [5.9, 10.6]])]
    b += pane(6.6, 1.6, 4.1, 5.5, WHITE, 2, d=-.05) + pane(12.7, 1.5, 4.1, 5.5, WHITE, 2, d=-.05) + pane(8.0, 1.5, 6.6, 8.6, WHITE, 2, d=-.05) + pane(10.6, 1.5, 6.6, 8.6, WHITE, 2, d=-.05)
    b += [slab(4.3, 14.7, -1.5, 0, 5.95, 6.15, "#4a2a20")] + slats(5.2, 13.8, -1.45, 6.15, 1.0, balc, 4)
    b += [dict(on(((3.6, -1.5), (15.4, -1.5)), 0, 11.8, 8.7, 10.9, "#a8683c", out=.03, pattern="timber"), outline_m=[[3.05, 8.65], [8.75, 8.65], [5.9, 10.85]]), slab(7.1, 11.9, -1.5, 0, 8.7, 8.8, "#4a2a20")]
    b += pane(7.2, 2.8, .15, 2.4, WHITE, 3) + pane(12.7, 1.5, .15, 2.4, WHITE, 2) + [slab(5.7, 8.7, -.1, 0, 2.4, 2.65, "#eceae4"), slab(11.85, 13.55, -.1, 0, 2.4, 2.65, "#eceae4")]
    b += [slab(3.0, 12.0, -2.2, -2.08, 2.85, 3.0, balc), slab(3.0, 12.0, -.1, -.05, 3.2, 3.4, balc)] + posts((3.1, 6.2, 9.2, 11.9), -2.2, 2.85, balc) + [slab(t, t + .08, -2.2, -.05, 3.0, 3.12, balc) for t in [3.1 + .72 * j for j in range(13)]]
    b += [slab(0, 3.6, 0, 1.5, 0, 2.9, yel), slab(0, .5, 0, .5, 2.9, 5.7, "#9a6a4c", pattern="brick"), slab(0, 3.6, 1.45, 1.5, 2.9, 5.7, "#8a5a44", pattern="brick")] + slats(.5, 3.5, .1, 2.95, .95, balc, 3) + pane(2.3, 1.2, 3.8, 5.0, WHITE, 1, d=1.45)
    L5 = ((0.0, 14.6), (0.0, 0.0))                                           # the yellow gable, on the left
    b += [dict(on(L5, 0, 13.1, 5.9, 10.7, yel, out=.02), outline_m=[[.2, 5.9], [12.9, 5.9], [6.5, 10.7]])] + [p for s in (5.0, 8.2) for y in (3.9, 6.8) for p in window_on(L5, s, .95, y, y + 1.4, WHITE, out=.05)] + [p for s in (5.0, 8.2) for p in window_on(L5, s, 1.0, 1.0, 2.3, WHITE, out=.05)]
    R5 = ((15.4, 0.0), (15.4, 14.6))                                         # the long side to Brzostowskiego
    b += [on(R5, 0, 14.6, 3.55, 5.75, brd, out=.05, pattern="timber"), on(R5, 3.4, 14.6, 3.35, 3.55, "#4a2a20", out=1.3)] + [on(R5, 3.4, 14.6, 3.7 + .24 * j, 3.82 + .24 * j, "#7a4434", out=1.28, near=1.22) for j in range(4)] + [on(R5, s, s + .1, 3.5, 5.7, "#7a4434", out=1.3, near=1.2) for s in (3.45, 7.2, 10.9, 14.45)]
    b += window_on(R5, 7.0, 1.6, 4.15, 5.5, WHITE, out=.09) + window_on(R5, 13.0, 1.7, 4.15, 5.5, WHITE, out=.09) + window_on(R5, 10.3, .9, 3.6, 5.6, WHITE, out=.09, across=1) + [p for s in (4.0, 8.0, 12.0) for p in window_on(R5, s, 1.2, 1.0, 2.2, WHITE, out=.04)]
    for d in (6.0, 12.0):
        b += [slab(11.4, 13.9, d - 1.1, d + 1.1, 6.6, 8.3, "#54392e", pattern="timber"), tent(10.2, 14.4, d - 1.55, d + 1.55, 8.25, 9.75, "#54392e", gph)] + window_on(((13.9, d - 1.1), (13.9, d + 1.1)), 1.1, 1.3, 7.0, 8.15, WHITE, out=.05)
    bz("237779611", "Dom z brązowych desek z głębokim szczytem, ul. Brzostowskiego 5",
       "a large house under one great roof of graphite tiles: white render below and dark brown horizontal boards above, a deep "
       "overhanging gable with a balcony of orange-brown planks across it and a boarded peak, a timber pergola along the ground "
       "floor, a wing with a yellow gable and a loggia on a pier of brown brick; on the side to Brzostowskiego a boarded gallery "
       "and two dormers, two chimneys of red brick. Seen: the fronts to Jarzębinowa, May 2013, and to Brzostowskiego, May 2026; "
       "the northern side is a guess.",
       colors(rub, gph, WHITE, "#b5b0a4", balc, chimney="#a04a38", gable=yel), eave_m=5.9, plinth_m=.02, anchors=dict(front=[22.9861766, 53.8364651]),
       annexes=[dict(rect_m=[-.3, 3.6, -.3, 1.5], height_m=.1, color="#b5b0a4", top="#b5b0a4")],
       roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.1, rect_m=[3.6, 15.4, 0, 14.6], color=gph, gable=rub, verge_m=[1.7, .5]),
                                       dict(kind="gable", ridge="parallel", ridge_m=10.95, rect_m=[0, 9.5, 1.5, 14.6], color=gph, gable=yel, verge_m=[.9, 0])], dormers=[]),
       blank=["left", "right"], facades=dict(back=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.5, 12.0) for y in (1.0, 4.0)])), blocks=b, **bare(chimneys=[dict(t_m=9.5, d_m=6.2, top_m=12.0, size_m=[.7, 1.3]), dict(t_m=9.5, d_m=11.0, top_m=12.0, size_m=[.7, 1.3])]))

    # --- Mazurska 4, a plain building: signs and house colours left out.
    mz = street("ulica Mazurska", "2024-07")
    dk, pl4, gl4, fr4 = "#54575b", "#a9abab", "#4b565c", "#3a3d40"
    b = [slab(.0, 13.9, -.5, 25.8, 6.0, 7.4, dk), slab(0.02, 13.88, -.48, 0, 3.6, 6.0, dk), slab(13.9, 35.2, -.03, 0, 3.6, 6.0, dk), slab(13.9, 35.2, 0, .5, 6.0, 6.6, dk), slab(35.2, 64.1, -.6, 14.0, 6.0, 7.6, pl4), slab(35.2, 64.1, -.6, 0, 3.55, 6.0, pl4)]
    b += [slab(t, t + .03, -.52, -.48, 3.6, 7.4, "#46494d") for t in [.9 * j for j in range(1, 15)]] + [slab(t, t + .03, -.05, 0, 3.6, 6.0, "#46494d") for t in [14.2 + .9 * j for j in range(23)]]
    b += [slab(t, t + .04, -.62, -.58, 3.55, 7.6, "#85888a") for t in [35.2 + 3.2 * j for j in range(1, 9)]] + [slab(35.2, 64.1, -.62, -.58, y, y + .04, "#85888a") for y in (4.9, 6.25)]
    b += [slab(0, 5.0, -.04, 0, .1, 3.6, dk), slab(5.0, 13.8, -.06, 0, .1, 3.5, fr4)] + [slab(5.1 + 1.74 * j, 6.75 + 1.74 * j, -.1, 0, .25, 3.35, gl4) for j in range(5)]
    b += [slab(14.4, 34.6, -.06, 0, .1, 3.4, fr4)] + [slab(14.5 + 2.02 * j, 16.4 + 2.02 * j, -.1, 0, .25, 2.7, gl4) for j in range(10)] + [slab(14.5 + 2.02 * j, 16.4 + 2.02 * j, -.1, 0, 2.8, 3.3, "#8a8e90") for j in range(10)]
    b += [slab(37.4, 63.7, -.06, 0, .1, 3.5, fr4)] + [slab(37.5 + 1.87 * j, 39.25 + 1.87 * j, -.1, 0, .3, 3.35, gl4) for j in range(14)]
    b += [slab(t, t + 3.4, -.9, -.8 + .0, 4.3 + .14 * j, 4.36 + .14 * j, "#33363a") for t in (15.2, 22.0, 30.0) for j in range(5)] + [slab(t + s, t + s + .06, -.9, 0, 4.3, 4.95, "#33363a") for t in (15.2, 22.0, 30.0) for s in (0, 3.34)]
    mz("439564703", "Płaski pawilon handlowy z szarych płyt, ul. Mazurska 4",
       "a long flat row of shops: at its left end a box of dark grey panels standing forward, a lower dark stretch with a "
       "continuous line of shop windows and slatted awnings, and a taller part of pale grey cassettes over a glass wall. Seen: "
       "the front from Mazurska, July 2024, the middle behind a clipped yew; all signs and house colours are left out; the sides, "
       "the back and the rear wing are guesses, their heights from the GUGiK surface model.",
       colors(pl4, "#8a8c8c", fr4, "#6a6c6e"), eave_m=6.0, plinth_m=.1, anchors=dict(front=[22.9711410, 53.8381190]),
       annexes=[dict(rect_m=[-.5, 9.4, 25.8, 44.8], height_m=4.3, color=pl4)],
       roof=dict(overhang_m=0, parts=[flat([0, 64.1, 0, 25.8], "#8a8c8c", 6.05)], dormers=[]), blank=["left", "right"],
       facades=dict(back=dict(doors=[dict(t_m=a, width_m=1.6, height_m=2.4) for a in (8.0, 20.0, 32.0, 44.0)])), blocks=b, **bare())

    # --- The two blocks of flats by Jarzębinowa, five storeys each.
    jz = street("ulica Jarzębinowa", "2024-09 and 2023-10")

    def block5(W, wall, strip, stairs_at, offsets, top, pitch, high, entry):
        """A front of five storeys: vertical strips with little landing windows over the entrances, pairs of windows between."""
        parts, floors = [slab(0, W, -.04, 0, 0, 1.0, "#a5a298")], [top - pitch * k for k in range(5)]
        parts += [slab(-.06, W + .06, -.1, .2, high - .2, high, "#9a9c98")]
        for c in stairs_at:
            parts += [slab(c - 1.55, c + 1.55, -.03, 0, 1.0, high - .2, strip)] + [p for y in floors[:4] for p in pane(c, .85, y - .75, y - .05, WHITE, 1, d=-.03)]
            parts += [slab(c - 1.5, c + 1.5, -1.8, 0, 0, 2.5, entry), slab(c - 1.7, c + 1.7, -2.0, 0, 2.5, 2.65, "#54443c"), slab(c - .7, c + .7, -1.84, -1.8, .05, 2.1, "#4a3a34"), slab(c - .6, c + .6, -1.87, -1.8, .9, 2.0, GLASS)]
        ts = sorted({round(c + o, 2) for c in stairs_at for o in offsets if .9 < c + o < W - .9})
        ts = [t for k, t in enumerate(ts) if k == 0 or t - ts[k - 1] > 1.9]
        parts += [p for t in ts for y in floors for p in pane(t, 1.45, y, y + 1.45, WHITE, 2)] + [slab(t - .3, t + .3, -.05, 0, .35, .65, "#4a4e50") for t in ts]
        parts += [slab(t - .08, t + .08, -.04, 0, high - .75, high - .55, "#5a5c5a") for t in ts]
        return parts, floors

    def rear(W, floors, bars):
        """The far side of such a block: windows and stacks of balconies."""
        return [dict(at_m=a, width_m=1.5, sill_m=y, height_m=1.45, frame=WHITE) for a in [2.0 + 3.3 * k for k in range(int((W - 3) / 3.3))] for y in floors]

    pal, apri, rust4 = "#dbdcc0", "#d9a878", "#7a4030"
    b, fl = block5(50.4, pal, apri, (9.6, 26.8, 43.6), (-7.6, -5.0, -2.75, 2.75, 5.3, 7.9), 12.95, 2.75, 15.6, rust4)
    jz("237779578", "Blok w bladej zieleni z morelowymi pasami, ul. Chreptowicza 23",
       "a block of flats of five storeys insulated in pale green-cream render with three upright apricot strips over the "
       "entrances, small landing windows in them, red-brown entrance boxes and white windows in even rows. Seen: the long front "
       "from Jarzębinowa, September 2024, partly behind maples and at a slant, so the spacing of the windows is read off its "
       "middle part and repeated; the ends and the back with its balconies are guesses.",
       colors(pal, "#8a8c88", WHITE, "#a5a298", rust4), eave_m=15.4, plinth_m=.3, anchors=dict(front=[22.9820723, 53.8369678]),
       roof=dict(overhang_m=0, parts=[flat([0, 50.4, 0, 10.1], "#8a8c88", 15.5)], dormers=[]),
       facades=dict(back=dict(openings=rear(50.4, fl, apri), balconies=[dict(t_m=a, width_m=2.9, level_m=y - .85, depth_m=1.1) for a in (6.95, 20.15, 33.35, 43.25) for y in fl[:4]]), left=dict(plain=True), right=dict(plain=True)), blocks=b, **bare(chimneys=[dict(t_m=t, d_m=5.0, top_m=16.6, size_m=[1.6, .6]) for t in (5.0, 18.0, 31.0, 46.0)]))
    grb, mint5 = "#c9c4b4", "#bcd2ac"
    b, fl = block5(48.7, grb, mint5, (8.9, 23.3, 37.7), (-5.9, -3.1, 2.15, 4.95, 8.35), 13.4, 2.7, 16.0, "#8fae84")
    b += [slab(26.0, 26.06, 4.0, 4.06, 16.0, 21.0, "#7a7e80")]
    jz("237779559", "Blok w szarym beżu z zielonymi pasami, ul. Chreptowicza 25",
       "a block of flats of five storeys insulated in grey-beige render with pale green strips over its three entrances, white "
       "windows in even rows and a line of small vents under the roof, a mast on it. Seen: the northern front from Jarzębinowa, "
       "October 2023, between a pine, a larch and rowans, so part of the spacing is repeated from the middle; the ends and the "
       "back with its balconies are guesses.",
       colors(grb, "#8a8c88", WHITE, "#a5a298", "#8fae84"), eave_m=15.8, plinth_m=.3, anchors=dict(front=[22.9827406, 53.8367764]),
       roof=dict(overhang_m=0, parts=[flat([0, 48.7, 0, 10.0], "#8a8c88", 15.9)], dormers=[]),
       facades=dict(back=dict(openings=rear(48.7, fl, mint5), balconies=[dict(t_m=a, width_m=2.9, level_m=y - .85, depth_m=1.1) for a in (6.95, 20.15, 33.35, 43.25) for y in fl[:4]]), left=dict(plain=True), right=dict(plain=True)), blocks=b, **bare(chimneys=[dict(t_m=t, d_m=5.0, top_m=17.0, size_m=[1.6, .6]) for t in (5.0, 17.0, 31.0, 44.0)]))

    # --- Kwaśna, the kiosk by the crossing and the peach cube, September 2024.
    kw = street("ulica Kwaśna", "2024-09")
    sw, ribw, awn = "#e8e8e4", "#c5cccf", "#5a3e32"
    b = [slab(-.05, 9.85, -.06, 5.55, 2.9, 3.6, ribw, pattern="timber_upright"), slab(.8, 5.4, -.1, -.06, 3.45, 4.0, "#dcdcd4"), slab(0, 9.8, -.03, 0, 0, .25, "#8a867e")]
    b += [sheet(1.9, 6.0, -.95, -.06, 2.72, 3.1, awn, over=.0), slab(1.9, 6.0, -.98, -.9, 2.6, 2.74, awn)] + pane(2.1, .9, 1.4, 2.5, WHITE, 1, glass="#c9b45a") + pane(4.6, 1.2, 1.3, 2.6, WHITE, 1, glass="#c9b45a")
    b += [slab(2.8, 3.7, -.05, 0, .35, 2.6, "#f1f1ee"), slab(2.95, 3.55, -.08, 0, 1.5, 2.45, GLASS), slab(1.0, 4.4, -1.4, 0, 0, .35, "#a8a49c"), slab(.7, 2.6, -1.9, -1.4, 0, .17, "#a8a49c")] + [slab(2.3, 2.35, -1.35, -1.3, .35, 1.3, "#7a4434"), slab(2.3, 2.35, -1.35, 0, 1.25, 1.31, "#7a4434")]
    kw("1135268054", "Kiosk w białym sidingu z daszkiem, ul. Kwaśna przy Kopernika",
       "a small shop kiosk by the crossing: white horizontal siding, a fascia of white ribbed sheet and an empty old signboard, a "
       "white glazed door between two windows with yellow blinds up a concrete step, under a little awning of brown sheet tiles. "
       "Seen: the front and the left corner from Kwaśna, September 2024; the signs are left out; the back is a guess.",
       colors(sw, "#8a8c8c", WHITE, "#8a867e"), walls="timber", eave_m=2.9, plinth_m=.05, anchors=dict(front=[22.9744947, 53.8457573]),
       roof=dict(overhang_m=0, parts=[flat([0, 9.8, 0, 5.5], "#8a8c8c", 3.5)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    pch, pch2, iron = "#dfbf98", "#d8a878", "#4a2a24"
    b = [slab(0, 9.1, -.04, 0, 0, 1.0, "#7a5648"), slab(3.8, 8.95, -1.4, 0, .75, .95, "#cfc6b6"), slab(3.8, 8.95, -1.36, 0, 0, .75, "#8a6656"), slab(3.8, 9.0, -1.45, 0, 3.55, 3.85, pch), slab(3.8, 4.25, -1.4, -.95, .95, 3.55, pch), slab(8.75, 8.95, -1.4, 0, .95, 3.55, pch), slab(4.25, 8.75, -.03, 0, .95, 3.55, pch2)]
    b += pane(5.75, 1.7, 1.0, 3.1, WHITE, 2, d=-.03) + pane(2.4, 1.4, 1.75, 3.15, WHITE, 2) + pane(2.4, 1.4, 4.5, 5.9, WHITE, 2) + pane(6.0, 1.8, 3.9, 6.0, WHITE, 2)
    b += rail(3.85, 8.95, -1.4, 3.85, 1.05, iron, .14, ends=1.35) + rail(5.3, 8.7, -1.36, .95, .95, iron, .14) + stairs(4.3, 5.25, .75, 4, "#cfc6b6", d=-1.4)
    b += [p for t in (6.4, 7.9) for y in (1.4, 4.35) for p in (slab(t - .17, t + .17, (-1.42 if y < 3 else -1.46), (-1.32 if y < 3 else -1.36), y - .03, y + .03, iron), slab(t - .03, t + .03, (-1.42 if y < 3 else -1.46), (-1.32 if y < 3 else -1.36), y - .17, y + .17, iron))]
    kw("439609928", "Brzoskwiniowy dom z loggią i kutym balkonem, ul. Kwaśna przy Zygmuntowskiej",
       "a cube of two storeys in peach render on a brown foot: on the right a loggia between two piers up a few pale steps, over it a "
       "balcony, both with railings of wrought iron with curled hearts, white windows, a thin dark eave. Seen: the front from "
       "Kwaśna, September 2024, its left third behind a cherry tree and guessed after the right; the sides and the back are "
       "guesses.",
       colors(pch, "#5a4a44", WHITE, "#7a5648", chimney="#a8785c"), eave_m=7.5, plinth_m=.9, anchors=dict(front=[22.9730159, 53.8445350]),
       roof=dict(overhang_m=.25, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.2, rect_m=[0, 9.1, 0, 8.3], color="#5a4a44")], dormers=[]),
       facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.4, 6.0) for y in (1.8, 4.6)]), right=dict(openings=[dict(at_m=4.2, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for y in (1.8, 4.6)]), back=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.4, 6.6) for y in (1.8, 4.6)])),
       blocks=b, **bare(chimneys=[dict(t_m=4.6, d_m=4.6, top_m=9.9)]))

    # --- Chwalczewskiego, Rybacka 11, Mostowa 40 and the yard of Portowa 50.
    cw = street("ulica Piotra Chwalczewskiego", "2013-05")
    ecr, brt = "#d5ccb4", "#4a3c36"
    b = [slab(0, 13.2, -.04, 0, 0, 1.3, "#8a5444", pattern="brick")] + [p for y0, y1, w, t in ((3.6, 4.5, 1.6, 6.3), (6.3, 7.2, 1.6, 6.3), (9.1, 10.0, 1.1, 6.1)) for p in pane(t, w, y0, y1, "#5a3a30", 1 if w > 1.5 else 2)]
    cw("247013809", "Trzykondygnacyjny dom ze spokojnym szczytem, ul. Chwalczewskiego 5",
       "a tall house of three storeys in cream render on a foot of red brick, its broad low gable to the side street almost blank: "
       "three small brown windows one above another, wide brown eaves, a roof of dark brown tiles with a lower cross wing on the "
       "left and two chimneys. Seen: the gable from Chwalczewskiego, May 2013, over a garden; the other sides are guesses.",
       colors(ecr, brt, "#5a3a30", "#8a5444", chimney="#54443e"), eave_m=8.8, plinth_m=.2, anchors=dict(front=[22.9782773, 53.8477341]),
       roof=dict(overhang_m=.7, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.4, rect_m=[0, 13.2, 0, 8.3], color=brt, gable=ecr), dict(kind="gable", ridge="parallel", ridge_m=11.1, rect_m=[0, 6.6, 1.0, 7.3], color=brt, gable=ecr, verge_m=[.8, 0])], dormers=[]),
       facades=dict(left=dict(openings=[dict(at_m=4.1, width_m=1.8, sill_m=y, height_m=1.4, frame="#5a3a30") for y in (1.6, 4.3, 7.0)], balconies=[dict(t_m=4.1, width_m=3.6, level_m=4.1, depth_m=1.1)]),
                    right=dict(openings=[dict(at_m=4.1, width_m=1.4, sill_m=y, height_m=1.4, frame="#5a3a30") for y in (1.6, 4.3, 7.0)]), back=dict(openings=[dict(at_m=a, width_m=1.4, sill_m=y, height_m=1.4, frame="#5a3a30") for a in (3.0, 9.8) for y in (1.6, 4.3, 7.0)])),
       blocks=b, **bare(chimneys=[dict(t_m=5.2, d_m=4.6, top_m=12.4), dict(t_m=8.2, d_m=3.8, top_m=12.0)]))

    ry = street("ulica Rybacka", "2024-09")
    wsh, oxr, wbr = "#eceae6", "#8f4c42", "#6a4a3e"
    b = [p for t, w in ((2.85, 1.5), (9.95, 1.0)) for p in [slab(t - w / 2 - .1, t + w / 2 + .1, -.05, 0, .75, 2.4, wbr)] + pane(t, w, .85, 2.3, WHITE, 2, d=-.04)] + door(6.9, .85, 2.15, "#7a4a34", y=.15) + [slab(6.2, 7.6, -.9, 0, 0, .15, "#a8a29a"), slab(-.06, .1, -.1, -.02, 0, 3.6, wbr)]
    b += [on(((5.0, -.5), (6.0, -.5)), 0, 1.0, 2.95, 3.95, "#d8d8d4", out=.08) | dict(outline_m=[[.3, 2.95], [.7, 2.95], [1.0, 3.25], [1.0, 3.65], [.7, 3.95], [.3, 3.95], [0, 3.65], [0, 3.25]])]
    ry("245946556", "Niski biały dom pod czerwoną blachą, w głębi ogrodu, ul. Rybacka 11",
       "a low white house at the far end of an orchard: rough white walls, two white windows of small lights in brown casings and "
       "a brown door between them, a tall roof of red-brown sheet peeling here and there, one brick chimney and an old white "
       "satellite dish on the eave. Seen: the front from Rybacka, September 2024, between two little apple trees; the wing behind "
       "and the other sides are guesses.",
       colors(wsh, oxr, WHITE, "#a8a29a", chimney="#8a5a48"), eave_m=3.8, plinth_m=.02, anchors=dict(front=[22.9859771, 53.8458861]),
       roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.2, rect_m=[0, 11.7, 0, 6.4], color=oxr, gable=wsh, verge_m=.15), dict(kind="gable", ridge="perpendicular", ridge_m=5.7, rect_m=[3.0, 7.4, 3.0, 9.3], color=oxr, gable=wsh, verge_m=[0, .2])], dormers=[]),
       facades=dict(left=side_windows(3.0, height=1.2), right=side_windows(3.2, height=1.2)), blocks=b, **bare(chimneys=[dict(t_m=4.5, d_m=3.0, top_m=7.0, size_m=[.6, .6])]))

    mo = street("ulica Mostowa", "2024-07")
    drk, brc = "#4a3026", "#6f4c3e"
    b = gate(9.4, 2.2, 2.2, "#3a251d") + [slab(.0, 12.3, -.04, 0, 1.95, 2.05, "#38241c")]
    mo("440236517", "Ciemna szopa z desek pod brązową blachą, przy ul. Mostowej 40",
       "a long shed at the back of a sandy yard by the river: walls of dark brown boards and a high roof of brown corrugated "
       "sheet, shrubs before its left end. Seen: the long side from Mostowa, July 2024, over sunshades and a kiosk; the gate, the "
       "ends and the back are guesses.",
       colors(drk, brc, "#38241c", "#6a645c"), walls="timber", eave_m=3.9, plinth_m=.15, anchors=dict(front=[22.9834880, 53.8469608]),
       roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.3, rect_m=[0, 12.3, 0, 5.5], color=brc, gable=drk)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    po = street("ulica Portowa", "2024-09")
    wh5, rdb, brg = "#e6e3da", "#a4503c", "#8a3428"
    b = [slab(0, 19.7, 8.86, 8.9, 0, 3.0, rdb), slab(0, 19.7, 8.9, 14.7, 5.2, 5.5, wh5), sheet(0, 19.7, 8.9, 14.7, 5.5, 6.2, "#7a7c7c", over=.25), slab(19.7, 31.6, 7.96, 8.0, 0, 3.2, rdb), slab(19.7, 31.6, 8.0, 14.7, 5.2, 5.25, wh5), sheet(19.7, 35.5, 8.0, 14.7, 5.26, 5.9, "#5a5e62", over=.25)]
    b += [p for t in (2.2, 5.4, 8.6, 11.8, 15.0) for p in gate(t, 2.5, 2.4, brg, d=8.86) + [slab(t - .02, t + .02, 8.76, 8.86, .05, 2.37, "#5a201a")]] + [p for t in (3.8, 10.2, 16.6) for p in pane(t, 1.8, 3.6, 4.5, DARK, 2, d=8.9)]
    b += pane(23.2, .8, 1.0, 2.5, WHITE, 1, d=7.96) + gate(24.15, .85, 2.3, brg, d=7.96) + gate(26.2, 2.3, 2.7, brg, d=7.96) + gate(29.4, 2.3, 2.7, brg, d=7.96) + pane(23.7, 1.7, 2.75, 3.1, WHITE, 2, d=7.96) + pane(25.0, 2.3, 4.0, 4.7, DARK, 2, d=8.0) + pane(29.2, 2.3, 4.0, 4.7, DARK, 2, d=8.0)
    b += [sheet(20.4 + 1.1 * j, 21.4 + 1.1 * j, 8.6, 10.3, 5.46, 5.62, "#20262e", over=0, thick=.05) for j in range(10)]
    po("439595294", "Czerwono-białe warsztaty w podwórzu, ul. Portowa 50",
       "a row of yard workshops behind Portowa 50 and 52: white walls above and brick-red below, pairs of red boarded gates, a dark "
       "ribbon window under the eave, solar panels on the roof of the taller part. Seen: two slices of the front between the "
       "houses from Portowa, September 2024; the rest of the row is guessed after them.",
       colors(wh5, "#6a6e70", DARK, "#8a6a5c", brg), eave_m=5.2, plinth_m=.05, anchors=dict(front=[22.9879884, 53.8469221]),
       annexes=[dict(rect_m=[31.3, 36.2, -.3, 8.0], height_m=3.6, color=rdb)],
       roof=dict(overhang_m=0, parts=[flat([0, 35.5, 8.0, 14.7], "#6a6e70", 5.21)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    return unlined(out)
