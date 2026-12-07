// Обложки событий афиши: фото по виду спорта (иллюстрации, не с самих событий). Авторы — на /ru/kak-my-rabotaem/#foto-afisha.
import covers from './afisha-covers.json';
export type Cover = { src: string; author: string; license: string; url: string };
const pools = covers as Record<string, Cover[]>;
const hash = (s: string) => [...s].reduce((h, c) => (h * 31 + c.charCodeAt(0)) >>> 0, 7);
/** Одна и та же обложка для события в афише и на его странице. */
export const coverFor = (e: { id: string; type: string }): Cover | null => {
  const p = pools[e.type]; if (!p?.length) return null;
  return p[hash(e.id) % p.length];
};
