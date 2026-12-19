import {test} from 'node:test';
import assert from 'node:assert/strict';
import {bareInWinter, paintLeaves, season, seasonDay, seasonOf, SEASONS, shownDay} from '../src/season.js';
import {startInstant} from '../src/start-time.js';

test('the season follows the calendar', () => {
  assert.deepEqual(['2026-12-19', '2026-03-01', '2026-04-20', '2026-07-18', '2026-10-10'].map(seasonOf), ['winter', 'winter', 'spring', 'summer', 'autumn']);
  for (const name of SEASONS) assert.equal(seasonOf(seasonDay(name, '2026-01-01')), name);
  assert.equal(shownDay({search: '?date=2026-10-02&time=12:00'}), '2026-10-02');
  assert.equal(shownDay({search: '?time=12:00'}), null);
  assert.equal(shownDay({search: '', now: new Date(2026, 11, 19, 12).getTime()}), '2026-12-19');
});

test('a chosen day opens at the present hour and runs on', () => {
  const start = startInstant({spec: {timeZone: 'Europe/Warsaw', date: '2026-07-18'}, search: '?date=2026-10-14', now: Date.parse('2026-12-19T11:30:00Z')});
  assert.equal(new Date(start.instant).toISOString(), '2026-10-14T10:30:00.000Z');
  assert.equal(start.speed, 1);
  assert.equal(start.live, false);
});

test('without a page the city stands in summer, untouched', () => {
  assert.equal(season, 'summer');
  assert.equal(SEASONS.length, 4);
  assert.equal(bareInWinter('lime'), false);
  const cell = {n: 1, forms: [0], matrix: new Float64Array(16), leaf: new Float64Array([.1, .2, .3])};
  assert.deepEqual([...paintLeaves(cell, ['lime']).leaf], [.1, .2, .3]);
});

test('autumn gives each tree its own leaf colour, the same at every visit, and keeps conifers', async () => {
  globalThis.location = {search: '?date=2026-10-14'};
  globalThis.document = {};
  try {
    const autumn = await import('../src/season.js?autumn');
    const make = () => ({n: 3, forms: [0, 0, 1], matrix: Float64Array.from({length: 48}, (_, i) => i * 1.7), leaf: new Float64Array(9).fill(.2)});
    const [a, b] = [make(), make()].map(cell => autumn.paintLeaves(cell, ['birch', 'conifer']));
    assert.deepEqual([...a.leaf], [...b.leaf]);
    assert.ok(a.leaf[0] > a.leaf[2]);
    assert.deepEqual([...a.leaf.slice(6)], [.2, .2, .2]);
    assert.equal(autumn.season, 'autumn');
  } finally { delete globalThis.location; delete globalThis.document; }
});
