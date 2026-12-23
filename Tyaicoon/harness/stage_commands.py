# SPDX-License-Identifier: GPL-3.0-or-later
"""List the stages and prune the caches. Apart from the runner (stages.py), which every stage's cache key covers."""

import json

from . import build_cache
from .stages import DEFAULT_CAP_BYTES, RECEIPTS, StageStore, default_root


def stages_command(args):
    """`./city municipal stages list|prune`."""
    if args.action == "list":
        from .area_pipeline import AREA

        for stage in AREA.stages:
            code, modules = stage.code()
            print(
                f"{stage.name:20} v{stage.version} code {code[:12]} reads {','.join(stage.reads) or '-'} "
                f"writes {','.join(stage.writes) or '-'}{'' if stage.cache else ' (not cached)'}"
            )
        return
    store = StageStore(args.stage_cache or default_root(args.cache))
    result = store.prune(args.cap or DEFAULT_CAP_BYTES, dry_run=args.dry_run)
    result["receipts"] = build_cache.prune(store.root / RECEIPTS, dry_run=args.dry_run)
    print(json.dumps(dict(root=str(store.root), **result), indent=2))
