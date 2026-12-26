import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const gate = z.enum(['pending', 'pass', 'fail']);

// One collection for every page on the path. The folder a page sits in
// (foundations, blocks, decisions, cases) follows its format.
export const collections = {
  pages: defineCollection({
    loader: glob({ pattern: '{foundations,blocks,decisions,cases}/*.md', base: '../content' }),
    schema: z.object({
      title: z.string().max(70),
      slug: z.string().regex(/^[a-z0-9-]+$/),
      type: z.enum(['foundation', 'building-block', 'decision', 'case-study']),
      stage: z.string(),
      learned: z.array(z.string()).length(3),
      summary: z.string().max(260),
      minutes: z.number().int().positive(),
      status: z.enum(['draft', 'in-review', 'published']),
      fact_check: gate,
      comprehension: gate,
      last_reviewed: z.coerce.date(),
    }),
  }),
  // Book 0. Its outline, written and not, is content/books.json.
  start: defineCollection({
    loader: glob({ pattern: '*.md', base: '../content/start' }),
    schema: z.object({
      title: z.string().max(70),
      slug: z.string().regex(/^[a-z0-9-]+$/),
      type: z.literal('start'),
      stage: z.string(),
      summary: z.string().max(260),
      minutes: z.number().int().positive(),
      status: z.enum(['draft', 'in-review', 'published']),
      fact_check: gate,
      comprehension: gate,
      last_reviewed: z.coerce.date(),
    }),
  }),
};
