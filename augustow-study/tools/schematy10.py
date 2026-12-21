"""Buildings that took their look from the generic recipe, read off Street View (round ten): the whole of Jasna, a lane of
small old timber and rendered houses between Nowomiejska and the allotments, and further lesser streets nearby. The plans
from the map, the eaves and ridges from the GUGiK surface model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import rail, stairs, writers
from schematy8 import BROWN, WHITE, balcony, pane, slab, view
from schematy9 import lean
from cegla import banded_brick

DATES = {"440236666": (1930, 1960, "old low house in rough grey render under red sheet"),
         "440237657": (1930, 1960, "old timber house boarded in red-brown with a wall dormer and a porch"),
         "440236311": (1930, 1965, "old timber house boarded in ochre, of two wings"),
         "440236211": (1930, 1965, "old low house with a boarded gable under red sheet"),
         "440236565": (1950, 1975, "low house in pale siding under silver sheet"),
         "440237578": (1950, 1975, "low rendered house under grey sheet"),
         "440237553": (1925, 1955, "old timber house boarded upright in teal, its gable to the street"),
         "440237175": (1970, 1990, "house of two storeys with a long balcony and outside steps"),
         "440237638": (1960, 1990, "house of two storeys clad in cream siding, its gable to the street"),
         "440237297": (1985, 2005, "house of two storeys under a steep tiled roof with a cross gable"),
         "440236918": (1990, 2010, "low white house under a dark roof with skylights"),
         "440237383": (1975, 1995, "house of three storeys under a low hipped roof"),
         "440237615": (1930, 1965, "old timber house boarded in red"),
         "440237142": (1970, 1990, "cube of two storeys with a balcony on two columns over the porch"),
         "440237060": (1930, 1965, "old timber house boarded in red-brown under corrugated sheet"),
         "440236299": (1950, 1980, "house clad in honey-coloured log boards, its gable to the street"),
         "440237622": (1960, 1990, "low white house under a hipped roof of brown tiles with a front cross gable"),
         "1106005609": (1960, 1990, "house with its gable to the street and a wall dormer on its side"),
         "440236550": (1970, 2000, "low rendered annex under a flat roof"),
         "440236486": (1970, 1990, "cube of two storeys in cream render under a low hipped roof"),
         "247162952": (1975, 2000, "house of two storeys clad in pale siding, its gable to the street"),
         "247162938": (1960, 1990, "long low building, part of bare silicate blocks, part rendered under red sheet"),
         "247163049": (1965, 1985, "cube of two storeys with an overhanging upper floor"),
         "247163052": (1970, 1990, "house of two storeys with a ground floor faced in clinker and a long balcony"),
         "247163048": (1985, 2005, "house in the mountain manner with a deep boarded gable and timber balconies"),
         "247163053": (1965, 1985, "flat-roofed cube in pebble-dash render with outside steps"),
         "247163051": (1990, 2015, "house of bare silicate blocks under a red roof"),
         "1223695358": (2019, 2024, "new white house of two wings under an anthracite roof"),
         "247162940": (1970, 2000, "transformer station"),
         "247162948": (1930, 1965, "small old timber house under a steep red roof, its gable to the street"),
         "247156425": (1920, 1955, "old timber house with a boarded gable and a well before it"),
         "245272663": (1990, 2010, "showroom hall under a vault of translucent sheet"),
         "1106005735": (2022, 2024, "half of a new pair of houses with a garage and a balcony"),
         "440236654": (2022, 2024, "half of a new pair of houses with an open garage, and an old low range behind it"),
         "440236545": (1930, 1970, "barn of dark upright boards and of brick in red and white bands"),
         "440237007": (1990, 2010, "pink house of two storeys with its gable to the street"),
         "247156427": (1975, 2000, "house in cream siding with a wall dormer and a balcony"),
         "247156440": (1930, 1965, "old low house under red sheet with a boarded gable"),
         "247156434": (1990, 2010, "white house under a steep dark roof with a balcony in its gable"),
         "247156420": (1965, 1990, "house of two storeys with a white balcony and a porch of patterned brick"),
         "247156441": (1980, 2000, "house in grey-blue render with a bay of red brick under a tiled roof"),
         "247156445": (1970, 1990, "cube of three storeys in two colours of render"),
         "247018814": (1990, 2015, "small timber house of brown boards under a steep red roof, its gable to the street"),
         "440236830": (1960, 1990, "long low workshop in grey-blue render under grey corrugated sheet")}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def door(t, w, h, color, d=0.0, y=0.0):
    """A door drawn on the front wall at depth d (the wall line), its sill at y."""
    return [slab(t - w / 2 - .06, t + w / 2 + .06, d - .05, d, y, y + h + .06, "#e8e4da"), slab(t - w / 2, t + w / 2, d - .08, d, y, y + h, color)]


def tent(t0, t1, d0, d1, y0, y1, face, roof):
    """A little roof with its ridge running along the street (along t), its two triangular ends at t0 and t1 in `face`."""
    m = (d0 + d1) / 2
    return dict(shape="tent", rect_m=[t0, t1, d0, d1], from_m=y0, to_m=y1, plan_m=[[t0, d0], [t1, d0], [t1, d1], [t0, d1]],
                ridge_m=[[t0, m], [t1, m]], color=face, top=roof)


def side_windows(*at, sill=1.0, height=1.3, width=1.0, frame=WHITE):
    return dict(openings=[dict(at_m=a, width_m=width, sill_m=sill, height_m=height, frame=frame) for a in at])


def entries(h):
    out = []
    # --- Jasna. Frames: t from the left as seen from the street, the front at d = 0. The houses on the north-eastern side
    # face south-west, those on the south-western side north-east. The eastern end of the lane was photographed in August
    # 2024, the rest only in July 2012.
    J24 = view("ulica Jasna", "2024-08")
    J12 = view("ulica Jasna", "2012-07")
    town24, _ = writers(out, DATES, J24, "Street front read off Street View")
    town12, _ = writers(out, DATES, J12, "Street front read off Street View")
    rust, grey2 = "#a04a36", "#b8b2a4"
    b = pane(2.0, 1.1, .9, 2.2, WHITE, 2) + pane(4.3, 1.1, .9, 2.2, WHITE, 2) + door(6.9, 1.0, 2.1, "#7a4632", y=.25)
    b += [slab(6.2, 7.6, -.9, 0, 0, .25, "#a8a296")]
    town24("440236666", "Stary niski dom w szarym tynku pod rdzawą blachą, ul. Jasna",
           "an old low house of one storey in rough grey-beige render under a gable roof of rusty red sheet with its ridge along "
           "the lane and a brick chimney, a brown panelled door on a concrete step at the right and white windows with lace "
           "curtains. Seen: the front from the lane over the wire fence, August 2024, the left part behind a shrub; the sides "
           "and the back are guesses.",
           dict(wall=grey2, side=grey2, gable=grey2, trim=grey2, plinth="#8f8a84", roof=rust, frame=WHITE, door="#7a4632", glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=3.0, plinth_m=.35, anchors=dict(front=[22.9672768, 53.8513886]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.3, rect_m=[0, 9.0, 0, 7.7], color=rust)], dormers=[]),
           facades=dict(left=side_windows(3.8), right=side_windows(3.0, 5.4)), blocks=b, chimneys=[dict(t_m=3.4, d_m=4.2, top_m=6.1)])

    red4, roof4, frame4 = "#9c4a30", "#a5503a", "#7a3a26"
    b = [lean(2.9, 6.2, 0, 1.6, 2.7, 3.3, roof4)]                      # the boarded porch under its own little roof
    b += pane(3.9, 1.5, 1.0, 2.4, frame4, 3) + door(5.5, 1.0, 2.2, "#8a4a2e", y=.3) + [slab(4.8, 6.3, -.7, 0, 0, .3, "#8a5a40")]
    b += pane(1.5, 1.1, 1.0, 2.3, frame4, 2, d=1.6) + pane(7.7, 1.1, 1.0, 2.3, frame4, 2, d=1.6)
    # the wall dormer over the porch, boarded like the walls, with a window of two lights under its own gable
    b += [slab(2.7, 6.4, 1.6, 4.2, 3.3, 5.0, red4), slab(2.5, 6.6, 1.4, 4.6, 5.0, 6.5, red4, shape="gable", top=roof4)]
    b += pane(4.5, 1.4, 3.8, 4.8, frame4, 2, d=1.6)
    town24("440237657", "Czerwony drewniany dom z lukarną ścienną i gankiem, ul. Jasna 4",
           "an old timber house of one storey and an attic boarded in wide horizontal boards stained red-brown, under a gable roof "
           "of rusty red sheet with its ridge along the lane and a brick chimney; before the front a boarded porch with a window of "
           "three lights and a glazed double door up a timber step, and over it a wide wall dormer boarded like the walls with a "
           "window of two lights under its own gable; windows in brown wooden frames, a small window in the eastern gable. The "
           "house number 4 on the letter box. Seen: the front and the eastern gable from the lane, August 2024; the back is a guess.",
           dict(wall=red4, side=red4, gable=red4, trim=red4, plinth="#7a6a60", roof=roof4, frame=frame4, door="#8a4a2e", glass="#4d5a62", chimney="#8a4a3a"),
           walls="timber", eave_m=3.3, plinth_m=.3, anchors=dict(front=[22.9670387, 53.8514693]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.8, rect_m=[0, 9.4, 1.6, 9.7], color=roof4,
                                                gable_windows=dict(count=1, width_m=.6, height_m=.8, sill_m=4.4))], dormers=[]),
           facades=dict(right=side_windows(3.4, 6.6, frame=frame4), left=side_windows(5.0, frame=frame4)),
           blocks=b, chimneys=[dict(t_m=6.2, d_m=5.6, top_m=7.6)])

    ochre, red11 = "#b98a3e", "#a84c38"
    town12("440236311", "Ochrowy drewniany dom w dwóch skrzydłach pod czerwoną blachą, ul. Jasna",
           "an old timber house of one storey boarded horizontally and painted ochre, of two wings: a narrow one with its gable to "
           "the lane and a longer one behind it across the plot, under gable roofs of red sheet, white windows. Seen: the long "
           "side of the street wing over the neighbour's garden, July 2012; the plan from the map, the rest guessed.",
           dict(wall=ochre, side=ochre, gable=ochre, trim=WHITE, plinth="#8f8a84", roof=red11, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           walls="timber", eave_m=3.0, plinth_m=.35, anchors=dict(front=[22.9671440, 53.8515089]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.3, rect_m=[10.1, 13.9, 0, 15.0], color=red11),
                                           dict(kind="gable", ridge="parallel", ridge_m=5.3, rect_m=[0, 13.9, 9.6, 15.3], color=red11)], dormers=[]),
           blocks=pane(12.0, .9, 1.0, 2.2, WHITE, 2), chimneys=[dict(t_m=7.0, d_m=12.4, top_m=6.0)])

    lime, boards = "#d9d2c0", "#7a5236"
    b = [slab(.2, 10.7, 9.9, 10.0, 3.1, 4.4, boards, pattern="timber_upright")]
    b += [lean(3.9, 6.7, 0, 1.6, 2.4, 3.0, red11)] + door(5.3, .9, 2.0, BROWN, y=.2) + pane(1.8, 1.1, 1.0, 2.3, WHITE, 2, d=1.6) + pane(8.6, 1.1, 1.0, 2.3, WHITE, 2, d=1.6)
    town12("440236211", "Niski dom z deskowanym szczytem pod czerwoną blachą, ul. Jasna",
           "an old low house of one storey under a gable roof of red sheet with its ridge along the lane and a brick chimney, its "
           "walls overgrown with a vine, the eastern gable boarded in brown upright boards with a small window, a little porch "
           "before the door. Seen: from the lane, July 2012, the walls mostly hidden by the vine; the render colour, the porch "
           "and the back are guesses.",
           dict(wall=lime, side=lime, gable=boards, trim=lime, plinth="#8f8a84", roof=red11, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=3.0, plinth_m=.35, anchors=dict(front=[22.9668294, 53.8516593]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=4.9, rect_m=[0, 10.9, 1.6, 10.0], color=red11,
                                                gable_windows=dict(count=1, width_m=.6, height_m=.7, sill_m=3.4)),
                                           dict(kind="gable", ridge="perpendicular", ridge_m=4.4, rect_m=[0, 4.1, 9.9, 14.0], color=red11)], dormers=[]),
           blocks=b, chimneys=[dict(t_m=4.6, d_m=5.6, top_m=5.8)])

    pale, silver = "#dde1e2", "#a7abad"
    town12("440236565", "Niski dom w jasnym sidingu pod srebrną blachą, ul. Jasna",
           "a low house of one storey clad in pale grey horizontal siding under a gable roof of silver corrugated sheet with its "
           "ridge along the lane and a chimney, three white windows towards the lane. Seen: the front over the garden, July 2012; "
           "the sides and the back are guesses.",
           dict(wall=pale, side=pale, gable=pale, trim=WHITE, plinth="#8f8a84", roof=silver, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           walls="timber", eave_m=2.9, plinth_m=.35, anchors=dict(front=[22.9664268, 53.8519863]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.2, rect_m=[0, 10.0, 0, 5.5], color=silver,
                                                gable_windows=dict(count=1, width_m=.6, height_m=.7, sill_m=3.3))], dormers=[]),
           blocks=pane(1.8, 1.1, 1.0, 2.3, WHITE, 2) + pane(3.6, 1.1, 1.0, 2.3, WHITE, 2) + pane(6.6, 1.1, 1.0, 2.3, WHITE, 2),
           facades=dict(right=dict(doors=[dict(t_m=2.6, width_m=.9, height_m=2.0)])), chimneys=[dict(t_m=5.0, d_m=2.8, top_m=6.0)])

    cream78 = "#e6dcc0"
    town12("440237578", "Niski kremowy dom pod szarą blachą, ul. Jasna",
           "a low house of one storey in cream render under a gable roof of grey sheet with its gable to the west, white windows. "
           "Seen: from the lane past the neighbour's house, July 2012, washing hung before it; the details are guesses.",
           dict(wall=cream78, side=cream78, gable=cream78, trim=cream78, plinth="#8f8a84", roof="#9ea2a4", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=3.0, plinth_m=.35, anchors=dict(front=[22.9662912, 53.8520997]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=4.8, rect_m=[0, 8.6, 0, 7.8], color="#9ea2a4")], dormers=[]),
           blocks=pane(3.0, 1.1, 1.0, 2.3, WHITE, 2) + pane(6.4, 1.1, 1.0, 2.3, WHITE, 2), chimneys=[dict(t_m=4.4, d_m=4.0, top_m=5.6)])

    teal, tealdark, roof53 = "#4f9a8e", "#3a7a70", "#8a3e30"
    b = [slab(-.04, 6.14, -.08, 0, 2.95, 3.12, tealdark)]                # the board along the foot of the gable
    b += [slab(-.06, .1, -.06, 0, .4, 2.95, tealdark), slab(6.0, 6.16, -.06, 0, .4, 2.95, tealdark)]
    for t in (1.6, 4.5):
        b += [slab(t - .7, t + .7, -.07, 0, .85, 2.35, tealdark)] + pane(t, 1.1, 1.0, 2.2, WHITE, 2, d=-.05)
    b += pane(3.05, .5, 4.4, 4.9, "#2a3a38", 1) + [dict(shape="tent", rect_m=[6.0, 8.5, 2.9, 6.2], from_m=2.3, to_m=2.9, plan_m=[[6.0, 2.9], [8.5, 2.9], [8.5, 6.2], [6.0, 6.2]], ridge_m=[[6.0, 2.9], [6.0, 6.2]], color=roof53, top=roof53)]
    town12("440237553", "Zielony domek z pionowych desek, szczytem do ulicy, ul. Jasna",
           "an old timber house of one storey boarded in upright boards painted teal green, its gable to the lane under a gable "
           "roof of red-brown sheet with a brick chimney: two white windows of two lights in broad darker teal casings, darker "
           "corner boards and a board along the foot of the gable, which is boarded upright like the walls with a little dark "
           "vent window under the peak; a long body running back into the plot and a lean-to by the entrance on the eastern side. "
           "Seen: the gable and the eastern side from the lane, July 2012; the back is a guess.",
           dict(wall=teal, side=teal, gable=teal, trim=tealdark, plinth="#8f8a84", roof=roof53, frame=WHITE, door="#5a3a2a", glass="#4d5a62", chimney="#8a4a3a"),
           walls="timber_upright", eave_m=2.95, plinth_m=.4, anchors=dict(front=[22.9657531, 53.8521040]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.1, rect_m=[0, 6.1, 0, 17.8], color=roof53)], dormers=[]),
           facades=dict(left=side_windows(3.0, 7.5, 12.0), right=dict(doors=[dict(t_m=4.6, width_m=.9, height_m=2.0)], openings=[dict(at_m=a, width_m=1.0, sill_m=1.0, height_m=1.2, frame=WHITE) for a in (1.6, 9.0, 13.5)])),
           blocks=b, chimneys=[dict(t_m=3.0, d_m=7.5, top_m=7.0)])

    cream75, terra = "#eadcc0", "#b9785a"
    b = [slab(-.02, 9.42, -.04, 0, 0, 1.2, "#9a4a3a", pattern="brick"), slab(-.02, 9.42, -.04, 0, 3.6, 4.1, terra), slab(-.02, 9.42, -.04, 0, 6.6, 7.1, terra)]
    b += balcony(.4, 7.2, 4.1, 1.1, "bars", "#2f3133")
    b += pane(1.6, 1.4, 4.5, 5.9, WHITE, 2) + pane(3.6, .9, 4.1, 6.3, WHITE, 1) + pane(5.6, 1.4, 4.5, 5.9, WHITE, 2) + pane(8.3, 1.2, 4.5, 5.9, WHITE, 2)
    b += pane(1.6, 1.4, 1.6, 3.0, WHITE, 2) + pane(5.6, 1.4, 1.6, 3.0, WHITE, 2) + door(8.3, 1.0, 2.2, BROWN, y=1.2)
    b += stairs(7.6, 9.0, 1.2, 6, "#b0aaa0", d=-1.8) + rail(7.6, 9.0, -1.8, 1.2, .9, "#2f3133", .2)
    town12("440237175", "Kremowy dom z długim balkonem i schodami, ul. Jasna",
           "a house of two storeys over a raised basement in cream render with broad terracotta bands under each row of windows "
           "and a plinth of red brick, a long balcony on a dark steel railing across the upper floor, outside steps with a rail "
           "running up to the door at the right, white windows, a low hipped roof of dark sheet. Seen: the front at a slant from "
           "the western end of the lane, July 2012; the sides and the back are guesses.",
           dict(wall=cream75, side=cream75, gable=cream75, trim=cream75, plinth="#9a4a3a", roof="#4a4442", frame=WHITE, door=BROWN, glass="#4d5a62"),
           eave_m=7.2, plinth_m=1.2, anchors=dict(front=[22.9654990, 53.8522077]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.4, rect_m=[0, 9.4, 0, 9.4], color="#4a4442")], dormers=[]),
           facades=dict(left=side_windows(2.5, 6.5, sill=1.6, height=1.4), right=side_windows(2.5, 6.0, sill=4.5, height=1.4)),
           blocks=b, chimneys=[dict(t_m=3.0, d_m=5.0, top_m=10.2)])

    cream38 = "#e4dcc4"
    b = [slab(2.5, 5.9, 0, 2.2, 2.7, 2.85, "#d8d4cc")] + rail(2.55, 5.85, .05, 2.85, .95, "#f4f4f0", .12, ends=2.1)
    b += pane(4.2, 1.6, .9, 2.2, WHITE, 2) + pane(1.2, 1.2, 1.0, 2.3, WHITE, 2, d=2.2) + pane(7.1, 1.2, 1.0, 2.3, WHITE, 2, d=2.2)
    b += door(3.8, .9, 2.1, BROWN, d=2.2, y=3.0) + pane(5.0, 1.1, 3.8, 5.0, WHITE, 2, d=2.2) + pane(4.15, .6, 6.0, 6.7, WHITE, 1, d=2.2)
    town24("440237638", "Dom w kremowym sidingu z balkonem nad gankiem, ul. Jasna",
           "a house of two storeys clad in cream horizontal siding, its gable to the lane under a roof of dark grey sheet with a "
           "brick chimney at the ridge, a flat-roofed porch standing forward in the middle with a balcony on it behind a white "
           "railing, white windows with crossbars. Seen: the front from the corner with Nowomiejska, August 2024, mostly behind "
           "two fruit trees; the sides and the back are guesses.",
           dict(wall=cream38, side=cream38, gable=cream38, trim=WHITE, plinth="#8f8a84", roof="#55524e", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           walls="timber", eave_m=4.8, plinth_m=.4, anchors=dict(front=[22.9678110, 53.8510155]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=7.4, rect_m=[0, 8.3, 2.2, 11.3], color="#55524e")], dormers=[]),
           facades=dict(left=side_windows(4.5, 8.5), right=side_windows(4.5, 8.5)),
           blocks=b, chimneys=[dict(t_m=4.15, d_m=6.0, top_m=8.3)])

    pink97, tile97 = "#d8cdc8", "#6a3a2a"
    b = [slab(2.8, 5.6, 0, 1.8, 2.6, 4.4, pink97), slab(2.6, 5.8, -.2, 2.2, 4.4, 5.8, pink97, shape="gable", top=tile97)]
    b += door(4.2, 1.0, 2.2, "#6a4030", y=.6) + stairs(3.4, 5.0, .6, 4, "#b0aaa0", d=-1.2) + rail(3.3, 3.35, -1.2, .6, .9, "#2f3133")
    b += pane(4.2, .9, 3.4, 4.5, WHITE, 2) + pane(1.4, 1.2, 1.2, 2.6, WHITE, 2, d=1.8) + pane(6.7, 1.1, 1.2, 2.6, WHITE, 2, d=1.8)
    b += pane(1.4, 1.1, 3.8, 5.0, WHITE, 2, d=1.8) + pane(6.7, 1.1, 3.8, 5.0, WHITE, 2, d=1.8)
    town24("440237297", "Dom w jasnoróżowym tynku pod stromym brązowym dachem, ul. Jasna",
           "a house of two storeys in pale pinkish grey render under a steep roof of brown tiles with its gable to the lane and a "
           "cross gable with a small dormer on its side; before the front a narrow entrance bay under its own little gable, steps "
           "with a dark railing up to the brown door, white windows, a brick chimney. Seen: from the lane over the gate, August "
           "2024, the ground floor behind a hedge; the sides and the back are guesses.",
           dict(wall=pink97, side=pink97, gable=pink97, trim=pink97, plinth="#8f8a84", roof=tile97, frame=WHITE, door="#6a4030", glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=5.4, plinth_m=.6, anchors=dict(front=[22.9672812, 53.8511636]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.2, rect_m=[0, 7.9, 1.8, 12.1], color=tile97,
                                                gable_windows=dict(count=1, width_m=.9, height_m=1.0, sill_m=6.4)),
                                           dict(kind="gable", ridge="parallel", ridge_m=8.6, rect_m=[-1.0, 8.9, 6.0, 10.0], color=tile97)],
                     dormers=[dict(t_m=4.0, width_m=1.2, height_m=1.0, side="back", part=1, kind="gable")]),
           facades=dict(left=side_windows(3.6, 10.6, sill=1.2), right=side_windows(3.6, 10.6, sill=1.2)),
           blocks=b, chimneys=[dict(t_m=5.4, d_m=7.4, top_m=10.0)])

    white18, dark18, wood18 = "#efeee9", "#3e3e40", "#6a4430"
    b = pane(1.4, 1.7, .9, 2.3, wood18, 3, d=2.3) + door(3.9, 1.0, 2.2, wood18, y=.2) + pane(5.9, 1.2, .9, 2.3, wood18, 2)
    b += [slab(2.0, 2.8, 2.5, 3.3, 4.2, 4.28, "#5a6a74")]           # a skylight in the street slope
    town24("440236918", "Biały dom pod ciemnym dachem z oknem połaciowym, ul. Jasna",
           "a low white house of one storey and an attic under a dark grey roof with a skylight in its street slope, a brown door "
           "and windows in brown frames, a wide one of three lights at the left. Seen: from the lane beside the pink house, August "
           "2024; the plan from the map, the sides and the back are guesses.",
           dict(wall=white18, side=white18, gable=white18, trim=white18, plinth="#a8a296", roof=dark18, frame=wood18, door=wood18, glass="#4d5a62"),
           eave_m=3.0, plinth_m=.3, anchors=dict(front=[22.9672669, 53.8509924]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.6, rect_m=[0, 7.7, 0, 6.9], color=dark18)], dormers=[]),
           blocks=b, chimneys=[])

    beige83 = "#e2d4b8"
    b = [slab(-.02, 8.82, -.04, 1.7, 0, .9, "#8e4436", pattern="brick")]
    for y in (1.2, 4.0, 6.8):
        b += pane(6.6, 1.3, y, y + 1.4, WHITE, 2) + pane(2.2, 1.3, y, y + 1.4, WHITE, 2, d=1.7)
    b += balcony(4.6, 8.6, 3.8, 1.0, "bars", "#3a3230") + balcony(4.6, 8.6, 6.6, 1.0, "bars", "#3a3230")
    town24("440237383", "Beżowy dom trzykondygnacyjny pod niskim dachem, ul. Jasna",
           "a house of three storeys in beige render on a plinth of red-brown brick under a low hipped roof of dark sheet, white "
           "windows in even rows, balconies on dark steel railings, a satellite dish. Seen: the eastern side over the drive of "
           "the pink house and the front through tall thujas, August 2024; the back is a guess.",
           dict(wall=beige83, side=beige83, gable=beige83, trim=beige83, plinth="#8e4436", roof="#4a4442", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=9.4, plinth_m=.9, anchors=dict(front=[22.9670560, 53.8512986]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=10.6, rect_m=[0, 8.8, 0, 14.9], color="#4a4442")], dormers=[]),
           facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame=WHITE) for a in (3.0, 7.5, 12.0) for y in (1.2, 4.0, 6.8)]),
                        left=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame=WHITE) for a in (4.0, 10.0) for y in (1.2, 4.0, 6.8)])),
           blocks=b, chimneys=[dict(t_m=4.4, d_m=6.0, top_m=11.4)])

    red15, roof15 = "#9a4434", "#8a4a3c"
    town12("440237615", "Czerwony drewniany dom, ul. Jasna",
           "an old timber house of one storey boarded horizontally and painted red under a gable roof of red-brown sheet, a small "
           "white window. Seen: a corner of it from the lane, July 2012, the rest behind the neighbouring houses; the roof shape "
           "and the details are guesses.",
           dict(wall=red15, side=red15, gable=red15, trim=WHITE, plinth="#8f8a84", roof=roof15, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           walls="timber", eave_m=3.0, plinth_m=.35, anchors=dict(front=[22.9669829, 53.8514121]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.3, rect_m=[0, 8.2, 0, 10.8], color=roof15)], dormers=[]),
           blocks=pane(2.6, .9, 1.0, 2.1, WHITE, 2) + pane(6.2, .9, 1.0, 2.1, WHITE, 2), chimneys=[dict(t_m=4.1, d_m=5.0, top_m=6.0)])

    grey42 = "#cfc6b4"
    b = balcony(.6, 7.6, 3.4, 1.5, "bars", "#2f3133") + [slab(t - .17, t + .17, -1.4, -1.06, 0, 3.25, "#f2f0ea", shape="column") for t in (2.4, 5.2)]
    b += pane(3.8, 1.8, 1.0, 2.4, WHITE, 3) + door(1.6, .9, 2.2, BROWN, y=.3) + pane(7.0, 1.2, 1.0, 2.4, WHITE, 2)
    b += pane(1.8, 1.2, 4.0, 5.4, WHITE, 2) + pane(4.0, .9, 3.4, 5.6, WHITE, 1) + pane(5.6, 1.4, 4.0, 5.4, WHITE, 2)
    town12("440237142", "Szarobeżowa kostka z balkonem na dwóch kolumnach, ul. Jasna",
           "a cube of two storeys and a low attic in greyish beige render under a low hipped roof of dark sheet with a chimney: a "
           "long balcony on a dark steel railing across the upper floor carried over the entrance on two white round columns, "
           "white windows and a balcony door. Seen: the front from the lane over the garden and the gate, July 2012; the sides "
           "and the back are guesses.",
           dict(wall=grey42, side=grey42, gable=grey42, trim=grey42, plinth="#8f8a84", roof="#5a5452", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=7.6, plinth_m=.4, anchors=dict(front=[22.9667126, 53.8515111]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.4, rect_m=[0, 8.8, 0, 10.8], color="#5a5452")], dormers=[]),
           facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (3.0, 7.5) for y in (1.0, 4.0)]),
                        right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (3.0, 7.5) for y in (1.0, 4.0)])),
           blocks=b, chimneys=[dict(t_m=4.4, d_m=6.4, top_m=10.2)])

    red60, sheet60 = "#8e3e30", "#8c8e8c"
    town12("440237060", "Czerwonobrązowy drewniany dom pod falistą blachą, ul. Jasna",
           "an old timber house of one storey boarded horizontally in red-brown under a gable roof of grey corrugated sheet with "
           "a chimney, white windows. Seen: the street gable and its long side from the lane, July 2012, partly behind fruit "
           "trees; the back is a guess.",
           dict(wall=red60, side=red60, gable=red60, trim=WHITE, plinth="#8f8a84", roof=sheet60, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           walls="timber", eave_m=3.0, plinth_m=.35, anchors=dict(front=[22.9666517, 53.8516166]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.6, rect_m=[0, 8.1, 0, 10.5], color=sheet60,
                                                gable_windows=dict(count=1, width_m=.6, height_m=.7, sill_m=3.6))], dormers=[]),
           blocks=pane(2.3, 1.0, 1.0, 2.2, WHITE, 2) + pane(5.8, 1.0, 1.0, 2.2, WHITE, 2),
           facades=dict(left=side_windows(3.0, 7.0), right=side_windows(3.0, 7.0)), chimneys=[dict(t_m=4.0, d_m=5.0, top_m=6.4)])

    honey, sheet99 = "#c27a36", "#8a8c8a"
    town12("440236299", "Dom w miodowej boazerii szczytem do ulicy, ul. Jasna",
           "a house of one storey and an attic clad in honey-coloured varnished boards shaped like logs, its gable to the lane "
           "under a gable roof of grey corrugated sheet, white windows: two in the ground floor of the gable, one in the attic, "
           "and a row along the side; a stack of firewood by the fence. Seen: the gable and the eastern side from the lane, "
           "July 2012; the back is a guess.",
           dict(wall=honey, side=honey, gable=honey, trim=honey, plinth="#8f8a84", roof=sheet99, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           walls="timber", eave_m=3.3, plinth_m=.4, anchors=dict(front=[22.9664845, 53.8517466]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.7, rect_m=[0, 8.1, 0, 11.1], color=sheet99,
                                                gable_windows=dict(count=1, width_m=.9, height_m=1.1, sill_m=4.0))], dormers=[]),
           blocks=pane(2.2, 1.1, 1.0, 2.3, WHITE, 2) + pane(5.9, 1.1, 1.0, 2.3, WHITE, 2),
           facades=dict(left=side_windows(2.5, 5.5), right=side_windows(2.0, 4.6)), chimneys=[dict(t_m=4.0, d_m=6.0, top_m=7.4)])

    white22, tile22, frame22 = "#ecebe6", "#6a3a2c", "#4a3226"
    b = [slab(-.04, 6.24, -.05, 0, .35, 3.3, "#f2f1ec", pattern="timber")] + door(3.2, 1.4, 2.3, "#5a3a28", y=.35)
    b += pane(3.2, 1.0, 1.4, 2.4, "#5a3a28", 2, d=-.1)
    b += pane(8.4, 1.5, 1.0, 2.4, frame22, 2, d=1.7) + pane(11.6, 1.5, 1.0, 2.4, frame22, 2, d=1.7)
    town12("440237622", "Biały dom pod brązową dachówką z ganekiem w szczycie, ul. Jasna",
           "a low white house of one storey under a hipped roof of brown sheet tiles with a red brick chimney: at the left a part "
           "standing forward under its own front gable, clad in white horizontal siding, with a brown glazed double door; at the "
           "right smooth white render with two dark brown windows of two lights. Seen: the front from the lane over the picket "
           "fence on brick posts, July 2012; the sides and the back are guesses.",
           dict(wall=white22, side=white22, gable="#f2f1ec", trim=white22, plinth="#8f8a84", roof=tile22, frame=frame22, door="#5a3a28", glass="#4d5a62", chimney="#9a4a36"),
           eave_m=3.3, plinth_m=.35, anchors=dict(front=[22.9660427, 53.8519814]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=6.7, rect_m=[0, 14.0, 1.7, 12.0], color=tile22),
                                           dict(kind="gable", ridge="perpendicular", ridge_m=5.9, rect_m=[0, 6.2, 0, 7.0], color=tile22)], dormers=[]),
           facades=dict(right=side_windows(4.0, 8.0, frame=frame22), left=side_windows(5.0, frame=frame22)),
           blocks=b, chimneys=[dict(t_m=7.6, d_m=5.6, top_m=7.6)])

    cream09, siding09, tile09 = "#e6dcb8", "#eeeeea", "#5a3328"
    b = [slab(-.02, 8.12, 1.46, 1.5, 3.1, 3.3, "#5a3a2a")]
    # the wall dormer on the eastern (left) slope: its own little gable roof running across the main ridge, two brown windows
    b += [slab(-.1, 2.6, 4.0, 7.6, 3.1, 5.6, cream09), tent(-.5, 2.8, 3.7, 7.9, 5.6, 7.0, cream09, tile09)]
    b += [slab(-.14, -.1, 4.4 + k * 1.6, 5.5 + k * 1.6, 3.9, 5.0, "#5a3a28") for k in (0, 1)]
    town12("1106005609", "Dom z lukarną ścienną na bocznej połaci, ul. Jasna",
           "a house with its gable to the lane: the ground floor in cream render, the gable above it clad in white horizontal "
           "siding over a brown board, a steep roof of brown sheet tiles with two brick chimneys, and on the eastern slope a big "
           "wall dormer under its own little gable with two brown windows. Seen: from the lane over the low annex before it, "
           "July 2012, when the dormer was still of bare blocks (here rendered like the house, as it most likely is now); the "
           "front windows hidden by spruces and the back are guesses.",
           dict(wall=cream09, side=cream09, gable=siding09, trim=cream09, plinth="#8f8a84", roof=tile09, frame="#5a3a28", door="#5a3a28", glass="#4d5a62", chimney="#9a4a36"),
           eave_m=3.1, plinth_m=.4, anchors=dict(front=[22.9657475, 53.8519397]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.3, rect_m=[0, 8.1, 1.5, 13.0], color=tile09,
                                                gable_windows=dict(count=1, width_m=.8, height_m=1.0, sill_m=4.6))], dormers=[]),
           facades=dict(right=side_windows(4.0, 9.0, frame="#5a3a28")), blocks=b + pane(4.0, 1.2, 1.0, 2.4, "#5a3a28", 2, d=1.5),
           chimneys=[dict(t_m=5.2, d_m=6.0, top_m=9.2), dict(t_m=5.2, d_m=9.5, top_m=9.0)])

    town12("440236550", "Niska kremowa przybudówka, ul. Jasna",
           "a low annex of one storey in pale yellowish cream render under a flat roof, standing before the house with the wall "
           "dormer. Seen: from the lane, July 2012, half behind spruces; the details are guesses.",
           dict(wall="#e8dcae", side="#e8dcae", gable="#e8dcae", trim="#e8dcae", plinth="#8f8a84", roof="#6a6c6e", frame=WHITE, door=BROWN, glass="#4d5a62"),
           eave_m=3.0, plinth_m=.3, anchors=dict(front=[22.9656902, 53.8520340]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.15, parts=[dict(kind="flat", rect_m=[0, 7.9, 0, 6.7], color="#6a6c6e")], dormers=[]),
           blank=["front"], blocks=[], chimneys=[])

    cream86 = "#ece4d0"
    b = [slab(.4, 2.4, 0, 1.3, .6, .62, "#b0aaa0"), slab(.4, 2.4, -.05, 0, 0, .6, "#b0aaa0")] + stairs(.6, 2.2, .6, 3, "#b0aaa0", d=-.9)
    b += [slab(.5, 2.3, 1.2, 1.3, .6, 2.9, "#d8ccb4")] + door(1.4, 1.0, 2.2, BROWN, d=1.2, y=.6) + [slab(.4, 2.4, -.02, 1.3, 2.9, 3.0, cream86)]
    b += pane(6.4, 1.5, 1.4, 2.8, WHITE, 2) + pane(1.8, 1.3, 4.3, 5.7, WHITE, 2) + pane(6.2, 1.3, 4.3, 5.7, WHITE, 2)
    town12("440236486", "Kremowa kostka z wnęką wejścia, ul. Jasna 21",
           "a cube of two storeys in cream render under a low hipped roof of dark sheet with a chimney: at the left the entrance "
           "set back in a recess up three steps, flowerpots on the landing, white windows of two lights, the house number 21 by "
           "the door. Seen: the front and the western side from the lane, July 2012; the back is a guess.",
           dict(wall=cream86, side=cream86, gable=cream86, trim=cream86, plinth="#a8a096", roof="#4a4446", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
           eave_m=6.8, plinth_m=.6, anchors=dict(front=[22.9653876, 53.8520494]), storeys=[], front=dict(doors=[], balconies=[]),
           roof=dict(overhang_m=.45, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.5, rect_m=[0, 9.6, 0, 8.0], color="#4a4446")], dormers=[]),
           facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (2.0, 5.8) for y in (1.4, 4.3)]),
                        left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (2.5, 5.8) for y in (1.4, 4.3)])),
           blocks=b, chimneys=[dict(t_m=4.8, d_m=4.0, top_m=9.4)])

    # --- Staszica (August 2024). Frames: t from the left as seen from the street, the front at d = 0. The western part
    # of the street runs east-north-east, the houses on its southern side facing north-north-west; the eastern part turns
    # north, the houses on its western side facing east-north-east.
    ST = view("ulica Stanisława Staszica", "2024-08")
    towns, _ = writers(out, DATES, ST, "Street front read off Street View")
    grey3, roof3 = "#d6d6d0", "#6a3430"
    b = []
    for t in (2.0, 6.4):
        b += pane(t, 1.2, 1.0, 2.4, WHITE, 2) + pane(t, 1.2, 3.8, 5.1, WHITE, 2)
    towns("247162952", "Dom w jasnoszarym sidingu szczytem do ulicy, ul. Staszica 3",
          "a house of two storeys clad in pale grey horizontal siding, its gable to the street under a roof of dark red-brown "
          "sheet with a brick chimney, white windows of two lights in two rows and a small attic window in the gable, a bay "
          "on the western side. Seen: the gable from the street over the parking yard, August 2024; the sides and the back "
          "are guesses.",
          dict(wall=grey3, side=grey3, gable=grey3, trim=WHITE, plinth="#8f8a84", roof=roof3, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=5.6, plinth_m=.4, anchors=dict(front=[22.9665386, 53.8530007]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.8, rect_m=[0, 8.5, 0, 9.3], color=roof3,
                                               gable_windows=dict(count=1, width_m=.8, height_m=.9, sill_m=6.4)),
                                          dict(kind="gable", ridge="parallel", ridge_m=6.8, rect_m=[8.5, 10.8, 3.5, 6.9], color=roof3)], dormers=[]),
          facades=dict(left=side_windows(3.0, 6.5, sill=1.0), right=side_windows(2.0, 7.5, sill=3.8)),
          blocks=b, chimneys=[dict(t_m=4.25, d_m=5.0, top_m=9.6)])

    grey7, red7, block7 = "#c4c2bc", "#8e4636", "#d4d2cc"
    b = [slab(-.02, 5.72, 3.06, 3.1, .2, 3.2, block7, pattern="brick")]
    b += pane(14.6, 1.1, 1.0, 2.2, WHITE, 2) + [slab(7.6, 8.6, -.05, 0, .1, 2.1, "#4a4038")]
    towns("247162938", "Długi niski budynek: część z gołych bloczków, część w szarym tynku, ul. Staszica 7",
          "a long low building of one storey: at the western end a part of bare light grey silicate blocks under a flat roof, "
          "the rest in grey render under a low gable roof of red-brown sheet with a chimney, a white window and a dark doorway "
          "towards the street. Seen: from the street past the white house in front, August 2024, partly behind fruit trees; the "
          "back is a guess.",
          dict(wall=grey7, side=grey7, gable=grey7, trim=grey7, plinth="#8f8a84", roof=red7, frame=WHITE, door="#4a4038", glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.0, plinth_m=.25, anchors=dict(front=[22.9669166, 53.8531383]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.3, parts=[dict(kind="flat", rect_m=[0, 5.7, 3.1, 7.9], eave_m=3.2, color="#77797a"),
                                          dict(kind="gable", ridge="parallel", ridge_m=4.4, rect_m=[5.7, 18.0, 0, 7.9], color=red7)], dormers=[]),
          blocks=b, chimneys=[dict(t_m=11.0, d_m=4.0, top_m=5.2)])

    grey40, blue40 = "#c9c6bc", "#a7adb0"
    b = [slab(-.02, 7.32, -.6, 0, 3.2, 6.3, blue40), slab(-.05, 7.35, -.65, 0, 3.1, 3.25, "#8a3a2e"), slab(3.4, 5.0, -.62, -.6, 4.9, 5.6, "#c8a070")]
    b += [x for t in (1.0, 2.1, 3.2) for x in pane(t, .8, 1.2, 2.5, WHITE, 2)] + [slab(4.6, 4.9, -.05, 0, 1.6, 1.9, "#4d5a62", shape="column")]
    b += [x for t in (1.0, 2.2, 3.4) for x in pane(t, .9, 4.0, 5.4, WHITE, 2, d=-.6)]
    b += [slab(-.02, 7.32, -.04, 0, 0, .9, "#6a5048", pattern="brick"), lean(7.0, 8.9, 2.0, 3.5, 2.5, 3.0, "#3a3a3c")] + door(8.0, 1.0, 2.2, BROWN, d=3.5, y=.3)
    towns("247163049", "Szary dom z wysuniętym piętrem, ul. Staszica 40",
          "a cube of two storeys in grey render under a low hipped roof of grey-brown sheet edged in dark red: the upper floor "
          "stands forward over the ground floor across most of the front, its face in patchy blue-grey render, three white "
          "windows in each storey and a little round window below, a plinth of dark brick, the entrance in the recessed corner "
          "at the right under a small dark roof. Seen: the front and the northern side from the street, August 2024; the back "
          "is a guess.",
          dict(wall=grey40, side=grey40, gable=grey40, trim=grey40, plinth="#6a5048", roof="#6a625c", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=6.3, plinth_m=.9, anchors=dict(front=[22.9708594, 53.8549632]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=8.4, rect_m=[0, 8.8, 0, 10.9], color="#6a625c")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=.9, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.5, 5.5, 8.5) for y in (1.2, 4.0)]),
                       left=dict(openings=[dict(at_m=a, width_m=.9, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.0) for y in (1.2, 4.0)])),
          blocks=b, chimneys=[dict(t_m=4.4, d_m=4.5, top_m=9.4)])

    cream42, clinker, roof42, wood42 = "#d8d2c2", "#8e4a36", "#7a3a32", "#5a3426"
    b = [slab(3.28, 9.32, -.04, 0, 0, 3.3, clinker, pattern="brick"), slab(-.02, 3.32, 2.36, 2.4, 0, 3.3, clinker, pattern="brick")]
    b += balcony(3.3, 9.3, 3.45, 1.1, "bars", "#2f2b28")
    b += pane(4.6, 1.2, 4.0, 5.4, wood42, 2) + door(5.85, .9, 2.2, wood42, y=3.45) + pane(7.7, 1.7, 4.0, 5.4, wood42, 3)
    b += pane(5.3, 1.2, 1.2, 2.5, wood42, 2) + pane(8.0, 1.7, 1.2, 2.5, wood42, 3) + pane(1.6, 1.1, 4.0, 5.4, wood42, 2, d=2.4)
    towns("247163052", "Dom z klinkierowym parterem i długim balkonem, ul. Staszica 42",
          "a house of two storeys: the ground floor faced in red-brown clinker tiles, the upper floor in pale greyish cream "
          "render behind a long balcony on a dark steel railing across the front, dark brown windows and balcony door, a low "
          "hipped roof of maroon sheet with a brick chimney, a dark red downpipe; the left part set back. Seen: the front from "
          "the street, August 2024, the ground floor half behind a vine; the sides and the back are guesses.",
          dict(wall=cream42, side=cream42, gable=cream42, trim=cream42, plinth=clinker, roof=roof42, frame=wood42, door=wood42, glass="#4d5a62", chimney="#9a5a44"),
          eave_m=6.6, plinth_m=.4, anchors=dict(front=[22.9707419, 53.8551385]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=9.0, rect_m=[0, 9.3, 0, 15.1], color=roof42)], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=wood42) for a in (3.0, 7.5, 12.0) for y in (1.2, 4.0)]),
                       left=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=wood42) for a in (5.0, 9.5) for y in (1.2, 4.0)])),
          blocks=b, chimneys=[dict(t_m=3.6, d_m=5.0, top_m=10.0)])

    white44, wood44, roof44 = "#efeee8", "#4e3626", "#5a3a2a"
    b = [dict(shape="panel", rect_m=[-.6, 12.1, -.08, 0], from_m=6.0, to_m=10.4, line_m=[[0, 0], [30, 0]],
              outline_m=[[-.6, 6.0], [12.1, 6.0], [5.75, 10.4]], reach_m=[0, .08], color=wood44, top=wood44, pattern="timber_upright")]
    b += [slab(3.2, 8.3, -.1, 0, 6.5, 7.7, "#2e2219")]                  # the open loft under the gable
    b += [slab(t - .1, t + .1, -.12, -.06, 6.0, 7.9, "#3a281c") for t in (3.2, 5.75, 8.3)]
    b += [slab(6.6, 10.2, -1.3, 1.5, 3.3, 3.45, "#6a5040")] + rail(6.65, 10.15, -1.25, 3.45, 1.0, wood44, .14, ends=2.7)
    b += [slab(t - .1, t + .1, -1.3, -1.1, 0, 3.3, wood44) for t in (6.7, 10.1)] + rail(6.65, 10.15, -1.25, .3, .9, wood44, .14, ends=2.7)
    b += pane(5.9, .8, 1.3, 2.4, WHITE, 2) + pane(5.9, .8, 4.0, 5.2, WHITE, 2) + pane(3.0, .9, 4.0, 5.2, WHITE, 2) + pane(3.0, .9, 1.3, 2.4, WHITE, 2)
    b += pane(8.4, 1.2, 3.45, 5.6, WHITE, 2, d=1.5) + door(8.4, 1.0, 2.2, wood44, d=1.5, y=.3)
    towns("247163048", "Biały dom w stylu górskim z deskowanym szczytem, ul. Staszica 44",
          "a house of two storeys in white render with a wide gable to the street under a roof of brown sheet running far out on "
          "dark timber purlins, the whole gable above the upper floor boarded in weathered dark brown upright boards with an "
          "open loft under the peak; a timber balcony with dark balusters on posts over a porch with a timber balustrade before "
          "the entrance, white windows with glazing bars. Seen: the front from the street, August 2024, the left half behind a "
          "thuja and the yard full of timber; the sides and the back are guesses.",
          dict(wall=white44, side=white44, gable=wood44, trim=white44, plinth="#a8a296", roof=roof44, frame=WHITE, door=wood44, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=6.0, plinth_m=.4, anchors=dict(front=[22.9706262, 53.8553073]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=1.2, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.4, rect_m=[0, 11.5, 0, 13.5], color=roof44)], dormers=[]),
          facades=dict(left=side_windows(4.0, 9.0, sill=1.3), right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.2, frame=WHITE) for a in (3.0, 7.0, 11.0) for y in (1.3, 4.0)])),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=7.0, top_m=11.2)])

    pebble, line46 = "#a89e8e", "#d8d0c0"
    b = [slab(2.9, 5.4, -.05, 0, 0, 1.2, "#dcdad4", pattern="brick")]
    for t, w, y, h in ((1.9, 1.3, 4.0, 1.4), (6.25, 1.5, 4.0, 1.4), (1.9, 1.3, 1.6, 1.4), (4.6, .8, 1.6, 1.4), (7.4, 1.8, 1.6, 1.4)):
        b += [slab(t - w / 2 - .25, t + w / 2 + .25, -.03, 0, y - .25, y + h + .25, line46)]
        b += pane(t, w, y, y + h, WHITE, 2 if w < 1.6 else 3, d=-.03)
    b += door(3.4, .9, 2.2, "#6a3a2a", y=1.2) + door(3.8, .8, 2.2, "#f1efe8", y=3.4)
    b += stairs(1.4, 3.0, 1.2, 6, "#8e4436", d=-1.2) + rail(1.4, 3.0, -1.2, .2, 1.0, "#5a2a22", .2)
    b += balcony(2.4, 9.6, 3.3, 1.0, "bars", "#2f2b28") + [slab(-.1, 9.8, -.15, 0, 7.4, 7.7, line46)]
    towns("247163053", "Kostka w szarym tynku „baranek” ze schodami zewnętrznymi, ul. Staszica 46",
          "a cube of two storeys over a raised basement in greyish beige pebble-dash render under a flat roof with a pale "
          "cornice, every window framed by a smooth pale band, white windows; a balcony on a dark steel railing across most of "
          "the upper floor, outside steps of red-brown tiles with a rail up to the brown door, a plinth of bare white blocks, "
          "the house number 46. Seen: the front from the street, August 2024; the sides and the back are guesses.",
          dict(wall=pebble, side=pebble, gable=pebble, trim=line46, plinth="#a8a296", roof="#5a5c5e", frame=WHITE, door="#6a3a2a", glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=7.7, plinth_m=1.2, anchors=dict(front=[22.9704744, 53.8554708]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.15, parts=[dict(kind="flat", rect_m=[0, 9.7, 0, 11.5], color="#5a5c5e")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.5, 6.0, 9.5) for y in (1.6, 4.0)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 8.0) for y in (1.6, 4.0)])),
          blocks=b, chimneys=[dict(t_m=5.0, d_m=6.0, top_m=8.6)])

    blocks51, roof51 = "#c9c7c0", "#9a4a3a"
    b = []
    for t in (2.6, 7.5):
        b += pane(t, 1.2, 1.2, 2.6, WHITE, 2) + pane(t, 1.2, 4.0, 5.4, WHITE, 2)
    towns("247163051", "Dom z gołych szarych bloczków pod czerwonym dachem, ul. Staszica",
          "a house of two storeys and an attic built of bare light grey silicate blocks never rendered, under a steep gable "
          "roof of red-brown sheet, white windows. Seen: from the street past number 46, August 2024; the windows and the back "
          "are guesses.",
          dict(wall=blocks51, side=blocks51, gable=blocks51, trim=blocks51, plinth="#8f8a84", roof=roof51, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          walls="brick", eave_m=6.4, plinth_m=.4, anchors=dict(front=[22.9703779, 53.8556305]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.4, rect_m=[0, 10.1, 0, 11.1], color=roof51,
                                               gable_windows=dict(count=1, width_m=1.0, height_m=1.1, sill_m=7.2))], dormers=[]),
          facades=dict(left=side_windows(3.0, 8.0, sill=1.2), right=side_windows(3.0, 8.0, sill=4.0)),
          blocks=b, chimneys=[dict(t_m=5.0, d_m=6.0, top_m=11.2)])

    white58, anth = "#f2f2ef", "#3c3d40"
    b = pane(2.6, 1.1, .5, 2.9, anth, 1, d=3.3) + pane(4.9, 1.1, .5, 2.9, anth, 1, d=3.3) + pane(3.75, 1.0, 3.6, 5.2, anth, 1, d=3.3)
    b += [slab(10.4, 13.6, -1.6, 0, 3.0, 3.15, white58), slab(10.2, 13.8, -1.8, .2, 3.15, 4.6, white58, shape="gable", top=anth)]
    b += [slab(t - .1, t + .1, -1.6, -1.4, 0, 3.0, white58) for t in (10.5, 13.5)] + door(12.0, 1.1, 2.3, anth, y=.2)
    b += [slab(7.8, 10.0, -.05, 0, .1, 2.4, "#6a6c6e")]
    towns("1223695358", "Nowy biały dom w dwóch skrzydłach pod antracytowym dachem, ul. Staszica",
          "a new house in white render under roofs of anthracite tiles: at the left a wing with its gable to the street and two "
          "tall narrow windows in dark frames below a third in the gable, at the right a lower wing along the street with a "
          "porch on two white posts under its own front gable, the entrance and a grey garage door. Seen: the front from the "
          "street over the green fence, August 2024; the back is a guess.",
          dict(wall=white58, side=white58, gable=white58, trim=white58, plinth="#8a8c8e", roof=anth, frame=anth, door=anth, glass="#3a454c"),
          eave_m=3.0, plinth_m=.3, anchors=dict(front=[22.9710199, 53.8553104]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.2, rect_m=[0, 7.5, 3.3, 13.0], color=anth),
                                          dict(kind="gable", ridge="parallel", ridge_m=6.4, rect_m=[7.5, 14.2, 0, 13.0], color=anth)], dormers=[]),
          facades=dict(left=side_windows(5.0, 10.0, frame=anth), right=side_windows(4.0, 9.0, frame=anth)),
          blocks=b, chimneys=[])

    b = [slab(.6, 2.4, -.05, 0, .25, 2.55, "#6a3a2a"), slab(1.48, 1.52, -.07, -.05, .25, 2.55, "#3a2a20"), slab(-.02, 5.82, -.04, 5.6, 0, .25, "#7a5a4a")]
    b += [slab(t0, t1, -.05, 0, 2.65, 2.85, "#8a8478") for t0, t1 in ((.9, 1.7), (3.2, 4.0))]
    towns("247162940", "Stacja transformatorowa przy ul. Staszica",
          "a transformer station: a small white rendered box under a flat roof, brown steel double doors with small warning "
          "plates (their lettering left out), two grilled vents under the eave, a brown footing. Seen: from the street, August "
          "2024; the other sides are guesses.",
          dict(wall="#f0efea", side="#f0efea", gable="#f0efea", trim="#f0efea", plinth="#7a5a4a", roof="#6a6c6e", frame="#6a3a2a", door="#6a3a2a", glass="#4d5a62"),
          eave_m=3.1, plinth_m=.25, anchors=dict(front=[22.9690171, 53.8536878]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.15, parts=[dict(kind="flat", rect_m=[0, 5.8, 0, 5.6], color="#6a6c6e")], dormers=[]),
          blank=["left", "right", "back"], blocks=b, chimneys=[])

    brown48, roof48 = "#7a4a30", "#8a3a2e"
    towns("247162948", "Mały drewniany dom pod stromym czerwonym dachem, ul. Staszica",
          "a small old timber house of one storey boarded in brown-stained horizontal boards, its gable to the street under a "
          "steep roof of red-brown sheet with dark red barge boards, a small window in the gable. Seen: from the corner with "
          "Spacerowa, August 2024, behind a hedge and a vine; the windows and the back are guesses.",
          dict(wall=brown48, side=brown48, gable=brown48, trim="#7a2e24", plinth="#8f8a84", roof=roof48, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=3.0, plinth_m=.4, anchors=dict(front=[22.9711320, 53.8545895]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.8, rect_m=[0, 5.9, 0, 10.4], color=roof48,
                                               gable_windows=dict(count=1, width_m=.6, height_m=.8, sill_m=3.6))], dormers=[]),
          blocks=pane(2.95, 1.1, 1.0, 2.3, WHITE, 2), facades=dict(left=side_windows(3.0, 7.0), right=side_windows(3.0, 7.0)),
          chimneys=[dict(t_m=2.95, d_m=5.5, top_m=6.6)])

    grey27, gable27, roof27 = "#8c7e6c", "#7a5030", "#8c8a86"
    b = [dict(shape="tent", rect_m=[9.0, 11.5, 0, 4.9], from_m=2.4, to_m=2.9, plan_m=[[9.0, 0], [11.5, 0], [11.5, 4.9], [9.0, 4.9]], ridge_m=[[9.0, 0], [9.0, 4.9]], color=roof27, top=roof27)]
    b += [dict(rect_m=[12.2, 13.2, -3.0, -2.0], from_m=0, to_m=.8, color="#9a9890", top="#6a6a66", shape="column")]
    b += [slab(t - .07, t + .07, -2.57, -2.43, .8, 2.1, "#6a4430") for t in (12.25, 13.15)]
    b += [slab(12.0, 13.4, -3.2, -1.8, 2.1, 2.7, "#8a5a40", shape="gable", top="#7a3a2e")]
    towns("247156425", "Stary drewniany dom z deskowanym szczytem i studnią, ul. Żeglarska 27",
          "an old timber house of one storey with its ridge along Staszica, its walls of weathered grey-brown boards, the western "
          "gable boarded in brown upright boards, an old roof of grey sheet; before it in the garden a well under a little gabled "
          "roof on two posts. Seen: the roof and the western gable from Staszica over the fence, August 2024, the walls behind "
          "a fruit tree; the windows and the back are guesses.",
          dict(wall=grey27, side=grey27, gable=gable27, trim=grey27, plinth="#8f8a84", roof=roof27, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=2.9, plinth_m=.4, anchors=dict(front=[22.9699199, 53.8538161]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.6, rect_m=[0, 9.0, 0, 9.8], color=roof27,
                                               gable_windows=dict(count=1, width_m=.6, height_m=.7, sill_m=3.4))], dormers=[]),
          blocks=b + pane(2.5, 1.0, 1.0, 2.2, WHITE, 2) + pane(6.5, 1.0, 1.0, 2.2, WHITE, 2),
          facades=dict(right=side_windows(3.0, 6.5)), chimneys=[dict(t_m=5.0, d_m=5.0, top_m=6.4)])

    # --- Tytoniowa: the machinery dealer's hall by the corner with Komunalna (September 2024); its lettering, plates and
    # flags left out. Frame: t from the left as seen from Tytoniowa, the long side to the street at d = 0.
    TY = view("ulica Tytoniowa", "2024-09")
    townt, _ = writers(out, DATES, TY, "Street front read off Street View")
    hall = "#e9e8e2"
    b = [slab(.3, 3.2, -.05, 0, .3, 3.7, "#3a6aa8")] + [slab(1.2, 3.6, -.07, -.05, y, y + .08, "#2e5a96") for y in (1.0, 1.8, 2.6)]
    b += [slab(t - .06, t + .06, -.08, 0, 3.9, 4.9, "#f4f4f0") for t in [k * 1.98 for k in range(1, 10)]]
    townt("245272663", "Hala salonu maszyn rolniczych pod łukowym dachem, ul. Tytoniowa",
          "a hall of one storey of whitewashed blocks under a barrel vault of grey-green translucent corrugated sheet on white "
          "arched ribs, at its southern end a tall blue panel crossed by darker blue lines; the dealer's plates, lettering and "
          "flags left out. Seen: the long side from Tytoniowa over the concrete fence, September 2024; the ends and the back "
          "are guesses.",
          dict(wall=hall, side=hall, gable=hall, trim=hall, plinth="#a8a296", roof="#8e9a88", frame=WHITE, door="#6a6c6e", glass="#4d5a62"),
          walls="brick", eave_m=3.9, plinth_m=.3, anchors=dict(front=[23.0074218, 53.8551061]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.3, parts=[dict(kind="barrel", ridge="parallel", ridge_m=5.3, rect_m=[0, 19.8, 0, 13.3], color="#8e9a88")], dormers=[]),
          facades=dict(left=dict(doors=[dict(t_m=6.6, width_m=3.0, height_m=3.0)], openings=[dict(at_m=a, width_m=1.6, sill_m=1.0, height_m=1.6, frame=WHITE) for a in (2.4, 11.0)])),
          blank=["back"], blocks=b, chimneys=[])

    # --- Borki (October 2023 and August 2024). Frames: t from the left as seen from Borki, the front at d = 0; the houses
    # on its eastern side face west.
    BO23 = view("ulica Borki", "2023-10")
    BO24 = view("ulica Borki", "2024-08")
    townb23, _ = writers(out, DATES, BO23, "Street front read off Street View")
    townb24, _ = writers(out, DATES, BO24, "Street front read off Street View")
    white35, graph, anth35 = "#f2f1ee", "#5c5f63", "#3a3c40"
    seen35 = ("Seen: the front from Borki, October 2023, the pair still being finished (here as it would stand finished); the "
              "map draws only its southern half as a house and the northern half on the front of an old long range, the plan "
              "of the pair taken from the photograph; the back is a guess.")
    b = [slab(.6, 3.2, -.05, 0, .1, 2.4, "#6a6c6e")] + [slab(.6, 3.2, -.07, -.05, y, y + .03, "#4a4c50") for y in (.7, 1.3, 1.9)]
    b += pane(5.2, 1.0, 1.0, 2.4, anth35, 1) + door(6.6, 1.0, 2.3, anth35, y=.1)
    b += pane(1.4, 1.0, 3.3, 5.5, anth35, 1) + pane(3.0, 1.0, 3.3, 5.5, anth35, 1) + [slab(.8, 3.6, -.12, 0, 3.3, 4.3, "#9fb0b8")]
    b += pane(6.2, .9, 3.8, 5.0, anth35, 1) + [slab(-.02, 8.02, -.04, 0, 2.95, 3.1, graph)]
    townb23("1106005735", "Połowa nowego bliźniaka z garażem i balkonem ze szkła, ul. Borki",
            "the southern half of a new pair of houses of two storeys in white render with graphite grey bands, under a hipped "
            "roof of anthracite standing-seam sheet with grey chimneys: a grey sectional garage door, the entrance and a "
            "window in anthracite frames below, above them two tall French windows behind a glass balustrade and a small "
            "window. " + seen35,
            dict(wall=white35, side=white35, gable=white35, trim=white35, plinth=graph, roof=anth35, frame=anth35, door=anth35, glass="#3a454c", chimney="#6a6c6e"),
            eave_m=5.8, plinth_m=.3, anchors=dict(front=[22.9703249, 53.8525211]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.0, rect_m=[0, 8.0, 0, 10.9], color=anth35)], dormers=[]),
            facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.3, frame=anth35) for a in (3.0, 7.5) for y in (1.0, 3.8)])),
            blank=["left"], blocks=b, chimneys=[dict(t_m=2.0, d_m=6.0, top_m=8.8)])
    b = [slab(1.0, 4.4, -.06, 0, .1, 2.6, "#3a3a3a"), slab(.6, 4.8, -.4, 0, 2.6, 2.95, white35)]          # the open garage under a deep lintel
    b += pane(5.9, 1.0, 1.0, 2.4, anth35, 1) + pane(1.8, 1.0, 3.5, 5.3, anth35, 1) + pane(3.6, 1.0, 3.5, 5.3, anth35, 1) + pane(6.0, .9, 3.8, 5.0, anth35, 1)
    b += [slab(-.02, 7.42, -.04, 0, 2.95, 3.1, graph)]
    townb23("440236654", "Połowa nowego bliźniaka z otwartym garażem, ul. Borki",
            "the northern half of a new pair of houses of two storeys in white render with graphite grey bands, under a hipped "
            "roof of anthracite standing-seam sheet: an open garage under a deep white lintel, windows in anthracite frames, two "
            "tall ones above; behind it the old long low range the map draws together with it. " + seen35,
            dict(wall=white35, side=white35, gable=white35, trim=white35, plinth=graph, roof=anth35, frame=anth35, door=anth35, glass="#3a454c", chimney="#6a6c6e"),
            eave_m=5.8, plinth_m=.3, anchors=dict(front=[22.9703831, 53.8526535]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=8.0, rect_m=[0, 7.4, 0, 10.9], color=anth35)], dormers=[]),
            annexes=[dict(rect_m=[0, 7.4, 10.9, 26.4], height_m=2.6, color="#c8c2b4")],
            facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=y, height_m=1.3, frame=anth35) for a in (3.0, 7.5) for y in (1.0, 3.8)])),
            blank=["right"], blocks=b, chimneys=[dict(t_m=5.0, d_m=6.0, top_m=8.8)])

    boards45, rust45, red45, white45 = "#4e3426", "#a5583a", "#a24a34", "#e6e4dc"
    b = banded_brick("front", 0, 8.2, 13.1, 4.0, (), plinth=None, cornice=False, arches=False, brick=red45, creams=(white45,), band=.34, spacing=.26, low=.0)
    b += banded_brick("right", 13.1, 0, 7.0, 4.0, (), plinth=None, cornice=False, arches=False, brick=red45, creams=(white45,), band=.34, spacing=.26, low=.0)
    b += [slab(3.9, 8.1, -.06, 0, 0, 3.4, "#3e2a1e", pattern="timber_upright"), slab(5.95, 6.05, -.08, -.06, 0, 3.4, "#2a1c14")]
    b += [slab(3.9, 5.2, -.09, -.06, 2.95, 3.0, "#2a2a2a"), slab(6.8, 8.0, -.09, -.06, 2.95, 3.0, "#2a2a2a")]
    townb24("440236545", "Stodoła z ciemnych desek i z cegły w czerwone i białe pasy, ul. Borki",
            "an old barn under a steep roof of rusty standing-seam sheet with its ridge along Borki, hipped at the southern "
            "end: its northern part of dark brown upright boards with a big double door on iron strap hinges, its southern part "
            "of bare brick laid in broad even bands of red brick and white silicate brick. Seen: the front from Borki over the "
            "low fence, August 2024; the back is a guess.",
            dict(wall=boards45, side=boards45, gable=boards45, trim=boards45, plinth="#6a5a50", roof=rust45, frame=WHITE, door="#3e2a1e", glass="#4d5a62"),
            walls="timber_upright", eave_m=4.0, plinth_m=.15, anchors=dict(front=[22.9702850, 53.8534823]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.6, rect_m=[0, 9.0, 0, 7.0], color=rust45),
                                            dict(kind="hip", ridge="parallel", ridge_m=7.6, rect_m=[5.0, 13.1, 0, 7.0], color=rust45)], dormers=[]),
            blank=["left", "back"], blocks=b, chimneys=[])

    pink07, roof07, wood07 = "#e8b4a8", "#4a4a4c", "#6a3a2a"
    b = pane(5.7, 1.3, 1.2, 2.6, wood07, 2) + pane(5.7, 1.3, 4.0, 5.3, wood07, 2) + pane(5.7, .8, 6.6, 7.4, wood07, 1)
    b += [slab(.2, 3.2, 1.0, 5.2, 3.0, 3.15, "#d8d4cc")] + rail(.25, 3.15, 1.05, 3.15, .95, "#f4f4f0", .12, ends=4.1)
    townb24("440237007", "Różowy dom szczytem do ulicy z białym balkonem, ul. Borki",
            "a house of two storeys in pink render, its gable to Borki under a roof of anthracite sheet tiles with a red brick "
            "chimney, brown windows one above another in the gable and a small one under the peak, a balcony behind a white "
            "railing on the cut north-western corner. Seen: from Borki over a row of thujas, August 2024; the ground floor and "
            "the back are guesses.",
            dict(wall=pink07, side=pink07, gable=pink07, trim=pink07, plinth="#a8a296", roof=roof07, frame=wood07, door=wood07, glass="#4d5a62", chimney="#9a4a36"),
            eave_m=5.6, plinth_m=.4, anchors=dict(front=[22.9703074, 53.8529853]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.4, rect_m=[0, 8.3, 0, 10.7], color=roof07)], dormers=[]),
            facades=dict(left=side_windows(6.5, 9.0, sill=1.2, frame=wood07), right=side_windows(3.0, 7.0, sill=4.0, frame=wood07)),
            blocks=b, chimneys=[dict(t_m=4.1, d_m=4.0, top_m=9.4)])

    # --- Spacerowa (September 2017, the only pass). Frames: t from the left as seen from the street, the front at d = 0.
    SP = view("ulica Spacerowa", "2017-09")
    townp, _ = writers(out, DATES, SP, "Street front read off Street View")
    cream1, grey1, wood1 = "#e8dfc0", "#8c9094", "#6a3a26"
    b = [slab(3.6, 8.0, 0, 1.4, 3.0, 5.4, cream1, pattern="timber"), slab(3.4, 8.2, -.2, 1.8, 5.4, 7.2, cream1, shape="gable", top=grey1)]
    b += balcony(3.6, 8.0, 3.2, 1.3, "slats", wood1) + door(5.0, .9, 2.1, wood1, y=3.2) + pane(6.6, 1.1, 3.8, 5.0, wood1, 2)
    b += pane(5.8, .8, 5.6, 6.4, wood1, 1)
    b += pane(1.8, 1.2, 1.0, 2.4, wood1, 2) + pane(3.8, 1.2, 1.0, 2.4, wood1, 2) + door(6.0, 1.0, 2.2, wood1, y=.6) + pane(10.6, 1.3, 1.0, 2.4, wood1, 2)
    b += [slab(4.6, 7.6, -1.6, 0, .55, .6, "#a8a296")] + stairs(7.6, 8.8, .6, 4, "#a8a296", d=-1.6) + rail(4.6, 7.6, -1.6, .6, .9, wood1, .2)
    townp("247156427", "Dom w kremowym sidingu z lukarną i balkonem, ul. Spacerowa 1",
          "a house of one storey and an attic clad in cream horizontal siding under a gable roof of grey sheet with its ridge "
          "along the street: in the middle a wall dormer under its own gable with a brown balcony door behind a balcony of "
          "brown boards, below it a raised porch with steps and a brown railing; brown windows. Seen: the front and the "
          "eastern gable from the corner with Staszica, September 2017; the back is a guess.",
          dict(wall=cream1, side=cream1, gable=cream1, trim=WHITE, plinth="#8f8a84", roof=grey1, frame=wood1, door=wood1, glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=3.0, plinth_m=.6, anchors=dict(front=[22.9714156, 53.8544836]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.4, rect_m=[0, 13.1, 0, 11.8], color=grey1,
                                               gable_windows=dict(count=1, width_m=1.0, height_m=1.1, sill_m=4.2))], dormers=[]),
          facades=dict(left=side_windows(3.5, 8.5, frame=wood1), right=side_windows(3.5, 8.5, frame=wood1)),
          blocks=b, chimneys=[dict(t_m=9.5, d_m=5.9, top_m=8.2)])

    white3, red3 = "#e8e6de", "#a8442e"
    b = pane(2.6, 1.0, 1.0, 2.2, WHITE, 2) + pane(5.6, 1.0, 1.0, 2.2, WHITE, 2) + door(8.3, .9, 2.0, BROWN, y=.2)
    townp("247156440", "Stary niski dom pod czerwoną blachą z deskowanym szczytem, ul. Spacerowa 3",
          "an old low house of one storey in white render under a gable roof of red sheet with a brick chimney, its eastern "
          "gable boarded in white upright boards with a small window, white windows towards the street; a yellow timber shed "
          "under a red roof beside it. Seen: from the corner with Staszica, September 2017, the front half behind a hedge; the "
          "back is a guess.",
          dict(wall=white3, side=white3, gable="#f2f0e8", trim=white3, plinth="#8f8a84", roof=red3, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.1, plinth_m=.4, anchors=dict(front=[22.9717023, 53.8543735]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.6, rect_m=[0, 12.2, 0, 9.0], color=red3,
                                               gable_windows=dict(count=1, width_m=.7, height_m=.8, sill_m=3.9))], dormers=[]),
          facades=dict(right=side_windows(3.0, 6.0), left=side_windows(4.5)),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=4.5, top_m=7.4)])

    white2, dark2 = "#efeee9", "#3e3e42"
    b = [dict(shape="panel", rect_m=[3.0, 10.8, -.06, 0], from_m=6.0, to_m=10.0, line_m=[[0, 0], [30, 0]],
              outline_m=[[3.0, 6.0], [10.8, 6.0], [6.9, 10.0]], reach_m=[0, .06], color="#8a6040", top="#8a6040", pattern="timber_upright")]
    b += balcony(4.4, 9.4, 6.0, 1.0, "bars", "#2a2a2a") + pane(6.9, 2.4, 6.1, 8.2, WHITE, 3)
    b += pane(5.0, 1.2, 3.4, 4.8, WHITE, 2) + pane(8.8, 1.2, 3.4, 4.8, WHITE, 2) + pane(5.0, 1.2, 1.0, 2.4, WHITE, 2) + pane(8.8, 1.2, 1.0, 2.4, WHITE, 2)
    townp("247156434", "Biały dom pod stromym ciemnym dachem z balkonem w szczycie, ul. Spacerowa 2",
          "a house of two storeys and an attic in white render with its gable to the street under a steep roof of dark grey "
          "sheet with a chimney: the top of the gable boarded in brown upright boards over a balcony on a dark railing before a "
          "wide attic window, white windows below. Seen: over the brick wall and the red gate from the street, September 2017; "
          "the ground floor, the sides and the back are guesses.",
          dict(wall=white2, side=white2, gable=white2, trim=white2, plinth="#a8a296", roof=dark2, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=6.0, plinth_m=.4, anchors=dict(front=[22.9712186, 53.8542706]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.0, rect_m=[0, 13.8, 0, 14.2], color=dark2)], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.0, 11.0) for y in (1.0, 3.4)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.0, 11.0) for y in (1.0, 3.4)])),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=7.0, top_m=10.6)])

    grey5, roof5 = "#d4cfc4", "#4e4a48"
    b = balcony(1.0, 7.4, 3.4, 1.0, "bars", "#f2f0ea") + pane(2.4, 1.2, 4.0, 5.4, "#6a3a26", 2) + door(4.6, .9, 2.2, "#6a3a26", y=3.4) + pane(8.6, 1.2, 4.0, 5.4, WHITE, 2)
    b += [slab(1.0, 4.4, -1.4, 0, 0, 1.0, "#9a4a36", pattern="brick")] + [slab(1.2 + k * .5, 1.45 + k * .5, -1.42, -1.38, .3, .8, "#d4cfc4") for k in range(6)]
    b += pane(2.0, 1.2, 1.4, 2.6, WHITE, 2) + door(5.4, 1.0, 2.2, BROWN, y=.6) + pane(8.6, 1.2, 1.2, 2.6, WHITE, 2) + pane(5.65, .8, 6.6, 7.4, WHITE, 1)
    b += [slab(11.2, 11.3, -.08, 0, 0, 6.2, "#8a2e24")]
    townp("247156420", "Jasnoszary dom z białym balkonem i gankiem z ażurowej cegły, ul. Spacerowa 5",
          "a house of two storeys in pale greyish beige render with its gable to the street under a roof of dark sheet: a "
          "balcony on a white railing across the upper floor, a porch of red brick laid with openings like a lattice before "
          "the door, white windows and a dark red downpipe at the corner. Seen: from the street through a birch, September "
          "2017; the sides and the back are guesses.",
          dict(wall=grey5, side=grey5, gable=grey5, trim=grey5, plinth="#9a4a36", roof=roof5, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=6.0, plinth_m=.6, anchors=dict(front=[22.9720457, 53.8542491]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.2, rect_m=[0, 11.3, 0, 12.3], color=roof5)], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.0, 10.5) for y in (1.3, 4.0)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 7.0, 10.5) for y in (1.3, 4.0)])),
          blocks=b, chimneys=[dict(t_m=5.65, d_m=6.0, top_m=9.8)])

    blue7, brick7, tile7 = "#c6ccce", "#9a3e2e", "#b0503a"
    b = [slab(5.8, 9.6, -.04, 1.2, 0, 3.0, brick7, pattern="brick"), slab(-.02, 13.52, -.04, 1.2, 0, .7, "#b4aea4")]
    b += pane(7.8, 1.3, 1.1, 2.4, WHITE, 2) + pane(3.6, 1.3, 1.1, 2.4, WHITE, 2, d=2.6) + pane(11.4, 1.3, 1.1, 2.4, WHITE, 2, d=1.2)
    b += pane(3.6, 1.2, 4.0, 5.3, WHITE, 2, d=2.6) + pane(7.8, 1.6, 4.0, 5.3, WHITE, 2, d=1.1) + pane(11.4, 1.2, 4.0, 5.3, WHITE, 2, d=1.2)
    townp("247156441", "Szaroniebieski dom z ceglanym wykuszem pod czerwoną dachówką, ul. Spacerowa 7",
          "a house of two storeys in pale grey-blue render on a plinth of grey stone under a hipped roof of red tiles: in the "
          "middle of the front a bay of red brick standing forward with a window, white windows, a terrace at the side. Seen: "
          "from the corner with Nadrzeczna, September 2017; the back is a guess.",
          dict(wall=blue7, side=blue7, gable=blue7, trim=blue7, plinth="#b4aea4", roof=tile7, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=6.0, plinth_m=.7, anchors=dict(front=[22.9723227, 53.8541249]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.0, rect_m=[0, 13.5, 1.1, 9.8], color=tile7),
                                          dict(kind="hip", ridge="perpendicular", ridge_m=8.4, rect_m=[5.9, 13.8, 7.3, 13.9], color=tile7)], dormers=[]),
          blocks=b, chimneys=[dict(t_m=6.0, d_m=5.0, top_m=9.8)])

    beige6, grey6 = "#b89a80", "#a8a49c"
    b = [slab(-.02, 8.42, -.04, 0, 0, 3.0, grey6)]
    for y in (1.2, 4.0, 6.8):
        b += pane(2.2, 1.4, y, y + 1.4, WHITE, 2) + pane(6.2, 1.4, y, y + 1.4, WHITE, 2)
    townp("247156445", "Kostka w dwóch kolorach tynku, ul. Spacerowa 6",
          "a cube of three storeys under a low hipped roof, the ground floor in grey render and the two upper storeys in "
          "light brown, white windows of two lights in even rows. Seen: the front and the eastern side from the street, "
          "September 2017; the back is a guess.",
          dict(wall=beige6, side=beige6, gable=beige6, trim=beige6, plinth=grey6, roof="#5a4a44", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=8.8, plinth_m=.4, anchors=dict(front=[22.9718554, 53.8541400]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.8, rect_m=[0, 8.4, 0, 8.5], color="#5a4a44")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (2.5, 6.0) for y in (1.2, 4.0, 6.8)]),
                       left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=WHITE) for a in (2.5, 6.0) for y in (1.2, 4.0, 6.8)])),
          blocks=b, chimneys=[dict(t_m=4.2, d_m=4.2, top_m=10.6)])

    brown3a, red3a = "#6e4228", "#9a4632"
    townb23("247018814", "Drewniany domek z brązowych desek pod stromym czerwonym dachem, ul. Borki 3a",
            "a small house of one storey and an attic clad in brown-stained horizontal boards shaped like logs, its narrow "
            "gable to Borki under a steep roof of red-brown standing-seam sheet with a small window in the gable, a wider wing "
            "behind with a steel chimney. Seen: the gable over a tall thuja hedge from Borki, October 2023; the windows below "
            "and the back are guesses.",
            dict(wall=brown3a, side=brown3a, gable=brown3a, trim="#4a2c1c", plinth="#8f8a84", roof=red3a, frame=WHITE, door="#4a2c1c", glass="#4d5a62", chimney="#9a9a9a"),
            walls="timber", eave_m=2.9, plinth_m=.4, anchors=dict(front=[22.9702501, 53.8509783]), storeys=[], front=dict(doors=[], balconies=[]),
            roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.9, rect_m=[0, 4.9, 0, 11.5], color=red3a,
                                                 gable_windows=dict(count=1, width_m=.6, height_m=.7, sill_m=3.6)),
                                            dict(kind="gable", ridge="parallel", ridge_m=5.4, rect_m=[0, 8.8, 4.8, 11.5], color=red3a)], dormers=[]),
            blocks=pane(2.45, 1.0, 1.0, 2.2, WHITE, 2), facades=dict(right=side_windows(6.5, 10.0), left=side_windows(3.0, 8.0)),
            chimneys=[dict(t_m=6.0, d_m=8.0, top_m=6.2, size_m=[.25, .25])])

    WI = view("ulica Wioślarska", "2013-05")
    townw, _ = writers(out, DATES, WI, "Street front read off Street View")
    grey30 = "#b9c1c4"
    townw("440236830", "Długi niski warsztat pod szarą falistą blachą, ul. Wioślarska",
          "a long low building of one storey in pale grey-blue render, its narrow gable end to Wioślarska under a gable roof "
          "of grey corrugated sheet, a small window in the gable; behind a black steel fence and a blue tarpaulin. Seen: "
          "from Wioślarska, May 2013; the long sides and the back are guesses.",
          dict(wall=grey30, side=grey30, gable=grey30, trim=grey30, plinth="#8f8a84", roof="#9aa0a2", frame=WHITE, door="#6a6e70", glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=3.0, plinth_m=.3, anchors=dict(front=[22.9721956, 53.8530228]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=4.4, rect_m=[0, 5.7, 0, 15.6], color="#9aa0a2")], dormers=[]),
          blocks=pane(2.85, .8, 1.4, 2.4, WHITE, 2), facades=dict(left=side_windows(4.0, 9.0, 13.0), right=side_windows(4.0, 9.0, 13.0)))
    return out
