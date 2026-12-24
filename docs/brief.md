# Brief

## Owner's intent
- A system design project, separate from `zero-to-prod`, with very good content and branding.
- For a highly capable engineer with little time who wants the value of the many
  good books and talks, without reading and watching them all.
- Someone who knows only the basics must still be able to follow it.
- Research from multiple books and YouTube videos, using multiple agents.
- Separate review of whether a reader with basic knowledge can comprehend it.
- Very good diagrams, graphs and images.
- Everything about how it is built and prepared is documented in this repo.

## Working assumptions (improve them, and say why)
- Name: Loadbearing. Tagline: "The decisions that hold a system up."
- Unit: one decision per page, about 10 minutes: plain-words opening, when to choose
  what, trade-offs, rough numbers, how it fails, where to read or watch more.
- Depth is layered: the top is readable with basics, lower sections reward seniors.
- Design drills: the reader attempts a problem, then compares with a worked answer.
- Link to `zero-to-prod` (https://jawwadzafar.github.io/zero-to-prod/) for basics.
  It is a sibling clone at `../zero-to-prod`; read it, reuse what helps, don't edit it.

## Sources and honesty
- Write ideas in our own words and credit them. No copied text, figures or
  transcripts, and no chapter-by-chapter summaries of a book. No pirated copies.
- Record for every source what was actually accessed (full text, excerpt,
  talk transcript, review, or model memory). Never imply a book or video was
  read or watched when it was not. Mark unverified claims; no invented numbers.

## Visuals
- Diagrams and charts as code (Mermaid, D2, SVG), readable in light and dark.
- Logo and illustrations as original SVG. If raster image generation would help,
  note what is needed in `docs/status.md`; do not sign up for or pay for services.

## Roles (separate agents)
Researchers, writers, a fact checker, and a beginner-comprehension reviewer who
sees only the page, not the writer's notes. A page is done when both reviews pass.

## Phase 1 (now), then stop for the owner's review
1. `docs/`: vision, audience, branding (voice, colors, logo), topic map and roadmap,
   writing standard, visual standard, source list, agent workflow, build plan.
2. One exemplar page taken through the whole workflow, with diagrams.
3. Report what needs the owner's decision. Do not mass-produce pages before approval.

Usage limits matter: keep parallel agents to a few at a time and commit often.
