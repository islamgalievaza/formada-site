// Новостной sitemap для Google: статьи за последние 2 суток (кроме гидов). Пересобирается при каждой выкладке.
import type { APIRoute } from 'astro';
import { articles } from '../articles';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export const GET: APIRoute = async ({ site }) => {
  const since = Date.now() - 3 * 24 * 3600e3;
  const list = (await articles()).filter((a) => a.data.rubric !== 'guide' && +a.data.date >= since).slice(0, 1000);
  const items = list.map((a) => `<url><loc>${new URL(`/${a.data.lang}/zhurnal/${a.data.slug}/`, site).href}</loc><news:news><news:publication><news:name>Formada</news:name><news:language>${a.data.lang}</news:language></news:publication><news:publication_date>${a.data.date.toISOString()}</news:publication_date><news:title>${esc(a.data.title)}</news:title></news:news></url>`);
  const xml = `<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">${items.join('')}</urlset>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
