// Usage: node shots.mjs LIST.json   [{"out": "a.png", "lon":, "lat":, "dist": 18, "heading": 34, "tilt": 84, "up": 4}, ...]
// Many views from one page: the camera moves, the page stays. "up" lifts the point looked at (metres above the ground).
import {readFileSync} from 'node:fs';
const {launch} = await import(new URL('../../Tyaicoon/game/scripts/lib/browser.mjs', import.meta.url).href);
const list = JSON.parse(readFileSync(process.argv[2])), base = process.env.SHOT_BASE || 'http://127.0.0.1:8137/';
const extra = process.env.LOOK || '';
const {instance} = await launch({});
try {
  const page = await (await instance.newContext({viewport: {width: 1280, height: 800}, deviceScaleFactor: 1})).newPage();
  const s = list[0];
  await page.goto(`${base}?intro=0&hud=0&time=13:00&season=winter&${extra}cam=${s.lon},${s.lat},${s.dist},${s.heading},${s.tilt ?? 84}`, {waitUntil: 'load'});
  await page.waitForFunction(() => window.__sceneReady, null, {timeout: 120000, polling: 250});
  await page.evaluate(() => window.__sceneReady);
  if (process.env.DEBUG) console.log(JSON.stringify(await page.evaluate(() => window.__viewer.camera.pose())));
  for (const s of list) {
    await page.evaluate(async s => {
      const cam = window.__viewer.camera, p = cam.projectLonLat(s.lon, s.lat), x = p.x ?? p[0], z = p.z ?? p[1], rad = Math.PI / 180;
      cam.flyTo({target: {x, y: cam.elevation(x, z) + (s.up ?? 0), z}, distance: s.dist, azimuth: -s.heading * rad, polar: (s.tilt ?? 84) * rad}, {instant: true});
      await cam.settle();
    }, s).catch(e => console.log('!', s.out, String(e).slice(0, 200)));
    await page.waitForTimeout(700);
    await page.screenshot({path: s.out});
  }
} finally { await instance.close(); }
