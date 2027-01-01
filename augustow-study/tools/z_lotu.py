"""Houses that stand on the aerial photographs of 26 and 30 October 1944 (NARA, RG 373, GX 12391) and are gone today.

Only the sunlit slope and the shadow can be read: the place within a few metres, the length, sometimes the height. That a house stood there is certain, its looks are not:
the low ones are dressed by type, as the boarded houses, barns and sheds that fill the old photographs of the town; the few high ones stay white.
"""
import json
import math
import random
from pathlib import Path

from shapely.geometry import Polygon

import drewniane
from dluga import colors
from kasyno import lonlat
from rajgrodzka import Pen
import dach1944
import dziury1944
import wiek_gpr

# key of the survey, corners in metres east and north of the basilica's origin, height from the shadow (None: not readable), district
ROOFS = [
    ('G001', [(-239.4, 416.3), (-221.7, 407.0), (-217.5, 415.3), (-235.2, 424.5)], 5, 'north of Rynek'),
    ('G002', [(-204.5, 413.5), (-190.9, 407.5), (-188.3, 413.3), (-201.9, 419.4)], None, 'north of Rynek'),
    ('G003', [(-11.1, 398.5), (-1.5, 395.3), (0.7, 401.7), (-8.9, 404.9)], 3, 'north of Rynek'),
    ('G004', [(85.3, 394.8), (96.5, 389.6), (99.3, 395.8), (88.1, 401.0)], 3, 'north of Rynek'),
    ('G005', [(145.4, 422.5), (154.3, 434.6), (148.1, 439.0), (139.2, 427.0)], None, 'north of Rynek'),
    ('G006', [(-11.6, 381.5), (-2.8, 376.4), (0.0, 381.4), (-8.8, 386.4)], 3, 'Mostowa / Kilińskiego'),
    ('G007', [(-23.1, 259.7), (-7.8, 250.3), (-3.4, 257.5), (-18.8, 266.8)], 5, 'Mostowa / Kilińskiego'),
    ('G008', [(-40.2, 283.9), (-26.2, 275.5), (-23.7, 279.8), (-37.7, 288.2)], None, 'Mostowa / Kilińskiego'),
    ('G009', [(26.2, 183.5), (48.9, 172.2), (51.3, 177.0), (28.6, 188.3)], None, 'Mostowa / Kilińskiego'),
    ('G010', [(98.4, 269.3), (113.0, 261.0), (115.4, 265.1), (100.7, 273.5)], None, 'Mostowa / Kilińskiego'),
    ('G011', [(244.2, 425.5), (253.4, 418.3), (258.0, 424.3), (248.8, 431.5)], 4, 'Netta / Sienkiewicza'),
    ('G012', [(216.3, 412.0), (225.9, 406.4), (229.1, 412.0), (219.6, 417.6)], 3, 'Netta / Sienkiewicza'),
    ('G013', [(285.7, 165.4), (298.1, 157.0), (302.9, 164.0), (290.5, 172.4)], 3, 'Netta / Sienkiewicza'),
    ('G015', [(409.0, 2.7), (421.8, -2.1), (424.2, 4.3), (411.4, 9.1)], None, 'Netta / Sienkiewicza'),
    ('G016', [(1084.3, 519.3), (1096.3, 516.0), (1097.5, 520.2), (1085.5, 523.5)], 2, 'Partyzantów east'),
    ('G017', [(1027.9, 520.4), (1045.2, 515.4), (1047.3, 522.7), (1030.1, 527.7)], 4, 'Partyzantów east'),
    ('G018', [(1077.1, 440.9), (1083.1, 448.2), (1078.0, 452.4), (1072.0, 445.1)], None, 'Partyzantów east'),
    ('G019', [(708.2, 73.3), (731.8, 76.9), (730.8, 83.7), (707.2, 80.1)], 3, 'island and east bank'),
    ('G020', [(709.8, 41.5), (728.6, 28.6), (734.0, 36.6), (715.2, 49.5)], 6, 'island and east bank'),
    ('G021', [(782.3, 15.6), (795.5, 8.0), (799.3, 14.6), (786.1, 22.2)], None, 'island and east bank'),
    ('G022', [(932.8, 99.8), (956.3, 84.1), (964.3, 96.1), (940.8, 111.8)], 6, 'island and east bank'),
    ('G023', [(977.3, 66.1), (986.9, 79.7), (980.7, 84.1), (971.1, 70.5)], 4, 'island and east bank'),
    ('G024', [(967.3, 120.5), (978.9, 134.9), (971.7, 140.7), (960.1, 126.3)], None, 'island and east bank'),
    ('G026', [(1089.6, 147.7), (1100.8, 142.5), (1104.6, 150.5), (1093.4, 155.7)], 6, 'Portowa / port'),
    ('G027', [(353.1, -175.8), (366.4, -182.9), (370.7, -174.8), (357.4, -167.7)], 4, 'Młyńska / canal and lock'),
    ('G028', [(373.5, -182.5), (390.2, -190.0), (393.5, -182.8), (376.9, -175.2)], 3, 'Młyńska / canal and lock'),
    ('G029', [(384.7, -213.7), (398.5, -220.8), (402.9, -212.3), (389.1, -205.2)], 5, 'Młyńska / canal and lock'),
    ('G030', [(419.1, -215.1), (436.5, -224.3), (441.4, -215.1), (423.9, -205.9)], 6, 'Młyńska / canal and lock'),
    ('G031', [(583.0, -210.4), (637.6, -236.7), (642.9, -225.8), (588.3, -199.5)], 6, 'Młyńska / canal and lock'),
    ('G032', [(602.9, -323.3), (615.8, -330.5), (621.1, -321.0), (608.2, -313.8)], 5, 'Młyńska / canal and lock'),
    ('G033', [(398.1, -335.3), (410.5, -342.0), (413.9, -335.7), (401.4, -329.0)], 3, 'Młyńska / canal and lock'),
    ('G034', [(1137.1, -259.6), (1147.5, -245.7), (1142.0, -241.5), (1131.5, -255.4)], None, 'canal suburbs'),
    ('G035', [(1332.5, -375.9), (1343.0, -382.9), (1347.3, -376.3), (1336.9, -369.3)], None, 'canal suburbs'),
    ('G036', [(1382.5, -423.9), (1393.8, -432.7), (1399.1, -425.7), (1387.8, -417.0)], None, 'canal suburbs'),
    ('G041', [(2318.3, 1637.7), (2337.0, 1629.6), (2341.8, 1640.4), (2323.0, 1648.6)], 5, 'lake shore / railway'),
    ('G042', [(-365.0, 51.1), (-346.0, 42.8), (-342.4, 51.1), (-361.4, 59.4)], 5, 'west Rynek'),
    ('G043', [(-343.7, 32.4), (-326.7, 23.1), (-323.1, 29.5), (-340.1, 38.8)], 4, 'west Rynek'),
    ('G044', [(108.7, -100.7), (121.4, -109.0), (126.0, -102.1), (113.3, -93.7)], 3, '3 Maja / church'),
    ('G045', [(0.0, -200.0), (11.4, -206.3), (14.4, -200.8), (3.1, -194.4)], 3, '3 Maja / church'),
    ('G046', [(-362.9, -173.0), (-340.3, -186.7), (-335.1, -178.1), (-357.8, -164.5)], 5, 'Wojska Polskiego'),
    ('G047', [(-301.3, -201.3), (-287.7, -207.8), (-285.2, -202.9), (-298.8, -196.2)], None, 'Wojska Polskiego'),
    ('G048', [(-258.3, -174.4), (-233.9, -183.7), (-230.4, -174.4), (-254.7, -165.1)], None, 'Wojska Polskiego'),
    ('G049', [(-101.1, -65.7), (-82.5, -75.0), (-78.7, -67.6), (-97.4, -58.2)], 5, 'Wojska Polskiego'),
    ('G050', [(-486.3, 497.9), (-462.7, 484.3), (-458.7, 491.4), (-482.3, 505.0)], 4, 'western frontage'),
    ('G051', [(-826.1, 396.4), (-812.6, 387.9), (-808.4, 394.7), (-822.0, 403.2)], None, 'western frontage'),
    ('G052', [(-611.2, 413.3), (-587.7, 397.7), (-583.9, 403.6), (-607.5, 419.1)], None, 'western frontage'),
    ('G053', [(-564.5, 319.2), (-549.0, 308.2), (-544.0, 315.2), (-559.5, 326.3)], None, 'western frontage'),
    ('G054', [(-190.5, 623.6), (-180.5, 615.9), (-176.0, 621.6), (-186.0, 629.4)], 4, 'Nadrzeczna'),
    ('G055', [(-146.4, 628.0), (-130.6, 608.5), (-126.4, 612.0), (-142.1, 631.5)], None, 'Nadrzeczna'),
    ('G056', [(-126.7, 618.0), (-117.7, 605.3), (-112.8, 608.7), (-121.8, 621.5)], None, 'Nadrzeczna'),
    ('G057', [(-140.1, 600.3), (-131.4, 588.8), (-127.6, 591.7), (-136.4, 603.2)], None, 'Nadrzeczna'),
    ('G058', [(-123.2, 584.9), (-113.0, 578.4), (-110.0, 583.0), (-120.3, 589.5)], 3, 'Nadrzeczna'),
    ('G059', [(-159.8, 520.0), (-151.1, 514.0), (-147.9, 518.5), (-156.7, 524.5)], 4, 'Nadrzeczna'),
    ('G060', [(-108.1, 490.9), (-97.1, 483.4), (-93.2, 489.1), (-104.2, 496.6)], 4, 'Nadrzeczna'),
    ('G062', [(516.8, -297.4), (523.8, -287.0), (518.2, -283.3), (511.2, -293.6)], None, 'canal / west bank'),
    ('G063', [(-805.6, -231.3), (-795.0, -236.3), (-792.3, -230.7), (-802.9, -225.7)], 4, 'southwest gardens'),
    ('G064', [(-625.3, -239.8), (-614.7, -244.2), (-611.8, -237.3), (-622.4, -232.9)], 6, 'southwest gardens'),
    ('G065', [(-557.9, -507.8), (-545.4, -512.8), (-543.1, -507.0), (-555.6, -502.0)], 4, 'southwest gardens'),
    ('G066', [(-594.4, -562.2), (-578.8, -569.7), (-574.7, -561.3), (-590.3, -553.8)], 4, 'southwest gardens'),
    ('G067', [(-468.6, -488.1), (-453.0, -495.0), (-449.2, -486.4), (-464.9, -479.5)], 7, 'southwest gardens'),
    ('G068', [(-493.7, -497.8), (-480.0, -506.0), (-476.5, -500.0), (-490.2, -491.9)], 4, 'southwest gardens'),
    ('G069', [(-503.2, -525.5), (-489.4, -531.1), (-487.1, -525.4), (-500.8, -519.7)], 4, 'southwest gardens'),
    ('G070', [(-714.6, -567.4), (-691.4, -579.9), (-687.6, -572.8), (-710.7, -560.3)], 4, 'southwest gardens'),
    ('G071', [(466.1, -371.4), (478.8, -377.4), (482.2, -370.2), (469.5, -364.2)], 5, 'south of canal'),
    ('G072', [(486.2, -383.7), (500.9, -391.0), (504.8, -383.3), (490.1, -375.9)], 4, 'south of canal'),
    ('G073', [(645.3, -378.1), (662.6, -386.8), (666.0, -379.9), (648.7, -371.2)], 5, 'south of canal'),
    ('G074', [(884.3, -411.6), (897.9, -424.3), (903.4, -418.4), (889.7, -405.7)], 4, 'south of canal'),
    ('G075', [(900.7, -485.2), (911.0, -475.5), (907.0, -471.1), (896.6, -480.8)], None, 'south of canal'),
    ('G078', [(1073.4, -912.9), (1083.8, -920.8), (1088.1, -915.1), (1077.7, -907.2)], 5, 'southern crossings'),
    ('G079', [(928.3, -850.2), (938.3, -846.9), (936.4, -841.3), (926.4, -844.6)], 4, 'southern crossings'),
    ('G082', [(2900.8, 1074.8), (2916.9, 1066.3), (2921.3, 1074.7), (2905.2, 1083.2)], None, 'railway station'),
    ('G084', [(469.4, -410.1), (485.9, -419.8), (489.7, -413.3), (473.2, -403.6)], 5, 'south of canal'),
    ('G085', [(192.8, 406.1), (205.6, 400.8), (207.6, 405.7), (194.8, 411.0)], None, 'Mostowa / Netta'),
    ('G086', [(531.3, -164.8), (547.5, -173.3), (550.9, -166.9), (534.6, -158.4)], None, 'Młyńska / canal and lock'),
    ('G087', [(546.2, -181.0), (561.5, -188.3), (564.5, -182.0), (549.2, -174.7)], None, 'Młyńska / canal and lock'),
    ('G088', [(147.1, -299.5), (164.4, -309.5), (167.7, -303.6), (150.5, -293.6)], 4, 'Hoża'),
    ('G089', [(-393.6, -421.4), (-380.1, -428.9), (-376.9, -423.2), (-390.4, -415.7)], None, 'Wojska Polskiego'),
]

# Roofs missed by both surveys, found by laying the rebuilt old town over the photographs: holes in the frontages of the main streets and behind them.
GAPS = [
    ('S04', [(791.27, 604.87), (855.77, 586.75), (852.25, 574.23), (787.75, 592.36)], 9, 'Konopnickiej 5: the school as it stood in 1944, only its long street wing (zagadka21 R38); the gym and the back wings came later'),
    ('K01', [(-65.5, 109.7), (-51, 100), (-46.5, 106.7), (-60.8, 116.5)], 9, '3 Maja, the first house off the market'),
    ('K02', [(-46, 95), (-29, 83.5), (-24.5, 90.5), (-42, 102)], 9, '3 Maja, the second house off the market'),
    ('K03', [(-15.2, 108.7), (-6.2, 102.7), (-1.2, 110.2), (-10.2, 116.2)], 7, '3 Maja, north side'),
    ('K04', [(61.2, 53.4), (69.7, 47.9), (73.7, 54.4), (65.2, 59.9)], None, '3 Maja, north side'),
    ('K05', [(177.5, -56.6), (183.0, -60.1), (188.0, -50.6), (182.0, -46.6)], None, '3 Maja, south side'),
    ('K06', [(255.5, -43.1), (270.5, -54.1), (274.5, -48.6), (259.5, -37.6)], 5, 'Hoża'),
    ('K07', [(54.6, 235.1), (63.6, 228.1), (67.6, 233.1), (58.6, 240.1)], None, 'behind Mostowa'),
    ('K08', [(15.6, 158.1), (26.6, 151.1), (30.6, 157.6), (20.1, 164.6)], 5, 'Młyńska'),
    ('K09', [(65, 124), (80, 114.5), (84, 120.5), (69, 130)], 6, 'Kilińskiego'),
    ('K10', [(66.3, 315.9), (74.8, 326.4), (68.7, 331.6), (60.2, 321.1)], 5, 'Mostowa'),
    ('K11', [(109.6, 336.4), (123.3, 327.9), (128.3, 334.9), (115.3, 343.4)], 6, 'Mostowa, corner of Sienkiewicza'),
    ('K12', [(85.3, 310.4), (91.3, 318.4), (97.3, 313.9), (91.3, 305.9)], None, 'Mostowa'),
    ('K13', [(109.3, 285.4), (122.3, 275.4), (126.3, 281.4), (113.3, 291.4)], 4, 'behind Mostowa'),
    ('K14', [(88.3, 262.4), (99.3, 255.4), (102.3, 260.4), (91.3, 267.4)], None, 'behind Mostowa'),
    ('K15', [(-161, -24), (-151, -30.8), (-146.5, -24), (-156.5, -17)], 6, 'Wojska Polskiego, off the market'),
    ('K16', [(-150.5, -31.1), (-140, -38.2), (-135.5, -31.5), (-146, -24.4)], 6, 'Wojska Polskiego, off the market'),
    ('K17', [(-162, -39), (-152, -46.5), (-147, -40), (-157, -32)], 4, 'yard off the market'),
    ('K18', [(-162, -57), (-137, -73), (-133.5, -67.5), (-158.5, -51.5)], 4, 'yard off the market'),
    ('K19', [(-136, -17), (-124, -24), (-120.5, -18), (-132.5, -11)], None, 'Wojska Polskiego, off the market'),
    ('K20', [(-132, -54), (-123, -60), (-119.5, -55), (-128, -49)], None, 'yard off the market'),
    ('K21', [(-330, -101), (-318, -108), (-315, -103), (-327, -96)], 4, 'Wojska Polskiego'),
    ('K22', [(34, -51), (48.5, -61.6), (52.5, -56.2), (38, -45.6)], 5, 'Skorupki'),
    ('K23', [(21, -71), (31, -77.5), (36.5, -69), (27, -63)], 6, 'Skorupki'),
    ('K24', [(-316.7, -0.3), (-294.7, -14.3), (-289.7, -6.3), (-311.7, 7.7)], 7, 'Żabia'),
    ('K25', [(-292.7, -16.3), (-281.7, -23.3), (-277.7, -16.3), (-288.7, -9.3)], 6, 'Żabia'),
    ('K26', [(-365.7, -6.3), (-354.7, -13.3), (-350.7, -6.3), (-361.7, 0.7)], None, 'Żabia'),
    ('K27', [(-190.9, 228.7), (-178.9, 220.6), (-173.7, 228.8), (-185.7, 236.8)], 6, 'north-western side of the market'),
    # Partyzantów and Kasztanowa, read again with a local fit to the street edges (zagadka21)
    ('P01', [(637.2, 502.2), (650.7, 498.4), (648.0, 488.8), (634.5, 492.6)], 8, "Partyzantów 12, the house before today's"),
    ('P02', [(591.0, 451.4), (601.6, 448.4), (599.1, 439.8), (588.5, 442.8)], 6, "Kasztanowa 9, the house before today's"),
    ('P03', [(610.8, 385.7), (624.6, 388.2), (626.0, 380.3), (612.2, 377.8)], None, 'Kasztanowa, across the plots'),
    ('P04', [(1074.2, 514.1), (1089.6, 509.8), (1087.2, 501.1), (1071.8, 505.4)], None, 'Partyzantów, east end'),
    # the bank of the Netta below the lock, triangulated from two photographs by Henryk Poddebski of 1935 (zagadka20); heights to the ridge
    ('L01', [(472.9, -168.6), (465.9, -163.9), (462.9, -168.4), (470.0, -173.1)], 9, 'bank of the Netta, 1935'),
    ('L02', [(568.1, -156.2), (571.1, -152.1), (567.5, -149.4), (564.5, -153.5)], 6, 'bank of the Netta, 1935'),
    ('L03', [(550.2, -152.3), (562.3, -151.8), (561.8, -141.6), (549.8, -142.1)], 8, 'bank of the Netta, 1935'),
    ('L06', [(545.6, -145.7), (554.6, -136.6), (548.5, -130.5), (539.5, -139.7)], 7, 'bank of the Netta, 1935'),
    ('L07', [(448.9, -132.1), (451.4, -127.4), (446.9, -125.0), (444.4, -129.8)], 7, 'bank of the Netta, 1935'),
    ('L08', [(518.5, -123.8), (510.2, -119.0), (507.2, -124.2), (515.5, -129.0)], 7, 'bank of the Netta, 1935'),
    ('N01', [(481.3, -100.9), (467.3, -90.8), (461.3, -99.1), (475.2, -109.2)], 6, 'bank of the Netta, 1935'),
    ('N02', [(408.7, -100.2), (416.7, -87.4), (407.4, -81.5), (399.4, -94.3)], 10, 'bank of the Netta, 1935'),
    ('N04', [(391.6, -78.9), (383.8, -74.8), (380.7, -80.6), (388.5, -84.7)], 6, 'bank of the Netta, 1935'),
    ('N07', [(476.8, -82.5), (486.9, -68.5), (480.6, -63.9), (470.4, -77.9)], 5, 'bank of the Netta, 1935'),
    ('N08', [(489.2, -61.3), (493.6, -54.7), (488.4, -51.2), (484.0, -57.8)], 5, 'bank of the Netta, 1935'),
    ('N10', [(515.7, -54.7), (517.8, -49.6), (514.2, -48.1), (512.1, -53.2)], 3, 'bank of the Netta, 1935'),
    ('E01', [(466.2, 54.5), (469.8, 67.3), (463.7, 69.0), (460.2, 56.2)], 5, 'bank of the Netta, 1935'),
    ('E02', [(450.2, 78.0), (452.3, 84.9), (447.6, 86.3), (445.6, 79.4)], 5, 'bank of the Netta, 1935'),
    ('E04', [(456.8, 86.7), (458.8, 95.1), (453.1, 96.4), (451.1, 88.0)], 5, 'bank of the Netta, 1935'),
    ('E06', [(403.1, 130.4), (404.6, 139.5), (398.8, 140.5), (397.3, 131.4)], 6, 'bank of the Netta, 1935'),
    ('E08', [(481.2, 98.7), (475.1, 103.0), (472.7, 99.5), (478.8, 95.2)], 5, 'bank of the Netta, 1935'),
    ('E09', [(506.2, 87.9), (497.9, 93.5), (493.8, 87.4), (502.1, 81.8)], 5, 'bank of the Netta, 1935'),
    ('E13', [(493.0, 108.1), (486.4, 112.7), (483.0, 107.7), (489.6, 103.1)], 5, 'bank of the Netta, 1935'),
    ('E14', [(478.0, 120.7), (477.0, 125.0), (473.7, 124.2), (474.8, 119.9)], 4, 'bank of the Netta, 1935'),
]

MORE = json.loads((Path(__file__).resolve().parents[1] / "heritage/roofs-1944.json").read_text())["roofs"]
BARAKI = json.loads((Path(__file__).resolve().parents[1] / "heritage/roofs-1944-baraki.json").read_text())["roofs"]
MIASTO = json.loads((Path(__file__).resolve().parents[1] / "heritage/roofs-1944-miasto.json").read_text())["roofs"]
_W, _S, _E, _N = json.loads((Path(__file__).resolve().parents[1] / "area-dawny.json").read_text())["bbox"]
MIASTO = [r for r in MIASTO if all(_W + .0002 < lonlat(x, y)[0] < _E - .0005 and _S + .0003 < lonlat(x, y)[1] < _N - .0003 for x, y in r["corners"])]  # roofs off the map are dropped
MISREAD = {"H172",                                                        # a pale path on the river bank by Spartak, not a roof
           "H049"}                                                        # the house that still stands at Chreptowicza 10: the photograph lies some metres off there
GREY = ["#6f675a", "#625a4e", "#7b7161", "#5a5148"]
TYPE = (" The photograph from the air proves that it stood; boards, windows and roofing follow the ordinary timber buildings of the town and are an estimate.")


def barn(number, w, d):
    """A barn or shed of upright boards: a plank gate in the long side, no windows, shingles."""
    pick = random.Random(number)
    wall, roof = pick.choice(GREY), pick.choice(["#6a6256", "#5b554c", "#4f4a43"])
    eave = 2.4 if w < 9 else 2.9
    ridge = eave + min(.5 * d, 3.6)
    at, half = w * pick.choice((.35, .5, .65)), 1.35 if w > 9 else .8
    blocks = [dict(rect_m=[at - half, at + half, -.1, .02], from_m=.05, to_m=eave - .35, color="#4c443a", top="#4c443a", pattern="timber_upright")]
    blocks += [dict(rect_m=[at - half, at + half, -.15, -.09], from_m=y, to_m=y + .14, color=wall, top=wall) for y in (.5, eave - .95)]
    blocks += [dict(rect_m=[x - .06, x + .06, -.13, .02], from_m=0, to_m=eave - .25, color=roof, top=roof) for x in (at - half, at, at + half)]
    return dict(colors=colors(wall, roof, plinth="#8c877c"), bodies=[dict(rect_m=[0, w, 0, d], height_m=eave, plinth_m=.1, color=wall, pattern="timber_upright")],
                roofs=[dict(rect_m=[0, w, 0, d], kind="gable", ridge="parallel", eave_m=eave, ridge_m=ridge, overhang_m=.35, color=roof, verge_m=.2, gable=wall, pattern="timber_upright")], stacks=[], blocks=blocks)


def timber(number, w, d):
    return drewniane.old(str(number), dict(front_at="front", bodies=[dict(rect_m=[0, w, 0, d], height_m=2.8)]))


def by_the_church(ghost, number, key, plan, where):
    """3 Maja, the last house before the basilica: bare boards, folded shutters and a big hipped roof of sheet, after a postcard of 1915."""
    _, _, w, d, yard, mid = plan
    face = (-yard[0], -yard[1])                                                               # the corners were read from the yard side; its front is to the street
    board, sheet, dark, shutter = "#85745f", "#8b8a84", "#4a4037", "#a39a88"
    e, top, m = 3.2, 8.2, d / 2
    P = Pen()
    P.solid("tent", [(-.45, -.45), (w + .45, -.45), (w + .45, d + .45), (-.45, d + .45)], e, top, sheet, sheet, ridge_m=[[4.1, m], [w - 4.1, m]])
    for k in range(int((w - 1) / .8)):                                                        # standing seams on the slope to the street
        t = .7 + .8 * k
        up = min(1.0, (t + .45) / 4.55, (w + .45 - t) / 4.55)
        P.solid("loft", [(t - .03, -.45), (t + .03, -.45), (t + .03, -.45 + up * (m + .45)), (t - .03, -.45 + up * (m + .45))], e, e + up * (top - e) + .06, "#6c6b66",
                axis="d", ends_m=[[t - .03, t + .03, e - .02, e + .06], [t - .03, t + .03, e + up * (top - e) - .02, e + up * (top - e) + .06]], caps=[True, True])
        del P.blocks[-1]["plan_m"]
    P.box(-.5, w + .5, -.55, -.43, e - .12, e + .03, dark)                                     # the gutter
    a, b = (0, 0), (w, 0)
    for t, wide in ((1.8, 1.0), (7.6, 1.0)):
        P.on(a, b, t - wide / 2 - .1, t + wide / 2 + .1, .25, 2.7, "#6b5d4c", .05)
        P.on(a, b, t - wide / 2, t + wide / 2, .25, 2.6, "#5c4f41", .08, pattern="timber_upright")
        P.box(t - .7, t + .7, -.8, 0, -.3, .25, "#a9a396")
    for t in (3.5, 5.4, 9.7, 11.8, 13.9, 16.0, 18.1):                                         # the first two read off the card, closed by shutters with pale edges
        P.window(a, b, t, 1.15, 1.05, 2.75, 2, 2, "#e4dfd2", "#4d575c", "#e4dfd2")
        if t < 6:
            for s in (-1, 1):
                P.on(a, b, t + s * .29 - .27, t + s * .29 + .27, 1.07, 2.73, shutter, .12)
                P.on(a, b, t + s * .29 - .17, t + s * .29 + .17, 1.2, 1.8, "#8e8573", .135)
                P.on(a, b, t + s * .29 - .17, t + s * .29 + .17, 1.95, 2.6, "#8e8573", .135)
    for line, n in ((((w, 0), (w, d)), 2), (((w, d), (0, d)), 5), (((0, d), (0, 0)), 2)):
        long = math.dist(*line)
        for k in range(n):
            P.window(*line, long * (k + .5) / n, 1.0, 1.05, 2.6, 2, 2, "#e4dfd2", "#4d575c", "#d8d2c3")
    t, front, back = 8.6, 1.1, 3.6                                                            # the dormer
    P.box(t - .8, t + .8, front, back, e + 1.0, e + 2.75, board, pattern="timber_upright")
    P.window((t - .8, front), (t + .8, front), .8, .8, e + 1.55, e + 2.55, 2, 2, "#e4dfd2", "#4d575c", "#d8d2c3")
    P.solid("tent", [(t - 1.0, front - .25), (t + 1.0, front - .25), (t + 1.0, back + .5), (t - 1.0, back + .5)], e + 2.7, e + 3.4, sheet, sheet, ridge_m=[[t, front - .25], [t, back + .5]])
    P.box(12.2, 12.9, m - .3, m + .3, top - .5, top + .9, "#8d5a48", "#5a4a42")
    return ghost(number, "Drewniany dom przy kościele, dawna ulica Długa (nie istnieje)", lonlat(*mid), face, w, d,
                 dict(colors=colors(board, sheet, plinth="#a39c8f"), bodies=[dict(rect_m=[0, w, 0, d], height_m=e, plinth_m=.3, color=board, pattern="timber")], roofs=[], stacks=[], blocks=P.blocks),
                 f"Roof {key} of the survey of the aerial photographs of October 1944 ({where}): the place within a few metres and the length are read. A postcard of 1915 taken before the church (fotopolska.eu and "
                 "jzi.org.pl, looked at, not copied) shows on this side of the street a low house of bare boards with a hipped roof of sheet, a dormer, two doors and two windows behind shutters. "
                 "That it is the same house is likely, not sure: the perspective puts it some ten metres nearer to the church. The part further from the church, the back and the chimney are guessed.")


def lost(ghost, number, key, plan, high, where, yard=False):
    (ax, ay), (bx, by), w, d, face, mid = plan
    if key == "K02":
        return by_the_church(ghost, number, key, plan, where)
    if (high or 5) < 6:
        shed = yard or w < 8 or w > 19
        return ghost(number, "Dawna stodoła lub szopa (nie istnieje)" if shed else "Dawny dom drewniany (nie istnieje)", lonlat(*mid), face, w, d, (barn if shed else timber)(number, w, d),
                     f"Roof {key} of the survey of the aerial photographs of October 1944 ({where}): the place within a few metres and the length are read." + TYPE)
    rise = max(1.4, min(3.4, d * .38))
    eave = max(2.6, (high or 5) - rise)
    floors = 2 if eave > 5 else 1
    white, sheet = "#eceae4", "#d3d0c8"
    P, count = Pen(), max(2, round(w / 3.6))
    for a, b in (((0, 0), (w, 0)), ((w, d), (0, d))):
        for k in range(count):
            for f in range(floors):
                low = eave / floors * f + .9
                P.window(a, b, w * (k + .5) / count, 1, low, low + min(1.5, eave / floors - 1.2), 2, 2, "#dcd9d1", "#8d9499", "#f6f4ef")
    return ghost(number, "Dawny dom (nie istnieje)", lonlat(*mid), face, w, d,
                 dict(colors=colors(white, sheet, plinth="#d9d6cf"), bodies=[dict(rect_m=[0, w, 0, d], height_m=eave, plinth_m=.3, color=white)],
                      roofs=[dict(rect_m=[0, w, 0, d], kind="gable", ridge="parallel", eave_m=eave, ridge_m=eave + rise, overhang_m=.3, color=sheet, verge_m=.2, gable=white)],
                      stacks=[], blocks=P.blocks),
                 f"Roof {key} of the survey of the aerial photographs of October 1944 ({where}): the place within a few metres and the length are read, "
                 + ("the height comes from the shadow, " if high else "the height is guessed, ") + "the far slope, walls and windows are guessed.")


def cottage(number, w, d):
    """A poor white cottage of Baraki between the canals: low walls, a steep roof of grey shingles or felt, small four-pane windows,
    a plank door and a brick chimney; under a few metres long, a white shed with a plank gate."""
    pick = random.Random(number)
    white, roof = pick.choice(["#ecebe5", "#e7e4dc", "#efede7"]), pick.choice(["#6d675e", "#5f5a52", "#77705f"])
    if w < 6.5:
        eave = 2.2
        blocks = [dict(rect_m=[w * .35, w * .35 + 1.3, -.08, .02], from_m=.05, to_m=1.9, color="#6b6255", top="#6b6255", pattern="timber_upright")]
        return dict(colors=colors(white, roof, plinth="#cfccc4"), bodies=[dict(rect_m=[0, w, 0, d], height_m=eave, plinth_m=.1, color=white)],
                    roofs=[dict(rect_m=[0, w, 0, d], kind="gable", ridge="parallel", eave_m=eave, ridge_m=eave + min(.45 * d, 2.2), overhang_m=.3, color=roof, verge_m=.15, gable=white)],
                    stacks=[], blocks=blocks)
    eave = round(pick.uniform(2.3, 2.7), 2)
    P = Pen()
    door = w * pick.choice((.3, .5, .7))
    for a, b in (((0, 0), (w, 0)), ((w, d), (0, d))):
        for k in range(max(2, round(w / 3.4))):
            at = w * (k + .5) / max(2, round(w / 3.4))
            if a == (0, 0) and abs(at - door) < 1.1:
                continue
            P.window(a, b, at, .8, .85, 1.85, 2, 2, "#dcd9d1", "#7f878c", "#f6f4ef")
    blocks = P.blocks + [dict(rect_m=[door - .45, door + .45, -.08, .02], from_m=.1, to_m=1.95, color="#5e554a", top="#5e554a", pattern="timber_upright"),
                         dict(rect_m=[w * .45, w * .45 + .5, d * .45, d * .45 + .5], from_m=eave, to_m=eave + min(.5 * d, 2.6) + .6, color="#9a5a44", top="#7d4a39")]
    return dict(colors=colors(white, roof, plinth="#cfccc4"), bodies=[dict(rect_m=[0, w, 0, d], height_m=eave, plinth_m=.25, color=white)],
                roofs=[dict(rect_m=[0, w, 0, d], kind="gable", ridge="parallel", eave_m=eave, ridge_m=eave + min(.5 * d, 2.6), overhang_m=.35, color=roof, verge_m=.2, gable=white)],
                stacks=[], blocks=blocks)


def village(number, w, d, kind):
    """A white timber house of the outskirts (Zarzecze, Lipowiec, Rajgrodzka, Klonownica...): a little better off than in Baraki —
    a porch under its own gable, dark shutters, a boarded gable, a brick chimney; barns and sheds white with a plank gate."""
    if kind != "house" or w < 6.5:
        out = barn(number, w, d) if w >= 6.5 else cottage(number, w, d)
        white = random.Random(number).choice(["#ecebe5", "#e7e4dc", "#efede7"])
        for b in out["bodies"]:
            b["color"] = white
        for r in out["roofs"]:
            r["gable"] = white
        out["colors"] = colors(white, out["roofs"][0]["color"], plinth="#cfccc4")
        return out
    pick = random.Random(number)
    white, roof = pick.choice(["#ecebe5", "#e7e4dc", "#efede7"]), pick.choice(["#6d675e", "#5f5a52", "#77705f", "#7a5a4c"])
    shutter = pick.choice(["#3f4a3c", "#4a3a2e", "#3b4550"])
    eave = round(pick.uniform(2.6, 3.0), 2)
    rise = min(.55 * d, 3.2)
    P = Pen()
    door = w * pick.choice((.35, .5, .65))
    count = max(2, round(w / 3.2))
    blocks = []
    for a, b in (((0, 0), (w, 0)), ((w, d), (0, d))):
        for k in range(count):
            at = w * (k + .5) / count
            if a == (0, 0) and abs(at - door) < 1.4:
                continue
            P.window(a, b, at, .9, .9, 2.05, 2, 3, "#dcd9d1", "#7f878c", "#f6f4ef")
            if a == (0, 0):
                blocks += [dict(rect_m=[x, x + .42, -.07, .01], from_m=.9, to_m=2.05, color=shutter, top=shutter) for x in (at - .92, at + .5)]
    porch = [dict(rect_m=[door - 1.1, door + 1.1, -1.6, 0], from_m=0, to_m=.25, color="#b9b4aa", top="#b9b4aa"),
             dict(rect_m=[door - 1.1, door + 1.1, -1.6, 0], from_m=.25, to_m=2.4, color=white, top=white, pattern="timber_upright"),
             dict(rect_m=[door - .45, door + .45, -1.66, -1.58], from_m=.3, to_m=2.1, color="#5e554a", top="#5e554a", pattern="timber_upright"),
             dict(rect_m=[w * .55, w * .55 + .5, d * .45, d * .45 + .5], from_m=eave, to_m=eave + rise + .6, color="#9a5a44", top="#7d4a39")]
    return dict(colors=colors(white, roof, plinth="#cfccc4"), bodies=[dict(rect_m=[0, w, 0, d], height_m=eave, plinth_m=.35, color=white)],
                roofs=[dict(rect_m=[0, w, 0, d], kind="gable", ridge="parallel", eave_m=eave, ridge_m=eave + rise, overhang_m=.4, color=roof, verge_m=.25, gable=white, pattern="timber_upright"),
                       dict(rect_m=[door - 1.25, door + 1.25, -1.75, .2], kind="gable", ridge="perpendicular", eave_m=2.4, ridge_m=3.3, overhang_m=.15, color=roof, verge_m=.1, gable=white)],
                stacks=[], blocks=P.blocks + blocks + porch)


def frame(ring):
    """The long front turned to the sun (south), the depth grown northwards: the slope in shadow does not show."""
    ring = list(ring)
    if math.dist(ring[0], ring[1]) < math.dist(ring[1], ring[2]):
        ring = ring[1:] + ring[:1]
    a, b, c, d = ring
    if (a[1] + b[1]) > (c[1] + d[1]):
        a, b, c, d = c, d, a, b
    w, deep = math.dist(a, b), math.dist(b, c)
    inward = ((c[0] - b[0]) / deep, (c[1] - b[1]) / deep)
    return a, b, w, deep, inward


def gap(ghost, number, plan, r):
    """A house in a hole of the old view: a ruin on the Rynek or a main street as a white house of its height, the others by type, as their neighbours from the older surveys."""
    a, b, w, d, face, mid = plan
    known = (f"{'Roofless walls' if r['ruin'] else 'Roof'} {r['id']} on the aerial photographs of October 1944 ({r['street']}; exposure {r['photo']}): a hole in the old view until round {r.get('round', 54)}. {r['note']} "
             + ("The town was fought over in 1944 and this view shows it before the war, so the house stands here whole. " if r["ruin"] else "")
             + "Place and size are read; walls, windows, porch and roofing are a guess by type.")
    if r["high_m"] and r["high_m"] >= 6:
        out = lost(ghost, number, r["id"], plan, r["high_m"], r["street"])
        out["entry"]["evidence"] = known + " The height is guessed."
        return out
    house = r["kind"] == "house" and w >= 6.5
    form = village(number, w, d, r["kind"]) if r["look"] == "white" else (timber if house else barn)(number, w, d)
    return ghost(number, "Dawny dom drewniany (nie istnieje)" if house else "Dawna stodoła lub szopa (nie istnieje)", lonlat(*mid), face, w, d, form, known)


def houses(ghost, taken=(), kept=()):
    """`taken`: plans of lost houses known better; `kept`: (way, plan) of old houses that still stand. Those come first."""
    known = [(n, p) for n, p in (*taken, *kept)]
    out = []
    rows = [(n, key, ring, high, where, None) for n, (key, ring, high, where) in enumerate(ROOFS, 314)]
    rows += [(n, f"H{n - 499:03d}", r["corners"], None, "second survey, exposure " + r["photo"], r) for n, r in enumerate(MORE, 500)]
    rows += [(n, key, ring, high, where, None) for n, (key, ring, high, where) in enumerate(GAPS, 720)]
    rows += [(n, r["id"], r["corners"], "baraki", r["where"], None) for n, r in enumerate(BARAKI, 2000)]
    rows += [(n, r["id"], r["corners"], "miasto", r["sector"], r) for n, r in enumerate(MIASTO, 2200)]
    rows += [(n, r["id"], r["corners"], "gap", r["street"], r) for n, r in enumerate(dziury1944.ROOFS, dziury1944.FIRST)]
    for number, key, ring, high, where, more in rows:
        if key in MISREAD or key in wiek_gpr.SAME_ROOF | dach1944.SAME_ROOF or number in dziury1944.GONE:
            continue
        east, north = (0, 0) if number in dziury1944.MOVED else (wiek_gpr.MOVED | dach1944.MOVED).get(key, (0, 0))
        ring = dziury1944.MOVED.get(number, ring)
        a, b, w, deep, inward = frame([(x + east, y + north) for x, y in ring])
        for d in (max(deep, min(9, deep * 1.5)), deep):
            corners = [a, b, (b[0] + inward[0] * d, b[1] + inward[1] * d), (a[0] + inward[0] * d, a[1] + inward[1] * d)]
            plan = Polygon([lonlat(*p) for p in corners])
            clash = [n for n, p in known if p.intersection(plan).area > .08 * plan.area]
            if not clash:
                break
        if clash:
            print("from the air:", key, "gives way to", clash[:3])
            continue
        mid = (sum(p[0] for p in corners) / 4, sum(p[1] for p in corners) / 4)
        face = (-inward[0], -inward[1])
        if more and "street_at" in more and (more["street_at"][0] - mid[0]) * face[0] + (more["street_at"][1] - mid[1]) * face[1] < 0:      # the door looks to the street
            a, b, face = b, a, inward
        if high == "baraki":                                       # Baraki between the canals: poor white cottages (user's account; sizes from the air)
            out.append(ghost(number, "Dawna chałupa na Barakach (nie istnieje)" if w >= 6.5 else "Dawna szopa na Barakach (nie istnieje)", lonlat(*mid), face, w, d,
                             cottage(number, w, d), f"Roof {key} read on the aerial photographs of October 1944 ({where}, Baraki): place and size are read; "
                             "walls, windows and roof are a guess at a poor timber cottage, white because its look is not known."))
        elif high == "miasto":                                     # the rest of the town: white timber houses a little better off (user's wish)
            house = more["kind"] == "house" and w >= 6.5
            out.append(ghost(number, "Dawny dom drewniany (nie istnieje)" if house else "Dawna stodoła lub szopa (nie istnieje)", lonlat(*mid), face, w, d,
                             village(number, w, d, more["kind"]), f"Roof {key} read on the aerial photographs of October 1944 ({where}; confidence {more['confidence']}): "
                             "place and size are read; walls, windows, porch and roof are a guess at an ordinary timber house of the outskirts, white because its look is not known."))
        elif high == "gap":
            out.append(gap(ghost, number, (a, b, w, d, face, mid), more))
        else:
            out.append(lost(ghost, number, key, (a, b, w, d, face, mid), high, where, bool(more) and more["street_m"] > 30))
        known.append((key, plan))
    return out
