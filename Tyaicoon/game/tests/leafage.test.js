// SPDX-License-Identifier: GPL-3.0-or-later
import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from 'three';
import {assembleLandmark, landmarkGeometry} from '../src/architecture.js';
import {leafSeason, setFoliage} from '../src/foliage.js';
import {LEAF_PATTERNS, isLeafage, leafTexels} from '../src/leafage.js';
import {degreesOn} from '../src/season-calendar.js';

const project = () => [0, 0];
const lower = '#446633', upper = '#668844';
// A small diamond-shaped shrub in two tones: the facets above and below share the four points of its waist, each with their own vertices.
const waist = [[1, 1, 0], [0, 1, 1], [-1, 1, 0], [0, 1, -1]];
const shrub = (pattern, top = upper) => [
  {kind: 'mesh', color: top, pattern, vertices: [...waist, [0, 2, 0]], faces: [[1, 0, 4], [2, 1, 4], [3, 2, 4], [0, 3, 4]]},
  {kind: 'mesh', color: lower, pattern, vertices: [...waist, [0, 0, 0]], faces: [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]},
];
const build = parts => landmarkGeometry({origin: [0, 0], parts}, project, () => 0).geometry;
const at = (attribute, i) => [attribute.getX(i), attribute.getY(i), attribute.getZ(i)];

test('leaves cost no vertex and no triangle, and their light goes round the plant', () => {
  const plain = build(shrub()), leafy = build(shrub('leaf'));
  assert.deepEqual([leafy.index.count, leafy.attributes.position.count], [plain.index.count, plain.attributes.position.count]);
  assert.deepEqual(Object.keys(leafy.attributes), Object.keys(plain.attributes));
  assert.deepEqual([...new Set(leafy.attributes.masonry.array)], [LEAF_PATTERNS.leaf]);
  for (let i = 0; i < 4; i++) {
    const [x, y, z] = at(leafy.attributes.normal, i), out = waist[i];
    assert.ok(Math.abs(y) < 1e-6 && x * out[0] + z * out[2] > 0.999, 'the waist faces straight out');
    assert.deepEqual([x, y, z], at(leafy.attributes.normal, i + 5));
    assert.ok(Math.abs(plain.attributes.normal.getY(i)) > 0.3, 'a plain part keeps its facets');
  }
});

test('greens run into each other, a blossom stays beside its leaves', () => {
  const both = [lower, upper].map(c => new THREE.Color(c)), {color} = build(shrub('needle')).attributes;
  assert.ok(Math.abs(color.getY(0) - (both[0].g + both[1].g) / 2) < 1e-6);
  assert.ok(Math.abs(color.getY(4) - both[1].g) < 1e-6);
  const pink = new THREE.Color('#d67a8c'), flowering = build(shrub('leaf', '#d67a8c')).attributes.color;
  assert.deepEqual(at(flowering, 0).map(Math.fround), [pink.r, pink.g, pink.b].map(Math.fround));
  assert.ok(Math.abs(flowering.getY(5) - both[0].g) < 1e-6);
});

test('the leaves of a landmark follow the day shown, needles do not', () => {
  const {material} = assembleLandmark({origin: [0, 0], parts: shrub('leaf')}, project, () => 0);
  const shader = {uniforms: {}, vertexShader: '#include <project_vertex>', fragmentShader: '#include <common>\n#include <emissivemap_fragment>'};
  material.onBeforeCompile(shader);
  assert.equal(shader.uniforms.cityLeaves.value, leafSeason);
  assert.match(shader.fragmentShader, /if \(!needles && cityLeaves/);
  // The normals are round, so the leaves are laid by the true face; by the round one they were drawn out into streaks.
  assert.match(shader.fragmentShader, /vec3 face = normalize\(cross\(dFdx\(vViewPosition\)/);
  assert.doesNotMatch(shader.fragmentShader, /level = abs\(vWallNormal/);
  try {
    setFoliage(degreesOn('2026-01-20'));
    assert.deepEqual([leafSeason.bare, leafSeason.tint], [1, 0]);
    setFoliage(degreesOn('2026-10-14'));
    assert.ok(leafSeason.tint > 0.9 && leafSeason.turned > 0.9 && leafSeason.bare < 0.1);
    setFoliage(degreesOn('2026-07-01'));
    assert.deepEqual({...leafSeason}, {turned: 1, tint: 0, bare: 0, fresh: 0});
  } finally {
    setFoliage({season: 'summer', bare: 0});
  }
  assert.ok(isLeafage(LEAF_PATTERNS.needle) && !isLeafage(5));
});

test('the leaves keep the mean tone and the mean lean, so a far plant has the colour it was given', () => {
  const texels = leafTexels(64, 600), sums = [0, 0, 0];
  for (let i = 0; i < texels.length; i++) if (i % 4 < 3) sums[i % 4] += texels[i] / (texels.length / 4);
  for (const mean of sums) assert.ok(Math.abs(mean - 127.5) < 8, `mean ${mean}`);
  assert.deepEqual(leafTexels(64, 600), texels, 'the same leaves every time');
});
