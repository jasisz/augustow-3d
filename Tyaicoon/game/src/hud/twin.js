// SPDX-License-Identifier: GPL-3.0-or-later
// The other version of the city (versions.js), kept open under this one so that the switch is at once.
// On a computer with room for it the page opens the other version in a frame of its own once this one is complete. The
// frame lies unseen over the map and sleeps: it follows the camera when that has come to rest, fetches the tiles of the
// new place and draws a picture only when some have arrived. A switch wakes it and lets it appear; the version that is
// covered goes to sleep. Where there is no room (phones, little memory) the files of the other version near the camera
// are fetched ahead instead, and the switch opens the page anew.
import {within} from './version-url.js';
import {createVersionPrefetch} from './version-prefetch.js';
export {within};

const FADE_MS = 350, WAIT_MS = 900, FOLLOW_MS = 400, START_MS = 1200, AHEAD_M = 450, PATIENCE_MS = 30000;
const METRES_LAT = 111132, METRES_LON = 111320;       // as geometry.js

export const isTwin = () => typeof location !== 'undefined' && window.parent !== window && new URLSearchParams(location.search).has('twin');
const host = () => (isTwin() ? window.parent : window);
const plain = url => { const to = new URL(url); to.searchParams.delete('twin'); return to; };

// Go to another page: always as the whole window, never inside the frame.
export const navigate = url => host().location.assign(plain(url));
// The address bar belongs to the version on the screen.
export function showAddress(url, {asleep = window.__version?.asleep ?? isTwin()} = {}) {
  if (!asleep) host().history.replaceState(host().history.state, '', plain(url));
}

// May this device keep two versions open? `memory` in GB, undefined where the browser does not tell.
export const roomForTwin = ({memory, touch, saveData, profile}) => profile === 'high' && !touch && !saveData && (memory ?? 8) >= 8;

// The tile files of `manifest` whose cells lie within `radius` metres of a place.
export function tilesNear(manifest, {lon, lat}, radius = AHEAD_M) {
  const [lon0, lat0] = manifest.origin, size = manifest.tile_size_m;
  const x = (lon - lon0) * METRES_LON * Math.cos(lat0 * Math.PI / 180), z = (lat0 - lat) * METRES_LAT;
  const apart = (at, cell) => Math.max(cell * size - at, 0, at - (cell + 1) * size);
  return manifest.tiles.filter(t => Math.hypot(apart(x, t.column), apart(z, t.row)) <= radius).map(t => t.file);
}

// `view` is this page's city (main.js): state() → {url, key, camera, photo, time, names}, apply(state), settled(),
// sleep(on) and bbox. For prefetch, onMove(listener) reports camera changes
// and leaves(manifest, state) selects the other scene's visible leaf files.
// `address()` is the other version's page, `sceneAddress` its scene.json.
export function installTwin({view, address, sceneAddress, profile, bbox}) {
  const page = window.__version = {...view, asleep: false, ready: false, back: null,
    sleep: on => { page.asleep = on; view.sleep(on); }};
  const complete = Promise.resolve(window.__sceneReady).then(() => view.settled()).then(() => {
    if (isTwin()) page.sleep(true);
    page.ready = true;
  });
  if (isTwin()) { page.asleep = true; complete.catch(() => {}); return () => Boolean(page.back?.()); }

  let frame = null, shown = false, moving = false, seen = null, given = null;
  const other = () => { try { const v = frame?.contentWindow.__version; return v?.ready ? v : null; } catch { return null; } };
  const pair = twin => (shown ? [twin, page] : [page, twin]);
  const place = state => state.photo ?? state.camera;
  // A click before the other version is complete waits for it: it is half loaded, and a new page would begin again.
  let waiting = null;
  function wait(button, leave) {
    if (waiting) return true;
    button?.classList.add('waiting');
    const since = performance.now();
    const end = () => { clearInterval(waiting); waiting = null; button?.classList.remove('waiting'); };
    waiting = setInterval(() => {
      if (other()) { end(); if (!change()) leave?.(); } else if (performance.now() - since > PATIENCE_MS) { end(); leave?.(); }
    }, 60);
    return true;
  }
  // True when the switch is made here; false leaves it to a new page.
  function change(button, leave) {
    const twin = other();
    if (!twin) return frame ? wait(button, leave) : false;
    twin.back = () => change();
    if (moving) return true;
    const [from, to] = pair(twin), state = from.state();
    if (!within(to.bbox, place(state))) return false;
    moving = true;
    to.apply(state);
    to.sleep(false);
    Promise.race([to.settled(), new Promise(done => setTimeout(done, WAIT_MS))]).catch(() => {}).then(() => {
      shown = !shown;
      frame.classList.toggle('shown', shown);
      frame.inert = !shown;
      (shown ? frame.contentWindow : window).focus();
      setTimeout(() => {
        from.sleep(true);
        showAddress(to.state().url, {asleep: false});
        given = null;
        moving = false;
      }, FADE_MS + 50);
    });
    return true;
  }
  function follow() {
    const twin = other();
    if (!twin || moving || document.hidden) return;
    twin.back = () => change();
    const [from, to] = pair(twin), state = from.state(), rested = state.key === seen;
    seen = state.key;
    if (!rested || state.key === given || !within(to.bbox, place(state))) return;
    given = state.key;
    to.apply(state);
  }
  const canKeepOpen = () => roomForTwin({memory: navigator.deviceMemory, touch: matchMedia('(pointer: coarse)').matches,
    saveData: navigator.connection?.saveData, profile});
  let prefetch;
  function ahead(intent) {
    if (navigator.connection?.saveData) return;
    prefetch ??= createVersionPrefetch({view, at: new URL(sceneAddress, location.href), bbox});
    return prefetch(intent);
  }
  change.intent = () => {
    if (frame || canKeepOpen()) return false;
    ahead(true);
    return true;
  };
  complete.then(() => new Promise(done => setTimeout(done, START_MS))).then(() => {
    if (canKeepOpen()) {
      const url = address();
      url.searchParams.set('twin', '1');
      frame = document.createElement('iframe');
      frame.id = 'twin';
      frame.inert = true;
      frame.allow = 'clipboard-write; web-share; fullscreen';
      frame.src = url;
      document.body.append(frame);
      setInterval(follow, FOLLOW_MS);
    } else return ahead(false);
  }).catch(() => {});                                 // the plain switch still works
  return change;
}
