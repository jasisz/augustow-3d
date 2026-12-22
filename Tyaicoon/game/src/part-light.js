// SPDX-License-Identifier: GPL-3.0-or-later
// Lit parts of a landmark (docs/SCENES.md, "Lit parts"): neon tubes, lamps, and the glow they throw on a wall. The field
// `light` of a part names a colour it sends out after dusk, for the whole part or for each vertex. It joins the attribute and
// the material of lit windows (architecture.js), so a sign adds no draw call, no shader program and no light source, and it
// comes on and goes out with them.
//
// `light.falters` lets some of it fail now and then, like an old tube: it stutters, stays dark for a while, stutters again and
// is back. That is the only thing here that moves, and the viewer draws on demand, so createFalter asks for frames during a
// stutter alone, and only for a sign that somebody can be looking at. All faltering signs share one level, lampFalter.
import {Color} from 'three';

export const lampFalter = {value: 1};

const each = (value, i) => Array.isArray(value) ? value[i] : value;

// The nightSurface values of a lit part: four for the part, or four per vertex when a list is given. The first is 10 plus the
// share that falters (0 when `steady`), the others are linear light.
export function lightOf({color, strength = 1, falters}, vertices, steady = false) {
  const share = steady || !falters ? 0 : falters.share ?? 1;
  const count = Array.isArray(color) || Array.isArray(share) ? vertices : 1, out = new Float32Array(4 * count), tint = new Color();
  for (let i = 0; i < count; i++) {
    tint.set(each(color, i));
    out[4 * i] = 10 + each(share, i);
    out[4 * i + 1] = tint.r * strength; out[4 * i + 2] = tint.g * strength; out[4 * i + 3] = tint.b * strength;
  }
  return out;
}

// What the main thread keeps of a record's faltering parts, or null: the times of its events in seconds.
export function falteringSign(record) {
  if (record.falters) return record.falters;
  const part = record.parts?.find(part => part.light?.falters);
  if (!part) return null;
  const {every_s = [50, 130], dark_s = [5, 20]} = part.light.falters;
  return {every_s, dark_s};
}

// Level of the light over a stutter, [milliseconds, level]: two soft dips, so fewer than three flashes a second.
const FAIL = [[0, 1], [120, .3], [330, .85], [560, .15], [800, .6], [1050, 0]];
const RETURN = [[0, 0], [160, .45], [380, .08], [700, .8], [950, .4], [1300, 1]];
export const FAIL_MS = FAIL.at(-1)[0], RETURN_MS = RETURN.at(-1)[0];

function levelAt(keys, ms) {
  let i = 1;
  while (i < keys.length - 1 && keys[i][0] < ms) i++;
  const [t0, a] = keys[i - 1], [t1, b] = keys[i], t = Math.min(1, Math.max(0, (ms - t0) / (t1 - t0)));
  return a + (b - a) * t * t * (3 - 2 * t);
}

// Small seeded generator (mulberry32): the gaps are irregular, and the same for the same seed at any frame rate.
export function seeded(seed) {
  return () => {
    seed = seed + 0x6D2B79F5 | 0;
    let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

// The event of the faltering signs. `watched()` returns the times {every_s, dark_s} of a sign that is lit, near and in view, or
// null; it is asked when an event is due and while the light is out, not on every frame. `requestRender` asks for one frame.
// Timers wake it, so nothing runs in between; `frame(now)` is called by the viewer's loop and returns at once when idle.
// `now`, `setTimer` and `clearTimer` can be replaced by a test.
export function createFalter({watched, requestRender, seed = 1, still = () => false, now = () => performance.now(),
  setTimer = (f, ms) => setTimeout(f, ms), clearTimer = id => clearTimeout(id)}) {
  const random = seeded(seed), between = ([a, b]) => 1000 * (a + (b - a) * random());
  let state = 'lit', started = 0, timer = null, darkFor = 0, usual = [50, 130], disposed = false;
  const LOOK_AGAIN_MS = 5000, FRAME_MS = 36;     // a stutter is drawn at the beat of the traffic, not at the display's own rate
  let drawn = 0;
  const show = level => {
    if (lampFalter.value === level) return;
    lampFalter.value = level;
    requestRender();
  };
  const wait = (ms, next) => { clearTimer(timer); timer = setTimer(() => { timer = null; if (!disposed) next(); }, ms); };
  function rest(span = usual) { state = 'lit'; show(1); wait(between(span), due); }
  function due() {
    const sign = still() ? null : watched();
    if (!sign) return wait(LOOK_AGAIN_MS, due);  // lit, and nobody at it: no frame is drawn
    usual = sign.every_s;
    begin(sign.dark_s);
  }
  function begin(dark) {
    darkFor = between(dark);
    state = 'failing'; started = now();
    requestRender();
  }
  function back() {
    if (still() || !watched()) return rest();
    state = 'returning'; started = now();
    requestRender();
  }
  wait(between(usual), due);
  return {
    get state() { return state; },
    // Every frame of the viewer. Asks for one only during a stutter.
    frame(time = now()) {
      if (state === 'lit' || state === 'dark') return false;
      if (still()) { rest(); return false; }
      const ms = time - started;
      if (state === 'failing' && ms >= FAIL_MS) { state = 'dark'; show(0); wait(darkFor, back); return false; }
      if (state === 'returning' && ms >= RETURN_MS) { rest(); return false; }
      if (time - drawn < FRAME_MS) return true;
      drawn = time;
      lampFalter.value = levelAt(state === 'failing' ? FAIL : RETURN, Math.max(0, ms));
      requestRender();
      return true;
    },
    // Starts an event now, whatever the view (?falter=1, __viewer.camera.falter()); `dark_s` fixes how long it stays out.
    force(dark = 6) {
      if (still() || state !== 'lit') return false;
      clearTimer(timer);
      begin([dark, dark]);
      return true;
    },
    // Another picture is being drawn anyway: from far off a sign shows whole.
    drawn() { if (state === 'dark' && (still() || !watched())) { state = 'lit'; lampFalter.value = 1; wait(between(usual), due); } },
    dispose() { disposed = true; clearTimer(timer); lampFalter.value = 1; },
  };
}
