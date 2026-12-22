import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from 'three';
import {hideThinLamps, lampKind, lampKindMaterial, lampKindMeshes} from '../src/lamp-models.js';
import {createLampPoints, lampPointGeometry} from '../src/lamp-points.js';
import {coarseLightField} from '../src/hlod-light.js';
import {lampFoot, lampParts} from '../src/street-lighting.js';
import {createTileLighting, townLattice} from '../src/tile-lighting.js';

function lamp(id, x = 0, bearing = 0, style = 'crook') {
  return {id, geometry: {coordinates: [x, 0]}, properties: {
    style, height: 7, material: 'black', streetBearing: 90,
    heads: [{bearing, mountHeight: 7, kelvin: 3000, role: 'roadway'},
      {bearing: (bearing + 180) % 360, mountHeight: 6, kelvin: 3000, role: 'path'}],
  }};
}
const place = {project: p => p, elevation: () => 0, decks: []};

test('a crook hangs each lantern at its own height, the higher one over the street', () => {
  for (const style of ['crook', 'crook-globe']) {
    const lenses = [];
    lampParts(lamp('a', 0, 90, style), place, (form, tint, lit, m) => { if (lit) lenses.push(new THREE.Vector3().setFromMatrixPosition(m)); }, () => {});
    assert.equal(lenses.length, 2);
    assert.ok(lenses[0].x > 0.5 && lenses[1].x < -0.5);
    assert.ok(Math.abs(lenses[0].y - lenses[1].y - 1) < 1e-6);
  }
});

test('a lamp on a pier stands on its deck', () => {
  const pier = lamp('a');
  pier.properties.standing_m = 2.5;
  assert.equal(lampFoot(pier, place).y, 2.5);
  assert.equal(lampFoot(lamp('b'), place).y, 0.16);
  pier.properties.height = 7.3;  // a kind of its own: its geometry starts at the foot all the same
  const {geometry} = lampKind(pier);
  geometry.computeBoundingBox();
  assert.ok(Math.abs(geometry.boundingBox.min.y) < 0.1);
});

test('lamps of one kind share a geometry and a draw, whatever way they face', () => {
  assert.equal(lampKind(lamp('a', 0, 10)).geometry, lampKind(lamp('b', 5, 200)).geometry);
  const meshes = lampKindMeshes([lamp('a'), lamp('b', 5, 90), lamp('c', 9, 0, 'crook-globe')],
    f => [f.geometry.coordinates[0], 1, 0], new THREE.MeshStandardMaterial());
  assert.deepEqual(meshes.map(m => m.count), [2, 1]);
  assert.equal(meshes[0].userData.featureAt({instanceId: 1}).id, 'b');
  // Facing east, the street lantern of the second lamp lies to its east.
  const m = new THREE.Matrix4();
  meshes[0].getMatrixAt(1, m);
  const north = new THREE.Vector3(0, 0, -1).applyMatrix4(m);
  assert.ok(Math.abs(north.x - 6) < 1e-6 && Math.abs(north.z) < 1e-6);
});

test('the glass of a kind follows the night and its post does not shine', () => {
  const intensity = {value: 0};
  const shader = {...THREE.ShaderLib.standard, uniforms: {}};
  lampKindMaterial(intensity).onBeforeCompile(shader);
  assert.equal(shader.uniforms.streetPower, intensity);
  assert.match(shader.fragmentShader, /totalEmissiveRadiance \+= glass \* vLit \* streetPower/);
  const {color, lit} = lampKind(lamp('a')).geometry.attributes;
  assert.equal(color.count, lit.count);
  assert.deepEqual([...new Set(lit.array)].sort(), [0, 1]);
});

test('posts too thin to see are hidden and come back nearer', () => {
  const [mesh] = lampKindMeshes([lamp('a')], () => [0, 0, 0], new THREE.MeshStandardMaterial());
  const camera = new THREE.PerspectiveCamera(50);
  camera.userData.viewportHeight = 1000;
  const at = z => { camera.position.set(0, 0, z); hideThinLamps([mesh], camera, 0.75); return mesh.visible; };
  assert.deepEqual([at(50), at(900), at(50)], [true, false, true]);
  camera.position.set(0, 0, 900);
  hideThinLamps([mesh], camera, 0);
  assert.equal(mesh.visible, true);
});

test('the far lights are asked for once, at the first dusk', async () => {
  const asked = [], parent = new THREE.Group();
  const load = async url => { asked.push(String(url)); return {ok: true, json: async () => ({version: 1, metres: 0.25, points: [40, 32, -20, 3000, 0, 0, 0, 4000]})}; };
  const lights = createLampPoints({reference: {file: 'street-lamps-1.json'}, baseUrl: 'https://example.org/town/scene.json', parent, load});
  lights.raise([0, 5, 0]);
  lights.setIntensity(0);
  lights.setIntensity(0.1);
  assert.deepEqual(asked, []);
  await lights.setIntensity(0.8);
  lights.setIntensity(1);
  assert.deepEqual(asked, ['https://example.org/town/street-lamps-1.json']);
  assert.deepEqual([...lights.points.geometry.attributes.position.array].slice(0, 3), [10, 8, -5]);
  assert.equal(lights.points.geometry.attributes.position.array[4], 5);
  lights.raise([10, 12, -5]);
  assert.equal(lights.points.geometry.attributes.position.array[1], 12);
  assert.equal(parent.children.length, 1);
  lights.setIntensity(0);
  assert.equal(lights.points.visible, false);
  assert.throws(() => lampPointGeometry({version: 2, metres: 1, points: []}));
});

test('the light field of a long street has larger texels and stays within a megabyte', () => {
  const frame = {width: 14000, depth: 6000};
  assert.equal(townLattice(frame, [0, 0, 125, 125]).nx, 8750);
  const long = townLattice(frame, [0, 0, 2000, 1500]);
  assert.ok(long.nx < 8750 && (2000 * long.nx / 14000) * (1500 * long.nz / 6000) * 4 <= 1.05 * 2 ** 20);
});

test('a town paints its small fields at once, and an empty tile parent draws no posts', () => {
  const model = {project: xy => xy, elevation: () => 0};
  const city = createTileLighting({frame: {width: 2000, depth: 2000}, manifest: {streetLamps: {}}, model});
  const record = key => {
    const group = new THREE.Group(), surface = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshStandardMaterial());
    surface.userData.lightingReceiver = 'ground';
    group.add(surface);
    return {key, square: [-40, -40, 40, 40], render: {street_lighting: [lamp('a')]}, result: {group, dropBelow: 0}};
  };
  const tile = record('leaf');
  city.add(tile);
  const shader = {...THREE.ShaderLib.standard, uniforms: {}};
  tile.result.group.children[0].material.onBeforeCompile(shader);
  const {streetIrradiance, streetBlend} = shader.uniforms, blank = streetIrradiance.value;
  city.setIntensity(1);
  city.tick(0);
  assert.notEqual(streetIrradiance.value, blank);
  assert.equal(streetBlend.value, 0);
  assert.equal(city.tick(20), false);
  assert.equal(city.meshes.length, 1);
});

test('a coarse field of a town has the warmer, dimmer pools of its leaves', () => {
  const box = {project: p => p, elevation: () => 0, rect: [-20, -20, 20, 20], texel: 1};
  const sum = (field, c) => field.pixels.reduce((s, v, i) => s + (i % 4 === c ? v : 0), 0);
  const city = coarseLightField([lamp('a')], box), town = coarseLightField([lamp('a')], {...box, town: true});
  assert.ok(sum(town, 0) < sum(city, 0));
  assert.ok(sum(town, 2) / sum(town, 0) < sum(city, 2) / sum(city, 0));
});
