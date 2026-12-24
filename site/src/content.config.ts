import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const gate = z.enum(['pending', 'pass', 'fail']);

const page = z.object({
  title: z.string().max(70),
  slug: z.string().regex(/^[a-z0-9-]+$/),
  type: z.enum(['decision', 'drill', 'reference']),
  area: z.string(),
  summary: z.string().max(260),
  minutes: z.number().int().positive(),
  status: z.enum(['draft', 'in-review', 'approved', 'published']),
  fact_check: gate,
  comprehension: gate,
  last_reviewed: z.coerce.date(),
});

export const collections = {
  decisions: defineCollection({
    loader: glob({ pattern: '*.md', base: '../content/decisions' }),
    schema: page,
  }),
  drills: defineCollection({
    loader: glob({ pattern: '*.md', base: '../content/drills' }),
    schema: page,
  }),
};
