// Картинка для поста в канал / Instagram: фото ситуации на весь кадр, плашка Formada, по желанию одна крупная цифра или счёт.
// Без заголовков на картинке — рассказывает текст поста.
// Запуск: node tools/channel_card.mjs <фото.jpg|-> <выход.png> [--badge "4,5 : 2,5"] [--sub "Синдаров — Гукеш"] [--credit "Фото: …"] [--square]
//   [--layout full|corner|split|type] — вид карточки; без флага выбирается сам по имени файла, чтобы лента не была одинаковой.
//   [--focus top|center|bottom] — какую часть фото оставить при обрезке. Фото «-» = карточка без фото (только цифра и подпись).
import satori from 'satori';
import { Resvg } from '@resvg/resvg-js';
import fs from 'node:fs';
import path from 'node:path';

import { fileURLToPath } from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const F = (pkg, file) => fs.readFileSync(path.join(root, 'node_modules/@fontsource', pkg, 'files', file));
const fonts = [
  { name: 'UnbLat', weight: 700, data: F('unbounded', 'unbounded-latin-700-normal.woff') },
  { name: 'UnbCyr', weight: 700, data: F('unbounded', 'unbounded-cyrillic-700-normal.woff') },
  { name: 'ManLat', weight: 700, data: F('manrope', 'manrope-latin-700-normal.woff') },
  { name: 'ManCyr', weight: 700, data: F('manrope', 'manrope-cyrillic-700-normal.woff') },
];
const [photo, out, ...rest] = process.argv.slice(2);
const arg = (k) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : undefined; };
const badge = arg('--badge'), sub = arg('--sub'), credit = arg('--credit');
const W = 1280, H = rest.includes('--square') ? 1280 : 720;
const LAYOUTS = ['full', 'corner', 'split'];
const hash = [...path.basename(out)].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7);
const layout = photo === '-' ? 'type' : (arg('--layout') || LAYOUTS[hash % LAYOUTS.length]);
const focus = { top: 'center 20%', center: 'center', bottom: 'center 80%' }[arg('--focus') || 'top'] || 'center 20%';
const INK = '#0f3a2b', LIME = '#c6f05e';
const h = (type, style, ...children) => ({ type, props: { style: { display: 'flex', ...style }, children: children.length === 1 ? children[0] : children } });
const src = photo === '-' ? '' : `data:image/${/\.png$/i.test(photo) ? 'png' : 'jpeg'};base64,${fs.readFileSync(photo).toString('base64')}`;
const nb = (s) => s.replace(/(\d) (\d)/g, '$1 $2');

const brand = (x, y) => h('div', { position: 'absolute', left: x, top: y, alignItems: 'center', gap: 12, background: '#fff', color: INK, borderRadius: 16, padding: '10px 18px 10px 10px', fontFamily: 'UnbLat, UnbCyr', fontSize: 28, boxShadow: '0 6px 18px rgba(0,0,0,0.25)' },
  h('div', { width: 44, height: 44, borderRadius: 11, background: INK, color: LIME, alignItems: 'center', justifyContent: 'center', fontSize: 28 }, 'F'),
  h('div', { alignItems: 'baseline' }, 'formada', h('span', { color: '#1f7a54' }, '.uz')));
const img = (x, w) => ({ type: 'img', props: { src, width: w, height: H, style: { position: 'absolute', left: x, top: 0, width: w, height: H, objectFit: 'cover', objectPosition: focus } } });
const cred = (right, color = 'rgba(255,255,255,0.75)') => (credit ? [h('div', { position: 'absolute', right, top: H - 46, fontSize: 18, color, textShadow: '0 1px 4px rgba(0,0,0,0.6)' }, credit)] : []);
const big = (size) => h('div', { alignSelf: 'flex-start', background: LIME, color: INK, fontFamily: 'UnbLat, UnbCyr', fontSize: size, lineHeight: 1, padding: '14px 26px', borderRadius: 20, boxShadow: '0 8px 0 rgba(0,0,0,0.25)' }, nb(badge));

let tree;
if (layout === 'split') {
  // фото слева, справа тёмная колонка с цифрой
  const pw = Math.round(W * 0.62);
  tree = h('div', { width: W, height: H, position: 'relative', fontFamily: 'ManLat, ManCyr', color: '#fff', background: INK },
    img(0, pw), brand(40, 36),
    h('div', { position: 'absolute', left: pw, top: 0, width: W - pw, height: H, flexDirection: 'column', justifyContent: 'center', padding: '0 40px', gap: 18, background: INK },
      ...(badge ? [big(64)] : [h('div', { width: 64, height: 10, background: LIME, borderRadius: 5 })]),
      ...(sub ? [h('div', { fontFamily: 'UnbLat, UnbCyr', fontSize: 30, lineHeight: 1.2 }, sub)] : [])),
    ...(credit ? [h('div', { position: 'absolute', left: 28, top: H - 46, fontSize: 18, color: 'rgba(255,255,255,0.8)', textShadow: '0 1px 4px rgba(0,0,0,0.7)' }, credit)] : []));
} else if (layout === 'type') {
  // без фото: крупная цифра на фирменном фоне
  tree = h('div', { width: W, height: H, position: 'relative', fontFamily: 'ManLat, ManCyr', color: '#fff', background: INK, flexDirection: 'column', justifyContent: 'center', padding: '0 80px', gap: 26 },
    brand(40, 36),
    ...(badge ? [big(120)] : []),
    ...(sub ? [h('div', { fontFamily: 'UnbLat, UnbCyr', fontSize: 44, lineHeight: 1.15, maxWidth: W - 160 }, sub)] : []),
    h('div', { position: 'absolute', right: -60, bottom: -90, fontFamily: 'UnbLat, UnbCyr', fontSize: 320, color: 'rgba(198,240,94,0.08)' }, 'F'));
} else if (layout === 'corner') {
  // фото на весь кадр, цифра в правом верхнем углу, подпись снизу на плашке
  tree = h('div', { width: W, height: H, position: 'relative', fontFamily: 'ManLat, ManCyr', color: '#fff', background: INK },
    img(0, W),
    h('div', { position: 'absolute', left: 0, top: 0, width: W, height: 160, backgroundImage: 'linear-gradient(180deg, rgba(8,20,14,0.35) 0%, rgba(8,20,14,0) 100%)' }),
    brand(40, 36),
    ...(badge ? [h('div', { position: 'absolute', right: 40, top: 36 }, big(64))] : []),
    ...(sub ? [h('div', { position: 'absolute', left: 40, top: H - 96, background: INK, color: '#fff', fontFamily: 'UnbLat, UnbCyr', fontSize: 28, padding: '12px 20px', borderRadius: 14 }, sub)] : []),
    ...cred(28));
} else {
  // full: как было — фото на весь кадр, цифра внизу слева
  tree = h('div', { width: W, height: H, position: 'relative', fontFamily: 'ManLat, ManCyr', color: '#fff', background: INK },
    img(0, W),
    h('div', { position: 'absolute', left: 0, top: H - 300, width: W, height: 300, backgroundImage: 'linear-gradient(180deg, rgba(8,20,14,0) 0%, rgba(8,20,14,0.62) 100%)' }),
    h('div', { position: 'absolute', left: 0, top: 0, width: W, height: 160, backgroundImage: 'linear-gradient(180deg, rgba(8,20,14,0.35) 0%, rgba(8,20,14,0) 100%)' }),
    brand(40, 36),
    ...(badge ? [h('div', { position: 'absolute', left: 40, top: H - (sub ? 200 : 150), flexDirection: 'column', alignItems: 'flex-start', gap: 10 },
      big(76), ...(sub ? [h('div', { fontFamily: 'UnbLat, UnbCyr', fontSize: 30, textShadow: '0 2px 10px rgba(0,0,0,0.5)' }, sub)] : []))] : []),
    ...cred(28));
}

const svg = await satori(tree, { width: W, height: H, fonts });
fs.writeFileSync(out, new Resvg(svg, { fitTo: { mode: 'width', value: W } }).render().asPng());
console.log('ok', out, layout);
