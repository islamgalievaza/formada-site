import raw from './events.json';
export type SportEvent = {
  id: string; title: string; type: string; date: string; end_date: string | null; time: string | null;
  place: string; address: string | null; district: string | null; price_uzs: number | null; price_note: string | null;
  level: string; desc: string; reg_url: string | null; source_url: string; source: string; article?: string | null; repeat?: string;
  /** Отменено: из списков уходит, страница остаётся с пометкой. */ cancelled?: boolean;
  /** Цена «от». */ price_from?: boolean; /** Повышение цены с даты. */ price_steps?: { from: string; uzs: number }[];
  /** Город латиницей (ключ CITY). Нет поля — Ташкент. */ city?: string;
  /** Дни недели повтора: у узбекской версии текст repeat переведён, дни берём из русского. */ days?: number[];
};
export const TYPES: Record<string, { ru: string; color: string; bot?: string }> = {
  run: { ru: 'Бег', color: '#2459d6', bot: 'Подготовь меня к забегу' },
  chess: { ru: 'Шахматы', color: '#14201a' },
  football: { ru: 'Футбол', color: '#1f7a54' },
  fight: { ru: 'Единоборства', color: '#d61f69' },
  ski: { ru: 'Лыжи и сноуборд', color: '#0d8f8a', bot: 'Подготовь ноги к сезону' },
  hike: { ru: 'Походы', color: '#7a5a1f', bot: 'Составь план подготовки к походу' },
  workout: { ru: 'Тренировки', color: '#e4572e', bot: 'Составь план тренировок' },
  yoga: { ru: 'Йога', color: '#7b61ff' },
  cycling: { ru: 'Велосипед', color: '#0b7285' },
  tennis: { ru: 'Теннис и падел', color: '#a16207' },
  kids: { ru: 'Для детей', color: '#c2410c' },
  gymnastics: { ru: 'Гимнастика', color: '#db2777' },
  fencing: { ru: 'Фехтование', color: '#334155' },
  skating: { ru: 'Каток', color: '#0284c7' },
  other: { ru: 'Другое', color: '#5b6961' },
};
export const LEVEL: Record<string, string> = { beginner: 'для новичков', all: 'для всех', advanced: 'для подготовленных', spectator: 'смотреть' };
/** Сегодня по Ташкенту (UTC+5), YYYY-MM-DD. */
export const todayTash = () => new Date(Date.now() + 5 * 3600e3).toISOString().slice(0, 10);
const WD: [RegExp, number][] = [[/пн|понедельник/, 1], [/вт(?!о)|вторник/, 2], [/ср(?!о)|сред/, 3], [/чт|четверг/, 4], [/пт|пятниц/, 5], [/сб|суббот/, 6], [/вс|воскресень/, 0]];
/** Дни недели повторяющегося события («каждую субботу», «пн, ср и пт»). */
export const repeatDays = (r?: string) => (r ? WD.filter(([re]) => re.test(r.toLowerCase())).map(([, d]) => d) : []);
/** Цена на сегодня: у забегов взнос растёт по датам. */
const step = (e: SportEvent, today = todayTash()): SportEvent => { const s = (e.price_steps ?? []).filter((x) => x.from <= today).pop(); return s ? { ...e, price_uzs: s.uzs } : e; };
/** Для еженедельных событий переносит дату на ближайший подходящий день не раньше сегодняшнего. */
const roll = (e: SportEvent, today = todayTash()): SportEvent => {
  const days = repeatDays(e.repeat);
  if (!days.length || e.end_date || e.date >= today) return e;
  const d = new Date(today + 'T00:00:00Z');
  for (let i = 0; i < 7; i++) { if (days.includes(d.getUTCDay())) break; d.setUTCDate(d.getUTCDate() + 1); }
  return { ...e, date: d.toISOString().slice(0, 10) };
};
export const events = (raw as SportEvent[]).map((e) => roll(step(e))).sort((a, b) => a.date.localeCompare(b.date) || (a.time ?? '').localeCompare(b.time ?? ''));
/** Будущие события относительно даты сборки (сайт пересобирается каждый день). */
export const upcoming = (today = todayTash()) => events.filter((e) => !e.cancelled && (e.end_date ?? e.date) >= today);
export const price = (e: SportEvent) => (e.price_uzs === 0 ? 'бесплатно' : e.price_uzs ? `${e.price_from ? 'от ' : ''}${new Intl.NumberFormat('ru-RU').format(e.price_uzs)} сум` : 'цену уточняйте');

// ——— Узбекская афиша: перевод лежит в events-uz.json по id. Событие без перевода на uz-странице не показываем.
import uzRaw from './events-uz.json';
type UzText = { title: string; place: string; desc: string; repeat?: string; price_note?: string };
const UZ = uzRaw as Record<string, UzText>;
export const TYPES_UZ: Record<string, string> = { run: 'Yugurish', chess: 'Shaxmat', football: 'Futbol', fight: 'Yakkakurash', ski: 'Changʻi va snoubord', hike: 'Sayohat', workout: 'Mashgʻulotlar', yoga: 'Yoga', cycling: 'Velosiped', tennis: 'Tennis va padel', kids: 'Bolalar uchun', gymnastics: 'Gimnastika', fencing: 'Qilichbozlik', skating: 'Konki', other: 'Boshqa' };
export const LEVEL_UZ: Record<string, string> = { beginner: 'yangi boshlovchilar uchun', all: 'hamma uchun', advanced: 'tayyorlanganlar uchun', spectator: 'tomosha qilish' };
export const priceUz = (e: SportEvent) => (e.price_uzs === 0 ? 'bepul' : e.price_uzs ? `${new Intl.NumberFormat('ru-RU').format(e.price_uzs)} soʻm${e.price_from ? 'dan' : ''}` : 'narxini aniqlang');
/** Событие с узбекским текстом или null, если перевода ещё нет. */
export const uzOf = (e: SportEvent): SportEvent | null => {
  const u = UZ[e.id]; if (!u) return null;
  return { ...e, days: repeatDays(e.repeat), title: u.title, place: u.place, desc: u.desc, repeat: e.repeat ? u.repeat ?? e.repeat : undefined, price_note: u.price_note ?? null };
};
export const hasUz = (id: string) => id in UZ;

/** Идёт ли событие в этот день: разовое, длинное или повторяющееся («каждый вторник и четверг»). */
export const isOn = (e: SportEvent, iso: string) => (e.end_date ?? e.date) >= iso && e.date <= iso ? true : !e.end_date && e.date <= iso && (e.days ?? repeatDays(e.repeat)).includes(new Date(iso + 'T00:00:00Z').getUTCDay());
/** Подборка: сначала по одному событию на каждый ключ (вид спорта или фото), потом остальные по дате. */
export const mixed = (list: SportEvent[], n: number, key: (e: SportEvent) => string = (e) => e.type) => {
  const seen = new Set<string>();
  const first = list.filter((e) => (seen.has(key(e)) ? false : (seen.add(key(e)), true)));
  return [...first, ...list.filter((e) => !first.includes(e))].slice(0, n).sort((a, b) => a.date.localeCompare(b.date));
};

/** Города афиши: 24.12 афиша стала общей для всего Узбекистана. */
export const CITY: Record<string, { ru: string; uz: string }> = {
  tashkent: { ru: 'Ташкент', uz: 'Toshkent' }, samarkand: { ru: 'Самарканд', uz: 'Samarqand' }, bukhara: { ru: 'Бухара', uz: 'Buxoro' },
  namangan: { ru: 'Наманган', uz: 'Namangan' }, andijan: { ru: 'Андижан', uz: 'Andijon' }, fergana: { ru: 'Фергана', uz: 'Fargʻona' }, kokand: { ru: 'Коканд', uz: 'Qoʻqon' },
  khiva: { ru: 'Хива', uz: 'Xiva' }, urgench: { ru: 'Ургенч', uz: 'Urganch' }, nukus: { ru: 'Нукус', uz: 'Nukus' }, karshi: { ru: 'Карши', uz: 'Qarshi' }, termez: { ru: 'Термез', uz: 'Termiz' },
  navoi: { ru: 'Навои', uz: 'Navoiy' }, jizzakh: { ru: 'Джизак', uz: 'Jizzax' }, gulistan: { ru: 'Гулистан', uz: 'Guliston' }, zaamin: { ru: 'Зомин', uz: 'Zomin' }, mountains: { ru: 'Горы под Ташкентом', uz: 'Toshkent togʻlari' },
};
export const cityOf = (e: SportEvent) => (e.city && CITY[e.city] ? e.city : 'tashkent');
