// SPDX-License-Identifier: GPL-3.0-or-later
// The "one window" opening: which form plays, what the prepared picture looks like, and how the live scene takes over from it.
import test from 'node:test';
import assert from 'node:assert/strict';
import * as THREE from 'three';
import {between, pictureLayers} from '../src/opening-picture.js';
import {awake, bank, chooseOpening, ease, following, FORMS, lens, PICTURE, placed} from '../src/opening-shot.js';
import {openingFlight} from '../src/opening-flight.js';
import {installVeil, veil} from '../src/opening-veil.js';

const settings = {absence_days: 14, shots: [{id: 'a'}, {id: 'b'}, {id: 'c'}]};
const day = 86400000, now = 1000 * day;
const choose = (search = '', more = {}) => chooseOpening(settings, new URLSearchParams(search), {now, ...more});

test('a first visit sees the whole opening at the first house, a later one a short form at the next', () => {
  assert.deepEqual(choose(), {form: 'full', index: 0});
  assert.deepEqual(choose('', {last: now - day, index: 0}), {form: 'short', index: 1});
  assert.deepEqual(choose('', {last: now - day, index: 2}), {form: 'short', index: 0});
  assert.deepEqual(choose('', {last: now - 14 * day, index: 0}), {form: 'full', index: 1});
  assert.deepEqual(choose('intro=3', {last: now - day, index: 0}), {form: 'full', index: 1});
  assert.deepEqual(choose('intro=3&introShot=c'), {form: 'full', index: 2});
  assert.deepEqual(choose('introForm=short'), {form: 'short', index: 0});
  // A house taken out of the list since the last visit.
  assert.deepEqual(choose('', {last: now - day, index: 7}), {form: 'short', index: 2});
});

test('a house for the night only is left out by day', () => {
  const shots = [{id: 'a'}, {id: 'neon', when: 'night'}, {id: 'c'}];
  assert.deepEqual([following(shots, 0, true), following(shots, 0, false), following(shots, 2, false)], [1, 2, 0]);
  assert.equal(chooseOpening({shots}, new URLSearchParams(), {last: now - day, index: 0, night: false, now}).index, 2);
});

test('a shared link keeps its own view, measurements and other openings keep the page as it was', () => {
  assert.deepEqual(choose('cam=22.9,53.8,400,20,55'), {form: 'own', index: -1});
  assert.equal(choose('cam=22.9,53.8,400,20,55', {reduced: true}), null);
  for (const search of ['intro=0', 'intro=1', 'perf=report', 'shots=1', 'bench=1', 'view=home', 'walk=soak', 'photo=1,2,3,4,5,6'])
    assert.equal(choose(search), null, search);
  for (const why of ['survey', 'travel', 'inside', 'fading']) assert.equal(choose('', {[why]: true}), null, why);
  assert.equal(chooseOpening(undefined, new URLSearchParams()), null);
});

test('reduced motion gets a still picture', () => {
  assert.deepEqual(choose('', {reduced: true}), {form: 'still', index: 0});
  assert.equal(FORMS.still.flight, 0);
});

test('the picture covers every screen and keeps the house in view on a phone', () => {
  for (const [w, h] of [[320, 568], [390, 664], [390, 844], [430, 932], [768, 1024], [1200, 750], [1920, 1080], [2560, 1080], [844, 390]]) {
    const {scale, left, top} = placed(w, h);
    assert.ok(left <= .5 && top <= .5 && left + PICTURE.width * scale >= w - .5 && top + PICTURE.height * scale >= h - .5, `${w}x${h}`);
    if (w < 600) assert.ok(lens(w / h) * w / h > .2, `${w}x${h}`);
  }
});

test('the mist hides the whole screen at the moment the picture gives way', () => {
  const y = bank.top(bank.middle);
  assert.ok(y + bank.edge < -.04 && y + bank.edge + bank.core > 1.04, `${y}`);
  assert.ok(bank.middle < .4);
});

test('the flight goes forward only, from the join to the home view, and the town wakes outward', () => {
  let place = -1, radius = 0;
  for (let u = 0; u <= 1; u += .05) {
    assert.ok(ease(u) >= place && awake(u) >= radius);
    place = ease(u); radius = awake(u);
  }
  assert.deepEqual([ease(0), ease(1), ease(2)], [0, 1, 1]);
  assert.ok(awake(0) < 60 && awake(1) > 2500);
});

const row = (...colours) => colours.map(c => c.repeat(3)).join('');
const picture = {width: 1048, height: 800, sun: {summer: [-14, -8, -2, 3, 9, 58], winter: [-55, -8, -1, 2, 8, 16]}, ground: 0,
  colours: [row('A', 'A', 'A', 'A', 'A', '_', '_', '_', '_', '_', '_', '_')], planes: [['M0 0h1z', 0, 0], ['M1 1h1z', 1, 0]],
  leaves: [['M2 2h1z', 0, row('A', 'A', 'A', 'A', 'A', 'f', '_', 'A')]], branches: [['M3 3h1z', 1, row('A', 'A', 'A', 'A', 'A', 'A')]], windows: [], first: [0, 0]};

test('the picture takes the light of the hour, the snow and the trees of the season', () => {
  assert.deepEqual(between([0, 10, 20], 15), [1, .5]);
  assert.deepEqual([between([0, 10], -5), between([0, 10], 50)], [[0, 0], [0, 1]]);
  const plane = degrees => /fill="(#\w+)"[^>]*d="M0 0h1z"/.exec(pictureLayers(picture, {elevation: -20, degrees}).far)[1];
  assert.equal(plane({}), '#000000');
  assert.equal(plane({snow: 1}), '#ffffff');
  assert.equal(plane({snow: .5}), '#808080');
  const summer = pictureLayers(picture, {elevation: 40}), winter = pictureLayers(picture, {elevation: 40, degrees: {bare: 1}});
  assert.ok(summer.far.includes('M2 2') && !summer.near.includes('M3 3'));
  assert.ok(!winter.far.includes('M2 2') && winter.near.includes('M3 3'));
  // Lamps stand on the walls, behind the trees.
  const {far} = pictureLayers(picture, {elevation: 40, lamps: ['<lamp/>', '']});
  assert.ok(far.indexOf('M0 0h1z') < far.indexOf('<lamp/>') && far.indexOf('<lamp/>') < far.indexOf('M2 2'));
});

function flight(form = 'full') {
  const element = () => ({style: {}}), ends = [];
  let time = 0, playable = null, filled = true;
  globalThis.innerWidth = 390; globalThis.innerHeight = 780;
  const state = {form, night: true, haze: .9, atLeast: FORMS[form].atLeast, painted: 0, near: element(), far: element(), sky: element(), name: element(), air: element(), bank: element(),
    shot: form === 'own' ? null : {camera: {lon: 200, lat: 100, height: 7, heading: 10, tilt: 2}}, end: (...args) => ends.push(args)};
  const view = new THREE.PerspectiveCamera(42, .5, 20, 9000), target = new THREE.Vector3();
  view.position.set(0, 240, 340);
  view.lookAt(target);
  view.updateMatrixWorld();
  const player = openingFlight(state, {mist: () => ({r: .1, g: .2, b: .3}), playable: () => playable, filled: () => filled,
    pixels: () => ({x: 780, y: 1560}), now: () => time});
  const frame = () => { player.before(view, target); const seen = {position: view.position.clone(), fov: view.fov}; player.after(view); return seen; };
  return {state, view, player, ends, frame, at: ms => { time = ms; }, ready: (all = true) => { playable = time; filled = all; }};
}

test('the live scene waits for the map, not the map for it, and the map stays at home all the while', () => {
  const f = flight(), home = f.view.position.clone();
  f.at(9000); f.frame();
  assert.equal(f.player.running, false);
  assert.deepEqual(veil.wave.toArray(), [0, 0, 0, 0]);
  f.ready(); f.frame();                         // one frame under the picture
  assert.equal(f.state.near.style.transform, undefined);
  f.at(9020); f.frame();
  assert.equal(f.player.running, true);
  // All it shows on the way lies inside the home view, whose tiles are loaded: it only moves along its line of sight.
  const line = new THREE.Vector3(0, -240, -340).normalize();
  let before = Infinity;
  for (const ms of [300, 900, 1500, 2100, 2500]) {
    f.at(9020 + ms);
    const {position} = f.frame(), away = position.distanceTo(home);
    assert.ok(away < before && position.y > 40, `${ms}: ${away}`);
    assert.ok(position.clone().sub(home).cross(line).length() < 1e-6);
    before = away;
    assert.deepEqual([f.view.position.toArray(), f.view.fov, f.view.near], [home.toArray(), 42, 20]);
  }
  assert.equal(f.state.near.style.display, 'none');
  f.at(9020 + FORMS.full.flight + 1); f.frame();
  assert.deepEqual(f.ends, [[true, 900]]);
  assert.equal(veil.wave.w, 0);
  assert.equal(f.player.running, false);
});

test('a view with many tiles missing gets a moment more, not longer', () => {
  const f = flight();
  f.at(3000); f.ready(false); f.frame();
  f.at(3000 + FORMS.full.patience - 10); f.frame();
  assert.equal(f.player.running, false);
  f.at(3000 + FORMS.full.patience + 10); f.frame(); f.frame();
  assert.equal(f.player.running, true);
});

test('a tap lands the flight in a quarter of a second, and before the flight there is nothing to land', () => {
  const f = flight();
  assert.equal(f.player.hurry(), false);
  f.ready(); f.at(2000); f.frame(); f.at(2010); f.frame(); f.at(2300); f.frame();
  assert.equal(f.player.hurry(), true);
  const from = f.frame().position;
  f.at(2420);
  assert.ok(f.frame().position.distanceTo(f.view.position) < from.distanceTo(f.view.position));
  f.at(2530); f.frame();
  assert.equal(f.ends.length, 1);
});

test('without a picture, for a shared link and with reduced motion the camera is left alone', () => {
  const late = flight();
  Object.assign(late.state, {near: undefined, far: undefined});
  late.ready(); late.at(3000); late.frame(); late.at(3010); late.frame(); late.at(3500); late.frame();
  const own = flight('own'), home = own.view.position.toArray();
  own.ready(); own.at(10); own.frame(); own.at(20); own.frame(); own.at(400);
  assert.deepEqual(own.frame().position.toArray(), home);
  assert.ok(veil.wave.w > 0);
  own.at(2000); own.frame();
  assert.deepEqual(own.ends, [[true, 900]]);
  const still = flight('still');
  still.ready(); still.at(600); still.frame();
  assert.deepEqual(still.ends, [[true, 700]]);
  assert.equal(still.state.near.style.transform, undefined);
});

test('the veil is put into the fog of every material once, as one shared object', () => {
  const three = {ShaderChunk: {fog_pars_fragment: '#ifdef USE_FOG\nuniform vec3 fogColor;\n#endif', fog_fragment: '#ifdef USE_FOG\nmix;\n#endif'},
    ShaderLib: {lambert: {uniforms: {fogColor: {}}}, depth: {uniforms: {}}}};
  installVeil(three);
  const once = {...three.ShaderChunk};
  installVeil(three);
  assert.deepEqual(three.ShaderChunk, once);
  assert.match(once.fog_fragment, /mix;[^]*openingVeil[^]*#endif$/);
  assert.equal(THREE.UniformsUtils.clone(three.ShaderLib.lambert.uniforms).openingVeil.value, veil);
  assert.equal(three.ShaderLib.depth.uniforms.openingVeil, undefined);
});
