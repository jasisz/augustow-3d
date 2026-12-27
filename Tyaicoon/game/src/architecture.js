import * as THREE from 'three';
import {fasciaLetters} from './station-lettering.js';
import {lampFalter, lightOf} from './part-light.js';
import {activityIndex, activityMap, darkness, footprintSeed, nightLook, toneAtNight, windowSpec, workplaceLight} from './building-light.js';
import {surface, streetTexture} from './terrain-palette.js';
import {entryIndexAt, entryTriangles} from './feature-ranges.js';
import {LANDMARK_BASE_SHARE, LANDMARK_TIER_SIZES, tierOfSize, tieredEntryIndexAt, tieredEntryRange} from './landmark-tiers.js';
import {meshElements, orientedSecondExtent, partElementSize} from './landmark-elements.js';
import {meshArrays} from './mesh-arrays.js';
import {LEAF_PATTERNS, isLeafage, leafageShader, roundLeafage} from './leafage.js';

// Selection tint. Must stay equal to the emissive colour the viewer used before materials were shared.
export const LANDMARK_HIGHLIGHT_EMISSIVE = 0x1a2924;

// Project in world metres so the same courses continue across parts and tile origins.
// The flat normal keeps the joint direction constant across each triangle.
function wallPatterns(shader) {
  const varyings = `
varying vec3 vWallPosition;
flat varying vec3 vWallNormal;
flat varying float vMasonry;
`;
  shader.vertexShader = 'attribute float masonry;\n' + varyings +
    shader.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>
vMasonry = masonry;
vWallPosition = (modelMatrix * vec4(transformed, 1.)).xyz;
vWallNormal = mat3(modelMatrix) * normal;`);
  shader.fragmentShader = varyings + `
// Widen subpixel lines to a pixel and reduce their contrast to preserve coverage.
float wallLine(float cell, float pixel, float radius) {
  float aa = max(.5 * pixel, .001);
  float width = max(radius, aa);
  float dist = abs(fract(cell + .5) - .5);
  return (1. - smoothstep(width - aa, width + aa, dist)) * radius / width;
}
` + shader.fragmentShader.replace('#include <emissivemap_fragment>', `
if (vMasonry > .5 && vMasonry < 5.5 && abs(vWallNormal.y) < .25) {
  bool brick = vMasonry < 1.5;
  bool upright = vMasonry > 2.5;
  vec2 along = normalize(vec2(vWallNormal.z, -vWallNormal.x));
  // Boards set aslant rise (4) or fall (5) to the right of whoever faces the wall.
  float lean = vMasonry < 3.5 ? 0. : vMasonry < 4.5 ? -1. : 1.;
  float row = lean != 0. ? (dot(vWallPosition.xz, along) + lean * vWallPosition.y) / .29
    : upright ? dot(vWallPosition.xz, along) / .22 : vWallPosition.y / (brick ? .27 : .24);
  float pixel = fwidth(row);
  float fade = 1. - smoothstep(.22, .6, pixel);
  // Boards read by the shadow under each lap, so their gap is drawn wider and darker than a mortar bed.
  float shade = brick ? .10 * wallLine(row - .10, pixel, .05) - .26 * wallLine(row, pixel, .055)
    : upright ? -.4 * wallLine(row, pixel, .06)
    : .13 * wallLine(row - .14, pixel, .07) - .44 * wallLine(row, pixel, .075);
  if (brick) {
    float column = dot(vWallPosition.xz, along) / .65;
    // Measure the pixel before staggering alternate courses.
    float across = fwidth(column);
    float mortar = wallLine(column + .5 * mod(floor(row), 2.), across, .025);
    shade += .24 * mortar * (1. - smoothstep(.12, .4, across));
  }
  diffuseColor.rgb *= 1. + fade * shade;
}
#include <emissivemap_fragment>`);
  leafageShader(shader);
}

function installLandmarkSurface(material, lift) {
  material.userData.landmarkSurface = true;
  material.onBeforeCompile = shader => {
    toneAtNight(shader, lift);
    wallPatterns(shader);
  };
  material.customProgramCacheKey = () => lift ? 'landmark-tone-6' : 'landmark-finish-tone-6';
}

// Every landmark uses the same parameters, so they share one material instance.
let sharedLandmarkMaterial = null;
export function landmarkMaterial() {
  if (!sharedLandmarkMaterial) {
    sharedLandmarkMaterial = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.78, side: THREE.DoubleSide });
    // The ?night=2 tone and dark-finish lift; a no-op (nightTone 0) in the default look.
    installLandmarkSurface(sharedLandmarkMaterial, true);
  }
  return sharedLandmarkMaterial;
}

const finishes = new Map();
function finishMaterial(name) {
  if (!name) return landmarkMaterial();
  if (!finishes.has(name)) {
    const material = new THREE.MeshStandardMaterial({
      vertexColors: true, roughness: 1, side: THREE.DoubleSide,
      map: name === 'marking' ? null : streetTexture(name),
    });
    material.shadowSide = THREE.BackSide;
    // The ?night=2 tone only: a textured finish (deck asphalt, paving) stays as dark as the streets around it.
    installLandmarkSurface(material, false);
    finishes.set(name, material);
  }
  return finishes.get(name);
}

// One highlight clone per shared base material. Selection swaps the mesh to the
// clone instead of tinting the shared instance, which would tint every landmark.
const highlights = new WeakMap();
function highlightFor(material) {
  let highlight = highlights.get(material);
  if (!highlight) {
    highlight = material.clone();
    highlight.onBeforeCompile = material.onBeforeCompile;
    highlight.customProgramCacheKey = material.customProgramCacheKey.bind(material);
    highlight.emissive.setHex(LANDMARK_HIGHLIGHT_EMISSIVE);
    highlights.set(material, highlight);
  }
  return highlight;
}

export function setLandmarkHighlight(object, on) {
  if (on) {
    if (object.userData.unhighlightedMaterial) return;
    object.userData.unhighlightedMaterial = object.material;
    object.material = Array.isArray(object.material) ? object.material.map(highlightFor) : highlightFor(object.material);
  } else if (object.userData.unhighlightedMaterial) {
    object.material = object.userData.unhighlightedMaterial;
    delete object.userData.unhighlightedMaterial;
  }
}

// Each assembled landmark has one draw call and one picking target. `mesh` is meshArrays(part) of a mesh part.
function geometryForPart(part, mesh) {
  let geometry;
  switch (part.kind) {
    case 'fascia-letters':
      geometry = fasciaLetters(part.text, part.height);
      break;
    case 'mesh':
      geometry = new THREE.BufferGeometry();
      geometry.setAttribute('position', new THREE.Float32BufferAttribute(mesh.xyz, 3));
      geometry.setIndex(new THREE.BufferAttribute(mesh.index, 1));
      break;
    case 'beam': {
      const start = new THREE.Vector3(...part.start);
      const end = new THREE.Vector3(...part.end);
      const direction = end.clone().sub(start);
      const length = direction.length();
      if (!length) return null;
      geometry = new THREE.CylinderGeometry(part.radius, part.radius, length, part.sides);
      geometry.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(
        new THREE.Vector3(0, 1, 0), direction.divideScalar(length)));
      const midpoint = start.lerp(end, 0.5);
      geometry.translate(midpoint.x, midpoint.y, midpoint.z);
      break;
    }
    case 'box':
      geometry = new THREE.BoxGeometry(...part.size);
      break;
    case 'cylinder':
      geometry = new THREE.CylinderGeometry(part.top, part.bottom, part.height, part.sides);
      break;
    case 'sphere':
      geometry = new THREE.SphereGeometry(0.5, part.sides, Math.max(4, Math.ceil(part.sides / 2)));
      geometry.scale(...part.size);
      break;
    default:
      throw new Error(`Unsupported architectural part: ${part.kind}`);
  }
  if (part.yaw) geometry.rotateY(part.yaw);
  if (part.center) geometry.translate(...part.center);
  return geometry;
}

// Values of the `masonry` attribute (the joints are drawn by the material above).
const PATTERNS = {brick: 1, timber: 2, timber_upright: 3, timber_rise: 4, timber_fall: 5, ...LEAF_PATTERNS};
const cornerPoints = (points, faces) => {
  const out = new Float64Array(3 * faces.length);
  for (let i = 0; i < faces.length; i++) for (let k = 0; k < 3; k++) out[3 * i + k] = points[3 * faces[i] + k];
  return out;
};

const cornerLights = (lights, faces) => {
  const out = new Float32Array(4 * faces.length);
  for (let i = 0; i < faces.length; i++) for (let k = 0; k < 4; k++) out[4 * i + k] = lights[4 * faces[i] + k];
  return out;
};

// A hand-authored mesh may reuse a vertex across a corner or roof edge. Averaging the
// normals there would skew the joint spacing or make the wall fail the vertical test.
// The recipe surface batches already use distinct vertices per face and stay indexed.
function sharesCrease(points, index) {
  const normals = new Float64Array(points.count * 3), known = new Uint8Array(points.count);
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), normal = new THREE.Vector3();
  for (let i = 0; i < index.count; i += 3) {
    a.fromBufferAttribute(points, index.getX(i));
    b.fromBufferAttribute(points, index.getX(i + 1));
    c.fromBufferAttribute(points, index.getX(i + 2));
    THREE.Triangle.getNormal(a, b, c, normal);
    for (let j = i; j < i + 3; j++) {
      const v = index.getX(j), n = 3 * v;
      if (known[v] && normals[n] * normal.x + normals[n + 1] * normal.y + normals[n + 2] * normal.z < .99999) return true;
      known[v] = 1;
      normals[n] = normal.x; normals[n + 1] = normal.y; normals[n + 2] = normal.z;
    }
  }
  return false;
}

// THREE.BufferGeometry.computeVertexNormals for an indexed geometry, number for number (the sums are in single precision),
// without a method call per coordinate.
function vertexNormals(p, index) {
  const normals = new Float32Array(p.length);
  for (let i = 0; i < index.length; i += 3) {
    const a = 3 * index[i], b = 3 * index[i + 1], c = 3 * index[i + 2];
    const cx = p[c] - p[b], cy = p[c + 1] - p[b + 1], cz = p[c + 2] - p[b + 2];
    const ax = p[a] - p[b], ay = p[a + 1] - p[b + 1], az = p[a + 2] - p[b + 2];
    const x = cy * az - cz * ay, y = cz * ax - cx * az, z = cx * ay - cy * ax;
    normals[a] += x; normals[a + 1] += y; normals[a + 2] += z;
    normals[b] += x; normals[b + 1] += y; normals[b + 2] += z;
    normals[c] += x; normals[c + 1] += y; normals[c + 2] += z;
  }
  for (let i = 0; i < normals.length; i += 3) {
    const x = normals[i], y = normals[i + 1], z = normals[i + 2], scale = 1 / (Math.sqrt(x * x + y * y + z * z) || 1);
    normals[i] = x * scale; normals[i + 1] = y * scale; normals[i + 2] = z * scale;
  }
  return normals;
}

// The element size in metres (landmark-elements.js) behind each triangle of one part's piece: a number when the whole part
// is one element, else a Float64Array with one size per triangle (a mesh part is judged per connected component).
function partSizes(part, mesh, piece, triangles) {
  if (part.kind === 'mesh' && !part.light) {
    const {triangleElement, sizes} = meshElements(mesh.xyz, mesh.index);
    const out = new Float64Array(triangles).fill(Infinity);
    for (let t = 0; t < triangles; t++) if (triangleElement[t] >= 0) out[t] = sizes[triangleElement[t]];
    return out;
  }
  // A sign is one thing: its letters stay together at every distance, however thin their strokes.
  if (part.light) return Infinity;
  const points = piece.getAttribute('position');
  return (part.kind === 'fascia-letters' ? orientedSecondExtent(points.array, points.count) : partElementSize(part)) ?? Infinity;
}

// Compute part (worker-safe): the geometry and the finish of each material group, in order (null is the
// shared landmark material). Make part: assembleLandmark, or tile-build.js with landmarkMaterials.
// `dropBelow` (metres, HLOD parents): parts whose largest dimension is below it are left out.
// `tiers` (leaf landmarks, scene setting geometry.landmark_tiers): also returns `tiers: {counts}`, the triangles of each
// detail tier (landmark-tiers.js, base first), and writes the index base-first, tier by tier. The vertices, normals and
// everything else are unchanged. A model with finishes (textured) is all base; `tiers` is null when nothing is below the base.
export function landmarkGeometry(spec, project, baseAt, uvOrigin = [0, 0], {dropBelow = 0, tiers = false} = {}) {
  const [originX, originZ] = project(spec.origin);
  const textured = spec.parts.some(p => p.street_finish);
  const lit = spec.parts.some(p => p.illumination || p.light);
  const roles = {'window':1,'cool wash':2,'warm wash':3,'warm aperture':4};
  const tierSizes = tiers && !textured ? (Array.isArray(tiers) ? tiers : LANDMARK_TIER_SIZES) : null;
  // The pieces first, so that every array below is made once, at its size.
  const pieces = [], byFinish = new Map();
  let vertices = 0, corners = 0;
  for (const part of spec.parts) {
    const mesh = part.kind === 'mesh' ? meshArrays(part) : null;
    const piece = geometryForPart(part, mesh);
    if (!piece) continue;
    if (dropBelow && !part.light) {
      piece.computeBoundingBox();
      const size = piece.boundingBox.getSize(new THREE.Vector3());
      if (Math.max(size.x, size.y, size.z) < dropBelow) {
        piece.dispose();
        continue;
      }
    }
    const points = piece.getAttribute('position'), faces = piece.getIndex()?.array ?? null, length = faces ? faces.length : points.count;
    const pattern = PATTERNS[part.pattern] ?? 0;
    // `samples` (one per vertex of a mesh part) keeps each pane of a merged glass mesh lit or dark as a whole.
    let source = points.array, index = faces, samples = lit && !part.center ? mesh?.samples ?? null : null;
    // An HLOD parent shows a faltering sign steadily lit.
    let light = part.light ? lightOf(part.light, points.count, dropBelow > 0) : null;
    if (pattern && !isLeafage(pattern) && mesh && sharesCrease(points, piece.getIndex())) {
      [source, samples] = [cornerPoints(source, faces), samples && cornerPoints(samples, faces)];
      if (light?.length > 4) light = cornerLights(light, faces);
      index = null;
    }
    const count = source.length / 3;
    const entry = {part, source, index, samples, light, pattern, count, length, offset: vertices,
      size: tierSizes ? partSizes(part, mesh, piece, length / 3) : null};
    const finish = part.street_finish;
    if (!byFinish.has(finish)) byFinish.set(finish, []);
    byFinish.get(finish).push(entry);
    pieces.push(entry);
    vertices += count;
    corners += length;
    piece.dispose();
  }
  const positions = new Float32Array(3 * vertices), colors = new Float32Array(3 * vertices), masonry = new Uint8Array(vertices);
  const uvs = textured ? new Float32Array(2 * vertices) : null, illumination = lit ? new Float32Array(4 * vertices) : null;
  for (const {part, source, samples, light, pattern, count, offset} of pieces) {
    masonry.fill(pattern, offset, offset + count);
    const color = new THREE.Color(surface[part.street_finish] ?? part.color), role = roles[part.illumination] || 0;
    for (let i = 0, v = offset; i < count; i++, v++) {
      const x = source[3 * i] + originX, z = source[3 * i + 2] + originZ;
      positions[3 * v] = x; positions[3 * v + 1] = source[3 * i + 1] + baseAt(x, z); positions[3 * v + 2] = z;
      colors[3 * v] = color.r; colors[3 * v + 1] = color.g; colors[3 * v + 2] = color.b;
      if (light) {
        const l = light.length > 4 ? 4 * i : 0;
        for (let k = 0; k < 4; k++) illumination[4 * v + k] = light[l + k];
      } else if (lit) {
        const from = part.center || samples || source, at = part.center ? 0 : 3 * i;
        illumination[4 * v] = role;
        illumination[4 * v + 1] = from[at]; illumination[4 * v + 2] = from[at + 1]; illumination[4 * v + 3] = from[at + 2];
      }
      if (textured) { uvs[2 * v] = (x + uvOrigin[0]) / 1.5; uvs[2 * v + 1] = (z + uvOrigin[1]) / 1.5; }
    }
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
  geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));
  // Keep the vertex layout identical so plain and patterned landmarks batch together.
  geometry.setAttribute('masonry', new THREE.BufferAttribute(masonry, 1));
  if (lit) geometry.setAttribute('nightSurface', new THREE.BufferAttribute(illumination, 4));
  if (textured) geometry.setAttribute('uv', new THREE.BufferAttribute(uvs, 2));
  // 65535 restarts a primitive, so an index that would hold it is written in 32 bits, as THREE.BufferGeometry.setIndex does.
  const Index = vertices > 65535 ? Uint32Array : Uint16Array;
  const order = new Index(corners), finishes = [], sizeOf = tierSizes ? new Float64Array(corners / 3) : null;
  let at = 0;
  for (const [name, entries] of byFinish) {
    const start = at;
    for (const {index, length, offset, size} of entries) {
      if (typeof size === 'number') sizeOf.fill(size, at / 3, (at + length) / 3);
      else if (size) sizeOf.set(size, at / 3);
      for (let i = 0; i < length; i++) order[at++] = offset + (index ? index[i] : i);
    }
    if (textured) geometry.addGroup(start, at - start, finishes.length);
    finishes.push(name ?? null);
  }
  geometry.setIndex(new THREE.BufferAttribute(order, 1));
  const normals = vertexNormals(positions, order);
  roundLeafage(positions, normals, colors, pieces.filter(p => isLeafage(p.pattern)).map(p => [p.offset, p.offset + p.count]));
  geometry.setAttribute('normal', new THREE.BufferAttribute(normals, 3));
  if (!tierSizes) return {geometry, finishes: textured ? finishes : null};
  // The normals are summed in the original triangle order above, so they do not depend on the tiers; only the index changes.
  // A model keeps its own largest elements whatever their absolute size: everything at least LANDMARK_BASE_SHARE of the
  // model's largest element is base, so a small memorial made only of small pieces never loses its body far away.
  let largest = 0;
  for (const size of sizeOf) if (Number.isFinite(size) && size > largest) largest = size;
  const tierOf = new Uint8Array(sizeOf.length), counts = new Array(tierSizes.length + 1).fill(0);
  for (let t = 0; t < tierOf.length; t++) {
    tierOf[t] = sizeOf[t] >= largest * LANDMARK_BASE_SHARE ? 0 : tierOfSize(sizeOf[t], tierSizes);
    counts[tierOf[t]]++;
  }
  if (counts[0] === tierOf.length || tierOf.length * 3 !== order.length) return {geometry, finishes: null, tiers: null};
  const starts = [], sorted = new Index(order.length);
  let run = 0;
  for (const count of counts) { starts.push(run); run += count * 3; }
  for (let t = 0; t < tierOf.length; t++) {
    const to = starts[tierOf[t]];
    starts[tierOf[t]] += 3;
    sorted[to] = order[3 * t]; sorted[to + 1] = order[3 * t + 1]; sorted[to + 2] = order[3 * t + 2];
  }
  geometry.setIndex(new THREE.BufferAttribute(sorted, 1));
  return {geometry, finishes: null, tiers: {counts, sizes: tierSizes}};
}

// Repeated ground details share the complete, coloured prototype. A large enclosure can extend far
// beyond its owner tile, so cull its instances in small groups. Sample ground once per rigid model.
// Optional: `far` ({parts, beyond_m}) is a plainer prototype for the groups farther away, `cell_m` the size of a group,
// `reach_m` how far it is drawn at all, `tints` colours that the eighth number of a placement picks from.
export function landmarkInstances(part, [ox, oz], elevation) {
  const prototype = model => {
    const {geometry} = landmarkGeometry(model, () => [0, 0], () => 0);
    geometry.computeBoundingBox();
    return geometry;
  };
  const geometry = prototype(part), far = part.far ? prototype(part.far) : null;
  const size = part.cell_m ?? 240, tints = part.tints?.map(hex => new THREE.Color(hex));
  const cells = new Map(), matrix = new THREE.Matrix4(), rotation = new THREE.Euler(), scale = new THREE.Vector3();
  const bounds = new THREE.Box3();
  for (const [dx, dz, yaw, sx, sy, sz, lean, tint = 0] of part.placements) {
    const key = Math.round(dx / size) + ',' + Math.round(dz / size);
    if (!cells.has(key)) cells.set(key, {matrices: [], colors: [], box: new THREE.Box3()});
    const cell = cells.get(key), x = ox + dx, z = oz + dz;
    matrix.makeRotationFromEuler(rotation.set(0, yaw, lean, 'YXZ')).scale(scale.set(sx, sy, sz));
    matrix.setPosition(x, elevation(x, z), z);
    matrix.toArray(cell.matrices, cell.matrices.length);
    if (tints) tints[tint].toArray(cell.colors, cell.colors.length);
    cell.box.union(bounds.copy(geometry.boundingBox).applyMatrix4(matrix));
  }
  const instances = Array.from(cells.values(), ({matrices, colors, box}) => ({
    matrices: new Float32Array(matrices), ...(tints ? {colors: new Float32Array(colors)} : {}), bounds: [...box.min.toArray(), ...box.max.toArray()],
  }));
  return {geometry, far, beyond: part.far?.beyond_m, reach: part.reach_m, instances};
}

// What is left of repeated models beyond their reach: a flat patch for each place, as large as the model's own top and in
// the mean colour of it, all in one geometry that joins the tile's landmark batch. So a burial ground of thousands of graves
// keeps its rows from high above for two triangles a grave and no draw of its own. The patch lies just under the
// model's largest top face, inside the stone: the model covers it near by, and nothing has to be switched when it goes.
// Only for repeats that name a plainer model and a reach: those that are drawn far enough to be missed.
const PATCH_UNDER_M = 0.04, PATCH_SHARE = 0.94, PATCH_AREA_M2 = 1;
export function distantPatches(parts, [ox, oz], elevation, {dropBelow = 0} = {}) {
  const places = [];
  let count = 0;
  for (const part of parts) {
    if (part.kind !== 'instances' || !part.far || !part.reach_m) continue;
    const patch = topPatch(landmarkGeometry(part, () => [0, 0], () => 0).geometry);
    if (!patch || (patch.x1 - patch.x0) * (patch.z1 - patch.z0) < PATCH_AREA_M2 || Math.max(patch.x1 - patch.x0, patch.z1 - patch.z0) < dropBelow) continue;
    places.push([part, patch]);
    count += part.placements.length;
  }
  if (!count) return null;
  const positions = new Float32Array(12 * count), normals = new Float32Array(12 * count), colors = new Float32Array(12 * count);
  const Index = 4 * count > 65535 ? Uint32Array : Uint16Array, index = new Index(6 * count), color = new THREE.Color();
  let n = 0;
  for (const [part, {x0, z0, x1, z1, y, tone}] of places) {
    const tints = part.tints?.map(hex => new THREE.Color(hex));
    for (const [dx, dz, yaw, sx, sy, sz, , tint = 0] of part.placements) {
      const x = ox + dx, z = oz + dz, height = elevation(x, z) + y * sy, cos = Math.cos(yaw), sin = Math.sin(yaw);
      color.copy(tone);
      if (tints) color.multiply(tints[tint]);
      [[x0, z0], [x0, z1], [x1, z1], [x1, z0]].forEach(([u, w], k) => {
        const v = 12 * n + 3 * k;
        positions[v] = x + cos * u * sx + sin * w * sz;
        positions[v + 1] = height;
        positions[v + 2] = z - sin * u * sx + cos * w * sz;
        normals[v + 1] = 1;
        color.toArray(colors, v);
      });
      index.set([0, 1, 2, 0, 2, 3].map(k => 4 * n + k), 6 * n);
      n++;
    }
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
  geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));
  geometry.setAttribute('masonry', new THREE.BufferAttribute(new Uint8Array(4 * count), 1));
  geometry.setAttribute('normal', new THREE.BufferAttribute(normals, 3));
  geometry.setIndex(new THREE.BufferAttribute(index, 1));
  // In the first detail tier (landmark-tiers.js), which is always drawn.
  return {geometry, tiers: {counts: [2 * count, ...LANDMARK_TIER_SIZES.map(() => 0)], sizes: LANDMARK_TIER_SIZES}};
}

// The largest level face of a small model as a rectangle a little inside it, and the mean colour of everything that faces up.
function topPatch(geometry) {
  const {position, color} = geometry.attributes, index = geometry.index.array, levels = new Map(), tone = [0, 0, 0];
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), box = new THREE.Box3();
  let up = 0;
  for (let i = 0; i < index.length; i += 3) {
    a.fromBufferAttribute(position, index[i]); b.fromBufferAttribute(position, index[i + 1]); c.fromBufferAttribute(position, index[i + 2]);
    const area = ((b.z - a.z) * (c.x - a.x) - (b.x - a.x) * (c.z - a.z)) / 2;     // as seen from above
    if (area <= 1e-6) continue;
    up += area;
    tone[0] += area * color.getX(index[i]); tone[1] += area * color.getY(index[i]); tone[2] += area * color.getZ(index[i]);
    if (Math.max(a.y, b.y, c.y) - Math.min(a.y, b.y, c.y) > 0.02) continue;
    const key = Math.round(a.y * 50);
    if (!levels.has(key)) levels.set(key, {area: 0, box: new THREE.Box3()});
    const level = levels.get(key);
    level.area += area;
    for (const corner of [a, b, c]) level.box.expandByPoint(corner);
  }
  let best = null;
  for (const level of levels.values()) if (!best || level.area > best.area) best = level;
  if (!best) return null;
  box.copy(best.box);
  const inset = [box.max.x - box.min.x, box.max.z - box.min.z].map(size => size * (1 - PATCH_SHARE) / 2);
  return {x0: box.min.x + inset[0], x1: box.max.x - inset[0], z0: box.min.z + inset[1], z1: box.max.z - inset[1], y: box.min.y - PATCH_UNDER_M,
    tone: new THREE.Color().fromArray(tone.map(sum => sum / up))};
}

// Materials for landmarkGeometry's finishes, created in group order as assembleLandmark always did.
export function landmarkMaterials(finishes) {
  return finishes ? finishes.map(finishMaterial) : landmarkMaterial();
}

export function assembleLandmark(spec, project, baseAt) {
  const {geometry, finishes} = landmarkGeometry(spec, project, baseAt);
  const mesh = new THREE.Mesh(geometry, landmarkMaterials(finishes));
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  mesh.userData.architecture = spec;
  return mesh;
}

// Only meshes with authored luminous surfaces use this program. One material variant is shared
// by every feature using the same base finish. Profile and stable seed are constant vertex attributes.
const nightMaterials = new WeakMap();
function architecturalLightMaterial(base) {
  if (nightMaterials.has(base)) return nightMaterials.get(base);
  const mat = base.clone();
  mat.onBeforeCompile = shader => {
    shader.uniforms.windowProfiles = activityMap;
    shader.uniforms.windowNight = darkness;
    shader.uniforms.lampFalter = lampFalter;
    shader.vertexShader = 'attribute vec4 nightSurface; attribute vec2 buildingKey; varying vec4 vNightSurface; flat varying vec2 vBuildingKey;\n'+
      shader.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvNightSurface=nightSurface; vBuildingKey=buildingKey;');
    shader.fragmentShader = workplaceLight + '\nuniform sampler2D windowProfiles; uniform float windowNight; uniform float lampFalter; varying vec4 vNightSurface; flat varying vec2 vBuildingKey;\n'+
      shader.fragmentShader.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
float role = vNightSurface.x;
vec3 glow = vec3(0.);
if (role > 9.5) {
  // Steady lights and lit parts (part-light.js): 10 plus the share that goes out while a sign falters.
  glow = vNightSurface.yzw * (1. - clamp(role - 10., 0., 1.) * (1. - lampFalter));
} else if (role > 7.5) {
  // Curtain walls have no separate panes. The wall tangent, storey and
  // orientation are constant in model space, independent of the camera.
  vec2 grid = vNightSurface.yz;
  vec2 shares = texelFetch(windowProfiles,ivec2(int(vBuildingKey.x),0),0).rg;
  float chance = grid.y < 1. ? shares.g : shares.r;
  vec2 cell = floor(grid);
  uvec3 h = uvec3(ivec3(ivec2(cell),int(vNightSurface.w)+int(mod(vBuildingKey.y,997.)))) * 1664525u + 1013904223u;
  h.x += h.y*h.z; h.y += h.z*h.x; h.z += h.x*h.y;
  h ^= h >> 16u; h.x += h.y*h.z;
  float room = float(h.x >> 8u) / 16777216.;
  vec2 aa = clamp(fwidth(grid)*.5,vec2(.01),vec2(.25));
  vec2 size = vec2(.425,role>8.5 ? .5 : .325);
  vec2 pane = 1.-smoothstep(size-aa,size+aa,abs(fract(grid)-.5));
  if (role>8.5) pane.y=1.;
  vec3 tint = mix(vec3(.49,.32,.17),vec3(.24,.34,.47),room);
  tint *= .56 + .44 * fract(room * 17.);
  glow = tint * pane.x * pane.y * occupiedRoom(chance,room,cell.y,vBuildingKey.y);
} else if (role > .5 && role < 1.5) {
  vec4 profile = texelFetch(windowProfiles,ivec2(int(vBuildingKey.x),0),0);
  float fraction = vNightSurface.z < 3.2 ? profile.g : profile.r;
  vec3 cell = floor(vNightSurface.yzw / vec3(3.,3.2,3.));
  float seed = fract(sin(dot(cell,vec3(12.1,78.2,39.4))+mod(vBuildingKey.y,997.))*4375.3);
  if (profile.a >= .5 && vNightSurface.z >= 3.2)
    glow = vec3(.52,.43,.33)*(.62+.38*fract(seed*17.))*occupiedRoom(fraction,seed,cell.y,vBuildingKey.y);
  else glow = vec3(.98,.64,.34)*smoothstep(seed,seed+.035,fraction);
} else if (role > 4.5) {
  // ?night=2 washes (runtimeLighting): strength in y, height above the landmark's base in z, falloff + 4 x top in w
  // (0 even, 1 up, 2 crown, 3 signage; top in metres above the base).
  float code = mod(vNightSurface.w, 4.), top = floor(vNightSurface.w / 4.);
  float rise = code > .5 && code < 1.5 ? mix(1.,.3,smoothstep(0.,26.,vNightSurface.z)) : 1.;
  if (code > 1.5) {
    float y = vNightSurface.z - top;
    rise = code < 2.5 ? smoothstep(-max(7., top*.12), -max(5., top*.1), y) : smoothstep(-2.6,-2.4,y)*(1.-smoothstep(-.9,-.7,y))*1.6;
  }
  vec3 tint = role < 5.5 ? vec3(.62,.76,1.) : role < 6.5 ? vec3(1.,.76,.5) : vec3(.95,.92,.86);
  glow = (code > 2.5 ? vec3(.5) : diffuseColor.rgb) * tint * vNightSurface.y * rise * .8;
} else if (role > 1.5) {
  float wash = .48 + .22*cos(vNightSurface.z*.22);
  if (role < 2.5) glow = diffuseColor.rgb * vec3(.65,.78,1.)*wash;
  else if (role < 3.5) glow = diffuseColor.rgb * vec3(1.,.79,.55)*wash;
  else glow = vec3(.94,.49,.15);
}
// By day a pane is neither black nor flat: most rooms have a net curtain, and glass mirrors the sky or the ground.
if (role > .5 && role < 1.5 && windowNight < 1.) {
  vec3 room = floor(vNightSurface.yzw / vec3(3.,3.2,3.));
  float hung = fract(sin(dot(room,vec3(12.1,78.2,39.4))+mod(vBuildingKey.y,997.))*4375.3);
  float day = 1.-windowNight, net = hung < .3 ? .1 : mix(.22,.52,fract(hung*23.));
  diffuseColor.rgb = mix(diffuseColor.rgb, mix(vec3(.40,.41,.39),vec3(.46,.40,.31),step(.8,fract(hung*61.))), net*day);
  vec3 eye = normalize(vViewPosition), facing = normalize(normal);
  float up = dot(reflect(-eye,facing),(viewMatrix*vec4(0.,1.,0.,0.)).xyz);
  float mirror = .16+.6*pow(1.-clamp(dot(eye,facing),0.,1.),3.);
  totalEmissiveRadiance += day*mirror*mix(vec3(.10,.12,.10),mix(vec3(.52,.60,.68),vec3(.30,.44,.62),clamp(up,0.,1.)),smoothstep(-.12,.10,up));
}
totalEmissiveRadiance += windowNight*glow;`);
    toneAtNight(shader, !base.map);
    // Overlay shells also use architectural lighting, but have no landmark attributes.
    if (base.userData.landmarkSurface) wallPatterns(shader);
  };
  mat.customProgramCacheKey = () => base.customProgramCacheKey() + '|authored-building-light-11';
  nightMaterials.set(base,mat);
  return mat;
}
// Writes the feature's light profile and seed to vertices [start, end) of `keys` (buildingKey, 2 per vertex).
function writeBuildingKey(keys, feature, start, end) {
  const profile = activityIndex(windowSpec(feature.properties.buildingLight,feature.id)), seed = footprintSeed(feature.id);
  for (let i = start; i < end; i++) { keys[2*i] = profile; keys[2*i+1] = seed; }
}
// A reviewed glass finish gets a curtain grid (8) or panes along an
// existing ribbon (9). Other walls may take a wash (5-7). Never relight
// authored luminous parts, roofs or trim as office windows.
const WASH_ROLES = {cool:5, warm:6, neutral:7}, WASH_FALLOFFS = {even:0, up:1, crown:2, signage:3};
function runtimeLighting(geometry, feature, start, end) {
  const wash = feature && nightLook.profiles ? nightLook.facades.get(feature.id) ?? feature.properties?.buildingLight?.facadeWash : null;
  const workplace = feature && nightLook.profiles?.workplaces?.[feature.id];
  const bands = feature && nightLook.profiles?.steadyLights?.[feature.id];
  if (!wash && !workplace && !bands) return false;
  if (!geometry.hasAttribute('nightSurface'))
    geometry.setAttribute('nightSurface', new THREE.Float32BufferAttribute(new Float32Array(geometry.getAttribute('position').count * 4), 4));
  const surface = geometry.getAttribute('nightSurface'), position = geometry.getAttribute('position'), normal = geometry.getAttribute('normal');
  let base = Infinity, top = -Infinity;
  for (let i = start; i < end; i++) {
    base = Math.min(base, position.getY(i));
    top = Math.max(top, position.getY(i));
  }
  // The roof height from the data when known: a spire or mast would lift the model's highest vertex above it.
  const roof = feature.properties?.height_m > 0 ? Math.min(top - base, feature.properties.height_m) : top - base;
  const code = WASH_FALLOFFS[wash?.falloff] ?? 0, w = code + 4 * Math.round(Math.max(0, roof));
  const color = geometry.getAttribute('color');
  const glass = workplace?.storey_m > 0 && color && normal && new Map();
  if (glass) {
    for (const hex of workplace.glass ?? []) glass.set(new THREE.Color(hex).getHex(),8);
    for (const hex of workplace.bands ?? []) glass.set(new THREE.Color(hex).getHex(),9);
  }
  // A fixed light on a reviewed landmark finish, independent of office hours.
  const steady = bands && color && new Map(Object.entries(bands).map(([hex,rule]) =>
    [new THREE.Color(hex).getHex(), {min:rule.min_m, max:rule.max_m, glow:new THREE.Color(rule.tint)}]));
  const sample = (glass || steady) && new THREE.Color();
  for (let i = start; i < end; i++) {
    if (surface.getX(i) > 0 || (normal && normal.getY(i) > 0.6)) continue;
    const finish = sample && sample.fromBufferAttribute(color,i).getHex();
    const light = steady?.get(finish);
    if (light && position.getY(i)-base >= light.min && position.getY(i)-base <= light.max) {
      surface.setXYZW(i,10,light.glow.r,light.glow.g,light.glow.b);
      continue;
    }
    const role = glass && Math.abs(normal.getY(i)) < .4 && glass.get(finish);
    if (role) {
      const nx = normal.getX(i), nz = normal.getZ(i);
      const along = position.getX(i)*nz - position.getZ(i)*nx;
      const level = (position.getY(i)-base)/workplace.storey_m;
      surface.setXYZW(i,role,along/3,level,Math.round(Math.atan2(nz,nx)*64)+256);
    } else if (wash) surface.setXYZW(i, WASH_ROLES[wash.tint] ?? 6, Math.min(1, wash.strength ?? .7), position.getY(i) - base, w);
  }
  surface.needsUpdate = true;
  return true;
}
// A parent tile joins its landmarks to one mesh without their features, and windows need a feature to know who is at home. Lit
// parts need none: they keep shining through the same material, and the other roles stay dark as they were.
function steadyLight(mesh) {
  const surface = mesh.geometry.getAttribute('nightSurface');
  let lit = false;
  for (let i = 0; i < surface.count; i++) lit ||= surface.getX(i) > 9.5;
  if (!lit) return;
  for (let i = 0; i < surface.count; i++) if (surface.getX(i) < 9.5) surface.setX(i, 0);
  // `buildingKey` is left out: WebGL reads an absent attribute as zero, and nothing here looks at it.
  mesh.material = architecturalLightMaterial(mesh.material);
}
export function installArchitecturalLight(mesh, feature) {
  if (mesh.userData.mergedBuilding && !feature && mesh.geometry.hasAttribute('nightSurface')) return steadyLight(mesh);
  if (feature && nightLook.profiles) runtimeLighting(mesh.geometry, feature, 0, mesh.geometry.getAttribute('position').count);
  if (!mesh.geometry.hasAttribute('nightSurface') || !feature) return;
  const keys = new Float32Array(mesh.geometry.getAttribute('position').count*2);
  writeBuildingKey(keys, feature, 0, keys.length / 2);
  mesh.geometry.setAttribute('buildingKey',new THREE.BufferAttribute(keys,2));
  const variant = architecturalLightMaterial;
  mesh.material = Array.isArray(mesh.material) ? mesh.material.map(variant) : variant(mesh.material);
}

// Landmark batches (docs/MUNICIPAL.md, section 10): every landmark, memorial, overlay shell and facade
// of a tile that shares a material, vertex layout, shadow flags, viewer list and toggle flags is one draw.
// Each landmark keeps its own vertex and triangle range, in emission order, so a batch draws the same
// triangles in the same order as the single meshes did, only without the per-object state changes.
//
// Compute part (worker-safe). add(geometry, material, options): `geometry` as landmarkGeometry or a shell
// returns it (indexed or not, normals computed); `material` a material key or, with groups, one key per
// group; options.entry the landmark's entry object (shared by its pieces), the remaining options are the
// batch key. finish() returns one record per batch: geometry (indexed, bounding sphere computed), the key
// fields, entries[] and ends[] (cumulative triangles per entry, feature-ranges.js) and vertexEnds[].
//
// Detail tiers (landmark-tiers.js): add(..., {tiers: {counts, sizes}}) with the `tiers` of landmarkGeometry({tiers: true}) says
// the geometry's index is written base-first by tier. A batch with such a piece writes its index in global tier order: the
// base triangles of every piece (entry order), then tier 1 of every piece, and so on; pieces without tiers are all base. The
// vertex layout, vertexEnds and entries are the same as without tiers, `ends` stays the cumulative triangle COUNT per entry
// (no longer a range), and the record has tierSizes, tierEnds (cumulative triangles per tier) and tierEntryEnds (cumulative
// triangles per tier and entry, landmark-tiers.js), from which picking and the selection highlight find an entry's triangles.
export function createLandmarkBatches() {
  const batches = new Map();
  function add(geometry, material, {entry, castShadow = false, receiveShadow = false, list = '', assumed, lightingReceiver, bankSamples, tiers = null} = {}) {
    const index = geometry.index?.array ?? null;
    const count = index ? index.length : geometry.getAttribute('position').count;
    const pieces = Array.isArray(material) && geometry.groups.length
      ? geometry.groups.map(({start, count: length, materialIndex}) => [material[materialIndex], start, Math.min(start + length, count)])
      : [[Array.isArray(material) ? material[0] : material, 0, count]];
    const names = Object.keys(geometry.attributes).sort();
    for (const [key, start, end] of pieces) {
      if (end <= start) continue;
      const id = [list, key, names.join(','), castShadow, receiveShadow, assumed, lightingReceiver ?? '', Boolean(bankSamples)].join('|');
      if (!batches.has(id)) {
        batches.set(id, {material: key, names, castShadow, receiveShadow, list, assumed, lightingReceiver, bankSamples: Boolean(bankSamples),
          pieces: [], vertices: 0, triangles: 0, entries: [], ends: [], vertexEnds: [], tierSizes: null});
      }
      const batch = batches.get(id);
      // The vertices this piece uses, in their original order, and its index rewritten to them.
      let used, local;
      if (!index) {
        used = null;
        local = null;
      } else if (start === 0 && end === count) {
        used = null;
        local = index;
      } else {
        const remap = new Int32Array(geometry.getAttribute('position').count).fill(-1);
        for (let i = start; i < end; i++) remap[index[i]] = 0;
        let next = 0;
        used = [];
        for (let v = 0; v < remap.length; v++) if (remap[v] === 0) { remap[v] = next++; used.push(v); }
        local = new Uint32Array(end - start);
        for (let i = start; i < end; i++) local[i - start] = remap[index[i]];
      }
      const vertexCount = used ? used.length : index ? geometry.getAttribute('position').count : end - start;
      const attributes = names.map(name => {
        const attribute = geometry.getAttribute(name), size = attribute.itemSize, array = attribute.array;
        if (!used) return index ? array : array.subarray(start * size, end * size);
        const out = new array.constructor(used.length * size);
        used.forEach((v, k) => { for (let c = 0; c < size; c++) out[k * size + c] = array[v * size + c]; });
        return out;
      });
      // Cumulative triangles at the end of each tier of this piece (only for a whole, indexed geometry written by tier).
      let tierEnds = null;
      if (tiers && local && pieces.length === 1 && tiers.counts.reduce((sum, n) => sum + n, 0) * 3 === end - start) {
        let run = 0;
        tierEnds = tiers.counts.map(n => run += n);
        if (batch.tierSizes && batch.tierSizes.length !== tiers.sizes.length) throw new Error('Landmark batch with different detail tiers');
        batch.tierSizes ??= Array.from(tiers.sizes);
      }
      if (batch.entries.at(-1) !== entry) {
        batch.entries.push(entry);
        batch.ends.push(0);
        batch.vertexEnds.push(0);
      }
      batch.pieces.push({attributes, index: local, offset: batch.vertices, vertexCount, tierEnds, entry: batch.entries.length - 1});
      batch.vertices += vertexCount;
      batch.triangles += (end - start) / 3;
      batch.ends[batch.ends.length - 1] = batch.triangles;
      batch.vertexEnds[batch.vertexEnds.length - 1] = batch.vertices;
    }
  }
  function finish() {
    const records = [];
    for (const batch of batches.values()) {
      const geometry = new THREE.BufferGeometry();
      batch.names.forEach((name, k) => {
        const first = batch.pieces[0].attributes[k];
        const size = first.length / batch.pieces[0].vertexCount;
        const array = new first.constructor(batch.vertices * size);
        for (const piece of batch.pieces) array.set(piece.attributes[k], piece.offset * size);
        geometry.setAttribute(name, new THREE.BufferAttribute(array, size));
      });
      const index = new (batch.vertices > 65535 ? Uint32Array : Uint16Array)(batch.triangles * 3);
      let at = 0;
      const tiered = batch.tierSizes ? {tierSizes: batch.tierSizes, tierEnds: null, tierEntryEnds: null} : null;
      if (!tiered) {
        for (const piece of batch.pieces) {
          if (piece.index) for (let i = 0; i < piece.index.length; i++) index[at++] = piece.index[i] + piece.offset;
          else for (let i = 0; i < piece.vertexCount; i++) index[at++] = piece.offset + i;
        }
      } else {
        // Tier by tier, each tier piece by piece in entry order; a piece without tiers is all base.
        const tierCount = batch.tierSizes.length + 1, entryCount = batch.entries.length;
        tiered.tierEnds = new Uint32Array(tierCount);
        tiered.tierEntryEnds = new Uint32Array(tierCount * entryCount);
        for (let tier = 0; tier < tierCount; tier++) {
          const counts = new Float64Array(entryCount);
          for (const piece of batch.pieces) {
            const triangles = piece.index ? piece.index.length / 3 : piece.vertexCount / 3;
            const first = piece.tierEnds ? (tier ? piece.tierEnds[tier - 1] : 0) : tier ? triangles : 0;  // (empty beyond the base)
            const last = piece.tierEnds ? piece.tierEnds[tier] : triangles;
            for (let i = first * 3; i < last * 3; i++) index[at++] = (piece.index ? piece.index[i] : i) + piece.offset;
            counts[piece.entry] += last - first;
          }
          let run = tier ? tiered.tierEnds[tier - 1] : 0;
          for (let e = 0; e < entryCount; e++) tiered.tierEntryEnds[tier * entryCount + e] = run += counts[e];
          tiered.tierEnds[tier] = run;
        }
      }
      geometry.setIndex(new THREE.BufferAttribute(index, 1));
      geometry.computeBoundingSphere();
      const {material, castShadow, receiveShadow, list, assumed, lightingReceiver, bankSamples, entries, ends, vertexEnds} = batch;
      records.push({geometry, material, castShadow, receiveShadow, list, assumed, lightingReceiver, bankSamples, entries, ends, vertexEnds, ...tiered});
    }
    batches.clear();
    return records;
  }
  return {add, finish};
}

// Make part: the batch mesh. `entries` are {feature, architecture, modeledRoof} objects; picking resolves a
// hit with entryAt/featureAt like the building batches. Luminous landmarks get the night variant of the
// material and their own light profile per vertex range. A tiered batch (tierSizes, tierEnds, tierEntryEnds; see
// createLandmarkBatches) keeps them as userData.landmarkTiers; its `ends` are counts, so entryAt reads the tier tables.
export function landmarkBatchMesh({geometry, material, castShadow, receiveShadow, list, assumed, lightingReceiver, bankSamples, entries, ends, vertexEnds,
  tierSizes, tierEnds, tierEntryEnds}) {
  if (nightLook.profiles) entries.forEach((entry, i) => runtimeLighting(geometry, entry.feature, i ? vertexEnds[i - 1] : 0, vertexEnds[i]));
  if (geometry.hasAttribute('nightSurface') && entries.every(entry => entry.feature)) {
    const keys = new Float32Array(geometry.getAttribute('position').count * 2);
    entries.forEach((entry, i) => writeBuildingKey(keys, entry.feature, i ? vertexEnds[i - 1] : 0, vertexEnds[i]));
    geometry.setAttribute('buildingKey', new THREE.BufferAttribute(keys, 2));
    material = architecturalLightMaterial(material);
  }
  const mesh = new THREE.Mesh(geometry, material);
  mesh.castShadow = Boolean(castShadow);
  mesh.receiveShadow = Boolean(receiveShadow);
  const tiers = tierEnds ? {sizes: tierSizes, ends: tierEnds, entryEnds: tierEntryEnds, entryCount: entries.length} : null;
  const entryAt = tiers ? hit => entries[tieredEntryIndexAt(tierEnds, tierEntryEnds, entries.length, hit.faceIndex)]
    : hit => entries[entryIndexAt(ends, hit.faceIndex)];
  Object.assign(mesh.userData, {landmarkBatch: true, entries, ends, vertexEnds, entryAt, featureAt: hit => entryAt(hit)?.feature});
  if (tiers) mesh.userData.landmarkTiers = tiers;
  if (list === 'buildings') mesh.userData.assumed = assumed;
  if (list === 'detailed') mesh.userData.bankSamples = bankSamples;
  if (lightingReceiver) mesh.userData.lightingReceiver = lightingReceiver;
  return mesh;
}

// Selection highlight on landmark batches: a temporary mesh per batch holding only the matching entries'
// vertices and triangles (same values, same order) with the batch material's highlight clone. It is a child
// of the batch, drawn after the opaque pass's ordinary meshes (renderOrder 1), so at equal depth it covers
// exactly the selected landmark; nothing else is hidden or changed. Returns the meshes for
// clearLandmarkHighlight. Meshes that are not batches are switched with setLandmarkHighlight.
export function highlightLandmarks(meshes, match) {
  const made = [];
  for (const mesh of meshes) {
    const {landmarkBatch, entries, ends, vertexEnds, landmarkTiers} = mesh.userData;
    if (!landmarkBatch) {
      if (match(mesh.userData)) {
        setLandmarkHighlight(mesh, true);
        made.push(mesh);
      }
      continue;
    }
    const chosen = [];
    entries.forEach((entry, i) => { if (match(entry)) chosen.push(i); });
    if (!chosen.length) continue;
    const highlight = new THREE.Mesh(entryGeometry(mesh.geometry, chosen, ends, vertexEnds, landmarkTiers), highlightFor(mesh.material));
    highlight.receiveShadow = mesh.receiveShadow;
    highlight.renderOrder = 1;
    highlight.userData.landmarkHighlight = true;
    highlight.userData.entries = chosen.map(i => entries[i]);
    highlight.raycast = () => {};
    // Tile meshes set per-object state before drawing (hlod-fade.js dither); the highlight shares the batch's.
    highlight.onBeforeRender = mesh.onBeforeRender;
    mesh.add(highlight);
    highlight.updateMatrixWorld(true);
    made.push(highlight);
  }
  return made;
}

export function clearLandmarkHighlight(made) {
  for (const object of made) {
    if (!object.userData.landmarkHighlight) {
      setLandmarkHighlight(object, false);
      continue;
    }
    object.removeFromParent();
    object.geometry.dispose();
  }
}

// Vertices and triangles of the chosen entries of a landmark batch, copied into a compact geometry. It holds every triangle
// of the entries, whatever the batch draws: a tiered batch's `tiers` ({ends, entryEnds, entryCount}) say where each entry's
// triangles are (tier by tier, in the entry order of the batch), and the copy keeps that order.
export function entryGeometry(source, chosen, ends, vertexEnds, tiers = null) {
  const index = source.index.array;
  let vertices = 0, triangles = 0;
  for (const i of chosen) {
    vertices += vertexEnds[i] - (i ? vertexEnds[i - 1] : 0);
    triangles += ends[i] - (i ? ends[i - 1] : 0);
  }
  const geometry = new THREE.BufferGeometry();
  for (const [name, attribute] of Object.entries(source.attributes)) {
    const size = attribute.itemSize, array = new attribute.array.constructor(vertices * size);
    let at = 0;
    for (const i of chosen) {
      const first = i ? vertexEnds[i - 1] : 0;
      array.set(attribute.array.subarray(first * size, vertexEnds[i] * size), at);
      at += (vertexEnds[i] - first) * size;
    }
    geometry.setAttribute(name, new THREE.BufferAttribute(array, size, attribute.normalized));
  }
  const out = new (vertices > 65535 ? Uint32Array : Uint16Array)(triangles * 3);
  let at = 0;
  if (tiers) {
    // Tier by tier, the chosen entries in batch order inside each tier; vertex ranges are those of the entries.
    const starts = new Map();
    let offset = 0;
    for (const i of chosen) { starts.set(i, offset); offset += vertexEnds[i] - (i ? vertexEnds[i - 1] : 0); }
    const wanted = new Set(chosen);
    for (let tier = 0; tier < tiers.ends.length; tier++) {
      for (let i = 0; i < tiers.entryCount; i++) {
        if (!wanted.has(i)) continue;
        const first = i ? vertexEnds[i - 1] : 0, shift = starts.get(i) - first;
        const [t0, t1] = tieredEntryRange(tiers.ends, tiers.entryEnds, tiers.entryCount, i, tier);
        for (let k = t0 * 3; k < t1 * 3; k++) out[at++] = index[k] + shift;
      }
    }
  } else {
    let offset = 0;
    for (const i of chosen) {
      const first = i ? vertexEnds[i - 1] : 0;
      const [t0, t1] = entryTriangles(ends, i);
      for (let k = t0 * 3; k < t1 * 3; k++) out[at++] = index[k] - first + offset;
      offset += vertexEnds[i] - first;
    }
  }
  geometry.setIndex(new THREE.BufferAttribute(out, 1));
  geometry.boundingSphere = source.boundingSphere?.clone() ?? null;
  return geometry;
}
