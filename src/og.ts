// Обложки статей 1200×630: их показывают Telegram, Instagram и Google в превью ссылки.
import satori from 'satori';
import { Resvg } from '@resvg/resvg-js';
import fs from 'node:fs';
import path from 'node:path';

const F = (pkg: string, file: string) => fs.readFileSync(path.join(process.cwd(), 'node_modules/@fontsource', pkg, 'files', file));
const fonts = [
  { name: 'UnbLat', weight: 700 as const, data: F('unbounded', 'unbounded-latin-700-normal.woff') },
  { name: 'UnbCyr', weight: 700 as const, data: F('unbounded', 'unbounded-cyrillic-700-normal.woff') },
  { name: 'ManLat', weight: 700 as const, data: F('manrope', 'manrope-latin-700-normal.woff') },
  { name: 'ManCyr', weight: 700 as const, data: F('manrope', 'manrope-cyrillic-700-normal.woff') },
];

type El = { type: string; props: Record<string, unknown> };
const h = (type: string, style: Record<string, unknown>, ...children: (El | string)[]): El => ({
  type, props: { style: { display: 'flex', ...style }, children: children.length === 1 ? children[0] : children },
});

export async function ogPng(o: { title: string; label: string; kicker?: string; color: string; photo?: string }) {
  const bg = o.photo ? `data:image/jpeg;base64,${fs.readFileSync(path.join(process.cwd(), 'public', o.photo)).toString('base64')}` : null;
  const title = o.title.replace(/(\d) (\d)/g, '$1\u00a0$2');
  const size = title.length > 80 ? 44 : title.length > 60 ? 50 : title.length > 40 ? 58 : 66;
  const tree = h('div', { width: 1200, height: 630, background: o.color, color: '#fff', flexDirection: 'column', padding: '56px 72px 52px', position: 'relative', fontFamily: 'ManLat, ManCyr' },
    ...(bg
      ? [
          { type: 'img', props: { src: bg, width: 1200, height: 630, style: { position: 'absolute', left: 0, top: 0, width: 1200, height: 630, objectFit: 'cover' } } } as El,
          h('div', { position: 'absolute', left: 0, top: 0, width: 1200, height: 630, backgroundImage: 'linear-gradient(90deg, rgba(10,14,12,0.88) 0%, rgba(10,14,12,0.72) 55%, rgba(10,14,12,0.25) 100%)' }),
        ]
      : [
          h('div', { position: 'absolute', right: -90, top: -60, width: 520, height: 520, borderRadius: 520, background: 'rgba(255,255,255,0.07)' }),
          h('div', { position: 'absolute', right: 70, bottom: 40, width: 220, height: 220, borderRadius: 220, border: '3px solid rgba(255,255,255,0.18)' }),
        ]),
    h('div', { position: 'relative', alignItems: 'center', gap: 16, fontFamily: 'UnbLat, UnbCyr', fontSize: 30 },
      h('div', { width: 48, height: 48, borderRadius: 12, background: '#fff', color: o.color, alignItems: 'center', justifyContent: 'center', fontSize: 30 }, 'F'),
      'Formada'),
    h('div', { position: 'relative', marginTop: 40, fontSize: 24, letterSpacing: 3, textTransform: 'uppercase', opacity: 0.8 }, o.label),
    h('div', { position: 'relative', marginTop: 18, fontFamily: 'UnbLat, UnbCyr', fontSize: size, lineHeight: 1.15, maxWidth: 980 }, title),
    h('div', { position: 'absolute', left: 72, top: 520, width: 1056, height: 70, justifyContent: 'space-between', alignItems: 'flex-end' },
      h('div', { fontSize: 26, opacity: 0.85 }, 'formada.uz'),
      o.kicker ? h('div', { fontFamily: 'UnbLat, UnbCyr', fontSize: 44, background: o.color, padding: '12px 24px', borderRadius: 16 }, o.kicker.replace(/(\d) (\d)/g, '$1\u00a0$2')) : h('div', {}, ''),
    ),
  );
  return render(tree);
}

/** Плитка для карточек на сайте: без заголовка (он есть текстом рядом), с крупной цифрой рубрики. */
export async function tilePng(o: { label: string; kicker?: string; color: string }) {
  const big = o.kicker ?? o.label;
  const size = big.length > 14 ? 92 : big.length > 9 ? 116 : 140;
  const tree = h('div', { width: 1200, height: 630, background: o.color, color: '#fff', flexDirection: 'column', justifyContent: 'center', padding: '0 80px', position: 'relative', fontFamily: 'ManLat, ManCyr' },
    h('div', { position: 'absolute', right: -120, top: -120, width: 620, height: 620, borderRadius: 620, background: 'rgba(255,255,255,0.07)' }),
    h('div', { position: 'absolute', right: 90, bottom: 60, width: 240, height: 240, borderRadius: 240, border: '3px solid rgba(255,255,255,0.18)' }),
    h('div', { fontSize: 30, letterSpacing: 4, textTransform: 'uppercase', opacity: 0.8 }, o.label),
    h('div', { position: 'relative', marginTop: 18, fontFamily: 'UnbLat, UnbCyr', fontSize: size, lineHeight: 1.05, maxWidth: 1000 }, big.replace(/(\d) (\d)/g, '$1\u00a0$2')),
  );
  return render(tree);
}

async function render(tree: El) {
  const svg = await satori(tree as never, { width: 1200, height: 630, fonts });
  return new Resvg(svg, { fitTo: { mode: 'width', value: 1200 } }).render().asPng();
}
