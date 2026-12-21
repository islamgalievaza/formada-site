// Перелинковка «люди ↔ статьи» (SEO-завод, 21.12.2026).
// Человек считается героем статьи, если в тексте есть основа его фамилии и (начало имени или фамилия 3+ раз).
// Новые люди в src/data/sport.json и новые статьи связываются сами.
import sport from './data/sport.json';
import peopleUz from './data/people-uz.json';
import type { Article } from './articles';
import type { Lang } from './i18n';

const UZ = peopleUz as Record<string, { name?: string; sport?: string }>;
type P = { slug: string; name: string; photo: { src: string }; sport: string };

const norm = (s: string) => s.replace(/ё/g, 'е').replace(/[ʻʼ'`‘’]/g, '');
function keys(name: string) {
  const parts = norm(name).split(/\s+/).filter(Boolean);
  const last = parts[parts.length - 1] ?? '';
  const first = parts[0] ?? '';
  if (last.length < 4) return null;
  return { stem: last.length >= 6 ? last.slice(0, -1) : last, first: first.slice(0, 4) };
}
// фамилия, которая есть у двух людей (Абдуллаев, Хамдамова), засчитывается только вместе с именем
const STEMS: Record<string, number> = {};
for (const pp of sport.people as unknown as P[]) for (const nm of [pp.name, UZ[pp.slug]?.name]) { const k = nm && keys(nm); if (k) STEMS[k.stem] = (STEMS[k.stem] ?? 0) + 1; }
function mentions(text: string, name: string) {
  const k = keys(name);
  if (!k) return false;
  const t = norm(text);
  const n = t.split(k.stem).length - 1;
  return n > 0 && (t.includes(k.first) || (n >= 3 && (STEMS[k.stem] ?? 0) <= 1));
}
const nameIn = (p: P, lang: Lang) => (lang === 'uz' ? UZ[p.slug]?.name ?? null : p.name);
const textOf = (a: Article) => `${a.data.title} ${a.data.description} ${(a.data.summary ?? []).join(' ')} ${a.body ?? ''}`;

export const people = (lang: Lang) => (sport.people as unknown as P[]).filter((p) => nameIn(p, lang));

/** Люди, о которых статья (до 6). */
export function peopleIn(a: Article, lang: Lang) {
  const text = textOf(a);
  return people(lang).filter((p) => mentions(text, nameIn(p, lang)!)).slice(0, 6).map((p) => ({ ...p, name: nameIn(p, lang)!, sport: lang === 'uz' ? UZ[p.slug]?.sport ?? '' : p.sport }));
}

/** Статьи о человеке, свежие сверху (до n). */
export function articlesAbout(slug: string, lang: Lang, all: Article[], n = 6) {
  const p = people(lang).find((x) => x.slug === slug);
  if (!p) return [];
  const name = nameIn(p, lang)!;
  return all.filter((a) => a.data.lang === lang && !a.data.draft && mentions(textOf(a), name)).sort((x, y) => +y.data.date - +x.data.date).slice(0, n);
}
