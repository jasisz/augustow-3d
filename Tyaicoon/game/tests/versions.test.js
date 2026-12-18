import test from 'node:test';
import assert from 'node:assert/strict';
import {versionUrl} from '../src/hud/version-url.js';

const today = '/generated/town-tiles/scene.json', old = {scene: 'town-old-tiles', bbox: [10, 50, 11, 51]};

test('a switch keeps the view and names the other scene', () => {
  const url = versionUrl('https://x.test/?cam=10.5,50.5,90,0,50&time=14:00', today, today, old);
  assert.equal(url.searchParams.get('scene'), '/generated/town-old-tiles/scene.json');
  assert.equal(url.searchParams.get('cam'), '10.5,50.5,90,0,50');
  assert.equal(url.searchParams.get('time'), '14:00');
});

test('a view outside the other scene opens at its home', () => {
  assert.equal(versionUrl('https://x.test/?cam=12,50.5,90,0,50', today, today, old).searchParams.has('cam'), false);
});

test('the way back to the default scene needs no scene parameter', () => {
  const url = versionUrl('https://x.test/?scene=%2Fgenerated%2Ftown-old-tiles%2Fscene.json&cam=10.5,50.5,90,0,50',
    '/generated/town-old-tiles/scene.json', today, {scene: 'town-tiles'});
  assert.equal(url.searchParams.has('scene'), false);
  assert.equal(url.searchParams.has('cam'), true);
});

test('a switch carries the exact camera', () => {
  const url = versionUrl('https://x.test/?cam=10.5,50.5,90,0,50', today, today, old,
    {lon: 10.1234567, lat: 50.7654321, distance: 88.126, azimuth: -Math.PI / 4, polar: Math.PI / 3});
  assert.equal(url.searchParams.get('cam'), '10.1234567,50.7654321,88.13,45.000,60.000');
});
