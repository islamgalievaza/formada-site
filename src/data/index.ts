import dishesRaw from './dishes.json';
import districtsRaw from './districts.json';
import gymsRaw from './gyms.json';

export type L10n = { ru: string; uz: string };
export type Portion = { g: number; ru: string; uz: string };
export type Variant = { id: string; label: L10n; kcal: number; p: number; f: number; c: number; portions: Portion[] };
export type Dish = { slug: string; name: L10n; gen: string; aliases: { ru: string[]; uz: string[] }; variants: Variant[]; note: L10n | null };
export type District = { slug: string; ru: string; uz: string; city?: string };
export type Gym = {
  slug: string; demo?: boolean; brand: string; name: L10n; district: string; types: string[];
  address: L10n; hours: { code?: string; days: L10n; open: string; close: string }[];
  phone: string | null; bookingUrl: string | null; instagram: string | null;
  prices: { kind: string; amount: number; source?: string | null; note?: L10n | null; checked?: string; from?: boolean }[]; confidence?: string; source: { url: string | null; checked: string };
  geo?: { lat: number; lon: number; exact: boolean };
  /** 14.12: город (по умолчанию Ташкент), «только для женщин», круглосуточно — для подборок /zallar/zhenskie/, /kruglosutochno/, городов */
  city?: string; women?: boolean; h24?: boolean;
};

export const dishes = dishesRaw as Dish[];
/** Районы Ташкента. Города (Самарканд, Бухара) — записи с city, только для поиска по залу: allAreas. */
export const allAreas = districtsRaw as District[];
export const districts = allAreas.filter((d) => !d.city);
/** Демо-зал виден только при разработке и никогда не попадает в сборку для сайта. */
export const gyms = (gymsRaw as Gym[]).filter((g) => import.meta.env.DEV || !g.demo);
export const MIN_GYMS = 3;
export const gymsIn = (d: string) => gyms.filter((g) => g.district === d);
export const cityOf = (g: Gym) => g.city ?? 'tashkent';
export const tashkentGyms = gyms.filter((g) => cityOf(g) === 'tashkent');
/** Круглосуточно: флаг h24 или часы 00:00–24:00 на всю неделю */
export const isH24 = (g: Gym) => !!g.h24 || (g.hours.length > 0 && g.hours.every((h) => h.open === '00:00' && (h.close === '24:00' || h.close === '23:59')) && g.hours.some((h) => /Mo-Su|Su/.test(h.code ?? '')));
export const hasWomenOffer = (g: Gym) => g.prices.some((p) => p.kind === 'women_month' || /женщ/i.test(p.note?.ru ?? ''));
export const kcalFor = (v: Variant, g: number) => Math.round((v.kcal * g) / 100);

/** Светофор еды по калориям на 100 г: до 120 — зелёный, 120–250 — жёлтый, больше — красный. */
export type Light = 'g' | 'y' | 'r';
export const light = (kcal100: number): Light => (kcal100 < 120 ? 'g' : kcal100 <= 250 ? 'y' : 'r');
export const lightName = {
  ru: { g: 'лёгкое', y: 'умеренно', r: 'плотное' },
  uz: { g: 'yengil', y: 'oʻrtacha', r: 'zich' },
} as const;
