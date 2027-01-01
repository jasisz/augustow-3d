// SPDX-License-Identifier: GPL-3.0-or-later
import assert from 'node:assert/strict';
import test from 'node:test';
import {computeTile} from '../src/geometry.js';
import {streetOffset} from '../src/street-space.js';
import {createSharedResources, tileInfo, wrapV1} from '../src/tile-build.js';
import {describe, selectableType} from '../src/hud/selectable.js';
import {buildDetails} from '../src/hud/details-kinds.js';

// Local x/z in metres. The first terrain height is the datum for the wrapped scene.
const at = (x, z) => [x / 111320, -z / 111132];
const bbox = [...at(-120, 120), ...at(120, -120)];
const line = (id, properties, ...coords) => ({id, properties, geometry: {type: 'LineString', coordinates: coords.map(p => at(...p))}});
const rect = (x, z, w, h) => [at(x, z), at(x+w, z), at(x+w, z+h), at(x, z+h), at(x, z)];
const polygon = (id, properties, ...rings) => ({id, properties, geometry: {type: 'Polygon', coordinates: rings}});
function fixture(features, tiled = false) {
  const terrain = {bbox, columns: 3, rows: 3, elevations: Array(9).fill(100)};
  const tile = wrapV1({version: 1, bbox, geography: {features}, terrain});
  if (tiled) {
    tile.v1 = false;
    tile.manifest = {origin: [0, 0], bbox, tile_size_m: 125, terrain: {datum_m: 100}};
  }
  return {tile, info: {...tileInfo(tile.manifest), indexed: false}};   // plain triangles: the tests read them in threes
}
function points(mesh) {
  const a = mesh.geometry.attributes.position.array;
  assert.ok(a.length > 0 && a.every(Number.isFinite));
  return Array.from({length: a.length / 3}, (_, i) => [...a.slice(i * 3, i * 3 + 3)]);
}
const batch = (out, kind) => out.items.find(i => i.material === 'geo:' + kind);
const close = (x, y) => Math.abs(x - y) < 1e-4;
function range(points, index) {
  const values = points.map(p => p[index]);
  return [Math.min(...values), Math.max(...values)].map(n => Math.round(n * 1000) / 1000);
}
function area(vertices) {
  let total = 0;
  for (let i = 0; i < vertices.length; i += 3) {
    const [a, b, c] = vertices.slice(i, i + 3);
    total += Math.abs((b[0]-a[0])*(c[2]-a[2]) - (c[0]-a[0])*(b[2]-a[2])) / 2;
  }
  return total;
}

test('piers share lit timber batches with distinct picks, freeboard, piles and size-dependent rails', () => {
  const p = {kind: 'pier', width: 1.8, water_level_m: 101};
  const features = [
    line('short', p, [0, 0], [12, 0]),
    line('long', {...p, floating: true}, [0, 10], [30, 10]),
    line('wide', {...p, width: 3.5}, [0, 20], [12, 20]),
    polygon('platform', {kind: 'pier', water_level_m: 101}, rect(0, 30, 12, 6), rect(3, 32, 2, 2)),
  ];
  for (const tiled of [false, true]) {
    const {tile, info} = fixture(features, tiled);
    tile.context.push({...features[0], context: true});
    const out = computeTile(tile, info);
    const deck = batch(out, 'pier'), piles = batch(out, 'pile');
    assert.equal(out.items.filter(i => ['geo:pier', 'geo:pile'].includes(i.material)).length, 2);
    assert.equal(deck.span.refs.length, 4);
    assert.equal(deck.user.lightingReceiver, 'ground');
    assert.ok(deck.receiveShadow && deck.castShadow && !deck.user.waterColor);
    const shared = createSharedResources(tile.manifest);
    const timber = shared.material('geo:pier', out.params['geo:pier']);
    assert.ok(timber.isMeshStandardMaterial && timber.map.generateMipmaps);
    shared.dispose();
    const vertices = points(deck);
    assert.equal(deck.geometry.attributes.uv.array.length, vertices.length * 2);
    const part = (mesh, i) => points(mesh).slice(i ? mesh.span.ends[i - 1] * 3 : 0, mesh.span.ends[i] * 3);
    assert.deepEqual(range(part(deck, 0), 2), [-.9, .9]);
    assert.deepEqual(range(part(deck, 1), 1), [1.42, 1.42]);
    assert.deepEqual(range(part(deck, 2), 1), [1.52, 1.52]);
    assert.ok(close(area(part(deck, 3)), 68), 'the platform respects the mapped hole');
    const short = part(piles, 0);
    assert.ok(short.some(([x, y]) => x > 3 && x < 9 && y < 1));
    assert.ok(range(short, 1)[1] <= 1.52);
    assert.ok(range(part(piles, 1), 1)[1] <= 1.52, 'a long narrow jetty stays bare');
    for (const i of [2, 3]) assert.ok(range(part(piles, i), 1)[1] > 2.2);
  }
});

test('landing overlaps dry ground and the fallback clears draped water', () => {
  const pier = line('landing', {kind: 'pier', width: 1.8, shore_join: [at(0, 0), at(-3.25, 0)]}, [0, 0], [15, 0]);
  const {tile, info} = fixture([pier, polygon('wet', {kind: 'water'}, rect(-2, -10, 30, 20))]);
  const out = computeTile(tile, info);
  const pts = points(batch(out, 'pier'));
  assert.ok(pts.some(([x, y]) => x < -3 && close(y, .12)));
  assert.ok(pts.filter(([x]) => x >= -2).every(([, y]) => y > 1.55));
  assert.equal(selectableType(pier), 'pier');
  assert.equal(describe('pier', pier).title, 'Pier');
  const record = {...pier, properties: {...pier.properties, floating: false, surface: 'wood'}};
  const card = buildDetails({type: 'pier', record});
  assert.ok(card.lines.some(l => l.text === 'Wood'));
  assert.ok(card.lines.some(l => l.text === 'No'));
});

const bridge = {kind: 'bridge', structure: 'centerline', layer: '1', bridge: true};
const road = {highway: 'tertiary', surface: 'sett', width: 6};
test('timber replaces cobbles, metal rails and solid supports only on the tagged bridge', () => {
  const props = {...bridge, ...road, surface: 'cobblestone', lanes: 2, bridge_material: 'wood',
    water_spans: [[.125, .375], [.625, .875]], water_level_m: 100};
  const features = [
    line('deck', props, [-28, 0], [28, 0]),
    line('bank', {kind: 'road', ...road, surface: props.surface, end_deck_join: {target: 'deck'}}, [-50, 0], [-28, 0]),
  ];
  for (const tiled of [false, true]) {
    const {tile, info} = fixture(features, tiled);
    const out = computeTile(tile, info);
    assert.ok(out.street.surfaces.some(s => s.kind === 'cobbles'));
    assert.ok(!batch(out, 'bridge') && !batch(out, 'railing'));
    const surfaces = out.decks[0].street.surfaces;
    assert.ok(!surfaces.some(s => ['cobbles', 'asphalt', 'marking'].includes(s.kind)));
    const boards = surfaces.find(s => s.kind === 'timber');
    const top = points(boards);
    assert.ok(close(area(top), 56 * 6));
    const uv = boards.geometry.attributes.uv.array;
    assert.ok(top.every(([x], i) => close(uv[2 * i + 1], (x + 28) / 1.5)), 'boards run across the road');
    const shared = createSharedResources(tile.manifest);
    const finish = shared.material('street|deck:deck|timber');
    assert.equal(finish.color.getHexString(), 'b88d61');
    assert.ok(finish.map.generateMipmaps);
    shared.dispose();

    const frame = points(batch(out, 'pile'));
    const feet = frame.filter(([, y]) => y < 0);
    const rows = new Set(feet.map(([x]) => Math.round(x)));
    assert.ok(rows.size >= 6 && [...rows].every(x => Math.abs(x) >= 7 && Math.abs(x) <= 21));
    for (const x of rows) {
      const piles = new Set(feet.filter(([u]) => Math.round(u) === x).map(([, , z]) => Math.round(z)));
      assert.ok(piles.size >= 3, 'each bent spans the deck width');
    }
    const level = top[0][1] + .16;
    for (const sign of [-1, 1]) {
      const edge = frame.filter(([, y, z]) => sign * z > 3 && y > level);
      for (const rise of [.98 * .52, .98]) assert.ok(edge.some(([, y]) => close(y, level + rise)));
    }
  }
});

test('a strut frame stands in double rows from bank to bank and braces long bays', () => {
  const props = {...bridge, ...road, bridge_material: 'wood', water_spans: [[.25, .75]], water_level_m: 106};
  const frame = extra => {
    const {tile, info} = fixture([line('deck', {...props, ...extra}, [-22, 0], [22, 0])]);
    const out = computeTile(tile, info);
    return [points(batch(out, 'pile')), points(out.decks[0].street.surfaces.find(s => s.kind === 'timber'))];
  };
  const [plain, before] = frame({}), [framed, after] = frame({bridge_frame: 'struts'});
  assert.deepEqual(after, before, 'the roadway stays');
  const stations = vertices => [...new Set(vertices.filter(([, y]) => y < -.9).map(([x]) => Math.round(x * 2) / 2))].sort((a, b) => a - b);
  // Four bays of 11 m: three supports, each of two rows 1.1 m apart.
  const feet = stations(framed);
  assert.ok(feet.length && feet.every(x => [-11, 0, 11].some(s => Math.abs(Math.abs(x - s) - .55) < .3)), String(feet));
  assert.notDeepEqual(stations(plain), feet);
  // Struts leave the middle of the bays open and climb to the underside of the deck, here 8.18 m up.
  const low = framed.filter(([, y]) => y < 7.9);
  assert.ok(low.every(([x]) => [-11, 0, 11].some(s => Math.abs(x - s) < 4.2)));
  assert.ok(framed.some(([x, y]) => close(y, 8.16) && Math.abs(x - 3.9) < .2));
});

test('a timber bridge without mapped water keeps its grade and replaces the outline parapet', () => {
  const props = {...bridge, ...road, bridge_material: 'wood'};
  const {tile, info} = fixture([
    line('dry', props, [0, -10], [0, 10]),
    polygon('outline', {kind: 'bridge', structure: 'deck-outline'}, rect(-3, -10, 6, 20)),
  ]);
  const out = computeTile(tile, info);
  const boards = out.decks[0].street.surfaces.find(s => s.kind === 'timber');
  assert.ok(points(boards).every(([, y]) => close(y, streetOffset)));
  assert.ok(points(batch(out, 'pile')).some(([, y]) => y > streetOffset + 1));
  assert.ok(!batch(out, 'bridge'));
});

test('a shared timber deck follows the outline, keeps the footway pick and leaves its neighbour alone', () => {
  const leader = {kind: 'bridge', structure: 'deck-outline', deck_axis: [at(-15, 0), at(15, 0)],
    deck_sides_m: [5, 3], water_spans: [[.1, .9]], bridge_material: 'wood'};
  const {tile, info} = fixture([
    polygon('deck', leader, rect(-15, -5, 30, 8)),
    line('road', {...bridge, ...road, bridge_material: 'wood', deck_outline_id: 'deck'}, [-15, 0], [15, 0]),
    line('walk', {...bridge, highway: 'footway', deck_side: 'left', deck_outline_id: 'deck'}, [-15, -4], [15, -4]),
    line('other', {...bridge, ...road, water_spans: [[.1, .9]]}, [-15, 25], [15, 25]),
  ], true);
  const out = computeTile(tile, info);
  const boards = out.decks.find(d => d.id === 'deck').street.surfaces.find(s => s.kind === 'timber');
  assert.deepEqual(range(points(boards), 2), [-5, 3]);
  assert.equal(new Set(boards.features).size, 2);
  assert.ok(out.decks.find(d => d.id === 'other').street.surfaces.some(s => s.kind === 'roadSetts'));
  assert.ok(points(batch(out, 'pile')).every(([, , z]) => z < 4));
  for (const kind of ['bridge', 'railing']) assert.ok(points(batch(out, kind)).every(([, , z]) => z > 21));
});

test('a sett carriageway and two separately pickable paved sidewalks above a 90 m wet span', () => {
  const leader = {kind: 'bridge', structure: 'deck-outline', deck_axis: [at(-50, 0), at(50, 0)],
    deck_sides_m: [5, 7], water_spans: [[.05, .95]], water_level_m: 100.22};
  const walk = {...bridge, highway: 'footway', deck_outline_id: 'deck', width: 2};
  const features = [
    polygon('deck', leader, rect(-50, -5, 100, 12)),
    line('road', {...bridge, ...road, deck_outline_id: 'deck'}, [-50, 0], [50, 0]),
    line('walk-a', {...walk, deck_side: 'left', surface: 'asphalt'}, [50, -4], [-50, -4]),
    line('walk-b', {...walk, deck_side: 'right', surface: 'paving_stones'}, [-50, 6], [50, 6]),
    line('approach', {kind: 'road', ...road, width: 7, end_deck_join: {target: 'deck', edge: [at(-50, -3), at(-50, 3)]}},
      [-90, 2], [-50, 0]),
    line('path', {kind: 'path', highway: 'footway', width: 2, start_deck_join: {
      target: 'deck', edge: [at(50, 3), at(50, 7)], rise_m: .12}}, [50, 6], [80, 8]),
  ];
  for (const tiled of [false, true]) {
    const {tile, info} = fixture(features, tiled);
    // Opposite cross slopes at either end formerly let independently triangulated slabs poke through.
    tile.terrain.elevations = [100, 100, 115, 104, 100, 106, 115, 100, 100];
    const out = computeTile(tile, info);
    const {roadDecks, elevation} = computeTile(tile, info, {decksOnly: true});
    const profile = roadDecks.get('deck');
    const ramp = roadDecks.get('approach');
    assert.ok(close(ramp(-50, 0), profile(-50, 0)) && close(ramp(-90, 2), elevation(-90, 2)));
    const t = Math.hypot(10, .5) / 20;
    assert.ok(close(ramp(-60, .5), profile(-60, .5) +
      (elevation(-60, .5) - profile(-60, .5)) * t * t * (3 - 2 * t)));
    assert.deepEqual(out.decks.map(d => d.id), ['deck']);
    const surfaces = out.decks[0].street.surfaces;
    assert.ok(!surfaces.some(s => s.kind === 'asphalt'));
    const pavement = surfaces.find(s => s.kind === 'pavement');
    assert.equal(pavement.features.length, 2);
    assert.notEqual(pavement.features[0], pavement.features[1]);
    const walks = points(pavement), split = 3 * pavement.ends[0];
    for (const [strip, lo, hi, rise] of [
      [points(surfaces.find(s => s.kind === 'roadSetts')), -3, 3, streetOffset],
      [walks.slice(0, split), -5, -3, streetOffset + .12], [walks.slice(split), 3, 7, streetOffset + .12],
    ]) {
      assert.deepEqual(range(strip, 2), [lo, hi]);
      assert.ok(Math.abs(area(strip) - 100 * (hi - lo)) < .001);
      assert.ok(strip.every(([x, y, z]) => close(y, profile(x, z) + rise)));
    }
    const slab = points(batch(out, 'bridge'));
    assert.ok(slab.every(([x, y, z]) => z <= -5 || z >= 7 || y < profile(x, z)), 'no competing top under the finishes');
    for (const bank of [-45, 45]) assert.ok(slab.some(([x, y]) => Math.abs(x - bank) < 1 && y < 0));
    for (const x0 of [-22.5, 0, 22.5]) assert.ok(slab.some(([x, y]) => Math.abs(x - x0) < 1 && y < 0));
    const rail = points(batch(out, 'railing'));
    for (const side of [-5, 7]) assert.ok(rail.some(([x, y, z]) => Math.abs(z - side) < .3 && y > profile(x, z) + 1.13 + streetOffset));
    for (const [kind, x, zs, rise] of [['roadSetts', -50, [-3, 3], streetOffset], ['pavement', 50, [3, 7], streetOffset + .12]]) {
      const approach = points(out.street.surfaces.find(s => s.kind === kind));
      for (const z of zs) assert.ok(approach.some(([u, y, v]) => close(u, x) && close(v, z) && close(y, profile(x, z) + rise)));
    }
  }
});

test('a water crossing without an outline keeps its own id, sidewalk tags and clear centre span', () => {
  const {tile, info} = fixture([line('bridge', {...bridge, ...road, water_spans: [[.25, .75]],
    sidewalk: {right: 'yes', left: 'no'}, sidewalkSurface: {right: 'asphalt'}}, [-20, 0], [20, 0])]);
  const out = computeTile(tile, info);
  assert.deepEqual(out.decks.map(d => d.id), ['bridge']);
  assert.deepEqual(range(points(out.decks[0].street.surfaces.find(s => s.kind === 'asphalt')), 2), [3, 5.5]);
  assert.ok(!points(batch(out, 'bridge')).some(([x, y]) => Math.abs(x) < 8 && y < .2));
});

test('the approach clears a terrain crest behind each abutment and meets the deck flush', () => {
  const features = [
    line('span', {...bridge, ...road, water_spans: [[.1, .9]], water_level_m: 100}, [-20, 0], [20, 0]),
    line('west', {kind: 'road', ...road, end_deck_join: {target: 'span'}}, [-60, 0], [-20, 0]),
    line('east', {kind: 'road', ...road, start_deck_join: {target: 'span'}}, [20, 0], [60, 0]),
  ];
  const {tile, info} = fixture(features, true);
  // A low sample at the lip and a higher surveyed bank four metres inland.
  const row = Array.from({length: 61}, (_, i) => {
    const x = Math.abs(i * 4 - 120);
    return x < 20 ? 100 : x === 20 ? 103 : 104.5;
  });
  tile.terrain = {bbox, columns: row.length, rows: 2, elevations: [...row, ...row]};
  const {roadDecks, elevation} = computeTile(tile, info, {decksOnly: true});
  const out = computeTile(tile, info);
  const roadMesh = points(out.street.surfaces.find(s => s.kind === 'roadSetts'));
  for (const [sign, id] of [[-1, 'west'], [1, 'east']]) {
    const deck = roadDecks.get('span'), approach = roadDecks.get(id);
    assert.ok(close(approach(sign * 20, 0), deck(sign * 20, 0)));
    assert.ok(close(approach(sign * 40, 0), elevation(sign * 40, 0)));
    const edge = roadMesh.filter(([x,,z]) => x * sign > 0 && z > 0)
      .sort((a, b) => sign * (a[0] - b[0]));
    assert.ok(close(edge[0][1], deck(sign * 20, 3) + streetOffset));
    for (let i = 1; i < edge.length; i++) {
      const [x0, y0] = edge[i - 1], [x1, y1] = edge[i];
      if (x0 === x1) continue;
      for (let j = 0; j <= 10; j++) {
        const x = x0 + (x1 - x0) * j / 10, y = y0 + (y1 - y0) * j / 10;
        assert.ok(y > elevation(x, 0), 'ground cannot break through between stations');
        assert.ok(Math.abs(y - (approach(x, 0) + streetOffset)) < .05, 'vehicles follow the ramp');
      }
    }
  }
});

test('a memorial without a name on the map takes the name of its model', () => {
  const stone = {properties: {kind: 'memorial'}};
  assert.equal(describe('monument', stone, {name: 'Old shrine'}).title, 'Old shrine');
  assert.equal(describe('monument', {properties: {...stone.properties, name: 'Mapped'}}, {name: 'Old shrine'}).title, 'Mapped');
});
