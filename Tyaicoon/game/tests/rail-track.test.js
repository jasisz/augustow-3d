// SPDX-License-Identifier: GPL-3.0-or-later
import assert from 'node:assert/strict';
import test from 'node:test';
import {computeTile} from '../src/geometry.js';
import {createSharedResources, tileInfo, wrapV1} from '../src/tile-build.js';

const at = (x, z) => [x / 111320, -z / 111132];
const bbox = [...at(-120, 120), ...at(120, -120)];
const feature = (id, properties, type, coordinates) => ({id, properties: {kind: 'rail', ...properties}, geometry: {type, coordinates}});
const rail = (id, track, ...points) => feature(id, {gauge_mm: 1435, track: {sleepers: 'wood', ...track}}, 'LineString', points.map(p => at(...p)));
function compute(features, options = {}) {
  const terrain = {bbox, columns: 3, rows: 3, elevations: Array(9).fill(100)};
  const tile = wrapV1({version: 1, bbox, geography: {features}, terrain});
  return {tile, out: computeTile(tile, {...tileInfo(tile.manifest), indexed: false, ...options})};
}
const batch = (out, kind) => out.items.find(i => i.material === 'geo:' + kind);
function range(mesh, axis) {
  const a = mesh.geometry.attributes.position.array, values = [];
  assert.ok(a.length && a.every(Number.isFinite));
  for (let i = axis; i < a.length; i += 3) values.push(a[i]);
  return [Math.min(...values), Math.max(...values)].map(v => Math.round(v * 1000) / 1000);
}

test('a track is a textured bed with two rails at the given levels', () => {
  const {tile, out} = compute([rail('t', {top: [100.4, 100.6]}, [-48, 0], [48, 0])]);
  const bed = batch(out, 'trackWood'), rails = batch(out, 'railHead');
  assert.deepEqual(range(bed, 2), [-2.3, 2.3]);
  assert.deepEqual(range(bed, 1), [-.1, .44]);
  assert.deepEqual(range(rails, 1), [.24, .6]);
  assert.ok(Math.abs(range(rails, 2)[1] - (.7175 + .07 + .02)) < .002);
  const uv = bed.geometry.attributes.uv.array;
  assert.equal(uv.length, bed.geometry.attributes.position.array.length / 3 * 2);
  assert.equal(Math.max(...uv), 40, 'whole repeats of 2.4 m');
  assert.equal(bed.geometry.attributes.position.array.length / 9, 6);
  const shared = createSharedResources(tile.manifest);
  assert.ok(shared.material('geo:trackWood', out.params['geo:trackWood']).map.generateMipmaps);
  shared.dispose();
});

test('the far form is one plain strip', () => {
  const {out} = compute([rail('t', {top: [100.4, 100.4]}, [-48, 0], [48, 0])], {dropBelow: 1});
  assert.ok(!batch(out, 'trackWood') && !batch(out, 'railHead'));
  assert.equal(batch(out, 'rail').geometry.attributes.position.array.length / 9, 2);
});

test('a span has girders, open sleepers, railings and abutments down to the ground', () => {
  const {out} = compute([rail('b', {top: [103, 103], abutments_m: [2, 4]}, [-6, 0], [6, 0])]);
  assert.ok(!batch(out, 'trackWood'));
  assert.ok(!batch(out, 'trackTimber').geometry.attributes.uv, 'plain timber has no texture');
  assert.ok(batch(out, 'trackTimber') && batch(out, 'railHead'));
  assert.ok(range(batch(out, 'railing'), 1)[1] > 3.6);
  assert.deepEqual(range(batch(out, 'bridge'), 0), [-8, 10]);
  assert.ok(range(batch(out, 'bridge'), 1)[0] < 0);
});

test('a railway platform has a top and edges; buffer stops and posts stand on their places', () => {
  const ring = [[-40, 3], [40, 3], [40, 7], [-40, 7], [-40, 3]].map(p => at(...p));
  const {out} = compute([
    feature('p', {kind: 'platform', surface: 'gravel', track: {top: [[100.9, 100.9, 100.9, 100.9]]}}, 'Polygon', [ring]),
    rail('t', {top: [100.4, 100.4], stops: [false, true]}, [-48, 0], [20, 0]),
    feature('s', {track: {post: 'signal', low: false, facing: [1, 0]}}, 'Point', at(-20, -3)),
    feature('x', {track: {post: 'barrier', facing: [0, 1]}}, 'Point', at(-60, -3)),
  ]);
  assert.deepEqual(range(batch(out, 'platformGravel'), 1), [.9, .9]);
  assert.ok(batch(out, 'trackRed') && batch(out, 'bridge'));
  assert.ok(range(batch(out, 'pile'), 0)[1] < 20.5, 'the stop stands at the end of the track');
  assert.ok(range(batch(out, 'railing'), 1)[1] > 6);
  assert.ok(!batch(compute([rail('t', {top: [100.4, 100.4]}, [-48, 0], [20, 0])]).out, 'pile'));
});
