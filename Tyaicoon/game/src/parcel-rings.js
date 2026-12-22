// SPDX-License-Identifier: GPL-3.0-or-later
// Ground parcels of a leaf's record on their way from the tile worker to the page, which needs them only to say what lies
// under a click. Copying thousands of small coordinate arrays between threads costs the page more than the rest of the
// record, so the worker packs them into buffers and transfers those. No three.js here.

// The parcels with `geometry` {type, flat (Float64Array, lon lat per position), ends (positions after each ring), rings (rings
// after each polygon)} instead of coordinates, and without `kept`, which only a parent needs (parcel-pieces.js).
export function packParcels(parcels) {
  const polygonsOf = geometry => geometry.type === 'MultiPolygon' ? geometry.coordinates : [geometry.coordinates];
  let positions = 0, ringCount = 0, polygonCount = 0;
  for (const {geometry} of parcels) for (const rings of polygonsOf(geometry)) {
    polygonCount++;
    ringCount += rings.length;
    for (const ring of rings) positions += ring.length;
  }
  const flat = new Float64Array(2 * positions), ends = new Int32Array(ringCount), rings = new Int32Array(polygonCount);
  let at = 0, endAt = 0, ringAt = 0;
  return parcels.map(({kept, geometry, ...parcel}) => {
    const from = at, endFrom = endAt, ringFrom = ringAt;
    for (const polygon of polygonsOf(geometry)) {
      for (const ring of polygon) {
        for (const position of ring) { flat[at++] = position[0]; flat[at++] = position[1]; }
        ends[endAt++] = (at - from) / 2;
      }
      rings[ringAt++] = endAt - endFrom;
    }
    return {...parcel, geometry: {type: geometry.type, flat: flat.subarray(from, at), ends: ends.subarray(endFrom, endAt), rings: rings.subarray(ringFrom, ringAt)}};
  });
}

// A leaf's record as the worker sends it on. The buffers to transfer are added to `transfers` (a Set).
export function releaseTile(tile, transfers) {
  const {samples, present} = tile.terrain ?? {};
  if (ArrayBuffer.isView(samples)) transfers.add(samples.buffer);
  if (ArrayBuffer.isView(present?.slots)) transfers.add(present.slots.buffer);
  if (!tile.land_cover?.length) return tile;
  const parcels = packParcels(tile.land_cover), {flat, ends, rings} = parcels[0].geometry;
  transfers.add(flat.buffer).add(ends.buffer).add(rings.buffer);
  return {...tile, land_cover: parcels};
}

// Whether a position lies in the parcel, packed or not, by the even-odd rule in each polygon (hydrography.js pointInRings).
export function pointInParcel(x, y, geometry) {
  const {flat, ends, rings} = geometry.flat ? geometry : packParcels([{geometry}])[0].geometry;
  let ring = 0;
  for (const last of rings) {
    let inside = false;
    for (; ring < last; ring++) {
      const start = ring ? ends[ring - 1] : 0, end = ends[ring];
      for (let i = start, j = end - 1; i < end; j = i++) {
        const ax = flat[2 * i], ay = flat[2 * i + 1], bx = flat[2 * j], by = flat[2 * j + 1];
        if (ay > y !== by > y && x < (bx - ax) * (y - ay) / (by - ay) + ax) inside = !inside;
      }
    }
    if (inside) return true;
  }
  return false;
}
