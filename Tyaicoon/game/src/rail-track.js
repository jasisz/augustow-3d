// SPDX-License-Identifier: GPL-3.0-or-later
// Railway tracks whose levels harness/rail_track.py laid on the ground (docs/SCENES.md). The bed is one textured strip
// with its sleepers painted on it, so a kilometre of track costs a few hundred triangles; only the rails are solid.
import * as THREE from 'three';
import {alignment, beam, post, quad, railing} from './water-structures.js';

const BED = {top: 1.5, foot: 2.3, drop: .5, below: .16}; // half widths and depths in metres under the rail head
const RAIL = .035, REPEAT = 2.4; // half width of a rail head; four sleepers in one repeat of the texture
export const TRACK_KINDS = {trackWood: '#ffffff', trackConcrete: '#ffffff', trackTimber: '#5f5348', platformPaving: '#b4b3ad', platformGravel: '#b3a68d'};
export const TEXTURED_TRACK_KINDS = Object.keys(TRACK_KINDS).filter(kind => kind !== 'trackTimber');
const bedKind = track => track.sleepers === 'concrete' ? 'trackConcrete' : 'trackWood';

export function trackKinds(features) {
  const kinds = new Set();
  for (const {properties: p} of features) {
    if (!p.track) continue;
    if (p.kind === 'platform') kinds.add(platformKind(p));
    else if (p.track.sleepers) kinds.add(bedKind(p.track));
  }
  if (features.some(f => f.properties.track?.abutments_m)) kinds.add('trackTimber');
  return [...kinds].sort();
}
const platformKind = p => ['gravel', 'fine_gravel', 'compacted', 'ground', 'unpaved', 'dirt', 'sand'].includes(p.surface) ? 'platformGravel' : 'platformPaving';

// Stations are the vertices themselves: the harness already thinned them to what the eye can see.
function rows(feature, project, datum) {
  const line = alignment(feature.geometry.coordinates, project);
  if (!line) return null;
  const {top} = feature.properties.track;
  const levels = line.distances.length === top.length ? top : line.distances.map((_, i) => top[Math.min(i, top.length - 1)]);
  return line.distances.map((s, i) => ({s, at: line.at(s), y: levels[i] - datum}));
}
const point = ({at: [x, z, nx, nz], y}, side, depth = 0) => [x + nx * side, y - depth, z + nz * side];

export function addTrack(feature, batches, uvs, {project, elevation, datum, dropBelow}) {
  const {track, gauge_mm: gauge} = feature.properties;
  if (feature.geometry.type === 'Point') {
    if (dropBelow < .2) addPost(track, project(feature.geometry.coordinates), elevation, batches);
    return;
  }
  const line = rows(feature, project, datum);
  if (!line) return;
  if (track.abutments_m) {
    addSpan(line, track, elevation, batches, dropBelow);
  } else if (dropBelow >= .5) {
    for (let i = 1; i < line.length; i++) strip(batches.rail, line[i - 1], line[i], -BED.top, BED.top, BED.below, BED.below);
  } else {
    const kind = bedKind(track), bed = batches[kind], uv = uvs[kind];
    const lift = (track.rank ?? 0) * .01, end = line.at(-1).s;
    const turns = Math.max(1, Math.round(end / REPEAT)) / end; // whole repeats, so the next piece goes on evenly
    const across = [[-BED.foot, BED.drop], [-BED.top, BED.below + lift], [BED.top, BED.below + lift], [BED.foot, BED.drop]];
    for (let i = 1; i < line.length; i++) {
      const a = line[i - 1], b = line[i];
      for (let k = 1; k < across.length; k++) {
        const [u, du] = across[k - 1], [v, dv] = across[k];
        strip(bed, a, b, u, v, du, dv);
        const t = [a.s * turns, b.s * turns], x = [u, v].map(w => (w + BED.foot) / (2 * BED.foot));
        uv.push(x[0], t[0], x[1], t[0], x[0], t[1], x[1], t[0], x[1], t[1], x[0], t[1]);
      }
    }
  }
  if (dropBelow < .5) {
    for (const sign of [-1, 1]) {
      const middle = sign * (gauge / 2000 + RAIL), foot = BED.below;
      for (let i = 1; i < line.length; i++) {
        const a = line[i - 1], b = line[i];
        strip(batches.railHead, a, b, middle - RAIL, middle + RAIL, 0, 0);
        strip(batches.railHead, a, b, middle - RAIL - .02, middle - RAIL, foot, 0);
        strip(batches.railHead, a, b, middle + RAIL, middle + RAIL + .02, 0, foot);
      }
    }
  }
  if (track.stops && dropBelow < .2) {
    for (const [end, next, flag] of [[line[0], line[1], track.stops[0]], [line.at(-1), line.at(-2), track.stops[1]]]) {
      if (flag) addBufferStop(end, next, batches);
    }
  }
}

function strip(out, a, b, left, right, dl, dr) {
  quad(out, point(a, left, dl), point(a, right, dr), point(b, left, dl), point(b, right, dr));
}

// A plate girder span with open sleepers between two walls. Nothing but its place and length is mapped.
function addSpan(line, track, elevation, batches, dropBelow) {
  const a = line[0], b = line.at(-1), length = b.s - a.s;
  const on = (s, side, depth) => {
    const t = s / length, mix = k => a.at[k] + (b.at[k] - a.at[k]) * t;
    return [mix(0) + a.at[2] * side, a.y + (b.y - a.y) * t - depth, mix(1) + a.at[3] * side];
  };
  const steel = batches.railing, timber = batches.trackTimber, stone = batches.bridge;
  for (const side of [-.9, .9]) beam(steel, on(-.4, side, .36), on(length + .4, side, .36), .34, .85);
  if (dropBelow < .5) {
    const n = Math.round(length / .6);
    for (let i = 0; i <= n; i++) beam(timber, on(length * i / n, -1.3, BED.below), on(length * i / n, 1.3, BED.below), .25, .2);
    for (const side of [-1.95, 1.95]) {
      beam(timber, on(0, side * .86, .3), on(length, side * .86, .3), .62, .06);
      const posts = Math.max(2, Math.ceil(length / 2));
      railing(steel, Array.from({length: posts + 1}, (_, i) => on(length * i / posts, side, .3)), 1.05);
    }
  } else strip(batches.rail, a, b, -BED.top, BED.top, BED.below, BED.below);
  for (const [s, out, wall] of [[0, -1, track.abutments_m[0]], [length, 1, track.abutments_m[1]]]) {
    const near = on(s, 0, .48), far = on(s + out * wall, 0, .48);
    const low = Math.min(elevation(near[0], near[2]), elevation(far[0], far[2]));
    beam(stone, near, far, 4.9, Math.max(1, near[1] - low + .8));
  }
}

function addBufferStop(end, next, batches) {
  const d = [next.at[0] - end.at[0], next.at[1] - end.at[1]], n = Math.hypot(...d);
  const back = {...end, at: [end.at[0] + d[0] / n * .5, end.at[1] + d[1] / n * .5, end.at[2], end.at[3]]};
  for (const side of [-.75, .75]) {
    const head = point(back, side, -1.05);
    post(batches.pile, head, head[1] - 1.5, .26);
    beam(batches.pile, point(end, side, -.75), point(back, side, .15), .2, .2);
  }
  beam(batches.pile, point(back, -1.25, -1.1), point(back, 1.25, -1.1), .3, .34);
}

// A light signal on its mast, or the raised barrier of a level crossing with its lamp.
function addPost(track, [x, z], elevation, batches) {
  const ground = elevation(x, z), [fx, fz] = track.facing, side = [-fz, fx];
  const at = (right, up, ahead = 0) => [x + side[0] * right + fx * ahead, ground + up, z + side[1] * right + fz * ahead];
  const white = batches.bridge, dark = batches.railing;
  if (track.post === 'signal') {
    const head = track.low ? .9 : 5.6;
    post(dark, at(0, head), ground - .3, track.low ? .12 : .16);
    beam(dark, at(-.2, head + (track.low ? .45 : 1.3), .08), at(.2, head + (track.low ? .45 : 1.3), .08), .22, track.low ? .5 : 1.4);
    return;
  }
  post(dark, at(0, 1.1), ground - .3, .42);
  for (let i = 0; i < 6; i++) post(i % 2 ? batches.trackRed : white, at(-.12, 1.1 + (i + 1) * .9), ground + 1.1 + i * .9, .11);
  post(white, at(.55, 2.7), ground - .3, .1);
  beam(dark, at(.25, 2.75, .05), at(.85, 2.75, .05), .1, .3);
}

// The slab of a platform with its edge down to the bed. Heights come with the outline.
export function addRailPlatform(feature, batches, uvs, {project, elevation, datum, dropBelow}) {
  const {properties: p, geometry} = feature, kind = platformKind(p), out = batches[kind], uv = uvs[kind];
  const rings = geometry.coordinates.map((ring, r) => ring.slice(0, -1).map((c, i) => {
    const [x, z] = project(c);
    return [x, p.track.top[r][i] - datum, z];
  }));
  const contour = rings.map(ring => ring.map(([x, , z]) => new THREE.Vector2(x, z)));
  const all = rings.flat();
  for (const tri of THREE.ShapeUtils.triangulateShape(contour[0], contour.slice(1))) {
    const [a, b, c] = tri.map(i => all[i]);
    const up = (b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2]) > 0;
    for (const q of up ? [a, b, c] : [a, c, b]) { out.push(...q); uv.push(q[0] / 1.5, q[2] / 1.5); }
  }
  if (dropBelow >= .5) return;
  for (const ring of rings) for (const [i, a] of ring.entries()) {
    const b = ring[(i + 1) % ring.length], foot = ([x, y, z]) => [x, Math.min(y - .2, elevation(x, z) - .15), z];
    quad(batches.bridge, a, b, foot(a), foot(b));
  }
}

// One repeat of the bed: 4.6 m across, four sleepers of 2.6 m along. Crushed stone is a noise of greys.
function bedPixels(kind, size) {
  const pixels = new Uint8Array(size * size * 4), concrete = kind === 'trackConcrete';
  let seed = 7919;
  const next = () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296;
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    const u = Math.abs((x + .5) / size - .5) * 4.6, v = ((y + .5) / size * REPEAT) % .6;
    const noise = next() - .5, stone = next();
    let rgb = [134, 128, 119].map(c => c + noise * 46 - (stone < .16 ? 34 : 0));
    if (u < .9 && u > .6) rgb = rgb.map((c, k) => c - [6, 12, 17][k]); // rust beside the rails
    if (u < 1.3 && v > .17 && v < (concrete ? .45 : .43)) {
      const grain = concrete ? noise * 10 : noise * 12 + 7 * Math.sin(v * 190 + Math.sin(x * .5));
      const edge = v < .19 ? -16 : 0;
      rgb = (concrete ? [160, 156, 147] : [88, 74, 62]).map(c => c + grain + edge);
      if (concrete && u < .3) rgb = rgb.map(c => c - 12); // the waisted middle lies deeper in the stone
    }
    const i = (y * size + x) * 4;
    for (let k = 0; k < 3; k++) pixels[i + k] = Math.max(0, Math.min(255, rgb[k]));
    pixels[i + 3] = 255;
  }
  return pixels;
}

const textures = new Map();
export function trackTexture(kind) {
  if (!textures.has(kind)) {
    const size = 128, map = new THREE.DataTexture(bedPixels(kind, size), size, size);
    map.generateMipmaps = true;
    map.minFilter = THREE.LinearMipmapLinearFilter;
    map.magFilter = THREE.LinearFilter;
    map.wrapS = map.wrapT = THREE.RepeatWrapping;
    map.colorSpace = THREE.SRGBColorSpace;
    map.anisotropy = 8;
    map.needsUpdate = true;
    textures.set(kind, map);
  }
  return textures.get(kind);
}
