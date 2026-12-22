"""The shops and signs of the town's own Społem cooperative, the only shops whose signs are drawn (the owner of the site asked for them).

The scripts are centre lines traced from photographs, in picture points, one list for each letter or part of one; `script` turns
them into metres. A visitor's photograph of December 2026 shows Jedynka at night: the letters and the line under the red band shine
yellow, the flat mark stays dark. One of June 2015 shows the red neon of the bistro Ptyś. That the raised letters of the other shops
glow as well was told by the owner of the site on 2026-12-22 and is not verified; how strong the light is, is an estimate everywhere.
Flat marks and letters printed on a panel stay dark."""

SOURCE = {"name": "Społem Augustów, the cooperative's own photographs of its shops, about 2022 (visual reference only)", "url": "https://spolem.augustow.pl/sklepy/",
          "license": "(c) Społem Augustów; consulted as reference", "date": "2022-09", "status": "Observed"}
OWNER = {"name": "Street View of ul. Młyńska, September 2024 (screenshot supplied by the site's owner; visual reference only, not redistributed)",
         "url": "https://www.google.com/maps", "license": "(c) Google; consulted as reference", "date": "2024-09", "status": "Observed"}

JEDYNKA = [
    [(496, 364), (478, 366), (463, 358), (459, 342), (468, 324), (485, 312), (502, 309), (517, 316), (520, 333), (512, 358), (495, 402), (480, 440), (463, 463), (442, 473), (420, 473), (403, 462),
     (398, 445), (406, 426), (425, 412), (450, 407), (480, 406), (511, 404)],
    [(536, 388), (557, 387), (572, 378), (577, 367), (567, 360), (551, 363), (536, 376), (529, 392), (535, 405), (552, 409), (578, 407)],
    [(645, 372), (643, 361), (630, 359), (612, 368), (598, 385), (596, 399), (608, 407), (625, 402), (640, 386), (645, 372)], [(682, 303), (660, 356), (643, 392), (646, 405), (667, 405)],
    [(704, 354), (690, 378), (684, 395), (692, 405), (708, 402), (724, 390)], [(743, 353), (725, 393), (706, 440), (690, 460), (669, 468), (649, 465), (640, 452), (650, 434), (674, 424), (700, 423), (735, 423)],
    [(753, 405), (766, 376), (778, 356)], [(766, 376), (784, 360), (802, 353), (813, 361), (809, 378), (798, 394), (803, 405), (830, 401)],
    [(893, 293), (866, 352), (840, 406)], [(921, 349), (862, 374)], [(872, 371), (897, 404)],
    [(990, 346), (978, 372), (970, 390), (976, 400), (994, 397)], [(984, 354), (966, 348), (945, 353), (926, 370), (922, 388), (932, 399), (948, 396), (966, 380), (980, 358)]]
DELIKATESY = [
    [(177, 197), (192, 197), (206, 196), (217, 189), (224, 178), (225, 166), (221, 158), (211, 156), (200, 156)], [(207, 159), (193, 195)],
    [(232, 180), (243, 179), (245, 173), (240, 171), (234, 175), (230, 182), (231, 188), (237, 190), (246, 188)], [(268, 155), (254, 186), (257, 190), (262, 188)],
    [(277, 172), (269, 186), (271, 190), (278, 189)], [(279.6, 162), (280.4, 162)], [(299, 155), (285, 190)], [(304, 172), (292, 180)], [(294, 179), (302, 189)],
    [(330, 172), (325, 186), (327, 190), (332, 189)], [(327, 175), (319, 172), (312, 180), (313, 188), (320, 188), (327, 178)], [(350, 163), (341, 186), (344, 190), (349, 188)], [(339, 172), (353, 172)],
    [(357, 181), (369, 179), (372, 173), (367, 171), (360, 175), (356, 183), (358, 189), (365, 190), (374, 188)], [(383, 178), (388, 166), (388, 166), (394, 176), (394, 184), (388, 188), (380, 188)],
    [(411, 171), (403, 183), (405, 188), (413, 187)], [(424, 170), (414, 195), (408, 205), (401, 208), (394, 204), (395, 198), (404, 194), (421, 193)],
    # Mięsne
    [(456, 186), (466, 186), (470, 180), (482, 151), (482, 151), (486, 167), (501, 151), (501, 151), (489, 183), (492, 186), (499, 185)], [(517, 170), (510, 184), (512, 186), (519, 185)], [(519.6, 158), (520.4, 158)],
    [(526, 179), (541, 177), (542, 172), (536, 169), (528, 173), (526, 181), (529, 186), (537, 187), (544, 185)], [(540, 187), (536, 192), (540, 194)],
    [(554, 177), (558, 166), (558, 166), (564, 175), (564, 183), (557, 187), (551, 187)], [(573, 186), (580, 170)], [(577, 176), (584, 169), (591, 170), (591, 177), (586, 184), (589, 187), (597, 185)],
    [(603, 179), (617, 177), (619, 171), (613, 169), (605, 173), (602, 181), (605, 186), (612, 187), (621, 185)]]
MARK = [
    [(1718, 476), (1706, 474), (1699, 480), (1690, 497), (1674, 535), (1662, 552), (1648, 558), (1632, 553), (1619, 537), (1617, 517), (1620, 497), (1630, 485), (1645, 481), (1670, 485), (1700, 490), (1718, 491)],
    [(1701, 494), (1681, 557), (1681, 557), (1886, 579)], [(1757, 482), (1885, 499)],
    [(1718, 491), (1729, 495), (1736, 508), (1739, 525), (1734, 540), (1722, 545), (1709, 540), (1701, 525), (1700, 508), (1707, 495), (1718, 491)],
    [(1761, 496), (1772, 501), (1780, 514), (1782, 531), (1777, 545), (1765, 550), (1752, 543), (1744, 528), (1744, 511), (1751, 499), (1761, 496)],
    [(1806, 492), (1788, 543), (1791, 552), (1800, 548), (1812, 537), (1836, 519), (1850, 509), (1857, 511), (1857, 519), (1843, 558)],
    [(1836, 517), (1829, 506), (1820, 504), (1809, 512), (1806, 527), (1810, 547), (1821, 555), (1832, 553), (1839, 545), (1841, 536)],
    [(1857, 519), (1866, 511), (1872, 516), (1857, 559)], [(1871, 519), (1880, 511), (1883, 518), (1880, 530), (1873, 549), (1876, 559), (1886, 562)]]


def script(lines, place, line_d, width, color, side=None, light=None, depth=(0.0, 0.1), step=0.05):
    """A sign of the traced `lines`: `place` turns picture points into (metres along the front, height)."""
    return dict(line_m=[[0, line_d], [60, line_d]], depth_m=list(depth), width_m=width, step_m=step, color=color, side=side or color, **({"light": light} if light else {}),
                strokes_m=[[[round(v, 3) for v in place(x, y)] for x, y in line] for line in lines])


VISITOR = {"name": "Google Maps, a visitor's photograph of ul. Młyńska 5 at night, December 2026 (looked at in a browser; visual reference only, not copied)",
           "url": "https://www.google.com/maps", "license": "(c) its author; consulted as reference", "date": "2026-12", "status": "Observed"}
GOLD = dict(color="#dc9a1c", side="#33261a", light=dict(color="#ffcb24", strength=1.2))
AMBER = dict(color="#d98a1a", side="#33261a", light=dict(color="#ffa61f", strength=0.85))      # told, not seen


def mark(t0, low, line_d, size=1.0, color="#8e1f26", neon=False):
    """The old Społem mark, 1.96 m long at size 1: dark red and flat on its panel, or a red tube of glass."""
    def place(x, y):
        return t0 + (x - 1613) * 0.00708 * size, low + (569 - (y - 0.12 * (x - 1750))) * 0.0056 * size

    if not neon:
        return script(MARK, place, line_d, 0.05 * size, color, depth=(0.0, 0.012))
    sign = script(MARK, place, line_d, 0.05, color, depth=(0.0, 0.03))
    del sign["color"], sign["side"]
    return dict(sign, tube=dict(radius_m=0.012, sides=4, color="#c97a72", light=dict(color="#ff2a14", strength=2.2)))


def pavilion(o):
    """Młyńska 5: Delikatesy Mięsne in the left half and Jedynka in the right one, behind one front of panels under a red band."""
    light, white, dark, red, joint, steel, glass = "#b3b8bd", "#dfe5e9", "#575a5b", "#c4202b", "#3b3d3e", "#a9b0b6", "#39434a"
    d = 1.3
    box = lambda *a: o.box("front", d, *a)  # noqa: E731
    left, right, meat, first = 5.3, 38.4, 11.56, 35.3
    box(left, right, 0, 0.05, 0.1, 2.43, light)
    box(left, right, 0, 0.05, 2.43, 2.88, dark)
    box(left, right, 0, 0.05, 2.88, 3.7, white)
    for a, b in ((9.04, 14.19), (32.8, 37.8)):
        box(a, b, 0, 0.065, 0.1, 3.7, dark)
    for t in (5.83, 6.83, 9.04, 14.19, 16.48, 18.55, 20.6, 22.1, 26.5, 28.9, 32.8, 37.8):
        box(t - 0.012, t + 0.012, 0, 0.085, 0.1, 3.7, joint)
    for a, b, y in ((left, right, 2.88), (left, 6.83, 1.27), (16.48, 20.6, 1.27), (26.5, 28.9, 1.27), (9.04, 14.19, 1.27), (32.8, 37.8, 1.27), (9.04, 14.19, 2.43), (32.8, 37.8, 2.43)):
        box(a, b, 0, 0.08, y - 0.012, y + 0.012, joint)
    # The red band runs forward of the wall and round both ends, over a thin ochre line.
    for a, b, c, e in ((4.95, 38.75, 0.95, 1.6), (4.95, 5.35, 1.6, 11.7), (38.35, 38.75, 1.6, 11.7)):
        o.block(a, b, c, e, 3.78, 4.75, red, "#8c8e90")
        o.block(a + 0.05, b - 0.05, c + 0.05, e, 3.7, 3.78, "#8a5a1e")      # a line of light at night
        o.j.blocks[-1]["light"] = dict(color="#ffc814", strength=1.3)
    for t in (5.66, 6.7, 9.0, 11.53, 14.2, 16.5, 18.6, 20.7, 22.9, 25.1, 27.3, 29.3, 31.4, 33.6, 36.1, 38.2):
        o.box("front", 0.95, t - 0.012, t + 0.012, 0, 0.012, 3.78, 4.75, "#7d141c")
    # Windows in dark bays; the pictures behind the glass are plain fields of colour.
    for a, b, low, fields in ((6.83, 9.04, 0.65, ("#c9b73a", "#c9b73a")), (14.19, 16.48, 0.5, ("#6f5a48", "#b9b39a")), (22.1, 26.5, 0.55, ("#c9c79a", "#cdc9b0", "#8fa7ad")), (28.9, 32.8, 0.55, ("#a8c4cc", "#a5713f", "#c08a4a"))):
        box(a, b, 0, 0.075, low, 2.43, dark)
        box(a, b, 0, 0.16, low - 0.14, low, steel)
        wide = (b - a - 0.15) / len(fields)
        for k, color in enumerate(fields):
            t0, t1 = a + 0.1 + k * wide, a + 0.1 + (k + 1) * wide - 0.3
            box(t0 - 0.05, t1 + 0.05, 0, 0.09, low + 0.02, 2.4, steel)
            box(t0, t1, 0, 0.1, low + 0.08, 2.35, glass)
            box(t0 + 0.03, t1 - 0.03, 0, 0.112, low + 0.1, 1.9, color)
        for t in (a + 0.05, (a + b) / 2, b - 0.05):
            box(t - 0.02, t + 0.02, 0.1, 0.14, low, low + 0.5, steel)
        for y in (low + 0.2, low + 0.46):
            box(a + 0.05, b - 0.05, 0.11, 0.13, y - 0.012, y + 0.012, steel)
    box(20.6, 21.9, 0, 0.08, 1.85, 2.4, glass)
    for t in (meat, first):
        # A double door of grey aluminium under a red portal like a gable.
        box(t - 1.04, t + 1.04, 0, 0.09, 0, 2.14, steel)
        for a, b in ((-0.95, -0.07), (0.07, 0.95)):
            box(t + a, t + b, 0, 0.105, 0.95, 2.04, glass)
        box(t + 0.08, t + 0.12, 0.1, 0.16, 1.0, 1.35, "#e8ebec")
        for outline in ([(-1.92, 2.14), (-1.5, 2.14), (-1.5, 2.55), (-1.92, 2.7)], [(1.5, 2.14), (1.92, 2.14), (1.92, 2.7), (1.5, 2.55)],
                        [(-1.92, 2.7), (-1.5, 2.55), (0, 3.08), (0, 3.45)], [(0, 3.08), (1.5, 2.55), (1.92, 2.7), (0, 3.45)]):
            o.block(t - 1.92, t + 1.92, d - 0.6, d, 2.14, 3.45, red)
            o.j.blocks[-1].update(shape="panel", line_m=[[round(t, 3), d], [round(t + 1, 3), d]], outline_m=[list(p) for p in outline], reach_m=[0.05, 0.62])
    return [script(JEDYNKA, lambda x, y: (first - 1.87 + (x - 390) * 0.0058, 4.77 - (y + 0.022 * (x - 700) - 280) * 0.0058), 0.95, 0.115, step=0.06, depth=(0.02, 0.14), **GOLD),
            script(DELIKATESY, lambda x, y: (meat + (x - 409.6) * 0.0164, 4.75 - (y + 0.018 * (x - 400) - 145.5) * 0.0164), 0.95, 0.112, step=0.06, depth=(0.02, 0.14), **GOLD),
            mark(6.95, 3.05, d - 0.05), mark(30.0, 3.05, d - 0.05)]


# Fat capitals with slab feet on a grid of 4 by 6, as strokes with square ends.
def _foot(x, y, half=1.0):
    return [(x - half, y), (x + half, y)]


SLABS = {
    "D": [[(0.7, 0), (0.7, 6)], [(-0.2, 0), (2.2, 0), (3.6, 1.2), (3.9, 3), (3.6, 4.8), (2.2, 6), (-0.2, 6)]],
    "E": [[(0.7, 0), (0.7, 6)], [(-0.2, 0), (3.8, 0), (3.8, 0), (3.8, 1.3)], [(-0.2, 6), (3.6, 6), (3.6, 6), (3.6, 4.8)], [(0.7, 3.1), (2.5, 3.1)]],
    "L": [[(0.7, 0), (0.7, 6)], [(-0.2, 0), (3.8, 0), (3.8, 0), (3.8, 1.5)], _foot(0.8, 6)], "I": [[(1, 0), (1, 6)], _foot(1, 0), _foot(1, 6)],
    "K": [[(0.7, 0), (0.7, 6)], [(3.5, 6), (0.9, 3)], [(1.7, 3.7), (3.7, 0)], _foot(0.7, 0, 0.9), _foot(0.7, 6, 0.9), _foot(3.6, 0, 0.7), _foot(3.4, 6, 0.7)],
    "A": [[(0.4, 0), (2, 6)], [(2, 6), (3.6, 0)], [(1, 2), (3.1, 2)], _foot(0.4, 0, 0.7), _foot(3.6, 0, 0.7)],
    "T": [[(2, 0), (2, 6)], [(0.1, 4.7), (0.1, 6), (0.1, 6), (3.9, 6), (3.9, 6), (3.9, 4.7)], _foot(2, 0)],
    "S": [[(3.6, 4.5), (3, 5.7), (1.9, 6), (0.6, 5.5), (0.5, 4.2), (1.7, 3.3), (3, 2.7), (3.7, 1.7), (3.2, 0.4), (1.9, 0), (0.7, 0.4), (0.2, 1.5)]],
    "Y": [[(0.3, 6), (2, 3)], [(3.7, 6), (2, 3)], [(2, 3), (2, 0)], _foot(2, 0), _foot(0.4, 6, 0.7), _foot(3.6, 6, 0.7)],
    "H": [[(0.7, 0), (0.7, 6)], [(3.5, 0), (3.5, 6)], [(0.7, 3.1), (3.5, 3.1)], _foot(0.7, 0, 0.8), _foot(0.7, 6, 0.8), _foot(3.5, 0, 0.8), _foot(3.5, 6, 0.8)],
    "O": [[(2, 6), (0.6, 5.1), (0.1, 3), (0.6, 0.9), (2, 0), (3.4, 0.9), (3.9, 3), (3.4, 5.1), (2, 6)]],
    "Ż": [[(0.2, 4.8), (0.2, 6), (0.2, 6), (3.6, 6), (3.6, 6), (0.2, 0), (0.2, 0), (3.8, 0), (3.8, 0), (3.8, 1.2)], [(1.9, 7.4), (2.0, 7.4)]]}


SLABS.update({
    "M": [[(0.5, 0), (0.7, 6)], [(0.7, 6), (2, 2)], [(2, 2), (3.3, 6)], [(3.3, 6), (3.5, 0)], _foot(0.5, 0, 0.6), _foot(3.5, 0, 0.6), _foot(0.5, 6, 0.4), _foot(3.5, 6, 0.4)],
    "R": [[(0.7, 0), (0.7, 6)], [(-0.2, 6), (2.3, 6), (3.5, 5.3), (3.5, 3.8), (2.3, 3), (0.7, 3)], [(2, 3), (3.7, 0)], _foot(0.7, 0, 0.9), _foot(3.8, 0, 0.5)],
    "B": [[(0.7, 0), (0.7, 6)], [(-0.2, 6), (2.3, 6), (3.3, 5.4), (3.3, 3.8), (2.3, 3.2), (0.7, 3.2)], [(2.3, 3.2), (3.7, 2.5), (3.7, 0.8), (2.4, 0), (-0.2, 0)]],
    "P": [[(0.7, 0), (0.7, 6)], [(-0.2, 6), (2.3, 6), (3.6, 5.2), (3.6, 3.5), (2.3, 2.7), (0.7, 2.7)], _foot(0.7, 0)],
    "W": [[(0.2, 6), (1.1, 0)], [(1.1, 0), (2, 5)], [(2, 5), (2.9, 0)], [(2.9, 0), (3.8, 6)], _foot(0.2, 6, 0.6), _foot(3.8, 6, 0.6)],
    "C": [[(3.7, 4.3), (3.2, 5.5), (2, 6), (0.7, 5.2), (0.1, 3), (0.7, 0.8), (2.1, 0), (3.3, 0.6), (3.8, 1.6)], [(3.7, 6), (3.7, 4.3)]]})
# The rounded capitals of ALDONA, without feet.
ROUND = {"A": [[(0.2, 0), (2, 6), (2, 6), (3.8, 0)], [(1, 1.9), (3, 1.9)]], "L": [[(0.5, 6), (0.5, 0), (0.5, 0), (3.5, 0)]], "D": [[(0.5, 0), (0.5, 6), (0.5, 6), (2, 6), (3.7, 4.8), (3.7, 1.2), (2, 0), (0.5, 0)]],
         "O": SLABS["O"], "N": [[(0.4, 0), (0.4, 6), (0.4, 6), (3.6, 0), (3.6, 0), (3.6, 6)]]}


def slabs(text, t0, t1, low, high, line_d, width=0.13, look=None, lean=0.0, glyphs=SLABS, depth=(0.03, 0.14), square=True):
    """Raised capitals from t0 to t1, one square box after another; `lean` slants them."""
    look = look or dict(color="#e6bd1c", side="#2b2a26", light=dict(color="#ffc21f", strength=0.9))
    pitch = sum(2.4 if c == " " else 3.4 if c == "I" else 5.4 for c in text) - 1.4
    wide, tall, x, strokes = (t1 - t0) / pitch, (high - low) / 6, 0.0, []
    for c in text:
        for line in glyphs.get(c, ()):
            strokes.append(dict(points_m=[[round(t0 + (x + a) * wide + lean * b * tall, 3), round(low + b * tall, 3)] for a, b in line], **({"square": True} if square else {})))
        x += 2.4 if c == " " else 3.4 if c == "I" else 5.4
    return dict(line_m=[[0, line_d], [60, line_d]], depth_m=list(depth), width_m=width, step_m=0.1, strokes_m=strokes, **look)


PTYS = [
    [(108, 177), (88, 172), (76, 150), (88, 118), (125, 98), (165, 98), (190, 118), (188, 148), (165, 172), (135, 184)], [(163, 78), (150, 120), (135, 180), (124, 242)],
    [(80, 263), (124, 242), (180, 210), (222, 187)], [(247, 110), (232, 160), (218, 215), (222, 240), (240, 245), (270, 228), (302, 205)], [(213, 135), (277, 135)],
    [(327, 125), (308, 175), (298, 215), (305, 240), (325, 247), (350, 235), (366, 212)], [(398, 128), (375, 190), (355, 250), (340, 285), (315, 298), (288, 293)],
    [(366, 214), (420, 180), (485, 137), (508, 165), (520, 195), (510, 222), (480, 238), (450, 228), (436, 208)], [(520, 82), (503, 112)]]


def ptys():
    """The neon of the bistro at 3 Maja 21: (blocks, signs, glows, stacks). Its red shines on the wall and on the rolled canopy above."""
    from math import cos, pi, sin

    red = dict(color="#ff1a08", strength=0.9)
    sign = script(PTYS, lambda x, y: (5.28 + x / 179.5, 0.3 + 0.93 * (4.83 - y / 179.5)), 0.34, 0.12, "#cfd3d6", "#565b60", red, depth=(0.03, 0.17))
    sign["tube"] = dict(radius_m=0.016, sides=5, color="#b5493f", out_m=0.19, light=dict(color="#ff9a5a", strength=4))
    blocks = []

    def add(rect, low, high, color, **more):
        blocks.append(dict(rect_m=[round(v, 3) for v in rect], from_m=round(low, 3), to_m=round(high, 3), color=color, top=color, **more))

    # A quarter of a drum of sheet steel, its seams, and a dark edge on top.
    curve = [(5.2 + 1.55 * (1 - cos(pi / 2 * k / 7)), 0.4 - 1.65 * sin(pi / 2 * k / 7)) for k in range(8)]
    for (low, a), (high, b) in zip(curve, curve[1:]):
        for k in range(10):
            t0, t1 = -0.6 + 1.52 * k, -0.6 + 1.52 * (k + 1) - 0.025
            add((t0, t1, min(a, b), 1.4), low, high, "#7f858b", shape="loft", axis="y", ends_m=[[t0, t1, round(a, 3), 1.4], [t0, t1, round(b, 3), 1.4]], lit_by=["neon"], cell_m=0.4)
    add((-0.55, 14.55, 1.35, 3.2), 5.2, 6.75, "#4d5156")
    add((-0.6, 14.6, -1.28, 3.2), 6.75, 6.95, "#26282a")
    add((0, 14.0, 0.3, 0.45), 4.62, 5.2, "#d5d8da")
    # The panels behind the sign: a bare sheet that catches its glow.
    add((3.97, 10.0, 0.345, 0.36), 3.05, 4.6, "#a3a9ad", shape="panel", line_m=[[3.97, 0.36], [10.0, 0.36]], outline_m=[[0, 3.05], [6.03, 3.05], [6.03, 4.6], [0, 4.6]], reach_m=[0, 0], lit_by=["halo"], cell_m=0.2)
    for a, b in ((3.5, 3.97), (10.0, 10.5)):
        add((a, b, 0.1, 0.45), 0.3, 4.62, "#8a9095")
    glows = dict(neon=dict(color="#ff2410", strength=1.1, signs=[0]), halo=dict(color="#ff2410", strength=0.13, signs=[0], out_m=0.45))
    glass = [dict(side="front", at_m=t, sill_m=y, height_m=h, width_m=w) for t, w, y, h in ((5.05, 1.15, 0.75, 1.75), (8.95, 1.15, 0.75, 1.75), (5.05, 1.15, 2.55, 0.42), (7.0, 2.5, 2.55, 0.42), (8.95, 1.15, 2.55, 0.42))]
    glass.append(dict(side="front", at_m=7.0, kind="door", sill_m=0.3, height_m=2.2, width_m=2.4, color="#c3c8cb"))
    for t in (5.95, 7.15):
        add((t, t + 0.9, 0.24, 0.3), 1.3, 2.38, "#44545d")
    return blocks, [sign], glows, glass


def borki(o):
    """Nowomiejska 83: a dark stone wall under a high pale band, a red portal, and a neon mark over the door."""
    band, stone, red, steel, glass, joint = "#c9ccd0", "#625f5d", "#b3202a", "#aeb4b9", "#39434a", "#6f7376"
    box = lambda *a: o.box("front", 0, *a)  # noqa: E731
    box(0, 18.6, 0, 0.05, 0, 3.2, stone)
    for a, b in ((0, 1.0), (5.9, 6.6)):
        box(a, b, 0, 0.08, 0.15, 3.2, band)
    o.block(-0.95, 19.4, -0.95, 0.5, 3.15, 5.6, band, "#8c8e90")
    o.block(-0.95, 0.1, 0.5, 20.9, 3.15, 5.6, band, "#8c8e90")
    o.block(18.6, 29.9, 5.3, 6.4, 2.95, 4.9, "#a4a9af", "#8c8e90")
    o.block(29.1, 29.9, 6.4, 20.9, 2.95, 4.9, "#a4a9af", "#8c8e90")
    for t in (1.4, 4.85, 8.2, 11.45, 14.6, 17.55):
        o.box("front", -0.95, t - 0.012, t + 0.012, 0, 0.012, 3.15, 5.6, joint)
    o.box("front", -0.95, -0.95, 19.4, 0, 0.012, 4.42, 4.445, joint)
    for a, b, y0, y1 in ((1.0, 1.85, 0, 3.15), (5.05, 5.9, 0, 3.15), (1.0, 5.9, 2.8, 3.15)):      # the portal
        box(a, b, 0, 0.9, y0, y1, red)
    box(1.85, 5.05, 0, 0.1, 0.05, 2.8, steel)
    for a, b in ((1.93, 2.75), (2.85, 3.42), (3.5, 4.07), (4.17, 4.98)):
        box(a, b, 0, 0.115, 0.2, 2.1, glass)
    box(1.93, 4.98, 0, 0.115, 2.22, 2.75, "#20262a")
    for a, b in ((7.1, 8.5), (9.1, 10.5), (11.1, 12.4), (13.05, 14.3), (14.95, 16.15), (16.8, 17.95)):
        box(a - 0.06, b + 0.06, 0, 0.09, 2.04, 2.93, "#d9dcde")
        box(a, b, 0, 0.1, 2.1, 2.87, glass)
    for a in (20.5, 23.5, 26.5):
        o.box("front", 6.2, a, a + 1.3, 0, 0.08, 2.0, 2.7, glass)
    return [slabs("MARKET BORKI", 3.9, 15.2, 3.87, 4.85, -0.95, width=0.19, look=AMBER), mark(2.75, 2.27, -0.12, size=0.75, neon=True)]


def aldona(o):
    """Malinowa 1: light panels under a red band, a red frame round the door and windows, printed letters lit by lamps from above."""
    light, dark, red, steel, glass, joint = "#b9bec3", "#66696b", "#c9202b", "#aeb4b9", "#39434a", "#3b3d3e"
    box = lambda *a: o.box("front", 0, *a)  # noqa: E731
    box(0, 13.5, 0, 0.05, 0.45, 3.03, light)
    box(0, 13.5, 0, 0.05, 3.03, 3.43, dark)
    o.block(-0.4, 13.9, -0.4, 0.3, 3.43, 4.65, red, "#8c8e90")
    for a, b, c, e in ((-0.4, 0.05, 0.3, 10.7), (13.45, 13.9, 0.3, 10.7)):
        o.block(a, b, c, e, 3.43, 4.65, red, "#8c8e90")
    for t in (0.95, 4.05, 7.0, 9.9, 12.55):
        o.box("front", -0.4, t - 0.012, t + 0.012, 0, 0.01, 3.43, 4.65, "#7d141c")
    for t in (1.1, 12.55):
        box(t - 0.012, t + 0.012, 0, 0.065, 0.45, 3.43, joint)
    for a, b, y in ((0, 3.05, 2.17), (0, 3.05, 1.32), (9.65, 13.5, 2.17), (9.65, 13.5, 1.32)):
        box(a, b, 0, 0.065, y - 0.012, y + 0.012, joint)
    for a, b, y0, y1 in ((3.05, 3.5, 0.45, 3.03), (9.27, 9.65, 0.45, 3.03), (3.05, 9.65, 2.65, 3.03)):
        box(a, b, 0, 0.09, y0, y1, red)
    box(3.5, 5.3, 0, 0.08, 0.45, 2.65, steel)
    for a, b in ((3.6, 4.5), (4.62, 5.2)):
        box(a, b, 0, 0.095, 1.4, 2.55, glass)
    for a, b, color in ((5.54, 6.83, "#b8a98e"), (7.07, 8.2, "#8fa86a"), (8.45, 9.23, "#b08a62")):
        box(a - 0.06, b + 0.06, 0, 0.08, 1.34, 2.65, "#dfe2e4")
        box(a, b, 0, 0.09, 1.4, 2.6, glass)
        box(a + 0.1, b - 0.1, 0, 0.1, 1.5, 2.45, color)
    # Steps to the door and a ramp with rails along the front.
    for k in range(4):
        o.block(-0.5, 5.3, -1.6 - 0.32 * (3 - k), 0, -0.4, 0.45 - 0.11 * (3 - k), "#4a4c4e", "#a9a6a1")
    for k in range(6):
        o.block(5.3 + 1.4 * k, 6.7 + 1.4 * k, -1.5, 0, -0.4, 0.42 - 0.075 * k, "#5b5d5f", "#a9a6a1")
    for a, b, d, y in ((5.4, 13.7, -1.45, 0.0), (-0.45, 5.2, -0.05, 0.0)):
        n = 6 if a > 0 else 0
        for k in range(n):
            t, low = a + (b - a) * k / n, 0.42 - 0.075 * k
            o.block(t, t + (b - a) / n, d - 0.02, d + 0.02, low + 0.85, low + 0.89, steel)
            o.block(t, t + 0.04, d - 0.02, d + 0.02, low, low + 0.87, steel)
    for t in (0.6, 3.0, 5.3, 7.7):          # the lamps over the band
        o.block(t, t + 0.03, -0.95, -0.1, 4.95, 4.98, "#5a5d60")
        o.block(t, t + 0.03, -0.12, -0.09, 4.6, 4.98, "#5a5d60")
        o.block(t - 0.06, t + 0.09, -1.02, -0.88, 4.82, 4.95, "#5a5d60")
    flat = lambda width, color, out: slabs("ALDONA", 2.15, 6.65, 3.72, 4.35, -0.4, width=width, look=dict(color=color, side=color), glyphs=ROUND, depth=(0.0, out), square=False)  # noqa: E731
    return [flat(0.38, "#efe9da", 0.012), flat(0.32, "#2a2624", 0.024), flat(0.22, "#e39a2c", 0.036), mark(0.5, 2.33, -0.05, size=1.06)]


def lipowiec(o):
    """Turystyczna 35: yellow plaster over green glazed brick, a green sheet eave, cream letters and the cooperative's globe."""
    plaster, brick, sheet, steel, glass = "#d9b56e", "#3f4a3c", "#2f5a3f", "#dfe2e4", "#39434a"
    for a, b, d in ((0, 13.3, 4.05), (13.3, 32.2, 1.8), (32.2, 43.8, 0)):
        o.box("front", d, a, b, 0, 0.05, 0, 1.25, brick)
        roof = sheet if a < 32 else "#2d63a0"
        o.block(a - (0.3 if a else 0.3), b + (0.0 if b < 40 else 0.3), d - 0.35, d + 0.9, 3.1, 4.35, roof, roof)
        for k in range(int((b - a) / 0.6)):
            o.box("front", d - 0.35, a + 0.6 * k, a + 0.6 * k + 0.03, 0, 0.015, 3.1, 4.35, "#27493a" if a < 32 else "#26527f")
    o.box("right", 43.8, 0, 10.9, 0, 0.05, 0, 1.25, brick)
    o.box("left", 0, 4.05, 18.8, 0, 0.05, 0, 1.25, brick)
    d = 1.8
    o.box("front", d, 15.1, 17.9, 0, 0.09, 2.35, 2.95, brick)
    o.box("front", d, 15.1, 17.9, 0, 0.09, 0.05, 2.35, steel)
    for a, b in ((15.2, 16.0), (16.1, 16.95), (17.0, 17.8)):
        o.box("front", d, a, b, 0, 0.105, 0.95, 2.25, glass)
    for a, b, low, high, color in ((19.25, 21.1, 0.65, 2.65, "#c9a36a"), (21.9, 23.6, 0.65, 2.65, "#a98a68"), (24.35, 25.9, 2.05, 2.6, None), (26.6, 28.2, 2.05, 2.6, None), (29.5, 30.9, 2.05, 2.6, None)):
        o.box("front", d, a - 0.07, b + 0.07, 0, 0.08, low - 0.07, high + 0.07, steel)
        o.box("front", d, a, b, 0, 0.09, low, high, glass)
        if color:
            o.box("front", d, a + 0.12, b - 0.12, 0, 0.1, low + 0.12, high - 0.12, color)
    for a in (2.0, 6.0, 10.4):
        o.box("front", 4.05, a, a + 1.5, 0, 0.09, 1.0, 2.7, steel)
        o.box("front", 4.05, a + 0.08, a + 1.42, 0, 0.1, 1.08, 2.62, "#5f8f80")
    for a in (33.0, 36.5, 40.0):
        o.box("front", 0, a, a + 2.8, 0, 0.09, 0.6, 2.7, steel)
        o.box("front", 0, a + 0.08, a + 2.72, 0, 0.1, 0.68, 2.62, glass)
    from math import cos, pi, sin
    line = d - 0.45
    ring = lambda r, n=20: [[round(14.25 + r * cos(2 * pi * k / n), 3), round(4.62 + r * sin(2 * pi * k / n), 3)] for k in range(n)]  # noqa: E731
    plate = lambda points, color, a, b: dict(line_m=[[0, line], [60, line]], depth_m=[a, b], color=color, side="#7a1a1c", outlines_m=[points] if points else [])  # noqa: E731
    box = [[a, y] for a, y in ((12.85, 3.0), (15.3, 3.0), (15.3, 3.95), (12.85, 3.95)) for _ in (0, 1)]
    inner = [[a, y] for a, y in ((12.93, 3.08), (15.22, 3.08), (15.22, 3.87), (12.93, 3.87)) for _ in (0, 1)]
    bars = [[(13.7 + 0.3 * k, 3.95), (14.05 + 0.3 * k, 4.75 + 0.1 * (k % 2))] for k in range(4)]
    cream = dict(color="#e6d29a", side="#3a2a1e", light=dict(color="#ffe6a0", strength=0.75))
    return [slabs("MARKET LIPOWIEC", 15.75, 29.2, 3.2, 4.15, line, width=0.18, look=cream),
            plate(ring(0.88), "#9c2222", 0.0, 0.12), plate(ring(0.8), "#dd8f2c", 0.12, 0.135), dict(plate([], "#b3282a", 0.135, 0.15), width_m=0.16, strokes_m=[[list(p) for p in bar] for bar in bars]),
            plate(box, "#dd8f2c", 0.12, 0.2), plate(inner, "#a8232b", 0.2, 0.215), dict(mark(13.05, 3.2, line - 0.215, size=1.05, color="#efe6df"))]
