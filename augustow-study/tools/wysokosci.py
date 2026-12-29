"""Heights of the whole town against the surface model: the houses whose eave or ridge stood wrong in round 60.

przymiar.py did this for the roofs of round 58; the same rows are used here, after a comparison of every modelled house of the town with the GUGiK surface model.
A wall that grows or shrinks moves its floors apart and keeps the size of every window: a window is not stretched to fill a taller wall.

HOUSES: way -> (part of the roof, kind or None for as drawn, eave, ridge, None or the depths of the main body and what stands out of it as in po_obrysie.DEEP)."""
from copy import deepcopy

import przymiar

HOUSES = {
    "245150839": (0, "gable parallel", 6.7, 10.6, None),   # 3 Maja 46: was 6.3, 10.6
    "245877213": (0, None, 3.7, 7.1, None),   # 3 Maja 63: was 5.6, 11.3
    "252118563": (0, None, 7.3, 10.6, None),   # Agrestowa 3: was 5.2, 9.7
    "252118562": (0, None, 6.0, 11.4, None),   # Agrestowa 4: was 4.1, 11.3
    "252118571": (0, None, 8.7, 11.2, None),   # Agrestowa 5: was 7.4, 11.1
    "252113643": (0, None, 4.6, 8.9, None),   # Bociania 2: was 3.4, 8.4
    "252113627": (0, None, 6.5, 9.5, None),   # Bociania 4: was 6.0, 8.8
    "252113646": (0, "gable parallel", 8.5, 11.4, None),   # Bociania 6: was 9.4, 10.2
    "247159132": (0, "hip perpendicular", 8.0, 10.2, None),   # Borki 2: was 7.4, 9.6
    "246799397": (0, None, 8.6, 11.4, None),   # Cicha 3: was 8.5, 10.3
    "246799395": (0, None, 7.9, 9.8, None),   # Cicha 4: was 7.2, 9.4
    "246799390": (0, None, 8.6, 11.4, None),   # Cicha 5: was 8.5, 10.3
    "246799394": (0, None, 8.3, 9.7, None),   # Cicha 6: was 7.4, 9.2
    "247162231": (0, "gable parallel", 7.4, 10.0, None),   # Cienista 12: was 7.4, 9.2
    "247162238": (0, None, 7.9, 9.9, None),   # Cienista 2: was 6.7, 8.8
    "247162203": (0, "half_hip parallel", 5.0, 8.9, None),   # Cienista 4: was 3.2, 7.3
    "244139890": (0, None, 8.7, 10.4, (2.41, 11.93, 0, 9.72, [('low', [5.6, 9.2, 0, 2.41], 7.2), ('low', [0.4, 5.6, 11.93, 16.5], 7.6)])),   # Dąbrowskiego 5: was 7.2, 9.0
    "244139891": (0, None, 8.4, 10.3, None),   # Dąbrowskiego 7: was 7.1, 8.8
    "244222589": (0, None, 9.0, 11.3, None),   # Garncarska 1: was 8.1, 9.8
    "244222593": (0, None, 8.6, 10.4, None),   # Garncarska 10: was 7.9, 9.8
    "244141890": (0, None, 8.2, 10.4, None),   # Garncarska 2: was 7.4, 9.6
    "244389006": (0, None, 9.0, 11.3, None),   # Garncarska 3: was 8.1, 9.8
    "244222594": (0, None, 8.5, 10.3, None),   # Garncarska 4: was 7.4, 9.3
    "244389004": (0, None, 8.5, 10.3, None),   # Garncarska 6: was 7.4, 9.3
    "244389005": (0, None, 8.6, 10.4, None),   # Garncarska 8: was 7.9, 9.8
    "440237142": (0, "gable parallel", 8.2, 10.6, (0, 8.82, 0, 8.76, [('high', [0.4, 3.6, 8.82, 10.8], 7.5)])),   # Jasna: was 7.6, 9.4
    "440237175": (0, None, 7.9, 10.3, None),   # Jasna: was 7.2, 9.4
    "440039900": (0, None, 4.7, 9.6, None),   # Jeziorna 12: was 3.9, 7.5
    "247402147": (0, None, 6.8, 7.2, None),   # Kasztanowa 11: was 6.8, 8.2
    "247402139": (0, None, 6.8, 7.2, None),   # Kasztanowa 13: was 6.8, 8.2
    "247402144": (0, None, 5.3, 9.1, None),   # Kasztanowa 17: was 4.4, 8.4
    "247403347": (0, None, 8.7, 10.3, None),   # Kasztanowa 24: was 7.3, 9.3
    "247403344": (0, None, 8.2, 10.1, None),   # Kasztanowa 24a: was 7.0, 9.6
    "247403353": (0, None, 8.5, 10.4, None),   # Kasztanowa 24b: was 7.0, 9.6
    "247403351": (0, None, 8.2, 10.1, None),   # Kasztanowa 24c: was 7.0, 9.6
    "247403332": (0, None, 8.5, 10.4, None),   # Kasztanowa 24d: was 7.0, 9.6
    "247403339": (0, None, 7.9, 9.5, None),   # Kasztanowa 31b: was 7.3, 9.0
    "247403341": (0, None, 7.7, 9.5, None),   # Kasztanowa 42: was 7.1, 8.4
    "247402151": (0, "gable parallel", 8.3, 10.2, None),   # Kasztanowa 8: was 7.8, 9.6
    "247402143": (0, None, 7.0, 11.0, None),   # Kasztanowa 9: was 7.0, 10.0
    "247402146": (0, None, 8.4, 11.0, None),   # Kasztanowa 9A: was 7.0, 10.0
    "250088274": (0, None, 4.2, 8.2, None),   # Kościuszki 12: was 3.0, 6.2
    "250088280": (0, None, 7.2, 8.7, None),   # Kościuszki 2: was 6.6, 7.7
    "439609590": (0, None, 5.1, 7.9, None),   # Kościuszki 29: was 4.6, 7.6
    "250091723": (0, None, 7.0, 9.3, (2.06, 10.36, 0, 7.44, [('low', [0.4, 3.6, 0, 2.06], 3.6), ('high', [4.0, 6.0, 10.36, 12.2], 7.5)])),   # Kościuszki 29a: was 6.6, 7.4
    "250091694": (0, "hip parallel", 8.1, 10.0, None),   # Kościuszki 34: was 6.9, 9.6
    "250088281": (0, None, 5.6, 9.0, None),   # Kościuszki 4: was 4.6, 8.7
    "250091692": (0, "hip perpendicular", 9.0, 10.9, None),   # Kościuszki 47: was 8.9, 9.7
    "250091689": (0, None, 5.6, 10.8, None),   # Kościuszki 49: was 5.2, 10.2
    "250091704": (0, "hip parallel", 8.6, 10.7, None),   # Kościuszki 54: was 7.6, 8.8
    "250088275": (0, "hip parallel", 6.8, 8.7, None),   # Kościuszki 8: was 6.3, 7.7
    "247161237": (0, None, 3.9, 6.8, None),   # Kręta 13: was 3.4, 5.8
    "247161246": (0, None, 4.0, 8.5, None),   # Kręta 3: was 3.5, 6.4
    "247161235": (0, None, 4.0, 8.5, None),   # Kręta 5: was 3.5, 6.4
    "247161231": (0, None, 7.9, 12.2, (1.78, 11.7, 0, 7.82, [('high', [3.2, 7.2, 0, 1.78], 7.3)])),   # Kręta 9A: was 5.9, 11.5
    "250098918": (0, None, 6.8, 10.2, None),   # Kwaśna: was 8.0, 10.0
    "250081582": (0, None, 7.3, 8.9, None),   # Kwaśna 1: was 6.8, 8.2
    "250081596": (0, None, 7.3, 8.9, None),   # Kwaśna 1A: was 6.8, 8.2
    "250081592": (0, None, 5.8, 10.0, (0, 13.51, 0, 10.15, [])),   # Kwaśna 2: was 6.4, 9.0
    "250098908": (0, None, 4.7, 8.5, None),   # Kwaśna 34a: was 4.4, 7.9
    "250098898": (0, None, 6.8, 10.2, None),   # Kwaśna 43: was 8.0, 10.0
    "250098916": (0, None, 8.4, 10.4, None),   # Kwaśna 46: was 7.4, 8.8
    "250081571": (0, None, 8.0, 9.5, None),   # Kwaśna 5: was 7.2, 8.6
    "250081575": (0, None, 4.5, 7.6, None),   # Kwaśna 7: was 3.8, 7.2
    "439564732": (0, None, 5.6, 9.6, None),   # Liliowa 27: was 5.8, 10.3
    "252119868": (0, None, 7.7, 10.6, None),   # Malinowa (na mapie 46): was 6.4, 10.5
    "247160720": (0, None, 5.1, 9.2, None),   # Marii Dąbrowskiej 2: was 4.0, 9.0
    "247160654": (0, None, 7.9, 9.6, None),   # Marii Dąbrowskiej 7: was 7.3, 9.2
    "245471693": (0, None, 10.1, 15.7, None),   # Mostowa 12: was 9.3, 14.6
    "246795852": (0, None, 7.7, 9.7, None),   # Nad Nettą 13: was 8.6, 9.7
    "246795860": (0, "hip parallel", 7.8, 9.8, None),   # Nad Nettą 16: was 8.6, 9.7
    "246795856": (0, None, 5.1, 7.2, None),   # Nad Nettą 5: was 5.6, 7.7
    "246795861": (0, None, 8.6, 10.8, None),   # Nad Nettą 9: was 9.8, 10.8
    "244855470": (0, "hip perpendicular", 9.1, 10.9, None),   # Nadrzeczna 103: was 8.8, 9.6
    "244856032": (0, None, 7.6, 9.2, None),   # Nadrzeczna 110a: was 6.8, 8.0
    "244856017": (0, None, 9.1, 11.4, None),   # Nadrzeczna 116: was 7.0, 8.4
    "244856018": (0, None, 8.5, 10.2, None),   # Nadrzeczna 117: was 6.9, 8.4
    "244856025": (0, None, 8.3, 10.4, None),   # Nadrzeczna 120: was 7.0, 8.2
    "244856022": (0, None, 7.9, 10.2, None),   # Nadrzeczna 124: was 6.9, 8.2
    "244856023": (0, None, 8.1, 9.8, None),   # Nadrzeczna 126: was 6.9, 7.9
    "244856021": (0, None, 8.2, 9.9, None),   # Nadrzeczna 128: was 6.9, 8.0
    "244854891": (0, None, 3.6, 6.7, None),   # Nadrzeczna 14: was 2.9, 6.0
    "244854875": (0, None, 4.7, 8.9, None),   # Nadrzeczna 18: was 3.7, 8.2
    "244854903": (0, None, 4.2, 7.7, None),   # Nadrzeczna 22: was 3.5, 7.1
    "244854921": (0, None, 7.8, 10.1, (0, 9.36, 0, 11.43, [('high', [0.4, 10.8, 9.36, 12.8], 7.1)])),   # Nadrzeczna 24: was 6.6, 8.0
    "244854908": (0, "hip parallel", 8.4, 10.2, None),   # Nadrzeczna 27: was 7.4, 10.0
    "244854878": (0, None, 9.2, 11.2, None),   # Nadrzeczna 36: was 6.9, 8.0
    "244854885": (0, None, 8.3, 10.1, None),   # Nadrzeczna 46: was 7.2, 8.0
    "244854917": (0, "gable parallel", 7.7, 9.1, None),   # Nadrzeczna 48: was 7.4, 8.2
    "1085184686": (0, None, 6.8, 8.4, None),   # Nadrzeczna 51A: was 6.0, 7.6
    "244854925": (0, None, 8.0, 9.8, None),   # Nadrzeczna 55: was 7.7, 8.8
    "244854886": (0, None, 8.2, 10.3, None),   # Nadrzeczna 56: was 6.9, 7.6
    "244854915": (0, None, 7.8, 9.7, None),   # Nadrzeczna 56a: was 6.8, 7.6
    "245481819": (0, None, 4.2, 8.1, None),   # Nadrzeczna 6: was 3.6, 7.4
    "244854871": (0, "hip parallel", 8.5, 10.4, (2.12, 11.0, 0, 7.88, [('low', [3.6, 7.2, 0, 2.12], 4.6)])),   # Nadrzeczna 63: was 6.8, 6.9
    "244854896": (0, None, 8.1, 9.5, None),   # Nadrzeczna 71: was 7.0, 8.0
    "245481821": (0, None, 4.2, 8.2, None),   # Nadrzeczna 8: was 3.7, 7.6
    "244855466": (0, None, 8.0, 9.2, None),   # Nadrzeczna 90: was 7.0, 8.2
    "244855469": (0, "hip parallel", 8.3, 10.0, None),   # Nadrzeczna 92: was 6.9, 7.8
    "252114479": (0, None, 9.7, 11.8, None),   # Niewykończony dom z białych bloczków silikatowych, przy ul. Łąkowej (bez numeru): was 7.4, 11.7
    "245164269": (0, None, 3.6, 8.3, None),   # Ogrodowa 1: was 4.0, 7.9
    "245164267": (0, None, 4.1, 9.0, None),   # Ogrodowa 3: was 4.0, 8.0
    "245164265": (0, None, 7.3, 10.4, None),   # Ogrodowa 7: was 6.0, 9.6
    "247405249": (0, None, 7.6, 9.7, None),   # Partyzantów 1: was 6.9, 8.4
    "247403660": (0, None, 8.3, 11.3, None),   # Partyzantów 16: was 7.4, 10.4
    "247405248": (0, None, 4.3, 8.5, None),   # Partyzantów 17: was 3.7, 8.2
    "247405241": (0, None, 8.0, 10.3, None),   # Partyzantów 19a: was 7.0, 8.4
    "247404181": (0, None, 8.3, 11.3, (0, 9.67, 3.39, 8.39, [])),   # Partyzantów 30a: was 7.6, 9.6
    "247404170": (0, None, 4.4, 8.6, None),   # Partyzantów 36: was 3.6, 8.1
    "247403643": (0, None, 7.6, 9.2, None),   # Partyzantów 4: was 7.0, 7.9
    "247404179": (0, None, 6.6, 10.1, None),   # Partyzantów 40: was 6.4, 8.8
    "247403647": (0, None, 8.0, 10.3, None),   # Partyzantów 8: was 7.0, 8.6
    "247403628": (0, None, 8.0, 10.3, None),   # Partyzantów 8B: was 7.0, 8.6
    "247403641": (0, None, 7.2, 8.9, None),   # Partyzantów 8a: was 6.5, 8.2
    "247401209": (0, None, 4.7, 8.1, None),   # Portowa 14: was 3.7, 7.2
    "247401194": (0, None, 6.8, 7.1, None),   # Portowa 2: was 5.9, 7.0
    "247401205": (0, None, 8.2, 10.5, None),   # Portowa 24: was 6.6, 8.2
    "247401200": (0, None, 7.8, 11.9, None),   # Portowa 28: was 6.1, 9.6
    "247401193": (0, None, 7.8, 11.9, None),   # Portowa 30: was 6.1, 9.6
    "247401208": (0, None, 8.1, 10.0, None),   # Portowa 36: was 6.6, 8.0
    "247401212": (0, None, 8.4, 10.0, None),   # Portowa 38: was 6.4, 8.0
    "247401270": (0, None, 8.5, 10.1, None),   # Portowa 42: was 7.0, 8.3
    "247401265": (0, None, 9.0, 11.1, None),   # Portowa 46: was 7.6, 9.4
    "247401267": (0, None, 9.4, 12.8, None),   # Portowa 48: was 8.0, 12.4
    "248213778": (0, None, 5.1, 8.3, None),   # Raginisa 8: was 3.6, 8.0
    "440039854": (0, None, 3.8, 7.6, None),   # Robotnicza 2: was 4.0, 6.8
    "440039847": (0, None, 3.8, 7.6, None),   # Robotnicza 2 (połowa południowa): was 4.1, 6.8
    "440039920": (0, None, 3.7, 7.5, None),   # Robotnicza 3: was 3.9, 6.9
    "440039882": (0, None, 3.7, 7.5, None),   # Robotnicza 3 (połowa południowa): was 3.9, 6.9
    "245946821": (0, "hip parallel", 8.3, 10.3, None),   # Rybacka 12: was 8.2, 8.4
    "245948035": (0, "gable parallel", 8.0, 9.6, None),   # Rybacka 12A: was 7.4, 7.6
    "245948023": (0, "gable parallel", 8.0, 9.6, None),   # Rybacka 14: was 7.4, 7.6
    "245948026": (0, "gable parallel", 8.8, 11.3, None),   # Rybacka 16: was 8.1, 9.9
    "245946819": (0, "hip parallel", 9.4, 11.4, None),   # Rybacka 2: was 8.9, 9.1
    "245948034": (0, "gable parallel", 8.0, 10.1, (0, 10.57, 0, 9.39, [('high', [0.4, 5.6, 10.57, 14.1], 7.3)])),   # Rybacka 22: was 7.6, 7.8
    "245948032": (0, "hip parallel", 8.2, 9.8, (2.71, 10.71, 0, 9.99, [('high', [0.4, 5.2, 0, 2.71], 8.2)])),   # Rybacka 24: was 8.0, 8.2
    "245948030": (0, "hip parallel", 8.1, 9.9, (0, 8.24, 0, 9.18, [('high', [3.6, 8.8, 8.24, 12.7], 7.6)])),   # Rybacka 26: was 7.8, 8.0
    "245946817": (0, None, 8.4, 10.6, None),   # Rybacka 6: was 7.6, 10.0
    "245946820": (0, "hip parallel", 7.6, 9.4, None),   # Rybacka 8: was 7.3, 7.5
    "246799403": (0, None, 8.6, 10.6, None),   # Sadowa 5: was 7.6, 10.3
    "247163574": (0, None, 8.4, 10.9, None),   # Stanisława Konarskiego 14: was 8.2, 9.6
    "247163570": (0, None, 9.0, 11.3, (2.43, 11.53, 0, 10.14, [('low', [5.6, 9.6, 0, 2.43], 5.0), ('low', [2.8, 9.6, 11.53, 15.5], 5.1)])),   # Stanisława Konarskiego 8: was 8.7, 10.8
    "247162945": (0, "hip perpendicular", 8.6, 10.2, None),   # Stanisława Staszica 2: was 8.7, 9.4
    "247162930": (0, None, 8.8, 11.4, None),   # Stanisława Staszica 8: was 8.7, 10.2
    "247162952": (0, None, 6.6, 9.8, None),   # Staszica 3: was 5.6, 8.8
    "247163048": (0, None, 7.9, 10.4, None),   # Staszica 44: was 6.0, 10.4
    "247405255": (0, "gable parallel", 7.7, 10.8, None),   # Szpitalna 2: was 8.4, 9.8
    "247405247": (0, None, 8.1, 10.9, None),   # Szpitalna 6: was 6.2, 8.6
    "247405550": (0, None, 4.7, 9.8, None),   # Szpitalna 8: was 3.1, 8.0
    "440042737": (0, None, 8.7, 11.3, None),   # Tartaczna 24: was 9.2, 9.8
    "440039856": (0, "gable parallel", 8.1, 11.0, (1.5, 9.58, 0, 8.95, [('high', [5.2, 8.4, 0, 1.5], 9.4)])),   # Tartaczna 3: was 7.2, 9.9
    "1085122157": (0, None, 4.6, 8.0, None),   # Tartaczna 38: was 3.8, 7.6
    "245272744": (0, "hip parallel", 4.7, 5.2, None),   # Tytoniowa: was 4.3, 4.4
    "440236313": (0, None, 3.9, 7.3, None),   # Wiejska: was 3.2, 7.2
    "252113624": (0, None, 8.5, 10.4, None),   # Wiejska 21: was 7.4, 9.4
    "252113636": (0, None, 8.8, 10.5, None),   # Wiejska 9: was 8.2, 9.7
    "247158811": (0, None, 9.6, 12.1, None),   # Wioślarska 4: was 8.6, 11.2
    "439609674": (0, None, 8.4, 12.4, None),   # Wiśniowa 76: was 8.4, 11.6
    "439609770": (0, None, 8.4, 12.4, None),   # Wiśniowa 78: was 8.4, 11.6
    "439609562": (0, None, 8.0, 11.6, None),   # Wiśniowa 82: was 8.9, 11.9
    "439609766": (0, None, 8.0, 11.3, (0, 13.56, 0, 5.92, [('low', [-0.35, 6.45, 13.56, 17.3], 5.2)])),   # Wiśniowa 88: was 8.4, 11.6
    "439609694": (0, None, 7.9, 11.4, (0, 13.62, 0, 6.09, [('low', [-0.35, 6.45, 13.62, 17.3], 5.2)])),   # Wiśniowa 90: was 8.4, 11.6
    "439609768": (0, None, 8.0, 11.7, None),   # Wiśniowa 92: was 8.4, 11.6
    "245868880": (0, None, 6.7, 10.0, None),   # Wojska Polskiego 12 (róg): was 7.9, 10.4
    "245868093": (0, None, 6.7, 9.4, None),   # Wojska Polskiego 16: was 6.3, 9.0
    "245865943": (0, None, 7.3, 11.0, None),   # Wojska Polskiego 30A: was 7.2, 9.3
    "245864589": (0, None, 8.1, 9.2, None),   # Wojska Polskiego 34: was 7.9, 9.2
    "245852699": (0, None, 3.0, 6.0, None),   # Wojska Polskiego 38: was 3.7, 7.4
    "439567096": (0, None, 9.4, 11.9, None),   # Wojska Polskiego 55C: was 8.4, 10.6
    "439564859": (0, None, 3.6, 7.1, None),   # Wojska Polskiego 55a: was 2.9, 5.9
    "246273486": (0, "gable parallel", 8.2, 10.0, None),   # Wybickiego: was 7.7, 9.6
    "246273160": (0, "hip perpendicular", 8.1, 10.3, None),   # Wybickiego 11: was 7.0, 8.2
    "246273487": (0, None, 5.4, 9.8, None),   # Wybickiego 14: was 4.6, 9.2
    "246273180": (0, "hip parallel", 8.2, 9.5, (0, 7.92, 0, 8.28, [('low', [2.8, 7.6, 7.92, 10.4], 6.5)])),   # Wybickiego 21: was 6.6, 6.7
    "246273825": (0, None, 7.1, 9.4, None),   # Wybickiego 22: was 6.0, 8.6
    "246273833": (0, None, 7.1, 9.4, None),   # Wybickiego 24: was 6.0, 8.6
    "237779521": (0, "half_hip parallel", 2.9, 7.6, None),   # Wybickiego 42: was 3.3, 7.0
    "246275409": (0, "half_hip parallel", 2.7, 6.3, None),   # Wybickiego 44: was 3.4, 7.0
    "246131085": (0, "half_hip parallel", 3.2, 7.4, None),   # Wybickiego 6: was 3.1, 6.4
    "246273181": (0, None, 3.9, 7.1, None),   # Wybickiego 7: was 3.2, 6.6
    "439564832": (0, None, 9.2, 11.5, None),   # Wypusty 24: was 8.4, 11.0
    "247406564": (0, None, 4.0, 8.0, None),   # Zacisze 4: was 3.2, 7.4
    "247406575": (0, None, 4.1, 9.6, None),   # Zacisze 6a: was 3.3, 7.1
    "246799399": (0, None, 8.1, 10.3, None),   # Zakątek 1: was 6.8, 10.1
    "247409685": (0, None, 7.4, 8.7, None),   # Zarzecze 11: was 6.9, 7.9
    "247409695": (0, None, 7.5, 9.1, None),   # Zarzecze 11a: was 6.9, 8.0
    "247410236": (0, "gable parallel", 8.6, 11.8, (0, 15.63, 0, 10.4, [])),   # Zarzecze 12: was 9.2, 11.2
    "247409696": (0, "gable parallel", 7.3, 8.9, (0, 11.32, 0, 9.44, [('low', [0.4, 6.0, 11.32, 13.0], 4.4)])),   # Zarzecze 13a: was 6.8, 8.3
    "247409692": (0, None, 7.5, 8.5, None),   # Zarzecze 15a: was 6.9, 10.2
    "247410246": (0, None, 5.4, 10.4, None),   # Zarzecze 16: was 4.6, 10.0
    "247410239": (0, None, 4.4, 8.8, None),   # Zarzecze 22: was 4.0, 8.2
    "250105393": (0, None, 8.6, 10.4, None),   # Zygmuntowska 21: was 7.6, 9.3
    "250115298": (0, None, 7.6, 10.1, None),   # Zygmuntowska 22: was 6.6, 8.2
    "250105363": (0, None, 7.8, 9.5, None),   # Zygmuntowska 25: was 6.7, 8.6
    "439610337": (0, None, 3.2, 7.8, (0, 10.74, 0, 4.86, [('high', [4.0, 4.4, 10.74, 17.2], 4.1)])),   # Zygmuntowska 28 (lewa część): was 3.0, 7.9
    "250115291": (0, "gable parallel", 7.8, 9.6, None),   # Zygmuntowska 38: was 6.8, 8.6
    "250105376": (0, None, 2.6, 5.9, None),   # Zygmuntowska 47: was 3.1, 6.8
    "250105388": (0, None, 7.2, 9.1, None),   # Zygmuntowska 49: was 6.4, 7.9
    "250105371": (0, None, 6.1, 9.0, None),   # Zygmuntowska 49A: was 6.5, 8.0
    "250115281": (0, None, 7.6, 8.8, None),   # Zygmuntowska 50: was 6.6, 8.0
    "250115304": (0, None, 7.6, 8.8, None),   # Zygmuntowska 52: was 6.3, 7.9
    "250105381": (0, None, 8.5, 11.4, None),   # Zygmuntowska 53: was 6.9, 9.6
    "250105357": (0, "hip parallel", 7.1, 8.9, None),   # Zygmuntowska 57: was 6.6, 6.7
    "250115296": (0, None, 5.3, 9.6, None),   # Zygmuntowska 60: was 4.4, 9.2
    "250105485": (0, None, 7.9, 9.8, (0, 8.51, 0, 8.47, [('low', [0.4, 3.6, 8.51, 10.1], 4.0)])),   # Zygmuntowska 61: was 6.8, 8.8
    "439567156": (0, None, 8.0, 9.8, (0, 8.95, 0, 7.96, [])),   # Łanowa 2: was 6.8, 8.3
    "439567120": (0, "gable parallel", 10.1, 12.4, None),   # Łanowa 3: was 10.0, 10.5
    "439567118": (0, "hip parallel", 9.1, 10.8, (0, 8.87, 0, 10.32, [('high', [6.4, 9.6, 8.87, 10.1], 9.3)])),   # Łanowa 7: was 9.2, 9.7
    "250081591": (0, None, 3.3, 7.5, None),   # Łazienna 27: was 4.0, 7.5
    "250080280": (0, None, 9.1, 10.7, None),   # Łazienna 5: was 8.6, 9.8
    "250085194": (0, None, 8.0, 10.5, None),   # Łazienna 65: was 7.2, 10.2
    "250085204": (0, None, 4.4, 8.3, None),   # Łazienna 67: was 3.4, 6.4
    "252115461": (0, None, 9.6, 11.7, None),   # Łąkowa 17: was 8.8, 10.4
    "244947751": (0, None, 10.1, 13.3, None),   # Ściegiennego 3: was 8.4, 13.2
    "440237112": (0, None, 4.9, 9.0, None),   # Śliwkowa: was 4.3, 8.8
    "439609750": (0, None, 8.2, 11.1, None),   # Śliwkowa 15: was 8.4, 11.6
    "439609805": (0, None, 8.2, 11.1, None),   # Śliwkowa 17: was 8.4, 11.6
    "439609676": (0, None, 8.2, 11.1, None),   # Śliwkowa 19: was 8.4, 11.6
    "439609801": (0, None, 8.8, 12.1, None),   # Śliwkowa 33: was 8.4, 11.6
    "439609803": (0, None, 8.8, 12.1, None),   # Śliwkowa 35: was 8.4, 11.6
    "440236403": (0, None, 3.7, 7.5, None),   # Śliwkowa 38: was 2.8, 7.3
    "1085122153": (0, None, 4.4, 9.1, None),   # Świerkowa 11: was 3.5, 9.0
    "440042663": (0, None, 4.5, 8.6, None),   # Świerkowa 9: was 3.2, 8.6
    "439564705": (0, None, 5.0, 8.8, None),   # Żytnia 3: was 4.2, 8.4
    "439567032": (0, None, 7.8, 9.9, None),   # Żytnia 5: was 7.5, 9.2
    "439567117": (0, None, 8.4, 10.0, None),   # Żytnia 7: was 7.5, 9.2
    "439567109": (0, None, 8.6, 10.4, None),   # Żytnia 9: was 8.0, 9.7
    "247162210": (0, None, 7.0, 9.7, None),   # Żywiczna 10: was 4.0, 9.6
    "247162200": (0, None, 7.8, 10.8, None),   # Żywiczna 4: was 7.0, 10.0
    "247162227": (0, None, 5.5, 9.0, None),   # Żywiczna 6: was 4.4, 8.6
    "247162197": (0, None, 9.3, 11.0, None),   # Żywiczna 7: was 7.6, 10.1
}

TERRACE = ("252118560 252118566 252118559 252118575 252118557 252118577 252118568 252118564 252118558 252118574 252118569 252118576 252118565 252118572 "
           "252118570 252118929 252118927 252118926 252118925").split()   # Malinowa 6-42: every little front gable ends at its own wall, as in Street View

OVERHANGS = {"229427625": {3: .12, 4: .12}}   # Kościół, ul. Waryńskiego: the eaves of the side parts came out through the white wall next to them

FLICKER = {   # thin strips that lay on the face behind them once the front had moved: colour and shape of the blocks, what to change (rect_m: only the depth)
    "245946819": {("#c9c2b5", None): {"rect_m": [-1.022, -.02]}},   # Rybacka 2
    "250085194": {("#94897a", "panel"): {"rect_m": [-.035, 0], "reach_m": [0, .035]}},   # Łazienna 65
}

WINDOWS = {   # an attic window of a side wall that hung beside its gable: side, where it was, where it goes (metres from the left end)
    "244854891": ("left", 11.2, 12.9),   # Nadrzeczna 14
    "250105382": ("right", 7.6, 3.95),   # Zygmuntowska 55
}

CORNICES = ("229427625",)   # Kościół, ul. Waryńskiego: further roofs with a cornice above the tiles

SHAPES = {   # way: arguments of reshape()
    "245162689": {'parts': [0], 'annexes': [{'rect_m': [-1, 12.5, 13.45, 26.5], 'height_m': 3.6, 'color': '#cdb0a6', 'top': '#7d8588'}], 'more': [{'shape': 'tent', 'rect_m': [0.3, 8.3, 16.4, 25.7], 'plan_m': [[0.3, 16.4], [8.3, 16.4], [8.3, 25.7], [0.3, 25.7]], 'ridge_m': [[0.6, 16.4], [0.6, 25.7]], 'from_m': 3.5, 'to_m': 6.6, 'color': '#7d8588', 'top': '#7d8588'}, {'shape': 'gable', 'rect_m': [2.4, 6.0, 12.6, 17.0], 'from_m': 4.4, 'to_m': 6.4, 'color': '#cdb0a6', 'top': '#7d8588'}]},   # 3 Maja 24
    "440237622": {'parts': [{'kind': 'half_hip', 'ridge': 'parallel', 'rect_m': [0, 14.0, 1.7, 9.7], 'eave_m': 3.3, 'ridge_m': 7.1, 'hip_from': 0.75, 'color': '#663f34'}, {'kind': 'hip', 'ridge': 'perpendicular', 'rect_m': [0, 6.2, 0, 7.0], 'eave_m': 3.3, 'ridge_m': 5.0, 'color': '#663f34', 'on_walls': False}], 'annexes': [{'rect_m': [4.6, 14.3, 9.7, 12.3], 'height_m': 3.4, 'top': '#663f34'}]},   # Jasna
    "247403336": {'eave': 6.3, 'ridge': 10.4, 'parts': [{'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [0, 13.0, 0, 9], 'eave_m': 4.3, 'ridge_m': 10.4}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [7, 16.3, 2.2, 9.0], 'eave_m': 6.3, 'ridge_m': 9.4}]},   # Kasztanowa
    "250091707": {'eave': 7.3, 'ridge': 9.8, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 9.2, 0, 9.4], 'eave_m': 7.3, 'ridge_m': 9.8}], 'annexes': [{'rect_m': [-0.4, 5.0, 8.7, 12], 'height_m': 6.4}]},   # Kościuszki 22
    "250081594": {'parts': [{'kind': 'flat', 'ridge': 'parallel', 'rect_m': [5.6, 9.9, 3.8, 10.8], 'eave_m': 4.6, 'ridge_m': 4.7, 'on_walls': False}], 'gone': [(2, 3.5, 5, 6, 5, 7)], 'more': [{'shape': 'loft', 'axis': 't', 'rect_m': [0, 5.6, 0, 10.8], 'from_m': 4.5, 'to_m': 6.75, 'ends_m': [[0, 10.8, 4.5, 5.5], [0, 10.8, 4.5, 6.75]], 'color': '#cdbd7c', 'top': '#cdbd7c'}, {'shape': 'loft', 'axis': 't', 'rect_m': [-0.4, 5.8, -0.4, 11.1], 'from_m': 5.42, 'to_m': 7.03, 'ends_m': [[-0.4, 11.1, 5.42, 5.6], [-0.4, 11.1, 6.85, 7.03]], 'color': '#6c4b3e', 'top': '#6c4b3e'}, {'shape': 'loft', 'axis': 't', 'rect_m': [5.6, 9.9, 3.8, 10.8], 'from_m': 4.5, 'to_m': 6.6, 'ends_m': [[3.8, 10.8, 4.5, 6.6], [3.8, 10.8, 4.5, 5.45]], 'color': '#cdbd7c', 'top': '#cdbd7c'}, {'shape': 'loft', 'axis': 't', 'rect_m': [5.6, 10.5, 3.2, 11.1], 'from_m': 5.28, 'to_m': 6.8, 'ends_m': [[3.2, 11.1, 6.62, 6.8], [3.2, 11.1, 5.28, 5.46]], 'color': '#6c4b3e', 'top': '#6c4b3e'}]},   # Kwaśna 5a
    "252119862": {'eave': 7.7, 'ridge': 10.6, 'parts': [{'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [0, 10.0, 0, 11.3], 'eave_m': 7.7, 'ridge_m': 10.6}], 'storeys': [{'sill_m': 1.1, 'height_m': 1.4, 'width_m': 1.3, 'bays_t_m': [2.6, 7.4]}, {'sill_m': 3.9, 'height_m': 1.3, 'width_m': 1.3, 'bays_t_m': [3.2]}, {'sill_m': 3.1, 'height_m': 2.0, 'width_m': 1.0, 'bays_t_m': [6.4]}, {'sill_m': 6.0, 'height_m': 1.6, 'width_m': 1.0, 'bays_t_m': [4.0, 6.2]}], 'front': {'balconies': [{'t_m': 6.4, 'width_m': 4.0, 'level_m': 3.0, 'depth_m': 1.0}, {'t_m': 6.2, 'width_m': 4.0, 'level_m': 5.9, 'depth_m': 1.0}]}},   # Malinowa 48
    "245166336": {'parts': [{'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [-1.0, 8.8, 0.9, 15.3], 'eave_m': 9.4, 'ridge_m': 10.0, 'plan_m': [[0, 0.95], [7.6, 0.95], [7.6, 15.25], [0, 15.25]], 'from_m': 6.8, 'overhang_m': 0.12}], 'more': [{'shape': 'tent', 'rect_m': [0, 9.2, -0.35, 1.0], 'plan_m': [[0, -0.35], [9.2, -0.35], [7.6, 1.0], [0, 1.0]], 'ridge_m': [[0, 1.0], [7.6, 1.0]], 'from_m': 6.8, 'to_m': 9.42, 'color': '#383c40', 'top': '#383c40'}, {'shape': 'tent', 'rect_m': [7.6, 9.2, -0.35, 15.3], 'plan_m': [[9.2, -0.35], [9.2, 15.3], [7.6, 15.3], [7.6, 1.0]], 'ridge_m': [[7.6, 1.0], [7.6, 15.3]], 'from_m': 6.8, 'to_m': 9.42, 'color': '#383c40', 'top': '#383c40'}]},   # Mostowa 1
    "245471697": {'parts': [0, 1, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [4.9, 11.9, 7.2, 13.1], 'eave_m': 10.9, 'ridge_m': 12.9}]},   # Mostowa 10
    "245471696": {'parts': [{'kind': 'hip', 'ridge': 'parallel', 'rect_m': [-0.3, 24, 0.3, 17], 'eave_m': 8.2, 'ridge_m': 14.0}]},   # Mostowa 12A
    "245475056": {'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 12.2, 0, 14.4], 'eave_m': 9.4, 'ridge_m': 13.5}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [1.3, 10.8, 5, 24.4], 'eave_m': 8.7, 'ridge_m': 12.3}]},   # Mostowa 15 (róg)
    "245475057": {'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 15.5, 1.3, 13.3], 'eave_m': 9.9, 'ridge_m': 13.2}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [3.2, 8.0, 6, 12.5], 'eave_m': 10.5, 'ridge_m': 11.8}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [9.1, 13.1, 6, 12.5], 'eave_m': 10.5, 'ridge_m': 13.0}], 'more': [{'shape': 'tent', 'rect_m': [-0.1, 15.6, -0.4, 1.35], 'plan_m': [[-0.1, -0.4], [15.6, -0.4], [15.6, 1.35], [-0.1, 1.35]], 'ridge_m': [[-0.1, 1.35], [15.6, 1.35]], 'from_m': 7.0, 'to_m': 9.95, 'color': '#40454a', 'top': '#40454a'}]},   # Mostowa 17
    "244856020": {'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 4.3, 1.6, 12.4], 'eave_m': 4.4, 'ridge_m': 8.0}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 4.3, 5.4, 12.6], 'eave_m': 6.9, 'ridge_m': 7.9}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [4.3, 9.5, 0, 12.6], 'eave_m': 6.8, 'ridge_m': 8.2, 'color': '#4a5a50', 'gable': '#f2f1ee'}], 'gone': [(5, 9, 5, 8, 6.2, 6.6)], 'more': []},   # Nadrzeczna 100
    "244856035": {'wall': 4.95, 'parts': [{'kind': 'flat', 'ridge': 'parallel', 'rect_m': [0, 12.5, 0, 13.4], 'eave_m': 4.95, 'ridge_m': 5.0, 'on_walls': False}], 'gone': [(0, 14, 5, 8, 5, 8), (5, 8, -0.1, 0, 2.9, 3.0)], 'more': [{'rect_m': [0, 12.5, -0.03, 0], 'from_m': 0.3, 'to_m': 4.95, 'color': '#b27863', 'top': '#b27863', 'pattern': 'brick'}, {'shape': 'loft', 'axis': 't', 'rect_m': [4.5, 12.5, 0, 13.2], 'from_m': 4.9, 'to_m': 8.9, 'ends_m': [[0, 13.2, 4.9, 8.9], [0, 13.2, 4.9, 7.25]], 'color': '#b27863', 'top': '#b27863'}, {'shape': 'loft', 'axis': 't', 'rect_m': [4.3, 13.1, -0.6, 13.6], 'from_m': 7.12, 'to_m': 9.17, 'ends_m': [[-0.6, 13.6, 8.95, 9.17], [-0.6, 13.6, 7.12, 7.34]], 'color': '#a5a7aa', 'top': '#a5a7aa'}, {'shape': 'loft', 'axis': 't', 'rect_m': [0, 4.5, 0, 13.2], 'from_m': 4.9, 'to_m': 6.3, 'ends_m': [[0, 13.2, 4.9, 4.97], [0, 13.2, 4.9, 6.3]], 'color': '#b27863', 'top': '#b27863'}, {'shape': 'loft', 'axis': 't', 'rect_m': [-0.5, 4.5, -0.6, 13.6], 'from_m': 4.83, 'to_m': 6.54, 'ends_m': [[-0.6, 13.6, 4.83, 5.05], [-0.6, 13.6, 6.32, 6.54]], 'color': '#a5a7aa', 'top': '#a5a7aa'}]},   # Nadrzeczna 112
    "246795338": {'eave': 3.2, 'ridge': 6.2, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 7.7, 0, 5.2], 'eave_m': 3.2, 'ridge_m': 6.2}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [3.9, 7.7, 2.6, 8.8], 'eave_m': 3.1, 'ridge_m': 4.7}]},   # Nadrzeczna 121
    "246795318": {'eave': 8.0, 'ridge': 13.0, 'parts': [{'kind': 'hip', 'ridge': 'parallel', 'rect_m': [3.5, 11.4, 0.7, 7.7], 'eave_m': 10.4, 'ridge_m': 13.2, 'plan_m': [[3.5, 0.7], [11.4, 0.7], [11.4, 7.7], [3.5, 7.7]], 'from_m': 10.3, 'overhang_m': 0}, {'kind': 'hip', 'ridge': 'perpendicular', 'rect_m': [2.9, 8.6, 4, 12.7], 'eave_m': 10.4, 'ridge_m': 12.3, 'plan_m': [[2.9, 4], [8.6, 4], [8.6, 12.7], [2.9, 12.7]], 'from_m': 10.3, 'overhang_m': 0}], 'annexes': [{'rect_m': [-0.3, 2.1, 8, 13.6], 'height_m': 5.0}], 'more': [{'shape': 'loft', 'axis': 'y', 'rect_m': [2.4, 12.5, -0.3, 8.8], 'from_m': 7.9, 'to_m': 10.4, 'ends_m': [[2.4, 12.5, -0.3, 8.8], [3.5, 11.4, 0.7, 7.7]], 'color': '#4a484a', 'top': '#4a484a'}, {'shape': 'loft', 'axis': 'y', 'rect_m': [1.8, 9.6, 3, 13.7], 'from_m': 7.9, 'to_m': 10.4, 'ends_m': [[1.8, 9.6, 3, 13.7], [2.9, 8.6, 4, 12.7]], 'color': '#4a484a', 'top': '#4a484a'}, {'rect_m': [4.4, 7.2, -0.15, 4.0], 'from_m': 7.75, 'to_m': 10.2, 'color': '#ece4cd', 'top': '#ece4cd'}, {'rect_m': [3.9, 7.7, -0.65, 4.4], 'from_m': 10.2, 'to_m': 11.3, 'color': '#ece4cd', 'top': '#4a484a', 'shape': 'gable'}, {'rect_m': [5.03, 6.57, -0.21, -0.15], 'from_m': 8.03, 'to_m': 9.97, 'color': '#f1efe8', 'top': '#f1efe8'}, {'rect_m': [5.1, 6.5, -0.24, -0.15], 'from_m': 8.1, 'to_m': 9.9, 'color': '#4d5a62', 'top': '#4d5a62'}, {'rect_m': [8.4, 11.8, -0.35, 4.0], 'from_m': 7.75, 'to_m': 10.2, 'color': '#ece4cd', 'top': '#ece4cd'}, {'rect_m': [7.9, 12.3, -0.85, 4.4], 'from_m': 10.2, 'to_m': 11.3, 'color': '#ece4cd', 'top': '#4a484a', 'shape': 'gable'}, {'rect_m': [9.33, 10.87, -0.41, -0.35], 'from_m': 8.03, 'to_m': 9.97, 'color': '#f1efe8', 'top': '#f1efe8'}, {'rect_m': [9.4, 10.8, -0.44, -0.35], 'from_m': 8.1, 'to_m': 9.9, 'color': '#4d5a62', 'top': '#4d5a62'}], 'gone': [(5, 6.6, 0, 3, 8.5, 11.5), (9.3, 10.9, 0, 3, 8.5, 11.5)]},   # Nadrzeczna 141
    "244854910": {'eave': 8.4, 'ridge': 11.0, 'parts': [{'kind': 'hip', 'ridge': 'perpendicular', 'rect_m': [0, 6.65, 0, 17.5], 'eave_m': 8.4, 'ridge_m': 10.8}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 9.25, 1.37, 9.2], 'eave_m': 8.4, 'ridge_m': 11.0}]},   # Nadrzeczna 15
    "244854874": {'eave': 3.2, 'ridge': 6.6, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 9.3, 0, 7.5], 'eave_m': 3.2, 'ridge_m': 6.6}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [0.2, 9.1, 3.6, 11.4], 'eave_m': 3.2, 'ridge_m': 6.6}]},   # Nadrzeczna 32
    "246786559": {'eave': 3.9, 'ridge': 8.4, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 9.63, 1.6, 10.2], 'eave_m': 3.9, 'ridge_m': 8.4}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 9.63, 4.6, 10.3], 'eave_m': 7.0, 'ridge_m': 7.9}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 3.4, 9.0, 13.1], 'eave_m': 6.4, 'ridge_m': 6.9}]},   # Nadrzeczna 69
    "244854900": {'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 13.57, 0.2, 15.4], 'eave_m': 4.6, 'ridge_m': 9.4, 'on_walls': [[9.6, 13.6, 2.6, 12.0]]}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [4.0, 10.0, -0.25, 7.0], 'eave_m': 6.4, 'ridge_m': 7.9}], 'gone': [(4, 10, 1.5, 3, 3, 4.5)], 'more': [{'rect_m': [4.0, 10.0, -0.25, 4.5], 'from_m': 0, 'to_m': 6.4, 'color': '#c3d6c6', 'top': '#c3d6c6'}], 'wall': 4.6},   # Nadrzeczna 78
    "244854880": {'eave': 4.4, 'ridge': 9.2, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 9.3, 0, 8.8], 'eave_m': 4.4, 'ridge_m': 9.2}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 6.1, 4.2, 11.7], 'eave_m': 6.3, 'ridge_m': 7.0}]},   # Nadrzeczna 84
    "248213784": {'eave': 7.3, 'ridge': 8.5, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 5.2, 0, 11.9], 'eave_m': 7.3, 'ridge_m': 9.4}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [4.6, 9.2, 0, 11.9], 'eave_m': 7.3, 'ridge_m': 9.7}]},   # Raginisa 10
    "248212765": {'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 9.2, 0, 10.0], 'eave_m': 8.8, 'ridge_m': 10.5}], 'annexes': [{'rect_m': [9.2, 12.9, -0.3, 10.3], 'height_m': 5.5}], 'storeys': [{'sill_m': 3.65, 'height_m': 1.45, 'width_m': 1.6, 'bays_t_m': [5.0, 8.0]}, {'sill_m': 6.35, 'height_m': 1.45, 'width_m': 1.6, 'bays_t_m': [5.0, 8.0]}], 'gone': [(8.9, 14, -2, 0.5, 5.4, 14)]},   # Raginisa 21
    "247163047": {'eave': 8.8, 'ridge': 12.0, 'parts': [{'kind': 'hip', 'ridge': 'parallel', 'rect_m': [2.9, 12.5, 0, 9.2], 'eave_m': 8.9, 'ridge_m': 12.1}], 'annexes': [{'rect_m': [-0.3, 3.0, -0.3, 7.2], 'height_m': 2.4}, {'rect_m': [2.9, 12.8, 9.2, 13], 'height_m': 2.4}]},   # Stanisława Staszica 32
    "247163049": {'parts': [{'kind': 'hip', 'ridge': 'perpendicular', 'rect_m': [0, 8.8, 2.6, 10.9], 'eave_m': 7.8, 'ridge_m': 9.4}], 'chimneys': [{'t_m': 4.4, 'd_m': 6.2, 'top_m': 10.3}], 'more': [{'rect_m': [0.02, 8.78, 2.6, 2.75], 'from_m': 6.25, 'to_m': 7.8, 'color': '#c9c6bc', 'top': '#c9c6bc'}]},   # Staszica 40
    "247405251": {'parts': [{'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [0, 9.2, 0, 9.8], 'eave_m': 8.4, 'ridge_m': 11.4}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [5.6, 12.7, 1.6, 7.4], 'eave_m': 6.8, 'ridge_m': 8.4}]},   # Szpitalna 6a
    "245848015": {'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 20.3, 1.9, 27.0], 'eave_m': 12.0, 'ridge_m': 14.0, 'plan_m': [[0, 2.1], [13.8, 2.1], [16.6, 5.0], [18.1, 8.2], [18.5, 12.7], [0, 12.7]], 'from_m': 7.3, 'gable': '#6b4b3e', 'overhang_m': 0}], 'more': [{'shape': 'tent', 'rect_m': [-0.05, 14.6, -0.35, 2.15], 'plan_m': [[-0.05, -0.35], [14.6, 0.35], [13.8, 2.15], [-0.05, 2.15]], 'ridge_m': [[-0.05, 2.15], [13.8, 2.15]], 'from_m': 7.3, 'to_m': 12.2, 'color': '#6b4b3e', 'top': '#6b4b3e'}, {'shape': 'tent', 'rect_m': [13.8, 17.3, 0.35, 5.05], 'plan_m': [[14.6, 0.35], [17.3, 3.5], [16.6, 5.05], [13.8, 2.15]], 'ridge_m': [[13.8, 2.15], [16.6, 5.05]], 'from_m': 7.3, 'to_m': 12.2, 'color': '#6b4b3e', 'top': '#6b4b3e'}, {'shape': 'tent', 'rect_m': [16.6, 20.0, 3.5, 8.25], 'plan_m': [[17.3, 3.5], [20.0, 7.3], [18.1, 8.25], [16.6, 5.05]], 'ridge_m': [[16.6, 5.05], [18.1, 8.25]], 'from_m': 7.3, 'to_m': 12.2, 'color': '#6b4b3e', 'top': '#6b4b3e'}, {'shape': 'tent', 'rect_m': [18.1, 20.6, 7.3, 12.7], 'plan_m': [[20.0, 7.3], [20.6, 9.5], [20.1, 12.7], [18.5, 12.7], [18.1, 8.25]], 'ridge_m': [[18.1, 8.25], [18.5, 12.7]], 'from_m': 7.3, 'to_m': 12.2, 'color': '#6b4b3e', 'top': '#6b4b3e'}, {'rect_m': [6.0, 6.7, 0.73, 1.15], 'from_m': 9.3, 'to_m': 10.05, 'color': '#3f4a52', 'top': '#3f4a52'}, {'rect_m': [8.4, 9.1, 0.78, 1.2], 'from_m': 9.3, 'to_m': 10.05, 'color': '#3f4a52', 'top': '#3f4a52'}, {'rect_m': [10.8, 11.5, 0.84, 1.26], 'from_m': 9.3, 'to_m': 10.05, 'color': '#3f4a52', 'top': '#3f4a52'}, {'rect_m': [13.2, 13.9, 0.9, 1.32], 'from_m': 9.3, 'to_m': 10.05, 'color': '#3f4a52', 'top': '#3f4a52'}], 'gone': [(6, 14, 2, 2.7, 8.9, 9.1)]},   # Wojska Polskiego 40D
    "439567122": {'eave': 10.1, 'ridge': 12.0, 'parts': [{'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [-0.6, 7.0, 0, 10.2], 'eave_m': 10.2, 'ridge_m': 12.0}], 'annexes': [{'rect_m': [7.0, 10.6, -0.3, 8.4], 'height_m': 0}]},   # Wojska Polskiego 69
    "237779627": {'eave': 3.4, 'ridge': 6.1, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 10.8, 0, 6.4], 'eave_m': 3.4, 'ridge_m': 6.1}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 10.8, -2.6, 10.8], 'eave_m': 2.7, 'ridge_m': 4.7}], 'storeys': [{'sill_m': 1.3, 'height_m': 1.2, 'width_m': 1.15, 'bays_t_m': [1.35, 4.05, 9.44]}], 'levels_below': 2},   # Wybickiego
    "246273159": {'eave': 3.8, 'ridge': 5.6, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 9, 0, 5.7], 'eave_m': 3.8, 'ridge_m': 5.6}], 'storeys': [{'sill_m': 1.3, 'height_m': 1.2, 'width_m': 1.15, 'bays_t_m': [1.51, 7.55]}], 'levels_below': 2},   # Wybickiego
    "246273489": {'eave': 3.7, 'ridge': 8.2, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 11.9, 0, 10.6], 'eave_m': 3.7, 'ridge_m': 8.2}], 'storeys': [{'sill_m': 1.3, 'height_m': 1.2, 'width_m': 1.15, 'bays_t_m': [1.49, 4.48, 10.45]}], 'levels_below': 2},   # Wybickiego
    "250105385": {'eave': 3.9, 'ridge': 7.9, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 10.09, 1.49, 9.64], 'eave_m': 3.9, 'ridge_m': 7.9}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [5.19, 15.0, 9.0, 14.94], 'eave_m': 6.2, 'ridge_m': 7.9}]},   # Zygmuntowska 29
    "250105364": {'eave': 6.2, 'ridge': 9.2, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 15.0, 0, 10.1], 'eave_m': 6.2, 'ridge_m': 6.95}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 15.0, 5.0, 15.2], 'eave_m': 8.4, 'ridge_m': 9.25}], 'annexes': [{'rect_m': [15.02, 20.3, 4.9, 10.4], 'height_m': 0}], 'more': [{'rect_m': [0.02, 14.98, 5.0, 5.15], 'from_m': 6.15, 'to_m': 8.4, 'color': '#8f5a4b', 'top': '#8f5a4b'}]},   # Zygmuntowska 37
    "250105382": {'eave': 4.2, 'ridge': 7.6, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 12.0, 0, 7.9], 'eave_m': 4.2, 'ridge_m': 7.6}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [0, 7.0, 4.2, 13.0], 'eave_m': 5.9, 'ridge_m': 7.3}], 'annexes': [{'rect_m': [7.0, 10.1, 8.0, 16], 'height_m': 0}, {'rect_m': [-0.3, 7.0, 13.0, 16], 'height_m': 0}]},   # Zygmuntowska 55
    "250085198": {'eave': 4.0, 'ridge': 8.4, 'parts': [{'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [0, 10.5, 0, 6.7], 'eave_m': 4.0, 'ridge_m': 8.4}], 'storeys': [{'sill_m': 1.3, 'height_m': 1.2, 'width_m': 1.15, 'bays_t_m': [1.75, 8.74]}], 'levels_below': 2},   # Łazienna
    "250080267": {'parts': [{'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [0, 4.9, 0, 8.26], 'eave_m': 3.8, 'ridge_m': 5.5}, {'kind': 'gable', 'ridge': 'parallel', 'rect_m': [3.0, 9.05, 2.4, 6.7], 'eave_m': 3.4, 'ridge_m': 5.3}], 'annexes': [{'rect_m': [4.9, 9.4, -0.3, 2.4], 'height_m': 3.1}]},   # Łazienna 30
    "250081577": {'eave': 9.2, 'ridge': 11.3, 'parts': [{'kind': 'hip', 'ridge': 'perpendicular', 'rect_m': [0, 10.3, 0, 14.2], 'eave_m': 9.2, 'ridge_m': 11.3}], 'annexes': [{'rect_m': [3.2, 10.6, 14.2, 15.7], 'height_m': 3.0}]},   # Łazienna 58
    "252114470": {'parts': [0], 'storeys': [{'sill_m': 1.0, 'height_m': 0.6, 'width_m': 0.9, 'bays_t_m': [2.2, 7.4]}, {'sill_m': 3.4, 'height_m': 1.4, 'width_m': 1.7, 'bays_t_m': [2.2]}, {'sill_m': 6.3, 'height_m': 1.4, 'width_m': 1.7, 'bays_t_m': [2.2]}, {'sill_m': 2.98, 'height_m': 2.1, 'width_m': 1.0, 'bays_t_m': [6.0]}, {'sill_m': 5.88, 'height_m': 2.1, 'width_m': 1.0, 'bays_t_m': [6.0]}, {'sill_m': 3.4, 'height_m': 1.4, 'width_m': 1.3, 'bays_t_m': [7.7]}, {'sill_m': 6.3, 'height_m': 1.4, 'width_m': 1.3, 'bays_t_m': [7.7]}], 'front': {'doors': [], 'balconies': [{'t_m': 7.0, 'width_m': 4.0, 'level_m': 2.95, 'depth_m': 1.0}, {'t_m': 7.0, 'width_m': 4.0, 'level_m': 5.85, 'depth_m': 1.0}]}, 'gone': [(3.3, 7.2, -1.3, 0.2, 2.6, 7.6)]},   # Łąkowa 4
    "252115460": {'parts': [0], 'storeys': [{'sill_m': 2.2, 'height_m': 1.4, 'width_m': 1.9, 'bays_t_m': [2.3], 'surround': True}, {'sill_m': 5.2, 'height_m': 1.4, 'width_m': 1.9, 'bays_t_m': [2.3], 'surround': True}, {'sill_m': 2.2, 'height_m': 1.4, 'width_m': 1.2, 'bays_t_m': [8.2], 'surround': True}, {'sill_m': 4.95, 'height_m': 2.0, 'width_m': 1.0, 'bays_t_m': [6.2], 'surround': True}, {'sill_m': 5.2, 'height_m': 1.4, 'width_m': 1.4, 'bays_t_m': [7.8], 'surround': True}], 'front': {'balconies': [{'t_m': 6.95, 'width_m': 4.0, 'level_m': 4.8, 'depth_m': 1.0}]}, 'gone': [(5.2, 8.1, -0.1, 1.4, 3.4, 3.7)]},   # Łąkowa 5
    "247162216": {'eave': 3.3, 'ridge': 5.8, 'parts': [{'kind': 'gable', 'ridge': 'parallel', 'rect_m': [0, 8.4, 2.55, 9.65], 'eave_m': 3.3, 'ridge_m': 5.8, 'gable_windows': {'count': 1, 'width_m': 0.7, 'height_m': 0.8, 'sill_m': 3.8}}, {'kind': 'gable', 'ridge': 'perpendicular', 'rect_m': [4.2, 8.4, 6.0, 12.0], 'eave_m': 3.4, 'ridge_m': 4.9}], 'annexes': [{'rect_m': [3.8, 6.2, -0.3, 2.5], 'height_m': 2.95, 'color': '#d9c48c', 'top': '#96584b'}], 'gone': [(3, 5.5, -0.1, 0.1, 2.9, 3.2)], 'more': [{'rect_m': [3.95, 6.05, -0.36, -0.3], 'from_m': 0.95, 'to_m': 2.55, 'color': '#684837', 'top': '#684837'}, {'rect_m': [4.02, 4.64, -0.39, -0.3], 'from_m': 1.02, 'to_m': 1.7, 'color': '#59666c', 'top': '#59666c'}, {'rect_m': [4.02, 4.64, -0.39, -0.3], 'from_m': 1.8, 'to_m': 2.48, 'color': '#59666c', 'top': '#59666c'}, {'rect_m': [4.69, 5.31, -0.39, -0.3], 'from_m': 1.02, 'to_m': 1.7, 'color': '#59666c', 'top': '#59666c'}, {'rect_m': [4.69, 5.31, -0.39, -0.3], 'from_m': 1.8, 'to_m': 2.48, 'color': '#59666c', 'top': '#59666c'}, {'rect_m': [5.36, 5.98, -0.39, -0.3], 'from_m': 1.02, 'to_m': 1.7, 'color': '#59666c', 'top': '#59666c'}, {'rect_m': [5.36, 5.98, -0.39, -0.3], 'from_m': 1.8, 'to_m': 2.48, 'color': '#59666c', 'top': '#59666c'}], 'colors': {'wall': '#d9c48c', 'side': '#d9c48c', 'gable': '#d9c48c'}},   # Żywiczna 9
}


def _zones(params, eave):
    """Heights between which a row of windows lies, from the ground up."""
    found = [(s["sill_m"], s["sill_m"] + s["height_m"]) for s in params.get("storeys") or []]
    for b in params.get("blocks") or []:
        r, low, high = b.get("rect_m"), b.get("from_m"), b.get("to_m")
        if r and low is not None and high is not None and not b.get("shape") and .6 <= low and high <= eave and .35 <= high - low <= 2.6 and max(r[1] - r[0], r[3] - r[2]) >= .45 and min(r[1] - r[0], r[3] - r[2]) <= .2:
            found.append((low, high))
    rows = []
    for low, high in sorted(f for f in found if f[1] <= eave):
        if rows and low < rows[-1][1] + .02:
            rows[-1][1] = max(rows[-1][1], high)
        else:
            rows.append([low, high])
    return rows


def levels(params, e0, r0, e1, r1):
    """Old height -> new height: rows of windows move up or down whole, the walls between them take the difference; above the eave as in przymiar."""
    above = przymiar.scale(e0, r0, e1, r1)
    if r0 - e0 < 1.3 and r1 - e1 > 1.4 * (r0 - e0):   # the roof was drawn nearly flat: its cornice and attic go up with the eave and keep their thickness
        stretched = above
        above = lambda y: stretched(y) if y <= e0 or y > r0 + .6 else round(y + e1 - e0, 3)  # noqa: E731
    rows = _zones(params, e0)
    if not rows or any(high - low > 3.1 for low, high in rows):
        return above
    marks = [(0, 0)]
    for low, high in rows:
        shift = (e1 / e0 - 1) * (low + high) / 2
        marks += [(low, low + shift), (high, high + shift)]
    if marks[-1][0] < e0 - .02:
        marks.append((e0, e1))
    elif marks[-1][1] > e1:
        return above
    if any(b[1] - a[1] < .02 * (b[0] - a[0]) for a, b in zip(marks, marks[1:])):   # no room between the rows on the lower wall
        return above

    def f(y):
        if y <= 0 or y >= e0:
            return above(y)
        for (a, x), (b, z) in zip(marks, marks[1:]):
            if y <= b:
                return round(x + (y - a) * (z - x) / (b - a), 3)
        return above(y)
    return f


def reshape(model, eave=None, ridge=None, parts=(), annexes=None, front=None, storeys=None, gone=(), more=(), cornice=None, levels_below=None, wall=None, colors=None, chimneys=None):
    """A roof drawn anew by hand: with eave and ridge the front moves to the new heights as in apply(), then the parts replace the old ones.

    parts: descriptions of roof parts, or the number of an old part that stays; front, storeys: replacements after the move;
    gone: (t0, t1, d0, d1, low, high) take away the blocks whose middle lies inside: a dormer or a wing that is not there; more: blocks to add;
    levels_below: rows of windows of the unseen sides that start higher are dropped; wall: the top of the outer walls alone, nothing else moves."""
    params = model["params"]
    old = params["roof"]["parts"]
    if eave is not None:
        e0, r0 = old[0].get("eave_m", params["eave_m"]), old[0]["ridge_m"]
        params = model["params"] = przymiar.move(deepcopy(params), levels(params, e0, r0, eave, ridge), lambda r: r[1] > -1.3 and r[3] > -2.6 and r[1] - r[0] < 40)
        params["eave_m"] = eave
    if wall is not None:
        params["eave_m"] = wall
    look = {k: old[0][k] for k in ("color", "overhang_m") if k in old[0]}
    params["roof"]["parts"] = [params["roof"]["parts"][p] if isinstance(p, int) else {**look, "on_walls": True, **deepcopy(p)} for p in parts]
    for key, value in dict(annexes=annexes, storeys=storeys, cornice=cornice, chimneys=chimneys).items():
        if value is not None:
            params[key] = deepcopy(value)
    params["colors"].update(colors or {})
    params["front"].update(deepcopy(front or {}))
    quiet = params.get("quiet_sides") or {}
    if levels_below and quiet.get("levels"):
        quiet["levels"] = [row for row in quiet["levels"] if row["sill_m"] < levels_below]
    middle = lambda b: ((b["rect_m"][0] + b["rect_m"][1]) / 2, (b["rect_m"][2] + b["rect_m"][3]) / 2, (b["from_m"] + b["to_m"]) / 2)  # noqa: E731
    inside = lambda m, g: g[0] <= m[0] <= g[1] and g[2] <= m[1] <= g[3] and g[4] <= m[2] <= g[5]  # noqa: E731
    params["blocks"] = [b for b in params.get("blocks") or [] if not any(inside(middle(b), g) for g in gone)] + deepcopy(list(more))


def tuck(params):
    """Put the cornice under the roof: it stands 13 cm out of the wall, where a steep roof already lies lower than the eave, and its top showed above the tiles as a white line."""
    parts = [p for p in (params.get("roof") or {}).get("parts") or [] if p.get("ridge_m") and p.get("kind", "gable") != "flat" and p.get("eave_m", params["eave_m"]) <= params["eave_m"] + .3]
    drop = clear = 0
    for p in parts:
        r = p.get("rect_m")
        if not r:
            continue
        across = r[3] - r[2] if p.get("ridge", "parallel") == "parallel" else r[1] - r[0]
        slope = (p["ridge_m"] - p.get("eave_m", params["eave_m"])) / (across / 2)
        drop, clear = max(drop, .13 * slope), max(clear, .04 * (1 + slope * slope) ** .5)   # 4 cm across the tiles: 2 cm straight down still drew a dashed line from afar
    if drop > .02:
        params["cornice"] = {**(params.get("cornice") or {}), "under_m": round(drop + clear, 3)}


def part_gables(params):
    """A front gable of the terrace stops at the line between two houses instead of running into its neighbour's, and the low wall behind it goes back under the main roof."""
    params["roof"]["parts"][1]["overhang_m"] = .05
    eave = params["roof"]["parts"][0]["rect_m"][2]
    for b in params["blocks"]:
        r = b["rect_m"]
        if not b.get("shape") and r[1] - r[0] > 3 and abs(r[3] - r[2] - .1) < .02 and 2.5 < r[2] < 3.5 and b["from_m"] > 7:
            b["rect_m"] = [r[0] + .05, r[1] - .05, round(eave - .02, 3), round(eave + .08, 3)]


def apply(models, houses=None, shapes=None):
    """Give the listed houses their measured heights and hand-drawn roofs; returns how many."""
    houses, shapes = HOUSES if houses is None else houses, SHAPES if shapes is None else shapes
    done = przymiar.apply(models, houses, levels)
    for model in models:
        code = model["target"].rsplit("-", 1)[-1]
        if model["recipe"] != "town_house":
            continue
        if code in shapes:
            reshape(model, **shapes[code])
            model["evidence"] = f"{model['evidence']} The parts of the roof were drawn after the surface model and Street View."
            done += 1
        for n, over in OVERHANGS.get(code, {}).items():
            model["params"]["roof"]["parts"][n]["overhang_m"] = over
        if code in TERRACE:
            part_gables(model["params"])
        if code in TERRACE or code in houses or code in shapes or code in przymiar.HOUSES or code in CORNICES:
            tuck(model["params"])
        for (paint, shape), change in FLICKER.get(code, {}).items():
            for b in model["params"]["blocks"]:
                if b["color"] == paint and b.get("shape") == shape:
                    b.update(deepcopy(change), rect_m=[*b["rect_m"][:2], *(change.get("rect_m") or b["rect_m"][2:])])
        if code in WINDOWS:
            side, was, now = WINDOWS[code]
            for window in model["params"]["facades"][side]["openings"]:
                if window["at_m"] == was:
                    window["at_m"] = now
        if code in CORNICES:   # the wall under a side roof ended above its eave
            for b in model["params"]["blocks"]:
                if b.get("shape") is None and b["from_m"] == 0 and b["to_m"] == 5.15:
                    b["to_m"] = 5.0
    return done
