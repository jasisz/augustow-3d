// SPDX-License-Identifier: GPL-3.0-or-later
// The places from which known photographs were taken (experience.photos: [{title, credit, url, aspect, camera:
// [lon, lat, height_m, heading_deg, tilt_deg, fov_deg, roll_deg]}]). A marker stands at each place; choosing it puts the
// camera there with the photographer's own lens (camera-rig.js hold). The photographs themselves are never shown: the
// card names them and links to their page. The view travels with a switch to another version of the city.
import {tr} from '../locale.js';
import {decodePhoto} from './share.js';
import './photo-spots.css';

const M_PER_DEGREE = 111320, TOGETHER_M = 15, SEEN_M = 2600;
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

// The vertical angle of view that fits the whole picture: a screen narrower than the print needs a wider one.
export function fittingFov(fov, aspect, screen) {
  if (!(aspect > screen)) return fov;
  return Math.min(110, 2 * Math.atan(Math.tan(fov * Math.PI / 360) * aspect / screen) * 180 / Math.PI);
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
  let shown = null, turn = 0;

  const screenAspect = () => canvas.clientWidth / Math.max(1, canvas.clientHeight);
  function stand({camera: {lon, lat, height, fov, ...look}, aspect}) {
    const [x, z] = model.project([lon, lat]);
    controls.hold({position: {x, y: model.elevation(x, z) + height, z}, ...look, fov: fittingFov(fov, aspect, screenAspect())});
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
  const same = (photo, now) => Math.abs(photo.camera.tilt - now.tilt) < .004 && Math.abs(Math.sin(photo.camera.heading - now.heading)) < .004 &&
    Math.abs(now.fov / fittingFov(photo.camera.fov, photo.aspect, screenAspect()) - 1) < .02;

  return function frame() {
    const photo = present(), now = photo && standing();
    if (photo !== shown) {
      shown = photo;
      card.hidden = !photo;
      if (photo) describe(photo);
    }
    // The edge of the print, as long as nobody has turned the camera.
    const framed = Boolean(photo?.aspect && same(photo, now));
    outline.hidden = !framed;
    if (framed) {
      const height = Math.min(canvas.clientHeight, canvas.clientWidth / photo.aspect);
      outline.style.height = `${height}px`;
      outline.style.width = `${height * photo.aspect}px`;
    }
    const away = controls.held();
    const eye = controls.object.position, box = hud.getBoundingClientRect();
    for (const {button, point: {x, z}, height} of markers) {
      const y = model.elevation(x, z) + height, at = away ? null : controls.projectToClient({x, y, z});
      button.hidden = !at || at.behind || Math.hypot(eye.x - x, eye.y - y, eye.z - z) > SEEN_M ||
        at.x < box.left - 30 || at.x > box.right + 30 || at.y < box.top - 30 || at.y > box.bottom + 50;
      if (!button.hidden) button.style.transform = `translate(${(at.x - box.left).toFixed(1)}px, ${(at.y - box.top).toFixed(1)}px)`;
    }
  };
}
