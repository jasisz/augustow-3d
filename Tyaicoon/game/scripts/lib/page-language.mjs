// SPDX-License-Identifier: GPL-3.0-or-later
// index.html in the scene's language, at build time: no visitor ever sees the English page first (src/locale.js).
import {setLanguage, tr} from '../../src/locale.js';

const ATTRIBUTES = /(?<=\s)(aria-label|title|placeholder|data-game-title|data-survey-title)="([^"]*\p{L}[^"]*)"/gu;
const TEXT = />(\s*)([^<>]*\p{L}[^<>]*?)(\s*)</gu;

// Every visible text of the page goes through `change`; scripts stay as they are.
export function mapPageTexts(html, change) {
  return html.split(/(<script[\s\S]*?<\/script>)/).map(part => part.startsWith('<script') ? part : part
    .replace(ATTRIBUTES, (_, name, text) => `${name}="${change(text)}"`)
    .replace(TEXT, (_, before, text, after) => `>${before}${change(text)}${after}<`)).join('');
}

export function translatePage(html, tag) {
  const used = setLanguage(tag);
  if (used === 'en') return html;
  return mapPageTexts(html, text => tr(text)).replace('<html lang="en"', `<html lang="${used}"`);
}

// The area's own title for the browser tab and shared links. Without one the page keeps the engine's.
export function titlePage(html, title) {
  if (!title) return html;
  const safe = title.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('"', '&quot;');
  return html.replace(/<title>[^<]*<\/title>/, () => `<title>${safe}</title>`).replace('<html ', () => `<html data-page-title="${safe}" `);
}
