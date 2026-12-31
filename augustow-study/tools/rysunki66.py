"""Round 66: roofs that did not fit the surface model of 13 May 2025, today's view, the main streets first.

`LIFT`: roofs of the right shape that stood too high or too low as a whole: walls above the ground floor and the roof go up or down together.
`ROOFS`: roofs made of several ridges. Each part was fitted over the outline of the house to the surface model, its place read off the orthophoto of 2025:
    ("d" | "t", a, b, p0, ridge, p1, y0, top, y1, end, end)   two slopes; "d": the profile runs into the plot and the ridge along the front from t = a to b, "t": the other way round;
                                                                an end is None for a gable or (height, run) for a clipped one
    ("s", "d" | "t", a, b, p0, p1, y0, y1)                    one slope, a dormer or a lean-to
    ("f", t0, t1, d0, d1, height)                              a flat part
The walls under them end at `base`. Windows of the old drawing stay where the new roof leaves them a wall. What earlier rounds read off Street View on a front (windows, doors, balconies,
boards, a truss) goes over to the new roof: `carry` moves such parts as they are, (which, along, into the plot, up), `windows` and `dress` draw them on the new wall, `tint` and `cover` give
a part of the roof its own wall or sheet. Where the measured roof and the front on the picture disagree, the picture decides. `draw` holds the houses drawn anew.
"""
import json
from copy import deepcopy
from pathlib import Path

import okapy64
import przymiar
from rysunki63 import W, _kit, _shut
from rysunki65 import ridged, slopes

OLD_VIEW = ("250081575", "247029913", "244948453", "244948451", "245891478", "247029924")      # drawn there in an older form, which the roofs of today do not fit
EARLIER = Path(__file__).resolve().parent.parent / "heritage/before-66.json"
HOUSES, WHY = {}, {}


def draw(way, why, keep=lambda b: b["rect_m"][3] < -1.3):
    def add(f):
        HOUSES[way], WHY[way] = (f, keep), why
        return f
    return add


LIFT = {      # way: (metres up or down, height of the eaves before, top of a low part that stays as it is)
    "439594744": (0.78, 3.9),  # Kozi Rynek 11
    "246795846": (-0.73, 7.95),  # Nad Nettą 21
    "439610457": (0.43, 7.12),  # Kopernika 46
    "439609815": (0.51, 4.5),  # Kwaśna
    "245476223": (0.85, 8.35),  # A, i biały dom frontem do Mostowej
    "439610237": (0.64, 8.28),  # Rajgrodzka 89
    "291376848": (0.53, 6.55),  # Kościuszki
    "439610179": (-0.57, 8.65),  # Rajgrodzka przy al. Jana Pawła II
    "217424498": (-0.56, 7.95),  # Młyńska 52
    "439610331": (0.4, 8.28),  # Rajgrodzka 89
    "246795845": (-0.73, 8.09),  # Nad Nettą 20
    "1223695465": (-0.4, 6.93),  # Rajgrodzka
    "439610428": (-0.42, 10.27, 6.15),  # Rajgrodzka
    "439610126": (-0.43, 10.03),  # Rajgrodzka
    "439610171": (-0.59, 9.38, 5.3),  # Rajgrodzka
    "439610282": (-0.55, 8.77),  # . Rajgrodzkiej i al. Jana Pawła II
    "439609842": (0.42, 9.1),  # Rajgrodzka 81
    "439610314": (-0.42, 8.6, 5.55),  # Rajgrodzka
    "439610097": (-0.39, 5.73),  # Nadrzeczna 16
    "439610183": (-0.5, 4.97),  # Kopernika
    "439610065": (-0.44, 3.3),  # Zygmuntowska
    "439610110": (0.41, 9.08),  # Rajgrodzka 81
    "439610406": (-0.39, 10.4, 7.1),  # Rajgrodzka
    "440049868": (0.61, 6.53),  # Żurawia 13A
    "439564710": (1.45, 5.14),  # Wypusty
    "440236374": (1.37, 6.98, 3.65),  # Sarnia 1
    "440039873": (0.53, 3.19),  # Leśna 14
    "439594889": (0.72, 5.19),  # Ludowa 10
    "440049614": (-0.45, 6.71),  # Żurawia 19
    "440237313": (-0.47, 9.84, 8.05),  # Wrzosowa 34
    "440049723": (1.14, 4.28),  # Arnikowa 23
    "439610080": (-0.46, 10.75),  # Wiśniowa od podwórza
    "405416257": (-0.6, 2.85),  # Zacisze 6
    "440049875": (0.44, 5.83),  # Miłkowa 6
    "198422939": (-0.52, 9.32),  # Wrzosowa 67
    "649275301": (-0.53, 4.21),  # Białostocka
    "896785840": (0.73, 3.82),  # Sajenek 2
    "252113632": (1.18, 4.52),  # Wiejska 17
    "440050180": (-0.5, 3.2),  # Piaskowa
    "439610351": (-0.39, 10.31, 3),  # Wiśniowa od podwórza
    "440237429": (0.4, 8.55),  # Wiklinowa 24
    "440236441": (-0.39, 9.95),  # Wrzosowa 53
    "247161238": (-0.58, 7.56),  # Masztowa 9
    "440050041": (0.43, 8.92),  # Bartosza Głowackiego 16
    "440237505": (-0.49, 9.17),  # Wrzosowa 65
    "440039890": (-0.55, 7.93, 5.25),  # Leśna 5
    "247407880": (1.13, 3.1),  # Letniskowa 7
    "439594692": (0.82, 3.19),  # Ludowa 4
    "440237494": (-0.56, 9.76, 5.45),  # Wrzosowa 87
    "439564775": (-0.41, 6.62),  # Storczykowa 25c
    "198905426": (-0.45, 10.2),  # Wrzosowa 89
    "439610143": (0.52, 8.01),  # Jabłoniowa 12
}
ROOFS = {     # way: dict(why, parts and whatever `_roofed` takes)
    "245164269": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Ogrodowa 1
        ('d', 0, 13.3, 0.3, 5.05, 9.6, 3.4, 8.2, 3.7, None, None),
        ('s', 'd', 4.4, 8.9, 0.3, 5, 5.95, 8.05),
        ('s', 'd', 5.4, 8.9, 5, 12.6, 8.15, 3.75)],
        tint={1: "#a9adb0"}, windows=[("front", 0, [(6.65, 3.4, 4.4, 5.65, 3)])], dress=lambda o, k: skylights(o, [(2.6, 3.35)], 2.0, 3.0, (0, 3.1, 1.01))),
    "247405254": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", base=3.66, parts=[  # Partyzantów 3: the red wall runs up between the two slopes into an attic storey
        ("s", "d", 0, 2.4, .8, 6.1, 4.3, 8.5),
        ("s", "d", 6.8, 11, .8, 6.1, 4.3, 8.5),
        ("s", "d", 2.4, 6.8, 3.9, 6.1, 6.774, 8.5),
        ("s", "d", 0, 11, 6.1, 10.7, 8.5, 4.15),
        ('t', 6, 10.7, 0, 4.7, 10.5, 5.5, 8.45, 4.9, None, None)],
        carry=[(lambda b: box(b, 1.4, 9.5, -.1, 0, 1.2, 3.8), 0, 0, -.12)],
        windows=[("front", 0, [(4.6, .8, 4.5, 6.2, 1), (3.4, .65, 5.1, 6.1, 1), (5.8, .65, 5.1, 6.1, 1)])], dress=lambda o, k: (
            room(o, 2.4, 6.8, 0, 6.1, 3.6, 6.4, 8.5, (4.6, 2.4, 6.15), "#b66a5a", "#48545a"), skylights(o, [(.9, 1.65), (8.5, 9.25)], 1.4, 2.4, (0, 3.67, .79)))),
    "247029913": dict(sign_under=.6, why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Nowomiejska 93
        ('d', 0, 9.6, 2.4, 4.85, 7.2, 3.0, 5.9, 3.0, (5.8, 0.7), None),
        ('t', 0.1, 11.2, 7.7, 9.55, 11.7, 3.25, 5.1, 3.0, None, None),
        ('t', 4.9, 10.6, 1.8, 4.1, 6.9, 3, 5.35, 3.0, None, None),
        ('s', 'd', 9.6, 13.4, 2.4, 7.2, 4.55, 2.6)]),
    "247410241": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Zarzecze 2: the loft with its balcony over the porch
        ('d', 0, 10.1, 1.6, 6.2, 10.6, 4, 8.55, 4.05, (6.4, 2.4), (6.45, 1.95)),
        ('t', 6.2, 10.7, 2.6, 5.2, 8.4, 6.15, 8.55, 5.4, None, (6.25, 1.5))],
        carry=[(lambda b: box(b, 2.7, 7.6, -.5, .4, 5.2, 6.4), 0, 0, -1.5)], drop=lambda b: box(b, 2.9, 7.2, -.05, 1.75, -.2, 5.4) and b["to_m"] > 5,
        windows=[("front", 1.62, [(3.5, 1.1, 4.6, 6.2, 2), (5.1, 1.0, 4.1, 6.25, 2), (6.7, 1.1, 4.6, 6.2, 2)])], dress=lambda o, k: (
            o.block(3.04, 7.08, 0, 1.7, -.1, 3.85, "#9fc08a"), o.block(2.8, 7.3, -.1, 1.7, 3.85, 4.02, "#c5c2ba"), room(o, 2.6, 7.6, 1.62, 6.2, 3.9, 6.45, 8.4, (5.1, 3.2, 6.3), "#9fc08a", "#7a5548"))),
    "245164264": dict(windows=[("front", 2.7, [(5.0, 1.3, 4.25, 5.4), (9.1, 1.3, 4.25, 5.4)])], why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Ogrodowa 5
        ('d', 0, 14.6, 3, 7.4, 12.3, 3.45, 7.45, 3.3, (5.8, 1.95), None),
        ('d', 3, 11.2, 2.7, 5.25, 8, 5.7, 7.4, 7.15, (5.3, 4.2), (5.85, 3.4)),
        ('t', 7, 12.4, 0.6, 3.6, 6.2, 4.9, 7.6, 4.35, None, (5.5, 2.55)),
        ('t', 7, 12.4, 8.8, 11.6, 14.4, 5.15, 7.55, 4.05, None, (5.65, 2.4)),
        ('t', 10, 15, 4.7, 7.45, 10, 3.3, 5.55, 3.15, None, None)]),
    "250105390": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Zygmuntowska 45
        ('d', 0, 11.4, 0, 4.3, 8.1, 3.3, 7.25, 3.55, None, None),
        ('t', 0, 4.4, 0.2, 2.65, 4.6, 3.45, 6.45, 4.15, None, None),
        ('t', 0, 4.4, 6.2, 8.35, 10.6, 3.8, 6.45, 3.95, None, None),
        ('t', 4.4, 8.1, 0.1, 2.55, 4.8, 3.8, 6.25, 4.4, None, None),
        ('t', 4, 11.6, 5, 7.15, 9.6, 5.15, 6.9, 4.9, None, None)],
        windows=[("front", 0, [(2.65, 1.4, 3.9, 5.2, 2), (8.35, 1.4, 3.9, 5.2, 2)])]),
    "439594717": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Zarzecze 20
        ('d', 0, 20, 3, 9.15, 15.1, 4.4, 10.7, 4.6, (7.35, 2.7), (3.6, 2.45)),
        ('t', 2.45, 15.1, 6.6, 9.45, 12.6, 7.75, 10.65, 7.4, (8.6, 1.9), None),
        ('f', 20, 23, 3, 15.1, 4.25)], keep=lambda b: box(b, 6.4, 12.6, 2.4, 9.1, 3.2, 6.8),
        carry=[(lambda b: box(b, 7.6, 11.9, 2.3, 2.5, 3.5, 5.8) or box(b, 5.9, 13.1, -.3, 3.1, 3.1, 4.6), 0, 0, 0), (lambda b: box(b, 19.9, 23.1, 3.0, 15.2, 4.1, 6.6), 0, 0, .16)],
        dress=lambda o, k: boards(o, (6.6, 12.6), 2.45, [(6.6, 6.1), (12.6, 6.1), (12.6, 7.35), (11.53, 8.5), (7.34, 8.5), (6.6, 7.7)], "#c8a772")),       # the fresh ochre boards over the burnt gable
    "246275412": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Wybickiego 8
        ('d', 3.4, 28.4, 0, 5.6, 10.7, 5.4, 11, 5.75, (7.35, 6.95), (7.45, 6.7)),
        ('t', 0, 5.6, 6.2, 8.35, 11, 7.15, 9.15, 6.6, None, None),
        ('t', 0, 5.6, 12, 14.95, 18, 7.35, 10, 7.45, None, None),
        ('t', 0, 5.6, 20.6, 23.1, 25.2, 7.95, 10.35, 8.3, None, None),
        ('s', 'd', 9, 22, 7, 10.7, 9.3, 7.95),
        ('s', 'd', 0, 11.9, 11.2, 15.1, 2.5, 1.55)], frame="#6a423b", drop=lambda b: box(b, 7.7, 24.3, -.4, .01, 6.5, 12),
        windows=[("front", 0, [(7.7, .85, 5.7, 6.85, 2), (9.05, .85, 5.7, 6.85, 2), (14.15, 1.1, 6.15, 7.2, 2), (15.75, 1.1, 6.15, 7.2, 2), (22.45, .85, 6.2, 7.4, 2), (23.75, .85, 6.2, 7.4, 2)])],
        dress=lambda o, k: [timbered(o, *q) for q in ((8.35, 1.7, 7.0, 8.7, 9.15), (14.95, 2.5, 7.3, 9.5, 10), (23.1, 1.9, 7.6, 9.8, 10.35))]),
    "246793169": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Nadrzeczna 72
        ("d", 0, 10.6, 2.2, 5.25, 8.8, 3.0, 5.65, 3.5, None, None),
        ("t", 0, 5, 2.7, 5.2, 7.8, 3.3, 5.4, 3.1, None, None),
        ("t", 5, 13.3, 2.9, 6.55, 10.6, 3.05, 5.8, 3.0, None, None),
        ("d", 6.6, 10.6, 8.4, 10.35, 12.4, 3.24, 5.95, 3.43, None, None)],
        drop=lambda b: box(b, 6, 7, 1.9, 2.1, 3.6, 4.5), windows=[("front", 0, [(5.1, .7, 3.85, 4.5, 1)])]),
    "245166237": dict(base=8.3, why="a flat roof over a house with one slope to the street and a gable in its middle", parts=[  # Mostowa 2
        ("s", "d", 0, 11, 0, 6.1, 8.35, 9.75),
        ("t", 0, 5.2, 3.0, 5.5, 8.0, 8.5, 9.75, 8.5, None, None)]),
    "439564709": dict(gables=("front", "left", "right", "back"), why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Juliusza Słowackiego
        ('t', 0, 12, 3.1, 7.45, 12, 4.1, 8.15, 3.85, None, None),
        ('t', 3.7, 7.8, 0, 7.7, 12, 5.1, 7.95, 6.2, None, None),
        ('f', 12, 14, 4.3, 7.8, 3.65)]),
    "247402149": dict(gables=("front", "left", "right", "back"), why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Kasztanowa 19
        ('d', 0, 9.5, 0.3, 4.2, 9, 3.75, 7.15, 3.05, None, None),
        ('t', 0.2, 4.8, 2.9, 4.95, 6.8, 5.85, 7.1, 5.8, None, None),
        ('t', 4.8, 13.2, 0, 1.55, 9.2, 6.1, 7.1, 3.3, None, None)]),
    "247394508": dict(why="a plain roof over a house with two ridges that cross, 0.4 m too low", base=3.95, parts=[  # Przemysłowa 15: the roof comes 1.2 m out over the terrace
        ("s", "d", 0, 1.5, 1.2, 4.95, 4.88, 8.7),
        ("s", "d", 7.5, 11.5, 1.2, 4.95, 4.88, 8.7),
        ("s", "d", 1.5, 7.5, 2.4, 4.95, 6.102, 8.7),
        ("s", "d", 0, 11.5, 4.95, 9.6, 8.7, 3.95),
        ("t", 1.0, 4.95, 1.5, 4.5, 7.5, 5.95, 8.7, 6.0, None, None),
        ("t", 4.95, 13.4, .6, 4.5, 9.4, 5.5, 8.7, 4.6, None, (5.9, 1.35))],
        windows=[("front", 1.0, [(3.45, 1.6, 3.96, 5.85, 2), (5.55, 1.6, 3.96, 5.85, 2)])],
        slabs=[(-.35, 1.3, -.3, .9, 3.35, 4.57, "d"), (7.7, 11.85, -.3, .9, 3.35, 4.57, "d"), (1.0, 4.5, .1, .8, 5.49, 8.71, "t"), (4.5, 8.0, .1, .8, 8.71, 5.55, "t")],
        carry=[(lambda b: box(b, 1.1, 7.1, -.5, 1.2, 5.2, 6.6) and b["rect_m"][2] < .9, 0, 0, -1.5)], drop=lambda b: box(b, 2, 6.2, .8, 1.05, 5.4, 7.3)),
    "247158792": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Wioślarska 11: a gable at the street and a broader one behind it over the landing
        ('d', -0.1, 12.6, 2, 6.4, 11.8, 5.4, 10.1, 4.8, None, None),
        ('t', -0.4, 6.6, 3.6, 7.55, 12.8, 6.25, 10.15, 4.65, None, None),
        ('t', 2.34, 6.6, 1.2, 7.3, 12.6, 4.95, 10.1, 4.8, None, None),
        ('t', 6.6, 13.2, 2.9, 6.55, 12, 6.05, 10.25, 4.1, None, (9.8, 1.4))],
        carry=[(lambda b: box(b, 8.4, 10.4, -.1, 0, 5.9, 7.5), -1.4, 0, 0), (lambda b: box(b, 8.5, 10.7, -.1, 0, 2.8, 4.4), -1.0, 0, 0), (lambda b: box(b, .5, 1.9, 2.2, 2.3, 3.7, 4.6), 0, 0, 0)],
        drop=lambda b: box(b, 1, 2.2, 2.2, 2.3, 5.5, 6.6) or b["color"] == "#75503c", windows=[("front", 2.34, [(2.2, .75, 4.55, 5.3, 1)])], frame="#74473a",
        slabs=[(3.3, 7.55, -1.05, -.35, 5.95, 10.15, "t"), (7.55, 13.2, -1.05, -.35, 10.15, 4.23, "t")],
        dress=lambda o, k: (o.block(5.55, 9.55, -.9, -.75, 8.0, 8.18, "#75503c"), o.block(7.47, 7.63, -.9, -.75, 8.18, 10.0, "#75503c"),                  # the open truss under the peak
                            k.slab(o, 6.6, 7.5, -.88, -.77, 8.95, 8.15, "#75503c", "t", .15), k.slab(o, 7.6, 8.5, -.88, -.77, 8.15, 8.95, "#75503c", "t", .15))),
    "439594909": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Proletariacka 13
        ('t', 0.1, 11.4, 7.6, 8.9, 13, 5.2, 6.5, 2.55, None, None),
        ('s', 't', 0.1, 7.4, 1.2, 7.7, 2.65, 5.1),
        ('s', 't', 7.4, 10.4, 0, 7.7, 3.7, 5.05),
        ('d', 8.9, 13, 4.6, 5.9, 7.8, 5.35, 6.5, 4.45, None, None)]),
    "439595267": dict(windows=[("front", 2.9, [(4.7, 1.2, 4.55, 5.85, 2)])], why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Limanowskiego 36
        ("d", 0, 9, 3.1, 6.7, 10.7, 3.9, 8.0, 3.65, None, None),
        ("s", "d", 2.8, 6.6, 2.9, 6.7, 6.2, 7.75),
        ("t", 6.3, 12.6, 4.5, 7.1, 9, 3.65, 6.45, 3.9, None, None)]),
    "247017968": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Nowomiejska 79
        ('d', 0, 16.5, 1.7, 6.4, 10.7, 3.9, 8.45, 4.35, None, None),
        ('s', 'd', 3.6, 12.6, 1.7, 6.3, 6.65, 8.4),
        ('s', 'd', 5.6, 11, 10.7, 12.8, 4.1, 3.3)],
        carry=[(lambda b: box(b, 4.4, 12.2, 1.5, 1.8, 4.3, 7.0), 0, 0, -.35)], keep=lambda b: b["rect_m"][2] < 0 and b["from_m"] > 3.9),
    "250101918": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Kopernika 59: the graphite box in the middle stays as it was seen
        ('d', 0, 10.5, 1.3, 5.75, 10.4, 3.6, 7.4, 4.55, None, None),
        ('s', 'd', 6.9, 10.5, 6.3, 10.6, 6.95, 6.1),
        ('s', 'd', 7, 10, 10.6, 12.3, 3.65, 3.1)],
        keep=lambda b: box(b, 3.4, 7.1, -.3, 5.6, 3.1, 7.2)),
    "250081575": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Kwaśna 7
        ('d', 0, 11.8, 0.1, 3.1, 8, 4.7, 7.7, 4.6, None, None),
        ('t', 3.3, 13.8, 0, 1.65, 5.2, 5.95, 7.55, 4.05, None, None),
        ('s', 'd', 3.4, 8.2, 0, 3.3, 6.2, 7.7)],
        tint={2: "#e6e4de"}, cover={2: "#4c322b"}, windows=[("front", 0, [(5.8, 2.2, 5.0, 6.0, 3)])]),
    "250115286": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Zygmuntowska 32
        ('d', 0, 7.9, 0, 4.4, 9, 3.7, 7.8, 3.5, None, None),
        ('s', 'd', 2, 5.9, 0, 4.4, 5.95, 7.8),
        ('s', 'd', 1.9, 5.6, 6.5, 11.9, 5.8, 4.4)],
        drop=lambda b: box(b, 1.5, 8, -.4, 5.5, 3.5, 6.8), windows=[("front", 0, [(2.75, .75, 4.35, 5.65, 1), (4.0, .95, 3.75, 5.7, 1), (5.25, .75, 4.35, 5.65, 1)])],
        dress=lambda o, k: balcony(o, 0, 1.9, 6.1, .85, 3.7, "#cfc2a5", "#3a3431")),
    "245891478": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Młyńska 54
        ('d', 0, 6.8, 1.2, 7.65, 13.3, 3.25, 7.7, 3.95, None, None),
        ('s', 'd', 4.4, 6.8, 10, 16, 6.2, 5.35)],
        keep=lambda b: b["rect_m"][3] < 1.75 and b["to_m"] < 4.3),
    "245481821": dict(windows=[("front", 0, [(3.1, 1.0, 4.85, 6.45, 1), (4.4, .9, 4.5, 6.5, 1), (5.7, 1.0, 4.85, 6.45, 1)])], frame="#53352d", carry=[(lambda b: box(b, 2.5, 6.7, -1, .7, 4.2, 5.8), -.2, 0, -.2)], why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Nadrzeczna 8
        ('d', 0, 9.1, 0, 4.1, 8, 4.2, 8.15, 4.35, None, None),
        ('s', 'd', 2, 6.8, 0, 4.2, 6.75, 8.2),
        ('s', 'd', 3.2, 8, 6.2, 9.2, 6.35, 5.9),
        ('f', 3, 9.3, 9.4, 11, 3.5)]),
    "247397637": dict(windows=[("front", 1.8, [(4.95, 1.6, 4.2, 5.55, 2)])], why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Armii Krajowej 5
        ('d', 0, 9.8, 1.8, 5.6, 9.4, 3.8, 7.5, 3.65, None, None),
        ('s', 'd', 3, 6.9, 1.8, 5.6, 5.85, 7.5),
        ('t', 6, 14.2, 4.6, 7.15, 10, 4.25, 6.75, 4, None, None)]),
    "250101919": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Kopernika 19A
        ("t", 0, 3.2, 3.1, 4.9, 6.7, 3.0, 4.6, 3.0, None, None),
        ('d', 0, 9.7, 2.6, 6.3, 10.4, 3.5, 7.1, 5.9, None, None),
        ('s', 'd', 1, 9.7, 6.6, 10.4, 7.1, 5.8),
        ('s', 't', 8, 17, 4.4, 9.7, 5.85, 7.2)],
        cover={0: "#8a8a88"}, dress=lambda o, k: skylights(o, [(2.05, 2.75), (7.25, 7.95)], 3.8, 4.8, (2.6, 3.5, .973))),
    "247029924": dict(sign_under=.55, over=.2, drop=lambda b: b["rect_m"][3] < .03 and b["from_m"] > 1.2, windows=[("front", 0, [(2.4, 1.6, 1.15, 2.2), (6.35, 1.1, 1.15, 2.2)])], why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Nowomiejska 95
        ('d', 0, 8.8, 0.3, 3.6, 7.5, 2.85, 6.15, 3.9, None, None),
        ('s', 'd', 4.4, 8.8, 3.6, 8.9, 6.3, 4.9)]),
    "247401268": dict(lift=(1.1, 6.5), why="a flat roof over a house that has two slopes", parts=[  # Portowa 58
        ('d', 0.5, 10.9, 0.6, 4, 10.2, 9, 10, 7.65, None, (9.15, 2.5)),
        ('s', 'd', 0, 7.4, 9, 13, 8.15, 7.5)]),
    "244948049": dict(lift=(-1.05, 11.17), why="a flat roof over a house that has two slopes", parts=[  # 3 Maja 6 (róg)
        ('d', 0, 24.4, 0, 4.45, 10, 10.15, 11.95, 9.8, (9.75, 4.3), None)]),
    "244949320": dict(lift=(-1.0, 9.24), why="a flat roof over a house that has two slopes", parts=[  # 3 Maja 11
        ('d', 0.9, 11.3, 0, 5.8, 12.4, 8.35, 10.15, 8.2, (8.1, 4.35), None)]),
    "244948453": dict(lift=(-1.0, 8.27), why="a flat roof over a house that has two slopes", parts=[  # 3 Maja 1
        ('d', 0, 7.3, 0.8, 6.75, 15.7, 7.35, 8.95, 7.15, None, None)]),
    "244948451": dict(lift=(-0.95, 8.18), why="a flat roof over a house that has two slopes", parts=[  # 3 Maja 5
        ('d', 0, 11.8, 0.3, 6.45, 11.4, 7.1, 8.75, 7.5, None, None)]),
    "245475774": dict(lift=(-0.7, 8.0), why="a flat roof over a house that has two slopes", parts=[  # Mostowa 28
        ('d', 0, 8.9, 0.3, 4.95, 10, 7.35, 9.1, 7.25, None, None)]),
    "245475775": dict(lift=(-0.75, 8.0), why="a flat roof over a house that has two slopes", parts=[  # Mostowa 28A
        ('d', 0, 10.2, 0.3, 5.15, 10, 7.2, 8.9, 7.25, None, None)]),
    "439595232": dict(why="a plain roof over a house with several ridges, not as high or as low as it is", parts=[  # Kozi Rynek 10
        ('d', 0, 5.4, 0.2, 3.65, 7.4, 3.95, 7.45, 3.75, None, None),
        ('t', 3.6, 12.8, 0, 2.4, 5, 4, 6.25, 3.65, None, None)]),
}


def height(parts, t, d, base=0):
    """The roof over one point."""
    best = base
    for p in parts:
        if p[0] == "f":
            if p[1] <= t <= p[2] and p[3] <= d <= p[4]:
                best = max(best, p[5])
            continue
        axis, a, b = (p[1], p[2], p[3]) if p[0] == "s" else p[:3]
        x, u = (d, t) if axis == "d" else (t, d)
        if not a <= u <= b:
            continue
        if p[0] == "s":
            if p[4] <= x <= p[5]:
                best = max(best, p[6] + (p[7] - p[6]) * (x - p[4]) / (p[5] - p[4]))
            continue
        p0, ridge, p1, y0, top, y1, *ends = p[3:]
        if p0 <= x <= p1:
            y = top - (top - y0) * (ridge - x) / (ridge - p0) if x < ridge else top - (top - y1) * (x - ridge) / (p1 - ridge)
            for end, far in zip(ends, (u - a, b - u)):
                if end:
                    y = min(y, end[0] + (top - end[0]) * far / end[1])
            best = max(best, y)
    return best


def snapped(part, plan):
    """Edges of a part that end within 0.9 m of the wall of the outline run up to it, or stop at it; the slope goes on."""
    from shapely.geometry import Point
    if part[0] == "f":
        return part
    p = list(part)
    k = 1 if p[0] == "s" else 0
    axis, a, b = p[k], p[k + 1], p[k + 2]
    n0, n1 = (4, 5) if k else (3, 5)
    corners = list(plan.exterior.coords)

    def edge(at, sign, along, value):
        cuts = sorted({round(c[along], 3) for c in corners if abs(c[along] - at) < .9}, key=lambda c: abs(c - at))
        for c in cuts:
            spot = lambda x: Point((x, value) if along == 0 else (value, x))  # noqa: E731
            if not plan.contains(spot(c + sign * .25)) and plan.contains(spot(c - sign * .25)):
                return c
        return at
    across, along = (1, 0) if axis == "d" else (0, 1)
    middle_u, middle_x = (a + b) / 2, (p[n0] + p[n1]) / 2 if k else p[4]
    p[k + 1], p[k + 2] = edge(a, -1, along, middle_x), edge(b, 1, along, middle_x)
    x0, x1 = edge(p[n0], -1, across, middle_u), edge(p[n1], 1, across, middle_u)
    if k:
        f = lambda x: round(p[6] + (p[7] - p[6]) * (x - p[4]) / (p[5] - p[4]), 3)  # noqa: E731
        p[4], p[5], p[6], p[7] = x0, x1, f(x0), f(x1)
    else:
        _, _, _, p0, ridge, p1, y0, top, y1 = p[:9]
        p[3], p[6] = x0, round(top - (top - y0) * (ridge - x0) / (ridge - p0), 3)
        p[5], p[8] = x1, round(top - (top - y1) * (x1 - ridge) / (p1 - ridge), 3)
    return tuple(p)


def _lowest(p):
    return p[5] if p[0] == "f" else min(p[6], p[7]) if p[0] == "s" else min(p[6], p[8])


def _roofed(model, plan, today, h, k, parts, base=None, windows=(), over=.35, drop=None, keep=lambda b: False, slabs=(), chimney=.9, gables=("left", "right", "back"), sign_under=.1,
            carry=(), dress=None, tint={}, cover={}, frame=None, **_):
    from shapely.geometry import Point
    town = model["recipe"] == "town_house"
    p, o = deepcopy(model["params"]), today._School(h)
    parts = [snapped(q, plan) for q in parts]
    carried, loose = [], []
    for b in p.get("blocks") or []:
        move = next((m[1:] for m in carry if m[0](b)), None)
        carried.append(_moved(b, *move)) if move else loose.append(b)
    p["blocks"], lost = loose, []
    base = base or int(100 * min(_lowest(q) for q in parts if q[0] in ("d", "t"))) / 100
    low = [q for q in parts if _lowest(q) < base]
    if any(q[0] in ("d", "t") for q in low):
        raise ValueError(f"{model['target']}: a roof under its walls: {low}")
    top = lambda t, d: height(parts, t, d, base if plan.contains(Point(t, d)) else 0)  # noqa: E731
    colors = p["colors"]
    pattern = p.get("walls") if town else p["bodies"][0].get("pattern")
    wall, roof = (colors.get("gable") or colors["wall"], colors["roof"]) if town else (p["bodies"][0].get("color") or colors["wall"], (p.get("roofs") or [{}])[0].get("color") or colors["roof"])
    if town:
        p["roof"].update(parts=[dict(kind="flat", ridge="parallel", eave_m=base, ridge_m=round(base + .06, 2), overhang_m=0)], dormers=[])
        p["eave_m"], p["cornice"] = base, dict(height_m=0, dentils=False)
        p["front"]["gables"] = []
        p["annexes"] = [a for a in p.get("annexes") or [] if height(parts, (a["rect_m"][0] + a["rect_m"][1]) / 2, (a["rect_m"][2] + a["rect_m"][3]) / 2) < .1]
        for q in low:
            t0, t1, d0, d1 = q[1:5] if q[0] == "f" else (*q[2:4], *q[4:6]) if q[1] == "d" else (*q[4:6], *q[2:4])
            p["annexes"].append(dict(rect_m=[t0, t1, d0, d1], height_m=round(_lowest(q) - .05, 2), top=roof))
        if p.get("storeys"):
            p["storeys"] = okapy64._windows_up_to(p["storeys"], base) if all("sill_m" in s for s in p["storeys"]) else p["storeys"]
        if p.get("quiet_sides"):
            p["quiet_sides"]["levels"] = okapy64._windows_up_to(p["quiet_sides"].get("levels") or [], base)
        for side, facade in (p.get("facades") or {}).items():
            if isinstance(facade, dict) and facade.get("openings"):
                lost += [(side, q) for q in facade["openings"] if q["sill_m"] + q["height_m"] >= base + .02]
                facade["openings"] = [q for q in facade["openings"] if q["sill_m"] + q["height_m"] < base + .02]
        for c in p.get("chimneys") or []:
            c["top_m"] = round(top(c["t_m"], c["d_m"]) + chimney, 2)
    else:
        p["roofs"] = []
        for b in p["bodies"]:
            t0, t1, d0, d1 = b["rect_m"]
            t, d = (t0 + t1) / 2, (d0 + d1) / 2
            for q in low:
                if height([q], t, d) > .1:
                    b["height_m"] = round(_lowest(q) - .05, 2)
                    break
            else:
                if height(parts, t, d) > base or b["height_m"] > base:
                    b["height_m"] = base
            b["coping"] = False
        for item in p.get("paint") or []:
            if item.get("high_m", 0) > base:
                item["high_m"] = base
    for sign in p.get("lettering") or []:                 # a house number stays on the wall
        if sign["base_m"] + sign["height_m"] > base - sign_under:
            sign["base_m"] = round(base - sign_under - sign["height_m"], 2)
    plain = wall, roof
    kept, near = [], plan.buffer(.75)
    for b in p.pop("blocks", None) or []:
        t0, t1, d0, d1 = b["rect_m"]
        t, d, w, deep = (t0 + t1) / 2, (d0 + d1) / 2, t1 - t0, d1 - d0
        if drop and drop(b):
            continue
        if not b.get("shape") and min(w, deep) <= .5 and b["from_m"] < base - .6 and base < b["to_m"] and near.contains(Point(t, d)) and not keep(b):     # a window or a pilaster that reaches over the eaves
            wall_top = max(base, min(max(top(x, y) for y in (d0 - .3, d1 + .3)) for x in (t0, t1)) if deep < w else min(max(top(x, y) for x in (t0 - .3, t1 + .3)) for y in (d0, d1)))
            if min(b["to_m"], wall_top) - b["from_m"] > .6 * (b["to_m"] - b["from_m"]):
                kept.append({**b, "to_m": round(min(b["to_m"], wall_top), 3)})
                continue
        if keep(b) or b.get("shape") in przymiar.PLANTS or b["to_m"] <= base + .05 or not near.contains(Point(t, d)) or d1 < -.5 and b["to_m"] < base + 1.6:
            kept.append(b)
        elif min(w, deep) > .25 and max(w, deep) <= 1.4 and b["to_m"] > top(t, d) - .3 and not b.get("shape"):        # a chimney
            y = top(t, d)
            kept.append({**b, "from_m": round(y - .7, 3), "to_m": round(y + chimney, 3)})
        elif min(w, deep) <= .2 < max(w, deep) and not b.get("shape") or b.get("shape") == "pane":                      # a window or a board on a wall
            sides = [top(t, d + s * .3) if deep < w else top(t + s * .3, d) for s in (1, -1)]
            corners = [max(top(x, d + .3), top(x, d - .3)) for x in (t0, t1)] if deep < w else [max(top(t + .3, x), top(t - .3, x)) for x in (d0, d1)]
            if min(corners) >= b["to_m"] - .02 and min(sides) <= b["from_m"] + .1:
                kept.append(b)
    for n, q in enumerate(parts):
        wall, roof = tint.get(n, plain[0]), cover.get(n, plain[1])
        floor = base if _lowest(q) >= base else round(_lowest(q) - .05, 2)
        if n in tint and q[0] == "s" and q[1] == "d":                                  # a wall of its own colour shows over the main slope only
            floor = max(floor, round(height(parts[:n] + parts[n + 1:], (q[2] + q[3]) / 2, q[4] + .05) - .1, 2))
        if q[0] == "f":
            t0, t1, d0, d1, y = q[1:]
            if y > base:
                o.block(t0, t1, d0, d1, base - .02, y, wall)
            o.block(t0 - .15, t1 + .15, d0 - .15, d1 + .15, y, y + .14, roof)
        elif q[0] == "s":
            _, axis, a, b, p0, p1, y0, y1 = q
            open_ = lambda x, u: top(*((u, x) if axis == "d" else (x, u))) < (y0 if x < p0 else y1) - .25  # noqa: E731
            eave = (over if open_(p0 - .2, (a + b) / 2) else 0, over if open_(p1 + .2, (a + b) / 2) else 0)
            slopes(o, a, b, [(p0, y0), (p1, y1)], floor, wall, roof, (.2, .2), eave, axis, pattern)
        else:
            axis, a, b, p0, ridge, p1, y0, high, y1, *ends = q
            ridged(o, a, b, [(p0, y0), (ridge, high), (p1, y1)], floor, wall, roof, tuple(ends), over, axis, pattern)
    wall, roof = plain
    for t0, t1, d0, d1, y0, y1, axis in slabs:
        k.slab(o, t0, t1, d0, d1, y0, y1, roof, axis)
    frame = frame or colors.get("frame") or W
    kept += carried
    for side, q in lost:                                  # a window of a side wall in the gable: it stays where the new gable leaves it room
        if side in ("left", "right"):
            line = _line(plan, side, q["at_m"])
            inner = line + (.3 if side == "left" else -.3)
            room = min(top(inner, q["at_m"] + s * q["width_m"] / 2) for s in (1, -1)) - .2
            sill = min(q["sill_m"], room - q["height_m"])
            if sill > q["sill_m"] - 1.2 and sill > base - .7:
                k.pane(o, side, line, q["at_m"] - q["width_m"] / 2, q["at_m"] + q["width_m"] / 2, sill, sill + q["height_m"], q.get("frame") or frame, panes=1 if q["width_m"] < .95 else 2)
                kept.append(o.j.blocks[-1])
                o.j.blocks.pop()
    windows = [*windows, *[w for w in _gable_windows(parts, plan, top, base, kept) if w[0] in gables]]
    for side, line, items in windows:
        for t, w, sill, head, *n in items:
            k.pane(o, side, line, t - w / 2, t + w / 2, sill, head, frame, panes=n[0] if n else 1 if w < .95 else 2 if w < 1.75 else 3)
    if dress:
        dress(o, k)
    p["blocks"] = kept + o.j.blocks
    model["params"] = p


def _line(plan, side, d):
    """Where the left or the right wall stands at the depth `d`."""
    from shapely.geometry import LineString
    cut = plan.intersection(LineString([(-99, d), (99, d)])).bounds
    return cut[0 if side == "left" else 2]


def _moved(b, dt, dd, dy):
    """A block with its shape moved along the front, into the plot and up."""
    b, r = deepcopy(b), lambda v: round(v, 3)  # noqa: E731
    t0, t1, d0, d1 = b["rect_m"]
    b.update(rect_m=[r(t0 + dt), r(t1 + dt), r(d0 + dd), r(d1 + dd)], from_m=r(b["from_m"] + dy), to_m=r(b["to_m"] + dy))
    for name in ("plan_m", "ridge_m", "line_m"):
        if name in b:
            b[name] = [[r(t + dt), r(d + dd)] for t, d in b[name]]
    if "ends_m" in b:
        along = dt if b.get("axis") == "d" else dd
        b["ends_m"] = [[r(e[0] + along), r(e[1] + along), r(e[2] + dy), r(e[3] + dy)] for e in b["ends_m"]]
    if "outline_m" in b:
        b["outline_m"] = [[u, r(y + dy)] for u, y in b["outline_m"]]
    return b


def box(b, t0, t1, d0, d1, low, high):
    """Does the block lie in this space?"""
    q = b["rect_m"]
    return t0 <= q[0] and q[1] <= t1 and d0 <= q[2] and q[3] <= d1 and low <= b["from_m"] and b["to_m"] <= high


def balcony(o, line, a, b, out, floor, slab, bars, high=1.0, step=.16):
    """A slab before the front and an iron rail with uprights round it."""
    o.box("front", line, a, b, 0, out, floor - .16, floor, slab)
    o.rail("front", line, a, b, out - .04, floor, bars, high, step)
    for t in (a, b - .05):
        for y in (floor + high / 2, floor + high):
            o.box("front", line, t, t + .05, 0, out - .04, y - .03, y + .03, bars)


def room(o, t0, t1, d0, d1, low, eave, top, ridge, wall, roof, over=.4):
    """An attic room standing up from the front under a hipped roof of its own; `ridge` = (t, from, to)."""
    o.block(t0, t1, d0, d1, low, eave, wall)
    a, b, c, e = t0 - over, t1 + over, d0 - over, d1
    o.block(a, b, c, e, eave, top, roof)
    o.j.blocks[-1].update(shape="tent", plan_m=[[a, c], [b, c], [b, e], [a, e]], ridge_m=[[ridge[0], ridge[1]], [ridge[0], ridge[2]]])


def boards(o, across, line, outline, color):
    """A gable boarded within `outline`, (along, height)."""
    a, b = across
    o.j.blocks.append(dict(shape="panel", rect_m=[a, b, round(line - .1, 3), line], from_m=min(y for _, y in outline), to_m=max(y for _, y in outline), line_m=[[a, line], [b, line]],
                           outline_m=[[round(t - a, 3), y] for t, y in outline], reach_m=[.02, .06], color=color, top=color))


def timbered(o, t, half, low, high, peak, glass="#4d5a62", wood="#4a3a34"):
    """The timber triangle in the peak of a dormer: a beam, dark panes between uprights, a turned finial on top."""
    boards(o, (t - half, t + half), 0, [(t - half, low + .1), (t + half, low + .1), (t, high)], glass)
    o.box("front", 0, t - half - .1, t + half + .1, 0, .14, low, low + .14, wood)
    for at, rise in ((t - half / 2, .5), (t, 1), (t + half / 2, .5)):
        o.box("front", 0, at - .05, at + .05, 0, .1, low + .1, low + .1 + (high - low - .1) * rise, wood)
    o.block(t - .06, t + .06, -.35, -.23, peak, peak + .75, "#3f3d3b")


def skylights(o, spans, d0, d1, slope, color="#56646d"):
    """Roof windows lying on the front slope; `slope` = (depth, height, rise)."""
    y = lambda d: slope[1] + (d - slope[0]) * slope[2] + .1  # noqa: E731
    for a, b in spans:
        o.block(a, b, d0, d1, y(d0), y(d1) + .13, color)
        o.j.blocks[-1].update(shape="loft", axis="d", ends_m=[[a, b, round(y(d0), 3), round(y(d0) + .13, 3)], [a, b, round(y(d1), 3), round(y(d1) + .13, 3)]], caps=[True, True])


def _gable_windows(parts, plan, top, base, kept):
    """A window in each gable that has none: a guess, meant for the sides and the back, which no picture shows."""
    from shapely.geometry import Point
    found = []
    for q in parts:
        if q[0] == "s":
            _, axis, a, b, p0, p1, y0, y1 = q
            for line, sign, y in ((p0, -1, y0), (p1, 1, y1)):
                spot = lambda u, x: (u, x) if axis == "d" else (x, u)  # noqa: E731
                under = max(top(*spot((a + b) / 2, line + sign * .3)), base)
                if y - under < 1.35 or any(b["to_m"] > under + .5 and a < (b["rect_m"][0 if axis == "d" else 2]) < q[3] and abs(b["rect_m"][2 if axis == "d" else 0] - line) < 1 for b in kept):
                    continue
                n = max(1, int((b - a) / 1.9))
                side = ("front" if sign < 0 else "back") if axis == "d" else ("left" if sign < 0 else "right")
                found.append((side, line, [(a + (b - a) * (i + .5) / n, 1.1, round(max(under + .25, y - 1.55), 2), round(y - .25, 2)) for i in range(n)]))
            continue
        if q[0] not in ("d", "t"):
            continue
        axis, a, b, _, ridge, _, _, high, _, *ends = q
        for line, sign, end in ((a, -1, ends[0]), (b, 1, ends[1])):
            at = lambda u, x: (u, x) if axis == "d" else (x, u)  # noqa: E731
            out, inside = at(line + sign * .3, ridge), at(line - sign * .3, ridge)
            head = (end[0] if end else high) - .75
            if plan.contains(Point(out)) and top(*out) > base + .1 or top(*inside) < base + 2 or head < base + 1.1:
                continue
            if any(b["to_m"] > base + .5 and abs((b["rect_m"][0] + b["rect_m"][1]) / 2 - at(line, ridge)[0]) < 2.2 and abs((b["rect_m"][2] + b["rect_m"][3]) / 2 - at(line, ridge)[1]) < 2.2 for b in kept):
                continue
            sill = max(base + .35, head - 1.3)
            if min(top(*at(line - sign * .3, ridge + s * .6)) for s in (1, -1)) < head + .15:
                continue
            side = ("left" if sign < 0 else "right") if axis == "d" else ("front" if sign < 0 else "back")
            found.append((side, line, [(ridge, 1.0, round(sill, 2), round(head, 2))]))
    return found


def _lifted(model, plan, dy, eave, low=None):
    """The ground floor stays as it is; from its lintels up to the eaves the walls grow or shrink between the windows, and the roof moves as a whole."""
    from shapely.geometry import Point
    p = deepcopy(model["params"])
    near = plan.buffer(1.9)
    start, stop = low or (2.5 if eave > 3.6 else .9), eave - .1
    rows = []
    for b in p.get("blocks") or []:
        t0, t1, d0, d1 = b["rect_m"]
        if min(t1 - t0, d1 - d0) <= .2 and .45 < b["to_m"] - b["from_m"] < 2.4 and b["from_m"] >= start - .3 and b["to_m"] <= stop + .1 and near.contains(Point((t0 + t1) / 2, (d0 + d1) / 2)):
            rows.append((b["from_m"], b["to_m"]))
    rows += [(s["sill_m"], s["sill_m"] + s["height_m"]) for s in p.get("storeys") or [] if start <= s.get("sill_m", 0) and s["sill_m"] + s["height_m"] <= stop]
    merged = []
    for y0, y1 in sorted(rows):
        if merged and y0 < merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], y1)
        else:
            merged.append([y0, y1])
    gaps, y = [], start
    for y0, y1 in [*merged, [stop, stop]]:
        if y0 - y > .1:
            gaps.append((y, y0))
        y = max(y, y1)
    if sum(b - a for a, b in gaps) < (1.6 * -dy if dy < 0 else .5):
        gaps = [(start, stop)]
    room = sum(b - a for a, b in gaps)
    f = lambda y: round(y + dy * sum(min(max(y - a, 0), b - a) for a, b in gaps) / room, 3)  # noqa: E731
    keep = {key: p.pop(key) for key in ("outline_m",) if key in p}
    model["params"] = {**przymiar.move(p, f, lambda r: near.contains(Point((r[0] + r[1]) / 2, (r[2] + r[3]) / 2))), **keep}


def _drawings(k):
    pane, leaf, stack = k.pane, k.leaf, k.stack

    def panes(o, side, line, items, frame=W, casing=None):
        for t, w, sill, head, *n in items:
            pane(o, side, line, t - w / 2, t + w / 2, sill, head, frame, panes=n[0] if n else 2, casing=casing)

    @draw("245877675", "the main house was 3 m too deep, its eaves 1.3 m too low, and the tall wing in the yard was missing", keep=lambda b: b["rect_m"][2] < -.03)
    def maja_43(o, c):
        wall, roof, brick, trim = "#ebe6d8", "#7b4d44", "#a8513f", "#d9d7d0"
        o.body(0, 31.6, 0, 15.2, 9.4, color=wall)
        ridged(o, 0, 31.6, [(0, 9.5), (7.6, 14.35), (15.2, 9.6)], 9.4, wall, roof, ((11.0, 3.5), (11.3, 3.4)), .4)
        for t in (2.6, 5.2, 7.9, 10.6):                                                   # four dormers to the street and four to the yard
            for a, b in ((1.0, 5.2), (10.0, 14.2)):
                ridged(o, a, b, [(t - .95, 11.75), (t, 12.6), (t + .95, 11.75)], 9.4, "#9e5e52", roof, over=.2, axis="t")
            panes(o, "front", 1.0, [(t, 1.25, 10.45, 11.75)])
            panes(o, "back", 14.2, [(t, 1.25, 10.45, 11.75)])
        for side, line in (("front", 0), ("back", 15.2)):
            o.box(side, line, 0, 31.6, 0, .05, -.2, 1.0, brick)
            o.box(side, line, 0, 31.6, 0, .08, 9.0, 9.4, "#f5f3ec")
        for side, line, b in (("left", 0, 15.2), ("right", 31.6, 15.2)):
            o.box(side, line, 0, b, 0, .05, -.2, 1.0, brick)
            panes(o, side, line, [(4.0, 1.15, 6.3, 7.9), (11.0, 1.15, 6.3, 7.9)])
        bays = [1.6, 5.0, 8.0, 10.8, 13.5, 16.2, 18.9, 21.6, 24.3]
        for t in bays:
            small = t == 1.6
            panes(o, "front", 0, [(t, 1.25, 2.7 if small else 2.1, 4.3), (t, 1.25, 7.1 if small else 6.4, 7.95)], casing=trim)
            for y in (1.95, 6.2):
                o.box("front", 0, t - .85, t + .85, 0, .12, y, y + .14, "#8a8780")
        panes(o, "front", 0, [(27.2, 1.25, 6.4, 7.95), (30.0, 1.25, 6.4, 7.95)], casing=trim)
        for t in (2.2, 5.2, 8.2, 11.2, 14.2, 17.2, 20.2, 22.9):
            panes(o, "back", 15.2, [(t, 1.15, 2.1, 4.1), (t, 1.15, 6.4, 7.95)])
        for t, d in ((7.0, 8.0), (13.4, 6.4), (17.8, 8.2), (25.2, 11.6)):
            stack(o, t, d, 11.5, 15.2, (.7, .6), "#8a5a4c")
        o.body(24.2, 31.0, 15.2, 19.8, 6.0, color=wall)                                    # the passage to the wing
        o.block(24.0, 31.2, 15.2, 19.8, 6.0, 6.16, "#8b8780")
        o.body(24.2, 31.2, 19.8, 31.3, 11.7, color=wall)                                   # the tall wing: the roof falls both ways from a ridge over its middle
        o.body(31.2, 36.1, 23.7, 31.3, 11.7, color=wall)
        slopes(o, 19.8, 31.3, [(24.2, 12.1), (30.4, 16.25)], 11.7, wall, roof, (.35, .35), (.4, 0), "t")
        slopes(o, 23.7, 31.3, [(30.4, 16.25), (36.1, 12.0)], 11.7, wall, roof, (.35, .35), (0, .4), "t")
        slopes(o, 19.8, 23.7, [(30.4, 16.25), (31.2, 15.65)], 11.7, wall, roof, (.35, 0), (0, .3), "t")
        for d in (21.6, 24.6, 27.6, 30.0):
            panes(o, "left", 24.2, [(d, 1.2, y, y + 1.5) for y in (1.6, 5.0, 8.4)])
        for d in (25.2, 28.6):
            panes(o, "right", 36.1, [(d, 1.2, y, y + 1.5) for y in (1.6, 5.0, 8.4)])
        for t in (26.0, 29.4, 33.2):
            panes(o, "back", 31.3, [(t, 1.2, y, y + 1.5) for y in (1.6, 5.0, 8.4)])
        panes(o, "back", 31.3, [(30.2, 1.2, 12.3, 13.7)])

    @draw("439594708", "the two wings stood under one gabled roof 10.9 m high: the one at the street is 4 m lower than the one behind it")
    def zarzecze(o, c):
        wall, grey, tile, frame = "#d8d2c4", "#7d7c78", "#7a5142", "#f1efe8"
        o.body(0, 8.8, 0, 27.2, 3.65, color=wall, plinth_m=.4)
        ridged(o, 0, 27.2, [(0, 3.75), (4.75, 7.1), (8.8, 4.1)], 3.65, wall, grey, ((6.0, 1.0), None), .3, axis="t")
        panes(o, "front", 0, [(2.2, 1.3, 1.2, 2.6), (6.6, 1.3, 1.2, 2.6)], frame)
        panes(o, "front", 0, [(4.75, .9, 4.2, 5.3, 1)], frame)
        for d in (2.6, 6.2, 9.8, 13.4, 17.0, 20.6, 24.2):
            panes(o, "left", 0, [(d, 1.3, 1.2, 2.6)], frame)
            panes(o, "right", 8.8, [(d, 1.3, 1.2, 2.6)], frame)
        o.body(.5, 9.8, 27.2, 58.2, 6.1, color=wall, plinth_m=.4)
        ridged(o, 27.2, 58.2, [(.5, 6.4), (5.2, 11.0), (9.8, 6.7)], 6.1, wall, tile, over=.4, axis="t")
        for a, m, b in ((28.4, 30.9, 33.6), (50.8, 53.2, 55.8)):                            # a gable across the house near each end
            ridged(o, .5, 9.8, [(a, 7.6), (m, 10.0), (b, 7.6)], 6.1, wall, tile, over=.25)
            panes(o, "left", .5, [(m, 1.6, 7.2, 8.8)], frame)
            panes(o, "right", 9.8, [(m, 1.6, 7.2, 8.8)], frame)
        ridged(o, .9, 5.2, [(40.4, 8.2), (42.0, 10.1), (43.6, 8.2)], 6.1, wall, tile, over=.2)
        panes(o, "left", .9, [(42.0, 1.1, 7.0, 8.3)], frame)
        o.block(3.9, 6.5, 41.4, 43.8, 9.6, 13.9, wall)                                     # the turret on the ridge
        o.block(3.7, 6.7, 41.2, 44.0, 13.9, 14.15, tile)
        for d in (29.6, 32.4, 36.0, 39.4, 42.8, 46.2, 49.6, 53.0, 56.4):
            for side, line in (("left", .5), ("right", 9.8)):
                panes(o, side, line, [(d, 1.3, 1.3, 2.7), (d, 1.3, 4.2, 5.6)], frame)
        o.body(3.2, 9.2, 58.2, 63.0, 6.4, color="#8fa0a6")                                 # the winter garden at the canal end
        o.block(3.0, 9.4, 58.2, 63.2, 6.4, 6.6, "#c9ced0")
        for y in (.7, 3.7):
            for t in (3.95, 5.4, 6.95, 8.45):
                pane(o, "back", 63.0, t - .65, t + .65, y, y + 2.3, frame, panes=2)
            for side, line in (("left", 3.2), ("right", 9.2)):
                for d in (59.4, 61.6):
                    pane(o, side, line, d - .9, d + .9, y, y + 2.3, frame, panes=2)
        o.body(.5, 3.2, 58.2, 63.0, 3.2, color=wall)
        o.block(.3, 3.4, 58.2, 63.2, 3.2, 3.36, "#8b8780")
        leaf(o, "left", .5, 45.0, 1.1, .4, 2.6, "#4d3a30")
        leaf(o, "right", 8.8, 15.2, 1.1, .4, 2.6, "#4d3a30")


def plan_of(model, plans, frame):
    """The outline of a house in its street frame."""
    from shapely.geometry import Polygon
    ring = plans[model["target"].rsplit("-", 1)[-1]]
    f = frame(Polygon(ring), model)
    return Polygon([((x - f.o[0]) * f.t[0] + (y - f.o[1]) * f.t[1], (x - f.o[0]) * f.n[0] + (y - f.o[1]) * f.n[1]) for x, y in ring]).buffer(0)


def apply(models, h, outline):
    """`outline`: the plan of an entry in its street frame."""
    from market import mellow
    today, k = _kit(h)
    _drawings(k)
    done, earlier = 0, {}
    for model in models:
        way = model["target"].rsplit("-", 1)[-1]
        if way not in LIFT and way not in ROOFS and way not in HOUSES:
            continue
        before = deepcopy({"recipe": model["recipe"], "params": model["params"], "evidence": model["evidence"]})
        plan = outline(model)
        how = "Set right after the surface model of 2025 (round 66): before,"
        if way in LIFT:
            dy = LIFT[way][0]
            _lifted(model, plan, *LIFT[way])
            why = f"everything over the ground floor stood {abs(dy):g} m too {'low' if dy > 0 else 'high'}"
        elif way in ROOFS:
            row = dict(ROOFS[way])
            if "lift" in row:
                _lifted(model, plan, *row.pop("lift"))
            _roofed(model, plan, today, h, k, **row)
            why = row["why"]
        else:
            (f, keep), why = HOUSES[way], WHY[way]
            old, o = model["params"], today._School(h)
            f(o, old["colors"])
            fresh = dict(bodies=o.bodies, stacks=o.stacks, paint=o.paint, roofs=o.roofs, lettering=o.letters, blocks=o.j.blocks)
            _shut(fresh)
            fresh = mellow(fresh)
            kept = [deepcopy(b) for b in old.get("blocks") or [] if keep(b)]
            wall, roof = fresh["bodies"][0]["color"], old["colors"]["roof"]
            colors = dict(old["colors"], wall=wall, roof=roof, base=wall)
            model.update(recipe="estate_block", params={"front_at": old["front_at"], "base_m": .1, "sills_m": [1.0], "colors": {n: c for n, c in colors.items() if isinstance(c, str) and n not in ("chimney", "stone", "side", "gable")},
                                                        "outline_m": [list(b["rect_m"]) for b in o.bodies], **fresh, "blocks": kept + fresh["blocks"]})
        if way in OLD_VIEW:
            earlier[way] = {n: before[n] for n in ("recipe", "params")}
        model["evidence"] = f"{before['evidence']} {how} {why}."
        done += 1
    EARLIER.write_text(json.dumps(dict(sorted(earlier.items())), ensure_ascii=False, indent=1) + "\n")
    return done


def old_view(rows):
    """the houses of OLD_VIEW as they were drawn before: the old view starts from that shape"""
    earlier = json.loads(EARLIER.read_text())
    return [dict(m, **deepcopy(earlier[m["target"][17:]])) if m["target"][17:] in earlier else m for m in rows]
