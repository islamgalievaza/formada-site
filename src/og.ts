// Обложки статей 1200×630: их показывают Telegram, Instagram и Google в превью ссылки.
// v2.2 (08.12.2026) — по дизайн-системе Formada v2.2: заголовок Golos Text 700 обычным регистром, косая только рубрика, эфирная строка внизу, логотип Unbounded.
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
  { name: 'XLat', weight: 900 as const, style: 'italic' as const, data: F('fira-sans-extra-condensed', 'fira-sans-extra-condensed-latin-900-italic.woff') },
  { name: 'XCyr', weight: 900 as const, style: 'italic' as const, data: F('fira-sans-extra-condensed', 'fira-sans-extra-condensed-cyrillic-900-italic.woff') },
  { name: 'HLat', weight: 700 as const, data: F('golos-text', 'golos-text-latin-700-normal.woff') },
  { name: 'HCyr', weight: 700 as const, data: F('golos-text', 'golos-text-cyrillic-700-normal.woff') },
  { name: 'LLat', weight: 800 as const, data: F('fira-sans-extra-condensed', 'fira-sans-extra-condensed-latin-800-normal.woff') },
  { name: 'LCyr', weight: 800 as const, data: F('fira-sans-extra-condensed', 'fira-sans-extra-condensed-cyrillic-800-normal.woff') },
];
const X = 'XLat, XCyr', L = 'LLat, LCyr', HD = 'HLat, HCyr';
const INK = '#0f3a2b', DEEP = '#081f17', LIME = '#c6f05e';
const SKEW = 'skewX(-12deg)', UNSKEW = 'skewX(12deg)';

type El = { type: string; props: Record<string, unknown> };
const h = (type: string, style: Record<string, unknown>, ...children: (El | string | null)[]): El => {
  const c = children.filter((x) => x !== null) as (El | string)[];
  return { type, props: { style: { display: 'flex', ...style }, children: c.length === 1 ? c[0] : c } };
};
const nb = (s: string) => s.replace(/(\d) (\d)/g, '$1 $2');
const logo = (size: number) => h('div', { alignItems: 'center', gap: Math.round(size * 0.4), fontFamily: 'UnbLat, UnbCyr', fontSize: size, color: '#fff' },
  h('div', { width: size * 1.5, height: size * 1.5, borderRadius: size * 0.36, background: LIME, color: INK, alignItems: 'center', justifyContent: 'center', fontSize: size * 0.95 }, 'F'),
  h('div', { alignItems: 'baseline' }, 'formada', h('span', { color: LIME }, '.uz')));
const kick = (t: string, size: number, color = LIME, ink = INK) => h('div', { alignSelf: 'flex-start', background: color, transform: SKEW, padding: `${Math.round(size * 0.28)}px ${Math.round(size * 0.7)}px` },
  h('div', { transform: UNSKEW, fontFamily: L, fontSize: size, color: ink, letterSpacing: 1.5 }, t.toUpperCase()));
// эфирная строка внизу: лаймовая точка, подпись, formada.uz справа (в satori padding прибавляется к ширине: 1120 + 2×40)
const bar = (left: string) => h('div', { position: 'absolute', left: 0, top: 580, width: 1120, height: 50, background: DEEP, alignItems: 'center', padding: '0 40px', gap: 14, fontFamily: L, fontSize: 20, letterSpacing: 2, color: 'rgba(255,255,255,0.82)' },
  h('div', { width: 10, height: 10, borderRadius: 10, background: LIME }), h('div', { flex: 1 }, left.toUpperCase()), h('div', { color: LIME }, 'FORMADA.UZ'));
// фирменный фон без фото: тёмно-зелёный, «линии скорости» и точки
const brandBg = () => [
  h('div', { position: 'absolute', left: 0, top: 0, width: 1200, height: 630, backgroundImage: `radial-gradient(120% 90% at 80% 0%, #1c5a43 0%, ${INK} 55%, ${DEEP} 100%)` }),
  h('div', { position: 'absolute', left: 0, top: 0, width: 1200, height: 630, backgroundImage: 'repeating-linear-gradient(-78deg, rgba(198,240,94,0) 0px, rgba(198,240,94,0) 54px, rgba(198,240,94,0.07) 54px, rgba(198,240,94,0.07) 57px)' }),
];
const fit = (t: string, w: number, lines: number, max: number, min: number) => {
  for (let s = max; s > min; s -= 2) if (Math.ceil((t.length * s * 0.45) / w) <= lines) return s;
  return min;
};

// слова, склеенные неразрывным пробелом («в Ташкенте», «кг в»), — одним неразрывным блоком: satori сам nbsp не уважает
const wordSpans = (t: string, gap: string) => t.split(' ').filter(Boolean).map((g) => {
  const parts = g.split('\u00a0').filter(Boolean);
  return parts.length === 1 ? h('span', {}, parts[0]) : h('div', { flexWrap: 'nowrap', columnGap: gap }, ...parts.map((w) => h('span', {}, w)));
});
export async function ogPng(o: { title: string; label: string; kicker?: string; color: string; photo?: string }) {
  const bg = o.photo ? `data:image/jpeg;base64,${fs.readFileSync(path.join(process.cwd(), 'public', o.photo)).toString('base64')}` : null;
  // короткие слова (в, и, на…) не висят в конце строки, тире не начинает строку
  const title = nb(o.title).replace(/(?<=^|\s)([^\s]{1,2})\s+(?=\S)/g, '$1\u00a0').replace(/\s+([—–])/g, '\u00a0$1');
  const size = fit(title, 1000, 3, 66, 42);
  const tree = h('div', { width: 1200, height: 630, background: DEEP, color: '#fff', position: 'relative', fontFamily: 'ManLat, ManCyr' },
    ...(bg
      ? [
          { type: 'img', props: { src: bg, width: 1200, height: 630, style: { position: 'absolute', left: 0, top: 0, width: 1200, height: 630, objectFit: 'cover', objectPosition: 'center 30%' } } } as El,
          h('div', { position: 'absolute', left: 0, top: 0, width: 1200, height: 630, backgroundImage: 'linear-gradient(180deg, rgba(8,31,23,0.45) 0%, rgba(8,31,23,0.05) 28%, rgba(8,31,23,0.55) 55%, rgba(8,31,23,0.96) 100%)' }),
        ]
      : brandBg()),
    h('div', { position: 'absolute', left: 48, top: 40 }, logo(28)),
    o.kicker ? h('div', { position: 'absolute', right: 48, top: 36, background: LIME, padding: '8px 20px', fontFamily: L, fontSize: 28, color: INK, letterSpacing: 1.5 }, nb(o.kicker).toUpperCase()) : null,
    h('div', { position: 'absolute', left: 48, right: 48, top: 0, height: 556, flexDirection: 'column', justifyContent: 'flex-end', gap: 16 },
      kick(o.label, 22, o.color === INK ? LIME : o.color, o.color === INK ? INK : '#fff'),
      h('div', { flexWrap: 'wrap', columnGap: '0.26em', fontFamily: HD, fontSize: size, lineHeight: 1.14, letterSpacing: -0.6, maxWidth: 1104 }, ...wordSpans(title, '0.26em'))),
    bar(''),
  );
  return render(tree);
}

/** Плитка для карточек на сайте: без заголовка (он есть текстом рядом), с крупной цифрой рубрики. */
// Плитка-обложка статьи без фото. На сайте её режут под квадрат и 4:3 (object-fit: cover по центру),
// поэтому всё важное — только в центральной безопасной зоне 560×420 (x 320–880): логотип, рубрика, крупный текст.
// v2.2: цифры («1:1», «−15–20%», «2–3 раза») — курсив Fira; слова — Golos Text. Размер подбирается так, чтобы текст
// влез целиком в 1–3 строки — ничего не режется и не вылезает.
const SAFE_W = 560, SAFE_H = 300;
const isNum = (t: string) => /^[\s\d.,:;+−–\-%×x/]+(\s*(раза?|раз|ккал|kkal|сум|so'm|кг|kg|г|g|км|km|мин|min))?$/i.test(t.trim());
// перенос по словам: сколько строк займёт текст при кегле size (ширина буквы ≈ k × кегль)
const linesAt = (t: string, size: number, k: number) => {
  let lines = 1, cur = 0; const sp = size * k;
  for (const w of t.split(' ')) { const ww = w.length * size * k; if (ww > SAFE_W) return 99; if (cur && cur + sp + ww > SAFE_W) { lines++; cur = ww; } else cur += (cur ? sp : 0) + ww; }
  return lines;
};
const fitSafe = (t: string, k: number, lh: number, max: number, min: number) => {
  for (let s = max; s >= min; s -= 2) { const n = linesAt(t, s, k); if (n <= 3 && n * s * lh <= SAFE_H) return s; }
  return 0; // не влезает даже мелко
};
export async function tilePng(o: { label: string; kicker?: string; color: string }) {
  let raw = nb(o.kicker ?? o.label).replace(/(?<=^|\s)([^\s]{1,2})\s+(?=\S)/g, '$1\u00a0').replace(/\s+([—–])/g, '\u00a0$1');
  // защита на будущее: слишком длинный кикер (или слово шире зоны) — вместо него крупно рубрика
  if (!fitSafe(raw, isNum(raw) ? 0.5 : 0.6, isNum(raw) ? 1 : 1.1, isNum(raw) ? 220 : 120, 40)) raw = nb(o.label);
  const num = isNum(raw);
  const big = num ? raw.replace(/\s*:\s*/g, ':') : raw.charAt(0).toUpperCase() + raw.slice(1);
  const k = num ? 0.5 : 0.6, lh = num ? 1 : 1.1;
  const size = fitSafe(big, k, lh, num ? 220 : 120, 40) || 40;
  // «0 чудо-средств»: если цифра в начале длинной подписи делает текст мелким — цифра крупно курсивом отдельной строкой, слова под ней
  const m = !num && size < 80 ? big.match(/^(\d[\d.,:–−+%×x/]*)[\s\u00a0]+(.+)$/) : null;
  let lead: { n: string; nSize: number; rest: string; rSize: number } | null = null;
  if (m) {
    const nSize = Math.min(170, fitSafe(m[1], 0.5, 1, 170, 60) || 60);
    const rest = m[2], rSize = Math.min(96, fitSafe(rest, 0.6, 1.1, 96, 40) || 40);
    if (rSize >= size && nSize + linesAt(rest, rSize, 0.6) * rSize * 1.1 <= 340) lead = { n: m[1], nSize, rest, rSize };
  }
  const bigText = lead
    ? h('div', { flexDirection: 'column', alignItems: 'center', color: LIME },
        h('div', { fontFamily: X, fontSize: lead.nSize, lineHeight: 0.95, letterSpacing: -2 }, lead.n),
        h('div', { width: 560, flexWrap: 'wrap', justifyContent: 'center', columnGap: '0.26em', fontFamily: HD, fontSize: lead.rSize, lineHeight: 1.1, letterSpacing: -0.8, textAlign: 'center' }, ...wordSpans(lead.rest, '0.26em')))
    : h('div', { width: 560, flexWrap: 'wrap', justifyContent: 'center', columnGap: num ? '0.2em' : '0.26em', fontFamily: num ? X : HD, fontSize: size, lineHeight: lh, letterSpacing: num ? -2 : -0.8, color: LIME, textAlign: 'center' },
        ...wordSpans(big, num ? '0.2em' : '0.26em'));
  const tree = h('div', { width: 1200, height: 630, background: DEEP, color: '#fff', position: 'relative', fontFamily: 'ManLat, ManCyr' },
    ...brandBg(),
    h('div', { position: 'absolute', left: 0, top: 24, width: 1200, justifyContent: 'center' }, logo(26)),
    h('div', { position: 'absolute', left: 320, width: 560, top: 105, height: 420, flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 18 },
      h('div', { alignSelf: 'center' }, kick(o.label, 26, o.color === INK ? LIME : o.color, o.color === INK ? INK : '#fff')),
      bigText),
  );
  return render(tree);
}

async function render(tree: El) {
  const svg = await satori(tree as never, { width: 1200, height: 630, fonts });
  return new Resvg(svg, { fitTo: { mode: 'width', value: 1200 } }).render().asPng();
}
