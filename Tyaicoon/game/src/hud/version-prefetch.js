// SPDX-License-Identifier: GPL-3.0-or-later
import {within} from './version-url.js';
import {fetchNamed} from '../named-fetch.js';

const FILES = 8, BYTES = 2_000_000, REST_MS = 400;

// Only the destination grid and file costs outlive a camera move. A manifest
// download is shared across moves and both ways of touching the switch.
async function grid(at) {
  const response = await fetch(at, {priority: 'low'});
  if (!response.ok) throw new Error('Version manifest unavailable');
  const {origin, bbox, tile_size_m, tiles} = await response.json();
  return {origin, bbox, tile_size_m, tiles: (tiles ?? []).map(
    // A packed leaf (tile-pack.js) has no file of its own to warm: left out.
    ({column, row, bbox, content_bounds, file, bytes, gzip_bytes, pack}) => ({column, row, bbox, content_bounds, file: pack ? null : file, bytes, gzip_bytes}))};
}

// Charge requests at dispatch, even if a pan interrupts a partial download.
// The passive budget belongs to the page. Intent doubles it for this view.
export function createVersionPrefetch({view, at, bbox}) {
  const done = new Set();
  let manifest, current, timer, files = 0, bytes = 0;
  const allowed = (wide, size = 1) => files < FILES * (wide ? 2 : 1) && bytes + size <= BYTES * (wide ? 2 : 1);

  async function run(job) {
    const {signal} = job.controller;
    if (!job.queue) {
      const state = view.state(), place = state.photo ?? state.camera;
      if (!within(bbox, place)) return;
      const scene = await (manifest ??= grid(at).catch(() => {
        manifest = null; // A later gesture can retry a failed manifest.
        return null;
      }));
      if (!scene || signal.aborted || !within(scene.bbox, place)) return;
      job.queue = view.leaves(scene, state).slice(0, FILES * 2);
    }
    async function next() {
      while (!signal.aborted && job.queue.length && !navigator.connection?.saveData) {
        const {file, gzip_bytes, bytes: raw} = job.queue[0];
        const size = gzip_bytes ?? raw;
        if (!file || done.has(file) || !Number.isFinite(size) || size <= 0) {
          job.queue.shift();
          continue;
        }
        if (!allowed(job.wide, size)) return;
        job.queue.shift();
        files++;
        bytes += size;
        done.add(file);
        try {
          const response = await fetchNamed(new URL(file, at), {signal, priority: 'low'});
          if (response.ok) await response.arrayBuffer();
          else done.delete(file);
        } catch {
          // A cancelled file may be needed again after a turn.
          done.delete(file);
        }
      }
    }
    await Promise.all([next(), next(), next(), next()]);
    if (!allowed(true)) manifest = null;
  }

  function start(intent = false) {
    clearTimeout(timer);
    if (navigator.connection?.saveData || !allowed(intent)) return;
    const job = current ??= {controller: new AbortController()};
    job.wide ||= intent;
    return job.pending ??= run(job).catch(() => {}).finally(() => { job.pending = null; });
  }

  view.onMove(() => {
    current?.controller.abort();
    current = null;
    clearTimeout(timer);
    if (allowed(false)) timer = setTimeout(start, REST_MS);
  });
  return start;
}
