// SPDX-License-Identifier: GPL-3.0-or-later
// Reeds standing on the land cover `reed` (harness/reed_beds.py) near the camera: one crossed pair of cut-out cards, each a single
// triangle round its picture, drawn
// once per tuft in a single draw call per leaf tile. The ground cover alone carries the bed from afar and from above; with
// the distance the tufts sink into it, so none pops up. Phones (`info.lean`) and HLOD parents have the cover only.
import * as THREE from 'three';
import {reedSeason} from './foliage.js';
import {toneAtNight} from './building-light.js';
import {clearedStreet} from './snow.js';
import {reedColours} from './terrain-palette.js';

export const REED_FADE = [60, 95];  // metres from the camera: full height up to the first, gone at the second
const SPACING_M = 2.6, WIDTH_M = 3.2, HEIGHT_M = [1.35, 2.3];

const hash = (x, z, k) => {
  let n = Math.imul(x, 374761393) ^ Math.imul(z, 668265263) ^ Math.imul(k + 1, 1274126177);
  n = Math.imul(n ^ n >>> 13, 1274126177);
  return ((n ^ n >>> 16) >>> 0) / 4294967296;
};

// The tufts of one tile: [x, y, z, size] each, tile-local, where the whole part of `size` is a turn (0-63) and the rest the height
// in metres divided by 8. One jittered lattice covers the whole scene (`offset`: the tile's origin in it), so neighbouring tiles
// share no tuft and leave no gap. `square`: [x0, z0, x1, z1] of the tile.
export function scatterReeds(features, {project, offset: [ox, oz], elevation, square: [left, top, right, bottom]}) {
  const out = [];
  for (const {properties, geometry} of features) {
    if (properties.cover !== 'reed') continue;
    for (const polygon of geometry.type === 'MultiPolygon' ? geometry.coordinates : [geometry.coordinates]) {
      const rings = polygon.map(ring => ring.map(project));
      const zs = rings[0].map(p => p[1]);
      const first = Math.floor((Math.max(top, Math.min(...zs)) + oz) / SPACING_M) - 1;
      const last = Math.ceil((Math.min(bottom, Math.max(...zs)) + oz) / SPACING_M) + 1;
      for (let row = first; row <= last; row++) {
        // A whole row shares its z, so the spans inside the polygon are found once for it.
        const z = (row + 0.5 + 0.7 * (hash(row, 7, 3) - 0.5)) * SPACING_M - oz;
        if (z < top || z >= bottom) continue;
        const cuts = [];
        for (const ring of rings) for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
          const [ax, az] = ring[i], [bx, bz] = ring[j];
          if (az > z !== bz > z) cuts.push((bx - ax) * (z - az) / (bz - az) + ax);
        }
        cuts.sort((a, b) => a - b);
        for (let k = 0; k + 1 < cuts.length; k += 2) {
          const x0 = Math.max(left, cuts[k]), x1 = Math.min(right, cuts[k + 1]);
          for (let column = Math.floor((x0 + ox) / SPACING_M) - 1; column <= Math.ceil((x1 + ox) / SPACING_M); column++) {
            const x = (column + 0.5 + 0.9 * (hash(column, row, 0) - 0.5)) * SPACING_M - ox;
            if (x < x0 || x >= x1) continue;
            const height = HEIGHT_M[0] + (HEIGHT_M[1] - HEIGHT_M[0]) * hash(column, row, 1);
            // Off its row, or the rows would show as lanes; at the edge a stem or two then stands in the water.
            const away = z + 0.9 * (hash(column, row, 4) - 0.5) * SPACING_M;
            out.push(x, elevation(x, z) - 0.05, away, Math.floor(64 * hash(column, row, 2)) + height / 8);
          }
        }
      }
    }
  }
  return new Float32Array(out);
}

// Stems with a few blades and plumes, thinning out towards the sides and the top. Empty texels keep the colour of the
// reeds, so no dark fringe shows when the card is small.
export function reedTexels(size = 128) {
  const texels = new Uint8Array(size * size * 4);
  for (let i = 0; i < texels.length; i += 4) texels.fill(215, i, i + 3);
  let seed = 5381;
  const next = () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296;
  const dot = (x, y, wide, tone) => {
    for (let u = Math.floor(x - wide / 2 + 0.5); u < x + wide / 2; u++) {
      if (u < 1 || u >= size - 1 || y < 0 || y >= size - 1) continue;
      texels.set([tone, tone, tone, 255], (Math.floor(y) * size + u) * 4);
    }
  };
  for (let stem = 0; stem < 46; stem++) {
    const side = 2 * next() - 1, foot = size * (0.5 + 0.44 * side), lean = size * 0.1 * (next() - 0.5 + 0.5 * side);
    const top = size * (0.62 + 0.36 * next()) * (1 - 0.25 * side * side), tone = 168 + 70 * next(), plume = next() > 0.45;
    for (let y = 0; y < top; y++) {
      const t = y / top;
      dot(foot + lean * t * t, y, plume && t > 0.87 ? 4.2 * (1.03 - t) / 0.16 + 1.4 : 2.3 - 0.7 * t, tone * (0.72 + 0.28 * Math.min(1, 2 * t)));
    }
    for (let blade = 0; blade < 3; blade++) {
      const from = top * (0.25 + 0.5 * next()), long = size * (0.1 + 0.1 * next()), way = next() > 0.5 ? 1 : -1;
      for (let s = 0; s < long; s++) {
        const t = s / long, x = foot + lean * (from / top) ** 2 + way * s * 0.62;
        dot(x, from + long * (0.9 * t - 0.75 * t * t), 2.6 * (1 - t) + 1, tone * 0.94);
      }
    }
  }
  return texels;
}

export function reedGeometry() {
  const position = [], uv = [], index = [];
  for (const [dx, dz] of [[1, 0], [0, 1]]) {
    const start = position.length / 3;
    for (const [s, t] of [[-1, 0], [1, 0], [0, 2]]) {
      position.push(dx * s * WIDTH_M, t, dz * s * WIDTH_M);
      uv.push(s + 0.5, t);
    }
    index.push(start, start + 1, start + 2);
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.Float32BufferAttribute(position, 3));
  geometry.setAttribute('normal', new THREE.Float32BufferAttribute(new Array(6).fill([0, 1, 0]).flat(), 3));
  geometry.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  geometry.setIndex(index);
  return geometry;
}

export function reedMaterial() {
  const size = 128, map = new THREE.DataTexture(reedTexels(size), size, size);
  map.colorSpace = THREE.SRGBColorSpace;
  map.magFilter = THREE.LinearFilter;
  map.minFilter = THREE.LinearMipmapLinearFilter;
  map.generateMipmaps = true;
  map.needsUpdate = true;
  const material = new THREE.MeshStandardMaterial({map, alphaTest: 0.36, side: THREE.DoubleSide, roughness: 1});
  material.onBeforeCompile = shader => {
    shader.uniforms.reedSeason = {value: reedSeason};
    shader.uniforms.reedGreen = {value: new THREE.Color(reedColours.green)};
    shader.uniforms.reedStraw = {value: new THREE.Color(reedColours.straw)};
    shader.vertexShader = 'attribute vec4 tuft;\nvarying float reedTone;\n' + shader.vertexShader.replace('#include <begin_vertex>', `
      float turn = floor(tuft.w) * ${(Math.PI / 64).toFixed(6)};
      float away = distance((modelMatrix * vec4(tuft.xyz, 1.0)).xyz, cameraPosition);
      float tall = fract(tuft.w) * 8.0 * (1.0 - smoothstep(${REED_FADE[0].toFixed(1)}, ${REED_FADE[1].toFixed(1)}, away));
      reedTone = (1.18 + 0.2 * fract(tuft.w * 37.0)) * mix(0.74, 1.06, position.y);
      vec3 transformed = tuft.xyz + vec3(cos(turn) * position.x + sin(turn) * position.z, position.y * tall,
        cos(turn) * position.z - sin(turn) * position.x);`);
    shader.fragmentShader = `struct ReedSeason { float dry; };\nuniform ReedSeason reedSeason;\nuniform vec3 reedGreen, reedStraw;\nvarying float reedTone;\n`
      + shader.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
        if (vMapUv.x < 0.0 || vMapUv.x > 1.0 || vMapUv.y > 1.0) discard;  // the corners of the triangle beyond its picture
        diffuseColor.rgb *= mix(reedGreen, reedStraw, reedSeason.dry) * reedTone;`)
        // Both faces of a card take the light of the bed it stands in.
        .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal = normalize(vNormal);');
    clearedStreet(shader);  // the snow lies on the bed, not on the stems
    toneAtNight(shader);
  };
  return material;
}

// The drawn tufts of a tile: shared card and material, its own places.
export function reedMesh(places, card, material) {
  const geometry = new THREE.InstancedBufferGeometry();
  geometry.index = card.index;
  for (const name of ['position', 'normal', 'uv']) geometry.setAttribute(name, card.attributes[name]);
  geometry.setAttribute('tuft', new THREE.InstancedBufferAttribute(places, 4));
  geometry.instanceCount = places.length / 4;
  const box = new THREE.Box3(), point = new THREE.Vector3();
  for (let i = 0; i < places.length; i += 4) box.expandByPoint(point.fromArray(places, i));
  box.expandByVector(point.set(WIDTH_M / 2, 0, WIDTH_M / 2));
  box.max.y += HEIGHT_M[1];
  geometry.boundingBox = box;
  geometry.boundingSphere = box.getBoundingSphere(new THREE.Sphere());
  const mesh = new THREE.Mesh(geometry, material);
  mesh.receiveShadow = true;
  const lod = new THREE.LOD();
  lod.position.copy(geometry.boundingSphere.center);
  mesh.position.copy(lod.position).negate();
  lod.addLevel(mesh, 0);
  lod.addLevel(new THREE.Object3D(), geometry.boundingSphere.radius + REED_FADE[1]);
  return {lod, geometry};
}
