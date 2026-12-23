import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from 'three';
import {createFestiveLights, festiveGeometry, inSeason} from '../src/festive-lights.js';

const file = {version: 1, models: {
  star: {solids: [], tubes: [{color: '#ffffff', radius: 0.1, glow: 2, path: [0, 0, 1, 0, 0, 2]}],
    bulbs: [{color: '#ff0000', size: 0.2, at: [1, 0, 3]}], pools: [{color: '#ffffff', radius: 2, strength: 0.5, at: [0, 0, 0]}]},
}, sites: [['star', 10, 5, 20, 0], ['star', 0, 0, 0, 90]]};
const season = {file: 'festive-0.json', from: '12-05', to: '02-02'};

test('the season holds both its days and crosses New Year', () => {
  for (const day of ['2026-12-05', '2026-12-31', '2027-01-20', '2027-02-02']) assert.ok(inSeason(day, season), day);
  for (const day of ['2026-12-04', '2027-02-03', '2026-07-18', null]) assert.ok(!inSeason(day, season), String(day));
  assert.ok(inSeason('2026-06-24', {from: '06-20', to: '06-30'}));
});

test('sites are placed east, north and up and turn clockwise', () => {
  const {body, bulbs, pools} = festiveGeometry(file);
  const at = i => new THREE.Vector3().fromBufferAttribute(bulbs.attributes.position, i).toArray().map(v => Math.round(v * 1000) / 1000 + 0);
  assert.deepEqual(at(0), [11, 8, 20]);
  assert.deepEqual(at(1), [0, 3, 1]);  // turned a quarter, east points south
  assert.equal(body.attributes.position.count, 2 * 4 * 6);
  assert.equal(pools.attributes.position.count, 8);
});

test('the file is asked for in its season only, once, and hides again after it', async () => {
  let day = '2026-07-18', asked = 0;
  const parent = new THREE.Group();
  const lights = createFestiveLights({reference: season, baseUrl: 'https://example.org/', parent, day: () => day,
    load: async () => { asked++; return {ok: true, json: async () => file}; }});
  await lights.update(700);
  assert.equal(asked, 0);
  day = '2026-12-24';
  await lights.update(700);
  await lights.update(700);
  assert.equal(asked, 1);
  assert.ok(lights.group.visible);
  assert.deepEqual(lights.group.children.map(c => c.visible), [true, false, false]);
  lights.setIntensity(1);
  assert.deepEqual(lights.group.children.map(c => c.visible), [true, true, true]);
  day = '2027-03-01';
  lights.update(700);
  assert.ok(!lights.group.visible);
});

test('a file that is missing for a moment is asked for again', async () => {
  let asked = 0;
  const later = [], parent = new THREE.Group();
  const lights = createFestiveLights({reference: season, baseUrl: 'https://example.org/', parent, day: () => '2026-12-24', wait: f => later.push(f),
    load: async () => ++asked === 1 ? {ok: false, status: 404} : {ok: true, json: async () => file}});
  await lights.update(700);
  await lights.update(700);
  assert.equal(asked, 1);
  assert.equal(lights.group, null);
  later.shift()();
  await lights.update(700);
  assert.equal(asked, 2);
  assert.ok(lights.group.visible);
});
