// Dry daylight estimates shared by the canvas base and detailed street materials.
export const roadColours = {
  asphalt: '#505459', concrete: '#a4a6a4', roadSetts: '#909192', cobbles: '#83817e', roadPavers: '#adb0ad',
  gravel: '#aca499', earth: '#8a7869', sand: '#c5b9a2', lawn: '#789369',
};

// Keep unknown tags distinct from asphalt so the base can fall back to its road class.
export function roadMaterial(tag) {
  switch (tag) {
    case 'asphalt': case 'paved': return 'asphalt';
    case 'sett': return 'roadSetts';
    case 'cobblestone': case 'unhewn_cobblestone': case 'pebblestone': return 'cobbles';
    case 'paving_stones': case 'bricks': case 'paved:stones': return 'roadPavers';
    case 'compacted': case 'gravel': case 'fine_gravel': return 'gravel';
    case 'sand': return 'sand';
    case 'grass': return 'lawn';
    case 'dirt': case 'earth': case 'ground': case 'unpaved': case 'mud': case 'grass_paver': return 'earth';
    default: return tag?.startsWith('concrete') ? 'concrete' : null;
  }
}

export function unpaved(material) {
  return ['gravel', 'earth', 'sand', 'lawn'].includes(material);
}
