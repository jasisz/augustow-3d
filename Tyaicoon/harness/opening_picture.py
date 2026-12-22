# SPDX-License-Identifier: GPL-3.0-or-later
"""Draw the small picture an opening starts with from photographs of the model (docs/PRESENTATION.md, "One window").

    python -m harness.opening_picture CAPTURE_DIR --out picture.json [--first X,Y]

game/scripts/opening-capture.mjs photographs one shot of the built scene. This turns the photographs into a few dozen flat
shapes: every shape is one plane of one colour of the model, with the colour it has at six heights of the sun, dry and under
snow. Trees are shapes of their own, leafy and bare. Lit windows are listed in the order in which they come on. The page draws
the shapes for its own hour and season before anything has loaded (game/src/opening-page.js), from the same camera the live
scene starts at.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage, sparse
from scipy.sparse.csgraph import connected_components
from shapely import unary_union
from shapely.geometry import box

NEAR_M = 42  # shapes nearer than this move on their own when the camera rises
COLOURS = 20
PALETTE = 60
BEHIND = 60  # pixels
SIXTY_FOUR = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


class Capture:
    def __init__(self, folder):
        self.folder = Path(folder)
        meta = json.loads((self.folder / "shot.json").read_text())
        self.shot, self.fov, self.sun = meta["shot"], meta["fov"], meta["sun"]
        self.width, self.height = meta["size"]

    def picture(self, name):
        return np.asarray(Image.open(self.folder / f"{name}.png").convert("RGB")).astype(np.float32)

    def geometry(self, name):
        data = np.fromfile(self.folder / f"{name}.f32", np.float32).reshape(self.height, self.width, 4)[::-1]
        return data[..., :3], data[..., 3]

    def points(self, depth):
        """The place of every pixel in metres from the camera, x east, y up, z south."""
        h, t = np.radians(self.shot["heading"]), np.radians(self.shot["tilt"])
        forward = np.array([np.sin(h) * np.cos(t), np.sin(t), -np.cos(h) * np.cos(t)])
        right = np.array([np.cos(h), 0, np.sin(h)])
        up = np.cross(right, forward)
        k = np.tan(np.radians(self.fov / 2)) / (self.height / 2)
        y, x = np.mgrid[0 : self.height, 0 : self.width]
        x, y = (x + 0.5 - self.width / 2) * k, (self.height / 2 - y - 0.5) * k
        return depth[..., None] * (forward + x[..., None] * right + y[..., None] * up)


def smooth(image, size=5):
    return ndimage.median_filter(image, size=(size, size, 1))


def cluster(colours, count, rounds=12):
    """Plain k-means from evenly spread seeds: the same picture gives the same shapes on every run."""
    order = colours[np.argsort(colours @ np.array([0.3, 0.6, 0.1]))]
    seeds = order[np.linspace(0, len(order) - 1, count).astype(int)]
    for _ in range(rounds):
        nearest = np.argmin(((colours[:, None] - seeds[None]) ** 2).sum(-1), 1)
        seeds = np.array([colours[nearest == i].mean(0) if (nearest == i).any() else seeds[i] for i in range(count)])
    return seeds


def palette(rows, weight, count):
    """Rows far apart from each other, the largest regions first, then the mean of what is nearest to each."""
    picked = [int(np.argmax(weight))]
    distance = ((rows - rows[picked[0]]) ** 2).sum(-1)
    while len(picked) < min(count, len(rows)) and distance.max() > 36 * 16:
        picked.append(int(np.argmax(distance * np.sqrt(weight))))
        distance = np.minimum(distance, ((rows - rows[picked[-1]]) ** 2).sum(-1))
    seeds = rows[picked]
    nearest = np.argmin(((rows[:, None] - seeds[None]) ** 2).sum(-1), 1)
    return np.array([np.average(rows[nearest == i], axis=0, weights=weight[nearest == i]) if (nearest == i).any() else seeds[i] for i in range(len(seeds))])


def nearest_seed(image, seeds):
    flat = image.reshape(-1, 3)
    out = np.empty(len(flat), np.int32)
    for i in range(0, len(flat), 200000):
        out[i : i + 200000] = np.argmin(((flat[i : i + 200000, None] - seeds[None]) ** 2).sum(-1), 1)
    return out.reshape(image.shape[:2])


def joined(same_x, same_y):
    """Label connected pixels, given which horizontal and vertical neighbours belong together."""
    h, w = same_y.shape[0] + 1, same_x.shape[1] + 1
    index = np.arange(h * w).reshape(h, w)
    a = np.concatenate([index[:, :-1][same_x], index[:-1][same_y]])
    b = np.concatenate([index[:, 1:][same_x], index[1:][same_y]])
    _, labels = connected_components(sparse.coo_matrix((np.ones(len(a), bool), (a, b)), (h * w, h * w)), directed=False)
    return labels.reshape(h, w)


def drop_small(labels, least, sky):
    """Give the pixels of small regions to the nearest region that stays, never the sky's to a building or the other way
    round, so that spires keep their points. `least` is an area for each pixel."""
    lost = np.bincount(labels.ravel())[labels] < least
    out = labels.copy()
    for side in (sky, ~sky):
        where = ndimage.distance_transform_edt(lost | ~side, return_distances=False, return_indices=True)
        out[side] = labels[tuple(where)][side]
    return out


def outline(mask):
    """The region as polygons along the edges of its pixels."""
    boxes = []
    rows = np.flatnonzero(mask.any(1))
    for y in rows:
        edge = np.flatnonzero(np.diff(np.concatenate([[0], mask[y].view(np.int8), [0]])))
        boxes += [box(a, y, b, y + 1) for a, b in edge.reshape(-1, 2)]
    shape = unary_union(boxes)
    return list(shape.geoms) if hasattr(shape, "geoms") else [shape]


def path(ring, grid=1):
    points = [(round(x / grid), round(y / grid)) for x, y in ring.coords[:-1]]
    points = [p for i, p in enumerate(points) if p != points[i - 1]]
    if len(points) < 3:
        return ""
    out, (px, py) = "", (0, 0)
    for i, (x, y) in enumerate(points):
        dx, dy = x - px, y - py
        out += ("M" if i == 0 else "l" if i == 1 else "" if dx < 0 else " ") + f"{dx}" + ("" if dy < 0 else " ") + f"{dy}"
        px, py = x, y
    return out + "z"


def drawn(mask, tolerance, holes=0, grid=1):
    text, area = "", 0
    for polygon in outline(mask):
        simple = polygon.simplify(tolerance)
        text += path(simple.exterior, grid)
        area += box(*simple.bounds).area
        text += "".join(path(r, grid) for r in simple.interiors if holes and box(*r.bounds).area >= holes)
    return text, area


def code(colour):
    return "".join(SIXTY_FOUR[int(min(63, max(0, round(float(c) / 255 * 63))))] for c in colour)


def between_lights(row, i):
    """The colour of a row at its i-th light, 0 to 255 for red, green and blue."""
    return [round(SIXTY_FOUR.index(c) / 63 * 255) for c in row[3 * i : 3 * i + 3]]


def middle(image, mask):
    return np.median(image[mask], 0)


def lights(capture):
    """How bright the warm lights of the night photographs are, and in what colour, and where the tubes of neon are."""
    night = [capture.picture(name) for name in ("dry-0", "dry-1", "dry-2", "snow-0", "snow-1", "snow-2")]
    reds = np.array([np.where(p[..., 2] < p[..., 0], p[..., 0], 0) for p in night])
    colour = np.take_along_axis(np.array(night), reds.argmax(0)[None, ..., None], 0)[0]
    bright, green = reds.max(0), colour[..., 1]
    # Tubes are thin and light, on a wall that glows in their colour.
    tube = (bright > 228) & (green < 0.8 * bright) & (green > 0.36 * bright)
    return bright, colour, tube if tube.sum() > 40 else np.zeros_like(tube)


def floodlit(capture, depth):
    """Walls far off that stand in the light of floodlights at every hour of the night: bright, not
    blue as the night is, and wider than a window."""
    night = [capture.picture(name) for name in ("dry-0", "dry-1", "dry-2", "snow-0", "snow-1", "snow-2")]
    bright = np.all([(p.max(-1) > 76) & (p[..., 0] > 0.86 * p[..., 2]) for p in night], 0) & (depth >= NEAR_M)
    solid = ndimage.binary_opening(bright, iterations=4)
    if solid.sum() < 900:
        return np.zeros_like(bright)
    return ndimage.binary_closing(bright & ndimage.binary_dilation(solid, iterations=9), iterations=3) & (depth >= NEAR_M)


def shapes(capture):
    normal, depth = capture.geometry("plain")
    sky = depth <= 0
    points = capture.points(depth)
    dry = [capture.picture(f"dry-{i}") for i in range(6)]
    snow = [capture.picture(f"snow-{i}") for i in range(6)]
    # Lit panes are drawn on their own (windows below). Here every pane is dark glass.
    glass = [np.array(c) for c in ((0.13, 0.17, 0.29), (0.17, 0.22, 0.36), (0.24, 0.28, 0.40), (0.38, 0.38, 0.44))]
    for days in (dry, snow):
        for i, tint in enumerate(glass):
            lit = (days[i][..., 0] > 140) & (days[i][..., 0] > days[i][..., 2] + 12) & (depth > 0) & (depth < 400)
            lit = ndimage.binary_dilation(ndimage.binary_opening(lit) & (days[i].sum(-1) > dry[5].sum(-1) * 1.15), iterations=1)
            days[i][lit] = 120 * tint
    # Floodlights come on too (windows below). Before that a floodlit wall is as dark as others of its colour.
    if (flood := floodlit(capture, depth)).any():
        plain = ~sky & ~flood & (depth > 20)
        for i, days in [(i, days) for days in (dry, snow) for i in range(3)]:
            bright = plain & (dry[5].min(-1) > 110) & (days[i].max(-1) < 118)
            share = np.median(days[i][bright] / dry[5][bright], 0) if bright.sum() > 200 else np.array([0.24, 0.31, 0.52])
            days[i][flood] = dry[5][flood] * share
    noon = smooth(dry[5])
    seeds = cluster(noon[~sky][::37], COLOURS)
    tone = np.where(sky, -1, nearest_seed(noon, seeds))

    def flat(a, b):
        same = (tone[a] == tone[b]) & (sky[a] == sky[b])
        gap = np.abs(((points[a] - points[b]) * normal[a]).sum(-1))
        turned = (normal[a] * normal[b]).sum(-1)
        far = np.maximum(depth[a], 1)
        return same & (sky[a] | ((turned > 0.95) & (gap < 0.02 * far**0.5 + 0.004 * far)) | (far > 160))

    every = slice(None)
    labels = joined(flat((every, slice(None, -1)), (every, slice(1, None))), flat((slice(None, -1), every), (slice(1, None), every)))
    # What a phone shows is kept in more detail than the edges of a wide screen.
    x = np.abs(np.arange(capture.width) - capture.width / 2) / capture.height
    near = ndimage.median_filter((depth < NEAR_M).astype(np.uint8), 5).astype(bool) & ~sky
    least = np.where(near, 110, 44) * np.where(x < 0.33, 1, 8)[None]
    labels = drop_small(labels, np.where(sky, 200, least), sky)
    # The wall round a neon sign is one wall: the sign comes on by itself.
    if (tube := lights(capture)[2]).any():
        glow = ndimage.binary_dilation(tube, iterations=9)
        glow = ndimage.binary_closing(glow, iterations=9) & ~sky
        where = ndimage.distance_transform_edt(glow | sky, return_distances=False, return_indices=True)
        labels[glow] = labels[tuple(where)][glow]
    # One row of colours for each region, then a common palette of rows: neighbours of one row become one shape.
    ids, labels = np.unique(labels, return_inverse=True)
    labels = labels.reshape(sky.shape)
    rows = np.concatenate([[ndimage.median(p[..., c], labels, np.arange(len(ids))) for c in range(3)] for p in dry + snow]).T
    size = np.bincount(labels.ravel())
    seeds = palette(rows, size, PALETTE)
    tone = np.argmin(((rows[:, None] - seeds[None]) ** 2).sum(-1), 1)[labels]
    key = np.where(sky, -1, tone * 2 + near)
    labels = joined(key[:, 1:] == key[:, :-1], key[1:] == key[:-1])
    labels = drop_small(labels, np.where(sky, 200, least * 1.3), sky)
    close = {label: near[labels == label].mean() > 0.5 for label in np.unique(labels[~sky])}
    front = np.isin(labels, [label for label, value in close.items() if value]) & ~sky
    # What lies far goes on a little way behind what stands close, which moves away first.
    away, where = ndimage.distance_transform_edt(front, return_indices=True)
    behind = np.where(front & (away < BEHIND), labels[tuple(where)], np.where(front, -1, labels))
    behind_sky = np.where(front, sky[tuple(where)], sky)
    result = []
    for label, value in close.items():
        mask = (labels == label) & ~sky if value else (behind == label) & ~behind_sky
        text, area = drawn(mask, 1.5 if value else 1.05)
        if text:
            result.append(dict(near=value, area=area, path=text, colours=int(np.bincount(tone[(labels == label) & ~sky]).argmax())))
    # The ground between here and there, for whatever is uncovered below.
    level = (np.abs(normal[..., 1]) > 0.95) & (depth > 12) & (depth < 110) & (points[..., 1] < -capture.shot["height"] + 1.5)
    ground = int(np.bincount(tone[level]).argmax()) if level.any() else result[0]["colours"]
    used = sorted({r["colours"] for r in result} | {ground})
    table = ["".join(code(seeds[i][k : k + 3]) for k in range(0, 36, 3)) for i in used]
    for r in result:
        r["colours"] = used.index(r["colours"])
    result.sort(key=lambda r: (r["near"], -r["area"]))
    return result, table, used.index(ground), depth


def windows(capture, depth, first):
    """Panes lit in any night photograph, grouped to windows, in the order in which they come on."""
    bright, colour, tube = lights(capture)
    lit = (bright > 150) & (depth > 0)
    tube = tube & (depth > 0)
    flood = floodlit(capture, depth)
    wall = ndimage.binary_dilation(tube, iterations=3) | (colour[..., 1] < 0.62 * colour[..., 0]) | ndimage.binary_dilation(flood, iterations=10)
    lit &= ~wall
    panes, count = ndimage.label(lit)
    groups, _ = ndimage.label(ndimage.binary_dilation(lit, iterations=4))
    points = capture.points(depth)
    found = {}
    for i in range(1, count + 1):
        mask = panes == i
        away = float(np.median(depth[mask]))
        if mask.sum() < (24 if away < NEAR_M else 5):
            continue
        text, _ = drawn(mask, 1.0)
        if not text:
            y, x = np.argwhere(mask).mean(0)
            text = f"M{round(x) - 1} {round(y) - 1}h2v3h-2z"
        group = found.setdefault(int(groups[mask][0]), dict(path="", at=points[mask].mean(0), near=away < NEAR_M, xy=np.argwhere(mask).mean(0)[::-1]))
        group["path"] += text
    if tube.any():
        # Four times finer than the rest, or nobody could read them.
        fine = ndimage.zoom(np.where(bright > 200, colour[..., 1], 0) * (ndimage.binary_dilation(tube, iterations=2)), 4, order=1)
        text, _ = drawn(ndimage.binary_opening(fine > 92, iterations=1), 0.8, holes=20)
        tint = "#" + "".join(f"{int(c):02x}" for c in middle(colour, tube))
        found["neon"] = dict(path=text, at=points[tube].mean(0), near=float(np.median(depth[tube])) < NEAR_M, xy=np.argwhere(tube).mean(0)[::-1], neon=[tint, 0.25])
    if not found:
        raise SystemExit("No window is lit in any of the night photographs")
    rows = list(found.values())
    start = min(rows, key=lambda r: np.hypot(*(r["xy"] - np.array(first))) if first else np.hypot(*r["at"][[0, 2]]))
    rows.sort(key=lambda r: float(np.linalg.norm(r["at"] - start["at"])))
    lamps = [[r["path"], int(r["near"]), *r.get("neon", [])] for r in rows]
    # The floodlights come on after the first windows, from the dimmer parts of the wall to the brightest.
    if flood.any():
        shine = smooth(capture.picture("snow-1"), 5)
        seeds = cluster(shine[flood][::7], 5)
        seeds = seeds[np.argsort(seeds.sum(-1))]
        # Not the windows and shadows between the lit walls: no lamp makes a wall darker.
        seeds = np.array([seed for seed in seeds if seed.max() > 90])
        flood &= shine.max(-1) > 80
        tone = np.where(flood, nearest_seed(shine, seeds), -1)
        steps = []
        for i, seed in enumerate(seeds):
            part = ndimage.binary_opening(tone >= i, iterations=1) if i else flood
            text, _ = drawn(part, 1.05, holes=40)
            if text:
                steps.append([text, 0, "#" + "".join(f"{int(c):02x}" for c in seed)])
        lamps[3:3] = steps
    return lamps, [round(float(v), 1) for v in start["xy"]]


def trees(capture, depth):
    """Leafy trees in three tones, bare ones in one, each near or far, on a grid of two pixels."""
    dry = [capture.picture(f"dry-{i}") for i in range(3)]
    leafy = [capture.picture(f"leafy-{i}") for i in range(6)]
    # Night has no shadows: whatever differs there is a tree standing in front.
    mask = np.max([np.abs(a - b).max(-1) for a, b in zip(dry, leafy)], 0) > 9
    mask = ndimage.binary_opening(ndimage.binary_closing(mask, iterations=2), iterations=1)
    _, with_trees = capture.geometry("leafy")
    away = np.where(with_trees > 0, with_trees, 1e4)
    summer, autumn, spring = smooth(leafy[5], 7), capture.picture("autumn"), capture.picture("spring")
    near = ndimage.median_filter((away < NEAR_M).astype(np.uint8), 9).astype(bool)
    # Gaps in a crown close by would show scraps of the wall behind it.
    mask |= ndimage.binary_closing(mask & near, iterations=9)
    tone = nearest_seed(summer, cluster(summer[mask][::17], 3))
    key = np.where(mask, 1 + tone + 3 * near, 0)
    labels = joined(key[:, 1:] == key[:, :-1], key[1:] == key[:-1])
    size = np.bincount(labels.ravel())[labels]
    lost = mask & (size < np.where(near, 700, 150))
    kept = ndimage.distance_transform_edt(lost | ~mask, return_distances=False, return_indices=True)
    labels = np.where(mask, labels[tuple(kept)], -1)
    leaves = []
    for label in np.unique(labels[labels >= 0]):
        part = labels == label
        text, area = drawn(part, 2.4 if near[part].mean() > 0.5 else 1.6, grid=2)
        colours = "".join(code(middle(image, part)) for image in [*leafy, autumn, spring])
        leaves.append(dict(near=bool(near[part].mean() > 0.5), area=area, path=text, colours=colours))
    leaves.sort(key=lambda r: (r["near"], -r["area"]))
    snow = [capture.picture(f"snow-{i}") for i in range(3)]
    bare = [capture.picture(f"bare-{i}") for i in range(6)]
    mask = np.max([np.abs(a - b).max(-1) for a, b in zip(snow, bare)], 0) > 14
    labels, _ = ndimage.label(mask, np.ones((3, 3)))
    mask &= np.bincount(labels.ravel())[labels] >= 200
    _, with_trees = capture.geometry("bare")
    near = (with_trees > 0) & (with_trees < NEAR_M)
    branches = []
    for part, close in ((mask & ~near, False), (mask & near, True)):
        if part.sum() > 60:
            text, _ = drawn(part, 1.6, holes=150, grid=2)
            branches.append(dict(near=close, path=text, colours="".join(code(middle(image, part)) for image in bare)))
    return leaves, branches


def compose(folder, first=None):
    capture = Capture(folder)
    planes, table, ground, depth = shapes(capture)
    lit, start = windows(capture, depth, first)
    leaves, branches = trees(capture, depth)
    row = lambda r: [r["path"], int(r["near"]), r["colours"]]
    return dict(
        version=1, width=capture.width, height=capture.height, fov=capture.fov, first=start,
        sun=capture.sun, colours=table, ground=ground, planes=[row(r) for r in planes], leaves=[row(r) for r in leaves],
        branches=[row(r) for r in branches], windows=lit,
    )  # fmt: skip


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("capture", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--first", help="The window that comes on first: X,Y in the pixels of the photographs.")
    args = parser.parse_args()
    first = [float(v) for v in args.first.split(",")] if args.first else None
    picture = compose(args.capture, first)
    args.out.write_text(json.dumps(picture, separators=(",", ":")) + "\n")
    size = args.out.stat().st_size
    print(f"{args.out.name}: {len(picture['planes'])} planes, {len(picture['leaves'])} + {len(picture['branches'])} trees, "
          f"{len(picture['windows'])} windows, {size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
