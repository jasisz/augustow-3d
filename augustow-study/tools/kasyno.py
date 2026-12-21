"""The officers' casino of the barracks and the lost barracks round it.

The casino was measured on two photographs of early 1915 (a view over the yard, Bundesarchiv Bild 183-R04337, and a postcard of its front). Its place comes from the view: the camera stood on the roof
of today's no. 13, ul. 1 Pulku Ulanow Krechowieckich, and the two long blocks behind the casino are those of the aerial photograph of 30 October 1944 (NARA, RG 373,
GX 12391, exposure 640). On that photograph a broken pale patch lies where the casino stood. The other blocks are read off the aerial photograph: plans within a few metres, heights from shadows.
"""
import math

from dluga import GLASS, colors, steps
from rajgrodzka import Pen

KX, KY, O = 65660, 111132, (22.981364, 53.842906)
lonlat = lambda x, y: (O[0] + x / KX, O[1] + y / KY)  # noqa: E731
BOARD, TRIM, PALE, EDGE, SHEET, SASH = "#c9b795", "#7d6450", "#f1ece0", "#faf7ef", "#8d8a84", "#f4f0e4"
W, D, UP = 42.0, 15.2, 2.0                                                  # the masonry middle stands 2 m before the wings


def casino(ghost):
    P = Pen()
    north, south = ((0, UP), (13.6, UP)), ((28.4, UP), (42, UP))
    for (a, b), end in ((north, "left"), (south, "right")):                 # the timber wings: boards, corner boards, belts, six bays on two floors
        for k in range(6):
            t = (1.73 if end == "left" else .75) + 2.224 * k
            if end == "left" and k == 4:
                P.on(a, b, t - .62, t + .62, .9, 3.6, TRIM, .06)
                P.on(a, b, t - .5, t + .5, .9, 3.45, "#8b755d", .08)
            else:
                P.window(a, b, t, 1.1, 1.43, 3.47, 2, 3, SASH, GLASS, TRIM)
                P.on(a, b, t - .8, t + .8, 3.6, 3.76, TRIM, .14)
            P.window(a, b, t, 1.1, 5.41, 7.41, 2, 3, SASH, GLASS, TRIM)
            P.on(a, b, t - .8, t + .8, 7.54, 7.7, TRIM, .14)
        for y0, y1 in ((.5, .68), (4.5, 4.7), (5.1, 5.24), (8.25, 8.6)):
            P.on(a, b, 0, 13.6, y0, y1, TRIM, .06)
        for s in (0, 13.3):
            P.on(a, b, s, s + .3, .4, 8.5, TRIM, .05)
    for a, b, sign in (((0, D), (0, UP), 1), ((W, UP), (W, D), -1)):        # the gable ends; only the northern one was photographed
        long = D - UP
        for y0, y1 in ((.5, .68), (4.5, 4.7), (5.1, 5.24)):
            P.on(a, b, 0, long, y0, y1, TRIM, .06)
        for s in (0, long - .3):
            P.on(a, b, s, s + .3, .4, 8.5, TRIM, .05)
        for s in (0, long - 1.6):
            P.on(a, b, s, s + 1.6, 8.3, 8.6, TRIM, .35)
        if sign > 0:
            P.window(a, b, long - 5.65, 1.3, 5.4, 7.4, 2, 3, SASH, GLASS, TRIM)
            P.on(a, b, long - 7.2, long - 5.6, .6, 3.3, TRIM, .06)
            P.on(a, b, long - 7.05, long - 5.75, .6, 3.15, "#3c3129", .08)
            d = D - (long - 6.4)
            P.solid("tent", [(-1.0, d - 1.6), (.1, d - 1.6), (.1, d + 1.6), (-1.0, d + 1.6)], 3.75, 4.4, SHEET, SHEET, ridge_m=[[-.9, d], [.05, d]])
    # the masonry middle: segmental windows 2 + 3 + 2 between pilasters, a dentil frieze, a layered cornice, the little gable with a framed panel
    a, b = (13.6, 0), (28.4, 0)
    for x in (15.42, 17.03, 19.4, 21.0, 22.6, 24.97, 26.58):
        s = x - 13.6
        for low, top in ((5.41, 7.45), (1.43, 3.35)):
            if low < 2 and 18 < x < 24:
                continue
            P.on(a, b, s - .72, s + .72, top - .1, top + .55, EDGE, .05)
            P.on(a, b, s - .2, s + .2, top, top + .66, PALE, .1)
            P.window(a, b, s, .95, low, top, 2, 3, SASH, GLASS, PALE)
            P.on(a, b, s - .62, s + .62, low - .22, low - .06, SHEET, .16)
    for x in (14.0, 18.3, 23.7, 28.0):
        high = 10.65 if 18 < x < 24 else 9.5
        P.on(a, b, x - 13.6 - .375, x - 13.6 + .375, .4, high, EDGE, .12)
        P.on(a, b, x - 13.6 - .42, x - 13.6 + .42, 7.55, 7.7, SHEET, .16)
    P.on(a, b, .4, 14.4, 5.05, 5.2, EDGE, .1)
    for s0, s1 in ((.8, 4.3), (5.1, 9.7), (10.5, 14.0)):
        P.on(a, b, s0, s1, 8.72, 8.9, EDGE, .14)
        for k in range(int((s1 - s0) / .3)):
            P.on(a, b, s0 + .3 * k, s0 + .3 * k + .16, 8.52, 8.72, EDGE, .14)
    for s0, s1 in ((-.1, 4.3), (10.5, 14.9)):
        P.on(a, b, s0, s1, 9.5, 9.72, EDGE, .2)
        P.on(a, b, s0, s1, 9.72, 10.0, EDGE, .34)
    P.box(18.0, 24.0, -.1, .5, 9.4, 10.65, PALE)
    P.box(18.0, 24.0, -.1, .5, 10.6, 10.66, PALE)
    P.solid("tent", [(18.0, -.1), (24.0, -.1), (24.0, .5), (18.0, .5)], 10.65, 12.95, PALE, PALE, ridge_m=[[21, -.1], [21, .5]])
    P.solid("tent", [(17.7, .1), (24.3, .1), (24.3, 8.4), (17.7, 8.4)], 10.45, 12.85, SHEET, SHEET, ridge_m=[[21, .1], [21, 8.4]])
    P.on(a, b, 5.0, 9.8, 9.25, 9.4, EDGE, .2)                               # the frame of the panel that bore the regiment's name; the letters are left out
    P.on(a, b, 5.0, 9.8, 10.15, 10.3, EDGE, .2)
    P.on(a, b, 6.7, 8.1, 10.7, 11.3, "#a39a8a", .14)
    P.on(a, b, 7.15, 7.65, 11.2, 11.8, "#a39a8a", .14)
    # the porch: four posts before, two behind, a sheet roof falling forwards with a little gable, fretwork
    for x in (18.75, 19.85, 22.15, 23.25):
        P.box(x - .1, x + .1, -2.5, -2.3, 0, 3.65, EDGE)
        P.box(x - .15, x + .15, -2.55, -2.25, 3.4, 3.65, EDGE)
    for x in (18.8, 23.2):
        P.box(x - .1, x + .1, -.25, -.05, 0, 3.65, EDGE)
    P.box(18.6, 23.4, -2.55, 0, 3.65, 3.95, EDGE)
    for k in range(8):
        P.box(18.5, 23.5, -2.65 + .33 * k, -2.65 + .33 * (k + 1), 3.95 + .14 * k, 4.1 + .14 * k, SHEET)
    P.solid("tent", [(19.9, -2.8), (22.1, -2.8), (22.1, -1.2), (19.9, -1.2)], 3.95, 5.05, EDGE, SHEET, ridge_m=[[21, -2.8], [21, -1.2]])
    P.on(a, b, 5.95, 8.85, .9, 3.5, "#4a3a2e", .06)
    P.on(a, b, 6.7, 8.1, .95, 3.0, "#2f2722", .09)
    P.box(18.4, 23.6, -2.7, 0, -.3, .9, "#b3aa9a")
    for k in range(4):
        P.box(19.6, 22.4, -2.7 - .3 * (4 - k), -2.7, -.3, .18 * (k + 1), "#a9a396")
    for x in (17.9, 24.3):                                                  # two lanterns before the porch
        P.box(x - .06, x + .06, -3.6, -3.48, 0, 3.0, "#4a4642")
        P.box(x - .2, x + .2, -3.74, -3.34, 3.0, 3.6, "#d8d4c4", "#4a4642")
    for t0, t1, d0, d1, top in ((2.6, 3.6, 9.6, 10.4, 12.6), (11.2, 12.4, 9.4, 10.2, 13.2), (14.2, 15.3, 8.6, 9.6, 14.5), (16.0, 18.4, 9.2, 10.0, 14.8),
                                (23.9, 25.0, 9.2, 10.0, 14.6), (26.6, 27.7, 8.6, 9.6, 14.2), (30.5, 31.7, 9.4, 10.2, 13.2), (37.0, 38.0, 9.6, 10.4, 12.6)):
        P.box(t0, t1, d0, d1, 9.5, top - .3, PALE)
        P.box(t0 - .12, t1 + .12, d0 - .12, d1 + .12, top - .3, top, EDGE, "#5a544c")
    back = [dict(rect_m=[x0, x1, UP, D], kind="gable", ridge="parallel", eave_m=8.6, ridge_m=11.3, overhang_m=.45, verge_m=.35, color=SHEET, gable=BOARD, pattern="timber")
            for x0, x1 in ((0, 13.6), (28.4, 42))]
    return ghost(294, "Kasyno oficerskie w koszarach (nie istnieje)", lonlat(1745.6, 1509.2), (-.954, .2997), W, D,
                 dict(colors=colors(PALE, SHEET, plinth="#b7ad9c"),
                      bodies=[dict(rect_m=[0, 13.6, UP, D], height_m=8.6, plinth_m=.5, color=BOARD, pattern="timber"),
                              dict(rect_m=[13.6, 28.4, 0, D], height_m=10.0, plinth_m=.5, color=PALE),
                              dict(rect_m=[28.4, 42, UP, D], height_m=8.6, plinth_m=.5, color=BOARD, pattern="timber")],
                      roofs=back + [dict(rect_m=[13.6, 28.4, 0, D], kind="gable", ridge="parallel", eave_m=10.0, ridge_m=13.0, overhang_m=.3, verge_m=-.02, color=SHEET, gable=PALE)],
                      stacks=[], blocks=P.blocks),
                 "Seen, not copied, on a view over the barracks yard (Bundesarchiv, Bild 183-R04337) and on a postcard of the front, both of early 1915: a whitewashed brick middle between two timber wings. "
                 "The place was found by matching the blocks behind it with the aerial photograph of 30 October 1944, within some 20 m; by a resident's account the house no longer stands.")


BLOCKS = [
    ('M2', [(1788.0, 1519.0), (1825.5, 1508.2), (1828.6, 1518.8), (1791.1, 1529.5)], 5, 'gable'),
    ('M3', [(1787.1, 1562.9), (1801.5, 1558.8), (1812.8, 1598.2), (1798.4, 1602.3)], 6, 'gable'),
    ('M5', [(1847.6, 1556.0), (1861.0, 1552.1), (1869.8, 1582.9), (1856.4, 1586.7)], 9, 'gable'),
    ('E1', [(1898.4, 1580.9), (1922.4, 1574.0), (1925.7, 1585.6), (1901.7, 1592.5)], 5, 'gable'),
    ('E2', [(1925.9, 1567.9), (1994.1, 1548.3), (1998.5, 1563.7), (1930.3, 1583.2)], 5, 'gable'),
    ('E3', [(1906.9, 1530.7), (1920.3, 1526.8), (1927.2, 1550.8), (1913.8, 1554.7)], 9, 'hip'),
    ('E4', [(1960.8, 1512.1), (1971.4, 1509.0), (1980.2, 1539.8), (1969.7, 1542.8)], 5, 'gable'),
    ('E5', [(1982.8, 1487.0), (1992.4, 1484.3), (2007.0, 1535.2), (1997.4, 1538.0)], 6, 'gable'),
    ('S1', [(1598.9, 1381.8), (1676.8, 1359.4), (1680.6, 1372.9), (1602.8, 1395.2)], 8, 'gable'),
    ('S2', [(1612.7, 1332.0), (1658.9, 1318.8), (1663.3, 1334.2), (1617.1, 1347.4)], 5, 'gable'),
    ('S3', [(1600.4, 1271.1), (1646.6, 1257.8), (1651.0, 1273.2), (1604.9, 1286.4)], 6, 'gable'),
    ('S4', [(1560.9, 1234.6), (1628.1, 1215.3), (1632.0, 1228.7), (1564.7, 1248.0)], 6, 'gable'),
    ('S5', [(1678.4, 1201.9), (1696.7, 1196.7), (1723.1, 1288.9), (1704.9, 1294.2)], 14, 'gable'),
    ('S6', [(1753.1, 1179.4), (1772.3, 1173.9), (1798.5, 1265.2), (1779.3, 1270.8)], 14, 'gable'),
    ('W2', [(1422.0, 1281.7), (1436.4, 1277.5), (1452.9, 1335.2), (1438.5, 1339.3)], 7, 'hip'),
    ('W3', [(1451.3, 1266.0), (1466.6, 1261.6), (1485.4, 1326.9), (1470.0, 1331.3)], 6, 'hip'),
    ('W5', [(1527.1, 1247.4), (1544.4, 1242.4), (1562.0, 1303.9), (1544.7, 1308.9)], 6, 'hip'),
    ('W7', [(1526.2, 1356.8), (1541.6, 1352.4), (1557.9, 1409.1), (1542.5, 1413.6)], 9, 'hip'),
    ('W8', [(1555.9, 1346.2), (1574.2, 1341.0), (1591.0, 1399.6), (1572.8, 1404.9)], 7, 'hip'),
]


# Blocks of 1944 that still stand, today's building on the same plan (the vocational school no. 2 is block S5): they are kept as they are, not drawn white.
STANDING = {"S5": "291358448", "S2": "245272623", "S3": "245272657", "E1": "430333953", "E2": "430333952", "E4": "702193619", "W5": "245272683", "W7": "245272674", "M2": "430332410", "M3": "245272648"}


def barracks(ghost):
    """The other lost blocks, white: only their plan and, roughly, their height are known."""
    out = []
    for number, (key, ring, high, roof) in enumerate(BLOCKS, 295):
        if key in STANDING:
            continue
        (ax, ay), (bx, by), (cx, cy), _ = ring
        if math.dist((ax, ay), (bx, by)) < math.dist((bx, by), (cx, cy)):
            (ax, ay), (bx, by), (cx, cy) = ring[1], ring[2], ring[3]
        w, d = math.dist((ax, ay), (bx, by)), math.dist((bx, by), (cx, cy))
        mid = (sum(p[0] for p in ring) / 4, sum(p[1] for p in ring) / 4)
        face = ((ax + bx) / 2 - mid[0], (ay + by) / 2 - mid[1])
        long = math.hypot(*face)
        face = (face[0] / long, face[1] / long)
        rise = min(3.2, d * .24)
        eave, floors = high - rise if high > 6 else 3.6, 3 if high > 12 else 2 if high > 7.5 else 1
        white, sheet, frame = "#eceae4", "#d3d0c8", "#dcd9d1"
        P, count, step = Pen(), max(3, round(w / 3.4)), eave / floors
        for a, b in (((0, 0), (w, 0)), ((w, d), (0, d))):
            for k in range(count):
                for f in range(floors):
                    t = w * (k + .5) / count
                    P.window(a, b, t, 1.1, step * f + .95, step * f + min(2.7, step - .35), 2, 2, frame, "#8d9499", "#f6f4ef")
        out.append(ghost(number, "Dawne koszary (nie istnieje)", lonlat(*mid), face, w, d,
                         dict(colors=colors(white, sheet, plinth="#d9d6cf"), bodies=[dict(rect_m=[0, w, 0, d], height_m=eave, plinth_m=.4, color=white)],
                              roofs=[dict(rect_m=[0, w, 0, d], kind=roof, ridge="parallel", eave_m=eave, ridge_m=eave + rise, overhang_m=.35, color=sheet, **(dict(verge_m=.2, gable=white) if roof == "gable" else {}))],
                              stacks=[], blocks=P.blocks),
                         f"Read off the aerial photograph of 30 October 1944 (block {key} of the survey): the plan within a few metres, the height from the shadow; walls, windows and roof are guessed."))
    return out


# Every roof of 1944 the survey saw, also the uncertain ones and those that still stand: inside the compound, what stands clear of all of them was built later.
SEEN = [
    [(1569.7, 1565.1), (1534.9, 1575.8), (1530.2, 1559.3), (1549.8, 1552.6), (1565.5, 1550.3), (1566.5, 1553.7), (1571.3, 1555.6)],
    [(1581.7, 1817.0), (1575.3, 1801.7), (1577.2, 1801.1), (1573.9, 1789.9), (1587.0, 1786.2), (1594.7, 1813.2)],
    [(1624.8, 1804.8), (1616.9, 1778.0), (1630.8, 1774.0), (1638.7, 1800.7)],
    [(1682.1, 1759.2), (1695.3, 1755.5), (1702.9, 1782.4), (1689.7, 1786.2)],
    [(1736.4, 1775.3), (1727.4, 1744.1), (1730.4, 1743.3), (1731.0, 1745.4), (1740.0, 1740.6), (1748.9, 1771.7), (1738.7, 1772.4), (1739.3, 1774.5)],
    [(1566.5, 1763.0), (1557.1, 1729.6), (1569.8, 1725.9), (1579.2, 1759.3)],
    [(1600.5, 1710.5), (1612.4, 1706.9), (1625.6, 1753.3), (1613.6, 1756.8)],
    [(1735.9, 1721.7), (1722.6, 1675.2), (1709.0, 1679.1), (1722.2, 1725.6)],
    [(1787.4, 1695.1), (1788.0, 1697.1), (1817.8, 1688.3), (1819.0, 1692.5), (1833.0, 1688.6), (1826.1, 1663.9), (1829.3, 1663.0), (1828.5, 1659.9), (1825.4, 1660.8), (1820.1, 1641.9), (1806.0, 1645.9), (1815.0, 1678.2), (1785.0, 1686.8), (1775.9, 1655.1), (1761.3, 1659.3), (1772.8, 1699.2)],
    [(1689.0, 1801.2), (1712.1, 1794.6), (1721.4, 1827.3), (1698.4, 1833.9)],
    [(1652.2, 1774.3), (1672.3, 1768.5), (1678.4, 1789.7), (1658.2, 1795.4)],
    [(1777.4, 1724.9), (1793.7, 1720.2), (1796.5, 1729.8), (1780.1, 1734.5)],
    [(1893.9, 1612.4), (1911.2, 1607.4), (1917.0, 1627.6), (1899.7, 1632.6)],
    [(1940.4, 1597.0), (1972.2, 1587.9), (1978.5, 1610.0), (1946.8, 1619.1)],
    [(1731.7, 1489.3), (1746.1, 1485.2), (1751.6, 1504.4), (1737.2, 1508.6)],
    [(1788.0, 1519.0), (1825.5, 1508.2), (1828.6, 1518.8), (1791.1, 1529.5)],
    [(1787.1, 1562.9), (1801.5, 1558.8), (1812.8, 1598.2), (1798.4, 1602.3)],
    [(1818.2, 1555.1), (1828.7, 1552.0), (1837.6, 1582.8), (1827.0, 1585.8)],
    [(1847.6, 1556.0), (1861.0, 1552.1), (1869.8, 1582.9), (1856.4, 1586.7)],
    [(1847.0, 1383.5), (1856.6, 1380.7), (1862.1, 1399.9), (1852.5, 1402.7)],
    [(1805.5, 1391.2), (1818.0, 1387.6), (1825.4, 1413.6), (1812.9, 1417.1)],
    [(1777.5, 1565.7), (1788.1, 1562.6), (1799.4, 1602.0), (1788.8, 1605.1)],
    [(1898.4, 1580.9), (1922.4, 1574.0), (1925.7, 1585.6), (1901.7, 1592.5)],
    [(1925.9, 1567.9), (1994.1, 1548.3), (1998.5, 1563.7), (1930.3, 1583.2)],
    [(1906.9, 1530.7), (1920.3, 1526.8), (1927.2, 1550.8), (1913.8, 1554.7)],
    [(1960.8, 1512.1), (1971.4, 1509.0), (1980.2, 1539.8), (1969.7, 1542.8)],
    [(1982.8, 1487.0), (1992.4, 1484.3), (2007.0, 1535.2), (1997.4, 1538.0)],
    [(1998.6, 1487.7), (2039.0, 1476.1), (2043.1, 1490.6), (2002.7, 1502.1)],
    [(1598.9, 1381.8), (1676.8, 1359.4), (1680.6, 1372.9), (1602.8, 1395.2)],
    [(1612.7, 1332.0), (1658.9, 1318.8), (1663.3, 1334.2), (1617.1, 1347.4)],
    [(1600.4, 1271.1), (1646.6, 1257.8), (1651.0, 1273.2), (1604.9, 1286.4)],
    [(1560.9, 1234.6), (1628.1, 1215.3), (1632.0, 1228.7), (1564.7, 1248.0)],
    [(1678.4, 1201.9), (1696.7, 1196.7), (1723.1, 1288.9), (1704.9, 1294.2)],
    [(1753.1, 1179.4), (1772.3, 1173.9), (1798.5, 1265.2), (1779.3, 1270.8)],
    [(1805.7, 1261.1), (1821.0, 1256.7), (1840.9, 1325.9), (1825.5, 1330.3)],
    [(1827.8, 1164.3), (1848.0, 1158.5), (1851.9, 1171.9), (1831.7, 1177.7)],
    [(1395.8, 1282.9), (1415.0, 1277.4), (1433.5, 1341.8), (1414.3, 1347.3)],
    [(1422.0, 1281.7), (1436.4, 1277.5), (1452.9, 1335.2), (1438.5, 1339.3)],
    [(1451.3, 1266.0), (1466.6, 1261.6), (1485.4, 1326.9), (1470.0, 1331.3)],
    [(1495.8, 1254.3), (1511.1, 1249.9), (1529.3, 1313.3), (1514.0, 1317.7)],
    [(1527.1, 1247.4), (1544.4, 1242.4), (1562.0, 1303.9), (1544.7, 1308.9)],
    [(1482.2, 1368.4), (1500.5, 1363.2), (1517.0, 1420.9), (1498.7, 1426.1)],
    [(1526.2, 1356.8), (1541.6, 1352.4), (1557.9, 1409.1), (1542.5, 1413.6)],
    [(1555.9, 1346.2), (1574.2, 1341.0), (1591.0, 1399.6), (1572.8, 1404.9)],
    [(1457.9, 1423.3), (1467.5, 1420.5), (1473.3, 1440.7), (1463.7, 1443.4)],
]


def built_later(ways, metres):
    """Ids of today's buildings inside the compound of 1944 that meet no roof of that year; `ways` as in dawny.main."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    roofs = unary_union([Polygon(metres([lonlat(*p) for p in ring])).buffer(0) for ring in SEEN])
    compound = roofs.convex_hull.buffer(5)
    return {w.get("id") for w, _, plan in ways if compound.contains(plan) and plan.intersection(roofs).area < .12 * plan.area}


# The open yard between the photographer and the casino, without today's trees.
YARD = [(1700, 1690), (1745, 1690), (1745, 1535), (1728, 1480), (1600, 1480), (1600, 1640)]

# The parade ground, worn bare on the aerial photograph; today a stadium lies on it.
PARADE = [(1592, 1688), (1768, 1638), (1752, 1548), (1728, 1450), (1580, 1448), (1578, 1560)]


def houses(ghost):
    return [casino(ghost), *barracks(ghost)]
