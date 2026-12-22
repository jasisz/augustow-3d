import {buildCredits} from './scripts/lib/credit-build.mjs';
import {execFileSync,execSync} from 'node:child_process';
import {createReadStream, mkdtempSync, readdirSync, readFileSync, rmSync, statSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {dirname, join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {defineConfig} from 'vite';
import {generatorHash} from './scripts/lib/generator-hash.mjs';
import {titlePage, translatePage} from './scripts/lib/page-language.mjs';
import {tr} from './src/locale.js';

// __TILE_GENERATOR__: the generator version of baked HLOD parents (docs/PERFORMANCE.md 2.7), from the source of
// the modules this viewer is built from; tile-build.js uses a bundle's baked parents only when it matches. The
// dev server leaves it out (sources change while it runs), so there every parent is built at runtime.
// __BUILD__ {commit, time}: which build this is (build-id.js), shown in ?perf=1 and kept with the flight recorder's
// events, so a kill report says which build died. The same values go to dist/version.json, which the page fetches
// uncached at start to find out whether it is running a stale copy (version-check.js).
function buildId() {
  const git = command => { try { return execSync(command, {stdio: ['ignore', 'pipe', 'ignore']}).toString().trim(); } catch { return ''; } };
  const commit = (process.env.GITHUB_SHA ?? git('git rev-parse HEAD')).slice(0, 7) || 'unknown';
  const dirty = !process.env.GITHUB_SHA && git('git status --porcelain -- src index.html') ? '+' : '';
  return {commit: commit + dirty, time: new Date().toISOString().slice(0, 16) + 'Z'};
}

// Start in time (src/start-page.js, docs/GAME-SHELL.md): a small classic script, bundled from the viewer's own clock
// and sky modules with the bundled daylight profiles, inlined as the first element of <body>. It runs before the
// first paint and needs no request of its own.
// A configured scene has a reviewed board. OPENING_BOARD can select a local study
// for a preview, or be set to an empty string to disable the opening.
function postcardSettings(file, scene, district) {
  if (file === '' || (!scene && !file)) return null;
  if (!scene) throw Error('A postcard needs VITE_DEFAULT_SCENE');
  const board = file ? JSON.parse(readFileSync(file, 'utf8'))
    : district ?? JSON.parse(readFileSync(new URL('../configs/openings.json', import.meta.url), 'utf8'))[scene];
  if (!board) return null;
  const {opening, studies} = board;
  if (board.version !== 1 || !studies.length || studies.length > 8) throw Error('Invalid opening board');
  const shots = studies.map(study => {
    const shot = opening.shots.find(s => s.id === study.shot);
    if (study.style !== 'postcard' || !shot || shot.assessment !== 'proposed') throw Error('Expected a reviewed postcard shot');
    return {study, landmark:shot.landmark};
  });
  const {title, greetings, absence_days} = opening;
  return {scene,title,greetings,absence_days,shots,framed:board===district};
}

// The "one window" opening (docs/PRESENTATION.md): the settings of the scene itself and of the other versions of the city built
// beside it. Only the first picture of the scene the page opens with travels inside the page, for the first paint of a first
// visit. The others stay files beside their manifests.
function windowSettings(scene, file, manifest) {
  const views = (manifest?.experience?.views ?? []).map(view => [`/generated/${view.scene}/scene.json`, join(dirname(dirname(file)), view.scene, 'scene.json')]);
  const scenes = [];
  for (const [url, path] of [[scene, file], ...views.filter(([url]) => url !== scene)]) {
    if (!statSync(path, {throwIfNoEntry: false})?.isFile()) continue;
    const data = path === file ? manifest : JSON.parse(readFileSync(path, 'utf8')), intro = data.presentation?.intro;
    if (intro?.style !== 'window') continue;
    const {title, line, lit, greetings, absence_days, tone, font} = intro, seasons = data.experience?.seasons;
    scenes.push({scene: url, title, line, lit, greetings, absence_days, tone, font, ...(seasons && typeof seasons === 'object' && {seasons}),
      shots: intro.shots.map(({id, camera, smoke, when, picture}, i) => ({id, camera, smoke, when, file: dirname(url) + '/' + picture.file,
        ...(!scenes.length && !i && {picture: JSON.parse(readFileSync(join(dirname(path), picture.file), 'utf8'))})}))});
  }
  // The same letters serve every version: one copy.
  const font = scenes[0]?.font;
  for (const other of scenes.slice(1)) if (other.font === font) other.font = undefined;
  return {font, scenes};
}

// Run as soon as the status markup has been parsed, before the viewer module.
function showStreetPair(profiles) {
  if (!document.body.classList.contains('game-view')) return;
  const scene = new URLSearchParams(location.search).get('scene');
  const profile = profiles.find(p=>p.scene === (scene || p.defaultScene));
  if (!profile) return;
  const root = document.querySelector('.street-pair');
  const key = 'street-pair.' + profile.scene;
  let index = 0;
  try {
    index = Math.max(0,parseInt(sessionStorage.getItem(key),10)) % profile.pairs.length || 0;
    if (!window.__postcard) sessionStorage.setItem(key, String(index + 1));
  } catch {}
  root.querySelector('.street-kicker').textContent = profile.city + ' · ' + profile.kicker;
  root.querySelectorAll('.street-word').forEach((el,i) => {
    const [name,meaning] = profile.pairs[index][i];
    el.querySelector('b').textContent = name;
    el.querySelector('span').textContent = meaning;
  });
  root.hidden = false;
}

function streetProfiles() {
  const dir = join(dirname(fileURLToPath(import.meta.url)), '..', 'configs');
  const read = name => JSON.parse(readFileSync(join(dir,name),'utf8'));
  return readdirSync(dir).filter(name=>name.endsWith('-entry.json')).map(file=>{
    const config = read(file);
    const {glosses} = read(read(config.facts).cards);
    const pairs = config.street_pairs.map(pair=>pair.map(name=>{
      if (!glosses[name]) throw Error('Missing street translation: ' + name);
      return [name,glosses[name]];
    }));
    return {scene:config.scene,city:config.city,kicker:tr('Street names'),pairs,defaultScene:process.env.VITE_DEFAULT_SCENE};
  });
}

function startPageScript(postcard, clock, scene) {
  let code = null, request = null;
  return {
    name: 'start-page',
    async transformIndexHtml(html, context) {
      if (context.path.endsWith('/aircraft.html') || context.path.endsWith('/flight-day.html')) return;
      if (!code) {
        const root = dirname(fileURLToPath(import.meta.url));
        const configs = join(root, '..', 'configs');
        const profiles = readdirSync(configs).filter(name => name.endsWith('-daylight.json')).sort().map(name => {
          const {timeZone, date, latitude, longitude} = JSON.parse(readFileSync(join(configs, name), 'utf8'));
          return {timeZone, date, latitude, longitude};
        });
        if (clock) profiles.unshift(clock);
        const {build} = await import('esbuild');
        const extra = postcard?.scenes ? `import {paintOpening} from './src/opening-page.js'; paintOpening(${JSON.stringify(postcard).replaceAll('<','\\u003c')},page,${JSON.stringify(profiles)},${process.env.VITE_CITY_TRAVEL==='1'});` : postcard ? `import {paintPostcard} from './src/postcard-page.js'; paintPostcard(${JSON.stringify(postcard).replaceAll('<','\\u003c')},page,${JSON.stringify(profiles)},${process.env.VITE_CITY_TRAVEL==='1'});` : '';
        const transfer = process.env.VITE_CITY_TRAVEL==='1'
          ? "import {showTransfer} from './src/journey-cover.js'; if(page.game) showTransfer(new URLSearchParams(location.search));" : '';
        const inline = async contents => (await build({bundle: true, write: false, minify: true, format: 'iife', target: 'es2020',
          stdin: {contents, resolveDir: root, loader: 'js'}})).outputFiles[0].text.trim();
        // In the head, before the style sheet: a script behind it waits until it has downloaded.
        request = await inline(`import {requestScene} from './src/start-page.js'; requestScene(window, ${JSON.stringify(scene)}${postcard?.scenes?.length > 1 ? ', ' + JSON.stringify(Object.fromEntries(postcard.scenes.slice(1).map(other => [other.scene, other.shots[0].file]))) : ''});`);
        code = await inline(`import {applyStartPage} from './src/start-page.js'; const page=applyStartPage(document, window, ${JSON.stringify(profiles)}); ${transfer} ${extra}`);
      }
      const pairs = JSON.stringify(streetProfiles()).replaceAll('<','\\u003c');
      return [{tag: 'script', children: request, injectTo: 'head-prepend'}, {tag: 'script', children: code, injectTo: 'body-prepend'},
        {tag: 'script', children: '(' + showStreetPair.toString() + ')(' + pairs + ');', injectTo: 'body'}];
    },
  };
}

// The page speaks the language of its scene (the manifest's `language`, written from the area file by the harness).
// Its browser tab has the area's `page_title`.
function pageLanguage(tag, title) {
  return {name: 'page-language', transformIndexHtml: {order: 'pre', handler: html => titlePage(translatePage(html, tag), title)}};
}

// asset-guard.js at the top of the page, with the names of the page's own scripts and styles and of those loaded later. The
// bundle is complete here, workers included.
// An opening that paints a picture before anything has loaded (windowSettings) shall not wait for the rest of the page. The style
// sheet moves behind the script that paints it, and the viewer's own script starts one frame later: it would otherwise run
// before the first paint whenever it comes out of the cache.
function pictureFirst(html) {
  const styles = [], keep = tag => { styles.push(tag.trim()); return ''; };
  html = html.replace(/<link rel="stylesheet"[^>]*>\s*/g, keep);
  const [module, src] = html.match(/<script type="module"[^>]* src="([^"]+)"[^>]*><\/script>/);
  html = html.replace(module, `<link rel="modulepreload" crossorigin href="${src}">`);
  const start = `<script>(function(){var go=function(){var s=document.createElement('script');s.type='module';s.crossOrigin='';s.src=${JSON.stringify(src)};document.head.append(s);},done=0,once=function(){done++||go();};
      if(!window.__postcard)return document.readyState==='loading'?addEventListener('DOMContentLoaded',once):once();
      requestAnimationFrame(function(){setTimeout(once);});setTimeout(once,400);})();</script>`;
  const painted = html.indexOf('</script>', html.indexOf('<body>')) + 9;
  return html.slice(0, painted) + '\n    ' + styles.join('\n    ') + html.slice(painted).replace('</body>', () => `  ${start}\n  </body>`);
}

function assetGuard(windowed) {
  let code = null;
  return {name: 'asset-guard', apply: 'build', transformIndexHtml: {order: 'post', async handler(html, {bundle, chunk, path}) {
    if (!bundle || path.endsWith('/aircraft.html') || path.endsWith('/flight-day.html')) return;
    const needed = new Set();
    const visit = file => {
      const item = bundle[file];
      if (!item || needed.has(file)) return;
      needed.add(file);
      for (const next of [...item.imports ?? [], ...item.viteMetadata?.importedCss ?? []]) visit(next);
    };
    visit(chunk.fileName);
    const others = Object.keys(bundle).filter(file => /\.(js|css|wasm|woff2?)$/.test(file) && !needed.has(file));
    if (!code) {
      const {build} = await import('esbuild');
      code = (await build({bundle: true, write: false, minify: true, format: 'iife', globalName: 'assetGuard', target: 'es2020',
        entryPoints: [join(dirname(fileURLToPath(import.meta.url)), 'src/asset-guard.js')]})).outputFiles[0].text.trim();
    }
    const list = files => [...files].sort().map(file => '/' + file);
    const words = {updating: tr('The map is being updated. It will open in a moment.'), slow: tr('Loading takes longer than usual.'), reload: tr('Reload')};
    const guard = `(function(){${code};assetGuard.guardAssets(window,${JSON.stringify({needed: list(needed), others: list(others), words})
      .replaceAll('<', '\\u003c')});})();`;
    if (windowed) html = pictureFirst(html);
    // After the character set, which browsers look for in the first 1024 bytes only, and before anything that can fail.
    return html.replace(/<meta charset=[^>]*>/i, '').replace(/<head>/i, () => `<head>\n    <meta charset="UTF-8" />\n    <script>${guard}</script>`);
  }}};
}

// Serve the allowlisted package only. Keep the study, source cache and build diagnostics off HTTP.
function demoSite() {
  return {
    name: 'tyaicoon-local-scene',
    configureServer(server) {
      const root = join(dirname(fileURLToPath(import.meta.url)), '..');
      const run = (...args) => execFileSync(join(root,'city'), args, {cwd:root,stdio:'inherit'});
      const temp = mkdtempSync(join(tmpdir(), 'tyaicoon-dev-'));
      const cleanup = () => rmSync(temp,{recursive:true,force:true});
      server.httpServer?.once('close',cleanup);
      process.once('exit',cleanup);
      const configured = process.env.VITE_DEFAULT_SCENE;

      const url = configured || '/generated/harbor-tiles/scene.json';
      const id = url.match(/^\/generated\/([a-z0-9-]+-tiles)\/scene\.json$/)?.[1];
      if (!id) throw Error('Use /generated/<id>-tiles/scene.json for local development.');
      run('package',id,'--out',join(temp,'site'));
      server.middlewares.use('/generated/', (req,res) => {
        const path = req.url.split('?')[0];
        if (!/^\/?[a-z0-9-]+-tiles\/(facts\/)?[a-z0-9-]+\.(json|ctb)$/.test(path)) {
          res.writeHead(404).end();
          return;
        }
        const file = join(temp,'site','generated',path);
        if (!statSync(file,{throwIfNoEntry:false})?.isFile()) return res.writeHead(404).end();
        res.writeHead(200,{'Content-Type':path.endsWith('.json') ? 'application/json' : 'application/octet-stream','Cache-Control':'no-store'});
        createReadStream(file).pipe(res);
      });
    },
  };
}

export default defineConfig(async ({command,mode}) => {
  const build = command === 'build' ? buildId() : null;
  const root = join(dirname(fileURLToPath(import.meta.url)), '..');
  const scene = process.env.VITE_DEFAULT_SCENE || '/generated/harbor-tiles/scene.json';
  if (!build && !process.env.VITE_DEFAULT_SCENE)
    execFileSync(join(root,'city'), ['build','harbor','--tiles'], {cwd:root,stdio:'inherit'});
  const file = process.env.TYAICOON_MANIFEST ||
    (/^\/generated\/[a-z0-9-]+-tiles\/scene\.json$/.test(scene) && join(root,scene));
  const manifest = file && statSync(file,{throwIfNoEntry:false})?.isFile()
    ? JSON.parse(readFileSync(file, 'utf8')) : null;
  const opening = !process.env.OPENING_BOARD && manifest?.presentation?.intro?.style === 'window' ? windowSettings(scene, file, manifest)
    : postcardSettings(process.env.OPENING_BOARD, scene, manifest?.presentation?.intro);
  const clock = manifest?.clock;
  const initialClock = clock && {timeZone:clock.timeZone,date:clock.date,latitude:clock.latitude,longitude:clock.longitude};
  return {
    // The catalogue is a separate opt-in site. City packages only build the game.
    ...(['aircraft','flights'].includes(mode) ? {publicDir:false} : {}),
    build: mode === 'flights'
      ? {outDir:'output/flight-site',rollupOptions:{input:{flights:'flight-day.html'}}}
      : mode === 'aircraft'
      ? {outDir:'output/aircraft-site', rollupOptions:{input:{aircraft:'aircraft.html'}}}
      : {},
    server: {host:'127.0.0.1'},
    // Keep worker URLs relative to the installed package in development.
    optimizeDeps: {exclude:['three-mesh-bvh']},
    // Workers are classic scripts, which cannot be split into chunks: the roof simplifier that the tile worker loads
    // with import() (geometry-optimize.js) is bundled into it. `worker.format: 'es'` would keep it a lazy chunk.
    worker: {rollupOptions: {output: {inlineDynamicImports: true}}},
    define: {__CREDIT_PEOPLE__:JSON.stringify(await buildCredits(root)),
      ...(build ? {__TILE_GENERATOR__: JSON.stringify(generatorHash()), __BUILD__: JSON.stringify(build)} : {})},
    plugins: [demoSite(),pageLanguage(manifest?.language, manifest?.page_title),startPageScript(opening, initialClock, scene),assetGuard(Boolean(opening?.scenes)),
      process.env.VITE_CITY_TRAVEL==='1' && {name:'city-travel',
        transformIndexHtml:()=>[{tag:'meta',attrs:{name:'tyaicoon-city',content:'1'},injectTo:'head'}]},
       ...(build ? [{
      name: 'version-file',
      generateBundle() { this.emitFile({type: 'asset', fileName: 'version.json', source: JSON.stringify(build) + '\n'}); },
    }] : [])],
  };
});
