"""Shapes shared by the streets of plain houses: the low house under a gable roof, the two-storey cube, porch roofs, spruces."""


def pitched(t, half, low, rise, d0, d1, color, top, layers=12):
    """A little gable roof over a porch, its ridge running back from the street: thin layers in the roof's colour, the wall's colour only in the gable face."""
    step = rise / layers
    out = []
    for k in range(layers):
        w, y0, y1 = half * (1 - k / layers) + .02, round(low + step * k, 3), round(low + step * (k + 1) + .01, 3)
        if color == top:
            out.append(dict(rect_m=[round(t - w, 3), round(t + w, 3), d0, d1], from_m=y0, to_m=y1, color=color, top=top))
            continue
        out.append(dict(rect_m=[round(t - w, 3), round(t + w, 3), round(d0 + .03, 3), d1], from_m=y0, to_m=y1, color=top, top=top))
        face = w - .16 - .5 * half / layers
        if face > .06:
            out.append(dict(rect_m=[round(t - face, 3), round(t + face, 3), d0, round(d0 + .04, 3)], from_m=y0, to_m=y1, color=color, top=color))
    return out


def deeper(d, blocks):
    """The same blocks on a wall that stands d metres behind the front."""
    return [dict(b, rect_m=[*b["rect_m"][:2], b["rect_m"][2] + d, b["rect_m"][3] + d]) for b in blocks]


def spruce(t, d, high, half, dark="#2f4a2c", light="#3d5c38"):
    """A garden spruce: tiers of boughs, each wider at its foot than the one above."""
    n = max(5, round(high / .55))
    out = [dict(rect_m=[t - .12, t + .12, d - .12, d + .12], from_m=-.2, to_m=.6, color="#5a4636", top="#5a4636")]
    for k in range(n):
        wide = half * (1 - k / n) + .08
        for j, share in enumerate((1.0, .72)):
            low = .35 + (high - .35) * (k + .5 * j) / n
            out += [dict(rect_m=[t - wide * share * a, t + wide * share * a, d - wide * share * b, d + wide * share * b], from_m=round(low, 3), to_m=round(low + (high - .35) / n * .55, 3), color=dark, top=light) for a, b in ((1, .6), (.6, 1))]
    return out


def boards(color, gaps, low=.3, high=1.0):
    """A skirt of upright boards under the windows."""
    return [dict(rect_m=[a, b, -.05, 0], from_m=low, to_m=high, color=color, top=color) for a, b in gaps]


def shapes(town, street):
    """`low` and `cube` for one street; `town` comes from market.writers."""
    def low(way, no, name, seen, wall, roof, wins, door=None, eave=3.5, width=1.0, high=1.5, sill=1.1, plinth=.45, steps=1, dormers=(), chimneys=(), blocks=(), door_color="#5a3a2c", gables=(), balconies=(), **colors):
        more = {k: colors.pop(k) for k in ("walls", "facades", "annexes", "drop", "ground_walls", "anchors") if k in colors}
        base, plinth = ("#8f8b84", plinth) if not isinstance(plinth, str) else (plinth, .45)
        roof_d = dict(dormers=[dict(t_m=t, width_m=w, height_m=1.2, up=.12, kind="gable", color=c) for t, w, c in dormers])
        if "parts" in colors:
            roof_d["parts"] = colors.pop("parts")
        base = colors.pop("plinth_color", base)
        groups = {}
        for b in wins:
            t, w = b if isinstance(b, tuple) else (b, width)
            groups.setdefault(w, []).append(t)
        town(way, f"{name}, ul. {street} {no}".strip(), seen, dict(dict(wall=wall, trim=wall, plinth=base, roof=roof, door=door_color, glass="#55626a", stone="#a5a198"), **colors), eave_m=eave, plinth_m=plinth, roof=roof_d,
             storeys=[dict(sill_m=sill, height_m=high, width_m=w, bays_t_m=ts) for w, ts in groups.items()],
             front=dict(doors=[dict(t_m=t, width_m=1.05, height_m=2.15, steps=steps) for t in (door if isinstance(door, (list, tuple)) else [door] if door is not None else [])], gables=list(gables), balconies=list(balconies)),
             **({"chimneys": [dict(t_m=t, d_m=d, top_m=top, size_m=[1.2, .6]) for t, d, top in chimneys]} if chimneys else {}), blocks=list(blocks), **more)

    def cube(way, no, seen, wall, wins, eave, door=None, roof_color="#54514e", top=None, plinth=.9, plinth_color="#8d8b86", trim="#b5afa1", balconies=(), blocks=(), steps=3, width=1.5, high=1.45, parts=None, storeys=None, name="Dom", **more):
        colors = dict(dict(wall=wall, trim=trim, plinth=plinth_color, roof=roof_color, frame="#f3f2ec", door=more.pop("door_color", "#5a3a30"), glass="#5d6b74", rail="#4d4a48", stone="#a5a198"), **{k: more.pop(k) for k in ("rail", "side", "frame", "surround", "gable", "chimney") if k in more})
        town(way, f"{name}, ul. {street} {no}".strip(), seen, colors, eave_m=eave, plinth_m=plinth, roof=dict(dormers=[], **({"parts": parts} if parts else {"parts": [dict(kind="hip", ridge="parallel", ridge_m=top)]} if top else {})),
             storeys=storeys or [dict(sill_m=s, height_m=high, width_m=width, bays_t_m=ts) for s, ts in wins], front=dict(doors=[dict(t_m=door, width_m=1.1, height_m=2.2, steps=steps)] if door is not None else [], balconies=list(balconies)), blocks=list(blocks), **more)

    return low, cube


def twins(town, street):
    """Half of a pair of the seventies: a windowed ground floor, two storeys of rooms above, long balconies, small windows under a low roof."""
    from maja import flat_opening
    from market import foliage, rail

    def half(way, no, wide, deep, seen, wall, base, first=None, wins=(), width=1.8, balconies=(), metal="#5a453f", slab="#c9c4b8", planks=None, posts=None, roofing="#7a5a4d", attic=True, over=.5, green=(), eave=8.9, canopy=False, frame="#f1efe8", trim=None,
             ground=None, ground_wins=None, stairs=None, back=None, name="Dom bliźniaczy", sills=(3.65, 6.35), ground_high=(.9, 2.0), blocks=(), leaves=("#5f8a35", "#6f9a42", "#527a2f", "#7aa04a"), glass="#4d5a62", **more):
        extra = []
        for t0, t1, levels in balconies:
            for y in levels:
                extra.append(dict(rect_m=[t0, t1, -1.25, 0], from_m=y - .2, to_m=y, color=slab, top=slab))
                if planks:
                    extra += [dict(rect_m=[t0, t1, -1.27, -1.22], from_m=y + .12 + .3 * k, to_m=y + .34 + .3 * k, color=planks, top=planks) for k in range(3)]
                    extra += [dict(rect_m=[t, t + .05, -1.25, 0], from_m=y + .12 + .3 * k, to_m=y + .34 + .3 * k, color=planks, top=planks) for k in range(3) for t in (t0, t1 - .05)]
                else:
                    extra += rail(t0, t1, -1.22, y, .95, metal, .17, ends=1.2)
            if posts:
                n = max(2, round((t1 - t0) / 3) + 1)
                extra += [dict(rect_m=[t - .05, t + .05, -1.25, -1.15], from_m=0, to_m=8.4 if canopy else max(levels), color=posts, top=posts) for k in range(n) for t in [t0 + .06 + (t1 - t0 - .12) * k / (n - 1)]]
            if canopy:
                extra.append(dict(rect_m=[t0 - .2, t1 + .2, -1.6, 0], from_m=8.35, to_m=8.5, color=roofing, top=roofing))
        for t0, t1, y0, y1 in green:
            extra += foliage([(t0, t1, y0, y1)], d=-1.25, size=.42, colors=leaves)
        if first:
            edges = sorted(w for t in wins for w in (t - width / 2, t + width / 2))
            spans = [(0, edges[0])] + [(edges[i], edges[i + 1]) for i in range(1, len(edges) - 1, 2)] + [(edges[-1], wide)] if edges else [(0, wide)]
            extra += [dict(rect_m=[0, wide, -.02, 0], from_m=a, to_m=b, color=first, top=first) for a, b in ((3.0, 3.6), (5.15, 5.8))] + [dict(rect_m=[a, b, -.02, 0], from_m=3.6, to_m=5.15, color=first, top=first) for a, b in spans if b - a > .05]
        if attic:
            extra += [x for t in wins for x in flat_opening(t, .7, 8.1, 8.45, glass, trim or wall)]
        if stairs:
            t0, toward, color = stairs
            extra += [dict(rect_m=sorted((t0 + toward * .3 * k, t0 + toward * .3 * (k + 1))) + [.4, 1.5], from_m=-.1, to_m=2.8 - .2 * k, color=color, top=color) for k in range(13)]
            extra += [dict(rect_m=sorted((t0 + toward * .3 * k, t0 + toward * .3 * (k + 1))) + [.4, .45], from_m=3.6 - .2 * k, to_m=3.66 - .2 * k, color=metal, top=metal) for k in range(13)]
        shapes_ = [*(x for t in (wins if ground_wins is None else ground_wins) for x in flat_opening(t, width * .95, *ground_high, glass, frame)), *extra, *blocks]
        roofs = [dict(kind="gable", ridge="parallel", ridge_m=eave + .8, rect_m=[0, wide, 0, deep], overhang_m=over)]
        if back:  # (from, to, how far): that stretch of the front stands back, with all that is painted on it
            b0, b1, step = back
            near = [0, b0] if b0 > 0 else [b1, wide]
            roofs = [{**roofs[0], "rect_m": [0, wide, step, deep]}, dict(kind="flat", ridge="parallel", ridge_m=eave + .1, eave_m=eave, rect_m=[*near, 0, step])]
            flat, shapes_ = [x for x in shapes_ if x["rect_m"][3] == 0 and x["rect_m"][2] > -.2], [x for x in shapes_ if not (x["rect_m"][3] == 0 and x["rect_m"][2] > -.2)]
            for x in flat:
                t0, t1, d0, d1 = x["rect_m"]
                shapes_ += [{**x, "rect_m": [lo, hi, d0 + by, d1 + by]} for lo, hi, by in ((max(t0, near[0]), min(t1, near[1]), 0), (max(t0, b0), min(t1, b1), step)) if hi - lo > .04]
        town(way, f"{name}, ul. {street} {no}", seen, dict(wall=wall, side=more.pop("side", wall), trim=trim or wall, plinth=base, roof=roofing, frame=frame, door=more.pop("door_color", "#5a3a30"), glass=glass, rail=metal, stone="#a5a198"), eave_m=eave, plinth_m=ground if ground is not None else 2.6, drop=("annexes", *more.pop("drop", ())),
             roof=dict(dormers=[], parts=roofs), storeys=[dict(sill_m=s, height_m=h, width_m=width, bays_t_m=list(wins)) for s, h in [(y, 1.45) for y in sills]] if wins else [], front=dict(doors=[]),
             blocks=shapes_, **more)

    return half


def kit():
    """Colours and the small parts most streets share: windows, lofts, loggias, rails, fences and steps."""
    from maja import flat_opening
    from market import rail

    G, W, B = "#4d5a62", "#f1efe8", "#2f3033"
    vine = ("#4f7a2f", "#5f8a35", "#6f9a42", "#456b2a")

    def ridge(top, w, d0, d1, over=.45, **more):
        return dict(kind="gable", ridge="parallel", ridge_m=top, rect_m=[0, w, d0, d1], overhang_m=over, **more)

    def loft(t0, t1, y0, y1, wall, roof, wins, frame=W, d=.5, deep=3.6, pattern=None):
        """A flat-topped room standing in the roof, its windows as (t, width, from, to)."""
        box = dict(rect_m=[t0, t1, d, d + deep], from_m=y0, to_m=y1, color=wall, top=roof)
        if pattern:
            box["pattern"] = pattern
        return [box, dict(rect_m=[t0 - .25, t1 + .25, d - .35, d + deep], from_m=y1, to_m=y1 + .16, color=roof, top=roof)] + deeper(d, [x for t, w, a, b in wins for x in flat_opening(t, w, a, b, G, frame)])

    def terrace(t0, t1, level, deep, slab, bars, d=0, step=.16, planks=False):
        """A balcony or a terrace rail in front of a loft."""
        out_ = [dict(rect_m=[t0, t1, d - deep, d + .1], from_m=level - .18, to_m=level, color=slab, top=slab)]
        if planks:
            return out_ + [dict(rect_m=r, from_m=level + .1 + .3 * k, to_m=level + .3 + .3 * k, color=bars, top=bars) for k in range(3) for r in ([t0, t1, d - deep, d - deep + .05], [t0, t0 + .05, d - deep, d], [t1 - .05, t1, d - deep, d])]
        return out_ + rail(t0, t1, d - deep + .05, level, .95, bars, step, ends=deep - .1)

    def pickets(t0, t1, d, color, high=1.3, step=.2):
        return [dict(rect_m=[round(t0 + step * k, 2), round(t0 + step * k + step * .7, 2), d - .05, d], from_m=0, to_m=high, color=color, top=color) for k in range(int((t1 - t0) / step))]

    def steps(t0, t1, top, n, color, d=0.0):
        return [dict(rect_m=[t0, t1, d - .3 * (k + 1), d], from_m=-.1, to_m=round(top * (1 - k / n), 2), color=color, top=color) for k in range(n)]

    def wins(*spec, frame=W, d=0.0):
        out_ = [x for t, w, a, b in spec for x in flat_opening(t, w, a, b, G, frame)]
        return deeper(d, out_) if d else out_

    def hip(top, w, d0, d1, over=.5, way="parallel"):
        return dict(kind="hip", ridge=way, ridge_m=top, rect_m=[0, w, d0, d1], overhang_m=over)

    def loggia(t0, t1, y, high, back, slab, bars, frame=W, deep=.9, planks=False, pane=.55):
        """A recess in the upper wall: a darker field with a French window behind a rail."""
        m, w = (t0 + t1) / 2, (t1 - t0) * pane
        return [dict(rect_m=[t0, t1, -.03, 0], from_m=y, to_m=y + high, color=back, top=back), *deeper(-.03, flat_opening(m, w, y + .05, y + high - .35, G, frame)), *terrace(t0 - .1, t1 + .1, y, deep, slab, bars, planks=planks)]

    def piers(t0, t1, d, gap, color, cap, panel, high=1.5, slats=6):
        """A street wall: square piers with slatted panels between them."""
        n = max(1, round((t1 - t0) / gap)); s = (t1 - t0) / n
        return [x for k in range(n + 1) for x in [dict(rect_m=[round(t0 + s * k - .2, 2), round(t0 + s * k + .2, 2), d - .2, d + .2], from_m=-.1, to_m=high, color=color, top=cap), dict(rect_m=[round(t0 + s * k - .25, 2), round(t0 + s * k + .25, 2), d - .25, d + .25], from_m=high, to_m=high + .1, color=cap, top=cap)]] \
            + [dict(rect_m=[round(t0 + s * k + .2, 2), round(t0 + s * (k + 1) - .2, 2), d - .12, d + .12], from_m=-.1, to_m=.35, color=color, top=color) for k in range(n)] \
            + [dict(rect_m=[round(t0 + s * k + .2, 2), round(t0 + s * (k + 1) - .2, 2), d - .03, d + .03], from_m=round(.42 + (high - .5) / slats * j, 2), to_m=round(.42 + (high - .5) / slats * (j + .78), 2), color=panel, top=panel) for k in range(n) for j in range(slats)]

    return G, W, B, vine, ridge, loft, terrace, pickets, steps, wins, hip, loggia, piers
