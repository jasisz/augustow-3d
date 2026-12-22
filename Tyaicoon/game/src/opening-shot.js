// SPDX-License-Identifier: GPL-3.0-or-later
// What the two halves of the "one window" opening share: the page's prepared picture (opening-page.js) and the live flight that
// takes over from it (opening-flight.js). Numbers only: no page, no three.js.

// The prepared picture shows 60 degrees from top to bottom and is 1048 x 800 (scripts/opening-capture.mjs).
export const PICTURE = {width: 1048, height: 800, half: Math.tan(Math.PI / 6)};
const HALF_WIDTH = PICTURE.half * PICTURE.width / PICTURE.height;

// Half the view's height at distance 1. A phone held upright sees the house from side to side, a wide screen the same height
// as the game's lens or a little more, and neither sees past the edge of the picture.
export function lens(aspect) {
  return Math.min(PICTURE.half, HALF_WIDTH / aspect, Math.max(.24 / aspect, .42));
}
// Where the picture lies on a page of w x h: its scale and its top left corner.
export function placed(w, h) {
  const scale = h / (2 * lens(w / h)) / (PICTURE.height / (2 * PICTURE.half));
  return {scale, left: w / 2 - scale * PICTURE.width / 2, top: h / 2 - scale * PICTURE.height / 2};
}

export const FORMS = {full: {atLeast: 1500, flight: 2600}, short: {atLeast: 350, flight: 1000}, own: {atLeast: 0, flight: 900}, still: {atLeast: 500, flight: 0}};

const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export {smooth};
// The bank of mist between the picture and the town, in heights of the screen: a soft edge, a core that covers everything, a soft
// edge. It passes from above to below between the shares `from` and `to` of the flight and covers the whole screen at `middle`.
const EDGE = .9, CORE = 1.3;
export const bank = {from: .03, to: .55, edge: EDGE, core: CORE, start: -(2 * EDGE + CORE)};
bank.middle = bank.from + (bank.to - bank.from) * (CORE + EDGE - .15) / (1 - bank.start);
// The share of the way to the home view: under way when the mist opens, then a long soft landing.
export const ease = u => 1 - (1 - Math.min(1, Math.max(0, u))) ** 2.2;
// Metres round the front of the view that have woken up after the share u of the flight: from where the mist opens to the end.
export const awake = u => 25 + 1500 * Math.min(1, Math.max(0, (u - .3) / .62)) ** 1.9 + 60000 * Math.max(0, u - .9);

// Whether an opening plays, and which: null, or {form, index}. Forms: `full` (first visit, and after absence_days), `short` (other
// visits: the next house, about a second), `own` (a shared link: the veil lifts from its own view), `still` (reduced motion).
export function chooseOpening(settings, params, {survey, reduced, travel, inside, fading, last = 0, index = -1, now = Date.now()} = {}) {
  const asked = params.get('intro'), wanted = asked === '3' || ['full', 'short'].includes(params.get('introForm'));
  if (!settings || survey || travel || inside || fading || params.has('photo') || params.has('bench') || params.has('shots') ||
      params.has('walk') || params.has('view') || params.get('perf') === 'report' || (asked !== null && asked !== '3')) return null;
  const shots = settings.shots ?? [];
  if (params.has('cam')) return reduced ? null : {form: 'own', index: -1};
  if (!shots.length) return null;
  const named = shots.findIndex(shot => shot.id === params.get('introShot'));
  const seen = last > 0 && Number.isInteger(index) && index >= 0;
  const next = named >= 0 ? named : seen ? (index + 1) % shots.length : 0;
  if (reduced) return {form: 'still', index: next};
  const away = now - last >= (settings.absence_days ?? 14) * 86400000;
  const form = params.get('introForm') === 'short' ? 'short' : wanted || !(last > 0) || away ? 'full' : 'short';
  return {form, index: next};
}
