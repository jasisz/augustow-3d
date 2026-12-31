import test from 'node:test';
import assert from 'node:assert/strict';
import {buildBackdrop} from '../src/backdrop-buildings.js';

test('background mesh keeps a courtyard open, inclines wall bottoms and faces roofs upward', () => {
  const polygon = [
    [0, 0, 10, 0, 0, 10, -10, 0, 0, -10],
    [3, 3, 0, 4, 4, 0, 0, -4, -4, 0],
  ];
  const terrain = {columns: 2, rows: 2, step_m: 10};
  const geometry = buildBackdrop([[9, polygon]], terrain, new Float32Array([0, 2, 0, 2]));
  const roof = 10;
  let roofArea = 0;
  let bottom = Infinity;
  for (let i = 0; i < geometry.indices.length; i += 3) {
    const [ax, ay, az, bx, by, bz, cx, cy, cz] = Array.from(geometry.indices.subarray(i, i + 3))
      .flatMap(index => Array.from(geometry.positions.subarray(index * 3, index * 3 + 3)));
    bottom = Math.min(bottom, ay, by, cy);
    if (ay !== roof || by !== roof || cy !== roof) continue;
    const normalY = (bz - az) * (cx - ax) - (bx - ax) * (cz - az);
    assert.ok(normalY > 0);
    roofArea += normalY / 2;
  }
  assert.equal(roofArea, 84);
  assert.equal(bottom, -1);
});

test('a record may name its roof colour; walls and other roofs keep the common one', () => {
  const square = [[0, 0, 10, 0, 0, 10, -10, 0]];
  const terrain = {columns: 2, rows: 2, step_m: 10}, flat = new Float32Array(4);
  assert.equal(buildBackdrop([[9, square]], terrain, flat).colors, undefined);
  const {colors, positions} = buildBackdrop([[9, square, '#ff0000'], [9, square]], terrain, flat);
  assert.equal(colors.length, positions.length);
  const wall = [...colors.slice(4 * 3, 4 * 3 + 3)], other = 4 + 4 * 4;
  assert.deepEqual([...colors.slice(0, 3)], [255, 0, 0]);
  assert.deepEqual([...colors.slice(other * 3, other * 3 + 3)], wall);
  assert.notDeepEqual(wall, [255, 0, 0]);
});

test('every vertex of a box carries the tile of its building, and only when all records name one', () => {
  const square = [[0, 0, 10, 0, 0, 10, -10, 0]];
  const terrain = {columns: 2, rows: 2, step_m: 10}, flat = new Float32Array(4);
  const {tiles, positions} = buildBackdrop([[9, square, null, [-3, 4]], [9, square, '#ff0000', [2, -1]]], terrain, flat);
  assert.equal(tiles.length / 2, positions.length / 3);
  const half = tiles.length / 2;
  for (let i = 0; i < half; i += 2) assert.deepEqual([...tiles.slice(i, i + 2), ...tiles.slice(half + i, half + i + 2)], [-3, 4, 2, -1]);
  assert.equal(buildBackdrop([[9, square, null, [0, 0]], [9, square]], terrain, flat).tiles, undefined);
});
