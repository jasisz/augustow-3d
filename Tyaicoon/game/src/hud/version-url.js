// SPDX-License-Identifier: GPL-3.0-or-later
export const folderOf = url => new URL(url, 'http://x/').pathname.split('/').at(-2);
export function within(bbox, {lon, lat}) {
  const [west, south, east, north] = bbox ?? [-180, -90, 180, 90];
  return lon >= west && lon <= east && lat >= south && lat <= north;
}

// The address of `view` for the view at `href`. The camera stays unless it looks outside the other scene.
// `camera` (share.js) places it to the centimetre, finer than a shared link, so that the two pictures lie on each other.
export function versionUrl(href, sceneUrl, defaultScene, view, camera) {
  const url = new URL(href), degrees = angle => angle * 180 / Math.PI;
  if (camera) url.searchParams.set('cam', [camera.lon.toFixed(7), camera.lat.toFixed(7), camera.distance.toFixed(2),
    (((degrees(-camera.azimuth) % 360) + 360) % 360).toFixed(3), Math.min(89, degrees(camera.polar)).toFixed(3)].join(','));
  const scene = sceneUrl.replace(/[^/]+(?=\/scene\.json)/, view.scene);
  if (folderOf(defaultScene) === view.scene) url.searchParams.delete('scene');
  else url.searchParams.set('scene', scene);
  // A camera on a tripod (`photo`) stands still in both versions, wherever it looks.
  const held = url.searchParams.get('photo');
  const [lon, lat] = (held ?? url.searchParams.get('cam') ?? '').split(',').map(Number);
  if (!within(view.bbox, {lon, lat})) {
    url.searchParams.delete('cam');
    url.searchParams.delete('photo');
  } else if (held) url.searchParams.delete('cam');
  url.searchParams.set('intro', '0');
  return url;
}
