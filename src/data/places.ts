// Спортивные места Узбекистана из OpenStreetMap (ODbL, © участники OpenStreetMap).
import raw from './places.json';
type L<T> = { ru: T; uz: T };
export type PlaceExtra = { title?: L<string>; desc?: L<string>; lead?: L<string>; prices?: { what: L<string>; amount: number }[]; faq?: L<{ q: string; a: string }[]>; src: { name: string; url: string; checked: string } };
export type Place = {
  slug: string; osm_type: string; osm_id: number; name: { ru: string; uz: string }; category: string; city: string;
  lat: number; lon: number; address?: string | null; phone?: string | null; website?: string | null; instagram?: string | null; telegram?: string | null;
  opening_hours?: string | null; sports?: string[]; source: string;
  extra?: PlaceExtra; // 23.12 SEO-завод: проверенные цены, FAQ и свой title — только из открытого источника с датой
  gone?: string; // 24.12: место закрылось (дата проверки): страница остаётся с пометкой, в списках не показываем
  near?: string | null; // ориентир по координатам OSM (обратный геокодинг), если нет адреса; на индексацию не влияет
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
export const placePages = (raw as Place[]).filter((p) => p.slug && p.name?.ru && CITIES[p.city] && CATS[p.category]);
export const places = placePages.filter((p) => !p.gone);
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

// ── Узбекская версия ──
export const CATS_UZ: Record<string, { one: string; many: string }> = {
  gym: { one: 'Fitnes va trenajyor zali', many: 'Fitnes-klublar va trenajyor zallari' },
  pool: { one: 'Basseyn', many: 'Basseynlar' },
  martial: { one: 'Yakkakurash', many: 'Yakkakurash seksiyalari' },
  tennis: { one: 'Tennis va padel', many: 'Tennis va padel kortlari' },
  football: { one: 'Futbol maydoni', many: 'Futbol va mini-futbol maydonlari' },
  stadium: { one: 'Stadion', many: 'Stadionlar' },
  yoga: { one: 'Yoga', many: 'Yoga studiyalari' },
  dance: { one: 'Raqs', many: 'Raqs studiyalari' },
  chess: { one: 'Shaxmat', many: 'Shaxmat klublari' },
  ice: { one: 'Muz maydoni', many: 'Muz maydonlari' },
  horse: { one: 'Ot sporti', many: 'Ot sporti klublari' },
  kids: { one: 'Bolalar sport maktabi', many: 'Bolalar sport maktablari' },
  shop: { one: 'Sport tovarlari', many: 'Sport tovarlari doʻkonlari' },
  other_sport: { one: 'Sport', many: 'Boshqa sport joylari' },
};
/** «в Ташкенте» по-узбекски: Toshkentda. */
export const cityInUz = (c: string) => (c === 'other' ? 'Oʻzbekistonda' : `${CITIES[c].uz}da`);
// Общие слова в названиях из OSM → узбекский; остальное (имена, бренды) — транслитом.
const WORDS: [RegExp, string][] = [
  [/спортивный комплекс|спорткомплекс/gi, 'sport majmuasi'], [/тренажёрный зал|тренажерный зал|качалка/gi, 'trenajyor zali'], [/спорт ?зал|спортзал/gi, 'sport zali'],
  [/фитнес[- ]?клуб/gi, 'fitnes klub'], [/фитнес[- ]?центр/gi, 'fitnes markaz'], [/фитнес/gi, 'fitnes'], [/мини[- ]?стадион/gi, 'mini stadion'],
  [/центральный стадион/gi, 'markaziy stadion'], [/городской стадион/gi, 'shahar stadioni'], [/стадион университета/gi, 'universitet stadioni'], [/стадион/gi, 'stadion'],
  [/настольный теннис/gi, 'stol tennisi'], [/теннисный комплекс/gi, 'tennis majmuasi'], [/теннисный корт/gi, 'tennis korti'], [/детский бассейн/gi, 'bolalar basseyni'],
  [/городской бассейн/gi, 'shahar basseyni'], [/зимний бассейн/gi, 'qishki basseyn'], [/плавательный центр/gi, 'suzish markazi'], [/бассейн/gi, 'basseyn'],
  [/мини футбол площадка/gi, 'mini futbol maydoni'], [/баскетбольная площадка/gi, 'basketbol maydoni'], [/баскетбольная секция/gi, 'basketbol seksiyasi'],
  [/футбольная школа/gi, 'futbol maktabi'], [/футбольный интернат/gi, 'futbol internati'], [/футбол клуб/gi, 'futbol klubi'], [/картодром/gi, 'kartodrom'],
  [/скалодром/gi, 'skalodrom'], [/велотрек/gi, 'velotrek'], [/велосипедный базар/gi, 'velosiped bozori'], [/дворец бокса/gi, 'boks saroyi'], [/бильярдная/gi, 'bilyardxona'],
  [/спорт магазин/gi, 'sport doʻkoni'], [/база спортивной гребли/gi, 'eshkak eshish bazasi'], [/вольная борьба|волная борьба/gi, 'erkin kurash'], [/спорткомплекс по фехтованию/gi, 'qilichbozlik sport majmuasi'],
  [/прокат горнолыжного снаряжения/gi, 'togʻ chang‘isi jihozlari ijarasi'], [/ремонт лыж и сноубордов/gi, 'chang‘i va snoubord taʼmiri'], [/турник/gi, 'turnik'],
];
const TR: Record<string, string> = { а: 'a', б: 'b', в: 'v', г: 'g', д: 'd', е: 'e', ё: 'yo', ж: 'j', з: 'z', и: 'i', й: 'y', к: 'k', л: 'l', м: 'm', н: 'n', о: 'o', п: 'p', р: 'r', с: 's', т: 't', у: 'u', ф: 'f', х: 'x', ц: 's', ч: 'ch', ш: 'sh', щ: 'sh', ъ: 'ʼ', ы: 'i', ь: '', э: 'e', ю: 'yu', я: 'ya', ў: 'oʻ', қ: 'q', ғ: 'gʻ', ҳ: 'h' };
const translit = (s: string) => s.replace(/[а-яёўқғҳ]/gi, (ch) => { const lo = ch.toLowerCase(); const t = TR[lo] ?? ''; return ch === lo ? t : t.charAt(0).toUpperCase() + t.slice(1); });
export const placeNameUz = (p: Place) => {
  let s = p.name.uz || p.name.ru;
  if (!/[а-яё]/i.test(s)) return s;
  for (const [a, b] of WORDS) s = s.replace(a, b);
  s = translit(s).replace(/‘/g, 'ʻ');
  return s.charAt(0).toUpperCase() + s.slice(1);
};
