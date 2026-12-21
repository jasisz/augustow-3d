import {language, tr, trData} from '../locale.js';
import {dateText} from './fact-text.js';

// Compose the register from the same manifest the viewer actually opened.
// Keep each attribution, even when two records reference the same service.
// A source as a visitor reads it: known names and terms, and dates, in the page's language.
export const sourceWords = text => trData(text);
export const readableDate = date => language() === 'en' ? date : dateText(date) || date;

export function webLink(value) {
  try {
    const url = new URL(value);
    return /^https?:$/.test(url.protocol) && !url.username && !url.password ? url.href : null;
  } catch { return null; }
}

// Structured manifests record the newest source date, not the build time.
export function factDateLabel(built) {
  if (typeof built === 'string' && built.trim()) return tr('City facts compiled {date}', {date: readableDate(built.trim())});
  const date = built?.sources_date;
  return typeof date === 'string' && date.trim() ? tr('Latest city facts source · {date}', {date: readableDate(date.trim())}) : null;
}

const licences = {
  'CC BY 4.0':'https://creativecommons.org/licenses/by/4.0/',
  'ODbL 1.0':'https://opendatacommons.org/licenses/odbl/1-0/',
  'CC0 1.0':'https://creativecommons.org/publicdomain/zero/1.0/'
};

export function citySources(data, facts = {}) {
  const groups = new Map(), seen = new Set();
  function add(group, source, fallback) {
    const url = webLink(source.url);
    const name = source.name || source.publisher || fallback || source.key || (url && new URL(url).hostname);
    if (!name) return;
    const terms = source.license || source.licence || source.terms;
    const license = webLink(source.license_url) || licences[terms];
    const date = source.retrieved || source.cached_at_utc?.slice(0,10) || source.date ||
      (Array.isArray(source.period) ? source.period.join(' – ') : source.period) || source.year;
    const credit = source.attribution || source.map_credit;
    if (!groups.has(group)) groups.set(group,[]);
    groups.get(group).push({name, url, credit, terms, license, date});
    if (url) seen.add(url);
    if (license) seen.add(license);
  }
  for (const s of data.sources ?? []) {
    const reference = /\breference|assessment|citation|factual data/i.test([s.name,s.license].join(' '));
    add(reference ? 'Building & design references' : 'Map & survey data',s);
  }
  // What the browser asks for while the city is open (experience.weather). Open-Meteo is credited also where the city names
  // no source; written out here, as importing its settings would split the start of the page into one more file.
  for (const [name, block] of [['Snow cover reports', data.experience?.weather?.snow], ['Weather reports', data.experience?.weather?.report]]) {
    const known = block?.provider === 'open-meteo';
    const attribution = block?.attribution ?? (known ? 'Weather data by Open-Meteo.com' : undefined);
    const url = block?.source ?? (known ? 'https://open-meteo.com/' : undefined);
    if (attribution || url) add('Map & survey data', {name, url, attribution});
  }
  if (data.base?.ground_imagery?.source) add('Map & survey data',data.base.ground_imagery.source);
  for (const s of Object.values(facts)) if (s.url) add('Addresses, stories & timetables',s);
  const road = data.roadTraffic ?? {};
  for (const s of [road.source,road.segmentSource,road.speedReference,...Object.values(road.references ?? {})]) {
    if (s) add('Traffic & transport',s);
  }
  // Also retain embedded research links, including individual fountain and vehicle references.
  function collect(value, label) {
    if (typeof value === 'string') {
      for (const raw of value.match(/https?:\/\/[^\s"<>]+/g) ?? []) {
        const url = webLink(raw);
        if (!url || seen.has(url)) continue;
        const path = new URL(url);
        add(label, {url, name:path.hostname.replace(/^www\./,'') + ' · ' + (path.pathname.split('/').filter(Boolean).pop() || 'Source')});
      }
    } else if (value && typeof value === 'object') {
      for (const item of Object.values(value)) collect(item,label);
    }
  }
  for (const [k, label] of Object.entries({
    fountains:'Fountains',vehicleFleet:'Vehicle references',liveTransit:'Traffic & transport',
    roadTraffic:'Traffic & transport',terrain:'Landscape & water',hydrography:'Landscape & water',
    base:'Landscape & water',clock:'Time & light',metrics:'Research references',sources:'Additional links'
  })) collect(data[k],label);
  return groups;
}
