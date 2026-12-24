# Build plan

How the site will be built. Nothing here is built yet: Phase 1 delivers the
standards and one page. The site is Phase 2, after the owner approves.

## Goals, in priority order

1. **Read on a phone, on the go.** Fast on a weak connection, comfortable in
   one hand, usable offline once visited.
2. **Easy to keep adding to.** A new page is one Markdown file and its images.
3. **Content outlives the tooling.** Pages are plain Markdown with YAML front
   matter, so the site generator can be replaced without touching content.
4. **Free to host, nothing to operate.** A static site with no backend.
5. **Private until released.** No deployment and no public preview before the
   owner approves. See [leak-protection.md](leak-protection.md).

## Mobile-first requirements

| Requirement | Target |
|---|---|
| Layout designed at | 360 CSS pixels wide, then widened |
| Text | 17px body, line height 1.6, measure up to 34rem |
| Touch targets | At least 44 by 44 CSS pixels |
| JavaScript needed to read a page | None |
| Page weight for a decision page, compressed | Under 150 KB, including diagrams |
| Diagrams | Rendered to SVG at build time, never in the browser |
| Fonts | System fonts, no download |
| Themes | Light and dark, following the device, with a manual switch |
| Offline | Visited pages and the page list available offline |
| Navigation | One thumb: a sticky "sections" control, previous and next at the end |
| Tables | Never scroll sideways at 360px; the writing standard caps them at three columns |
| Progress | "Read" marks and self-check state kept on the device, no account |
| Accessibility | WCAG 2.2 AA: contrast, focus order, alt text, reduced motion |

The exemplar already follows the content side of these: its diagrams and chart
were designed and checked at 390 pixels wide.

## Recommended stack

**Astro**, generating static HTML, with content in Markdown collections.

Why Astro and not Docusaurus, which Zero to Prod uses:

| | Astro | Docusaurus |
|---|---|---|
| JavaScript shipped to read a page | None by default | A React app on every page |
| Fit for a phone on a weak connection | Strong | Adequate |
| Diagrams at build time | Yes, with a Mermaid build plugin | Mermaid runs in the browser by default |
| Custom page layout (short-answer box, layers) | Plain templates | Theme overrides |
| Familiarity from the sibling project | New | Already known |
| Built-in docs features (sidebar, search, versions) | Fewer, more to build | Many |

The deciding factor is the first goal. A Loadbearing page is an article read on
a phone, not a documentation tree, and Astro ships it as HTML and CSS with no
script. Docusaurus is the lower-effort choice and would also work; the owner
decides ([owner-decisions.md](owner-decisions.md)). Because content is plain
Markdown, the choice can be reversed.

Supporting pieces:

| Need | Choice | Note |
|---|---|---|
| Diagrams | Mermaid rendered to inline SVG at build time, themed from `brand/tokens.css` | Hand-written SVG is inlined so it follows the theme switch |
| Search | Pagefind (static index, loaded on demand) | No server |
| Offline | A small service worker that caches visited pages | Added after the first release works |
| Hosting | GitHub Pages through GitHub Actions | Only after release approval |
| Link checking | lychee in CI | Fails the build on a broken link |
| Secret scanning | gitleaks and `scripts/leak-scan.py` in CI and pre-commit | Already in place |

Exact versions are pinned when Phase 2 starts, not now.

## Repository layout

```text
content/decisions/<slug>.md      decision pages
content/drills/<slug>.md         drills
content/assets/<slug>/           SVG per page
brand/                           logo, tokens.css
site/                            the Astro project (Phase 2)
docs/                            how the project is run
research/  reviews/              the evidence behind each page
scripts/                         leak scan, setup, checks
```

`site/` reads `content/` and `brand/`; nothing in `content/` depends on `site/`.

## Page template

One template for decision pages, built from the fixed anatomy:

1. Title, reading time, last reviewed date, review badges.
2. **The short answer** in a panel with an oxide edge, always on the first screen.
3. Sections in order, with a sticky "sections" control for jumping.
4. "Going deeper" visually marked as the senior layer.
5. "Check yourself" as native `<details>` elements: no script needed.
6. "Read or watch next" as cards with time cost.
7. "Sources" as the ledger table, collapsed by default on a phone.
8. Previous and next within the area, and a link to the topic map.

The home page is the topic map: areas, pages, reading time, and what is read.

## Checks the build will enforce

| Check | Fails the build when |
|---|---|
| Front matter schema | A required field is missing or has an unknown value |
| Anatomy | A fixed section is missing or out of order |
| Budgets | The short answer exceeds 100 words; a table has more than three columns; a code line exceeds 48 characters |
| Review gates | A page is `published` without a passing fact check and comprehension review |
| Ledger | A page has no source ledger, or uses an access label not in `sources.md` |
| Links | Any internal or external link is broken |
| Images | An image lacks alt text; an SVG has text under 13px or no dark-mode styles |
| Leaks | gitleaks or `leak-scan.py` reports a finding |
| Weight | A page exceeds the weight target |

These turn the standards into tests, so quality does not depend on memory.

## Previewing a page before the site exists

During Phase 1 a page is previewed two ways:

1. **On GitHub**, which renders the Markdown, the Mermaid diagrams and the SVG
   images. Good enough to read; the brand styling is absent.
2. **Phone-width render.** The exemplar was rendered with headless Chromium at
   390 pixels wide, in light and dark, using the brand tokens and a Mermaid
   theme built from them. This was done with a throwaway script and libraries
   already on the machine, outside the repository. Phase 2 replaces it with
   `npm run preview` in `site/` and a screenshot test.

## Phase 2 steps

1. Scaffold `site/` with Astro; load `content/` as a collection with a schema.
2. Build the decision template and the home page from the tokens.
3. Build-time Mermaid with the token theme; inline SVG; light and dark.
4. Implement the checks above as a `npm run check` script and a CI job.
5. Screenshot tests at 360 and 1280 pixels, light and dark.
6. Search, then offline support.
7. Write the remaining wave 1 pages through the workflow.
8. Release checklist. The owner makes the repository public and enables Pages.

## Later, not now

- Spaced review of self-check questions, as Zero to Prod does.
- A printable or e-reader edition.
- Audio versions of pages, for listening on the go. This needs a text-to-speech
  service and is an owner decision.
