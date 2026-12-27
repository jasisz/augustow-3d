# SPDX-License-Identifier: GPL-3.0-or-later
"""What a landmark recipe draws into: metre-based primitives, each with its own exterior colour.

Kept apart from the compiler (architecture.py): the build cache keys a model by every module its recipe imports, so a
recipe that imported the compiler would depend on most of the engine.
"""

import math
import re

from .model_lights import check_light

LEAF_PATTERNS = ("leaf", "needle")
SURFACE_PATTERNS = ("brick", "timber", "timber_upright", "timber_rise", "timber_fall",  # boards laid flat, upright, and aslant: rising or falling to the right
                    *LEAF_PATTERNS)  # foliage that follows the seasons, and foliage that stays green


def _number(value):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError("A model coordinate must be finite.")
    return round(value, 4)


def _point(values):
    if len(values) != 3:
        raise ValueError("A model point needs three coordinates.")
    return [_number(v) for v in values]


class Model:
    """Local Y is up. Each primitive carries its own exterior material color."""

    def __init__(self):
        self.parts = []
        # What a recipe declares for the far city (harness/landmark_generic.py massing_proxy): body height and
        # roof, and the vertical elements; never written to the scene.
        self.massing = {}
        # Rings in local metres (x east, z south) that the model covers at ground level, such as entrance steps.
        # Mapped paths are cut back to their edge; never written to the scene.
        self.ground_cover = []

    def _add(self, kind, color, *, pattern=None, **fields):
        if not re.fullmatch(r"#[a-fA-F0-9]{6}", color):
            raise ValueError(f"Expected a six-digit material color, got {color!r}.")
        if pattern is not None:
            if pattern not in SURFACE_PATTERNS:
                raise ValueError(f"Unknown landmark surface pattern {pattern!r}.")
            fields["pattern"] = pattern
        self.parts.append(dict(kind=kind, color=color, **fields))

    def box(self, center, size, color, yaw=0, *, pattern=None):
        self._add("box", color, center=_point(center), size=_point(size), yaw=_number(yaw), pattern=pattern)

    def cylinder(self, center, radius_top, radius_bottom, height, color, sides=24, yaw=0, *, pattern=None):
        self._add(
            "cylinder",
            color,
            center=_point(center),
            top=_number(radius_top),
            bottom=_number(radius_bottom),
            height=_number(height),
            sides=int(sides),
            yaw=_number(yaw),
            pattern=pattern,
        )

    def beam(self, start, end, radius, color, sides=8, *, pattern=None):
        self._add(
            "beam", color, start=_point(start), end=_point(end), radius=_number(radius), sides=int(sides),
            pattern=pattern,
        )

    def sphere(self, center, size, color, sides=16, *, pattern=None):
        self._add("sphere", color, center=_point(center), size=_point(size), sides=int(sides), pattern=pattern)

    def mesh(self, vertices, faces, color, *, pattern=None, light=None):
        vertices = [_point(vertex) for vertex in vertices]
        triangles = [[int(index) for index in face] for face in faces]
        if not triangles or any(
            len(face) != 3 or min(face) < 0 or max(face) >= len(vertices) for face in triangles
        ):
            raise ValueError("A mesh must reference valid triangles.")
        lit = {} if light is None else dict(light=check_light(light, len(vertices)))
        self._add("mesh", color, vertices=vertices, faces=triangles, pattern=pattern, **lit)
