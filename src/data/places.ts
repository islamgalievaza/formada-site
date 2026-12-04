// Спортивные места Узбекистана из OpenStreetMap (ODbL, © участники OpenStreetMap).
import raw from './places.json';
export type Place = {
  slug: string; osm_type: string; osm_id: number; name: { ru: string; uz: string }; category: string; city: string;
  lat: number; lon: number; address?: string | null; phone?: string | null; website?: string | null; instagram?: string | null; telegram?: string | null;
  opening_hours?: string | null; sports?: string[]; source: string;
};
export const CITIES: Record<string, { ru: string; in: string; uz: string }> = {
  tashkent: { ru: 'Ташкент', in: 'в Ташкенте', uz: 'Toshkent' }, samarkand: { ru: 'Самарканд', in: 'в Самарканде', uz: 'Samarqand' },
  bukhara: { ru: 'Бухара', in: 'в Бухаре', uz: 'Buxoro' }, namangan: { ru: 'Наманган', in: 'в Намангане', uz: 'Namangan' },
  andijan: { ru: 'Андижан', in: 'в Андижане', uz: 'Andijon' }, fergana: { ru: 'Фергана', in: 'в Фергане', uz: 'Fargʻona' },
  nukus: { ru: 'Нукус', in: 'в Нукусе', uz: 'Nukus' }, karshi: { ru: 'Карши', in: 'в Карши', uz: 'Qarshi' },
  termez: { ru: 'Термез', in: 'в Термезе', uz: 'Termiz' }, jizzakh: { ru: 'Джизак', in: 'в Джизаке', uz: 'Jizzax' },
  navoi: { ru: 'Навои', in: 'в Навои', uz: 'Navoiy' }, urgench: { ru: 'Ургенч', in: 'в Ургенче', uz: 'Urganch' },
  gulistan: { ru: 'Гулистан', in: 'в Гулистане', uz: 'Guliston' }, nurafshon: { ru: 'Нурафшон', in: 'в Нурафшоне', uz: 'Nurafshon' },
  kokand: { ru: 'Коканд', in: 'в Коканде', uz: 'Qoʻqon' }, margilan: { ru: 'Маргилан', in: 'в Маргилане', uz: 'Margʻilon' },
  chirchiq: { ru: 'Чирчик', in: 'в Чирчике', uz: 'Chirchiq' }, angren: { ru: 'Ангрен', in: 'в Ангрене', uz: 'Angren' },
  almalyk: { ru: 'Алмалык', in: 'в Алмалыке', uz: 'Olmaliq' }, other: { ru: 'Другие города', in: 'в других городах', uz: 'Boshqa' },
};
export const CATS: Record<string, { ru: string; many: string; icon: string; color: string }> = {
  gym: { ru: 'Фитнес и тренажёрный зал', many: 'Фитнес-клубы и тренажёрные залы', icon: 'barbell', color: '#0f3a2b' },
  pool: { ru: 'Бассейн', many: 'Бассейны', icon: 'swimming', color: '#0284c7' },
  martial: { ru: 'Единоборства', many: 'Секции единоборств', icon: 'karate', color: '#d61f69' },
  tennis: { ru: 'Теннис и падел', many: 'Теннисные и падел-корты', icon: 'ball-tennis', color: '#a16207' },
  football: { ru: 'Футбольное поле', many: 'Футбольные поля и мини-футбол', icon: 'ball-football', color: '#1f7a54' },
  stadium: { ru: 'Стадион', many: 'Стадионы', icon: 'ball-football', color: '#334155' },
  yoga: { ru: 'Йога', many: 'Йога-студии', icon: 'yoga', color: '#7b61ff' },
  dance: { ru: 'Танцы', many: 'Танцевальные студии', icon: 'run', color: '#c2410c' },
  chess: { ru: 'Шахматы', many: 'Шахматные клубы', icon: 'chess-knight', color: '#14201a' },
  ice: { ru: 'Каток', many: 'Катки', icon: 'run', color: '#0ea5e9' },
  horse: { ru: 'Конный спорт', many: 'Конные клубы', icon: 'run', color: '#7a5a1f' },
  kids: { ru: 'Детская спортшкола', many: 'Детские спортивные школы', icon: 'run', color: '#e4572e' },
  shop: { ru: 'Спорттовары', many: 'Магазины спорттоваров', icon: 'barbell', color: '#5b6961' },
  other_sport: { ru: 'Спорт', many: 'Другие спортивные места', icon: 'run', color: '#5b6961' },
};
export const places = (raw as Place[]).filter((p) => p.slug && p.name?.ru && CITIES[p.city] && CATS[p.category]);
export const inCity = (c: string) => places.filter((p) => p.city === c);
export const cityCats = (c: string) => Object.keys(CATS).filter((k) => places.some((p) => p.city === c && p.category === k));
export const MIN_LIST = 2; // список «категория в городе» индексируем от 2 мест
const R = 6371;
export const distKm = (a: Place, b: Place) => {
  const dLat = ((b.lat - a.lat) * Math.PI) / 180, dLon = ((b.lon - a.lon) * Math.PI) / 180;
  const s = Math.sin(dLat / 2) ** 2 + Math.cos((a.lat * Math.PI) / 180) * Math.cos((b.lat * Math.PI) / 180) * Math.sin(dLon / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(s));
};
/** У места достаточно данных для отдельной индексируемой страницы: адрес, телефон, сайт или часы. */
export const rich = (p: Place) => [p.address, p.phone, p.website, p.opening_hours, p.instagram, p.telegram].filter(Boolean).length >= 1;
