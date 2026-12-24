---
name: write-page
description: Write or revise a Loadbearing decision page from its research notes, following the writing standard. Use after research passes its gate, and again after each review round.
---

# Write a decision page

Input: a slug. Notes in `research/<slug>/`. On a revision, the latest reports
in `reviews/<slug>/`.
Output: `content/decisions/<slug>.md`. Edit no other file. Run no git commands.

Read first, in full: `docs/writing-standard.md`, `docs/audience.md`,
`docs/branding.md` (voice), and the exemplar `content/decisions/add-a-cache.md`.

## Steps

1. **Read both notes files.** List the claims marked verified. Those are your
   material. Anything marked unverified or memory is a lead: leave it out,
   label it on the page as unverified, or ask for more research.
2. **Write the short answer first.** Verdict, default, flip condition, under
   100 words, no term the path has not yet taught. If you cannot write it, the
   research is not finished or the page is two decisions. Stop and say so.
3. **Write the fixed sections in order**, within the budgets in the standard.
   Use the exact headings.
4. **Layer it.** Sections 1 to 7 must stand without "Going deeper". Behaviour
   first, name second. One new term per sentence, explained where it appears.
5. **Numbers.** Each is sourced (with year and conditions), derived (show the
   arithmetic), or illustrative (say "suppose"). Nothing else.
6. **Incidents.** Only first-party accounts, in your own words, with the year.
7. **Mark where a picture goes** and say what it must show. Add simple Mermaid
   yourself if the visual standard allows; otherwise leave it to the diagrammer.
8. **Write the source ledger.** One row per source the page rests on, with the
   access level copied from the research log. Do not raise a level. State
   which parts of the page are the project's own inference.
9. **Count.** Run `python3 scripts/check-content.py <slug>` and fix every
   error. It prints the word count per section and the `minutes` value to use.
10. **On a revision**, answer every finding in the review reports: fix it, or
    say in your reply why not.

## Rules

- Own words. At most two quotations, under 25 words each.
- No recommendation in "Read or watch next" for a source nobody accessed. Say
  what was read and what was not.
- Link to another Loadbearing page only if its file exists (`other-slug.md`).
  Mention unwritten pages in words. Never write "holds up".
- `stage` is the stage id from `content/topic-map.json`; `learned` is exactly
  three things the reader can now do, each starting with a verb.
- Plain Markdown and YAML front matter only. Tables of at most three columns.
  Code lines under 48 characters.
- Words to avoid are listed in the standard. No hype.
- Set `status: in-review` when the draft is ready. Never set `fact_check` or
  `comprehension` yourself.

## Lessons from review rounds

Each of these cost an earlier page a review round.

- Define every term at first use. "Load", "read", "write", "availability" and
  "latency" count as terms unless an earlier step taught them.
- Introduce each named company, paper or person in a phrase the first time.
- Show every step of any arithmetic, including unit conversions.
- The text must stand without the pictures: do not name a step or a question
  only inside an image.
- A sentence about what a source says must match the source's own scope. No
  "the first", "the only" or "at company X" unless the notes say so.
- Label every inference of ours in "Our own reasoning".
- A ledger access cell starts with an access label. "Used for" lists only
  what the final page uses; update it when you cut text.
- Check a diagram's text against its box in the phone screenshot: a label
  that touches a border is a defect.
- **"Ours" is a claim too.** Three pages failed a fact check on the "Our own
  reasoning" list: an idea was labelled ours that a listed source states.
  Before labelling a point as ours, search the research notes for it; if a
  source says it, credit the source in the ledger row instead.
