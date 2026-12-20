"""The old water mill by the mill sluice on ul. 29 Listopada with the timber house before it, and the organist's house on Skorupki street: none of them stands any more.

The mill: a photograph of September 1964, seen on fotopolska.eu and not copied; its place and size from the aerial photographs of October 1944, where its white gable shows; the ruin left by a fire
stood until 2017 (Street View). The timber house before it: Street View of July 2012, the same photographs of 1944. The organist's house: local knowledge, told to this project, for what it was; the photograph of 26 October 1944
for its place and size; its look is estimated."""
from uzdrowisko import along
from widok import colors, house, lonlat_of

MILL_AT, MILL_FACING, W, D = (967.7, 124.1), (-.606, -.795), 28.0, 17.0
WHITE, SHEET, BOARD, DARK = "#e9e6dc", "#6c6a67", "#8b8378", "#3f464a"


def mill(ghost):
    eave, top, back_eave, back_top, step = 8.4, 14.0, 10.0, 15.6, 4.2
    front, street, yard, rear = along((0, 0), (W, 0)), along((0, D), (0, 0)), along((W, 0), (W, D)), along((W, D), (0, D))
    parts = []

    def window(w, s, y, wide, high, bars=3):
        parts.extend([w(s - wide / 2 - .12, s + wide / 2 + .12, y - .12, y + high + .12, "#f6f4ee", .06), w(s - wide / 2, s + wide / 2, y, y + high, DARK, .08), w(s - wide / 2 - .15, s + wide / 2 + .15, y - .24, y - .12, "#cfcabd", .14)])
        parts.extend(w(s - wide / 2 + wide * k / bars - .025, s - wide / 2 + wide * k / bars + .025, y, y + high, "#d8d5cb", .1) for k in range(1, bars))
        parts.append(w(s - wide / 2, s + wide / 2, y + high / 2 - .025, y + high / 2 + .025, "#d8d5cb", .1))

    for t in (4.0, 8.3, 12.5):
        window(front, t, 1.0, 1.9, 1.9, 4)
    parts.extend([front(16.2, 18.9, .1, 2.8, "#5f5a52", .08), front(17.5, 17.6, .1, 2.8, "#45413b", .11), front(16.0, 19.1, 2.8, 2.95, "#cfcabd", .14)])
    for t in (3.4, 7.8, 12.0, 16.8, 21.7, 25.2):
        window(front, t, 4.2, 1.8, 1.5, 4)
    for t in (7.0, 11.4, 16.2, 21.0):
        window(front, t, 7.8, 1.4, 1.25)
    for t in (12.3, 15.4):
        window(front, t, 10.7, 1.1, 1.05)
    for s in (1.8, 5.1, 8.4, 11.7, 15.0):
        window(street, s, 1.0, 1.1, 2.0, 2); window(street, s, 4.9, 1.1, 2.0, 2)
    for s in (2.2, 6.2, 10.2, 14.2):
        for y in (1.2, 4.4):
            window(yard, s, y, 1.3, 1.4)
    for s in (4, 9, 14, 19, 24):
        for y in (1.2, 4.4, 7.4):
            window(rear, s, y, 1.3, 1.4)
    parts.append(dict(rect_m=[0, W, 0, D], from_m=-.4, to_m=.0, color="#a9a498", top="#a9a498"))
    # the rear part of the roof stands higher: boards and a row of panes climb its edge on either side of the ridge
    ledge = along((0, step), (W, step)); rise = (back_top - back_eave) / (W / 2)
    for side in (1, -1):
        at = lambda s: W / 2 - side * (W / 2 - s)  # noqa: E731
        y = lambda s: back_eave + rise * s  # noqa: E731
        for k in range(9):
            s0, s1 = 1.2 + 1.36 * k, 1.2 + 1.36 * k + 1.14
            parts.append(ledge.shape([(at(s0), y(s0) - 1.2), (at(s1), y(s1) - 1.2), (at(s1), y(s1) - .3), (at(s0), y(s0) - .3)][::side], 0, .07, "#b9beb9" if k % 4 else DARK))
            m = (s0 + s1) / 2
            parts.append(ledge.shape([(at(m - .03), y(m) - 1.2), (at(m + .03), y(m) - 1.2), (at(m + .03), y(m) - .3), (at(m - .03), y(m) - .3)][::side], .07, .1, BOARD))
    # a low boarded wheelhouse over the sluice
    roof = dict(kind="gable", ridge="perpendicular", overhang_m=.45, color=SHEET)
    g = ghost(711, "Stary młyn wodny, ul. 29 Listopada 4a (nie istnieje)", lonlat_of(*MILL_AT), MILL_FACING, W, D, dict(
        colors=colors(WHITE, SHEET), bodies=[dict(rect_m=[0, W, 0, step], height_m=eave, plinth_m=.3, color=WHITE), dict(rect_m=[0, W, step, D], height_m=back_eave, plinth_m=.3, color=WHITE)],
        roofs=[dict(roof, rect_m=[0, W, 0, step + .1], eave_m=eave, ridge_m=top, gable=WHITE), dict(roof, rect_m=[0, W, step, D], eave_m=back_eave, ridge_m=back_top, gable=BOARD, pattern="timber_upright")], stacks=[],
        blocks=[*parts, dict(rect_m=[17, 26, D, D + 3], from_m=-.4, to_m=3.2, color="#75685a", top=SHEET, pattern="timber_upright"), *(dict(rect_m=[14 + k * 1.2, 15 + k * 1.2, -3.0, -1.6], from_m=0, to_m=.8 + .3 * (k % 2), color="#a8785a", top="#a8785a") for k in range(4))]),
        "A great white mill, said to be among the oldest buildings of the town: four rows of windows in a broad gable toward the lock, a raised rear roof with a glazed strip of boards along its edge. Seen on a photograph of September 1964 and, in plan, on the aerial "
        "photographs of October 1944; burnt later, the last walls went about 2017. The sides away from the street and the wheelhouse are estimated.")
    return g


def houses(ghost):
    tar, shingle = "#5b5248", "#6d675e"
    facing = (-.814, .581)
    return [mill(ghost),
            house(ghost, 712, "Drewniany dom przy młynie, ul. 29 Listopada 4 (rozebrany po 2017)", (942.4, 112.0), facing, 9.6, 28.0, 3.1, 7.6, "A long timber house end-on to the road before the mill, a window high in its gable, doors and steps on the long side to the lock. Street View of July 2012 shows it in green paint under corrugated sheets; a photograph of 1964 its dark shingles; "
                  "the aerial photographs of October 1944 the same roof.", wall=tar, roof=shingle, along="perpendicular", right=(3.0, 8.5, 14.5, 18.0, 23.5), left=(4, 9, 14, 19, 24), chimneys=((4.8, 9.5), (4.8, 12.0), (4.8, 20.5)), blocks=[dict(rect_m=[4.1, 5.5, -.05, 0], from_m=3.9, to_m=5.5, color="#e2ddd0", top="#e2ddd0"), dict(rect_m=[4.25, 5.35, -.08, 0], from_m=4.05, to_m=5.35, color=DARK, top=DARK)],
                  more=[*(dict(side="right", kind="door", at_m=t, width_m=1.0, height_m=2.1, sill_m=.5, steps=3) for t in (11.5, 12.9))]),
            house(ghost, 713, "Dawna organistówka, ul. ks. Skorupki (nie istnieje)", (-77.4, -66.7), (.57, .82), 20.4, 9.4, 3.1, 7.2, "The organist's house stood here, a timber house right on the street before today's parsonage (a resident's memory); the photograph of 26 October 1944 shows a roof 20 m long on the spot. Its look is estimated.",
                  wall="#75604a", roof=shingle, front=(2.2, 5.0, 7.6, 12.8, 15.4, 18.2), door=10.2, left=(2.8, 6.4), right=(2.8, 6.4), back=(3, 7, 13, 17), chimneys=((6.6, 4.7), (14.0, 4.7))),
            house(ghost, 714, "Długa szopa na placu młyna (nie istnieje)", (995.2, 104.4), (.606, .795), 6.0, 30.0, 2.8, 4.6, "A long shed on the mill yard, by the aerial photographs of October 1944.", wall="#6f675a", roof="#77736b", pattern="timber_upright", along="perpendicular"),
            corner(ghost)]


def corner(ghost):
    """The timber house on the corner of Mostowa and Nadrzeczna, an empty lot since before 2012."""
    wall, zinc, trim = "#7d5f42", "#a3a5a2", "#efe9da"
    porch = [dict(rect_m=[6.3, 9.9, -1.9, 0], from_m=-.2, to_m=2.7, color=wall, top=zinc, pattern="timber"), dict(rect_m=[6.7, 7.5, -1.94, -1.9], from_m=1.1, to_m=2.4, color=DARK, top=trim), dict(rect_m=[8.7, 9.5, -1.94, -1.9], from_m=1.1, to_m=2.4, color=DARK, top=trim),
             dict(rect_m=[7.65, 8.55, -1.95, -1.9], from_m=.4, to_m=2.4, color="#54402f", top=trim), dict(rect_m=[7.5, 8.7, -2.5, -1.9], from_m=-.2, to_m=.35, color="#9c978c", top="#a9a498"),
             dict(rect_m=[6.0, 10.2, -2.2, .1], from_m=2.7, to_m=3.9, shape="tent", plan_m=[[6.0, -2.2], [10.2, -2.2], [10.2, .1], [6.0, .1]], ridge_m=[[8.1, -2.2], [8.1, .1]], color=zinc, top=zinc)]
    shutters = [dict(rect_m=[t + s - .2, t + s + .2, -.06, 0], from_m=.95, to_m=2.25, color="#5d7a5c", top="#5d7a5c") for t in (1.9, 4.4, 11.8, 14.4) for s in (-.7, .7)]
    return house(ghost, 715, "Drewniany dom na rogu Mostowej i Nadrzecznej (nie istnieje)", (144.3, 421.4), (.81, -.586), 16.4, 8.6, 3.2, 7.1, "A handsome timber house stood on this corner (a resident's memory); the photographs of October 1944 show its roof of bright sheets, 16 m long beside Mostowa street. "
                 "Street View of 2012 has an empty lot. The porch, the shutters and the colours are estimated.", wall=wall, roof=zinc, front=(1.9, 4.4, 11.8, 14.4), left=(2.6, 6.0), right=(2.6, 6.0), back=(3, 7, 12), chimneys=((8.4, 4.6),), blocks=(*porch, *shutters))
