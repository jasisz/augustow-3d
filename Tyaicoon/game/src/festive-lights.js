// SPDX-License-Identifier: GPL-3.0-or-later
// Festive lights (manifest `festive`, harness/festive_lights.py): decorations that stand for some weeks of the year only.
// The file is asked for when the day shown lies in its season. All sites are merged, so the whole town costs four draws.
import * as THREE from 'three';

const DUSK = 0.18;

// Both days belong to the season, which may cross New Year.
export function inSeason(date, {from, to}) {
  if (!date) return false;
  const day = date.slice(5);
  return from <= to ? day >= from && day <= to : day >= from || day <= to;
}

const place = new THREE.Matrix4(), axis = new THREE.Vector3(0, 1, 0), turn = new THREE.Quaternion(), one = new THREE.Vector3(1, 1, 1);
// A model's east, north, up to the viewer's x, y, z.
function siteMatrix([, x, y, z, degrees]) {
  return place.compose(new THREE.Vector3(x, y, z), turn.setFromAxisAngle(axis, -degrees * Math.PI / 180), one);
}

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

const solidMesh = ({vertices, faces}) => {
  const position = [];
  for (let i = 0; i < vertices.length; i += 3) position.push(vertices[i], vertices[i + 2], -vertices[i + 1]);
  return {position, index: faces};
};

export function festiveGeometry({version, models, sites}) {
  if (version !== 1) throw new Error('Unknown festive lights');
  const body = {position: [], color: [], glow: [], index: []}, bulbs = {position: [], color: [], size: []},
    pools = {position: [], color: [], at: [], index: []};
  const ready = new Map(), color = new THREE.Color(), p = new THREE.Vector3();
  for (const [name, m] of Object.entries(models)) {
    ready.set(name, [...m.solids.map(s => [s, solidMesh(s)]), ...m.tubes.map(t => [t, tubeMesh(t)])]);
  }
  for (const site of sites) {
    const matrix = siteMatrix(site), model = models[site[0]];
    for (const [part, mesh] of ready.get(site[0])) {
      const first = body.position.length / 3;
      color.set(part.color);
      for (let i = 0; i < mesh.position.length; i += 3) {
        body.position.push(...p.fromArray(mesh.position, i).applyMatrix4(matrix));
        body.color.push(color.r, color.g, color.b);
        body.glow.push(part.glow ?? 0);
      }
      for (const i of mesh.index) body.index.push(first + i);
    }
    for (const b of model.bulbs) {
      color.set(b.color);
      for (let i = 0; i < b.at.length; i += 3) {
        bulbs.position.push(...p.set(b.at[i], b.at[i + 2], -b.at[i + 1]).applyMatrix4(matrix));
        bulbs.color.push(color.r, color.g, color.b);
        bulbs.size.push(b.size);
      }
    }
    for (const {at, radius, strength, color: tint} of model.pools) {
      const first = pools.position.length / 3;
      color.set(tint);
      for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
        pools.position.push(...p.set(at[0] + u * radius, at[2], -at[1] + v * radius).applyMatrix4(matrix));
        pools.color.push(color.r * strength, color.g * strength, color.b * strength);
        pools.at.push(u, v);
      }
      pools.index.push(first, first + 2, first + 1, first, first + 3, first + 2);
    }
  }
  const build = ({index, ...attributes}, sizes) => {
    const geometry = new THREE.BufferGeometry();
    for (const [name, values] of Object.entries(attributes)) geometry.setAttribute(name, new THREE.Float32BufferAttribute(values, sizes[name] ?? 3));
    if (index) geometry.setIndex(index);
    return geometry;
  };
  // Flat faces: a decoration is seen for its lights, and a shared vertex would round its edges.
  const solid = build(body, {glow: 1}).toNonIndexed();
  solid.computeVertexNormals();
  return {body: solid, bulbs: build(bulbs, {size: 1}), pools: build(pools, {at: 2})};
}

function bodyMaterial(power) {
  const material = new THREE.MeshStandardMaterial({roughness: 0.7, vertexColors: true, side: THREE.DoubleSide});
  material.onBeforeCompile = shader => {
    shader.uniforms.festivePower = power;
    shader.vertexShader = 'attribute float glow; varying float vGlow;\n' +
      shader.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vGlow = glow;');
    shader.fragmentShader = 'uniform float festivePower; varying float vGlow;\n' + shader.fragmentShader
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += diffuseColor.rgb * vGlow * festivePower;');
  };
  return material;
}

const light = {transparent: true, depthWrite: false, blending: THREE.AdditiveBlending};
const bulbMaterial = uniforms => new THREE.ShaderMaterial({
  ...light, uniforms,
  vertexShader: `
    attribute vec3 color;
    attribute float size;
    uniform float pixels;
    uniform float power;
    varying vec3 lit;
    void main() {
      vec4 view = modelViewMatrix * vec4(position, 1.0);
      float width = size * pixels / max(0.5, -view.z);
      gl_Position = projectionMatrix * view;
      gl_PointSize = clamp(width, 2.0, 42.0);
      // A point cannot get smaller than two pixels, so it gets fainter instead.
      lit = color * power * clamp(width / 2.0, 0.3, 1.0);
    }`,
  fragmentShader: `
    varying vec3 lit;
    void main() {
      vec2 uv = gl_PointCoord * 2.0 - 1.0;
      float r = dot(uv, uv);
      gl_FragColor = vec4(lit * (1.5 * exp(-24.0 * r) + 0.42 * exp(-5.0 * r) * max(0.0, 1.0 - r)), 1.0);
    }`,
});
const poolMaterial = uniforms => new THREE.ShaderMaterial({
  ...light, uniforms, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8,
  vertexShader: `
    attribute vec3 color;
    attribute vec2 at;
    varying vec3 lit;
    varying vec2 place;
    void main() { lit = color; place = at; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `
    uniform float power;
    varying vec3 lit;
    varying vec2 place;
    void main() {
      float r = dot(place, place);
      gl_FragColor = vec4(lit * power * exp(-3.5 * r) * max(0.0, 1.0 - r), 1.0);
    }`,
});

// `day()` is the day shown, YYYY-MM-DD, or null for a view without one.
export function createFestiveLights({reference, baseUrl, parent, day, render = () => {}, load = fetch, wait = setTimeout}) {
  const uniforms = {pixels: {value: 700}, power: {value: 0}};
  let group = null, lit = [], asked = false, failed = 0;
  const show = () => {
    if (!group) return;
    group.visible = inSeason(day(), reference);
    for (const mesh of lit) mesh.visible = uniforms.power.value > DUSK;
  };
  async function read() {
    try {
      const response = await load(new URL(reference.file, baseUrl));
      if (!response.ok) throw new Error('HTTP ' + response.status);
      const {body, bulbs, pools} = festiveGeometry(await response.json());
      group = new THREE.Group();
      group.name = 'Festive lights';
      const solid = new THREE.Mesh(body, bodyMaterial(uniforms.power));
      lit = [new THREE.Mesh(pools, poolMaterial(uniforms)), new THREE.Points(bulbs, bulbMaterial(uniforms))];
      lit.forEach((mesh, i) => { mesh.renderOrder = 3 + i; });
      for (const mesh of [solid, ...lit]) { mesh.raycast = () => {}; group.add(mesh); }
      show();
      parent.add(group);
      render();
    } catch (error) {
      // Just after a release a file can be missing for a moment: ask again, a few times and ever later.
      if (++failed < 5) wait(() => { asked = false; render(); }, 2000 * failed);
      else console.warn('Festive lights unavailable', error);
    }
  }
  return {
    // Asked at each frame: the day can change without the hour.
    update(pixels) {
      uniforms.pixels.value = pixels;
      if (!asked && inSeason(day(), reference)) {
        asked = true;
        return read();
      }
      show();
    },
    setIntensity(value) { uniforms.power.value = value; show(); },
    get group() { return group; },
  };
}
