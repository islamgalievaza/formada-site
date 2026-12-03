import { getCollection, type CollectionEntry } from 'astro:content';
import type { Lang } from './i18n';

export type Article = CollectionEntry<'articles'>;
export const RUBRICS = ['news', 'menu', 'engineer', 'story', 'compare'] as const;
export const rubricSlug: Record<string, string> = { news: 'novosti', menu: 'menyu-nedeli', engineer: 'inzhener-razbiraet', story: 'istorii', compare: 'zamery' };
export const rubricName = {
  ru: { news: 'Новости', menu: 'Меню недели', engineer: 'Инженер разбирает', story: 'Истории', compare: 'Замеры' },
  uz: { news: 'Yangiliklar', menu: 'Hafta menyusi', engineer: 'Muhandis tahlili', story: 'Hikoyalar', compare: 'Oʻlchovlar' },
} as Record<Lang, Record<string, string>>;

/** Черновики видны только при разработке. */
export async function articles(lang?: Lang) {
  const all = await getCollection('articles', (a) => import.meta.env.DEV || !a.data.draft);
  return all.filter((a) => !lang || a.data.lang === lang).sort((a, b) => +b.data.date - +a.data.date);
}
export const fmtDate = (lang: Lang, d: Date) =>
  d.toLocaleDateString(lang === 'uz' ? 'uz-Latn-UZ' : 'ru-RU', { day: 'numeric', month: 'long', year: 'numeric' });
