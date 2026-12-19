// SPDX-License-Identifier: GPL-3.0-or-later
// The season of the view follows the city's calendar: today's date, or the day of ?date=. Summer is the city as built.
// It is a matter of light and colour only, so every tile serves all four:
// - snow is added to three.js's own lighting chunk, after a material has settled its normal, so walls, roofs, fences,
//   crowns and their distant versions all take it; carriageways are cleared and lakes freeze. Broadleaved trees are bare.
// - autumn and spring repaint the leaves, tree by tree, and tint the grass.
import * as THREE from 'three';

export const SEASONS = ['spring', 'summer', 'autumn', 'winter'];
// By what the streets look like in the north-east of Poland rather than by the equinox: snow from December to mid March.
export function seasonOf(date) {
  const day = String(date).slice(5, 10);
  return day >= '12-01' || day < '03-15' ? 'winter' : day < '06-01' ? 'spring' : day < '09-15' ? 'summer' : 'autumn';
}
// A typical day of each season in the year of `date`, for the switch.
const DAYS = {spring: '05-08', summer: '07-18', autumn: '10-14', winter: '01-20'};
export const seasonDay = (name, date) => `${date.slice(0, 4)}-${DAYS[name]}`;
// The day the city clock will open at (start-time.js startInstant), as far as the address alone can tell. Null for the
// scene's own day, which a fixed hour without a date falls on: pictures and measurements stay in the built summer.
export function shownDay({search, now = Date.now()}) {
  const params = new URLSearchParams(search), date = params.get('date');
  if (/^\d{4}-\d{2}-\d{2}$/.test(date ?? '')) return date;
  if (params.get('time') || params.get('shots') === '1' || params.get('bench') === '1' || params.get('season') === 'summer') return null;
  const today = new Date(now);
  return `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, '0')}-${String(today.getDate()).padStart(2, '0')}`;
}
export const openedDay = typeof document === 'undefined' ? null : shownDay({search: location.search});  // workers draw no season
export const season = openedDay ? seasonOf(openedDay) : 'summer';
export const winter = season === 'winter';

// Leaf colours (sRGB) that a tree of each form may take.
const LEAVES = {
  autumn: {
    lime: ['#c9a63c', '#d6b64a', '#a99a45', '#b98a35'], broadleaf: ['#b8743a', '#c48a3c', '#a5573a', '#c99f45', '#8f8a48', '#b99a48', '#7f8449'],
    birch: ['#d9b843', '#e0c65a', '#c9a73f'], columnar: ['#cdb045', '#b89a3e', '#9d9447'],
  },
  spring: {
    lime: ['#8fb05a', '#9abb62'], broadleaf: ['#8aa957', '#7d9f53', '#97b566'],
    birch: ['#a3c26c', '#afca78'], columnar: ['#8fae58', '#86a556'],
  },
};
// Fruit trees in blossom: what stands in a garden and is not tall.
const BLOSSOM = ['#e9d8da', '#f0e9e4', '#e3c9cf'], ORCHARD_M = 8, TWIGS = new THREE.Color('#5c5853');
// Repaint one packed cell of trees (vegetation.js) where it arrives. The choice follows the tree's place, so it is the
// same on every visit; the light and dark of the summer leaf stay.
export function paintLeaves(cell, formNames) {
  const palette = LEAVES[season];
  if (cell.season || !palette && !winter) return cell;
  cell.season = season;
  const colour = new THREE.Color();
  if (winter) {                                        // bare crowns are drawn in the bark's colour; by far too warm for twigs
    for (let i = 0; i < cell.n; i++) colour.fromArray(cell.bark, i * 3).lerp(TWIGS, 0.75).toArray(cell.bark, i * 3);
    return cell;
  }
  for (let i = 0; i < cell.n; i++) {
    let tones = palette[formNames[cell.forms[i]]];
    if (!tones) continue;
    const x = cell.matrix[i * 16 + 12], z = cell.matrix[i * 16 + 14];
    const luck = Math.abs(Math.sin(x * 12.9898 + z * 78.233) * 43758.5453) % 1;
    if (season === 'spring' && cell.matrix[i * 16 + 5] < ORCHARD_M && (luck * 31) % 1 < 0.45) tones = BLOSSOM;
    const shade = 0.88 + 0.24 * ((luck * 97) % 1);
    colour.set(tones[Math.floor(luck * tones.length)]).multiplyScalar(shade).toArray(cell.leaf, i * 3);
  }
  return cell;
}

// A cleared surface (carriageways, tracks) is marked by a roughness over one: the lighting reads it as one anyway,
// and unlike a define it survives Material.clone().
export const CLEARED = 2;
const clearedKinds = new Set(['asphalt', 'marking', 'transit', 'roadSetts', 'roadPavers', 'cobbles', 'cycle', 'cyclePavers', 'wire', 'stopSign']);
export function freeze(material) {
  if (winter) material.roughness = FROZEN;
  return material;
}
export function clearSnow(kind, material) {
  if (winter && clearedKinds.has(kind) && material.isMeshStandardMaterial) material.roughness = CLEARED;
  return material;
}

// Broadleaved trees stand bare: their crown is the branches alone, with finer twigs than a dead tree's.
export const bareInWinter = form => winter && form !== 'conifer';
export const FROZEN = 3;  // the same trick for lakes and rivers: a sheet of ice with a little snow on it

// Grass seen from above: level, and greener than it is red or blue.
const GRASS = {autumn: 'vec3(1.34, 1.02, 0.80)', spring: 'vec3(0.93, 1.13, 0.80)'};
export function dressTheSeason() {
  if (GRASS[season] && !THREE.ShaderChunk.lights_physical_fragment.includes('seasonUp')) {
    THREE.ShaderChunk.lights_physical_fragment = `
      float seasonUp = dot(normal, normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz));
      float grassy = smoothstep(0.0, 0.05, diffuseColor.g - max(diffuseColor.r, diffuseColor.b)) * smoothstep(0.90, 0.97, seasonUp);
      diffuseColor.rgb *= mix(vec3(1.0), ${GRASS[season]}, grassy);
    ` + THREE.ShaderChunk.lights_physical_fragment;
  }
  if (!winter || THREE.ShaderChunk.lights_physical_fragment.includes('snowUp')) return;
  THREE.ShaderChunk.lights_physical_fragment = `
    float snowUp = dot(normal, normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz));
    bool frozen = roughness > 2.5;
    float snow = frozen ? 0.9 : roughness > 1.5 ? 0.0 : 0.94 * smoothstep(0.28, 0.62, snowUp);
    diffuseColor.rgb = mix(diffuseColor.rgb, frozen ? vec3(0.47, 0.56, 0.63) : vec3(0.79, 0.83, 0.89), snow);
    metalnessFactor *= 1.0 - snow;
    roughnessFactor = mix(min(roughnessFactor, 1.0), 0.95, snow);
  ` + THREE.ShaderChunk.lights_physical_fragment;
}
