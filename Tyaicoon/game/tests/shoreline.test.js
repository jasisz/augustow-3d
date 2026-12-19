import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from 'three';
import {computeTile} from '../src/geometry.js';
import {mergeTiles, parentInfo} from '../src/hlod.js';
import {createSharedResources, tileInfo} from '../src/tile-build.js';
import {terrainParcels} from '../src/land-cover.js';
import {nightTone} from '../src/building-light.js';
import {WET_BANK_COLOR} from '../src/shoreline.js';

const at = (x, z) => [x / 111320, -z / 111132];
const bbox = [...at(0, 16), ...at(32, 0)];
const groundY = (x, z) => 3 - x / 4 + z / 8;
const terrain = {bbox, columns: 5, rows: 3, elevations: Array.from({length: 15},
  (_, i) => 100 + groundY((i % 5) * 8, Math.floor(i / 5) * 8))};
const manifest = {origin: [0, 0], bbox, tile_size_m: 16, terrain: {datum_m: 100, lattices: [terrain]}};
const polygon = (...rings) => ({type: 'Polygon', coordinates: rings.map(r => r.map(([x, z]) => at(x, z)))});
const lake = polygon([[-4,-3],[36,-3],[36,15.5],[-4,.5],[-4,-3]], [[20,3],[24,3],[24,7],[20,7],[20,3]]);
const leaf = (column, water = lake) => ({column, row: 0, bbox, terrain, shorelines: [water]});
const vertices = (out, key) => out.items.find(m => m.material === key)?.geometry.attributes.position.array;
const close = (x, y) => Math.abs(x - y) < 1e-4;

test('a diagonal shore and island cut the exact dry area across tiles and overlapping parent halos', () => {
  const info = {...tileInfo(manifest), indexed: false};
  info.ground.raster = [2, 2];  // A single texel spans the island and both its banks.
  const leaves = [leaf(0), leaf(1)];
  assert.deepEqual(terrainParcels(leaves[0]), []);
  const parent = {level: 1, column: 0, row: 0, leaves};
  for (const tiles of [leaves.map(tile => computeTile(tile, info)),
    [computeTile(mergeTiles(leaves, parent), parentInfo(info, parent))]]) {
    let area = 0, length = 0;
    for (const out of tiles) {
      const offset = out.frame.offset[0];
      const land = vertices(out, 'tile:landcover'), bank = vertices(out, 'geo:bank');
      for (let i = 0; i < land.length; i += 9) {
        const [x,,z, u,,v, a,,b] = land.subarray(i, i + 9);
        area += ((a - x) * (v - z) - (b - z) * (u - x)) / 2;
      }
      for (let i = 0; i < bank.length; i += 18) {
        const [x,y,z, ,low,, u,h,v] = bank.subarray(i, i + 9);
        assert.ok(x >= 0 && u <= out.frame.width);
        assert.ok(close(y, groundY(x + offset, z)) && close(h, groundY(u + offset, v)));
        assert.ok(low < Math.min(y, h, 0));
        length += Math.hypot(u - x, v - z);
      }
    }
    assert.ok(close(area, 32 * 8 + 4 * 4), 'no raster holes and no ground in the lake');
    assert.ok(close(length, Math.hypot(32, 12) + 16), 'one wall per bank with no apron or tile seams');
  }
});

test('a bank on a shared edge belongs to the dry tile and the submerged tile has no ground', () => {
  const water = polygon([[-1,-1],[16,-1],[16,18],[-1,18],[-1,-1]]);
  const info = {...tileInfo(manifest), indexed: false};
  const wet = computeTile(leaf(0, water), info), dry = computeTile(leaf(1, water), info);
  assert.equal(vertices(wet, 'tile:landcover'), undefined);
  assert.equal(vertices(wet, 'geo:bank'), undefined);
  const bank = vertices(dry, 'geo:bank');
  assert.ok(bank.length > 0);
  for (let i = 0; i < bank.length; i += 3) assert.ok(close(bank[i], 0));
});

test('the tile bank uses lit, double-sided wet earth and follows the night tone', () => {
  const shared = createSharedResources(manifest);
  const material = shared.material('geo:bank');
  assert.ok(material.isMeshStandardMaterial);
  assert.equal(material.side, THREE.DoubleSide);
  assert.equal('#' + material.color.getHexString(), WET_BANK_COLOR);
  const shader = {uniforms: {}, fragmentShader: THREE.ShaderLib.standard.fragmentShader};
  material.onBeforeCompile(shader);
  assert.equal(shader.uniforms.nightTone, nightTone);
  shared.dispose();
});

test('a bank on a coarse terrain triangle ignores a high survey sample omitted from that mesh', () => {
  const size = 48, bounds = [...at(0, size), ...at(size, 0)];
  const grid = {bbox: bounds, columns: 13, rows: 13, elevations: Array(169).fill(100)};
  grid.elevations[5 * grid.columns + 6] = 125;
  const input = {origin: [0, 0], bbox: bounds, tile_size_m: size, terrain: {datum_m: 100, lattices: [grid]}};
  const info = tileInfo(input);
  info.ground.renderStride = 4;
  const tile = {column: 0, row: 0, terrain: grid, bbox: bounds,
    shorelines: [polygon([[-1,-1],[24,-1],[24,49],[-1,49],[-1,-1]])]};
  const out = computeTile(tile, info);
  const bank = vertices(out, 'geo:bank');
  assert.ok(bank.length > 0);
  for (let i = 1; i < bank.length; i += 3) assert.ok(bank[i] <= 0);
});
