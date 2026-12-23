// The lights of a whole town in one draw (manifest `streetLamps`, harness/street_lamps.py). They are independent of the
// tiles, so a light neither goes out nor doubles when a tile is replaced by a coarser one or is not loaded at all. Near
// the camera the lamp itself shines (lamp-models.js) and its point fades out. The file is asked for at the first dusk.
import * as THREE from 'three';
import {kelvinRGB} from './street-lighting.js';

const DUSK = 0.18;

export function lampPointGeometry({version, metres, points}) {
  if (version !== 1 || points.length % 4) throw new Error('Unknown lamp points');
  const count = points.length / 4;
  const position = new Float32Array(3 * count), color = new Uint8Array(3 * count);
  for (let i = 0; i < count; i++) {
    for (let k = 0; k < 3; k++) position[3 * i + k] = points[4 * i + k] * metres;
    kelvinRGB(points[4 * i + 3]).forEach((c, k) => { color[3 * i + k] = Math.round(255 * c); });
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.BufferAttribute(position, 3));
  geometry.setAttribute('color', new THREE.BufferAttribute(color, 3, true));
  return geometry;
}

function pointMaterial(uniforms) {
  return new THREE.ShaderMaterial({
    uniforms, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: `
      attribute vec3 color;
      uniform float pixels;
      uniform float power;
      varying vec3 light;
      void main() {
        vec4 view = modelViewMatrix * vec4(position, 1.0);
        float away = -view.z, width = 2.4 * pixels / max(1.0, away);
        gl_Position = projectionMatrix * view;
        gl_PointSize = clamp(width, 3.0, 14.0);
        // A point cannot get smaller than its three pixels, so it gets fainter instead.
        light = color * power * smoothstep(50.0, 170.0, away) * clamp(width / 3.0, 0.42, 1.0);
      }`,
    fragmentShader: `
      varying vec3 light;
      void main() {
        vec2 uv = gl_PointCoord * 2.0 - 1.0;
        float r = dot(uv, uv);
        gl_FragColor = vec4(light * (exp(-7.0 * r) + 0.16 * max(0.0, 1.0 - r)), 1.0);
      }`,
  });
}

export function createLampPoints({reference, baseUrl, parent, render = () => {}, load = fetch}) {
  const uniforms = {pixels: {value: 700}, power: {value: 0}};
  let points = null, asked = false;
  const raised = [];
  // The file knows the ground, not the deck of a bridge. A tile that builds one says where its lamps really shine.
  function lift([x, y, z]) {
    const {position} = points.geometry.attributes, at = position.array;
    for (let i = 0; i < at.length; i += 3) {
      if (Math.abs(at[i] - x) > 0.5 || Math.abs(at[i + 2] - z) > 0.5 || Math.abs(at[i + 1] - y) < 0.3) continue;
      at[i + 1] = y;
      position.needsUpdate = true;
    }
  }
  async function read() {
    try {
      const response = await load(new URL(reference.file, baseUrl));
      if (!response.ok) throw new Error('HTTP ' + response.status);
      points = new THREE.Points(lampPointGeometry(await response.json()), pointMaterial(uniforms));
      points.name = 'Street lamps from afar';
      points.frustumCulled = false;  // it covers the whole area
      raised.splice(0).forEach(lift);
      points.raycast = () => {};
      points.visible = uniforms.power.value > DUSK;
      parent.add(points);
      render();
    } catch (error) {
      console.warn('Distant street lamps unavailable', error);
    }
  }
  return {
    setIntensity(value) {
      uniforms.power.value = value;
      if (points) points.visible = value > DUSK;
      if (value > DUSK && !asked) {
        asked = true;
        return read();
      }
    },
    raise(light) {
      if (points) lift(light);
      else raised.push(light);
    },
    setPixelScale(value) { uniforms.pixels.value = value; },
    get points() { return points; },
  };
}
