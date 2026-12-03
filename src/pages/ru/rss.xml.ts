import rss from '@astrojs/rss';
import type { APIContext } from 'astro';
import { articles, rubricName } from '../../articles';

export async function GET(context: APIContext) {
  const items = await articles('ru');
  return rss({
    title: 'Formada — журнал',
    description: 'Новости, меню недели с ценами и разборы о еде и тренировках в Ташкенте',
    site: context.site!,
    items: items.map((a) => ({
      title: a.data.title,
      description: a.data.description,
      pubDate: a.data.date,
      link: `/ru/zhurnal/${a.data.slug}/`,
      categories: [rubricName.ru[a.data.rubric]],
    })),
    customData: '<language>ru</language>',
  });
}
