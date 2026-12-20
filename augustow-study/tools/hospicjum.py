"""The hospice in two former barracks at ul. 1 Pulku Ulanow Krechowieckich 17: twin blocks of yellow brick, end-on to the street, joined in our time by a plastered link.
Read off Street View of 2012 to 2024. The old view shows the two blocks standing apart; that the link came later is local knowledge, told to this project, and shows in its plaster and windows."""
from math import hypot

from market import dates as _dates
from market import foliage, writers
from plain import kit
from slowackiego import BLACK, yard
from uzdrowisko import along

VIEW = {"name": "Google Street View, ulica 1 Pułku Ułanów Krechowieckich, July 2012 to August 2024 (looked at in a browser; visual reference only, not copied)",
        "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-08", "status": "Observed"}
WAY = "245272741"
DATES = {WAY: (1890, 1910, "two brick barrack blocks, joined later by a link")}
NAME = "Hospicjum w dawnych koszarach, ul. 1 Pułku Ułanów Krechowieckich 17"
OCHRE, SHADE, WORN, WASHED, SHEET, BROWN = "#c9b585", "#a8935f", "#97835a", "#e6e0d2", "#6f5348", "#5a4034"
EAVE, TOP, FLOORS = 8.3, 11.9, ((1.5, 3.4), (5.1, 7.1))
COLORS = dict(wall=OCHRE, side=OCHRE, gable=OCHRE, trim=SHADE, plinth="#8f8b84", roof=SHEET, frame=BROWN, door=BROWN, glass="#4d5a62", rail=BLACK, stone="#a5a198", chimney="#a8784f")


def wing(t0, t1, d0, d1, outer, bay, frame, washed=(), slack=0.0):
    """One block: gable ends with pairs of windows, eight windows on either side of a narrow bay under a stepped parapet on its outer long side, plain rows toward the yard."""
    G = COLORS["glass"]
    parts = []
    middle = (t0 + t1) / 2
    a0, a1, b0, b1 = t0 - slack, t1 + slack, d0 - slack, d1 + slack                  # the outline on the map is not quite square to the street
    walls = {"street": along((a0, b0), (a1, b0)), "back": along((a1, b1), (a0, b1)), "left": along((a0, b1), (a0, b0)), "right": along((a1, b0), (a1, b1))}

    def window(w, s, y0, y1, wide, lintel=True):
        parts.extend([w(s - wide / 2 - .06, s + wide / 2 + .06, y0 - .06, y1 + .06, frame, .05), w(s - wide / 2, s + wide / 2, y0, y1, G, .07), w(s - .04, s + .04, y0, y1, frame, .09), w(s - wide / 2, s + wide / 2, y1 - .62, y1 - .55, frame, .09)])
        if lintel:
            parts.extend([w(s - wide / 2 - .2, s + wide / 2 + .2, y1 + .06, y1 + .32, SHADE, .08), w(s - wide / 2 - .12, s + wide / 2 + .12, y0 - .2, y0 - .06, WORN, .13)])

    for key, w in walls.items():
        long = w.long
        if key in washed:                                                        # the wall painted or plastered over in pale colour
            parts.append(w(0, long, .5, EAVE, WASHED, .025))
        parts.extend([w(0, long, 4.1, 4.25, WORN, .09), w(0, long, EAVE - .3, EAVE - .05, SHADE, .15)])
        parts.extend(w(round(.1 + .34 * k, 2), round(.27 + .34 * k, 2), EAVE - .58, EAVE - .3, SHADE, .11) for k in range(int((long - .2) / .34)))
        if key in ("street", "back"):
            for y0, y1 in FLOORS:
                for s in (long / 2 - 2.4, long / 2 + 2.4):
                    window(w, s, y0, y1, 1.15)
            for s in (long / 2 - .75, long / 2 + .75):
                window(w, s, EAVE + .75, EAVE + 2.0, .8, False)
            rise = (TOP - EAVE) / (long / 2)
            for side in (1, -1):                                                 # the stepped brick course under the slope of the gable
                parts.append(w.shape([(long / 2 + side * (long / 2 - .1), EAVE + .1), (long / 2, TOP - .05), (long / 2, TOP - .4), (long / 2 + side * (long / 2 - .1), EAVE + .1 - .35)][::side], 0, .12, SHADE))
            if key == "street" and "street" in washed:
                parts.append(w.shape([(.2, EAVE), (long - .2, EAVE), (long / 2, EAVE + rise * (long / 2 - .2))], 0, .02, WASHED))
            continue
        if key == outer:
            a, b = (bay[0] - d0, bay[1] - d0) if key == "right" else (d1 - bay[1], d1 - bay[0])
            for lo, hi in ((0, a), (b, long)):
                n = 8; gap = (hi - lo) / n
                for k in range(n):
                    for y0, y1 in FLOORS:
                        window(w, lo + gap * (k + .5), y0, y1, 1.1)
            m = (a + b) / 2
            face = WASHED if key in washed else OCHRE
            parts.append(w(a, b, 0, EAVE + .5, face, .28, -.3))                   # the bay and its stepped parapet
            parts.append(w(a + .75, b - .75, EAVE + .5, EAVE + 1.25, face, .28, -.3))
            parts.append(w(a - .08, b + .08, EAVE + .5, EAVE + .62, WORN, .36, -.36)); parts.append(w(a + .67, b - .67, EAVE + 1.25, EAVE + 1.4, WORN, .36, -.36))
            parts.extend(w(round(a + .1 + .34 * k, 2), round(a + .27 + .34 * k, 2), EAVE - .4, EAVE - .1, SHADE, .37, .28) for k in range(int((b - a - .2) / .34)))
            for y0, y1 in FLOORS:
                for s in (m - .75, m + .75):
                    parts.extend([w(s - .46, s + .46, y0 - .06, y1 + .06, frame, .33, .28), w(s - .4, s + .4, y0, y1, G, .35, .28), w(s - .03, s + .03, y0, y1, frame, .37, .28)])
        else:
            n = round((d1 - d0) / 2.6); gap = (d1 - d0) / n
            for k in range(n):
                for y0, y1 in FLOORS:
                    window(w, gap * (k + .5), y0, y1, 1.1)
    parts.extend(dict(rect_m=[middle - .4, middle + .4, d0 + (d1 - d0) * k - .3, d0 + (d1 - d0) * k + .3], from_m=TOP - .6, to_m=TOP + .9, color=COLORS["chimney"], top="#6f6a64") for k in (.22, .5, .78))
    return parts


def gable(t0, t1, d0, d1):
    return dict(kind="gable", ridge="perpendicular", ridge_m=TOP, rect_m=[t0, t1, d0, d1], overhang_m=.4)


def entries(h):
    out = []
    town, block = writers(out, DATES, VIEW, "Street fronts and yard sides read off Street View of 2012 to 2024")
    low, box, fence, piered, slab, quoins = yard(town, "1 Pułku Ułanów Krechowieckich")
    G, W, B, vine, ridge, loft, deck, pickets, steps, wins, hip, loggia, piers = kit()
    west, east = (0, 15.19, .86, 42.41), (46.7, 61.29, 0, 48.48)
    cream, strip = "#ece7da", "#f7f5ef"
    front, rear = along((15.3, 33.42), (46.55, 33.42)), along((46.55, 44.32), (15.3, 44.32))
    link = []
    for w in (front, rear):
        link += [w(0, w.long, 0, 8.2, cream, .03), w(0, w.long, 3.95, 4.2, strip, .07), w(0, w.long, 7.9, 8.2, strip, .1)]
        for k in range(10):
            s = w.long * (k + .5) / 10
            for y0, y1 in ((1.4, 3.2), (5.0, 6.8)):
                if w is front and y0 < 2 and k in (4, 5):
                    continue
                link += [w(s - .86, s + .86, y0 - .06, y1 + .06, BROWN, .05), w(s - .8, s + .8, y0, y1, G, .07), w(s - .03, s + .03, y0, y1, BROWN, .09)]
    m = 30.95
    link += [slab(m - 2.0, m + 2.0, 32.0, 33.7, 0, 8.25, cream), slab(m - .9, m + .9, 31.94, 32.0, 5.0, 6.8, BROWN), slab(m - .84, m + .84, 31.91, 31.95, 5.06, 6.74, G), slab(m - 2.6, m - 2.2, 30.6, 32.2, 0, 3.6, strip), slab(m + 2.2, m + 2.6, 30.6, 32.2, 0, 3.6, strip), slab(m - 2.6, m + 2.6, 30.6, 32.2, 3.4, 3.8, strip), slab(m - 1.2, m + 1.2, 31.94, 32.0, .5, 2.9, "#5d6b74"), slab(m - .05, m + .05, 31.91, 31.95, .5, 2.9, BROWN),
             *(slab(m - 2.2, m + 2.2, 30.4 - .33 * k, 32.2, -.1, .5 - .12 * k, "#b9b5aa") for k in range(4)), slab(m + 2.6, m + 10, 31.6, 32.9, -.1, .45, "#b9b5aa"), *fence(31.6, BLACK, t0=m + 2.6, t1=m + 10, high=1.4, gap=.4)]
    # the way in from the east: a portal of yellow brick under a brown canopy, flower beds and a flag
    door = along((64.65, 19.58), (64.65, 22.86))
    link += [slab(61.0, 66.4, 18.9, 23.5, 3.2, 3.5, BROWN, SHEET), door(.5, 2.8, .2, 2.7, "#5d6b74", .06), door(1.6, 1.7, .2, 2.7, BROWN, .09), slab(66.0, 66.3, 19.1, 19.4, 0, 3.2, OCHRE), slab(66.0, 66.3, 23.0, 23.3, 0, 3.2, OCHRE), slab(64.65, 67.6, 19.4, 23.0, -.1, .18, "#b9b5aa"),
             slab(69.0, 69.08, 17, 17.08, 0, 8, "#d9d9d6"), slab(69.08, 70.5, 17.02, 17.05, 7.1, 7.5, "#f2f0ea"), slab(69.08, 70.5, 17.02, 17.05, 6.7, 7.1, "#c23b3f"), *foliage([(66, 70, 0, .7)], d=25, size=.4, colors=vine)]
    street = []
    for k in range(17):                                                          # iron bars between brick piers on a low wall
        t = -2 + 4.1 * k
        street += [slab(t - .25, t + .25, -6.25, -5.75, -.1, 1.9, OCHRE), slab(t - .32, t + .32, -6.32, -5.68, 1.9, 2.02, "#4d4844")]
    street += fence(-6, BLACK, t0=-2, t1=63.6, high=1.7, gap=.25, base=WASHED)
    low(WAY, "17", "Hospicjum w dawnych koszarach", "two barrack blocks of yellow brick, twins of the house at Wyszyńskiego 4, end-on to the street: a pair of windows on each floor and twin ones in the gable, toothed cornices, a narrow bay under a stepped parapet in the middle of each outer side, brown sheet roofs; the west block is painted pale on its street end and its outer side. "
        "Between them a plain plastered link with a portal and a ramp, on the east a brick porch under a brown canopy; an iron fence between brick piers.", OCHRE, SHEET, [], eave=EAVE, plinth=.5, drop=("annexes",), walls="brick", anchors=dict(front=[23.0087252, 53.8575973]),
        parts=[gable(*west), gable(*east), dict(kind="gable", ridge="parallel", ridge_m=10.6, rect_m=[15.19, 46.7, 33.59, 44.15], overhang_m=.3), dict(kind="flat", ridge="parallel", ridge_m=3.3, eave_m=3.2, rect_m=[61.29, 64.65, 19.58, 22.86])],
        blocks=[*wing(*west, "left", (19.4, 23.9), BROWN, ("street", "left"), .14), *wing(*east, "right", (19.2, 23.3), BROWN, (), .14), *link, *street], **{k: v for k, v in COLORS.items() if k not in ("wall", "roof", "plinth", "door")})
    out[-1]["name"] = NAME
    return out


def houses(ghost):
    """The two blocks as the army built them, with nothing between them."""
    ring = [(23.0084106, 53.8577991), (23.0081887, 53.8578368), (23.0083643, 53.8581963), (23.0085863, 53.8581586), (23.0086, 53.858155)]
    kx, ky = 65660, 111132
    a, b = ring[1], ring[0]                                                      # the street end of the west block, left to right
    long = hypot((b[0] - a[0]) * kx, (b[1] - a[1]) * ky)
    right = ((b[0] - a[0]) * kx / long, (b[1] - a[1]) * ky / long); inward = (-right[1], right[0])
    at = lambda t, d: (a[0] + (right[0] * t + inward[0] * d) / kx, a[1] + (right[1] * t + inward[1] * d) / ky)  # noqa: E731
    found = []
    for number, name, (t0, t1, d0, d1), outer, bay in ((709, "zachodni", (0, 15.19, 0, 41.55), "left", (18.5, 23.0)), (710, "wschodni", (46.7, 61.29, -.86, 47.62), "right", (18.3, 22.4))):
        wide, deep = t1 - t0, d1 - d0
        g = ghost(number, f"Koszary z żółtej cegły, blok {name} (dziś hospicjum)", at((t0 + t1) / 2, (d0 + d1) / 2), (-inward[0], -inward[1]), wide, deep, {},
                  "One of two barrack blocks of yellow brick at today's ul. 1 Pulku Ulanow Krechowieckich 17 (municipal register of monuments: turn of the 19th and 20th century), drawn after the building that stands, without the link added later.")
        g["entry"].update(recipe="town_house", params=dict(front_at="front", eave_m=EAVE, plinth_m=.5, walls="brick", colors=dict(COLORS, frame="#efe9da"), storeys=[], front=dict(doors=[dict(t_m=wide / 2, width_m=1.5, height_m=2.5, steps=2)]),
                                                           roof=dict(dormers=[], parts=[gable(0, wide, 0, deep)]), blocks=wing(0, wide, 0, deep, outer, (bay[0] - d0 if d0 > 0 else bay[0], bay[1] - d0 if d0 > 0 else bay[1]), "#efe9da")))
        found.append(g)
    return found


def dates():
    return _dates(DATES)
