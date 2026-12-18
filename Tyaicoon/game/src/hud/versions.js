// SPDX-License-Identifier: GPL-3.0-or-later
// A switch between versions of one city, e.g. today and long ago. Every version is a scene of its own in the same
// coordinates (experience.views: [{label, scene: folder, bbox}]), so a switch reopens the present view in the other one.
import {folderOf, versionUrl} from './version-url.js';
import './versions.css';

export function installVersions(hud, {views, sceneUrl, defaultScene, currentUrl}) {
  if (!(views?.length > 1)) return;
  const group = document.createElement('div');
  group.className = 'hud-versions';
  group.setAttribute('role', 'group');
  group.setAttribute('aria-label', 'Version of the city');
  for (const view of views) {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = view.label;
    const here = folderOf(sceneUrl) === view.scene;
    button.setAttribute('aria-pressed', String(here));
    if (!here) button.addEventListener('click', () => {
      location.assign(versionUrl(String(currentUrl()), sceneUrl, defaultScene, view));
    });
    group.append(button);
  }
  hud.append(group);
}
