// SPDX-License-Identifier: GPL-3.0-or-later
// Photographs one opening shot of the "window" style for harness/opening_picture.py (docs/PRESENTATION.md): the built scene as
// it stands on a served site, seen from the shot's own camera, without trees, with bare and leafy trees, dry and under snow, and
// at six heights of the sun, plus the distance and the plane of every pixel. Writes PNG files and raw float arrays to --out.
//
//   node game/scripts/opening-capture.mjs --url http://127.0.0.1:8000/ --shot '{"lon":…,"lat":…,"height":…,"heading":…,"tilt":…}'
//     --out DIR [--scene /generated/x-tiles/scene.json]
import {mkdirSync, writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {launch, parseArgs} from './lib/browser.mjs';
import {sunDirection} from '../src/sun.js';

const args = parseArgs(process.argv.slice(2));
if (!args.url || !args.shot || !args.out) { console.error('--url, --shot and --out are required'); process.exit(2); }
const shot = JSON.parse(args.shot);
// The picture's frame: 60 degrees high, and wide enough for a computer screen (src/opening-shot.js FRAME).
const HEIGHT = 800, WIDTH = 1048, FOV = 60;
// Hours from deep night over dusk and the low sun to noon. The picture keeps a colour for each, by the sun's elevation.
const SUMMER = String(args.summerTimes ?? '00:30,22:15,21:10,20:25,19:35,12:00').split(',');
const WINTER = String(args.winterTimes ?? '00:30,16:40,15:50,15:20,14:20,12:00').split(',');
const DAYS = {summer: '2026-07-10', winter: '2027-01-20', autumn: '2026-10-14', spring: '2026-05-06'};
mkdirSync(args.out, {recursive: true});
const {instance} = await launch({});

async function open(search) {
  const context = await instance.newContext({viewport: {width: WIDTH, height: HEIGHT}});
  const page = await context.newPage();
  const url = new URL(args.url);
  if (args.scene) url.searchParams.set('scene', args.scene);
  const photo = [shot.lon, shot.lat, shot.height, shot.heading, shot.tilt, FOV, 0].join(',');
  for (const [key, value] of Object.entries({intro: 0, hud: 0, perf: 1, profile: 'high', falter: 0, cars: 0, traffic: 0, haze: 0, photo, ...search})) url.searchParams.set(key, value);
  await page.goto(url.href);
  await page.addStyleTag({content: 'body > :not(.layout), .map > :not(.viewport) { visibility: hidden !important; }'});
  await page.waitForFunction(() => window.__sceneReady, null, {timeout: 60000});
  await page.evaluate(() => window.__sceneReady);
  await page.evaluate(() => window.__viewer.camera.settle());
  await page.waitForTimeout(1500);
  return page;
}
const trees = (page, on) => page.evaluate(on => {
  const box = document.getElementById('show-vegetation');
  box.checked = on;
  box.dispatchEvent(new Event('change'));
}, on);
async function photograph(page, name) {
  await page.waitForTimeout(900);
  await page.screenshot({path: join(args.out, name + '.png')});
}
async function hours(page, name, times) {
  for (const [i, time] of times.entries()) {
    await page.evaluate(time => {
      const field = document.getElementById('city-time');
      field.value = time;
      field.dispatchEvent(new Event('change'));
    }, time);
    await photograph(page, `${name}-${i}`);
  }
}
// The sun's elevation at those hours, on the clock of the machine: run it in the city's own time zone.
const heights = (date, times) => times.map(time => Math.round(10 * sunDirection(new Date(`${date}T${time}:00`), shot.lat, shot.lon).elevation) / 10);
// Four floats for each pixel: the plane's normal and the distance along the view axis.
async function geometry(page, name) {
  const data = await page.evaluate(() => {
    const {THREE, scene, camera, renderer} = window.__viewer.debug;
    const size = renderer.getDrawingBufferSize(new THREE.Vector2());
    const target = new THREE.WebGLRenderTarget(size.x, size.y, {type: THREE.FloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter});
    const material = new THREE.ShaderMaterial({side: THREE.DoubleSide,
      vertexShader: `varying vec3 at; varying float away;
        void main() { vec4 p = vec4(position, 1.);
          #ifdef USE_INSTANCING
            p = instanceMatrix * p;
          #endif
          at = (modelMatrix * p).xyz; p = viewMatrix * vec4(at, 1.); away = -p.z; gl_Position = projectionMatrix * p; }`,
      fragmentShader: 'varying vec3 at; varying float away; void main() { gl_FragColor = vec4(normalize(cross(dFdx(at), dFdy(at))), away); }'});
    const sky = scene.getObjectByName('Sky dome'), was = {override: scene.overrideMaterial, background: scene.background, sky: sky?.visible};
    scene.overrideMaterial = material; scene.background = null; if (sky) sky.visible = false;
    renderer.setRenderTarget(target); renderer.setClearColor(0, 0); renderer.clear(); renderer.render(scene, camera);
    const pixels = new Float32Array(size.x * size.y * 4);
    renderer.readRenderTargetPixels(target, 0, 0, size.x, size.y, pixels);
    renderer.setRenderTarget(null);
    scene.overrideMaterial = was.override; scene.background = was.background; if (sky) sky.visible = was.sky;
    const bytes = new Uint8Array(pixels.buffer);
    let text = '';
    for (let i = 0; i < bytes.length; i += 32768) text += String.fromCharCode(...bytes.subarray(i, i + 32768));
    return {size: size.toArray(), text: btoa(text)};
  });
  writeFileSync(join(args.out, name + '.f32'), Buffer.from(data.text, 'base64'));
  return data.size;
}

try {
  let page = await open({date: DAYS.summer, time: '12:00'});
  await trees(page, false);
  const size = await geometry(page, 'plain');
  await hours(page, 'dry', SUMMER);
  await trees(page, true);
  await geometry(page, 'leafy');
  await hours(page, 'leafy', SUMMER);
  await page.context().close();
  page = await open({date: DAYS.winter, time: '12:00', snow: 1});
  await trees(page, false);
  await hours(page, 'snow', WINTER);
  await trees(page, true);
  await geometry(page, 'bare');
  await hours(page, 'bare', WINTER);
  await page.context().close();
  for (const name of ['autumn', 'spring']) {
    page = await open({date: DAYS[name], time: '12:00'});
    await photograph(page, name);
    await page.context().close();
  }
  writeFileSync(join(args.out, 'shot.json'), JSON.stringify({shot, size, fov: FOV,
    sun: {summer: heights(DAYS.summer, SUMMER), winter: heights(DAYS.winter, WINTER)}}) + '\n');
} finally { await instance.close(); }
