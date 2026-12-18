import { getCollection, type CollectionEntry } from 'astro:content';
import type { Lang } from './i18n';
import popular from './data/popular.json';
import { existsSync } from 'node:fs';

export type Article = CollectionEntry<'articles'>;
export const RUBRICS = ['news', 'sport', 'menu', 'engineer', 'story', 'compare', 'guide', 'opinion', 'razbor'] as const;
export type Rubric = (typeof RUBRICS)[number];
export const rubricSlug: Record<string, string> = { news: 'novosti', sport: 'sport', menu: 'menyu-nedeli', engineer: 'kak-eto-ustroeno', story: 'istorii', compare: 'zamery', guide: 'gidy', opinion: 'mnenie', razbor: 'razbory' };
export const rubricName = {
  ru: { news: 'Новости', sport: 'Спорт', menu: 'Меню недели', engineer: 'Как это устроено', story: 'Истории', compare: 'Замеры', guide: 'Гиды', opinion: 'Мнение редакции', razbor: 'Разборы' },
  uz: { news: 'Yangiliklar', sport: 'Sport', menu: 'Hafta menyusi', engineer: 'Bu qanday ishlaydi', story: 'Hikoyalar', compare: 'Oʻlchovlar', guide: 'Qoʻllanmalar', opinion: 'Tahririyat fikri', razbor: 'Tahlillar' },
} as Record<Lang, Record<string, string>>;
/** Подводка рубрики: 1–2 предложения под заголовком. */
export const rubricLead = {
  ru: { news: 'Коротко о спорте, еде и здоровье в Узбекистане: что случилось и что это значит для вас.', sport: 'Наши спортсмены, турниры и результаты: шахматы, бокс, дзюдо, футбол и всё, где Узбекистан на пьедестале.', menu: 'Меню на неделю из обычного магазина с ценами в сумах и калориями: готовим просто, едим сытно, укладываемся в бюджет.', engineer: 'Разбираем, как устроены залы, абонементы, диеты и добавки: откуда деньги и где подвох.', story: 'Истории людей, которые тренируются, худеют и выступают в Узбекистане.', compare: 'Сами взвешиваем, считаем и сравниваем: порции, цены и калории в цифрах.', guide: 'Пошаговые гиды: как начать бегать, выбрать зал, собрать тарелку.', opinion: 'Что редакция думает о спорте и здоровье в Узбекистане.', razbor: 'Подробные разборы матчей, турниров и решений.' },
  uz: { news: 'Oʻzbekistonda sport, ovqat va salomatlik haqida qisqacha.', sport: 'Sportchilarimiz, turnirlar va natijalar.', menu: 'Oddiy doʻkondan haftalik menyu: soʻmdagi narxlar va kaloriyalar bilan.', engineer: 'Zallar, abonementlar, parhezlar qanday ishlaydi.', story: 'Oʻzbekistonda mashq qilayotgan odamlar hikoyalari.', compare: 'Oʻzimiz tortamiz, hisoblaymiz va solishtiramiz.', guide: 'Bosqichma-bosqich qoʻllanmalar.', opinion: 'Tahririyat fikri.', razbor: 'Batafsil tahlillar.' },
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
// копия -800 могла не появиться (статью добавили без photo.py) — тогда исходное фото, а не пустая рамка (18.12)
const small = (src: string) => { const s = src.replace(/\.jpg$/, '-800.jpg'); return s !== src && existsSync(`public${s}`) ? s : src; };
export const cardImage = (a: Article) => (a.data.photo ? small(a.data.photo.src) : tilePath(a));
export const heroSrcset = (a: Article) => (a.data.photo && small(a.data.photo.src) !== a.data.photo.src ? `${small(a.data.photo.src)} 800w, ${a.data.photo.src} 1600w` : undefined);

/** «Читают сейчас» на главной: 5 статей.
 *  1) самые читаемые по Яндекс Метрике — src/data/popular.json (пишет tools/popular.py; берём, если файлу ≤ 14 дней);
 *  2) не хватает — свежие важные: за 10 дней, не новости-коротышки и не меню, сначала с фото;
 *  3) запас — просто самые свежие. То, что уже стоит выше на главной (exclude), не повторяем. */
const IMPORTANT = new Set(['sport', 'razbor', 'guide', 'opinion', 'engineer', 'compare', 'story']);
export function readingNow(lang: Lang, all: Article[], exclude: Article[] = [], n = 5, now = Date.now()) {
  const skip = new Set(exclude.map((a) => a.data.slug));
  const out: Article[] = [];
  const add = (a?: Article) => { if (a && !skip.has(a.data.slug) && !out.includes(a) && out.length < n) out.push(a); };
  const p = popular as { updated?: string; ru?: string[]; uz?: string[] };
  const fresh = p.updated && now - +new Date(p.updated) <= 14 * 864e5;
  if (fresh) for (const slug of p[lang] ?? []) add(all.find((a) => a.data.slug === slug));
  const recent = all.filter((a) => now - +a.data.date <= 10 * 864e5 && IMPORTANT.has(a.data.rubric));
  [...recent.filter((a) => a.data.photo), ...recent].forEach(add);
  all.forEach(add);
  return { items: out, fromMetrika: !!fresh && out.some((a) => (p[lang] ?? []).includes(a.data.slug)) };
}

/** «Читайте также» в конце статьи: 3 статьи той же рубрики и темы.
 *  Тема — общие слова заголовка и подводки (основа слова — первые 5 букв, слова от 5 букв: «Синдаров», «Гукеш», «калории»).
 *  Счёт: общие основы ×2 + та же рубрика +3; при равенстве — свежее. Если похожих нет — свежие той же рубрики. */
const STOP = new Set(['после', 'почему', 'чтобы', 'когда', 'который', 'котор', 'сколь', 'можно', 'нужно', 'этого', 'будет', 'стоит', 'самый', 'самые', 'keyin', 'uchun', 'qanday', 'qancha', 'boʻld', 'hamda', 'bilan', 'kerak']);
const stems = (a: Article) => new Set(`${a.data.title} ${a.data.description}`.toLowerCase().replace(/ё/g, 'е').split(/[^a-zа-яʻʼ'0-9]+/i).filter((w) => w.length >= 5).map((w) => w.slice(0, 5)).filter((w) => !STOP.has(w)));
export function relatedTo(a: Article, all: Article[], n = 3) {
  const mine = stems(a);
  return all
    .filter((x) => x.data.slug !== a.data.slug && x.data.lang === a.data.lang)
    .map((x) => { let common = 0; for (const s of stems(x)) if (mine.has(s)) common++; return { x, score: common * 2 + (x.data.rubric === a.data.rubric ? 3 : 0) }; })
    .sort((p, q) => q.score - p.score || +q.x.data.date - +p.x.data.date)
    .slice(0, n).map((p) => p.x);
}

/** Статьи-хабы под поиск: в каждой статье, где упоминается герой, внизу текста — ссылка на хаб.
 *  Ссылка появляется, только когда хаб опубликован (черновик на сайте не виден — битой ссылки не будет). */
export const HUBS = [
  { slug: 'zhavohir-sindarov-biografiya', re: /синдаров|sindarov/i, text: { ru: 'Всё о Жавохире Синдарове: биография и путь к матчу за корону', uz: 'Javohir Sindarov haqida hammasi: tarjimai hol va toj uchun bahsgacha yoʻl' } },
  { slug: 'abdukodir-husanov-statistika-karera', re: /хусанов|husanov|xusanov|khusanov/i, text: { ru: 'Всё об Абдукодире Хусанове: статистика и карьера в «Манчестер Сити»', uz: 'Abduqodir Husanov haqida hammasi: «Manchester Siti»dagi statistika va karyera' } },
] as const;
export function hubFor(a: Article, all: Article[]) {
  const text = `${a.data.title} ${a.data.description} ${(a.data.summary ?? []).join(' ')}`;
  const h = HUBS.find((x) => x.slug !== a.data.slug && x.re.test(text) && all.some((y) => y.data.slug === x.slug && y.data.lang === a.data.lang));
  return h ? { slug: h.slug, text: h.text[a.data.lang] } : null;
}
