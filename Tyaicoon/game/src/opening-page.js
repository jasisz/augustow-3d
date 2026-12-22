// SPDX-License-Identifier: GPL-3.0-or-later
// The "one window" opening before anything has loaded (docs/PRESENTATION.md). Inlined into the page (vite.config.js), so that the
// first paint already is the town: a small picture prepared from the model, in the light of the hour and the season, with the
// city's name in its sky. At night one window comes on, then the others. Everything that moves here moves in the compositor, so
// it does not stop while the page parses the viewer and builds the tiles. opening-flight.js takes over when the map can be used.
import {readTicket} from './journey-ticket.js';
import {greetingFor} from './opening-greeting.js';
import {parts, pictureLayers} from './opening-picture.js';
import {bank, chooseOpening, following, FORMS, lens, placed} from './opening-shot.js';
import {degreesOn, fixedView, SEASONS, seasonDay} from './season-calendar.js';
import {buildingTime, civilParts, clockFormatter, lightAt} from './start-time.js';
import {setSkyLook, skyState} from './sun.js';

const PATIENCE_MS = 30000, WORDS_MS = 5000;
const linear = c => (c /= 255) <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4;
const display = c => Math.round(255 * Math.min(1, Math.max(0, c <= .0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - .055)));
const ramp = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// The sky dome (sky-dome.js) down the middle of the picture, as a CSS gradient.
export function skyGradient(light, tilt, half) {
  const horizon = parts(light.background).map(linear), state = skyState(light.sun.elevation);
  const zenith = parts(state.zenith).map(linear), glow = parts(state.glow ?? 0).map(linear), stops = [];
  for (let i = 0; i <= 10; i++) {
    const up = Math.sin(tilt * Math.PI / 180 + Math.atan(half * (1 - i / 5)));
    const share = ramp(0, .85, Math.max(0, up)) ** .6, near = ramp(-.03, 0, up) * (1 - ramp(0, .22, Math.max(0, up)));
    stops.push(`rgb(${horizon.map((c, k) => display(c + (zenith[k] - c) * share + glow[k] * near)).join()})`);
  }
  return `linear-gradient(${stops.join()})`;
}

// The day the season is told by, as season.js shownDay and followSeasons have it.
export function seasonOfPage(params, instant, timeZone, starts) {
  const pinned = params.get('season'), today = civilParts(instant, clockFormatter(timeZone)).date;
  const day = SEASONS.includes(pinned) ? seasonDay(pinned, today, starts)
    : fixedView(params) && !params.has('date') ? seasonDay('summer', today, starts) : today;
  const degrees = degreesOn(day, starts), snow = Number(params.get('snow'));
  return params.get('snow')?.trim() && Number.isFinite(snow) ? {...degrees, snow} : degrees;
}

// What falls through the air: a tile of specks that repeats, or null.
function falling(degrees) {
  const kind = degrees.snow > .12 ? 'snow' : degrees.blossom > .15 ? 'petals' : degrees.turned > .35 && degrees.bare < .9 ? 'leaves' : null;
  if (!kind) return null;
  let seed = 7;
  const next = () => (seed = seed * 16807 % 2147483647) / 2147483647;
  const colours = {snow: ['#fff'], petals: ['#fff', '#fbdde6', '#f6c9d8'], leaves: ['#d98a2b', '#c4611f', '#e0b341', '#a8481c']}[kind];
  const count = {snow: 34, petals: 7, leaves: 4}[kind];
  // Two sheets, one near and one far: each is one more thing to put together on every frame while the map loads.
  return [1.1, 2.3].map((size, layer) => {
    let specks = '';
    for (let i = 0; i < count / (1 + layer * .45); i++) {
      const x = (20 + 320 * next()).toFixed(), y = (20 + 440 * next()).toFixed(), fill = colours[Math.floor(next() * colours.length)];
      specks += kind === 'snow' ? `<circle cx="${x}" cy="${y}" r="${(size * (.7 + .6 * next())).toFixed(1)}" fill="${fill}" opacity="${(.9 - .18 * layer).toFixed(2)}"/>`
        : `<path transform="translate(${x} ${y}) rotate(${(360 * next()).toFixed()}) scale(${(size * (kind === 'leaves' ? 1.5 : 1)).toFixed(1)})" fill="${fill}" opacity=".9" d="M0-2Q2-1 0 2Q-2-1 0-2z"/>`;
    }
    const tile = `<svg xmlns="http://www.w3.org/2000/svg" width="360" height="480">${specks}</svg>`;
    return {image: `url("data:image/svg+xml,${encodeURIComponent(tile)}")`, seconds: (kind === 'snow' ? 17 : 21) / size, drift: kind === 'snow' ? 1 : -1};
  });
}

const STYLE = `#opening{position:fixed;inset:0;z-index:90;pointer-events:none;overflow:hidden;contain:strict}
#opening div,#opening svg{position:absolute}
#opening .sky{inset:0}
#opening svg{overflow:visible;transform-origin:0 0}
#opening .far{opacity:var(--far,1)}
#opening .wait{opacity:0}
#opening.old .far{filter:sepia(.9) saturate(.75) brightness(1.04)}
#opening.old .sky::after{content:"";position:absolute;inset:0;background:#d9bd8e;opacity:.45}
@keyframes opening-in{from{opacity:0}}
@keyframes opening-lit{0%{opacity:0}35%{opacity:.75}50%{opacity:.35}100%{opacity:1}}
@keyframes opening-on{from,99%{opacity:0}to{opacity:1}}
@keyframes opening-word{from{opacity:0;transform:translateY(.16em)}}
@keyframes opening-fall{to{transform:translate3d(var(--x),480px,0)}}
@keyframes opening-smoke{0%{opacity:0;transform:scale(.3)}18%{opacity:.32}100%{opacity:0;transform:translate(160%,-520%) scale(2.6)}}
#opening .lit{opacity:0;animation:opening-lit .55s ease-out both}
#opening .lit.next{animation:opening-on 1ms linear both}
#opening .fall{left:-360px;right:0;top:-480px;bottom:0;animation:opening-fall linear infinite}
#opening .smoke{border-radius:50%;background:radial-gradient(closest-side,#e8e4dccc,#e8e4dc00);opacity:0;animation:opening-smoke 6.5s linear infinite}
#opening .name{left:0;right:0;text-align:center;font-family:Opening,Georgia,serif;font-weight:400;line-height:1;animation:opening-word .9s cubic-bezier(.2,.7,.2,1) both}
#opening .line{text-align:center;font-family:Opening,Georgia,serif;line-height:1;white-space:pre;left:0;right:0;animation:opening-word .9s cubic-bezier(.2,.7,.2,1) .35s both}
#opening .line span{display:inline-block;transform-origin:0 0}
#opening .words{left:0;right:0;bottom:22px;text-align:center;font:500 15px/1.3 system-ui,sans-serif;opacity:0;transition:opacity .6s}
@media (prefers-reduced-motion:reduce){#opening *{animation:none!important}#opening .lit{opacity:1}#opening .fall,#opening .smoke{display:none}}`;

export function paintOpening(all, page, profiles, travel = false) {
  const params = new URLSearchParams(location.search);
  const settings = all.scenes.find(scene => scene.scene === (params.get('scene') || all.scenes[0].scene));
  if (!settings) return null;
  const key = 'opening.' + settings.scene, nextKey = key + '.next';
  let previous = null, fading = false;
  try { previous = JSON.parse(localStorage.getItem(key)); } catch {}
  try { fading = Boolean(sessionStorage.getItem('version-fade')); } catch {}
  const clock = profiles[0], instant = page.instant ?? Date.now();
  setSkyLook(params.get('night') === '1' ? 1 : 2);
  const light = lightAt(instant, clock.latitude, clock.longitude), night = light.night > .4;
  setSkyLook(1);
  const choice = chooseOpening(settings, params, {survey: !page.game, reduced: matchMedia('(prefers-reduced-motion: reduce)').matches,
    travel: travel && readTicket(params), inside: window.parent !== window, fading, night, last: previous?.last, index: previous?.index});
  if (!choice) return null;
  const {form, index} = choice, shot = settings.shots[index] ?? null;
  setSkyLook(params.get('night') === '1' ? 1 : 2);
  const {hour} = buildingTime(instant, clockFormatter(clock.timeZone));
  const degrees = seasonOfPage(params, instant, clock.timeZone, settings.seasons ?? undefined);
  const half = lens(innerWidth / innerHeight);
  const sky = shot ? skyGradient(light, shot.camera.tilt, half) : '';
  // As the haze of the live town at this hour. The old view's is the paper of its photograph.
  const haze = settings.tone === 'photograph' && !night ? '222,208,180' : parts(light.background).join();
  setSkyLook(1);

  const stop = new AbortController(), timers = [];
  const cover = document.createElement('div');
  const state = window.__postcard = {style: 'window', settings, index, form, shot, cover, stop, night, tone: settings.tone ?? null,
    painted: performance.now(), atLeast: FORMS[form].atLeast, skipped: null, picture: null, end, leave, fontReady: Promise.resolve()};
  cover.id = 'opening';
  if (settings.tone === 'photograph') cover.className = 'old';
  document.body.classList.add('postcard-active');

  function layer(name, content, {scale, left, top}) {
    const box = document.createElement('div');
    box.className = name;
    box.style.cssText = 'left:0;top:0;transform-origin:0 0';
    box.innerHTML = `<svg width="1048" height="800" viewBox="0 0 1048 800" style="width:${1048 * scale}px;height:${800 * scale}px;left:${left}px;top:${top}px">${content}</svg>`;
    return box;
  }
  function draw(picture, late) {
    if (stop.signal.aborted || state.picture) return;
    state.picture = picture;
    const at = placed(innerWidth, innerHeight), windows = ['', ''];
    if (night) {
      const [x, y] = picture.first, glow = picture.windows[0]?.[2] ?? '#ffd68a', begin = late ? .2 : .45;
      // The first window falters on, alone for a moment, then its neighbours, then the street. These come on at once: a fade inside
      // the drawing would be painted by the thread that is busy loading the map.
      picture.windows.forEach(([path, near, neon, grid], i) => {
        windows[near] += `<path class="lit${i ? ' next' : ''}" style="animation-delay:${(begin + (i ? .5 + .17 * i : 0)).toFixed(2)}s" fill-rule="evenodd"${grid ? ` transform="scale(${grid})"` : ''} fill="${neon ?? (i % 4 === 3 ? '#fbdc9c' : '#f8e6bd')}" d="${path}"/>`;
      });
      windows[1] += `<radialGradient id="opening-glow"><stop stop-color="${glow}" stop-opacity=".5"/><stop offset="1" stop-color="${glow}" stop-opacity="0"/></radialGradient>`
        + `<circle class="lit" style="animation-delay:${begin}s" cx="${x}" cy="${y}" r="62" fill="url(#opening-glow)"/>`;
    }
    const layers = pictureLayers(picture, {elevation: light.sun.elevation, degrees, lamps: windows});
    const far = layer('far', layers.far, at), near = layer('near', layers.near, at);
    if (late) for (const el of [far, near]) el.style.animation = 'opening-in .5s ease-out';
    cover.insertBefore(far, mist);
    // Chimneys: in the cold, and in the old view.
    if (degrees.snow > .12 || settings.tone) (shot.smoke ?? []).forEach(([x, y, size = 15], i) => {
      for (let k = 0; k < 3; k++) {
        const puff = document.createElement('div'), r = size * at.scale;
        puff.className = 'smoke';
        puff.style.cssText = `width:${2 * r}px;height:${2 * r}px;left:${at.left + x * at.scale - r}px;top:${at.top + y * at.scale - 1.4 * r}px;animation-delay:${(-2.17 * k - i).toFixed(2)}s`;
        far.append(puff);
      }
    });
    cover.insertBefore(near, mist);
    Object.assign(state, {far, near});
  }

  const style = document.createElement('style');
  const air = document.createElement('div'), mist = document.createElement('div');
  if (shot) {
    style.textContent = STYLE + (settings.font ?? all.font ? `@font-face{font-family:Opening;font-weight:400;font-display:block;src:url(data:font/woff2;base64,${settings.font ?? all.font})}` : '');
    const phone = innerWidth < innerHeight, back = document.createElement('div');
    back.className = 'sky';
    back.style.background = sky;
    const name = document.createElement('div'), line = document.createElement('div');
    name.className = 'name';
    name.textContent = settings.title.toUpperCase();
    line.className = 'line';
    const said = settings.line ?? greetingFor(settings.greetings, hour);
    const size = Math.min(innerWidth * 1.09 / Math.max(5, settings.title.length), innerHeight * (phone ? .11 : .15), 124);
    const pale = !night && light.sun.elevation > 4;
    // A wide screen has little sky over the roofs: the line goes above the name, clear of the towers.
    const small = Math.max(17, size * .36), first = (settings.title_y ?? (phone ? 6.5 : 3.6)) * innerHeight / 100;
    const glow = pale ? '0 0 14px #ffffffb0,0 0 3px #ffffff80' : '0 0 .5em #0a122455,0 1px 3px #0a122480';
    name.style.cssText = `top:${first + (phone ? 0 : 1.45 * small)}px;font-size:${size.toFixed(1)}px;color:${pale ? '#2b3a4e' : '#fbf0d6'};text-shadow:${glow}`;
    line.style.cssText = `top:${first + (phone ? 1.14 * size : 0)}px;font-size:${small.toFixed(1)}px;color:${pale ? '#8a4b1c' : '#ffd58c'};text-shadow:${glow}`;
    // The word of the view one enters is lit, the others are dim. They end on the buttons that say the same (opening-flight.js).
    state.line = line;
    state.said = said.split(' ').map((word, i, all) => {
      const span = document.createElement('span');
      span.textContent = word;
      if (settings.lit && word !== settings.lit) span.style.opacity = .5;
      line.append(span, i < all.length - 1 ? ' ' : '');
      return {word, span};
    });
    cover.setAttribute('role', 'img');
    cover.setAttribute('aria-label', settings.title + '. ' + said);
    state.haze = night ? .92 : .85;
    cover.style.setProperty('--far', state.haze);
    air.style.cssText = 'inset:0';
    if (form !== 'still') for (const {image, seconds, drift} of falling(degrees) ?? []) {
      const sheet = document.createElement('div');
      sheet.className = 'fall';
      sheet.style.cssText = `background:${image};--x:${drift * 360}px;animation-duration:${seconds.toFixed(1)}s;${drift < 0 ? 'left:0;right:-360px' : ''}`;
      air.append(sheet);
    }
    // The mist of the hour that opening-flight.js lets pass between the picture and the town.
    const soft = [0, .12, .5, .88, 1].map((a, i) => [`rgba(${haze},${a})`, bank.edge * i / 4]), whole = 2 * bank.edge + bank.core;
    mist.className = 'mist';
    mist.style.cssText = `display:none;left:0;right:0;top:0;height:${100 * whole}vh;transform:translateY(${100 * bank.start}vh);background:radial-gradient(60% 9% at 24% 44%,#ffffff${night ? '0c' : '66'},transparent),radial-gradient(75% 8% at 80% 58%,#ffffff${night ? '0a' : '4d'},transparent),linear-gradient(`
      + [...soft.map(([c, at]) => `${c} ${100 * at / whole}%`), ...soft.reverse().map(([c, at]) => `${c} ${100 * (1 - at / whole)}%`)].join() + ')';
    cover.append(back, name, mist, air, line);
    Object.assign(state, {sky: back, name, air, bank: mist});
    let picture = shot.picture ?? null;
    if (!picture) try { picture = JSON.parse(localStorage.getItem(nextKey))?.[shot.file] ?? null; } catch {}
    document.head.append(style);
    if (picture) draw(picture);
    else (window.__pictureRequest?.file === shot.file ? window.__pictureRequest.response : fetch(shot.file, {priority: 'high'})).then(r => r.ok ? r.json() : null).then(found => { if (found?.version === 1) draw(found, true); }).catch(() => {});
    document.body.append(cover);
    // A slow start says what it is doing, in the map's own words.
    const words = document.createElement('div');
    words.className = 'words';
    words.style.color = pale && degrees.snow > .5 ? '#2b3a4e' : '#fff';
    words.style.textShadow = pale && degrees.snow > .5 ? 'none' : '0 1px 3px #000a';
    timers.push(setTimeout(() => {
      const say = () => { words.textContent = document.getElementById('scene-status-step')?.textContent ?? ''; };
      say(); cover.append(words);
      requestAnimationFrame(() => { words.style.opacity = 1; });
      const every = setInterval(say, 400);
      stop.signal.addEventListener('abort', () => clearInterval(every));
      state.words = words;
    }, WORDS_MS));
  }
  performance.mark?.('opening-painted');
  timers.push(setTimeout(() => end(false), PATIENCE_MS));

  function remember() {
    if (index < 0) return;
    try { localStorage.setItem(key, JSON.stringify({last: form === 'full' || !previous?.last ? Date.now() : previous.last, index})); } catch {}
    // The next visit starts at the next house: its picture is kept now, when nobody waits for it.
    const next = [...new Set([true, false].map(dark => settings.shots[following(settings.shots, index, dark)]))].filter(shot => !shot.picture);
    const keep = async () => {
      const kept = {};
      for (const {file} of next) {
        const picture = await fetch(file).then(r => r.ok ? r.json() : null).catch(() => null);
        if (picture?.version === 1) kept[file] = picture;
      }
      try { localStorage.setItem(nextKey, JSON.stringify(kept)); } catch {}
    };
    setTimeout(keep, 8000);
  }
  // Takes the cover away in `ms`. The map under it can be used from the first of them.
  function leave(ms) {
    if (!cover.isConnected || cover.dataset.leaving) return;
    cover.dataset.leaving = '1';
    cover.animate([{opacity: 1}, {opacity: 0}], {duration: ms, easing: 'ease-in-out', fill: 'forwards'}).finished.catch(() => {}).then(() => { cover.remove(); style.remove(); });
  }
  function end(seen = true, fade = 350) {
    if (stop.signal.aborted) return;
    timers.forEach(clearTimeout);
    stop.abort();
    leave(fade);
    document.body.classList.remove('postcard-active');
    document.body.classList.add('opening-over');
    setTimeout(() => document.body.classList.remove('opening-over'), 900);
    if (seen) remember();
    window.__postcard = null;
    state.release?.();
    performance.mark?.('opening-over');
  }
  // Any tap, key or wheel: straight to the map. The event goes on to the map, so a drag already moves it; that a mere tap does not
  // also pick a house nobody had seen is main.js's part.
  function skip(event) {
    if (event.type === 'keydown' && ['Shift', 'Control', 'Alt', 'Meta'].includes(event.key)) return;
    if (state.skipped !== null) return;
    state.skipped = performance.now();
    if (!state.player?.hurry?.()) end(true, 220);
  }
  for (const type of ['pointerdown', 'keydown', 'wheel', 'touchstart']) window.addEventListener(type, skip, {capture: true, passive: true, signal: stop.signal});
  window.addEventListener('pagehide', () => end(false, 0), {once: true, signal: stop.signal});
  return state;
}
