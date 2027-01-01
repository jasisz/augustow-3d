// SPDX-License-Identifier: GPL-3.0-or-later
// Geometry in tile metres. All parts append to the tile's material batches, including the small fittings.
import * as THREE from 'three';
import {streetProfile, streetOffset, widthOf} from './street-space.js';
import {subdivideTriangle} from './roofs.js';

export const quad = (out, a, b, c, d) => out.push(...a, ...b, ...c, ...b, ...d, ...c);
const up = ([x, y, z], h) => [x, y + h, z];
const move = ([x, z, nx, nz], offset) => [x + nx * offset, z + nz * offset];
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);

export function alignment(coords, project) {
  const raw = project ? coords.map(project) : coords;
  const pts = raw.filter((v, i) => !i || dist(v, raw[i - 1]) > .001);
  return pts.length > 1 ? streetProfile(pts) : null;
}

// Keep mapped corners, with regular intermediate stations for rail posts and for changes in grade.
function stations(line, spacing) {
  const result = [0];
  for (let i = 1; i < line.distances.length; i++) {
    const a = line.distances[i - 1], b = line.distances[i], n = Math.ceil((b - a) / spacing);
    for (let j = 1; j <= n; j++) result.push(THREE.MathUtils.lerp(a, b, j / n));
  }
  return result;
}

// A solid horizontal or sloping rectangular beam. The two endpoints are on its top centre.
export function beam(out, a, b, width, depth) {
  const dx = b[0] - a[0], dz = b[2] - a[2], length = Math.hypot(dx, dz);
  if (length < .001) return;
  const scale = width / (2 * length);
  const side = ([x, y, z], sign) => [x - dz * scale * sign, y, z + dx * scale * sign];
  const al = side(a, -1), ar = side(a, 1), bl = side(b, -1), br = side(b, 1);
  quad(out, al, ar, bl, br);
  quad(out, ...[ar, al, br, bl].map(p => up(p, -depth)));
  for (const [p, q] of [[al, bl], [bl, br], [br, ar], [ar, al]]) quad(out, p, q, up(p, -depth), up(q, -depth));
}

export function post(out, [x, y, z], base, width) {
  beam(out, [x - width / 2, y, z], [x + width / 2, y, z], width, y - base);
}

export function railing(out, edge, height, timber = false) {
  for (const [i, p] of edge.entries()) {
    post(out, up(p, height - .04), p[1] - .04, timber ? .14 : .09);
    if (!i) continue;
    for (const h of [height * .52, height]) {
      beam(out, up(edge[i - 1], h), up(p, h), timber ? .12 : .085, timber ? .11 : .075);
    }
  }
}

export function addPier(feature, batches, {project, elevation, datum, dropBelow, waterOffset, uv}) {
  const {properties: p, geometry} = feature;
  const level = Number.isFinite(p.water_level_m) ? p.water_level_m - datum : null;
  const freeboard = p.floating ? .42 : .52;
  const water = (x, z) => level ?? elevation(x, z) + waterOffset;
  const top = ([x, z]) => [x, Math.max(water(x, z) + freeboard, elevation(x, z) + .22), z];
  const deck = ['concrete', 'metal', 'steel'].includes(p.surface) ? batches.bridge : batches.pier;
  const timber = batches.pile;
  const detail = dropBelow < .2;
  const join = p.shore_join?.map(project);
  const landing = ([x, z]) => [x, elevation(x, z) + .12, z];
  const start = deck.length;
  function boards(dx, dz) {
    if (deck !== batches.pier) return;
    for (let i = start; i < deck.length; i += 3) {
      const x = deck[i] - deck[start], z = deck[i + 2] - deck[start + 2];
      uv.push((x * dz - z * dx) / 1.5, (x * dx + z * dz) / 1.5);
    }
  }
  const pile = point => {
    const [x, y, z] = top(point);
    post(timber, [x, y - .08, z], Math.min(water(x, z), elevation(x, z)) - 1, .19);
  };
  const wall = (a, b) => quad(timber, a, b, up(a, -.21), up(b, -.21));
  if (geometry.type === 'LineString') {
    const coords = geometry.coordinates.slice();
    if (join) {
      if (dist(project(coords[0]), join[0]) < .01) coords.unshift(p.shore_join[1]);
      else coords.push(p.shore_join[1]);
    }
    const line = alignment(coords, project);
    if (!line) return;
    const width = p.width || 1.8;
    const samples = stations(line, 2), rows = samples.map(s => line.at(s));
    const landFirst = join && dist(rows[0], join[1]) < .01;
    const edges = [-1, 1].map(side => rows.map((row, i) => {
      const point = move(row, side * width / 2);
      if (!join) return top(point);
      const fromLand = landFirst ? samples[i] : line.end - samples[i];
      const blend = Math.max(0, 1 - fromLand / 1.25);
      const [x, y, z] = top(point);
      return [x, THREE.MathUtils.lerp(y, landing(point)[1], blend), z];
    }));
    for (let i = 1; i < rows.length; i++) {
      quad(deck, edges[0][i - 1], edges[1][i - 1], edges[0][i], edges[1][i]);
      if (detail) quad(timber, ...[edges[1][i - 1], edges[0][i - 1], edges[1][i], edges[0][i]].map(p => up(p, -.21)));
      for (const edge of edges) wall(edge[i - 1], edge[i]);
    }
    for (const i of [0, -1]) {
      const a = edges[0].at(i), b = edges[1].at(i);
      // A landing continues down to the bank even when the final pile stands on land.
      const foot = ([x, y, z]) => [x, Math.min(y - .21, elevation(x, z) - .08), z];
      quad(timber, a, b, foot(a), foot(b));
    }
    if (detail) {
      const n = Math.ceil(line.end / 4), margin = Math.min(.25, line.end / 3);
      for (let i = 0; i <= n; i++) {
        const row = line.at(THREE.MathUtils.lerp(margin, line.end - margin, i / n));
        if (join && dist(row, join[1]) < 1.25) continue;
        for (const side of [-1, 1]) pile(move(row, side * width * .39));
      }
      // Boat jetties are bare planks; only a promenade pier is fenced.
      if (width > 3) for (const edge of edges) railing(timber, edge, .86);
    }
    const [, , nx, nz] = line.at(0);
    boards(nz, -nx);
    return;
  }
  if (geometry.type !== 'Polygon') return;
  const rings = geometry.coordinates.map(ring => ring.slice(0, -1).map(project));
  const contour = rings.map(ring => ring.map(([x, z]) => new THREE.Vector2(x, -z)));
  const triangles = THREE.ShapeUtils.triangulateShape(contour[0], contour.slice(1));
  const vertices = contour.flat();
  for (const tri of triangles) {
    subdivideTriangle(...tri.map(i => vertices[i]), 4, (...corners) => {
      const points = corners.map(v => top([v.x, -v.y]));
      for (const point of points) deck.push(...point);
      if (detail) for (const point of points.reverse()) timber.push(...up(point, -.21));
    });
  }
  const ring = rings[0];
  const path = alignment(geometry.coordinates[0], project);
  if (!path) return;
  // Measure both axes in the platform's own frame, so a diagonal narrow platform stays unrailed.
  const longest = ring.reduce((best, a, i) => {
    const b = ring[(i + 1) % ring.length], length = dist(a, b);
    return length > best.length ? {a, b, length} : best;
  }, {length: 0});
  const dx = (longest.b[0] - longest.a[0]) / longest.length, dz = (longest.b[1] - longest.a[1]) / longest.length;
  const extent = (u, v) => {
    const values = ring.map(([x, z]) => x * u + z * v);
    return Math.max(...values) - Math.min(...values);
  };
  const extents = [extent(dx, dz), extent(-dz, dx)];
  const rail = Math.min(...extents) > 4;
  for (const boundary of rings) {
    let railRun = [];
    function finishRail() {
      if (railRun.length > 1) railing(timber, railRun, .86);
      railRun = [];
    }
    for (const [i, a] of boundary.entries()) {
      const b = boundary[(i + 1) % boundary.length];
      const n = Math.ceil(dist(a, b) / 2);
      let prev = top(a);
      for (let k = 1; k <= n; k++) {
        const next = top(a.map((v, j) => THREE.MathUtils.lerp(v, b[j], k / n)));
        wall(prev, next);
        if (detail && rail && boundary === ring) {
          const mid = [(prev[0] + next[0]) / 2, (prev[2] + next[2]) / 2];
          if ((!join || dist(mid, join[0]) > 1.5) && (level == null || elevation(...mid) < level + .1)) {
            if (!railRun.length) railRun.push(prev);
            railRun.push(next);
          } else finishRail();
        }
        prev = next;
      }
    }
    finishRail();
  }
  if (detail) {
    const count = Math.max(3, Math.ceil(path.end / 4));
    for (let i = 0; i < count; i++) pile(path.at(i * path.end / count));
  }
  if (join) {
    const [a, b] = join, length = dist(a, b);
    if (length > .01) {
      const lip = b.map((v, i) => THREE.MathUtils.lerp(v, a[i], Math.min(1, 1.25 / length)));
      beam(deck, up(top(a), .025), up(top(lip), .025), 1.5, .2);
      beam(deck, up(top(lip), .025), landing(b), 1.5, .2);
    }
  }
  boards(dx, dz);
}

// A road and any separately mapped footways share one longitudinal grade and one cross section.
// Keep the road surface in street-space.js so materials, lane markings, picking and night lighting agree.
export function bridgeSection(road, project, members = [], widths) {
  const line = alignment(road.geometry.coordinates, project);
  if (!line) return;
  const half = widthOf(road.properties) / 2;
  const sides = {};
  for (const [i, side] of ['left', 'right'].entries()) {
    const walk = members.find(f => f.properties.deck_side === side);
    const tag = road.properties.sidewalk?.[side];
    const mapped = ['yes', 'both', 'sidewalk'].includes(tag);
    const outer = widths?.[i] ?? half + (mapped ? 2.5 : 0);
    const sidewalk = Boolean(walk || mapped || (tag == null && outer - half >= 1.2));
    sides[side] = {outer, walk, sidewalk};
  }
  return {road, sides, line, timber: road.properties.bridge_material === 'wood',
    struts: road.properties.bridge_frame === 'struts'};
}

export function waterBridge(leader, members, project, elevation, datum, withClearance, crossers = []) {
  const p = leader.properties;
  const road = members.find(f => !f.properties.deck_side);
  if (!road) return;
  const section = bridgeSection(road, project, members, p.deck_sides_m);
  if (!section) return;
  const {line, sides} = section;
  const water = Number.isFinite(p.water_level_m) ? p.water_level_m - datum
    : Math.max(...p.water_spans.map(([a, b]) => elevation(...line.at(line.end * (a + b) / 2)) + .2));
  // On flat terrain leave room for the slab and an opening underneath it. Bank heights
  // are shared across the full width, including any independently surveyed walkways.
  const ends = [0, line.end].map(d => {
    const row = line.at(d);
    const ground = Math.max(...[-sides.left.outer, 0, sides.right.outer].map(v => elevation(...move(row, v))));
    return Math.max(ground, water + .72 + Math.min(1.7, line.end * .05));
  });
  // The last terrain cell at an abutment can slope down into the channel.
  // Check the first few metres inland across the actual approach, allowing a
  // 6% climb. Raise the shared grade so the ramp clears a crest behind the lip.
  for (const {f, points} of crossers) {
    if (f.properties.kind !== 'road') continue;
    for (const [join, reverse] of [[f.properties.start_deck_join, false], [f.properties.end_deck_join, true]]) {
      if (join?.target !== leader.id) continue;
      const approach = alignment(points);
      if (!approach) continue;
      const start = approach.at(reverse ? approach.end : 0);
      const end = dist(start, line.at(0)) < dist(start, line.at(line.end)) ? 0 : 1;
      const width = widthOf(f.properties);
      for (let d = 1; d <= Math.min(8, approach.end); d++) {
        const row = approach.at(reverse ? approach.end - d : d);
        for (const v of [-width / 2, 0, width / 2]) {
          ends[end] = Math.max(ends[end], elevation(...move(row, v)) - .06 * d);
        }
      }
    }
  }
  const [x0, z0] = line.at(0), [x1, z1] = line.at(line.end);
  const dx = x1 - x0, dz = z1 - z0, length2 = dx * dx + dz * dz || 1;
  const grade = (x, z) => THREE.MathUtils.lerp(...ends, THREE.MathUtils.clamp(((x - x0) * dx + (z - z0) * dz) / length2, 0, 1));
  const height = withClearance(road.geometry.coordinates.map(project), grade);
  return {...section, height, water, spans: p.water_spans, elevation};
}

export function addRoadBridge({line, height, sides, spans = [[0, 1]], water, timber, struts, elevation}, batches, dropBelow) {
  const slab = timber ? batches.pile : batches.bridge;
  const bottom = timber ? -.24 : -.72;
  const detail = dropBelow < .5;
  const rows = stations(line, 2.5).map(s => line.at(s));
  const point = (row, v, h) => {
    const [x, z] = move(row, v);
    return [x, height(x, z) + h, z];
  };
  const left = -sides.left.outer, right = sides.right.outer;
  const underside = row => [point(row, left - .22, bottom), point(row, right + .22, bottom)];
  for (let i = 1; i < rows.length; i++) quad(slab, ...underside(rows[i]), ...underside(rows[i - 1]));
  for (const row of [rows[0], rows.at(-1)]) {
    quad(slab, ...underside(row), point(row, left - .22, streetOffset), point(row, right + .22, streetOffset));
  }
  for (const [v, sign, side] of [[left, -1, sides.left], [right, 1, sides.right]]) {
    const top = streetOffset + (side.sidewalk ? .12 : 0);
    const edges = rows.map(row => [
      point(row, v, top), point(row, v, top + .16), point(row, v + sign * .22, top + .16),
      point(row, v + sign * .22, bottom),
    ]);
    for (let i = 1; i < edges.length; i++) {
      const a = edges[i - 1], b = edges[i];
      for (let j = 1; j < a.length; j++) quad(slab, a[j - 1], a[j], b[j - 1], b[j]);
    }
    if (detail) {
      const edge = rows.map(row => point(row, v + sign * .11, top + .16));
      railing(timber ? batches.pile : batches.railing, edge, .98, timber);
    }
  }
  // Cap each transverse row of piles and brace its opposite faces. Spacing is a visual estimate.
  function timberBent(row) {
    const inset = Math.min(.38, (right - left) * .15);
    const lo = left + inset, hi = right - inset;
    beam(slab, point(row, left, bottom + .04), point(row, right, bottom + .04), .4, .32);
    const gaps = Math.max(2, Math.ceil((hi - lo) / 1.8));
    for (let i = 0; i <= gaps; i++) {
      const head = point(row, THREE.MathUtils.lerp(lo, hi, i / gaps), bottom - .24);
      const level = water ?? elevation(head[0], head[2]);
      post(slab, head, Math.min(head[1], level) - 1, .26);
    }
    if (!detail || water == null) return;
    const [x, z, nx, nz] = row;
    for (const sign of [-1, 1]) {
      const face = [x + sign * .17 * nz, z - sign * .17 * nx, nx, nz];
      const high = point(face, sign < 0 ? lo : hi, bottom - .26);
      const [u, v] = move(face, sign < 0 ? hi : lo);
      if (high[1] > water + .72) beam(slab, high, [u, water + .22, v], .12, .17);
    }
  }
  // A strut frame carries long bays from bank to bank: double rows of piles, a waling round them, and raking
  // struts up to the deck on both sides of every support. Dry supports stand on the bank.
  function strutBent(s, reach) {
    const inset = Math.min(.38, (right - left) * .15), columns = [left + inset, (left + right) / 2, right - inset];
    const ground = row => Math.max(water ?? -Infinity, elevation(row[0], row[1]));
    const rows = [s - .55, s + .55].map(d => line.at(d));
    for (const row of rows) {
      beam(slab, point(row, left, bottom + .04), point(row, right, bottom + .04), .34, .32);
      for (const v of columns) {
        const head = point(row, v, bottom - .24);
        post(slab, head, Math.min(head[1], water ?? Infinity, elevation(head[0], head[2])) - 1, .28);
      }
    }
    const middle = line.at(s), high = point(middle, 0, bottom)[1], clear = high - ground(middle);
    if (!detail || clear < 1.8) return;
    const drop = Math.min(clear - .6, reach * .85);
    for (const row of rows) beam(slab, point(row, left, bottom - drop + .1), point(row, right, bottom - drop + .1), .2, .26);
    for (const v of columns) {
      beam(slab, point(line.at(s - .75), v, bottom - drop), point(line.at(s + .75), v, bottom - drop), .2, .26);
      for (const sign of [-1, 1]) {
        beam(slab, point(line.at(s + sign * .5), v, bottom - drop), point(line.at(s + sign * (.5 + reach)), v, bottom - .02), .2, .3);
      }
    }
  }
  if (timber && struts) {
    const bays = Math.max(2, Math.ceil(line.end / 11));
    for (let i = 1; i < bays; i++) strutBent(line.end * i / bays, Math.min(3.4, line.end / bays * .36));
    return;
  }
  // Bank walls and in-water bents follow each wet interval independently, leaving islands clear.
  for (const [a, b] of spans) {
    const start = a * line.end, end = b * line.end;
    if (timber) {
      const bays = Math.ceil((end - start) / 7);
      for (let i = 0; i <= bays; i++) timberBent(line.at(THREE.MathUtils.lerp(start, end, i / bays)));
      continue;
    }
    const support = (s, inset, thickness) => {
      const row = line.at(s);
      const u = point(row, left + inset, -.65), v = point(row, right - inset, -.65);
      beam(slab, u, v, thickness, Math.max(u[1], v[1]) - water + 1.5);
    };
    for (const s of [start, end]) support(s, .1, Math.min(1.4, (end - start) * .2));
    const bays = Math.ceil((end - start) / 28);
    for (let i = 1; i < bays; i++) {
      const s = THREE.MathUtils.lerp(start, end, i / bays);
      support(s, (right - left) * .22, 1.35);
      const row = line.at(s);
      beam(slab, point(row, left + .45, -.67), point(row, right - .45, -.67), 1.7, .52);
    }
  }
}
