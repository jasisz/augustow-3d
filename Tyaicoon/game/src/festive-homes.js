// SPDX-License-Identifier: GPL-3.0-or-later
// Small festive lights on ordinary homes (harness/festive_homes.py). The build has decided what hangs where. A cell of the map
// is one file of 16-byte rows, and the file is the instance buffer as it is: nothing is parsed and nothing is made per bulb.
// A row is a line or a flat rectangle between two points; its bulbs, needles, candles and rays are painted by the fragment
// shader, which knows how wide a pixel is there. So bulbs run together into a line of light far away instead of flickering, and a
// house costs the same few rectangles however many bulbs it has. One draw per cell, and one more for its trees close by.
//
// The cells do not belong to the tiles of the city: they stay as they are while a tile is replaced by a coarser one.
import * as THREE from 'three';

const ROW_BYTES = 16;
// Metres from the camera to the cell: everything, then strings and the light on the walls, then strings only.
const NEAR_M = 380, WALLS_M = 700, TREES_M = 800;
const LOAD_M = 2400, DROP_M = 3200, LOADS_AT_ONCE = 3;

const COMMON = `
  uniform vec3 palettes[32];
  uniform float power;
  float hash(float n) { return fract(sin(n * 12.9898 + 4.1414) * 43758.5453); }
  vec3 tint(float palette, float i) { return palettes[int(palette) * 4 + int(mod(i, 4.))]; }
  vec3 blend(float palette) { return .25 * (tint(palette, 0.) + tint(palette, 1.) + tint(palette, 2.) + tint(palette, 3.)); }
  // The light of one bulb at distance d. A pixel wider than the bulb spreads it, and it gets fainter, but slower than a lens would.
  float bulb(float d, float px) {
    float core = max(.028, px * .7), halo = max(.12, px * 1.1);
    return 1.7 * exp(-d * d / (core * core)) * (.028 / core) + .42 * exp(-d * d / (halo * halo)) * (.12 / halo);
  }
  // Too bright for the screen: keep the colour, with a little white in the middle of a bulb.
  vec3 soft(vec3 light) {
    float most = max(light.r, max(light.g, light.b));
    return most > 1. ? mix(light / most, vec3(1.), .45 * (1. - 1. / most)) : light;
  }
  // The same for the tiny lights of a wreath or a little tree.
  float spark(float d, float px) {
    float core = max(.013, px * .7), halo = max(.05, px * 1.1);
    return 1.5 * exp(-d * d / (core * core)) * (.013 / core) + .35 * exp(-d * d / (halo * halo)) * (.05 / halo);
  }`;

const ROW = `
  attribute vec3 from, to;
  attribute vec2 what;       // the points in steps of 2 cm; four bytes: kind, palette, size in centimetres, dice
  vec4 four() { ivec2 w = ivec2(what) & 65535; return vec4(w.x & 255, w.x >> 8, w.y & 255, w.y >> 8); }`;

const quadVertex = ROW + `
  uniform float viewportHeight;
  flat varying vec4 vWhat;
  flat varying vec2 vSize;
  varying vec2 vAt;
  varying float vPx, vFade;
  void main() {
    vec4 row = four();
    vec3 a = from * .02, b = to * .02, along = b - a;
    // Swags are a garland without its needles: the same rectangle.
    float kind = row.x > 9.5 ? 2. : row.x, size = row.z * .01, len = max(length(along), .01);
    vec3 eye = cameraPosition - modelMatrix[3].xyz, middle = mix(a, b, .5);
    float away = distance(eye, middle);
    float px = 2. * away / (projectionMatrix[1][1] * viewportHeight);
    vec3 at;
    if (kind < .5 || kind > 2.5 && kind < 3.5) {
      // A string and the glow around a tree turn to the camera about their own line.
      float wide = kind < .5 ? max(.3, px * 2.2) : size + px;
      vec3 side = cross(along / len, normalize(eye - middle));
      side /= max(length(side), .05);
      float s = mix(-wide * .5, len + wide * .5, position.x), t = mix(-wide, wide, position.y);
      at = a + along / len * s + side * t;
      vAt = vec2(s, t);
    } else {
      float m = kind > 3.5 && kind < 4.5 ? 0. : .16 + min(px, .4);
      bool hangs = kind < 2.5 || kind < 4.5;
      float s = mix(-m, len + m, position.x), t = hangs ? mix(-size - m, m, position.y) : mix(-m, size + m, position.y);
      at = a + along / len * s + vec3(0., t, 0.);
      vAt = vec2(s, t);
    }
    vWhat = row; vSize = vec2(len, size); vPx = px;
    float reach = kind > 4.5 ? 340. : kind > 3.5 ? 640. : 2400.;
    vFade = 1. - smoothstep(reach * .55, reach, away);
    vec4 view = modelViewMatrix * vec4(at, 1.);
    gl_Position = projectionMatrix * vec4(view.xyz * (1. - .0012), 1.);     // in front of the wall it hangs on, from far away too
    if (vFade <= 0.) gl_Position = vec4(2., 2., 2., 1.);
  }`;

const quadFragment = COMMON + `
  flat varying vec4 vWhat;
  flat varying vec2 vSize;
  varying vec2 vAt;
  varying float vPx, vFade;
  float edge(float d) { return clamp(.5 - d / max(vPx, .004), 0., 1.); }
  float line(vec2 p, vec2 a, vec2 b) { vec2 q = p - a, r = b - a; return length(q - r * clamp(dot(q, r) / dot(r, r), 0., 1.)); }
  // Bulbs every 'gap' metres on a line, seen 'off' metres from it: single ones close by, an even line of light far away.
  vec3 row(float along, float off, float gap, float palette, float seed) {
    float i = floor(along / gap), d = (along - (i + .5) * gap);
    float far = smoothstep(.25, .6, vPx / gap);
    float each = bulb(length(vec2(d, off)), vPx) * (.75 + .5 * hash(i + seed));
    float halo = max(.12, vPx * 1.1), core = max(.028, vPx * .7);
    float even = 1.77 / gap * (1.7 * .028 * exp(-off * off / (core * core)) + .42 * .12 * exp(-off * off / (halo * halo)));
    return mix(tint(palette, i) * each, blend(palette) * even, far);
  }
  void main() {
    float bare = step(9.5, vWhat.x), kind = bare > .5 ? 2. : vWhat.x;
    float palette = vWhat.y, dice = vWhat.w, s = vAt.x, t = vAt.y, len = vSize.x, high = vSize.y;
    float day = mix(1., .1, power), cover = 0.;
    vec3 body = vec3(0.), light = vec3(0.);
    vec2 mid = vec2(s - len * .5, t - high * .5);
    if (kind < .5) {                      // string: 'high' is the gap between bulbs
      float on = step(0., s) * step(s, len);
      light = row(s, t, high, palette, dice) * on;
      float wire = edge(abs(t) - .008) * min(1., .016 / max(vPx, .001));
      float i = floor(s / high), glass = edge(length(vec2(s - (i + .5) * high, t + .03)) - .032) * step(vPx, .05);
      body = mix(vec3(.13), tint(palette, i) * .8 + .1, glass);
      cover = max(wire, glass) * on;
    } else if (kind < 1.5) {              // icicles
      float gap = .15, i = floor(s / gap), drop_ = high * (.3 + .7 * hash(i + dice));
      float on = step(0., s) * step(s, len), step_ = .095, k = floor(-t / step_);
      float d = length(vec2(s - (i + .5) * gap, -t - (k + .5) * step_));
      float each = -t > 0. && (k + .5) * step_ < drop_ ? bulb(d, vPx) * .6 : 0.;
      float even = 1.5 * smoothstep(high * 1.05, 0., -t) * smoothstep(-.12, 0., -t) * min(1., .22 / max(vPx, .1));
      light = mix(tint(palette, i + k) * each, blend(palette) * even, smoothstep(.3, .75, vPx / gap)) * on;
      float wire = max(edge(abs(s - (i + .5) * gap) - .004) * step(-t, drop_) * step(0., -t), edge(abs(t) - .007));
      body = vec3(.75); cover = wire * on * min(1., .012 / max(vPx, .001));
    } else if (kind < 2.5) {              // garland of needles in swags, or bulbs on a bare wire
      float gap = len / max(1., floor(len / 1.3 + .5)), u = fract(s / gap) * 2. - 1.;
      float y = t + high * .75 * (1. - u * u) + .03, on = step(0., s) * step(s, len);
      float needles = .07 + .035 * hash(floor(s * 60.) + floor(t * 40.) * 7.);
      cover = edge(abs(y) - needles) * on;
      body = mix(vec3(.07, .19, .09), vec3(.16, .34, .17), hash(floor(s * 45.) + 3. * floor(t * 45.)));
      if (bare > .5) { cover = edge(abs(y) - .008) * min(1., .016 / max(vPx, .001)) * on; body = vec3(.13); }
      light = row(s, y, bare > .5 ? .14 : .19, palette, dice) * on;
    } else if (kind < 3.5) {              // the glow around a tree
      vec2 q = vec2(t / high, (s - len * .45) / (len * .75));
      light = blend(palette) * .2 * exp(-3.2 * dot(q, q)) * max(0., 1. - dot(q, q));
    } else if (kind < 4.5) {              // light on the wall under a string
      float ends = smoothstep(0., .35, s) * smoothstep(0., .35, len - s);
      light = blend(palette) * .34 * exp(t * 3.2 / high) * ends * smoothstep(-high, -high * .6, t);
    } else if (kind < 5.5) {              // a little tree in the window
      float h = t / high, tier = fract(h * 3.2), w = (1. - h) * .5 * len * (.74 + .26 * (1. - tier));
      float tree = h > .1 ? abs(mid.x) - w : max(abs(mid.x) - .04, -t);
      cover = edge(max(tree, t - high * .95));
      body = h > .1 ? vec3(.08, .24, .12) * (.8 + .4 * hash(floor(s * 50.) + 9. * floor(t * 50.))) : vec3(.25, .16, .1);
      vec3 color = vec3(0.);
      for (int k = 0; k < 18; k++) {
        // Left and right in turn, so that the lights spread over the whole tree.
        float f = float(k), y = (.15 + .044 * f) * high;
        float x = (mod(f, 3.) - 1. + .5 * (hash(f + dice) - .5)) * .38 * len * (1. - y / high);
        color += spark(distance(vec2(mid.x, t), vec2(x, y)), vPx) * tint(palette, f);
      }
      float top = distance(vec2(mid.x, t), vec2(0., high * .97));
      light = color + vec3(1., .82, .4) * (spark(top, vPx) * 1.6 + .5 * edge(top - .03)) + body * cover * (.7 + blend(palette) * .8)
        + blend(palette) * .13 * exp(-7. * dot(mid, mid) / (len * high));
    } else if (kind < 6.5) {              // a paper star
      float r = length(mid) / (.5 * high), points = mod(dice, 3.) < 1. ? 8. : mod(dice, 3.) < 2. ? 6. : 5.;
      float turn = 6.28318 / points, angle = atan(mid.x, mid.y), a = abs(mod(angle + turn * .5, turn) - turn * .5);
      float inner = points > 5.5 ? .46 : .42, half_ = turn * .5;
      // The side of a ray runs from its tip (1, 0) to the notch between two rays.
      vec2 p = r * vec2(cos(a), sin(a)), notch = inner * vec2(cos(half_), sin(half_)), n = vec2(notch.y, 1. - notch.x);
      float d = dot(p - vec2(1., 0.), n) / length(n) * .5 * high;
      float fold = mod(angle + turn * 4., turn) < turn * .5 ? 1. : .72;
      vec3 paper = mix(vec3(1., .78, .42), blend(palette), .55);
      cover = max(edge(d) * .97, .4 * edge(d - .035) * power);      // a dark rim, so that it shows in a lit window too
      body = mix(vec3(.93, .88, .78), paper, .35) * fold * edge(d);
      light = paper * (edge(d) * fold * (1.05 - .45 * r) + .3 * exp(-5. * max(0., d) / (.3 * high)) * exp(-r * 1.2));
    } else if (kind < 7.5) {              // an arch of candles
      float wood = edge(max(abs(t - .025) - .025, abs(mid.x) - len * .5));
      bool arch = mod(dice, 2.) < 1.;
      float curve = arch ? edge(abs(length(vec2(mid.x / (len * .47), max(0., t - .05) / (high * .7))) - 1.) * high * .7 - .014) * step(.05, t) : 0.;
      cover = max(wood, curve); body = vec3(.52, .36, .2);
      for (int k = 0; k < 7; k++) {
        float f = float(k) - 3., x = f * len * .145;
        float y = arch ? .05 + high * .7 * sqrt(max(0., 1. - pow(x / (len * .47), 2.))) : .05 + high * .72 * (1. - abs(f) * .2);
        float foot = arch ? y : .04, wax = edge(max(abs(mid.x - x) - .011, max(foot - t, t - y - .05)));
        cover = max(cover, wax); body = mix(body, vec3(.95, .92, .84), wax);
        light += vec3(1., .72, .36) * bulb(distance(vec2(mid.x, t * .8), vec2(x, (y + .075) * .8)), vPx) * .95;
      }
      light += vec3(1., .7, .35) * .1 * exp(-9. * dot(mid, mid) / (len * len)) + body * cover * vec3(.3, .2, .1);
    } else if (kind < 8.5) {              // lights around a window or a door
      vec2 q = abs(mid) - vec2(len, high) * .5;
      float d = max(q.x, q.y), round_ = length(max(q, 0.)) + min(d, 0.);
      bool side = q.x > q.y;
      bool open_ = side || mid.y > 0.;    // no bulbs along the ground or the sill
      bool green = mod(dice, 5.) < 2.;
      float along = side ? t : s + high;
      light = open_ ? row(along, round_, green ? .2 : .16, palette, dice) * smoothstep(-.25, 0., t) : vec3(0.);
      cover = open_ && t > 0. ? edge(abs(round_) - (green ? .055 + .03 * hash(floor(s * 50.) + 7. * floor(t * 50.)) : .006)) * (green ? 1. : min(1., .012 / max(vPx, .001))) : 0.;
      body = green ? vec3(.09, .25, .12) : vec3(.15);
    } else {                              // a wreath
      float r = length(mid), ring = high * .34, a = atan(mid.y, mid.x), needles = .055 + .045 * hash(floor(a * 24.) + 5. * floor(r * 60.));
      cover = edge(abs(r - ring) - needles * high / .6);
      body = mix(vec3(.06, .2, .09), vec3(.17, .4, .19), hash(floor(a * 40.) + 11. * floor(r * 50.)));
      vec2 bow = mid - vec2(0., -ring); bow.x = abs(bow.x);
      float knot = min(line(bow, vec2(0.), vec2(.09, .045)), line(bow, vec2(0.), vec2(.05, -.12))) - .026;
      if (knot < vPx) { body = mix(body, vec3(.72, .08, .08), edge(knot)); cover = max(cover, edge(knot)); }
      float n = 9., k = floor((a / 6.28318 + .5) * n), at = ((k + .5) / n - .5) * 6.28318;
      light = tint(palette, k) * spark(distance(mid, ring * vec2(cos(at), sin(at))), vPx) + body * cover * .75 + blend(palette) * .09 * exp(-18. * dot(mid, mid));
    }
    light = soft(light);
    // One pass for both: the body hides what is behind it, the light is added.
    gl_FragColor = vec4((body * day * cover + light * power) * vFade, cover * vFade);
    if (max(gl_FragColor.a, max(gl_FragColor.r, max(gl_FragColor.g, gl_FragColor.b))) < .004) discard;
  }`;

const treeVertex = ROW + `
  uniform float viewportHeight;
  flat varying vec4 vWhat;
  flat varying float vHigh;
  varying vec3 vOn;
  varying float vPx, vShade, vTwig;
  void main() {
    vec4 row = four();
    float kind = row.x, high = (to.y - from.y) * .02, radius = row.z * .01, r, y;
    int ring = int(position.y);
    if (kind < .5) {
      float ys[8] = float[8](0., .1, .101, .44, .4, .72, .68, 1.), rs[8] = float[8](.13, .13, 1., .42, .74, .26, .5, .02);
      y = ys[ring]; r = rs[ring];
      vTwig = ring < 2 ? 2. : float(ring % 2);     // 0 at the lower edge of a tier, 1 at its top
    } else {
      float a = 3.14159 * position.y / 7.;
      vTwig = 2.;
      y = .5 - .5 * cos(a); r = sin(a) * (1. + .12 * sin(position.x * 3. + row.w));
    }
    float turn = position.x * 6.28318 / 12. + row.w;
    vOn = vec3(turn, y * high, max(.02, r * radius));
    vec3 at = from * .02 + vec3(cos(turn) * r * radius, y * high, sin(turn) * r * radius);
    vShade = .66 + .22 * cos(turn - .8) + .2 * y;
    vWhat = row; vHigh = high;
    vec4 view = modelViewMatrix * vec4(at, 1.);
    vPx = -2. * view.z / (projectionMatrix[1][1] * viewportHeight);
    gl_Position = projectionMatrix * view;
  }`;
const treeFragment = COMMON + `
  flat varying vec4 vWhat;
  flat varying float vHigh;
  varying vec3 vOn;
  varying float vPx, vShade, vTwig;
  void main() {
    float kind = vWhat.x, palette = vWhat.y, gap = .27, high = vHigh, radius = vWhat.z * .01;
    float i = floor(vOn.y / gap), y = (i + .5) * gap, h = y / high;
    float around = max(3., floor(6.28318 * radius * (kind < .5 ? max(.12, 1. - h) : sqrt(max(.05, 4. * h * (1. - h)))) / gap));
    float a = vOn.x / 6.28318 * around + hash(i + vWhat.w), k = floor(a);
    float jitter = hash(k + 31. * i) - .5;
    float d = length(vec2((a - k - .5 + jitter * .4) * 6.28318 * vOn.z / around, vOn.y - y - jitter * gap * .5));
    float up = kind < .5 ? step(.12, h) : step(.06, h);
    float far = smoothstep(.3, .8, vPx / gap);
    vec3 light = mix(tint(palette, k + i) * bulb(d, vPx) * 1.1 * (1. - smoothstep(.5, 1., d / gap * 2.)), blend(palette) * .5, far) * up;
    // Twigs: strands that run down and out, with a ragged lower edge. Far away their mean colour.
    float strands = 46., strand = floor(vOn.x / 6.28318 * strands), blur = smoothstep(.02, .09, vPx);
    float shade = hash(strand + 7. * floor(vOn.y * 14. + 3. * hash(strand)));
    if (kind < .5 && vTwig < .2 * hash(strand * 3.1) * (1. - blur)) discard;
    vec3 body = mix(vec3(.05, .16, .08), vec3(.13, .32, .16), mix(shade, .45, blur)) * vShade;
    if (kind < .5 && vTwig < 1.5) body *= gl_FrontFacing ? .4 : .75 + .5 * vTwig;      // the underside of a tier is dark
    if (kind < .5 && vOn.y < high * .1) body = vec3(.24, .16, .1);
    gl_FragColor = vec4(body * mix(1., .1, power) + soft(light + body * blend(palette) * .7) * power, 1.);
  }`;

const BLEND = {transparent: true, toneMapped: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
  blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor};

const squareGeometry = () => new THREE.BufferGeometry()
  .setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0], 3)).setIndex([0, 1, 2, 0, 2, 3]);
// Rings of a turned body: x counts the sides, y the rings; the shader gives them their shape.
function turnedGeometry(sides = 12, rings = 8) {
  const position = [], index = [];
  for (let r = 0; r < rings; r++) for (let s = 0; s <= sides; s++) {
    position.push(s, r, 0);
    if (r && s) { const b = r * (sides + 1) + s, a = b - sides - 1; index.push(a - 1, a, b, a - 1, b, b - 1); }
  }
  return new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(position, 3)).setIndex(index);
}

function instances(shape, bytes, first, count) {
  const geometry = new THREE.InstancedBufferGeometry();
  geometry.setAttribute('position', shape.getAttribute('position'));
  geometry.setIndex(shape.getIndex());
  const words = new THREE.InstancedInterleavedBuffer(new Int16Array(bytes, first * ROW_BYTES, count * 8), 8);
  geometry.setAttribute('from', new THREE.InterleavedBufferAttribute(words, 3, 0));
  geometry.setAttribute('to', new THREE.InterleavedBufferAttribute(words, 3, 3));
  geometry.setAttribute('what', new THREE.InterleavedBufferAttribute(words, 2, 6));
  geometry.instanceCount = count;
  return geometry;
}

// How many rectangles of a cell to draw at `away` metres, and whether its trees. Rows come sorted: far ones, walls, small things.
// Each kind has faded out in the shader before it is left out here. By day a wire is too thin to see from afar.
export function cellDetail({trees, far, wash, rows}, away, power) {
  const lines = !power ? 0 : away < WALLS_M ? far + wash : away < LOAD_M ? far : 0;
  return {rows: away < NEAR_M ? rows : lines, trees: trees > 0 && away < TREES_M};
}

// `index`: the `homes` of a group's file; `parts`: the hashes of its cells from the manifest. `read(name)` gives an ArrayBuffer.
export function createFestiveHomes({index, parts, project, read, uniforms, measure, changed}) {
  if (index.version !== 1) throw new Error('Unknown version of the festive homes');
  const group = new THREE.Group();
  group.name = 'Festive homes';
  const all = {...uniforms, palettes: {value: Array.from({length: 32}, (_, i) => {
    // The shader writes display values, as the bulbs of decorations.js do.
    const row = index.palettes[Math.floor(i / 4)] ?? index.palettes[0];
    return new THREE.Vector3(...[1, 3, 5].map(k => parseInt(row[i % 4].slice(k, k + 2), 16) / 255));
  })}};
  const square = squareGeometry(), turned = turnedGeometry();
  const quadMaterial = new THREE.ShaderMaterial({...BLEND, uniforms: all, vertexShader: quadVertex, fragmentShader: quadFragment,
    depthWrite: false, side: THREE.DoubleSide});
  const treeMaterial = new THREE.ShaderMaterial({...BLEND, uniforms: all, vertexShader: treeVertex, fragmentShader: treeFragment, side: THREE.DoubleSide});
  const cells = index.cells.map((cell, i) => {
    const [x, z] = project(cell.at), half = index.cell_m / 2 + 25;
    return {...cell, file: `decorations-${parts[i].slice(0, 16)}.bin`, x, z, state: 'away',
      box: new THREE.Box3(new THREE.Vector3(x - half, cell.low, z - half), new THREE.Vector3(x + half, cell.high, z + half))};
  });
  let loading = 0, power = 0;
  const eye = new THREE.Vector3(NaN);

  function build(cell, bytes) {
    if (bytes.byteLength !== (cell.trees + cell.rows) * ROW_BYTES) throw new Error('A cell of festive homes has a wrong size');
    const local = cell.box.clone().translate(new THREE.Vector3(-cell.x, -cell.y, -cell.z));
    const add = (shape, material, first, count, order) => {
      const mesh = new THREE.Mesh(instances(shape, bytes, first, count), material);
      mesh.position.set(cell.x, cell.y, cell.z);
      mesh.geometry.boundingBox = local;
      mesh.geometry.boundingSphere = local.getBoundingSphere(new THREE.Sphere());
      mesh.renderOrder = order;
      mesh.raycast = () => {};
      mesh.onBeforeRender = measure;
      group.add(mesh);
      return mesh;
    };
    cell.treeMesh = cell.trees ? add(turned, treeMaterial, 0, cell.trees, 3) : null;
    cell.quads = add(square, quadMaterial, cell.trees, cell.rows, 4);
    cell.state = 'ready';
  }
  function drop(cell) {
    for (const mesh of [cell.quads, cell.treeMesh]) if (mesh) { group.remove(mesh); mesh.geometry.dispose(); }
    cell.quads = cell.treeMesh = null;
    cell.state = 'away';
  }
  async function load(cell) {
    cell.state = 'loading';
    loading++;
    try {
      build(cell, await read(cell.file));
    } catch (error) {
      cell.state = 'away';
      cell.failed = (cell.failed ?? 0) + 1;
      console.warn('Festive homes unavailable', error);
    } finally {
      loading--;
    }
    follow(eye, power, true);
    changed();
  }

  function follow(at, lamps, force = false) {
    if (!force && at.distanceToSquared(eye) < 4 && lamps === power) return;
    eye.copy(at);
    power = lamps;
    const wanted = [];
    for (const cell of cells) {
      const away = cell.box.distanceToPoint(eye);
      if (cell.state === 'ready') {
        const detail = cellDetail(cell, away, power);
        cell.quads.visible = detail.rows > 0;
        cell.quads.geometry.instanceCount = detail.rows;
        if (cell.treeMesh) cell.treeMesh.visible = detail.trees;
        if (away > DROP_M) drop(cell);
      } else if (cell.state === 'away' && away < LOAD_M && (cell.failed ?? 0) < 3) wanted.push([away, cell]);
    }
    wanted.sort((a, b) => a[0] - b[0]);
    for (const [, cell] of wanted.slice(0, Math.max(0, LOADS_AT_ONCE - loading))) load(cell);
  }

  return {object: group, follow, stats: () => {
    const ready = cells.filter(cell => cell.state === 'ready'), shown = ready.filter(cell => cell.quads.visible);
    return {cells: cells.length, ready: ready.length, bytes: ready.reduce((sum, cell) => sum + (cell.trees + cell.rows) * ROW_BYTES, 0),
      rows: shown.reduce((sum, cell) => sum + cell.quads.geometry.instanceCount, 0),
      drawCalls: shown.length + shown.filter(cell => cell.treeMesh?.visible).length, pending: loading};
  }};
}
