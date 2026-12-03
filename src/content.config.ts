import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

/** Статьи журнала: src/content/articles/<lang>/<slug>.md
 *  draft: true — видно только при разработке, на сайт не попадает, пока Азамат не одобрит. */
const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/articles' }),
  schema: z.object({
    lang: z.enum(['ru', 'uz']),
    slug: z.string().regex(/^[a-z0-9-]+$/),
    title: z.string(),
    description: z.string().max(200),
    rubric: z.enum(['news', 'menu', 'engineer', 'story', 'compare']),
    date: z.coerce.date(),
    updated: z.coerce.date().optional(),
    author: z.string().default('Азамат Исламгалиев'),
    reviewedBy: z.string().optional(),
    sources: z.array(z.object({ title: z.string(), url: z.string().url() })).default([]),
    botTag: z.string().optional(),
    cta: z.string().optional(),
    draft: z.boolean().default(true),
  }),
});

export const collections = { articles };
