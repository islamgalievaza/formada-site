// Календарь спорта Узбекистана 2027 — подписка для Google/Apple-календаря: https://formada.uz/kalendar-2027.ics
// Данные — src/data/calendar-2027.json. Обновили файл → после выкладки календари подписчиков подтянут изменения сами.
import type { APIRoute } from 'astro';
import cal from '../data/calendar-2027.json';

const ymd = (iso: string) => iso.replace(/-/g, '');
const addDay = (iso: string, n: number) => new Date(Date.parse(iso + 'T00:00:00Z') + n * 864e5).toISOString().slice(0, 10);
const esc = (x: string) => x.replace(/\\/g, '\\\\').replace(/[,;]/g, (c) => '\\' + c).replace(/\n/g, '\\n');
// строки длиннее 75 байт переносятся (RFC 5545), режем по символам, не ломая кириллицу
const fold = (line: string) => {
  const out: string[] = []; let cur = ''; let bytes = 0;
  for (const ch of line) {
    const b = Buffer.byteLength(ch);
    if (bytes + b > (out.length ? 74 : 75)) { out.push(cur); cur = ''; bytes = 0; }
    cur += ch; bytes += b;
  }
  out.push(cur);
  return out.join('\r\n ');
};

export const GET: APIRoute = () => {
  const stamp = '20261218T000000Z';
  const L: string[] = [
    'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Formada//Kalendar 2027//RU', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
    'X-WR-CALNAME:Спорт Узбекистана 2027 · Formada', 'X-WR-TIMEZONE:Asia/Tashkent',
    'X-WR-CALDESC:Главные старты года для болельщиков Узбекистана. Обновляем по мере новостей: formada.uz/ru/kalendar-2027/',
    'REFRESH-INTERVAL;VALUE=DURATION:P1D', 'X-PUBLISHED-TTL:P1D',
    'BEGIN:VTIMEZONE', 'TZID:Asia/Tashkent', 'BEGIN:STANDARD', 'DTSTART:19700101T000000', 'TZOFFSETFROM:+0500', 'TZOFFSETTO:+0500', 'TZNAME:+05', 'END:STANDARD', 'END:VTIMEZONE',
  ];
  for (const e of cal.events as any[]) {
    const desc = [e.what, e.status === 'tbc' ? 'Даты могут сдвинуться — следим.' : '', 'Подробнее: https://formada.uz/ru/kalendar-2027/', 'Новости: https://t.me/formada_uzb'].filter(Boolean).join('\n');
    const start = e.time ? `DTSTART;TZID=Asia/Tashkent:${ymd(e.start)}T${e.time.replace(':', '')}00` : `DTSTART;VALUE=DATE:${ymd(e.start)}`;
    const end = e.time
      ? `DTEND;TZID=Asia/Tashkent:${ymd(e.start)}T${String(+e.time.slice(0, 2) + 2).padStart(2, '0')}${e.time.slice(3)}00`
      : `DTEND;VALUE=DATE:${ymd(addDay(e.end ?? e.start, 1))}`;
    L.push('BEGIN:VEVENT', `UID:${e.id}-2027@formada.uz`, `DTSTAMP:${stamp}`, start, end,
      `SUMMARY:${esc((e.home ? '🇺🇿 ' : '') + e.title)}`, `LOCATION:${esc(e.place)}`, `DESCRIPTION:${esc(desc)}`,
      `URL:https://formada.uz/ru/kalendar-2027/`, 'TRANSP:TRANSPARENT');
    if (e.time) L.push('BEGIN:VALARM', 'TRIGGER:-PT1H', 'ACTION:DISPLAY', `DESCRIPTION:${esc(e.title)}`, 'END:VALARM');
    L.push('END:VEVENT');
  }
  L.push('END:VCALENDAR');
  return new Response(L.map(fold).join('\r\n') + '\r\n', { headers: { 'Content-Type': 'text/calendar; charset=utf-8' } });
};
