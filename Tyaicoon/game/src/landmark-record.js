import {falteringSign} from './part-light.js';

// The game still needs roof anchors and the window description after the
// worker has built the meshes. Survey and inline builds keep the full model.
export function modelTop(record) {
  if (record.modelTop != null) return record.modelTop;
  let top = 0;
  for (const part of record.parts ?? []) {
    const rise = part.height ?? part.size?.[1] ?? 0;
    top = Math.max(top, (part.center?.[1] ?? 0) + rise / 2);
  }
  return top;
}

export const hasLitWindows = record => record.hasLitWindows ?? Boolean(record.parts?.some(part => part.illumination === 'window'));

export function leafRecord(tile) {
  if (!tile.architecture?.length) return tile;
  // Packed mesh references index these arrays, including overlays and memorials.
  const architecture = tile.architecture.map(record => {
    const {parts, ...fields} = record;
    const falters = falteringSign(record);
    return {...fields, modelTop: modelTop(record), hasLitWindows: hasLitWindows(record), ...(falters ? {falters} : {})};
  });
  return {...tile, architecture};
}
