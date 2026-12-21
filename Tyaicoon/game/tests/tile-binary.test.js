// SPDX-License-Identifier: GPL-3.0-or-later
// Binary tiles: tile-binary.js reads what harness/tile_binary.py writes (tests/test_tile_binary.py keeps the fixture), and
// a tile built from the binary file is the tile built from the JSON it stands for.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {decodeTile, isBinaryTile, parseTile, releaseTile} from '../src/tile-binary.js';
import {eachPolygon, joinParcels, pointInParcel} from '../src/parcel-rings.js';
import {meshArrays} from '../src/mesh-arrays.js';
import {meshElements} from '../src/landmark-elements.js';
import {landmarkGeometry} from '../src/architecture.js';
import {computeTile, mosaicSampler} from '../src/geometry.js';
import {mergeTiles} from '../src/hlod.js';
import {pointInRings} from '../src/hydrography.js';
import {createPackCache, tileFileUrl} from '../src/tile-pack.js';
import {renderSize} from '../src/tiles.js';

const bytes = new Uint8Array(readFileSync(new URL('fixtures/tile.ctb', import.meta.url)));
const plain = () => JSON.parse(readFileSync(new URL('fixtures/tile.json', import.meta.url), 'utf8'));

function rings(geometry) {
  const out = [];
  eachPolygon(geometry, polygon => {
    const list = [];
    let ring = null;
    polygon((lon, lat, index) => { if (!index) list.push(ring = []); ring.push([lon, lat]); }, () => {});
    out.push(list);
  });
  return out;
}

test('a binary tile gives the numbers of its JSON form', () => {
  const tile = decodeTile(bytes), json = plain();
  assert.ok(isBinaryTile(bytes));
  assert.deepEqual(Object.keys(tile).sort(), Object.keys(json).sort());
  for (const name of Object.keys(json)) {
    if (!['architecture', 'land_cover', 'terrain'].includes(name)) assert.deepEqual(tile[name], json[name], name);
  }
  // Meshes, nested ones too, as whole numbers and a unit.
  const compare = (parts, expected) => parts.forEach((part, i) => {
    const {grid, units, index, sampleGrid, ...rest} = part, {vertices, faces, samples, ...other} = expected[i];
    if (part.parts) return compare(part.parts, expected[i].parts);
    if (!grid) return assert.deepEqual(part, expected[i]);
    assert.deepEqual(rest, other);
    const a = meshArrays(part), b = meshArrays(expected[i]);
    assert.deepEqual(a, b);
    assert.deepEqual([...a.xyz], vertices.flat());
    assert.equal(a.samples === null, samples === undefined);
  });
  tile.architecture.forEach((spec, i) => compare(spec.parts, json.architecture[i].parts));
  assert.equal(tile.architecture[0].parts.filter(part => part.grid).length, 4);
  // Parcels as flat rings.
  tile.land_cover.forEach((parcel, i) => {
    const {geometry, kept, ...rest} = parcel, {geometry: whole, kept: listed, ...other} = json.land_cover[i];
    assert.deepEqual(rest, other);
    assert.deepEqual(rings(geometry), whole.type === 'Polygon' ? [whole.coordinates] : whole.coordinates);
    assert.deepEqual(rings(geometry), rings(whole));
    assert.deepEqual(kept?.map(ring => ring && [ring[0], [...ring[1]]]), listed);
  });
  // Terrain: absent samples repeat their western neighbour, so no height falls to the datum.
  const {elevations, present, ...window} = tile.terrain, {elevations: heights, ...expected} = json.terrain;
  assert.deepEqual(window, expected);
  assert.equal(heights.filter(z => z === null).length, tile.terrain.absent);
  heights.forEach((z, i) => {
    const row = Math.floor(i / window.columns), column = i % window.columns;
    assert.equal(present.blocks[Math.floor(row / present.size) * present.across + Math.floor(column / present.size)] === 1, z !== null);
  });
  heights.forEach((z, i) => assert.equal(elevations[i], z ?? elevations[i % window.columns ? i - 1 : i - window.columns]));
});

test('parseTile reads either form from any buffer', () => {
  const shifted = new Uint8Array(bytes.length + 3);
  shifted.set(bytes, 3);
  assert.deepEqual(parseTile(shifted.subarray(3)), decodeTile(bytes));
  assert.deepEqual(parseTile(bytes.slice().buffer), decodeTile(bytes));
  assert.deepEqual(parseTile(new TextEncoder().encode('{"a":[1]}').buffer), {a: [1]});
});

test('a tile is built the same from both forms', () => {
  const json = plain();
  // The decoder fills absent samples; nothing the tile draws may ask for one.
  const info = {origin: [22.98, 53.84], tile_size_m: 125, datum_m: json.terrain.datum_m, land_cover: true, lean: true, landmarkTiers: true};
  json.architecture[0].parts = json.architecture[0].parts.filter(part => !part.faces?.flat().includes(9));
  const binary = decodeTile(bytes);
  binary.architecture[0].parts = binary.architecture[0].parts.filter(part => !part.vertices);
  for (const tile of [json, binary]) { tile.column = tile.row = 0; tile.geography = tile.geography.filter(f => f.geometry); }
  assert.deepEqual(computeTile(binary, info), computeTile(json, info));
});

test('a parent takes a height one leaf left out from a sibling that has it', () => {
  const frame = {unproject: (x, z) => [x, -z]}, grid = z => Float64Array.from({length: 40 * 40}, () => z);
  const window = (column, elevations, present) => ({column, row: 0, terrain: {bbox: [0, -39, 39, 0], rows: 40, columns: 40, elevations, present}});
  const west = {blocks: Uint8Array.of(1, 0, 0, 1, 0, 0, 1, 0, 0), across: 3, size: 16};
  const sampler = mosaicSampler([window(0, grid(5), west), window(9, grid(7))], frame.unproject, 0, [0, 0], 10);
  assert.equal(sampler.elevation(4, 4), 5);
  assert.equal(sampler.elevation(15.5, 4), 7, 'one corner absent');
  assert.equal(sampler.elevation(30, 4), 7);
  // Beyond a window the height of its edge counts, unless that is left out.
  assert.equal(sampler.elevation(4, 45), 5);
  assert.equal(mosaicSampler([{...window(0, grid(5), west), terrain: {...window(0, grid(5), west).terrain, bbox: [0, -39, 20, 0]}}, window(9, grid(7))], frame.unproject, 0, [0, 0], 10).elevation(30, 4), 7);
  // With nobody to ask, the nearest leaf answers as it always did.
  assert.equal(sampler.elevation(-20, 4), 5);
  assert.equal(mosaicSampler([window(0, grid(5), west)], frame.unproject, 0, [0, 0], 10).elevation(30, 4), 5);
});

test('a damaged file throws and never hangs or takes memory', () => {
  for (let end = 0; end < bytes.length; end += end < 260 ? 1 : 61) assert.throws(() => decodeTile(bytes.subarray(0, end)), undefined, `cut at ${end}`);
  assert.throws(() => decodeTile(new Uint8Array([...bytes, 0])), /truncated or damaged/);
  const other = bytes.slice();
  other[4] = 2;
  assert.throws(() => decodeTile(other), /version 2 is not supported/);
  let seed = 7;
  const random = n => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) % n;
  for (let i = 0; i < 500; i++) {
    const broken = bytes.slice();
    broken[random(broken.length)] ^= 1 << random(8);
    let tile = null;
    try { tile = decodeTile(broken); } catch { continue; }
    // What still decodes has every index in range.
    for (const {parts} of tile.architecture) for (const part of parts) if (part.index) assert.ok(part.index.every(v => v < part.grid.length / 3));
  }
  // A directory that promises more numbers than there are bytes.
  const greedy = bytes.slice();
  new DataView(greedy.buffer).setUint32(8 + 12 + 8, 0xffffffff, true);
  assert.throws(() => decodeTile(greedy), /damaged stream/);
});

test('a leaf record is sent on with its buffers and without what only parents need', () => {
  const tile = decodeTile(bytes), transfers = new Set();
  releaseTile(tile, transfers);
  assert.equal(transfers.size, 4);
  assert.ok(tile.land_cover.every(parcel => !('kept' in parcel)));
  const copy = structuredClone(tile, {transfer: [...transfers]});
  assert.equal(copy.terrain.elevations.length, copy.terrain.rows * copy.terrain.columns);
  releaseTile(plain(), new Set());  // a JSON tile has nothing to transfer
});

test('parcels: inside, outside and across holes as with rings of coordinates', () => {
  for (const parcel of decodeTile(bytes).land_cover) {
    const whole = rings(parcel.geometry);
    for (let i = 0; i < 300; i++) {
      const x = 22.9795 + (i % 20) * 0.00015, y = 53.8395 + Math.floor(i / 20) * 0.00011;
      assert.equal(pointInParcel(x, y, parcel.geometry), whole.some(polygon => pointInRings(x, y, polygon)));
    }
  }
});

test('a parent joins the pieces its leaves have of a parcel, whichever form they are in', () => {
  const ring = Array.from({length: 40}, (_, i) => [(23e7 + Math.round(1e5 * Math.cos(i * Math.PI / 20))) / 1e7, (53e7 + Math.round(1e5 * Math.sin(i * Math.PI / 20))) / 1e7]);
  const piece = (here, flat) => {
    const points = [...here.map(i => ring[i]), ring[0]];
    const geometry = {type: 'Polygon', coordinates: [points]};
    if (flat) Object.assign(geometry, {flat: Int32Array.from(points.flat(), v => Math.round(v * 1e7)), ends: Int32Array.of(points.length), rings: Int32Array.of(1)});
    if (flat) delete geometry.coordinates;
    return {id: 'wood', order: 1, properties: {cover: 'woodland'}, geometry, kept: [[40, here]]};
  };
  const range = (a, b) => Array.from({length: b - a}, (_, i) => a + i);
  const a = [0, ...range(5, 20)], b = [0, ...range(12, 40)];
  const child = land_cover => ({bbox: [0, 0, 1, 1], column: 0, row: 0, land_cover});
  for (const flat of [true, false]) {
    const [joined] = mergeTiles([child([piece(a, flat)]), child([piece(b, flat)])], {level: 1, column: 0, row: 0}).land_cover;
    assert.deepEqual(joined.kept, [[40, [0, ...range(5, 40)]]]);
    assert.deepEqual(rings(joined.geometry), [[[ring[0], ...ring.slice(5), ring[0]]]]);
    const whole = joinParcels(joined, piece(range(0, 6), flat));
    assert.equal(whole.kept, undefined);
    assert.deepEqual(rings(whole.geometry), [[[...ring, ring[0]]]]);
    assert.equal(joinParcels(whole, joined), whole);
    assert.equal(joinParcels(joined, whole), whole);
    assert.equal(joinParcels(joined, piece([0, 7, 8], flat)), joined, 'nothing new');
  }
});

test('a member of a binary pack is fetched as its own bytes', async () => {
  const pack = new Uint8Array(8 + 2 * bytes.length + 2);
  pack.set([67, 84, 80, 75, 1]);
  pack.set(bytes, 8); pack.set(bytes, 8 + bytes.length); pack.set([123, 125], 8 + 2 * bytes.length);
  const cache = createPackCache({fetchImpl: async () => new Response(pack)});
  const entry = {file: 'tile.ctb', props: 'props.json', pack: {file: 'pack.ctb', tile: [8 + bytes.length, bytes.length], props: [8 + 2 * bytes.length, 2]}};
  const get = async field => parseTile(await (await cache.fetchTile(tileFileUrl(entry, field, name => `https://x/${name}`))).arrayBuffer());
  assert.deepEqual(await get('file'), decodeTile(bytes));
  assert.deepEqual(await get('props'), {});
  assert.equal(cache.stats.requests, 1);
});

test('elements of a mesh weld corners within a millimetre, whatever the order of their coordinates', () => {
  // Two unit squares that share an edge up to 0.4 mm, and one far away; many positions to fill the hash table.
  const square = (x, y) => [x, y, 0, x + 1, y, 0, x + 1, y + 1, 0, x, y + 1, 0];
  const xyz = [...square(0, 0), ...square(1.0004, 0), ...square(50, -3)], faces = [0, 4, 8].flatMap(q => [q, q + 1, q + 2, q, q + 2, q + 3]);
  assert.deepEqual([...meshElements(xyz, faces).triangleElement], [0, 0, 0, 0, 1, 1]);
  const many = Array.from({length: 400}, (_, i) => square(2 * i, -7 * i)).flat();
  const lots = Array.from({length: 400}, (_, i) => [0, 1, 2, 0, 2, 3].map(v => v + 4 * i)).flat();
  assert.equal(meshElements(many, lots).count, 400);
});

test('landmark normals are those of three.js, also for a triangle that uses a corner twice', () => {
  const part = {kind: 'mesh', color: '#fff', vertices: [[0, 0, 0], [1, 0, 0], [1, 1, 0.3], [0, 1, 0]], faces: [[0, 1, 2], [0, 2, 3], [1, 1, 3], [2, 0, 1]]};
  const {geometry} = landmarkGeometry({origin: [0, 0], parts: [part]}, () => [3, 4], () => 0.25);
  const ours = geometry.getAttribute('normal').array.slice();
  geometry.computeVertexNormals();
  assert.deepEqual(ours, geometry.getAttribute('normal').array);
});

test('memory is predicted from the size a tile has as JSON, not from its binary file', () => {
  assert.equal(renderSize({bytes: 100, json_bytes: 900}), 900);
  assert.equal(renderSize({bytes: 700}), 700);
  assert.equal(renderSize({}), undefined);
});
