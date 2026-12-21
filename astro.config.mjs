import { fileURLToPath } from 'node:url';
// Formada: статический сайт. Каждая страница собирается в готовый HTML.
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import rehypeMidCta from './src/plugins/rehype-mid-cta.mjs';

const read = (f) => JSON.parse(fs.readFileSync(new URL(`./src/data/${f}`, import.meta.url), 'utf8'));
const gyms = read('gyms.json').filter((g) => !g.demo && !g.duplicateOf);
const dupGyms = new Set(read('gyms.json').filter((g) => g.duplicateOf).map((g) => g.slug));
// 20.12 SEO-завод: те же правила, что src/data/seo.ts — в поиск только карточки со своими данными или те, что Google уже показывает
const seoKeep = new Set(read('seo-keep.json').paths);
const kept = (sec, slug) => seoKeep.has(`/ru/${sec}/${slug}/`) || seoKeep.has(`/uz/${sec}/${slug}/`);
const thinGym = new Set(gyms.filter((g) => !(g.hours?.length || g.prices?.length || kept('zal', g.slug))).map((g) => g.slug));
const districts = read('districts.json');
export const MIN_GYMS = 3; // страница района индексируется, только если в ней 3+ зала
// Те же правила, что на странице района (zallar/[district].astro): проверенные залы + места из OSM этого района
const DISTRICT_CATS = ['gym', 'pool', 'martial', 'yoga', 'dance', 'tennis', 'football', 'kids', 'other_sport'];
const placesAll = read('places.json');
const districtSlugs = new Set(districts.map((d) => d.slug));
const liveDistricts = new Set(
  districts.filter((d) => gyms.filter((g) => g.district === d.slug).length + placesAll.filter((p) => p.city === 'tashkent' && p.district === d.slug && DISTRICT_CATS.includes(p.category)).length >= MIN_GYMS).map((d) => d.slug)
);

// Опубликованные статьи: язык → рубрика → число. Пустые разделы не идут в sitemap.
const RUB = { novosti: 'news', sport: 'sport', 'menyu-nedeli': 'menu', 'kak-eto-ustroeno': 'engineer', istorii: 'story', zamery: 'compare', gidy: 'guide', mnenie: 'opinion', razbory: 'razbor' };
const pub = { ru: {}, uz: {} };
for (const l of ['ru', 'uz']) {
  const dir = new URL(`./src/content/articles/${l}/`, import.meta.url);
  if (!fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.md'))) {
    const fm = fs.readFileSync(new URL(f, dir), 'utf8');
    if (/^draft:\s*true/m.test(fm)) continue;
    const r = (fm.match(/^rubric:\s*(\w+)/m) || [])[1];
    pub[l][r] = (pub[l][r] || 0) + 1;
  }
}
// События: прошедшие не отдаём в sitemap (страница остаётся с noindex)
const todayTash = new Date(Date.now() + 5 * 3600e3).toISOString().slice(0, 10);
const pastEvents = new Set(read('events.json').filter((e) => !e.repeat && (e.end_date ?? e.date) < todayTash).map((e) => e.id));
// Каталог спорта (OSM): в sitemap только страницы с данными
const placesRaw = read('places.json');
// 17.12: армрестлинг переехал из /silovye/ в /armrestling/ — старые адреса только переадресуют, в sitemap не идут
const strengthD = read('strength.json');
const armMoved = new Set([...strengthD.events.filter((e) => e.sport === 'armwrestling').map((e) => 'turnir/' + e.id), ...strengthD.athletes.filter((a) => a.sport === 'armwrestling').map((a) => 'atlet/' + a.slug), 'armrestling']);
const pf = (p) => [p.address, p.phone, p.website, p.opening_hours, p.instagram, p.telegram].filter(Boolean).length;
const richPlace = new Set(placesRaw.filter((p) => pf(p) >= 2 || (pf(p) >= 1 && kept('mesto', p.slug))).map((p) => p.slug));
const cityCount = {}; const cityCat = {};
for (const p of placesRaw) { cityCount[p.city] = (cityCount[p.city] || 0) + 1; const k = p.city + '|' + p.category; cityCat[k] = (cityCat[k] || 0) + 1; }
// Даты статей для <lastmod>: Google по ним решает, что перепроверить первым
const artMod = {};
for (const l of ['ru', 'uz']) {
  const dir = new URL(`./src/content/articles/${l}/`, import.meta.url);
  if (!fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.md'))) {
    const fm = fs.readFileSync(new URL(f, dir), 'utf8');
    if (/^draft:\s*true/m.test(fm)) continue;
    const slug = (fm.match(/^slug:\s*([a-z0-9-]+)/m) || [])[1];
    const d = (fm.match(/^updated:\s*["']?([0-9T:.+\-Z ]+)/m) || fm.match(/^date:\s*["']?([0-9T:.+\-Z ]+)/m) || [])[1];
    if (slug && d && !isNaN(new Date(d.trim()))) artMod[`/${l}/zhurnal/${slug}/`] = new Date(d.trim()).toISOString();
  }
}
const newest = Object.values(artMod).sort().pop() || new Date().toISOString();
// <lastmod> для страниц из данных (калории, калькуляторы, упражнения, спорт): дата последнего коммита их исходников.
// Нет git или файл ещё не закоммичен — дата сборки (новая страница и правда свежая).
const gitDate = (...paths) => {
  try {
    const out = execFileSync('git', ['log', '-1', '--format=%cI', '--', ...paths], { cwd: fileURLToPath(new URL('.', import.meta.url)), encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
    return out ? new Date(out).toISOString() : new Date().toISOString();
  } catch { return undefined; }
};
const DATA_MOD = [
  [/\/kaloriya\/rashod\//, gitDate('src/data/activities.ts', 'src/pages/[lang]/kaloriya/rashod')],
  [/\/kaloriya\/kafe\//, gitDate('src/data/cafes.json', 'src/data/cafes-uz.json', 'src/pages/ru/kaloriya/kafe', 'src/pages/uz/kaloriya/kafe')],
  [/\/kaloriya\/produkt/, gitDate('src/data/foods.json', 'src/pages/ru/kaloriya/produkt', 'src/pages/uz/kaloriya/produkt', 'src/pages/ru/kaloriya/produkty', 'src/pages/uz/kaloriya/produkty')],
  [/\/kaloriya\//, gitDate('src/data/dishes.json', 'src/pages/[lang]/kaloriya/[slug].astro', 'src/pages/[lang]/kaloriya/index.astro')],
  [/\/kalkulyator\//, gitDate('src/calcs.ts', 'src/pages/[lang]/kalkulyator')],
  [/\/(uprazhnenie|uprazhneniya)\//, gitDate('src/data/exercises', 'src/exercises.ts', 'src/pages/[lang]/uprazhnenie', 'src/pages/[lang]/uprazhneniya')],
  [/\/(sport|mesto)\//, gitDate('src/data/places.json', 'src/pages/ru/sport', 'src/pages/uz/sport', 'src/pages/ru/mesto', 'src/pages/uz/mesto')],
  [/\/(zal|zallar)\//, gitDate('src/data/gyms.json', 'src/data/places.json', 'src/pages/[lang]/zal', 'src/pages/[lang]/zallar')],
  [/\/lyudi\//, gitDate('src/pages/ru/lyudi', 'src/pages/uz/lyudi', 'src/data/people-uz.json')],
  [/\/afisha\/[^/]+\/$/, gitDate('src/data/events.json', 'src/data/events-uz.json')],
];
const PAGES_MOD = gitDate('src/pages', 'src/layouts');
// Разделы, которые меняются с каждой новой статьёй
const FRESH = /^\/(ru|uz)\/(zhurnal\/|rubrika\/[^/]+\/|afisha\/)?$/;
const pubCount = (l) => Object.values(pub[l]).reduce((a, b) => a + b, 0);

// Поиск по сайту: после сборки собираем из готовых страниц маленький индекс /ru/search.json и /uz/search.json
// 20.12: страницы с noindex (собираются по готовому HTML ниже) в sitemap не попадают — одно правило для всех разделов
const noindexPaths = new Set();
const searchIndex = {
  name: 'formada-search-index',
  hooks: {
    'astro:build:done': ({ dir }) => {
      const root = fileURLToPath(dir).replace(/\/?$/, '/');
      const dec = (x) => x.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ');
      const out = { ru: [], uz: [] };
      const walk = (d) => { for (const f of fs.readdirSync(d, { withFileTypes: true })) { const p = d + f.name; if (f.isDirectory()) walk(p + '/'); else if (f.name === 'index.html') add(p); } };
      const add = (p) => {
        const u = p.slice(root.length - 1).replace(/index\.html$/, '');
        const m = u.match(/^\/(ru|uz)\//); if (!m || /\/(poisk|404|izbrannoe|trenirovka)\//.test(u)) return;
        const h = fs.readFileSync(p, 'utf8');
        if (/<meta name="robots" content="noindex/.test(h)) { noindexPaths.add(u); return; }
        const t = dec(((h.match(/<h1[^>]*>([\s\S]*?)<\/h1>/) || [])[1] || (h.match(/<title>([^<]*)/) || [])[1] || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim());
        const d = dec((h.match(/<meta name="description" content="([^"]*)"/) || [])[1] || '').slice(0, 110);
        if (t) out[m[1]].push([t, u, d]);
      };
      walk(root);
      for (const l of ['ru', 'uz']) fs.writeFileSync(root + l + '/search.json', JSON.stringify(out[l]));
    },
  },
};

export default defineConfig({
  site: 'https://formada.uz',
  trailingSlash: 'always',
  build: { inlineStylesheets: 'always' },
  markdown: { rehypePlugins: [rehypeMidCta] },
  integrations: [
    searchIndex,
    sitemap({
      i18n: { defaultLocale: 'ru', locales: { ru: 'ru', uz: 'uz-Latn' } },
      // Отдельный файл на раздел — в Search Console видно, какой раздел сколько проиндексирован
      chunks: {
        zhurnal: (i) => (/\/(zhurnal|rubrika)\//.test(i.url) ? i : undefined),
        kaloriya: (i) => (/\/kaloriya\//.test(i.url) ? i : undefined),
        sport: (i) => (/\/(sport|mesto|zal|zallar|afisha|lyudi)\//.test(i.url) ? i : undefined),
        uprazhneniya: (i) => (/\/(uprazhnenie|uprazhneniya)\//.test(i.url) ? i : undefined),
      },
      serialize: (i) => {
        const p = new URL(i.url).pathname;
        if (artMod[p]) i.lastmod = artMod[p];
        else if (FRESH.test(p)) i.lastmod = newest;
        else { const m = DATA_MOD.find(([re]) => re.test(p)); const d = m ? m[1] : PAGES_MOD; if (d) i.lastmod = d; }
        return i;
      },
      filter: (page) => {
        const p = new URL(page).pathname;
        if (noindexPaths.has(p)) return false;
        if (p === '/' || p.includes('/404') || p.includes('/poisk/') || p.includes('/izbrannoe/') || p.includes('/trenirovka/')) return false;
        const sv = p.match(/^\/(?:ru|uz)\/silovye\/(.+)\/$/);
        if (sv && armMoved.has(sv[1])) return false;
        const zg = p.match(/^\/(?:ru|uz)\/zal\/([^/]+)\/$/);
        if (zg && (dupGyms.has(zg[1]) || thinGym.has(zg[1]))) return false;
        const d = p.match(/^\/(ru|uz)\/zallar\/([^/]+)\/$/);
        // 21.12: правило «живой район» только для районов; подборки (zhenskie, basseyn, tseny, города) раньше выпадали из карты
        if (d && districtSlugs.has(d[2])) return liveDistricts.has(d[2]);
        if (/^\/(ru|uz)\/zallar\/$/.test(p)) return liveDistricts.size > 0;
        const pl = p.match(/^\/(?:ru|uz)\/mesto\/([^/]+)\/$/);
        if (pl) return richPlace.has(pl[1]);
        const sc = p.match(/^\/(?:ru|uz)\/sport\/([^/]+)\/([^/]+)\/$/);
        if (sc) return (cityCat[sc[1] + '|' + sc[2]] || 0) >= 2;
        const sci = p.match(/^\/(?:ru|uz)\/sport\/([^/]+)\/$/);
        if (sci) return (cityCount[sci[1]] || 0) >= 3;
        const ev = p.match(/^\/(?:ru|uz)\/afisha\/([^/]+)\/$/);
        if (ev) return !pastEvents.has(ev[1]);
        const j = p.match(/^\/(ru|uz)\/zhurnal\/$/);
        if (j) return pubCount(j[1]) > 0;
        const r = p.match(/^\/(ru|uz)\/rubrika\/([^/]+)\/$/);
        if (r) return (pub[r[1]][RUB[r[2]]] || 0) >= 3;
        return true;
      },
    }),
  ],
});
