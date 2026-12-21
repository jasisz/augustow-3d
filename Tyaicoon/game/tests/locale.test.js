// SPDX-License-Identifier: GPL-3.0-or-later
import test, {afterEach} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync, readdirSync} from 'node:fs';
import {decimal, dictionaries, language, number, setLanguage, tr, trData, trn} from '../src/locale.js';
import {mapPageTexts, translatePage} from '../scripts/lib/page-language.mjs';
import {BUILDING_KINDS, EDUCATION, ROADS, STOPS, USES, WATER, describe} from '../src/hud/selectable.js';
import {SURFACE_WORDS, buildDetails} from '../src/hud/details-kinds.js';
import {STATUS_WORDS, about, dateText, floorsText, mergedSourceText, rankText, sourceLine} from '../src/hud/fact-text.js';
import {phaseName} from '../src/hud/day-model.js';
import {compass} from '../src/hud/discovery.js';
import {KIND_LABEL} from '../src/hud/places.js';
import {citySources, sourceWords} from '../src/hud/credit-sources.js';
import {streetGloss} from '../src/hud/walk.js';
import {presets} from '../src/graphics.js';
import {outdoorAdNames} from '../src/object-inspection.js';
import {familyNames} from '../src/fabric-materials.js';
import {say, weatherText} from '../src/hud/weather-text.js';
import {weatherView} from '../src/hud/weather-view.js';
import {citySettings} from '../src/city-settings.js';

const root = new URL('../', import.meta.url);
const read = path => readFileSync(new URL(path, root), 'utf8');
const sources = ['src/', 'src/hud/'].flatMap(dir => readdirSync(new URL(dir, root)).filter(name => name.endsWith('.js') && dir + name !== 'src/locale.js').map(name => dir + name));
const TEXT = String.raw`'((?:[^'\\]|\\.)*)'`;
const unquote = text => text.replace(/\\(.)/g, '$1');
const phases = [[-9, 0], [-3, 0], [-3, 900], [5, 900], [5, 400], [30, 900], [30, 400], [59, 720]].map(([e, m]) => phaseName(e, {noon: 720, maxElevation: 60}, m));

// Every key the code can ask for: the literals of tr(), trn(), the labels of line() and row(), the words of index.html
// and the tables of kinds, surfaces, statuses and settings that are translated where they are shown.
function usedKeys() {
  const single = new Map(), plural = new Map();
  const add = (map, text, where) => map.set(unquote(text), where);
  for (const file of sources) {
    const code = read(file);
    for (const m of code.matchAll(new RegExp(String.raw`\btr\(${TEXT}`, 'g'))) add(single, m[1], file);
    for (const m of code.matchAll(new RegExp(String.raw`\btr\([^()']*(?:\([^()]*\))?[^()']*\?\s*${TEXT}\s*:\s*${TEXT}`, 'g'))) { add(single, m[1], file); add(single, m[2], file); }
    for (const m of code.matchAll(new RegExp(String.raw`\btrn\([^;]*?${TEXT},\s*${TEXT}`, 'g'))) add(plural, m[2], file);
    for (const m of code.matchAll(new RegExp(String.raw`\bline\(c, '[^']+', (?:[^,]*\? ${TEXT} : )?${TEXT}`, 'g'))) for (const text of m.slice(1)) if (text) add(single, text, file);
    if (file === 'src/hud/discovery.js') for (const m of code.matchAll(new RegExp(String.raw`\brow\('[^']+',\s*(?:[^,]*\? ${TEXT} : )?${TEXT}`, 'g'))) for (const text of m.slice(1)) if (text) add(single, text, file);
    if (/main|object-inspection/.test(file)) for (const m of code.matchAll(new RegExp(String.raw`\brow\(${TEXT}`, 'g'))) add(single, m[1], file);
  }
  mapPageTexts(read('index.html'), text => { if (!/^Tyaicoon$/.test(text)) add(single, text, 'index.html'); return text; });
  const tables = {BUILDING_KINDS, EDUCATION, ROADS, STOPS, USES, WATER, SURFACE_WORDS, STATUS_WORDS, KIND_LABEL, outdoorAdNames, familyNames, compass, phases,
    statuses: ['Observed', 'Derived', 'Estimated', 'Synthetic', 'observed', 'derived', 'estimated'],
    vehicles: ['Bus', 'Trolleybus', 'Tram', 'Ferry', 'Vehicle', 'bus', 'trolleybus', 'buses', 'trolleybuses'],
    nouns: ['districts by addresses', 'districts', 'platforms', 'bus routes', 'trolleybus routes', 'named streets', 'streets with addresses'],
    graphics: Object.values(presets).flatMap(p => [p.name, p.detail]),
    groups: citySources({sources: [{name: 'x', url: 'https://a.test/'}, {name: 'reference', url: 'https://b.test/'}]}).keys(),
    settings: [citySettings.timetable, citySettings.reference, citySettings.language]};
  for (const [where, table] of Object.entries(tables)) for (const text of typeof table[Symbol.iterator] === 'function' ? table : Object.values(table)) add(single, text.replaceAll('\\', '\\\\'), where);
  for (const label of read('src/hud/credit-sources.js').matchAll(/(?:add\((?:reference \? )?|: ?|:)'([A-Z][^']+ (?:&|references|links|light)[^']*|Fountains)'/g)) add(single, label[1], 'credit groups');
  return {single, plural};
}

afterEach(() => setLanguage('en'));

for (const [tag, dictionary] of Object.entries(dictionaries)) {
  test(`every text the code uses has an entry in "${tag}"`, () => {
    const {single, plural} = usedKeys();
    assert.ok(single.size > 250 && plural.size > 10, `${single.size} texts, ${plural.size} counts`);
    const missing = [...single].filter(([key]) => typeof dictionary[key] !== 'string').map(([key, where]) => `${where}: ${key}`);
    for (const [key, where] of plural) if (typeof dictionary[key] !== 'object') missing.push(`${where}: ${key} (a count)`);
    assert.deepEqual(missing, []);
  });

  test(`"${tag}" keeps the blanks of each text and has every plural form`, () => {
    const blanks = text => [...text.matchAll(/\{\w+\}/g)].map(m => m[0]).sort();
    const forms = new Intl.PluralRules(tag).resolvedOptions().pluralCategories;
    for (const [key, value] of Object.entries(dictionary)) {
      if (key === 'phrases') continue;
      if (key === 'weather') {
        for (const [name, text] of Object.entries(weatherText)) assert.deepEqual(blanks(value[name] ?? ''), blanks(text), `weather · ${name}`);
        continue;
      }
      if (typeof value === 'object') for (const form of forms) assert.deepEqual(blanks(value[form] ?? ''), blanks(key), `${key} · ${form}`);
      else assert.ok(blanks(value).every(blank => key.includes(blank)), key);
    }
  });
}

test('English is the default and needs no dictionary', () => {
  assert.equal(setLanguage(undefined), 'en');
  assert.equal(setLanguage('xx'), 'en');
  assert.equal(tr('Fly to {destination}', {destination: 'Quay'}), 'Fly to Quay');
  assert.equal(trn(1, '{n} floor', '{n} floors'), '1 floor');
  assert.equal(trn(2869, '{n} floor', '{n} floors'), '2,869 floors');
  assert.equal(translatePage('<html lang="en"><p title="Zoom in">Who made it?</p>', undefined), '<html lang="en"><p title="Zoom in">Who made it?</p>');
});

test('Polish: plurals, numbers, dates and sentences; a missing text stays English', () => {
  assert.equal(setLanguage('pl-PL'), 'pl');
  assert.equal(language(), 'pl');
  assert.deepEqual([1, 2, 5, 12, 22, 25].map(n => trn(n, '{n} visible building', '{n} visible buildings')),
    ['1 widoczny budynek', '2 widoczne budynki', '5 widocznych budynków', '12 widocznych budynków', '22 widoczne budynki', '25 widocznych budynków']);
  assert.equal(number(12345).replace(/\s/g, ' '), '12 345');
  assert.equal(decimal(1.5), '1,5');
  assert.equal(about(1540), 'około 1,5 km');
  assert.equal(dateText('2026-12-18'), '18 grudnia 2026');
  assert.equal(tr('No such text here'), 'No such text here');
  const osm = {osm: {name: 'OpenStreetMap contributors'}};
  const texts = ['Derived', 'Estimated'].map(status => sourceLine({status, source: 'osm', date: '2026-12-18'}, osm));
  assert.deepEqual(texts, ['obliczono na podstawie: OpenStreetMap, 18 grudnia 2026', 'oszacowano na podstawie: OpenStreetMap, 18 grudnia 2026']);
  assert.equal(mergedSourceText(texts), 'OpenStreetMap, 18 grudnia 2026 (obliczono; oszacowano)');
  assert.equal(rankText({position: 2, of: 310}, 'named streets', true), '2. najdłuższa wśród 310 nazwanych ulic');
  assert.equal(floorsText({value: {floors: 3}}), '3 kondygnacje');
  assert.equal(streetGloss({'Mostowa': 'of the bridge'}, 'obok: Mostowa 12'), 'of the bridge');
});

test('Polish: what a visitor reads on a pier, a bridge and a house', () => {
  setLanguage('pl');
  assert.equal(describe('building', {id: 'building-1', properties: {building_type: 'house'}}).title, 'Dom');
  assert.equal(describe('bridge', {properties: {kind: 'bridge', highway: 'footway'}}).subtitle, 'Prowadzi nim: chodnik');
  const feature = {properties: {kind: 'pier', surface: 'wood', floating: false, width: 2.5, widthStatus: 'observed', sourceTimestamp: '2026-12-18'}};
  const card = buildDetails({type: 'pier', family: 'pier', title: 'Pomost', feature, sources: {}});
  assert.deepEqual(card.lines.map(l => [l.label, l.text]), [['Nawierzchnia', 'Deski'], ['Pływający', 'Nie'], ['Szerokość', '2,5 m']]);
});

test('the page is translated before it is served, scripts untouched', () => {
  const page = translatePage(read('index.html'), 'pl');
  assert.match(page, /<html lang="pl"/);
  assert.match(page, /Otwieramy mapę…/);
  assert.match(page, /data-game-title="[^"]*miasto"/);
  assert.equal(page.match(/<script[\s\S]*?<\/script>/g).join(), read('index.html').match(/<script[\s\S]*?<\/script>/g).join());
});

test('source names that arrive as data read in Polish', () => {
  setLanguage('pl');
  assert.equal(sourceWords('GUGiK NMT 1 m and NMPT 0.5 m, sheet N-34 (laser scanning 2025-05-13)'), 'GUGiK NMT 1 m i NMPT 0,5 m, arkusz N-34 (skaning laserowy 2025-05-13)');
  assert.equal(trData('building-osm-way-1 height reference'), 'Wysokości budynków');
});

test('the weather panel speaks the language of the page, numbers included', () => {
  const live = {version: 1, sources: {m: {provider: 'open-meteo', modelled: true}}, temperature: {value: -1.5, time: 0, from: 'm'},
    conditions: {value: 'snow', intensity: 'light', time: 0, from: 'm'}, snow: {depth: 2.5, cover: 0.6, state: 'snow', time: 0, from: 'm'}};
  setLanguage('pl');
  const view = weatherView({live, mode: 'live', now: 300, snow: 0.6});
  assert.equal(view.label, 'Pogoda teraz: Śnieg, \u22121,5 °C. Otwórz panel pogody');
  assert.deepEqual(view.rows.map(row => [row.label, row.value]), [['Teraz', 'Śnieg'], ['Temperatura', '\u22121,5 °C'], ['Śnieg na ziemi', '2,5 cm']]);
  assert.deepEqual([view.sources[0].name, view.sources[0].kind, view.sources[0].age], ['Open-Meteo', 'model pogody', '5 min temu']);
  const credits = citySources({experience: {weather: {report: {provider: 'open-meteo', attribution: 'Dane: Open-Meteo'}}}});
  assert.deepEqual(credits.get('Map & survey data').map(row => [sourceWords(row.name), row.url, row.credit]),
    [['Pogoda na żywo', 'https://open-meteo.com/', 'Dane: Open-Meteo']]);
  setLanguage('en');
  assert.equal(say('clear'), 'Clear');
});
