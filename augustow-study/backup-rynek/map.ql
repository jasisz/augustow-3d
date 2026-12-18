[out:xml][timeout:25][bbox:53.8412,22.974,53.8482,22.988];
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
