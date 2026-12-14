import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

/** Статьи журнала: src/content/articles/<lang>/<slug>.md
 *  draft: true — видно только при разработке, на сайт не попадает, пока Азамат не одобрит. */
const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/articles', generateId: ({ entry, data }) => `${data.lang ?? entry.split('/')[0]}/${data.slug ?? entry}` }),
  schema: z.object({
    lang: z.enum(['ru', 'uz']),
    slug: z.string().regex(/^[a-z0-9-]+$/),
    title: z.string(),
    /** заголовок для поиска (<title>): как люди ищут — имя, событие, что случилось; до 65 знаков. Нет — берётся title */
    seo_title: z.string().max(70).optional(),
    description: z.string().max(200),
    /** 2–4 пункта для блока «Коротко» в начале статьи */
    summary: z.array(z.string()).max(5).optional(),
    /** короткая подпись на обложке: «349 000 сум», «AQI 225» */
    kicker: z.string().max(24).optional(),
    rubric: z.enum(['news', 'sport', 'menu', 'engineer', 'story', 'compare', 'guide', 'opinion', 'razbor']),
    date: z.coerce.date(),
    updated: z.coerce.date().optional(),
    author: z.string().default('Редакция Formada'),
    reviewedBy: z.string().optional(),
    sources: z.array(z.object({ title: z.string(), url: z.string().url() })).default([]),
    /** фото с правом использования: путь, автор, ссылка на оригинал */
    photo: z.object({
      src: z.string(), author: z.string(), url: z.string().url(),
      /** что на фото на самом деле: место, дата, событие */
      caption: z.string().optional(),
      license: z.string().default('Pexels License'),
      licenseUrl: z.string().url().default('https://www.pexels.com/license/'),
      source: z.string().default('Pexels'),
    }).optional(),
    botTag: z.string().optional(),
    cta: z.string().optional(),
    /** плашка-приглашение в Telegram-канал под заголовком (матчи, живой счёт) */
    channelNote: z.string().max(90).optional(),
    draft: z.boolean().default(true),
  }),
});

export const collections = { articles };
