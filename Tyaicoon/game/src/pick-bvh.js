// Picking on merged batch geometry (docs/MUNICIPAL.md, "Picking with three-mesh-bvh"). A click used to
// test every triangle of every building, landmark and street-space batch (60–75 ms on the pilot). A bounding
// volume hierarchy per geometry makes a raycast logarithmic in its triangle count.
//
// - BVHs are built off the main thread by three-mesh-bvh's worker, one geometry at a time, in idle time;
//   the main thread only copies the position and index arrays and reads back the serialised tree.
// - `indirect: true` leaves the index buffer untouched, so drawing order and face indices (entryAt,
//   featureAt) stay exactly as before.
// - Mesh.prototype.raycast uses the BVH only when the geometry has one and its position and index arrays
//   are the ones it was built from. A tap before the BVH is ready (the first seconds of a visit) goes over the
//   triangles in a plain loop over the arrays and passes the few that the ray meets to three.js, whose own loop makes
//   several objects per triangle and took a tenth of a second on a phone. The hits are three.js's either way.
import {Matrix4, Mesh, Ray, Sphere} from 'three';
import {MeshBVH} from 'three-mesh-bvh';
import {GenerateMeshBVHWorker} from 'three-mesh-bvh/src/workers/GenerateMeshBVHWorker.js';

const MIN_TRIANGLES = 256;
const queue = [], queued = new WeakSet();
let generator = null, running = false, releaseTimer;

const original = Mesh.prototype.raycast;
Mesh.prototype.raycast = function raycast(raycaster, intersects) {
  const bvh = this.geometry?.boundsTree;
  if (bvh && current(this.geometry, bvh)) return bvh.raycastObject3D(this, raycaster, intersects);
  if (!scan(this, raycaster, intersects)) original.call(this, raycaster, intersects);
};

const inverse = new Matrix4(), localRay = new Ray(), sphere = new Sphere();
// False where the plain loop does not apply.
function scan(mesh, raycaster, intersects) {
  const {geometry, material} = mesh, position = geometry?.attributes.position, index = geometry?.index?.array;
  if (!material || mesh.isSkinnedMesh || mesh.isInstancedMesh || mesh.isBatchedMesh || mesh.morphTargetInfluences?.length) return false;
  if (!(position?.array instanceof Float32Array) || position.isInterleavedBufferAttribute || position.itemSize !== 3) return false;
  const {start, count} = geometry.drawRange, end = Math.min(index ? index.length : position.count, start + count);
  if ((end - start) / 3 < MIN_TRIANGLES) return false;
  if (!geometry.boundingSphere) geometry.computeBoundingSphere();
  if (!raycaster.ray.intersectsSphere(sphere.copy(geometry.boundingSphere).applyMatrix4(mesh.matrixWorld))) return true;
  localRay.copy(raycaster.ray).applyMatrix4(inverse.copy(mesh.matrixWorld).invert());
  if (!geometry.boundingBox) geometry.computeBoundingBox();
  if (!localRay.intersectsBox(geometry.boundingBox)) return true;
  const met = trianglesOnRay(localRay, position.array, index, start, end);
  const range = geometry.drawRange;
  try {
    for (const first of met) {
      geometry.drawRange = {start: first, count: 3};
      original.call(mesh, raycaster, intersects);
    }
  } finally { geometry.drawRange = range; }
  return true;
}

// The first corners of the triangles that a line goes through, a hair's breadth around their edges included (Möller and Trumbore).
export function trianglesOnRay({origin, direction}, points, index, start, end, hair = 1e-4) {
  const met = [], {x: ox, y: oy, z: oz} = origin, {x: dx, y: dy, z: dz} = direction;
  for (let i = start; i + 2 < end; i += 3) {
    const a = 3 * (index ? index[i] : i), b = 3 * (index ? index[i + 1] : i + 1), c = 3 * (index ? index[i + 2] : i + 2);
    const ax = points[a], ay = points[a + 1], az = points[a + 2];
    const e1x = points[b] - ax, e1y = points[b + 1] - ay, e1z = points[b + 2] - az;
    const e2x = points[c] - ax, e2y = points[c + 1] - ay, e2z = points[c + 2] - az;
    const px = dy * e2z - dz * e2y, py = dz * e2x - dx * e2z, pz = dx * e2y - dy * e2x;
    const det = e1x * px + e1y * py + e1z * pz;
    if (det === 0) continue;
    const tx = ox - ax, ty = oy - ay, tz = oz - az, u = (tx * px + ty * py + tz * pz) / det;
    if (u < -hair || u > 1 + hair) continue;
    const qx = ty * e1z - tz * e1y, qy = tz * e1x - tx * e1z, qz = tx * e1y - ty * e1x;
    const v = (dx * qx + dy * qy + dz * qz) / det;
    if (v >= -hair && u + v <= 1 + hair) met.push(i);
  }
  return met;
}

function current(geometry, bvh) {
  const position = geometry.attributes.position;
  return bvh.source.position === position.array && bvh.source.version === position.version &&
    bvh.source.index === (geometry.index?.array ?? null);
}

const triangles = geometry => (geometry.index ? geometry.index.count : geometry.attributes.position?.count ?? 0) / 3;

// three-mesh-bvh builds over the geometry's draw range. A tiered landmark batch (landmark-tiers.js) far from the camera draws
// a prefix of its index, but the tree is built once and used at every distance, so it always covers the whole index.
const wholeIndex = geometry => geometry.index && (geometry.drawRange.start !== 0 || geometry.drawRange.count < geometry.index.count)
  ? {range: {start: 0, count: geometry.index.count}} : {};

// Queue BVH builds for the meshes under `roots` that lack one. Cheap: one traversal, no geometry work.
export function ensurePickBVH(roots, releaseIdle = false) {
  if (globalThis.__bisect?.has('noBvh')) return;
  for (const root of roots) if (root?.isObject3D) root.traverse(object => {
    const geometry = object.geometry;
    if (!object.isMesh || object.isSkinnedMesh || !geometry?.attributes.position || queued.has(geometry)) return;
    if (geometry.morphAttributes?.position || geometry.attributes.position.isInterleavedBufferAttribute) return;
    if (triangles(geometry) < MIN_TRIANGLES) return;
    queued.add(geometry);
    let disposed = false;
    geometry.addEventListener('dispose', () => { disposed = true; });
    queue.push({geometry, disposed: () => disposed});
  });
  pump(releaseIdle);
}

const idle = () => new Promise(resolve => {
  if (typeof requestIdleCallback === 'function') requestIdleCallback(() => resolve(), {timeout: 200});
  else setTimeout(resolve, 16);
});

async function pump(releaseIdle) {
  if (running || !queue.length) return;
  clearTimeout(releaseTimer);
  running = true;
  generator ??= new GenerateMeshBVHWorker();
  while (queue.length) {
    const {geometry, disposed} = queue.shift();
    if (disposed()) continue;
    await idle();
    if (disposed()) continue;
    const position = geometry.attributes.position, source = {position: position.array, version: position.version,
      index: geometry.index?.array ?? null};
    try {
      const bvh = await generator.generate(geometry, {indirect: true, maxLeafSize: 10, ...wholeIndex(geometry)});
      if (disposed()) continue;
      bvh.source = source;
      if (current(geometry, bvh)) geometry.boundsTree = bvh;
      else queued.delete(geometry);  // changed during the build: built again on the next ensurePickBVH
    } catch (error) {
      console.warn('Pick BVH build failed', error);
    }
  }
  running = false;
  // Completed trees live on geometry, independently of the builder.
  if (releaseIdle) releaseTimer = setTimeout(() => {
    if (!running && !queue.length) {
      generator?.dispose();
      generator = null;
    }
  }, 8000);
}

// Terminal page teardown only. An idle build may still be awaiting a worker response.
export function releasePickBVH() {
  clearTimeout(releaseTimer);
  queue.length = 0;
  generator?.dispose();
  generator = null;
}

// Synchronous build, for tests.
export function buildPickBVH(geometry) {
  const position = geometry.attributes.position;
  const bvh = new MeshBVH(geometry, {indirect: true, maxLeafSize: 10, ...wholeIndex(geometry)});
  bvh.source = {position: position.array, version: position.version, index: geometry.index?.array ?? null};
  geometry.boundsTree = bvh;
  return bvh;
}
