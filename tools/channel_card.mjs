// v2.0 (08.12.2026): карточка канала / Instagram / обложка Reels — по дизайн-системе Formada v2.0.
// Сами шаблоны живут в «Портал/Дизайн/Дизайн-система/tools/render.mjs»; здесь — прежние флаги, чтобы облачные задачи
// и скрипты (channel_post.py, match_live.py, cup_live.py, meta_publish.py) работали без правок.
// Прежний вид v1.0 — «Дизайн-система/Версии/v1.0/channel_card.mjs».
//   node tools/channel_card.mjs <фото.jpg|-> <выход.png> [--title "…"] [--kicker "Слух"] [--sub "…"] [--badge "7 : 4"]
//        [--credit "Фото: …"] [--reel] [--square] [--focus top|center|bottom] [--layout …(не используется с v2.0)]
// Что выходит:
//   --reel                    → reelCover 1080×1920 (дуотон, заголовок по центру, лого вверху)
//   --square                  → igpost 1080×1350
//   фото + --title            → news 1280×720 (фото в едином тоне, курсивный заголовок, рубрика с пиктограммой, эфирная строка = --sub)
//   фото + --badge без title  → score 1280×720 (дуотон справа, огромная цифра)
//   «-» + --badge из цифр     → score без фото (фирменный фон, огромный счёт, --sub под ним)
//   «-» + текст в --badge     → news без фото (заголовок = badge)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const PORTAL = [path.resolve(SITE, '..'), '/home/user/formada-portal'].find((p) => fs.existsSync(path.join(p, 'Дизайн/Дизайн-система/tools/render.mjs')));
if (!PORTAL) { console.error('нет Дизайн-система/tools/render.mjs'); process.exit(1); }
const { render } = await import(pathToFileURL(path.join(PORTAL, 'Дизайн/Дизайн-система/tools/render.mjs')).href);

const [photo, out, ...rest] = process.argv.slice(2);
const arg = (k) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : undefined; };
const title = arg('--title'), kicker = arg('--kicker'), sub = arg('--sub'), badge = arg('--badge'), credit = arg('--credit');
const focus = { top: 'center 20%', center: 'center', bottom: 'center 80%' }[arg('--focus') || 'top'] || 'center 20%';
const pic = photo && photo !== '-' ? path.resolve(photo) : undefined;
const numeric = (s) => /^[\d\s:.,·—–-]+$/.test(s || '');

let type, d;
if (rest.includes('--reel')) {
  type = 'reelCover'; d = { photo: pic, kicker, title: title || sub || '', sub: title ? sub : undefined, credit, focus, big: numeric(badge) ? badge : undefined };
} else if (rest.includes('--square')) {
  type = 'igpost'; d = { photo: pic, kicker, title: title || badge || '', sub, credit, focus };
} else if (title || (badge && !numeric(badge))) {
  type = 'news'; d = { photo: pic, kicker, title: title || badge, sub, credit, focus };
} else if (badge) {
  type = 'score'; d = { photo: pic, kicker, score: badge, sub, credit, focus };
} else {
  type = 'news'; d = { photo: pic, kicker, title: sub || '', credit, focus };
}
if (type === 'reelCover' && !pic) { console.error('обложке Reels нужно фото'); process.exit(1); }
// 10.12 (Азамат): пост без фото не выходит — карточка «текст на зелёном» только с явным --no-photo-ok (табло счёта можно без фото)
if (type === 'news' && !pic && !rest.includes('--no-photo-ok')) { console.error('нет фото: найди фото (Commons, og:image источника, кадр официального видео) — см. cloud/tasks/00 Общее, раздел Telegram'); process.exit(2); }
fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
await render(type, d, path.resolve(out));
console.log('ok', out, type);
