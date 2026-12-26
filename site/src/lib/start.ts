import { getCollection, type CollectionEntry } from 'astro:content';
import books from '../../../content/books.json';

export { books };

const showDrafts = process.env.LB_SHOW_DRAFTS === '1';

export interface StartStep {
  n: number;
  title: string;
  slug: string | null;
  part: string;
  partTitle: string;
  page: CollectionEntry<'start'> | null; // null while not written or not shown
}

// Book 0 in order, each entry of the outline joined to its page if one is shown.
export async function startPath(): Promise<StartStep[]> {
  const shown = new Map(
    (await getCollection('start'))
      .filter((p) => p.data.status === 'published' || (showDrafts && p.data.status !== 'draft'))
      .map((p) => [p.data.slug, p]),
  );
  return books.book0.parts.flatMap((part) =>
    part.pages.map((p: { n: number; title: string; slug?: string }) => ({
      n: p.n,
      title: p.title,
      slug: p.slug ?? null,
      part: part.id,
      partTitle: part.title,
      page: (p.slug && shown.get(p.slug)) || null,
    })),
  );
}
