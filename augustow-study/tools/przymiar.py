"""The roofs of round 58 once more, against the measured heights: how high the eave and the ridge really lie.

po_obrysie.py drew the roofs in to their outlines but kept the heights the fronts had been judged at. Here every listed house takes the eave and the ridge that
fit the GUGiK surface model best over its own outline (a plane fitted from the wall to the ridge). Everything drawn on the house, windows, bands, balconies,
dormers, moves with them in proportion: what stood at the eave stands at the eave. Fences and plants stay.

HOUSES: way -> (part of the roof, kind or None for as drawn, eave, ridge, None or the depths of the main body and what stands out of it as in po_obrysie.DEEP)."""
from copy import deepcopy

import po_obrysie

HOUSES = {
    "245272575": (0, "hip perpendicular", 8.0, 13.3, None),   # 1 Pułku Ułanów Krechowieckich 11: was 8.0, 9.9
    "245162689": (0, None, 4.4, 7.1, None),   # 3 Maja 24: was 4.8, 7.8
    "245163299": (0, None, 8.3, 11.2, None),   # 3 Maja 54: was 7.6, 11.0
    "245772040": (0, "hip perpendicular", 10.6, 14.2, None),   # Hoża 7: was 10.2, 14.0
    "440236311": (1, None, 2.2, 3.4, None),   # Jasna: was 3.0, 5.3
    "440236918": (0, None, 3.5, 5.9, None),   # Jasna: was 3.0, 5.6
    "440237383": (0, None, 9.4, 11.4, (1.7, 11.48, 0, 8.8, [('low', [4.44, 8.8, 0, 1.7], 5.6), ('low', [2.27, 8.8, 11.48, 14.9], 8.3)])),   # Jasna: was 9.4, 10.6
    "440237615": (0, "gable parallel", 3.0, 6.0, (2.54, 8.64, 0, 8.2, [('high', [2.55, 8.2, 0, 2.54], 2.6), ('high', [4.13, 8.2, 8.64, 10.8], 2.6)])),   # Jasna: was 3.0, 5.3
    "440237622": (0, "half_hip parallel", 3.3, 6.9, None),   # Jasna: was 3.3, 6.7
    "244830642": (0, None, 8.5, 10.6, None),   # Kamienica z wieżyczkami, Rynek Zygmunta Augusta 40: was 8.2, 10.6
    "247403336": (0, None, 6.7, 10.7, None),   # Kasztanowa: was 6.0, 10.4
    "247402138": (0, None, 4.0, 8.5, (2.4, 11.4, 0, 8.3, [('high', [3.69, 8.25, 0, 2.4], 3.5), ('high', [3.7, 8.25, 11.4, 13.7], 3.5)])),   # Kasztanowa 1: was 3.6, 7.2
    "440039932": (0, "hip perpendicular", 7.5, 9.5, None),   # Klubowa 3: was 7.5, 8.8
    "440039946": (0, "hip parallel", 8.1, 9.7, None),   # Klubowa 6: was 7.0, 8.9
    "1135268084": (0, "hip parallel", 6.8, 9.7, (0, 12.57, 0, 8.7, [('high', [3.79, 8.66, 12.57, 15.1], 7.3)])),   # Kopernika 12: was 6.3, 8.5
    "250088276": (0, "hip parallel", 8.7, 11.6, (0, 9.88, 0, 9.3, [('high', [0, 3.36, 9.88, 12.9], 7.9)])),   # Kościuszki 10: was 6.9, 7.7
    "250088279": (0, "hip parallel", 7.6, 9.6, None),   # Kościuszki 14: was 7.6, 9.3
    "250091706": (0, None, 8.9, 11.1, (0, 8.89, 0, 8.4, [('low', [1.39, 8.27, 8.89, 12.9], 5.1)])),   # Kościuszki 15: was 8.9, 9.7
    "250088278": (0, None, 2.9, 6.3, None),   # Kościuszki 16: was 2.9, 6.6
    "250091688": (0, None, 8.4, 10.2, (0, 8.46, 0, 8.9, [('high', [2.28, 8.88, 8.46, 12.0], 7.8)])),   # Kościuszki 19: was 7.7, 8.6
    "250091727": (0, None, 8.4, 10.2, (0, 8.48, 0, 8.9, [('high', [0.0, 6.35, 8.48, 12.1], 7.8)])),   # Kościuszki 21: was 7.7, 8.6
    "250091707": (0, None, 7.0, 9.8, (0, 11.56, 0, 9.2, [])),   # Kościuszki 22: was 7.6, 8.4
    "250091726": (0, None, 5.7, 8.2, None),   # Kościuszki 25: was 6.6, 7.4
    "250091693": (0, None, 8.4, 10.8, None),   # Kościuszki 28: was 8.9, 9.7
    "250091713": (0, "hip perpendicular", 7.8, 9.5, None),   # Kościuszki 31a: was 6.8, 8.0
    "250091718": (0, None, 3.7, 6.7, None),   # Kościuszki 32: was 3.0, 6.1
    "250091686": (0, None, 9.7, 11.9, None),   # Kościuszki 36: was 8.9, 9.7
    "250091724": (0, "hip parallel", 8.9, 10.9, None),   # Kościuszki 39: was 8.9, 9.7
    "250091687": (0, "hip parallel", 8.9, 11.8, None),   # Kościuszki 41: was 8.9, 9.7
    "250091711": (0, None, 8.9, 10.6, None),   # Kościuszki 42: was 8.9, 9.7
    "250091714": (0, "hip perpendicular", 8.9, 10.6, None),   # Kościuszki 43: was 8.9, 9.7
    "250091690": (0, None, 8.9, 10.6, None),   # Kościuszki 44: was 8.9, 9.7
    "250091697": (0, None, 8.9, 10.7, None),   # Kościuszki 45: was 8.9, 9.7
    "250091722": (0, None, 8.9, 10.5, None),   # Kościuszki 46: was 8.9, 9.7
    "250091710": (0, None, 8.9, 10.5, (0, 9.05, 0, 7.5, [('high', [2.12, 7.49, 9.05, 14.1], 8.1)])),   # Kościuszki 48: was 8.9, 9.7
    "250091720": (0, None, 8.9, 10.5, (0, 10.01, 0, 8.0, [('high', [0.01, 5.11, 10.01, 14.0], 8.4)])),   # Kościuszki 50: was 8.9, 9.7
    "250091721": (0, "gable perpendicular", 10.4, 11.4, (0, 10.08, 0, 8.3, [('low', [2.15, 8.3, 10.08, 14.1], 7.7)])),   # Kościuszki 52: was 7.4, 10.4
    "250081574": (0, None, 8.9, 11.9, (1.36, 12.56, 0, 6.5, [])),   # Kwaśna 14: was 8.9, 9.7
    "250081587": (0, None, 8.9, 11.9, None),   # Kwaśna 16: was 8.9, 9.7
    "250081590": (0, None, 4.2, 8.3, None),   # Kwaśna 4: was 3.6, 7.2
    "250100620": (0, "gable parallel", 3.4, 8.5, (0, 11.72, 0, 11.1, [('high', [3.41, 6.72, 11.72, 13.6], 3.2)])),   # Kwaśna 41: was 3.4, 7.6
    "250099900": (0, None, 4.3, 8.2, None),   # Kwaśna 48: was 3.0, 7.2
    "250099901": (0, None, 4.3, 8.2, None),   # Kwaśna 50: was 3.0, 7.2
    "250081589": (0, None, 6.8, 10.5, (2.13, 12.09, 0, 10.1, [('low', [3.63, 6.59, 0, 2.13], 3.9), ('high', [0.25, 6.59, 12.09, 13.5], 6.8)])),   # Kwaśna 8: was 6.4, 8.7
    "252118559": (0, None, 9.2, 12.0, None),   # Malinowa 10: was 8.8, 11.7
    "252118568": (0, None, 8.8, 11.2, None),   # Malinowa 18: was 8.8, 11.7
    "252118564": (0, None, 8.8, 11.2, None),   # Malinowa 20: was 8.8, 11.7
    "252118574": (0, None, 8.8, 11.4, None),   # Malinowa 24: was 8.8, 11.7
    "252118569": (0, None, 8.8, 11.4, None),   # Malinowa 26: was 8.8, 11.7
    "252118572": (0, None, 8.8, 11.3, None),   # Malinowa 32: was 8.8, 11.7
    "252118570": (0, None, 8.8, 11.3, None),   # Malinowa 34a: was 8.8, 11.7
    "252118566": (0, None, 9.2, 12.0, None),   # Malinowa 8: was 8.8, 11.7
    "247399583": (0, "hip parallel", 8.4, 9.7, (0, 7.5, 0, 10.0, [('low', [1.94, 10.0, 7.5, 12.8], 7.3)])),   # Marii Konopnickiej 3a: was 8.4, 9.2
    "245475059": (0, None, 3.6, 7.1, (0, 8.82, 0, 14.8, [('high', [3.45, 14.76, 8.82, 12.2], 3.3)])),   # Mostowa 20: was 3.9, 8.3
    "246795849": (0, None, 7.6, 9.4, None),   # Nad Nettą 14: was 8.3, 9.3
    "246795339": (0, "half_hip parallel", 2.9, 6.7, None),   # Nadrzeczna 107: was 2.9, 6.2
    "244850495": (0, None, 3.9, 8.1, (2.19, 11.6, 0, 13.2, [('high', [0.0, 10.88, 0, 2.19], 3.4)])),   # Nadrzeczna 11: was 3.4, 7.6
    "244856016": (0, None, 8.3, 10.4, (0, 10.64, 0, 9.3, [])),   # Nadrzeczna 122: was 7.0, 8.2
    "244856011": (0, "hip perpendicular", 8.2, 10.1, (0, 9.67, 0, 10.9, [('low', [0.0, 10.88, 9.67, 14.3], 4.4)])),   # Nadrzeczna 130: was 7.0, 8.2
    "244856036": (0, None, 8.6, 10.6, None),   # Nadrzeczna 132: was 8.6, 10.0
    "246795334": (0, None, 3.0, 7.5, None),   # Nadrzeczna 138: was 3.0, 7.0
    "246795311": (0, None, 6.2, 8.0, (1.83, 10.47, 0, 14.0, [('high', [3.45, 6.73, 0, 1.83], 6.0), ('high', [0.08, 13.97, 10.47, 13.2], 6.9)])),   # Nadrzeczna 139: was 6.2, 7.6
    "246795332": (0, None, 9.3, 10.8, (1.5, 9.06, 0, 9.0, [('high', [4.82, 8.99, 0, 1.5], 9.3), ('high', [0.01, 8.99, 9.06, 12.8], 8.5)])),   # Nadrzeczna 142: was 7.4, 8.4
    "245481817": (0, None, 8.4, 10.0, None),   # Nadrzeczna 17: was 7.0, 8.6
    "244854919": (0, "half_hip parallel", 3.1, 7.8, None),   # Nadrzeczna 29: was 3.1, 7.2
    "246780851": (0, None, 5.6, 6.2, (4.27, 18.41, 0, 9.4, [('high', [3.49, 8.78, 0, 4.27], 5.3)])),   # Nadrzeczna 41: was 5.6, 6.8
    "244854922": (0, "half_hip parallel", 3.8, 7.2, None),   # Nadrzeczna 47: was 3.3, 6.8
    "244854898": (0, "gable parallel", 6.0, 8.3, None),   # Nadrzeczna 49: was 6.0, 7.8
    "244854892": (0, None, 8.3, 9.9, (1.18, 9.37, 0, 9.2, [('high', [5.08, 9.15, 0, 1.18], 8.2), ('low', [2.62, 9.15, 9.37, 11.8], 4.5)])),   # Nadrzeczna 51: was 6.6, 7.6
    "246786562": (0, None, 8.3, 10.4, (0, 8.61, 0, 9.1, [('low', [2.33, 9.06, 8.61, 12.2], 7.1)])),   # Nadrzeczna 59: was 7.2, 8.6
    "244854882": (0, None, 2.2, 4.6, None),   # Nadrzeczna 62: was 2.7, 4.6
    "246786558": (0, None, 3.3, 8.2, None),   # Nadrzeczna 67: was 3.6, 7.8
    "244854876": (0, None, 8.1, 12.1, (0, 13.75, 0, 9.4, [])),   # Nadrzeczna 70: was 6.4, 10.1
    "244854900": (0, None, 5.2, 9.5, None),   # Nadrzeczna 78: was 4.0, 8.0
    "246793166": (0, None, 5.4, 6.1, (8.83, 22.33, 0, 10.7, [('high', [0.29, 10.44, 0, 8.83], 7.0)])),   # Nadrzeczna 88: was 5.4, 7.5
    "246795341": (0, None, 9.5, 11.7, (0, 12.6, 0, 9.3, [('low', [0.0, 5.34, 12.6, 16.7], 2.9)])),   # Nadrzeczna 98: was 7.4, 8.8
    "247404174": (0, "gable parallel", 6.9, 9.1, (0, 9.12, 0, 9.0, [('high', [0.42, 5.85, 9.12, 14.3], 6.2)])),   # Partyzantów 34: was 6.9, 7.9
    "247403645": (0, None, 8.5, 10.8, (0, 8.17, 0, 8.4, [('high', [0.0, 5.76, 8.17, 11.9], 7.6)])),   # Partyzantów 6a: was 7.3, 9.0
    "247405250": (0, None, 7.5, 9.3, (0, 8.39, 0, 8.7, [('low', [2.54, 8.7, 8.39, 12.2], 3.6)])),   # Partyzantów 7: was 6.8, 8.4
    "247401198": (0, None, 8.2, 9.9, (0, 9.11, 0, 9.7, [('low', [2.96, 9.67, 9.11, 12.1], 7.0)])),   # Portowa 34: was 6.2, 8.0
    "247401196": (0, None, 7.8, 9.6, (2.96, 11.52, 0, 10.0, [('high', [0.0, 6.66, 0, 2.96], 6.9)])),   # Portowa 4: was 5.8, 8.8
    "247401206": (0, "hip perpendicular", 8.4, 10.4, None),   # Portowa 40: was 6.0, 8.4
    "247401273": (0, "hip perpendicular", 8.7, 10.8, None),   # Portowa 44: was 7.6, 9.6
    "247401263": (0, "hip perpendicular", 8.5, 10.9, (0, 9.45, 0, 10.0, [('low', [2.46, 9.97, 9.45, 13.6], 4.7)])),   # Portowa 50: was 6.3, 8.0
    "247401272": (0, "hip perpendicular", 8.0, 10.1, (0, 10.1, 0, 11.1, [('high', [0.01, 8.1, 10.1, 14.6], 8.5)])),   # Portowa 52: was 6.4, 7.4
    "247401275": (0, None, 8.6, 10.6, (0, 9.01, 0, 11.6, [('high', [0.01, 8.28, 9.01, 12.6], 7.8)])),   # Portowa 54: was 6.6, 7.8
    "247401274": (0, "hip parallel", 8.4, 9.7, (0, 10.06, 0, 11.5, [('low', [1.53, 11.49, 10.06, 13.4], 7.2)])),   # Portowa 56: was 6.8, 9.4
    "248212758": (0, None, 8.5, 10.5, None),   # Raginisa 1: was 8.9, 9.7
    "248212761": (0, None, 7.5, 10.6, None),   # Raginisa 11: was 8.9, 9.7
    "248213774": (0, None, 7.5, 9.9, None),   # Raginisa 12: was 8.9, 9.7
    "248212763": (0, None, 8.5, 10.9, None),   # Raginisa 13: was 8.9, 9.7
    "248213776": (0, None, 8.7, 10.4, None),   # Raginisa 14: was 8.9, 9.7
    "248212767": (0, None, 8.5, 10.9, None),   # Raginisa 15: was 8.9, 9.7
    "248213775": (0, None, 8.7, 10.4, None),   # Raginisa 16: was 8.9, 9.7
    "248213790": (0, None, 9.1, 10.9, (0, 9.06, 0, 8.0, [('low', [0.01, 5.43, 9.06, 12.6], 5.0)])),   # Raginisa 2: was 8.9, 9.7
    "248212765": (0, None, 8.9, 10.3, None),   # Raginisa 21: was 8.9, 9.7
    "248213773": (0, None, 6.5, 9.7, None),   # Raginisa 22: was 5.6, 9.0
    "248213782": (0, None, 9.1, 10.9, (0, 9.07, 0, 8.0, [('low', [2.58, 8.0, 9.07, 12.6], 7.6)])),   # Raginisa 4: was 8.9, 9.7
    "248212759": (0, None, 8.3, 10.8, (0, 15.0, 0, 9.8, [])),   # Raginisa 5: was 8.9, 9.7
    "248212760": (0, None, 8.3, 10.8, (0, 9.86, 0, 9.5, [('low', [0.08, 6.76, 9.86, 15.0], 5.0)])),   # Raginisa 7: was 8.9, 9.7
    "248212764": (0, None, 7.5, 10.6, None),   # Raginisa 9: was 8.9, 9.7
    "439609772": (0, None, 3.6, 7.4, None),   # Rajgrodzka 87: was 3.0, 6.0
    "440039735": (0, None, 3.6, 8.6, None),   # Robotnicza: was 3.6, 8.9
    "245948028": (0, "hip perpendicular", 8.3, 12.0, None),   # Rybacka 18A: was 7.6, 10.8
    "247162936": (0, None, 8.6, 10.7, (1.98, 11.3, 0, 12.8, [('low', [4.16, 12.74, 0, 1.98], 4.3), ('high', [4.8, 9.38, 11.3, 12.5], 7.7)])),   # Stanisława Staszica 10: was 8.6, 9.3
    "247162946": (0, None, 8.4, 11.1, (0, 9.2, 0, 10.3, [('high', [3.5, 10.3, 9.2, 13.1], 7.8)])),   # Stanisława Staszica 22: was 8.4, 9.9
    "247162941": (0, "hip perpendicular", 8.7, 11.4, None),   # Stanisława Staszica 24: was 8.7, 9.6
    "247163052": (0, None, 8.1, 10.5, (2.38, 11.69, 0, 9.3, [('low', [3.34, 9.28, 0, 2.38], 4.2), ('low', [2.32, 9.28, 11.69, 15.1], 4.4)])),   # Staszica 42: was 6.6, 9.0
    "247162938": (1, None, 3.8, 4.2, None),   # Staszica 7: was 3.0, 4.4
    "247405251": (0, None, 8.5, 11.4, None),   # Szpitalna 6a: was 5.9, 10.2
    "439609687": (0, None, 7.6, 9.3, None),   # Słoneczna: was 6.8, 9.2
    "440042804": (0, "hip perpendicular", 7.8, 9.5, None),   # Tartaczna 10: was 8.1, 8.7
    "440042800": (0, "hip perpendicular", 8.3, 10.8, (2.77, 12.6, 0, 8.9, [('high', [1.86, 8.9, 0, 2.77], 8.0)])),   # Tartaczna 12a: was 7.5, 9.6
    "440039919": (0, "hip perpendicular", 6.5, 6.8, (0, 9.41, 0, 9.0, [('high', [0.0, 5.92, 9.41, 12.7], 6.0)])),   # Tartaczna 15: was 5.9, 6.9
    "440042797": (0, None, 7.0, 10.2, None),   # Tartaczna 30a: was 7.0, 9.8
    "440039927": (0, "hip parallel", 7.1, 9.0, (1.32, 9.37, 0, 9.0, [('low', [4.47, 9.0, 0, 1.32], 3.5), ('low', [0.0, 6.12, 9.37, 11.3], 3.8)])),   # Tartaczna 7: was 7.1, 8.4
    "252113649": (0, "hip perpendicular", 8.8, 11.8, (0, 7.04, 0, 9.2, [('low', [0, 6.1, 7.04, 12.0], 7.5)])),   # Wiejska 23: was 8.0, 10.3
    "439610258": (0, "hip perpendicular", 9.3, 11.3, None),   # Wiśniowej i al. Jana Pawła II: was 9.3, 11.0
    "439564869": (0, None, 3.0, 3.6, None),   # Wojska Polskiego 54C: was 3.0, 4.0
    "439564887": (0, None, 4.2, 8.2, None),   # Wojska Polskiego 55: was 3.6, 7.1
    "439567028": (0, "hip perpendicular", 7.8, 9.9, (1.44, 10.0, 0, 9.5, [('high', [4.8, 9.43, 0, 1.44], 7.6), ('high', [1.32, 6.14, 10.0, 11.6], 7.5)])),   # Wojska Polskiego 55B: was 6.4, 8.7
    "439567046": (0, "hip perpendicular", 7.5, 9.5, (1.81, 10.17, 0, 9.6, [('low', [6.02, 8.93, 0, 1.81], 3.7), ('high', [2.17, 5.69, 10.17, 11.6], 7.4)])),   # Wojska Polskiego 65C: was 5.7, 8.3
    "439567158": (0, "hip perpendicular", 7.5, 9.6, (2.21, 10.81, 0, 9.2, [('low', [5.29, 9.15, 0, 2.21], 3.9), ('high', [3.87, 9.15, 10.81, 13.3], 6.8)])),   # Wojska Polskiego 65b: was 5.9, 8.4
    "439567157": (0, "hip perpendicular", 8.4, 10.4, (1.22, 9.15, 0, 8.9, [('low', [0.03, 3.92, 0, 1.22], 4.3), ('low', [0.03, 6.56, 9.15, 11.7], 4.5)])),   # Wojska Polskiego 67: was 6.9, 9.2
    "246273162": (0, None, 6.3, 8.0, None),   # Wybickiego 17: was 6.3, 7.2
    "237779771": (0, "half_hip parallel", 3.5, 7.6, (0, 8.53, 0, 13.9, [('high', [4.99, 13.86, 8.53, 11.9], 2.7)])),   # Wybickiego 26: was 3.0, 7.0
    "245272595": (0, None, 8.5, 10.3, None),   # Zacisze 3: was 8.5, 9.4
    "247406578": (0, "gable parallel", 3.8, 7.6, (2.2, 10.35, 0, 7.2, [('high', [4.56, 7.17, 0, 2.2], 3.4), ('high', [5.11, 7.17, 10.35, 13.2], 6.0)])),   # Zacisze 8a: was 2.6, 6.1
    "247409700": (0, "gable parallel", 6.8, 8.4, None),   # Zarzecze 13: was 6.8, 7.9
    "247409679": (0, None, 6.9, 8.9, (0, 14.3, 0, 9.3, [('low', [2.55, 9.04, 14.3, 17.7], 2.9)])),   # Zarzecze 19: was 7.6, 8.6
    "247409687": (0, None, 5.0, 8.8, None),   # Zarzecze 27a: was 4.4, 8.7
    "439609685": (0, None, 3.0, 8.0, (0, 10.03, 0, 10.4, [('high', [0.05, 2.96, 10.03, 12.1], 3.1)])),   # Zygmuntowska 22A: was 3.6, 7.8
    "250115279": (0, None, 2.4, 6.9, None),   # Zygmuntowska 40: was 3.3, 7.0
    "439567143": (0, "hip perpendicular", 8.2, 9.7, None),   # Łanowa 1: was 8.2, 9.6
    "439567147": (0, None, 8.1, 10.3, (1.36, 9.11, 0, 9.0, [('high', [0.0, 4.63, 0, 1.36], 7.6), ('high', [0.0, 4.66, 9.11, 12.5], 7.6)])),   # Łanowa 4: was 7.0, 10.0
    "439567152": (0, None, 8.4, 11.0, (1.27, 9.17, 0, 8.9, [('high', [4.46, 8.9, 0, 1.27], 7.7), ('low', [3.11, 8.9, 9.17, 11.8], 4.7)])),   # Łanowa 5: was 6.6, 10.2
    "439567167": (0, None, 8.1, 10.3, (1.37, 9.03, 0, 9.1, [('low', [0.1, 5.1, 0, 1.37], 4.6), ('high', [0.1, 5.1, 9.03, 12.3], 7.5)])),   # Łanowa 6: was 6.8, 9.6
    "250080282": (0, None, 8.9, 10.9, None),   # Łazienna 10: was 8.9, 9.7
    "250080260": (0, None, 8.9, 10.9, None),   # Łazienna 12: was 8.9, 9.7
    "250080512": (0, None, 9.3, 11.5, (0, 9.85, 0, 9.2, [('low', [0.0, 4.97, 9.85, 14.0], 5.7)])),   # Łazienna 13: was 8.9, 9.7
    "250080275": (0, None, 8.8, 12.1, None),   # Łazienna 14: was 8.9, 9.7
    "250080509": (0, None, 9.1, 11.0, (0, 9.01, 0, 9.3, [('high', [3.59, 9.26, 9.01, 13.0], 8.8)])),   # Łazienna 15: was 8.9, 9.7
    "250080262": (0, None, 8.8, 12.1, None),   # Łazienna 16: was 8.9, 9.7
    "250080508": (0, None, 9.1, 11.0, None),   # Łazienna 17: was 8.9, 9.7
    "250080256": (0, None, 9.5, 11.5, None),   # Łazienna 18: was 8.9, 9.7
    "250080513": (0, None, 8.4, 10.3, None),   # Łazienna 19: was 8.9, 9.7
    "250080279": (0, None, 9.5, 11.5, None),   # Łazienna 20: was 8.9, 9.7
    "250080510": (0, None, 8.4, 10.3, None),   # Łazienna 21: was 8.9, 9.7
    "250080281": (0, None, 9.5, 11.6, (0, 10.03, 0, 9.9, [('high', [4.49, 9.9, 10.03, 14.0], 8.7)])),   # Łazienna 24: was 8.9, 9.7
    "250080278": (0, None, 9.5, 11.8, None),   # Łazienna 26: was 8.9, 9.7
    "250080251": (0, None, 9.5, 11.8, (0, 9.4, 0, 10.1, [('high', [3.75, 10.06, 9.4, 13.0], 9.2)])),   # Łazienna 28: was 8.4, 9.2
    "250081586": (0, None, 8.9, 10.6, None),   # Łazienna 29: was 8.9, 9.7
    "250081605": (0, None, 8.9, 10.6, None),   # Łazienna 31: was 8.9, 9.7
    "250081572": (0, "hip perpendicular", 9.7, 11.7, None),   # Łazienna 33: was 8.9, 9.7
    "250081597": (0, None, 9.4, 11.4, (0, 9.06, 0, 7.9, [('low', [0.02, 6.58, 9.06, 13.3], 5.4)])),   # Łazienna 34: was 8.9, 9.7
    "250081578": (0, "hip parallel", 9.6, 12.1, None),   # Łazienna 35: was 8.9, 9.7
    "250081569": (0, None, 9.4, 11.4, (2.12, 11.18, 0, 8.4, [('high', [0, 8.34, 0, 2.12], 9.0), ('low', [0, 6.75, 11.18, 15.0], 5.4)])),   # Łazienna 36: was 8.9, 9.7
    "250081576": (0, None, 8.9, 10.3, None),   # Łazienna 37: was 8.9, 9.7
    "250081601": (0, None, 8.9, 10.9, (0, 8.94, 0, 8.3, [('low', [0.08, 5.73, 8.94, 12.9], 2.4)])),   # Łazienna 38: was 8.9, 9.7
    "250081581": (0, "hip perpendicular", 8.9, 12.0, None),   # Łazienna 39: was 8.9, 9.7
    "250081570": (0, None, 8.9, 10.9, (0, 8.95, 0, 8.2, [('low', [2.54, 8.17, 8.95, 12.9], 5.4)])),   # Łazienna 40: was 8.9, 9.7
    "250081603": (0, None, 8.9, 10.7, None),   # Łazienna 41: was 8.9, 9.7
    "250081573": (0, None, 8.9, 10.4, (0, 8.6, 0, 8.6, [('low', [3.05, 8.6, 8.6, 12.8], 4.6)])),   # Łazienna 42: was 8.9, 9.7
    "250085196": (0, "hip perpendicular", 8.9, 11.2, None),   # Łazienna 43: was 8.9, 9.7
    "250081602": (0, None, 8.9, 10.4, None),   # Łazienna 44: was 8.9, 9.7
    "250085193": (0, "hip perpendicular", 9.5, 12.2, None),   # Łazienna 45: was 8.9, 9.7
    "250085199": (0, None, 8.9, 10.9, None),   # Łazienna 47: was 8.9, 9.7
    "250081599": (0, None, 8.9, 12.5, None),   # Łazienna 48: was 8.9, 9.8
    "250085203": (0, None, 8.9, 10.9, None),   # Łazienna 49: was 8.9, 9.7
    "250081593": (0, None, 8.3, 11.9, (0, 14.58, 0, 9.8, [])),   # Łazienna 50: was 8.9, 9.7
    "250085201": (0, None, 8.9, 10.7, None),   # Łazienna 51: was 8.9, 9.7
    "250085200": (0, None, 8.9, 10.7, None),   # Łazienna 53: was 8.9, 9.7
    "250081600": (0, None, 9.6, 12.0, None),   # Łazienna 54: was 8.9, 9.7
    "250085197": (0, None, 8.3, 9.9, None),   # Łazienna 55: was 8.3, 9.1
    "250085191": (0, None, 8.3, 9.9, (1.41, 10.6, 0, 9.1, [('low', [0.0, 4.41, 0, 1.41], 5.1)])),   # Łazienna 57: was 8.3, 9.1
    "250085202": (0, None, 8.9, 11.1, None),   # Łazienna 59: was 8.9, 9.7
    "250086543": (0, None, 8.9, 10.9, None),   # Łazienna 62: was 8.9, 9.7
    "250086555": (0, None, 8.9, 10.9, None),   # Łazienna 64: was 8.9, 9.7
    "250086556": (0, None, 8.8, 11.0, None),   # Łazienna 66: was 8.0, 8.8
    "250080272": (0, None, 8.1, 10.1, (0, 10.42, 0, 7.7, [('high', [1.53, 6.22, 10.42, 13.4], 7.9)])),   # Łazienna 7: was 8.9, 9.7
    "250086554": (0, None, 9.5, 11.3, None),   # Łazienna 70: was 8.9, 9.7
    "250086549": (0, None, 9.5, 11.3, (3.83, 13.03, 0, 8.1, [('high', [3.37, 8.06, 0, 3.83], 9.0), ('low', [0.96, 8.06, 13.03, 17.8], 3.1)])),   # Łazienna 72: was 8.9, 9.7
    "250086548": (0, None, 9.0, 11.2, None),   # Łazienna 74: was 8.9, 9.7
    "250086546": (0, None, 9.0, 11.2, None),   # Łazienna 76: was 8.6, 9.5
    "250086539": (0, None, 9.1, 11.1, (0, 9.55, 0, 8.1, [('high', [0.08, 5.63, 9.55, 13.8], 8.2)])),   # Łazienna 78: was 8.9, 9.7
    "250086552": (0, None, 9.1, 11.1, (0, 9.51, 0, 8.0, [('high', [2.49, 8.0, 9.51, 13.8], 8.6)])),   # Łazienna 80: was 8.9, 9.7
    "250086538": (0, None, 8.9, 10.7, (0, 9.12, 0, 8.0, [('high', [0.05, 5.38, 9.12, 13.5], 8.7)])),   # Łazienna 82: was 8.9, 9.7
    "250086541": (0, None, 8.9, 10.7, (0, 9.09, 0, 8.0, [('high', [2.62, 7.99, 9.09, 13.5], 8.4)])),   # Łazienna 84: was 8.9, 9.7
    "250086955": (0, "hip perpendicular", 8.9, 10.2, (0, 8.5, 0, 9.3, [('low', [2.53, 5.81, 8.5, 12.0], 7.8)])),   # Łazienna 86: was 8.9, 9.7
    "250080283": (0, None, 8.1, 10.1, (0, 10.49, 0, 7.3, [('low', [1.55, 7.26, 10.49, 13.5], 4.2)])),   # Łazienna 9: was 8.9, 9.7
    "250086960": (0, None, 7.2, 9.8, None),   # Łazienna 92: was 8.9, 9.7
    "250087447": (0, None, 3.3, 6.8, None),   # Łazienna 94: was 3.0, 6.2
    "252115474": (0, "hip perpendicular", 10.0, 11.9, None),   # Łąkowa 13: was 10.0, 10.9
    "252115467": (0, None, 9.2, 11.1, None),   # Łąkowa 15: was 6.9, 8.4
    "252114470": (0, "hip parallel", 8.6, 10.7, (0, 8.37, 0, 9.6, [('low', [2.57, 6.09, 8.37, 11.0], 7.5)])),   # Łąkowa 4: was 8.6, 9.9
    "252115460": (0, None, 8.4, 10.3, (1.26, 9.33, 0, 9.2, [('high', [0.0, 4.44, 0, 1.26], 8.7), ('high', [0.0, 6.05, 9.33, 13.5], 8.0)])),   # Łąkowa 5: was 8.4, 9.4
    "252114473": (0, "hip perpendicular", 8.5, 10.5, (1.74, 13.69, 0, 11.5, [])),   # Łąkowa 6: was 7.2, 8.4
    "247162205": (0, None, 8.8, 11.5, None),   # Żywiczna 3: was 8.2, 11.4
    "247162213": (0, "hip parallel", 7.6, 9.9, None),   # Żywiczna 5: was 7.6, 8.9
    "250080514": (0, None, 9.3, 11.5, None),   # Łazienna 11: the other half of a pair; was 8.9, 9.7
    "250080249": (0, None, 9.5, 11.6, None),   # Łazienna 22: the other half of a pair; was 8.9, 9.7
    "250081588": (0, None, 8.3, 11.9, (0, 14.44, 0, 7.6, [])),   # Łazienna 52: the other half of a pair; was 8.9, 9.7
    "250081584": (0, None, 9.6, 12.0, None),   # Łazienna 56: the other half of a pair; was 8.9, 9.7
    "250086542": (0, None, 8.8, 11.0, None),   # Łazienna 68: the other half of a pair; was 8.0, 9.0
    "246786561": (0, None, 8.3, 10.4, (0, 8.6, 0, 9.1, [('low', [0, 6.8, 8.6, 12.2], 7.1)])),   # Nadrzeczna 61: the other half of a pair; was 7.2, 8.6
    "248212762": (0, None, 8.9, 10.3, None),   # Raginisa 19: the other half of a pair; was 8.9, 9.7
    "247406573": (0, None, 3.8, 7.6, (2.2, 10.35, 0, 7.1, [('high', [0, 2.7, 0, 2.2], 3.4), ('high', [0, 1.6, 10.35, 13.1], 6.0)])),   # Zacisze 8: the other half of a pair; was 2.6, 6.1
}

ONE_ROOF = ("250091710", "250086549")      # Kościuszki 48, Łazienna 72: the corner of the front stands back, the roof does not: one gable over the whole house
FRONTS = ("439567046", "439567158", "439567157", "439567167")   # the ground floor stands before the upper one: its openings go with it
WHOLE = ("250081599",)                       # Łazienna 48: the two pointed dormers keep their size
STOREYS = {"250091721": ([(1.2, 1.3), (4.4, 1.5), (7.5, 1.5)], (1.0, 1.0, 9.6))}   # Kościuszki 52: a window high in the gable (Street View); the floors below, behind trees, are a guess
LEVELS = ("eave_m", "peak_m", "level_m", "from_m", "to_m", "top_m", "ground_m", "plinth_m")
PLANTS = ("bush", "cone", "ball", "sphere")


def scale(e0, r0, e1, r1):
    """Old height -> new height: from the ground to the eave in one proportion, from the eave to the ridge in another, above it a shift."""
    def f(y):
        if y <= 0:
            return y
        if y <= e0:
            return y * e1 / e0
        if y <= r0 and r0 > e0:
            return e1 + (y - e0) * (r1 - e1) / (r0 - e0)
        return y + r1 - max(r0, e0)
    return lambda y: round(f(y), 3)


def move(x, f, near):
    """The same description with every height put through f."""
    if isinstance(x, list):
        return [move(v, f, near) for v in x]
    if not isinstance(x, dict):
        return x
    if "from_m" in x and "rect_m" in x and (x.get("shape") in PLANTS or not near(x["rect_m"])):
        return x
    x = dict(x)
    if "sill_m" in x and "height_m" in x:
        low, high = f(x["sill_m"]), f(x["sill_m"] + x["height_m"])
        x.update(sill_m=low, height_m=round(high - low, 3))
    elif "height_m" in x and "up" not in x:
        x["height_m"] = f(x["height_m"])
    if "outline_m" in x:
        x["outline_m"] = [[s, f(y)] for s, y in x["outline_m"]]
    if "ends_m" in x and x.get("axis") != "y":
        x["ends_m"] = [[a, b, f(low), f(high)] for a, b, low, high in x["ends_m"]]
    for k, v in x.items():
        if k in LEVELS or k == "ridge_m" and not isinstance(v, (list, tuple)):
            x[k] = f(v) if v is not None else v
        elif k == "string_courses_m":
            x[k] = [f(y) for y in v]
        elif k not in ("cornice", "colors", "ends_m", "outline_m", "ridge_m") and isinstance(v, (dict, list)):
            x[k] = move(v, f, near)
    return x


def openings(params, rest):
    """Redraw the windows and doors of the front on the low part that now stands before it."""
    colors, front = params["colors"], params["front"]
    found = [(t, s["width_m"], s["sill_m"], s["height_m"], colors["glass"], True) for s in params["storeys"] for t in s["bays_t_m"]]
    found += [(d["t_m"], d["width_m"], params.get("plinth_m", 0), d["height_m"], colors["door"], False) for d in front.get("doors") or []]
    for how, (t0, t1, d0, _), top in rest:
        if how != "low" or d0:
            continue
        params["blocks"].append(dict(rect_m=[t0, t1, -.03, .02], from_m=0, to_m=params.get("plinth_m", .4), color=colors["plinth"], top=colors["plinth"]))
        for t, width, sill, height, tint, cross in found:
            if not t0 < t < t1 or sill + height > top:
                continue
            t = min(max(t, t0 + width / 2 + .1), t1 - width / 2 - .1)
            box = lambda a, b, low, high, d, color: params["blocks"].append(dict(rect_m=[round(a, 3), round(b, 3), d, .02], from_m=round(low, 3), to_m=round(high, 3), color=color, top=color))  # noqa: E731
            box(t - width / 2, t + width / 2, sill, sill + height, -.05, colors["frame"])
            box(t - width / 2 + .08, t + width / 2 - .08, sill + .08 * cross, sill + height - .08, -.08, tint)
            if cross:
                box(t - .03, t + .03, sill + .08, sill + height - .08, -.1, colors["frame"])


def apply(models, houses=None, levels=None):
    """Give the listed houses their measured heights; returns how many. levels(params, e0, r0, e1, r1) may give another way of moving the heights than scale()."""
    done = 0
    for model in models:
        row = (HOUSES if houses is None else houses).get(model["target"].rsplit("-", 1)[-1])
        if not row or model["recipe"] != "town_house":
            continue
        n, kind, eave, ridge, deep = row
        params = model["params"]
        parts = (params.get("roof") or {}).get("parts") or []
        if n >= len(parts) or "ridge_m" not in parts[n]:
            continue
        e0, r0 = parts[n].get("eave_m", params["eave_m"]), parts[n]["ridge_m"]
        rects = [p["rect_m"] for p in parts if p.get("rect_m")]
        wide, back = max((r[1] for r in rects), default=12), max((r[3] for r in rects), default=12)
        near = lambda r: -1.2 <= (r[0] + r[1]) / 2 <= wide + 1.2 and -2.6 <= (r[2] + r[3]) / 2 <= back + 2.6 and r[1] - r[0] < wide + 3  # noqa: E731
        before = deepcopy(params.get("blocks") or [])
        params = model["params"] = move(deepcopy(params), levels(params, e0, r0, eave, ridge) if levels else scale(e0, r0, eave, ridge), near)
        part = params["roof"]["parts"][n]
        part["ridge_m"] = ridge
        if "eave_m" in part or abs(params["eave_m"] - eave) > .01:
            part["eave_m"] = eave
        if kind:
            part["kind"], part["ridge"] = kind.split()
            if part["kind"] == "half_hip":   # small clipped ends high in the gable, as Street View shows them on Nadrzeczna
                part["hip_from"] = .75
        if deep and "on_walls" not in part:
            d0, d1, t0, t1, rest = deep
            if model["target"].endswith(ONE_ROOF):
                params["roof"]["parts"] = [part]
                part.pop("rect_m", None)
            part.setdefault("rect_m", [t0, t1, d0, d1])
            po_obrysie._span(params, part, "", {"": (d0, d1, rest)})
            part["on_walls"] = True
        code = model["target"].rsplit("-", 1)[-1]
        if code in FRONTS:
            openings(params, deep[4])
        if code in WHOLE:
            params["blocks"] = [b if b.get("shape") != "loft" else old for b, old in zip(params["blocks"], before)]
        if code in STOREYS:
            floors, (width, height, sill) = STOREYS[code]
            params["front"].pop("gables", None)
            part["gable_windows"] = dict(count=1, width_m=width, height_m=height, sill_m=sill)
            params["storeys"] = [dict(params["storeys"][0], sill_m=low, height_m=tall) for low, tall in floors]
        model["evidence"] = f"{model['evidence']} The eave at {eave:.1f} m and the ridge at {ridge:.1f} m were fitted to the surface model over the whole outline."
        done += 1
    return done
