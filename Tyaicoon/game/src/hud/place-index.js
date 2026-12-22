// SPDX-License-Identifier: GPL-3.0-or-later
// The scene's own search index (harness/search_index.py): house numbers, streets and named places. It is a file of its
// own, loaded when the search is first opened. A query may leave out capitals, diacritics and words like "street",
// shorten a word, and put its words and the house number in any order.
import {tr} from '../locale.js';
import {fold} from './places.js';
import {fetchNamed} from '../named-fetch.js';

const STEP = 1e5;
const tokens = text => fold(text).match(/[a-z0-9]+/g) ?? [];
const numberKey = text => fold(text).replace(/\s+/g, '');
const TILT = {address: 50, street: 52, bridge: 58, pier: 58};

// The words of a name with their places in it, so that matches can be highlighted.
function spans(name) {
  return [...fold(name).matchAll(/[a-z0-9]+/g)].map(m => ({word: m[0], from: m.index, to: m.index + m[0].length}));
}

export function placeIndex(data) {
  if (data?.version !== 1) throw Error('Unknown search index');
  const optional = new Set(data.optional);
  const entries = [];
  const entry = (place, name, more) => {
    const own = spans(name);
    const extra = more.flatMap(tokens);
    const added = {place, name, own, extra, size: own.filter(s => !optional.has(s.word)).length || 1};
    entries.push(added);
    return added;
  };
  const pose = (kind, lon, lat, distance, heading) => ({kind, lon, lat, distance, heading, tilt: TILT[kind] ?? 55});
  for (const [name, kind, lon, lat, distance, heading, aliases] of data.places)
    entry({id: `${kind}:${name}`, name, ...pose(kind, lon, lat, distance, heading)}, name, [aliases ?? '']);
  const streets = data.streets.map(([name, town, former, aliases, lon, lat, distance, heading, houses]) => {
    const title = town ? `${name}, ${town}` : name;
    const street = {name, title, town, former, lon, lat, own: spans(name), extra: [town, former, aliases].flatMap(tokens),
      houses: houses ? houses.split(';').map(house => {
        const [number, x, y, far, turn] = house.split(',');
        return {number, key: numberKey(number), x: Number(x), y: Number(y), far: Number(far), turn: Number(turn)};
      }) : []};
    // A group of houses without a street of its own name on the map has no view of the street.
    if (distance) entry({id: `street:${title}`, name: title, ...pose('street', lon, lat, distance, heading)}, title, [former, aliases]);
    return street;
  });

  // How well one typed word names one of `own`: the whole word, or the start of it.
  function match(word, {own, extra}) {
    let best = null;
    for (const s of own) {
      if (!s.word.startsWith(word)) continue;
      const whole = s.word === word;
      if (!best || whole > best.whole) best = {whole, range: [s.from, s.from + word.length], at: s};
    }
    return best ?? (extra.some(w => w.startsWith(word)) ? {whole: extra.includes(word), range: null, at: null} : null);
  }
  // Every typed word must be there, except those a visitor may add ("ul.", the town); a short form ("al", "SP") may
  // stand for all of its long one. Null when a word is missing.
  function score(words, target) {
    const ranges = [], hit = new Set();
    let points = 0, whole = true;
    for (const word of words) {
      const direct = match(word, target);
      const spelled = !direct?.whole && data.words[word] ? tokens(data.words[word]).map(w => match(w, target)) : [null];
      const matches = spelled.every(Boolean) ? spelled : direct ? [direct] : [];
      if (!matches.length && !optional.has(word)) return null;
      for (const found of matches) {
        points += found.whole ? 3 : 2;
        whole &&= found.whole;
        if (found.range) { ranges.push(found.range); hit.add(found.at); } else points -= 1;
        if (found.at && found.at === target.own[0]) points += 1;
      }
    }
    const named = [...hit].filter(s => !optional.has(s.word)).length;
    return points ? {points, hit: hit.size, ranges, whole, named, first: hit.has(target.own[0])} : null;
  }

  // A number may stand anywhere, and its letter may stand apart: "12 3 maja", "mostowa 12 a", "brzostowskiego 9/1".
  function addresses(query) {
    const parts = fold(query).match(/\d+[a-z]?(?:\/\d+[a-z]?)*(?![a-z0-9])|[a-z0-9]+/g) ?? [];
    const found = new Map();
    for (let i = 0; i < parts.length; i++) {
      if (!/^\d/.test(parts[i])) continue;
      const joined = /\d$/.test(parts[i]) && /^[a-z]$/.test(parts[i + 1] ?? '') ? parts[i] + parts[i + 1] : null;
      for (const [number, rest] of [[joined, parts.filter((_, n) => n !== i && n !== i + 1)], [parts[i], parts.filter((_, n) => n !== i)]]) {
        const words = rest.flatMap(tokens);
        if (!number || !words.some(word => !optional.has(word))) continue;
        for (const street of streets) {
          const fit = score(words, street);
          if (!fit) continue;
          // "3 Maja" names a street before it names house 3 of some other May street.
          const loose = street.own.some(s => /^\d+$/.test(s.word)) && !fit.ranges.some(([from]) => /\d/.test(street.name[from]));
          for (const house of street.houses) {
            if (!house.key.startsWith(number)) continue;
            const place = addressPlace(street, house);
            const rank = (house.key === number ? 0 : 10 + house.key.length) + (loose ? 30 : 0) + (street.own.length - fit.hit) - fit.points / 10 - (fit.first ? 1.5 : 0);
            if (!found.has(place.id) || found.get(place.id).rank > rank)
              found.set(place.id, {place, rank, exact: house.key === number && !loose,
                ranges: merged([...fit.ranges, [street.name.length + 1, street.name.length + 1 + number.length]])});
          }
        }
      }
    }
    return [...found.values()].sort((a, b) => a.rank - b.rank);
  }
  function addressPlace(street, house) {
    const at = `${street.name} ${house.number}` + (street.town ? `, ${street.town}` : '');
    return {id: `address:${at}`, name: street.former ? tr('{address} (formerly {street})', {address: at, street: street.former}) : at,
      ...pose('address', street.lon + house.x / STEP, street.lat + house.y / STEP, house.far, house.turn)};
  }

  function named(query) {
    const words = tokens(query);
    if (!words.length) return [];
    const needed = words.filter(word => !optional.has(word));
    const found = [];
    for (const target of entries) {
      const fit = score(words, target);
      if (!fit || (needed.length ? false : !fit.hit)) continue;
      // Words of the query first, then how much of the name they cover.
      found.push({place: target.place, complete: fit.whole && fit.named >= target.size, ranges: merged(fit.ranges), rank: fit.points + 2 * fit.hit / target.size - target.name.length / 200});
    }
    return found.sort((a, b) => b.rank - a.rank || a.place.name.localeCompare(b.place.name));
  }

  const streetsOnly = query => named(query).filter(({place}) => place.kind === 'street');

  function search(query, limit = 8) {
    const houses = /\d/.test(query) ? addresses(query) : [];
    const exact = houses.filter(h => h.exact), others = houses.filter(h => !h.exact);
    let places = named(query);
    // A house number the street does not have: offer the street.
    if (!houses.length && !places.length && /\d/.test(query)) places = streetsOnly(query.replace(/\d+\s*[a-z]?(?![a-z0-9])(?:\/\S*)?\s*$/i, ' '));
    return [...places.filter(p => p.complete), ...exact, ...places.filter(p => !p.complete), ...others].slice(0, limit).map(({place, ranges}) => ({place, ranges}));
  }
  // What the empty field offers: the index's own choice, districts apart from the rest.
  function shortList(limit = 6) {
    const chosen = data.featured.flatMap(name => {
      const all = entries.filter(e => e.name === name).map(e => e.place);
      return all.find(p => p.kind === 'district') ?? all[0] ?? [];
    });
    return [{title: tr('Landmarks'), items: chosen.filter(p => p.kind !== 'district').slice(0, limit)},
      {title: tr('Districts'), items: chosen.filter(p => p.kind === 'district').slice(0, limit)}].filter(group => group.items.length);
  }
  return {search, shortList, size: entries.length};
}

function merged(ranges) {
  const out = [];
  for (const [from, to] of ranges.sort((a, b) => a[0] - b[0])) {
    const last = out.at(-1);
    if (last && from <= last[1]) last[1] = Math.max(last[1], to);
    else out.push([from, to]);
  }
  return out;
}

// Null when the scene has no index. The file name holds its checksum, so it may be cached for good.
export function indexLoader(reference, sceneUrl) {
  if (!reference?.file) return null;
  if (!/^search-[0-9a-f]{16}\.json$/.test(reference.file)) throw Error('Unexpected search index filename');
  return async () => {
    const response = await fetchNamed(new URL(reference.file, new URL(sceneUrl, location.href)));
    if (!response.ok) throw Error('Search index unavailable');
    return placeIndex(await response.json());
  };
}
