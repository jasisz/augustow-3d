// SPDX-License-Identifier: GPL-3.0-or-later
// Outlines of ground parcels, from a JSON tile (GeoJSON coordinates) or a binary one (flat arrays, tile-binary.js), and
// the pieces a parcel is cut into for its tiles (harness/parcel_trim.py). No three.js here.
import {DEGREE_UNITS} from './tile-binary.js';

// One callback per polygon: `ring(visit)` calls visit(lon, lat, index) for each position of each ring and `close()` after
// each ring.
export function eachPolygon(geometry, polygon) {
  if (!geometry.flat) {
    for (const rings of geometry.type === 'MultiPolygon' ? geometry.coordinates : [geometry.coordinates]) {
      polygon((visit, close) => {
        for (const ring of rings) { ring.forEach(([lon, lat], index) => visit(lon, lat, index)); close(); }
      });
    }
    return;
  }
  const {flat, ends, rings} = geometry;
  let ring = 0;
  for (const last of rings) {
    const first = ring;
    polygon((visit, close) => {
      for (let r = first; r < last; r++) {
        const start = r ? ends[r - 1] : 0;
        for (let i = start; i < ends[r]; i++) visit(flat[2 * i] / DEGREE_UNITS, flat[2 * i + 1] / DEGREE_UNITS, i - start);
        close();
      }
    });
    ring = last;
  }
}

// Whether a position lies in the parcel, by the even-odd rule in each polygon (hydrography.js pointInRings).
export function pointInParcel(x, y, geometry) {
  let found = false;
  eachPolygon(geometry, each => {
    let inside = false, bx = 0, by = 0, fx = 0, fy = 0, any = false;
    const edge = (ax, ay, cx, cy) => { if (ay > y !== cy > y && x < (cx - ax) * (y - ay) / (cy - ay) + ax) inside = !inside; };
    each((lon, lat, index) => {
      if (index === 0) { fx = lon; fy = lat; any = true; } else edge(lon, lat, bx, by);
      bx = lon; by = lat;
    }, () => { if (any) edge(fx, fy, bx, by); any = false; });
    if (inside) found = true;
  });
  return found;
}

// Two pieces of one parcel (`kept`: per ring [vertices of the whole ring, indices of those here], null for a whole ring) as
// one: every vertex either of them has. Exact inside the window of both, which is what a parent tile needs of its leaves.
export function joinParcels(a, b) {
  if (!a.kept || !b.kept) return a.kept ? b : a;
  if (a.kept.every((ring, r) => !ring || (b.kept[r] && within(b.kept[r][1], ring[1])))) return a;
  const A = flatParcel(a.geometry), B = flatParcel(b.geometry), kept = [], flat = [], ends = [];
  for (let r = 0; r < a.kept.length; r++) {
    const ka = a.kept[r], kb = b.kept[r], sa = r ? A.ends[r - 1] : 0, sb = r ? B.ends[r - 1] : 0;
    if (!ka || !kb) {
      const [from, start] = ka ? [B, sb] : [A, sa];
      for (let i = 2 * start; i < 2 * from.ends[r]; i++) flat.push(from.flat[i]);
      kept.push(null);
    } else {
      const here = [], first = flat.length;
      for (let i = 0, j = 0; i < ka[1].length || j < kb[1].length;) {
        const vi = ka[1][i] ?? Infinity, vj = kb[1][j] ?? Infinity;
        const [from, k] = vi <= vj ? [A, sa + i] : [B, sb + j];
        here.push(Math.min(vi, vj));
        flat.push(from.flat[2 * k], from.flat[2 * k + 1]);
        if (vi <= vj) i++;
        if (vj <= vi) j++;
      }
      flat.push(flat[first], flat[first + 1]);
      kept.push(here.length === ka[0] ? null : [ka[0], here]);
    }
    ends.push(flat.length / 2);
  }
  const {kept: _, ...parcel} = a;
  parcel.geometry = {type: a.geometry.type, flat: Int32Array.from(flat), ends: Int32Array.from(ends), rings: A.rings};
  if (kept.some(Boolean)) parcel.kept = kept;
  return parcel;
}

// Whether every number of one ascending list is in the other.
function within(few, many) {
  let i = 0;
  for (let k = 0; k < many.length && i < few.length; k++) if (many[k] === few[i]) i++;
  return i === few.length;
}

function flatParcel(geometry) {
  if (geometry.flat) return geometry;
  const flat = [], ends = [], rings = [];
  for (const polygon of geometry.type === 'MultiPolygon' ? geometry.coordinates : [geometry.coordinates]) {
    for (const ring of polygon) {
      for (const [lon, lat] of ring) flat.push(Math.round(lon * DEGREE_UNITS), Math.round(lat * DEGREE_UNITS));
      ends.push(flat.length / 2);
    }
    rings.push(ends.length);
  }
  return {flat, ends, rings};
}
