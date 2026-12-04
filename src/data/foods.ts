// Продукты USDA FoodData Central (CC0) с русскими названиями: страницы «калорийность X».
import raw from './foods.json';
export type Portion = { ru: string; g: number; est?: boolean };
export type Food = {
  slug: string; name_ru: string; name_uz: string | null; group: string; state?: string | null;
  kcal: number; p: number; f: number; c: number; fiber?: number | null; sugar?: number | null;
  portions: Portion[]; usda_id: number; usda_name: string; aliases?: string[]; analog?: boolean; note?: string | null;
};
export const foods = (raw as Food[]).filter((x) => x.slug && x.kcal >= 0).sort((a, b) => a.name_ru.localeCompare(b.name_ru, 'ru'));
export const foodGroups = [...new Set(foods.map((x) => x.group))];
export const r1 = (n: number) => Math.round(n * 10) / 10;
export const kcalPortion = (x: Food, g: number) => Math.round((x.kcal * g) / 100);
export const proteinPer100kcal = (x: Food) => (x.kcal > 0 ? r1((x.p / x.kcal) * 100) : 0);
/** Родительный падеж для заголовков: «Калорийность хурмы» — простое правило, где не уверены, оставляем «Калорийность: Хурма». */
export const usdaUrl = (id: number) => `https://fdc.nal.usda.gov/food-details/${id}/nutrients`;
