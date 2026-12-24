import * as THREE from 'three';
import {mergeCoplanarCells} from './fabric-roofs.js';

// A roof of several simple parts (feature property `roof_parts`, docs/SCENES.md). Each row is a rectangle in the footprint
// plane with one form on it: [form, east, north, length, width, turn, eave, ridge, peak, other, run]. The building's roof is the
// highest part at every point, cut to the footprint, so a wing's ridge that reaches into the main slope meets it in a valley.
// harness/roof_parts.py is the same surface for the harness: keep the two alike.
export const ROOF_PART_FORMS = ['flat', 'shed', 'gabled', 'gambrel', 'hipped', 'half-hipped', 'around'];
export const MOST_ROOF_PARTS = 8;

export function validRoofParts(rows) {
  if (!Array.isArray(rows) || !rows.length || rows.length > MOST_ROOF_PARTS) return false;
  return rows.every(row => {
    if (!Array.isArray(row) || row.length < 8 || row.length > 11 || !ROOF_PART_FORMS.includes(row[0])) return false;
    if (!row.slice(1).every(Number.isFinite)) return false;
    const [form, , , length, width, , eave, ridge, peak = 0, other = eave, run = 0] = row;
    return length > 0 && width > 0 && eave > 0 && ridge >= eave && other > 0 && other <= ridge && Math.abs(peak) < 1 && run >= 0
      && (form !== 'around' || rows.length === 1 && run > 0) && (!form.endsWith('hipped') || run > 0);
  });
}

const minus = (p, q) => ({gx: p.gx - q.gx, gy: p.gy - q.gy, c: p.c - q.c});
const at = (plane, p) => plane.gx * p.x + plane.gy * p.y + plane.c;

// The part of a convex polygon where a plane is at least `limit`.
function above(poly, plane, limit = 0) {
  const result = [];
  for (let i = 0; i < poly.length; i++) {
    const a = poly[(i + poly.length - 1) % poly.length], b = poly[i];
    const da = at(plane, a) - limit, db = at(plane, b) - limit;
    if ((da < 0) !== (db < 0)) result.push(a.clone().lerp(b, da / (da - db)));
    if (db >= 0) result.push(b);
  }
  return result.length >= 3 && Math.abs(THREE.ShapeUtils.area(result)) > 1e-7 ? result : null;
}
const negative = plane => ({gx: -plane.gx, gy: -plane.gy, c: -plane.c});

// The lines along the sides of a counter-clockwise convex polygon, positive inside.
function sidesOf(poly) {
  // A corner that was cut twice leaves a side without length, which has no direction.
  const corners = poly.filter((p, i) => p.distanceToSquared(poly[(i + 1) % poly.length]) > 1e-10);
  return corners.map((a, i) => {
    const b = corners[(i + 1) % corners.length], l = a.distanceTo(b), gx = -(b.y - a.y) / l, gy = (b.x - a.x) / l;
    return {gx, gy, c: -(gx * a.x + gy * a.y)};
  });
}

// Convex pieces of `poly` outside the region where every plane of `lines` is positive.
function outside(poly, lines) {
  const out = [];
  let rest = poly;
  for (const line of lines) {
    const cut = above(rest, negative(line));
    if (cut) out.push(cut);
    rest = above(rest, line);
    if (!rest) return out;
  }
  return out;
}

// The rectangle and the planes of one part: its roof is the lowest of the planes.
function partOf([form, east, north, length, width, turn, eave, ridge, peak = 0, other = eave, run = 0], origin) {
  const t = turn * Math.PI / 180, cos = Math.cos(t), sin = Math.sin(t), x = origin.x + east, y = origin.y + north;
  const L = length / 2, W = width / 2, rise = ridge - eave;
  // height = eave + k * along + m * across + n, along and across in metres from the middle of the part
  const plane = (k, m, n) => ({gx: k * cos - m * sin, gy: k * sin + m * cos, c: n - (k * cos - m * sin) * x - (k * sin + m * cos) * y});
  const corner = (a, b) => new THREE.Vector2(x + a * cos - b * sin, y + a * sin + b * cos);
  const rect = [corner(-L, -W), corner(L, -W), corner(L, W), corner(-L, W)];
  const planes = [];
  if (form === 'flat') planes.push(plane(0, 0, eave));
  else if (form === 'shed') planes.push(plane(0, rise / width, eave + rise / 2));
  else if (form === 'gambrel') {
    for (const s of [1, -1]) {
      planes.push(plane(0, s * rise * .72 / (.34 * W), eave + rise * .72 / .34));
      planes.push(plane(0, s * rise * .28 / (.66 * W), eave + rise));
    }
  } else {
    const left = rise / (W * (1 + peak)), right = (ridge - other) / (W * (1 - peak));
    planes.push(plane(0, left, eave + left * W), plane(0, -right, other + right * W));
    if (form !== 'gabled') {
      const lift = form === 'hipped' ? 0 : .5, slope = rise * (1 - lift) / run;
      for (const s of [1, -1]) planes.push(plane(s * slope, 0, eave + rise * lift + slope * L));
    }
  }
  return {rect, planes, lines: sidesOf(rect), eave: Math.min(eave, other), cos, sin, x, y, L, W, peak, ridge};
}

// For rows that validRoofParts accepts, `around` excepted (fabric-roofs.js draws that one).
// faces, faceSamples: triangles in the footprint plane with {height, normal} per corner, height above `lowest`; every other height
// is above the building's base.
// runs: per ring edge the stretches of wall, [{a, b, low, tops: [{a, b, ha, hb}]}]; low is the lowest roof edge of the stretch.
// steps: [{a, b, lowA, lowB, highA, highB}], walls inside the footprint where one part rises out of another.
export function partsRoof(shape, rows) {
  const contour = shape.extractPoints(1), rings = [contour.shape, ...contour.holes];
  const origin = new THREE.Box2().setFromPoints(rings[0]).getCenter(new THREE.Vector2());
  const parts = rows.map(row => partOf(row, origin));
  const facets = parts.flatMap((part, index) => part.planes.map((plane, k) => {
    let poly = part.rect;
    part.planes.forEach((other, j) => { if (j !== k && poly) poly = above(poly, minus(other, plane), j < k ? 1e-9 : 0); });
    return poly && {index, plane, poly, lines: sidesOf(poly)};
  }).filter(Boolean));
  const normalOf = plane => new THREE.Vector3(-plane.gx, 1, plane.gy).normalize();
  for (const facet of facets) facet.normal = normalOf(facet.plane);
  const pieces = [];
  let interior = null, clearance = 0;
  const triangles = THREE.ShapeUtils.triangulateShape(rings[0], rings.slice(1)), flat = rings.flat();
  for (const ids of triangles) {
    let triangle = ids.map(i => flat[i]);
    if (THREE.ShapeUtils.area(triangle) < 0) triangle = [triangle[0], triangle[2], triangle[1]];
    const area = THREE.ShapeUtils.area(triangle);
    if (area < 1e-7) continue;
    const [a, b, c] = triangle, ab = a.distanceTo(b), bc = b.distanceTo(c), ca = c.distanceTo(a), radius = 2 * area / (ab + bc + ca);
    if (radius > clearance) {
      clearance = radius;
      interior = a.clone().multiplyScalar(bc).addScaledVector(b, ca).addScaledVector(c, ab).divideScalar(ab + bc + ca);
    }
    for (const facet of facets) {
      let own = triangle;
      for (const line of facet.lines) own = own && above(own, line);
      let left = own ? [own] : [];
      for (const other of facets) {
        if (other.index === facet.index || !left.length) continue;
        // Where two parts are equally high the first one is drawn.
        const higher = minus(other.plane, facet.plane);
        if (other.index > facet.index) higher.c -= 1e-6; else higher.c += 1e-6;
        left = left.flatMap(poly => outside(poly, [higher, ...other.lines]));
      }
      for (const poly of left) pieces.push({poly, plane: facet.plane, normal: facet.normal});
    }
    // A strip that no part covers is flat, at the eave of the nearest part.
    let bare = [triangle];
    for (const part of parts) bare = bare.flatMap(poly => outside(poly, part.lines));
    for (const poly of bare) {
      const middle = poly.reduce((s, p) => s.add(p), new THREE.Vector2()).divideScalar(poly.length);
      const away = part => Math.max(...part.lines.map(line => -at(line, middle)));
      const nearest = parts.reduce((best, part) => away(part) < away(best) - 1e-9 ? part : best);
      pieces.push({poly, plane: {gx: 0, gy: 0, c: nearest.eave}, normal: new THREE.Vector3(0, 1, 0)});
    }
  }
  const faces = [], samples = [];
  for (const {poly, plane, normal} of pieces) {
    for (let i = 2; i < poly.length; i++) {
      const face = [poly[0], poly[i - 1], poly[i]];
      if (THREE.ShapeUtils.area(face) < 1e-8) continue;
      faces.push(face);
      for (const p of face) samples.push({height: at(plane, p), normal});
    }
  }
  const merged = mergeCoplanarCells(faces, samples, true, flat);

  // Every side of a piece lies on a wall of the building, or beside another piece.
  const edges = pieces.flatMap(({poly, plane}) => poly.map((a, i) => ({a, b: poly[(i + 1) % poly.length], plane})))
    .filter(({a, b}) => a.distanceToSquared(b) > 1e-6);
  const free = new Set(edges);
  const runs = rings.map(ring => ring.map((a, i) => {
    const b = ring[(i + 1) % ring.length], length = a.distanceTo(b);
    if (length < 1e-6) return [];
    const u = b.clone().sub(a).divideScalar(length);
    const off = p => Math.abs((p.x - a.x) * u.y - (p.y - a.y) * u.x), along = p => (p.x - a.x) * u.x + (p.y - a.y) * u.y;
    const found = [];
    for (const edge of edges) {
      if (off(edge.a) > 1e-4 || off(edge.b) > 1e-4) continue;
      let s = along(edge.a), e = along(edge.b), ha = at(edge.plane, edge.a), hb = at(edge.plane, edge.b);
      if (s > e) [s, e, ha, hb] = [e, s, hb, ha];
      if (s < -1e-3 || e > length + 1e-3) continue;
      free.delete(edge);
      found.push({s, e, ha, hb});
    }
    found.sort((p, q) => p.s - q.s);
    const out = [];
    let last = null;
    for (const {s, e, ha, hb} of found) {
      const point = v => v < 1e-3 ? a : v > length - 1e-3 ? b : a.clone().addScaledVector(u, v);
      const top = {a: point(s), b: point(e), ha, hb}, before = last?.tops.at(-1);
      if (!before || Math.abs(before.hb - ha) > JUMP) out.push(last = {a: top.a, b: top.b, low: Infinity, tops: []});
      else if (Math.abs(before.hb - ha) < 1e-4 && Math.abs((before.hb - before.ha) / before.a.distanceTo(before.b) - (hb - ha) / (e - s)) < 1e-4) {
        before.b = last.b = top.b;
        before.hb = hb;
        last.low = Math.min(last.low, hb);
        continue;
      }
      last.tops.push(top);
      last.b = top.b;
      last.low = Math.min(last.low, ha, hb);
    }
    return out;
  }));
  const steps = [];
  const inner = [...free];
  for (const edge of inner) {
    const {a, b, plane} = edge, length = a.distanceTo(b), u = b.clone().sub(a).divideScalar(length);
    for (const other of inner) {
      if (other.plane === plane) continue;
      const off = p => Math.abs((p.x - a.x) * u.y - (p.y - a.y) * u.x), along = p => (p.x - a.x) * u.x + (p.y - a.y) * u.y;
      if (off(other.a) > 1e-4 || off(other.b) > 1e-4) continue;
      let s = Math.max(0, along(other.b)), e = Math.min(length, along(other.a));
      if (e - s < .01) continue;
      const over = minus(plane, other.plane), point = v => a.clone().addScaledVector(u, v);
      let ds = at(over, point(s)), de = at(over, point(e));
      if (Math.max(ds, de) < .02) continue;
      if (ds < 0) { s += (e - s) * ds / (ds - de); ds = 0; } else if (de < 0) { e = s + (e - s) * ds / (ds - de); de = 0; }
      const p = point(s), q = point(e), low = v => at(other.plane, v), high = v => at(plane, v);
      steps.push({a: p, b: q, lowA: low(p), lowB: low(q), highA: high(p), highB: high(q)});
    }
  }
  const lowest = Math.min(...runs.flat(2).map(run => run.low));
  const heightAt = p => {
    let best = -Infinity;
    for (const {lines, planes, eave} of parts) {
      best = Math.max(best, lines.every(line => at(line, p) >= -.02) ? Math.min(...planes.map(plane => at(plane, p))) : eave);
    }
    return best;
  };
  // A chimney belongs beside the ridge of the highest part that has one.
  const tall = parts.filter(part => part.planes.length > 1).sort((p, q) => q.ridge - p.ridge)[0];
  const spot = tall && (([a, c]) => new THREE.Vector2(tall.x + a * tall.cos - c * tall.sin, tall.y + a * tall.sin + c * tall.cos))([.2 * tall.L, tall.peak * tall.W]);
  const axis = tall ?? parts[0];
  return {rings, faces: merged.faces, faceSamples: merged.samples.map(({height, normal}) => ({height: height - lowest, normal})), runs, steps, lowest, heightAt, interior, clearance, spot,
    axis: new THREE.Vector2(axis.cos, axis.sin)};
}

// Roof edges this far apart in height, in metres, end one stretch of wall and begin another.
const JUMP = .35;
