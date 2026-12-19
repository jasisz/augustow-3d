"""Side walls as they are: openings read off Street View (September 2024 unless noted) for every house whose side shows from a street.
Places and sizes were computed from the pictures with each wall's mapped length as the scale; visual reference only, nothing copied.
Metres run from the wall's left end as seen from outside."""

W, D, BR = "#f1efe8", "#4a3a32", "#6b4038"
DARK, ARCH, BOARD = "#4d5a62", "#a0694c", "#6e3f35"


def left(d0, d1, low, high, color, out=.035, **more):
    """The same on the left-hand wall, at t = 0."""
    return dict(rect_m=[-out, 0, d0, d1], from_m=low, to_m=high, color=color, top=color, **more)


def wall(t, d0, d1, low, high, color, out=.04, **more):
    """A painted or applied panel on the right-hand wall, whose plane lies at t."""
    return dict(rect_m=[t, t + out, d0, d1], from_m=low, to_m=high, color=color, top=color, **more)


def row(sill, high, wide, *at, **more):
    return [dict(at_m=m, width_m=wide, sill_m=sill, height_m=high, **more) for m in at]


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
    "244949313": dict(right=dict(openings=row(1.6, 1.8, 1.2, 2.9, 8.8, surround=True), blocks=[                    # the Hoża side: a room and a balcony in the boarded gable over the shop door
        wall(12.7, .2, 11.2, 3.9, 5.2, BOARD, pattern="timber"), wall(12.7, 1.6, 9.8, 5.2, 6.2, BOARD, pattern="timber"), wall(12.7, 3.0, 8.4, 6.2, 7.2, BOARD, pattern="timber"),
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
        left(0, 18.5, .9, 4.1, "#b98f6c"), left(0, 18.5, 0, .9, "#5f4038", .06), left(.2, 5.4, 4.1, 7.2, "#d8b495"), left(11.4, 18.3, 4.1, 7.0, "#d8b495")])),
    "245150838": dict(left=dict(openings=[*row(6.9, 1.3, .9, 5.1, frame=W), *row(4.4, 1.4, 1.05, 7.4, frame=W), *row(4.6, 1.1, .7, 3.6, frame=W)]), right=dict(color="#cfcdb8", openings=row(6.7, 1.4, .95, 6.2, frame=W))),
    "245150841": dict(left=dict(openings=[*row(4.5, 1.7, 1.15, 7.5, frame=W), *row(1.5, 1.5, 1.15, 7.5, frame=W)])),
    "245877674": dict(left=dict(openings=[])), "245877676": dict(right=dict(openings=[])), "245877215": dict(right=dict(openings=[])),                        # blind walls
    "245166446": dict(left=dict(openings=row(1.3, 1.5, 1.2, 3.0, frame=W)), right=dict(openings=row(.1, 2.1, 1.1, 8.1, frame="#b9b4a8", color="#7a6c5c"))),
}


def apply(entries):
    """Lay the walls that were seen over the furnished ones."""
    for e in entries:
        seen = SIDES.get(e["target"].rsplit("-", 1)[-1])
        if not seen:
            continue
        p = e["params"]
        p["blocks"] = [*(p.get("blocks") or []), *(b for side in seen.values() for b in side.get("blocks", []))]
        if e["recipe"] == "estate_block":
            p["stacks"] = [s for s in p.get("stacks") or [] if s.get("side", "front") not in seen] + [s for side in seen.values() for s in side.get("stacks", [])]
        else:
            p["facades"] = dict(p.get("facades") or {}) | {k: {a: b for a, b in v.items() if a != "blocks"} for k, v in seen.items()}
            p["blank"] = [b for b in p.get("blank") or [] if b not in seen]
        e["evidence"] += f" The {' and '.join(sorted(seen))} side: openings measured off Street View."
