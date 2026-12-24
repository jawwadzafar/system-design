import { getCollection, type CollectionEntry } from 'astro:content';
import map from '../../../content/topic-map.json';

export type Page = CollectionEntry<'pages'>;

// A page is shown only when it is published, which the content check allows
// only with both reviews passing. LB_SHOW_DRAFTS=1 also shows pages still in
// review, for local previews and review screenshots. Never set it in a deploy.
const showDrafts = process.env.LB_SHOW_DRAFTS === '1';

export interface Step {
  n: number;
  slug: string;
  title: string;
  format: string;
  folder: string;
  stage: string;
  stageTitle: string;
  page: Page | null; // null while the page is not written or not shown
}

export const stages = map.stages;
export const total = map.stages.reduce((n, s) => n + s.pages.length, 0);

// The whole path in order, each step joined to its page if one is shown.
export async function path(): Promise<Step[]> {
  const shown = new Map(
    (await getCollection('pages'))
      .filter((p) => p.data.status === 'published' || (showDrafts && p.data.status !== 'draft'))
      .map((p) => [p.data.slug, p]),
  );
  let n = 0;
  return map.stages.flatMap((stage) =>
    stage.pages.map((p) => ({
      n: ++n,
      slug: p.slug,
      title: p.title,
      format: p.format,
      folder: p.folder,
      stage: stage.id,
      stageTitle: stage.title,
      page: shown.get(p.slug) ?? null,
    })),
  );
}

export function url(base: string, folder: string, slug: string): string {
  const root = base.endsWith('/') ? base : `${base}/`;
  return `${root}${folder}/${slug}/`;
}
