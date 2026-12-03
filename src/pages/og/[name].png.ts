import type { APIRoute } from 'astro';
import { ogPng, tilePng } from '../../og';
import { articles, rubricName, rubricColor, type Article } from '../../articles';

export async function getStaticPaths() {
  const all = await articles();
  return [
    { params: { name: 'default' }, props: { title: 'Калории, залы и журнал о здоровье Ташкента', label: 'Еда · тренировки · залы', color: '#1f6b4a' } },
    ...all.flatMap((a: Article) => {
      const base = { title: a.data.title, label: rubricName[a.data.lang][a.data.rubric], kicker: a.data.kicker, color: rubricColor[a.data.rubric], photo: a.data.photo?.src };
      return [
        { params: { name: `${a.data.lang}-${a.data.slug}` }, props: base },
        { params: { name: `tile-${a.data.lang}-${a.data.slug}` }, props: { ...base, tile: true } },
      ];
    }),
  ];
}

export const GET: APIRoute = async ({ props }) => {
  const p = props as { title: string; label: string; kicker?: string; color: string; tile?: boolean; photo?: string };
  const png = p.tile ? await tilePng(p) : await ogPng(p);
  return new Response(png, { headers: { 'Content-Type': 'image/png' } });
};
