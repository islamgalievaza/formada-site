import { getCollection, type CollectionEntry } from 'astro:content';
import type { Lang } from './i18n';

export type Article = CollectionEntry<'articles'>;
export const RUBRICS = ['news', 'sport', 'menu', 'engineer', 'story', 'compare', 'guide', 'opinion', 'razbor'] as const;
export type Rubric = (typeof RUBRICS)[number];
export const rubricSlug: Record<string, string> = { news: 'novosti', sport: 'sport', menu: 'menyu-nedeli', engineer: 'kak-eto-ustroeno', story: 'istorii', compare: 'zamery', guide: 'gidy', opinion: 'mnenie', razbor: 'razbory' };
export const rubricName = {
  ru: { news: 'Новости', sport: 'Спорт', menu: 'Меню недели', engineer: 'Как это устроено', story: 'Истории', compare: 'Замеры', guide: 'Гиды', opinion: 'Мнение редакции', razbor: 'Разборы' },
  uz: { news: 'Yangiliklar', sport: 'Sport', menu: 'Hafta menyusi', engineer: 'Bu qanday ishlaydi', story: 'Hikoyalar', compare: 'Oʻlchovlar', guide: 'Qoʻllanmalar', opinion: 'Tahririyat fikri', razbor: 'Tahlillar' },
} as Record<Lang, Record<string, string>>;
/** Цвет рубрики: фон обложки и метка. Тёмные насыщенные тона, белый текст читается на всех. */
export const rubricColor: Record<string, string> = {
  news: '#2459d6',
  sport: '#d61f69',
  menu: '#e4572e',
  engineer: '#0f3a2b',
  story: '#7b61ff',
  compare: '#0d8f8a',
  guide: '#65a30d',
  opinion: '#b45309',
  razbor: '#be123c',
};

/** Черновики видны только при разработке. */
export async function articles(lang?: Lang) {
  const all = await getCollection('articles', (a) => import.meta.env.DEV || !a.data.draft);
  return all.filter((a) => !lang || a.data.lang === lang).sort((a, b) => +b.data.date - +a.data.date || a.data.slug.localeCompare(b.data.slug));
}
export const fmtDate = (lang: Lang, d: Date) =>
  d.toLocaleDateString(lang === 'uz' ? 'uz-Latn-UZ' : 'ru-RU', { day: 'numeric', month: 'long', year: 'numeric' });
export const fmtDateShort = (lang: Lang, d: Date) =>
  d.toLocaleDateString(lang === 'uz' ? 'uz-Latn-UZ' : 'ru-RU', { day: 'numeric', month: 'long' });

/** Минуты чтения: ~180 слов в минуту для русского текста. Таблицы считаем как текст. */
export function readingMinutes(a: Article) {
  const words = (a.body ?? '').replace(/[#|*_>\-`\[\]()]/g, ' ').split(/\s+/).filter(Boolean).length;
  return Math.max(1, Math.round(words / 180));
}
export const minLabel = (lang: Lang, n: number) => (lang === 'uz' ? `${n} daqiqa` : `${n} мин`);
export const ogPath = (a: Article) => `/og/${a.data.lang}-${a.data.slug}.png`;
export const tilePath = (a: Article) => `/og/tile-${a.data.lang}-${a.data.slug}.png`;
/** Картинка для карточки: фото 800px, если есть, иначе плитка рубрики. */
export const cardImage = (a: Article) => (a.data.photo ? a.data.photo.src.replace(/\.jpg$/, '-800.jpg') : tilePath(a));
export const heroSrcset = (a: Article) => (a.data.photo ? `${a.data.photo.src.replace(/\.jpg$/, '-800.jpg')} 800w, ${a.data.photo.src} 1600w` : undefined);
