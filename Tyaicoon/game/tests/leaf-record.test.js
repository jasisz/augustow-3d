// SPDX-License-Identifier: GPL-3.0-or-later
// What the tile worker sends on of a leaf: its record with packed parcels, and landmarks built from flat arrays.
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {parseTile} from '../src/tile-file.js';
import {heightReader, windowBytes} from '../src/terrain-blocks.js';
import {pointInParcel, releaseTile} from '../src/parcel-rings.js';
import {meshElements} from '../src/landmark-elements.js';
import {landmarkGeometry} from '../src/architecture.js';
import {pointInRings} from '../src/hydrography.js';

const read = name => parseTile(readFileSync(new URL('fixtures/' + name, import.meta.url)));

test('a leaf record is sent on with its buffers and without what only parents need', () => {
  const tile = read('tile.ctb'), transfers = new Set(), sent = releaseTile(tile, transfers);
  assert.equal(transfers.size, 5);
  assert.ok(tile.land_cover.some(parcel => parcel.kept));
  assert.ok(sent.land_cover.every(parcel => !('kept' in parcel)));
  const copy = structuredClone(sent, {transfer: [...transfers]});
  // The trimmed window goes as it is, moved and not copied.
  assert.equal(tile.terrain.samples.length, 0);
  assert.equal(windowBytes(copy.terrain), windowBytes(read('tile.ctb').terrain));
  assert.ok(windowBytes(copy.terrain) < copy.terrain.rows * copy.terrain.columns * 4);
  const [sentOn, whole] = [copy, read('tile.ctb')].map(({terrain}) => heightReader(terrain));
  for (let row = 0; row < copy.terrain.rows; row += 5) for (let column = 0; column < copy.terrain.columns; column += 7) assert.equal(sentOn(row, column), whole(row, column));
  assert.deepEqual(copy.land_cover.map(parcel => [parcel.id, parcel.properties]), tile.land_cover.map(parcel => [parcel.id, parcel.properties]));
  const json = read('tile.json'), none = new Set();
  releaseTile({...json, land_cover: []}, none);
  assert.equal(none.size, 2);
  const plain = new Set();
  releaseTile({terrain: {rows: 2, columns: 2, elevations: [1, 2, 3, 4]}, land_cover: []}, plain);
  assert.equal(plain.size, 0);
});

test('packed parcels: inside, outside and across holes as with rings of coordinates', () => {
  for (const name of ['tile.ctb', 'tile.json']) {
    const tile = read(name), sent = releaseTile(tile, new Set());
    let inside = 0;
    tile.land_cover.forEach(({geometry}, n) => {
      const polygons = geometry.type === 'MultiPolygon' ? geometry.coordinates : [geometry.coordinates];
      const points = polygons.flat(2), [xs, ys] = [points.map(p => p[0]), points.map(p => p[1])];
      const [x0, y0, x1, y1] = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
      for (let i = 0; i < 300; i++) {
        const x = x0 + (x1 - x0) * (i % 20) / 19, y = y0 + (y1 - y0) * Math.floor(i / 20) / 14, expected = polygons.some(rings => pointInRings(x, y, rings));
        inside += expected;
        assert.equal(pointInParcel(x, y, sent.land_cover[n].geometry), expected);
        assert.equal(pointInParcel(x, y, geometry), expected);
      }
    });
    assert.ok(inside > 0);
  }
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
