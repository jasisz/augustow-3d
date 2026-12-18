// SPDX-License-Identifier: GPL-3.0-or-later
export const folderOf = url => new URL(url, 'http://x/').pathname.split('/').at(-2);

// The address of `view` for the view at `href`. The camera stays unless it looks outside the other scene.
export function versionUrl(href, sceneUrl, defaultScene, view) {
  const url = new URL(href);
  const scene = sceneUrl.replace(/[^/]+(?=\/scene\.json)/, view.scene);
  if (folderOf(defaultScene) === view.scene) url.searchParams.delete('scene');
  else url.searchParams.set('scene', scene);
  const [lon, lat] = (url.searchParams.get('cam') ?? '').split(',').map(Number);
  const [west, south, east, north] = view.bbox ?? [-180, -90, 180, 90];
  if (!(lon >= west && lon <= east && lat >= south && lat <= north)) url.searchParams.delete('cam');
  url.searchParams.set('intro', '0');
  return url;
}
