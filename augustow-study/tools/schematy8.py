"""Buildings that took their look from the generic recipe, read off Street View (round eight): the terrace of narrow houses
along the south-eastern side of Malinowa, the twin cubes across the street and the larger houses at its northern end. The plans
from the map, the eaves and ridges from the GUGiK surface model; walls that were not seen are guessed and say so."""
from market import dates as _dates
from market import rail, stairs, writers


def view(where, date):
    return {"name": f"Google Street View, {where}, {date} (looked at in a browser; visual reference only, not copied)",
            "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": date, "status": "Observed"}


MA = view("ulica Malinowa", "2024-09")
TERRACE = (1990, 2005, "narrow terraced house over a garage, paired with its neighbour round a shared porch gable")
DATES = {w: TERRACE for w in ("252118560", "252118566", "252118559", "252118575", "252118557", "252118577", "252118568", "252118564",
                              "252118558", "252118574", "252118569", "252118576", "252118565", "252118572", "252118570", "252118929",
                              "252118927", "252118926", "252118925")}
DATES.update({"247161239": (1985, 2005, "house of unrendered blocks, gable to the street"), "247161243": (1920, 1950, "old timber house boarded horizontally"),
              "247162199": (1925, 1960, "old brick house under corrugated sheet"), "247162225": (1940, 1975, "low rendered house under corrugated sheet"),
              "247162211": (1990, 2010, "house of two storeys under a dark roof"), "247162235": (1975, 1995, "house of two storeys under a hipped roof"),
              "252117688": (1975, 1995, "house of one storey and an attic with a lower front part"), "252118563": (1975, 1995, "house with shutters and a timber balcony"),
              "252118571": (1985, 2000, "house with its gable to the street and two balconies"), "252117690": (1990, 2005, "house of three storeys under tiles"),
              "252118562": (1990, 2005, "house under a tall steep roof with a boarded gable"), "252118567": (1980, 2000, "house in siding with balconies"),
              "440236912": (1990, 2010, "garden shed for firewood"), "252118561": (1985, 2000, "half of a twin with a steep gable"),
              "252118573": (1975, 1990, "half of a twin cube with balconies"),
              "252119865": (1985, 2005, "house under two roofs of one slope"), "252119870": (1975, 1995, "house of two storeys with outside steps"),
              "252119868": (1980, 2000, "house of three storeys with balconies in its gable"),
              "252118928": (1995, 2010, "narrow house of three storeys over a garage, standing alone"),
              "252116200": (1975, 1990, "half of a twin cube with balconies"), "252116203": (1975, 1990, "half of a twin cube with boarded balconies"),
              "252116189": (1970, 1985, "half of a twin cube in two colours"), "252116194": (1970, 1985, "half of a twin cube with a wrought iron balcony"),
              "252116202": (1975, 1990, "half of a twin cube with slatted balconies"), "252116184": (1975, 1990, "half of a twin cube with outside steps"),
              "252116197": (1985, 2000, "half of a twin house with a steep A-shaped gable"), "252116199": (1985, 2000, "half of a twin house with a steep A-shaped gable"),
              "252116187": (1985, 2000, "half of a twin house with its gable to the street"), "252116204": (1985, 2000, "half of a twin house with its gable to the street"),
              "252116201": (1990, 2005, "half of a twin house with a steep gable at its outer end"), "252116205": (1990, 2005, "half of a twin house with a steep gable at its outer end")})
WHITE, BROWN, ROOF = "#f1efe8", "#6a4430", "#6a3a30"


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


def slab(a, b, d0, d1, y0, y1, color, **more):
    return dict(dict(rect_m=[round(a, 3), round(b, 3), round(d0, 3), round(d1, 3)], from_m=round(y0, 3), to_m=round(y1, 3), color=color, top=color), **more)


def arch(t0, t1, y0, y1, color, d=0.0, out=.03):
    """An arched recess drawn as an upright plate on the front: straight jambs and a round head (the top at y1)."""
    r = (t1 - t0) / 2
    head = [[round(t0 + r + r * c, 3), round(y1 - r + r * s, 3)] for c, s in ((1, 0), (.92, .38), (.71, .71), (.38, .92), (0, 1), (-.38, .92), (-.71, .71), (-.92, .38), (-1, 0))]
    return dict(shape="panel", rect_m=[round(t0, 3), round(t1, 3), round(d - out, 3), d], from_m=y0, to_m=y1, line_m=[[0, d], [30, d]],
                outline_m=[[round(t0, 3), y0], [round(t1, 3), y0], *head], reach_m=[0, out], color=color, top=color)


def terrace(town, way, name, seen, wall, *, anchor, width, depth, porch, recess=2.7, eave=8.6, ridge=11.8, frame=WHITE, roof=ROOF, trim=None,
            garage="#6a4430", cover="roof", cover_color=None, walls=None, arch_color=None, porch_wall=None, ends=(), end_openings=(),
            gable_window=False, stair_window=True, chimney=True, extra=()):
    """One house of the Malinowa terrace. Frame: t from the left as seen from the street, the front of the main bay at d = 0.
    Each house is a main bay standing forward with the garage below and its own steep front gable, and a narrower porch bay
    set back by `recess` with an arched entrance up outside steps. The porch bays of two neighbours stand together under one
    shared gable, each house carrying its half of it (a lean-to rising to the party wall), so that a pair shows three gables;
    behind the gables a roof with its ridge along the street runs over the whole terrace. `porch` is the side of the porch
    bay; `ends` names the sides that are not party walls."""
    pw = 2.4
    p0, p1 = (0.0, pw) if porch == "left" else (width - pw, width)
    m0, m1 = (pw, width) if porch == "left" else (0.0, width - pw)
    mc, pc, r = (m0 + m1) / 2, (p0 + p1) / 2, recess
    party = p0 if porch == "left" else p1                       # the shared gable peaks over this party wall
    far = p1 if porch == "left" else p0
    trim = trim or wall
    porch_wall = porch_wall or wall
    half = eave + 2.0
    blocks = []
    # the porch bay: its half of the shared gable, a lean-to from the eave up to the party wall, and the gable face in front
    if porch in ends:
        half = eave + 1.4                                       # an end house closes its porch bay with a gable of its own
        blocks.append(slab(p0, p1, r, 7.0, eave, half, porch_wall, shape="gable", top=roof))
    else:
        blocks.append(dict(shape="tent", rect_m=[p0, p1, r, 7.0], from_m=eave, to_m=half, plan_m=[[p0, r], [p1, r], [p1, 7.0], [p0, 7.0]],
                           ridge_m=[[party, r], [party, 7.0]], color=roof, top=roof))
        blocks.append(dict(shape="panel", rect_m=[p0, p1, r - .04, r], from_m=eave, to_m=half, line_m=[[0, r], [30, r]],
                           outline_m=[[party, eave], [far, eave], [party, half]], reach_m=[0, .04], color=porch_wall, top=porch_wall))
        blocks.append(dict(shape="panel", rect_m=[p0, p1, r - .45, r - .04], from_m=eave - .2, to_m=half + .15, line_m=[[0, r], [30, r]],
                           outline_m=[[party, half + .14], [far, eave - .02], [far, eave - .16], [party, half - .02]], reach_m=[.04, .45], color=trim, top=roof))
    # the arched porch: a recess in a darker shade in its surround, the door up the steps and a little canopy over it
    blocks.append(arch(p0 + .2, p1 - .2, 1.3, 4.0, arch_color or "#c9b8a2", d=r, out=.06))
    blocks.append(arch(p0 + .35, p1 - .35, 1.3, 3.85, "#8a7a6c", d=r - .06, out=.02))
    blocks += stairs(p0 + .45, p1 - .45, 1.3, 6, "#b0aaa0", d=r - .08)
    blocks.append(slab(pc - .45, pc + .45, r - .09, r - .06, 1.3, 3.4, BROWN))
    # the garage in the main bay, under a lean-to of sheet or a terrace with a railing
    blocks.append(slab(mc - 1.2, mc + 1.2, -.05, 0, 0, 2.2, garage))
    blocks += [slab(mc - 1.2, mc + 1.2, -.07, -.05, y, y + .03, "#4a4038") for y in (.55, 1.1, 1.65)]
    if cover == "roof":
        c = cover_color or roof
        blocks.append(dict(shape="tent", rect_m=[m0, m1, -1.2, 0], from_m=2.55, to_m=3.0, plan_m=[[m0, -1.2], [m1, -1.2], [m1, 0], [m0, 0]],
                           ridge_m=[[m0, 0], [m1, 0]], color=c, top=c))
        blocks.append(slab(m0, m1, -1.2, -1.1, 2.35, 2.55, trim))
    elif cover == "terrace":
        blocks.append(slab(m0, m1, -1.3, 0, 2.55, 2.75, "#a8a294"))
        blocks += rail(m0 + .05, m1 - .05, -1.25, 2.75, .95, "#2a2b2e", .12, ends=1.2)
    # windows: the porch floor and the upper floor in the main bay, a small stair window over the porch and one in the shared gable
    for y0, y1, w in ((3.4, 4.8, 1.5), (6.0, 7.3, 1.4)):
        blocks += pane(mc, w, y0, y1, frame)
    if stair_window:
        blocks += pane(pc, .55, 4.6, 5.4, frame, 1, d=r)
    blocks += pane(pc + (.15 if porch == "left" else -.15), .9, 6.1, 7.4, frame, 1, d=r)
    if gable_window:
        blocks += pane(mc, .7, 8.9, 9.7, frame, 1)
    blocks += list(extra)
    facades = {side: dict(openings=list(end_openings)) for side in ends}
    p = dict(eave_m=eave, plinth_m=.25, anchors=dict(front=anchor), storeys=[], front=dict(doors=[], balconies=[]),
             roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=ridge, rect_m=[0, width, 0, depth], color=roof),
                                              dict(kind="gable", ridge="perpendicular", ridge_m=eave + 2.4, rect_m=[m0, m1, 0, 6.0], color=roof)], dormers=[]),
             blank=[s for s in ("left", "right") if s not in ends], blocks=blocks, chimneys=[dict(t_m=mc, d_m=depth * .65, top_m=ridge + .3)] if chimney else [])
    if facades:
        p["facades"] = facades
    if walls:
        p["walls"] = walls
    town(way, name, seen, dict(wall=wall, side=wall, gable=wall, trim=trim, plinth="#8f8a84", roof=roof, frame=frame, door=BROWN, glass="#4d5a62"), **p)


def shift(blocks, t0, t1, dd):
    """Move the blocks standing in front of the stretch t0..t1 of the front back by dd: onto a wall set back there."""
    out = []
    for x in blocks:
        r = x["rect_m"]
        if t0 - .01 <= (r[0] + r[1]) / 2 <= t1 + .01 and r[3] <= .01:
            x = dict(x, rect_m=[r[0], r[1], round(r[2] + dd, 3), round(r[3] + dd, 3)])
            if "line_m" in x:
                x["line_m"] = [[a, round(b + dd, 3)] for a, b in x["line_m"]]
        out.append(x)
    return out


def setback(blocks, t0, t1, dd):
    """A part of the front, t0..t1, set back by dd: bands running across it are split and all that stands before it moved onto it."""
    cut = []
    for x in blocks:
        r = x["rect_m"]
        if r[3] <= .01 and (r[0] < t0 - .3 and r[1] > t1 - .05 or r[0] < t0 + .05 and r[1] > t1 + .3):
            cut += [dict(x, rect_m=[a, c, r[2], r[3]]) for a, c in ((r[0], t0), (t0, t1), (t1, r[1])) if c - a > .05]
        else:
            cut.append(x)
    return shift(cut, t0, t1, dd)


def pane(at, w, a, b, frame, across=2, glass="#4d5a62", d=0.0):
    """A window drawn on the front wall (d is the wall line, out is towards the street)."""
    l, r = at - w / 2, at + w / 2
    parts = [slab(l - .05, r + .05, d - .05, d, a - .05, b + .05, frame), slab(l, r, d - .07, d, a, b, glass)]
    return parts + [slab(l + w * k / across - .03, l + w * k / across + .03, d - .09, d, a, b, frame) for k in range(1, across)]


def slats(t0, t1, d, base, high, color, n=5):
    """A balustrade of level slats or boards along the front at depth d, with a post at each end."""
    out = [slab(t0, t1, d - .03, d + .03, base + high * (k + .5) / n - .05, base + high * (k + .5) / n + .05, color) for k in range(n)]
    return out + [slab(t - .05, t + .05, d - .05, d + .05, base, base + high, color) for t in (t0, t1)]


def balcony(t0, t1, level, deep, kind, color, slab_color="#a8a294"):
    """A balcony slab on the front with its balustrade of bars or slats and returns to the wall."""
    out = [slab(t0, t1, -deep, 0, level - .15, level, slab_color)]
    if kind == "bars":
        return out + rail(t0 + .03, t1 - .03, -deep + .04, level, .95, color, .13, ends=deep - .06)
    return out + slats(t0 + .03, t1 - .03, -deep + .04, level, .95, color) + [slab(t - .03, t + .03, -deep, 0, level + .9, level + .97, color) for t in (t0 + .03, t1 - .03)]


def cube(town, way, name, seen, wall, *, anchor, width, depth, eave, ridge, roof="#4f4744", frame=WHITE, party="right", windows=(),
         balconies=(), base=None, bands=(), garage=None, door=None, sides=None, blocks=(), roof_kind="hip", chimney=None, walls=None, side_color=None,
         recess=()):
    """Half of one of the twin cubes across from the terrace: three storeys over a raised basement under a low roof. Frame: t from
    the left as seen from the street, the front wall at d = 0. `windows` are (t, width, sill, height, lights[, frame]),
    `balconies` (t0, t1, level, depth, "bars" | "slats", colour), `base` (height, colour, pattern), `bands` (y0, y1, colour)."""
    b = list(blocks)
    if base:
        h, c, pat = base
        b.append(slab(-.02, width + .02, -.04, 0, 0, h, c, **({"pattern": pat} if pat else {})))
    for y0, y1, c in bands:
        b.append(slab(-.02, width + .02, -.03, 0, y0, y1, c))
    for w in windows:
        t, wd, sill, h, lights = w[:5]
        b += pane(t, wd, sill, sill + h, w[5] if len(w) > 5 else frame, lights)
    for t0, t1, level, deep, kind, c in balconies:
        b += balcony(t0, t1, level, deep, kind, c)
    if garage:
        t, wd, c = garage
        b += [slab(t - wd / 2, t + wd / 2, -.05, 0, 0, 2.2, c)] + [slab(t - wd / 2, t + wd / 2, -.07, -.05, y, y + .03, "#3a3230") for y in (.55, 1.1, 1.65)]
    for t0, t1, dd in recess:
        b = setback(b, t0, t1, dd)
    p = dict(eave_m=eave, plinth_m=.3, anchors=dict(front=anchor), storeys=[], front=dict(doors=[door] if door else [], balconies=[]),
             roof=dict(overhang_m=.6, parts=[dict(kind=roof_kind, ridge="parallel", ridge_m=ridge, rect_m=[0, width, 0, depth], color=roof)], dormers=[]),
             blank=[party], blocks=b, chimneys=[chimney] if chimney else [])
    if sides:
        p["facades"] = sides
    if walls:
        p["walls"] = walls
    town(way, name, seen, dict(wall=wall, side=side_color or wall, gable=wall, trim=wall, plinth="#8f8a84", roof=roof, frame=frame, door=BROWN, glass="#4d5a62"), **p)


def entries(h):
    out = []
    town, block = writers(out, DATES, MA, "Street front read off Street View")

    # --- The terrace on the south-eastern side of Malinowa (September 2024), from the end at 6 up to 42: houses six metres
    # wide, each a main bay with a garage below and its own steep front gable and a porch bay with an arched entrance up
    # outside steps; neighbours pair round their porches under one shared gable. Read house by house; the number plates
    # agree with the map up to 40, the house after it carries 42 and the one standing alone 46.
    seen = lambda what: what + " Seen: the front from the street, September 2024; the party walls are hidden and the back is a guess."  # noqa: E731
    T = lambda way, name, what, wall, **k: terrace(town, way, name, seen(what), wall, **k)  # noqa: E731
    T("252118560", "Brzoskwiniowy dom na końcu szeregu, ul. Malinowa 6",
      "the south-western end of the terrace in peach render with white windows, the porch bay at the end closed by a gable of its "
      "own, a dark brown garage door under a lean-to of red-brown sheet shared with 8; the end wall plain peach with small windows.",
      "#e4ad86", anchor=[22.9659505, 53.8484717], width=6.7, depth=13.9, porch="right", ends=("right",), cover_color="#7a3a34",
      end_openings=[dict(at_m=4.0, width_m=.6, sill_m=4.6, height_m=.8, frame=WHITE), dict(at_m=8.0, width_m=.6, sill_m=7.0, height_m=.7, frame=WHITE)])
    T("252118566", "Bladożółty dom szeregowy, ul. Malinowa 8",
      "a house of the terrace in pale yellow render with white windows, the white garage door with a row of little panes under a "
      "lean-to of red-brown sheet shared with 6, its porch beside that of 10 under one gable, half yellow and half salmon.",
      "#e8e3a0", anchor=[22.9659944, 53.8485225], width=6.0, depth=13.9, porch="left", garage="#e6e4de", cover_color="#7a3a34")
    T("252118559", "Łososiowy dom szeregowy z brązowymi oknami, ul. Malinowa 10",
      "a house of the terrace in salmon render with brown windows, its porch beside that of 8, the garage under a lean-to of brown "
      "sheet shared with 12.", "#e6b08e", anchor=[22.9660357, 53.8485709], width=6.0, depth=14.0, porch="right", frame=BROWN)
    T("252118575", "Dom szeregowy z szarych bloczków, ul. Malinowa 12",
      "a house of the terrace faced in grey split-face concrete blocks with brown windows, its porch beside that of 14 in grey "
      "render, the garage under a lean-to of grey sheet.", "#a9a7a1", anchor=[22.9660772, 53.8486187], width=5.9, depth=14.0, porch="left",
      frame=BROWN, walls="brick", roof="#7c7f82", porch_wall="#c9c6be", recess=1.1)
    T("252118557", "Beżowy dom szeregowy z przeszklonymi drzwiami w parterze, ul. Malinowa 14",
      "a house of the terrace in pale beige render with brown windows, the garage turned into a room behind brown glazed doors "
      "under a lean-to of grey sheet, its porch beside that of 12.", "#e4dccd", anchor=[22.9661198, 53.8486669], width=6.1, depth=14.1,
      porch="right", frame=BROWN, garage="#6a4a3a", roof="#7c7f82", recess=1.1)
    T("252118577", "Żółtozielony dom szeregowy, ul. Malinowa 16",
      "a house of the terrace in yellow-green render with white windows, a dark brown garage door under a small lean-to of grey "
      "sheet, its porch beside that of 18.", "#d9dc85", anchor=[22.9661615, 53.8487149], width=6.2, depth=15.5, porch="left", cover_color="#7c7f82")
    T("252118568", "Łososiowy dom szeregowy, ul. Malinowa 18",
      "a house of the terrace in salmon-pink render with white windows, its porch beside that of 16, the garage below.",
      "#e7b49c", anchor=[22.9662489, 53.8488081], width=6.3, depth=13.8, porch="right")
    T("252118564", "Ceglastoczerwony dom szeregowy, ul. Malinowa 20",
      "a house of the terrace in brick-red render with white windows, its porch beside that of 22 under a cream band over the two "
      "arches.", "#cf745c", anchor=[22.9662924, 53.8488563], width=6.0, depth=13.8, porch="left", arch_color="#e8dcc0")
    T("252118558", "Dom szeregowy z czerwonej cegły, ul. Malinowa 22",
      "a house of the terrace faced in red clinker brick with white windows, a white garage door under a lean-to of brown tiles "
      "shared with 24, its porch beside that of 20 under a cream band over the two arches.",
      "#9a4a36", anchor=[22.9663335, 53.8489046], width=6.0, depth=13.9, porch="right", walls="brick", garage="#e6e4de",
      arch_color="#e8dcc0", porch_wall="#9a4a36", trim="#8a4030", cover_color="#7a3a30")
    T("252118574", "Biały dom szeregowy w sidingu, ul. Malinowa 24",
      "a house of the terrace clad in white horizontal siding with white windows, a white garage door under a lean-to of brown "
      "tiles shared with 22, its porch beside that of 26.", "#eceae4", anchor=[22.9663756, 53.8489520], width=6.0, depth=13.9,
      porch="left", walls="timber", garage="#e6e4de", cover_color="#7a3a30")
    T("252118569", "Oliwkowy dom szeregowy z tarasem nad garażem, ul. Malinowa 26",
      "a house of the terrace in olive green render with white windows, a terrace on a black railing with flower boxes over the "
      "garage shared with 28, its porch beside that of 24.", "#a3ac62", anchor=[22.9664175, 53.8489999], width=6.0, depth=13.9,
      porch="right", cover="terrace")
    T("252118576", "Oliwkowy dom szeregowy z brązowymi oknami, ul. Malinowa 28",
      "a house of the terrace in olive green render with brown windows, a terrace on a black railing over the garage shared with "
      "26, its porch beside that of 30.", "#a3ac62", anchor=[22.9664601, 53.8490479], width=6.0, depth=13.8, porch="left", cover="terrace", frame=BROWN)
    T("252118565", "Szarobeżowy dom szeregowy z tarasem, ul. Malinowa 30",
      "a house of the terrace in grey-beige render with white windows, a terrace on a black railing with flower boxes over the "
      "garage, its porch beside that of 28.", "#d8d1c3", anchor=[22.9665007, 53.8490953], width=6.0, depth=13.9, porch="right", cover="terrace")
    T("252118572", "Beżowy dom szeregowy z tarasem, ul. Malinowa 32",
      "a house of the terrace in pale beige render with white windows, a terrace on a black railing over the garage, its porch "
      "beside that of 34a under two cream arches.", "#dccfba", anchor=[22.9665420, 53.8491435], width=6.0, depth=14.1, porch="left", cover="terrace",
      arch_color="#ece2c8")
    T("252118570", "Ceglany dom szeregowy na końcu, ul. Malinowa 34a",
      "the north-eastern end of the first run of the terrace, faced in red brick with white windows, the garage under a lean-to of "
      "brown tiles, its porch beside that of 32 under two cream arches; the end wall by the drive is plain.",
      "#9e4c38", anchor=[22.9665869, 53.8491919], width=6.3, depth=14.0, porch="right", walls="brick", arch_color="#ece2c8",
      trim="#8a4030", ends=("left",), cover_color="#7a3a30")
    T("252118929", "Szałwiowy dom szeregowy, ul. Malinowa 36",
      "the south-western end of the second run of the terrace in sage green render with white windows, its porch at the end by "
      "the drive up white tiled steps, the garage under a lean-to of brown tiles shared with 38.", "#b9c0a2",
      anchor=[22.9666692, 53.8492853], width=6.3, depth=13.8, porch="right", ends=("right",), cover_color="#7a3a30")
    T("252118927", "Ochrowy dom szeregowy, ul. Malinowa 38",
      "a house of the terrace in yellow ochre render with white windows, the garage under a lean-to of brown tiles shared with 36, "
      "its porch beside that of 40.", "#e2c682", anchor=[22.9667122, 53.8493343], width=6.0, depth=13.8, porch="left", cover_color="#7a3a30")
    T("252118926", "Szałwiowy dom szeregowy, ul. Malinowa 40",
      "a house of the terrace in sage green render with white windows, its porch beside that of 38 under one gable, half sage and "
      "half ochre.", "#aebb98", anchor=[22.9667550, 53.8493823], width=6.1, depth=13.7, porch="right")
    T("252118925", "Bladożółty dom szeregowy, ul. Malinowa 42",
      "the north-eastern end of the terrace in pale yellow render with white windows, its porch at the end, the end wall plain.",
      "#e9e19e", anchor=[22.9667975, 53.8494302], width=6.0, depth=13.7, porch="left", ends=("left",))

    # --- Malinowa 46 (the map has 42), standing alone north-east of the terrace: a narrow house of three storeys in mint green
    # with a steep main gable and a smaller one over the porch bay at its left, an arched porch under it, the garage below
    # under a little roof of green shingle; its south-western side bare white. Frame: t from the left as seen from the street.
    mint = "#8fc9b4"
    blocks = [arch(.3, 2.2, 1.2, 4.0, "#6f9f8e", out=.06), slab(.8, 1.7, -.09, -.06, 1.2, 3.3, BROWN)] + stairs(.6, 1.9, 1.2, 6, "#b0aaa0", d=-.08)
    blocks += [slab(3.0, 5.6, -.05, 0, 0, 2.2, BROWN), slab(2.6, 6.0, -1.0, 0, 2.4, 2.55, "#5a7a4a"),
               dict(shape="tent", rect_m=[2.6, 6.0, -1.0, 0], from_m=2.55, to_m=2.9, plan_m=[[2.6, -1.0], [6.0, -1.0], [6.0, 0], [2.6, 0]],
                    ridge_m=[[2.6, 0], [6.0, 0]], color="#5a7a4a", top="#5a7a4a"),
               slab(0, 2.5, 0, 12.5, 7.4, 9.4, mint, shape="gable", top=ROOF)]
    blocks += pane(4.3, 1.5, 3.3, 4.7, WHITE) + pane(4.3, 1.5, 5.9, 7.2, WHITE) + pane(1.25, .9, 5.9, 7.0, WHITE, 1) + pane(4.3, .8, 8.3, 9.3, WHITE, 1)
    town("252118928", "Miętowy wąski dom z dwoma szczytami, ul. Malinowa 46",
         "a narrow house of three storeys in mint green render standing alone north-east of the terrace: a steep main gable over "
         "the right two thirds and a smaller gable over the porch bay at the left with an arched porch up steps, white windows, a "
         "brown garage door under a little roof of green shingle, the roof of dark brown sheet; the south-western side bare white. "
         "The map numbers it 42; the plate on it says 46. Seen: the front and the south-western side from the street, September "
         "2024; the north-eastern side and the back are guesses.",
         dict(wall=mint, side="#ecebe6", gable=mint, trim=mint, plinth="#8f8a84", roof=ROOF, frame=WHITE, door=BROWN, glass="#4d5a62"),
         eave_m=7.6, plinth_m=.25, anchors=dict(front=[22.9669174, 53.8495305]), storeys=[], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.8, rect_m=[2.5, 7.0, 0, 12.5], color=ROOF),
                                          dict(kind="flat", rect_m=[0, 2.5, 0, 12.5], eave_m=7.4, color=ROOF)], dormers=[]),
         facades=dict(right=dict(openings=[]), left=dict(openings=[dict(at_m=6.0, width_m=1.2, sill_m=3.4, height_m=1.3, frame=WHITE)])),
         chimneys=[dict(t_m=4.7, d_m=7.0, top_m=11.4)], blocks=blocks)

    return out
