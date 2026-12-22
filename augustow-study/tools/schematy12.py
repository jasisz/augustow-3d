"""Buildings that took their look from the generic recipe, read off Street View (round twelve): the fire station and the
offices along Brzostowskiego, shops and yards round the Rynek, the lower end of Kwaśna and its neighbours. The plans from
the map, the eaves and ridges from the GUGiK surface model unless the photographs plainly say otherwise; places along the
fronts were read off the panoramas from the camera's own position. Walls that were not seen are guessed and say so.
Decoration stands at least a centimetre off the wall behind it and no two shades share a plane."""
from market import dates as _dates
from market import foliage, rail, stairs, writers
from schematy8 import WHITE, balcony, pane, slab, view
from schematy10 import door, side_windows
from schematy11 import on, window_on

GLASS, DARK, ANTH = "#4d5a62", "#33383c", "#363c42"
DATES = {
    "439609590": (1955, 1980, "rear part of a small house of two storeys with a garage at its side"),
    "440236294": (1960, 1990, "white yard building under a roof of one slope"),
    "439610306": (1970, 1995, "low windowless building along the pavement under a roof of one slope"),
    "1106006138": (2000, 2015, "timber hall of the landing stage under a green roof, with a kiosk before it"),
    "1106006084": (2000, 2015, "back part of the timber hall of the landing stage"),
    "1085184775": (2005, 2023, "white marquee of the landing stage"),
    "1106006210": (1990, 2002, "shop pavilion with three little red gables"),
    "244947751": (2017, 2023, "grey block of shops and flats with a glazed stair in the middle"),
    "439567138": (1990, 2005, "workshop and office of yellow brick"),
    "1135268084": (2015, 2023, "white cube of two storeys under a hipped roof"),
    "439610256": (1970, 1995, "rendered workshop with a boarded gate"),
    "439609551": (1920, 1955, "timber house boarded in red and brown under a red roof with a white dormer"),
    "439609815": (1985, 2002, "shop pavilion behind a steep skirt of brown tiles"),
    "439609873": (1950, 1990, "boarded garage and shed at the end of a yard"),
    "439609951": (1970, 1990, "grey yard building of two storeys with brown doors"),
    "439609908": (1970, 1995, "pale blue workshop with two gates"),
    "439610447": (1960, 1985, "outbuilding faced in pink blocks with a lower garage before it"),
    "250098920": (1935, 1965, "low grey rendered house under a roof falling to one side"),
    "439610129": (1965, 1985, "pale green house of two storeys over a brown basement, half of a longer row"),
    "439610529": (1920, 1950, "low timber house refaced in grey boards under graphite tiles"),
    "250101336": (1910, 1940, "old log cottage with boarded shutters under asbestos sheet"),
    "237779589": (1970, 1995, "garages in grey render under a sheet roof"),
    "439595245": (1965, 1985, "salmon half of a pair with a terrace over the porch, grown with creeper"),
    "1126997496": (2012, 2022, "cream house with a clinker porch and a steep front gable"),
    "440236572": (1920, 1955, "old barn of dark boards under rusty sheet"),
    "439609580": (1965, 1990, "raw grey house with a low flat part to the street"),
    "217424454": (1998, 2010, "block of flats of four storeys with roofed balconies on posts"),
    "245796325": (1950, 1980, "little boarded house with a gable on the front, refaced"),
    "245272601": (1960, 1985, "little white office under a low brown roof"),
    "246792064": (1920, 1955, "long low house in white siding with a glazed veranda, deserted and overgrown"),
    "250101349": (2005, 2024, "foil tunnels of a market garden"),
    "439610284": (1975, 1998, "workshop of white brick under a roof of one slope"),
    "1106006087": (2016, 2023, "white house over a stone-clad shop with a top storey in anthracite sheet"),
    "1126997547": (1978, 1998, "ochre house of two volumes under single slopes, boarded above"),
    "217424479": (2008, 2018, "large flat shop of grey panels"),
    "245171293": (2004, 2012, "large shop under a long tiled gable roof"),
    "232511170": (1996, 2006, "pavilion of the filling station under a hipped roof"),
    "244917772": (1995, 2008, "fire station with a tower and eight engine gates"),
    "1086560757": (1978, 1992, "flat shop of brick bays, painted pale grey"),
    "245274324": (1972, 1988, "office block of three storeys on a drawn-in ground floor, insulated later"),
    "237779567": (1970, 1990, "flat office of two storeys, insulated in white and grey")}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def wedge(t0, t1, d0, d1, base, y0, y1, color, axis="d", top=None, **more):
    """A body with a sloping top: from y0 at the near end to y1 at the far one, along d (away from the street) or t."""
    a, b = (t0, t1) if axis == "d" else (d0, d1)
    return dict(dict(shape="loft", axis=axis, rect_m=[t0, t1, d0, d1], from_m=base, to_m=max(y0, y1), ends_m=[[a, b, base, y0], [a, b, base, y1]],
                     color=color, top=top or color), **more)


def sheet(t0, t1, d0, d1, y0, y1, color, axis="d", thick=.12, over=.25):
    """A thin roof lying on such a slope, run out by `over` on every side."""
    l0, l1, a, b = (d0, d1, t0, t1) if axis == "d" else (t0, t1, d0, d1)
    k = (y1 - y0) / (l1 - l0)
    p, q = y0 - k * over, y1 + k * over
    rect = [t0 - over, t1 + over, d0 - over, d1 + over]
    return dict(shape="loft", axis=axis, rect_m=rect, from_m=min(p, q), to_m=max(p, q) + thick, ends_m=[[a - over, b + over, p, p + thick], [a - over, b + over, q, q + thick]],
                color=color, top=color)


def shed(t0, t1, d0, d1, base, y0, y1, wall, roof, axis="d", over=.25, **more):
    """A part under a roof of one slope: its wall above `base` and the sheet over it."""
    return [wedge(t0, t1, d0, d1, base, y0 - .02, y1 - .02, wall, axis, **more), sheet(t0, t1, d0, d1, y0, y1, roof, axis, over=over)]


def gate(t, w, h, color, d=0.0, pattern="timber_upright", frame=None):
    out = [slab(t - w / 2 - .08, t + w / 2 + .08, d - .04, d, 0, h + .08, frame)] if frame else []
    return out + [slab(t - w / 2, t + w / 2, d - .08, d, .02, h, color, **({"pattern": pattern} if pattern else {}))]


def french(t, w, y0, y1, frame, d=0.0, n=2, bars="#23272a"):
    """A tall window behind an iron rail."""
    return pane(t, w, y0, y1, frame, n, d=d) + rail(t - w / 2 - .05, t + w / 2 + .05, d - .14, y0, .95, bars, .13)


def flat(rect, color, y):
    return dict(kind="flat", rect_m=rect, ridge_m=y, color=color)


def unlined(out):
    """Leave out the thin line of trim under the eave: beneath an overhanging slope it would lie on top of the roof."""
    for e in out:
        p = e["params"]
        facades = p.setdefault("facades", {})
        for side in sorted({"front", *facades, *(p.get("blank") or [])}):
            facades[side] = dict(facades.get(side) or {}, plain=True)
    return out


def bare(**k):
    """A front with nothing but its own blocks."""
    return dict(dict(storeys=[], front=dict(doors=[], balconies=[]), cornice=dict(height_m=.02), chimneys=[]), **k)


def colors(wall, roof, frame=WHITE, plinth="#8a8682", door="#4a3a30", glass=GLASS, chimney="#8a5a4a", trim=None, **more):
    return dict(dict(wall=wall, side=wall, gable=wall, trim=trim or wall, plinth=plinth, roof=roof, frame=frame, door=door, glass=glass, chimney=chimney), **more)


def entries(h):
    out = []

    def street(where, date):
        return writers(out, DATES, view(where, date), "Street front read off Street View")[0]

    # Frames: t from the left as seen from the street, the front of the outline at d = 0.
    # --- Kościuszki 29: the part behind 29a (kosciuszki.py) that the map draws as a house of its own.
    k24 = street("ulica Tadeusza Kościuszki", "2024-08")
    cream, brown = "#d3c0a4", "#4a3a34"
    b = [slab(8.6, 10.6, 11.4, 18.6, 0, 4.6, cream)] + gate(9.65, 1.7, 2.3, brown, d=11.4) + pane(8.95, .35, 2.9, 3.7, brown, 1, d=11.4)
    k24("439609590", "Tylna część domu z garażem z boku, ul. Kościuszki 29",
        "the rear part of the beige house no. 29: cream render under a brown roof whose western slope runs down over a garage "
        "with a dark brown door set back behind the house, beside a small shed and a garden. Seen: the garage and the side at a "
        "slant from Kościuszki, August 2024; the back is a guess.",
        colors(cream, "#4a403c", "#664035"), eave_m=4.6, plinth_m=.3, anchors=dict(front=[22.9727464, 53.8465866]),
        annexes=[dict(rect_m=[-.4, 7.9, -.4, 9.45], height_m=3.0, color=cream)],
        roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=7.6, eave_m=4.6, rect_m=[0, 10.6, 9.6, 18.6], color="#4a403c")], dormers=[]),
        facades=dict(back=side_windows(2.5, 6.0), left=dict(plain=True)), blocks=b, **bare())

    # --- Sienkiewicza by the corner of Mostowa, September 2024.
    s24 = street("ulica Henryka Sienkiewicza", "2024-09")
    white1, zinc = "#e2e2de", "#8d9ba6"
    b = shed(0, 7.1, 3.3, 8.3, 2.3, 2.4, 3.1, white1, zinc) + shed(7.1, 14.2, 0, 8.4, 2.3, 3.4, 4.9, white1, "#9aa0a2")
    b += door(4.6, .9, 2.0, "#7a4a34", d=3.3) + [slab(2.6, 3.9, 3.22, 3.26, .4, 2.0, "#6a3a30")]
    b += [slab(2.6 + .26 * k, 2.66 + .26 * k, 3.17, 3.2, .4, 2.0, "#8a5444") for k in range(6)]
    s24("440236294", "Biały budynek gospodarczy pod dachem jednospadowym, ul. Sienkiewicza",
        "a low white yard building behind the brown pales of the garden of Sienkiewicza 1, its roof of blue-grey sheet falling "
        "to the garden, a trellis of brown laths and a door on it, and behind it a higher part, also under one slope. "
        "Seen: the end and the garden side over the fence from Sienkiewicza, September 2024; the back is a guess.",
        colors(white1, zinc), eave_m=2.3, plinth_m=.2, anchors=dict(front=[22.9831134, 53.8456630]),
        roof=dict(overhang_m=0, parts=[flat([0, 14.2, 0, 8.4], zinc, 2.35)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    pink, ochre = "#cdb6a8", "#c69c40"
    b = [slab(0, 11.7, -.03, 0, 1.75, 2.45, ochre), slab(0, 11.7, -.06, 0, 0, .3, "#c89c6c")] + [slab(t, t + .02, -.075, -.055, 0, .3, "#9a7450") for t in [.45 * k for k in range(1, 26)]]
    b += shed(0, 11.7, 0, 3.3, 2.45, 2.5, 2.8, ochre, "#8d9598", over=.12) + [wedge(0, 5.2, 3.3, 6.3, 2.45, 2.78, 2.5, ochre), sheet(0, 5.2, 3.45, 6.3, 2.82, 2.5, "#8d9598", over=.12)]
    s24("439610306", "Niski budynek bez okien przy chodniku, ul. Sienkiewicza",
        "a low windowless building with its long wall along the pavement by the car park: rough render painted ochre above and "
        "dirty pink below, a foot of sandy tiles, a thin roof of corrugated sheet with a zinc edge. Seen: the whole wall from "
        "Sienkiewicza, September 2024; the back is a guess.",
        colors(pink, "#8d9598"), eave_m=2.45, plinth_m=.02, anchors=dict(front=[22.9835651, 53.8456994]),
        roof=dict(overhang_m=0, parts=[flat([0, 11.7, 0, 6.4], "#8d9598", 2.5)], dormers=[]), blank=["left", "right"], blocks=b, **bare())

    # --- The landing stage at the end of Kilińskiego by the Netta, September 2024.
    p24 = street("ulica Jana Kilińskiego przy porcie", "2024-09")
    log, green = "#8c4a2a", "#2f5a48"
    b = [slab(10.9, 13.3, -8.6, -3.4, 0, 2.35, log, pattern="timber"), slab(10.55, 13.6, -8.9, -3.1, 2.4, 3.25, log, shape="gable", top=green)]
    b += [slab(10.8, 10.9, d, d + .8, .15, 2.0, "#6e3a22", pattern="timber_upright") for d in (-8.2, -7.1, -6.0, -4.9)] + [slab(10.2, 10.88, -8.6, -3.4, 2.1, 2.2, green), slab(10.2, 10.88, -8.6, -3.4, 0, .12, "#7a4a30")]
    p24("1106006138", "Drewniana hala portu z zielonym dachem i kioskiem, ul. Kilińskiego",
        "a hall of the landing stage boarded in horizontal boards of red-brown stain, its wide low gable without windows "
        "to the car park under a roof edged and covered in green sheet, and before its right corner a little timber kiosk with a "
        "row of narrow doors under a green awning. Seen: the gable and the kiosk from Kilińskiego, September 2024; the sign and "
        "posters are left out; the sides are guesses.",
        colors(log, green, "#e8e4da"), walls="timber", eave_m=2.9, plinth_m=.15, anchors=dict(front=[22.9845440, 53.8467990]),
        roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.0, rect_m=[0, 13.6, 0, 7.0], color=green, verge_m=[.35, 0])], dormers=[]),
        blank=["back"], annexes=[dict(rect_m=[-.4, 3.1, 7.12, 9.6], height_m=2.4, color=log)], blocks=b, **bare())
    p24("1106006084", "Drewniana hala portu, część od rzeki, ul. Kilińskiego",
        "the back part of the timber hall of the landing stage under the same green roof, boarded in the same red-brown boards. "
        "Seen: only the roof and a corner behind the front part, from Kilińskiego, September 2024; the sides and the end to the "
        "water are guesses.",
        colors(log, green, "#e8e4da"), walls="timber", eave_m=2.9, plinth_m=.15, anchors=dict(front=[22.9846198, 53.8468437]),
        roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=5.0, rect_m=[0, 13.6, 0, 11.9], color=green, verge_m=[0, .35])], dormers=[]),
        facades=dict(back=dict(doors=[dict(t_m=6.8, width_m=1.8, height_m=2.2)], openings=[dict(at_m=a, width_m=1.6, sill_m=.9, height_m=1.3, frame="#e8e4da") for a in (3.0, 10.6)]),
                     right=side_windows(3.0, 8.5, frame="#e8e4da")), blocks=[], **bare())
    canvas = "#e9ebea"
    b = [slab(7.9, 11.0, -.03, 0, .05, 2.1, "#5a5e60")] + [slab(t, t + .05, -.05, 0, 0, 2.3, "#c9cccc") for t in (.05, 3.5, 7.0, 11.4, 14.2, 17.5)]
    p24("1085184775", "Biały namiot portu, ul. Kilińskiego",
        "a long white marquee of the landing stage at the end of a gravel car park: canvas walls laced to upright poles, an open "
        "bay in the middle and a low pitched canvas roof. Seen: the long side from Kilińskiego, September 2024; the lettering "
        "is left out; the other sides are guesses.",
        colors(canvas, "#f1f2f1", plinth=canvas), eave_m=2.4, plinth_m=.02, anchors=dict(front=[22.9849656, 53.8467387]),
        roof=dict(overhang_m=.06, parts=[dict(kind="gable", ridge="parallel", ridge_m=3.6, rect_m=[0, 17.7, 0, 7.4], color="#f1f2f1", verge_m=.05)], dormers=[]),
        blank=["left", "right", "back"], blocks=b, **bare())

    # --- Nowomiejska, the pavilion among the thujas, September 2024.
    n24 = street("ulica Nowomiejska", "2024-09")
    plaster, tile, oxblood = "#e5e2da", "#a03a34", "#6c302c"
    b = [slab(0, 18.6, -.05, 0, 0, .45, "#7a4038", pattern="brick")]
    b += [slab(t, t + .5, -.12, 0, 0, 2.75, oxblood, pattern="brick") for t in (6.5, 7.6, 10.9, 12.0)]
    b += [slab(8.5, 10.6, -.04, 0, 0, 2.3, DARK), slab(8.65, 9.5, -.08, 0, .05, 2.2, "#51606a"), slab(9.6, 10.45, -.08, 0, .05, 2.2, "#51606a"), slab(8.45, 10.65, -.1, 0, 2.34, 2.8, "#3c2a26")]
    b += pane(3.6, 2.0, .75, 2.4, oxblood, 5) + [slab(2.6, 4.6, -.105, 0, y, y + .05, oxblood) for y in (1.28, 1.82)] + pane(15.4, 1.6, .75, 2.4, oxblood, 4)
    n24("1106006210", "Pawilon z trzema czerwonymi szczytami, ul. Nowomiejska",
        "a little shop pavilion in a garden of clipped thujas by the parking: white walls with pilasters and a foot of oxblood "
        "brick, a door in the middle under a tall white gable, and at either end of the roof of red pressed tiles a little hipped "
        "roof of its own, so that three peaks stand in a row. Seen: the front from Nowomiejska, September 2024, partly behind the "
        "thujas; the signs are left out; the sides and the back are guesses.",
        colors(plaster, tile, oxblood, oxblood), eave_m=2.95, plinth_m=.02, anchors=dict(front=[22.9803464, 53.8461660]),
        roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=4.0, rect_m=[0, 18.6, 0, 6.7], color=tile, gable=oxblood),
                                        dict(kind="hip", ridge="parallel", ridge_m=5.3, rect_m=[.8, 6.3, .3, 6.0], eave_m=3.2, color=tile),
                                        dict(kind="hip", ridge="parallel", ridge_m=5.4, rect_m=[12.8, 18.2, .3, 6.0], eave_m=3.2, color=tile),
                                        dict(kind="gable", ridge="perpendicular", ridge_m=5.3, rect_m=[6.3, 12.7, 0, 6.7], color=tile, gable=plaster, verge_m=.25)], dormers=[]),
        facades=dict(left=side_windows(3.3, frame=oxblood), right=side_windows(3.3, frame=oxblood)), blocks=b, **bare(chimneys=[dict(t_m=14.6, d_m=4.4, top_m=6.0), dict(t_m=3.0, d_m=4.6, top_m=5.8)]))

    # --- Ściegiennego 3, September 2024.
    sc = street("ulica Księdza Piotra Ściegiennego", "2024-09")
    pale, conc, slate, joint = "#c3c6c9", "#a5a3a1", "#777b80", "#5a5e62"
    b = [slab(4.7, 10.1, -.05, 0, 0, 3.25, conc), slab(14.7, 22.7, -.05, 0, 0, 3.25, conc)]
    b += [slab(2.0, 4.7, -.35, 1.0, 0, 10.2, slate), slab(10.1, 14.7, -.35, 3.0, 0, 10.2, slate), slab(12.0, 12.6, .6, 1.2, 10.2, 11.5, ANTH)]
    b += [slab(4.7, 10.1, -.12, 0, y, y + .22, "#dddfe0") for y in (3.25, 6.05)] + [slab(14.7, 22.7, -.12, 0, y, y + .22, "#dddfe0") for y in (3.25, 6.05)]
    b += [slab(t, t + .02, -.37, -.3, y0, y1, joint) for t, y0, y1 in ((11.1, 0, 10.2), (13.68, 0, 10.2))]
    b += [slab(t0, t1, -.37, -.3, y, y + .03, joint) for t0, t1 in ((2.0, 4.7), (10.1, 14.7)) for y in (3.3, 6.1, 8.7)]
    b += [slab(t0, t1, -.12, 0, 2.62, 3.18, ANTH) for t0, t1 in ((4.9, 9.6), (15.6, 21.2))]
    b += [slab(t0, t1, -.15, -.1, 2.7 + .12 * k, 2.75 + .12 * k, "#23272a") for t0, t1 in ((4.9, 9.6), (15.6, 21.2)) for k in range(4)]
    for t, w in ((6.6, 2.3), (8.95, .7), (16.8, 2.2), (20.0, 2.2)):
        b += pane(t, w, .1, 2.45, ANTH, 3 if w > 1 else 1, d=-.05)
    b += pane(12.4, 2.3, .1, 2.45, ANTH, 4, d=-.35) + pane(12.4, 2.3, 3.5, 5.7, ANTH, 3, d=-.35) + pane(12.4, 2.3, 6.3, 8.5, ANTH, 3, d=-.35)
    b += [slab(11.5, 12.2, -.41, -.34, 9.1, 9.5, "#23272a"), slab(12.6, 13.3, -.41, -.34, 9.1, 9.5, "#23272a")]
    for t in (6.0, 7.4, 8.8, 16.1, 17.5, 19.2, 20.6):
        b += french(t, .85, 3.6, 5.65, ANTH, n=1)
    b += [slab(5.5, 9.3, -.02, 3.0, 8.4, 9.9, pale), slab(5.4, 9.4, -.2, 3.1, 9.9, 10.05, ANTH), slab(15.4, 21.4, -.02, 3.0, 8.4, 9.9, pale), slab(15.3, 21.5, -.2, 3.1, 9.9, 10.05, ANTH)]
    for t in (7.4, 17.2, 19.9):
        b += [slab(t - 1.05, t + 1.05, -.12, 0, 6.35, 8.75, slate)] + french(t, 1.5, 6.5, 8.5, ANTH, d=-.12)
    sc("244947751", "Nowy szary dom handlowo-mieszkalny z przeszkloną klatką, ul. Ściegiennego 3",
       "a new block of three storeys in shades of grey: shop windows in anthracite frames between piers of raw concrete under "
       "louvres, French windows behind black railings with pale piers between them, wider ones in dark frames on the top floor, "
       "and two tall bays of slate-grey panels, one on the left corner and one in the middle with the glazed door and the stair "
       "windows, under a steep roof of anthracite sheet. Seen: the front from Ściegiennego, September 2024; the shop sign is "
       "left out; the sides and the back are guesses.",
       colors(pale, "#4a4e52", ANTH, slate, ANTH, chimney="#55595d"), eave_m=8.4, plinth_m=.02, anchors=dict(front=[22.9818776, 53.8423201]),
       roof=dict(overhang_m=.25, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=13.2, rect_m=[0, 11.0, 0, 14.5], color="#4a4e52", gable=pale),
                                        dict(kind="gable", ridge="parallel", ridge_m=12.9, rect_m=[5.5, 22.7, 0, 10.5], color="#4a4e52", gable=pale)], dormers=[]),
       facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.5, frame=ANTH) for a in (3.0, 7.0) for y in (4.1, 6.8)]),
                    left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.5, frame=ANTH) for a in (4.0, 9.0) for y in (1.2, 4.1, 6.8)])),
       blocks=b, **bare())

    # --- Polna, the yellow brick workshop, September 2024.
    po = street("ulica Polna", "2024-09")
    yb, shingle, wbr = "#c39c58", "#7d6a5c", "#4a2c26"
    b = shed(0, 8.9, 0, 5.3, 3.95, 4.0, 4.3, yb, "#6e6a66", pattern="brick") + shed(0, 17.2, 5.35, 11.5, 3.95, 4.3, 4.7, yb, "#6e6a66", pattern="brick")
    b += [slab(17.2, 31.1, 5.35, 11.5, 3.95, 5.4, yb, pattern="brick")]
    b += gate(12.4, 2.6, 3.0, "#3a302c", d=5.35, pattern=None) + gate(14.6, .95, 2.1, "#8a2e2a", d=5.35) + pane(12.4, .9, 3.25, 3.85, "#8a2e2a", 1, d=5.35)
    b += [slab(1.6, 4.4, -.07, 0, 0, 2.9, "#5a4a42", pattern="timber_upright")] + pane(6.6, 1.4, 1.2, 2.4, wbr, 2)
    for t, w in ((20.2, 1.5), (22.3, 1.5), (24.7, 1.5), (30.4, 1.25)):
        b += pane(t, w, 3.85, 5.0, wbr, 1, d=5.35)
    for t, w in ((20.3, 1.45), (22.4, 1.45), (24.6, 1.5), (27.7, .7)):
        b += pane(t, w, 1.0, 2.45, wbr, 2 if w > 1 else 1, d=5.35)
    for t in (18.5, 26.5):
        b += door(t, 1.0, 2.35, wbr, d=5.35, y=.3) + stairs(t - 1.1, t + 1.1, .3, 2, "#b59a78", d=5.27, pad=.7)
        b += [dict(rect_m=[t + s - .16, t + s + .16, 4.5, 4.82], from_m=.25, to_m=3.05, shape="column", color="#8f7d70", top="#8f7d70") for s in (-.85, .85)]
    b += [slab(17.5, 27.4, 4.4, 5.35, 3.05, 3.2, "#8f7d70")]
    b += gate(29.9, 2.4, 2.6, "#54342c", d=5.35, pattern="timber") + [slab(28.0, 28.1, 5.25, 5.35, .1, 5.4, wbr)]
    po("439567138", "Warsztat z żółtej cegły z dwoma szczytami, ul. Polna",
       "the workshop and office of a tyre service in even yellow brick: on the right a part of two storeys with a wide gable and "
       "a narrow one under brown shingles, square brown windows, two doors up round steps between stone columns and a brown "
       "gate, on the left a long low workshop with an open bay, a dark red door and a wing coming forward to the fence. Seen: "
       "from Polna, September 2024; all signs, the pylon and the figures on it are left out; the back is a guess.",
       colors(yb, shingle, wbr, "#8a6a44", wbr), walls="brick", eave_m=3.95, plinth_m=.02, anchors=dict(front=[22.9745443, 53.8428657]),
       roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.3, eave_m=5.4, rect_m=[17.2, 31.1, 5.35, 11.5], color=shingle),
                                        dict(kind="gable", ridge="perpendicular", ridge_m=6.95, eave_m=5.4, rect_m=[18.0, 26.8, 5.35, 11.5], color=shingle, verge_m=[.5, 0]),
                                        dict(kind="gable", ridge="perpendicular", ridge_m=6.5, eave_m=5.4, rect_m=[28.4, 31.1, 5.35, 11.5], color=shingle, verge_m=[.5, 0])], dormers=[]),
       blank=["left"], blocks=b, **bare(chimneys=[]))

    # --- Kopernika 12 and 32, September and August 2024.
    ko9 = street("ulica Mikołaja Kopernika", "2024-09")
    wh, mocca, ch = "#efefec", "#d7c3af", "#3b3e41"
    wood = "#7a4a34"
    b = [slab(6.0, 8.7, 0, 2.2, 2.9, 6.3, wh), slab(8.35, 8.7, 0, .35, 0, 2.9, wh), slab(2.8, 6.0, -.03, 0, 4.7, 5.8, mocca), slab(6.0, 6.02, .3, 2.1, .1, 2.8, mocca)]
    b += [slab(0, 8.7, -.07, 0, 2.75, 3.0, "#dcdcd8")]
    b += french(1.65, 2.0, 3.35, 5.8, wood, bars=ANTH) + french(7.2, 2.0, 3.35, 5.8, wood, bars=ANTH) + pane(1.65, 1.9, .3, 2.35, wood, 2) + door(7.0, 1.0, 2.2, ANTH, d=2.2, y=.1)
    ko9("1135268084", "Biała kostka z wnęką wejścia, ul. Kopernika 12",
        "a new white cube of two storeys under a low hipped roof of charcoal tiles with a snow rail: two tall windows in brown "
        "frames behind level grey rails upstairs with a panel of sandy boards between them, a band under them, a tall window "
        "below and the grey door in a recess behind a square post; a fence of anthracite slats between sandstone piers. Seen: "
        "the front from Kopernika, September 2024; the sides and the back are guesses.",
        colors(wh, ch, wood, "#b9b2a6", ANTH, chimney="#5a5e60"), eave_m=6.3, plinth_m=.2, anchors=dict(front=[22.9745316, 53.8453129]),
        roof=dict(overhang_m=.55, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=8.5, rect_m=[0, 8.7, 0, 15.1], color=ch)], dormers=[]),
        facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=wood) for a in (3.0, 8.0) for y in (1.0, 4.0)]),
                     right=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.4, frame=wood) for a in (4.0, 9.0) for y in (1.0, 4.0)])),
        blocks=b, **bare(chimneys=[dict(t_m=4.4, d_m=9.0, top_m=9.0)]))

    ko8 = street("ulica Mikołaja Kopernika", "2024-08")
    board, honey, graph = "#8e8780", "#a85e30", "#43474c"
    b = [slab(0, 7.0, -.06, 0, 0, .35, "#8f8f8c", pattern="brick"), slab(0, 7.0, -.09, 0, .35, .43, honey), slab(0, .12, -.08, 0, .43, 2.75, honey), slab(6.9, 7.04, -.08, 0, .43, 2.75, honey)]
    for t in (2.2, 4.0):
        b += [slab(t - .58, t + .58, -.05, 0, .95, 2.25, honey), slab(t - .42, t + .42, -.08, 0, 1.1, 2.12, "#2e3438"), slab(t - .03, t + .03, -.1, 0, 1.1, 2.12, "#23272a")]
    b += [sheet(4.0, 4.75, 1.35, 2.35, 4.02, 4.88, "#6f8796", thick=.1, over=.02)]
    ko8("439610529", "Niski dom z szarych desek pod grafitową dachówką, ul. Kopernika 32",
        "a low old house refaced in wide horizontal boards stained grey, with corner boards, a sill board and the frames of its "
        "two small dark windows in honey-coloured wood, a foot of grey split stone and a steep roof of graphite tiles with a "
        "skylight and a chimney clad in sheet; it leans on the old log cottage to the right. Seen: the front from Kopernika, "
        "August 2024; an earlier entry had it on the outline of the cottage. The left side and the back are guesses.",
        colors(board, graph, honey, "#8f8f8c", chimney="#4c5054"), walls="timber", eave_m=2.8, plinth_m=.35, anchors=dict(front=[22.9715990, 53.8464579]),
        annexes=[dict(rect_m=[2.7, 5.4, 8.6, 10.3], height_m=2.4, color=board)],
        roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.3, rect_m=[0, 7.1, 0, 8.4], color=graph, verge_m=[.25, 0])], dormers=[]),
        blank=["right"], facades=dict(left=side_windows(4.0, frame=honey)), blocks=b, **bare(chimneys=[dict(t_m=4.0, d_m=4.4, top_m=6.9, size_m=[.6, .5])]))
    old, skirt, shut, asb = "#6b5140", "#5a463a", "#5a3626", "#827d73"
    b = [slab(2.15, 7.8, -.05, 0, .25, 1.0, skirt, pattern="timber_upright"), slab(2.15, 7.85, -.09, 0, 1.0, 1.08, "#7a5c46"), slab(2.15, 7.85, -.08, 0, 2.5, 2.72, "#7a4a30")]
    for t, l, r in ((3.95, shut, shut), (5.95, "#b0702c", shut)):
        b += [slab(t - .5, t + .5, -.05, 0, 1.1, 2.42, "#8e8676")] + pane(t, .8, 1.2, 2.32, "#b9b2a0", 2, d=-.04)
        b += [slab(t + s * .75 - .24, t + s * .75 + .24, -.07, 0, 1.12, 2.4, c, pattern="timber_upright") for s, c in ((-1, l), (1, r))]
        b += [slab(t + s * .75 - .22, t + s * .75 + .22, -.09, 0, y, y + .07, "#4a2c20") for s in (-1, 1) for y in (1.35, 2.1)]
    ko8("250101336", "Stara chata z bali z okiennicami, ul. Kopernika 32",
        "an old log cottage grown together with the grey house on its left under one ridge: dark weathered horizontal logs, a "
        "skirting of upright boards under the sills, two windows of four panes in worn pale frames between boarded shutters, "
        "one of them bleached to orange, and a steep roof of old corrugated asbestos; a big maple at its right corner. Seen: the "
        "front from Kopernika, August 2024; an earlier entry had the grey house on this outline. The back is a guess.",
        colors(old, asb, "#b9b2a0", "#8a8478", chimney="#8a5a44"), walls="timber", eave_m=2.75, plinth_m=.25, anchors=dict(front=[22.9716661, 53.8464304]),
        roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=6.2, rect_m=[2.15, 7.8, 0, 8.3], color=asb, gable=skirt, pattern="timber_upright", verge_m=[0, .25])], dormers=[]),
        blank=["left"], facades=dict(right=side_windows(5.5, frame="#b9b2a0", width=.8, height=1.1)), blocks=b, **bare())

    foil, hoop = "#cfd8d6", "#9aa6a6"
    b = [slab(x0 + .2, x1 - .2, -.04, 0, .05, .3, "#b8c2c0") for x0, x1 in ((3.0, 7.1),)]
    ko8("250101349", "Tunele foliowe przy warsztacie, ul. Kopernika 56",
        "where the map has the house no. 56 stand the foil tunnels of a market garden, two long half-barrels of milky foil on "
        "steel hoops side by side behind a brown fence. Seen: their ends from Kopernika, August 2024; the GUGiK survey of May "
        "2025 reads bare ground here, so they are taken in the way they stood on the photograph, and their height is a guess.",
        colors(foil, foil, hoop, foil), eave_m=.6, plinth_m=.02, anchors=dict(front=[22.9689377, 53.8475960]),
        roof=dict(overhang_m=.02, parts=[dict(kind="barrel", ridge="perpendicular", ridge_m=2.6, rect_m=[0, 4.9, 2.2, 12.7], color=foil, verge_m=.02),
                                         dict(kind="barrel", ridge="perpendicular", ridge_m=2.6, rect_m=[5.2, 10.1, 2.2, 11.3], color=foil, verge_m=.02)], dormers=[]),
        annexes=[dict(rect_m=[2.6, 7.5, -.3, 2.25], height_m=.05, color="#a6a49c", top="#a6a49c")], blank=["left", "right", "back"], blocks=[], **bare())
    silic = "#dcdad3"
    b = [wedge(0, 9.15, 0, 20.1, 4.2, 4.9, 6.4, silic, "t", pattern="brick"), sheet(0, 9.15, 0, 20.1, 4.92, 6.42, "#6a4a40", "t", over=.35)]
    b += gate(6.9, 2.4, 3.0, "#2f2c2a", pattern=None) + pane(7.0, 1.0, 4.1, 5.5, "#6a4434", 1) + [slab(1.0, 5.2, -1.2, 0, 0, 2.6, "#a8825a", pattern="timber")]
    ko8("439610284", "Warsztat z białej cegły pod dachem jednospadowym, ul. Kopernika 54-56",
        "a workshop at the end of the yard between the tunnels and no. 54: white silicate brick above and sandy render below "
        "under one slope of brown sheet rising to the right, a brown window in the gable, an open gate below and a wall of stacked "
        "firewood before it. Seen: the end to the street from Kopernika, August 2024, forty metres off; the sides and the back "
        "are guesses.",
        colors("#d8c8a8", "#6a4a40", "#6a4434"), eave_m=4.2, plinth_m=.2, anchors=dict(front=[22.9691695, 53.8477331]),
        roof=dict(overhang_m=0, parts=[flat([0, 9.15, 0, 20.1], "#6a4a40", 4.25)], dormers=[]), facades=dict(right=side_windows(5.0, 10.0, 15.0, frame="#6a4434")),
        blank=["left", "back"], blocks=b, **bare())

    # --- Kwaśna, from the river down to Rajgrodzka, August and September 2024.
    q8, q9 = street("ulica Kwaśna", "2024-08"), street("ulica Kwaśna", "2024-09")
    gr, dsheet, dg = "#c3c9cd", "#4a4240", "#4c342c"
    b = shed(0, 8.0, 0, 8.0, 3.6, 3.8, 4.8, gr, dsheet) + [slab(8.0, 11.3, 4.45, 8.0, 0, 2.2, gr)] + shed(8.0, 11.3, 4.45, 8.0, 2.2, 2.3, 2.6, gr, dsheet, over=.15)
    b += pane(2.2, 1.2, 2.85, 3.4, "#7a4a38", 1) + pane(6.0, 1.3, 2.9, 3.45, "#7a4a38", 1) + pane(2.2, 1.6, .75, 1.85, "#7a4a38", 3)
    b += gate(5.2, 2.7, 1.9, dg, pattern="timber_upright", frame="#6a4a40") + [slab(3.85, 6.55, -.08, 0, 1.95, 2.3, "#39424a")] + [slab(5.18, 5.23, -.1, 0, .02, 1.9, "#2f201a")]
    b += door(9.1, .8, 1.8, dg, d=4.45) + pane(10.2, .7, 1.3, 1.75, "#7a4a38", 1, d=4.45)
    q9("439610256", "Szary warsztat z drewnianą bramą, ul. Kwaśna 9",
       "the workshop beside the red deck of no. 9: a tall box in rough pale grey render under a roof of one slope rising away "
       "from the street, two little brown windows under the eave, one below, a panelled brown gate under a strip of glass, and "
       "at its right a low lean-to with a door; a mesh gate in a yellow-brown frame before it. Seen: from Kwaśna, September "
       "2024; the back is a guess.",
       colors(gr, dsheet, "#7a4a38"), eave_m=3.6, plinth_m=.02, anchors=dict(front=[22.9741710, 53.8457240]),
       annexes=[dict(rect_m=[8.05, 11.6, 4.0, 8.4], height_m=2.2, color=gr)],
       roof=dict(overhang_m=0, parts=[flat([0, 8.0, 0, 8.0], dsheet, 3.65)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    red, bre, tan, rt = "#8f3024", "#a8682c", "#b48c5a", "#a2343a"
    b = [slab(0, 1.73, -.03, 0, .2, 2.5, red, pattern="timber_upright"), slab(1.73, 2.6, -.03, 0, .2, 2.5, bre, pattern="timber_upright"), slab(2.6, 8.4, -.03, 0, .2, 2.5, red, pattern="timber_upright")]
    b += [slab(t, t + .12, -.05, 0, 1.0, 2.5, "#2f5a40") for t in (2.96, 4.19, 5.42)]
    b += [slab(3.82, 3.88, .28, .45, 3.2, 4.0, WHITE)]                         # the bar of the dormer window
    b += pane(1.1, .5, 1.6, 2.1, WHITE, 1, d=-.03) + pane(8.0, .45, 1.6, 2.1, WHITE, 1, d=-.03)
    for t in (3.65, 4.85):
        b += pane(t, 1.0, 1.05, 2.1, WHITE, 2, d=-.03) + [slab(t - .5, t + .5, -.125, 0, 1.55, 1.6, WHITE)]
    b += pane(6.45, .65, 1.0, 2.1, WHITE, 1, d=-.03) + [slab(6.85, 7.7, -.08, 0, .2, 2.25, "#e8e0d0"), slab(6.92, 7.62, -.11, 0, .25, 2.18, "#b5652e", pattern="timber_upright"), slab(7.12, 7.42, -.13, 0, 1.3, 1.95, "#5d6a6e")]
    b += stairs(6.8, 7.8, .2, 1, "#a8a29a", d=-.03) + [slab(8.45, 9.7, 6.95, 9.0, 0, 2.6, "#6a4a34", pattern="timber"), sheet(8.4, 9.75, 6.95, 9.0, 3.1, 2.65, "#7a3430", "t", over=.12)] + pane(9.05, .9, 1.0, 2.1, WHITE, 2, d=6.95)
    b += [dict(rect_m=[t, t + w, -2.6, -1.5], from_m=0, to_m=y, shape="bush", color="#7a8a3a", top="#d6b93a") for t, w, y in ((1.8, 1.3, 1.3), (5.2, 1.2, 1.2))]
    q8("439609551", "Czerwony domek z białą lukarną, ul. Kwaśna 4",
       "a little timber house in a garden of golden flowers: the front boarded upright in dark red with a wide strip of honey-coloured "
       "boards, white windows of small panes between dark green posts, a door of orange wood, two tiny square windows at the ends; a roof of red pressed tiles that "
       "flattens over the front, with a white dormer in it and a brick chimney; the gable of tan boards and a long wing behind "
       "with a brown glazed porch at the side. Seen: the front and the northern side from Kwaśna, August 2024; the rest is a guess.",
       colors(tan, rt, WHITE, "#8a8478", chimney="#a8764a", gable=tan, trim=WHITE), walls="timber", eave_m=2.6, plinth_m=.2, anchors=dict(front=[22.9762728, 53.8475426]),
       roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.7, rect_m=[0, 8.4, 0, 6.9], color=rt, gable_windows=dict(count=1, width_m=.7, height_m=1.0, sill_m=3.5)),
                                        dict(kind="gable", ridge="perpendicular", ridge_m=5.5, rect_m=[2.3, 8.5, 5.0, 14.2], color=rt)],
                 dormers=[dict(t_m=3.85, width_m=1.95, height_m=1.2, kind="shed", color="#f1efe8")]),
       annexes=[dict(rect_m=[8.55, 10.0, 6.8, 9.2], height_m=2.4, color="#6a4a34")],
       facades=dict(right=dict(openings=[dict(at_m=4.6, width_m=.8, sill_m=1.0, height_m=1.2, frame=WHITE)])), blocks=b, **bare(chimneys=[dict(t_m=3.7, d_m=3.7, top_m=6.4, size_m=[.55, .5])]))

    pav, mans, post = "#cdc1b0", "#5c443a", "#3a2620"
    b = [dict(shape="loft", axis="d", rect_m=[-.35, 22.05, -.5, .55], from_m=2.8, to_m=4.5, ends_m=[[-.35, 22.05, 2.8, 2.95], [-.35, 22.05, 4.35, 4.5]], color=mans, top=mans)]
    b += [slab(0, 21.7, .5, 4.7, 2.9, 4.5, mans), slab(0, 21.7, -.04, 0, 0, .3, "#8a4438", pattern="brick")]
    for t in (8.4, 11.3, 16.2, 19.2):
        b += pane(t, 2.3, .65, 2.35, "#ebe7de", 2) + [slab(t - 1.15, t + 1.15, -.105, 0, 1.92, 1.98, "#ebe7de")]
    b += door(13.8, 1.3, 2.2, "#4a3a34") + [slab(t, t + .16, -1.5, -1.34, 0, 2.3, post) for t in (12.3, 15.05)] + [slab(t, t + .16, -1.5, 0, 2.2, 2.35, post) for t in (12.3, 15.05)]
    b += [slab(11.9, 15.7, -1.75, .1, 2.35, 3.4, "#6a4a3a", shape="gable", top=mans, pattern="timber")]
    q8("439609815", "Pawilon sklepowy z drewnianym daszkiem, ul. Kwaśna",
       "a long low shop pavilion set back behind the limes of Kwaśna: sandy render over a foot of red brick, wide windows in "
       "white frames, the entrance under a little pitched canopy on dark posts, and above it all a steep skirt of dark brown "
       "pressed tiles hiding the roof. Seen: the front from Kwaśna, August 2024, its left third behind a tree; the pictures "
       "pasted in the windows and the signs are left out; the sides and the back are guesses.",
       colors(pav, mans, "#ebe7de", "#8a4438"), eave_m=2.9, plinth_m=.3, anchors=dict(front=[22.9771344, 53.8479526]),
       roof=dict(overhang_m=0, parts=[flat([0, 21.7, 0, 4.7], mans, 2.95)], dormers=[]), facades=dict(back=dict(doors=[dict(t_m=5.0, width_m=1.0, height_m=2.0)])), blank=["left", "right"], blocks=b, **bare())

    lb, br = "#9a5230", "#4a2a20"
    b = shed(0, 10.4, 0, 4.3, 2.35, 2.45, 2.95, lb, "#6e4a40", pattern="timber")
    b += gate(1.5, .9, 2.0, br) + gate(4.4, 2.4, 2.1, br) + [slab(4.38, 4.42, -.1, 0, .02, 2.08, "#2a1812")] + gate(8.2, 2.0, 2.05, br)
    q8("439609873", "Czerwono-brązowa drewutnia w głębi podwórza, ul. Kwaśna",
       "a low shed across the end of the yard between Nowomiejska 33 and Kwaśna 1: horizontal boards stained red-brown like the "
       "house, dark brown boarded doors and a gate, a roof of brown sheet. Seen: its left half from Kwaśna through the iron "
       "gate, August 2024; the right half stands behind fruit trees and is guessed after the left.",
       colors(lb, "#6e4a40", br), walls="timber", eave_m=2.35, plinth_m=.1, anchors=dict(front=[22.9766699, 53.8475286]),
       roof=dict(overhang_m=0, parts=[flat([0, 10.4, 0, 4.3], "#6e4a40", 2.4)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    gy = "#a39c90"
    b = [dict(shape="loft", axis="d", rect_m=[-.2, 11.8, -.55, 1.0], from_m=3.75, to_m=4.35, ends_m=[[-.2, 11.8, 3.75, 3.87], [-.2, 11.8, 4.23, 4.35]], color="#8a5a4c", top="#8a5a4c")]
    b += [slab(0, 11.6, .9, 6.1, 3.9, 5.2, "#b4b2ac"), slab(-.1, 11.7, .8, 6.2, 5.2, 5.3, "#4a4644"), slab(6.1, 6.7, .95, 1.55, 4.3, 5.0, "#c9c4ba")]
    b += pane(5.6, 1.0, 2.3, 3.3, "#6a3428", 1) + pane(8.3, 1.2, 2.3, 3.3, "#6a3428", 1) + gate(6.7, .9, 1.9, "#6a3428") + gate(7.85, .9, 1.9, "#6a3428") + pane(4.4, 1.2, .8, 1.8, "#3f5a4a", 3)
    b += pane(2.2, 1.0, 2.3, 3.3, "#6a3428", 1)
    q8("439609951", "Szary budynek z brązowymi drzwiami w ogrodzie, ul. Kwaśna",
       "a yard building of two low storeys in grey render behind a fence of woven boards: two square brown windows above, two "
       "brown doors and a green-framed window below, a narrow skirt of faded red sheet and over it a set-back strip of pale wall "
       "under a flat dark edge. Seen: its right part from Kwaśna, August 2024; the left part is behind an apple tree and guessed, "
       "as are the back and the sides.",
       colors(gy, "#4a4644", "#6a3428"), eave_m=3.9, plinth_m=.2, anchors=dict(front=[22.9780240, 53.8486648]),
       roof=dict(overhang_m=0, parts=[flat([0, 11.6, 0, 6.1], "#4a4644", 3.95)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    pb = "#b7cbd0"
    b = [wedge(0, 10.5, 0, 4.8, 3.2, 3.38, 4.0, pb), sheet(0, 10.5, 0, 4.8, 3.4, 4.02, "#8f9596", over=.3), wedge(0, 10.5, 4.8, 9.7, 3.2 - .6, 3.98, 2.7, pb), sheet(0, 10.5, 5.05, 9.7, 3.94, 2.72, "#8f9596", over=.2)]
    b += gate(2.0, 2.5, 2.15, "#40302a", frame="#d8dcdc") + gate(5.9, 2.5, 2.85, "#74332a") + pane(8.85, .9, .95, 1.85, WHITE, 2) + [slab(3.35, 4.45, -.05, 0, 2.2, 3.0, "#dfe2e0"), slab(3.45, 4.3, -.08, 0, 1.2, 1.9, "#3f6a9a")]
    q9("439609908", "Bladoniebieski warsztat z dwiema bramami, ul. Kwaśna",
       "a workshop at the end of a drive between hedges: pale blue render, a low roller gate in a white frame, a taller gate of "
       "red-brown sheet, a small white window, a roof of corrugated sheet falling both ways. Seen: the front from Kwaśna, "
       "September 2024; the sides and the back are guesses.",
       colors(pb, "#8f9596"), eave_m=2.6, plinth_m=.02, anchors=dict(front=[22.9729577, 53.8444017]),
       roof=dict(overhang_m=0, parts=[flat([0, 10.5, 0, 9.7], "#8f9596", 2.65)], dormers=[]), blank=["left", "right", "back"],
       blocks=b + [slab(0, 10.5, 0, 4.8, 2.6, 3.2, pb)], **bare())

    pk, rsheet = "#c6a7a2", "#8a4a42"
    b = shed(0, 3.3, 0, 2.7, 2.0, 2.75, 2.9, "#a89a94", "#a8aeb0", over=.15) + shed(2.4, 9.7, 2.7, 9.6, 2.0, 3.7, 4.4, pk, rsheet)
    b += gate(1.4, 2.2, 2.1, "#6a3a30") + [slab(1.38, 1.42, -.1, 0, .02, 2.08, "#3a1e18")] + pane(3.0, .45, 1.0, 1.7, "#8a9490", 1)
    b += [slab(2.45, 9.7, 2.66, 2.7, .3 + .35 * k, .32 + .35 * k, "#a88a86") for k in range(9)]
    b += pane(6.0, 1.0, 2.5, 3.4, "#6a3a30", 2, d=2.66) + gate(4.8, 1.0, 2.1, "#7c8c92", d=2.66, pattern=None) + gate(7.4, 1.6, 2.05, "#a87a3a", d=2.66) + pane(7.4, 1.3, 1.55, 1.95, "#a87a3a", 4, d=2.6)
    q9("439610447", "Różowa oficyna z garażem w ogrodzie, ul. Kwaśna 30",
       "the outbuilding at the back of the garden of no. 30: a tall front faced in pink blocks under a thin red edge of roof, a "
       "brown shuttered hatch up under the eave, a grey-blue door and a gate of honey-coloured boards, and at its left corner a "
       "low garage with brown boarded doors under grey sheet; green iron gates before it. Seen: from Kwaśna, September 2024; the "
       "back is a guess.",
       colors(pk, rsheet), eave_m=2.0, plinth_m=.1, anchors=dict(front=[22.9717297, 53.8437833]),
       roof=dict(overhang_m=0, parts=[flat([0, 9.7, 0, 9.6], rsheet, 2.05)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    gw = "#b9babb"
    b = [wedge(0, 6.9, 0, 4.7, 1.9, 3.68, 2.88, gw, "t"), sheet(0, 6.9, 0, 6.8, 3.7, 2.9, rsheet, "t", over=.2), wedge(0, 6.9, 4.7, 7.0, 1.9, 3.68, 2.88, gw, "t"), slab(6.9, 9.2, 4.7, 7.0, 1.9, 2.5, gw), slab(6.75, 9.4, 4.6, 7.2, 2.5, 2.6, rsheet)]
    b += pane(1.6, 1.0, .95, 2.15, "#e2e0da", 2) + pane(4.8, 1.0, .95, 2.15, "#e2e0da", 2) + pane(1.35, .8, 2.5, 3.0, "#8a4a42", 1) + [slab(4.7, 5.4, 2.6, 3.2, 2.9, 4.1, "#a8a29a", pattern="brick")]
    q9("250098920", "Niski szary domek przy oficynie, ul. Kwaśna 30",
       "a low old house built on to the pink outbuilding in the garden of no. 30: smooth grey render, two white windows, a little "
       "brown hatch under the eave where the thin red roof is highest, the roof falling to the right, a square chimney of grey "
       "blocks. Seen: the front from Kwaśna, September 2024, over the green gates; the back is a guess.",
       colors(gw, rsheet), eave_m=1.9, plinth_m=.2, anchors=dict(front=[22.9717897, 53.8438638]),
       roof=dict(overhang_m=0, parts=[flat([0, 9.2, 0, 7.0], rsheet, 1.95)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())
    mint, bb = "#b7cc9e", "#5a3a30"
    b = [slab(0, 11.1, -.03, 0, 0, 1.0, bb)]
    for t in (1.95, 6.55):
        for y in (4.7, 2.0):
            b += [slab(t - .85, t + .85, -.04, 0, y - .2, y + 1.5, "#dfe4c8")] + pane(t, 1.2, y, y + 1.3, WHITE, 2, d=-.03) + [slab(t + .66, t + .82, -.065, 0, y, y + 1.3, "#6a4038")]
        b += pane(t, 1.0, .35, .75, "#6a4038", 2, d=-.03)
    b += [slab(8.4, 10.9, -1.3, 0, 4.0, 4.18, "#8a8478")] + rail(8.45, 10.85, -1.26, 4.18, .95, "#6a3a30", .14, ends=1.2) + [slab(8.2, 11.1, -1.5, .1, 6.5, 6.62, "#6a5a50"), slab(8.45, 8.55, -1.3, -1.2, 4.18, 6.5, "#6a3a30"), slab(10.75, 10.85, -1.3, -1.2, 4.18, 6.5, "#6a3a30")]
    b += pane(9.6, .95, 4.2, 6.2, WHITE, 1) + door(9.6, 1.0, 2.1, bb, y=1.0) + stairs(9.0, 10.2, 1.0, 5, "#a8a096", d=-.1)
    q9("439610129", "Bladozielony dom na brązowej piwnicy, ul. Kwaśna 30",
       "a cube of two storeys in pale green render over a basement painted brown, the window reveals brown and their surrounds "
       "cream, the northern side white, under a nearly flat roof; at the right end a loggia with a brown rail under its own "
       "canopy. Seen: the front and the southern side from Kwaśna, September 2024; the ground floor of the right end is behind "
       "the hedge and guessed, as is the back.",
       colors(mint, "#5a4c46", WHITE, bb, bb, chimney="#8a8078"), eave_m=6.95, plinth_m=1.0, anchors=dict(front=[22.9719103, 53.8439632]),
       roof=dict(overhang_m=.3, parts=[dict(kind="hip", ridge="parallel", ridge_m=7.5, rect_m=[0, 11.1, 0, 6.1], color="#5a4c46")], dormers=[]),
       facades=dict(left=dict(color="#ecebe6", openings=[dict(at_m=3.0, width_m=1.0, sill_m=4.7, height_m=1.3, frame=WHITE)]), back=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for a in (2.0, 5.5, 9.0) for y in (2.0, 4.7)])),
       blank=["right"], blocks=b, **bare(chimneys=[dict(t_m=4.6, d_m=3.2, top_m=8.3)]))

    # --- Śródmieście, Kasztanowa, Garncarska, Orzeszkowej, Szpitalna.
    sr = street("osiedle Śródmieście", "2024-09")
    b = shed(0, 11.5, 0, 7.0, 2.6, 2.75, 3.8, "#a49c92", "#97a3a9") + door(4.7, .95, 2.05, "#5a2c24") + gate(6.8, 2.0, 2.2, "#4c2a24") + gate(9.5, 2.0, 2.2, "#4c2a24") + pane(3.0, .8, 1.3, 2.05, "#5a2c24", 1) + pane(1.3, .8, 1.3, 2.05, "#5a2c24", 1)
    sr("237779589", "Szare garaże pod blaszanym dachem, os. Śródmieście",
       "a row of garages behind a brown picket gate: rough grey render, two gates and a door in dark brown, a small window, a wide "
       "roof of zinc sheet rising away from the drive. Seen: the front from Śródmieście, September 2024, its left end behind "
       "tall thujas and guessed; the back is a guess.",
       colors("#a49c92", "#97a3a9"), eave_m=2.6, plinth_m=.02, anchors=dict(front=[22.9847661, 53.8384019]),
       roof=dict(overhang_m=0, parts=[flat([0, 11.5, 0, 7.0], "#97a3a9", 2.65)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    ka = street("ulica Kasztanowa", "2024-09")
    sal, rr, pv = "#e4c6a4", "#b4483a", "#20262e"
    b = [slab(0, 5.4, -.12, 2.4, 3.0, 3.2, "#c9a88a")] + pane(2.7, 3.2, 1.0, 2.6, "#4a3028", 4) + rail(.1, 5.3, .05, 3.2, 1.0, "#6a4a3a", .3)
    b += foliage([[-.05, 5.45, 3.0, 4.35], [5.2, 6.0, .3, 3.0]], d=-.05, size=.5) + foliage([[4.9, 5.5, .3, 3.0]], d=-.02, size=.5)
    b += pane(6.6, 1.1, 1.2, 2.55, WHITE, 2, d=2.4) + [dict(rect_m=[6.0, 7.2, 2.0, 2.35], from_m=1.0, to_m=1.35, shape="bush", color="#a83a34", top="#d05a48")]
    b += [slab(0, 5.3, 2.4, 6.6, 3.2, 6.1, sal)] + pane(1.8, 1.0, 4.2, 5.6, "#7a4a34", 2, d=2.4) + pane(3.8, 1.0, 3.3, 5.5, "#7a4a34", 1, d=2.4) + [sheet(-.0, 5.35, 2.2, 6.4, 6.15, 7.85, rr, over=.2, thick=.14)]
    s = (8.0 - 3.4) / 4.5
    b += [sheet(5.9, 7.7, d0, d0 + .95, 3.4 + s * (d0 - 2.4) + .06, 3.4 + s * (d0 + .95 - 2.4) + .06, pv, thick=.06, over=0) for d0 in (4.1, 5.1)]
    b += [sheet(7.0, 7.7, 3.1, 4.05, 3.4 + s * .7 + .06, 3.4 + s * 1.65 + .06, pv, thick=.06, over=0)]
    ka("439595245", "Łososiowa połowa bliźniaka w pnączach, ul. Kasztanowa",
       "the southern half of a pair in salmon render under a steep roof of red pressed tiles: a flat porch with a wide dark "
       "window before the left part, its terrace hung all along with a thick creeper, a wall dormer over it under the raised "
       "roof, a white window with a box of red flowers at the right, solar panels on the roof, creeper up the southern gable, a "
       "row of thujas before it. Seen: the front and the southern end from Kasztanowa, September 2024; the back is a guess.",
       colors(sal, rr, WHITE, "#a89a8a", chimney="#8a5a4a"), eave_m=3.2, plinth_m=.3, anchors=dict(front=[22.9890131, 53.8474044]),
       roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.0, eave_m=3.4, rect_m=[0, 8.2, 2.4, 11.4], color=rr, verge_m=[0, .25])], dormers=[]),
       blank=["left"], facades=dict(right=dict(openings=[dict(at_m=5.0, width_m=1.0, sill_m=1.2, height_m=1.3, frame=WHITE), dict(at_m=4.5, width_m=1.0, sill_m=4.6, height_m=1.2, frame=WHITE)])),
       blocks=b, **bare(chimneys=[dict(t_m=5.4, d_m=7.4, top_m=8.6), dict(t_m=1.8, d_m=7.4, top_m=8.5)]))

    ga = street("ulica Garncarska", "2024-08")
    cr, clk, glaze, oak = "#efe4cc", "#4c3834", "#8a3630", "#7c4426"
    b = [slab(0, 9.2, -.05, 0, 0, .75, clk, pattern="brick"), slab(3.4, 4.0, -.6, 0, .75, 3.3, clk, pattern="brick"), slab(5.3, 6.0, -.6, 0, .75, 3.3, clk, pattern="brick"), slab(3.35, 6.05, -.65, 0, 3.3, 3.45, clk)]
    b += [slab(4.0, 5.3, -.04, 0, .75, 3.3, "#6a5048", pattern="brick")] + [slab(4.15, 5.15, -.09, 0, .8, 3.0, oak), slab(4.85, 4.95, -.11, 0, .9, 2.9, "#23201e")] + stairs(3.3, 6.1, .75, 4, "#6a6662", d=-.05, pad=.6)
    b += pane(1.9, 1.6, 1.8, 3.15, oak, 2) + pane(7.2, 1.4, 1.8, 3.15, oak, 2) + [slab(t - .95, t + .95, -.12, 0, 1.6, 1.72, clk) for t in (1.9, 7.2)]
    b += [slab(3.1, 6.9, 0, 4.4, 4.2, 6.1, cr), slab(4.62, 5.18, -.07, 0, 3.9, 6.2, clk, pattern="brick"), slab(3.3, 6.5, -.12, 0, 3.72, 3.86, clk)]
    b += pane(4.1, .9, 3.95, 5.95, oak, 1) + pane(5.7, .9, 3.95, 5.95, oak, 1) + pane(1.6, 1.0, .25, .55, "#3a3634", 2, d=-.05) + pane(7.4, 1.0, .25, .55, "#3a3634", 2, d=-.05)
    b += [sheet(1.3, 1.95, 1.6, 2.5, 5.78, 6.58, "#5d7484", thick=.12, over=0)] + [dict(rect_m=[t, t + .2, 2.9, 3.1], from_m=6.3, to_m=7.6, shape="column", color="#6a2c2a", top="#6a2c2a") for t in (.9, 1.35, 1.8)]
    ga("1126997496", "Kremowy dom z klinkierowym gankiem, ul. Garncarska 7",
       "a new house of one storey and an attic in cream render under glazed red-brown tiles: in the middle a steep gable on a wide "
       "boarded eave with two tall windows either side of a pier of dark clinker, below it the oak door between two clinker piers "
       "up grey steps, a brown window on each side over clinker sills, a basement of the same dark clinker; a brown iron fence. "
       "Seen: the front from Garncarska, August 2024; the sides and the back are guesses.",
       colors(cr, glaze, oak, clk, oak, chimney=clk), eave_m=4.3, plinth_m=.75, anchors=dict(front=[22.9740148, 53.8494940]),
       roof=dict(overhang_m=.55, parts=[dict(kind="gable", ridge="parallel", ridge_m=8.4, rect_m=[0, 9.2, 0, 8.9], color=glaze, gable_windows=dict(count=1, width_m=1.2, height_m=1.3, sill_m=4.6)),
                                        dict(kind="gable", ridge="perpendicular", ridge_m=8.1, eave_m=6.1, rect_m=[3.1, 6.9, 0, 4.4], color=glaze, gable=cr, verge_m=[.9, 0], overhang_m=.75)], dormers=[]),
       facades=dict(left=side_windows(2.5, 6.0, frame=oak, sill=1.8), right=side_windows(2.5, 6.0, frame=oak, sill=1.8)), blocks=b, **bare())

    oz = street("ulica Elizy Orzeszkowej", "2012-07")
    db, rust = "#54483e", "#6e4a3c"
    k = (7.3 - 3.7) / 4.05
    patch = lambda t, w, d, l, c: sheet(t, t + w, d, d + l, 3.7 + k * d + .05, 3.7 + k * (d + l) + .05, c, thick=.03, over=0)  # noqa: E731
    b = [patch(9.0, .9, .6, 1.5, "#b9b4aa"), patch(13.9, 1.6, .1, 3.7, "#a8a49c"), patch(2.0, 1.1, 1.5, 2.2, "#6e4234"), patch(6.1, 1.0, .1, 1.8, "#96604a")]
    b += gate(10.4, 3.2, 3.0, "#40362e") + [slab(10.38, 10.42, -.1, 0, .02, 2.98, "#1e1814")]
    oz("440236572", "Stara stodoła pod rdzawą blachą, ul. Orzeszkowej",
       "an old barn at the end of the lane beyond no. 21: walls of dark upright boards gone grey, a big gate, a high roof of "
       "rusty corrugated sheet patched with newer pale sheets, hops climbing up its corner. Seen: the long side from "
       "Orzeszkowej, July 2012, the only photograph there is; the GUGiK survey of 2025 still reads its roof. The gate, the ends "
       "and the back are guesses.",
       colors(db, rust, plinth="#6a645c"), walls="timber_upright", eave_m=3.7, plinth_m=.15, anchors=dict(front=[22.9752478, 53.8503006]),
       roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.3, rect_m=[0, 16.2, 0, 8.1], color=rust)], dormers=[]),
       blank=["left", "right", "back"], blocks=b + foliage([[15.4, 16.6, .2, 3.4]], d=-.02, size=.6), **bare())

    sz = street("ulica Szpitalna", "2024-08")
    raw, felt = "#8d8475", "#4c4844"
    b = [slab(-.2, 13.4, -.3, 4.7, 2.25, 2.42, felt)] + [wedge(0, 8.15, 4.7, 9.3, 2.2, 4.55, 3.55, raw), sheet(0, 8.15, 4.7, 9.3, 4.57, 3.57, felt), wedge(9.2, 16.35, 4.7, 9.2, 2.2, 4.75, 3.75, raw), sheet(9.2, 16.35, 4.7, 9.2, 4.77, 3.77, felt)]
    b += [slab(8.15, 9.2, 4.72, 9.2, 2.2, 3.4, raw)] + [slab(2.0, 11.0, -.05, 0, 1.0, 1.95, "#2e2c2a")] + [slab(t, t + .08, -.08, 0, 1.02, 1.93, "#5a5248") for t in (3.8, 5.6, 7.4, 9.2)]
    b += [slab(0, 13.2, -.03, 0, 0, .8, "#b0a284"), slab(16.34, 16.39, 5.6, 6.7, 1.1, 2.2, "#c9c4b4"), slab(16.33, 16.42, 5.68, 6.62, 1.2, 2.1, "#3a4044"), slab(16.34, 16.39, 5.6, 6.7, 2.9, 3.7, "#c9c4b4"), slab(16.35, 16.42, 5.7, 6.6, 3.0, 3.6, "#3a4044")]
    b += [slab(16.37, 16.46, 5.7 + .15 * j, 5.73 + .15 * j, 1.15, 2.15, "#5a4a3c") for j in range(7)] + [slab(10.6, 11.2, 4.9, 5.4, 4.5, 5.3, "#5a524c")]
    sz("439609580", "Szary nieotynkowany dom z niską przybudówką, ul. Szpitalna",
       "a house left in raw grey render: along the hedge a low flat part with a long band of dark glass, behind it two boxes of "
       "different heights under roofs falling away from the street, their northern walls blank, and in the western end two "
       "windows, the lower one barred. Seen: the northern and western sides from Szpitalna, August 2024; the rest is a guess.",
       colors(raw, felt, "#c9c4b4"), eave_m=2.2, plinth_m=.15, anchors=dict(front=[22.9914844, 53.8495585]),
       roof=dict(overhang_m=0, parts=[flat([0, 16.4, 0, 9.3], felt, 2.25)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    # --- Jarzębinowa 22, October 2023.
    ja = street("ulica Jarzębinowa", "2023-10")
    bw, tc, par, col = "#ecebe4", "#b4603a", "#c8b27e", "#ece2cc"
    b = [slab(0, 40.7, -.05, 0, 0, 1.1, "#9a4c3c", pattern="brick"), slab(-.5, 41.2, -.6, 12.8, 13.3, 13.6, tc), slab(-.3, 41.0, -.35, 12.6, 13.6, 13.85, "#8a8682")]
    floors = [1.5, 4.25, 7.0, 9.75]
    for t0, t1, posts in ((3.6, 11.0, 3), (13.6, 17.2, 2), (21.2, 27.8, 3), (30.6, 37.4, 3)):
        b += [slab(t0 - .3, t1 + .3, -1.9, 0, 12.55, 12.85, tc), slab(t0 - .1, t1 + .1, -1.7, 0, 12.35, 12.55, col)]
        for y in floors:
            b += [slab(t0, t1, -1.6, 0, y - .2, y, col), slab(t0 - .08, t1 + .08, -1.68, -1.52, y - .24, y - .06, tc), slab(t0 + .1, t1 - .1, -1.58, -1.5, y + .12, y + .95, par, pattern="timber_upright"), slab(t0 + .05, t1 - .05, -1.62, -1.46, y + .97, y + 1.05, col)]
            b += [slab(t0 + .02, t0 + .1, -1.5, 0, y + .12, y + .95, par), slab(t1 - .1, t1 - .02, -1.5, 0, y + .12, y + .95, par)]
            n = 1 if posts == 2 else 2
            for k in range(n):
                c = t0 + (t1 - t0) * (k + .5) / n
                b += pane(c, 2.3 if n == 2 else 2.5, y + .05, y + 2.2, WHITE, 3)
        b += [slab(t - .16, t + .16, -1.56, -1.24, 0, 12.35, col) for t in [t0 + .2 + (t1 - t0 - .4) * k / (posts - 1) for k in range(posts)]]
        b += [slab(t - .24, t + .24, -1.64, -1.16, y - .55, y - .26, tc) for t in [t0 + .2 + (t1 - t0 - .4) * k / (posts - 1) for k in range(posts)] for y in floors[1:]]
    for t in (1.7, 12.3, 18.3, 20.2, 29.2, 39.2):
        b += [p for y in floors for p in pane(t, .95, y + .85, y + 2.15, WHITE, 1)]
    back = [dict(at_m=a, width_m=1.4, sill_m=y + .85, height_m=1.35, frame=WHITE) for a in (2.3, 10.4, 12.6, 16.6, 24.0, 26.8, 30.0, 38.6) for y in floors]
    ja("217424454", "Blok z balkonami na słupach, ul. Jarzębinowa 22",
       "a block of flats of four storeys over a high red plinth: white walls and four stacks of deep balconies carried on square "
       "cream posts, each floor edged in terracotta, with parapets of sand-coloured panels, under a wide terracotta eave; single "
       "windows between the stacks. Seen: the front from Jarzębinowa, October 2023; the ends and the back with its three stair "
       "bays are guesses.",
       colors(bw, "#8a8682", WHITE, "#9a4c3c"), eave_m=13.3, plinth_m=1.1, anchors=dict(front=[22.9834066, 53.8371585]),
       roof=dict(overhang_m=.2, parts=[flat([0, 40.7, 0, 12.5], "#8a8682", 13.5)], dormers=[]),
       facades=dict(back=dict(openings=back), left=dict(openings=[dict(at_m=6.2, width_m=1.0, sill_m=y + .85, height_m=1.3, frame=WHITE) for y in floors]),
                    right=dict(openings=[dict(at_m=6.2, width_m=1.0, sill_m=y + .85, height_m=1.3, frame=WHITE) for y in floors])), blocks=b, **bare())

    # --- Mickiewicza, September 2024.
    mi = street("ulica Adama Mickiewicza", "2024-09")
    sage, silver, blk = "#a7a999", "#b3bbc1", "#2b2a29"
    b = door(.95, .8, 2.05, blk, y=.1) + pane(2.6, 1.8, .7, 2.0, blk, 3) + [slab(.4, 5.0, -.03, 0, 0, .1, "#8f8c88")] + [slab(.3, 4.2, -1.3, -.03, -.2, .1, "#c0bfba")]
    b += [slab(-.15, 5.6, -.5, 1.8, 2.42, 4.0, sage, shape="gable", top=silver, pattern="timber"), slab(-.05, 5.5, -.42, 0, 2.3, 2.42, "#d0d2cc")]
    mi("245796325", "Mały domek z szałwiowych desek ze szczytem, ul. Mickiewicza 2c",
       "a tiny house on a triangle of lawn before the block at Wojska Polskiego 41: horizontal boards painted sage grey, a black "
       "glazed door with the number 2c and a black window of three lights under a wide shallow gable of the same boards, a roof of "
       "pale ribbed sheet, a silver picket fence. Seen: the front from Mickiewicza, September 2024; the sign is left out; the "
       "sides and the back are guesses.",
       colors(sage, silver, blk, "#8f8c88", blk), walls="timber", eave_m=2.4, plinth_m=.1, anchors=dict(front=[22.9769386, 53.8401574]),
       roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="parallel", ridge_m=4.6, rect_m=[0, 6.7, 0, 6.4], color=silver)], dormers=[]),
       facades=dict(right=side_windows(3.2, frame=blk), left=dict(plain=True)), blocks=b, **bare())
    b = pane(1.2, 1.1, 1.0, 2.2, WHITE, 2) + door(2.9, .9, 2.1, "#8a8f92") + pane(5.6, 1.1, .9, 2.3, WHITE, 2)
    mi("245272601", "Mały biały biurowiec między blokami, ul. Mickiewicza",
       "a little white office of one storey beside the car park between the blocks: smooth white render, white windows, a glazed "
       "door and a low roof of dark brown pressed tiles. Seen: the front from Mickiewicza, September 2024, partly behind spruces "
       "and parked cars; the sides and the back are guesses.",
       colors("#e9e7e0", "#4c3a34", WHITE), eave_m=2.8, plinth_m=.02, anchors=dict(front=[22.9795085, 53.8391148]),
       roof=dict(overhang_m=.4, parts=[dict(kind="hip", ridge="parallel", ridge_m=3.7, rect_m=[0, 7.4, 0, 7.6], color="#4c3a34")], dormers=[]),
       facades=dict(left=side_windows(2.5, 5.2), right=side_windows(2.5, 5.2)), blocks=b, **bare())

    # --- Nadrzeczna 68 and its neighbour at the bend of Nadbrzeżna, August 2024.
    nb = street("ulica Nadbrzeżna", "2024-08")
    sid, rs, worn = "#dedcd3", "#7c4038", "#6a4a3c"
    b = pane(1.55, 1.25, .9, 2.45, WHITE, 2) + pane(5.95, 1.15, .9, 2.45, WHITE, 2) + [slab(t - .75, t + .75, -.13, 0, .76, .84, worn) for t in (1.55, 5.95)] + door(7.65, .7, 2.0, "#5a3428", y=.2)
    b += [slab(8.3, 11.3, -1.3, 0, 0, 2.55, sid, pattern="timber"), sheet(8.0, 11.5, -1.35, 0, 2.6, 3.1, rs, over=.2)] + pane(9.75, 2.2, .9, 2.3, "#b9b0a2", 3, d=-1.3) + [slab(8.6, 10.95, -1.43, -1.3, .74, .82, worn)]
    b += foliage([[11.6, 17.4, 0, 3.7], [-.4, .75, 0, 3.7]], d=-.02, size=.75) + foliage([[8.05, 8.5, .8, 2.9], [11.0, 11.5, .4, 2.6]], d=-1.32, size=.5)
    b += [dict(rect_m=[t, t + 1.5, -2.6, -1.5], from_m=0, to_m=y, shape="bush", color="#5d7040", top="#8a9a50") for t, y in ((.5, .9), (2.2, .8), (4.0, .9), (5.8, 1.0), (12.0, 1.1), (13.8, 1.2), (15.6, 1.1))]
    nb("246792064", "Opuszczony biały dom w dzikim winie, ul. Nadrzeczna 68",
       "a long low house on the bend of the street, deserted: boarded in white horizontal siding, white windows, a glazed veranda "
       "with old curtains pushed out under its own little roof, three brick chimneys in a row on a low roof of rusty red sheet, "
       "and over its whole eastern half and the left corner a thick coat of wild vine; nettles and tall grass up to the sills. "
       "Seen: the front from Nadbrzeżna, August 2024; the wall under the vine, the back and the western end are guesses.",
       colors(sid, rs, WHITE, "#8a8478", chimney="#7a5044"), walls="timber", eave_m=3.4, plinth_m=.2, anchors=dict(front=[22.9760311, 53.8511986]),
       annexes=[dict(rect_m=[17.6, 21.2, -.4, 6.0], height_m=.25, color="#8a8478", top="#7f8a62")],
       roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=4.9, rect_m=[0, 17.6, 0, 5.6], color=rs)], dormers=[]),
       facades=dict(left=side_windows(2.8), back=side_windows(4.0, 9.0, 14.0)), blocks=b,
       **bare(chimneys=[dict(t_m=3.3, d_m=3.0, top_m=5.8, size_m=[.55, .5]), dict(t_m=5.6, d_m=3.0, top_m=5.4, size_m=[.6, .5]), dict(t_m=7.3, d_m=3.0, top_m=5.6, size_m=[.6, .5])]))
    oc, dkr, stain, pil = "#cba566", "#6c2c30", "#6c3a2c", "#b87c3c"
    b = [wedge(0, 5.2, 0, 7.2, 4.9, 5.75, 6.25, oc, "t"), sheet(0, 5.2, 0, 7.2, 5.77, 6.27, dkr, "t", thick=.3), wedge(5.2, 12.45, .75, 7.2, 4.9, 7.25, 5.4, stain, "t", pattern="timber_upright"), sheet(5.2, 12.45, .75, 7.2, 7.27, 5.42, dkr, "t", thick=.3, over=.4)]
    b += [slab(5.2, 12.45, .71, .75, 4.35, 4.9, stain, pattern="timber_upright"), slab(4.35, 5.1, -.15, .6, 0, 8.0, pil), slab(4.25, 5.2, -.25, .7, 8.0, 8.2, "#8a5a30"), slab(4.6, 4.85, .1, .35, 8.2, 9.0, "#9aa0a2")]
    b += pane(6.2, .95, 3.0, 4.0, "#5a3a2c", 1, d=.75) + pane(10.0, 1.7, 3.1, 4.0, "#5a3a2c", 2, d=.75) + door(6.7, 1.0, 2.0, "#5a3428", d=.75, y=.1) + pane(8.6, .9, .9, 1.9, "#5a3a2c", 2, d=.75)
    b += [sheet(5.25, 9.6, -.85, .74, 2.05, 2.75, "#7c4436", thick=.1, over=.1)] + [slab(t, t + .14, -.8, -.66, 0, 2.05, "#3a2a24") for t in (5.35, 7.4, 9.4)] + [slab(5.3, 9.55, -.8, -.68, 1.9, 2.05, "#3a2a24")]
    nb("1126997547", "Ochrowy dom z dwóch brył pod ukośnymi dachami, ul. Nadbrzeżna",
       "a house of two volumes with roofs of one slope tilted towards each other and a tall ochre chimney between them: warm "
       "ochre render, the upper wall of the right volume boarded in dark stained boards under a deep dark red eave, small brown "
       "windows, a timber porch with braces under brown tiles. Seen: the northern side from Nadbrzeżna, August 2024, the left "
       "volume mostly behind a tree; the other sides are guesses.",
       colors(oc, dkr, "#5a3a2c", "#9a8260", chimney=pil), eave_m=4.9, plinth_m=.2, anchors=dict(front=[22.9762099, 53.8510520]),
       roof=dict(overhang_m=0, parts=[flat([0, 12.5, 0, 7.2], dkr, 4.95)], dormers=[]),
       facades=dict(back=dict(openings=[dict(at_m=a, width_m=1.5, sill_m=y, height_m=1.3, frame="#5a3a2c") for a in (3.0, 9.0) for y in (.9, 3.4)]), right=side_windows(3.2, frame="#5a3a2c")), blank=["left"], blocks=b, **bare())

    # --- Partyzantów 9A, August 2024.
    pa = street("ulica Partyzantów", "2024-08")
    stone, blind = "#544c47", "#3a4046"
    L, R = 2.6, 12.4
    b = [slab(L, R, -.06, 0, 0, 3.0, stone), slab(L - .02, R + .02, -.1, 0, 0, .25, "#c9c2b4"), slab(L - .02, R, -.04, 0, 3.0, 3.12, ANTH), slab(5.6, 10.0, -.7, 0, 5.98, 6.2, "#4a4236")]
    for t, w in ((5.6, 2.1), (7.75, 1.4), (9.9, 2.1)):
        b += [slab(t - w / 2 - .05, t + w / 2 + .05, -.04, 0, 4.25, 5.8, ANTH), slab(t - w / 2, t + w / 2, -.07, 0, 4.3, 5.75, blind)] + [slab(t - w / 2, t + w / 2, -.085, 0, 4.3 + .24 * j, 4.32 + .24 * j, "#2a2f34") for j in range(1, 6)]
    b += pane(7.75, 3.4, .1, 2.5, ANTH, 4, d=-.06) + pane(4.6, 1.5, .5, 2.4, ANTH, 1, d=-.06) + pane(11.0, 1.3, .5, 2.4, ANTH, 1, d=-.06)
    b += [wedge(3.6, 11.9, 0, 5.2, 6.3, 9.3, 10.6, ANTH, pattern="timber_upright"), sheet(3.6, 11.9, 0, 5.2, 9.32, 10.62, "#2c3237", over=.35)]
    b += [wedge(L, 3.6, 0, 4.65, 6.25, 6.3, 7.1, "#eeeeec", "t"), wedge(11.9, R, 0, 4.65, 6.25, 6.75, 6.3, "#eeeeec", "t"), sheet(L, 3.6, .1, 4.6, 6.32, 7.12, "#363c42", "t", over=.3), sheet(11.9, R, .1, 4.6, 6.77, 6.32, "#363c42", "t", over=.3)]
    for t in (5.5, 7.75, 10.0):
        b += [slab(t - .75, t + .75, -.04, 0, 6.5, 8.75, "#20252a"), slab(t - .65, t + .65, -.07, 0, 6.55, 8.65, blind)] + [slab(t - .85, t + .85, -.14, -.09, 6.6 + .22 * j, 6.7 + .22 * j, "#15191c") for j in range(4)]
    b += [dict(rect_m=[t - .22, t + .22, -1.3, -.86], from_m=0, to_m=.55, shape="column", color="#4a4e52", top="#4a4e52") for t in (4.0, 6.1, 9.4, 11.8)]
    b += [dict(rect_m=[t - .35, t + .35, -1.43, -.73], from_m=.5, to_m=y, shape="cone", color="#4d6a3c", top="#5f7d48") for t, y in ((4.0, 1.6), (6.1, 2.2), (9.4, 2.2), (11.8, 1.6))]
    pa("1106006087", "Biały dom z antracytowym piętrem nad sklepem, ul. Partyzantów 9A",
       "a new house of three storeys on a deep plot behind a wide paved forecourt: the shop floor clad in dark brown stone with a "
       "glazed door between potted trees, a white floor with three windows behind closed dark blinds, and a top storey clad "
       "with its steep roof in anthracite standing-seam sheet, three tall windows with level rails in it. Seen: the front from "
       "Partyzantów, August 2024; the shop sign is left out; the sides and the back are guesses.",
       colors("#eeeeec", "#363c42", ANTH, stone, ANTH, chimney="#4a4e52"), eave_m=6.3, plinth_m=.02, anchors=dict(front=[22.9909928, 53.8477020]),
       annexes=[dict(rect_m=[-.4, L, -.4, 25.2], height_m=.06, color="#b9b4aa", top="#b0aca4")],
       roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.8, rect_m=[L, R, 4.6, 24.9], color="#363c42", gable=ANTH)], dormers=[]),
       facades=dict(right=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame=ANTH) for a in (5.0, 10.0, 15.0, 20.0) for y in (1.0, 4.2)]),
                    back=dict(openings=[dict(at_m=a, width_m=1.3, sill_m=y, height_m=1.4, frame=ANTH) for a in (2.5, 7.0) for y in (1.0, 4.2)])),
       blocks=b + [p for d in (5.0, 10.0, 15.0, 20.0) for y in (1.0, 4.2) for p in (slab(L - .07, L - .03, d - .7, d + .7, y - .05, y + 1.45, ANTH), slab(L - .09, L - .03, d - .63, d + .63, y, y + 1.4, GLASS))], **bare())

    # --- The larger shops: plain buildings, their signs and house colours left out.
    ch19 = street("ulice Storczykowa i Norwida", "2019-06 and 2024-09")
    pan, jt, lou = "#a9a69f", "#6f6d69", "#3a3b3c"
    A, B = (0.0, 0.0), (53.8, 21.2)
    front = (B[0] ** 2 + B[1] ** 2) ** .5
    F = (A, B)
    b = [on(F, 0, front, 4.95, 5.2, "#8a8883", out=.08)] + [on(F, s - .02, s + .02, .1, 4.95, jt, out=.045) for s in [6.0 * k for k in range(1, 7)]]
    b += [on(F, 10.0, 24.0, .1, 2.7, lou, out=.3)] + [on(F, 10.0, 24.0, .4 + .3 * k, .48 + .3 * k, "#1f2021", out=.33, near=.28) for k in range(7)]
    b += [on(F, 30.5, 33.0, .1, 2.6, "#2c2d2e", out=.04), on(F, 37.0, 38.0, .05, 2.1, "#6a7076", out=.05), on(F, 38.4, 39.4, .05, 2.1, "#6a7076", out=.05), on(F, 41.2, 42.2, .05, 2.1, "#6a7076", out=.05)]
    b += [on(F, 47.0, 57.6, 2.9, 3.2, "#dcdcd8", out=1.6)] + window_on(F, 50.3, 3.8, .3, 2.6, "#4a4e52", out=.06, across=3) + window_on(F, 55.2, 3.6, .1, 2.6, "#4a4e52", out=.06, across=3)
    b += [on(F, s, s + .12, 0, 2.9, "#b9b9b5", out=1.5, near=1.38) for s in (47.2, 57.3)]
    N = ((53.9, 31.8), (0.0, 31.8))
    b += [on(N, s - .02, s + .02, .1, 4.95, jt, out=.045) for s in (6.9, 13.7, 22.6, 27.0, 34.2, 41.1, 47.9)] + [on(N, .1, 53.7, 3.35, 3.39, jt, out=.06)]
    ch19("217424479", "Duży płaski sklep z szarych płyt, ul. Chreptowicza 15",
         "a large flat shop of grey rendered panels with dark joints: along Norwida one long blank wall, along Storczykowa a "
         "louvred bay for the machinery, a goods door, three grey steel doors and at the eastern end the glazed entrance under a "
         "thin white canopy. Seen: the southern front from Storczykowa, June 2019, and the northern wall from Norwida, September "
         "2024; the signs and the house colours are left out; the ends are guesses.",
         colors(pan, "#7d7b77", "#4a4e52", "#8a8883"), eave_m=5.0, plinth_m=.1, anchors=dict(front=[22.9773623, 53.8366879]),
         roof=dict(overhang_m=0, parts=[flat([0, 53.9, 0, 31.8], "#7d7b77", 5.1)], dormers=[]), blank=["left", "right", "back"], blocks=b, **bare())

    la13 = street("ulica Łanowa", "2013-05")
    lw, lt, lg = "#e6e5e0", "#9c4a3c", "#a3a8ab"
    b = [slab(19.4, 32.4, -.03, 0, 0, .5, "#8a8c8e")] + pane(12.0, 6.0, .3, 3.0, "#8a9094", 5) + [slab(8.6, 15.4, -1.8, 0, 3.15, 3.35, "#c9cccd")] + [slab(t, t + .14, -1.7, -1.56, 0, 3.15, "#8a9094") for t in (8.8, 15.0)]
    b += pane(3.5, 4.5, 1.2, 2.8, "#8a9094", 4) + gate(27.5, 2.4, 2.6, "#8a8c8e", pattern=None) + [slab(t, t + 1.0, 52.2, 52.26, .05, 2.1, "#7a8084") for t in (28.6, 30.4)]
    la13("245171293", "Duży sklep pod czerwoną dachówką, ul. Wojska Polskiego 28",
         "a large shop of one storey under a long pitched roof of red tiles, a lower cross gable at its north-eastern corner: "
         "white walls, the gable ends clad in grey sheet, a glazed entrance under a thin canopy towards the car park. Seen: the "
         "south-western and north-western walls from Łanowa, May 2013, and the roof over the gate from Wojska Polskiego, "
         "September 2017; the front to the car park could not be seen from any street and is a guess; signs and house colours "
         "are left out.",
         colors(lw, lt, "#8a9094", "#8a8c8e", gable=lg), eave_m=3.9, plinth_m=.3, anchors=dict(front=[22.9758004, 53.8414659]),
         roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=8.3, rect_m=[4.7, 32.4, 0, 48.2], color=lt, gable=lg),
                                         dict(kind="gable", ridge="parallel", ridge_m=6.9, rect_m=[0, 16.0, 0, 19.5], color=lt, gable=lg, verge_m=[.25, 0])], dormers=[]),
         facades=dict(right=dict(openings=[dict(at_m=a, width_m=2.4, sill_m=1.9, height_m=.9, frame="#8a9094") for a in (8.0, 16.0, 24.0, 32.0, 40.0)])), blank=["left", "back"], blocks=b, **bare())

    wp19 = street("ulica Wojska Polskiego", "2019-06")
    b = []
    E1 = ((0.0, 8.7), (19.7, 0.0))
    b += [on(E1, 1.0, 20.5, 0, .35, "#a8a49c", out=.05)] + window_on(E1, 5.0, 4.2, .4, 2.7, "#6a6e72", out=.06, across=4) + window_on(E1, 10.8, 3.0, .1, 2.7, "#6a6e72", out=.06, across=3) + window_on(E1, 16.5, 4.2, .4, 2.7, "#6a6e72", out=.06, across=4)
    wp19("232511170", "Pawilon stacji paliw, ul. Wojska Polskiego 52",
         "the pavilion of the filling station behind its canopies: pale walls with wide shop windows under a low hipped roof of "
         "red-brown pressed tiles. Seen: its front from Wojska Polskiego, June 2019, between the pumps; signs, pylons and the "
         "company colours are left out; the sides and the back are guesses.",
         colors("#dfd9ca", "#8c4a40", "#6a6e72", "#a8a49c"), eave_m=3.9, plinth_m=.2, anchors=dict(front=[22.9720257, 53.8377572]),
         roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="perpendicular", ridge_m=6.0, rect_m=[3.2, 19.8, 3.0, 26.8], color="#8c4a40")], dormers=[]),
         facades=dict(back=side_windows(4.0, 9.0), left=side_windows(8.0, 14.0)), blocks=b, **bare())

    br26 = street("ulica Karola Brzostowskiego", "2026-05")
    lgb, dkb = "#d3d4d2", "#3a3e41"
    # The frame of the shop follows Sucharskiego (its long brick wall); the entrance faces Brzostowskiego, on the left.
    b = [slab(t - .13, t + .13, -.16, 0, 0, 4.4, "#c6c7c5", pattern="brick") for t in (6.0, 11.2, 16.3, 21.5)]
    for t in (8.85, 13.95, 18.95):
        b += [slab(t - 1.95, t + 1.95, -.05, 0, 2.2, 2.35, "#bfc0be")] + pane(t, 3.6, 2.4, 3.3, WHITE, 5)
    b += pane(3.0, 3.6, .2, 3.0, dkb, 3) + [slab(-.12, 26.8, -.12, 0, 4.4, 4.55, "#8f9292")]
    W1 = ((0.0, 25.5), (0.0, 0.0))                                        # the wall to Brzostowskiego
    b += [on(W1, 1.0, 6.2, 0, 2.8, dkb, out=.9)] + [on(W1, 2.0, 5.2, .1, 2.4, "#54626a", out=.93, near=.88), on(W1, 11.2, 17.0, 1.7, 3.9, "#bcbfbd", out=.05), on(W1, 0, 25.5, 4.4, 4.55, "#8f9292", out=.12)]
    b += [on(W1, 17.4, 17.7, 0, 4.4, "#c6c7c5", out=.16, pattern="brick")] + window_on(W1, 21.4, 5.5, .3, 3.0, dkb, out=.06, across=4)
    br26("1086560757", "Sklep z malowanej na szaro cegły, ul. Sucharskiego 1",
         "a flat shop of one tall storey on the corner of Brzostowskiego: brick bays between shallow piers painted pale grey, high "
         "strips of windows towards Sucharskiego, a dark glazed entrance box to the car park. Seen: the front from Brzostowskiego, "
         "May 2026, and the long wall from Sucharskiego, September 2024, when it was still bare yellow brick; the signs, the "
         "boards and the company colours are left out; the back is a guess.",
         colors(lgb, "#7d8080", WHITE, "#a9aaa8"), walls="brick", eave_m=4.4, plinth_m=.02, anchors=dict(front=[22.9886739, 53.8374678]),
         roof=dict(overhang_m=0, parts=[flat([0, 26.7, 0, 25.5], "#7d8080", 4.5)], dormers=[]), blank=["left", "right"],
         facades=dict(back=dict(doors=[dict(t_m=8.0, width_m=2.2, height_m=2.5)])), blocks=b, **bare())

    # --- Brzostowskiego 10 and 6: offices, May 2026.
    ow, og = "#e4e5e4", "#a9afb3"
    b = [slab(-.1, 30.5, -.1, 0, 7.0, 7.15, "#8f9496")]
    for t in (1.9, 5.0, 8.4, 11.9, 17.9, 20.8, 23.6, 26.2, 28.8):
        b += pane(t, 1.25, 4.0, 5.5, "#4a4e52", 2) + [slab(t + .7, t + 1.5, -.03, 0, 4.0, 5.5, og)]
    for t in (1.9, 5.0, 8.4, 11.9, 20.8, 23.6, 26.2, 28.8):
        b += pane(t, 1.25, .95, 2.4, "#4a4e52", 2) + ([slab(t + .7, t + 1.5, -.03, 0, .95, 2.4, og)] if t > 12 or t < 6 else [])
    b += pane(15.9, .9, 4.7, 5.4, "#4a4e52", 1) + door(17.0, 1.3, 2.2, "#4a4e52", y=.2) + [slab(15.6, 19.0, -1.5, 0, 0, .2, "#a8a8a4"), slab(19.0, 25.0, -1.5, -.2, 0, .1, "#a8a8a4"), slab(15.9, 18.1, -1.4, 0, 2.6, 2.75, "#4a4e52")] + rail(17.9, 25.0, -1.45, .15, .95, "#3a3e42", .5)
    br26("237779567", "Biały biurowiec z szarymi pasami przy oknach, ul. Brzostowskiego 10",
         "a flat office of two storeys insulated in white, with a grey panel beside each window in its row, dark frames, a door "
         "under a thin canopy reached by a long ramp with a rail. Seen: the front from Brzostowskiego, May 2026; the plaques are "
         "left out; the ends and the back are guesses.",
         colors(ow, "#7d8184", "#4a4e52", og, "#4a4e52"), eave_m=7.0, plinth_m=.02, anchors=dict(front=[22.9873090, 53.8362279]),
         roof=dict(overhang_m=0, parts=[flat([0, 30.4, 0, 12.5], "#7d8184", 7.05)], dormers=[]),
         facades=dict(back=dict(openings=[dict(at_m=a, width_m=1.25, sill_m=y, height_m=1.45, frame="#4a4e52") for a in (3.0, 7.0, 11.0, 15.0, 19.0, 23.0, 27.0) for y in (.95, 4.0)]),
                      left=dict(openings=[dict(at_m=6.2, width_m=1.25, sill_m=y, height_m=1.45, frame="#4a4e52") for y in (.95, 4.0)]), right=dict(plain=True)), blocks=b, **bare())

    pg, apr, pw = "#d2d0c6", "#d8a574", "#6a7278"
    b = [slab(0, 45.6, -.03, 0, 0, .7, "#b59a78"), slab(-.35, 45.95, -1.3, 0, 4.5, 11.95, pg), slab(-.45, 46.05, -1.42, 11.4, 11.95, 12.2, "#8a7a62", top="#8c8984")]
    b += [slab(-.37, .45, -1.33, -1.2, 4.5, 11.95, apr), slab(45.15, 45.97, -1.33, -1.2, 4.5, 11.95, apr), slab(-.36, 45.96, -1.28, 0, 4.42, 4.5, apr)]
    b += [dict(rect_m=[t - .22, t + .22, -1.25, -.81], from_m=0, to_m=4.42, shape="column", color="#c9c7be", top="#c9c7be") for t in (.4, 8.9, 17.2, 32.0, 38.6, 45.2)]
    bays = [2.4 + 3.14 * k for k in range(14)]
    for t in bays:
        b += pane(t, 1.9, 8.3, 9.95, WHITE, 3, d=-1.3) + pane(t, 1.9, 5.2, 6.85, WHITE, 3, d=-1.3)
        if not 24.0 < t < 30.5 and t < 40:
            b += pane(t, 1.5, 1.6, 3.4, WHITE, 2) + [slab(t + .85, t + 1.55, -.05, 0, 1.6, 3.4, apr)]
        if not 24.0 < t < 30.5:
            b += pane(t, 1.3, .15, .55, "#6a7278", 2, d=-.03)
    b += pane(27.5, 3.8, .9, 3.6, "#3f6a78", 4) + stairs(25.2, 29.8, .9, 6, "#a8a49c", d=-.12, pad=1.4) + rail(25.1, 25.12, -1.4, .9, .9, "#8a8e90", .4) + pane(42.0, 4.4, 1.3, 3.6, "#4a6a88", 4)
    b += [slab(24.9, 25.02, -.3, -.06, 11.95, 23.0, "#8a8e90")]
    b += [slab(24.0 + .55 * j, 26.0 - .55 * j, -.24, -.18, 16.0 + 2.4 * j, 16.08 + 2.4 * j, "#8a8e90") for j in range(2)]
    br26("245274324", "Komenda policji, ul. Brzostowskiego 6",
         "the police headquarters: a long block whose two upper storeys stand out over the ground floor on round posts, pale grey "
         "render with apricot edges and a sandy cornice, two even rows of fourteen white windows, below them apricot panels beside "
         "the windows and a glazed door in the middle up a flight of steps; a mast on the roof and two lower wings behind. Seen: "
         "the front from Brzostowskiego, May 2026, partly behind spruces; the signs are left out; the wings are guesses.",
         colors(pg, "#8a857c", WHITE, "#b59a78"), eave_m=8.9, plinth_m=.7, anchors=dict(front=[22.9889727, 53.8380580]),
         annexes=[dict(rect_m=[2.4, 14.8, 29.8, 35.2], height_m=2.3, color=pg)],
         roof=dict(overhang_m=0, parts=[flat([0, 45.6, 0, 34.9], "#8a857c", 9.0)], dormers=[]),
         facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.6, sill_m=y, height_m=1.6, frame=WHITE) for a in (4.0, 8.0, 12.0, 16.0, 20.0) for y in (1.6, 5.2)]),
                      right=dict(openings=[dict(at_m=a, width_m=1.6, sill_m=y, height_m=1.6, frame=WHITE) for a in (4.0, 8.0, 12.0, 16.0, 20.0, 24.0) for y in (1.6, 5.2)])),
         blocks=b + [slab(-.02, 45.55, 0, 11.35, 8.9, 11.95, pg)], **bare())

    # --- The fire station. Its front runs along three straight pieces: the left wing, the tower, the long right part.
    fw, frr, mauve, sand, gred = "#dcdcd3", "#5c443c", "#b09aa2", "#d3965e", "#c2322c"
    LW, TW, MW, RW = ((10.1, 2.7), (24.7, 6.3)), ((24.7, 5.55), (30.2, 4.55)), ((30.3, 5.4), (47.5, 2.8)), ((47.4, 2.1), (61.5, 0.0))

    def engine(line, s0, s1, top=3.55, out=.06):
        """A red engine gate with three rows of dark lights."""
        w = s1 - s0
        parts = [on(line, s0 - .08, s1 + .08, 0, top + .08, "#8a2a26", out=out - .02), on(line, s0, s1, .03, top, gred, out=out)]
        for r in range(3):
            for c in range(3 if w < 3.4 else 4):
                n = 3 if w < 3.4 else 4
                a = s0 + .25 + (w - .5) * c / n
                parts.append(on(line, a + .05, a + (w - .5) / n - .05, 1.25 + .62 * r, 1.72 + .62 * r, "#2c3136", out=out + .02))
        return parts

    b = []
    for s0, s1 in ((.8, 4.3), (5.9, 9.4), (10.9, 14.3)):
        b += engine(LW, s0, s1)
    b += window_on(LW, 2.7, 2.4, 4.6, 7.4, WHITE, out=.06, across=4) + [on(LW, 1.5, 3.9, y, y + .06, WHITE, out=.105, near=.05) for y in (5.5, 6.45)]
    b += [on(LW, 5.0, 10.6, 0, 8.6, fw, out=.02), on(LW, 4.95, 5.35, 0, 8.6, mauve, out=.045), on(LW, 10.25, 10.65, 0, 8.6, mauve, out=.045)]
    for s in (6.9, 8.75, 11.8, 13.85):
        b += window_on(LW, s, 1.05, 5.2, 6.7, WHITE, out=.075)
    b += [on(LW, 5.0, 10.6, 8.4, 10.5, fw, out=.02, near=-3.4), dict(on(LW, 5.0, 10.6, 10.5, 12.6, fw, out=.02, near=-3.4), outline_m=[[5.0, 10.5], [10.6, 10.5], [7.8, 12.6]])]
    b += [p for s in (6.9, 8.75) for p in window_on(LW, s, 1.1, 8.9, 10.35, WHITE, out=.075)]
    ux, ud = 14.6 / 15.04, 3.6 / 15.04                                       # along the left wing
    at = lambda s, o: [round(10.1 + ux * s - ud * o, 3), round(2.7 + ud * s + ux * o, 3)]  # noqa: E731  (o: into the house)
    slope = lambda line_at, c, half, y0, y1, depth: [plate(line_at, c, sgn, half, y0, y1, depth) for sgn in (-1, 1)]  # noqa: E731

    def plate(line_at, c, sgn, half, y0, y1, depth):
        """One slope of a cross gable as an upright panel laid across the line: a thin band along the verge, extruded back."""
        k_ = (y1 - y0) / half
        e = half + .5
        p0, p1 = line_at(0, 0), line_at(1, 0)
        pts = [[c + sgn * e, y0 - .5 * k_], [c, y1], [c, y1 + .16], [c + sgn * e, y0 - .5 * k_ + .16]]
        pts = pts if sgn > 0 else pts[::-1]
        return dict(shape="panel", rect_m=[min(p0[0], p1[0]), max(p0[0], p1[0]) + 1, min(p0[1], p1[1]) - 1, max(p0[1], p1[1]) + 1], from_m=y0 - 1, to_m=y1 + .2, line_m=[p0, p1], outline_m=[[round(x, 3), round(y, 3)] for x, y in pts],
                    reach_m=[-depth, .55], color=frr, top=frr)

    b += slope(at, 7.8, 2.8, 10.5, 12.6, 5.0)
    # the tower
    b += [dict(shape="prism", rect_m=[24.6, 31.3, 4.5, 11.4], plan_m=[[24.7, 5.5], [30.2, 4.5], [31.2, 10.2], [25.7, 11.2]], from_m=0, to_m=14.6, color=fw, top=frr)]
    TF = ((24.7, 5.5), (30.2, 4.5))
    b += [dict(shape="tent", rect_m=[24, 32, 3.7, 12], plan_m=[[24.05, 4.95], [30.65, 3.75], [31.9, 10.75], [25.2, 11.95]], ridge_m=[[27.95, 7.85]], from_m=14.45, to_m=17.1, color="#6a4a40", top=frr)]
    b += engine(TF, 1.0, 4.7, 3.6) + window_on(TF, 2.85, 2.4, 4.7, 7.6, WHITE, out=.06, across=4) + window_on(TF, 2.85, 2.4, 8.3, 10.8, WHITE, out=.06, across=4) + [on(TF, 1.65, 4.05, y, y + .06, WHITE, out=.105, near=.05) for y in (5.6, 6.6, 9.1, 9.95)]
    b += window_on(TF, 2.85, .8, 13.6, 14.2, "#5a4a44", out=.05, across=1) + [on(TF, .0, .12, 0, 14.4, "#7a4438", out=.12), on(TF, 5.47, 5.59, 0, 14.4, "#7a4438", out=.12)]
    b += [slab(27.88, 28.02, 7.78, 7.92, 16.9, 23.0, "#6a6e70")] + [slab(27.0, 28.9, 7.82, 7.88, y, y + .06, "#6a6e70") for y in (19.0, 20.4)]
    # the middle part: four gates under a standing-out upper floor
    b += [on(MW, 0, 17.3, 0, 3.75, mauve, out=.02), on(MW, 0, 17.35, 3.75, 8.35, fw, out=.3), on(MW, 0, 17.35, 3.62, 3.76, "#a8a49a", out=.34, near=0)]
    for s0, s1 in ((.5, 3.4), (4.4, 7.4), (8.9, 12.1), (13.7, 16.5)):
        b += engine(MW, s0, s1, 3.4)
    b += [on(MW, s, s + .55, 3.78, 8.3, sand, out=.33, near=.25) for s in (0.02, 3.65, 13.0, 16.75)]
    for s in (1.65, 6.2, 11.0, 15.4):
        b += window_on(MW, s, 1.6, 5.25, 6.6, WHITE, out=.35)
    vx, vd = 17.2 / 17.4, -2.6 / 17.4
    atm = lambda s, o: [round(30.3 + vx * s - vd * o, 3), round(5.4 + vd * s + vx * o, 3)]  # noqa: E731
    for c in (6.2, 15.0):
        b += [on(MW, c - 2.0, c + 2.0, 8.6, 10.9, fw, out=-.35, near=-4.5), dict(on(MW, c - 2.0, c + 2.0, 10.9, 12.7, fw, out=-.35, near=-4.5), outline_m=[[c - 2.0, 10.9], [c + 2.0, 10.9], [c, 12.7]])]
        b += [p for s in (c - .85, c + .85) for p in window_on(MW, s, 1.3, 9.2, 10.6, WHITE, out=-.29)] + slope(atm, c, 2.0, 10.9, 12.7, 6.0)
    # the right part with a risalit under a gable
    wx, wd = 14.1 / 14.255, -2.1 / 14.255
    atr = lambda s, o: [round(47.4 + wx * s - wd * o, 3), round(2.1 + wd * s + wx * o, 3)]  # noqa: E731
    b += [on(RW, 0, 14.2, 0, .95, "#5a5552", out=.03)] + [on(RW, s, s + .4, .95, 8.35, mauve, out=.03) for s in (2.9, 7.4, 10.9)]
    b += [on(RW, 3.3, 9.1, 8.35, 10.6, fw, out=.02, near=-4.5), dict(on(RW, 3.3, 9.1, 10.6, 13.0, fw, out=.02, near=-4.5), outline_m=[[3.3, 10.6], [9.1, 10.6], [6.2, 13.0]])] + slope(atr, 6.2, 2.9, 10.6, 13.0, 6.0)
    for s in (1.5, 5.4, 9.3, 12.6):
        for y in (5.25, 2.2):
            b += window_on(RW, s, 1.7 if s < 12 else 1.4, y, y + 1.3, WHITE, out=.06)
        b += window_on(RW, s, 1.5, .35, .75, "#8a8e90", out=.07, across=3)
    b += [p for s in (5.2, 7.3) for p in window_on(RW, s, 1.0, 9.0, 10.4, WHITE, out=.06)]
    # the roofs over the oblique plan, the high back block and the rear wing
    tent = lambda plan, ridge, y0, y1: dict(shape="tent", rect_m=[min(p[0] for p in plan), max(p[0] for p in plan), min(p[1] for p in plan), max(p[1] for p in plan)], plan_m=plan, ridge_m=ridge, from_m=y0, to_m=y1, color=frr, top=frr)  # noqa: E731
    b += [tent([[9.6, 1.95], [25.4, 5.85], [21.6, 20.6], [5.6, 16.7]], [[11.6, 10.6], [23.4, 13.4]], 8.2, 14.4)]
    b += [tent([[24.6, 5.6], [62.0, -.7], [64.2, 13.0], [26.9, 18.8]], [[25.8, 12.1], [59.0, 6.5]], 8.2, 14.0)]
    b += [dict(shape="prism", rect_m=[56.9, 72.5, 4.0, 32.0], plan_m=[[56.95, 13.75], [65.55, 12.45], [69.55, 11.85], [72.45, 30.25], [59.95, 31.95]], from_m=8.35, to_m=12.1, color=fw, top="#7a746e")]
    b += [tent([[8.9, 17.2], [20.9, 20.0], [14.4, 46.4], [2.5, 43.8]], [[14.7, 19.0], [8.6, 45.0]], 5.0, 9.7)]
    sidew = lambda n, gap, first, ys: [dict(at_m=first + gap * k, width_m=1.5, sill_m=y, height_m=1.4, frame=WHITE) for k in range(n) for y in ys]  # noqa: E731
    br26("244917772", "Straż pożarna z wieżą, ul. Brzostowskiego 2",
         "the fire station: eight red engine gates in a row along a broad forecourt, three in the left wing, one under the tower and "
         "four in the long middle part, whose upper floor stands out over a mauve ground floor between orange pilasters; pale "
         "render, a square tower with tall stair windows under a pointed roof and a mast, a cross gable on the left wing, two "
         "gabled dormers over the gates and an office part with a risalit under a gable on the right, all under a high roof of "
         "brown tiles. Seen: the whole front from Brzostowskiego, May 2026; the lettering, the emblem and the clock on the tower "
         "are left out; the back wings follow the GUGiK surface model and their walls are guesses.",
         colors(fw, frr, WHITE, "#8a857e", gred, chimney="#c9c6bc"), eave_m=8.35, plinth_m=.2, anchors=dict(front=[22.9900313, 53.8392156]),
         annexes=[dict(rect_m=[-.5, 20.2, 20.6, 46.3], height_m=5.1, color=fw), dict(rect_m=[-.5, 38.0, 46.3, 67.2], height_m=4.7, color=fw)],
         roof=dict(overhang_m=.3, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.2, eave_m=4.75, rect_m=[.6, 13.6, 45.6, 64.0], color=frr, gable=fw),
                                         dict(kind="gable", ridge="parallel", ridge_m=6.2, eave_m=4.75, rect_m=[7.0, 36.9, 53.4, 65.6], color=frr, gable=fw, verge_m=[0, .25])], dormers=[]),
         facades=dict(back=dict(openings=sidew(4, 6.0, 40.0, (1.0,))), right=dict(openings=sidew(4, 4.2, 4.0, (1.2, 4.6)))), blocks=b,
         **bare(chimneys=[dict(t_m=35.6, d_m=10.0, top_m=14.6), dict(t_m=43.5, d_m=8.8, top_m=14.6)]))
    return unlined(out)
