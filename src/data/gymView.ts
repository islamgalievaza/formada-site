// 23.12.2026: каталог «Сборный» — общее для карточки, каталога и страницы зала.
import { fmt, som, type Lang } from '../i18n';
import { isH24, type Gym } from './index';
import gymPhotos from './gym-photos.json';
import gymGallery from './gym-gallery.json';

/** Разделы каталога: ключ → иконка и типы из gyms.json */
export const KINDS = [
  { k: 'gym', icon: 'barbell', types: ['gym'], ru: 'Тренажёрный зал', uz: 'Trenajyor zali' },
  { k: 'pool', icon: 'swimming', types: ['pool'], ru: 'Бассейн', uz: 'Basseyn' },
  { k: 'fight', icon: 'karate', types: ['boxing', 'martial'], ru: 'Бокс и борьба', uz: 'Boks va kurash' },
  { k: 'yoga', icon: 'yoga', types: ['yoga', 'pilates', 'stretching'], ru: 'Йога и пилатес', uz: 'Yoga va pilates' },
  { k: 'dance', icon: 'run', types: ['dance'], ru: 'Танцы', uz: 'Raqs' },
  { k: 'tennis', icon: 'ball-tennis', types: ['tennis', 'padel'], ru: 'Теннис и падел', uz: 'Tennis va padel' },
  { k: 'cross', icon: 'weight', types: ['crossfit'], ru: 'Кроссфит', uz: 'Krossfit' },
  { k: 'out', icon: 'ball-football', types: ['outdoor'], ru: 'На улице', uz: 'Ochiq havoda' },
] as const;
export const kindsOf = (g: Gym) => KINDS.filter((x) => x.types.some((t) => g.types.includes(t))).map((x) => x.k as string);
export const iconOf = (g: Gym) => KINDS.find((x) => x.types.some((t) => g.types.includes(t)))?.icon ?? 'run';

type Pic = { src: string; big: string; source: string; url?: string | null };
export const picsOf = (g: Gym): Pic[] => {
  const one = (gymPhotos as Record<string, Pic>)[g.slug];
  return (gymGallery as Record<string, Pic[]>)[g.slug] ?? (one ? [one] : []);
};

/** Самая низкая цена вида; from — тарифов несколько или клуб сам пишет «от» */
export const lowest = (g: Gym, kind: string) => {
  const a = g.prices.filter((p) => p.kind === kind && p.amount > 0);
  if (!a.length) return null;
  const amount = Math.min(...a.map((p) => p.amount));
  return { amount, from: a.some((p) => p.from || p.amount !== amount) };
};
export const monthOf = (g: Gym, women = false) => (women ? lowest(g, 'women_month') : null) ?? lowest(g, 'month') ?? lowest(g, 'women_month');

/** Полная карточка — есть фото или цена; остальные идут короткой строкой */
export const isFull = (g: Gym) => picsOf(g).length > 0 || g.prices.length > 0;
const score = (g: Gym) => (picsOf(g).length ? 4 : 0) + (monthOf(g) ? 3 : g.prices.length ? 2 : 0) + (g.hours.length ? 1 : 0) + (g.gmaps?.rating ? 0.5 : 0);
export const byScore = (lang: Lang) => (a: Gym, b: Gym) =>
  score(b) - score(a) || (monthOf(a)?.amount ?? 9e12) - (monthOf(b)?.amount ?? 9e12) || a.name[lang].localeCompare(b.name[lang], lang);

/** Часы для подписи «Открыто до…»: [код дней, с, до]; без кода дней не показываем ничего */
export const hoursData = (g: Gym): string | undefined =>
  isH24(g) ? '24' : g.hours.length && g.hours.every((h) => h.code) ? JSON.stringify(g.hours.map((h) => [h.code, h.open, h.close])) : undefined;

/** Сумма отдельно от слов — чтобы крупно набрать только число */
export const priceParts = (lang: Lang, g: Gym, women = false): { pre: string; n: string; post: string } | null => {
  const m = monthOf(g, women), o = lowest(g, 'single') ?? lowest(g, 'trial');
  const p = m ?? o;
  if (!p) return null;
  return lang === 'ru'
    ? { pre: p.from ? 'от ' : '', n: fmt(lang, p.amount), post: m ? 'сум в месяц' : 'сум за раз' }
    : { pre: m ? 'oyiga ' : 'bir marta ', n: fmt(lang, p.amount), post: p.from ? 'soʻmdan' : 'soʻm' };
};
export { som };
