// SPDX-License-Identifier: GPL-3.0-or-later
// A mesh part of an architecture record as flat arrays, whichever way its tile was written: {count, xyz (Float64Array, three
// per vertex), index (Uint16Array or Uint32Array, three per triangle), samples (Float64Array, three per vertex, or null)}.
// A JSON tile lists `vertices`, `faces` and `samples`; a binary one (tile-binary.js) has whole numbers and a unit, and
// n / units is the same double the JSON would hold. The arrays are made on each call: a tile is built once.
export function meshArrays(part) {
  if (!ArrayBuffer.isView(part.grid)) return listArrays(part);
  return {count: part.grid.length / 3, xyz: metres(part.grid, part.units), index: part.index,
    samples: part.sampleGrid ? metres(part.sampleGrid, part.units) : null};
}

function metres(grid, units) {
  const out = new Float64Array(grid.length);
  for (let i = 0; i < grid.length; i++) out[i] = grid[i] / units;
  return out;
}

function points(list) {
  const out = new Float64Array(3 * list.length);
  for (let i = 0; i < list.length; i++) { const p = list[i]; out[3 * i] = p[0]; out[3 * i + 1] = p[1]; out[3 * i + 2] = p[2]; }
  return out;
}

function listArrays({vertices, faces, samples}) {
  const index = new (vertices.length > 65535 ? Uint32Array : Uint16Array)(3 * faces.length);
  for (let t = 0; t < faces.length; t++) { const f = faces[t]; index[3 * t] = f[0]; index[3 * t + 1] = f[1]; index[3 * t + 2] = f[2]; }
  return {count: vertices.length, xyz: points(vertices), index, samples: samples?.length === vertices.length ? points(samples) : null};
}
