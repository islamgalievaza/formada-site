// Вставляет приглашение в бота перед вторым подзаголовком длинной статьи (3+ подзаголовка h2).
// Ссылка несёт метку статьи: t.me/Formada_app?start=f_mid_<slug>.
const TEXT = {
  ru: { p: 'Считать калории вручную надоедает за неделю. Тренер Formada считает по фото тарелки и напоминает, когда ты пропал.', b: 'Попробовать в Telegram' },
  uz: { p: 'Kaloriyani qoʻlda hisoblash bir haftada joningizga tegadi. Formada murabbiyi likopcha suratidan hisoblaydi va yoʻqolib qolsangiz eslatadi.', b: 'Telegramda sinab koʻrish' },
};
const BOT_ON = false; // 03.12.2026: тренер в Telegram пока скрыт с сайта
export default function rehypeMidCta() {
  if (!BOT_ON) return () => {};
  return (tree, file) => {
    const path = String(file?.path ?? file?.history?.[0] ?? '');
    const m = path.match(/articles\/(ru|uz)\/([a-z0-9-]+)\.md$/);
    if (!m) return;
    const [, lang, slug] = m;
    const h2 = tree.children.map((n, i) => (n.type === 'element' && n.tagName === 'h2' ? i : -1)).filter((i) => i >= 0);
    if (h2.length < 3) return;
    const t = TEXT[lang];
    const tag = ('f_mid_' + slug).replace(/[^A-Za-z0-9_-]/g, '_').slice(0, 64);
    const node = {
      type: 'element', tagName: 'aside', properties: { className: ['cta', 'cta-mid'] },
      children: [
        { type: 'element', tagName: 'p', properties: {}, children: [{ type: 'text', value: t.p }] },
        { type: 'element', tagName: 'a', properties: { className: ['btn'], href: `https://t.me/Formada_app?start=${tag}`, rel: 'noopener' }, children: [{ type: 'text', value: t.b }] },
      ],
    };
    tree.children.splice(h2[1], 0, node);
  };
}
