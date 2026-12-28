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


def terrace(town, way, name, seen, wall, *, anchor, width, depth, porch, recess=2.7, eave=8.2, ridge=11.7, frame=WHITE, roof=ROOF, trim=None,
            garage="#6a4430", cover="roof", cover_color=None, walls=None, arch_color=None, porch_wall=None, ends=(), end_openings=(),
            gable_window=False, stair_window=True, chimney=True, extra=(), own=None, back=None):
    """One house of the Malinowa terrace. Frame: t from the left as seen from the street, the front of the main bay at d = 0.
    Each house is a main bay standing forward with the garage below and its own steep front gable, and a narrower porch bay
    set back by `recess` with an arched entrance up outside steps. The porch bays of two neighbours stand together under one
    shared gable, each house carrying its half of it (a lean-to rising to the party wall), so that a pair shows three gables;
    behind the gables a roof with its ridge along the street runs over the whole terrace. The heights come from the GUGiK
    surface model of 2025: the main bay ends under a low gable at 9.2 m, the porch bay goes a floor higher and its half
    gable climbs from 9.65 to 11 m, the ridge runs 4.9 m before the back wall. `own` = (eave, top) gives the porch bay of a
    run's end a whole gable; `porch` is the side of the porch bay; `ends` names the sides that are not party walls; `back`
    is the depth of the back wall where the map draws something behind it."""
    from schematy15 import body
    from schematy33 import slope
    pw = 2.4
    p0, p1 = (0.0, pw) if porch == "left" else (width - pw, width)
    m0, m1 = (pw, width) if porch == "left" else (0.0, width - pw)
    mc, pc, r = (m0 + m1) / 2, (p0 + p1) / 2, recess
    party = p0 if porch == "left" else p1                       # the shared gable peaks over this party wall
    far = p1 if porch == "left" else p0
    trim = trim or wall
    porch_wall = porch_wall or wall
    blocks, up, back = [], 2.66, back or depth                   # `up`: where the porch bay stands above its arch
    if own:
        low, top = own
        rise = (top - low) / (pw / 2)
        blocks.append(body([(p0, eave - .3), (p1, eave - .3), (p1, low), (pc, top - .04), (p0, low)], up, 7.9, porch_wall))
        turn = back - 10.4                                      # from here the end wall runs up to the main roof: no eave out of it
        for near, far_d, out in ((up - .4, turn, .12), (turn, 7.9, -.03)):
            lo, hi = (out, .3) if porch == "left" else (.3, out)
            blocks += slope(p0 - lo, pc, near, far_d, low - lo * rise, top, roof, axis="t", over=(0, 0), thick=.1)
            blocks += slope(pc, p1 + hi, near, far_d, top, low - hi * rise, roof, axis="t", over=(0, 0), thick=.1)
    else:
        low, top = 9.65, 11.0
        out = .3 * (top - low) / pw
        section = [(p0, eave - .3), (p1, eave - .3)] + ([(p1, low), (p0, top - .04)] if party == p0 else [(p1, top - .04), (p0, low)])
        blocks.append(body(section, up, 7.9, porch_wall))
        blocks += (slope(p0, p1 + .3, up - .4, 7.9, top, low - out, roof, axis="t", over=(0, 0), thick=.1) if party == p0
                   else slope(p0 - .3, p1, up - .4, 7.9, low - out, top, roof, axis="t", over=(0, 0), thick=.1))
    annexes = [dict(rect_m=[p0 - .3, p1, r - .3, up] if porch == "left" else [p0, p1 + .3, r - .3, up], height_m=4.7)] if r < up else []
    if back < depth:
        annexes.append(dict(rect_m=[-.3, width + .3, back + .05, depth + .3], height_m=5.5))
    blocks.append(slab(m0, m1, 2.9, 3.0, eave - .3, ridge - 3.05, wall))          # behind the shoulders of the front gable, under the edge of the main roof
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
        blocks += pane(pc, .55, 5.0, 5.8, frame, 1, d=up)
    blocks += pane(pc + (.15 if porch == "left" else -.15), .9, 7.0, 8.4, frame, 1, d=up)
    if gable_window:
        blocks += pane(mc, .7, 8.9, 9.7, frame, 1)
    blocks += list(extra)
    facades = {side: dict(openings=list(end_openings)) for side in ends}
    p = dict(eave_m=eave, plinth_m=.25, anchors=dict(front=anchor), storeys=[], front=dict(doors=[], balconies=[]),
             roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="parallel", ridge_m=ridge, eave_m=ridge - 2.9, rect_m=[0, width, back - 10.7, back + .9], color=roof, on_walls=True),
                                              dict(kind="gable", ridge="perpendicular", ridge_m=eave + 1.1, rect_m=[m0, m1, 0, 4.6], color=roof)], dormers=[]),
             blank=[s for s in ("left", "right") if s not in ends], blocks=blocks, chimneys=[dict(t_m=mc, d_m=back - 4.9, top_m=ridge + .7)] if chimney else [], annexes=annexes)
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
      "#e4ad86", anchor=[22.9659505, 53.8484717], width=6.7, depth=13.9, porch="right", own=(9.6, 10.8), ends=("right",), cover_color="#7a3a34",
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
      "sheet, its porch at the end by the drive under a gable of its own.", "#d9dc85", anchor=[22.9661615, 53.8487149], width=6.2, depth=15.5, back=14.0, porch="left", own=(9.6, 10.75), cover_color="#7c7f82")
    T("252118568", "Łososiowy dom szeregowy, ul. Malinowa 18",
      "a house of the terrace in salmon-pink render with white windows, its porch at the end by the drive under a gable of its own, the garage below.",
      "#e7b49c", anchor=[22.9662489, 53.8488081], width=6.3, depth=13.8, porch="right", own=(9.0, 10.3))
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
      anchor=[22.9666692, 53.8492853], width=6.3, depth=13.8, porch="right", own=(9.6, 10.55), ends=("right",), cover_color="#7a3a30")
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

    # --- The twin cubes on the north-western side of Malinowa (September 2024), three storeys over a raised basement under low
    # roofs, from the corner at 3 up to 13. Frames: t from the left as seen from the street.
    seen2 = lambda what: what + " Seen: the front from the street, September 2024; the back is a guess."  # noqa: E731
    C = lambda way, name, what, wall, **k: cube(town, way, name, seen2(what), wall, **k)  # noqa: E731
    brick = "#8f4e3c"
    C("252116200", "Miętowa połowa bliźniaka z balkonami na rogu, ul. Malinowa 3",
      "the south-western half of a twin cube on the corner, in mint green render over a raised basement of red brick: balconies "
      "on dark steel bars across the first floor at the right and across the whole second floor, white windows, a little box with a "
      "window on the low roof; the corner side in the same green with a window on each floor.", "#a9cdb6",
      anchor=[22.9656806, 53.8486615], width=8.0, depth=15.2, eave=8.9, ridge=9.8, party="right", base=(1.5, brick, "brick"),
      windows=[(1.6, 1.0, 2.1, 1.9, 1), (4.4, 1.5, 2.3, 1.4, 2), (1.6, 1.0, 4.9, 1.9, 1), (4.4, 1.5, 5.1, 1.4, 2)],
      balconies=[(4.2, 8.0, 2.0, 1.1, "bars", "#3a3c40"), (.2, 8.0, 4.8, 1.1, "bars", "#3a3c40")],
      blocks=[slab(.8, 2.8, 1.0, 3.2, 8.9, 10.1, "#a9cdb6"), *pane(1.8, 1.0, 9.1, 9.8, WHITE, 2, d=1.0)],
      sides=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=y, height_m=1.3, frame=WHITE) for a in (3.0, 9.0) for y in (2.3, 5.1)])))
    C("252116203", "Żółta połowa bliźniaka z drewnianymi balkonami, ul. Malinowa 5",
      "the north-eastern half of the twin on the corner, in strong yellow render: balconies with balustrades of brown boards across "
      "both upper floors, brown windows and balcony doors, small windows under the low roof; its north-eastern side in the same "
      "yellow with a window on each floor.", "#d8cc5a",
      anchor=[22.9657368, 53.8487249], width=8.0, depth=9.1, eave=8.9, ridge=9.8, party="left", frame=BROWN, base=(1.5, brick, "brick"),
      windows=[(1.4, 1.3, 2.3, 1.4, 2), (4.8, 1.7, 2.1, 2.0, 2), (1.4, 1.3, 5.1, 1.4, 2), (4.8, 1.7, 4.9, 2.0, 2), (1.3, .8, 7.8, .45, 1), (4.6, .8, 7.8, .45, 1)],
      balconies=[(0, 6.5, 2.0, 1.1, "slats", "#5a3a28"), (0, 6.5, 4.8, 1.1, "slats", "#5a3a28")],
      sides=dict(right=dict(openings=[dict(at_m=a, width_m=1.1, sill_m=y, height_m=1.3, frame=BROWN) for a in (3.0,) for y in (2.3, 5.1)])))
    C("252116189", "Dwubarwna połowa bliźniaka na ceglanym cokole, ul. Malinowa 7",
      "the south-western half of a twin cube: the first floor in ochre yellow, the second in pale beige, a raised basement of red-brown "
      "brick with a small window, one wide window of two lights on each floor in brown frames, a low roof with a deep dark brown "
      "fascia.", "#e4dac3", anchor=[22.9658876, 53.8488357], width=8.9, depth=9.9, eave=9.0, ridge=10.0, party="right", frame=BROWN,
      roof="#4a3a34", base=(1.6, "#7a4a3a", "brick"), bands=[(1.6, 4.4, "#d8b06e")],
      windows=[(5.6, 1.0, .6, .6, 2), (5.6, 1.5, 2.3, 1.4, 2), (5.6, 1.5, 5.2, 1.4, 2)], recess=[(0, 2.9, 3.0)],
      sides=dict(left=dict(openings=[dict(at_m=4.0, width_m=1.0, sill_m=y, height_m=1.3, frame=BROWN) for y in (2.3, 5.2)])))
    C("252116194", "Jasnoszara połowa bliźniaka z kutym balkonem, ul. Malinowa 9",
      "the north-eastern half of the twin with 7, in pale grey textured render on a low base of brown brick: a balcony with an ornate "
      "railing of black wrought iron across the first floor under a striped awning, a window of three lights above it, a barred "
      "window below, white frames; outside steps up the north-eastern side to the side door.", "#dcdbd3",
      anchor=[22.9659555, 53.8488969], width=7.3, depth=10.0, eave=9.0, ridge=10.0, party="left", roof="#4a3a34", base=(1.4, "#7a4a3a", "brick"),
      bands=[(4.3, 4.45, "#e8e2cc")],
      windows=[(2.4, 1.3, 2.4, 1.4, 2), (4.6, 1.3, 2.4, 1.4, 2), (3.0, 2.0, 5.2, 1.4, 3)],
      balconies=[(.3, 5.8, 4.4, 1.2, "bars", "#1f1f21")], recess=[(5.8, 7.3, 3.3)],
      blocks=[slab(.3, 5.8, -1.2, 0, 6.9, 7.0, "#cdb48a")] + [slab(2.4 + k * .1 - .01, 2.4 + k * .1 + .01, -.1, -.08, 2.4, 3.8, "#2a2a2a") for k in range(-6, 7, 2)],
      sides=dict(right=dict(openings=[dict(at_m=6.0, width_m=1.0, sill_m=1.5, height_m=2.1, frame=WHITE), dict(at_m=3.0, width_m=1.1, sill_m=5.2, height_m=1.3, frame=WHITE)])))
    C("252116202", "Beżowa połowa bliźniaka z szarymi balkonami, ul. Malinowa 11",
      "the south-western half of a twin cube in greyish beige render over a raised basement faced in red-brown brick, white "
      "windows, balconies with balustrades of dark grey slats at the right of both upper floors meeting those of 13, small windows "
      "under the low roof.", "#d6c9b5", anchor=[22.9660690, 53.8490277], width=8.1, depth=10.2, eave=8.7, ridge=9.6, party="right",
      base=(1.4, "#8a5040", "brick"),
      windows=[(1.6, 1.3, 2.2, 1.4, 2), (5.3, 1.4, 2.2, 1.4, 2), (1.6, 1.3, 4.9, 1.4, 2), (5.3, 1.4, 4.9, 1.4, 2), (1.8, 1.0, 7.6, .4, 1), (5.2, 1.0, 7.6, .4, 1)],
      balconies=[(4.4, 6.2, 2.0, 1.0, "slats", "#4a4c50"), (4.4, 8.1, 4.7, 1.0, "slats", "#4a4c50")], recess=[(0, 3.9, 1.2)])
    C("252116184", "Różowobeżowa połowa bliźniaka ze schodami na piętro, ul. Malinowa 13",
      "the north-eastern half of the twin with 11, in pinkish beige render: a balcony with a balustrade of dark grey slats at the "
      "left of the second floor meeting that of 11, white windows, a low porch block before the basement with a little window, and "
      "outside steps with a black railing up the right to the door of the first floor.", "#e1d2be",
      anchor=[22.9661253, 53.8490918], width=8.0, depth=10.1, eave=8.7, ridge=9.6, party="left", base=(1.3, "#c9b8a2", None),
      windows=[(1.6, 1.9, 2.0, 2.1, 2), (5.6, 1.3, 2.2, 1.4, 2), (1.6, 1.9, 4.8, 2.0, 2), (5.6, 1.3, 4.9, 1.4, 2), (2.0, 1.0, 7.6, .4, 1), (5.6, 1.0, 7.6, .4, 1)],
      balconies=[(0, 3.4, 4.7, 1.0, "slats", "#4a4c50")], recess=[(4.0, 8.0, 1.2)],
      blocks=[slab(.6, 3.9, -1.4, 0, 0, 2.0, "#d9c7b0"), slab(.5, 4.0, -1.5, 0, 2.0, 2.15, "#a8a294"), *pane(2.2, 1.0, .7, 1.4, WHITE, 2, d=-1.4)]
      + [slab(4.3 + k * .5, 4.8 + k * .5, -1.2, -.1, -.3, .3 * (k + 1), "#a8a294") for k in range(7)] + rail(4.3, 7.8, -1.2, 2.1, .9, "#1f1f21", .14))

    # --- Malinowa 15 and 17, a local gem: a twin whose two outer ends rise as steep A-shaped gables, their roofs of dark brown
    # sheet running down to the top of the first floor over loggias and balconies, a flat-roofed block of three storeys between
    # them. 15 is grey-brown over a brown ground floor with brown windows; 17 white with panels of dark grey between its windows
    # on a base of grey stone. Frames: t from the left as seen from the street; the A stands over the outer end of each half.
    def a_frame(way, name, what, wall, gable, *, anchor, width, depth, outer, apex, ridge, roof, frame, lower, rails, blocks, sides=None, flat="#7c7f82"):
        inner = apex + (apex - outer) * (8.2 - 5.4) / (ridge - 5.4)          # where the A's inner slope meets the flat roof
        lo, hi = (min(outer, 2 * apex - outer), max(outer, 2 * apex - outer))
        mid = (inner, width) if outer < apex else (0, inner)
        b = [slab(mid[0], mid[1], -.05, depth, 5.4, 8.2, wall, top=flat), slab(mid[0], mid[1], -.35, depth, 8.2, 8.35, "#4a4c50")]
        k = (ridge - 8.3) / (ridge - 5.4) * (apex - lo) - .15                 # half the width of the A at the height of the flat roof
        b += [dict(shape="panel", rect_m=[apex - k, apex + k, -.32, -.3], from_m=8.3, to_m=ridge - .3, line_m=[[0, -.3], [30, -.3]],
                   outline_m=[[apex - k, 8.3], [apex + k, 8.3], [apex, ridge - .25]], reach_m=[0, .02], color="#3e3530", top="#3e3530")]  # the dark boarded soffit of the A
        b += [slab(lo - .4, hi + .4, -.02, 0, 0, 2.7, lower)] + list(blocks)
        b += [x for t0, t1, level, c in rails for x in balcony(t0, t1, level, .9, "bars", c)]
        p = dict(eave_m=5.4, plinth_m=.3, anchors=dict(front=anchor), storeys=[], front=dict(doors=[], balconies=[]), annexes=[],
                 roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=ridge, rect_m=[lo, hi, 0, depth], color=roof, verge_m=.6)], dormers=[]),
                 blank=["right" if outer < apex else "left"], blocks=b, chimneys=[dict(t_m=(mid[0] + mid[1]) / 2, d_m=depth * .6, top_m=9.2)])
        if sides:
            p["facades"] = sides
        town(way, name, seen2(what), dict(wall=wall, side=wall, gable=gable, trim=wall, plinth="#8f8a84", roof=roof, frame=frame, door=BROWN, glass="#4d5a62"), **p)

    gb = "#a99c8c"
    a_frame("252116197", "Bliźniak z wysokim szczytem w kształcie litery A, ul. Malinowa 15",
            "the south-western half of a twin, a local gem: its outer end rises as a steep A-shaped gable whose roof of dark brown "
            "sheet runs down to the top of the first floor, over a loggia with a dark railing on a post at the corner and a balcony "
            "below it, a dark boarded soffit high in the A; beside it a flat-roofed block of three storeys; grey-brown render over a "
            "brown ground floor, brown windows. One of the two halves of the pair with 17.", gb, gb,
            anchor=[22.9662382, 53.8492211], width=7.9, depth=10.0, outer=-.2, apex=3.0, ridge=11.3, roof="#3e3632", frame=BROWN, lower="#8c705a",
            rails=[(.0, 3.0, 2.9, "#3a3230"), (.0, 3.2, 5.6, "#3a3230")],
            blocks=[slab(-.15, .05, -.9, -.7, 0, 5.5, "#8c705a"), *pane(1.8, 1.3, 1.0, 2.2, BROWN, 2), *pane(5.6, 1.3, 1.0, 2.2, BROWN, 2),
                    *pane(1.8, 1.4, 3.3, 4.6, BROWN, 2), *pane(5.6, 1.6, 3.4, 4.8, BROWN, 2), *pane(1.9, 1.4, 6.1, 7.4, BROWN, 2), *pane(5.6, 1.6, 6.1, 7.4, BROWN, 2)],
            sides=dict(left=dict(openings=[dict(at_m=5.0, width_m=1.0, sill_m=1.0, height_m=1.2, frame=BROWN)])))
    w17, g17 = "#eceae4", "#5d6064"
    a_frame("252116199", "Bliźniak z wysokim szczytem w kształcie litery A i szarymi płycinami, ul. Malinowa 17",
            "the north-eastern half of the twin with 15, its mirror: a steep A-shaped gable of dark brown sheet over its outer end with "
            "a balcony of black ornamental bars in it and one below, a flat-roofed block of three storeys beside it, white render with "
            "panels of dark grey between the white windows, a base faced in grey stone. One of the two halves of the pair with 15.",
            w17, w17, anchor=[22.9662935, 53.8492824], width=7.7, depth=14.6, outer=7.9, apex=4.9, ridge=11.2, roof="#3e3632", frame=WHITE,
            lower=w17, rails=[(4.4, 7.7, 5.6, "#2a2a2c"), (5.6, 7.7, 2.9, "#2a2a2c")],
            blocks=[slab(-.02, 7.72, -.05, 0, 0, 1.6, "#7a7672", pattern="brick"), slab(1.9, 3.7, -.08, -.05, 2.2, 8.0, g17),
                    *pane(2.8, 1.5, 3.0, 4.4, WHITE, 2, d=-.08), *pane(2.8, 1.5, 6.0, 7.3, WHITE, 2, d=-.08), *pane(6.0, 1.5, 6.1, 7.4, WHITE, 2),
                    *pane(6.4, 1.2, 3.2, 4.4, WHITE, 2), slab(5.6, 6.2, -.05, 0, 9.0, 9.4, "#3a3a3a")])

    # --- Malinowa 19 and 21: a twin of two halves with their gables to the street under dark brown sheet with boarded soffits,
    # two little triangular windows high in each gable, balconies with balustrades of brown boards. Frames: t from the left.
    def tri(t, y, w, h, d=0.0):
        return dict(shape="panel", rect_m=[t - w / 2, t + w / 2, d - .04, d], from_m=y, to_m=y + h, line_m=[[0, d], [30, d]],
                    outline_m=[[t - w / 2, y], [t + w / 2, y], [t, y + h]], reach_m=[0, .04], color="#3a3836", top="#3a3836")
    mint19, cream21 = "#93d2c2", "#ede5d2"
    b = [slab(.9, 3.5, -.05, 0, 0, 2.3, BROWN), *pane(6.2, .8, 1.0, 1.8, BROWN, 1), *pane(2.2, 1.7, 2.9, 4.6, BROWN, 2),
         *pane(6.3, 1.2, 3.0, 4.4, BROWN, 2), *pane(2.2, 1.4, 5.7, 7.0, BROWN, 2), *pane(6.0, 1.3, 5.4, 7.4, BROWN, 2),
         tri(2.9, 8.5, 1.1, .7), tri(5.2, 8.5, 1.1, .7, d=.8), slab(-.02, 4.62, -.04, 0, 0, .4, "#8f8a84")]
    b += balcony(.2, 4.4, 2.8, 1.1, "slats", "#5a3a28") + balcony(5.2, 7.0, 5.3, 1.0, "slats", "#5a3a28")
    b = setback(b, 4.6, 8.1, .8)
    town("252116187", "Miętowy dom szczytem do ulicy z trójkątnymi okienkami, ul. Malinowa 19",
         "the south-western half of a twin in mint green render with its gable to the street under dark brown sheet and a boarded "
         "soffit, two little triangular windows high in the gable, brown windows, a balcony with a balustrade of brown boards across "
         "the projecting left part of the first floor and a small one at the second floor, a brown garage door below. Seen: the front "
         "from the street, September 2024; the back is a guess.",
         dict(wall=mint19, side=mint19, gable=mint19, trim=mint19, plinth="#8f8a84", roof="#4a3530", frame=BROWN, door=BROWN, glass="#4d5a62"),
         eave_m=7.9, plinth_m=.4, anchors=dict(front=[22.9664061, 53.8494113]), storeys=[], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.2, rect_m=[0, 8.1, 0, 14.3], color="#4a3530")], dormers=[]),
         blank=["right"], blocks=b, chimneys=[dict(t_m=6.0, d_m=7.0, top_m=11.0)])
    b = [slab(4.4, 6.7, -.05, 0, 0, 2.3, BROWN), slab(3.1, 8.02, -.04, 0, 0, 2.6, "#8a4e3e", pattern="brick"), *pane(1.6, 1.0, 1.0, 1.8, BROWN, 2),
         *pane(1.6, 1.4, 3.0, 4.4, BROWN, 2), *pane(5.6, 1.7, 3.0, 4.5, WHITE, 3), *pane(1.6, 1.5, 5.7, 7.0, BROWN, 2), *pane(5.6, 1.6, 5.7, 7.0, BROWN, 2),
         tri(2.9, 8.5, 1.1, .7, d=.8), tri(5.2, 8.5, 1.1, .7)]
    b += balcony(3.1, 8.0, 2.75, 1.1, "slats", "#5a3a28")
    b = setback(b, 0, 3.1, .8)
    town("252116204", "Kremowy dom szczytem do ulicy z ceglanym parterem, ul. Malinowa 21",
         "the north-eastern half of the twin with 19, in cream render with its gable to the street under dark brown sheet and a "
         "boarded soffit, two little triangular windows high in the gable, brown windows and a white one of three lights, a balcony "
         "with a balustrade of brown boards over the projecting right part whose ground floor is faced in red-brown brick round a brown "
         "garage door; steps up the north-eastern side. Seen: the front from the street, September 2024; the back is a guess.",
         dict(wall=cream21, side=cream21, gable=cream21, trim=cream21, plinth="#8f8a84", roof="#4a3530", frame=BROWN, door=BROWN, glass="#4d5a62"),
         eave_m=7.9, plinth_m=.4, anchors=dict(front=[22.9664622, 53.8494755]), storeys=[], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.3, rect_m=[0, 8.0, 0, 14.3], color="#4a3530")], dormers=[]),
         blank=["left"], blocks=b, chimneys=[dict(t_m=2.0, d_m=7.0, top_m=11.0)])

    # --- Malinowa 23 and 25: a twin of three storeys, each half with a steep gable to the street over its outer end and a lower
    # flat-roofed part between them, the ground floor faced in red-brown stone tiles round brown garage doors, brown windows.
    def twin_gable(way, name, what, wall, *, anchor, width, depth, g0, g1, ridge, party, blocks, recess):
        mid = (g1, width) if g0 < .5 else (0, g0)
        b = setback([slab(-.02, width + .02, -.04, 0, 0, 2.4, "#8a5444", pattern="brick")] + list(blocks), *recess)
        town(way, name, what + " Seen: the front from the street, September 2024, the right part behind a pine; the back is a guess.",
             dict(wall=wall, side=wall, gable=wall, trim=wall, plinth="#8f8a84", roof="#5a3530", frame=BROWN, door=BROWN, glass="#4d5a62"),
             eave_m=8.0, plinth_m=.3, anchors=dict(front=anchor), storeys=[], front=dict(doors=[], balconies=[]),
             roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=ridge, rect_m=[g0, g1, 0, depth], color="#5a3530"),
                                             dict(kind="flat", rect_m=[mid[0], mid[1], 0, depth], eave_m=8.3, color="#6a6a6a")], dormers=[]),
             blank=[party], blocks=b, chimneys=[dict(t_m=(mid[0] + mid[1]) / 2, d_m=depth * .5, top_m=9.4)])

    twin_gable("252116201", "Żółtobeżowa połowa bliźniaka ze stromym szczytem, ul. Malinowa 23",
               "the south-western half of a twin of three storeys in yellowish beige render, a steep gable to the street over its outer "
               "end under red-brown sheet with a small window of three lights high in it, a little balcony with a brown balustrade at "
               "the left corner of each upper floor, brown windows, a ground floor faced in red-brown stone tiles round a brown garage "
               "door; a lower flat-roofed part towards 25.", "#dccb9a", anchor=[22.9665746, 53.8496021], width=8.1, depth=9.7,
               g0=0, g1=5.2, ridge=11.7, party="right", recess=(0, 3.2, 1.4),
               blocks=[slab(1.6, 3.6, -.06, 0, 0, 2.2, BROWN), *pane(3.0, 1.4, 3.2, 4.6, BROWN, 2), *pane(3.0, 1.4, 5.7, 7.0, BROWN, 2),
                       *pane(.8, .8, 3.1, 5.2, BROWN, 1), *pane(.8, .8, 5.6, 7.7, BROWN, 1), *pane(2.6, 1.3, 8.8, 9.4, WHITE, 3),
                       *balcony(-.1, 1.5, 3.1, .8, "slats", "#5a3a28"), *balcony(-.1, 1.5, 5.6, .8, "slats", "#5a3a28")])
    twin_gable("252116205", "Beżowa połowa bliźniaka ze stromym szczytem, ul. Malinowa 25",
               "the north-eastern half of the twin with 23, in greyish beige render, a steep gable to the street over its outer end "
               "under red-brown sheet with a brown window high in it, brown windows, a ground floor faced in red-brown stone tiles round "
               "a brown garage door; the lower flat-roofed part towards 23.", "#d7cab3", anchor=[22.9666343, 53.8496693], width=8.8, depth=11.9,
               g0=3.6, g1=8.8, ridge=11.8, party="left", recess=(4.9, 8.8, 1.3),
               blocks=[slab(1.0, 3.2, -.06, 0, 0, 2.2, BROWN), *pane(1.3, 1.0, 3.2, 4.6, BROWN, 2), *pane(1.3, 1.0, 5.7, 7.0, BROWN, 2),
                       *pane(3.0, .9, 3.2, 4.6, BROWN, 1), *pane(3.0, .9, 5.7, 7.0, BROWN, 1), *pane(6.2, 1.5, 3.2, 4.6, BROWN, 2),
                       *pane(6.2, 1.5, 5.7, 7.0, BROWN, 2), *pane(6.2, 1.2, 8.8, 9.5, BROWN, 2)])

    # --- The larger houses at the northern end of Malinowa (September 2024). Frames: t from the left as seen from the street.
    def shed(t0, t1, d0, d1, low, high, high_at, color, face, front=True):
        """A roof of one slope over a wing, rising to the side `high_at`, with the triangle of wall in front of it."""
        b = [dict(shape="tent", rect_m=[t0, t1, d0, d1], from_m=low, to_m=high, plan_m=[[t0, d0], [t1, d0], [t1, d1], [t0, d1]],
                  ridge_m=[[high_at, d0], [high_at, d1]], color=color, top=color)]
        far = t1 if high_at == t0 else t0
        if front:
            b.append(dict(shape="panel", rect_m=[t0, t1, d0 - .04, d0], from_m=low, to_m=high, line_m=[[0, d0], [30, d0]],
                          outline_m=[[high_at, low], [far, low], [high_at, high]], reach_m=[0, .04], color=face, top=face))
        return b

    grey32, roof32 = "#e3e1db", "#4a4c4e"
    b = [slab(0, 7.9, 0, 9.8, 4.5, 5.7, grey32)]
    b += shed(-.35, 7.9, 0, 9.8, 5.5, 8.3, 7.9, roof32, grey32) + shed(7.9, 15.05, 0, 15.2, 4.3, 7.5, 7.9, roof32, grey32)
    b += [slab(-.35, 7.9, -.4, 0, 5.4, 5.55, "#7a5a40"), slab(7.9, 15.05, -.4, 0, 4.2, 4.35, "#7a5a40")]                       # boarded soffits
    b += [slab(7.9, 14.72, -.04, 0, 0, 1.3, "#9a4a36", pattern="brick"), slab(8.7, 9.6, -.06, 0, 0, 1.2, BROWN)]
    b += [slab(5.2, 5.55, -2.1, -1.75, 0, 3.6, "#9a4a36", pattern="brick"), slab(9.95, 10.3, -2.1, -1.75, 0, 3.6, "#9a4a36", pattern="brick"),
          slab(5.0, 10.5, -2.4, 0, 3.6, 4.6, "#7a5a40", shape="gable", top=roof32)]
    b += [slab(6.2 + .4 * k, 6.6 + .4 * k, -1.4, -.2, -.3, .2 * (k + 1), "#a8a294") for k in range(7)] + [slab(8.9, 9.8, -1.5, 0, 1.3, 1.45, "#a8a294")]
    b += rail(6.2, 9.8, -1.45, 1.45, .95, "#9a9c9e", .5)
    b += pane(2.9, 1.4, .9, 2.2, BROWN) + pane(2.9, 1.4, 3.3, 4.6, BROWN) + pane(6.0, .9, .85, 2.25, BROWN, 1) + pane(6.0, .9, 3.3, 4.6, BROWN, 1)
    b += pane(5.5, .9, 5.9, 6.35, BROWN, 1) + pane(11.3, 1.5, 2.3, 3.5, BROWN) + pane(8.9, .8, 3.7, 4.1, BROWN, 1) + [slab(8.3, 9.2, -.06, 0, 1.45, 3.6, BROWN)]
    town("252119865", "Jasnoszary dom z dachami o jednej połaci, ul. Malinowa 32A",
         "a large house in pale grey render under two roofs of one slope each, of dark grey sheet with brown boarded soffits: the tall "
         "left wing rising to the right, the lower right wing falling away from it, a small window high in the left wing's front; a "
         "porch under a little gable on two piers of red brick, steps up to it with a steel railing, the right wing on a base of red "
         "brick with a basement door, brown windows. Seen: the front from the street, September 2024; the sides and the back are "
         "guesses.",
         dict(wall=grey32, side=grey32, gable=grey32, trim=grey32, plinth="#8f8a84", roof=roof32, frame=BROWN, door=BROWN, glass="#4d5a62"),
         eave_m=4.5, plinth_m=.3, anchors=dict(front=[22.9675293, 53.8500206]), storeys=[], front=dict(doors=[], balconies=[]), annexes=[],
         roof=dict(overhang_m=.1, parts=[dict(kind="flat", rect_m=[0, 14.7, 0, 15.2], eave_m=4.5, color=roof32)], dormers=[]),
         facades=dict(left=dict(openings=[dict(at_m=4.9, width_m=1.2, sill_m=y, height_m=1.3, frame=BROWN) for y in (.9, 3.3)])),
         blocks=b, chimneys=[dict(t_m=7.2, d_m=5.0, top_m=9.1)])

    white50, roof50 = "#e6e5e0", "#7a3a30"
    b = [slab(-3.4, 0, .6, 8.6, 0, 2.6, white50), slab(-3.1, -.3, .55, .6, 0, 2.2, "#7a4a32")]
    b += shed(-3.6, 0, .4, 8.8, 2.5, 3.7, 0, roof50, white50)
    b += [slab(10.0, 11.9, 3.3, 7.1, 2.8, 2.95, "#a8a294")] + [slab(11.75, 11.9, d - .07, d + .07, 0, 2.8, "#3a3c40") for d in (3.4, 7.0)]
    b += rail(10.05, 11.85, 3.35, 2.95, .95, "#3a3c40", .13)
    b += [slab(10.2, 11.7, 7.1 + .3 * k, 7.4 + .3 * k, 2.8 * (9 - k) / 10 - .15, 2.8 * (9 - k) / 10, "#7a7c80") for k in range(9)]
    b += pane(3.2, 1.8, 3.4, 4.8, BROWN, 3) + pane(6.6, 1.0, 3.3, 4.8, BROWN, 1) + pane(8.5, .7, 2.6, 3.8, BROWN, 1)
    b += pane(4.6, 1.0, .9, 2.2, BROWN, 2) + pane(6.6, 1.0, .9, 2.2, BROWN, 2) + pane(3.0, 1.0, 6.4, 6.9, BROWN, 2) + pane(7.0, 1.0, 6.4, 6.9, BROWN, 2)
    b += [slab(2.6, 3.5, -.06, 0, 0, 2.1, BROWN)]
    town("252119870", "Biały dom z garażem i schodami na piętro, ul. Malinowa 50",
         "a house of two storeys in white render under a gable roof of red-brown sheet, brown windows, a wide window of three lights on "
         "the first floor, small windows under the eaves, a brown door; at the left a low garage under a roof of one slope with a brown "
         "door, at the right steel outside steps up to a door of the first floor on a little balcony on posts. The map numbers it 50; "
         "the plate on it says 34. Seen: the front from the street, September 2024; the back is a guess.",
         dict(wall=white50, side=white50, gable=white50, trim=white50, plinth="#8f8a84", roof=roof50, frame=BROWN, door=BROWN, glass="#4d5a62"),
         eave_m=7.0, plinth_m=.3, anchors=dict(front=[22.9677235, 53.8501813]), storeys=[], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=10.0, rect_m=[0, 10.0, 0, 9.3], color=roof50)], dormers=[]),
         facades=dict(right=dict(openings=[dict(at_m=5.2, width_m=1.0, sill_m=2.95, height_m=2.1, frame=BROWN)])),
         blocks=b, chimneys=[dict(t_m=6.4, d_m=4.6, top_m=10.9)])

    grey46, roof46 = "#bdb4a5", "#7a3a30"
    b = [slab(-.02, 9.82, -.04, 0, 0, .5, "#8f8a84"), slab(7.6, 9.6, -.06, 0, 0, 2.2, "#5a3a2a")]
    b += pane(3.9, 1.0, 1.0, 2.2, WHITE) + pane(3.9, 1.0, 3.6, 4.9, WHITE) + pane(3.9, 1.0, 6.3, 7.5, WHITE) + pane(4.9, .8, 8.2, 8.9, WHITE, 1)
    b += [slab(5.9, 6.9, -.06, 0, 2.95, 5.0, BROWN), slab(5.9, 6.9, -.06, 0, 5.65, 7.7, BROWN)]
    b += balcony(5.3, 8.6, 2.95, 1.0, "bars", "#1f1f21") + balcony(5.3, 8.6, 5.65, 1.0, "bars", "#1f1f21")
    town("252119868", "Szarobeżowy dom z dwoma balkonami w szczycie, ul. Malinowa (na mapie 46)",
         "a house of three storeys in grey-beige render under a steep gable roof of red-brown sheet with a tall brick chimney, its gable "
         "towards the street with two balconies on black wrought railings one above the other, white windows, a dark brown garage door "
         "below. Seen: the gable and the north-eastern side over the hedge from up the street, September 2024; the left part of the "
         "front behind trees, the other sides guessed. Its number plate was not seen; the map gives 46, also carried by the plate of "
         "the narrow house next to it.",
         dict(wall=grey46, side=grey46, gable=grey46, trim=grey46, plinth="#8f8a84", roof=roof46, frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
         eave_m=6.4, plinth_m=.3, anchors=dict(front=[22.9671557, 53.8497605]), storeys=[], front=dict(doors=[], balconies=[]),
         roof=dict(overhang_m=.45, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.5, rect_m=[0, 9.8, 0, 10.1], color=roof46)], dormers=[]),
         facades=dict(left=dict(openings=[dict(at_m=8.6, width_m=1.0, sill_m=y, height_m=1.3, frame=WHITE) for y in (1.0, 3.6)])),
         blocks=b, chimneys=[dict(t_m=4.9, d_m=2.0, top_m=11.8, size_m=[.7, .7])])

    # --- Agrestowa (July 2012, the newest Street View of this street). Frames: t from the left as seen from the street.
    AG = view("ulica Agrestowa", "2012-07")
    towna, _ = writers(out, DATES, AG, "Street front read off Street View of July 2012, the newest there is")
    old = " Seen: the front from the street, July 2012 (the newest panorama here); the back is a guess."
    beige1 = "#e2cb8e"
    towna("252117688", "Żółtobeżowy dom ze stromym szczytem i niższą przybudówką, ul. Agrestowa 1",
          "a house of one storey and a tall attic in yellowish beige render, its steep gable to the street under red-brown tiles with two "
          "white windows of two lights in it and a chimney, a lower front part under a hipped roof of the same tiles across the whole "
          "front." + old + " The lower part stands behind a row of thujas.",
          dict(wall=beige1, side=beige1, gable=beige1, trim=beige1, plinth="#8f8a84", roof="#8a3e30", frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=4.9, plinth_m=.4, anchors=dict(front=[22.9669412, 53.8500047]),
          storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.3, bays_t_m=[3.6, 8.4])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.1, rect_m=[0, 10.4, 3.1, 13.6], color="#8a3e30",
                                               gable_windows=dict(count=2, width_m=1.2, height_m=1.2, sill_m=5.4)),
                                          dict(kind="hip", ridge="parallel", ridge_m=4.0, eave_m=2.9, rect_m=[2.2, 9.7, 0, 3.1], color="#8a3e30")], dormers=[]),
          chimneys=[dict(t_m=3.2, d_m=8.0, top_m=9.6)])
    cream3, shut = "#efe6c8", "#3f3a38"
    b = [slab(-.02, 8.42, -.04, 0, 0, 2.3, "#8a4a3a", pattern="brick")]
    for t, y in ((3.3, 3.0), (6.2, 3.0), (6.2, .8), (3.3, 5.5), (6.2, 5.5)):
        d = 1.2 if t < 4.2 else 0
        b += pane(t, 1.2, y, y + 1.3, BROWN, 2, d=d) + [slab(x, x + .55, d - .08, d - .05, y, y + 1.3, shut) for x in (t - 1.17, t + .62)]
    b += pane(4.75, .7, 7.7, 8.3, BROWN, 1)
    b += [slab(.0, 4.2, -1.0, 1.2, 2.6, 2.75, "#7a5a40")] + slats(.05, 4.15, -.97, 2.75, .9, "#7a5a40") + [slab(t - .09, t + .09, -1.0, -.82, 0, 2.6, "#f1efe8") for t in (.2, 4.0)]
    towna("252118563", "Kremowy dom z ciemnymi okiennicami i drewnianym balkonem, ul. Agrestowa 3",
          "a house of one storey and a tall attic in cream render over a ground floor of red-brown brick, its steep gable to the street "
          "under red-brown sheet with a dormer and a brick chimney, brown windows with dark shutters, a balcony of brown boards with "
          "boxes of flowers on two white posts before the recessed left part, outside steps up the right side." + old,
          dict(wall=cream3, side=cream3, gable=cream3, trim=cream3, plinth="#8f8a84", roof="#8a3a2e", frame=BROWN, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          eave_m=5.2, plinth_m=.3, anchors=dict(front=[22.9666215, 53.8501068]), storeys=[], front=dict(doors=[dict(t_m=2.0, width_m=1.0, height_m=2.1, steps=0)], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.7, rect_m=[0, 9.6, 0, 9.5], color="#8a3a2e")], dormers=[]),
          facades=dict(right=dict(openings=[dict(at_m=4.0, width_m=1.0, sill_m=2.4, height_m=2.1, frame=BROWN)])),
          blocks=b, chimneys=[dict(t_m=6.4, d_m=4.5, top_m=10.4, size_m=[.8, .6])])
    cream5 = "#e6d9b2"
    b = [slab(-.02, 8.12, -.04, 0, 0, .7, "#8a4a3a", pattern="brick"), slab(5.2, 7.5, -.06, 0, 0, 2.2, BROWN)]
    b += pane(2.0, 1.3, 2.9, 4.2, BROWN, 2, d=1.1) + pane(2.0, 1.3, 5.4, 6.7, BROWN, 2, d=1.1) + pane(4.0, .7, 8.1, 8.8, BROWN, 1)
    b += [slab(5.6, 6.6, -.06, 0, 2.75, 4.85, BROWN), slab(5.6, 6.6, -.06, 0, 5.45, 7.5, BROWN)] + pane(7.3, .8, 3.0, 4.3, BROWN, 1) + pane(7.3, .8, 5.6, 6.9, BROWN, 1)
    b += balcony(4.6, 8.1, 2.75, 1.0, "bars", "#1f1f21") + balcony(4.6, 8.1, 5.45, 1.0, "bars", "#1f1f21")
    towna("252118571", "Kremowy dom szczytem do ulicy z dwoma balkonami, ul. Agrestowa 5",
          "a house of two storeys and an attic in pale cream render, its gable to the street under dark brown sheet, brown windows, "
          "balconies on black railings one above the other over a brown garage door at the right, a small window high in the gable, a "
          "low base of brick." + old,
          dict(wall=cream5, side=cream5, gable=cream5, trim=cream5, plinth="#8f8a84", roof="#5a3a30", frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=7.4, plinth_m=.3, anchors=dict(front=[22.9663446, 53.8501845]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.1, rect_m=[0, 8.1, 0, 10.8], color="#5a3a30")], dormers=[]),
          blocks=b, chimneys=[dict(t_m=2.0, d_m=6.0, top_m=11.8)])
    white2, tile2 = "#efede6", "#9a4a36"
    b = [slab(4.6, 6.8, -.06, 0, 0, 2.2, "#5a3a2a")] + pane(4.6, 1.3, 3.3, 4.6, WHITE) + pane(7.0, 1.3, 3.3, 4.6, WHITE) + pane(4.6, 1.3, 6.0, 7.3, WHITE) + pane(7.0, 1.3, 6.0, 7.3, WHITE)
    b += [x for x in balcony(8.4, 12.7, 7.2, 1.2, "bars", "#1f1f21")] + pane(10.4, 1.5, 3.4, 4.7, WHITE, 2, d=2.1)
    b = [dict(x, rect_m=[x["rect_m"][0], x["rect_m"][1], x["rect_m"][2] + 2.1, x["rect_m"][3] + 2.1]) if x["rect_m"][0] >= 8.3 and x["from_m"] > 7 else x for x in b]
    towna("252117690", "Biały dom pod czerwoną dachówką z tarasem na skrzydle, ul. Agrestowa 2",
          "a house of three storeys in white render under roofs of red-brown tiles on the corner of Malinowa: a gabled front part "
          "towards the street with two white windows on each floor, a lower right wing under a hipped roof with a terrace on a black "
          "railing on top, a dark garage door below." + old + " Much of it stands behind thujas.",
          dict(wall=white2, side=white2, gable=white2, trim=white2, plinth="#8f8a84", roof=tile2, frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=8.6, plinth_m=.3, anchors=dict(front=[22.9671635, 53.8501605]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.3, rect_m=[3.4, 8.2, 0, 12.6], color=tile2),
                                          dict(kind="hip", ridge="parallel", ridge_m=9.6, rect_m=[0, 3.4, 2.1, 12.6], color=tile2),
                                          dict(kind="flat", rect_m=[8.2, 12.7, 2.1, 11.0], eave_m=7.1, color="#9a968e")], dormers=[]),
          blocks=b, chimneys=[dict(t_m=5.8, d_m=7.0, top_m=12.0)])
    pink4, beam = "#efbcb2", "#5a3a2a"
    b = pane(2.6, 1.1, .9, 2.1, WHITE, 2) + pane(6.4, 1.2, .9, 2.2, WHITE, 2) + pane(6.4, 1.2, 3.6, 4.9, WHITE, 2) + pane(6.4, 1.1, 6.2, 7.4, WHITE, 2)
    b += pane(5.6, 1.0, 8.6, 9.5, WHITE, 2) + [slab(2.2, 3.3, -.06, 0, 3.05, 5.1, WHITE), slab(2.2, 3.3, -.06, 0, 5.7, 7.7, WHITE)]
    b += balcony(.9, 4.4, 3.05, 1.0, "bars", "#1f1f21") + balcony(1.2, 4.4, 5.7, 1.0, "bars", "#1f1f21")
    b += [arch(8.6, 10.4, 0, 3.1, "#f1efe8", out=.08), arch(8.85, 10.15, 0, 2.85, "#7a6a5e", d=-.08, out=.02)]
    k = 7.2 / 5.25                                                           # the rise of the roof per metre across
    b += [slab(1.8, 8.7, -.12, -.06, 8.3, 8.5, beam), slab(5.15, 5.35, -.12, -.06, 8.5, 10.9, beam)]
    b += [dict(shape="panel", rect_m=[a, c, -.13, -.06], from_m=y0, to_m=y1, line_m=[[0, -.06], [30, -.06]], outline_m=o, reach_m=[0, .07], color=beam, top=beam)
          for a, c, y0, y1, o in ((3.0, 5.2, 8.5, 10.6, [[3.0, 8.5], [3.3, 8.5], [5.2, 10.4], [5.2, 10.65]]),
                                  (5.3, 7.5, 8.5, 10.6, [[7.2, 8.5], [7.5, 8.5], [5.3, 10.65], [5.3, 10.4]]))]
    towna("252118562", "Różowy dom z drewnianą kratownicą w szczycie, ul. Agrestowa 4",
          "a house under a tall steep roof of brown sheet coming down to the ground floor at the sides, in pink render with white trim: "
          "the gable to the street dressed with dark boards, a tie beam with a king post and two braces high up, two balconies on black "
          "ornamental railings at the left one above the other, white windows, a white arch at the right of the ground floor." + old,
          dict(wall=pink4, side=pink4, gable=pink4, trim=WHITE, plinth="#8f8a84", roof="#6a3a30", frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=4.1, plinth_m=.3, anchors=dict(front=[22.9667543, 53.8502517]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.6, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.3, rect_m=[0, 10.5, 0, 11.0], color="#6a3a30")], dormers=[]),
          blocks=b, chimneys=[dict(t_m=7.5, d_m=6.0, top_m=11.6)])
    side6, face6 = "#c6d0d8", "#e7eaeb"
    b = pane(1.6, 1.3, 3.2, 4.5, BROWN, 2) + pane(3.4, 1.0, 3.3, 4.5, BROWN, 2) + pane(1.6, 1.3, 5.9, 7.1, BROWN, 2) + pane(3.4, 1.0, 5.9, 7.1, BROWN, 2) + pane(2.4, .8, 8.6, 9.3, BROWN, 1)
    b += balcony(1.7, 4.1, 2.95, .9, "bars", "#8a9096") + balcony(1.2, 6.5, 5.65, 1.0, "bars", "#8a9096")
    b += [slab(1.2, 4.2, -1.5, 0, 0, 2.5, "#5d6a72"), slab(1.1, 4.3, -1.6, 0, 2.5, 2.65, "#4a4446")] + [slab(t - .05, t + .05, -1.52, -1.48, 0, 2.5, "#e7eaeb") for t in (1.2, 2.2, 3.2, 4.2)]
    b += [slab(5.2, 6.2, 1.44, 1.5, 1.0, 3.1, BROWN)] + stairs(5.0, 6.4, 1.0, 5, "#a8a294", d=1.5)
    towna("252118567", "Dom w jasnym sidingu z balkonami i oranżerią, ul. Agrestowa 6",
          "a house of two storeys and an attic clad in pale grey-blue horizontal siding, its steep gable to the street, brown windows, "
          "balconies on grey steel railings at the first floor and across the second, a little glazed porch under a dark roof before "
          "the ground floor, steps up to the door at the right." + old,
          dict(wall=face6, side=side6, gable=face6, trim=WHITE, plinth="#8f8a84", roof="#5a4a44", frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=7.8, plinth_m=.3, walls="timber", anchors=dict(front=[22.9665813, 53.8503387]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=10.5, rect_m=[0, 8.0, 0, 10.1], color="#5a4a44")], dormers=[]),
          blocks=b, chimneys=[dict(t_m=4.0, d_m=6.0, top_m=11.2)])
    wood8 = "#6a4a3a"
    b = [slab(.3, 8.5, -.05, 0, .1, 1.6, "#a07a50"), slab(.3, 8.5, -.06, 0, 1.6, 1.9, "#8a6a48")] + [slab(t - .08, t + .08, -.1, 0, 0, 2.4, wood8) for t in (.1, 2.9, 5.8, 8.7)]
    towna("440236912", "Drewutnia pod czerwoną blachą, ul. Agrestowa 8",
          "a garden shed of dark boards under a gable roof of red-brown sheet, open to the street side with firewood stacked under it "
          "between timber posts. Seen from the street over the fence, July 2012; the back is a guess.",
          dict(wall=wood8, side=wood8, gable=wood8, trim=wood8, plinth="#8f8a84", roof="#8a3e30", frame=wood8, door=wood8, glass="#4d5a62"),
          eave_m=2.5, plinth_m=.1, walls="timber_upright", anchors=dict(front=[22.9666137, 53.8505924]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, # nearly one slope: the ridge lies a metre behind the front
                    parts=[dict(kind="gable", ridge="parallel", ridge_m=3.45, eave_m=2.67, rect_m=[0, 8.8, -4.6, 6.6], on_walls=True, color="#8a3e30")], dormers=[]),
          blank=["left", "right", "back"], blocks=b, chimneys=[])
    pink10 = "#eacdbd"
    b = [slab(-.02, 7.52, -.04, 0, 0, 2.6, "#cfc6b0", pattern="brick"), slab(1.0, 3.4, -.06, 0, 0, 2.2, BROWN)]
    b += pane(2.0, 1.2, 3.2, 4.5, BROWN, 2) + pane(4.6, 1.2, 3.2, 4.5, BROWN, 2) + pane(2.0, 1.0, 5.8, 7.6, BROWN, 2) + pane(4.6, 1.2, 5.9, 7.2, BROWN, 2) + pane(3.6, .8, 8.6, 9.3, BROWN, 1)
    b += balcony(.6, 5.4, 3.0, 1.0, "bars", "#e6e4de") + balcony(.6, 3.0, 5.7, .9, "bars", "#e6e4de")
    b += [slab(.6 + .4 * k, .95 + .4 * k, -1.08, -.95, 3.0, 3.25, "#c0445a") for k in range(12)]           # boxes of red flowers on the railing
    towna("252118561", "Różowobeżowy dom ze stromym szczytem i balkonami w kwiatach, ul. Agrestowa 10",
          "the north-eastern half of a twin in pinkish beige render, its steep gable to the street under brown sheet, brown windows, "
          "balconies on pale railings with boxes of red flowers on the first and second floors, a ground floor faced in pale stone "
          "round a brown garage door, steps under a little pergola at the right." + old,
          dict(wall=pink10, side=pink10, gable=pink10, trim=pink10, plinth="#8f8a84", roof="#7a3e30", frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=7.0, plinth_m=.3, anchors=dict(front=[22.9662505, 53.8504564]), storeys=[], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=11.3, rect_m=[0, 9.0, 0, 10.1], color="#7a3e30")], dormers=[]),
          blank=["left"], blocks=b, chimneys=[dict(t_m=4.5, d_m=6.0, top_m=12.0)])
    cube(towna, "252118573", "Beżowa połowa bliźniaka z balkonami w kwiatach, ul. Agrestowa 12",
         "the south-western half of the twin with 10, a cube of three storeys in greyish beige render under a low dark roof, brown "
         "windows, a row of small windows under the eaves, balconies on white railings across the middle of the first and second "
         "floors, those of the first floor hung with boxes of pink flowers, a ground floor faced in pale stone." + old,
         "#d9d0c1", anchor=[22.9661201, 53.8505021], width=11.3, depth=11.3, eave=9.6, ridge=10.6, party="right", frame=BROWN,
         base=(2.8, "#cfc6b0", "brick"),
         windows=[(3.2, 1.6, 3.3, 1.4, 2), (7.6, 1.2, 3.2, 2.1, 1), (3.2, 1.6, 6.0, 1.4, 2), (7.6, 1.2, 6.0, 2.1, 1), (5.0, 1.8, 1.0, 1.2, 2),
                  (4.6, 1.6, 8.5, .5, 2), (8.2, 1.6, 8.5, .5, 2)],
         balconies=[(6.0, 11.3, 3.1, 1.1, "bars", "#e6e4de"), (6.0, 11.3, 5.8, 1.1, "bars", "#e6e4de")],
         blocks=[slab(6.0 + .4 * k, 6.35 + .4 * k, -1.18, -1.05, 3.1, 3.35, "#d0508a") for k in range(13)])
    # --- Borki (October 2023 and August 2024): the houses not drawn yet in borki.py that can be seen from the street; 11 and 13
    # are blurred in every panorama and stay on the generic recipe, 1, 1a, 2, 3a, 14, 20 and 20a stand behind other houses.
    BO = view("ulica Borki", "2023-10 and 2024-08")
    townb, _ = writers(out, DATES, BO, "Street front read off Street View")
    brick17 = "#9a4c3a"
    townb("247162199", "Ceglany dom pod rdzawą blachą falistą, ul. Borki 17",
          "an old house of one storey in bare red brick, its long side to the street, under a gable roof of grey corrugated sheet "
          "streaked with rust, a brick chimney, white windows of four lights; the southern end rendered in yellow. Seen: the street "
          "side and the southern end at a slant from the street, October 2023, half behind a pine; the back is a guess.",
          dict(wall=brick17, side=brick17, gable=brick17, trim=brick17, plinth="#6a4a40", roof="#8a8c8a", frame=WHITE, door=BROWN, glass="#4d5a62", chimney="#8a4a3a"),
          walls="brick", eave_m=3.6, plinth_m=.4, anchors=dict(front=[22.9700881, 53.8521534]),
          storeys=[dict(sill_m=.9, height_m=1.3, width_m=1.3, bays_t_m=[2.4, 5.6, 8.8])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="parallel", ridge_m=7.1, rect_m=[0, 11.0, 0, 9.0], color="#8a8c8a")], dormers=[]),
          facades=dict(left=dict(color="#d9b86a", openings=[dict(at_m=4.5, width_m=1.1, sill_m=.9, height_m=1.3, frame=WHITE)])),
          blocks=[], chimneys=[dict(t_m=6.0, d_m=4.0, top_m=8.0)])
    white15 = "#e8e6df"
    townb("247162225", "Niski biały dom pod szarą blachą falistą, ul. Borki 15",
          "a low house of one storey in white render under a gable roof of grey corrugated sheet with a chimney, its gable end with a "
          "door towards the street, a dark timber barn beside it; its north-eastern long side plain white with a brown plank door and "
          "a green door near its north-western end. Seen: from the street over the garden, October 2023; the north-eastern side "
          "checked again from Borki, October 2023 (round nine); the south-western side and the back are guesses.",
          dict(wall=white15, side=white15, gable=white15, trim=white15, plinth="#8f8a84", roof="#8c8f90", frame=WHITE, door="#5a4a3a", glass="#4d5a62"),
          eave_m=2.9, plinth_m=.3, anchors=dict(front=[22.9698736, 53.8519562]),
          storeys=[dict(sill_m=.9, height_m=1.1, width_m=1.0, bays_t_m=[1.6])], front=dict(doors=[dict(t_m=4.6, width_m=.9, height_m=2.0, steps=1)], balconies=[]),
          roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=4.6, rect_m=[0, 6.7, 0, 12.2], color="#8c8f90")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=.9, height_m=1.1, frame=WHITE) for a in (3.0, 8.0)]),
                       right=dict(openings=[], doors=[dict(t_m=9.0, width_m=.9, height_m=1.9, steps=0, color="#5a3a2a"),
                                                      dict(t_m=11.2, width_m=.9, height_m=1.9, steps=0, color="#4f8a5a")])),
          blocks=[], chimneys=[dict(t_m=3.4, d_m=6.0, top_m=5.6)])
    coral = "#e6a495"
    townb("247162211", "Koralowy dom pod ciemnoszarym dachem, ul. Borki 22",
          "a house of two storeys in coral pink render under a dark grey roof with a lower lean-to at the left, its gable towards the "
          "street with brown windows. Seen: down the drive from the street, August 2024, the ground floor behind thujas; the other "
          "sides are guesses.",
          dict(wall=coral, side=coral, gable=coral, trim=coral, plinth="#8f8a84", roof="#4a4c50", frame=BROWN, door=BROWN, glass="#4d5a62"),
          eave_m=6.6, plinth_m=.4, anchors=dict(front=[22.9708307, 53.8531185]),
          storeys=[dict(sill_m=1.0, height_m=1.4, width_m=1.3, bays_t_m=[3.0, 6.8]), dict(sill_m=3.8, height_m=1.4, width_m=1.4, bays_t_m=[4.85]),
                   dict(sill_m=6.8, height_m=1.0, width_m=1.0, bays_t_m=[4.85])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.5, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=9.1, rect_m=[0, 9.7, 0, 9.2], color="#4a4c50")], dormers=[]),
          blocks=[], chimneys=[dict(t_m=7.0, d_m=5.0, top_m=10.0)])
    grey24 = "#d6d0c4"
    townb("247162235", "Szarobeżowy dom pod czerwonym dachem czterospadowym, ul. Borki 24",
          "a house of two storeys in greyish beige render under a hipped roof of red-brown sheet, white windows, a balcony on a dark "
          "railing at the first floor. Seen: over the log cottage and the yard from the street, August 2024; the other sides are "
          "guesses.",
          dict(wall=grey24, side=grey24, gable=grey24, trim=grey24, plinth="#8f8a84", roof="#8a3e32", frame=WHITE, door=BROWN, glass="#4d5a62"),
          eave_m=6.4, plinth_m=.5, anchors=dict(front=[22.9705788, 53.8532302]),
          storeys=[dict(sill_m=1.0, height_m=1.4, width_m=1.3, bays_t_m=[2.5, 6.6, 10.8]), dict(sill_m=3.9, height_m=1.4, width_m=1.3, bays_t_m=[2.5, 6.6]),
                   dict(sill_m=3.6, height_m=2.1, width_m=1.0, bays_t_m=[10.8])],
          front=dict(doors=[], balconies=[dict(t_m=10.8, width_m=3.0, level_m=3.5, depth_m=1.0)]),
          roof=dict(overhang_m=.5, parts=[dict(kind="hip", ridge="parallel", ridge_m=9.6, rect_m=[0, 13.3, 0, 10.6], color="#8a3e32")], dormers=[]),
          blocks=[], chimneys=[dict(t_m=6.6, d_m=5.3, top_m=10.4)])

    # --- Kręta (Street View July 2012, the only pass along this stretch): 17 and 19. 17a is a narrow shed far back in the plot and
    # 9A was only seen at a slant from the corner; both wait.
    KR = view("ulica Kręta", "2012-07")
    townk, _ = writers(out, DATES, KR, "Street front read off Street View")
    blocks17 = "#d9d7d0"
    townk("247161239", "Dom z szarych pustaków szczytem do ulicy, ul. Kręta 17",
          "a house of one storey with an attic, its gable to the street, built of bare grey silicate blocks never rendered, a brown "
          "garage door in the ground floor of the gable and a brown window of two lights in the attic above, a brown roof. Seen: the "
          "gable and the left side at a slant from the street, July 2012, behind the drive; the far side and the back are guesses.",
          dict(wall=blocks17, side=blocks17, gable=blocks17, trim=blocks17, plinth="#a8a49c", roof="#6e4a3c", frame=BROWN, door="#7a3a30", glass="#4d5a62"),
          walls="brick", eave_m=3.6, plinth_m=.3, anchors=dict(front=[22.9687700, 53.8519304]),
          storeys=[dict(sill_m=4.2, height_m=1.2, width_m=1.2, bays_t_m=[4.2])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.4, parts=[dict(kind="gable", ridge="perpendicular", ridge_m=6.8, rect_m=[0, 8.4, 0, 15.2], color="#6e4a3c")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=a, width_m=1.2, sill_m=1.0, height_m=1.3, frame=BROWN) for a in (5.0, 10.0)])),
          blocks=[slab(2.4, 5.0, -.05, 0, 0, 2.3, "#7a3a30")] + [slab(2.4, 5.0, -.07, -.05, y, y + .03, "#5a2a22") for y in (.6, 1.2, 1.8)],
          chimneys=[dict(t_m=5.4, d_m=9.0, top_m=7.8)])
    red19 = "#9a3a30"
    townk("247161243", "Czerwony dom z desek pod eternitem, ul. Kręta 19",
          "an old timber house of one storey boarded horizontally and painted dark red, on a grey plinth, under a gable roof of grey "
          "corrugated asbestos sheet with a brick chimney, its gable to the east; white windows of three lights with a high transom, a "
          "garden lattice before it. Seen: the street side and the eastern gable from the street, July 2012; the rear wing is a guess.",
          dict(wall=red19, side=red19, gable=red19, trim=red19, plinth="#a8a49c", roof="#9a9890", frame=WHITE, door="#6a2a24", glass="#4d5a62", chimney="#8a4a3a"),
          walls="timber", eave_m=3.3, plinth_m=.7, anchors=dict(front=[22.9691838, 53.8519660]),
          storeys=[dict(sill_m=1.4, height_m=1.4, width_m=1.1, bays_t_m=[1.8, 5.0])], front=dict(doors=[], balconies=[]),
          roof=dict(overhang_m=.35, parts=[dict(kind="gable", ridge="parallel", ridge_m=5.7, rect_m=[0, 7.0, 0, 8.1], color="#9a9890"),
                                          dict(kind="gable", ridge="perpendicular", ridge_m=5.0, rect_m=[5.3, 10.7, 2.9, 10.8], color="#9a9890")], dormers=[]),
          facades=dict(left=dict(openings=[dict(at_m=4.0, width_m=1.0, sill_m=1.4, height_m=1.3, frame=WHITE)]),
                       right=dict(openings=[dict(at_m=a, width_m=1.0, sill_m=1.4, height_m=1.3, frame=WHITE) for a in (4.6, 8.0)])),
          blocks=[], chimneys=[dict(t_m=3.5, d_m=4.0, top_m=6.6)])
    return out
