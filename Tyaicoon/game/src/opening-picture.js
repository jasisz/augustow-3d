// SPDX-License-Identifier: GPL-3.0-or-later
// The prepared picture of an opening (harness/opening_picture.py) as SVG, in the light of one instant and one season. Plain
// strings and numbers: it runs in the page's inline script before the first paint, and in node.
const SIXTY_FOUR = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
const part = (text, i) => [0, 1, 2].map(k => SIXTY_FOUR.indexOf(text[3 * i + k]) / 63 * 255);
const mix = (a, b, t) => a.map((v, k) => v + (b[k] - v) * t);
const css = colour => '#' + colour.map(v => Math.round(Math.min(255, Math.max(0, v))).toString(16).padStart(2, '0')).join('');
export const parts = hex => [16, 8, 0].map(shift => hex >> shift & 255);

// Where an elevation falls between the photographed ones: [index of the lower, share of the upper].
export function between(list, elevation) {
  if (elevation <= list[0]) return [0, 0];
  for (let i = 1; i < list.length; i++) if (elevation <= list[i]) return [i - 1, (elevation - list[i - 1]) / (list[i] - list[i - 1])];
  return [list.length - 2, 1];
}

// {far, near}: the markup of the two layers. `degrees` is season-calendar.js degreesOn: {snow, bare, turned, fresh}. `lamps`: markup for
// the lights of the far and the near layer, which stand on the walls and behind the trees.
export function pictureLayers(picture, {elevation, degrees = {}, lamps = ['', '']}) {
  const [i, u] = between(picture.sun.summer, elevation), [j, v] = between(picture.sun.winter, elevation);
  const snow = Math.min(1, Math.max(0, degrees.snow ?? 0)), layers = {far: '', near: ''};
  // With the sun low the model's shadows are nearly black. A drawing may show a little more.
  const dim = Math.min(1, Math.max(0, (elevation + 6) / 5)) * Math.min(1, Math.max(0, (16 - elevation) / 5)) * (1 - snow);
  const lifted = colour => css(colour.map(v => 255 * (Math.max(0, v) / 255) ** (1 - .3 * dim)));
  const put = (near, path, colour, more = '') => {
    // The hairline of the same colour closes the seams between neighbouring shapes.
    layers[near ? 'near' : 'far'] += `<path fill="${colour}" stroke="${colour}"${more} d="${path}"/>`;
  };
  const sort = near => {
    for (const [path, close, row] of picture.planes) {
      if (close !== near) continue;
      const table = picture.colours[row];
      const dry = mix(part(table, i), part(table, i + 1), u), white = mix(part(table, 6 + j), part(table, 7 + j), v);
      put(near, path, lifted(mix(dry, white, snow)));
    }
    layers[near ? 'near' : 'far'] += lamps[near];
    if ((degrees.bare ?? 0) > .6) {
      for (const [path, close, table] of picture.branches) if (close === near)
        put(near, path, lifted(mix(part(table, j), part(table, j + 1), v)), ' fill-rule="evenodd" stroke-width=".3" transform="scale(2)"');
    } else for (const [path, close, table] of picture.leaves) {
      if (close !== near) continue;
      const green = mix(part(table, i), part(table, i + 1), u), noon = part(table, 5);
      // The colour of the season at noon, in the light of the hour.
      const own = degrees.turned ? mix(noon, part(table, 6), degrees.turned) : degrees.fresh ? mix(noon, part(table, 7), degrees.fresh) : noon;
      put(near, path, lifted(green.map((c, k) => c * own[k] / Math.max(8, noon[k]))), ' transform="scale(2)"');
    }
  };
  sort(0);
  // The ground goes on under the houses close by, which move away first.
  const table = picture.colours[picture.ground], ground = lifted(mix(mix(part(table, i), part(table, i + 1), u), mix(part(table, 6 + j), part(table, 7 + j), v), snow));
  layers.far = `<path fill="${ground}" d="M-600 ${.56 * picture.height}h2300v1200h-2300z"/>` + layers.far;
  sort(1);
  return layers;
}
