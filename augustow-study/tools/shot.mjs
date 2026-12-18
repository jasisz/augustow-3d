// Usage: node shot.mjs OUT.png "query" [OUT2.png "query2" ...]
// Captures views of the local preview on port 8137 with the engine's own headless launcher.
const lib = new URL('../../Tyaicoon/game/scripts/lib/browser.mjs', import.meta.url).href;
const {launch} = await import(lib);
const args = process.argv.slice(2), base = process.env.SHOT_BASE || 'http://127.0.0.1:8137/';
for (let i = 0; i < 90; i++) {
  try { if ((await fetch(base)).ok) break; } catch {}
  await new Promise(r => setTimeout(r, 1000));
}
const {instance} = await launch({});
try {
  const context = await instance.newContext({viewport: {width: 1280, height: 800}, deviceScaleFactor: 1});
  for (let i = 0; i < args.length; i += 2) {
    const page = await context.newPage();
    const errors = [];
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0, 200)); });
    page.on('pageerror', e => errors.push(String(e).slice(0, 200)));
    await page.goto(base + '?' + args[i + 1], {waitUntil: 'load'});
    await page.waitForFunction(() => window.__sceneReady, null, {timeout: 120000, polling: 250});
    await page.evaluate(() => window.__sceneReady);
    await page.waitForTimeout(5000);
    await page.screenshot({path: args[i]});
    console.log(JSON.stringify({out: args[i], errors: errors.slice(0, 4)}));
    await page.close();
  }
} finally { await instance.close(); }
