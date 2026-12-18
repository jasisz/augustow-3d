// Usage: node dissolve.mjs OUTDIR CAM [WIDTH HEIGHT]: clicks the switch and photographs the page until the dissolve is over.
const {launch} = await import(new URL('../../Tyaicoon/game/scripts/lib/browser.mjs', import.meta.url).href);
const [dir, cam, width = 1280, height = 800] = process.argv.slice(2), base = process.env.SHOT_BASE || 'http://127.0.0.1:8137/';
const {instance} = await launch({});
try {
  const context = await instance.newContext({viewport: {width: +width, height: +height}});
  const page = await context.newPage(), errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0, 160)); });
  page.on('pageerror', e => errors.push(String(e).slice(0, 160)));
  await page.goto(`${base}?intro=0&time=13:00&season=summer&cam=${cam}`);
  await page.waitForFunction(() => window.__sceneReady, null, {timeout: 120000});
  await page.evaluate(() => window.__sceneReady);
  await page.waitForTimeout(3000);
  const t = Date.now(), log = [];
  await page.locator('.hud-versions button').nth(1).click({noWaitAfter: true});
  for (let i = 0; i < 40; i++) {
    const at = Date.now() - t;
    let state = 'loading';
    try {
      state = await page.evaluate(() => { const v = document.getElementById('version-fade'); return v ? getComputedStyle(v).opacity : 'none'; });
      await page.screenshot({path: `${dir}/dis-${String(i).padStart(2, '0')}.png`});
    } catch {}
    log.push([at, state]);
    if (i > 3 && state === 'none' && page.url().includes('dawny')) break;
  }
  console.log(JSON.stringify({log, url: page.url(), errors: errors.slice(0, 4)}));
} finally { await instance.close(); }
