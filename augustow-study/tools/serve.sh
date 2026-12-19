#!/bin/sh
# Restart the local preview on port 8137 (the server packages its own copy of the scene at start).
old=$(lsof -tiTCP:8137 -sTCP:LISTEN)
[ -n "$old" ] && kill $old
cd "$(dirname "$0")/../../Tyaicoon"
export PATH="$HOME/.nvm/versions/node/v24.16.0/bin:$PATH"
mkdir -p game/public/photos; cp ../augustow-study/photos/*.jpg game/public/photos/
# Each start copies the whole site; a fixed folder, emptied first, keeps stopped previews from filling the disk.
export TMPDIR="$PWD/generated/.preview"; rm -rf "$TMPDIR"; mkdir -p "$TMPDIR"
exec ./city play ../augustow-study/area.json --port 8137
