"""Outbuildings that took their look from the generic recipe, read off Street View (round thirty-three): sheds, garages, barns, workshops and
stores in the yards, as far as a street shows them. The plans from the map, the eaves, ridges and slopes from the GUGiK surface model; places
along the walls were read off the panoramas, with the camera fitted to the mapped corners. What no picture shows is guessed and says so."""
from market import dates as _dates
from schematy8 import slab
from schematy11 import on
from schematy12 import colors, sheet, unlined
from schematy13 import face
from schematy15 import MONTHS, body, pitch, streets
from schematy16 import lane, side, spruce
from schematy17 import clump, tree
from schematy18 import grid, left
from schematy19 import steps
from schematy20 import cypress, seams, settle
from schematy21 import net
from schematy23 import clear, joints
from schematy24 import blockwork, leaf, lit, wall
from schematy25 import foot, houses
from schematy26 import gate_panel, stack, tent
from schematy27 import finish, gate, logs
from schematy29 import across, pipes, thujas

for _k, _v in (("2012-07", "July 2012"), ("2013-05", "May 2013"), ("2017-09", "September 2017"), ("2019-06", "June 2019"), ("2023-10", "October 2023"), ("2026-05", "May 2026")):
    MONTHS.setdefault(_k, _v)
LOW = -.5                                                                 # the walls go on below the ground, which may fall away
DATES = {
    "991561475": (1955, 1980, "small service building under a hipped roof, reroofed later"),
    "1107489455": (1965, 1985, "whitewashed store in an overgrown yard"),
    "1126997509": (1995, 2010, "pair of garages under a tiled lip"),
    "1126997516": (1965, 1985, "long farm store of two low storeys under one slope"),
    "1223695516": (1975, 1995, "garden store of white silicate blocks"),
    "1106005645": (1960, 1990, "outbuilding made into a wooden house, with a long lean-to"),
    "1106006235": (1930, 1960, "timber shed with a boarded loft over a narrower ground floor"),
    "1106005712": (1970, 1990, "row of low stores with a blank wall to the street"),
    "1594085504": (2015, 2023, "changing rooms of the playing field, put together of cabins"),
    "1106005703": (1985, 2005, "open shelter for cars under one slope"),
    "1106005716": (1995, 2015, "long garden shed clad in red-brown boards"),
    "1106005747": (1960, 1980, "farm building of white silicate brick with a loft"),
    "1107489309": (1998, 2010, "pair of garages under a steep roof with two ornamental gablets"),
    "1135268063": (1975, 1995, "store behind the houses, built on to over the years"),
    "1216592987": (1920, 1950, "log shed under a hipped roof of tar paper"),
    "1216592990": (2012, 2022, "plain service building under one slope"),
    "1106006222": (1970, 1990, "outbuilding under one steep slope, plastered later"),
    "1106006255": (1970, 1990, "workshop and garage of white blocks"),
    "1107489499": (1985, 2005, "car repair shop with an open porch"),
    "1126997532": (1990, 2010, "garden house of dark red boards with a lean-to in front"),
    "1106005731": (1975, 1995, "garage with a store above it"),
    "439564801": (1975, 1990, "double row of garages, back to back"),
    "1106006096": (1990, 2005, "kiosk clad in ribbed sheet"),
    "1106006265": (1965, 1990, "small house, insulated later, with a taller store of silicate blocks beside it"),
    "1106006227": (1975, 1995, "garage of white blocks under one slope"),
    "1106006262": (1970, 1990, "low pavilion under a nearly flat roof"),
    "1135268036": (1980, 2000, "long workshop under one slope"),
    "1298644415": (1960, 1985, "store under one long slope, built against its neighbour"),
    "440237678": (1960, 1985, "garages under one slope, built against their neighbour"),
    "978800625": (2010, 2020, "storage tent of ribbed sheet on a steel frame"),
    "1216592998": (1930, 1970, "timber sheds grown together in an old yard"),
    "1216593012": (1965, 1990, "whitewashed shed with an open lean-to"),
    "783033359": (1960, 1990, "garden shed of rough boards"),
    "1107489531": (1970, 1990, "low service building of rendered blocks, later insulated"),
    "1107489525": (1960, 1985, "garden store with a workshop under one slope"),
    "1106005678": (2010, 2022, "back wing of a new house, built along the plot line"),
    "1106005697": (1970, 1990, "store of odd blocks on a bank above the street"),
    "1107489490": (1968, 1985, "two-storey house of white silicate brick behind the houses"),
    "482064585": (1965, 1985, "porter's lodge of a former works yard"),
    "247159927": (1930, 1960, "small timber house under a steep roof, clad in siding later"),
    "377721019": (2000, 2020, "open shed for timber, built of rough boards"),
    "1106005661": (1950, 1980, "timber shed along the pavement"),
    "1104997333": (1960, 1980, "small farm building of white silicate brick"),
    "1107489855": (1970, 1990, "row of a brick store and one of ornamental concrete blocks"),
    "1085122146": (1975, 1995, "pump house or kiosk under a pyramid of tiles"),
    "405416266": (1945, 1970, "shed of upright boards under tar paper"),
    "1126997520": (1970, 1990, "farm building with a loft, of two kinds of blocks"),
    "439594769": (1965, 1985, "transformer station by the cemetery"),
    "439610010": (1995, 2010, "log cabin under a pyramid of tiles"),
    "1106005732": (1960, 1990, "row of small sheds, each from another hand"),
    "1106006214": (1990, 2010, "garage with a loft, of white blocks"),
    "1106006094": (1970, 1990, "tall store built along the plot line"),
    "1106006126": (1970, 1990, "long workshop built along the plot line"),
    "908041903": (1960, 1990, "garden shed under a low roof of sheet"),
    "1106006187": (1985, 2005, "shop in a low building between the houses"),
    "1106006149": (1995, 2008, "boathouse and lodgings of the inter-school sports centre"),
    "1015839581": (2015, 2021, "self-service car wash with six bays"),
    "268867046": (2005, 2015, "canopy of a petrol station"),
    "1135268044": (1965, 1985, "left half of a pair of two-storey houses, insulated and painted later"),
    "1135268105": (1965, 1985, "right half of a pair of two-storey houses, insulated and painted later"),
    "1126997501": (1970, 1990, "garage and dwelling in the yard, enlarged with dormers later"),
    "1126997534": (1970, 1990, "store built on to the side of a garage"),
}


def dates():
    built = {e["target"].rsplit("-", 1)[1] for e in entries({})}
    return _dates({k: v for k, v in DATES.items() if k in built})


# Parts that reach far out of the mapped outline and yet belong to the house (t0, t1, d0, d1): they keep to its floor instead of following
# the ground like a garden does.
ATTACHED = {
    "991561475": (-1, 7, -2, 7), "1106005645": (-1, 14, -4.4, .1), "1106006265": (7.6, 12.6, -.1, 8.4), "1107489499": (-1, 12, -3.9, .1), "482064585": (-2.8, 6.5, -1.7, 2.9),
    "1104997333": (-7, 16, -3.6, 3.8), "439610010": (4.3, 9.6, 3, 8), "1106006094": (6.4, 10, -3, .1), "1106006126": (-1, 2.4, -2, .1), "247159927": (5.3, 8.6, 3.6, 6.8),
    "1106005678": (-2.8, .1, .3, 8), "1216592990": (.2, 5.8, -3, .1), "1216592998": (-2.6, .1, 5.9, 9.4), "1216592987": (-2.9, .2, .2, 4), "439594769": (1.3, 5.2, -3.9, -1.3),
}


def entries(h):
    out = []
    street = streets(out, DATES)
    cicha(street)
    borki(street)
    ogrodowa(street)
    wojciech(street)
    zarzecze(street)
    zytnia(street)
    for e in unlined(out):
        finish(e, {}, {})
        e["params"]["blocks"] = settle(clear(e["params"]["blocks"], e["params"]["colors"]))
        if box := ATTACHED.get(e["target"].rsplit("-", 1)[1]):
            for b in e["params"]["blocks"]:
                t0, t1, d0, d1 = b["rect_m"]
                if b.get("shape") not in ("bush", "cone") and box[0] <= (t0 + t1) / 2 <= box[1] and box[2] <= (d0 + d1) / 2 <= box[3]:
                    b["level"] = True
    return out


def slope(t0, t1, d0, d1, y0, y1, color, rib=None, *, axis="d", over=(.2, .25), thick=.08, step=.35, high=.025):
    """A roof of sheet over walls that measure y0 at the near (or left) edge and y1 at the far one, run out by `over` = (beside the slope,
    along it), with raised ribs that follow the fall of the water."""
    a, z, p, q = (d0, d1, t0, t1) if axis == "d" else (t0, t1, d0, d1)
    k, a, z, ya, yz = (y1 - y0) / (z - a), a - over[1], z + over[1], y0 - (y1 - y0) / (z - a) * over[1], y1 + (y1 - y0) / (z - a) * over[1]
    p, q = p - over[0], q + over[0]

    def strip(u, v, lift, thick_, c):
        rect = [u, v, a, z] if axis == "d" else [a, z, u, v]
        return dict(shape="loft", axis=axis, rect_m=[round(x, 3) for x in rect], from_m=round(min(ya, yz) + lift, 3), to_m=round(max(ya, yz) + lift + thick_, 3),
                    ends_m=[[round(u, 3), round(v, 3), round(y + lift, 3), round(y + lift + thick_, 3)] for y in (ya, yz)], color=c, top=c)
    n = max(1, round((q - p) / step))
    return [strip(p, q, .01, thick, color)] + ([strip(p + (q - p) * i / n - .025, p + (q - p) * i / n + .025, .01 + thick, high, rib) for i in range(1, n)] if rib else [])


def pent(t0, t1, d0, d1, y0, y1, skin, roof, rib=None, *, axis="d", pattern=None, **more):
    """A shed under one slope: walls from the ground to y0 at the near (or left) edge and y1 at the far one, and its sheet."""
    kw = dict(pattern=pattern) if pattern else {}
    walls = across(t0, t1, [(d0, LOW), (d1, LOW), (d1, y1), (d0, y0)], skin, **kw) if axis == "d" else body([(t0, LOW), (t1, LOW), (t1, y1), (t0, y0)], d0, d1, skin, **kw)
    return [walls] + slope(t0, t1, d0, d1, y0, y1, roof, rib, axis=axis, **more)


def gabled(t0, t1, d0, d1, eave, ridge, skin, roof, rib=None, *, axis="d", at=None, eave2=None, pattern=None, over=(.25, .3), **more):
    """A shed under two slopes; axis "d" has its ridge along the street, "t" turns the gable to it. `at` moves the ridge off the middle."""
    kw, e2 = dict(pattern=pattern) if pattern else {}, eave if eave2 is None else eave2
    if axis == "d":
        m = (d0 + d1) / 2 if at is None else at
        walls = across(t0, t1, [(d0, LOW), (d1, LOW), (d1, e2), (m, ridge), (d0, eave)], skin, **kw)
        lo, hi = (t0, t1, d0, m, eave, ridge), (t0, t1, m, d1, ridge, e2)
    else:
        m = (t0 + t1) / 2 if at is None else at
        walls = body([(t0, LOW), (t1, LOW), (t1, e2), (m, ridge), (t0, eave)], d0, d1, skin, **kw)
        lo, hi = (t0, m, d0, d1, eave, ridge), (m, t1, d0, d1, ridge, e2)
    parts = [walls]
    for near, s in ((True, lo), (False, hi)):                                          # each slope runs out at its eave only, the two meet at the ridge
        b = slope(*s, roof, rib, axis=axis, over=(over[0], 0), **more)
        u, v = (2, 3) if axis == "d" else (0, 1)
        for q in b:
            r, (ea, ez) = q["rect_m"], q["ends_m"]
            k = (ez[2] - ea[2]) / (r[v] - r[u])
            if near:
                r[u] = round(r[u] - over[1], 3)
                ea[2], ea[3] = round(ea[2] - k * over[1], 3), round(ea[3] - k * over[1], 3)
            else:
                r[v] = round(r[v] + over[1], 3)
                ez[2], ez[3] = round(ez[2] + k * over[1], 3), round(ez[3] + k * over[1], 3)
            q["from_m"], q["to_m"] = min(ea[2], ez[2]), max(ea[3], ez[3])
        parts += b
    return parts


def planks(line, s0, s1, y0, y1, tones, wide=.17, gap=.018, out=.03, ragged=0.0):
    """Upright boards nailed on one by one, each of its own tone, from y0 up to y1: a height, or the pair of heights at the two ends."""
    n = max(1, round((s1 - s0) / wide))
    w, (ya, yz) = (s1 - s0) / n, y1 if isinstance(y1, tuple) else (y1, y1)
    top = lambda s: ya + (yz - ya) * (s - s0) / (s1 - s0)  # noqa: E731
    return [face(line, [(a, y0 + low), (a + w - gap, y0 + low), (a + w - gap, top(a + w - gap)), (a, top(a))], tones[(k * 5 + k // 3) % len(tones)], out=out + .006 * (k * 7 % 3))
            for k in range(n) for a in [s0 + w * k] for low in [ragged * (k * 5 % 4) / 3]]


def levels(line, s0, s1, y0, y1, tones, wide=.17, out=.03, gap=.015):
    """Level boards one above another, each a plate of its own; for walls clad in half logs or shiplap."""
    n = max(1, round((y1 - y0) / wide))
    h = (y1 - y0) / n
    return [on(line, s0, s1, y0 + h * k, y0 + h * (k + 1) - gap, tones[(k * 5 + k // 3) % len(tones)], out=out + .006 * (k * 7 % 3)) for k in range(n)]


def plankdoor(line, s, w, y0, y1, tones, *, frame=None, leaves=1, braces=None, out=.05, n=None):
    """A door or a pair of gates nailed together of upright boards, with its ledges and one brace when they show."""
    b = [on(line, s - w / 2 - .07, s + w / 2 + .07, y0, y1 + .07, frame, out=out - .015)] if frame else []
    for k in range(leaves):
        a, z = s - w / 2 + w * k / leaves, s - w / 2 + w * (k + 1) / leaves
        b += planks(line, a + .015, z - .015, y0, y1, tones, wide=(z - a) / n if n else .15, out=out)
        if braces:
            b += [on(line, a + .05, z - .05, y0 + (y1 - y0) * f - .05, y0 + (y1 - y0) * f + .05, braces, out=out + .04) for f in (.16, .8)]
    return b


def roller(line, s, w, y0, y1, color, groove, *, case=None, step=.42, upright=False):
    """A garage door of sections (level grooves) or an up-and-over leaf of ribbed sheet (upright ones), sunk in its opening."""
    b = [on(line, s - w / 2 - .1, s + w / 2 + .1, y0, y1 + .1, case, out=.03)] if case else []
    b.append(on(line, s - w / 2, s + w / 2, y0, y1, color, out=.045))
    if upright:
        n = max(2, round(w / step))
        return b + [on(line, s - w / 2 + w * k / n - .012, s - w / 2 + w * k / n + .012, y0 + .04, y1 - .04, groove, out=.06) for k in range(1, n)]
    n = max(2, round((y1 - y0) / step))
    return b + [on(line, s - w / 2 + .03, s + w / 2 - .03, y0 + (y1 - y0) * k / n - .012, y0 + (y1 - y0) * k / n + .012, groove, out=.06) for k in range(1, n)]


def slits(line, places, w, h, dark="#3a3a38"):
    """Small bare openings left in a wall of blocks to let the air in, given as (along the wall, height)."""
    return [on(line, s - w / 2, s + w / 2, y, y + h, dark, out=.02) for s, y in places]


def raised(blocks, y):
    """The same blocks lifted by y metres, for a building that stands at the level of a street above the ground measured under it."""
    out = []
    for b in blocks:
        c = dict(b, from_m=round(b["from_m"] + y, 3), to_m=round(b["to_m"] + y, 3))
        if "outline_m" in b:
            c["outline_m"] = [[s, round(v + y, 3)] for s, v in b["outline_m"]]
        if "ends_m" in b:
            c["ends_m"] = [[*e[:2], *(round(v + y, 3) for v in e[2:])] for e in b["ends_m"]]
        out.append(c)
    return out


def cast_fence(p0, p1, color="#8f8a84", shade="#777169", *, high=1.95, gap=2.05):
    """A garden wall of cast concrete: grooved posts, two panels that imitate broken stone and a row of small balusters under an arched rail."""
    line, long = (p0, p1), ((p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2) ** .5
    n = max(1, round(long / gap))
    g, top, b = long / n, high - .5, [on(line, 0, long, -.3, high - .5, color, out=.025, near=-.025)]
    b += [on(line, g * k - .07, g * k + .07, -.3, high - .08, color, out=.07, near=-.07) for k in range(n + 1)]
    for k in range(n):
        a, z = g * k + .07, g * (k + 1) - .07
        rise = lambda s: top + .3 + .2 * (1 - (2 * (s - a) / (z - a) - 1) ** 2)  # noqa: E731,B023
        b += [face(line, [(p, rise(p) - .07), (q, rise(q) - .07), (q, rise(q)), (p, rise(p))], color, out=.04, near=-.04) for i in range(6) for p, q in [(a + (z - a) * i / 6, a + (z - a) * (i + 1) / 6)]]
        b += [on(line, s - .03, s + .03, top, rise(s) - .05, color, out=.03, near=-.03) for i in range(8) for s in [a + (z - a) * (i + .5) / 8]]
        for j in range(4):                                                             # the joints of the imitated stones
            y, o = (top - .05) * j / 4 + .02, (j * 3 % 4) / 9
            b += [on(line, a, z, y, y + .025, shade, out=.032)] + [on(line, s, s + .025, y, y + (top - .05) / 4, shade, out=.032) for i in range(4) for s in [a + (z - a) * ((i + .3 + o) / 4)] if s < z - .05]
    return b + [on(line, 0, long, top - .02, top + .05, color, out=.045, near=-.045)]


def writer(street, where, date):
    """The writer for a building drawn as blocks from the ground up."""
    sep = houses(street(where, date))

    def put(way, name, what, anchor, w, d, cols, b, *, cap=None, seen="the front"):
        sep(way, name, what, anchor, w, d, cols, .05, b, cap=cap or [round(w * .35, 1), round(w * .65, 1), round(d * .35, 1), round(d * .65, 1)], low=[(-1, w + 1, -1, d + 1, 0)], seen=seen)
    return put


def cicha(street):
    """29 Listopada, Bagienna, Cicha, Goryczkowa and Jabłoniowa."""
    put = writer(street, "ulica 29 Listopada", "2026-05")
    white, navy, rib, dark, brick, blue = "#ccd0d6", "#3c4756", "#323c49", "#33302f", "#9a5f4c", "#2f55a0"
    F, L = wall(5.15), left(5.0)
    b = [slab(0, 5.15, 0, 5.0, -.5, 2.3, white), tent([(-.5, -.45), (5.2, -.45), (5.2, 5.4), (-.5, 5.4)], [(2.1, 2.5), (5.2, 2.5)], 2.28, 3.75, navy, under=rib), on(((-.5, -.46), (5.2, -.46)), 0, 5.7, 2.18, 2.34, rib, out=.05), on(((-.5, 5.4), (-.5, -.45)), 0, 5.85, 2.18, 2.34, rib, out=.05)]
    b += lit(F, [(2.3, .93, 1.45, 2.12, 2)], dark, glass="#2f3334") + [on(F, 1.95, 2.2, 1.72, 1.8, "#c9b84a", out=.09), on(F, 2.45, 2.65, 1.72, 1.8, "#c9b84a", out=.09), on(F, 4.3, 5.08, 0, 2.15, "#4a2c2c", out=.05)] + lit(L, [(3.7, .8, 1.35, 2.1, 1)], dark, glass="#2f3334")
    b += [slab(5.2, 6.35, -.35, .85, -.5, 3.15, white), slab(5.17, 6.38, -.38, .88, 3.15, 3.95, brick, pattern="brick"), slab(5.35, 6.25, .85, 6.6, -.5, 3.75, brick, pattern="brick"), slab(5.6, 5.75, .2, .35, 3.95, 5.0, "#5a3a34"), slab(2.2, 2.5, 2.35, 2.65, 3.7, 3.88, "#b9c0c4"), slab(2.12, 2.58, 2.27, 2.73, 3.88, 3.95, "#b9c0c4")]
    b += grid(((-.25, -1.35), (4.25, -1.35)), 0, 4.5, 0, 1.1, "iron", blue) + grid(((-.25, .9), (-.25, -1.35)), 0, 2.25, 0, 1.1, "iron", blue) + [on(((-.25, -1.3), (4.2, -1.3)), 0, 4.4, .82, .92, blue, out=.0, near=-.08)]
    b = raised(b, 1.35) + [slab(.02, 5.13, .02, 4.98, -2.4, 1.0, white), slab(5.22, 6.33, -.33, 6.6, -2.4, 1.0, "#a59a90")]     # it stands at the height of the embankment
    put("991561475", "Domek pod granatowym dachem przy ruinie, ul. 29 Listopada", "a small whitewashed service building behind blue railings, its navy ribbed roof hipped on the left and running at the right into a pillar of rendered brick, all that is left of an older wall of red brick going back from the street; a dark window in the middle and an iron door by the pillar. Its floor lies level with the street on the embankment, over a foundation that is guessed.",
        [22.9960848, 53.8442536], 6.4, 5.0, colors(white, navy, dark, "#9a9a98"), b, cap=[2, 4, 1.5, 3.5], seen="the front, the left side and the brick wall")
    put = writer(street, "ulica Bagienna", "2012-07")
    chalk, rust, dirt = "#dcdad4", "#8a5546", "#b9b4aa"
    b = pent(0, 11.0, 0, 6.4, 4.45, 4.1, chalk, "#7a6a62", over=(.15, .15), thick=.16) + [slab(-.16, 11.16, -.2, -.12, 4.36, 4.62, rust)] + stack(8.6, 2.2, 4.4, 5.35, dirt, .7, .5, cap="#6a5a52") + [on(wall(11.0), .3, 10.8, y, y + .04, dirt, out=.012) for y in (2.1, 3.0)]
    b += [q for t, d, w, h in ((.6, -1.6, 2.8, 3.6), (3.2, -1.3, 2.4, 2.6), (5.4, -1.5, 2.3, 2.3), (7.8, -1.4, 2.6, 2.5), (10.4, -1.2, 2.4, 3.2), (12.4, .8, 2.4, 3.4), (-1.4, 1.2, 2.6, 3.8)) for q in clump(t, d, w, h, "#7f9040", "#6b8038")] + cypress(8.4, -1.1, 1.4, 4.9, ("#5f7a3c", "#6b8644", "#557034"))
    put("1107489455", "Biały magazyn w zaroślach, ul. Bagienna", "a tall whitewashed store in a yard gone wild, blank towards the lane, with a rusty edge along its flat roof and one low chimney; shrubs and self-sown maples hide its lower half, which is guessed.",
        [22.9761250, 53.8357444], 11.0, 6.4, colors(chalk, "#7a6a62", "#6a5a50", dirt), b, seen="the upper half of the front")
    put = writer(street, "ulica Cicha", "2024-08")
    white, tile, wave, door, groove, ochre = "#e6e6e4", "#7a3d38", "#66302c", "#4f2624", "#3d1c1b", "#c9a55e"
    F, L = wall(8.9), left(6.0)
    b = [across(0, 8.9, [(0, LOW), (6.0, LOW), (6.0, 2.65), (.6, 3.35), (0, 3.05)], white)] + slope(0, 8.9, -.55, .6, 2.98, 3.5, tile, wave, over=(.45, 0), step=.24, thick=.1) + slope(0, 8.9, .6, 6.0, 3.5, 2.72, tile, wave, over=(.45, .3), step=.5, thick=.1) + [slab(-.45, 9.35, -.68, -.55, 2.9, 3.05, "#4a2c28"), slab(-.4, 9.3, -.55, 0, 2.86, 2.92, "#5a3a32")]
    b += [q for s in (2.5, 6.4) for q in (on(F, s - 1.62, s + 1.62, 0, 2.38, "#d5cfb8", out=.012), *roller(F, s, 3.0, .03, 2.26, door, groove, step=.12))] + foot((F, L), .22, "#6a625c") + pipes([(8.8, -.12)], 2.9, "#4a2c28")
    b += [slab(-2.3, -1.7, -1.9, -1.3, -.3, 1.25, ochre, pattern="brick"), slab(-2.38, -1.62, -1.98, -1.22, 1.25, 1.38, "#b8924c"), slab(-2.0, -.1, -1.55, -1.3, -.3, .35, ochre, pattern="brick")] + gate((-1.65, -1.45), (-.1, -.2), 1.4, "#2f2a28", low=.4)
    put("1126997509", "Podwójny garaż z dachówkowym okapem, ul. Cicha", "a white pair of garages with two dark red roller doors deep in the wall, under a short steep lip of red tile-pattern sheet behind which the roof falls away to the back; a yellow brick pier with an iron fence at its left, under an old spruce. The left side behind the spruce has no visible openings.",
        [22.9732526, 53.8506588], 8.9, 6.0, colors(white, tile, door, "#6a625c"), b, seen="the front and part of the left side")
    grey, white, cream, roof, rust, dark = "#b1b3b8", "#e9eaea", "#d9d2ae", "#5a4a44", "#8a4630", "#3f4346"
    F, R, L = wall(5.1), side(5.1, 12.4), left(15.0)
    b = pent(0, 5.1, 0, 12.4, 4.4, 3.65, white, roof, axis="t", over=(.12, .22), thick=.12) + pent(0, 5.1, 12.4, 15.0, 4.4, 3.65, white, roof, axis="t", over=(0, .22), thick=.12) + pent(5.1, 6.3, 12.4, 15.0, 2.85, 2.6, white, roof, axis="t", over=(.1, .1))
    b += [face(F, [(0, LOW), (5.1, LOW), (5.1, 3.65), (0, 4.4)], grey, out=.02), face(L, [(0, LOW), (15.0, LOW), (15.0, 4.38), (0, 4.38)], cream, out=.02)] + slits(F, [(1.55, 2.98)], .2, .27) + slits(L, [(7.2, 3.4), (12.5, 1.68), (9.6, 1.72)], .16, .28) + slits(L, [(1.9, 2.28), (1.9, 1.3)], .4, .3) + joints(L, .1, 14.9, [.6 + .38 * k for k in range(10)], "#c6be99", .03, .02)
    b += lit(R, [(.9, .5, 2.97, 3.32, 1), (.82, .52, 1.67, 2.09, 1), (9.4, .7, 1.34, 2.0, 1)], "#5a4a42", glass="#4a4f50") + plankdoor(R, 2.75, .78, 2.4, 3.42, ("#5a3a30", "#523429")) + plankdoor(R, 7.35, .9, 2.36, 3.37, ("#6a3f32", "#5f382c"), braces="#4a2c24") + [on(R, 1.77, 2.82, .1, 2.07, rust, out=.05), on(R, 2.05, 2.5, 1.5, 1.85, "#4a2a20", out=.06), on(R, 1.65, 2.95, 2.07, 2.13, "#6a4a3c", out=.25)]
    b += roller(R, 5.3, 2.1, .1, 2.05, rust, "#743824", step=.14, upright=True) + plankdoor(R, 7.5, .85, .1, 2.02, ("#7a3f2c", "#743a28")) + pipes([(5.35, .2)], 3.6, "#d5d5d2", .09) + [slab(5.25, 5.38, 0, 12.4, 3.52, 3.62, "#c9c9c6"), on(side(6.3, 2.6), 0, .02, 0, .02, grey, out=.01), on(((5.1, 12.4), (6.3, 12.4)), .15, 1.05, 0, 2.2, "#33302e", out=.02), on(((5.1, 12.38), (6.3, 12.38)), 0, 1.2, 0, .3, grey, out=.02)]
    b += clump(6.5, 11.4, 2.2, 3.4, "#7a9a38", "#8aa844") + [slab(5.18, 5.36, .55, 1.1, 1.42, 1.55, "#7a4a34")] + clump(5.45, .82, .7, .5, "#c23a4a", "#d04a58", 1.3) + [q for k in range(7) for q in clump(-.6 + 1.9 * k, -2.6 - .1 * (k % 2), 2.3, 1.35, "#4f6f34", "#5d7f3c")]
    put("1126997516", "Długi budynek gospodarczy, ul. Cicha", "a long farm building of two low storeys that turns its blank grey end to the street under one slope: along the yard a white wall with a row of rust-brown doors, a ribbed garage leaf and shutters of the loft, on the other side a cream wall with a few air slits. A vine covers the far corner.",
        [22.9729616, 53.8501774], 6.3, 15.0, colors(white, roof, "#5a4a42", grey), b, cap=[1, 4, 2, 11], seen="the end wall and both long sides")
    put = writer(street, "ulica Goryczkowa", "2024-08")
    block, joint, plaster = "#c2c3c2", "#a3a4a4", "#b0aba6"
    F, R = wall(10.8), side(10.8, 6.0)
    b = pent(0, 10.8, 0, 6.0, 2.75, 3.55, block, "#77736f", axis="t", over=(.08, .08), thick=.1) + blockwork(F, .05, 8.7, .1, 2.75, joint, .25, .5) + [face(F, [(8.7, LOW), (10.8, LOW), (10.8, 3.54), (8.7, 3.38)], plaster, out=.022), face(F, [(0, 2.45), (8.7, 3.05), (8.7, 3.38), (0, 2.74)], plaster, out=.02), face(R, [(0, LOW), (6.0, LOW), (6.0, 3.5), (0, 3.5)], plaster, out=.02)]
    b += slits(F, [(4.05, 2.72), (7.45, 2.88)], .32, .3) + [q for d, w, h in ((.9, 1.9, 3.6), (2.5, 2.0, 3.4), (4.2, 2.0, 3.3), (5.7, 1.7, 3.0)) for q in clump(11.3, d, w, h, "#3f5f34", "#4b6d3c")] + gate((11.4, -.1), (12.9, -.1), 1.35, "#3a4a40", fill="panel") + gate((13.0, -.1), (16.2, -.1), 1.35, "#3a4a40", fill="panel")
    put("1223695516", "Szopa z białych pustaków, ul. Goryczkowa", "a garden store whose blank long wall lines a paved drive, laid in bare white blocks with a rendered strip at the corner and along the top, two small air openings high up; the side to the street is under ivy, next to a green sheet gate. The back is guessed.",
        [22.9710313, 53.8357048], 10.8, 6.0, colors(block, "#77736f", "#8a8a88", joint), b, seen="the front and the right side")
    put = writer(street, "ulica Jabłoniowa", "2024-08")
    wood, pale, roof, wave, tin, stripe, trim, brick = "#7d4a2e", ("#83502f", "#7a4729", "#885634", "#76452a"), "#43373a", "#372c2f", "#a08a80", "#8a746b", "#4f3428", "#9a5540"
    F, E, L = wall(12.9, -3.7, .3), ((.3, 0), (.3, -3.7)), left(5.2)
    b = pent(.3, 13.2, -3.7, 0, 2.72, 3.55, wood, tin, stripe, over=(.55, .4), step=.24) + levels(F, 0, 12.9, .3, 2.68, pale) + levels(E, 0, 3.7, .3, 2.7, pale) + [face(E, [(0, 2.7), (3.7, 2.7), (3.7, 2.72), (0, 3.52)], pale[0], out=.03), on(F, 0, 12.9, -.3, .3, "#9a948c", out=.03), slab(-.3, 13.8, -4.2, -4.1, 2.55, 2.68, trim)]
    b += lit(F, [(4.0, 1.02, 1.85, 2.45, 1), (7.35, 1.02, 1.85, 2.45, 1)], trim, case="#8a5636", wide=.07, glass="#a9b4bd") + [on(F, s - .46, s + .46, 1.95 + .14 * k, 1.99 + .14 * k, "#8f9aa4", out=.125) for s in (4.0, 7.35) for k in range(4)] + roller(E, 2.4, 2.1, .1, 2.25, "#5a3a34", "#4a2e29", step=.18, upright=True) + pipes([(.2, -3.85)], 2.6, trim)
    b += gabled(0, 8.6, 0, 5.2, 3.75, 7.2, wood, roof, wave, at=2.55, eave2=4.1, over=(.7, .35), step=.45, thick=.14) + levels(L, 0, 5.2, .3, 3.7, pale)
    b += [face(L, [(.95, 4.0), (4.1, 4.0), (4.1, 4.85), (3.1, 6.2), (2.2, 6.2), (.95, 4.9)], "#3a2620", out=.035), *grid(((-.35, 4.9), (-.35, .2)), 0, 4.7, 3.55, .95, "pales", "#9a6238"), slab(-.4, 0, .2, 4.9, 3.42, 3.56, trim)] + lit(L, [(2.6, 1.25, 1.0, 2.65, 2)], trim, case="#8a5636", wide=.08, out=.065)
    b += [body([(7.05, LOW), (13.2, LOW), (13.2, 4.25), (10.1, 7.1), (7.05, 4.1)], 2.5, 9.1, wood), body([(7.05, LOW), (13.2, LOW), (13.2, 3.7), (7.05, 3.7)], 0, 2.5, wood), tent([(6.6, -.35), (13.7, -.35), (13.7, 9.4), (6.6, 9.4)], [(10.1, 2.55), (10.1, 9.4)], 3.72, 7.32, roof, under=trim)] + levels(side(13.2, 9.1), 0, 9.1, .3, 3.7, pale)
    b += stack(9.6, 1.5, 5.0, 8.1, brick, .75, .55, pattern="brick") + [slab(9.45, 9.55, 1.45, 1.55, 8.2, 8.6, "#a9adb0")] + [dict(shape="loft", axis="d", rect_m=[7.7, 8.4, .95, 1.75], from_m=5.18, to_m=6.35, ends_m=[[7.7, 8.4, 5.1, 5.24], [7.7, 8.4, 6.2, 6.34]], color="#6a7680", top="#6a7680")]
    b += lit(side(13.2, 9.1), [(5.5, 1.1, 1.1, 2.4, 2)], trim, out=.08) + lit(((13.2, 9.1), (7.05, 9.1)), [(3.0, 1.3, 1.1, 2.4, 2), (3.0, 1.1, 4.2, 5.3, 2)], trim)
    b += lane((-6.5, -3.9), (-.2, -3.9), "pales", "#a8803c", None, None, 1.75, 2.1) + spruce(-3.4, 2.0, 3.8, 7.8, "#54707a")
    put("1106005645", "Drewniany dom z długą przybudówką, ul. Jabłoniowa", "an old outbuilding turned into a house clad in brown boards: a steep dark roof with a loggia and a railing of upright pales in the left gable, and along the whole front, right on the pavement, a long lean-to under ribbed sheet with two narrow windows and a garage leaf in its end. The wing at the back is known from the height survey; its windows are guessed.",
        [22.9627856, 53.8494609], 13.3, 9.1, colors(wood, roof, trim, "#9a948c", chimney=brick), b, cap=[8, 12, 2, 8], seen="the front, the left gable and the roof from the right")


def borki(street):
    """Lelewela, Jasna, Komunalna, Masztowa, Kręta, Kwaśna, Leśna, Lipowa and Konopnickiej."""
    put = writer(street, "ulica Jana Lelewela", "2024-09")
    wine, tones, dark, roof, grey = "#5a2630", ("#5c2831", "#51212a", "#652f36", "#572530"), "#3f1c22", "#5a5453", "#b5b2ae"
    F, R = wall(4.5), side(4.5, 9.8)
    b = gabled(0, 4.5, 0, 6.4, 3.95, 6.1, wine, roof, axis="d", at=3.2, eave2=3.95, over=(.55, .75), thick=.12) + pent(0, 4.5, 6.4, 9.8, 3.55, 2.9, wine, roof, over=(.2, .25))
    b += planks(F, 0, 4.5, 0, 2.3, tones, .16) + planks(R, 0, 6.4, 0, 2.3, tones, .16) + [slab(-.05, 4.98, -.45, 6.4, 2.42, 2.6, dark), slab(0, 4.95, -.42, .05, 2.6, 3.95, wine), body([(4.45, 2.6), (4.95, 2.6), (4.95, 3.95), (4.45, 3.95)], -.42, 6.4, wine)]
    G = ((4.95, -.42), (4.95, 6.4))
    b += planks(((0, -.42), (4.95, -.42)), 0, 4.95, 2.6, 3.93, tones, .15) + [across(4.45, 4.95, [(-.42, 3.95), (6.4, 3.95), (3.2, 6.1)], wine)] + planks(G, 0, 3.55, 2.6, (4.0, 6.05), tones, .15) + planks(G, 3.65, 6.8, 2.6, (6.05, 3.95), tones, .15)
    b += [face(q, [(a, y), (a + .075, y - .13), (a + .15, y)], dark, out=.05) for q, n, y in ((((0, -.46), (4.95, -.46)), 4.95, 2.44), (((4.98, -.46), (4.98, 6.4)), 6.8, 2.44), (((0, -.46), (4.95, -.46)), 4.95, 3.86)) for k in range(int(n / .16)) for a in [.02 + .16 * k]]
    b += lit(G, [(3.3, .75, 4.15, 4.6, 1), (4.35, .7, 4.15, 4.6, 1)], dark, glass="#b9bcb4", out=.06) + plankdoor(R, 2.5, 1.5, .05, 2.15, tones, frame=grey, out=.08) + [slab(-.1, .02, -.95, -.83, 3.86, 3.98, "#7a3a32")] + pipes([(4.6, -.72)], 3.9, "#7a3a32", .08) + [slab(-.7, 5.2, -.86, -.72, 3.6, 3.72, "#7a3a32")]
    b += [q for t, d, w, h in ((1.6, -1.7, 2.0, 3.5), (3.6, -2.0, 2.2, 3.9), (6.6, 3.4, 2.4, 4.2), (6.4, 5.6, 2.2, 4.0), (6.3, 7.8, 2.0, 3.4)) for q in cypress(t, d, w, h, ("#66803a", "#74904a", "#587035"))]
    put("1106006235", "Bordowa szopa z wystającym poddaszem, ul. Lelewela 11", "a timber shed of upright boards painted deep wine red, whose boarded loft juts out over the ground floor on two sides, edged above and below with a strip of little wooden teeth; two small panes high in the right gable, a pale door frame under it. Thujas hide the rest of both walls; the low part behind is known from the height survey.",
        [22.9969680, 53.8386359], 4.5, 9.8, colors(wine, roof, dark, "#8a847c"), b, seen="the front and the right gable")
    put = writer(street, "ulica Jasna", "2024-09")
    brown, joint, cream, stain, tile, dark = "#94877a", "#b5a696", "#d8cfbf", "#c9bfad", "#b5573c", "#3a3836"
    F, R = wall(11.5), side(11.5, 4.6)
    b = pent(0, 11.5, 0, 4.6, 3.5, 2.65, cream, "#7f7a75", "#6f6a66", over=(.05, .1), step=.3) + [on(F, 0, 3.95, LOW, 3.5, brown, out=.012)] + blockwork(F, .03, 3.93, .05, 3.45, joint, .22, .44, .024) + [on(F, 1.7, 3.95, 2.38, 2.42, "#c0673e", out=.03), on(F, .05, 1.2, 1.5, 1.53, "#c0673e", out=.03)]
    b += [on(F, 3.95, 8.6, LOW, .12, stain, out=.02), on(F, 8.62, 8.68, 0, 2.7, "#8f8a80", out=.05), on(F, 5.9, 6.05, .5, 3.1, stain, out=.012)] + [slab(3.95 + .33 * k, 4.24 + .33 * k, -.16, .2, 3.5, 3.66 + .03 * (k % 2), tile) for k in range(16)] + [slab(0, 3.95, -.08, .25, 3.5, 3.6, "#8a857f"), slab(1.55, 1.73, 1.6, 1.78, 3.1, 4.55, "#8f4a3c")]
    b += [on(R, 1.3, 4.1, 0, 2.15, dark, out=.02), on(R, 1.2, 4.2, 2.15, 2.3, "#8a7a68", out=.05), face(R, [(1.7, 0), (1.8, 0), (2.6, 2.1), (2.5, 2.1)], "#a59680", out=.06)] + [q for d, h in ((.9, 2.2), (2.1, 2.6), (3.5, 2.4)) for q in clump(-.6, d, 1.6, h, "#4f6f34", "#5d7f3c")]
    put("1106005712", "Ślepa ściana z dwóch połówek, ul. Jasna", "a row of low stores that lines the pavement with one blank wall: a third of it bare brown blocks with orange lines of mortar, the rest rendered in cream under a coping of red tile, a thin red flue behind it; the open end at the right shows a dark doorway. The yard side is guessed.",
        [22.9679064, 53.8511150], 11.5, 4.6, colors(cream, "#7f7a75", dark, brown), b, seen="the front and the right end")
    put = writer(street, "ulica Komunalna", "2024-08")
    sheet_, rib, white, dark, black = "#a6abb2", "#8f949c", "#e8eaea", "#3d4448", "#33363a"
    F, R, L = wall(11.5), side(11.5, 5.4), left(5.4)
    b = [slab(0, 11.5, 0, 5.4, .18, 3.0, sheet_), slab(.15, 11.35, .15, 5.25, -.4, .18, black), slab(-.12, 11.62, -.12, 5.52, 3.0, 3.09, black)] + [on(q, a, a + .035, .2, 2.98, rib, out=.02) for q, n in ((F, 11.5), (R, 5.4), (L, 5.4)) for k in range(1, int(n / .18)) for a in [.18 * k]]
    b += [on(((-.12, -.12), (11.62, -.12)), .12 + .3 * k, .27 + .3 * k, 3.0, 3.08, white, out=.02) for k in range(38)] + lit(F, [(t, .8, 1.35, 2.2, 1) for t in (1.65, 3.95, 6.0)], white, glass=dark, out=.05) + lit(F, [(10.4, .95, 1.4, 1.75, 1)], white, glass=dark, out=.05)
    b += [q for t, a, z in ((8.2, 1.3, 2.4), (10.4, 1.78, 2.38)) for q in (on(F, t - .55, t + .55, a, z, white, out=.07), *(on(F, t - .52, t + .52, a + .1 * j, a + .1 * j + .015, "#c5c9ca", out=.08) for j in range(1, int((z - a) / .1))))] + [on(F, a, a + .06, .2, 3.0, rib, out=.045) for a in (2.75, 5.0, 7.15, 9.35)]
    put("1594085504", "Szatnie z kontenerów przy boisku, ul. Komunalna", "a low flat pavilion of grey ribbed cabins joined in one row beside the playing field, with small white windows, one behind a closed white shutter and one half closed, under a corrugated edge with white tips. The right end is blank; the side to the field is guessed.",
        [23.0083332, 53.8571250], 11.5, 5.4, colors(sheet_, "#9aa0a4", white, black), b, seen="the front and the right end")
    put = writer(street, "ulica Masztowa", "2024-08")
    wine, tones, red, post, roof, ochre = "#4f322f", ("#523431", "#4a2e2b", "#5a3a35"), "#a5493a", "#6f4a35", "#b5705c", "#b09a84"
    R, L, B = side(7.7, 7.8), left(7.8), ((7.7, 7.8), (0, 7.8))
    b = slope(0, 7.7, -.2, 7.8, 3.15, 4.2, roof, "#a5614f", axis="t", over=(.35, .4), step=.5, thick=.1) + [pitch(-.45, 2.96, 8.1, 4.12, -.66, -.55, red, .3)]
    b += [slab(t, t + .16, .05, .21, -.5, h, post) for t, h in ((.05, 3.05), (3.7, 3.55), (7.5, 4.05))] + [face(((0, .1), (7.7, .1)), [(0, 2.9), (7.7, 3.95), (7.7, 4.15), (0, 3.1)], post, out=.06)] + [face(((0, .16), (7.7, .16)), z, post, out=.02, near=-.05) for z in ([(3.8, 3.1), (4.9, 3.62), (4.9, 3.72), (3.8, 3.2)],)]
    b += [slab(0, .1, 1.6, 7.8, LOW, 3.15, wine), slab(7.55, 7.7, 0, 7.8, LOW, 4.18, ochre), body([(0, LOW), (7.7, LOW), (7.7, 4.2), (0, 3.15)], 7.65, 7.8, wine)] + planks(((0, 7.65), (7.7, 7.65)), .1, 7.5, 0, (3.05, 4.0), tones, .3) + planks(L, 0, 6.2, 0, 3.0, tones, .22) + [slab(.1, 7.55, 0, 7.65, -.05, .03, "#8a857d")]
    b += [slab(.75, 1.4, -1.2, -.5, .05, 1.05, "#3f7a4a"), slab(.7, 1.45, -1.25, -.45, 1.05, 1.13, "#356a40"), slab(4.6, 6.4, 5.6, 7.2, .03, 1.0, "#7a6248"), slab(5.3, 7.2, 1.2, 1.9, 3.1, 3.4, "#d8d8d4")] + cypress(-.6, -.9, 1.3, 2.5) + cypress(7.9, -1.0, 1.5, 2.9) + [q for k in range(6) for q in cypress(8.6, 1.0 + 1.25 * k, 1.2, 3.0 + .3 * (k % 3), ("#4a6f38", "#7a9078" if k == 2 else "#557c40", "#406230"))]
    put("1106005703", "Wiata samochodowa pod czerwoną deską, ul. Masztowa", "an open shelter for cars and tools, its one slope rising to the right behind a broad red board, on posts of brown timber; the left and back walls are boarded, the right one is plastered and lined with thujas. A long white box hangs under the rafters. The car seen inside is left out.",
        [22.9688037, 53.8514697], 7.7, 7.8, colors(wine, roof, post, "#8a857d"), b, seen="the front and the top of the right side")
    put = writer(street, "ulica Masztowa", "2023-10")
    red, tones, tin, rib, trim = "#8f4630", ("#96492f", "#884029", "#9d5136", "#8b442e"), "#8a7a76", "#776865", "#3f302c"
    F, R, L = wall(11.7), side(11.7, 5.1), left(5.1)
    b = pent(0, 11.7, 0, 5.1, 3.0, 3.6, red, tin, rib, over=(.4, .4), step=.22) + levels(F, 0, 11.7, .1, 2.95, tones, .16) + levels(R, 0, 5.1, .1, 3.0, tones, .16) + levels(L, 0, 5.1, .1, 3.0, tones, .16) + [slab(-.42, 12.1, -.5, -.4, 2.85, 2.97, trim), slab(11.62, 11.76, -.05, .06, 0, 2.95, "#7a3a26"), slab(-.06, .06, -.05, .06, 0, 2.95, "#7a3a26")] + pipes([(-.1, -.3)], 2.85, "#7a4a38", .07)
    b += cast_fence((-3.4, -4.1), (17.2, -2.9), "#938a84", "#7a726c", high=1.95, gap=2.6) + clump(-1.6, 1.2, 2.4, 2.4, "#4f6a38", "#5d7a42")
    put("1106005716", "Długa szopa z czerwonych desek, ul. Masztowa", "a long low garden shed clad in level red-brown boards under one shallow slope of ribbed sheet, behind a wall of cast concrete with imitated stones and small balusters. The front and both ends seen from the street have no openings; the yard side is guessed.",
        [22.9698710, 53.8512152], 11.7, 5.1, colors(red, tin, trim, "#8a8078"), b, seen="the front and the right end")
    chalk, joint, wine, wines, tin, rib, plaster = "#d3cfc8", "#b8b2aa", "#56343a", ("#5a363b", "#4f2f35", "#613c40"), "#a5a099", "#8d8881", "#c2b9ac"
    F = wall(10.0)
    b = pent(0, 10.0, 0, 5.0, 3.68, 4.65, chalk, tin, rib, over=(.2, .25), step=.2, pattern="brick") + [on(F, 0, 10.0, 2.22, 2.5, plaster, out=.02), on(F, 7.0, 7.65, 0, 2.3, plaster, out=.02), on(F, 5.55, 5.9, .2, 3.6, plaster, out=.015)]
    b += plankdoor(F, 3.4, .9, .05, 2.05, ("#5f3034", "#582b30"), n=5) + [on(F, 4.88, 5.42, 1.25, 2.16, wine, out=.05), on(F, 4.98, 5.32, 1.35, 2.06, "#2f2c2b", out=.06)] + plankdoor(F, 6.4, 1.05, 2.5, 3.46, ("#76594f", "#6d5148", "#7f6258"), braces="#5a4038") + [face(F, [(5.95, 2.62), (6.08, 2.62), (6.85, 3.3), (6.72, 3.3)], "#5a4038", out=.09)]
    b += plankdoor(F, 6.42, 1.02, .05, 2.2, wines, braces="#3f262a") + plankdoor(F, 8.72, 2.2, .05, 2.2, wines, leaves=2, braces="#3f262a") + stack(4.4, 4.1, 4.4, 5.15, "#bdb8ae", .45, .45, cap="#a5a098") + [slab(5.68, 5.73, -.12, -.07, 2.6, 5.7, "#5a5654"), slab(5.35, 6.05, -.12, -.07, 5.4, 5.43, "#5a5654")] + lit(((0, 5.0), (0, 0)), [(2.5, .7, 1.2, 1.8, 1)], "#7a6a5a")
    put("1106005747", "Stajenka z białej cegły, ul. Kręta", "a farm building of white silicate brick behind a wooden house, under one slope of old corrugated sheet: wine-red plank doors and a pair of gates below, over the middle door the hatch of a hayloft, patches of plaster between them. A house hides the left third, which is guessed like the back.",
        [22.9691082, 53.8512868], 10.0, 5.0, colors(chalk, tin, wine, plaster), b, seen="the right two thirds of the front")
    put = writer(street, "ulica Kwaśna", "2024-09")
    pale, tile, wave, trim, dark, cream, wine = "#c5c4c0", "#5a5152", "#4a4243", "#3f3634", "#3a3b3c", "#cfcbbd", "#5a2f33"
    F, R, L = wall(8.8), side(8.8, 9.5), left(7.4)
    b = [slab(.0, 8.8, 1.0, 7.4, LOW, 3.4, pale), slab(4.05, 8.8, 7.3, 9.5, LOW, 3.4, pale), across(4.05, 8.8, [(1.0, 3.3), (9.5, 3.3), (9.5, 3.75), (4.7, 6.35), (1.0, 3.7)], pale), across(0, 4.2, [(1.0, 3.3), (7.4, 3.3), (7.4, 4.75), (4.7, 6.35), (1.0, 3.7)], pale), face(R, [(-.2, 3.0), (.2, 3.0), (9.5, 3.3), (9.7, 3.65), (4.7, 6.85), (.9, 4.2), (-.2, 3.42)], pale, out=.28, near=-.02)]
    b += slope(0, 8.55, 0, 4.7, 3.15, 6.4, tile, wave, over=(.35, .3), step=.24, thick=.12) + slope(4.1, 8.55, 4.7, 9.5, 6.4, 3.8, tile, wave, over=(.1, .2), step=.24, thick=.12) + slope(-.3, 4.1, 4.7, 7.4, 6.4, 4.85, tile, wave, over=(.05, .2), step=.24, thick=.12)
    b += [across(8.72, 9.16, [(-.3, 3.45), (4.7, 6.83), (4.7, 6.95), (-.3, 3.57)], trim), across(8.72, 9.16, [(4.7, 6.83), (9.75, 3.66), (9.75, 3.78), (4.7, 6.95)], trim), slab(-.35, 9.1, -.38, -.26, 2.98, 3.14, trim)]
    for s in (2.8, 7.0):                                                           # the ornamental gablets
        b += [body([(s - 1.35, 3.95), (s + 1.35, 3.95), (s, 4.95)], .9, 2.6, "#4a3d3a")] + [q for u, v in ((s - 1.65, s), (s + 1.65, s)) for q in [pitch(min(u, v), 3.8 if u < v else 5.05, max(u, v), 5.05 if u < v else 3.8, .75, 2.7, trim, .18)]] + [on(((0, .9), (8.8, .9)), s - 1.2 + 1.2 * k / 6, s + 1.2 - 1.2 * k / 6, 4.0 + .14 * k, 4.03 + .14 * k, "#332a28", out=.02) for k in range(6)]
    b += [on(((0, 1.0), (8.8, 1.0)), 1.36, 4.14, 0, 3.05, dark, out=.03), on(((0, 1.0), (8.8, 1.0)), 5.5, 8.6, 0, 3.0, dark, out=.03), slab(.1, .4, 0, 1.0, LOW, 3.1, pale), slab(8.5, 8.8, 0, 1.0, LOW, 3.1, pale), slab(4.2, 5.45, .75, 1.0, LOW, 3.1, pale)] + leaf(wall(8.8, .75), 4.83, .69, .05, 2.06, wine, "#4a262a", ((.2, .8, .1, .9),)) + [slab(1.0, 1.06, -.6, 1.0, .1, 2.95, cream), on(((0, 1.0), (8.8, 1.0)), 5.6, 8.5, 2.62, 2.72, "#c9ccca", out=.3)] + pipes([(8.72, -.2)], 3.0, trim, .1)
    b += [slab(-1.5, -.7, -1.9, -1.1, LOW, 1.55, "#a0523f", pattern="brick"), slab(-1.58, -.62, -1.98, -1.02, 1.55, 1.68, "#b0614c")] + lane((-6.0, -1.5), (-1.5, -1.5), "pales", "#5a4a42", None, None, 1.4, 2.2) + [slab(0, 8.8, -6.0, 0, 0, .03, "#a59f94")]
    put("1107489309", "Dwustanowiskowa myjnia z trójkątami w dachu, ul. Kwaśna", "a pair of deep open garage bays under a steep dark roof of tile-pattern sheet with two purely ornamental gablets, a wine-red glazed door between the bays, and at the right a fire wall of bare grey plaster that rises above the roof with a dark coping. The sign and the cars are left out; the back is guessed from the height survey.",
        [22.9660069, 53.8388784], 8.8, 9.5, colors(pale, tile, trim, "#9a968e"), b, cap=[5, 8, 2, 6], seen="the front and the right wall")
    put = writer(street, "ulica Kwaśna", "2013-05")
    white, grey, block, teal, tar, frame, green = "#e6e4dc", "#a39a8a", "#a5a8aa", "#3f7a78", "#6a4f45", "#7a4038", "#cfd8c0"
    W, L = wall(4.2, 2.8), ((0, 10.8), (0, 2.8))
    b = [body([(0, LOW), (4.2, LOW), (4.2, 4.15), (0, 5.25)], 2.8, 10.8, white)] + slope(0, 4.2, 2.8, 10.8, 5.25, 4.15, "#8f857c", "#7a7068", axis="t", over=(.1, .15), step=.6) + [on(L, 0, 8.0, LOW, 5.2, grey, out=.02)] + lit(W, [(.91, .7, 3.42, 4.35, 1)], frame, case="#d5d0c4", wide=.05, glass="#c9ccc8") + pipes([(4.3, 2.7)], 4.0, "#8a5a48", .11) + [slab(4.05, 4.35, 2.5, 2.8, 3.95, 4.12, "#8a5a48")]
    b += pent(0, 4.2, 0, 2.8, 2.65, 3.05, green, tar, "#5a4238", over=(.12, .25), step=.5) + [on(wall(4.2), 0, 1.9, LOW, 2.6, block, out=.02), slab(-.1, 2.0, -.3, -.24, 2.56, 2.76, teal), slab(2.0, 4.35, -.36, -.25, 2.5, 2.6, "#8a5a50")] + blockwork(wall(4.2), .03, 1.88, .1, 2.55, "#8b8e90", .25, .5, .03) + [on(wall(4.2), 2.6, 4.1, 1.5, 2.3, "#6a5a4a", out=.04)]
    b += cypress(-.5, -1.4, 1.1, 2.4) + cypress(.3, -1.5, 1.0, 2.3, ("#b5a23a", "#c4b044", "#a08f34")) + cypress(1.2, -1.5, 1.3, 2.5) + cypress(3.3, -1.5, 1.4, 2.4) + cypress(4.4, -1.4, 1.3, 2.3, ("#b5a23a", "#c4b044", "#a08f34")) + [q for y in (.2, 1.2, 2.4) for q in clump(-.25, 2.3, 1.3, 1.2, "#5d8a34", "#6b9a3e", y)]
    put("1135268063", "Biała szopa z oknem pod spadem, ul. Kwaśna 36", "a store squeezed between two houses: a high white end wall under one steep slope with a single red-framed window, its grey flank above the neighbour, and before it a low lean-to partly of bare blocks under a teal board. Clipped thujas, green and golden, hide the ground. What lies behind is guessed from the height survey.",
        [22.9707500, 53.8430882], 4.2, 10.8, colors(white, "#8f857c", frame, "#a39a8a"), b, cap=[1, 3, 4, 9], seen="the upper front and the top of the left side")
    put = writer(street, "ulica Leśna", "2024-08")
    soot, sootier, tar, patch, brown, green, tealish, pale = "#2f2826", ("#332b28", "#28211f", "#3a312d", "#2c2523"), "#4a4544", "#6a6562", ("#6f5a48", "#5f4a3a", "#7d6854", "#54402f"), "#4f7040", "#5a8f7a", "#b5ab98"
    F, L, R = wall(10.2), left(4.0), side(10.2, 4.0)
    b = [slab(0, 10.2, 0, 4.0, LOW, 2.75, soot), tent([(-.4, -.4), (10.6, -.4), (10.6, 4.4), (-.4, 4.4)], [(2.1, 2.1), (8.2, 2.1)], 2.68, 3.95, tar, under="#3a3432")] + levels(F, 0, 10.2, .1, 2.65, sootier, .19) + levels(L, 0, 4.0, .1, 2.65, sootier, .19) + [on(F, a, a + .14, 0, 2.7, "#2a2220", out=.07) for a in (0, 2.05, 4.6, 7.4, 10.06)]
    b += [on(((-.42, -.42), (10.6, -.42)), a, z, 2.62, 2.74, c, out=.02) for a, z, c in ((0, 2.6, patch), (2.7, 5.4, "#7f7a74"), (5.5, 8.1, "#5a5552"), (8.2, 11.0, patch))] + lit(F, [(.55, .62, 1.88, 2.3, 1)], "#c0a08a", glass="#8f9690") + leaf(L, 3.05, .75, .1, 2.0, "#c9cdcc", None, ((.12, .88, .08, .3), (.12, .88, .38, .6), (.12, .88, .68, .92)))
    b += planks(R, 0, 1.0, 0, 2.62, brown, .2) + levels(R, 1.0, 4.0, .05, 1.5, brown, .2) + [on(R, .98, 4.7, 1.5, 1.82, "#5f8f7c", out=.95, near=.9), sheet(10.2, 11.15, .95, 4.75, 2.55, 1.8, green, axis="t", over=0, thick=.05)] + [on(R, .1, .8, y, y + .07, "#8a6f54", out=.07) for y in (.5, 1.95)] + [q for k in range(12) for q in [sheet(10.2, 11.15, .98 + .32 * k, 1.02 + .32 * k, 2.61, 1.86, "#46653a", axis="t", over=0, thick=.03)]]
    b += [on(R, s, s + w, y, 1.42, c, out=.1) for s, w, y, c in ((1.55, .05, .85, "#a5a8a8"), (2.0, .1, .1, "#8f6a4a"), (3.05, .05, .4, "#7d5a40"), (3.25, .05, .3, "#8a6448"), (3.45, .05, .5, "#5a4a3c"), (3.65, .06, .35, "#8a6448"))] + [face(R, [(round(2.55 + .22 * x, 3), round(.75 + .22 * y, 3)) for x, y in ((-.38, -.92), (.38, -.92), (.92, -.38), (.92, .38), (.38, .92), (-.38, .92), (-.92, .38), (-.92, -.38))], "#23211f", out=.1), slab(10.3, 10.9, 3.9, 4.5, 0, 1.0, "#c46a35")]
    b += [across(-2.6, 0, [(.6, LOW), (3.6, LOW), (3.6, 2.35), (.6, 1.95)], soot), sheet(-2.8, .1, .3, 3.9, 1.95, 2.45, "#5a5552", over=0, thick=.07)] + levels(((-2.6, .6), (0, .6)), 0, 2.6, .5, 1.9, sootier, .19) + [q for t, d, w, h in ((3.9, -1.8, 3.2, 3.2), (6.6, -1.7, 3.4, 3.1), (9.0, -1.5, 2.4, 2.3)) for q in clump(t, d, w, h, "#5d7a42", "#6b8a4c")]
    b += lane((-1.0, -5.2), (10.8, -5.2), "pales", "#a59d90", None, None, .95, 2.4) + gate((-3.8, -5.2), (-1.1, -5.2), 1.3, "#8a5a44", n=9) + [slab(-1.9, -1.3, -.2, .4, 0, 1.05, "#3f6a4a")]
    put("1216592987", "Sczerniała szopa z bali, ul. Leśna", "an old shed of logs gone black with age under a low hipped roof of patched tar paper, with one small pale window, a white door in the left end and a lean-to beside it. Its other end, towards the service road, is silvery brown boards with a narrow plank door, a bright green awning and a whole row of garden tools hung underneath. Bushes hide the right half of the front, which is guessed.",
        [23.0276028, 53.8558855], 10.2, 4.0, colors(soot, tar, "#c0a08a", "#4a4440"), b, seen="the left part of the front and both ends")
    put = writer(street, "ulica Lipowa", "2024-08")
    grey, tile, wave, dark, white = "#b3b0b0", "#6a7078", "#585e66", "#44484e", "#e5e6e6"
    F, L, R = wall(5.7), left(12.2), side(5.7, 12.2)
    b = pent(0, 5.7, 0, 12.2, 2.78, 3.75, grey, tile, wave, axis="t", over=(.35, .4), step=.24, thick=.12) + [slab(-.52, -.4, -.35, 12.55, 2.55, 2.68, dark), slab(5.95, 6.1, -.4, 12.6, 3.68, 3.95, dark)] + [pitch(-.4, 2.62, 6.1, 3.72, -.42, -.35, dark, .24)]
    b += lit(L, [(12.2 - q, 1.0, 1.1, 1.85, 1) for q in (2.6, 6.2, 9.8)], white, glass="#8f9aa0", out=.03, sill=dark) + [on(R, 3.0, 3.65, .3, 2.2, "#3f4448", out=.04), on(R, 5.85, 7.1, .05, 2.15, "#5a6066", out=.04), on(R, 5.95, 6.45, .15, 2.05, "#d5d8d8", out=.06), on(R, 9.5, 10.35, .05, 2.1, "#7a8086", out=.04)] + pipes([(-.12, .25), (-.12, 11.9)], 2.55, dark, .1)
    b += [slab(.5, 5.4, -2.6, -.02, 0, 1.75, "#3f4246"), sheet(.3, 5.7, -2.9, 0, 1.78, 2.15, "#9fa5aa", over=0, thick=.06)] + seams(.3, 5.7, -2.9, 0, 1.72, 2.09, "#8a9096", .2) + [on(wall(4.9, -2.6, .5), .15 * k, .15 * k + .02, .05, 1.72, "#2f3236", out=.02) for k in range(1, 32)] + [q for d, h in ((-.9, 1.8), (1.0, 2.0)) for q in clump(7.4, d, 2.0, h, "#5d7a42", "#7a5048")]
    put("1216592990", "Szary budynek gospodarczy przy parkingu, ul. Lipowa 2", "a plain grey service building beside a car park under one slope of graphite tile-pattern sheet: three small windows in the low side, doors in the tall one, and against the end a shed of dark boards under corrugated sheet. The far end is guessed.",
        [23.0317419, 53.8542075], 5.7, 12.2, colors(grey, tile, white, dark), b, cap=[1, 4, 2, 10], seen="the end and both long sides")
    put = writer(street, "ulica Marii Konopnickiej", "2024-08")
    salmon, ochre, red, white = "#c98a70", "#b5784a", "#8a3f38", "#e6e4de"
    F, R = wall(7.0), side(7.0, 10.1)
    b = [body([(0, LOW), (7.0, LOW), (7.0, 3.4), (0, 2.3)], 0, 7.0, salmon), body([(2.0, LOW), (7.0, LOW), (7.0, 3.4), (2.0, 2.61)], 6.9, 10.0, salmon)] + slope(0, 7.0, 0, 7.0, 2.3, 3.4, "#6a5a55", axis="t", over=(.12, .15), thick=.1) + slope(2.0, 7.0, 7.0, 10.0, 2.61, 3.4, "#6a5a55", axis="t", over=(.1, .15), thick=.1) + [pitch(-.17, 2.3, 7.17, 3.45, -.16, -.1, red, .12)]
    b += lit(F, [(t, .98, .15, 1.75, 2) for t in (3.6, 5.3)], white, glass="#3f4a44", out=.04) + [on(R, 0, 10.1, LOW, 3.4, ochre, out=.02)] + blockwork(R, .03, 10.05, .1, 3.3, "#9a6238", .16, .5, .03) + [slab(6.0, 6.08, 1.0, 1.08, 3.3, 4.6, "#8a4a44"), on(F, 1.95, 1.98, 0, 2.55, "#b87c64", out=.015)]
    b += [q for t, w, h in ((8.0, 1.8, 2.1),) for q in clump(t, -.7, w, h, "#4a6a38", "#587a44")] + [q for k in range(6) for q in clump(.6 + 1.25 * k, -1.5, 1.5, .8 + .15 * (k % 3), "#6f8a4a", "#8a8a4a")]
    put("1106006222", "Łososiowa szopa z wysokimi oknami, ul. Konopnickiej", "an outbuilding under one steep slope with a red edge, its salmon front to the garden holding two tall white glazed doors, its high right flank of small bare ochre blocks. The left end is hidden by an apple tree; the back is guessed.",
        [22.9950324, 53.8495421], 7.0, 10.1, colors(salmon, "#6a5a55", white, "#a5705a"), b, seen="the front and the right side")
    put = writer(street, "ulica Marii Konopnickiej", "2024-09")
    chalk, joint, rust, rusts, white, dark = "#cbcac6", "#adaba6", "#a8968a", "#8a5a44", "#d9dcdc", "#33383a"
    F, L, R = wall(11.5), left(6.0), side(11.5, 6.0)
    b = pent(0, 11.5, 0, 6.0, 3.78, 4.6, chalk, rust, None, over=(.2, .25)) + [q for k in range(19) for q in slope(-.1 + .6 * k, .02 + .6 * k + .12 * (k % 3), .0, 6.0, 3.87, 4.69, ("#9a5a3c", "#c5bdb4", "#a86a4a", "#8f8a86")[k % 4], over=(0, .22), thick=.02)] + blockwork(F, .03, 11.47, .1, 3.7, joint, .24, .5) + blockwork(L, .03, 5.97, .1, 3.7, joint, .24, .5) + blockwork(R, .03, 5.97, .1, 3.7, joint, .24, .5)
    b += plankdoor(F, 1.68, 2.35, .05, 2.3, ("#d3d7d7", "#ced2d2"), frame="#b5b9b8", leaves=2, n=9) + lit(F, [(1.1, .98, 1.75, 2.18, 4), (2.26, .98, 1.75, 2.18, 4)], white, glass=dark, out=.075) + slits(F, [(1.0, 2.85)], .26, .24) + lit(F, [(3.95, 1.3, 1.25, 2.35, 2)], white, glass="#59646a", out=.03) + plankdoor(F, 6.0, .9, .1, 2.3, ("#d9dddd", "#d3d7d7"), frame="#b5b9b8", n=8) + [on(F, 5.95, 6.02, 1.5, 1.85, dark, out=.08), slab(-.2, 11.7, -.36, -.26, 3.6, 3.7, "#5a4a44")]
    b += stack(6.9, 5.2, 4.4, 5.35, "#aeaca6", 1.2, .5, cap="#8a8782") + [slab(.6, 2.4, -1.5, -.6, 0, .75, "#c9ccd0")] + [q for t, h in ((3.6, 3.7), (4.7, 3.4), (5.0, 2.4)) for q in cypress(t, -.8, .6, h, ("#5f7f3a", "#6d8f44", "#527034"))] + cypress(8.6, -1.6, 2.4, 4.8, ("#7f8f3a", "#8f9f48", "#6f7f34")) + thujas((-1.0, -7.4), (11.5, -7.4), 14, 1.2, 1.3)
    put("1106006255", "Warsztat z białych pustaków, ul. Konopnickiej 4", "a workshop and garage of bare white blocks under a low roof of rusting sheet laid in strips, with a pair of white boarded gates that carry four small panes each, a narrow white door with a slit and two thin trailing cypresses before the window. A tall golden cypress hides the right part, which is guessed.",
        [22.9932238, 53.8458410], 11.5, 6.0, colors(chalk, rust, white, joint), b, seen="the left two thirds of the front")


def ogrodowa(street):
    """Myśliwska, Nadbrzeżna, Nowomiejska, Obrońców Westerplatte, Ogrodowa, Słodowa, Piwna, Polna, Rajgrodzka and Robotnicza."""
    put = writer(street, "ulica Myśliwska", "2024-09")
    ochre, wine, zinc, rib, dark, brown, blue, black = "#c9aa72", "#7f3f3b", "#aab0b4", "#959ba0", "#33302e", "#5a3a30", "#2f6aa5", "#262524"
    F = wall(11.8)
    b = pent(0, 11.8, 0, 5.4, 4.45, 4.95, ochre, "#6a5f5a", over=(.15, .2), thick=.1) + [slab(-.2, 12.0, -.28, -.18, 4.35, 4.62, wine)] + slope(-.5, 7.6, -3.6, 0, 3.05, 4.0, zinc, rib, over=(.3, .1), step=.2) + [slab(-.8, 7.9, -3.72, -3.62, 2.92, 3.04, brown)]
    b += [on(F, .3, 1.4, 0, 2.2, brown, out=.06), on(F, 1.45, 3.4, 0, 2.4, black, out=.03), on(F, 1.35, 3.5, 2.4, 2.52, brown, out=.05)] + [on(F, .55 + .3 * (k % 2), .75 + .3 * (k % 2), 1.0 + .3 * k, 1.22 + .3 * k, "#e2e0d8", out=.075) for k in range(3)] + [on(F, 2.0, 2.9, 3.0, 3.12, "#d8d8d2", out=.08), on(F, 4.1, 6.4, 0, 2.3, "#8a7a5e", out=.04)] + lit(F, [(9.65, 1.15, 3.05, 3.7, 2)], brown)
    b += [slab(t - w / 2, t + w / 2, -3.6 - w / 2, -3.6 + w / 2, LOW, h, c) for t, w, h, c in ((-.1, .16, 2.95, wine), (.8, .24, 2.43, blue), (3.6, .24, 2.43, blue), (3.98, .16, 2.95, wine), (4.25, .2, 2.4, blue), (7.5, .16, 2.95, wine))] + stack(5.4, 3.2, 4.6, 5.9, "#7a4338", .4, .4) + [sheet(8.4, 11.6, -3.4, -.4, 2.3, 3.6, "#9fa8ae", over=0, thick=.06), slab(8.4, 11.6, -3.4, -3.3, 0, 2.3, "#8f989e")]
    b += [q for t, d, w, h in ((5.8, -5.2, 2.6, 2.8), (8.2, -5.4, 2.9, 3.0), (10.8, -5.0, 2.8, 3.0)) for q in clump(t, d, w, h, "#6f9a3a", "#80aa48")]
    put("1107489499", "Warsztat z blaszanym gankiem, ul. Myśliwska 18", "a low ochre repair shop with a dark red edge along its flat roof; before the left half a wide porch of corrugated sheet on brown posts, with the blue columns of car lifts under it and the workshop gate standing open. The sign is left out. A birch hides the right half, which is guessed but for one window under the eave.",
        [23.0023901, 53.8371089], 11.8, 5.4, colors(ochre, "#6a5f5a", brown, "#8f8878", chimney="#7a4338"), b, seen="the left half of the front")
    put = writer(street, "ulica Nadbrzeżna", "2024-08")
    wine, tones, green, rib, dark, white = "#5f3030", ("#643434", "#572b2b", "#6d3a38", "#5c2f2f"), "#77826a", "#646f59", "#3f2626", "#dfe0dc"
    F, G, L, R = wall(4.4), wall(4.4, 3.0), left(9.1), side(4.4, 9.1)
    b = [across(0, 4.4, [(0, LOW), (3.0, LOW), (3.0, 2.85), (0, 2.2)], wine)] + slope(0, 4.4, 0, 3.0, 2.2, 2.9, green, rib, over=(.3, .3), step=.25) + gabled(0, 4.4, 3.0, 9.1, 3.3, 4.55, wine, green, rib, axis="t", over=(.35, .3), step=.3) + levels(F, 0, 4.4, .05, 2.15, tones, .19)
    b += levels(L, 0, 9.1, .05, 2.15, tones, .19) + levels(R, 0, 9.1, .05, 2.15, tones, .19) + levels(L, 0, 6.1, 2.15, 3.25, tones, .19) + levels(R, 3.0, 9.1, 2.85, 3.25, tones, .14) + lit(G, [(2.15, .72, 3.2, 3.95, 1)], white, glass="#8f98a0", out=.05) + [slab(-.32, 4.72, -.42, -.32, 2.02, 2.12, dark), slab(4.38, 4.5, -.12, 0, 0, 2.15, dark)] + pipes([(-.1, -.12)], 2.1, "#6a4038", .08) + [face(L, [(6.1, 2.15), (9.1, 2.15), (9.1, 2.2), (6.1, 2.85)], wine, out=.03)]
    b += lane((-6.5, .2), (-.1, .2), "slats", "#a5683a", None, None, 1.75, 1.9) + leaf(L, 3.0, .85, .05, 2.0, dark, None)
    put("1126997532", "Bordowy domek przy bulwarze, ul. Nadbrzeżna", "a small garden house of dark wine-red boards under a steep green ribbed roof, a white-framed window in its gable and before it a long low lean-to under the same sheet; at its left a fence of woven golden slats. The yard side is guessed.",
        [22.9762391, 53.8514946], 4.4, 9.1, colors(wine, green, white, "#7a736c"), b, seen="the front and the left side")
    put = writer(street, "ulica Nowomiejska", "2024-08")
    white, cream, rust, brown, dark, pale = "#e4e4e0", "#d6cfae", "#94503a", "#6a4a38", "#54423c", "#cfcdc6"
    F, R = wall(4.0, 0, 3.8), side(7.8, 10.1)
    b = [body([(3.8, LOW), (7.8, LOW), (7.8, 3.9), (3.8, 4.45)], 0, 10.1, white)] + slope(3.8, 7.8, 0, 10.1, 4.5, 3.92, "#7a6a62", axis="t", over=(.3, .9), thick=.1) + [pitch(3.0, 4.52, 8.75, 3.7, -.42, -.32, rust, .16), slab(3.5, 8.3, -.32, 0, 2.62, 2.84, rust), on(F, 0, 4.0, LOW, 2.62, cream, out=.015), on(F, 3.35, 4.0, LOW, 2.62, white, out=.03)]
    b += roller(F, 2.72, 1.0, .05, 2.4, dark, "#43342f", step=.14, upright=True) + plankdoor(F, 1.45, 1.05, 2.86, 4.02, (brown, "#5f4232", "#745240")) + pent(0, 3.8, 3.1, 10.1, 2.95, 4.1, pale, "#7a6a62", axis="t", over=(.2, .2), thick=.1) + lit(wall(3.8, 3.1), [(1.8, 1.1, 1.0, 2.1, 2)], brown) + pipes([(7.9, .2)], 3.6, "#8a5a4a", .1)
    b += cypress(4.7, -1.2, 1.5, 3.2, ("#b59a3a", "#a58f34", "#8f8a34")) + [slab(7.2, 7.75, -1.1, -.5, 0, 1.0, "#4a5f58"), slab(7.15, 7.8, -1.15, -.45, 1.0, 1.08, "#3f524c")] + lane((-2.0, -4.6), (4.6, -4.6), "iron", "#5f6a66", None, None, 1.25, 2.4) + lane((4.8, -4.6), (10.4, -4.6), "rays", "#dcdcd6", None, None, .95, 1.9)
    put("1106005731", "Garaż z lamusem na piętrze, ul. Nowomiejska", "a narrow white garage of two low storeys under one slope that hangs far over its right side: a brown garage door below, a boarded hatch above it, and between them a rust-red ledge along the whole front. A tall spruce and a lamp post hide the lower wing at the left, known from the height survey; its window is guessed.",
        [22.9680201, 53.8515302], 7.8, 10.1, colors(white, "#7a6a62", brown, "#a8a49a"), b, cap=[4.5, 7, 3, 8], seen="the right half of the front")
    put = writer(street, "ulica Obrońców Westerplatte", "2024-09")
    chalk, joint, tar, grey, sky, sun, mint, violet, night = "#d2cfc8", "#b5b2aa", "#8a8886", "#8f979c", "#3f74b5", "#d09a4a", "#8fb8a0", "#a88ac0", "#3a4468"
    doors = ("#7a4a3e", "#7a4a3e", "#a5583f", "#a5583f", "#6f7f88", "#8fa0aa", "#7a858c", "#5a4a44")
    F, L, R = wall(12.9), left(21.6), ((12.75, 0), (12.6, 21.6))
    b = [body([(0, LOW), (12.8, LOW), (12.8, 2.4), (6.5, 2.75), (0, 2.45)], .2, 21.6, chalk)] + [pitch(-.35, 2.42, 6.5, 2.78, .2, 21.8, tar, .1), pitch(6.5, 2.78, 13.15, 2.38, .2, 21.8, tar, .1), slab(0, 6.0, 0, .24, LOW, 3.05, chalk), slab(6.0, 7.1, 0, .24, LOW, 3.12, chalk), slab(7.1, 12.9, 0, .24, LOW, 2.78, chalk), slab(5.0, 6.0, -.03, .27, 3.05, 3.15, "#a5a29c")]
    b += [x for q in (L, R) for k in range(8) for s in [((21.6 - 1.45 - 2.62 * k) if q is L else (1.45 + 2.62 * k))] for x in plankdoor(q, s, 2.2, .02, 2.05, (doors[(k if q is L else k * 3 + 1) % 8],), leaves=2, n=4)] + [x for q in (L, R) for x in [on(q, 0, 21.4, 2.08, 2.2, "#b8b5ae", out=.03)]]
    b += blockwork(F, .05, 5.95, 2.0, 3.0, joint, .25, .5) + blockwork(F, 7.15, 12.85, 2.0, 2.75, joint, .25, .5) + [on(F, .1, 12.6, .35, 1.95, sky, out=.03)]
    b += [face(F, z, c, out=o) for z, c, o in (([(.4, .5), (1.6, .45), (2.4, 1.0), (1.5, 1.6), (.7, 1.45)], sun, .045), ([(1.4, .55), (3.2, .5), (3.6, 1.3), (2.2, 1.75)], "#8a4a2c", .05), ([(1.9, .8), (2.9, .75), (3.1, 1.25), (2.3, 1.45)], sun, .06), ([(3.9, .6), (5.2, .5), (6.0, 1.2), (5.4, 1.85), (4.2, 1.7)], mint, .045), ([(4.4, .8), (5.1, .75), (5.5, 1.3), (4.7, 1.5)], violet, .06), ([(6.9, .55), (9.4, .55), (9.4, 1.05), (8.8, 1.6), (7.6, 1.6), (6.9, 1.1)], sun, .05), ([(7.75, 1.12), (8.65, 1.12), (8.5, 1.5), (7.85, 1.5)], night, .065), ([(9.7, .55), (12.2, .55), (12.2, 1.1), (11.5, 1.6), (10.5, 1.6), (9.7, 1.1)], mint, .05), ([(10.6, 1.12), (11.5, 1.12), (11.35, 1.5), (10.75, 1.5)], night, .065))]
    b += [face(F, [(round(c + .27 * x, 3), round(.58 + .27 * y, 3)) for x, y in ((-.38, -.92), (.38, -.92), (.92, -.38), (.92, .38), (.38, .92), (-.38, .92), (-.92, .38), (-.92, -.38))], night, out=.075) for c in (7.45, 8.9, 10.2, 11.7)]
    put("439564801", "Garaże z malowanymi autami, ul. Obrońców Westerplatte", "a double row of garages standing back to back, their doors in brown, red, blue and grey between white piers, and to the street an end wall of white silicate brick with a stepped top, painted over its whole width with two rally cars and tangled shapes on blue. The lettering of the painting is left out; the doors of the far row and the back are guessed.",
        [22.9884347, 53.8344782], 12.9, 21.6, colors(chalk, tar, grey, joint), b, cap=[4, 9, 3, 18], seen="the end wall and the left row")
    put = writer(street, "ulica Ogrodowa", "2024-09")
    grey, rib, band, plinth, white, lime, dark = "#8b9299", "#7a8188", "#828a92", "#4f3a3a", "#e8eaea", "#a8bf6a", "#4a5356"
    F, R, L = wall(6.4), side(6.4, 7.3), left(7.3)
    b = [slab(0, 6.4, 0, 7.3, LOW, 2.5, grey), slab(-.12, 6.52, -.15, 7.45, 2.42, 3.15, band), sheet(-.14, 6.54, -.17, 7.47, 3.14, 3.2, "#5f666c", over=0, thick=.05)] + [on(q, a, a + .025, y0, y1, rib, out=.02) for q, n, y0, y1 in ((F, 6.4, .45, 2.42), (L, 7.3, .45, 2.42), (((-.12, -.15), (6.52, -.15)), 6.64, 2.45, 3.12), (((6.52, -.15), (6.52, 7.45)), 7.6, 2.45, 3.12), (((-.12, 7.45), (-.12, -.15)), 7.6, 2.45, 3.12)) for k in range(1, int(n / .13)) for a in [.13 * k]]
    b += [on(F, 0, 3.0, LOW, .43, plinth, out=.03), on(F, 4.05, 6.4, LOW, .43, plinth, out=.03), on(L, 0, 7.3, LOW, .43, plinth, out=.03), on(R, 0, 7.3, LOW, .43, plinth, out=.03)] + lit(F, [(2.05, 1.8, .5, 2.05, 1), (4.6, .85, .5, 2.05, 1)], white, glass="#8a9396", out=.05) + [on(F, 3.08, 3.95, .1, 2.1, "#5a3a30", out=.04), on(F, 3.18, 3.6, .1, 2.02, "#2f3234", out=.055), slab(3.62, 3.68, -.75, -.04, .1, 2.02, white), sheet(2.75, 4.05, -.7, 0, 2.12, 2.38, "#a9b0b5", over=0, thick=.05)]
    b += [on(R, 0, 7.3, .43, 2.42, "#4a92a8", out=.02)] + [face(R, z, c, out=.035 + .012 * i) for i, (z, c) in enumerate((([(0, .43), (.5, .43), (.35, 2.4), (0, 2.4)], lime), ([(.7, .6), (2.2, .5), (2.8, 1.5), (1.6, 2.2), (.8, 1.7)], "#d98a4a"), ([(1.2, .8), (2.0, .75), (2.3, 1.4), (1.6, 1.8)], "#3a5a9a"), ([(3.0, .6), (4.6, .55), (5.0, 1.8), (3.8, 2.25)], "#7ac0c8"), ([(3.5, .9), (4.3, .9), (4.4, 1.6), (3.8, 1.8)], "#c9503f"), ([(5.4, .5), (7.1, .5), (7.1, 2.2), (5.9, 1.9)], "#d9b04a")))]
    put("1106006096", "Szary pawilonik z malowaną ścianą, ul. Ogrodowa 2", "a free-standing kiosk clad in grey ribbed sheet with a deep band round its flat roof, a wide shop window, a door under a small tin canopy and a second window in white frames, on a dark red foot; the right side is covered with a bright mural, drawn here as plain patches of its colours. The back is guessed.",
        [22.9879253, 53.8402645], 6.4, 7.3, colors(grey, "#5f666c", white, plinth), b, seen="the front and a glimpse of the right side")
    put = writer(street, "ulica Słodowa", "2024-09")
    white, seam, roof, foot_, stone, joint, red, frame, side_ = "#ebe8dd", "#3a3f43", "#50565a", "#6a3f34", "#d3cdc2", "#b3ada3", "#8f4038", "#e6e6e2", "#cdcac2"
    F, S, T_ = wall(7.6), wall(4.4, .3, 7.6), ((12.0, .3), (12.0, 8.2))
    b = [slab(0, 7.6, 0, 5.5, LOW, 5.0, white), slab(3.6, 7.6, 5.4, 8.0, LOW, 6.6, white), tent([(-.4, -.45), (7.6, -.45), (7.6, 5.7), (-.4, 5.7)], [(2.2, 2.6), (7.6, 2.6)], 4.95, 6.95, roof, under=seam), slab(3.4, 7.6, 5.2, 8.2, 6.6, 6.75, seam)] + [across(7.42, 7.72, [(-.1, 5.0), (8.1, 5.0), (8.1, 6.85), (2.7, 7.25), (2.5, 7.25)], side_)]
    b += lit(F, [(2.0, .95, 1.8, 3.35, 2), (5.85, 1.45, 1.8, 3.35, 2)], frame, glass="#5a666a", out=.03, sill="#4a4442") + [q for t in (2.0, 5.85) for q in clump(t, -.2, .9, .4, "#c93a5a", "#d85070", 1.75)] + [on(F, 0, 7.6, LOW, .75, foot_, out=.03), on(F, 4.8, 5.55, .3, .65, "#4a5a62", out=.05)] + pipes([(7.5, -.1), (.1, -.12)], 4.9, "#3a3f43", .1) + stack(6.3, 4.6, 6.6, 7.7, "#4a4f52", .7, .5)
    b += [body([(7.6, LOW), (12.0, LOW), (12.0, 4.75), (7.6, 5.4)], .3, 8.2, stone)] + slope(7.6, 12.0, .3, 8.2, 5.4, 4.75, "#8a5a50", axis="t", over=(.15, .3), thick=.1) + [pitch(7.72, 5.42, 12.35, 4.72, .06, .15, red, .16)] + blockwork(S, .03, 4.37, .1, 4.7, joint, .2, .42, .02) + blockwork(T_, .03, 7.87, .1, 4.7, joint, .2, .42, .02)
    b += lit(T_, [(1.5, 1.15, 2.7, 3.95, 2), (6.2, 1.15, 2.7, 3.95, 2)], frame, glass="#6a7478", sill="#8f8a80") + plankdoor(T_, 1.4, 1.0, .05, 2.0, ("#5f3a33", "#57342e")) + lit(T_, [(3.3, .75, .95, 1.95, 2)], "#5f3a33") + plankdoor(T_, 5.8, 2.3, .05, 2.05, ("#5f3a33", "#57342e"), leaves=2) + [on(T_, a, a + .3, 1.55, 1.85, "#8f9598", out=.09) for a in (4.85, 5.25, 6.05, 6.45)] + pipes([(12.12, .2)], 4.6, red, .12)
    b += [q for t, w, h in ((8.4, 2.0, 2.3), (10.0, 2.2, 1.7), (11.6, 1.6, 1.9)) for q in clump(t, -.4, w, h, "#4f7a34", "#5d8a3e")] + [slab(10.6, 12.6, -1.4, -.6, 0, .95, "#e2e2de")] + clump(-.6, -1.2, 1.6, 1.8, "#a59a4a", "#8f8a44")
    put("1106006265", "Biały dom i skład z białych bloczków, ul. Słodowa 1", "a small white rendered house with a dark seamed roof hipped at the left, two windows full of geraniums and a dark red foot, and grown onto it a taller store of bare silicate blocks under one slope with a red edge, which the map does not show: windows above, a door and a pair of brown gates below on its right side. A stone cross in the front garden is left out; the back is guessed.",
        [22.9994693, 53.8426770], 7.6, 8.0, colors(white, roof, frame, foot_, chimney="#4a4f52"), b, cap=[4.5, 7, 1, 7], seen="the front and the right side")
    put = writer(street, "ulica Piwna", "2024-09")
    chalk, joint, wine, wood, vine, vine2 = "#cfccc3", "#aca99f", "#5a302c", ("#5a2f2a", "#532a26"), "#4f7a30", "#5f8a3a"
    F, R, L = wall(4.4), side(4.4, 9.0), left(9.0)
    b = pent(0, 4.4, 0, 9.0, 4.45, 3.95, chalk, "#6a4a44", axis="t", over=(.45, .4), thick=.1) + [pitch(-.42, 4.42, 4.85, 3.85, -.52, -.42, wine, .24)] + [x for q, n, y in ((F, 4.4, 3.95), (R, 9.0, 3.9), (L, 9.0, 4.4)) for x in blockwork(q, .03, n - .03, .1, y, joint, .25, .5, .02)]
    b += plankdoor(F, 2.1, 2.7, .05, 2.4, wood, leaves=4, n=5) + [on(F, .85 + .675 * k, 1.35 + .675 * k, 1.75, 2.15, "#8a7a4a", out=.09) for k in range(4)] + [on(F, .78, 1.2, 3.05, 3.85, "#4a2f2a", out=.04)] + stack(3.1, 4.6, 4.1, 6.2, "#bdb9b0", .55, .5, pattern="brick")
    b += [q for t, y, w, h in ((1.3, 2.9, 1.2, 1.1), (2.2, 3.0, 1.4, 1.1), (3.0, 1.9, 1.5, 1.7), (3.8, .3, 1.5, 2.0), (4.2, 1.7, 1.5, 2.0), (3.4, 3.0, 1.4, 1.0)) for q in clump(t, -.12, w, h, vine, vine2, y)] + [q for d in (1.2, 3.0, 5.0) for q in clump(4.55, d, 1.8, 3.4, vine, vine2)] + logs(-2.4, -.9, 1.2, 1.2, 7) + [q for t, d, w, h in ((-1.6, -.8, 1.7, 4.6), (-3.0, -.9, 1.8, 5.0)) for q in cypress(t, d, w, h, ("#6f7434", "#7f7f3a", "#5f6a30"))]
    put("1106006227", "Garaż pod winoroślą, ul. Piwna 12", "a garage of bare white blocks under one slope with a dark red edge, its folding gate of wine-red boards with small amber panes, an old loft window above; a vine covers the right half of the front and that whole side, and firewood stands beside it. The left side is hidden by thujas, the back is guessed.",
        [22.9996415, 53.8431352], 4.4, 9.0, colors(chalk, "#6a4a44", wine, joint), b, seen="the front")
    orange, beige, teal, frame, dark = "#c9733f", "#d8b190", "#4a6f66", "#d8d8d4", "#3f4a52"
    F, L = wall(8.5), left(5.8)
    b = pent(0, 8.5, 0, 5.8, 3.2, 2.4, orange, "#7a827c", axis="t", over=(.2, .2), thick=.08) + [pitch(-.22, 3.16, 8.72, 2.36, -.3, -.2, teal, .16), slab(-.32, -.2, -.3, 6.0, 3.14, 3.3, "#6f9a94"), on(L, 0, 5.8, LOW, 3.18, beige, out=.02)]
    b += lit(F, [(6.65, .75, 1.0, 2.2, 2)], "#5a4a48", glass="#5a6a8a", out=.05) + leaf(F, 3.1, .95, .05, 2.15, "#6a3428", "#8a4a34") + lit(L, [(3.3, 1.85, 1.0, 2.25, 1)], frame, case="#cdb8a4", wide=.1, glass="#7f8b88", sill="#a5603f") + [on(F, 0, 8.5, LOW, .25, "#8f5a3a", out=.02)]
    b += gate((-1.5, -.1), (-.1, -.1), 1.6, "#33302f", fill="panel") + [slab(-1.75, -1.5, -.2, .05, 0, 1.75, "#8f8a82")] + [q for t, d, w, h in ((1.0, -1.6, 2.6, 2.4), (3.0, -2.2, 2.4, 2.2), (4.8, -1.8, 2.0, 1.7)) for q in clump(t, d, w, h, "#7a9a4a", "#8aa858")]
    put("1106006262", "Pomarańczowy pawilon pod brzozami, ul. Piwna", "a low pavilion under a nearly flat roof with a sea-green edge: bright orange towards Słodowa, with a door in the middle and one narrow window, beige on the end wall, where a broad shop-like window looks to the side road; dark gate leaves beside it. Bushes hide the middle of the front; the other two sides are guessed.",
        [22.9986791, 53.8427904], 8.5, 5.8, colors(orange, "#7a827c", frame, "#8f5a3a"), b, seen="the front and the left end")
    put = writer(street, "ulica Polna", "2024-09")
    beige, white, brown, dark = "#a89a84", "#e2e0da", "#4a3832", "#3a3432"
    F, L = wall(6.1), left(12.6)
    b = [body([(0, LOW), (6.1, LOW), (6.1, 5.0), (0, 4.5)], 0, 12.6, white)] + slope(0, 6.1, 0, 12.6, 4.5, 5.0, "#6a5f58", axis="t", over=(.15, .3), thick=.1) + [pitch(-.35, 4.38, 6.3, 4.93, -.3, -.2, brown, .3), slab(-.36, -.24, -.2, 12.7, 4.22, 4.38, brown), face(F, [(0, LOW), (6.1, LOW), (6.1, 4.98), (0, 4.48)], beige, out=.02), slab(2.35, 2.6, .8, 1.05, 4.6, 6.2, dark), slab(2.27, 2.68, .72, 1.13, 6.2, 6.3, dark)]
    b += lit(L, [(1.1, .85, 2.2, 3.4, 1), (6.3, 1.5, 2.2, 3.4, 2)], "#6a5a50", glass="#6a7478") + pipes([(-.12, 9.2), (-.12, .4)], 4.2, brown, .1)
    put("1135268036", "Warsztat z gładką ścianą, ul. Polna", "a long white workshop under one slope with a dark brown edge that turns a blank wall of coarse beige render to Polna street, a black flue standing behind it; from the other street its long low side shows over a clipped hedge, with a window near the far end. The sign is left out; the second window and the right side are guessed.",
        [22.9743745, 53.8427343], 6.1, 12.6, colors(white, "#6a5f58", brown, "#8f8678"), b, seen="the front and the upper part of the left side")
    mauve, wine, rib, white, brown, vine, vine2 = "#857883", "#7a4a42", "#6a3f38", "#dcdad4", "#6a4038", "#5f7a34", "#8a8a3a"
    F, R = wall(5.1), ((6.65, 6.0), (6.65, 10.2))
    b = [body([(0, LOW), (5.15, LOW), (5.15, 3.0), (1.0, 4.3), (0, 4.65)], 0, 10.2, mauve), body([(5.1, LOW), (6.65, LOW), (6.65, 2.45), (5.1, 2.95)], 6.0, 10.2, mauve)] + slope(0, 5.15, 0, 10.2, 4.7, 3.02, wine, rib, axis="t", over=(.12, .3), thick=.08, step=.5) + slope(5.1, 6.65, 6.0, 10.2, 3.0, 2.48, wine, rib, axis="t", over=(.1, .25), thick=.08, step=.5) + [pitch(-.05, 4.66, 5.5, 2.86, -.16, -.08, "#5a5054", .14)]
    b += pipes([(5.4, -.05)], 2.9, "#4f4348", .12) + [slab(1.55, 1.63, .3, .38, 4.1, 5.9, "#7a5048"), on(side(5.15, 6.0), 0, 6.0, LOW, 2.95, white, out=.02)] + lit(side(5.15, 6.0), [(2.2, 1.4, 1.2, 2.3, 2), (4.4, 1.0, 1.2, 2.3, 2)], brown) + [on(R, 0, 4.2, LOW, 2.42, white, out=.02)] + lit(R, [(2.1, 1.6, 1.1, 2.1, 3)], brown)
    b += [q for t, d, w, h in ((.2, -.5, 2.0, 3.6), (1.6, -.9, 2.2, 2.9), (3.6, -1.2, 2.8, 3.0), (5.0, -1.6, 1.8, 1.8)) for q in clump(t, d, w, h, vine, vine2)] + cypress(6.4, .8, 1.4, 2.8, ("#5f7a44", "#6f8a4e", "#557040")) + lane((5.6, -3.4), (8.4, -3.4), "pales", "#6a4438", None, None, 1.0, 1.4)
    put("1298644415", "Fiołkowa szopa pod winobluszczem, ul. Polna 2", "a mauve store under one long slope of seamed wine-red sheet, its blank front half buried in heaps of Virginia creeper; the low side towards Żabia street is white with brown windows over a hedge. The billboard in front is left out, the back is guessed.",
        [22.9760234, 53.8436097], 6.7, 10.3, colors(mauve, wine, brown, "#6f6570"), b, cap=[1, 4, 2, 9], seen="the front, the roof and the top of the right side")
    put = writer(street, "ulica Polna", "2023-10")
    tar, pale, wine, wines, zinc = "#5a5450", "#7f7a74", "#7a3f42", ("#7d4144", "#743a3e"), "#a9b0b6"
    F, L = wall(5.3), ((.05, 12.3), (.05, .6))
    b = [body([(.05, LOW), (5.3, LOW), (5.3, 4.75), (.05, 3.5)], .4, 12.3, tar)] + slope(.05, 5.3, .4, 12.3, 3.5, 4.75, "#7f8488", axis="t", over=(.12, .3), thick=.08) + [pitch(.05, 3.48, 5.4, 4.78, .2, .3, zinc, .2), slab(-.42, -.28, .3, 12.4, 3.3, 3.44, "#8a4a42")]
    b += [x for d, w, y in ((1.35, 1.75, 2.55), (3.6, 1.5, 2.35), (6.0, 1.7, 2.4), (8.4, 1.7, 2.4), (10.8, 1.7, 2.4)) for x in (on(L, 12.3 - d - w / 2 - .15, 12.3 - d + w / 2 + .15, LOW, y + .12, pale, out=.02), *plankdoor(L, 12.3 - d, w, .02, y, wines, leaves=2, n=1), on(L, 12.3 - d - .04, 12.3 - d + .04, .9, 1.3, "#3a2f2f", out=.09))]
    b += pipes([(-.3, .45)], 3.2, "#8a4a42", .13) + [on(wall(5.2, .4, .05), .35, .38, .2, 3.3, "#4a4541", out=.02)] + [q for k in range(6) for q in clump(1.4 + 1.1 * k, -1.6, 1.4, 1.0, "#4f7034", "#5d803c")] + lane((-.4, -2.6), (1.2, -2.2), "iron", "#6a4438", None, None, .9, 1.6)
    put("440237678", "Garaże za tablicą, ul. Polna 2", "a dark store of rough cement render that rises under one slope with a pale metal edge towards its mauve neighbour; along its low left side a row of tall wine-red iron doors under a red gutter. The billboard that stands before the wall is left out; the farther doors are guessed.",
        [22.9760779, 53.8436531], 5.3, 12.3, colors(tar, "#7f8488", wine, pale), b, seen="the left end of the front and the first doors")
    put = writer(street, "ulica Rajgrodzka", "2024-08")
    blue, groove, white, cloth, post, dark = "#2a4a9a", "#1f3a80", "#d6d9d8", "#e4e6e4", "#c9cdd0", "#3a4048"
    F, L, R, B = wall(24.0), left(14.7), side(24.0, 14.7), ((24.0, 14.7), (0, 14.7))
    b = gabled(0, 24.0, 0, 14.7, 5.3, 7.3, blue, cloth, None, over=(.1, .15), thick=.08) + [on(q, 0, n, .25 + .28 * k, .28 + .28 * k, groove, out=.015) for q, n in ((F, 24.0), (L, 14.7), (R, 14.7), (B, 24.0)) for k in range(18)] + [on(q, a - .12, a + .12, 0, 5.25, post, out=.06) for q, n in ((F, 24.0), (B, 24.0)) for a in [.12 + 23.76 * k / 5 for k in range(6)]]
    b += [face(q, [(0, 4.95), (14.7, 4.95), (14.7, 5.32), (7.35, 7.28), (0, 5.32)], white, out=.04) for q in (L, R)] + [on(q, 0, n, 5.05, 5.3, white, out=.08) for q, n in ((F, 24.0), (B, 24.0))] + [on(q, s - .1, s + .1, 0, 5.0, post, out=.07) for q in (L, R) for s in (.1, 4.75, 9.9, 12.75, 14.6)] + [x for u, v in ((0, 7.35), (14.7, 7.35)) for k in range(1, 5) for x in [sheet(24.0 * k / 5 - .06, 24.0 * k / 5 + .06, min(u, v), max(u, v), 5.42 if u < v else 7.42, 7.42 if u < v else 5.42, "#b9bdbd", over=0, thick=.03)]]
    b += gate_panel(R, 4.9, 9.75, 4.85, "#2f52a5", groove, 14) + [on(R, 12.85, 13.75, .1, 2.25, "#3a5fb0", out=.07), on(R, 13.95, 14.35, .6, 1.3, "#b03a34", out=.09), on(R, 7.25, 7.29, 5.4, 7.0, "#9aa0a2", out=.1), on(R, 7.47, 7.51, 5.4, 7.0, "#9aa0a2", out=.1), *(on(R, 7.25, 7.51, y, y + .03, "#9aa0a2", out=.1) for y in (5.6, 5.9, 6.2, 6.5, 6.8)), *(on(R, s - .4, s + .4, 5.95, 6.8, "#c5c9c8", out=.06) for s in (6.35, 8.3))]
    b += lane((-9.0, -8.2), (27.0, -8.2), "slats", dark, None, None, 1.75, 4.5)
    put("978800625", "Niebieska hala namiotowa, ul. Rajgrodzka 116", "a large storage tent of cornflower-blue ribbed panels in five bays between white posts, under a shallow roof of white cloth; in its west gable a wide roller gate, a small door and a ladder up to two vents. Along the road a fence of level graphite boards. The side to the fields is guessed.",
        [22.9131320, 53.8634035], 24.0, 14.7, colors(blue, cloth, post, "#8f9296"), b, cap=[5, 19, 4, 11], seen="the front and both gables")
    put = writer(street, "ulica Robotnicza", "2024-08")
    soot, tones, tar, patch, reds, vine, vine2 = "#3f3530", ("#4a3f38", "#3a312c", "#574a40", "#43382f"), "#54504e", "#6f6b68", ("#7a3f3a", "#6f3834"), "#5a7a3a", "#6d8a44"
    F, W, L = ((0, 4.7), (4.4, 4.7)), wall(5.8, 0, 4.4), ((0, 9.4), (0, 4.7))
    b = [slab(0, 10.2, 4.7, 9.4, LOW, 2.6, soot), tent([(-.4, 4.3), (10.6, 4.3), (10.6, 9.8), (-.4, 9.8)], [(2.0, 7.4), (8.6, 7.4)], 2.55, 3.8, tar, under=soot)] + pent(4.4, 10.2, 0, 4.7, 2.0, 2.45, soot, patch, over=(.3, .4)) + planks(F, 0, 4.4, 0, 2.55, tones, .19) + planks(W, 0, 5.8, 0, 1.95, tones, .19, ragged=.1) + planks(L, 0, 4.7, 0, 2.55, tones, .19) + planks(((4.4, 4.7), (4.4, 0)), 0, 4.7, 0, 2.0, tones, .19)
    b += plankdoor(F, 1.2, .95, .05, 1.95, reds) + [on(F, 2.4, 3.8, .1, 2.1, "#24201e", out=.045)] + [sheet(a, z, 4.35, 7.3, y + .1, y + 1.28, c, over=0, thick=.03) for a, z, y, c in ((2.6, 4.4, 2.58, "#6a6664"), (5.4, 7.0, 2.58, "#48444a"))] + [slab(-2.3, -.1, 6.2, 9.0, LOW, 2.0, "#54302c"), sheet(-2.5, 0, 6.0, 9.2, 2.0, 2.5, "#5a5654", over=0, thick=.07)] + planks(((-2.3, 6.2), (-.1, 6.2)), 0, 2.2, 0, 1.95, reds, .2) + planks(((-2.3, 9.0), (-2.3, 6.2)), 0, 2.8, 0, 1.95, reds, .2)
    b += [q for t, d, w, h in ((4.6, -.5, 2.6, 2.3), (6.6, -.6, 2.8, 2.6), (8.6, -.6, 2.8, 2.3), (10.6, .6, 2.6, 2.9), (4.0, 1.4, 1.6, 2.3)) for q in clump(t, d, w, h, vine, vine2)]
    fence = ((-6.0, -4.2), (12.0, -5.6))
    b += planks(fence, 0, 18.0, .08, 1.3, ("#5a4c42", "#6f6258", "#4a3d35", "#7d7268"), .16, .05, .0, .18) + [on(fence, 0, 18.0, y, y + .08, "#4a3d35", out=-.02, near=-.07) for y in (.35, 1.0)]
    put("1216592998", "Stare szopy pod papą, ul. Robotnicza", "a huddle of old timber sheds in a yard of Leśna and Robotnicza streets: a low hipped roof of sagging tar paper over dark upright boards, a flat shed before it buried in vines, a lower one with red boards at the left, all behind a fence of weathered uneven slabs with the bark on. The right half is hidden by bushes and guessed, like the back.",
        [23.0283408, 53.8557460], 10.2, 9.4, colors(soot, tar, "#7a3f3a", "#4a423c"), b, cap=[3, 7, 5.5, 8.5], seen="the left half of the front")
    put = writer(street, "ulica Robotnicza", "2012-07")
    white, grey, joint, tin, rib, wine, bars = "#dfdeda", "#a59a94", "#8a807a", "#98a0a8", "#838b93", "#5a3a36", "#54423a"
    F, G, R = wall(6.5), wall(6.5, 4.7), side(6.5, 17.0)
    b = [across(0, 6.5, [(4.7, LOW), (17.0, LOW), (17.0, 2.55), (6.2, 3.45), (4.7, 3.35)], white)] + slope(0, 6.5, 6.2, 17.0, 3.45, 2.55, "#8a6a62", over=(.3, .3), thick=.1) + slope(0, 6.5, 4.4, 6.2, 3.3, 3.45, "#8a6a62", over=(.3, 0), thick=.1) + [slab(-.32, 6.82, 4.05, 4.4, 3.12, 3.44, wine)] + [face(R, [(4.3, 3.12), (6.2, 3.28), (17.3, 2.38), (17.3, 2.54), (6.2, 3.46), (4.3, 3.3)], wine, out=.36, near=.3)]
    b += slope(0, 6.6, 0, 4.7, 1.95, 2.75, tin, rib, over=(.25, .3), step=.28) + [slab(-.28, 6.88, -.34, -.24, 1.74, 1.86, "#5a4a42")] + [slab(t, t + .3, 0, .3, LOW, 1.85, white) for t in (.1, 2.1, 4.1, 6.2)] + logs(.6, 3.9, 1.4, 1.35, 12, ("#a8703a", "#945f30", "#b98048", "#8a5a34")) + [face(((4.4, .9), (6.4, .9)), z, c, out=.02 + .02 * i) for i, (z, c) in enumerate((([(.1, 0), (.25, 0), (1.5, 1.2), (1.35, 1.2)], "#6a5240"), ([(.7, 0), (.8, 0), (1.9, .9), (1.8, .9)], "#8a7460"), ([(1.2, 0), (1.9, 0), (1.9, .9), (1.2, .9)], "#7f8688")))]
    b += [x for s in (6.2, 7.8) for x in (*lit(R, [(s, .9, .55, 2.2, 2)], bars, glass="#4a4a48"), *(on(R, s - .45, s + .45, y, y + .04, bars, out=.09) for y in (.95, 1.37, 1.79)))] + [on(R, 11.5, 17.0, LOW, 2.5, grey, out=.015)] + blockwork(R, 11.5, 16.95, .1, 2.5, joint, .25, .5, .025) + [on(((0, 17.0), (0, 4.7)), 0, 5.5, LOW, 2.5, grey, out=.015)]
    fence = ((-3.0, -3.0), (5.6, -3.0))
    b += planks(fence, 0, 8.6, .1, 1.35, ("#4f3f38", "#43352f", "#5a4840"), .17, .03, .01) + [slab(t, t + .7, -3.35, -2.65, LOW, 1.5, "#bdbcba") for t in (-3.6, 5.6, 8.3)] + [slab(t - .1, t + .8, -3.45, -2.55, 1.5, 1.68, "#a5a4a4") for t in (-3.6, 5.6, 8.3)]
    put("1216593012", "Biała szopa z wiatą na drewno, ul. Robotnicza", "a whitewashed shed under one shallow slope edged in dark red, with two tall barred windows in its side and a tail of bare grey blocks; across its end a wide open lean-to of ribbed sheet on white posts, stacked with split wood and old gates, behind a fence of pointed pales between thick white posts. The other long side is guessed.",
        [23.0285880, 53.8560353], 6.5, 17.0, colors(white, "#8a6a62", bars, grey), b, cap=[2, 4.5, 7, 15], seen="the end, the lean-to and the right side")
    put = writer(street, "ulica Robotnicza", "2024-08")
    wood, tones, zinc, rib, white, dark = "#54433b", ("#5f4d43", "#4a3a33", "#6a574b", "#503f37", "#75614f"), "#8f98a0", "#7a838b", "#c9c6bd", "#3a3e42"
    F, R, L = wall(4.4), side(4.4, 7.4), left(7.4)
    b = pent(0, 4.4, 0, 7.4, 3.0, 2.55, wood, zinc, rib, axis="t", over=(.4, .3), step=.2) + planks(F, 0, 4.4, 0, (2.95, 2.5), tones, .2) + planks(R, 0, 7.4, 0, 2.5, tones, .2) + planks(L, 0, 7.4, 0, 2.95, tones, .2) + [pitch(-.3, 2.86, 4.7, 2.34, -.44, -.38, "#4a3a33", .16)]
    b += lit(F, [(1.78, 1.1, 1.0, 1.65, 2)], white, glass=dark, out=.06) + [on(F, 3.33, 3.53, 0, 2.05, "#a5865c", out=.08), on(F, 2.7, 3.3, .02, 1.95, "#463730", out=.06), on(F, 2.72, 2.8, .02, 2.0, "#6a574b", out=.08)] + [on(F, .2, 1.1, 2.2, 2.28, "#6a574b", out=.07)]
    b += [q for t, d, w, h in ((-.3, -.9, 2.2, 2.6), (.6, -1.3, 1.6, 1.4), (4.9, .2, 2.4, 3.0), (5.0, 2.4, 2.4, 3.2)) for q in clump(t, d, w, h, "#5f7f3c", "#4f7034")]
    put("783033359", "Szopa ze starych desek, ul. Robotnicza", "a garden shed knocked together of rough dark boards of every width under one slope of ribbed sheet, with a white two-pane window, a plank door and one post of fresh yellow timber, half lost among ash-leaved maples. The sides are guessed.",
        [23.0273102, 53.8537174], 4.4, 7.4, colors(wood, zinc, white, "#5a5048"), b, seen="the front")


def wojciech(street):
    """Rosiczkowa, Myśliwska, Staszica, Storczykowa, Turystyczna, Ukośna, Wilcza, Wiśniowa and Wojciech."""
    put = writer(street, "ulica Rosiczkowa", "2024-08")
    rose, dark, white, foot_ = "#b08a76", "#5a4a46", "#dcdeda", "#8a7468"
    F = wall(15.3)
    b = [slab(0, 15.3, 0, 9.5, LOW, 3.42, rose), sheet(-.12, 15.42, -.15, 9.65, 3.5, 3.3, dark, over=0, thick=.14), on(F, 0, 15.3, LOW, .3, foot_, out=.02)] + leaf(F, 5.5, 1.1, .1, 2.15, white, "#c5b5a8") + [on(F, 5.05, 5.15, 1.05, 1.15, "#4a4a4a", out=.08), on(F, 5.05, 5.3, 2.55, 2.8, "#c9beb0", out=.03)] + lit(F, [(8.9, .85, .85, 2.35, 1)], white, glass="#c9d0d4") + [on(F, 8.5, 9.3, .92 + .14 * k, .95 + .14 * k, "#9fa8ae", out=.09) for k in range(10)]
    b += stack(5.8, 4.0, 3.4, 6.0, "#d5d1c8", .85, .6, pattern="brick") + stack(3.0, 4.2, 3.4, 4.35, "#cfcac0", .9, .5) + [slab(4.55, 4.7, 4.0, 4.15, 3.4, 4.5, "#6a6c6e")] + clump(7.2, -.6, 2.4, .7, "#6d8a44", "#7d9a50") + gate((-4.4, -9.0), (.4, -8.4), 1.5, "#5a3a34", fill="slats", n=6) + lane((9.0, -8.6), (15.5, -8.6), "iron", "#2f2c2c", None, None, 1.5, 2.4)
    b += [q for t, d, w, h in ((13.4, -4.6, 2.0, 6.6), (15.0, -4.8, 2.1, 7.0), (-1.6, -2.6, 2.4, 4.2)) for q in cypress(t, d, w, h, ("#4a5f34", "#566c3c", "#42552e"))]
    put("1107489531", "Niski budynek z wysokim kominem, ul. Rosiczkowa 4a", "a low flat building in old-rose render at the end of a drive, with one white door, one tall narrow window closed with a blind and a broad chimney of white brick far taller than the house needs; the block of flats of the same colour stands behind it. The sides and the back are guessed.",
        [22.9702706, 53.8343158], 15.3, 9.5, colors(rose, dark, white, foot_, chimney="#d5d1c8"), b, seen="the front")
    put = writer(street, "ulica Myśliwska", "2024-09")
    grey, rust, rib, tan, white, dark, patch = "#c9c5b8", "#80503f", "#6d4234", "#c2a47c", "#dfe0dc", "#3f3c3a", "#b5ab9a"
    F, R, W = wall(11.8, 3.75), ((11.8, 3.75), (11.8, 8.2)), wall(5.0, 0, .7)
    b = pent(0, 11.8, 3.75, 8.2, 2.6, 3.7, grey, rust, rib, over=(.2, .4), step=.3) + pent(.7, 5.7, 0, 3.75, 2.2, 2.5, patch, "#7a746e", None, over=(.15, .2))
    b += lit(R, [(1.45, .82, 1.0, 2.35, 1)], white, glass="#33383a", out=.05) + [on(R, 2.6, 4.42, .05, 1.9, tan, out=.03), on(R, 1.0, 1.95, .8, .98, patch, out=.02)] + leaf(F, 10.7, .85, .05, 2.05, dark, None) + lit(F, [(8.6, 1.1, 1.0, 1.9, 2)], white) + plankdoor(W, 2.5, 2.2, .05, 1.95, ("#8a6a4a", "#7d5f42"), leaves=2) + stack(7.4, 6.2, 3.1, 4.75, "#8f8a82", .7, .6, pattern="brick")
    b += [slab(11.95, 12.45, 3.9 + .62 * k, 4.4 + .62 * k, 0, 1.0, "#2c2c2b") for k in range(2)] + clump(12.0, 4.0, .5, .35, "#b03a3a", "#5d8a3e", 2.05)
    put("1107489525", "Szopa pod rdzawą falistą blachą, ul. Myśliwska 11", "a low garden store under one long slope of rust-brown corrugated sheet that rises to the back, its grey end wall with a white window, a big patch of bare chipboard and a chimney of dark brick. Only that end shows, past the house at the corner; the rest is guessed from the height survey.",
        [23.0013266, 53.8370392], 11.8, 8.2, colors(grey, rust, white, "#a59f92", chimney="#8f8a82"), b, cap=[2, 5, 4.4, 7], seen="the right end")
    put = writer(street, "ulica Stanisława Staszica", "2024-08")
    white, dark, roof, glassy, steel = "#e9eaea", "#4a4e54", "#565b62", "#a9bcc4", "#8f969c"
    F, L, B = wall(16.45), left(6.8), ((16.45, 6.8), (0, 6.8))
    b = [slab(0, 16.45, 0, 1.6, LOW, 6.6, white), across(0, 16.45, [(1.5, LOW), (6.8, LOW), (6.8, 4.4), (1.5, 6.5)], white), slab(-.06, 16.5, -.08, 1.7, 6.6, 6.72, dark)] + slope(0, 16.45, 1.6, 6.8, 6.5, 4.4, roof, None, over=(.05, .1), thick=.1)
    for k in range(3):                                                             # three gabled dormers over the balconies at the back
        t = 2.75 + 5.5 * k
        b += [body([(t - 1.9, 4.2), (t + 1.9, 4.2), (t + 1.9, 5.5), (t, 6.5), (t - 1.9, 5.5)], 1.7, 6.5, white), pitch(t - 2.2, 5.4, t, 6.55, 1.7, 6.9, roof, .12), pitch(t, 6.55, t + 2.2, 5.4, 1.7, 6.9, roof, .12)]
        b += lit(((16.45, 6.5), (0, 6.5)), [(16.45 - t, 2.3, 4.45, 5.6, 2)], dark, glass="#5a666c", out=.05) + lit(B, [(16.45 - t, 2.2, .4, 2.4, 2)], dark) + [slab(t - 2.2, t + 2.2, 6.8, 8.0, 2.75, 2.95, white), on(((t + 2.2, 8.0), (t - 2.2, 8.0)), 0, 4.4, 3.0, 3.95, glassy, out=.02)]
    b += [slab(t, t + .16, 1.0, 1.16, 6.72, 7.1, dark) for t in (4.0, 6.2, 6.7, 10.6, 11.1, 14.6)] + [slab(t - .05, t + .21, .95, 1.21, 7.1, 7.18, dark) for t in (4.0, 6.2, 6.7, 10.6, 11.1, 14.6)] + [slab(-2.6, 0, .4, 1.8, 1.05, 1.25, "#d5d6d6")]
    b += [slab(-1.6, -.1, 1.8 + .32 * k, 2.12 + .32 * k, 1.25 + .2 * k - .25, 1.25 + .2 * k, "#8f9296") for k in range(14)] + [face(((-1.62, 6.3), (-1.62, 1.8)), [(0, 4.05), (4.5, 1.35), (4.5, 2.35), (0, 5.05)], glassy, out=.02), on(((-2.6, .4), (0, .4)), 0, 2.6, 1.25, 2.2, glassy, out=.02)]
    b += thujas((1.4, -1.6), (16.4, -1.4), 17, 1.25, 2.9, ("#3f6a30", "#4a7838", "#376028")) + net((-1.0, -3.4), (17.0, -3.2), "#3a7a5a", high=1.4, gap=2.5)
    put("1106005678", "Wysoka biała ściana na granicy działki, ul. Staszica", "the back wing of a new apartment house, which turns to Staszica street nothing but a tall blank white wall with a row of small vents on top and thujas at its foot; at its left end steps with a glass rail climb to a terrace. On the other side, seen from Nadrzeczna only in part, dormers with glazed balconies look to the yard; their number is read from the height survey.",
        [22.9715219, 53.8549301], 16.5, 6.8, colors(white, roof, dark, steel), b, seen="the front, the left end and a glimpse of the back")
    chalk, rough, brown, slate, joint, tar, frame, pale = "#cfc8c0", "#77706a", "#94877a", "#80848a", "#6d6a66", "#5a4d44", "#7a746c", "#d5d2ca"
    F, R, L = wall(5.0), side(5.0, 12.4), left(12.4)
    b = pent(0, 5.0, 0, 9.1, 2.95, 3.8, brown, tar, axis="t", over=(.25, .3), thick=.09) + pent(0, 5.0, 9.1, 12.4, 2.4, 2.75, brown, tar, axis="t", over=(.1, .2), thick=.08) + [face(F, [(0, LOW), (5.0, LOW), (5.0, 3.78), (0, 2.93)], chalk, out=.02), on(L, 3.3, 12.4, LOW, 2.9, rough, out=.02), slab(-.05, .3, -.06, .2, LOW, 2.95, "#c2bab0")]
    b += lit(F, [(2.2, .75, .85, 2.35, 2)], frame, glass="#5a5f60", sill=frame) + [on(R, 0, 9.1, 2.35, 3.5, slate, out=.012), on(R, 0, 9.1, 3.5, 3.76, pale, out=.014)] + blockwork(R, .02, 9.05, .1, 3.72, joint, .24, .5, .03) + slits(R, [(.35, 2.9), (4.6, 2.95)], .25, .22, "#4a2f28") + lit(L, [(12.4 - 2.6, .9, 1.55, 2.5, 2)], "#6a4a3a", glass="#3a3634") + stack(2.6, 6.2, 3.3, 3.95, "#8f5a48", .6, .5, pattern="brick")
    b += [q for t, d, w, h in ((5.9, 2.2, 1.9, 2.1), (6.4, 4.0, 2.2, 1.9), (-1.0, 1.4, 1.8, 1.6), (-1.1, 3.2, 2.0, 2.0), (-1.0, 5.4, 2.0, 2.2), (.4, -.4, .8, 1.3)) for q in clump(t, d, w, h, "#4f7a34", "#6d943f")]
    put("1106005697", "Szopa na skarpie, ul. Staszica 46", "a store perched on a bank above the bend of the street under one slope of old tar paper: a whitish plastered end with one tall window, the right flank laid in brown blocks below, slate-grey ones above and a last course of white, the left one of dark rough render with a small boarded window. Vines climb both sides; the low part at the back is guessed.",
        [22.9706492, 53.8556495], 5.0, 12.4, colors(brown, tar, frame, rough), b, seen="the front and both sides")
    put = writer(street, "ulica Storczykowa", "2024-09")
    chalk, joint, wine, red, white, roof, foot_ = "#d8d5ce", "#bdb9b0", "#5a4640", "#7a3f34", "#dfe0de", "#6f6058", "#aaa297"
    F, R, B, L = wall(11.05), side(11.05, 6.0), ((11.05, 6.0), (0, 6.0)), left(6.0)
    b = [across(0, 11.05, [(0, LOW), (6.0, LOW), (6.0, 6.45), (0, 7.2)], chalk, pattern="brick")] + slope(0, 11.05, 0, 6.0, 7.2, 6.45, roof, over=(.2, .3), thick=.12) + [on(q, 0, n, LOW, .95, foot_, out=.03) for q, n in ((F, 11.05), (R, 6.0), (L, 6.0))] + [on(F, 0, 11.05, y, y + .025, joint, out=.02) for y in (2.0, 3.0, 4.0, 5.0, 6.0)]
    b += lit(F, [(5.8, .95, 1.9, 3.05, 2)], red, out=.05) + lit(R, [(2.3, 1.15, 4.35, 5.6, 2), (.75, .4, 4.45, 5.55, 1), (2.45, 1.0, 1.85, 3.1, 2)], wine, out=.05) + lit(B, [(1.35, 1.2, 4.2, 5.45, 2), (9.1, 1.4, 4.2, 5.45, 2)], white, out=.05) + roller(B, 9.0, 2.5, .1, 2.15, "#5a302c", "#47251f", step=.3) + lit(B, [(3.4, 1.2, 1.2, 2.4, 2)], white)
    b += stack(3.4, 3.6, 6.6, 7.6, "#9a8f86", .55, .5) + stack(7.2, 3.6, 6.6, 7.7, "#9a8f86", .55, .5) + [slab(7.9, 7.96, 3.2, 3.26, 6.6, 8.9, "#7f8486"), slab(7.5, 8.4, 3.2, 3.26, 8.5, 8.54, "#7f8486")] + lane((-.4, -.1), (-2.4, -.1), "lattice", "#7a5a48", None, None, 1.9, 2.0) + gate((11.2, -.3), (12.9, -.2), 1.3, "#a59d90", n=8) + clump(12.6, 1.0, 2.0, 2.3, "#6a8a44", "#a08a44")
    put("1107489490", "Biały dom z cegły na podwórzu, ul. Storczykowa", "a plain house of two storeys in white silicate brick under one shallow slope, almost blank to the south but for a single small red-framed window over a tall rendered foot; windows in dark frames on the east end, and on the yard side, seen from Chreptowicza, two white windows upstairs and a maroon garage door. The west end is guessed.",
        [22.9733179, 53.8364245], 11.1, 6.0, colors(chalk, roof, wine, foot_, chimney="#9a8f86"), b, seen="the front, the right end and the upper part of the back")
    put = writer(street, "ulica Turystyczna", "2024-08")
    cream, wine, rib, mesh, dark, post = "#d8d0c0", "#6f4642", "#5f3a37", "#6a3a3a", "#4a4442", "#5a3230"
    F, R, L = wall(6.1), side(6.1, 5.5), left(5.5)
    b = [slab(0, 6.1, 0, 5.5, LOW, 3.45, cream), slab(-.06, 6.16, -.06, 5.56, 3.45, 3.53, "#8a7f74")] + slope(-2.4, 6.2, -1.4, 0, 2.3, 2.68, wine, rib, over=(.15, .1), step=.28, thick=.06) + slope(-2.4, 0, 0, 2.6, 2.68, 2.4, wine, rib, over=(.15, 0), step=.28, thick=.06) + [slab(t, t + .07, -1.4, -1.33, 0, 2.3, post) for t in (-2.4, -1.0, .4, 1.9, 4.6, 6.1)]
    b += lit(F, [(1.8, 1.85, .9, 2.25, 3)], dark, glass="#59615f") + leaf(F, 4.2, .85, .1, 2.15, "#6a4a3c", "#8a7f74", ((.2, .8, .5, .9),)) + stack(4.0, 3.0, 3.5, 3.85, "#8f857c", .55, .5) + [slab(5.6, 5.68, -.12, -.04, 2.6, 5.2, "#6a4a48"), slab(5.25, 6.05, -.12, -.06, 4.0, 4.06, "#6a4a48")] + lit(R, [(3.0, 1.2, 1.2, 2.2, 2)], dark)
    fence = ((-3.4, -3.2), (7.2, -3.2))
    b += net((0, -3.2), (4.4, -3.2), mesh, high=1.9, gap=2.2) + gate((-2.1, -3.2), (-.1, -3.2), 1.9, mesh, n=13) + [on(((4.4, -3.2), (12.0, -3.2)), 0, 7.6, 0, 1.75, "#3f5a30", out=.1, near=-.1)] + [q for k in range(9) for q in clump(4.8 + .9 * k, -3.2, 1.3, 2.0, "#3f6a30", "#4b783a")]
    put("482064585", "Dawna portiernia przy placu autobusów, ul. Turystyczna", "the porter's lodge of an old works yard: a cream box with a high parapet, a barred three-part window and a half-glazed door under a long lean-to of wine-red sheet that runs past its left end over the gate; before it a red wire fence and a wall of ivy. The banner and the house number are left out, the back is guessed.",
        [23.0338574, 53.8513430], 6.1, 5.5, colors(cream, wine, dark, "#a59a8c"), b, seen="the front")
    put = writer(street, "ulica Ukośna", "2012-07")
    siding, line_, wine, wave, brown, white, brick, red = "#c9c6bb", "#aaa79c", "#6f3a38", "#613030", "#5a3a32", "#e6e8e8", "#7a4a40", "#6a302e"
    F, R, L, P = wall(5.8), side(5.8, 6.4), left(6.4), ((8.1, 4.1), (8.1, 6.3))
    b = gabled(0, 5.8, 0, 6.4, 2.75, 5.2, siding, wine, wave, axis="t", over=(.3, .35), step=.3) + [on(q, 0, n, .15 + .16 * k, .175 + .16 * k, line_, out=.015) for q, n in ((F, 5.8), (R, 6.4), (L, 6.4)) for k in range(16)] + [on(F, u, 5.8 - u, y, y + .025, line_, out=.015) for k in range(14) for y in [2.85 + .16 * k] for u in [(y - 2.75) * 1.18 + .05]] + [on(F, 0, 5.8, 2.68, 2.76, "#b5b2a6", out=.03)]
    b += lit(L, [(5.0, .8, .75, 2.2, 1)], brown, glass="#59615f") + stack(2.9, 4.4, 4.9, 6.1, brick, .65, .5, pattern="brick") + pipes([(-.25, -.12)], 2.6, brown, .08) + [slab(-.38, -.3, -.42, -.34, 0, 6.6, "#8a6a5a")]
    b += [body([(5.8, LOW), (8.1, LOW), (8.1, 2.2), (5.8, 2.2)], 4.1, 6.3, white), across(5.6, 8.35, [(4.0, 2.15), (6.4, 2.15), (5.2, 2.75)], white), sheet(5.4, 8.45, 3.8, 5.2, 2.1, 2.8, wine, over=0, thick=.07), sheet(5.4, 8.45, 5.2, 6.6, 2.8, 2.1, wine, over=0, thick=.07)] + lit(P, [(1.1, 1.75, .85, 1.75, 3), (1.1, 1.75, 1.82, 2.1, 5)], white, glass="#6f7c80", out=.05) + leaf(R, 3.2, .85, .1, 2.1, red, "#8a5a50", ((.2, .8, .62, .9),))
    b += [q for k in range(60) for a in [-3.4 + .2 * k] for q in [slab(10.2, 10.23, a, a + .13, .06, 1.1, red)]] + [slab(10.12, 10.2, -3.4, 8.6, y, y + .07, red) for y in (.3, .85)] + [q for t, d, w, h in ((8.0, 1.6, 2.6, 2.6), (7.2, 3.0, 1.6, 1.9), (1.0, -1.4, 2.2, 1.6), (4.0, -1.5, 2.4, 1.8)) for q in clump(t, d, w, h, "#7f9a34", "#94a83c")]
    put("247159927", "Domek z białą sienią, ul. Ukośna 6", "a tiny old house whose timber walls were clad in cream siding, under a steep maroon roof out of all proportion to it, with one window in the shaded side, a dark brick chimney and at its far corner a glazed white porch with a little gable of its own, behind a red picket fence. The back is guessed; seen here as it was in July 2012.",
        [22.9728358, 53.8519031], 5.8, 6.0, colors(siding, wine, white, "#a5a196", chimney=brick), b, seen="the front gable and both sides")
    put = writer(street, "ulica Wilcza", "2024-09")
    wood, tones, zinc, rib, post, white, fence_, light = "#7f7468", ("#8a7f72", "#746a5e", "#978c7e", "#6d6358", "#82776a"), "#b0b6ba", "#9aa1a6", "#7a5f48", "#dcdcd6", "#5f676d", "#c2955a"
    L, R, B = ((.8, 5.0), (.8, 0)), side(6.9, 5.0), ((6.9, 5.0), (.8, 5.0))
    b = slope(.8, 6.9, 0, 5.0, 2.45, 3.3, zinc, rib, over=(.4, .45), step=.2, thick=.06) + [across(.8, .9, [(1.3, LOW), (5.0, LOW), (5.0, 3.28), (1.3, 2.68)], wood), across(6.8, 6.9, [(0, LOW), (5.0, LOW), (5.0, 3.28), (0, 2.45)], wood), slab(.8, 6.9, 4.9, 5.0, LOW, 3.28, wood)]
    b += planks(L, 0, 3.7, 0, (3.25, 2.65), tones, .22) + planks(R, 0, 5.0, 0, (2.42, 3.25), tones, .22) + planks(B, 0, 6.1, 0, 3.2, tones, .25) + [slab(t, t + .16, 0, .16, 0, 2.45, post) for t in (.8, 2.8, 4.8, 6.74)] + [on(((.8, .08), (6.9, .08)), 0, 6.1, 2.25, 2.43, post, out=.08), face(((.8, .1), (6.9, .1)), [(.1, 1.7), (.22, 1.7), (.75, 2.3), (.6, 2.3)], post, out=.04), face(((.8, .1), (6.9, .1)), [(5.9, 1.7), (6.02, 1.7), (5.45, 2.3), (5.32, 2.3)], post, out=.04)]
    b += lit(L, [(.95, .75, .75, 1.95, 1)], white, out=.06) + [on(L, 1.9, 2.8, .05, 1.95, "#6a6055", out=.06), on(L, 1.95, 2.75, 1.5, 1.58, "#5a5048", out=.09), on(L, 3.72, 4.95, 0, .02, wood, out=.02)] + [slab(2.2, 4.6, 3.2, 4.7, 0, 1.25, light, pattern="timber")] + [face(((4.7, 1.2), (6.7, 1.2)), z, c, out=.03 + .03 * i) for i, (z, c) in enumerate((([(.1, 0), (.35, 0), (.8, 2.1), (.55, 2.1)], "#a5865c"), ([(.5, 0), (.7, 0), (1.1, 2.2), (.95, 2.2)], "#8a7a68"), ([(1.0, 0), (1.9, 0), (1.9, 1.4), (1.0, 1.4)], "#746a5e")))]
    b += [face(R, z, c, out=.1 + .04 * i, near=.06) for i, (z, c) in enumerate((([(2.6, 0), (2.8, 0), (3.6, 2.5), (3.4, 2.5)], "#8f8478"), ([(3.0, 0), (3.15, 0), (4.2, 2.4), (4.05, 2.4)], "#a59a8c"), ([(3.6, 0), (3.72, 0), (4.6, 2.2), (4.48, 2.2)], "#6a6055")))] + [slab(7.4, 7.8, .6 + .5 * k, .95 + .5 * k, 0, .8, "#8a5a44") for k in range(3)]
    b += lane((-.9, -2.3), (12.5, -2.3), "pales", fence_, None, ("#9a9a98", .12), 1.4, 2.5) + [slab(7.7, 9.3, 3.0, 4.4, 0, 1.3, light, pattern="timber")]
    put("377721019", "Otwarta szopa na deski, ul. Wilcza", "an open-fronted shed knocked together of silvery rough boards under one slope of corrugated sheet, its posts braced with short struts: stacks of sawn wood, old doors and planks fill it, a white salvaged window and a plank shutter sit in the left end, and ladders lean on the right. Before it runs a fence of graphite pales. The back is guessed.",
        [22.9665997, 53.8424649], 6.6, 5.0, colors(wood, zinc, white, "#8a857c"), b, cap=[3, 5, 2, 4], seen="the front and both ends")
    put = writer(street, "ulica Wiśniowa", "2024-08")
    brown, tones, zinc, rib, dark, old, olds, red = "#5a3530", ("#5f3833", "#522f2a", "#6a403a", "#573330"), "#a5adb0", "#8f979b", "#3f2826", "#6a625c", ("#6f655c", "#5f564e", "#7a7066"), "#7a3f36"
    F, L, R = wall(9.4), left(3.6), side(9.4, 3.6)
    b = [slab(0, 9.4, 0, 3.6, LOW, 2.7, brown), tent([(-.35, -.35), (9.75, -.35), (9.75, 3.95), (-.35, 3.95)], [(1.8, 1.8), (7.6, 1.8)], 2.66, 3.62, zinc, under=dark)] + planks(F, 0, 9.4, .1, 2.65, tones, .14) + planks(L, 0, 3.6, .1, 2.65, tones, .14) + planks(R, 0, 3.6, .1, 2.65, tones, .14) + [on(((-.37, -.36), (9.77, -.36)), 0, 10.14, 2.58, 2.68, dark, out=.02)]
    b += [q for t, s, z in [(-.35 + .3 * k, -.33, 1.75) for k in range(1, 34)] for f in [min(1, (t + .35) / 2.15, (9.75 - t) / 2.15)] for q in [sheet(t - .02, t + .02, s, s + (z - s) * f, 2.71, 2.71 + .97 * f, rib, over=0, thick=.03)]] + lit(L, [(2.0, .8, 1.0, 1.9, 2)], "#8a5a4a")
    b += pent(9.4, 12.3, .1, 2.1, 1.75, 2.35, old, "#5a5654", over=(.15, .3)) + planks(wall(2.9, .1, 9.4), 0, 2.9, 0, 1.7, olds, .17) + planks(((12.3, .1), (12.3, 2.1)), 0, 2.0, 0, (1.72, 2.3), olds, .17)
    b += lane((-.6, -1.7), (12.2, -1.7), "iron", red, None, ("#9a8f86", .15), 1.35, 2.3) + gate((-4.6, -1.7), (-.8, -1.7), 1.6, "#8a5a50", n=26) + [on(((-4.6, -1.62), (-.8, -1.62)), .06, 3.74, .15, 1.5, "#a89a8e", out=0, near=-.02)] + [q for t, w, h in ((.5, 1.5, 2.7), (2.7, 1.7, 3.0), (3.9, 1.4, 2.8)) for q in cypress(t, -.9, w, h, ("#3f5f34", "#4b6d3c", "#38552e"))] + [q for k in range(4) for q in clump(13.4 + 1.1 * k, -1.3, 1.5, 1.2, "#4a6a34", "#587a3e")]
    put("1106005661", "Brązowa szopa przy chodniku, ul. Wiśniowa 23", "a long timber shed right behind the pavement, boarded upright in dark red-brown under a hipped roof of pale corrugated sheet, with a second, lower shed of bare grey boards leaning on its right end; thujas and a red iron fence before it. The window at the left end is seen through a bush, the back is guessed.",
        [22.9630712, 53.8487307], 12.3, 3.6, colors(brown, zinc, red, "#7a706a"), b, seen="the front and both ends")
    put = writer(street, "ulica Wojciech", "2013-05")
    chalk, zinc, rib, red, brown, grey, greys, plum = "#c9c0b4", "#b9bec2", "#a2a8ad", "#7a3a38", "#4f3f38", "#7a7068", ("#857a70", "#6d645c", "#91867b"), "#8f5a5e"
    F, L, R = wall(12.0), left(4.0), side(12.0, 4.0)
    b = gabled(0, 12.0, 0, 4.0, 2.75, 4.85, chalk, zinc, rib, over=(.25, .4), step=.26, pattern="brick") + [face(q, [(a, y), (z, y), (z, y + .1), (a, y + .1)], c, out=.03) for q in (L, R) for a, z, y, c in ((1.5, 2.5, 4.05, "#d8d0c4"),)]
    b += lit(F, [(1.45, .8, 1.9, 2.5, 1), (4.0, .8, 1.9, 2.5, 1), (6.4, 1.1, 1.2, 2.45, 2)], brown, glass="#4a4f50") + lit(L, [(2.0, .95, 3.0, 3.75, 1)], brown, glass="#4a4f50") + lit(R, [(2.0, .95, 3.0, 3.75, 1)], brown, glass="#4a4f50") + [on(F, 3.0, 12.0, 0, .3, "#a59a8c", out=.03)]
    b += stack(8.8, 1.1, 3.7, 4.55, red, .5, .5, cap=red) + [slab(8.66, 8.94, .96, 1.24, 4.6, 5.8, red)] + pent(-2.4, 0, .2, 3.4, 2.45, 2.7, grey, "#6f6a66", over=(.1, .2)) + planks(wall(2.4, .2, -2.4), 0, 2.4, 0, 2.4, greys, .18) + planks(((-2.4, 3.4), (-2.4, .2)), 0, 3.2, 0, 2.45, greys, .18)
    b += pent(-6.6, -2.7, -3.2, 0, 1.95, 2.35, "#6a4a48", plum, "#7d4c50", over=(.2, .25), step=.35) + planks(wall(3.9, -3.2, -6.6), 0, 3.9, 0, 1.9, ("#6f4e4b", "#5f423f", "#7a5753"), .18) + planks(((-2.7, -3.2), (-2.7, 0)), 0, 3.2, 0, (1.9, 2.3), ("#6f4e4b", "#5f423f", "#7a5753"), .18) + [on(((.4, -.4), (7.4, -.6)), .28 * k, .28 * k + .2, .2, 1.3, greys[k % 3], out=.02) for k in range(25)]
    b += pent(12.6, 15.6, -1.6, 1.8, 2.1, 2.6, "#5f463c", "#8fb8b8", "#dfe6e6", over=(.2, .25), step=.5) + planks(wall(3.0, -1.6, 12.6), 0, 3.0, 0, 2.05, ("#654a40", "#563e35", "#735548"), .2) + net((-7.0, -3.75), (12.0, -3.55), "#7f8a84", high=1.25, gap=3.0) + [q for t, d, w, h in ((2.0, -2.6, 2.2, 1.6), (5.4, -2.8, 2.4, 1.7), (9.6, -2.2, 2.6, 2.2)) for q in clump(t, d, w, h, "#6d8a44", "#7d9a50")]
    put("1104997333", "Budynek gospodarczy z czerwonym kominkiem, Wojciech 3", "a small farm building of white silicate brick by the lake road under a steep roof of bright ribbed sheet, with a small dark window in each gable, three more along the yard and a red pot-bellied chimney; around it stand sheds of grey, plum and brown boards. The far side is guessed; seen here as it was in May 2013.",
        [23.0723676, 53.8644676], 12.0, 4.0, colors(chalk, zinc, brown, "#a59a8c", chimney=red), b, seen="the front and both gables")


def bay(line, s, w, high, stiff, glassy, dark):
    """One stall of an open car wash: a frosted partition with its rail and the box of the washing lance."""
    return [on(line, s - w / 2, s + w / 2, .25, high, glassy, out=.03, near=-.03), on(line, s - w / 2, s + w / 2, high, high + .06, stiff, out=.045, near=-.045), on(line, s - w / 2, s + w / 2, .18, .25, stiff, out=.045, near=-.045), on(line, s - w / 2 + .1, s - w / 2 + .45, .9, 1.9, dark, out=.12, near=-.12)]


def zarzecze(street):
    """Wspólna, Wypoczynkowa, Zacisze, Zakątek, Zarzecze, Łazienna, Śluzowa, Śródmieście, Wierzbna, Arnikowa and Wojska Polskiego."""
    put = writer(street, "ulica Wspólna", "2024-08")
    brick, joint, zinc, grey, shade, tar, fence_ = "#b0604a", "#c9a08c", "#b5b8ba", "#a9a59a", "#8f8b81", "#7f7a76", "#a39d90"
    F, G, R = wall(4.1), wall(5.7, 1.35, 4.1), ((9.8, 1.35), (9.8, 5.5))
    b = pent(0, 4.1, 0, 5.5, 2.25, 2.5, brick, tar, axis="t", over=(.08, .1), thick=.08, pattern="brick") + [pitch(-.1, 2.2, 4.2, 2.48, -.14, -.05, zinc, .16)] + [slab(4.1, 9.8, 1.35, 5.5, LOW, 2.55, grey), slab(4.0, 9.92, 1.22, 5.62, 2.55, 2.68, "#8a857c")]
    for q, n in ((G, 5.7), (R, 4.15)):                                               # blocks cast with a raised lozenge, a course of rings on top
        m = round(n / .48)
        b += joints(q, 0, n, [.1 + .3 * k for k in range(9)], shade, .02, .025) + [on(q, n * k / m, n * k / m + .025, 0, 2.55, shade, out=.018) for k in range(1, m)] + [face(q, [(c - .16, y), (c, y - .08), (c + .16, y), (c, y + .08)], "#b9b5aa", out=.045) for k in range(m) for j in range(7) for c, y in [(n * (k + .5) / m, .27 + .3 * j)]]
    b += [on(G, s - .11, s + .11, y, y + h, "#d8d6d0", out=.05) for s, y, h in ((2.95, 1.25, .42), (4.7, 1.3, .42), (4.7, .58, .26))] + [on(G, s - .05, s + .05, y + .06, y + h - .06, "#4a4844", out=.07) for s, y, h in ((2.95, 1.25, .42), (4.7, 1.3, .42), (4.7, .58, .26))]
    line = ((-1.0, -2.1), (12.2, -2.1))
    b += [on(line, 0, 13.2, y, y + .1, fence_, out=.04, near=-.04) for y in (.05, 1.05)] + [on(line, 2.2 * k - .08, 2.2 * k + .08, -.2, 1.28, fence_, out=.09, near=-.09) for k in range(7)] + [on(line, .13 + .19 * k, .13 + .19 * k + .09, .15, 1.1, fence_, out=.03, near=-.03) for k in range(68)] + clump(4.6, -.7, 1.9, 2.9, "#5f7f3a", "#7a8a3a") + clump(1.6, -.3, .8, 1.6, "#5f7f3a", "#8a7a3a")
    b += [on(((9.9, 1.6), (13.0, 1.6)), .15 * k, .15 * k + .11, .1, 1.7, "#dfe2e2", out=.02) for k in range(20)]
    put("1107489855", "Szopa z cegły i ozdobnych pustaków, ul. Wspólna 9", "a low flat outbuilding of two halves: the left one of bare orange-red brick under a tin edge that climbs to the right, the right one set back and laid in grey concrete blocks cast with a raised pattern, with small vents; before it a fence of cast concrete pickets. The back is guessed.",
        [22.9785418, 53.8288821], 9.8, 5.5, colors(grey, tar, "#8a5a4a", shade), b, seen="the front")
    put = writer(street, "ulica Wypoczynkowa", "2023-10")
    cream, tile, wave, brown, pale = "#cfc8b4", "#9a5540", "#84452f", "#5a3f38", "#d5d6d0"
    F, R, L, B = wall(5.4), side(5.4, 6.4), left(6.4), ((5.4, 6.4), (0, 6.4))
    b = [slab(0, 5.4, 0, 6.4, LOW, 2.55, cream), tent([(-.5, -.5), (5.9, -.5), (5.9, 6.9), (-.5, 6.9)], [(2.7, 3.1), (2.7, 3.3)], 2.5, 4.95, tile, under=brown)] + [on(q, -.5, n + .5, 2.36, 2.52, brown, out=.52, near=.44) for q, n in ((F, 5.4), (R, 6.4), (L, 6.4), (B, 5.4))]
    b += [q for k in range(1, 12) for f in [k / 12] for x, y in [(3.2 * (1 - f), 2.5 + 2.45 * f + .05)] for q in (on(F, 2.7 - x, 2.7 + x, y, y + .04, wave, out=.5 - 3.6 * f + .04, near=.5 - 3.6 * f - .02), on(R, 3.2 - 3.7 * (1 - f), 3.2 + 3.7 * (1 - f), y, y + .04, wave, out=.5 - 3.2 * f + .04, near=.5 - 3.2 * f - .02))] + lit(F, [(3.4, .78, 1.0, 2.05, 1)], pale, glass="#6f8478") + lit(R, [(1.25, .72, 1.0, 2.05, 1)], pale, glass="#6f8478") + lit(L, [(3.2, .75, 1.0, 2.05, 1)], pale) + leaf(B, 2.7, .95, .1, 2.1, brown, None)
    b += pipes([(5.55, -.4), (-.2, -.4)], 2.4, brown, .1) + net((6.6, -1.2), (8.4, 9.0), "#4a544e", high=1.25, gap=2.4)
    put("1085122146", "Domek pod piramidą z dachówki, ul. Wypoczynkowa", "a small square service building of cream render under a steep four-sided roof of weathered red tiles that comes to a point, with one little window in each side seen and brown gutters all round; a cabin of cream sheet stands behind it. The door and the two far sides are guessed.",
        [23.0356210, 53.8577061], 5.4, 6.4, colors(cream, tile, pale, "#a59f8f"), b, seen="the front and the right side")
    put = writer(street, "ulica Zacisze", "2024-08")
    wood, tones, tar, patches, vine, vine2 = "#54392f", ("#5f4136", "#4a3129", "#6d4c3f", "#553a30", "#7a5848"), "#565352", ("#74716e", "#454342", "#8f8c88", "#63605e"), "#5f8a34", "#749f40"
    F, R, L = wall(8.4), side(8.4, 4.3), left(4.3)
    b = pent(0, 8.4, 0, 4.3, 2.25, 3.35, wood, tar, over=(.35, .35), thick=.07) + planks(F, 0, 8.4, 0, 2.2, tones, .2) + planks(R, 0, 4.3, 0, (2.2, 3.25), tones, .2) + planks(L, 0, 4.3, 0, (3.25, 2.2), tones, .2) + [on(F, 3.55, 3.82, .95, 1.2, "#1f1b1a", out=.06)]
    b += [sheet(a, z, u, v, 2.25 + .256 * u + .09, 2.25 + .256 * v + .09, patches[k % 4], over=0, thick=.025) for k, (a, z, u, v) in enumerate(((-.2, 1.9, .2, 1.2), (2.1, 4.0, -.3, .8), (4.3, 6.4, .3, 1.5), (6.6, 8.6, -.3, .7), (.6, 2.8, 1.5, 2.6), (3.1, 5.0, 1.7, 2.9), (5.4, 7.3, 1.9, 3.1), (7.5, 8.7, 1.2, 2.4), (1.4, 3.4, 3.0, 4.3), (4.4, 6.0, 3.2, 4.4)))]
    b += [q for t, w, h in ((1.0, 1.9, 1.9), (2.6, 1.7, 1.6), (5.6, 1.8, 2.1), (6.8, 1.5, 1.5)) for q in clump(t, -.4, w, h, vine, vine2)] + [q for k in range(7) for q in clump(-.2 + 1.5 * k, -2.0 - .3 * (k % 2), 2.2, 1.0, vine, vine2)]
    put("405416266", "Szopa pod łataną papą, ul. Zacisze", "an old shed of upright reddish-brown boards, every one of another shade, under a sagging roof of tar paper patched over and over; one small hole for a cat in the wall, vines climbing to the eave. The ends and the back are hidden by bushes and guessed.",
        [22.9920961, 53.8492353], 8.4, 4.3, colors(wood, tar, "#7a5848", "#5a4a40"), b, seen="the front")
    put = writer(street, "ulica Zakątek", "2012-07")
    white, joint, slag, slagj, tar, wood, woods, rusty = "#cbc6bd", "#a59f95", "#7d7870", "#635f58", "#8a857f", "#6f655a", ("#7a7065", "#665c52", "#877c70"), "#8a5a3c"
    F, L, R = wall(5.0), ((0, 9.9), (0, 0)), side(5.0, 9.9)
    b = pent(0, 5.0, 0, 6.1, 4.35, 3.7, slag, tar, "#77726c", axis="t", over=(.1, .35), step=.18, thick=.05) + pent(0, 5.0, 6.1, 9.9, 3.05, 2.5, white, tar, "#77726c", axis="t", over=(.1, .3), step=.18, thick=.05) + [on(q, a, z, LOW, 2.35, white, out=.015) for q, a, z in ((F, 0, 5.0), (L, 3.8, 9.9), (R, 0, 6.1))]
    b += [x for q, a, z in ((F, 0, 5.0), (L, 3.8, 9.85), (R, 0, 6.1)) for x in blockwork(q, a + .02, z - .02, .05, 2.35, joint, .23, .4, .03)] + [x for q, a, z, y in ((F, 0, 5.0, 3.65), (L, 3.8, 9.85, 4.3), (R, 0, 6.1, 3.65)) for x in blockwork(q, a + .02, z - .02, 2.37, y, slagj, .26, .55, .02)] + [on(L, 3.85, 5.9, 4.0, 4.3, rusty, out=.05)]
    b += [on(F, 1.1, 1.55, 3.3, 3.7, "#4a352c", out=.03), on(F, 1.2, 1.45, 3.38, 3.62, "#25201d", out=.05)] + plankdoor(R, 2.05, .95, .05, 1.95, woods, braces="#5a5048") + [face(R, [(1.65, .35), (1.8, .35), (2.5, 1.6), (2.35, 1.6)], "#5a5048", out=.1)] + plankdoor(R, 4.55, .9, .05, 1.95, woods) + plankdoor(R, 7.95, 2.8, .05, 1.95, woods, leaves=2, braces="#5a5048")
    b += [on(R, 1.22, 2.2, 2.5, 3.4, "#2c2a29", out=.03), on(R, 1.22, 2.2, 2.5, 2.85, "#7a9a94", out=.045), on(R, 4.0, 5.05, 2.5, 3.4, "#2c2a29", out=.03), on(R, 4.0, 5.05, 2.95, 3.4, "#6a5248", out=.05)] + [on(R, a, a + .05, 2.5, 3.4, "#8a5a44", out=.06) for a in (1.2, 1.7, 2.17)] + [slab(-1.3, -.1, 1.2, 5.6, 0, .9, "#b5a088")]
    b += [face(((-1.7, 6.4), (-1.7, .2)), [(2.05 * k, .1), (2.05 * k + 2.0, .1), (2.05 * k + 2.0, 1.2), (2.05 * k + 1.5, 1.5), (2.05 * k + 1.0, 1.6), (2.05 * k + .5, 1.5), (2.05 * k, 1.2)], "#7a4a34", out=.03, near=-.03, pattern="timber") for k in range(3)] + lane((5.2, -.6), (11.0, -.6), "iron", "#5a3f38", None, None, 1.1, 2.2)
    put("1126997520", "Chlewik ze strychem, ul. Zakątek", "a farm building of white blocks below and slag ones above, under one slope of corrugated sheet: to the lane a blank end with a single tiny hatch, along the yard two plank doors, the broken windows of a hayloft over them, and at the far end a lower garage with a pair of weathered gates. Arched panels of brown lattice stand on the other side. The back is guessed; seen here as it was in July 2012.",
        [22.9722644, 53.8500882], 5.0, 9.9, colors(slag, tar, "#7a7065", joint), b, cap=[1.5, 3.5, 2, 5], seen="the end wall and both long sides")
    put = writer(street, "ulica Zarzecze", "2024-09")
    white, lid, vent, brown, slat, brick, dark = "#dadcdc", "#9a9ea2", "#4a4d4e", "#6a3a34", "#8a5a3e", "#b5604a", "#6a4a40"
    F, L, R, B = wall(5.5), left(6.7), side(5.5, 6.7), ((5.5, 6.7), (0, 6.7))
    b = [body([(0, LOW), (5.5, LOW), (5.5, 3.4), (2.75, 3.55), (0, 3.4)], 0, 6.7, white), pitch(-.4, 3.38, 2.75, 3.6, -.35, 7.05, lid, .12), pitch(2.75, 3.6, 5.9, 3.38, -.35, 7.05, lid, .12)] + [on(q, s - .5, s + .5, 3.02, 3.28, vent, out=.03) for q, places in ((F, (.75, 2.1, 3.4, 4.75)), (R, (.75, 2.05, 3.4, 4.75, 5.95)), (L, (.75, 2.05, 3.4, 4.75, 5.95)), (B, (.75, 2.1, 3.4, 4.75))) for s in places]
    b += [q for s in (.85, 3.0, 4.55) for q in leaf(F, s, 1.0, .1, 2.45, brown, "#c9caca")] + leaf(R, 6.0, 1.0, .1, 2.45, brown, "#c9caca") + [on(F, s - .15, s + .15, 1.5, 1.85, "#e2e0d0", out=.08) for s in (.85, 3.0, 4.55)]
    b += [slab(1.6, 3.2, -3.6, -1.6, 0, 1.9, slat, pattern="timber"), sheet(1.4, 5.1, -3.8, -1.4, 1.95, 2.15, dark, over=0, thick=.06), on(((3.25, -1.6), (4.9, -1.6)), 0, .8, .05, 1.9, brown, out=.03), slab(4.85, 4.95, -1.65, -1.55, 0, 1.95, "#8a6a4a"), slab(4.85, 4.95, -3.6, -3.5, 0, 1.95, "#8a6a4a")]
    b += lane((-7.0, -1.8), (-.3, -1.8), "none", "#8a7a70", brick, (brick, 1.0), 1.15, 3.2, "#b8705c", wide=.5)
    put("439594769", "Stacja z rzędem lufcików, ul. Zarzecze", "a small white transformer station by the cemetery wall, with a thin roof folded slightly along the middle, a row of narrow dark vents right under it on every side and plain brown doors; a bin store of brown level boards stands before it and a brick wall runs off to the left. The warning plates are blank here, the back is guessed.",
        [22.9874995, 53.8485589], 5.5, 6.7, colors(white, lid, brown, "#b5b7b7"), b, seen="the front and both sides")
    put = writer(street, "ulica Zarzecze", "2024-08")
    log_, logs_, tile, wave, trim, dark, stone = "#84402f", ("#8f4634", "#7a3a2b", "#964c38"), "#a03c38", "#872f2c", "#5a2a26", "#4a3230", "#b5a898"
    F, R, L, B = wall(5.2), side(5.2, 7.1), left(7.1), ((5.2, 7.1), (0, 7.1))
    b = [slab(0, 5.2, 0, 7.1, LOW, 2.75, log_), tent([(-.55, -.55), (5.75, -.55), (5.75, 7.65), (-.55, 7.65)], [(2.6, 3.1), (2.6, 4.0)], 2.68, 6.0, tile, under=trim)] + [q for f_, n in ((F, 5.2), (R, 7.1), (L, 7.1), (B, 5.2)) for q in levels(f_, 0, n, .2, 2.65, logs_, .17)] + [on(q, -.55, n + .55, 2.58, 2.7, trim, out=.56, near=.5) for q, n in ((F, 5.2), (R, 7.1), (L, 7.1), (B, 5.2))]
    b += [q for k in range(1, 13) for f in [k / 13] for y in [2.68 + 3.32 * f + .05] for q in (on(F, 2.6 - 3.15 * (1 - f), 2.6 + 3.15 * (1 - f), y, y + .045, wave, out=.55 - 3.65 * f + .05, near=.55 - 3.65 * f - .03), on(L, 7.1 - (4.0 + 3.65 * (1 - f)), 7.1 - (3.1 - 3.65 * (1 - f)), y, y + .045, wave, out=.55 - 3.15 * f + .05, near=.55 - 3.15 * f - .03), on(R, 3.1 - 3.65 * (1 - f), 4.0 + 3.65 * (1 - f), y, y + .045, wave, out=.55 - 3.15 * f + .05, near=.55 - 3.15 * f - .03))]
    b += lit(F, [(1.6, 2.5, 1.95, 2.4, 2)], trim, glass="#4a4f4e", out=.07) + plankdoor(F, 1.6, 2.5, .15, 1.85, ("#6a322a", "#5f2c25"), frame=trim, leaves=2, out=.08) + lit(R, [(2.6, .95, .5, 2.1, 2)], trim, glass="#4a4f4e", out=.07) + stack(2.6, 3.7, 5.4, 6.7, stone, .9, .6, pattern="brick")
    b += [across(5.2, 9.0, [(3.7, 2.5), (7.3, 2.5), (5.5, 4.0)], log_), sheet(4.4, 9.4, 3.3, 5.5, 2.35, 4.15, tile, over=0, thick=.12), sheet(4.4, 9.4, 5.5, 7.7, 4.15, 2.35, tile, over=0, thick=.12), slab(5.2, 9.0, 3.8, 7.2, -.3, .15, "#a59a8c")] + [slab(t, t + .2, d, d + .2, .1, 2.5, "#4a2a26") for t in (6.4, 8.8) for d in (3.8, 7.0)] + leaf(R, 5.5, 1.0, .15, 2.15, "#5a2c26", trim, ((.2, .8, .5, .92),))
    b += [slab(10.6, 11.0, -1.6, -1.2, LOW, 1.25, "#b0604c", pattern="brick"), slab(10.5, 11.1, -1.7, -1.1, 1.25, 1.35, "#4a4a50")] + lane((-1.0, -1.6), (10.5, -1.6), "iron", "#2f2c2c", None, ("#a0563f", .2), 1.2, 2.6) + [q for d, h in ((1.0, 3.4), (2.0, 3.8)) for q in clump(-.7, d, 1.3, h, "#4a6a38", "#587a44")]
    put("439610010", "Domek z bali pod spiczastym dachem, ul. Zarzecze 29", "a cabin of wine-red round boards under a pyramid of bright red tiles nearly twice as tall as its walls, with a stubby stone-grey chimney at the point; double plank doors under a wide low window to the street, and on the garden side a porch with a gable of its own on dark posts. The banner is left out; the back is guessed.",
        [22.9827707, 53.8534636], 5.2, 7.1, colors(log_, tile, trim, "#8a7468", chimney=stone), b, seen="the front, the right side and part of the left one")
    put = writer(street, "ulica Łazienna", "2024-09")
    wood, tones, tar, zinc, zincj, rusty, fence_ = "#7a7066", ("#857a6e", "#6b6157", "#968a7c", "#5f564d", "#7d7266"), "#9a948c", "#a5abaf", "#8b9195", "#8a5a50", "#7a4438"
    F, G = wall(12.2, .1), ((7.1, 4.8), (7.1, .1))
    b = gabled(.1, 3.15, .1, 4.8, 2.45, 3.05, wood, tar, "#867f77", axis="t", over=(.2, .15), step=.2, thick=.05) + gabled(3.2, 6.95, .1, 4.8, 2.35, 3.05, zinc, "#a89f98", "#938a83", axis="t", over=(.2, .15), step=.2, thick=.05) + [pitch(3.05, 2.4, 5.08, 3.16, -.08, 1.6, rusty, .03)]
    b += planks(((0.1, .1), (3.15, .1)), 0, 1.52, 0, (2.42, 3.0), tones, .19) + planks(((0.1, .1), (3.15, .1)), 1.53, 3.05, 0, (3.0, 2.42), tones, .19) + planks(((.1, 4.8), (.1, .1)), 0, 4.7, 0, 2.4, tones, .19) + [on(((3.2, .1), (6.95, .1)), a, a + .03, 0, y, zincj, out=.02) for a, y in ((1.2, 2.75), (2.55, 2.75))] + [on(((3.2, .1), (6.95, .1)), .02, 3.73, 2.0, 2.04, zincj, out=.025)] + [slab(t, t + .12, 0, .1, 0, 2.4, "#8f959a") for t in (3.15, 6.88)]
    b += pent(7.05, 12.15, .1, 4.8, 3.3, 2.45, wood, "#8a8078", "#776e66", over=(.15, .15), step=.2, thick=.05) + planks(((7.05, .1), (12.15, .1)), 0, 5.1, 0, 3.22, tones, .17, ragged=.06) + planks(G, 0, 4.7, 0, (2.4, 3.2), tones, .17) + planks(((12.15, .1), (12.15, 4.8)), 0, 4.7, 0, (3.2, 2.4), tones, .17) + [on(F, 10.2, 12.0, .25, .33, "#cfc4ae", out=.12), on(F, 11.8, 11.9, .2, 1.3, "#d9cdb4", out=.13)]
    b += lane((-3.0, -.9), (3.1, -.9), "mesh", fence_, None, None, 1.35, 1.6) + [on(((-3.0, -.9), (3.1, -.9)), .05, 6.05, .1, 1.3, "#6a4a40", out=.0, near=-.02)] + lane((3.2, -.9), (7.0, -.9), "iron", fence_, None, None, 1.35, 1.9) + [on(((12.4, -.2), (21.0, -.2)), .16 * k, .16 * k + .125, .55, 2.0, ("#a8794a", "#9c6e42", "#b28354")[k % 3], out=.03) for k in range(53)] + [slab(12.3, 21.0, -.35, -.1, LOW, .55, "#b5b0a5")]
    put("1106005732", "Trzy szopki w rzędzie, ul. Łazienna", "three little sheds shoulder to shoulder on the pavement, each from another hand: a low gable of weathered upright boards, a garage of dull zinc sheet with a patch of red on its roof, and a taller box of rough silvery planks that lean and gape, its roof falling to the yard. A mesh fence stands before the first two, a fence of honey-coloured boards goes on to the right. The yard side is guessed.",
        [22.9683643, 53.8492731], 12.2, 4.8, colors(wood, tar, "#8f959a", "#6b6157"), b, seen="the front and both ends")
    put = writer(street, "ulica Śluzowa", "2012-07")
    white, block, joint, roof, rib, brown, frame = "#dcddda", "#bcbdb9", "#9ea09c", "#5f5552", "#534a47", "#5a4640", "#dfe0dc"
    F, R, L = wall(9.9), side(9.9, 6.6), left(6.6)
    b = gabled(0, 9.9, 0, 6.6, 2.55, 5.7, block, roof, rib, at=3.5, eave2=3.6, over=(.35, .4), step=.3, thick=.09) + [on(F, 0, 8.15, LOW, 2.5, white, out=.02)] + blockwork(F, 8.2, 9.85, .1, 2.5, joint, .25, .5, .02) + blockwork(R, .05, 6.55, .1, 2.6, joint, .25, .5, .02) + [on(R, a, 7.0 - a if 7.0 - a < 6.55 else 6.55, y, y + .025, joint, out=.02) for k in range(9) for y in [2.8 + .3 * k] for a in [(y - 2.55) * 1.11 + .05]]
    b += roller(F, 6.7, 2.75, .02, 2.15, brown, "#4a3833", step=.13, upright=True) + lit(F, [(2.1, 1.25, .85, 1.95, 1)], frame, out=.05, glass="#8a9498") + lit(R, [(.95, .9, .85, 2.1, 1), (2.9, 1.0, .85, 2.1, 1)], frame, out=.05, glass="#8a9498") + lit(R, [(3.5, .9, 3.4, 4.4, 1)], frame, out=.05) + [on(R, 0, 6.6, .3, .8, white, out=.02)] + slits(F, [(3.35, -.35)], .4, .2) + [slab(-.4, 10.3, -.52, -.42, 2.22, 2.36, brown)] + pipes([(9.8, -.12)], 2.3, brown, .1)
    b += logs(-1.6, 1.3, -3.2, 1.6, 13) + [slab(-4.6, -1.8, -3.8, -1.4, LOW, 1.9, "#77706a"), sheet(-4.9, -1.5, -4.1, -1.1, 1.9, 2.3, "#8a9092", over=0, thick=.05)] + planks(wall(2.8, -3.8, -4.6), 0, 2.8, 0, 1.85, ("#7f766c", "#6d655c"), .2)
    put("1106006214", "Garaż z poddaszem i drewnem, ul. Śluzowa 7", "a garage of white blocks with a loft under a steep dark ribbed roof: a brown up-and-over door, one window with a white frame, the right quarter and the gable end still bare, with two windows low down; split logs are heaped at its left beside a little shed. The loft window and the back are guessed; seen here as it was in July 2012.",
        [22.9958527, 53.8410185], 9.9, 6.6, colors(block, roof, frame, joint), b, cap=[3, 7, 2.5, 4.5], seen="the front and the right gable")
    put = writer(street, "ulica Śródmieście", "2024-09")
    chalk, white, joint, brown, bjoint, zinc, wood, red, post = "#cfc9bd", "#d8d4ca", "#b0aa9e", "#8f8272", "#b5a896", "#9aa0a2", "#4f332c", "#a04a40", "#d5cfc2"
    F, L, R = wall(9.8), left(4.7), side(9.8, 4.7)
    b = pent(0, 9.8, 0, 4.7, 5.65, 4.25, brown, "#7a746e", over=(.06, .12), thick=.1) + [slab(-.08, 9.86, -.14, .1, 5.55, 5.72, zinc), on(L, 0, 4.7, LOW, 4.22, chalk, out=.02), face(L, [(0, 4.2), (4.7, 4.2), (4.7, 5.6), (0, 4.22)], chalk, out=.02), on(F, 1.7, 9.8, 4.05, 5.55, white, out=.018)] + [on(F, 0, 1.7, y, y + h, white, out=.018) for y, h in ((5.3, .25), (3.1, .22), (2.5, .22), (1.2, .22))] + [on(F, 0, .45, y, y + .22, white, out=.018) for y in (1.65, 2.05, 3.6, 4.1, 4.6)]
    b += blockwork(F, .03, 9.77, .1, 4.03, bjoint, .23, .5, .032) + blockwork(F, 1.72, 9.77, 4.08, 5.53, joint, .2, .4, .03) + blockwork(F, .47, 1.68, 4.08, 5.28, bjoint, .23, .5, .032) + [on(F, 1.7, 9.8, 3.85, 4.06, "#a59a8a", out=.03)] + lit(L, [(2.95, 1.05, 3.5, 4.0, 1), (2.95, .95, 1.55, 2.35, 2)], "#7a6a5e", glass="#7f7a72", sill="#8a7f74") + pipes([(-.1, 4.6)], 4.1, "#8a5a4a", .1)
    fence = ((-5.6, -3.0), (6.4, -3.0))
    b += [slab(t, t + .4, -3.2, -2.8, LOW, 1.6, post, pattern="brick") for t in (-5.8, -2.1, .75, 3.85)] + [slab(t - .06, t + .46, -3.26, -2.74, 1.6, 1.7, red) for t in (-5.8, -2.1, .75, 3.85)] + planks(fence, 0, 12.0, .1, 1.55, ("#573931", "#4a2f28", "#61423a"), .13, .02, .01) + [slab(7.0, 9.7, -2.6, 0, LOW, 1.65, wood, pattern="timber_upright"), sheet(6.6, 9.9, -2.9, 0, 1.7, 2.0, "#a5a9a8", over=0, thick=.05), slab(6.5, 6.9, -2.9, -2.5, LOW, 1.75, post, pattern="brick")]
    put("1106006094", "Łaciata ściana z pustaków, ul. Śródmieście 5", "a tall narrow store built along the plot line, its long wall to the car park a patchwork of brown and white blocks with a band of all-white ones on top; the end wall is rendered, with a small attic window over a kitchen one. In front stand a fence of brown boards between white brick piers with red caps and a lean-to garage. The back is guessed.",
        [22.9875424, 53.8390662], 9.8, 4.7, colors(brown, "#7a746e", "#7a6a5e", bjoint), b, seen="the front and the left end")
    brick, tile, dark = "#d2ccbe", "#a0503f", "#4a332c"
    F = wall(11.3)
    b = pent(0, 11.3, 0, 7.0, 5.2, 3.75, brown, "#7a746e", over=(.06, .12), thick=.1) + [slab(-.05, 11.36, -.14, .1, 5.1, 5.28, red)] + blockwork(F, .03, 11.27, .1, 5.05, bjoint, .23, .5, .03) + [on(F, 5.5, 6.3, 2.2, 2.6, "#33302e", out=.05), on(F, .35, 1.0, 2.7, 2.95, "#33302e", out=.05)] + stack(10.9, .35, 5.2, 5.6, red, .6, .5, pattern="brick")
    b += pent(11.3, 19.85, 0, 6.9, 2.95, 2.3, "#a59a8a", "#8a857f", over=(.1, .2), thick=.08) + blockwork(wall(8.5, 0, 11.35), 0, 8.45, .1, 2.85, "#8f8474", .25, .5, .03) + plankdoor(F, 15.0, 2.3, .05, 2.1, ("#5a3a32", "#4f322b"), leaves=2) + lit(F, [(18.2, 1.1, 1.0, 1.9, 2)], "#6a5a50")
    b += [slab(-.5, 1.9, -1.5, -.03, LOW, 1.95, brick, pattern="brick"), sheet(-.8, 2.2, -1.8, -.05, 1.95, 2.35, tile, over=0, thick=.09)] + [sheet(-.8 + .25 * k, -.76 + .25 * k, -1.8, -.05, 2.05, 2.45, "#87402f", over=0, thick=.02) for k in range(1, 12)] + [slab(8.6, 13.2, -4.6, -2.2, 0, .12, "#c2beb4")]
    b += [q for t, d in ((8.7, -4.5), (13.1, -4.5), (8.7, -2.3), (13.1, -2.3)) for q in [slab(t - .04, t + .04, d - .04, d + .04, 0, 2.05, "#8f989a")]] + [tent([(8.3, -4.9), (13.5, -4.9), (13.5, -1.9), (8.3, -1.9)], [(10.9, -3.6), (10.9, -3.2)], 2.05, 2.75, "#8f9a92"), slab(9.2, 10.4, -3.9, -2.8, .12, 1.25, "#c9a93a"), slab(11.3, 12.6, -3.9, -2.8, .12, 1.3, "#3f7a4a")] + grid(((8.7, -4.5), (10.6, -4.5)), 0, 1.9, .1, 1.7, "iron", "#8f989a")
    put("1106006126", "Warsztat z czerwoną krawędzią, ul. Śródmieście 5", "the longer neighbour of the patched store, a windowless wall of brown blocks edged in red that carries on along the car park, with a red chimney at its end and a little annex of white brick under a slope of red tiles; the town's roofed bin shelter stands before it. The low wing at the right is hidden by trees and guessed, like the back.",
        [22.9876894, 53.8391690], 19.9, 7.9, colors(brown, "#7a746e", dark, bjoint, chimney=red), b, cap=[2, 9, 2, 5], seen="the left half of the front")
    grey, rib, vine, vine2, wood = "#a9b2b8", "#8d979e", "#5a8a34", "#6d9c3e", "#7a7268"
    F, R = wall(5.9), side(5.9, 6.3)
    b = [across(0, 5.9, [(0, LOW), (6.3, LOW), (6.3, 1.9), (2.0, 3.0), (0, 2.1)], wood)] + slope(0, 5.9, 0, 2.0, 2.15, 3.02, grey, rib, over=(.4, 0), step=.5, thick=.06) + slope(0, 5.9, 2.0, 6.3, 3.02, 1.95, grey, rib, over=(.4, .3), step=.5, thick=.06) + [sheet(-.4, 6.3, -.35, 0, 1.98, 2.14, grey, over=0, thick=.06)]
    b += planks(F, 0, 5.9, 0, 2.05, ("#80786d", "#6d655c", "#8f867a"), .2) + planks(R, 0, 6.3, 0, 1.85, ("#80786d", "#6d655c", "#8f867a"), .2) + leaf(R, 3.0, .85, .05, 1.8, "#5f574e", None)
    b += [q for t, d, w, h in ((-.6, .4, 2.0, 2.6), (-.7, 2.2, 2.1, 3.1), (-.6, 4.2, 2.0, 2.4), (.8, -.9, 1.9, 1.6), (2.4, -.9, 1.9, 1.4), (4.0, -.9, 1.9, 1.3), (5.6, -.8, 1.8, 1.4)) for q in clump(t, d, w, h, vine, vine2)] + [q for t, d, w, h, y in ((-.1, .3, 1.8, 1.0, 1.8), (.3, 1.4, 1.9, 1.0, 2.3), (.7, 2.2, 1.9, .7, 2.6), (.1, 3.2, 1.7, .9, 2.4)) for q in clump(t, d, w, h, vine, vine2, y)]
    put("908041903", "Szopa zarośnięta winoroślą, ul. Śródmieście", "a garden shed on a slope below the pavement, of which little more shows than its low roof of grey seamed sheet, one end of it swallowed by a vine that spills over the ridge. The boarded walls under the leaves are guessed.",
        [22.9854012, 53.8381844], 5.9, 6.3, colors(wood, grey, "#5f574e", "#6d655c"), b, seen="the roof and the overgrown front")
    put = writer(street, "ulica Wierzbna", "2019-06")
    white, slate, seam, steel, dark, board = "#cfd0ce", "#4a5054", "#3d4347", "#8f979c", "#33373a", "#c5cace"
    F, R, L = wall(10.0), side(10.0, 5.1), left(5.1)
    b = [slab(0, 10.0, 0, 5.1, LOW, 3.0, white), sheet(-.1, 10.1, 0, 5.2, 3.55, 4.2, "#6a6e70", over=0, thick=.1), across(0, 10.0, [(0, 2.9), (5.1, 2.9), (5.1, 4.2), (0, 3.55)], white), sheet(-.45, 10.35, -.95, 0, 2.72, 3.7, slate, over=0, thick=.1), sheet(-.45, 10.35, -.9, 0, 2.66, 2.72, white, over=0, thick=.05)] + [sheet(-.45 + .3 * k, -.41 + .3 * k, -.95, 0, 2.82, 3.8, seam, over=0, thick=.03) for k in range(1, 36)]
    b += [on(((.8, -.96), (10.3, -.96)), 0, 9.5, 2.62, 3.12, board, out=.06, near=-.06)] + [on(((.8, -.96), (10.3, -.96)), 1.9 * k, 1.9 * k + .03, 2.62, 3.12, steel, out=.075) for k in range(1, 5)] + [on(F, .02, .5, LOW, 2.6, "#7a7672", out=.04)]
    for s, w in ((3.4, 2.5), (8.9, 1.9)):                                           # shop windows with their shutters half down
        b += [on(F, s - w / 2 - .06, s + w / 2 + .06, .6, 2.3, dark, out=.04), on(F, s - w / 2, s + w / 2, .68, 1.6, "#7f8a90", out=.055), on(F, s - w / 2, s + w / 2, 1.6, 2.3, "#454a4e", out=.075)] + [on(F, s - w / 2, s + w / 2, 1.6 + .12 * k, 1.62 + .12 * k, seam, out=.085) for k in range(1, 6)]
    b += [on(F, 5.6, 6.75, .05, 2.3, dark, out=.04), on(F, 5.7, 6.65, .1, 2.15, "#6a7478", out=.055)] + [slab(5.4, 7.0, -.9, 0, LOW, .1, "#a5a39e"), slab(7.5, 7.9, -.75, -.65, 3.55, 3.95, "#d8d9d8")] + lane((-4.0, -1.4), (-.4, -1.0), "iron", "#2c2d2e", None, None, 1.35, 2.0)
    put("1106006187", "Sklepik pod grafitowym okapem, ul. Wierzbna", "a low shop between two taller houses under a steep apron of graphite seamed sheet, with a glazed door and two shop windows whose dark shutters are half down. The row of brand signs is drawn as a plain pale board. A tree hides the left end; the back is guessed.",
        [22.9783938, 53.8457216], 10.1, 5.1, colors(white, "#6a6e70", dark, "#a5a39e"), b, seen="the front")
    put = writer(street, "ulica Zarzecze", "2024-09")
    cream, grey, tile, wave, trim, white, blue, dark = "#d2cdbf", "#a3a3a3", "#4a4850", "#3e3c44", "#3f3a3a", "#e6e6e2", "#5a94c4", "#3a3a3c"
    F, B, L, R = wall(12.4), ((12.4, 25.6), (0, 25.6)), left(25.6), side(12.4, 25.6)
    b = [body([(0, LOW), (12.4, LOW), (12.4, 3.4), (8.9, 7.0), (5.5, 7.0), (0, 2.6)], 0, 25.6, cream), body([(5.2, 6.9), (9.3, 6.9), (7.25, 8.75)], 1.8, 25.6, cream)]
    b += [pitch(-1.1, 1.55, 7.25, 8.85, 1.7, 26.1, tile, .16), pitch(7.25, 8.85, 13.6, 2.95, 1.7, 26.1, tile, .16), pitch(-1.1, 1.55, 5.3, 7.15, -.5, 1.7, tile, .16), pitch(9.2, 7.05, 13.6, 2.95, -.5, 1.7, tile, .16), dict(tent([(5.2, -.5), (9.3, -.5), (9.3, 1.75), (5.2, 1.75)], [(7.25, 1.72), (7.25, 1.75)], 7.1, 9.0, tile), color=trim)]
    b += [q for k in range(1, 13) for u in [k / 13] for q in (sheet(-1.1 + 8.35 * u - .03, -1.1 + 8.35 * u + .03, -.5 if u < .76 else 1.7, 26.1, 1.55 + 7.3 * u + .15, 1.55 + 7.3 * u + .15, wave, over=0, thick=.05), sheet(13.6 - 6.35 * u - .03, 13.6 - 6.35 * u + .03, -.5 if u < .68 else 1.7, 26.1, 2.95 + 5.9 * u + .15, 2.95 + 5.9 * u + .15, wave, over=0, thick=.05))]
    b += [on(F, 0, 12.4, LOW, 2.75, grey, out=.02), on(F, 1.6, 3.95, .05, 2.4, dark, out=.05), on(F, 1.6, 3.95, 1.85, 2.4, "#c9c8c4", out=.07), *(on(F, 1.6, 3.95, 1.95 + .15 * k, 1.97 + .15 * k, "#a9a8a4", out=.08) for k in range(3)), slab(.7, 6.2, -1.1, 0, 2.62, 2.72, trim), sheet(.7, 6.2, -1.15, 0, 2.72, 3.75, tile, over=0, thick=.12)] + leaf(F, 5.3, .9, .1, 1.95, "#c5c4c0", "#8f8f8c") + lit(F, [(6.65, 1.1, 3.2, 4.55, 2)], white, case="#e2dccb", wide=.12, glass="#7f8f8a")
    b += [face(F, z, c, out=.04 + .012 * i) for i, (z, c) in enumerate((([(8.3, 1.4), (9.6, 1.4), (9.6, 3.6)], blue), ([(9.75, 1.15), (11.7, 1.15), (9.75, 4.0)], blue), ([(8.55, 1.8), (9.6, 1.8), (9.6, 2.05), (8.7, 2.05)], white), ([(8.9, 2.4), (9.6, 2.4), (9.6, 2.65), (9.05, 2.65)], white), ([(9.75, 1.6), (11.4, 1.6), (11.2, 1.9), (9.75, 1.9)], white), ([(9.75, 2.4), (10.85, 2.4), (10.65, 2.7), (9.75, 2.7)], white), ([(9.75, 3.15), (10.35, 3.15), (10.15, 3.45), (9.75, 3.45)], white)))]
    for d in (10.0, 23.2):                                                         # the dormers of the loft on both slopes
        b += [slab(8.6, 12.3, d - 1.7, d + 1.7, 3.0, 7.0, cream), sheet(7.2, 13.0, d - 2.2, d, 7.0, 8.8, tile, over=0, thick=.14), sheet(7.2, 13.0, d, d + 2.2, 8.8, 7.0, tile, over=0, thick=.14), across(12.2, 12.3, [(d - 1.7, 6.9), (d + 1.7, 6.9), (d, 8.6)], cream)] + lit(((12.3, d - 1.7), (12.3, d + 1.7)), [(1.7, 1.8, 4.4, 5.9, 3)], white)
    b += lit(R, [(s, 1.2, 1.0, 2.3, 2) for s in (4.0, 8.0, 15.0, 19.0)], white) + lit(L, [(s, 1.2, .7, 1.7, 2) for s in (6.0, 12.0, 18.0)], white) + lit(B, [(6.2, 1.6, 1.0, 2.3, 2), (6.2, 1.4, 4.2, 5.5, 2)], white) + lane((-2.0, -3.4), (14.5, -3.4), "iron", "#2f2e2f", None, ("#8f8a84", .15), 1.4, 2.8) + [across(7.4, 11.6, [(-2.6, .5), (-1.0, .5), (-.9, 1.05), (-1.4, 1.35), (-2.2, 1.35), (-2.7, 1.05)], "#dcdedd")]
    put("1106006149", "Hangar szkutniczy ośrodka sportów wodnych, ul. Zarzecze 1", "the boathouse and lodging house of the inter-school sports centre by the Netta: a long hall under a tall roof of graphite tiles clipped at the end, cream above and grey below, with a workshop gate under a tiled lip, one white window and a blue and white sail painted on the wall. The lettering is left out. The sides are partly seen past the end; the dormers follow the height survey, their windows and the back are guessed.",
        [22.9861510, 53.8491726], 12.4, 25.6, colors(cream, tile, white, grey), b, cap=[5, 9, 4, 22], seen="the end to the street")
    put = writer(street, "ulica Arnikowa", "2023-10")
    pale, black, rim, glassy, box_, floor = "#b9bcba", "#2f3234", "#c9ccca", "#a9c0bc", "#dfe0dd", "#a5a39d"
    L, posts = ((0, 30.3), (0, 0)), (0, 4.9, 9.8, 14.7, 17.9, 22.0, 26.1, 30.3)
    b = [slab(0, 5.4, 0, 30.3, 3.95, 4.1, rim), slab(-.35, -.2, -.15, 30.45, 3.5, 4.2, black), slab(-.38, -.18, -.18, 30.48, 4.2, 4.27, rim), slab(-.3, 5.4, -.2, -.05, 3.4, 4.3, rim), slab(-.3, 5.4, 30.35, 30.5, 3.4, 4.3, rim), slab(-.2, 7.8, 0, 30.3, -.05, .04, floor)]
    for d in posts:                                                                 # leaning piers in front, slim posts behind
        b += [face(((0, d + .2), (6.0, d + .2)), [(-.1, LOW), (.45, LOW), (.2, 4.0), (-.35, 4.0)], pale, out=.4, near=0), slab(5.0, 5.15, d + .1, d + .25, 0, 3.95, pale), slab(-.55, -.2, d + .1, d + .3, 4.27, 4.5, "#8f9496")]
    b += [q for d in (4.9, 9.8, 14.7, 22.0, 26.1) for q in bay(((.5, d + .2), (5.0, d + .2)), 2.25, 4.5, 2.1, "#8f9a98", glassy, black)] + [q for a, z in ((0, 4.9), (4.9, 9.8), (9.8, 14.7), (17.9, 22.0), (22.0, 26.1), (26.1, 30.3)) for q in [on(((5.08, z), (5.08, a)), .3, z - a - .1, .25, 2.1, glassy, out=.03, near=-.03), on(((5.08, z), (5.08, a)), .3, z - a - .1, 2.1, 2.16, "#8f9a98", out=.045, near=-.045)]]
    b += [slab(.3, 5.0, 14.9, 17.9, 0, 3.9, box_)] + leaf(((.3, 17.9), (.3, 14.9)), 1.0, .95, .1, 2.2, "#c9ccca", "#8f9496", ((.12, .88, .5, .92),)) + [on(((.3, 17.9), (.3, 14.9)), 1.8, 2.6, 1.0, 1.9, black, out=.06)] + [slab(-4.6, -2.0, 6.0, 13.0, 0, .035, "#5a94c0")] + [slab(-3.0, -2.5, 20.6 + .7 * k, 21.1 + .7 * k, 0, 1.05, "#a9c0b8") for k in range(2)]
    put("1015839581", "Myjnia bezdotykowa, ul. Arnikowa 12a", "an open car wash of six bays in a row under one flat roof with a black band, carried on pale leaning piers, with frosted glass between the bays and a white plant room in the middle. The lettering and the advertising are left out; the far side is guessed.",
        [22.9717277, 53.8315908], 7.8, 30.3, colors(pale, rim, "#8f9496", floor), b, cap=[1, 4, 4, 26], seen="the open side")
    put = writer(street, "ulica Wojska Polskiego", "2024-09")
    black, green, under, col, white, blue = "#34393a", "#6fae3a", "#d5d5cf", "#bdbdb8", "#e2e4e4", "#4a86c0"
    rim = [(0, 0), (14.4, 0), (14.4, 21.2), (6.4, 21.2), (6.4, 7.3), (0, 7.3)]
    b = [slab(0, 14.4, 0, 7.3, 4.75, 5.5, under, top="#8f918e"), slab(6.4, 14.4, 7.25, 21.2, 4.75, 5.5, under, top="#8f918e")] + [on((p, q), 0, ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5, a, z, c, out=o) for p, q in zip(rim, rim[1:] + rim[:1]) for a, z, c, o in ((4.72, 4.92, green, .07), (4.92, 5.58, black, .06))]
    b += [slab(t - .28, t + .28, d - .28, d + .28, LOW, 4.76, col) for t, d in ((3.45, 1.2), (5.5, 1.2), (8.8, 1.2), (10.85, 1.2), (3.45, 6.0), (5.5, 6.0), (8.8, 6.0), (10.85, 6.0), (8.8, 11.5), (10.85, 11.5), (8.8, 17.5), (10.85, 17.5))]
    b += [q for t, d in ((4.45, 2.6), (9.8, 2.6), (9.8, 8.8), (9.8, 14.5)) for q in (slab(t - 1.0, t + 1.0, d - 1.8, d + 1.8, 0, .14, "#a9a7a1"), slab(t - .55, t + .55, d - .3, d + .3, .14, .65, blue), slab(t - .55, t + .55, d - .3, d + .3, .65, 1.5, white), slab(t - .62, t + .62, d - .32, d + .32, 1.5, 2.15, "#3a3f42"), on(wall(1.0, d - .3, t - .5), .1, .9, 1.0, 1.4, "#5a6468", out=.03))]
    put("268867046", "Zadaszenie dystrybutorów, ul. Wojska Polskiego", "the canopy of a petrol station, a thick black lid with a bright green edge on pairs of round-cornered grey columns, shaped like an L; pumps in white and blue stand under it. The signs are left out; the part away from the street follows the height survey.",
        [22.9638634, 53.8330533], 14.4, 21.2, colors(under, "#8f918e", col, "#a9a7a1"), b, cap=[7, 8, 2, 5], seen="the front")


def zytnia(street):
    """A pair of houses at Żytnia and two buildings grown together in a yard at Wioślarska."""
    put = writer(street, "ulica Żytnia", "2013-05")
    cream, brown, red, white, roof = "#d9c39c", "#6a3a30", "#7a4438", "#e4e6e4", "#6a4c42"
    F, L, B = wall(5.6, 0, 1.8), ((1.8, 9.1), (1.8, 0)), ((7.4, 9.1), (1.8, 9.1))
    b = [body([(1.8, LOW), (7.42, LOW), (7.42, 6.6), (1.8, 5.75)], 0, 9.1, cream)] + slope(1.8, 7.42, 0, 9.1, 5.75, 6.6, roof, axis="t", over=(.2, 0), thick=.12) + [pitch(1.45, 5.66, 1.8, 5.71, -.2, 9.3, roof, .14), slab(1.36, 1.48, -.2, 9.3, 5.55, 5.7, brown), pitch(1.4, 5.62, 7.44, 6.57, -.26, -.18, red, .14)]
    b += lit(F, [(4.45, .6, 4.32, 4.88, 1), (3.8, .55, 1.3, 2.28, 1)], white, out=.04) + [on(F, 3.45, 4.15, 1.2, 1.28, red, out=.1), slab(3.05, 3.2, -.35, 0, 2.5, 2.64, "#e4e4e0"), on(F, 0, 5.6, LOW, .42, brown, out=.03), on(L, 0, 9.1, LOW, .42, brown, out=.03)] + pipes([(1.66, -.1)], 5.5, "#7a5a40", .11)
    b += pent(0, 1.8, 2.7, 6.4, 2.45, 2.8, cream, roof, axis="t", over=(.15, .2), thick=.08) + leaf(((0, 6.4), (0, 2.7)), 1.8, .95, .1, 2.1, brown, white) + lit(L, [(1.6, 1.3, 1.1, 2.4, 2), (1.6, 1.3, 3.8, 5.0, 2), (7.4, 1.2, 3.8, 5.0, 2)], white) + lit(B, [(1.6, 1.3, 1.1, 2.4, 2), (4.0, 1.3, 1.1, 2.4, 2), (1.6, 1.3, 3.9, 5.1, 2), (4.0, 1.3, 3.9, 5.1, 2)], white) + stack(5.6, 4.1, 6.3, 7.35, "#7a5a50", .7, .5)
    b += gate((-4.2, .4), (-.6, .2), 1.65, "#7a3a34", n=16) + clump(.7, .2, 1.8, 2.2, "#6d9a3e", "#7faa4a") + clump(-.4, -.2, 1.2, 1.1, "#6d9a3e", "#7faa4a")
    put("1135268044", "Kremowa połowa bliźniaka, ul. Żytnia", "the left half of a pair of plain two-storey houses standing end-on to the lane under one slope that falls to the left: cream render over a dark red foot, with only two small white windows, one above the other. The yard side and the back are guessed; seen here as it was in May 2013.",
        [22.9734542, 53.8412584], 7.4, 9.1, colors(cream, roof, white, brown, chimney="#7a5a50"), b, cap=[3, 6, 2, 7], seen="the front and the top of the left side")
    teal, shade = "#6fb5aa", "#5fa59b"
    F, R, B = wall(6.3), side(6.3, 10.5), ((6.3, 10.5), (0, 10.5))
    b = [body([(0, LOW), (6.3, LOW), (6.3, 5.9), (0, 6.6)], 0, 10.5, teal)] + slope(0, 6.3, 0, 10.5, 6.6, 5.9, roof, axis="t", over=(.2, 0), thick=.12) + [pitch(6.3, 5.87, 6.72, 5.82, -.2, 10.7, roof, .14), slab(6.68, 6.8, -.2, 10.7, 5.66, 5.8, "#8f8a84"), pitch(0, 6.56, 6.75, 5.8, -.26, -.18, red, .14)]
    b += [on(q, 0, n, LOW, .35, brown, out=.03) for q, n in ((F, 6.3), (R, 10.5))] + lit(R, [(.95, .7, 1.2, 2.0, 1), (3.6, 1.3, 1.2, 2.5, 2), (7.6, 1.3, 1.2, 2.5, 2), (3.6, 1.3, 3.9, 5.1, 2), (7.6, 1.3, 3.9, 5.1, 2)], "#6a3a34") + lit(B, [(1.8, 1.3, 1.2, 2.5, 2), (4.5, 1.3, 1.2, 2.5, 2), (1.8, 1.3, 3.9, 5.1, 2), (4.5, 1.3, 3.9, 5.1, 2)], white) + pipes([(6.45, -.1)], 5.6, "#8a5a50", .11) + stack(2.9, 7.4, 6.2, 7.2, "#7a5a50", .7, .5)
    b += tree(5.6, -.9, 1.5, .5, 3.6, ("#6d9a3e", "#7faa4a", "#5f8a34")) + net((6.6, .1), (11.6, .1), "#2f8f86", high=1.25, gap=2.5) + [q for t, w, h in ((8.4, 2.0, 2.2), (10.4, 2.2, 2.5)) for q in clump(t, 1.4, w, h, "#5d8238", "#6b9044")]
    put("1135268105", "Turkusowa połowa bliźniaka, ul. Żytnia", "the right half of the pair, painted sea-green: to the lane one tall wall without a single opening, under a slope that falls to the right, with a teal wire fence beside it. A tree hides most of its garden side, where one small dark window shows; the others there and the back are guessed. Seen here as it was in May 2013.",
        [22.9735088, 53.8413110], 6.3, 10.5, colors(teal, roof, white, brown, chimney="#7a5a50"), b, seen="the front and a glimpse of the right side")
    put = writer(street, "ulica Wioślarska", "2013-05")
    salmon, wine, tin, dark, white, brick, pale = "#cf8a62", "#6a302c", "#74787c", "#4a3f3a", "#e6e8e8", "#a5553c", "#d9c7a2"
    F, R, B = wall(5.8), side(5.8, 14.9), ((5.8, 14.9), (0, 14.9))
    b = [body([(0, LOW), (5.8, LOW), (5.8, 4.7), (0, 5.9)], 0, 14.9, salmon)] + slope(0, 5.8, 0, 14.9, 5.9, 4.7, tin, "#666a6e", axis="t", over=(.45, .4), thick=.1, step=.5) + [pitch(-.35, 5.84, 6.25, 4.5, -.56, -.46, tin, .24)] + [slab(6.2, 6.32, -.4, 15.3, 4.42, 4.55, dark)]
    for d, w in ((4.55, 4.0), (12.3, 3.2)):                                       # the two gabled dormers that face the yard
        b += [across(1.2, 5.8, [(d - w / 2, 4.5), (d + w / 2, 4.5), (d + w / 2, 5.45), (d, 6.15), (d - w / 2, 5.45)], salmon), sheet(.9, 6.55, d - w / 2 - .45, d, 5.3, 6.17, tin, over=0, thick=.11), sheet(.9, 6.55, d, d + w / 2 + .45, 6.17, 5.3, tin, over=0, thick=.11)] + lit(R, [(d - .1, 1.45, 3.7, 5.05, 2)], white, out=.05, glass="#8fa0ae")
    b += lit(F, [(3.3, 1.2, 1.4, 2.7, 2)], white, out=.04, sill=dark, glass="#b5bcc0") + lit(R, [(8.27, .75, 1.13, 2.3, 1), (12.48, .8, 1.0, 2.3, 1)], white, out=.05) + leaf(R, 1.35, 1.35, .05, 2.2, "#5a4038", wine, ((.08, .28, .1, .9), (.72, .92, .1, .9))) + leaf(R, 10.12, .95, .05, 2.2, "#4f2f2a", wine) + [on(R, 3.7, 6.65, 0, 2.45, wine, out=.04), on(R, 3.95, 6.4, .02, 2.25, pale, out=.055), on(R, 3.95, 4.5, .02, 2.25, "#3a3533", out=.07), on(R, 3.95, 6.4, 2.1, 2.25, "#54504c", out=.08)]
    b += [on(q, 0, n, LOW, .35, wine, out=.03) for q, n in ((F, 5.8), (R, 14.9))] + pipes([(5.95, .15), (5.95, 7.3), (5.95, 14.7)], 4.4, dark, .1) + stack(2.4, 1.6, 5.2, 7.15, brick, 1.0, .7, pattern="brick") + stack(3.4, 9.7, 5.0, 6.7, brick, .7, .6, pattern="brick") + lit(B, [(3.0, 1.2, 1.2, 2.4, 2)], white)
    b += [q for t in (-4.9, -.5, 3.3, 7.4, 13.0) for q in (slab(t - .25, t + .25, -2.15, -1.65, LOW, 1.3, brick, pattern="brick"), slab(t - .33, t + .33, -2.23, -1.57, 1.3, 1.42, "#b0604a"))] + [q for a, z in ((-4.6, -.8), (-.2, 3.0), (3.6, 7.1)) for q in lane((a, -1.9), (z, -1.9), "iron", "#2f2b2a", None, (brick, .35), 1.15, 4.0)] + gate((7.7, -1.9), (12.7, -1.9), 1.35, "#2f2b2a", n=26) + thujas((-4.0, -2.9), (6.4, -2.9), 8, .7, .9, ("#7f9a4a", "#8fa856", "#6f8a40"))
    put("1126997501", "Garaż z wykuszami w dachu, ul. Wioślarska 15", "a long salmon-coloured building in the yard of number 15, one end to the street: under one low slope a glazed door, a wide garage opening and another door framed in dark red run along the yard, and two gabled dormers break out of the roof above them; a thick chimney of red brick near the street, a fence of brick piers and iron. Seen here as it was in May 2013; the far end is guessed.",
        [22.9728682, 53.8533507], 5.8, 14.9, colors(salmon, tin, white, wine, chimney=brick), b, cap=[1, 4.5, 2, 13], seen="the front and the right side")
    taupe, door = "#a59a8c", "#4a4644"
    F, L = wall(4.4, 0, .2), ((.1, 14.8), (.1, 0))
    b = [body([(.1, LOW), (4.6, LOW), (4.6, 4.7), (.1, 3.85)], 0, 14.8, taupe)] + slope(.1, 4.6, 0, 14.8, 3.85, 4.7, "#8f999f", "#7f898f", axis="t", over=(.45, 0), thick=.09, step=.5) + [pitch(-.45, 3.74, 4.6, 4.72, -.56, -.46, tin, .22), pitch(-.42, 3.76, .1, 3.86, -.45, 15.2, "#8f999f", .09)] + [slab(.3 + 1.0 * k, .4 + 1.0 * k, -.44, 0, 3.75 + .19 * k, 3.85 + .19 * k, dark) for k in range(5)]
    b += plankdoor(F, 1.75, 2.2, .1, 2.0, (door, "#43403e", "#524e4b"), leaves=2, n=8) + [on(F, s - .3, s + .3, .95, 1.5, "#8a8886", out=.09) for s in (1.2, 2.3)] + [on(F, 2.9, 3.8, 2.55, 3.85, "#23201f", out=.03), on(F, 3.0, 3.8, 2.55, 3.45, "#c9a877", out=.045), on(F, 2.85, 2.93, 2.5, 3.88, dark, out=.06)] + lit(L, [(4.0, 1.1, 1.1, 2.1, 2), (9.0, 1.1, 1.1, 2.1, 2)], dark)
    put("1126997534", "Szary skład z zabitym oknem, ul. Wioślarska 15", "a store of bare taupe render built against the salmon garage beside it, under one slope that climbs to it: heavy graphite plank gates with two dull panes, and above them a loft opening half closed with a yellow board. The other side and the back are hidden and guessed.",
        [22.9729251, 53.8533829], 4.6, 14.8, colors(taupe, "#8f999f", dark, "#8a8074"), b, cap=[1, 3.5, 2, 13], seen="the front")
