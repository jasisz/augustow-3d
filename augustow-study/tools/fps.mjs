// Usage: node fps.mjs "query" ["query2" ...]   (SHOT_BASE picks the site) Prints median and p95 frame time while the view turns.
const lib = new URL('../../Tyaicoon/game/scripts/lib/browser.mjs', import.meta.url).href;
const {launch} = await import(lib);
const base = process.env.SHOT_BASE || 'http://127.0.0.1:8137/';
const {instance} = await launch({});
try {
  const context = await instance.newContext({viewport: {width: 1280, height: 800}, deviceScaleFactor: 1});
  for (const query of process.argv.slice(2)) {
    const page = await context.newPage();
    let bytes = 0;
    page.on('response', r => { bytes += Number(r.headers()['content-length'] || 0); });
    const start = Date.now();
    await page.goto(base + '?' + query, {waitUntil: 'load'});
    await page.waitForFunction(() => window.__sceneReady, null, {timeout: 120000, polling: 250});
    await page.evaluate(() => window.__sceneReady);
    const ready = Date.now() - start;
    await page.waitForTimeout(4000);
    await page.mouse.move(640, 400); await page.mouse.down({button: 'right'});
    const frames = page.evaluate(() => new Promise(done => {
      const t = []; let last = performance.now();
      const tick = now => { t.push(now - last); last = now; t.length < 240 ? requestAnimationFrame(tick) : done(t); };
      requestAnimationFrame(tick);
    }));
    for (let i = 0; i < 80; i++) { await page.mouse.move(640 + i * 4, 400); await page.waitForTimeout(30); }
    const t = (await frames).sort((a, b) => a - b);
    await page.mouse.up({button: 'right'});
    console.log(JSON.stringify({query: query.slice(-34), readyMs: ready, medianMs: +t[120].toFixed(1), p95Ms: +t[228].toFixed(1),
      heapMB: await page.evaluate(() => Math.round((performance.memory?.usedJSHeapSize || 0) / 1e6)), MB: +(bytes / 1e6).toFixed(1)}));
    await page.close();
  }
} finally { await instance.close(); }
