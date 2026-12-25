// Продукты USDA FoodData Central (CC0) с русскими названиями: страницы «калорийность X».
import raw from './foods.json';
export type Portion = { ru: string; g: number; est?: boolean };
export type Food = {
  slug: string; name_ru: string; name_uz: string | null; group: string; state?: string | null;
  kcal: number; p: number; f: number; c: number; fiber?: number | null; sugar?: number | null;
  portions: Portion[]; usda_id: number; usda_name: string; aliases?: string[]; analog?: boolean; note?: string | null;
  /** английское название, если его ищут латиницей (tilapia calories) */
  name_en?: string;
  /** 25.12 SEO: падежи для вопросов «как ищут» — родительный («коньяка»), «в чём» («в коньяке»), «в одном …» («в одном яйце») */
  name_gen?: string; name_loc?: string; name_one?: string;
  /** тот же продукт после готовки без масла (USDA), для сравнения «сырой → готовый» */
  cooked?: { ru: string; kcal: number; p: number; f: number; c: number; usda_id: number; usda_name: string };
};
export const foods = (raw as Food[]).filter((x) => x.slug && x.kcal >= 0).sort((a, b) => a.name_ru.localeCompare(b.name_ru, 'ru'));
export const foodGroups = [...new Set(foods.map((x) => x.group))];
export const r1 = (n: number) => Math.round(n * 10) / 10;
export const kcalPortion = (x: Food, g: number) => Math.round((x.kcal * g) / 100);
export const proteinPer100kcal = (x: Food) => (x.kcal > 0 ? r1((x.p / x.kcal) * 100) : 0);
/** Родительный падеж для заголовков: «Калорийность хурмы» — простое правило, где не уверены, оставляем «Калорийность: Хурма». */
/** Дата сверки базы с USDA (импорт 03.12.2026) — показываем на странице. */
export const DATA_CHECKED = '03.12.2026';
/** Порции «мелкий / средний / крупный» по возрастанию веса — для ответа «сколько калорий в одном …» по размеру. */
export const sizePortions = (x: Food) => { const s = x.portions.filter((p) => /мелк|средн|крупн/.test(p.ru)); return s.length >= 2 ? [...s].sort((a, b) => a.g - b.g) : []; };
export const sizeName = (ru: string) => (ru.match(/очень крупный|мелкий|средний|крупный/) || [''])[0];
/** Сколько граммов помещается в заданные калории. */
export const gramsFor = (x: Food, kcal: number) => (x.kcal > 0 ? Math.round((kcal * 100) / x.kcal) : 0);
export const usdaUrl = (id: number) => `https://fdc.nal.usda.gov/food-details/${id}/nutrients`;

// ── Узбекская версия: страницы /uz/kaloriya/produkt/<slug>/ есть только у продуктов с name_uz ──
export const uzFoods = foods.filter((x) => x.name_uz).map((x) => ({ ...x, name_uz: x.name_uz!.replace(/(?<=[OoGg])['’`‘]/g, 'ʻ').replace(/['’`]/g, 'ʼ') })).sort((a, b) => a.name_uz!.localeCompare(b.name_uz!, 'uz'));
export const groupUz: Record<string, string> = {
  'Мясо и птица': 'Goʻsht va parranda', 'Овощи и зелень': 'Sabzavot va koʻkat', 'Крупы и гарниры': 'Yormalar va garnirlar',
  'Фрукты': 'Mevalar', 'Молочные продукты': 'Sut mahsulotlari', 'Рыба и морепродукты': 'Baliq va dengiz mahsulotlari',
  'Напитки': 'Ichimliklar', 'Сухофрукты и орехи': 'Quruq mevalar va yongʻoqlar', 'Хлеб и выпечка': 'Non va pishiriqlar',
  'Сладости': 'Shirinliklar', 'Бобовые': 'Dukkaklilar', 'Масла и жиры': 'Yogʻlar', 'Снеки': 'Gazaklar', 'Яйца': 'Tuxum',
};
export const stateUz: Record<string, string> = {
  'сырой': 'xom', 'свежий': 'yangi', 'варёный': 'qaynatilgan', 'жареный': 'qovurilgan', 'запечённый': 'pishirilgan', 'сушёный': 'quritilgan',
  'консервированный': 'konserva', 'гриль': 'gril', 'солёный': 'tuzlangan', 'квашеный': 'achitilgan', 'копчёный': 'dudlangan',
  'вяленый': 'quritilgan', 'тушёный': 'dimlangan', 'маринованный': 'marinadlangan', 'поджаренный': 'qizartirilgan',
};
const PU: [RegExp, string][] = [
  [/стакан(а)? \(240 мл\)/g, 'stakan (240 ml)'], [/стакан 250 мл/g, 'stakan 250 ml'], [/ст\. ложк[аи]/g, 'osh qoshiq'], [/ч\. ложка/g, 'choy qoshiq'],
  [/шт\./g, 'dona'], [/очень крупный/g, 'juda katta'], [/крупный/g, 'katta'], [/средний/g, 'oʻrtacha'], [/мелкий/g, 'kichik'],
  [/нарезанный/g, 'toʻgʻralgan'], [/ломтиками/g, 'boʻlaklab'], [/тёртый/g, 'qirgʻichlangan'], [/целые/g, 'butun'], [/половинки/g, 'yarimta'], [/пюре/g, 'pyure'],
  [/^порция$/g, 'porsiya'], [/порция/g, 'porsiya'], [/ломти[кь]/g, 'tilim'], [/кусочек|кусок/g, 'boʻlak'], [/½ филе|филе/g, 'file'], [/горсть/g, 'hovuch'],
  [/банка/g, 'banka'], [/бутылка/g, 'shisha'], [/ л\b/g, ' l'], [/ мл\b/g, ' ml'], [/лист/g, 'barg'], [/плитка/g, 'plitka'], [/пачка/g, 'qadoq'],
  [/побег/g, 'novda'], [/кочан/g, 'bosh'], [/голень/g, 'boldir'], [/бедро/g, 'son'], [/печенье/g, 'pechenye'], [/бокал/g, 'qadah'], [/ядро/g, 'magʻiz'],
  [/стебель/g, 'poya'], [/булочка/g, 'bulochka'], [/стаканчик/g, 'stakancha'], [/грудка/g, 'koʻkrak'], [/стейк/g, 'steyk'], [/лепёшка/g, 'non'],
  [/рюмка/g, 'ryumka'], [/стопка/g, 'stopka'], [/финик/g, 'xurmo'], [/початок/g, 'soʻta'], [/окорочок/g, 'son'], [/яйцо/g, 'tuxum'], [/палочка/g, 'tayoqcha'],
];
/** Перевод подписи порции. Если в подписи осталась кириллица — порцию на узбекской странице не показываем. */
export const portionUz = (ru: string) => { let s = ru; for (const [a, b] of PU) s = s.replace(a, b); return /[а-яё]/i.test(s) ? null : s; };
