// SPDX-License-Identifier: GPL-3.0-or-later
// The town asleep round one house. While an opening of the "one window" style plays, everything farther from the house than the
// wave has come keeps its lamps out at night, lies in the mist by day, or has the colours of an old photograph in an old view.
//
// It is a few lines in three.js's fog chunk, at the end of every material that has fog, so nothing is swapped or compiled twice,
// and tiles that arrive late are asleep like the rest. The chunk is changed only on a page that plays such an opening, before the
// first material is made. Other cities and other visits keep their shaders as they are.
import * as THREE from 'three';

// One object for all materials: UniformsUtils copies vectors, but keeps a plain object as it is. wave: x, z, metres that are awake,
// softness of the edge (0: no veil). lens: the view's half width and half height at distance 1, one pixel in x and y.
// mist: its colour on the screen and its strength. mode: lamps out, photograph.
export const veil = {wave: new THREE.Vector4(0, 0, 0, 0), lens: new THREE.Vector4(), mist: new THREE.Vector4(), mode: new THREE.Vector2()};

const PARS = `
struct OpeningVeil { vec4 wave; vec4 lens; vec4 mist; vec2 mode; };
uniform OpeningVeil openingVeil;
`;
const BODY = `
  if (openingVeil.wave.w > 0.0) {
    vec2 veilAt = (gl_FragCoord.xy * openingVeil.lens.zw * 2.0 - 1.0) * openingVeil.lens.xy;
    vec3 veilPlace = cameraPosition + (vec4(vec3(veilAt, -1.0) * vFogDepth, 0.0) * viewMatrix).xyz;
    float veilAway = distance(veilPlace.xz, openingVeil.wave.xy) - openingVeil.wave.z;
    float asleep = smoothstep(-1.0, 1.0, veilAway / openingVeil.wave.w);
    vec3 veiled = gl_FragColor.rgb;
    if (openingVeil.mode.x > 0.0) {
      // Rooms of about four metres come on one by one, not along a line.
      vec3 room = floor(veilPlace / 4.0);
      float late = fract(sin(dot(room, vec3(12.9898, 78.233, 37.719))) * 43758.5453);
      float since = -(veilAway / openingVeil.wave.w + 1.7 * late - 0.7);  // 0 when this room comes on
      float lit = smoothstep(-0.1, 0.1, since), fresh = lit * exp(-0.9 * max(since, 0.0));
      float lamp = smoothstep(0.03, 0.14, veiled.r - veiled.b) * smoothstep(0.30, 0.55, max(veiled.r, veiled.g));
      veiled = mix(veiled, vec3(0.045, 0.065, 0.125), lamp * (1.0 - lit) * openingVeil.mode.x);
      veiled += vec3(0.55, 0.36, 0.10) * lamp * fresh * openingVeil.mode.x;
      // The snow and the roofs round the new lights are warm for a moment.
      vec2 yard = veilPlace.xz / 26.0, plot = floor(yard);
      vec2 lampAt = plot + 0.5 + 0.35 * sin(plot.yx * 12.7 + plot * 3.1);
      float pool = exp(-14.0 * dot(yard - lampAt, yard - lampAt)) * step(0.35, fract(sin(dot(plot, vec2(41.3, 289.1))) * 9371.3));
      float front = exp(-pow(veilAway / openingVeil.wave.w + 0.5, 2.0) * 1.6);
      veiled += vec3(1.0, 0.66, 0.26) * (0.34 * pool + 0.07) * front * openingVeil.mode.x;
      veiled *= 1.0 - 0.4 * asleep * openingVeil.mode.x;
    }
    float veilGrey = dot(veiled, vec3(0.30, 0.59, 0.11));
    veiled = mix(veiled, mix(vec3(0.17, 0.12, 0.08), vec3(0.97, 0.89, 0.75), veilGrey), 0.88 * asleep * openingVeil.mode.y);
    veiled = mix(veiled, openingVeil.mist.rgb, asleep * openingVeil.mist.a * (0.25 + 0.75 * (1.0 - exp(-vFogDepth / 260.0))));
    gl_FragColor.rgb = veiled;
  }
`;

export function installVeil({ShaderChunk, ShaderLib} = THREE) {
  if (ShaderChunk.fog_pars_fragment.includes('OpeningVeil')) return;
  const put = (chunk, text) => {
    const end = ShaderChunk[chunk].lastIndexOf('#endif');
    if (end < 0) throw new Error('three.js fog chunk changed; the opening cannot veil the town.');
    ShaderChunk[chunk] = ShaderChunk[chunk].slice(0, end) + text + ShaderChunk[chunk].slice(end);
  };
  put('fog_pars_fragment', PARS);
  put('fog_fragment', BODY);
  for (const {uniforms} of Object.values(ShaderLib)) if (uniforms?.fogColor) uniforms.openingVeil = {value: veil};
}
export const liftVeil = () => veil.wave.set(0, 0, 0, 0);
