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
  prices: { kind: string; amount: number; source?: string | null; note?: L10n | null; checked?: string; from?: boolean; byClub?: boolean }[];
  /** 14.12: общая сноска к ценам (НДС, рассрочка); duplicateOf — дубль другой карточки: страница остаётся (noindex), в списках не показываем */
  priceNote?: L10n; duplicateOf?: string; confidence?: string; source: { url: string | null; checked: string };
  geo?: { lat: number; lon: number; exact: boolean };
  /** 14.12: город (по умолчанию Ташкент), «только для женщин», круглосуточно — для подборок /zallar/zhenskie/, /kruglosutochno/, городов */
  city?: string; women?: boolean; h24?: boolean;
  /** 14.12: из карточки 1fit — «метро рядом» и удобства (душ, сауна, парковка…) */
  metro_near?: boolean; amenities?: string[];
};

export const dishes = dishesRaw as Dish[];
/** Районы Ташкента. Города (Самарканд, Бухара) — записи с city, только для поиска по залу: allAreas. */
export const allAreas = districtsRaw as District[];
export const districts = allAreas.filter((d) => !d.city);
/** Демо-зал виден только при разработке и никогда не попадает в сборку для сайта. */
export const gymPages = (gymsRaw as Gym[]).filter((g) => import.meta.env.DEV || !g.demo);
export const gyms = gymPages.filter((g) => !g.duplicateOf);
export const MIN_GYMS = 3;
export const gymsIn = (d: string) => gyms.filter((g) => g.district === d);
export const cityOf = (g: Gym) => g.city ?? 'tashkent';
export const tashkentGyms = gyms.filter((g) => cityOf(g) === 'tashkent');
/** Города вне Ташкента: падежи для заголовков подборок. Ключ — g.city. */
export const CITIES: Record<string, { topic: string; ru: string; gen: string; in: string; uz: string }> = {
  samarkand: { topic: 'samarkand', ru: 'Самарканд', gen: 'Самарканда', in: 'в Самарканде', uz: 'Samarqand' },
  bukhara: { topic: 'bukhara', ru: 'Бухара', gen: 'Бухары', in: 'в Бухаре', uz: 'Buxoro' },
  andijan: { topic: 'andijan', ru: 'Андижан', gen: 'Андижана', in: 'в Андижане', uz: 'Andijon' },
  namangan: { topic: 'namangan', ru: 'Наманган', gen: 'Намангана', in: 'в Намангане', uz: 'Namangan' },
  navoi: { topic: 'navoi', ru: 'Навои', gen: 'Навои', in: 'в Навои', uz: 'Navoiy' },
  fergana: { topic: 'fergana', ru: 'Фергана', gen: 'Ферганы', in: 'в Фергане', uz: 'Fargʻona' },
  'tashkent-region': { topic: 'toshkent-viloyati', ru: 'Ташкентская область', gen: 'Ташкентской области', in: 'в Ташкентской области', uz: 'Toshkent viloyati' },
};
/** Удобства из 1fit → подписи */
export const AMENITY: Record<string, { ru: string; uz: string }> = {
  shower: { ru: 'душ', uz: 'dush' }, sauna: { ru: 'сауна', uz: 'sauna' }, parking: { ru: 'парковка', uz: 'avtoturargoh' }, wifi: { ru: 'Wi‑Fi', uz: 'Wi‑Fi' },
  towels: { ru: 'полотенца', uz: 'sochiq' }, prayer_room: { ru: 'намазхана', uz: 'namozxona' }, kids_ok: { ru: 'можно с ребёнком', uz: 'bola bilan mumkin' },
  ac: { ru: 'кондиционер', uz: 'konditsioner' }, hairdryer: { ru: 'фен', uz: 'fen' }, water: { ru: 'вода', uz: 'suv' }, tea: { ru: 'чай', uz: 'choy' },
  bathrobes: { ru: 'халаты', uz: 'xalat' }, fitbar: { ru: 'фитобар', uz: 'fitobar' }, music: { ru: 'музыка', uz: 'musiqa' }, metro: { ru: 'метро рядом', uz: 'metro yaqin' },
};
/** Расстояние в метрах между двумя точками */
export const distM = (a: { lat: number; lon: number }, b: { lat: number; lon: number }) => {
  const R = 6371000, r = Math.PI / 180, dLa = (b.lat - a.lat) * r, dLo = (b.lon - a.lon) * r;
  const x = Math.sin(dLa / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dLo / 2) ** 2;
  return Math.round(2 * R * Math.asin(Math.sqrt(x)));
};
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
