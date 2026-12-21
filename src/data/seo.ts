// 20.12.2026 SEO-завод: какие карточки отдавать в поиск. Те же правила — в astro.config.mjs (sitemap).
// Короткая карточка без часов и цен тянет вниз весь сайт, поэтому в индексе только карточки со своими данными
// и те, что Google уже показывает людям (src/data/seo-keep.json, обновляет hq/seo_engine.py).
import keep from './seo-keep.json';
import type { Gym } from './index';
import type { Place } from './places';

const KEEP = new Set<string>((keep as { paths: string[] }).paths);
const kept = (sec: string, slug: string) => KEEP.has(`/ru/${sec}/${slug}/`) || KEEP.has(`/uz/${sec}/${slug}/`);

export const gymIndexable = (g: Gym) => !g.demo && !g.duplicateOf && ((g.hours?.length ?? 0) > 0 || (g.prices?.length ?? 0) > 0 || kept('zal', g.slug));

const placeFields = (p: Place) => [p.address, p.phone, p.website, p.opening_hours, p.instagram, p.telegram].filter(Boolean).length;
export const placeIndexable = (p: Place) => placeFields(p) >= 2 || (placeFields(p) >= 1 && kept('mesto', p.slug));
