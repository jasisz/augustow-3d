// SPDX-License-Identifier: GPL-3.0-or-later
// Leaves drawn on the plain facets of garden plants (the surface patterns `leaf` and `needle` of a landmark part): no other
// attribute, no other triangle and no other draw, only one small texture that every landmark shares. It is laid by the place in
// the world, so the leaves stand still while the camera moves and go on across parts and tiles; its mipmaps settle to the mean
// tone from afar. The outline is left as it is: a cut-out edge would put a discard into the material of every building and cost
// a phone its early depth test.
import * as THREE from 'three';
import {leafSeason} from './foliage.js';
import {weldMillimetres} from './landmark-elements.js';

// Values of the `masonry` attribute; the wall patterns of architecture.js have the lower ones.
export const LEAF_PATTERNS = {leaf: 6, needle: 7};
export const isLeafage = code => code >= LEAF_PATTERNS.leaf;
const TAU = 2 * Math.PI;

// The facets of a plant come in two tones, each with vertices of its own, which leaves a hard edge between them and flat
// light on it. Give the vertices at one place the mean normal, and the mean of the greens there: the tones run into each
// other and the light goes round the plant. A blossom keeps its own colour beside the leaves. `ranges` are the [first, last) vertices of the leafy pieces.
export function roundLeafage(positions, normals, colors, ranges) {
  let count = 0;
  for (const [first, last] of ranges) count += last - first;
  if (!count) return;
  const vertices = new Uint32Array(count), points = new Float32Array(3 * count);
  let at = 0;
  for (const [first, last] of ranges) for (let v = first; v < last; v++) {
    vertices[at] = v;
    for (let k = 0; k < 3; k++) points[3 * at + k] = positions[3 * v + k];
    at++;
  }
  const same = weldMillimetres(points, count), sums = new Float64Array(6 * count), greens = new Uint32Array(count);
  const isGreen = v => colors[v + 1] >= Math.max(colors[v], colors[v + 2]);
  for (let i = 0; i < count; i++) {
    const to = 6 * same[i], v = 3 * vertices[i];
    const green = isGreen(v);
    greens[same[i]] += green;
    for (let k = 0; k < 3; k++) {
      sums[to + k] += normals[v + k];
      if (green) sums[to + 3 + k] += colors[v + k];
    }
  }
  for (let i = 0; i < count; i++) {
    const from = 6 * same[i], v = 3 * vertices[i], green = isGreen(v);
    // Light sifts down through leaves: nothing green looks down, or the lower half of a hedge would go black beside its bushes.
    const up = Math.max(0, sums[from + 1]), size = Math.hypot(sums[from], up, sums[from + 2]);
    for (let k = 0; k < 3; k++) {
      if (size > 1e-6) normals[v + k] = (k === 1 ? up : sums[from + k]) / size;
      if (green) colors[v + k] = sums[from + 3 + k] / greens[same[i]];
    }
  }
}

// Two metres of foliage each way, repeated: leaves laid over each other at random, on sprays that lean and shade together. Red
// and green hold the lean of a leaf (0.5 is upright to the face), blue its tone, where 1/2 is the mean of the whole, and alpha
// how high it lies.
const SIZE = 256, METRES = 2, LEAVES = 2400;
export function leafTexels(size = SIZE, leaves = LEAVES) {
  let seed = 7429;
  const next = () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296;
  const tone = new Float32Array(size * size).fill(0.25), texels = new Uint8Array(4 * size * size).fill(128);
  // Waves whole numbers of which fit the tile, bent by one another.
  const wave = (x, y, a, b, c) => Math.sin(TAU * (a * x + b * y) / size + 1.6 * Math.sin(TAU * (b * x - a * y) / size + c));
  for (let i = 0; i < leaves; i++) {
    const x = next() * size, y = next() * size, turn = next() * Math.PI, cos = Math.cos(turn), sin = Math.sin(turn);
    const long = size * (0.021 + 0.011 * next()), wide = long * (0.42 + 0.2 * next());
    const own = (0.5 + 0.8 * next()) * (1 + 0.3 * wave(x, y, 3, 2, 0)) * (0.6 + 0.4 * i / leaves), height = Math.round(255 * i / leaves);
    const leanX = 0.7 * (next() - 0.5) + 0.2 * wave(x, y, 4, -1, 2), leanY = 0.7 * (next() - 0.5) + 0.2 * wave(x, y, 1, 4, 4);
    for (let v = Math.floor(y - long); v <= y + long; v++) for (let u = Math.floor(x - long); u <= x + long; u++) {
      const a = ((u - x) * cos + (v - y) * sin) / long, b = ((v - y) * cos - (u - x) * sin) / wide;
      if (Math.abs(b) > 1 - a * a) continue;
      const at = (v + size) % size * size + (u + size) % size;
      tone[at] = own * (Math.abs(b) < 0.1 ? 1.12 : 1 - 0.35 * Math.abs(b));
      // The two halves of a leaf fold up from its midrib.
      texels[4 * at] = 128 + 127 * (leanX + 0.35 * b * sin);
      texels[4 * at + 1] = 128 + 127 * (leanY - 0.35 * b * cos);
      texels[4 * at + 3] = height;
    }
  }
  const mean = tone.reduce((sum, value) => sum + value, 0) / tone.length;
  for (let at = 0; at < tone.length; at++) texels[4 * at + 2] = Math.min(255, 127.5 * tone[at] / mean);
  return texels;
}

let shared = null;
function leafTexture() {
  if (!shared) {
    shared = new THREE.DataTexture(leafTexels(), SIZE, SIZE);
    shared.wrapS = shared.wrapT = THREE.RepeatWrapping;
    shared.magFilter = THREE.LinearFilter;
    shared.minFilter = THREE.LinearMipmapLinearFilter;
    shared.generateMipmaps = true;
    shared.needsUpdate = true;
  }
  return shared;
}

const declaration = `
struct CityLeaves { float turned; float tint; float bare; float fresh; };
uniform CityLeaves cityLeaves;
uniform sampler2D leafMap;
// Three smooth waves between 0 and 1, bent by one another so that no period shows.
vec3 leafDrift(vec3 p) {
  return .5 + .5 * sin(p.yzx * 1.31 + p.zxy * .83 + 1.9 * sin(p * 1.73 + p.yzx * .57));
}
`;

const body = `
if (vMasonry > 5.5) {
  bool needles = vMasonry > 6.5;
  // Upright faces are papered along the wall, level ones from above. The normals here are the round ones of the whole plant and
  // would draw the leaves of a large facet out into streaks, so the face is measured on the screen. It goes one of eight ways:
  // the place in the world is a large number, and with it the least tremble of the way would shake the leaves.
  vec3 face = normalize(cross(dFdx(vViewPosition), dFdy(vViewPosition))) * mat3(viewMatrix);
  bool level = abs(face.y) > .7;
  float way = level ? 0. : (floor(atan(-face.x, face.z) * ${(8 / Math.PI).toFixed(5)} + .47) * ${(Math.PI / 8).toFixed(5)});
  vec2 along = vec2(cos(way), sin(way));
  vec3 right = vec3(along.x, 0., along.y), up = level ? vec3(0., 0., 1.) : vec3(0., 1., 0.);
  vec4 leaf = texture2D(leafMap, vec2(dot(vWallPosition, right), dot(vWallPosition, up))
    * (needles ? vec2(${(1.9 / METRES).toFixed(3)}, ${(0.75 / METRES).toFixed(3)}) : vec2(${(1 / METRES).toFixed(3)})));
  float bareHere = 0.;
  if (!needles && cityLeaves.tint + cityLeaves.bare + cityLeaves.fresh > 0.) {
    // Neighbours turn and shed at different times.
    vec3 when = leafDrift(vWallPosition / vec3(1.1, 1.9, 1.1));
    float rank = .06 + .88 * when.x;
    float green = smoothstep(-.01, .05, diffuseColor.g - max(diffuseColor.r, diffuseColor.b));
    vec3 autumn = when.y < .5 ? mix(vec3(.38, .13, .04), vec3(.55, .25, .05), 2. * when.y)
      : mix(vec3(.55, .25, .05), vec3(.30, .26, .08), 2. * when.y - 1.);
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.25, .40, .10), .6 * green * cityLeaves.fresh);
    diffuseColor.rgb = mix(diffuseColor.rgb, autumn * (.8 + .4 * when.z), cityLeaves.tint * smoothstep(-.06, .06, cityLeaves.turned - rank));
    bareHere = smoothstep(-.06, .06, cityLeaves.bare - rank);
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.107, .098, .087), .75 * bareHere);  // the twigs of foliage.js
  }
  // The blue of the mean leaf is 1/2; a little shade among the leaves stays at every distance.
  diffuseColor.rgb *= 1.84 * leaf.b * (1. - .5 * bareHere * (.5 - leaf.a));
  normal = normalize(normal + mat3(viewMatrix) * (1.7 * ((leaf.r - .5) * right + (leaf.g - .5) * up)));
}
`;

// Adds the leaves to a landmark shader that already has vWallPosition and vMasonry.
export function leafageShader(shader) {
  shader.uniforms.cityLeaves = {value: leafSeason};
  shader.uniforms.leafMap = {value: leafTexture()};
  shader.fragmentShader = shader.fragmentShader
    .replace('#include <common>', '#include <common>' + declaration)
    .replace('#include <emissivemap_fragment>', body + '#include <emissivemap_fragment>');
}
