// Каталог «Сборный»: фильтры, порядок, «показать ещё», карта. Карточки уже есть в HTML, скрипт их только прячет и переставляет.
import { status } from './openNow';
const box = document.querySelector<HTMLElement>('.g-cat')!;
const ru = box.dataset.lang === 'ru';
const $ = <T extends HTMLElement>(s: string) => box.querySelector<T>(s)!;
type Item = { el: HTMLElement; i: number; k: string[]; d: string; m: number; w: boolean; q: string; g: [number, number] | null; hours?: string; far: number; t?: string[][] };
const read = (name: string): Item[] => [...box.querySelectorAll<HTMLElement>(`[data-list=${name}]>li`)].map((el, i) => ({
  el, i, k: (el.dataset.k || '').split(' '), d: el.dataset.d!, m: +(el.dataset.m || 0), w: !!el.dataset.w, q: el.dataset.q!,
  g: el.dataset.g ? (el.dataset.g.split(',').map(Number) as [number, number]) : null, hours: el.querySelector<HTMLElement>('.g-open[data-hours]')?.dataset.hours, far: Infinity, t: el.dataset.t?.split('|').map((v) => v.split(':')) }));
const G = { full: read('full'), slim: read('slim') };
type Name = keyof typeof G;
const STEP: Record<Name, number> = { full: +box.dataset.full!, slim: +box.dataset.slim! };
const lim: Record<Name, number> = { ...STEP };
const q = $<HTMLInputElement>('[name=q]'), d = $<HTMLSelectElement>('[name=d]'), b = $<HTMLSelectElement>('[name=b]'), sort = $<HTMLSelectElement>('[name=s]');
const o = $<HTMLInputElement>('[name=o]'), near = $<HTMLInputElement>('[name=n]'), w = $<HTMLInputElement>('[name=w]');
const kinds = [...box.querySelectorAll<HTMLButtonElement>('button[data-kind]')];
const count = $('.gc-count'), none = $('.gc-none'), slimH = $('.gc-slimh');
const START = box.dataset.start ?? 'gym'; // в разделе «Спорт» вид спорта задан страницей, плитки там — ссылки
let kind = START, msg = '', focus: Item | null = null, shown: Item[] = [];

const norm = (x: string) => x.toLowerCase().replace(/ё/g, 'е').replace(/[ʻʼ’'`«»"]/g, '').trim();
const places = (n: number) => (ru ? `${n} ${n % 10 === 1 && n % 100 !== 11 ? 'место' : [2, 3, 4].includes(n % 10) && ![12, 13, 14].includes(n % 100) ? 'места' : 'мест'}` : `${n} ta joy`);

function apply(keepLimit = false) {
  if (!keepLimit) { Object.assign(lim, STEP); focus = null; }
  const words = norm(q.value).split(/\s+/).filter(Boolean), max = +b.value;
  // поиск по названию идёт по всем видам спорта: человек не обязан знать, в каком разделе зал
  const ok = (x: Item) => (words.length ? words.every((v) => x.q.includes(v)) : !kinds.length || kind === 'all' || x.k.includes(kind))
    && (!d.value || x.d === d.value) && (!max || (x.m > 0 && x.m <= max)) && (!w.checked || x.w) && (!o.checked || (!!x.hours && status(x.hours, ru).open));
  const order = near.checked ? (x: Item, y: Item) => x.far - y.far : sort.value === 'price' ? (x: Item, y: Item) => (x.m || 9e12) - (y.m || 9e12) || x.i - y.i : (x: Item, y: Item) => x.i - y.i;
  shown = []; const n: Record<Name, number> = { full: 0, slim: 0 };
  for (const name of ['full', 'slim'] as Name[]) {
    const hit = G[name].filter(ok).sort(order); n[name] = hit.length; shown.push(...hit);
    const vis = new Set(hit.slice(0, lim[name]));
    G[name].forEach((x) => { x.el.hidden = !vis.has(x); });
    $(`[data-list=${name}]`).append(...hit.map((x) => x.el));
    $(`[data-more=${name}]`).hidden = hit.length <= lim[name];
  }
  // в разделе «Бассейн» первым в карточке стоит бассейн, даже если у клуба десять направлений
  for (const x of G.full) if (x.t) x.el.querySelector('.g-meta')!.textContent = [...x.t].sort((a, c) => +(c[1] === kind) - +(a[1] === kind)).slice(0, 3).map((v) => v[0]).join(' · ');
  kinds.forEach((x) => x.setAttribute('aria-pressed', String(!words.length && x.dataset.kind === kind)));
  [d, b].forEach((x) => x.classList.toggle('on', !!x.value));
  slimH.hidden = !n.slim || (!n.full && 'quiet' in box.dataset);
  slimH.textContent = ru ? `${n.full ? 'Ещё ' : ''}${places(n.slim)}, цены уточняем` : `${n.full ? 'Yana ' : ''}${places(n.slim)}, narxini aniqlayapmiz`;
  none.hidden = n.full + n.slim > 0;
  count.textContent = msg || places(n.full + n.slim) + (words.length && kinds.length ? (ru ? ' во всех видах спорта' : ', barcha sport turlari boʻyicha') : '');
  const p = new URLSearchParams();
  if (kind !== START) p.set('k', kind); if (q.value.trim()) p.set('q', q.value.trim()); if (d.value) p.set('d', d.value); if (b.value) p.set('b', b.value);
  if (o.checked) p.set('o', '1'); if (w.checked) p.set('w', '1'); if (sort.value) p.set('s', sort.value);
  history.replaceState(history.state, '', location.pathname + (p.size ? `?${p}` : '') + location.hash);
  mapSoon();
}

// ── Яндекс Карты ──
const MAX = 60;
const map = $('.gc-map'), frame = $('.gc-frame'), cap = $('.gc-cap span'), back = $('.gc-back'), fab = $('.gc-fab');
const desk = matchMedia('(min-width:900px)');
let seen = false, last = '', timer = 0;
new IntersectionObserver((e) => { if (e.some((x) => x.isIntersecting)) { seen = true; mapSoon(); } }, { rootMargin: '200px' }).observe(map);
function mapSoon() { clearTimeout(timer); timer = window.setTimeout(paint, 350); }
function paint() {
  shown.forEach((x) => x.el.classList.toggle('on', x === focus));
  const pts = shown.filter((x) => x.g), use = focus ? [focus] : pts.slice(0, MAX);
  back.hidden = !focus;
  cap.textContent = focus ? focus.el.querySelector('.g-name')!.textContent : pts.length > MAX ? (ru ? `Первые ${MAX} мест из списка` : `Roʻyxatdagi birinchi ${MAX} ta joy`) : places(pts.length);
  if (!seen || !(desk.matches || map.classList.contains('open'))) return;
  const pt = use.map((x) => `${x.g![1]},${x.g![0]},pm2dgm`).join('~');
  const url = `https://yandex.uz/map-widget/v1/?lang=${ru ? 'ru_RU' : 'uz_UZ'}` + (!use.length ? `&ll=${box.dataset.ll ?? '69.2797,41.3111'}&z=11` : use.length === 1 ? `&ll=${use[0].g![1]},${use[0].g![0]}&z=16&pt=${pt}` : `&pt=${pt}`);
  if (url === last) return; last = url;
  // новый iframe, а не смена src: иначе кнопка «Назад» листает карту, а не страницы
  const f = document.createElement('iframe'); f.src = url; f.title = frame.dataset.title!; f.allowFullscreen = true; frame.replaceChildren(f);
}
function openMap(on: boolean) {
  map.classList.toggle('open', on); document.body.classList.toggle('gc-lock', on); fab.setAttribute('aria-expanded', String(on));
  fab.querySelector('span')!.textContent = fab.dataset.l!.split('|')[on ? 1 : 0];
  if (on) { seen = true; paint(); }
}
fab.addEventListener('click', () => { const on = !map.classList.contains('open'); if (!on) focus = null; openMap(on); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && map.classList.contains('open')) { focus = null; openMap(false); fab.focus(); } });
desk.addEventListener('change', () => { openMap(false); mapSoon(); });
back.addEventListener('click', () => { focus = null; paint(); });

// ── события ──
function locate() {
  const off = (t: string) => { near.checked = false; msg = t; apply(); msg = ''; };
  if (!navigator.geolocation) return off(ru ? 'Браузер не умеет определять место.' : 'Brauzer joylashuvni aniqlay olmaydi.');
  count.textContent = ru ? 'Определяем, где вы…' : 'Joylashuvingiz aniqlanmoqda…';
  navigator.geolocation.getCurrentPosition(({ coords: { latitude: la, longitude: lo } }) => {
    const R = Math.PI / 180;
    for (const x of [...G.full, ...G.slim]) {
      if (!x.g) continue;
      const h = Math.sin(((x.g[0] - la) * R) / 2) ** 2 + Math.cos(la * R) * Math.cos(x.g[0] * R) * Math.sin(((x.g[1] - lo) * R) / 2) ** 2;
      x.far = 12742 * Math.asin(Math.sqrt(h));
      const t = x.el.querySelector<HTMLElement>('.g-far')!; t.hidden = false;
      t.textContent = x.far < 1 ? `${Math.round(x.far * 100) * 10} ${ru ? 'м' : 'm'}` : `${x.far.toFixed(1).replace('.', ',')} ${ru ? 'км' : 'km'}`;
    }
    apply();
  }, () => off(ru ? 'Не получилось: разрешите доступ к местоположению в браузере.' : 'Boʻlmadi: brauzerda joylashuvga ruxsat bering.'), { timeout: 10000, maximumAge: 600000 });
}
box.addEventListener('click', (e) => {
  const t = (e.target as HTMLElement).closest<HTMLElement>('button'); if (!t) return;
  if (t.dataset.kind) { kind = t.dataset.kind; q.value = ''; apply(); }
  else if (t.dataset.more) {
    const name = t.dataset.more as Name, list = $(`[data-list=${name}]`), from = lim[name];
    lim[name] += name === 'full' ? 12 : 24; apply(true);
    list.children[from]?.querySelector<HTMLElement>('a')?.focus({ preventScroll: true });
  } else if (t.classList.contains('gc-pin')) { focus = [...G.full, ...G.slim].find((x) => x.el === t.parentElement) ?? null; if (desk.matches) paint(); else openMap(true); }
  else if (t.classList.contains('gc-reset')) { q.value = d.value = b.value = ''; o.checked = w.checked = near.checked = false; apply(); }
});
[d, b, o, w].forEach((x) => x.addEventListener('change', () => apply()));
sort.addEventListener('change', () => { near.checked = false; apply(); });
near.addEventListener('change', () => (near.checked ? locate() : apply()));
let typing = 0; q.addEventListener('input', () => { clearTimeout(typing); typing = window.setTimeout(apply, 150); });

const p = new URLSearchParams(location.search);
if (kinds.some((x) => x.dataset.kind === p.get('k'))) kind = p.get('k')!;
q.value = p.get('q') ?? ''; d.value = p.get('d') ?? ''; b.value = p.get('b') ?? ''; sort.value = p.get('s') ?? '';
for (const s of [d, b, sort]) if (s.selectedIndex < 0) s.value = '';
o.checked = p.has('o'); w.checked = p.has('w'); near.checked = false;
apply();
// на телефоне плитки — лента: выбранный вид спорта сразу на виду
const cur = box.querySelector<HTMLElement>('.gc-kind[aria-current],.gc-kind[aria-pressed=true]');
if (cur && cur.parentElement!.scrollWidth > cur.parentElement!.clientWidth) cur.parentElement!.scrollLeft = cur.offsetLeft - cur.parentElement!.offsetLeft - 16;
