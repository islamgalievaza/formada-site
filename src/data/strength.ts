// 17.12.2026: раздел «Силовые» — бодибилдинг и фитнес, пауэрлифтинг, армрестлинг. Данные в strength.json (факты только с источниками).
import data from './strength.json';
import photos from './strength-photos.json';
import type { Lang } from '../i18n';

export type L = { ru: string; uz: string };
export type Sport = { id: string; slug: string; name: L; short: L; lead: L; about: L[]; federations: { name: L; short?: string; head?: L; site?: string; tg?: string; ig?: string; member?: string; source: string }[] };
export type Winner = { name: string; slug?: string | null; category: string; category_uz?: string; place: number | string; result?: string | null; result_uz?: string | null };
export const wcat = (w: Winner, lang: Lang) => (lang === 'uz' && w.category_uz ? w.category_uz : w.category);
export const wres = (w: Winner, lang: Lang) => (lang === 'uz' && w.result_uz ? w.result_uz : w.result) ?? '';
export type Event = { id: string; sport: string; name: L; date: string; date_end?: string; city: L; country: L; level: string; para?: boolean; winners: Winner[]; note?: L; sources: string[] };
export type Planned = { sport: string; name: L; date: string; when?: L | null; city: L; country: L; source: string };
export type Athlete = { slug: string; sport: string; name: string; category: L; city?: L | null; titles: L[]; instagram?: string | null; name_lat?: string | null; para?: boolean; photo?: { src: string; author: string; license: string; url: string } | null; sources: string[] };
export type Category = { slug: string; sport: string; name: L; who: L; judged: L; limits?: L | null; source: string };
export type Rule = { sport: string; title: L; text: L; source: string };

export const CHECKED: string = data.checked;
export type Photo = { src: string; credit: string; license?: string; url: string; tier?: string };
const PH = photos as { athletes: Record<string, Photo>; events: Record<string, Photo>; sports: Record<string, Photo> };
export const sportPhoto = (id: string): Photo | undefined => PH.sports[id];
export const eventPhoto = (id: string): Photo | undefined => PH.events[id];
export const sports = data.sports as Sport[];
export const events = (data.events as Event[]).sort((a, b) => b.date.localeCompare(a.date));
export const planned = (data.calendar as Planned[]).sort((a, b) => a.date.localeCompare(b.date));
export const athletes = (data.athletes as Athlete[]).map((a) => { const p = PH.athletes[a.slug]; return p && !a.photo ? { ...a, photo: { src: p.src, author: p.credit, license: p.license && p.license !== 'источник' ? p.license : '', url: p.url } } : a; })
  .sort((a, b) => Number(!!b.photo) - Number(!!a.photo));
export const categories = data.categories as Category[];
export const rules = data.rules as Rule[];
export const categoryRulebook = (c: any) => (c.rulebook as string) || 'IFBB';

export const sportById = (id: string) => sports.find((s) => s.id === id)!;
export const tr = (x: L | undefined | null, lang: Lang) => (x ? x[lang] || x.ru : '');
export const athleteEvents = (a: Athlete) => events.filter((e) => e.winners.some((w) => w.slug === a.slug));
export const LEVEL: Record<string, L> = {
  world: { ru: 'Чемпионат мира', uz: 'Jahon chempionati' }, asia: { ru: 'Азия', uz: 'Osiyo' }, region: { ru: 'Центральная Азия', uz: 'Markaziy Osiyo' },
  national: { ru: 'Узбекистан', uz: 'Oʻzbekiston' }, pro: { ru: 'Профи', uz: 'Professional' }, intl: { ru: 'Международный', uz: 'Xalqaro' }, games: { ru: 'Игры', uz: 'Oʻyinlar' }, local: { ru: 'Областной', uz: 'Viloyat' },
};
const MON = { ru: ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'], uz: ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr'] };
export const fmtDate = (iso: string, lang: Lang, end?: string) => {
  const [y, m, d] = iso.split('-').map(Number);
  if (!d) return lang === 'ru' ? `${['январь', 'февраль', 'март', 'апрель', 'май', 'июнь', 'июль', 'август', 'сентябрь', 'октябрь', 'ноябрь', 'декабрь'][m - 1]} ${y}` : `${y}-yil ${MON.uz[m - 1]}`;
  if (end) { const [, m2, d2] = end.split('-').map(Number); if (m2 === m) return lang === 'ru' ? `${d}–${d2} ${MON.ru[m - 1]} ${y}` : `${y}-yil ${d}–${d2}-${MON.uz[m - 1]}`; if (d2) return lang === 'ru' ? `${d} ${MON.ru[m - 1]} — ${d2} ${MON.ru[m2 - 1]} ${y}` : `${y}-yil ${d}-${MON.uz[m - 1]} — ${d2}-${MON.uz[m2 - 1]}`; }
  return lang === 'ru' ? `${d} ${MON.ru[m - 1]} ${y}` : `${y}-yil ${d}-${MON.uz[m - 1]}`;
};
export const place = (p: number | string, lang: Lang) => (typeof p === 'number' ? (lang === 'ru' ? `${p} место` : `${p}-oʻrin`) : p);
export const medal = (p: number | string) => (p === 1 ? 'g' : p === 2 ? 's' : p === 3 ? 'b' : '');
export const host = (u: string) => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch { return u; } };
