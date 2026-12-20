import test from 'node:test';
import assert from 'node:assert/strict';
import {Worker} from 'node:worker_threads';
import {createTileBuilder} from '../src/tile-build.js';
import {clearLandmarkHighlight, highlightLandmarks} from '../src/architecture.js';
import {buildingSummary} from '../src/object-inspection.js';
import {tallestPart} from '../src/hud/landmark-anchor.js';
import {fictionalLeaf, manifest} from './landmark-fixtures.js';

// Exercise the real worker message and transfer lists through the browser builder.
class TileWorker extends Worker {
  constructor(url) {
    const source = `
      import {parentPort, workerData} from 'node:worker_threads';
      globalThis.self = globalThis;
      globalThis.postMessage = (data, transfer) => parentPort.postMessage(data, transfer);
      await import(workerData);
      parentPort.on('message', data => self.onmessage({data}));
    `;
    super(new URL('data:text/javascript,' + encodeURIComponent(source)), {workerData: url.href});
    this.on('message', data => this.onmessage({data}));
    this.on('error', error => this.onerror(error));
  }
}

test('leaf bytes yield the same picks, highlights, roof heights and terrain as a full build', async t => {
  const tile = fictionalLeaf();
  // Keep the test independent of browser canvas textures.
  tile.buildings.length = 2;
  tile.geography = tile.geography.slice(1);
  tile.architecture[1].parts = [{...tile.architecture[0].parts[1], illumination: 'window'}];
  const inline = createTileBuilder({manifest, workers: 0});
  t.after(() => inline.dispose());
  const full = await inline.build(tile);
  t.after(() => full.dispose());
  assert.equal(inline.acceptsLeafBytes, false);
  assert.equal(full.buildingBatches[0].userData.entries[0].architecture, tile.architecture[0]);

  const previous = globalThis.Worker;
  globalThis.Worker = TileWorker;
  t.after(() => { if (previous) globalThis.Worker = previous; else delete globalThis.Worker; });
  for (const survey of [false, true]) {
    const builder = createTileBuilder({manifest, workers: 1, survey});
    t.after(() => builder.dispose());
    const bytes = new TextEncoder().encode(JSON.stringify(tile)).buffer;
    const result = await builder.build(null, {bytes});
    t.after(() => result.dispose());
    assert.equal(bytes.byteLength, 0);
    const {render} = result;
    if (survey) assert.deepEqual(render, tile);
    else {
      assert.ok(render.architecture.every(record => !('parts' in record)));
      assert.deepEqual(render.architecture.map(r => r.hasLitWindows), [false, true, false]);
    }
    assert.deepEqual(render.terrain, tile.terrain);
    assert.equal(result.elevation(150, -250), full.elevation(150, -250));
    for (const [i, record] of render.architecture.entries()) {
      assert.deepEqual(record.origin, tile.architecture[i].origin);
      assert.equal(record.target, tile.architecture[i].target);
      assert.equal(tallestPart(render.architecture, record.target), tallestPart(tile.architecture, record.target));
    }
    const batch = result.buildingBatches.find(mesh => mesh.userData.entries.some(e => e.feature.id === 'shed')).userData;
    const entry = batch.entryAt({faceIndex: batch.ends.at(-1) - 1});
    assert.equal(entry.feature, render.buildings[1]);
    assert.equal(entry.architecture, render.architecture[1]);
    const highlights = highlightLandmarks(result.buildingBatches, e => e.feature === entry.feature);
    assert.equal(highlights.length, 1);
    assert.deepEqual(highlights[0].userData.entries, [entry]);
    assert.ok(highlights[0].geometry.index.count > 0);
    clearLandmarkHighlight(highlights);
    assert.equal(highlights[0].parent, null);

    globalThis.document = {createElement: () => ({dataset: {}})};
    try {
      const row = (label, value) => { if (label === 'Light now') lighting.push(value.dataset.buildingLighting); };
      const lighting = [];
      for (const spec of render.architecture) buildingSummary({activity: {addresses: [], premises: []}}, row, null, spec);
      assert.deepEqual(lighting, ['shell', 'windows', 'shell']);
    } finally { delete globalThis.document; }
  }
});
