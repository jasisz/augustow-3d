import assert from 'node:assert/strict';
import test from 'node:test';
import {buildStreetSpace, computeStreetSpace, streetOffset} from '../src/street-space.js';
import {streetTexture} from '../src/terrain-palette.js';
import {LinearMipmapLinearFilter, RepeatWrapping} from 'three';

const project = (point) => point;
const road = (id, coordinates, properties) => ({
  id,
  geometry: {type: 'LineString', coordinates},
  properties: {kind: 'road', surface: 'asphalt', width: 9, lanes: 3, ...properties},
});

test('carriageway patterns share the road mesh, world UVs and mipmapped textures', () => {
  const line = [[3, 4], [28, 12]];
  const draw = surface => buildStreetSpace([road('way', line, {surface})], project, () => 0);
  const original = draw(undefined).getObjectByName('asphalt');
  for (const [tag, kind] of [['asphalt', 'asphalt'], ['paved', 'asphalt'], ['unknown', 'asphalt'],
    ['sett', 'roadSetts'], ['paving_stones', 'roadPavers'], ['cobblestone', 'cobbles'], ['pebblestone', 'cobbles']]) {
    const mesh = draw(tag).getObjectByName(kind);
    assert.deepEqual(mesh.geometry.attributes.position.array, original.geometry.attributes.position.array);
    assert.deepEqual(mesh.geometry.attributes.uv.array, original.geometry.attributes.uv.array);
    const map = mesh.material.map;
    assert.equal(map, streetTexture(kind));
    assert.equal(map.wrapS, RepeatWrapping);
    assert.equal(map.wrapT, RepeatWrapping);
    assert.ok(map.generateMipmaps);
    assert.equal(map.minFilter, LinearMipmapLinearFilter);
  }
  const stone = draw('sett').getObjectByName('roadSetts').material;
  const pavers = draw('paving_stones').getObjectByName('roadPavers').material;
  assert.ok(original.material.color.g < stone.color.g && stone.color.g < pavers.color.g);
  assert.notDeepEqual(stone.map.image.data, pavers.map.image.data);
  assert.notDeepEqual(stone.map.image.data, streetTexture('cobbles').image.data);
});

test('loose surfaces omit lane paint, cycle symbols, transit strips and zebras but keep sidewalks', () => {
  const crossing = {id: 'cross', geometry: {type: 'Point', coordinates: [0, 0]},
    properties: {kind: 'crossing', roadWidth: 9, roadBearing: 90}};
  const draw = surface => buildStreetSpace([crossing, road('way', [[-20, 0], [0, 0], [20, 0]],
    {surface, transitLanes: [1], cycleway: {right: 'lane'}, sidewalk: {left: 'yes'}})], project, () => 0);
  for (const tag of ['unpaved', 'gravel', 'fine_gravel', 'dirt', 'ground', 'compacted', 'sand']) {
    const group = draw(tag);
    assert.equal(group.getObjectByName('marking'), undefined);
    assert.equal(group.getObjectByName('transit'), undefined);
    assert.equal(group.getObjectByName('pavement').material.map, streetTexture('pavement'));
  }
  for (const tag of [undefined, 'asphalt', 'sett', 'paving_stones']) {
    const group = draw(tag);
    assert.ok(group.getObjectByName('marking'));
    assert.ok(group.getObjectByName('transit'));
  }
  const isolated = roadSurface => buildStreetSpace([{...crossing, properties: {...crossing.properties, roadSurface}}],
    project, () => 0).getObjectByName('marking');
  assert.equal(isolated('dirt'), undefined);
  assert.ok(isolated('asphalt'));
});

test('paving stays aligned across tile origins, reversed ways and junction wedges', () => {
  const ways = [
    road('main', [[-10, 4], [0, 4], [10, 4]], {surface: 'sett'}),
    road('side', [[0, 14], [0, 4]], {surface: 'sett'}),
  ];
  for (const [ox, oz] of [[0, 0], [125, -125]]) {
    const out = computeStreetSpace(ways, ([x, z]) => [x - ox, z - oz], () => 0, new Map(), {uvOrigin: [ox, oz]});
    const {position, uv} = out.surfaces.find(s => s.kind === 'roadSetts').geometry.attributes;
    for (let i = 0; i < position.count; i++) {
      assert.ok(Math.abs(uv.getX(i) * 1.5 - position.getX(i) - ox) < 1e-5);
      assert.ok(Math.abs(uv.getY(i) * 1.5 - position.getZ(i) - oz) < 1e-5);
    }
  }
});

test('directed transit strip stays on the right and stops at a mapped junction', () => {
  const eastbound = road(
    'eastbound',
    [
      [-28, 0],
      [0, 0],
      [28, 0],
    ],
    {transitLanes: [2], oneway: 'yes'},
  );
  const sideStreet = road(
    'side',
    [
      [0, 0],
      [0, 20],
    ],
    {width: 5, lanes: 1},
  );
  const group = buildStreetSpace([eastbound, sideStreet], project, (x, z) => z * 0.025);
  const transit = group.getObjectByName('transit');
  const positions = transit.geometry.attributes.position;
  for (let i = 0; i < positions.count; i += 3) {
    const x = [0, 1, 2].map((j) => positions.getX(i + j));
    assert.ok(Math.max(...x) <= -5.5 || Math.min(...x) >= 5.5);
    for (let j = 0; j < 3; j++) assert.ok(positions.getZ(i + j) >= 1.5);
    assert.equal(transit.userData.featureAt({faceIndex: i / 3}), eastbound);
  }
  const asphalt = group.getObjectByName('asphalt');
  assert.equal(asphalt.userData.featureAt({faceIndex: 0}), eastbound);
  assert.equal(
    asphalt.userData.featureAt({faceIndex: asphalt.geometry.attributes.position.count / 3 - 1}),
    sideStreet,
  );
});

test('indoor surfaces and stairs with modeled decks are delegated, missing decks have a fallback', () => {
  const indoor = road(
    'inside',
    [
      [0, 0],
      [5, 0],
    ],
    {indoor: true},
  );
  const stair = road(
    'stair',
    [
      [0, 0],
      [8, 0],
    ],
    {kind: 'path', highway: 'steps', deck_stair: {target: 'deck'}},
  );
  const withoutDeck = buildStreetSpace([indoor, stair], project, () => 0);
  assert.deepEqual(withoutDeck.userData.stats, {path: 1});
  assert.equal(withoutDeck.getObjectByName('asphalt').userData.featureAt({faceIndex: 0}), stair);
  const withDeck = buildStreetSpace([indoor, stair], project, () => 0, new Map([['deck', () => 0]]));
  assert.equal(withDeck.children.length, 0);
});

test('a modeled terrace and roof driveway have no duplicate at street level', () => {
  const points = [[0, 0], [8, 0]];
  const terrace = road('terrace', points, {kind: 'path', architecture_target: 'museum'});
  const ramp = road('drive', points, {roof_access: {target: 'garage'}});
  assert.equal(buildStreetSpace([terrace, ramp], project, () => 0).children.length, 0);
});

test('a walking route shares the plaza finish inside its outline and remains pickable', () => {
  const way = road('walk', [[0, 0], [20, 0]], {kind: 'path', highway: 'footway',
    surface: 'paving_stones', plazaPavingSpans: [[0.25, 0.75]]});
  const group = buildStreetSpace([way], project, () => 0);
  const overlay = group.getObjectByName('plazaWalk');
  assert.equal(overlay.material.depthWrite, false);
  assert.equal(overlay.material.colorWrite, false);
  assert.equal(overlay.userData.featureAt({faceIndex: 0}), way);
  overlay.geometry.computeBoundingBox();
  assert.equal(overlay.geometry.boundingBox.min.x, 5);
  assert.equal(overlay.geometry.boundingBox.max.x, 15);
  const remaining = group.getObjectByName('pavement').geometry.attributes.position;
  for (let i = 0; i < remaining.count; i++) assert.ok(remaining.getX(i) <= 5 || remaining.getX(i) >= 15);
});

test('bridge footpaths without a join width retain finite vertices and meet the mapped mouth', () => {
  for (const [join, mouthHalfWidth] of [
    [{rise_m: 0.16}, 1],
    [{rise_m: 0.16, edge: [[20, -2], [20, 2]]}, 2],
  ]) {
    const footway = road('approach', [[0, 0], [20, 0]], {
      kind: 'path', highway: 'footway', surface: 'paving_stones', width: 2,
      end_deck_join: {target: 'bridge', ...join},
    });
    const deck = new Map([['bridge', () => 3]]);
    const group = buildStreetSpace([footway], project, () => 0, deck);
    const positions = group.getObjectByName('pavement').geometry.attributes.position;
    assert.ok(positions.array.every(Number.isFinite));
    const lips = new Set();
    for (let i = 0; i < positions.count; i++) {
      if (positions.getX(i) === 20) {
        lips.add(positions.getZ(i));
        assert.ok(Math.abs(positions.getY(i) - (3.16 + streetOffset)) < 1e-5);
      }
    }
    assert.deepEqual(lips, new Set([-mouthHalfWidth, mouthHalfWidth]));
  }
});

test('a bank path meets both corners of an oblique deck pavement at deck height', () => {
  const way = road('approach', [[0, 0], [10, 0]], {kind: 'path', width: 2, surface: 'paving_stones',
    end_deck_join: {target: 'span', edge: [[11, 3], [10, -1]], rise_m: 0.16}});
  const group = buildStreetSpace([way], project, () => 0, new Map([['span', () => 4]]));
  const points = group.getObjectByName('pavement').geometry.attributes.position;
  const contains = (x, y, z) => Array.from({length: points.count}, (_, i) =>
    Math.hypot(points.getX(i)-x, points.getY(i)-y, points.getZ(i)-z)).some(d => d < 1e-5);
  assert.ok(contains(0, streetOffset + 0.09, -1));
  assert.ok(contains(0, streetOffset + 0.09, 1));
  assert.ok(contains(10, 4.16 + streetOffset, -1));
  assert.ok(contains(11, 4.16 + streetOffset, 3));
});

test('a strip laid in lanes over a bank keeps its cross edges closed towards the flat part', () => {
  // A bank along the road whose crown sinks away after 40 m: the first part is laid in lanes, the rest is flat.
  const elevation = (x, z) => 2 * Math.max(0, 1 - Math.abs(z) / 4) * Math.max(0, 1 - Math.max(0, x - 20) / 20);
  const bank = road('bank', [[0, 0], [70, 0]], {width: 7, lanes: 1});
  for (const surface of ['asphalt', 'wood']) {
    const feature = {...bank, properties: {...bank.properties, surface, ...(surface === 'wood' ? {bridge_material: 'wood'} : {})}};
    const mesh = buildStreetSpace([feature], project, elevation).getObjectByName(surface === 'wood' ? 'timber' : 'asphalt');
    const {position: {array: pos}, uv: {array: uv}} = mesh.geometry.toNonIndexed().attributes;
    assert.equal(uv.length / 2, pos.length / 3);
    const edges = new Map();
    for (let i = 0; i < pos.length; i += 9) {
      const corner = k => [0, 1, 2].map(j => pos[i + 3 * k + j].toFixed(3)).join();
      for (const [a, b] of [[0, 1], [1, 2], [2, 0]]) {
        const name = [corner(a), corner(b)].sort().join('|');
        edges.set(name, (edges.get(name) ?? 0) + 1);
      }
    }
    // Every edge used once lies on the rim of the strip, none across it.
    const open = [...edges].filter(([, count]) => count === 1).map(([name]) => name.split('|').map(p => p.split(',').map(Number)));
    for (const [[x0, , z0], [x1, , z1]] of open) {
      const end = x0 === x1 && (x0 === 0 || x0 === 70), side = z0 === z1 && Math.abs(z0) === 3.5;
      assert.ok(end || side, `open edge ${x0},${z0} to ${x1},${z1}`);
    }
    assert.ok(pos.length / 9 > 2 * 20, 'part of the strip is laid in lanes');
  }
});
