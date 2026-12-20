"""The Mur Pamięci in the courtyard of Dom Turka, unveiled in July 2023, read off press photographs, the aerial photograph and the scan.
Broad thin plates stand askew one behind another, every free edge torn like paper and standing out before the next plate: a tall row behind, a low one with the names before it.
Frame of the house: t runs along ulica 3 Maja from the courtyard corner (negative towards the neighbour), d away from the street."""
from random import Random

from uzdrowisko import along, plan, slab

PALE, SHADE, LIGHT, INK = "#c9c5ba", "#bcb8ad", "#dad7cd", "#6f6c65"


def mur_pamieci():
    rnd, out = Random(1945), []
    bend = lambda d: max(0.0, d - 11.5) ** 2 * .021          # the far end swings gently into the courtyard

    def plate(a, b, high, color, rise=.1):
        """One plate from its hidden end a to the torn edge b; its top climbs a little towards the edge."""
        w = along(a, b); body = w.long - .16
        out.append(w.shape([(0, 0), (body, 0), (body, high), (0, high - rise)], -.035, .035, color, LIGHT))
        y = 0.0
        while y < high - .02:      # the tear
            step = min(high - y, rnd.uniform(.14, .34)); reach = body + rnd.uniform(.03, .17); other = reach + rnd.uniform(-.06, .06)
            out.append(w.shape([(body - .01, y), (reach, y), (other, y + step), (body - .01, y + step)], -.035, .035, color, LIGHT)); y += step
        return w

    d, k = 3.9, 0
    while d < 18.0:
        x = bend(d); color = PALE if k % 2 else SHADE
        if d < 14.6:
            plate((-12.8 + x, d - .35), (-11.95 + x, d + .55), 4.5 - .155 * (d - 3.9), color)
        w = plate((-12.25 + x, d - .5), (-11.2 + x, d + .45), 2.3 - .042 * (d - 3.9), color)
        out += [w(.45, 1.08, y, y + .055, INK, .06, .03) for y in [.75 + .125 * j for j in range(8 if k % 3 else 5)]]      # the bars of names
        d += .88; k += 1
    # the smooth plate that closes the row, with the dedication and the sign of Fighting Poland
    curve = [(-11.35 + bend(q) , q) for q in (18.0, 19.2, 20.4)] + [(-8.8, 21.5), (-7.6, 22.3), (-6.2, 22.9), (-4.7, 23.3)]
    for a, b in zip(curve, curve[1:]):
        w = along(a, b); out.append(w(0, w.long + .02, 0, 1.62, PALE, .05, -.05, LIGHT))
    w = along(curve[4], curve[5]); out += [w(.1, x, y, y + h, INK, .07, .05) for x, y, h in ((1.35, 1.25, .12), (.8, 1.02, .12), (1.35, .82, .06), (1.35, .7, .06), (1.1, .58, .06))]
    w = along(curve[5], curve[6])
    strokes = (((.8, .42), (.8, 1.42)), ((.8, 1.42), (1.12, 1.34)), ((1.12, 1.34), (1.12, 1.08)), ((1.12, 1.08), (.8, 1.0)), ((.42, .82), (.52, .52)), ((.52, .52), (.8, .42)), ((.8, .42), (1.08, .52)), ((1.08, .52), (1.18, .82)))
    for (x0, y0), (x1, y1) in strokes:
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5; px, py = -(y1 - y0) / n * .04, (x1 - x0) / n * .04
        out.append(w.shape([(x0 + px, y0 + py), (x1 + px, y1 + py), (x1 - px, y1 - py), (x0 - px, y0 - py)], .05, .075, "#55524c"))
    # grass at the foot of the wall and granite slabs with short strips of light let into them
    foot = [(-11.1 + bend(q), q) for q in (3.4, 7, 11.5, 14, 16, 18, 20)]
    for (t0, d0), (t1, d1) in zip(foot, foot[1:]):
        out.append(plan([(t0 - .4, d0), (t0 + .75, d0), (t1 + .75, d1), (t1 - .4, d1)], -.2, .11, "#6f9a45"))
        out.append(plan([(t0 + .75, d0), (-.8, d0), (-.8, d1), (t1 + .75, d1)], -.2, .09, "#c4c3bf"))
    for j in range(26):
        q = 8 + 11.5 * j / 26; t = rnd.uniform(-8.2 + bend(q), -3.2); out.append(slab(t, t + rnd.uniform(.5, 1.1), q, q + .07, 0, .115, "#f7efcf"))
    return out
