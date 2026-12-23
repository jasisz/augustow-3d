// Lamps of a town without a register (manifest `streetLamps`, docs/BUILD.md): a few kinds of lamp repeated over all its
// streets. Each kind is one merged geometry, so a tile draws one instanced mesh for a kind instead of one for every form
// of its parts. The parts are those of street-lighting.js.
import * as THREE from 'three';
import {lampParts} from './street-lighting.js';
import {thinVisible} from './thin-visibility.js';

const POST_M = 0.17;
const forms = {
  pole: new THREE.CylinderGeometry(0.34, 0.55, 1, 6, 1, true),
  round: new THREE.CylinderGeometry(0.5, 0.5, 1, 6),
  shade: new THREE.CylinderGeometry(0.23, 0.5, 1, 8),
  lens: new THREE.SphereGeometry(0.5, 8, 5),
};
const kinds = new Map();
const turn = degrees => ((degrees % 360) + 360) % 360;

// The kind of a lamp: everything but its place and the way it faces.
export function lampKind({properties: p}) {
  const aim = p.heads[0]?.bearing ?? 0;
  const heads = p.heads.map(h => ({...h, bearing: turn(h.bearing - aim)}));
  const key = JSON.stringify([p.style, p.height, p.material, heads.map(h => [h.bearing, h.mountHeight, h.kelvin])]);
  if (!kinds.has(key)) kinds.set(key, mergeParts({...p, heads, streetBearing: 0, standing_m: undefined}));
  return {geometry: kinds.get(key), aim};
}

function mergeParts(properties) {
  const position = [], normal = [], color = [], lit = [], index = [];
  const v = new THREE.Vector3(), m = new THREE.Matrix3(), tone = new THREE.Color();
  const place = {project: () => [0, 0], elevation: () => -0.16, decks: []};  // the foot at the origin
  lampParts({geometry: {coordinates: [0, 0]}, properties}, place, (form, tint, isLit, matrix) => {
    const source = forms[form], first = position.length / 3;
    m.getNormalMatrix(matrix);
    tone.set(tint);
    for (let i = 0; i < source.attributes.position.count; i++) {
      position.push(...v.fromBufferAttribute(source.attributes.position, i).applyMatrix4(matrix));
      normal.push(...v.fromBufferAttribute(source.attributes.normal, i).applyMatrix3(m).normalize());
      color.push(tone.r, tone.g, tone.b);
      lit.push(isLit ? 1 : 0);
    }
    for (const i of source.index.array) index.push(first + i);
  }, () => {});
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.Float32BufferAttribute(position, 3));
  geometry.setAttribute('normal', new THREE.Float32BufferAttribute(normal, 3));
  geometry.setAttribute('color', new THREE.Float32BufferAttribute(color, 3));
  geometry.setAttribute('lit', new THREE.Float32BufferAttribute(lit, 1));
  geometry.setIndex(index);
  geometry.computeBoundingSphere();
  return geometry;
}

// Post and glass in one material: the glass is pale by day and shines with `intensity` at night.
export function lampKindMaterial(intensity) {
  const material = new THREE.MeshStandardMaterial({roughness: 0.6, metalness: 0.15, vertexColors: true});
  material.onBeforeCompile = shader => {
    shader.uniforms.streetPower = intensity;
    shader.vertexShader = 'attribute float lit; varying float vLit;\n' +
      shader.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vLit = lit;');
    shader.fragmentShader = 'uniform float streetPower; varying float vLit;\n' + shader.fragmentShader
      .replace('#include <color_fragment>',
        '#include <color_fragment>\n vec3 glass = diffuseColor.rgb; diffuseColor.rgb = mix(glass, mix(vec3(0.65, 0.65, 0.58), glass, streetPower), vLit);')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += glass * vLit * streetPower * 4.0;');
  };
  return material;
}

// The lamps of one tile, `foot(f)` their ground point [x, y, z] in the world.
export function lampKindMeshes(lamps, foot, material) {
  const batches = new Map();
  for (const f of lamps) {
    if (f.properties.style === 'unresolved-mount') continue;
    const {geometry, aim} = lampKind(f);
    if (!batches.has(geometry)) batches.set(geometry, []);
    batches.get(geometry).push([f, aim]);
  }
  const matrix = new THREE.Matrix4();
  return [...batches].map(([geometry, items]) => {
    const mesh = new THREE.InstancedMesh(geometry, material, items.length);
    items.forEach(([f, aim], i) => mesh.setMatrixAt(i, matrix.makeRotationY(-aim * Math.PI / 180).setPosition(...foot(f))));
    mesh.userData.featureAt = hit => items[hit.instanceId][0];
    mesh.name = 'Lamps';
    mesh.computeBoundingSphere();
    return mesh;
  });
}

// Posts are hidden where they are too thin to see: the points of lamp-points.js show the lights there.
export function hideThinLamps(meshes, camera, minPixels) {
  for (const mesh of meshes) {
    const {center, radius} = mesh.boundingSphere;
    mesh.visible = thinVisible({
      distance: Math.max(0, camera.position.distanceTo(center) - radius), viewportHeight: camera.userData.viewportHeight,
      fovDegrees: camera.fov, widthM: POST_M, minPixels, visible: mesh.visible,
    });
  }
}
