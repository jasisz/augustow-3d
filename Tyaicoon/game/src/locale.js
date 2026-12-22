// SPDX-License-Identifier: GPL-3.0-or-later
// The language of the interface. English is written in the code and is its own key: tr('Zoom in') looks the text up in
// the dictionary of the page's language (locale/<tag>.js) and falls back to the English text. The scene's `language`
// field chooses it when the page is built (vite.config.js writes <html lang> and translates index.html), so a page
// speaks one language from its first paint. No three.js here, and the DOM only to read <html lang>: node tests run it.
import pl from './locale/pl.js';

export const dictionaries = {pl};
let current = 'en', rules = new Intl.PluralRules('en');

// Takes a tag ('pl', 'pl-PL') and returns the language in use: English when there is no dictionary for it.
export function setLanguage(tag) {
  const wanted = String(tag ?? '').toLowerCase().split('-')[0];
  current = Object.hasOwn(dictionaries, wanted) ? wanted : 'en';
  rules = new Intl.PluralRules(current);
  return current;
}
export const language = () => current;
// The tag for number and date formats; English keeps the British forms it always had.
export const formatTag = () => current === 'en' ? 'en-GB' : current;

const entry = key => current !== 'en' && Object.hasOwn(dictionaries[current], key) ? dictionaries[current][key] : undefined;
const fill = (text, params) => params ? text.replace(/\{(\w+)\}/g, (all, name) => params[name] ?? all) : text;

// tr('Fly to {destination}', {destination}): the text in the page's language with its blanks filled.
export function tr(text, params) {
  const found = entry(text);
  return fill(typeof found === 'string' ? found : String(text ?? ''), params);
}

// Text that arrives as data (a source's name, its terms): the whole text when the dictionary has it, else its known
// phrases, patterns of the dictionary's own (`phrases`: [[pattern, replacement], ...]).
export function trData(text) {
  const own = entry(text);
  if (typeof own === 'string' || current === 'en') return own ?? text;
  return (dictionaries[current].phrases ?? []).reduce((words, [pattern, to]) => words.replace(pattern, to), String(text ?? ''));
}

// A table of texts under names of their own, for a module that keeps its English that way (hud/weather-text.js).
export const words = name => entry(name) ?? {};

// trn(n, '{n} floor', '{n} floors'): the form for a count. A dictionary keeps its forms under the plural text, one per
// category of Intl.PluralRules: {one, few, many, other} in Polish. {n} is the formatted count.
export function trn(n, one, many, params) {
  const found = entry(many);
  const text = found ? found[rules.select(n)] ?? found.other : n === 1 ? one : many;
  return fill(text, {n: number(n), ...params});
}

export const number = (n, digits = 0) => Number(n).toLocaleString(formatTag(), {maximumFractionDigits: digits});
export const decimal = (n, digits = 1) => Number(n).toLocaleString(formatTag(), {minimumFractionDigits: digits, maximumFractionDigits: digits, useGrouping: false});
// What a sentence starts with before its first blank ("beside {address}" starts with "beside ").
export const opening = key => tr(key).split('{')[0];

if (typeof document !== 'undefined') setLanguage(document.documentElement?.lang);
