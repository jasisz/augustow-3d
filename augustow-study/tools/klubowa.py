"""Three listed houses of the sawmill in Lipowiec that the map left to the generic recipe: the long timber barrack at
Tartaczna 19 on ulica Klubowa (a living-house of the 1916 sawmill or of the twenties), the house of about 1917 on Robotnicza
and the green house with an outside stair on Jeziorna. Read off Street View of August 2024 (Klubowa, Jeziorna) and July
2012 (Robotnicza, the only year there); the plans from the map, the heights from the GUGiK surface model."""
from market import dates as _dates
from market import foliage, writers
from plain import kit, shapes, spruce

URL, LIC = "https://www.google.com/maps", "(c) Google; consulted as reference"
VIEW = {"name": "Google Street View, ulica Klubowa and ulica Jeziorna, August 2024, and ulica Robotnicza, July 2012 (looked at in a browser; visual reference only, not copied)",
        "url": URL, "license": LIC, "date": "2024-08", "status": "Observed"}
DATES = {"440039855": (1916, 1929, "long timber living-house of the sawmill"), "440039735": (1912, 1922, "house of the sawmill, refaced later"),
         "440039651": (1920, 1929, "house of the sawmill, plastered later"),
         "440039752": (1995, 2010, "religious house with two little towers")}
W = "#f1efe8"
GLASS = "#4d5a62"


def dates():
    return _dates(DATES)


def opening(side, line, at, w, a, b, frame=W, panes=1, transom=0.0, casing=None, out=.06):
    """A window on any wall, with its glazing bars: `panes` lights across and a transom `transom` metres below the head."""
    def box(u0, u1, o0, o1, y0, y1, color):
        lo, hi = sorted((line - o0, line - o1)) if side in ("front", "left") else sorted((line + o0, line + o1))
        rect = [u0, u1, lo, hi] if side in ("front", "back") else [lo, hi, u0, u1]
        return dict(rect_m=[round(v, 3) for v in rect], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color)
    l, r = at - w / 2, at + w / 2
    out_ = [box(l - .13, r + .13, -.02, out - .02, a - .13, b + .13, casing)] if casing else []
    out_ += [box(l - .06, r + .06, 0, out, a - .06, b + .06, frame), box(l, r, 0, out + .02, a, b, GLASS)]
    for k in range(1, panes):
        u = l + w * k / panes
        out_.append(box(u - .035, u + .035, 0, out + .04, a, b - (transom if transom else 0), frame))
    if transom:
        out_.append(box(l, r, 0, out + .04, b - transom - .035, b - transom + .035, frame))
    return out_


def entries(h):
    out = []
    town, _ = writers(out, DATES, VIEW, "Street front read off Street View")
    low, _ = shapes(town, "")
    G, _, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    green = ("#5a8a35", "#6f9a42", "#4f7a2f", "#7aa04a")

    def slab(a, b, d0, d1, y0, y1, color, top=None, pattern=None):
        return dict(rect_m=[a, b, d0, d1], from_m=y0, to_m=y1, color=color, top=top or color, **({"pattern": pattern} if pattern else {}))

    def name(way, text):
        for e in out:
            if e["target"].endswith("-" + way):
                e["name"] = text

    # --- Tartaczna 19, the long barrack on Klubowa. Frame: t from the eastern end (the crossing with Tartaczna) westwards, d into the
    # plot from the wall on Klubowa. Weathered brown level boards, a dado of dark upright boards, a long roof of grey corrugated
    # sheets hipped at both ends, rafter feet under the eaves, and near the eastern end a tall dormer clad in grey roofing felt.
    wood, dado, sheet, rafter, casing = "#6f5848", "#4a3a30", "#5c5d5a", "#4f3e33", "#7a4a3a"
    deep, wide, eave, top = 8.7, 46.6, 4.3, 8.4
    front = [(1.25, .45, 1.2, 2.3, 1, 0), (1.9, .45, 1.2, 2.4, 1, 0), (3.4, .7, 1.1, 2.4, 2, 0), (4.4, .5, 1.1, 2.4, 1, 0), (6.0, 1.0, 1.0, 2.4, 2, 0),
             (7.7, 1.1, 1.0, 2.4, 1, .45), (9.7, .6, 2.05, 2.7, 1, 0), (13.2, .7, 2.45, 3.1, 1, 0), (15.9, 1.4, 1.0, 2.5, 2, .5), (19.3, 1.6, 1.0, 2.5, 2, .5),
             (22.3, .7, 2.45, 3.1, 1, 0), (24.6, 1.4, 1.0, 2.5, 2, .5), (28.0, 1.2, 1.0, 2.4, 2, .45), (32.5, 1.0, 1.1, 2.4, 2, .45), (34.6, 1.0, 1.1, 2.4, 2, .45),
             (39.6, 1.05, 1.05, 2.45, 2, .5), (42.4, 1.2, 1.05, 2.45, 2, .5)]
    doors = [(11.1, 1.0, 2.35), (30.0, 1.0, 2.3), (36.6, .95, 2.3)]
    blocks = [slab(0, wide, -.06, 0, .3, 1.05, dado, pattern="timber_upright"), slab(0, wide, -.1, 0, 1.02, 1.1, "#3f3029"), slab(0, wide, -.08, 0, -.2, .3, "#8a8680")]
    for t, w, a, b, n, tr in front:
        blocks += opening("front", 0, t, w, a, b, W, n, tr, casing if w >= 1.0 and t < 30 else None)
    for t, w, high in doors:
        blocks += [slab(t - w / 2 - .08, t + w / 2 + .08, -.08, 0, .3, high + .55, casing), slab(t - w / 2, t + w / 2, -.1, 0, .3, high, "#4f2f2a"),
                   *opening("front", 0, t, w - .1, high + .08, high + .45, "#4f2f2a", 3), *steps(t - .7, t + .7, .3, 2, "#8d8a84")]
    blocks += [slab(35.4, 38.0, -1.6, 0, 2.6, 2.72, "#7d6a58"), *(slab(t, t + .12, -1.55, -1.43, 0, 2.6, "#5a3a2c") for t in (35.45, 37.85)),   # the porch at the western door
               *(slab(t, t + .08, -1.55, -1.47, .3, 1.0, "#5a3a2c") for t in (35.5, 35.9, 36.3)), slab(35.45, 36.4, -1.55, -1.5, .95, 1.03, "#5a3a2c")]
    blocks += [slab(a, b, -.45, 0, eave - .28, eave - .18, rafter) for k in range(46) for a, b in [(.4 + k * 1.0, .5 + k * 1.0)]]    # rafter feet
    blocks += [slab(5.0, 8.6, 1.4, 4.6, 4.2, 6.6, "#4f5254", pattern=None), slab(4.8, 8.8, 1.2, 4.7, 6.6, 6.75, "#3d3f41"),             # the felted dormer
               *opening("front", 1.4, 6.0, .55, 5.0, 6.1, W, 1)]
    blocks += [dict(shape="gable", rect_m=[9.9, 11.1, 1.5, 2.6], from_m=5.6, to_m=6.15, color="#6a6b68", top=sheet), *opening("front", 1.5, 10.5, .5, 5.65, 6.0, W, 1)]   # a little gabled hatch
    blocks += [*pickets(10.4, 14.6, -2.0, "#6a3f30", 1.1, .17), *pickets(18.0, 28.0, -2.0, "#6a3f30", 1.15, .17), *pickets(34.0, 35.4, -2.0, "#6a3f30", 1.15, .17),
               *(slab(a, b, -2.0, -1.97, .05, 1.15, "#3f6f4f") for a, b in ((3.0, 10.3), (14.6, 18.0), (38.0, 45.6))),
               *foliage([(14.8, 17.8, 0, .9), (20, 24, 0, .7)], d=-1.2, size=.45, colors=(*green, "#d0607a")), *spruce(27.0, -2.6, 7.5, 1.6, "#3f5a60", "#557378")]
    low("440039855", "19", "Długi dom drewniany tartaku", "the long timber house of the sawmill along Klubowa: weathered brown level boards over a dado of dark upright boards, white windows of many sizes, some in brown-red casings, "
        "three brown doors with small-paned fanlights, a little porch on posts at the western door, rafter feet under a long roof of grey corrugated sheets hipped at both ends; near the eastern end a tall dormer clad in grey felt and a little gabled hatch; "
        "square brick chimneys. Pickets, green mesh, flowers and a blue spruce before it. The positions of the openings along its 46 m are read off three panoramas and good to about half a metre; the yard side was not seen and is drawn plainly.",
        wood, sheet, [], eave=eave, plinth=.3, walls="timber", parts=[dict(kind="hip", ridge="parallel", ridge_m=top, rect_m=[0, wide, 0, deep], overhang_m=.5)], drop=("annexes",),
        chimneys=[(6.4, 5.4, top + .4), (9.6, 3.3, top + .9), (21.5, 4.6, top + .7), (33.0, 4.6, top + .7), (41.5, 4.6, top + .7)], chimney="#8a4a38", frame=W,
        anchors=dict(front=[23.0311201, 53.8542321]), blocks=blocks)
    name("440039855", "Długi dom drewniany tartaku, ul. Tartaczna 19 (od Klubowej)")

    # --- Robotnicza, the house of about 1917. Frame: t from the north (left, seen from Robotnicza) southwards, d eastwards into the plot.
    # Its short end to the street under a hip with two hatches, a front of brown brick-pattern tiles with a mint band under the eave,
    # an awning over the door; the long sides of dark boards.
    tile, mint, boards, roof = "#a9693c", "#9cc8a6", "#5a4334", "#6a4a3a"
    blocks = [slab(5.9, 13.2, -.05, 0, .3, 2.65, tile, pattern="brick"), slab(5.9, 13.2, -.05, 0, 2.65, 3.45, mint),
              *opening("front", 0, 7.2, 1.0, 1.55, 2.1, W, 2), *opening("front", 0, 11.0, 1.6, 1.55, 2.1, W, 2),
              slab(8.15, 9.25, -.1, 0, .3, 2.45, "#8a5a34"), *opening("front", 0, 8.55, .08, 1.3, 2.2, "#8a5a34", 1),
              slab(7.3, 10.0, -1.4, 0, 2.75, 2.85, "#8a4a40"), *(slab(t, t + .06, -1.4, -1.34, 0, 2.75, "#5a4a40") for t in (7.35, 9.9)),
              slab(7.9, 9.4, -1.1, 0, -.1, .35, tile), slab(7.9, 9.4, -.6, 0, .35, .55, tile),
              dict(shape="gable", rect_m=[7.0, 8.0, 1.0, 2.0], from_m=5.0, to_m=5.5, color="#3a2f2a", top=roof), dict(shape="gable", rect_m=[9.6, 10.6, 1.6, 2.6], from_m=5.6, to_m=6.1, color="#3a2f2a", top=roof),
              *pickets(-6, 2.0, -4.5, "#5a4a3c", 1.2, .2), *(slab(a, b, -4.5, -4.47, .05, 1.3, "#3f6f4f") for a, b in ((2.5, 16.0),))]
    for d in (6.0, 11.0, 17.5, 22.5):
        blocks += opening("right", 14.9, d, 1.1, 1.2, 2.5, W, 2) + opening("left", 2.8, d, 1.1, 1.2, 2.5, W, 2)
    low("440039735", "", "Dom tartaku z około 1917 roku", "a long house with its short end to Robotnicza under a hipped roof of brown standing-seam sheet with two little hatches and a tall chimney; "
        "the street end faced with brown brick-pattern tiles under a mint band, a brown door with a narrow light over two steps of the same tiles, two low white windows, a sheet awning on posts; "
        "the long sides in dark boards. Seen only in July 2012; the long sides and the back are guessed from the corner that shows.",
        boards, roof, [], eave=3.6, plinth=.3, walls="timber", parts=[dict(kind="hip", ridge="perpendicular", ridge_m=8.9, rect_m=[2.8, 14.9, 0, 26.7], overhang_m=.45),
                                                                   dict(kind="flat", ridge="parallel", ridge_m=3.1, eave_m=3.0, rect_m=[0, 2.8, 10.4, 17.2])],
        chimneys=[(8.8, 3.0, 9.6), (8.8, 16.0, 9.5)], chimney="#6a4a3a", frame=W, anchors=dict(front=[23.0287718, 53.8561371]), blocks=blocks)
    name("440039735", "Dom tartaku z około 1917 roku, ul. Robotnicza")

    # --- Jeziorna, the green house with the outside stair. Frame: t from the east (left, seen from Jeziorna) westwards, d southwards.
    # Green plaster on a red-brown plinth, the top of the gable in weathered boards with a door reached by a timber stair on the left.
    plaster, plinth, gable, felt = "#6f9a78", "#7a3a30", "#7a6a5a", "#4a4b4d"
    blocks = [slab(2.5, 9.6, -.04, 0, -.1, .6, plinth), *opening("front", 0, 5.4, 1.1, 1.3, 2.55, W, 2, .55),
              slab(2.5, 9.6, -.08, 0, 3.75, 3.85, "#5a4a3c"),
              *opening("right", 9.6, 4.6, .55, 1.4, 2.8, W, 1), slab(9.6, 9.65, 6.0, 26.7, .2, 3.8, "#4a3a2e", pattern="timber"),
              *opening("right", 9.6, 8.2, .55, .3, 2.3, W, 1), *opening("right", 9.6, 10.3, .8, 1.2, 2.4, W, 2), *opening("right", 9.6, 13.5, .6, .3, 2.3, W, 1),
              *opening("right", 9.6, 17.0, .9, 1.2, 2.4, W, 2), *opening("right", 9.6, 21.0, .6, .3, 2.3, W, 1), *opening("right", 9.6, 24.0, .9, 1.2, 2.4, W, 2),
              slab(9.7, 12.0, 6.5, 26.0, 2.5, 2.62, "#6e6f6a"), *(slab(11.85, 11.95, d, d + .1, 0, 2.5, "#4a3a2e") for d in (6.6, 11.0, 15.5, 20.0, 25.8)),   # the roofed gallery along the west side
              slab(2.6, 4.2, -1.3, 0, 2.85, 3.0, "#6a5a4a"), *(slab(t, t + .1, -1.3, -1.2, 0, 4.1, "#6a7a5a") for t in (2.6, 4.1)),                       # the landing and its little roof
              slab(2.5, 4.3, -1.45, .1, 4.1, 4.2, "#5a5a58"), *(slab(2.65 + .3 * k, 2.7 + .3 * k, -1.3, -1.25, 3.0, 3.9, "#6a7a5a") for k in range(5)),
              slab(3.0, 3.9, -.08, 0, 3.0, 4.9, "#4a3a2e"),
              *(slab(.6, 1.7, -1.2 + .55 * k, -.65 + .55 * k, 2.85 - .33 * k - .08, 2.85 - .33 * k, "#6a5a4a") for k in range(9)),                  # the flight, rising towards the street
              *(slab(t, t + .08, -1.2, 3.8, .0, 3.9, "#6a7a5a") for t in (.55, 1.65)),
              *(x for d in (8.0, 18.0) for x in (slab(7.4, 9.0, d, d + 2.6, 4.0, 5.7, "#7f8c96"), slab(7.2, 9.25, d - .15, d + 2.75, 5.7, 5.82, felt),       # two felted dormers on the west slope
                                                 *opening("right", 9.0, d + 1.3, .9, 4.4, 5.3, W, 2))),
              *(slab(a, b, -1.5, -1.47, .0, 1.9, "#5a5c60") for a, b in ((-3.0, 14.0),))]
    low("440039651", "", "Zielony dom ze schodami na strych", "a long house with its gable to Jeziorna: green plaster on a red-brown plinth, a white window with a transom, the top of the gable in weathered boards "
        "with a door reached by an outside stair of timber, standing on the left under its own little roof; a roof of dark grey shingle with two felted dormers and brick chimneys; "
        "along the west side a gallery under a lean-to, dark boards behind it with doors and windows; a high fence of grey screen along the street. The east side and the back were not seen.",
        plaster, felt, [], eave=3.85, plinth=.6, plinth_color=plinth, gable=gable, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=7.0, rect_m=[2.5, 9.6, 0, 26.7], overhang_m=.35)], drop=("annexes",),
        chimneys=[(6.0, 4.0, 7.9), (6.0, 7.2, 7.9), (6.0, 15.0, 7.8)], chimney="#8a5040", frame=W, anchors=dict(front=[23.0287549, 53.8565402]), blocks=blocks)
    name("440039651", "Zielony dom ze schodami na strych, ul. Jeziorna")
    return out + _house_with_towers(h)


def _house_with_towers(h):
    """Jeziorna 31: a large cream house of two storeys and an attic under brown tiles, with two square white towers capped by
    pyramids and crosses, a tall timber gable with a glazed loggia in the middle and a lower wing under a hip on the east.
    Seen over a row of thujas from Jeziorna, August 2024; the parts behind them and the back are drawn plainly.
    Frame: t from the west (left, seen from Jeziorna) eastwards, d southwards into the plot."""
    import today
    from baraki_most import tools
    from market import mellow
    k = tools(h, "Jeziorna")
    pane, stack = k.pane, k.stack
    cream, tile, wood, plinth, white = "#ece3c8", "#5a4236", "#5a3f30", "#8a6a50", "#f2f0ea"
    o = today._School(h)
    o.body(1.2, 29.5, 3.0, 17.6, 6.9, color=cream, plinth_m=1.0)
    o.roof("gable", "parallel", (1.2, 29.5, 3.0, 17.6), 6.9, 11.6, .6, color=tile, gable=cream)
    o.body(0, 6.8, 3.0, 9.0, 6.6, color=cream, plinth_m=1.0)                                   # the western bay under its own hip
    o.roof("hip", "parallel", (0, 6.8, 3.0, 9.0), 6.6, 8.8, .6, color=tile)
    o.body(9.2, 12.7, 0, 3.6, 6.9, color=cream, plinth_m=1.0)                                  # the middle projection with the timber gable
    o.roof("gable", "perpendicular", (9.0, 12.9, -.3, 8.0), 6.9, 10.2, .5, color=tile, gable=wood)
    o.body(24.3, 34.5, 0, 11.9, 4.6, color=cream, plinth_m=1.0)                                # the lower eastern wing
    o.roof("hip", "parallel", (24.3, 34.5, 0, 11.9), 4.6, 8.0, .6, color=tile)
    for t in (3.2, 29.0):                                                                      # the two towers on the ridge
        o.block(t - 1.2, t + 1.2, 9.1, 11.5, 9.5, 13.0, white)
        o.roof("hip", "parallel", (t - 1.2, t + 1.2, 9.1, 11.5), 13.0, 14.4, .25, color="#6f7378")
        o.block(t - .04, t + .04, 10.26, 10.34, 14.3, 15.2, "#3a3a3a")
        o.block(t - .3, t + .3, 10.26, 10.34, 14.8, 14.88, "#3a3a3a")
        pane(o, "front", 9.1, t - .35, t + .35, 11.0, 12.3, white, panes=1)
    pane(o, "front", 0, 9.6, 12.3, 3.6, 6.4, "#e8e4dc", panes=4, transom=.6)                    # the loggia: a glass wall and a rail
    for y in (3.6, 4.65):
        o.block(9.3, 12.6, -.25, -.15, y, y + .06, wood)
    for t in (9.45, 10.8, 12.45):
        o.block(t - .06, t + .06, -.25, -.13, 3.5, 6.9, wood)
    o.block(9.2, 12.7, -.3, 0, 3.4, 3.55, "#d9d3c4")
    for a, b in ((9.4, 10.95), (10.95, 12.5)):
        pane(o, "front", 0, a + .15, b - .15, 7.2, 8.9, "#e8e4dc", panes=3)
    for t in (2.0, 4.8, 14.6, 17.4, 20.2, 22.8):                                               # small-paned white windows
        line = 3.0
        pane(o, "front", line, t - .6, t + .6, 1.6, 3.0, white, panes=2, transom=.45)
        pane(o, "front", line, t - .6, t + .6, 4.4, 5.8, white, panes=2, transom=.45)
    for t in (26.0, 28.3, 30.6, 32.9):
        pane(o, "front", 0, t - .6, t + .6, 1.6, 3.1, white, panes=2, transom=.45)
        pane(o, "front", 0, t - .4, t + .4, .25, .75, white, panes=2)
    for t in (16.0, 21.4):                                                                     # two dormers in the long roof
        o.block(t - 1.0, t + 1.0, 3.4, 5.6, 6.9, 8.6, cream)
        o.roof("gable", "perpendicular", (t - 1.15, t + 1.15, 3.2, 6.2), 8.6, 9.5, .2, color=tile, gable=cream)
        pane(o, "front", 3.4, t - .45, t + .45, 7.3, 8.4, white, panes=2)
    for t in (4.0, 13.5, 19.0, 26.5):
        for y in (1.6, 4.4):
            pane(o, "back", 17.6, t - .6, t + .6, y, y + 1.4, white, panes=2, transom=.45)
    for t0, t1, d0, d1 in ((1.2, 29.5, 3.0, 17.6), (0, 6.8, 3.0, 9.0), (9.2, 12.7, 0, 3.6), (24.3, 34.5, 0, 11.9)):     # the brown plinth under each part
        o.block(t0 - .05, t1 + .05, d0 - .05, d1 + .05, -.4, .9, plinth)
    stack(o, 8.0, 8.5, 10.6, 12.4, (.8, .6), "#9a5a44")
    stack(o, 26.0, 6.0, 7.0, 9.4, (.7, .55), "#9a5a44")
    from plain import spruce
    for t in range(-4, 36, 2):
        o.j.blocks += spruce(t + .3 * (t % 3), -9.0, 5.5 + .4 * (t % 4), .7, "#2f4a2c", "#3d5c38")
    k.add(o, 440039752, "Dom z dwiema wieżyczkami, ul. Jeziorna 31", [23.0305783, 53.8561187], [[1.2, 29.5, 3.0, 17.6], [0, 6.8, 3.0, 9.0], [9.2, 12.7, 0, 3.6], [24.3, 34.5, 0, 11.9]],
          dict(wall=cream, roof=tile, plinth=plinth), "34.5 x 18.8 m over all, 6.9 m to the eaves and 11.6 m to the ridge, the towers to about 14.5 m.",
          "a large cream house of two storeys and an attic under brown tiles: two square white towers on the ridge under pyramids of grey sheet with crosses, in the middle a tall gable of dark timber "
          "over a glazed loggia with a timber rail, a hipped bay at the western end, gabled dormers, white small-paned windows over a brown plinth with cellar lights, and a lower wing under a hip to the east; "
          "a row of tall thujas along the street hides most of the ground floor, so the windows there and the whole back are drawn plainly.", "about 1995 to 2010 by its looks.", base=0.0)
    for e in k.E:
        e["sources"] = [s for s in e["sources"] if "GUGiK" in s["name"]][:1] + [VIEW]
        e["params"] = mellow(e["params"])
    return k.E
