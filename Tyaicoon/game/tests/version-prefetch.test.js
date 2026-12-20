import test from 'node:test';
import assert from 'node:assert/strict';
import * as THREE from 'three';
import {createTileManager, sceneFrame, visibleLeaves} from '../src/tiles.js';
import {createVersionPrefetch} from '../src/hud/version-prefetch.js';

const bbox = [9.97, 49.97, 10.03, 50.03];
const at = new URL('https://example.test/other/scene.json');
const place = {lon: 10, lat: 50};
const tiles = Array.from({length: 24}, (_, i) => ({column: i, row: 0, file: i + '.json', gzip_bytes: 150_000, bytes: 800_000}));

test('preview follows the destination stream, including a rotated tripod with a different origin', () => {
  const manifest = {bbox, origin: [10.011, 49.997], tile_size_m: 100, tiles: []};
  for (let column = 9; column >= -14; --column) for (let row = 10; row >= -12; --row) {
    manifest.tiles.push({column, row, file: column + '-' + row + '.json'});
  }
  const frame = sceneFrame(manifest);
  const target = new THREE.Vector3(1800, 20, -900);
  const camera = new THREE.PerspectiveCamera(42, 0.5, 1, 2000);
  camera.userData.viewportHeight = 950;
  for (const tripod of [false, true]) {
    const state = tripod ? {camera: {lon: 0, lat: 0}, photo: {...place, height: 7}} : {camera: place};
    if (tripod) {
      camera.position.set(1234, 27, -321);
      camera.rotation.set(-0.15, -Math.PI / 2, -0.2, 'YXZ');
      camera.fov = 18;
    } else {
      camera.position.copy(target).add(new THREE.Vector3(80, 175, 300));
      camera.lookAt(target);
    }
    camera.updateProjectionMatrix();
    camera.updateMatrixWorld();
    const before = camera.position.clone();
    const queue = visibleLeaves(manifest, camera, target, state, 900, 2);
    assert.deepEqual(camera.position, before);
    assert.ok(queue.length >= 8);
    const [x, z] = frame.project([place.lon, place.lat]);
    const other = camera.clone();
    if (tripod) other.position.set(x, 7, z);
    else other.position.set(x + 80, 175, z + 300);
    other.updateMatrixWorld();
    let lead;
    const manager = createTileManager({manifest, ceilingBytes: 1e8, maxParentLevel: 2,
      builder: {buildParent() {}, prefetch(parents, options) { lead = options.lead; }}, baseUrl: at});
    manager.prefetchFor(other, new THREE.Vector3(x, 0, z), 900);
    assert.deepEqual(queue.map(t => new URL(t.file, at).href), lead);
    assert.ok(queue.length < manifest.tiles.length);
    if (tripod) {
      assert.equal(queue[0].column, -8);
      assert.ok(queue.some(t => t.column >= 0), 'the long lens faces east');
      assert.ok(queue.every(t => t.column >= -9), 'only the adjacent box can extend behind the eye');
    }
    manager.dispose();
  }
});

function setup(t, {entries = tiles, bounds = bbox, download, read} = {}) {
  let state = {camera: place}, moved, manifests = 0;
  const calls = [];
  t.mock.method(globalThis, 'fetch', async (url, {signal, priority}) => {
    if (url.href === at.href) {
      manifests++;
      return {ok: true, json: read ?? (() => ({bbox, tiles: entries}))};
    }
    calls.push({url, signal, priority});
    return {ok: true, arrayBuffer: () => download?.(signal)};
  });
  const start = createVersionPrefetch({at, bbox: bounds, view: {
    state: () => state, onMove(fn) { moved = fn; },
    leaves: (scene, view) => scene.tiles.slice(view.offset ?? 0),
  }});
  return {start, calls, manifests: () => manifests, move(next) { state = next; moved(); }};
}

test('the first eight use gzip costs and switch intent extends the same queue once', async t => {
  const {start, calls, manifests} = setup(t);
  await start();
  assert.equal(calls.length, 8);
  assert.ok(calls.every(call => call.priority === 'low' && call.signal instanceof AbortSignal));
  await Promise.all([start(true), start(true)]);
  await start(true);
  assert.equal(manifests(), 1);
  assert.deepEqual(calls.map(c => c.url.href), tiles.slice(0, 16).map(entry => new URL(entry.file, at).href));
});

test('the compressed byte cap stops at the queue head, with a raw-size fallback for older manifests', async t => {
  const entries = tiles.map((tile, i) => ({...tile, gzip_bytes: i === 0 ? undefined : i === 1 ? 1_200_000 : 100}));
  const {start, calls} = setup(t, {entries});
  await start();
  assert.equal(calls.length, 2);
  await start(true);
  assert.equal(calls.length, 16);
});

test('a gesture during manifest download widens the pending job without duplicate requests', async t => {
  const {promise, resolve} = Promise.withResolvers();
  const {start, calls, manifests} = setup(t, {read: () => promise});
  const pending = start();
  const intent = start(true);
  resolve({tiles, bbox});
  await Promise.all([pending, intent]);
  assert.equal(manifests(), 1);
  assert.equal(calls.length, 16);
});

test('a move cannot replenish the compressed byte budget', async t => {
  t.mock.timers.enable({apis: ['setTimeout']});
  const entries = tiles.map((tile, i) => ({...tile, gzip_bytes: i < 4 ? 600_000 : 100_000}));
  const {start, calls, move} = setup(t, {entries});
  await start();
  assert.equal(calls.length, 3);
  move({camera: place, offset: 4});
  t.mock.timers.tick(500);
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(calls.length, 5);
  assert.equal(calls[4].url.href, new URL('5.json', at).href);
});

test('both the switch bounds and the destination manifest can rule out a view', async t => {
  const outside = [11, 51, 12, 52];
  const {start, move, manifests, calls} = setup(t, {bounds: outside});
  await start(true);
  assert.equal(manifests(), 0);
  move({camera: {lon: 11.5, lat: 51.5}});
  await start();
  assert.equal(manifests(), 1);
  assert.equal(calls.length, 0);
});

test('a pan interrupts bodies immediately and only spends the remaining budget after settling', async t => {
  t.mock.timers.enable({apis: ['setTimeout']});
  let block = true;
  const {calls, start, move, manifests} = setup(t, {download: signal => block &&
    new Promise((resolve, reject) => signal.addEventListener('abort', () => reject(signal.reason)))});
  const pending = start();
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(calls.length, 4);
  move({camera: place, offset: 5});
  assert.ok(calls.every(c => c.signal.aborted));
  await pending;
  block = false;
  t.mock.timers.tick(250);
  move({camera: place, offset: 10});
  t.mock.timers.tick(250);
  assert.equal(calls.length, 4);
  t.mock.timers.tick(200);
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(manifests(), 1);
  assert.equal(calls.length, 8);
  assert.equal(calls[4].url.href, new URL('10.json', at).href);
  move({camera: place});
  t.mock.timers.tick(1000);
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(calls.length, 8);
});

test('a stale manifest cannot launch an old batch and the tripod controls the destination bounds', async t => {
  t.mock.timers.enable({apis: ['setTimeout']});
  const {promise, resolve} = Promise.withResolvers();
  const {calls, start, move, manifests} = setup(t, {read: () => promise});
  const pending = start();
  const outside = {lon: 11, lat: 51};
  move({camera: place, photo: outside});
  resolve({tiles, bbox});
  await pending;
  await start(true);
  assert.equal(calls.length, 0);
  move({camera: outside, photo: place});
  await start();
  assert.equal(manifests(), 1);
  assert.equal(calls.length, 8);
});

test('saveData suppresses both passive and deliberate prefetch', async t => {
  Object.defineProperty(navigator, 'connection', {value: {saveData: true}, configurable: true});
  t.after(() => { delete navigator.connection; });
  const {start, calls, manifests} = setup(t);
  await start();
  await start(true);
  assert.equal(manifests(), 0);
  assert.equal(calls.length, 0);
});
