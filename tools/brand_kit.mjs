import satori from 'satori'; import { Resvg } from '@resvg/resvg-js'; import fs from 'node:fs'; import path from 'node:path';
const root = process.cwd(); const out = process.argv[2];
const F = (p, f) => fs.readFileSync(path.join(root, 'node_modules/@fontsource', p, 'files', f));
const fonts = [{ name: 'U', weight: 700, data: F('unbounded', 'unbounded-latin-700-normal.woff') }, { name: 'U', weight: 700, data: F('unbounded', 'unbounded-cyrillic-700-normal.woff') }, { name: 'M', weight: 700, data: F('manrope', 'manrope-cyrillic-700-normal.woff') }, { name: 'M', weight: 700, data: F('manrope', 'manrope-latin-700-normal.woff') }];
const INK = '#0f3a2b', LIME = '#c6f05e';
const h = (t, s, ...c) => ({ type: t, props: { style: { display: 'flex', ...s }, children: c.length === 1 ? c[0] : c } });
const render = async (tree, W, H, file) => { const svg = await satori(tree, { width: W, height: H, fonts }); fs.writeFileSync(path.join(out, file), new Resvg(svg).render().asPng()); console.log(file); };
// аватар 800×800: круг обрезает углы, знак по центру
await render(h('div', { width: 800, height: 800, background: INK, alignItems: 'center', justifyContent: 'center', position: 'relative' },
  h('div', { fontFamily: 'U', fontSize: 520, color: '#fff', lineHeight: 1, marginTop: -30 }, 'F'),
  h('div', { position: 'absolute', left: 520, top: 520, width: 110, height: 110, borderRadius: 55, background: LIME })), 800, 800, 'Аватар 800 v1.0.png');
// шапка YouTube 2560×1440, всё важное в центре 1546×423
await render(h('div', { width: 2560, height: 1440, background: INK, alignItems: 'center', justifyContent: 'center', flexDirection: 'column', gap: 26, position: 'relative' },
  h('div', { position: 'absolute', right: -120, top: -260, fontFamily: 'U', fontSize: 1500, color: 'rgba(198,240,94,0.06)', lineHeight: 1 }, 'F'),
  h('div', { alignItems: 'baseline', fontFamily: 'U', fontSize: 150, color: '#fff' }, 'formada', h('span', { color: LIME }, '.uz')),
  h('div', { fontFamily: 'M', fontSize: 52, color: 'rgba(255,255,255,0.85)' }, 'Спорт и здоровье Узбекистана · каждый день')), 2560, 1440, 'Шапка YouTube 2560x1440 v1.0.png');
