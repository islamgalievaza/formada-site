// «Открыто до 23:00» по ташкентскому времени (UTC+5) для любого элемента с data-hours.
type H = [string, string, string];
const D = ['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa'];
const on = (code: string, dow: number) => code.split(',').some((part) => {
  const [a, b] = part.trim().split('-'); const i = D.indexOf(a), j = D.indexOf(b);
  return !b ? i === dow : i <= j ? dow >= i && dow <= j : dow >= i || dow <= j;
});
export function status(raw: string, ru: boolean): { open: boolean; text: string } {
  const all = { open: true, text: ru ? 'Круглосуточно' : 'Kecha-kunduz' };
  if (raw === '24') return all;
  const hs = JSON.parse(raw) as H[];
  const now = new Date(Date.now() + 5 * 3600e3), dow = now.getUTCDay(), hm = now.toISOString().slice(11, 16);
  const till = (t: string) => ({ open: true, text: t === '24:00' || t === '00:00' ? (ru ? 'Открыто до полуночи' : 'Yarim tungacha ochiq') : ru ? `Открыто до ${t}` : `${t} gacha ochiq` });
  // бывает две смены в день и закрытие после полуночи (09:00–02:00)
  const night = hs.find(([c, o, e]) => e < o && on(c, (dow + 6) % 7) && hm < e);
  if (night) return till(night[2]);
  const today = hs.filter(([c]) => on(c, dow)).sort((a, b) => a[1].localeCompare(b[1]));
  if (!today.length) return { open: false, text: ru ? 'Сегодня закрыто' : 'Bugun yopiq' };
  const cur = today.find(([, o, e]) => hm >= o && (hm < e || e < o));
  if (cur) return cur[1] === '00:00' && (cur[2] === '24:00' || cur[2] === '23:59') ? all : till(cur[2]);
  const next = today.find(([, o]) => hm < o);
  return { open: false, text: next ? (ru ? `Откроется в ${next[1]}` : `${next[1]} da ochiladi`) : ru ? 'Сегодня уже закрыто' : 'Bugun yopildi' };
}
export function paintOpen(root: ParentNode = document) {
  root.querySelectorAll<HTMLElement>('.g-open[data-hours]').forEach((el) => {
    const s = status(el.dataset.hours!, !document.documentElement.lang.startsWith('uz'));
    el.textContent = s.text; el.classList.toggle('is-open', s.open); el.hidden = false;
  });
}
