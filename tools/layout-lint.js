// Проверка вёрстки прямо в браузере: вставить на страницу и вызвать. Ищет то, что глаз видит как «криво»:
// 1) обрезанное содержимое (кольца, тени, текст срезаны краем блока), 2) налезающий друг на друга текст,
// 3) горизонтальную прокрутку всей страницы, 4) слишком мелкие кнопки для пальца, 5) текст, вылезающий из своей плашки.
// Запуск: (() => { ...этот файл... ; return layoutLint(); })()
function layoutLint() {
  const out = [];
  const vis = (el) => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !el.closest('[hidden]') && !el.closest('details:not([open]) > :not(summary)'); }; // свёрнутый ответ FAQ не виден
  const name = (el) => el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '') + (el.textContent ? ` «${el.textContent.trim().slice(0, 30)}»` : '');
  const all = [...document.querySelectorAll('body *')].filter(vis);
  // 1. обрезка: блок с прокруткой/обрезкой, у которого содержимое выше или шире, чем он сам (кроме намеренной прокрутки вбок)
  for (const el of all) {
    const s = getComputedStyle(el);
    if (s.overflowX === 'visible' && s.overflowY === 'visible') continue;
    if (el.closest('svg,[data-lint-ok],.sr-only') || s.webkitLineClamp !== 'none') continue;
    const tall = el.scrollHeight - el.clientHeight, wide = el.scrollWidth - el.clientWidth;
    const scrollsX = /auto|scroll/.test(s.overflowX), scrollsY = /auto|scroll/.test(s.overflowY);
    if (tall > 2 && !scrollsY) out.push(['обрезано по высоте', name(el), `+${tall}px`]);
    if (wide > 2 && !scrollsX && s.textOverflow !== 'ellipsis') out.push(['обрезано по ширине', name(el), `+${wide}px`]);
    // у горизонтальной ленты срезаются тени/кольца детей сверху и снизу
    if (scrollsX) for (const c of el.children) {
      const cr = c.getBoundingClientRect(), er = el.getBoundingClientRect(); const cs = getComputedStyle(c);
      const shadow = cs.boxShadow !== 'none' ? Math.max(...(cs.boxShadow.match(/(-?\d+)px/g) || ['0']).map((v) => Math.abs(parseFloat(v)))) : 0;
      if (cr.top - shadow < er.top - 0.5 || cr.bottom + shadow > er.bottom + 0.5) out.push(['тень/край срезан лентой', name(c), `тень ${shadow}px`]);
    }
  }
  // 2. налезающий текст: листья с собственным текстом, пересечение прямоугольников
  const leaves = all.filter((el) => [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()) && getComputedStyle(el).position !== 'absolute');
  // видимая часть: обрезаем прямоугольник рамками прокручиваемых/обрезающих родителей (карточки за краем ленты не считаются)
  const clipTo = (el, r) => { let x = { left: r.left, right: r.right, top: r.top, bottom: r.bottom }; for (let a = el.parentElement; a; a = a.parentElement) { const s = getComputedStyle(a); if (s.overflowX !== 'visible' || s.overflowY !== 'visible') { const b = a.getBoundingClientRect(); x = { left: Math.max(x.left, b.left), right: Math.min(x.right, b.right), top: Math.max(x.top, b.top), bottom: Math.min(x.bottom, b.bottom) }; } } return x; };
  const rects = leaves.map((el) => [el, [...el.getClientRects()].map((r) => clipTo(el, r)).filter((r) => r.right - r.left > 0 && r.bottom - r.top > 0)]);
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) {
    const [a, la] = rects[i], [b, lb] = rects[j];
    if (a.contains(b) || b.contains(a)) continue;
    let hit = null;   // сравниваем по строкам: у строчного текста прямоугольник на каждую строку свой
    for (const ra of la) for (const rb of lb) { const w = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left), h = Math.min(ra.bottom, rb.bottom) - Math.max(ra.top, rb.top); if (w > 3 && h > 3) hit = `${Math.round(w)}×${Math.round(h)}`; }
    if (hit) out.push(['текст налезает', name(a) + ' ↔ ' + name(b), hit]);
  }
  // 3. вся страница шире экрана
  if (document.documentElement.scrollWidth > innerWidth + 1) out.push(['страница шире экрана', '', `${document.documentElement.scrollWidth - innerWidth}px`]);
  // 4. мелкие цели для пальца (только на узком экране)
  if (innerWidth < 600) for (const el of all.filter((e) => e.matches('a,button'))) {
    const r = el.getBoundingClientRect(); if (r.height < 32 && !el.closest('p,li,td,th,dd,figcaption,.crumbs,.note,.ev-place,.md-ev,[data-lint-ok]')) out.push(['мелкая кнопка', name(el), `${Math.round(r.width)}×${Math.round(r.height)}`]);
  }
  // 5. текст вылезает из плашки (nowrap)
  for (const el of all) { const s = getComputedStyle(el); if (s.whiteSpace === 'nowrap' && s.overflowX === 'visible' && el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && s.display !== 'inline') out.push(['текст шире плашки', name(el), `+${el.scrollWidth - el.clientWidth}px`]); }
  const uniq = [...new Map(out.map((o) => [o.join('|'), o])).values()];
  return { width: innerWidth, problems: uniq.length, list: uniq.slice(0, 40) };
}
