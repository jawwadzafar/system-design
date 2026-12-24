import { getCollection, type CollectionEntry } from 'astro:content';
import map from '../../../content/topic-map.json';

export type Page = CollectionEntry<'decisions'> | CollectionEntry<'drills'>;

// A page is shown only when it is published, which the content check allows
// only with both reviews passing. LB_SHOW_DRAFTS=1 also shows pages still in
// review, for local previews and review screenshots. Never set it in a deploy.
const showDrafts = process.env.LB_SHOW_DRAFTS === '1';

export function visible(p: Page): boolean {
  if (p.data.status === 'published') return true;
  return showDrafts && p.data.status !== 'draft';
}

export async function decisions(): Promise<Page[]> {
  return (await getCollection('decisions')).filter(visible);
}

export async function drills(): Promise<Page[]> {
  return (await getCollection('drills')).filter(visible);
}

export const topicMap = map;

export function areaTitle(id: string): string {
  return map.areas.find((a) => a.id === id)?.title ?? 'Drill';
}

// Published decision pages in topic-map order, for previous and next.
export async function ordered(): Promise<Page[]> {
  const live = new Map((await decisions()).map((p) => [p.data.slug, p]));
  return map.areas
    .flatMap((a) => a.pages)
    .map((p) => live.get(p.slug))
    .filter((p): p is Page => Boolean(p));
}

export function url(base: string, kind: string, slug: string): string {
  const root = base.endsWith('/') ? base : `${base}/`;
  return `${root}${kind}/${slug}/`;
}
