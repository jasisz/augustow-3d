# SPDX-License-Identifier: GPL-3.0-or-later
"""Ground parcels cut to what a tile can show.

Every tile carries the whole outline of every parcel near it, so a forest of two thousand vertices is written into each
of the tiles it touches. The tile paints only its own window (its square and a margin). A run of vertices that all lie
beyond one side of the window can go: the line from the first to the last of the run stays beyond that side too, so the
fill inside the window is exactly the same. Original vertices are only left out, never moved or added.

A trimmed parcel has `kept`, one item per ring in order: None for a whole ring, else [number of vertices of the whole
ring, indices of the vertices that are here], both without the closing vertex. Every vertex of a parcel stays in at least
one tile, so `join` gives the whole parcel back; parents of the level-of-detail tree join their leaves' pieces the same
way (game/src/hlod.js), which is exact in every leaf's window.
"""

from collections import defaultdict

import numpy as np

# Rings up to this size are left whole: there is little to win.
SMALL_RING = 8


def rings_of(geometry):
    """The rings of a Polygon or MultiPolygon, in order."""
    kind = (geometry or {}).get("type")
    if kind == "Polygon":
        return list(geometry["coordinates"])
    return [ring for polygon in geometry["coordinates"] for ring in polygon] if kind == "MultiPolygon" else []


def with_rings(geometry, rings):
    """The geometry with other rings in the places of its own."""
    rings = iter(rings)
    if geometry["type"] == "Polygon":
        return dict(geometry, coordinates=[next(rings) for _ in geometry["coordinates"]])
    return dict(geometry, coordinates=[[next(rings) for _ in polygon] for polygon in geometry["coordinates"]])


def kept_vertices(x, z, window):
    """Mask of the vertices of a ring that a window [x0, z0, x1, z1] needs."""
    x0, z0, x1, z1 = window
    side = (x < x0) * 1 | (x > x1) * 2 | (z < z0) * 4 | (z > z1) * 8
    keep = side == 0
    if keep.all():
        return keep
    edges = np.flatnonzero(np.diff(side)) + 1
    starts, ends = [0, *edges.tolist()], [*edges.tolist(), len(side)]
    first = last = common = 0
    for start, end in zip(starts, ends):
        code = int(side[start])
        if common & code:
            common &= code
            last = end - 1
            continue
        if common:
            keep[first] = keep[last] = True
        first, last, common = start, end - 1, code
    if common:
        keep[first] = keep[last] = True
    keep[0] = True
    if missing := 3 - int(keep.sum()):  # a ring stays a ring
        if missing > 0:
            keep[np.flatnonzero(~keep)[:missing]] = True
    return keep


def trim(features_by_tile, windows, project):
    """Trim the parcel records of all tiles in place. features_by_tile: {cell: [render record, ...]}, windows: {cell:
    [x0, z0, x1, z1]} in the metres of `project` (lon and lat arrays -> x and z arrays). Returns (vertices before, after)."""
    copies = defaultdict(list)
    for cell in sorted(features_by_tile):
        for record in features_by_tile[cell]:
            copies[record["id"]].append((cell, record))
    before = after = 0
    for records in copies.values():
        geometry = records[0][1]["geometry"]
        rings = rings_of(geometry)
        cut = [[] for _ in records]
        for ring in rings:
            count = len(ring) - 1
            before += count * len(records)
            if count <= SMALL_RING or ring[0] != ring[-1]:
                for piece in cut:
                    piece.append((ring, None))
                after += count * len(records)
                continue
            points = np.asarray(ring[:-1], dtype=float)
            x, z = project(points[:, 0], points[:, 1])
            masks = [kept_vertices(x, z, windows[cell]) for cell, _ in records]
            masks[0] |= ~np.logical_or.reduce(masks)  # what no tile shows stays in the first
            for piece, mask in zip(cut, masks):
                here = np.flatnonzero(mask).tolist()
                after += len(here)
                if len(here) == count:
                    piece.append((ring, None))
                else:
                    piece.append(([ring[i] for i in here] + [ring[0]], [count, here]))
        for (_, record), piece in zip(records, cut):
            if any(kept for _, kept in piece):
                record["geometry"] = with_rings(geometry, [ring for ring, _ in piece])
                record["kept"] = [kept for _, kept in piece]
    return before, after


def join(a, b):
    """Two pieces of one parcel as one piece, with `kept` only while vertices are missing."""
    if "kept" not in a or "kept" not in b:
        return a if "kept" not in a else b
    rings, kept = [], []
    for ring_a, ring_b, here_a, here_b in zip(
        rings_of(a["geometry"]), rings_of(b["geometry"]), a["kept"], b["kept"], strict=True
    ):
        if here_a is None or here_b is None:
            rings.append(ring_a if here_a is None else ring_b)
            kept.append(None)
            continue
        points = dict(zip(here_a[1], ring_a))
        if here_a[0] != here_b[0] or any(points.setdefault(i, p) != p for i, p in zip(here_b[1], ring_b)):
            raise ValueError(f"Pieces of different parcels: {a.get('id')}")
        order = sorted(points)
        rings.append([points[i] for i in order] + [points[0]])
        kept.append(None if len(order) == here_a[0] else [here_a[0], order])
    out = {k: v for k, v in a.items() if k != "kept"}
    out["geometry"] = with_rings(a["geometry"], rings)
    if any(kept):
        out["kept"] = kept
    return out


def piece_of(piece, whole):
    """Whether a record is the whole parcel or a piece of it with nothing moved."""
    if "kept" not in piece:
        return piece == whole
    if {k: v for k, v in piece.items() if k not in ("geometry", "kept")} != {
        k: v for k, v in whole.items() if k != "geometry"
    }:
        return False
    rings = rings_of(whole["geometry"])
    here = rings_of(piece["geometry"])
    if len(rings) != len(here) or len(here) != len(piece["kept"]):
        return False
    expected = [
        ring if kept is None else [ring[i] for i in kept[1]] + [ring[0]] if kept[0] == len(ring) - 1 else None
        for ring, kept in zip(rings, piece["kept"])
    ]
    return None not in expected and piece["geometry"] == with_rings(whole["geometry"], expected)
