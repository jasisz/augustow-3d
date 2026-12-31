import {Color, ShapeUtils, Vector2} from 'three';
import {sampleBaseHeight} from './base-paint.js';

export const WALL = '#b5a497';

function decodeRing(flat) {
  let x = 0, z = 0;
  const points = [];
  for (let i = 0; i < flat.length; i += 2) {
    x += flat[i];
    z += flat[i + 1];
    points.push(new Vector2(x, z));
  }
  return points;
}

// Positions are relative to the base rectangle. Keep wall bottoms in the ground, including on slopes.
// `lit` (optional, ?night=2): [[x, z, r, g, b], ...] in the same base-rectangle metres, from the night lighting
// inventory; walls of a building whose outline contains one get that wash colour (0-255) in `wash`.
// A record may name the colour of its roof (`#rrggbb`); walls keep the material's own colour. `colors` holds both, as
// shares of the material's colour space (0-255, linear), and is left out when no record names one.
// A record may also name the tile that draws the building in detail ([column, row]); `tiles` repeats it for every vertex,
// so that the whole box can go at once when that tile is drawn (createTileMask in base-layer.js).
export function buildBackdrop(records, terrain, heights, lit = null) {
  const positions = [], normals = [], indices = [], wash = lit?.length ? [] : null;
  const colors = records.some(record => record[2]) ? [] : null, wall = new Color(WALL).toArray(), tint = new Color();
  const tiles = records.length && records.every(record => record[3]) ? [] : null;
  const paint = ([r, g, b]) => colors?.push(Math.round(r * 255), Math.round(g * 255), Math.round(b * 255));
  for (const [height, packed, roofColour, tile] of records) {
    const rings = packed.map(decodeRing);
    const [exterior, ...holes] = rings;
    const colour = wash ? litColour(exterior, lit) : null;
    if (ShapeUtils.isClockWise(exterior)) exterior.reverse();
    for (const hole of holes) if (!ShapeUtils.isClockWise(hole)) hole.reverse();
    const faces = ShapeUtils.triangulateShape(exterior, holes);
    if (!faces.length) continue;
    const points = rings.flat();
    const floors = points.map(({x, y}) => sampleBaseHeight(terrain, heights, x, y) ?? 0);
    const top = floors.reduce((sum, level) => sum + level, 0) / floors.length + height;
    const roof = positions.length / 3, cover = roofColour ? tint.set(roofColour).toArray() : wall;
    for (const point of points) {
      paint(cover);
      positions.push(point.x, top, point.y);
      normals.push(0, 127, 0);
      wash?.push(0, 0, 0);
    }
    for (const [a, b, c] of faces) indices.push(roof + c, roof + b, roof + a);
    let index = 0;
    for (const ring of rings) {
      for (let i = 0; i < ring.length; i++) {
        const a = ring[i], b = ring[(i + 1) % ring.length];
        const ya = Math.min(top - 1, floors[index + i] - 1);
        const yb = Math.min(top - 1, floors[index + (i + 1) % ring.length] - 1);
        const first = positions.length / 3;
        const dx = b.x - a.x, dz = b.y - a.y;
        const length = Math.hypot(dx, dz);
        if (!length) continue;
        const nx = Math.round(dz / length * 127), nz = Math.round(-dx / length * 127);
        positions.push(a.x, top, a.y, b.x, yb, b.y, a.x, ya, a.y, b.x, top, b.y);
        normals.push(nx, 0, nz, nx, 0, nz, nx, 0, nz, nx, 0, nz);
        if (wash) for (let k = 0; k < 4; k++) wash.push(...(colour ?? [0, 0, 0]));
        for (let k = 0; k < 4; k++) paint(wall);
        indices.push(first, first + 1, first + 2, first, first + 3, first + 1);
      }
      index += ring.length;
    }
    if (tiles) while (tiles.length < positions.length / 3 * 2) tiles.push(tile[0], tile[1]);
  }
  const out = {positions: new Float32Array(positions), normals: new Int8Array(normals), indices: new Uint32Array(indices)};
  if (wash) out.wash = new Uint8Array(wash);
  if (colors) out.colors = new Uint8Array(colors);
  if (tiles) out.tiles = new Int16Array(tiles);
  return out;
}

function litColour(ring, lit) {
  let x0 = Infinity, z0 = Infinity, x1 = -Infinity, z1 = -Infinity;
  for (const {x, y} of ring) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, y); z1 = Math.max(z1, y); }
  for (const [x, z, r, g, b] of lit) {
    if (x < x0 || x > x1 || z < z0 || z > z1) continue;
    let inside = false;
    for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
      const a = ring[i], c = ring[j];
      if ((a.y > z) !== (c.y > z) && x < (c.x - a.x) * (z - a.y) / (c.y - a.y) + a.x) inside = !inside;
    }
    if (inside) return [r, g, b];
  }
  return null;
}
