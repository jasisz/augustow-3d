import test from 'node:test';
import assert from 'node:assert/strict';
import {decodeHeights, paintBase, basePalette, localPalette, surroundedPalette} from '../src/base-paint.js';
import {selectionName} from '../src/selection-label.js';
import {coverageChannels} from '../src/base-layer.js';

test('survey colour fades inside the union while geometry keeps its own outer blend', () => {
  const width = 12, height = 9;
  const surveyed = new Uint8Array(width * height);
  for (let y = 1; y < 8; y++) surveyed.fill(255, y * width + 1, y * width + 11);
  const heights = new Uint8Array(surveyed.length).fill(200);
  const channels = coverageChannels(surveyed, heights, width, height);
  const row = Array.from({length: width}, (_, x) => channels[2 * (4 * width + x) + 1]);
  assert.deepEqual(row, [0, 0, 128, 255, 255, 255, 255, 255, 255, 128, 0, 0]);
  assert.equal(channels[2 * (4 * width + 1)], 200);
});

function mockContext() {
  const calls = [];
  const ctx = {calls};
  for (const name of ['fillRect', 'beginPath', 'moveTo', 'lineTo', 'closePath', 'fill', 'stroke']) {
    ctx[name] = (...args) => calls.push({name, args});
  }
  for (const prop of ['fillStyle', 'strokeStyle', 'lineWidth']) {
    Object.defineProperty(ctx, prop, {set(value) { calls.push({name: prop, value}); }, get() { return undefined; }});
  }
  return ctx;
}

test('decodeHeights decodes row-delta decimetres to metres', () => {
  const out = decodeHeights({columns: 3, rows: 2, heights: [10, 5, -3, 20, 0, 1]});
  const expected = [1, 1.5, 1.2, 2, 2, 2.1];
  assert.equal(out.length, 6);
  expected.forEach((v, i) => assert.ok(Math.abs(out[i] - v) < 1e-6, `index ${i}: ${out[i]} vs ${v}`));
});

test('paintBase fills ground, traces water and orders roads minor to major', () => {
  const ctx = mockContext();
  const base = {
    rect: [0, 0, 1000, 1000],
    water: [['water', [[100, 100, 50, 0, 0, 50, -50, 0]]]],
    green: [['forest', [[200, 200, 50, 0, 0, 50, -50, 0]]]],
    estimated_surfaces: [['pitch', [[200, 200, 50, 0, 0, 50, -50, 0]]]],
    surfaces: [['parking', [[200, 200, 50, 0, 0, 50, -50, 0]]]],
    landuse: [],
    roads: {primary: [[0, 500, 1000, 0]], local: [[500, 0, 0, 1000]]},
    rails: {},
    rivers: {},
    road_width_m: {primary: 16, local: 7},
  };
  paintBase(ctx, base, 100);
  const calls = ctx.calls;
  assert.deepEqual(calls[0], {name: 'fillStyle', value: basePalette.ground});
  assert.deepEqual(calls[1], {name: 'fillRect', args: [0, 0, 100, 100]});

  const moves = calls.filter(c => c.name === 'moveTo');
  assert.deepEqual(moves.map(c => c.args).find(a => a[0] === 10 && a[1] === 10), [10, 10]);
  assert.ok(calls.some(c => c.name === 'fillStyle' && c.value === basePalette.water));
  const fills = calls.filter(c => c.name === 'fillStyle').map(c => c.value);
  assert.ok(fills.indexOf(basePalette.surfaces.pitch) < fills.indexOf(basePalette.green.forest));
  assert.ok(fills.indexOf(basePalette.green.forest) < fills.indexOf(basePalette.surfaces.parking));
  assert.ok(fills.indexOf(basePalette.surfaces.parking) < fills.indexOf(basePalette.water));

  const widths = [];
  let strokeColour;
  const strokes = [];
  for (const c of calls) {
    if (c.name === 'lineWidth') widths.push(c.value);
    if (c.name === 'strokeStyle') strokeColour = c.value;
    if (c.name === 'stroke') strokes.push({width: widths[widths.length - 1], colour: strokeColour});
  }
  const local = strokes.findIndex(s => s.colour === basePalette.road.local);
  const casing = strokes.findIndex(s => s.colour === basePalette.casing);
  const primary = strokes.findIndex(s => s.colour === basePalette.road.primary);
  assert.ok(local >= 0 && casing >= 0 && primary >= 0);
  assert.ok(local < primary, 'local before primary');
  assert.ok(casing < primary, 'casing before primary');
  assert.ok(Math.abs(strokes[primary].width - 1.6) < 1e-9);
  assert.ok(Math.abs(strokes[casing].width - 2.2) < 1e-9);
  assert.ok(strokes.every(s => s.width >= 0.6));
});

test('paintBase never strokes thinner than the minimum width', () => {
  const ctx = mockContext();
  paintBase(ctx, {rect: [0, 0, 10000, 10000], roads: {path: [[0, 0, 100, 100]]}, road_width_m: {path: 2.5}}, 100);
  const widths = ctx.calls.filter(c => c.name === 'lineWidth').map(c => c.value);
  assert.ok(widths.length > 0);
  assert.ok(widths.every(w => w >= 0.6));
  assert.equal(widths[0], 0.6);
});

test('road colours follow the surface through window filtering and keep class widths and casing', async () => {
  const {indexBaseVectors} = await import('../src/base-window.js');
  const base = {rect: [0, 0, 1000, 1000], road_width_m: {local: 7, primary: 16},
    roads: {local: [900, 10, 20, 30, 40, 50].map(x => [x, 20, 0, 40]), primary: [[10, 50, 90, 0]]},
    road_surfaces: {local: ['gravel', 'sett', null, 'paving_stones', 'ground', 'unknown'], primary: ['asphalt']}};
  const view = [0, 0, 100, 100], nearby = indexBaseVectors(base)(view);
  assert.deepEqual(nearby.road_surfaces.local, base.road_surfaces.local.slice(1));
  for (const [data, palette] of [[base, basePalette], [nearby, localPalette]]) {
    const ctx = mockContext();
    paintBase(ctx, data, 100, palette, view);
    const strokes = ctx.calls.filter(c => c.name === 'strokeStyle').map(c => c.value);
    assert.deepEqual(strokes, [palette.casing, ...(data === base ? [palette.surfaces.gravel] : []),
      palette.surfaces.roadSetts, palette.road.local, palette.surfaces.roadPavers,
      palette.surfaces.earth, palette.surfaces.asphalt]);
    const widths = ctx.calls.filter(c => c.name === 'lineWidth').map(c => c.value);
    assert.equal(widths[0], 22);
    assert.ok(widths.slice(1, -1).every(width => width === 7));
    assert.equal(widths.at(-1), 16);
  }
});

test('selectionName', () => {
  assert.equal(selectionName({id: 'building-1', properties: {height_m: 10, name: 'Town Hall'}}), 'Town Hall');
  assert.equal(selectionName({id: 'trip-1', properties: {kind: 'bus', name: '1G · Station'}}), '1G · Station');
  assert.equal(selectionName({id: 'x', properties: {kind: 'water', waterType: 'river'}}), 'River');
  assert.equal(selectionName({id: 'y', properties: {kind: 'tree'}}), 'Tree');
  assert.equal(selectionName(null), 'Selected object');
});

test('declutter keeps the larger district when names would overlap, and both when apart', async () => {
  const {declutter} = await import('../src/base-layer.js');
  const a = {x: 100, y: 100, w: 120, h: 18, priority: 5};
  const b = {x: 150, y: 105, w: 120, h: 18, priority: 9};
  const c = {x: 400, y: 300, w: 120, h: 18, priority: 1};
  const kept = declutter([a, b, c], {width: 800, height: 600});
  assert.deepEqual([...kept].sort(), [1, 2]);
  // Equal priority: the one nearer the screen centre wins.
  const near = {x: 390, y: 300, w: 100, h: 18, priority: 2}, far = {x: 420, y: 305, w: 100, h: 18, priority: 2};
  assert.deepEqual([...declutter([far, near], {width: 800, height: 600})], [1]);
  assert.equal(declutter([], {}).size, 0);
});

test('a local base window keeps the crossing paths and holes in source coordinates', async () => {
  const {indexBaseVectors} = await import('../src/base-window.js');
  const loops = [[50, 50, 200, 0, 0, 200, -200, 0], [100, 100, 50, 0, 0, 50, -50, 0]];
  const base = {rect: [-300, -500, 700, 500], green: [['park', loops]], surfaces: [['parking', loops]],
    roads: {local: [[0, 130, 300, 0], [900, 900, 20, 0]]}};
  const view = [-200, -400, -100, -300];
  const nearby = indexBaseVectors(base)(view);
  assert.equal(nearby.green[0][1].length, 2);
  assert.equal(nearby.surfaces[0][1].length, 2);
  assert.equal(nearby.roads.local.length, 1);
  const ctx = mockContext();
  paintBase(ctx, nearby, 100, basePalette, view);
  assert.deepEqual(ctx.calls.filter(c => c.name === 'moveTo').map(c => c.args), [[-50,-50],[0,0],[-50,-50],[0,0],[-100,30]]);
});

test('height blending closes exposed tile boundaries without changing shared leaf edges or colour coverage', async () => {
  const {tileBoundaryBlend, coverageChannels} = await import('../src/base-layer.js');
  const width = 100, height = 100;
  const survey = new Uint8Array(width * height).fill(255);
  const original = new Uint8Array(width * height).fill(255);
  const rects = [[200, 200, 1000, 1800], [1000, 200, 1800, 1800]];
  const red = tileBoundaryBlend(original, rects, [0, 0, 2000, 2000], width, height, 20);
  const at = (x, z) => red[z * width + x];
  assert.equal(at(9, 50), 0, 'outside the tile union');
  assert.equal(at(10, 50), 0, 'first texel inside the exposed edge');
  assert.equal(at(11, 50), 0, 'second texel inside the exposed edge');
  assert.ok(at(13, 50) > 0 && at(13, 50) < 255, 'smooth transition');
  assert.equal(at(49, 50), 255, 'west side of shared leaf boundary');
  assert.equal(at(50, 50), 255, 'east side of shared leaf boundary');
  const before = coverageChannels(survey, original, width, height);
  const after = coverageChannels(survey, red, width, height);
  for (let k = 0; k < survey.length; k++) assert.equal(after[2 * k + 1], before[2 * k + 1]);
});

test('local water uses the lit river tone while the overview keeps its map tint', () => {
  const base = {rect: [0, 0, 100, 100], roads: {}, rails: {},
    water: [['water', [[0, 0, 70, 0, 0, 70, -70, 0]]]]};
  for (const [palette, expected] of [[basePalette, '#4f6e72'], [localPalette, '#4b584e']]) {
    const ctx = mockContext();
    paintBase(ctx, base, 100, palette);
    assert.ok(ctx.calls.some(c => c.name === 'fillStyle' && c.value === expected));
  }
});

test('a base with painted surroundings takes one water colour for both maps and changes nothing else', () => {
  assert.equal(surroundedPalette(basePalette, undefined), basePalette);
  const [overview, local] = [basePalette, localPalette].map(palette => surroundedPalette(palette, true));
  assert.equal(overview.water, local.water);
  assert.deepEqual({...overview, water: basePalette.water}, basePalette);
  assert.deepEqual({...local, water: localPalette.water}, localPalette);
});

test('dry soil has one tone near and far, apart from sand, earth and gravel, and is no street to the snow', async () => {
  const [{rasterParcels}, {surface}, {readFile}] = await Promise.all([import('../src/land-cover.js'), import('../src/terrain-palette.js'), import('node:fs/promises')]);
  assert.equal(typeof rasterParcels, 'function');
  for (const palette of [basePalette, localPalette]) assert.equal(palette.surfaces.dry_soil, surface.drySoil);
  const rgb = hex => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16));
  for (const other of ['sand', 'earth', 'gravel', 'meadow']) {
    const [a, b] = [rgb(surface.drySoil), rgb(surface[other])];
    assert.ok(Math.hypot(...a.map((v, i) => v - b[i])) > 14, other);
  }
  const source = await readFile(new URL('../src/base-layer.js', import.meta.url), 'utf8');
  const list = source.slice(source.indexOf('const streets = ['), source.indexOf('const nearest'));
  assert.ok(list.includes('surfaces.sand') && !list.includes('dry_soil'));
});
