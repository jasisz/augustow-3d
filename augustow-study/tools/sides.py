"""Side walls as they are: openings read off Street View (September 2024 unless noted) for every house whose side shows from a street.
Places and sizes were computed from the pictures with each wall's mapped length as the scale; visual reference only, nothing copied.
Metres run from the wall's left end as seen from outside."""

W, D, BR = "#f1efe8", "#4a3a32", "#6b4038"
DARK, ARCH, BOARD = "#4d5a62", "#a0694c", "#6e3f35"
IR, T54A = "#3a3d40", 11.8              # graphite window frames; the plane of the right-hand wall of 3 Maja 54A


def left(d0, d1, low, high, color, out=.035, **more):
    """The same on the left-hand wall, at t = 0."""
    return dict(rect_m=[-out, 0, d0, d1], from_m=low, to_m=high, color=color, top=color, **more)


def oriels(*centres, wide=4.2, out=.9, low=4.3, high=10.7, into=2.9, color="#e0d5b4", roof="#4b4948", frame="#774e3f"):
    """Two-storey bays on curved brackets that rise through the eave of the left-hand wall, as on the side of Mostowa 15."""
    B = []
    for d in centres:
        a, b = d - wide / 2, d + wide / 2
        B += [dict(rect_m=[-out, into, a, b], from_m=low, to_m=high, color=color, top=roof), dict(rect_m=[-out - .12, into, a - .12, b + .12], from_m=high, to_m=high + .12, color=roof, top=roof),
              dict(rect_m=[-out + .1, into - .4, a + .7, b - .7], from_m=high + .12, to_m=high + .4, color=color, top=roof)]
        for k, (reach, drop) in enumerate(((.85, .25), (.6, .55), (.35, .95))):
            B += [dict(rect_m=[-reach, 0, e, e + .35], from_m=low - drop, to_m=low - (0, .25, .55)[k], color=color, top=color) for e in (a, b - .35)]
        for sill, tall, w in ((5.2, 1.65, 1.5), (8.4, 1.45, 1.15)):
            B += [dict(rect_m=[-out - .05, -out, d - w / 2 - .08, d + w / 2 + .08], from_m=sill - .08, to_m=sill + tall + .08, color=frame, top=frame),
                  *(dict(rect_m=[-out - .08, -out - .05, d + k * w / 4 - w / 4 + .04, d + k * w / 4 + w / 4 - .04], from_m=sill + .05, to_m=sill + tall - .05, color=DARK, top=DARK) for k in (-1, 1))]
    return B


def corner_porch(t, d):
    """Steps, two round columns and a balcony with a bellied iron rail before the door of a left-hand gable, as on Sienkiewicza 2."""
    iron, cream, grey = "#24282b", "#e8dab0", "#a9a9a4"
    bars = [dict(rect_m=[t - 1.5, t - 1.46, d - 1.45 + k * .29, d - 1.42 + k * .29], from_m=4.1, to_m=5.05, color=iron, top=iron) for k in range(11)]
    ends = [dict(rect_m=[t - 1.5 + k * .3, t - 1.47 + k * .3, e, e + .04], from_m=4.1, to_m=5.05, color=iron, top=iron) for k in range(1, 5) for e in (d - 1.47, d + 1.45)]
    return [dict(rect_m=[t - .04, t, d - 1.1, d + 1.1], from_m=.6, to_m=3.2, color="#4c2522", top="#4c2522"), dict(rect_m=[t - .07, t - .03, d - .45, d + .45], from_m=.6, to_m=2.6, color="#5d2f2a", top="#5d2f2a"),
            dict(rect_m=[t - .07, t - .03, d - .4, d + .4], from_m=2.7, to_m=3.1, color=DARK, top=DARK),
            dict(rect_m=[t - 1.6, t, d - 1.6, d + 1.6], from_m=-.4, to_m=.6, color=grey, top="#b9b9b3"), dict(rect_m=[t - 1.6, t, d - 1.95, d + 1.95], from_m=-.4, to_m=.4, color=grey, top="#b9b9b3"),
            dict(rect_m=[t - 1.6, t, d - 2.3, d + 2.3], from_m=-.4, to_m=.2, color=grey, top="#b9b9b3"),
            *(dict(rect_m=[t - 1.4, t - 1.16, d + e - .12, d + e + .12], from_m=.6, to_m=3.4, color="#d9dbe0", top="#d9dbe0", shape="column") for e in (-1.2, 1.2)),
            dict(rect_m=[t - 1.5, t, d - 1.5, d + 1.5], from_m=3.4, to_m=4.0, color=cream, top="#b9b9b3"), dict(rect_m=[t - 1.58, t, d - 1.58, d + 1.58], from_m=3.95, to_m=4.05, color="#b9b3c4", top="#b9b9b3"),
            dict(rect_m=[t - 1.52, t - 1.45, d - 1.5, d + 1.5], from_m=5.05, to_m=5.1, color=iron, top=iron), *(dict(rect_m=[t - 1.5, t, e, e + .05], from_m=5.05, to_m=5.1, color=iron, top=iron) for e in (d - 1.5, d + 1.45)), *bars, *ends]


def ledge(t, d, wide, level, out=.95, color="#3a3432"):
    """A small balcony with a barred rail on the left-hand wall at t."""
    n = max(2, round(wide / .25))
    return [dict(rect_m=[t - out, t, d - wide / 2, d + wide / 2], from_m=level - .15, to_m=level, color="#b5b1a8", top="#b5b1a8"),
            *(dict(rect_m=[t - out, t - out + .03, d - wide / 2 + k * (wide - .03) / n, d - wide / 2 + k * (wide - .03) / n + .03], from_m=level, to_m=level + .9, color=color, top=color) for k in range(n + 1)),
            dict(rect_m=[t - out, t - out + .05, d - wide / 2, d + wide / 2], from_m=level + .9, to_m=level + .95, color=color, top=color),
            *(dict(rect_m=[t - out, t, e, e + .04], from_m=y, to_m=y + .05, color=color, top=color) for e in (d - wide / 2, d + wide / 2 - .04) for y in (level + .45, level + .9))]


def wall(t, d0, d1, low, high, color, out=.04, **more):
    """A painted or applied panel on the right-hand wall, whose plane lies at t."""
    return dict(rect_m=[t, t + out, d0, d1], from_m=low, to_m=high, color=color, top=color, **more)


def row(sill, high, wide, *at, **more):
    return [dict(at_m=m, width_m=wide, sill_m=sill, height_m=high, **more) for m in at]


def pane(side, sill, high, wide, *at):
    """Windows of an estate block on a side wall; `at` is the depth behind the front."""
    return [dict(flat=side, at=d, sill=sill, high=high, wide=wide) for d in at]


SIDES = {
    # ---- Rynek Zygmunta Augusta
    "244873563": dict(left=dict(color="#dcc3ae", openings=[*row(5.6, .8, .6, 2.6, frame="#b59a86"), *row(5.3, 1.6, 1.1, 5.1, frame=BR), *row(5.45, .8, .6, 9.8, frame="#b59a86")])),
    "244868317": dict(left=dict(openings=[*row(5.3, 1.65, .95, 2.0, 4.5, 7.0, arched=True, surround=True), *row(1.5, 1.75, 1.15, 1.95, 6.9, surround=True), *row(.45, 2.8, 1.1, 4.4, color="#3a3c3a", steps=3, surround=True)],
                                balconies=[dict(t_m=4.6, width_m=2.8, level_m=4.5)])),
    "244870154": dict(right=dict(openings=[*row(5.3, 1.8, 1.5, 2.3, blind=True, frame="#f7f5ee"), *row(5.3, 1.8, 1.2, 5.9, blind=True, frame="#f7f5ee"), *row(5.3, 1.8, 1.1, 9.0, 12.0, 14.7, surround=True),
                                           *row(1.7, 2.0, 1.5, 2.3, blind=True, frame="#f7f5ee"), *row(1.7, 2.0, 1.2, 5.9, blind=True, frame="#f7f5ee"), *row(1.7, 1.9, 1.15, 9.0, 11.9, 14.6, surround=True)])),
    "244872933": dict(right=dict(color="#865145", openings=[*row(4.95, 1.9, 1.35, 4.7, 7.3, 9.8, frame=BR), *row(1.3, 1.9, 1.2, 3.1, frame=BR, color="#4c8a4a"), *row(.1, 3.0, 1.7, 8.9, frame=BR, color="#4c8a4a"), *row(8.0, 1.0, .7, 4.6, frame=BR)])),
    "241440037": dict(right=dict(color="#d7d6e0", openings=[*row(5.4, 1.9, 1.35, 2.2, 8.9, surround=True, lintel=True), *row(.95, 2.45, 1.3, 2.2, 8.9, frame=BR)])),
    "241440045": dict(left=dict(openings=[*row(5.1, 1.6, 1.35, 2.8, 8.7, frame=W), *row(8.1, 1.2, 1.9, 5.8, frame=W)])),
    "244872038": dict(left=dict(color="#dcddd6", openings=[*row(5.4, 2.0, 1.45, 16.6, 19.3, 23.7, 25.8, surround=True), *row(9.1, 1.2, 1.2, 23.6, surround=True), *row(.7, .6, .9, 16.4, color="#4a4745", frame="#c9cac4")])),
    # a blind wall painted with two brown arches of the seventies, one within the other; a single window high up
    "244873559": dict(right=dict(stacks=[dict(side="right", at_m=6.9, sill_m=8.5, height_m=1.5, width_m=1.3)], blocks=[
        wall(25.1, 2.3, 13.2, 1.0, 10.2, "#dcbc8c"), wall(25.14, 2.3, 10.9, 6.5, 7.4, ARCH), wall(25.14, 11.0, 12.0, 1.0, 6.3, ARCH), wall(25.14, 10.5, 11.6, 6.2, 7.15, ARCH), wall(25.14, 11.2, 11.85, 6.0, 6.75, ARCH),
        wall(25.14, 2.3, 8.7, 3.8, 4.75, ARCH), wall(25.14, 8.9, 9.9, 1.0, 3.6, ARCH), wall(25.14, 8.3, 9.45, 3.5, 4.5, ARCH), wall(25.14, 9.1, 9.75, 3.3, 4.1, ARCH)])),
    "244949320": dict(left=dict(openings=[*row(5.1, 1.5, .95, 1.5, frame=W), *row(5.1, 1.8, 1.05, 4.9, 10.3, frame=W), *row(8.1, .6, .75, 1.5, 5.6, 8.2, frame="#8a7c6a"), *row(1.6, 1.7, 1.1, 1.5, 4.9, frame=W)])),
    "244949315": dict(right=dict(openings=[*row(5.0, 1.25, .95, 4.6, 7.6, frame=W), *row(6.95, .7, .6, 6.1, frame=W)])),
    "244949313": dict(right=dict(colors=dict(gable=BOARD), openings=row(1.6, 1.8, 1.2, 2.9, 8.8, surround=True), blocks=[                    # the Hoża side: a room and a balcony in the boarded gable over the shop door
        dict(rect_m=[9.5, 12.95, 3.6, 7.5], from_m=3.8, to_m=6.9, color="#e5d2a0", top="#77756f"), dict(rect_m=[9.0, 13.6, 3.1, 8.0], from_m=6.9, to_m=7.1, color=BOARD, top="#77756f"),
        *(wall(12.95, a, b, lo, hi, c, out) for a, b, lo, hi, c, out in ((3.95, 4.75, 4.85, 6.4, W, .06), (4.05, 4.65, 4.95, 6.3, DARK, .09), (5.0, 6.0, 4.25, 6.5, W, .06), (5.1, 5.9, 4.3, 6.4, DARK, .09), (6.25, 7.05, 4.85, 6.4, W, .06), (6.35, 6.95, 4.95, 6.3, DARK, .09))),
        dict(rect_m=[12.7, 14.0, 3.7, 7.5], from_m=3.95, to_m=4.15, color=BOARD, top=BOARD), *(dict(rect_m=[13.9, 13.95, 3.75 + .25 * k, 3.83 + .25 * k], from_m=4.15, to_m=5.1, color=BOARD, top=BOARD) for k in range(15)), dict(rect_m=[13.87, 13.98, 3.7, 7.5], from_m=5.1, to_m=5.18, color=BOARD, top=BOARD),
        *(dict(rect_m=[13.8, 13.95, d, d + .15], from_m=0, to_m=3.95, color=BOARD, top=BOARD) for d in (3.75, 7.3)), wall(12.7, 5.0, 6.5, .9, 3.2, BOARD, .06), wall(12.7, 5.15, 6.35, .9, 3.1, "#3d3330", .09), dict(rect_m=[12.7, 13.9, 4.2, 7.2], from_m=-.1, to_m=.85, color="#b7a67e", top="#a59a88")])),
    "217424465": dict(left=dict(color="#cfc8b4", openings=[*row(5.6, 1.9, 1.2, 2.9, 6.7, 10.0, 13.4, 16.7, frame="#a9aaa4"), *row(2.1, 1.75, 1.15, 2.9, 6.7, 10.2, 16.7, frame="#a9aaa4"), *row(.45, 2.3, .95, 13.6, frame="#cfc8b4", color="#5c443c")]),
                      right=dict(openings=[*row(5.6, 1.9, 1.2, 4.0, 8.7, 11.8, 15.0, frame="#a9aaa4"), *row(2.1, 1.75, 1.2, 4.0, 8.7, 11.8, 15.0, frame="#a9aaa4")])),
    # ---- Wojska Polskiego, 3 Maja, Skorupki, Mostowa
    "245868881": dict(left=dict(openings=[*row(5.0, 1.4, 1.05, 3.6, 6.0, 8.5, frame=W), *row(1.3, 1.8, 1.1, 3.9, 8.0, frame=W)])),                     # September 2017
    "245162690": dict(left=dict(openings=[*row(5.6, 1.25, .9, 6.1, 8.4, 10.4, frame=W), *row(5.7, .9, .6, 12.8, frame=W), *row(1.8, 1.8, 1.0, 2.4, 4.8, 10.4, frame=W)])),
    "244878095": dict(right=dict(openings=row(4.75, 1.45, .85, 4.5, 6.5, frame=W)), left=dict(openings=[*row(1.3, 1.6, .9, 3.6, frame=W), *row(5.4, 1.3, .8, 5.0, frame="#8a7358")])),    # 2012 and 2017
    "244948450": dict(right=dict(openings=[*row(5.2, 1.8, 1.15, 3.0, 7.6, 11.4, 15.2, 19.0, lintel=True), *row(1.2, 2.0, 1.2, 2.8, 7.3, 11.4, 15.2, 19.0)])),   # the far two repeat the rhythm
    "245162693": dict(left=dict(openings=[*row(4.95, 1.2, .8, 4.2, 6.4, frame=BR), *row(1.7, 1.2, .8, 4.2, frame=W)]), right=dict(color="#dccf94", openings=[])),
    "245162828": dict(left=dict(color="#d9cfc8", openings=[*row(8.65, 1.35, 2.4, 8.4, frame=W), *row(5.2, 1.6, .95, 6.6, 10.3, frame="#5a3f38")], blocks=[       # the Hoża side, tiled in brown stone up to the first floor
        left(0, 18.5, .9, 4.1, "#b98f6c"), left(0, 18.5, 0, .9, "#5f4038", .06), left(11.9, 18.3, 4.1, 7.2, "#d8b495"), left(.2, 6.8, 4.1, 7.0, "#d8b495")])),
    "245150838": dict(left=dict(openings=[*row(6.9, 1.3, .9, 5.1, frame=W), *row(4.4, 1.4, 1.05, 7.4, frame=W), *row(4.6, 1.1, .7, 3.6, frame=W)]), right=dict(color="#cfcdb8", openings=row(6.7, 1.4, .95, 6.2, frame=W))),
    "245150841": dict(left=dict(openings=[*row(4.5, 1.7, 1.15, 7.5, frame=W), *row(1.5, 1.5, 1.15, 7.5, frame=W)])),
    # ---- Mostowa
    "245166337": dict(left=dict(openings=[*row(5.0, 1.4, .85, 4.5, frame=W), *row(5.0, .7, .7, 1.9, 7.1, frame="#c9c6bb")])),
    "245166447": dict(left=dict(openings=[]), right=dict(color="#dcdcd8", openings=[])),
    "245475059": dict(left=dict(openings=[])),
    "245475058": dict(left=dict(openings=[*row(1.4, 1.45, 1.6, 3.6, 8.1, surround=True, frame=W), *row(4.9, 1.4, 1.3, 8.1, surround=True, frame=W), *row(1.4, 1.45, 1.6, 12.2, surround=True, frame=W)])),   # the third one stands behind the lime
    "245475774": dict(left=dict(openings=row(6.9, .7, .6, 5.5, frame="#b59a70"))),
    "245470007": dict(right=dict(openings=row(4.9, 1.2, .8, 6.3, frame=W))),
    "245475056": dict(left=dict(color="#ddd6c2", openings=[*row(1.35, 1.75, 1.5, 4.9, 8.0, 11.2, 14.5, 17.9, 21.3, frame="#774e3f"), *row(5.1, 1.5, .95, 1.4, 8.0, 14.8, frame="#774e3f"), *row(.9, 2.3, 1.0, 1.4, color="#5a5f5c", steps=4)],
                           blocks=oriels(19.75, 13.2, 5.9))),
    # ---- the far end of 3 Maja, Wojska Polskiego
    "245150839": dict(left=dict(openings=[*row(7.2, 1.5, .8, 4.3, 6.3, frame="#6a5a50"), *row(4.5, 1.35, 1.15, 3.6, 6.9, frame="#6a5a50"), *row(1.6, 1.3, 1.2, 3.6, 6.9, frame="#6a5a50")], blocks=[left(0, 11.2, h, h + .07, "#4f4c4a") for h in (4.4, 4.95, 5.5, 6.05)])),
    "245163301": dict(right=dict(color="#d5d6d8", openings=[*row(8.5, 1.1, .95, 4.1, frame=IR), *row(7.9, 1.9, .95, 5.55, frame=IR), *row(4.8, 2.2, 1.0, 1.9, 3.7, 5.5, frame=IR), *row(1.4, 2.3, 1.0, 2.1, 4.0, frame=IR)], blocks=[
        wall(T54A, a, b, lo, hi, c, .03) for a, b, lo, hi, c in ((0, 6.3, .3, 7.9, "#a5a5a6"), (2.45, 2.75, 1.0, 7.1, "#d9b27c"), (4.25, 4.55, 1.0, 7.1, "#d9b27c"), (1.4, 2.4, 3.8, 4.75, "#d9b27c"), (3.2, 4.2, 3.8, 4.75, "#d9b27c"), (5.0, 6.1, .6, 4.75, "#8d858a"), (5.0, 6.1, 7.05, 7.8, "#8d858a"))])),
    "245163298": dict(right=dict(openings=row(1.2, 1.4, 1.1, 9.7, 11.6, frame="#8a6a4e"))),
    "245869499": dict(right=dict(openings=[*row(4.4, 1.55, 1.1, 1.4, 5.3, frame=W), *row(1.5, 1.4, 1.1, 1.4, 5.3, 11.4, frame=W), *row(.3, 2.2, .95, 10.0, color="#4a3a34", frame="#4a3a34", steps=2)])),
    "245867641": dict(right=dict(color="#b9b2a4", openings=row(4.3, 1.3, .9, 4.6, 7.4, frame=W))),
    "245865945": dict(right=dict(openings=[*row(5.1, 1.3, 1.15, 8.3, frame=W), *row(2.2, 1.35, 1.15, 8.3, frame=W)])),
    "245864589": dict(right=dict(openings=[])),
    "245867438": dict(right=dict(openings=[*row(1.6, 1.4, 1.0, 1.7, frame=W), *row(4.2, 1.35, 1.0, 3.9, frame=W)])),
    "245272662": dict(left=dict(openings=row(5.5, 1.35, 1.0, 13.0, frame=W))),
    "245851909": dict(left=dict(openings=[*row(7.4, 1.35, 1.25, 4.9, 9.2, frame=W), *row(4.6, 1.4, 1.4, 4.9, 10.7, frame=W), *row(1.5, 1.4, 1.4, 4.9, 10.7, frame=W)])),
    # ---- Koscielna (a stack stands at its depth behind the front)
    "244829136": dict(left=dict(clear=True, stacks=pane("left", 2.6, 1.5, 1.1, 4.2, 8.3) + pane("left", 5.5, 1.5, 1.1, 4.2, 8.3))),
    "244877272": dict(right=dict(stacks=[])),
    "244877273": dict(left=dict(stacks=pane("left", 1.2, 1.5, 1.2, 3.8, 8.6) + pane("left", 4.6, 1.3, 1.1, 6.2))),
    "244877274": dict(left=dict(stacks=pane("left", 1.7, 1.5, 1.35, 2.7) + pane("left", 1.7, 1.5, .95, 5.9) + pane("left", 4.7, 1.5, .95, 6.1))),
    # ---- ks. Skorupki
    "244878101": dict(left=dict(stacks=pane("left", 1.2, 2.1, 1.15, 1.6, 5.1, 9.1) + pane("left", 4.9, 2.0, 1.05, 5.2, 9.1))),
    "1085184763": dict(right=dict(stacks=pane("right", 4.9, 1.4, 1.2, 4.1))),
    "244878315": dict(left=dict(stacks=pane("left", 1.3, 1.1, .8, 6.5))),
    "244878314": dict(right=dict(stacks=pane("right", 5.2, 1.45, 1.15, 3.8, 7.1) + pane("right", 1.7, 1.95, 1.2, 9.0) + pane("right", 1.7, 1.95, 1.2, 4.2))),
    "244878766": dict(right=dict(stacks=[])), "244878765": dict(left=dict(stacks=[])), "244878769": dict(right=dict(stacks=[])), "244878772": dict(left=dict(stacks=[])),      # blind walls
    "244878773": dict(left=dict(stacks=pane("left", 4.6, .6, .8, 5.6) + pane("left", 1.2, 1.5, 1.2, 2.8))),
    "244878768": dict(left=dict(stacks=pane("left", 3.6, .8, .8, 11.0))),
    "244878782": dict(left=dict(stacks=pane("left", 1.6, 1.5, 1.3, 2.4))),
    "244878319": dict(left=dict(stacks=pane("left", 4.6, .75, .5, 4.2, 6.7))),
    # ---- Hoza
    "245151715": dict(left=dict(stacks=pane("left", 5.1, .55, .5, 3.0) + pane("left", 3.4, .85, .5, 3.5) + [dict(side="left", kind="door", at_m=3.8, width_m=.9, height_m=2.1, sill_m=.3)], blocks=[dict(rect_m=[-1.0, 0, 3.0, 4.6], from_m=2.55, to_m=2.68, color="#7a4a3c", top="#7a4a3c")]),
                      right=dict(stacks=pane("right", 5.3, .8, .5, 3.0) + pane("right", 3.8, .8, .5, 3.4), blocks=[dict(rect_m=[14.3, 15.4, 3.1, 4.7], from_m=0, to_m=2.4, color="#8d4a40", top="#6b3a34", pattern="timber"), dict(rect_m=[14.3, 15.7, 2.9, 4.9], from_m=2.4, to_m=2.55, color="#6b3a34", top="#6b3a34")])),
    "245772716": dict(right=dict(stacks=pane("right", 4.6, .9, .8, 3.6, 7.2) + pane("right", 1.3, 1.5, 1.1, 8.9))),
    "245893988": dict(left=dict(stacks=pane("left", 1.5, 1.4, 1.7, 10.4) + pane("left", 4.3, 1.4, 1.7, 10.4))),
    "245893990": dict(right=dict(stacks=pane("right", 4.5, 1.3, 1.5, 5.0) + pane("right", 1.2, 1.4, 1.2, 7.6))),
    "245893989": dict(left=dict(roof="gable", stacks=pane("left", 5.3, 1.4, 1.1, 6.6) + [dict(side="left", kind="door", at_m=7.0, width_m=1.0, height_m=2.2, sill_m=1.0)], blocks=[      # solar panels hung on the gable, a little roof over the side door
        *(x for d, y in ((5.1, 4.9), (8.2, 4.9), (3.0, 3.8), (10.0, 3.8)) for x in (dict(rect_m=[-.3, -.22, d - .9, d + .9], from_m=y, to_m=y + 1.25, color="#26395a", top="#8d9299"), dict(rect_m=[-.22, 0, d - .05, d + .05], from_m=y + .6, to_m=y + .7, color="#8d9299", top="#8d9299"))),
        dict(rect_m=[-1.1, 0, 6.0, 8.0], from_m=3.35, to_m=3.5, color="#7d4236", top="#7d4236"), dict(rect_m=[-1.2, 0, 6.2, 7.8], from_m=-.1, to_m=1.0, color="#9a968d", top="#a5a198")])),
    "245893992": dict(left=dict(stacks=pane("left", 5.2, 1.3, 1.7, 3.6, 8.3) + pane("left", 2.2, 1.3, 1.7, 3.6, 8.3))),
    # ---- Zygmuntowska
    "250105380": dict(right=dict(openings=row(1.1, 1.5, 1.4, 4.3, 7.9, surround=True) + row(4.3, 1.5, 1.4, 4.3, 7.9, surround=True))),
    "250105359": dict(left=dict(openings=row(1.4, 1.25, 1.3, 3.0, 6.9, surround=True) + row(4.2, 1.4, .9, 2.6, 7.1, surround=True) + row(6.9, 1.05, .7, 4.4, 5.6, surround=True))),
    "250105387": dict(right=dict(openings=row(1.0, 1.5, 1.2, 2.3, 7.6, surround=True) + row(4.1, 1.15, 1.2, 4.95, surround=True))),
    "250105378": dict(left=dict(openings=[])),                                                                                                  # grey boards behind a tree
    "250105362": dict(right=dict(openings=row(1.2, 1.4, 1.3, 3.1))),
    "250105360": dict(left=dict(openings=row(4.6, 1.2, .9, 3.2))),
    "250105361": dict(right=dict(openings=row(1.3, 1.25, .9, 3.1) + row(4.4, 1.2, .75, 4.8, 6.2))),
    "250105367": dict(left=dict(openings=row(1.3, 1.5, 1.1, 2.4, 6.9) + row(4.5, 1.3, 1.3, 4.65)), right=dict(openings=[])),
    "250105384": dict(left=dict(openings=row(1.0, 1.5, 1.1, 6.4) + row(4.4, 1.2, 1.0, 3.8))),
    "250105394": dict(left=dict(openings=row(1.1, 1.45, .8, 1.7) + row(4.5, .65, .4, 4.7))),
    "250115298": dict(right=dict(openings=[])),
    "439609685": dict(left=dict(openings=[]), right=dict(openings=row(1.0, 1.6, 1.1, 3.6) + row(4.3, 1.4, .95, 6.0))),
    "250115280": dict(left=dict(openings=row(.9, 1.35, 1.0, 5.4) + row(3.9, .9, .9, 2.6, frame="#f1efe8")), right=dict(openings=row(.95, 1.25, .75, 2.3, 7.0) + row(3.8, .8, .45, 4.4))),
    "250105374": dict(left=dict(openings=row(1.0, 1.5, 1.1, 3.3) + row(4.3, 1.3, 1.1, 6.4))),
    "250105393": dict(left=dict(openings=row(1.2, 1.5, .9, 5.2) + row(4.0, 1.5, .9, 5.2) + row(6.3, .6, .9, 1.6, 7.8), blocks=[                          # two stepped lozenges of white brick between the windows
        left(d - w, d + w, y0 + y, y0 + y + .09, "#e9e4d8", .03) for d, y0 in ((2.9, 4.3), (1.9, 4.6)) for w, y in ((.1, 0), (.28, .2), (.45, .4), (.28, .6), (.1, .8))])),
    "250115281": dict(right=dict(openings=row(1.2, 1.4, 1.2, 2.6, 7.2) + row(4.2, 1.5, 1.2, 2.6, 7.2) + row(6.7, .7, .8, 5.0))),
    "250115304": dict(left=dict(openings=row(4.1, 1.4, 1.2, 6.5) + row(6.2, .95, .75, 2.9, 6.2))),
    "250115306": dict(right=dict(openings=row(.9, 1.3, 1.2, 5.3)), left=dict(openings=row(3.9, 1.2, .9, 2.4))),
    "250115308": dict(left=dict(openings=[])),
    "250115296": dict(right=dict(openings=row(1.5, 1.6, 1.0, 3.1) + row(5.0, 1.2, .9, 4.6, 6.5) + row(5.0, .75, .7, 2.9, 8.0)),
                      left=dict(openings=row(1.2, 1.6, 1.0, 2.6) + row(5.0, 1.2, .9, 4.5, 6.3) + row(5.0, .7, .5, 2.9, 8.0))),
    "250115285": dict(right=dict(openings=[]), left=dict(openings=row(4.5, 1.1, .9, 5.0))),
    "250115284": dict(left=dict(openings=row(5.0, 1.2, 1.2, 4.7))),
    "250115297": dict(right=dict(openings=[])),
    "250105385": dict(right=dict(openings=row(4.3, .7, .4, 4.4, 9.2))),
    "250105391": dict(left=dict(openings=row(2.2, 2.0, .8, 3.3)), right=dict(openings=row(1.6, 1.3, 1.0, 6.0) + row(4.2, 1.2, 1.2, 4.7))),
    "250105358": dict(left=dict(openings=[]), right=dict(openings=row(1.5, 1.2, .9, 2.8, 5.8) + row(4.2, 1.1, .85, 4.25, arched=True))),
    "250105376": dict(left=dict(openings=row(4.0, 1.1, 1.0, 4.0)), right=dict(openings=row(4.4, .55, .5, 4.1))),
    "250105371": dict(right=dict(openings=row(6.2, .6, 1.2, 3.6, 9.6))),
    "250105381": dict(right=dict(openings=[])),
    "250105485": dict(right=dict(openings=[])),
    "250105382": dict(left=dict(openings=[]), right=dict(openings=row(1.6, 1.5, 1.3, 10.6) + row(4.7, 1.4, 1.2, 7.6))),
    "250105357": dict(left=dict(openings=row(1.8, 1.35, .65, 1.8, 3.1) + row(1.8, 1.35, .95, 6.5) + row(4.6, 1.3, .95, 2.4, 6.5)), right=dict(openings=row(4.6, 1.2, 1.1, 2.8))),
    "250105484": dict(left=dict(openings=row(4.6, 1.6, 1.1, 4.0, 12.1))),
    "250115286": dict(right=dict(openings=row(4.4, 1.0, 1.3, 5.05))),
    "250115295": dict(left=dict(openings=row(4.5, 1.1, .95, 5.35))),
    "250115307": dict(right=dict(openings=row(4.6, 1.2, 1.1, 4.3))),
    "250115279": dict(left=dict(openings=[])),
    "250115300": dict(right=dict(openings=[]), left=dict(openings=row(4.2, 1.2, 1.0, 3.2))),
    "250115288": dict(right=dict(openings=row(4.4, 1.0, 1.3, 5.2))),
    "250115289": dict(left=dict(openings=row(1.7, 1.2, 1.3, 2.7) + row(4.5, 1.3, 1.3, 2.7) + row(7.0, .7, .7, 1.8, 5.2))),
    "250105377": dict(right=dict(openings=row(4.2, 1.2, 1.2, 5.3))),
    "250105370": dict(right=dict(openings=row(4.4, 1.25, 1.25, 4.6))),
    # ---- Wybickiego (most side walls there stand behind trees)
    "246273488": dict(right=dict(openings=row(5.0, 1.2, 2.5, 5.6))),
    "246273829": dict(right=dict(openings=row(4.3, .6, .7, 4.3))),
    "246275412": dict(left=dict(openings=[*row(4.1, 1.3, 1.3, 3.3, 7.0, 10.7, frame="#6a423b"), *row(.4, 1.8, 2.5, 6.9, 10.5, frame="#6a423b"), *row(.1, 2.2, 1.6, 3.2, color="#6a4a3c", frame="#6a423b")])),
    "246131085": dict(right=dict(openings=[])),
    # ---- Rybacka
    "245946815": dict(left=dict(openings=[*row(4.5, 1.4, 1.15, 5.4, frame="#664035"), *row(1.1, 1.5, 1.05, 7.4, frame="#664035")]), right=dict(openings=[], color="#e3cf9f")),
    "245946820": dict(left=dict(openings=[*row(4.7, 1.45, 1.15, 2.3, 4.95), *row(1.6, 1.4, 1.1, 4.95)])),
    "245948032": dict(left=dict(openings=[*row(2.6, 1.4, 1.3, 7.4, frame="#895e48"), *row(.85, .45, .7, 4.0, frame="#895e48")])),
    # ---- Nadrzeczna
    "244854904": dict(left=dict(openings=[*row(3.8, 1.4, .85, 3.8, frame="#54302c"), *row(1.1, 1.0, 1.6, 3.8, color="#5d8a3f", frame="#54302c")]), right=dict(openings=row(3.8, 1.4, .85, 4.5, color="#6b3a35", frame="#54302c"))),
    "244854891": dict(left=dict(openings=row(4.0, .8, .6, 11.2))),
    "244854870": dict(left=dict(openings=[*row(4.6, 1.25, 1.4, 4.3, frame="#543930"), *row(4.6, .55, .45, 7.1, frame="#543930"), *row(1.25, 2.1, .9, 6.2, color="#543930"), *row(1.9, 1.4, .5, 2.3, frame="#543930")],
                                blocks=[left(3.9, 6.1, -.1, 3.6, "#cfccc4", out=1.3), dict(rect_m=[-1.34, -1.3, 4.2, 5.8], from_m=1.9, to_m=3.35, color="#543930", top="#543930"), dict(rect_m=[-1.37, -1.34, 4.3, 4.96], from_m=2.0, to_m=3.25, color="#4a555b", top="#4a555b"), dict(rect_m=[-1.37, -1.34, 5.04, 5.7], from_m=2.0, to_m=3.25, color="#4a555b", top="#4a555b")])),   # a small bay beside the porch
    "244854869": dict(left=dict(openings=[*row(3.9, 1.9, .9, 3.3, frame="#684437"), *row(.4, 2.3, 2.7, 2.8, frame="#684437")], blocks=ledge(0, 4.2, 2.6, 3.85, out=.5))),
    "244854922": dict(left=dict(roof="gable", openings=[*row(4.1, 1.15, .95, 3.8, 5.7), *row(1.5, 1.2, .95, 3.0)])),
    "1085184686": dict(left=dict(openings=[*row(4.3, 1.3, 1.9, 7.3, frame="#2f3033"), *row(1.2, 1.4, 1.9, 7.3, frame="#2f3033")])),
    "244854902": dict(left=dict(openings=[])),
    "246793165": dict(left=dict(openings=row(2.2, 1.1, .6, 3.25, 4.7, frame="#54302c"))),
    "246795341": dict(right=dict(openings=[*row(5.2, 1.15, 1.4, 10.7), *row(2.9, 1.25, 1.5, 10.7), *row(.5, 1.1, 1.4, 10.7)])),
    "244856037": dict(left=dict(openings=[*row(4.4, 1.45, 1.2, 5.2), *row(4.6, .6, .5, 7.0), *row(1.5, 1.4, 1.1, 7.3)])),
    "244856015": dict(left=dict(openings=row(1.4, .8, 1.1, 2.3))),
    "244854897": dict(left=dict(openings=[*row(4.9, .75, .55, 6.3, frame="#4d3630"), *row(1.4, 1.3, 1.6, 1.4, frame="#4d3630")])),
    "244854896": dict(left=dict(openings=[*row(4.7, 1.5, .9, 3.0), *row(1.85, 1.4, .75, 2.05, 2.95), *row(1.7, 1.5, 1.5, 6.5)])),
    "244854918": dict(left=dict(roof="gable", openings=[*row(4.1, .9, .6, 4.3), *row(1.2, 1.3, 1.0, 2.8, 5.8)])),
    "244854905": dict(left=dict(openings=row(2.3, .9, 1.2, 8.6))),
    "244854925": dict(right=dict(openings=[])),
    "244854923": dict(right=dict(openings=[*row(4.2, 1.45, 1.5, 5.2, 9.7), *row(1.5, 1.4, 1.5, 5.2, 9.7)])),
    "244854915": dict(right=dict(openings=[*row(4.6, 1.35, 1.4, 7.0, 11.2), *row(1.9, 1.4, 1.4, 7.0)])),
    # ---- Portowa, Wierzbna
    "247401204": dict(right=dict(openings=[*row(6.2, .7, 1.2, 5.6, frame="#6a423b"), *row(3.9, 1.3, .9, 5.6, frame="#6a423b"), *row(3.9, 1.3, 1.8, 8.6, frame="#6a423b"), *row(3.9, 1.3, 2.4, 2.4, frame="#6a423b"), *row(1.3, 1.3, 1.8, 2.4, frame="#6a423b")])),
    "247401270": dict(right=dict(openings=row(6.1, .45, .75, 2.5, 5.3, frame="#6a423b"))),
    # ---- Kilinskiego
    "245884134": dict(left=dict(stacks=pane("left", 1.4, 1.5, 1.0, 2.4, 5.9)), right=dict(stacks=pane("right", 1.4, 1.45, .9, 4.7) + pane("right", 4.4, .7, .7, 4.0))),
    "245936021": dict(right=dict(stacks=pane("right", 4.8, 1.1, .9, 5.0))),
    "245272605": dict(right=dict(stacks=pane("right", 5.2, 1.1, 1.2, 4.1))),
    "245946322": dict(left=dict(stacks=pane("left", 1.2, 1.5, 1.1, 3.7)), right=dict(stacks=pane("right", 1.2, 1.5, 1.1, 6.7))),
    "245946321": dict(left=dict(stacks=pane("left", 4.4, 1.2, 1.1, 3.7) + pane("left", 1.2, 1.35, 1.6, 1.9))),
    "245946334": dict(left=dict(stacks=pane("left", 1.15, 1.4, .95, 6.5) + pane("left", 4.0, 1.2, .8, 4.6))),
    "245946326": dict(left=dict(stacks=[]), right=dict(stacks=[], blocks=[dict(rect_m=[12.28, 12.36, 1.95, 3.05], from_m=.95, to_m=2.45, color="#4a3a30")])),
    "245946329": dict(right=dict(stacks=pane("right", 4.5, 1.1, 1.0, 5.4) + pane("right", 1.5, 1.2, .8, 5.3, 7.9))),
    "245946330": dict(left=dict(clear=True, stacks=[])),
    "245946323": dict(left=dict(stacks=[dict(side="left", kind="window", at_m=8.8, width_m=3.9, height_m=1.5, sills_m=[2.8, 6.0]), dict(side="left", kind="window", at_m=2.9, width_m=3.1, height_m=1.15, sills_m=[3.1, 6.2])])),
    # the day nursery towards Mlynska: a lime-green corner loggia with a glass rail, the rest of the wall blind
    "217424483": dict(right=dict(stacks=[], blocks=[
        dict(rect_m=[58.98, 59.04, .7, 6.4], from_m=4.2, to_m=7.7, color="#c3d27a"), dict(rect_m=[59.04, 59.07, 4.9, 5.8], from_m=4.3, to_m=6.5, color="#39424a"),
        dict(rect_m=[59.04, 59.10, .7, 6.4], from_m=4.2, to_m=5.2, color="#dfe6c4"), dict(rect_m=[58.98, 59.04, .7, 6.4], from_m=.45, to_m=3.6, color="#c3d27a"),
        dict(rect_m=[59.04, 59.07, 2.0, 3.0], from_m=.45, to_m=2.8, color="#39424a"), dict(rect_m=[59.04, 59.07, 3.8, 4.7], from_m=1.3, to_m=2.9, color="#4d5a62"), dict(rect_m=[59.04, 59.07, 5.3, 6.1], from_m=1.3, to_m=2.9, color="#4d5a62")])),
    # ---- Sienkiewicza
    "245895964": dict(left=dict(clear=True, stacks=pane("left", 4.1, 1.4, .95, 6.6, 4.0) + pane("left", 1.1, 1.45, .95, 7.9, 3.1))),
    "245895957": dict(left=dict(clear=True, stacks=pane("left", 4.5, 1.3, 1.1, 4.3))),
    "245895958": dict(left=dict(clear=True, stacks=pane("left", 3.9, .9, 1.25, 5.7) + pane("left", 3.7, .5, .45, 2.7)), right=dict(clear=True, stacks=pane("right", 3.8, 1.0, 1.1, 3.7))),
    "245895969": dict(right=dict(clear=True, stacks=pane("right", 4.4, 1.35, 1.05, 2.0, 5.2, 9.2) + pane("right", 7.3, 1.3, 1.05, 2.0, 5.2, 9.2) + pane("right", 10.0, 1.2, 1.0, 2.8, 8.2) + pane("right", 1.2, 1.0, 1.0, 2.0, 5.2))),
    "245895269": dict(left=dict(clear=True, stacks=pane("left", 4.9, 1.3, .8, 5.5) + pane("left", 4.15, 1.3, .8, 7.9))),
    "245895258": dict(left=dict(clear=True, stacks=pane("left", .6, .5, .65, 5.4, 3.6, 1.6))),
    "245895261": dict(left=dict(clear=True, stacks=pane("left", 3.5, 1.2, 1.5, 3.8) + pane("left", .95, 1.0, .9, 5.1))),
    "245895955": dict(left=dict(clear=True, stacks=pane("left", 4.4, 1.35, .95, 7.6, 5.3) + pane("left", 4.5, .75, .6, 9.2), blocks=corner_porch(-.2, 6.3))),
    # ---- Mlynska
    "245882884": dict(right=dict(clear=True, stacks=pane("right", 5.4, 1.1, 1.2, 3.6))),
    "245882915": dict(left=dict(clear=True, stacks=pane("left", 4.4, 1.9, .9, 4.0) + pane("left", 4.75, .5, .4, 1.9) + pane("left", 1.2, 2.1, .95, 3.2), blocks=ledge(.2, 4.0, 1.9, 4.4))),
    "245882882": dict(left=dict(clear=True, stacks=pane("left", 4.6, 1.1, 1.3, 5.4))),
    "245882917": dict(left=dict(clear=True, stacks=pane("left", 3.6, 1.5, .8, 7.6) + pane("left", 4.4, 1.1, .9, 6.1) + pane("left", 1.4, 1.4, .8, 2.0), blocks=ledge(.3, 7.6, 1.6, 3.6))),
    "245882926": dict(left=dict(clear=True, stacks=pane("left", 4.2, 1.15, .7, 5.05, 3.7) + pane("left", 1.4, 1.1, .8, 6.4, 2.1), blocks=[dict(rect_m=[.53, .6, d + e - .22, d + e + .22], from_m=1.35, to_m=2.55, color="#4a2f28", top="#4a2f28") for d in (6.4, 2.1) for e in (-.72, .72)]),
                      right=dict(clear=True, stacks=pane("right", 4.4, .65, .5, 3.9))),
    "245889949": dict(right=dict(clear=True, stacks=pane("right", 5.1, 1.4, 1.3, 3.6) + pane("right", 2.1, 1.4, 1.3, 3.6) + pane("right", .25, .4, .55, 3.1))),
    "245889960": dict(left=dict(clear="all", stacks=pane("left", 7.2, 2.1, .85, 7.4) + pane("left", 7.5, 1.3, 1.1, 5.1) + pane("left", 4.5, 1.35, 1.1, 5.1) + pane("left", 1.6, 1.35, 1.0, 5.1),
                                blocks=ledge(0, 7.4, 2.1, 7.2) + [dict(rect_m=[-1.7, 0, 5.8, 10.9], from_m=-.3, to_m=2.6, color="#5a2c25", top="#6b3a30", pattern="timber"), dict(rect_m=[-1.9, 0, 5.6, 11.1], from_m=2.6, to_m=2.72, color="#6b3a30", top="#6b3a30")])),
    # the bare gable of the house under repair: plaster fallen off in front, windows bricked or boarded
    "245889965": dict(left=dict(clear=True, stacks=pane("left", 9.5, 1.3, 1.2, 4.9) + pane("left", 5.9, 1.7, 1.2, 6.3), blocks=[dict(rect_m=[.05, .1, .1, 5.2], from_m=3.2, to_m=8.6, color="#94705c", top="#94705c", pattern="brick"), dict(rect_m=[.04, .1, .1, 3.6], from_m=0, to_m=3.2, color="#8d8b85", top="#8d8b85")]), right=dict(clear=True, stacks=[])),
    "245889961": dict(right=dict(clear=True, stacks=[])),
    "245889939": dict(left=dict(clear=True, stacks=[]), right=dict(clear=True, stacks=pane("right", 4.7, 1.0, .9, 3.9) + pane("right", 1.1, 1.6, 1.1, 1.9))),
    "245891478": dict(left=dict(clear=True, stacks=pane("left", 4.9, 1.1, .6, 9.0))),
    "245891493": dict(left=dict(clear=True, stacks=pane("left", 5.2, 1.5, 1.2, 6.6) + pane("left", 7.4, .5, .9, 6.6)), right=dict(clear=True, stacks=pane("right", 4.9, 1.3, .8, 4.9))),
    "245889962": dict(left=dict(clear=True, stacks=pane("left", 5.0, 1.05, .9, 5.6, 4.1))),
    "245889941": dict(right=dict(clear=True, stacks=pane("right", 4.95, 1.35, 1.45, 4.6) + pane("right", 5.0, .5, .45, 2.1, 7.2) + pane("right", 1.45, 1.6, 1.05, 5.8) + pane("right", 1.5, 1.2, .55, 4.25),
                                 blocks=[wall(10.8, 1.9, 3.85, .5, 2.75, "#eeeeea"), wall(10.84, 2.85, 2.89, .5, 2.75, "#9a9a96"), dict(rect_m=[10.8, 12.2, 0, 5.1], from_m=2.95, to_m=3.08, color="#3f6b52", top="#4a7a5e"),
                                         dict(rect_m=[10.8, 12.0, 1.7, 4.0], from_m=-.3, to_m=.5, color="#a9a7a0", top="#b9b7b0"), dict(rect_m=[10.8, 12.0, 4.0, 4.35], from_m=-.3, to_m=.25, color="#a9a7a0", top="#b9b7b0")])),
    "245891481": dict(left=dict(clear=True, stacks=pane("left", 5.5, .95, .65, 7.0, 5.5) + pane("left", 3.0, .95, .65, 7.0))),
    "245946325": dict(right=dict(stacks=pane("right", 4.3, 1.1, .8, 3.4))),
    "245946324": dict(left=dict(stacks=pane("left", 4.6, 1.3, 1.1, 4.7)), right=dict(stacks=pane("right", 4.6, 1.25, 1.0, 4.9) + pane("right", 1.1, 1.6, 1.0, 2.7, 6.7))),
    "245481821": dict(left=dict(openings=row(4.1, 1.05, 1.25, 5.05) + row(1.0, 1.4, 1.3, 2.98))), "244854903": dict(left=dict(openings=row(4.2, 1.1, 1.05, 7.6))),
    "245877674": dict(left=dict(openings=[])), "245877676": dict(right=dict(openings=[])), "245877215": dict(left=dict(plain=True, openings=row(10.25, 1.1, .8, 5.1, 7.1)), right=dict(plain=True, openings=row(10.25, 1.1, .8, 5.2, 7.1))),                        # blind walls
    "245166446": dict(left=dict(openings=row(1.3, 1.5, 1.2, 3.0, frame=W)), right=dict(openings=row(.1, 2.1, 1.1, 8.1, frame="#b9b4a8", color="#7a6c5c"))),
}


def _guessed(b, p, side):
    """A window of the standard set that the street modules put flat on both side walls of an estate block."""
    r = b.get("rect_m")
    edge = max(x["rect_m"][1] for x in p["bodies"])
    if not r or r[3] - r[2] > 2.5:
        return False
    return -.2 < r[0] and r[1] <= .06 if side == "left" else r[0] >= edge - .06 and r[1] < edge + .2


def _loose(b, p, side, whole=False):
    """A thin window-sized board left on a side wall by an earlier guess (`clear` in the entry takes them off; "all" takes balconies and canopies too)."""
    r = b["rect_m"]
    edge = min(x["rect_m"][0] for x in p["bodies"]) if side == "left" else max(x["rect_m"][1] for x in p["bodies"])
    if whole and (r[1] <= edge + .06 and r[0] > edge - 2 if side == "left" else r[0] >= edge - .06 and r[1] < edge + 2):
        return True
    return r[1] - r[0] < .12 and any(abs((r[0] + r[1]) / 2 - x["rect_m"][0 if side == "left" else 1]) < .3 for x in p["bodies"]) and .04 < r[3] - r[2] < 2 and .4 < b["to_m"] - b["from_m"] < 3


def _flat(p, w):
    """The window laid on the outermost wall at its depth; works in a gable as well, where a stack would find no wall."""
    ends = [b["rect_m"] for b in p["bodies"] if b["rect_m"][2] <= w["at"] <= b["rect_m"][3]]
    t, s = (min(r[0] for r in ends), -1) if w["flat"] == "left" else (max(r[1] for r in ends), 1)
    frame, glass = p["colors"].get("frame", W), (p["colors"].get("panes") or [DARK])[0]
    half, low, top = w["wide"] / 2, w["sill"], w["sill"] + w["high"]

    def slab(a, b, d0, d1, y0, y1, color):
        return dict(rect_m=[*sorted((t + s * a, t + s * b)), w["at"] + d0, w["at"] + d1], from_m=y0, to_m=y1, color=color, top=color)
    return [slab(-.02, .06, -half - .08, half + .08, low - .08, top + .08, frame), slab(.04, .085, -half, half, low, top, glass),
            slab(.07, .1, -.035, .035, low, top, frame)]


def apply(entries):
    """Lay the walls that were seen over the furnished ones."""
    for e in entries:
        seen = SIDES.get(e["target"].rsplit("-", 1)[-1])
        if not seen:
            continue
        p = e["params"]
        if e["recipe"] == "estate_block":
            p["blocks"] = [b for b in p.get("blocks") or [] if not any(_guessed(b, p, side) or (v.get("clear") and _loose(b, p, side, v["clear"] == "all")) for side, v in seen.items())]
        for side in seen.values():
            p["colors"] = p["colors"] | side.get("colors", {})
            if "roof" in side:                                      # the main roof ends in a gable here, not in a hip
                if "roofs" in p:
                    p["roofs"] = [p["roofs"][0] | dict(kind=side["roof"]), *p["roofs"][1:]]
                else:
                    p["roof"] = p["roof"] | dict(parts=[p["roof"]["parts"][0] | dict(kind=side["roof"]), *p["roof"]["parts"][1:]])
        p["blocks"] = [*(p.get("blocks") or []), *(b for side in seen.values() for b in side.get("blocks", []))]
        if e["recipe"] == "estate_block":
            p["stacks"] = [s for s in p.get("stacks") or [] if s.get("side", "front") not in seen] + [s for side in seen.values() for s in side.get("stacks", []) if "flat" not in s]
            p["blocks"] += [b for side in seen.values() for s in side.get("stacks", []) if "flat" in s for b in _flat(p, s)]
        else:
            p["facades"] = dict(p.get("facades") or {}) | {k: {a: b for a, b in v.items() if a not in ("blocks", "colors", "roof", "clear")} for k, v in seen.items()}
            p["blank"] = [b for b in p.get("blank") or [] if b not in seen]
        e["evidence"] += f" The {' and '.join(sorted(seen))} side: openings measured off Street View."
