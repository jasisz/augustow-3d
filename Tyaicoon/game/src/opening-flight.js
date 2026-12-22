// SPDX-License-Identifier: GPL-3.0-or-later
// The live half of the "one window" opening (opening-page.js paints the first). The map stands at its home view the whole time,
// so tiles load for that view and nothing is asked for on the opening's account. The prepared picture sinks as if one rose from
// it, a bank of mist passes, and out of the mist comes the live town. Its camera draws back to the home view along its own line of
// sight: all it shows on the way is a part of the home view, so it never looks at streets that have not come yet. Nothing here
// waits for a tile.
import * as THREE from 'three';
import {awake, bank, ease, FORMS, smooth} from './opening-shot.js';
import {liftVeil, veil} from './opening-veil.js';

// The live scene begins this share of the home view's distance nearer. The town wakes from a point as far from the middle of the
// view towards the camera.
const CLOSER = .56, FRONT = .3, HURRY_MS = 220;

export function openingFlight(state, {mist, playable, filled, pixels, now = () => performance.now()}) {
  const {form, shot} = state, seconds = FORMS[form].flight;
  const home = {position: new THREE.Vector3(), near: 1};
  const forward = new THREE.Vector3(), centre = new THREE.Vector2();
  let last = -Infinity, cost = 0, drawing = null;
  let begun = null, warmed = false, active = false, hurried = null, done = false, share = 0;

  function along(view, target, u) {
    const left = 1 - u;
    view.getWorldDirection(forward);
    view.position.addScaledVector(forward, CLOSER * left * home.position.distanceTo(target));
    view.near = Math.min(home.near, Math.max(1, home.near * (1 - CLOSER * left)));
    view.updateProjectionMatrix();
    view.updateMatrixWorld();
  }
  // Rising above the picture: what is close sinks fast and grows, what is far sinks a little.
  function sink(layer, t, down, larger) {
    if (!layer) return;
    const go = smooth(-.3, bank.middle * 1.25, t) - smooth(-.3, bank.middle * 1.25, 0), w = innerWidth, h = innerHeight, scale = 1 + larger * go;
    layer.style.transform = `translate(${(w * (1 - scale) / 2).toFixed(1)}px,${(h * (.6 * (1 - scale) + down * go)).toFixed(1)}px) scale(${scale.toFixed(4)})`;
  }
  // The words under the name stay in the air and settle on the buttons of the map that say the same, wherever these are. A word
  // without a button goes with the mist.
  let ways = null;
  function settle(t) {
    if (!state.said || t < .5) return;
    ways ??= state.said.map(({word, span}) => {
      const button = [...document.querySelectorAll('.hud-versions button')].find(b => b.textContent.trim().toLowerCase() === word.toLowerCase());
      const a = span.getBoundingClientRect(), b = button?.getBoundingClientRect(), shown = Number(span.style.opacity || 1);
      return b?.width ? {span, shown, x: b.left + b.width / 2 - a.left, y: b.top + b.height / 2 - a.top, w: a.width / 2, h: a.height / 2, scale: Math.min(1, b.height * .5 / a.height)} : {span, shown};
    });
    for (const {span, shown, x, y, w, h, scale} of ways) {
      const go = smooth(.56, .96, t);
      if (scale === undefined) span.style.opacity = shown * (1 - smooth(.5, .64, t));
      else {
        const size = 1 + (scale - 1) * go;
        span.style.transform = `translate(${((x - w * scale) * go).toFixed(1)}px,${((y - h * scale) * go).toFixed(1)}px) scale(${size.toFixed(3)})`;
      }
    }
  }
  function sleep(view, t) {
    const radius = form === 'own' ? 9000 * t ** 2.2 : awake(t);
    veil.wave.set(centre.x, centre.y, radius, 24 + .3 * radius);
    const tall = Math.tan(view.fov * Math.PI / 360), {x, y} = pixels();
    veil.lens.set(tall * view.aspect, tall, 1 / x, 1 / y);
    const old = state.tone === 'photograph', {r, g, b} = mist();
    veil.mist.set(r, g, b, (state.night ? .3 : old ? .2 : .75) * (1 - smooth(.7, 1, t)));
    veil.mode.set(state.night ? 1 - smooth(.9, 1, t) : 0, old ? 1 - smooth(.8, 1, t) : 0);
  }

  function ripe(time) {
    const usable = playable();
    return warmed || usable !== null && time - state.painted >= state.atLeast && (time - usable >= FORMS[form].patience + (innerWidth > innerHeight ? FORMS[form].wide ?? 0 : 0) || filled());
  }
  function before(view, target) {
    if (done) return;
    const time = now();
    if (begun === null) {
      if (!ripe(time)) return;
      if (form === 'still') { done = true; state.end(true, 700); return; }
      centre.set(target.x + FRONT * (view.position.x - target.x), target.z + FRONT * (view.position.z - target.z));
      // The first frame is drawn under the picture, so that what it compiles and uploads is not seen as a stutter.
      if (warmed) {
        begun = time;
        // Of the two sheets of snow the far one stops here.
        const sheet = state.air?.children?.length > 1 && state.air.firstChild;
        if (sheet) sheet.animate([{opacity: 1}, {opacity: 0}], 400).finished.then(() => sheet.remove(), () => {});
        performance.mark?.('opening-flight');
        for (const element of [state.far, state.near, state.bank, state.name]) if (element) element.style.willChange = 'transform';
      }
      else if (state.bank) state.bank.style.display = '';  // three screens high: not painted while the map loads
      warmed = true;
    }
    const plain = begun === null ? 0 : (time - begun) / seconds;
    if (hurried === null) share = plain;
    const t = hurried === null ? plain : share + (1 - share) * smooth(0, HURRY_MS, time - hurried);
    if (t >= 1) { done = true; liftVeil(); state.end(true, 900); return; }
    active = true;
    drawing = last = time;
    home.position.copy(view.position); home.near = view.near;
    if (shot) along(view, target, ease(t));
    sleep(view, t);
    if (!shot || begun === null) return;
    // The bank of mist sinks past the camera. Behind its thickest part the picture gives way to the town.
    state.bank.style.transform = `translateY(${(100 * bank.top(t)).toFixed(2)}vh)`;
    // The name stays before the mist once the towers have sunk clear of it, and melts when the town is there.
    if (t > .13) state.name.style.zIndex = 1;
    state.name.style.opacity = (1 - smooth(bank.middle + .03, bank.middle + .2, t)).toFixed(3);
    state.name.style.transform = `translateY(${(-1.2 * smooth(bank.middle, bank.middle + .2, t)).toFixed(2)}vh) scale(${(1 + .06 * smooth(bank.middle, bank.middle + .2, t)).toFixed(4)})`;
    if (t < bank.middle) {
      sink(state.near, t, .75, .3);
      sink(state.far, t, .3, .1);
      return;
    }
    settle(t);
    for (const element of [state.sky, state.near, state.far, state.words]) if (element) element.style.display = 'none';
  }
  function after(view) {
    if (!active) return;
    active = false;
    cost += .3 * (now() - drawing - cost);
    view.position.copy(home.position); view.near = home.near;
    view.updateProjectionMatrix();
    view.updateMatrixWorld();
  }
  return {before, after,
    get running() { return warmed && !done; },
    // Whether the flight wants a frame now. A phone that needs long for one gets fewer: the rest of its time goes to the tiles
    // that are still coming.
    due: time => !done && ripe(time) && time - last > (cost < 7 ? 0 : Math.min(45, 2.5 * cost)),
    // The picture hides the whole map.
    covering: () => !done && !warmed && Boolean(state.sky) && playable() !== null && !ripe(now()),
    // A tap during the flight lands it at once, without a cut; before the flight there is nothing to land.
    hurry() {
      if (begun === null) return false;
      hurried ??= now();
      return true;
    },
    dispose() { done = true; liftVeil(); }};
}
