# Status

Last updated: 2026-12-24. **Phase 1 is complete and waiting for the owner's
review.** Nothing further will be written until then.

## Where to start reviewing

1. The exemplar page: [`content/decisions/add-a-cache.md`](../content/decisions/add-a-cache.md).
   How it looks on a phone: [`docs/preview/`](preview/README.md).
2. What needs your decision: [owner-decisions.md](owner-decisions.md).
3. Everything else: the index in [README.md](README.md).

## Done

### Documents (`docs/`)

| Document | State |
|---|---|
| vision, audience | Written |
| branding (voice, colours, logo) | Written. Logo and tokens in `brand/`. Contrast measured for every colour, light and dark |
| topic-map (with roadmap) | Written. 48 decision pages in three waves, 8 drills |
| writing-standard | Written, then adjusted to what the exemplar needed |
| visual-standard | Written, then extended with lessons from rendering the exemplar on a phone |
| sources | Written. Access levels defined. Library survey in `research/library-survey.md` |
| workflow | Written, with the record of the exemplar's three review rounds |
| agents-and-skills | Written. 7 agents in `.claude/agents/`, 7 skills in `.claude/skills/` |
| build-plan | Written. Mobile-first. Recommends Astro. Nothing built |
| leak-protection, release-checklist | Written. Hooks and CI check in place and tested |
| decisions, owner-decisions | Written |

### The exemplar page

"Should you add a cache?" went through the whole workflow.

| Stage | Result |
|---|---|
| Research, written sources | 23 sources opened; 5 read in full. 4 paid books at model memory only and not used |
| Research, talks and incidents | No video watched. Slides, transcripts and first-party incident posts read. YouTube gave no captions |
| Writing | About 2,290 words, 11 minutes |
| Diagrams | 1 Mermaid diagram, 3 hand-written SVG files, checked at 390 pixels wide in light and dark |
| Fact check | Round 1 **fail** (one incident described wrongly). Round 2 **pass**. Round 3, confirming, **pass** |
| Comprehension review | **Pass** in all three rounds, each by a fresh reviewer who saw only the page |
| After round 3 | Six small edits, listed in `reviews/add-a-cache/README.md`, not re-reviewed |
| Status | `in-review`: both gates pass; waiting for owner approval |

### Source library

88 sources surveyed: 64 confirmed on an official page, 21 through a secondary
page, 3 not confirmed. Nothing in the survey was read in full; it is a
bibliography with verified links, not a reading record.

### Leak protection

- Pre-commit hook, commit-msg hook and a CI job, all active. CI has passed on
  every push.
- Full-history scan clean with both scanners as of the first tooling commit;
  the project scanner runs over full history on every push.
- The pre-commit hook blocked three commits during this phase. One was a
  genuine catch of an IP-shaped string; two were false positives (a product
  version number, a placeholder hostname) that led to scanner fixes.

## Next (Phase 2, only after approval)

1. Apply the owner's changes to the exemplar and the standards.
2. Build the site (`site/`), mobile-first, per [build-plan.md](build-plan.md).
3. Write the other eight wave 1 pages and the first drill, two at a time.
4. Turn the standards into build checks.

## Blocked or waiting on the owner

| Item | Why |
|---|---|
| Approval of the exemplar as the standard | Every later page copies it |
| Site generator choice | Astro recommended; Docusaurus is the alternative |
| `.leak-denylist` | Only the owner knows the private terms. The release check will not pass without it |
| gitleaks on the development machine | Not installed, so the local hook runs the project scanner only. CI runs both. Nothing was installed on the machine |
| Paid books | Used at model memory at most, which supports no claim |
| Licences | None added yet |

## Known limits and honest notes

- **No video was watched.** Talks were used through slides and transcripts,
  and the page says so.
- **Some research was read through a tool's digest**, not the source text. The
  talks researcher logged which. Nothing on the exemplar rests on a
  digest-only source; the fact checker re-read every ledger source in the
  source text.
- **Paid books were not read.** *Designing Data-Intensive Applications*,
  *Release It!* and others were not opened.
- **The previews are screenshots from a throwaway renderer**, not a site. On
  GitHub the page renders without the brand styling.
- **The project agents were not invoked by name in Phase 1.** They were
  created during the session; general-purpose agents were pointed at the same
  agent and skill files. A new session will have them by name.
- **Three open comprehension notes** on the exemplar were left for the owner
  instead of a fourth round. See `reviews/add-a-cache/README.md`.
- **The logo's wordmark uses system fonts**, so it varies by device.
- **No raster image generation was needed.** Nothing was signed up for or paid
  for.

## Changes to agents, skills and standards

| Date | Change |
|---|---|
| 2026-12-24 | All created. Writing standard budgets adjusted after the exemplar: short answer at most 100 words; "When to choose what" 400 to 650 words; page 1,700 to 2,300 words; word count defined as prose above "Sources" |
| 2026-12-24 | Visual standard: decision flows and loops are hand-written SVG; no diamonds; yes and no labels bold |
| 2026-12-24 | Sources: a tool's digest of a page counts as `secondary summary` |
| 2026-12-24 | Workflow: a confirming round follows a pass with wording fixes |
