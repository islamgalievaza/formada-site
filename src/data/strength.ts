// 17.12.2026: раздел «Силовые» — бодибилдинг и фитнес, пауэрлифтинг, армрестлинг. Данные в strength.json (факты только с источниками).
import data from './strength.json';
import photos from './strength-photos.json';
import { href, type Lang } from '../i18n';

export type L = { ru: string; uz: string };
export type Sport = { id: string; slug: string; name: L; short: L; lead: L; about: L[]; seo_title?: L; seo_desc?: L; faq?: { q: L; a: L }[]; federations: { name: L; short?: string; head?: L; site?: string; tg?: string; ig?: string; member?: string; source: string }[] };
export type Winner = { name: string; slug?: string | null; category: string; category_uz?: string; place: number | string; result?: string | null; result_uz?: string | null; hand?: string | null };
export type Lift = [number, boolean][] | null;
export type PEntry = { name: string; slug: string; sex: string; class: string; class_uz: string; bw?: number | null; bench: Lift; fourth?: any; best?: number | null; total?: number | null; place?: number | null; place_total?: number | null; division?: string | null; sub_places?: { div: string; place?: number | null; place_total?: number | null }[] | null; record?: string | null };
export type OplEntry = { meet: string; date: string; fed?: string; country?: string; town?: string; event?: string; eq?: string; div?: string; class?: string; bw?: number; squat: Lift; bench: Lift; deadlift: Lift; bs?: number; bb?: number; bd?: number; total?: number; place?: number | string; dots?: number; gl?: number };
export const wcat = (w: Winner, lang: Lang) => (lang === 'uz' && w.category_uz ? w.category_uz : w.category);
export const wres = (w: Winner, lang: Lang) => (lang === 'uz' && w.result_uz ? w.result_uz : w.result) ?? '';
export type Event = { id: string; sport: string; name: L; date: string; date_end?: string; city: L; country: L; level: string; para?: boolean; winners: Winner[]; note?: L; sources: string[]; protocol?: PEntry[]; medal_table?: { rank?: number; g: number; s: number; b: number; athletes?: number; countries?: number } | null; total_format?: string };
export type Planned = { sport: string; name: L; date: string; when?: L | null; city: L; country: L; source: string };
export type Athlete = { slug: string; sport: string; name: string; category: L; city?: L | null; titles: L[]; instagram?: string | null; name_lat?: string | null; para?: boolean; photo?: { src: string; author: string; license: string; url: string } | null; sources: string[]; sex?: string | null; opl?: OplEntry[]; opl_url?: string; note?: { ru: string; uz: string; source: string } };
export type Category = { slug: string; sport: string; name: L; who: L; judged: L; limits?: L | null; source: string; gender?: string; federation?: string; outfit?: L; poses?: L; source_note?: L | string; source_extra?: string[];
  // 27.12 SEO-завод: свои title/описание/H1/ответ сверху, доп. вопросы, сравнение похожих категорий (одна group — одна таблица)
  seo_title?: L; seo_desc?: L; h1?: L; lead?: L; faq_extra?: { q: L; a: L }[]; see_also?: string[];
  compare?: { group: string; since: number; look: L; classes: L; outfit: L; final: L } };
export type Rule = { sport: string; title: L; text: L; source: string };

export const CHECKED: string = data.checked;
export type Photo = { src: string; credit: string; license?: string; url: string; tier?: string; fit?: string };
export type GPhoto = Photo & { caption?: L };
const PH = photos as { athletes: Record<string, Photo>; events: Record<string, Photo>; sports: Record<string, Photo>; gallery?: Record<string, GPhoto[]>; categories?: Record<string, Photo>; facts?: Record<string, { ru: string[]; uz: string[]; sources: string[] }> };
export const galleryOf = (id: string): GPhoto[] => PH.gallery?.[id] ?? [];
export const catPhoto = (slug: string): Photo | undefined => PH.categories?.[slug];
export const factsOf = (slug: string) => PH.facts?.[slug];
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

// 17.12.2026 v1.1 (по разбору конкурентов: Fitness Volt, MuscleMemory, NPC, ФББР, OpenPowerlifting):
// медальный счёт, серии турниров (прошлый/следующий год), статистика атлета, пол, лидеры.
export type Medals = { g: number; s: number; b: number; n: number };
export const medalsOf = (ws: Winner[]): Medals => ({ g: ws.filter((w) => w.place === 1).length, s: ws.filter((w) => w.place === 2).length, b: ws.filter((w) => w.place === 3).length, n: ws.length });
export const medalLine = (m: Medals, lang: Lang) => {
  const parts = lang === 'ru' ? [m.g && `золото — ${m.g}`, m.s && `серебро — ${m.s}`, m.b && `бронза — ${m.b}`] : [m.g && `oltin — ${m.g}`, m.s && `kumush — ${m.s}`, m.b && `bronza — ${m.b}`];
  return parts.filter(Boolean).join(', ');
};
export const seriesKey = (id: string) => id.replace(/-(\d{1,3}-)?20\d\d.*$/, '');
export const seriesOf = (e: Event) => events.filter((x) => seriesKey(x.id) === seriesKey(e.id)).sort((a, b) => a.date.localeCompare(b.date));
export const gender = (a: Athlete): 'm' | 'f' => (a.sex === 'm' || a.sex === 'f' ? a.sex : /(^|[\s,(])Ж[\s,]|женщин|женск|бикини|велнес|фитнес-модель/i.test(a.category.ru) ? 'f' : 'm');
export type AthleteStats = { starts: number; g: number; s: number; b: number; best?: { level: string; place: number | string; e: Event }; since?: string };
const LV_RANK: Record<string, number> = { world: 1, games: 2, pro: 3, asia: 4, intl: 5, region: 6, national: 7, local: 8 };
export const athleteStats = (a: Athlete): AthleteStats => {
  const evs = athleteEvents(a); const ws = evs.map((e) => ({ e, w: e.winners.find((x) => x.slug === a.slug)! }));
  const num = (p: number | string) => (typeof p === 'number' ? p : 99);
  const best = [...ws].sort((x, y) => (LV_RANK[x.e.level] ?? 9) - (LV_RANK[y.e.level] ?? 9) || num(x.w.place) - num(y.w.place))[0];
  return { starts: ws.length, g: ws.filter((x) => x.w.place === 1).length, s: ws.filter((x) => x.w.place === 2).length, b: ws.filter((x) => x.w.place === 3).length,
    best: best ? { level: best.e.level, place: best.w.place, e: best.e } : undefined, since: evs.length ? evs.map((e) => e.date.slice(0, 4)).sort()[0] : undefined };
};
// Лидеры по медалям: открытая формула — сначала золото, потом серебро, потом бронза (как медальный зачёт Олимпиады).
export const leaders = (sport?: string) => athletes.filter((a) => (sport ? a.sport === sport : a.sport !== 'armwrestling')).map((a) => ({ a, st: athleteStats(a) }))
  .filter((x) => x.st.g + x.st.s + x.st.b > 0).sort((x, y) => y.st.g - x.st.g || y.st.s - x.st.s || y.st.b - x.st.b || x.a.name.localeCompare(y.a.name));
// Медальный зачёт Узбекистана: по виду спорта и году (только турниры мирового и азиатского уровня + игры).
export const medalTable = () => {
  const rows: { sport: string; year: string; m: Medals }[] = [];
  for (const e of events.filter((x) => x.sport !== 'armwrestling')) {
    const year = e.date.slice(0, 4); let r = rows.find((x) => x.sport === e.sport && x.year === year);
    if (!r) rows.push((r = { sport: e.sport, year, m: { g: 0, s: 0, b: 0, n: 0 } }));
    const m = e.medal_table ? { ...e.medal_table, n: e.medal_table.g + e.medal_table.s + e.medal_table.b } : medalsOf(e.winners); r.m.g += m.g; r.m.s += m.s; r.m.b += m.b; r.m.n += m.n;
  }
  return rows.sort((a, b) => b.year.localeCompare(a.year) || a.sport.localeCompare(b.sport));
};
export const sameCategory = (a: Athlete) => {
  const key = (x: Athlete) => x.category.ru.toLowerCase().split(/[;,(/]/)[0].replace(/\s+(до|свыше|\d).*$/, '').trim();
  const k = key(a);
  return athletes.filter((x) => x.slug !== a.slug && x.sport === a.sport).sort((x, y) => Number(key(y) === k) - Number(key(x) === k) || Number(gender(y) === gender(a)) - Number(gender(x) === gender(a)));
};
// Атлеты категории: по самому длинному совпавшему названию категории в поле «категория» атлета.
const catKey = (c: Category) => c.name.ru.split(' (')[0].toLowerCase().replace('ё', 'е');
export const categoryOf = (a: Athlete) => categories.filter((c) => c.sport === a.sport && a.category.ru.toLowerCase().replace('ё', 'е').includes(catKey(c))).sort((x, y) => catKey(y).length - catKey(x).length)[0];
export const categoryAthletes = (c: Category) => athletes.filter((a) => categoryOf(a)?.slug === c.slug);

// «Паспорт силы» (как OpenPowerlifting): все выступления атлета по полям — из протоколов наших турниров и из OpenPowerlifting.
export type Perf = { date: string; meet: string; eventId?: string; cls?: string; bw?: number | null; eq?: string; div?: string; squat: Lift; bench: Lift; deadlift: Lift; total?: number | null; place?: number | string | null; place_total?: number | null; record?: string | null; gl?: number; dots?: number; src: 'formada' | 'opl'; fed?: string };
const okMax = (l: Lift) => (l ? Math.max(0, ...l.filter((x) => x[1]).map((x) => x[0])) || null : null);
export const performances = (a: Athlete): Perf[] => {
  const out: Perf[] = [];
  for (const e of events) for (const p of e.protocol ?? []) if (p.slug === a.slug)
    out.push({ date: e.date, meet: e.name.ru, eventId: e.id, cls: p.class, bw: p.bw, div: p.division ?? undefined, squat: null, bench: p.bench, deadlift: null, total: p.total, place: p.place, place_total: p.place_total, record: p.record, src: 'formada' });
  for (const o of a.opl ?? []) out.push({ date: o.date, meet: o.meet, cls: o.class, bw: o.bw, eq: o.eq, div: o.div, squat: o.squat, bench: o.bench, deadlift: o.deadlift, total: o.total, place: o.place, gl: o.gl, dots: o.dots, src: 'opl', fed: o.fed });
  return out.sort((x, y) => y.date.localeCompare(x.date));
};
export const bests = (ps: Perf[]) => ({ squat: Math.max(0, ...ps.map((p) => okMax(p.squat) ?? 0)) || null, bench: Math.max(0, ...ps.map((p) => okMax(p.bench) ?? 0)) || null,
  deadlift: Math.max(0, ...ps.map((p) => okMax(p.deadlift) ?? 0)) || null, total: Math.max(0, ...ps.filter((p) => p.squat || p.deadlift).map((p) => p.total ?? 0)) || null, gl: Math.max(0, ...ps.map((p) => p.gl ?? 0)) || null });

// 17.12.2026: армрестлинг — отдельный раздел /armrestling/ (решение Азамата: это не про бодибилдинг). Остальное — /silovye/.
export const SEC = (sport: string) => (sport === 'armwrestling' ? 'armrestling' : 'silovye');
export const isArm = (x: { sport: string }) => x.sport === 'armwrestling';
export const ROOT = (sport: string, lang: Lang) => (sport === 'armwrestling' ? { name: lang === 'ru' ? 'Армрестлинг' : 'Armrestling', url: href(lang, 'armrestling') } : { name: lang === 'ru' ? 'Силовые' : 'Kuch sporti', url: href(lang, 'silovye') });
export const silSports = sports.filter((x) => !isArm({ sport: x.id }));
export const silEvents = events.filter((x) => !isArm(x));
export const silPlanned = planned.filter((x) => !isArm(x));
export const silAthletes = athletes.filter((x) => !isArm(x));

// v1.3 17.12: журнальный вид — обложка турнира с запасными вариантами, атлеты с фото вперёд
// 17.12 вечер: только свой кадр турнира; общий снимок вида спорта больше не подставляем (вводил в заблуждение) — вместо него фирменная обложка с городом
export const eventCover = (e: { id: string; sport: string }): Photo | undefined => eventPhoto(e.id) ?? galleryOf(e.id)[0];
export const withPhotoFirst = <T extends { photo?: unknown }>(xs: T[]) => [...xs.filter((x) => x.photo), ...xs.filter((x) => !x.photo)];
