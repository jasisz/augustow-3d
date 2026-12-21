// SPDX-License-Identifier: GPL-3.0-or-later
// Tile packs (harness/tile_packs.py): leaves without buildings are stored several to a file, a JSON array whose
// items are the members' files byte for byte. A manifest entry with `pack: {file, tile: [offset, length],
// props: [offset, length]}` names its render and properties files by a URL to the pack with a fragment,
// `pack-….json#bytes=offset,length`, so every cache, queue and worker message keyed by a tile URL keeps working
// unchanged; fetchTile(url) is fetch(url) for any other URL and, for such a URL, a Response with the member's
// bytes. Each pack is downloaded once per realm (main thread, each worker) and kept while recently used, up to
// PACK_CACHE_BYTES; a failed download is forgotten at once, so the tile manager's retries ask for it again.

const MEMBER = /#bytes=(\d+),(\d+)$/;
export const PACK_CACHE_BYTES = 48 * 1024 ** 2;

// The URL of one file of a tile entry: `field` 'file' (render) or 'props'. `resolve(name)` makes a name absolute.
export function tileFileUrl(entry, field, resolve) {
  const pack = entry?.pack;
  if (!pack) return resolve(entry[field]);
  const [offset, length] = pack[field === 'file' ? 'tile' : 'props'];
  return `${resolve(pack.file)}#bytes=${offset},${length}`;
}

export function packMember(url) {
  const match = MEMBER.exec(String(url));
  return match ? {pack: String(url).slice(0, match.index), offset: Number(match[1]), length: Number(match[2])} : null;
}

const abortError = () => Object.assign(new Error('Tile load cancelled'), {name: 'AbortError'});

// A cache of pack bodies for one realm. `fetchImpl` and `limitBytes` are for tests.
export function createPackCache({fetchImpl = (...args) => globalThis.fetch(...args), limitBytes = PACK_CACHE_BYTES} = {}) {
  const packs = new Map();  // url -> {promise, bytes}, least recently used first
  let held = 0;
  const stats = {requests: 0, hits: 0, evicted: 0};
  function trim() {
    for (const [url, item] of packs) {
      if (held <= limitBytes) break;
      if (!item.bytes) continue;  // still downloading
      packs.delete(url);
      held -= item.bytes;
      stats.evicted++;
    }
  }
  function body(url) {
    const known = packs.get(url);
    if (known) {
      packs.delete(url);
      packs.set(url, known);  // most recently used
      stats.hits++;
      return known.promise;
    }
    stats.requests++;
    const item = {bytes: 0};
    // One download shared by every member: no caller's signal may cancel it.
    item.promise = Promise.resolve().then(() => fetchImpl(url)).then(response => {
      if (!response.ok) throw new Error(`Tile pack request failed (${response.status}): ${url}`);
      return response.arrayBuffer();
    }).then(buffer => {
      if (packs.get(url) === item) {
        item.bytes = buffer.byteLength;
        held += item.bytes;
        trim();
      }
      return buffer;
    }, error => {
      if (packs.get(url) === item) packs.delete(url);
      throw error;
    });
    packs.set(url, item);
    return item.promise;
  }
  async function fetchTile(url, init = {}) {
    const member = packMember(url);
    if (!member) return fetchImpl(url, init);
    const signal = init.signal;
    if (signal?.aborted) throw abortError();
    let onAbort;
    const aborted = signal ? new Promise((_, reject) => {
      onAbort = () => reject(abortError());
      signal.addEventListener('abort', onAbort, {once: true});
    }) : null;
    try {
      const buffer = await (aborted ? Promise.race([body(member.pack), aborted]) : body(member.pack));
      const end = member.offset + member.length;
      if (end > buffer.byteLength) throw new Error(`Tile pack ${member.pack} is shorter than its member (${end} bytes)`);
      return new Response(buffer.slice(member.offset, end), {status: 200, headers: {'Content-Type': 'application/json'}});
    } finally {
      if (onAbort) signal.removeEventListener('abort', onAbort);
    }
  }
  return {fetchTile, stats, get bytes() { return held; }, get size() { return packs.size; }};
}

const shared = createPackCache();
// fetch(url, init) for tile files: a pack member's bytes for a member URL (tileFileUrl), fetch otherwise.
export const fetchTile = (url, init) => shared.fetchTile(url, init);
export const packStats = () => ({...shared.stats, bytes: shared.bytes, packs: shared.size});
