// SPDX-License-Identifier: GPL-3.0-or-later
// A switch between versions of one city, e.g. today and long ago. Every version is a scene of its own in the same
// coordinates (experience.views: [{label, scene: folder, bbox}]), so a switch reopens the present view in the other one.
import {tr} from '../locale.js';
import {folderOf, versionUrl} from './version-url.js';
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

export function installVersions(hud, {views, sceneUrl, defaultScene, currentUrl, currentCamera, frame}) {
  arrive();
  if (!(views?.length > 1)) return;
  const group = document.createElement('div');
  group.className = 'hud-versions';
  group.setAttribute('role', 'group');
  group.setAttribute('aria-label', tr('Version of the city'));
  for (const view of views) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = view.label;
    const here = folderOf(sceneUrl) === view.scene;
    button.setAttribute('aria-pressed', String(here));
    if (!here) {
      const address = versionUrl(location.href, sceneUrl, defaultScene, view).searchParams.get('scene') ?? defaultScene;
      button.addEventListener('pointerenter', () => { fetch(address).catch(() => {}); }, {once: true});
      button.addEventListener('click', () => {
        const url = versionUrl(String(currentUrl()), sceneUrl, defaultScene, view, currentCamera());
        for (const other of group.children) other.setAttribute('aria-pressed', String(other === button));
        // Only the same place can dissolve; a jump to the other scene's home opens plainly.
        if (url.searchParams.has('cam')) {
          try {
            sessionStorage.setItem('version-fade', JSON.stringify({at: Date.now(), label: view.label, image: picture(frame)}));
          } catch {}                                  // no room or no store: switch without the dissolve
        }
        location.assign(url);
      });
    }
    group.append(button);
  }
  hud.append(group);
}
