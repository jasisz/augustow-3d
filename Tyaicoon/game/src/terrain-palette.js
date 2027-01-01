import * as THREE from 'three';
import {roadColours} from './road-surface.js';

// Display estimates for dry summer daylight, in sRGB. Shared by terrain and street meshes.
export const surface = {
  ...roadColours,
  unknown: '#939892', parking: '#686d70',
  hardstanding: '#9b9d9a', setts: '#77777a', paving: '#abb0af', plaza: '#c4c3bf',
  plazaBorder: '#8f9191', graniteInlay: '#b3948b', lightSetts: '#a5a4a3',
  kerb: '#a2a4a2', platform: '#a5a8a6', transit: '#5d595a', marking: '#e5e5dd',
  cycle: '#985e53', cyclePavers: '#a57166', water: '#688b8c',
  rubber: '#996c62', drySoil: '#b5a98e', meadow: '#8c996c', woodland: '#566d54', scrub: '#6b805c',
  turf: '#628771', rail: '#807d78', railHead: '#575e61', bridge: '#b7bab8',
  timber: '#b88d61', markingYellow: '#d9b443', markingDark: '#2a2c2f',
};

// Reeds (reeds.js) and the bed under them: in full growth, and as the straw of last year.
export const reedColours = {green: '#788759', straw: '#a39c82'};

// A 1.5 m tile. The counts distinguish small granite setts from walking slabs.
// A neutral grain modulates albedo; the surface swatch supplies the main colour.
const courses = {stone: [8, 10], lightSetts: [8, 10], pavement: [3, 5], cyclePavers: [3, 5], platform: [3, 5]};
const roadBlocks = {
  roadSetts: {joint: 0.0055, contrast: 68, variation: 31, grain: 16, warmth: 9},
  roadPavers: {joint: 0.004, contrast: 46, variation: 17, grain: 9, warmth: 4},
  cobbles: {joint: 0.007, contrast: 78, variation: 44, grain: 24, warmth: 9},
};

// Four staggered rows in a 3 m repeat. Each outer arc cuts off the next fan,
// so the joints follow concentric courses without a straight tile boundary.
function fanStone(u, v) {
  let band = Math.floor(v * 4);
  let center = Math.round(2 * u - 0.5 * band);
  let x = 2 * u - 0.5 * band - center;
  let y = 2 * v - 0.5 * band + 0.5;
  const radius = Math.SQRT1_2;
  const boundary = Math.sqrt(x * x + y * y) - radius;
  if (boundary > 0) {
    if (x < 0) center--;
    x += x < 0 ? 0.5 : -0.5;
    y -= 0.5;
    band++;
  }
  const fan = 2 * (band % 4) + (center & 1);
  const pitch = radius / 8;
  const radial = (radius - Math.sqrt(x * x + y * y)) / pitch, row = Math.floor(radial);
  // Use the middle radius of each course to keep the stone widths similar.
  const angular = Math.atan2(x, y) * (7.5 - row) + (row % 2) * 0.5;
  const col = Math.floor(angular);
  const joint = pitch * Math.min(radial - row, 1 + row - radial, angular - col, 1 + col - angular);
  return [row + fan * 8, col, Math.min(joint, Math.abs(boundary))];
}

function roadBlock(kind, u, v) {
  if (kind === 'roadSetts') return fanStone(u, v);
  const rough = kind === 'cobbles';
  const cols = 8, rows = rough ? 10 : 16;
  // Distort the rough courses periodically so the sides still meet on repeat.
  const y = v * rows + (rough ? 0.05 * Math.sin(u * 6 * Math.PI + Math.cos(v * 12 * Math.PI)) : 0);
  const row = Math.floor(y);
  const x = u * cols + (row & 1) * 0.5 + (rough ? 0.09 * Math.sin(v * 8 * Math.PI + Math.cos(u * 10 * Math.PI)) : 0);
  const col = Math.floor(x);
  const dx = Math.min(x - col, 1 + col - x) / cols, dy = Math.min(y - row, 1 + row - y) / rows;
  // Round the corners of worn stones.
  const joint = rough && dx < 0.018 && dy < 0.018
    ? Math.max(0, 0.018 - Math.hypot(0.018 - dx, 0.018 - dy)) : Math.min(dx, dy);
  return [(row + rows) % rows, (col + cols) % cols, joint];
}

export function surfaceGrain(kind, size = 192) {
  const pattern = courses[kind];
  const blocks = roadBlocks[kind];
  const pixels = new Uint8Array(size * size * 4);
  let seed = 134803;
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
      const noise = seed / 4294967296;
      let value = 249 + (noise - 0.5) * 11;
      let warmth = 0;
      if (kind === 'timber') {
        // Eight transverse boards in each repeat. A dark joint and grain along each board.
        const row = Math.floor(y * 8 / size);
        const grain = Math.sin(2 * Math.PI * (y * 41 / size + .22 * Math.sin(x * 2 * Math.PI / size + row)));
        value = 232 + Math.sin(row * 7.5) * 11 + grain * 6 + (noise - .5) * 14;
        if ((y * 8) % size < 8) value -= 78;
      } else if (blocks) {
        const [row, col, joint] = roadBlock(kind, (x + 0.5) / size, (y + 0.5) / size);
        const n = Math.sin((col + 7) * 83.3 + row * 17.7) * 421.9;
        const shade = n - Math.floor(n) - 0.5;
        const edge = Math.max(0, 1 - joint / blocks.joint);
        value = 237 + shade * blocks.variation + (noise - 0.5) * blocks.grain - edge * blocks.contrast;
        warmth = shade * blocks.warmth;
      } else if (pattern) {
        const [cols, rows] = pattern;
        const cy = y / size * rows, row = Math.floor(cy);
        const cx = x / size * cols + (row % 2) * 0.5, col = Math.floor(cx) % cols;
        const stone = kind === 'stone' || kind === 'lightSetts';
        const n = Math.sin((col + 7) * 83.3 + row * 17.7) * 421.9;
        const variation = n - Math.floor(n);
        const u = cx % 1, v = cy % 1;
        const joint = Math.min(Math.min(u, 1-u) / cols, Math.min(v, 1-v) / rows);
        const edge = Math.max(0, 1 - joint / (stone ? 0.0035 : 0.0025));
        value = 236 + (variation - 0.5) * (stone ? 27 : 10) +
          (noise - 0.5) * (stone ? 13 : 7) - edge * (stone ? 32 : 21);
        if (stone) warmth = (variation - 0.5) * 9;
      }
      const i = (y * size + x) * 4;
      pixels[i] = Math.min(255, value + warmth);
      pixels[i + 1] = Math.min(255, value);
      pixels[i + 2] = Math.min(255, value - warmth);
      pixels[i + 3] = 255;
    }
  }
  return pixels;
}

const surfaceTextures = new Map();
export function streetTexture(kind) {
  if (surfaceTextures.has(kind)) return surfaceTextures.get(kind);
  const size = kind === 'roadSetts' ? 384 : 192;
  const map = new THREE.DataTexture(surfaceGrain(kind, size), size, size);
  map.repeat.setScalar(192 / size);
  map.generateMipmaps = true;
  map.minFilter = THREE.LinearMipmapLinearFilter;
  map.magFilter = THREE.LinearFilter;
  map.needsUpdate = true;
  map.wrapS = map.wrapT = THREE.RepeatWrapping;
  map.colorSpace = THREE.SRGBColorSpace;
  map.anisotropy = 4;
  surfaceTextures.set(kind, map);
  return map;
}
