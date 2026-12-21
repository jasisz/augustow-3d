// SPDX-License-Identifier: GPL-3.0-or-later
// The places from which known photographs were taken (experience.photos: [{title, credit, url, aspect, camera:
// [lon, lat, height_m, heading_deg, tilt_deg, fov_deg, roll_deg], image}]). A marker stands at each place; choosing it puts the
// camera there with the photographer's own lens (camera-rig.js hold). The card names the photograph and links to its page.
// An entry with `image`, a file name in the site's photos/ folder, also lays the picture over the view, and a slider fades
// between the two: give it only to pictures that may be published. The print stays on its place in the world, so it can be
// zoomed into and looked around in together with the city behind it. On a phone the rest of the interface steps aside and the
// print takes the room the card leaves free. The view travels with a switch to another version of the city.
import {tr} from '../locale.js';
import {decodePhoto} from './share.js';
import {fittingFov, fittingPose, printCorners, quadTransform} from './photo-print.js';
import './photo-spots.css';

// Markers reach farther the higher the camera: from the street only the nearby ones show, so they do not crowd a
// view taken from the ground; from above the town all of them do.
const M_PER_DEGREE = 111320, TOGETHER_M = 15, SEEN_M = 2600, NEAR_M = 120, REACH = 8;
export const markerReach = above => Math.min(SEEN_M, Math.max(NEAR_M, above * REACH));
const metresApart = (a, b) => Math.hypot((a.lon - b.lon) * M_PER_DEGREE * Math.cos(a.lat * Math.PI / 180), (a.lat - b.lat) * M_PER_DEGREE);

// Entries with a readable camera; photographs taken from one spot share a marker.
export function photoPlaces(photos = []) {
  const places = [];
  for (const photo of photos) {
    const camera = decodePhoto((photo.camera ?? []).join(','));
    if (!camera || !photo.title) continue;
    const entry = {...photo, camera}, place = places.find(p => metresApart(p[0].camera, camera) < TOGETHER_M);
    if (place) place.push(entry);
    else places.push([entry]);
  }
  return places;
}

export function installPhotoSpots(hud, {photos, controls, model, canvas, standing, reducedMotion}) {
  const places = photoPlaces(photos);
  if (!places.length) return null;
  const markers = places.map(place => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'photo-spot';
    button.title = button.ariaLabel = `${tr('Stand where the photographer stood')}: ${place[0].title}`;
    button.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h4l2-3h6l2 3h4v11H3z"/><circle cx="12" cy="13" r="3.6"/></svg>';
    button.addEventListener('click', () => open(place[0], true));
    const {lon, lat, height} = place[0].camera, [x, z] = model.project([lon, lat]);
    hud.append(button);
    return {button, point: {x, z}, height};
  });
  const outline = document.createElement('div'), card = document.createElement('div');
  outline.className = 'photo-frame';
  card.className = 'photo-card';
  card.setAttribute('role', 'status');
  outline.hidden = card.hidden = true;
  hud.append(outline, card);
  const hint = document.createElement('small');
  hint.className = 'photo-hint';
  hint.textContent = tr('Spread two fingers to look closer');
  const print = document.createElement('img');
  print.hidden = true;
  // A dropped connection must not lose the picture: ask again a few times, and only then show the city alone.
  let asked = 0, again = 0;
  const load = src => { clearTimeout(again); asked = 0; print.src = src; };
  print.addEventListener('error', () => {
    if (asked++ >= 3) { print.hidden = true; return; }
    const src = print.getAttribute('src');
    again = setTimeout(() => { print.removeAttribute('src'); print.src = src; }, 400 * 2 ** asked);
  });
  outline.append(print);
  let shown = null, turn = 0, whole = document.createElement('button');

  const screenAspect = () => canvas.clientWidth / Math.max(1, canvas.clientHeight);
  const PHONE = globalThis.matchMedia?.('(max-width: 700px), (max-height: 500px)');
  // The part of the screen left to the print: on a phone the card stands below it, or beside it when the phone lies on its side.
  function room() {
    const width = canvas.clientWidth, height = canvas.clientHeight;
    if (!PHONE?.matches || card.hidden) return {left: 0, top: 0, width, height};
    if (width > height) return {left: card.offsetWidth + 10, top: 10, width: Math.max(80, width - card.offsetWidth - 20), height: height - 20};
    return {left: 5, top: 62, width: width - 10, height: Math.max(80, height - 62 - card.offsetHeight - 16)};
  }
  const fitted = photo => fittingPose(photo.camera, photo.aspect, {width: canvas.clientWidth, height: canvas.clientHeight}, room());
  function stand(photo) {
    if (photo !== shown) show(photo);
    whole.hidden = true;                                          // measured without it, and with the hint
    hint.hidden = false;
    const {lon, lat, height, roll} = photo.camera, [x, z] = model.project([lon, lat]);
    controls.hold({position: {x, y: model.elevation(x, z) + height, z}, roll, ...fitted(photo)});
  }
  function show(photo) {
    shown = photo;
    card.hidden = !photo;
    if (photo) describe(photo);
  }
  async function open(photo, fly) {
    const mine = ++turn;
    if (fly && !reducedMotion) {
      const {lon, lat, height, heading} = photo.camera, [x, z] = model.project([lon, lat]);
      const landed = await controls.flyTo({target: {x, y: model.elevation(x, z) + height, z}, distance: 45, azimuth: -heading, polar: 1.35});
      if (!landed || mine !== turn) return;
    }
    stand(photo);
  }
  function describe(photo) {
    const place = places.find(p => p.includes(photo)), text = document.createElement('div'), name = document.createElement('strong');
    name.textContent = photo.title;
    text.append(name, photo.credit ?? '');
    if (photo.url) {
      const link = document.createElement('a');
      Object.assign(link, {href: photo.url, target: '_blank', rel: 'noopener', textContent: tr('See the photograph')});
      text.append(photo.credit ? ' · ' : '', link);
    }
    const button = (label, kind, act) => {
      const b = document.createElement('button');
      Object.assign(b, {type: 'button', textContent: label, onclick: act});
      b.dataset.kind = kind;
      return b;
    };
    card.replaceChildren(text);
    print.hidden = !(photo.image && photo.aspect);
    if (!print.hidden) {
      print.alt = photo.title;
      load(`${import.meta.env?.BASE_URL ?? '/'}photos/${photo.image}`);
      const fade = document.createElement('label'), slider = document.createElement('input');
      fade.className = 'photo-fade';
      Object.assign(slider, {type: 'range', min: 0, max: 100, value: 100, ariaLabel: tr('Fade between the city and the photograph')});
      const fadeTo = () => { print.style.opacity = slider.value / 100; };
      slider.addEventListener('input', () => {
        if (outline.hidden) stand(photo);                         // turned away from it altogether: back to the photographer's view
        fadeTo();
      });
      fadeTo();
      fade.append(tr('City'), slider, tr('Photograph'));
      card.append(fade);
    }
    whole = button(tr('Whole picture'), 'whole', () => stand(photo));
    whole.hidden = true;
    hint.hidden = false;
    card.append(hint, whole);
    if (place.length > 1) card.append(button(tr('Another picture from here'), 'more', () => open(place[(place.indexOf(photo) + 1) % place.length], false)));
    card.append(button(tr('Back to the map'), 'back', () => controls.release()));
  }
  // The photograph whose place and direction the held camera has now, or null.
  function present() {
    const now = standing();
    if (!now) return null;
    const turned = p => Math.abs(Math.atan2(Math.sin(p.camera.heading - now.heading), Math.cos(p.camera.heading - now.heading)));
    const near = photo => metresApart(photo.camera, now) < 1.5 && Math.abs(photo.camera.height - now.height) < 1.5;
    if (shown && near(shown)) return shown;                     // looking around keeps the card
    return places.flat().filter(near).sort((a, b) => turned(a) - turned(b) || Math.abs(a.camera.fov - now.fov) - Math.abs(b.camera.fov - now.fov))[0] ?? null;
  }
  const same = (a, b) => Math.abs(a.tilt - b.tilt) < .004 && Math.abs(Math.sin(a.heading - b.heading)) < .004 && Math.abs(a.fov / b.fov - 1) < .02;

  let screen = '', whereItWas = false, laid = '';
  // The print where it belongs: its corners seen through the camera of this moment.
  function lay(photo) {
    const eye = controls.object.position, box = hud.getBoundingClientRect();
    const at = printCorners(photo.camera, photo.aspect).map(([x, y, z]) => controls.projectToClient({x: eye.x + x, y: eye.y + y, z: eye.z + z}));
    outline.hidden = at.some(p => p.behind);
    if (outline.hidden) return;
    const corners = at.map(p => ({x: p.x - box.left, y: p.y - box.top}));
    const width = Math.round(Math.min(2400, Math.max(40, Math.hypot(corners[2].x - corners[3].x, corners[2].y - corners[3].y)))), height = Math.round(width / photo.aspect);
    const style = `width:${width}px;height:${height}px;transform:${quadTransform(width, height, corners)}`;
    if (style !== laid) outline.style.cssText = laid = style;
  }
  return function frame() {
    const photo = present();
    const size = `${canvas.clientWidth}x${canvas.clientHeight}`;
    if (photo !== shown) {
      show(photo);
      // A link carries the photographer's own lens, or the one that fitted another screen.
      const now = photo && standing();
      if (photo?.aspect && [photo.camera.fov, fittingFov(photo.camera.fov, photo.aspect, screenAspect())].some(fov => same(now, {...photo.camera, fov}))) stand(photo);
    } else if (photo?.aspect && size !== screen && whereItWas) stand(photo);      // a phone was turned: the whole print again, unless somebody zoomed
    screen = size;
    if (photo?.aspect) {
      whereItWas = same(standing(), fitted(photo));
      if (whole.hidden !== whereItWas) { whole.hidden = whereItWas; hint.hidden = !whereItWas; }
      lay(photo);
    } else outline.hidden = true;
    const away = controls.held();
    const eye = controls.object.position, box = hud.getBoundingClientRect();
    const reach = markerReach(eye.y - model.elevation(eye.x, eye.z));
    for (const {button, point: {x, z}, height} of markers) {
      const y = model.elevation(x, z) + height, at = away ? null : controls.projectToClient({x, y, z});
      button.hidden = !at || at.behind || Math.hypot(eye.x - x, eye.y - y, eye.z - z) > reach ||
        at.x < box.left - 30 || at.x > box.right + 30 || at.y < box.top - 30 || at.y > box.bottom + 50;
      if (!button.hidden) button.style.transform = `translate(${(at.x - box.left).toFixed(1)}px, ${(at.y - box.top).toFixed(1)}px)`;
    }
  };
}
