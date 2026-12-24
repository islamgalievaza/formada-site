import type { APIRoute } from 'astro';
import { ogPng, tilePng } from '../../og';
import { articles, rubricName, rubricColor, type Article } from '../../articles';
import { events, TYPES, TYPES_UZ, uzOf } from '../../data/events';
import { coverFor } from '../../data/covers';
import { dishes, gyms, allAreas, CITIES } from '../../data';
import dishPhotos from '../../data/dish-photos.json';
import gymPhotos from '../../data/gym-photos.json';

// Превью для событий, блюд и залов: те же карточки, что у статей.
const MON = { ru: ['янв', 'фев', 'мар', 'апр', 'мая', 'июн', 'июл', 'авг', 'сен', 'окт', 'ноя', 'дек'], uz: ['yan', 'fev', 'mar', 'apr', 'may', 'iyn', 'iyl', 'avg', 'sen', 'okt', 'noy', 'dek'] };
const day = (lang: 'ru' | 'uz', iso: string) => { const [, m, d] = iso.split('-').map(Number); return lang === 'ru' ? `${d} ${MON.ru[m - 1]}` : `${d}-${MON.uz[m - 1]}`; };
const sum = (lang: 'ru' | 'uz', n: number) => `${new Intl.NumberFormat('ru-RU').format(n)} ${lang === 'ru' ? 'сум' : 'soʻm'}`;
const DP = dishPhotos as Record<string, { src: string; big: string }>;
const GP = gymPhotos as Record<string, { src: string; big: string }>;
function extra() {
  const out: { params: { name: string }; props: Record<string, unknown> }[] = [];
  for (const e of events) {
    const cov = coverFor(e)?.src;
    const color = TYPES[e.type]?.color ?? '#5b6961';
    out.push({ params: { name: `ev-ru-${e.id}` }, props: { title: e.title, label: `Афиша · ${TYPES[e.type]?.ru ?? 'Спорт'}`, kicker: day('ru', e.date), color, photo: cov } });
    const u = uzOf(e);
    if (u) out.push({ params: { name: `ev-uz-${e.id}` }, props: { title: u.title, label: `Afisha · ${TYPES_UZ[e.type] ?? 'Sport'}`, kicker: day('uz', e.date), color, photo: cov } });
  }
  for (const d of dishes) {
    const v = d.variants[0];
    const ph = DP[d.slug]?.big;
    out.push({ params: { name: `dish-ru-${d.slug}` }, props: { title: `Калорийность ${d.gen}: на 100 г и на порцию`, label: 'Калории блюд', kicker: `${v.kcal} ккал / 100 г`, color: '#b45309', photo: ph } });
    out.push({ params: { name: `dish-uz-${d.slug}` }, props: { title: `${d.name.uz} kaloriyasi: 100 g va porsiyada`, label: 'Taomlar kaloriyasi', kicker: `${v.kcal} kkal / 100 g`, color: '#b45309', photo: ph } });
  }
  for (const g of gyms) {
    // 24.12: у залов вне Ташкента — свой город (раньше на превью всем писали «Ташкент»)
    const dist = (g.city ? CITIES[g.city] : undefined) ?? allAreas.find((x) => x.slug === g.district);
    const min = g.prices.length ? Math.min(...g.prices.map((p) => p.amount)) : null;
    for (const lang of ['ru', 'uz'] as const) {
      out.push({ params: { name: `gym-${lang}-${g.slug}` }, props: {
        title: lang === 'ru' ? `${g.name.ru}: цены, часы работы, адрес` : `${g.name.uz}: narxlar, ish vaqti, manzil`,
        label: lang === 'ru' ? `Зал · ${dist?.ru ?? 'Ташкент'}` : `Zal · ${dist?.uz ?? 'Toshkent'}`,
        kicker: min ? (lang === 'ru' ? `от ${sum('ru', min)}` : `${sum('uz', min)} dan`) : undefined,
        color: '#0f3a2b', photo: GP[g.slug]?.big,
      } });
    }
  }
  return out;
}

export async function getStaticPaths() {
  const all = await articles();
  return [
    ...extra(),
    { params: { name: 'default' }, props: { title: 'Спортивная жизнь Узбекистана', label: 'Афиша · результаты · залы · калории', color: '#0f3a2b' } },
    ...all.flatMap((a: Article) => {
      const base = { title: a.data.title, label: rubricName[a.data.lang][a.data.rubric], kicker: a.data.kicker, color: rubricColor[a.data.rubric], photo: a.data.photo?.src };
      return [
        { params: { name: `${a.data.lang}-${a.data.slug}` }, props: base },
        { params: { name: `tile-${a.data.lang}-${a.data.slug}` }, props: { ...base, tile: true } },
      ];
    }),
  ];
}

export const GET: APIRoute = async ({ props }) => {
  const p = props as { title: string; label: string; kicker?: string; color: string; tile?: boolean; photo?: string };
  const png = p.tile ? await tilePng(p) : await ogPng(p);
  return new Response(png, { headers: { 'Content-Type': 'image/png' } });
};
