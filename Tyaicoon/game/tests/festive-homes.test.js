import assert from 'node:assert/strict';
import test from 'node:test';
import {readFileSync} from 'node:fs';
import * as THREE from 'three';
import {appendOrdinaryBuilding} from '../src/building-fabric.js';
import {footprintShape} from '../src/footprint-shape.js';
import {cellDetail, createFestiveHomes} from '../src/festive-homes.js';
import {createDecorations} from '../src/decorations.js';

const cell = (at, extra = {}) => ({at, y: 5, low: 0, high: 12, trees: 1, far: 2, wash: 1, rows: 5, ...extra});
const index = {version: 1, cell_m: 1000, palettes: [['#ffffff', '#ffffff', '#ffffff', '#ffffff']], cells: [cell([0, 0]), cell([5000, 0])]};
const parts = ['a'.repeat(64), 'b'.repeat(64)];
const project = ([x, z]) => [x, z];
const settled = () => new Promise(resolve => setTimeout(resolve, 5));

function homes(read = async () => new ArrayBuffer(6 * 16)) {
  const asked = [];
  const layer = createFestiveHomes({index, parts, project, uniforms: {power: {value: 1}, viewportHeight: {value: 1}}, measure() {}, changed() {},
    read: file => { asked.push(file); return read(file); }});
  return {layer, asked};
}

test('detail falls with the distance, and by day only what is close is drawn', () => {
  const c = cell([0, 0]);
  assert.deepEqual(cellDetail(c, 0, 1), {rows: 5, trees: true});
  assert.deepEqual(cellDetail(c, 500, 1), {rows: 3, trees: true});
  assert.deepEqual(cellDetail(c, 500, 0), {rows: 0, trees: true});
  assert.deepEqual(cellDetail(c, 1500, 1), {rows: 2, trees: false});
  assert.deepEqual(cellDetail(c, 9000, 1), {rows: 0, trees: false});
  assert.deepEqual(cellDetail(c, 100, 0), {rows: 5, trees: true});
  assert.deepEqual(cellDetail(c, 1000, 0), {rows: 0, trees: false});
});

test('a cell is asked for once when the camera comes near and given back when it leaves', async () => {
  const {layer, asked} = homes();
  layer.follow(new THREE.Vector3(0, 20, 0), 1);
  layer.follow(new THREE.Vector3(9, 20, 0), 1);
  await settled();
  assert.deepEqual(asked, ['decorations-aaaaaaaaaaaaaaaa.bin']);
  assert.deepEqual([layer.stats().ready, layer.stats().rows, layer.stats().drawCalls], [1, 5, 2]);
  assert.equal(layer.object.children.length, 2);
  layer.follow(new THREE.Vector3(5000, 20, 0), 1);
  await settled();
  assert.equal(asked.length, 2);
  assert.deepEqual([layer.stats().ready, layer.object.children.length], [1, 2]);
});

test('a file of a wrong size is refused, and not asked for without end', async () => {
  const warn = console.warn;
  console.warn = () => {};
  const {layer, asked} = homes(async () => new ArrayBuffer(7));
  for (let i = 0; i < 9; i++) { layer.follow(new THREE.Vector3(10 * i, 20, 0), 1); await settled(); }
  console.warn = warn;
  assert.equal(asked.length, 3);
  assert.equal(layer.stats().ready, 0);
});

test('out of season nothing is asked for, and the homes come and go with their group', async () => {
  const asked = [], parent = new THREE.Group(), camera = new THREE.PerspectiveCamera();
  const group = {id: 'homes', from: '12-06', to: '01-06', file: 'decorations-1.json', parts};
  const decorations = createDecorations({groups: [group], baseUrl: 'https://example.org/town/', parent, project, load: async url => {
    asked.push(url.pathname.split('/').pop());
    return {ok: true, json: async () => ({version: 1, models: {}, sites: [], homes: index}), arrayBuffer: async () => new ArrayBuffer(6 * 16)};
  }});
  decorations.setLamps(1);
  await decorations.setDate('2026-11-30');
  decorations.follow(camera);
  assert.deepEqual(asked, []);
  await decorations.setDate('2026-12-24');
  decorations.follow(camera);
  await settled();
  assert.deepEqual(asked, ['decorations-1.json', 'decorations-aaaaaaaaaaaaaaaa.bin']);
  assert.equal(decorations.stats()[0].homes.ready, 1);
  await decorations.setDate('2027-01-07');
  assert.ok(!parent.children[0].visible);
  await decorations.setDate('2026-12-26');
  assert.ok(parent.children[0].visible);
  assert.equal(asked.length, 2);
});

// The build places things from the footprint alone (harness/festive_homes.py). Here its places meet the walls the game draws.
test('eaves, windows and doors taken by the build are where the game draws them', () => {
  const homes = JSON.parse(readFileSync(new URL('./fixtures/festive-walls.json', import.meta.url)));
  assert.equal(homes.length, 34);
  for (const {ring, properties, edges, windows, door} of homes) {
    const name = `${properties.fabric.family} ${properties.roof_parts?.map(row => row[0]).join(" + ") ?? properties.fabric.roof}`;
    const {positions: p, uvs, colors, ...out} = {positions: [], uvs: [], colors: []};
    const part = appendOrdinaryBuilding({id: 'x', properties}, footprintShape([ring], ([x, y]) => [x, -y]), 0, () => 0, Object.assign(out, {positions: p, uvs, colors}));
    const vertex = i => new THREE.Vector3(p[3 * i], p[3 * i + 1], p[3 * i + 2]);
    const roof = Array.from({length: part.end - part.wallEnd}, (_, i) => vertex(part.wallEnd + i));
    for (const e of edges) for (const at of [e.slice(0, 3), e.slice(3)]) {
      assert.ok(roof.some(v => v.distanceTo(new THREE.Vector3(...at)) < 0.02), `${name}: a roof edge ends at ${at}`);
    }
    for (const [x0, z0, x1, z1, sill, height] of windows) {
      const middle = new THREE.Vector3((x0 + x1) / 2, sill + height / 2, (z0 + z1) / 2);
      let cell = null;
      for (let i = part.start; i < part.wallEnd && !cell; i += 3) {
        const triangle = new THREE.Triangle(vertex(i), vertex(i + 1), vertex(i + 2)), on = triangle.closestPointToPoint(middle, new THREE.Vector3());
        if (on.distanceTo(middle) > 0.01) continue;
        const w = triangle.getBarycoord(on, new THREE.Vector3()).toArray();
        cell = [3, 1].map((bays, k) => bays * w.reduce((sum, v, j) => sum + v * uvs[2 * (i + j) + k], 0) % 1);
      }
      assert.ok(cell && Math.abs(cell[0] - 0.5) < 0.02 && Math.abs(cell[1] - 0.5) < 0.08, `${name}: a window in the middle of its bay, got ${cell}`);
    }
    const leaf = new THREE.Color('#504e46'), leaves = [];
    for (let i = part.start; i < part.end; i++) if (Math.abs(colors[3 * i] - leaf.r) + Math.abs(colors[3 * i + 1] - leaf.g) < 1e-6) leaves.push(vertex(i).setY(0));
    if (door) assert.ok(leaves.some(v => v.distanceTo(new THREE.Vector3((door[0] + door[2]) / 2, 0, (door[1] + door[3]) / 2)) < 0.75), `${name}: the door`);
  }
});
