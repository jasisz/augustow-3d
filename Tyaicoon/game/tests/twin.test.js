// SPDX-License-Identifier: GPL-3.0-or-later
import test from 'node:test';
import assert from 'node:assert/strict';
import {roomForTwin, tilesNear, within} from '../src/hud/twin.js';

test('two versions stay open only where there is room', () => {
  const desk = {memory: 8, touch: false, saveData: false, profile: 'high'};
  assert.equal(roomForTwin(desk), true);
  assert.equal(roomForTwin({...desk, memory: undefined}), true);
  for (const less of [{memory: 4}, {touch: true}, {saveData: true}, {profile: 'low'}]) assert.equal(roomForTwin({...desk, ...less}), false);
});

test('files are fetched ahead only round the camera', () => {
  const tiles = [[0, 0], [1, 0], [-1, -1], [9, 0]].map(([column, row]) => ({column, row, file: `${column},${row}`}));
  const manifest = {origin: [23, 53.8], tile_size_m: 125, tiles};
  assert.deepEqual(tilesNear(manifest, {lon: 23, lat: 53.8}, 200), ['0,0', '1,0', '-1,-1']);
});

test('a place outside the other version is left to a new page', () => {
  assert.equal(within([22, 53, 23, 54], {lon: 22.5, lat: 53.5}), true);
  assert.equal(within([22, 53, 23, 54], {lon: 23.5, lat: 53.5}), false);
});
