import raw from './cafes.json';
export type CafeDish = { name: string; grams: number; kcal: number; protein: number; fat: number; carbs: number; src: string; source_url: string | null; note: string | null };
export type Chain = { chain: string; slug: string; site: string | null; dishes: CafeDish[] };
export const cafes = raw as { source: string; checked: string; chains: Chain[] };
export const allCafeDishes = cafes.chains.flatMap((c) => c.dishes.map((d) => ({ ...d, chain: c.chain, chainSlug: c.slug })));
