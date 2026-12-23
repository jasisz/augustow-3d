# SPDX-License-Identifier: GPL-3.0-or-later
"""Run one landmark recipe. Pure: the result depends on the recipe's code and the frame only, so it can be cached and
compiled in another process. The key of a cached model covers this module and all it imports."""

from .landmark_model import Model
from .model_overlaps import settle


def compile_model(recipe, frame, *, may_be_empty=False):
    """(parts, ground cover) of a recipe drawn on a frame."""
    model = Model()
    recipe(model, frame)
    if not model.parts and not may_be_empty:
        raise ValueError(f"Empty landmark model for {frame['id']}.")
    return settle(model.parts), model.ground_cover
