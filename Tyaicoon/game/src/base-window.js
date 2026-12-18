// Retain compact copies of the mapped vectors in the base worker. A local repaint scans bounding boxes,
// then decodes only the paths intersecting the camera window. All coordinates stay relative to base.rect.
function packGroup(records, polygon, tags) {
  const count = records.length;
  const bounds = new Float32Array(count * 4);
  const offsets = new Uint32Array(count + 1);
  const classes = [];
  const classIds = new Uint16Array(count);
  const pathsOf = record => polygon ? record[1] : [record];
  let length = 0;
  records.forEach((record, i) => {
    offsets[i] = length;
    for (const path of pathsOf(record)) length += path.length + 1;
    if (polygon || tags) {
      const label = polygon ? record[0] : tags[i];
      let id = classes.indexOf(label);
      if (id < 0) id = classes.push(label) - 1;
      classIds[i] = id;
    }
  });
  offsets[count] = length;
  const coords = new Int32Array(length);
  records.forEach((record, i) => {
    let pos = offsets[i], west = Infinity, north = Infinity, east = -Infinity, south = -Infinity;
    for (const path of pathsOf(record)) {
      coords[pos++] = path.length;
      coords.set(path, pos);
      pos += path.length;
      let x = 0, z = 0;
      for (let k = 0; k < path.length; k += 2) {
        x += path[k]; z += path[k + 1];
        west = Math.min(west, x); east = Math.max(east, x);
        north = Math.min(north, z); south = Math.max(south, z);
      }
    }
    bounds.set([west, north, east, south], i * 4);
  });
  return ([x0, z0, x1, z1], selectedTags) => {
    const found = [];
    for (let i = 0; i < count; i++) {
      const j = i * 4;
      if (bounds[j] > x1 || bounds[j + 1] > z1 || bounds[j + 2] < x0 || bounds[j + 3] < z0) continue;
      const paths = [];
      for (let pos = offsets[i]; pos < offsets[i + 1];) {
        const size = coords[pos++];
        paths.push(coords.subarray(pos, pos + size));
        pos += size;
      }
      found.push(polygon ? [classes[classIds[i]], paths] : paths[0]);
      if (selectedTags) selectedTags.push(classes[classIds[i]]);
    }
    return found;
  };
}

export function indexBaseVectors(base) {
  const {rect, road_width_m, river_width_m} = base;
  const margin = Math.max(12, ...Object.values(road_width_m ?? {}), ...Object.values(river_width_m ?? {})) + 6;
  const areas = ['landuse', 'estimated_surfaces', 'green', 'surfaces', 'water'].map(layer => [layer, packGroup(base[layer] ?? [], true)]);
  const lines = ['rivers', 'roads', 'rails'].map(layer => [layer,
    Object.entries(base[layer] ?? {}).map(([kind, paths]) => {
      const tags = layer === 'roads' && base.road_surfaces?.[kind];
      return [kind, packGroup(paths, false, tags), Boolean(tags)];
    })]);
  return view => {
    const bounds = [view[0] - rect[0] - margin, view[1] - rect[1] - margin,
      view[2] - rect[0] + margin, view[3] - rect[1] + margin];
    const vectors = {rect, road_width_m, river_width_m, road_surfaces: {}};
    for (const [layer, query] of areas) vectors[layer] = query(bounds);
    for (const [layer, classes] of lines) {
      vectors[layer] = {};
      for (const [kind, query, tagged] of classes) {
        if (tagged) vectors.road_surfaces[kind] = [];
        vectors[layer][kind] = query(bounds, tagged ? vectors.road_surfaces[kind] : null);
      }
    }
    return vectors;
  };
}
