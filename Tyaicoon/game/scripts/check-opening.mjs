// SPDX-License-Identifier: GPL-3.0-or-later
// Browser check of the "one window" opening (docs/PRESENTATION.md) on a served, built site whose scene has one:
//
//   node game/scripts/check-opening.mjs --url http://127.0.0.1:8000/ [--other /generated/x-tiles/scene.json] [--only tap,cam]
//
// Each case opens a fresh phone. It fails on a page error, on an opening that does not end, and on what the case says.
import assert from 'node:assert/strict';
import {launch, parseArgs} from './lib/browser.mjs';

const args = parseArgs(process.argv.slice(2));
if (!args.url) { console.error('--url is required'); process.exit(2); }
const PHONE = {viewport: {width: 390, height: 780}, deviceScaleFactor: 2, isMobile: true, hasTouch: true};
const mark = (page, name) => page.evaluate(name => performance.getEntriesByName(name)[0]?.startTime ?? null, name);
const over = (page, timeout = 60000) => page.waitForFunction(() => document.readyState !== 'loading' && !window.__postcard && !document.body.classList.contains('postcard-active'), null, {timeout, polling: 50});
const flying = page => page.waitForFunction(() => performance.getEntriesByName('opening-flight').length > 0, null, {timeout: 60000, polling: 16});
const form = page => page.evaluate(() => window.__postcard?.form ?? null);
const usable = page => page.waitForFunction(() => performance.getEntriesByName('playable').length > 0 && getComputedStyle(document.getElementById('hud')).visibility === 'visible', null, {timeout: 60000});
const settled = page => page.waitForFunction(() => window.__viewer?.camera, null, {timeout: 60000});

const cases = {
  async first(page, open) {
    await open('');
    assert.equal(await form(page), 'full');
    assert.ok(await page.evaluate(() => document.querySelectorAll('#opening svg path').length > 20), 'the picture is there with the page');
    await over(page);
    await usable(page);
    assert.ok(await mark(page, 'opening-flight') >= await mark(page, 'playable'), 'the flight waits for the map');
    await page.waitForFunction(() => !document.getElementById('opening'), null, {timeout: 3000});
    // The next visit starts at the next house, its picture is already here, and the whole is short.
    await page.waitForFunction(() => Object.keys(localStorage).some(key => key.endsWith('.next')), null, {timeout: 30000}).catch(() => {});
    await open('');
    assert.equal(await form(page), 'short');
    assert.ok(await page.evaluate(() => window.__postcard.index > 0 && window.__postcard.picture), 'the next house, kept from the last visit');
    await over(page);
    assert.ok(await mark(page, 'opening-over') - await mark(page, 'opening-flight') < 1500);
  },
  async tap(page, open) {
    await open('');
    await page.waitForTimeout(150);
    await page.touchscreen.tap(195, 400);
    await over(page, 1000);
    await usable(page);
    await settled(page);
    assert.equal(await mark(page, 'opening-flight'), null);
    assert.equal(await page.evaluate(() => window.__viewer.camera.selected()), null, 'the tap picks no house');
  },
  async drag(page, open) {
    await open('perf=1');
    await flying(page);
    const from = await page.evaluate(() => window.__viewer.debug?.controls.pose().target.toArray?.() ?? null);
    const touch = await page.context().newCDPSession(page), send = (type, y) => touch.send('Input.dispatchTouchEvent', {type, touchPoints: type === 'touchEnd' ? [] : [{x: 200, y}]});
    await send('touchStart', 300);
    for (let y = 320; y <= 480; y += 20) { await send('touchMove', y); await page.waitForTimeout(16); }
    await send('touchEnd');
    await over(page, 1500);
    await settled(page);
    const to = await page.evaluate(() => window.__viewer.debug.controls.target.toArray());
    const home = await page.evaluate(() => { const {target} = window.__viewer.camera.experience.home; return [target.x, target.z]; });
    assert.ok(Math.hypot(to[0] - home[0], to[2] - home[1]) > 5, `the drag that ends the opening moves the map (${from}, ${to}, ${home})`);
  },
  async key(page, open) {
    await open('');
    await flying(page);
    await page.keyboard.press('Shift');
    assert.ok(await form(page), 'a modifier key alone does not end it');
    await page.keyboard.press('Escape');
    await over(page, 1000);
  },
  async reduced(page, open) {
    await page.emulateMedia({reducedMotion: 'reduce'});
    await open('');
    assert.equal(await form(page), 'still');
    await over(page);
    assert.equal(await mark(page, 'opening-flight'), null);
    assert.equal(await page.evaluate(() => document.getAnimations().filter(a => a.effect?.target?.closest?.('#opening') && a.animationName).length), 0);
  },
  async cam(page, open) {
    await page.goto('about:blank');
    const home = await (await page.request.get(args.url.replace(/\/$/, '') + scene)).json().then(data => data.experience.home);
    await open(`cam=${home.lon},${home.lat},300,200,50`);
    assert.equal(await form(page), 'own');
    assert.equal(await page.evaluate(() => document.getElementById('opening')), null, 'a shared link opens on its own view');
    await over(page);
    await settled(page);
    assert.ok(Math.abs((await page.evaluate(() => window.__viewer.camera.pose().distance)) - 300) < 20);
  },
  async noTiles(page, open) {
    await page.route(/\/(tile|pack|hlod)-[^/]*\.(json|ctb|bin)$/, route => route.abort());
    quiet = true;
    await open('');
    await page.waitForTimeout(1200);
    assert.ok(await page.evaluate(() => document.querySelectorAll('#opening svg path').length > 20), 'the picture does not wait for tiles');
    await over(page, 40000);
  },
  async lateTiles(page, open) {
    await page.route(/\/(tile|pack)-[^/]*\.(json|ctb)$/, async route => { await new Promise(done => setTimeout(done, 1500 + 2500 * Math.random())); await route.continue(); });
    await open('');
    await over(page);
    await usable(page);
  },
  async noPicture(page, open) {
    if (!args.other) return 'skipped, needs --other';
    await page.route(/opening-picture-/, route => route.fulfill({status: 404}));
    quiet = true;
    await open('scene=' + args.other);
    assert.ok(await page.evaluate(() => document.querySelector('#opening .name')?.textContent), 'the name stands in the sky');
    await over(page);
    await usable(page);
  },
  async off(page, open) {
    for (const search of ['intro=0&perf=1', 'time=12:00&view=home']) {
      await open(search);
      assert.equal(await form(page), null, search);
      assert.equal(await page.evaluate(() => document.getElementById('opening')), null);
    }
    await open('intro=0&perf=1');
    await page.waitForFunction(() => window.__viewer?.debug, null, {timeout: 60000});
    assert.equal(await page.evaluate(() => window.__viewer.debug.THREE.ShaderChunk?.fog_fragment?.includes('openingVeil') ?? false), false, 'shaders as they are');
  },
  async missingScript(page, open) {
    let lost = 0;
    quiet = true;
    await page.route(/\/assets\/index-[^/]*\.js$/, route => lost++ < 2 ? route.fulfill({status: 404, contentType: 'text/html', body: ''}) : route.continue());
    await open('');
    await page.waitForFunction(() => performance.getEntriesByName('playable').length > 0, null, {timeout: 60000});
    assert.ok(lost > 2, 'the page has asked again');
  },
};
let quiet = false;
const scene = String(args.scene ?? await (await fetch(args.url)).text().then(html => /"(\/generated\/[a-z0-9-]+\/scene\.json)"/.exec(html)[1]));
const {instance} = await launch();
let failed = 0;
try {
  for (const [name, run] of Object.entries(cases)) {
    if (args.only && !String(args.only).split(',').includes(name)) continue;
    const context = await instance.newContext(PHONE), page = await context.newPage(), errors = [];
    quiet = false;
    page.on('pageerror', error => errors.push(error.message));
    page.on('console', message => { if (message.type() === 'error' && !/ERR_CACHE_MISS|status of 50\d/.test(message.text())) errors.push(message.text()); });
    const open = async search => { await page.goto(args.url + (search ? '?' + search : ''), {waitUntil: 'commit'}); await page.waitForFunction(() => document.body && document.body.classList.contains('game-view') && document.getElementById('viewport'), null, {polling: 16}); };
    try {
      const note = await run(page, open);
      if (!quiet) assert.deepEqual(errors, []);
      console.log(`ok   ${name}${note ? ' (' + note + ')' : ''}`);
    } catch (error) {
      failed++;
      console.log(`FAIL ${name}: ${String(error.message).split('\n').slice(0, 6).join(' ')} ${errors.slice(0, 2).join(' | ')}`);
    }
    await context.close();
  }
} finally { await instance.close(); }
process.exit(failed ? 1 : 0);
