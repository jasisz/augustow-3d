// Usage: node switch.mjs OUTDIR [CAM ...]: each view today, then a real click on the second version of the city.
const {launch} = await import(new URL('../../Tyaicoon/game/scripts/lib/browser.mjs', import.meta.url).href);
const [dir, ...cams] = process.argv.slice(2), base = process.env.SHOT_BASE || 'http://127.0.0.1:8137/';
const {instance} = await launch({});
try {
  const context = await instance.newContext({viewport: {width: 1280, height: 800}});
  const page = await context.newPage(), errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0, 160)); });
  page.on('pageerror', e => errors.push(String(e).slice(0, 160)));
  const ready = async () => {
    await page.waitForFunction(() => window.__sceneReady, null, {timeout: 120000, polling: 250});
    await page.evaluate(() => window.__sceneReady);
    await page.waitForTimeout(5000);
  };
  for (const [i, cam] of cams.entries()) {
    await page.goto(`${base}?intro=0&time=13:00&season=summer&cam=${cam}`);
    await ready();
    await page.screenshot({path: `${dir}/sw${i}-a.png`});
    const t = Date.now();
    await Promise.all([page.waitForURL(/dawny/), page.locator('.hud-versions button').nth(1).click()]);
    await ready();
    await page.screenshot({path: `${dir}/sw${i}-b.png`});
    console.log(JSON.stringify({cam, ms: Date.now() - t - 5000, url: decodeURIComponent(page.url()), errors: errors.splice(0).slice(0, 4)}));
  }
} finally { await instance.close(); }
