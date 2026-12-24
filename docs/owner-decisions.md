# Decisions for the owner

What Phase 1 could not settle without you. Each has a recommendation, so a
"yes to all" is a workable answer. Nothing below has been acted on.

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

## Needs an answer before release

### 7. Licences

Zero to Prod uses CC BY-SA 4.0 for text and MIT for code.
**Recommendation:** the same, for consistency. No licence file has been added.

### 8. Should research notes and review reports become public?

They show how each page was made, which fits the project's honesty. They are
also long and rough. **Recommendation:** publish them in the repository, not on
the site.

### 9. How will history be handled at release?

Either publish this repository as it is, after the full-history scan, or
publish a fresh repository made from the clean tree. **Recommendation:**
decide at release time from the scan result. A fresh repository is the safer
choice if there is any doubt.

### 10. Wordmark and heading typeface

The logo's wordmark uses system fonts, so it looks slightly different on each
device. **Recommendation:** keep system fonts for text. If you want a fixed
wordmark, choose a typeface and the letters will be converted to outlines.

## Open questions about scope

### 11. Is the topic map the right 48?

See [topic-map.md](topic-map.md). **Recommendation:** approve wave 1 (nine
pages) now and treat waves 2 and 3 as provisional.

### 12. Pace

Each page took three research agents' worth of reading, one writing pass and
two reviews per round. **Recommendation:** two pages in progress at a time,
which keeps parallel agents to three or fewer.

### 13. Audio

Listening suits "on the go" as much as reading does. It would need a
text-to-speech service. **Recommendation:** decide after the first release.
Nothing has been signed up for.
