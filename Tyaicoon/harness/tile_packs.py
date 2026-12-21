# SPDX-License-Identifier: GPL-3.0-or-later
"""Tile packs: leaf tiles without buildings or architecture, joined into fewer files.

Static hosts cap the number of files of one site (Cloudflare Workers static assets: 20,000 per version). A city of
small tiles is mostly forest, fields and lakes, and every leaf is two files (render and properties). With the area
option `tile_packs` the build joins those plain leaves, block by block of the tile grid, into pack files:

    "tile_packs": {"block": 4}                # 4 × 4 leaves at most per pack; "max_bytes" caps one pack (8 MiB)

A pack is a JSON array whose items are the members' files byte for byte: `[` render `,` props `,` ... `]`. Each
member keeps its name in the manifest (`file`, `props`, still named by their SHA-256), and gains
`pack: {file, tile: [offset, length], props: [offset, length]}`, the byte ranges of its two files in the pack. The
browser fetches a pack once and slices the members out (game/src/tile-pack.js); a checker hashes the slices
exactly as it hashes single files. Leaves with buildings or architecture stay single files, so the detailed town
keeps its fine-grained downloads.

Binary leaves (harness/tile_binary.py) make a binary pack, `pack-….ctb`: eight bytes (`CTPK`, version, three zeros), the
members' render files one after the other, then their properties files, with nothing between them.

Packing is the last step of `build --tiles`, after the round trip has been verified, and the next build unpacks
first (`unpack`), so every other step and the incremental tile receipts see single files as before.
"""

import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

from . import tile_binary
from .context import write_bytes, write_json

PACK_NAME = re.compile(r"^pack-(-?\d+--?\d+-)?[0-9a-f]{16}\.(json|ctb)$")
BINARY_HEAD = b"CTPK\x01\0\0\0"
DEFAULT_BLOCK = 4
DEFAULT_MAX_BYTES = 8 * 1024 * 1024
FIELDS = (("tile", "file"), ("props", "props"))  # (range key in `pack`, name key of the entry)


def settings(option):
    """The area option as {block, max_bytes}, or None when packing is off."""
    if not option:
        return None
    if option is True:
        option = {}
    if not isinstance(option, dict) or set(option) - {"block", "max_bytes"}:
        raise ValueError("tile_packs: use true or {\"block\": n, \"max_bytes\": n}")
    block, max_bytes = option.get("block", DEFAULT_BLOCK), option.get("max_bytes", DEFAULT_MAX_BYTES)
    if not isinstance(block, int) or isinstance(block, bool) or block < 1:
        raise ValueError("tile_packs.block must be a positive whole number of tiles")
    if not isinstance(max_bytes, int) or isinstance(max_bytes, bool) or max_bytes < 1:
        raise ValueError("tile_packs.max_bytes must be a positive number of bytes")
    return dict(block=block, max_bytes=max_bytes)


def plain(entry):
    """A leaf without buildings or architecture (by its manifest counts)."""
    counts = entry.get("counts") or {}
    return (
        not entry.get("parent")
        and "buildings" in counts
        and "architecture" in counts
        and not counts["buildings"]
        and not counts["architecture"]
    )


def _name_ok(name):
    return bool(name) and Path(name).name == name and name.endswith((".json", tile_binary.SUFFIX))


def _named_by(name, data):
    """Whether a file name carries the hash of the content."""
    return name.endswith(tuple(f"-{hashlib.sha256(data).hexdigest()[:16]}{s}" for s in (".json", tile_binary.SUFFIX)))


def _read(directory, name):
    if not _name_ok(name):
        raise ValueError(f"Invalid bundle filename: {name}")
    path = Path(directory) / name
    if path.is_symlink():
        raise ValueError(f"Unexpected symlink: {name}")
    return path.read_bytes()


def _checked_pack(directory, name):
    if not PACK_NAME.match(name or ""):
        raise ValueError(f"Invalid pack filename: {name}")
    raw = _read(directory, name)
    if not _named_by(name, raw):
        raise ValueError(f"Checksum mismatch: {name}")
    return raw


def _slice(raw, span, name, pack):
    if (
        not isinstance(span, list)
        or len(span) != 2
        or not all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in span)
        or span[0] + span[1] > len(raw)
    ):
        raise ValueError(f"Bad range of {name} in {pack}")
    data = raw[span[0]:span[0] + span[1]]
    if not _named_by(name, data):
        raise ValueError(f"Checksum mismatch: {name} in {pack}")
    return data


class Reader:
    """Reads a bundle's tile files, single or packed; keeps the last pack read (members of a pack are adjacent in
    the manifest)."""

    def __init__(self, directory):
        self.directory = Path(directory)
        self.name = self.raw = None

    def pack(self, name):
        if name != self.name:
            self.raw, self.name = _checked_pack(self.directory, name), name
        return self.raw

    def bytes(self, entry, key="file"):
        """The bytes of a tile entry's render (`key` "file") or properties ("props") file, checksum-verified when
        packed. A single file is returned as read; checked_bytes in validation.py verifies it."""
        name = entry[key]
        if pack := entry.get("pack"):
            span = pack.get("tile" if key == "file" else "props")
            return _slice(self.pack(pack.get("file")), span, name, pack.get("file"))
        return _read(self.directory, name)

    def json(self, entry, key="file"):
        """The record in it, whether the file is JSON or a binary tile."""
        return tile_binary.loads(self.bytes(entry, key))


def pack_names(manifest):
    return {t["pack"]["file"] for t in manifest.get("tiles", ()) if t.get("pack")}


def is_packed(manifest):
    return any(t.get("pack") for t in manifest.get("tiles", ()))


def pack(directory, option):
    """Join the plain leaves of the bundle in `directory` into packs (see the module doc) and remove their single
    files. Returns {packs, tiles, files_before, files_after, bytes: [pack sizes]}. The manifest is written before
    any single file is removed, so a bundle interrupted here still loads."""
    directory = Path(directory)
    config = settings(option)
    manifest = json.loads((directory / "scene.json").read_text(encoding="utf-8"))
    if is_packed(manifest):
        raise ValueError("The bundle is packed already")
    if manifest.get("hlod", {}).get("parents"):
        # Baked HLOD parents name their leaves' files; bake after unpacking, or leave packing off.
        raise ValueError("tile_packs: a bundle with baked HLOD parents cannot be packed")
    blocks = defaultdict(list)
    for entry in manifest["tiles"]:
        if plain(entry):
            blocks[(entry["column"] // config["block"], entry["row"] // config["block"])].append(entry)
    report = dict(packs=0, tiles=0, files_before=2 * len(manifest["tiles"]), bytes=[])
    removed = []
    for (bc, br), members in sorted(blocks.items(), key=lambda item: (item[0][1], item[0][0])):
        members.sort(key=lambda e: (e["row"], e["column"]))
        chunk, size = [], 0
        for entry in members:
            files = [_read(directory, entry["file"]), _read(directory, entry["props"])]
            for name, data in zip((entry["file"], entry["props"]), files):
                if not _named_by(name, data):
                    raise ValueError(f"Checksum mismatch: {name}")
            grown = size + sum(len(f) + 1 for f in files)
            if chunk and grown + 1 > config["max_bytes"]:
                _write(directory, bc * config["block"], br * config["block"], chunk, report)
                chunk, grown = [], sum(len(f) + 1 for f in files)
            chunk.append((entry, files))
            size = grown
        if chunk:
            _write(directory, bc * config["block"], br * config["block"], chunk, report)
        removed += [name for entry in members for name in (entry["file"], entry["props"])]
    manifest["tile_packs"] = dict(block=config["block"], max_bytes=config["max_bytes"], packs=report["packs"],
                                  tiles=report["tiles"])
    write_json(directory / "scene.json", manifest)
    verify(directory, manifest)
    for name in removed:
        (directory / name).unlink(missing_ok=True)
    report["files_after"] = report["files_before"] - len(removed) + report["packs"]
    return report


def _write(directory, column, row, chunk, report):
    binary = any(tile_binary.is_binary(files[0]) for _, files in chunk)
    # A binary pack has like next to like, which compresses better.
    places = [(e, k) for k in (0, 1) for e in range(len(chunk))] if binary else [(e, k) for e in range(len(chunk)) for k in (0, 1)]
    head, between, tail = (BINARY_HEAD, b"", b"") if binary else (b"[", b",", b"]")
    parts, offset, spans = [], len(head), {}
    for e, k in places:
        data = chunk[e][1][k]
        parts.append(data)
        spans[e, k] = [offset, len(data)]
        offset += len(data) + len(between)
    for e, (entry, _) in enumerate(chunk):
        entry["pack"] = dict(tile=spans[e, 0], props=spans[e, 1])
    raw = head + between.join(parts) + tail
    suffix = tile_binary.SUFFIX if binary else ".json"
    name = f"pack-{column}-{row}-{hashlib.sha256(raw).hexdigest()[:16]}{suffix}"
    write_bytes(Path(directory) / name, raw)
    for entry, _ in chunk:
        entry["pack"] = dict(file=name, **entry["pack"])
    report["packs"] += 1
    report["tiles"] += len(chunk)
    report["bytes"].append(len(raw))


def verify(directory, manifest):
    """Every packed member's bytes match its name, every pack its own name, and a pack is exactly its listed members
    with what the format puts around them, nothing else. Returns the number of member files checked."""
    reader = Reader(directory)
    by_pack = defaultdict(list)
    for entry in manifest["tiles"]:
        if pack := entry.get("pack"):
            if set(pack) != {"file", "tile", "props"}:
                raise ValueError(f"Bad pack reference of tile {entry['column']},{entry['row']}")
            by_pack[pack["file"]].append(entry)
    checked = 0
    for name, members in by_pack.items():
        raw = reader.pack(name)
        spans = []
        for entry in members:
            for key, field in FIELDS:
                _slice(raw, entry["pack"][key], entry[field], name)
                spans.append(entry["pack"][key])
                checked += 1
        spans.sort()
        end = 0
        head, between, tail = (BINARY_HEAD, b"", b"") if name.endswith(tile_binary.SUFFIX) else (b"[", b",", b"]")
        for offset, length in spans:
            if raw[end:offset] != (head if end == 0 else between):
                raise ValueError(f"{name} holds bytes the manifest does not list")
            end = offset + length
        if raw[end:] != tail:
            raise ValueError(f"{name} holds bytes the manifest does not list")
    return checked


def unpack(directory):
    """Write the packed members back as single files and the manifest without packs; remove the packs. Returns
    the number of tiles unpacked (0 for a bundle without packs)."""
    directory = Path(directory)
    path = directory / "scene.json"
    if not path.is_file():
        return 0
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if not is_packed(manifest):
        return 0
    reader = Reader(directory)
    names = pack_names(manifest)
    count = 0
    for entry in manifest["tiles"]:
        if entry.get("pack"):
            for key, field in FIELDS:
                write_bytes(directory / entry[field], reader.bytes(entry, field))
            del entry["pack"]
            count += 1
    manifest.pop("tile_packs", None)
    write_json(path, manifest)
    for name in names:
        (directory / name).unlink(missing_ok=True)
    return count


def render_files(directory):
    """The render records of every leaf of a bundle directory: its single tile files, then its packed members (for
    tools that glob the tile files)."""
    directory = Path(directory)
    for path in sorted([*directory.glob("tile-*.json"), *directory.glob(f"tile-*{tile_binary.SUFFIX}")]):
        yield tile_binary.load(path)
    path = directory / "scene.json"
    if path.is_file():
        manifest = json.loads(path.read_text(encoding="utf-8"))
        reader = Reader(directory)
        for entry in manifest.get("tiles", ()):
            if entry.get("pack"):
                yield reader.json(entry)
