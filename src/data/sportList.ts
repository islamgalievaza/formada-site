// 23.12.2026: раздел «Спорт» — залы из gyms.json и места из OpenStreetMap одним списком, без повторов.
import { fmt, type Lang } from '../i18n';
import { districts, gyms, cityOf, distM, type Gym } from './index';
import { byScore, isFull, monthOf } from './gymView';
import { CATS, CITIES, places, placeNameUz, type Place } from './places';

/** Тип зала из gyms.json → раздел «Спорта» */
const CAT_OF: Record<string, string> = { gym: 'gym', crossfit: 'gym', group: 'gym', pool: 'pool', boxing: 'martial', martial: 'martial', yoga: 'yoga', pilates: 'yoga', stretching: 'yoga', dance: 'dance', tennis: 'tennis', padel: 'tennis', outdoor: 'other_sport' };
export const catOfType = (t: string) => CAT_OF[t] ?? 'other_sport';
/** Короткие подписи плиток */
export const CAT_SHORT: Record<string, { ru: string; uz: string }> = {
  gym: { ru: 'Залы и фитнес', uz: 'Zal va fitnes' }, pool: { ru: 'Бассейны', uz: 'Basseynlar' }, martial: { ru: 'Бокс и борьба', uz: 'Boks va kurash' },
  yoga: { ru: 'Йога и пилатес', uz: 'Yoga va pilates' }, dance: { ru: 'Танцы', uz: 'Raqs' }, tennis: { ru: 'Теннис и падел', uz: 'Tennis va padel' },
  football: { ru: 'Футбол', uz: 'Futbol' }, stadium: { ru: 'Стадионы', uz: 'Stadionlar' }, kids: { ru: 'Детям', uz: 'Bolalarga' },
  ice: { ru: 'Катки', uz: 'Muz maydoni' }, chess: { ru: 'Шахматы', uz: 'Shaxmat' }, horse: { ru: 'Конный спорт', uz: 'Ot sporti' },
  other_sport: { ru: 'Другой спорт', uz: 'Boshqa sport' }, shop: { ru: 'Спорттовары', uz: 'Sport doʻkoni' },
};
const ORDER = Object.keys(CAT_SHORT);

// ── одно и то же место в двух базах ──
// общие слова не считаем именем: «Фитнес клуб» рядом с чужим залом — не повод показать его цены
const COMMON = new RegExp('^(' + [
  'fitn?es+s?', 'klub\\w*', 'club', 'glub', 'gyms?', 'zal\\w*', 'center', 'centr\\w*', 'sentr', 'markaz\\w*', 'sport\\w*', 'complex', 'kompleks\\w*', 'majmua\\w*', 'tren?aj\\w*', 'studi\\w*', 'bas+eyn\\w*', 'pool', 'swimming', 'stadion\\w*', 'suv', 'suzish', 'saroy\\w*', 'maktab\\w*', 'school', 'tennis\\w*', 'tenis\\w*', 'qishki', 'shahar\\w*', 'shaxar', 'tuman\\w*', 'the', 'and', 'dlya', 'wellness', 'power', 'universitet\\w*', 'olimp\\w*', 'olympic', 'uzbekistan',
  'фитнес\\w*', 'клуб\\w*', 'зал\\w*', 'центр\\w*', 'спорт\\w*', 'комплекс\\w*', 'тренаж\\w*', 'тренажё\\w*', 'студи\\w*', 'бассейн\\w*', 'крытый', 'зимний', 'стадион\\w*', 'дворец', 'дворца', 'водн\\w*', 'вид\\w*', 'школ\\w*', 'детск\\w*', 'юношеск\\w*', 'республиканск\\w*', 'олимп\\w*', 'резерв\\w*', 'район\\w*', 'город\\w*', 'теннис\\w*', 'тенисн\\w*', 'женск\\w*', 'для', 'плавательный', 'гимнаст\\w*', 'бокса?',
].join('|').replaceAll('\\w', '[a-zа-яёўқғҳ0-9]') + ')$');
const AREA = new Set([...districts, ...Object.values(CITIES)].flatMap((d) => [d.ru, d.uz]).join(' ').toLowerCase().match(/[a-zа-яёўқғҳ0-9]{3,}/g));
const words = (s: string) => new Set((s.toLowerCase().replace(/[ʻʼ’'`]/g, '').match(/[a-zа-яёўқғҳ0-9]{3,}/g) ?? []).filter((w) => !COMMON.test(w) && !AREA.has(w)));
const pWords = (p: Place) => new Set([...words(p.name.ru), ...words(p.name.uz ?? ''), ...words(placeNameUz(p))]);
const typeCats = (g: Gym) => new Set(g.types.map(catOfType));
const nameOf = new Map(gyms.map((g) => [g, words(`${g.name.ru} ${g.name.uz} ${g.brand ?? ''}`)]));
const HARD = ['stadium', 'shop', 'football', 'chess', 'horse', 'ice'];
const TWIN = new Map<string, Gym>();
for (const p of places) {
  if (HARD.includes(p.category)) continue;
  const w = pWords(p);
  let best: { g: Gym; m: number } | null = null;
  for (const g of gyms) {
    if (!g.geo) continue;
    const m = distM(p, g.geo);
    if (m > 300) continue;
    const same = [...w].some((x) => nameOf.get(g)!.has(x));
    if (same && (!best || m < best.m)) best = { g, m };
  }
  if (best) TWIN.set(p.slug, best.g);
}
/** Карточка зала с ценами и фото для места из OSM, если это одно и то же место */
export const twinOf = (p: Place) => TWIN.get(p.slug);

// Залы Ташкентской области записаны без города — относим к ближайшему, если он в 8 км
const NEAR = { chirchiq: [41.4689, 69.5822], angren: [41.0167, 70.1436], almalyk: [40.8447, 69.5986], nurafshon: [41.039, 69.356] } as const;
const sportCity = (g: Gym): string => {
  const c = cityOf(g);
  if (c !== 'tashkent-region') return c;
  return (g.geo && Object.entries(NEAR).find(([, [lat, lon]]) => distM(g.geo!, { lat, lon }) < 8000)?.[0]) || c;
};

export type Row = { slug: string; name: { ru: string; uz: string }; cats: string[]; g?: Gym; p?: Place };
const rows = new Map<string, Row[]>();
const push = (c: string, r: Row) => { if (CITIES[c]) rows.set(c, [...(rows.get(c) ?? []), r]); };
for (const g of gyms) if (!g.demo) {
  const cats = typeCats(g);
  for (const [slug, x] of TWIN) if (x === g) cats.add(places.find((p) => p.slug === slug)!.category);
  push(sportCity(g), { slug: g.slug, name: g.name, cats: [...cats], g });
}
for (const p of places) if (!TWIN.has(p.slug)) push(p.city, { slug: p.slug, name: { ru: p.name.ru, uz: placeNameUz(p) }, cats: [p.category], p });

const info = (p: Place) => [p.address, p.phone, p.opening_hours, p.website || p.instagram || p.telegram, p.near].filter(Boolean).length;
export const fullRow = (r: Row) => (r.g ? isFull(r.g) : !!r.p!.extra?.prices);
/** Места раздела: сначала с фото и ценой, потом по полноте данных */
export const sportRows = (city: string, cat: string | null, lang: Lang): Row[] =>
  (rows.get(city) ?? []).filter((r) => !cat || r.cats.includes(cat)).sort((a, b) =>
    Number(fullRow(b)) - Number(fullRow(a)) || (a.g && b.g ? byScore(lang)(a.g, b.g) : Number(!!b.g) - Number(!!a.g) || info(b.p!) - info(a.p!) || a.name[lang].localeCompare(b.name[lang], lang)));
export const sportCats = (city: string) => ORDER.filter((k) => (rows.get(city) ?? []).some((r) => r.cats.includes(k)));
export const sportCities = () => Object.keys(CITIES).filter((c) => c !== 'other' && rows.has(c)).sort((a, b) => rows.get(b)!.length - rows.get(a)!.length);
export const sportCount = (city: string, cat: string | null = null) => (rows.get(city) ?? []).filter((r) => !cat || r.cats.includes(cat)).length;
/** Самый дешёвый месячный абонемент в тренажёрный зал */
export const minMonth = (city: string, cat: string | null = 'gym') => {
  const a = (rows.get(city) ?? []).filter((r) => r.g && (!cat || r.cats.includes(cat))).map((r) => monthOf(r.g!)?.amount).filter((x): x is number => !!x);
  return a.length ? Math.min(...a) : null;
};
export const rowUrl = (r: Row, lang: Lang) => `/${lang}/${r.g ? 'zal' : 'mesto'}/${r.slug}/`;
export const placeWhere = (p: Place, lang: Lang) => p.address ?? (p.near ? (lang === 'ru' ? `рядом: ${p.near}` : `yaqinida: ${p.near}`) : null);
export const catIcon = (k: string) => CATS[k].icon;
export const plMest = (n: number, lang: Lang) => (lang === 'ru' ? `${n} ${n % 10 === 1 && n % 100 !== 11 ? 'место' : [2, 3, 4].includes(n % 10) && ![12, 13, 14].includes(n % 100) ? 'места' : 'мест'}` : `${n} ta joy`);

/** Часы OSM «Mo-Fr 09:00-18:00; Sa 10:00-15:00» → данные для «Открыто до…»; сложные записи не трогаем */
export const osmHours = (raw?: string | null): string | undefined => {
  if (!raw) return undefined;
  if (raw.trim() === '24/7') return '24';
  const out: string[][] = [];
  for (const part of raw.split(';').map((x) => x.trim()).filter(Boolean)) {
    if (/^((Mo|Tu|We|Th|Fr|Sa|Su|PH)[-,]?)+ off$/.test(part)) continue;
    const m = part.match(/^(?:((?:(?:Mo|Tu|We|Th|Fr|Sa|Su)[-,]?)+) )?(\d\d:\d\d)-(\d\d:\d\d)$/);
    if (!m) return undefined;
    out.push([m[1] ?? 'Mo-Su', m[2], m[3]]);
  }
  return out.length ? JSON.stringify(out) : undefined;
};
export const placePrice = (p: Place, lang: Lang) => {
  const a = p.extra?.prices?.map((x) => x.amount) ?? [];
  return a.length ? fmt(lang, Math.min(...a)) : null;
};
