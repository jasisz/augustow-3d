import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from 'three';
import {appendOrdinaryBuilding} from '../src/building-fabric.js';
import {partsRoof, validRoofParts} from '../src/roof-parts.js';

const shapeOf = points => new THREE.Shape(points.map(([x, y]) => new THREE.Vector2(x, y)));
const area = faces => faces.reduce((sum, f) => sum + THREE.ShapeUtils.area(f), 0);
const house = shapeOf([[0, 0], [12, 0], [12, 8], [0, 8]]);
// A main house of 12 by 8 m and a wing of 5 by 6 m in front of it.
const ell = shapeOf([[0, 0], [12, 0], [12, 8], [0, 8], [0, 0]].slice(0, 4).toSpliced(1, 0, [2, 0], [2, -6], [7, -6], [7, 0]));
const wing = [['gabled', 0, 3, 12, 8, 0, 3, 7], ['gabled', -1.5, 0, 14, 5, 90, 3, 5.5]];

test('rows are checked before they are drawn', () => {
  assert.ok(validRoofParts(wing));
  assert.ok(!validRoofParts([]));
  assert.ok(!validRoofParts([['gabled', 0, 0, 12, 8, 0, 7, 3]]), 'the ridge is above the eave');
  assert.ok(!validRoofParts([['hipped', 0, 0, 12, 8, 0, 3, 7]]), 'a hip needs its run');
  assert.ok(!validRoofParts([['tent', 0, 0, 12, 8, 0, 3, 7]]));
  assert.ok(!validRoofParts([['around', 0, 0, 12, 8, 0, 3, 7, 0, 3, 4], wing[0]]), 'around stands alone');
});

test('a gable runs along its own ridge, not along the longest wall', () => {
  const roof = partsRoof(house, [['gabled', 0, 0, 8, 12, 90, 3, 6]]);
  assert.ok(Math.abs(roof.lowest - 3) < 1e-9);
  assert.ok(Math.abs(roof.heightAt(new THREE.Vector2(6, 1)) - 6) < 1e-9);
  assert.ok(Math.abs(roof.heightAt(new THREE.Vector2(3, 7)) - 4.5) < 1e-9);
  assert.ok(Math.abs(area(roof.faces) - 96) < 1e-6);
  // The long walls carry the gables, the short ones the eaves.
  const tops = roof.runs[0].map(([run]) => Math.max(...run.tops.flatMap(top => [top.ha, top.hb])));
  assert.deepEqual(tops.map(v => +v.toFixed(6)), [6, 3, 6, 3]);
  assert.equal(roof.steps.length, 0);
});

test('a wing meets the main slope in a valley and covers the plan once', () => {
  const roof = partsRoof(ell, wing);
  assert.ok(Math.abs(area(roof.faces) - (96 + 30)) < 1e-5);
  for (const [i, face] of roof.faces.entries()) {
    face.forEach((p, k) => {
      const middle = p.clone().multiplyScalar(.98).addScaledVector(face[(k + 1) % 3], .01).addScaledVector(face[(k + 2) % 3], .01);
      assert.ok(Math.abs(roof.faceSamples[3 * i + k].height + roof.lowest - roof.heightAt(middle)) < .15);
    });
  }
  assert.equal(roof.runs[0].flat().length, 8, 'every wall is one stretch');
});

test('a low part beside a tall one leaves a wall between them and its own eave', () => {
  const rows = [['gabled', -2, 0, 8, 8, 0, 5, 8], ['shed', 4, 0, 8, 4, 90, 2.4, 3.2]];
  const roof = partsRoof(house, rows);
  assert.equal(roof.steps.length > 0, true);
  const [front] = roof.runs[0];
  assert.deepEqual(front.map(run => +run.low.toFixed(3)), [5, 2.4]);
  const risen = roof.steps.reduce((sum, s) => sum + s.a.distanceTo(s.b) * (s.highA + s.highB - s.lowA - s.lowB) / 2, 0);
  assert.ok(Math.abs(risen - (8 * 6.5 - 8 * 3.2)) < .01, 'the wall shows between the two roofs');
});

test('strips no part covers keep a roof', () => {
  const roof = partsRoof(house, [['flat', -1, 0, 10, 8, 0, 3, 3]]);
  assert.ok(Math.abs(area(roof.faces) - 96) < 1e-6);
});

test('an ordinary building keeps its walls under the measured eaves', () => {
  const build = roof_parts => {
    const out = {positions: [], uvs: [], colors: []};
    const properties = {height_m: 7, fabric: {family: 'plaster', roof: 'gabled'}, roof_parts};
    const part = appendOrdinaryBuilding({id: 'building-osm-way-1', properties}, ell, 100, () => 100, out);
    const ys = [];
    for (let i = part.start * 3 + 1; i < part.end * 3; i += 3) ys.push(out.positions[i]);
    return {part, out, top: Math.max(...ys), low: Math.min(...ys)};
  };
  const measured = build(wing), plain = build(undefined);
  assert.ok(measured.out.positions.every(Number.isFinite));
  assert.ok(measured.top >= 107 && measured.top < 107.7);
  assert.ok(Math.abs(measured.low - 99.85) < 1e-9);
  assert.ok(measured.part.surfaceNormals.length < (measured.part.end - measured.part.surfaceStart) * 3, 'the chimney follows the roof');
  assert.deepEqual(build([['gabled', 0, 0]]).out.positions, plain.out.positions, 'rows that do not hold are left out');
});

test('a hip whose corners meet in one point covers its plan once', () => {
  for (const [run, turn] of [[4, 0], [2.7, 14.9], [4, 14.9], [6, 90]]) {
    const roof = partsRoof(house, [['hipped', -.2, .1, 14, 10, turn, 3, 6, 0, 3, run], ['shed', 4, 0, 9, 4, 90, 2.4, 3.2]]);
    assert.ok(Math.abs(area(roof.faces) - 96) < 1e-5, `run ${run}, turn ${turn}`);
  }
});
