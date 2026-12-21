import test from 'node:test';
import assert from 'node:assert/strict';
import * as THREE from 'three';
import {createPackCache, packMember, tileFileUrl} from '../src/tile-pack.js';
import {createTileManager} from '../src/tiles.js';

const encoder = new TextEncoder();

// A pack as harness/tile_packs.py writes it: `[` member `,` member ... `]`, with each member's [offset, length].
function makePack(files) {
  let text = '[', spans = [];
  files.forEach((file, i) => {
    const bytes = encoder.encode(file);
    spans.push([encoder.encode(text).length, bytes.length]);
    text += file + (i + 1 < files.length ? ',' : ']');
  });
  return {bytes: encoder.encode(text), spans};
}

const response = bytes => ({ok: true, status: 200, arrayBuffer: async () => bytes.slice().buffer});

test('a packed entry names its files by the pack URL and byte range; a single entry by its own file', () => {
  const resolve = name => 'https://example.test/scene/' + name;
  const entry = {file: 'tile-1-2-aaaa.json', props: 'props-1-2-bbbb.json', pack: {file: 'pack-0-0-cccc.json', tile: [1, 20], props: [22, 5]}};
  assert.equal(tileFileUrl(entry, 'file', resolve), 'https://example.test/scene/pack-0-0-cccc.json#bytes=1,20');
  assert.equal(tileFileUrl(entry, 'props', resolve), 'https://example.test/scene/pack-0-0-cccc.json#bytes=22,5');
  assert.equal(tileFileUrl({file: 'tile-1-2-aaaa.json'}, 'file', resolve), 'https://example.test/scene/tile-1-2-aaaa.json');
  assert.deepEqual(packMember('https://example.test/scene/pack-0-0-cccc.json#bytes=22,5'),
    {pack: 'https://example.test/scene/pack-0-0-cccc.json', offset: 22, length: 5});
  assert.equal(packMember('https://example.test/scene/tile-1-2-aaaa.json'), null);
});

test('members of one pack share one download and come out byte for byte', async () => {
  const files = ['{"a":1}\n', '{"props":{}}\n', '{"b":[1,2,3]}\n', '{}\n'];
  const {bytes, spans} = makePack(files);
  assert.deepEqual(JSON.parse(new TextDecoder().decode(bytes)).length, 4);
  const requests = [];
  const cache = createPackCache({fetchImpl: async url => { requests.push(url); return response(bytes); }});
  const texts = await Promise.all(spans.map(([o, l]) => cache.fetchTile(`https://x.test/pack-0-0-f.json#bytes=${o},${l}`).then(r => r.text())));
  assert.deepEqual(texts, files);
  assert.deepEqual(requests, ['https://x.test/pack-0-0-f.json']);
  const again = await cache.fetchTile(`https://x.test/pack-0-0-f.json#bytes=${spans[2][0]},${spans[2][1]}`);
  assert.deepEqual(await again.json(), {b: [1, 2, 3]});
  assert.equal(requests.length, 1);
  assert.equal(cache.bytes, bytes.byteLength);
});

test('a failed pack download is forgotten, so the next try downloads it again', async () => {
  const {bytes, spans} = makePack(['{"a":1}\n', '{}\n']);
  let calls = 0;
  const cache = createPackCache({fetchImpl: async () => (++calls === 1 ? {ok: false, status: 503} : response(bytes))});
  const url = `https://x.test/pack-1-1-f.json#bytes=${spans[0][0]},${spans[0][1]}`;
  await assert.rejects(cache.fetchTile(url), /Tile pack request failed \(503\)/);
  assert.equal(cache.size, 0);
  assert.deepEqual(await (await cache.fetchTile(url)).json(), {a: 1});
  assert.equal(calls, 2);
});

test('a cancelled member does not cancel the shared download', async () => {
  const {bytes, spans} = makePack(['{"a":1}\n', '{"b":2}\n']);
  let finish;
  const cache = createPackCache({fetchImpl: () => new Promise(resolve => { finish = () => resolve(response(bytes)); })});
  const controller = new AbortController();
  const first = cache.fetchTile(`https://x.test/p.json#bytes=${spans[0][0]},${spans[0][1]}`, {signal: controller.signal});
  const second = cache.fetchTile(`https://x.test/p.json#bytes=${spans[1][0]},${spans[1][1]}`);
  await Promise.resolve();
  controller.abort();
  await assert.rejects(first, error => error.name === 'AbortError');
  finish();
  assert.deepEqual(await (await second).json(), {b: 2});
  const aborted = new AbortController();
  aborted.abort();
  await assert.rejects(cache.fetchTile(`https://x.test/p.json#bytes=${spans[0][0]},${spans[0][1]}`, {signal: aborted.signal}),
    error => error.name === 'AbortError');
});

test('packs past the byte limit are dropped least recently used first; other URLs go to fetch unchanged', async () => {
  const {bytes, spans} = makePack(['{"a":1}\n', '{}\n']);
  const requests = [];
  const cache = createPackCache({limitBytes: bytes.byteLength * 2, fetchImpl: async url => { requests.push(url); return response(bytes); }});
  const member = name => `https://x.test/${name}#bytes=${spans[0][0]},${spans[0][1]}`;
  for (const name of ['a.json', 'b.json', 'a.json', 'c.json', 'a.json', 'b.json']) await cache.fetchTile(member(name));
  assert.deepEqual(requests.map(url => url.split('/').pop()), ['a.json', 'b.json', 'c.json', 'b.json']);
  assert.equal(cache.stats.evicted, 2);
  await cache.fetchTile('https://x.test/tile-0-0-abc.json');
  assert.equal(requests.at(-1), 'https://x.test/tile-0-0-abc.json');
});

test('the tile manager loads packed leaves and their properties from one pack, and retries a failed pack', async t => {
  const renders = [0, 1].map(column => JSON.stringify({version: 3, column, vegetation: [{id: `tree-${column}`}]}) + '\n');
  const props = [0, 1].map(column => JSON.stringify({vegetation: {[`tree-${column}`]: {properties: {column}}}}) + '\n');
  const {bytes, spans} = makePack([renders[0], props[0], renders[1], props[1]]);
  const tiles = [0, 1].map(column => ({column, row: 0, file: `tile-${column}-0-x.json`, props: `props-${column}-0-x.json`, bytes: 100,
    pack: {file: 'pack-0-0-manager.json', tile: spans[2 * column], props: spans[2 * column + 1]}}));
  const manifest = {version: 3, kind: 'city-tiles', origin: [0, 0], bbox: [-.01, -.01, .01, .01], tile_size_m: 500, tiles};
  const requests = [];
  t.mock.method(globalThis, 'fetch', async url => {
    requests.push(String(url));
    return requests.length === 1 ? {ok: false, status: 500} : response(bytes);
  });
  t.mock.method(console, 'error', () => {});
  const camera = new THREE.PerspectiveCamera(60, 1, 1, 2000);
  const manager = createTileManager({manifest, budgetBytes: 1e9, retryFailedMs: 1, hlod: false,
    builder: {async build(render) { return {group: new THREE.Group(), bytes: 10, render}; }, buildParent() { throw new Error('unexpected parent'); }}});
  t.after(() => manager.dispose());
  const target = new THREE.Vector3(500, 0, 250);
  camera.position.set(500, 600, 251);
  camera.lookAt(target);
  camera.updateMatrixWorld(true);
  for (let i = 0; i < 50 && manager.records.get('1,0').state !== 'built'; i++) {
    manager.update(camera, target, 1500);
    await manager.ready();
    await new Promise(resolve => setTimeout(resolve, 5));
  }
  const [left, right] = ['0,0', '1,0'].map(key => manager.records.get(key));
  assert.equal(left.state, 'built');
  assert.equal(right.state, 'built');
  assert.equal(left.render.column, 0);
  assert.equal(right.render.column, 1);
  assert.ok(manager.stats().failed >= 1);
  assert.ok(requests.every(url => url.endsWith('/pack-0-0-manager.json')));
  const downloads = requests.length;
  const details = await manager.details(right.render.vegetation[0], null);
  assert.deepEqual(details.feature.properties, {column: 1});
  assert.equal(requests.length, downloads);
});
