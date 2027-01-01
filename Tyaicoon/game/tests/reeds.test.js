import assert from 'node:assert/strict';
import test from 'node:test';
import {scatterReeds, reedGeometry, reedMesh, reedTexels} from '../src/reeds.js';
import {reedSeason, setFoliage} from '../src/foliage.js';

const ring = (x0, z0, x1, z1) => [[x0, z0], [x1, z0], [x1, z1], [x0, z1], [x0, z0]];
const bed = (rings, cover = 'reed') => ({properties: {cover}, geometry: {type: 'Polygon', coordinates: rings}});
const scatter = (features, offset = [0, 0], square = [-50, -50, 50, 50]) =>
  scatterReeds(features, {project: p => p, offset, elevation: () => 3, square});
const points = places => Array.from({length: places.length / 4}, (_, i) => [...places.slice(4 * i, 4 * i + 4)]);

test('tufts stand in the bed and not in its holes or on other covers', () => {
  const places = points(scatter([bed([ring(-20, -20, 20, 20), ring(-8, -8, 8, 8)]), bed([ring(25, 25, 40, 40)], 'meadow')]));
  assert.ok(places.length > 130 && places.length < 300, `${places.length} tufts`);
  for (const [x, y, z, size] of places) {
    assert.ok(Math.abs(x) <= 20 && Math.abs(z) <= 21.2 && !(Math.abs(x) < 8 && Math.abs(z) < 6.8), `${x} ${z}`);
    assert.ok(Math.abs(y - 2.95) < 1e-5);
    const height = (size % 1) * 8;
    assert.ok(height > 1.3 && height < 2.35, `height ${height}`);
  }
});

test('two tiles share a bed without a gap or a doubled tuft', () => {
  const whole = points(scatter([bed([ring(-20, -20, 20, 20)])], [0, 0], [-50, -50, 50, 50]));
  // The same bed, cut at x = 0 into tiles whose origins lie at -50 and +50.
  const left = points(scatter([bed([ring(30, -20, 70, 20)])], [-50, 0], [-50, -50, 50, 50])).map(p => [p[0] - 50, p[2]]);
  const right = points(scatter([bed([ring(-70, -20, -30, 20)])], [50, 0], [-50, -50, 50, 50])).map(p => [p[0] + 50, p[2]]);
  const key = ([x, z]) => `${x.toFixed(2)} ${z.toFixed(2)}`;
  assert.deepEqual([...left, ...right].map(key).sort(), whole.map(p => key([p[0], p[2]])).sort());
});

test('a tile draws its tufts in one call of two triangles each', () => {
  const places = scatter([bed([ring(-20, -20, 20, 20)])]), card = reedGeometry();
  const {lod, geometry} = reedMesh(places, card, null);
  assert.equal(geometry.instanceCount, places.length / 4);
  assert.equal(geometry.index, card.index);
  assert.equal(card.index.count, 6);
  assert.equal(lod.levels.length, 2);
  assert.ok(geometry.boundingBox.max.y > 4.5 && geometry.boundingBox.max.x >= 19);
});

test('reeds are green in summer and straw in winter', () => {
  setFoliage({season: 'winter', bare: 1, tint: 0, fresh: 0});
  assert.equal(reedSeason.dry, 1);
  setFoliage({season: 'summer', bare: 0});
  assert.equal(reedSeason.dry, 0);
});

test('the card has stems at the foot and air between them at the top', () => {
  const size = 128, texels = reedTexels(size);
  const filled = row => { let n = 0; for (let x = 0; x < size; x++) n += texels[(row * size + x) * 4 + 3] > 0; return n / size; };
  assert.ok(filled(8) > 0.35 && filled(8) < 0.95, String(filled(8)));
  assert.ok(filled(118) < 0.35, String(filled(118)));
});
