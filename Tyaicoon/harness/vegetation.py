# SPDX-License-Identifier: GPL-3.0-or-later
"""Map individual trees and record the evidence for their dimensions."""

from .rail_track import clear_of_tracks
from .tree_inventory import (
    _finish,
    _osm_observation,
    clear_obstacles,
    street_clearance,
    surveyed_trees,
    woodland_fill,
)


def trees(features):
    for feature in features:
        if feature["properties"]["kind"] == "tree":
            props, sizes = _osm_observation(feature)
            yield _finish(
                feature["id"],
                feature["geometry"]["coordinates"],
                props,
                "Observed",
                "Observed" if props.get("species") else "Estimated",
                *sizes,
            )


def review_trees(config, mapped, geography, buildings, land_cover, survey=None):
    """Apply reviewed, optional inventory checks in a stable metric frame."""
    from .buildings import projection

    woods, planted = config.get("woodland_fill", False), config.get("planted_covers", ())
    fill = woods or bool(planted)
    review = config.get("tree_clearance", {})
    surveyed = []
    if survey:
        metric, _ = projection(config["bbox"])
        surveyed = list(surveyed_trees(survey, mapped, config["bbox"], land_cover, metric))
        mapped = mapped + surveyed
    if not fill and not review and not survey:
        return mapped, {}
    origin = config.get("woodland_origin")
    if fill and not origin:
        raise ValueError("Set woodland_origin to a common [longitude, latitude] across districts")
    project, unproject = projection([*origin, *origin] if origin else config["bbox"])
    generated = []
    if fill:
        generated = list(woodland_fill(
            land_cover, mapped, project, unproject, config.get("sparse_woodlands", ()),
            config.get("woodland_stride", 1), source_url=config["source"]["url"], planted=planted, woods=woods))
    candidates = mapped + generated
    clear = clear_of_tracks(clear_obstacles(candidates, buildings, geography), geography, project)
    rendered, withheld = street_clearance(clear, geography, review, project)
    counts = dict(surveyed=len(surveyed)) if survey else {}
    return rendered, dict(**counts, syntheticCandidates=len(generated), insideBuildingOrWater=len(candidates)-len(clear),
                          streetConflicts=withheld)
