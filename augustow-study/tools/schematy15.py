"""Buildings that took their look from the generic recipe, read off Street View (round fifteen): the estate of the nineteen-eighties
south of Storczykowa, that is Bluszczowa, Pełnikowa, Liliowa and Kalinowa. Most of its houses are halves of pairs built to a few
designs, and each design is written here once: the "envelope" (a plain bay of three storeys by the party wall and a wing under a tall
lopsided gable with loggias), the wing under a long front slope, and the plain cube. Every house was looked at and carries its own
colours, windows, balustrades, stairs, garages and fence. The plans from the map, the eaves, ridges and slopes of the gables from the
GUGiK surface model; places along the fronts were read off the panoramas from the camera's own position, scaled by the mapped corners.
Walls that were not seen are guessed and say so. Decoration stands at least a centimetre off the wall behind it.

A half of a pair is written as if its party wall stood on the left (t = 0) and mirrored where it stands on the right."""
from market import dates as _dates
from market import foliage, rail, writers
from schematy8 import WHITE, arch, pane, slab, view
from schematy11 import on, window_on
from schematy12 import bare, colors, flat, gate, sheet, unlined, wedge
from schematy13 import face, posts
from schematy14 import gable, holes

ENVELOPE = "half of a pair with a tall lopsided gable over loggias, a design of the estate repeated along these streets"
SLOPE = "half of a pair with a wing under a long front slope, a design of the estate"
CUBE = "half of a plain pair of three storeys"
DATES = {
    "439564924": (1980, 1995, "white bungalow with a steep roof on the corner"),
    "439564881": (1978, 1990, CUBE),
    "439564847": (1978, 1990, CUBE),
    "439564873": (1980, 1992, ENVELOPE),
    "439564838": (1980, 1992, ENVELOPE),
    "439564868": (1980, 1992, ENVELOPE),
    "439564831": (1980, 1992, ENVELOPE),
    "439564925": (1982, 1998, "house with a broad front gable over a loggia, renewed later"),
    "439564955": (1982, 1996, "tall house under a wide gable at the end of a row"),
    "439564814": (1980, 1992, SLOPE),
    "439564848": (1980, 1992, SLOPE),
    "440050030": (1980, 1992, SLOPE),
    "440050226": (1980, 1992, SLOPE),
    "440050106": (1978, 1990, CUBE),
    "440049983": (1978, 1990, CUBE),
    "440049860": (1980, 1992, ENVELOPE),
    "440049831": (1980, 1992, ENVELOPE),
    "440050130": (1980, 1994, "house on the corner under two unequal slopes that do not meet"),
    "440050175": (1980, 1992, "modernist house with steel fins and glazed boxes standing out of the front"),
    "440049969": (1980, 1992, SLOPE + ", with an open carport under it"),
    "440050058": (1980, 1992, SLOPE + ", with a red loggia"),
    "440049712": (1982, 1994, SLOPE),
    "440050181": (1982, 1994, SLOPE),
    "440050010": (1980, 1992, "half of a pair under two front gables"),
    "440049584": (1980, 1992, "half of a pair under two front gables"),
    "440049629": (1992, 2005, "half of a cream pair with little front gables"),
    "440049627": (1992, 2005, "half of a cream pair with little front gables"),
    "440050028": (1982, 1996, "half of a low pair with a porch between the two"),
    "440050089": (1982, 1996, "half of a low pair with a porch between the two, insulated later"),
    "440050174": (1982, 1996, "house that was to be half of a pair, insulated later"),
    "440049903": (1982, 1996, "half of a pair under a deep sloping roof with a veranda"),
    "440049961": (1982, 1996, "half of a pair under a deep sloping roof with a veranda"),
    "440050053": (1980, 1992, ENVELOPE),
    "440050004": (1980, 1992, ENVELOPE),
    "440050188": (1980, 1992, ENVELOPE),
    "439564829": (1978, 1992, "low house behind spruces with a raised right half"),
    "439564866": (1980, 1992, ENVELOPE),
    "439564735": (1980, 2000, ENVELOPE + "; never rendered"),
    "439564882": (1980, 1992, SLOPE),
    "439564807": (1980, 1992, SLOPE),
    "439564784": (1980, 1992, ENVELOPE),
    "439564693": (1980, 1992, ENVELOPE),
    "439564947": (1985, 2000, "house of two bays standing alone, renewed later"),
    "439564760": (1985, 2000, "half of a pair in pale brick under a green hipped roof"),
    "439564830": (1985, 2000, "half of a pair in pale brick under a green hipped roof"),
    "439564867": (1980, 1992, "half of a pair of three storeys with a framed loggia"),
    "439564744": (1980, 1992, "half of a pair of three storeys with loggias over arches"),
    "439564837": (1980, 1994, "half of a low pair with a shared porch roof"),
    "439564840": (1980, 1994, "half of a low pair with a shared porch roof"),
    "439564893": (1980, 1994, "house under one wide gable with a small arch at its side"),
    "1192609979": (2016, 2023, "new plain house with a steep gable and no eaves"),
    "439564876": (1980, 1994, ENVELOPE),
    "439564834": (1980, 1994, ENVELOPE + ", built a storey lower"),
    "440050121": (1982, 1996, "half of a pair of two storeys over a cellar"),
    "440050115": (1982, 1996, "half of a pair of two storeys over a cellar, renewed later"),
    "439564790": (1978, 1992, "half of a plain pair of two storeys over a cellar"),
    "439564818": (1978, 1992, "half of a plain pair of two storeys over a cellar"),
    "439564778": (1980, 1996, "cream house with a front gable"),
    "439564732": (1985, 2000, "green house with a steep front gable and a balcony across it"),
    "439564722": (1990, 2008, "villa with a gabled porch on brick piers and a curved bay"),
    "439564928": (1998, 2012, "bungalow under a red roof with columns before the garage"),
    "439564934": (1980, 1994, "house of two bays with a balcony across the front, renewed later"),
    "439564863": (1980, 1996, "house under a wide front gable with a corner loggia"),
    "439564940": (1980, 1994, "house under a wide front gable, one half painted bright green"),
    "439564910": (1980, 1994, "house under a wide front gable, later faced with white siding"),
    "440050144": (1980, 1994, "house under a wide front gable in rough render"),
    "440050178": (1975, 1995, "timber house with a lopsided gable and a boarded loggia"),
    "439564948": (1980, 1992, ENVELOPE),
    "439564916": (1980, 1992, ENVELOPE),
}

SLAB, GREY, GLASS = "#a8a296", "#8a8682", "#4d5a62"
CREAMB, REDB, ORANGEB = "#cfc6b4", "#a4553f", "#b9824f"                      # piers of the fences: cream, red and orange brick


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


FIELD = ("#8d7362", "#7a5648", "#a08872", "#6d5a50", "#94604e", "#857a70")   # broken field stone round a foot
GRANITES = ("#a8604e", "#b58a78", "#8a8884", "#a39a90", "#94705f", "#6f6a68")


def rubble(line, s0, s1, y0, y1, mortar, stones, size=.42, out=.03):
    """A wall faced with broken stone: irregular pieces of several colours standing a little out of a bed of mortar."""
    parts, rows = [on(line, s0, s1, y0, y1, mortar, out=out)], max(1, round((y1 - y0) / size))
    dice = lambda *k: (sum(a * b for a, b in zip(k, (73, 151, 283))) * 2654435761 % 4294967296) / 4294967296  # noqa: E731
    for j in range(rows):
        lo, hi, n = y0 + (y1 - y0) * j / rows, y0 + (y1 - y0) * (j + 1) / rows, max(1, round((s1 - s0) / size / 1.2))
        cuts = [s0] + [s0 + (s1 - s0) * (k + .3 + .4 * dice(j, k, 1) - .5 * (j % 2) + .25) / n for k in range(1, n)] + [s1]
        for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
            if b - a > .12:
                g, e = .02 + .02 * dice(j, k, 2), .05 * dice(j, k, 3)
                parts.append(face(line, [(a + g + e, lo + g), (b - g, lo + g + e), (b - g - e, hi - g), (a + g, hi - g - e)], stones[int(dice(j, k, 4) * len(stones)) % len(stones)], out=out + .015, near=out - .005))
    return parts


def flip(blocks, w):
    """The same blocks seen in a mirror: t becomes w - t."""
    m = lambda t: round(w - t, 3)  # noqa: E731
    out = []
    for b in blocks:
        c = dict(b)
        t0, t1, d0, d1 = b["rect_m"]
        c["rect_m"] = [m(t1), m(t0), d0, d1]
        for key in ("plan_m", "ridge_m"):
            if key in b:
                c[key] = [[m(t), d] for t, d in reversed(b[key])]
        if "line_m" in b:
            (at, ad), (bt, bd) = b["line_m"]
            long = ((bt - at) ** 2 + (bd - ad) ** 2) ** .5
            c["line_m"] = [[m(bt), bd], [m(at), ad]]
            c["outline_m"] = [[round(long - s, 3), y] for s, y in reversed(b["outline_m"])]
        if b.get("shape") == "loft":
            if b["axis"] == "t":
                c["ends_m"] = b["ends_m"][::-1]
            else:
                c["ends_m"] = [[m(a1), m(a0), y0, y1] for a0, a1, y0, y1 in b["ends_m"]]
        out.append(c)
    return out


def body(points, d0, d1, color, **more):
    """A solid with a convex cross section (t, height), running from the front line d0 back to d1."""
    return face(((0, d0), (10, d0)), points, color, out=0, near=d0 - d1, **more)


def pitch(ta, ya, tb, yb, d0, d1, color, thick=.14):
    """One slope of a roof falling along the street, with its underside from (ta, ya) to (tb, yb)."""
    return dict(shape="loft", axis="t", rect_m=[round(ta, 3), round(tb, 3), round(d0, 3), round(d1, 3)], from_m=round(min(ya, yb), 3), to_m=round(max(ya, yb) + thick, 3),
                ends_m=[[round(d0, 3), round(d1, 3), round(y, 3), round(y + thick, 3)] for y in (ya, yb)], color=color, top=color)


def par(t0, t1, d0, d1, eave, ridge, color, wall, verge=(0, 0), kind="gable", **more):
    return gable([t0, t1, d0, d1], ridge, eave, color, wall, "parallel", verge=list(verge), kind=kind, **more)


def fins(t0, t1, d, base, high, kind, color, ends=0.0):
    """A balustrade: "iron" bars, level "boards", upright "pales" or a closed "panel"."""
    if kind == "iron":
        return rail(t0, t1, d, base, high, color, .15, ends=ends)
    if kind == "pales":
        n = max(2, round((t1 - t0) / .19))
        out = [slab(t0 + (t1 - t0) * k / n + .02, t0 + (t1 - t0) * k / n + .14, d - .035, d, base + .06, base + high, color) for k in range(n)]
        out += [slab(t0, t1, d + .012, d + .05, base + y, base + y + .07, color) for y in (.15, high - .2)]
    elif kind == "panel":
        out = [slab(t0, t1, d - .03, d + .03, base + .05, base + high, color)]
    else:
        out = [slab(t0, t1, d - .03, d + .02, base + high * (k + .45) / 4 - .07, base + high * (k + .45) / 4 + .07, color) for k in range(4)]
        out += [slab(t - .03, t + .03, d + .03, d + .08, base, base + high, color) for t in (t0 + .04, (t0 + t1) / 2, t1 - .04)]
    if ends:
        steps = (.15, .4, .65, .88) if kind == "boards" else (.25, .85)
        out += [slab(t - .02, t + .02, d + .09, d + ends, base + high * y - .05, base + high * y + .05, color) for t in (t0, t1) for y in steps]
    return out


def deck(t0, t1, level, d0, d1, kind, color, edge=SLAB, high=.95):
    """A balcony floor from its street edge d0 to the wall at d1 and the balustrade along it."""
    return [slab(t0, t1, d0, d1, level - .17, level, edge)] + fins(t0 + .05, t1 - .05, d0 + .07, level, high, kind, color, ends=max(0.0, min(d1, 1.0) - d0 - .1) if d0 < -.3 else 0.0)


def flight(t0, t1, y0, y1, d0, d1, color, n, bars=None):
    """Steps going up along the front from (t0, y0) to (t1, y1), with a hand rail on their street side."""
    out = []
    for k in range(n):
        a, b = t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n
        y = y0 + (y1 - y0) * (k + 1) / n
        out.append(slab(min(a, b), max(a, b), d0, d1, max(y - .5, -.3) if y1 - y0 > 1.8 else -.3, y - .01 * (n - k == 1), color))
    if bars:
        lo, hi = ((t0, y0), (t1, y1)) if t0 < t1 else ((t1, y1), (t0, y0))
        out += [pitch(lo[0], lo[1] + h, hi[0], hi[1] + h, d0 - .05, d0 - .01, bars, .05) for h in (.45, .9)]
        out += [slab(t0 + (t1 - t0) * f - .02, t0 + (t1 - t0) * f + .02, d0 - .06, d0 - .015, y0 + (y1 - y0) * f - .1, y0 + (y1 - y0) * f + .92, bars) for f in (.03, .35, .67, .97)]
    return out


def steps(t0, t1, top, n, d, color="#b0aaa0"):
    """Steps straight down to the street from the wall at d."""
    return [slab(t0, t1, d - .29 * (k + 1), d - .29 * k, -.4, top * (n - k) / (n + 1), color) for k in range(n)]


def fence(t0, t1, d, kind, color, pier=None, base=("#a09c94", .3), high=1.35, gap=2.7):
    """The fence along the pavement: pales, iron bars, level boards or a mesh between piers on a low wall."""
    out, low = [], base[1] if base else .08
    if base:
        out.append(slab(t0, t1, d - .1, d + .1, -.1, low, base[0]))
    n = max(1, round((t1 - t0) / gap))
    if pier:
        for k in range(n + 1):
            t = t0 + (t1 - t0) * k / n
            out += [slab(t - .19, t + .19, d - .19, d + .19, -.1, high + .12, pier, pattern="brick"), slab(t - .25, t + .25, d - .25, d + .25, high + .12, high + .22, "#8f8a84")]
    if kind == "pales":
        out.append(slab(t0, t1, d - .025, d + .025, low + .08, high, color, pattern="timber_upright"))
        out += [slab(t0, t1, d + .04, d + .09, y, y + .07, color) for y in (low + .2, high - .25)]
    elif kind == "slats":
        m = max(3, round((high - low) / .2))
        out += [slab(t0, t1, d - .025, d + .025, low + .08 + (high - low - .08) * k / m, low + .08 + (high - low - .08) * k / m + .14, color) for k in range(m)]
    elif kind == "mesh":
        out += [slab(t0, t1, d - .02, d + .02, y, y + .05, color) for y in (low + .08, high - .05)] + [slab(t0 + (t1 - t0) * k / (2 * n) - .03, t0 + (t1 - t0) * k / (2 * n) + .03, d - .03, d + .03, 0, high, color) for k in range(2 * n + 1)]
    else:
        out += rail(t0, t1, d, low, high - low, color, .19)
    return out


def envelope(w, depth, tm, apex, slope, foot, df, toe, out, wall, roof, soffit, verge=None, ground=None, low=None, back=.3):
    """The wing of the "envelope" design, from the boundary tm with the plain bay to the outer wall w: a front wall set back to df under
    a gable whose outer slope falls far down (from `apex` by `slope` a metre, `toe` metres past the wall) and whose inner one is short
    (down to `foot`). The roof runs out to `out`, over the loggias. Returns the blocks and the height to which the mapped walls go."""
    ax, ay = apex
    fall = lambda t: ay - slope * (t - ax)  # noqa: E731
    climb = lambda t: foot[1] + (ay - foot[1]) * (t - foot[0]) / (ax - foot[0])  # noqa: E731
    low = low if low is not None else round(fall(w) - .5, 2)
    solid = body([(tm, low), (w, low), (w, fall(w) - .05), (ax, ay - .05), (tm, climb(tm) - .05)], df, depth, wall)
    b = [solid, pitch(foot[0], foot[1], ax, ay, out, depth + back, roof), pitch(ax, ay, w + toe, fall(w + toe), out, depth + back, roof)]
    b.append(slab(ax - .1, ax + .1, out, depth + back, ay, ay + .17, roof))
    if foot[0] < tm - .25:                                                    # the gable reaches over the plain bay
        b.append(body([(foot[0] + .1, foot[1] - .3), (tm, foot[1] - .3), (tm, climb(tm) - .05)], 0, depth, wall))
    b += [pitch(ax, ay - .06, w + toe - .05, fall(w + toe - .05) - .06, out + .03, df, soffit, .045)]
    if foot[0] >= tm - .25:
        b += [pitch(max(foot[0], tm), climb(max(foot[0], tm)) - .06, ax, ay - .06, out + .03, df, soffit, .045)]
    v = verge or roof
    b += [pitch(foot[0], foot[1] - .12, ax, ay - .12, out - .05, out, v, .27), pitch(ax, ay - .12, w + toe, fall(w + toe) - .12, out - .05, out, v, .27)]
    if ground:                                                                # the strip of another colour round the foot of the wing
        b += [slab(tm, w + .06, df - .03, df, 0, ground[0], ground[1]), slab(w, w + .06, df, depth, 0, ground[0], ground[1]), slab(tm, w + .06, depth, depth + .06, 0, ground[0], ground[1])]
    return b, low


def windows(spec, frame, d=0.0):
    """Windows given as (t, width, sill, head, lights[, frame])."""
    return [p for s in spec for p in pane(s[0], s[1], s[2], s[3], s[5] if len(s) > 5 else frame, s[4], d=d)]


MONTHS = {"2024-08": "August 2024", "2024-09": "September 2024", "2013-05": "May 2013"}


def streets(out, dates_of):
    """The writer of the houses of one street, for this round and the ones after it."""
    def street(where, date="2024-08"):
        town = writers(out, dates_of, view(where, date), "Street front read off Street View")[0]

        def put(way, name, what, anchor, w, depth, cols, eave, parts, blocks, *, mirror=False, low=(), party=True, outer=(), rear=(), ground=None, chimneys=(),
                rail_=None, seen="the front", over=.4, plinth=.12, **more):
            """One house. `low` are parts of the outline lower than the eave (t0, t1, d0, d1, height), `outer` the openings of the free
            side wall by their distance from the front, `rear` those of the back wall by t; mirrored with the rest."""
            m = (lambda t: w - t) if mirror else (lambda t: t)
            span = lambda a, b: sorted((round(m(a), 3), round(m(b), 3)))  # noqa: E731
            roofs = []
            for q in parts:
                q = dict(q, rect_m=[*span(*q["rect_m"][:2]), *q["rect_m"][2:]])
                if mirror and isinstance(q.get("verge_m"), list):
                    q["verge_m"] = q["verge_m"][::-1] if q.get("ridge") == "parallel" else q["verge_m"]
                roofs.append(q)
            free = "left" if mirror else "right"
            facades = {}
            if outer and any(b > w and hh > 1 for a, b, d0, d1, hh in low):  # the lower wing has no openings of its own: drawn on it
                wall = ((w, 0), (w, depth))
                blocks = blocks + [p for a in outer for p in window_on(wall, a[0], a[1], a[2], a[2] + a[3], a[4] if len(a) > 4 else cols["frame"], out=.11, across=1 if a[1] < 1.05 else 2)]
            elif outer:
                facades[free] = holes(*(((depth - a[0]) if mirror else a[0], *a[1:]) for a in outer))
            if rear:
                facades["back"] = holes(*((w - m(a[0]), *a[1:]) for a in rear))
            c = dict(cols)
            if ground:
                c["ground"] = ground[1]
                more["ground_m"] = ground[0]
            others = [] if party else [s for s in ("left", "right") if s != free and s not in more.get("facades", {})]
            facades.update(more.pop("facades", {}))
            blank = [s for s in ("left", "right") if s != free] if party else others
            blank += [s for s in (free, "back") if s not in facades]
            town(way, name, f"{what} Seen: {seen} from {where}, {MONTHS[date]}; the back and whatever is not named here are guesses.",
                 c, eave_m=eave, plinth_m=plinth, anchors=dict(front=anchor), annexes=[dict(rect_m=[*span(a, b), d0, d1 + .02 * (hh < .2)], height_m=hh, **(dict(color=SLAB, top=SLAB) if hh < .2 else dict(top=cols["roof"]))) for a, b, d0, d1, hh in low],
                 roof=dict(overhang_m=over, parts=roofs, dormers=[]), facades=facades, blank=blank, blocks=flip(blocks, w) if mirror else blocks,
                 **bare(chimneys=[dict(t_m=round(m(t), 2), d_m=d, top_m=y, size_m=[.6, .6]) for t, d, y in chimneys]), **more)
        return put
    return street


def pair_house(put, way, name, what, anchor, w, depth, tm, apex, slope, foot, df, toe, wall, roof, soffit, eave, ridge, decor, *, out=-.05, flush=False, ground=None, plain=True, **more):
    """An envelope: the plain bay's roof runs with the street, the wing stands beside it. `flush`: the map draws the loggia with the house."""
    wing, low = envelope(w, depth, tm, apex, slope, foot, df, toe, out, wall, roof, soffit, verge=more.pop("verge", None), ground=ground)
    low = [(tm, w + 1.6, -.8, df, .05), (tm, w + 1.6, df, depth + .8, low)] if flush else [(tm, w + 1.6, -.8, depth + .8, low)]
    put(way, name, what, anchor, w, depth, more.pop("cols"), eave, [par(0, tm + .3, 0, depth, eave, ridge, roof, wall, (0, 0))], wing + decor, low=low, ground=ground, rear=more.pop("rear", [(2.0, 1.4, 4.0, 1.4), (2.0, 1.4, 6.7, 1.3), (6.0, 1.2, 4.0, 1.4)]), **more)


def slope_house(put, way, name, what, anchor, w, depth, tm, df, wall, roof, eave, wing_eave, ridge, decor, *, wing_wall=None, flush=False, front=0.0, back_eave=None, verge=.35, **more):
    """A plain bay of two storeys over a tall ground floor and a wing whose roof falls from the same ridge down to the first floor,
    over a loggia between two cheeks."""
    ww = wing_wall or wall
    r = depth / 2
    high = lambda d: wing_eave + (ridge - wing_eave) * (d - front) / (r - front)  # noqa: E731
    b = [wedge(w - .22, w, front + .02, df, 0 if more.pop("cheek", True) else wing_eave - .6, high(front) - .1, high(df) - .1, ww)] if df > .5 else []
    low = [(tm, w + 1, -.8, df, .05), (tm, w + 1, df, depth + .8, wing_eave)] if flush else [(tm, w + 1, -.8, depth + (0 if "behind" in more else .8), wing_eave)]
    low += more.pop("behind", [])
    if df > .5:
        if more.get("ground") and not flush:
            b += [slab(tm, w + .06, df - .03, df, 0, *more["ground"]), slab(w, w + .06, df, depth, 0, *more["ground"])]
        b += [wedge(tm, w, df, r - .3, wing_eave - .1, high(df) - .12, high(r - .3) - .12, ww)]
    put(way, name, what, anchor, w, depth, more.pop("cols"), eave, [par(0, tm + .02, 0, depth, eave, ridge, roof, wall, (0, .12)), par(tm, w, front, depth - (back_eave or 0), wing_eave, ridge, roof, ww, (0, verge))], b + decor,
        low=low, rear=more.pop("rear", [(1.8, 1.4, 1.0, 1.3), (1.8, 1.4, 3.9, 1.3), (5.8, 1.4, 1.0, 1.3)]), **more)


def front_gable(put, way, name, what, anchor, w, depth, split, df, apex, eaves, wall, roof, decor, *, second=None, soffit="#7a5a48", out_=.9, **more):
    """A house under one wide gable to the street: one half of the front stands forward, the other holds the balconies `df` behind it."""
    ax, ay = apex
    side = split[1]                                                       # which half is set back
    s = split[0]
    yl, yr = eaves
    h = lambda t: ay - (ay - yl) * (ax - t) / ax if t < ax else ay - (ay - yr) * (t - ax) / (w - ax)  # noqa: E731
    low = min(yl, yr) - .5
    whole = [(0, low), (w, low), (w, yr - .05), (ax, ay - .05), (0, yl - .05)]
    cut = [(s, low), (w, low), (w, yr - .05), (s, h(s) - .05)] if side == "right" else [(0, low), (s, low), (s, h(s) - .05), (0, yl - .05)]
    fwd = [(0, low), (s, low), (s, h(s) - .05), (ax, ay - .05), (0, yl - .05)] if side == "right" else [(s, low), (w, low), (w, yr - .05), (ax, ay - .05), (s, h(s) - .05)]
    if (side == "right") != (ax <= s):                                    # the peak stands over the half set back
        cut = [(s, low), (w, low), (w, yr - .05), (ax, ay - .05), (s, h(s) - .05)] if side == "right" else [(0, low), (s, low), (s, h(s) - .05), (ax, ay - .05), (0, yl - .05)]
        fwd = [(0, low), (s, low), (s, h(s) - .05), (0, yl - .05)] if side == "right" else [(s, low), (w, low), (w, yr - .05), (s, h(s) - .05)]
    b = [body(whole, df, depth, wall), body(fwd, 0, df, wall)]
    kl, kr = (ay - yl) / ax, (ay - yr) / (w - ax)
    o = .8
    b += [pitch(-o, yl - kl * o, ax, ay, -out_, depth + .4, roof), pitch(ax, ay, w + o, yr - kr * o, -out_, depth + .4, roof), slab(ax - .1, ax + .1, -out_, depth + .4, ay, ay + .16, roof)]
    b += [pitch(-o + .04, yl - kl * o - .05, ax, ay - .06, -out_ + .03, df, soffit, .045), pitch(ax, ay - .06, w + o - .04, yr - kr * o - .05, -out_ + .03, df, soffit, .045)]
    span = (s, w + .8) if side == "right" else (-.8, s)
    put(way, name, what, anchor, w, depth, more.pop("cols"), low + .02, [flat([.3, w - .3, df + .3, depth - .3], roof, low + .1)], b + decor, party=False, low=[(*span, -.8, df, .05), *more.pop("low", [])], **more)


def entries(h):
    out = []
    street = streets(out, DATES)

    side = [(2.6, 1.1, 4.1, 1.3), (7.0, 1.0, 4.1, 1.2), (7.0, .9, .9, 1.0)]

    # --- Bluszczowa, the eastern side from Storczykowa.
    bl = street("ulica Bluszczowa")
    # 1: the corner bungalow
    snow, rust, tile1, bark = "#e9e5da", "#7d3f34", "#ae9688", "#54382c"
    b = [slab(5.5, 9.72, -.03, 0, 0, 1.25, "#6f4638", pattern="brick"), slab(0, 5.5, 1.07, 1.1, 0, 1.25, "#6f4638", pattern="brick")] + windows([(7.5, 1.7, 1.85, 3.25, 2)], bark)
    b += pane(3.9, .95, 1.4, 3.5, "#d8d4c8", 1, d=1.2, glass="#5a4a40") + pane(2.1, 1.2, 1.9, 3.1, bark, 2, d=1.2)
    b += [slab(1.0, 5.3, -.5, 1.2, 1.1, 1.3, SLAB)] + fins(1.0, 5.2, -.45, 1.3, .95, "boards", bark) + flight(-1.6, 1.0, 0, 1.3, -.5, .6, "#9a938a", 7, bark)
    b += posts((1.1, 5.2), -.45, 3.9, bark) + [slab(.8, 5.6, -.55, 1.15, 3.85, 3.98, "#6b4a3c")]
    b += [wedge(1.3, 5.0, 1.9, 4.4, 5.6, 6.9, 7.6, rust), sheet(1.2, 5.1, 1.8, 4.6, 6.95, 7.75, "#a56a58", over=.1)] + [slab(1.7, 4.6, 1.86, 1.9, 6.1, 6.7, "#3b3430")]
    b += [sheet(5.4, 9.6, .7, 4.2, 5.45, 8.35, "#2c3340", over=0, thick=.17)]
    S1 = ((9.7, 0), (9.7, 9.7))
    b += [slab(9.7, 10.9, 2.2, 7.6, 4.1, 4.28, SLAB)] + [slab(10.82, 10.87, 2.25, 7.55, 4.4 + .27 * k, 4.54 + .27 * k, bark) for k in range(4)] + [slab(9.8, 10.8, d, d + .05, 4.4 + .27 * k, 4.54 + .27 * k, bark) for d in (2.22, 7.53) for k in range(4)]
    b += window_on(S1, 3.6, .95, 4.35, 6.4, bark, across=1) + window_on(S1, 5.8, 1.3, 4.9, 6.3, bark) + window_on(S1, 3.0, 1.3, 1.8, 3.1, bark) + window_on(S1, 7.0, 1.3, 1.8, 3.1, bark)
    b += fence(-1, 13.5, -4.6, "iron", "#3d3b3c", CREAMB, ("#8d8a86", .55), 1.75, 3.2)
    bl("439564924", "Biały dom z panelami na stromym dachu, ul. Bluszczowa 1",
       "a white house on the corner of Storczykowa under a steep roof of faded tiles with the ridge along the street: a brick foot, the "
       "door on a raised porch with brown boards at the left, a brown window, a low flat dormer, solar panels, and in the right gable a "
       "balcony of brown boards.", [22.9804343, 53.8356515], 9.7, 9.7, colors(snow, tile1, bark, "#6f4638", chimney="#ddd8cc"), 4.6,
       [par(0, 9.7, 0, 9.7, 4.6, 9.0, tile1, snow, (.5, .7))], b, plinth=.02, party=False, seen="the front and the right gable", over=.55, chimneys=[(3.4, 4.9, 9.9)],
       rear=[(2.5, 1.3, 1.6, 1.3), (6.8, 1.3, 1.6, 1.3)], facades=dict(left=holes((3.0, 1.2, 1.7, 1.3, bark), (5.0, 1.2, 4.9, 1.3, bark))))
    # 3 and 5: cubes with balconies
    cream3, sand3, pink5, choc5, stair = "#ddd0a6", "#a98a6c", "#e7d6cd", "#7a4b3c", "#b7a68c"
    b = windows([(7.2, 1.7, 1.0, 2.4, 2), (7.2, 1.7, 4.0, 5.5, 2), (2.9, 1.5, 4.0, 5.5, 2), (7.0, 1.6, 6.7, 8.0, 2), (2.9, 1.5, 6.7, 8.0, 2), (6.9, .9, 8.65, 9.05, 2), (2.9, .9, 8.65, 9.05, 2), (2.6, 1.5, 1.0, 2.2, 3)], WHITE)
    b += [slab(6.4, 8.0, -.12, -.09, 1.0 + .2 * k, 1.03 + .2 * k, "#6d6a66") for k in range(1, 7)] + pane(4.1, .9, 3.35, 5.5, WHITE, 1) + [slab(4.3 - .45, 4.3 + .45, -.09, 0, 5.75, 8.0, "#5b4436")]
    b += deck(1.6, 5.4, 3.3, -1.2, 0, "iron", "#8d6c5c") + flight(8.3, 5.4, .1, 3.3, -1.2, -.2, stair, 13, "#8d6c5c")
    b += deck(.05, 9.0, 5.75, -1.3, 0, "iron", "#8a5a4c", high=1.0) + [slab(.05, 9.0, -1.3, -1.27, 5.5, 5.66, "#6d4a40")] + [slab(1.0 + 1.55 * k, 1.5 + 1.55 * k, -1.27, -1.24, 6.05, 6.2, "#a8483c") for k in range(6)]
    b += fence(0, 13, -4.7, "pales", "#5b3b30", "#d9d6cd")
    bl("439564881", "Kremowy dom z balkonem na całą szerokość, ul. Bluszczowa 3",
       "the left half of a pair: a plain cube of three storeys, cream above a sand-coloured ground floor, a barred window by the garden, "
       "outside stairs with an iron rail up to a landing and the door, a balcony of iron bars with red spots across the whole top "
       "floor and small attic windows over it.", [22.9805515, 53.8354624], 9.6, 13.3, colors(cream3, "#7a4238", WHITE, "#8a7058", chimney="#8a5a4a"), 9.5,
       [par(0, 9.6, 0, 8.4, 9.5, 11.2, "#7a4238", cream3, (0, .3)), flat([0, 6.8, 8.4, 13.3], "#7a4238", 9.75)], b, mirror=True, ground=(3.1, sand3), chimneys=[(3.2, 4.2, 12.0)],
       outer=[(3.0, 1.1, 4.1, 1.3), (3.0, 1.1, 6.8, 1.2), (6.5, .9, 4.1, 1.2)], rear=[(2.0, 1.4, 4.0, 1.4), (5.0, 1.4, 4.0, 1.4), (2.0, 1.4, 6.7, 1.3), (5.0, 1.4, 6.7, 1.3)])
    b = windows([(2.0, 1.8, .95, 2.35, 3), (2.1, 1.9, 3.6, 5.5, 2), (5.7, 1.2, 4.0, 5.5, 2), (2.0, 1.9, 6.0, 8.0, 2), (5.7, 1.1, 6.7, 8.0, 2)], WHITE)
    b += deck(.2, 4.3, 3.15, -1.3, 0, "boards", "#8b4038") + flight(7.0, 4.3, .1, 3.15, -1.3, -.3, "#7a3a34", 12, "#8b4038") + posts((.3, 4.2), -1.25, 3.0, "#8b4038", .1)
    b += deck(.05, 7.4, 5.75, -1.35, 0, "boards", "#8b4038", "#9a5148") + [dict(rect_m=[1.15 + .32 * k, 1.5 + .32 * k, -.32, -.1], from_m=.75, to_m=1.1, shape="bush", color="#b04a58", top="#d8c8c4") for k in range(5)]
    b += fence(0, 10.8, -4.7, "pales", "#8c3a2a", "#d9d6cd")
    bl("439564847", "Różowawy dom z czerwonymi balustradami z desek, ul. Bluszczowa 5",
       "the right half of the pair with no. 3: pale pinkish render over a chocolate ground floor, two balconies with red level boards, the "
       "lower one on posts with stairs of the same red coming down to the right, pots of flowers under the ground floor window.",
       [22.9806156, 53.8353915], 8.2, 13.7, colors(pink5, "#7a4238", WHITE, "#6a4236", chimney="#8a5a4a"), 9.4,
       [par(0, 8.2, 0, 8.5, 9.4, 11.3, "#7a4238", pink5, (0, .3)), flat([0, 5.2, 8.5, 13.7], "#7a4238", 9.6)], b, ground=(3.05, choc5), chimneys=[(2.2, 5.5, 12.1)], seen="the front and the right side",
       outer=[(1.8, 1.2, 6.8, 1.3), (4.6, .9, 6.6, 1.2), (6.9, .9, 5.9, 1.2), (1.8, 1.2, 4.1, 1.3), (6.9, 1.1, 4.0, 1.3), (1.9, 1.2, 1.1, 1.2), (6.6, .9, 1.1, 1.1)],
       rear=[(2.0, 1.4, 4.0, 1.4), (4.0, .9, 3.6, 2.1), (2.0, 1.4, 6.7, 1.3)])

    # 7, 9, 11, 13: two pairs of envelopes

    sage, moss7, wine7, choc = "#cdc99c", "#77775f", "#6d3632", "#6d4f42"
    b = windows([(2.2, 1.6, 1.1, 2.5, 2), (2.2, 1.6, 4.1, 5.5, 2), (2.2, 1.6, 6.8, 8.1, 2)], WHITE) + windows([(5.9, 1.6, 1.1, 2.4, 2), (5.8, 1.7, 3.6, 5.5, 2), (5.9, 1.5, 6.4, 8.1, 2), (5.6, .5, 9.3, 9.8, 1)], WHITE, 1.4)
    b += deck(4.8, 7.4, 3.35, -.0, 1.4, "boards", wine7, moss7) + deck(4.8, 8.6, 6.0, -.0, 1.4, "boards", wine7, "#8a8468") + pane(7.55, .75, 3.4, 5.4, "#4d2f28", 1, d=1.4, glass="#6a5a50")
    b += [slab(7.4, 8.4, -.0, 1.4, 3.0, 3.35, moss7)] + [slab(7.45, 8.35, -.29 * (k + 1), -.29 * k, -.3, 3.35 * (11 - k) / 12, "#c2b79c") for k in range(11)]
    b += fence(0, 11, -4.7, "pales", "#6d3a30", REDB)
    pair_house(bl, "439564873", "Oliwkowy dom ze stromym szczytem i loggiami, ul. Bluszczowa 7",
               "the left half of a pair of the estate's commonest design: by the party wall a plain bay of three storeys, beside it a wing under "
               "a tall lopsided gable whose outer slope falls nearly to the ground floor and covers two loggias; light olive over a dark olive "
               "ground floor, wine-red boards on the balconies, steps up to a door at the side, a roof of dark red-brown sheet.",
               [22.9807458, 53.8352735], 8.0, 10.1, 4.75, (5.95, 12.0), 1.9, (4.6, 9.2), 1.4, 1.0, sage, "#5d3a36", "#ddd6bc", 8.8, 11.2, b, mirror=True, ground=(3.1, moss7),
               cols=colors(sage, "#5d3a36", WHITE, "#6a6a54", chimney="#7a4a40"), chimneys=[(1.6, 5.2, 12.2)], outer=side)
    snow9, clay9, oak = "#ece8dc", "#a87f69", "#9a5630"
    b = windows([(2.2, 1.7, .55, 2.6, 2), (2.2, 1.6, 4.1, 5.5, 2), (2.2, 1.6, 6.8, 8.1, 2)], oak) + windows([(5.6, 1.3, 1.2, 2.5, 2), (5.6, 1.4, 3.6, 5.5, 2), (5.5, 1.3, 6.4, 8.1, 2), (5.3, .6, 9.5, 10.0, 1)], oak, 1.4)
    b += deck(4.5, 7.7, 3.35, -.0, 1.4, "boards", "#dcd6c8", clay9) + deck(4.5, 8.4, 6.0, -.0, 1.4, "boards", "#dcd6c8", "#d9d3c4") + [slab(7.35, 7.65, -.0, .3, 0, 3.2, clay9)]
    b += flight(9.0, 7.75, .1, 1.7, 1.6, 2.6, "#8a7466", 7, "#7d5a48") + [slab(1.7, 2.7, .7, 3.0, 9.0, 10.3, snow9), slab(1.5, 2.9, .5, 3.2, 10.3, 10.95, snow9, shape="gable", top="#6a4438")] + windows([(2.2, .7, 9.4, 10.1, 1)], oak, .7)
    b += [dict(rect_m=[4.7 + .3 * k, 5.2 + .3 * k, .9, 1.3], from_m=.2, to_m=.75 + .1 * (k % 2), shape="bush", color="#8a4a78", top="#b0709a") for k in range(4)] + fence(0, 11, -4.7, "iron", "#8a4a3c", None, ("#a79f94", .15), 1.5)
    pair_house(bl, "439564838", "Biały dom na brązowym parterze ze stromym szczytem, ul. Bluszczowa 9",
               "the right half of the pair with no. 7: white over a clay-brown ground floor, window frames of golden oak, one of them reaching "
               "nearly to the ground, two loggias with white boards under the tall lopsided gable, a round-shouldered dormer over the plain "
               "bay, a roof of brown sheet.", [22.9808084, 53.8352138], 7.7, 10.1, 4.5, (5.65, 12.1), 1.85, (4.35, 9.2), 1.4, 1.1, snow9, "#6a4438", "#a8714c", 8.8, 11.3, b,
               ground=(3.05, clay9), cols=colors(snow9, "#6a4438", oak, "#8a6a58", chimney="#6a4a40"), chimneys=[(.9, 5.2, 12.2)], outer=side, seen="the front and, from the corner of no. 11, the right roof slope")
    white11, coral, red11, slate11 = "#efeadf", "#d9a98c", "#8f3a34", "#6e6f70"
    brk = "#a4614c"
    b = windows([(2.6, 1.9, .5, 2.3, 2, WHITE), (2.6, 1.8, 3.9, 5.3, 2), (2.6, 1.8, 6.5, 7.8, 2)], "#7a3a30") + windows([(6.2, 1.9, 3.35, 5.2, 3), (6.1, 1.7, 6.3, 7.9, 2), (5.7, .7, 9.2, 9.6, 1)], "#6a3a34", 1.4)
    b += [slab(4.6, 8.0, 1.37, 1.4, 3.1, 5.6, coral), slab(.02, 4.6, -.03, 0, 2.55, 2.75, brk, pattern="brick"), slab(4.6, 8.02, 1.36, 1.4, 0, 2.7, brk, pattern="brick")]
    b += deck(4.6, 8.3, 3.0, -.0, 1.4, "boards", red11) + deck(4.6, 9.2, 5.75, -.0, 1.4, "boards", red11, "#b05a4c") + flight(9.9, 8.3, .1, 2.6, .2, 1.3, "#8a6a5c", 9, red11)
    b += fence(0, 11.2, -4.7, "iron", "#2f3033", REDB, (REDB, .3)) + [slab(.3 + .2 * k, .42 + .2 * k, -4.66, -4.62, .45, .85 + .25 * abs((k % 14) - 7) / 7, WHITE) for k in range(53)]
    pair_house(bl, "439564868", "Biały dom z czerwonymi deskami i łupkowym dachem, ul. Bluszczowa 11",
               "the left half of the next pair of the same design: white, the walls of the loggias salmon, red boards on the balconies and red "
               "verges, a course of brick under the first floor, on the wing a roof of grey slate-like tiles; along the pavement black iron "
               "bars with a wave of white pickets between piers of red brick.", [22.9809387, 53.8350919], 8.0, 10.0, 4.6, (5.8, 11.8), 1.7, (4.4, 8.8), 1.4, 1.3, white11, slate11, "#c9704a", 8.4, 10.8, b,
               mirror=True, verge="#a5423a", cols=colors(white11, slate11, "#7a3a30", "#9a5a48", chimney="#8a4a40"), chimneys=[(1.2, 5.2, 11.6)], outer=[(4.5, .8, 3.7, .7), (7.5, 1.0, 4.0, 1.2)], seen="the front and the left roof slope")
    red13 = "#96362f"
    b = windows([(2.0, 1.6, 1.0, 2.3, 2, "#6a4030"), (2.0, 1.6, 3.9, 5.3, 2, "#6a4030"), (2.0, 1.7, 6.5, 7.8, 2)], WHITE) + windows([(5.6, 1.4, .95, 2.2, 2, "#5a3a30"), (5.3, 1.9, 3.9, 5.4, 3), (5.6, 1.5, 6.1, 7.7, 2), (5.2, .6, 9.2, 9.7, 1)], WHITE, 1.3)
    b += deck(4.0, 6.6, 3.0, -.0, 1.3, "iron", "#3b3a3c") + deck(4.0, 8.2, 5.75, -.0, 1.3, "boards", "#c08a80") + pane(7.2, .85, 3.0, 5.0, "#3c3a3a", 1, d=1.3, glass="#46433f")
    b += [slab(6.6, 7.7, -.1, 1.3, 2.7, 3.0, "#b4553f")] + [slab(6.65, 7.65, -.1 - .29 * (k + 1), -.1 - .29 * k, -.3, 3.0 * (10 - k) / 11, "#b4553f") for k in range(10)]
    b += [dict(rect_m=[6.4, 6.8, -.4 - .5 * k, -.05 - .5 * k], from_m=2.6 - .5 * k, to_m=3.05 - .5 * k, shape="bush", color="#c04a3a", top="#7a8a4a") for k in range(5)] + fence(0, 11, -4.7, "pales", "#7d6551", REDB, (REDB, .5), 1.45)
    pair_house(bl, "439564831", "Biały dom z ceglanymi schodami i geraniami, ul. Bluszczowa 13",
               "the right half of the pair with no. 11: white, brown and white windows, a broad flight of brick-red steps with pots of geraniums "
               "straight up to a dark door at the side, a terrace of black iron, pale red boards above, a roof of bright red ribbed sheet.",
               [22.9810018, 53.8350322], 7.7, 9.9, 4.0, (5.2, 11.8), 1.65, (3.85, 8.8), 1.3, 1.2, white11, red13, "#a88a78", 8.4, 10.8, b, ground=(2.75, "#e0d8ca"),
               cols=colors(white11, red13, WHITE, "#b5aa9c", chimney="#8a4a40"), chimneys=[(1.0, 5.2, 11.6)], outer=[(4.5, .8, 3.7, 1.0), (7.5, 1.0, 4.0, 1.2)], seen="the front and the right side")

    # 15: a front gable over a loggia
    milk, umber, gutter = "#e9e2cf", "#5d4639", "#6b4a3a"
    b = windows([(5.7, 1.6, .95, 2.45, 2), (5.6, 1.6, 4.3, 5.8, 2), (3.7, 1.8, 6.9, 8.1, 2)], WHITE) + windows([(2.4, 1.7, .3, 2.5, 2), (2.3, 1.7, 3.6, 5.6, 2)], WHITE, 2.3)
    b += [body([(-.0, 5.3), (7.4, 5.3), (7.4, 6.15), (3.65, 9.6), (0, 6.15)], 0, 10.0, milk), body([(1.1, 3.3), (4.0, 3.3), (4.0, 3.4), (1.1, 3.4)], 0, 2.3, milk)]
    b += [pitch(-1.3, 5.0, 3.65, 9.65, -.9, 10.4, umber), pitch(3.65, 9.65, 7.75, 5.85, -.9, 10.4, umber), pitch(-1.3, 4.94, 3.65, 9.59, -.87, 0, "#a8714c", .045), pitch(3.65, 9.59, 7.7, 5.83, -.87, 0, "#a8714c", .045)]
    b += [slab(3.6, 3.7, -.85, -.75, 8.3, 9.55, WHITE), pitch(2.4, 8.4, 3.65, 8.75, -.85, -.75, WHITE, .1), pitch(3.65, 8.75, 4.9, 8.4, -.85, -.75, WHITE, .1)]
    b += deck(1.1, 3.95, 3.45, .02, 2.3, "boards", "#8c7e70", milk) + posts((1.1,), .02, 6.0, WHITE, .24) + posts((1.15,), .05, 3.3, WHITE, .22) + [slab(3.95, 7.4, -.04, 0, 3.05, 3.2, "#cfc7b2")]
    b += [slab(-.15, .1, 2.0, 2.25, 0, 3.3, WHITE), pitch(-1.6, 3.2, 1.15, 5.1, 1.6, 6.5, umber), slab(-1.3, -1.1, 6.0, 6.2, 0, 3.4, WHITE)]
    b += [wedge(7.4, 7.85, 0, 5, 5.5, 6.7, 9.0, milk), slab(1.15, 3.7, -1.9, -.9, 0, 1.6, "#8a7a78")] + fence(-2.6, 7.8, -4.7, "pales", "#a3583a", None, None, 1.4)
    bl("439564925", "Dom z loggią pod szerokim szczytem i białymi słupami, ul. Bluszczowa 15",
       "a cream house with a broad gable to the street under deep boarded eaves, a little white truss in its peak: at the left a loggia of "
       "two floors with level boards between white posts, at the right white windows in wide surrounds, a porch roof running down over the "
       "drive, a covered garden swing before the terrace, orange-brown pales along the pavement.", [22.9811197, 53.8348974], 7.8, 10.1,
       colors(milk, umber, WHITE, "#b8ad98", chimney="#8a4438"), 5.4, [flat([.2, 7.2, .3, 9.8], umber, 5.5)], b, mirror=False, party=False,
       low=[(-.5, 4.0, -.5, 2.3, .06), (-.5, 1.15, 2.3, 6.1, .06)], chimneys=[(5.4, 6.0, 10.3), (6.9, 4.8, 9.9)], outer=(), rear=[(2.5, 1.4, .9, 1.4), (5.5, 1.4, .9, 1.4), (3.6, 1.6, 6.5, 1.3)], facades=dict(left=holes((3.0, 1.0, 3.7, 1.1), (3.0, 1.0, 1.0, 1.2))))
    # 17
    peach17, red17, burnt = "#e5c4a4", "#a03a34", "#7a4636"
    wing, low = envelope(8.0, 10.9, 3.7, (4.7, 12.5), 1.12, (2.4, 9.3), 1.9, 1.1, -.4, peach17, red17, "#9a5a40", verge="#a8483e", ground=(3.0, burnt))
    b = wing + windows([(2.1, 1.5, 1.0, 2.5, 2, WHITE), (2.1, 1.6, 4.0, 5.4, 2, WHITE), (2.1, 1.5, 6.9, 8.2, 2, WHITE)], WHITE) + windows([(5.4, 1.5, 3.9, 5.5, 2), (5.4, 1.6, 6.7, 8.3, 2), (4.8, 1.0, 9.6, 10.5, 2)], WHITE, 1.9)
    b += [slab(4.0, 5.0, 1.84, 1.9, .1, 2.6, "#5d3a2c"), *rubble(((0, 1.9), (10, 1.9)), 6.6, 7.9, 3.35, 5.6, "#d9ccb2", ("#cdb692", "#d8c8a8", "#c2a984"), size=.3)] + deck(3.7, 7.9, 3.35, .0, 1.9, "iron", "#e2ded4") + deck(3.7, 8.7, 6.2, -.1, 1.9, "iron", "#e2ded4", "#c9a486")
    b += [slab(7.7, 8.0, -.1, .2, 0, 9.0, "#b98d70")] + flight(9.7, 7.9, .1, 3.35, .2, 1.4, "#a89a88", 12, "#4b4644")
    b += [dict(rect_m=[4.6 + .55 * k, 5.2 + .55 * k, -.35, .05], from_m=6.7, to_m=7.25, shape="bush", color="#a83a68", top="#5f7a44") for k in range(6)]
    b += [slab(8.4 + .8 * (k % 2), 9.4 + .8 * (k % 2), -1.6 - .4 * (k // 2), -.5 - .4 * (k // 2), 0, 2.4, "#7c9048")|dict(shape="bush", top="#9aa858") for k in range(3)] + fence(0, 11.5, -4.7, "iron", "#3a3634", REDB, (REDB, .35), 1.7)
    bl("439564955", "Brzoskwiniowy dom z czerwonym szczytem na końcu szeregu, ul. Bluszczowa 17",
       "a tall peach house at the end of the row, its ground floor faced with dark red-brown brick: a plain bay of white windows and beside "
       "it, under a wide red gable, two loggias with white iron and boxes of pink flowers on a brown pier, a brown door below, a vine at "
       "the stairs; iron panels between piers of red brick.", [22.9811844, 53.8348373], 8.0, 15.3, colors(peach17, red17, WHITE, "#6d3d32", chimney="#8a4a40"), 8.8,
       [par(0, 3.9, 0, 10.9, 8.8, 11.4, red17, peach17)], b, low=[(3.7, 9.2, -.8, 10.92, low), (-.5, 6.3, 10.92, 15.9, 5.2)], ground=(3.0, burnt), chimneys=[(1.4, 5.4, 12.2)], outer=[(3.5, 1.1, 4.1, 1.3), (7.5, 1.1, 4.1, 1.3)],
       rear=[(2.0, 1.4, .9, 1.4), (5.0, 1.4, .9, 1.4), (2.0, 1.4, 3.2, 1.3)], seen="the front, partly behind a spruce")

    # 19 to 25: the wing under a long front slope

    white19, ash19, steel, terra = "#eceae4", "#a5a4a2", "#474c52", "#a4532f"
    b = windows([(1.9, 1.4, 3.7, 5.2, 2), (1.8, 1.7, 6.3, 7.4, 2, WHITE)], WHITE) + [slab(1.4, 2.5, -.05, 0, .1, 2.2, "#6d4a36"), slab(1.5, 2.4, -.08, 0, 1.5, 2.1, "#4b4a48")]
    b += pane(5.8, 2.7, 3.1, 5.2, "#8a5a44", 3, d=1.6) + deck(4.0, 7.85, 2.95, .0, 1.6, "pales", "#85807c", "#c9c5bc")
    b += [slab(4.0, 7.9, 1.55, 1.6, 2.95, 6.6, ash19), slab(4.1, 7.8, .75, 1.6, 0, 2.78, "#8f8e8c")] + gate(5.6, 2.5, 2.3, terra, d=.75) + [slab(4.55 + .32 * k, 4.8 + .32 * k, .64, .67, 1.75, 2.15, "#3f3a38") for k in range(7)] + [slab(5.58, 5.62, .64, .67, .05, 2.3, "#6d3a24")]
    b += fence(0, 11.5, -4.7, "pales", "#6e3028", "#d9d6cd", ("#9a5448", .1), 1.5)
    slope_house(bl, "439564814", "Biały dom z ceglastą bramą garażu, ul. Bluszczowa 19",
                "the left half of a pair of another design of the estate: by the party wall a white bay of plain windows, beside it a wing whose "
                "graphite roof falls from the ridge far down to the street over a loggia with grey upright boards, and under it a double garage "
                "door of terracotta panels with small panes.", [22.9813766, 53.8345943], 7.9, 10.5, 4.0, 1.6, white19, steel, 8.0, 6.5, 9.9, b, flush=True, mirror=True, wing_wall=ash19,
                ground=(2.4, "#97938f"), cols=colors(white19, steel, WHITE, "#8a8784", chimney="#8a8a88"), chimneys=[(4.4, 5.6, 10.7)], outer=[(4.0, 1.0, 3.8, 1.2), (7.6, 1.0, 3.8, 1.2)], seen="the front, its left part behind blue spruces")
    grass21, mint = "#e8e7dc", "#a9b691"
    b = [slab(0, 3.6, -.03, 0, 0, 2.7, mint), slab(3.0, 3.62, -.035, 0, 2.7, 7.8, mint)] + [slab(2.6 - .3 * k, 2.72 - .3 * k, -.03, 0, 2.7, 7.8, mint) for k in range(2)] + windows([(1.5, 1.6, 6.3, 7.5, 2, "#6d4030"), (1.5, 1.7, .9, 2.3, 2), (1.5, 1.8, 3.8, 5.3, 2)], "#8a5030")
    b += windows([(5.8, 1.9, .8, 2.3, 2), (5.8, 2.0, 3.6, 5.2, 2)], "#8a5030", .7) + [slab(4.8, 6.8, .56, .6, 4.75, 5.3, "#5d3a2c")] + [dict(rect_m=[5.0 + .4 * k, 5.5 + .4 * k, .2, .6], from_m=.45, to_m=.9, shape="bush", color="#a83a48", top="#6f8a50") for k in range(4)]
    S21 = ((7.9, .8), (7.9, 10.4))
    b += window_on(S21, 3.0, .9, 6.2, 7.5, "#6d4030") + window_on(S21, 5.2, .9, 6.2, 7.5, "#6d4030") + [sheet(7.9, 9.5, 3.0, 6.4, 4.2, 3.1, steel, "t", over=.15), slab(9.3, 9.42, 3.1, 3.2, 0, 3.0, "#6d4030"), slab(9.3, 9.42, 6.2, 6.3, 0, 3.0, "#6d4030")]
    b += [slab(7.9, 9.2, 3.2 + .3 * k, 3.5 + .3 * k, -.2, .18 * (k + 1), "#b9b5ac") for k in range(8)] + foliage([[-.3, 4.4, 0, 5.4]], d=-3.6, size=.8, colors=("#6f8a3c", "#7c9648", "#62803a")) + fence(0, 11, -4.6, "iron", "#4a4a4c", None, ("#8d8a86", .1), 1.5)
    slope_house(bl, "439564848", "Biało-zielony dom za szpalerem tuj, ul. Bluszczowa 21",
                "the right half of the pair with no. 19: white panels between pale green bands and foot, frames of golden oak with a brown "
                "roller blind, flowers under the windows, the wing under a graphite roof with a skylight, a porch roof over the side door; the plain "
                "bay stands behind a row of tall thujas.", [22.9814130, 53.8345273], 7.9, 10.4, 3.65, .7, grass21, steel, 7.8, 5.9, 9.7, b, cols=colors(grass21, steel, "#8a5030", mint, chimney="#8a8a88"),
                ground=(2.7, mint), chimneys=[(1.2, 5.6, 10.6)], outer=[(7.8, 1.0, 1.0, 1.2)], seen="the wing and the right side")
    dove, brick23, navy = "#aeb0b8", "#8a5444", "#3f4850"
    b = windows([(2.6, 1.7, 6.3, 7.6, 2, "#5a4a44"), (2.6, 1.7, 3.6, 5.2, 2, WHITE), (2.6, 1.6, .9, 2.3, 2, WHITE)], WHITE) + windows([(5.9, 1.7, .6, 2.4, 2, "#d8d0b8"), (5.9, 1.7, 3.3, 5.2, 2, WHITE)], WHITE, 1.7)
    b += deck(4.5, 7.7, 3.0, -.0, 1.7, "boards", navy, "#e8e6e0") + foliage([[4.5, 7.8, 3.5, 4.35]], d=-.12, size=.42, colors=("#c890a8", "#d8a8bc", "#8a9a60", "#b87898")) + [slab(4.5, 7.7, 1.66, 1.7, 0, .7, brick23, pattern="brick")]
    S23 = ((7.9, 1.7), (7.9, 10.4))
    b += window_on(S23, 4.0, .8, 4.0, 5.3, "#54586a") + window_on(S23, 4.0, .8, 6.6, 7.8, "#54586a") + [slab(7.9, 9.2, 3.2, 6.0, 0, 2.6, "#c3c5ca"), slab(7.9, 9.4, 3.0, 6.2, 2.6, 2.75, "#d9d8d4"), slab(8.2, 9.0, 3.16, 3.2, .1, 2.2, "#3f3a3a"), slab(9.2, 9.24, 3.6, 4.4, .6, 2.1, "#4d5a62")]
    b += [slab(4.5, 7.9, -.1, -.04, 6.05, 6.13, navy)] + foliage([[.2, 4.2, 0, 4.6]], d=-3.4, size=.75, colors=("#7c8a3c", "#8a9a48", "#62803a")) + fence(0, 11.5, -4.6, "iron", "#4a4a4c", None, ("#8d8a86", .1), 1.5)
    slope_house(bl, "440050030", "Gołębioszary dom z balkonem pełnym kwiatów, ul. Bluszczowa 23",
                "the left half of the next pair: dove grey, the plain bay white behind thujas, the wing under a steep graphite roof with a snow "
                "guard, a loggia whose dark boards are hidden behind a long box of pink flowers, a side porch with a dark door, a strip of brick at the foot.",
                [22.9814503, 53.8343890], 7.9, 10.4, 4.5, 1.7, dove, navy, 8.0, 5.7, 9.4, b, mirror=True, wing_wall=dove, cheek=False, cols=colors(dove, navy, WHITE, brick23, chimney="#8a8a88"), chimneys=[(1.2, 5.6, 10.3)], outer=[(8.0, 1.0, 1.0, 1.2)], seen="the front and the left side")
    lime25, soot = "#cfcf9d", "#46444a"
    b = [slab(0, 3.83, -.03, 0, 2.6, 7.95, "#efede6")] + windows([(1.7, 1.2, 6.2, 7.4, 2), (1.7, 1.2, 3.9, 5.2, 2), (1.7, 1.3, .9, 2.2, 2)], WHITE) + windows([(5.9, 1.4, 3.1, 5.1, 2), (5.8, 1.6, .9, 2.2, 2)], WHITE, 2.3)
    b += deck(3.8, 7.75, 2.95, .1, 2.3, "boards", "#4d3a34", "#c9c5a4") + posts((3.95, 7.6), .15, 5.75, "#5a3a30", .13) + posts((7.55,), .15, 2.8, "#cfcf9d", .25)
    S25 = ((7.8, 2.3), (7.8, 10.4))
    b += window_on(S25, 5.5, .8, 6.2, 7.3, WHITE) + [sheet(7.8, 8.9, 3.0, 9.4, 1.9, 5.0, "#5a5d62", over=.1), wedge(7.82, 8.8, 3.0, 9.4, 0, 1.8, 4.9, "#a9adb0", pattern="timber_upright")]
    b += foliage([[-.2, 4.3, 0, 3.0]], d=-3.7, size=.7, colors=("#6f8a3c", "#7c9648", "#5f7438", "#7a8a40")) + fence(0, 11.5, -4.7, "pales", "#3c3532", "#d9d6cd", ("#77736e", .35), 1.55) + [slab(.0 + 11.5 * k / 4 - .27, 11.5 * k / 4 + .27, -4.97, -4.43, 1.67, 1.8, "#a5483c") for k in range(5)]
    slope_house(bl, "440050226", "Dom z loggią na słupkach i bocznymi schodami pod dachem, ul. Bluszczowa 25",
                "the right half of the pair with no. 23: the plain bay white, the wing pale lime green under a graphite roof with a snow guard, a "
                "deep loggia with dark boards between thin brown posts, and along the side the stairs under their own grey lean-to; a clipped "
                "hedge and black pales between white brick piers with red caps.", [22.9814771, 53.8343198], 7.8, 10.4, 3.83, 2.3, lime25, soot, 7.9, 5.6, 9.2, b, wing_wall=lime25, cheek=False, behind=[(-.5, 8.5, 10.4, 15, 2.8)],
                cols=colors(lime25, soot, WHITE, "#a5a684", chimney="#6a6a6c"), chimneys=[(3.0, 5.4, 10.0)], outer=[(6.2, .8, 6.2, 1.1)], seen="the front and the right side")
    # 27 and 29
    rose, pale29, brick29 = "#e6cbbd", "#b7cfa3", "#a9604a"
    b = windows([(2.2, 1.5, 6.9, 8.2, 2), (5.6, 1.4, 6.9, 8.2, 2), (2.2, 1.5, 4.2, 5.7, 2), (5.6, 1.5, 4.2, 5.7, 2), (2.2, 1.5, 1.1, 2.6, 2), (5.8, 1.4, 1.1, 2.6, 2)], WHITE)
    b += [slab(0, 7.92, -.035, 0, 3.0, 3.1, "#c08a78"), slab(6.6, 7.5, -.05, 0, 2.75, 2.95, "#5a4a44")] + fence(0, 10.5, -4.7, "pales", "#8a3a30", "#d9d6cd", ("#d3a99a", .45), 1.55)
    b += [slab(t - .86, t + .86, -.03, 0, y - .13, y + z, "#f0ece4") for t in (2.2, 5.6) for y, z in ((6.9, 1.4), (4.2, 1.6))]
    bl("440050106", "Różowy dom z białymi oknami, ul. Bluszczowa 27",
       "the left half of a plain pair: a cube of three storeys in old rose, six windows in white surrounds in even rows, a thin red line over "
       "the ground floor, a brown gutter.", [22.9815200, 53.8341761], 7.9, 10.4, colors(rose, "#6a4a40", WHITE, "#d3a99a", chimney="#8a5a4a"), 9.2, [par(0, 7.9, 0, 10.4, 9.2, 10.9, "#6a4a40", rose, (0, .35))], b,
       mirror=True, chimneys=[(1.2, 5.6, 11.7)], outer=[(2.5, 1.1, 6.9, 1.2), (2.5, 1.1, 4.2, 1.3), (7.0, .9, 4.2, 1.2), (4.8, .9, .2, 2.1), (7.0, .8, 1.0, .9)], rear=[(2.2, 1.4, 4.2, 1.4), (5.6, 1.4, 4.2, 1.4), (2.2, 1.4, 6.9, 1.3), (5.6, 1.4, 6.9, 1.3)], seen="the front and the left side")
    b = windows([(2.7, 1.3, 7.1, 8.3, 2), (5.2, 1.4, 7.1, 8.3, 2), (3.0, 1.4, 4.3, 5.7, 2), (5.7, 1.4, 4.3, 5.7, 2), (2.6, 1.5, 1.6, 2.7, 2), (6.4, .9, 1.7, 2.7, 1)], "#8a4a34") + [slab(-.0, 8.12, -.04, 0, 0, 3.05, brick29, pattern="brick")]
    b += [slab(8.1, 8.14, 0, 9.8, 0, 3.05, brick29, pattern="brick")] + fence(0, 12, -4.7, "iron", "#8a6a50", "#a97e66", ("#b4654a", .75), 1.7, 3.0) + [slab(12 * k / 4 - .28, 12 * k / 4 + .28, -4.98, -4.42, 1.82, 1.98, "#a8322c") for k in range(5)]
    bl("440049983", "Jasnozielony dom na ceglanym parterze, ul. Bluszczowa 29",
       "the right half of the pair with no. 27, its roof a little higher: pale green over a ground floor of brick-red tiles laid as brick, "
       "brown frames, a deep brown eave, a fence of iron panels between brown piers with bright red caps.", [22.9815331, 53.8341044], 8.1, 9.8, colors(pale29, "#5d3a34", "#8a4a34", brick29, chimney="#8a5a4a"), 9.35,
       [par(0, 8.1, 0, 9.8, 9.35, 11.1, "#5d3a34", pale29, (0, .5))], b, plinth=.02, chimneys=[(1.8, 5.2, 11.9)], over=.6, outer=[(2.6, 1.1, 4.3, 1.3, "#8a4a34"), (7.0, 1.0, 4.3, 1.3, "#8a4a34"), (4.8, .9, 7.1, 1.1, "#8a4a34")], rear=[(2.2, 1.4, 4.2, 1.4), (5.6, 1.4, 4.2, 1.4), (2.2, 1.4, 6.9, 1.3), (5.6, 1.4, 6.9, 1.3)])

    # --- Bluszczowa, the western side, and the pair on Storczykowa behind the corner.
    pearl, mud, fog = "#cfcdc6", "#7d766c", "#a9a392"
    b = windows([(2.1, 1.9, 6.2, 7.5, 2), (2.1, 1.9, 3.5, 4.9, 2), (2.1, 1.9, .8, 2.1, 2, WHITE)], "#8a5030") + windows([(5.9, 1.3, 5.7, 7.6, 2), (5.6, .5, 8.9, 9.6, 1), (5.8, 1.4, 3.1, 4.9, 2)], "#4a5058", 1.3)
    b += deck(4.35, 8.4, 5.4, -.4, 1.3, "boards", "#4a3a34", "#c9c5bc") + deck(4.35, 8.2, 2.85, -.2, 1.3, "boards", "#4a3a34", "#a9a59c")
    b += [dict(rect_m=[4.4 + .5 * (k % 3), 5.4 + .5 * (k % 3), -2.6 + .5 * (k % 2), -1.6 + .5 * (k % 2)], from_m=.1 + 1.0 * k, to_m=1.6 + 1.0 * k, shape="bush", color=("#5f8038", "#6d8f42")[k % 2], top="#7a9c4c") for k in range(6)]
    b += foliage([[0, 10.5, 0, 1.6]], d=-5.6, size=.6, colors=("#5f8038", "#6d8f42", "#54722f"))
    st = street("ulica Storczykowa")
    pair_house(st, "440049860", "Szary dom w bluszczu ze stromym szczytem, ul. Bluszczowa 2A",
               "the left half of a pair on Storczykowa of the design with the tall lopsided gable: pale grey, frames of golden oak in the plain "
               "bay, dark boards on the loggias, the foot lost in ivy that climbs the poles in front, brown ribbed sheet on the roof.",
               [22.9795516, 53.8357330], 7.8, 10.3, 4.35, (6.15, 11.7), 1.5, (4.2, 8.7), 1.3, 1.1, pearl, "#6a4a3c", "#5a4438", 8.4, 10.8, b, mirror=True, flush=True, ground=(2.5, mud),
               cols=colors(pearl, "#6a4a3c", "#8a5030", mud, chimney="#5a4a44"), chimneys=[(2.6, 5.2, 11.6)], outer=side)
    b = windows([(2.2, 1.9, 6.2, 7.5, 2), (2.2, 1.9, 3.5, 4.9, 2), (2.2, 1.9, .7, 2.1, 3)], "#4d3a30") + windows([(5.9, 1.3, 6.2, 7.5, 2), (5.8, 1.4, 3.4, 4.9, 2), (5.8, 1.5, .8, 2.2, 2)], "#4d3a30", 1.3)
    b += [face(((0, 1.3), (10, 1.3)), [(6.2, 9.0), (7.0, 9.0), (6.6, 9.7)], WHITE, out=.05), face(((0, 1.3), (10, 1.3)), [(6.35, 9.08), (6.85, 9.08), (6.6, 9.52)], GLASS, out=.08)]
    b += [slab(4.4, 9.4, -.3, 1.3, 5.2, 5.4, "#8f887a"), slab(4.4, 7.9, -.1, 1.3, 2.6, 2.8, "#8f887a"), slab(7.9, 8.15, -.25, 0, 0, 5.2, "#6d675e")] + fence(0, 12, -6, "pales", "#4a3a34", CREAMB)
    pair_house(st, "440049831", "Niedokończony szary dom z pustymi loggiami, ul. Bluszczowa 2",
               "the right half of the pair, still in bare grey-green plaster: dark brown frames, a barred cellar window, the slabs of the two "
               "loggias without balustrades on a square pillar, a little triangular window in the tall gable.",
               [22.9794350, 53.8357464], 7.8, 10.3, 4.4, (6.35, 11.6), 1.4, (4.25, 8.7), 1.3, 1.6, fog, "#6a4038", "#8a7a68", 8.4, 10.8, b, flush=True, ground=(2.5, "#77706a"),
               cols=colors(fog, "#6a4038", "#4d3a30", "#77706a", chimney="#5a4a44"), chimneys=[(1.2, 5.2, 11.4)], outer=side)

    # 4: the corner house with the broken gable, seen from Storczykowa
    pewter, khaki, umb4, ging = "#abaaa3", "#87805f", "#4a3a34", "#b0683a"
    b = [body([(0, 5.9), (3.45, 5.9), (3.45, 9.35), (0, 7.2)], 1.2, 12.3, "#c9c5ba"), body([(3.4, 5.9), (9.9, 5.9), (9.9, 7.3), (3.4, 10.45)], 1.2, 13, pewter), body([(3.4, 3.65), (9.9, 3.65), (9.9, 7.3), (3.4, 10.45)], 0, 1.2, pewter)]
    b += [pitch(-.8, 6.72, 3.4, 9.4, -.5, 12.7, umb4, .16), pitch(3.35, 10.5, 10.8, 6.9, -.5, 13.4, umb4, .16), pitch(-.8, 6.55, 3.4, 9.23, -.55, -.5, umb4, .32), pitch(3.35, 10.33, 10.8, 6.73, -.55, -.5, umb4, .32)]
    b += [p for t, w_, y0, y1, d in ((5.7, 1.0, 7.2, 8.0, 0), (8.2, 1.8, 5.0, 6.4, 0), (8.2, 1.8, 2.0, 3.5, 0), (1.95, 2.1, 4.1, 6.4, 1.2), (1.9, 2.0, 2.1, 3.4, 1.2)) for p in [slab(t - w_ / 2 - .28, t + w_ / 2 + .28, d - .03, d, y0 - .25, y1 + .25, khaki), *pane(t, w_, y0, y1, umb4, 2, d=d - .03)]]
    b += [slab(3.4, 3.75, -.04, 0, 3.65, 10.1, khaki), slab(9.6, 9.92, -.04, 0, 0, 7.1, khaki), slab(3.35, 3.7, -.0, 1.2, 1.5, 3.65, "#8a4f3c", pattern="brick"), slab(4.2, 5.4, 1.14, 1.2, 1.55, 3.55, "#3f302c"), slab(5.5, 5.95, 1.13, 1.2, 2.6, 3.3, umb4)]
    b += deck(-.2, 3.4, 4.05, .0, 1.2, "boards", umb4, "#d0ccc0") + [slab(-.2, 6.6, -.9, 1.2, 1.3, 1.5, SLAB)] + fins(-.15, 6.5, -.83, 1.5, .85, "boards", umb4) + flight(10.0, 6.6, .1, 1.5, -.9, -.05, "#8f8a82", 7, umb4)
    b += [dict(rect_m=[-1.0 + 1.7 * k, 1.4 + 1.7 * k, -3.6, -1.2], from_m=0, to_m=2.3, shape="bush", color="#55793a", top="#668a42") for k in range(2)] + fence(-5, 16, -7.0, "pales", ging, "#7a6a64", ("#8d8a86", .15), 1.45, 3.5)
    st("440050130", "Dom z przełamanym szczytem, ul. Bluszczowa 4",
       "a house on the corner of Storczykowa whose gable is broken in two: the right slope climbs past the middle and stops in the air as a sharp "
       "step, the left one starts a metre lower over a loggia; grey render with olive-brown bands round the dark windows, a terrace with "
       "brown boards before the door and side stairs, orange-brown pales along both streets.", [22.9798812, 53.8356368], 9.9, 13.1, colors(pewter, umb4, umb4, "#8a8780", chimney="#6a5a52"), 6.0,
       [flat([.2, 9.7, 1.4, 12.0], umb4, 6.1)], b, party=False, low=[(-.5, 6.1, -.5, 1.2, .05)], chimneys=[(8.0, 6.0, 9.6)], outer=[(4.0, 1.2, 2.0, 1.3), (8.5, 1.2, 2.0, 1.3), (6.0, 1.2, 4.6, 1.2)],
       rear=[(2.5, 1.5, 2.0, 1.4), (7.0, 1.5, 2.0, 1.4), (6.0, 1.5, 5.0, 1.3)], facades=dict(left=holes((4.0, 1.2, 2.0, 1.3), (8.5, 1.2, 2.0, 1.3))), seen="the side to Storczykowa")

    # 6: the modernist house with fins
    ivory, bric, fin, lead = "#e0dac8", "#8a5648", "#4c443e", "#50504e"
    b = [slab(0, 10.5, -.03, 0, 2.2, 4.0, bric, pattern="brick"), slab(0, 10.5, -.06, 0, 4.0, 4.12, "#6d4438"), slab(-.1, 10.6, -.5, .1, 6.75, 7.0, "#55504a")]
    b += [p for t in (2.7, 6.0, 7.9) for p in [slab(t - .62, t + .62, -1.0, .8, 5.0, 7.75, ivory), sheet(t - .62, t + .62, -1.0, 2.6, 7.95, 7.6, "#46423e", over=.14, thick=.16), slab(t - .5, t + .5, -1.05, -1.0, 5.15, 7.45, "#4a3a30"), slab(t - .42, t + .42, -1.08, -1.0, 5.25, 7.35, "#6f86a0")]]
    b += [slab(t - .07, t + .07, -1.35, -1.2, 0, y, fin) for t, y in ((2.0, 7.9), (3.4, 7.9), (5.3, 7.9), (6.7, 7.9), (7.25, 7.9), (8.6, 7.9), (10.2, 6.9))]
    b += deck(2.0, 10.3, 2.3, -1.5, 0, "iron", "#3a3634", "#8a8278", 1.0) + [slab(4.3, 5.3, -.06, 0, 2.35, 4.0, "#5a3a2e")] + windows([(2.6, 1.7, 2.9, 3.6, 3), (7.2, 2.2, 2.9, 3.6, 4), (9.4, 1.0, 2.9, 3.6, 2), (.9, 1.1, 2.9, 3.6, 2)], "#4d3a30")
    b += [slab(4.0 + .0, 5.4, -1.5 - .3 * (k + 1), -1.5 - .3 * k, -.3, 2.3 * (8 - k) / 9, "#b3aca0") for k in range(8)] + pitch_rails(3.95, -1.5, -3.9, 2.3, .2, "#3a3634") + pitch_rails(5.45, -1.5, -3.9, 2.3, .2, "#3a3634")
    b += [slab(6.2, 9.6, -.06, 0, .1, 2.0, "#5d3a30", pattern="timber_upright"), slab(.2, 1.7, -.9, 0, 4.1, 4.25, SLAB), slab(.02, 1.75, -.04, 0, 4.3, 6.6, "#5a4a40")] + pane(.9, 1.2, 4.3, 6.3, "#4d3a30", 2, d=-.04) + fins(.2, 1.7, -.85, 4.25, .95, "iron", "#3a3634", .8)
    b += [dict(rect_m=[2.3 + 1.7 * k, 2.8 + 1.7 * k, -1.75, -1.35], from_m=2.7, to_m=3.4, shape="bush", color="#a84a78", top="#5f7a44") for k in range(5)] + fence(-1.5, 15.5, -4.2, "iron", "#35383c", "#b3a287", ("#b3a287", .3), 1.5)
    bl("440050175", "Modernistyczny dom ze stalowymi żebrami i szklanymi lukarnami, ul. Bluszczowa 6",
       "a long low modernist house unlike its neighbours: a ground floor over a basement garage, a floor of brown-red level boards or brick "
       "behind a gallery with flowers, above it an ivory wall from which three tall glazed boxes stand out through the roof, each held "
       "between dark steel posts that run from the ground to the top; steps with iron rails in the middle, a small loggia at the left.",
       [22.9801263, 53.8354924], 10.5, 11.5, colors(ivory, lead, "#4d3a30", "#a9a294", chimney="#4a4644"), 6.9, [par(0, 10.5, 0, 9.4, 6.9, 8.4, lead, ivory, (.1, .1))], b, party=False,
       low=[(3.5, 9.4, 9.45, 12, 5.9), (9.25, 11, 6.2, 9.5, 6.0)], over=.25, chimneys=[(1.6, 5.0, 9.3)], outer=[(1.8, 1.3, 4.6, 1.5), (4.0, 1.5, 2.7, .8), (4.2, 1.5, 1.0, .7)], rear=[(3.0, 1.5, 4.3, 1.4), (6.5, 1.5, 4.3, 1.4), (5.0, 1.5, 1.2, 1.2)],
       facades=dict(left=holes((3.0, 1.2, 4.5, 1.4), (7.0, 1.2, 4.5, 1.4))), seen="the front and the right side")

    # 8 and 10
    stone8, brown8, corr = "#c6bfaf", "#9b9284", "#7a4a40"
    b = windows([(1.6, 1.6, 6.6, 8.0, 2), (4.3, 1.7, 6.6, 8.0, 2), (1.6, 1.5, 4.0, 5.4, 2), (4.3, 1.7, 4.0, 5.4, 2), (4.4, 1.9, 1.0, 2.4, 2), (1.6, 1.5, 1.0, 2.4, 2)], "#94452f")
    b += [slab(5.85, 8.6, -.03, 0, 5.6, 6.6, stone8), slab(8.2, 8.55, -.25, .15, 0, 5.6, brown8), slab(8.2, 8.55, 4.0, 4.4, 0, 5.6, brown8), slab(8.2, 8.55, 8.2, 8.6, 0, 5.6, brown8)] + [slab(5.9, 8.2, 1.6, 6.8, 2.7, 2.9, SLAB)] + [slab(5.9, 8.2, 1.62, 1.68, 3.1 + .3 * k, 3.2 + .3 * k, "#5d3a30") for k in range(3)]
    b += [slab(5.8, 8.62, 0, 12.5, 5.45, 5.62, "#b9b2a4")] + foliage([[-.2, 3.4, 0, 3.4], [.2, 2.4, 3.2, 5.6]], d=-.3, size=.7, colors=("#4f6e34", "#5f8040", "#456030")) + fence(0, 6.4, -3.9, "pales", "#6a5a50", ORANGEB, ("#a77a52", .3), 1.4)
    b += [body([(5.85, 5.6), (8.6, 5.6), (8.6, 6.6), (5.85, 6.6)], 0, 12.5, stone8)] + window_on(((8.6, 0), (8.6, 12.5)), 3.5, 1.1, 6.9, 8.1, "#94452f") + window_on(((8.6, 0), (8.6, 12.5)), 9.0, 1.1, 6.9, 8.1, "#94452f")
    bl("440049969", "Szary dom w bluszczu na słupach podjazdu, ul. Bluszczowa 8",
       "the right half of a pair in rough grey render with red-brown windows, half covered with creeper: beside the plain bay the upper floor "
       "runs on under a lower slope of the red-brown roof, standing on square pillars over the drive; fence of weathered pales between "
       "piers of orange brick.", [22.9802892, 53.8353637], 8.6, 12.5, colors(stone8, "#6f3f3a", "#94452f", "#8f877a", chimney="#7a4a40"), 8.4,
       [par(0, 6.0, 0, 12.5, 8.4, 12.0, "#6f3f3a", stone8), par(6.0, 8.6, 0, 12.5, 6.7, 12.0, "#6f3f3a", stone8, (0, .4))], b, low=[(5.85, 9.3, -.7, 13, .05)], chimneys=[(1.0, 5.6, 13.1)], ground=(3.1, "#a39b8c"),
       rear=[(1.6, 1.4, 4.0, 1.4), (4.3, 1.4, 4.0, 1.4)], seen="the front and the right side")
    brickred = "#a5483a"
    b = [slab(0, 5.6, 0, .1, 5.55, 5.7, stone8), slab(.35, 5.55, -.04, 0, 5.7, 8.35, brickred)] + windows([(1.7, 1.6, 6.0, 7.8, 2), (4.2, 1.6, 6.0, 7.8, 2)], "#94452f", -.04)
    b += deck(.3, 5.6, 5.7, -.9, 0, "pales", "#eae6dc", "#d9d3c6", 1.0) + [sheet(.2, 5.7, -.95, .3, 8.2, 8.55, "#6f3f3a", over=.05)] + windows([(1.8, 1.4, 3.8, 5.0, 2), (4.6, 2.1, 3.8, 5.0, 3), (4.4, 2.0, 1.1, 2.0, 3), (1.8, 1.4, 1.1, 2.0, 2)], "#94452f")
    b += [slab(3.6, 5.5, -.9, 0, 2.45, 2.6, SLAB), slab(7.15, 8.65, 0, .02, 0, .02, SLAB)] + [body([(7.0, 5.2), (8.7, 5.2), (8.7, 6.7), (7.0, 6.7)], .0, 11.2, stone8), slab(8.35, 8.7, 0, .35, 0, 5.2, "#8a3f38")]
    b += [slab(7.15, 8.3, 2.6 - .3 * k, 2.9 - .3 * k, -.2, 2.3 - .25 * k, "#9a5a4c") for k in range(9)] + [slab(7.1, 8.6, 3.6, 4.0, 2.4, 5.2, brickred), slab(7.4, 8.3, 3.52, 3.6, 2.6, 4.7, "#5d2f28")]
    S10 = ((8.7, 0), (8.7, 11.2))
    b += [on(S10, 1.4, 2.6, 0, 9.0, brickred, out=.03)] + [p for s in (3.6, 6.0, 8.6) for y in (4.0, 7.4) for p in window_on(S10, s, .9, y, y + 1.2, WHITE)] + [slab(8.7, 9.6, 6.4, 7.6, 2.4, 2.55, SLAB)]
    b += foliage([[-.4, 1.6, 0, 6.0], [1.2, 3.2, 1.8, 4.6]], d=-.35, size=.65, colors=("#4f6e34", "#5f8040", "#456030")) + fence(0, 9.4, -3.9, "pales", "#a5403a", ORANGEB, ("#a77a52", .35), 1.45)
    bl("440050058", "Dom z czerwoną loggią i białymi sztachetami, ul. Bluszczowa 10",
       "the left half of the pair with no. 8: rough grey render, across the top floor a loggia painted brick-red behind upright white pales, "
       "red-brown windows, an outer bay standing on a red pier over the steps to the door, a red stripe up the side wall; red pales between "
       "piers of orange brick.", [22.9803588, 53.8352978], 8.7, 11.2, colors(stone8, "#7a4440", "#94452f", "#8f877a", chimney="#7a4a40"), 8.5,
       [par(0, 7.1, 0, 11.2, 8.5, 12.0, "#7a4440", stone8), par(7.1, 8.7, 0, 11.2, 7.0, 12.0, "#7a4440", stone8, (0, .4))], b, mirror=True, low=[(7.05, 9.6, -.7, 4.0, .05), (7.05, 9.6, 4.0, 11.9, 6.7)],
       ground=(2.5, "#a39b8c"), chimneys=[(.8, 5.6, 13.0)], rear=[(1.8, 1.4, 4.0, 1.4), (4.6, 1.4, 4.0, 1.4)], seen="the front and the left side")

    # 12 and 14
    def brow(way, name, what, anchor, w, depth, tm, wall, roof, decor, wing=0.0, inner=1.7, **more):
        """The third design: an outer wing under a roof falling steeply to the street with its eave over the ground floor, and by the party
        wall a bay set back with two balconies one over the other under a shallower slope."""
        b = [slab(0, tm, inner, depth - 1.2, 5.4, 7.75, wall)] + ([wedge(tm, w, wing, 4.4, 5.4, 5.45 + 5.75 * wing / (depth / 2), 10.0, wall)] if wing else [])
        bl(way, name, what, anchor, w, depth, more.pop("cols"), 5.55, [par(tm - .02, w, 0, depth, 5.55, 11.3, roof, wall, (0, .45)), par(0, tm, max(.0, inner - 1.25), depth - .6, 8.0, 11.3, roof, wall, (0, 0))],
           b + decor, over=.75, **more)

    plas, vio, planks, stonep = "#e2ddd0", "#6d5a60", "#8a6a55", "#8d7362"
    b = windows([(5.9, 1.5, 3.2, 4.6, 2)], "#7a4a38", 1.85) + gate(6.0, 2.4, 2.1, "#54444a", d=1.8) + windows([(1.9, 2.0, .6, 1.9, 2), (1.9, 2.1, 3.0, 4.9, 2), (1.9, 2.0, 5.9, 7.6, 2)], "#7a4a38", 1.2)
    b += deck(0, 3.6, 2.75, -.1, 1.2, "boards", planks, vio) + deck(0, 3.6, 5.45, .0, 1.2, "boards", planks, plas) + [slab(0, 3.6, 1.16, 1.2, 0, 2.15, vio)]
    b += [sheet(5.1, 8.3, .8, 4.4, 6.6, 10.1, "#28303d", over=0, thick=.17)]
    S12 = ((8.4, 0), (8.4, 10.8))
    b += [slab(8.4, 9.5, 2.4, 6.4, 5.5, 5.65, SLAB)] + [slab(9.42, 9.47, 2.45, 6.35, 5.75 + .25 * k, 5.87 + .25 * k, planks) for k in range(4)] + window_on(S12, 3.6, .9, 5.7, 7.7, "#7a4a38", across=1) + window_on(S12, 5.4, .8, 8.6, 9.6, WHITE) + [*rubble(S12, 2.0, 5.4, 2.0, 5.2, "#b9ab94", ("#a8957c", "#98856c", "#b5a68c"), size=.3), on(S12, 3.6, 4.7, 2.3, 4.5, "#6d3f30", out=.1)]
    b += fence(0, 11.5, -3.8, "pales", "#5d3a38", CREAMB, (CREAMB, .45), 1.6)
    brow("440049712", "Dom z panelami na opadającym dachu, ul. Bluszczowa 12",
         "the right half of a pair of a third design: an outer wing under a steep dark roof that comes down over the ground floor, a garage below "
         "and a brown window, solar panels on the slope; by the party wall a bay set back with two balconies of brown boards; the side "
         "entrance framed in stone under a small balcony.", [22.9804571, 53.8351716], 8.4, 10.8, 3.6, plas, "#4f4340", b, cols=colors(plas, "#4f4340", "#7a4a38", vio, chimney="#4f6a4a"), ground=(2.15, vio),
         wing=1.85, inner=1.2, low=[(-.5, 3.6, -.5, 1.2, .05), (-.5, 5, 10.85, 15, 2.6)], chimneys=[(.9, 5.6, 12.1)], rear=[(2.0, 1.4, 3.1, 1.4), (6.0, 1.4, 3.1, 1.4)], seen="the front and the right side")
    b = windows([(6.0, 1.7, 3.2, 4.7, 2)], "#7a4a38") + [*rubble(((0, 0), (10, 0)), 3.65, 8.28, 0, 2.1, "#a89c8e", FIELD), *rubble(((0, 1.7), (10, 1.7)), 0, 3.6, 0, 2.6, "#a89c8e", FIELD)] + gate(6.1, 2.3, 2.0, "#4d3038", d=-.07) + windows([(1.9, 1.3, 1.0, 2.0, 2)], "#7a4a38", 1.63) + windows([(1.8, 2.3, 2.9, 4.9, 2), (1.8, 2.2, 5.9, 7.6, 2)], "#7a4a38", 1.7)
    b += deck(0, 3.65, 2.75, .2, 1.7, "boards", planks, stonep) + deck(0, 3.65, 5.45, .3, 1.7, "boards", planks, plas)
    S14 = ((8.3, 0), (8.3, 10.9))
    b += [slab(8.3, 9.4, 2.4, 6.8, 5.5, 5.65, SLAB)] + [slab(9.3, 9.35, 2.45, 6.75, 5.75 + .25 * k, 5.87 + .25 * k, "#a89a8a") for k in range(4)] + window_on(S14, 3.6, .9, 5.7, 7.7, "#5d3a30", across=1) + window_on(S14, 5.4, 1.3, 6.4, 7.6, "#5d3a30") + window_on(S14, 5.6, .8, 8.6, 9.5, WHITE)
    b += window_on(S14, 9.0, .9, 3.4, 4.4, "#5d3a30") + window_on(S14, 8.6, .9, 6.0, 7.2, "#5d3a30") + [*rubble(S14, 2.2, 5.0, 2.15, 5.2, "#a89c8e", FIELD), *rubble(S14, 0, 10.8, 0, 2.1, "#a89c8e", FIELD, size=.55), on(S14, 3.2, 4.2, 2.3, 4.4, "#4d3028", out=.1)]
    b += [slab(8.35, 9.4, 3.0, 4.6, 2.05, 2.25, SLAB)] + [slab(8.45, 9.4, 3.0 - .32 * (k + 1), 3.0 - .32 * k, -.2, 2.2 * (8 - k) / 9, "#b9b0a0") for k in range(8)] + [slab(9.42, 9.47, .5, 4.6, 2.5 + .25 * k, 2.62 + .25 * k, "#c08a4a") for k in range(3)] + fence(0, 11, -3.8, "pales", "#5d3a38", CREAMB, (CREAMB, .45), 1.6)
    brow("440050181", "Dom na cokole z łamanego kamienia, ul. Bluszczowa 14",
         "the left half of the pair with no. 12: the same steep roof coming down over the ground floor, here of old patchy tiles; the foot "
         "and the entrance side faced with broken field stone in browns and reds, two balconies of brown boards, light wooden rails by the "
         "side steps, a balcony high in the side gable.", [22.9805473, 53.8351168], 8.3, 10.9, 3.65, "#d8d1c2", "#7f7472", b, mirror=True, cols=colors("#d8d1c2", "#7f7472", "#7a4a38", stonep, chimney="#7a5a50"),
         low=[(-.5, 3.65, -.5, 1.7, .05)], rear=[(2.0, 1.4, 3.1, 1.4), (6.0, 1.4, 3.1, 1.4)], seen="the front and the left side")

    # 16 and 18: two gables
    def twin_gable(way, name, what, anchor, w, depth, tm, wall, roof, decor, ridge=12.0, end=None, **more):
        bl(way, name, what, anchor, w, depth, more.pop("cols"), 8.0, [par(0, tm + .3, 0, depth, 8.0, 10.6, roof, wall), gable([tm, end or w, 0, depth], ridge, 8.0, roof, wall, verge=[.35, .3])], decor, over=.3, **more)

    dust, brick16, salmon = "#cbc0b8", "#8f5045", "#cf9a7c"
    b = windows([(1.4, 1.6, 6.1, 7.5, 2), (3.6, .8, 6.1, 7.5, 1), (6.3, 1.7, 6.7, 7.5, 2), (1.4, 1.6, 3.2, 4.7, 2), (3.7, .9, 3.2, 4.7, 1), (6.4, 1.7, 3.9, 4.6, 3), (5.8, .9, 9.2, 9.9, 1)], WHITE)
    b += [slab(-.0, 8.02, -.04, 0, 0, 2.1, brick16, pattern="brick"), slab(8.0, 8.04, 0, 8.6, 0, 2.1, brick16, pattern="brick")] + windows([(3.7, .9, .5, 1.8, 1), (6.5, 1.5, .8, 1.8, 2)], WHITE, -.03)
    b += [slab(5.5, 7.5, -.32, -.02, .55, .7, "#7a6a5c")] + [dict(rect_m=[5.5 + .4 * k, 6.0 + .4 * k, -.35, -.05], from_m=.65, to_m=1.05, shape="bush", color="#b03a48", top="#6f8a50") for k in range(5)] + [dict(rect_m=[4.6 + .5 * k, 5.4 + .5 * k, -1.6, -.8], from_m=0, to_m=1.0, shape="bush", color="#a85a90", top="#c080a8") for k in range(3)]
    b += [dict(rect_m=[1.2, 3.4, -3.0, -1.0], from_m=.2, to_m=2.6, shape="bush", color="#6d8f3c", top="#7f9f48")] + fence(0, 11, -4.0, "iron", "#2f3135", None, ("#a9a69e", .25), 1.5)
    twin_gable("440050010", "Szary dom z wąskimi oknami i ceglanym cokołem, ul. Bluszczowa 16",
               "the right half of a pair under two pointed front gables: smooth grey-pink render without a balcony, narrow and wide windows of white "
               "frames set at different heights, a foot of dark red brick with pots of geraniums, a tall chimney by the party wall.", [22.9806798, 53.8349980], 8.0, 10.1, 4.15, dust, "#5a4a46", b,
               cols=colors(dust, "#5a4a46", WHITE, brick16, chimney="#7a4a44"), plinth=.02, chimneys=[(.5, 4.8, 12.0)], outer=[(3.0, .8, 4.0, .8), (6.5, .9, 3.5, 1.2), (6.5, .9, 6.3, 1.1), (4.5, 1.0, .2, 2.0)], rear=[(2.0, 1.4, 3.4, 1.4), (6.0, 1.4, 3.4, 1.4)])
    b = windows([(1.9, 1.5, 6.1, 7.5, 2), (3.9, .9, 6.1, 7.4, 1), (6.0, 1.6, 6.7, 7.3, 2), (1.9, 1.5, 3.2, 4.7, 2), (3.9, .9, 3.2, 4.7, 1), (6.0, 1.5, 3.9, 4.6, 2), (5.7, .9, 9.2, 9.8, 1)], WHITE) + windows([(2.0, 1.5, .6, 1.8, 2), (6.3, 1.5, .6, 1.8, 2)], WHITE)
    b += [slab(8.9, 10.3, 3.0, 6.2, 2.5, 2.62, "#3f3f42"), slab(8.9, 9.0, 3.4, 4.3, .2, 2.3, "#5d3a2c")] + [dict(rect_m=[1.0 + 1.5 * k, 3.2 + 1.5 * k, -3.2, -1.0], from_m=.1, to_m=3.4 - .3 * k, shape="bush", color="#5f8038", top="#6d8f42") for k in range(4)]
    b += fence(0, 12, -4.0, "iron", "#5a3f38", None, ("#9a6a58", .25), 1.5)
    twin_gable("440049584", "Łososiowy dom z ostrym szczytem, ul. Bluszczowa 18",
               "the left half of the pair with no. 16, the same design in salmon render: pointed gable, tall chimney of dark tiles at the party "
               "wall, lilacs before the windows.", [22.9807497, 53.8349338], 8.9, 10.1, 3.8, salmon, "#5a4644", b, ridge=12.1, end=7.6, mirror=True, low=[(7.62, 9.4, 3.0, 5.8, 6.0)],
               cols=colors(salmon, "#5a4644", WHITE, "#a87860", chimney="#6a6a72"), chimneys=[(.6, 4.8, 12.3)], outer=[(2.0, .9, 3.5, 1.2)], rear=[(2.0, 1.4, 3.4, 1.4), (6.0, 1.4, 3.4, 1.4)], seen="the front, its lower part behind lilacs")

    # 20 and 22: the cream pair with little gables
    butter, apricot, cocoa = "#e3cf9e", "#dcae74", "#544541"
    def little(way, name, what, anchor, w, depth, g0, g1, peak, decor, **more):
        """A bay with its own little gable standing out before a wall under a roof with its ridge along the street."""
        b = [slab(g0, g1, -.02, .3, 5.6, 7.1, apricot), slab(g0, g1, -.02, .1, 0, 5.6, butter), body([(g0, 7.1), (g1, 7.1), (g1, 7.9), ((g0 + g1) / 2, peak - .05), (g0, 7.9)], 0, 4.6, apricot)]
        b += [pitch(g0 - .5, 7.45, (g0 + g1) / 2, peak, -.45, 1.9, cocoa), pitch((g0 + g1) / 2, peak, g1 + .5, 7.45, -.45, 1.9, cocoa)]
        k = (peak - 7.45) / ((g1 - g0) / 2 + .5)                              # further back only what stands above the main roof
        b += [pitch(g0, 7.45 + .5 * k, (g0 + g1) / 2, peak, 1.9, 4.8, cocoa), pitch((g0 + g1) / 2, peak, g1, 7.45 + .5 * k, 1.9, 4.8, cocoa)]
        c = (g0 + g1) / 2
        b += [face(((0, 0), (10, 0)), [(c - 1.05, 7.35), (c + 1.05, 7.35), (c + 1.05, 7.85), (c, 8.75), (c - 1.05, 7.85)], WHITE, out=.06, near=.02), face(((0, 0), (10, 0)), [(c - .97, 7.42), (c + .97, 7.42), (c + .97, 7.8), (c, 8.65), (c - .97, 7.8)], GLASS, out=.09, near=.05)] + [slab(c + o - .03, c + o + .03, -.12, -.05, 7.4, 8.1, WHITE) for o in (-.35, .35)]
        bl(way, name, what, anchor, w, depth, colors(butter, cocoa, WHITE, "#b9895a", chimney="#b9895a"), 6.95, [par(0, w, 1.15, depth, 6.95, 10.5, cocoa, butter, (0, .5))], b + decor, over=.55, **more)

    b = windows([(4.9, 1.1, 3.8, 5.8, 1), (1.5, 1.0, 4.4, 5.8, 1), (4.9, 1.2, 1.2, 2.5, 2), (1.6, .9, 1.4, 2.6, 1)], WHITE)
    b = windows([(4.9, 1.1, 3.6, 5.6, 1), (4.9, 1.2, 1.0, 2.4, 2)], WHITE, -.02) + windows([(1.6, 1.0, 4.4, 5.8, 1)], WHITE, 1.15) + rail(4.25, 5.55, -.2, 3.6, .95, "#7a4a3c", .13, ends=.15) + [dict(rect_m=[4.3 + .4 * k, 4.8 + .4 * k, -.4, -.1], from_m=4.3, to_m=4.8, shape="bush", color="#8a3a48", top="#5f7a44") for k in range(3)]
    b += foliage([[3.4, 8.0, 0, 3.0]], d=-2.6, size=.7, colors=("#6f8a3c", "#8a9a48", "#5f7438")) + fence(0, 10.5, -4.0, "iron", "#4f7a68", None, ("#a8604e", .35), 1.5)
    little("440049629", "Kremowy dom z trójkątnym oknem w szczycie, ul. Bluszczowa 20",
           "the right half of a cream pair: a bay under its own little gable, its top storey and the band below the eave apricot, a wide five-sided "
           "window in the peak and a glazed door with an iron rail and flowers under it, dark brown tiles on the main roof.", [22.9808584, 53.8348020], 7.1, 12.4, 3.15, 6.6, 9.7, b,
           chimneys=[(.6, 5.6, 11.4)], outer=[(4.0, 1.0, 1.2, 1.2), (8.0, 1.0, 1.2, 1.2), (6.4, 1.1, 4.2, 1.3), (6.4, .8, 7.3, 1.1)], rear=[(2.0, 1.4, 1.1, 1.4), (5.0, 1.4, 1.1, 1.4), (3.5, 1.4, 4.2, 1.3)], seen="the front above a hedge")
    b = windows([(5.25, 1.1, 3.6, 5.6, 1), (5.2, 1.2, 1.0, 2.4, 2)], WHITE, -.02) + windows([(1.8, .9, 4.4, 5.7, 1), (1.5, .9, 1.4, 2.6, 1)], WHITE, 1.15) + rail(4.6, 5.9, -.2, 3.6, .95, "#c9a88c", .13, ends=.15)
    b += [slab(2.9, 3.3, .2, .35, 0, 3.0, apricot), sheet(1.9, 3.6, -.6, 1.15, 3.1, 4.0, cocoa, over=.1), slab(2.3, 3.2, 1.07, 1.15, .3, 2.5, "#6d4a38")] + foliage([[2.2, 8.0, 0, 2.7]], d=-2.6, size=.7, colors=("#6f8a3c", "#7c9648", "#5f7438")) + fence(0, 12, -4.0, "iron", "#4f7a68", None, ("#a8604e", .35), 1.5)
    little("440049627", "Kremowy dom z daszkiem nad wejściem, ul. Bluszczowa 22",
           "the left half of the pair with no. 20: the same cream bay with an apricot top and a five-sided window in its little gable, a white rail "
           "before the glazed door, a small steep porch roof between the two halves, a clipped hedge behind a green iron gate.", [22.9809088, 53.8347456], 7.5, 11.2, 3.6, 6.95, 9.9, b, mirror=True,
           chimneys=[(.6, 5.4, 11.4)], outer=[(4.0, 1.0, 1.2, 1.2), (8.0, 1.0, 1.2, 1.2), (6.0, 1.1, 4.2, 1.3), (6.0, .8, 7.3, 1.1)], rear=[(2.0, 1.4, 1.1, 1.4), (5.0, 1.4, 1.1, 1.4), (3.5, 1.4, 4.2, 1.3)], seen="the front above a hedge")

    # 26 and 28
    ecru, taupe, plum = "#ddd3bf", "#a59a90", "#5d3a44"
    b = windows([(6.3, 1.8, 3.3, 4.7, 2)], "#6a4034") + windows([(1.9, 1.0, 5.9, 7.0, 1), (1.8, 1.4, 3.1, 4.4, 2)], "#6a4034", 1.1)
    b += [slab(5.4, 7.2, -.05, 0, 1.2, 1.3, "#6d4a40"), sheet(-.2, 3.8, -.6, 1.1, 4.6, 5.2, "#5d4038", over=.1), slab(3.72, 8.3, -.04, 0, 0, 1.9, "#4a3438"), slab(.4, 1.4, 1.02, 1.1, 2.0, 4.1, "#5d3a2c")] + gate(6.6, 2.5, 1.8, "#3a2a30", d=-.04) + [slab(.0, 3.7, -.5, 1.1, 1.75, 1.95, SLAB)] + [slab(1.6, 3.4, -.5 - .29 * (k + 1), -.5 - .29 * k, -.2, 1.9 * (7 - k) / 8, "#b9b0a2") for k in range(7)]
    b += [dict(rect_m=[.2 + 1.2 * k, 2.4 + 1.2 * k, -3.0 + .4 * (k % 2), -1.0 + .4 * (k % 2)], from_m=.2, to_m=4.6 - .7 * k, shape="bush", color="#55743a", top="#66883f") for k in range(3)] + fence(0, 12, -3.9, "pales", "#3f3034", CREAMB, ("#8d8a86", .1), 1.55)
    bl("440050028", "Beżowy dom pod dachówką z garażem w piwnicy, ul. Bluszczowa 26",
       "the right half of a low pair: a beige outer bay under dark tiles with one brown window over a cellar garage behind dark boards, a "
       "recessed part with a small window and a porch roof shared with no. 28, a tall dark chimney; bushes hide most of the ground floor.",
       [22.9810702, 53.8345258], 8.3, 11.4, colors(ecru, cocoa, "#6a4034", "#4a3438", chimney="#5a4440"), 6.55, [par(0, 3.75, 1.0, 11.4, 7.3, 10.0, cocoa, ecru), par(3.7, 8.3, 0, 10.6, 6.6, 10.0, cocoa, ecru, (0, .55))], b + [slab(0, 3.75, 1.1, 9.8, 6.5, 7.3, ecru)], over=.5,
       low=[(-.5, 3.7, -.5, 1.1, .05), (3.7, 9, 10.62, 12, 5.5)], chimneys=[(5.0, 5.2, 11.4)], outer=[(3.0, 1.1, 3.3, 1.3), (7.0, 1.1, 3.3, 1.3), (5.0, 1.0, 6.6, 1.1)], rear=[(2.0, 1.4, 3.0, 1.4), (5.8, 1.4, 3.0, 1.4)], seen="the front and the right side")
    chalk = "#e6e4e0"
    b = windows([(5.9, 1.9, 6.1, 7.0, 2), (5.9, 2.0, 3.1, 4.6, 2), (2.8, .9, .9, 1.6, 2)], WHITE) + gate(6.1, 2.3, 1.95, "#5a3a44") + [arch(2.1, 3.3, 2.6, 4.9, "#5a4a44", out=.04)] + [slab(2.05, 3.4, -.35, 0, 2.45, 2.6, "#3a3a3c")]
    b += rail(2.1, 3.35, -.3, 2.6, .9, "#2f3035", .14, ends=.25) + [slab(2.35, 3.1, -.07, -.04, 2.6, 4.4, "#6d4a38"), slab(2.0, 3.6, -.03, 0, 6.05, 6.9, taupe), slab(2.0, 3.6, -.03, 0, .6, 1.75, taupe)] + windows([(1.2, 1.2, 5.9, 6.8, 2), (1.0, 1.1, 3.2, 4.3, 2)], WHITE, .75)
    b += [slab(0, 1.95, .75, 1.2, 0, 7.4, chalk), sheet(-.1, 1.95, -.5, .75, 4.6, 5.1, "#5d3a34", over=.05), slab(.1, 1.9, -.7, .75, 2.0, 2.2, "#8a6a62")] + [slab(.1, 1.5, -.7 - .28 * (k + 1), -.7 - .28 * k, -.2, 2.1 * (8 - k) / 9, "#8a5a50") for k in range(8)] + pitch_rails(1.55, -.7, -2.9, 2.1, .2, "#2f3035")
    b += fence(0, 7.2, -4.2, "iron", "#2f3236", None, ("#8d8a86", .1), 1.4) + fence(7.6, 11.5, -4.2, "slats", "#4a4c52", None, None, 1.4)
    bl("440050089", "Biały dom z półokrągłym balkonowym oknem, ul. Bluszczowa 28",
       "the left half of the pair with no. 26, insulated and painted white with taupe panels: a garage door of plum colour, a small round-headed "
       "door with an iron rail in the middle, brick-red steps with a black rail to the entrance under the shared porch roof, solar panels.",
       [22.9811087, 53.8344570], 8.0, 11.4, colors(chalk, "#5d3f3a", WHITE, "#b9b5ae", chimney="#8a7a74"), 7.5, [par(0, 8.0, .1, 11.4, 7.5, 9.7, "#5d3f3a", chalk, (0, .25))], b + [sheet(.4, 4.6, 1.2, 4.6, 8.2, 9.55, "#2b3340", over=0, thick=.17)], mirror=True, over=.35,
       low=[(-.5, 1.95, -.5, .75, .05)], chimneys=[(2.6, 6.0, 10.8)], outer=[(4.0, 1.0, 6.0, 1.1), (4.0, 1.0, 3.2, 1.3), (8.0, 1.0, 3.2, 1.3)], rear=[(2.0, 1.4, 3.0, 1.4), (5.8, 1.4, 3.0, 1.4)])

    # 32: standing alone, its party wall painted with bands
    b = windows([(2.2, 1.3, 5.1, 6.2, 2), (2.0, 1.6, 2.6, 4.0, 2)], WHITE) + [slab(1.2, 1.6, -.03, 0, 0, .1, chalk)]
    tan, vandyke = "#8f6c5a", "#5a4a4c"
    b += [slab(-.02, 1.1, -.035, 0, y, y + .3, tan) for y in (3.6, 4.0, 4.4, 4.8)] + [slab(5.0, 7.4, 1.26, 1.3, y, y + .3, tan) for y in (2.7, 3.15, 3.6)]
    b += [slab(0, 3.9, -2.0, 0, 1.75, 1.95, "#6d4a44")] + fins(.05, 3.85, -1.93, 1.95, .95, "boards", "#5d3a34", 1.8) + flight(6.4, 3.9, .1, 1.95, -1.9, -.8, "#7a6a66", 8, "#5d3a34") + [slab(.3, 3.6, -.05, 0, .1, 1.7, "#4a3434", pattern="timber_upright")] + posts((.1, 3.7), -1.95, 1.75, "#5d3a34", .1)
    S32 = ((7.8, 1.3), (7.8, 10.3))
    b += [on(S32, 0, 1.6, y, y + .3, tan, out=.035) for y in (2.7, 3.15, 3.6)] + window_on(S32, 3.2, 1.2, 2.7, 4.0, WHITE) + window_on(S32, 6.5, .9, 2.7, 3.9, WHITE) + [slab(7.8, 9.0, 3.6, 8.4, 4.2, 4.38, SLAB)] + [slab(8.92, 8.97, 3.65, 8.35, 4.5 + .27 * k, 4.63 + .27 * k, "#a8795c") for k in range(4)] + window_on(S32, 4.0, 1.0, 4.45, 6.3, WHITE) + window_on(S32, 5.8, 1.0, 4.9, 6.2, WHITE)
    B32 = ((0, 12), (0, 0))
    b += [on(B32, 3.0, 11.9, y, y + .3, tan, out=.035) for y in (3.6, 4.0, 4.4, 4.8)] + [on(B32, 0, 11.9, 0, 1.2, vandyke, out=.035)]
    b += fence(0, 11, -4.2, "pales", "#6d3a34", CREAMB, ("#a59c8c", .3), 1.5)
    bl("440050174", "Biały dom w brązowe pasy ze schodami na taras, ul. Bluszczowa 32",
       "a white house whose neighbour across the party wall was never built, so the blind wall stands free and is painted with level brown "
       "bands that turn round the corners: a narrow front bay with a terrace of brown boards over a garage and concrete steps beside it, a "
       "lower wing set back under brown tiles, a wooden balcony on the side.", [22.9812010, 53.8342594], 7.8, 12.0, colors(chalk, "#6a4a42", WHITE, vandyke, chimney="#6a4a42"), 6.9,
       [par(0, 4.1, 0, 10.4, 6.9, 8.6, "#6a4a42", chalk, (.12, .1)), par(4.1, 7.8, 1.3, 10.3, 5.8, 8.4, "#6a4a42", chalk, (0, .7))], b, mirror=True, over=.45, low=[(4.1, 9, -.5, 12.6, 5.8), (-.5, 2.6, 10.45, 12.6, 3.9)], ground=(1.75, vandyke), chimneys=[(3.4, 5.2, 9.4)],
       rear=[(1.5, 1.2, 2.6, 1.3), (6.0, 1.4, 2.6, 1.3)], seen="the front, both sides aslant")

    # 34 and 36: the deep roof over a veranda
    def veranda(way, name, what, anchor, w, depth, tm, wall, roof, eave, ridge, toe, decor, **more):
        """A pair whose roof comes down in front to the ceiling of the ground floor: over the wing in one slope from the ridge, before
        the plain bay as a skirt under its window."""
        b = [wedge(tm, w, .05, 5.0, 4.0, 4.65, ridge - .2, wall), sheet(-.0, tm, -1.0, .0, toe, toe + .85, roof, over=.02)]
        bl(way, name, what, anchor, w, depth, more.pop("cols"), eave, [par(0, tm, 0, depth, eave, ridge, roof, wall), par(tm, w, 0, depth, toe + .75, ridge, roof, wall, (0, .4))], b + decor, over=.85, low=[(tm, w + 1, -.5, depth + 1, round(toe + .73, 2))], **more)

    jade, oxide = "#9ac9a5", "#7a3b38"
    b = windows([(2.0, 1.4, 5.6, 7.0, 2)], WHITE) + windows([(5.4, 2.6, 1.9, 3.5, 3), (2.9, 1.0, 1.35, 3.4, 1, "#6d3a30")], WHITE) + [slab(3.8, 7.4, -.035, 0, 1.2, 4.3, "#e6dfcc")]
    b += deck(1.4, 7.4, 1.3, -1.5, 0, "iron", "#54606a", "#c9c5bc", .95) + posts((1.6, 4.1, 7.2), -1.45, 4.3, "#4d5660", .16) + [slab(1.4, 7.4, -1.5, -1.35, 4.15, 4.3, "#c9b8a0")] + [dict(rect_m=[2.0 + .8 * k, 2.6 + .8 * k, -1.7, -1.3], from_m=3.6, to_m=4.1, shape="bush", color="#a03a48", top="#5f7a44") for k in range(6)]
    b += [slab(.1, 1.3, -1.5 - .3 * (k + 1), -1.5 - .3 * k, -.2, 1.3 * (5 - k) / 6, "#b3aca0") for k in range(5)] + [slab(.1, 1.4, -1.5, 0, 1.1, 1.3, SLAB)] + windows([(5.0, 1.0, .3, .9, 2)], WHITE) + fence(0, 10.5, -4.4, "slats", "#43474d", None, ("#8a6a62", .15), 1.5) + foliage([[-1.0, 3.6, 0, 3.6]], d=-3.4, size=.7, colors=("#6f8a3c", "#5f7a38", "#7c9648"))
    veranda("440049903", "Zielony dom z werandą pod czerwonym dachem, ul. Bluszczowa 34",
            "the right half of a pair: jade green, a red-brown roof that comes down over the whole ground floor as the roof of a veranda on "
            "grey posts, with an iron rail and hanging flowers before a wide white window; a white window of the plain bay stands above the skirt "
            "of the roof; graphite slats and thujas along the pavement.", [22.9812402, 53.8341221], 7.4, 10.2, 4.0, jade, oxide, 7.45, 9.8, 4.35, b, cols=colors(jade, oxide, WHITE, "#6d3a34", chimney="#8a4a3e"),
            ground=(1.2, "#6d3a34"), chimneys=[(1.0, 5.0, 11.0), (3.3, 5.4, 11.2)], outer=[(4.0, 1.0, 5.4, 1.3), (6.3, .8, 5.2, 1.0), (5.0, .7, 7.6, 1.1), (7.6, 1.0, 1.9, 1.3)], rear=[(2.0, 1.4, 1.9, 1.4), (5.4, 1.4, 1.9, 1.4)], seen="the front and the right side")
    oat, dusk = "#e6e0d2", "#4b4341"
    b = windows([(2.0, 1.5, 5.6, 7.0, 2)], "#c9cdd0") + windows([(5.5, 2.4, 1.9, 3.5, 3), (2.9, 1.0, 1.35, 3.4, 1, "#6d4a38")], WHITE) + deck(1.4, 7.9, 1.3, -1.5, 0, "iron", "#5a3c36", "#c9b8a8", .95) + posts((1.6, 4.4, 7.7), -1.45, 4.3, "#5a3f38", .15) + [slab(1.4, 7.9, -1.5, -1.35, 4.15, 4.3, "#c9b8a0")]
    b += [slab(.1, 1.3, -1.5 - .3 * (k + 1), -1.5 - .3 * k, -.2, 1.3 * (5 - k) / 6, "#b3aca0") for k in range(5)] + [slab(.1, 1.4, -1.5, 0, 1.1, 1.3, SLAB)] + pitch_rails(1.35, -1.5, -3.1, 1.3, .1, "#5a3c36") + [sheet(6.0, 6.8, 1.1, 2.2, 5.95, 6.98, "#20242b", over=0, thick=.17)]
    b += foliage([[6.9, 8.4, 0, 4.0], [4.6, 7.2, 1.3, 2.2]], d=-1.7, size=.6, colors=("#6f8a3c", "#7c9648", "#5f7438")) + fence(0, 12, -4.4, "iron", "#6d4a40", REDB, (REDB, .35), 1.6)
    veranda("440049961", "Kremowy dom z werandą w winorośli, ul. Bluszczowa 36",
            "the left half of the pair with no. 34: cream, a roof of dark brown tiles coming down over a veranda on brown posts overgrown with "
            "vine, an iron rail, a skylight, two dark chimneys; brown iron panels between piers of red brick.", [22.9812602, 53.8340544], 7.9, 10.3, 4.0, oat, dusk, 7.5, 9.9, 4.3, b, mirror=True,
            cols=colors(oat, dusk, WHITE, "#8a5a4a", chimney="#4f4846"), ground=(1.2, "#8a5a4a"), chimneys=[(1.0, 5.0, 11.0), (6.0, 5.4, 10.9)], outer=[(4.0, .8, 5.6, 1.2), (2.6, .8, 2.4, 1.2), (6.6, .8, 2.4, 1.2)], rear=[(2.0, 1.4, 1.9, 1.4), (5.4, 1.4, 1.9, 1.4)], seen="the front and the left side")

    # 38, 40, 42: envelopes again
    corn38, rosy, brass, night = "#e4d2a8", "#a5694f", "#6d3f32", "#4a4444"
    b = windows([(2.3, 2.1, 3.7, 5.2, 2), (2.3, 2.0, 6.6, 7.9, 2)], brass) + windows([(5.9, 1.9, 3.3, 5.2, 2), (5.9, 1.8, 6.1, 8.0, 2), (5.8, .8, 9.2, 9.9, 1)], brass, 1.2) + deck(4.0, 7.8, 3.05, .0, 1.2, "iron", "#5a4a44", rosy) + deck(4.0, 7.8, 5.85, .0, 1.2, "iron", "#5a4a44", "#cdb98e")
    b += [slab(4.0, 7.8, .02, 1.2, 0, 2.88, rosy), slab(7.6, 7.8, -.02, 1.2, 2.88, 7.8, corn38)] + [p for t, d in ((2.2, 0), (5.8, .02)) for p in gate(t, 2.5, 2.35, "#3f2c26", d=d)] + [slab(t - 1.0 + .28 * k, t - .78 + .28 * k, d - .11, d - .08, 1.75, 2.2, "#8a8478") for t, d in ((2.2, 0), (5.8, .02)) for k in range(8)]
    b += [dict(rect_m=[4.5 + .4 * k, 5.1 + .4 * k, -.2, .1], from_m=3.5, to_m=4.0, shape="bush", color="#a86a78", top="#c898a0") for k in range(7)] + [slab(t, t + .7, -4.5, -.5, -.02, .05, "#9aa0a8") for t in (1.0, 2.6, 4.7, 6.3)] + [slab(6.8, 7.3, -.0, .02, 1.6, 2.0, "#d9d8d2")]
    pair_house(bl, "440050053", "Kremowy dom z dwiema bramami garażu, ul. Bluszczowa 38",
               "the right half of a pair with the tall gable: cream over a brick-brown ground floor taken up by two panelled brown garage doors with "
               "rows of small panes, two loggias with iron bars and roses beside the plain bay, dark tiles; an open yard paved in grey and "
               "grass, without a fence.", [22.9813040, 53.8339162], 7.8, 10.4, 4.0, (5.85, 11.9), 2.0, (3.9, 8.6), 1.2, .35, corn38, night, "#7a4636", 8.3, 10.7, b, out=-.25,
               ground=(3.0, rosy), cols=colors(corn38, night, brass, rosy, chimney="#4f4846"), chimneys=[(1.0, 5.2, 11.6)], outer=side)
    straw40, plum40, dark40 = "#e2cfa6", "#69434a", "#4a3a34"
    b = windows([(2.0, 1.4, 6.6, 7.8, 2), (2.0, 1.4, 3.7, 5.1, 2), (2.0, 1.4, 1.1, 2.3, 2, "#c9a070")], "#5d3a30") + windows([(5.7, 1.5, 6.1, 7.7, 2), (5.6, 1.5, 3.2, 5.0, 2), (5.6, 1.6, 1.2, 2.3, 2, "#c9a070")], "#5d3a30", 1.4) + [body([(4.3, 3.05), (8.1, 3.05), (8.1, 7.4), (5.75, 11.6), (4.3, 8.7)], 1.36, 1.4, "#dcb48c")]
    b += deck(4.3, 7.9, 3.0, .0, 1.4, "boards", dark40, plum40) + deck(4.3, 9.0, 5.75, .0, 1.4, "boards", dark40, "#6d5648") + flight(9.4, 8.0, .1, 1.6, .4, 1.4, "#8a7a74", 6, dark40)
    b += [dict(rect_m=[3.8, 4.8, -2.4, -1.4], from_m=0, to_m=4.2, shape="cone", color="#6d8f3c"), dict(rect_m=[7.2, 8.3, -2.4, -1.3], from_m=0, to_m=4.4, shape="cone", color="#6d8f3c")] + [dict(rect_m=[.4 + 1.2 * k, 1.9 + 1.2 * k, -3.0, -1.6], from_m=0, to_m=1.2, shape="bush", color="#7c9648", top="#d9dcb8") for k in range(3)] + fence(0, 11.3, -4.3, "iron", "#2c2d31", None, ("#4a4a4c", .4), 1.55)
    pair_house(bl, "440050004", "Słomkowy dom z ciemnymi balustradami, ul. Bluszczowa 40",
               "the left half of the pair with no. 38: straw-coloured, the loggias peach inside, dark brown boards on the balconies, a "
               "plum-coloured ground floor, dark tiles, two pointed thujas and hydrangeas behind black iron.", [22.9813273, 53.8338460], 8.1, 10.4, 4.3, (5.75, 11.9), 1.85, (4.15, 8.6), 1.4, 1.0, straw40, night, "#b57a58", 8.2, 10.6, b, mirror=True,
               ground=(2.85, plum40), cols=colors(straw40, night, "#5d3a30", plum40, chimney="#4f4846"), chimneys=[(1.0, 5.2, 11.6)], outer=side)
    b = windows([(2.0, 1.6, 6.5, 7.8, 2), (2.0, 1.6, 3.7, 5.1, 2), (2.0, 1.6, 1.0, 2.2, 2)], "#7a4a38") + windows([(4.7, 1.0, 5.9, 7.8, 1), (6.4, 1.7, 6.4, 7.8, 2), (4.7, 1.0, 3.1, 5.0, 1), (6.4, 1.8, 3.6, 5.0, 2)], "#7a4a38", .9)
    b += [slab(4.0, 7.9, -.4, .9, 5.6, 5.8, "#6d5a50"), slab(4.0, 7.6, -.4, .9, 2.8, 3.0, "#6d5a50")] + fins(4.05, 7.5, -.33, 3.0, .95, "panel", "#6d4438") + [slab(4.0, 7.6, .84, .9, 0, 2.8, "#8a6a5c")] + [wedge(7.6, 9.0, 2.0, 8.6, 0, 3.2, 3.2, "#d9d7d0", top=night), sheet(7.6, 9.4, 1.6, 9.0, 4.6, 3.1, night, "t", over=.1)]
    b += fence(0, 11.5, -4.3, "pales", "#4a3a38", None, ("#8a7a70", .35), 1.5)
    wing, low = envelope(7.6, 9.9, 4.0, (5.6, 11.4), 1.75, (3.9, 8.6), .9, .8, -.55, "#e8e5dd", night, "#8a5a44")
    bl("440050188", "Biały dom z boczną przybudówką pod stromym szczytem, ul. Bluszczowa 42",
       "the right half of the next pair, white with brown windows: the tall gable set lower than its neighbours' over two shallow balconies, "
       "one with a closed brown balustrade and roses, a side annex under a graphite lean-to.", [22.9813781, 53.8337120], 7.8, 14.0, colors("#e8e5dd", night, "#7a4a38", "#8a7a70", chimney="#4f4846"), 8.3,
       [par(0, 4.3, 0, 9.9, 8.3, 10.7, night, "#e8e5dd")], wing + b, low=[(4.0, 9.3, -.8, 9.92, low), (-.5, 9.3, 9.92, 14.6, 2.7)], chimneys=[(1.0, 5.2, 11.6)], outer=[(4.0, .9, 6.0, 1.3)], rear=[(2.0, 1.4, .8, 1.4), (2.0, 1.4, 3.8, 1.4), (6.0, 1.2, 3.8, 1.4)], seen="the front and the right side, from no. 40")
    pelnikowa(street)
    liliowa(street)
    kalinowa(street)
    return unlined(out)


def pitch_rails(t, d0, d1, y0, y1, color):
    """A hand rail beside steps that come down towards the street from (d0, y0) to (d1, y1)."""
    out = [dict(shape="loft", axis="d", rect_m=[t - .025, t + .025, d1, d0], from_m=round(min(y0, y1) + a, 3), to_m=round(max(y0, y1) + a + .05, 3),
                ends_m=[[t - .025, t + .025, y1 + a, y1 + a + .05], [t - .025, t + .025, y0 + a, y0 + a + .05]], color=color, top=color) for a in (.5, .9)]
    return out + [slab(t - .02, t + .02, d1 + (d0 - d1) * f - .02, d1 + (d0 - d1) * f + .02, y1 + (y0 - y1) * f - .15, y1 + (y0 - y1) * f + .9, color) for f in (.03, .34, .66, .97)]


def pelnikowa(street):
    pe = street("ulica Pełnikowa")
    # 2: the low house behind spruces, from Storczykowa
    clay, umb = "#cbbfae", "#54423a"
    b = windows([(7.8, 2.1, 2.9, 4.2, 3)], "#8a5030", 2.9) + windows([(2.4, 1.6, 2.4, 3.6, 2)], "#8a5030")
    b += [slab(6.6, 9.0, 2.84, 2.9, 2.75, 4.35, "#e2dccd")] + deck(5.0, 10.4, 2.1, 1.7, 2.9, "iron", "#5a4a44") + gate(7.8, 2.6, 1.95, "#4d302a", d=2.9) + fence(-1, 11.5, -4.0, "pales", "#5a3a33", None, None, 1.6)
    b += [dict(rect_m=[-.8 + 1.5 * k, 1.2 + 1.5 * k, -3.6 + .2 * (k % 2), -1.6 + .2 * (k % 2)], from_m=0, to_m=4.6 + .5 * (k % 3), shape="cone", color=("#4f6a34", "#5a753a")[k % 2]) for k in range(5)]
    pe("439564829", "Niski dom za świerkami od Storczykowej, ul. Pełnikowa 2",
       "a low house on the corner under one very shallow gable: beige render, a brown window of three lights in a pale surround over a balcony "
       "with an iron rail and a wide brown garage door below; the left half stands behind a hedge of spruces and brown pales.",
       [22.9810550, 53.8356495], 10.7, 9.1, colors(clay, umb, "#8a5030", "#a89a88", chimney="#8a5a4a"), 4.4, [gable([0, 10.7, 0, 9.1], 6.2, 4.4, umb, clay, verge=[.5, .4])], b, party=False, over=.55,
       chimneys=[(3.5, 5.5, 7.2)], outer=[(4.0, 1.2, 2.5, 1.2)], rear=[(3.0, 1.4, 2.4, 1.3), (7.5, 1.4, 2.4, 1.3)], facades=dict(left=holes((3.0, 1.2, 2.4, 1.2), (6.5, 1.2, 2.4, 1.2))), seen="the raised right half of the side to Storczykowa")
    # 4 and 6
    pist, pine4, oxb = "#c0cc9e", "#52705a", "#7b3a34"
    b = windows([(2.6, 2.1, 1.0, 2.3, 2), (2.4, 2.2, 3.7, 5.1, 2), (2.4, 2.1, 6.7, 8.0, 2)], WHITE) + windows([(6.4, 1.6, 3.3, 5.1, 2), (6.4, 1.7, 6.2, 8.0, 2), (6.5, 1.5, 1.2, 2.4, 2), (6.0, .6, 9.6, 10.4, 1)], WHITE, 1.6)
    b += [slab(1.6, 3.2, 1.4, 4.0, 9.0, 10.4, "#d9ddc4"), slab(1.3, 3.5, 1.1, 4.4, 10.4, 10.55, "#7a7a7c")] + windows([(2.4, 1.2, 9.5, 10.3, 2)], WHITE, 1.4) + deck(4.85, 8.0, 2.9, .0, 1.6, "boards", "#4a3a34", "#b9bd9c") + deck(4.85, 9.3, 5.75, .0, 1.6, "boards", "#4a3a34", "#b9bd9c")
    b += [dict(rect_m=[5.0 + .7 * k, 5.6 + .7 * k, -.15, .2], from_m=y, to_m=y + .45, shape="bush", color="#b04a50", top="#5f8a44") for y in (3.65, 6.5) for k in range(4)] + [dict(rect_m=[-.4, 2.2, -2.8, -.4], from_m=0, to_m=4.0, shape="bush", color="#5f7a34", top="#6f8a3c")]
    b += fence(0, 10.5, -3.2, "pales", "#4d3732", None, None, 1.6)
    pair_house(pe, "439564866", "Zielony dom z najwyższym szczytem w szeregu, ul. Pełnikowa 4",
               "the right half of a pair with the tall lopsided gable, the tallest in the street: pistachio over a dark green ground floor, dark "
               "boards with geraniums on the two loggias, a flat-topped dormer, wine-red verges and roof.",
               [22.9813914, 53.8355111], 8.1, 10.9, 4.8, (6.15, 12.6), 2.05, (4.7, 8.9), 1.6, 1.3, pist, oxb, "#c9c3b2", 8.7, 11.7, b, ground=(2.6, pine4), cols=colors(pist, oxb, WHITE, "#46604c", chimney="#6a4a44"),
               chimneys=[(.6, 5.4, 12.4), (3.6, 5.4, 12.2)], outer=side_holes())
    rawb, rough, mortar, block, tar = "#b87a55", "#a89c8c", "#b5b0a4", "#cfccc4", "#4c4a4a"
    b = [slab(0, 4.2, -.03, 0, 2.5, 8.7, rawb, pattern="brick"), slab(0, 4.2, -.04, 0, 0, 2.5, block, pattern="brick"), slab(0, 4.22, -.06, 0, 2.45, 2.75, mortar)] + windows([(2.4, 1.6, 4.0, 5.4, 2), (2.4, 1.6, 6.8, 8.0, 2), (1.9, 2.6, .8, 2.3, 3)], "#8a4a2c", -.03)
    b += [slab(4.2, 6.9, 1.32, 1.4, 0, 2.5, block, pattern="brick"), slab(4.2, 6.9, 1.33, 1.4, 2.5, 5.6, rawb, pattern="brick"), slab(4.2, 6.9, 1.34, 1.4, 5.6, 8.3, rough), body([(4.2, 8.3), (6.9, 8.3), (6.9, 10.2), (6.0, 12.1), (4.2, 9.2)], -.0, 1.4, rawb, pattern="brick")]
    b += windows([(5.2, 1.3, 3.6, 5.2, 2), (5.1, 1.3, 6.0, 8.0, 2)], "#8a4a2c", 1.33) + windows([(5.8, 1.6, 9.1, 9.9, 2)], "#8a4a2c") + [face(((0, 0), (10, 0)), [(5.6, 10.6), (6.4, 10.6), (6.0, 11.4)], "#7a4028", out=.05), face(((0, 0), (10, 0)), [(5.75, 10.7), (6.25, 10.7), (6.0, 11.2)], "#6f8290", out=.08)]
    b += [slab(4.2, 9.2, -.0, 1.35, 5.45, 5.62, mortar), slab(4.2, 7.0, .3, 1.35, 2.5, 2.65, mortar)] + [slab(4.35 + .45 * k, 4.42 + .45 * k, .05, .12, 5.62, 8.3, "#7a6a58") for k in range(8)] + [slab(7.5, 7.75, .1, .35, 0, 5.45, "#a8a49a"), slab(8.6, 8.85, .1, .35, 0, 5.45, "#a8a49a")]
    b += [slab(1.2, 3.2, .5, 3.6, 8.8, 10.4, rawb, pattern="brick"), slab(.9, 3.5, .2, 4.0, 10.4, 10.58, "#6a4a3e")] + windows([(2.2, 1.5, 9.5, 10.2, 2)], "#8a4a2c", .5) + [slab(8.0, 9.3, 1.5 + .3 * k, 1.8 + .3 * k, -.2, .28 * (k + 1), "#a39d92") for k in range(7)]
    S6 = ((6.9, 1.4), (6.9, 11.1))
    b += [on(S6, 0, 9.7, 0, 9.0, "#c9c5bb", out=.05, pattern="brick"), slab(6.95, 9.4, 6.2, 9.4, 5.6, 8.0, "#c5c0b5", pattern="brick"), slab(6.7, 9.8, 5.9, 9.7, 8.0, 8.2, tar)] + window_on(((9.4, 6.2), (9.4, 9.4)), 1.6, 1.4, 6.3, 7.5, "#8a4a2c")
    b += fence(0, 6.6, -3.2, "mesh", "#6d7a62", None, None, 1.4) + fence(6.7, 11.5, -3.2, "pales", "#7a3f38", None, None, 1.6) + [dict(rect_m=[.2 + 1.3 * k, 1.8 + 1.3 * k, -2.8 + .5 * (k % 2), -1.4 + .5 * (k % 2)], from_m=0, to_m=1.0 + .35 * (k % 3), shape="bush", color="#6f8648", top="#86985a") for k in range(4)]
    pair_house(pe, "439564735", "Nieotynkowany dom z gołej cegły z łatanym dachem, ul. Pełnikowa 6",
               "the left half of the pair with no. 4, the same design left as the bricklayers left it: bare orange brick over a base of white "
               "silicate blocks, concrete slabs without balustrades propped with timbers, concrete posts under the tip of the roof, a triangular "
               "window in the peak, a dormer of brick, torn black roofing felt.", [22.9814513, 53.8354536], 6.9, 11.1, 4.2, (6.0, 12.25), 2.0, (4.1, 9.0), 1.4, 2.4, rawb, tar, "#6d5648", 8.7, 11.6, b, mirror=True, flush=True,
               out=-.45, walls="brick", cols=colors(rawb, tar, "#8a4a2c", block, chimney="#8a4438"), chimneys=[(1.3, 5.6, 12.6)], seen="the front and the left side, from no. 4 and no. 8", rear=[(2.0, 1.4, 3.6, 1.4), (2.0, 1.4, 6.7, 1.3)])
    # 8 and 10
    sand8, hedge8, maroon = "#dcc795", "#8d7a58", "#74403c"
    b = windows([(1.9, 1.6, 6.8, 8.1, 2), (1.9, 1.6, 3.9, 5.3, 2), (1.9, 1.6, 1.3, 2.4, 2, "#5a3f34")], WHITE) + windows([(5.7, 2.6, 2.95, 5.0, 3)], "#6a4a3c", .7) + [slab(1.2, 2.6, -.1, -.09, 1.4 + .16 * k, 1.44 + .16 * k, "#4a3a34") for k in range(6)]
    b += deck(3.8, 7.8, 2.75, -.7, .7, "iron", "#4a4038", "#c9b88c") + [slab(3.8, 7.8, .64, .7, 0, 2.55, "#a9604a", pattern="brick")] + gate(5.6, 2.7, 2.2, "#4a3c36", d=.64) + fence(0, 10.8, -3.2, "iron", "#3b3a3a", None, ("#9a7a62", .25), 1.4) + foliage([[0, 6.0, 0, 1.5]], d=-2.6, size=.6, colors=("#5f7a3c", "#7a8f4a", "#546e35"))
    slope_house(pe, "439564882", "Piaskowy dom z garażem pod balkonem, ul. Pełnikowa 8",
                "the right half of a pair of the design with a long front slope: sand-coloured, the plain bay with white windows and a barred cellar "
                "one, the wing under a red-brown roof falling over a balcony with iron bars and a brown garage door in a surround of brick.",
                [22.9815768, 53.8353247], 7.8, 10.3, 3.65, .7, sand8, maroon, 8.7, 6.0, 11.9, b, cheek=False, ground=(2.7, "#cdb684"), cols=colors(sand8, maroon, WHITE, hedge8, chimney="#6a4a40"), chimneys=[(1.0, 5.2, 12.8)],
                outer=[(3.0, 1.0, 3.6, 1.2), (7.0, 1.0, 3.6, 1.2), (5.0, 1.0, 7.2, 1.2)], seen="the front and the right side", front=-.1)
    b = windows([(2.6, 1.0, 6.8, 8.1, 1, "#7a5a40"), (1.6, .9, 4.4, 5.3, 1, "#7a5a40")], WHITE) + windows([(5.6, 2.0, 2.95, 5.2, 3), (3.1, 1.1, 2.95, 5.2, 1)], WHITE, 0)
    b += deck(.8, 7.9, 2.75, -1.2, 0, "iron", "#5a4a3c", "#a08a60") + [slab(3.9, 7.4, -.06, 0, .1, 2.5, "#5d443a", pattern="timber_upright"), slab(2.6, 3.6, -.06, 0, .1, 2.45, "#6d2f2c"), slab(7.6, 7.85, -1.15, -.9, 0, 2.6, "#5a4038"), slab(.8, 1.0, -1.15, -.95, 0, 2.6, "#5a4038")]
    b += [dict(rect_m=[4.2 + 1.0 * k, 5.4 + 1.0 * k, -2.8, -1.6], from_m=0, to_m=1.0, shape="bush", color="#7a8f44", top="#d8b83c") for k in range(4)] + fence(0, 11, -3.2, "iron", "#5a3f3a", None, ("#9a7a62", .2), 1.4)
    slope_house(pe, "439564807", "Piaskowy dom z długim balkonem, ul. Pełnikowa 10",
                "the left half of the pair with no. 8: the same sand render, a long balcony with wavy iron bars across both bays over a wall of "
                "brown boards, a wine-red door, an arched-headed small window by the party wall, the roof falling in one slope over the wing; "
                "golden flowers in the garden.", [22.9816382, 53.8352647], 7.8, 10.3, 3.9, .02, sand8, maroon, 8.4, 6.6, 11.8, b, mirror=True, ground=(2.7, "#cdb684"), cols=colors(sand8, maroon, WHITE, hedge8, chimney="#6a4a40"), chimneys=[(1.0, 5.2, 12.8)],
                outer=[(3.0, 1.2, 3.9, 1.3), (5.6, 1.1, 6.4, 1.2), (3.0, 1.1, 8.0, 1.1), (7.4, .8, 3.6, 1.1)], seen="the front and the left side")
    # 12 and 14
    canary, olive12, brown12, bean = "#d3d0a0", "#7f7f6c", "#4f4340", "#4d3a34"
    b = windows([(1.8, 2.0, 1.0, 2.2, 2), (1.8, 2.1, 3.6, 5.0, 2), (1.8, 2.0, 6.4, 7.7, 2)], WHITE) + windows([(5.4, 1.2, 1.0, 2.2, 2), (5.4, 1.4, 2.95, 5.0, 2), (5.4, 1.3, 5.7, 7.8, 2), (5.6, .5, 9.0, 9.7, 1)], WHITE, 1.4)
    b += deck(4.3, 7.8, 2.75, -.2, 1.4, "boards", bean, "#a8a68c") + deck(4.3, 8.7, 5.5, -.2, 1.4, "boards", bean, "#a8a68c") + flight(9.8, 8.0, .1, 2.6, .5, 1.6, "#9a8a80", 9, bean) + [slab(4.6, 6.2, 1.1, 1.38, .75, .9, "#6d5a4a")] + [dict(rect_m=[4.6 + .4 * k, 5.1 + .4 * k, 1.05, 1.36], from_m=.85, to_m=1.2, shape="bush", color="#a83a58", top="#6f8a50") for k in range(4)]
    b += fence(0, 11, -3.1, "pales", "#5d3f38", CREAMB, (CREAMB, .4), 1.45)
    pair_house(pe, "439564784", "Oliwkowożółty dom ze stromym szczytem, ul. Pełnikowa 12",
               "the right half of a pair with the tall lopsided gable: yellow-olive over a grey-olive ground floor, white windows, loggias with "
               "dark level boards, dark stairs at the side, dark brown tiles.", [22.9817585, 53.8351373], 7.8, 10.0, 4.3, (6.0, 11.7), 1.8, (4.15, 8.5), 1.4, 1.35, canary, brown12, "#5a463c", 8.2, 10.8, b, flush=True, out=-.35,
               ground=(2.6, olive12), cols=colors(canary, brown12, WHITE, "#6d6d5c", chimney="#6a4a44"), chimneys=[(1.6, 5.2, 11.6)], outer=side_holes())
    b = windows([(2.0, 2.0, 1.0, 2.2, 2), (2.0, 2.1, 3.6, 5.0, 2), (2.0, 2.0, 6.4, 7.7, 2)], WHITE) + windows([(6.0, 1.6, 1.0, 2.2, 2), (5.8, 1.6, 2.95, 5.0, 2), (5.8, 1.5, 5.7, 7.8, 2), (6.0, .7, 9.0, 9.6, 1)], WHITE, 1.5)
    b += deck(4.35, 8.0, 2.75, -.0, 1.5, "pales", "#6d443c", "#a8a68c") + deck(4.35, 9.2, 5.5, -.0, 1.5, "pales", "#6d443c", "#a8a68c") + [slab(7.2, 8.0, 0, .3, 0, 2.6, "#a89a84")] + [dict(rect_m=[3.8, 6.6, -2.7, -.5], from_m=0, to_m=5.6, shape="cone", color="#5d7a3a")]
    b += fence(0, 13, -3.1, "pales", "#5d3f38", CREAMB, (CREAMB, .4), 1.45)
    wing, low = envelope(8.05, 10.0, 4.35, (6.2, 11.5), 2.0, (4.2, 8.5), 1.5, 1.25, -.1, canary, brown12, "#5a463c", ground=(2.6, olive12))
    pe("439564693", "Oliwkowożółty dom z brązowymi sztachetkami loggii, ul. Pełnikowa 14",
       "the left half of the pair with no. 12: the same yellow-olive and grey-olive render and dark tiles, the loggias with close upright brown "
       "pales, a stone-faced pier, a low window in the gable, a mountain pine before the wing.", [22.9818276, 53.8350721], 9.3, 10.0, colors(canary, brown12, WHITE, "#6d6d5c", chimney="#6a4a44"), 8.2,
       [par(0, 4.65, 0, 10.0, 8.2, 10.8, brown12, canary)], wing + b, mirror=True, low=[(4.35, 8.12, -.8, 10.8, low), (8.12, 10.5, 4, 8, 5.0)], ground=(2.6, olive12), chimneys=[(1.6, 5.2, 11.6)], rear=[(2.0, 1.4, 3.8, 1.4), (2.0, 1.4, 6.5, 1.3), (6.0, 1.2, 3.8, 1.4)], seen="the front")
    # the house by the parking yard
    chalk, band, plate = "#e9e5d8", "#a5573f", "#6a3a34"
    b = [slab(0, 3.6, -.035, 0, y, y + .55, band) for y in (3.55, 4.25)] + [slab(3.6, 8.2, 1.165, 1.2, y, y + .55, band) for y in (3.55, 4.25)] + windows([(2.2, 1.0, 3.75, 5.0, 1)], "#5a3a34", -.035) + gate(2.1, 2.7, 1.7, "#6d3f38", pattern="brick")
    b += windows([(5.4, .9, 5.4, 7.0, 1), (6.8, .8, 6.0, 7.0, 1), (4.4, .8, 2.9, 4.9, 1), (6.2, .9, 3.6, 4.8, 1), (7.6, .8, .9, 1.9, 1)], "#5a3a34", 1.165) + [slab(4.0, 4.8, 1.12, 1.2, .1, 1.9, "#5d3a34")]
    b += deck(3.6, 8.3, 5.3, -.1, 1.2, "iron", "#3f3a3a", "#d9d4c6") + [slab(3.7, 4.9, .1, 1.2, 2.7, 2.88, "#c9c4b8")] + flight(8.2, 4.9, .1, 2.88, .1, 1.1, "#c5c0b4", 12, "#3f3a3a")
    b += [slab(3.62, 4.0, 1.15, 1.2, 4.95, 5.3, "#4d3a34")] + fence(-3.5, 10.5, -3.6, "pales", "#7a3438", None, None, 1.4)
    pe("439564947", "Biały dom w rude pasy przy placu, ul. Pełnikowa",
       "a house of two bays standing alone beside a yard of parked cars: cream-white with pairs of level bands in rust red that run round it, "
       "narrow dark windows, a brick-coloured garage door, outside stairs with an iron rail and a balcony across the right bay, wine-red "
       "pales; the number on the wall could not be read for certain.", [22.9821170, 53.8346677], 8.2, 11.4, colors(chalk, plate, "#5a3a34", "#b5afa2", chimney="#8a5a4a"), 7.0,
       [par(0, 3.6, 0, 11.4, 7.0, 9.3, plate, chalk, (.4, .1)), par(3.6, 8.2, 0, 11.4, 7.35, 9.4, plate, chalk, (.1, .5))], b + [slab(3.6, 8.2, 1.2, 10.0, 6.95, 7.6, chalk)] + [on(((0, 11.4), (0, 0)), .05, 11.35, y, y + .55, band, out=.035) for y in (3.55, 4.25)], party=False,
       low=[(3.6, 9, -.6, 1.2, .05)], rear=[(2.0, 1.4, 3.8, 1.3), (6.0, 1.4, 3.8, 1.3)], outer=[(3.5, 1.0, 3.7, 1.2), (7.5, 1.0, 3.7, 1.2)], facades=dict(left=holes((3.0, 1.0, .9, 1.1), (7.0, 1.0, .9, 1.1))), seen="the front")


def side_holes():
    return [(2.8, 1.1, 3.8, 1.3), (7.2, 1.0, 3.8, 1.2), (7.2, .9, .9, 1.0)]


def liliowa(street):
    li = street("ulica Liliowa")
    # 1 and 3: pale brick under green sheet
    clinker, green, cop, foot = "#d9c6a6", "#4d6b57", "#9a5a30", "#a96a4a"
    G = ((0, 0), (12, 0))
    def pediment(t, half, y0, y1, d=.4):
        return [body([(t - half, y0), (t + half, y0), (t, y1)], d, 3.6, "#e2d6bd"), pitch(t - half - .3, y0 - .12, t, y1, d - .35, 3.9, green), pitch(t, y1, t + half + .3, y0 - .12, d - .35, 3.9, green)]
    b = pediment(3.9, 2.2, 9.45, 11.0) + windows([(2.0, 1.1, 7.5, 8.2, 2), (6.4, 1.1, 7.5, 8.2, 2), (2.0, 1.7, 2.2, 3.1, 2), (6.3, 1.7, 2.2, 3.1, 2)], cop) + [slab(0, 8.92, -.03, 0, 1.1, 1.95, foot, pattern="brick"), slab(0, 8.92, -.05, 0, 1.0, 1.1, "#d9cbb0")]
    b += [arch(3.1, 5.3, 3.9, 6.7, cop, out=.05), arch(3.2, 5.2, 4.0, 6.6, "#6f8a9c", out=.07), slab(4.17, 4.23, -.1, -.05, 4.0, 6.6, cop), slab(3.2, 5.2, -.1, -.05, 5.4, 5.47, cop), slab(2.9, 5.5, -.25, 0, 3.7, 3.88, clinker)]
    b += [body([(2.7, 6.75), (5.7, 6.75), (4.2, 7.55)], -.35, 0, "#e2d6bd"), pitch(2.45, 6.65, 4.2, 7.6, -.45, .02, green, .1), pitch(4.2, 7.6, 5.95, 6.65, -.45, .02, green, .1)] + fence(-1.5, 8.9, -3.6, "iron", "#a9aeb2", None, ("#cbb795", .6), 1.7) + [dict(rect_m=[k * .9 - 1.0, k * .9 - .45, -4.6, -4.1], from_m=0, to_m=.3 + .1 * (k % 3), shape="bush", color=("#a88a7a", "#9a9a96", "#b5705a")[k % 3]) for k in range(11)]
    b = flip(b, 8.9)
    li("439564760", "Dom z jasnej cegły z łukowym oknem pod daszkiem, ul. Liliowa 1",
       "the left and taller half of a pair faced with pale sand-coloured brick on a foot of red and yellow brick courses: a hipped roof of green "
       "sheet with a low pediment over the front, a tall round-headed window under its own little green gable, windows of golden oak, "
       "boulders laid along the low brick wall of the fence.", [22.9829605, 53.8354001], 8.9, 10.6, colors(clinker, green, cop, foot, chimney="#b89a72"), 9.4,
       [dict(par(0, 8.9, 0, 10.6, 9.4, 11.9, green, clinker), kind="hip")], b, mirror=True, walls="brick", over=.6, plinth=.9, outer=[(3.0, 1.1, 3.0, 1.2, cop), (7.0, 1.1, 3.0, 1.2, cop), (3.0, 1.0, 6.4, 1.1, cop), (7.0, 1.0, 6.4, 1.1, cop)],
       rear=[(2.4, 1.4, 2.2, 1.3), (6.4, 1.4, 2.2, 1.3), (2.4, 1.4, 5.0, 1.3), (6.4, 1.4, 5.0, 1.3)])
    b = pediment(4.4, 2.3, 8.5, 10.0) + windows([(2.2, 2.0, 6.1, 7.2, 2), (6.2, 1.9, 6.1, 7.2, 2), (2.0, 2.1, 3.0, 4.3, 3), (6.2, 2.0, 3.0, 4.3, 3), (2.2, 1.1, .8, 1.4, 3, "#4a5a78")], cop) + [slab(0, 8.52, -.03, 0, 1.1, 1.85, foot, pattern="brick"), slab(0, 8.52, -.05, 0, 1.0, 1.1, "#d9cbb0")]
    b += [slab(8.3, 8.45, -.1, 0, 0, 8.1, "#5a7a64")] + [dict(rect_m=[1.0 + .8 * k, 1.9 + .8 * k, -1.2, -.4], from_m=0, to_m=.6 + .2 * (k % 2), shape="bush", color="#6f8a3c", top=("#c8a83c", "#a84a48")[k % 2]) for k in range(8)] + fence(0, 9.2, -3.6, "iron", "#a9aeb2", "#c5ad88", ("#cbb795", .6), 1.7, 9) + fence(9.4, 14, -3.6, "iron", "#a9aeb2", "#c5ad88", None, 1.6, 9)
    li("439564830", "Dom z jasnej cegły z zieloną blachą, ul. Liliowa 3",
       "the right half of the pair with no. 1, lower by half a storey: the same sand-coloured brick, green hipped roof and pediment, four broad "
       "windows of golden oak in two rows, a row of flowers along the foot, pale grey iron bars.", [22.9829398, 53.8353240], 8.5, 10.6, colors(clinker, green, cop, foot, chimney="#b89a72"), 8.35,
       [dict(par(0, 8.5, 0, 10.6, 8.35, 10.6, green, clinker), kind="hip")], b, walls="brick", over=.6, plinth=.9, outer=[(3.0, 1.1, 3.0, 1.2, cop), (7.0, 1.1, 3.0, 1.2, cop), (3.0, 1.0, 6.0, 1.1, cop)], rear=[(2.4, 1.4, 3.0, 1.3), (6.0, 1.4, 3.0, 1.3), (2.4, 1.4, 6.0, 1.2)])
    # 5 and 7
    haze, walnut, slate5 = "#d3d3ce", "#6d4636", "#6a4a40"
    b = windows([(2.2, 1.9, 6.9, 8.1, 3), (2.2, 2.0, 4.3, 5.7, 3), (2.2, 2.2, 1.6, 3.1, 3)], walnut) + windows([(5.9, 2.0, 4.0, 5.8, 3), (6.0, 1.9, 1.7, 3.1, 3)], walnut, 1.3)
    b += [slab(4.95, 5.35, -.0, 1.3, 0, 7.5, haze), slab(4.95, 8.4, .0, 1.3, 6.15, 7.5, haze), slab(8.2, 8.4, -.0, 1.3, 0, 6.2, haze)] + [slab(5.35, 10.0, -.8, 1.3, 3.35, 3.52, "#b9b7ae")] + [slab(5.3, 9.9, -.72, -.68, 3.7 + .25 * k, 3.76 + .25 * k, "#8a6a58") for k in range(4)] + [slab(9.84, 9.88, -.7, 1.3, 3.7 + .25 * k, 3.76 + .25 * k, "#8a6a58") for k in range(4)]
    b += [slab(5.4, 8.2, -.4, 1.3, .9, 1.1, "#a8a59c")] + fins(5.4, 8.2, -.35, 1.1, .9, "iron", "#4a3a38", 0) + [slab(6.3, 7.6, -.4 - .3 * (k + 1), -.4 - .3 * k, -.2, 1.0 * (4 - k) / 5, "#8a5a4c") for k in range(4)] + [sheet(5.4, 7.9, 1.0, 4.4, 8.38, 10.65, "#2c3a58", over=0, thick=.17)]
    b += fence(0, 11, -3.5, "iron", "#2d2e32", "#96513f", ("#a85f52", .35), 1.7, 2.9)
    li("439564867", "Szary dom z loggią w białej ramie, ul. Liliowa 5",
       "the left half of a pair of three storeys: pale grey, a plain bay with broad brown windows of three lights, beside it a loggia framed like "
       "an upturned letter L with a wide balcony of thin iron that runs on past the corner, solar panels on the brown roof; black iron with "
       "waved tops between piers of red brick.", [22.9829066, 53.8351769], 8.4, 11.1, colors(haze, slate5, walnut, "#b5b4ac", chimney="#8a5a4a"), 8.5, [par(0, 5.0, 0, 11.1, 8.5, 11.3, slate5, haze), par(4.98, 8.4, 0, 11.1, 7.6, 11.3, slate5, haze, (0, .4))], b,
       mirror=True, low=[(5.0, 9.2, -.7, 11.9, 7.4)], chimneys=[(1.0, 5.6, 12.1)], outer=[(3.0, 1.2, 1.6, 1.2), (6.0, 1.2, 4.4, 1.2), (3.6, 1.0, 7.0, 1.2), (6.0, .8, 7.8, 1.1)], rear=[(2.2, 1.4, 4.2, 1.4), (6.2, 1.4, 4.2, 1.4), (2.2, 1.4, 6.9, 1.2)], seen="the front and the left side")
    cinn = "#9a4f38"
    b = windows([(1.8, 2.0, 7.0, 8.2, 3), (1.8, 2.0, 4.4, 5.7, 3), (1.8, 2.0, 1.6, 3.0, 3)], WHITE) + windows([(6.0, 2.2, 3.7, 5.6, 3), (6.0, 2.2, 6.7, 8.3, 3)], WHITE, 1.5) + [slab(4.4, 8.5, 1.47, 1.5, 0, 3.0, "#b0644a", pattern="brick")]
    b += deck(4.4, 8.4, 3.5, .0, 1.5, "boards", cinn, "#d8d6d0", 1.0) + deck(4.4, 8.4, 6.45, .0, 1.5, "boards", cinn, "#d8d6d0", 1.0) + [slab(8.2, 8.5, .02, .3, 0, 8.7, "#dcdad4"), slab(4.35, 4.55, .02, .3, 0, 8.7, "#dcdad4")]
    b += [x for t0, t1 in ((4.55, 6.35), (6.4, 8.2)) for x in ([slab(t0, t1, .05, .25, 3.0, 3.33, "#dcdad4")] + [slab(t0 + (t1 - t0) * (k + .5) / 9 - (t1 - t0) / 18, t0 + (t1 - t0) * (k + .5) / 9 + (t1 - t0) / 18, .05, .25, 2.1 + .9 * (1 - ((k - 4) / 4.4) ** 2) ** .5, 3.0, "#dcdad4") for k in range(9)])] + [slab(6.3, 6.45, .05, .25, 0, 2.6, "#dcdad4")]
    b += [slab(4.3, 8.9, -.4, .02, 8.55, 8.72, "#6d4a40"), slab(5.9, 7.0, 1.42, 1.48, .1, 2.4, "#4d3a34")] + [dict(rect_m=[.2 + 1.3 * k, 1.5 + 1.3 * k, -2.6, -1.3], from_m=0, to_m=(6.0, 6.2, 2.8, 3.2)[k], shape="cone", color=("#5f7f34", "#6a8a3a")[k % 2]) for k in range(4)] + fence(0, 11.5, -3.5, "iron", "#7d3a3a", None, ("#b06a5c", .3), 1.4)
    li("439564744", "Biały dom z trzema piętrami i łukami loggii, ul. Liliowa 7",
       "the right half of the pair with no. 5: white, the plain bay behind two tall thujas, beside it two loggias one over the other with "
       "cinnamon level boards, standing on a pair of round arches with a brick-red wall behind them.", [22.9828909, 53.8351016], 8.5, 11.1, colors("#e6e4de", slate5, WHITE, "#b5b4ac", chimney="#8a5a4a"), 8.75,
       [par(0, 8.5, 0, 11.1, 8.75, 11.3, slate5, "#e6e4de", (0, .3))], b, low=[(4.4, 9.3, -.7, 1.5, .05)], chimneys=[(1.0, 5.6, 12.1)], outer=[(4.0, 1.0, 4.2, 1.3), (7.5, 1.0, 4.2, 1.3), (4.0, 1.0, 7.0, 1.2), (7.5, 1.0, 7.0, 1.2)], rear=[(2.2, 1.4, 4.2, 1.4), (6.2, 1.4, 4.2, 1.4), (2.2, 1.4, 6.9, 1.2)], seen="the front and the right side")
    # 9 and 11
    aqua, mintg, zinc, dach, brick9 = "#d9e2d4", "#9fceb8", "#b5bcbc", "#5a4038", "#a5564a"
    b = windows([(2.4, .8, 6.0, 6.9, 1)], WHITE, 1.45)
    b += [slab(5.4, 7.4, -.035, 0, 0, 7.1, mintg), slab(0, 4.6, 1.415, 1.45, 2.0, 5.2, mintg), sheet(-.0, 5.0, -2.1, 1.45, 4.3, 5.6, dach, over=.02), slab(-.0, 5.0, -2.1, -2.0, 4.1, 4.32, dach)] + posts((.1, 4.8), -2.05, 4.2, "#a8483e", .12)
    b += windows([(1.0, 1.2, 3.6, 4.5, 2)], "#b08a5a", 1.415) + [slab(3.0, 4.0, 1.36, 1.415, 2.0, 4.4, "#6d5648"), slab(2.9, 4.3, .5, 1.45, 1.9, 2.05, brick9)] + flight(.6, 3.0, .1, 2.0, .3, 1.3, brick9, 9, "#a5564a") + rail(3.0, 4.6, .3, 2.0, .9, "#a5564a", .16)
    b += [slab(4.75, 5.6, -.05, 0, .2, 2.6, WHITE), slab(8.3, 10.8, 1.0, 6.0, 2.5, 2.65, "#5d3f34")] + posts((10.6,), 1.1, 2.5, "#7a4a38", .14) + posts((10.6,), 5.8, 2.5, "#7a4a38", .14) + [dict(rect_m=[5.7, 7.2, -1.6, -.2], from_m=0, to_m=5.4, shape="cone", color="#6a8a3a")]
    b += fence(0, 12.5, -3.5, "iron", "#a5483e", None, ("#a5685c", .3), 1.4)
    li("439564837", "Seledynowy dom ze wspólnym zadaszonym gankiem, ul. Liliowa 9",
       "the left half of a low pair: white and pale sea-green under a roof of worn zinc sheet, before the inner half a deep porch roof of dark "
       "tiles on thin red posts shared with no. 11, brick-red steps up to a small window and the door, a carport of brown wood at the side, "
       "red iron along the pavement.", [22.9828447, 53.8349566], 8.3, 11.9, colors(aqua, zinc, WHITE, "#b5705e", chimney="#c9c6bc"), 7.2, [par(0, 8.3, 0, 11.0, 7.2, 10.2, zinc, aqua, (0, .3))], b, mirror=True, over=.3,
       low=[(-.5, 4.6, -.5, 1.45, .05), (-.5, 9, 11.02, 12.6, 5.6)], chimneys=[(.5, 6.0, 11.2)], outer=[(3.0, 1.0, 3.2, 1.2), (7.0, 1.0, 3.2, 1.2), (4.6, 1.1, 5.6, 1.2)], rear=[(2.2, 1.4, 3.0, 1.4), (6.2, 1.4, 3.0, 1.4)])
    creamy = "#e2d2bf"
    b = windows([(1.4, .9, 6.0, 6.8, 1), (3.3, .8, 5.7, 6.9, 1, "#5a4a44")], WHITE, 1.45) + windows([(6.6, 1.3, 3.6, 4.8, 2, "#5a4a44")], WHITE) + gate(6.4, 2.4, 2.2, "#5a443c") + windows([(1.2, 1.4, 3.1, 4.4, 2)], WHITE, 1.45) + [slab(3.1, 4.0, 1.38, 1.45, 2.0, 4.3, "#6d4a3a")]
    b += [sheet(0, 5.0, -2.1, 1.45, 4.3, 5.6, dach, over=.02), slab(0, 5.0, -2.1, -2.0, 4.1, 4.32, dach), slab(.0, 4.5, .2, 1.45, 1.85, 2.0, SLAB)] + posts((.1, 4.8), -2.05, 4.2, "#a8483e", .12) + rail(.1, 4.5, .25, 2.0, .95, "#2f3034", .15) + [slab(8.2, 10.8, .6, 6.0, 2.6, 2.75, "#5d3f34")] + posts((10.6,), .7, 2.6, "#7a4a38", .14) + posts((10.6,), 5.8, 2.6, "#7a4a38", .14)
    b += [dict(rect_m=[2.0, 4.0, -3.4, -2.2], from_m=0, to_m=4.7, shape="cone", color="#5f7d72"), dict(rect_m=[.4, 1.9, -3.3, -2.2], from_m=0, to_m=1.4, shape="bush", color="#6a8a3a")] + fence(0, 6.0, -3.5, "iron", "#2f3034", REDB, (REDB, .25), 1.5) + fence(6.2, 11.5, -3.5, "iron", "#2f3034", REDB, None, 1.5)
    li("439564840", "Kremowy dom za srebrnym świerkiem, ul. Liliowa 11",
       "the right half of the pair with no. 9: cream-pink, the same zinc roof and the other half of the shared porch on red posts, black iron rails "
       "before a white window, a brown garage door at the right corner and a carport beside it, a blue spruce in front.", [22.9828276, 53.8348833], 8.2, 11.9, colors(creamy, zinc, WHITE, "#b09a88", chimney="#c9c6bc"), 7.2, [par(0, 8.2, 0, 10.9, 7.2, 10.2, zinc, creamy, (0, .3))], b, over=.3,
       low=[(-.5, 4.6, -.5, 1.45, .05), (-.5, 9, 10.92, 12.6, 5.6)], chimneys=[(1.2, 6.0, 11.2)], outer=[(3.0, 1.0, 3.2, 1.2), (6.5, 1.0, 5.4, 1.2)], rear=[(2.2, 1.4, 3.0, 1.4), (6.2, 1.4, 3.0, 1.4)])
    # 13
    lily, tinr, mahog = "#ece7da", "#8f979c", "#6d3f30"
    b = [body([(4.8, .1), (9.0, .1), (9.0, 6.3), (4.8, 10.55)], 1.0, 1.4, lily)] + windows([(3.3, 1.0, 6.4, 7.9, 2), (3.3, 1.0, 3.7, 5.2, 2), (3.0, 1.2, .9, 2.2, 2)], mahog) + windows([(6.7, 2.2, 5.6, 7.7, 3), (6.7, 2.2, 3.2, 5.1, 3), (6.8, 1.8, .9, 2.2, 2)], mahog, 1.0) + [slab(7.2, 7.8, .9, .93, 5.7, 6.5, mahog)]
    b += [slab(4.8, 9.0, -.1, 1.0, 5.55, 5.72, "#9aa39c"), slab(4.8, 9.0, -.1, 1.0, 2.8, 3.0, "#d8d3c6"), slab(8.8, 9.0, -.1, 1.0, 0, 6.2, lily)] + [body([(-2.0, 3.0), (.05, 3.0), (.05, 6.2), (-2.0, 4.2)], .0, .3, lily)] + [slab(-2.0, -1.65, 0, .3, 0, 3.0, lily)]
    b += [slab(-1.65, .02, .02, .06, 3.0, 4.2, "#8d867a")] + [pitch(-2.3, 4.0, 4.5, 10.95, -1.0, 11.1, tinr), pitch(4.5, 10.95, 9.7, 5.6, -1.0, 11.1, tinr), pitch(-2.3, 3.94, 4.5, 10.89, -.97, 1.0, "#7a3f30", .045), pitch(4.5, 10.89, 9.65, 5.6, -.97, 1.0, "#7a3f30", .045), slab(4.4, 4.6, -1.0, 11.1, 10.95, 11.12, tinr)]
    b += foliage([[-1.0, 9.8, .3, 3.3]], d=-2.6, size=.8, colors=("#8a9a34", "#7c8f34", "#6a8230", "#94a040")) + fence(-1.5, 10.5, -3.5, "pales", "#4d3a30", "#d9d6cd", ("#c9c6bc", .4), 1.5)
    li("439564893", "Biały dom pod jednym wielkim szczytem z łukiem, ul. Liliowa 13",
       "a white house whose steep gable covers the whole front and runs on at the left down to a little archway beside the wall: windows of dark red "
       "wood in the forward half, two loggias in the half set back, a pale roof of steel sheet on deep brown eaves; a tall clipped hedge "
       "of thujas over pales between white brick piers.", [22.9827688, 53.8347368], 9.0, 10.7, colors(lily, tinr, mahog, "#c9c2b4", chimney="#d9d6cd"), 6.0, [flat([.2, 8.8, 1.2, 10.5], tinr, 6.1)], b + [body([(0, 5.9), (9, 5.9), (9, 6.25), (4.5, 10.9), (0, 6.35)], 1.4, 10.7, lily), body([(0, 5.9), (4.8, 5.9), (4.8, 10.6), (4.5, 10.9), (0, 6.35)], 0, 1.4, lily)], party=False,
       low=[(4.8, 10, -.6, 1.0, .05)], chimneys=[(3.0, 6.5, 11.6)], outer=[(3.5, 1.1, 3.2, 1.3, mahog), (7.0, 1.1, 3.2, 1.3, mahog)], rear=[(2.6, 1.4, 3.2, 1.4), (6.2, 1.4, 3.2, 1.4), (4.4, 1.6, 6.6, 1.4)], facades=dict(left=holes((3.0, 1.1, 1.2, 1.3, mahog), (7.0, 1.1, 1.2, 1.3, mahog))), seen="the upper half of the front over the hedge")
    # the new house at 15
    ice, slate15 = "#e4e2de", "#5d6368"
    b = windows([(2.4, .9, 3.3, 5.2, 1), (5.4, .9, 3.3, 5.2, 1), (3.2, .8, 1.3, 2.4, 1), (5.0, .8, 1.3, 2.4, 1)], "#f0efec") + [p for t in (2.4, 5.4) for p in rail(t - .62, t + .62, -.16, 3.3, .85, "#6d7276", .16, ends=.12)]
    b += [slab(.3 + .24 * k, .48 + .24 * k, -3.55, -3.5, .1 + .05 * (k % 3), 1.35 + .1 * ((k * 7) % 4), ("#cfc5b2", "#c0b6a4", "#d8cfbe")[k % 3]) for k in range(26)] + [slab(.3, 6.4, -3.62, -3.56, y, y + .14, "#d5ccba") for y in (.5, 1.05)] + [slab(t - .22, t + .22, -3.75, -3.3, 0, 1.5, REDB, pattern="brick") for t in (0, 6.8)]
    li("1192609979", "Nowy biały dom bez okapów za płotem z surowych desek, ul. Liliowa",
       "a new house as plain as a drawing: smooth off-white walls, a steep gable without eaves flush with the slate-grey roof, four small windows "
       "set in pairs, the upper two with steel rails; along the pavement still a makeshift fence of raw boards between two brick piers.",
       [22.9827367, 53.8345724], 8.1, 11.0, colors(ice, slate15, "#f0efec", "#8a8a88", chimney="#c9c9c6"), 5.6, [gable([0, 8.1, 0, 11.0], 8.95, 5.6, slate15, ice, verge=[.02, .02])], b, party=False, over=.04, chimneys=[(4.8, 5.0, 9.8)], outer=[(3.0, 1.6, .3, 2.1), (7.5, 1.6, .3, 2.1)],
       rear=[(2.4, 1.6, .3, 2.1), (5.6, 1.6, .3, 2.1), (4.0, 1.2, 3.4, 1.4)], facades=dict(left=holes((3.0, 1.0, 1.0, 1.4), (7.0, .8, 1.4, .8))), seen="the front and the left side")
    # 17 and 19
    honey, pale17, zinc17, cedar = "#e8c98a", "#cddcae", "#a9b2b8", "#7a4a36"
    b = windows([(1.4, 1.5, 6.3, 7.1, 2), (3.1, .9, 5.7, 7.2, 1), (1.4, 1.4, 3.4, 4.3, 2), (3.2, .9, 3.1, 4.6, 1), (2.6, 1.0, 1.0, 1.9, 2), (5.1, 1.2, 8.8, 9.5, 1, "#8a7050")], WHITE)
    b = windows([(1.4, 1.5, 6.3, 7.1, 2), (3.1, .9, 5.7, 7.2, 1), (1.4, 1.4, 3.4, 4.3, 2), (3.2, .9, 3.1, 4.6, 1), (2.6, 1.0, 1.0, 1.9, 2)], WHITE) + windows([(6.4, 2.0, 5.7, 7.2, 3), (6.2, 1.9, 3.1, 4.6, 3), (5.9, .9, 1.0, 1.9, 1)], WHITE, 1.5) + windows([(5.2, 1.2, 8.7, 9.5, 1)], "#8a7050")
    b += [body([(4.2, 7.3), (8.2, 7.3), (8.2, 7.9), (5.05, 11.65), (4.2, 10.4)], 0, 1.5, honey)] + deck(4.2, 9.9, 5.3, .1, 1.5, "boards", cedar, "#c9a878") + [slab(7.95, 8.2, .02, 1.5, 0, 5.2, honey), slab(4.2, 8.2, .5, 1.5, 2.6, 2.8, "#b9a888")] + flight(10.4, 7.6, .1, 2.8, -.1, .9, "#8a8074", 10, cedar)
    b += [dict(rect_m=[4.6 + .7 * k, 5.2 + .7 * k, -.05, .25], from_m=6.1, to_m=6.5, shape="bush", color="#a83a50", top="#5f8a44") for k in range(4)] + fence(0, 11.5, -3.5, "pales", "#33463a", CREAMB, ("#c9c2ae", .4), 1.6)
    pair_house(li, "439564876", "Miodowy dom z rozległym szczytem, ul. Liliowa 17",
               "the left half of a pair: honey yellow on a pale green foot, a great lopsided gable whose peak stands over the plain bay's edge, a wide loggia "
               "with dark wooden boards and flowers under it, windows of several sizes, stairs at the side, a roof of pale steel sheet; dark green "
               "pales between cream brick piers.", [22.9826633, 53.8344184], 8.2, 10.8, 4.2, (5.05, 11.75), 1.2, (2.7, 8.6), 1.5, 2.0, honey, zinc17, "#7a4a36", 8.1, 10.6, b, mirror=True, ground=(2.0, pale17), out=-.6,
               cols=colors(honey, zinc17, WHITE, "#a9b88c", chimney="#6d4a40"), chimneys=[(.5, 5.4, 11.8), (2.0, 5.4, 11.5)], outer=side_holes())
    talc, fern = "#dcd5c6", "#a9cf9a"
    b = windows([(1.9, 1.5, 3.3, 4.6, 2)], WHITE) + gate(1.9, 2.5, 2.1, "#7a4c36") + windows([(5.2, 1.5, 2.8, 4.6, 2), (5.4, 1.6, .8, 1.8, 2, "#5a4a3a"), (4.9, .9, 5.7, 6.5, 1)], WHITE, 1.6) + deck(3.55, 8.0, 2.35, -.1, 1.6, "boards", "#6d473c", "#c9c2b0") + flight(9.6, 8.1, .1, 2.35, .4, 1.4, "#9a9488", 8, "#5a4a44")
    b += [dict(rect_m=[4.6 + .8 * k, 5.6 + .8 * k, -2.4, -1.4], from_m=0, to_m=1.2, shape="bush", color="#6f8a3c", top=("#c87a98", "#d8b0b8")[k % 2]) for k in range(4)] + fence(0, 11.5, -3.5, "pales", "#2f5a40", CREAMB, ("#c9c2ae", .35), 1.6)
    pair_house(li, "439564834", "Mały dom ze szczytem i zieloną bramą, ul. Liliowa 19",
               "the right half of the pair with no. 17, built a storey lower and nearly a cottage beside it: white-grey on a fresh green foot, a "
               "garage door of brown boards under one window, a small pointed gable over a balcony with brown boards, steel sheet on the roof; bright "
               "green pales and gate.", [22.9826470, 53.8343461], 8.0, 10.8, 3.55, (5.05, 9.0), 1.55, (3.4, 5.7), 1.6, .75, talc, zinc17, "#a39a88", 5.4, 8.3, b, ground=(2.1, fern), cols=colors(talc, zinc17, WHITE, "#8fb884", chimney="#a39a8c"),
               chimneys=[(2.6, 5.6, 9.4)], outer=[(4.0, 1.1, 2.8, 1.2), (7.5, 1.0, 2.8, 1.2)], rear=[(2.0, 1.4, 2.8, 1.4), (6.0, 1.2, 2.8, 1.4)], out=-.5)
    # 21 and 23
    linen, taupe21, char = "#ddd5cb", "#c9bcb0", "#4a4c50"
    b = windows([(1.3, 1.0, 5.2, 6.4, 2), (4.2, 2.0, 5.1, 6.4, 3), (1.3, 1.0, 2.4, 3.7, 2), (4.3, 2.0, 1.9, 3.6, 3), (1.4, 1.0, .5, 1.0, 1)], WHITE) + [slab(t - w / 2, t + w / 2, -.03, 0, 3.85, 5.0, taupe21) for t, w in ((1.3, 1.1), (4.2, 2.2))] + deck(2.9, 5.7, 1.75, -1.0, 0, "boards", "#7a5648", "#9a948a", .9)
    b += [dict(rect_m=[3.4 + .3 * k, 3.9 + .3 * k, -1.3, -.9], from_m=2.1, to_m=2.65, shape="bush", color="#c04038", top="#7a8a4a") for k in range(4)] + [slab(0, 6.3, -.035, 0, 0, 1.45, "#7d7976"), slab(5.6, 6.2, -.05, 0, 3.75, 3.9, "#8a8a88"), dict(rect_m=[4.4, 6.4, -3.0, -1.2], from_m=0, to_m=2.8, shape="bush", color="#7c8f3c", top="#8a9a48")] + fence(0, 9.8, -3.5, "pales", "#5a6b34", CREAMB, ("#c9c2ae", .4), 1.45)
    li("439564790", "Dom z balkonem pełnym pelargonii, ul. Liliowa 21",
       "the left half of a plain pair of two storeys over a cellar: pale beige-pink with darker panels between white windows, a small balcony of brown "
       "boards with red geraniums before the widest of them; green pales between cream brick piers with stone caps.", [22.9825635, 53.8341776], 6.3, 11.3, colors(linen, char, WHITE, "#7d7976", chimney="#a5604a"), 7.9, [par(0, 6.3, 0, 11.3, 7.9, 11.0, char, linen, (0, .15))], b, mirror=True, over=.15,
       chimneys=[(.5, 5.2, 11.9)], outer=[(3.0, 1.0, 2.4, 1.2), (7.5, 1.0, 2.4, 1.2), (5.4, 1.0, 5.2, 1.1)], rear=[(1.6, 1.3, 2.4, 1.3), (4.6, 1.3, 2.4, 1.3), (1.6, 1.3, 5.2, 1.2), (4.6, 1.3, 5.2, 1.2)])
    b = windows([(1.1, 1.0, 5.2, 6.4, 2), (3.9, 1.9, 5.2, 6.4, 2), (1.1, 1.0, 2.3, 3.6, 2), (4.0, 1.9, 2.3, 3.6, 3)], "#a5502c") + [slab(t - w / 2, t + w / 2, -.03, 0, 3.85, 5.0, taupe21) for t, w in ((1.1, 1.1), (3.9, 2.1))] + [slab(0, 6.2, -.035, 0, 0, 1.45, "#7d7976"), slab(2.9, 5.1, -.2, 0, 2.05, 2.2, "#6d5a50")]
    b += [dict(rect_m=[.4 + 1.2 * k, 2.4 + 1.2 * k, -2.6, -.8], from_m=0, to_m=1.9, shape="bush", color="#6d8a3c", top="#c5cfae") for k in range(4)] + [slab(6.4, 9.6, 3.0, 8.0, 2.4, 2.55, "#4a4a4c")] + posts((9.4,), 3.1, 2.4, "#6d4a3a", .14) + posts((9.4,), 7.8, 2.4, "#6d4a3a", .14)
    b += [slab(-.0, 11.5, -3.7, -3.4, -.1, .6, "#a09488")] + rubble(((0, -3.7), (12, -3.7)), 0, 11.5, .02, .58, "#a09488", GRANITES, size=.38) + [p for t in (.4, 3.9, 7.6, 11.1) for p in [slab(t - .4, t + .4, -3.85, -3.25, -.1, 1.55, "#a08a7c"), *rubble(((t - .4, -3.85), (t + .4, -3.85)), .02, .78, .02, 1.5, "#a09488", GRANITES, size=.36)]] + [sheet(t - .45, t + .45, -4.0, -3.55, 1.55, 1.85, "#8a7a66", over=.05) for t in (.4, 3.9, 7.6, 11.1)] + [slab(t0 + .12 + .17 * k, t0 + .12 + .17 * k + .13, -3.57, -3.53, .65, 1.25 + .5 * (1 - ((k - 8) / 8) ** 2), "#b0603a") for t0 in (.75, 4.35, 8.0) for k in range(16)]
    li("439564818", "Dom za płotem z polnych kamieni i rudych desek, ul. Liliowa 23",
       "the right half of the pair with no. 21: the same render with windows of golden brown; what catches the eye is its fence, piers and a base of "
       "split field stones in grey, pink and rust under little roofs of shingles, with arched panels of orange-brown boards between them.", [22.9825480, 53.8341222], 6.2, 11.3, colors(linen, char, "#a5502c", "#7d7976", chimney="#8a8478"), 7.9, [par(0, 6.2, 0, 11.3, 7.9, 11.0, char, linen, (0, .15))], b, over=.15,
       chimneys=[(.5, 5.2, 11.9)], outer=[(3.5, 1.0, 5.2, 1.1, "#a5502c"), (6.5, 1.0, 5.2, 1.1, "#a5502c"), (4.5, 1.0, 3.6, .8, "#a5502c"), (6.8, .9, .4, 2.0, "#6d4a3a")], rear=[(1.6, 1.3, 2.4, 1.3), (4.6, 1.3, 2.4, 1.3), (1.6, 1.3, 5.2, 1.2), (4.6, 1.3, 5.2, 1.2)])
    # 25 and 27
    vanilla, ochre25, gull, cop25 = "#efe3bd", "#dcb878", "#7d858a", "#94502c"
    b = windows([(1.6, 1.8, 5.9, 7.1, 3), (6.0, 1.8, 5.9, 7.1, 3), (1.6, 1.8, 3.3, 4.5, 3), (6.0, 1.8, 3.3, 4.5, 3), (1.7, 1.2, 1.0, 2.0, 2), (5.9, 1.3, 1.0, 2.0, 2), (4.1, 1.3, 8.4, 9.2, 1)], cop25) + [slab(0, 8.3, -.045, 0, 2.3, 2.42, "#5d7f78")]
    b = [slab(t - w / 2 - .22, t + w / 2 + .22, -.035, 0, y0 - .2, y1 + .22, "#f0d39c") for t, w, y0, y1 in ((1.6, 1.8, 5.9, 7.1), (6.0, 1.8, 5.9, 7.1), (1.6, 1.8, 3.3, 4.5), (6.0, 1.8, 3.3, 4.5), (4.1, 1.3, 8.4, 9.2))] + b
    b += [slab(8.0, 9.6, 2.8, 5.0, 4.4, 4.55, SLAB)] + rail(8.1, 9.55, 2.85, 4.55, .95, "#3a3a40", .15) + [slab(9.53, 9.57, 2.85, 5.0, y, y + .05, "#3a3a40") for y in (4.65, 5.45)] + [slab(8.3, 9.4, 1.6 + .3 * k, 1.9 + .3 * k, -.2, .2 * (k + 1), "#b08a68") for k in range(8)] + [slab(8.3, 9.5, 4.2, 4.4, 0, 4.4, "#d9b06a")]
    b += fence(-1.5, 4.0, -6.6, "iron", "#2d2d31", "#dfb878", ("#dfb878", .45), 1.65) + fence(4.3, 9.3, -6.6, "iron", "#2d2d31", "#dfb878", None, 1.7, 5) + [slab(9.6, 11.6, -6.75, -6.45, 0, 1.4, "#dfb878", pattern="brick")]
    li("439564778", "Waniliowy dom z oknami w obwódkach, ul. Liliowa 25",
       "a house with its gable to the street, vanilla above and ochre below a thin green line, brown windows of three lights in apricot surrounds, one "
       "in the peak; a side entrance under a small balcony, a paved yard behind iron gates with cream brick piers.", [22.9824949, 53.8339677], 8.3, 10.2, colors(vanilla, gull, cop25, ochre25, chimney="#8a5a4a"), 7.4, [gable([0, 8.2, 0, 10.2], 10.75, 7.4, gull, vanilla, verge=[.35, .3]), par(0, 8.2, 6.4, 10.2, 7.4, 10.6, gull, vanilla, (.3, .3))][:1], b, party=False, over=.4,
       ground=(2.3, ochre25), chimneys=[(4.2, 7.6, 11.6)], outer=[(4.0, 1.0, 4.6, 2.0, cop25), (3.0, .9, .3, 2.0, cop25), (7.5, 1.0, 3.2, 1.2, cop25)], rear=[(2.0, 1.4, 3.3, 1.3), (6.0, 1.4, 3.3, 1.3)], facades=dict(left=holes((3.0, 1.1, 3.3, 1.2, cop25), (7.0, 1.1, 3.3, 1.2, cop25), (3.0, 1.1, 5.9, 1.1, cop25))), seen="the front and the right side")
    moss, choco, cord = "#b5c08c", "#6a4438", "#96453a"
    b = [slab(t - .62, t + .62, -.035, 0, 4.55, 7.0, "#d3d9b4") for t in (2.7, 5.4)] + windows([(2.7, .95, 4.65, 6.8, 1), (5.4, .95, 4.65, 6.8, 1)], "#5a4034", -.03) + windows([(2.4, 1.6, 1.3, 2.7, 2), (5.8, 1.6, 1.3, 2.7, 2)], "#5a4034") + deck(-.1, 8.1, 4.4, -1.2, 0, "iron", "#3a3634", "#c9c5a8", .95) + [slab(3.9, 4.2, -.9, -.75, 9.3, 10.0, choco)]
    b += foliage([[-2.4, 11.0, .2, 3.2]], d=-5.6, size=.85, colors=("#5a7a30", "#66863a", "#4f6e2c")) + fence(-2, 11.5, -6.6, "iron", "#2d2d31", None, ("#8a7a6a", .2), 1.4)
    li("439564732", "Zielony dom z balkonem na całą szerokość szczytu, ul. Liliowa 27",
       "a house under a steep brown gable: moss green, two glazed doors in paler surrounds opening on a balcony of iron bars across the whole front, "
       "chimneys of red brick on the left slope; a clipped hedge hides the ground floor.", [22.9824121, 53.8338341], 8.1, 9.9, colors(moss, choco, "#5a4034", "#8d946c", chimney="#a5503c"), 5.75, [gable([0, 8.1, 0, 9.9], 10.3, 5.75, choco, moss, verge=[1.0, .4])], b, party=False, over=.8,
       chimneys=[(2.4, 2.6, 9.9), (2.2, 6.0, 9.6)], outer=[(3.0, 1.2, 1.3, 1.3), (7.0, 1.2, 1.3, 1.3)], rear=[(2.4, 1.4, 1.3, 1.4), (5.8, 1.4, 1.3, 1.4), (4.0, 1.6, 4.6, 1.4)], facades=dict(left=holes((3.0, 1.2, 1.3, 1.3), (7.0, 1.2, 1.3, 1.3))), seen="the upper half of the front and the left roof slope")
    # 4 and 2, on the other side
    biscuit, mocha, night4, granite = "#ddc9a8", "#5a3f38", "#4a4444", "#8a8f98"
    b = windows([(6.4, 1.8, 6.0, 7.8, 3), (2.4, 1.0, 6.0, 7.6, 2), (6.4, 1.4, 3.6, 5.0, 2), (4.4, 1.0, 2.9, 5.0, 1), (2.2, 1.0, 3.6, 4.8, 2)], "#6d4438", 1.8) + [slab(3.0, 3.9, 1.0, 1.8, 2.8, 5.1, "#4a3c38"), slab(3.9, 4.9, 1.74, 1.8, 2.9, 5.1, "#5a3a30")]
    b += deck(1.2, 8.0, 5.6, .5, 1.8, "iron", "#a9adb2", "#cdb996", .95) + deck(.0, 5.2, 2.8, .0, 1.8, "iron", "#a08a78", "#cdb996", .95) + [slab(0, 3.3, .1, 1.8, 0, 2.63, biscuit)] + gate(1.6, 2.4, 2.1, "#6d4a3c", d=.1) + flight(7.6, 5.2, .1, 2.8, .3, 1.3, "#7d7474", 11, "#a08a78")
    b += [dict(rect_m=[.3 + .9 * k, .9 + .9 * k, .0, .4], from_m=3.6, to_m=4.1, shape="bush", color="#a83a48", top="#6f8a50") for k in range(4)] + [slab(8.2, 11.0, 2.4, 8.2, 2.3, 2.5, mocha)] + posts((10.8,), 2.5, 2.3, mocha, .15) + posts((10.8,), 8.0, 2.3, mocha, .15) + fence(0, 12, -3.4, "slats", "#5d443e", "#5a5458", ("#8a8682", .1), 1.75, 4)
    li("440050115", "Beżowy dom z dwoma tarasami i schodami, ul. Liliowa 4",
       "the left half of a pair, renewed: warm beige with dark brown windows, a terrace with pots of flowers over the garage and curved iron stairs up to it, a "
       "second balcony of steel along the whole upper floor, a carport at the side; solid brown slats close the yard.", [22.9822181, 53.8341775], 8.2, 11.5, colors(biscuit, night4, "#6d4438", "#8a7a68", chimney="#a5604a"), 7.6, [par(0, 8.2, 1.2, 11.5, 7.6, 10.3, night4, biscuit, (0, .4))], b, mirror=True, over=.5,
       low=[(-.5, 9.0, -.5, 1.8, .05)], chimneys=[(.8, 6.4, 11.5)], outer=[(4.0, .8, 6.2, .9), (4.0, .8, 4.0, .9), (7.5, 1.0, 4.0, 1.2)], rear=[(2.0, 1.4, 3.4, 1.4), (6.0, 1.4, 3.4, 1.4)], seen="the front and the left side")
    bone = "#d6d3cb"
    b = windows([(2.2, 1.5, 6.2, 7.6, 2), (5.4, 1.5, 6.2, 7.6, 2), (2.0, 1.3, 3.4, 5.1, 2), (4.0, 1.0, 3.2, 5.1, 1), (6.0, 1.3, 3.6, 5.1, 2)], "#4d4846") + [slab(t - w / 2 - .25, t + w / 2 + .25, -.035, 0, y0 - .25, y1 + .25, granite) for t, w, y0, y1 in ((2.2, 1.5, 6.2, 7.6), (5.4, 1.5, 6.2, 7.6))]
    b += [slab(.6, 8.6, -1.4, 0, 5.4, 5.58, "#e2dfd6")] + deck(.6, 6.6, 2.8, -1.4, 0, "boards", "#e6e3da", "#c9c5bc", .9) + flight(9.2, 6.6, .1, 2.8, -1.3, -.3, "#a59f94", 11, "#3a3a3e") + [dict(rect_m=[.9 + .8 * k, 1.6 + .8 * k, -1.75, -1.35], from_m=3.3, to_m=3.9, shape="bush", color=("#a83a40", "#8a4a6a")[k % 2], top="#6f8a50") for k in range(7)]
    b += [slab(.8, 6.4, -.05, 0, .1, 2.2, "#6d5a50")] + fence(0, 9.0, -3.4, "slats", "#5d443e", "#5a5458", ("#8a8682", .1), 1.75, 4.5) + fence(9.4, 13.4, -3.4, "pales", "#a5703c", None, None, 1.4)
    li("440050121", "Szary dom z kwietnym tarasem, ul. Liliowa 2",
       "the right half of the pair with no. 4: pale grey, dark windows in blue-grey surrounds above, a terrace with white level boards heavy with "
       "geraniums over the ground floor and a flat canopy on it, stairs down to the right.", [22.9822132, 53.8342524], 8.4, 10.2, colors(bone, night4, "#4d4846", "#8a8682", chimney="#5a5458"), 8.35, [par(0, 8.4, 0, 10.2, 8.35, 11.0, night4, bone, (0, .7))], b, over=.7,
       chimneys=[(1.0, 5.2, 11.9)], outer=[(3.0, 1.1, 3.4, 1.4), (6.8, 1.1, 3.4, 1.4), (5.0, 1.0, 6.2, 1.2)], rear=[(2.0, 1.4, 3.4, 1.4), (5.6, 1.4, 3.4, 1.4), (2.0, 1.4, 6.2, 1.3)])


def kalinowa(street):
    ka = street("ulica Kalinowa")
    # 2: the villa with the gabled porch
    mist, graph, peach, brickp, cream2, ebony = "#d8d5cc", "#3f444b", "#dcae90", "#a8503c", "#ece4d0", "#2f2a28"
    F = ((0, 0), (20, 0))
    b = [slab(t0, t1, -2.2, -1.6, 0, 6.4, brickp, pattern="brick") for t0, t1 in ((5.75, 6.4), (10.0, 10.65))] + [slab(5.7, 10.7, -2.25, 1.0, 6.4, 6.75, cream2), body([(5.7, 6.75), (10.7, 6.75), (8.2, 9.9)], -2.2, 1.0, cream2, pattern="timber")] + [slab(7.95, 8.45, -2.26, -2.2, 7.9, 8.3, ebony)]
    b += [pitch(5.1, 5.95, 8.2, 10.0, -2.6, 3.0, graph), pitch(8.2, 10.0, 11.3, 5.95, -2.6, 3.0, graph), pitch(5.1, 5.7, 8.2, 9.75, -2.65, -2.6, graph, .42), pitch(8.2, 9.75, 11.3, 5.7, -2.65, -2.6, graph, .42)]
    b += [slab(6.4, 10.0, .97, 1.1, 2.0, 6.4, peach), slab(7.4, 9.0, .9, .97, 2.05, 4.4, ebony), slab(8.05, 8.35, .85, .9, 2.4, 4.2, "#6f8290"), slab(5.8, 10.6, -2.2, 1.05, 1.75, 2.0, "#a5604a")]
    b += [slab(6.9, 9.5, -2.2 - .3 * (k + 1), -2.2 - .3 * k, -.2, 1.95 * (7 - k) / 8, "#b06a50") for k in range(7)] + pitch_rails(6.85, -2.2, -4.3, 2.0, .2, "#5d3a2c") + pitch_rails(9.55, -2.2, -4.3, 2.0, .2, "#5d3a2c") + [p for t0, t1 in ((6.4, 6.9), (9.5, 10.0)) for p in rail(t0, t1, -2.1, 2.0, .9, ebony, .12)]
    b += [slab(6.55, 6.7, .85, .97, 3.4, 3.9, ebony), slab(9.7, 9.85, .85, .97, 3.4, 3.9, ebony)]
    # the curved bay under its own gable
    bay = [[10.7, 1.1], [10.75, .1], [11.4, -.25], [12.4, -.35], [13.2, -.15], [13.9, .6], [14.0, 1.1]]
    b += [dict(shape="prism", rect_m=[10.7, 14.0, -.35, 1.1], plan_m=bay, from_m=0, to_m=7.4, color=mist, top=graph), dict(shape="prism", rect_m=[10.68, 14.02, -.37, 1.1], plan_m=[[10.68, 1.1], [10.72, .08], [11.39, -.28], [12.4, -.38], [13.22, -.18], [13.93, .58], [14.02, 1.1]], from_m=0, to_m=1.6, color=peach, top=peach)]
    b += [body([(10.6, 7.35), (14.1, 7.35), (14.1, 7.7), (12.35, 10.3), (10.6, 7.7)], -.35, 4.0, mist), pitch(10.0, 6.75, 12.35, 10.35, -.9, 4.4, graph), pitch(12.35, 10.35, 14.9, 6.45, -.9, 4.4, graph), pitch(10.0, 6.5, 12.35, 10.1, -.95, -.9, graph, .42), pitch(12.35, 10.1, 14.9, 6.2, -.95, -.9, graph, .42)]
    b += windows([(12.35, 1.9, 5.4, 6.7, 2), (12.35, 1.9, 2.7, 4.2, 2)], "#4d3a34", -.38) + [arch(11.45, 13.25, 7.75, 8.7, "#4d3a34", d=-.35, out=.05), arch(11.55, 13.15, 7.83, 8.6, "#5d7590", d=-.35, out=.08), slab(12.05, 12.1, -.46, -.4, 7.83, 8.55, "#4d3a34"), slab(12.6, 12.65, -.46, -.4, 7.83, 8.55, "#4d3a34")]
    b += windows([(16.0, 2.3, 2.6, 4.2, 2)], "#4d3a34", 1.0) + [slab(14.85, 17.15, .96, 1.0, 2.4, 4.4, "#e6e2d6")] + pane(2.6, .5, 3.0, 4.6, "#4d3a34", 1, d=.8) + pane(3.4, .5, .4, 1.4, "#4d3a34", 1, d=.8) + [slab(2.1, 6.0, .2, 3.4, 7.6, 7.78, graph), slab(2.3, 5.8, .5, 3.2, 0, 7.6, mist), slab(2.3, 5.8, .48, .5, 0, 1.6, peach)]
    b += [slab(3.9, 5.2, 2.2, 3.4, 7.8, 9.6, "#4a525c"), slab(3.8, 5.3, 2.1, 3.5, 9.6, 9.75, graph)] + [slab(13.4, 13.45, -1.6, -1.55, 2.0, 3.6, "#8a8a88"), slab(13.05, 13.42, -1.6, -1.57, 2.6, 3.0, "#eceae6"), slab(13.05, 13.42, -1.6, -1.57, 2.25, 2.6, "#b03a40")]
    b += [dict(rect_m=[11.2, 13.0, -2.6, -1.2], from_m=0, to_m=1.7, shape="bush", color="#3f5a30"), dict(rect_m=[13.2, 15.0, -2.6, -.8], from_m=0, to_m=4.0, shape="cone", color="#6f8a80"), dict(rect_m=[.6, 2.0, -2.0, -.8], from_m=0, to_m=2.0, shape="cone", color="#7f9438"), dict(rect_m=[3.0, 4.2, -2.0, -.8], from_m=0, to_m=2.3, shape="cone", color="#7f9438")]
    b += fence(-1.5, 6.6, -4.9, "pales", "#7a665c", REDB, (REDB, .35), 1.45, 4) + fence(9.7, 22, -4.9, "pales", "#7a665c", REDB, (REDB, .35), 1.45, 4) + [slab(6.9, 9.4, -4.93, -4.88, .2, 1.4, "#7a665c", pattern="timber_upright")]
    ka("439564722", "Willa z gankiem na ceglanych filarach, ul. Kalinowa 2",
       "a villa that could stand by a boulevard: in the middle a tall gabled porch on two piers of red brick with a boarded white gable, wide terracotta steps with "
       "wooden rails and a black door in a peach recess; beside it a curved bay under a second gable with a half-round window in the peak; "
       "pale grey walls on a peach foot, a graphite roof with long low eaves, a flag by the bay.", [22.9749855, 53.8356652], 18.4, 11.8, colors(mist, graph, "#4d3a34", peach, chimney="#3f444b"), 6.0,
       [par(0, 18.4, .8, 10.4, 6.0, 10.4, graph, mist, (.3, .5)), gable([8.8, 13.4, 5.0, 11.8], 10.3, 7.4, graph, mist, verge=[0, .4])], b, party=False, over=.55, ground=(1.6, peach), low=[(5.6, 14.1, -.8, 1.06, .05)] ,
       outer=[(3.0, 1.4, 2.6, 1.4, "#4d3a34"), (7.0, 1.2, 2.6, 1.4, "#4d3a34")], rear=[(4.0, 1.6, 2.6, 1.4), (11.0, 1.8, 2.2, 2.0), (15.5, 1.6, 2.6, 1.4), (11.0, 1.6, 5.6, 1.4)], facades=dict(left=holes((2.5, 1.2, 2.6, 1.4, "#4d3a34"), (6.0, 1.2, 2.6, 1.4, "#4d3a34"))))
    # 3
    alb, coralr, brick3 = "#ece6d8", "#b0463a", "#a5523f"
    b = [slab(t - .22, t + .22, .15, .59, 0, 3.7, "#ddd2c0") | dict(shape="column") for t in (6.9, 7.6, 11.0, 11.35)] + [slab(t - .28, t + .28, .1, .65, 0, .3, brick3) for t in (6.9, 7.6, 11.0, 11.35)] + [slab(6.6, 11.3, .05, 4.3, 3.45, 3.8, alb)]
    b += gate(9.3, 3.0, 2.5, "#8d4a34", d=4.25) + [slab(9.27, 9.33, 4.1, 4.17, .1, 2.45, "#6d3a28"), slab(8.9, 9.0, 1.4, 1.5, 3.1, 3.5, "#2f2a28"), slab(6.8, 7.7, 3.9, 4.25, .1, 2.6, "#5a3a30")] + windows([(2.0, 1.9, 1.3, 2.8, 3)], "#7a4a34", 3.5) + [slab(0, 3.7, 3.46, 3.5, 0, .6, brick3)]
    b += [slab(1.8, 5.0, 4.6, 7.5, 5.0, 6.3, alb), body([(1.8, 6.3), (5.0, 6.3), (3.4, 7.5)], 4.6, 8.0, alb), pitch(1.2, 5.95, 3.4, 7.6, 4.2, 8.4, coralr), pitch(3.4, 7.6, 5.6, 5.95, 4.2, 8.4, coralr)] + windows([(3.4, 1.4, 5.5, 6.3, 2)], WHITE, 4.6)
    b += [slab(11.45, 13.0, 5.0, 9.6, 3.6, 3.78, SLAB)] + [slab(12.9, 12.95, 5.05, 9.55, y, y + .05, "#3a3a3c") for y in (3.9, 4.65)] + [slab(3.0, 5.6, 1.0, 4.2, 0, .2 * k + .2, "#a86a54") for k in (0,)] + fence(-1, 14.5, -4.8, "iron", "#403c3b", REDB, (REDB, .15), 1.6, 5.2)
    ka("439564928", "Parterowy dom z kolumnami pod czerwoną dachówką, ul. Kalinowa 3",
       "a bungalow under a roof of bright red tiles with a hipped arm reaching out over the drive: cream walls on a brick-red foot, a carport before the garage carried "
       "by four white columns with a lantern between them, panelled brown garage doors, a small gabled dormer, black iron between red brick piers.",
       [22.9752948, 53.8355987], 11.4, 13.8, colors(alb, coralr, "#7a4a34", brick3, chimney="#a5503c"), 3.95, [par(0, 11.4, 3.5, 13.8, 3.95, 7.6, coralr, alb, (.4, .4)), gable([6.5, 11.4, 0, 8.6], 6.1, 3.95, coralr, alb, kind="hip")], b, party=False, over=.6, low=[(6.5, 12.2, -.7, 4.25, .05), (3.7, 6.5, 3.0, 4.35, .05)],
       chimneys=[(5.0, 7.6, 8.4), (8.6, 8.4, 8.4)], outer=[(6.5, 1.0, 3.9, 1.9), (8.5, 1.2, 1.2, 1.3)], rear=[(3.0, 1.6, 1.2, 1.3), (8.0, 1.8, .3, 2.1)], facades=dict(left=holes((6.0, 1.2, 1.2, 1.3), (9.5, 1.2, 1.2, 1.3), (8.5, 1.2, 4.4, 1.3))))
    # 5
    chalk5, lemon, brick5, dark5 = "#e4e2d2", "#dfcf8c", "#8d5a48", "#594943"
    b = windows([(5.0, 1.8, 6.3, 7.6, 2), (8.2, 1.8, 6.3, 7.6, 2), (8.4, 1.9, 3.4, 5.0, 2), (4.9, 2.2, 2.9, 5.1, 3), (4.6, 1.0, .2, 2.4, 1), (7.8, 1.8, 1.2, 2.3, 2)], "#4d3f3a", 1.0) + windows([(1.9, 1.8, .9, 2.4, 3)], "#4d3f3a", 0) + windows([(1.9, 1.9, 3.3, 4.8, 3)], "#4d3f3a", .7)
    b += [slab(0, 4.2, -.03, 0, 0, 2.6, brick5, pattern="brick"), slab(4.2, 10.32, .97, 1.0, 0, 2.6, brick5, pattern="brick"), slab(0, 4.2, .67, .72, 2.7, 5.2, lemon), slab(0, .5, .0, .7, 2.6, 5.2, chalk5), slab(0, 4.2, .0, .72, 5.2, 5.95, chalk5), slab(3.95, 4.2, .0, 1.0, 2.6, 5.2, chalk5)]
    b += deck(-.2, 6.5, 2.75, -1.0, 1.0, "iron", "#4a403c", "#a59a88", 1.0) + [dict(rect_m=[t, t + .6, -1.3, -.95], from_m=y, to_m=y + .4, shape="bush", color=c, top=c2) for t, y, c, c2 in ((.0, 3.6, "#c83a40", "#e0606a"), (1.4, 3.6, "#c83a40", "#e0606a"), (4.2, 3.6, "#c83a40", "#e0606a"), (5.7, 3.6, "#c83a40", "#e0606a"), (.4, 2.85, "#7a8f3c", "#8aa04a"), (2.8, 2.85, "#a84a70", "#7a8f3c"), (5.0, 2.85, "#a84a70", "#7a8f3c"))]
    b += [dict(rect_m=[t, t + 1.5, -1.9, -.5], from_m=0, to_m=y, shape="cone", color="#4f7034") for t, y in ((3.6, 2.6), (6.8, 2.3), (8.2, 2.1))] + [dict(rect_m=[-.8 + .9 * k, .5 + .9 * k, -4.0, -2.8], from_m=0, to_m=1.6, shape="bush", color="#6f8a3c", top="#e2dcd0") for k in range(4)] + fence(-1.5, 12.5, -4.7, "iron", "#5a4036", "#6a4438", ("#7a5444", .2), 1.6, 3.3)
    ka("439564934", "Dom z ukwieconym balkonem i ceglastym parterem, ul. Kalinowa 5",
       "a house of two bays: a tall white one and a lower wing with a lemon-yellow loggia, joined by a balcony of iron bars hung with geraniums, dark windows, a "
       "ground floor faced with brown brick, a dark flat-looking roof; hydrangeas and clipped spruces behind arched iron panels.", [22.9751108, 53.8354690], 10.3, 11.2, colors(chalk5, dark5, "#4d3f3a", "#7a5444", chimney="#8a5a4a"), 8.2,
       [dict(par(3.6, 10.3, .9, 11.2, 8.2, 9.5, dark5, chalk5), kind="hip"), par(0, 3.7, 0, 9.7, 6.2, 9.0, dark5, chalk5, (.4, 0))], b, party=False, over=.65, low=[(-.6, 4.2, -.6, .7, .05), (-.6, 4.2, .7, 1.05, 6.2), (-.6, 3.7, 1.0, 10.4, 6.2)], outer=[(3.5, 1.2, 3.4, 1.4), (7.5, 1.2, 3.4, 1.4)], rear=[(2.0, 1.4, 3.4, 1.4), (7.0, 1.4, 3.4, 1.4), (7.0, 1.4, 6.3, 1.3)],
       facades=dict(left=holes((3.0, 1.2, 3.4, 1.3), (7.0, 1.2, 3.4, 1.3))), ground=(2.6, brick5), seen="the front and a slant of the right side")

    # 4
    sagey, dark4 = "#c3cfb4", "#4c4542"
    b = windows([(6.0, 1.5, 6.4, 7.6, 2), (7.1, 1.3, 3.7, 5.1, 2), (7.2, .9, 1.3, 2.5, 1)], "#5a4038") + windows([(2.9, 1.9, 3.2, 5.0, 3), (3.0, 1.8, .9, 2.4, 2)], "#5a4038", 1.5) + [body([(0, 5.35), (4.9, 5.35), (4.9, 10.9), (0, 6.2)], 0, 1.5, sagey), slab(0, .3, .02, 1.5, 0, 5.4, sagey), slab(4.8, 5.0, .02, 1.5, 0, 5.4, sagey)]
    b += deck(.3, 4.9, 2.9, .0, 1.5, "iron", "#3a3432", "#b5bfa4", .95) + [wedge(-.05, 2.6, 2.6, 8.8, 6.0, 7.0, 8.2, sagey, "t"), sheet(-.05, 3.2, 2.4, 9.0, 7.0, 8.4, dark4, "t", over=.2), slab(-.09, -.05, 3.2, 8.2, 6.4, 6.9, "#5a4038")]
    b += [dict(rect_m=r, from_m=0, to_m=y, shape="bush", color="#6d8f3c", top="#85a24c") for r, y in (([.8, 3.0, -3.0, -1.0], 1.4), ([3.6, 7.0, -3.2, -.8], 2.2), ([7.4, 9.6, -3.2, -1.0], 2.6))] + fence(-2, 13, -4.8, "mesh", "#6a4038", None, ("#9a948a", .2), 1.6, 3.4)
    front_gable(ka, "439564863", "Szałwiowy dom z narożną loggią, ul. Kalinowa 4",
                "a wide steep gable in sage green: at its left corner a loggia with thin iron bars above another opening, brown windows of different sizes scattered over "
                "the right half, a long low dormer in the left slope, dark tiles on deep eaves; round clipped shrubs behind a low mesh fence.",
                [22.9747988, 53.8354987], 8.4, 9.6, (4.9, "left"), 1.5, (4.9, 11.0), (6.3, 7.4), sagey, dark4, b, cols=colors(sagey, dark4, "#5a4038", "#a07a68", chimney="#8a5a4a"), ground=None, outer=[(3.0, 1.1, 3.6, 1.3, "#5a4038"), (7.0, 1.1, 3.6, 1.3, "#5a4038")],
                rear=[(2.0, 1.4, 3.6, 1.4), (6.0, 1.4, 3.6, 1.4)], seen="the front and the left side", facades=dict(left=holes((4.6, 1.8, 3.6, 1.2, "#5a4038"), (4.8, 1.0, 1.0, 1.2, "#5a4038"), (2.8, 1.0, 1.0, 1.2, "#5a4038"))))
    # 6
    apple, thyme, zinc6 = "#9cc75f", "#b9c79c", "#98a2a4"
    b = [slab(0, 4.4, -.03, 0, 2.3, 6.3, apple), body([(.0, 6.3), (4.38, 6.3), (4.38, 10.2), (0, 7.05)], -.03, 0, apple)] + windows([(2.7, 1.5, 5.8, 7.0, 2), (2.8, 1.5, 3.3, 4.6, 2), (2.7, 1.9, .9, 2.0, 2, WHITE)], WHITE, -.03) + windows([(6.1, 1.1, 5.8, 7.1, 2), (6.2, 1.0, 3.3, 4.6, 2), (5.2, .7, 8.4, 8.9, 1, "#4a3a34")], WHITE)
    b += [slab(t - w_ / 2 - .16, t + w_ / 2 + .16, d - .02, d, y0 - .16, y1 + .16, "#d9d9d2") for t, w_, y0, y1, d in ((2.7, 1.5, 5.8, 7.0, -.03), (2.8, 1.5, 3.3, 4.6, -.03), (6.1, 1.1, 5.8, 7.1, 0), (6.2, 1.0, 3.3, 4.6, 0))]
    b += [slab(7.4, 9.6, -1.1, .3, 4.95, 5.12, "#6d8a7a"), slab(7.6, 8.7, -.06, 0, 2.6, 4.7, "#6d3a34"), slab(9.05, 9.6, -1.0, .3, 2.5, 4.95, "#a3a79c"), slab(5.6, 9.2, -1.2, 0, 2.2, 2.4, "#a8a396"), wedge(6.0, 9.2, -1.2, -.05, 0, 2.1, 2.1, "#8d8a80")] + [slab(9.62, 9.66, -.9, .2, 3.3, 4.6, "#5d6a70")]
    b += [dict(rect_m=[-1.6 + 1.5 * k, .6 + 1.5 * k, -4.0, -2.0], from_m=0, to_m=2.8 - .3 * (k % 3), shape="bush", color="#66833a", top=("#7a9644", "#c8b040")[k % 2]) for k in range(8)] + fence(-1.5, 12.5, -4.8, "mesh", "#7a7a70", None, ("#8f8b80", .45), 1.35)
    kl, kr = (10.95 - 7.0) / 4.9, (10.95 - 7.2) / 4.2                         # rusty sheets between pale ones on both slopes
    b += [p for k in range(6) for p in (pitch(-.78, 7.0 - .78 * kl + .02, 4.85, 10.93, .3 + 2.0 * k, 1.25 + 2.0 * k, "#a0674f"), pitch(4.95, 10.93, 9.88, 7.2 - .78 * kr + .02, .3 + 2.0 * k, 1.25 + 2.0 * k, "#a0674f"))]
    front_gable(ka, "439564940", "Dom w połowie jaskrawozielony, ul. Kalinowa 6",
                "a wide gable to the street painted in two halves, the left one forward and bright apple green, the right one old grey-green: white windows in grey surrounds, a "
                "canopied porch with a glazed screen up at the right corner, a small dark window in the peak, a roof of striped old sheet.", [22.9746045, 53.8353153], 9.1, 11.8, (4.4, "right"), .5, (4.9, 10.95), (7.0, 7.2), thyme, zinc6, b,
                cols=colors(thyme, zinc6, WHITE, "#a5a398", chimney="#b5b1a4"), ground=(2.3, "#a3a196"), chimneys=[(3.0, 5.6, 11.6)], outer=[(4.0, 1.2, 3.3, 1.3), (8.0, 1.2, 3.3, 1.3), (5.0, 1.2, 5.6, 1.1)], rear=[(2.4, 1.4, 3.3, 1.3), (6.4, 1.4, 3.3, 1.3), (4.6, 1.4, 6.4, 1.3)],
                facades=dict(left=holes((8.6, 1.2, 3.3, 1.3), (4.0, 1.2, 3.3, 1.3), (6.0, 1.2, 5.6, 1.1))), seen="the front and, from the bend of the street, the left side", out_=.6)
    # 7
    siding, mar7, walnut7 = "#e9e6da", "#7a4038", "#5f4438"
    b = windows([(1.8, 2.0, 5.9, 7.3, 2), (1.9, 2.1, 3.4, 4.7, 2)], walnut7) + windows([(6.2, 2.1, 5.3, 7.3, 3), (6.2, 2.1, 2.9, 4.8, 3)], walnut7, 1.2) + windows([(3.6, 1.0, 8.3, 9.0, 1)], walnut7) + [p for t, w_, y0, y1 in ((1.8, 2.0, 5.9, 7.3), (1.9, 2.1, 3.4, 4.7)) for p in (slab(t - w_ / 2 - .28, t - w_ / 2 - .05, -.035, 0, y0 - .1, y1 + .2, "#7a5a48"), slab(t + w_ / 2 + .05, t + w_ / 2 + .28, -.035, 0, y0 - .1, y1 + .2, "#7a5a48"))]
    b += [slab(4.55, 4.65, -.06, 0, .3, 8.4, "#6d4a3e"), arch(3.25, 3.75, 6.2, 7.1, "#c9d6de", out=.04)] + deck(3.6, 9.4, 5.2, -.8, 1.2, "iron", "#4a3a36", "#6d463c", .95) + deck(3.6, 9.4, 2.75, -.8, 1.2, "iron", "#4a3a36", "#6d463c", .95)
    b += [slab(9.3, 10.4, 1.2, 8.2, 5.03, 5.2, "#6d463c"), slab(10.32, 10.36, 1.2, 8.2, 5.35, 5.4, "#4a3a36"), slab(10.32, 10.36, 1.2, 8.2, 6.05, 6.1, "#4a3a36")] + [slab(10.33, 10.35, 1.3 + .3 * k, 1.33 + .3 * k, 5.2, 6.1, "#4a3a36") for k in range(23)]
    b += foliage([[-1.5, 11.5, .3, 2.0]], d=-3.6, size=.75, colors=("#6f8a3c", "#7c9648", "#62803a")) + [slab(-1.5, 12, -4.85, -4.6, -.1, .8, REDB, pattern="brick")] + [slab(t - .24, t + .24, -4.97, -4.48, 0, 1.75, REDB, pattern="brick") for t in (-1.5, 3.0, 7.5, 12)]
    b += [slab(t0 + 4.5 * k / 12, t0 + 4.5 * (k + 1) / 12, -4.84, -4.61, .8, .8 + .7 * abs(k - 5.5) / 5.5 * abs(k - 5.5) / 5.5, REDB, pattern="brick") for t0 in (-1.5, 3.0, 7.5) for k in range(12)] + rail(-1.5, 12, -4.4, .8, .8, "#2f2d2e", .2)
    front_gable(ka, "439564910", "Dom w białym sidingu za falującym ceglanym murkiem, ul. Kalinowa 7",
                "a house under one wide gable clad in white level siding with brown boards round the windows: the right half set back behind two balconies of twisted iron that "
                "turn the corner, a tiny arched window by the join, red-brown sheet on the roof; along the street a wall of red brick that rises and falls in waves "
                "with black bars above it.", [22.9749588, 53.8353211], 9.3, 9.4, (4.6, "right"), 1.2, (4.1, 10.65), (8.3, 7.8), siding, mar7, b, walls="timber", cols=colors(siding, mar7, walnut7, "#b06a54", chimney="#8a5a4a"), low=[(-.6, 10.2, 9.42, 14.4, 5.2)],
                chimneys=[(5.0, 5.0, 11.5)], outer=[(3.5, 1.0, 5.3, 2.0, walnut7), (3.5, 1.2, 3.3, 1.3, walnut7), (7.5, 1.2, 3.3, 1.3, walnut7)], rear=[(2.4, 1.4, .9, 1.4), (6.4, 1.4, .9, 1.4), (4.6, 1.6, 6.4, 1.4)], facades=dict(left=holes((3.0, 1.2, 3.4, 1.3, walnut7), (6.6, 1.2, 3.4, 1.3, walnut7))), seen="the front and the right side")
    # 9
    grit, sepia, tinred, mustard = "#d5cdb5", "#8d786c", "#a8493e", "#dcc88f"
    b = windows([(2.6, 1.6, 5.9, 7.2, 2), (2.6, 1.6, 3.3, 4.6, 2), (2.6, 1.4, .9, 1.9, 2), (3.8, .9, 8.4, 9.0, 1)], WHITE) + windows([(6.9, 1.6, 5.3, 7.3, 2), (6.8, 1.9, 2.8, 4.7, 2), (7.0, 1.9, .9, 1.8, 3)], WHITE, .8) + [slab(5.3, 9.1, .77, .8, 2.3, 7.8, mustard)]
    b += [slab(5.3, 9.9, -.9, .8, 5.0, 5.2, "#c5c2b6"), slab(5.0, 9.6, -.9, .8, 2.35, 2.52, "#77736c")] + [slab(1.7, 3.4, -.04, 0, .55, .75, "#8a4438"), slab(5.7, 8.2, .74, .78, .55, .75, "#8a4438")]
    b += [slab(-1.7, 0, 2.6, 5.0, 2.1, 2.35, "#9a9088")] + [slab(-1.6, -.1, 2.6 - .29 * (k + 1), 2.6 - .29 * k, -.2, 2.25 * (9 - k) / 10, "#a89c92") for k in range(9)] + [slab(-.06, 0, 3.4, 4.4, 2.4, 4.4, "#5a4a42"), slab(-1.5, 0, 2.9, 4.9, 4.6, 4.75, "#8a5a4a")] + fence(-2.5, 12, -4.7, "iron", "#2f2d2e", "#7d4a42", ("#8a564c", .25), 1.55, 3.6)
    front_gable(ka, "440050144", "Dom w szorstkim tynku z betonowymi daszkami, ul. Kalinowa 9",
                "a house under one wide gable in the rough yellow-grey render of its time over a brown-grey foot: white windows in smooth reveals, the right half set back under two "
                "bare concrete canopies, side stairs up to a covered door at the left, wine-red sheet on the roof and brown brick piers.", [22.9747869, 53.8351668], 9.1, 9.8, (5.3, "right"), .8, (4.35, 10.75), (7.9, 7.7), grit, tinred, b,
                cols=colors(grit, tinred, WHITE, sepia, chimney="#a89c92"), ground=(2.3, sepia), chimneys=[(5.4, 4.2, 11.6), (5.2, 7.4, 11.4)], outer=[(4.0, 1.2, 3.3, 1.3), (7.5, 1.0, 3.3, 1.2)], rear=[(2.6, 1.4, 3.3, 1.3), (6.4, 1.4, 3.3, 1.3), (4.4, 1.4, 6.4, 1.3)],
                facades=dict(left=holes((6.8, .8, 3.4, 1.1), (4.0, .8, 5.6, 1.0), (7.6, .8, 5.8, 1.0))), seen="the front and the left side", soffit="#8a4a3c")
    # 11
    beet, beetd, tarred = "#6a2f2c", "#54241f", "#4d3f3a"
    b = [body([(0, 2.6), (4.3, 2.6), (4.3, 6.75), (4.2, 6.8), (0, 3.95)], 1.5, 12.6, beet, pattern="timber"), body([(4.3, 2.6), (11.3, 2.6), (11.3, 4.15), (4.3, 6.75)], 0, 10.0, beet, pattern="timber")]
    b += [pitch(-1.1, 3.2, 4.25, 6.85, -.7, 12.9, tarred), pitch(4.25, 6.85, 12.0, 3.95, -.7, 10.4, tarred), pitch(-1.05, 3.14, 4.25, 6.79, -.66, 1.5, beetd, .045), pitch(4.25, 6.79, 11.95, 3.93, -.66, .0, beetd, .045), pitch(-1.1, 3.05, 4.25, 6.7, -.75, -.7, beetd, .28), pitch(4.25, 6.7, 12.0, 3.8, -.75, -.7, beetd, .28)]
    b += [slab(-.9, 4.3, -.2, 1.5, 3.35, 3.52, beetd)] + [slab(-.9 + .25 * k, 4.3, -.24, -.18, 3.62 + .28 * k, 3.8 + .28 * k, "#8a4438") for k in range(3)] + windows([(2.6, 1.4, 4.2, 5.2, 2), (2.0, 1.4, 1.5, 2.8, 2, WHITE)], "#d9d4cc", 1.5) + [slab(3.2, 4.0, 1.42, 1.5, .9, 2.9, "#4a1f1c")]
    b += windows([(6.4, .8, 2.2, 3.9, 1), (8.4, 1.2, 2.3, 3.9, 1), (10.0, 1.6, 2.1, 3.9, 3)], WHITE) + deck(7.4, 11.3, 1.95, -1.2, 0, "boards", "#7a3a30", beetd, .75) + [slab(7.8, 11.0, -.06, 0, .1, 1.7, "#7a2f2c", pattern="timber_upright")] + posts((7.5, 11.0), -1.15, 1.8, "#c0a48c", .2)
    b += foliage([[7.5, 11.2, 2.2, 2.9]], d=-1.3, size=.45, colors=("#c8302c", "#d84038", "#6f8a3c", "#b82a2c")) + foliage([[.4, 3.2, .8, 1.3]], d=.7, size=.4, colors=("#c8302c", "#d84038", "#6f8a3c")) + [slab(.2, 3.4, .75, 1.45, 0, .8, "#8a8276"), slab(3.2, 5.0, -.3, 1.45, 0, .85, "#8a8276")]
    b += [slab(3.3, 4.8, -.3 - .3 * (k + 1), -.3 - .3 * k, -.2, .8 * (3 - k) / 4, "#8a8276") for k in range(3)] + [dict(rect_m=[4.8, 6.4, -2.6, -1.0], from_m=0, to_m=6.2, shape="cone", color="#5a7f34"), dict(rect_m=[12.0, 13.6, -2.6, -1.0], from_m=0, to_m=5.0, shape="cone", color="#4f7030"), dict(rect_m=[-2.4, .4, -4.0, -1.4], from_m=.6, to_m=5.4, shape="bush", color="#6d8f3c", top="#7f9f48")]
    b += fence(-2.5, 6.8, -4.8, "mesh", "#6d4a3a", None, ("#9a948a", .4), 1.5) + [slab(7.0, 12.4, -4.84, -4.78, .15 + .24 * k, .31 + .24 * k, "#8a5444") for k in range(6)] + [slab(t - .05, t + .05, -4.86, -4.74, 0, 1.6, "#6d4034") for t in (7.0, 9.7, 12.4)]
    ka("440050178", "Drewniany dom w kolorze buraka z czerwonymi pelargoniami, ul. Kalinowa 11",
       "a timber house at the bend of the street, level boards stained beetroot red under a wide lopsided gable: at the left a loggia in the peak behind sloping boards, at "
       "the right white windows over a terrace with a long box of red geraniums and a cellar garage of upright boards beneath; thujas, a mesh fence and a gate of brown planks.",
       [22.9746591, 53.8350513], 11.3, 12.6, colors(beet, tarred, WHITE, "#8a8276", chimney="#c9c2b4"), 2.6, [flat([.3, 11.0, 1.8, 9.2], tarred, 2.7)], b, party=False, walls="timber", plinth=.9, low=[(-.6, 4.3, -.6, 1.5, .05)], chimneys=[(5.6, 4.6, 7.6)],
       outer=[(3.0, 1.2, 1.4, 1.1), (6.5, 1.2, 1.4, 1.1)], rear=[(2.4, 1.3, 1.3, 1.2)], facades=dict(left=holes((4.0, 1.2, 1.3, 1.1), (8.0, 1.2, 1.3, 1.1))), seen="the front and a slant of the left end")
    # 13 and 15
    lead, foot13, tin13 = "#b3b2ab", "#77787c", "#9d9894"
    b = windows([(1.0, .9, 6.5, 7.8, 1), (2.9, .9, 6.5, 7.8, 1), (1.0, .9, 3.6, 5.0, 1), (2.9, .9, 3.6, 5.0, 1), (2.1, 1.3, 1.1, 2.2, 2)], WHITE) + windows([(5.8, 1.6, 6.0, 7.8, 2), (5.8, 1.6, 3.1, 5.0, 2), (6.0, .9, 1.3, 2.0, 1), (4.9, 1.5, 9.2, 10.2, 2)], WHITE, 2.0)
    b += deck(4.0, 8.0, 5.7, .3, 2.0, "pales", "#e6e4dc", "#6d4a44", 1.0) + deck(4.0, 8.0, 2.85, .3, 2.0, "pales", "#e6e4dc", "#6d4a44", 1.0) + posts((7.8,), .35, 5.6, "#6d4a44", .14)
    b += [body([(8.05, 0), (12.4, 0), (12.4, 3.6), (8.05, 6.6)], 2.2, 7.6, "#8d7358", pattern="timber"), pitch(7.9, 6.75, 13.0, 3.3, 1.7, 8.0, "#5a4038")] + fence(0, 9.5, -6.6, "pales", "#e4e2da", None, None, 1.1)
    pair_house(ka, "439564948", "Szary dom z białymi sztachetami i drewnianą przybudówką, ul. Kalinowa 13",
               "the left half of a pair with tall pointed gables turned to the end of the street: old grey render on a darker foot, pairs of narrow white windows, loggias behind "
               "upright white pales, an annex of brown boards under a long lean-to at the side, white pales along the pavement; the signboard on the balcony is left out.",
               [22.9744151, 53.8349120], 8.0, 11.9, 3.95, (4.85, 12.5), 1.9, (3.0, 8.6), 2.0, .4, lead, tin13, "#8d7a68", 8.2, 11.3, b, mirror=True, out=-.1, ground=(2.5, foot13), cols=colors(lead, tin13, WHITE, foot13, chimney="#8a7468"),
               chimneys=[(.5, 5.6, 12.2)], rear=[(2.0, 1.4, 3.6, 1.4), (6.0, 1.2, 3.6, 1.4)])
    b = windows([(1.0, .9, 6.5, 7.8, 1), (2.9, .9, 6.5, 7.8, 1), (1.0, .9, 3.6, 5.0, 1), (2.9, .9, 3.6, 5.0, 1), (1.9, 1.3, 1.1, 2.2, 2)], WHITE) + windows([(5.8, 1.6, 6.0, 7.8, 2), (5.8, 1.6, 3.1, 5.0, 2), (4.9, 1.5, 9.2, 10.2, 2)], WHITE, 1.9)
    b += deck(3.95, 8.0, 5.7, .2, 1.9, "pales", "#e6e4dc", "#6d4a44", 1.0) + deck(3.95, 8.0, 2.85, .2, 1.9, "pales", "#e6e4dc", "#6d4a44", 1.0) + fence(0, 13.5, -6.6, "pales", "#e4e2da", None, None, 1.1)
    pair_house(ka, "439564916", "Szary dom za wysokim świerkiem, ul. Kalinowa 15",
               "the right half of the pair with no. 13: the same grey render, narrow white windows and white pales on the loggias under a pointed gable, most of the wing hidden behind a "
               "tall spruce.", [22.9743139, 53.8349520], 8.0, 11.9, 3.9, (4.85, 12.7), 2.0, (3.0, 8.8), 1.9, .4, lead, tin13, "#8d7a68", 8.3, 11.4, b, out=-.1, ground=(2.5, foot13), cols=colors(lead, tin13, WHITE, foot13, chimney="#8a7468"),
               chimneys=[(.5, 5.6, 12.4)], outer=side_holes(), rear=[(2.0, 1.4, 3.6, 1.4), (6.0, 1.2, 3.6, 1.4)])
