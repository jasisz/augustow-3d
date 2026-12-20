// SPDX-License-Identifier: GPL-3.0-or-later
// A switch between versions of one city, e.g. today and long ago. Every version is a scene of its own in the same
// coordinates (experience.views: [{label, scene: folder, bbox}]), so a switch reopens the present view in the other one.
import {tr} from '../locale.js';
import {folderOf, versionUrl} from './version-url.js';
import {calendarFor, SEASONS, season, seasonDay, seasonOf} from '../season.js';
import {citySettings} from '../city-settings.js';
import {validDate} from '../start-time.js';
import {installTwin, isTwin, navigate} from './twin.js';
import './versions.css';

const PICTURE_WIDTH = 1920, WAIT_MS = 12000;

// The frame on the screen, small enough for the session store.
function picture(frame) {
  const source = frame(), scale = Math.min(1, PICTURE_WIDTH / source.width);
  const copy = document.createElement('canvas');
  copy.width = Math.round(source.width * scale);
  copy.height = Math.round(source.height * scale);
  copy.getContext('2d').drawImage(source, 0, 0, copy.width, copy.height);
  return copy.toDataURL('image/jpeg', 0.88);
}

// index.html put the other version's last frame over the map: let it dissolve once this one is complete.
async function arrive() {
  const veil = document.getElementById('version-fade');
  if (!veil) return;
  await Promise.race([Promise.resolve(window.__sceneReady).catch(() => {}), new Promise(done => setTimeout(done, WAIT_MS))]);
  await new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)));
  veil.classList.add('leaving');
  setTimeout(() => veil.remove(), 1900);
}

// Leave for `url` with the present picture held over it. Only the same place can dissolve.
function leave(url, label, frame) {
  if (url.searchParams.has('cam') || url.searchParams.has('photo')) {
    try {
      sessionStorage.setItem('version-fade', JSON.stringify({at: Date.now(), label, image: picture(frame)}));
    } catch {}                                        // no room or no store: switch without the dissolve
  }
  navigate(url);
}

const SIGNS = {spring: '🌱', summer: '☀️', autumn: '🍂', winter: '❄️'};
const NAMES = {spring: 'Spring', summer: 'Summer', autumn: 'Autumn', winter: 'Winter'};
// The calendar: a field with the shown day, and a mark for each season that turns to a typical day of it.
function installSeasons(hud, {today, starts, sceneUrl, defaultScene, currentUrl, currentCamera, frame}) {
  const group = document.createElement('div');
  group.className = 'hud-versions hud-seasons';
  group.setAttribute('role', 'group');
  group.setAttribute('aria-label', tr('Date and season'));
  function open(date, name) {
    const url = versionUrl(String(currentUrl()), sceneUrl, defaultScene, {scene: folderOf(sceneUrl)}, currentCamera());
    url.searchParams.delete('season');
    url.searchParams.set('date', date);
    leave(url, tr(NAMES[name]), frame);
  }
  for (const name of SEASONS) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = SIGNS[name];
    button.title = tr(NAMES[name]);
    button.setAttribute('aria-label', tr(NAMES[name]));
    button.setAttribute('aria-pressed', String(name === season));
    button.addEventListener('click', () => {
      const date = seasonDay(name, today(), starts);
      if (name === season && date === today() && !new URLSearchParams(location.search).has('season')) return;
      for (const other of group.querySelectorAll('button')) other.setAttribute('aria-pressed', String(other === button));
      open(date, name);
    });
    group.append(button);
  }
  const field = document.createElement('input');
  field.type = 'date';
  field.value = today();
  field.title = tr('Date');
  field.setAttribute('aria-label', tr('Date'));
  // Typing passes through half-written dates: go when the field is left, or Enter or the calendar has settled it.
  let typing = false;
  const go = () => {
    if (/^[12]\d{3}-/.test(field.value) && validDate(field.value) && field.value !== today())
      open(field.value, seasonOf(field.value, starts));
  };
  field.addEventListener('keydown', event => { event.stopPropagation(); typing = event.key !== 'Enter'; if (!typing) go(); });
  field.addEventListener('change', () => { if (!typing) go(); });
  field.addEventListener('blur', go);
  let selected = season;
  document.addEventListener('city-time-change', () => {
    if (document.activeElement !== field) field.value = today();
    if (selected === season) return;
    selected = season;
    SEASONS.forEach((name, i) => group.children[i].setAttribute('aria-pressed', String(name === season)));
  });
  group.append(field);
  hud.append(group);
}

export function installVersions(hud, {views, seasons, clock, sceneUrl, defaultScene, currentUrl, currentCamera, frame, twinView, profile}) {
  arrive();
  if (seasons && clock) installSeasons(hud, {today: () => clock.date(),
    starts: calendarFor(seasons, citySettings.seasons), sceneUrl, defaultScene, currentUrl, currentCamera, frame});
  if (!(views?.length > 1)) return;
  const group = document.createElement('div');
  group.className = 'hud-versions';
  group.setAttribute('role', 'group');
  group.setAttribute('aria-label', tr('Version of the city'));
  // Two versions: the other one is kept open, or its files near by (twin.js).
  const far = views.length === 2 ? views.find(view => folderOf(sceneUrl) !== view.scene) : null;
  const away = view => versionUrl(String(currentUrl()), sceneUrl, defaultScene, view, currentCamera());
  const manifestUrl = view => versionUrl(location.href, sceneUrl, defaultScene, view).searchParams.get('scene') ?? defaultScene;
  const switchOver = far && twinView && (isTwin() || window.parent === window) ? installTwin({view: twinView, profile, address: () => away(far),
    sceneAddress: manifestUrl(far), bbox: far.bbox}) : () => false;
  for (const view of views) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = view.label;
    const here = folderOf(sceneUrl) === view.scene;
    button.setAttribute('aria-pressed', String(here));
    if (!here) {
      let requested = false;
      const intent = () => {
        if (navigator.connection?.saveData || switchOver.intent?.() || requested) return;
        requested = true;
        fetch(manifestUrl(view)).catch(() => {});
      };
      button.addEventListener('pointerenter', intent);
      button.addEventListener('touchstart', intent, {passive: true});
      button.addEventListener('click', () => {
        const open = () => {
          const url = away(view);
          for (const other of group.children) other.setAttribute('aria-pressed', String(other === button));
          leave(url, view.label, frame);
        };
        if (!switchOver(button, open)) open();  // a jump to the other scene's home opens plainly
      });
    }
    group.append(button);
  }
  hud.append(group);
}
