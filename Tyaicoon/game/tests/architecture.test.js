import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from 'three';
import {setNightLook} from '../src/building-light.js';
import {distantPatches, landmarkInstances, installArchitecturalLight, assembleLandmark, landmarkMaterial, setLandmarkHighlight,
  highlightLandmarks, clearLandmarkHighlight, LANDMARK_HIGHLIGHT_EMISSIVE} from '../src/architecture.js';
import {computeTile, transferables} from '../src/geometry.js';
import {parentInfo} from '../src/hlod.js';
import {parentOutput, encodeBaked, decodeBaked} from '../src/hlod-bake.js';
import {fadePartner} from '../src/hlod-fade.js';
import {createSharedResources, makeParent, makeTile} from '../src/tile-build.js';

// The shell material builds a canvas texture; Node has no DOM, so provide a minimal canvas.
globalThis.document ??= {
  createElement: () => ({width: 0, height: 0, getContext: () => new Proxy({}, {get: () => () => {}, set: () => true})}),
};
const {shellMaterial, frontageMaterial} = await import('../src/roof-plans.js');

const project = ([x, z]) => [x, z];
const spec = (target, origin) => ({target, origin, parts: [
  {kind: 'box', size: [4, 6, 4], center: [0, 3, 0], color: '#a05040'},
  {kind: 'cylinder', top: 1, bottom: 1.5, height: 3, sides: 8, center: [0, 7.5, 0], color: '#406080'},
]});

const facade = {
  kind: 'mesh', color: '#a05040', pattern: 'brick',
  vertices: [[0,0,0], [3,0,4], [3,6,4], [0,6,0], [0,6,0], [3,6,4], [1.5,8,2]],
  faces: [[0,1,2], [0,2,3], [4,5,6]],
};
const boards = {kind: 'box', color: '#a05040', center: [0,3,-2], size: [3,6,4], pattern: 'timber'};
const pane = {kind: 'box', color: '#406080', center: [0,3,.1], size: [1,2,.1], illumination: 'window'};

function shaderFor(material) {
  const shader = {...THREE.ShaderLib.standard, uniforms: {}};
  material.onBeforeCompile(shader);
  return shader;
}

test('one material shades brick meshes and timber boxes without changing plain parts or night roles', () => {
  const mesh = assembleLandmark({origin: [10, 5], parts: [facade, boards, pane]}, project, () => 2);
  const {masonry, nightSurface, position} = mesh.geometry.attributes;
  assert.equal(mesh.material, landmarkMaterial());
  assert.equal(mesh.geometry.groups.length, 0);
  assert.equal(masonry.count, position.count);
  assert.equal(masonry.normalized, false);
  assert.deepEqual([...masonry.array], [...Array(7).fill(1), ...Array(24).fill(2), ...Array(24).fill(0)]);
  for (let i = 0; i < position.count; i++) assert.equal(nightSurface.getX(i), i < 31 ? 0 : 1);
  const base = mesh.material;
  installArchitecturalLight(mesh, {id: 'house', properties: {}});
  const lit = mesh.material;
  assert.notEqual(base.customProgramCacheKey(), lit.customProgramCacheKey());
  setLandmarkHighlight(mesh, true);
  assert.equal(mesh.material.customProgramCacheKey(), lit.customProgramCacheKey());
  for (const material of [base, lit, mesh.material, fadePartner(lit)]) {
    const {vertexShader, fragmentShader, uniforms} = shaderFor(material);
    assert.match(vertexShader, /vMasonry = masonry/);
    assert.match(vertexShader, /vWallPosition = .*modelMatrix/);
    assert.match(fragmentShader, /abs\(vWallNormal.y\)/);
    assert.match(fragmentShader, /fwidth\(row\)/);
    assert.equal(fragmentShader.match(/float wallLine\(/g).length, 1);
    assert.ok(uniforms.nightTone);
    if (material !== base) assert.match(fragmentShader, /windowNight\*glow/);
  }
  setLandmarkHighlight(mesh, false);
});

test('a patterned wall sharing its top edge with a roof keeps separate face normals and light samples', () => {
  const vertices = [[0,0,0], [4,0,0], [0,4,0], [4,4,0], [0,4,-4], [4,4,-4]];
  const faces = [[0,1,2], [2,1,3], [2,3,4], [4,3,5]];
  const part = {...facade, vertices, faces, illumination: 'warm wash', samples: vertices};
  const {geometry} = assembleLandmark({origin: [10,5], parts: [part]}, project, () => 2);
  const {normal, nightSurface, masonry} = geometry.attributes;
  faces.flat().forEach((source, i) => {
    const v = geometry.index.getX(i);
    assert.equal(normal.getY(v), i < 6 ? 0 : 1);
    assert.equal(masonry.getX(v), 1);
    assert.deepEqual([...nightSurface.array.slice(4*v, 4*v + 4)], [3, ...vertices[source]]);
  });
});

test('worker transfer, batched highlights and baked parents retain the same wall patterns', async t => {
  const tile = {
    version: 3, column: 0, row: 0, bbox: [0,-.001,.001,0], geography: [],
    buildings: ['plain', 'mixed'].map(id => ({id, properties: {height_m: 6, height_status: 'Synthetic'}})),
    architecture: [
      {target: 'plain', origin: [.0001,-.0002], parts: [pane]},
      {target: 'mixed', origin: [.0002,-.0003], parts: [facade, boards, pane]},
    ],
  };
  const shared = createSharedResources({origin: [0,0], tile_size_m: 125, bbox: tile.bbox});
  const computed = computeTile(tile, shared.info);
  const received = structuredClone(computed, {transfer: [...transferables(computed)]});
  const leaf = makeTile(received, tile, shared);
  t.after(() => { leaf.dispose(); shared.dispose(); });
  assert.equal(leaf.buildingBatches.length, 1);
  const [batch] = leaf.buildingBatches;
  const selected = highlightLandmarks([batch], entry => entry.feature.id === 'mixed');
  const {masonry, buildingKey} = selected[0].geometry.attributes;
  assert.equal(buildingKey.count, masonry.count);
  assert.deepEqual([...masonry.array], [...Array(7).fill(1), ...Array(24).fill(2), ...Array(24).fill(0)]);
  assert.equal(selected[0].material.customProgramCacheKey(), batch.material.customProgramCacheKey());
  clearLandmarkHighlight(selected);

  const node = {level: 1, column: 0, row: 0, leaves: [tile]};
  const info = parentInfo(shared.info, node);
  const output = parentOutput([tile], node, info);
  const {value} = await decodeBaked(encodeBaked(output, {codecs: []}));
  const parent = makeParent(value.result, value.slim, shared, info);
  t.after(() => parent.dispose());
  const merged = parent.group.children.find(child => child.userData.mergedBuilding);
  assert.equal(merged.material, landmarkMaterial());
  const expected = Array.from(batch.geometry.index.array, i => batch.geometry.attributes.masonry.getX(i));
  assert.deepEqual([...merged.geometry.attributes.masonry.array], expected);
});

test('lit parts shine in a parent tile, its windows stay dark, and a parent without any keeps its material', async t => {
  const bbox = [0, -.001, .001, 0], house = {id: 'church', properties: {height_m: 6, height_status: 'Synthetic'}};
  const wall = {kind: 'box', color: '#aabbcc', center: [0, 5, 0], size: [10, 10, 10]};
  const pane = {...wall, center: [0, 5, 9], illumination: 'window'}, sign = {...wall, center: [0, 15, 0], light: {color: '#ffffff', strength: 2}};
  for (const parts of [[wall, pane, sign], [wall, pane]]) {
    const tile = {version: 3, column: 0, row: 0, bbox, geography: [], buildings: [house], architecture: [{target: 'church', origin: [.0001,-.0001], parts}]};
    const shared = createSharedResources({origin: [0,0], tile_size_m: 125, bbox}), node = {level: 1, column: 0, row: 0, leaves: [tile]};
    const info = parentInfo(shared.info, node);
    const {value} = await decodeBaked(encodeBaked(parentOutput([tile], node, info), {codecs: []}));
    const parent = makeParent(value.result, value.slim, shared, info);
    t.after(() => { parent.dispose(); shared.dispose(); });
    const merged = parent.group.children.find(child => child.userData.mergedBuilding);
    if (!parts.includes(sign)) {
      assert.equal(merged.material, landmarkMaterial());
      continue;
    }
    assert.match(merged.material.customProgramCacheKey(), /authored-building-light/);
    const {nightSurface} = merged.geometry.attributes, roles = Array.from({length: nightSurface.count}, (_, i) => nightSurface.getX(i));
    assert.deepEqual([...new Set(roles)].sort((a, b) => a - b), [0, 10]);
    assert.equal(nightSurface.getY(roles.indexOf(10)), 2);
  }
});

test('grave prototypes follow the ground, share the snowy landmark material and disappear in distant views', t => {
  const bbox = [0, -.001, .001, 0];
  const site = {id: 'yard', properties: {kind: 'memorial', structure: 'cemetery'},
    geometry: {type: 'Polygon', coordinates: [[[0,0],[.001,0],[.001,-.001],[0,-.001],[0,0]]]}};
  const stone = {kind: 'box', color: '#808080', center: [0, .5, 0], size: [.6, 1, .2]};
  const placements = [[-20, 0, 0, 1, 1, 1, 0], [20, 0, 0, 1, 1.2, 1, .1]];
  const tile = {version: 3, column: 0, row: 0, bbox, geography: [site], buildings: [],
    terrain: {bbox, columns: 2, rows: 2, elevations: [0, 4, 0, 4]},
    architecture: [{target: site.id, origin: [.0005,-.0005], parts: [{kind: 'instances', parts: [stone], placements}]}]};
  const shared = createSharedResources({origin: [0,0], tile_size_m: 125, bbox});
  const computed = computeTile(tile, shared.info);
  const leaf = makeTile(structuredClone(computed, {transfer: [...transferables(computed)]}), tile, shared);
  t.after(() => { leaf.dispose(); shared.dispose(); });
  assert.equal(leaf.detailedGeography.length, 1);
  const [mesh] = leaf.detailedGeography;
  assert.ok(mesh.isInstancedMesh);
  assert.equal(mesh.count, 2);
  assert.equal(mesh.userData.feature, site);
  assert.equal(mesh.material, landmarkMaterial());
  assert.ok(mesh.material.isMeshStandardMaterial && mesh.receiveShadow && mesh.castShadow);
  const a = new THREE.Matrix4(), b = new THREE.Matrix4();
  mesh.getMatrixAt(0, a);
  mesh.getMatrixAt(1, b);
  assert.ok(b.elements[13] > a.elements[13]);
  assert.ok(b.elements[4] < -.1);
  const lod = mesh.parent.parent, camera = new THREE.PerspectiveCamera();
  const visible = distance => {
    lod.getWorldPosition(camera.position);
    camera.position.y += distance;
    camera.updateMatrixWorld();
    lod.update(camera);
    return mesh.parent.visible && mesh.visible;
  };
  assert.equal(visible(50), true);
  assert.equal(visible(450), false);
  assert.equal(visible(50), true);
  leaf.setStreetBlind(true);
  assert.equal(visible(50), false);
  const far = computeTile(tile, {...shared.info, level: 1});
  assert.ok(!far.items.some(item => item.instances || item.material === 'landmark'));
});

test('graves with a reach leave a patch of their colour inside the stone, on leaves and parents alike', () => {
  const slab = {kind: 'box', color: '#ffffff', center: [0, .1, 0], size: [1, .2, 2]}, stone = {kind: 'box', color: '#ffffff', center: [0, .5, -.9], size: [.8, 1, .2]};
  const grave = {kind: 'instances', parts: [slab, stone], far: {parts: [slab], beyond_m: 75}, reach_m: 480, tints: ['#ffffff', '#000000'],
    placements: [[10, 0, 0, 1, 1, 1, 0, 0], [0, 20, Math.PI / 2, 1, 1, 1, 0, 1]]};
  const lamp = {...grave, parts: [{kind: 'box', color: '#ffffff', center: [0, .1, 0], size: [.1, .2, .1]}]};
  assert.equal(distantPatches([lamp, {...grave, reach_m: undefined}, {...grave, far: undefined}], [0, 0], () => 0), null);
  assert.equal(distantPatches([grave], [0, 0], () => 0, {dropBelow: 2}), null);
  const {geometry, tiers} = distantPatches([grave, lamp], [5, 0], x => x), {position, color} = geometry.attributes;
  assert.equal(position.count, 8);
  assert.equal(tiers.counts[0], 4);
  const box = k => new THREE.Box3().setFromPoints([0, 1, 2, 3].map(i => new THREE.Vector3().fromBufferAttribute(position, 4 * k + i)));
  const [first, second] = [box(0), box(1)], size = new THREE.Vector3();
  first.getSize(size);
  assert.ok(size.x < 1 && size.x > .9 && size.z < 2 && size.z > 1.8);
  assert.ok(first.min.y > 15 && first.max.y < 15.2);          // under the top of the slab, on the ground at x = 15
  second.getSize(size);
  assert.ok(size.x > 1.8 && size.z < 1);                      // a quarter turn
  assert.deepEqual([color.getX(0), color.getX(4)], [1, 0]);
  // Both triangles look up.
  const at = i => new THREE.Vector3().fromBufferAttribute(position, geometry.index.getX(i));
  for (let i = 0; i < geometry.index.count; i += 3) assert.ok(at(i + 1).sub(at(i)).cross(at(i + 2).sub(at(i))).y > 0);
});

test('two landmarks share one material with unchanged parameters', () => {
  const a = assembleLandmark(spec('a', [0, 0]), project, () => 0);
  const b = assembleLandmark(spec('b', [20, 5]), project, () => 2);
  assert.equal(a.material, b.material);
  assert.equal(a.material, landmarkMaterial());
  assert.ok(a.material instanceof THREE.MeshStandardMaterial);
  assert.equal(a.material.vertexColors, true);
  assert.equal(a.material.roughness, 0.78);
  assert.equal(a.material.side, THREE.DoubleSide);
  assert.equal(a.material.emissive.getHex(), 0);
});

test('highlight swaps the selected mesh to a shared clone and restores the original', () => {
  const a = assembleLandmark(spec('a', [0, 0]), project, () => 0);
  const b = assembleLandmark(spec('b', [20, 5]), project, () => 0);
  const base = a.material;
  setLandmarkHighlight(a, true);
  assert.notEqual(a.material, base);
  assert.equal(a.material.emissive.getHex(), LANDMARK_HIGHLIGHT_EMISSIVE);
  assert.equal(LANDMARK_HIGHLIGHT_EMISSIVE, 0x1a2924);
  assert.equal(a.material.roughness, base.roughness);
  assert.equal(a.material.vertexColors, base.vertexColors);
  assert.equal(a.material.side, base.side);
  assert.equal(b.material, base, 'other landmarks keep the shared material');
  assert.equal(base.emissive.getHex(), 0, 'the shared material is never tinted');
  setLandmarkHighlight(a, true);
  assert.equal(a.material.emissive.getHex(), LANDMARK_HIGHLIGHT_EMISSIVE, 'double highlight is idempotent');
  const highlight = a.material;
  setLandmarkHighlight(b, true);
  assert.equal(b.material, highlight, 'one highlight clone per base material');
  setLandmarkHighlight(a, false);
  setLandmarkHighlight(b, false);
  assert.equal(a.material, base);
  assert.equal(b.material, base);
  assert.equal(a.userData.unhighlightedMaterial, undefined);
  setLandmarkHighlight(a, false);
  assert.equal(a.material, base, 'unhighlighting an unselected mesh is a no-op');
});

test('overlay shells share one material per roof finish and keep body colour in vertices', () => {
  assert.equal(shellMaterial('metal'), shellMaterial('metal'));
  assert.notEqual(shellMaterial('metal'), shellMaterial('felt'));
  const shell = body => {
    const g = new THREE.BoxGeometry(4, 4, 4).toNonIndexed();
    return {g, m: frontageMaterial(g, body, null, {roof_shape: 'gabled'}, project)};
  };
  const red = shell('#aa3322'), blue = shell('#2233aa');
  assert.equal(red.m, blue.m, 'different body colours share the shell material');
  assert.equal(red.m, shellMaterial('metal'));
  assert.equal(red.m.roughness, 0.88);
  assert.equal(red.m.vertexColors, true);
  assert.equal(red.m.side, THREE.DoubleSide);
  assert.notDeepEqual([...red.g.attributes.color.array], [...blue.g.attributes.color.array]);
  const shellMesh = new THREE.Mesh(red.g, red.m);
  setLandmarkHighlight(shellMesh, true);
  assert.equal(shellMesh.material.map, red.m.map, 'shell highlight keeps the roof texture');
  assert.equal(shellMesh.material.emissive.getHex(), LANDMARK_HIGHLIGHT_EMISSIVE);
  assert.equal(red.m.emissive.getHex(), 0);
  setLandmarkHighlight(shellMesh, false);
  assert.equal(shellMesh.material, red.m);
});

test('curtain lights stay on specified wall finishes and leave roof, trim and existing light roles intact',()=>{
  const glass='#506070', ribbon='#304050', trim='#909090';
  const model=assembleLandmark({target:'studio',origin:[0,0],parts:
    [glass,ribbon,trim,glass].map((color,i)=>({kind:'box',size:[3,7,3],center:[5*i,3.5,0],color,
      ...(i===3?{illumination:'warm wash'}:{})}))},project,()=>0);
  const city={workplaces:{studio:{glass:[glass],bands:[ribbon],storey_m:3.5}},
    profiles:{office:{weekday:Array(24).fill(.6),lit_by_floor:true}}};
  setNightLook({window_profiles:city});
  try {
    installArchitecturalLight(model,{id:'studio',properties:{buildingLight:{profile:'office'}}});
    const {position,normal,nightSurface}=model.geometry.attributes;
    const seen=new Set();
    for(let i=0;i<position.count;i++){
      const part=Math.round(position.getX(i)/5);
      const role=nightSurface.getX(i);
      if(part===3)assert.equal(role,3);
      else if(Math.abs(normal.getY(i))>.5 || part===2)assert.equal(role,0);
      else {
        assert.equal(role,part===0?8:9);
        assert.equal(nightSurface.getZ(i),position.getY(i)/3.5);
      }
      seen.add(role);
    }
    assert.deepEqual(seen,new Set([0,3,8,9]));
  } finally {setNightLook();}
});

test('a steady observation deck does not light the matching finish at street level',()=>{
  const color='#334455';
  const model=assembleLandmark({target:'spire',origin:[0,0],parts:
    [2,42].map(y=>({kind:'box',size:[3,4,3],center:[0,y,0],color}))},project,()=>0);
  setNightLook({window_profiles:{profiles:{public:{weekday:Array(24).fill(.25)}}, steadyLights:{spire:{[color]:{min_m:38,max_m:46,tint:'#ff7700'}}}}});
  try {
    installArchitecturalLight(model,{id:'spire',properties:{buildingLight:{profile:'public'}}});
    const {position,normal,nightSurface}=model.geometry.attributes;
    for(let i=0;i<position.count;i++){
      const lit=position.getY(i)>20 && normal.getY(i)<.6;
      assert.equal(nightSurface.getX(i),lit?10:0);
      if(lit) assert.equal(nightSurface.getY(i),1);
    }
  } finally {setNightLook();}
});

test('boards set aslant keep their own masonry codes and the windows get a daytime look', () => {
  const codes = {timber_upright: 3, timber_rise: 4, timber_fall: 5};
  for (const [pattern, code] of Object.entries(codes)) {
    const mesh = assembleLandmark({origin: [0, 0], parts: [{...boards, pattern}]}, project, () => 0);
    assert.deepEqual([...new Set(mesh.geometry.attributes.masonry.array)], [code]);
  }
  const mesh = assembleLandmark({origin: [0, 0], parts: [boards, pane]}, project, () => 0);
  assert.match(shaderFor(mesh.material).fragmentShader, /lean \* vWallPosition\.y/);
});

test('repeated parts keep their tints and hand over to a plainer model far away', () => {
  const box = (size, color = '#ffffff') => ({kind: 'box', size, center: [0, size[1] / 2, 0], color});
  const part = {kind: 'instances', parts: [box([1, 1, 2]), box([0.5, 2, 0.2])], far: {parts: [box([1, 2, 2])], beyond_m: 90},
    cell_m: 100, reach_m: 700, tints: ['#000000', '#ffffff'], placements: [[0, 0, 0, 1, 1, 1, 0, 1], [10, 0, 0, 1, 1, 1, 0], [120, 0, 0, 1, 1, 1, 0, 1]]};
  const {geometry, far, beyond, reach, instances} = landmarkInstances(part, [5, 0], () => 3);
  assert.equal(geometry.index.count, 72);
  assert.equal(far.index.count, 36);
  assert.deepEqual([beyond, reach], [90, 700]);
  assert.deepEqual(instances.map(cell => cell.matrices.length / 16), [2, 1]);
  assert.deepEqual(Array.from(instances[0].colors), [1, 1, 1, 0, 0, 0]);
  assert.equal(instances[1].matrices[12], 125);
  assert.equal(instances[1].matrices[13], 3);
  const plain = landmarkInstances({kind: 'instances', parts: [box([1, 1, 1])], placements: [[0, 0, 0, 1, 1, 1, 0]]}, [0, 0], () => 0);
  assert.equal(plain.far, null);
  assert.equal(plain.instances[0].colors, undefined);
});
