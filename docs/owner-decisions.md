# Decisions for the owner

**Decided on 2026-12-24.** The owner approved every recommendation below
without changes and removed the owner review gate: "approve everything", with
review done by agents. The record of each decision is in the table; the
original questions are kept underneath for context.

| # | Question | Decision |
|---|---|---|
| 1 | Is the exemplar the standard? | Yes. `add-a-cache` is the model for every page |
| 2 | Site generator | Astro, in `site/` |
| 3 | Private-terms list | `.leak-denylist` now exists on the owner's machine. It is never committed, read aloud or quoted by an agent; only the scanner reads it |
| 4 | gitleaks locally | Installed by the owner. The pre-commit hook now runs both scanners |
| 5 | Paid books | None supplied. Do not buy or pirate books. Pages rest on free, legally available sources; paid books stay at `model memory` and support no claim |
| 6 | Watching talks | Not planned. Talks are used through transcripts and slides, and labelled so |
| 7 | Tagline | Kept. "Holds up" is avoided in page text; the two phrases on the exemplar were changed |
| 8 | Licences | CC BY-SA 4.0 for content (`LICENSE-CONTENT.md`), MIT for code (`LICENSE`) |
| 9 | Research notes and review reports | Stay in the repository; not shown on the site |
| 10 | History at release | Decided at release from the scan result. The release report states which is safe |
| 11 | Typeface | System fonts |
| 12 | Topic map | All three waves approved, in order |
| 13 | Pace | Two pages in progress at a time; each finished page is committed and pushed on its own |
| 14 | Audio | After the first release. Nothing signed up for |

**What changed in the process.** A page is `published` when its fact check and
its comprehension review both pass on the final text. There is no owner
approval step per page. The owner still, and only the owner, changes the
repository's visibility, enables hosting and runs the deploy: release is one
step, described in [release-checklist.md](release-checklist.md).

## The original questions

## Needs an answer before Phase 2

### 1. Is the exemplar the standard?

Read [`content/decisions/add-a-cache.md`](../content/decisions/add-a-cache.md),
ideally on a phone. Every later page will copy its shape, length, voice and
level. **Recommendation:** approve it, or mark what to change, before anything
else is written. Specific things to judge:

- Is the short answer the right length and bluntness?
- Is ten minutes right, or do you want shorter?
- Is "Going deeper" worth its space?
- Are the review records (`reviews/add-a-cache/`) the level of rigour you want?

### 2. Site generator: Astro or Docusaurus?

**Recommendation:** Astro, because a page then needs no JavaScript to read,
which suits a phone on a poor connection. Docusaurus is less work because Zero
to Prod already uses it. Reasoning in [build-plan.md](build-plan.md). Content
is plain Markdown, so this can be changed later.

### 3. Create the private-terms list

Create `.leak-denylist` in the repository root (it is ignored by git) with one
term per line: employer and client names, internal project and product names,
internal domains, host names, and anything else that must never appear. The
scanner checks files, history and commit messages against it. Only you know
these terms; no agent should guess them. The release check will not pass
without this file.

### 4. Install gitleaks on the development machine?

The pre-commit hook uses it when present. It is not installed, so the local
hook currently runs only the project's own scanner; CI runs both.
**Recommendation:** install it. Nothing was installed on your machine in
Phase 1.

### 5. Which paid books will you supply?

The research used only free, legally available text. Several books that carry
real weight are paid, and were used at "model memory" at most, which supports
no claim on a page. **Recommendation:** if you own or will buy them, the most
valuable first are *Designing Data-Intensive Applications* (the survey found a
second edition, by Kleppmann and Riccomini, dated March 2026 on the author's
site) and *Release It!* (2nd edition). How to hand a legally owned copy to the
researchers is yours to decide; notes you write yourself also work.

### 6. Will you watch talks the agents cannot?

Agents cannot watch video, and YouTube gave them no captions. Talks were used
through official transcripts and slides only. If you watch a recommended talk
and add notes, the ledger can say "watched by owner". **Recommendation:**
optional; do it for talks a page leans on.

### 7. The tagline can be misread

In round 3 the beginner reviewer read "the cache holds the system up" as "the
cache delays the system", the opposite of what was meant. "Hold up" has both
meanings, and the tagline is "The decisions that hold a system up". In context
most readers will take the structural meaning, and the name supports it.
**Recommendation:** keep the tagline, but avoid "holds up" in page text where
no structural image is nearby. On the exemplar that means changing two
phrases. They are left for your call, since both reviews passed with them.

## Needs an answer before release

### 8. Licences

Zero to Prod uses CC BY-SA 4.0 for text and MIT for code.
**Recommendation:** the same, for consistency. No licence file has been added.

### 9. Should research notes and review reports become public?

They show how each page was made, which fits the project's honesty. They are
also long and rough. **Recommendation:** publish them in the repository, not on
the site.

### 10. How will history be handled at release?

Either publish this repository as it is, after the full-history scan, or
publish a fresh repository made from the clean tree. **Recommendation:**
decide at release time from the scan result. A fresh repository is the safer
choice if there is any doubt.

### 11. Wordmark and heading typeface

The logo's wordmark uses system fonts, so it looks slightly different on each
device. **Recommendation:** keep system fonts for text. If you want a fixed
wordmark, choose a typeface and the letters will be converted to outlines.

## Open questions about scope

### 12. Is the topic map the right 48?

See [topic-map.md](topic-map.md). **Recommendation:** approve wave 1 (nine
pages) now and treat waves 2 and 3 as provisional.

### 13. Pace

The exemplar took two research agents, and three rounds of two reviewers:
about 840,000 tokens of agent work (see `reviews/add-a-cache/README.md`).
**Recommendation:** two pages in progress at a time,
which keeps parallel agents to three or fewer.

### 14. Audio

Listening suits "on the go" as much as reading does. It would need a
text-to-speech service. **Recommendation:** decide after the first release.
Nothing has been signed up for.
