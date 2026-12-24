// SPDX-License-Identifier: GPL-3.0-or-later
// Decorations that a place puts up for some days of the year (manifest `decorations`, harness/decorations.py).
// Each group has its own days and its own small file, which is asked for on the first day shown that is one of them. After
// that the group is only shown and hidden, so moving the date back and forth never loads or adds it twice. The date and the
// lamps come from the city clock (city-clock.js): by day the objects stand unlit, at dusk they light up with the street lamps.
// All sites of a group are merged: one draw by day, at most three with the lights on.
import * as THREE from 'three';
import {createFestiveHomes} from './festive-homes.js';
import {fetchNamed, WAITS_S} from './named-fetch.js';
import {turns} from './turns.js';

// `day` is YYYY-MM-DD. Both `from` and `to` belong to the group: MM-DD comes back every year and may cross New Year, a full
// date is one edition. A group from or to 02-29 begins on March 1 or ends on February 28 in a year without that day.
export function standsOn(day, {from, to}) {
  if (!day) return false;
  const shown = from.length === 5 ? day.slice(5) : day;
  return from <= to ? shown >= from && shown <= to : shown >= from || shown <= to;
}

// A tube of four sides along its path; a model's east, north, up become the viewer's x, y, z.
function tubeMesh({path, radius}) {
  const sides = 4, position = [], index = [], points = [];
  for (let i = 0; i < path.length; i += 3) points.push(new THREE.Vector3(path[i], path[i + 2], -path[i + 1]));
  const along = new THREE.Vector3(), u = new THREE.Vector3(), v = new THREE.Vector3();
  points.forEach((p, i) => {
    along.subVectors(points[Math.min(i + 1, points.length - 1)], points[Math.max(i - 1, 0)]).normalize();
    u.set(0, 1, 0);
    if (Math.abs(along.y) > 0.9) u.set(1, 0, 0);
    v.crossVectors(along, u).normalize();
    u.crossVectors(v, along);
    for (let k = 0; k < sides; k++) {
      const a = 2 * Math.PI * k / sides, c = radius * Math.cos(a), s = radius * Math.sin(a);
      position.push(p.x + u.x * c + v.x * s, p.y + u.y * c + v.y * s, p.z + u.z * c + v.z * s);
      if (!i) continue;
      const b = i * sides, n = (k + 1) % sides;
      index.push(b + k, b - sides + k, b + n, b + n, b - sides + k, b - sides + n);
    }
  });
  return {position, index};
}

function solidMesh({vertices, faces}) {
  const position = [];
  for (let i = 0; i < vertices.length; i += 3) position.push(vertices[i], vertices[i + 2], -vertices[i + 1]);
  return {position, index: faces};
}

function geometryOf({index, ...attributes}, sizes) {
  const geometry = new THREE.BufferGeometry();
  for (const [name, values] of Object.entries(attributes)) {
    geometry.setAttribute(name, new THREE.BufferAttribute(new Float32Array(values), sizes[name] ?? 3));
  }
  if (index) geometry.setIndex(index);
  geometry.computeBoundingSphere();
  return geometry;
}

// The solid parts of a model as loose triangles with their flat normals, colours and glow, once however many sites it has.
// Flat faces: a shared vertex would round the edges.
function bodyOf({solids = [], tubes = []}) {
  const parts = [...solids.map(s => [s, solidMesh(s)]), ...tubes.map(t => [t, tubeMesh(t)])];
  const count = parts.reduce((sum, [, mesh]) => sum + mesh.index.length, 0);
  const body = {position: new Float32Array(3 * count), normal: new Float32Array(3 * count), color: new Float32Array(3 * count), glow: new Float32Array(count)};
  const color = new THREE.Color(), corners = [0, 1, 2].map(() => new THREE.Vector3()), ab = new THREE.Vector3(), cb = new THREE.Vector3();
  const box = new THREE.Box3();
  let at = 0;
  for (const [part, {position, index}] of parts) {
    color.set(part.color);
    for (let i = 0; i < index.length; i += 3) {
      corners.forEach((corner, k) => corner.fromArray(position, 3 * index[i + k]));
      cb.subVectors(corners[2], corners[1]);
      ab.subVectors(corners[0], corners[1]);
      cb.cross(ab).normalize();
      for (const corner of corners) {
        corner.toArray(body.position, 3 * at);
        box.expandByPoint(corner);
        cb.toArray(body.normal, 3 * at);
        color.toArray(body.color, 3 * at);
        body.glow[at++] = part.glow;
      }
    }
  }
  return {...body, box};
}

// The file of one group as up to three geometries, null where it has nothing of the kind. `project` turns longitude and
// latitude into the scene's x and z. A generator, stopping after every model and site: a town has thousands of them.
function* decorationSteps({version, models, sites}, project) {
  if (version !== 1) throw new Error('Unknown version of the decorations');
  const bulbs = {position: [], color: [], size: []}, pools = {position: [], color: [], place: [], index: []};
  const color = new THREE.Color(), p = new THREE.Vector3(), matrix = new THREE.Matrix4();
  const up = new THREE.Vector3(0, 1, 0), turn = new THREE.Quaternion(), one = new THREE.Vector3(1, 1, 1);
  const bodies = new Map();
  let count = 0;
  for (const [name] of sites) {
    if (!bodies.has(name)) {
      bodies.set(name, bodyOf(models[name]));
      yield;
    }
    count += bodies.get(name).glow.length;
  }
  const solid = count ? {position: new Float32Array(3 * count), normal: new Float32Array(3 * count), color: new Float32Array(3 * count), glow: new Float32Array(count)} : null;
  let first = 0;
  const box = new THREE.Box3(), around = new THREE.Box3();
  for (const [name, lon, lat, y, degrees] of sites) {
    const [x, z] = project([lon, lat]), model = models[name], body = bodies.get(name);
    matrix.compose(new THREE.Vector3(x, y, z), turn.setFromAxisAngle(up, -degrees * Math.PI / 180), one);
    // The turn is about the upright axis only: x and z of a point and of its normal, and its height.
    const e = matrix.elements, cos = e[0], sin = e[8];
    if (body.glow.length) {
      const {position, normal} = body, {position: placed, normal: turned} = solid;
      for (let i = 0, at = 3 * first; i < position.length; i += 3, at += 3) {
        placed[at] = cos * position[i] + sin * position[i + 2] + x;
        placed[at + 1] = position[i + 1] + y;
        placed[at + 2] = cos * position[i + 2] - sin * position[i] + z;
        turned[at] = cos * normal[i] + sin * normal[i + 2];
        turned[at + 1] = normal[i + 1];
        turned[at + 2] = cos * normal[i + 2] - sin * normal[i];
      }
      box.union(around.copy(body.box).applyMatrix4(matrix));
      solid.color.set(body.color, 3 * first);
      solid.glow.set(body.glow, first);
      first += body.glow.length;
    }
    for (const {at, size, color: tint} of model.bulbs ?? []) {
      color.set(tint);
      for (let i = 0; i < at.length; i += 3) {
        bulbs.position.push(...p.set(at[i], at[i + 2], -at[i + 1]).applyMatrix4(matrix));
        bulbs.color.push(color.r, color.g, color.b);
        bulbs.size.push(size);
      }
    }
    for (const {at, radius, strength, color: tint} of model.pools ?? []) {
      const corner = pools.position.length / 3;
      color.set(tint).multiplyScalar(strength);
      for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
        pools.position.push(...p.set(at[0] + u * radius, at[2], -at[1] + v * radius).applyMatrix4(matrix));
        pools.color.push(color.r, color.g, color.b);
        pools.place.push(u, v);
      }
      pools.index.push(corner, corner + 2, corner + 1, corner, corner + 3, corner + 2);
    }
    yield;
  }
  let solids = null;
  if (solid) {
    solids = new THREE.BufferGeometry();
    for (const [name, values] of Object.entries(solid)) solids.setAttribute(name, new THREE.BufferAttribute(values, name === 'glow' ? 1 : 3));
    solids.boundingSphere = box.getBoundingSphere(new THREE.Sphere());
  }
  yield;
  const points = bulbs.size.length ? geometryOf(bulbs, {size: 1}) : null;
  yield;
  return {body: solids, bulbs: points, pools: pools.index.length ? geometryOf(pools, {place: 2}) : null};
}

// The same at once.
export function decorationGeometry(content, project) {
  const steps = decorationSteps(content, project);
  for (;;) {
    const step = steps.next();
    if (step.done) return step.value;
  }
}

function bodyMaterial(power) {
  const material = new THREE.MeshStandardMaterial({roughness: 0.7, vertexColors: true, side: THREE.DoubleSide});
  material.onBeforeCompile = shader => {
    shader.uniforms.lampPower = power;
    shader.vertexShader = 'attribute float glow; varying float vGlow;\n' +
      shader.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vGlow = glow;');
    shader.fragmentShader = 'uniform float lampPower; varying float vGlow;\n' + shader.fragmentShader
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += diffuseColor.rgb * vGlow * lampPower;');
  };
  return material;
}

const LIGHT = {transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false};
const bulbMaterial = uniforms => new THREE.ShaderMaterial({
  ...LIGHT, uniforms,
  vertexShader: `
    attribute vec3 color;
    attribute float size;
    uniform float viewportHeight, power;
    varying vec3 lit;
    void main() {
      vec4 view = modelViewMatrix * vec4(position, 1.);
      float width = size * projectionMatrix[1][1] * viewportHeight * .5 / max(.5, -view.z);
      gl_Position = projectionMatrix * view;
      gl_PointSize = clamp(width, 2., 42.);
      // A point cannot get smaller than two pixels, so it gets fainter instead.
      lit = color * power * clamp(width / 2., .3, 1.);
    }`,
  fragmentShader: `
    varying vec3 lit;
    void main() {
      vec2 uv = gl_PointCoord * 2. - 1.;
      float r = dot(uv, uv);
      gl_FragColor = vec4(lit * (1.5 * exp(-24. * r) + .42 * exp(-5. * r) * max(0., 1. - r)), 1.);
    }`,
});
const poolMaterial = uniforms => new THREE.ShaderMaterial({
  ...LIGHT, uniforms,
  vertexShader: `
    attribute vec3 color;
    attribute vec2 place;
    varying vec3 lit;
    varying vec2 at;
    void main() {
      lit = color;
      at = place;
      vec4 view = modelViewMatrix * vec4(position, 1.);
      // A little toward the camera, so that it does not flicker with the ground from far away.
      gl_Position = projectionMatrix * vec4(view.xyz * (1. - .0015), 1.);
    }`,
  fragmentShader: `
    uniform float power;
    varying vec3 lit;
    varying vec2 at;
    void main() {
      float r = dot(at, at);
      gl_FragColor = vec4(lit * power * exp(-3.5 * r) * max(0., 1. - r), 1.);
    }`,
});

// `groups`: the manifest's entries {id, from, to, file}. `changed` hears of a group that appears or goes: a frame and the shadows
// have to be drawn again.
export function createDecorations({groups, baseUrl, parent, project, changed = () => {}, load = fetchNamed,
  wait = seconds => new Promise(resolve => setTimeout(resolve, 1000 * seconds))}) {
  const uniforms = {viewportHeight: {value: 1000}, power: {value: 0}}, size = new THREE.Vector2();
  const rows = groups.map(entry => ({entry, object: null, lights: [], loading: false, homes: null}));
  const eye = new THREE.Vector3();
  let day = null, materials = null;

  // Just after a release a file can be missing for a moment, and a phone can be offline for one: ask again, ever later, as
  // long as the day shown still needs it.
  async function read(entry, file = entry.file, type = 'json') {
    const url = new URL(file, new URL(baseUrl, globalThis.location?.href));
    for (let tries = 0; ; tries++) {
      try {
        const response = await load(url, {priority: 'low'});
        if (!response.ok) throw new Error('HTTP ' + response.status);
        return await response[type]();
      } catch (error) {
        if (tries === WAITS_S.length) throw error;
        await wait(WAITS_S[tries]);
        if (!standsOn(day, entry)) return null;
      }
    }
  }

  const measure = renderer => {
    uniforms.viewportHeight.value = renderer.getRenderTarget()?.height ?? renderer.getDrawingBufferSize(size).y;
  };

  async function build(row, content) {
    const steps = decorationSteps(content, project), turn = turns();
    let step = steps.next();
    while (!step.done) {
      await turn();
      step = steps.next();
    }
    const {body, bulbs, pools} = step.value;
    materials ??= {body: bodyMaterial(uniforms.power), pools: poolMaterial(uniforms), bulbs: bulbMaterial(uniforms)};
    const object = new THREE.Group();
    object.name = 'Decorations: ' + row.entry.id;
    const add = mesh => {
      mesh.raycast = () => {};
      object.add(mesh);
      return mesh;
    };
    if (body) {
      const mesh = add(new THREE.Mesh(body, materials.body));
      mesh.castShadow = mesh.receiveShadow = true;
    }
    if (pools) row.lights.push(add(new THREE.Mesh(pools, materials.pools)));
    if (bulbs) {
      const mesh = add(new THREE.Points(bulbs, materials.bulbs));
      mesh.onBeforeRender = measure;
      row.lights.push(mesh);
    }
    row.lights.forEach((mesh, i) => { mesh.renderOrder = 3 + i; });
    if (content.homes) {
      row.homes = createFestiveHomes({index: content.homes, parts: row.entry.parts, project, uniforms, measure, changed,
        read: async file => await read(row.entry, file, 'arrayBuffer') ?? Promise.reject(new Error('No longer in season'))});
      object.add(row.homes.object);
    }
    return object;
  }

  async function fetchGroup(row) {
    row.loading = true;
    try {
      const content = await read(row.entry);
      if (!content) return;
      row.object = await build(row, content);
      row.object.visible = false;
      parent.add(row.object);
      show();
    } catch (error) {
      console.warn(`Decorations ${row.entry.id} unavailable`, error);   // asked for again on the next date shown
    } finally {
      row.loading = false;
    }
  }

  function show() {
    let turned = false;
    for (const {entry, object, lights, homes} of rows) {
      if (!object) continue;
      const stands = standsOn(day, entry);
      turned ||= object.visible !== stands;
      object.visible = stands;
      for (const mesh of lights) mesh.visible = uniforms.power.value > 0;
      if (stands) homes?.follow(eye, uniforms.power.value);
    }
    if (turned) changed();
  }

  return {
    // The local date shown, YYYY-MM-DD. Resolves when the files asked for now are in or given up.
    setDate(date) {
      day = date;
      show();
      return Promise.all(rows.filter(row => !row.object && !row.loading && standsOn(day, row.entry)).map(fetchGroup));
    },
    // The power of the street lamps: 0 by day or switched off, 1 at night.
    setLamps(power) {
      uniforms.power.value = power;
      show();
    },
    // Where the camera is, before each frame: homes near it are loaded and drawn in more detail.
    follow(camera) {
      camera.getWorldPosition(eye);
      for (const {object, homes} of rows) if (homes && object.visible) homes.follow(eye, uniforms.power.value);
    },
    stats: () => rows.map(({entry, object, loading, lights, homes}) => ({...(homes && {homes: homes.stats()}), id: entry.id, loaded: Boolean(object), loading, visible: Boolean(object?.visible),
      drawCalls: object?.visible ? object.children.filter(mesh => mesh.visible).length : 0, lit: Boolean(object?.visible) && lights.some(mesh => mesh.visible)})),
  };
}
