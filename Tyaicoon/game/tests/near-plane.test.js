// SPDX-License-Identifier: GPL-3.0-or-later
import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from 'three';
import {clearanceOf, nearPlane} from '../src/tiles.js';

const box = (x, z, height) => new THREE.Box3(new THREE.Vector3(x, 0, z), new THREE.Vector3(x + 125, height, z + 125));
function look(position, target) {
  const camera = new THREE.PerspectiveCamera(42, 1.6, 0.5, 5000);
  camera.position.set(...position);
  camera.lookAt(...target);
  camera.updateMatrixWorld();
  camera.updateProjectionMatrix();
  const frustum = new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse));
  return {camera, frustum};
}

test('a camera above the roofs keeps the near plane well out, and short of every roof', () => {
  const {camera, frustum} = look([60, 120, 300], [60, 0, 60]);
  const boxes = [box(0, 0, 20), box(0, -125, 20)];
  const near = nearPlane(120, clearanceOf(camera, boxes, 120, frustum));
  assert.ok(near > 12, `${near}`);
  const nearest = Math.min(...boxes.map(b => b.distanceToPoint(camera.position)));
  assert.ok(near < nearest / 2);
});

test('a tall building in view pulls the plane in; one behind the camera does not', () => {
  const {camera, frustum} = look([60, 120, 300], [60, 0, 60]);
  const boxes = [box(0, 0, 20)], open = clearanceOf(camera, boxes, 120, frustum);
  assert.ok(clearanceOf(camera, [...boxes, box(0, 150, 100)], 120, frustum) < open);
  assert.equal(clearanceOf(camera, [...boxes, box(0, 480, 200)], 120, frustum), open);
});

test('among the houses nothing changes', () => {
  const {camera, frustum} = look([60, 8, 60], [60, 2, 0]);
  assert.equal(clearanceOf(camera, [box(0, 0, 20)], 8, frustum), 0);
  assert.equal(nearPlane(8, 0), 0.5);
  assert.equal(nearPlane(100), 5);
  assert.equal(nearPlane(NaN, clearanceOf(camera, [box(0, 0, 20)], NaN, frustum)), 0.5);
});
