// The page before any module or the scene file has loaded (game/README.md, "Start in time"). vite.config.js
// bundles this file with start-time.js and sun.js into a small classic script inlined as the first element of
// index.html's body, so it runs before the first paint, with no request of its own. It
// - lays the page out as the game view when the game view will open (main.js decides with the same surveyRequested),
//   so the Survey masthead and sidebar do not flash first;
// - paints the page and the map behind the canvas with the sky colour of the city clock's starting instant, so a
//   night start does not open on a pale map;
// - asks for the scene file (requestScene), which the viewer would otherwise ask for only once its script has run.
// The scene file is not read yet, so the clock is the bundled daylight profile of the default city: ?time= on its
// date, else the instant the clock saved in this tab's session, else the city's own time now (the present instant in
// the profile's time zone): the same instant the clock starts at, since the game opens at the city's time now.
import {setSkyLook} from './sun.js';
import {clockStorageKey, hexColor, lightAt, startInstant} from './start-time.js';

// Survey mode: asked for, or implied by a capture, study or benchmark flag (main.js).
export function surveyRequested(params) {
  const flag = params.get('survey');
  return flag === '1' || (flag !== '0' && (params.get('shots') === '1' || params.get('bench') === '1' ||
    ['view', 'blind', 'stop'].some(key => params.has(key)) || params.get('street') === '1'));
}

// profiles: [{timeZone, date, latitude, longitude}] (the bundled daylight profiles). Returns what the page shows.
export function startPage({search = '', storage = null, now = Date.now(), profiles = []} = {}) {
  const params = new URLSearchParams(search);
  const game = !surveyRequested(params);
  const profile = profiles[0];
  if (!game || !profile) return {game, color: null, source: null};
  let saved = null;
  try { saved = JSON.parse(storage?.getItem(clockStorageKey(profile.timeZone, profile.date)) ?? 'null'); } catch {}
  setSkyLook(params.get('night') === '1' ? 1 : 2);  // the readable night is the default; ?night=1 the earlier one
  const start = startInstant({spec: profile, search, saved, now});
  const light = lightAt(start.instant, profile.latitude, profile.longitude);
  setSkyLook(1);
  return {game, color: hexColor(light.background), source: start.source, instant: start.instant};
}

// The scene file the viewer is about to read (main.js sceneUrl): `scene` is the page's own, ?scene= another one. A plain
// request handed over, not a preload link: browsers differ on whether a revalidating fetch may use a preload, and one
// that may not would download the file twice.
// `pictures`: the first drawing of an opening (opening-page.js) for scenes other than the page's own, which has its drawing in the
// page. Asked for here, before the scripts take the line.
export function requestScene(win, scene, pictures = {}) {
  const params = new URLSearchParams(win.location.search), url = params.get('scene') || scene;
  if (pictures[url] && !params.has('cam') && !params.has('photo') && params.get('intro') !== '0') {
    win.__pictureRequest = {file: pictures[url], response: win.fetch(pictures[url], {priority: 'high'})};
    win.__pictureRequest.response.catch(() => {});
  }
  const response = win.fetch(url, {cache: 'no-cache'});
  response.catch(() => {});  // the viewer asks again and reports it
  win.__sceneRequest = {url, response};
}
// The page's request for `url`, once; null when it asked for another file or not at all.
export function takeSceneRequest(win, url) {
  const request = win.__sceneRequest;
  win.__sceneRequest = null;
  return request?.url === url ? request.response : null;
}

export function applyStartPage(doc, win, profiles) {
  let storage = null;
  try { storage = win.sessionStorage; } catch {}
  const page = startPage({search: win.location.search, storage, now: Date.now(), profiles});
  const root = doc.documentElement;
  // The script is the first element of <body> (index.html): the body exists, the rest of the page does not yet.
  if (page.game) doc.body.classList.add('game-view');
  if (page.color) {
    root.style.setProperty('--start-sky', page.color);
    doc.querySelector('meta[name="theme-color"]')?.setAttribute('content', page.color);
  }
  return page;
}
