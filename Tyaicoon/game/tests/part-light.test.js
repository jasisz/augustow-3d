import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from 'three';
import {assembleLandmark, createLandmarkBatches, installArchitecturalLight, landmarkBatchMesh, landmarkGeometry} from '../src/architecture.js';
import {darkness} from '../src/building-light.js';
import {leafRecord} from '../src/landmark-record.js';
import {createFalter, FAIL_MS, falteringSign, lampFalter, lightOf, RETURN_MS} from '../src/part-light.js';
import {createTileModel} from '../src/tiles.js';

const project = ([x, z]) => [x, z];
const wall = {kind: 'box', color: '#9ca7b2', center: [0, 5, 0], size: [12, 10, 1]};
const face = {kind: 'mesh', color: '#e9ebe8', vertices: [[0, 4, 1], [.1, 4, 1], [.1, 6, 1], [0, 6, 1]], faces: [[0, 1, 2], [0, 2, 3]],
  light: {color: '#ff2f1c', strength: 2, falters: {share: 1, every_s: [50, 130], dark_s: [5, 20]}}};
const halo = {...face, color: '#9ca7b2', light: {color: ['#ff0000', '#000000', '#00ff00', '#0000ff'], falters: {share: [0, .25, .5, 1]}}};
const spec = parts => ({target: 'sign', origin: [10, 5], parts});
const night = ({geometry}) => geometry.getAttribute('nightSurface');
const near = (a, b) => a.forEach((v, i) => assert.ok(Math.abs(v - b[i]) < 1e-6, `${a} is not ${b}`));
const red = new THREE.Color('#ff2f1c');

test('a lit part sends out its colour, one for the part or one per vertex; a model without any is as before', () => {
  const surface = night(landmarkGeometry(spec([wall, face, halo]), project, () => 0));
  for (let i = 0; i < 24; i++) assert.equal(surface.getX(i), 0);
  for (let i = 24; i < 28; i++) near([surface.getX(i), surface.getY(i), surface.getZ(i), surface.getW(i)], [11, 2 * red.r, 2 * red.g, 2 * red.b]);
  near([...surface.array.slice(4 * 28)], [10, 1, 0, 0, 10.25, 0, 0, 0, 10.5, 0, 1, 0, 11, 0, 0, 1]);
  assert.equal(landmarkGeometry(spec([wall]), project, () => 0).geometry.hasAttribute('nightSurface'), false);
  assert.deepEqual([...lightOf({color: '#ffffff'}, 7)], [10, 1, 1, 1]);
});

test('a patterned mesh that is taken apart at its creases keeps the light of every corner', () => {
  const bent = {...halo, pattern: 'brick', vertices: [[0, 0, 0], [3, 0, 0], [3, 3, 0], [0, 3, 3]], faces: [[0, 1, 2], [0, 2, 3]]};
  const surface = night(landmarkGeometry(spec([bent]), project, () => 0));
  assert.equal(surface.count, 6);
  assert.deepEqual([0, 1, 2, 3, 4, 5].map(i => surface.getX(i)), [10, 10.25, 10.5, 10, 10.5, 11]);
});

test('the window material draws it: no new material, dark by day', () => {
  const lit = assembleLandmark(spec([wall, face]), project, () => 0), window = assembleLandmark(spec([wall, {...wall, illumination: 'window'}]), project, () => 0);
  for (const mesh of [lit, window]) installArchitecturalLight(mesh, {id: 'sign', properties: {}});
  assert.equal(lit.material, window.material);
  const shader = {...THREE.ShaderLib.standard, uniforms: {}};
  lit.material.onBeforeCompile(shader);
  assert.equal(shader.uniforms.windowNight, darkness);
  assert.equal(shader.uniforms.lampFalter, lampFalter);
  assert.match(shader.fragmentShader, /glow = vNightSurface\.yzw \* \(1\. - clamp\(role - 10\., 0\., 1\.\) \* \(1\. - lampFalter\)\)/);
  assert.match(shader.fragmentShader, /totalEmissiveRadiance \+= windowNight\*glow/);
});

test('from far off the sign is there, whole and steady', () => {
  // A parent tile leaves out what is smaller than 8 m, and a leaf's far tiers what is thin: not the sign.
  const parent = landmarkGeometry(spec([wall, face, {...face, light: undefined}]), project, () => 0, [0, 0], {dropBelow: 8}).geometry;
  assert.equal(parent.getAttribute('position').count, 28);
  assert.equal(parent.getAttribute('nightSurface').getX(24), 10);
  const {tiers} = landmarkGeometry(spec([wall, face, {...face, light: undefined}]), project, () => 0, [0, 0], {tiers: true});
  assert.equal(tiers.counts[0], 12 + 2);
  assert.equal(tiers.counts.at(-1), 2);
});

test('two models with signs make one batch and pick apart', () => {
  const batches = createLandmarkBatches();
  for (const id of ['a', 'b']) batches.add(landmarkGeometry(spec([wall, face]), project, () => 0).geometry, 'landmark', {entry: {feature: {id, properties: {}}}});
  const records = batches.finish();
  assert.equal(records.length, 1);
  const mesh = landmarkBatchMesh({...records[0], material: new THREE.MeshStandardMaterial()});
  assert.equal(mesh.userData.featureAt({faceIndex: 13}).id, 'a');
  assert.equal(mesh.userData.featureAt({faceIndex: 27}).id, 'b');
});

test('the main thread keeps the times of a faltering sign when the parts are gone', () => {
  const {architecture: [sign, plain]} = leafRecord({architecture: [spec([wall, face]), spec([wall])]});
  assert.deepEqual(sign.falters, {every_s: [50, 130], dark_s: [5, 20]});
  assert.equal('parts' in sign, false);
  assert.equal('falters' in plain, false);
  assert.deepEqual(falteringSign(sign), sign.falters);
  const record = (displayed, parent) => ({displayed, entry: {parent}, render: {architecture: [sign, plain]}});
  const model = createTileModel({frame: {project}, loaded: () => [record(true, false), record(false, false), record(true, true)]}, {});
  assert.deepEqual(model.falteringSigns(), [{every_s: [50, 130], dark_s: [5, 20], x: 10, z: 5}]);
});

// A clock, its timers, and a viewer that draws a frame every 16 ms only when somebody asked for one.
function stage({watched = {every_s: [50, 130], dark_s: [5, 20]}, still = false, seed = 7} = {}) {
  const at = {now: 0, watched, still, frames: 0, asked: false, looks: 0, levels: []}, timers = new Map();
  let id = 0;
  const falter = createFalter({seed, now: () => at.now, still: () => at.still, requestRender: () => { at.asked = true; },
    watched: () => { at.looks++; return at.watched; },
    setTimer: (f, ms) => { timers.set(++id, [at.now + ms, f]); return id; }, clearTimer: key => timers.delete(key)});
  at.run = (ms, step = 16) => {
    for (const end = at.now + ms; at.now < end; at.now += step) {
      for (const [key, [due, f]] of [...timers]) if (due <= at.now) { timers.delete(key); f(); }
      falter.frame();
      if (!at.asked) continue;
      at.asked = false; at.frames++; falter.drawn();
      at.levels.push([at.now, lampFalter.value]);
    }
  };
  return Object.assign(at, {falter, timers});
}

test('a sign stutters, goes dark, stutters and is back, and nothing is drawn in between', t => {
  const s = stage();
  t.after(() => s.falter.dispose());
  s.run(49000);
  assert.equal(s.frames, 0);
  assert.equal(s.falter.state, 'lit');
  while (s.falter.state !== 'dark') s.run(16);
  const failing = s.frames;
  assert.ok(failing > 15 && failing < FAIL_MS / 36 + 4, `${failing} frames`);
  assert.equal(lampFalter.value, 0);
  const out = s.now;
  s.run(4500);
  assert.equal(s.frames, failing);
  while (s.falter.state !== 'lit') s.run(16);
  assert.ok(s.now - out >= 5000 && s.now - out <= 20000 + RETURN_MS + 50);
  assert.equal(lampFalter.value, 1);
  assert.ok(s.frames - failing < RETURN_MS / 36 + 4);
  // Fewer than three flashes in any second, counted as rises of the level through a half.
  const rises = s.levels.flatMap(([time, level], i) => i && level >= .5 && s.levels[i - 1][1] < .5 ? [time] : []);
  for (const time of rises) assert.ok(rises.filter(other => other >= time && other < time + 1000).length < 3);
  const frames = s.frames;
  s.run(40000);
  assert.equal(s.frames, frames);
});

test('gaps are irregular, about one to two minutes, and the same at any frame rate', t => {
  const events = step => {
    const s = stage(), found = [];
    t.after(() => s.falter.dispose());
    for (let was = 'lit'; found.length < 12; was = s.falter.state) { s.run(step, step); if (was === 'lit' && s.falter.state === 'failing') found.push(s.now); }
    return found;
  };
  const fast = events(8), slow = events(40);
  const gaps = fast.slice(1).map((time, i) => (time - fast[i]) / 1000);
  assert.ok(gaps.every(gap => gap > 50 && gap < 160), String(gaps));
  assert.ok(new Set(gaps.map(Math.round)).size > 6);
  fast.forEach((time, i) => assert.ok(Math.abs(time - slow[i]) < 100 * (i + 1)));
});

test('nobody at the sign, or reduced motion: steady, and not one frame', t => {
  for (const options of [{watched: null}, {still: true}]) {
    const s = stage(options);
    t.after(() => s.falter.dispose());
    s.run(600000);
    assert.equal(s.frames, 0);
    assert.equal(lampFalter.value, 1);
    assert.ok(s.looks < 125);
    if (options.still) assert.equal(s.falter.force(), false);
  }
});

test('an event can be forced; leaving while it is dark makes the sign whole with the next picture', t => {
  const s = stage();
  t.after(() => s.falter.dispose());
  assert.equal(s.falter.force(8), true);
  assert.equal(s.falter.force(8), false);
  s.run(FAIL_MS + 100);
  assert.equal(s.falter.state, 'dark');
  s.watched = null;
  const frames = s.frames;
  s.run(3000);
  assert.equal(s.frames, frames);     // the camera rests: still dark, still idle
  s.falter.drawn();
  assert.equal(s.falter.state, 'lit');
  assert.equal(lampFalter.value, 1);
});
