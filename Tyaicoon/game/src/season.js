// SPDX-License-Identifier: GPL-3.0-or-later
import {defaults, degreesOn, fixedView, seasonDay, seasonOf, SEASONS} from './season-calendar.js';
import {civilParts, clockFormatter, validDate} from './start-time.js';
import {setFoliage} from './foliage.js';
import {setDefaultWeather} from './weather.js';

export {autumnLeaves, calendarFor, degreesOn, fixedView, seasonDay, seasonOf, SEASONS, snowCover, springLeaves} from './season-calendar.js';

// A fixed hour without a date stays in the built summer. Leave the date out of shared links too.
export function shownDay({search, now = Date.now(), cityDate}) {
  const params = new URLSearchParams(search), date = params.get('date');
  if (validDate(date)) return cityDate ?? date;
  if (fixedView(params) || params.get('season') === 'summer') return null;
  return cityDate ?? civilParts(now, clockFormatter()).date;
}

const opening = typeof document === 'undefined' ? null : new URLSearchParams(globalThis.location?.search);
export let openedDay = opening && shownDay({search: opening});
export let season = openedDay ? seasonOf(openedDay) : 'summer';
export let winter = season === 'winter';
// The day the city shows now, also for a season chosen in a menu; null for a view without a day.
export let dayShown = openedDay;
if (openedDay) setFoliage(degreesOn(openedDay));

export {isBare as bareInWinter, dressTheSeason, paintLeaves} from './foliage.js';

// Feed the opening frame and subsequent changes of city date through the same calendar.
// An explicit season pins a typical day. The menu itself navigates by date. The returned function also has `choose(name)`: a
// season chosen in the weather panel shows a typical day of it (null goes back), without ending a live report, which only a
// change of the season itself ends; and `chosen()`.
export function followSeasons(params, starts = defaults) {
  const pinned = params.get('season'), date = params.get('date');
  const forced = SEASONS.includes(pinned) ? pinned : fixedView(params) && !validDate(date) ? 'summer' : null;
  const input = params.get('snow')?.trim();
  const override = input && Number.isFinite(Number(input)) ? Number(input) : null;
  let previous, lastSeason, chosen = null, lastDate;
  function show(cityDate) {
    lastDate = cityDate;
    const day = cityDate ?? (validDate(date) ? date : civilParts(Date.now(), clockFormatter()).date);
    if (!previous) openedDay = shownDay({search: params, cityDate: day});
    const pinnedSeason = chosen ?? forced;
    const shown = pinnedSeason ? seasonDay(pinnedSeason, day, starts) : day;
    // A host's report stays until the season of the city's own day changes, also while the panel pins another
    // season (the day shown does not change then): the change ends the report it finds, and a reading after it
    // stands when the pin is lifted. URL cover stays pinned.
    const own = forced ?? seasonOf(day, starts);
    const turned = lastSeason !== own;
    lastSeason = own;
    if (shown === previous && !turned) return;
    const replaceReport = turned || (override !== null && shown !== previous);
    previous = shown;
    dayShown = shown;
    const degrees = degreesOn(shown, starts);
    season = degrees.season;
    winter = season === 'winter';
    setFoliage(degrees);
    setDefaultWeather({snow: override ?? degrees.snow}, {replaceReport});
  }
  show.choose = name => {
    chosen = SEASONS.includes(name) ? name : null;
    previous = undefined;
    show(lastDate);
  };
  show.chosen = () => chosen;
  return show;
}
