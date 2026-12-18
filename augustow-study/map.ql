[out:xml][timeout:120][bbox:53.8375,22.966,53.854,22.998];
(
  node[amenity]; node[natural]; node[highway]; node[public_transport];
  node[historic]; node[tourism=artwork]; node[shop];
  way[building]; way[highway]; way[landuse]; way[leisure]; way[amenity];
  way[natural=water]; way[waterway]; way[public_transport]; way[shop];
  relation[type=multipolygon][building];
  relation[type=multipolygon][natural=water];
  relation[type=multipolygon][waterway=riverbank];
  relation[type=multipolygon][landuse=reservoir];
  nwr[amenity=ferry_terminal]; nwr[man_made=pier];
);
(._;>;);
out;
