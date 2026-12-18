// SPDX-License-Identifier: GPL-3.0-or-later
import test from 'node:test';
import assert from 'node:assert/strict';
import {indexLoader, placeIndex} from '../src/hud/place-index.js';
import {titlePage} from '../scripts/lib/page-language.mjs';

const data = {
  version: 1, optional: ['ul', 'nr'], words: {al: 'aleja', sp: 'szkoła podstawowa', 2: 'ii'},
  streets: [
    ['3 Maja', '', '', '', 10, 50, 300, 20, '1,0,0,70,90;3,5,0,70,90;12,10,-20,80,270;12A,11,-20,80,270;120,40,0,70,90'],
    ['Łąkowa', '', '', 'Meadow', 10.01, 50, 200, 0, '7,1,1,70,0;9/1,2,2,70,0'],
    ['Nowa', 'Port', 'Długa', '', 10.02, 50, 0, 0, '5,0,0,70,10'],
    ['Długa (dziś Nowa)', '', '', '', 10.02, 50, 250, 45, ''],
    ['Aleja Jana II', '', '', '', 10.03, 50, 250, 45, '14,0,0,90,10'],
  ],
  places: [['Szkoła Podstawowa nr 2', 'school', 10, 50.01, 90, 0], ['Kościół Świętej Anny', 'worship', 10, 50.02, 150, 180, 'fara'],
    ['Port', 'district', 10, 50.03, 600, 0], ['Port', 'water', 10, 50.04, 300, 0]],
  featured: ['Kościół Świętej Anny', 'Port', '3 Maja'],
};
const index = placeIndex(data);
const names = query => index.search(query).map(r => r.place.name);

test('a house is found in any spelling and word order, and seen from its street', () => {
  for (const query of ['3 Maja 12', '3 maja 12', '12 3 MAJA', 'ul. 3 maja 12', 'maja 3 12']) assert.equal(names(query)[0], '3 Maja 12', query);
  assert.deepEqual(names('3 maja 12'), ['3 Maja 12', '3 Maja 12A', '3 Maja 120']);
  assert.equal(names('3 maja 12 a')[0], '3 Maja 12A');
  assert.equal(names('lakowa 9/1')[0], 'Łąkowa 9/1');
  assert.equal(names('al jana 2 14')[0], 'Aleja Jana II 14');
  const [{place, ranges}] = index.search('3 maja 12');
  assert.deepEqual([place.kind, place.lon, place.lat, place.distance, place.heading], ['address', 10.0001, 49.9998, 80, 270]);
  assert.deepEqual(ranges.map(([a, b]) => place.name.slice(a, b)), ['3', 'Maja', '12']);
});

test('streets, former names and places by short forms; nothing that is not there', () => {
  assert.equal(names('3 maja')[0], '3 Maja');
  assert.equal(names('lakowa')[0], 'Łąkowa');
  assert.equal(names('meadow')[0], 'Łąkowa');
  assert.deepEqual(names('dluga 5'), ['Nowa 5, Port (formerly Długa)']);
  assert.equal(names('długa')[0], 'Długa (dziś Nowa)');
  assert.equal(names('sp 2')[0], 'Szkoła Podstawowa nr 2');
  assert.equal(names('anny swietej')[0], 'Kościół Świętej Anny');
  assert.equal(names('fara')[0], 'Kościół Świętej Anny');
  assert.deepEqual(names('lakowa 99'), ['Łąkowa'], 'a missing number still offers its street');
  for (const query of ['bank', 'bank 3', '', '?', 'ul']) assert.deepEqual(names(query), [], query);
});

test('the empty field offers the chosen places, a district before a water of the same name', () => {
  assert.deepEqual(index.shortList().map(g => [g.title, g.items.map(p => p.id)]), [
    ['Landmarks', ['worship:Kościół Świętej Anny', 'street:3 Maja']], ['Districts', ['district:Port']]]);
});

test('the index is optional and its file name is checked', () => {
  assert.equal(indexLoader(undefined, '/generated/a-tiles/scene.json'), null);
  assert.throws(() => indexLoader({file: '../secret.json'}, '/generated/a-tiles/scene.json'));
  assert.throws(() => placeIndex({version: 2}));
});

test('the area names the browser tab', () => {
  const html = '<html lang="en"><title>Engine</title>';
  assert.equal(titlePage(html, undefined), html);
  assert.equal(titlePage(html, 'Town & "Port"'), '<html data-page-title="Town &amp; &quot;Port&quot;" lang="en"><title>Town &amp; &quot;Port&quot;</title>');
});
